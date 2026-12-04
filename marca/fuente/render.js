// Genera el PDF del manual y las firmas en PNG.  Uso: node render.js
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const dir = __dirname, out = path.join(dir, '..');
const firma = (logo, c1, c2, c3, vertical) => `<!doctype html><html><head><style>
@font-face{font-family:'Montserrat';src:url(montserrat-latin.woff2) format('woff2');font-weight:100 900}
html,body{margin:0;background:transparent;font-family:Montserrat}
#f{display:inline-flex;white-space:nowrap;${vertical ? 'flex-direction:column;align-items:center;gap:28px' : 'align-items:center;gap:56px'};padding:60px}
</style></head><body><div id="f"><img src="../logo/ar-monograma-${logo}.svg" style="height:${vertical ? 300 : 230}px">
${vertical ? `<div style="font-weight:800;font-size:84px;color:${c2}">@abrahamrdz.fit</div><div style="font-weight:600;font-size:44px;color:${c3}">Con cabeza, con gusto.</div>`
 : `<div><div style="font-size:40px;color:${c3};font-weight:600;letter-spacing:8px">COACH</div><div style="font-weight:800;font-size:78px;letter-spacing:2px;line-height:1.15;color:${c1}">ABRAHAM RODRÍGUEZ</div><div style="font-weight:700;font-size:54px;color:${c2}">@abrahamrdz.fit</div></div>`}
</div></body></html>`;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.join(dir, 'manual.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: path.join(out, 'manual-marca-AR.pdf'), width: '11in', height: '8.5in', printBackground: true });
  const q = await b.newPage({ deviceScaleFactor: 1 });
  const vers = [
    ['firma-horizontal-color', 'olivo', '#1B2013', '#384210', '#A39C87', false],
    ['firma-horizontal-negativo', 'hueso', '#FBFAF7', '#E2BC72', '#A39C87', false],
    ['firma-vertical-color', 'olivo', '', '#1B2013', '#6D6857', true],
    ['firma-vertical-negativo', 'hueso', '', '#FBFAF7', '#A39C87', true],
  ];
  for (const [n, logo, c1, c2, c3, v] of vers) {
    const tmp = path.join(dir, '_firma.html');
    fs.writeFileSync(tmp, firma(logo, c1, c2, c3, v));
    await q.goto('file://' + tmp);
    await q.evaluate(() => document.fonts.ready);
    await q.waitForTimeout(150);
    await (await q.$('#f')).screenshot({ path: path.join(out, 'logo', n + '.png'), omitBackground: true });
  }
  fs.unlinkSync(path.join(dir, '_firma.html'));
  await b.close();
  console.log('listo');
})();
