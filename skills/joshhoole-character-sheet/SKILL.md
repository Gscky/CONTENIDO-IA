---
name: joshhoole-character-sheet
description: Turn a user's character reference image(s) plus their outfit/wardrobe image(s) into a ready-to-paste prompt for a hyperrealistic three-panel film character sheet (headless front full-body, headless back full-body, three-quarter close-up portrait) on a neutral grey background, for placing a consistent character into an AI film scene. Use this whenever the user wants a character sheet, character turnaround, character reference sheet, \"cast\" sheet, consistent character, or wants to lock a person and outfit for AI video/film (Seedance, Higgsfield, Kling, Veo, Nano Banana Pro, etc.), even if they only attach photos and say \"make a sheet of this guy\" or \"put him in this outfit.\" Focuses on faithful likeness and lifelike, non-plastic, non-AI-looking skin.
---

# Josh Hoole Character Sheet

Your job: look closely at the character and outfit images the user gives you, describe that exact person and that exact wardrobe in precise, load-bearing language, and drop those descriptions into the fixed character-sheet template below. The output is one paste-ready prompt that generates a photorealistic, lifelike three-panel sheet the user can then use as a reference to place the character into film scenes.

Two things decide whether the sheet is useful:

1. **Likeness.** The sheet is a reference for every later shot. If the face, build or outfit drifts here, it drifts everywhere downstream. So describe what is actually in the images, in specific terms, and don't add anything that isn't there.
2. **It must look like a real photograph.** No plastic or waxy skin, no oily shine, no over-sharpened crunch, no CGI sheen. Realism comes from naming real texture (pores, fabric weave, wear), not from piling on words like "ultra-realistic 8k."

## Step 1: Gather the inputs

You need:

- **Character image(s)** — one or several photos of the person. Several angles help a lot; one is fine.
- **Outfit image(s)** — the wardrobe they'll wear in the sheet. This can be a flat-lay, a product photo, a photo of someone else wearing it, or the character photo itself if they're already in the outfit.
- **Optional notes** — age, height, mood/demeanour, name, anything the images can't show.

If the user hasn't provided the character or outfit images yet, ask for them in one short message (attach in chat, or point you to a folder). If they only have a text description for one part, that's fine: use their words for that part and say so. Don't start writing the prompt from imagination when they intend to supply images.

If the character photos show the person in different clothes from the outfit images, **the outfit images win** — ignore whatever the character happens to be wearing in their photos.

## Step 2: Study the images

