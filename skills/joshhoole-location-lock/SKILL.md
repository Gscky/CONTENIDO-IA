---
name: joshhoole-location-lock
description: Turn a rough setting idea into a locked location spec for an AI film: plate descriptor, named anchor, one light logic, colour register, landmark inventory, angle kit, time-of-day and weather variants, and a plate brief sized to Seedream's limit. Use whenever the user describes a place, set, room, street, building or backdrop for a film, short or music video, asks for a night, rain or aged version of a location, a reverse angle, how many angles they need, or a vehicle interior. Writes the spec (text), not the image, then hands off to the image-prompt skill.
---

# Josh Hoole Location Lock

Turn "it happens in a club" into a plate that holds its geometry for forty
shots.

Respond in the user's language. Keep the descriptor text itself and industry
terms in English, because that is what goes into the model.

## What this skill owns, and what it does not

| Stage | Owner |
|---|---|
| What the place is, what it's made of, how it's lit, what colour it runs, what variants exist | **This skill** |
| Generating the location plate image | **The image-prompt skill** (this skill writes the brief) |
| Who stands where in a specific shot, the compass, the 180° line | **The blocking step** (this skill supplies the landmark inventory it is built from) |
| Camera, optics, framing, movement | **Josh Hoole Seedance Director** |

Never generate an image prompt inside this skill. Write the brief, point at
the image-prompt skill, and say once at handoff where the user is in the pipeline.

## The four laws

**0 · The plate brief fits in 3,000 characters.**
Target **1,200–1,800**; hard stop at **3,000**. That is the lowest cap in use
across Seedream platforms, and it sits inside ByteDance's own quality guidance
for 5.0 Pro and 5.5 (≤600 English words). Past roughly 600 words the model
scatters attention and **drops details** — the wear layer, the anchor and the
counter-note go first, which looks like a model failure and costs several
generations to diagnose. Count the assembled brief and state the number.
See `references/prompt-budget.md`.

**1 · Three-quarter view, never frontal.**
A frontal picture of a room is flat wallpaper. The model cannot read volume
from it, and past the frame edges it invents new surroundings every time.
Three-quarter gives it depth, so it places bodies correctly and yields almost
a full circle of angles from one plate.

**2 · Every location has one named anchor.**
A column, a lamp, a sofa, a crooked chair. All staging ties to it. *"The hero
at the lamp, facing the door"* works. *"The hero in the room"* is a lottery.
A location delivered without an anchor is not finished.

**3 · One light logic. Never two suns.**
One source, one direction of shadows, one colour temperature, and at most one
named counter-note with a real physical source in the frame.

## Workflow

### 1 · Read the brief and classify the request

| Mode | When | What it produces |
|---|---|---|
| **NEW** | A location that does not exist yet | Full contract, all 10 sections |
| **TIME** | Existing plate, different time of day | Change-only variant + new tag |
| **WEATHER** | Existing plate, rain / snow / fog / heat | Change-only variant + new tag |
| **STATE** | Existing plate, damaged, redressed, aged, abandoned | Change-only variant + new tag |
| **ANGLE** | Existing plate, a new coverage angle needed | Angle spec + the reverse-angle recipe |
| **INTERIOR** | A vehicle or enclosed compartment | Spec'd as a **prop**, not a location — front and back separately |
| **KIT** | "How many angles do I need for this scene?" | Kit sizing only, no new plate |

Read the project's asset registry, canvas or visual bible first if one exists
in the conversation or on disk. A "new" location is very often a time or
weather variant of one already built, and a plate that serves two scenes
should be tagged for both rather than duplicated.

### 2 · Ask up to four questions, then stop

One numbered block, maximum four, always with the escape hatch: *"or say 'you
decide' and I'll make the calls and flag them."*

The four that earn their place:

1. **What happens here dramatically, and is it a dialogue scene or a
   pass-through?** This decides the angle kit, which is the budget question.
2. **What world does it belong to, and what is its colour register?** If a
   visual bible exists, read it instead of asking.
3. **What is the light source, and what time of day?** Not the mood — the
   physical source.
4. **What year, and is anything in this space older or newer than the rest?**

Skip anything the brief already answers. Rich brief in, no questions, straight
to output.

### 3 · Build the specification

Consult:
- `references/plate-rules.md` — framing, anchors, light logic, surface
  language, what must never enter a plate, banning recurring intruders
- `references/kits-and-angles.md` — kit sizing, the reverse-angle video trick,
  background plates, depth maps, the diagram split
- `references/palette-and-period.md` — world registers, the 80/15/5 ratio,
  separating similar palettes, winning a colour war, period lock
- `references/variants-and-continuity.md` — time, weather, state, vehicle
  interiors, dependency flagging
- `references/prompt-budget.md` — the character limit, budget allocation per
  section, counting, and the trim order when a brief runs over
- `references/output-templates.md` — blank forms for every mode

### 4 · Deliver, then hand off

End every NEW run with the plate brief for the image-prompt skill and one line naming the next
step. No padding.

## The output contract

Ten sections for a NEW location. Variant modes deliver sections 1, 2, 8, 9, 10
only, marked as a delta.

---

### 1 · IDENTITY HEADER

```
@loc_[PROJECT]_[NAME]_[SCENE]_v1
INT / EXT: [ ]
WORLD: [which visual register this belongs to]
FUNCTION IN THE FILM: [one line — what happens here dramatically]
SCENES: [list — if one plate serves several, tag them all: _s5-46_]
TYPE: [dialogue location / pass-through / action space / establishing]
```

### 2 · PLATE DESCRIPTOR (goes into every prompt verbatim)

Fixed slot order:

```
@loc_[PROJ]_[NAME]_[SCENE] ([DISPLAY NAME], [time of day]): [architecture and
scale] · [the ANCHOR, named first among the objects] · [surfaces and materials,
walls then floor then ceiling] · [fixtures and furniture, with positions
relative to the anchor] · [light sources, named physically] · [the wear and
reality layer] · [colour register]. Controls geometry, materials, light and
atmosphere ONLY — not framing.
```

Two rules on this block:
- **It must end with the no-framing-inheritance line, every time.** Without
  it the model hands back a near-copy of your plate instead of a new shot.
- **Objects are positioned relative to the anchor**, not to the frame — the
  frame changes every shot, the anchor does not.

Target 50–90 words.

### 3 · THE ANCHOR

```
ANCHOR: [the single object all staging ties to]
WHY IT WORKS: [visible from most angles / fixed / unmistakable / hard to
duplicate accidentally]
SECONDARY LANDMARKS: [2–4 more, for shots where the anchor is out of frame]
```

### 4 · LANDMARK INVENTORY (feeds the blocking step)

This is the handoff to whoever writes the compass. Positions in a spatial map
must come from **what is visible in the plate**, never from distances — metres
mean nothing to the model, and "to the left of the hero" means less than
nothing.

```
LANDMARKS A BODY CAN BE TIED TO:
- [object] — [where it sits in the space]
- [object] — [where it sits in the space]
- [object] — [where it sits in the space]

NATURAL CAMERA SIDE: [which wall/feature the coverage shoots from]
SUGGESTED 180° LINE: [the axis, stated once]
CORNERS AVAILABLE FOR STATIC DIALOGUE: [give a dialogue a corner, not the
whole room — less space, less choice]
```

### 5 · LIGHT LOGIC

```
PRIMARY SOURCE: [what it physically is, where it sits, what direction it
throws]
SHADOW DIRECTION: [one direction, stated]
COLOUR TEMPERATURE: [ ]
FILL: [true negative fill / soft bounce / none]
COUNTER-NOTE: [at most one, with a real source in the frame — a fire-exit
sign, a monitor, a sodium lamp through a window]
NEVER: two suns, unmotivated rim light, flat front light
```

### 6 · COLOUR REGISTER

```
BASE FIELD (80–85%): [ ]
ACCENT (10–15%): [named as a physical object with a real source, not a grade]
COUNTER-NOTE (~5%): [ ]
FINISH: [patina — dried, tarnished, aged / polish — saturated, mirror-bright,
symmetrical]
```

