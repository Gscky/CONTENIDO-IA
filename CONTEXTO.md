# CONTEXTO — Estudio de contenido IA (Gabo + Luca) · estado al 11-dic-2026, 23:05 (Chile)

Este archivo es para que otra cuenta de Claude siga exactamente donde quedamos. Léelo entero antes de hacer nada.

## Quién y qué
- Gabo (Chile) arma con su socio Luca un estudio de contenido con IA. Herramienta principal: **Higgsfield** (conectado por MCP). Hablar siempre en español de Chile, simple y directo.
- Pieza actual (portafolio, marca streetwear ficticia, sin logo): **"El último metro"**. Reel vertical 9:16, ~28 s.
- Historia: de noche, Gabo camina por un andén iluminado del Metro de Santiago con mochila y celular → entra al vagón vacío, se agarra de la barra → se cierran las puertas y el tren parte → (corte) ya en el túnel negro, luces en su cara → se saca la mochila → gira la cabeza y ve las piezas de un polerón negro flotando → se cosen solas (planos de detalle) → el polerón vuela hacia él y tapa la cámara → aparece con el polerón puesto, el peso lo empuja atrás → se lo acomoda, se mira las mangas, cara de "mm, bien" → se sienta lento y se relaja (plano final solo de frente, nunca mira a cámara). Cierre: negro + "El peso habla por sí solo." Sin logo.

## Reglas de trabajo (OBLIGATORIAS)
1. **Nada se genera sin dar el costo exacto (estimate_*_cost) y recibir un OK explícito.** Cada reintento pide su OK. Después de cada generación, informar lo gastado y el saldo.
2. **Siempre mostrar el prompt completo + "qué puede fallar y cómo lo minimizo" antes de generar.** Especificar CÓMO cambia lo físico (no solo el resultado): el modelo inventa todo lo que no está descrito o en la foto.
3. **La foto de inicio manda sobre el texto.** El estado del mundo (puertas, ventanas, estación/túnel, ropa, objetos) tiene que estar correcto en la foto.
4. **Flujo para cada toma (definido por Gabo):** (1) maqueta en 3D Jutsu (Blender de Higgsfield) SIN persona → (2) placa real vacía (3D Jutsu Angles) → (3) poner a Gabo en la placa con su **Element "Gabo v2"** usando **GPT Image 2.6** → (4) video. Cada paso con OK de Gabo. **Nunca animar sin que apruebe las fotos.**
5. Nada de máscaras que toquen su silueta (dejan halo). Nada de pegar pedazos de fotos.
6. Comparar SIEMPRE su cara con zoom contra las fotos aprobadas antes de mostrar (Seedream le cambió la cara redibujando la foto entera; no usar Seedream para editar fotos donde aparece él).
7. Máximo 2 intentos por la misma causa; después cambiar de método.
8. Clips de máximo 2 s en el montaje; cambiar la cámara en cada corte; cámara tranquila en tomas con él; **nunca mira a la cámara**.
9. Modelo de video: **solo Happy Wan** (Kling se ve plástico para Gabo). 720p y upscale al final (más barato que 1080p directo). Audio activado (cuesta lo mismo).
10. Palabras prohibidas en prompts: cinematic, film still, anamorphic, film grain, 35mm, epic, slow motion, marcas ajenas. Sin logos de otras marcas.
11. No comprar créditos. No borrar archivos sin confirmar uno por uno. Nunca mencionar ni enviar el doc interno de errores.

## Higgsfield (cuenta actual)
- user CDN: `user_3MJAAH8htOjy7XpdkQkaG4ZDfOZ` · plan Plus · saldo ≈ **798,9 créditos** (11-dic 23:20).
- **Las URLs de resultados son públicas** y siguen vivas aunque se cambie de cuenta de Claude: `https://d8j0ntlcm91z4.cloudfront.net/user_3MJAAH8htOjy7XpdkQkaG4ZDfOZ/hf_<fecha>_<hora>_<jobid>.png|mp4`. Las subidas: `https://d2ol7oe51mr4n9.cloudfront.net/user_3MJAAH8htOjy7XpdkQkaG4ZDfOZ/<media_id>.<ext>`.
- Si la otra cuenta de Claude conecta **la misma cuenta de Higgsfield**, todos los IDs de abajo siguen sirviendo tal cual.

