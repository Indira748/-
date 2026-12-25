// Гранит Дент · 2-күн · POV рилс. draw(t) — детерминистік кадр.
const W=1080,H=1920,c=document.getElementById('c').getContext('2d');
const BL='#2F66D0',NV='#16294D',YE='#FFD84A',RED='#E5484D',F='Inter';
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), ez=x=>{x=cl(x);return x*x*(3-2*x)};
const pr=(t,a,d)=>ez((t-a)/d), back=x=>{x=cl(x);return 1+2.2*Math.pow(x-1,3)+1.2*Math.pow(x-1,2)}, mix=(a,b,k)=>a+(b-a)*k;
function rr(x,y,w,h,r,f,s,lw){c.beginPath();c.roundRect(x,y,w,h,r);if(f){c.fillStyle=f;c.fill()}if(s){c.strokeStyle=s;c.lineWidth=lw;c.stroke()}}
function el(x,y,a,b,f,r=0){c.beginPath();c.ellipse(x,y,a,b,r,0,7);c.fillStyle=f;c.fill()}
function ln(p,w,s){c.beginPath();p.forEach((q,i)=>i?c.lineTo(...q):c.moveTo(...q));c.lineWidth=w;c.strokeStyle=s;c.lineCap=c.lineJoin='round';c.stroke()}
function tx(s,x,y,z,f,w=800,al='center'){c.font=`${w} ${z}px ${F}`;c.textAlign=al;c.textBaseline='middle';c.fillStyle=f;c.fillText(s,x,y)}
function at(x,y,s,fn,r=0,a=1){if(s<=0||a<=0)return;c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);c.globalAlpha*=a;fn();c.restore()}
// қатарлары бар плашка
function card(lines,y,z,bg,fg,k,hl){at(540,y,back(k),()=>{c.font=`800 ${z}px ${F}`;
  const w=Math.max(...lines.map(l=>c.measureText(l).width))+90,h=lines.length*z*1.25+56;
  c.shadowColor='rgba(10,25,60,.28)';c.shadowBlur=36;c.shadowOffsetY=12;rr(-w/2,-h/2,w,h,34,bg);c.shadowColor='transparent';
  lines.forEach((l,i)=>tx(l,0,(i-(lines.length-1)/2)*z*1.25+2,z,hl===i?RED:fg))},0,cl(k*4))}
function year(n,lines,t,a){const k=(t-a)/.4;if(k<=0)return;
  at(540,285,back(k),()=>{rr(-190,-68,380,136,68,BL);tx(n,0,4,82,'#fff',900)},0,cl(k*4));card(lines,430+(lines.length-1)*34,56,'#fff',NV,(t-a-.25)/.4)}
