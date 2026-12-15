---
name: "director-video-realista"
description: "Planifica y escribe prompts de video IA realista en Higgsfield (Seedance, Cinema Studio) con cara constante, cámara dirigida y pocos créditos. Úsalo para cualquier video, comercial o corto."
---

# Director de video realista (Higgsfield)

Método general para cualquier video con personas: comercial, corto, reel, videoclip. Junta tres fuentes:
- El flujo del artículo de Higgsfield "Make a Realistic AI Commercial Without Wasting Credits" (storyboard, assets, prompt por tomas).
- Las herramientas de cámara de Higgsfield (Editing Room Camera Move, ángulos, Cinema Studio 4.0).
- Nuestros skills: `joshhoole-image-director` (imágenes y ediciones) y `tig-blocking-map` (dibujo de posición).

Responde en el idioma del usuario. El texto de los prompts va en inglés.

## Reglas fijas

1. Mostrar siempre el prompt escrito y el costo exacto (estimate_*_cost) antes de gastar créditos. Nada se genera sin un OK.
2. Medidas reales en metros o centímetros, nunca "más grande" o "más chico".
3. Pocas instrucciones a la vez, escritas como historia clara. Nada que el modelo tenga que adivinar.
4. Aspect ratio y resolución van como parámetros, nunca en el texto.
5. Preguntar al inicio las reglas de estilo del usuario (motion blur sí/no, transiciones sí/no, se ve la cara sí/no) y anotarlas.

## Fase 1 · Storyboard antes de gastar en video

- Dividir la historia en escenas que quepan en una generación (hasta 15 s en Cinema Studio 4.0, hasta 30 s en Seedance 2.5).
- Cada toma tiene: POSICIÓN INICIAL, ACCIÓN, ESTADO FINAL. El estado final es el inicio de la toma siguiente.
- Hacer el storyboard en imágenes baratas en blanco y negro (lápiz y tinta, paneles numerados, una hoja por escena). Corregir ángulos y acción aquí.
- Elegir el movimiento de cámara de cada toma con la tabla de la Fase 4.

## Fase 2 · Assets (referencias maestras)

### Personaje: una sola fuente de cara
Esta es la regla que más importa para que la cara no cambie.

- **Una hoja de 3 paneles por look**: retrato de cara grande, cuerpo entero de frente y de espalda. Fondo gris neutro, luz suave pareja.
- **En los cuerpos enteros la cabeza va tapada** (círculo gris) o cortada en el cuello. La única cara de la hoja es el retrato.
- **La ropa de la escena va puesta en la hoja.** Nunca pasar la cara en una imagen y la ropa en otra imagen donde aparece otra persona.
- **Cambio de ropa, pelo o accesorio = editar la hoja existente** (Nano Banana, plantilla CHANGE / PRESERVE EXACTLY), nunca generar una hoja nueva. Después comparar cara y proporciones contra la original.
- **Ninguna otra referencia del prompt trae cara**: lugares vacíos, objetos sin manos. Si un cuadro de referencia tiene una cara, recortarla o taparla.
- Si el usuario tiene un Element o un Soul ID entrenado, se usa para crear el retrato de la hoja. En el video manda la hoja; no se suman el Element y recortes extra como fuentes paralelas.
- **Probar el retrato con la luz del lugar** antes de seguir. Una cara correcta en estudio puede cambiar bajo luz dura o sombra (capuchas, gorros, luz cenital).
- Guardar la hoja como Element con nombre claro.

Prompt de edición de hoja (cambio de ropa):
```
Edit the character sheet in @Image 1. Keep the same person and the same three-panel layout. Preserve his facial identity, hair, eye color, expression, skin texture, body proportions and poses. Keep the close-up portrait, the front body view and the back body view in the same places. Preserve the gray head mask in the body views, the gray background, framing and soft lighting.
Change only the clothing to [prenda exacta, o "exactly the garment of @Image 2"]. Apply the same outfit to every visible view, including the collar in the portrait.
Do not retouch the skin, change the expression or redesign the face. No text or logos.
```

