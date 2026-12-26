"""Pruebas de youtube_estado.py: condiciones de subida y lectura de la lista de subidas (sin red ni git). Uso: python scripts/test_youtube_estado.py"""
import contextlib
import io
import sys
import types
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.modules.setdefault("youtube_aplicar", types.SimpleNamespace(REPO=Path(".")))
import youtube_estado as E  # noqa: E402

OK = ("a" * 40, "chore(canal): estado del canal 2026-12-08", ["data/youtube/estado-canal.json", "data/youtube/historial/estado-2026-12-08.json"])


class CanalFalso:
    """API falsa: paginas de la lista de subidas y los videos que siguen vivos en el canal."""

    def __init__(self, paginas, vivos):
        self.paginas, self.vivos = paginas, vivos

    def playlistItems(self):
        return types.SimpleNamespace(list=self._lista)

    def videos(self):
        return types.SimpleNamespace(list=self._videos)

    def _lista(self, pageToken=None, **_):
        n = int(pageToken or 0)
        r = {"items": [{"contentDetails": {"videoId": i}} for i in self.paginas[n]]}
        if n + 1 < len(self.paginas):
            r["nextPageToken"] = str(n + 1)
        return types.SimpleNamespace(execute=lambda: r)

    def _videos(self, id, **_):
        ids = id.split(",")
        assert len(ids) <= 50 and len(set(ids)) == len(ids)
        r = {"items": [{"id": i, "snippet": {"title": i, "publishedAt": "2026-12-01T00:00:00Z"}, "status": {"privacyStatus": "public"},
                        "statistics": {"viewCount": "10"}, "contentDetails": {"duration": "PT1M"}} for i in ids if i in self.vivos]}
        return types.SimpleNamespace(execute=lambda: r)


def probar_lectura() -> None:
    def leer(paginas, vivos, conocidos):
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            videos = E.leer_todo(CanalFalso(paginas, vivos), {i: i for i in conocidos})
        return sorted(v["id"] for v in videos), salida.getvalue()

    # sin problemas: sale igual y sin avisos
    assert leer([["a", "b"], ["c"]], "abc", "ab") == (["a", "b", "c"], "")
    # b repetido entre paginas tapa a d: queda una vez y d se recupera
    ids, aviso = leer([["a", "b"], ["b", "c"]], "abcd", "abcd")
    assert ids == ["a", "b", "c", "d"] and "'d'" in aviso and "puede faltar" not in aviso
    # x se borro de verdad: no vuelve
    assert leer([["a", "b"]], "ab", "abx") == (["a", "b"], "")
    # repetido sin nada conocido que recuperar: avisa
    ids, aviso = leer([["a", "b"], ["b"]], "ab", "ab")
    assert ids == ["a", "b"] and "puede faltar" in aviso
    # mas de 50 ids se piden por tandas
    muchos = [f"v{n}" for n in range(70)]
    assert len(leer([muchos[:50], muchos[50:]], muchos, [])[0]) == 70


def main() -> None:
    probar_lectura()
    m = E.motivo_para_no_subir
    assert m("master", [OK], False, 0) is None
    assert m("master", [OK], False, 3) is None
    assert m("master", [OK], True, 0) is None
    assert "atrasado" in m("master", [OK], True, 3)
    assert "rama" in m("claude/x", [OK], False, 0)
    assert "no hay commit" in m("master", [], False, 0)
    otro = ("b" * 40, "PS Vita: ranking", ["studio/x.html"])
    assert "otros commits" in m("master", [otro, OK], False, 0)
    assert "no es el del estado" in m("master", [otro], False, 0)
    mixto = (OK[0], OK[1], OK[2] + ["docs/canal/inventario-contenido.md"])
    assert "no son del estado" in m("master", [mixto], False, 0)
    print("OK test_youtube_estado")


if __name__ == "__main__":
    main()
