const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
(async () => {
  const d = path.join(__dirname, 'build'); fs.mkdirSync(`${d}/ebook`, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 1920 } });
  await p.goto(`file://${d}/ebook.html`); await p.evaluate(() => document.fonts.ready);
  for (const s of await p.$$('section')) await s.screenshot({ path: `${d}/ebook/${await s.getAttribute('id')}.jpg`, type: 'jpeg', quality: 85 });
  const q = await b.newPage({ viewport: { width: 1200, height: 1920 }, deviceScaleFactor: 4 / 3 });
  await q.goto(`file://${d}/ebook.html`); await q.evaluate(() => document.fonts.ready);
  await (await q.$('#cover')).screenshot({ path: path.join(__dirname, 'couverture-ebook.jpg'), type: 'jpeg', quality: 92 });
  await b.close();
})();
