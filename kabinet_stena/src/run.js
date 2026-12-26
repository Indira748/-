const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path');
const face=(f,w,n)=>['cyrillic-ext','cyrillic','latin'].map((k,i)=>{const p=`node_modules/@fontsource/${f}/files/${f}-${k}-${w}-normal.woff2`;return fs.existsSync(p)?`@font-face{font-family:${n};font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(p).toString('base64')});unicode-range:${['U+0460-0491,U+0492-04AF,U+04B2-052F,U+2DE0-2DFF','U+0400-045F,U+0490-0491,U+04B0-04B1','U+0000-00FF,U+2013-2014'][i]}}`:''}).join('');
const css=face('montserrat',900,'M')+face('montserrat',600,'M')+face('oswald',700,'O')+face('caveat',700,'C');
const box=(h,s='')=>`<div id=x style="display:inline-block;padding:70px;text-align:center;white-space:nowrap;${s}">${h}</div>`;
const ic={eye:'<path d="M10 60Q60 5 110 60Q60 115 10 60Z"/><circle cx="60" cy="60" r="18"/>',heart:'<path d="M60 105C-10 60 20 10 60 38C100 10 130 60 60 105Z"/>',cart:'<path d="M8 20h18l14 58h52l14-42H32"/><circle cx="46" cy="98" r="8"/><circle cx="86" cy="98" r="8"/>'};
const I=(k,c)=>`<svg width=230 height=230 viewBox="0 0 120 120" fill="none" stroke="${c}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round">${ic[k]}</svg>`;
const ART={
a1:box(`<div style="font:700 330px/.95 C;color:#fff;text-shadow:0 0 10px #ffb1cf,0 0 26px #ff3d8b,0 0 60px #ff2a7f">Идея осы жерде<br>туады</div>`),
a2:box(`<div style="font:900 200px/1.12 M;color:#1b1b1b;letter-spacing:-4px">ЛАЙК ЕМЕС,<br><span style="color:#f2541b">САТЫЛЫМ</span><br>ӘКЕЛЕМІЗ</div>`),
a3:box(`<div style="font:700 250px/1.2 O;color:#c8922e">КӨРІНБЕГЕН БИЗНЕС –<br>ЖОҚ БИЗНЕС</div>`),
a4:box(`<div style="display:flex;align-items:center;gap:90px;text-align:left"><svg width=400 height=760 viewBox="0 0 200 380"><rect x=8 y=8 width=184 height=364 rx=30 fill="none" stroke="#fff" stroke-width=14 /><rect x=72 y=24 width=56 height=11 rx=5 fill="#fff"/><path d="M100 235C38 195 60 140 100 170C140 140 162 195 100 235Z" fill="#ffd21f"/><rect x=40 y=270 width=120 height=14 rx=7 fill="#fff"/><rect x=40 y=300 width=80 height=14 rx=7 fill="#fff"/></svg><div style="font:900 170px/1.16 M;color:#fff;letter-spacing:-4px">Клиентіңіз<br>қазір телефонда<br>отыр.<br><span style="color:#ffd21f">Біз де сондамыз.</span></div></div>`),
a5:box(`<div style="display:flex;align-items:center;gap:70px;font:900 130px/1.2 M;color:#16324f">${[['eye','НАЗАР','көреді'],['heart','СЕНІМ','сенеді'],['cart','САТЫЛЫМ','сатып алады']].map(([k,t,s],i)=>`<div style="color:${['#16324f','#e23d5b','#0f8f6b'][i]}">${I(k,['#16324f','#e23d5b','#0f8f6b'][i])}<br>${t}<div style="font:600 72px M;color:#555">${s}</div></div>`).join('<svg width=190 height=120 viewBox="0 0 95 60" fill="none" stroke="#16324f" stroke-width=9 stroke-linecap="round" stroke-linejoin="round"><path d="M6 30h80M62 8l24 22-24 22"/></svg>')}</div>`),
a6:box(`<svg width=1900 height=430 viewBox="0 0 1900 430" fill="none" stroke="#ff6a1f" stroke-width=34 stroke-linecap="round" stroke-linejoin="round" style="display:block;margin:0 auto -30px"><path d="M40 390L480 270L760 330L1240 150L1450 210L1840 40M1690 30L1845 36L1810 180"/></svg><div style="font:900 190px/1.15 M;color:#fff;letter-spacing:-3px">ОСЫ ЖЕРДЕН<br>БРЕНДТЕР ӨСЕДІ</div>`)};
const B=(t,b,c)=>`<div style="display:inline-block;background:${b};color:${c};border-radius:70px;padding:42px 70px;font:900 120px/1.15 M;letter-spacing:-2px">${t}</div>`;
Object.assign(ART,{
b1:box(`<div style="font:700 330px/1.0 C;color:#fff;text-shadow:0 0 10px #bfe6ff,0 0 26px #1fa2ff,0 0 60px #0a7dff">Бүгін – контент,<br>ертең – клиент</div>`),
b2:box(`<div style="width:2000px;box-sizing:border-box;border:16px solid #222;border-radius:140px;padding:52px 80px;display:flex;align-items:center;gap:56px;font:600 122px M;color:#222;background:#fff"><svg width=130 height=130 viewBox="0 0 24 24" fill="none" stroke="#2f6bff" stroke-width=3 stroke-linecap="round"><circle cx=10 cy=10 r=7 /><path d="M15.5 15.5L22 22"/></svg>клиентті қайдан табам?</div><div style="font:900 170px/1.2 M;color:#2f6bff;margin-top:70px;letter-spacing:-4px">Дұрыс жерге келдіңіз</div>`),
b3:box(`<div style="font:900 270px/1.08 M;color:#fff;letter-spacing:-6px;text-align:left">АРМАНДА.<br>БАСТА.<br><span style="color:#ffd21f">САТ.</span></div>`),
b4:box(`<div style="width:2050px;text-align:left">${B('Сәлем! Бағасы қанша?','#fff','#222')}<div style="text-align:right;margin:44px 0">${B('Қалай жазыламын?','#ffd9c7','#222')}</div>${B('Бүгін орын бар ма?','#fff','#222')}<div style="font:900 150px/1.2 M;color:#fff;text-align:center;margin-top:80px;letter-spacing:-3px">Осындай хабарламаны<br>біз көбейтеміз</div></div>`),
b5:box(`<div style="font:700 250px/1.22 O;color:#c8922e">ЖАРНАМА – ШЫҒЫН ЕМЕС,<br><span style="color:#fff">ИНВЕСТИЦИЯ</span></div>`),
b6:box(`<div style="font:900 165px/1.2 M;color:#1d3b2f;letter-spacing:-4px">Сіз ісіңізді жасаңыз,<br><span style="color:#d9481c">клиентті біз әкелеміз</span></div>`)});
const pl=(x,z=.45,s)=>['potted_plant_01',x,z,0,s],P={
a1:{wall:'dark_brick_wall',wr:[4,1.6],neon:1,aw:3.9,ay:1.95,env:.16,key:.35,kc:'#9fb4ff',exp:1.05,pts:[[-1,1.95,.55,'#ff3d8b',7],[1,1.95,.55,'#ff3d8b',7],[0,1.6,1.3,'#ff6aa5',5]],items:[['sofa_02',0,.75,0],['potted_plant_01',1.85,.5]],sk:'#222'},
a2:{wall:'white_plaster_02',flat:1,wc:'#f3f1ec',depth:.05,aw:3.0,ay:1.98,key:1.7,items:[['sofa_02',0,.75,0],['potted_plant_01',-1.85,.5]]},
a3:{wall:'white_plaster_02',flat:1,wc:'#12402f',depth:.035,metal:.55,aw:3.7,ay:1.95,env:.55,items:[['modern_arm_chair_01',-1,.9,.35],['modern_arm_chair_01',1,.9,-.35],['side_table_01',0,.7],['potted_plant_04',0,.7,0,1.2,.55]]},
a4:{wall:'white_plaster_02',flat:1,wc:'#4a35c9',aw:3.8,ay:1.95,items:[['metal_office_desk',0,.75,0],['potted_plant_01',-1.8,.5]]},
a5:{wall:'white_plaster_02',flat:1,wc:'#f3f1ec',key:1.7,aw:4.2,ay:1.95,items:[['sofa_02',0,.75,0],['potted_plant_01',1.85,.5]]},
a6:{wall:'white_plaster_02',flat:1,wc:'#2b2f36',depth:.045,aw:3.4,ay:1.92,items:[['modern_arm_chair_01',-.8,.9,.35],['modern_arm_chair_01',.8,.9,-.35],['potted_plant_01',1.95,.5]]}};
Object.assign(P,{
b1:{...P.a1,pts:[[-1,1.95,.55,'#1f8fff',7],[1,1.95,.55,'#1f8fff',7],[0,1.6,1.3,'#5fb4ff',5]],items:[['modern_arm_chair_01',-.8,.9,.35],['modern_arm_chair_01',.8,.9,-.35],['potted_plant_01',1.95,.5]]},
b2:{...P.a2,depth:0,aw:3.7,items:[['metal_office_desk',0,.75,0],['potted_plant_01',-1.8,.5]]},
b3:{...P.a6,wc:'#17181b',aw:2.75,ay:1.95,items:[['sofa_02',0,.75,0],['potted_plant_01',1.85,.5]]},
b4:{...P.a4,wc:'#e2592b',aw:2.95,ay:1.93,items:[['modern_arm_chair_01',-1.75,.8,.45],['potted_plant_01',1.9,.5],['side_table_01',-.85,.6]]},
b5:{...P.a3,wc:'#14264a'},
b6:{...P.a2,wc:'#e9dcc3',aw:3.8,items:[['sofa_02',0,.75,0],['potted_plant_01',-1.85,.5]]}});
const h2=(h,c)=>[box(`<div style="${c}">${h}</div>`),box(`<div style="${c};color:#ffb060!important;filter:blur(26px) brightness(1.1)">${h.replace(/color:#\w+/g,'color:#ffb060')}</div>`)];
[ART.v1,ART.v1h]=h2('Идея осы жерде<br>туады','font:900 190px/1.2 M;color:#fff3e0;letter-spacing:-4px');
[ART.v2]=h2('САТЫЛЫМ<br><span style="color:#c8471c">ОСЫ ЖЕРДЕН</span><br>БАСТАЛАДЫ','font:900 180px/1.15 M;color:#26211c;letter-spacing:-4px');
ART.v3=box(`<div style="font:700 300px/1.0 C;color:#fff6e6;text-shadow:0 0 8px #ffd9a0,0 0 24px #ffab4a,0 0 56px #ff8a1f">Бүгін – контент,<br>ертең – клиент</div>`);
[ART.v4,ART.v4h]=h2('КЛИЕНТТІ<br>БІЗ ӘКЕЛЕМІЗ','font:700 250px/1.2 O;color:#e0aa55');
const vb={v:1,wall:'white_plaster_02',flat:1,key:1.15,env:.32,sk:'#1c1a18'};
Object.assign(P,{
v1:{...vb,wc:'#2a2f2c',slats:[-2.5,2.5,.1,3.4,'#8f7a66'],depth:.03,lift:.045,halo:'v1h.png',aw:1.42,ay:2.12,pts:[[0,2.1,.9,'#ffc890',.7]],items:[['potted_plant_01',.72,.42]]},
v2:{...vb,wc:'#e2d6c2',key:1.5,sk:'#4a3526',slats:[-2.5,2.5,.1,1.42,'#cdb196'],led:[[0,1.44,5,.018,'#ffd9a0']],depth:.035,aw:1.3,ay:2.12,items:[['potted_plant_01',.72,.42]]},
v3:{...vb,wc:'#3a3f45',key:.75,neon:1,aw:1.42,ay:2.12,pts:[[-.4,2.1,.4,'#ffa040',1.0],[.4,2.1,.4,'#ffa040',1.0]],items:[['potted_plant_01',.72,.42]]},
v4:{...vb,wc:'#16294a',slats:[.42,2.5,.1,3.4,'#a08a74'],led:[[.4,1.7,.014,3.4,'#ffd9a0']],depth:.03,lift:.05,halo:'v4h.png',ax:-.19,aw:1.12,ay:2.12,items:[['potted_plant_01',.70,.45]]}});
(async()=>{const srv=http.createServer((q,r)=>{const p=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));if(!p.startsWith(__dirname)||!fs.existsSync(p)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':{'.js':'text/javascript','.html':'text/html','.png':'image/png','.jpg':'image/jpeg'}[path.extname(p)]||'application/octet-stream'});fs.createReadStream(p).pipe(r)}).listen(0);const u=`http://localhost:${srv.address().port}/`;
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const pick=process.argv.slice(2);const ks=pick.length?pick:Object.keys(P);
const a=await b.newPage({viewport:{width:3200,height:1400}});for(const k of ks.flatMap(k=>ART[k+'h']?[k,k+'h']:[k])){await a.setContent(`<style>${css}body{margin:0}</style>${ART[k]}`);await a.evaluate(()=>document.fonts.ready);await a.locator('#x').screenshot({path:k+'.png',omitBackground:true})}
let q=[...ks];await Promise.all([0,1].map(async()=>{const p=await b.newPage({viewport:{width:1600,height:1920}});p.on('pageerror',e=>console.log('E',e.message));await p.goto(u+'page.html');await p.waitForFunction('window.ok');
while(q.length){const k=q.shift();try{console.log(k,JSON.stringify(await p.evaluate(c=>shot(c),{...P[k],art:k+'.png'})));await p.locator('canvas').screenshot({path:'out_'+k+'.png'})}catch(e){console.log(k,e.message.slice(0,300))}}}));await b.close();srv.close()})();
