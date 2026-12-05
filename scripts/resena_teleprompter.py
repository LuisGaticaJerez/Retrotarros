"""
resena_teleprompter.py - Retrotarros Studio Suite
Vista TELEPROMPTER de una reseña (prueba, Luis 2026-12-05).

Sale del mismo DATA que el deck (resena_deck.generar_resena la llama sola) y se
escribe en studio/resenas/teleprompter/<slug>-teleprompter.html. Solo se genera
cuando al menos un bloque de notas trae `guion`: las reseñas sin guion no cambian.

Estructura simple de las notas (cada bloque de data["notas"]):
  "guion":  [...]  lo que se LEE en camara, textual. Frases cortas, habladas.
                   Va grande en el teleprompter y arriba en el panel de notas.
  "lineas": [...]  los APUNTES de siempre: datos, cifras, anecdotas, ideas para
                   improvisar. En el teleprompter van en chico y se esconden con A.
  "cue":    "..."  indicacion de camara o de tono (opcional). Sale en amarillo.
Ademas data["por_confirmar"] sale arriba, como aviso, junto a los apuntes.

En el teleprompter cada slide parte con una marca "SLIDE NN · TITULO" (el momento
de pasar de slide en el deck) y debajo, en chico, lo que el publico ve en pantalla.

Controles: ESPACIO o toque = avanzar/pausar · flechas arriba/abajo = velocidad ·
flechas izq/der = slide anterior/siguiente · + / - = letra · A = apuntes ·
M = espejo (vidrio teleprompter) · F = pantalla completa · INICIO = volver al principio.
La velocidad, la letra, el espejo y los apuntes se recuerdan en el navegador.
"""
from __future__ import annotations
import json
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
OUT_DIR = REPO / "studio" / "resenas" / "teleprompter"


def _esc(s: str) -> str:
    return (str(s or "")).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def tiene_guion(data: dict) -> bool:
    return any((b or {}).get("guion") for b in (data.get("notas") or {}).values())


def secciones(data: dict) -> list[dict]:
    """Slides en el mismo orden y numeracion que resena_deck.generar_resena."""
    trama = data.get("trama")
    orden = []
    if data.get("pedido"):
        orden.append(("pedido", "EL PEDIDO", "Captura del comentario que pidio el juego"))
    orden += [
        ("portada", "PORTADA", f'RESENA RETROTARRISTICA · {data.get("juego", "")}'),
        ("ficha", "FICHA TECNICA",
         f'{data.get("consola", "")} · {data.get("anio", "")} · {data.get("developer", "")} · {data.get("genero", "")}'),
        ("contexto", "CONTEXTO DE EPOCA", data.get("contexto_texto", "")),
    ]
    if trama:
        orden.append(("trama", (trama.get("titulo") or "LA TRAMA"), trama.get("premisa", "")))
    orden += [
        ("comparativa", "COMPARATIVA", "Dos TarroVision con gameplay, sin texto"),
        ("jugabilidad", "JUGABILIDAD HOY", data.get("jugabilidad_dato", "")),
        ("audiovisual", "GRAFICOS Y SONIDO HOY", data.get("audiovisual_dato", "")),
        ("veredicto", "VEREDICTO", f'{data.get("veredicto_tag", "")} · {data.get("veredicto_resumen", "")}'),
        ("cierre", "CIERRE", "Suscribete y activa la campana"),
    ]
    notas = data.get("notas") or {}
    return [{"num": i, "clave": k, "titulo": t, "pantalla": p, "bloque": notas.get(k) or {}}
            for i, (k, t, p) in enumerate(orden, start=1)]


def _seccion_html(s: dict) -> str:
    b = s["bloque"]
    guion = "".join(f'<p class="g">{_esc(t)}</p>' for t in b.get("guion") or [])
    if not guion:
        guion = '<p class="sin">Sin guion: improvisar con los apuntes.</p>'
    cue = f'<p class="cue">[ {_esc(b["cue"])} ]</p>' if b.get("cue") else ""
    apuntes = "".join(f"<li>{_esc(t)}</li>" for t in b.get("lineas") or [])
    clase_ap = "apuntes" + ("" if b.get("guion") else " siempre")
    apuntes = f'<ul class="{clase_ap}">{apuntes}</ul>' if apuntes else ""
    return (
        f'<section class="sec" data-num="{s["num"]:02d}" data-titulo="{_esc(s["titulo"])}">'
        f'<div class="marca"><span>SLIDE {s["num"]:02d}</span>{_esc(s["titulo"])}</div>'
        f'<div class="pantalla">EN PANTALLA: {_esc(s["pantalla"])}</div>'
        f'{cue}{guion}{apuntes}</section>'
    )


def _minutos(data: dict) -> float:
    palabras = sum(len(t.split()) for s in secciones(data) for t in s["bloque"].get("guion") or [])
    return palabras / 150  # ritmo hablado tranquilo


