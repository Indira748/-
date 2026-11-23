// Рендер: node render.js [creatives.html] -> out/<id>.png
// class="ov" бар кадрлар мөлдір фонмен сақталады (видео қабаттары үшін).
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const file = process.argv[2] || 'creatives.html';
  const outDir = process.argv[3] || 'out';
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 2400, height: 2200 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.resolve(__dirname, file));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(500);
  for (const el of await page.$$('section.frame')) {
    const id = await el.getAttribute('id');
    const transparent = await el.evaluate(e => e.classList.contains('ov'));
    const out = path.join(outDir, id + '.png');
    await el.screenshot({ path: out, omitBackground: transparent });
    console.log(out);
  }
  await browser.close();
})();