function sub(s,k){card(s,1420,54,NV,'#fff',k)}
// кейіпкер: (0,0) — бет ортасы
function person(o){const sk=o.skin||'#F0BE98',sd=o.shade||'#DDA27A',hr=o.hair||'#2B2226',j=o.jaw||0;
  c.beginPath();c.moveTo(-330,720);c.bezierCurveTo(-330,330,-220,300,-90,270);c.lineTo(90,270);c.bezierCurveTo(220,300,330,330,330,720);c.closePath();c.fillStyle=o.shirt||BL;c.fill();
  if(o.fem){c.beginPath();c.roundRect(-205,-190,410,480,170);c.fillStyle=hr;c.fill()}
  rr(-72,130,144,185,60,sd);el(0,290,92,44,sk);
  c.save();c.rotate(o.tilt||0);
  el(-172,10,30,46,sd);el(172,10,30,46,sd);
  c.beginPath();c.moveTo(-170,-60);c.bezierCurveTo(-170,-240,170,-240,170,-60);c.lineTo(166,50);c.bezierCurveTo(158,150+j,80,212+j,0,212+j);c.bezierCurveTo(-80,212+j,-158,150+j,-166,50);c.closePath();c.fillStyle=sk;c.fill();
  if(o.cheek)el(112+o.cheek*.25,84,40+o.cheek,56+o.cheek*.6,sk);
  el(-104,74,34,22,'rgba(235,110,100,.25)');el(108+(o.cheek||0)*.5,74,34,22,'rgba(235,110,100,.3)');
  // шаш
  c.beginPath();
  if(o.fem){c.moveTo(-186,40);c.bezierCurveTo(-200,-290,200,-290,186,40);c.bezierCurveTo(160,-60,120,-110,40,-130);c.bezierCurveTo(-40,-90,-150,-70,-186,40)}
  else{c.moveTo(-180,-10);c.bezierCurveTo(-215,-215,-110,-275,20,-262);c.bezierCurveTo(150,-262,212,-170,180,-10);c.bezierCurveTo(168,-70,150,-105,120,-122);c.bezierCurveTo(40,-95,-60,-105,-118,-128);c.bezierCurveTo(-150,-95,-168,-60,-180,-10)}
  c.fillStyle=hr;c.fill();
  // көз, қас
  const b=o.blink||0,lx=(o.lx||0)*9,ly=(o.ly||0)*8,s=o.sad||0;
  for(const d of[-1,1]){c.save();c.translate(d*70,-8);
    if(o.happy){c.beginPath();c.arc(0,8,24,Math.PI*1.1,Math.PI*1.9);c.lineWidth=9;c.lineCap='round';c.strokeStyle=NV;c.stroke()}
    else{c.save();c.scale(1,mix(1,.08,b));el(0,0,27,30,'#fff');el(lx,ly+2,16,18,'#3A2A22');el(lx+5,ly-5,5,5,'#fff');c.restore()}
    ln([[-d*28,-56-s*16],[d*28,-56+s*10]],11,hr);c.restore()}
  c.beginPath();c.moveTo(-4,28);c.quadraticCurveTo(20,64,-8,66);c.lineWidth=7;c.strokeStyle=sd;c.lineCap='round';c.stroke();
  // ауыз
  const m=o.smile||0,my=118+j*.7;
  if(o.chew!=null){c.beginPath();c.moveTo(-20,my);c.quadraticCurveTo(25,my+10*o.chew,64,my-8);c.lineWidth=10;c.strokeStyle='#A4473F';c.stroke()}
  else if(m>.12){const mw=40+44*m,mh=62*m;const mp=()=>{c.beginPath();c.moveTo(-mw,my-10);c.quadraticCurveTo(0,my+4,mw,my-10);c.quadraticCurveTo(0,my-10+mh*2,-mw,my-10);c.closePath()};mp();c.fillStyle='#6B1F24';c.fill();
    c.save();c.clip();for(let i=-3;i<3;i++)if(!(o.gap&&i==0))rr(i*28+1,my-16,26,16+24*m,7,'#fff');c.restore();mp();c.lineWidth=7;c.strokeStyle='#A4473F';c.stroke()}
  else{c.beginPath();c.moveTo(-42,my);c.quadraticCurveTo(0,my-14*s,42,my);c.lineWidth=9;c.strokeStyle='#A4473F';c.stroke()}
  c.restore();
  // қолмен ауызды жабу
  if(o.hand!=null){const k=o.hand,hx=mix(260,18,k),hy=mix(1100,122,k);
    ln([[330,760],[hx+95,hy+95]],118,o.shirt||BL);ln([[mix(330,250,k),mix(740,330,k)],[hx+70,hy+45]],84,sk);
    c.save();c.translate(hx,hy);c.rotate(-.12);rr(-10,-56,130,124,50,sk);
    for(let i=0;i<4;i++){const L=[92,112,106,80][i],y=-44+i*30;ln([[40,y],[-L,y-2]],33,sd);ln([[40,y],[-L,y-2]],27,sk)}
    ln([[70,-40],[34,-86]],32,sk);c.restore()}}
