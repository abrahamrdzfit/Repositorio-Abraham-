// Genera los carruseles de productos (1080 × 1350) con el sistema de marca AR.
// Uso: cd carruseles/productos/fuente && node render.js
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');
// SET=valor usa contenido_valor.js y guarda en carruseles/valor/; sin SET, los de productos.
const SET = process.env.SET || '';
const carruseles = require(SET ? `./contenido_${SET}` : './contenido');

const OUT = SET ? path.resolve(__dirname, '..', '..', SET) : path.resolve(__dirname, '..');
const font = fs.readFileSync(path.join(__dirname, 'montserrat-latin.woff2')).toString('base64');
const logo = fs.readFileSync(path.join(__dirname, 'ar-monograma-olivo.svg'), 'utf8');
const logoSrc = 'data:image/svg+xml;base64,' + Buffer.from(logo).toString('base64');
const logoHueso = 'data:image/svg+xml;base64,' + Buffer.from(logo.replace('#384210', '#FBFAF7')).toString('base64');
const money = n => '$' + n.toLocaleString('en-US');

const css = `
@font-face{font-family:'Montserrat';src:url(data:font/woff2;base64,${font}) format('woff2');font-weight:100 900}
:root{--carbon:#1B2013;--olivo:#384210;--piedra:#A39C87;--ocre:#C4882F;--arena:#EDE8DE;--hueso:#FBFAF7;
--ocreClaro:#E2BC72;--sombra:#3A4230;--gris:#5E5B4E}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px}
body{font-family:'Montserrat',Arial,sans-serif;color:var(--carbon);overflow:hidden}
.s{position:relative;width:1080px;height:1350px;padding:84px 90px 84px;display:flex;flex-direction:column;
  background-color:var(--arena);
  background-image:linear-gradient(rgba(27,32,19,.05) 2px,transparent 2px),linear-gradient(90deg,rgba(27,32,19,.05) 2px,transparent 2px);
  background-size:40px 40px;background-position:-1px -1px}
.s.oscuro{background-color:var(--carbon);color:var(--hueso);
  background-image:linear-gradient(rgba(251,250,247,.05) 2px,transparent 2px),linear-gradient(90deg,rgba(251,250,247,.05) 2px,transparent 2px)}
.top{display:flex;justify-content:space-between;align-items:center;min-height:40px}
.kicker{font-weight:700;font-size:28px;letter-spacing:.2em;color:var(--ocre)}
.oscuro .kicker{color:var(--ocreClaro)}
.num{font-weight:800;font-size:28px;letter-spacing:.08em}
.num b{color:var(--ocre)} .num i{font-style:normal;color:var(--piedra)}
.oscuro .num b{color:var(--ocreClaro)}
.mid{flex:1;display:flex;flex-direction:column;justify-content:center}
.h{font-weight:800;text-transform:uppercase;letter-spacing:-.02em;line-height:1.02;color:var(--carbon)}
.h span{color:var(--ocre)}
.oscuro .h{color:var(--hueso)} .oscuro .h span{color:var(--ocreClaro)}
.acl{margin-top:34px;font-weight:500;font-size:44px;line-height:1.3;color:var(--gris);max-width:860px}
.oscuro .acl{color:var(--piedra)}
.cita{font-weight:500;font-size:62px;line-height:1.22;max-width:900px}
.cita span{color:var(--ocre);font-weight:800}
.etq{display:inline-block;align-self:flex-start;background:var(--ocre);color:var(--hueso);font-weight:800;font-size:28px;letter-spacing:.16em;
  padding:14px 48px 13px 24px;clip-path:polygon(0 0,100% 0,calc(100% - 26px) 100%,0 100%);margin-bottom:40px}
.titulo{font-weight:900;color:var(--olivo);letter-spacing:-.02em;line-height:.98;text-transform:uppercase}
.sub{margin-top:20px;font-weight:800;font-size:46px;letter-spacing:.12em;color:var(--ocre)}
.texto{margin-top:38px;font-weight:500;font-size:42px;line-height:1.3;max-width:880px}
.chips{margin-top:46px;display:flex;gap:16px;flex-wrap:wrap}
.chips div{border:3px solid var(--olivo);color:var(--olivo);font-weight:800;font-size:26px;letter-spacing:.12em;padding:14px 20px 12px}
.items{margin-top:56px;display:flex;flex-direction:column}
.it{display:grid;grid-template-columns:84px 1fr;padding:26px 0;border-top:2px solid var(--sombra)}
.it:last-child{border-bottom:2px solid var(--sombra)}
.it .n{font-weight:800;font-size:34px;color:var(--ocreClaro)}
.it .n.sq::before{content:'';display:block;width:22px;height:22px;margin-top:12px;background:var(--ocreClaro)}
.it .t{font-weight:800;font-size:42px;text-transform:uppercase;letter-spacing:-.01em}
.it .d{font-weight:500;font-size:32px;color:var(--piedra);margin-top:8px}
.claro .it{border-color:var(--piedra)}
.claro .it:last-child{border-color:var(--piedra)}
.claro .it .n{color:var(--ocre)} .claro .it .n.sq::before{background:var(--ocre)}
.claro .it .d{color:var(--gris)}
.lista{margin-top:36px;list-style:none;display:flex;flex-direction:column;gap:18px}
.lista li{display:flex;gap:22px;font-weight:600;font-size:36px;line-height:1.25}
.lista li::before{content:'';flex:0 0 20px;height:20px;margin-top:11px;background:var(--olivo)}
.precio{margin-top:50px;background:var(--carbon);color:var(--hueso);display:flex;justify-content:space-between;align-items:flex-end;padding:36px 44px 38px}
.precio .k{font-weight:700;font-size:24px;letter-spacing:.2em;color:var(--ocreClaro)}
.precio .p{font-weight:900;font-size:132px;letter-spacing:-.03em;line-height:.9;margin-top:14px}
.precio .p small{font-size:44px;font-weight:800;letter-spacing:0;margin-left:6px}
.precio .der{text-align:right;font-weight:600;font-size:28px;line-height:1.45;color:var(--piedra)}
.precio .der b{color:var(--hueso);font-weight:800}
.desliza{font-weight:700;font-size:28px;letter-spacing:.2em;color:var(--olivo)}
.pie{display:flex;justify-content:space-between;align-items:center}
.pie .u{font-weight:700;font-size:26px;color:var(--olivo)}
.oscuro .pie .u{color:var(--hueso)}
/* CTA: firma vertical */
.cta{align-items:center;text-align:center}
.cta .mono{height:150px;margin-bottom:56px}
.cta .h{font-size:100px}
.cta .acl{margin-top:22px;max-width:none}
.cta .user{margin-top:70px;font-weight:800;font-size:64px;color:var(--olivo)}
.cta .tag{margin-top:16px;font-weight:600;font-size:32px;color:var(--gris)}
.cta .barra{width:120px;height:8px;background:var(--ocre);margin:56px auto 0}
`;

