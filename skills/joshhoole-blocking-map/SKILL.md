---
name: joshhoole-blocking-map
description: Josh Hoole's GPT Image method for top-down blocking maps: a labelled overhead schematic of a film scene showing where every character, prop, vehicle and building sits, which way each person faces, sight lines, cameras with field-of-view cones, and light sources. Use whenever the user wants a blocking map, blocking diagram, overhead plan, floor plan, bird's-eye staging, set map, camera plot or lighting plot, attaches a frame or script and asks who stands where, or needs a staging reference for Seedance or Higgsfield video. Delivers the GPT Image 2.x prompt, settings, tags, fix-by-edit prompts and the video connector block.
---

# JOSH HOOLE BLOCKING MAP v4 — top-down blocking & lighting plan

A blocking map is a director's floor plan of one scene, seen from directly above. One glance must answer five questions:

1. **Where is the set?** Buildings, walls, doors, windows, sidewalk, curb, street, rooms.
2. **Where are the objects?** Vehicles, furniture, props, at true relative size and pointing the right way.
3. **Where are the people?** Each character as a coloured figure seen from above, on an exact mark.
4. **Which way do they face, and at whom?** A facing arrow on every character, plus sight lines between characters who look at each other.
5. **Where are the camera and the light?** Camera icons with dashed field-of-view cones; every light source marked where it physically sits, with an arrow showing where it throws.

Plus a title banner and a legend, so the map reads without explanation.

The map is generated with **GPT Image 2.x** (default GPT Image 2.6 on Higgsfield, or ChatGPT). It is a planning document for the director first, and a position reference for the video model second.

---

## Why the prompt is written this way

- **GPT Image cannot reliably turn a camera-view photo into a floor plan on its own.** It will copy the photo's angle. So the prompt describes the plan in words — every object's region in the image, its orientation and its distance from landmarks — and any attached frame is used only to identify what is in the scene.
- **Fix the orientation once.** Every map states what the top of the image is (usually the back of the set — the building, the far wall). Without it, left/right and facing directions are meaningless.
- **Place things by image region,** not by vague words: "top 30% of the image, full width", "centre, just below the curb line", "bottom-left corner". GPT Image follows regions well; it ignores "near" and "beside".
- **Give true relative scale.** A person's shoulders are about 0.5 m across; a sedan is about 5 m long and 2 m wide; a doorway is about 2 m. Say "the car is about ten shoulder-widths long" so people don't come out car-sized.
- **Text renders well but not perfectly.** List every label word-for-word in quotes, keep each label to 5 words or fewer, and say that no other text appears. Then spell-check the result — a dropped letter in the title is the classic miss.
- **Hex codes keep colours identical across every map in the project.**
- **Fix near-misses by editing, not rerolling.** "Change only X, keep everything else" works very well on GPT Image.

---

## PROJECT SETUP (once per project)

### Cast Colour Table
Each character keeps one colour for the whole film, so the same person is the same colour in every map, even when they swap seats between shots. Colours are bright enough to read on the dark background.

| Slot | Name in prompt | Hex |
|---|---|---|
| 1 | amber | #E0A030 |
| 2 | cyan | #35C6D8 |
| 3 | magenta | #D04F9A |
| 4 | lime green | #8CC63F |
| 5 | violet | #8E6AD8 |
| 6 | coral | #E5684C |
| 7 | sky blue | #5B9BE6 |
| 8 | pale pink | #F2A6C8 |

Light arrows use the colour of the light itself (warm-white, orange, red/blue, cool blue). If a light's colour clashes with a character's colour in the same scene, keep the character's colour and shift the light arrow's label colour, so a figure is never mistaken for a light.

Record it as `[character tag] → slot` (e.g. `@char_FILM_veteran → 1 amber`).

### Style Lock (paste VERBATIM into every map prompt — never reword it)

