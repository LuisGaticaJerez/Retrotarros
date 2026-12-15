"""
comparativa.py - Retrotarros Studio Suite
=========================================
Slide COMPARATIVA nueva de las reseñas (Luis 2026-12-15): mismo estilo que la comparativa del
template TarroVision (`studio/templates/_template-tarrovision.html`). Arriba solo el titulo
COMPARATIVA (sin la linea de consolas), dos TarroVision nuevas (borde de neon) que llenan todo el
ancho, el VS como insignia sobre la union y las etiquetas de nombre vacias para escribir encima al
editar.

Dos formatos de pantalla:
  "4:3"   juegos hasta la generacion de PS1 (año 2000 o antes): el video 4:3 cubre toda la pantalla.
  "16:9"  juegos posteriores.

Se activa con data["comparativa_formato"] en el driver ("4:3" o "16:9"). Sin el campo la slide sale
como siempre (byte a byte), asi no se tocan las reseñas ya grabadas o publicadas.

Para decks ya armados (sin regenerar desde drivers viejos):
  python scripts/comparativa.py <slug> [<slug> ...]       modo prueba, dice que cambiaria
  python scripts/comparativa.py --todos --aplicar          parchea los HTML de studio/resenas/
  --formato 4:3|16:9 fuerza el formato (si no, sale del año de la slide: 2000 o antes = 4:3).

Sin tildes en el HTML (regla de assets visuales del canal).
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tarrovision as TV  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
FORMATOS = {"4:3": "nueva", "16:9": "ancha"}      # formato de pantalla -> variante de tarrovision.py
ANIO_CORTE = 2000                                  # hasta la generacion de PS1: 4:3
MARCA_CSS = "/* comparativa-nueva */"


def formato_por_anio(anio) -> str:
    """4:3 para juegos de 2000 o antes (hasta la generacion de PS1), 16:9 para los posteriores."""
    m = re.search(r"(19|20)\d\d", str(anio or ""))
    return "4:3" if (m is None or int(m.group(0)) <= ANIO_CORTE) else "16:9"


def validar(formato: str) -> str:
    if formato not in FORMATOS:
        raise ValueError(f"comparativa_formato debe ser uno de {tuple(FORMATOS)}, no {formato!r}")
    return formato


def slide(num: int, formato: str, notas_html: str = "") -> str:
    """Section completa de la slide COMPARATIVA nueva."""
    v = FORMATOS[validar(formato)]

    def celda(ch: int) -> str:
        return f'<div class="cmpn-cell">{TV.tv(ch, v)}<div class="tv-namebox"></div></div>'

    return (
        f'<section class="slide cmpn"><span class="slide-num">{num:02d}</span>'
        '<div class="cmpn-title">COMPARATIVA</div>'
        f'<div class="cmpn-grid">{celda(1)}<div class="dual-vs cmpn-vs">VS</div>{celda(2)}</div>'
        f'{notas_html}'
        '</section>'
    )


def css(formato: str) -> str:
    """CSS de la comparativa nueva: el visual de la TV nueva mas el layout a todo el ancho."""
    v = FORMATOS[validar(formato)]
    c = TV.CLASE_FORMATO[v]
    w, h = (16, 9) if v == "ancha" else (4, 3)
    return (
        MARCA_CSS + "\n" + TV.css(v) +
        ".slide.cmpn{padding:6px 12px}\n"
        ".cmpn-title{flex:none;text-align:center;font-family:'Orbitron';font-weight:900;font-size:46px;"
        "line-height:1;color:#fff;letter-spacing:2px;margin-bottom:10px}\n"
        ".cmpn-grid{flex:1;min-height:0;position:relative;display:flex;gap:16px}\n"
        ".cmpn-cell{flex:1 1 0;min-width:0;container-type:size;display:flex;flex-direction:column;"
        "align-items:center;justify-content:center;gap:8px}\n"
        f".cmpn-cell .tarrovision.tvn.{c}{{height:auto;aspect-ratio:auto;max-width:none;max-height:none;"
        f"width:calc(min(100cqw - {TV.CH_X}px,(100cqh - 62px - {TV.CH_Y}px)*{w}/{h}) + {TV.CH_X}px)}}\n"
        ".cmpn-cell .tv-namebox{min-width:260px;min-height:54px;border-color:transparent;background:none}\n"
        ".cmpn-cell .tv-namebox::before,.cmpn-cell .tv-namebox::after{display:none}\n"
        ".cmpn-grid .cmpn-vs{position:absolute;left:50%;top:calc(50% - 31px);transform:translate(-50%,-50%);z-index:5;"
        "width:96px;height:96px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:42px;"
        "background:var(--dk);border:3px solid var(--ye);box-shadow:0 0 26px rgba(255,210,63,.55)}\n"
    )


_SECCION = re.compile(r'<section class="slide[^"]*">(?:(?!</section>).)*?</section>', re.S)


def aplicar(html: str, formato: str | None = None) -> tuple[str, str]:
    """Reemplaza la slide COMPARATIVA de un deck ya armado por la nueva. Devuelve (html, formato).
    ValueError si no hay comparativa clasica (o si ya esta migrada)."""
    if 'class="slide cmpn"' in html:
        raise ValueError("ya tiene la comparativa nueva")
    for m in _SECCION.finditer(html):
        sec = m.group(0)
        if '<div class="gp-title">COMPARATIVA</div>' in sec and 'dual-grid' in sec:
            break
    else:
        raise ValueError("no encontre la slide COMPARATIVA")
    num = int(re.search(r'<span class="slide-num">(\d+)</span>', sec).group(1))
    meta = re.search(r'<div class="gp-meta">(.*?)</div>', sec)
    formato = validar(formato) if formato else formato_por_anio(meta.group(1) if meta else "")
    notas = re.search(r'<aside class="notas"[^>]*>.*</aside>', sec, re.S)
    nuevo = slide(num, formato, notas.group(0) if notas else "")
    html = html[:m.start()] + nuevo + html[m.end():]
    if MARCA_CSS not in html:
        i = html.index("</style>")
        html = html[:i] + css(formato) + html[i:]
    return html, formato


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Lleva la comparativa nueva a reseñas ya armadas.")
    ap.add_argument("slugs", nargs="*")
    ap.add_argument("--todos", action="store_true", help="todas las reseñas de studio/resenas/")
    ap.add_argument("--formato", choices=tuple(FORMATOS))
    ap.add_argument("--aplicar", action="store_true", help="escribe los HTML (sin esto, modo prueba)")
    a = ap.parse_args(argv)
    carpeta = REPO / "studio" / "resenas"
    rutas = sorted(carpeta.glob("resena-*.html")) if a.todos else [
        carpeta / (s if s.startswith("resena-") else f"resena-{s}").replace(".html", "") for s in a.slugs]
    rutas = [r if r.suffix == ".html" else r.with_suffix(".html") for r in rutas]
    if not rutas:
        ap.error("indica slugs o --todos")
    for r in rutas:
        try:
            nuevo, f = aplicar(r.read_text(encoding="utf-8"), a.formato)
        except (ValueError, FileNotFoundError) as e:
            print(f"  -  {r.stem}: {e}")
            continue
        if a.aplicar:
            r.write_text(nuevo, encoding="utf-8")
        print(f"  {'OK' if a.aplicar else '..'} {r.stem}: comparativa {f}")
    if not a.aplicar:
        print("Modo prueba: agrega --aplicar para escribir.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
