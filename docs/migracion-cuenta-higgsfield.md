# Migrar un proyecto a otra cuenta de Higgsfield

Checklist probado el 10 y 11 de noviembre de 2026 al pasar "Urban Gear · Tokyo Night (Gabo)" a la cuenta nueva (gabooevolution), y de nuevo el 15-nov al pasar el anuncio Sora a una tercera cuenta.

## Antes de cambiar la conexión del MCP
Cuando el conector se reconecta con otra cuenta, Claude deja de ver la anterior. Antes del cambio hay que tener esto:

1. **Inventario.** `list_project_assets` paginado hasta has_more=false, anotando la carpeta de cada item. `list_folders` por cada nivel para guardar la estructura.
2. **URLs de jobs.** `jobs_wait` con timeout 0, de a 12 IDs, devuelve result_url.
   - Jobs: `d8j0ntlcm91z4.cloudfront.net/<user>/hf_<fecha>_<hora>_<jobid>.<ext>`. La fecha y hora son el created_at en UTC truncado a segundos, así que la URL se puede armar sin consultar (video → mp4, imagen → png).
   - Subidas (media_input / video_input): `d2ol7oe51mr4n9.cloudfront.net/<user>/<id>.<ext>`. Probar con png o mp4.
   - **Estas URLs son públicas y siguen funcionando después del cambio de cuenta.** Guardar la lista completa es lo más importante.
3. **Elements.** `show_reference_elements list size=100`. La URL viene como `_min.webp`; quitando el sufijo y usando `.png` se obtiene la resolución completa. Guardar nombre, categoría y descripción.
4. **Soul ID.** No se exporta. Antes del cambio, generar con el mismo Soul ID unas 18 fotos variadas (ángulos, luces y expresiones; 0,12 cr cada una) y revisar que la cara no se desvíe. También recortar logos de otras marcas.
5. **Prompts.** `get_project_asset_prompt` funciona de a uno y cada prompt pesa unos 3k caracteres. No conviene bajarlos: siguen visibles en la cuenta vieja desde la web.
6. **Respaldo para el usuario.** Zips sin compresión, en partes de menos de 260 MB, con un LEEME y un manifiesto CSV.
   - No incluir el doc interno de errores ni scripts con URLs firmadas de subida (traen tokens temporales).
7. **Generaciones sin proyecto.** `list_project_assets` solo ve lo que está en un proyecto. Lo generado sin `folder_id` no aparece; hay que respaldarlo desde los archivos locales.

## Cambio de cuenta (lo hace el usuario)
1. En higgsfield.ai, cerrar sesión y entrar con la cuenta nueva **en el navegador predeterminado**. Si no, el conector vuelve a entrar con la cuenta vieja o con otra.
2. En Claude: Personalizar → Conectores → Higgsfield → Desconectar → Conectar.
3. No hacerlo desde el navegador interno de Gmail en el celular: falla la verificación de Claude.
4. Verificar con `balance` y `list_workspaces` que aparezcan el plan y los créditos correctos.

## Después de reconectar (método rápido)
1. Crear el proyecto y las carpetas con los mismos nombres.
2. **`media_import_url` con las URLs viejas.** Una llamada por archivo; videos y PNG de hasta 50 MB. No hace falta subir desde el contenedor. Las imágenes quedan como media_input y los videos como video_input.
3. `attach_project_asset` a cada carpeta (type media_input o video_input). Se pueden mandar unas 10 a 20 llamadas en paralelo.
4. Recrear los Elements con el media importado, usando el mismo nombre y descripción.
   - Basta pasar `{id: media_id nuevo, url: cualquier URL https de la imagen}`: el servidor reescribe la URL a la cuenta nueva.
   - La URL del media importado queda como `d2ol7oe51mr4n9.cloudfront.net/<user_nuevo>/<media_id>.png`.
5. Reentrenar el Soul ID con los media importados: `show_characters action=train`, entre 5 y 20 imágenes, 25 cr, unos 10 minutos.
6. `media_upload` con presigned URL solo para archivos locales que no estén en el CDN, como recortes o cortes propios. La respuesta trae URLs muy largas, así que se usa poco.

**Choque de nombres:** el Soul ID aparece también como Element. Si se crea un Element con el mismo nombre, Higgsfield le agrega "-1".