```
Top-down orthographic overhead view: the camera looks straight down at the set from directly above, with no perspective tilt and no horizon. A clean, readable illustrated blocking diagram in the style of a film director's floor plan, on a dark charcoal background (#2B2E33). Buildings, walls, sidewalks, roads, vehicles and props are drawn as simplified top-down shapes with crisp light-grey outlines, subtle flat shading and light surface texture (brick, asphalt, paving), all at true relative scale. Characters are seen from directly above — the top of the head, shoulders and arms — each filled in one solid cast colour, with no faces. Every character has one short solid white arrow starting at the body and pointing the way they face. Sight lines between characters who look at each other are thin dotted white lines. Cameras are small white camera icons with two dashed white lines forming their field-of-view cone. Each light source is drawn where it physically sits, with one arrow in the light's own colour showing the direction it throws. Labels are bold uppercase sans-serif text inside rounded rectangular callout boxes with a thin outline in the label's colour, each joined to its object by a thin leader line. A title banner runs across the top; a legend panel sits in the bottom-right corner. High contrast, generous spacing, nothing overlaps a label.
```

**View option.** The default is true top-down. If the user wants building fronts, signs and doors readable (like a street scene where the facade matters), swap the first sentence for: `High-angle overhead view, about 60 degrees down from horizontal, looking toward the back of the set, so building fronts, doors and signs are readable while the ground plan stays clear.` Use the same view for every map in a project.

---

## THE WORKFLOW

**STEP 1 — Gather.** Work from whatever the user gives: a frame from the shot, a script or scene description, a location spec, character tags, a list of cameras. If something load-bearing is missing (where the camera sits, which way a character faces) and can't be inferred, ask at most two short questions. Otherwise decide, and list the decisions as assumptions.

From a single frame you can see only what is in front of the camera. Place the camera itself on the map (it is where the frame was shot from), and flag anything behind the camera as assumed.

**STEP 2 — Write the PLAN.** Before writing the prompt, lay the scene out as a plan: orientation, zones, objects, characters, cameras, lights, labels. This is the thinking that makes the map right; the prompt is built from it.

**STEP 3 — Deliver the map package,** always together:
1. **Settings** (block below).
2. **The map prompt** (template below), in one code block.
3. **Tags:** `@staging_[PROJECT]_[scene]_[version]` for the result, and `@loc_[PROJECT]_[name]_[scene]_[version]` for the source frame if there is one.
4. **Assumptions:** one short list of anything decided rather than given.

**STEP 4 — QA the generated map** (checklist below). Near-miss → one fix-by-edit prompt per problem. Badly wrong → fix the PLAN and regenerate, bumping the version.

**STEP 5 — When the map goes into a video prompt,** deliver the connector block (template below).

---

## SETTINGS (deliver with every map prompt)

```
MODEL: GPT Image 2.6 (Higgsfield: gpt_image_2_6, Sunburst — best layout and text). ChatGPT image generation works too.
REFERENCES (optional): image 1 = the source frame (content only). Image 2 = a map whose look the user likes, or the project's first approved map (style anchor).
ASPECT RATIO: 16:9 by default (room for the legend). 21:9 for long streets or corridors; 4:3 or 1:1 for square rooms.
QUALITY: high (labels need it). RESOLUTION: 2k.
OUTPUT: PNG, background opaque. BATCH: 2, keep the one with the cleanest labels.
```

In ChatGPT there are no settings: attach the images in order and keep the aspect-ratio line in the prompt.

---

## MAP PROMPT TEMPLATE (fill the brackets, keep the section labels)

