---
name: joshhoole-voice-lock
description: Turn a character description into a locked, paste-ready AI voice block (register, timbre, tempo, accent, manner) for a Voice Bible, plus per-shot \"— HERE:\" adaptations and dialogue clip lines for AI video/audio generation (Seedance, Higgsfield, Veo, Kling, Sora and similar). Use this whenever the user describes a character and wants their voice, a voice prompt, a voice block, a Voice Bible entry, an accent written for an AI model, consistent dialogue across shots, or asks \"how should this character sound\" — even if they never say \"Voice Bible\". Also use when fixing voice drift, adapting a locked voice to a new shot, or writing non-verbal (sighs, laughs, breaths) or multi-speaker dialogue clips.
---

# Josh Hoole Voice Lock

The user describes a character. You hand back a **locked voice block** they will paste, word for word, into the audio section of every prompt that character appears in — plus the per-shot layer that sits after it.

## The core idea (why this works)

There is no voice file to upload. In AI video, a voice is a set of precisely written conditions decided *before* any dialogue is written: **register · timbre · tempo · accent · manner.** The model samples a voice from the words it is given. Precise, concrete words give it a narrow target; vague or shifting words widen what it samples from, and the voice drifts from clip to clip.

That is why the block is **verbatim**: once locked, it is pasted unchanged into every prompt — not a synonym swapped, not a comma moved. Everything that changes per shot (mood, volume, fatigue) goes in a separate one-line layer after it. Done properly, characters speak exactly as written with no cloning and no re-recording.

Keep this reasoning in mind when making choices: every word in the block should narrow the target, and nothing in it should be something that will need to change later.

## Workflow

### 1. Read the brief and fill the five axes

Pull from whatever the user gave you (backstory, personality, age, look, role, reference actors, vibe words) and decide each axis:

| Axis | What to decide | Good (concrete) | Bad (vague) |
|---|---|---|---|
| **Register / pitch** | where the voice sits | low bassy chest voice; high tenor; mid-range baritone | deep-ish, nice voice |
| **Timbre** | texture/colour | gravelly edge; bright reedy nasal; smooth, breathy, husky, thin, rich | cool, interesting |
| **Tempo + delivery** | speed and shape of speech | fast, clipped, over-enunciated; slow and grounded with long pauses | normal pace |
| **Accent** | category + 1–2 phonetic markers | Indian English — retroflex t and d, syllable-timed rhythm | Indian accent |
| **Manner / emotional colour** | the character's default attitude in sound | performed politeness that cracks into a screech when contradicted | friendly but complex |

Personality should become *sound*. "Insecure show-off" isn't a voice; "loud, over-projected confidence that rushes and goes up in pitch when challenged" is. Translate traits into what the ear would hear.

**If the brief is thin**, don't stall the user with a questionnaire. Make confident choices that fit the character and list them as assumptions they can change. Ask a question only when a missing fact would make the block wrong rather than just different (e.g. you genuinely can't tell the character's age range or gender and nothing hints at it) — and then ask just that one thing.

**Reference actors / real people:** the user may say "sounds like [famous person]". Use that to understand the target, then describe the *qualities* (pitch, texture, tempo, accent, attitude) — never put a real person's name in the block. Models can't reliably use names, and it pushes toward imitating a real individual's voice.

### 2. Write the accent as a condition, never a label

A label ("Scottish accent") lets the model pick any version it likes. A condition pins it down: **category + one or two phonetic markers.**

- South London street English → th → f/v, dropped h, glottal t, -ing → -in'
- Indian English → retroflex t and d, full unreduced vowels, syllable-timed rhythm

Rules:
- One or two markers is the sweet spot; three or four is the ceiling. More than that and the model starts caricaturing.
- Pick markers that are audible and characteristic, not obscure linguistic trivia.
- **One character, one accent, and it never drifts.** Don't mix regions inside one block.
- Where a marker really matters in a specific line, spell it into the dialogue itself in the shot prompt: `"I 'aven't seen 'im in ages, innit."`
- Keep it respectful: describe how the accent sounds, never stereotyped personality traits attached to a nationality.

