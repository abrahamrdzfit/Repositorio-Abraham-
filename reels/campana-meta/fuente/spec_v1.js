window.SPEC = {
  src: 'v1', dur: 34.0, endCard: 2.8, nframes: 1026,
  words: WORDS,
  cuts: [[7.90, 8.15], [19.50, 19.85], [22.73, 23.13], [24.80, 25.42]],
  fixes: { actores: 'factores', whatsapp: 'WhatsApp' },
  keys: ['igual.', 'progreso.', 'importantes', 'estructura'],
  hideCaps: [[8.2, 11.55], [16.36, 25.55], [30.74, 99]],
  zooms: [[0, 1.0], [3.96, 1.09, .18], [5.02, 1.0, .18], [6.7, 1.15, .2], [8.2, 1.0, .01], [11.5, 1.05, .3], [14.72, 1.13, .2], [16.36, 1.0, .2], [19.85, 1.07, .01], [23.13, 1.0, .01], [25.42, 1.08, .01], [29.64, 1.16, .2], [30.74, 1.0, .2]],
  els: [
    { t0: 0, t1: 3.75, html: `<div style="position:absolute;left:90px;top:1060px">${H.at(0, 'left', '<span class="blkc kicker">Seguro te ha pasado esto:</span>')}</div>` },
    { t0: 1.7, t1: 8.15, html: `<div style="position:absolute;left:90px;top:800px;display:flex;align-items:flex-end;gap:20px">
        ${H.at(1.76, 'pop', `<div class="blkc" style="font-weight:700;font-size:34px;letter-spacing:6px;padding:16px 22px">DÍA <span data-in="1.9" data-anim="count" data-from="1" data-to="90" data-dur="2.9" style="font-weight:900;font-size:96px;letter-spacing:-3px;color:#E2BC72">1</span></div>`, 'transform-origin:0 100%')}
        ${H.at(7.06, 'pop', `<div style="background:#A8482C;color:#FBFAF7;font-weight:800;font-size:56px;letter-spacing:-1px;padding:18px 24px 14px">= IGUAL</div>`, 'transform-origin:0 100%')}
      </div>` },
    { t0: 8.2, t1: 11.55, full: true, html: `<div class="full"><div class="grid"></div>
        <div style="position:absolute;left:90px;top:640px;width:900px">
          ${H.at(8.3, 'up', '<div class="kicker" style="color:#A39C87;margin-bottom:34px">Realmente:</div>')}
          ${H.at(8.68, 'up', '<div class="tit" style="font-size:150px;color:#FBFAF7">MOVERTE</div>')}
          ${H.at(9.34, 'pop', '<div style="font-weight:900;font-size:180px;color:#C4882F;line-height:1;margin:6px 0">≠</div>', 'transform-origin:0 50%')}
          ${H.at(10.88, 'up', '<div class="tit" style="font-size:150px;color:#C4882F">PROGRESO</div>')}
        </div></div>` },
    { t0: 16.36, t1: 25.55, html: `<div style="position:absolute;left:90px;top:770px;width:900px">
        ${H.at(16.38, 'left', '<span class="blkc kicker" style="margin-bottom:24px">Lo que sí cuenta</span>', 'margin-bottom:24px')}
        ${[['01', 'SUEÑO', 16.54], ['02', 'ALIMENTACIÓN', 17.16], ['03', 'HIDRATACIÓN', 18.34], ['04', 'TU CONTEXTO', 19.88], ['05', 'TUS TIEMPOS', 22.76]].map(([n, txt, t], i) =>
          H.at(t, 'left', `<div class="row"><span class="ficha" style="background:${i % 2 ? '#384210' : '#C4882F'};color:${i % 2 ? '#FBFAF7' : '#1B2013'}">${n}</span><span class="blk tit" style="font-size:66px;letter-spacing:-2px">${txt}</span>${n === '04' ? `<span data-in="20.96" data-anim="up" style="opacity:0"><span class="blkc" style="font-weight:600;font-size:30px;letter-spacing:1px">trabajo · estudio</span></span>` : ''}${n === '05' ? `<span data-in="23.6" data-anim="up" style="opacity:0"><span class="blkc" style="font-weight:600;font-size:30px;letter-spacing:1px">disponibles</span></span>` : ''}</div>`)).join('')}
      </div>` },
    H.cta(30.78, 31.68, 33.08, '¿Te identificaste?', 'Y LO REVISAMOS', 34.3),
    H.end(34.0, 2.8),
  ],
};
