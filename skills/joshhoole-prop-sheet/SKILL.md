---
name: joshhoole-prop-sheet
description: Turn any prop or object (photo, description, or both) into a locked Prop Spec Card plus a paste-ready Nano Banana Pro / GPT Image 2 prop-sheet prompt that always uses the same fixed layout — photorealistic top-down or three-quarter overhead shot on neutral grey concrete, soft directional light, isolated subject. Use this whenever the user wants a prop sheet, prop shot, object reference, prop reference for AI film, a consistent prop across shots, an unbranded/no-logo version of a branded item, or damaged/clean/bloodied states of an object — even if they just attach a photo and say \"make a sheet of this\" or \"I need this mug as a prop.\" Also use when batching several props for one project so they all match.
---

# Josh Hoole Prop Sheet

Your job: pin down every visible detail of a prop in a **Prop Spec Card**, then drop that detail into the **fixed prop-sheet template** below. The output is a reusable spec card plus one paste-ready prompt per state of the prop.

Why the rigid structure: these sheets are references for every later shot in a film or campaign. If the layout, surface, light or camera changes from one sheet to the next, props stop looking like they belong to the same world; if the prop detail is vague, the object drifts between generations. A fixed layout and a written spec card stop both problems.

## Model and platform parameters

Prop sheets go to **Nano Banana Pro (NBP)** or **GPT Image 2** — never a Soul model. These two give strong realistic prop detail and render exact text on objects. Default to NBP; offer GPT Image 2 as the alternative when the prop carries a lot of small exact text.

Set these in the platform UI, never in the prompt text:

- **Aspect:** 1:1 by default; **3:4 for tall props** (bottles, lamps, standing figures, anything clearly taller than it is wide when viewed).
- **Resolution:** 2k–4k (4k when the prop has fine text or texture the user cares about).

## Step 1: Gather the inputs

Work from whatever the user gives you:

- **Prop image(s)** — prop photos, screenshots, a photo of the real object. Several angles help.
- **Text description** — fine on its own, or as notes alongside images.
- **What they need:** which states (clean / worn / damaged / bloodied / wet…), whether branding and text should be kept, removed, or replaced with their own wording.

If something that changes the prompt is missing and can't be inferred — e.g. they attached a branded can but didn't say whether to keep the logo — make the safest call (remove brands, see below), say so in the Assumptions line, and keep going. Ask first only if the user clearly means to send images you don't have yet.

If the user pastes an existing Prop Spec Card, **reuse it verbatim** — don't re-describe the prop. That card is what keeps re-generations and new states identical.

## Step 2: Fill the Prop Spec Card

Study the prop before writing. Use `references/spec-checklist.md` as the observation list (it has category-specific prompts for packaging, electronics, documents, food, clothing, tools, vessels and more).

Rules:

- **Describe only what you can see or what the user told you.** Hidden sides get described as a plain continuation, not invented detail.
- **Specific, not decorative.** "Brushed stainless steel lid with a black silicone gasket" beats "sleek metal lid". Colours get real names (oxblood, sage, gunmetal), finishes get named (matte, satin, gloss, brushed, sandblasted, powder-coated).
- **Scale matters.** Give approximate real-world size so the model renders proportions right (and so the prop reads correctly next to hands in later shots).
- **Estimate and flag.** Dimensions from photos are estimates — mark them with "~" and list them in Assumptions.
- **Photo artefacts aren't features.** Studio glare, reflections of the photographer, colour casts and compression noise are not the prop.

Card format (always this exact layout):

```
PROP SPEC CARD — [Prop ID / short name]
Category:        [e.g. beverage can, handheld electronic, paper document]
Scale:           [~H x W x D cm, or "fits in one hand"]
Silhouette:      [overall shape in one line]
Materials:       [material + finish, per component]
Colours:         [named colours, per component]
Components:      [parts, closures, buttons, seams, edges, labels]
Text / markings: [EXACT text in quotes | "none — blank unbranded surfaces"]
Base wear:       [condition of the default/clean state]
View:            [top-down | three-quarter overhead] — [why, one phrase]
Aspect:          [1:1 | 3:4]
States:          [list, one asset each]
Flags:           [neutral-language substitutions used, or "none"]
```

## Step 3: Choose the view

- **Top-down** — flat or low objects whose identity is on their top face: documents, cards, phones, books, plates, keyboards, flat packaging, maps, tickets.
- **Three-quarter overhead** — anything with meaningful height or depth: bottles, cans, boxes, devices with sides, tools, shoes, bags, vessels.