function tamTitulo(lineas) {
  const max = Math.max(...lineas.map(l => l.length));
  if (max <= 7) return lineas.length > 1 ? 150 : 180;
  if (max <= 9) return 140;
  if (max <= 11) return 104;
  return 92;
}
function tamH(txt) {
  const n = txt.replace(/<[^>]+>/g, '').length;
  if (n <= 32) return 110;
  if (n <= 48) return 96;
  return 84;
}

function precioHtml(p) {
  if (p.tipo === 'gratis') return `<div class="precio"><div><div class="k">PRECIO</div><div class="p">GRATIS</div></div><div class="der">Te llega por DM<br><b>al momento</b></div></div>`;
  if (p.tipo === 'fecha') return `<div class="precio"><div><div class="k">${p.k}</div><div class="p">${p.fecha}</div></div><div class="der">${p.der}</div></div>`;
  if (p.tipo === 'fundador') return `<div class="precio"><div><div class="k">PRECIO FUNDADOR · 72 H</div><div class="p">${money(p.fundador)}<small>MXN</small></div></div><div class="der">Después<br><b>${money(p.normal)} MXN</b></div></div>`;
  if (p.tipo === 'mensual') return `<div class="precio"><div><div class="k">PRECIO FUNDADOR</div><div class="p">${money(p.fundador)}<small>/MES</small></div></div><div class="der">Después<br><b>${money(p.normal)} al mes</b></div></div>`;
  return `<div class="precio"><div><div class="k">MENSUAL</div><div class="p">${money(p.mensual)}<small>/MES</small></div></div><div class="der">Trimestral ${money(p.trimestral)}<br><b>ahorras ${money(p.mensual * 3 - p.trimestral)}</b></div></div>`;
}

