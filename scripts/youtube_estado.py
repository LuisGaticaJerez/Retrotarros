"""Estado actual del canal con la API (SOLO LECTURA): publicados, programados con su fecha, no listados y privados.

Guarda data/youtube/estado-canal.json (el ultimo) y una copia por dia en data/youtube/historial/estado-AAAA-MM-DD.json, y muestra los
cambios contra la corrida anterior (videos nuevos publicados, nuevos programados, fechas que cambiaron).
Al final muestra a que videos publicados les falta su comentario fijado (youtube_comentarios.py --revisar).
Usa el token de .cache/youtube/token.json (el de youtube_aplicar.py). Si caduco, vuelve a abrir el navegador para autorizar.
Al terminar hace un commit local solo del estado y su historial, para que no quede huerfano. --no-commit lo omite.
Con --push ademas lo sube a origin/master, pero solo si es seguro: la rama es master, el unico commit local sin subir es el
del estado y trae solo sus archivos. Si master esta atrasado, primero rebasa ese commit sobre origin/master (solo con el arbol
limpio y sin conflictos). Si algo no cuadra, no sube nada y lo dice con la razon. Nunca fuerza.
Uso: python scripts/youtube_estado.py [--no-commit] [--push]
"""
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import youtube_aplicar as A  # noqa: E402
import youtube_comentarios  # noqa: E402

REPO = A.REPO
DEST = REPO / "data" / "youtube"
CANAL_UPLOADS = "UUMTWPCGLwJV1L262vCdCz9g"   # playlist de subidas del canal Retrotarros (UC... -> UU...)


def leer_todo(yt, conocidos: dict[str, str] | None = None) -> list[dict]:
    """Todos los videos del canal, una vez cada uno.

    La lista de subidas de YouTube a veces repite videos entre paginas y deja otros afuera (visto desde el 2026-12-11: cada
    repetido tapaba a uno que faltaba). Por eso se sacan los repetidos y los videos ya conocidos que la lista no trajo se
    piden por id: si siguen en el canal se agregan, y si YouTube no los devuelve es que se borraron.
    conocidos = {id: titulo}; por defecto, los de estado-canal.json y su historial."""
    if conocidos is None:
        conocidos = videos_conocidos()
    crudos, tok = [], None
    while True:
        r = yt.playlistItems().list(part="contentDetails", playlistId=CANAL_UPLOADS, maxResults=50, pageToken=tok).execute()
        crudos += [i["contentDetails"]["videoId"] for i in r["items"]]
        tok = r.get("nextPageToken")
        if not tok:
            break
    ids = list(dict.fromkeys(crudos))
    faltan = [i for i in conocidos if i not in set(ids)]
    out = _detalle(yt, ids + faltan)
    vivos = {v["id"] for v in out}
    recuperados = [i for i in faltan if i in vivos]
    repetidos = len(crudos) - len(ids)
    if recuperados:
        print("AVISO: la lista de YouTube no traia estos videos y se pidieron por id:", [conocidos[i][:45] for i in recuperados])
    if repetidos > len(recuperados):
        print(f"AVISO: la lista trajo {repetidos} repetidos y solo se recuperaron {len(recuperados)}: puede faltar un video que nunca se habia visto.")
    out.sort(key=lambda v: (v["publicacion_programada"] or v["subido"]), reverse=True)
    return out


def videos_conocidos() -> dict[str, str]:
    """{id: titulo} de todos los videos vistos en corridas anteriores (historial y ultimo estado)."""
    conocidos = {}
    for p in [*sorted((DEST / "historial").glob("estado-*.json")), DEST / "estado-canal.json"]:
        if p.exists():
            conocidos.update({v["id"]: v["titulo"] for v in json.loads(p.read_text(encoding="utf-8"))["videos"]})
    return conocidos


def _detalle(yt, ids: list[str]) -> list[dict]:
    out = []
    for i in range(0, len(ids), 50):
        r = yt.videos().list(part="snippet,status,statistics,contentDetails", id=",".join(ids[i:i + 50])).execute()
        for it in r["items"]:
            sn, st, ss = it["snippet"], it["status"], it.get("statistics", {})
            pub_at = st.get("publishAt")
            estado = "publicado" if st["privacyStatus"] == "public" else ("programado" if pub_at else st["privacyStatus"])
            out.append({"id": it["id"], "titulo": sn["title"], "estado": estado, "privacidad": st["privacyStatus"], "publicacion_programada": pub_at,
                        "subido": sn["publishedAt"], "vistas": int(ss.get("viewCount", 0)), "duracion": it["contentDetails"]["duration"]})
    return out


