const {chromium}=require('playwright');const {spawn}=require('child_process');
const U='/root/.claude/uploads/433c65a7-8118-5b93-8499-37347dd90213';
const OUT='/home/user/Repositorio-Abraham-/reels/jalon-estiramiento-overlays/reel-jalon-con-voz.mp4';
const FPS=30,TOT=40.8,NF=Math.round(TOT*FPS);
(async()=>{
 const ff=spawn('ffmpeg',['-v','error','-y','-i',`${U}/76f736b4-IMG_3003.mov`,'-i',`${U}/fb40cc16-IMG_3002.mov`,
  '-f','image2pipe','-framerate',String(FPS),'-c:v','png','-i','-','-i','audio-voz.wav',
  '-filter_complex',`[0:v]scale=1080:1920,setsar=1,setpts=2*PTS,fps=30[a];[1:v]scale=1080:1920,setsar=1,setpts=2*PTS,fps=30[b];[a][b]concat=n=2:v=1:a=0,tpad=stop_mode=clone:stop_duration=2[v0];[v0][2:v]overlay=eof_action=repeat:shortest=0[v]`,
  '-map','[v]','-map','3:a','-t',String(TOT),'-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],{stdio:['pipe','inherit','inherit']});
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+__dirname+'/anim-voz.html');
 for(let i=0;i<NF;i++){await p.evaluate(t=>renderAt(t),i/FPS);
  const buf=await p.screenshot({omitBackground:true,type:'png'});
  if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
  if(i%150===0) console.log('frame',i,'/',NF);}
 ff.stdin.end();await b.close();
 await new Promise(r=>ff.on('close',c=>{console.log('ffmpeg exit',c);r()}));
})();
