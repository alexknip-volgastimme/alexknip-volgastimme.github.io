"""Editorial content for the static VOLGASTIMME site.

Add a Workbench note to NOTES with a stable filename, title, lead and HTML body.
Product chapters and Workbench notes share the same page layout.
"""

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
    ('PITSCHMASCHINE', 'Pitch / sequencing', 'A pitch shifter with polyphonic and classic mono algorithms, and an editable 16-step sequence. Retrigger can follow an attack or tap; pressing a footswitch adds a momentary glide in static mode.', 'pitschmaschine'),
    ('GLITSCHMASCHINE', 'Glitch / freeze', 'Repeats grains of incoming sound for stutter and freeze. Grain and frame timing can follow tempo; momentary or latched footswitch control makes the capture playable. Degrade and Destroy change the texture of the wet signal.', 'glitschmaschine'),
    ('NEBELMASCHINE', 'Granular / freeze', 'Turns a rolling recording into a stereo cloud of up to 48 overlapping grains. Grain pitch, position, reverse probability and pan can vary; freeze can be held or latched with a footswitch.', 'nebelmaschine'),
    ('QUADRAMASCHINE', 'Pitch / delay', 'Four pitch delays share an input, each with its own interval, delay time, feedback and pan. Chromatic and diatonic modes offer different ways to arrange the voices; timing can follow master BPM.', 'quadramaschine'),
    ('STIMMASCHINE', 'Formant / articulation', 'Processes external audio with VS-6-inspired formant modulation. Attack-triggered TALK articulation and a tempo-synchronised or free-running shift LFO give an instrumental signal changing vowel shapes.', 'stimmaschine'),
    ('SCHWARZLOCH', 'Reverb', 'A modulated stereo reverb with Plate, Hall and Blackhole modes. Size, decay, damping and modulation shape a space around a sustained sound; the second processor core handles the wet return.', 'schwarzloch'),
    ('RITMIK AMP', 'Amplifier', 'Four algorithmic preamp channels move from clean through breakup and crunch to lead. Each channel has a switchable tone stack; cabinet processing is supplied separately.', 'ritmik-amp'),
]


def project_sections():
    stimm = section('Origins', f'''<p>For Florian Schneider of Kraftwerk, the Votrax VS-6 was part of a long search for a way to play an electronic voice as a musical instrument. In his letters to Votrax engineer Richard Gagnon, he described giving another synthesizer a voice by feeding its sound through a synthetic vocal tract. That search eventually led Schneider to the Robovox. The idea behind the Robovox inspired me to build STIMMVERK.</p><p><a href="{HISTORY}">Letters and diagrams from the Gagnon archive ↗</a></p>''')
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

    compute = section('The hardware', '''<p>The M-VAVE Black Box is a compact multi-effects pedal with footswitches, a display and USB. COMPUTE replaces the factory firmware on supported units, so musicians can change the processing and controls on the hardware they already own. The project is independent of M-VAVE.</p>''')
    compute += section('Audio engine', '''<p>The LL Modular Engine processes audio at 48 kHz. Each effect uses part of the pedal’s processing time and memory. MINIMAL adapts the DMA buffer to the active chain. FIXED lets the player choose a buffer size.</p><p>A preliminary input-to-output test measured <strong>0.792 ms</strong> with three effects active at 48 kHz and DMA8. All four impulses returned 38 samples after subtracting the RME reference offset. Other effects and buffer settings can give different results.</p><p><a href="note-latency.html">How latency was measured →</a></p>''')
    compute += section('Playing and editing', '''<p>Each preset stores four scenes. The scenes share a signal path and parameter settings, but each can switch different effects on or off. The footswitches recall scenes during a performance.</p><p>The <a href="https://alexknip-volgastimme.github.io/compute-blackbox/editor.html">Sound Editor</a> edits chains, parameters and modules in the browser. <a href="https://alexknip-volgastimme.github.io/compute-blackbox/editor.html#copilot">Copilot</a> provides a live control view. Both interfaces are in development.</p>''')
    status = section('Compatibility and installation', f'''<p><strong>COMPUTE is a pre-alpha development build.</strong> It targets the AC791N layout with 1 MiB flash and the application at <code>0x4000</code>. Factory V22 and later use a different layout. These packages are incompatible with V22 and later units.</p><p>Installation requires a layout check and a backup of the pedal. NAM playback, USB and BLE MIDI, and USB Audio are still undergoing hardware testing.</p><p><a href="{COMPUTE}#hardware-compatibility-and-limitations">Read the hardware compatibility notes ↗</a></p><div class="links"><a href="https://alexknip-volgastimme.github.io/compute-blackbox/">Web installer ↗</a><a href="{COMPUTE}">Documentation and builds ↗</a><a href="llfx.html">LLFX catalog →</a></div>''', 'development')

    future = section('LLFX on the desktop', '<p>Research into hosting LLFX modules in a DAW covers running several modules in series and splitting the signal between parallel paths.</p>')
    future += section('Time stretching', f'<p>STRECKWERK explores the artifacts of stretching a note during live playing. The existing <a href="{COMPUTE}/tree/main/modules/pedal-effects/streckwerk">LLFX implementation</a> captures a short fragment on the attack and plays it back as a loop or a granular stretch.</p>')
    future += section('Articulated instrumental sound', '<p>STIMMASCHINE already shapes the formants of an external signal. One open question is how a line of text could control that articulation while the musician plays.</p>')
    return {'stimm': stimm, 'compute': compute, 'status': status, 'future': future}
