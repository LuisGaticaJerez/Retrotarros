"""Pruebas de las condiciones de subida de youtube_estado.py (sin red ni git). Uso: python scripts/test_youtube_estado.py"""
import sys
import types
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.modules.setdefault("youtube_aplicar", types.SimpleNamespace(REPO=Path(".")))
import youtube_estado as E  # noqa: E402

OK = ("a" * 40, "chore(canal): estado del canal 2026-12-08", ["data/youtube/estado-canal.json", "data/youtube/historial/estado-2026-12-08.json"])


def main() -> None:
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
