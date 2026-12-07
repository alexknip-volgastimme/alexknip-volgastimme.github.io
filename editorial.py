"""Editorial content for the static VOLGASTIMME site.

Add a Workbench note to NOTES with a stable filename, title, lead and HTML body.
Product-page sections are appended to the existing shared layouts in build.py.
"""

import re

STIMM = 'https://github.com/alexknip-volgastimme/stimmverk-downloads'
COMPUTE = 'https://github.com/alexknip-producer/compute-blackbox'
MANUAL = STIMM + '/blob/main/manual/USAGE.en.md'
HISTORY = 'https://www.juliensauctions.com/en/articles/florian-schneider-new-documents-reveal-the-dna-of-robot-pop'
SUPPORT = 'https://web.tribute.tg/e/20G'


def section(heading, text, label=''):
    return f'<section class="editorial-section"><div><span class="eyebrow">{label}</span><h2>{heading}</h2></div><div class="editorial-body">{text}</div></section>'


def note(title, lead, body, links):
    source_links = ''.join(f'<a href="{url}">{label} ↗</a>' for label, url in links)
    return (title, lead, f'''<article class="note-page"><header class="note-header"><span class="eyebrow"><span class="mark"></span> WORKBENCH / NOTE</span><h1>{title}</h1><p>{lead}</p></header><div class="note-body">{body}<div class="note-sources"><span class="eyebrow">SOURCES &amp; FURTHER READING</span><div class="links">{source_links}</div></div><a class="text-link" href="workbench.html">ALL WORKBENCH NOTES</a></div></article>''')

NOTES = {
    'note-vs6.html': note('Reconstructing the Votrax VS-6', 'A vocal tract reconstructed from a patent and recordings.', '''<p>The VS-6 used a five-stage analogue resonator tract. STIMMVERK’s VT06 model reconstructs that signal path from Richard Gagnon’s patent; VT06HF is a wideband variation with its own output EQ. Neither should be read as a claim of a perfect hardware replica.</p><p>The player’s manual describes using recordings to tune the resonances, their movement and the consonants. In a German count, a slightly longer hiss in <em>zwei</em> can shift the vowel against the beat. In <em>drei</em>, the second formant rises over roughly 10–20 milliseconds: measurements located the transition, with the final adjustment made by ear.</p><p>Florian Schneider’s correspondence with Gagnon also describes sending another musical source through a speech synthesizer’s vocal tract. That idea informed STIMMVERK’s EXT INPUT, where an incoming sound supplies the carrier and harmony.</p>''', [('Player’s manual', MANUAL+'#how-the-models-were-developed'), ('Letters and diagrams', HISTORY)]),
    'note-latency.html': note('Audio latency in COMPUTE', 'What a buffer setting does—and what it does not measure.', '''<p>COMPUTE processes audio at 48 kHz. Its MINIMAL policy adapts the DMA setting to the active graph, while FIXED offers a choice of frame counts. Compatible synchronous modules process the current block; some wet paths and algorithms have different timing requirements.</p><p>Buffer duration is only one part of the trip. An algorithm can need its own history or processing window, and the complete analogue input-to-output measurement also includes converters and other hardware delays. A small DMA period therefore does not mean zero end-to-end latency.</p><p>One preliminary hardware measurement reported 38 samples, or 0.792 ms, with three effects active at 48 kHz and DMA8, after subtracting the RME reference offset. All four test impulses returned the same delay. It describes that test configuration; latency changes with the graph and DMA setting, and hardware qualification continues.</p>''', [('COMPUTE README', COMPUTE+'#ll-modular-engine'), ('Bench records', COMPUTE+'/blob/main/docs/BENCH.md')]),
    'note-llfx.html': note('The LLFX module format', 'Executable DSP modules for a modular audio engine.', '''<p>An LLFX package carries a native effect implementation together with controls and parameter descriptors. The host loads compatible executable code, allocates state for each instance and exposes its controls on the pedal and in the browser editor.</p><p>Modules can be installed, updated and removed independently of the firmware. The engine checks compatibility and available resources; the number of effects in the catalog is not the number that can necessarily run in one chain.</p><p>LLFX is distinct from an effect preset or a model capture. Micro presets recall settings for a compatible module, while LLP presets describe a complete rig. The library includes original work alongside effects adapted from other projects; the source tree records their licenses and credits.</p>''', [('LLFX SDK', COMPUTE+'/tree/main/sdk/llfx'), ('COMPUTE README', COMPUTE+'#llfx--the-effects-library'), ('Credits and licenses', COMPUTE+'/blob/main/NOTICE.md')]),
    'note-articulation.html': note('Articulation and polyphony in STIMMVERK', 'How notes, syllables and voices meet in performance.', '''<p>In syllable mode, each keystroke advances to the next syllable and a held note can sustain its vowel. SPEAK can run a phrase while a key is held; NEWSPEAK advances phoneme by phoneme. Chord entrances can share or restart articulation according to the selected mode.</p><p>Unison lets several voice layers share a note. Choir staggers their consonant entrances, Detune spreads their pitches, and Image places them across the stereo field. A word beginning with an <em>s</em> makes the timing especially audible before the voices settle into a vowel.</p><p>Shift moves the vocal formants without changing the played melody. In MIDI CH2 mode, one MIDI part controls articulation while another supplies harmony, so a chord can change within a held vowel.</p>''', [('Player’s manual', MANUAL+'#text-and-performance'), ('Sound controls', MANUAL+'#sound-controls'), ('MIDI CH2', MANUAL+'#midi-ch2')]),
}

