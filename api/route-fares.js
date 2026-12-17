// Live "from" fares for the route cards on /flights (12 Dec 2026, B228, owner: "can you pull live numbers?").
// Uses Travelpayouts' flight price data (the lowest return fares travellers found in recent flight searches, cached by
// the data service), not live booking prices; the page says so. Key: Vercel env var TRAVELPAYOUTS_TOKEN (never in the
// repo), the same key api/flight-price.js uses.
// GET /api/route-fares?from=DEL  ->  { ok, from, fares: { TYO: 551, ... }, months: { TYO: '2027-03', ... }, cur: 'usd', checked }
// months (17 Dec 2026, B335): the departure month of that lowest fare, so the card can open the partner's search for
// that month ("Cheapest found in March"); left out when the data has no future departure date.
// Only the routes on the page are accepted (api/_flight_routes.js, written by tools/w190_flights_page.py), so the
// function cannot be used as an open proxy. Cached at the edge for 6 hours per departure city.
import { ROUTES } from './_flight_routes.js';

const API = 'https://api.travelpayouts.com/aviasales/v3/prices_for_dates';

async function cheapest(from, to, token) {
  const q = '?origin=' + from + '&destination=' + to + '&currency=usd&one_way=false&sorting=price&limit=1&unique=false';
  try {
    const r = await fetch(API + q, { headers: { 'X-Access-Token': token, 'Accept-Encoding': 'gzip, deflate' } });
    if (!r.ok) return null;
    const j = await r.json();
    const row = j && j.success !== false && Array.isArray(j.data) && j.data[0] ? j.data[0] : null;
    const p = row ? Math.round(+row.price) : NaN;
    if (!(Number.isFinite(p) && p > 0)) return null;
    const m = String(row.departure_at || '').slice(0, 7);
    const now = new Date().toISOString().slice(0, 7);
    return { p, m: /^\d{4}-\d{2}$/.test(m) && m >= now ? m : '' };
  } catch (e) {
    return null;
  }
}

export default async function handler(req, res) {
  const from = String(req.query.from || '').toUpperCase();
  const dests = ROUTES[from];
  if (!dests) return res.status(400).json({ ok: false, reason: 'route' });
  const token = process.env.TRAVELPAYOUTS_TOKEN;
  if (!token) return res.status(503).json({ ok: false, reason: 'not set up' });
  const got = await Promise.all(dests.map(d => cheapest(from, d, token)));
  const fares = {}, months = {};
  dests.forEach((d, i) => { if (got[i]) { fares[d] = got[i].p; if (got[i].m) months[d] = got[i].m; } });
  const n = Object.keys(fares).length;
  res.setHeader('Cache-Control', n ? 's-maxage=21600, stale-while-revalidate=86400' : 's-maxage=600');
  return res.status(200).json({ ok: n > 0, from, fares, months, cur: 'usd', checked: new Date().toISOString().slice(0, 10) });
}
