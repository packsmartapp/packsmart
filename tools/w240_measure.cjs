// w240 helper: computed styles of every [data-hl] heading at 390, 900 and 1280 px.
// node tools/w240_measure.cjs <port> <out.json> <page> [<page> ...]
const { chromium } = require('playwright');
const fs = require('fs');
const PROPS = ['font-family', 'font-size', 'font-weight', 'font-style', 'line-height', 'letter-spacing',
  'text-transform', 'text-align', 'color', 'display', 'margin-top', 'margin-right', 'margin-bottom', 'margin-left',
  'padding-top', 'padding-right', 'padding-bottom', 'padding-left',
  'border-top-width', 'border-top-style', 'border-top-color', 'border-bottom-width', 'border-bottom-style',
  'border-bottom-color', 'border-left-width', 'border-left-style', 'border-left-color',
  'border-right-width', 'border-right-style', 'border-right-color', 'background-color', 'text-wrap', 'max-width'];
(async () => {
  const [port, out, ...pages] = process.argv.slice(2);
  const b = await chromium.launch();
  const res = {};
  for (const w of [390, 900, 1280]) {
    const ctx = await b.newContext({ viewport: { width: w, height: 900 } });
    await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
    const p = await ctx.newPage();
    for (const pg of pages) {
      await p.goto(`http://127.0.0.1:${port}/${pg}`, { waitUntil: 'load' }).catch(() => {});
      await p.waitForTimeout(150);
      const d = await p.evaluate((PROPS) => {
        const o = {};
        document.querySelectorAll('[data-hl]').forEach(e => {
          const cs = getComputedStyle(e), r = {};
          PROPS.forEach(k => { r[k] = cs.getPropertyValue(k); });
          for (const pe of ['::before', '::after']) {
            const c = getComputedStyle(e, pe).getPropertyValue('content');
            r[pe] = (c === 'none' || c === 'normal') ? 'none' : 'some';
          }
          o[e.getAttribute('data-hl')] = r;
        });
        return o;
      }, PROPS);
      (res[pg] = res[pg] || {})[w] = d;
    }
    await ctx.close();
  }
  await b.close();
  fs.writeFileSync(out, JSON.stringify(res));
})();
