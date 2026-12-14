# Prompts que faltan: planos 1, 4 y 5 (13 dic 2026)

Plan: 5 planos, 19 s, 9:16. 1 selfie → 2 lo ve (foto 4 v1) → 3 el polerón (foto 3) → corte → 4 acomodándoselo → 5 se sienta (fin).
Los planos 2 y 3 ya tienen prompt (videos A y B en `escena_poleron_asiento/prompts_videos_A_B.md`).
Regla de cara (lo aprendido): GPT Image 2.6 con la cara de frente y de perfil de la hoja v12 + Element "Gabo v2", sin describir la cara. El pelo sale de tus fotos, no de la toma 1b.

## Referencias (ids de Higgsfield)

| Qué | Id |
|---|---|
| Selfie del metro (foto de inicio del plano 1) | job f268e131 (lo confirmo contra Gabo_selfie_metro.png antes de generar) |
| Placa A vacía | job 52e2e17a |
| Placa B vacía | job ac2e7d4a |
| Foto 4 v1 (ropa: polera, reloj, jorts) | job 15860c3f |
| Polerón catálogo v2 | job 77e1a822 |
| Hoja v12, cara de frente | media 977a48ba |
| Hoja v12, cara de perfil | media a6dbd0ea |
| Element "Gabo v2" (20 fotos reales) | 2da3a45b |

---

## Plano 1 · La selfie · video (v2: sin la exhalación, boca cerrada)

Kling 4.0, imagen a video, 720p, 5 s, 9:16. Foto de inicio: la selfie. 12,5 cr.

```
9:16, 5 seconds, one continuous shot, no cuts. Photoreal, like a real front-camera phone video at night, real-time speed.

START FRAME — the start image is the exact first frame: the same young man, face, hair, black t-shirt and metro car. Keep them exactly as they are for the whole shot.

THE SET — inside an empty metro car running fast through a dark tunnel at night. Behind him, the car windows are black with tunnel lights rushing past.

WHAT HAPPENS — he holds the phone in front of his face and looks at the screen, tired and calm, lips closed and relaxed. The train is moving the whole time: the picture sways and jolts slightly with every rail joint, his head and shoulders rock with the train, and loose strands of his hair tremble a little. About every second a band of light from the tunnel slides across his face from one side to the other, and the tunnel lights streak past in the window behind him. Around 2.5 s he blinks slowly. His mouth stays closed and still for the whole shot. At the end the train goes over a small bump and the picture jolts once.

CAMERA — handheld front-camera selfie at arm's length, slightly below his face, with the small natural shake and sway of a phone held on a moving train; no zoom.

LIGHT — cold white fluorescent light from the car ceiling, plus the moving bands of tunnel light.

LOCKS — his face, hair, eyebrows, the small mole on his cheek and the black t-shirt stay exactly as in the start image; eyes on the screen just below the lens.

NEGATIVE — no slow motion; no opening the mouth, no sighing or blowing air; no looking straight into the lens; no change to his face or hair; no other people; no text, signs or logos; no cuts.
```

Qué puede fallar y cómo lo minimizo:
- Que el tren se vea quieto: el movimiento viene de 3 cosas a la vez (vaivén, luces que cruzan la cara y luces en la ventana) y del sonido, que va en la edición.
- Que mire al lente: pido los ojos en la pantalla, justo bajo el lente.
- Las correas de la mochila quedan como están; casi no se ven.

---

## Plano 4 · Acomodándoselo · foto de inicio

GPT Image 2.6, 2k, calidad high, 9:16. 2 cr. Esta foto también fija la ropa para el plano 5.
Image 1 = placa A · Image 2 = polerón catálogo v2 · Image 3 = foto 4 v1 · Image 4 = hoja, frente · Image 5 = hoja, perfil · Element "Gabo v2".

```
Image 1 is the empty set: keep its camera, framing, poles, red seats, door, windows, walls, ceiling, floor and light exactly as they are. Add one person into Image 1: <<<2da3a45b-e4a9-469d-83f6-d5bd564746dc>>>, with exactly the face of Images 4 and 5 and his own hair as in his photos. He stands in the aisle between the two steel poles, facing the camera, seen from mid-thigh up. He has just put on the hoodie from Image 2 and is settling it: both hands pull the hem down at his hips, the hood rests down on his back, the sleeves are slightly bunched at the wrists. He looks down at the front of the hoodie, calm, eyes open. Take the hoodie exactly from Image 2: same black color, heavy fabric, fit and details. From Image 3 take only his light blue denim jorts and the black digital watch on his right wrist. Light from the white ceiling panels of Image 1, soft and even, matte skin. Real smartphone photo, real skin texture with pores, real fabric creases. No backpack, no other people, no text, no logos.
```

## Plano 4 · Acomodándoselo · video (transición desde el negro del polerón)

Idea del corte: el acercamiento del plano 3 termina, en la edición, sobre el negro del polerón tirado. El plano 4 parte pegado a la tela negra del polerón en tu pecho y se abre hasta el plano medio. Así el salto se siente como transición y no hay manos.

Kling 4.0, 720p, 4 s, 9:16, foto de inicio + foto final. 10 cr.
- Foto de inicio: un recorte cerrado del pecho de la foto del plano 4 (solo tela negra y el borde del cuello). Lo hago yo recortando la foto aprobada; no gasta créditos.
- Foto final: la foto del plano 4 completa.

