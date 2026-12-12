# Flujo de producción en Higgsfield (genérico)

Actualizado: 12 nov 2026. Sirve para cualquier pieza: producto, moda, avatar o influencer, anuncio con historia. Cada paso dice qué hacer según el caso.

Fuentes:
- el flujo del socio de Aberrante (borrador → final);
- el artículo "How to save your credits" de @kaye_creatives (modelos verificados en los botones "Recreate" del artículo, 12 nov);
- las guías de Higgsfield sobre Soul ID y Cinema Studio 4.0;
- lo que medimos en la pieza Urban Gear.

Los costos están medidos en el MCP con get_cost.

## Stack recomendado (el de @kaye_creatives)
| Paso | Modelo | Qué se le pasa |
|---|---|---|
| Hoja de personaje | **Seedream 5.0 Pro** | 2 fotos de la cara (@selfie1, @selfie2) + 1 foto del outfit (@Image 2, "take nothing of the person in @Image 2"). 16:9 con 3 paneles; el cuerpo entero va sin cabeza, para que haya una sola cara. |
| Locación vacía | **Soul Cinema** | Solo texto, sin persona. |
| Imágenes de toma | **Seedream 5.0 Pro** | @character_sheet + la locación (@Image 3) + el producto. |
| Video | **Seedance 2.5** (borrador `seedance_2_5_draft`, después final) | @character_sheet + @scene_still_N. |

- Ella **no usa Soul ID ni Elements en la cadena**. La identidad viaja como imagen de referencia: fotos → hoja → tomas → video.
- **Soul ID sirve para fabricar las fotos de la cara**, con buenos ángulos y expresiones (Soul 2.0, 0,12 cr cada una). Esas fotos son los "selfies" de entrada de la hoja.
- **Soul (2.0 o Cinema) no fija la ropa ni acepta el producto como referencia.** Por eso la ropa cambia entre tomas. La ropa se fija con la hoja de personaje.
- **Seedream 5.0 Pro** cuesta 2,5 cr por MCP. En la web es gratis mientras dure el bono de 7 días del plan, si el plan lo incluye.

## 0. Antes de empezar
1. **Brief:** marca, producto exacto (con fotos reales desde todos los ángulos que existan), canal y formato, duración, idea en 2 o 3 frases, presupuesto de créditos.
2. **Guion por escenas:** qué pasa, cuánto dura, qué vende y cómo entra y sale cada una.
3. **Proyecto en Higgsfield, con la misma estructura de carpetas siempre:**
   - `01 Assets`: hojas de personaje y producto, locaciones.
   - `02 Imágenes de toma`.
   - `Carpeta de trabajo`, con una subcarpeta por escena (A, B, C…). Aquí va todo lo generado de esa escena, más los montajes hechos fuera. Se marca con like lo que se usa.
   - `Pruebas descartadas`.
4. **Un proyecto por persona** cuando se comparte la cuenta. No se mezclan Elements de otros proyectos.

## 1. Identidad: cómo mantener a la misma persona o el mismo producto
| Caso | Herramienta | Notas |
|---|---|---|
| **Persona que se repite en muchas piezas** (avatar, influencer IA, cara de la marca) | **Soul ID → fotos → hoja de personaje** | Soul ID se entrena una vez: 5 a 20 fotos por MCP (20 a 80 en la web), ángulos y expresiones variadas, sin lentes de sol ni gorros. Cuesta 25 créditos. Con él se generan las fotos de la cara, y con ellas la hoja de personaje con el outfit fijo. |
| **Persona solo para esta pieza** | **Hoja de personaje** (Seedream 5.0 Pro, desde 1 o 2 fotos) | Una imagen 16:9 con 3 paneles. Si no se ve la cara: hoja de vestuario de rodillas para abajo. |
| **Dos o más personajes en el mismo plano** | **Hojas o Elements de cada uno** | Soul ID guarda solo una persona por generación. |
| **Producto** | **Fotos reales (o hoja de producto)** como referencia | Nunca describir el diseño con palabras. Si una cara del producto no tiene foto (la suela, el interior), no se muestra o se valida con el cliente. |

