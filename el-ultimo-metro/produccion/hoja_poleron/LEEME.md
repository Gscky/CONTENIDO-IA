# Hoja de personaje con polerón (v15b → v22) · 14-dic noche (Chile)

**Hoja oficial: `el-ultimo-metro/imagenes_clave/Hoja_personaje_Gabo_v22_poleron.png`** (aprobada por Gabo: "está perfecto").
Media Higgsfield de la v22 (JPG): `1bf873bc-a261-4b83-b6e5-3800a566d048`.

## Cómo se armó la v22 (gratis, local)
- Retrato y frente = v21 tal cual (job `3a8c9608`), SIN el warp vertical (con warp se veía "achatada").
- Frente y lado cortados en el cuello: una sola cara por hoja (el retrato). Fondo rellenado con el perfil de color de cada columna + ruido suave.
- Espalda = la espalda de la v15b tal cual (capucha puesta, "L★" y "Last Metro" completos), escala 0,98 para alinear shorts y zapatillas. **Regla de Gabo: la espalda no se re-edita con IA.**
- Las letras falsas del costado (panel de lado) se quedan así.

## Versiones (en esta carpeta)
- `hoja_v15b.png`: base de ropa (media `cdc0beaa`).
- v16 / v16b: caída del polerón (v16b con foto de referencia de caída).
- v17: capucha caída (job `864b3947`). v17b: cara corregida al tamaño real (NB3 la achica ~9%).
- v18 / v18b: piel; capucha plana en el cuello.
- v19: medidas de la capucha en "unidades cara" (job `de0f8700`). v19c: cara de la v15 pegada → Gabo lo rechazó.
- v20: expresión seria + piel más real (job `5dcd406a`), cara corregida ~13%.
- v21: borde de la capucha sobre la frente (job `3a8c9608`). v21_capucha_frente = con warp (descartado). v21u = una sola cara.
- Los `.jpg` son comparaciones de cara/piel/medidas contra la v15.

## Aprendido
- Nano Banana 3 no cambia la forma de una capucha que ya existe (3 intentos); sí la crea bien si la base no tiene capucha.
- NB3 achica la cara en casi cada pasada: medir siempre cejas-mentón contra la v15 (33 % / 65 % del alto del panel) y corregir gratis acercando el panel.
- No describir la cara en los prompts.
