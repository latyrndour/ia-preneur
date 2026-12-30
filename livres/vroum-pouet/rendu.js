const { chromium } = require('playwright'), path = require('path');
(async () => {
  const b = await chromium.launch(), p = await b.newPage(), d = path.join(__dirname, 'build');
  const { larg } = require('./build/dims.json');
  for (const [n, w, h] of [['interieur', 8.5, 11], ['couverture', larg, 11.25]]) {
    await p.goto(`file://${d}/${n}.html`); await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path: path.join(__dirname, `${n}.pdf`), width: `${w}in`, height: `${h}in`, printBackground: true, preferCSSPageSize: true });
  }
  await b.close();
})();
