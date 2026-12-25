// node render.js            — толық рендер (4 процесс)
// node render.js 1.0 5.5 …  — тексеру кадрлары out/f_*.jpg
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
const T=JSON.parse(fs.readFileSync('timeline.json')),FPS=30,N=Math.round(T.end*FPS),P=4;
const html=`<canvas id=c width=1080 height=1920></canvas><script>const T=${JSON.stringify(T)};${fs.readFileSync('scene.js')}</script>`;
const open=async()=>{const b=await chromium.launch(),p=await b.newPage();await p.setContent(html);return[b,p]};
const shot=async(p,t)=>Buffer.from(await p.evaluate(t=>{draw(t);return document.getElementById('c').toDataURL('image/jpeg',.95).split(',')[1]},t),'base64');
(async()=>{const a=process.argv.slice(2).map(Number);
 if(a.length){const[b,p]=await open();for(const t of a)fs.writeFileSync(`out/f_${t.toFixed(2).padStart(5,'0')}.jpg`,await shot(p,t));return b.close()}
 await Promise.all([...Array(P).keys()].map(async w=>{const[b,p]=await open();
  const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',FPS,'-i','-','-threads','1','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','17',`out/p${w}.mp4`],{stdio:['pipe','inherit','inherit']});
  for(let i=Math.floor(N*w/P);i<Math.floor(N*(w+1)/P);i++)if(!ff.stdin.write(await shot(p,i/FPS)))await new Promise(r=>ff.stdin.once('drain',r));
  ff.stdin.end();const code=await new Promise(r=>ff.on('close',r));await b.close();if(code)throw Error('ffmpeg '+code)}));
 fs.writeFileSync('out/list.txt',[...Array(P).keys()].map(i=>`file p${i}.mp4`).join('\n'))})().catch(e=>{console.error(e);process.exit(1)});
