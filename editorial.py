"""Editorial content for the static VOLGASTIMME site.

Add a Workbench note to NOTES with a stable filename, title, lead and HTML body.
Product chapters and Workbench notes share the same page layout.
"""

from html import escape

from distribution import EDITOR, INSTALLER, protocol

STIMM = 'https://github.com/alexknip-volgastimme/stimmverk-downloads'
COMPUTE = 'https://github.com/alexknip-volgastimme/compute-blackbox'
COMMUNITY = 'https://github.com/alexknip-volgastimme/COMPUTE-community'
COMMUNITY_EDITOR = EDITOR + '?source=community#library'
MANUAL = STIMM + '/blob/main/manual/USAGE.en.md'
HISTORY = 'https://www.juliensauctions.com/en/articles/florian-schneider-new-documents-reveal-the-dna-of-robot-pop'
SUPPORT = 'https://t.me/tribute/app?startapp=dVJH'
BOOSTY = 'https://boosty.to/volgastimme/donate'
SUPPORT_MENU = f'''<details class="support-menu"><summary><span>Donate</span> Support VOLGASTIMME</summary>
<div class="support-options"><a href="{SUPPORT}" aria-label="Tribute via Telegram">Tribute<img src="assets/telegram.svg" width="18" height="18" alt=""></a><a href="{BOOSTY}">Boosty<img src="assets/web.svg" width="18" height="18" alt=""></a></div></details>'''



def release_label(data):
    # A cached pre-release catalog cannot establish which build is Current.
    version = data['version']
    return version if protocol(version) >= (0, 9, 9) else None


def section(heading, text, anchor=''):
    section_id = f' id="{anchor}"' if anchor else ''
    return f'<section class="editorial-section wrap"{section_id}><h2>{heading}</h2><div class="editorial-body">{text}</div></section>'


def note(title, lead, body, links):
    source_links = ''.join(f'<a href="{url}">{label} ↗</a>' for label, url in links)
    return (title, lead, f'''<article class="note-page"><header class="note-header"><span class="eyebrow">Workbench</span><h1>{title}</h1><p>{lead}</p></header><div class="note-body">{body}<div class="note-sources"><span class="eyebrow">Sources and further reading</span><div class="links">{source_links}</div></div><a class="text-link" href="workbench.html">← All Workbench notes</a></div></article>''')

