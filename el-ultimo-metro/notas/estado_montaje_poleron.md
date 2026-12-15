# Estado montaje polerón (actualizado 14/12/2026 13:35)

## Decisiones de Gabo
- Base aprobada: foto B (produccion/montaje_poleron/foto_referencia_lugar_v1.png, job 48042a79).
- Sin motion blur, sin transiciones. Clips separados de 1-2 s, cortes secos. Modelo de video: HappyWan.
- Prioridad ahora: DETALLES DE LA ESPALDA (lo importante).
- Look: el de las pruebas "cine v2" (oscuro, nítido, relieve del bordado).

## Referencias que mandó (produccion/referencias/montaje_refs_14dic/)
- Clip montaje 13/12 (suéter verde): tomas cortas, cortes secos.
- Blender + Claude + Higgsfield: movimiento de cámara en Blender como video guía.
- Tokai (varsity): modelo quieto, ángulos distintos, cortes secos.
- Efecto rotación (arco alrededor del sujeto). Prompt Seedance chaqueta roja (macro, luz rasante, empuje lento).

## Hecho y descartado
- 7 paradas con motion blur + video Seedance 480p (15 cr): rechazado ("parece de Temu").
- Bolsillo cine v3 + clip HappyWan (6 cr): el zoom funciona, pero el polerón salió mal (cordones que no existen, pretina larga).

## Siguiente
- Detalles de espalda desde recortes de la foto B (detalles_desde_B/): D1 emblema, D2 Last Metro, D3 capucha con barra.
  Por cada uno: upscale 2k (2 cr) + HappyWan 2 s 720p con start_image (4 cr). Total 18 cr. Esperando OK de Gabo.

## Créditos gastados en el montaje (14/12)
12 (paradas blur) + 15 (Seedance) + 4 (cine v2) + 6 (bolsillo v3 + HappyWan) = 37 cr.

## Actualización 13:35
- Foto bolsillo corregida con Nano Banana 3 (0,75 cr): sin cordones, pretina corta. paradas_reales/parada6_bolsillo_nb3_corregida.png (job a7f73047).
  Pendiente: color más negro que el catálogo (otra pasada NB3 0,75 cr) y confirmar si el polerón real tiene bolsillo canguro (el catálogo no lo muestra).
- Prompts D1/D2/D3 (HappyWan, start_image = recorte B escalado) enviados a Gabo para revisión. Nada aprobado aún. Total propuesto 18 cr.
- Créditos montaje 14/12: 37,75 cr.

## Actualización 16:40
- Gabo aprobó: foto bolsillo corregida OK; el polerón real SÍ tiene bolsillo canguro.
- Prompts v2 de espalda (sin describir prenda, paleta 60/30/10, luz de la foto B): detalles_desde_B/prompts_D1_D2_D3_v2.md. Gabo dijo "generar con v2", pero quiere ver las imágenes antes del video.
- Upscale 2k hecho (6 cr): D1_emblema_2k_limpia.png (job 3551026a; el upscaler agregó una estrellita bajo la línea, tapada con parche de tela, sin IA), D2_last_metro_2k.png (job ebcc1c41), D3_capucha_barra_2k.png (job 3213f4de). Letras fieles al recorte. Comparación: recorte_vs_2k.jpg.
- Media recortes subidos: D1 1a8a363e, D2 a3decd8d, D3 415c32fe.
- Falta: HappyWan 720p 2 s x3 (12 cr) cuando Gabo apruebe las imágenes. Créditos montaje 14/12: 43,75 cr.