### Lugar: placa vacía
- Foto de locación sin personas, en **vista de tres cuartos** (no de frente): le da profundidad al modelo cuando la cámara cambia.
- Describir la luz con sus fuentes reales (ventana, tubos del techo, faroles) con el mismo cuidado que los muebles.
- Geografía fija para toda la pieza (qué está a la izquierda, a la derecha, al fondo), detalles de uso y desgaste, nada escenificado.
- Para un ángulo nuevo del mismo lugar: GPT Image 2 o Nano Banana con la nueva disposición escrita, o /3d-jutsu.

### Objetos
- Una referencia por cada estado que pide la acción (abierto y cerrado, sucio y limpio). Misma forma, textura y proporción entre estados.
- Si un detalle falla en video (letras deformes, un logo), corregir solo ese cuadro con Nano Banana y adjuntarlo como referencia en la siguiente generación.

## Fase 3 · Posiciones y trayectorias (opcional)

- Varias personas o poses difíciles: dibujo de posición con `tig-blocking-map` (adjunto al final, solo geometría).
- Movimiento de cámara preciso o combinado: armar la trayectoria en Blender y usarla como video de referencia (Seedance omni_reference con video_references, Kling Motion Control o Genjutsu).

## Fase 4 · Cámara

Dirigir la cámara aparte del actor. Describirla en física: altura en metros, distancia, focal fija, qué se mueve y cuánto.

Tres caminos en Higgsfield:
- **A. Editing Room Camera Move** (`videoshop_camera_move`): vuelve a filmar un clip existente con un preset de movimiento (`move_id`) o un ángulo nuevo (`angles`). Mantiene persona y lugar. Ideal para sacar más tomas de un clip aprobado. Ver presets con `editing_room_list_presets`.
- **B. Prompt** en Seedance 2.5 / Cinema Studio 4.0 / Kling / HappyWan.
- **C. Video guía** (Blender o un clip real).

| Movimiento | Cómo |
|---|---|
| Tilt up/down, pan | B: "the camera stays in place and tilts up from X to Y" |
| Dolly in / out | A: `dollyin`, `pushin`, `dollyout` · B: dolly físico (abajo) |
| Truck / sideways / tracking / follow | B o C, con distancia: "slides 50 cm left, parallel to the door" |
| Handheld | A: `handheld` · B: "quiet handheld breath" |
| Boom / crane | A: `craneup`, `cranedown` |
| Arc / órbita | A: `orbitleft`, `orbitright`, `orbit360p`, `orbitwalk` |
| Drone | A: `fpv` (solo exteriores) |
| Estática | B: bloqueo de trípode (abajo) |
| Whip pan, roll | B o edición · A: `barrelroll`, `dutchpush` (generan barrido borroso) |
| Low, high, bird's-eye, worm's-eye, dutch | A, modo angles: `low`, `low_q3l/r`, `high`, `high_q3l/r`, `top`; worm's-eye por texto |
| Zoom in / out | A: `slowzoom`, `crashin` · zoom out por B |
| Floating / steadicam | B: "floats smoothly like a steadicam, drifting 10 cm" |
| Combinado | C (Blender) o B con máximo 2 movimientos |
| Extras | `vertigo` (dolly zoom), `overhead`, `roboarm` |

Frases que funcionan (del artículo):
- Dolly físico: "Make a gentle, unhurried PHYSICAL DOLLY-IN throughout the whole shot, from a near MEDIUM to a slightly tighter CLOSE. The camera carriage actually moves toward him at an even pace; changing distance produces natural perspective change and subtle background parallax. Use a fixed-focal-length lens, keep its focal length constant and follow focus. No lens zoom, digital scaling or animated crop. He stays in place."
- Trípode: "LOCK THE CAMERA ON A TRIPOD for the entire view. Its position, height, focal length, focus, framing and subject scale remain unchanged. No dolly, push-in, pullback, rise, pan, tilt, optical zoom, digital zoom or automatic reframing."
- Horizonte nivelado salvo la toma marcada como inclinada.

Cinema Studio 4.0 permite fijar cámara, lente, apertura, época, género, ritmo, esquema de luz y paleta como parámetros. Usarlos en vez de escribir "ARRI", "35mm" o "cinematic" en el texto.

