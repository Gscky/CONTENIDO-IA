# Notas de herramienta: qué modelo usar para qué (Higgsfield)

Actualizado: 29 nov 2026. Los precios se cotizaron con `estimate_video_cost` por MCP para clips de 5 s en 9:16. Cambian seguido: antes de cotizarle a un cliente, volver a revisarlos con `models_explore` y `estimate_video_cost`.

## Video
| Necesito… | Modelo | Créditos (5 s) | Notas de nuestra experiencia |
|---|---|---|---|
| Persona actuando de cuerpo entero, cámara de observador, look de cine; extender una toma aprobada | **Cinema Studio 4.0** | 35 (720p) | Lo mejor de la casa en Urban Gear. Flojo en gestos finos de manos. Si el inicio y el fin no calzan, mete cortes propios. |
| Montaje de varias tomas cortas en una sola generación, cámara con movimiento (acercamientos, giros, seguimiento), personaje + producto + lugar como referencias | **Seedance 2.5** | 15 borrador 480p · 35 a 720p · 80 a 1080p | Modelo por defecto de Higgsfield. Se itera en borrador y se finaliza el elegido (mantiene el movimiento). Probablemente lo que usa el reel de Josefa. |
| Variantes más baratas con Seedance | **Seedance 2.5 Flash** | 25 (720p) | Para probar más versiones. |
| Volumen barato, buena física, cuadros clave o referencias | **Kling 4.0** / **Kling 3.0** | 12,5 / 10 | Un tercio del precio de Seedance. Kling 3.0 Omni hace varias tomas en una. |
| Copiar el movimiento de un video real a nuestro personaje | **Kling 3.0 Motion Control** | 10 | La calle de Urban Gear. La persona de la foto tiene que estar en el mismo lugar y del mismo tamaño que en el primer cuadro del video guía. |
| Grabarnos con el celular y que la IA cambie la persona, el lugar o el objeto | **Genjutsu**: motion transfer (`hf_mult_motion_control`) o cambio de objeto (`hf_mult_replace_object`) | Según el largo del video de origen | Es el método "IA vs REAL" de Gael Troncoso. El movimiento es real, así que casi no falla. |
| Rehacer un reel o anuncio que nos gusta, con nuestro personaje y producto | **Marketing Studio Reference Video** / **Ad Multiplier v2** | Por cotizar | Mantiene la estructura y el ritmo del original. |
| Agregar un zoom o movimiento de cámara a un clip ya hecho, o verlo desde otro ángulo | **Editing Room · Camera Move** | Por cotizar | Para los acercamientos que no logramos. |
| Arreglar algo puntual de un clip, o cambiarle la luz | **Editing Room · Edit / Relight** | Por cotizar | |
| Máximo realismo de personas, con audio y diálogo | **Veo 3.1** | 32 (8 s, rápido) | Acepta solo foto de inicio. |
| Persona hablando a cámara, con su voz | **Intone** | Por cotizar | UGC y testimonios. |
| Reacciones y emociones baratas | **Hailuo** | 6 (6 s) | Por probar. |

## Imágenes (fotos de toma y hojas)
| Necesito… | Modelo | Créditos |
|---|---|---|
| Persona real o lugar desde texto, look de foto de celular | Soul 2.0 / Soul Cinema | ~0,12 |
| Cambiar la cámara o el ángulo de una foto aprobada; armar una toma con varias referencias | Seedream 5.0 Pro | 2,5 |
| Ediciones conservadoras ("Edit Image 1. Replace ONLY…") y pasadas de realismo | Seedream 5.5 | 1,5 |
| Producto fiel visto de lado; ediciones chicas con máscara | Nano Banana Pro / 2.1 | 1–2 |
| Texto o logos legibles | GPT Image 2.6 | ~2,75 |

## Planes (web de Higgsfield, nov 2026)
- Plus: USD 49 al mes por 1.000 créditos (por MCP lo ofrecieron a USD 35).
- Ultra: USD 129 al mes por 3.000 créditos.
- Los créditos no usados no pasan al mes siguiente.
- El ilimitado por MCP existe solo durante las pruebas de cuenta. En la web, el ilimitado de Seedance es un add-on pagado.