The finish line matters when two locations share a hue. Two rich red-and-gold
interiors read as one set unless one is patina and the other is polish.

### 7 · REALITY LAYER

The language of real surfaces, which is what beats the render look:

```
WEAR: [rust, cracks, tape, fingerprints, oil stains, water marks, scuffs at
door height, worn paths in the floor, chipped paint at the corners]
CLUTTER: [what accumulates here because of what this place is for]
PERIOD LOCK: [year] — nothing in frame newer than [year]. [Explicit list of
absent modern objects if the space would otherwise attract them.]
```

### 8 · ANGLE KIT

```
TYPE: [dialogue / pass-through / action]
REQUIRED ANGLES:
@loc_[...]_34_v1     three-quarter master        [PRIMARY — build first]
@loc_[...]_front_v1  front angle
@loc_[...]_rev_v1    reverse angle
@loc_[...]_bg_[NAME] background plate for [character]
[...]

BUILD METHOD FOR THE ADDITIONAL ANGLES: [generate from scratch / pull from a
camera-walk video — see references/kits-and-angles.md]
```

A dialogue location needs the full kit including a background plate per hero.
A pass-through location needs one angle. Say which this is and why.

### 9 · VARIANT LIST

```
@loc_[PROJ]_[NAME]_v1 — [time/weather/state] — scenes [ ] — BASE
@loc_[PROJ]_[NAME]_night_v1 — [ ] — scenes [ ] — CHANGE ONLY: [ ]
@loc_[PROJ]_[NAME]_rain_v1  — [ ] — scenes [ ] — CHANGE ONLY: [ ]

That is [N] assets, not one asset with a note.
DEPENDENCIES: [does a weather variant here require matching character states?]
```

### 10 · PLATE BRIEF → IMAGE-PROMPT SKILL + REGISTRY LINE

```
PLATE BRIEF → IMAGE-PROMPT SKILL
Framing: wide or medium, THREE-QUARTER view. Not frontal.
Content: [paste section 2]
Anchor must be clearly visible: [the anchor]
Light: [paste section 5 — one source, one shadow direction]
Palette: [paste section 6]
Surfaces: [paste section 7 wear list]
Bans: no people, no weapons, no vehicles in motion, no text or signage
lettering, no second light source, no lens flare.
[If the project uses a baked lens character, append the anamorphic/optics
block here so the plate carries the lens. Budget ~250 characters for it on
every plate.]

BRIEF LENGTH: [n] characters (~[n] words) — [within budget / trimmed from n]

→ Run this through the image-prompt skill to write the image prompt.

REGISTRY LINE:
@loc_[PROJ]_[NAME]_[SCENE]_v1 | [display] | [INT/EXT] | [world] | scenes [ ] |
angles: [n] | variants: [n] | plate: pending | stress test: pending
```

---

## Quality gate — run before delivering

- [ ] The assembled brief is under 3,000 characters, and the count is stated
- [ ] The descriptor is 50–90 words
- [ ] If the brief was trimmed, none of the six never-trim items was cut
- [ ] The descriptor ends with the no-framing-inheritance line
- [ ] The framing is three-quarter, and it says so
- [ ] A single anchor is named, plus 2–4 secondary landmarks
- [ ] Objects are positioned relative to the anchor, not to the frame
- [ ] One light source, one shadow direction, at most one counter-note with a
      real in-frame source
- [ ] The accent colour is a physical object, not a grade
- [ ] The wear/reality layer is present — a plate without it renders as CG
- [ ] No people, no weapons in the plate
- [ ] Period lock present, with absent-object list where the space invites drift
- [ ] The angle kit is sized to the scene type and justified
- [ ] Every time-of-day and weather change in the script exists as its own tag
- [ ] Dependencies flagged (character states, matching exteriors)
- [ ] Tags follow the project's existing convention exactly

## Reminders that save generations

- **A location reference controls geometry, materials, light and atmosphere —
  never framing.** If it still drags the camera onto its own axis, demote it
  further in words: *"place, set dressing and light only"*, ban shots sitting
  on the reference's axis, and anchor the shot with a foreground object.
- **If the model still grabs the wrong reference, delete that reference from
  the shot entirely.** Fewer anchors beat better instructions.
- **When a generation contradicts the real location, re-read the plate, not the
  prompt.** Scenes get written from memory and attack the wrong end of the
  space for several versions before anyone checks.
- **If the plate keeps arriving as something it isn't** — a railway that
  insists on being a station, a bar that insists on being a restaurant — ban
  the intruding elements **by name**, plus an exact count of what should be
  there. This is a deliberate exception to the no-negatives rule.
- **Never stress-test a character before their location exists.** The two
  assets pull on each other; a character tested against nothing tells you
  nothing.
- **A platform that accepts a 20,000-character prompt is not permission to
  write one.** The cap is a platform fact; the 600-word recommendation is a
  model fact. A long prompt in a big field is accepted in full and acted on in
  part.
- **If a brief will not fit, the location is usually too big.** A space needing
  3,000 characters is often two locations, or one the scene only sees a corner
  of — and a corner is better staging anyway.

---

# BUNDLED REFERENCE FILES

Wherever this skill points to a file in `references/`, read its full text here.


---

## references/kits-and-angles.md

# Kits and Angles

How many plates a location needs, and how to get them without generating each
one from scratch.

**Contents**
1. Kit sizing by scene type
2. The reverse-angle video trick
3. Background plates per hero
4. Splitting the roles of your references
5. Depth maps
6. Baking the lens into the plate
7. Angle naming

---

## 1 · Kit sizing by scene type

Size the kit to what the scene actually needs. This is the budget conversation
and it should happen before a single plate is generated.

| Scene type | Kit | Why |
|---|---|---|
| **Dialogue location** | three-quarter master · front · reverse · **one background plate per hero in the scene** | Coverage cuts back and forth; every hero needs a consistent thing behind them |
| **Pass-through** | one angle | The camera sees it once, briefly |
| **Action space** | three-quarter master · reverse · one high or low variant if the action changes the camera's height | Action crosses the space, so at least two axes are needed |
| **Establishing only** | one wide | No coverage cut into it |
| **Recurring hub** (a place the film returns to repeatedly) | full dialogue kit + every time-of-day variant it appears in | Build it once, properly; it will earn back the cost |

**The most common overspend:** a full kit for a room the camera enters once.
**The most common undershoot:** one plate for a five-minute dialogue scene,
which then produces a different room behind each character.

**Flag both.** When a user asks for a location, ask what happens there, then
state the kit size and the reason in one line.

---

## 2 · The reverse-angle video trick

You do not generate the other angles from scratch. You extract them from the
plate you already have, which is also what keeps them consistent with it.

**The recipe:**

1. **Generate a video of the empty location** — no people — with the camera
   slowly walking through the space.
2. The model **draws the other sides of the room consistently with your plate**,
   because it is working from the plate's own geometry.
3. **Screenshot the angle you need.**
4. **Bring the screenshot into an image editor model** (Seedream / Nano Banana)
   and ask it to improve the texture and the light.
5. **Save it as its own tagged location asset.**

**A full location kit out of one image.**

**Notes that matter:**
- Keep the camera walk **slow and simple** — a straight push, a slow arc. Fast
  or complex moves make the model start inventing.
- **No people in the walk video.** A person in it will end up baked into the
  angle you extract.
- The extracted angle is usually **soft and low on texture** — step 4 is not
  optional.
- Check the extracted angle against the plate for **contradictions**: a door
  that has moved, a window that has multiplied. If the walk video invented
  something, do not save it; re-run the walk.

---

## 3 · Background plates per hero

In a dialogue scene, each character is shot against a specific piece of the
room. Give each of them their own plate.

```
@loc_[PROJ]_[NAME]_bg_[CHARACTER]_v1
WHAT IS BEHIND THEM: [the specific wall, furniture, depth cue]
WHICH WAY THE CAMERA FACES FROM: [tied to the compass]
LIGHT ON THAT SIDE: [how the one light logic reads from this angle]
```

