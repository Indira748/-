// anim.html -> build/frames/%04d.jpg (30 fps). Қолдану: node render_anim.js [ұзақтығы_сек] [тек_осы_уақыттар,...]
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const dur = parseFloat(process.argv[2] || '27.5');
  const only = process.argv[3] ? process.argv[3].split(',').map(Number) : null;
  const fps = 30;
  const dir = path.join(__dirname, only ? 'build/preview' : 'build/frames');
  fs.mkdirSync(dir, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'anim.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(800);
  const times = only || Array.from({ length: Math.round(dur * fps) }, (_, i) => i / fps);
  for (let i = 0; i < times.length; i++) {
    await page.evaluate(t => window.seek(t), times[i]);
    const name = only ? `t${times[i]}.jpg` : String(i).padStart(4, '0') + '.jpg';
    await page.screenshot({ path: path.join(dir, name), type: 'jpeg', quality: 92 });
  }
  await browser.close();
  console.log(times.length + ' кадр -> ' + dir);
})();
