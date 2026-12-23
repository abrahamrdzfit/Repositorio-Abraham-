// node render.js <1|2|3|todo> salida.mp4   |   node render.js <modo> --foto t1,t2 carpeta
const {chromium}=require('playwright'),{spawn}=require('child_process'),path=require('path');
(async()=>{const[m,o,ts,dir]=process.argv.slice(2),fps=30;const b=await chromium.launch(),g=await b.newPage({viewport:{width:1080,height:1920}});
g.on('pageerror',e=>console.error(e));await g.goto('file://'+path.join(__dirname,'escena.html'));await g.waitForLoadState('networkidle');
const snap=async t=>{await g.evaluate(([m,t])=>new Promise(r=>{seek(m,t);requestAnimationFrame(()=>r())}),[m,t]);return g.screenshot()};await snap(3);
if(o=='--foto'){for(const t of ts.split(','))require('fs').writeFileSync(`${dir}/${m}_${t}.png`,await snap(+t));return b.close()}
const N=Math.round(await g.evaluate(m=>DUR(m),m)*fps);
const f=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',fps,'-c:v','png','-i','-','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-shortest',
'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','14','-preset','slow','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-movflags','+faststart',o],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<N;i++){const s=await snap(i/fps);if(!f.stdin.write(s))await new Promise(r=>f.stdin.once('drain',r))}
f.stdin.end();await new Promise(r=>f.on('close',r));await b.close();console.log(o,N/fps+'s')})();