**Why this beats one master plate for everything:** in coverage the model has
to invent what is behind each speaker every time it cuts. Given a per-hero
background plate, it does not have to invent anything, and the room stops
reshuffling between cuts.

**Practical shortcut:** the per-hero backgrounds usually come out of the same
camera-walk video as the reverse angle. Pull them all in one pass.

---

## 4 · Splitting the roles of your references

**Attach a location photo and the model takes it as the framing reference** —
camera, angle, everything. That is the single most common cause of a shot
coming back as a near-copy of the plate.

**Three levels of fix, in escalating order:**

**Level 1 — the inheritance ban.** Every location reference carries it:
> Controls geometry, materials, light and atmosphere ONLY — not framing.

**Level 2 — split the roles explicitly.** Attach two references with declared
jobs:

| Reference | Its job |
|---|---|
| A flat outline **diagram** (frontal, letters instead of people) | **Locks geometry and camera** |
| The **location photo** | Feeds **surfaces and light only** |

The diagram is attached **last**, and the prompt says it out loud:
> Composition and camera = the diagram, not the location photo.

**Level 3 — demote and anchor.** When a wide shot keeps dragging the action
into the plate's own geography:
1. Demote the location to *"place, set dressing and light"*
2. **Ban shots from sitting on the reference's axis**
3. Nail the world down with foreground anchors — *"the camera looks only at
   the kitchen, red beads in the foreground, he flies headfirst through the
   beads"*

**Level 4 — delete the reference entirely.** If it still misbehaves, remove it
from that shot. **Fewer anchors beat better instructions.**

---

## 5 · Depth maps

A **depth map** is a black-and-white image where **light areas mean near
objects and dark areas mean far**. The model reads it as the **depth skeleton
of the scene** — which gives correct composition, volume and proportion.

**Worth building for:**
- Large or complex spaces where the geometry must not drift
- Any shot with significant camera movement through the space
- Action across depth
- Spaces with repeating elements (columns, arches, racking) that the model
  tends to multiply

**Not worth building for:** small bounded interiors, pass-throughs, static
dialogue in a corner.

Without one, a complex space rearranges itself between generations.

---

## 6 · Baking the lens into the plate

If the film has a lens character the video model will not hold — anamorphic
squeeze being the standard case — **move the lens one step earlier in the
pipeline and generate the plate with the effect already in it.** The model
reads the optics straight off the asset and keeps them. **The plate becomes the
lens.**

There is no "anamorphic" switch in an image model either, so it is assembled
from words. Append to the plate brief:

```
STRONG anamorphic lens character: horizontal squeeze and compression,
oval elliptical bokeh, horizontally stretched highlights, curved barrel
edge distortion, chromatic aberration toward the edges.
NO lens flares, NO light streaks, NO floating bokeh circles. 2.39:1.
```

- Dose with `subtle / gentle / moderate` → `strong / maximum`
- Ban the garbage that tags along — **at the image stage only**
- **Those words never appear in the video prompt, not even as bans.** The video
  prompt describes only clean glass and contained glows; the lens character
  comes from the plate.

**Generalise it:** anything the video model will not hold — a grade, a texture,
a format, a physical state — try baking it into the input image rather than
arguing with the video prompt.

---

## 7 · Angle naming

Keep the base name constant and suffix the angle, so every angle of a place
sorts together in the registry:

```
@loc_FILM_commons_backstage_34_v1        three-quarter master
@loc_FILM_commons_backstage_front_v1     front
@loc_FILM_commons_backstage_rev_v1       reverse
@loc_FILM_commons_backstage_bg_char1_v1  background plate for character 1
@loc_FILM_commons_backstage_bg_char2_v1  background plate for character 2
@loc_FILM_commons_backstage_night_34_v1  three-quarter master, night variant
```

**One plate serving several scenes** gets both scene numbers in the tag rather
than a duplicate asset:

```
@loc_FILM_main_street_s5-46_v3
```

Order of suffixes: `[name]_[variant]_[angle]_[version]`. Pick an order at the
start of the project and never change it — mixed suffix orders are how a
registry becomes unsearchable.


---

## references/output-templates.md

# Output Templates

Blank forms for every mode. Copy, fill, deliver.

**Contents**
1. NEW — full location
2. TIME / WEATHER / STATE — delta
3. ANGLE — additional coverage plate
4. INTERIOR — vehicle or compartment
5. KIT — sizing only
6. Registry lines

---

## 1 · NEW — full location

```
═══════════════════════════════════════════════════
1 · IDENTITY
═══════════════════════════════════════════════════
@loc_[PROJ]_[NAME]_[SCENE]_v1
INT / EXT: [ ]
WORLD: [visual register this belongs to]
FUNCTION IN THE FILM: [one line — what happens here dramatically]
SCENES: [list — one plate serving several gets both numbers: _s5-46_]
TYPE: [dialogue / pass-through / action / establishing / recurring hub]

═══════════════════════════════════════════════════
2 · PLATE DESCRIPTOR — pasted into every prompt, verbatim
═══════════════════════════════════════════════════
@loc_[PROJ]_[NAME]_[SCENE] ([DISPLAY NAME], [time of day]): [architecture and
scale] · [THE ANCHOR] · [walls, floor, ceiling with materials] · [fixtures and
furniture positioned relative to the anchor] · [light sources, named
physically] · [wear and reality layer] · [colour register]. Controls geometry,
materials, light and atmosphere ONLY — not framing.

═══════════════════════════════════════════════════
3 · THE ANCHOR
═══════════════════════════════════════════════════
ANCHOR: [ ]
WHY IT WORKS: [visible from most angles / fixed / unmistakable / not
duplicable]
SECONDARY LANDMARKS: [2–4]

═══════════════════════════════════════════════════
4 · LANDMARK INVENTORY — feeds the blocking step
═══════════════════════════════════════════════════
LANDMARKS A BODY CAN BE TIED TO:
- [object] — [where it sits]
- [object] — [where it sits]
- [object] — [where it sits]

NATURAL CAMERA SIDE: [ ]
SUGGESTED 180° LINE: [ ]
CORNERS AVAILABLE FOR STATIC DIALOGUE: [ ]

═══════════════════════════════════════════════════
5 · LIGHT LOGIC
═══════════════════════════════════════════════════
PRIMARY SOURCE: [what it is, where it sits, direction it throws]
SHADOW DIRECTION: [one direction]
COLOUR TEMPERATURE: [ ]
FILL: [true negative / soft bounce / none]
COUNTER-NOTE: [at most one, with a real in-frame source]
NEVER: two suns, rim light, flat front light

═══════════════════════════════════════════════════
6 · COLOUR REGISTER
═══════════════════════════════════════════════════
BASE FIELD (80–85%): [ ]
ACCENT (10–15%): [named as a physical object with a real source]
COUNTER-NOTE (~5%): [ ]
FINISH: [patina / polish]

═══════════════════════════════════════════════════
7 · REALITY LAYER
═══════════════════════════════════════════════════
WEAR: [with causes]
CLUTTER: [what accumulates here because of what this place is for]
PERIOD LOCK: nothing in frame newer than [YEAR].
INTRUDER LOCK: this is a [X], not a [Y]: no [a], no [b], no [c]. Exactly [N]
[key elements].

═══════════════════════════════════════════════════
8 · ANGLE KIT
═══════════════════════════════════════════════════
TYPE: [dialogue / pass-through / action] → [n] plates, because [reason]

@loc_[...]_34_v1        three-quarter master     [PRIMARY — build first]
@loc_[...]_front_v1     front
@loc_[...]_rev_v1       reverse
@loc_[...]_bg_[NAME]    background plate for [character]

BUILD METHOD: [from scratch / camera-walk extraction — see kits-and-angles.md]
DEPTH MAP: [needed / not needed] — [reason]

═══════════════════════════════════════════════════
9 · VARIANT LIST
═══════════════════════════════════════════════════
@loc_[PROJ]_[NAME]_v1        — [state] — scenes [ ] — BASE
@loc_[PROJ]_[NAME]_night_v1  — [state] — scenes [ ] — CHANGE ONLY: [ ]
@loc_[PROJ]_[NAME]_rain_v1   — [state] — scenes [ ] — CHANGE ONLY: [ ]

FIXTURE STATES REQUIRED: [windows/doors/lights that change and stay changed]
That is [N] assets, not one asset with a note.
DEPENDENCIES: [character states, matching exteriors, ambience]

═══════════════════════════════════════════════════
10 · PLATE BRIEF → IMAGE-PROMPT SKILL + REGISTRY
═══════════════════════════════════════════════════
PLATE BRIEF → IMAGE-PROMPT SKILL
Framing: wide or medium, THREE-QUARTER view — camera off-axis to the main
wall, two walls and the floor plane visible, depth reading front to back.
Not frontal.
Content: [paste section 2]
Anchor clearly visible: [the anchor]
Light: [paste section 5]
Palette: [paste section 6]
Surfaces: [paste section 7 wear list]
Bans: no people, no weapons, no vehicles in motion, no signage lettering, no
second light source, no rim light, no lens flare.
[Optics block, if the project bakes a lens character into plates — ~250 chars]

BRIEF LENGTH: [n] characters (~[n] words) — [within budget / trimmed from n]
Target 1,200–1,800. Hard stop 3,000. See references/prompt-budget.md.

→ Run this through the image-prompt skill to write the image prompt.

REGISTRY LINE:
@loc_[PROJ]_[NAME]_[SCENE]_v1 | [display] | [INT/EXT] | [world] | scenes [ ] |
angles: [n] | variants: [n] | plate: pending | stress test: pending
```