NOTES = {
    'note-vs6.html': note('Reconstructing the Votrax VS-6', 'Tuning a five-stage vocal tract against recordings of the original instrument.', '''<p>The VS-6 used a five-stage analogue resonator tract. STIMMVERK’s VT06 model reconstructs that signal path from Richard Gagnon’s patent; VT06HF extends the bandwidth and uses a different output EQ.</p><p>The player’s manual describes using recordings to tune the resonances, their movement and the consonants. In a German count, a slightly longer hiss in <em>zwei</em> can shift the vowel against the beat. In <em>drei</em>, the second formant rises over roughly 10–20 milliseconds: measurements located the transition, with the final adjustment made by ear.</p><p>Florian Schneider’s correspondence with Gagnon also describes sending another musical source through a speech synthesizer’s vocal tract. That idea informed STIMMVERK’s EXT INPUT, where an incoming sound supplies the carrier and harmony.</p>''', [('Player’s manual', MANUAL+'#how-the-models-were-developed'), ('Letters and diagrams', HISTORY)]),
    'note-latency.html': note('Audio latency in COMPUTE', 'Measuring the delay between the pedal’s input and output.', '''<p>Pick a string and listen for the attack. The time it takes to travel from the analog input to the analog output includes conversion at both ends, buffering and any delay introduced by the effects.</p>
<h2>How long does a note take?</h2>
<p>At 48 kHz, each sample lasts about 21 microseconds. In a hardware test with three effects active and an eight-frame buffer, all four impulses reached the output 38 samples later. That’s <strong>0.792 ms</strong> after subtracting the delay of the RME reference path.</p>
<p>Drives and filters can process the same block in sequence. A pitch shifter may need to collect part of a note first. The BASE LATENCY readout describes the engine’s contribution, so the complete rig can take longer.</p>
<h2>What happens between presets?</h2>
<p>A gap when changing rigs is a separate measurement. A demanding preset may need a larger buffer. On Legacy hardware, COMPUTE can now keep the audio clock running through that change.</p>
<p>We recorded a continuous tone through a Black Box Legacy with an RME Fireface UCX. In the through path, changing from eight to sixteen frames interrupted the output for an average of 45 ms with the earlier method and 4 ms with the new one. Going back took 45.78 ms and 3 ms respectively.</p>
<p>These figures isolate the buffer change during development of 0.9.9-alpha. Loading effects and preparing a new chain can add time. MINIMAL waits for a pause in your playing before automatically reducing the buffer.</p>''', [('COMPUTE README', COMPUTE+'#ll-modular-engine'), ('Bench records', COMPUTE+'/blob/main/docs/BENCH.md')]),
    'note-llfx.html': note('The LLFX module format', 'How the pedal loads an effect and exposes its controls.', '''<p>An LLFX package carries a native effect implementation together with controls and parameter descriptors. The host loads compatible executable code, allocates state for each instance and exposes its controls on the pedal and in the browser editor.</p><p>Modules can be installed, updated and removed independently of the firmware. The engine checks compatibility and available resources; the number of effects in the catalog is not the number that can necessarily run in one chain.</p><p>LLFX is distinct from an effect preset or a model capture. Micro presets recall settings for a compatible module, while LLP presets describe a complete rig. The library includes original work alongside effects adapted from other projects; the source tree records their licenses and credits.</p>''', [('Community Library α', COMMUNITY_EDITOR), ('Submit an effect', COMMUNITY+'/blob/main/CONTRIBUTING.md'), ('LLFX SDK', COMPUTE+'/tree/main/sdk/llfx'), ('COMPUTE README', COMPUTE+'#llfx--the-effects-library'), ('Credits and licenses', COMPUTE+'/blob/main/NOTICE.md')]),
    'note-articulation.html': note('Articulation and polyphony in STIMMVERK', 'Playing a phrase syllable by syllable and spreading a chord across voices.', '''<p>In syllable mode, each keystroke advances to the next syllable and a held note can sustain its vowel. SPEAK can run a phrase while a key is held; NEWSPEAK advances phoneme by phoneme. Chord entrances can share or restart articulation according to the selected mode.</p><p>Unison lets several voice layers share a note. Choir staggers their consonant entrances, Detune spreads their pitches, and Image places them across the stereo field. A word beginning with an <em>s</em> makes the timing especially audible before the voices settle into a vowel.</p><p>Shift moves the vocal formants without changing the played melody. In MIDI CH2 mode, one MIDI part controls articulation while another supplies harmony, so a chord can change within a held vowel.</p>''', [('Player’s manual', MANUAL+'#text-and-performance'), ('Sound controls', MANUAL+'#sound-controls'), ('MIDI CH2', MANUAL+'#midi-ch2')]),
}

NOTE_ORDER = list(NOTES)


def note_links(files=NOTE_ORDER):
    return '<div class="notes-list">' + ''.join(f'<a class="note-row" href="{f}"><strong>{NOTES[f][0]}</strong><span>{NOTES[f][1]}</span></a>' for f in files) + '</div>'