**Tiempo real (15-nov):** importar 111 archivos, recrear 38 Elements y ordenar en carpetas tomó unos 15 minutos.

## Cuenta gabooevolution (segunda cuenta)
- Plan **Plus**. Al 15-nov quedaban 6,7 créditos.
- user CDN: `user_3F6R186bFpLj47NywYcwIyoYhah`
- Workspace: `9c63fefb-ecc4-453f-bccb-596e2e29d8df`
- Proyecto "Urban Gear · Tokyo Night (Gabo)": `b44d3a23-6b6b-4876-9515-7250132289c8`
- Proyecto "New project" `21f2dfb3-3e9e-40af-9c67-849113098885`, carpeta "Getting Started" `ea5c594e-4850-492b-9039-c3f99a247074`: ahí está todo el anuncio Sora (CS4 y fotos de partida, 14-15 nov).

| Carpeta (Urban Gear) | ID |
|---|---|
| Carpeta de trabajo | `3fe35d18-02d6-4773-840a-7d245176b8a6` |
| A · Ponerse la zapatilla | `84c299c2-4145-4666-9e42-cbd73fd924c6` |
| A1 · Caja (unboxing) | `89a08d05-538a-47e2-bc18-07bb48898f4f` |
| B · Ascensor baja | `40cd191f-3fa9-4168-b0e3-fe9cdbcc39ce` |
| C · Calle Tokyo | `8a4f9aeb-8017-4658-882f-99c87ff310b9` |
| D · Ascensor sube (final) | `4297d8c5-8c2e-4c92-843f-a7567e63376e` |
| Frames y assets | `ad86d365-84a4-4124-8b15-9230829b9f3a` |
| Pruebas descartadas | `a4e345a1-7e41-423f-8a1d-81d6f47efada` |
| Soul ID hero2 · fotos | `46e824ba-7900-451e-9d91-926f49b9ae5f` |
| Elements · imágenes | `7f3b4485-7cd4-490b-92a4-65c9dad90ff7` |
| Trabajo local (cortes) | `555993b2-de62-4419-b89f-893d721b1b3a` |

- **Soul ID hero2-oficial** (soul_2): `b9fca7bc-f045-47f8-bd74-c0ee97bcaa7c`. Entrenado con 19 fotos.
- **Elements:** 38 al 15-nov.
  - Además de los 21 de la primera migración, se crearon genkan_v2, genkan_puerta, genkan_limpio, genkan_estante, genkan_estanteria, genkan_entrada, genkan_rincon, rincon_unboxing, living, living_base, shoji_ref, hero2_sora, hero2_trabajo, pp1_cara, pp2_cara, pp3_cara y otro hero2-oficial.
  - **De Luca (preguntar antes de usar):** hero1-oficial, hero1-cara, hero1-v2, hero1-anuncio.

## Respaldo 2 (15-nov, antes de pasar a la tercera cuenta)
- 9 zips "Respaldo2_1..9" (1,7 GB), entregados a Gabo para guardar en su escritorio.
  - 1: video final v11, las 7 piezas en orden, LEEME y manifiesto.
  - 2: 46 generaciones de los proyectos.
  - 3: 38 Elements.
  - 4: fotos del Soul ID y trabajo local.
  - 4 a 9: trabajo local (PNG grandes como JPG q95; sin cuadros sueltos ni hojas de revisión).
- El manifiesto trae las 103 URLs públicas (jobs, Elements y fotos Soul).
- Lo anterior al 11-nov está en los zips UG_1 a UG_5 de la primera migración.

## Cuenta 3 (prueba Ultra 72 h, desde el 15-nov)
- user CDN: `user_3E3AV9gtpGWM24LZ330z7jfSlmb`
- Workspace: `5df5a45a-b5b5-4462-bad9-211a7743cfe2`
- Créditos: 10.
- Prueba ilimitada hasta el **18-nov 20:22 UTC** (17:22 hora de Chile). La renovación automática se canceló el 15-nov, pero Gabo la reactivó el 16-nov (ver "Cuenta 3 al 18-nov" más abajo).
- **Gratis en la prueba** (según `models_explore unlim=true`):
  - Seedance 2.5 (480p/720p, hasta 30 s).
  - Seedance 2.0 std (480p/720p, hasta 15 s).
  - Nano Banana Pro y 2.1 (1k/2k).
  - Seedream 5.0 Pro.
  - GPT Image 2/2.5/2.6 (1k/2k, calidad low/medium).
  - TTS y Seed Audio.
  - Se pasa `use_unlim: true` en generate_*.