For a library of ready-made accent conditions (UK, Irish, US, Australian, European, South Asian, African, East Asian, Latin American and more), read `references/accent-markers.md`. If the accent you need isn't there, use the method at the bottom of that file.

### 3. Assemble the locked block from the template

```
[NAME] — voice: "A [AGE]-year-old [NATIONALITY] [man/woman]. [PITCH + TIMBRE];
[TEMPO + DELIVERY]; [ACCENT CATEGORY] — [1–2 PHONETIC MARKERS];
[EMOTIONAL COLOUR / MANNER]."
```

Guidance:
- **One unbroken line** when you output it. Hard line-wraps inside the quotes invite inconsistent pasting (an extra space here, a dropped break there), and the whole point is that every copy is identical. The template above is wrapped only for readability.
- **Length:** roughly 30–60 words. Long enough to pin every axis, short enough to paste into every prompt without crowding the scene description.
- **Only permanent traits go in.** Nothing situational ("angry", "whispering", "crying") — those belong in the HERE line. If it would have to change in some shot, it doesn't belong in the block.
- **No stacked synonyms** ("deep, low, bassy, resonant, booming") — each extra near-synonym widens the target rather than narrowing it. One precise word per idea.
- **Age as a number or tight range** ("in his thirties", "a 25-year-old"), because age strongly shapes how a model renders a voice.
- **Manner can include a trigger/behaviour pattern** — "bursts loud then drops to a mock-confidential murmur", "cracks into a screech when contradicted". This gives performances life and stays consistent because it's a rule, not a state.

Worked examples (from the source method — match this density and style):

```
NARRATOR — voice: "A 25-year-old English man. Smooth, relaxed mid-range baritone;
casual, unscripted, and conversational delivery; South London street accent —
dropped h's, glottal t, -ing to -in'; nostalgic and warmly reflective."

SHOWMAN — voice: "A man in his thirties. High tenor, fast and theatrical; Indian
English — retroflex t and d, full unreduced vowels, syllable-timed rhythm; a
performed politeness that cracks into a screech when he is contradicted."

HOST — voice: warm boisterous baritone, big dynamic range, theatrical comedic
enthusiasm, a gravelly edge; bursts loud then drops to a mock-confidential
murmur, punches key words, laughs mid-line. American.
```

### 4. Add the per-shot layer (— HERE:)

Two layers, always:
1. **The locked block** — never changes.
2. **`— HERE:`** — one line, after the block, for this shot only: emotion, energy, volume, physical state.

```
NARRATOR — voice: "…[locked block, verbatim]…" — HERE: flat, tired, nasal, deadpan exasperation
```

The HERE line can push the voice (whispering, shouting, crying, drunk, out of breath) but must not contradict the locked block — never change age, accent, or base pitch here. If the user keeps needing to override something in the block, the block is wrong; revise and re-lock it (and tell them every earlier prompt needs the new version).

Give the user 3–4 example HERE lines that fit their character's likely scenes so they can see the range.

### 5. Dialogue mechanics (include when the user is writing clips, or as a short cheat-sheet)

These are what keep generated dialogue clean:

- **One clip = one speaker, one short line.** Longer exchanges become separate clips; the answer lives in the next clip.
- **Multi-line exchange in one shot?** Write timed segments with hard cuts and state the timecodes:
  `FRIEND 3.8s–5.3s: "Bro, that's complete garbage."`
- **Speech count lock:** state exactly how many lines exist in the take, who says them, and that every other mouth stays closed. e.g. `SPEECH LOCK: exactly one line, spoken by NARRATOR. All other characters keep their mouths closed.`
- **Non-verbal is still a voice instruction.** Paste the locked block and use HERE for the sound:
  `NARRATOR VOICE (verbatim, non-verbal): "…[locked block]…" — HERE: a heavy weary sigh only, no words.`
