"""
teleprompter.py - Retrotarros Studio Suite
Teleprompter para CUALQUIER deck ya generado (reseñas y rankings), sin regenerarlo
(Luis 2026-12-05).

    python scripts/teleprompter.py <slug> [<slug> ...]
    python scripts/teleprompter.py --todos        (todo lo que tenga guion en data/guiones/)

Lee el HTML commiteado (lo ubica find_html, igual que capture-slides.py) y el guion
de data/guiones/<slug>.json, y escribe <carpeta-del-html>/teleprompter/<slug>-teleprompter.html.
El deck y sus capturas no se tocan: el teleprompter es un archivo aparte.

De cada slide del deck se saca: el numero, un titulo (el juego en los rankings, la seccion
en las reseñas), lo que se ve en pantalla (resumido) y los APUNTES (las notas de la tecla N).
Del JSON se saca el GUION, lo que se lee textual:

    {
      "titulo": "PS2 · Top Precios",            (opcional, para la cabecera)
      "slides": {
        "01": {"guion": ["frase", "[PAUSA: mostrar gameplay]", ...], "minutos": 1.5},
        ...
      }
    }

Una slide sin entrada sale con "Sin guion: improvisar con los apuntes" y sus apuntes a la
vista. Las lineas entre corchetes son indicaciones; las que parten con "[PAUSA" detienen el
texto. Sin "minutos", cada slide vale MINUTOS_DEFECTO.
"""
from __future__ import annotations
import argparse
import json
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _studio_layout import find_html  # noqa: E402
from resena_teleprompter import renderizar  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
GUIONES = REPO / "data" / "guiones"
MINUTOS_DEFECTO = 1.5

# Texto de relleno de la TarroVision y la barra de progreso: no dice nada del contenido.
_RUIDO = re.compile(
    r"TARROVISION|CH \d+|NO SIGNAL|Inserta gameplay aqui( · (16:9|4:3))?|▶ POR QUE"
)


def _txt(e) -> str:
    return " ".join(e.get_text(" ", strip=True).split()) if e else ""


def _limpio(t: str) -> str:
    t = _PIPS.sub(" ", _RUIDO.sub(" ", t))
    return " ".join(t.split())


# Primera palabra de la cabecera de las notas -> nombre de la slide (reseñas y portadas).
_NOMBRES = {"INTRO": "PORTADA", "PEDIDO": "EL PEDIDO", "FICHA": "FICHA TECNICA", "EPOCA": "CONTEXTO DE EPOCA",
            "CONTEXTO": "CONTEXTO DE EPOCA", "JUGABILIDAD": "JUGABILIDAD HOY", "TRUCOS": "TRUCOS Y TECNICAS",
            "AUDIOVISUAL": "GRAFICOS Y SONIDO HOY"}
_PIPS = re.compile(r"(?:(?<!\S)(?:\d{1,2}|R|★)\s+){5,}")


def _titulo(slide, notas) -> str:
    """Titulo corto de la slide: el juego (con su puesto) en un ranking; si no, la cabecera
    de las notas o el texto principal."""
    juego = _txt(slide.select_one(".game-title"))
    if juego:
        precio = _txt(slide.select_one(".game-price"))
        rango = ""
        num = slide.select_one(".hash")
        if num and num.parent:
            rango = _txt(num.parent).replace(" ", "")
            rango = rango if re.fullmatch(r"#\d+", rango) else ""
        badge = _txt(slide.select_one(".badge-text, .g-badge, .rareza-badge"))
        partes = [p for p in (rango or badge, juego, precio) if p]
        return " · ".join(partes)
    h4 = None
    if notas:
        for h in notas.find_all("h4"):
            if not h.find_parent(class_=["n-pc", "n-guion"]):
                h4 = _txt(h).split(" · ")[0]
                break
    if h4 and h4.upper() in _NOMBRES:
        return _NOMBRES[h4.upper()]
    otro = _txt(slide.select_one(".title, .div-title, .cover-title"))
    if otro:
        return otro[:70]
    if h4:
        return h4[:70]
    return _limpio(_txt(slide))[:60]


def _apuntes(notas) -> tuple[list[str], list[str], str]:
    """(apuntes, por_confirmar, cue) del <aside class="notas">. Se salta el bloque GUION."""
    lineas, pc, cue = [], [], ""
    if not notas:
        return lineas, pc, cue
    for g in notas.select(".n-guion"):
        g.extract()
    for bloque in notas.select(".n-pc"):
        pc += [_txt(x) for x in bloque.select(".n-line")]
        bloque.extract()
    for e in notas.find_all(["h4", "div"], recursive=True):
        clases = e.get("class") or []
        if e.name == "h4":
            if lineas:  # las cabeceras siguientes separan bloques dentro de la misma nota
                lineas.append(f"▸ {_txt(e)}")
        elif "n-line" in clases:
            lineas.append(_txt(e))
        elif "n-cue" in clases:
            cue = (cue + " " + _txt(e)).strip()
    return lineas, pc, cue


def secciones_desde_html(html: str, guion: dict) -> tuple[list[dict], list[str], str]:
    sopa = BeautifulSoup(html, "html.parser")
    slides = guion.get("slides") or {}
    secs, por_confirmar = [], []
    for i, slide in enumerate(sopa.select("section.slide"), start=1):
        notas = slide.find("aside", class_="notas")
        if notas:
            notas.extract()
        titulo = _titulo(slide, notas)
        for num in slide.select(".slide-num, .g-pip, .tv-noscreen, .no-capture"):
            num.extract()
        lineas, pc, cue = _apuntes(notas)
        por_confirmar += pc
        pantalla = _limpio(_txt(slide))
        if len(pantalla) > 220:
            pantalla = pantalla[:217].rsplit(" ", 1)[0] + "..."
        entrada = slides.get(f"{i:02d}") or {}
        secs.append({
            "num": i, "clave": f"{i:02d}", "titulo": titulo, "pantalla": pantalla,
            "bloque": {"guion": entrada.get("guion") or [], "lineas": lineas, "cue": cue},
            "min": float(entrada.get("minutos") or MINUTOS_DEFECTO),
        })
    titulo_doc = _txt(sopa.find("title")).split("·")[-1].strip()
    return secs, por_confirmar, guion.get("titulo") or titulo_doc


def generar(slug: str) -> Path:
    ruta_guion = GUIONES / f"{slug}.json"
    guion = json.loads(ruta_guion.read_text(encoding="utf-8")) if ruta_guion.exists() else {}
    html_path = find_html(slug)
    secs, pc, titulo = secciones_desde_html(html_path.read_text(encoding="utf-8"), guion)
    extra = [s for s in (guion.get("slides") or {}) if not s.isdigit() or int(s) > len(secs)]
    if extra:
        raise ValueError(f"{slug}: el guion trae slides que el deck no tiene: {extra}")
    return renderizar(secs, titulo, slug, pc, html_path.parent / "teleprompter" / f"{slug}-teleprompter.html")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("slugs", nargs="*")
    ap.add_argument("--todos", action="store_true", help="todos los slugs con guion en data/guiones/")
    a = ap.parse_args(argv)
    slugs = list(a.slugs)
    if a.todos:
        slugs += sorted(p.stem for p in GUIONES.glob("*.json"))
    if not slugs:
        ap.error("indica uno o mas slugs, o --todos")
    for slug in slugs:
        print(generar(slug))
    return 0


if __name__ == "__main__":
    sys.exit(main())
