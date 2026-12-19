# CONTEXTO — GR Yaris en Interlomas · estado al 15-dic-2026, 17:00 (Chile)

Este archivo es para que otra cuenta de Claude siga exactamente donde quedamos. **Léelo entero antes de hacer nada.** Después lee `skills/director-video-realista/SKILL.md` (sección "Autos y productos reales"), `skills/joshhoole-image-director/SKILL.md` y `skills/tig-blocking-map/SKILL.md`.

## ⚠️ ESTADO AL 18-DIC-2026 00:50 (esto manda sobre lo de abajo)
- **Plan nuevo:** montaje rápido de cortes < 1 s (~10,5 s), estilo referencias Porsche vertical + carrera horizontal (`referencias/porsche_sheet.jpg`, `f1_sheet.jpg`). Lista y prompts de video: `prompts/montaje_clips.md` (datos en `montaje_clips.json`).
- **Método que funciona:** block map por código → Gabo lo aprueba → Nano Banana 3 (0,75 cr) → Happy Wan 2 s 720p (4 cr; 1080p = 8 cr). **Siempre prompt + costo y esperar "dale".** Siempre block map antes de producir una imagen.
- **Reglas nuevas de Gabo:** desenfoque natural de cámara SÍ (sin efectos añadidos ni transiciones). Pista siempre antihoraria. Sin torre salvo mirando a la cresta. Piloto con casco negro en asiento izquierdo, sin pasajero. Auto **automático** (palanca P-R-N-D-M). En tomas interiores no se ve nada de afuera ni el marco de la puerta. Para piezas del auto usar SIEMPRE fotos reales (ángulos nuevos inventados cambian el auto).
- **Box de pits (geometría):** auto con eje en x = 3,2 m y portón de x = 2,6 a 6,4 → el lado del piloto queda frente al muro del box. Escena 3D: `maquetas/montaje/env_box_pits.py`.
- **Imágenes del montaje (job IDs):** volante pits `0e3fdaf2-c7b0-4812-a37b-d93d3e7f6878` ✅ · cabecera pits `1ffa203f-facc-46c5-8aa4-50ecc9f8af64` ✅ · tacómetro (tablero real IMG_1527, subida `205c5f0d-046d-4f1f-b8fe-5405f936592f`) `e63b081f-9aa3-4fe1-acc0-7db8980412af` ⏳ · capó `57524078-7cb0-414f-b38a-70982ba9b446` ✅ · parrilla `58cf3db3-94a3-4a0b-9e38-261861d4f1d3` ✅ · rueda trasera `07f6858a-af80-480f-9b77-bb7de6ada31c` ⏳ · escape `7fe38c52-615b-4dcb-8b4a-76cf9aded742` ✅ · tapabarro `f2fde568-38da-40ad-81ce-edd784e44b0c` ⏳ · piano `4bad6aa1-a5ee-4fa0-bec6-ede33523774a` ✅ · pasada `9150310a-b44c-4bac-a8d6-6b602bb3f121` ⏳ · cola lateral `af622d4b-71f6-479f-bdfd-fa9bce1442af` ⏳ · cresta `b6ab624d-b057-4682-936f-77ae72511dd0` ✅ · cenital `813b82e5-95d3-416b-a2a6-8ecb106525f6` ✅ · cola cierre `03156f12-3212-4640-b359-22fba1d6d36e` ✅.
- **Descartadas:** modo TRACK, POV manejando, entrada a la curva. **Stand by:** curva Interlomas desde foto real (3 GR Yaris, edificio Goodyear; curva este del mapa).
- **Fotos reales con placa GR:** IMG_1303 `c8ce7e98-7455-4f79-b666-5ddf0cac963d`, IMG_1310 `a3a245ee-fc17-4be2-89fe-99cdb40d7019`. Referencias de lugar sin torre: recta `c152a407-9b88-4a65-bc7c-cb35cb364124`, curva `efd87772-70d5-44bd-99c7-52ea057c29c6`.
- **Limitación:** el sandbox no llega al CDN de Higgsfield (no se pueden ver ni descargar resultados) y el navegador está desconectado; Gabo revisa. Fotos de terceros se suben con `media_upload_widget`, nunca al repo público.
- **Videos del montaje (18-dic):** pits volante (pantalla apagada, imagen `6cf68b10-818a-4b98-9c61-71f9d10c3e81`) → video `25ffbade-326a-439a-a9ce-1e89aa7fc72d` ✅ revisado cuadro a cuadro · pits cabecera → video `dcb32765-7202-4975-8cd8-180310e59c62` ✅. Ahora se pueden revisar resultados abriendo el CDN en el navegador integrado del computador de Gabo.
- **Videos 3–9 (18-dic, 720p 2 s):** piano `363e8dea-7072-420a-a95b-7425167a5535` · capó `1885ed16-b48c-42b2-b347-ff6073d70b43` · parrilla `ff8f40bf-291a-4412-8817-f68bf395cbf9` · rueda trasera `2ba3b967-c935-4619-96a7-0f8fd83f5e68` · escape `ecd19d5d-3f87-4096-836e-3d9c23a4e821` · tapabarro `aac510bc-2770-417c-aa56-7a19e0122207` · cola tipo Porsche `29b9dad4-6e60-413b-8bb3-bcb64b27758b`. Orden del montaje: volante → cabecera → piano → capó → parrilla → rueda → escape → tapabarro → cola. Prompts en `prompts/videos_3a9.md`.
- **Imágenes iniciales EN MOVIMIENTO (18-dic, barrido 1/50 s):** capó `bc0cc688-e3b5-4494-9844-38692ad1966f` · parrilla `05bb21fd-cf76-401a-8545-5a0522ca39db` · rueda trasera `45fc196b-8b72-4dbe-8da4-071fa553a7e3` · escape `74c3ad01-63b9-4085-92d5-e9da9f7e2989` · tapabarro `0974c178-2841-433e-8af9-d34ecd5c470f` · cola Porsche `d9880441-2822-4023-94e2-00481596d01d`.
- **Lección videos 18-dic:** 6 de 7 salieron 'parados' (auto como foto). Causas: prompts con 'auto fijo/locked/stays sharp', prompts de ~2.000 caracteres con la velocidad al final (Wan corta en ~800), imágenes iniciales nítidas (parten del reposo), km/h en vez de verbos visuales, escape sin humo ni squat. Regla nueva: imagen inicial ya con barrido + prompt < 800 caracteres que parte con acción y cámara; probar UNO POR UNO.
- **Imágenes RIG SHOT 1/10 s (18-dic, más velocidad, desde originales):** capó `be25123c-5131-46ef-8e3c-486ad4e88ae1` · parrilla `65668520-eedb-4bab-afa5-14d8960a8f56` · rueda trasera `cc8c439c-3c22-44da-bfdf-14699efba2f4` · escape `d6c4c798-eb29-4bf1-b5ec-51ea2e137781` · tapabarro `93fd37f1-bad7-4dba-a900-0e765a0f944f` · cola Porsche `d22a9a61-2976-4fb8-8711-ae72bf81c084` (las de 1/50 s quedaron lentas).
- **Llanta estilo Porsche (cámara montada en el auto, detrás de la rueda trasera derecha, 40 cm, 107°):** encuadre 3D `maquetas/montaje/encuadre_llanta_montada.png` (media `82a48b85-628b-4e78-ab96-d56cd956872b`) → imagen `8842a9bb-d86f-4f8a-938c-f60300915107` → rueda agrandada `dc77d1be-a9d5-4190-b1d9-1359a7831db9`. **v3 (cámara 45 cm afuera, cara de la llanta):** encuadre `maquetas/montaje/encuadre_llanta_montada_v3.png` (media `e4584611-979b-4a9d-956b-fed1ff91ddb4`) → imagen `4daf465a-2730-410a-9214-688e06ac91a4` → video `284b5cf2-bf1e-4753-9f44-7ee7f43cb292` (Gabo: termina rápido, el final sirve) → video 3 s con push-in `cc1da46e-0afc-47be-9829-6140e3532e1d`. Prueba anterior (cámara en otro auto) video `d3cb392f-f68d-4cc8-8eed-1477df484375`.
- Saldo ≈ 77,2 cr.

