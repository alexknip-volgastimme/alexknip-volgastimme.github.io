"""Generate the static site. Run from any directory with python3 build.py."""
from hashlib import sha256
from html import escape
import json
from pathlib import Path
from urllib.parse import quote

from editorial import release_label, COMMUNITY_EDITOR, NOTES, MODULES, STIMM, COMPUTE, MANUAL, SUPPORT_MENU, note_links, project_sections
from distribution import SITE, EDITOR, INSTALLER, SNAPSHOT, validate

ROOT = Path(__file__).resolve().parent
NAV = [('Home', 'index.html'), ('STIMMVERK', 'stimmverk.html'), ('COMPUTE', 'compute.html'),
       ('LLFX', 'llfx.html'), ('Workbench', 'workbench.html'), ('Future projects', 'future.html')]
YOUTUBE = 'https://www.youtube.com/@alexknip'
COMPUTE_CREDIT = 'VOLGASTIMME / ALEX KNIP'


def asset(path):
    digest = sha256((ROOT / path).read_bytes()).hexdigest()[:12]
    return f'{path}?v={digest}'


def canonical_url(filename):
    return SITE + ('' if filename == 'index.html' else filename)


def structured_data(filename, title, description, data):
    url = canonical_url(filename)
    author = {'@type': 'Person', '@id': SITE + '#alex-knip', 'name': 'Alex Knip',
              'url': SITE, 'sameAs': YOUTUBE}
    by = {'@id': author['@id']}
    website = {'@type': 'WebSite', '@id': SITE + '#website', 'name': 'VOLGASTIMME',
               'url': SITE, 'creator': by, 'inLanguage': 'en'}
    page = {'@type': 'WebPage', '@id': url + '#page', 'url': url, 'name': title,
            'description': description, 'isPartOf': {'@id': website['@id']}, 'author': by}
    graph = [website, author, page]
    if filename != 'index.html':
        trail = [('VOLGASTIMME', SITE)]
        if filename in NOTES:
            trail.append(('Workbench', SITE + 'workbench.html'))
        trail.append((title.split(' — ')[0], url))
        graph.append({'@type': 'BreadcrumbList', '@id': url + '#breadcrumbs',
                      'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': name, 'item': item}
                                          for i, (name, item) in enumerate(trail, 1)]})
        page['breadcrumb'] = {'@id': url + '#breadcrumbs'}
    if filename in ('compute.html', 'stimmverk.html'):
        pedal = filename == 'compute.html'
        name = 'COMPUTE' if pedal else 'STIMMVERK'
        app = {'@type': 'SoftwareApplication', '@id': url + '#software', 'name': name, 'url': url,
               'author': by, 'description': description, 'applicationCategory': 'MultimediaApplication',
               'operatingSystem': 'M-VAVE Black Box' if pedal else 'Windows x64',
               'softwareVersion': release_label(data) if pedal else '1.0',
               'installUrl': INSTALLER if pedal else STIMM + '#downloads',
               'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'USD'}}
        if pedal:
            if not app['softwareVersion']:
                del app['softwareVersion']
            publisher = {'@id': SITE + '#volgastimme'}
            graph.append({'@type': 'Organization', **publisher, 'name': 'VOLGASTIMME', 'url': SITE})
            credit = {'creator': by, 'publisher': publisher}
            page.update(credit)
            app.update(credit, sameAs=COMPUTE)
            app['softwareHelp'] = {'@type': 'CreativeWork', 'url': COMPUTE + '/blob/main/docs/LLP.md'}
            app['supportingData'] = {'@type': 'DataFeed', 'url': INSTALLER + 'modules/catalog.json',
                                     'name': 'LLFX catalog', 'mainEntityOfPage': SITE + 'llfx.html'}
            graph.append({'@type': 'SoftwareSourceCode', '@id': url + '#source', 'name': 'COMPUTE',
                          'codeRepository': COMPUTE, 'author': by, **credit, 'targetProduct': {'@id': app['@id']}})
        else:
            app['sameAs'] = STIMM
            app['softwareHelp'] = {'@type': 'CreativeWork', 'url': MANUAL}
        graph.append(app)
        page['mainEntity'] = {'@id': app['@id']}
    if filename == 'llfx.html':
        page.update({'@type': 'CollectionPage', 'about': {'@id': SITE + 'compute.html#software'},
                     'mainEntity': {'@type': 'ItemList', 'name': 'LLFX featured COMPUTE modules',
                                    'numberOfItems': sum(m['origin'] == 'COMPUTE' for m in data['modules']),
                                    'itemListElement': [m['name'] for m in data['modules'] if m['origin'] == 'COMPUTE']}})
    return json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False).replace('<', '\\u003c')


