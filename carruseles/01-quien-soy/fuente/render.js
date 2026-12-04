// node render.js  → exporta cada slide a ../slide-0N.png (1080×1350)
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(__dirname, 'carrusel.html')); await p.evaluate(() => document.fonts.ready);
  for (let i = 1; i <= 6; i++) await (await p.$('#s' + i)).screenshot({ path: path.join(__dirname, '..', `slide-0${i}.png`) });
  await b.close();
})();
