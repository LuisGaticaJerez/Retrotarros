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
  "minutos": N     meta de tiempo de esa slide (opcional; si falta se usa MINUTOS).
Dentro del guion, una linea entre corchetes ("[Mostrar la represa]") sale como
indicacion en amarillo, y si parte con "[PAUSA" el texto se detiene solo al llegar
ahi (para improvisar con los apuntes o dejar correr el gameplay); ESPACIO sigue.
Ademas data["por_confirmar"] sale arriba, como aviso, junto a los apuntes.

En el teleprompter cada slide parte con una marca "SLIDE NN · TITULO" (el momento
de pasar de slide en el deck) con su miniatura, la meta de minutos y, debajo, lo
que el publico ve en pantalla. A la derecha queda fija la guia visual: la slide
de AHORA y la que SIGUE, con las capturas de capture-slides.py (sin capturas sale
una placa con el titulo), y el tiempo en la slide contra su meta.

Controles: ESPACIO o toque = avanzar/pausar · flechas arriba/abajo = velocidad ·
flechas izq/der = slide anterior/siguiente · + / - = letra · A = apuntes ·
M = espejo (vidrio teleprompter) · F = pantalla completa · INICIO = volver al principio ·
T = reiniciar el cronometro. El cronometro parte con el primer ESPACIO.
La velocidad, la letra, el espejo y los apuntes se recuerdan en el navegador.
"""
from __future__ import annotations
import json
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
OUT_DIR = REPO / "studio" / "resenas" / "teleprompter"


def _esc(s: str) -> str:
    return (str(s or "")).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# Meta de minutos por slide para una reseña de 20 a 30 minutos (Luis 2026-12-05: la trama
# toma 3 minutos o mas; jugabilidad y graficos y sonido suman unos 10).
MINUTOS = {"pedido": 1, "portada": 1, "ficha": 2, "contexto": 3, "trama": 3.5, "comparativa": 2.5,
           "jugabilidad": 5.5, "trucos": 2.5, "audiovisual": 4.5, "expansion": 3, "veredicto": 2, "cierre": 1}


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
    ]
    if data.get("trucos"):
        orden.append(("trucos", "TRUCOS Y TECNICAS",
                      " · ".join(t[0] for t in data["trucos"] if isinstance(t, (list, tuple)) and t)))
    orden.append(("audiovisual", "GRAFICOS Y SONIDO HOY", data.get("audiovisual_dato", "")))
    exp = data.get("expansion")
    if isinstance(exp, dict) and exp.get("nombre") and exp.get("vinetas"):
        orden.append(("expansion", str(exp.get("titulo") or "LA EXPANSION").upper(),
                      f'{exp["nombre"]} · ' + " · ".join(t[0] for t in exp["vinetas"] if isinstance(t, (list, tuple)) and t)))
    orden += [
        ("veredicto", "VEREDICTO", f'{data.get("veredicto_tag", "")} · {data.get("veredicto_resumen", "")}'),
        ("cierre", "CIERRE", "Suscribete y activa la campana"),
    ]
    notas = data.get("notas") or {}
    salida = []
    for i, (k, t, p) in enumerate(orden, start=1):
        bloque = notas.get(k) or {}
        salida.append({"num": i, "clave": k, "titulo": t, "pantalla": p, "bloque": bloque,
                       "min": float(bloque.get("minutos") or MINUTOS.get(k, 1))})
    return salida


def _fmt_min(m: float) -> str:
    return f"{int(m)}:{int(round((m - int(m)) * 60)):02d}"


def _linea_guion(t: str) -> str:
    t = str(t).strip()
    if t.startswith("[") and t.endswith("]"):
        clase = "cue pausa" if t[1:].lstrip().upper().startswith("PAUSA") else "cue"
        return f'<p class="{clase}">{_esc(t)}</p>'
    return f'<p class="g">{_esc(t)}</p>'


def _seccion_html(s: dict) -> str:
    b = s["bloque"]
    guion = "".join(_linea_guion(t) for t in b.get("guion") or [])
    if not guion:
        guion = '<p class="sin">Sin guion: improvisar con los apuntes.</p>'
    cue = f'<p class="cue">[ {_esc(b["cue"])} ]</p>' if b.get("cue") else ""
    apuntes = "".join(f"<li>{_esc(t)}</li>" for t in b.get("lineas") or [])
    clase_ap = "apuntes" + ("" if b.get("guion") else " siempre")
    apuntes = f'<ul class="{clase_ap}">{apuntes}</ul>' if apuntes else ""
    return (
        f'<section class="sec" data-num="{s["num"]:02d}" data-titulo="{_esc(s["titulo"])}" data-min="{s["min"]}">'
        f'<div class="marca"><img class="mini" data-n="{s["num"]:02d}" alt="">'
        f'<div><div class="m-t"><span>SLIDE {s["num"]:02d}</span>{_esc(s["titulo"])}</div>'
        f'<div class="m-min">META {_fmt_min(s["min"])} MIN</div></div></div>'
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
    destino = Path(out_dir) if out_dir else OUT_DIR
    return renderizar(secciones(data), data.get("juego", ""), out_slug,
                      data.get("por_confirmar") or [], destino / f"{out_slug}-teleprompter.html")


def renderizar(secs: list[dict], titulo: str, slug: str, por_confirmar: list[str], out: Path) -> Path:
    """Arma el HTML del teleprompter. Cada seccion: num, titulo, pantalla, min y bloque
    ({guion, lineas, cue}). Lo usan las reseñas (desde el DATA) y teleprompter.py (desde
    el HTML de cualquier deck)."""
    pc = por_confirmar or []
    pc_html = ("<div class=\"pc apuntes\"><b>POR CONFIRMAR ANTES DE GRABAR</b><ul>"
               + "".join(f"<li>{_esc(t)}</li>" for t in pc) + "</ul></div>") if pc else ""
    cuerpo = "".join(_seccion_html(s) for s in secs)
    juego = _esc(titulo).upper()
    palabras = sum(len(t.split()) for s in secs for t in s["bloque"].get("guion") or [] if not str(t).startswith("["))
    html = (
        '<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1.0">'
        f'<title>TELEPROMPTER · {juego}</title><style>{CSS}</style></head><body>'
        '<div class="guia"></div>'
        '<main id="texto">'
        f'<header class="top"><div class="logo">RETROTARROS · TELEPROMPTER</div>'
        f'<h1>{juego}</h1><div class="meta">{len(secs)} slides · meta total {round(sum(x["min"] for x in secs))} min'
        f' · guion leido unos {max(1, round(palabras / 150))} min, el resto se improvisa · ESPACIO para partir</div>'
        f'{pc_html}</header>'
        f'{cuerpo}'
        '<div class="fin">FIN · Buen corte</div></main>'
        '<aside class="panel" id="panel">'
        '<div class="p-lbl">AHORA</div><div class="p-cuadro"><img id="pAhora" alt=""><div class="p-placa" id="pAhoraPlaca"></div></div>'
        '<div class="p-tit" id="pAhoraTit"></div><div class="p-reloj" id="pReloj"></div>'
        '<div class="p-barra"><div id="pBarra"></div></div>'
        '<div class="p-lbl sigue">SIGUE</div><div class="p-cuadro chico"><img id="pSigue" alt=""><div class="p-placa" id="pSiguePlaca"></div></div>'
        '<div class="p-tit chico" id="pSigueTit"></div></aside>'
        '<div class="hud" id="hud"><span id="hEstado">PAUSA</span><span id="hSlide"></span>'
        '<span id="hTiempo"></span><span id="hVel"></span><span id="hLetra"></span><span id="hModo"></span></div>'
        '<div class="ayuda" id="ayuda">ESPACIO/toque partir-pausar · ↑↓ velocidad · ←→ slide · + − letra · '
        'A apuntes · M espejo · F pantalla completa · INICIO volver · T reiniciar reloj · H ocultar ayuda</div>'
        f'<script>const SLUG={json.dumps(slug)};{SCRIPT}</script></body></html>'
    )
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return out


CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@500;700&family=Press+Start+2P&family=Share+Tech+Mono&display=swap');
:root{--mg:#FF2E88;--cy:#00E5FF;--ye:#FFD23F;--bg:#06030f;--tx:#F5F0E8;--fs:60px;--guia:34vh;--panel:30vw}
*{margin:0;padding:0;box-sizing:border-box}
html,body{background:var(--bg);color:var(--tx)}
body{font-family:'Inter',sans-serif;overflow-x:hidden}
main{width:calc(100vw - var(--panel));padding:var(--guia) 4vw 90vh 6vw}
body.espejo main{transform:scaleX(-1);margin-left:var(--panel)}
.guia{position:fixed;left:0;width:calc(100vw - var(--panel));top:calc(var(--guia) - .2em);height:calc(var(--fs) * 1.5);z-index:5;pointer-events:none;
  font-size:var(--fs);background:rgba(255,210,63,.07);border-top:2px solid rgba(255,210,63,.35);border-bottom:2px solid rgba(255,210,63,.35)}
body.espejo .guia{left:var(--panel)}
.guia::before{content:"▶";position:absolute;left:1.2vw;top:50%;transform:translateY(-50%);font-size:.6em;color:var(--ye)}
.top{margin-bottom:1.2em}
.logo{font-family:'Press Start 2P';font-size:14px;letter-spacing:4px;color:var(--mg)}
h1{font-family:'Inter';font-weight:700;font-size:calc(var(--fs) * 1.1);margin:.3em 0 .2em}
.meta{font-family:'Share Tech Mono';font-size:22px;color:var(--cy)}
.sec{margin-top:1.6em}
.marca{display:flex;gap:.6em;align-items:center;background:linear-gradient(90deg,var(--mg),rgba(255,46,136,.12));padding:.35em .5em;border-radius:8px}
.mini{width:calc(var(--fs) * 3.2);aspect-ratio:16/9;object-fit:cover;border-radius:4px;border:2px solid rgba(255,255,255,.7);background:#140a2a;flex:none}
.mini.sin-img{display:none}
.m-t{font-family:'Press Start 2P';font-size:calc(var(--fs) * .34);color:#fff;letter-spacing:2px;line-height:1.5}
.m-t span{color:var(--ye);margin-right:.6em}
.m-min{font-family:'Share Tech Mono';font-size:calc(var(--fs) * .34);color:var(--ye);margin-top:.25em}
.pantalla{font-family:'Share Tech Mono';font-size:calc(var(--fs) * .34);color:var(--cy);margin:.6em 0 .8em;opacity:.85}
.g{font-size:var(--fs);line-height:1.45;font-weight:500;margin-bottom:.55em}
.cue{font-family:'Share Tech Mono';font-size:calc(var(--fs) * .5);color:var(--ye);margin-bottom:.6em}
.cue.pausa{border:2px dashed var(--ye);border-radius:6px;padding:.3em .5em}
.cue.pausa::before{content:"❚❚ ";}
.sin{font-size:calc(var(--fs) * .5);color:rgba(245,240,232,.5);font-style:italic;margin-bottom:.5em}
.apuntes{display:none;font-family:'Share Tech Mono';font-size:calc(var(--fs) * .34);line-height:1.45;color:rgba(245,240,232,.62);
  border-left:3px solid var(--cy);padding:.4em 0 .4em 1em;margin:.4em 0 .6em;list-style:none}
.apuntes li{margin-bottom:.5em}
.apuntes.siempre,body.con-apuntes .apuntes{display:block}
.pc{border-left-color:var(--ye);color:var(--ye)}
.pc ul{list-style:none;margin-top:.4em;color:rgba(255,210,63,.85)}
.fin{margin-top:2em;font-family:'Press Start 2P';font-size:calc(var(--fs) * .4);color:var(--mg);text-align:center}
.panel{position:fixed;top:0;right:0;width:var(--panel);height:100vh;z-index:8;padding:22px 22px 110px;display:flex;flex-direction:column;gap:10px;
  background:#0b0620;border-left:2px solid rgba(0,229,255,.35)}
body.espejo .panel{right:auto;left:0;transform:scaleX(-1);border-left:none;border-right:2px solid rgba(0,229,255,.35)}
.p-lbl{font-family:'Press Start 2P';font-size:13px;letter-spacing:4px;color:var(--mg)}
.p-lbl.sigue{color:var(--cy);margin-top:14px}
.p-cuadro{position:relative;width:100%;aspect-ratio:16/9;border-radius:6px;overflow:hidden;border:3px solid var(--mg);background:#140a2a;box-shadow:0 0 22px rgba(255,46,136,.35)}
.p-cuadro.chico{width:72%;border-color:var(--cy);box-shadow:none;opacity:.85}
.p-cuadro img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.p-placa{position:absolute;inset:0;display:none;align-items:center;justify-content:center;text-align:center;padding:12px;
  font-family:'Press Start 2P';font-size:16px;line-height:1.6;color:#fff;background:linear-gradient(135deg,#2D1B69,#140a2a)}
.p-cuadro.sin-img .p-placa{display:flex}
.p-cuadro.sin-img img{display:none}
.p-tit{font-family:'Press Start 2P';font-size:15px;line-height:1.6;color:#fff}
.p-tit.chico{font-size:12px;color:rgba(245,240,232,.75)}
.p-reloj{font-family:'Share Tech Mono';font-size:30px;color:var(--ye)}
.p-reloj.pasado{color:var(--mg)}
.p-barra{height:8px;background:rgba(255,255,255,.12);border-radius:4px;overflow:hidden}
.p-barra div{height:100%;width:0;background:linear-gradient(90deg,var(--cy),var(--ye))}
.p-barra.pasado div{background:var(--mg)}
.hud{position:fixed;left:0;right:0;bottom:0;z-index:10;display:flex;gap:26px;justify-content:center;padding:10px;
  font-family:'Share Tech Mono';font-size:20px;color:var(--cy);background:rgba(6,3,15,.92);border-top:1px solid rgba(0,229,255,.3)}
#hEstado{color:var(--ye)}
.ayuda{position:fixed;left:0;right:0;bottom:46px;z-index:40;text-align:center;font-family:'Share Tech Mono';font-size:16px;
  color:rgba(245,240,232,.6);padding:6px;background:#06030f}
body.sin-ayuda .ayuda{display:none}
body.corriendo .hud{opacity:.3}
body.corriendo .ayuda{display:none}
@media (max-width:900px){:root{--panel:0px}.panel{display:none}main{width:100vw}.guia{width:100vw}}
"""

