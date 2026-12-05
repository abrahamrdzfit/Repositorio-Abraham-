// node render.js v1 peek|full
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');
const dir = __dirname, v = process.argv[2], mode = process.argv[3] || 'peek';
const words = fs.readFileSync(path.join(dir, v + '.wav.words.txt'), 'utf8').trim().split('\n').map(l => { const [a, b, w] = l.split('\t'); return [+a, +b, w.trim()]; });
let html = fs.readFileSync(path.join(dir, 'engine.html'), 'utf8');
html = html.replace('<script src="spec.js"></script>', `<script>const WORDS=${JSON.stringify(words)};</script><script src="common.js"></script><script src="spec_${v}.js"></script>`);
const page_ = path.join(dir, `page_${v}.html`); fs.writeFileSync(page_, html);
(async () => {
  const browser = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const open = async () => { const p = await browser.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => console.log('ERR', e.message)); p.on('console', m => console.log('[page]', m.text())); await p.goto('file://' + page_); await p.evaluate(() => window.ready); return p; };
  const p0 = await open(); const DUR = await p0.evaluate(() => window.META.DUR);
  if (mode === 'peek') {
    const ts = process.argv[4] ? process.argv[4].split(',').map(Number) : [...Array(Math.ceil(DUR / 1))].map((_, i) => i + .6);
    const od = path.join(dir, 'peek_' + v); fs.rmSync(od, { recursive: true, force: true }); fs.mkdirSync(od);
    if (process.env.SAFE) await p0.evaluate(() => window.showSafe(true));
    for (let i = 0; i < ts.length; i++) { await p0.evaluate(t => window.seek(t), ts[i]); await p0.screenshot({ path: path.join(od, `p${String(i).padStart(2, '0')}.jpg`), type: 'jpeg', quality: 70 }); }
    execFileSync('ffmpeg', ['-y', '-v', 'error', '-framerate', '1', '-i', path.join(od, 'p%02d.jpg'), '-vf', 'scale=270:480,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text=%{n}:x=6:y=6:fontsize=22:fontcolor=red,tile=8x' + Math.ceil(ts.length / 8) + ':padding=4:color=gray', '-frames:v', '1', path.join(dir, `sheet_${v}.jpg`)]);
    console.log('sheet', ts.length);
  } else {
    const N = Math.round(DUR * 30), W = 4, per = Math.ceil(N / W);
    await Promise.all([...Array(W)].map(async (_, w) => {
      const p = await open(); const a = w * per, b = Math.min(N, a + per);
      const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', path.join(dir, `chunk_${v}_${w}.mp4`)], { stdio: ['pipe', 'inherit', 'inherit'] });
      const closed = new Promise(r => ff.on('close', r));
      for (let f = a; f < b; f++) { await p.evaluate(t => window.seek(t), f / 30); const buf = await p.screenshot({ type: 'jpeg', quality: 95 }); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
      ff.stdin.end(); await closed;
    }));
    fs.writeFileSync(path.join(dir, `list_${v}.txt`), [...Array(W)].map((_, w) => `file 'chunk_${v}_${w}.mp4'`).join('\n'));
    execFileSync('ffmpeg', ['-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(dir, `list_${v}.txt`), '-c', 'copy', path.join(dir, `video_${v}.mp4`)]);
    console.log('video', v, DUR);
  }
  await browser.close();
})();