## Quién y qué
- Gabo (Chile) arma con Luca un estudio de contenido con IA. Herramienta: **Higgsfield** (MCP). Hablar en español de Chile, simple y directo. "Fixfield" = Higgsfield.
- Pieza: video cinematográfico de ~12 s, **16:9**, del **auto propio de Gabo**. Meta: calidad de marca ("cuando nos contrate una marca de autos"). **Tiene que estar hecho CON IA**, no con su video real.
- Auto: **Toyota GR Yaris MK2 2024 (facelift) GR-FOUR**.
  - Wrap **gris mate** (brillo satinado suave). Techo de **carbono forjado**. Espejos de carbono.
  - Llantas **forjadas bronce de 10 rayos** (pares), calipers **rojos con logo GR**, neumáticos **Yokohama Advan Neova**.
  - Colas de escape: **acero inoxidable con hollín** (se ven oscuras por uso; NO son negras). Una cola redonda por lado.
  - Patente real VG·GZ·58 → en la pieza se reemplaza por una **placa blanca "GR"** (estilo Toyota Gazoo Racing, ver foto de prensa IMG_1384).
  - Medidas reales: largo 3,99 · ancho 1,81 · alto 1,46 m · entre ejes 2,56 m · ruedas Ø 0,64 m · trocha ±0,765 m · voladizo trasero 0,65 m · delantero 0,785 m. Colas: Ø ~11 cm, a 27 cm del suelo, ~62 cm del eje central.