**Soul ID, detalles:**
- **En imágenes:** solo funciona con Soul 2.0 y Soul Cinema, y con el tipo con que se entrenó (un Soul ID tipo soul_2 no sirve en Soul Cinema). Con Soul 2.0 cuesta 0,12 créditos por imagen.
- **En video:** Cinema Studio (se escribe @ y se elige el personaje), Seedance (aparece en Elements), o imagen a video.
- **Lo que no fija:** la ropa y el lugar. La cara queda "claramente la misma persona", no idéntica pixel por pixel.
- Al entrenarlo crea un Element con su mismo nombre. No crear otro Element con ese nombre.

**Al usar cualquier referencia, decir qué NO tomar de ella.** Por ejemplo: "take nothing of the person in @Image 2 — only the outfit". Evita que se mezclen caras y prendas.

**Bloque de descripción fijo:** pelo, ropa, rasgos y edad, pegado igual al inicio de cada prompt. En Cinema Studio va en el Project Brief.

## 2. Locación vacía (1 imagen por lugar)
- La locación sola, sin personaje, por bloques: THE PLACE, THE LIGHT, LOOK.
- Modelo: Soul Cinema (0,12 cr), o Cinematic Locations dentro de Cinema Studio.

## 3. Imágenes de cada toma (una por plano)
- Cada una lleva la hoja de personaje, la locación y el producto, y fija cámara, lente y encuadre.
- Bloques: THE PLACE, THE CHARACTER, THE SET, SCALE IN THE FRAME, THE MOMENT, THE SHOT, LIGHT, LOOK.
- **Aquí se itera.** Una imagen cuesta 0,12 a 2,5 créditos; un video, 14 a 128.
- **Empezar a mitad de la acción, no en una pose.** Si la imagen es una pose, el video parte posando.

## 4. Video: elegir herramienta y método

### Herramienta
| Herramienta | Mejor para | Créditos (4 s) |
|---|---|---|
| **Seedance 2.5** | La mayoría de las tomas. Admite imagen de inicio y de fin, y tiene borrador que se finaliza en 1080p con el mismo movimiento. | 480p: 12 · 720p: 28 · 1080p: 64 |
| **Cinema Studio Video 3.0** | Cámara y lente controlados por preset, género, @ directo a Soul ID. Admite imagen de inicio y de fin. Es más barato que Seedance a 720p y 1080p. | 480p: 14 · 720p: 20 · 1080p: 52 |
| **Cinema Studio 4.0 (web)** | Hasta 30 s y 50 referencias. Agrega presets de cámara, Emotion Wheel, Extend hacia adelante y atrás, y corrección de color. | Por cotizar |
| **Genjutsu (web)** | Arreglar un clip ya hecho: cambiar el personaje (Object Swap) o llevar el mismo movimiento a otra escena (Motion Transfer). | Se ve antes de generar |

### Método
| Método | Cuándo | Por qué ahorra |
|---|---|---|
| **A. Varios cortes en un prompt** | Montajes de cortes cortos (producto, unboxing, golpes, calle). Las imágenes de cada toma van como CAMERA REFERENCES ONLY: ángulo, lente y encuadre, nunca la pose. | Un trabajo, sin pagar el mínimo de 4 s por toma |
| **B. Toma por toma** | Acción difícil, o plano que tiene que partir exacto en una imagen. | Solo para lo que A no logra |
| **C. Continua con inicio y fin** | Transiciones, gestos de dos tiempos, ir de A a B. Si hay dos lugares, decir cómo se conectan. | Un trabajo, y el movimiento queda acotado |
| **D. Sin imágenes de toma** | Pruebas de idea. | Ahorra imágenes, pero da menos control |

**Encadenar clips:**
- El último cuadro de un clip es el primero del siguiente.
- Encadenar 2 o 3 clips como máximo; después se parte de nuevo desde una imagen limpia de la identidad, para que no se acumulen errores.

## 5. Borrador → final
1. **Borrador:** 480p con `draft: true` en Seedance 2.5, a 3 créditos por segundo. El prompt se itera solo en borradores.
2. **Final en 1080p:** se finaliza el borrador elegido con `draft_job_id`, a 16 créditos por segundo.
   - Mantiene el mismo movimiento.
   - Hay que mandar el mismo prompt y las mismas referencias; sin prompt da error.
   - El borrador vence a los 7 días.