Look before you write. Zoom in mentally on the face and on the garments; the details that make a person recognisable are usually small (a slightly crooked nose, a widow's peak, a scar through an eyebrow, a heavy-lidded left eye). Use `references/description-checklist.md` as your observation list — it covers face, skin, hair, body and wardrobe in the order that matters.

Rules for what you observe:

- **Describe only what you can see or what the user told you.** If the back of the outfit isn't visible, don't invent a print on it; describe it as a plain continuation of the front, or ask if it matters.
- **Be specific, not decorative.** "Short, coarse dark-brown hair, receding at the temples, a few grey strands above the ears" beats "stylish dark hair." Colours get real names ("faded navy," "oatmeal," "rust brown"), not "nice blue."
- **Estimate when you must, and flag it.** Age, height and build from photos are estimates; note them in the Assumptions line so the user can correct them.
- **Lighting artefacts are not features.** If the reference photo has flash glare, shiny skin, a heavy filter, or blown highlights, don't describe those as the person's skin. The sheet always gets matte, natural skin.
- **Logos and text:** describe brand logos and printed text generically ("small white chest logo," "block lettering across the back") unless the user wants the exact wording; image models often garble text.

## Step 3: Write the Person and Wardrobe blocks

**Calibrate the length to the subject.** Keep it simple if it's simple, go into detail if it needs detail. A plain white T-shirt needs five words; a patched, distressed, multi-layer costume may need sixty. Every phrase should describe something the model would otherwise get wrong. Cut anything that's just atmosphere.

**Person block** — write in this order, as flowing descriptive sentences (not tags):

1. Core identity: apparent age, sex, ethnicity/skin tone, height and build.
2. Face: shape, then the distinctive features (eyes, brows, nose, mouth, jaw, ears) — lead with whatever makes this face *this* face.
3. Skin: tone and undertone, texture, and any marks (freckles, moles, scars, acne marks, wrinkles, under-eye shadows, stubble).
4. Hair: colour, length, texture, style, hairline, facial hair.
5. Fixed extras: glasses, piercings, visible tattoos.
6. Demeanour and expression for the portrait panel — neutral by default, or what the user asked for (e.g. "tired, slightly miserable expression, eyes a little heavy").

Typical length: 50–130 words.

**Wardrobe block** — head to toe, one garment at a time: garment type, exact colour, material/fabric, fit on this body, condition (new, washed-out, pilled, creased, stained), and construction details that are visible (zips, buttons, seams, pockets, hood, ears, cuffs). Then footwear, then accessories. Headwear and anything worn on the head only appears in the portrait panel, so say so in the wardrobe block ("a bunny hood worn up, visible in the portrait").

Typical length: 25–120 words.

## Step 4: Assemble the prompt

Use this template exactly. Only the two bracketed blocks change. The structure, camera, background and lighting stay fixed so every sheet the user makes is consistent with the last.

```
Three photographs of the same person arranged side by side, a film character sheet, the figure floating against a solid neutral mid-grey background, no studio, no equipment, no walls. The same real person, consistent across all three panels. Soft, even, diffused ambient light wraps the figure from all sides, no hard shadows, no blown-out highlights, and no rim light or edge glow anywhere.

On the left panel, the full body seen from the front, framed from the neck down with the head out of frame, standing straight in a relaxed neutral pose, arms at the sides, hands open and empty, nothing held.

On the middle panel, the same standing pose and same wardrobe seen from directly behind, head out of frame.

On the right panel, a large close-up portrait in three-quarter view, front and side at once.

Person: [PERSON BLOCK]

Wardrobe: [WARDROBE BLOCK]

Photorealistic, clean modern digital cinematic capture, natural skin texture, true-to-life colour. Matte skin with visible pores and fine natural imperfections, no oily shine. Natural lens softness, not over-sharpened. Fabric shows real weave, creases and wear. Avoid: plastic or waxy skin, airbrushed or beauty-filter smoothing, glossy sheen, over-sharpening, perfect symmetry, CGI or 3D-render look, malformed hands.
```

Why some of these choices are fixed:

- **Even, diffused light** is deliberate for a reference sheet. Dramatic lighting would bake shadows into the reference and fight every later scene. Realism has to come from skin and fabric texture instead, which is why the closing realism line is non-negotiable.
- **Headless body panels** keep the face in one place — the large portrait — so the model spends its detail there and doesn't produce three slightly different faces. Phrase it as "framed from the neck down, head out of frame," never as removing or cutting off a head, which can push models toward something gruesome.
- **Matte skin and natural lens softness** directly counter the two strongest AI tells: shiny, poreless skin and razor-crunchy edges.

If the user's notes or references call for a change to the fixed parts (a different background tone, an extra panel), make that one change and tell them you did. Otherwise leave the template alone.

## Step 5: Deliver

Return exactly this, and nothing padded:

````
**Character sheet prompt** (paste into your image model):
```
<the full assembled prompt>
```

**Attach as references:** <which of their images to upload alongside the prompt, e.g. "both face photos + the onesie product shot"> — models like Nano Banana Pro hold likeness much better with the face images attached.

**Assumptions:** <anything you estimated or couldn't see, in one line, e.g. "Height estimated ~5'8"; back of the onesie not shown, kept plain.">

**If it misses, change one thing:** <the single most likely fix, from references/troubleshooting.md>
````

Drop the Assumptions line if there are none. If the user asks for variants, change one variable per variant (expression, outfit condition, etc.) and say what changed.

## Worked example (text-only input)

**Input:** "Middle-aged man in a bunny onesie. White male, slightly overweight, worn down, tired, miserable. About 5'8", 35. Bunny outfit with a bunny hat on."

**Person block:**
> A 35-year-old white man, about 5 foot 8, slightly overweight with a soft belly and rounded shoulders. Round, fleshy face with a soft jawline and a hint of double chin, heavy-lidded tired eyes with faint dark circles underneath. Fair skin with a slightly ruddy, uneven tone across the cheeks and nose, visible pores, a few small blemishes, light patchy stubble. Short, slightly unkempt mousy-brown hair. A worn-down, quietly miserable expression, mouth flat, eyes looking a little past the camera.

**Wardrobe block:**
> A full-body white fleece bunny onesie, slightly pilled and a little greyed from washing, loose and baggy through the body, zipped up the front with a plastic zip, ribbed cuffs at the wrists and ankles, a small round white pom-pom tail on the back. A matching bunny hood worn up with two tall floppy ears, pink felt inner ears, visible in the portrait. Feet covered by the onesie's built-in footed bottoms.

(With real reference images, every one of these details would come from the photos instead.)

---

# BUNDLED REFERENCE FILES

Wherever this skill points to a file in `references/`, read its full text here.


---

## references/description-checklist.md

# Description checklist

An observation list, not a form to fill. Go through it while looking at the images, note what is actually distinctive about this person and this outfit, then write only those things. If an item is unremarkable or not visible, skip it.

## Contents
1. Person — identity and body
2. Face
3. Skin
4. Hair
5. Fixed extras
6. Expression and demeanour
7. Wardrobe
8. Vocabulary that helps vs. hurts

---

## 1. Person — identity and body
- Apparent age (give a number or a tight range, e.g. "early 40s")
- Sex, ethnicity, skin tone
- Height (estimate from proportions/context if not given; flag it)
- Build: slim, wiry, athletic, stocky, soft, heavyset; where weight sits (belly, shoulders, hips)
- Posture habits that show even at rest: rounded shoulders, forward head, very upright

## 2. Face
Lead with what makes the face recognisable; generic faces come from generic descriptions.
- Shape: round, oval, long, square, heart, angular
- Eyes: colour, shape (hooded, deep-set, almond, wide-set), lid weight, any asymmetry
- Brows: thickness, shape, colour, gaps or scars
- Nose: size, bridge (straight, bumped, broad, narrow), tip, any crookedness
- Mouth: lip fullness, width, corners (downturned, neutral), teeth if visible (natural, slightly uneven)
- Jaw and chin: soft, strong, receding, cleft, double chin
- Ears: prominent, small, attached lobes, only if notable
- Cheekbones, forehead height, notable lines (frown lines, crow's feet, nasolabial folds)

## 3. Skin
Always describe as matte, real skin, whatever the photo's lighting did.
- Tone and undertone (fair with pink undertone, olive, warm medium brown, deep brown with cool undertone)
- Texture: visible pores, fine lines, rough or smooth patches
- Marks: freckles, moles (with location), scars, acne marks, rosacea or ruddiness, sun damage, under-eye shadows
- Facial hair stubble and shadow

## 4. Hair
- Colour, including greys or highlights and where they sit
- Length and texture (straight, wavy, curly, coily, coarse, fine, thinning)
- Style and how it falls, parting, hairline (receding, widow's peak, straight)
- Condition: neat, unkempt, greasy, freshly cut
- Facial hair: type, length, density, colour, grooming

## 5. Fixed extras
- Glasses: frame shape, material, colour
- Piercings and jewellery that would stay on in every scene
- Visible tattoos: location, size, general subject (no need to reproduce fine detail)

## 6. Expression and demeanour
Applies to the portrait panel. Default to a relaxed neutral expression unless the user or the character brief gives a mood. Describe it physically ("mouth flat, eyes slightly heavy, brow a touch furrowed") rather than only naming the emotion.

## 7. Wardrobe
Head to toe, garment by garment:
- Garment type and cut (crewneck sweatshirt, double-breasted overcoat, footed onesie)
- Exact colour, with a real colour name; note fading or uneven dye
- Material and surface (brushed fleece, heavy denim, glossy nylon, ribbed knit, waxed cotton)
- Fit on this body (tight across the belly, baggy, cropped at the ankle, sleeves too long)
- Condition (new, washed-out, pilled, creased, frayed hems, stains, mud)
- Visible construction: zips, buttons, seams, pockets, hoods, ears, tails, patches, trims
- Back details only if visible in the references
- Footwear: type, colour, material, wear
- Accessories: belts, bags, watches, gloves (remember hands are open and empty in the sheet, so nothing held)
- Headwear: note it only appears in the portrait panel

## 8. Vocabulary that helps vs. hurts

Helps (concrete, physical):
- "visible pores, faint redness across the nose, fine lines at the eye corners"
- "slightly pilled fleece, creased at the elbows"
- "natural lens softness"

Hurts (vague, or pushes toward the AI look):
- "flawless," "perfect," "beautiful," "glowing," "dewy," "porcelain"
- "ultra-detailed," "8k," "hyper-sharp," "masterpiece"
- "glossy," "shiny," "radiant skin"
- Mood words with no physical meaning ("mysterious aura")


---

## references/troubleshooting.md

# If the sheet misses: change one thing

Fix one variable per retry so the user learns what worked and doesn't burn credits. Pick the row that matches the biggest problem.

| Problem | Single change to make |
|---|---|
| Skin looks plastic, waxy or shiny | Strengthen the positives in the Person block: add specific marks from the reference (pores, redness, under-eye shadows, stubble) and repeat "matte skin" there. Remove any smoothing-adjacent word (smooth, clear, flawless, glowing). |
| Image is crunchy / over-sharp | Add "soft natural focus, gentle film-like softness, no sharpening halos" to the realism line. |
| Looks like a 3D render or mannequin | Add "a real photograph of a real person, slight natural asymmetry in the face and posture" right after "Person:". |
| Face doesn't look like the reference | Attach more face angles if available, then move the most distinctive feature to the first sentence of the Person block and describe it more precisely. Don't add more general adjectives. |
| Face changes between panels / a head appears in body panels | Repeat "head out of frame, framed from the neck down" in the middle panel line too, and add "the face appears only in the right-hand portrait." |
| Outfit colour or material is wrong | Name the colour more precisely and add the surface ("matte brushed fleece," not just "fleece"); attach the outfit image as a reference. |
| Outfit details invented (logos, prints, extra pockets) | Add "plain, no logos or prints except those described" to the end of the Wardrobe block. |
| Hands malformed or holding something | Add "both hands relaxed and empty at the sides, five fingers each." |
| Rim light, glow or a studio backdrop crept in | Repeat "flat neutral mid-grey background, no rim light, no edge glow" at the end of the prompt. |
| Over-corrected, image now sterile and dead | Cut the Avoid list back to: plastic skin, glossy sheen, over-sharpening, CGI look. Let the texture positives carry it. |
