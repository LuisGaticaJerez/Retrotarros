"""
aplicar_trucos.py - Retrotarros Studio Suite
Agrega la slide TRUCOS Y TECNICAS (Luis 2026-12-05) a reseñas YA generadas, sin regenerarlas.

    python scripts/aplicar_trucos.py <slug> [<slug> ...]      (modo prueba: no escribe)
    python scripts/aplicar_trucos.py <slug> ... --aplicar     (escribe HTML y guion)
    python scripts/aplicar_trucos.py --todos [--aplicar]      (todo lo que tenga entrada en trucos.json)

Lee data/resenas/trucos.json (clave = slug de salida, ej. resena-star-fox):

    {"resena-star-fox": {
        "trucos": [[titulo, texto], x3],          (pantalla: sin tildes, sin critica)
        "notas": {"titulo": "TRUCOS · APUNTES", "lineas": [...], "cue": "..."},
        "guion": ["frase", "[PAUSA: mostrar el truco]", ...],   (teleprompter, se lee textual)
        "minutos": 2.5,
        "fuentes": ["url", ...]},
     "resena-x": {"sin_trucos": "motivo (con el visto bueno de Luis)"}}

Que hace con cada reseña:
  1. En studio/resenas/<slug>.html inserta la slide justo despues de JUGABILIDAD HOY, con la misma
     TarroVision de esa slide (canal siguiente), y corre en 1 el numero de slide y el canal de las
     que vienen despues. El resultado es el mismo HTML que da generar_resena con `trucos` en el DATA
     (lo prueba test_resena_trucos.py).
  2. En data/guiones/<slug>.json corre en 1 las claves de slide desde ese punto y agrega la de
     trucos con su guion y minutos; suma las fuentes.
  Si la slide ya existe, solo reemplaza su contenido y el guion de esa slide (se puede re-correr).
Despues hay que regenerar el teleprompter (python scripts/teleprompter.py <slug>) y las capturas.
"""
from __future__ import annotations
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import resena_deck as D  # noqa: E402
from resena_lint import _errores_trucos, _TILDES  # noqa: E402

REPO = D.REPO
TRUCOS_JSON = REPO / "data" / "resenas" / "trucos.json"
GUIONES = REPO / "data" / "guiones"
RESENAS = REPO / "studio" / "resenas"
TITULO = "TRUCOS Y TECNICAS"

_SECCION = re.compile(r"<section class=\"slide[^\"]*\"[^>]*>.*?</section>", re.S)


def _secciones(html: str) -> list[re.Match]:
    return list(_SECCION.finditer(html))


def _indice(secs: list[re.Match], titulo: str) -> int | None:
    marca = f'<div class="gp-title">{titulo}</div>'
    for i, m in enumerate(secs):
        if marca in m.group(0):
            return i
    return None


def _subir_canal(sec: str) -> str:
    return re.sub(r'<span class="tv-channel">CH (\d+)</span>',
                  lambda m: f'<span class="tv-channel">CH {int(m.group(1)) + 1:02d}</span>', sec)


def _subir_num(sec: str) -> str:
    return re.sub(r'<span class="slide-num">(\d+)</span>',
                  lambda m: f'<span class="slide-num">{int(m.group(1)) + 1:02d}</span>', sec, count=1)


def slide_trucos(jugabilidad: str, entrada: dict) -> str:
    """La slide de trucos a partir de la de jugabilidad: misma cabecera y TarroVision, canal +1."""
    corte = jugabilidad.index('<div class="gp-side">')
    cabeza = jugabilidad[:corte].replace('<div class="gp-title">JUGABILIDAD HOY</div>',
                                          f'<div class="gp-title">{TITULO}</div>', 1)
    cabeza = _subir_num(_subir_canal(cabeza))
    vinetas = D._vinetas({"trucos": entrada["trucos"]}, "trucos")
    if not vinetas:
        raise ValueError("trucos mal formados")
    return cabeza + f'<div class="gp-side">{vinetas}</div></div>' + D._notas(entrada.get("notas")) + "</section>"


