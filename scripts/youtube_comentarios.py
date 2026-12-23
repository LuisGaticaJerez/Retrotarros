"""Publica en cada video el comentario del canal que despues se fija (los textos de data/youtube/comentarios-fijados.json).

La API de YouTube permite comentar, pero NO fijar: el pin se pone a mano o con el navegador (menu de tres puntos del comentario).
Seguro por defecto: sin --aplicar solo lee el canal y muestra que publicaria. Nunca comenta dos veces: si el video ya tiene un
comentario del canal con el mismo texto lo omite, y si tiene otro distinto lo muestra y tambien lo omite (se decide a mano).
Guarda lo publicado en data/youtube/comentarios-publicados.json (video -> id del comentario), con el enlace directo para fijarlo.

Uso:
  python scripts/youtube_comentarios.py                          # prueba: no escribe nada
  python scripts/youtube_comentarios.py --aplicar [--max 20]     # publica por tandas (pide confirmar)
  python scripts/youtube_comentarios.py --solo id1,id2 [...]
  python scripts/youtube_comentarios.py --corregir [--aplicar]   # edita los ya publicados cuyo texto cambio en el JSON
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import youtube_aplicar as A

REPO = Path(__file__).resolve().parent.parent
TEXTOS = REPO / "data" / "youtube" / "comentarios-fijados.json"
REGISTRO = REPO / "data" / "youtube" / "comentarios-publicados.json"
CANAL = "UCMTWPCGLwJV1L262vCdCz9g"


def _plano(texto: str) -> str:
    return " ".join(texto.split())


def comentarios_del_canal(yt, video: str) -> list[dict]:
    """Comentarios principales escritos por el canal en ese video (id y texto)."""
    out, tok = [], None
    while True:
        r = yt.commentThreads().list(part="snippet", videoId=video, maxResults=100, textFormat="plainText", pageToken=tok).execute()
        for it in r.get("items", []):
            c = it["snippet"]["topLevelComment"]
            if c["snippet"].get("authorChannelId", {}).get("value") == CANAL:
                out.append({"id": c["id"], "texto": c["snippet"]["textDisplay"]})
        tok = r.get("nextPageToken")
        if not tok:
            return out


def decidir(texto: str, propios: list[dict]) -> str:
    """publicar | ya-esta | otro (el canal ya comento algo distinto)."""
    if any(_plano(p["texto"]) == _plano(texto) for p in propios):
        return "ya-esta"
    return "otro" if propios else "publicar"


def enlace(video: str, comentario: str) -> str:
    return f"https://www.youtube.com/watch?v={video}&lc={comentario}"


def corregir(yt, items: list[dict], registro: dict, aplicar: bool) -> None:
    """Edita SOLO comentarios que publico este script (estan en el registro) y cuyo texto ya no calza con el JSON."""
    cambios = []
    for i in items:
        r = registro.get(i["video"])
        actual = next((p for p in comentarios_del_canal(yt, i["video"]) if p["id"] == r["comentario"]), None) if r else None
        if actual and _plano(actual["texto"]) != _plano(i["texto"]):
            cambios.append((i, actual))
            print(f"\n== {i['video']} | {i['titulo'][:70]}\n   ANTES: {actual['texto']}\n   AHORA: {i['texto']}")
    print(f"\n{len(cambios)} comentarios por corregir.")
    if not aplicar:
        print("Modo prueba: no se escribio nada.")
        return
    if input(f"Editar {len(cambios)} comentarios? escribe SI: ").strip() != "SI":
        sys.exit("Cancelado.")
    for i, actual in cambios:
        yt.comments().update(part="snippet", body={"id": actual["id"], "snippet": {"textOriginal": i["texto"]}}).execute()
        print(f"OK {enlace(i['video'], actual['id'])}")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--solo", default="", help="ids de video separados por coma")
    ap.add_argument("--max", type=int, default=20, help="cuantos publicar como maximo en esta corrida")
    ap.add_argument("--pausa", type=float, default=15, help="segundos entre comentarios")
    ap.add_argument("--incluir-otros", action="store_true", help="publica tambien donde el canal ya comento algo distinto")
    ap.add_argument("--corregir", action="store_true", help="edita los comentarios del registro cuyo texto cambio (solo esos)")
    ap.add_argument("--aplicar", action="store_true")
    a = ap.parse_args()
    items = json.loads(TEXTOS.read_text(encoding="utf-8"))["comentarios"]
    solo = {x for x in a.solo.split(",") if x}
    items = [i for i in items if not solo or i["video"] in solo]
    registro = json.loads(REGISTRO.read_text(encoding="utf-8")) if REGISTRO.exists() else {}
    yt = A.servicio()
    if a.corregir:
        return corregir(yt, items, registro, a.aplicar)
    ids = [i["video"] for i in items]
    publicos = set()
    for n in range(0, len(ids), 50):
        r = yt.videos().list(part="status", id=",".join(ids[n:n + 50])).execute()
        publicos |= {v["id"] for v in r.get("items", []) if v["status"]["privacyStatus"] == "public"}
    pendientes = []
    for i in items:
        vid = i["video"]
        if vid not in publicos:
            print(f"OMITIDO (no es publico) {vid} | {i['titulo'][:60]}")
            continue
        try:
            propios = comentarios_del_canal(yt, vid)
        except Exception as e:  # noqa: BLE001
            print(f"ERROR al leer {vid}: {e}")
            continue
        d = decidir(i["texto"], propios)
        print(f"\n== {d.upper()} {vid} | {i['titulo'][:70]}")
        if d == "ya-esta":
            continue
        for p in propios:
            print(f"   EL CANAL YA DIJO ({p['id']}): {_plano(p['texto'])[:300]}")
        print(f"   TEXTO: {i['texto']}")
        if d == "publicar" or a.incluir_otros:
            pendientes.append(i)
    print(f"\n{len(pendientes)} comentarios por publicar de {len(items)}.")
    if not a.aplicar:
        print("Modo prueba: no se escribio nada. Usa --aplicar para publicar.")
        return
    tanda = pendientes[:a.max]
    if input(f"Publicar {len(tanda)} comentarios como el canal ({50 * len(tanda)} de 10000 unidades de cuota)? escribe SI: ").strip() != "SI":
        sys.exit("Cancelado.")
    ok = 0
    for n, i in enumerate(tanda):
        if n:
            time.sleep(a.pausa)   # sin rafagas: YouTube puede tomarlas como spam
        cuerpo = {"snippet": {"videoId": i["video"], "topLevelComment": {"snippet": {"textOriginal": i["texto"]}}}}
        try:
            r = yt.commentThreads().insert(part="snippet", body=cuerpo).execute()
        except Exception as e:  # noqa: BLE001
            print(f"ERROR {i['video']}: {e}\nSe detiene la tanda.")
            break
        cid = r["snippet"]["topLevelComment"]["id"]
        registro[i["video"]] = {"comentario": cid, "enlace": enlace(i["video"], cid), "publicado": time.strftime("%Y-%m-%d"), "fijado": False}
        REGISTRO.write_text(json.dumps(registro, ensure_ascii=False, indent=2), encoding="utf-8")
        ok += 1
        print(f"OK {enlace(i['video'], cid)}")
    print(f"Listo: {ok} de {len(tanda)} publicados. Falta fijarlos.")


if __name__ == "__main__":
    main()
