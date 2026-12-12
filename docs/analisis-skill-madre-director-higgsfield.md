# Skill madre "Director Higgsfield": análisis y propuesta

19 de noviembre de 2026. La reescritura del skill se hace después de terminar el video de Urban Gear.

## 1. Qué tiene hoy el skill

Son 454 líneas (unos 36 KB) que mezclan cuatro cosas distintas:

1. **Método general.** Fases, hoja de continuidad, revisión antes de mostrar y tope de intentos. Sirve para cualquier rubro.
2. **Datos de la herramienta.** Modelos, precios por segundo, ilimitado por MCP, filtros de IP y NSFW. Cambian cada semana.
3. **Casos de Urban Gear escritos como reglas.** Tacos, genkan, "puerta de 40 cm", "caja de 35 cm", "el estante le llega a la cadera", "la zapatilla del largo del antebrazo", polerón. No le sirven a un parlante.
4. **Datos de la empresa.** El nombre "Evolution", Gabo y Luca, Tokyo, @kaye_creatives.

### Problemas encontrados al leerlo línea por línea

- **Reglas que en realidad son anécdotas.** La regla del tamaño pasó por "del largo del antebrazo" y "según su pie"; en el video de hoy la medida que funcionó fue contra los tacos. Cada caso nuevo agrega su propia regla, y ninguna sirve fuera de ese caso.
- **Contradicciones:**
  - La plantilla de foto de partida dice GPT Image, y el mismo skill prohíbe GPT Image para una toma completa.
  - La regla de tamaño "según su pie" fue justo la que dejó la zapatilla chica.
  - Menciona `get_cost`, una herramienta que ya no existe.
  - Dice "ellos generan en la web", pero ahora se genera por MCP.
  - "No pedir una cámara nueva" choca con el POV y con la cámara objeto. Le falta una excepción.
- **La misma regla está en tres lugares:** la Fase 3, la tabla de lecciones y el doc de errores. Al cambiar una, las otras quedan viejas, y así nació la contradicción del tamaño.
- **Es muy largo.** Con 454 líneas el modelo se salta partes. Las tablas de lecciones del final casi no se leen al momento de generar.
- **Tiene precios y modelos metidos dentro del método** (3/7/16 cr/s, Cinema Studio), que después dejan de ser ciertos.
- **No se apoya en los workflows oficiales de Higgsfield.** Por ejemplo, rehace a mano las hojas de personaje, cuando Higgsfield ya trae `character-sheet`.

## 2. Cómo generalizan los skills de Higgsfield

Higgsfield trae 29 workflows por MCP. Algunos relevantes para nosotros: product-photoshoot, character-sheet, ugc-video, angles-hf, video-montage, higgsfield-enhance-video y ads-studio. Leí completo `product-photoshoot`. Su patrón es este:

1. **Un núcleo corto más un archivo por modo.** Una tabla de 10 modos (packshot, lifestyle, primer plano con persona, banner…) y solo se carga el archivo del modo elegido.
2. **Preguntas mínimas.**
   - Usa valores por defecto sin preguntar (3 variantes, 1:1, colores del producto).
   - Las preguntas van en orden de prioridad y de a tres como máximo.
   - Nunca pregunta decisiones técnicas: modelo, lente o luz los decide el skill.
3. **Contrato de prompt.**
   - Modelo fijo.
   - Prompt con secciones fijas.
   - Los negativos van en bloques ya escritos.
4. **Identidad del producto en un set.** La primera imagen aprobada pasa a ser la referencia de todas las siguientes.
5. **Presupuesto duro.**
   - Máximo 2 correcciones por imagen y 3 envíos en total.
   - Un trabajo lento no se vuelve a generar.
6. **Revisión honesta.** Solo se da por revisado lo que se vio en píxeles. Si no se vio, se dice.
7. **No se mete en lo que hace otro workflow.** UGC, miniaturas o montaje se derivan al workflow que corresponde.
8. **Entrega limpia.** Sin nombres de modelos ni la mecánica interna.

## 3. Propuesta: un skill madre y fichas por proyecto

| Capa | Qué tiene | Dónde vive | Cambia |
|---|---|---|---|
| Skill madre `director-higgsfield` | Forma de trabajar, fases, principios universales, revisión, tope de intentos, a qué workflow de Higgsfield derivar | El skill | Pocas veces |
| Notas de herramienta | Modelos, precios, ilimitado, subida de archivos, filtros, trucos de MCP | Un doc del proyecto Contenido IA | Seguido |
| Módulo de rubro | Calzado, electrónica, comida, moda, autos…: qué mostrar, anclas de tamaño típicas, caras prohibidas, gestos que funcionan, riesgos | Un doc por rubro | Cuando entra un rubro nuevo |
| Ficha del proyecto | Brief, fotos reales, Elements, mapa del lugar, objetos y dónde están, anclas de tamaño aprobadas, ropa y estado, cuadros aprobados, cámara de cada lugar, presupuesto, decisiones del cliente | Un doc por cliente o pieza | En cada toma |
| Doc de errores | Lo que salió mal, con fecha | Ya existe | Siempre |

