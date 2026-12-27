"""Editorial content for the static VOLGASTIMME site.

Add a Workbench note to NOTES with a stable filename, title, lead and HTML body.
Product chapters and Workbench notes share the same page layout.
"""

from html import escape

from distribution import EDITOR, INSTALLER

STIMM = 'https://github.com/alexknip-volgastimme/stimmverk-downloads'
COMPUTE = 'https://github.com/alexknip-volgastimme/compute-blackbox'
MANUAL = STIMM + '/blob/main/manual/USAGE.en.md'
HISTORY = 'https://www.juliensauctions.com/en/articles/florian-schneider-new-documents-reveal-the-dna-of-robot-pop'
SUPPORT = 'https://t.me/tribute/app?startapp=dVJH'
BOOSTY = 'https://boosty.to/volgastimme/donate'
SUPPORT_MENU = f'''<details class="support-menu"><summary><span>Donate</span> Support VOLGASTIMME</summary>
<div class="support-options"><a href="{SUPPORT}" aria-label="Tribute via Telegram">Tribute<img src="assets/telegram.svg" width="18" height="18" alt=""></a><a href="{BOOSTY}">Boosty<img src="assets/web.svg" width="18" height="18" alt=""></a></div></details>'''



def section(heading, text, anchor=''):
    section_id = f' id="{anchor}"' if anchor else ''
    return f'<section class="editorial-section wrap"{section_id}><h2>{heading}</h2><div class="editorial-body">{text}</div></section>'


def note(title, lead, body, links):
    source_links = ''.join(f'<a href="{url}">{label} ↗</a>' for label, url in links)
    return (title, lead, f'''<article class="note-page"><header class="note-header"><span class="eyebrow">Workbench</span><h1>{title}</h1><p>{lead}</p></header><div class="note-body">{body}<div class="note-sources"><span class="eyebrow">Sources and further reading</span><div class="links">{source_links}</div></div><a class="text-link" href="workbench.html">← All Workbench notes</a></div></article>''')

NOTES = {
    'note-vs6.html': note('Reconstructing the Votrax VS-6', 'Tuning a five-stage vocal tract against recordings of the original instrument.', '''<p>The VS-6 used a five-stage analogue resonator tract. STIMMVERK’s VT06 model reconstructs that signal path from Richard Gagnon’s patent; VT06HF extends the bandwidth and uses a different output EQ.</p><p>The player’s manual describes using recordings to tune the resonances, their movement and the consonants. In a German count, a slightly longer hiss in <em>zwei</em> can shift the vowel against the beat. In <em>drei</em>, the second formant rises over roughly 10–20 milliseconds: measurements located the transition, with the final adjustment made by ear.</p><p>Florian Schneider’s correspondence with Gagnon also describes sending another musical source through a speech synthesizer’s vocal tract. That idea informed STIMMVERK’s EXT INPUT, where an incoming sound supplies the carrier and harmony.</p>''', [('Player’s manual', MANUAL+'#how-the-models-were-developed'), ('Letters and diagrams', HISTORY)]),
    'note-latency.html': note('Audio latency in COMPUTE', 'Measuring the delay between the pedal’s input and output.', '''<p>COMPUTE processes audio at 48 kHz. Its MINIMAL policy adapts the DMA setting to the active graph, while FIXED offers a choice of frame counts. Compatible synchronous modules process the current block; some wet paths and algorithms have different timing requirements.</p><p>The buffer size determines how many samples the engine handles at a time. A pitch shifter may also need to collect a window of sound before it can return a note. Measuring from the analogue input to the analogue output includes that processing time and the delay through both converters.</p><p>One preliminary hardware measurement reported 38 samples, or 0.792 ms, with three effects active at 48 kHz and DMA8, after subtracting the RME reference offset. All four test impulses returned the same delay. Changing the chain or the DMA setting changes the result. Hardware testing continues.</p>''', [('COMPUTE README', COMPUTE+'#ll-modular-engine'), ('Bench records', COMPUTE+'/blob/main/docs/BENCH.md')]),
    'note-llfx.html': note('The LLFX module format', 'How the pedal loads an effect and exposes its controls.', '''<p>An LLFX package carries a native effect implementation together with controls and parameter descriptors. The host loads compatible executable code, allocates state for each instance and exposes its controls on the pedal and in the browser editor.</p><p>Modules can be installed, updated and removed independently of the firmware. The engine checks compatibility and available resources; the number of effects in the catalog is not the number that can necessarily run in one chain.</p><p>LLFX is distinct from an effect preset or a model capture. Micro presets recall settings for a compatible module, while LLP presets describe a complete rig. The library includes original work alongside effects adapted from other projects; the source tree records their licenses and credits.</p>''', [('LLFX SDK', COMPUTE+'/tree/main/sdk/llfx'), ('COMPUTE README', COMPUTE+'#llfx--the-effects-library'), ('Credits and licenses', COMPUTE+'/blob/main/NOTICE.md')]),
    'note-articulation.html': note('Articulation and polyphony in STIMMVERK', 'Playing a phrase syllable by syllable and spreading a chord across voices.', '''<p>In syllable mode, each keystroke advances to the next syllable and a held note can sustain its vowel. SPEAK can run a phrase while a key is held; NEWSPEAK advances phoneme by phoneme. Chord entrances can share or restart articulation according to the selected mode.</p><p>Unison lets several voice layers share a note. Choir staggers their consonant entrances, Detune spreads their pitches, and Image places them across the stereo field. A word beginning with an <em>s</em> makes the timing especially audible before the voices settle into a vowel.</p><p>Shift moves the vocal formants without changing the played melody. In MIDI CH2 mode, one MIDI part controls articulation while another supplies harmony, so a chord can change within a held vowel.</p>''', [('Player’s manual', MANUAL+'#text-and-performance'), ('Sound controls', MANUAL+'#sound-controls'), ('MIDI CH2', MANUAL+'#midi-ch2')]),
}

