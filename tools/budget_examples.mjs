// Example trips for /japan-budget (B120, 7 Dec 2026): runs the real calculator in a headless browser for each
// example trip and style, and saves the totals to tools/budget_examples.json, which w86 shows as a table under the
// calculator. So the table's numbers are the calculator's own, never typed by hand.
//
// Run from the repo root after any change to w86's prices (w86 says when the saved totals are out of date):
//   python3 tools/w86_japan_budget.py; node tools/budget_examples.mjs; python3 tools/w86_japan_budget.py
// It serves public/ itself on a free local port. Flights, sights, eSIM and insurance are left out of every example.
import { createRequire } from 'module';
import http from 'http';
import fs from 'fs';
import path from 'path';
import crypto from 'crypto';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');

const ROOT = process.cwd(), PUB = path.join(ROOT, 'public');
const page0 = fs.readFileSync(path.join(PUB, 'japan-budget.html'), 'utf8');
const m = page0.match(/<!-- budget-data-hash:([0-9a-f]{16}) -->/);
if (!m) { console.error('ABORT: japan-budget.html has no budget-data-hash marker; run python3 tools/w86_japan_budget.py first'); process.exit(1); }

// Trips: a week on the classic route, the same for a family, and two weeks with Hiroshima.
// All arrive at Narita and fly home from Kansai, as most Tokyo-to-Osaka trips do.
const BASE = 'a=narita&d=kansai&es=0&ins=0&se=0';
const TRIPS = [
  { key: 'solo7', who: '1 adult', rooms: 1, route: 'Tokyo 3, Kyoto 2, Osaka 2', nights: 7, q: 'ad=1&tn=0&ch=0&in=0&rm=1&nt=3&nk=2&no=2' },
  { key: 'two7', who: '2 adults', rooms: 1, route: 'Tokyo 3, Kyoto 2, Osaka 2', nights: 7, q: 'ad=2&tn=0&ch=0&in=0&rm=1&nt=3&nk=2&no=2' },
  { key: 'fam7', who: '2 adults, 2 children (6 to 11)', rooms: 2, route: 'Tokyo 3, Kyoto 2, Osaka 2', nights: 7, q: 'ad=2&tn=0&ch=2&in=0&rm=2&nt=3&nk=2&no=2' },
  { key: 'two13', who: '2 adults', rooms: 1, route: 'Tokyo 5, Kyoto 4, Osaka 2, Hiroshima 2', nights: 13, q: 'ad=2&tn=0&ch=0&in=0&rm=1&nt=5&nk=4&no=2&nhr=2' },
];
const STYLES = [['budget', 'budget', 'budget'], ['mid', 'mid', 'mid'], ['comfort', 'upscale', 'treat']];

const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.png': 'image/png', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.webp': 'image/webp' };
const srv = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split('?')[0]);
  if (p === '/japan-budget') p = '/japan-budget.html';
  const f = path.join(PUB, path.normalize(p));
  if (!f.startsWith(PUB) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); res.end(); return; }
  res.writeHead(200, { 'Content-Type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(res);
});
await new Promise(r => srv.listen(0, '127.0.0.1', r));
const port = srv.address().port;

const b = await chromium.launch();
const out = [];
try {
  for (const t of TRIPS) {
    const row = { ...t, by: {} };
    for (const [st, hs, fs2] of STYLES) {
      const q = `${t.q}&${BASE}&hs=${hs}&fs=${fs2}&st=${st}`;
      const p = await b.newPage();
      await p.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());   // no outside calls: only the page's own data
      const errs = []; p.on('pageerror', e => errs.push(e.message));
      await p.goto(`http://127.0.0.1:${port}/japan-budget?${q}`, { waitUntil: 'load' });
      await p.waitForFunction(() => window.PS_TOT && window.PS_TOT.ppl > 0, null, { timeout: 10000 });
      const tot = await p.evaluate(() => ({ ...window.PS_TOT, way: document.getElementById('way').value, arr: document.getElementById('arr').value, dep: document.getElementById('dep').value }));
      if (errs.length) throw new Error(`${t.key}/${st}: page errors: ${errs.join(' | ')}`);
      const ppl = t.q.split('&').filter(x => /^(ad|tn|ch|in)=/.test(x)).reduce((s, x) => s + +x.split('=')[1], 0);
      if (tot.ppl !== ppl || tot.nights !== t.nights || tot.arr !== 'narita' || tot.dep !== 'kansai') throw new Error(`${t.key}/${st}: the calculator did not take the trip: ${JSON.stringify(tot)}`);
      if (!(tot.lo > 0 && tot.hi >= tot.lo)) throw new Error(`${t.key}/${st}: no total: ${JSON.stringify(tot)}`);
      row.by[st] = { lo: tot.lo, hi: tot.hi, q };
      await p.close();
    }
    if (!(row.by.budget.hi < row.by.comfort.hi)) throw new Error(`${t.key}: budget is not below comfort`);
    out.push(row);
  }
} finally { await b.close(); srv.close(); }

const d = new Date(), MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
const json = { _note: 'Written by tools/budget_examples.mjs from the calculator itself; read by tools/w86_japan_budget.py. Do not edit by hand.',
  data_hash: m[1], computed: `${d.getDate()} ${MON[d.getMonth()]} ${d.getFullYear()}`, trips: out };
fs.writeFileSync(path.join(ROOT, 'tools', 'budget_examples.json'), JSON.stringify(json, null, 1) + '\n');
for (const r of out) console.log(r.key.padEnd(6), Object.entries(r.by).map(([k, v]) => `${k} ${v.lo}-${v.hi}`).join('  '));
console.log('budget_examples.json written (data hash ' + m[1] + ')');