---

## 2 · TIME / WEATHER / STATE — delta

```
VARIANT SPEC — @loc_[PROJ]_[NAME]_[VARIANT]_v1 ([label])

BASE: @loc_[PROJ]_[NAME]_v1
SCENES: [ ]

CHANGE ONLY:
[complete list — nothing else]

PRESERVE EXACTLY:
architecture, the anchor and its position, all furniture positions, all
surfaces and materials, [anything else locked]

NEW LIGHT LOGIC (if the variant changes it):
PRIMARY SOURCE: [ ]
SHADOW DIRECTION: [ ]
COLOUR TEMPERATURE: [ ]
COUNTER-NOTE: [ ]

UPDATED PLATE DESCRIPTOR (full, for pasting into prompts):
@loc_[PROJ]_[NAME]_[VARIANT] ([DISPLAY NAME], [state]): [full descriptor with
the change integrated]. Controls geometry, materials, light and atmosphere
ONLY — not framing.

ANGLES NEEDED IN THIS VARIANT: [all of them / just the master — usually fewer
than the base needs]

PLATE NOTE → IMAGE-PROMPT SKILL: edit the existing plate. Do NOT regenerate the space from
scratch — the architecture, anchor and furniture positions must not move.

DEPENDENCIES: [character states, matching exteriors, ambience change]

REGISTRY LINE:
@loc_[PROJ]_[NAME]_[VARIANT]_v1 | [display] | [state] | scenes [ ] |
base: v1 | plate: pending
```

---

## 3 · ANGLE — additional coverage plate

```
ANGLE SPEC — @loc_[PROJ]_[NAME]_[ANGLE]_v1

BASE: @loc_[PROJ]_[NAME]_34_v1
WHAT THIS ANGLE SEES: [which wall, which landmarks, what depth cue closes it]
CAMERA POSITION relative to the compass: [ ]
SIDE OF THE 180° LINE: [must match the base's stated axis]
LIGHT FROM THIS ANGLE: [how the one light logic reads from here — is the
source in frame, behind camera, or side-on?]

BUILD METHOD — camera-walk extraction:
1. Generate a video of the EMPTY location from @loc_[...]_34_v1, camera
   walking slowly [describe the move]. No people.
2. Screenshot at [the moment the needed angle appears].
3. Pass the screenshot through an image editor model to improve texture and
   light.
4. Save as @loc_[PROJ]_[NAME]_[ANGLE]_v1.

CONSISTENCY CHECK: confirm against the base plate that [the anchor] has not
moved, [doors/windows] have not multiplied, and [surfaces] match. If the walk
invented anything, re-run it rather than saving.
```

---

## 4 · INTERIOR — vehicle or compartment

```
@prop_[PROJ]_[VEHICLE]_interior_[FRONT/BACK]_v1

NOTE: this is a PROP, not a location — it moves through the film and outlives
any single scene. Front and back are separate assets.

DESCRIPTOR:
@prop_[PROJ]_[VEHICLE]_interior_[FRONT/BACK]_v1 ([vehicle], [era]): [seat
material, colour, wear] · [dash / door card materials] · [what is visible
through the glass] · [the clutter specific to this vehicle] · [THE ANCHOR — a
hanging air freshener, a cracked dial, a torn seam] · [how light enters].
Controls geometry, materials and atmosphere ONLY — not framing.

GLASS HANDLING: [generic and non-specific / per-scene variants needed]
GLASS VARIANTS: [day / night / in motion / stationary]

COMPANION ASSET: @prop_[PROJ]_[VEHICLE]_interior_[the other one]_v1
EXTERIOR ASSET: @prop_[PROJ]_[VEHICLE]_ext_v1 [if the vehicle is seen outside]

REGISTRY LINE:
@prop_[PROJ]_[VEHICLE]_interior_[F/B]_v1 | [vehicle] | prop | scenes [ ] |
plate: pending
```

---

## 5 · KIT — sizing only

For when the question is "how many angles do I need," with no new plate.

```
KIT SIZING — [LOCATION], [SCENE]

WHAT HAPPENS HERE: [one line]
SCENE TYPE: [dialogue / pass-through / action / establishing]
CHARACTERS WITH COVERAGE: [n]

REQUIRED:
- three-quarter master                          [always]
- front angle                                   [dialogue only]
- reverse angle                                 [dialogue, action]
- background plate × [n]                        [one per hero with coverage]
- [high/low variant]                            [if the action changes camera height]
= [N] plates

VARIANTS ON TOP: [n] × [N] if the scene plays at more than one time of day

BUILD ORDER: master first, stress-test it with the characters, then extract
the rest from a camera walk.

SAVING AVAILABLE: [e.g. "the reverse is only needed for two lines — consider
playing them on the master and saving a plate"]
```

---

## 6 · Registry lines

One line per asset:

```
TAG | DISPLAY | INT/EXT | WORLD | SCENES | ANGLES | VARIANTS | PLATE | STRESS TEST
```

Status values: `pending` → `built` → `passed` → `approved`

**A location is not done until it has been stress-tested with a character in
it.** The two assets pull on each other — a plate that looks perfect alone can
collapse the moment a hero stands in it, and a character tested against no
location tells you nothing. Test them together, in a two-shot, at the shot
sizes the scene actually calls for.


---

## references/palette-and-period.md

# Palette and Period

Colour is decided in pre-production and baked into the plate. The colourist
later refines rather than invents.

**Contents**
1. Worlds and registers
2. The 80/15/5 frame ratio
3. Accents must be objects
4. Separating two similar palettes
5. Winning a colour war
6. Period lock
7. Building a register from scratch

---

## 1 · Worlds and registers

Split the film into **worlds**, and give each one **a single register**. Every
plate in that world is built to it. This is what makes a film look authored
rather than assembled.

A worked set, from a feature:

| World | Register |
|---|---|
| The estate | drowned khaki-green, wet asphalt |
| The grime scene | concrete and one CRT screen |
| The mother's house | warm white, honey oak |
| The old boss's club | oxblood, mahogany, tarnished gold |
| The new boss's world | lacquered crimson, mirror-bright brass |
| The river | black water |
| The police machine | grey concrete, no warm note at all |

Note that last one. **A register can be defined by an absence** — "no warm note
at all" is one of the most useful instructions in that whole table, because it
tells you what to remove from every plate in that world.

**When speccing a location, name its world first.** If the project has a
visual bible, pull the register from it rather than inventing one. If it does
not, and this is the first location of a world, say so and propose a register
the rest of the world will inherit.

---

## 2 · The 80/15/5 frame ratio

