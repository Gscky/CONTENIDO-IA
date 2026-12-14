# Prueba de modelos con "Gabo v3": 10 imágenes

Las mismas 2 tomas en 5 modelos, para que la comparación sea justa.
- Toma A: perfil exacto en el andén (el ángulo donde más fallamos).
- Toma B: la selfie del metro (la toma que necesitamos).

Referencias, iguales para todos los modelos menos Soul:
- Image 1 = cara de frente de la hoja v12 (media 977a48ba)
- Image 2 = cara de perfil de la hoja v12 (media a6dbd0ea)
- Element "Gabo v3" al final (5a804a1e, las 20 fotos nuevas)
Soul 2.0 usa solo su entrenamiento "Gabo v3" (097577ee), sin imágenes.
No se describe la cara en ningún prompt.

| Modelo | Costo por imagen | 2 tomas |
|---|---|---|
| Soul 2.0 + Gabo v3 | 0,12 | 0,24 |
| GPT Image 2.6 (2k, high) | 2 | 4 |
| Nano Banana Pro (2k) | 2 | 4 |
| Nano Banana 3 (2k) | 0,75 | 1,5 |
| Kling Image 4.0 (2k) | 2 | 4 |
| **Total** | | **13,74 cr** |

## Toma A, perfil (GPT Image 2.6, Nano Banana Pro, Nano Banana 3)
```
REFERENCES — Image 1 (front) and Image 2 (side) show the face of the person: take only his face, head shape, ears and hair from them, not their framing, light or background. The person is <<<5a804a1e-2b16-4974-8d3a-8e1b0a093b0b>>>.
CAMERA — eye level, medium close-up, vertical frame, exact side profile: he faces the LEFT side of the picture (his right).
BODY/POSE — standing on an underground metro platform, looking along the tracks toward the left edge of the frame.
LIGHT — cool fluorescent ceiling light from above, soft shadows.
LOOK — realistic phone photo, natural skin texture with pores, plain black oversized t-shirt with no print.
NEGATIVE — no looking at the camera; no change to face or hair from the references; no text, letters or logos anywhere; no beauty retouch.
```

## Toma B, selfie (GPT Image 2.6, Nano Banana Pro, Nano Banana 3)
```
REFERENCES — Image 1 (front) and Image 2 (side) show the face of the person: take only his face, head shape, ears and hair from them, not their framing, light or background. The person is <<<5a804a1e-2b16-4974-8d3a-8e1b0a093b0b>>>.
CAMERA — front-camera selfie angle from slightly below his face, close-up, vertical frame.
BODY/POSE — inside a metro car; his right hand (LEFT side of the picture) rests on a vertical metal pole; the phone in his left hand is the camera and is not visible; his eyes are on the phone screen just below the lens, not on the lens; one white wireless earbud in his ear.
LIGHT — cool fluorescent ceiling light from above.
LOOK — realistic phone photo, natural skin texture with pores, plain black oversized t-shirt with no print.
NEGATIVE — no looking at the camera; no change to face or hair from the references; no text, letters or logos anywhere; no beauty retouch.
```

## Kling Image 4.0
Lo mismo, pero Kling nombra las referencias como @image_1, @image_2 y @element_1:
```
REFERENCES — @image_1 (front) and @image_2 (side) show the face of the person: take only his face, head shape, ears and hair from them, not their framing, light or background. The person is @element_1.
```

## Soul 2.0 (sin bloque REFERENCES)
Toma A:
```
CAMERA — eye level, medium close-up, vertical frame, exact side profile: he faces the LEFT side of the picture (his right).
BODY/POSE — standing on an underground metro platform, looking along the tracks toward the left edge of the frame.
LIGHT — cool fluorescent ceiling light from above, soft shadows.
LOOK — realistic phone photo, natural skin texture with pores, plain black oversized t-shirt with no print.
NEGATIVE — no looking at the camera; no text, letters or logos anywhere; no beauty retouch.
```
Toma B:
```
CAMERA — front-camera selfie angle from slightly below his face, close-up, vertical frame.
BODY/POSE — inside a metro car; his right hand (LEFT side of the picture) rests on a vertical metal pole; the phone in his left hand is the camera and is not visible; his eyes are on the phone screen just below the lens, not on the lens; one white wireless earbud in his ear.
LIGHT — cool fluorescent ceiling light from above.
LOOK — realistic phone photo, natural skin texture with pores, plain black oversized t-shirt with no print.
NEGATIVE — no looking at the camera; no text, letters or logos anywhere; no beauty retouch.
```
