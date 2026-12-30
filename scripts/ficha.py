"""
ficha.py - Retrotarros Studio Suite
Ficha tecnica ampliada de las reseñas (Luis 2026-12-30): lanzamiento, publicado por, direccion,
musica, jugadores, lo que trae el cartucho (o lo que pedia el PC) y que copia tiene la coleccion.

Datos en data/resenas/ficha.json (clave = slug de salida). Todo campo es opcional: lo que no se
pudo confirmar con fuentes no va y no se muestra. Sin entrada, la ficha sale como siempre.

    {"resena-x": {
        "lanzamiento": "9 de marzo de 1996 (Japon)",     (pantalla: sin tildes, sin critica)
        "publicado_por": "Nintendo",
        "direccion": ["DIRECCION", "Nombre"],            (o DISEÑO, CREADOR, etc.)
        "musica": "Nombre",
        "jugadores": "1 a 2",
        "hardware": {"titulo": "DENTRO DEL CARTUCHO", "items": [["32 MEGAS", "4 MB de memoria"]]},
        "copia": "Cartucho suelto de SNES",              (solo si esta en la coleccion)
        "notas": ["apunte para quien presenta"],
        "guion": ["frase que se lee en camara"],
        "fuentes": ["url", "url"]}}

`generar_resena` la aplica sola. Para decks ya armados:

    python scripts/ficha.py <slug> [...]            (modo prueba)
    python scripts/ficha.py --todos --aplicar       (escribe HTML y guion; despues teleprompter)
"""
from __future__ import annotations
import argparse
import html as _html
import json
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
FICHA_JSON = REPO / "data" / "resenas" / "ficha.json"
GUIONES = REPO / "data" / "guiones"
RESENAS = REPO / "studio" / "resenas"
_TILDES = re.compile("[áéíóúüÁÉÍÓÚÜ]")
CAMPOS = ("lanzamiento", "publicado_por", "musica", "jugadores", "copia")

CSS = (
    '<style id="ficha-plus">'
    ".ficha-detail.plus .ficha-info{gap:14px;min-width:0}"
    ".ficha-detail.plus .ficha-title{font-size:52px}"
    ".ficha-detail.plus .ficha-stats{gap:10px 28px;padding:14px 24px}"
    ".ficha-detail.plus .ancha{grid-column:1/-1}"
    ".ficha-detail.plus .ficha-stat .lbl{font-size:12px;margin-bottom:5px}"
    ".ficha-detail.plus .ficha-stat .val{font-size:28px;line-height:1.15}"
    ".ficha-detail.plus .chips.muchas{gap:6px}"
    ".ficha-detail.plus .chips.muchas .chip{padding:4px 8px}"
    ".ficha-detail.plus .chips.muchas .chip b{font-size:15px}"
    ".ficha-hw{border-left:4px solid var(--mg);background:rgba(255,46,136,.08);padding:12px 24px}"
    ".ficha-hw h4{font-family:'Press Start 2P';font-size:14px;color:var(--mg);letter-spacing:2px;margin:0 0 10px}"
    ".ficha-hw .row{display:flex;flex-wrap:wrap;gap:12px 44px}"
    ".ficha-hw b{display:block;font-family:'Orbitron';font-size:30px;color:var(--ye)}"
    ".ficha-hw small{font-family:'Share Tech Mono';font-size:22px;color:#fff}"
    ".ficha-detail.plus .ficha-copia{align-self:flex-start;font-family:'Share Tech Mono';font-size:26px;"
    "color:var(--cy);margin-top:-4px}"
    "</style>"
)

_SECCION = re.compile(r"<section class=\"slide[^\"]*\"[^>]*>(?:(?!</section>).)*?<div class=\"ficha-detail.*?</section>", re.S)
_STAT = re.compile(r'<div class="ficha-stat[^"]*"><span class="lbl">([^<]*)</span><span class="val">(.*?)</span></div>'
                   r'(?=<div class="ficha-stat|</div>)', re.S)


def _esc(s) -> str:
    return _html.escape(str(s), quote=False)


def cargar() -> dict:
    return json.loads(FICHA_JSON.read_text(encoding="utf-8")) if FICHA_JSON.exists() else {}


def revisar_entrada(slug: str, e: dict) -> list[str]:
    errores = []
    hw = e.get("hardware") or {}
    visibles = [e.get(c) for c in CAMPOS] + list(e.get("direccion") or []) + [hw.get("titulo")]
    visibles += [x for par in hw.get("items") or [] for x in par]
    errores += [f"tilde en pantalla: {v!r}" for v in visibles if v and _TILDES.search(str(v))]
    if hw and not (hw.get("titulo") and hw.get("items") and all(len(p) == 2 for p in hw["items"])):
        errores.append("hardware mal formado")
    if e.get("direccion") and len(e["direccion"]) != 2:
        errores.append("direccion debe ser [rotulo, nombre]")
    if len(e.get("fuentes") or []) < 2:
        errores.append("menos de dos fuentes")
    return [f"{slug}: {x}" for x in errores]


def _stat(rotulo: str, valor: str, ancha: bool = False) -> str:
    clase = "ficha-stat ancha" if ancha else "ficha-stat"
    return f'<div class="{clase}"><span class="lbl">{rotulo}</span><span class="val">{valor}</span></div>'