- **One second of silence after every line** — a clean tail inside the clip. The editor gets a seam, and the model has nothing to fill with invented sound.
- **Overlaps must be written explicitly:** `FRIEND cuts in over the tail of RIVAL's line.` Unwritten overlaps don't happen; unwritten silences get filled.

For a fully assembled audio section, use this shape:

```
AUDIO —
[NAME] — voice: "[locked block verbatim]" — HERE: [per-shot line]
DIALOGUE ([NAME], [start]s–[end]s): "[the line]"
SPEECH LOCK: exactly [n] line(s), spoken by [NAME]. All other mouths stay closed.
TAIL: 1 second of silence after the line. No added music or invented sound.
```

## Output format

Unless the user asks for something else, return exactly these sections:

**1. Voice read** — 2–3 sentences on how you've interpreted the character's voice and why (what in the brief drove the choices).

**2. The five axes** — a compact table: Register · Timbre · Tempo/Delivery · Accent (with markers) · Manner.

**3. Locked voice block** — in a code block so it copies cleanly, ready for the Voice Bible. Label it clearly: *paste verbatim, never edit.*

**4. Per-shot HERE examples** — 3–4 one-line adaptations for likely scenes, plus one non-verbal example.

**5. Sample clip** — one fully assembled audio section (block + HERE + dialogue with timecode + speech lock + tail) using a line that fits the character.

**6. Assumptions** — bullet list of anything you decided that the user didn't specify, so they can change it before locking.

Keep the response tight. The block is the deliverable; everything else exists to help the user use it.

### Multiple characters / an existing Voice Bible

- If the user gives several characters, build each one, then output a combined **Voice Bible** section at the end (all locked blocks together). Make sure the characters are clearly distinguishable by ear — different registers, tempos, or accents. If two would sound alike, push one apart and say so.
- If a Voice Bible already exists in the conversation or files, **copy existing blocks character for character**. Never re-word a locked block when reusing it — that's exactly the drift this system prevents. Only rewrite a block if the user asks to re-lock it.

## Production notes (mention only when relevant)

If the user asks about the final voice track or languages, these are the options:
- **(a) Generated voice, cleaned in post** — noise removal, evening the timbre between clips, placing the voice in the space; a studio pickup only where a clip came back unusable.
- **(b) Re-record everything with actors** — mandatory if the film needs a language the model can't perform convincingly (e.g. a film re-voiced entirely in native Kazakh).
- **(c) Hybrid** — generated for crowd/incidental voices, recorded for leads.

---

# BUNDLED REFERENCE FILES

Wherever this skill points to a file in `references/`, read its full text here.


---

## references/accent-markers.md

# Accent Conditions Library

Each entry = **category** + the markers to pick from. Choose the 1–2 most audible for the block (3–4 maximum). Write them exactly in this "category — marker, marker" shape.

Markers describe *sound*. Keep descriptions respectful: no personality stereotypes attached to accents.

## Contents
- British Isles
- North America
- Australia / New Zealand / South Africa
- Europe (English spoken with the accent)
- South Asia
- Africa & Caribbean
- East & Southeast Asia
- Middle East
- Latin America
- How to build a condition for an accent not listed

---

## British Isles

| Category | Markers |
|---|---|
| South London street English | th → f/v, dropped h, glottal t, -ing → -in' |
| Archaic cockney | th → f/v, dropped h, glottal t, "ay" → "eye" ("mate" → "mite"), dark l vocalised ("milk" → "miwk") |
| Multicultural London English (young, urban) | glottal t, th → f/d, short clipped vowels, staccato rhythm |
| Received Pronunciation / posh English | non-rhotic (r not pronounced after vowels), crisp released t's, long "ah" in "bath" |
| Northern English (Yorkshire/Lancashire) | flat short a in "bath"/"grass", "u" in "cup" said like "foot", reduced "the" → "t'" |
| Mancunian | flat short a, drawn-out final vowels ("happeh"), glottal t |
| Liverpool (Scouse) | k softened to a throaty "kh" ("back" → "bakh"), nasal timbre, rising sing-song endings |
| Geordie (Newcastle) | "ow" → "oo" ("town" → "toon"), "-er" endings as open "a", sing-song lilt |
| Birmingham (Brummie) | flat, falling intonation, "i" in "time" → "oy" |
| West Country | strongly rhotic r, "s" softened toward "z", slow burr |
| Scottish (Glasgow) | tapped or rolled r, glottal t, "ou" → "oo" ("house" → "hoose") |
| Scottish (Edinburgh, educated) | lightly tapped r, crisp t, short pure vowels |
| Welsh | sing-song rising intonation, tapped r, clipped pure vowels |
| Irish (Dublin) | soft breathy t ("water" with a hissed t), th → t/d ("tink"), lilting cadence |
| Irish (rural/West) | th → t/d, broad open vowels, gentle rising-falling melody |
| Northern Irish (Belfast) | "ow" → "eh-oo" tightened vowels, rising statement endings, fast clipped rhythm |