Inside a world, the frame divides:

- **80–85% base field** — the dominant colour of the space
- **10–15% one or two accents**
- **~5% counter-note**

Write it into the plate brief as a stated ratio, and repeat it as a lock in
every video prompt using that plate (`Colour 60:30:10` or `80:15:5` — use
whatever notation the project has standardised on, consistently).

**What goes wrong without it:** every plate arrives at a comfortable middle
saturation with three or four competing colours, and no two locations in the
film feel different from each other.

---

## 3 · Accents must be objects

**The accent is never graded in. It is found as an object with a real source
in the frame.**

| Weak | Strong |
|---|---|
| a green accent | a green painted door in the back wall |
| warm highlights | a sodium street lamp through the window |
| a pop of orange | an orange nylon tent under the walkway |
| a cool note | the glow of a CRT monitor on the desk |
| a red accent | a dull-red fire-exit sign deep in the corridor |
| gold highlights | one tarnished brass lamp over the corner booth |

The reason is mechanical: an accent with a physical source **behaves** — it
throws light, it occludes, it moves when the camera moves, it can be switched
off in the story. A graded accent is a flat wash that sits on top of the image
and dies the moment anything moves.

**One accent object is usually enough.** Two is the ceiling.

---

## 4 · Separating two similar palettes

**One hue is separated by finish and age, not by shade.**

Two rich red-and-gold interiors will read as one set unless you differentiate
them structurally:

| | **PATINA** | **POLISH** |
|---|---|---|
| Reds | dried oxblood, brick, faded | saturated crimson, lacquered |
| Metals | tarnished gold, dull brass, verdigris | mirror-bright brass, chrome |
| Wood | dark mahogany, scratched, waxed dull | high-gloss lacquer, seamless |
| Lighting | one aged lamp, uneven | many identical lamps, symmetrical |
| Surfaces | worn, chipped, repaired | unmarked, machined |
| Arrangement | accumulated over decades | designed, symmetrical |

Pick one axis and commit. **The lamp count is the fastest tell** — one aged
lamp versus many identical ones in symmetry reads instantly as old money
versus new money, before the audience registers a single object.

**The same technique works for other pairs:**
- Two grey institutional spaces → one is *concrete and fluorescent*, the other
  *painted breeze block and one window*
- Two domestic interiors → one *accumulated*, one *recently moved into*
- Two exteriors in the same street → one *sun-bleached south side*, one
  *permanently shaded north side*

---

## 5 · Winning a colour war

Models drift warm. A cold palette will fight you.

**Diagnose the leak first.** It is usually not the prompt — it is the
**reference itself**: a lit window in the plate, a warm globe lamp in the
corner, a practical the model then amplifies across the whole frame.

**What does not work:** negative lists. `no yellow` does nothing.

**What works — the positive-form colour law:**

```
The dominant color must be cold teal-green. Yellow exists only inside
the lamp bulb and a palm-sized halo beneath it. If the frame turns
yellow, the frame is wrong.
```

Three mechanisms in that block, all necessary:
1. **The dominant colour stated positively**
2. **The offending colour permitted, but confined to a named object and a
   stated size** — you cannot ban it, so contain it
3. **A failure condition** — *"if the frame turns yellow, the frame is wrong"*

**When a reference contains a light you cannot crop out**, overrule it in
words. The model believes this:

```
That window glowing in the reference is switched off in our film.
```

**Film stock as a palette tool.** Choose the stock for its **failure mode**,
not its reputation. One production tested two stocks and chose the one whose
**shadows drift green**, because the film lived in green — the stock's bias was
doing free work in every frame. If the project's style prefix names a stock,
make sure new plates inherit it.

---

## 6 · Period lock

**The year is a rule, not decoration.** Left alone, the model drags every plate
toward the present day.

**Put the year in the plate itself**, and repeat it in every prompt that uses
the plate. One line, always the same wording:

```
Nothing in frame is newer than [YEAR].
```

**Spaces that need an explicit absent-object list** because they attract modern
intruders regardless:

| Space | Add |
|---|---|
| Any interior with people expected | no smartphones, no glowing screens, no flat-panel displays |
| Any street | no modern car shapes, no LED street lighting, no contemporary signage, no e-scooters, no cycle lanes |
| Any office | no flat-screen monitors, no laptops thinner than [era], no cable-free desks |
| Any bar or venue | no LED strip lighting, no card readers, no digital menu boards |
| Any domestic room | no smart speakers, no flat TVs, no USB sockets |
| Any transport space | no digital departure boards, no contactless gates |

**The period tells that break first**, in order:
1. Screens and devices
2. Light sources — LED versus tungsten versus fluorescent changes the whole
   colour of a space
3. Signage typography and materials
4. Car silhouettes visible through windows
5. Socket, switch and fixture design
6. Floor and wall materials — laminate and large-format tile date an interior
   instantly

---

## 7 · Building a register from scratch

When a location is the first of a new world and no register exists, propose one
using this shape, then flag it as a decision the rest of the world will
inherit:

```
WORLD: [name]
BASE FIELD (80–85%): [one material-and-colour phrase, e.g. "drowned
khaki-green and wet asphalt"]
ACCENT (10–15%): [one or two physical objects that will recur across the world]
COUNTER-NOTE (~5%): [the one thing that disagrees with the base]
FINISH: [patina / polish]
DEFINED BY ABSENCE: [what this world never contains — often the most useful
line]
LIGHT CHARACTER: [the kind of source this world runs on]

→ This register now applies to every location in [world]. Confirm before
building more plates in it.
```

**The absence line is worth pushing for.** "No warm note at all," "no
straight lines," "nothing new," "no daylight anywhere" — a register with a
stated absence is far easier to hold across twenty plates than one defined
only by what it contains.


---

## references/plate-rules.md

# Plate Rules

The mechanics of a plate that holds its geometry across a whole scene.

**Contents**
1. Why three-quarter, and how to specify it
2. Choosing an anchor
3. One light logic
4. The reality layer — beating the render look
5. Descriptor slot order
6. What must never enter a plate
7. Banning recurring intruders
8. Interiors vs exteriors

---

## 1 · Why three-quarter, and how to specify it

**A frontal plate is flat wallpaper.** The model cannot read volume from it, so
it places bodies badly, and past the frame edges it invents new surroundings
every time it needs to widen or reframe.

**Three-quarter gives depth.** From one three-quarter plate the model will
yield almost a full circle of angles, because it has understood the room as a
volume rather than as a wall.

**How to write it into the plate brief:**

> Wide or medium, three-quarter view — the camera sits off-axis to the main
> wall, so two walls and the floor plane are all visible, with the depth of the
> space reading from foreground to back wall.

**Additions that strengthen the read of volume:**
- A **foreground occluder** — a doorframe edge, a column, the back of a chair
- **A visible floor plane running away from camera**
- **A background depth cue** — a doorway to another space, a window, a corridor
  continuing past the back wall
- **At least two different surface planes lit differently**

**When frontal is acceptable:** almost never for a scene location. It is
acceptable for a flat-on insert — a door as a subject, a poster wall, a
storefront treated as a graphic. Say so explicitly if you spec one, and give
it its own tag so nobody uses it as a scene plate.

---

## 2 · Choosing an anchor

The anchor is the object every piece of staging ties to. A location delivered
without one is not finished.

**A good anchor is:**
- **Visible from most angles in the space** — a central column beats a corner
  shelf
- **Fixed** — it cannot be moved, so it cannot drift
- **Unmistakable** — one of a kind in that room
- **Hard to duplicate accidentally** — the model will not spawn a second one

**Good anchors, by space type:**

| Space | Anchor candidates |
|---|---|
| Bar / club | the bar's corner, a single hanging lamp over one table, a mirrored back wall, a pillar |
| Domestic room | the sofa, a fireplace, a specific window, a standing lamp |
| Corridor | a dark column mid-corridor, a fire-exit door, a bend, a wall-mounted fixture |
| Warehouse | a roller shutter, a stack of pallets, a single overhead fixture, a floor drain |
| Street | a green door, a phone box, a specific lamp post, a shopfront |
| Kitchen | the range, the island, a bead curtain in the doorway |
| Office | a glass partition, one desk, the lift doors |
| Stairwell | the stair opening itself, the railing run, a landing window |

