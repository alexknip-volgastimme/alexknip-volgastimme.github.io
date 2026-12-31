"""Offline publication checks. Run after build.py."""
from contextlib import redirect_stdout
from io import StringIO
from hashlib import sha256
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree

from build import ROOT, canonical_url
from editorial import release_label, SUPPORT_MENU
from distribution import SITE, SNAPSHOT, refresh, snapshot, validate


class Publication(unittest.TestCase):
    def test_pages(self):
        data = validate(json.loads(SNAPSHOT.read_text()))
        urls = [node.text for node in ElementTree.parse(ROOT / 'sitemap.xml').iter(
            '{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
        self.assertEqual(len(urls), len(set(urls)))
        self.assertTrue(all(url.startswith(SITE) for url in urls))
        self.assertIn('Sitemap: ' + SITE + 'sitemap.xml', (ROOT / 'robots.txt').read_text())
        for file in ROOT.glob('*.html'):
            if file.name.startswith('google'):
                continue
            url = canonical_url(file.name)
            self.assertIn(url, urls)
            html = file.read_text()
            self.assertIn(f'<link rel="canonical" href="{url}">', html)
            self.assertEqual(html.count('<h1>'), 1)
            card = file.stem if file.stem in ('compute', 'llfx', 'stimmverk') else 'volgastimme'
            image = f'assets/og-{card}.png'
            self.assertIn(f'property="og:image" content="{SITE}{image}"', html)
            self.assertIn(f'name="twitter:image" content="{SITE}{image}"', html)
            self.assertTrue((ROOT / image).is_file())
            graph = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', html)[1])['@graph']
            author = next(item for item in graph if item['@type'] == 'Person')
            self.assertEqual(author['sameAs'], 'https://www.youtube.com/@alexknip')
            self.assertIn(f'<a href="{author["sameAs"]}">YouTube</a>', html.split('<footer')[1])
            if file.name in ('compute.html', 'llfx.html', 'index.html'):
                if file.name == 'llfx.html':
                    self.assertIn('?source=community#library', html)
                    self.assertIn('LLFX SDK ↗</a></div></header><section class="wrap selected-modules" id="highlights">', html)
                    self.assertNotIn('id="community"', html)
                    self.assertNotIn('The library includes original COMPUTE effects', html)
                else:
                    if release_label(data):
                        self.assertIn(data['version'], html.split('<main')[1])
                    else:
                        self.assertNotIn(data['version'], html.split('<main')[1])
                    self.assertIn('Community Library α', html.split('<main')[1])
                    self.assertNotIn('llfx.html#community', html)
                self.assertIn(str(data['total']), html.split('<main')[1])
            if file.name in ('compute.html', 'stimmverk.html'):
                intro = html.split('<main')[1].split('</header>')[0]
                self.assertIn(f'<div class="hero-actions">{SUPPORT_MENU}</div><div class="links">', intro)
            if file.name == 'compute.html':
                app = next(item for item in graph if item['@type'] == 'SoftwareApplication')
                credit = 'VOLGASTIMME / ALEX KNIP'
                self.assertIn(f'<meta name="author" content="{credit}">', html)
                self.assertNotIn('ALEX KNIP', html.split('<title>')[1].split('</title>')[0].upper())
                body, footer = html.split('<body>')[1].split('<footer')
                self.assertNotIn('ALEX KNIP', body.split('<main')[1].split('</header>')[0].upper())
                self.assertNotIn(credit, body)
                self.assertIn(credit, footer)
                nodes = {item['@id']: item for item in graph}
                for item in (app, nodes[url + '#source'], nodes[url + '#page']):
                    self.assertEqual(nodes[item['creator']['@id']]['name'], 'Alex Knip')
                    self.assertEqual(nodes[item['publisher']['@id']]['name'], 'VOLGASTIMME')
                self.assertEqual(app['sameAs'], nodes[url + '#source']['codeRepository'])
                self.assertEqual(app.get('softwareVersion'), release_label(data))
                self.assertIn('Authentic, yet lightweight.', html)
                self.assertIn('?source=community#library', html)
                if app.get('softwareVersion') in (None, '0.9.9-alpha'):
                    self.assertIn('<strong>Previous</strong> for 0.9.7', html)
                self.assertIn(f"Basic Pack includes {len(data['basic'])}", html)
                headings = re.findall(r'<h2>(.*?)</h2>', html)
                self.assertEqual(headings[:4], [
                    'Experimental sound', 'Circuit Profiling',
                    'Audio engine &amp; latency', 'Community Library α'])
                self.assertEqual(headings[-3:], [
                    'Install COMPUTE', 'What’s new in 0.9.9-alpha', 'Frequently asked questions'])
                self.assertIn('href="#release"', html)
                self.assertEqual(html.count('id="release"'), 1)
                self.assertNotRegex(html, r'\bLIB[56]\b|Migration Tool|Restore Stock')
            if file.name == 'llfx.html':
                self.assertEqual(html.count('scope="row"'), sum(m['origin'] == 'COMPUTE' for m in data['modules']))
                self.assertNotRegex(html.lower(), 'organoid|zerfallmaschine')

    def test_release_labels(self):
        self.assertIsNone(release_label({'version': '0.9.6'}))
        for version in ('0.9.9-alpha', '0.9.9', '0.10.0', '1.0.0'):
            self.assertEqual(release_label({'version': version}), version)

    def test_refresh_and_fallback(self):
        def encoded(obj):
            return json.dumps(obj).encode()

        def digest(raw):
            return sha256(raw).hexdigest()

        row = dict(id=1, name='Effect', category='Comp', origin='COMPUTE',
                   file='a.llfx', sha256='a'*64, version=2)
        pack = encoded(dict(format=1, modules=[row]))
        files = {
            'index.html': b'<script src="installer.js?v=test">',
            'installer.js?v=test': b'from "./catalog.js"\nfrom "./storage.js"',
            'storage.js': f'const basicManifestSHA256="{digest(pack)}"'.encode(),
            'basic/manifest.json': pack,
            'modules/catalog.json': encoded(dict(format=1, modules=[
                row, dict(row, id=2, name='Organoid'), dict(row, id=3, minFirmware='1.1.0')])),
            'modules/pedal-effects-v1/SHA256SUMS': b'',
        }
        for version in ('1.0.0', '1.1.0'):
            prefix = f'firmware/{version}/'
            packages = []
            for profile in ('Legacy', 'Modern'):
                name = profile + '.fwsc'
                files[prefix + name] = b'package'
                packages.append(dict(profile=profile, file=name, size=7, layout='LIB6', sha256=digest(b'package')))
            meta = encoded(dict(product='COMPUTE', version=version, build='b'*12, llfxAbi='1.6', packages=packages))
            files[prefix + 'manifest.json'] = meta
            files['catalog.js'] = (f'const builds = [release("{version}", "{digest(meta)}")];'
                                   'export const defaultVersion = builds[0].version;').encode()
            data = snapshot(files.__getitem__)
            self.assertEqual(data['version'], version)
            self.assertEqual(data['total'], 2 if version == '1.0.0' else 3)
            self.assertEqual(data['excluded'], 1)
        old_binary = b'pinned Basic Pack effect'
        old_pack = encoded(dict(format=1, modules=[dict(row, sha256=digest(old_binary), version=1)]))
        files['basic/manifest.json'] = old_pack
        files['storage.js'] = f'const basicManifestSHA256="{digest(old_pack)}"'.encode()
        files['basic/a.llfx'] = old_binary
        self.assertEqual(snapshot(files.__getitem__), data)
        files['basic/a.llfx'] = b'corrupt'
        with self.assertRaises(ValueError):
            snapshot(files.__getitem__)
        files['basic/a.llfx'] = old_binary
        files[prefix + 'Modern.fwsc'] = b'corrupt'
        with self.assertRaises(ValueError):
            snapshot(files.__getitem__)
        with TemporaryDirectory() as folder:
            path = Path(folder) / 'catalog.json'
            path.write_bytes(encoded(data))
            def offline(url):
                raise OSError('offline fixture')
            with redirect_stdout(StringIO()):
                self.assertEqual(refresh(offline, path), data)
            self.assertEqual(path.read_bytes(), encoded(data))