### Identidad de Gabo
- **Element "Gabo v2"**: `2da3a45b-e4a9-469d-83f6-d5bd564746dc` (20 fotos reales neutras). Se usa en el prompt como `<<<2da3a45b-e4a9-469d-83f6-d5bd564746dc>>>` con GPT Image 2.6. **Funcionó muy bien.**
- Soul ID "Gabo v2": `e2b13a56-ca0e-4da4-b7a0-f9eef231a014` (Soul 2.0). Sirve para fotos desde cero; **NO sirve para meterlo dentro de una placa** (la ignora).
- Hoja de personaje v12 (frente GPT + perfil v6): media `a1326156-343c-4464-bce0-f59fe11667e3` (archivo en imagenes_clave/).
- **Hoja con polerón v22 (aprobada 14-dic):** `el-ultimo-metro/imagenes_clave/Hoja_personaje_Gabo_v22_poleron.png`, media `1bf873bc-a261-4b83-b6e5-3800a566d048`. Ver el-ultimo-metro/produccion/hoja_poleron/LEEME.md.
- Ropa: polera negra suelta cuello redondo, reloj digital negro en muñeca derecha, mochila negra en los dos hombros, jorts de mezclilla celeste bajo la rodilla, calcetines blancos, zapatillas negras chunky.
- Elementos de continuidad: mochila `e4f57871-0e11-4955-b8d0-88e265bbf6c6`, zapatillas+calcetines `4881fa81-b721-4ef4-8e2f-80ca83ca7a7d`. Foto de referencia vagón real: `e25c3dd1-e834-4cc7-b61a-bbd5f746ec46`.

### 3D Jutsu (maqueta del vagón)
- Proyecto `e8a66025-cbb1-4cfd-9450-54ddc2e61164`, revisión 32. Cámara de la 2c: `CAM_T2a_puertas`.
- Al renderizar: poner `m.camera=None` en todos los timeline_markers; ocultar colección SB_storyboard y objetos SB_*; `image_settings.media_type='IMAGE'` antes de PNG; los cubos comparten malla (`o.data=o.data.copy()` antes de cambiar material).
- Render de la maqueta "puerta casi cerrada" (12 cm, 3 asientos, ventanas): operación `plate-2c-casi-cerrada-03`, artifact `43ec6b5b5958cefd84d0f2006d284186`.

## Orden del video y estado
| # | Toma | Qué pasa | Estado |
|---|---|---|---|
| 1 | 1a | Camina por el andén y entra (giro suave) | ✅ job `0a460f2a-9005-4428-954e-d733d3faee48` |
| 2 | 1b | Se agarra de la barra, tren detenido, puertas abiertas | ✅ job `db2136d3-...` (clips_aprobados/1b_se_agarra.mp4) |
| 3 | 2c | Se cierran los últimos cm de la puerta y el tren parte; la estación se corre ~4 m; NO llega al túnel | ⏳ en preparación (ver abajo) |
| 4 | 2d | Primer plano de su cara YA en el túnel negro, luces cada ~0,7 s de derecha a izquierda (el corte se salta la salida de la estación) | Pendiente. Idea de Gabo: estilo selfie desde abajo, 1 s, se ven los detalles de la cara |
| 5 | 2a | Se saca la mochila, ya en el túnel | ✅ job `5bdbb4f4-a5b3-4540-a6b5-950547a4201b` (edición Happy Wan del clip Kling `71345f64`). Ojo: su puerta es la versión antigua (hojas disparejas); evaluar rehacer con el flujo nuevo |
| 6 | 3 | Mira al lado y ve las piezas del polerón flotando | Pendiente |
| 7+ | 4–9 | Se cosen, vuela, puesto, mangas, se sienta | Pendiente (animatic v7 en clips_aprobados) |
- La toma de "la mochila cae al asiento" se ELIMINÓ (decisión de Gabo). En tomas siguientes la mochila ya está en el asiento detrás de él.
- Luces del túnel siempre de DERECHA a IZQUIERDA del cuadro.

### Toma 2c — dónde quedamos
- Placas vacías aprobadas: inicio (puerta casi cerrada) job `9f239a1b-7e9e-4e8a-90c1-afee3c4d657d`; fin (puerta cerrada, estación corrida) job `870b181e-5ff9-488a-b439-e82b2dc5956d`.
- Gabo en la placa de inicio (Element + GPT Image 2.6): v1 `c31f097a-765f-49bd-a70e-5761c475b67f` (cuerpo entero, agarrado). Poses extra: 1 apoyado `de19006f-9fd2-439f-9d8c-571bc73000d8`, 2 mano en la cabeza mirando arriba `e96751b3-9595-4afa-8580-b1de9ddbeb31`, 3 cerca mirando el celular `c96288f7-0e9d-4cf5-ba9a-168ed8a1fd65`. Gabo dijo que en esas salía "con cara de muerto" (prompt de cansancio exagerado + luz cenital brillante). Nuevas (11-dic 23:20, mucho mejor): **natural con celular** `7407c6a4-0139-4dea-b2f9-84f4a0214857` (cuerpo entero, mira el celu, cara normal) y **selfie desde abajo en el metro** `6672021f-9c3d-4135-bbb4-7027a4e1e876` (muy real; candidata para la 2d). Para la cara se pasaron sus selfies reales desde abajo como referencia: `1396a367-e3e6-42d9-bf30-9fa71bdaf9be`, `8f968e98-6df9-477a-98db-5116fdb1e5a4`, `1267ef09-14f7-4b67-bf2e-a84e78268a08`. Pedir cara normal con ojos abiertos y piel mate ("no shine, no sweat"). Ojo: en estas el pelo salió castaño más claro que en 1a/1b. **Gabo tiene que elegir cuál usar.**
- Siguiente: hacer la foto de fin (solo cambia la rendija de la puerta, lejos de su cuerpo) y el video con Happy Wan inicio/fin (6 cr), o video solo desde la foto de inicio. Mostrar prompt y costo antes.
- Prompt base para poner a Gabo en una placa (GPT Image 2.6, 2k, high, 9:16; medias: placa + cuadro `764aae62-16e1-4ca9-8781-8fb32cb1e67f` para la ropa + mochila + zapatillas):
  "Image 1 is the empty set: keep its camera, framing, door, bench with three seats, poles, walls, ceiling, floor and light exactly as they are. Add one person into Image 1: <<<2da3a45b-e4a9-469d-83f6-d5bd564746dc>>>, with exactly his face… [pose] … Outfit exactly as the man in Image 2 … the black backpack from Image 3 … the shoes and white socks from Image 4 … Real smartphone photo, real skin texture with pores, no beauty filter. No other people, no text, no logos."

