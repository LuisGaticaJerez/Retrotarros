"""Pruebas de youtube_comentarios.py y de sus textos (sin red). Uso: python scripts/test_youtube_comentarios.py"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import youtube_comentarios as C  # noqa: E402


def _hilo(canal, cid, texto):
    return {"snippet": {"topLevelComment": {"id": cid, "snippet": {"authorChannelId": {"value": canal}, "textDisplay": texto}}}}


class _Yt:
    """Dos paginas de comentarios: el del canal viene en la segunda."""
    def commentThreads(self):
        return self

    def list(self, pageToken=None, **_):
        self.pag = pageToken
        return self

    def execute(self):
        if self.pag is None:
            return {"items": [_hilo("UCotro", "a", "hola")], "nextPageToken": "2"}
        return {"items": [_hilo(C.CANAL, "b", "Hola  a todos")]}


def main() -> None:
    propios = C.comentarios_del_canal(_Yt(), "x")
    assert [p["id"] for p in propios] == ["b"]
    assert C.decidir("Hola a todos", propios) == "ya-esta"
    assert C.decidir("Otra cosa", propios) == "otro"
    assert C.decidir("Otra cosa", []) == "publicar"
    vids = [{"id": x, "estado": "publicado", "titulo": t} for x, t in [("v1", "Uno"), ("v2", "Dos"), ("v3", "Tres"), ("v4", "Cuatro"), ("v5", "Short")]]
    vids.append({"id": "v6", "estado": "programado", "titulo": "Seis"})
    its = C.resolver([{"video": "v1"}, {"video": "buscar:dos"}, {"video": "buscar:seis"}, {"video": "v3"}], vids)
    assert [i["video"] for i in its] == ["v1", "v2", "v3"]
    f = C.revisar({"comentarios": its, "sin_comentario": ["v5"]}, vids, {"v1": {"fijado": True}, "v3": {"fijado": False}})
    assert {k: [v["id"] for v in x] for k, x in f.items()} == {"sin_texto": ["v4"], "sin_publicar": ["v2"], "sin_fijar": ["v3"]}
    items = json.loads(C.TEXTOS.read_text(encoding="utf-8"))["comentarios"]
    assert len({i["video"] for i in items}) == len(items), "video repetido"
    for i in items:
        t = i["texto"]
        assert t and "REDACTAR" not in t and "—" not in t and "?" in t, i["slug"]
        assert not re.search(r"\b(vos|contanos|contáno|tenés|querés|sabés|decime)\b|Koko", t, re.I), i["slug"]
    print(f"OK test_youtube_comentarios ({len(items)} textos)")


if __name__ == "__main__":
    main()
