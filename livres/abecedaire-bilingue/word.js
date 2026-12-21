const { chromium } = require('playwright'), fs = require('fs'), d = __dirname + '/build';
(async () => {
  fs.mkdirSync(d + '/mots', { recursive: true });
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 1200 } });
  await p.goto(`file://${d}/dessins.html`);
  for (const s of await p.$$('div')) await s.screenshot({ path: `${d}/mots/${await s.getAttribute('id')}.jpg`, type: 'jpeg', quality: 88 });
  await b.close();
})();
