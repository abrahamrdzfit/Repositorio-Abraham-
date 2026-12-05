// utilidades compartidas para los 3 reels
const H = {
  at: (t, anim, inner, style = '', extra = '') => `<div data-in="${t}" data-anim="${anim}" ${extra} style="${style}">${inner}</div>`,
  chat: (c = '#1B2013', s = 64) => `<svg width="${s}" height="${s}" viewBox="0 0 64 64" style="vertical-align:middle"><path d="M6 8h52v36H26L14 56V44H6z" fill="${c}"/><rect x="17" y="23" width="7" height="7" fill="#C4882F"/><rect x="29" y="23" width="7" height="7" fill="#C4882F"/><rect x="41" y="23" width="7" height="7" fill="#C4882F"/></svg>`,
  cta(t1, t2, t3, k1, sub, tEnd) {
    return { t0: t1 - .05, t1: tEnd, html: `
      <div style="position:absolute;left:90px;top:900px;width:900px">
        ${H.at(t1, 'left', `<span class="blkc kicker" style="font-size:36px">${k1}</span>`, 'margin-bottom:22px')}
        ${H.at(t2, 'pop', `<div class="tag" style="font-size:70px;letter-spacing:-2px;line-height:1.02;display:flex;align-items:center;gap:26px">${H.chat('#1B2013', 96)}<span>MÁNDAME<br>MENSAJE<br>POR WHATSAPP</span></div>`, 'transform-origin:0 50%;margin-bottom:22px')}
        ${H.at(t3, 'up', `<span class="blk tit" style="font-size:52px;letter-spacing:-1px">${sub}</span>`)}
        ${H.at(t2 + .4, 'pulse', `<svg width="70" height="90" viewBox="0 0 70 90"><path d="M27 0h16v58h20L35 90 7 58h20z" fill="#C4882F"/></svg>`, 'position:absolute;left:20px;top:450px')}
      </div>` };
  },
  end(t0, dur) {
    return { t0, t1: t0 + dur + 5, full: true, html: `
      <div class="full"><div class="grid"></div>
      <div style="position:absolute;left:0;right:0;top:640px;text-align:center">
        ${H.at(t0 + .25, 'elastic', `<img src="assets/ar-monograma-hueso.png" style="width:420px">`, 'transform-origin:50% 60%', 'data-dur="1.1"')}
        ${H.at(t0 + .6, 'up', `<div style="font-weight:800;font-size:70px;color:#FBFAF7;letter-spacing:-1px;margin-top:40px">@abrahamrdz.fit</div>`)}
        ${H.at(t0 + .8, 'wipe', `<div style="width:90px;height:8px;background:#C4882F;margin:34px auto 30px"></div>`)}
        ${H.at(t0 + .95, 'up', `<div style="font-weight:600;font-size:38px;color:#A39C87">Con cabeza, con gusto.</div>`)}
        ${H.at(t0 + 1.25, 'up', `<div style="margin-top:70px"><span class="kicker" style="color:#E2BC72;font-size:30px">${H.chat('#E2BC72', 40)}&nbsp; Escríbeme por WhatsApp</span></div>`)}
      </div></div>` };
  },
};
