// node render.js → ../slide-0N.png a 2160×2700 (doble resolución) + layout.json para el PPTX
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'carrusel.html')); await p.evaluate(() => document.fonts.ready);
  const n = await p.$$eval('section.s', s => s.length); for (let i = 1; i <= n; i++) await (await p.$('#s' + i)).screenshot({ path: path.join(__dirname, '..', `slide-0${i}.png`) });
  const layout = await p.evaluate(() => [...document.querySelectorAll('section.s')].map(sec => {
    const o = sec.getBoundingClientRect(); const R = r => ({ x: r.left - o.left, y: r.top - o.top, w: r.width, h: r.height });
    const css = el => { const c = getComputedStyle(el); return { color: c.color, size: parseFloat(c.fontSize), weight: +c.fontWeight,
      spacing: parseFloat(c.letterSpacing) || 0, upper: c.textTransform === 'uppercase', lh: parseFloat(c.lineHeight) || parseFloat(c.fontSize) * 1.2, align: c.textAlign }; };
    const out = { bg: getComputedStyle(sec).backgroundColor, items: [] };
    sec.querySelectorAll('img').forEach(im => out.items.push({ t: 'img', src: im.getAttribute('src'), ...R(im.getBoundingClientRect()) }));
    sec.querySelectorAll('.linea,.ficha,.etiqueta').forEach(el => out.items.push({ t: 'rect', color: getComputedStyle(el).backgroundColor, ...R(el.getBoundingClientRect()) }));
    sec.querySelectorAll('.lista li').forEach((li, k, all) => { const r = R(li.getBoundingClientRect());
      out.items.push({ t: 'rect', color: getComputedStyle(li).borderTopColor, x: r.x, y: r.y, w: r.w, h: 3 });
      if (k === all.length - 1) out.items.push({ t: 'rect', color: getComputedStyle(li).borderTopColor, x: r.x, y: r.y + r.h - 3, w: r.w, h: 3 }); });
    // bloques de texto: elementos hoja de texto
    sec.querySelectorAll('.kicker,h1,p.cuerpo,.cita,.heroe,.ficha span,.etiqueta span,.modo b,.modo span,.num,.pie span,.lista .n,.lista .t').forEach(el => {
      const lines = [[]]; const base = css(el);
      const walk = (node, st) => node.childNodes.forEach(n => {
        if (n.nodeType === 3) { const t = n.textContent.replace(/\s+/g, ' '); if (t.trim() || t === ' ') lines[lines.length - 1].push({ text: t, ...st }); }
        else if (n.nodeName === 'BR') lines.push([]);
        else if (n.nodeName === 'SMALL') { lines.push([]); walk(n, css(n)); }
        else walk(n, css(n));
      });
      walk(el, base);
      out.items.push({ t: 'text', ...R(el.getBoundingClientRect()), base, lines });
    });
    sec.querySelectorAll('.tach').forEach(el => [...el.getClientRects()].forEach(r => {
      out.items.push({ t: 'rect', top: true, color: 'rgb(168, 72, 44)', x: r.left - o.left - 6, y: r.top - o.top + r.height / 2 - 6, w: r.width + 12, h: 12 }); }));
    return out;
  }));
  fs.writeFileSync(path.join(__dirname, 'layout.json'), JSON.stringify(layout, null, 1));
  await b.close();
})();