## North America

| Category | Markers |
|---|---|
| General American | fully rhotic r, flapped t ("water" → "wadder") |
| New York (Brooklyn/Queens) | non-rhotic, raised "aw" ("coffee" → "cawfee"), fast clipped delivery |
| Boston | non-rhotic ("park the car" → "pahk the cah"), broad "a" |
| Southern US (Deep South) | slow drawl, "I" → "Ah", vowels stretched into two-part glides |
| Texan | drawl, "I" → "Ah", strong rhotic r, twang |
| Midwestern (Upper Midwest/Minnesota) | long rounded "o" ("boat" → "bohht"), flat nasal "a" |
| California / West Coast | relaxed vowels, vocal fry at line ends, uptalk |
| Canadian | raised "ou" ("about" → "a-boat"), rounded "o" |
| Cajun / Louisiana | dropped final consonants, stress on final syllables, French-tinged vowels |

## Australia / New Zealand / South Africa

| Category | Markers |
|---|---|
| Broad Australian | "ay" → "eye" ("day" → "dye"), flattened nasal vowels, rising inflection at line ends |
| General Australian | wide diphthongs, flapped t, relaxed clipped delivery |
| New Zealand | short i centralised ("fish" → "fush"), "e" raised ("yes" → "yis") |
| South African English | clipped vowels, centralised "i" ("bit" → "bət"), lightly rolled r |
| Afrikaans-influenced English | rolled r, flat clipped vowels, hard consonants |

## Europe (English spoken with the accent)

| Category | Markers |
|---|---|
| Russian | hard trilled r, th → z/d, unreduced vowels, dropped articles |
| Ukrainian | trilled r, g softened to a breathy h, th → z/d, unreduced vowels |
| Russian-Ukrainian (combined) | hard trilled r, th → z/d, full unreduced vowels, occasional dropped articles |
| Polish | trilled r, th → f/t, hard consonants, even stress |
| German | w → v, final consonants hardened ("dog" → "dok"), th → z/s |
| Swiss German | sing-song melody, uvular r, hardened finals |
| Dutch | throaty "g", hardened finals, flat even intonation |
| French | dropped h, stress on final syllable, th → z/s, throaty uvular r |
| Italian | added vowel at word ends ("work" → "work-a"), rolled r, musical rising-falling cadence |
| Spanish (Spain) | tapped r, "s"-cluster gets a leading "e" ("speak" → "espeak"), lisped "th" for c/z |
| Portuguese (Portugal) | swallowed unstressed vowels, "s" → "sh" at word ends, nasal vowels |
| Greek | tapped r, th kept but harder, even syllable stress |
| Swedish / Norwegian | sing-song pitch accent, "j" for "y", pure rounded vowels |
| Finnish | flat even pitch, stress always on the first syllable, unaspirated p/t/k |
| Turkish | tapped r, w → v, even syllable rhythm |

## South Asia

