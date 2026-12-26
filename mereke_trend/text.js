// Жазулар -> s/*.png (1080x1920)
const {chromium}=require('playwright'),fs=require('fs');fs.mkdirSync('s',{recursive:true});
const d='n/node_modules/@fontsource/oswald/files/oswald-';
const face=['cyrillic-ext','cyrillic','latin'].map((k,i)=>`@font-face{font-family:S;font-weight:700;src:url(data:font/woff2;base64,${fs.readFileSync(d+k+'-700-normal.woff2').toString('base64')});unicode-range:${['U+0460-052F,U+20B4','U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116','U+0000-00FF,U+2013-2014,U+2212'][i]}}`).join('');
const cap=(t,y=195,fs=92)=>`<div style="position:absolute;top:${y}px;width:1080px;text-align:center;font:700 ${fs*.8}px/1.12 S;color:#fff;text-shadow:0 3px 14px #000a">${t}</div>`;
const T={t0:cap('«МЕРЕКЕ КҮНДЕРІ<br>ЖҰМЫС ІСТЕЙСІЗДЕР МЕ?»'),t1:cap('КЛИНИКАНЫ<br>СУ БАСҚАНДА БІЗ:'),t2:cap('ЖАРЫҚ<br>СӨНГЕНДЕ:'),t3:cap('ҚҰМДЫ ДАУЫЛ<br>СОҚҚАНДА:'),t4:cap('−30 °C<br>АЯЗДА:'),t5:cap('ЗОМБИ-АПОКАЛИПСИС КЕЗІНДЕ:',128,86),t6:cap('АҚЫРЗАМАН<br>БОЛҒАНДА:'),
end:cap('МЕРЕКЕ КҮНДЕРІ ДЕ<br>ҚАБЫЛДАЙМЫЗ',820,124)};
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
for(const k in T){await p.setContent(`<style>${face}body{margin:0}</style>${T[k]}`);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`s/${k}.png`,omitBackground:true})}await b.close()})();