```
GOAL: A top-down blocking and lighting plan for one film scene. It must show at a glance where every person, vehicle, prop and building is, which way each person faces, where the camera is and what it sees, and where the light comes from. Clarity of positions and directions matters more than anything else.

[Only if a frame is attached:]
IMAGE 1 — CONTENT ONLY: use it to identify the set, objects, vehicles, people and lights in this scene. Do not copy its camera angle, framing or photographic look. The output is the overhead plan described below.
[Only if a style anchor is attached:]
IMAGE 2 — STYLE ONLY: match its drawing style, colours, label boxes, arrows and legend design. Ignore its content and layout.

STYLE:
[paste the Style Lock verbatim]

ORIENTATION: The top of the image is [the back of the set, e.g. "the motel building"]. The bottom of the image is [e.g. "the far side of the street, where the camera stands"].

SET AND ZONES (from top to bottom of the image):
- [Top 30%, full width]: [building / wall / room edge, with doors, windows and signs at exact positions, e.g. "double doors at the centre of the building front, crossed with yellow tape"].
- [Next band]: [sidewalk / floor area].
- [Line]: [curb / threshold].
- [Bottom half]: [street / rest of the room].

OBJECTS AND VEHICLES:
- [Object]: [exact region of the image], [orientation, e.g. "parked along the curb, nose pointing to the right edge"], [size relative to a person, e.g. "about ten shoulder-widths long"].
- [...]

CHARACTERS — exactly [N] people:
- Character [A], [colour name] (#[hex]): stands [exact mark, relative to a landmark, e.g. "on the sidewalk directly in front of the taped doors, one step from them"]. Facing: [direction, e.g. "toward the doors, back to the street"] — white facing arrow pointing [up / down / left / right / toward X]. Pose from above: [e.g. "leaning back against the car's street-side rear door", "hands together at the chest"].
- [...]
SIGHT LINES: [e.g. "a dotted white line from B to A" — or "none: A and B do not look at each other"].

CAMERAS:
- CAM [1]: white camera icon at [exact region], pointing [direction]; its dashed field-of-view cone opens [narrow / medium / wide] and covers [what is inside the cone].

LIGHT SOURCES:
- [Source] at [exact position], [colour] glow, arrow pointing [throw direction].
- [...]

LABELS — each appears exactly once, spelled exactly as written, and no other text appears anywhere:
- Title banner: "[TITLE]"
- "[LABEL 1]" → [what it points to]
- "[LABEL 2]" → [...]

LEGEND (bottom-right panel, title "LEGEND"), exactly these rows:
- [amber figure icon] = "CHARACTER A"
- [cyan figure icon] = "CHARACTER B"
- [dashed cone icon] = "CAMERA FIELD OF VIEW"
- [white arrow] = "FACING DIRECTION"
- [coloured arrow] = "LIGHT DIRECTION"

CONSTRAINTS: Straight-down overhead view only. Exactly [N] people and no others. No text except the title, labels and legend listed above. No extra vehicles, props or buildings. Labels never cover a character, a facing arrow or a light arrow. Aspect ratio [16:9].
```

Template rules:
- **Every character gets a mark tied to a landmark** ("one step in front of the doors", "leaning on the car's rear door"), never just a region.
- **Facing is written twice:** in words ("toward the doors, back to the street") and as an arrow direction ("pointing up"). They must agree.
- **Left/right always mean the image's left/right** as you look at the map, never a character's own left/right.
- **Vehicles get a nose direction.** Cars are the object most often drawn backwards.
- **Labels: short, uppercase, quoted, once each.** A label longer than 5 words gets shortened, or split into a two-line label ("LIGHTER PRACTICAL" / "(WARM ORANGE)").
- **Legend rows must match what is on the map:** no row for something that isn't drawn.
- **Background extras** are tiny grey figures with no label and no arrow, unless they matter to the blocking.

---

## FIX-BY-EDIT (one fix per pass)

Attach the generated map as Image 1 and nothing else.

```
Image 1 is a top-down blocking diagram. Change only this: [ONE fix, e.g. "the title text must read exactly 'MOTEL 49 — OVERHEAD BLOCKING & LIGHTING'" / "turn the amber figure's white arrow so it points up toward the doors" / "move the cyan figure to the street side of the car, leaning on its rear door"]. Keep everything else exactly as it is: every other figure, object, arrow, label, colour, the legend, the layout and the background. Do not add any new text or elements.
```

Use the latest output as the next Image 1 each time, and repeat the keep-list every time. If two edits haven't fixed it, regenerate from a corrected PLAN.

---

## QA CHECKLIST (run on every generated map)

