const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('file://'+process.cwd()+'/endcard.html');await p.evaluate(()=>document.fonts.ready);
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p',process.argv[2]],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<30*6;i++){await p.evaluate(t=>setTime(t),i/30);ff.stdin.write(await p.screenshot({type:'jpeg',quality:95}))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close()})();
