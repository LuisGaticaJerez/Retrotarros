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
    items = json.loads(C.TEXTOS.read_text(encoding="utf-8"))["comentarios"]
    assert len({i["video"] for i in items}) == len(items), "video repetido"
    for i in items:
        t = i["texto"]
        assert t and "REDACTAR" not in t and "—" not in t and "?" in t, i["slug"]
        assert not re.search(r"\b(vos|contanos|contáno|tenés|querés|sabés|decime)\b|Koko", t, re.I), i["slug"]
    print(f"OK test_youtube_comentarios ({len(items)} textos)")


if __name__ == "__main__":
    main()
