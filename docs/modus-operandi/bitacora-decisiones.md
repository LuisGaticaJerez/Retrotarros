# Bitácora de decisiones — Retrotarros

> Memoria cronológica de acuerdos y decisiones con Luis. Cada entrada apunta a dónde vive el detalle
> (para no duplicar). Sirve para reconstruir el "por qué" cuando pasa tiempo entre sesiones.
> Se agrega al final; no se reescribe la historia. Última entrada: 2026-07-29.

## Cómo leer esto

- **CLAUDE.md** (raíz del repo) = reglas operativas vigentes, siempre la verdad actual.
- **Esta bitácora** = el registro de CUÁNDO y POR QUÉ se decidió cada cosa. Si una regla del CLAUDE.md te sorprende, acá está el contexto.
- **convenciones-tarroshorts.md** = el estilo vigente de los shorts en detalle.

---

## 2026-05-14 — Fundaciones

- **Claude ejecuta git directamente.** `git add/commit/push` y scripts los corre Claude en el sandbox; Luis solo confirma operaciones remotas o destructivas. Se estableció porque pasarle comandos para copiar/pegar bajaba el ritmo. → `CLAUDE.md` § Git workflow.
- **Convención de pautas:** tres archivos por episodio con mismo slug (`pauta-{slug}.md` + `discusion-{slug}.md` + `studio/{slug}.html`). → `CLAUDE.md` § Convención de pautas.
- **Repo ya no vive en OneDrive.** Casa canónica: `D:\Recursos Retrotarros\repo\`, backup en GitHub. → `CLAUDE.md` § Ubicaciones canónicas.

## 2026-06-07 — Top precios y entrega

- **Top precios en 3 bloques:** Top 10 retail (CIB, #10→#1) + apartado rarezas/no-retail (etiqueta, no número) + santo grial (slide único). → `CLAUDE.md` § Convención del TOP PRECIOS.
- **Precio grande arriba-derecha** en cada slide de precios; posición arriba-izquierda.
- **Regla de entrega:** al cerrar un kit de publicación, **pegar en el chat** el texto listo para YouTube (título + descripción + comentario fijado + tags), no solo dejarlo en el `.md`.
- **Sync = los DOS scripts, siempre:** `sync-to-drive.ps1` (pautas/HTML/capturas del estudio) + `sync-tarrobot-to-drive.ps1` (app TarroBot). → `CLAUDE.md` § Workflow obligatorio al cerrar.

## 2026-06-08 — Generadores y lane TarroBot

- **Lista de paneo automática** por colección (`lista-paneo-<slug>.md` con las 3 joyas ⭐). → `CLAUDE.md`.
- **TarroShorts de DATOS** (lane TarroBot, tema curioso libre, 5 datos + reacción). Slug `datos-*`. → `CLAUDE.md` § TarroShorts de DATOS.

## 2026-06-10 — Sagas

- **Criterio de línea de tiempo SAGA:** solo mainline en orden de lanzamiento; spin-offs a "EN LA VITRINA"; remakes sin nodo propio; entra aunque no lo tengamos; corte ~16 juegos. → `CLAUDE.md` § Criterio de la línea de tiempo SAGA.

## 2026-06-15 — La colección es del canal + notas

- **La colección es de RETROTARROS, no de una persona.** En pantalla/guion: "EN LA COLECCIÓN / NO ESTÁ EN LA COLECCIÓN", nunca "Coco lo tiene / le falta". Presentadores = Luis y Coco (el nombre correcto es **Coco**, no "Koko"; los paths internos heredados no se renombran). → `CLAUDE.md` § REGLA colección.
- **Notas teleprompter dan MÁS info que la pantalla**, para elegir qué decir en cámara — no repetir el "por qué" visible. → `CLAUDE.md` § Capa de notas.

## 2026-06-17 — Estrategia de shorts

- **El short es embudo, no contenido suelto.** Tipos que convierten: precios > ranking polémico > datos. **Música de juegos descartada** como formato (Content ID). → `convenciones-tarroshorts.md` § Estrategia.

## 2026-06-19 — Infraestructura Drive / TarroBot

- **Arquitectura de 3 lugares:** repo git (fuente) → Drive sync `Studio\tarrobot\` (lo que TarroBot lee) → Drive producción `Studio\<slug>\` (carpetas de trabajo de Luis). → `reference-tarrobot-installer-drive` (memoria) + `CLAUDE.md`.
- **TarroBot se instala LOCAL, nunca dentro de la carpeta de sync** (el `.venv` de ~600 MB se subiría/bajaría en cada sync). Instalador oficial único vigente **v1.5.3** en `Studio\TarroBot-Instalador\`.
- **Desfase de carpetas de producción resuelto** (commit `be9324d`): el sync refresca `<slug>.html` + gameboxes en cada `Studio\<slug>\` desde el repo.

## 2026-06-25 — Reglas visuales de episodios/shorts

- **Letras grandes** para la info del público (no se leía con gameplay encima).
- **Notas activables con tecla `N` Y con botón clickeable**; el botón NO sale en captura (`.no-capture`).
- **Box arts completas** descargadas de libretro-thumbnails (`object-fit:contain` + blur de fondo).
- **Plan SEGA completo:** 8 episodios (Master System, Mega Drive, Dreamcast, Saturn) × (top-mundial + top-precios), con HTML + pauta MD + box arts. → `reference-retrotarros-episode-formats` (memoria).

## 2026-07-20 — Estilo de shorts consolidado + esta carpeta

- **Estilo `item-tag` confirmado como estándar de TarroShorts** (PUESTO + dato juntos, escalada cyan → `ye` → `gold`), reemplaza el viejo `rank-badge` + `item-price`. Se detectó porque un short SEGA salió con el molde viejo y hubo que rehacerlo. → `convenciones-tarroshorts.md`.
- **Shorts de precios SEGA:** box arts reales + enfoque **teaser** (guardar el grial para el canal). Decisión de Luis.
- **Gotcha padding-hack:** `aspect-ratio` colapsa el `item-photo` a altura 0 en flex-item columna → usar `::before{padding-top:100%}` + imgs `position:absolute`. Verificar siempre a 1080×1920 (a media resolución el flex-shrink da falso negativo). → `convenciones-tarroshorts.md`.
- **Nace `docs/modus-operandi/`** (esta carpeta) para consolidar memoria + convenciones de estilo y que no se pierdan entre sesiones. Fuente canónica en el repo, respaldo al Drive.
- **Ronda de TarroShorts de precios SEGA cerrada (4/4):** Master System, Mega Drive, Dreamcast, Saturn. → `convenciones-tarroshorts.md`.
- **REGLA — el teaser siempre PUESTO 10 → PUESTO 6**, aunque la pauta del episodio solo liste 9 items (Mega Drive y Saturn arrancaban en #9; se corrió la etiqueta, no se inventaron items). Es una convención de display, no una renumeración del ranking oficial. → `convenciones-tarroshorts.md`.
- **REGLA — el cierre nunca nombra el santo grial + siempre invita a suscribirse y activar la campana.** Se detectó porque los cierres de Mega Drive ("un Tetris prohibido") y Saturn ("un Daytona online") revelaban el nombre sin querer. → `convenciones-tarroshorts.md`.
- **Dos bugs reales del pipeline de render encontrados por Luis mirando el MP4 final** (no visibles en capturas de pantalla del navegador): (1) la intro se filtraba al arranque de la escena del item 1 por timing de carga de fuentes vía red; (2) glitch/estática en el frame del corte hacia el cierre por usar `-c copy` al concatenar streams codificados por separado. Ambos corregidos en `scripts/tarroshort_render.py` (`LOOP_TRIM_START`/`REC_SECONDS` más generosos + concat siempre re-encodea). **Lección de proceso:** las capturas de pantalla del navegador (`mcp__Claude_Browser`) verifican el HTML/CSS pero NO el pipeline de grabación — un short nuevo solo se da por bueno tras revisar el MP4 real frame por frame (contact sheet con `ffmpeg -vf fps=N` + `tile=`), sobre todo en las transiciones entre escenas. → `convenciones-tarroshorts.md` § Render y sync.

## 2026-07-21 — Playlist Reseñas (nuevo formato)

- **Nace la playlist "Reseñas":** un juego por video, ángulo retrospectivo, máximo 10 min, talento alterna Luis/Koko 1 y 1, nunca cierra con batería, portada nunca muestra el nombre del presentador. Diseñado con Luis via brainstorming + mockup real revisado en navegador antes de escribir el generador. → `docs/superpowers/specs/2026-07-21-resena-format-design.md`.
- **Primera tanda: 5 reseñas armadas** (SMB3, Sonic 2, Killer Instinct Gold, Mortal Kombat, Donkey Kong Country) via `scripts/resena_deck.py`, salida en `studio/resenas/<slug>.html` (carpeta aparte — pedido de Luis, distinto al resto de formatos que van en la raíz de `studio/`). Cero publicadas — falta crear la playlist en YouTube Studio.
- **Bug real encontrado en la implementación (no en el diseño):** al mover la salida a una subcarpeta, las rutas relativas de box art quedaron rotas (`img/resenas/...` en vez de `../img/resenas/...`). Se detectó verificando con Playwright (el navegador interactivo se puso inestable esa sesión) — capturas confirmaron el bug y el fix. **Lección:** cuando un generador cambia de carpeta de salida, revisar TODAS las rutas relativas del HTML, no asumir que siguen siendo válidas.
- **Regla del canal (nunca logo) aplicada de nuevo:** Mortal Kombat no tiene box art real disponible en Wikipedia (solo el logo del dragón) → se usó un fallback de tarjeta de color en vez de forzar el logo. → `CLAUDE.md` § Imágenes en HTMLs de ranking (misma regla, aplicada acá).

## 2026-07-29 — Comparativa sin dato, tono vendedor, criterio de selección y fixes de reseñas

- **Slide COMPARATIVA rediseñado:** sin texto/dato en pantalla, solo las 2 TarroVision + VS ocupando todo el alto disponible — el contexto se cuenta hablado mientras se muestra gameplay. Ajuste post-captura: la primera versión con dato dejaba las pantallas chicas y descentradas. → `scripts/resena_deck.py`, `CLAUDE.md` § Reseñas.
- **Regla de tono del contexto/veredicto:** la reseña de Mortal Kombat generó rechazo en la comunidad por comparar demasiado con Street Fighter II y por un veredicto que vendía el juego "para abajo". Corregidas Killer Instinct, Altered Beast y Donkey Kong Country (Mortal Kombat se dejó igual, decisión de Luis). → `CLAUDE.md` § REGLA Tono del contexto y el veredicto.
- **Criterio de selección de candidatos a reseña, en este orden: nostalgia > historia > diferencias tecnológicas entre versiones.** No es excluyente — un juego mono-plataforma sigue siendo buen candidato. → `CLAUDE.md` § REGLA Criterio de selección de candidatos.
- **Bug real: las capturas de reseñas nunca se copiaban a Drive.** El bloque de sync de reseñas (agregado 2026-07-21) copiaba HTML + box art pero nunca tuvo la lógica de `captures/` que sí tiene el bloque genérico — las 17 reseñas del canal nunca tuvieron sus PNGs en `G:\Mi unidad\Studio\Resenas\`. Detectado por Luis revisando el Drive real, no por el log del script (que decía "sincronización completa"). Corregido en `scripts/sync-to-drive.ps1`. **Lección:** un script que reporta éxito no garantiza que copió todo — verificar contra el destino real de vez en cuando, no solo contra su propio log.
- **Ficha de reseña con ancho dinámico para la caja:** el contenedor tenía 380px fijos pensado solo para cajas verticales NTSC (3:4). Cambiado a `minmax(320px,440px)` + `object-fit:contain` para que cajas horizontales (algunas ediciones/plataformas) no se compriman. → `scripts/resena_deck.py`.
- **Los kits de YouTube (`docs/descripciones/descripcion-*.md`) SÍ llevan tildes y Ñ correctas** — a diferencia de los HTML on-screen del canal (que van sin tildes por diseño visual), la descripción que se pega en YouTube es prosa normal para el público y debe tener ortografía completa. Se encontró voseo argentino real ("elegís vos", "defendés") en 3 kits de TarroShorts y falta sistemática de tildes/Ñ (ej. "anios" en vez de "años") en todos los kits de reseñas — corregidos los 22 archivos existentes. → `CLAUDE.md` § REGLA INMUTABLE Tono y lengua.

## 2026-07-29 — Arranca el arco Atari 2600 (top mundial + top precios)

- **Primeros episodios Atari 2600: top-mundial + top-precios**, mismo día, siguiendo el patrón estándar del canal (3 bloques obligatorios en precios: retail + rarezas/no-retail + santo grial). Sin `coleccion` todavía — no hay Atari 2600 en la colección física de Retrotarros, ambos rankings son puramente de investigación (crítica + mercado). → `docs/pautas/pauta-atari-2600-top-mundial.md` + `docs/pautas/pauta-atari-2600-top-precios.md`.
- **Bug real encontrado y corregido: `_auto_img()` en `scripts/top_deck.py` buscaba las box art en la raíz plana `studio/img/<slug>/` en vez de la carpeta categorizada donde realmente vive el HTML** (`studio/rankings/top-mundial/img/<slug>/`, vía `episode_category()`). Bug arrastrado desde la migración de carpetas por categoría — nunca se actualizó `_auto_img` para reflejar la nueva estructura. Las cajas no cargaban en captura (fondo morado con alt-text roto) hasta corregirlo. **Afecta a cualquier top-mundial/top-precios nuevo** generado desde esa migración, no solo Atari 2600 — revisar si `coleccion_deck.py`/`saga_deck.py` tienen el mismo patrón de bug si alguna vez generan cajas "chicas o ausentes" sin explicación.
- **9 de 15 box arts de Wikipedia resultaron incorrectas** en el top-precios de Atari 2600 (resolución de artículo equivocada): el juego "Control" (2019) en vez de "Out of Control", la serie de TV "Eli Stone" en vez de "Eli's Ladder", una foto de la consola misma en vez de "Gamma Attack", el arcade "Gauntlet" (1985) en vez del mail-order homónimo de Atari 2600, "Karate Champ" en vez de "Karate" [Ultravision], un pin promocional en vez de la caja de "Pepsi Invaders", un flyer de arcade japonés en vez de "River Patrol", una imagen de 7MB no relacionada para "Cakewalk". Todas descartadas tras verificación visual una por una, reemplazadas por fallback de color. **Lección:** con juegos poco documentados/de nicho, la tasa de error de `fetch_boxart_wiki.py` sube mucho — verificar SIEMPRE cada imagen antes de commitear, nunca asumir que "encontrado" significa "correcto".

## 2026-08-06 — Capa de notas en `top_deck.py` + fixes de precios en Atari 2600 Top Precios

- **Bug real y sistémico: `top_deck.py` nunca implementó la capa de notas de lectura (teleprompter, tecla N)**, pese a que el CLAUDE.md la marca como obligatoria para todo HTML de ranking del formato nuevo desde 2026-06-15 y cita `studio/rankings/top-mundial/psvita-top-mundial.html` como patrón de referencia. Ese archivo SÍ tiene notas porque se armó a mano antes de que existiera el generador — pero `top_deck.py` jamás copió esa parte del patrón, así que **todos** los episodios generados con él desde entonces (SNES, N64, NES, Dreamcast, Saturn, Mega Drive, Master System, PS Vita top-precios, y los dos de Atari 2600) quedaron sin notas. Luis lo detectó al revisar Atari 2600 puntualmente. **Fix:** se portó el patrón de `resena_deck.py` (que sí lo tenía) a `top_deck.py` — helper `_notas()`, CSS de la capa, botón/tecla N inyectados por texto sobre el `foot` clonado del BASE (que tampoco lo trae). Quedó disponible para cualquier episodio nuevo; los anteriores (SNES, N64, etc.) siguen sin notas hasta que se regeneren con contenido nuevo — no se tocaron en este fix porque no fue pedido.
- **Notas reales escritas para los 2 episodios de Atari 2600** (14 bloques en top-mundial, 20 en top-precios): dato extra por slide + cue de presentador, dando MÁS información de la que aparece en pantalla (regla 2026-06-15). Top-mundial usa un hilo narrativo (3 de los 10 juegos son Activision, fundada en 1979 por programadores de Atari que renunciaron por falta de crédito) que conecta Kaboom!, River Raid y Pitfall! y remata en el cierre.
- **Bug de datos: Pepsi Invaders no mostraba precio en pantalla** (sin `USD` en su `meta`, `_price_of()` no encontraba nada que mostrar) y **el bloque de RAREZAS no estaba ordenado por valor**. Investigado con WebSearch: una copia de Pepsi Invaders se remató en eBay en **USD 1.825 en 2005** (fuente: Engadget, cruzado con el registro histórico del hobby) — se usó ese dato real para completar el precio. Rarezas reordenadas ascendente por valor verificado: Pepsi Invaders (1.825) → Gauntlet (~5.000) → Red Sea Crossing (~13.800) → Gamma Attack (500.000, pedido no venta real, cierre del bloque).
- **Dato descartado por no poder verificarse:** se iba a agregar que Quadrun requería el controlador "Video Touch Pad" — no se encontró respaldo real. Se reemplazó por un dato SÍ verificado en Wikipedia (fue el primer juego del 2600 con síntesis de voz, tirada de ~10.000 unidades por pruebas negativas contra Ms. Pac-Man). **Lección repetida:** verificar cada afirmación histórica antes de meterla en las notas, con la misma vara que el resto del guion — las notas no son "informales", también llevan la regla de respaldo verificable.

## 2026-08-08 — Bug real de Ñ en las 17 reseñas (14 drivers afectados)

- **Bug real y extendido: falta de Ñ en el texto on-screen de la mayoría de las reseñas.** Luis lo detectó revisando el canal ("aun tienen voceo argentino y problemas con la ñ"). Se auditó cada uno de los 14 drivers de reseña (`gen_resenas_batch.py` + 13 `gen_resena_*.py`) con un script de barrido por patrones (`disen`, `anio/ano/anos`, `companer`, `pequen`, `acompan`, `redisen`, etc.) — **13 de 14 tenían el bug** (`altered_beast` fue el único limpio). Palabras afectadas: "diseno/disena/disenado/disenio" → "diseño/diseña/diseñado/diseñó", "anio/ano/anos" → "año/años", "pequeno" → "pequeño", "companero" → "compañero", "acompana" → "acompaña", "redisenaron/redisenio" → "rediseñaron/rediseñó". Se corrigieron ~45 instancias en total repartidas en 13 archivos.
- **El voseo, en cambio, resultó estar limpio:** se corrió un segundo barrido con patrones de conjugación voseante (tenés, sabés, querés, jugás, vos, che, etc.) sobre los mismos 14 drivers y sobre `resena_deck.py` — cero coincidencias reales (solo falsos positivos tipo "banda" matcheando "anda"). El trabajo de corrección de voseo de la sesión 2026-07-29 sí quedó bien aplicado; el problema que Luis notó era específicamente la Ñ.
- **Causa probable:** al escribir el contenido de varias reseñas (sobre todo las 10 agregadas el 2026-07-29: Kirby x2, SMW, SFII, Sonic, ALttP, Mega Man 2, Golden Axe, EarthBound, Chrono Trigger) el caracter Ñ se perdió de forma sistemática en la escritura, algo que no había pasado en las 4 primeras del batch original salvo por los mismos campos de fecha ("anio/ano"). **Lección:** al escribir contenido para reseñas nuevas, revisar explícitamente la Ñ antes de cerrar — no asumir que "sin tildes" significa "sin caracteres especiales", la Ñ SIEMPRE debe ir correcta en el HTML on-screen (regla ya existente en `top_deck.py`: "la ñ si se permite").
- Los 17 HTML de reseña se regeneraron desde sus drivers corregidos y las 136 capturas (17×8) se regeneraron también. Verificado con un script de barrido final: 0 coincidencias de palabras sin Ñ en los 17 HTML de salida.

## 2026-10-04 — TarroDL: pestaña TarroMosaico (mosaico a partir de varios videos)

- **Nombres:** TarroDL (descargar y cortar clips por video, como estaba) + **TarroMosaico** (nuevo), como dos pestañas de la misma app. No se parte "Clips" en pestaña propia porque hoy los clips se encadenan a la tarjeta de descarga; si hace falta, es un cambio de interfaz sin tocar el backend.
- **Qué hace:** elegir varios videos del disco (de cualquier origen que lea ffmpeg) y armar UN mosaico de largo total fijo (1 a 15 min) con trozos de todos, intercalados (v1, v2, v3... y vuelta a v1). Spec: `docs/superpowers/specs/2026-10-04-tarrodl-mosaico-multivideo-design.md`.
- **Decisiones de Luis:** selección automática + rango desde/hasta por video (sin reproductor ni edición manual de cada trozo); orden intercalado; vista previa como línea de tiempo dibujada antes de crear (instantánea, no renderiza video).
- **Decisiones técnicas:** una sola pasada de ffmpeg con el filtro en archivo (`-filter_complex_script`), cada trozo normalizado (barras a 1080p o 720p, 30 fps, audio estéreo 48 kHz; silencio si el video no tiene audio). Reparto entre videos parejo por defecto (opción según largo). Misma semilla da el mismo plan, así la vista previa y el render coinciden. Corre en la cola `clips` (de a un trabajo pesado), con progreso y cancelar que borra lo que quedó a medias.
- **Pendiente de probar a mano:** el selector de Windows de "Agregar videos" (no se puede manejar desde las pruebas automáticas; el resto sí está probado con videos sintéticos).

## 2026-10-06 — Top Peores: 10 consolas armadas, tanda 4 descartada

- **Armados:** Atari 2600 (piloto), NES, SNES, Mega Drive, PS1, N64, Game Boy, Dreamcast, Saturn y GameCube. Todos con cuñas chistosas (humor al juego, nunca a las personas), kit de YouTube y capturas. Pusheados y sincronizados al Drive.
- **Regla NTSC USA relajada solo en el Saturn:** D-Xhird (#2) y Death Crimson (#1) salieron únicamente en Japón; entran con la marca "SOLO JAPON" en pantalla y en la voz. Si Luis prefiere la regla estricta, se cambian por dos títulos de Norteamérica (Amok, por ejemplo).
- **Tanda 4 (Master System, PS Vita, Atari 8-bit) descartada por Luis.** La evidencia no alcanzaba para un Top 10 defendible: no hay listas editoriales de "peores" para ninguna de las tres. PS Vita tiene solo ~8 títulos con nota baja de Metacritic (Black Ops Declassified 33, Ridge Racer 44, Asphalt: Injection 49, Dungeon Hunter: Alliance 49, Spy Hunter 50-51, Army Corps of Hell 57, Silent Hill: Book of Memories 58, Resistance: Burning Skies 60). Si se retoma, la opción recomendada era un Top 5 u 8 solo de Vita, adaptando el generador.
- **Pendiente de confirmar antes de grabar (están en cada `discusion-*-top-peores.md`):** Famitsu de Death Crimson (14/40 o 33 según la fuente, no se cita), GameRankings 63% de Scud, y que TheGamer GameCube solo se leyó del puesto 15 al 6 (los conteos son un mínimo).

## 2026-10-11 — TarroDL: opción "borrar el video original" al terminar los clips

- **Pedido de Luis:** poder bajar solo un fragmento para ir más rápido y ahorrar disco. La idea inicial era una pestaña TarroFragmento con `--download-sections`.
- **Prueba (video de 23 min, 720p, red libre):** bajar el video completo tardó 17 s (181 MB, ~6 MB/s); bajar un tramo de 60 s con `--download-sections` no avanzó en 4 minutos (ffmpeg se queda esperando a YouTube; falló igual con tres formatos distintos). El tramo por YouTube no sirve para ganar velocidad.
- **Decisión de Luis:** no crear la pestaña. En su lugar, una casilla en el plan de clips: "Borrar el video original cuando terminen los clips". Se baja a velocidad normal, se corta y queda solo lo cortado.
- **Cómo funciona:** el servidor (`api_clips`, parámetro `delete_source`) borra el original solo si TODOS los clips existen y no están vacíos; si algo falla o se cancela, el original se conserva. Si Windows lo tiene bloqueado, avisa y deja los clips. La casilla nunca se guarda como preferencia ni se copia a otras tarjetas (empieza desmarcada). En videos del disco pide confirmación antes de crear los clips. 6 pruebas nuevas (69 en total).
- **Pendiente:** el "mosaico directo" (armar el mosaico de varios videos y borrar los originales) quedó para después; con este hallazgo, se haría igual: bajar completo, armar y borrar.
- **Mosaico (mismo día):** la pestaña TarroMosaico también tiene la casilla "Borrar los videos originales cuando termine el mosaico". El servidor (`api_mosaic`, parámetro `delete_sources`) borra los originales solo si el mosaico quedó escrito y no está vacío; si alguno está en uso, avisa cuántos se borraron. Pide confirmar con la lista de archivos antes de crear, la casilla se desmarca sola al terminar y la lista de videos se vacía (los archivos ya no existen). 3 pruebas nuevas (72 en total).


## 2026-10-14 a 2026-10-21 — Reforge de Top Precios, formato Infravalorados y syncs rápidos

- **Reforge de Top Precios con el listado completo de PriceCharting:** Dreamcast, Saturn, GameCube, Mega Drive, PS Vita y SNES (el SNES ya estaba publicado el 2026-06-01; Luis lo va a regrabar). Receta y trampas en `flujo-rankings.md`.
- **Formato nuevo Infravalorados (2026-10-19):** ranking de calidad, sin precios, categoría `rankings/infravalorados`. Primero SNES (Tetris Attack #1) y PS1 (Wipeout XL #1).
- **Regla de Luis (2026-10-20): en Infravalorados pesa más la crítica que el olvido.** Se ordena por nota (Metacritic, o GameRankings si no hay); el olvido solo desempata. Tono siempre positivo.
- **Syncs incrementales (2026-10-21):** `sync-to-drive.ps1 -Episodios <slug>` y `sync-tarrobot-to-drive.ps1 -Rapido` (de ~11 min a segundos). El barrido completo sigue disponible sin parámetros.
- **Sesiones cortas:** a ~400.000 tokens de contexto cada paso se vuelve lento. Se trabaja un ranking por sesión y el estado vive en `HANDOFF.md` y `flujo-rankings.md`, no en el historial.

## 2026-10-22 — Notas ocultas de 3 minutos en los Top Peores sin grabar

- **Regla de Luis:** cada juego de un ranking sin publicar ni grabar lleva notas ocultas (tecla N) con material para hablar al menos 3 minutos (450 a 550 palabras). Humor al juego, cada dato cruzado con 2 fuentes y lo no confirmado marcado "por confirmar".
- **SNES Top Peores queda fuera:** Luis confirmó el 2026-10-22 que ya está grabado; el encargo inicial de ampliarlo se canceló (el HTML y el driver no se tocaron).
- **Hechos con notas largas (commit local, sin push):** NES, Atari 2600 y Mega Drive Top Peores. Siguen PS1, Game Boy, Dreamcast, Saturn y GameCube (N64 está publicado: no se toca).
- **Hallazgos de fuentes:** Nintendo Power 100 (sept. 1997), de peor a menos peor: Bebe's Kids, Barbie: Super Model, Shaq Fu, AD&D Heroes of the Lance, Pit-Fighter, Friday the 13th, Michael Jordan: Chaos in the Windy City, Beethoven's 2nd, Color a Dinosaur y The Adventures of Bullwinkle (transcripción de DeviantArt y NintendoWiki; la primera fuente es indirecta). Digital Press 1991 pone Star Fox #7 aunque Wikipedia diga 19; Spider Droid (#6) es el mismo Amidar (#2).

## 2026-10-22 — Criterio de tokens por sesión duplicado
- **Decisión de Luis:** 300.000 le parecía muy poco. El criterio pasa a: menos de 600.000 se sigue con el siguiente ranking; 600.000 a 800.000 se termina el ranking en curso y se cierra; más de 800.000 se cambia de sesión tras cerrar. Actualizado en `HANDOFF.md`, `.claude/skills/cierre/SKILL.md` y `flujo-rankings.md`. La nota de "sesiones cortas" de ~400.000 de la entrada del 2026-10-21 queda como observación histórica.
- **Idioma:** recordatorio de Luis de que el español debe ser chileno neutro con tuteo; nunca voseo ni argentinismos. Regla ya vigente en `CLAUDE.md`; reforzada en la memoria.

## 2026-10-23 — Cajas grandes en los rankings (layouts alta y ancha)
- **Decisión de Luis:** las cajas verticales (la mayoría desde la generación 5) se veían chicas en la TV porque iban dentro de un marco de cartucho horizontal. Ahora la caja va grande al lado del título (`alta`: hasta 340x420; `ancha` para cuadradas u horizontales: hasta 440x330), con el título centrado respecto de la caja. Luis pidió además la variante para cajas cuadradas u horizontales. De 343 imágenes de rankings, 179 son verticales, 88 cuadradas y 76 horizontales.
- **Alcance:** solo rankings nuevos o reforjados. Los ya grabados o publicados se regeneran con `"box_layout": "clasica"`. Implementado en `scripts/top_deck.py` (`_pick_box_layout`, `_fit_box`, `_box_css`); verificado a 1920x1080 en los Top Peores de PS1, Game Boy, Dreamcast, Saturn, NES y GameCube sin solapes.

## 2026-11-03 — Gráfica nueva de los rankings (opcional)
- **Decisión de Luis:** que los rankings tengan la vida visual de las reseñas con gráfica nueva. Elegidos sobre mockups: portada con mosaico de fondo, divisores con tarjeta de vidrio, slide de juego con fondo de caja, chips de datos y barra de progreso. En Top Precios la barra son casillas numeradas (retail, rarezas, grial) y el precio queda como hoy; en los demás, miniaturas de caja con alto fijo y ancho según la forma de cada caja. Código nuevo en un módulo aparte (`scripts/top_grafica.py`), activado con `grafica="nueva"`.
- **Alcance:** solo rankings nuevos o reforjados; ninguno migrado. Los grabados o publicados no llevan la marca (salen byte a byte iguales, verificado con hashes en `test_top_grafica.py`).
- **Decisiones mías:** la barra se achica y se corre sola para no tocar la etiqueta ni el precio (lo encontró la prueba visual con el grial de NES, USD 3.000.000); mosaico solo con 6 o más cajas; orden del mosaico barajado de forma determinista; las siluetas de la barra conservan el ancho real de su caja para que no se mueva.
- **Incidente:** al revisar con drivers reales, el de `ps1-top-peores` sobrescribió `docs/pautas/pauta-ps1-top-peores.md` en el repo principal con una versión vieja; se restauró a lo commiteado (`ecf6fdc`). Los drivers escriben pautas y JSON en el repo principal: no usarlos para probar.

## 2026-11-03 — Gráfica nueva aplicada a los rankings sin publicar
- **Decisión de Luis:** aplicar la gráfica nueva a los rankings no publicados, incluido PS1 Top Peores. Se migraron 24 decks (lista en `CLAUDE.md`), según el estado de YouTube del 30 de octubre.
- **Cómo:** con `scripts/aplicar_grafica_nueva.py`, que parchea el HTML commiteado. Regenerar desde los drivers de `.cache` se descartó: están desactualizados (los de Top Peores no traen las notas largas) y habrían hecho perder contenido.
- **Hallazgos de la medición sobre los decks reales:** los chips de metadatos largos (listas de fuentes en Top Peores) empujaban al TarroVision hasta 59 px hacia abajo; ahora los chips solo se usan si caben en 2 filas y si no queda la línea de metadatos de siempre. Con eso, en los 24 decks el TarroVision queda idéntico al clásico y la barra a 124 px o más de la etiqueta y del precio.
- **Incidente en la revisión:** un corte mal hecho de un driver ejecutó su llamada a `build()` y reescribió HTML de Top Peores en el worktree; se restauró con git antes de continuar. Ya antes un driver había sobrescrito una pauta del repo principal (restaurada).

## 2026-11-06 — Fase 5: el canal deja de contener código de herramientas
- **Decisión de Luis:** separar los chats de trabajo: el canal es contenido; TarroDL, TarroStudio, TarroBot y TarroLauncher viven en `D:\Recursos Retrotarros\TarroTools\` con repo propio y se mejoran en sesiones aparte (ver `docs/tarrobot/plan-separacion-tarrobot-studio.md`).
- **Qué se quitó de este repo:** 18 scripts del panel y del teaser/short (auto_respond, capcut_ready, generate-teaser, llm_resolver, message_store, obs_*, social_manager, tarrobot-live, tarrobot-probar-voces, tarrobot-tray, tarroshort_*, tarroteaser, teaser_jobs), `scripts/connectors/`, `installers/tarrobot-studio/`, `Iniciar-TarroBot.bat` y el handoff viejo de TarroBot Studio. Todo sigue en el historial de git y vivo en el repo de su herramienta.
- **Qué se quedó:** `tarrobot.py` (lo usan branding y propuestas de YouTube), `capture-slides.py` y `_studio_layout.py` (los usan los generadores de decks), y las plantillas, recetas y base de datos de TarroBot que `tarrobot.py` necesita.
- **Sync:** `sync-tarrobot-to-drive.ps1` pasó a llevar solo datos del canal; el panel se publica con `publicar-en-drive.ps1` de TarroStudio. De paso se corrigió un error de la guarda del PR 14: `studio\templates` y `data\tarrobot-database.json` habían quedado con un tabulador en vez de la barra y no se protegían.
- **No se movió el Drive** (`Studio\Tarrobot` sigue igual): el estudio no se puede probar desde el PC de edición.

## 2026-11-10 - Gráfica nueva de las colecciones
- **Decisión de Luis:** aprobó el rediseño visual de las colecciones (maquetas con datos de NES) y dio el dale para implementar el arreglo del generador (Fase 0) y la gráfica nueva (Fase 1). Reforge de colecciones y colecciones nuevas quedan por decidir.
- **Hallazgo:** `coleccion_deck.py` estaba roto desde el retiro del 2026-10-21: su base era el HTML publicado de N64. Los drivers de N64 y SNES se perdieron (vivían en `.cache/`). Arreglo: base versionada en `studio/templates/_base-coleccion.html` y datos en `data/colecciones/*.json`.
- **Verificación:** el generador clásico con la base restaurada produce HTML idéntico al del generador original (probado con datos de prueba, NES y N64). El deck de NES publicado ya difería en tamaños de fuente porque la base se ajustó después; no se intentó reproducirlo.
- **Gráfica nueva:** opt-in con `grafica="nueva"` (`scripts/coleccion_grafica.py`), solo colecciones nuevas o reforjadas. 22 pruebas de HTML y 2 visuales.
- **Pendiente:** cajas de las joyas (69 entre NES, N64 y SNES) y fotos de hardware; la slide RAREZAS (periféricos) del SNES; el SNES publicado decía "panorama N64" en el cierre (en el JSON quedó "SNES").

## 2026-11-10 - Reforge de la colección NES
- **Decisión de Luis:** NES es la primera colección reforjada con la gráfica nueva.
- **Hecho:** deck con 17 slides y 17 de 18 cajas reales (10 reutilizadas de rankings, sagas y shorts; 7 bajadas de Wikipedia; Silent Service sale con placa porque la única caja que hay es la de Apple IIGS). Capturas generadas, lista de paneo, kit de YouTube y discusión restaurados del historial y actualizados.
- **Correcciones de datos contra el CSV:** el chip de editor es siempre el editor (R.C. Pro-Am: Nintendo; Captain Skyhawk: Milton Bradley; Silent Service: Ultra Games) y el studio del balance pasa de Capcom (3 juegos) a Konami (5). El kit dejó de decir "mi colección" (la colección es del canal).
- **Por confirmar:** años de Dragon's Lair, 8 Eyes, WWF King of the Ring y Silent Service (marcados en las notas del deck); fotos del hardware; video del "Sigue con"; qué pasa con el video original de junio.
- **Cambio de proceso:** `fetch_boxart_wiki.py` ya no envía un correo personal en el `User-Agent` y acepta `dst_dir`.

## 2026-11-10 - Reforge de la colección N64
- **Decisión de Luis:** reforjar N64 y SNES con la gráfica nueva (después de NES). Este es el de N64.
- **Hecho:** deck de 21 slides con las 24 cajas reales (16 reutilizadas de rankings, sagas y curaduría; 8 bajadas de Wikipedia), lista de paneo con los 58 juegos por categoría (nueva), capturas, kit y discusión actualizados.
- **Cambio de la gráfica:** las cajas de N64 son apaisadas; el módulo ahora respeta la proporción real de cada caja (miniaturas con alto común que entra en la tarjeta, caja del triple vertical hasta 215 px de alto o apaisada hasta 235 de ancho), la etiqueta "EN LA COLECCION" pasó a una fila propia y los títulos con palabras largas bajan a 28 px. El deck de NES se regeneró con estos ajustes.
- **Datos corregidos:** ISS 2000 pasó de 1999 (Japón) a 2000 (NTSC USA); Rogue Squadron con título completo; studio del balance Rare con 9 juegos; se quitaron afirmaciones sin respaldo de las descripciones del hardware.
- **Por confirmar:** año de Donald Duck: Goin' Quackers (N64); fotos del hardware (6 equipos); video del "Sigue con"; qué pasa con el video original de junio.

## 2026-11-11 - Reforge de la colección SNES
- **Decisión de Luis:** reforjar SNES con la gráfica nueva (la última de las tres en rango, después de NES y N64).
- **Hecho:** deck de 23 slides con las 27 cajas reales (NTSC USA, revisadas en mosaico), lista de paneo con los 110 juegos por categoría (nueva), capturas, kit y discusión restaurados del historial y actualizados. El reparto de los 110 juegos en las 9 categorías se reconstruyó respetando los conteos del deck publicado (32, 17, 14, 12, 10, 9, 8, 5, 3), porque el HTML viejo no guardaba qué juego iba en cada una.
- **Cajas:** 26 vienen de `thumbnails.libretro.com` (cajas NTSC USA de 512 px, a JPG) y RPM Racing de Wikipedia. Wikipedia trajo el afiche arcade o un logo en Street Fighter II, Mortal Kombat II y Killer Instinct, y la caja equivocada en Tetris 2; por eso se usó libretro para todas y se dejó de reutilizar las cajas de rankings y sagas.
- **Datos corregidos contra el CSV y Wikipedia (NTSC USA):** años de Super Mario World (1991), A Link to the Past (1992), Mystical Ninja (1992), F-Zero (1991) y Wild Guns (1995); chip de editor = editor real (Nintendo en DKC, Killer Instinct, Super R-Type, Super Mario RPG y Super Tennis; Acclaim en Mortal Kombat II y NBA Jam T.E.; Tecmo en Aero Fighters; X-Men: Mutant Apocalypse como Capcom aunque el CSV diga Avalon Hill); balance con EDITOR Nintendo (22 juegos). El cierre ya no dice "panorama N64".
- **Periféricos:** la slide RAREZAS del deck publicado (Super Scope y Super Game Boy) se resolvió con tarjetas de hardware (SNES, SNES Donkey Kong Set, SNES Classic, Super Game Boy). La Super Scope física no está en el CSV. Decisión mía a confirmar con Luis.
- **Cambio de proceso:** `coleccion_deck._escribir_lista_md` acepta `joyas[].juego` (título exacto) para marcar la joya en la lista de paneo cuando su título va abreviado.
- **Por confirmar:** fotos del hardware (4 equipos); video del "Sigue con"; qué pasa con el video original de mayo; reparto de los juegos de frontera entre categorías.

## 2026-11-13 - Infravalorados pasa a llamarse Joyas ocultas
- **Decisión de Luis:** el formato "Infravalorados" (ranking de calidad sin precios) se llama ahora **Joyas ocultas**. Ninguno de los 4 decks estaba grabado ni programado, así que el cambio llega también al texto en pantalla.
- **Alcance (todo, slugs incluidos):** `snes`, `ps1`, `mega-drive` y `gamecube` pasaron de `<consola>-infravalorados` a `<consola>-joyas-ocultas`; carpeta `studio/rankings/infravalorados/` a `studio/rankings/joyas-ocultas/` (HTML e imágenes); pautas, discusiones y kits de YouTube con el slug nuevo; `title` y `hdr-tag` de los decks ("... · JOYAS OCULTAS"); capturas regeneradas; carpeta de Drive `Rankings\Joyas Ocultas` (mapeo agregado en `Get-DriveCategoryPath` de `sync-to-drive.ps1`). Los drivers locales de `.cache` también cambiaron de nombre.
- **Colisión con N64:** `n64-joyas-ocultas` (curaduría de 10 olvidados Metacritic 84+ de la colección) queda como caso previo en `studio/curaduria-n64/`, sin tocar. `_studio_layout.EPISODE_CATEGORY_RULES` lo excluye de la regla nueva con un lookahead (`^(?!n64-)...-joyas-ocultas$`). `psvita-joyas-ocultas`, hoy solo idea, caería en `rankings/joyas-ocultas`.
- **Se dejó igual a propósito:** la palabra "infravalorados" como adjetivo en las etiquetas de búsqueda de los kits (la gente busca así), la bitácora anterior a esta fecha, las specs y planes de `docs/superpowers/`, y la pauta de N64 (usa el adjetivo).
- **Notas ocultas:** los textos de teleprompter de `xbox-top-mundial` y `snes-top-precios` que nombraban el formato se actualizaron (no cambian lo que se ve en pantalla).
- **Arreglo del hueco entre la caja y el "POR QUE" (2026-11-14, Luis):** en los decks con layout de caja alta o ancha la fila de la caja era `1fr` y la caja se topaba en `--bh`, así que en 1080p quedaba un hueco grande entre la caja y el texto (venía desde el layout de cajas grandes del 23 de octubre, no del renombre ni de la gráfica nueva). `top_deck._box_css` ahora usa filas `auto auto 1fr`, caja de `min(--bh, 40vh)` y el "POR QUE" pegado a la caja, llenando hasta abajo con el texto centrado. Aplicado solo a los 4 decks de Joyas ocultas con `scripts/arreglar_hueco_cajas.py`; los otros 26 decks con layout de caja (8 Top Mundial, 10 Top Precios, 8 Top Peores) se parcharon el mismo día por pedido de Luis, con capturas regeneradas (ninguno de los grabados: SNES Top Peores y PS1 Top Mundial no usan ese layout). Los hashes de `golden.json` se actualizaron porque los fixtures de prueba usan layout de caja.
- **Pulido del layout de caja (2026-11-14, Luis: "que se vea bonito"):** la caja ancha pasó a `--bh` x 1,12 (`CART_K` en `top_deck.py`) y el "POR QUE" de los layouts de caja se ajusta solo al panel con un `<script id="g-fit">` (`FIT_JS`): arranca en 40 px y baja hasta 32 px (el mínimo de TV de siempre) si el texto no cabe. Aplicado a los 30 decks con caja grande (los 4 de Joyas ocultas incluidos) con `scripts/arreglar_hueco_cajas.py --todos --aplicar` (idempotente: actualiza decks sin parchar, con la primera versión o ya al día). `aplicar_grafica_nueva.py` y la regex de `generar_top` reconocen el script. Revisado a 1920x1080: 0 superposiciones y 1 slide a 2 px del contenedor (Mega Drive Top Peores).

## 2026-11-18 - Especial de juegos de película (mejores)
- **Decisión de Luis:** un especial multi-consola (prefijo `retro-`, carpeta `studio/specials/`) con dos episodios independientes, los mejores y los peores juegos basados en películas. No es un ranking por consola (ya existen y se repetirían) ni por década (los 80 no llenan un top de mejores). Se arma primero el de los mejores, un solo top 10 de todas las épocas.
- **Reglas cerradas:** juego de película = adapta una película concreta o salió atado a su estreno (live action o animada), no series de TV ni cómics sin película ni juegos que solo comparten universo; una entrada por película y por franquicia; repetidos con rankings por consola con tope de 2 por episodio (hoy solo GoldenEye); corte de época hasta 2006; sin rótulo "Parte N".
- **Orden:** nota agregada de la versión en pantalla (Metacritic o GameRankings); sin agregador se promedia la crítica de época; bandas de nota (88 o más, 84 a 87, 80 a 83) y legado dentro de cada banda. Al verificar, Aladdin subió al #2 (sobre Riddick, porque dentro de la banda manda el legado) y King Kong bajó al #10; la cifra "EGM 31/40" de The Lion King era de Game Gear y se reemplazó por las notas de SNES.
- **Cambio de generador:** `top_deck.generar_top` acepta `consola` por juego (caja, chips y fallback), con 3 pruebas nuevas en `test_top_grafica.py` y hashes de `golden.json` sin cambios.
- **Segundo top de mejores:** condicional a que el banco de reservas llegue a 10 con nota sobre 75; hoy hay 6 dentro del corte de 2006 y 3 de ellos repiten película o franquicia del primer top. Si sale, va como episodio independiente con título propio.
- **Por confirmar con Luis:** Aladdin en el #2 (el promedio ~88 es estimación nuestra), Riddick y The Warriors como "juego de película", y la playlist del "Sigue con" (el kit usa Rankings).

## 2026-11-20 - Especial de juegos de película (peores)
- **Capítulo B del especial:** `retro-peliculas-peores` (carpeta `studio/specials/`), independiente del de los mejores, con las mismas reglas de entrada (película concreta o salida atada a su estreno; sin series de TV ni juegos que solo comparten universo; corte 2006; un juego por película; ninguno repetido con el episodio de los mejores).
- **Orden:** como no hay Metacritic de los peores, se cuenta en cuántas de 12 listas de crítica aparece cada juego (GamesRadar, WatchMojo 20 y 10, Shortlist, Entertainment.ie, Attack of the Fanboy, TheTopTens, WhatCulture, VidaExtra, Richard Lewis, TheGamer y WatchMojo PS2). Se cuenta solo como entrada propia y se unen versiones de la misma película. Desempate: posición en la lista de GamesRadar. Resultado: E.T. 10, Charlie's Angels 9, Back to the Future 8, Fight Club 7, Street Fighter 6, Bad Boys 6, Catwoman 6, Total Recall 5, Friday the 13th 5, Tomorrow Never Dies 5.
- **Excluidos con razón:** Superman 64 (serie animada), Star Wars: Masters of Teras Kasi y Jaws Unleashed (solo comparten universo), Ghostbusters (por película cuentan 2 y 2; el resto de las menciones es el juego de 2016), y todo lo posterior a 2006. Con 4 listas quedaron Robocop (2003), Home Alone y Enter the Matrix.
- **Por confirmar con Luis:** E.T. y Friday the 13th ya son el #1 de los Top Peores de Atari 2600 y NES (aquí cuentan por la película); Friday the 13th adapta la saga y no una película concreta; Tomorrow Never Dies como #10 (crítica mixta, más de 3 millones vendidos).

## 2026-12-02 - Pack de rankings de Xbox 360: Top Mundial
- **Encargo de Luis:** pack de rankings de Xbox 360 en una sesión aparte (junto a tres reseñas nuevas en otras sesiones). Composición propuesta, a confirmar: Top Mundial, Top Precios, Top Peores y Joyas ocultas, un ranking por sesión.
- **Hecho:** `xbox360-top-mundial` con gráfica nueva, letra grande para TV, caja alta y notas ocultas de 440 a 500 palabras por juego. Orden por la nota Metacritic de la versión Xbox 360 (lista de 300 juegos): GTA IV (98), Skyrim, BioShock y Mass Effect 2 (96), Red Dead y Portal 2 (95), Gears of War, Call of Duty 4, Arkham City y Halo 3 (94). Desempates por premios de Juego del Año.
- **Decisiones mías, por confirmar con Luis:** (1) los lanzamientos simultáneos en 360, PS3 y PC se quedan en el Top de Xbox 360, el que se arma primero; (2) The Orange Box (96) queda fuera porque trae Half-Life 2, que ya está en el Top de Xbox, y entra Portal 2; (3) Halo 3 queda #10 dentro de la banda de 94.
- **Fuentes:** Metacritic (lista y fichas) y Wikipedia por juego; ventas y premios son una sola fuente y quedan como "por confirmar". Cajas de Wikipedia (9) y Libretro (Portal 2).


## 2026-12-02 - Pack de rankings de Xbox 360: Top Peores
- **Hecho:** `xbox360-top-peores` (gráfica nueva, caja alta, letra grande para TV, notas ocultas de 460 a 560 palabras por juego, `.tarrobot.json`, pauta, discusión y kit). Orden por la nota Metacritic de la versión Xbox 360, de menor a mayor, con las listas de peores de la prensa (WatchMojo, TheGamer, SVG, Maxim, 247 Wall St, GamingBolt, Game Informer, N4G y TheTopTens) como filtro de entrada: Ride to Hell (19), Fast & Furious: Showdown (22), Leisure Suit Larry: Box Office Bust (25), Rambo (28), Rogue Warrior (28), Bomberman: Act Zero (34), Steel Battalion: Heavy Armor (38), DARK (38), Sonic 2006 (46) y Aliens: Colonial Marines (48).
- **Cómo se leyó Metacritic:** la lista `?page=N` solo ordena de mayor a menor nota; las más bajas están en las páginas 30 a 34 (1.672 juegos con nota). No hay orden ascendente.
- **Decisiones confirmadas por Luis el 2026-12-02:** solo juegos de disco (Yaris 17, Double Dragon II 17 y Amy 25 quedan fuera por ser descargables); empates 28 y 38 por cantidad de listas; Sonic 2006 se juzga aquí aunque está en la saga de Sonic; cajas europeas en Ride to Hell, DARK y Leisure Suit Larry (Wikipedia no trae la NTSC USA).
- **Fuentes y límites:** ventas y premios de Wikipedia (una fuente, "por confirmar"); la lista de TheGamer solo se leyó del #25 al #16; el IGN 2,5 de Fast & Furious se dejó fuera de pantalla por no verificarse.
- **Trampa de red:** Wikimedia devolvió 429 a un cliente con identificación de navegador; con un nombre genérico de script funcionó. Las cajas se bajaron una a una con pausas de 15 s.

## 2026-12-03 - Pack de rankings de Xbox 360: Top Precios
- **Hecho:** `xbox360-top-precios` (gráfica nueva, letra grande para TV, notas ocultas de ~3 minutos por juego, `.tarrobot.json`, pauta, discusión y kit). Top 10 retail por CIB NTSC USA (Dark Souls II Collector's 153 a Fallout 3 Survival 545), tres rarezas no-retail (Dead Rising 2 High Stakes, Kingdoms of Amalur Signature, Dead Space Ultra Limited) y grial Xbox 360 Simpsons Console (13.000). Cruce de datos del mismo día con ventas de eBay: el Call of Duty: WaW Box Set (antes #1) salió por tener solo dos ventas completas; entró MW2 Prestige como #8.
- **Criterio:** en Xbox 360 lo caro son las ediciones especiales, así que el retail son ediciones; lo no-retail es lo que se vendió solo en la tienda del editor o se regaló. Una entrada por franquicia y nada repetido del Top Mundial ni del Top Peores (GTA IV Special Edition y Halo 3 Legendary quedaron fuera).
- **Decisiones mías, por confirmar con Luis:** el grial es hardware (opción B: grial de software = Dead Space Ultra Limited); Dark Souls II está también en Joyas ocultas; cajas como fotos de producto.
- **Fuentes y límites:** PriceCharting (fichas leídas el 2026-12-03) y Wikipedia por juego. Tras el cruce quedan frágiles: la Signature de Amalur (sin ventas de completa, 414 es estimación), la ficha de Metal Gear Rising (290 contra mediana 230) y el reparto 95/5 de la consola. Lección: PriceCharting puede mostrar un precio de una sola venta (el Box Set) o una estimación sin ventas; leer siempre la lista de ventas de la ficha.
- **Trampas de esta sesión:** la herramienta del navegador bloquea salidas que parecen datos de cookies o query strings (hay que recortar el texto devuelto); no ejecutar JS largo en la página (timeout de 45 s); Wikimedia con nombre genérico de script y pausas.

## 2026-12-03 - Pack de rankings de Xbox 360: Joyas ocultas
- **Hecho:** `xbox360-joyas-ocultas` (gráfica nueva, caja alta, letra grande para TV, notas ocultas de 454 a 550 palabras por juego, `.tarrobot.json`, pauta, discusión y kit). Orden por la nota Metacritic de la versión Xbox 360 (lista leída el 2026-12-03); el olvido solo desempata.
- **Decisiones mías, por confirmar con Luis:** "oculto" excluye lo ya canon (Street Fighter IV, Fallout 3, The Walking Dead, Far Cry 3, Assassin's Creed II quedan de reserva); XBLA fuera; Rock Band 3 como #1; ocho cajas son carátula neutral de Wikipedia (Bayonetta vino de Libretro por GitHub).
- **Fuentes y límites:** ventas y premios de Wikipedia (una fuente, "por confirmar"). Wikimedia devolvió 429: descargas una a una con pausas de 15 s y nombre de cliente genérico.

## 2026-12-03 - Xbox 360 Joyas ocultas: verificación cruzada antes de grabar
- **Pedido de Luis:** cruzar notas, fechas, ventas y premios antes de grabar.
- **Confirmado:** las diez notas de Metacritic de la versión Xbox 360 (página de plataforma, de 30 a 95 reseñas); Fable II 21 oct (NA) y 24 oct (UK); NPD de Deus Ex y Fable II; BAFTA de Fable II; Famitsu de Bayonetta y Dark Souls II; Golden Joystick de Dark Souls II; AIAS de Forza 3 y Dead Space 2; primera semana de Ghost Recon (Ubisoft); Kotaku y PC Gamer para XCOM; cierre propuesto de Lionhead (7 mar 2016); Rayman Legends Retold retrasado al 3 dic 2026.
- **Cambió en pantalla:** se sacó lo que solo estaba en Wikipedia (cita de Edge en Rayman Legends, GameTrailers 9,9 y la venta más rápida en Ghost Recon, cuatro Juego del Año de XCOM, la frase de Joystiq en Rock Band 3); Deus Ex pasó de Norteamérica a Estados Unidos; chip de Ghost Recon: Ubisoft Paris.
- **Sigue dudoso:** día exacto de Ghost Recon, empates editoriales en 90 y 89, ventas y premios solo en notas, OpenCritic no disponible como segunda fuente de notas (parcial con GameRankings de Wikipedia).

## 2026-12-15 - Template TarroVision rehecho y comparativa nueva en reseñas

- **Template TarroVision:** se borraron la portada y el divisor y todo el texto de relleno (al editar quedaba debajo). Ahora es un menu de 13 slides con las TV llenando el espacio y las etiquetas de nombre vacias. Variantes nuevas elegidas por Luis: 4 y 6 canales (4:3 y 16:9), 1 grande 4:3 + 4 a los lados y 1 grande 4:3 + 3 a la derecha (nombre horizontal si cabe). La de 1 + 5 se descarto: las chicas no se leen en el celular. → `studio/templates/_template-tarrovision.html`.
- **Comparativa de reseñas:** pasa al estilo del template (solo el titulo COMPARATIVA, TV a todo el ancho, VS como insignia), 4:3 hasta la generacion de PS1 y 16:9 despues. Aplicada a las 30 reseñas sin publicar. → `scripts/comparativa.py`, `CLAUDE.md` § Reseñas.