CARDS = {
    'compute.html': ('compute', 'COMPUTE custom firmware on the M-VAVE Black Box pedal'),
    'llfx.html': ('llfx', 'LLFX library with four effect screens from COMPUTE'),
    'stimmverk.html': ('stimmverk', 'STIMMVERK vocal synthesizer and its VST3 controls'),
}


def layout(filename, title, description, body, data):
    card, alt = CARDS.get(filename, ('volgastimme', 'VOLGASTIMME independent audio laboratory'))
    image = f'{SITE}assets/og-{card}.png'

    # Set the responsive menu state before rendering the body, even on a slow connection.
    menu = (ROOT / 'assets/menu.js').read_text()
    filters = f'<script src="{asset("assets/site.js")}" defer></script>' if filename == 'llfx.html' else ''
    links = []
    for label, url in NAV:
        current = ' aria-current="page"' if filename == url else ''
        if filename in NOTES and url == 'workbench.html':
            current = ' aria-current="location"'
        links.append(f'<a href="{url}"{current}>{label}</a>')
    page_title = escape(title if filename == 'index.html' else title + ' — VOLGASTIMME')
    canonical = canonical_url(filename)
    author_meta = ''
    footer_brand = '<a class="brand" href="index.html">VOLGA<span>STIMME</span></a>'
    socials = f'<a href="https://www.instagram.com/volgastimme/">Instagram</a> · <a href="{YOUTUBE}">YouTube</a>'
    footer_credit = f'<p>© Alex Knip · {socials}</p>'
    if filename == 'compute.html':
        author_meta = f'<meta name="author" content="{COMPUTE_CREDIT}">'
        footer_brand = ''
        footer_credit = f'<p>© <a href="index.html">{COMPUTE_CREDIT}</a></p><p>{socials}</p>'
    return f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{page_title}</title>{author_meta}<meta name="description" content="{escape(description)}">
<link rel="canonical" href="{canonical}"><meta property="og:url" content="{canonical}">
<meta property="og:type" content="{'article' if filename in NOTES else 'website'}"><meta property="og:title" content="{page_title}">
<meta property="og:description" content="{escape(description)}"><meta property="og:image" content="{image}">
<meta property="og:image:type" content="image/png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:site_name" content="VOLGASTIMME"><meta property="og:image:alt" content="{escape(alt)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{page_title}">
<meta name="twitter:description" content="{escape(description)}"><meta name="twitter:image" content="{image}">
<meta name="twitter:image:alt" content="{escape(alt)}">
<script type="application/ld+json">{structured_data(filename, title, description, data)}</script>
<meta name="theme-color" content="#101214"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/aile-text.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/aile-medium.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{asset('assets/style.css')}">{filters}
</head><body><a class="skip" href="#main">Skip to content</a>
<header class="header"><a class="brand" href="index.html" aria-label="VOLGASTIMME home">VOLGA<span>STIMME</span></a>
<button class="menu-toggle" hidden aria-controls="primary-nav" aria-expanded="false">Menu</button>
<nav id="primary-nav" aria-label="Main navigation">{''.join(links)}</nav></header><script>{menu}</script>
<main id="main" tabindex="-1">{body}</main>
<footer id="support"><div>{footer_brand}{footer_credit}</div><div>{SUPPORT_MENU}<p>Donations support independent development.</p></div></footer>
</body></html>
'''


def wordmark(name):
    if name in ('STIMMVERK', 'COMPUTE'):
        return f'<img class="wordmark {name.lower()}" src="assets/{name.lower()}-wordmark.svg" alt="{name}">'
    return '<span class="llfx-wordmark">LLFX</span>' if name == 'LLFX' else name


COMPUTE_TAGLINE = '<a href="#audio-engine">0.792&nbsp;ms</a> analog latency · 3 effects at 48&nbsp;kHz'


def project_row(name, category, description, url):
    return f'''<a class="project-row" href="{url}"><span class="eyebrow">{category}</span>
