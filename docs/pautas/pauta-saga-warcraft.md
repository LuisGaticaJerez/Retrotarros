# RETROTARROS — Pauta de miniserie

*Nostalgia + Juegos + Música*

**Miniserie Warcraft: tres reseñas pedidas + un cierre con el ranking de la saga**

Documento de trabajo · Luis Balbrigame & Coco

---

## Propósito

Pedido de **@ginko2218** en la reseña de Diablo (comentario del 16 de diciembre de 2026): *"sería pulento que reseñaran la saga de Warcraft (1, 2 y 3 + expansión)"*. El coordinador propuso dos caminos (un video largo de saga o una miniserie) y Luis eligió la **miniserie** el mismo día: una reseña de 20 a 30 minutos por juego, con su expansión al final, y un video corto de cierre con el ranking y la comparativa.

Ninguno de los tres juegos ni sus expansiones estaba publicado, armado ni grabado en el canal (revisado contra `data/youtube/estado-canal.json` del 14 de diciembre, `studio/resenas/` y el inventario). Lo de Blizzard ya en el canal: Diablo (publicada), The Lost Vikings (publicada), y World of Warcraft y Heroes of the Storm (armadas, sin grabar, también pedidas).

## Los cuatro videos

| # | Slug | Juego | Veredicto | Comparativa | Slides |
|---|---|---|---|---|---|
| 1 | `resena-warcraft-orcs-and-humans-pedido` | Warcraft: Orcs & Humans (MS-DOS, nov 1994) | MEMORABLE | DOS 1994 vs Warcraft I: Remastered (2024), 4:3 | 11 |
| 2 | `resena-warcraft-ii-tides-of-darkness-pedido` | Warcraft II: Tides of Darkness (MS-DOS, 5 dic 1995) + Beyond the Dark Portal (1996) | JUEGAZO | PC 1995 vs The Dark Saga de PlayStation (1997), 4:3 | 12 |
| 3 | `resena-warcraft-iii-reign-of-chaos-pedido` | Warcraft III: Reign of Chaos (Windows y Mac, 3 jul 2002) + The Frozen Throne (1 jul 2003) | IMPRESCINDIBLE | Original 2002 vs Reforged (2020), 16:9 por la regla del año | 12 |
| 4 | `saga-warcraft` | Cierre: la evolución en tres TarroVision 4:3 y el ranking #3 a #1 | — | WC1, WC2 y WC3 lado a lado | 8 |

Orden de publicación sugerido: 1, 2, 3 y el cierre. Después puede ir World of Warcraft (pedida por @nataliaconcha930), que el cierre deja anunciada.

## Reglas aplicadas

1. Las tres son reseñas **pedidas**: slide 00 "NOS LO PIDIERON" con la captura del comentario (`studio/resenas/img/resenas/<juego>-pedido.png`), sufijo `-pedido` y crédito al aire en la portada, el pedido y el cierre de cada una.
2. Gráfica nueva, slide LA TRAMA con TarroVision, TRUCOS Y TÉCNICAS (en `data/resenas/trucos.json`), comparativa nueva (`comparativa_formato`), notas en dos capas (guion y apuntes) y teleprompter.
3. **Slide nueva LA EXPANSIÓN** (opcional en `resena_deck.py`, campo `expansion` del DATA): va después de GRÁFICOS Y SONIDO HOY y antes del VEREDICTO, con TarroVision y tres viñetas. La usan WC2 (Beyond the Dark Portal) y WC3 (The Frozen Throne). Sin el campo, ninguna reseña cambia (prueba de hash en `scripts/test_resena_expansion.py`).
4. Nada de crítica en pantalla. La recepción de Reforged (Metacritic 59 y la reacción de los jugadores) va solo en los apuntes de la comparativa del 3, para decirla con datos si sale el tema.
5. Ninguno está en la colección de Retrotarros (CSV de GameEye): sale "NO ESTÁ EN LA COLECCIÓN". De Blizzard tenemos Diablo III (Switch) y dos cartuchos de SNES donde Blizzard fue desarrollador (RPM Racing y The Death and Return of Superman).
6. El cierre usa `top_deck.py` (gráfica nueva, caja alta) en la carpeta de sagas, más una slide LA EVOLUCIÓN que inserta el driver. Criterio del ranking: manda el veredicto de cada reseña y después el legado; las expansiones cuentan junto a su juego; World of Warcraft no entra (otro género, tiene su reseña).

## Duración estimada

| Video | Guion leído | Meta |
|---|---|---|
| Parte 1 | ~1.800 palabras, ~13 min | 25 min con pausas e improvisación |
| Parte 2 | ~1.900 palabras, ~14 min | 28 min (suma la expansión) |
| Parte 3 | ~1.900 palabras, ~14 min | 29 min (trama de 4 min + expansión) |
| Cierre | ~780 palabras, ~6 min | ~10 min |

## Por confirmar (sale también arriba de las notas de cada portada)

- WC1: día de salida (15 o 23 de noviembre de 1994), ventas del primer año (400 mil según Patrick Wyatt, 100 mil según warcraft.wiki) y el origen del nombre (dos versiones).
- WC2: fecha del Mac (diciembre de 1995 o agosto de 1996), fecha de Beyond the Dark Portal (16 de mayo de 1996 según Wikipedia) y año de The Dark Saga (1997).
- WC3: cifra de ventas (un millón en el primer mes; 4,4 millones enviadas) y el parche de diciembre de 2003 de la campaña de Rexxar.

## Fuentes principales

- Wikipedia: Warcraft: Orcs & Humans, Warcraft II: Tides of Darkness, Beyond the Dark Portal, Warcraft III: Reign of Chaos, The Frozen Throne, Warcraft III: Reforged, Defense of the Ancients.
- GamesRadar, *The making of Warcraft: Orcs & Humans* (entrevista a Patrick Wyatt) y Kotaku, *The inside story of the making of Warcraft* parte 2 (Wyatt).
- warcraft.wiki.gg: fichas de los juegos, Primera Guerra y las páginas de códigos de WC1, WC2 y WC3.
- Blizzard News: Warcraft 30th Anniversary Direct (remasters de 2024).
- Guías de estrategia de Battle.net (espejo de Hive Workshop): muro de granjas de WC2, creepeo y control del héroe de WC3; guía de PC Gamer de WC1 (textfiles.com) y foro de GOG.

## Imágenes

Cajas de PC de Norteamérica tomadas de las fichas de Wikipedia (400 px de ancho, revisadas en mosaico) en `studio/resenas/img/resenas/` y copiadas a `studio/sagas/img/saga-warcraft/`. Captura del comentario de @ginko2218 sacada del video de Diablo.

---

**Slug:** `saga-warcraft`
**Última actualización:** 2026-12-16
