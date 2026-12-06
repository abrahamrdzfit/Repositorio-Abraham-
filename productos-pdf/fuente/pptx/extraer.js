// Lee cada HTML de producto con Chromium y saca, por página, los rectángulos, imágenes y textos con su posición y estilo.
// Uso: NODE_PATH=$(npm root -g) node extraer.js salida.json archivo1.html archivo2.html ...
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');

function extraerPagina() {
  // Corre dentro del navegador. Devuelve una lista de páginas con items en orden del DOM.
  const INLINE = new Set(['inline', 'inline-block', 'contents']);
  const esBloque = el => !INLINE.has(getComputedStyle(el).display);
  const bloqueDe = n => { let e = n.parentElement; while (e && !esBloque(e)) e = e.parentElement; return e; };
  const color = c => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(',').map(s => parseFloat(s)); if (p.length > 3 && p[3] === 0) return null; return p.slice(0, 3).map(v => Math.round(v).toString(16).padStart(2, '0')).join(''); };
  const out = [];
  for (const pg of document.querySelectorAll('.page')) {
    const pr = pg.getBoundingClientRect();
    const rel = r => ({ x: r.left - pr.left, y: r.top - pr.top, w: r.width, h: r.height });
    const items = [];
    const ps = getComputedStyle(pg);
    const fondo = color(ps.backgroundColor) || 'fbfaf7';
    // Agrupar textos por su bloque contenedor.
    const grupos = new Map();
    const tw = document.createTreeWalker(pg, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT);
    const orden = [];
    while (tw.nextNode()) {
      const n = tw.currentNode;
      if (n.nodeType === 1) {
        if (n === pg) continue;
        if (n.tagName === 'BR') { const bb = bloqueDe(n); if (grupos.has(bb)) grupos.get(bb).nodos.push('BR'); continue; }
        const cs = getComputedStyle(n);
        if (cs.display === 'none' || cs.visibility === 'hidden') { continue; }
        const r = n.getBoundingClientRect();
        if (r.width === 0 || r.height === 0) continue;
        if (n.tagName === 'IMG') { items.push({ t: 'img', src: n.getAttribute('src'), ...rel(r) }); continue; }
        const bg = color(cs.backgroundColor);
        const bw = ['Top', 'Right', 'Bottom', 'Left'].map(s => (cs['border' + s + 'Style'] !== 'none' ? parseFloat(cs['border' + s + 'Width']) : 0));
        const bc = ['Top', 'Right', 'Bottom', 'Left'].map(s => color(cs['border' + s + 'Color']));
        const rad = parseFloat(cs.borderTopLeftRadius) || 0;
        if (bg || bw.some((w, i) => w > 0 && bc[i])) items.push({ t: 'box', ...rel(r), bg, bw, bc, rad });
        if (n.tagName === 'LI') { // viñeta
          if (!grupos.has(n)) { const g = { el: n, nodos: [], li: true }; grupos.set(n, g); items.push({ t: 'text', g }); }
        }
        continue;
      }
      if (!n.textContent.trim()) {
        const b = bloqueDe(n); if (grupos.has(b) && grupos.get(b).nodos.length) grupos.get(b).nodos.push(n);
        continue;
      }
      const b = bloqueDe(n);
      if (!grupos.has(b)) { const g = { el: b, nodos: [] }; grupos.set(b, g); items.push({ t: 'text', g }); }
      grupos.get(b).nodos.push(n);
    }
    // Convertir grupos de texto en cajas con párrafos y runs.
    const final = [];
    for (const it of items) {
      if (it.t !== 'text') { final.push(it); continue; }
      const g = it.g; const el = g.el; const cs = getComputedStyle(el);
      const textos = g.nodos.filter(n => n !== 'BR');
      if (!textos.length) continue;
      const rects = [], prects = [[]];
      for (const n of g.nodos) {
        if (n === 'BR') { prects.push([]); continue; }
        const rg = document.createRange(); rg.selectNodeContents(n);
        for (const r of rg.getClientRects()) if (r.width > 0) { rects.push(r); prects[prects.length - 1].push(r); }
      }
      if (!rects.length) continue;
      const paras = [[]];
      for (const n of g.nodos) {
        if (n === 'BR') { paras.push([]); continue; }
        const p = n.parentElement; const s = getComputedStyle(p);
        let tx = n.textContent.replace(/\s+/g, ' ');
        if (s.textTransform === 'uppercase') tx = tx.toUpperCase();
        paras[paras.length - 1].push({ tx, fs: parseFloat(s.fontSize), fw: parseInt(s.fontWeight), it: s.fontStyle === 'italic', c: color(s.color) || '1b2013', ls: parseFloat(s.letterSpacing) || 0 });
      }
      // recortar espacios al inicio y fin de cada párrafo
      for (const p of paras) {
        while (p.length && !p[0].tx.trim()) p.shift();
        while (p.length && !p[p.length - 1].tx.trim()) p.pop();
        if (p.length) { p[0].tx = p[0].tx.replace(/^ /, ''); p[p.length - 1].tx = p[p.length - 1].tx.replace(/ $/, ''); }
      }
      let marca = null;
      if (g.li) {
        const lt = getComputedStyle(el).listStyleType;
        if (lt === 'decimal') marca = (Array.from(el.parentElement.children).filter(c => c.tagName === 'LI').indexOf(el) + 1) + '. ';
        else if (lt !== 'none') marca = '•  ';
        if (marca && paras[0].length) paras[0].unshift({ ...paras[0][0], tx: marca });
      }
      // Títulos con <br>: un cuadro por línea, cada uno en su posición exacta.
      const pr2 = prects.filter(r => r.length);
      if (pr2.length > 1 && pr2.length === paras.filter(p => p.length).length && pr2.every(rs => rs.every(r => Math.abs(r.top - rs[0].top) < 3))) {
        const pp = paras.filter(p => p.length);
        pr2.forEach((rs, k) => {
          const l = Math.min(...rs.map(r => r.left)), rr = Math.max(...rs.map(r => r.right));
          final.push({ t: 'text', x: l - pr.left, y: rs[0].top - pr.top, w: rr - l, h: rs[0].height, una: true, lh: null, align: 'left', paras: [pp[k]] });
        });
        continue;
      }
      const tops = rects.map(r => r.top), bots = rects.map(r => r.bottom), lefts = rects.map(r => r.left), rights = rects.map(r => r.right);
      const minT = Math.min(...tops), maxB = Math.max(...bots);
      const una = rects.every(r => Math.abs(r.top - rects[0].top) < 3);
      const er = el.getBoundingClientRect();
      const pl = parseFloat(cs.paddingLeft) + parseFloat(cs.borderLeftWidth || 0), prr = parseFloat(cs.paddingRight) + parseFloat(cs.borderRightWidth || 0);
      const lh = cs.lineHeight === 'normal' ? null : parseFloat(cs.lineHeight);
      let x, w;
      if (una) { x = Math.min(...lefts) - pr.left; w = Math.max(...rights) - Math.min(...lefts); }
      else { x = er.left + pl - pr.left; w = er.width - pl - prr; }
      if (marca) { const d = marca === '•  ' ? 12 : 15; x -= d; w += d; }
      const fs0 = paras.flat()[0]?.fs || 10;
      const lhv = lh || fs0 * 1.22;
      const rh = rects[0].height;
      final.push({ t: 'text', x, y: una ? minT - pr.top : minT - pr.top - Math.max(0, (lhv - rh) / 2), w, h: maxB - minT, una, lh: una ? null : lh, align: una ? 'left' : cs.textAlign, paras: paras.filter(p => p.length) });
    }
    out.push({ fondo, items: final });
  }
  return out;
}

(async () => {
  const [salida, ...archivos] = process.argv.slice(2);
  const b = await chromium.launch(); const p = await b.newPage();
  const res = [];
  for (const f of archivos) {
    await p.goto('file://' + path.resolve(f)); await p.evaluate(() => document.fonts.ready);
    const pags = await p.evaluate(extraerPagina);
    res.push({ archivo: path.basename(f), paginas: pags });
    console.log(path.basename(f), pags.length, 'páginas');
  }
  // monograma SVG → PNG transparente
  await p.setViewportSize({ width: 600, height: 600 });
  await p.setContent(`<html><body style="margin:0;background:transparent"><img id="m" src="file://${path.resolve('ar-monograma-hueso.svg')}" style="height:420px"></body></html>`);
  await p.waitForTimeout(300);
  await (await p.$('#m')).screenshot({ path: path.join(path.dirname(salida), 'ar-monograma-hueso.png'), omitBackground: true });
  fs.writeFileSync(salida, JSON.stringify(res));
  await b.close();
})();