3. **Final en 720p:** se genera de nuevo con el prompt ya probado. Seedance cuesta 7 créditos por segundo; Cinema Studio 3.0 cuesta 5. El movimiento no será igual al del borrador.
4. **Si falla un corte:** se aísla y se regenera solo ese corte.
   - Para un error chico en un clip bueno: `video_edit` (se cobra por la duración del clip de origen: 1,5 s a 1080p = 80; a 720p = 30), o Genjutsu Object Swap.
5. **Upscale:** cotizarlo antes. Topaz nos costó 83 a 118 créditos.

## 6. Revisar antes de mostrar
- Cuadro a cuadro: dirección del movimiento, velocidad (pasos o golpes por segundo), continuidad de gente y lugar.
- Identidad y producto iguales a las referencias.
- Que no haya caras inventadas del producto.
- Mostrar siempre una tira de imágenes con cada corte rotulado en palabras simples.

## 7. Montaje
- Se usan los mejores tramos.
- La música, los textos y el logo real de la marca van en la edición, nunca generados.
- Etiquetar como contenido IA según cada plataforma.

## Estructura de prompt de video (bloques)
```
[aspect], [N] seconds, [one continuous shot, no cuts | N shots with hard cuts]. Photoreal, real-time speed.
REFERENCES — @identity: [who + exact outfit; what NOT to take]. @product: exactly the product from the reference photos. @location: [exact place]. @shot_1…: CAMERA REFERENCES ONLY, one per shot, in order — take only angle, lens, framing; not the pose.
START FRAME / END FRAME — [methods B and C: the video begins/ends exactly on this frame]
THE SET — [what is the same in every shot]
NON-STOP MOVEMENT — moving from the very first frame of every shot; no standing still, no waiting.
HOW [THEY] MOVE — [body, rhythm, gaze; what they never do]
CAMERA — [lens, height, handheld with a slight drift; one movement per shot, with a reason]
LIGHT — [source, direction, the same in every shot]
SHOTS — SHOT 1 — [type, camera as in @shot_1] (0–1.2 s): [step-by-step action]. SHOT 2 …
SOUND — [ambient only]
NEGATIVE — no slow motion; no looking at the camera; no change to face, outfit or product; no text or logos; [scene-specific].
```

**Palabras prohibidas:** cinematic, film still, anamorphic, film grain, 35mm, epic, slow motion, nombres de otras marcas, y cualquier descripción del diseño del producto.

Lo cinematográfico se elige con los controles de cámara, lente y género de Cinema Studio, no con palabras en el prompt.

## Costos de referencia
| Qué | Créditos |
|---|---|
| Soul ID, entrenamiento | 25 (una vez) |
| Soul 2.0 o Soul Cinema | ~0,12 por imagen |
| Nano Banana Pro | 2 por imagen |
| Nano Banana 2 con máscara | ~1 por imagen |
| GPT Image 2.6 (high, 2k) | 2,75 por imagen |
| Seedream 5.0 Flash | 0,5 por imagen |
| Seedream 5.0 Pro | 2,5 por imagen |
| Cinema Studio Image 2.5 | 2 por imagen |
| Seedance 2.5 | 3 / 7 / 16 por segundo (480p / 720p / 1080p) |
| Cinema Studio Video 3.0 | 3,5 / 5 / 13 por segundo (480p / 720p / 1080p) |
| Cinema Studio Video 2 | 7,5 por 5 s |

## Aprendido en casos reales
**Urban Gear, nov 2026:**
- Un unboxing de 8 s con 6 cortes (método A) salió bien al primer intento.
- Los golpes del ascensor, hechos toma por toma, costaron 140 créditos para usar 4,6 s. Con el método A habrían sido unos 56.
- Dos gestos seguidos en una sola toma no salen. Hay que usar el método C o dos tomas.
- El modelo inventa las caras del producto que no tienen foto.
- Las palabras "cinematográficas" dan un look falso.
- Con Soul ID solo, la ropa cambiaba entre tomas (la chaqueta). Se arregla con la hoja de personaje con outfit fijo.

Más detalle en `errores-y-correcciones.md`.