- Lugar: **Autódromo Interlomas**. Pits = garaje con cerchas metálicas, carros de herramientas rojos, piso de concreto, puerta abierta hacia la pista con cerros verdes; sol bajo cálido entrando por la puerta.

## La IA tiende a dibujar el GR Yaris MK1 (2020). Señales de que se fue a MK1
Emblema Toyota en el portalón · insignia "GR YARIS" duplicada · luz central en el difusor · frente redondeado · toma de aire inventada DETRÁS de la rueda delantera · look de caricatura/CGI.
El MK2 real: barra de luz trasera roja continua; "GR-FOUR" (izq.) y "GR YARIS" (der.) en el portalón; intercooler grande con malla de panal y "GR-FOUR" al frente; **aletas solo en el parachoques delantero, DELANTE de la rueda**; difusor negro brillante con malla de panal entre las colas.

## Reglas de Gabo (OBLIGATORIAS)
1. **Siempre mostrar el prompt + costo exacto antes de generar.** Nada se genera sin "dale"/"ok".
2. Revisar los skills del repo antes de escribir prompts.
3. Realismo profesional. **Medidas reales** (metros/cm), nunca "más cerca".
4. **Sin motion blur añadido, sin transiciones, cortes secos.**
5. Video: **solo Happy Wan** (Seedance es muy caro).
6. **Gabo es el director**: si corrige geometría, distancia o luz, se sigue tal cual.
7. **Modo ahorro (desde el 15-dic):** Claude prepara prompt + imágenes de referencia; Gabo genera en la web de Higgsfield. Claude genera solo si Gabo lo pide.
8. Planos de detalle: cámara a **menos de 1 m** del detalle (Gabo pidió 0,9 m para la rueda y para el escape).

## Lección central (lo que más costó aprender)
**El realismo viene de píxeles reales.**
- Lo que funciona: editar fotos/cuadros reales del auto cambiando solo fondo y luz (P1c, 1A) o usar recortes reales (1B); o generar con Nano Banana 3 usando como referencias **la escena aprobada + la foto real del auto del mismo lado + block map geométrico al final** (toma 2 escape: salió como foto).
- Lo que falla: pedirle al modelo un ángulo nuevo del auto "desde cero" → se va a MK1 y queda plástico/caricatura. Mapas de bloqueo dibujados por IA (Nano Banana) NO mueven la cámara: copian el encuadre y giran el auto. **El block map se renderiza con código** (ver `blocking/render_blockmap.js`).
- Recortes de estudio sueltos (estilo Porsche) fueron rechazados: no son una escena, no tienen calidad de marca.

## Storyboard (~12 s, cortes secos)
| Toma | Qué | Estado |
|---|---|---|
| 1A | Foco delantero derecho + borde del capó. Cámara a 1 m, a la altura del foco, dolly lateral 10–15 cm; franja de sol cruza el borde del capó | ✅ imagen `4ccc298c` (desde recorte `5e6a7cf9`), video `bfec428d` (bien: foco intacto, franja de sol) |
| 1B | Rueda delantera derecha, diagonal 45°, a 0,9 m, cámara 0,38 m de alto, trompa casi afuera | Imagen = recorte real 16:9 `54f4dc27` (rueda_real_16x9_IMG_1299.jpg). **Video pendiente** (push-in lento, 3 s) |
| 1C | 3/4 trasero en pits: se enciende la barra de luz y el motor | ✅ video `a66a965b` (Gabo: "está bien, se enciende, suena, se ve el humo"; sonido no es el real → se edita) |
| 2 | Escape en pits recién encendido: humo + acelerada con la carrocería meciéndose | ✅ Imagen `dfe305d0`. ✅ **Video v2 APROBADO `1b8697c9-508c-4934-9442-426784970ff4`** (15-dic 17:02; prompt "con movimiento" de `prompts/toma2_escape.md`). v1 `58c9e864` tenía humo pero el auto no se movía |
| 3 | Pista: rueda trasera en curva derecha | Pendiente. Decidir: rueda izq. sobre piano azul/blanco vs rueda der. sin tocar. Placa curva: Element `9c0d6e4c` (upscale `2fb67d63`) |
| 4 | Pista: el auto pasa sobre una cámara a ras de suelo | Pendiente. **Falta foto real a ras de suelo** (celular en el piso mirando bajo el parachoques) |
Después: upscales, montaje, color parejo, **sonido real del motor desde los videos de Gabo**.