const blink=t=>{const p=t%2.7;return p<.14?Math.sin(p/.14*Math.PI):0};
function s1(t){ // айна
  const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#CFE3EE');g.addColorStop(1,'#A9C9DA');c.fillStyle=g;c.fillRect(0,0,W,H);
  c.strokeStyle='rgba(255,255,255,.4)';c.lineWidth=5;for(let i=0;i<8;i++){c.beginPath();c.moveTo(i*160+20,0);c.lineTo(i*160+20,H);c.stroke()}for(let i=0;i<13;i++){c.beginPath();c.moveTo(0,i*160);c.lineTo(W,i*160);c.stroke()}
  rr(120,560,840,960,120,'#8B5E3C');rr(150,590,780,900,96,'#EAF4F8');
  c.save();c.beginPath();c.roundRect(150,590,780,900,96);c.clip();
  const z=1+.05*pr(t,0,5),sm=pr(t,.5,.5)*(1-pr(t,2.1,.35)),hd=pr(t,2.1,.55);
  at(540,985,1.22*z,()=>person({smile:sm,gap:1,blink:blink(t+.6),sad:pr(t,1.7,.5),ly:pr(t,1.4,.4)*(1-hd*.5),lx:-hd*.6,hand:hd,tilt:.05*Math.sin(t*1.3)-.06*hd}));
  c.globalAlpha=.25;c.fillStyle='#fff';for(const[x,w]of[[250,70],[350,24]]){c.beginPath();c.moveTo(x+200,590);c.lineTo(x+200+w,590);c.lineTo(x-260+w,1490);c.lineTo(x-260,1490);c.fill()}
  c.restore();
  rr(0,1580,W,340,0,'#F6F2EC');rr(0,1580,W,22,0,'#D9D0C3');
  rr(200,1440,96,170,18,'#7FB5D5');ln([[232,1440],[215,1330]],14,RED);rr(196,1290,30,58,8,'#fff');ln([[262,1440],[285,1345]],14,'#4CB782');rr(274,1300,30,58,8,'#fff');
  const y0=T.v[0][1]+.2,out=1-pr(t,y0-.15,.25);
  if(out>0){c.save();c.globalAlpha=out;at(540,370,1,()=>{ // хук 1-кадрдан бастап толық көрінеді
    rr(-480,-165,960,330,36,YE);tx('POV: тісіңіз жоқ, бірақ',0,-95,70,'#111',900);tx('5 жыл бойы «кейін',0,0,70,'#111',900);tx('салдырам» деп жүрсіз',0,95,70,'#111',900)});c.restore()}
  year('1-ЖЫЛ',['«Кейін салдырам»'],t,y0)}
function s2(t){ // фото
  const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#FFD9A0');g.addColorStop(.7,'#F6A98B');g.addColorStop(1,'#C9788A');c.fillStyle=g;c.fillRect(0,0,W,H);
  el(820,760,120,120,'rgba(255,245,210,.8)');c.fillStyle='rgba(120,70,110,.35)';c.beginPath();c.moveTo(0,1150);c.lineTo(260,900);c.lineTo(480,1100);c.lineTo(760,850);c.lineTo(1080,1120);c.lineTo(1080,1920);c.lineTo(0,1920);c.fill();
  const b=Math.sin(t*5)*6,hd=pr(t,.7,.45);
  at(215,1090+b,.92,()=>person({fem:1,happy:1,smile:.9,shirt:'#4CB782',hair:'#5A3524',tilt:.1}));
  at(880,1080-b,.92,()=>person({happy:1,smile:.95,shirt:'#F2A33A',hair:'#1E1B22',skin:'#E5AC84',shade:'#CC8E66',tilt:-.1}));
  at(545,1150,1.12,()=>person({smile:.7*(1-hd),gap:1,sad:hd,lx:.7*hd,ly:.3*hd,blink:blink(t),hand:hd}));
  c.strokeStyle='rgba(255,255,255,.45)';c.lineWidth=3;for(const x of[360,720]){c.beginPath();c.moveTo(x,640);c.lineTo(x,1560);c.stroke()}for(const y of[947,1253]){c.beginPath();c.moveTo(0,y);c.lineTo(W,y);c.stroke()}
  if(t>.35&&t<1.65){const q=mix(1.15,1,pr(t,.35,.3));at(545,1150,q,()=>rr(-215,-250,430,480,20,null,YE,7))}
  c.fillStyle='rgba(10,12,20,.82)';c.fillRect(0,1560,W,360);el(540,1690,78,78,'#fff');el(540,1690,t>1.65&&t<1.85?54:64,t>1.65&&t<1.85?54:64,'#fff');c.beginPath();c.arc(540,1690,69,0,7);c.lineWidth=6;c.strokeStyle='#111';c.stroke();
  year('3-ЖЫЛ',['Көрші тістер','қисая бастады'],t,.4);
  const f=t>1.7?1-cl((t-1.7)/.35):0;if(f>0){c.fillStyle=`rgba(255,255,255,${f})`;c.fillRect(0,0,W,H)}}