1. **Spelling:** the title, every label and every legend row are spelled exactly as written.
2. **View:** true top-down (or the chosen high-angle view), with no perspective drift on some objects.
3. **Count:** exactly the listed people, vehicles and props, with no invented extras or extra text.
4. **Marks:** each character is on the right mark relative to its landmark.
5. **Facing:** every facing arrow points the way the PLAN says; sight lines connect the right people.
6. **Scale:** people, cars and doors are in believable proportion.
7. **Camera:** the icon is in the right place and the cone covers what the shot sees.
8. **Light:** each source is at its real position, in the right colour, throwing the right way.
9. **Colours:** characters match the Cast Colour Table and earlier maps in the project.
10. **Readability:** no label covers a figure or an arrow; the legend matches the map.

---

## CONNECTOR BLOCK (paste into the Seedance / Higgsfield video prompt)

Video models think in camera frames, not floor plans. So the connector does two jobs: it tells the model the map is notation only, and it **translates the plan into what the chosen camera sees.** Attach the map LAST, after the location and character references.

```
@staging_[PROJECT]_[scene]_[version] — OVERHEAD BLOCKING PLAN, POSITIONS ONLY
This reference is a top-down plan of the set. Read from it only where each person, vehicle and object stands, which way each person faces, and where CAM [n] sits. The shot is filmed from CAM [n]'s position as a fully photoreal live-action frame. All text, arrows, dashed lines, colour coding, the legend and the overhead view are planning notation; the shot contains none of them. Every visual quality — light, colour grade, faces, wardrobe, materials — comes from @loc_[PROJECT]_[name]_[scene]_[version] and the character references.

LETTER LEGEND
@A = the [AMBER] figure on the plan = [character tag].
@B = the [CYAN] figure on the plan = [character tag].
[...one line per figure...]

FROM CAM [n] (what the plan means in this frame):
[e.g. "@B is in the foreground, frame-right, leaning on the rear door of the black sedan, facing the camera, lighting a cigarette. The sedan runs across the middle of the frame, nose to frame-right. @A is in the background, frame-centre, at the motel's taped double doors, back to camera. The police cars are in the far background, frame-right."]

Everyone stays on their mark, facing the mapped direction, until their scripted action.
```

---

## WORKED EXAMPLE — Motel 49 (street scene, night)

PLAN: top of image = the motel; one sedan along the curb; A at the doors, B leaning on the car's street side; CAM 1 low in the bottom-left; light from the sign, the lighter, the police lights and a cool backlight down the street.

Settings: GPT Image 2.6 Sunburst · 16:9 · high · 2k · PNG opaque · batch 2 · high-angle overhead view option (so the sign and doors read).

