window.SPEC = {
  src: 'v2b', dur: 22.92, endCard: 2.8, nframes: 693,
  words: WORDS,
  cuts: [[0.0, 0.32], [7.76, 7.94], [9.12, 9.26], [12.64, 12.84], [18.82, 18.96], [21.18, 21.50]],
  autoJump: true,
  fixes: { mandad: 'manda', whatsapp: 'WhatsApp' },
  keys: ['siguen.', 'estructura.'],
  hideCaps: [[0, 2.8], [5.12, 14.67], [14.67, 18.87], [18.95, 99]],
  zooms: [[0, 1.06], [1.9, 1.15, .2], [2.82, 1.0, .2], [4.26, 1.1, .2], [5.12, 1.0, .01], [14.67, 1.0], [18.95, 1.05, .3], [19.67, 1.12, .2], [21.71, 1.0, .25]],
  els: [
    { t0: 0, t1: 2.82, html: `<div style="position:absolute;left:90px;top:960px;width:900px">
        ${H.at(0, 'left', '<span class="blkc kicker">Llevas todo el año diciendo:</span>', 'margin-bottom:22px')}
        ${H.at(1.9, 'pop', '<span class="blk" style="font-weight:800;font-size:104px;letter-spacing:-3px;line-height:1.05">“El lunes<br><span style="color:#C4882F">empiezo.</span>”</span>', 'transform-origin:0 50%')}
      </div>` },
    { t0: 5.12, t1: 14.67, html: `<div style="position:absolute;left:90px;top:760px;width:900px">
        ${H.at(5.17, 'left', '<span class="blkc kicker">Gente entrenando</span>', 'margin-bottom:28px')}
        ${[['ENE', 5.3, 1, '#384210', 'TODOS QUIEREN ENTRENAR', 6.43, 'SIN UN PLAN', 7.71],
           ['FEB', 9.17, .5, '#A39C87', 'MUCHOS ABANDONAN', 10.21, null],
           ['MAR', 11.55, .1, '#A39C87', 'NI SE ACUERDAN', 13.45, null]].map(([m, t, w, c, lab, tl, sub, ts]) => `
          <div style="margin-bottom:30px">
            ${H.at(t, 'left', `<div style="display:flex;align-items:center;gap:20px"><span class="ficha" style="background:#1B2013;color:#FBFAF7;font-size:30px;width:110px">${m}</span><div style="flex:1;background:rgba(237,232,222,.18);height:84px;position:relative"><div data-in="${t + .1}" data-anim="bar" data-w="${w}" data-dur=".7" style="position:absolute;inset:0;background:${c};transform:scaleX(0);transform-origin:0 50%"></div></div></div>`)}
            ${H.at(tl, 'up', `<span class="blk tit" style="font-size:48px;letter-spacing:-1px;margin-top:12px">${lab}</span>${sub ? `<span data-in="${ts}" data-anim="pop" style="display:inline-block;opacity:0;transform-origin:0 50%"><span style="display:inline-block;background:#A8482C;color:#FBFAF7;font-weight:800;font-size:48px;letter-spacing:-1px;padding:14px 20px 12px;margin-left:12px">${sub}</span></span>` : ''}`, 'margin-top:12px')}
          </div>`).join('')}
      </div>` },
    { t0: 14.67, t1: 18.87, full: true, html: `<div class="full"><div class="grid"></div>
        <div style="position:absolute;left:90px;top:660px;width:900px">
          ${H.at(14.77, 'up', '<div class="tit" style="font-size:110px;color:#FBFAF7">NO TE FALTA</div>')}
          ${H.at(16.03, 'up', '<div class="tit strike" style="font-size:110px;color:#A39C87;margin-top:8px">MOTIVACIÓN<span class="sl" data-in="16.67" data-anim="strike" data-dur=".35" style="transform:scaleX(0)"></span></div>')}
          ${H.at(17.01, 'up', '<div class="tit" style="font-size:110px;color:#FBFAF7;margin-top:60px">TE FALTA</div>')}
          ${H.at(17.61, 'pop', '<div class="tit" style="font-size:118px;color:#C4882F;margin-top:8px">ESTRUCTURA.</div>', 'transform-origin:0 50%')}
        </div></div>` },
    H.cta(18.99, 19.69, 21.71, '¿Te interesa?', 'Y TE DIGO CÓMO ARRANCAMOS', 23.17),
    H.end(22.92, 2.8),
  ],
};
