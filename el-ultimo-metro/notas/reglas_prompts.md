# CHECKLIST ANTES DE CADA PROMPT (skill joshhoole-image-director, /mnt/project-files/SKILL (1).md)
1. ¿Es edición de una imagen existente? -> Nano Banana 3 con plantilla CHANGE / PRESERVE EXACTLY / ONLY CHANGE. Un cambio por pasada. GPT Image solo último recurso.
2. NO describir el polerón ni a Gabo en prosa: "exactamente como en la imagen X" (o Element). Nada de cordones, pretinas, etc.
3. Prosa natural 80-150 palabras, en positivo, medidas reales, sin keyword spam.
4. Aspect ratio y resolución como parámetros, nunca en el texto.
5. Video: estados de acción (no transiciones), movimiento de cámara concreto (no solo zoom). Sin motion blur, sin transiciones.
6. Mostrar a Gabo el prompt escrito y el costo antes de gastar. REGLA FIJA (14/12): SIEMPRE mandar cada prompt para revisión antes de generar, también los de detalles.
7. Revisar el skill antes de cada prompt: pre-send checklist (línea ~339), rule of thirds en imagen/video, paleta 60/30/10 desde referencias, luz técnica (key light, falloff), video en estados no transiciones, ≤1500-2000 caracteres.

# Reglas de prompts (Gabo) - El último metro

- TODO con escala en medidas reales, nunca "más chico/más grande". El modelo no interpreta.
- Escribir como historia, pocas instrucciones a la vez, sin cosas que el modelo tenga que adivinar.
- Medidas del vagón (Blender, proyecto e8a66025): alto puerta 1.90 m, hoja de puerta 0.62 m (par 1.28 m),
  ancho vagón 2.62 m, techo 2.09 m (lados 1.78 m), ventanas de 0.90 a 1.70 m del piso.
- Gabo mide 1,70 m.
- Escala de Gabo con el vagón: clip aprobado 1b (ref_1b_escala_puerta.png, media 21b540f7).
- Nunca su cara. Encuadres del montaje cortan donde termina el short: no se ven piernas.
- Preguntar costo exacto antes de cada gasto de créditos.
- Calidad "extraordinaria". ACTUALIZADO 14/12: SIN motion blur agregado y SIN transiciones. Clips separados de 1-2 s con cortes secos (Gabo lo pidió tras ver la prueba Seedance).
- Foto de partida APROBADA del montaje polerón: B = produccion/montaje_poleron/foto_referencia_lugar_v1.png (job 48042a79), recorte foto_referencia_lugar_v1_recorte.png.

## Aprendido 14/12 (montaje polerón)
- El polerón real es el del catálogo poleron_producto_v3_real.png (media 5e94b68e): corto/crop a la cintura, hombro caído,
  mangas muy anchas con puño acanalado alto, pretina acanalada corta, color carbón (gris con tono cálido), lavado parejo.
  NO tiene cordones en la capucha. Bordado espalda: L cursiva + estrella, línea, "Last Metro" cursiva abajo, tono sobre tono.
- Nunca describir partes del polerón en el texto que no estén en el catálogo (error mío: pedí "cordones" y una pretina larga).
  Mejor: no describir la prenda, decir "exactamente la prenda de la imagen X".
- Generar ángulos nuevos con 3-4 referencias redibuja el polerón cada vez y deriva. Para detalles fieles:
  recortar la foto B aprobada (es la prenda exacta), escalar (upscale 2 cr) y animar con HappyWan usando la foto como start_image.
- Look aprobado: oscuro, contraste, textura real del algodón, relieve del bordado, nítido (pruebas parada2_emblema_cine_v2 / parada6_bolsillo_cine_v2).
- Cuidado con encuadres que muestren el hueco de la capucha: se ve negro donde iría la cara. Cortar bajo la capucha o tomarla de espalda.
- Costos verificados: gpt_image_2_6 2 cr; upscale 2k 2 cr; HappyWan 720p 2 s 4 cr (2 cr en 480p); Kling 4.0 720p 3 s 7,5 cr;
  Seedance 2.5 480p 4 s 12 cr / 5 s 15 cr; finalizar borrador Seedance a 1080p 80 cr.
- HappyWan: start_image NO se combina con referencias (imagen o video). Con start_image el primer cuadro queda exacto.
- Blender: render de animación en query puede pasar los 300 s; usar 270x480, 12 fps, 4 samples. Cámara pegada a la puerta sale negra.

## Aprendido 14/12 (artículo Higgsfield "realistic AI commercial", guía en Claude Doc "Guía de cámara y realismo en Higgsfield")
- CARA: una sola fuente de cara = retrato de una hoja de personaje. En cuerpos enteros la cabeza va tapada/cortada. Ninguna otra referencia debe traer cara (placas de lugar vacías, objetos sin manos).
- Hoja por look: el personaje ya viste la ropa de la escena en su hoja. Cambio de ropa = EDITAR la hoja existente (preservar identidad, piel, ojos, proporciones; "no retocar piel, no rediseñar la cara") y comparar con la original antes del video.
- En el prompt: "identidad facial del retrato; cuerpo y ropa de los paneles de cuerpo; usar el retrato a cualquier distancia; poses, fondo y luz de la referencia NO se heredan".
- Probar la cara con la luz del lugar antes de seguir. Guardar como Element.
- Propuesta pendiente (Gabo debe aprobar): hoja "Gabo con polerón" editando Hoja_personaje_Gabo_v12, y usarla como única referencia de Gabo en vez de versión A + recorte de caras.
- Video Seedance: prompt por tomas con tiempos, posición inicial / acción / END STATE; ACTIVE REFERENCES con rol de cada imagen; cámara dirigida aparte del actor (dolly físico con focal fija sin zoom; trípode bloqueado con lista de lo prohibido).
- Locaciones: placa vacía en vista de tres cuartos (da profundidad para cambiar cámara). Realismo: "subtle 35mm film grain", "documentary realism", "no stylized grade baked in", sin glow/bloom.
- PERSONA REAL (flujo oficial Higgsfield /character-sheet, ruta sheet-from-photo): foto real de Gabo = única fuente de cara; hoja GPT Image 2.6 16:9 2K: izq. frente cuello abajo, centro espalda, der. retrato grande; una sola cara en la hoja; luz frontal pareja. Outfit nuevo = look-sheet-from-photo (foto real + hoja base). Nunca describir rasgos en texto. Soul ID solo sirve en Soul 2.0 / Soul Cinema. Isekai: reemplaza persona de un video por la de una foto.