NOTE_ORDER = list(NOTES)


def note_links(files=NOTE_ORDER):
    return '<div class="notes-list">' + ''.join(f'<a class="note-row" href="{f}"><strong>{NOTES[f][0]}</strong><span>{NOTES[f][1]}</span></a>' for f in files) + '</div>'


MODULES = [
    ('PITSCHMASCHINE', 'Pitch / sequencing', 'A pitch shifter with polyphonic and classic mono algorithms, and an editable 16-step sequence. Retrigger can follow an attack or tap; a footswitch can add a momentary glissando in static mode.', 'pitschmaschine'),
    ('GLITSCHMASCHINE', 'Glitch / freeze', 'Repeats grains of incoming sound for stutter and freeze. Grain and frame timing can follow tempo; momentary or latched footswitch control makes the capture playable. Degrade and Destroy change the texture of the wet signal.', 'glitschmaschine'),
    ('NEBELMASCHINE', 'Granular / freeze', 'Turns a rolling recording into a stereo cloud of up to 48 overlapping grains. Grain pitch, position, reverse probability and pan can vary; freeze can be held or latched with a footswitch.', 'nebelmaschine'),
    ('QUADRAMASCHINE', 'Pitch / delay', 'Four pitch delays share an input, each with its own interval, delay time, feedback and pan. Chromatic and diatonic modes offer different ways to arrange the voices; timing can follow master BPM.', 'quadramaschine'),
    ('STIMMASCHINE', 'Formant / articulation', 'Processes external audio with VS-6-inspired formant modulation. Attack-triggered TALK articulation and a tempo-synchronised or free-running shift LFO give an instrumental signal changing vowel shapes.', 'stimmaschine'),
    ('SCHWARZLOCH', 'Reverb', 'A modulated stereo reverb with Plate, Hall and Blackhole modes. Size, decay, damping and modulation shape a space around a sustained sound; the wet return runs on the second-core worker.', 'schwarzloch'),
    ('RITMIK AMP', 'Amplifier', 'Four algorithmic preamp channels move from clean through breakup and crunch to lead. Each channel has a switchable tone stack; cabinet processing is supplied separately.', 'ritmik-amp'),
]