<div><h2>{wordmark(name)}</h2><p>{description}</p></div><span class="row-arrow" aria-hidden="true">→</span></a>'''


def home(data):
    version = release_label(data)
    label = f'COMPUTE {version}' if version else 'COMPUTE'
    projects = [
        ('STIMMVERK', 'VST3 instrument', 'Free vocal synthesizer for Windows x64. Play a syllable of text with each note.', 'stimmverk.html'),
        ('COMPUTE', 'Pedal firmware', f'{label} turns the M-VAVE Black Box into a modular guitar and bass rig. Free and open source.', 'compute.html'),
        ('LLFX', 'Effects library', f'Explore {data["total"]} official effects and discover independent developers in Community Library α.', 'llfx.html'),
        ('Future projects', 'Research', 'Experiments in desktop DSP and time stretching.', 'future.html'),
    ]
    gallery = [('voice-study.webp', 'Four graphic studies of voice and sound'), ('spectrum-study.webp', 'Abstract blue-gray signal study'),
               ('volga-evening.jpg', 'The Volga at dusk'), ('volga-sunset.jpg', 'Sunset over the Volga')]
    return f'''<section class="hero"><div class="hero-copy"><h1><img src="assets/volgastimme-wordmark.svg" width="9255" height="1484" alt="VOLGASTIMME"></h1>
<p>VOLGASTIMME is an independent audio project by Alex Knip, a musician and live sound engineer based in Saratov, Russia.</p><p>The projects presented here cover <span style="display:inline-block;max-width:100%">classic speech and vocal synthesis,</span> musical effects and experimental digital signal processing.</p>
<div class="hero-actions">{SUPPORT_MENU}
<a class="text-link" href="#projects">Explore the projects <span aria-hidden="true">↓</span></a></div></div>
<div class="hero-art"><img src="assets/volga-grey.jpg" alt="The Volga under an overcast sky" width="961" height="1280" fetchpriority="high"></div></section>
<section class="projects wrap" id="projects" aria-label="Projects">{''.join(project_row(*p) for p in projects)}</section>
<section class="image-study"><h2 class="eyebrow">Visual studies</h2><div class="study-grid">
{''.join(f'<img src="assets/{src}" alt="{alt}" loading="lazy" decoding="async">' for src, alt in gallery)}</div></section>
<section class="wrap selected-notes"><h2>Selected notes</h2>{note_links(['note-vs6.html', 'note-latency.html', 'note-articulation.html'])}
<a class="text-link" href="workbench.html">All Workbench notes →</a></section>'''


def intro(title, label, lead, links=''):
    tagline = f'<p class="intro-text"><strong>{COMPUTE_TAGLINE}</strong></p>\n' if title == 'COMPUTE' else ''
    return f'''<header class="page-intro wrap"><div class="eyebrow">{label}</div><h1>{wordmark(title)}</h1>
{tagline}<p class="intro-text">{lead}</p>{links}</header>'''


def effects_preview():
    examples = [
        ('SYNFORMER24', 'Spectral resynthesis', 'poly24.png'),
        ('NEBELMASCHINE', 'Granular synthesis', 'nebelmaschine.png'),
        ('PITSCHMASCHINE', 'Pitch sequencer', 'pitschmaschine-sequencer.png'),
        ('KENTAUR', 'Overdrive', 'kentaur.png'),
    ]
    screens = ''.join(
        f'<figure><img src="assets/pedal-screens/{file}" alt="" width="240" height="240" loading="lazy">'
        f'<figcaption><strong>{name}</strong>{sound}</figcaption></figure>'
        for name, sound, file in examples
    )
    return f'''<section class="wrap effects-preview" aria-labelledby="effects-title">
