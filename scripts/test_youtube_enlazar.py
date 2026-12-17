"""Pruebas de scripts/youtube_enlazar.py (bloque "Sigue con" en las descripciones de YouTube).

Sin pytest: se corre con `python scripts/test_youtube_enlazar.py`. Toda funcion
`test_*` se ejecuta; sale con codigo 1 si alguna falla.
"""
from __future__ import annotations
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import youtube_enlazar as E  # noqa: E402

LISTA = {"id": "PL1", "titulo": "Retroreseñas", "videos": ["a", "b", "c"]}
TITULOS = {"a": "Juego A", "b": "Juego B", "c": "Juego C"}
HASHTAGS = "#RetroReseñas #Retrotarros"


# ---------------------------------------------------------------- Task 1

def test_etiqueta_lista():
    assert E.etiqueta_lista("Retroreseñas") == "Todas las reseñas"
    assert E.etiqueta_lista("Rankings") == "Todos los rankings"
    assert E.etiqueta_lista("Colecciones RetroTarros") == "Todas las colecciones"
    assert E.etiqueta_lista("G- OLD") is None


def test_elegir_destinos_mejor_distinto_del_propio():
    d = E.elegir_destinos([LISTA], {"a": 10, "b": 50, "c": 30}, TITULOS)
    assert d["b"]["destino_id"] == "c"
    assert d["a"]["destino_id"] == "b" and d["c"]["destino_id"] == "b"
    assert d["a"] == {"destino_id": "b", "destino_titulo": "Juego B", "lista_id": "PL1", "lista_etiqueta": "Todas las reseñas"}


def test_elegir_destinos_lista_de_uno_se_omite():
    sagas = {"id": "PL2", "titulo": "Sagas de videojuegos", "videos": ["z"]}
    assert E.elegir_destinos([sagas], {"z": 99}, {"z": "Zelda"}) == {}


def test_elegir_destinos_lista_desconocida_se_omite():
    vieja = {"id": "PL3", "titulo": "G- OLD", "videos": ["a", "b"]}
    assert E.elegir_destinos([vieja], {"a": 1, "b": 2}, TITULOS) == {}


def test_elegir_destinos_video_sin_horas_cuenta_cero():
    d = E.elegir_destinos([LISTA], {"a": 5}, TITULOS)   # b y c no estan en minutos
    assert d["b"]["destino_id"] == "a" and d["c"]["destino_id"] == "a"
    assert d["a"]["destino_id"] == "b"   # empate en 0 entre b y c: gana el primero de la lista


def test_bloque_enlaces():
    d = {"destino_id": "b", "destino_titulo": "Juego B", "lista_id": "PL1", "lista_etiqueta": "Todas las reseñas"}
    assert E.bloque_enlaces(d) == ("Sigue con: Juego B https://youtu.be/b\n"
                                   "Todas las reseñas: https://www.youtube.com/playlist?list=PL1")


def test_bloque_enlaces_quita_el_sufijo_de_formato_del_titulo():
    base = {"destino_id": "b", "lista_id": "PL1", "lista_etiqueta": "Todas las reseñas"}
    for titulo in ("Juego B | Retroreseñas", "Juego B | RetroReseña", "Juego B | Retrotarros"):
        assert E.bloque_enlaces({**base, "destino_titulo": titulo}).startswith("Sigue con: Juego B https://youtu.be/b"), titulo
    # un titulo con barra que no es sufijo de formato se respeta
    assert E.bloque_enlaces({**base, "destino_titulo": "A | B"}).startswith("Sigue con: A | B https://")


BLOQUE = "Sigue con: Juego B https://youtu.be/b\nTodas las reseñas: https://www.youtube.com/playlist?list=PL1"


def test_insertar_bloque_antes_de_hashtags():
    desc = f"Texto de la descripcion.\n\n{HASHTAGS}"
    assert E.insertar_bloque(desc, BLOQUE) == f"Texto de la descripcion.\n\n{BLOQUE}\n\n{HASHTAGS}"


def test_insertar_bloque_idempotente():
    una = E.insertar_bloque(f"Texto.\n\n{HASHTAGS}", BLOQUE)
    assert E.insertar_bloque(una, BLOQUE) == una


def test_insertar_bloque_sin_hashtags():
    assert E.insertar_bloque("Solo texto.", BLOQUE) == f"Solo texto.\n\n{BLOQUE}"


def test_insertar_bloque_descripcion_vacia():
    assert E.insertar_bloque("", BLOQUE) == BLOQUE


# ---------------------------------------------------------------- Task 2

DESTINOS = {"a": {"destino_id": "b", "destino_titulo": "Juego B", "lista_id": "PL1", "lista_etiqueta": "Todas las reseñas"}}