def apply(pages):
    title, desc, home = pages['index.html']
    home = home.replace('<p>An independent laboratory for musical instruments, audio technology and experimental DSP.</p>', '<p>VOLGASTIMME is an independent audio project by Alex Knip, a musician and live sound engineer based in Saratov, Russia.</p><p>The projects presented here cover speech synthesis, musical effects, embedded audio systems and experimental digital signal processing.</p>')
    home = home.replace('Virtual analog vocal synthesis.</p>', 'Virtual analog vocal synthesis for playing text, melody and harmony.</p>', 1)
    home = home.replace('Lowest possible latency modular effects platform for the Black Box.', 'Modular firmware for the Black Box, with a low-latency audio engine and independently installable effects.')
    home = home.replace('Independently installable DSP modules.', 'Executable DSP modules for pitch, delay, granular processing, amplification and more.')
    home = home.replace('More work in progress.', 'Research into desktop DSP, time processing and embedded audio.')
    home = home.replace('alt="A sound waveform on a pale background"', 'alt="Abstract pale blue graphic"')
    closing = home[home.index('<section class="closing">'):]
    selected = '<section class="selected-notes"><div class="notes-heading"><span class="eyebrow">WORKBENCH</span><h2>Selected notes</h2><p>Technical and musical notes from the projects.</p></div>' + note_links(['note-vs6.html', 'note-latency.html', 'note-articulation.html']) + '<a class="text-link" href="workbench.html">ALL NOTES</a></section>'
    home = home.replace(closing, selected)
    pages['index.html'] = (title, desc, home)

    title, desc, content = pages['stimmverk.html']
    content = re.sub(r'<section class="detail-grid">.*?</section>', '', content, count=1)
    content += section('Origins', f'''<p>Florian Schneider’s experiments with Votrax speech synthesis and external musical sources are part of the project’s background. In correspondence with engineer Richard Gagnon, Schneider described feeding a synthesizer through a speech synthesizer’s vocal tract.</p><p>That idea informed EXT INPUT in STIMMVERK. The <a href="{HISTORY}">letters and diagrams from the Gagnon archive</a> offer a view of the original experiments.</p>''', 'STIMMVERK')
    content += section('Voice models', f'''<p><strong>VOICE</strong> is a singing formant synthesizer with roots in JIANT, Felucca and FM-1. <strong>VT06</strong> reconstructs the five-stage tract of the Votrax VS-6; <strong>VT06HF</strong> is a wideband variant with its own output EQ.</p><p><strong>SV01</strong> models the Votrax SC-01 speech chip, while <strong>SV02</strong> models the SSI-263A. The five share a musical interface but have different origins and are not presented as equally exact hardware replicas. SV01 and SV02 require separate ROM data, which is not included in the distribution.</p><p><a href="{MANUAL}#voice-models">Voice models in the manual</a></p>''')
    content += section('Reconstructing the VS-6', '''<p>VT06 was developed from Gagnon’s patent and tuned using recordings, measurements and listening. A German count makes the articulation audible: a slightly longer hiss in <em>zwei</em> shifts where its vowel falls against the beat. The manual also describes measuring a short formant transition in <em>drei</em> before making the final adjustment by ear.</p><p><a href="note-vs6.html">Read the Workbench note</a></p>''')
    content += section('The machine choir', '''<p>In syllable mode each note advances the text and a held note sustains a vowel. Unison can give a note several layers; Choir staggers their articulation, Detune spreads pitches, and Image distributes voices across stereo. Shift moves formants while the note stays in tune.</p><p><a href="note-articulation.html">Read the articulation note</a></p>''')
    content += section('External input', f'''<p>EXT INPUT takes an external carrier through the sidechain. A sustained chord from an Orchestron Choir or Strings sample can provide tone and harmony while notes played into STIMMVERK set the articulation. MIDI CH2 offers another way to separate articulation and harmony.</p><p><a href="{MANUAL}#external-input">External input in the manual</a></p>''')
    content += section('Availability', f'''<p>STIMMVERK 1.0 is a Windows x64 VST3 instrument. Binary downloads are temporarily unavailable. The corresponding source archive and documentation are available from the public project page.</p><div class="links"><a href="{STIMM}">PUBLIC PROJECT PAGE ↗</a><a href="{MANUAL}">PLAYER’S MANUAL ↗</a><a href="{SUPPORT}">SUPPORT VOLGASTIMME ↗</a></div><p>Support is voluntary and helps with independent development.</p>''')
    pages['stimmverk.html'] = (title, desc, content)

    title, desc, content = pages['compute.html']
    content = re.sub(r'<section class="detail-grid">.*?</section>', '', content, count=1)
    content += section('The hardware', '''<p>The M-VAVE Black Box is a compact multi-effects pedal with footswitches, a display and USB connectivity. COMPUTE explores it as an accessible platform for musical DSP: firmware, effects and controls can evolve around the same hardware.</p><p>COMPUTE is an independent community project, not an official M-VAVE product.</p>''', 'COMPUTE')
    content += section('Audio engine', f'''<p>The LL Modular Engine processes audio at 48 kHz and loads compatible DSP modules independently. MINIMAL adapts the DMA buffer to the active graph; FIXED offers a choice of buffer sizes. The engine allocates resources and can reject a graph that exceeds its available budget.</p><p>Buffer duration, algorithmic delay and measured analogue input-to-output latency describe different parts of a signal’s journey. One preliminary measurement returned <strong>0.792 ms</strong> with three effects at 48 kHz and DMA8: 38 samples after subtracting the RME reference offset. All four test impulses returned the same delay. Results depend on the effects and DMA configuration; hardware qualification is ongoing.</p><p><a href="note-latency.html">Read the latency note</a></p>''')
    content += section('Playing and editing', f'''<p>On the pedal, named presets and four scenes can be recalled with the footswitches. Scenes share routing and parameter settings while independently enabling or bypassing effects. The browser editor provides access to chains, parameters and modules; Copilot offers a performance control view.</p><p>The editor and Copilot are still works in progress. <a href="https://alexknip-volgastimme.github.io/compute-blackbox/editor.html">Open the Sound Editor</a> or <a href="https://alexknip-volgastimme.github.io/compute-blackbox/editor.html#copilot">Copilot</a>.</p>''')
    content += section('Development status', f'''<p>COMPUTE remains a pre-alpha development preview. The supported AC791N layout has 1 MiB flash and an application at <code>0x4000</code>; factory V22 and later use a different layout and must not be flashed with these packages. Check the internal layout rather than relying on the enclosure.</p><p>NAM playback, USB and BLE MIDI, and USB Audio remain under development and have not completed end-to-end hardware validation. Back up before experiments and read the <a href="{COMPUTE}#hardware-compatibility-and-limitations">current compatibility and limitations</a>.</p><div class="links"><a href="https://alexknip-volgastimme.github.io/compute-blackbox/">WEB INSTALLER ↗</a><a href="{COMPUTE}">DOCUMENTATION &amp; BUILDS ↗</a><a href="llfx.html">EXPLORE LLFX ↗</a></div>''')
    pages['compute.html'] = (title, desc, content)

    title, desc, content = pages['llfx.html']
    content = content.replace('LLFX modules bring their own DSP and controls. Install, update and combine compatible effects independently in COMPUTE. Explore the catalog by category.', 'LLFX is a format for executable DSP modules. Each module brings its own processing code, controls and parameter descriptors; it is distinct from a preset or a model capture. Compatible modules can be installed and updated independently in COMPUTE.')
    entries = ''.join(f'<article class="module-feature"><div><span class="eyebrow">{kind.upper()}</span><h3>{name}</h3></div><div><p>{description}</p><a href="{COMPUTE}/tree/main/modules/pedal-effects/{folder}">MODULE MATERIALS ↗</a></div></article>' for name,kind,description,folder in MODULES)
    entries += f'<p class="attribution">The catalog includes original COMPUTE modules and adaptations from EttoreBox, OpenPocket and other projects. NEBELMASCHINE derives from the NEBULA granular core by the NEBULA and OpenPocket contributors. RITMIK AMP draws on work including 0xFX and Swanky Amp. See the <a href="{COMPUTE}/blob/main/NOTICE.md">project notices</a> and each module’s source for credits and licenses.</p>'
    content = content.replace('<section class="catalog">', '<section class="selected-modules"><div class="editorial-heading"><span class="eyebrow">LLFX / EFFECTS</span><h2>Selected modules</h2></div>'+entries+'</section><section class="catalog">')
    pages['llfx.html'] = (title, desc, content)

    title, desc, _ = pages['future.html']
    content = '''<section class="page-intro future-intro editorial-future"><div class="eyebrow"><span class="mark"></span> RESEARCH / EXPERIMENTS</div><h1>FUTURE<br>PROJECTS<span>.</span></h1><div class="intro-grid"><p class="lead">Research directions.</p><p>These are areas being explored, not announced products. Their scope and form may change.</p></div></section>'''
    for heading, body in [
        ('LLFX for desktop', 'Exploring execution of LLFX in a DAW environment, with the module format independent of a particular hardware platform. Serial and parallel processing are directions for investigation.'),
        ('Experimental time-domain processing', 'STRECKWERK is a working name for research into musical uses of time-stretching artifacts during live playing, granular processing and looped playback.'),
        ('Digital audio degradation', 'ZERFALL is a working name for research into the artifacts of early digital compression and noise reduction, and their use in shaping sound.'),
        ('Articulated instrumental sound', 'A possible direction for STIMMASCHINE is text-controlled speech articulation applied to an external audio signal. This remains an investigation, distinct from its current formant and TALK controls.'),
        ('Embedded audio systems', 'Research into accessible embedded audio systems with built-in acoustic correction.')]:
        content += section(heading, '<p>'+body+'</p>', 'RESEARCH')
    pages['future.html'] = (title, desc, content)

    intro = '<section class="page-intro workbench-intro"><div class="eyebrow"><span class="mark"></span> VOLGASTIMME / NOTES</div><h1>WORKBENCH<span>.</span></h1><div class="intro-grid"><p class="lead">Technical and musical notes.</p><p>Occasional notes on the instruments, audio processing and experiments behind the projects.</p></div></section>'
    pages['workbench.html'] = ('Workbench', 'Technical and musical notes from VOLGASTIMME.', intro+'<section class="workbench-index">'+note_links()+'</section>')
    for filename, values in NOTES.items():
        pages[filename] = values
