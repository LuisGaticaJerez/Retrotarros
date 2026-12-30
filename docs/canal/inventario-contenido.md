# Inventario de contenido — Retrotarros

> Qué tipos de video hace el canal y qué assets tenemos para cada uno. A diferencia de
> `docs/canal/formatos.md` (estructura de producción: bloques, tiempos) y `docs/canal/estrategia.md`
> (documento maestro), este doc está **grounded en las playlists/pestaña Videos reales de
> YouTube** (`@Retrotarros`), no solo en lo que hay armado en el repo.
>
> **Última verificación contra YouTube: 2026-08-20** (canal, pestaña Videos, extraído del
> JSON interno `ytInitialData` — 1.26 K suscriptores, 55 videos totales incluyendo shorts).
> La sección 1 (capítulos largos) fue reconstruida completa esta fecha. La sección 2
> (shorts) se reauditó el 2026-12-01 contra la API y los HTML del repo.
>
> **Re-verificación puntual de Reseñas: 2026-09-03** (pestaña Videos en vivo, orden "Más
> recientes", 1.41 K suscriptores, 64 videos). Solo se reauditó la categoría Reseñas (fila
> 1.1/1.2/1.3 de abajo) — Rankings/Sagas/Specials/Curaduría/RetroNotas siguen con los datos
> del 2026-08-20 aunque 3 de esos videos (Atari 2600 Top Mundial + Top Precios, PS Vita Top
> Mundial) también se confirmaron publicados de paso; sus conteos de categoría no se
> recalcularon todavía.
>
> **Re-verificación de Reseñas: 2026-10-09** (pestaña Videos en vivo, 2.24 K suscriptores, 80
> videos). Hay 24 reseñas publicadas y 20 en backlog; ese mismo día se sacaron del estudio
> (repo y Drive) las 24 publicadas. De paso se vio publicado el Top Mundial de GameCube; el
> resto de las categorías no se recontó.
>
> **Verificación completa con la API de YouTube: 2026-10-19** (`scripts/youtube_estado.py`,
> 84 publicados + 1 programado). Se recalcularon las filas de Reseñas y Rankings (resumen 1.0).
>
> **Verificación con la API de YouTube: 2026-10-21** (85 publicados + 1 programado). Se publicó
> la reseña de Mighty Morphin Power Rangers (mar 20 oct, 20:30); Montezuma's Revenge pasó a jueves 22 oct. Se
> sumó al conteo el Joyas ocultas de SNES (armado, sin publicar).
>
> **Verificación con la API de YouTube: 2026-10-26** (87 publicados + 0 programados). Desde la
> última vez se publicaron Montezuma's Revenge (jue 22 oct, 20:30) y SNES Top Peores (dom 25
> oct, 20:30). Nada programado: el próximo hueco del calendario (martes 27) está libre.
>
> **Verificación con la API de YouTube: 2026-10-30** (89 publicados + 0 programados). Desde la
> última vez se publicó la reseña de God of War (PS2), el jue 29 oct, 20:30. Nada programado.
>
> **Verificación con la API de YouTube: 2026-11-02** (89 publicados + 1 programado). Sin
> publicaciones nuevas desde el 30 oct. Quedó programado PS1 Top Peores para el dom 8 nov, 20:30
> (Chile); ya está grabado, no tocar su HTML ni sus textos.
>
> **Verificación con la API de YouTube: 2026-11-06** (91 publicados + 2 programados). Desde la
> última vez se publicaron Yoshi's Island (mar 3 nov, 20:30) y The Legend of Zelda: Ocarina of
> Time (pedida, jue 5 nov por la tarde). Quedó programada la reseña de Need for Speed
> Underground 2 (ya grabada, no tocar). PS1 Top Peores sigue programado para el dom 8 nov.
>
> **Verificación con la API de YouTube: 2026-11-17** (95 publicados + 2 programados). Desde la
> última vez se publicaron PS1 Top Peores (dom 8 nov), Need for Speed Underground 2 (mar 10 nov),
> Contra (jue 12 nov) y SNES Joyas ocultas (dom 15 nov, "10 juegos de SNES muy buenos que casi
> nadie recuerda"). Quedaron programados The Witcher (hoy mar 17 nov, 20:30) y Dreamcast Top
> Mundial (dom 22 nov, 20:30); ambos ya grabados, no tocar.
>
> **Verificación con la API de YouTube: 2026-11-18** (96 publicados + 1 programado). Desde la
> última vez se publicó la reseña de The Witcher (2007, pedida, mar 17 nov, 20:30). Queda
> programado solo Dreamcast Top Mundial (dom 22 nov, 20:30), ya grabado, no tocar.
>
> **Verificación con la API de YouTube: 2026-11-20** (97 publicados + 2 programados). Desde la
> última vez se publicó la reseña de Final Fight (jue 19 nov, 20:30). Quedan programados Dreamcast
> Top Mundial (dom 22 nov, 20:30) y la reseña de Diablo (mar 24 nov, 20:30); ambos ya grabados,
> no tocar.

> **Verificación con la API de YouTube: 2026-11-23** (98 publicados + 1 programado). Desde la
> última vez se publicó Dreamcast Top Mundial (dom 22 nov, 20:30). Queda programada solo la reseña
> de Diablo (mar 24 nov, 20:30), ya grabada, no tocar.

> **Verificación con la API de YouTube: 2026-11-30** (101 publicados + 0 programados). Desde la
> última vez se publicaron la reseña de Diablo (mar 24 nov), la reseña de Metal Slug (jue 26 nov, armada
> el 22 nov) y el Joyas ocultas de PS1 (lun 30 nov). Nada programado. Se retiraron los tres del estudio.

> **Verificación con la API de YouTube: 2026-12-04** (103 publicados + 0 programados). Desde la
> última vez se publicó la reseña de Gears of War (Xbox 360), el jue 3 dic, 20:30. Nada programado.
> Se retiraron del estudio las reseñas Commandos y Gears of War (con el dale de Luis).

> **Consolidación completa contra el disco: 2026-11-22** (estudio/ y docs/ revisados archivo por archivo,
> más `data/youtube/estado-canal.json` del 2026-11-20). Correcciones: Rankings 42 armados / 21 de backlog
> (faltaban PS2 y Xbox Top Mundial y los 3 Joyas ocultas de GameCube, Mega Drive y PS1); Specials 7
> armados (suman los 2 especiales de juegos de película); RetroNotas 3 (suma Consola pirata LATAM);
> Abriendo el tarro 2 publicados (Arturo y Rodrigo); Reseñas con la lista real de backlog. **Hallazgo
> resuelto el mismo día (con el dale de Luis):** el retiro del 2026-11-17 había borrado por error
> `atari-2600-top-peores` y `gameboy-top-peores` (HTML, pauta, discusión, kit, `.tarrobot.json` e imágenes),
> que **no están publicados en YouTube** (los únicos Top Peores publicados son N64, SNES y PS1). Se
> restauraron desde el historial de git (`e3dbd5e^`), con capturas regeneradas y sync a Drive.

> **Verificación con la API de YouTube: 2026-12-26** (110 publicados + 0 programados). Desde el
> 2026-12-21 se publicaron las reseñas pedidas Warcraft: Orcs & Humans (mar 22 dic, 20:30) y The
> Last of Us (jue 24 dic, 20:30). Nada programado. Todos los comentarios fijados están al día.

> **Verificación con la API de YouTube: 2026-12-30** (112 publicados + 18 programados). Desde el
> 2026-12-26 se publicaron la reseña pedida de Super Tennis (mar 29 dic) y el short "Arrendé el PEOR
> juego de Nintendo 64" (lun 28 dic). Quedaron programados el recopilatorio "Los 24 NÚMEROS 1 de 2026"
> (dom 3 ene, 20:30) y 17 shorts cortados de videos, del 1 al 30 de enero. Todos ya están grabados, no tocar.

## Cómo leer esto

- **Publicado** = está subido a YouTube ahora mismo (verificado en vivo).
- **Programado** = tiene fecha de estreno fijada en YouTube Studio (fuente: captura de
  pantalla de la pestaña "Contenido → Programado" que Luis compartió 2026-08-20).
- **Armado** = HTML + pauta + descripción listos en el repo, sin fecha asignada todavía —
  es el backlog real, lo que se puede programar en cualquier momento.
- **Sin armar** = solo formato/idea definida, cero asset.

---

## 1. Episodios largos (capítulos)

### 1.0 Resumen

> **Verificado con la API de YouTube el 2026-12-30** (112 videos publicados, 18 programados: 1 recopilatorio y 17 shorts). Desde el 2026-12-04 se publicaron: Top 10 PS1 Más Caros (dom 6 dic), The Lost Vikings (jue 10 dic), Top 10 PS2 Top Mundial (dom 13 dic), Double Dragon (mar 15 dic, hora de Chile), Captain Commando (jue 17 dic), Warcraft: Orcs & Humans (mar 22 dic), The Last of Us (jue 24 dic) y Super Tennis (mar 29 dic). Conteos recalculados contra `studio/` y la API.

> **Actualizado el 2026-12-30 (noche):** armadas, sin grabar, las pedidas Blood Will Tell / Dororo (@rodrigorivera5519) y Nintendo World Cup (@yeivier1). Ninguna está en la colección.
>
> **Actualizado el 2026-12-30:** armadas, sin grabar, las pedidas Sunset Riders (@SebastianRojoPerez369, con el flyer del arcade), Mega Man X4 (@visarronico6376) y la recomendada Dolucky's A-League Soccer (@mmontoyaf). Ninguna está en la colección.
>
> **Actualizado el 2026-12-29 (cuatro pedidas más):** armadas, sin grabar, Ratchet & Clank: Going Commando (@Wasoney), The Lord of the Rings: The Two Towers de PS2 (@marcoaraneda1190, elegida por Luis), The Wind Waker (@erickalfonso7912) y Predator: Concrete Jungle (@joaquinmarrugo6169). Predator no está en la colección; de las otras tres hay otra versión o edición.
>
> **Actualizado el 2026-12-29 (Halo):** la reseña de Halo: Combat Evolved, armada y sin grabar, pasó a pedida (@arturomolina6223); su slug es `resena-halo-combat-evolved-pedido`. Pidió Halo Reach, que queda pendiente hasta después de publicar el primer Halo.

> **Actualizado el 2026-12-29 (segunda pasada de comentarios):** armadas, sin grabar, las reseñas pedidas El Rey León (@escuelademusicacontinental9038), Call of Duty 2 (@yeivier1), Super Tennis (@Shinolio, sin slide de trama) y Superman 64 (@eltotonpicaron0611). Earthworm Jim, que ya estaba armada, pasó a pedida (@joelaraneda142) y su slug es `resena-earthworm-jim-pedido`. En la colección están El Rey León, Super Tennis, Superman 64 y Earthworm Jim; Call of Duty 2 no, sí otros de la saga.

> **Actualizado el 2026-12-29 (barrido de comentarios de los 111 videos y shorts publicados):** armadas, sin grabar, las 5 reseñas pedidas que faltaban: Donkey Kong Country 2 y Metal Gear Solid 3 (@Maktub84), Super Mario RPG (@yotardo5960), Final Fight 3 (@0Caarlos0) y Medal of Honor: Allied Assault, con sus expansiones en una slide (@nunezmnico). En la colección están DKC2, Mario RPG (SNES y Switch) y Final Fight 3; MGS3 está dentro de la HD Collection de PS Vita; MOHAA no está. Queda anotada Final Fantasy VI (@yotardo5960), que no está en la colección.

> **Actualizado el 2026-12-21 (reseña pedida por @antopopcake en la reseña de Double Dragon):** armada, sin grabar, la reseña `resena-the-last-of-us-pedido` (PS3, 2013, con Left Behind en la slide LA EXPANSION). En la colección está The Last of Us Remastered de PS4, no el de PS3. Es la reseña más nueva del canal por año.

> **Actualizado el 2026-12-16 (miniserie Warcraft, pedida por @ginko2218 en la reseña de Diablo):** armadas, sin grabar, las reseñas pedidas Warcraft: Orcs & Humans, Warcraft II con Beyond the Dark Portal y Warcraft III con The Frozen Throne, y el cierre `saga-warcraft` (ranking de la saga, ~10 min). Pauta en `docs/pautas/pauta-saga-warcraft.md`.

> **Actualizado el 2026-12-02:** Commandos se publicó el 1 dic (39 reseñas publicadas) y se sumaron 4 reseñas armadas, sin grabar: World of Warcraft, The House of the Dead (arcade, con póster), The Lost Vikings y Heroes of the Storm. **Pedidas (aclarado el 2026-12-03, con slide 00 y sufijo `-pedido`):** World of Warcraft (@nataliaconcha930) y The Lost Vikings y Heroes of the Storm (@Maktub84, un mismo comentario); The House of the Dead no es pedida. Quedan 3 reseñas de arcade y las nuevas con "Sigue con" por elegir al publicar. El pack de rankings de Xbox 360 tiene armado el pack completo, sin grabar: Top Mundial y Top Peores (PR 48 y 52), Top Precios (PR 53) y Joyas ocultas (PR 54), sincronizados a Drive el 2026-12-03; todavía no suman a la tabla.

| Categoría | Armados | Publicados | Programados | Backlog sin fecha |
|---|---:|---:|---:|---:|
| Reseñas | 93 | 46 | 0 | 47 |
| Rankings (Top Mundial + Top Precios, Top Peores y Joyas ocultas por consola; los publicados que ya se retiraron siguen contados) | 57 | 24 | 0 | 33 |
| Sagas de videojuegos | 13 | 1 | 0 | 12 |
| Specials | 7 | 2 | 0 | 5 |
| Curaduría N64-only | 5 | 0 | 0 | 5 |
| RetroNotas | 3 | 0 | 0 | 3 |
| Colecciones | 4 | 4 | 0 | 0 |
| Recopilatorios (Los 24 números 1 de 2026) | 1 | 0 | 1 | 0 |
| **TOTAL** | **183** | **77** | **1** | **105** |

Aparte, fuera de esta tabla: **Abriendo el tarro** (2 publicados: Arturo y Rodrigo; formato dependiente de
invitado, no tiene "backlog" fijo) y **2 episodios G-OLD** archivados (versiones viejas
superadas, playlist muerta, no cuentan como activo). **Colecciones** (4 de 4 publicadas) tiene además 3 reforges
(NES, N64, SNES, con gráfica nueva, armados el 2026-11-10, sin grabar) que no suman a la tabla.

---

### 1.1 Programados (leídos de YouTube con la API, 2026-12-30)

**Calendario de publicación: martes, jueves y domingo a las 20:30 (hora de Chile).** Se actualiza solo los lunes, miércoles y viernes (el día siguiente) con `scripts/youtube_estado.py` (datos en `data/youtube/estado-canal.json`). **Un video programado ya está grabado: no tocar su HTML ni sus textos.** En cada revisión se comprueba también que los publicados tengan su comentario fijado (`python scripts/youtube_comentarios.py --revisar`).

| Publicación (hora de Chile) | Título | Contenido del repo |
|---|---|---|
| Vie 1 ene 2027, 20:30 | ¿Adivinas el juego de Super Nintendo? | Short cortado de un video, sin HTML propio |
| Dom 3 ene 2027, 20:30 | Los 24 NÚMEROS 1 de 2026: de los peores a los mejores juegos retro | Recopilatorio (39:35): `docs/pautas/pauta-recopilatorio-numeros-1-2026.md` y su kit |
| Lun 4 ene 2027, 20:30 | Este juego de NES vale lo que una camioneta | Short cortado de un video, sin HTML propio |
| Mié 6 ene 2027, 20:30 | ¿Te acuerdas de la guagua del milenio? | Short cortado de un video, sin HTML propio |
| Vie 8 ene 2027, 20:30 | El Chino Ríos decía que el pasto era para las vacas | Short cortado de un video, sin HTML propio |
| Sáb 9 ene 2027, 20:30 | Smash Bros nació a escondidas de Nintendo | Short cortado de un video, sin HTML propio |
| Lun 11 ene 2027, 20:30 | El día que llegó la Super Nintendo a la casa de mi amigo | Short cortado de un video, sin HTML propio |
| Mié 13 ene 2027, 20:30 | ¿Quién pedía un juego de matemáticas para Atari? | Short cortado de un video, sin HTML propio |
| Vie 15 ene 2027, 20:30 | Vendí todo lo de Play 1 para tener la Play 2 | Short cortado de un video, sin HTML propio |
| Sáb 16 ene 2027, 20:30 | Le pedimos a TarroBot un ranking de los Marios | Short cortado de un video, sin HTML propio |
| Lun 18 ene 2027, 20:30 | El juego de Super Nintendo que se jugaba en bicicleta | Short cortado de un video, sin HTML propio |
| Mié 20 ene 2027, 20:30 | Si no está mi juego, me retiro de este canal | Short cortado de un video, sin HTML propio |
| Vie 22 ene 2027, 20:30 | Síguenos en Fotolog y Messenger | Short cortado de un video, sin HTML propio |
| Sáb 23 ene 2027, 20:30 | El partido de tenis más difícil del 98 | Short cortado de un video, sin HTML propio |
| Lun 25 ene 2027, 20:30 | Mi hijo dice que me parezco a Snorlax | Short cortado de un video, sin HTML propio |
| Mié 27 ene 2027, 20:30 | El perro de Silent Hill vive en tu barrio | Short cortado de un video, sin HTML propio |
| Vie 29 ene 2027, 20:30 | Me levantaba a las 5 de la mañana a jugar Donkey Kong | Short cortado de un video, sin HTML propio |
| Sáb 30 ene 2027, 20:30 | ¿Te acuerdas del olor del videoclub? | Short cortado de un video, sin HTML propio |

**Grabado y todavía sin fecha de publicación:** nada conocido a 2026-12-30 aparte de los programados (confirmar con Luis si hay algo grabado que no esté en YouTube). La reseña de Mighty Morphin Power Rangers se publicó el 2026-10-20. Todo lo demás del backlog (resto de reseñas y rankings) sigue sin grabar y se puede actualizar.

Tras la publicación, esos HTML y kits se retiran del estudio como el resto de lo ya publicado (regla de 2026-10-09). Qué se retira, qué se exceptúa (rankings y reforges), pendientes y registro: `docs/canal/retiro-publicados.md`.

**Retiro del estudio 2026-12-30:** se retiraron las reseñas pedidas The Last of Us, Warcraft: Orcs & Humans y Super Tennis (HTML, capturas, teleprompter, imágenes, kit y carpetas del Drive). Las tramas y trucos de `data/resenas/` se conservan.

**Retiro del estudio 2026-12-18:** se retiraron las reseñas The Lost Vikings (pedida), Double Dragon y Captain Commando, y los rankings PS1 Top Precios y PS2 Top Mundial (HTML, capturas, teleprompter, imágenes, kit, discusión, pauta y carpetas y `.docx` del Drive). Las tramas y trucos de `data/resenas/` se conservan.

**Retiro del estudio 2026-12-04:** se retiraron las reseñas Commandos y Gears of War (HTML, capturas, imágenes, kit y carpetas del Drive). Las tramas de `data/resenas/trama.json` se conservan.

**Retiro del estudio 2026-11-30:** se retiraron las reseñas Diablo y Metal Slug y el ranking PS1 Joyas ocultas (HTML, capturas, imágenes, kit, discusión y pauta, y las carpetas y `.docx` del Drive). Las tramas de `data/resenas/trama.json` se conservan.

**Retiro del estudio 2026-11-23:** se retiró el ranking Dreamcast Top Mundial (HTML, capturas, imágenes, kit, pauta y carpeta y `.docx` del Drive).

**Retiro del estudio 2026-11-20:** se retiraron las reseñas The Witcher (pedida) y Final Fight (HTML, capturas, imágenes, kit y carpetas del Drive).

**Retiro del estudio 2026-11-17:** se retiraron 4 reseñas (Yoshi's Island, Ocarina of Time, NFS Underground 2, Contra) y 11 rankings (Master System, Mega Drive Top Mundial, Atari 2600, Game Boy, GameCube Top Mundial, PS1 Top Mundial y Top Peores, N64 Top Peores, SNES Top Peores y Joyas ocultas), con pautas, discusiones, kits, HTML, capturas, imágenes y el short de Master System Top Precios (repo y Drive). Quedan solo los 7 rankings del reforge. Detalle en `docs/canal/retiro-publicados.md`.

**Retiro del estudio 2026-10-26:** se retiró la reseña de Montezuma's Revenge (HTML, capturas, imágenes, kit y carpeta del Drive).

**Retiro del estudio 2026-10-21:** se retiraron la reseña de Mighty Morphin Power Rangers, las 4 Colecciones (N64, NES, SNES, PS Vita) y la saga Zelda, con HTML, capturas, imágenes, kits de YouTube y discusiones (repo y Drive); se conservan las pautas y los shorts. **Los Rankings publicados (Top Mundial, Top Precios, Top Peores) NO se retiran hasta hacer los "reforge" (decisión de Luis 2026-10-21).**

---

### 1.2 Publicados (26 + Abriendo el Tarro + 2 G-OLD, más las Reseñas nuevas de abajo)

**Reseñas (46) — API de YouTube 2026-12-30, del más reciente al más antiguo:** Super Tennis (pedida, 29 dic), The Last of Us (pedida, 24 dic), Warcraft: Orcs & Humans (pedida, 22 dic), Captain Commando (17 dic), Double Dragon (15 dic), The Lost Vikings (pedida, 10 dic), Gears of War (Xbox 360, 3 dic), Commandos: Behind Enemy Lines (1 dic), Metal Slug (26 nov), Diablo (24 nov), Final Fight (19 nov), The Witcher (pedida, 17 nov), Contra (12 nov), Need for Speed Underground 2 (10 nov), The Legend of Zelda: Ocarina of Time (pedida, 5 nov), Yoshi's Island (3 nov), God of War (PS2, 29 oct), International Superstar Soccer (27 oct),
Montezuma's Revenge (pedida), Mighty Morphin Power Rangers (pedida), Melee (pedida), Metal Warriors (pedida), Worms Armageddon (pedida), Samurai Shodown (pedida), Doom (pedida), King of Fighters '94,
Battletoads, Super Mario World, Street Fighter II, Golden Axe, Metal Gear Solid (pedida),
Chrono Trigger, The Legend of Zelda (pedida), Cadillacs and Dinosaurs (pedida), Jewel Master
(pedida), Top Gear (pedida), Pokémon Rojo/Azul (pedida), Zombies Ate My Neighbors, Super
Metroid (pedida), Mega Man 2, Donkey Kong Country, Kirby's Adventure, Killer Instinct,
Pitfall: The Mayan Adventure (pedida), Mortal Kombat, Super Mario Bros. 3. Sus HTML, carpetas
del Drive y kits de YouTube (`docs/descripciones/`) se retiraron el 2026-10-09 (siguen en el historial de git).
Metal Warriors y Melee se retiraron el 2026-10-19, igual que los 2 Specials publicados (Día del Padre y Mes del Mar: HTML, capturas, imágenes, kit y carpeta del Drive; se conservan sus pautas, discusiones y shorts).

**Rankings (24):** PS2 Top Mundial (dom 13 dic), PS1 Top Precios (dom 6 dic), PS1 Joyas ocultas (lun 30 nov), Dreamcast Top Mundial (dom 22 nov), SNES Joyas ocultas (dom 15 nov), PS1 Top Peores (dom 8 nov), Master System Top Mundial + Top Precios, Mega Drive Top Mundial, NES
Top Mundial + Top Precios, SNES Top Mundial + Top Precios, N64 Top Mundial + Top Precios,
PS Vita Top Mundial, Atari 2600 Top Mundial + Top Precios, Game Boy Top Mundial + Top
Precios, GameCube Top Mundial, PS1 Top Mundial (dom 18 oct), N64 Top Peores (dom 11 oct), SNES Top Peores (dom 25 oct).

**Sagas (1):** Zelda.

**Specials (2):** Día del Padre (`retro-padres-gamer`), Mes del Mar / Glorias Navales
(`retro-glorias-navales`).

**Colecciones (4, al día):** N64, SNES, NES, PS Vita. **Reforges NES, N64 y SNES con gráfica nueva armados el 2026-11-10, sin grabar** (`studio/colecciones/<slug>.html`, kit y discusión en `docs/`).

**Abriendo el tarro (2):** Los tesoros numismáticos de Arturo (16 jul) y Rodrigo, el mercader de aventuras (13 sep).

**G-OLD archivado (2, discontinuado, no se repite):** "Coleccion RetroTarros N64" y
"Ranking Retrotarros vs el mundo N64" — versiones viejas de los primeros pasos del canal.

---

### 1.3 Backlog armado — listo para programar, sin fecha (105)

**Reseñas (47) — consolidado 2026-12-30 contra `studio/resenas/` (47 HTML; las publicadas ya se retiraron; todas con slide LA TRAMA salvo The Sims, que se omite por decisión de Luis):** Age of Empires II (PC), Aladdin, Altered Beast, Counter-Strike (PC), Crash Bandicoot, Devil May Cry, Earthbound, Earthworm Jim (pedida), Fatal Fury, GoldenEye 007, GTA San Andreas, Halo: Combat Evolved (Xbox, pedida), JoJo's Bizarre Adventure (pedida), Kingdom Hearts (PS2), Kirby Super Star, A Link to the Past, Shadow of the Colossus, Sonic the Hedgehog, Sonic the Hedgehog 2, Star Fox, The Sims (PC), The House of the Dead (arcade, con póster), Heroes of the Storm (pedida), World of Warcraft (pedida), Warcraft II y Warcraft III (pedidas), Donkey Kong Country 2, Super Mario RPG, Final Fight 3, Metal Gear Solid 3 y Medal of Honor: Allied Assault (pedidas, 2026-12-29), El Rey León, Call of Duty 2 y Superman 64 (pedidas, 2026-12-29), Ratchet & Clank: Going Commando, The Lord of the Rings: The Two Towers, The Wind Waker y Predator: Concrete Jungle (pedidas, 2026-12-29), Sunset Riders, Mega Man X4 y Dolucky's A-League Soccer (pedidas, 2026-12-30), Blood Will Tell (Dororo, PS2) y Nintendo World Cup (pedidas, 2026-12-30). Más **4 reseñas de juegos de origen arcade armadas el 2026-11-22**, con el póster del arcade y gráfica nueva: Tumble Pop, Snow Bros., Michael Jackson's Moonwalker y Bubble Bobble. Tumble Pop y Moonwalker tienen aún el "Sigue con" por elegir al publicar; a las cuatro les falta `proxima` tras grabar.

**Rankings (33) — consolidado 2026-12-18 contra `studio/rankings/` (Dreamcast Top Mundial, PS1 Joyas ocultas, PS1 Top Precios y PS2 Top Mundial ya se publicaron y se retiraron):**
- **Top Mundial (6):** Atari 8-bit, Saturn, Xbox, Wii, Wii U y Xbox 360.
- **Top Precios (10):** Atari 8-bit, Dreamcast, GameCube, Mega Drive, PS2, PS Vita, Saturn, Wii, Wii U y Xbox 360 (Top Precios con la auditoría canon de grial y rarezas aplicada).
- **Top Peores (11):** Atari 2600 (el piloto del formato, restaurado el 2026-11-22), Dreamcast, Game Boy (restaurado el 2026-11-22), GameCube, Mega Drive, NES, PS2, Saturn, Wii, Wii U y Xbox 360 (Saturn relaja la regla NTSC USA con 2 juegos solo Japón, avisado en pantalla). Todos con gráfica nueva y notas largas; ver sus pautas en `docs/pautas/`.
- **Joyas ocultas (6):** GameCube, Mega Drive, PS2, Wii, Wii U y Xbox 360 (SNES y PS1 ya se publicaron; el de N64 está en Curaduría N64).
- **Publicados que se conservan para su reforge (7):** N64, SNES y NES Top Mundial y Top Precios, y PS Vita Top Mundial (no son backlog; ver `docs/canal/retiro-publicados.md`).

**Sagas (12):** Donkey Kong, Kirby, Mario, Mega Man, Metal Gear, Metroid, Mortal Kombat,
Resident Evil, Smash Bros, Sonic, Street Fighter y Warcraft (cierre de la miniserie). **Sigue siendo el mayor backlog del
canal en volumen** (12 de 13 sin publicar).

**Specials (5):** Cuadrilla del Frío (`retro-cuadrilla-frio`), Día del Trabajador
(`retro-dia-trabajador`), Día del Gato (`retro-dia-del-gato`) y, armados el 2026-11-18 y el 2026-11-20 (PR 28 y 29, en master y en Drive, sin grabar), los dos capítulos del especial de juegos de película: **Mejores** (`retro-peliculas-mejores`) y **Peores** (`retro-peliculas-peores`), multi-consola, 10 juegos cada uno, con gráfica nueva y notas largas. Quedan abiertas las preguntas de la discusión para Luis y Coco y los puntos "por confirmar" de las notas.

**Curaduría N64-only (5):** Hardware Raro, Joyas Ocultas, Kirkhope Rare (biográfico
compositor), Nintendo vs PlayStation, No-Latam. **Sigue sin playlist de destino
asignada** (pendiente de decidir con Luis — ver sección 4).

**RetroNotas (3):** Lost Localizations, Chilean Arcade Scene y Consola pirata LATAM. Formato nuevo (agosto 2026),
0 publicadas todavía — sin playlist propia definida.

---

## 2. Shorts (9:16)

> **Reauditado el 2026-12-01** contra `data/youtube/estado-canal.json` (30 videos de hasta
> 2 min, todos publicados) y los HTML de `studio/shorts/shorts-html/`. El armado cuenta los
> HTML que siguen en el repo más el short de Master System Top Precios, retirado el 17 nov.

### TarroShorts (pipeline HTML + render automático)

| Sub-tipo | Armados | Publicados | Backlog |
|---|---:|---:|---:|
| Derivados de episodio (top-mundial/precios/colección + cross-console + specials) | 22 | 14 | 8 |
| De DATOS (tema curioso libre, lane TarroBot) | 15 | 7 | 8 |
| **TOTAL TarroShort** | **37** | **21** | **16** |

**Publicados (21):** `mas-caros-historia`, `mejor-consola-retro`, `mejor-consola-retro-sega`,
`mejor-mario-retro`, `mejor-zelda-retro`, `retro-glorias-navales`, `retro-padres-gamer`,
`n64-coleccion`, `n64-top-mundial`, `n64-top-precios`, `snes-coleccion`, `snes-top-mundial`,
`snes-top-precios`, `nes-top-mundial`, `datos-sonic`, `datos-tetris`, `datos-juegos-peliculas`,
`datos-ports-rotos`, `datos-clones-mario`, `datos-zelda-feos`, `datos-finales-raros`.

**Backlog (16):** `dreamcast-top-precios`, `master-system-top-precios` (retirado del repo, solo
queda en el historial), `mega-drive-top-precios`, `saturn-top-precios`, `nes-coleccion`,
`nes-top-precios`, `mejor-kirby-retro`, `exprimio-mas-la-consola`, `datos-cartuchos-caros`,
`datos-easter-egg`, `datos-game-boy`, `datos-jefes-dificiles`, `datos-mario-secretos`,
`datos-mortal-kombat`, `datos-pacman`, `datos-secretos-escondidos`.

### Shorts simples de B-roll / trivia (sin pipeline TarroBot)

9 publicados: "Generaciones Nintendo en sus controles", "controles N64", "Pequeña colección de
consolas de Nintendo 64", "La mujer que inventó los videojuegos", "El primer juego de plantas",
"Las portátiles de la colección" (la más vista del canal, 35 mil vistas), "Colección Zelda",
"Colección Mortal Kombat" y "RetroTarros" (43 s). Edición directa en CapCut, sin HTML ni
narración generada: los cuatro últimos no tienen HTML en el repo, así que se asumen simples;
**por confirmar con Luis** si alguno salió de otro pipeline.

### Shorts cortados de videos ya publicados

Al 2026-12-30: 1 publicado ("Arrendé el PEOR juego de Nintendo 64", lun 28 dic) y 17 programados del
1 al 30 de enero de 2027 (fechas en 1.1). Son recortes de 20 a 35 segundos, sin HTML propio, y no
suman a la tabla de TarroShorts.

### Lane Luis / Lane Koko (guionados, sin HTML)

Curiosidades históricas (Luis solo) y batería/performance (Koko solo). Documentados en
`docs/canal/guiones-shorts.md`.

### TarroTeaser (no es contenido final, es insumo de edición)

`tarroteaser.py` (en TarroDL, `tarrodl_taller/teaser/`) corta un teaser crudo del video master para editar en CapCut. No
se publica tal cual.

---

## 3. La brecha principal: se produce más rápido de lo que se publica

- **Sagas:** 13 armadas, 1 publicada (12 de backlog) — **sigue siendo la brecha más
  grande del canal** en proporción.
- **Reseñas:** 88 armadas, 46 publicadas, 0 programadas y 42 de backlog sin
  fecha — el formato que más rápido está publicando, y aun así sigue siendo el mayor
  backlog junto con los rankings.
- **Rankings:** 57 armados, 24 publicados, 0 programados y 33 de backlog.
- **Specials:** 7 armados, 2 publicados, 5 de backlog (con los dos de juegos de película).
- **Curaduría N64:** 5 armados, 0 publicados — sigue sin casa en el menú de playlists.
- **RetroNotas:** 3 armadas, 0 publicadas — formato nuevo, sin playlist propia todavía.
- **Colecciones sigue siendo la única categoría 100% al día** (4 armadas = 4 publicadas), con 3 reforges armados sin grabar.

## 4. Pendiente de decidir con Luis

1. Playlist de destino para la curaduría N64-only (hardware-raro, joyas-ocultas,
   kirkhope-rare, nintendo-vs-playstation, no-latam) — sigue sin casa en el menú de
   playlists del canal (arrastrado desde julio, sin resolver).
2. Playlist de destino para RetroNotas (formato nuevo, agosto 2026) — mismo problema.
3. Ritmo de publicación del backlog de Sagas, Reseñas y Rankings — ¿calendario fijo o se
   suben a medida que se van necesitando para el algoritmo? El ritmo actual de
   "Programado" en YouTube Studio (1 cada 3-4 días, casi todo Reseñas) sugiere que Reseñas
   se está usando como la cadencia principal mientras Sagas queda estancado.
4. Si los shorts de B-roll simple (sin TarroBot) siguen siendo un formato válido aparte.
5. **Confirmar con Luis el origen de 4 shorts publicados sin HTML en el repo:** "Las portátiles de la colección", "Colección Zelda", "Colección Mortal Kombat" y "RetroTarros". La sección 2 los cuenta como simples de B-roll.

---

*Fuente: pestaña "Videos" de `youtube.com/@Retrotarros` (JSON `ytInitialData` extraído en
vivo, 28 videos largos totales) + captura de YouTube Studio "Programado" (Luis,
2026-08-20) + `studio/`, `docs/pautas/pauta-*.md`, `docs/descripciones/descripcion-*.md`.
Actualizar este doc cuando cambie significativamente lo publicado/programado.*
