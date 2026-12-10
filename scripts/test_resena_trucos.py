"""Pruebas de la slide TRUCOS Y TECNICAS de las reseñas (resena_deck.py, resena_lint.py y
aplicar_trucos.py). Sin pytest: `python scripts/test_resena_trucos.py`. Sale con 1 si algo falla.
"""
from __future__ import annotations
import copy
import json
import re
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import aplicar_trucos as A  # noqa: E402
import resena_deck as D  # noqa: E402
import resena_lint as L  # noqa: E402
from test_resena_lint import _data  # noqa: E402
from test_tarrovision import GOLDEN, _h  # noqa: E402

SLUG_TMP = "_test-trucos-tmp"
TRUCOS = [["EL PRIMERO", "Un truco que se descubrio con los años."],
          ["EL SEGUNDO", "Otra tecnica de la comunidad."],
          ["EL TERCERO", "Un atajo que no rompe el juego."]]
NOTAS = {"titulo": "TRUCOS · APUNTES", "lineas": ["Detalle uno.", "Detalle dos."], "cue": "Mostrarlo."}
ENTRADA = {"trucos": TRUCOS, "notas": NOTAS, "guion": ["Frase uno.", "[PAUSA: mostrar]"], "minutos": 2.5,
           "fuentes": ["https://a.example", "https://b.example"]}


def _generar(data: dict) -> str:
    ruta = D.REPO / "studio" / "resenas" / f"{SLUG_TMP}.html"
    try:
        return D.generar_resena(data, SLUG_TMP, teleprompter=False).read_text(encoding="utf-8")
    finally:
        if ruta.exists():
            ruta.unlink()


def _base(**extra) -> dict:
    return _data(grafica="nueva", **extra)


def _con_trucos(base: dict) -> dict:
    d = copy.deepcopy(base)
    d["trucos"] = copy.deepcopy(TRUCOS)
    d["notas"] = {**d["notas"], "trucos": dict(NOTAS)}
    return d


def test_sin_trucos_no_cambia_nada():
    html = _generar(_data(grafica="clasica"))
    assert _h(html) == GOLDEN["resena_clasica"]
    assert "TRUCOS Y TECNICAS" not in html


def test_con_trucos_va_despues_de_jugabilidad():
    html = _generar(_con_trucos(_base()))
    orden = [html.index(m) for m in (">JUGABILIDAD HOY<", ">TRUCOS Y TECNICAS<", ">GRAFICOS Y SONIDO HOY<")]
    assert orden == sorted(orden), orden
    assert "EL SEGUNDO" in html and "<h4>TRUCOS · APUNTES</h4>" in html
    nums = re.findall(r'<span class="slide-num">(\d+)</span>', html)
    assert nums == [f"{i:02d}" for i in range(1, len(nums) + 1)], nums


def test_parche_da_lo_mismo_que_generar():
    for base in (_base(), _base(pedido={"autor": "Fulano", "texto": "Hagan este", "fecha": "2026"})):
        slug_ok = SLUG_TMP + ("-pedido" if base.get("pedido") else "")
        sin = D.generar_resena(base, slug_ok, teleprompter=False)
        try:
            sin_html = sin.read_text(encoding="utf-8")
            con_html = D.generar_resena(_con_trucos(base), slug_ok, teleprompter=False).read_text(encoding="utf-8")
        finally:
            sin.unlink()
        parchado, num, nueva = A.parchar_html(sin_html, ENTRADA)
        assert nueva and parchado == con_html, f"el parche no calza con generar ({slug_ok})"
        otra, num2, nueva2 = A.parchar_html(parchado, ENTRADA)   # re-correr no duplica
        assert otra == parchado and num2 == num and not nueva2


def test_guion_corre_claves():
    guion = {"titulo": "X", "slides": {f"{i:02d}": {"guion": [f"s{i}"]} for i in range(1, 10)}, "fuentes": ["https://a.example"]}
    g = A.parchar_guion(guion, 7, ENTRADA, True)
    assert list(g["slides"]) == [f"{i:02d}" for i in range(1, 11)]
    assert g["slides"]["06"]["guion"] == ["s6"] and g["slides"]["08"]["guion"] == ["s7"]
    assert g["slides"]["07"]["guion"] == ENTRADA["guion"]
    assert g["fuentes"] == ["https://a.example", "https://b.example"]


def test_lint_trucos():
    d = _con_trucos(_base())
    assert L._errores_trucos(d) == []
    d["trucos"] = d["trucos"][:2]
    assert L._errores_trucos(d)
    d = _con_trucos(_base())
    d["trucos"][0][1] = "Un truco rápido"
    errores, _ = L.revisar(d, "x")
    assert any("trucos[0]" in e for e in errores), errores
    _, avisos = L.revisar(_base(), "x")
    assert any("TRUCOS Y TECNICAS" in a for a in avisos)
    _, avisos = L.revisar(_base(sin_trucos="sin trucos"), "x")
    assert not any("TRUCOS Y TECNICAS" in a for a in avisos)


def test_trucos_json_bien_formado():
    if not A.TRUCOS_JSON.exists():
        return
    datos = json.loads(A.TRUCOS_JSON.read_text(encoding="utf-8"))
    for slug, e in datos.items():
        if e.get("sin_trucos"):
            continue
        assert A.revisar_entrada(slug, e) == [], A.revisar_entrada(slug, e)
        texto = json.dumps(e["notas"], ensure_ascii=False) + json.dumps(e["guion"], ensure_ascii=False)
        assert not re.search("[áéíóúüÁÉÍÓÚÜ]", texto), f"tilde en notas o guion de {slug}"


def main() -> int:
    fallas = 0
    for nombre, fn in sorted(globals().items()):
        if nombre.startswith("test_") and callable(fn) and fn.__module__ == "__main__":
            try:
                fn()
                print(f"ok    {nombre}")
            except Exception:
                fallas += 1
                print(f"FALLA {nombre}")
                traceback.print_exc()
    print(f"\n{'TODO OK' if not fallas else str(fallas) + ' falla(s)'}")
    return 1 if fallas else 0


if __name__ == "__main__":
    sys.exit(main())