def main() -> None:
    yt = A.servicio()
    videos = leer_todo(yt)
    previo_p = DEST / "estado-canal.json"
    previo = {v["id"]: v for v in json.loads(previo_p.read_text(encoding="utf-8"))["videos"]} if previo_p.exists() else {}
    hoy = date.today().isoformat()
    datos = {"fecha": hoy, "generado": datetime.now(timezone.utc).isoformat(timespec="seconds"), "videos": videos}
    previo_p.write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
    (DEST / "historial").mkdir(exist_ok=True)
    (DEST / "historial" / f"estado-{hoy}.json").write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
    por = {}
    for v in videos:
        por.setdefault(v["estado"], []).append(v)
    print("RESUMEN:", {k: len(x) for k, x in por.items()}, "| total", len(videos))
    print("\nPROGRAMADOS (fecha de publicacion):")
    for v in sorted(por.get("programado", []), key=lambda v: v["publicacion_programada"]):
        print("  ", v["publicacion_programada"][:16].replace("T", " "), "UTC |", v["titulo"][:70])
    if previo:
        nuevos = [v for v in videos if v["id"] not in previo]
        publicados = [v for v in videos if v["estado"] == "publicado" and v["id"] in previo and previo[v["id"]]["estado"] != "publicado"]
        cambios = [v for v in videos if v["id"] in previo and v["estado"] == "programado" and previo[v["id"]]["publicacion_programada"] != v["publicacion_programada"]]
        print("\nCAMBIOS desde", json.loads(previo_p.read_text(encoding='utf-8'))["fecha"] if False else "la corrida anterior:")
        print("  videos nuevos:", [v["titulo"][:45] for v in nuevos])
        print("  pasaron a publicado:", [v["titulo"][:45] for v in publicados])
        print("  fecha programada cambio:", [v["titulo"][:45] for v in cambios])
    else:
        print("\n(primera corrida: sin base para comparar)")
    youtube_comentarios.mostrar_revision()
    if "--no-commit" not in sys.argv:
        commitear(hoy)
        if "--push" in sys.argv:
            subir(hoy)


def commitear(hoy: str) -> None:
    """Commit local (sin push) SOLO de data/youtube/estado-canal.json y su historial, para que el estado no quede huerfano
    y las otras sesiones lo vean. No toca nada mas del arbol de trabajo ni de otros archivos en staging."""
    import subprocess
    rutas = ["data/youtube/estado-canal.json", "data/youtube/historial"]
    def git(*a):
        return subprocess.run(["git", *a], cwd=REPO, capture_output=True, text=True, encoding="utf-8")
    if not git("status", "--porcelain", "--", *rutas).stdout.strip():
        print("\nCommit: sin cambios en el estado, nada que commitear.")
        return
    a = git("add", "--", *rutas)
    c = git("commit", "-m", f"chore(canal): estado del canal {hoy}", "--", *rutas) if a.returncode == 0 else a
    if c.returncode == 0:
        print("\nCommit local hecho:", git("log", "-1", "--format=%h %s").stdout.strip(), "(sin push)")
    else:
        print("\nNo pude commitear el estado:", (c.stderr or c.stdout).strip())


RUTAS_ESTADO = ("data/youtube/estado-canal.json", "data/youtube/historial/")


def _git(*a):
    import subprocess
    return subprocess.run(["git", *a], cwd=REPO, capture_output=True, text=True, encoding="utf-8")


def motivo_para_no_subir(rama: str, locales: list[tuple[str, str, list[str]]], arbol_sucio: bool, atrasado: int) -> str | None:
    """Devuelve la razon para NO subir, o None si es seguro. locales = [(sha, asunto, archivos)] de origin/master..HEAD."""
    if rama != "master":
        return f"la rama actual es {rama!r}, no master"
    if not locales:
        return "no hay commit local que subir"
    if len(locales) > 1:
        return "hay otros commits locales sin subir: " + "; ".join(f"{h[:7]} {a}" for h, a, _ in locales)
    _, asunto, archivos = locales[0]
    if not asunto.startswith("chore(canal): estado del canal"):
        return f"el commit local no es el del estado: {asunto!r}"
    ajenos = [f for f in archivos if not f.startswith(RUTAS_ESTADO)]
    if ajenos:
        return "el commit trae archivos que no son del estado: " + ", ".join(ajenos)
    if atrasado and arbol_sucio:
        return "master esta atrasado y hay cambios sin commitear: no rebaso con el arbol sucio"
    return None


def subir(hoy: str) -> None:
    """Sube el commit del estado a origin/master solo si es seguro (ver motivo_para_no_subir)."""
    f = _git("fetch", "origin", "master")
    if f.returncode != 0:
        print("\nPush: no pude hacer fetch, no subo:", f.stderr.strip())
        return
    rama = _git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    locales = []
    for linea in _git("log", "--format=%H%x09%s", "origin/master..HEAD").stdout.splitlines():
        h, a = linea.split("\t", 1)
        archivos = _git("show", "--name-only", "--format=", h).stdout.split()
        locales.append((h, a, archivos))
    sucio = bool(_git("status", "--porcelain", "--untracked-files=no").stdout.strip())
    atrasado = int(_git("rev-list", "--count", "HEAD..origin/master").stdout.strip() or 0)
    motivo = motivo_para_no_subir(rama, locales, sucio, atrasado)
    if motivo:
        print("\nPush: NO subo,", motivo + ". Queda el commit local para revisarlo.")
        return
    if atrasado:
        r = _git("rebase", "origin/master")
        if r.returncode != 0:
            _git("rebase", "--abort")
            print("\nPush: NO subo, el rebase sobre origin/master tuvo conflicto (lo deshice):", (r.stderr or r.stdout).strip())
            return
    p = _git("push", "origin", "HEAD:master")
    if p.returncode == 0:
        print("\nPush hecho:", _git("log", "-1", "--format=%h %s").stdout.strip(), "-> origin/master")
    else:
        print("\nPush: fallo, el commit queda local:", (p.stderr or p.stdout).strip())


if __name__ == "__main__":
    main()