MODULES = [
    ("PITSCHMASCHINE", "Pitch / sequencing", "Polyphonic and classic mono pitch shifting with an editable pitch sequencer, tempo, attack retrigger and momentary foot-controlled glide.", "pitschmaschine"),
    ("STEREO VCF", "Envelope filter / stereo modulation", "Put the filter after a drive, choose LP24 and turn up ENV. The envelope follows your clean input, so picking harder still opens the filter even with the drive turned all the way up. Sync the LFO to the song and raise WIDTH to offset the left and right sweeps.", "stereo-vcf.c"),
    ("AMPERE DISTORTION", "Circuit Profiling · original design", "A measurement-based model of a one-off, hand-built distortion pedal. Its asymmetric clipping and response to picking dynamics follow the original circuit.", "ampere-distortion"),
    ("SYNFORMER24", "Multiband synthesis", "An experimental 24-band waveshaping and approximate resynthesis instrument, with per-band oscillatory release, drift and a resonant filter. It follows the spectrum rather than detecting individual notes.", "POLY24.md"),
    ("AMP MODELING", "Guitar amplifiers", "Hardware-based models of the Marshall JVM, Mesa/Boogie Dual Rectifier, Peavey 5150 and Bogner Ecstasy capture the character of their preamp channels and power stages.", None),
    ("MUFF PRO", "Circuit Profiling · original design", "Based on a modified Sovtek Big Muff, with two interacting clipping stages, a measured RAT-style filter, optional Sovtek tone stack and a separate dry blend.", "MUFF-PRO.md"),
    ("NEBELMASCHINE", "Granular / freeze", "A stereo cloud of up to 48 overlapping grains. Density, pitch, grain position, reverse probability, pan and regenerative feedback shape the texture; freeze can be held or latched.", "nebelmaschine"),
    ("MISTRESS", "Circuit Profiling · flanger", "Based on measurements of an analog flanger pedal. Swept bucket-brigade-style delay, resonant feedback, a fixed Filter mode, Manual and optional stereo movement.", "ELADY.md"),
    ("SPEKTRALMASCHINE", "Additive synthesis · experimental", "Captures a spectrum and resynthesizes up to 32 partials, with spectral glide, moving stereo positions, a variable partial count and a momentary hold. CPU1 renders the wet signal.", "SPEKTRALMASCHINE.md"),
    ("HARMONIK FUZZ", "Circuit Profiling · original design", "A measured model of a hand-built, four-knob Harmonic Percolator-derived fuzz. The coupled nonlinear stages reproduce its asymmetric clipping and approximate the pedal’s recovery after overload.", "harmonik-fuzz"),
    ("STRECKWERK", "Loop / granular stretch", "Captures a fragment on an attack and transforms it into overlapping loops, granular stretches or sustained pads. Variable windows, random stretch and retrigger make the captured sound playable.", "streckwerk"),
    ("CABINET", "Speaker / room modeling", "11 guitar and bass cabinets with 58 cabinet and mic combinations. Shift the cabinet resonances, shape the lows and highs, and adjust the width and pre-delay of stereo room reflections. Compact filters keep CPU use low.", "cabinet"),
    ("STIMMASCHINE", "Formant / articulation", "External-input formant processing with attack-triggered TALK articulation and a tempo-synchronized or free-running shift LFO.", "stimmaschine"),
    ("CHORUS BBD", "Circuit Profiling · modulation", "Based on measurements of a hand-built bucket-brigade chorus. The model follows its uneven delay sweep and the loss of high frequencies at longer delay times. Optional stereo expansion extends the original mono circuit.", "chorus-bbd.c"),
    ("OCTAVER", "Monophonic pitch tracking", "A new BACF/YIN hybrid tracker with two suboctaves and an upper octave. An extended Bass mode tracks down to A0 (27.5 Hz). The dry signal remains immediate.", "OCTAVER.md"),
    ("PLATFORM", "Amplifier · original design", "An ideal clean amp for both external pedals and COMPUTE’s built-in effects. Choose from three tone stacks and dial in just enough gain to reach the edge of breakup. Switch on Jazz to keep the EQ and bypass the nonlinear stages.", "platform.c"),
    ("QUADRAMASCHINE", "Polyphonic harmonizer / wavefolder", "Shift whole chords or harmonize a melody in key. Set the interval, level and pan of each of the four voices. DRIVE and FOLD shape each voice before the mix.", "quadramaschine"),
    ("GLITSCHMASCHINE", "Glitch / freeze", "Rhythmic grains and frames, stutter, freeze and live degradation. Tempo synchronization and momentary or latched footswitch control make the capture part of a performance.", "glitschmaschine"),
    ("TOMMY OD", "Circuit Profiling · overdrive", "A distant cousin of the Tube Screamer. Choose from three asymmetrical clipping modes — 2N7000 MOSFET, 3+1 germanium (1N34A) and 1+2 silicon (1N914). Blend in the dry signal to keep the attack.", "tommy-od"),
    ("REPEAT", "Rhythmic repetition", "Foot-controlled stereo sample repetition, with grid variation, pitch and decay, wet filtering and momentary, latch or periodic automatic triggering.", "repeat.md"),
    ("ROTORMASCHINE", "Rotary modulation", "Inspired by the Dynacord CLS-222 rotary simulator and Yamaha RA-100 / RA-200 rotating speaker cabinets. Two independently accelerating rotors, stereo motion, Doppler and adjustable inertia, with foot-controlled speed switching.", "rotormaschine.c"),
    ("SCHWARZLOCH", "Reverb", "Modulated stereo Plate, Hall and Blackhole reverbs. Decay, damping and modulation shape a sustained space; CPU0 renders the wet signal.", "schwarzloch"),
    ("RED LLAMA", "Circuit Profiling · CMOS overdrive", "A native circuit model of the CMOS-based Red Llama overdrive, fitted and tested against published measurements of a physical Musikding DIY clone. Version 2 uses 2× oversampling for both nonlinear stages.", "red-llama.c"),
    ("TRANSPOSE", "Polyphonic pitch", "Shift a chord up or down by up to an octave, with an attack control and dry/wet blend.", "transpose.json"),
    ("CHORUS ENSEMBLE", "Multi-voice modulation", "Up to six voices driven by one LFO, with DECOUPLE for phase and delay spread, feedback, stereo width, tone and a clean low-frequency band.", "CHORUS-ENSEMBLE.md"),
    ("ROTOVIBE", "Optical modulation", "Optical Uni-Vibe-inspired chorus and vibrato, with foot-controlled speed changes, ramp and optional stereo movement.", "optical-vibe.json"),
    ("MIC PRE", "Vocal / utility", "Clean digital gain up to +48 dB, a single vocal EQ control voiced for a dynamic microphone such as the SM58, and adjustable compression.", "mic-pre.json"),
]