- **No entra:** Cinema Studio 4.0, 1080p y entrenar Soul ID. Para ella se usa el Element hero2-oficial.
- Proyecto "Urban Gear · Anuncio Sora (Gabo)": `a7f4ae29-17bd-427b-809b-64b69fe17fc1`

| Carpeta | ID | Contenido |
|---|---|---|
| Referencias producto y fotos de partida | `29985133-f867-4ee3-af98-949183442821` | sora1, sora_sides, foto de partida del unboxing, caja grande y 7 frames del 12-nov |
| Tomas anuncio Sora (cuenta anterior) | `32b609bb-284b-4046-b5a9-5b88bd13ac21` | 33 tomas CS4 y fotos, importadas |
| Soul ID hero2 · fotos | `1a276de9-4089-4931-9234-52e5ecd92e16` | 19 fotos |
| Trabajo nuevo (prueba Seedance) | `c3b8a84d-8d16-4b2c-946f-30b3b7b4eda6` | Destino de las generaciones nuevas |
| Elements · imágenes | `e02339a0-d89b-462f-9624-01128f955889` | Vacía: los Elements viven en el panel de Elements |

- **Media clave:**
  - sora1: `6f0a63c2-cf12-4239-996f-5a4370a7481b`
  - sora_sides: `09b23982-77ca-4235-83ae-ae8cc065cfb3`
  - foto de partida del unboxing: `f5dbfc39-0f7e-481b-8f7c-0e6dddc101ba`
  - caja grande: `caac4584-c17c-45c7-b906-f7314b6406c6`
  - unboxing 8 s aprobado: `30dc0db0-b207-474e-9841-d88e8f5b7b13`
  - 5a v4: `7060c883-6b76-4b29-8160-7db037cd3670`
  - 5c v3: `bf0214c7-b1c1-4b47-a1aa-b212ed5adf0f`
- **Elements (38, recreados con el mismo nombre y descripción):**
  - hero2-oficial `98cbe5c9-9402-452e-947c-02cf512daa60`: cara de ella, antes hero2-oficial-1.
  - hero2-oficial-b `017b3121-84bc-478b-ac6e-75c965400a0b`
  - hero2_sora `0b5f627f-631e-4a63-a3c5-eff2e34dbf4a`
  - hero2_trabajo `81990743-f190-49a3-b9a2-fd3fb2f2ea03`
  - genkan_v2 `a046dba6-7b03-48be-b882-4fdaac4baf05`
  - living `741f0e9a-203b-4b3a-b0f0-21803c661ea3`
  - rincon_unboxing `f5d063ea-99fd-402a-80db-af1400a3e13d`
  - genkan_rincon `98f6e396-63b5-4b43-9c75-27a86950f555`
  - yellowug `3b6510fd-331e-4df7-8629-397f8da4b317`
  - El resto (genkan_*, living_base, shoji_ref, pp*_cara, pantalonug, fe2, amiga-ug, caja-ug, bolsa-ug, renblue, kizunaoffwhite, taiyo-ecru, tokyo_crowd, elevator, genkan, street_*, taxi) quedó con el mismo nombre.
  - De Luca (hero1-*): marcados "DE LUCA, preguntar antes de usar".
- **No importado todavía:** el proyecto Tokyo Night anterior al 11-nov (127 archivos en carpetas A–D, calle y ascensores). Está en los zips UG_1 a UG_5 y sus URLs siguen públicas, así que se importa si hace falta.