SCRIPT = """
const root=document.documentElement,body=document.body;
const cfg=Object.assign({vel:60,fs:60,espejo:false,apuntes:false,ayuda:true},JSON.parse(localStorage.getItem('tp-cfg')||'{}'));
const q=new URLSearchParams(location.search);
if(q.has('vel'))cfg.vel=+q.get('vel');if(q.has('espejo'))cfg.espejo=q.get('espejo')==='1';if(q.has('apuntes'))cfg.apuntes=q.get('apuntes')==='1';
let corriendo=false,acum=0,ultimo=null,t0=null,secAct=-2,secT0=null;
const secs=[...document.querySelectorAll('.sec')],pausas=[...document.querySelectorAll('.cue.pausa')];const hechas=new Set();
// Miniaturas: capturas de capture-slides.py. En Drive quedan en captures/ junto al HTML;
// en el repo, en ../captures/<slug>/. Si no hay ninguna, sale la placa con el titulo.
function rutas(n){const f=SLUG+'-slide-'+n+'.png';return['captures/'+f,'../captures/'+SLUG+'/'+f]}
function miniatura(img,n,caja){const r=rutas(n);let i=0;if(caja)caja.classList.remove('sin-img');img.classList.remove('sin-img');
  img.onerror=()=>{i++;if(i<r.length)img.src=r[i];else{img.classList.add('sin-img');if(caja)caja.classList.add('sin-img')}};img.src=r[0]}
document.querySelectorAll('.mini').forEach(im=>miniatura(im,im.dataset.n));
function guardar(){localStorage.setItem('tp-cfg',JSON.stringify(cfg))}
function guiaY(){return window.innerHeight*0.34}
function aplicar(){root.style.setProperty('--fs',cfg.fs+'px');body.classList.toggle('espejo',cfg.espejo);
  body.classList.toggle('con-apuntes',cfg.apuntes);body.classList.toggle('sin-ayuda',!cfg.ayuda);body.classList.toggle('corriendo',corriendo);hud();guardar()}
function actual(){let a=-1;secs.forEach((s,i)=>{if(s.getBoundingClientRect().top<=guiaY()+4)a=i});return a}
function mmss(ms){const t=Math.max(0,Math.floor(ms/1000));return Math.floor(t/60)+':'+String(t%60).padStart(2,'0')}
function panel(a){const i=Math.max(a,0),s=secs[i],n=secs[i+1];
  miniatura(document.getElementById('pAhora'),s.dataset.num,document.getElementById('pAhora').parentNode);
  document.getElementById('pAhoraPlaca').textContent='SLIDE '+s.dataset.num+' · '+s.dataset.titulo;
  document.getElementById('pAhoraTit').textContent=(a<0?'PARTE CON ':'')+'SLIDE '+s.dataset.num+' · '+s.dataset.titulo;
  const sg=document.getElementById('pSigue');
  if(n){miniatura(sg,n.dataset.num,sg.parentNode);sg.parentNode.style.visibility='visible';
    document.getElementById('pSiguePlaca').textContent='SLIDE '+n.dataset.num+' · '+n.dataset.titulo;
    document.getElementById('pSigueTit').textContent='SLIDE '+n.dataset.num+' · '+n.dataset.titulo}
  else{sg.parentNode.style.visibility='hidden';document.getElementById('pSigueTit').textContent='FIN DE LA RESENA'}}
function hud(){const a=actual();if(a!==secAct){secAct=a;secT0=t0===null?null:Date.now();panel(a)}
  document.getElementById('hEstado').textContent=corriendo?'▶ CORRIENDO':'❚❚ PAUSA';
  document.getElementById('hSlide').textContent=a<0?'ANTES DE PARTIR':'SLIDE '+secs[a].dataset.num+' · '+secs[a].dataset.titulo;
  document.getElementById('hTiempo').textContent='RELOJ '+(t0===null?'0:00':mmss(Date.now()-t0));
  document.getElementById('hVel').textContent='VEL '+cfg.vel;document.getElementById('hLetra').textContent='LETRA '+cfg.fs;
  document.getElementById('hModo').textContent=(cfg.espejo?'ESPEJO':'NORMAL')+(cfg.apuntes?' · APUNTES':'');
  const meta=+secs[Math.max(a,0)].dataset.min*60000,usado=(secT0===null||a<0)?0:Date.now()-secT0,pasado=usado>meta;
  const rl=document.getElementById('pReloj');rl.textContent=mmss(usado)+' / '+mmss(meta)+' en esta slide';rl.classList.toggle('pasado',pasado);
  const br=document.getElementById('pBarra');br.style.width=Math.min(100,usado/meta*100)+'%';br.parentNode.classList.toggle('pasado',pasado)}
setInterval(hud,500);
function paso(t){if(!corriendo){ultimo=null;return}if(ultimo!==null){acum+=cfg.vel*(t-ultimo)/1000;const n=Math.floor(acum);
  if(n>=1){window.scrollBy(0,n);acum-=n}}ultimo=t;
  for(const p of pausas){if(!hechas.has(p)&&p.getBoundingClientRect().top<=guiaY()){hechas.add(p);corriendo=false;aplicar();return}}
  if(window.innerHeight+window.scrollY>=document.body.scrollHeight-2){corriendo=false;aplicar()}requestAnimationFrame(paso)}
function alternar(){if(t0===null){t0=Date.now();secT0=Date.now()}corriendo=!corriendo;ultimo=null;
  if(corriendo)pausas.forEach(p=>{if(p.getBoundingClientRect().top<=guiaY()+2)hechas.add(p)});aplicar();if(corriendo)requestAnimationFrame(paso)}
function irA(i){i=Math.max(0,Math.min(secs.length-1,i));window.scrollTo({top:window.scrollY+secs[i].getBoundingClientRect().top-guiaY()});
  pausas.forEach(p=>{if(p.getBoundingClientRect().top>guiaY()+2)hechas.delete(p)});hud()}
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
  else if(k==='t'||k==='T'){t0=null;secT0=null;aplicar()}
  else if(k==='f'||k==='F'){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()}
  else if(k==='Home'){e.preventDefault();corriendo=false;hechas.clear();window.scrollTo({top:0});aplicar()}});
let toque=null;document.addEventListener('touchstart',e=>{toque={y:e.touches[0].clientY,t:Date.now()}},{passive:true});
document.addEventListener('touchend',e=>{if(!toque)return;const dy=Math.abs(e.changedTouches[0].clientY-toque.y);
  if(dy<10&&Date.now()-toque.t<300)alternar();toque=null},{passive:true});
document.addEventListener('scroll',hud,{passive:true});
aplicar();
"""