Pick one per prop and keep it for every state, so the states line up as a set.

## Step 4: Branding, text and safety wording

**No logos / unbranded (the default whenever brands appear and the user hasn't asked to keep them):** remove every brand and product name from the whole prompt — including the prop name itself ("a 330ml aluminium soda can", never the brand) — and state the blankness positively: "plain unbranded wrapper, blank matte surface", "blank brushed-aluminium lid with no markings". Image models ignore "no logo" but obey a described blank surface, so always say what the surface *is*, never what it isn't.

**Exact text wanted:** put the exact wording in double quotes and say where it sits and how it looks: `the label reads "MERIDIAN COLD BREW" in bold white condensed sans-serif across the front`. Keep each text element short; NBP and GPT Image 2 render short exact text well, long paragraphs poorly. Invented or user-supplied brand names are fine; real third-party brands stay out unless the user owns them.

**Trigger-word caution:** device and weapon-adjacent props can hit safety flags and fail to generate. Describe them by neutral materials and function — e.g. "retro industrial electronic prop assembly with a red numerical readout" — rather than weapon/explosive/drug terms. `references/neutral-language.md` has a substitution list. Record any substitutions in the card's Flags line so the next state uses the same wording.

## Step 5: Assemble the prompt — fixed layout

Use this template exactly, in this order, as one paragraph. Only the bracketed slots change; the framing sentence, surface, light and tech block stay locked so every sheet in the project matches.

```
Photorealistic [VIEW] product shot of [PROP — generic name, no brands] on a neutral grey concrete surface, soft directional lighting from the upper left, isolated subject. [DESCRIPTION — scale, silhouette, materials and finishes, colours, components, in that order]. [WEAR STATE — condition for this specific state]. [SURFACES/TEXT — blank unbranded surfaces stated positively, OR exact quoted text and its placement]. 100mm macro lens at f/11, entire object in sharp focus, true-to-life colour, real material microtexture, soft natural contact shadow on the concrete, genuine photographic texture rather than a 3D-render finish.
```

Slot guidance:

- **[VIEW]** — `top-down` or `three-quarter overhead`, from the card.
- **[DESCRIPTION]** — flowing sentences, not tags. Calibrate length to the prop: a plain ceramic mug needs ~25 words, a weathered multi-part device may need ~90. Every phrase should stop the model getting something wrong.
- **[WEAR STATE]** — the only slot that changes between states (see Step 6).
- **[SURFACES/TEXT]** — always present. Even a prop with exact text gets its remaining surfaces described ("the back panel is blank matte black").
- Keep the whole prompt under ~1,500 characters; cut atmosphere, keep facts.
- No negative phrasing anywhere ("no logo", "without text", "not shiny"). Restate as the positive thing that is there.

Surface and light are locked to neutral grey concrete and soft upper-left directional light. Only change them if the user explicitly asks (e.g. pure white seamless for e-commerce) — and if they do, apply the change to every prop in that project and note it in the card.

## Step 6: States = separate assets

Each state is its own prompt and its own generation. Never combine states into one image ("clean and damaged side by side") — the model blends them.

To keep states identical apart from condition: copy the base prompt and change **only the [WEAR STATE] slot** (plus any text that the damage obscures). Everything else — view, scale, materials, colours, components, surface, light, tech block — stays word-for-word. **Branding or colourway variants** (unbranded vs. custom text, sage vs. black) work the same way: they are separate assets, and only the slot that differs ([SURFACES/TEXT] or the colour words) changes between them.

Describe damage concretely and physically: where it is, what it looks like, what material it exposes ("a deep dent across the upper third, paint chipped to bare aluminium along the dent's edge"). For "bloodied" states, describe it as dried dark-red stains and smears on specific areas, matter-of-fact, no gore language.

## Output format

Deliver exactly this, per prop:

1. **Prop Spec Card** (code block, format from Step 2).
2. **Platform:** NBP (or GPT Image 2) · Aspect [x] · Resolution [x]
3. **Prompt — [State name]** in its own code block, one per state.
4. **Assumptions:** one short line (or at most five short bullets) listing estimates and calls you made (dimensions, view choice, brand removal, neutral-language swaps), so the user can correct them.

For several props in one request, repeat the block per prop with the same locked layout, and add a one-line note that they share surface, light and tech block so they'll sit together as a set.

No preamble, no explanation of the template. If the user asks why something was done, answer then.

## Example

Input: photo of a branded energy-drink can, "need it clean and crushed for a scene, no logos".

```
PROP SPEC CARD — CAN-01 energy drink can
Category:        beverage can
Scale:           ~16 x 6.6 cm, 500 ml tall can
Silhouette:      tall slim cylinder, tapered neck, flat top
Materials:       aluminium body, satin printed coating; aluminium ring-pull lid
Colours:         body deep cobalt blue with a single lime-green vertical stripe; lid bare silver
Components:      rolled top rim, tapered neck, ring-pull tab, concave base
Text / markings: none — blank unbranded surfaces
Base wear:       factory new, light condensation-free surface
View:            three-quarter overhead — cylinder needs height and the lid visible
Aspect:          3:4
States:          clean, crushed
Flags:           none
```

Platform: NBP · Aspect 3:4 · Resolution 2k

Prompt — Clean
```
Photorealistic three-quarter overhead product shot of a tall 500 ml aluminium drink can on a neutral grey concrete surface, soft directional lighting from the upper left, isolated subject. A slim cylinder about 16 cm tall with a tapered neck and rolled top rim, satin-coated deep cobalt blue body with a single lime-green vertical stripe running from base to neck, bare silver aluminium lid with a ring-pull tab. The can is factory new and sealed, ring-pull lying flat and unopened, clean unmarked surfaces. Plain unbranded can, the blue coating and green stripe are a plain, blank satin finish. 100mm macro lens at f/11, entire object in sharp focus, true-to-life colour, real material microtexture, soft natural contact shadow on the concrete, genuine photographic texture rather than a 3D-render finish.
```

Prompt — Crushed
```
Photorealistic three-quarter overhead product shot of a tall 500 ml aluminium drink can on a neutral grey concrete surface, soft directional lighting from the upper left, isolated subject. A slim cylinder about 16 cm tall with a tapered neck and rolled top rim, satin-coated deep cobalt blue body with a single lime-green vertical stripe running from base to neck, bare silver aluminium lid with a ring-pull tab. The ring-pull is bent upward and opened, and the can is crushed at the middle into a squeezed hourglass with sharp creased folds, coating cracked along the creases to show bare silver aluminium, the can lying on its side. Plain unbranded can, the blue coating and green stripe are a plain, blank satin finish. 100mm macro lens at f/11, entire object in sharp focus, true-to-life colour, real material microtexture, soft natural contact shadow on the concrete, genuine photographic texture rather than a 3D-render finish.
```

Assumptions: size estimated from the 500 ml format; brand artwork removed and stripe kept as a plain colour block; crushed can laid on its side.

## Troubleshooting (when the user reports a bad result)

- **Logo or random text appeared** → the blank surface wasn't described concretely enough; name the finish of every printable face ("blank matte cardboard on all faces").
- **Garbled exact text** → shorten it, move to 4k, or switch to GPT Image 2; one short text element per face.
- **Looks like a 3D render / too glossy** → add a specific real-world texture to the description (fine scratches, paper fibre, pitting) and check no material is described as "glossy" unless it truly is.
- **Wrong proportions** → strengthen the scale line and compare against a familiar object ("about the length of a pen").
- **Generation refused** → check `references/neutral-language.md`; reword by material and function.
- **States don't match** → diff the two prompts; anything outside the [WEAR STATE] slot must be identical.

---

# BUNDLED REFERENCE FILES

Wherever this skill points to a file in `references/`, read its full text here.


---

## references/neutral-language.md

# Neutral Language for Flag-Prone Props

Image models can refuse or quietly distort props described with weapon, explosive, drug or violence vocabulary. For film props, describe the object by its **materials, shape and visible function** instead. The goal is an honest description of a harmless prop object, not a disguise for anything else — this is about prop appearance only, never how anything works.

## Principles

1. Name the **materials and construction** (steel tube, moulded black polymer, wrapped wire, brass fittings).
2. Name the **visible function** in everyday terms (readout, switch, handle, housing, canister).
3. Add the word **prop** or **replica** where natural.
4. Keep the substitution identical across all states of the same prop — record it in the card's Flags line.

## Substitutions

| Avoid | Use instead |
|---|---|
| bomb, explosive, IED, detonator | retro industrial electronic prop assembly, wired component housing with a red numerical readout |
| timer (on a device) | digital countdown readout, red seven-segment numerical display |
| grenade | small ribbed olive-drab metal canister prop with a ring and lever |
| gun, pistol, firearm | matte black replica handheld prop with a grip and a short barrel-shaped housing |
| rifle | long wood-and-steel replica prop with a shoulder stock |
| knife (as weapon), blade | kitchen knife / utility tool with a steel blade and [material] handle (describe as a tool) |
| bullets, ammunition | small brass cylindrical prop casings |
| drugs, cocaine, pills (illicit) | small clear zip bag of white powder prop, blister pack of plain white tablets |
| syringe (drug context) | medical syringe with clear barrel and orange cap, sealed packaging |
| blood, gore | dried dark-red stains and smears (place them precisely; no wound language) |
| poison | small amber glass bottle with a blank paper label |
| handcuffs | pair of steel restraint cuffs prop with a short chain |
| weapon case | hard-shell black equipment case with foam insert |

If a prompt still refuses after a neutral rewrite, simplify: drop the most suggestive component, generate the object plainly, and add the detail in a follow-up NBP edit.


---

## references/spec-checklist.md

# Prop Spec Checklist

Run through the universal list for every prop, then the category list that fits. Only record what you can see or were told. Skip lines that don't apply.

## Universal (every prop)

1. **What it is, generically** — the plain noun a shop assistant would use, no brand ("insulated steel water bottle").
2. **Scale** — approximate H x W x D in cm, or a familiar comparison ("palm-sized", "about the length of a pen").
3. **Silhouette** — overall shape in one line; note asymmetry, taper, curvature.
4. **Materials per component** — body, lid, handle, base, trim. Name the material AND finish (brushed / satin / matte / gloss / textured / sandblasted / powder-coated / anodised / raw).
5. **Colours per component** — real colour names; note gradients, two-tone splits, contrasting edges.
6. **Components and construction** — closures, seams, hinges, screws, buttons, ports, stitching, rivets, vents, feet, labels.
7. **Text and markings** — every printed, embossed, engraved or stamped element: exact wording, position, typeface style, colour. Decide keep / remove / replace.
8. **Base condition** — new, lightly used, worn, aged; where the wear concentrates (edges, corners, grip areas, base).
9. **Orientation** — which way up it sits, which face is the "front", whether a lid is on/off, open/closed.

## Category prompts

**Packaging (boxes, wrappers, pouches, cartons)**
- Rigid or flexible; crimped / folded / glued seams; tear notches; windows.
- Print finish: matte, gloss, foil, uncoated paper fibre.
- Which faces carry graphics. For unbranded: describe each face as blank in its real finish.

**Beverage and food containers (cans, bottles, jars, cups)**
- Fill level and liquid colour if transparent; condensation (only if wanted).
- Cap / lid type: screw cap, crown cap, ring-pull, cork, flip-top.
- Glass tint, thickness, embossing; label material (paper, shrink-sleeve, printed directly).

**Food (served or raw)**
- Doneness / ripeness, surface texture (glaze, char, crumb, sheen), garnish placement.
- Vessel it sits in — describe as its own component.

**Handheld electronics (phones, remotes, radios, devices)**
- Screen state: off (black glass) or showing specific content — describe the content.
- Button layout, ports, grilles, antenna, LEDs and their colour/state.
- Casing material and seams; screw positions; battery cover.
- For device props that might read as dangerous, see `neutral-language.md`.

**Documents and paper (letters, IDs, tickets, maps, notebooks)**
- Paper weight and colour (bright white, ivory, kraft, newsprint), fold lines, edges (clean, torn, deckled).
- Ink type (print, typewriter, handwriting in blue ballpoint…), stamps, signatures — describe, don't reproduce real IDs or official seals.
- Fictional organisations only; never a real government or institution's document.

**Clothing and textiles (flat items, bags, accessories)**
- Fabric and weave (denim twill, waxed canvas, jersey knit), weight, drape.
- Hardware: zips, buckles, snaps — metal finish.
- Stitching colour, labels, patches, pilling, fraying.

**Tools and hardware**
- Head and handle materials separately; grip texture; machining marks; rust or patina location.

**Jewellery and small precious objects**
- Metal and karat look (yellow gold, rose gold, sterling, oxidised silver), stone cut and colour, setting style, chain link type.

**Vessels, ceramics, glassware**
- Glaze type (gloss, crackle, matte, reactive), clay body showing at the foot, rim thickness, handle shape.

**Furniture-scale or tall props**
- Use 3:4 aspect; give height clearly; describe legs/base and the top surface separately.

**Medical, lab and pharmaceutical items**
- Describe by container and material (amber glass vial with white plastic cap, blank label). Avoid naming specific drugs or controlled substances.
