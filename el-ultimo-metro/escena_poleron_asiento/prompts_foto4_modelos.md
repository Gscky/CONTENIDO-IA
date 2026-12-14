# Foto 4 de nuevo: prueba de 4 modelos (prompt exacto)

Skill: director-higgsfield-evolution, Fase 3 (persona en la placa). Flujo de CONTEXTO: placa vacía → tú en la placa → video.
Mismo prompt y mismas referencias en los 4 modelos, para que la comparación sea justa.

Referencias:
- Image 1 = placa A v1 (job 52e2e17a). Se toma todo el vagón.
- Image 2 = cuadro de la toma 1b (media 764aae62). Se toma solo la ropa.
- Tu cara y tu pelo: Element "Gabo v2" (tus 20 fotos reales).

Cambio contra la foto 4 v1: el pelo ya no se toma de la 1b (de ahí salió más oscuro). Ahora se toma de tus fotos, y la 1b queda solo para la ropa.

| Modelo | Costo |
|---|---|
| GPT Image 2.6 (2k, high) | 2 cr |
| Nano Banana Pro (2k) | 2 cr |
| Nano Banana 3 (2k) | 0,75 cr |
| Kling Image 4.0 (2k) | 2 cr |
| **Total** | **6,75 cr** |

No entran en la prueba:
- Seedream: ya te cambió la cara antes.
- Soul 2.0: ignora la placa e inventa otro vagón.
- FLUX: lo descartaste.

## Prompt (GPT Image 2.6, Nano Banana Pro y Nano Banana 3)
```
Image 1 is the empty set: keep its camera, framing, poles, red seats, door, windows, walls, ceiling, floor and light exactly as they are. Add one person into Image 1: <<<2da3a45b-e4a9-469d-83f6-d5bd564746dc>>>, with exactly his face and his own hair as in his photos. He stands in the aisle between the two steel poles, seen from mid-thigh up, leaning his right shoulder against the curved pole on the left of the frame (the viewer's left). He holds his phone with both hands at chest height and looks down at the screen with a calm, tired expression, eyes open. The phone is clearly visible in his hands; its screen faces him. Outfit exactly as the man in Image 2: the same loose black crew-neck t-shirt, the black digital watch on his right wrist, the light blue denim jorts; no backpack. Take only the clothes from Image 2, not his face or hair. Light from the white ceiling panels of Image 1, soft and even, matte skin. Real smartphone photo, real skin texture with pores, no beauty filter, no shine, no sweat. No other people, no text, no logos.
```

## Prompt Kling Image 4.0 (Kling nombra las referencias @image_1, @image_2 y @element_1)
```
@image_1 is the empty set: keep its camera, framing, poles, red seats, door, windows, walls, ceiling, floor and light exactly as they are. Add one person into @image_1: @element_1, with exactly his face and his own hair as in his photos. He stands in the aisle between the two steel poles, seen from mid-thigh up, leaning his right shoulder against the curved pole on the left of the frame (the viewer's left). He holds his phone with both hands at chest height and looks down at the screen with a calm, tired expression, eyes open. The phone is clearly visible in his hands; its screen faces him. Outfit exactly as the man in @image_2: the same loose black crew-neck t-shirt, the black digital watch on his right wrist, the light blue denim jorts; no backpack. Take only the clothes from @image_2, not his face or hair. Light from the white ceiling panels of @image_1, soft and even, matte skin. Real smartphone photo, real skin texture with pores, no beauty filter, no shine, no sweat. No other people, no text, no logos.
```

Qué puede fallar y cómo lo minimizo:
- Que ninguno te saque 100% igual: comparo cada una con zoom contra tus fotos reales y te las muestro ordenadas de mejor a peor, diciendo qué rasgo falla en cada una.
- Que Nano Banana o Kling cambien el vagón: superpongo cada foto sobre la placa A y te digo cuál lo respetó.
- Que Nano Banana se vea como render (está anotado en el skill): lo reviso contra una foto real, buscando textura de piel y algo de ruido.
- Que el pelo salga más claro que en la 1b: ahora calza con la selfie, que va justo antes en el reel.