**Secondary landmarks:** name two to four more, for shots where the anchor is
out of frame. They keep the space navigable when the camera tightens.

**A note on openings:** if a shot requires someone entering or rising out of an
opening — a stairwell, a hatch, a trapdoor — the opening must be a **named,
mandatory object** in the plate. Models routinely delete openings and brick
them into solid wall.

---

## 3 · One light logic

**One source. One direction of shadows. Never two suns.**

Specify the source **physically**, not by mood:

| Weak | Strong |
|---|---|
| moody lighting | one bare bulb over the table, everything falling off into shadow |
| natural light | daylight from a single window in the back wall, throwing left to right across the floor |
| neon | one magenta sign outside the window, its glow reaching the first metre of the interior only |
| overhead lighting | cool-white fluorescent box fixtures, cool downward pools on the floor between them |
| firelight | a low ember-glow from a hearth at floor level, throwing upward onto faces |

**The counter-note.** At most one, and it must have a **real physical source in
the frame** — a fire-exit sign, a monitor, a sodium lamp through glass, a
cigarette. A counter-note without a source becomes an unmotivated coloured
wash that fights every character in the scene.

**Fill behaviour**, stated:
> true negative fill · soft bounce from the pale floor · none, shadows go to
> black

**Never in a plate:**
- Rim light — it bakes an edge glow that then drags into every video generation
  and stops reacting to the real scene light
- Two competing sources of different colour temperature, unless one is
  explicitly the counter-note
- Flat front light
- God rays, beams, shafts — unless the film's style prefix actively wants them,
  and even then they are usually a mistake in a plate because they fix the sun
  position for every shot

---

## 4 · The reality layer — beating the render look

The single fastest way to make a generated plate stop looking like a game
asset is the **language of real surfaces**.

**The vocabulary:**

> rust · cracks · tape · fingerprints · oil stains · water marks · scuffs at
> door height · worn paths in the floor · chipped paint at the corners ·
> nicotine yellowing on the ceiling · limescale · flaking plaster · patched
> render · mismatched repair · sun-bleaching on one side only · gaffer tape
> over a cable run · a repaired tile in the wrong colour · dust in the corners
> · smoke staining above a heat source · a dent at knee height

**The rule that makes it work: wear must have a cause.** Scuffs at door height
because people push through with their shoulders. A worn path in the floor
because everyone walks the same line from the bar to the toilets. Motivated
wear reads as a place; random wear reads as a texture filter.

**Clutter must be a consequence of function.** Ask what this space is *for*,
then put down what accumulates: flight cases and coiled cable backstage, milk
crates and a wedge monitor by a stage, folded newspapers and a full ashtray in
an old man's office, four grocery bags by a door.

---

## 5 · Descriptor slot order

Always this order. The model drops the tail, so the geometry sits first.

```
1  TAG + display name + time of day
2  Architecture and scale (what kind of space, how big, ceiling height)
3  THE ANCHOR — named first among the objects
4  Surfaces: walls, then floor, then ceiling — with materials
5  Fixtures and furniture, positioned relative to the anchor
6  Light sources, named physically
7  The wear and reality layer
8  Colour register
9  "Controls geometry, materials, light and atmosphere ONLY — not framing."
```

Target 50–90 words. The closing line is not optional and does not count
toward the target.

---

## 6 · What must never enter a plate

| Never | Why | Where it belongs |
|---|---|---|
| People | They become permanent residents of the space and appear in shots that don't want them | Character assets, called per shot |
| Weapons | Same, and they contaminate innocent scenes | Prop assets |
| A vehicle in motion | Freezes an action into the environment | Prop / shot |
| Text and signage lettering | Renders garbled, then needs retouching in every shot | Describe shape and colour only; flag lettering as a post cost |
| Camera or framing language | The plate is not a shot | Josh Hoole Seedance Director |
| A second light source | Breaks the one-light-logic law | — |
| Lens flare, streaks, floating bokeh | Baked in, then unremovable | — |
| Weather, if you need a dry version too | Weather is a variant, not a base | Its own tagged variant |
| Anything newer than the film's year | Period break | — |
| An emotional adjective | Renders as nothing | The colour register and the wear list carry the mood |

**Rim light gets its own line because it is the most common mistake:** a plate
with a beautiful edge glow drags that light into every scene and stops
reacting to the scene's real source.

---

## 7 · Banning recurring intruders

**This is the deliberate exception to the no-negatives rule.** When a plate
keeps arriving as something adjacent to what you asked for, ban the intruding
elements **by name**, plus an exact count of what should be present.

**The worked case:** a railway plate insisted on arriving as a *station* —
platforms, canopies, floodlight rows, a standing train. A lock listing all of
it as absent, plus an exact track count, cured it.

**Common intruder patterns:**

| You asked for | It keeps giving you | Ban list + count |
|---|---|---|
| A railway line | A station | no platforms, no canopies, no floodlight rows, no standing train, no signage — exactly two tracks |
| A bar | A restaurant | no dining tables, no table settings, no menus, no waitstaff stations — one bar counter, six stools |
| An alley | A tourist street | no shopfronts, no café tables, no string lights, no planters — two service doors, one skip |
| A flat | A show home | no styled cushions, no matching furniture set, no fresh flowers, no clear surfaces |
| A council estate walkway | A modern apartment block | no glass balustrades, no cladding panels, no landscaped planting |
| A warehouse | A film studio | no lighting rigs, no stands, no cable ramps, no marked floor |

Write the ban as a single named lock in the plate brief so it travels with the
asset:

> INTRUDER LOCK — this is a [X], not a [Y]: no [a], no [b], no [c]. Exactly
> [N] [key elements].

---

## 8 · Interiors vs exteriors

**Interiors** are the easier case: bounded, one light logic is natural, the
anchor is usually furniture or architecture.

**Exteriors** need three extra decisions, or they drift badly:

1. **Sun position, stated once** — direction and elevation. This is what a
   time variant actually changes, and it must be consistent across every
   plate that shares the scene.
2. **The horizon and the skyline** — what closes the space at the back. An
   exterior with an open back edge lets the model invent a different city
   every generation.
3. **A ground-plane texture** — wet asphalt, cracked concrete, packed earth,
   cobbles with grass between them. It is the single biggest contributor to an
   exterior reading as real.

**Exterior anchors** must be tall or fixed: a lamp post, a green door, a phone
box, a specific tree, a shopfront. Never a parked car — cars move, and the
model will move them.


---

## references/prompt-budget.md

# Prompt Budget

Seedream has a character ceiling, and the plate brief has to fit inside it.

**Contents**
1. The number to build to
2. Where the number comes from
3. The conflict, and why it exists
4. Budget allocation for a plate brief
5. Counting
6. The trim order
7. When the brief genuinely will not fit
8. Checking your own platform

---

## 1 · The number to build to

```
╔═══════════════════════════════════════════════════╗
║  BUILD TO 3,000 CHARACTERS.                       ║
║  TARGET 1,200–1,800 FOR A PLATE BRIEF.            ║
║  HARD STOP AT 3,000.                              ║
╚═══════════════════════════════════════════════════╝
```

**3,000 characters is the safe ceiling** because it is the lowest cap in use
across the platforms that serve Seedream 5.0 Pro and 5.5, and it sits inside
ByteDance's own quality recommendation. A brief that fits in 3,000 works
everywhere; a brief built to a higher cap works only on some platforms and
silently degrades on the rest.

**1,200–1,800 is the working target** for a location plate, because the ceiling
is not the thing that hurts you. Quality degradation starts long before the cap
(see §2).

---

## 2 · Where the number comes from

Three separate limits apply, and they are not the same thing.