function s3(t){ // тамақ
  c.fillStyle='#F7E3C4';c.fillRect(0,0,W,H);el(540,620,620,330,'rgba(255,255,255,.35)');
  const ph=t*2*Math.PI/.48,ch=(1-Math.cos(ph))/2,pain=pr(t,1.5,.3);
  at(540,980,1.35,()=>person({chew:ch,jaw:ch*14,cheek:16+ch*12,sad:pain,lx:.8,ly:.2,blink:Math.max(blink(t+1),pain*.45),tilt:.07+.02*Math.sin(ph/2)}));
  for(let i=0;i<3;i++){const r=((t*1.4+i/3)%1);c.globalAlpha=(1-r)*.8;c.beginPath();c.arc(745,1095,90+r*70,-.9,.9);c.lineWidth=9;c.strokeStyle=RED;c.stroke();c.globalAlpha=1}
  rr(0,1510,W,410,0,'#A8693F');rr(0,1510,W,20,0,'#C58353');
  el(540,1600,330,86,'#fff');el(540,1592,250,58,'#E9EEF4');el(480,1570,95,48,'#8A4B2D');el(480,1560,80,34,'#A65F3B');el(620,1575,66,36,'#5DAA58');el(570,1590,40,24,'#E5484D');
  const fy=1420+20*Math.sin(ph/2);ln([[900,fy+250],[850,fy]],20,'#9AA5B4');for(const d of[-24,0,24])ln([[850+d,fy],[838+d,fy-72]],9,'#9AA5B4');ln([[826,fy],[874,fy-6]],14,'#9AA5B4');
  year('5-ЖЫЛ',['Енді бір емес,','бірнеше тіс керек'],t,.4)}
function tooth(x,y,r,bad,s=1){at(x,y,s,()=>{
  c.beginPath();c.moveTo(-68,0);c.bezierCurveTo(-80,90,-66,190,-46,250);c.bezierCurveTo(-34,275,-22,255,-20,220);c.bezierCurveTo(-16,150,-8,110,0,105);c.bezierCurveTo(8,110,16,150,20,220);c.bezierCurveTo(22,255,34,275,46,250);c.bezierCurveTo(66,190,80,90,68,0);c.closePath();c.fillStyle='#EBD9B4';c.fill();
  c.beginPath();c.moveTo(-68,10);c.bezierCurveTo(-100,-50,-96,-130,-78,-158);c.bezierCurveTo(-58,-182,-34,-166,0,-150);c.bezierCurveTo(34,-166,58,-182,78,-158);c.bezierCurveTo(96,-130,100,-50,68,10);c.quadraticCurveTo(0,34,-68,10);
  const g=c.createLinearGradient(-90,0,90,0);g.addColorStop(0,'#fff');g.addColorStop(.65,'#F7FAFF');g.addColorStop(1,'#D5E0F0');c.fillStyle=g;c.fill();
  if(bad>0){c.globalAlpha=bad*.55;c.fillStyle='#FF8A85';c.fill();c.globalAlpha=1}
  c.lineWidth=5;c.strokeStyle=bad>.5?RED:'#B8C8DF';c.stroke();ln([[-52,-120],[-60,-60]],12,'rgba(255,255,255,.95)')},r)}