## Promociones (noviembre 2026)
- **Bono web de 7 días ilimitados:** solo en higgsfield.ai, nunca por MCP. Con Plus mensual cubre solo imágenes (Seedream 5.0 Pro y GPT Image 2.5). Seedance 2.5 entra solo con Plus anual o Ultra. Se revisa en Manage Account → Subscription → Active unlimited models.
- **Prueba de 72 h por MCP (promo Claude Fable 5.2):**
  - Generaciones ilimitadas a través del conector. $0 al activar, pero pide tarjeta. Pensada para cuentas nuevas o sin plan pagado.
  - Si no se cancela, a las 72 h se renueva sola a **Ultra**: $79 el primer mes, con 3.000 créditos.
  - Se cancela con `cancel_trial_auto_renewal` (primero sin confirm, después confirm=true con el OK explícito del usuario) o en Manage Account → Subscription. Cancelar no corta la prueba.
  - Lo que cubre se ve con `models_explore list unlim=true`, que trae la lista exacta de configuraciones gratis.

## Cuenta original
Queda viva con unos 70 créditos y todos los prompts originales.

## Cuenta 3 al 18-nov (noche): cierre
- El 16-nov Gabo reactivó la renovación automática para probar si así se quitaba la espera de 1 hora. El 18-nov no se canceló a tiempo: la prueba pasó a Ultra y el cobro de USD 79 rebotó (tarjeta sin fondos).
- Gabo canceló la suscripción en Manage Account → Subscription a las 21:54. Churnkey confirmó "Subscription cancelled. You won't be billed again".
- `balance` muestra plan **free** y 6,75 créditos. Las facturas no se ven por MCP: hay que revisar All invoices en la web. Si la de USD 79 queda "open", se pide a soporte que la anule.
- Revisado por Gabo el 18-nov a las 23:45: la factura de USD 79 quedó **Void** (anulada sola al cancelar). No debe nada.
- `cancel_trial_auto_renewal` no sirve una vez que la prueba pasó a plan pagado: responde "no active trial". Se cancela en la web.
- **Regla:** al activar una prueba, programar avisos a las 24 h, 6 h y 1 h del final, y cancelar cerca del final con el OK explícito del usuario.

## Respaldo 3 (18-nov): kit para terminar en la cuenta 4
- `UrbanGear_kit_terminar.zip` (90 MB), entregado a Gabo. Contiene:
  - Fotos aprobadas 1–8.
  - Cuadros de inicio y fin de 9b.
  - Genkan exacto del video aprobado (35 s) y genkan maestro.
  - Fotos de producto: SORA-YELLOW-1..5, sora1, sora_sides, lateral de catálogo, etiqueta, medial y puntera.
  - Escala de ella (llegada, 9 s) y referencias de ella.
  - Secuencia_casa_v13 y la llegada nE1.
  - LEEME y manifiesto.
- Las generaciones por MCP de la cuenta 3 se hicieron sin folder_id, así que no aparecen en list_project_assets. En la cuenta nueva se suben desde los archivos locales con media_upload.
- **Respaldo completo de la cuenta 3 (18-nov, 23:50):** carpeta única `Higgsfield_cuenta3_UrbanGear` (146 archivos, 664 MB), entregada en 3 zips sin compresión (`Higgsfield_cuenta3_parte1de3..3de3`).
  - Las 116 generaciones salen de `show_generations` (107; no lista las ediciones de Nano Banana 2.1), más 9 de Nano 2.1 que se agregaron a mano.
  - Más las fotos aprobadas y retocadas, las fotos de producto, las referencias y los videos aprobados.
  - Lista de URLs en el scratchpad: `cuenta3/urls.txt`.
  - No se pudo guardar directo en el Escritorio de Gabo: el permiso de carpeta lo bloqueó el modo automático.
- Después Gabo conectó la carpeta "migraciones higgs" del Escritorio y los 146 archivos quedaron ahí, verificados uno por uno.

## Cuenta 4 (19-nov): migración hecha
- Prueba Ultra activada por MCP. Ilimitado hasta el **domingo 22-nov a las 00:29 (Chile)**; después se renueva sola a USD 79 si no se cancela.
- Gabo pidió **no sacar la tarjeta**: con tarjeta, Higgsfield da prioridad de proceso. La renovación queda activa hasta cerca del final y se cancela solo con su OK explícito.
- Avisos programados: 21-nov a las 12:00, 19:00 y 23:15 (Chile).
- Proyecto "Urban Gear · Anuncio Sora (Gabo)" con carpetas:
  - 01 Fotos aprobadas y cuadros: 12 archivos.
  - 02 Producto y referencias: 15 archivos.
  - 03 Videos aprobados: 2 archivos.
  - 04 Trabajo nuevo: vacía, para lo que se genere.
