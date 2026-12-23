# Retrotarros — Claude Code Project Instructions

> Lee este archivo completo antes de cualquier acción. Después lee `HANDOFF.md`, `docs/modus-operandi/` y los docs relevantes al escenario.

> **`docs/modus-operandi/`** = memoria + convenciones de estilo que no caben acá en detalle: el estilo VIGENTE de los TarroShorts (`convenciones-tarroshorts.md`) y la bitácora cronológica de decisiones (`bitacora-decisiones.md`). Fuente canónica en el repo, respaldo al Drive.

## Ubicaciones canónicas (importante)

Todo el material Retrotarros vive bajo `D:\Recursos Retrotarros\`:

| Ruta canónica | Contenido |
|---|---|
| `D:\Recursos Retrotarros\repo\` | **Este git repo.** Clone de `github.com/LuisGaticaJerez/Retrotarros`. |
| `D:\Recursos Retrotarros\Drive\` | **Junction** a `G:\Mi unidad\` — espejo del Google Drive. Operaciones internas siguen usando `G:\Mi unidad\Studio\` (es el mismo lugar via Drive Desktop). |
| `D:\Recursos Retrotarros\videos\` | Source MP4s (gameplays largos, GoPro studio sessions, B-roll bruto). |
| `D:\Recursos Retrotarros\videos\clips\` | Clips B-roll cortos generados por `scripts/extract-broll.ps1` (carpetas `clips-<slug>\`). |
| `D:\Recursos Retrotarros\RETROTARROS\` | Material crudo de grabación GoPro. |
| `D:\Recursos Retrotarros\Cap NN - <título>\` | Proyectos DaVinci por episodio. |
| `D:\Recursos Retrotarros\musica\` `Imagenes\` | Audio y B-roll de imágenes. |

**El repo NO está más en OneDrive.** El backup es GitHub (`master` siempre pusheado). No buscar el repo en `C:\Users\Balbr\OneDrive\Documentos\GitHub\Retrotarros\` — esa ubicación queda obsoleta.

## Herramientas del canal: viven en repos propios (separación, 2026-11-06)

El código de las herramientas ya NO está en este repo; este repo es solo contenido (pautas, HTML del estudio, docs, datos, generadores de decks/reseñas). Cada herramienta tiene su repo en `D:\Recursos Retrotarros\TarroTools\` y su propio `HANDOFF.md`: **el trabajo sobre una herramienta se hace en su repo, en una sesión aparte**.

| Herramienta | Repo (GitHub, privado) | Qué es |
|---|---|---|
| **TarroDL** | `TarroTools\TarroDL` | Descargador, clips B-roll, **TarroTeaser**, **TarroShort** y **CapCut Ready**. |
| **TarroStudio** | `TarroTools\TarroStudio` | Panel de streaming: OBS, chat, recetas, cola de pauta. Hoy contiene el TarroBot del panel (`tarrobot-live.py`). Se publica al Drive con su `publicar-en-drive.ps1`. |
| **TarroBot** | `TarroTools\TarroBot` | La mascota como herramienta propia: hablar en pantalla, exportar MP3, grabar video con un texto. |
| **TarroLauncher** | `TarroTools\TarroLauncher` | Ventana que abre y revisa las demás. |
| TarroOBS | `TarroTools\TarroOBS` | Archivado: su código quedó dentro de TarroStudio. |

Plan completo, contrato entre herramientas y estado: `docs/tarrobot/plan-separacion-tarrobot-studio.md`. Se quedan aquí: `scripts/tarrobot.py` (núcleo que usan `branding_tarrobot`, `youtube_propuesta` y el reparto de branding), `capture-slides.py` y `_studio_layout.py` (los usan los generadores de decks), y las plantillas, recetas y base de datos de TarroBot mientras `tarrobot.py` siga aquí. **No crear scripts de herramientas en este repo.**

## TarroTeaser — generador automático de teasers

**Comando atajo:** cuando Luis dice **"hacé el teaser con el tarroteaser"** o **"corré el tarroteaser"**, esto significa ejecutar:

```bash
python "D:\Recursos Retrotarros\TarroTools\TarroDL\tarrodl_taller\teaser\tarroteaser.py" <ruta-al-video-master.mp4> --slug <slug-del-episodio>
```

(Desde 2026-11-06 el script vive en TarroDL; también se usa desde su pestaña TARROTEASER.)

**Qué hace:** genera un teaser CRUDO vertical 1080×1920 con 5 cortes concatenados:
1. **Inicio divertido** del primer tercio del video
2. **3 highlights** del centro (top score keywords)
3. **Clímax** según el tipo de episodio (auto-detectado del slug)

Output: `D:\Recursos Retrotarros\Drive\Studio\<slug>\teasers\<slug>-tarroteaser-YYYYMMDD.mp4`

**Tipos de episodio auto-detectados:**
| Slug contiene | Tipo | Clímax que busca |
|---|---|---|
| `top-mundial` o `ranking` | `ranking` | "número uno", "el primero" |
| `top-precios` | `top-precios` | "el más caro", "valor récord" |
| `top-peores` | `top-peores` | "el peor", "game over" |
| `archivo` | `archivo` | "valor total", "vale la colección" |
| `joyas` | `joyas` | "la joya", "infravalorado" |
| `vs-mundo` o `retrotarros-vs` | `vs-mundo` | "puntaje final", "ganó Koko/mundo" |
| `hardware-raro` | `hardware-raro` | "más raro", "única" |
| `no-latam` | `no-latam` | "nunca llegó", "exclusivo Japón" |
| (otro) | `generic` | despedida "vemos", "apóyenos" |

**Cómo lo edita Luis:** importa el MP4 en **CapCut** (preferido) → agrega su intro + outro + lower-thirds + música a gusto. El script entrega solo los cortes, el editor humano hace el polish.

**Limpiar música de fondo del master:** el audio del teaser viene del master con su música embebida. Para aislarla, aplicar **"Voice Enhancement"** o **"Noise Reduction"** de CapCut sobre los clips importados. NO se hace en el script (probamos Demucs pero requiere torchcodec + ffmpeg full-shared build, no vale la pena vs CapCut nativo).

**Generar proyectos CapCut programáticamente:** investigamos cómo automatizar la creación de proyectos `.draft` con Voice Enhancement + lower-thirds + intro/outro pre-cargados. **Pausado** porque el ROI no se justifica para cadencia ~1 teaser/semana. Findings completos en `docs/notas/capcut-automation-research.md` por si en el futuro queremos retomar (3+ teasers/semana o producto SaaS).

**Stack:**
- Whisper local (modelo `small`, 244MB) con cache en `.cache/whisper/` para iteraciones rápidas
- ffmpeg para corte + vertical 1080×1920 con blur background
- Sin OpenAI API, sin internet (Whisper corre local)

**Script complementario:** `generate-teaser.py` (hoy en el repo de TarroStudio, `scripts/`) es la versión "todo incluido" (overlays, intro, outro VHS card, música 8 Bits Rock, trivia card). Queda como backup para cuando quieras un teaser completo sin editar. TarroTeaser es la opción por defecto.

## Qué es esto

Canal de YouTube en español sobre **Nostalgia + Juegos + Música** (retrogaming + batería). Proyecto chileno. Ver `docs/canal/proyecto.md` para contexto completo.

> **Tagline público canónico:** `Nostalgia + Juegos + Música`. Es lo que va en banners, gráficas de inicio/fin, headers de pautas y cualquier touchpoint visible al público. Internamente seguimos describiendo el formato como "retrogaming + batería" porque eso describe la mecánica (juegos retro + Koko tocando), pero el tagline al público es el de arriba.

## Protagonistas

- **Luis Balbrigame** — rigor histórico, investigación, estructura narrativa. Cámara en lane Luis.
- **Coco** (Jorge "Coco" Yarur) — toca batería; cámara en lane Coco y episodios largos. El nombre correcto es **Coco** (docs/archivos viejos lo llaman "Koko" — quedó como nombre heredado).

### REGLA — La colección es de RETROTARROS, no de una persona (Luis, 2026-06-15)

El **dueño de la colección es Retrotarros** (el canal/estudio). Luis y Coco son los **presentadores**, no los dueños. Por eso, en pantalla, guion, notas y copies:

- Se habla de **la colección de Retrotarros**: tags **"EN LA COLECCIÓN" / "NO ESTÁ EN LA COLECCIÓN"**, y frases tipo "esto lo tenemos / esto nos falta".
- **NUNCA** "Coco lo tiene", "a Coco le falta", "la colección de Coco". La posesión es del canal, no de una persona.
- El presentador es **Coco** (no "Koko"). Los slugs/archivos heredados (`coleccion_koko.csv`, clase CSS `koko-tag`) son paths internos y **no** se renombran por ahora; la regla aplica al texto visible/hablado.

### REGLA — Formatos discontinuados: NO recrear (Luis, 2026-08-11)

Los formatos **"archivo-koko"** (colección completa de una consola sin curaduría) y **"retrotarros-vs-mundo"** (game show Coco vs crítica mundial) están **discontinuados** — ya no existen en el canal. Todo su contenido (pautas, discusiones, descripciones, HTML del estudio, imágenes, capturas) fue eliminado del repo y del Drive el 2026-08-11.

**No generar nunca más episodios con estos formatos**, ni siquiera por error al replicar un arco de consola completo (ej. al armar N64/PS Vita para una consola nueva no incluir "archivo" ni "vs-mundo" en la lista de episodios del arco). Si algún doc viejo (arcos, inventario, discusiones de episodios hermanos) todavía menciona alguno de los dos como "próximo episodio" o "hermano del arco", es referencia obsoleta — corregirla, no seguirla.

## REGLA INMUTABLE — Tono y lengua

**Aplica a TODO** lo que Claude produce en este proyecto: HTMLs, copies para YouTube/TikTok/IG, capturas, capciones, commits, y **también el chat con Luis aquí mismo**. No solo al output que va para el público — también las explicaciones, listas y resúmenes que le doy a Luis tienen que estar en chileno neutro.

**Reglas concretas:**

- **Español chileno neutro con tuteo.** Usar "tú/tienes/quieres/dime/puedes/sabes". Marcas chilenas suaves OK: "po", "te tinca", "mira", "fíjate", "espérate", "déjanos", "suscríbete", "tení".
- **Sin voseo argentino/rioplatense.** Prohibido: "vos sabés", "tenés", "querés", "decime", "pegás", "navegás", "armás", "bajás", "fijate" (con voseo), "che".
- **Sin mexicanismos.** No "órale", "güey", "chido", "ándale".
- **Sin españolismos.** No "vale", "tío", "guay", "molar".
- **Sin tildes en tildes débiles** (á/é/í/ó/ú → a/e/i/o/u) en los HTMLs y outputs públicos. En chat con Luis pueden ir tildes (decisión de Luis: si pide aplicar también al chat, sí; si no, el chat puede tener tildes para legibilidad).
- **EXCEPCIÓN TarroBot (TTS):** los textos que reproduce TarroBot por voz (Edge TTS) SÍ deben llevar tildes correctas + números en palabras ("20 mil" en vez de "20,000"). Sin tildes, Edge TTS no pronuncia bien las palabras. Aplica a: prompts de Claude en `scripts/tarrobot*.py`, listas hardcoded (SALUDOS_GEEK, DESPEDIDAS_CORTAS, CATCHPHRASES), respuestas pregeneradas de `/api/precio`, y cualquier texto que vaya a edge-tts. Los HTMLs y assets visuales del canal siguen sin tildes (regla general).
- **EXCEPCIÓN kits de publicación YouTube (`docs/descripciones/descripcion-*.md`) — Luis 2026-07-29:** la descripción/título/comentario fijado que se pega directo en YouTube SÍ lleva tildes y Ñ correctas ("años", no "anios") — es prosa normal para el público, no un HTML con límite visual. Solo los HTML on-screen del canal (rankings, colecciones, reseñas, sagas, shorts) van sin tildes débiles. Se encontró voseo argentino real ("elegís vos", "defendés") colado en varios kits de TarroShorts — repasar cada kit nuevo con cuidado antes de entregarlo, el chileno neutro con tuteo aplica igual acá.
- **Registro conversacional.** Dos chilenos en un café, no locutores de noticiero.
- **Si el output sale con marcas regionales equivocadas → corregir y reescribir.** No usar "boludo", "che", "vamos a tirarle" en sentido argentino.

Si Luis señala que sonaste argentino → disculparte breve, reescribir el último mensaje en chileno neutro, y seguir aplicando la regla.

## Formatos

Ver `docs/canal/formatos.md` para estructura de producción (bloques, tiempos). Ver
**`docs/canal/inventario-contenido.md`** para el inventario real de qué tipos de video existen,
grounded en las playlists del canal de YouTube (`@Retrotarros`) — cuál está publicado,
armado sin subir, o solo definido como formato. Revisar ese doc antes de asumir qué
formatos tiene el canal; se desactualiza rápido y no hay que reconstruirlo solo desde
`studio/` (eso da una lista incompleta — confirmado 2026-07-21).

Resumen de formatos:

- **Episodios largos** (15–25 min): 5 bloques, cierra con Koko tocando en batería. Cadencia: 1 cada 10–12 días. Sub-tipos con playlist propia en YouTube: **Rankings** (top mundial/precios por consola; **Joyas ocultas** por consola, ranking de calidad sin precios, antes llamado "Infravalorados", renombrado el 2026-11-13: `<consola>-joyas-ocultas` en `studio/rankings/joyas-ocultas/`; `n64-joyas-ocultas` es la curaduría N64 previa y sigue en `studio/curaduria-n64/`; piloto "Top Peores", los peores de una consola con tono divertido, desde 2026-10-04: ver `docs/pautas/pauta-atari-2600-top-peores.md`), **Colecciones**, **Sagas de videojuegos**, **Specials** (multi-consola, atados a fecha chilena).
- **Abriendo el tarro**: entrevista a un coleccionista invitado (no Luis/Koko) mostrando su propia colección — de lo que sea, no solo videojuegos. Kit para el invitado en `docs/abriendo-el-tarro/kit-coleccionista-abriendo-el-tarro.md`, formulario en `docs/abriendo-el-tarro/abriendo-el-tarro-google-form.gs`, template `studio/templates/_template-abriendo-el-tarro.html`.
- **Reseñas** (playlist nueva, desde 2026-07-21): un juego por video, ángulo retrospectivo ("¿envejeció bien?"), máximo 10 min, talento alterna Luis/Koko 1 y 1 (nunca juntos, nunca cierra con batería). Diseño completo en `docs/superpowers/specs/2026-07-21-resena-format-design.md`. Generador `scripts/resena_deck.py`, salida en `studio/resenas/<slug>.html` (carpeta aparte).

  **REGLA — Tono del contexto y el veredicto (obligatoria) — Luis 2026-07-29:** la reseña de Mortal Kombat generó rechazo en la comunidad por dos motivos puntuales, y la correccion aplica a toda reseña desde ahí en adelante:
  - **Contexto (`contexto_texto`):** centrarse en la propia historia del juego (su desarrollo, su época, su impacto). No convertirlo en un "vs [otro juego de la competencia]" constante — la comparación de fondo ya tiene su propio slide (COMPARATIVA) y no necesita repetirse en el contexto.
  - **Veredicto (`veredicto_resumen` / `veredicto_tag`):** nunca vender el juego "para abajo". Aunque tenga limitaciones objetivas frente a otros juegos, el enfoque siempre es la nostalgia de jugarlo y las bondades técnicas/de diseño de su época — vender el juego, no menospreciarlo comparándolo negativamente con la competencia (evitar frases tipo "no compite ni de cerca con X").

  **REGLA — Criterio de selección de candidatos (obligatoria) — Luis 2026-07-29:** al proponer juegos para reseñar, priorizar en este orden:
  1. **Nostalgia del juego** — qué tan querido/recordado es por la audiencia, por sobre cualquier otro factor.
  2. **Historia del juego** — desarrollo, anécdotas, contexto de época que den material para el slide CONTEXTO.
  3. **Diferencias tecnológicas entre versiones** — si el juego salió en 2+ consolas con diferencias gráficas/técnicas notables, mejor: da contenido natural para el slide COMPARATIVA sin depender de nombrar un juego de la competencia (evita el problema de tono de la regla anterior — comparar versiones de la MISMA obra es neutral, comparar contra otro juego invita a juicios de valor). No es un filtro excluyente: un juego mono-plataforma con mucha nostalgia e historia sigue siendo buen candidato, solo que la comparativa tendrá que buscar otro ángulo (ej. original vs secuela/remake, como Kirby's Adventure vs Dream Land).

  **REGLA — Enfoque en el juego + trama en notas (obligatoria) — Luis 2026-08-12:** probado con éxito en Super Metroid y Zombies Ate My Neighbors, aplica a toda reseña desde ahí en adelante:
  - **Ficha (slide 02, campo CONSOLA):** si el juego salió en más de una plataforma, listar TODAS en orden real de lanzamiento (no alfabético) — ej. `SNES · Sega Genesis` si SNES salió primero. Si es mono-plataforma, dejar solo esa.
  - **Notas de la ficha:** agregar SIEMPRE una línea hablada explícita de en qué consola(s) salió y cuál fue primero, **verificando también si hubo versión arcade previa** (aunque la respuesta sea "no tuvo arcade, nació directo en consola casera" — decirlo igual, es dato válido). Cruzar mínimo dos fuentes antes de afirmar fechas (regla general del canal ya aplica acá).
  - **Notas del contexto:** agregar SIEMPRE un bloque "TRAMA RESUMIDA (para llevar el hilo)" con 3-4 líneas resumiendo la historia/premisa del juego — no sale en pantalla, es solo para que el presentador pueda referenciar la trama con soltura durante jugabilidad/audiovisual/veredicto sin tener que memorizarla aparte.
  - Si el juego es multiplataforma, aprovechar eso para la COMPARATIVA obligatoria (versión A vs versión B) en vez de forzar otro ángulo; si es mono-plataforma, la comparativa sigue buscando otro ángulo (secuela, entrega anterior de la saga, etc., como ya decía la regla de candidatos).

  **REGLA — Contexto de época: resumen breve en pantalla (obligatoria) — Luis 2026-08-20:** pasó dos veces en el mismo mes (Top Gear, Pokémon Rojo/Azul) que el `contexto_texto` creció hasta sentirse abrumador para el espectador. Desde ahora, en toda reseña nueva:
  - `contexto_texto` (el bloque que sale en pantalla, slide CONTEXTO DE EPOCA) va corto: apuntar a **2 oraciones, ~50-70 palabras**. Lo valioso para el espectador cabe ahí — no hace falta meter cada dato que se investigó.
  - Cualquier detalle que se corte para lograr ese largo **no se descarta, se mueve a las notas** (`notas.contexto.lineas`, primera línea) — mismo patrón ya usado para Top Gear y Pokémon: nada de información se pierde, solo se saca de la pantalla.
  - Antes de cerrar una reseña, releer el `contexto_texto` en voz alta: si suena a párrafo de ensayo en vez de a gancho hablado, está largo — cortar.

  **REGLA — Notas de jugabilidad: mecánicas reales del juego (obligatoria) — Luis 2026-08-20:** las notas de `jugabilidad` venían inclinadas a trivia/anécdota (bugs, easter eggs, curiosidades de desarrollo) y dejaban afuera cómo se juega realmente. Desde ahora, en toda reseña nueva el bloque `notas.jugabilidad.lineas` tiene que incluir explícitamente **cómo funciona el juego en la práctica** — ejemplos concretos según el género: sistema de combate (turnos, tiempo real, tipos/elementos), manejo de inventario u objetos, mecánicas de movimiento/plataformeo, progresión (experiencia, mejoras, desbloqueos), y cualquier mecánica que sea "la firma" del juego. La trivia/anécdota sigue siendo bienvenida, pero **no puede ser la única razón de ser de la nota** — el presentador necesita poder hablar de la jugabilidad en sí, no solo de curiosidades alrededor de ella.

  **REGLA — Escala fija de veredicto (obligatoria) — Luis 2026-09-03:** `veredicto_tag` deja de ser texto libre inventado por reseña (ej. "FUNDACIONAL DEL GENERO", "EL ORIGEN DE TODO" — quedan como excepción histórica de reseñas anteriores a esta fecha, no como precedente). Desde ahora usa SIEMPRE una de estas 4 categorías fijas, en este orden de peso de mayor a menor, para que el público aprenda la unidad de medida del canal:
  1. **IMPRESCINDIBLE** — el mejor de su generación/género, hay que jugarlo sí o sí.
  2. **JUEGAZO** — excelente en sí mismo, aunque no sea "el mejor de la historia".
  3. **MEMORABLE** — nostalgia fuerte y buen rato garantizado, sin pretender ser obra maestra.
  4. **COLECCIONABLE** — vale la pena conocerlo/tenerlo por lo que representa (rareza, curiosidad, historia) más que por el gameplay puro.
  Elegir la categoría, no inventar una frase — el badge en pantalla (`ver-tag`, 76px) está pensado para una palabra corta, no una oración.

  **Corolario — nunca tocar una reseña ya grabada (obligatorio) — Luis 2026-09-03:** una reseña "programada" en YouTube Studio ya está grabada -Luis/Coco filmaron leyendo el HTML/las notas tal como estaban en ese momento. Cambiar el `veredicto_tag` (o cualquier texto en pantalla) de una reseña programada después de grabada deja el archivo del repo desfasado con el video real, sin forma de corregir el video ya filmado. Antes de aplicar la escala de veredicto (o cualquier fix retroactivo de reglas nuevas) a un lote de reseñas sin estrenar, separar primero **programadas** (ya grabadas, no tocar) de **backlog sin fecha** (no grabadas, sí aplicar) -confirmar la lista de programadas con Luis si no está clara, nunca asumir por la fecha de una captura vieja de YouTube Studio (se desactualiza rápido, ver `docs/canal/inventario-contenido.md`). Ocurrió una vez con Golden Axe (corregido el mismo día, commit revertido) -no repetir.

  **REGLA — Nunca crítica en pantalla; en notas solo como dato en bruto, no como guion (obligatoria) — Luis 2026-09-03, alcance ampliado el mismo día:** el texto visible en pantalla (`contexto_texto`, `jugabilidad_dato`, `audiovisual_dato`, `why`/textos visibles en general) **nunca** lleva crítica dura, puntajes bajos ni quejas de época — aplica a **toda reseña, pedida o no** (nace del caso de las pedidas, donde el juego le trae recuerdos fuertes a quien lo pidió y hay que explotar todo lo rescatable, pero Luis confirmó que el criterio de "nada negativo en pantalla" corre igual para el resto del catálogo). Ya se venía aplicando así de facto (ej. Jewel Master), pero quedó roto en Metal Warriors (`audiovisual_dato` mencionaba en pantalla "algunos lo encontraron difícil... sin sistema de contraseñas") — corregido el 2026-09-03.
  Sobre dónde va esa crítica: **a las notas (`notas.*.lineas`), nunca al texto visible** — eso es lo único no negociable. Luis aclaró el 2026-09-03 que dentro de las notas SÍ puede ir bien redactada (no hace falta reducirla a fragmento telegráfico) — el punto es que la lea/improvise él en cámara con su propio criterio, no que Claude la meta en el texto público. Más aún: Luis invita a **engordar las notas con información extra pertinente a cada sección** (no solo la crítica) para darle más material con que improvisar al grabar — cada bloque de notas (`notas.<seccion>.lineas`) debe traer contenido atingente a esa sección específica, no relleno genérico. El criterio de Metal Warriors (notas con oraciones completas, no solo datos sueltos) quedó aprobado como el estilo correcto — no hace falta recortarlo.

  **REGLA — Sufijo `-pedido` en el nombre de archivo/carpeta de reseñas pedidas (obligatoria) — Luis 2026-09-03:** para distinguir a simple vista, en el listado de archivos, cuáles reseñas son pedidas por la comunidad y cuáles se hacen por decisión propia del canal, toda reseña con `data["pedido"]` en el driver usa el slug de salida `resena-<juego>-pedido` (en vez de `resena-<juego>`) al llamar `generar_resena(DATA, "resena-<juego>-pedido")`. Como el slug maneja solo el nombre del HTML/carpeta de capturas/carpeta en Drive (no el `img_key` de la box art, que sigue siendo por juego), el sufijo se propaga solo con renombrar el slug de salida — no hace falta tocar nada más del driver. Aplica también al `.md` de YouTube (`docs/descripciones/descripcion-resena-<juego>-pedido.md`, con el `**Slug:**` interno actualizado). Aplicado retroactivo el 2026-09-03 a las 7 reseñas pedidas existentes a esa fecha (Cadillacs and Dinosaurs, Jewel Master, Legend of Zelda, Metal Gear Solid, Metal Warriors, Pokémon Rojo/Azul, Top Gear) y de ahí en adelante para toda reseña pedida nueva.

  **REGLA — Juegos de arcade llevan póster, no caja (obligatoria) — Luis 2026-11-22:** cuando el juego nació en arcade, la imagen de la portada, la ficha y el contexto es el **póster (flyer) del arcade**, aunque también exista versión de consola y aunque tengamos o vayamos a comprar la caja de consola. Fuente por defecto: Killer List of Videogames (`flyers.arcade-museum.com/videogame-flyers/...`, del orden de 850 px, mejor que Wikipedia, que además bloquea con 429); verificar la imagen antes de usarla. Va en `studio/resenas/img/resenas/<key>.jpg` y las notas de la portada lo aclaran (póster, no caja). Primer caso: Tumble Pop.

  **REGLA — Comparativa nueva (obligatoria para toda reseña sin grabar) — Luis 2026-12-15:** la slide COMPARATIVA lleva el estilo del template TarroVision: arriba solo el titulo COMPARATIVA (sin la linea de consolas), dos TarroVision nuevas a todo el ancho, el VS como insignia sobre la union y las etiquetas de nombre vacias y sin marco. Formato con `comparativa_formato` en el DATA: **"4:3" hasta la generacion de PS1 (juegos de 2000 o antes) y "16:9" despues**. Sin el campo sale la clasica (protege lo grabado). Codigo en `scripts/comparativa.py`; para decks ya armados `python scripts/comparativa.py <slug> --aplicar` (el formato sale del año de la slide; `--formato` lo fuerza) y despues teleprompter y capturas. Aplicada el 2026-12-15 a las 30 reseñas sin publicar de `studio/resenas/` (The Lost Vikings ya estaba publicada y no se toco). El lint avisa si una reseña de grafica nueva no trae el campo. Pruebas: `python scripts/test_comparativa.py`.

  **REGLA — Lint automático al generar (obligatoria) — Luis 2026-10-28:** `generar_resena` corre `scripts/resena_lint.py` antes de escribir el HTML. Los **errores frenan** la generación (veredicto fuera de la escala fija, tildes débiles en pantalla, falta la línea TRAMA RESUMIDA, la ficha no menciona arcade, sufijo `-pedido` inconsistente) y los **avisos solo se muestran** (contexto sobre 75 palabras, palabras de crítica dura en pantalla, plataformas sin orden de lanzamiento, jugabilidad con menos de 3 líneas, bloques de notas faltantes, caja de menos de 400 px). `lint=False` o `RESENA_LINT=off` queda solo para excepciones históricas: nunca para saltarse una regla en una reseña nueva. Dos campos nuevos y opcionales en el `DATA`: `por_confirmar` (lista de textos cortos que sale destacada al inicio de las notas de la portada: ahí van las cifras y fechas dudosas en vez de enterrarlas en las líneas de notas) y `en_coleccion="familia"` con `familia_texto` (la etiqueta sigue diciendo NO ESTA EN LA COLECCION y debajo va la línea de lo que sí tenemos de la familia del juego, ej. MySims con The Sims). Las pruebas se corren con `python scripts/test_resena_lint.py`. Diseño en `docs/superpowers/specs/2026-10-28-resena-lint-design.md`.

  **REGLA — Gráfica nueva de las reseñas (obligatoria para toda reseña nueva) — Luis 2026-10-29:** el generador tiene dos gráficas. Sin la marca `grafica` (o con `"clasica"`) todo sale como siempre, byte a byte: es lo que protege a las reseñas ya grabadas o publicadas, así que **nunca se agrega `grafica="nueva"` al driver de una reseña grabada** (si hay duda, confirmar con Luis, igual que el corolario de reseñas grabadas). **Toda reseña nueva lleva `grafica="nueva"` en su driver** (el lint avisa si falta la marca). Con la gráfica nueva cambian: portada (la caja desenfocada de fondo y la caja nítida inclinada, si existe en `studio/resenas/img/resenas/`), ficha (chips de plataforma en orden de lanzamiento), contexto (la caja a un costado), veredicto (la escala de las cuatro categorías con la elegida encendida), jugabilidad (tres viñetas) y audiovisual (crédito del compositor). Campos opcionales del `DATA`, y cuándo completarlos:
  - `plataformas`: lista de pares `[nombre, año]` para los chips. Obligatorio de hecho cuando hay varias plataformas (el lint avisa si falta; sin él los chips salen sin año).
  - `jugabilidad_vinetas`: exactamente 3 pares `[titulo, texto]` cortos, sin tildes ni crítica (el lint da error con otra cantidad y avisa si falta).
  - `audiovisual_compositor`: texto con el crédito, solo si se conoce.
  - `proxima`: `{juego, consola, anio, img_key}` con la próxima reseña. **Se completa después de grabar**, cuando Luis y Coco deciden cuál sigue: se agrega al driver y se regenera el HTML y las capturas del cierre. Sin `proxima` el cierre queda como siempre.
  Diseño en `docs/superpowers/specs/2026-10-29-resena-grafica-design.md`; pruebas con `python scripts/test_resena_grafica.py`. Las reseñas del backlog sin grabar se migran a la gráfica nueva en una segunda fase (ver el diseño); las publicadas o grabadas no se tocan.

  **REGLA — Slide LA TRAMA, estándar en toda reseña nueva (Luis 2026-11-30; nació opcional el 2026-11-03):** toda reseña nueva lleva una slide **LA TRAMA** entre CONTEXTO DE EPOCA y COMPARATIVA, porque casi todos los juegos posteriores a los 90 tienen historia y hablar de ella pide mostrar algo más que letras. **La slide va siempre; la excepción se avisa, no se asume:** si al crear una reseña el juego no tiene trama que valga una slide (puzzles, deportes, carreras sin historia, arcades de una pantalla), **Claude le advierte a Luis en ese momento** (en el chat, con el nombre del juego y por qué no hay trama) y solo omite la slide con su visto bueno, marcando `sin_trama=True` en el DATA. Nunca se omite en silencio. El lint avisa mientras falte la slide sin esa marca (avisos solo, no frena). Sin el campo `trama` el HTML sale idéntico al de siempre, así que las reseñas ya grabadas no se tocan. **Backfill del backlog sin grabar:** hecho el 2026-11-30 en las 12 reseñas que faltaban (Age of Empires II, Aladdin, Commandos, Counter-Strike, Sonic the Hedgehog 2 y las 7 de arcade); The Sims quedó omitida con `sin_trama=True` por visto bueno de Luis. Se activa con `trama` en el `DATA`: `{"premisa": "1 a 2 oraciones", "actos": [[titulo, texto] x3] (EL MUNDO / EL CONFLICTO / LA META, sin spoilers), "personajes": [[nombre, rol], ...] (opcional, hasta 4), "titulo": "LA TRAMA" (opcional: "EL LORE", "EL UNIVERSO", etc.), "cinematica": False (opcional)}`. **Desde el 2026-11-11 (Luis) la slide lleva SIEMPRE una TarroVision 16:9** a la izquierda para montar la cinemática o el gameplay del juego (si hablamos harto de la trama hay que mostrar más que letras) y la gráfica va en una columna a la derecha (premisa, actos en vertical, personajes), sin perder nada; usa siempre la TV ancha aunque el DATA tenga otra variante. Solo `"cinematica": False` la quita, y no hay razón para hacerlo. Más el bloque de notas `notas.trama` (la línea TRAMA RESUMIDA puede ir ahí en vez de en `notas.contexto`; el lint la acepta en cualquiera de los dos). Todo el texto de pantalla sin tildes y sin crítica, como el resto. Las tramas del backlog viven en `data/resenas/trama.json` (clave = slug de salida, ej. `resena-diablo`): `generar_resena` las aplica solo cuando el DATA no trae `trama`, así sobreviven aunque la reseña se regenere desde un driver viejo de `.cache`. **Para una reseña nueva con lore:** agrégala ahí (o directo en el DATA) y regenera HTML y capturas. Pruebas: `python scripts/test_resena_trama.py`.

  **REGLA — Slide TRUCOS Y TECNICAS (Luis 2026-12-05):** a los seguidores les encanta que hablemos de trucos y tecnicas para pasar niveles que la comunidad fue descubriendo con los años (sobre todo en retro), **no** de abusar de bugs. Toda reseña sin estrenar lleva una slide **TRUCOS Y TECNICAS** al final del bloque de gameplay, justo despues de JUGABILIDAD HOY: TarroVision para mostrar el truco y tres viñetas `[titulo, texto]` (sin tildes ni critica). Los datos viven en `data/resenas/trucos.json` (clave = slug de salida): `trucos` (3 pares), `notas` (apuntes con los detalles y la fuente de cada truco), `guion` (unos 2 a 3 minutos para el teleprompter), `minutos` y `fuentes` (minimo dos, verificables). `generar_resena` la agrega sola si el DATA no trae `trucos`; para decks ya armados, `python scripts/aplicar_trucos.py <slug> --aplicar` inserta la slide, corre la numeracion de las slides siguientes y las claves de `data/guiones/<slug>.json`, y despues se regenera el teleprompter (`python scripts/teleprompter.py <slug>`) y las capturas. **Si un juego no tiene trucos que valgan la pena, se le avisa a Luis y solo con su ok se marca `{"sin_trucos": "motivo"}`**; nunca se rellena. El lint avisa si falta. Pruebas: `python scripts/test_resena_trucos.py`.

  **Slide LA EXPANSION (opcional, Luis 2026-12-16, miniserie Warcraft):** cuando la reseña cubre un juego con su expansion (pedidas tipo "saga con expansion"), el DATA trae `expansion = {"nombre", "anio", "vinetas": [[titulo, texto] x3], "titulo" (opcional)}` y `notas.expansion`. La slide va despues de GRAFICOS Y SONIDO HOY y antes del VEREDICTO (TarroVision + tres viñetas, sin tildes ni critica). Sin el campo nada cambia. Para sagas pedidas se armo el formato **miniserie**: una reseña por juego y un cierre corto con el ranking de la saga (`saga-<franquicia>`, con `top_deck`, en `studio/sagas/`). Pruebas: `python scripts/test_resena_expansion.py`.

  **PRUEBA — Teleprompter y notas en dos capas (Luis 2026-12-05, en prueba con GoldenEye 007):** cada bloque de `notas.<seccion>` puede traer `guion` (lista de frases que se leen textual en cámara) además de `lineas` (los apuntes de siempre: datos, cifras, por confirmar, ideas para improvisar) y `cue` (indicación de tono o de cámara). Si alguna nota trae `guion`, `generar_resena` escribe además `studio/resenas/teleprompter/<slug>-teleprompter.html`: texto grande que avanza solo, una marca `SLIDE NN · TITULO` con la miniatura de la slide donde hay que pasar de slide en el deck, y debajo lo que el público ve en pantalla. A la derecha queda fija la **guía visual**: la slide de AHORA y la que SIGUE (usa las capturas de `capture-slides.py`, así que hay que correrlas antes; sin capturas sale una placa con el título) y el tiempo en la slide contra su meta. **Duración (Luis 2026-12-05):** las reseñas duran de 20 a 30 minutos (la trama, 3 o más; jugabilidad y gráficos y sonido, unos 10). Cada bloque puede traer `minutos` (meta de la slide); si falta, se usa `MINUTOS` de `resena_teleprompter.py` (suma 25). El guion leído cubre más o menos la mitad (unos 10 a 12 minutos) y el resto se improvisa con los apuntes: una línea del guion entre corchetes sale como indicación, y si parte con `[PAUSA` el texto se detiene solo ahí (para el gameplay o para improvisar). Controles: espacio o toque (partir y pausar; el primero parte el reloj), flechas arriba y abajo (velocidad), izquierda y derecha (slide), + y − (letra), A (apuntes), M (espejo para vidrio de teleprompter), F (pantalla completa), T (reiniciar reloj). En el panel de notas del deck el guion sale arriba, en un recuadro magenta. Sin `guion` no se escribe nada y el deck sale igual que siempre. `sync-to-drive.ps1` lo copia a la carpeta de la reseña en Drive. Pruebas: `python scripts/test_resena_teleprompter.py`.

  **Teleprompter para todo lo no estrenado (Luis 2026-12-05):** Luis aprobó llevar el teleprompter a todas las reseñas y rankings sin estrenar, por tandas (un PR por tanda, merge solo con su ok). Para no regenerar decks ya armados (los drivers de `.cache` están desactualizados), el guion vive aparte en `data/guiones/<slug>.json` (`{"titulo", "slides": {"01": {"minutos": N, "guion": [...]}}}`, numeradas como las slides del deck) y `python scripts/teleprompter.py <slug> [...]` (o `--todos`) arma `<carpeta del html>/teleprompter/<slug>-teleprompter.html` leyendo el HTML commiteado: títulos, lo que sale en pantalla, cues, apuntes y por confirmar salen del deck; el deck y sus capturas no se tocan. Sirve igual para rankings. Duración: reseñas de 20 a 30 minutos (metas que suman 25), rankings hasta 40. `sync-to-drive.ps1` copia el teleprompter junto al HTML. Pruebas: `python scripts/test_teleprompter.py`. Guion sin tildes, sin crítica y con la colección de Retrotarros, igual que las notas.
- **Shorts**: TarroShorts (pipeline con TarroBot narrando, ver `docs/modus-operandi/convenciones-tarroshorts.md`) + shorts de B-roll simple + lane Luis (curiosidades históricas, solo) y lane Koko (batería, performance). Cadencia objetivo: 2–3/semana.
- **Indie Lat**: entrevistas a devs indie latinoamericanos. Cierra con Koko tocando el tema del juego. Formato definido, sin episodios armados todavía.
- **Musical / OST en batería**: Koko interpreta el tema icónico de una generación. Formato sembrado como idea, sin asset armado todavía.

## Identidad visual

Ver `docs/canal/identidad-visual.md`. Paleta exacta:

- Magenta neón `#FF2E88` — primario
- Cyan eléctrico `#00E5FF` — secundario
- Morado profundo `#2D1B69` — fondo principal
- Amarillo arcade `#FFD23F` — etiquetas, Indie Lat, CTAs
- Blanco hueso `#F5F0E8` — texto sobre oscuro

Tipografía: logo → Monoton/Press Start 2P · títulos miniatura → Bebas Neue/Anton · texto → Inter/Montserrat.

## Documentos del proyecto

Fuente de verdad: archivos `.md` en `docs/`. Los `.docx` originales quedan archivados pero no se editan.

| Archivo | Rol |
|---|---|
| `docs/canal/estrategia.md` | Documento maestro: nombre, enfoques, formatos, plan 3 meses, Indie Lat, identidad visual. |
| `docs/canal/briefings-compositores.md` | Fichas de compositores (Kondo, Uematsu, Mitsuda, Yamaoka, Wise, Kirkhope, etc.). Documento vivo. |
| `docs/canal/guiones-shorts.md` | Guiones lane Luis: timings, B-roll, título YouTube, caption, hashtags, datos de respaldo. Documento vivo. |
| `docs/canal/guia-youtube-viral.md` | **Playbook de virality YouTube** (título, miniatura, descripción, hashtags, capítulos). Toda `descripcion-{slug}.md` lo sigue. |
| `docs/canal/retiro-publicados.md` | **Retiro de lo publicado del estudio:** qué se retira (HTML, capturas, imágenes, kit, discusión), excepciones (rankings y reforges), pendientes y registro. Se consulta en cada revisión del inventario. |
| `docs/canal/rendimiento/` | **Informes de rendimiento del canal** (análisis de vistas y suscriptores, pruebas de anuncios, propuestas de hashtags) con un `README.md` que trae el índice y la tabla de seguimiento. Regla de uso en "Rendimiento del canal y anuncios". |
| `docs/descripciones/descripcion-{slug}.md` | Descripción YouTube lista para pegar (episodios largos): títulos, resumen, capítulos con timestamps, hashtags, tags. Sigue `docs/canal/guia-youtube-viral.md`. Automático al cerrar el episodio (ver "Kit de publicación YouTube automático"). |
| `docs/descripciones/descripcion-tarroshort-{slug}.md` | Igual que arriba, para TarroShorts. Sin capítulos ni tags de campo (no aplican a shorts). |
| `docs/descripciones/descripcion-resena-{slug}.md` | Igual que arriba, para reseñas. Sin capítulos, **pero CON la sección "Tags YouTube (keywords)"** (~15-20 tags, bajo 500 caracteres; Luis 2026-10-11). |

> **Regla de entrega (Luis, 2026-06-07):** cada vez que cierre un kit de publicación, **pegar en el chat** el texto listo para YouTube (título + descripción + comentario fijado + tags + hashtags), no solo dejarlo en el `.md`. Luis lo copia directo desde el chat.
| `docs/pautas/pauta-{slug}.md` | Pauta operativa de episodio largo (para Claude — denso, tablas, anclas, anexos). |
| `docs/discusiones/discusion-{slug}.md` | Versión conversacional de la pauta (para Luis + Koko — bullets, preguntas guía, decisiones pendientes). |
| `studio/{slug}.html` | Monitor visual del estudio durante la grabación (paleta synthwave, navegable). |
| `data/coleccion_koko.csv` | **Fuente de verdad** de la colección física de Koko. 899 ítems, 26 plataformas. Leer con `grep`/`csv` directo. |
| `ref/Retrotarros_Referencia_Visual_N64.html` | Referencia visual estilo (header, cards, paleta) para HTML del estudio. |

## Imágenes en HTMLs de ranking (regla obligatoria)

**En todo HTML que rankee juegos (top mundial, top precios, joyas, etc.) la imagen del juego debe ser SIEMPRE la box art real, NUNCA el logo del juego.**

- ✓ Sí: caja NTSC USA del cartucho (Wikipedia `File:<Juego> Cover.png` o equivalente).
- ✗ No: logo/wordmark del juego (PNG transparente con el título estilizado).
- ✗ No: screenshot del gameplay.
- ✗ No: artwork promocional sin la caja.

**Por qué:** la caja física es lo que Koko colecciona y lo que el espectador reconoce visualmente. El logo solo dice el nombre que ya está como texto al lado.

**Cómo encontrar la caja correcta (método probado 2026-06):**

1. **Wikipedia REST summary = fuente CONFIABLE y por defecto.** Limpia (sin marca de agua), NTSC, articulo del juego. Script: `scripts/fetch_boxart_wiki.py` → `descargar(out_dir, [(key, "query")])`. Internamente: search API resuelve el titulo → `GET https://en.wikipedia.org/api/rest_v1/page/summary/<Titulo>` → `originalimage.source` (la caratula del infobox). Query con desambiguacion cuando haga falta: `"Metroid (video game)"`, `"Contra (video game)"`, `"Ninja Gaiden (NES video game)"`, `"Mike Tyson's Punch-Out!!"`.
2. **gamesdatabase.org — NO recomendada** (Luis la sugirio, pero la probamos): tiene **marca de agua** "www.gamesdatabase.org" sobre cada imagen y a veces trae la edicion equivocada (Famicom JP, o compilaciones como "All-Stars 25th Anniversary"). Script existe (`scripts/fetch_boxart.py`) pero solo usar si Wikipedia no tiene el juego, y limpiar la marca de agua.
3. Si no → MobyGames, LaunchBox, TheGamesDB.
4. **Verificar SIEMPRE** con `Read`/mosaico antes de commitear — si sale logo/wordmark/screenshot/edicion-equivocada/imagen <6kb, descartar.
5. Si NO existe box accesible → fallback CSS `cart-fallback` (soportado por `top_deck.py`), nunca un logo.

**Wiring automatico:** las box van en `studio/img/<slug>/<key>.jpg` donde `key = slug del titulo` (mismo `_slugify`). `scripts/top_deck.py` las detecta solas (`_auto_img`): si existe el archivo, la usa; si no, `cart-fallback`. Los TarroShorts tambien las toman solas (item-photo con `onerror` que oculta si falta). Asi: bajar la box con la key correcta + regenerar deck / re-render short = aparece sin tocar drivers.

**Aplica a rankings ya hechos:** N64 (top-mundial, top-precios, joyas-ocultas) + PS Vita (top-mundial, top-precios) + futuros SNES, PS1, etc.

## Convención de pautas (obligatoria)

Cada episodio largo se cierra con **tres archivos**, mismo `{slug}`:

1. **`docs/pautas/pauta-{slug}.md`** — para Claude. Operativo y denso: rankings, datos precisos, fuentes, anclas históricas, scorecard, tiempos por bloque, anexos. Es lo que Claude lee como contexto.
2. **`docs/discusiones/discusion-{slug}.md`** — para Luis + Koko. Conversacional: bullets cortos, preguntas guía para discutir antes de grabar, decisiones pendientes, qué falta cerrar. Es lo que abren impreso o en el celular.
3. **`studio/{slug}.html`** — para el estudio. Monitor visual que ven Luis y Koko en pantalla durante la grabación. Navegable con teclas ← →. Paleta synthwave (`#FF2E88` / `#00E5FF` / `#FFD23F` / `#06030f`). Base de estilo: `ref/Retrotarros_Referencia_Visual_N64.html`.

**Reglas:**
- Slug consistente en los tres archivos (ej. `n64-ranking`, `mario-saga`, `kirkhope-rare`).
- El `.md` de discusión es derivado del `.md` operativo — más corto, más conversacional, sin tablas pesadas.
- El HTML se actualiza solo cuando los datos del `.md` operativo están cerrados. Fuente de verdad = `pauta-{slug}.md`.
- Si se agrega un anexo con datos nuevos (precios, listas confirmadas), se actualizan los tres archivos en el mismo commit.

## Kit de publicación YouTube automático (regla obligatoria) — Luis 2026-07-26

Cada vez que se cierra un **episodio largo**, un **TarroShort**, o una **reseña**, Claude genera el kit de publicación YouTube **sin que Luis tenga que pedirlo**. Antes esto se armaba solo bajo pedido explícito y Luis tenía que acordarse de preguntar cada vez — ya no.

**Qué genera (sigue `docs/canal/guia-youtube-viral.md`):**
- Título optimizado.
- Descripción con **emojis con moderación** (título/miniatura/descripción sí, guión hablado no) y **CTA de suscripción siempre incluido**. 300-500 palabras para episodios largos; más corta y proporcional al tamaño del contenido para shorts/reseñas.
- Hashtags (4-5, los primeros 3 son los que más pesan en YouTube). **Receta por tipo y tamaños medidos en `docs/canal/guia-youtube-viral.md` sección 4 (Luis 2026-10-14):** nada de #Gaming/#Gamer ni hashtags de otras redes, `#RetroReseñas` para reseñas, `#Retrotarros` como marca; mayúsculas/minúsculas da lo mismo.
- Capítulos con timestamps (solo episodios largos).
- Tags del campo de etiquetas (~15-20 keywords, bajo 500 caracteres en total): episodios largos y reseñas (Luis 2026-10-11, las reseñas no los traían). TarroShorts no.

**Dónde queda (archivo `.md` + pegado en el chat, los dos SIEMPRE):**
- Episodios largos: `docs/descripciones/descripcion-{slug}.md` (ya establecido).
- TarroShorts: `docs/descripciones/descripcion-tarroshort-{slug}.md`.
- Reseñas: `docs/descripciones/descripcion-resena-{slug}.md`.
- Regla de entrega existente (Luis 2026-06-07) sigue aplicando: **pegar en el chat** el texto listo para YouTube, no basta con dejarlo solo en el archivo.

**Cuándo:** al cerrar cada pieza — mismo momento en que se termina de armar y verificar el HTML/short/reseña (capturas + render si aplica), antes de preguntar por push/sync. No esperar a que Luis lo pida.

**Herramienta para reseñas (Luis 2026-10-28):** `python scripts/resena_kit.py .cache/gen_resena_<juego>.py` crea el esqueleto del kit (hashtags, tags con la cola fija, estructura, CTA y pie ya rellenos; nunca pisa un kit existente). Lo humano queda como `[REDACTAR: ...]` y lo escribe Claude a mano con la voz del canal: nada de prosa automática, porque se lee robótica. Antes de pegar el kit en el chat, `python scripts/resena_kit.py --revisar docs/descripciones/descripcion-<slug>.md` verifica que no queden marcadores, que los tags no pasen de 500 caracteres (15 a 25 tags), que los hashtags sean 4 o 5 con `#RetroReseñas` primero y `#Retrotarros` último, que estén el CTA y el comentario fijado, y que no se haya colado voseo. Diseño en `docs/superpowers/specs/2026-10-28-resena-kit-design.md`.

**Bloque "Sigue con" en las descripciones (Luis 2026-10-30):** toda descripción de video largo lleva, antes de los hashtags, dos líneas: `Sigue con: <video recomendado> <enlace>` y el enlace a la lista de su formato. El esqueleto del kit de reseñas ya las trae (la segunda completa; la primera como `[REDACTAR: video sugerido al publicar]`, se elige al publicar: el de más horas del mismo formato). Para los videos ya publicados se aplica con `python scripts/youtube_enlazar.py` (modo prueba por defecto, respaldo, pide `SI`). **Desde el 2026-12-17 (Luis) el "Sigue con" no es el video con más horas sino uno relacionado:** cada video largo recomienda una reseña relacionada (misma compañía, saga o género: Final Fight con Captain Commando, Double Dragon con Battletoads) en `Sigue con:` y un ranking de la misma consola en `Y el ranking:`. El mapa vive en `data/youtube/relacionados.json` (ids de video; `buscar:<texto>` para un video recién subido) y se aplica a lo publicado con `python scripts/youtube_enlazar.py --relacionados` (prueba por defecto; `--aplicar` guarda respaldo y pide `SI`; solo enlaza a videos públicos). **Al publicar cada video nuevo:** sumarlo al JSON (qué recomienda y quién lo recomienda a él) y volver a correrlo. Diseño en `docs/superpowers/specs/2026-10-30-encadenar-biblioteca-design.md`; pruebas con `python scripts/test_youtube_enlazar.py`.

## Rendimiento del canal y anuncios (regla) — Luis 2026-10-29

Todo lo que mide cómo anda el canal (análisis de vistas, suscriptores, hashtags y tags; pruebas de anuncios, campañas y su costo) es **parte del canal** y se guarda ordenado para usarlo después, no suelto:

- **Informe legible** → `docs/canal/rendimiento/<tipo>-<tema>-AAAA-MM-DD.md` (tipos: `analisis`, `anuncios`, `hashtags`).
- **Datos crudos** (JSON de los scripts, respaldos) → `data/youtube/`.
- **Índice y seguimiento** → `docs/canal/rendimiento/README.md`: cada informe nuevo suma su línea en "Informes" y, si trae cifras del canal, una fila en "Seguimiento" (mismas columnas siempre).
- Sin números de cuenta, claves ni datos de acceso en estos documentos. Cualquier cambio en el canal a partir de un informe (hashtags, títulos) pasa por `scripts/youtube_aplicar.py`: primero en prueba, y se aplica solo con el dale de Luis.
- Aplica a todas las sesiones, incluidas las que miden anuncios o campañas por su cuenta: si dejan un documento en otro lugar, se mueve aquí.
- **Escritura de videos (Luis 2026-10-30):** `videos().update` reemplaza el snippet completo, y lo que no se reenvía se pierde (así 83 videos quedaron con audio en en-US). Todo cambio a un video arma su cuerpo con `youtube_aplicar.cuerpo_snippet`, que reenvía título, descripción, categoría, etiquetas e idiomas; una prueba (`scripts/test_youtube_aplicar.py`) falla si algún script arma el cuerpo a mano. Si un video quedara en en-US, `python scripts/youtube_idioma.py` lo restaura (modo prueba por defecto).

## Sesiones en paralelo y estado del canal (regla) — Luis 2026-10-30

Varias sesiones de Claude pueden trabajar a la vez sobre este repo (reseñas, rankings, estado del canal). Para que no se pisen:

- **El estado del canal es parte del canal.** `data/youtube/estado-canal.json`, `data/youtube/historial/`, las cifras de `docs/canal/inventario-contenido.md` y los informes de `docs/canal/rendimiento/` viven en este mismo repo y se commitean como todo lo demás, aunque los genere una rutina por fuera de la sesión principal. No van en un proyecto aparte: se leen junto con el inventario, los scripts y las reglas del canal.
- **Rutina de estado (la tarea programada de lunes, miércoles y viernes):** corre en su propia sesión o rama y toca solo `data/youtube/estado-canal.json`, `data/youtube/historial/`, las cifras del inventario y, si trae cifras nuevas, una fila de `docs/canal/rendimiento/README.md`. Corre `python scripts/youtube_estado.py --push` en el PC de Luis: hace el commit del estado y lo sube solo a `origin/master` si es seguro (rama master, único commit local sin subir es el del estado y trae solo sus archivos; si master está atrasado lo rebasa, solo con el árbol limpio y sin conflicto). Si algo no cuadra no sube y dice por qué; el commit queda local para revisarlo. Luis aprobó la subida automática el 2026-12-08. Pruebas: `python scripts/test_youtube_estado.py`.
- **Comentarios fijados en cada revisión del inventario (Luis 2026-12-23):** todo video largo publicado lleva fijado el comentario de su kit. `youtube_estado.py` termina mostrando a cuáles les falta (también `python scripts/youtube_comentarios.py --revisar`) y quien hace la revisión lo completa **sin preguntar**, en este orden:
  1. **SIN TEXTO:** sacar el comentario del kit, **verificar con fuentes cada dato que afirme** (si no se puede confirmar, se quita) y sumarlo a `data/youtube/comentarios-fijados.json`. Se hace antes de retirar el kit del repo. Al cerrar un kit nuevo se puede dejar listo con `"video": "buscar:<parte del título>"`: queda en espera hasta que el video salga publicado.
  2. **SIN PUBLICAR:** `python scripts/youtube_comentarios.py --aplicar --si` (nunca comenta dos veces; si el canal ya comentó otra cosa en ese video, lo muestra y no publica).
  3. **SIN FIJAR:** la API no permite fijar. Se hace en Chrome, con la cuenta Retrotarros, con `scripts/youtube_fijar.js`; después se anota con `--fijado <ids>` y se deja Chrome en la cuenta en que estaba. Si la sesión no tiene Chrome, queda en la lista y se le avisa a Luis con el enlace del registro.
  4. Commitear `comentarios-fijados.json` y `comentarios-publicados.json`.
  Para corregir un comentario ya publicado: cambiar el texto en el JSON y `--corregir`. Para un dato malo en una descripción o título publicado: `scripts/youtube_corregir.py`, con el ok de Luis. Pruebas: `python scripts/test_youtube_comentarios.py`.
- **Nunca dejar commits locales sin subir en `master` del repo principal.** O se suben al tiro o el trabajo se hace en una rama o worktree. Un commit local olvidado en master es lo que provocó el push accidental y el conflicto del 2026-10-30.
- **Antes de cualquier push:** `git fetch`, `git status` y `git log origin/master..master` en el repo principal. Si hay commits de otra sesión, subir solo la propia rama como avance limpio (`git push origin <rama>:master`), avisar a Luis y no empujar lo ajeno sin su ok.
- **Merge y push nunca en cadena con una tubería** (`git merge ... | tail && git push`): el código de salida de `tail` oculta el fallo del merge. Usar `set -e` y mirar la salida del merge antes de subir.
- **Si dos sesiones tocan el mismo archivo** (típico: `docs/canal/inventario-contenido.md`), quien integra resuelve conservando ambos cambios, corre las pruebas (`scripts/test_resena_*.py`) y recién ahí sube.
- **Las pruebas no dependen de archivos del estudio que se retiran al publicar** (cajas, HTML de reseñas): usan archivos temporales propios.

## Extracción de B-roll desde gameplays

Para resumir un gameplay largo (45–60 min de YouTube) en clips cortos listos para edición:

```powershell
.\scripts\extract-broll.ps1 -Video "C:\Users\Balbr\Downloads\Video\<archivo>.mp4" -Slug "<slug-corto>"
```

- **Salida:** `C:\Users\Balbr\Downloads\Video\clips-<slug>\` con N clips MP4 (1 por escena detectada, sin re-encoding).
- **Detector:** PySceneDetect `detect-adaptive` con threshold 5.5 + min-scene-len 8s por defecto.
- **Ajustes:** `-Threshold 3.5` para más clips · `-Threshold 8.0` para menos · `-MinSceneLen 6` para clips más cortos.
- **Casos especiales:** carreras/escenas únicas (Mario Kart Rainbow Road) generan pocos clips porque no hay cortes de cámara — bajar threshold si se necesitan más.
- **Requisitos:** `pip install scenedetect[opencv]` + `winget install Gyan.FFmpeg` (una vez por máquina).

Ejemplos reales ejecutados (2026-05-15):
- Star Fox 64 (57 min) → 97 clips · 186 MB
- Perfect Dark (10 min) → 58 clips · 142 MB
- Paper Mario (25 min) → 41 clips · 61 MB
- Zelda OoT Espantapájaros → 41 clips · 73 MB

## Capturas de slides para edición (regla obligatoria)

Cada HTML del estudio (episodios en `studio/<categoria>/[<subcategoria>/]<slug>.html`, shorts en `studio/shorts/shorts-html/<categoria>/tarroshort-<slug>.html`, **reseñas en `studio/resenas/resena-<slug>.html`**) genera frames PNG 1920×1080 listos para meter directo en DaVinci/CapCut como B-roll / cortina entre tomas. Sin rebordes, texto crisp a 2x DPI.

**Reseñas — regla explícita (Luis, 2026-07-26):** las reseñas quedaron sin capturas por un tiempo porque la regla general no se aplicaba en la práctica a este formato. Corren igual que cualquier otro HTML: `python scripts/capture-slides.py resena-<slug>` (16:9, sin flags — no son shorts verticales). Obligatorio al crear o modificar cada reseña, igual que rankings/sagas/shorts.

**Comando (acepta el slug pelado, sin importar en qué carpeta de categoría viva el HTML):**
```powershell
python scripts/capture-slides.py <slug>
```

- **Salida repo:** al lado del HTML, en `<carpeta-del-html>/captures/<slug>/<slug>-slide-NN.png` (gitignored — `capture-slides.py` usa `find_html()` de `scripts/_studio_layout.py` para ubicar el HTML sin importar la categoría, y guarda ahí mismo).
- **Salida Drive:** `G:\Mi unidad\Studio\<categoria>\[<subcategoria>\]<slug>\captures\<slug>-slide-NN.png` (sincronizada con `scripts/sync-to-drive.ps1`, que también refleja la categoría).

**Cuándo correrlo (obligatorio):**
1. Al **crear** un HTML de ranking nuevo (top mundial, top precios, joyas, etc.).
2. Al **modificar** un HTML existente (cambios de texto, box arts, datos, slides nuevos) — re-generar las capturas para que la edición siempre tenga frames actualizados.
3. Cualquier cambio visible en el HTML pide regenerar captures.

**Por qué importa:** Luis edita en DaVinci con estos PNGs como overlay full-screen. Si las capturas están desactualizadas, el video muestra datos viejos. La fuente de verdad sigue siendo el `.html`, pero las capturas son lo que aparece en pantalla.

**Versiones:**
- Horizontal video 16:9 (default): `python scripts/capture-slides.py <slug>`
- Vertical shorts 9:16: `python scripts/capture-slides.py <slug> --width 1080 --height 1920`

**Requisitos (una sola vez):** `pip install playwright && python -m playwright install chromium`.

## Capa de notas (teleprompter) en los HTML de estudio — desde 2026-06-15

Los HTML de ranking del formato nuevo llevan una **capa de notas de lectura** para los presentadores, separada de lo que ve el público:

- **Modo captura (por defecto):** limpio, solo la info pública. Es lo que toma `capture-slides.py` (que además fuerza `read-mode` off por seguridad). Las notas NUNCA salen en los PNG.
- **Modo lectura:** tecla **`N`**, click en la `N` de la barra inferior, o `?notas=1`. Muestra un panel a la **derecha** con las notas por slide. Badge "MODO LECTURA" cuando está activo.
- Implementación: `<aside class="notas">` dentro de cada `.slide`, oculto por `display:none`; se revela con `body.read-mode .slide.active .notas`.

**REGLA de contenido de las notas (Luis 2026-06-15):** las notas deben dar **MÁS información de la que aparece en pantalla**, para que en cámara podamos **elegir qué decir** — NO repetir casi textual el "por qué" visible. Meter data extra: anécdotas, cifras de respaldo, ángulos alternativos, contexto histórico, cue de reacción, transición. Si la nota dice casi lo mismo que el slide, está mal y hay que enriquecerla.

Los slides de prep del formato viejo (SETUP, CHECKLIST) ya **no** van como páginas de captura: su contenido se mueve a las notas. Patrón de referencia: `studio/psvita-top-mundial.html`.

## Workflow obligatorio al cerrar cambios

Cualquier sesión que modifique HTMLs / imágenes / box arts / pautas / discusiones debe terminar con estos pasos en orden:

1. **Commit + push a GitHub** — Claude ejecuta `git add`, `git commit`, `git push origin master`. Sin esto el equipo no ve los cambios.
2. **Regenerar capturas** (si tocaste HTMLs) — `python scripts/capture-slides.py <slug>` para CADA HTML nuevo/modificado. Episodio nuevo SIEMPRE genera capturas antes de sincronizar.
3. **Sync a Drive — LOS DOS scripts, SIEMPRE (regla de Luis 2026-06-07):**
   - **`scripts/sync-to-drive.ps1`** → `G:\Mi unidad\Studio\<slug>\` (HTML + img + **capturas** por episodio) + `Studio\pautas\*.docx` (pauta y discusión convertidas con pandoc). **Este es el que usa el PC de grabación.** Es el que mas se me olvida — NUNCA saltarlo al cerrar un episodio.
   - **`scripts/sync-tarrobot-to-drive.ps1`** → `G:\Mi unidad\Studio\tarrobot\` (SOLO datos del canal: HTML de producción, pautas JSON, melodías, shorts MP4, branding, modus operandi). Desde 2026-11-06 ya no copia scripts, plantillas ni base de datos: **TarroStudio** los publica desde su repo con `publicar-en-drive.ps1` (deja la marca `.publicado-por-tarrostudio`). Correr los dos cuando cambie algo de cada lado.
   - **Modo rapido (2026-10-21):** para uno o dos episodios usar `sync-to-drive.ps1 -Episodios <slug>,<slug>` (~6 s) y `sync-tarrobot-to-drive.ps1 -Rapido` (~2 s). El barrido completo (~10 min) queda para cambios masivos, TarroDL, shorts MP4 o el instalador. Detalle en `docs/modus-operandi/flujo-rankings.md`.
   - Correr AMBOS. El primero es el critico para que Luis pueda grabar; el segundo para la app/estudio TarroBot.
4. **Avisar a Luis** del SHA del último commit + qué cambió.

**Anti-patrón:** dejar cambios solo en el repo, o sincronizar solo `tarrobot` y olvidar `sync-to-drive.ps1` (= el estudio queda sin la pauta/HTML/capturas para grabar). Las tres ubicaciones (repo local, GitHub, Drive del estudio) deben quedar sincronizadas, y en el Drive deben quedar AMBAS carpetas (`Studio\<slug>\` y `Studio\tarrobot\`).

## Sincronización con Drive del estudio

El PC del estudio Retrotarros consume el contenido desde Google Drive (`G:\Mi unidad\Studio\`). El script `scripts/sync-to-drive.ps1` automatiza la copia:

```
G:\Mi unidad\Studio\
├── <slug>/<slug>.html              ← monitor visual
├── <slug>/img/<slug>/*.{jpg,png}   ← box arts / hardware
├── Tools/TarroDL/                  ← TarroDL para otros PCs (lo publica su propio repo: D:\Recursos Retrotarros\TarroTools\TarroDL, `publicar-en-drive.ps1`)
└── pautas/
    ├── pauta-<slug>.docx           ← pauta operativa convertida MD→DOCX
    └── discusion-<slug>.docx       ← documento de reunión convertido MD→DOCX
```

**Reglas:**
- La fuente de verdad sigue siendo el `.md` en el repo. Los `.docx` se generan con pandoc (`scripts/sync-to-drive.ps1`).
- Los `.docx` están en `.gitignore` — no se commitean al repo, se regeneran cuando se necesite.
- Requiere pandoc instalado: `winget install JohnMacFarlane.Pandoc`.
- Correr el script después de cerrar cambios en cualquier `pauta-*.md` / `discusion-*.md` / `*.html` de `studio/`.

## Reglas operativas

### Lectura de archivos
- **Markdown** (`.md`): fuente de verdad de todo el contenido del canal. Leer con `Read` tool.
- **CSV colección** (`data/coleccion_koko.csv`): leer con `grep` para búsquedas puntuales por plataforma o título.
- **Word/Excel archivados**: los `.docx` y `.xlsx` originales quedan en sus carpetas pero **no se editan**. Solo lectura si falta info que aún no migró al `.md`.
- Antes de proponer guiones o pautas, **revisar `data/coleccion_koko.csv`** para confirmar que Koko tiene el juego físico.

### Creación de contenido
- Lane Luis y lane Koko son carriles distintos — no mezclar en un short sin indicación explícita.
- Todo short incluye: duración, talento, tono, guión con timings, B-roll por bloque, título YouTube, caption, hashtags, notas de producción y **datos de respaldo** verificables.
- Todo largo respeta la estructura de 5 bloques salvo formatos especiales (game show, etc.).
- Cada episodio largo debe sangrar mínimo 6 shorts (idealmente 8), divididos por lane.

### Datos y verificación
- **Toda afirmación histórica o de precio debe poder defenderse**. Sin respaldo → no va al guión.
- Precios: fuente primaria PriceCharting + GameRant/The Gamer/Vgprice. Siempre aclarar **NTSC USA, CIB**.
- Datos históricos: cruzar mínimo dos fuentes antes de meter número o fecha en cámara.

### Git workflow (convención obligatoria)
- **Claude ejecuta** los `git add`, `git commit`, `git push`, scripts y operaciones de archivo. Luis NO corre comandos manualmente — Claude tiene Bash en el sandbox.
- **Commits locales no destructivos**: Claude los ejecuta sin pedir permiso explícito, luego informa el SHA.
- **Operaciones remotas o destructivas** (push, rebase, reset --hard, rm -rf masivo, force push, cualquier acción contra GitHub o que sobreescriba historia): Claude **pide confirmación con un comando concreto** antes de ejecutar. Ejemplo: "¿Pusheo `git push origin master` con los 5 commits acumulados?" — espera "dale" / "sí" / "ok" antes de correr.
- **Nunca usar** `--force`, `--no-verify`, `commit --amend` (sobre commits ya pusheados), `git reset --hard` sin confirmación explícita en el mismo turno.

### Output esperado
- **Pautas de episodio largo** → tres archivos por slug (ver "Convención de pautas"): `docs/pautas/pauta-{slug}.md` + `docs/discusiones/discusion-{slug}.md` + `studio/{slug}.html`.
- **Guiones de shorts y briefings de compositores** → se agregan al documento vivo correspondiente (`docs/canal/guiones-shorts.md`, `docs/canal/briefings-compositores.md`).
- **Brainstorm interno** → Markdown libre en `docs/` con nombre descriptivo.
- Archivos reales en el repo — no solo mostrar contenido en chat.

## Anti-patrones — lo que NO hacer

- **No** voseo rioplatense ni mexicanismos pesados. Chileno neutro siempre.
- **No** asumir que Koko tiene un juego sin chequear el catálogo Excel.
- **No** guiones sin sección de datos de respaldo verificables.
- **No** mezclar lanes en un mismo short.
- **No** ofrecer 8 ángulos cuando Luis pidió uno — output decidido, luego iterar.
- **No** emojis en el cuerpo del guión hablado (sí en captions y títulos YouTube).
- **No** repetir el chiste del nombre "Retrotarros" — ya lo cubre el short fijado del canal.
- **No** inventar precios ni datos históricos. Si no se puede respaldar, se omite.

## Generadores de decks (reutilizables) — desde 2026-06

Para no escribir HTML a mano, hay dos generadores que clonan el CSS/JS canónico y reconstruyen el deck desde un dict de datos. Reutilizables para cualquier consola.

| Script | Genera | Estructura |
|---|---|---|
| `scripts/coleccion_deck.py` (`generar_deck(data, slug)`) | Episodio **colección** | portada → índice → por categoría: paneo + triple de 3 joyas → hardware → balance → cierre |
| `scripts/top_deck.py` (`generar_top(data, slug)`) | Episodio **top mundial / precios** | portada → divider intro → N slides #10→#1 → (rarezas: divider + items con `badge_text`) → (`grial`) → análisis → cliffhanger |
| `scripts/saga_deck.py` (`generar_saga(data, slug)`) | Episodio **SAGA** (línea de tiempo de franquicia) | portada → timeline completa → por juego: zoom-ficha + gameplay TarroVisión con dato → bonus "EN LA VITRINA" → balance → cierre |

- Base de estilo: `coleccion_deck.py` clona de `studio/templates/_base-coleccion.html` (versionada desde 2026-11-10; antes salía de `n64-coleccion.html`, que se retiró al publicarse y dejó el generador sin base); `top_deck.py` clona de `snes-top-mundial.html`.
- **Datos de las colecciones (2026-11-10):** viven en `data/colecciones/<slug>.json` (versionados; antes solo en `.cache/`, que es gitignored y por eso se perdieron los drivers de N64 y SNES). Se generan con `generar_deck(json.load(...), slug)`. Los de N64 y SNES se reconstruyeron del HTML publicado y no traen la lista `juegos` por categoría (la de NES y PS Vita sí); el de SNES no incluye la slide "RAREZAS" (periféricos: Super Scope y Super Game Boy) que tenía el deck publicado. `generar_deck` acepta `out_dir` y `lista=False` para probar sin escribir en el repo.
- `top_deck.py` soporta `cart-fallback` (sin box art → etiqueta de color), `badge_text` (rarezas con etiqueta en vez de número) y slide `grial` (HOLY GRAIL).
- Driver one-off por episodio en `.cache/gen_<slug>.py` (gitignored). El generador (`scripts/*.py`) sí se commitea.
- Box art para sagas: `scripts/fetch_boxart_wiki.py` (Wikipedia REST summary → `studio/img/<slug>/`).

### REGLA — Joyas ocultas: de verdad ocultas (obligatoria) — Luis 2026-12-04

Un seguidor preguntó si las "joyas ocultas" eran de verdad ocultas o solo los que no cupieron en el top 10. Desde el pack de PS2, toda Joyas ocultas nueva usa este filtro:

- Entran juegos con **buena nota de la crítica que vendieron poco o son poco conocidos**. Los **éxitos de ventas** (del orden de 2 millones de copias o más, o de sagas masivas) **quedan fuera aunque tengan mejor nota**.
- Dentro de la lista sigue mandando la nota (pesa más la crítica); en los empates sube el que vendió menos.
- Ser del mismo estudio o equipo que un juego de otro ranking no excluye: "si es bueno, no importa".
- La pauta anota las ventas de cada juego, y al aire se nombra a los famosos que quedaron fuera por este filtro.
- Las Joyas ocultas ya grabadas o publicadas no se tocan (mismo corolario que las reseñas).

Otras dos decisiones del mismo pack, para los próximos: en el **Top Peores** no hay banca, pero hasta seis juegos que quedan fuera pueden ir en una slide de **menciones (des)honrosas** con seis TarroVision; en el **Top Precios**, si dos piezas empatan en el precio récord, el **grial es compartido** (detalle en `docs/modus-operandi/flujo-rankings.md`).

### REGLA — Letra grande para TV en los rankings (obligatoria) — Luis 2026-10-09

Los rankings (Top Mundial, Top Precios, Top Peores) se ven en una TV desde lejos: el veredicto, el "por qué" de cada juego y los textos de los divisores/portada se leían muy chicos. Quedó corregido en los 49 decks y **no se vuelve atrás**:

- `top_deck.generar_top()` trae la letra grande **activa por defecto** (`_tv_css()`: why 32 px, título 52, meta 24, divisores y portada 34). Solo se apaga con `data["tv_grande"] = False`, y no hay razón para hacerlo.
- Al regenerar cualquier deck, el driver NO necesita pasar nada: sale con la letra grande igual. No bajar esos tamaños ni quitar `_tv_css()` para "hacer caber" un texto largo: se acorta el texto o se ajusta el layout.
- Después de regenerar, revisar las capturas (`capture-slides.py`) por desbordes, sobre todo los `why` largos.

### REGLA — Gráfica nueva de los rankings (opcional; solo rankings nuevos o reforjados) — Luis 2026-11-03

`top_deck.generar_top()` tiene una gráfica nueva, activada con `"grafica": "nueva"` en el `data` del driver (valores válidos: `"clasica"` o `"nueva"`; cualquier otro lanza `ValueError`). Sin la marca el HTML sale idéntico, byte a byte, al de siempre: eso protege a los rankings ya grabados o publicados, así que **nunca se agrega la marca al driver de un ranking grabado, programado o publicado** (mismo corolario que en reseñas: confirmar con Luis cuáles están sin grabar antes de regenerar). El código vive en `scripts/top_grafica.py`.

- **Qué cambia:** portada con mosaico de las cajas del ranking de fondo (orden barajado, para no revelar el top); divisores (intro, análisis, cliffhanger, rarezas) con el mismo mosaico más tenue y el texto en una tarjeta de vidrio con borde de neón; slide de juego con la caja desenfocada de fondo, los metadatos como chips (año en amarillo) y una barra de progreso centrada en la cabecera que reemplaza la etiqueta `TOP`/`PODIO`/`EL TRONO` (un `block_label` explícito, como "EN 1 LISTA" en Top Peores, se conserva).
- **Barra:** miniaturas de las cajas en Top Mundial, Top Peores e Joyas ocultas; casillas numeradas en Top Precios (10 retail, rarezas con "R" en magenta, grial con estrella dorada). Se achica y se corre sola para quedar siempre a 100 px o más de la etiqueta y del precio.
- **Qué no cambia:** TarroVision, letra grande para TV (`_tv_css()`), precio grande arriba a la derecha, capa de notas, texto sin tildes, layouts de caja `alta`/`ancha`/`clasica`. Sin caja: el fondo toma el color de la etiqueta; con menos de 6 cajas el mosaico no se usa y portada y divisores salen como hoy.
- **Pruebas:** `python scripts/test_top_grafica.py` (HTML, con hashes de regresión de lo clásico) y `python scripts/test_top_grafica_visual.py` (Chromium: TarroVision idéntico y barra sin superposiciones). Diseño en `docs/superpowers/specs/2026-11-02-rankings-grafica-design.md`.
- **Migrar un ranking ya generado:** `python scripts/aplicar_grafica_nueva.py <slug> [<slug> ...]` (modo prueba) y `--aplicar` para escribir. Parchea el HTML commiteado reutilizando `top_grafica` (migrar un deck clásico da exactamente lo mismo que generarlo con la marca; lo prueba `test_top_grafica.py`). **Es el camino correcto para rankings existentes:** los drivers de `.cache/gen_*.py` están desactualizados respecto de lo commiteado (por ejemplo, no traen las notas largas de los Top Peores) y regenerar desde ellos haría perder contenido. Solo sin grabar ni publicar. Migrados el 2026-11-03 (sin publicar al 30 de octubre): Top Mundial: Atari 8-bit, Dreamcast, Saturn, PS2, Xbox. Top Precios: Atari 8-bit, Dreamcast, GameCube, Mega Drive, PS1, PS Vita, Saturn. Top Peores: Atari 2600, Dreamcast, Game Boy, GameCube, Mega Drive, NES, PS1, Saturn. Joyas ocultas: GameCube, Mega Drive, PS1, SNES.
- **No correr drivers reales para probar:** los `.cache/gen_*.py` también escriben pautas y JSON en el repo principal (el de `ps1-top-peores` sobrescribió una pauta el 2026-11-03). Para probar, usar las fixtures de `test_top_grafica.py`.

### REGLA — TarroVision nueva y ancha (opt-in) — Luis 2026-11-03

La TarroVision de hoy (pantalla de ~1,54:1, ni 4:3 ni 16:9) recorta o deja bandas al gameplay 16:9. Hay un visual nuevo (borde de neón magenta a cyan, bisel delgado, NO SIGNAL con barras de color y marcas de encuadre) y una TV ancha con la pantalla en 16:9 exacto. Código en `scripts/tarrovision.py`; se activa con `"tarrovision"` en el `DATA` del driver: `"clasica"` (por defecto, sale idéntico byte a byte), `"nueva"` (visual nuevo con la pantalla en **4:3 exacto**, para que un video 4:3 superpuesto en CapCut la cubra entera y no asome el fondo con las barras de color por los lados) o `"ancha"` (16:9 exacto); las dos son más grandes que la clásica en el slide de gameplay y en la COMPARATIVA, con el VS como insignia sobre la unión. **Nunca se agrega la marca al driver de un episodio grabado o publicado** (mismo corolario que la gráfica nueva). Hoy la usan `resena_deck.py` y `saga_deck.py`; `top_deck`, `special_deck`, `retronota_deck` y `coleccion_deck` siguen con la clásica (otro layout, pendiente). Pruebas con hashes de regresión: `python scripts/test_tarrovision.py`. La plantilla `studio/templates/_template-tarrovision.html` (rehecha el 2026-12-15 con Luis) es un menu de 13 slides sin ningun texto de relleno (etiquetas de nombre vacias y sin marco, para escribir encima al editar con la letra que haga falta) y con las TV llenando el espacio: gameplay 16:9, gameplay 4:3, TV sola sin nombre, comparativa 16:9 y 4:3 (solo el titulo COMPARATIVA), 3 canales 4:3, 4 y 6 canales en 4:3 y en 16:9, 1 grande 4:3 + 4 a los lados (nombre parado al costado) y 1 grande 4:3 + 3 a la derecha en 4:3 y en 16:9 (nombre horizontal al lado). Con tres TV apiladas por columna las chicas quedan chicas; con dos se ven bien. Se arma con el script de la sesion (guardado en `/mnt/project-files/templates-tarrovision/`); capturas en `python scripts/capture-slides.py _template-tarrovision`. La copia de Drive vive en `Drive\Studio\Templates\_template-tarrovision\` y se actualiza a mano (ningún sync la lleva).

### REGLA — Gráfica nueva de las colecciones (opcional; solo colecciones nuevas o reforjadas) — Luis 2026-11-10

`coleccion_deck.generar_deck()` tiene una gráfica nueva, activada con `"grafica": "nueva"` en el `data` del driver (valores válidos: `"clasica"` o `"nueva"`; otro lanza `ValueError`). Sin la marca el HTML sale idéntico, byte a byte, al de siempre: **nunca se agrega la marca al `data` de una colección grabada o publicada** (las 4 publicadas, N64, NES, SNES y PS Vita, no la llevan; los reforges de NES, N64 y SNES, `data/colecciones/nes-coleccion.json`, `n64-coleccion.json` y `snes-coleccion.json`, sí, armados el 2026-11-10 y sin grabar). Solo entra en colecciones nuevas o reforjadas, con el dale de Luis. Código en `scripts/coleccion_grafica.py`; diseño y maquetas en `docs/superpowers/specs/2026-11-10-colecciones-grafica-design.md`.

- **Qué cambia:** letra para TV (nada bajo 20 px), **cajas reales de las joyas** (portada y cierre con mosaico, índice con miniaturas, triple con la caja al lado del título y etiqueta "EN LA COLECCION"), paneo con TarroVision ancha 16:9, triple con la TarroVision del `data["tarrovision"]` (`nueva` 4:3 por defecto; `ancha` para portátiles y consolas modernas), hardware a todo el alto con foto del equipo, balance con barras por categoría (las cifras se calculan desde `categorias`, no se tipean) y cierre con tarjeta "SIGUE CON". Capa de notas con la tecla N (lista de juegos de cada paneo).
- **Campos opcionales del `data`:** `categorias[].joyas[].img` y `hardware[].img` (clave o ruta; por defecto `img/<slug>/<slug-del-titulo>.jpg` y `img/<slug>/hw-<slug-del-nombre>.jpg` junto al HTML), `categorias[].notas`, `joyas[].nota`, `joyas[].juego` (título exacto del juego en la lista de paneo, para marcar la joya cuando va abreviada), `tarrovision`, `proximo` (`{titulo, consola, tag}`, se completa al elegir el video recomendado). Sin caja sale la placa de color de respaldo; con menos de 6 cajas no se usa el mosaico.
- **Cajas:** reutilizar las de `studio/rankings/**/img/`, sagas y curaduría por clave antes de bajar nada (Wikipedia limita el ritmo: pausas de 15 s entre descargas). Respetan su proporción real (`_aspecto` lee el encabezado): las de NES son verticales y las de N64 y SNES apaisadas (~1,44:1). Las de Wikipedia miden ~260 px de ancho, así que sirven hasta ~215 px de alto o ~235 px de ancho en pantalla; en juegos multiplataforma Wikipedia suele traer el afiche arcade o un logo (pasó con SF II, Mortal Kombat II y Killer Instinct de SNES), y ahí sirve `thumbnails.libretro.com/<consola>/Named_Boxarts/<Titulo> (USA).png` (cajas NTSC USA de 512 px; se pasan a JPG). Revisar siempre en mosaico que sean la edición correcta (Silent Service de NES: Wikipedia solo trae la de Apple IIGS).
- **Pruebas:** `python scripts/test_coleccion_grafica.py` (HTML, con hashes de regresión del clásico) y `python scripts/test_coleccion_grafica_visual.py` (Chromium: sin desbordes, texto de 20 px o más, TarroVision 16:9 y 4:3 exactas, sobre los 4 JSON de `data/colecciones/`).

### REGLA — Criterio de la línea de tiempo SAGA (obligatorio) — Luis 2026-06-10

Qué juegos entran al hilo de un episodio SAGA (las 12 hechas siguen esto; toda saga nueva igual):

1. **Solo la línea principal (mainline), en orden de LANZAMIENTO** — nunca cronología interna de la historia (Metal Gear va por año de salida, no por la línea de Snake).
2. **Spin-offs, crossovers y experimentos NO entran al hilo** → van al slide bonus "EN LA VITRINA" (sobre todo si los tenemos en físico).
3. **Versiones revisadas y remakes no tienen nodo propio** — se mencionan dentro de la entrada original (SFII Turbo/Super dentro de SFII; UMK3/Trilogy en el bonus de MK3).
4. **Un juego entra aunque NO lo tengamos** — la línea es el recorrido histórico completo; la colección se marca EN COLECCIÓN / FALTA. El wishlist honesto es parte del relato.
5. **Recopilaciones/remasters cuentan como "owned" pero no como entrada**: Prime vía Remastered, Sunshine/Galaxy vía 3D All-Stars, MM1-10 vía Legacy Collections, MGS2/3/PW vía HD Collection, SF1/SFIII vía 30th Anniversary. Explicarlo al aire para que no parezca trampa.
6. **Sub-series canónicas SÍ son mainline**: trilogía Prime (Metroid), Alpha (SF), Peace Walker (MGS). Ramas paralelas NO: Mega Man X, Revelations (RE), Boom (Sonic).
7. **Corte pragmático de tamaño**: el hilo no debiera pasar de ~16 juegos. Si la saga es muy grande, dejar fuera mainline menores (caso Sonic: Colors/Secret Rings fuera) y decir el criterio al aire.
8. **Entrega doble multi-plataforma = una entrada** (Smash 4 3DS+Wii U).

Cada decisión particular queda escrita en el `docs/discusiones/discusion-saga-<slug>.md` del episodio (sección "El criterio del mainline").

### REGLA — Lista de paneo por colección (obligatoria, automática) — Luis 2026-06-08

Cada vez que se genera una **colección** con `coleccion_deck.generar_deck()`, el generador escribe **además** `docs/descripciones/lista-paneo-<slug>.md`: el catálogo COMPLETO por categoría, con las 3 joyas marcadas con ⭐. Sirve para consultar/compartir al grabar los paneos de cámara.

- Para que la lista traiga el detalle completo de títulos (no solo conteo + joyas), cada categoría del `data` debe incluir `"juegos": [<títulos>]`. Los drivers de colección **deben** pasar esa lista (sale del CSV `data/coleccion/coleccion-retrotarros.csv`).
- El emparejamiento joya↔juego es por mejor coincidencia de prefijo (las joyas vienen en mayúsculas/abreviadas), así que basta con que la joya empiece igual que el título real.
- El `.md` se commitea y se sincroniza al Drive como DOCX con el sync normal.
- Pendiente backfill: `snes-coleccion` y `n64-coleccion` (sus drivers ya no están en `.cache`; regenerar con `"juegos"` cuando se retomen).

## Convención del TOP PRECIOS (obligatoria) — articulada por Luis 2026-06-07

El episodio de precios SIEMPRE se arma en tres bloques, igual que `snes-top-precios`:

1. **Top 10 RETAIL** — solo juegos que de verdad se vendieron en tiendas. Ordenados por valor CIB (#10→#1). Es el ranking "de verdad".
2. **Apartado RAREZAS / NO-RETAIL** — variantes de color, sin licencia, exclusivos de alquiler (Blockbuster), prototipos, hallazgos de bodega y cartuchos de competencia. Van APARTE con etiqueta en vez de número (no se vendieron en retail normal).
3. **SANTO GRIAL** — el que se escapa de todo precio. Slide HOLY GRAIL único.

**Regla visual (obligatoria, Luis 2026-06-07):** en TODO top de precios el **precio va SIEMPRE grande en la esquina superior derecha** de cada slide (pastilla amarilla, `top_deck.py` lo hace solo: detecta `USD ...` en `price`/`precio_short`/`meta` y lo pone con la clase `.game-price`). La posicion (#N) queda arriba a la izquierda.

**Reglas de datos:**
- **Precios actualizados al año en curso (2026)**, cruce PriceCharting / GameValueNow / Den of Geek. Siempre "valor aproximado", nunca precio fijo, nunca consejo de inversión.
- Distinguir **dos ejes** de "el más caro": por **rareza/escasez** (ej. NWC dorado, 26 copias) vs por **venta récord de copia sellada graduada** (ej. Super Mario Bros. sellado WATA 9.8 = USD 2M, récord NES 2026). El grial suele ser el récord de venta.
- **Aclarar SIEMPRE en vivo** cuando el grial es una copia SELLADA Y GRADUADA (fenómeno boom WATA 2020-2021): NO es el cartucho suelto común. Da credibilidad y evita el "yo tengo ese, ¿valgo millones?".

**REGLA CANON — auditoría grial/rarezas obligatoria antes de cerrar (Luis 2026-09-21):** nace de la corrección de PS1 Top Precios (2 de 3 rarezas tenían precios de fuentes secundarias, uno ~3x subestimado). Aplica a **todo top-precios sin estrenar**, tanto nuevo como backlog existente:
1. **El santo grial debe ser, sin excepción, el ítem más caro de todo el episodio** — más caro que el #1 del top retail Y que cualquier rareza/joya del apartado intermedio. Si un dato vago ("$1.000+") o desactualizado deja esto en duda, hay que resolverlo con el número real antes de cerrar.
2. **Toda rareza/joya del apartado intermedio debe ser genuinamente no-retail** (nunca se vendió en tiendas normales: promocional, torneo, prototipo, recall, exclusivo de canal directo/correo) — no solo "cara por tirada corta", eso pertenece al top retail numerado.
3. **Precios de rarezas y grial: fuente PRIMARIA siempre** (fetch directo a pricecharting.com por juego, no blogs/wikis de segunda mano). Si el ítem no está en PriceCharting (exclusivos de Japón, ventas por correo, prototipos destruidos), usar la venta documentada más confiable posible (Heritage Auctions, foros serios, eBay sold listings) y decirlo así en las notas, nunca inventar un número.
4. **Antes de tocar cualquier ranking backlog para esta auditoría, confirmar que sigue sin grabarse** (no publicado Y no programado/grabado aunque no sea público todavía) — mismo corolario que las reseñas: nunca desfasar un video ya filmado.
5. Documentar el resultado de la auditoría en `discusion-{slug}.md` aunque no haya cambios (nota breve confirmando los números re-verificados) — así queda registro de que se revisó y no solo de las correcciones.

## TarroShorts de DATOS (lane TarroBot) — desde 2026-06-08

Lane nueva de shorts conducidos por **TarroBot** (mascota) sobre un **tema curioso libre** (no atado a la colección): presenta el tema, suelta 5 datos y reacciona al gameplay en cada TarroVisión (placeholder para CapCut). Distinto a los TarroShorts derivados de episodios y a los guiones narrados por Luis (`docs/canal/guiones-shorts.md`).

- **Generador:** `tarroshort_datos.py` (`generar_short_datos(data, slug)`), hoy en `TarroTools\TarroDL\tarrodl_taller\shorts\`; desde un driver, `sys.path.insert(0, r"D:\Recursos Retrotarros\TarroTools\TarroDL\tarrodl_taller\shorts")` y `from tarroshort_datos import generar_short_datos`. Clona `_template-tarroshort.html`.
- **Flag `modo`:** `"countdown"` (ranking #5→#1, rank-badge) o `"lista"` (5 datos con etiqueta `DATO N`).
- **Salidas:** `studio/tarroshort-<slug>.html` + `studio/shorts/guion-<slug>.txt` (líneas habladas de TarroBot para el TTS).
- **Investigación curada acá** (no LLM en estudio): el driver `.cache/gen_tarroshorts_batch.py` lleva los datos a mano. Tono **dato + reacción meme**.
- Slug siempre con prefijo `datos-` (ej. `datos-zelda-feos`). El gameplay va en la TarroVisión vacía en CapCut.
- **Intro (regla):** toda intro arranca diciendo **"Soy TarroBot de Retrotarros"** y es **corta**.
- **Display vs hablado (`data-say`):** el texto en **pantalla va SIN tildes** (regla del canal). El texto **hablado va aparte** en los campos `saludo_say` / `say` / `sub_say` **CON tildes y pausas** (comas y `...`), para que el TTS pronuncie bien el español y deje un beat antes/después de los **nombres en inglés**. El render (`tarroshort_render.py`, en TarroDL) lee `data-say` si existe, si no, el `textContent`. Las tildes solo viven dentro de `data-say` (no son visibles).
- **Re-render = limpiar audio:** el render reutiliza los MP3 por escena. Si cambian los textos hablados, borrar `studio/shorts/audio/tarroshort-<slug>/` antes de re-rendir, o quedará la voz vieja.
- **Gotcha pronunciación (es-CL-CatalinaNeural):** una palabra **española pegada a una inglesa** puede salir anglicada (ej. "Matrix jugable" → "jugable" en inglés). Fix en el `say`: separar con coma/pausa o **reescribir** evitando el roce (ej. "meterte dentro de Matrix"). El display no se toca. Misma idea para cualquier palabra ES que suene rara junto a EN.

## TarroShorts — generación (vertical 1080×1920)

> **Estilo VIGENTE de los shorts:** ver `docs/modus-operandi/convenciones-tarroshorts.md` ANTES de crear/editar uno. Ahí está el molde actual (`item-tag` en vez del viejo `rank-badge`, box arts con padding-hack, letras grandes, teaser vs top directo). No copiar un short antiguo sin revisar ese doc — el molde mejoró en el tiempo.

`tarroshort_render.py` (en `TarroTools\TarroDL\tarrodl_taller\shorts\`, o la pestaña TARROSHORT de TarroDL) arma el MP4 vertical donde TarroBot presenta y comenta (voz edge-tts es-CL-CatalinaNeural +12Hz). Reacciones CON tildes (TTS). Bajo 60s.

- **Tops** (mundial/precios): `construir_desde_pauta(<slug>)` desde el JSON `studio/pautas/<slug>.tarrobot.json` (#10→#1, muestra los primeros y teasea el resto al canal).
- **Colección**: short curado con **uno de cada categoría** (decisión Luis para n64-coleccion). Driver curado en `.cache/` que arma el HTML del short con `_template-tarroshort.html` + reacciones manuales en `studio/shorts/highlights/<slug>.json`.
- Render: `python "D:\Recursos Retrotarros\TarroTools\TarroDL\tarrodl_taller\shorts\tarroshort_render.py" tarroshort-<slug>` (con `RETROTARROS_STUDIO_ROOT` apuntando a `studio\` de este repo). Output `studio/shorts/tarroshort-<slug>.mp4` (gitignored, va al Drive por sync).
- El short deja un cuadro vacío (placeholder) para montar gameplay encima en CapCut — no trae box ni gameplay embebido.

## Fuente de verdad de la colección (GameEye)

- **Canónico (más nuevo):** `data/coleccion/coleccion-retrotarros.csv` — export de la app **GameEye**, 898 juegos, con `README.md`. Copia estable + snapshot fechado. **Consultar SIEMPRE antes de inventar listas** (colección, tops).
- `data/coleccion_koko.csv` es un export ANTERIOR (15-may) del mismo origen — quedó como snapshot viejo. Usar el de `data/coleccion/`.
- Columnas: `Platform, Title, Publisher, Developer, Genre, Ownership (Loose/Boxed/CIB), PriceLoose/PriceCIB/PriceNew` (coma decimal, EUR), `metacritic` (puede venir `Missing Field`). Nombres exactos de plataforma: `NES/Famicom`, `SNES/Super Famicom`, `Nintendo 64`.
- Actualizar: re-exportar de GameEye → pisar `coleccion-retrotarros.csv` + dejar snapshot fechado.

## Commit en el sandbox (workaround obligatorio)

El Bash sandbox bloquea here-strings con rutas del sistema (`G:\Mi`, `D:\Recursos`). Para commits multilínea:
```bash
printf '%s\n' "titulo" "" "linea cuerpo" > .git/COMMIT_EDITMSG_TMP.txt && git commit -F .git/COMMIT_EDITMSG_TMP.txt && rm -f .git/COMMIT_EDITMSG_TMP.txt
```
- **Sin** `Co-Authored-By` ni firmas automatizadas en commits del canal.
- Sync del estudio TarroBot: `scripts/sync-tarrobot-to-drive.ps1` (sube HTMLs + pautas + shorts MP4 + branding a `G:\Mi unidad\Studio\tarrobot`; los scripts del panel los publica TarroStudio). Distinto de `sync-to-drive.ps1` (pautas DOCX).
- `Remove-Item` inline con rutas del sistema también se bloquea → borrar con `python -c "import glob,os; ..."` o desde un `.ps1`.

## Cómo arrancar una sesión

Identificar el escenario y revisar archivos relevantes antes de proponer output:

1. **Short nuevo** → preguntar lane (Luis o Koko) + tema + consultar `docs/canal/guiones-shorts.md` para no repetir ángulos.
2. **Pauta episodio largo** → `docs/canal/estrategia.md` para formato + `data/coleccion_koko.csv` para chequear colección. Generar los tres archivos (pauta + discusión + html) en el mismo flujo, con el mismo slug.
3. **Investigar compositor** → `docs/canal/briefings-compositores.md`, agregar ficha si es nuevo.
4. **Brainstorm tendencias** → revisar redes, traer 3–5 formatos que peguen ahora + adaptaciones al canal.
5. **Producción** (miniaturas, banners, gráficas, HTML estudio) → respetar paleta e identidad visual en `docs/canal/identidad-visual.md`. Para HTML de estudio, basarse en `ref/Retrotarros_Referencia_Visual_N64.html`.

## Reglas de eficiencia de trabajo (Luis 2026-08-20)

Reglas operativas generales, tomadas de `github.com/drona23/claude-token-efficient` (revisadas antes de aplicar, adaptadas donde chocaban con reglas ya existentes del canal):

- Leer archivos existentes antes de escribir. No releerlos de nuevo salvo que hayan cambiado.
- Razonamiento exhaustivo internamente, output conciso al entregar.
- Saltarse archivos de más de 100KB salvo que sean imprescindibles para la tarea.
- Sin aperturas aduladoras ("¡Excelente pregunta!") ni cierres de relleno en las respuestas.
- **Sin emojis ni guiones largos (—) en el output de código, commits y explicaciones de chat.** Esto NO reemplaza la regla de "Anti-patrones" de más arriba sobre emojis en assets públicos del canal (descripciones YouTube, captions, miniaturas) — esa sigue vigente tal cual, con moderación. Esta regla nueva aplica solo a la conversación/código/commits.
- No asumir APIs, versiones, flags, hashes de commit o nombres de paquetes — verificar leyendo el código o la documentación antes de afirmarlo.
