"""One consistent snapshot of the public installer and Sound Editor library."""
from hashlib import sha256
import json
import os
from pathlib import Path
import re
from urllib.request import urlopen

SITE = 'https://alexknip-volgastimme.github.io/'
INSTALLER = SITE + 'compute-blackbox/'
EDITOR = INSTALLER + 'editor.html'
SNAPSHOT = Path(__file__).parent / 'assets/catalog.json'
VERSION = r'(\d+)\.(\d+)\.(\d+)(?:-[\w.-]+)?(?:\+[\w.-]+)?'
DIGEST = r'[0-9a-f]{64}'


def require(condition):
    if not condition:
        raise ValueError('Inconsistent COMPUTE distribution')


def protocol(version):
    match = re.fullmatch(VERSION, version)
    require(match)
    return tuple(map(int, match.groups()))


def promote(row):
    return row['id'] != 1515341389 and row['name'].casefold() not in ('zerfallmaschine', 'organoid')


def validate(data):
    require(isinstance(data, dict))
    version = protocol(data['version'])
    require(re.fullmatch(r'[a-f0-9]{12,40}', data['build']))
    require(re.fullmatch(r'\d+\.\d+', data['abi']))
    rows = data['modules']
    require(isinstance(rows, list) and rows and data['total'] == len(rows) + data['excluded'] and data['excluded'] >= 0)
    ids = set()
    for row in rows:
        require(isinstance(row, dict) and isinstance(row.get('name'), str))
        require(type(row['id']) is int and row['id'] not in ids and promote(row))
        ids.add(row['id'])
        require(all(isinstance(row[k], str) and row[k].strip() for k in ('name', 'category')))
        require(row['origin'] in ('COMPUTE', 'LEGACY') and re.fullmatch(DIGEST, row['sha256']))
        require(re.fullmatch(r'[\w./-]+\.llfx', row['file'], re.I)
                and '..' not in row['file'] and not row['file'].startswith('/'))
        require(not row.get('minFirmware') or protocol(row['minFirmware']) <= version)
    pack = data['basic']
    require(isinstance(pack, list) and pack and len(set(pack)) == len(pack) and set(pack) <= ids)
    return data


def pinned(raw, digest):
    require(sha256(raw).hexdigest() == digest)
    return json.loads(raw)


def snapshot(get):
    # Follow the same cache keys as the installed web app, without evaluating JS.
    entry = re.search(rb'src="(installer\.js(?:\?[\w=.-]+)?)"', get('index.html'))
    require(entry)
    installer = get(entry[1].decode())

    def imported(name):
        match = re.search(rb'from "\./(' + name + rb'\.js(?:\?[\w=.-]+)?)"', installer)
        require(match)
        return get(match[1].decode()).decode()

    catalog = imported(b'catalog')
    match = re.search(r'const builds\s*=\s*\[\s*release\("([^"]+)",\s*"([a-f0-9]{64})"\)', catalog)
    require(match and 'export const defaultVersion = builds[0].version' in catalog)
    version, digest = match.groups()
    current = protocol(version)
    prefix = f'firmware/{version}/'
    meta = pinned(get(prefix + 'manifest.json'), digest)
    require(meta['product'] == 'COMPUTE' and meta['version'] == version)
    require(meta['llfxAbi'] in ('1.5', '1.6') and len(meta['packages']) == 2)
    require({p['profile'] for p in meta['packages']} == {'Legacy', 'Modern'})
    for package in meta['packages']:
        require(package['layout'] == 'LIB6' and re.fullmatch(r'[\w.-]+\.fwsc', package['file']))
        raw = get(prefix + package['file'])
        require(len(raw) == package['size'] and sha256(raw).hexdigest() == package['sha256'])

    pin = re.search(r'const basicManifestSHA256\s*=\s*"([a-f0-9]{64})"', imported(b'storage'))
    require(pin)
    pack = pinned(get('basic/manifest.json'), pin[1])
    library = json.loads(get('modules/catalog.json'))
    require(library['format'] == pack['format'] == 1)
    require(all(isinstance(m, dict) and isinstance(m.get('name'), str) for m in library['modules']))
    rows = [m for m in library['modules'] if not m.get('minFirmware') or protocol(m['minFirmware']) <= current]
    available = {m['id']: m for m in rows}
    require(len(available) == len(rows))
    # Detect a truncated or mixed-generation module list during a deployment.
    prefix = 'pedal-effects-v1/'
    sums = get('modules/' + prefix + 'SHA256SUMS').decode().splitlines()
    require(sorted(sums) == sorted(m['sha256'] + '  ' + m['file'][len(prefix):]
                                   for m in library['modules'] if m['file'].startswith(prefix)))
    for item in pack['modules']:
        active = available[item['id']]
        if active['sha256'] == item['sha256']:
            continue
        # An installer may retain a pinned older version of a library effect.
        require(type(item['version']) is int and 0 < item['version'] < active['version'])
        file = item['file']
        require(file == active['file'].rsplit('/', 1)[-1] and re.fullmatch(r'[\w.-]+\.llfx', file))
        require(re.fullmatch(DIGEST, item['sha256']))
        require(sha256(get('basic/' + file)).hexdigest() == item['sha256'])
    visible = [m for m in rows if promote(m)]
    return validate(dict(version=version, build=meta['build'], abi=meta['llfxAbi'],
                         total=len(rows), excluded=len(rows)-len(visible),
                         basic=[m['id'] for m in pack['modules']], modules=visible))


def fetch(url):
    with urlopen(url, timeout=20) as response:
        return response.read()


def refresh(get=fetch, path=SNAPSHOT):
    try:
        data = snapshot(lambda name: get(INSTALLER + name))
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f'::warning::COMPUTE refresh failed ({error}). Keeping last verified snapshot.')
        try:
            data = validate(json.loads(get(SITE + 'assets/catalog.json')))
        except (OSError, ValueError, KeyError, TypeError):
            # A fresh Actions checkout may be older than yesterday’s deployed site.
            if os.environ.get('GITHUB_ACTIONS') and path == SNAPSHOT:
                raise RuntimeError('Both sources unavailable. Leave the live deployment intact.')
            return validate(json.loads(path.read_text()))
    print(data['version'], data['build'], data['total'], len(data['basic']))
    temp = path.with_suffix('.tmp')
    temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    temp.replace(path)
    return data


if __name__ == '__main__':
    refresh()