| Limit | Value | What happens at it |
|---|---|---|
| **ByteDance quality recommendation** (5.0 Pro and 5.5) | **≤300 Chinese characters or 600 English words** | Nothing errors. The model **scatters attention and drops details** — it keeps the major elements and loses the specifics |
| **Seedream 5.5 hard limit** | **4,000 tokens** (~2,600 Chinese characters) | HTTP 400. The request fails and is not billed |
| **Platform cap** | **3,000–32,000 characters**, varies by provider | The request is rejected, or the prompt is silently truncated |

**600 English words is roughly 3,300–3,900 characters**, so a 3,000-character
brief is about 500 words — comfortably inside the recommendation and inside
every cap found.

**The quality recommendation is the one that matters for a plate.** A brief
that errors is obvious and takes thirty seconds to fix. A brief that silently
drops the wear layer, the anchor and the counter-note looks like a model
failure and costs several generations to diagnose.

---

## 3 · The conflict, and why it exists

Published caps for the same model disagree badly:

| Source | Model | Stated cap |
|---|---|---|
| Runware | 5.0 Pro | 3,000 characters |
| KIE / Nereo | 4.5 / 5.0 Pro | 3,000 characters |
| kie.ai | 5.0 Pro | 5,000 characters |
| Seedream Pro studio | 5.0 Pro | 5,000 characters |
| Venice | 5.5 | 10,000 characters |
| PixMind | 5.0 Pro | 20,000 characters |
| Argil | 5.5 | 32,000 characters |
| **ByteDance (BytePlus ModelArk)** | **5.0 Pro / 5.5** | **≤600 English words, recommended** |

**Why:** ByteDance publishes a *recommendation*, not a character cap. Each
reseller then sets its own field validation — some conservative, some matching
the token limit, some effectively unlimited. None of them changes how the model
behaves.

**The practical consequence:** do not trust a high cap on your platform as
permission to write a long prompt. A 20,000-character field will accept a
20,000-character prompt and the model will ignore most of it.

---

## 4 · Budget allocation for a plate brief

A plate brief assembled from the output contract, allocated to fit comfortably.

| Section | Target | Hard max |
|---|---|---|
| Framing statement (three-quarter, not frontal) | 120 | 200 |
| Plate descriptor (section 2) | 400–600 | 750 |
| Anchor visibility line | 60 | 100 |
| Light logic (section 5) | 200–300 | 400 |
| Palette (section 6) | 150–250 | 350 |
| Surfaces / wear (section 7) | 150–250 | 350 |
| Period lock + intruder lock | 100–200 | 300 |
| Bans line | 150 | 200 |
| Optics block, if the project bakes a lens | 250 | 300 |
| **TOTAL** | **1,200–1,800** | **2,950** |

**The descriptor is already capped at 50–90 words** by the output contract,
which is roughly 300–550 characters. That is deliberate and it is what makes
the rest of the budget work.

**If the project bakes an anamorphic or lens character into plates**, that
block costs ~250 characters on every single plate. Budget it from the start
rather than discovering it at assembly.

---

## 5 · Counting

**Count the assembled brief, not the sections.** Write the brief, then count
the whole thing, including the optics block and any locks.

```bash
# the whole brief in a file
wc -m plate-brief.txt

# a pasted string
printf '%s' "$BRIEF" | wc -m
```

**Report it in the output**, so the user never has to check:

```
BRIEF LENGTH: 1,640 characters (~273 words) — within budget.
```

**Count characters, not words.** Word counts hide the cost of long compound
colour names and material phrases, which is exactly where a plate brief gets
heavy.

**Chinese or other non-Latin briefs:** the recommendation is 300 Chinese
characters, which is far tighter than the English equivalent. If writing a
brief in Chinese, target **250 characters** and hard-stop at 300.

---

## 6 · The trim order

When a brief is over, cut in this order. Each step removes the least
load-bearing content first.

1. **Adjectives doing no work.** "Large spacious warehouse" → "warehouse,
   12 m to the roof trusses." A measurement is shorter and stronger.
2. **Duplicated material names.** If the walls, floor and ceiling are all
   concrete, say it once: "concrete throughout, except [the exception]."
3. **The third and fourth wear items.** Keep the two most motivated ones. Wear
   with a cause beats a list.
4. **The clutter list, down to three items.** Clutter reads as texture; the
   model does not need the full inventory.
5. **Secondary landmarks beyond two.** The anchor plus two is enough for a
   plate; the rest live in the landmark inventory for blocking, which does not
   go to the image model.
6. **The counter-note**, if it is not visible in this angle. Put it back on the
   angle where it appears.
7. **Restructure the descriptor into clauses.** Semicolons and middots cost one
   character; "and the", "which is", "there is" cost eight to eleven.

**Never trim, in any order:**
- The three-quarter framing statement
- The anchor
- The one-light-logic statement
- The period lock
- The intruder lock, where one exists
- The no-people, no-weapons ban

Those six are what the plate is for. If they do not fit, the problem is
elsewhere in the brief.

---

## 7 · When the brief genuinely will not fit

Rare on a plate, but it happens on a complex space with a baked lens block and
a long intruder lock.

**Three options, in order of preference:**

1. **Split the plate into two generations.** Build the base space first, then
   do a second pass with an image editor to add the dressing and wear. The
   second pass carries only what changes, so it has the whole budget for
   detail.
2. **Move the wear to an edit pass.** Generate clean, then add rust, tape,
   stains and water marks as a targeted edit. Often better anyway — edit passes
   hold texture detail more reliably than a single over-specified generation.
3. **Cut the space down.** A location that needs 3,000 characters to describe
   is usually two locations, or one location that the scene only sees a corner
   of. **Give a dialogue a corner, not the whole room** applies to the plate
   brief as much as to the staging.

**Not an option:** raising the cap because your platform allows it. The
degradation is in the model, not the field.

---

## 8 · Checking your own platform

Platform caps change, and new Seedream versions ship with new limits. Before a
big build:

1. **Find your platform's stated prompt field limit.** It is usually in the API
   reference next to the `prompt` parameter, or shown as a `0/5000` counter in
   the UI.
2. **If it is below 3,000**, use that number as the hard stop instead and
   re-budget section 4 proportionally.
3. **If it is above 3,000**, ignore it. Keep building to 3,000.
4. **Re-check when the model version changes.** Seedream 5.5 (version 261028,
   October 2026) raised the hard limit to 4,000 tokens, but **did not change the
   600-word quality recommendation.** Later versions may do either
   independently.

**The rule that survives version changes:** the cap is a platform fact and the
recommendation is a model fact. Build to the recommendation, and treat the cap
as a thing to stay safely under.


---

## references/variants-and-continuity.md

# Variants and Continuity

Day, night and rain are three assets. Never one asset with a note.

**Contents**
1. The change-only law for plates
2. Time-of-day variants
3. Weather variants
4. State variants — damage, dressing, decades
5. The open-window problem
6. Vehicle and compartment interiors
7. Dependency flagging
8. Budgeting variants from a script

---

## 1 · The change-only law for plates

A new variant is made by taking the base plate and changing **only what
changed**. The rest is preserved exactly. The variant gets its own tag and
**never overwrites the base**, because the base is still needed for the scenes
it was built for.

```
@loc_[PROJ]_[NAME]_[VARIANT]_v1
BASE: @loc_[PROJ]_[NAME]_v1
CHANGE ONLY: [complete list of differences, nothing else]
PRESERVE EXACTLY: architecture, the anchor and its position, all furniture
positions, all surfaces and materials, [anything else that must not move]
SCENES: [ ]
```

**The failure mode this prevents:** regenerating a room from scratch "but at
night" gives you a *different room* at night. Doors move. The anchor
duplicates. Furniture rearranges. Then every cut between a day scene and a
night scene in the same location reads as two different places.

---

## 2 · Time-of-day variants

Time of day is **a choice of asset variant**, never a lighting note in a shot
prompt.

**What actually changes:**

