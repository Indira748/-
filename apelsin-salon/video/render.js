// node render.js kk|ru out_dir [t1,t2,...]  — renders frames (or only the given stills)
const{chromium}=require('playwright'),fs=require('fs');const[,,l,out,st]=process.argv;
(async()=>{fs.mkdirSync(out,{recursive:true});const b=await chromium.launch(),W=st?1:4,F=st?st.split(',').map(x=>Math.round(x*30)):[...Array(480).keys()];
await Promise.all([...Array(W).keys()].map(async w=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{throw e});
await p.goto('file://'+__dirname+'/massage.html#'+l);await p.evaluate(()=>Promise.all([document.fonts.load('800 90px Montserrat','Арқа қ₸'),document.fonts.load('700 44px Manrope')]));
for(let i=w;i<F.length;i+=W){await p.evaluate(t=>seek(t),F[i]/30);await p.screenshot({path:`${out}/${String(st?i:F[i]).padStart(4,0)}.jpg`,quality:95,type:'jpeg'})}}));await b.close()})()