```
9:16, 4 seconds, one continuous shot, no cuts. Photoreal, like a real phone video at night, real-time speed.

START AND END FRAMES — the start image is the exact first frame: an extreme close-up of the black hoodie fabric on his chest. The end image is the exact last frame: the same young man in the same black hoodie, seen from mid-thigh up in the metro car. The shot travels from the first to the last.

THE SET — the same empty metro car running through the dark tunnel; tunnel lights pass across the black windows behind him.

WHAT HAPPENS — 0–1.5 s: the camera starts on the black fabric and pulls back smoothly as he gives the hem one tug down with both hands; the heavy fabric settles. 1.5–3 s: as the camera keeps pulling back, his chest, shoulders and then his face come into frame; he straightens the right sleeve with his left hand. 3–4 s: the camera settles at the final framing; he looks down at the hoodie and gives one small slow nod, mouth closed, an approving "mm, not bad" face.

HOW HE MOVES — small, natural movements at real speed; he sways a little with the train. He never looks at the camera.

CAMERA — one smooth pull-back from the fabric to the final framing, at chest height, with the tiny sway of the train.

LIGHT — cold white fluorescent light from the car ceiling, soft shadows, the same for the whole shot.

LOCKS — his face, hair, the hoodie (no print, no logo, hood down), jorts and watch exactly as in the end image; five fingers on each hand.

NEGATIVE — no slow motion; no change to face, hair or clothes; no extra or melted fingers; no other people; no text or logos; no cuts.
```

Si la transición sale rara, el plan B es el plano fijo: solo la foto completa como inicio y la misma acción sin el acercamiento.

---

## Plano 5 · Se sienta · fotos de inicio y final

GPT Image 2.6, 2k, high, 9:16. 2 cr cada una (4 cr).
Image 1 = placa B · Image 2 = foto del plano 4 aprobada (ropa) · Image 3 = hoja, frente · Image 4 = hoja, perfil · Element "Gabo v2".

Foto de inicio (de pie frente al asiento):
```
Image 1 is the empty set: keep its camera, framing, door, red seats, pole, walls, ceiling, floor, black windows and light exactly as they are. Add one person into Image 1: <<<2da3a45b-e4a9-469d-83f6-d5bd564746dc>>>, with exactly the face of Images 3 and 4 and his own hair as in his photos. He stands in the aisle in front of the red seats on the left of the frame, seen full body, turned three-quarters toward the seats, about to sit down, calm and tired. Outfit exactly as in Image 2: the same black hoodie with the hood down, light blue denim jorts, white socks, black sneakers and the black watch. Take only the clothes from Image 2. Light from the white ceiling panels of Image 1, soft and even, matte skin. Real smartphone photo, real skin and fabric texture. No backpack, nothing on the seats, no other people, no text, no logos.
```

Foto final (sentado, relajado):
```
Image 1 is the empty set: keep its camera, framing, door, red seats, pole, walls, ceiling, floor, black windows and light exactly as they are. Add one person into Image 1: <<<2da3a45b-e4a9-469d-83f6-d5bd564746dc>>>, with exactly the face of Images 3 and 4 and his own hair as in his photos. He sits on the first red seat on the left of the frame, leaning back against the seat, legs relaxed and slightly apart, hands resting on his thighs, head tilted a little back, eyes half closed, calm and comfortable. Outfit exactly as in Image 2: the same black hoodie with the hood down, light blue denim jorts, white socks, black sneakers and the black watch. Take only the clothes from Image 2. Light from the white ceiling panels of Image 1, soft and even, matte skin. Real smartphone photo, real skin and fabric texture. No backpack, nothing else on the seats, no other people, no text, no logos.
```

## Plano 5 · Se sienta · video (último plano)

Kling 4.0, 720p, 5 s, 9:16, foto de inicio + foto final. 12,5 cr.

```
9:16, 5 seconds, one continuous shot, no cuts. Photoreal, like a real phone video at night, real-time speed.

START AND END FRAMES — the start image is the exact first frame and the end image is the exact last frame: the same young man, face, hair, black hoodie, jorts and metro car.

THE SET — the same empty metro car running through the dark tunnel; tunnel lights pass across the black windows.

WHAT HE DOES — 0–1.5 s: he takes one step to the red seat and turns. 1.5–3 s: he sits down with a natural drop of his weight, the seat takes it. 3–5 s: he leans back against the seat, lets out a long breath, his shoulders drop and his head tilts back a little; he stays still, comfortable, rocking slightly with the train.

CAMERA — static at chest height with only the tiny sway of the train; no zoom.

LIGHT — cold white fluorescent light from the car ceiling; tunnel lights sliding across the windows.

LOCKS — his face, hair, hoodie (no print, no logo, hood down), jorts and sneakers stay the same from the start to the end frame.

NEGATIVE — no slow motion; no change to face, hair or clothes; no other people; no text or logos; no cuts.
```

---

## Presupuesto (2 tomas por video)

| # | Plano | Fotos | Video por toma | Total |
|---|---|---|---|---|
| 1 | La selfie | 0 | Kling 4.0, 5 s: 12,5 | 25 |
| 2 | Lo ve | 0 (foto 4 v1 aprobada) | Happy Wan, 3 s: 6 | 12 |
| 3 | El polerón | 0 (foto 3) | Happy Wan, 2 s: 4 | 8 |
| 4 | Acomodándoselo | 2 × 2 intentos = 4 (el recorte de inicio es gratis) | Kling 4.0, 4 s, inicio y final: 10 | 24 |
| 5 | Se sienta | 2 fotos × 2 intentos = 8 | Kling 4.0, 5 s: 12,5 | 33 |
| | **Total** | | | **102 cr** |

Orden de producción: 1 → 2 y 3 (en paralelo) → foto del 4 → video del 4 → fotos del 5 → video del 5 → upscale Topaz de los elegidos → edición con un solo sonido ambiente del túnel.