def parchar_seccion(seccion: str, e: dict) -> str:
    """La slide de ficha con los campos de `e`. Parte de la slide clasica o de una ya ampliada."""
    actuales = {k: v for k, v in _STAT.findall(seccion)}
    consola = actuales.get("CONSOLA") or actuales.get("CONSOLAS")
    if not consola:
        raise ValueError("no encuentro la consola en la ficha")
    if consola.count('class="chip') - consola.count('class="chips') > 4:
        consola = consola.replace('class="chips"', 'class="chips muchas"')
    stats = [_stat("CONSOLAS" if consola.count("<b>") > 1 else "CONSOLA", consola, True)]
    if e.get("lanzamiento"):
        stats.append(_stat("LANZAMIENTO", _esc(e["lanzamiento"])))
    elif actuales.get("AÑO"):
        stats.append(_stat("AÑO", actuales["AÑO"]))
    if e.get("publicado_por"):
        stats.append(_stat("PUBLICADO POR", _esc(e["publicado_por"])))
    for rotulo in ("DESARROLLADOR", "GENERO"):
        if actuales.get(rotulo):
            stats.append(_stat(rotulo, actuales[rotulo]))
    if e.get("direccion"):
        stats.append(_stat(_esc(e["direccion"][0]), _esc(e["direccion"][1])))
    if e.get("musica"):
        stats.append(_stat("MUSICA", _esc(e["musica"])))
    if e.get("jugadores"):
        stats.append(_stat("JUGADORES", _esc(e["jugadores"])))

    hardware = ""
    if e.get("hardware"):
        items = "".join(f"<div><b>{_esc(a)}</b><small>{_esc(b)}</small></div>" for a, b in e["hardware"]["items"])
        hardware = (f'<div class="ficha-hw"><h4>{_esc(e["hardware"]["titulo"])}</h4>'
                    f'<div class="row">{items}</div></div>')
    owned = re.search(r'<div class="ficha-owned[^"]*">[^<]*</div>', seccion).group(0)
    if e.get("copia") and "faltan" not in owned:
        extra = f'<div class="ficha-copia">{_esc(e["copia"])}</div>'
    else:
        m = re.search(r'<div class="ficha-familia">.*?</div>', seccion)
        extra = m.group(0) if m else ""

    inicio = seccion.index('<div class="ficha-stats">')
    fin = seccion.index('<aside class="notas">') if '<aside class="notas">' in seccion else seccion.index("</section>")
    cola = seccion[fin:]
    nuevo = (seccion[:inicio] + '<div class="ficha-stats">' + "".join(stats) + "</div>"
             + hardware + owned + extra + "</div></div>")
    nuevo = nuevo.replace('class="ficha-detail"', 'class="ficha-detail plus"', 1)
    for linea in e.get("notas") or []:
        marca = f'<div class="n-line">{_esc(linea)}</div>'
        if marca not in cola and "</aside>" in cola:
            cola = cola.replace("</aside>", marca + "</aside>", 1)
    return nuevo + cola


def parchar_html(html: str, e: dict) -> tuple[str, int]:
    """(html con la ficha ampliada, numero de la slide). Se puede re-correr."""
    m = _SECCION.search(html)
    if not m:
        raise ValueError("el deck no tiene slide de ficha")
    seccion = parchar_seccion(m.group(0), e)
    num = int(re.search(r'<span class="slide-num">(\d+)</span>', seccion).group(1))
    html = html[:m.start()] + seccion + html[m.end():]
    if '<style id="ficha-plus">' not in html:
        html = html.replace("</head>", CSS + "</head>", 1)
    return html, num


def parchar_guion(guion: dict, num: int, e: dict) -> dict:
    bloque = (guion.get("slides") or {}).get(f"{num:02d}")
    if bloque is not None:
        lineas = bloque.setdefault("guion", [])
        lineas += [x for x in e.get("guion") or [] if x not in lineas]
    fuentes = list(guion.get("fuentes") or [])
    fuentes += [f for f in e.get("fuentes") or [] if f.startswith("http") and f not in fuentes]
    if fuentes:
        guion["fuentes"] = fuentes
    return guion


def aplicar(slug: str, e: dict, escribir: bool) -> str:
    errores = revisar_entrada(slug, e)
    if errores:
        raise ValueError("\n".join(errores))
    ruta = RESENAS / f"{slug}.html"
    html, num = parchar_html(ruta.read_text(encoding="utf-8"), e)
    if escribir:
        ruta.write_text(html, encoding="utf-8")
        ruta_guion = GUIONES / f"{slug}.json"
        if ruta_guion.exists():
            guion = parchar_guion(json.loads(ruta_guion.read_text(encoding="utf-8")), num, e)
            ruta_guion.write_text(json.dumps(guion, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return f"{slug}: slide {num:02d}{'' if escribir else ' [prueba]'}"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Ficha tecnica ampliada de reseñas ya armadas.")
    ap.add_argument("slugs", nargs="*")
    ap.add_argument("--todos", action="store_true")
    ap.add_argument("--aplicar", action="store_true")
    a = ap.parse_args(argv)
    datos = cargar()
    slugs = list(a.slugs) + (sorted(datos) if a.todos else [])
    if not slugs:
        ap.error("indica uno o mas slugs, o --todos")
    for slug in slugs:
        if slug not in datos:
            print(f"{slug}: no tiene entrada en {FICHA_JSON.name}")
        elif not (RESENAS / f"{slug}.html").exists():
            print(f"{slug}: ya no existe el HTML, se omite")
        else:
            print(aplicar(slug, datos[slug], a.aplicar))
    return 0


if __name__ == "__main__":
    sys.exit(main())
