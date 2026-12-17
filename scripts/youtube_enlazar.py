"""Agrega a la descripcion de cada video largo un bloque "Sigue con" para encadenar la biblioteca del canal.

El bloque son dos lineas antes de los hashtags: el video recomendado (el de mas horas de su misma lista) y el enlace a la lista.
Seguro por defecto: sin --aplicar solo muestra el antes y el despues. Antes de escribir guarda un respaldo con la metadata real.
Diseno: docs/superpowers/specs/2026-10-30-encadenar-biblioteca-design.md

Modo --relacionados (Luis, 2026-12-17): en vez del video con mas horas, cada video recomienda lo que esta en
data/youtube/relacionados.json: una resena relacionada (misma compania, saga o genero) en la linea "Sigue con:" y un
ranking de la misma consola en la linea "Y el ranking:". Reemplaza el "Sigue con" que ya tenga la descripcion (tambien
los [REDACTAR ...] que quedaron sin completar) y deja la linea de la lista. Solo enlaza a videos publicos.
"""
from __future__ import annotations
import argparse
import json
import re
import sys
import time
import unicodedata
from pathlib import Path

import youtube_aplicar as A
from youtube_aplicar import RESTO_RE

REPO = Path(__file__).resolve().parent.parent

MARCA = "Sigue con:"
# palabra clave del titulo de la lista (sin tildes, en minuscula) -> texto de la linea de la lista
ETIQUETAS = (
    ("rese", "Todas las reseñas"),
    ("ranking", "Todos los rankings"),
    ("coleccion", "Todas las colecciones"),
    ("abriendo", "Todos los Abriendo el tarro"),
    ("special", "Todos los specials"),
    ("saga", "Todas las sagas"),
)


