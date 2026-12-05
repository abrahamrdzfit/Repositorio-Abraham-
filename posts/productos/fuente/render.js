// Genera los posts de productos (1080 × 1350) con el sistema de marca AR.
// Uso: cd posts/productos/fuente && node render.js
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
const productos = require('./productos');

const OUT = path.resolve(__dirname, '..');
const font = fs.readFileSync(path.join(__dirname, 'montserrat-latin.woff2')).toString('base64');
const logoOlivo = fs.readFileSync(path.join(__dirname, 'ar-monograma-olivo.svg'), 'utf8');
const logoHueso = fs.readFileSync(path.join(__dirname, 'ar-monograma-hueso.svg'), 'utf8');
const svgData = s => 'data:image/svg+xml;base64,' + Buffer.from(s).toString('base64');

const money = n => '$' + n.toLocaleString('en-US');

const css = `
@font-face{font-family:'Montserrat';src:url(data:font/woff2;base64,${font}) format('woff2');font-weight:100 900}
:root{--carbon:#1B2013;--olivo:#384210;--piedra:#A39C87;--ocre:#C4882F;--arena:#EDE8DE;--hueso:#FBFAF7;
--olivoClaro:#9AA65A;--ocreClaro:#E2BC72;--sombra:#3A4230;--gris:#5E5B4E;--linea:#DDD6C6}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px}
body{font-family:'Montserrat',Arial,sans-serif;color:var(--carbon);background:var(--arena);overflow:hidden}
.lienzo{position:relative;width:1080px;height:1350px;padding:84px 90px 76px;display:flex;flex-direction:column;
  background-color:var(--arena);
  background-image:linear-gradient(rgba(27,32,19,.05) 2px,transparent 2px),linear-gradient(90deg,rgba(27,32,19,.05) 2px,transparent 2px);
  background-size:40px 40px;background-position:-1px -1px}
.top{display:flex;justify-content:space-between;align-items:center}
.kicker{font-weight:700;font-size:28px;letter-spacing:.2em;color:var(--ocre)}
.chip{background:var(--olivo);color:var(--hueso);font-weight:800;font-size:24px;letter-spacing:.16em;padding:12px 20px 11px 22px}
.titulo{margin-top:46px;font-weight:900;color:var(--olivo);letter-spacing:-.02em;line-height:.98;text-transform:uppercase}
.sub{margin-top:18px;font-weight:800;font-size:44px;letter-spacing:.12em;color:var(--ocre)}
.gancho{margin-top:34px;font-weight:500;font-size:38px;line-height:1.28;max-width:880px}
.incluye{margin-top:34px;list-style:none;display:flex;flex-direction:column;gap:16px}
.incluye li{display:flex;gap:22px;align-items:flex-start;font-weight:600;font-size:32px;line-height:1.25}
.incluye li::before{content:'';flex:0 0 18px;height:18px;margin-top:10px;background:var(--olivo)}
.spacer{flex:1}
.precio{margin-top:40px;background:var(--carbon);color:var(--hueso);display:flex;justify-content:space-between;align-items:flex-end;padding:34px 44px 36px}
.precio .k{font-weight:700;font-size:24px;letter-spacing:.2em;color:var(--ocreClaro)}
.precio .n{font-weight:900;font-size:128px;letter-spacing:-.03em;line-height:.9;margin-top:14px}
.precio .n small{font-size:44px;font-weight:800;letter-spacing:0;margin-left:6px}
.precio .der{text-align:right;font-weight:600;font-size:28px;line-height:1.45;color:var(--piedra)}
.precio .der b{color:var(--hueso);font-weight:800}
.cta{margin-top:30px;display:flex;justify-content:space-between;align-items:center}
.cta .t{white-space:nowrap;font-weight:800;font-size:42px;letter-spacing:-.01em;text-transform:uppercase}
.cta .t span{color:var(--ocre)}
.cta .t em{display:block;font-style:normal;font-weight:500;font-size:26px;letter-spacing:0;text-transform:none;color:var(--gris);margin-top:6px}
.firma{display:flex;align-items:center;gap:18px}
.firma img{height:56px}
.firma div{white-space:nowrap;font-weight:700;font-size:24px;color:var(--olivo);line-height:1.25}
.firma div small{display:block;font-weight:600;font-size:19px;color:var(--gris)}
/* post 00: escalera */
.oscuro{background-color:var(--carbon);color:var(--hueso);
  background-image:linear-gradient(rgba(251,250,247,.05) 2px,transparent 2px),linear-gradient(90deg,rgba(251,250,247,.05) 2px,transparent 2px)}
.oscuro .kicker{color:var(--ocreClaro)}
.oscuro .titulo{color:var(--hueso)}
.oscuro .titulo span{color:var(--ocreClaro)}
.filas{margin-top:44px;display:flex;flex-direction:column}
.fila{display:grid;grid-template-columns:64px 1fr auto;align-items:baseline;padding:18px 0;border-top:2px solid var(--sombra)}
.fila:last-child{border-bottom:2px solid var(--sombra)}
.fila .num{font-weight:800;font-size:26px;color:var(--ocreClaro)}
.fila .nom{font-weight:800;font-size:34px;text-transform:uppercase;letter-spacing:-.01em}
.fila .nom small{display:block;font-weight:500;font-size:24px;text-transform:none;letter-spacing:0;color:var(--piedra);margin-top:6px}
.fila .pr{font-weight:800;font-size:34px;color:var(--hueso);text-align:right}
.fila .pr small{display:block;font-weight:600;font-size:20px;color:var(--piedra);letter-spacing:.12em}
.oscuro .cta .t em{color:var(--piedra)}
.oscuro .firma div{color:var(--hueso)}
.oscuro .firma div small{color:var(--piedra)}
`;