function s4(t){ // G_gap
  const A=T.s4,v=T.v.map(q=>q.map(z=>z-A));
  const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#0F2148');g.addColorStop(1,'#234C9C');c.fillStyle=g;c.fillRect(0,0,W,H);
  const mv=pr(t,v[1][0]+1.85,2.0),bn=pr(t,v[2][0],v[2][1]-v[2][0]+.2),bad=pr(t,v[3][0]+.3,1.2),gy=930;
  // сүйек пен қызыл иек
  const dip=bn*165,lev=bn*22;
  function prof(o,d){c.beginPath();c.moveTo(-20,gy+o+lev);c.lineTo(330,gy+o+lev);c.bezierCurveTo(430,gy+o+lev,430,gy+o+d,540,gy+o+d);c.bezierCurveTo(650,gy+o+d,650,gy+o+lev,750,gy+o+lev);c.lineTo(1100,gy+o+lev)}
  prof(62,dip+8);c.lineTo(1100,1270);c.lineTo(-20,1270);c.closePath();c.fillStyle='#E8CFA0';c.fill();
  c.save();c.clip();for(let i=0;i<150;i++){const x=(i*197)%1080,y=1000+(i*89)%270;el(x,y,5+i%7,4+i%5,'rgba(176,132,78,.32)')}c.restore();
  if(bn>0){c.save();c.setLineDash([18,14]);c.beginPath();c.moveTo(400,gy+66);c.lineTo(680,gy+66);c.lineWidth=6;c.strokeStyle=`rgba(255,216,74,${bn})`;c.stroke();c.restore()}
  const xs=[[95,20,.04],[300,62,.24],[780,-62,-.24],[985,-20,-.04]];
  xs.forEach(([x,d,r],i)=>tooth(x+d*mv,gy+(i%3?10:0)*mv,r*mv,(i==1||i==2)?bad:0));
  // қызыл иек жолағы
  c.save();prof(14,dip+4);for(const p of[[1100,gy+82+lev],[750,gy+82+lev]])c.lineTo(...p);c.bezierCurveTo(650,gy+82+lev,650,gy+82+dip,540,gy+82+dip);c.bezierCurveTo(430,gy+82+dip,430,gy+82+lev,330,gy+82+lev);c.lineTo(-20,gy+82+lev);c.closePath();c.fillStyle='#EE7F86';c.globalAlpha=.93;c.fill();c.restore();
  // бос орын
  const gk=pr(t,.35,.4)*(1-mv);if(gk>0){c.save();c.globalAlpha=gk*(.7+.3*Math.sin(t*7));c.setLineDash([20,16]);rr(455,755,170,180,46,null,YE,7);c.restore();tx('?',540,850,100,`rgba(255,216,74,${gk})`,900)}
  const ak=pr(t,v[1][0]+1.75,.3)*(1-pr(t,v[2][0]-.1,.3));if(ak>0){c.save();c.globalAlpha=ak;const q=14*Math.sin(t*9);
    for(const d of[-1,1]){const x=540+d*(215-q);ln([[x+d*70,690],[x-d*50,690]],18,YE);ln([[x-d*14,654],[x-d*50,690],[x-d*14,726]],18,YE)}c.restore()}
  const dk=pr(t,v[2][0]+.3,.3)*(1-bad);if(dk>0){c.save();c.globalAlpha=dk;const y=gy+bn*70;ln([[540,y-130],[540,y]],16,RED);ln([[508,y-32],[540,y],[572,y-32]],16,RED);c.restore()}
  // тақырып
  const L=[['Бір тістің','орны бос тұрса…'],['Көрші тістер','ығысады'],['Сүйек','жұқарады'],['Емі қиындап,','қымбаттайды'],['Кейінге','қалдырмаңыз!']];
  const ts=[.15,v[1][0]+1.85,v[2][0],v[3][0]+.2,v[4][0]];let i=0;ts.forEach((q,n)=>{if(t>=q)i=n});const k=(t-ts[i])/.35;
  at(540,400,back(k),()=>{tx(L[i][0],0,-52,92,'#fff',900);tx(L[i][1],0,56,92,YE,900)},0,cl(k*4));
  // баға бағандары
  const ck=pr(t,v[3][0]-.05,.3)*(1-pr(t,v[4][0]-.15,.2));if(ck>0){c.save();c.globalAlpha=ck;rr(120,1300,840,330,40,'rgba(255,255,255,.97)');
    ['1-жыл','3-жыл','5-жыл'].forEach((s,n)=>{const h=[50,115,200][n]*back((t-v[3][0]-.2-n*.65)/.4),x=260+n*280;if(h>0)rr(x-75,1560-h,150,h,16,[ '#4CB782','#F2A33A',RED][n]);tx(s,x,1595,40,NV)});c.restore()}
  const nk=(t-v[4][0]-.1)/.35;if(nk>0)at(540,1440,back(nk),()=>{rr(-300,-95,600,190,44,'#fff');tx('«кейін»',0,4,110,NV,900);const z=pr(t,v[4][0]+.55,.25);if(z>0)ln([[-230,40],[-230+460*z,40-80*z]],20,RED)},0,cl(nk*4));
  // субтитр
  if(t<v[3][0]-.1)sub(t<v[2][0]-.05?(t<v[1][0]+1.85?['Бір тістің орны бос тұрса,']:['көрші тістер сол жаққа','қарай ығысады']):['сүйек біртіндеп жұқарады'],(t-(t<v[2][0]-.05?(t<v[1][0]+1.85?v[1][0]:v[1][0]+1.85):v[2][0]-.05))/.25)}