## Método que funciona (pipeline por toma)
1. **Block map geométrico** con el mundo de abajo (código en `blocking/`), cámara con medidas reales → Gabo lo aprueba (es gratis).
2. **Imagen** Nano Banana 3 (`nano_banana_3`, 2k, 16:9, **0,75 cr**). Referencias EN ORDEN: (1) escena aprobada (P1c), (2) foto real del auto del mismo lado, (3) block map AL FINAL como "position reference only" (sin nombrar su estilo de dibujo).
3. **Video** Happy Wan (`happy_wan`, start image = imagen aprobada, 3 s, 720p, 16:9, audio, **6 cr**) con la estructura del skill: START FRAME / STYLE, CAMERA AND CONTINUITY / ACTION TIMING / AUDIO / HOLD FOR THE FULL TIMELINE.
4. Revisar cuadro a cuadro (contacto de 6 cuadros) antes de mostrar.

## Mundo del block map (garaje de pits)
- Ejes: x = ancho, y = fondo (hacia la puerta), z = alto. Garaje 7 × 11 m, alto 4,2 m. Puerta en y = 11, de x = 2,6 a 6,4 m, alto 3,3 m.
- Auto recto hacia la puerta (th = 0). Centro del parachoques trasero en (3,2 ; 6,9). Trompa en el umbral (y ≈ 10,9).
- Coordenadas del auto: `CP(l, s, z)` con l = metros desde la cola hacia adelante, s = lateral (+ = lado derecho), z = alto.
- **Cámara 1B** (aprobada, `63aeebd8`): 0,9 m de la rueda delantera derecha (l = 3,21), 45° atrás-afuera, h = 0,38 m, yaw 17°, fov 80°, horizonte a 0,47·H.
- **Cámara escape** (aprobada, `1a6b3141`): 0,9 m de la cola derecha (l = −0,04 ; s = +0,62 ; z = 0,27), 45° atrás-afuera → cámara en (4,456 ; 6,224 ; 0,40), mira a 118°, fov 60°.

## IDs Higgsfield (cuenta `user_3MJAAH8htOjy7XpdkQkaG4ZDfOZ`)
URLs públicas: resultados `https://d8j0ntlcm91z4.cloudfront.net/user_3MJAAH8htOjy7XpdkQkaG4ZDfOZ/hf_<fecha>_<hora>_<jobid>...`; subidas `https://d2ol7oe51mr4n9.cloudfront.net/user_3MJAAH8htOjy7XpdkQkaG4ZDfOZ/<media_id>.<ext>`.

**Auto**
- Element "GR Yaris": `8cc6a04d-842b-4011-b75d-8ff52bd5de26` (hoja 4K `543b2ffe` aprobada + 5 vistas limpias + rueda `bcfc1726`).
- Vistas limpias de estudio (de fotos reales): perfil `788b2baf-faeb-47fa-b34d-82b39b847d26`, frente `1c88d6d5-db45-4929-accd-d4eabe995c56`, trasera `bac29b22-1d27-467d-a8ce-8af9530c2ebc`, 3/4 delantero `e80451cd-8450-4d5e-9259-f5cf4e2f7697`, 3/4 trasero `f0b1321e`.
- Fotos reales subidas (media_input): IMG_1300 `b0089579-9a67-419d-8e50-7f59f015b62b` (3/4 del. der.), 1301 `6103934e-69b2-443b-9e63-af60502be366` (perfil der.), 1302 `c7ea650d-87ce-4dee-b6ec-02508e578d4f`, 1303 `998721c5-b247-417c-8725-bebf868c933c` (3/4 tras. der.), 1304 `bfad569e-e2ec-4b49-96f5-ea9ca843e3c1` (trasera), 1305 `36a0328c-0964-410a-b2e3-8a5201327492` (3/4 tras. izq.), 1306 `1861a02e-7846-426c-aa1b-0d1ee4450000` (perfil izq.), 1307 `f332d94a-dadd-413e-809c-2ece879e2d9b` (rueda del. izq. de cerca), 1308 `bcfc1726-571f-44e8-8e27-1057cbf2fe43` (rueda), 1309 `9d010976-98ab-4881-ab90-350f7971af62` (esquina del. izq.), 1310 `caa922cd-5143-4ba9-a223-324cc53c881c` (3/4 del. izq. alto), 1311 `4d8b5c7b-5320-4e18-adca-c0d205558644` (frente). Copias en `fotos_auto/`.
- Cuadros reales de sus videos (4K 60 fps vertical): escape `c03bb78b-b026-4ff7-9023-34e2eaef9bd1` (IMG_1297), foco `d83acc36-ee8f-43c3-8762-2522e9a06b59` (IMG_1293), rueda `97dbd035-1ff0-43d7-a13b-fa79ab161122` (IMG_1299), trasera der. `f53819ab-a86c-4630-890b-5519d5ddb04b` (IMG_1298).

