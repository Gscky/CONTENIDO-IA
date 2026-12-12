# Costos, cotización y estándar de campañas (Higgsfield)

Actualizado: 1 dic 2026. Los números de Urban Gear salen del registro de errores y del saldo de la cuenta. Los precios por segundo se cotizaron hoy con `estimate_video_cost`. Los precios cambian seguido: antes de cotizarle a un cliente, volver a cotizar.

## 1. Cuánto costó Urban Gear Sora (Comercial v4, 1:09,5)

Se cuentan todos los intentos de cada momento que quedó en el video, incluido el "sacar de la caja" viejo, que después se reemplazó. No se cuentan las ideas descartadas (ascensor, final de los tacos, ponerse las zapatillas, pies luciéndolas, pruebas de la esquina), que suman al menos ~350 cr más.

| Bloque | Segundos | Créditos a 720p | cr por segundo final | Si todo hubiera sido 1080p |
|---|---|---|---|---|
| Casa (llegada, living, sofá, timbre, puerta, caja) | 45,7 | ~1.010 | ~22 | ~2.240 |
| Unboxing (tapa, papel, reacción, en la mano, puntera, macro, cordones) | 10,4 | ~480 | ~46 | ~860 |
| Salida | 6,0 | 77 | ~13 | ~175 |
| Calle (5 cruces) | 7,4 | 92 | ~12 | ~120 |
| **Total** | **69,5** | **~1.660** (pagamos ~1.560; el resto salió gratis en pruebas) | **~24** | **~3.400** |

- **En plata:** a CLP 35–50 por crédito, ~1.660 cr son **CLP 58–83 mil**; en 1080p, ~3.400 cr serían **CLP 120–170 mil**.
- **1080p cuesta el doble porque casi todo el video salió de Cinema Studio 4.0**, que sube 2,3 veces (35 → 80 cr por 5 s). Kling sube 1,5 veces. Las fotos cuestan lo mismo.
- **La toma más cara fue sacar la zapatilla de la caja:** ~180 cr para 2,3 s (4 videos en Cinema Studio, 2 fotos descartadas y la reacción: 7 fotos + 3 videos en Kling), unos 80 cr por segundo final. Gabo la ve todavía falsa; en una campaña real habría llevado 3–4 intentos más (+30–40 cr a 720p).

## 2. Estrategia estándar para campañas

### Regla 1: el contexto se fija en fotos, no en video
- Cada toma parte de una foto aprobada. Una foto cuesta 1,5–2,5 cr y un video 7,5–80, así que se itera en fotos.
- Toda foto nueva sale de una foto o un cuadro ya aprobado del mismo lugar, puesto como Image 1 ("the same photo as Image 1… change only…"). Se escribe solo lo que cambia.
- El producto va siempre con su foto de catálogo como referencia. Nunca se describe con palabras.
- **No se arman fotos pegando pedazos** (producto, manos, brazos): siempre deja errores en manos y brazos. Se genera la foto nueva.
- Antes de animar: comparar lado a lado con la foto anterior y la siguiente de la secuencia (lugar, ropa, tamaño y orientación del producto, qué mano hace qué).

### Regla 2: modelo según el tipo de toma
| Tipo de toma | Modelo | Cómo | Intentos a presupuestar | cr/s final a 720p | a 1080p |
|---|---|---|---|---|---|
| Persona de cuerpo entero actuando, continuidad, cámara de observador | **Cinema Studio 4.0** | Foto de inicio (y fin). Extender tomas aprobadas con `video_extension`. | 4–6 | ~22 | ~50 |
| Producto en la mano, detalle, gesto corto (3 s) | **Kling 4.0** | Foto de inicio + foto intermedia + foto de fin, con el producto en la misma orientación en las tres. | 2–3 videos + 3–4 fotos | ~30 | ~45 |
| Acción con producto y continuidad (sacar de la caja, ponerse algo) | **Kling 4.0** con 3 fotos; si falla 2 veces, grabarlo real con el celular + **Genjutsu** | Cortar antes de la acción difícil, como las referencias, cuando se pueda. | 6–8 | ~80 | ~120 |
| Caminar copiando un movimiento real | **Kling 3.0 Motion Control** | La persona de la foto en el mismo lugar y tamaño que en el primer cuadro del video guía. | 1–2 | ~12 | ~16 |
| Montaje de varias tomas con cámara en movimiento | **Seedance 2.5** | Borrador en 480p, después se finaliza el elegido. Ojo: en Urban Gear se vio plástico y estiró los gestos. | 2–3 borradores | ~15 | ~30 |

### Regla 3: resolución por etapa
1. **Explorar y aprobar el storyboard:** solo fotos.
2. **Probar el movimiento barato:**
   - Cinema Studio 4.0 y Seedance 2.5 a 480p (3 cr/s).
   - Kling 4.0 no tiene 480p: se prueba a 720p (2,5 cr/s), que ya es barato. Kling 4.0 Flash (1,5 cr/s) queda por probar como borrador.
3. **Toma final a 720p** con el modelo que funcionó.
4. **Pasar a 1080p solo lo aprobado:**
   - **Seedance:** se finaliza el borrador elegido (mantiene el mismo movimiento).
   - **Cinema Studio y Kling:** upscale del clip aprobado. Bytedance Video Upscale (preset aigc) cotizó hoy 1 cr (estándar) o 10 cr (pro) por un clip de 3 s; Video Upscale, 2 cr. **Falta probar la calidad en un clip antes de usarlo en una pieza.**
   - Regenerar a 1080p solo si el upscale no alcanza. Es otra toma: puede salir distinta, así que se presupuestan 1–2 intentos más.