def _plano(texto: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", texto.lower()) if unicodedata.category(c) != "Mn")


def etiqueta_lista(titulo_lista: str) -> str | None:
    t = _plano(titulo_lista)
    for clave, texto in ETIQUETAS:
        if clave in t:
            return texto
    return None


def elegir_destinos(listas: list[dict], minutos: dict[str, int], titulos: dict[str, str]) -> dict[str, dict]:
    """Para cada video de una lista conocida con 2 o mas videos: el video de la misma lista con mas minutos que no sea el propio."""
    out: dict[str, dict] = {}
    for lista in listas:
        etiqueta = etiqueta_lista(lista["titulo"])
        videos = lista["videos"]
        if etiqueta is None or len(videos) < 2:
            continue
        for v in videos:
            mejor = max((x for x in videos if x != v), key=lambda x: minutos.get(x, 0))
            out[v] = {"destino_id": mejor, "destino_titulo": titulos.get(mejor, mejor),
                      "lista_id": lista["id"], "lista_etiqueta": etiqueta}
    return out


def bloque_enlaces(d: dict) -> str:
    titulo = re.sub(r"\s*\|\s*retro[^|]*$", "", d["destino_titulo"], flags=re.I)   # quita el sufijo de formato ("| Retroreseñas")
    return (f"{MARCA} {titulo} https://youtu.be/{d['destino_id']}\n"
            f"{d['lista_etiqueta']}: https://www.youtube.com/playlist?list={d['lista_id']}")


def insertar_bloque(desc: str, bloque: str) -> str:
    """Pone el bloque antes de la linea final de hashtags; si ya tiene "Sigue con:" no cambia nada."""
    if MARCA in desc:
        return desc
    lineas = desc.rstrip().split("\n")
    ultima = lineas[-1].strip()
    if "#" in ultima and not RESTO_RE.sub("", ultima):
        cuerpo = "\n".join(l.rstrip() for l in lineas[:-1]).rstrip()
        return (cuerpo + "\n\n" if cuerpo else "") + bloque + "\n\n" + ultima
    cuerpo = desc.rstrip()
    return (cuerpo + "\n\n" if cuerpo else "") + bloque


LINEA_REL = re.compile(r"^\s*(Sigue con\b|Y el ranking:)", re.I)
LINEA_LISTA = re.compile(r"^\s*(Todas las|Todos los) [^:]*:\s*https://www\.youtube\.com/playlist\?list=")


def lineas_relacion(rel: dict, ids: dict[str, str]) -> list[str]:
    """Las lineas "Sigue con" y "Y el ranking" de una relacion; ids traduce cada referencia a un id publico (o falta)."""
    out = []
    for campo, marca in (("resena", MARCA), ("ranking", "Y el ranking:")):
        d = rel.get(campo)
        if d and ids.get(d["id"]):
            out.append(f"{marca} {d['texto']} https://youtu.be/{ids[d['id']]}")
    return out


def poner_relacionados(desc: str, nuevas: list[str], linea_lista: str | None = None) -> str:
    """Reemplaza las lineas "Sigue con"/"Y el ranking" por las nuevas en el mismo lugar; si no habia, las pone antes de la
    linea de la lista o, sin lista, antes de los hashtags. Agrega la linea de la lista solo si falta."""
    if not nuevas:
        return desc
    lineas = desc.rstrip().split("\n")
    tiene_lista = any(LINEA_LISTA.match(l) for l in lineas)
    extra = [linea_lista] if linea_lista and not tiene_lista else []
    pos = next((i for i, l in enumerate(lineas) if LINEA_REL.match(l)), None)
    if pos is None:
        pos = next((i for i, l in enumerate(lineas) if LINEA_LISTA.match(l)), None)
        if pos is None:
            return insertar_bloque(desc, "\n".join(nuevas + extra))
    sin = [l for l in lineas if not LINEA_REL.match(l)]
    sin[pos:pos] = nuevas + extra
    return "\n".join(sin)


def minutos_iso(dur: str) -> int:
    m = re.fullmatch(r"P(?:\d+D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?", dur or "")
    return (int(m.group(1) or 0) * 60 + int(m.group(2) or 0)) if m else 0


def resolver_ids(relaciones: list[dict], videos: list[dict]) -> dict[str, str]:
    """Referencia -> id publico y largo (3 min o mas). "buscar:<texto>" busca el texto en el titulo; si hay 0 o 2+ resultados
    queda sin resolver (no se adivina)."""
    largos = [v for v in videos if v.get("privacidad") == "public" and minutos_iso(v.get("duracion", "")) >= 3]
    publicos = {v["id"] for v in largos}
    refs = set()
    for r in relaciones:
        refs.add(r["video"])
        refs.update(r[c]["id"] for c in ("resena", "ranking") if c in r)
    out = {}
    for ref in refs:
        if ref.startswith("buscar:"):
            q = _plano(ref[len("buscar:"):])
            hits = {v["id"] for v in largos if q in _plano(v["titulo"])}
            if len(hits) == 1:
                out[ref] = hits.pop()
        elif ref in publicos:
            out[ref] = ref
    return out


def ids_fuera_de_subidas(relaciones: list[dict], videos: list[dict]) -> list[str]:
    """Ids directos (no "buscar:") que las relaciones nombran y que no vienen en la lista de subidas del canal.
    La lista de subidas de YouTube a veces omite un video publico (paso con Pokemon Rojo/Azul): esos se piden aparte."""
    vistos = {v["id"] for v in videos}
    refs = set()
    for r in relaciones:
        refs.add(r["video"])
        refs.update(r[c]["id"] for c in ("resena", "ranking") if c in r)
    return sorted(x for x in refs if not x.startswith("buscar:") and x not in vistos)


def leer_videos(yt, ids: list[str]) -> list[dict]:
    """Mismo formato que youtube_estado.leer_todo, para ids sueltos."""
    out = []
    for i in range(0, len(ids), 50):
        r = yt.videos().list(part="snippet,status,contentDetails", id=",".join(ids[i:i + 50])).execute()
        for it in r.get("items", []):
            out.append({"id": it["id"], "titulo": it["snippet"]["title"], "privacidad": it["status"]["privacyStatus"],
                        "duracion": it["contentDetails"]["duration"]})
    return out


def lista_por_titulo(titulo: str, listas: list[dict]) -> str | None:
    """Linea de la lista para un video que todavia no tiene la suya, por el formato que dice su titulo."""
    t = _plano(titulo)
    clave = ("rese" if "rese" in t else "ranking" if re.search(r"top|ranking|mejores|peores|caros|precios|joyas", t)
             else "coleccion" if "coleccion" in t else "abriendo" if "abriendo" in t else None)
    for lista in listas:
        et = etiqueta_lista(lista["titulo"])
        if clave and clave in _plano(lista["titulo"]) and et:
            return f"{et}: https://www.youtube.com/playlist?list={lista['id']}"
    return None


def cargar_entradas(repo: Path) -> tuple[list[dict], dict[str, int], dict[str, str]]:
    """Listas, minutos vistos por video y titulos, desde los archivos mas recientes de data/youtube."""
    datos = repo / "data" / "youtube"
    ultimo = lambda patron: json.loads(sorted(datos.glob(patron))[-1].read_text(encoding="utf-8"))
    listas = ultimo("listas-*.json")
    minutos = {vid: x["min_org"] for vid, x in ultimo("organicas-y-subs-por-video-*.json").items()}   # sin anuncios: horas validas
    titulos = {v["id"]: v["titulo"] for v in ultimo("inventario-*.json")["videos"]}
    return listas, minutos, titulos


def construir_propuesta(snips: dict[str, dict], destinos: dict[str, dict]) -> list[tuple[str, str, str]]:
    """(video, descripcion actual, descripcion nueva) solo para los videos con destino y con cambio."""
    out = []
    for vid, sn in snips.items():
        if vid not in destinos:
            continue
        antes = sn.get("description", "")
        despues = insertar_bloque(antes, bloque_enlaces(destinos[vid]))
        if despues != antes:
            out.append((vid, antes, despues))
    return out


def cuerpo_actualizacion(video_id: str, sn: dict, descripcion: str) -> dict:
    """videos().update reemplaza el snippet completo: se reenvian titulo, categoria, etiquetas e idioma tal como vienen."""
    return A.cuerpo_snippet(video_id, sn, description=descripcion)


def _usar_credencial_del_repo_principal() -> None:
    """En un worktree la credencial vive en el .cache del repo principal (fuera de git)."""
    import subprocess
    bases = [REPO, *REPO.parents]
    try:   # un worktree fuera de la carpeta del repo: el repo principal es el padre de su .git comun
        comun = subprocess.run(["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=REPO,
                               capture_output=True, text=True, check=True).stdout.strip()
        bases.insert(1, Path(comun).parent)
    except (OSError, subprocess.CalledProcessError):
        pass
    for base in bases:
        if (base / ".cache" / "youtube" / "client_secret.json").exists():
            A.CACHE = base / ".cache" / "youtube"
            return


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--solo", default="", help="ids separados por coma; sin esto, todos los videos con destino")
    ap.add_argument("--aplicar", action="store_true")
    ap.add_argument("--relacionados", action="store_true", help="usa data/youtube/relacionados.json (resena + ranking)")
    a = ap.parse_args()
    if a.relacionados:
        return main_relacionados(a)
    listas, minutos, titulos = cargar_entradas(REPO)
    destinos = elegir_destinos(listas, minutos, titulos)
    pedidos = [x for x in a.solo.split(",") if x] or list(destinos)
    ids = [i for i in pedidos if i in destinos]
    if len(ids) != len(pedidos):
        print("AVISO: sin destino (no estan en una lista conocida):", [i for i in pedidos if i not in destinos])
    _usar_credencial_del_repo_principal()
    yt = A.servicio()
    snips = A.leer_snippets(yt, ids)
    prop = construir_propuesta(snips, destinos)
    for vid, _antes, despues in prop:
        d = destinos[vid]
        print(f"\n== {vid} | {snips[vid]['title'][:60]}")
        print(f"   SUGIERE: {d['destino_titulo'][:60]} ({d['destino_id']})")
        print("   DESCRIPCION NUEVA:\n" + "\n".join("     " + l for l in despues.split("\n")))
    print(f"\n{len(prop)} videos cambiarian de {len(snips)}.")
    if not a.aplicar:
        print("Modo prueba: no se escribio nada. Usa --aplicar para escribir.")
        return
    resp = REPO / "data" / "youtube" / f"respaldo-api-{time.strftime('%Y-%m-%d-%H%M%S')}.json"   # solo al aplicar; nunca pisa un respaldo anterior
    resp.write_text(json.dumps(snips, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Respaldo con la metadata real de {len(snips)} videos -> {resp}")
    if input(f"Escribir {len(prop)} cambios en YouTube (cuesta {50 * len(prop)} de 10000 unidades de cuota)? escribe SI: ").strip() != "SI":
        sys.exit("Cancelado.")
    ok = 0
    for vid, _antes, despues in prop:
        try:
            yt.videos().update(part="snippet", body=cuerpo_actualizacion(vid, snips[vid], despues)).execute()
            ok += 1
            print(f"OK {vid}")
        except Exception as e:  # noqa: BLE001
            print(f"ERROR {vid}: {e}")
            if "quota" in str(e).lower():
                break
        time.sleep(0.5)
    print(f"Listo: {ok} de {len(prop)} aplicados.")


def escribir(yt, prop: list[tuple[str, str, str]], snips: dict[str, dict], aplicar: bool) -> None:
    print(f"\n{len(prop)} videos cambiarian de {len(snips)}.")
    if not aplicar:
        print("Modo prueba: no se escribio nada. Usa --aplicar para escribir.")
        return
    resp = REPO / "data" / "youtube" / f"respaldo-api-{time.strftime('%Y-%m-%d-%H%M%S')}.json"
    resp.write_text(json.dumps(snips, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Respaldo con la metadata real de {len(snips)} videos -> {resp}")
    if input(f"Escribir {len(prop)} cambios en YouTube (cuesta {50 * len(prop)} de 10000 unidades de cuota)? escribe SI: ").strip() != "SI":
        sys.exit("Cancelado.")
    ok = 0
    for vid, _antes, despues in prop:
        try:
            yt.videos().update(part="snippet", body=cuerpo_actualizacion(vid, snips[vid], despues)).execute()
            ok += 1
            print(f"OK {vid}")
        except Exception as e:  # noqa: BLE001
            print(f"ERROR {vid}: {e}")
            if "quota" in str(e).lower():
                break
        time.sleep(0.5)
    print(f"Listo: {ok} de {len(prop)} aplicados.")


def main_relacionados(a) -> None:
    import youtube_estado
    relaciones = json.loads((REPO / "data" / "youtube" / "relacionados.json").read_text(encoding="utf-8"))["relaciones"]
    listas = json.loads(sorted((REPO / "data" / "youtube").glob("listas-*.json"))[-1].read_text(encoding="utf-8"))
    _usar_credencial_del_repo_principal()
    yt = A.servicio()
    videos = youtube_estado.leer_todo(yt)
    sueltos = ids_fuera_de_subidas(relaciones, videos)
    if sueltos:
        videos += leer_videos(yt, sueltos)
    titulos = {v["id"]: v["titulo"] for v in videos}
    ids = resolver_ids(relaciones, videos)
    solo = {x for x in a.solo.split(",") if x}
    faltan = sorted({r["video"] for r in relaciones if r["video"] not in ids}
                    | {r[c]["id"] for r in relaciones for c in ("resena", "ranking") if c in r and r[c]["id"] not in ids})
    if faltan:
        print("AVISO: sin resolver o no publicos (se omiten esas lineas):", faltan)
    plan = {}
    for r in relaciones:
        vid = ids.get(r["video"])
        if vid and (not solo or vid in solo):
            plan[vid] = lineas_relacion(r, ids)
    snips = A.leer_snippets(yt, list(plan))
    prop = []
    for vid, nuevas in plan.items():
        if vid not in snips:
            continue
        antes = snips[vid].get("description", "")
        despues = poner_relacionados(antes, nuevas, lista_por_titulo(titulos.get(vid, ""), listas))
        if despues != antes:
            prop.append((vid, antes, despues))
            print(f"\n== {vid} | {snips[vid]['title'][:70]}")
            for l in nuevas:
                print("   " + l)
    escribir(yt, prop, snips, a.aplicar)


if __name__ == "__main__":
    main()
