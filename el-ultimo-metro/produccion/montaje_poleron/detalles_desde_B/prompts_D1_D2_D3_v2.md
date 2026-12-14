# Prompts detalles espalda v2 (14/12) — HappyWan 720p, 2 s, start_image = recorte de foto B escalado a 2k
Formato y duración en parámetros. Sin referencias extra (HappyWan no combina start_image con referencias).

Cambios vs v1 (revisión contra skill joshhoole-image-director):
- Se sacaron descripciones de la prenda: "embroidered L", "lettering", "ribbed waistband", "fleece", "raised embroidery". Ahora: "el emblema / las letras de la start image".
- Paleta 60/30/10 agregada, sacada de lo que se ve en cada recorte de la foto B.
- Luz: la misma de la foto B (paneles fluorescentes del techo) en vez de inventar una luz dura nueva, para que no cambie durante el clip.
- D2: solo baja la cámara (bajar + inclinar hacia arriba se contradecían).
- D3: no apoya la capucha en la barra (en la foto está al lado) y no se pide mostrar ventana nueva.

## D1 · Emblema, barrido lateral
Real handheld footage continuing from the start image, rule of thirds. The man stands still with his back to the camera in a metro car at night, the train rocking gently under him. The camera slides 15 cm to the right along his upper back at the same distance and pans 5 degrees left, so the emblem of the start image stays on the left third. The overhead fluorescent ceiling panels act as the key light from above, grazing across the embroidery relief with soft falloff into the folds of the fabric. Palette held from the start image: 60% charcoal grey, 30% deep shadow black, 10% brushed steel. The garment, the embroidery and the light stay exactly as in the start image. Real-time speed.

## D2 · Letras y borde inferior, la cámara baja
Real handheld footage continuing from the start image, rule of thirds. The man stands still with his back to the camera in a metro car at night, the train rocking gently under him. The camera lowers 10 cm along his lower back at the same distance, so the lettering of the start image rises from the centre to the upper third and the bottom hem settles on the lower third. The overhead fluorescent ceiling panels act as the key light from above, grazing across the embroidery relief with soft falloff into the folds of the fabric. Palette held from the start image: 60% charcoal grey, 30% deep shadow black, 10% faded blue denim. The garment, the embroidery and the light stay exactly as in the start image. Real-time speed.

## D3 · Capucha junto a la barra, arco corto
Real handheld footage continuing from the start image, rule of thirds. The man stands still with his back to the camera beside the vertical steel pole in a metro car at night, the train rocking gently under him. The camera travels a short 20 cm arc to the right around his shoulder at the same height, turning to keep the hood and the pole on the left third. The overhead fluorescent ceiling panels act as the key light from above, a thin highlight sliding along the pole, soft falloff into the folds of the fabric. Palette held from the start image: 60% charcoal grey, 30% cream car panels, 10% brushed steel. The garment, the car and the light stay exactly as in the start image. Real-time speed.

## Costo
Por clip: upscale 2k 2 cr + HappyWan 720p 2 s 4 cr = 6 cr. Total 18 cr.
Control: antes de animar, comparar las letras del upscale con el recorte (los recortes miden 400, 320 y 440 px de ancho; el upscale es x5-6 y puede redibujar la cursiva). Si las deforma, se anima el recorte directo (4 cr).

## Resultado v2 (16:45) — HappyWan 720p 2 s, sin audio, 9:16
- D1 (job aa2f606f) OK: emblema y letras estables.
- D3 (job 33a339e6) OK: capucha y barra estables, arco corto.
- D2 (job ac2ec2d0) RECHAZADO por mí: la cámara sube a mitad del clip y la estrella de arriba se transforma en una estrella náutica biselada (cuadros 16-30). Además baja hasta mostrar los bolsillos del short.

## D2 v3 · Letras, empuje corto (start_image = D2b_last_metro_sin_estrella_recorte.png escalado a 2k)
Recorte nuevo de la foto B justo bajo la línea: sin L ni estrella en cuadro, así el modelo no puede deformarlas.
Real handheld footage continuing from the start image, rule of thirds. The man stands still with his back to the camera in a metro car at night, the train rocking gently under him. The camera pushes 10 cm closer to his lower back at the same height, keeping the lettering of the start image on the upper third while the bottom hem slides toward the lower edge of the frame. The overhead fluorescent ceiling panels act as the key light from above, grazing across the embroidery relief with soft falloff into the folds of the fabric. Palette held from the start image: 60% charcoal grey, 30% faded blue denim, 10% deep shadow black. The garment, the embroidery and the light stay exactly as in the start image. Real-time speed.
Costo: upscale 2 cr + HappyWan 4 cr = 6 cr.