Reglas para que no vuelva a desordenarse:

- **El skill madre no tiene nombres de clientes ni productos.** Los ejemplos van marcados como ejemplo y en una línea.
- **Las lecciones no se pegan como tabla.** Cada cierto tiempo, lo que se repite en el doc de errores se convierte en un principio del skill madre, o en una línea del módulo de rubro.
- **El skill dice qué cargar al empezar:** la ficha del proyecto, el módulo del rubro y las notas de herramienta, verificadas con `models_explore`.
- **Limitación:** desde aquí solo se puede proponer el SKILL.md. Por eso los módulos y las fichas van como docs del proyecto, que además se ven desde cualquier lado.

## 4. Cómo se escribe una regla general

Cada regla tiene cuatro partes: **principio → por qué → cómo se comprueba → un ejemplo**.

| Hoy (caso) | Regla general |
|---|---|
| Zapatilla "contra los tacos" / "según su pie" / "del antebrazo"; caja de 35 cm; estante a la cadera | **Tamaño:** se fija contra un ancla de tamaño conocido en el mismo cuadro y a la misma distancia de la cámara (otro objeto, una mano, un mueble, la persona en un cuadro aprobado). Nunca con fotos de catálogo ni con adjetivos o centímetros en el texto. Se corrige de a poco (10–15 %) y se vuelve a comparar. Ej.: zapatilla contra tacos; parlante contra una mano o una taza. |
| Puerta de 40 cm, "no se ve el pasillo" | **Movimientos con resultado visible** (puerta, tapa, cajón): se escribe cuánto abren y qué se ve detrás. |
| El genkan inventado, la puerta que abría al revés | **Geografía:** cada lugar tiene su ficha, sacada de los videos aprobados (cámara, salidas, hacia dónde abren las puertas, objetos). Las acciones que se repiten usan la misma cámara. |
| ¿De dónde sale la tapa? | **Objetos que se tocan:** tienen un lugar fijo, se ven antes de usarse y quedan al alcance. Se dibuja un mapa visto desde arriba. |
| Polerón en vez de polera delgada | **Ropa y estado:** se copian de un cuadro aprobado del mismo momento y se comparan prenda por prenda. |
| La suela de la Sora | **Caras del producto sin foto real no se muestran** (suela, la parte de atrás de un parlante, el interior). |
| Sonrisa diabólica o de boca cerrada | **Expresión:** se fija con una foto de referencia; las palabras extremas fallan. |
| POV a la altura de la cadera | **Cámara subjetiva:** va a la altura de los ojos del personaje y se mueve con su cuerpo. |

## 5. Prueba: un parlante

Con el skill madre, el trabajo de un parlante se arma así:

- **Módulo de rubro electrónica:**
  - anclas de tamaño: una mano, una taza, un libro;
  - qué mostrar: rejilla, botones, luz;
  - qué no mostrar: puertos sin foto real, logos deformados;
  - gestos: tocar un botón sin aplastarlo, tomarlo por el asa;
  - riesgos: pantallas con texto (filtro de IP), ondas de sonido dibujadas con efectos.
- **Ficha del proyecto:** el lugar, la persona y lo que vaya aprobando el cliente.
- **Método:** queda igual (continuidad, mapa, revisión, tope de intentos).

Nada de zapatillas ni de genkan, y cada lección de Urban Gear sigue sirviendo.

## 6. Plan, al terminar el video

1. Renombrar el skill a `director-higgsfield`, sin "Evolution".
2. Reescribir el núcleo en unas 200 líneas con los principios generales, sin precios ni casos.
3. Crear el doc de notas de herramienta Higgsfield.
4. Crear el módulo de calzado (sacado de Urban Gear) y una plantilla de módulo para rubros nuevos.
5. Crear la plantilla de ficha de proyecto y llenar la de Urban Gear.
6. Hacer una prueba en seco con un brief inventado de un parlante y revisar que el skill funciona sin nada de zapatillas.
7. Tarjeta del 19-nov (01:10): no hace falta guardarla, porque la reescritura la reemplaza. Si se guarda, arregla las contradicciones mientras tanto.
