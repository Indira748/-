// Жазулар + зомби силуэттері -> s/*.png (1080x1920)
const {chromium}=require('playwright'),fs=require('fs');fs.mkdirSync('s',{recursive:true});
const d='n/node_modules/@fontsource/oswald/files/oswald-';
const face=['cyrillic-ext','cyrillic','latin'].map((k,i)=>`@font-face{font-family:S;font-weight:700;src:url(data:font/woff2;base64,${fs.readFileSync(d+k+'-700-normal.woff2').toString('base64')});unicode-range:${['U+0460-052F,U+20B4','U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116','U+0000-00FF,U+2013-2014,U+2212'][i]}}`).join('');
const cap=(t,y=195,fs=92)=>`<div style="position:absolute;top:${y}px;width:1080px;text-align:center;font:700 ${fs*.8}px/1.12 S;color:#fff;text-shadow:0 3px 14px #000a">${t}</div>`;
const T={t0:cap('«МЕРЕКЕ КҮНДЕРІ<br>ЖҰМЫС ІСТЕЙСІЗДЕР МЕ?»'),t1:cap('КЛИНИКАНЫ<br>СУ БАСҚАНДА БІЗ:'),t2:cap('ЖАРЫҚ<br>СӨНГЕНДЕ:'),t3:cap('ҚҰМДЫ ДАУЫЛ<br>СОҚҚАНДА:'),t4:cap('−30 °C<br>АЯЗДА:'),t5:cap('ЗОМБИ-АПОКАЛИПСИС<br>КЕЗІНДЕ:'),t6:cap('АҚЫРЗАМАН<br>БОЛҒАНДА:'),
end:cap('МЕРЕКЕ КҮНДЕРІ ДЕ<br>ҚАБЫЛДАЙМЫЗ',800,124)+cap('ЖАЗЫЛУ ҮШІН ДИРЕКТКЕ ЖАЗЫҢЫЗ',1080,62)};
// алақан: cx,cy,масштаб,бұрылу
const hand=(x,y,s,r)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})" stroke-linecap="round" fill="none"><path d="M-22 12 L-46 -34 L-50 -62M-9 -8 L-18 -62 L-15 -98M6 -10 L8 -68 L14 -104M20 -4 L32 -54 L44 -82M22 22 L52 4 L66 -18" stroke-width="15"/><path d="M-18 8Q0 -22 22 4L20 38Q0 52 -16 38Z" stroke-width="18" fill="#000"/></g>`;
const body=(x,y,s,r,h)=>`<g transform="translate(${x} ${y}) scale(${s})"><g transform="rotate(${r})"><path d="M-46 -20Q-52 -78 -8 -84Q46 -86 50 -30Q50 4 34 26L24 58Q6 72 -14 58L-34 28Q-50 6 -46 -20Z"/></g><path d="M-24 40L-28 92Q-110 104 -128 170L-150 700H150L132 175Q112 108 30 92L24 40Z"/></g>`+h.map(([hx,hy,hs,hr,sx])=>`<path d="M${x+sx} ${y+190*s}Q${(x+sx+hx)/2+(sx>0?40:-40)} ${y+190*s+30} ${hx} ${hy+30*hs}" stroke-width="${46*s}" fill="none" stroke-linecap="round"/>`+hand(hx,hy,hs,hr)).join('');
const svg=(g,b=0)=>`<svg width="1080" height="1920" style="filter:blur(${b}px)" fill="#000" stroke="#000">${g}</svg>`;
T.zfar=svg(body(455,500,.62,-8,[])+body(735,560,.75,10,[])+body(1050,560,.7,-10,[])+body(885,600,.62,8,[]),7);
T.znear=svg(body(600,452,.95,14,[[430,440,1,-12,-120],[768,470,.95,16,120]])+body(968,650,1.05,-13,[[905,520,.95,-10,-100],[1052,560,.9,14,100]]),2.2);
T.prints=svg(hand(215,455,.95,-14)+hand(95,330,.8,18)+hand(1010,1010,.6,10),1).replace(/#000/g,'#6a0d0d');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
for(const k in T){await p.setContent(`<style>${face}body{margin:0}</style>${T[k]}`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`s/${k}.png`,omitBackground:true})}await b.close()})();