<a href="llfx.html" aria-labelledby="effects-title effects-action">
<h2 id="effects-title"><span class="eyebrow">Effects library</span>{wordmark("LLFX")}</h2>
<div class="effects-examples">{screens}</div>
<span id="effects-action" class="text-link">Explore all effects →</span>
</a></section>'''


def pedal_filmstrip():
    screens = [
        ('computressor.png', 'COMPUTRESSOR controls'),
        ('chorus-ensemble.png', 'CHORUS ENSEMBLE controls'),
        ('poly24.png', 'SYNFORMER24 controls'),
        ('nebelmaschine.png', 'NEBELMASCHINE controls'),
        ('streckwerk-setup.png', 'STRECKWERK SETUP'),
        ('pitschmaschine-sequencer.png', 'PITSCHMASCHINE sequencer'),
        ('kentaur.png', 'KENTAUR controls'),
    ]
    frames = ''.join(
        f'<img src="assets/pedal-screens/{file}" alt="{label}" width="240" height="240" loading="lazy">'
        for file, label in screens
    )
    return '<figure class="wrap pedal-filmstrip"><figcaption>Pedal interface · 240 × 240</figcaption><div class="pedal-filmstrip-track" aria-label="Pedal interface screenshots" tabindex="0">' + frames + '</div></figure>'


def figure(src, alt, size, kind):
    w, h = size
    loading = 'loading="lazy"' if kind == 'editor-panel' else 'fetchpriority="high"'
    return f'''<figure class="image-panel {kind}"><a href="assets/{src}" aria-label="View full-size image: {alt}"><img src="assets/{src}" alt="{alt}" width="{w}" height="{h}" {loading}></a></figure>'''


def catalog(data):
    modules = [m for m in data['modules'] if m['origin'] == 'COMPUTE']
    summaries = {
        'COMPUTRESSOR': 'Compressor with attack, release and dry blend',
        'ORANGE SQUEEZER': 'Parallel compression with a separate dry level',
        'MEGA DISTORTION': 'Distortion with gain boost and low-end control',
        'BLUES DRIVER': 'Overdrive with gain, tone and level',
        'HM2': 'Distortion with low and high EQ and a dry blend',
        'PRECISE OD': 'Overdrive with attack, brightness and parallel blend',
        'MESH 33': 'Boost with adjustable tightness',
        'ROCKMAN DIST': 'Distortion with a selectable cabinet setting',
        'CRUNCH 88 AMP': 'Amplifier with presence and depth controls',
        'XTC AMP': 'Ecstasy-inspired amp with boost',
        'PV52 AMP': '5150-inspired amp with presence and resonance',
        'RECTO AMP': 'Dual Rectifier-inspired amp with a three-band tone stack',
        'BASS DRIVER': 'Bass drive with presence and dry blend',
        'DI CONSOLE': 'Channel EQ, compression and high and low cuts',
        'PITSCHLOCK': 'Scale-based pitch correction with glide and formant control',
        'H910': 'Pitch shifting with delay and feedback',
        'TREMOLO': 'Tremolo, auto-pan and harmonic modulation',
        'PHASER': 'Variable stages, feedback and stereo phase',
        'FLANGER': 'Swept delay with feedback and optional stereo processing',
        'RING MOD': 'Single or detuned dual carriers with envelope modulation',
        'STEREO VCF': 'Resonant filter with input envelope and tempo-synced stereo LFO',
        'DOPPELFILTER': 'Envelope-controlled dual resonant filter',
        'DIGITAL DELAY': 'Modulated repeats with stereo spread',
        'REVERB': 'Modulated reverb with pre-delay and width controls',
        'SPRING': 'Spring reverb with a foot-controlled kick',
        'ENV SHAPER': 'Attack and decay shaping with a resonant filter',
        'FRAMERATE': 'Short repeating frames with random timing and pan',
        'USBMASCHINE': 'USB audio send and return with a mix control',
        'STEREOTOOL': 'Width, pan, mid/side conversion and polarity inversion',
        **{model + ' DISTORTION': 'Distortion with three-band EQ and boost'
           for model in ('JVM', 'PV52', 'RECTO', 'X88', 'XTC')},
        'PITSCHMASCHINE': 'Pitch shifter and 16-step sequencer', 'GLITSCHMASCHINE': 'Stereo stutter and freeze',
        'NEBELMASCHINE': 'Granular freeze', 'SCHWARZLOCH': 'Modulated stereo reverb',
        'STIMMASCHINE': 'External-input formant modulation', 'KENTAUR': 'Overdrive with parallel blend',
        'CHORUS BBD': 'Measured bucket-brigade chorus with stereo expansion',
        'JVM AMP': 'OD1 channel and power amp', 'PLATFORM': 'Clean to edge of breakup',
        'QUADRAMASCHINE': 'Four-voice polyphonic harmonizer and wavefolder',
        'TOMMY OD': 'Asymmetric overdrive with three clipping modes', 'AMPERE DISTORTION': 'Original circuit, modeled from hardware measurements', 'RED LLAMA': 'Measured CMOS overdrive model',
        'CAB IR': 'Impulse-response cabinet convolution',
        'NAM': 'Experimental capture playback',
        'STRECKWERK': 'Attack-triggered loops and granular stretch',
        'SYNFORMER24': '24-band waveshaping and experimental resynthesis',
        'SPEKTRALMASCHINE': 'Additive spectral motion',
        'REPEAT': 'Foot-controlled sample repetition',
        'CHORUS ENSEMBLE': 'One- to six-voice chorus',
        'ROTORMASCHINE': 'Dual-rotor modulation',
        'MUFF PRO': 'Measured modified Sovtek Big Muff', 'HARMONIK FUZZ': 'Measured Percolator-derived fuzz',
        'MISTRESS': 'Measured analog flanger', 'OCTAVER': 'Mono octave synth with Guitar and Bass ranges',
        'CABINET': '11 cabinets, 58 cab and mic combinations, stereo room', 'ROTOVIBE': 'Optical chorus and vibrato',
        'TRANSPOSE': 'Polyphonic transposition with attack control', 'MIC PRE': 'Clean gain, vocal EQ and compression',
        'FET COMP': 'FET compression with independent dry level', 'OPTO COMP': 'Optical compression with independent dry level',
        'HARD GATE': 'Noise gate with adjustable sensitivity and decay', 'MULTIGATE': 'Three-band noise gate',
        'NIETZSCHE DLY': 'Four-head delay', 'PALINDROM DLY': 'Stereo reverse delay with phrase retrigger',
        'SCHIM DLY': 'Pitch-shifting delay', 'SCHIMVERB': 'Shimmer reverb',
        'STUTTER': 'Tempo or free-rate amplitude stutter', 'POLYPITCH': 'Pitch shift with adjustable glide',
        'POLYOCTAVE': 'Independent upper and lower octave levels', 'POLYHARM': 'Two harmony voices with a dry mix',
        'FLÜRESCENT MICRO': 'Experimental drum machine', '3 BAND EQ': 'Shelves and a tunable mid bell',
    }
    rows = []
    for module in modules:
        name, category, origin = (escape(module.get(k) or '—') for k in ('name', 'category', 'origin'))
        url = INSTALLER + 'modules/' + quote(module['file']) + '?sha256=' + module['sha256']
        summary = summaries.get(module['name'])
        detail = f'<small>{summary}</small>' if summary else ''
        rows.append(f'<tr><th scope="row">{name}{detail}</th><td>{category}</td><td>{origin}</td><td><a href="{url}" aria-label="Download {name} LLFX package">.llfx ↓</a></td></tr>')
    categories = sorted({m['category'] for m in modules})
    options = ''.join(f'<option>{escape(category)}</option>' for category in categories)
    return f'''<section class="wrap catalog" id="catalog"><h2>COMPUTE module catalog</h2>