function slideHtml(sl, i, total, palabra) {
  const num = `<div class="num"><b>${String(i + 1).padStart(2, '0')}</b><i>/${String(total).padStart(2, '0')}</i></div>`;
  const pieUser = `<div class="pie"><div class="u">@abrahamrdz.fit</div></div>`;
  let cls = 's', body = '';
  switch (sl.tipo) {
    case 'gancho':
      body = `<div class="top"><div class="kicker">${sl.kicker}</div>${num}</div>
        <div class="mid"><div class="h" style="font-size:${tamH(sl.titulo)}px">${sl.titulo}</div><div class="acl">${sl.aclaracion}</div></div>
        <div class="pie"><div class="u">@abrahamrdz.fit</div><div class="desliza">DESLIZA →</div></div>`;
      break;
    case 'identificacion':
      body = `<div class="top"><div class="kicker">SEGURO TE HA PASADO</div>${num}</div>
        <div class="mid"><div class="cita">“${sl.texto}”</div><div class="acl">${sl.aclaracion}</div></div>${pieUser}`;
      break;
    case 'producto':
      body = `<div class="top"><div class="kicker">${sl.kicker}</div>${num}</div>
        <div class="mid"><div class="titulo" style="font-size:${tamTitulo(sl.titulo)}px">${sl.titulo.join('<br>')}</div>
        <div class="sub">${sl.sub}</div><div class="texto">${sl.texto}</div>
        <div class="chips">${sl.chips.map(c => `<div>${c}</div>`).join('')}</div></div>${pieUser}`;
      break;
    case 'bucle':
      cls += ' oscuro';
      body = `<div class="top"><div class="kicker">${sl.kicker}</div>${num}</div>
        <div class="mid"><div class="h" style="font-size:${sl.tam || 88}px">${sl.titulo}</div>
        <div class="items">${sl.items.map(it => `<div class="it"><div class="n ${it.n ? '' : 'sq'}">${it.n || ''}</div><div><div class="t">${it.t}</div><div class="d">${it.d}</div></div></div>`).join('')}</div></div>${pieUser}`;
      break;
    case 'pasos':
      cls += ' claro';
      body = `<div class="top"><div class="kicker">${sl.kicker}</div>${num}</div>
        <div class="mid"><div class="h" style="font-size:${sl.tam || 88}px">${sl.titulo}</div>
        <div class="items">${sl.items.map(it => `<div class="it"><div class="n ${it.n ? '' : 'sq'}">${it.n || ''}</div><div><div class="t">${it.t}</div><div class="d">${it.d}</div></div></div>`).join('')}</div></div>${pieUser}`;
      break;
    case 'precio':
      body = `<div class="top"><div class="kicker">${sl.kicker}</div>${num}</div>
        <div class="mid"><div class="h" style="font-size:${tamH(sl.titulo) - 6}px">${sl.titulo}</div>
        ${sl.texto ? `<div class="texto">${sl.texto}</div>` : ''}
        ${sl.lista ? `<ul class="lista">${sl.lista.map(l => `<li>${l}</li>`).join('')}</ul>` : ''}
        ${sl.precio ? precioHtml(sl.precio) : ''}</div>${pieUser}`;
      break;
    case 'cta':
      body = `<div class="top"><div></div>${num}</div>
        <div class="mid cta"><img class="mono" src="${logoSrc}" alt="AR">
        <div class="etq" style="align-self:center">ÚLTIMO PASO</div>
        <div class="h">Comenta<br><span>${palabra}</span></div><div class="acl">${sl.aclaracion}</div>
        <div class="user">@abrahamrdz.fit</div><div class="tag">Con cabeza, con gusto.</div></div><div style="height:40px"></div>`;
      break;
  }
  return `<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>${css}</style></head><body><div class="${cls}">${body}</div></body></html>`;
}

module.exports = { slideHtml };

if (require.main === module) (async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  for (const c of carruseles) {
    const dir = path.join(OUT, c.id);
    fs.mkdirSync(dir, { recursive: true });
    for (let i = 0; i < c.slides.length; i++) {
      await page.setContent(slideHtml(c.slides[i], i, c.slides.length, c.palabra), { waitUntil: 'load' });
      await page.evaluate(() => document.fonts.ready);
      const desborda = await page.evaluate(() => { const s = document.querySelector('.s'); return s.scrollHeight > s.clientHeight || s.scrollWidth > s.clientWidth; });
      if (desborda) console.warn('DESBORDA:', c.id, i + 1);
      await page.screenshot({ path: path.join(dir, `slide-${String(i + 1).padStart(2, '0')}.png`) });
    }
    console.log('ok', c.id);
  }
  await browser.close();
})();
