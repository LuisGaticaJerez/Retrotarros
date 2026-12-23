// Fija en YouTube los comentarios que publico youtube_comentarios.py (la API no permite fijar).
// Se pega en la consola, o con la extension de Chrome, en una pestaña abierta en un youtube.com/watch con la cuenta Retrotarros.
// Uso: __run({"<id del video>": "<primeras 40 letras del comentario>"}); el avance queda en __log. La pestaña tiene que quedar visible.
// Solo hace clic en el comentario del canal (handle exacto, no uno parecido) que calza con el texto; si ya hay otro comentario fijado, no lo toca y lo avisa.
window.__w = ms => new Promise(r => setTimeout(r, ms));
window.__q = (s, r = document) => [...r.querySelectorAll(s)];
window.__until = async (f, n = 30) => { for (let i = 0; i < n; i++) { const x = f(); if (x) return x; await __w(400); } };
window.__log = [];
window.__n = s => s.replace(/\s+/g, ' ').trim();
window.__pin1 = async (id, txt) => {
  const T = 'ytd-watch-flexy ytd-comment-thread-renderer', q = __q, w = __w, until = __until;
  const pin = t => t.querySelector('#pinned-comment-badge')?.innerText?.trim();
  if (!location.search.includes(id)) {
    document.querySelector('ytd-app').fire('yt-navigate', { endpoint: { commandMetadata: { webCommandMetadata: { url: '/watch?v=' + id, webPageType: 'WEB_PAGE_TYPE_WATCH', rootVe: 3832 } }, watchEndpoint: { videoId: id } } });
    if (!await until(() => location.search.includes(id) && document.querySelector('ytd-watch-flexy')?.getAttribute('video-id') === id)) return 'X NO NAVEGO';
    await w(3500);
  }
  document.querySelector('video')?.pause();
  document.querySelector('ytd-comments')?.scrollIntoView();
  const mio = t => /(^|\s)@Retrotarros(\s|$)/.test(t.querySelector('#header-author')?.innerText || '') && __n(t.querySelector('#content-text')?.innerText || '').startsWith(__n(txt).slice(0, 40));
  let t;
  for (let i = 0; i < 20 && !(t = q(T).find(mio)); i++) { if (i > 8) window.scrollBy(0, 2500); await w(1200); }
  if (!location.search.includes(id)) return 'X CAMBIO DE VIDEO';
  if (!t) return 'X NO ENCONTRE, hilos ' + q(T).length;
  await w(1000);
  const ya = q(T).find(pin);
  if (ya) return ya === t ? 'FIJADO (ya)' : 'X HAY OTRO: ' + __n(ya.innerText).slice(0, 150);
  t.scrollIntoView({ block: 'center' });
  await w(500);
  t.querySelector('#action-menu button').click();
  const it = await until(() => q('ytd-menu-popup-renderer tp-yt-paper-item, ytd-menu-popup-renderer yt-list-item-view-model').find(x => x.innerText.trim() === 'Fijar' && x.getBoundingClientRect().width));
  if (!it) return 'X SIN MENU';
  it.click();
  const ok = await until(() => q('yt-confirm-dialog-renderer').filter(d => d.innerText.includes('¿Quieres fijar este comentario?') && d.getBoundingClientRect().width).flatMap(d => q('button', d)).find(b => b.innerText.trim() === 'Fijar'));
  if (!ok) return 'X SIN DIALOGO';
  ok.click();
  const p = await until(() => q(T).find(pin));
  await w(1000);
  return p && mio(p) ? 'FIJADO' : 'X SIN CONFIRMAR';
};
window.__run = async m => {
  let mal = 0;
  for (const [id, t] of Object.entries(m)) {
    let r;
    try { r = await __pin1(id, t); if (r.startsWith('X NO')) r = await __pin1(id, t); } catch (e) { r = 'X ERROR ' + e.message; }
    __log.push(id + ' ' + r);
    if (r[0] === 'X' && ++mal > 3) break;
    await __w(3000);
  }
  __log.push('FIN');
};