function s5(t){
  const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#F4F8FF');g.addColorStop(1,'#CFE0FF');c.fillStyle=g;c.fillRect(0,0,W,H);
  el(540,560,330+8*Math.sin(t*3),330+8*Math.sin(t*3),'rgba(47,102,208,.10)');
  // толық қатар — күлкі
  at(540,560,back((t)/.45),()=>{tooth(0,-60,.04*Math.sin(t*3),0,1.15);for(const d of[-1,1])el(d*30,-126,8,11,NV);c.beginPath();c.arc(0,-112,30,.25,Math.PI-.25);c.lineWidth=9;c.lineCap='round';c.strokeStyle=NV;c.stroke();
    [[-210,-190],[215,-150],[190,120]].forEach(([x,y],i)=>{const s=26+12*Math.sin(t*5+i*2);c.beginPath();c.moveTo(x,y-s);c.quadraticCurveTo(x,y,x+s,y);c.quadraticCurveTo(x,y,x,y+s);c.quadraticCurveTo(x,y,x-s,y);c.quadraticCurveTo(x,y,x,y-s);c.fillStyle=YE;c.fill()})},0,cl(t*5));
  at(540,985,back((t-.15)/.4),()=>{tx('Консультация —',0,-62,86,NV,900);rr(-215,-2,430,140,40,YE);tx('ТЕГІН',0,72,110,'#111',900)},0,cl((t-.15)*8));
  const p=1+.025*Math.sin(t*6);
  at(540,1235,back((t-.5)/.4)*p,()=>{rr(-430,-80,860,160,80,'#1FA855');tx('WhatsApp',0,-32,40,'#fff',700);tx('8 701 333 18 05',0,28,70,'#fff',900)},0,cl((t-.5)*8));
  at(540,1405,back((t-.85)/.4),()=>{tx('33 мкр, 6 үй, «Аққу» ТК, 1-қабат',0,0,48,NV,700)},0,cl((t-.85)*8));
  at(540,1510,back((t-1.2)/.4),()=>tx('ГРАНИТ ДЕНТ',0,0,64,BL,900),0,cl((t-1.2)*8))}
function draw(t){c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;
  const S=[[0,s1],[T.s2,s2],[T.s3,s3],[T.s4,s4],[T.s5,s5]];let i=0;S.forEach((q,n)=>{if(t>=q[0])i=n});
  const lt=t-S[i][0];S[i][1](lt);
  if(i&&lt<.22){c.save();c.beginPath();const o=ez(lt/.22)*W;c.rect(o,0,W-o,H);c.clip();S[i-1][1](t-S[i-1][0]);c.restore()}}