| Variant | Change-only wording |
|---|---|
| **Dawn** | light source shifts to a low warm-cool sun from [direction], long shadows running [direction], the interior still holding blue in the corners; practicals still on and reading warm against it |
| **Day** | daylight from [the named window/opening], shadows short and [direction], practicals off, the full colour of the surfaces readable |
| **Golden hour** | low sun from [direction] throwing long warm shadows across the floor plane, the back wall catching it, everything not caught falling cool |
| **Dusk** | the exterior light dropped to a cold blue field, the interior practicals now dominant and warm against it — the two temperatures meeting at the window line |
| **Night** | exterior light gone entirely; the practicals are the only sources; deep shadow between the pools; the window now reads as a dark rectangle or carries the street's counter-note |

**Rules:**
- **The sun direction, once set, is fixed for the whole film.** If a location
  has morning and afternoon variants, they must sit on the same architecture
  with the sun on opposite sides — and every exterior in that geography must
  agree.
- **Practicals switching on is a change, not a mood.** Name which fixtures are
  on in which variant.
- **Night is not day with the brightness down.** The source count changes, the
  shadow direction changes, and the colour register usually shifts. Write it as
  a different light logic, not a dimmer.

---

## 3 · Weather variants

| Variant | Change-only wording |
|---|---|
| **Rain, active** | rain falling in visible streaks against the darker surfaces, every horizontal surface wet and reflective, water running at the kerb/gutter line, the ground plane doubling the light sources as reflections |
| **Wet, after rain** | every surface dark with water and holding reflections, standing water in the low points, no falling rain, the air clear |
| **Fog / mist** | visibility falling off past [distance]; the back of the space dissolving into flat grey; every light source carrying a visible halo; contrast crushed |
| **Snow, falling** | snow falling in the foreground and midground, settled on every upward-facing surface, the ground plane broken by footprints and tyre tracks, the light flattened and bounced upward |
| **Snow, settled** | settled snow on all upward surfaces, no falling snow, the light bounced upward onto the undersides, the ground compacted and grey where walked |
| **Heat haze** | the far distance shimmering above the ground plane, hard short shadows, surfaces bleached on the sun side |
| **Wind** | anything loose in motion — a tarpaulin, a curtain, litter along the wall base, foliage — with the direction stated |

**The reflection rule:** wet ground **doubles every light source**. A rain
variant of a night exterior is a fundamentally different light logic from the
dry version, not a surface treatment. Spec it as such.

**Weather is the most commonly under-built variant** because it looks like a
filter. It is not. It changes reflectivity, contrast, colour temperature and
visible distance all at once.

---

## 4 · State variants — damage, dressing, decades

| Variant | What to change |
|---|---|
| **Damaged** | name each piece of damage and its **location and extent** — uncapped damage escalates every generation. *"The back window broken out, glass on the floor beneath it only; one chair overturned; nothing else moved."* |
| **Redressed** | the furniture and clutter change; the architecture, anchor and surfaces do not |
| **Abandoned** | dust layer, fallen plaster, vegetation entering at the openings, the practicals dead, the light now only from the openings |
| **Decades earlier / later** | surfaces, fixtures, signage and light sources change; **the architecture and the anchor stay** — that is what tells the audience it is the same place |
| **Under construction** | protective sheeting, exposed services, unfinished surfaces, work lighting replacing the practicals |
| **Post-event** | whatever the scene left behind: bottles and crushed cups after a gig, blood and disturbed furniture after a fight, water after a flood |

**The time-jump rule:** when the same place appears in two eras, **hold the
architecture and the anchor absolutely constant** and change everything else.
It is the same technique as holding a character's face across universes, and it
works for the same reason.

---

## 5 · The open-window problem

**The model trusts the reference over the story.** If the plate shows a window
closed, characters will keep finding it closed no matter how many times the
prompt says it was opened in the previous shot.

This applies to every state a fixture can be in:

> windows open / closed · doors open / closed / ajar · curtains drawn / open ·
> lights on / off · a hatch open · a shutter up / down · a gate unlocked

**The fix is always the same: make the changed state its own asset.** A
production fighting this exact problem built a separate plate with the window
open, and the continuity slips mostly disappeared.

**When speccing a location, read the scene for fixture-state changes and flag
them up front:**

```
FIXTURE STATES REQUIRED:
@loc_[...]_v1        — window closed, door shut     scenes [ ]
@loc_[...]_open_v1   — window open                  scenes [ ]
```

**Separately, in every prompt**, lock the state of every fixture visible in
frame, whether or not it matters:

> EVERY door visible in this frame stays CLOSED and MOTIONLESS from first frame
> to last.

Unlocked doors open by themselves. Consistently.

---

## 6 · Vehicle and compartment interiors

**A car interior is its own asset, and it is a PROP, not a location.**

```
@prop_[PROJ]_[VEHICLE]_interior_front_v1
@prop_[PROJ]_[VEHICLE]_interior_back_v1
```

**Front and back are separate assets.** They share almost nothing usable: the
front has the dash, the windscreen, the instrument cluster and two seats seen
from behind; the back has the seat backs, the rear doors, the parcel shelf and
a completely different geometry.

**Why it is a prop and not a location:** it moves. It appears at multiple
places in the film with different things outside its windows. Tagging it as a
location ties it to a scene it will outlive. This is reportedly one of the most
reusable assets a production builds.

**Spec it with:**

```
@prop_[PROJ]_[VEHICLE]_interior_[FRONT/BACK]_v1 ([vehicle], [era]):
[seat material and colour, wear] · [dash / door card materials] · [what is
visible through the glass — keep it generic or specify a variant per scene] ·
[the clutter that lives in this specific car] · [the one anchor — a hanging
air freshener, a cracked dial, a torn seam] · [light: how daylight or street
light enters]. Controls geometry, materials and atmosphere ONLY — not framing.

GLASS VARIANTS NEEDED: [day / night / motion-blurred / stationary]
```

**The glass is the trap.** What is outside the windows changes with every
scene, and if it is baked into the base asset it will drag the wrong street
into every car scene. Either keep the glass generic and non-specific, or build
a variant per scene where it is legible.

**Other compartments that follow the same rule:** a lift car, a train
carriage, a boat cabin, a caravan, a tent interior, a phone box.

---

## 7 · Dependency flagging

Location variants create work elsewhere. Flag it at spec time, before anyone
generates.

| A location variant of | Requires |
|---|---|
| **Rain** | matching **wet character states** — soaked clothing, flat hair — for anyone who arrives from outside |
| **Snow** | matching character states with settled snow on shoulders, breath vapour, plus one added layer of wardrobe |
| **Night** | matching **audio ambience** change; often a character wardrobe layer |
| **Any exterior time-of-day** | **every other exterior in that geography must agree** on sun position |
| **Damaged** | the props that were damaged need their own damaged states |
| **A new angle** | the compass may need restating if the natural camera side changes |
| **A time jump** | matching character age states; matching prop era variants |

Write dependencies as a line in the output so they enter the shot list rather
than being discovered mid-generation:

```
DEPENDENCIES: this variant requires @char_[X]_wet_v1 and @char_[Y]_wet_v1,
plus a matching ambience bed. Flagging now so they are budgeted together.
```

---

## 8 · Budgeting variants from a script

Read the scenes and count before building. Deliver the count plainly.

**Triggers that create a location variant:**
- Any change of time of day
- Any weather the scene specifies
- Any physical change to the space caused by the story
- Any fixture that opens, closes, switches on or breaks and stays that way
- Any time jump
- Any new coverage angle a dialogue scene needs

**Example output:**

```
VARIANT BUDGET — [LOCATION]
v1        day, dry, closed          scenes 4, 9      BASE — full dialogue kit (4 plates)
_night_v1 night, practicals on      scenes 22, 31    CHANGE: light logic
_rain_v1  night + rain              scene 44         CHANGE: wet surfaces, reflections
_dmg_v1   night + rain + damaged    scene 52         CHANGE: broken window, overturned chair

That is 4 variants. With the dialogue kit on the base, 7 plates total.
DEPENDENCIES: scenes 44 and 52 need wet character states for both leads.
```

**Two savings worth proposing:**
1. **A variant that appears in one shot** — ask whether the shot can be
   reframed onto the base plate instead. A tight angle often makes the variant
   unnecessary.
2. **A variant that never reverts** — if the space is damaged from scene 52
   onward and never repaired, that is one variant, not two.