function tamTitulo(lineas) {
  const max = Math.max(...lineas.map(l => l.length));
  if (max <= 7) return lineas.length > 1 ? 140 : 168;
  if (max <= 9) return 132;
  if (max <= 11) return 96;
  if (max <= 13) return 100;
  return 88;
}

function bloquePrecio(p) {
  if (p.tipo === 'gratis') return `
    <div class="precio"><div><div class="k">PRECIO</div><div class="n">GRATIS</div></div>
    <div class="der">Te llega por DM<br><b>al momento</b></div></div>`;
  if (p.tipo === 'fundador') return `
    <div class="precio"><div><div class="k">PRECIO FUNDADOR · 72 H</div><div class="n">${money(p.fundador)}<small>MXN</small></div></div>
    <div class="der">Después<br><b>${money(p.normal)} MXN</b></div></div>`;
  if (p.tipo === 'mensual') return `
    <div class="precio"><div><div class="k">PRECIO FUNDADOR</div><div class="n">${money(p.fundador)}<small>/MES</small></div></div>
    <div class="der">Después<br><b>${money(p.normal)} al mes</b></div></div>`;
  return `
    <div class="precio"><div><div class="k">MENSUAL</div><div class="n">${money(p.mensual)}<small>/MES</small></div></div>
    <div class="der">Trimestral ${money(p.trimestral)}<br><b>ahorras ${money(p.mensual * 3 - p.trimestral)}</b></div></div>`;
}

const firma = (logo, tagline) => `
  <div class="firma"><img src="${svgData(logo)}" alt="AR"><div>@abrahamrdz.fit<small>${tagline}</small></div></div>`;

function htmlProducto(d) {
  const tam = tamTitulo(d.titulo);
  return `<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>${css}</style></head><body>
  <div class="lienzo">
    <div class="top"><div class="kicker">${d.kicker}</div><div class="chip">${d.escalon}</div></div>
    <div class="titulo" style="font-size:${tam}px">${d.titulo.join('<br>')}</div>
    <div class="sub">${d.sub}</div>
    <div class="gancho">${d.gancho}</div>
    <ul class="incluye">${d.incluye.map(i => `<li>${i}</li>`).join('')}</ul>
    <div class="spacer"></div>
    ${bloquePrecio(d.precio)}
    <div class="cta">
      <div class="t">Comenta <span>${d.palabra}</span><em>y te mando la info por DM</em></div>
      ${firma(logoOlivo, 'Con cabeza, con gusto.')}
    </div>
  </div></body></html>`;
}

function htmlEscalera() {
  const filas = [
    ['01', 'Rutina Express · Recetario', 'Para probar cómo trabajo', 'GRATIS', ''],
    ['02', 'Guía técnica · En casa', 'Tu primer paso con estructura', 'DESDE $129', 'FUNDADOR'],
    ['03', 'Programas de 8 a 12 semanas', 'Glúteo · Torso · Full body · Desde cero · Mancuernas', 'DESDE $329', 'FUNDADOR'],
    ['04', 'Packs Pro', 'Programa + videos de técnica + app', '$849', 'FUNDADOR'],
    ['05', 'Team AR', 'Membresía con rutinas y grupo', '$249/MES', 'FUNDADOR'],
    ['06', 'Asesoría 1 a 1', 'Entrenamiento y nutrición hechos para ti', '$1,500/MES', ''],
  ];
  return `<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>${css}</style></head><body>
  <div class="lienzo oscuro">
    <div class="top"><div class="kicker">LO QUE VIENE · 2027</div><div class="chip">AR</div></div>
    <div class="titulo" style="font-size:96px">¿POR DÓNDE<br><span>EMPIEZO?</span></div>
    <div class="filas">${filas.map(f => `
      <div class="fila"><div class="num">${f[0]}</div><div class="nom">${f[1]}<small>${f[2]}</small></div>
      <div class="pr">${f[3]}${f[4] ? `<small>${f[4]}</small>` : ''}</div></div>`).join('')}</div>
    <div class="spacer"></div>
    <div class="cta">
      <div class="t">Comenta <span style="color:var(--ocreClaro)">INFO</span><em>y te digo cuál te conviene</em></div>
      ${firma(logoHueso, 'Estructura primero.')}
    </div>
  </div></body></html>`;
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  const piezas = [{ id: '00-escalera', html: htmlEscalera() }, ...productos.map(d => ({ id: d.id, html: htmlProducto(d) }))];
  for (const p of piezas) {
    await page.setContent(p.html, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    // Aviso si algo se sale del lienzo
    const desborde = await page.evaluate(() => {
      const l = document.querySelector('.lienzo');
      return l.scrollHeight > l.clientHeight || l.scrollWidth > l.clientWidth;
    });
    if (desborde) console.warn('DESBORDA:', p.id);
    await page.screenshot({ path: path.join(OUT, `post-${p.id}.png` ) });
    console.log('ok', p.id);
  }
  await browser.close();
})();