<p>Download {len(modules)} featured COMPUTE modules here, or browse all {data["total"]} compatible effects in the <a href="{EDITOR}#library">full COMPUTE library</a>.</p>
<div class="catalog-tools" hidden><div><label for="module-search">Find a module</label><input type="search" id="module-search" placeholder="Module name"></div>
<div><label for="module-category">Category</label><select id="module-category"><option value="">All categories</option>{options}</select></div></div>
<p class="catalog-status" role="status" id="catalog-status"></p>
<table><thead><tr><th scope="col">Module</th><th scope="col">Category</th><th scope="col">Origin</th><th scope="col">Package</th></tr></thead><tbody>{''.join(rows)}</tbody></table>
<nav class="catalog-pages" aria-label="Catalog pages" hidden><button type="button" id="prev">← Previous</button><button type="button" id="next">Next →</button></nav>
</section>'''


def build():
    data = validate(json.loads(SNAPSHOT.read_text()))
    module_count, basic, version = data['total'], len(data['basic']), release_label(data)
    label = f'COMPUTE {version}' if version else 'COMPUTE'
    sections = project_sections(data)
    stimm = intro('STIMMVERK', 'VST3 instrument', 'STIMMVERK is a free vocal and speech synthesizer VST3 for Windows x64. Type a line, play one syllable per note or let a whole choir sing the words. Its voices draw on vintage speech chips and the Votrax VS-6.',
                  f'<div class="links"><a href="{MANUAL}">Player’s manual ↗</a><a href="{STIMM}#downloads">Downloads ↗</a></div>')
    stimm_demo = '''<div class="wrap" id="sound-demo" style="max-width:1000px;margin-bottom:clamp(36px,5vw,80px)"><iframe src="https://www.youtube-nocookie.com/embed/Klf36G87PGs" title="STIMMVERK sound demo" width="560" height="315" style="display:block;width:100%;height:auto;aspect-ratio:16/9;border:0" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; web-share; fullscreen" allowfullscreen></iframe></div>'''
    compute = intro('COMPUTE', 'Firmware / M-VAVE Black Box',
                    'Free, open-source firmware for guitar and bass. Build a rig from individual effects, play it on the Black Box and share your own designs through Community Library α.',
                    f'''<div class="links"><a href="{INSTALLER}">Install {label} ↗</a><a href="{INSTALLER}demo.html">Try the demo ↗</a><a href="#release">What’s new ↓</a><a href="llfx.html">LLFX library →</a><a href="{EDITOR}">Sound Editor ↗</a><a href="{COMPUTE}/blob/main/docs/LLP.md#pedal">Player’s guide ↗</a><a href="{COMPUTE}">Source ↗</a></div>''')
    compute += figure('compute-hero.webp', 'Illustration of the COMPUTE interface on a Black Box pedal', (560,420), 'pedal-panel')
    compute += sections['news'] + sections['compute'] + effects_preview() + sections['rig']
    compute += figure('compute-editor.png', 'PITSCHMASCHINE in Sound Editor with a 16-step pitch sequence', (1001,930), 'editor-panel')
    compute += pedal_filmstrip() + sections['live'] + sections['install'] + sections['status']
    llfx = intro('LLFX', 'Effects library',
                 'LLFX is the native effects format for <a href="compute.html">COMPUTE</a> on the M-VAVE Black Box. Each module contains the audio processing code and its controls. Install, update or remove individual effects in Sound Editor without reflashing the pedal.',
                 f'''<div class="links"><a href="#highlights">Highlights ↓</a><a href="#catalog">Official catalog ↓</a><a href="{COMMUNITY_EDITOR}">Community α ↗</a><a href="{EDITOR}#library">Sound Editor ↗</a><a href="{INSTALLER}demo.html">Demo Editor ↗</a><a href="{COMPUTE}/tree/main/sdk/llfx">LLFX SDK ↗</a></div>
<p class="attribution">{label} supports {module_count} effects in the Official library. The optional <a href="compute.html#basic-pack">Basic Pack</a> includes {basic}. To add one, open Library, select the module and install it, then add it to your chain. Each instance has its own settings and processing state. <a href="note-llfx.html">How LLFX works →</a></p>''')
    llfx += sections['community']
    active = {m['name'] for m in data['modules']}
    features = ''.join(
        f'<article class="module-feature"><div><p class="eyebrow">{kind}</p><h3>{name}</h3></div>'
        f'<div><p>{desc}</p>'
        + (f'<a href="{COMPUTE}/{"blob" if "." in folder else "tree"}/main/modules/pedal-effects/{folder}">{"Module details" if "." in folder else "Module source"} ↗</a>'
           if folder else '<a href="#catalog">Browse the catalog ↓</a>')
        + '</div></article>'
        for name, kind, desc, folder in MODULES if name in active or name == 'AMP MODELING')
    pages = {
        'index.html': ('VOLGASTIMME — Independent audio laboratory', 'Independent audio laboratory by Alex Knip. STIMMVERK vocal synthesis, COMPUTE firmware for the M-VAVE Black Box and native LLFX effects.', home(data)),
        'stimmverk.html': ('STIMMVERK — Free Vocal Synthesizer VST3 for Windows', 'Turn text into singing, electronic speech and polyphonic choirs with STIMMVERK, a free Windows x64 VST3 instrument inspired by the Votrax VS-6.', stimm + figure('stimmverk-voice.png', 'STIMMVERK voice panel and lyric editor', (1000,650), 'voice-panel') + stimm_demo + sections['stimm']),
        'compute.html': ('COMPUTE — M-VAVE Black Box Custom Firmware',
                         f'{label} for M-VAVE Black Box. Build a low-latency guitar or bass rig with {module_count} official effects and Community Library α.',
                         compute),
        'llfx.html': ('LLFX — COMPUTE Effects Library', f'Explore {module_count} official effects for COMPUTE, install independent effects from Community Library α or build your own with the LLFX SDK.', llfx + '<section class="wrap selected-modules" id="highlights"><h2>LLFX highlights</h2>' + features + f'<p class="attribution">The library includes original COMPUTE effects and adaptations from EttoreBox and OpenPocket. NEBELMASCHINE uses the NEBULA granular core. The <a href="{COMPUTE}/blob/main/NOTICE.md">project notices</a> and module sources list credits and licenses.</p></section>' + catalog(data)),
        'future.html': ('Future projects', 'Research into desktop effects and live sound processing.', intro('Future projects', 'Research', 'Experiments in circuit profiling, running LLFX in a DAW, time stretching and analog percussion modeling.') + sections['future']),
        'workbench.html': ('Workbench', 'Notes on designing and playing the instruments.', intro('Workbench', 'Laboratory notes', 'Design notes on speech synthesis, musical articulation and audio processing.') + '<section class="wrap workbench-index" aria-label="All notes">' + note_links() + '</section>'),
        **NOTES,
    }
    for filename, (title, desc, body) in pages.items():
        (ROOT / filename).write_text(layout(filename, title, desc, body, data), encoding='utf-8')

    urls = [canonical_url(filename) for filename in pages]
    # Public tools live on the project site. Verification files are never pages.
    urls += [INSTALLER, EDITOR, INSTALLER + 'chocolate.html']
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n' \
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' \
        + ''.join(f'  <url><loc>{escape(url)}</loc></url>\n' for url in urls) \
        + '</urlset>\n'
    (ROOT / 'sitemap.xml').write_text(sitemap, encoding='utf-8')
    (ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n', encoding='utf-8')


if __name__ == '__main__':
    build()