def test_cargar_entradas_lee_los_tres_archivos():
    import json
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        carpeta = Path(tmp) / "data" / "youtube"
        carpeta.mkdir(parents=True)
        (carpeta / "listas-2026-10-30.json").write_text(json.dumps([LISTA]), encoding="utf-8")
        (carpeta / "organicas-y-subs-por-video-2026-10-30.json").write_text(   # minutos SIN anuncios: son las horas validas
            json.dumps({"a": {"vistas": 99, "organicas": 20, "min_org": 10, "subs": 1, "perdidos": 0}}), encoding="utf-8")
        (carpeta / "inventario-2026-10-29.json").write_text(
            json.dumps({"videos": [{"id": "a", "titulo": "Juego A"}]}), encoding="utf-8")
        listas, minutos, titulos = E.cargar_entradas(Path(tmp))
    assert listas == [LISTA] and minutos == {"a": 10} and titulos == {"a": "Juego A"}


def test_construir_propuesta_cambia_solo_la_descripcion():
    snips = {"a": {"description": f"Texto.\n\n{HASHTAGS}"}}
    prop = E.construir_propuesta(snips, DESTINOS)
    assert len(prop) == 1
    vid, antes, despues = prop[0]
    assert vid == "a" and antes == f"Texto.\n\n{HASHTAGS}"
    assert despues == f"Texto.\n\n{BLOQUE}\n\n{HASHTAGS}"


def test_construir_propuesta_omite_videos_que_ya_tienen_el_bloque():
    snips = {"a": {"description": f"Texto.\n\n{BLOQUE}\n\n{HASHTAGS}"}}
    assert E.construir_propuesta(snips, DESTINOS) == []


def test_construir_propuesta_omite_videos_sin_destino():
    assert E.construir_propuesta({"zzz": {"description": "Texto."}}, DESTINOS) == []


def test_cuerpo_actualizacion_conserva_tags_e_idioma():
    sn = {"title": "Titulo", "description": "vieja", "categoryId": "20", "tags": ["x", "y"],
          "defaultLanguage": "es", "defaultAudioLanguage": "es-419"}
    cuerpo = E.cuerpo_actualizacion("a", sn, "nueva")
    assert cuerpo == {"id": "a", "snippet": {"title": "Titulo", "description": "nueva", "categoryId": "20",
                                            "tags": ["x", "y"], "defaultLanguage": "es",
                                            "defaultAudioLanguage": "es-419"}}


def test_cuerpo_actualizacion_sin_tags_ni_idioma():
    cuerpo = E.cuerpo_actualizacion("a", {"title": "T", "categoryId": "20"}, "nueva")
    assert cuerpo == {"id": "a", "snippet": {"title": "T", "description": "nueva", "categoryId": "20"}}


def _correr_main(argv: list[str], respuesta: str = "NO") -> list[str]:
    """Corre E.main() con la API falsa en una carpeta temporal; devuelve los respaldos que dejo."""
    import builtins
    import tempfile
    snips = {"a": {"title": "T", "description": f"Texto.\n\n{HASHTAGS}", "categoryId": "20"}}
    original = (E.REPO, E.A.servicio, E.A.leer_snippets, E.cargar_entradas, sys.argv, builtins.input)
    with tempfile.TemporaryDirectory() as tmp:
        carpeta = Path(tmp) / "data" / "youtube"
        carpeta.mkdir(parents=True)
        E.REPO = Path(tmp)
        E.A.servicio = lambda: object()   # sin .videos: si main intentara escribir, fallaria
        E.A.leer_snippets = lambda yt, ids: snips
        E.cargar_entradas = lambda repo: ([LISTA], {"a": 1, "b": 9, "c": 2}, TITULOS)
        sys.argv = ["youtube_enlazar.py", *argv]
        builtins.input = lambda *_: respuesta
        try:
            try:
                E.main()
            except SystemExit:
                pass
            return sorted(p.name for p in carpeta.glob("respaldo-api-*.json"))
        finally:
            E.REPO, E.A.servicio, E.A.leer_snippets, E.cargar_entradas, sys.argv, builtins.input = original


def test_main_en_prueba_no_guarda_respaldo():
    assert _correr_main(["--solo", "a"]) == []


def test_main_con_aplicar_guarda_respaldo_antes_de_confirmar():
    assert len(_correr_main(["--solo", "a", "--aplicar"], respuesta="NO")) == 1


# ---------------------------------------------------------------- relacionados (2026-12-17)

REL = {"video": "a", "resena": {"id": "b", "texto": "Juego B, de la misma compania"},
       "ranking": {"id": "buscar:top snes", "texto": "los 10 mejores de SNES"}}
LISTA_L = "Todas las reseñas: https://www.youtube.com/playlist?list=PL1"