| Category | Markers |
|---|---|
| Indian English | retroflex t and d, full unreduced vowels, syllable-timed rhythm |
| Punjabi English | retroflex t and d, tapped or trilled r, v and w merged into one sound, strong stress on content words |
| Tamil / South Indian English | retroflex consonants, rolled r, fast syllable-timed rhythm, rising pitch on stressed syllables |
| Bengali English | "v" → "bh", "s" → "sh" in places, soft rounded vowels |
| Pakistani English (Urdu-influenced) | retroflex t/d, tapped r, v/w merged, rising-falling intonation |
| Sri Lankan English | soft retroflex t/d, clear full vowels, gentle even rhythm |
| Nepali English | retroflex t/d, aspirated p/t/k, syllable-timed rhythm |

## Africa & Caribbean

| Category | Markers |
|---|---|
| Nigerian English | syllable-timed rhythm, th → t/d, full vowels, tonal pitch movement |
| Ghanaian English | syllable-timed rhythm, th → t/d, open even vowels |
| Kenyan English | pure five-vowel system, tapped r, syllable-timed rhythm |
| Jamaican | th → t/d, dropped h, open "ah" vowels, rhythmic rising-falling cadence |
| Trinidadian | sing-song melody, th → t/d, quick rhythm |

## East & Southeast Asia

| Category | Markers |
|---|---|
| Japanese English | l and r merged, extra vowels inserted between consonants ("street" → "sutorito"), even syllable rhythm |
| Mandarin Chinese English | dropped or softened final consonants, syllable-timed, th → s/z, tonal pitch on stressed words |
| Cantonese / Hong Kong English | dropped final consonants, l/n blurred, clipped staccato rhythm |
| Korean English | f → p, extra vowel after final consonants, l/r merged |
| Vietnamese English | dropped final consonants, tonal pitch movement, syllable-timed |
| Thai English | final consonants softened, l replaces r, rising tones on stressed words |
| Filipino English | f → p, v → b, syllable-timed rhythm, tapped r |
| Singaporean English (Singlish) | clipped syllable-timed rhythm, dropped final consonants, sentence-final particles ("lah") |

## Middle East

| Category | Markers |
|---|---|
| Arabic (Levantine/Gulf) | p → b, tapped or rolled r, emphatic throaty consonants |
| Egyptian Arabic English | p → b, hard "g" for "j", rolled r |
| Persian / Farsi English | rolled r, extra "e" before s-clusters ("school" → "eschool"), w → v |
| Hebrew / Israeli English | throaty uvular r, "h" from the back of the throat, clipped vowels |

## Latin America

| Category | Markers |
|---|---|
| Mexican Spanish English | tapped r, "e" added before s-clusters, pure vowels, b/v merged |
| Caribbean Spanish (Puerto Rican/Cuban/Dominican) | dropped final s, r → l at syllable ends, fast rhythm |
| Argentinian (Rioplatense) | "y"/"ll" → "sh", Italian-like rising-falling melody |
| Colombian | soft clear consonants, pure vowels, measured even pace |
| Brazilian Portuguese English | extra "i" at word ends ("big" → "bigi"), t/d → ch/j before i, nasal vowels |

---

## How to build a condition for an accent not listed

1. **Name the category precisely** — region or city plus language background beats a country name ("Glaswegian" not "Scottish"; "Punjabi English" not "Indian").
2. **Find the 1–2 features a listener would notice first.** Check these, in order:
   - **Rhythm:** stress-timed (English-like) or syllable-timed (every syllable even)?
   - **R:** dropped, tapped, trilled, throaty (uvular)?
   - **TH:** kept, or → t/d, f/v, s/z?
   - **T:** glottal, flapped, retroflex, crisp?
   - **Vowels:** reduced or full/pure; any famous shift ("fish" → "fush")?
   - **Melody:** sing-song, flat, rising endings?
3. **Write each marker as a sound change** using arrows ("th → t/d") or a plain physical description ("retroflex t", "throaty uvular r"). Arrows are the clearest for models.
4. **Sanity-check:** would a native speaker recognise those markers as theirs, without it tipping into parody? If not, pick subtler markers or drop one.
5. **Low confidence?** Tell the user which markers you're unsure of and suggest they check against a real speaker or test with one short clip before locking.