NOTE_ORDER = list(NOTES)


def note_links(files=NOTE_ORDER):
    return '<div class="notes-list">' + ''.join(f'<a class="note-row" href="{f}"><strong>{NOTES[f][0]}</strong><span>{NOTES[f][1]}</span></a>' for f in files) + '</div>'


MODULES = [
    ("PITSCHMASCHINE", "Pitch / sequencing", "Polyphonic and classic mono pitch shifting with an editable pitch sequencer, tempo, attack retrigger and momentary foot-controlled glide.", "pitschmaschine"),
    ("AMPERE DISTORTION", "Circuit Profiling · original design", "A measurement-based model of a one-off, hand-built distortion pedal. Its asymmetric clipping and response to picking dynamics follow the original circuit.", "ampere-distortion"),
    ("POLY24", "Multiband synthesis", "An experimental 24-band waveshaping and approximate resynthesis instrument, with per-band oscillatory release, drift and a resonant filter. It follows the spectrum rather than detecting individual notes.", "POLY24.md"),
    ("AMP MODELING", "Guitar amplifiers", "Hardware-based models of the Marshall JVM, Mesa/Boogie Dual Rectifier, Peavey 5150 and Bogner Ecstasy capture the character of their preamp channels and power stages.", None),
    ("MUFF PRO", "Circuit Profiling · original design", "Based on a modified Sovtek Big Muff, with two interacting clipping stages, a measured RAT-style filter, optional Sovtek tone stack and a separate dry blend.", "MUFF-PRO.md"),
    ("NEBELMASCHINE", "Granular / freeze", "A stereo cloud of up to 48 overlapping grains. Density, pitch, grain position, reverse probability, pan and regenerative feedback shape the texture; freeze can be held or latched.", "nebelmaschine"),
    ("MISTRESS", "Circuit Profiling · flanger", "Based on measurements of an analog flanger pedal. Swept bucket-brigade-style delay, resonant feedback, a fixed Filter mode, Manual and optional stereo movement.", "ELADY.md"),
    ("SPEKTRALMASCHINE", "Additive synthesis · experimental", "Captures a spectrum and resynthesizes up to 32 partials, with spectral glide, moving stereo positions, a variable partial count and a momentary hold. CPU1 renders the wet signal.", "SPEKTRALMASCHINE.md"),
    ("HARMONIK FUZZ", "Circuit Profiling · original design", "A measured model of a hand-built, four-knob Harmonic Percolator-derived fuzz. The coupled nonlinear stages reproduce its asymmetric clipping and approximate the pedal’s recovery after overload.", "harmonik-fuzz"),
    ("STRECKWERK", "Loop / granular stretch", "Captures a fragment on an attack and transforms it into overlapping loops, granular stretches or sustained pads. Variable windows, random stretch and retrigger make the captured sound playable.", "streckwerk"),
    ("CABINET", "Speaker / room modeling", "Eight guitar and bass cabinets, 50 fitted close-mic voices and adjustable stereo early room reflections. A compact filter model, with the room path inactive at zero Room.", "cabinet"),
    ("STIMMASCHINE", "Formant / articulation", "External-input formant processing with attack-triggered TALK articulation and a tempo-synchronized or free-running shift LFO.", "stimmaschine"),
    ("CHORUS BBD", "Circuit Profiling · modulation", "Based on measurements of a hand-built bucket-brigade chorus. The model follows its uneven delay sweep and the loss of high frequencies at longer delay times. Optional stereo expansion extends the original mono circuit.", "chorus-bbd.c"),
    ("OCTAVER", "Monophonic pitch tracking", "A new BACF/YIN hybrid tracker with two suboctaves and an upper octave. An extended Bass mode tracks down to A0 (27.5 Hz). The dry signal remains immediate.", "OCTAVER.md"),
    ("PLATFORM", "Amplifier · original design", "An ideal clean amp for both external pedals and COMPUTE’s built-in effects. Choose from three tone stacks and dial in just enough gain to reach the edge of breakup. Switch on Jazz to keep the EQ and bypass the nonlinear stages.", "platform.c"),
    ("QUADRAMASCHINE", "Polyphonic harmonizer / wavefolder", "Shift whole chords or harmonize a melody in key. Set the interval, level and pan of each of the four voices. DRIVE and FOLD shape each voice before the mix.", "quadramaschine"),
    ("GLITSCHMASCHINE", "Glitch / freeze", "Rhythmic grains and frames, stutter, freeze and live degradation. Tempo synchronization and momentary or latched footswitch control make the capture part of a performance.", "glitschmaschine"),
    ("TOMMY OD", "Circuit Profiling · overdrive", "Our take on a very distant cousin of the Tube Screamer. Choose from three asymmetrical clipping modes — 2N7000 MOSFET, 3+1 germanium (1N34A) and 1+2 silicon (1N914). Blend in the dry signal to keep the attack.", "tommy-od"),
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

    version, total, basic = data['version'], data['total'], len(data['basic'])
    names = {m['id']: escape(m['name']) for m in data['modules']}
    contents = ', '.join(names[i] for i in data['basic'])
    docs = COMPUTE + '/blob/main/docs/'
    migration = section('Installation and updates', f'''
<p><strong>Recommended · COMPUTE {version}</strong> · Build ID <a href="{COMPUTE}/commit/{data['build']}">{data['build']}</a>. The installer supports compatible M-VAVE Black Box (ANNBLACKBOX) pedals with an AC791N processor and 1 MiB NOR flash. It checks the protocol and physical flash layout to select Legacy or Modern automatically. The USB name alone cannot identify the revision.</p>
<p>Close the Sound Editor and any DAW using the pedal. Connect one pedal over USB, open the <a href="{INSTALLER}">firmware installer</a> in desktop Chrome or Edge and allow MIDI and SysEx. Choose <strong>Connect → Install COMPUTE</strong>. Select a private backup folder when prompted. Keep USB and power connected until verification finishes.</p>
<p>From factory firmware the installer creates LIB6 and the DEFAULT bank directly. This replaces factory sounds and settings. For a compatible update, save your edits and leave <strong>Clean install</strong> and <strong>Install Basic Pack</strong> off. Clean install erases user data. Installing the Basic Pack replaces installed effects.</p>
<p>Moving from LIB5 or an earlier LIB6 ABI may require a verified backup and a storage conversion. Keep the whole folder for Resume. If the installer cannot verify compatibility or reports too little space, stop and check the guide.</p>
<div class="links"><a href="{docs}RESTORE-STOCK.md#compatibility">Hardware and factory versions ↗</a><a href="{docs}LLP.md">Upgrade guide ↗</a><a href="{COMPUTE}/releases">Releases ↗</a></div>''', 'development')
    migration += section('Backup and Restore Stock', f'''
<p>Use <strong>Full Backup</strong> in the installer’s Migration Tool to save a verified device snapshot. Keep it private. A staged factory backup includes temporary service data and is intended for recovery of that operation. Use <strong>Restore Backup</strong> only with a compatible archive from the same pedal.</p>
<p><strong>Restore Stock</strong> returns LIB6 Legacy to V20 and Modern to V23. It checks the original 20 amps, 20 cabinets and 80 presets. You can start without an old backup. If automatic downloads fail, supply the original files requested by the tool.</p>
<p>Changing the boot layout on supported migration routes carries a risk of permanent damage if power fails. V20 ↔ V23 was verified on one physical Black Box. Results for other boards and routes vary.</p>
<p><a href="{docs}RESTORE-STOCK.md">Migration Tool and restore guide ↗</a></p>''', 'migration')
    compute = section('Build a signal chain', f'''
<p>Start with a clean amp, add a drive and a cabinet, then place a delay on a parallel path. Each <a href="llfx.html">LLFX effect</a> installs separately from the firmware. The <a href="{EDITOR}#library">Sound Editor library</a> offers {total} modules. The optional Basic Pack includes {basic}.</p>
<details id="basic-pack"><summary>What’s in the Basic Pack?</summary><p>{contents}.</p></details>
<p>A serial chain has up to 16 effect slots. For parallel routing, hold PARA on an effect and choose <strong>Insert before → SPLIT</strong>. Pick SUM, L/R or STEREO. Set the level and pan of each branch at MERGE. The two routing blocks leave up to 14 effects. CPU time and memory limit the combinations that will run.</p>
<div class="links"><a href="llfx.html#catalog">Download LLFX →</a><a href="{COMPUTE}/tree/main/sdk/llfx">LLFX SDK ↗</a></div>''')
    compute += section('Preset banks and scenes', f'''
<p>LIB6 starts with an empty DEFAULT bank. Sound Editor can manage up to eight banks including DEFAULT, each with 40 positions. Banks share flash space with effects, models and impulses. Choose the active bank under <strong>Global Settings → PRESET BANK</strong>.</p>
<p>A preset stores the rig. Its four scenes, A–D, share routing and parameters but switch effects on or off independently. For example, leave an amp and cabinet on in both scenes and bring in drive and delay for a solo. RECALL SCENE starts on A or recalls the last scene used.</p>
<p>Save one effect’s settings as a micro preset. Export a rig as .llp or a bank as .llb. Bank files omit LLFX packages, NAM models and cabinet impulses. Keep a full backup for those.</p>''')
    compute += section('Playing live', f'''
<p>Tap HOME to switch between CHAIN and LIVE, double-tap for Presets or hold for Settings. Under <strong>LIVE VIEW</strong>, SCENES emphasizes A–D and NUMBERS shows the preset position from 01 to 40. Turn the encoder in LIVE to preview occupied positions. After a 150 ms pause the selected preset loads according to PRESET CHANGE. Press to load sooner or open LIVE BANK when idle.</p>
<p><strong>LIVE FSW</strong> assigns short presses to scenes or presets. The two conditional modes change that assignment when an external BLE MIDI controller connects. Hold RIGHT for 300 ms to trigger an assigned effect function. Hold both switches for the tuner.</p>
<p><a href="{docs}LLP.md">Player’s guide ↗</a></p>''')
    compute += section('Audio engine and latency', f'''
<p>The 48 kHz LL Modular Engine runs synchronous effects on the current audio block. A second core can handle wet paths, convolution tails or analysis and synthesis. These tasks share processing resources.</p>
<p>With Adaptive DMA set to MINIMAL, the engine adjusts the buffer to the active chain. The pedal remembers measured processing costs for LLFX across preset changes, edits and power cycles. LIB6 can reclaim the 4 KiB cache when storage is needed. FIXED offers 8, 16, 32, 64 or 128 frames.</p>
<p>A preliminary analog input-to-output test on hardware measured <a href="note-latency.html">0.792 ms with three effects at DMA8</a>. Buffer size and the algorithms in a preset both affect latency.</p>
<p><strong>Master EQ</strong> gives the stereo output three global, selectable EQ settings plus OFF. Adjust the low and high shelves and the mid bell after the chain, before Master volume. For EQ inside a preset, use 3 BAND EQ.</p>''')
    compute += section('MIDI and USB Audio', f'''
<p>Use USB or Bluetooth LE MIDI for preset changes, scene selection and effect commands. Map expression to parameters, sync to MIDI Clock or tap the tempo. Program Change 0–39 selects positions in the active bank. For MIDI-controlled voices, the pedal waits for a complete USB chord message batch before updating the notes.</p>
<p>USB Audio can record the dry input, the signal after the gate or the processed stereo output. Send playback through the effects or mix it at the output. Disable DAW monitoring when routing a recorded output back into the chain to avoid feedback. An open USB Audio stream locks the DMA size, even during silence.</p>
<p>Testing of sustained USB audio loads, wireless reconnection and complex chains on physical pedals continues.</p>
<div class="links"><a href="{docs}MIDI-CONTROL.md">MIDI control ↗</a><a href="{docs}LLP.md#usb-audio">USB routing ↗</a></div>''')
    compute += section('NAM and cabinet impulses', f'''
<p>The experimental Neural Amp Modeler (NAM) module plays compatible 48 kHz A2-Lite captures. Import .nam or .namb files locally, or authorize TONE3000 in Sound Editor. Other NAM architectures are unsupported. Shared second-core resources can prevent a model from loading alongside other effects.</p>
<p>Use CAB IR for speaker impulse responses. Once installed, the resources are available offline. <a href="{COMPUTE}#models-and-impulses">Model compatibility ↗</a></p>''')
    compute += section('Experimental sound', f'''<p><strong>PITSCHMASCHINE</strong> turns pitch into a playable sequence, <strong>POLY24</strong> reshapes the input across 24 spectral bands, and <strong>SPEKTRALMASCHINE</strong> builds moving additive textures from the sound you play. Capture and stretch a note with <strong>STRECKWERK</strong>, freeze a cloud of grains with <strong>NEBELMASCHINE</strong>, or articulate your instrument through <strong>STIMMASCHINE</strong>.</p><p><a href="llfx.html#highlights">Explore the effects →</a></p>''')
    compute += section('Circuit Profiling', f'''<p>We use circuit diagrams and measurements of real hardware to build compact, adjustable models. The fitting happens offline. The pedal runs the resulting DSP directly, so you can turn the controls while you play.</p><p>Measured drive models include <strong>AMPERE DISTORTION</strong>, a one-off distortion circuit, <strong>MUFF PRO</strong>, based on a modified Sovtek Big Muff, and <strong>HARMONIK FUZZ</strong>, based on a custom Percolator-derived pedal. Run them into the clean <strong>PLATFORM</strong> amp or the OD1 channel of <strong>JVM AMP</strong>.</p><p>We measured the changing delay time of a hand-built analog chorus for <strong>CHORUS BBD</strong> and an analog flanger for <strong>MISTRESS</strong>. <strong>CABINET</strong> models eight guitar and bass cabinets with 50 fitted close-mic voices and adjustable stereo room reflections.</p><p>The LLFX SDK includes the measured Black Box voltage calibration (1.62 V peak at digital full scale) to match real signal levels and analog circuit thresholds.</p><div class="links"><a href="llfx.html#highlights">Explore the models and instruments →</a><a href="{COMPUTE}/tree/main/modules/pedal-effects/ampere-distortion">AMPERE DISTORTION source ↗</a><a href="{COMPUTE}/blob/main/sdk/llfx/GAIN-STAGING.md#black-box-voltage-calibration">Voltage calibration ↗</a></div>''', 'circuit-profiling')
    compute += section('Chocolate Editor', f'''<p>Configure M-VAVE Chocolate Plus or supported original Chocolate revisions (experimental) with the standalone editor. Choose Scenes, Performance or Presets to switch scenes, step through presets, tap tempo or trigger effect foot controls. Edit templates offline and save projects as JSON. Plus also supports CubeSuite .fcp files.</p><p>Connect the controller directly to your computer over USB (mode U on Chocolate Plus). Use Chrome or Edge. The editor backs up the controller before writing and verifies the configuration afterwards. Hardware verification is still in progress.</p><div class="links"><a href="https://alexknip-volgastimme.github.io/compute-blackbox/chocolate.html">Open Chocolate Editor ↗</a><a href="{COMPUTE}/blob/main/docs/CHOCOLATE.md">Connection and templates ↗</a></div>''')
    compute += section('Sound Editor', f'''
<p>Use the <a href="{EDITOR}">browser-based Sound Editor</a> to arrange effects, change parameters and manage banks. Open Library to install or update LLFX and Memory to check space or export a bank with its effects as a <a href="{docs}SOUND-PACK.md">.compute-pack</a>. <a href="{EDITOR}#copilot">Copilot</a> puts performance controls in a separate view.</p>
<p>Connect by USB MIDI or set the pedal to <strong>Bluetooth → Device</strong>. Choose Bluetooth and Connect in the editor, select COMPUTE and confirm pairing on the pedal. Firmware installation and recovery require USB.</p>
<p>The <a href="{INSTALLER}demo.html">Demo Editor</a> uses a virtual pedal so you can explore the controls without hardware. It saves edits in this browser and produces no audio.</p>''')
    questions = [
        ('Is COMPUTE official M-VAVE firmware?', 'No. It is an independent, free, open-source project by Alex Knip (VOLGASTIMME), licensed under GPL-3.0-only.'),
        ('Can I install COMPUTE on V22 or V23?', f'Both factory routes have been tested in COMPUMULATOR. That is emulator evidence. The <a href="{INSTALLER}">installer</a> must verify your pedal’s NOR, layout and protocol before writing.'),
        ('Do I need an earlier firmware download?', 'No. From supported stock firmware, choose Connect → Install COMPUTE. The installer selects the package and creates the library directly.'),
        ('Can I restore the factory sounds?', '<a href="#migration">Restore Stock</a> reinstalls the original factory bank. Back up your own sounds first.'),
        ('How many effects can I install?', f'The library offers {total} modules. Capacity depends on file sizes and space used by banks, impulses and models. Check Memory in Sound Editor before installing.'),
        ('How many effects can run at once?', 'Up to 16 in series or 14 with SPLIT and MERGE. The pedal checks processing time and memory for the actual chain.'),
        ('Can I add effects without reflashing?', f'Yes. Install or update compatible <a href="llfx.html">LLFX modules</a> in the <a href="{EDITOR}#library">Library</a>. Each package carries DSP code and its controls.'),
        ('Can I edit presets from a phone?', 'Try Chrome on Android with Web Bluetooth. First pairing can time out. Safari alone lacks Web Bluetooth. Bluefy and the beacio extension on iOS are experimental.'),
        ('Can I use any NAM model?', 'Only supported 48 kHz A2-Lite captures work with the experimental NAM module.'),
        ('Will every preset run at 0.792 ms?', 'No. The <a href="note-latency.html">hardware measurement</a> applies to one chain at 48 kHz and DMA8.'),
        ('Can I develop my own effects?', f'Yes. The <a href="{COMPUTE}/tree/main/sdk/llfx">LLFX SDK</a> documents the native interface, controls and packaging. COMPUTE {version} uses LLFX ABI {data["abi"]}.'),
    ]
    status = section('Frequently asked questions', ''.join(
        f'<details><summary>{question}</summary><p>{answer}</p></details>' for question, answer in questions), 'faq')

    future = section('LLFX on the desktop', '<p>Research into hosting LLFX modules in a DAW covers running several modules in series and splitting the signal between parallel paths.</p>')
    future += section('Circuit Profiling', '<p>We’re extending Circuit Profiling to more guitar and bass hardware. The first drive, amp and chorus models are already in the <a href="llfx.html#highlights">LLFX library</a>.</p><p><a href="compute.html#circuit-profiling">Circuit Profiling →</a></p>')
    future += section('Time stretching', f'<p>STRECKWERK explores the artifacts of stretching a note during live playing. The existing <a href="{COMPUTE}/tree/main/modules/pedal-effects/streckwerk">LLFX implementation</a> captures a short fragment on the attack and plays it back as a loop or a granular stretch.</p>')
    future += section('Analog modeling drum machine', '<p>An analog-modeling drum machine built around an original resynthesis engine, with adjustable drum sounds and pattern sequencing.</p>')
    return {'stimm': stimm, 'compute': compute, 'migration': migration, 'status': status, 'future': future}