## Fase 5 · Prompt de video (plantilla)

Usar el modo de referencias (Seedance 2.5 `omni_reference` o Cinema Studio 4.0) con las referencias maestras en `image_references`. Usar `start_image` solo cuando la toma deba abrir exactamente en un cuadro aprobado (continuar un clip). Evitar cadenas largas de foto → foto → video: cada paso suma deriva.

Preferir una generación con varias tomas y cortes secos a muchos clips sueltos: dentro de una generación el modelo mantiene la cara solo. Los clips se cortan después.

```
ACTIVE REFERENCES
@Image 1 = [Name] — facial identity, hairstyle and skin from the PORTRAIT panel; build and the exact outfit from the FRONT and BACK body panels. Use the portrait for his face at every distance; the masked body heads are a reference mask. Preserve the same person and outfit in every shot. Reference poses, background and lighting are not inherited.
@Image 2 = [Location] — room geometry, materials, colors, fixtures and light sources. Camera positions follow the timeline.
@Image 3 = [Prop] — exact shape, proportions, finish and printing. [States and when each applies.]

REFERENCE PRIORITY
Each input defines only its assigned appearance or geometry. The timeline defines camera positions and actions. [Which input wins in which shot.]

STYLE, CAMERA AND CONTINUITY
Photoreal [genre], understated documentary realism, natural skin and material detail, realistic exposure, neutral color. [N] views with hard cuts at the stated boundaries; end at [X] s. [Default camera feel, which shots are fixed.] Level horizons. [Continuity facts: which hand holds what, where objects rest.]

ACTING TASK — [NAME]
SCENE DIRECTION: [qué pasa, sin palabras]
MOTIVE: [por qué]
GOAL: [qué quiere lograr]
OBSTACLE: [qué se lo impide]
TACTIC: [cómo lo intenta; mirada, respiración, parpadeo naturales]

ACTION TIMING
0–2.0 s — SHOT 1 — [NAME OF VIEW]
[Posición física de cámara: altura, distancia, lente, movimiento.] [Acción en orden físico, en estados.]
END STATE: [cómo termina; lo que pasa entre tomas se omite en el corte]
[... una entrada por toma ...]

AUDIO
[Ambiente y sonidos físicos; música y voz sí/no.]

HOLD FOR THE FULL TIMELINE
Same person, outfit and props in their assigned states; [reglas que nunca cambian].
```

Dentro de la plantilla:
- Acciones de manos en orden físico (abrir → poner → cerrar → apretar).
- Si una acción cruza un corte, sigue con la misma velocidad y dirección: solo cambia el punto de vista.
- Bloqueos en positivo ("preserve the same person"). Los negativos van al final, cortos y concretos.

## Fase 6 · Realismo

Usar:
- "understated documentary realism", "lived-in, believable wear", "realistic exposure, neutral color, no stylized grade baked in", "subtle 35mm film grain".
- Blancos y brillos: "perfect white in tone, not in exposure"; sin glow, bloom ni altas luces quemadas.
- Luz motivada por fuentes visibles del lugar.
- Actuación con motivo y objetivo (ACTING TASK), no adjetivos sueltos.

Evitar como base del look: "ultra-real cinematic film still", nombres de cámara en el texto, "masterpiece", "8k". Llevan a un look pulido de comercial IA.

## Fase 7 · Créditos, revisión y edición

- Probar en borrador: Seedance 2.5 a 480p (12-15 cr por 4-5 s) y finalizar a 1080p (80 cr) solo la toma que sirve.
- Antes de generar otra vez, revisar la toma completa con sonido, cuadro a cuadro: guardar el mejor tramo aunque el resto no sirva.
- Para más ángulos de un clip bueno, re-filmar con Camera Move en vez de regenerar.
- Cambiar una sola cosa entre una toma y la siguiente, para saber qué funcionó.

## QA antes de mostrar

1. Cara: comparar con zoom contra el retrato de la hoja (ojos, nariz, boca, lunares, cejas, pelo).
2. Ropa y objetos: contra su referencia; estados correctos en cada toma.
3. Escala: alturas reales contra el lugar.
4. Cámara: hizo el movimiento pedido (dolly real y no zoom; trípode quieto).
5. Continuidad entre cortes: manos, objetos, dirección del movimiento, luz.
6. Texto y logos: sin letras inventadas.