**Escenarios**
- Pits: placa L1 `3fdc28eb`, contraplano L1b `d1d07bbb`, Element `96b4bce7`. Block map pits v2 (trazado) `544e4c7a-6a2e-47b7-b483-34b915a49e8b`.
- **P1c (master de pits, aprobado: "se ve una foto real")**: job `d1eb7ebd` · subida `e81bab06-697e-4d79-a8a8-3128a9fc39f3`. Es también el start de la 1C.
- Recta: Element `96844167` (job `873df9a6`). Curva: Element `9c0d6e4c` (upscale `2fb67d63`). Curva real IMG_1378 `51479e4c-51d9-4f4d-be8e-7361b0fe651c`.
- Prensa (OTRO auto: pintura brillante, llantas negras, colas cromadas → **nunca como referencia del auto**; solo lugar y placa GR): IMG_1384 placa GR `e1fd732c-1a07-4d7c-8233-c271513a1653`, IMG_1381 `61c1d7fe-9e3d-44ef-ad17-ab6f04f77f13`, IMG_1382 `8d328e92-c8b8-4021-ad89-1ea0fd605ca7`.

**Tomas**
- 1A imagen `4ccc298c` · recorte `5e6a7cf9-1923-4046-acb6-cf8f01b19775` · video `bfec428d-0530-45eb-90f3-5150afd3e982`.
- 1B recorte real `54f4dc27-a303-457b-97a5-a79aab15641c` · block map geométrico `63aeebd8-f238-43d6-8793-babb4a1df005` (diagonal generada `f7581eaa` quedó "caricaturesca": descartada).
- 1C video `a66a965b-19f1-4989-956e-185cfd6ed6c1`. (Video `05fa058a` con corte a un foco inventado: descartado.)
- 2 escape: block map 90 cm `1a6b3141-3a1b-45d6-92eb-aa85b1951bec` (Element `9cf177e5-dd22-48e0-9012-ef93ed1da7c0`), amplio `c912c30d-5d68-4168-8693-57d98d0eceef`, zoom `94601229-6980-47d7-aed7-b8054073bfa1` · imagen `dfe305d0-0370-4a10-9a68-1c5ee4a511ec` (copia en `imagenes_clave/`) · video v1 `58c9e864-b7c6-40d6-9450-e23b82e99012` · **video v2 APROBADO `1b8697c9-508c-4934-9442-426784970ff4`**: https://d8j0ntlcm91z4.cloudfront.net/user_3MJAAH8htOjy7XpdkQkaG4ZDfOZ/hf_20261215_200207_1b8697c9-508c-4934-9442-426784970ff4.mp4

**Otros**
- Doc de preproducción (Claude Docs): artifact `fed405c9-873f-47e4-be99-2a567ea121a0` (rev 66).
- Saldo aprox. **326 cr** (15-dic 15:20).
- 3D por IA cotizado: Hunyuan3D v3 con 4 vistas = **19 cr** (sin PBR, 100k caras) / 23 cr (PBR, 300k). Plan: frente 1311 + perfil der. 1301 + trasera 1304 + perfil izq. 1306 (limpiar fondo 0,75 cr). Pendiente de OK.

## Trucos técnicos (ahorran horas)
- El sandbox de Claude **no llega** al CDN ni al host de subida de Higgsfield. Usar el **navegador integrado** del desktop: dibujar en canvas → `canvas.toBlob` → `fetch(upload_url, {method:'PUT', headers:{'Content-Type':'image/png','If-None-Match':'*'}})` → `media_confirm`.
- **Lo que se sube por MCP NO aparece en "Uploads" de la web de Higgsfield.** Opciones: crear un Element con esa media (sí aparece), darle a Gabo el link directo del CDN, o generar por MCP (los resultados sí aparecen en su historial).
- Happy Wan: start_image/end_image **no** se combinan con referencias. Los fallos genéricos se **reembolsan solos** (verificado). No relanzar mientras un job sigue "in progress" (cobra otra vez).
- El visor del navegador integrado estira la imagen 1,33× en vertical: para revisar un canvas 800×450 usar zoom de la región [0,0,800,600].
- El sandbox no tiene red hacia Higgsfield; el `device_bash` del Mac tampoco.

## Para el modelo 3D (camino de calidad de marca)
- Gabo NO quiere comprar el modelo (CGTrader USD 34,90). Opciones gratis: **Scaniverse** (escaneo en vivo caminando alrededor del auto; exporta OBJ/FBX/GLB/USDZ) cuando esté con el auto y sin sol directo; KIRI free (subir fotos del carrete es Pro).
- Blender local en su MacBook Air (Apple Silicon). Para conectar Claude con Blender: instalar el MCP "Higgsfield use Blender" (`fnf-blender-mcp@latest`) desde **Claude Desktop → Code → Local** (no desde el chat). Alternativa: Claude escribe scripts bpy y Gabo los corre en la pestaña Scripting.

