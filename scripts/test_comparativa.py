"""Pruebas de la comparativa nueva de las reseñas (scripts/comparativa.py).
Uso: python scripts/test_comparativa.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import comparativa as CMP  # noqa: E402
from resena_lint import revisar  # noqa: E402

CLASICA = (
    '<html><head><style>.x{}</style></head><body><div class="deck">'
    '<section class="slide"><span class="slide-num">04</span><div class="gp-title">CONTEXTO</div></section>'
    '<section class="slide"><span class="slide-num">05</span><div class="gp-head"><div class="gp-title">COMPARATIVA</div>'
    '<div class="gp-meta">SNES · {anio}</div></div><div class="dual-grid"><div class="dual-cell"></div></div>'
    '<aside class="notas"><div>NOTA DE PRUEBA</div></aside></section>'
    '<section class="slide"><span class="slide-num">06</span></section></div></body></html>'
)


def main():
    fallos = []

    def ok(cond, msg):
        if not cond:
            fallos.append(msg)

    ok(CMP.formato_por_anio("1993") == "4:3", "1993 deberia ser 4:3")
    ok(CMP.formato_por_anio(2000) == "4:3", "2000 deberia ser 4:3")
    ok(CMP.formato_por_anio("XBOX · 2001") == "16:9", "2001 deberia ser 16:9")
    try:
        CMP.slide(5, "21:9")
        fallos.append("formato invalido no lanzo ValueError")
    except ValueError:
        pass

    html, f = CMP.aplicar(CLASICA.replace("{anio}", "1993"))
    ok(f == "4:3", "aplicar 1993 deberia dar 4:3")
    ok(html.count('class="slide cmpn"') == 1, "falta la slide nueva")
    ok('<div class="dual-grid' not in html, "quedo la comparativa clasica")
    ok("NOTA DE PRUEBA" in html, "se perdieron las notas")
    ok('<span class="slide-num">05</span>' in html, "cambio la numeracion")
    ok("tarrovision tvn cuatro3" in html, "la TV no es 4:3")
    ok(html.count(CMP.MARCA_CSS) == 1, "CSS ausente o duplicado")
    ok(html.count('<div class="tv-namebox"></div>') == 2, "las etiquetas deben ir vacias")
    ok("SNES · 1993" not in html, "quedo la linea de consolas")
    try:
        CMP.aplicar(html)
        fallos.append("aplicar dos veces no lanzo ValueError")
    except ValueError:
        pass
    html2, f2 = CMP.aplicar(CLASICA.replace("{anio}", "2004"))
    ok(f2 == "16:9" and "tarrovision tvn ancha" in html2, "2004 deberia ser 16:9")

    errores = revisar({"comparativa_formato": "5:4"}, "resena-prueba")
    texto = str(errores)
    ok("comparativa_formato" in texto, "el lint no marca un formato invalido")

    if fallos:
        print("FALLAS:\n  " + "\n  ".join(fallos))
        return 1
    print("TODO OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