## Actualización 16:46
- Videos HappyWan (12 cr): D1 OK, D3 OK, D2 rechazado (estrella se deforma, cámara sube). Archivos en detalles_desde_B/*_happywan.mp4.
- Propuesta D2 v3: recorte sin estrella (D2b_...), empuje 10 cm, 6 cr. Esperando OK de Gabo.
- Créditos montaje 14/12: 55,75 cr.
- Aprendido: si un detalle del borde del cuadro (estrella) puede deformarse, sacarlo del start_image; no pedir movimientos que lo traigan al centro.

## Actualización 17:05
- Gabo aprobó D1, D2 (v1, tal cual) y D3: "se ven extraordinarias". NO repetir D2, NO clip de hombro (malentendido mío; D4_hombro_recorte.png quedó sin usar).
- Siguiente: foto de cierre de frente (cara, capucha puesta, serio mirando a cámara, ultra real), Nano Banana Pro + Element Gabo v3 (5a804a1e) + Element polerón (a crear, aún no existe) + foto B como escena. Prompt en montaje_poleron/cierre/prompt_cierre_frente_v1.md. 2 cr. Esperando OK.
- Media subidos para el Element polerón: catálogo d9920422, bolsillo canguro 8f3da362, espalda D1 2k 772c4b4f.
- Regla: no hacer NADA que no haya pedido explícitamente; ante duda, preguntar primero.

## Actualización 17:10
- Element "Polerón Last Metro" creado: 8dc3243a-7c59-4e50-b9c6-1551c0a9aee7 (catálogo + bolsillo canguro + espalda D1 2k).
- Foto de cierre v1 (2 cr, job 0d133f13; pedí nano_banana_pro, el job figura como nano_banana_2): cierre/cierre_frente_v1.png. Comparación cara: cierre/cara_cierre_v1_vs_real.jpg.
  Observado: cara parecida, sin cordones; encuadre más abierto que lo pedido (cintura arriba, no pecho), luz más clara/plana que el look cine. Esperando revisión de Gabo.
- Créditos montaje 14/12: 57,75 cr.

## Actualización 17:13
- Error v1: usé Element "Gabo v3", NO la hoja definida. REGLA: para la cara de Gabo usar SIEMPRE imagenes_clave/Hoja_personaje_Gabo_v12.png (+ recorte de caras cierre/hoja_v12_caras.png).
- Capucha: referencia = boceto a lápiz (cierre/boceto_capucha.png, recorte de boceto_vs_producto_v4.jpg): ancha, borde en las cejas, tapa todo el pelo.
- Cierre v2 (Nano Banana 3, 2k, 0,75 cr, job 41a943a1): cierre/cierre_frente_v2.png, comparación cierre/cara_cierre_v2_vs_hoja.jpg. Capucha ancha OK, canguro visible. Encuadre sigue más abierto (cintura arriba). Esperando revisión.
- Media: foto B 9b7b6d60, hoja v12 4e4eea24, caras hoja b7b77f3b, boceto 03a1dd07. Element polerón 8dc3243a.
- Créditos montaje 14/12: 58,5 cr.

## Actualización 17:18
- Pasada polerón (job ef41927c, 0,75 cr): cierre/cierre_frente_v3_poleron.png OK (corto a la cintura, canguro, short). Cara igual.
- Pasada barra (job 1674c323, 0,75 cr): cierre/cierre_frente_v4_barra.png RECHAZADA (barra cruza por delante del hombro).
- Gabo pidió capucha un poco más angosta (sigue más ancha que lo normal). Propuestas A (capucha) y B (barra al costado) en cierre/prompts_edicion_v3_capucha_barra.md. Esperando OK (1,5 cr).
- Créditos montaje 14/12: 60 cr.

## Actualización 17:21
- Gabo: v3/v4 MAL (polerón cortísimo). Base correcta = v2. Encuadre del pecho hacia arriba: cierre/cierre_frente_v2_pecho.png (recorte gratis, media 843c13cb).
- Capucha v2 ~25% más ancha que el catálogo. Propuestas A (capucha al ancho real) y B (barra) en cierre/prompts_edicion_v2pecho_capucha_barra.md. Esperando OK.

## Actualización 17:27
- A capucha al ancho real (job 96ca28d7, 0,75 cr): cierre/cierre_v2pecho_A_capucha.png. Capucha más angosta, cara igual.
- B barra (job d072772e, 0,75 cr): cierre/cierre_v2pecho_B_barra.png. La barra queda delante del hombro izquierdo tocando el costado de la capucha (no afuera del hombro: en encuadre de pecho los hombros llenan el cuadro). Esperando juicio de Gabo.
- Créditos montaje 14/12: 61,5 cr.

## Actualización 17:33
- v5 pose (NB3, job 2234f90d, 0,75 cr): cierre/cierre_frente_v5_apoyado.png; cara vs hoja: cierre/cara_cierre_v5_vs_hoja.jpg.
  Bien: escala del vagón (capucha a la altura del borde superior de ventanas), manos en canguro, barra a la derecha, polerón largo como v2, lunar y cejas.
  Falta: no se ve apoyado/inclinado (giro ~15°, no 40°), capucha más atrás (se ve el flequillo, borde no llega a las cejas).
- Créditos montaje 14/12: 62,25 cr.

## Actualización 17:37
- Gabo: de lejos la cara cambia; de cerca sale exacta. Encuadre cintura arriba, sin piernas ni fondo, apoyado/inclinado en la barra, manos en canguro.
- Dibujo de posición (gratis, código): cierre/staging_cierre_v1.png (media d095a07e). Prompt v6: cierre/prompt_cierre_v6_staging.md. Esperando OK (NB3 0,75 cr o GPT Image 2 cr).

## Actualización 17:41
- v6 con dibujo (NB3, job 0af2973c, 0,75 cr): cierre/cierre_frente_v6_staging.png; vs dibujo: cierre/v6_vs_dibujo.jpg; cara: cierre/cara_cierre_v6_vs_hoja.jpg.
  Bien: encuadre cintura arriba, manos en canguro, cara muy parecida (lunar, cejas, flequillo), polerón largo.
  Falta: barra pasa por DELANTE del brazo izquierdo (no detrás/costado), inclinación casi nula, capucha más atrás (se ve flequillo).
- Créditos montaje 14/12: 63 cr.

## 14/12 17:45 (hora Chile) · Cierre v7 preparado, sin gastar
- Feedback v6: más cerca (manos apenas en el borde), capucha casi hasta las cejas, ojos cansados no, cara aún no del todo.
- Nuevo dibujo staging_cierre_v2.png (primer plano, barra detrás del hombro) y prompt_cierre_v7_primer_plano.md. Pendiente aprobación de GABO (0,75 cr NB3).

## 14/12 21:00–22:45 (hora Chile) · Hoja v22 aprobada + reel de cámara
- Hoja con polerón: de v15b a v22. **Oficial: imagenes_clave/Hoja_personaje_Gabo_v22_poleron.png** (Gabo: "está perfecto"). Detalle y versiones en produccion/hoja_poleron/LEEME.md.
  - Espalda = la de la v15b tal cual (no se re-edita con IA). Una sola cara por hoja. Letras falsas del costado se quedan.
- Nuevo: reel estilo moda con cámara que gira alrededor de Gabo, en el vagón, en su lugar de siempre. Hecho con maqueta 3D Jutsu (escena REEL_camara) + Happy Wan video_edit.
  - Borrador 480p (job 77404dae, 7 cr): cámara y vagón bien, bordado bien, cara parecida pero no idéntica. Gabo lo aprobó; upscale a 1080p (job a60186d9, 1,38 cr) = produccion/reel_camara/reel_camara_v1_1080p.mp4.
  - Todo en produccion/reel_camara/LEEME.md.
- Saldo después del upscale: ~387,6 cr.
- Siguiente: reel de DETALLES del polerón con el mismo método (maqueta Jutsu escena REEL_detalles, muy explícita).
- Pendiente: foto de cierre (primer plano, capucha a las cejas, serio a cámara) usando la v22; prompt_cierre_v7_primer_plano.md.