## Precios medidos (dic 2026)
- Happy Wan 720p: 6 cr / 3 s, 8 cr / 4 s (edición de video 8). 480p 4 cr/4 s, 1080p 16 cr/4 s.
- GPT Image 2.6 2k high: 2 cr. Seedream 5.5: 1,5. FLUX 3.1 (máscara): 2. 3D Jutsu Angles: 2,5. Soul 2.0: 0,12.
- Upscale Bytedance a 1080p: ~1 cr estándar / 10 pro por clip corto.

## Otros pendientes
- Prospección de marcas con Apolo (en pausa hasta tener esta pieza).
- Docs del proyecto "Contenido IA" están en docs/ (el doc interno de errores no se incluye a propósito).
- Skills propias en skills/ (subirlas en la cuenta nueva: Ajustes → Capacidades → Skills).

## SIGUIENTE PASO (11-dic 23:25) — Toma 2d con la selfie aprobada
- Gabo aprobó la **selfie desde abajo** (`6672021f-9c3d-4135-bbb4-7027a4e1e876`) como foto de inicio de la 2d. Va DESPUÉS de que parte el tren y ANTES de sacarse la mochila.
- Por qué se deformaba su cara en las tomas de cuerpo entero: la cara ocupa pocos píxeles y el modelo la reinventa en cada cuadro. En primer plano (como la selfie) la cara se mantiene. Preferir planos cercanos para mostrarlo a él.
- Video propuesto (falta OK de Gabo): **Happy Wan, solo foto de inicio, 3 s, 720p, audio, 6 créditos** (en el montaje se usan 2 s). Cotizar con estimate_video_cost antes.
```
9:16 vertical, 3 seconds, one continuous shot, no cuts. Photoreal, real-time speed.
START FRAME: Image 1 (low selfie-angle close-up of him in the metro car).
He holds the phone low at chest height and looks at the screen; the phone stays still in his hand, the camera angle never changes.
0-0.8 s: he looks at the phone, calm.
0.8-1.8 s: his eyes move up and he glances to the side, a little absent, looking ahead past the phone for a moment, head almost still.
1.8-3.0 s: his eyes return to the phone screen.
The train is moving: the whole picture sways very slightly and steadily; through the windows behind him the dark tunnel, with soft streaks of light sliding past from the RIGHT to the LEFT side of the picture about every 0.7 s, and their glow passes briefly over the ceiling and his face.
SOUND: steady train rumble and wheel clatter in a tunnel. No music, no voices.
NEGATIVE: no change to his face, hair, skin or expression beyond the eye movement, no face distortion, he never looks into the lens, no talking, no slow motion, no text, no logos, no cuts.
```
- Riesgos: que mire al lente (prompt lo prohíbe; si pasa, cortar ese tramo); que la cara se deforme al mover los ojos (movimiento mínimo, cabeza casi quieta); pelo castaño más claro que en 1a/1b (emparejar en color o con edición si hace falta).
- Después: 2c (foto natural con celular `7407c6a4` u otra, con placas 9f239a1b/870b181e), rehacer la 2a con el flujo nuevo si la puerta antigua molesta, y seguir con la toma 3 (piezas del polerón).


## LEER TAMBIÉN (12-13 dic)
- **docs/metodo-curso-y-gael.md**: el método nuevo que reemplaza lo anterior (hoja de 4 planos en fondo gris, location sheet, ARRI Alexa 35, upscale + add detail antes de animar, formulario de 9 preguntas, blocking map, probar 2-3 modelos en 480p) y la nota sobre persona real vs ficticia.
- En la otra cuenta Gabo no logró realismo: caras deformadas y la costura del polerón imprecisa. Próximo paso propuesto: documento de preproducción (idea, moodboard, guion de tomas, tratamiento, formulario de 9 preguntas por toma) con caras grandes y pocas tomas (10-15 s).

## LEER TAMBIÉN (14 dic noche)
- **el-ultimo-metro/notas/estado_montaje_poleron.md** (última sección): hoja v22 aprobada y reel de cámara que gira.
- **el-ultimo-metro/produccion/reel_camara/LEEME.md**: maqueta 3D Jutsu (escena REEL_camara), prompt y borrador Happy Wan.