def project_sections(data):
    stimm = section('Playing text', '<p>Type a line in English, German, Russian or French. Play one note per syllable for a singing voice, or step through individual phonemes in NEWSPEAK. In SPEAK mode a held note triggers the whole phrase with natural speech intonation or a fixed robotic pitch.</p>')
    stimm += section('Origins', f'''<p>For Florian Schneider of Kraftwerk, the Votrax VS-6 was part of a long search for a way to play an electronic voice as a musical instrument. In his letters to Votrax engineer Richard Gagnon, he described giving another synthesizer a voice by feeding its sound through a synthetic vocal tract. That search eventually led Schneider to the Robovox. The idea behind the Robovox inspired me to build STIMMVERK.</p><p><a href="{HISTORY}">Letters and diagrams from the Gagnon archive ↗</a></p>''')
    stimm += '''<div class="stimm-studies wrap">
<img src="assets/stimmverk-studies/panels.webp" width="491" height="747" loading="lazy" decoding="async" alt="Four pale panels crossed by a broken red line">
<img src="assets/stimmverk-studies/profiles.webp" width="491" height="748" loading="lazy" decoding="async" alt="Overlapping vocal profiles in ivory, gray and red">
</div>'''
    stimm += section('Voice models', f'''<p><strong>VOICE</strong> is a singing formant synthesizer with roots in JIANT, Felucca and FM-1. <strong>VT06</strong> reconstructs the five-stage vocal tract of the Votrax VS-6. <strong>VT06HF</strong> extends its bandwidth and uses a different output EQ.</p><p><strong>SV01</strong> models the Votrax SC-01 speech chip. <strong>SV02</strong> models the SSI-263A. These two voices need separate ROM data, which the distribution excludes.</p><p><a href="{MANUAL}#voice-models">Voice models in the manual ↗</a></p>''')
    stimm += section('Reconstructing the VS-6', '''<p>The Votrax VS-6 was a rack-mounted speech synthesizer with a complex analogue vocal tract spread across multiple circuits. To build VT06, I worked from the principles behind those circuits and drew on Florian Schneider’s letters to Votrax engineer Richard Gagnon. I tuned the model by ear against recordings of the original instrument.</p><p><a href="note-vs6.html">How the model was tuned →</a></p>''')
    stimm += '''<div class="stimm-studies wrap">
<img src="assets/stimmverk-studies/signal.webp" width="573" height="629" loading="lazy" decoding="async" alt="Parallel signal paths converging on a red mark">
<img src="assets/stimmverk-studies/formants.webp" width="570" height="616" loading="lazy" decoding="async" alt="Overlapping formant curves beside a vertical red bar">
</div>'''
    stimm += section('The machine choir', '''<p>Each note triggers one syllable. Its vowel lasts as long as the key is held. Unison layers voices on a note. Choir staggers their consonants, Detune spreads their pitches, and Image places them across the stereo field.</p><p><a href="note-articulation.html">Articulation and polyphony →</a></p>''')
    stimm += section('External input', f'''<p>A sustained Orchestron Choir or Strings chord at the sidechain input supplies the tone and harmony. Notes played into STIMMVERK articulate the words. MIDI CH2 also lets separate MIDI parts control articulation and harmony.</p><p><a href="{MANUAL}#external-input">External input in the manual ↗</a></p>''')
    stimm += section('Availability', f'''<p>STIMMVERK 1.0 is a VST3 instrument for Windows x64. Download the Windows installer from the project page, along with source code, checksums and documentation.</p><div class="links"><a href="{STIMM}#downloads">Download STIMMVERK ↗</a><a href="{MANUAL}">Player’s manual ↗</a></div>{SUPPORT_MENU}''', 'availability')

    stimm += section('Press', '''<p><a href="https://bedroomproducersblog.com/2026/12/17/stimmverk-vocal-synth/">Bedroom Producers Blog ↗</a><br>Play Kraftwerk-style robot vocals with STIMMVERK, a FREE synth for Windows</p><p><a href="https://www.gearnews.com/stimmverk-free-plugins/">Gearnews ↗</a><br>Free Plugins of the Week · STIMMVERK, VORLAN, loadNgo</p>''', 'press')

    version, total, basic = release_label(data), data['total'], len(data['basic'])
    names = {m['id']: escape(m['name']) for m in data['modules']}
    contents = ', '.join(names[i] for i in data['basic'])
    docs = COMPUTE + '/blob/main/docs/'
    news = section('What’s new in 0.9.9-alpha', '''
<p><strong>CHAIN</strong> shows up to eight effects in two rows. Turn PARA to move through a longer chain. The display scrolls one row at a time.</p>
<p><strong>MINIMAL</strong> learns how much processing power your rig needs as you play. When a smaller buffer will work, it waits for a break in the phrase before switching. On Legacy pedals, the audio clock can keep running during a buffer change, shortening the gap between sounds.</p>
<p>Some demanding rigs can still pause when switching presets or scenes. <a href="note-latency.html">Read the hardware measurements →</a></p>''', 'release')
    compute = section('Experimental sound', '''
<p><strong>PITSCHMASCHINE</strong> shifts a held chord through a 16-step sequence. With retrigger enabled, each new pick attack starts the pattern again.</p>
<p>Freeze a chord in <strong>NEBELMASCHINE</strong> and play a melody over the moving grains. The dry signal stays live while the grains spread across the stereo field.</p>
<p><strong>STRECKWERK</strong> stretches the attack of a note into a sustained pad. <strong>SPEKTRALMASCHINE</strong> rebuilds a sound from up to 32 moving partials. <strong>SYNFORMER24</strong> reshapes the input across 24 bands with waveshaping and a resonant filter.</p>
<p><a href="llfx.html#highlights">Explore the instruments →</a></p>''', 'experimental-sound')
    compute += section('Circuit Profiling', f'''
<p><strong>Authentic, yet lightweight.</strong> Pair a modeled amp with CABINET. Its compact filters leave the second core available for other effects.</p>
<p>Circuit Profiling combines schematics with measurements of real pedals and amplifiers. <strong>CHORUS BBD</strong> follows the uneven sweep of a hand-built analog chorus, right down to the loss of treble at longer delay times. A stereo mode extends the original mono design.</p>
<p><strong>AMPERE DISTORTION</strong> started as a one-off, hand-built pedal. The model reproduces the original circuit’s asymmetric clipping. GAIN and BASS feed the same clipping stage, so the bass control changes how hard the low strings distort.</p>
<p>Hardware-based amp models cover clean, crunch and high-gain tones. <strong>PLATFORM</strong> offers three tone stacks for clean sounds and the edge of breakup. <strong>CRUNCH 88 AMP</strong> models the X88R crunch channel. <strong>RECTO AMP</strong> and <strong>PV52 AMP</strong> capture the high-gain character of the Mesa/Boogie Dual Rectifier and Peavey 5150 heads.</p>
<div class="links"><a href="llfx.html#highlights">Explore the models →</a><a href="{COMPUTE}/blob/main/modules/pedal-effects/README.md#ampere-distortion">Inside AMPERE DISTORTION ↗</a></div>''', 'circuit-profiling')
    compute += section('Audio engine &amp; latency', '''
<p>The 48 kHz LL Modular Engine processes compatible effects in the same audio block. Several drives and filters can run in series without adding a buffer of delay at every stage.</p>
<p>A hardware test with three effects active and an eight-frame buffer measured <strong>38 samples (0.792 ms)</strong> from analog input to analog output. All four test impulses returned the same result.</p>
<p>Choose <strong>MINIMAL</strong> for the quickest response or <strong>AUTO SAFE</strong> for more processing headroom. Sound Editor shows <strong>BASE LATENCY</strong>. Additional effect latency may apply.</p>
<p><a href="note-latency.html">How latency was measured →</a></p>''', 'audio-engine')

    compute += section('Community Library α', f'''
<p>Try effects by independent developers directly on your Black Box. In Sound Editor, open <strong>Library</strong> and switch from <strong>Official</strong> to <strong>Community α</strong>. Pick an effect, choose <strong>Install</strong>, then <strong>Add</strong> to play it in your rig.</p>
<p>Each effect comes with its own controls for the pedal and editor. You can install it without reflashing the pedal or creating an account.</p>
<div class="links"><a href="{COMMUNITY_EDITOR}">Browse Community Library ↗</a><a href="llfx.html#community">Build and share an effect →</a></div>''', 'community')
    community = section('Community Library α', f'''
<p>Search by effect, category or developer. Open <strong>Details</strong> to check memory use and follow the link to the developer’s project. Community effects may be experimental.</p>
<p>Building your own effect? Start with the stereo trim example in the submission guide. Define the controls once for the pedal and Sound Editor, test the sound in COMPUMULATOR and submit your source for review.</p>
<div class="links"><a href="{COMMUNITY_EDITOR}">Browse Community Library ↗</a><a href="{COMMUNITY}/blob/main/CONTRIBUTING.md">Submit an effect ↗</a><a href="{COMMUNITY}/issues/new?template=suggest-an-effect.yml">Suggest an effect ↗</a></div>''', 'community')
    rig = section('Build a signal chain', f'''
<p>For bass, split the signal before a fuzz. Keep one path clean, put <strong>MUFF PRO</strong> on the other and blend both at <strong>MERGE</strong>. The clean path keeps the attack and low end intact.</p>
<p>A chain holds up to 16 effects in series or 14 with SPLIT and MERGE, depending on processing power and memory. The <a href="{EDITOR}#library">Official library</a> offers {total} effects you can install individually. The optional Basic Pack includes {basic}.</p>
<details id="basic-pack"><summary>What’s in the Basic Pack?</summary><p>{contents}.</p></details>''')
    rig += section('Sound Editor', f'''
<p>Drag effects between parallel paths, edit individual steps in a pitch sequence and switch scenes in the browser. Connect the pedal over USB or Bluetooth. <a href="{EDITOR}#copilot">Copilot</a> keeps performance controls together on one screen.</p>
<p>The Demo Editor runs on a virtual pedal and saves edits in the browser. The demo is silent.</p>
<div class="links"><a href="{INSTALLER}demo.html">Try the demo ↗</a><a href="{EDITOR}">Open Sound Editor ↗</a></div>''')
    live = section('Playing live', f'''
<p>Keep the amp and cabinet on for a whole song. Start clean in scene A, add chorus in B, switch to drive in C and bring in delay for the solo in D. Each scene switches effects on or off within the same preset, sharing the routing and knob settings.</p>
<p>Tap HOME to enter LIVE. The two footswitches step through scenes or presets. A long press on the right switch can trigger a pitch glide or freeze a loop. Hold both switches for the tuner.</p>
<p>Each bank holds 40 presets. Sound Editor manages up to eight banks, subject to available space. Micro presets recall settings for a single effect.</p>
<p><a href="{docs}LLP.md#pedal">Player’s guide ↗</a></p>''')
    live += section('MIDI and USB Audio', f'''
<p>Map an expression pedal to several parameters, sync a sequence to MIDI Clock or switch scenes over USB or Bluetooth MIDI.</p>
<p>The <a href="{INSTALLER}chocolate.html">Chocolate Editor</a> sets up M-VAVE Chocolate Plus and supported original Chocolate controllers. With the Scenes template, A–D select scenes while the Black Box footswitches change presets.</p>
<p>Record the dry input, the signal after the gate or the processed stereo output over USB. Route a recorded take back through the pedal to try a different rig. Disable monitoring on the return track to avoid feedback.</p>
<div class="links"><a href="{docs}MIDI-CONTROL.md">MIDI control ↗</a><a href="{docs}CHOCOLATE.md">Chocolate setup ↗</a><a href="{docs}LLP.md#usb-audio">USB routing ↗</a></div>''')
    live += section('Cabinet modeling, IRs and NAM', f'''
<p><strong>CABINET</strong> is COMPUTE’s own speaker cabinet modeler. Choose from 58 cabinet and mic combinations across 11 guitar and bass cabinets. Compact filters keep CPU use low and leave the second core free for other effects.</p>
<p>Move the cabinet resonances up or down with <strong>SHIFT</strong>. Add low-end punch with <strong>THUMP</strong>, brighten the top end with <strong>AIR</strong> and trim the lows with <strong>LOW CUT</strong>. Dial in stereo room reflections with adjustable width and pre-delay.</p>
<p><strong>CAB IR</strong> loads speaker impulse responses. The experimental Neural Amp Modeler (NAM) module plays compatible 48 kHz A2-Lite captures. Import files locally or connect Sound Editor to TONE3000. Installed captures and impulses work offline.</p>
<p><a href="{COMPUTE}#models-and-impulses">Model compatibility ↗</a></p>''')
    label = f'COMPUTE {version}' if version else 'COMPUTE'
    options = '<p>Choose <strong>Current</strong> for 0.9.9-alpha or <strong>Previous</strong> for 0.9.7.</p>' if version in (None, '0.9.9-alpha') else ''
    install = section('Install COMPUTE', f'''
{options}
<p>The installer automatically detects Legacy and Modern Black Box revisions. Connect the pedal over USB and open the installer in desktop Chrome or Edge. Choose <strong>Connect</strong>, allow MIDI and SysEx access, then select <strong>Install COMPUTE</strong>.</p>
<p>Keep USB and power connected until verification finishes.</p>
<div class="links"><a href="{INSTALLER}">Install {label} ↗</a><a href="{COMPUTE}">Source code ↗</a></div>''', 'development')

    questions = [
        ('How many effects fit on the pedal?', 'Capacity depends on the size of the effects, banks, impulses and models. The Memory tab in Sound Editor shows the available space.'),
        ('Can effects be added separately?', f'Yes. Open the <a href="{EDITOR}#library">Library</a> to install or update individual LLFX effects. The firmware stays in place.'),
        ('Does the editor work on a phone?', 'Chrome on Android supports Web Bluetooth. First pairing can time out. Bluefy and the beacio extension on iOS are experimental.'),
        ('How are new effects built?', f'The <a href="{COMPUTE}/tree/main/sdk/llfx">LLFX SDK</a> covers audio processing, controls and packaging.'),
        ('Who develops COMPUTE?', 'COMPUTE is an independent, open-source project by Alex Knip (VOLGASTIMME), licensed under GPL-3.0-only and unaffiliated with M-VAVE.'),
    ]
    status = section('Frequently asked questions', ''.join(
        f'<details><summary>{question}</summary><p>{answer}</p></details>' for question, answer in questions), 'faq')

    future = section('LLFX on the desktop', '<p>Research into hosting LLFX modules in a DAW covers running several modules in series and splitting the signal between parallel paths.</p>')
    future += section('Circuit Profiling', '<p>We’re extending Circuit Profiling to more guitar and bass hardware. The first drive, amp and chorus models are already in the <a href="llfx.html#highlights">LLFX library</a>.</p><p><a href="compute.html#circuit-profiling">Circuit Profiling →</a></p>')
    future += section('Time stretching', f'<p>STRECKWERK explores the artifacts of stretching a note during live playing. The existing <a href="{COMPUTE}/tree/main/modules/pedal-effects/streckwerk">LLFX implementation</a> captures a short fragment on the attack and plays it back as a loop or a granular stretch.</p>')
    future += section('Analog modeling drum machine', '<p>An analog-modeling drum machine built around an original resynthesis engine, with adjustable drum sounds and pattern sequencing.</p>')
    return {'news': news, 'community': community, 'stimm': stimm, 'compute': compute, 'rig': rig, 'live': live, 'install': install, 'status': status, 'future': future}