```
GOAL: [as template]

STYLE: [Style Lock, with the high-angle overhead first sentence]

ORIENTATION: The top of the image is the front of the motel building. The bottom of the image is the far side of the street, where the camera stands.

SET AND ZONES (top to bottom):
- Top 35%, full width: a single-storey brick motel. At the centre of its front, a pair of grey double doors crossed with yellow tape. Directly above the doors, a lit sign reading "MOTEL 49". Two barred windows to the right of the doors, one to the left.
- Next band: a concrete sidewalk running the full width.
- A clear curb line below the sidewalk.
- Bottom half: a dark asphalt street with dashed lane markings on the right side.

OBJECTS AND VEHICLES:
- A long black 1970s four-door sedan parked along the curb at the centre of the image, nose pointing to the right edge, about ten shoulder-widths long.
- At the right edge of the street, two black-and-white police cars parked one behind the other, light bars on, noses pointing left.
- At the top-right, on the sidewalk past the motel, a white ambulance with a red stripe, nose pointing left.

CHARACTERS — exactly 2 people:
- Character A, amber (#E0A030): stands on the sidewalk one step in front of the taped double doors. Facing: toward the doors, back to the street — white arrow pointing up at the doors. Pose from above: arms at the sides.
- Character B, cyan (#35C6D8): stands on the street side of the sedan, leaning back against its rear door, legs crossed at the ankle. Facing: away from the car, toward the camera — white arrow pointing down. Pose from above: both hands together at the chest, cupping a small flame.
SIGHT LINES: none — A and B face away from each other.

CAMERAS:
- CAM 1: white camera icon on a tripod in the bottom-left corner, low to the ground, pointing up and to the right; its dashed cone opens wide and covers B, the sedan and the motel doors with A.

LIGHT SOURCES:
- The "MOTEL 49" sign above the doors, warm-white glow, yellow arrow pointing down onto A.
- The lighter in B's hands, small warm-orange glow.
- The police light bars at the right edge, red and blue, red arrows pointing left toward the sedan.
- A cool blue backlight with drifting smoke from the top-right, down the street, cyan arrow pointing down-left.

LABELS — each appears exactly once, spelled exactly as written, and no other text appears anywhere:
- Title banner: "MOTEL 49 — OVERHEAD BLOCKING & LIGHTING"
- "MOTEL (BUILDING FOOTPRINT)" → the building roof
- "SIGN PRACTICAL (WARM-WHITE GLOW)" → the sign
- "TAPED DOUBLE DOORS" → the doors
- "A — AT MOTEL ENTRANCE" → the amber figure
- "B — LIGHTING CIGARETTE" → the cyan figure
- "LIGHTER PRACTICAL (WARM-ORANGE)" → the flame
- "POLICE LIGHTS (RED/BLUE)" → the police cars
- "COOL BACKLIGHT / SMOKE EDGE" → the blue haze
- "CAM 1 — LOW STREET-SIDE ANGLE" → the camera
- Zone labels: "SIDEWALK", "CURB", "STREET (ROADWAY)"

LEGEND: amber figure = "CHARACTER A"; cyan figure = "CHARACTER B"; dashed cone = "CAMERA FIELD OF VIEW"; white arrow = "FACING DIRECTION"; coloured arrow = "LIGHT DIRECTION".

CONSTRAINTS: Exactly 2 people and no others. No text except the title, labels and legend listed. No extra vehicles. Labels never cover a figure or an arrow. Aspect ratio 16:9.
```

Tags: result → `@staging_FILM_motel49_v1` · source frame → `@loc_FILM_motel49_s04_v1`.

---

## TAG NAMING

- `@staging_[PROJECT]_[scene]_[version]` for maps; `@loc_[PROJECT]_[name]_[scene]_[version]` for source frames. `[PROJECT]` in ALL CAPS.
- Bump `_v2`, `_v3` on every retake or adopted edit, and reference only the active version per shot.

## EXTENSIONS

- **Movement:** draw the character twice — a faded ghost figure on the start mark and a solid figure on the end mark — joined by a dashed arrow in the character's colour. Label it with the beat: "A1 → A2 (ON 'GET IN')".
- **Several cameras:** CAM 1, CAM 2... each with its own icon, cone and label; say which camera each video shot uses in the connector.
- **180° line:** a long dashed red line across the set, labelled "180° LINE"; every camera icon stays on one side of it.
- **Trajectories** (a bullet, a thrown object, a car's path): a dashed line in an unused palette colour with a small arrowhead, from start to end, labelled with the trigger beat.
- **Interiors:** walls as thick outlines with door gaps showing which way each door swings; furniture as simple top-down shapes.

## KNOWN FAILURES

- **Misspelled or missing letters** → fix-by-edit with the exact text in quotes; shorten long labels.
- **Invented labels or extra text** → keep the "no other text" line; name the intruding text in CONSTRAINTS next time.
- **Perspective creeps in** (some objects drawn from the side) → repeat "seen from directly above" in that object's line.
- **Characters drawn as full side-on people** → "seen from directly above: only the top of the head, shoulders and arms".
- **Arrow points the wrong way** → fix-by-edit with "turn [colour] figure's arrow to point [direction]".
- **People the size of cars, or tiny cars** → add the shoulder-width scale to the vehicle line.
- **Map copies the attached photo's angle** → strengthen the IMAGE 1 CONTENT ONLY line, or drop the photo and work from the PLAN alone.
- **Map text leaks into the video** → keep the notation line in the connector, attach the map last, and make sure the FROM CAM paragraph carries the staging in words.