- Se subieron 29 archivos esenciales con media_upload, curl PUT y media_confirm. El historial de 116 generaciones no se subió: está en el Escritorio y sus URLs públicas siguen vivas. Se importa solo si hace falta.
- **Truco:** las URLs firmadas de media_upload se sacan del log de la sesión con un script (`mig4/extract.py`) en vez de copiarlas a mano. Hay que tomar la línea `tool_result`, no la del comando.
- Datos de la cuenta 4:
  - user CDN: `user_3MJAAH8htOjy7XpdkQkaG4ZDfOZ`
  - Workspace: `45929d53-8ea2-4a37-b215-7eaf194aa2eb`
  - Proyecto: `fe5e0b07-6944-414a-92e7-5d3fac8b09e8`

| Carpeta | ID |
|---|---|
| 01 Fotos aprobadas y cuadros | `f743fdba-26fe-4417-a4e8-7b74ad7d145f` |
| 02 Producto y referencias | `7dcd60f9-307d-4afe-998c-7e0a2b8e8e85` |
| 03 Videos aprobados | `8acec055-b656-4cb9-85a2-ac31e8e24459` |
| 04 Trabajo nuevo | `0667c678-631f-413e-ac5e-59b993472861` |

- **Media clave (cuenta 4):**
  - genkan del video aprobado (35 s): `3b960acc-c2f9-441f-b096-c82ee0ffc47e`
  - 9b inicio: `cfd08d78-6420-43e0-ad0a-6caddd069a9c`
  - 9b fin: `e84b7799-db04-43ce-8dd8-16af8f58e42c`
  - escala de ella (llegada, 9 s): `ce7ee2cc-4370-4462-a608-cb5d80533784`
  - ella con la ropa actual: `77bd6156-c99b-4d65-babe-4b66ca10d7e0`
  - genkan maestra: `e1a5cad2-c7ae-4228-bf2f-97376ea85b60`
  - toma 7: `596164f6-788a-491f-a1cb-125962350cac`
  - toma 8: `27e76201-6f8d-4ab5-b132-7b4c6e96ff37`
  - Secuencia_casa_v13: `c4047864-ac29-4541-b036-4c0520d338ba`
  - sora_lateral_catalogo: `5d223a26-55ab-418d-bbcf-b429e7f4dc4c`
- Los Elements y el Soul ID no se recrearon: para las tomas que faltan se usan fotos aprobadas como referencia directa.

## Cuenta 4 al 20-nov: la fila gratis no avanza, se pasa a la cuenta de Luca
- Desde el 19-nov en la noche, toda generación gratis de la cuenta 4 queda en "waiting" por horas, con cualquier modelo (Nano 2.1, Seedream 5.0 Pro, GPT Image 2) y cualquier resolución (1K o 2k). Lo pagado sale en 2-3 min.
- Revisado: no había nada pegado (imagen, video ni audio), la renovación automática estaba activa y cambiar la tarjeta (20-nov 21:24) no lo arregló. Luca, con su prueba por MCP, saca imágenes cada ~3 min. La causa la tiene que ver soporte: support@higgsfield.ai (no tienen chat; también está el Discord).
- Quedan 1,5 créditos. La toma 8 quedó aprobada (caja y tapa separadas, job 2b108c28 pagado).
- **Respaldo (20-nov, 21:40):** carpeta `migraciones higgs/Higgsfield_cuenta4_UrbanGear` en el Escritorio de Gabo (20 archivos, 89 MB, verificados con md5):
  - 01: las 9 generaciones de la cuenta 4 y una subida.
  - 02: la toma 8 aprobada y dos versiones anteriores.
  - 03: base y máscara de la imagen A.
  - 04: referencias de ella y del genkan.
  - LEEME con lo que falta y los textos de las imágenes A y B.
  - manifiesto.csv con 45 URLs públicas para importar con media_import_url.
- Falta: imagen A (agachada, mano en los tacos), imagen B (el taco como cámara, su cara desde abajo), video A (8 → A) y video B (B → tapa → negro).