## Siguiente paso inmediato
1. Video de la **1B** (rueda real, push-in lento).
2. Decidir toma 3 y conseguir foto a ras de suelo para la 4 (usar el mismo método que la toma 2: block map por código → Nano Banana 3 con escena + foto real + mapa → Happy Wan).
3. Montaje de la escena A (1A → 1B → 1C → 2) con el sonido real del motor.
- **Escape PRO (18-dic):** render brazo media `be2b5c21-5828-4045-8397-045236971572` → imagen NB3 `0f6a9008-9131-4c88-89ca-0edd9ffc857d` (ambas ruedas barridas, humo). Saldo ≈76,45 cr.
- **Escape PRO v2 (18-dic, solo escapes, opción B dos colas):** render media `94678d5d-e38c-4566-91dd-af1579898c21` → imagen NB3 `6d038f02-ac30-4e58-84c5-5407ddfbae98`. (v1 0f6a9008 descartada: se veían ruedas). Saldo ≈75,7 cr.
- **Regla Gabo (18-dic):** SIEMPRE trabajar desde el modelo 3D a escala real (block map → NB3). Modelo corregido `/home/claude/gr/modelo3d/car_fix.bin`: difusor negro brillante y colas oscuras con hollín; calibrado contra IMG_1304 (franja, reflectores y colas < 2 cm).
- **Escape piso (block map):** cámara 8 cm del suelo, 1 m detrás del parachoques, centrada, mira a (1.97, 0.27, 0), fov 78 → `maquetas/montaje/encuadre_escape_piso.png`.
- **Escape a ras de piso (18-dic):** render media `78efc515-445c-488d-be86-68256c90baed`, IMG_1304 media `62178639-be11-44e9-9a62-684728f1c981` → imagen NB3 `3754b195-894c-4410-861c-406c13f07d18`. Saldo ≈74,95 cr.
- **Video escape a ras de piso (18-dic, 3 s 720p):** `05f4eba9-c3c3-46db-b44c-3c54d85777e2` (desde imagen 3754b195). QA cuadro a cuadro: auto recto, piso corriendo fuerte, humo de 0,5 a 2,5 s, placa y parachoques estables; zoom casi no se nota. QA posible ahora con sandbox_exec de Higgsfield (descarga CDN + image_paths). Saldo ≈68,95 cr.
- **Escape v3 3/4 (18-dic):** render inicio media `4350954e-ff3a-4ec8-9a5b-46d5f961d99b` → imagen inicial NB3 `d36f3d24-f43c-4209-b51a-91e69befb8e3` (sin revisar: sandbox Higgsfield caído). Render final en `maquetas/montaje/encuadre_escape_34_fin.png`. Saldo ≈68,2 cr.
- **Escape v3 imagen inicial v2 (18-dic):** `a8b4c0aa-782b-4366-a49b-26bfb144eb91` (rehecha con 1/30 s y d36f3d24 como referencia de look). Calza con bordes 3D; más real; asfalto barrido; rueda solo medio barrida. Saldo ≈67,45 cr.
- **Escape v3 imagen final (18-dic):** render fin media `e5f9b4cb-86bf-418e-bd0e-880878d3599d` → NB3 `2dbf027f-ac3b-438a-9a61-2b2529062d97` (desde a8b4c0aa). Consistente con la inicial y calza con el 3D final. Saldo ≈66,7 cr.
- **Video escape v3 (18-dic, 2 s 720p, inicio+fin):** `40d4a07e-e157-483d-ad9a-59851c7af3b6`. QA: cámara se acerca y gira (inicio/fin forzado funciona), auto estable, asfalto corre, tirón ~0,95 s, humo leve bajo la cola 1,0–1,3 s, rueda poco barrida. Mejor tramo 0,5–1,5 s. Método nuevo por toma: inicio 0,75 + fin 0,75 + video 2 s 4 = 5,5 cr. Saldo ≈62,7 cr (meta Gabo: dejar ~40).
- **Video escape v4 (18-dic, 4 s, solo inicio, prompt vibración):** `81b8f296-d8d4-4b3e-813b-e4eb9562e784`. QA medido: CERO vibración (desplazamiento del auto 0 px en los 96 cuadros), auto quieto, piso se frena (cambio por cuadro 9 → 3,5). Happy Wan ignora 'shake/vibration/bounce'. Propuesta: arreglar en post gratis (acelerar 0–2 s ×2 + vibración de suspensión). Saldo ≈54,7 cr.
- **Edición gratis escape (18-dic):** v4 tramo 2,0–4,0 s acelerado ×2 con mezcla de cuadros + vibración de suspensión (rebote 2 Hz, tiritón 17–27 Hz, 2 baches) → media `8b65b416-60bf-4792-96c8-5aa764e8b1a8` (escape_1s_rapido_vibracion.mp4, 1 s). Medido: el auto se mueve 1–2 px/cuadro a 320 px. Corrección: el piso NO se frenaba, al final va más rápido (más barrido = menos diferencia por cuadro). LECCIÓN: Wan siempre parte desde reposo y acelera → generar 3–4 s y usar el final, acelerar y vibrar en edición. Saldo ≈54,7 cr.
- **Ediciones gratis finales (18-dic):** escape_1s_real \`ad128d52-4777-4bb8-8b1d-bad91ce2831e\` (v4 2–4 s ×2), llanta_1s_real \`01066343-eada-4378-9d8e-0e4b38877cb3\` (cc1da46e 1,5–3 s ×1,5), llanta_comparacion \`6c4009c8-6f67-4789-8dc1-f1cea9cf211e\`. Receta en sandbox Higgsfield /home/user/esc/edit.sh: mezcla de cuadros + aceleración, vibración (rebote 2,2 Hz, tiritón 17–27 Hz, baches 0,30 y 0,72 s), gradación polvorienta suave (contraste 1,04, sat 0,9, cálido), capa de polvo softlight 15 %, grano 7, viñeta PI/7.
- **Estrategia 2 tomas finales:** cámaras que miran HACIA ADELANTE con la pista corriendo (como la llanta): (1) alerón mirando por sobre el techo de carbono, (2) cola tipo Porsche en esquina trasera mirando a lo largo del costado. 3D → NB3 con polvo → Wan 3 s → usar el final → edición gratis. 6,75 cr c/u → saldo final ≈41.
- **Alerón mirando atrás (18-dic):** render media `fdc71e36-daad-465d-90cf-340284d73c29` → NB3 `01e27093-4089-4052-97b0-2db2da8f3029`. Calza perfecto con bordes 3D; techo de carbono abajo, alerón gris, piano azul/amarillo. Tapabarro descartado por Gabo (muy parecido a la llanta). Reemplazo propuesto: cola Porsche rig `d22a9a61-2976-4fb8-8711-ae72bf81c084` (sin imagen nueva). Saldo ≈53,95 cr.
- **Alerón v2 (18-dic):** render media `eee0bacb-b800-496d-bbae-8c596080543f`, recortes reales alerón `3f3e2287-5cfe-4613-a707-54c7e7d093d9` (IMG_1305) y `4f4f0b8e-a8d3-4e3f-ba19-8f5cdb9b1051` (IMG_1303) → NB3 `7175518b-84f9-4375-afab-b2264579dbe8`. Alerón reconocible (hoja delgada, puntas a los pilares, aleta de tiburón, techo carbono); calza con 3D. Saldo ≈53,2 cr.
- **Techo completo mirando atrás (18-dic):** render media `b1fb7b7e-160e-4e04-93f0-fa3298c96986`, IMG_1300 media `f2349471-378d-4d3a-a2b4-a6e6e5e9ea84` → NB3 `6b8a58b6-4079-491e-9e66-b361a90ae5ac`. Techo carbono completo, aleta, alerón solo borde gris (sin franja negra); calza con 3D. Saldo ≈52,45 cr.
- **Video techo (18-dic, 4 s):** `7d563368-d482-4b1b-8ba2-6000c0ee1983`. Flujo óptico más alto 0,5–2,0 s; el piano se desvanece ~1,5 s y vuelve. Ediciones: techo_1s_real `6ec87bcc-61b2-49f5-8024-388f21f93319` (0,5–2,0 ×1,5) y techo_1s_real_B `5908dbac-f3d2-4611-ac89-9e548a235c48` (0,4–1,6 ×1,2). Saldo ≈44,45 cr. Pendiente decidir cola Porsche (6 cr → ~38,5).
- **Techo en reversa → corregido gratis (18-dic):** flujo óptico radial confirmó que la pista venía HACIA la cámara (+2,3 a +4,7) = parecía reversa. Wan asume cámara mirando adelante aunque el prompt diga 'away'. Arreglo: invertir el video (audio original hacia adelante) y editar el tramo rápido → techo_1s_adelante `bdcf8a05-dc03-4b74-a42c-c5dc74a868c3` (radial −2,5 = se aleja). LECCIÓN: tomas mirando hacia atrás → invertir en edición; techo_1s_real y _B quedan descartadas.
- **Dron A pasada (18-dic):** renders \`3d17e773-c201-4c0d-b174-95348ae69874\` (inicio) / \`007fb1f9-e653-456a-bccb-b1ad4ca32c4d\` (fin); IMG_1301 \`f353e582-271d-45bf-b4a8-b16ae2df3c23\`, IMG_1307 \`4605d436-471c-433a-aafb-9da90b8343f8\`. Imágenes NB3: entra \`63aba169-dff8-4fed-8d69-d21f82d23514\`, sale \`c9829c45-6689-4ea3-815b-619fa88837b6\`. Video 2 s inicio+fin \`e6137226-7c90-41db-84f5-2baf5379141b\`: cámara quieta, auto cruza; parte lento 0–0,6 s, rápido 0,65–1,45 s, se frena 1,45–1,75. Edición dron_pasada_real \`d2ff1f6a-8904-4d02-8cb9-a9f2a46ac354\` (0,62–1,46 ×1,4 = 0,6 s, mezcla 3 cuadros, misma gradación). Saldo ≈38,95 cr.
- **Siguiente (pedido Gabo):** recrear tomas del GR blanco (Zero Offset) en la pista. Encuadres 3D en maquetas/montaje/encuadre_grblanco_w1b/w2/w3b/w4/w5.png.
- **Dron A descartado por Gabo (18-dic):** auto lento (~12 km/h), no cruza la pantalla, sin sensación de velocidad. Errores: inicio/fin con el auto medio adentro y medio afuera = 6 m en 2 s; auto muy grande en cuadro; Wan arranca quieto y se frena; recorte dejó solo 0,6 s.
- **GR blanco EXACTO (18-dic):** cámara calculada por puntos (ruedas, emblema, foco, espejo, focos traseros) con solvePnP sobre los cuadros de la referencia (ScreenRecording 6.9 / 12.0 / 13.2 s, recorte 0,110–1170,2190, 9:16). Resultado: toma 1 ojo (−14.9,0.24,15.42) fov 12.6 (error 5 px); toma 4 ojo (6.44,0.17,−3.85) fov 30.6 (IoU 0.92); toma 5 ojo (−17.47,0.93,0.38) fov 18.3. Puesto en la recta de Interlomas girando auto+cámara (yaw en grados del renderer): encuadre_grb_exacto_6_9/12_0/13_2.png. Pendiente calcular tomas 2 (esquina delantera) y 3 (rueda a ras de piso). Scripts en /home/claude/gr/grb (pnp.py, ov.py, place.py).
- **GR blanco: las 5 calculadas (18-dic noche):** 2 esquina delantera ojo (−3.36,0.42,0.12) fov 24.6 (con horizonte); 3 rueda trasera desde el costado ojo (0.68,0.40,−1.02) fov 74.9 (puntos por ray-cast en el 3D); 5 corregida a altura de patente: ojo (−21.81,0.42,0.50) fov 14.4. Puestas en Interlomas con yaw (IoU 1.0 vs cámara original). Archivos encuadre_grb_exacto_*.png + cam_*.json/place_*.json en maquetas/montaje. Movimiento de las tomas de referencia: deslizamiento horizontal lento (como la toma del asiento). Dron: probar Seedance cuando haya más créditos.
- **GR blanco: 5 imágenes NB3 9:16 (19-dic madrugada):** 1 \`bb9b4fec-3432-4f9c-9dbf-55f290732ef9\`, 2 \`796e5e7f-2d2e-4f67-8870-472a1eb3d291\`, 3 \`532e74dc-7e49-4738-86f6-1d33ccf90048\`, 4 \`d63e1c22-66dd-4921-bbd1-ada27de1a5d0\`, 5 \`7eee05b5-8951-4ce3-99d9-3390b9968342\` (primer intento dbe75ea5 falló, reembolsado). Renders: 66f3f750 / 98fe11f5 / ab3f4e3e / 47671dc4 / 1fcefbaa. IMG_1309 \`f446b0a0-31c3-45e1-b8de-8fb2fcbfca54\`, IMG_1311 \`da5f1cb8-e95b-41eb-8825-1e14316e5a65\`, IMG_1305 \`ed91d1f6-4c00-4396-99ef-1739ac7b2574\`. Las 5 calzan con los bordes 3D. Cielo salió azul suave (no nublado como la referencia) → corregir en edición gratis si Gabo quiere. Movimiento para videos: travelling lateral (slider/truck). Saldo ≈35,2 cr.
- **GR blanco HORIZONTAL 16:9 (Gabo: todo va horizontal; ambiente más verde; llanta un poco más clara/dorada):** encuadres `maquetas/montaje/encuadre_grb_h_*.png` = misma cámara y lente que la vertical girada (HFOV nuevo = VFOV vertical), salvo toma 2 abierta a 56° para que entre foco+labio. Renders importados: 51483b70 / 8459d3ec / c2aa897e / a73af507 / 228ef1a4. Imágenes NB3 16:9: 1 `7909e001-35cc-4792-9ead-e8b826c64535`, 2 `18bfcfa3-68f9-4112-95d9-ee5060cea2fb`, 3 `167833f0-8d2e-4a8b-b303-dfed54e22bf9`, 4 `01706439-450d-4f84-9466-c57703e8cd90`, 5 `af270224-edac-4e71-8016-1009ae2a5630`. Las 5 calzan con los bordes 3D. Toma 5 quedó con menos árboles que las otras. Saldo 31,39 cr. Próximo: videos Happy Wan 2 s 16:9 travelling lateral (4 cr c/u).
