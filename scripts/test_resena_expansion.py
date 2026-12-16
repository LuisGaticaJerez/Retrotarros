"""Pruebas de la slide LA EXPANSION de las reseñas (resena_deck.py, resena_lint.py y resena_teleprompter.py).
Nace con la miniserie de Warcraft (Luis 2026-12-16): cada reseña de la saga cierra con su expansion.
Sin pytest: `python scripts/test_resena_expansion.py`. Sale con 1 si algo falla.
"""
from __future__ import annotations
import copy
import re
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import resena_deck as D  # noqa: E402
import resena_lint as L  # noqa: E402
import resena_teleprompter as T  # noqa: E402
from test_resena_lint import _data  # noqa: E402
from test_tarrovision import GOLDEN, _h  # noqa: E402

SLUG_TMP = "_test-expansion-tmp"
EXPANSION = {"nombre": "La Expansion de Prueba", "anio": "1996",
             "vinetas": [["NUEVA CAMPAÑA", "Un mundo nuevo para explorar."],
                         ["HEROES", "Unidades con nombre propio."],
                         ["OTRO ESTUDIO", "La partio un estudio y la termino otro."]]}
NOTAS = {"titulo": "LA EXPANSION", "lineas": ["Detalle uno.", "Detalle dos."], "cue": "Mostrarla."}


def _generar(data: dict) -> str:
    ruta = D.REPO / "studio" / "resenas" / f"{SLUG_TMP}.html"
    try:
        return D.generar_resena(data, SLUG_TMP, teleprompter=False).read_text(encoding="utf-8")
    finally:
        if ruta.exists():
            ruta.unlink()


def _con_expansion(**extra) -> dict:
    d = _data(grafica="nueva", **extra)
    d["expansion"] = copy.deepcopy(EXPANSION)
    d["notas"] = {**d["notas"], "expansion": dict(NOTAS)}
    return d


def test_sin_expansion_no_cambia_nada():
    html = _generar(_data(grafica="clasica"))
    assert _h(html) == GOLDEN["resena_clasica"]
    assert "LA EXPANSION" not in html


def test_con_expansion_va_antes_del_veredicto():
    html = _generar(_con_expansion())
    orden = [html.index(m) for m in (">GRAFICOS Y SONIDO HOY<", ">LA EXPANSION<", "VEREDICTO RETROTARROS")]
    assert orden == sorted(orden), orden
    assert "LA EXPANSION DE PRUEBA · 1996 · GAMEPLAY" in html
    assert "OTRO ESTUDIO" in html and "<h4>LA EXPANSION</h4>" in html
    nums = re.findall(r'<span class="slide-num">(\d+)</span>', html)
    assert nums == [f"{i:02d}" for i in range(1, len(nums) + 1)], nums


def test_expansion_mal_formada_no_sale():
    d = _con_expansion()
    d["expansion"]["vinetas"] = d["expansion"]["vinetas"][:2]
    assert ">LA EXPANSION<" not in _generar(d)


def test_lint_revisa_tildes_y_notas_de_la_expansion():
    d = _con_expansion()
    d["expansion"]["vinetas"][0][1] = "Un mundo nuevo y mágico."
    errores, _ = L.revisar(d, SLUG_TMP)
    assert any("expansion.vinetas" in e for e in errores), errores
    d = _con_expansion()
    del d["notas"]["expansion"]
    _, avisos = L.revisar(d, SLUG_TMP)
    assert any("'expansion'" in a for a in avisos), avisos


def test_teleprompter_sigue_la_numeracion_del_deck():
    d = _con_expansion()
    claves = [s["clave"] for s in T.secciones(d)]
    assert claves.index("audiovisual") + 1 == claves.index("expansion") == claves.index("veredicto") - 1, claves
    html = _generar(d)
    assert len(re.findall(r'<span class="slide-num">', html)) == len(claves)


if __name__ == "__main__":
    fallos = 0
    for nombre, fn in list(globals().items()):
        if nombre.startswith("test_") and callable(fn):
            try:
                fn()
                print(f"OK   {nombre}")
            except Exception:
                fallos += 1
                print(f"FALLA {nombre}")
                traceback.print_exc()
    print(f"\n{fallos} fallas")
    sys.exit(1 if fallos else 0)