def parchar_html(html: str, entrada: dict) -> tuple[str, int, bool]:
    """Devuelve (html nuevo, numero 1-based de la slide de trucos, True si la slide era nueva)."""
    secs = _secciones(html)
    j = _indice(secs, "JUGABILIDAD HOY")
    if j is None:
        raise ValueError("el deck no tiene slide JUGABILIDAD HOY")
    nueva = slide_trucos(secs[j].group(0), entrada)
    t = _indice(secs, TITULO)
    if t is not None:   # ya estaba: se reemplaza en su lugar
        m = secs[t]
        return html[:m.start()] + nueva + html[m.end():], t + 1, False
    partes, ultimo = [], 0
    for i, m in enumerate(secs):
        partes.append(html[ultimo:m.start()])
        sec = m.group(0)
        if i > j:
            sec = _subir_num(_subir_canal(sec))
        partes.append(sec)
        if i == j:
            partes.append("\n" + nueva)
        ultimo = m.end()
    partes.append(html[ultimo:])
    return "".join(partes), j + 2, True


def parchar_guion(guion: dict, num: int, entrada: dict, nueva: bool) -> dict:
    slides = guion.get("slides") or {}
    if nueva:
        corridas = {}
        for k, v in slides.items():
            n = int(k)
            corridas[f"{n + 1 if n >= num else n:02d}"] = v
        slides = corridas
    bloque = {"minutos": entrada.get("minutos", 2.5), "guion": entrada.get("guion") or []}
    slides[f"{num:02d}"] = bloque
    salida = dict(guion)
    salida["slides"] = dict(sorted(slides.items()))
    fuentes = list(guion.get("fuentes") or [])
    fuentes += [f for f in entrada.get("fuentes") or [] if f not in fuentes]
    if fuentes:
        salida["fuentes"] = fuentes
    return salida


def revisar_entrada(slug: str, entrada: dict) -> list[str]:
    errores = _errores_trucos({"trucos": entrada.get("trucos")})
    for t in entrada.get("trucos") or []:
        for x in t[:2]:
            if _TILDES.search(str(x)):
                errores.append(f"tilde en pantalla: {x!r}")
    if not entrada.get("guion"):
        errores.append("falta el guion")
    if len(entrada.get("fuentes") or []) < 2:
        errores.append("menos de dos fuentes")
    return [f"{slug}: {e}" for e in errores]


def aplicar(slug: str, entrada: dict, escribir: bool) -> str:
    if entrada.get("sin_trucos"):
        return f"{slug}: sin trucos ({entrada['sin_trucos']}), no se toca"
    errores = revisar_entrada(slug, entrada)
    if errores:
        raise ValueError("\n".join(errores))
    ruta_html = RESENAS / f"{slug}.html"
    html, num, nueva = parchar_html(ruta_html.read_text(encoding="utf-8"), entrada)
    ruta_guion = GUIONES / f"{slug}.json"
    if escribir:
        ruta_html.write_text(html, encoding="utf-8")
        if ruta_guion.exists():
            guion = json.loads(ruta_guion.read_text(encoding="utf-8"))
            ruta_guion.write_text(json.dumps(parchar_guion(guion, num, entrada, nueva), ensure_ascii=False,
                                             indent=1) + "\n", encoding="utf-8")
    estado = "nueva" if nueva else "reemplazada"
    sin_guion = "" if ruta_guion.exists() else " (sin data/guiones: el guion va en las notas del driver)"
    return f"{slug}: slide {num:02d} {estado}{'' if escribir else ' [prueba]'}{sin_guion}"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("slugs", nargs="*")
    ap.add_argument("--todos", action="store_true")
    ap.add_argument("--aplicar", action="store_true", help="escribe (sin esto es modo prueba)")
    a = ap.parse_args(argv)
    datos = json.loads(TRUCOS_JSON.read_text(encoding="utf-8"))
    slugs = list(a.slugs) + (sorted(datos) if a.todos else [])
    if not slugs:
        ap.error("indica uno o mas slugs, o --todos")
    for slug in slugs:
        if slug not in datos:
            print(f"{slug}: no tiene entrada en {TRUCOS_JSON.name}")
            continue
        print(aplicar(slug, datos[slug], a.aplicar))
    return 0


if __name__ == "__main__":
    sys.exit(main())
