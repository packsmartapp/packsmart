// w241 helper: draws one 1200x630 share card per page.
// node tools/w241_cards.cjs <port> <jobs.json>
// jobs: [{page, out, title, kicker, fallback}]  (fallback: a /images/scenes/*.svg path)
const { chromium } = require('playwright');
const fs = require('fs');
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
(async () => {
  const [port, jobsFile] = process.argv.slice(2);
  const jobs = JSON.parse(fs.readFileSync(jobsFile, 'utf8'));
  const base = `http://127.0.0.1:${port}`;
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1200, height: 800 } });
  await ctx.route(/^https?:\/\//, r => {
    const u = r.request().url();
    if (u.startsWith(base) || /fonts\.(googleapis|gstatic)\.com|images\.unsplash\.com/.test(u)) return r.continue();
    return r.abort();
  });
  const p = await ctx.newPage();
  const card = await ctx.newPage();
  await card.setViewportSize({ width: 1200, height: 630 });
  const result = {};
  for (const j of jobs) {
    await p.goto(`${base}/${j.page}`, { waitUntil: 'domcontentloaded' }).catch(() => {});
    await p.waitForTimeout(150);
    const src = await p.evaluate(() => {
      const near = e => { const r = e.getBoundingClientRect(); return r.top + scrollY < 1400; };
      const big = s => { const r = s.getBoundingClientRect(); return r.width >= 600 && r.height >= 150 && near(s) && getComputedStyle(s).position !== 'fixed'; };
      const all = [...document.querySelectorAll('svg')].filter(big);
      const svg = all.find(s => s.closest('.hero-blog,.has-scene,[class*=hero],.hm,.th-hero,.kr-hero')) || all[0];
      if (svg) { svg.setAttribute('data-ogpick', '1'); return { kind: 'svg' }; }
      for (const e of document.querySelectorAll('[class*=hero],[style*=background],img')) {
        if (!near(e)) continue;
        if (e.tagName === 'IMG') { const r = e.getBoundingClientRect(); if (r.width >= 600) return { kind: 'img', url: e.currentSrc || e.src }; continue; }
        const m = getComputedStyle(e).backgroundImage.match(/url\("?([^")]+)"?\)/);
        if (m) return { kind: 'img', url: m[1] };
      }
      return { kind: 'none' };
    });
    let art;
    if (src.kind === 'svg') {
      await p.addStyleTag({ content: '.nav,#nav,header.ps-site-header{display:none!important}*{animation:none!important;transition:none!important}' });
      const buf = await p.locator('[data-ogpick]').first().screenshot({ timeout: 8000 }).catch(() => null);
      art = buf ? `<img class="art" style="object-position:center bottom" src="data:image/png;base64,${buf.toString('base64')}" alt="">`
                : `<img class="art" src="${base}${esc(j.fallback)}" alt="">`;
    }
    else if (src.kind === 'img') art = `<img class="art" src="${esc(src.url)}" alt="">`;
    else art = `<img class="art" src="${base}${esc(j.fallback)}" alt="">`;
    const html = `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@500;700&display=block" rel="stylesheet">
<style>
*{margin:0;box-sizing:border-box}
html,body{width:1200px;height:630px;overflow:hidden;background:#0f0f23}
.art{position:absolute;inset:0;width:1200px;height:630px;object-fit:cover;display:block}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,15,35,.92) 0%,rgba(15,15,35,.78) 38%,rgba(15,15,35,.18) 72%,rgba(15,15,35,0) 100%)}
.box{position:absolute;left:64px;right:64px;top:56px;font-family:'DM Sans',sans-serif;color:#fff}
.kick{display:inline-block;font-size:22px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#0f0f23;background:#00C9A7;border-radius:99px;padding:6px 16px;margin-bottom:20px}
h1{font-size:${j.title.length > 70 ? 50 : 58}px;line-height:1.08;font-weight:700;letter-spacing:-.02em;max-width:1000px;text-wrap:balance;text-shadow:0 2px 18px rgba(0,0,0,.35);display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.foot{position:absolute;left:64px;bottom:40px;font-family:'DM Sans',sans-serif;font-weight:700;font-size:30px;color:#fff;background:rgba(15,15,35,.82);padding:10px 20px;border-radius:14px}
.foot em{font-style:normal;color:#00C9A7}
.foot span{font-weight:500;font-size:20px;color:#cfd3e0;margin-left:14px}
</style></head><body>${art}<div class="shade"></div>
<div class="box">${j.kicker ? `<div class="kick">${esc(j.kicker)}</div>` : ''}<h1>${esc(j.title)}</h1></div>
<div class="foot">Pack<em>Smart</em><span>packsmartapp.com</span></div></body></html>`;
    await card.setContent(html, { waitUntil: 'load' }).catch(() => {});
    await card.evaluate(() => document.fonts.ready);
    await card.waitForTimeout(100);
    await card.screenshot({ path: j.out, type: 'jpeg', quality: 82 });
    result[j.page] = src.kind;
  }
  await b.close();
  fs.writeFileSync(jobsFile + '.out', JSON.stringify(result));
})();
