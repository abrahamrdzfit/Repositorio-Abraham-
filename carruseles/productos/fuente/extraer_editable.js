// Saca de cada slide de los carruseles sus textos, formas e imágenes para armar el PPTX editable.
// Uso: cd carruseles/productos/fuente && [SET=valor] NODE_PATH=$(npm root -g) node extraer_editable.js <carpeta_temporal>
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const { chromium } = require('playwright');
const SET = process.env.SET || '';
const carruseles = require(SET ? `./contenido_${SET}` : './contenido');
const { slideHtml } = require('./render');
const { prepararPseudos, extraerPagina } = require('../../../productos-pdf/fuente/pptx/extraer');

(async () => {
  const tmp = path.resolve(process.argv[2]);
  fs.mkdirSync(tmp, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  const fondos = {}, imgs = {};
  const res = [];
  for (const c of carruseles) {
    const paginas = [];
    for (let i = 0; i < c.slides.length; i++) {
      await p.setContent(slideHtml(c.slides[i], i, c.slides.length, c.palabra), { waitUntil: 'load' });
      await p.evaluate(() => document.fonts.ready);
      await p.evaluate(prepararPseudos);
      const [pg] = await p.evaluate(extraerPagina, '.s');
      // Fondo con cuadrícula: imagen del slide sin su contenido.
      if (pg.fondoImg) {
        const cls = await p.evaluate(() => document.querySelector('.s').className);
        if (!fondos[cls]) {
          fondos[cls] = path.join(tmp, `fondo-${Object.keys(fondos).length}.png`);
          await p.addStyleTag({ content: '.s > *{visibility:hidden!important}' });
          await p.screenshot({ path: fondos[cls] });
        }
        pg.fondoPng = fondos[cls];
      }
      // Imágenes (logo SVG en data URL) → PNG transparente en alta resolución.
      for (const it of pg.items.filter(x => x.t === 'img')) {
        const k = crypto.createHash('md5').update(it.src).digest('hex').slice(0, 10);
        if (!imgs[k]) {
          imgs[k] = path.join(tmp, `img-${k}.png`);
          const q = await b.newPage({ viewport: { width: 800, height: 800 } });
          await q.setContent(`<html><body style="margin:0;background:transparent"><img id="m" src="${it.src}" style="height:${Math.round(it.h * 3)}px"></body></html>`);
          await q.waitForTimeout(200);
          await (await q.$('#m')).screenshot({ path: imgs[k], omitBackground: true });
          await q.close();
        }
        it.png = imgs[k]; delete it.src;
      }
      paginas.push(pg);
    }
    res.push({ archivo: c.id, paginas });
    console.log('ok', c.id, paginas.length);
  }
  fs.writeFileSync(path.join(tmp, 'datos.json'), JSON.stringify(res));
  await b.close();
})();
