# Fotos 3 y 4 (prompts exactos)

Skill: director-higgsfield-evolution, Fase 3. Flujo de CONTEXTO: placa vacía → tú en la placa → video.
Modelo: GPT Image 2.6, 2k, high, 9:16. 2 cr cada una (cotizado).

## Foto 3: placa B + el polerón tirado en el asiento
Image 1 = placa B v1 (job ac2e7d4a). Se toma todo: cámara, encuadre, asientos, puerta, luz.
Image 2 = polerón catálogo v2 (job 77e1a822). Se toma solo el polerón; no el fondo gris ni la composición.

```
Image 1 is the empty set: keep its camera, framing, door, red seats, pole, walls, ceiling, floor, black windows and light exactly as they are. Change only one thing: the hoodie from Image 2 lies tossed on the first red seat on the left of the bench (the viewer's left, the camera's left, the seat next to the door). It was dropped there casually: the body folded over itself, the hood half open facing up, one sleeve hanging over the front edge of the seat. Take the hoodie exactly from Image 2: same color, fabric, fit and details. Nothing else in the car changes. Real smartphone photo, real fabric texture with soft creases, natural shadow under the hoodie from the ceiling lights. No people, no text, no logos, no labels.
```

Qué puede fallar y cómo lo minimizo:
- Que cambie el vagón: una sola cosa cambia, todo lo demás "exactly as they are".
- Que el polerón no sea el del catálogo: la única referencia del polerón es la imagen, sin describir el diseño con palabras.
- Que quede doblado como de tienda: pido que se vea tirado, con una manga colgando.

## Foto 4: tú en la placa A mirando el celu
Image 1 = placa A v1 (job 52e2e17a). Se toma todo: cámara, encuadre, barras, asientos, luz.
Image 2 = cuadro de la toma 1b (tu ropa, media 764aae62). Se toma: polera, reloj, jorts, pelo. No se toma: la mochila ni la pose.
Tu cara: Element "Gabo v2" (20 fotos tuyas reales).

```
Image 1 is the empty set: keep its camera, framing, poles, red seats, door, windows, walls, ceiling, floor and light exactly as they are. Add one person into Image 1: <<<2da3a45b-e4a9-469d-83f6-d5bd564746dc>>>, with exactly his face. He stands in the aisle between the two steel poles, seen from mid-thigh up, leaning his right shoulder against the curved pole on the left of the frame (the viewer's left). He holds his phone with both hands at chest height and looks down at the screen with a calm, normal expression, eyes open. The phone is clearly visible in his hands; its screen faces him. Outfit exactly as the man in Image 2: the same loose black crew-neck t-shirt, the black digital watch on his right wrist, the light blue denim jorts; no backpack. Short dark brown hair exactly as the man in Image 2. Light from the white ceiling panels of Image 1, soft and even, matte skin. Real smartphone photo, real skin texture with pores, no beauty filter, no shine, no sweat. No other people, no text, no logos.
```

Qué puede fallar y cómo lo minimizo:
- Que la cara no sea 100% tú (el riesgo principal): Element con tus fotos reales y plano medio, donde la cara se ve más grande que en las tomas de cuerpo entero. Antes de mostrártela comparo proporciones y después con zoom contra tus fotos.
- Que la pantalla del celu salga encendida de colores (pasó en la 1b): la pantalla mira hacia ti.
- Que te ponga delante o detrás de la barra equivocada: digo cuál barra y con qué hombro te apoyas, en los dos sentidos (izquierda del cuadro = tu hombro derecho).
- Pelo más claro (pasó en la selfie): pido el pelo de la toma 1b.
- La mochila: no se ve en este encuadre (queda detrás de ti en el asiento), así que no la pido para que no la invente encima.