def test_lineas_relacion_omite_lo_no_resuelto():
    assert E.lineas_relacion(REL, {"b": "b"}) == ["Sigue con: Juego B, de la misma compania https://youtu.be/b"]
    assert E.lineas_relacion(REL, {"b": "b", "buscar:top snes": "x"})[1] == "Y el ranking: los 10 mejores de SNES https://youtu.be/x"


def test_poner_relacionados_reemplaza_el_sigue_con_viejo_en_su_lugar():
    desc = f"Texto.\n\nSigue con: Viejo https://youtu.be/v\n{LISTA_L}\n\n{HASHTAGS}"
    nuevas = ["Sigue con: Nuevo https://youtu.be/n", "Y el ranking: R https://youtu.be/r"]
    assert E.poner_relacionados(desc, nuevas) == f"Texto.\n\n{nuevas[0]}\n{nuevas[1]}\n{LISTA_L}\n\n{HASHTAGS}"


def test_poner_relacionados_reemplaza_redactar_y_es_idempotente():
    desc = f"Texto.\n\nSigue con: [REDACTAR: video sugerido al publicar]\n{LISTA_L}\n\n{HASHTAGS}"
    nuevas = ["Sigue con: Nuevo https://youtu.be/n", "Y el ranking: R https://youtu.be/r"]
    una = E.poner_relacionados(desc, nuevas)
    assert "REDACTAR" not in una and E.poner_relacionados(una, nuevas) == una


def test_poner_relacionados_sin_bloque_previo_agrega_lista_antes_de_hashtags():
    nuevas = ["Sigue con: Nuevo https://youtu.be/n"]
    assert E.poner_relacionados(f"Texto.\n\n{HASHTAGS}", nuevas, LISTA_L) == f"Texto.\n\n{nuevas[0]}\n{LISTA_L}\n\n{HASHTAGS}"


def test_poner_relacionados_con_lista_sin_sigue_con_va_antes_de_la_lista():
    nuevas = ["Sigue con: Nuevo https://youtu.be/n"]
    desc = f"Texto.\n\n{LISTA_L}\n\n{HASHTAGS}"
    assert E.poner_relacionados(desc, nuevas, LISTA_L) == f"Texto.\n\n{nuevas[0]}\n{LISTA_L}\n\n{HASHTAGS}"


def test_resolver_ids_solo_publicos_largos_y_busqueda_unica():
    videos = [{"id": "a", "titulo": "A", "privacidad": "public", "duracion": "PT20M"},
              {"id": "b", "titulo": "B", "privacidad": "private", "duracion": "PT20M"},
              {"id": "c", "titulo": "Captain Commando (1991) | RetroReseñas", "privacidad": "public", "duracion": "PT1H2M"},
              {"id": "s", "titulo": "Captain Commando short", "privacidad": "public", "duracion": "PT59S"}]
    rels = [{"video": "a", "resena": {"id": "b", "texto": ""}, "ranking": {"id": "buscar:captain commando", "texto": ""}}]
    assert E.resolver_ids(rels, videos) == {"a": "a", "buscar:captain commando": "c"}


def test_ids_fuera_de_subidas_solo_ids_directos_que_faltan():
    rels = [{"video": "a", "resena": {"id": "pk", "texto": "x"}, "ranking": {"id": "buscar:captain", "texto": "y"}},
            {"video": "pk", "resena": {"id": "a", "texto": "z"}}]
    videos = [{"id": "a", "titulo": "A", "privacidad": "public", "duracion": "PT10M"}]
    assert E.ids_fuera_de_subidas(rels, videos) == ["pk"]
    assert E.ids_fuera_de_subidas(rels, videos + [{"id": "pk"}]) == []


def test_relacionados_json_valido():
    datos = json.loads((Path(__file__).resolve().parent.parent / "data" / "youtube" / "relacionados.json").read_text(encoding="utf-8"))
    vistos = set()
    for r in datos["relaciones"]:
        assert r["video"] not in vistos, r["video"]
        vistos.add(r["video"])
        assert "resena" in r or "ranking" in r, r
        for c in ("resena", "ranking"):
            if c in r:
                assert r[c]["id"] != r["video"] and r[c]["texto"].strip(), r
        for malo in ("tenés", "querés", "sabés", "vos "):
            assert malo not in json.dumps(r, ensure_ascii=False), r


def main() -> int:
    pruebas = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f)]
    fallas = 0
    for nombre, fn in pruebas:
        try:
            fn()
        except Exception as exc:  # noqa: BLE001
            fallas += 1
            print(f"FALLA {nombre}: {type(exc).__name__}: {exc}")
    if fallas:
        print(f"{fallas} de {len(pruebas)} pruebas fallaron")
        return 1
    print(f"OK {len(pruebas)} pruebas")
    return 0


if __name__ == "__main__":
    sys.exit(main())
