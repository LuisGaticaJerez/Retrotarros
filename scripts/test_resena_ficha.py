"""Pruebas de la ficha ampliada (scripts/ficha.py). Sin pytest: `python scripts/test_resena_ficha.py`."""
from __future__ import annotations
import re
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ficha as F  # noqa: E402
from test_resena_trucos import _base, _generar  # noqa: E402

E_ = {"lanzamiento": "1 de mayo de 1993", "publicado_por": "Nintendo", "direccion": ["DIRECCION", "Alguien"],
      "musica": "Otra persona", "jugadores": "1 a 2", "copia": "Cartucho suelto",
      "hardware": {"titulo": "DENTRO DEL CARTUCHO", "items": [["8 MEGAS", "1 MB de memoria"]]},
      "notas": ["Apunte nuevo."], "guion": ["Frase nueva."],
      "fuentes": ["https://a.example", "https://b.example"]}


def test_generar_y_parchar_dan_lo_mismo():
    base = _generar(_base())
    directo = _generar(_base(ficha=E_))
    assert F.parchar_html(base, E_)[0] == directo


def test_se_puede_re_correr():
    una = F.parchar_html(_generar(_base()), E_)[0]
    assert F.parchar_html(una, E_)[0] == una


def test_campos_y_orden():
    html = F.parchar_html(_generar(_base()), E_)[0]
    rotulos = re.findall(r'<span class="lbl">([^<]*)</span>', html)
    assert "AÑO" not in rotulos and rotulos[1:3] == ["LANZAMIENTO", "PUBLICADO POR"], rotulos
    assert "DENTRO DEL CARTUCHO" in html and "Apunte nuevo." in html


def test_sin_datos_conserva_el_anio():
    html = F.parchar_html(_generar(_base()), {"musica": "X"})[0]
    assert '<span class="lbl">AÑO</span>' in html and "ficha-hw\"" not in html


def test_copia_solo_si_esta_en_la_coleccion():
    assert "ficha-copia\">" not in F.parchar_html(_generar(_base(en_coleccion=False)), E_)[0]
    assert "ficha-copia\">" in F.parchar_html(_generar(_base(en_coleccion=True)), E_)[0]


def test_revisar_entrada():
    assert F.revisar_entrada("x", E_) == []
    assert F.revisar_entrada("x", {**E_, "musica": "José"})
    assert F.revisar_entrada("x", {**E_, "fuentes": ["https://a.example"]})


def test_datos_del_repo_validos():
    errores = [x for s, e in F.cargar().items() for x in F.revisar_entrada(s, e)]
    assert not errores, errores


if __name__ == "__main__":
    fallas = 0
    for nombre, fn in list(globals().items()):
        if nombre.startswith("test_") and callable(fn):
            try:
                fn()
                print("ok ", nombre)
            except Exception:
                fallas += 1
                print("FALLA", nombre)
                traceback.print_exc()
    sys.exit(1 if fallas else 0)
