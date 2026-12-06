window.SPEC = {
  src: 'v3', dur: 17.15, endCard: 2.8, nframes: 518,
  words: WORDS,
  cuts: [[0.0, 0.26], [3.94, 4.08], [7.54, 8.38], [14.12, 14.26]],
  autoJump: true,
  fixes: { whatsapp: 'WhatsApp' },
  keys: ['eficiente', 'composición', 'corporal'],
  hideCaps: [[0, 3.62], [9.55, 14.5], [14.6, 99]],
  breaks: [],
  capsTop: t => t < 3.75 ? '1270px' : null,
  zooms: [[0, 1.08], [1.84, 1.15, .2], [3.6, 1.0, .25], [7.72, 1.08, .3], [9.55, 1.0, .2], [14.6, 1.05, .3], [15.54, 1.12, .2]],
  els: [
    { t0: 0, t1: 3.7, html: `<div style="position:absolute;left:90px;top:880px;width:900px">
        ${H.at(0, 'left', '<span class="blkc kicker">¿Quieres que te ayude a…</span>', 'margin-bottom:22px')}
        ${H.at(1.52, 'pop', '<span class="blk tit" style="font-size:96px">VER TU</span><br><span class="blk tit" style="font-size:96px;color:#C4882F">PROGRESO?</span>', 'transform-origin:0 50%')}
        ${H.at(2.42, 'up', '<span class="blkc kicker" style="font-size:34px">de manera eficiente</span>', 'margin-top:18px')}
      </div>` },
    { t0: 4.2, t1: 9.5, html: `<div style="position:absolute;left:90px;top:790px;display:flex;align-items:center;gap:26px">
        ${H.at(4.6, 'pop', `<div style="width:250px;height:250px;background:#EDE8DE;position:relative">
            <div style="position:absolute;left:30px;right:30px;top:28px;height:96px;background:#1B2013;display:flex;align-items:center;justify-content:center;color:#E2BC72;font-weight:900;font-size:50px;letter-spacing:-1px"><span data-in="5.2" data-anim="count" data-from="0" data-to="72.4" data-dec="1" data-dur="1.6">0.0</span></div>
            <div style="position:absolute;left:30px;right:30px;bottom:30px;height:16px;background:#A39C87"></div></div>`, 'transform-origin:0 50%')}
        <div>
          ${H.at(6.38, 'left', '<span class="blkc kicker" style="font-size:30px">Báscula</span>', 'margin-bottom:12px')}
          ${H.at(6.6, 'up', '<span class="blk tit" style="font-size:60px;letter-spacing:-2px">SOLO UN<br>NÚMERO</span>')}
        </div>
      </div>` },
    { t0: 9.55, t1: 14.55, html: `<div style="position:absolute;left:90px;top:780px;width:900px">
        ${H.at(9.6, 'left', '<span class="blkc kicker">Lo que vemos</span>', 'margin-bottom:28px')}
        ${H.at(9.94, 'up', '<span class="blk tit" style="font-size:44px;letter-spacing:-1px">BÁSCULA</span>', 'margin-bottom:10px')}
        ${H.at(10.0, 'fade', `<div style="display:flex;align-items:center;gap:18px"><div style="width:780px;height:70px;background:rgba(237,232,222,.18);position:relative"><div data-in="10.1" data-anim="bar" data-w="1" data-dur=".6" style="position:absolute;inset:0;background:#A39C87;transform:scaleX(0);transform-origin:0 50%;display:flex;align-items:center;padding-left:20px;font-weight:800;font-size:34px;color:#1B2013">PESO TOTAL</div></div><span data-in="12.62" data-anim="pop" style="opacity:0;display:inline-block;background:#A8482C;color:#FBFAF7;font-weight:900;font-size:50px;width:70px;height:70px;text-align:center;line-height:70px">×</span></div>`, 'margin-bottom:40px')}
        ${H.at(11.5, 'up', '<span class="blk tit" style="font-size:44px;letter-spacing:-1px">COMPOSICIÓN CORPORAL</span>', 'margin-bottom:10px')}
        ${H.at(11.5, 'fade', `<div style="display:flex;align-items:center;gap:18px"><div style="width:780px;height:70px;display:flex;background:rgba(237,232,222,.18)">
            <div data-in="11.6" data-anim="bar" data-w="1" data-dur=".4" style="width:44%;background:#384210;transform:scaleX(0);transform-origin:0 50%"></div>
            <div data-in="11.9" data-anim="bar" data-w="1" data-dur=".4" style="width:24%;background:#C4882F;transform:scaleX(0);transform-origin:0 50%"></div>
            <div data-in="12.2" data-anim="bar" data-w="1" data-dur=".4" style="width:32%;background:#A39C87;transform:scaleX(0);transform-origin:0 50%"></div>
          </div><span data-in="12.9" data-anim="pop" style="opacity:0;display:inline-block;background:#9AA65A;color:#1B2013;font-weight:900;font-size:46px;width:70px;height:70px;text-align:center;line-height:70px">✓</span></div>`)}
        ${H.at(12.0, 'up', `<div style="display:flex;gap:14px;margin-top:16px;font-weight:700;font-size:28px;letter-spacing:2px">
            <span class="blkc" style="padding:10px 14px"><span style="color:#9AA65A">■</span> MÚSCULO</span>
            <span class="blkc" style="padding:10px 14px"><span style="color:#C4882F">■</span> GRASA</span>
            <span class="blkc" style="padding:10px 14px"><span style="color:#A39C87">■</span> AGUA Y OTROS</span></div>`)}
        ${H.at(13.3, 'up', '<div style="margin-top:34px"><span class="blk tit" style="font-size:56px;letter-spacing:-2px">NO NADA MÁS<br>CUÁNTO <span style="color:#A8482C">PESAS</span></span></div>')}
      </div>` },
    H.cta(14.66, 14.9, 16.08, '¿Te interesa?', 'Y TE AYUDO A VER TU PROGRESO', 17.5),
    H.end(17.15, 2.8),
  ],
};
