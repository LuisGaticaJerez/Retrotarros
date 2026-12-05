"""Pruebas de la vista teleprompter de las reseñas (scripts/resena_teleprompter.py).

Sin pytest: `python scripts/test_resena_teleprompter.py`. Sale con codigo 1 si alguna falla.
Usa carpetas temporales propias: no depende de archivos del estudio.
"""
from __future__ import annotations
import copy
import sys
import tempfile
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import resena_deck as D  # noqa: E402
import resena_teleprompter as T  # noqa: E402
from test_resena_lint import _data  # noqa: E402


def _con_guion() -> dict:
    d = _data(grafica="nueva")
    d["notas"] = copy.deepcopy(d["notas"])
    d["notas"]["portada"]["guion"] = ["Hoy en la reseña: <Juego> & cia."]
    d["notas"]["veredicto"]["guion"] = ["Nuestro veredicto."]
    return d


def test_sin_guion_no_escribe():
    with tempfile.TemporaryDirectory() as tmp:
        assert T.generar_teleprompter(_data(grafica="nueva"), "x", Path(tmp)) is None
        assert not list(Path(tmp).iterdir())


def test_marcas_igual_a_slides_del_deck():
    d = _con_guion()
    with tempfile.TemporaryDirectory() as tmp:
        html = T.generar_teleprompter(d, "x", Path(tmp)).read_text(encoding="utf-8")
    assert html.count('class="sec"') == len(T.secciones(d))
    assert "SLIDE 01" in html and "PORTADA" in html and "VEREDICTO" in html
    assert "&lt;Juego&gt; &amp; cia." in html          # escapa el guion
    assert "Sin guion: improvisar con los apuntes." in html  # bloque sin guion
    assert 'class="apuntes siempre"' in html            # sin guion, los apuntes se ven igual


def test_minutos_pausas_y_miniaturas():
    d = _con_guion()
    d["notas"]["portada"]["guion"].append("[PAUSA: mostrar gameplay]")
    d["notas"]["portada"]["guion"].append("[Mostrar el cartucho]")
    d["notas"]["ficha"]["minutos"] = 2.5
    secs = T.secciones(d)
    assert secs[1]["min"] == 2.5 and secs[0]["min"] == T.MINUTOS["portada"]
    with tempfile.TemporaryDirectory() as tmp:
        html = T.generar_teleprompter(d, "x", Path(tmp)).read_text(encoding="utf-8")
    assert html.count('class="cue pausa"') == 1 and html.count('class="cue"') == 1
    assert "META 2:30 MIN" in html
    assert html.count('class="mini"') == len(secs) and 'id="pAhora"' in html and 'id="pSigue"' in html


def test_numeracion_con_pedido_y_trama():
    d = _con_guion()
    d["pedido"] = {"img": "x.png"}
    d["trama"] = {"premisa": "p", "actos": [["A", "a"], ["B", "b"], ["C", "c"]]}
    claves = [s["clave"] for s in T.secciones(d)]
    assert claves[:5] == ["pedido", "portada", "ficha", "contexto", "trama"]
    assert claves[-1] == "cierre"


def test_deck_muestra_guion_en_notas():
    d = _con_guion()
    ruta = D.REPO / "studio" / "resenas" / "_test-tp-tmp.html"
    try:
        html = D.generar_resena(d, "_test-tp-tmp", teleprompter=False).read_text(encoding="utf-8")
    finally:
        ruta.unlink(missing_ok=True)
    assert 'class="n-guion"' in html and ".n-guion" in html


def main() -> int:
    fallas = 0
    pruebas = [v for k, v in globals().items() if k.startswith("test_")]
    for p in pruebas:
        try:
            p()
        except Exception:
            fallas += 1
            print(f"FALLA {p.__name__}")
            traceback.print_exc()
    print(f"{'OK' if not fallas else 'FALLAS'} {len(pruebas) - fallas}/{len(pruebas)} pruebas")
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main())
