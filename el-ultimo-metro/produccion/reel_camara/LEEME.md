# Reel "cámara que gira" (estilo reel de moda) · 14-dic noche (Chile)

Idea de Gabo: un reel de moda donde la cámara gira alrededor de él (referencia: un reel de Instagram de otra cuenta; **no se sube al repo** porque no es nuestro y el repo es público).
Reglas de Gabo: la cámara exacta a la referencia, el vagón exacto, y él siempre en su lugar de las tomas anteriores (al lado de la barra curva, banca roja atrás a la izquierda, puerta a la derecha). Solo cambian la cámara y la ropa (hoja v22). Los gestos no importan: él solo sigue la cámara con la mirada.

## Archivos
- `maqueta_3d_v2.mp4`: maqueta en 3D Jutsu (gratis). Media `be0fd8bf-d918-48f9-85a6-75e379b00561`.
- `prompt_reel_camara_v2_maqueta3d.md`: prompt usado (Happy Wan, video_edit).
- `prompt_reel_camara_v1_descartado.md`: primer método (editar directo la referencia), reemplazado por la maqueta.
- `borrador_happywan_480p_v1.mp4`: borrador Happy Wan 480p, job `77404dae-8b38-4702-98fb-573c1a3491be`, 7 cr.
- `maqueta_vs_borrador_v1.mp4`: lado a lado. `borrador_v1_vs_hoja_v22.jpg`: cara y espalda contra la hoja.

## Generación
- Happy Wan, `video_edit`, 480p, 7 s. Medias: video_references = maqueta `be0fd8bf`; image_references = hoja v22 `1bf873bc` + vagón vacío `c773a91d` (Placa_2c_cerrada_v1).
- Resultado: cámara y vagón como la maqueta, bordado de la espalda bien. Cara parecida pero no idéntica (nariz y labios), a 480p.
- Gabo aprobó el borrador ("no está malo"). Upscale a 1080p (ByteDance, preset aigc, 24 fps, job `a60186d9-e628-4497-8ef7-8ff004cb8254`, 1,38 cr): `reel_camara_v1_1080p.mp4`. Mismo video, más nítido (el upscaler no tiene 720p; parte en 1080p).

## Maqueta 3D Jutsu
- Proyecto `e8a66025-cbb1-4cfd-9450-54ddc2e61164`, escena **REEL_camara** (revisión 52). Usa ENV_vagon, ENV_asientos, ENV_barras.
- Figura `REEL_raiz` en (4.55, 0.55, 0) mirando −Y. Cabeza `REEL_cabeza_piv` con Damped Track a la cámara (influencia 0,9) + límite de rotación (z ±100°, x ±35°).
- Cámara `CAM_R_reel` con Track To a `REEL_mira`. 168 cuadros a 24 fps. Claves polares (cuadro, θ° desde el frente hacia su izquierda, radio m, altura m, altura de mira m, lente mm):
```
(1,0,0.85,1.95,1.00,20) (36,-5,0.80,1.93,1.00,20) (42,80,0.80,1.55,1.30,22) (56,130,0.72,1.55,1.30,22)
(68,178,0.62,1.55,1.30,22) (72,-35,0.55,1.50,1.45,26) (90,-30,0.50,1.48,1.47,26) (95,-50,0.80,1.00,1.30,20)
(127,0,0.75,0.95,1.30,20) (146,0,1.60,0.70,0.95,22) (156,0,1.55,0.75,0.95,22) (168,0,0.85,1.95,1.00,20)
```
  Interpolación: ease(t) = 0,5·t + 0,5·smoothstep(t), con un temblor senoidal leve en x/z.
- Render: Workbench, luz STUDIO, color MATERIAL, 360x640, FFMPEG H264 (~50 s).
- **Para renderizar una escena que no es la activa** hay que usar `bpy.context.temp_override(scene=sc, view_layer=sc.view_layers[0])`; sin eso la cámara no se evalúa.
- Jutsu hosted solo importa modelos del catálogo (no modelos generados desde foto).
- Pendientes menores: pies algo cortados al inicio; cuerpo entero un poco chico en 5,6–6,3 s.
