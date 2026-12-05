"""Pruebas del teleprompter universal (scripts/teleprompter.py), sobre un deck sintetico.

Sin pytest: `python scripts/test_teleprompter.py`. Sale con codigo 1 si alguna falla.
"""
from __future__ import annotations
import sys
import tempfile
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import teleprompter as T  # noqa: E402
from resena_teleprompter import renderizar  # noqa: E402

DECK = """<html><head><title>RETROTARROS · PRUEBA TOP</title></head><body>
<section class="slide"><span class="slide-num">01</span><div class="title">LOS MAS CAROS</div>
<aside class="notas"><div class="n-pc"><h4>POR CONFIRMAR ANTES DE GRABAR</h4><div class="n-line">Fecha dudosa</div></div>
<h4>INTRO · DATOS BOMBA</h4><div class="n-line">Dato uno</div><div class="n-cue">Gancho</div></aside></section>
<section class="slide"><span class="slide-num">02</span><span class="g-pip">10</span><span class="g-pip">9</span>
<div class="rank"><span class="hash">#</span>10</div><div class="game-price">USD 385</div><div class="tv-brand">TARROVISION</div>
<div class="game-title">JUEGO X</div><aside class="notas"><h4>DATO EXTRA</h4><div class="n-line">Apunte &lt;a&gt;</div>
<h4>OTRO BLOQUE</h4><div class="n-line">Mas</div></aside></section>
<section class="slide"><span class="slide-num">03</span><div class="title">TU TURNO</div></section>
</body></html>"""


def test_secciones():
    g = {"slides": {"02": {"guion": ["Hola", "[PAUSA: gameplay]"], "minutos": 2}}}
    secs, pc, titulo = T.secciones_desde_html(DECK, g)
    assert len(secs) == 3 and titulo == "PRUEBA TOP"
    assert secs[0]["titulo"] == "PORTADA" and pc == ["Fecha dudosa"]
    assert secs[0]["bloque"]["cue"] == "Gancho" and secs[0]["bloque"]["lineas"] == ["Dato uno"]
    assert secs[1]["titulo"] == "#10 · JUEGO X · USD 385", secs[1]["titulo"]
    assert secs[1]["bloque"]["lineas"] == ["Apunte <a>", "▸ OTRO BLOQUE", "Mas"]
    assert "TARROVISION" not in secs[1]["pantalla"] and secs[1]["min"] == 2
    assert secs[2]["min"] == T.MINUTOS_DEFECTO and secs[2]["titulo"] == "TU TURNO"


def test_render():
    secs, pc, titulo = T.secciones_desde_html(DECK, {"slides": {"02": {"guion": ["Hola"]}}})
    with tempfile.TemporaryDirectory() as tmp:
        html = renderizar(secs, titulo, "prueba", pc, Path(tmp) / "t.html").read_text(encoding="utf-8")
    assert html.count('class="sec"') == 3 and "Apunte &lt;a&gt;" in html and "Fecha dudosa" in html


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
