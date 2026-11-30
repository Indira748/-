const {chromium}=require('playwright');const {spawn}=require('child_process');
const [out,FPS,W,NW]=[process.argv[2],30,+process.argv[3],+process.argv[4]];
(async()=>{const b=await chromium.launch();
 const p0=await b.newPage();await p0.goto('file://'+process.cwd()+'/scene.html');const D=await p0.evaluate(()=>DURATION);await p0.close();
 const N=Math.ceil(D*FPS),per=Math.ceil(N/NW);
 const st=W*per,en=Math.min(N,st+per);
 const p=await b.newPage({viewport:{width:1920,height:1080}});await p.goto('file://'+process.cwd()+'/scene.html');await p.evaluate(()=>document.fonts.ready);
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',''+FPS,'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',`${out}/seg${W}.mp4`],{stdio:['pipe','inherit','inherit']});
 for(let i=st;i<en;i++){await p.evaluate(t=>setTime(t),i/FPS);const buf=await p.screenshot({type:'jpeg',quality:95});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%300==0)console.log(W,i,'/',en)}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();})();
