# Método nuevo (curso AI Film School + reel de Gael) — 12-dic-2026

## Lo que dice Gael (reel @madegaelll / @gaeltroncoso, "Adiós a los videos con IA falsos")
1. **Character sheet de 4 planos sobre fondo GRIS** (el blanco mata los detalles): close-up, frontal, perfil y uno de escala (cuerpo entero). El sheet típico (muchas vistas chicas) hace que se vea plástico y pierda consistencia.
2. **No describir las locaciones: darle un location sheet** (imagen de referencia del lugar).
3. **Cámara de cine definida: ARRI Alexa 35** (como cámara/preset, ej. en Cinema Studio), no palabras sueltas tipo "cinematic".
4. Probar en 480p y finalizar en 1080p. Compara modelos con el mismo prompt (Seedance 2.5, Magi 2, Wan 3.0).
- Look de sus piezas: luz práctica motivada (lámparas cálidas, ventana), interiores con materiales reales (madera, cuero), poca profundidad de campo, **caras grandes en cuadro** (close-up y plano medio, casi nunca cuerpo entero chico).

## Apuntes del curso (Paid AI Film School, "Curso Higgs")
**Pre-producción (lo pesado; el video es lo fácil):** 1) objetivo/idea, 2) look/moodboard (Pinterest, ShotDeck), 3) guion = qué shots concretan la idea, 4) tratamiento = planear para que sea fácil de producir. Ver cosas chicas y agrandar; good → better → perfect.

**Formulario de 9 preguntas para cada prompt:**
1. Output: qué se genera, duración, formato, realismo, estilo.
2. Reference map: cada referencia con su rol (identidad, entorno, composición, performance, estilo) y cómo se conecta con lo que queremos.
3. Escena y frame inicial: entorno, objetos, posición inicial, relación con el espacio.
4. Cámara y óptica.
5. Timeline de acción: inicio, medio, fin, con tiempos.
6. Performance del personaje: intención, motivación, atención, emoción que progresa.
7. Detalles cinematográficos y de entorno: luz, atmósfera, fondo, materiales.
8. Audio: voz, diálogo, sonidos.
9. Qué debe mantenerse consistente.

**Imágenes:**
- Character sheet con Seedream. La IA usa una semilla: si no sale, cambiar un poco el prompt o regenerar.
- Props/assets: nombrar cada referencia y crear referencias exactas; indicar escala para que haya sintonía (+detalle +escala).
- **Blocking map**: diagrama visual (GPT Image 2) con posición de personajes, cosas y cámara, nombrando cada referencia; luego convertirlo en texto para el prompt de video.
- Location/scene references: Seedream 5 Pro (o 5.5 / Nano Banana Pro), SIN personas, referencias nombradas y ancladas.
- Edición: una cosa a la vez; si una referencia confunde, eliminarla. Formato: "Edit the image… Change: … Preserve: … Only change …".
- System prompt: darle un rol (óptica, iluminación, ciencia de color, integración); no copiar el shot de otro, darle estructura y espacio para "cocinar".
- **Quitar el "smudging" de IA: upscale + add detail (2K → 4K)** antes de animar; "revive sloppy AI texture, add 8K texture". Ojo con las caras.
- Flujo: generar 1K/2K → **upscale imagen** → crear video → **upscale video**.

**Video:** Kling = más barato, bueno para tomas simples. Seedance 2.5 / 2.0 = mejor pero caro, maneja mejor el diálogo. Generaciones de 2 a 15 s. Generar bajo y hacer upscale.

## En qué nos equivocamos (y qué cambia)
| Antes | Ahora |
|---|---|
| Describíamos el lugar y la acción con muchas palabras | Location sheet + reference map; el texto solo conecta referencias |
| Hoja de personaje con muchas vistas | 4 planos (close-up, frontal, perfil, escala) en fondo gris, desde sus fotos reales |
| Prohibimos hablar de cámara | Cámara definida: ARRI Alexa 35 + lente (preset de Cinema Studio o en el prompt como cámara, no "cinematic") |
| Animábamos la foto tal cual salía | Upscale + add detail de la foto de inicio antes de animar |
| Tomas de cuerpo entero con la cara chica (se deforma) | Close-ups y planos medios; cuerpo entero solo sin cara visible o de espalda |
| Prompt de acciones sueltas | Formulario de 9 preguntas, con performance (intención, emoción) |
| Maqueta 3D para todo | Blocking map (diagrama) como guía; 3D solo si la cámara es compleja |
| Modelos baratos para todo | Probar el mismo prompt en 2-3 modelos (Seedance 2.5, Magi 2, Wan) en 480p y quedarse con el mejor |

## Persona real vs persona ficticia (13-dic, conversación de Gabo con Gael y con Andrés, socio de Aberrante)
- Para un personaje que es **una persona real**, ellos **no** usan el mismo flujo que para un personaje ficticio (entrenar Soul ID / hoja de personaje y generar desde ahí). Lo hacen de otra forma, más compleja; no dijeron cuál.
- Por qué un personaje ficticio "siempre queda igual": no hay una cara original con la cual compararlo, así que cualquier variación pasa desapercibida. Con una persona real cualquier cambio se nota.
- Hipótesis a probar (no confirmadas): (a) usar en cada toma fotos reales de la persona como referencia directa (sin Soul ni hoja intermedia), en primeros planos; (b) generar la toma con un "doble" y después reemplazar la cara con fotos reales (face swap / edición de cara); (c) grabar a la persona real y transformar el resto con Genjutsu. Preguntarle a Gael/Andrés cuál usan.

- **Dato de Gabo (13-dic):** Aberrante NO usa Genjutsu para nada; todo es IA pura. Gael a veces sí usa Genjutsu, pero ya genera solo con IA. **Decisión: seguir con IA pura y lo que ya tenemos (Element Gabo v2, selfies reales, placas del vagón)**, descartando la hipótesis (c) de grabarse.
