// The "landed" signal (11 Dec 2026, B179): our ad landing pages tell us, before anything else loads, that a visitor
// arrived with a ?src= code, and when they leave, how long the page was open and whether Google Analytics had loaded.
// It answers "do our ad clicks reach the page, or leave before GA4 counts them?" (98 Google Ads clicks, 13 GA4 visits).
// GET or POST (navigator.sendBeacon) /api/landed?e=in|out&s=<src>&p=<page>&v=0|1[&ms=<open ms>&ga=0|1&sn=0|1]
// Nothing is stored and nothing identifies the visitor: one log line per call, read with Vercel's runtime logs
// (query "ps-landed"). The page script is added by tools/w177_landed_signal.py.
const PAGES = new Set(['go', 'japan-budget', 'japan', 'japan-7-day-itinerary-budget', 'japan-cherry-blossoms-2027',
  'do-i-need-a-visa-for-japan']);
const BOT = /bot|crawl|spider|slurp|lighthouse|headless|preview|facebookexternalhit|google-read-aloud|mediapartners/i;
const clean = (v, n) => String(v == null ? '' : v).toLowerCase().replace(/[^a-z0-9_-]/g, '').slice(0, n);

export default function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  const q = req.query || {};
  const e = clean(q.e, 3), s = clean(q.s, 40), p = clean(q.p, 40);
  if ((e !== 'in' && e !== 'out') || !s || !PAGES.has(p)) return res.status(204).end();
  const bot = BOT.test(String(req.headers['user-agent'] || '')) ? 1 : 0;
  let line = 'ps-landed ' + e + ' src=' + s + ' page=' + p + ' bot=' + bot;
  // v: was the page on screen when it started (0 = opened hidden, e.g. preloaded by an in-app browser); 19 Dec 2026, B395
  if (q.v === '0' || q.v === '1') line += ' v=' + q.v;
  if (e === 'out') {
    const ms = Math.max(0, Math.min(3600000, parseInt(q.ms, 10) || 0));
    line += ' ms=' + ms + ' ga=' + (q.ga === '1' ? 1 : 0);
    if (q.sn === '0' || q.sn === '1') line += ' seen=' + q.sn;
  }
  console.log(line);
  return res.status(204).end();
}
