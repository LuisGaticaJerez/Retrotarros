"""Corrige un dato malo en la descripcion (o el titulo) publicada de UN video: reemplaza un texto exacto por otro y deja el resto intacto.

Seguro por defecto: sin --aplicar solo muestra el antes y el despues. Al aplicar guarda un respaldo y pide confirmar.
Los textos van en un JSON: {"video": id, "buscar": "...", "poner": "..."}; "buscar" debe aparecer exactamente una vez.
Con "campo": "title" corrige el titulo. --video usa la misma correccion en otro video.
Uso: python scripts/youtube_corregir.py data/youtube/correcciones/<archivo>.json [--video ID] [--aplicar]
"""
import argparse
import json
import sys
import time
from pathlib import Path

import youtube_aplicar as A


def corregir(desc: str, buscar: str, poner: str) -> str:
    if desc.count(buscar) != 1:
        raise ValueError(f"el texto a corregir aparece {desc.count(buscar)} veces, tiene que ser 1")
    return desc.replace(buscar, poner)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("archivo")
    ap.add_argument("--video", help="id del video, si no es el del JSON")
    ap.add_argument("--aplicar", action="store_true")
    a = ap.parse_args()
    c = json.loads(Path(a.archivo).read_text(encoding="utf-8"))
    campo = c.get("campo", "description")
    if campo not in ("title", "description"):
        sys.exit(f"campo no valido: {campo}")
    c["video"] = a.video or c["video"]
    yt = A.servicio()
    snips = A.leer_snippets(yt, [c["video"]])
    sn = snips[c["video"]]
    nueva = corregir(sn[campo], c["buscar"], c["poner"])
    if campo == "title" and len(nueva) > 100:
        sys.exit(f"el titulo queda de {len(nueva)} caracteres, el maximo es 100")
    print(f"== {c['video']} | {sn['title']}\n   ANTES: {c['buscar']}\n   AHORA: {c['poner']}")
    if not a.aplicar:
        print("Modo prueba: no se escribio nada.")
        return
    resp = A.REPO / "data" / "youtube" / f"respaldo-api-{time.strftime('%Y-%m-%d-%H%M%S')}.json"
    resp.write_text(json.dumps(snips, ensure_ascii=False, indent=2), encoding="utf-8")
    if input("Escribir la correccion en YouTube? escribe SI: ").strip() != "SI":
        sys.exit("Cancelado.")
    yt.videos().update(part="snippet", body=A.cuerpo_snippet(c["video"], sn, **{campo: nueva})).execute()
    for _ in range(6):   # YouTube demora unos segundos en devolver el texto nuevo
        time.sleep(5)
        if A.leer_snippets(yt, [c["video"]])[c["video"]][campo] == nueva:
            print("OK")
            return
    print("AVISO: el texto leido no calza")


if __name__ == "__main__":
    main()