Si falla la cara, revisar en este orden: (1) cuántas caras distintas había en las referencias, (2) si la ropa venía de una imagen con otra persona, (3) si el video salió de una cadena de copias, (4) la luz sobre la cara, (5) si se cambió de modelo entre tomas.

## Autos y productos reales (lecciones del proyecto GR Yaris, dic 2026)

Para un objeto real y específico (el auto del cliente, un producto) la regla de la "única fuente de cara" se vuelve: **el realismo viene de píxeles reales del objeto**. Ejemplo completo con IDs y prompts: `gr-yaris-interlomas/`.

### Qué funciona
1. **Editar fotos o cuadros reales** del objeto cambiando solo fondo y luz (Nano Banana, plantilla CHANGE / PRESERVE EXACTLY). Para planos de detalle, un **recorte real 16:9** de una foto o de un cuadro 4K suele ser la mejor imagen inicial.
2. Para un ángulo nuevo: **Nano Banana 3 con tres referencias en este orden**: (1) la escena ya aprobada (luz y lugar), (2) una foto real del objeto **del mismo lado** que verá la cámara, (3) el block map geométrico **al final**, descrito como "position reference only". Prompt en prosa, con la cámara en metros ("0.9 m from the tip, 40 cm above the floor, at 45 degrees behind and to the right").
3. **Block map renderizado por código** (canvas/Blender) con las medidas reales del objeto y del lugar. Un mapa dibujado por IA no mueve la cámara: copia el encuadre de la referencia y gira el objeto.
4. Planos de detalle a **menos de 1 m** del detalle (0,9 m fue el estándar aprobado): ahí se nota la textura real.
5. Video Happy Wan desde la imagen aprobada con la plantilla de bloques (START FRAME en lugar de ACTIVE REFERENCES, porque Happy Wan no combina start image con referencias; sin ACTING TASK si no hay actor).

### Qué falla
- Pedir el objeto "desde cero" en un ángulo nuevo: el modelo lo cambia por la versión más famosa (el GR Yaris MK2 se volvía MK1: logo en el portalón, insignias duplicadas, tomas de aire inventadas) y queda con look de plástico o caricatura.
- Describir mal una pieza en el prompt ("vent behind the wheel") la crea aunque no exista. Verificar cada pieza contra las fotos antes de nombrarla.
- Recortes de estudio sueltos: se ven baratos y no forman una escena. Una marca espera un solo lugar con luz coherente.
- Fotos de prensa de otra unidad (otro color, otras llantas, colas cromadas) como referencia del objeto: contaminan. Solo sirven para lugar o accesorios.
- Pasar texturas por Seedream o pasar el color de una foto a otra con código: no arregla el look de render; hay que volver a píxeles reales.

### Movimiento físico de un auto detenido (validado: video aprobado `1b8697c9`, prompt completo en `gr-yaris-interlomas/prompts/toma2_escape.md`)
- Motor encendido: humo en pulsos con el ralentí, ondas de calor detrás de la cola, vibración fina.
- Acelerada en neutro: "the whole car body rocks on its suspension with the engine torque: the rear corner dips about 2 cm and rises back, the exhaust tip shakes; the tyres stay planted and the car does not move forward". Separar la cámara del auto: "the camera rig is separate from the car and stays steady; only the car reacts".
- Luces: si no deben encenderse, decirlo en positivo ("all lights stay off: the reflector keeps its unlit color").

### Higgsfield: operación
- Los jobs fallidos se reembolsan solos. No relanzar mientras uno sigue "in progress": cobra otra vez.
- Lo subido por MCP (media_upload) no aparece en "Uploads" de la web: crear un Element con esa media, dar el link directo del CDN o generar desde el MCP (los resultados sí aparecen en el historial).
- Si el sandbox no llega al host de subida, subir desde el navegador integrado: canvas → toBlob → PUT con `Content-Type` e `If-None-Match: *` → media_confirm.