def generar_teleprompter(data: dict, out_slug: str, out_dir: Path | None = None) -> Path | None:
    """Escribe <out_dir>/<out_slug>-teleprompter.html. Devuelve None (y no escribe nada)
    si ningun bloque de notas trae `guion`."""
    if not tiene_guion(data):
        return None
    secs = secciones(data)
    pc = data.get("por_confirmar") or []
    pc_html = ("<div class=\"pc apuntes\"><b>POR CONFIRMAR ANTES DE GRABAR</b><ul>"
               + "".join(f"<li>{_esc(t)}</li>" for t in pc) + "</ul></div>") if pc else ""
    cuerpo = "".join(_seccion_html(s) for s in secs)
    juego = _esc(data.get("juego", "")).upper()
    html = (
        '<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1.0">'
        f'<title>TELEPROMPTER · {juego}</title><style>{CSS}</style></head><body>'
        '<div class="guia"></div>'
        '<main id="texto">'
        f'<header class="top"><div class="logo">RETROTARROS · TELEPROMPTER</div>'
        f'<h1>{juego}</h1><div class="meta">{len(secs)} slides · guion de unos {max(1, round(_minutos(data)))} min'
        ' · ESPACIO para partir</div>'
        f'{pc_html}</header>'
        f'{cuerpo}'
        '<div class="fin">FIN · Buen corte</div></main>'
        '<div class="hud" id="hud"><span id="hEstado">PAUSA</span><span id="hSlide"></span>'
        '<span id="hVel"></span><span id="hLetra"></span><span id="hModo"></span></div>'
        '<div class="ayuda" id="ayuda">ESPACIO/toque partir-pausar · ↑↓ velocidad · ←→ slide · + − letra · '
        'A apuntes · M espejo · F pantalla completa · INICIO volver · H ocultar ayuda</div>'
        f'<script>const SLUG={json.dumps(out_slug)};{SCRIPT}</script></body></html>'
    )
    destino = Path(out_dir) if out_dir else OUT_DIR
    destino.mkdir(parents=True, exist_ok=True)
    out = destino / f"{out_slug}-teleprompter.html"
    out.write_text(html, encoding="utf-8")
    return out


CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@500;700&family=Press+Start+2P&family=Share+Tech+Mono&display=swap');
:root{--mg:#FF2E88;--cy:#00E5FF;--ye:#FFD23F;--bg:#06030f;--tx:#F5F0E8;--fs:64px;--guia:34vh}
*{margin:0;padding:0;box-sizing:border-box}
html,body{background:var(--bg);color:var(--tx)}
body{font-family:'Inter',sans-serif;overflow-x:hidden}
body.espejo main{transform:scaleX(-1)}
main{max-width:1500px;margin:0 auto;padding:var(--guia) 7vw 90vh}
.guia{position:fixed;left:0;right:0;top:calc(var(--guia) - .2em);height:calc(var(--fs) * 1.5);z-index:5;pointer-events:none;
  font-size:var(--fs);background:rgba(255,210,63,.07);border-top:2px solid rgba(255,210,63,.35);border-bottom:2px solid rgba(255,210,63,.35)}
.guia::before{content:"▶";position:absolute;left:1.5vw;top:50%;transform:translateY(-50%);font-size:.6em;color:var(--ye)}
.top{margin-bottom:1.2em}
.logo{font-family:'Press Start 2P';font-size:14px;letter-spacing:4px;color:var(--mg)}
h1{font-family:'Inter';font-weight:700;font-size:calc(var(--fs) * 1.1);margin:.3em 0 .2em}
.meta{font-family:'Share Tech Mono';font-size:22px;color:var(--cy)}
.sec{margin-top:1.4em}
.marca{display:flex;gap:.6em;align-items:center;font-family:'Press Start 2P';font-size:calc(var(--fs) * .36);color:#fff;
  background:linear-gradient(90deg,var(--mg),rgba(255,46,136,.15));padding:.6em .8em;border-radius:6px;letter-spacing:2px}
.marca span{color:var(--ye)}
.pantalla{font-family:'Share Tech Mono';font-size:calc(var(--fs) * .34);color:var(--cy);margin:.6em 0 .8em;opacity:.85}
.g{font-size:var(--fs);line-height:1.45;font-weight:500;margin-bottom:.55em}
.cue{font-family:'Share Tech Mono';font-size:calc(var(--fs) * .5);color:var(--ye);margin-bottom:.6em}
.sin{font-size:calc(var(--fs) * .5);color:rgba(245,240,232,.5);font-style:italic;margin-bottom:.5em}
.apuntes{display:none;font-family:'Share Tech Mono';font-size:calc(var(--fs) * .34);line-height:1.45;color:rgba(245,240,232,.62);
  border-left:3px solid var(--cy);padding:.4em 0 .4em 1em;margin:.4em 0 .6em;list-style:none}
.apuntes li{margin-bottom:.5em}
.apuntes.siempre,body.con-apuntes .apuntes{display:block}
.pc{border-left-color:var(--ye);color:var(--ye)}
.pc ul{list-style:none;margin-top:.4em;color:rgba(255,210,63,.85)}
.fin{margin-top:2em;font-family:'Press Start 2P';font-size:calc(var(--fs) * .4);color:var(--mg);text-align:center}
.hud{position:fixed;left:0;right:0;bottom:0;z-index:10;display:flex;gap:28px;justify-content:center;padding:10px;
  font-family:'Share Tech Mono';font-size:20px;color:var(--cy);background:rgba(6,3,15,.88);border-top:1px solid rgba(0,229,255,.3)}
#hEstado{color:var(--ye)}
.ayuda{position:fixed;left:0;right:0;bottom:46px;z-index:10;text-align:center;font-family:'Share Tech Mono';font-size:16px;
  color:rgba(245,240,232,.6);padding:6px;background:rgba(6,3,15,.88)}
body.sin-ayuda .ayuda{display:none}
body.corriendo .hud,body.corriendo .ayuda{opacity:.25}
"""

SCRIPT = """
const KEY='tp-'+SLUG,root=document.documentElement,body=document.body;
const cfg=Object.assign({vel:60,fs:64,espejo:false,apuntes:false,ayuda:true},JSON.parse(localStorage.getItem('tp-cfg')||'{}'));
const q=new URLSearchParams(location.search);
if(q.has('vel'))cfg.vel=+q.get('vel');if(q.has('espejo'))cfg.espejo=q.get('espejo')==='1';if(q.has('apuntes'))cfg.apuntes=q.get('apuntes')==='1';
let corriendo=false,acum=0,ultimo=null;const secs=[...document.querySelectorAll('.sec')];
function guardar(){localStorage.setItem('tp-cfg',JSON.stringify(cfg))}
function guiaY(){return window.innerHeight*0.34}
function aplicar(){root.style.setProperty('--fs',cfg.fs+'px');body.classList.toggle('espejo',cfg.espejo);
  body.classList.toggle('con-apuntes',cfg.apuntes);body.classList.toggle('sin-ayuda',!cfg.ayuda);body.classList.toggle('corriendo',corriendo);hud();guardar()}
function actual(){let a=-1;secs.forEach((s,i)=>{if(s.getBoundingClientRect().top<=guiaY()+4)a=i});return a}
function hud(){document.getElementById('hEstado').textContent=corriendo?'▶ CORRIENDO':'❚❚ PAUSA';
  const a=actual();document.getElementById('hSlide').textContent=a<0?'ANTES DE PARTIR':'SLIDE '+secs[a].dataset.num+' · '+secs[a].dataset.titulo;
  document.getElementById('hVel').textContent='VEL '+cfg.vel;document.getElementById('hLetra').textContent='LETRA '+cfg.fs;
  document.getElementById('hModo').textContent=(cfg.espejo?'ESPEJO':'NORMAL')+(cfg.apuntes?' · APUNTES':'')}
function paso(t){if(!corriendo){ultimo=null;return}if(ultimo!==null){acum+=cfg.vel*(t-ultimo)/1000;const n=Math.floor(acum);
  if(n>=1){window.scrollBy(0,n);acum-=n}}ultimo=t;
  if(window.innerHeight+window.scrollY>=document.body.scrollHeight-2){corriendo=false;aplicar()}requestAnimationFrame(paso)}
function alternar(){corriendo=!corriendo;ultimo=null;aplicar();if(corriendo)requestAnimationFrame(paso)}
function irA(i){i=Math.max(0,Math.min(secs.length-1,i));window.scrollTo({top:window.scrollY+secs[i].getBoundingClientRect().top-guiaY()});hud()}
document.addEventListener('keydown',e=>{const k=e.key;
  if(k===' '){e.preventDefault();alternar()}
  else if(k==='ArrowUp'){e.preventDefault();cfg.vel=Math.min(400,cfg.vel+10);aplicar()}
  else if(k==='ArrowDown'){e.preventDefault();cfg.vel=Math.max(10,cfg.vel-10);aplicar()}
  else if(k==='ArrowRight'||k==='PageDown'){e.preventDefault();irA(actual()+1)}
  else if(k==='ArrowLeft'||k==='PageUp'){e.preventDefault();const a=actual();
    if(a<0)return;irA(secs[a].getBoundingClientRect().top<guiaY()-40?a:a-1)}
  else if(k==='+'||k==='='){cfg.fs=Math.min(140,cfg.fs+4);aplicar()}
  else if(k==='-'||k==='_'){cfg.fs=Math.max(28,cfg.fs-4);aplicar()}
  else if(k==='a'||k==='A'){cfg.apuntes=!cfg.apuntes;aplicar()}
  else if(k==='m'||k==='M'){cfg.espejo=!cfg.espejo;aplicar()}
  else if(k==='h'||k==='H'){cfg.ayuda=!cfg.ayuda;aplicar()}
  else if(k==='f'||k==='F'){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()}
  else if(k==='Home'){e.preventDefault();corriendo=false;window.scrollTo({top:0});aplicar()}});
let toque=null;document.addEventListener('touchstart',e=>{toque={y:e.touches[0].clientY,t:Date.now()}},{passive:true});
document.addEventListener('touchend',e=>{if(!toque)return;const dy=Math.abs(e.changedTouches[0].clientY-toque.y);
  if(dy<10&&Date.now()-toque.t<300)alternar();toque=null},{passive:true});
document.addEventListener('scroll',hud,{passive:true});
aplicar();
"""