5. **Nunca explorar en 1080p.**

Con esta estrategia, Urban Gear en 1080p habría costado unos 1.700–1.900 cr (lo mismo que a 720p, más los upscales) en vez de ~3.400.

### Regla 4: la pieza entera en la misma resolución
Si una campaña va en 1080p, se hace todo en 1080p (o todo con upscale). Mezclar tomas de 720p y 1080p en el mismo montaje casi no luce.

## 3. Precios cotizados (1 dic 2026, 16:9)
| Modelo | 480p | 720p | 1080p |
|---|---|---|---|
| Cinema Studio 4.0 (5 s) | 15 | 35 | 80 |
| Seedance 2.5 (5 s, sin audio) | 15 (borrador) | 35 | 80 |
| Seedance 2.5 Flash (5 s) | – | 25 | – |
| Kling 4.0 (3 s / 5 s) | – | 7,5 / 12,5 | 11,25 / 18,75 |
| Kling 4.0 Flash (5 s) | – | 7,5 | – |
| Kling 3.0 Turbo (5 s) | – | – | 10 |
| Kling 3.0 Motion Control | – | ~2 cr/s | por cotizar |
| Upscale a 1080p, clip de 3 s | Bytedance: 1 (estándar) / 10 (pro) · Video Upscale: 2 | | |

- **Kling 4.0 viene por defecto en 1080p**, que cuesta 1,5 veces más. Hay que pasar `resolution: 720p`.
- Fotos: Seedream 5.0 Pro 2,5 · Seedream 5.5 1,5 · Nano Banana 2.1 1,5–2 · Soul 2.0 ~0,12.

## 4. Fórmula para cotizar una campaña
**Créditos** = Σ (segundos finales de cada tipo × cr/s del tipo en la resolución de entrega) × 1,3 de colchón + upscales.

**Precio** = (créditos × CLP por crédito + horas × tarifa + música o licencias) × (1 + margen).

**Ejemplo, anuncio de 30 s en 1080p con la estrategia (720p + upscale):**
- 15 s de persona actuando: 15 × 22 = 330
- 10 s de producto en la mano: 10 × 30 = 300
- 3 s de sacar o usar el producto: 3 × 80 = 240
- 2 s de caminar: 2 × 12 = 24
- Subtotal 894 × 1,3 = ~1.160 cr, + upscales (~15 clips × 1–10) = **~1.200–1.300 cr**, unos CLP 42–65 mil en créditos.
- Hecho directo en 1080p serían ~2.100 cr.

## 5. Planes
- Plus: USD 49 al mes por 1.000 cr (por MCP lo ofrecieron a USD 35).
- Ultra: USD 129 al mes por 3.000 cr (~USD 0,043 por crédito). Una pieza como Urban Gear en 1080p nativo no cabe en un Plus.
- Los créditos no usados no pasan al mes siguiente.

## 6. Qué enseña Urban Gear
- **Lo que sube los intentos es el tipo de acción:**
  - puertas, cajas, sentarse y reacciones con continuidad: 4–6 intentos;
  - manos con el producto: 3–4;
  - sacar o usar el producto con continuidad: 7 o más;
  - caminar copiando un video de referencia (Kling): 1–2.
- **Fotos aprobadas antes del video bajan los intentos a la mitad:** de ~4,3 por toma en la casa a ~2,2 en el unboxing.
- **Los créditos son lo menos.** El costo real son las horas de planificación, revisión y arreglos en post. En la próxima pieza hay que anotar las horas.

## 7. Detalle por toma de la versión v3 (27 nov, referencia)
| # | Toma | Segundos | Intentos de video | Créditos |
|---|---|---|---|---|
| 1 | Llegada al genkan | 11,0 | 3 | 112 |
| 2 | Living (se saca la chaqueta y se sienta) | 9,5 | 2 | 91 |
| 3 | Sofá con el celular | 10,8 | 4 | 147 |
| 4 | Reacción al timbre | 3,5 | 6 | 210 |
| 5 | Va a abrir la puerta | 3,8 | 5 | 203 |
| 6 | Entra con la caja y se sienta | 7,0 | 6 (5 pagados + 1 gratis) | 147 (+49 gratis) |
| – | Fotos y hojas de la casa | – | – | ~50 |
| 7 | Abre la caja | 4,5 | 1 | 35 |
| 8 | Saca y gira la zapatilla (reemplazada en v4) | 3,1 | 4 | 133 |
| 9 | Dedo en la gamuza | 1,75 | 3 | 92 |
| 10 | Se amarra | 1,75 | 1 | 28 |
| 11 | Toma la cartera y sale | 6,0 | 2 | 77 |
| – | Fotos del unboxing | – | – | ~29 (+~50 gratis) |
| 12 | Calle: 5 cruces | 7,4 | 9 (7 cobrados) | 92 |

**Ronda nueva del unboxing (30 nov–1 dic): 112,5 cr**, en 8 videos de Kling 4.0 a 720p (60 cr) y fotos (52,5 cr):
- reacción (sacar de la caja): 43,5;
- toma 1 (en la mano) y papel desde arriba: 42,5;
- toma 3 (puntera): 21,5;
- sacada por sobre el hombro, descartada: 5.

## Referencias de mercado (oct–nov 2026)
- Agencias IA en volumen: ~€360–500 por anuncio (Admiral Media); USD 100–200 por video (Creatify Studio).
- Producción filmada: USD 6.000–25.000 por anuncio (Knowlify).
- Fuentes: higgsfield.ai/blog/higgsfield-pricing-explained, knowlify.com/articles/how-much-ai-commercial-costs, emol (dólar 19 nov 2026).
