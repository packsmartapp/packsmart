#!/usr/bin/env python3
"""w206: build public/thailand-budget.html, the Thailand trip cost calculator (16 Dec 2026, B304).

Owner, 16 Dec 2026: "1 - Visa check, 2 - trip planner for Thailand", with a screenshot of the Japan trip cost
calculator banner. Japan's calculator (/japan-budget, w86) was the model, not the code: who is going, nights per area,
the reader's own hotel, food and flight figures, then the official prices (temples, national parks, island boats,
Bangkok's trains), each with its source and checked date, and a "Not priced yet" list that says how to find each
price we could not read. The prices are in tools/thailand_prices.py (from docs/research/thailand/prices-sources.md
and getting-around-sources.md); this script fails if a figure's text is no longer in its note. The banner on /thailand
(tools/budget_banner_th.py) shows the calculator's opening state; check in a browser that window.__tbTotal on a
fresh load equals thailand_prices.example_total().

The page shares the Thai look and frame with /thailand (tools/thailand_page.py: About's head, menu and footer, the
hub's CSS, the backdrop and the phone garland). Partner links only in the "Next for your trip" tiles and the tours card
(D59), labelled. Since 16 Dec 2026 (B312) "Email me my budget" (kind budget, country thailand): the state goes in the address and
api/_th_budget.js (written here) works the total out again for the email; a separate "Yes please" joins the Thailand
trip tips. Prices in baht.

Then run w75 (Packy, data-country="thailand"), w137, w200, w195, w97, w72, w175, w196, w199 and tools/check_jsonld.py.
Adds /thailand-budget to sitemap.xml once. Idempotent and asserting.
"""
import html
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
OUT = os.path.join(PUB, "thailand-budget.html")
URL = "https://www.packsmartapp.com/thailand-budget"
sys.path.insert(0, os.path.join(ROOT, "tools"))
import hero_scene  # noqa: E402
import tours_card  # noqa: E402
import tile_icons  # noqa: E402
import thailand_page as tp  # noqa: E402
import thailand_prices as P  # noqa: E402
import thailand_visa_block  # noqa: E402

W = "w206"
TITLE = "Thailand Trip Cost Calculator: Official Prices | PackSmart"
DESC = ("Add up a Thailand trip: the Grand Palace, Wat Pho, park fees, island ferries and Bangkok's trains at official prices, plus your own hotel and food.")
TR = ("https://www.tourradar.com/d/thailand?utm_source=partner-traveller-1471305&amp;utm_medium=ambassador"
      "&amp;utm_campaign=ps-thailandbudget-tours")
# (B323, 16 Dec 2026) the slim package row at the end of step 1, as on the Japan planner (budget-tours-top sends most of
# that page's tour clicks); its own campaign so the partner report shows it apart from the card lower down
TR_TOP = TR.replace("ps-thailandbudget-tours", "ps-thailandbudget-tours-top")
e = html.escape

# every figure must still be in its note
NOTES = {n: open(os.path.join(ROOT, "docs", "research", "thailand", n), encoding="utf-8").read()
         for n in ("prices-sources.md", "getting-around-sources.md")}
pr = NOTES["prices-sources.md"]
for s in P.SIGHTS:
    if s[7] not in pr:
        tp.die(W, "prices-sources.md no longer says %r (%s)" % (s[7], s[0]))
    if s[5] == "half" and ("**%d / %d**" % (s[3], s[4])) not in pr:
        tp.die(W, "prices-sources.md has no %d / %d park rate (%s)" % (s[3], s[4], s[0]))
for txt in ("Koh Samui (Nathon) **450**", "passenger) **200 baht**", "**350** for most catamaran", "**250** on the Express",
            "to Koh Tao **600** (Express 12:00: **450**)", "to Koh Tao **850**", "1,250 (bus + catamaran)",
            "go to 45 baht", "to Don Mueang 33 baht", "One-Day Pass 150 baht", "ORANGE LINE 18.- Flat rate",
            "An additional charge of 50 Baht", "Children under 120 cm are free", "children under the height of 120 cm"):
    if txt not in pr:
        tp.die(W, "prices-sources.md no longer says %r" % txt)

# (B320, 16 Dec 2026, owner: "the pricing is in Baht - for tourists that may be difficult to understand") the total and
# the per-person figure can be shown in another currency, at round rates worked out here from the European Central
# Bank's euro reference rates (read 16 December 2026, the rates of 15 December 2026); every line stays in baht, the
# price at the gate. [code, name, sign, baht per unit, round to]
ECB_DATE = "15 December 2026"
ECB = {"USD": 1.0733, "GBP": 0.83685, "AUD": 1.6661, "INR": 98.7385, "THB": 36.460}
_per = lambda c: ECB["THB"] / ECB[c]          # baht per unit of c
CUR = [["thb", "Thai baht", "\u0e3f", 1, 1],
       ["usd", "US dollars", "US$", round(_per("USD")), 1],
       ["eur", "Euros", "\u20ac", round(ECB["THB"], 1), 1],
       ["gbp", "British pounds", "\u00a3", round(_per("GBP"), 1), 1],
       ["aud", "Australian dollars", "A$", round(_per("AUD"), 1), 1],
       ["inr", "Indian rupees", "\u20b9", round(1 / round(ECB["INR"] / ECB["THB"], 1), 6), 10]]  # (B321) pesos dropped, owner: "keep it 1 line"
RATE_LINE = {"usd": "about %d baht to the US dollar" % round(_per("USD")),
             "eur": "about %.1f baht to the euro" % ECB["THB"],
             "gbp": "about %.1f baht to the pound" % _per("GBP"),
             "aud": "about %.1f baht to the Australian dollar" % _per("AUD"),
             "inr": "about \u20b9%.1f to the baht" % (ECB["INR"] / ECB["THB"])}
RATES_SRC = "European Central Bank reference rates of " + ECB_DATE

DATA = {
    "sights": [{"id": s[0], "area": s[1], "name": s[2], "a": s[3], "c": s[4], "rule": s[5], "src": s[6]} for s in P.SIGHTS],
    "ferries": [{"id": f[0], "name": f[1], "opts": [{"v": o[0], "label": o[1], "p": o[2], "src": o[3]} for o in f[2]]}
                for f in P.FERRIES],
    "arrive": [{"v": a[0], "label": a[1], "pp": a[2], "flat": a[3], "src": a[4]} for a in P.ARRIVE],
    "bts": P.BTS_PASS, "boat": P.BOAT_ORANGE, "ex": P.EXAMPLE, "checked": P.CHECKED,
    "cur": CUR, "rateLine": RATE_LINE, "ratesSrc": RATES_SRC,
}
JS_DATA = json.dumps(DATA, ensure_ascii=False).replace("</", "<\\/")

# (B312) "Email me my budget": api/_th_budget.js holds the same prices and works the total out again from the
# calculator's state in the address (?ad=2&nb=3...), so the email never carries a figure the reader typed for a price
# we set. The page's calc() and compute() below must agree: the B312 test checks window.__tbTotal against it.
MOD = os.path.join(ROOT, "api", "_th_budget.js")
MOD_JS = ("// Generated by tools/w206_thailand_budget.py from tools/thailand_prices.py. Do not edit by hand.\n"
          "// The Thailand trip cost calculator's prices and its total, for \"Email me my budget\" (B312).\n"
          "export const D = " + json.dumps(DATA, ensure_ascii=False) + ";\n" + r"""
export const AREAS = [['nb', 'Bangkok'], ['nc', 'Chiang Mai and the north'], ['na', 'the Andaman coast'], ['ng', 'the Gulf islands']];
const NUM = { ad: [1, 10], kt: [0, 8], ks: [0, 8], nb: [0, 30], nc: [0, 30], na: [0, 30], ng: [0, 30], r: [1, 10], bt: [0, 14], bo: [0, 20], h: [0, 1e6], fd: [0, 1e5], fl: [0, 1e7] };
// the address the page keeps: short keys, numbers, sight ids joined by ".", ferries as id_option
export function parse(q) {
  if (!/^[a-z]{1,3}=[a-z0-9_.]{0,200}(&[a-z]{1,3}=[a-z0-9_.]{0,200}){0,30}$/.test(String(q || ''))) return null;
  const P = Object.fromEntries(String(q).split('&').map(x => x.split('=')));
  const st = {};
  for (const k in NUM) { const v = parseInt(P[k], 10); st[k] = Math.max(NUM[k][0], Math.min(NUM[k][1], isNaN(v) ? NUM[k][0] : v)); }
  if (!('ad' in P)) return null;
  st.s = String(P.s || '').split('.').filter(id => D.sights.some(x => x.id === id));
  st.ar = D.arrive.some(x => x.v === P.ar) ? P.ar : 'none';
  st.cu = D.cur.some(c => c[0] === P.cu) ? P.cu : 'thb';
  st.f = {};
  String(P.f || '').split('.').forEach(x => { const [id, o] = x.split('_'); const fr = D.ferries.find(y => y.id === id); if (fr && fr.opts.some(y => y.v === o)) st.f[id] = o; });
  return st;
}
const fmt = n => '\u0E3F' + Math.round(n).toLocaleString('en-US');
// (B320) a baht amount in the reader's chosen currency, at the round rate on the page; '' for baht
export function conv(cu, n) {
  const c = D.cur.find(x => x[0] === cu);
  if (!c || cu === 'thb') return '';
  const v = Math.max(c[4], Math.round(n / c[3] / c[4]) * c[4]);
  return c[2] + v.toLocaleString('en-US');
}
export function rateNote(cu) { return cu && cu !== 'thb' && D.rateLine[cu] ? D.rateLine[cu] + ' (' + D.ratesSrc + '); your bank\'s rate will differ' : ''; }
// the same sums as the page's calc(); lines are [group, name, baht, source]
export function compute(st) {
  const ad = st.ad, kt = st.kt, ks = st.ks, ppl = ad + kt + ks, n = st.nb + st.nc + st.na + st.ng, L = [];
  let t = 0;
  const line = (g, name, amt, src) => { L.push([g, name, amt, src || '']); t += amt; };
  if (st.h) line('Your own figures', 'Hotel: ' + st.r + ' room' + (st.r > 1 ? 's' : '') + ' \u00D7 ' + n + ' nights', st.h * st.r * n);
  if (st.fd) line('Your own figures', 'Food: ' + ppl + ' \u00D7 ' + (n + 1) + ' days', st.fd * ppl * (n + 1));
  if (st.fl) line('Your own figures', 'Flights: ' + ppl + ' \u00D7 ' + fmt(st.fl), st.fl * ppl);
  const own = t;
  D.sights.filter(s => st.s.includes(s.id)).forEach(s => {
    let a, d;
    if (s.rule === 'u120') { a = s.a * (ad + kt); d = (ad + kt) + ' \u00D7 ' + s.a + (ks ? ', ' + ks + ' under 120 cm free' : ''); }
    else if (s.rule === 'half') { a = s.a * ad + s.c * (kt + ks); d = ad + ' \u00D7 ' + s.a + (kt + ks ? ', ' + (kt + ks) + ' child \u00D7 ' + s.c : ''); }
    else { a = s.a * ppl; d = ppl + ' \u00D7 ' + s.a; }
    line('Temples and parks', s.name + ' (' + d + ')', a, s.src + ', read ' + D.checked);
  });
  const ar = D.arrive.find(x => x.v === st.ar);
  if (ar && ar.v !== 'none') line('Getting around', ar.label + (ar.pp ? ' (' + ppl + ' \u00D7 ' + ar.pp + ')' : ' (the 50-baht charge; the meter and tolls are extra)'), ar.pp * ppl + ar.flat, ar.src);
  if (st.bt) line('Getting around', 'BTS One-Day Pass (' + ppl + ' \u00D7 ' + st.bt + ' day' + (st.bt > 1 ? 's' : '') + ' \u00D7 ' + D.bts + ')', D.bts * ppl * st.bt, 'BTS, read ' + D.checked);
  if (st.bo) line('Getting around', 'River boat, Orange Line (' + ppl + ' \u00D7 ' + st.bo + ' ride' + (st.bo > 1 ? 's' : '') + ' \u00D7 ' + D.boat + ')', D.boat * ppl * st.bo, 'Chao Phraya Express Boat, read ' + D.checked);
  D.ferries.forEach(fr => { const o = fr.opts.find(x => x.v === st.f[fr.id]); if (o) line('Island boats', fr.name + ' (' + ppl + ' \u00D7 ' + o.p + ')', o.p * ppl, o.src + ', read ' + D.checked); });
  return { ppl, n, lines: L, total: t, official: t - own };
}
""")

RULE = {"u120": "free under 120 cm", "half": "child %d", "all": "per person"}


def price_line(s):
    if s[5] == "half":
        return "%s baht &middot; child %s" % (format(s[3], ","), format(s[4], ","))
    return "%s baht &middot; %s" % (format(s[3], ","), RULE[s[5]])


def stepper(id_, label, val, lo, hi, hint=""):
    return ('<div class="tb-stp"><span class="tb-stp-l"><b>%s</b>%s</span><span class="tb-stp-c">'
            '<button type="button" data-step="%s" data-d="-1" aria-label="Fewer: %s">&minus;</button>'
            '<output id="%s" data-min="%d" data-max="%d" aria-live="polite">%d</output>'
            '<button type="button" data-step="%s" data-d="1" aria-label="More: %s">+</button></span></div>') % (
        label, ('<small>%s</small>' % hint) if hint else "", id_, e(label), id_, lo, hi, val, id_, e(label))


ex = P.EXAMPLE
who = (stepper("tbAd", "Adults", ex["ad"], 1, 10) +
       stepper("tbKt", "Children 120 cm and taller", ex["kt"], 0, 8, "Temples charge the full price") +
       stepper("tbKs", "Children under 120 cm", ex["ks"], 0, 8, "Free at the Grand Palace and Wat Pho"))
AREAS = [("bkk", "Bangkok"), ("cnx", "Chiang Mai and the north"), ("and", "Phuket, Krabi and the Andaman coast"),
         ("gulf", "Koh Samui, Koh Phangan and Koh Tao")]
nights = "".join(stepper("tbN_" + k, n, ex["n"][k], 0, 30) for k, n in AREAS)

areas_order = []
for s in P.SIGHTS:
    if s[1] not in areas_order:
        areas_order.append(s[1])
sights = ""
for a in areas_order:
    cards = "".join(
        '<label class="tb-sight"><input type="checkbox" data-sight="%s"%s><span><b>%s</b><em>%s</em></span></label>' % (
            s[0], " checked" if s[0] in ex["s"] else "", e(s[2]), price_line(s))
        for s in P.SIGHTS if s[1] == a)
    sights += '<p class="tb-area">%s</p><div class="tb-sights">%s</div>' % (e(a), cards)

arrive = "".join('<option value="%s"%s>%s</option>' % (a[0], " selected" if a[0] == ex["arr"] else "", e(a[1]))
                 for a in P.ARRIVE)
ferries = "".join(
    '<label class="tb-sel"><span>%s</span><select data-ferry="%s"><option value="">Not taking this boat</option>%s</select></label>' % (
        e(f[1]), f[0], "".join('<option value="%s"%s>%s</option>' % (o[0], " selected" if ex["f"].get(f[0]) == o[0] else "",
                                                                     e(o[1])) for o in f[2]))
    for f in P.FERRIES)
not_priced = "".join("<li><b>%s.</b> %s</li>" % (e(n), e(t)) for n, t in P.NOT_PRICED)

NEXT = [(k, ic, what, why, btn, (link.replace("src=visa_check_th", "src=budget_th") if not p else link), p)
        for k, ic, what, why, btn, link, p in thailand_visa_block.NEXT]
tiles = "".join(
    '<div class="tb-tile"%s><i aria-hidden="true">%s</i><b>%s</b><span>%s</span><a href="%s"%s>%s&nbsp;&rarr;</a>%s</div>' % (
        ' data-ps-placement="budget-th-next-%s"' % k if p else "", tile_icons.DRAW[ic], what, why, link,
        ' target="_blank" rel="nofollow noopener sponsored"' if p else "", btn, "<em>(partner link)</em>" if p else "")
    for k, ic, what, why, btn, link, p in NEXT)

CSS = """<style id="tb-css">
/* the Thailand trip cost calculator (w206): steps on the left, a temple-ticket receipt on the right (sticky on wide
   screens); on phones the steps stack and a small total pill sits bottom-left, clear of Packy. */
.tb{display:grid;grid-template-columns:minmax(0,1fr) 330px;gap:24px;align-items:start;margin-top:22px}
.tb-steps{display:flex;flex-direction:column;gap:16px;min-width:0}
.tb-pkg{display:flex;align-items:center;gap:12px;margin:14px 0 0;padding:12px 14px;border-radius:16px;background:#fffaf2;border:1.5px dashed #d9c3a5;color:#0f0f23;text-decoration:none;text-align:left}
.tb-pkg:hover{border-color:#a3242c;background:#fff}
.tb-pkgi{flex:none;width:40px;height:40px;padding:6px;box-sizing:border-box;border-radius:12px;background:#fbe9d0}.tb-pkgi svg{width:100%;height:100%;display:block}
.tb-pkgt{font-size:.88rem;line-height:1.35;min-width:0;color:#374151}.tb-pkgt b{display:block;font-size:.95rem;color:#0f0f23}.tb-pkgt small{color:#6b7280;white-space:nowrap}
.tb-step{background:#fff;border:1.5px solid #eadfcb;border-radius:18px;padding:18px 18px 16px;min-width:0}
.tb-step h2{display:flex;align-items:center;gap:10px;margin:0 0 4px;font-size:1.2rem;line-height:1.25;color:#0f0f23;padding:0}
.tb-step h2::before{display:none!important}
.tb-n{flex:none;display:inline-flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:50%;background:#a3242c;color:#fff;font-size:.95rem;font-weight:800;box-shadow:0 0 0 3px #f6d57a}
.tb-step>p{margin:0 0 12px;color:#555;font-size:.93rem;line-height:1.5}
.tb-stp{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:9px 0;border-top:1px dashed #eadfcb}
.tb-stp:first-of-type{border-top:0}
.tb-stp-l{min-width:0}.tb-stp-l b{display:block;font-size:.98rem;color:#1f2937}.tb-stp-l small{display:block;font-size:.8rem;color:#6b7280}
.tb-stp-c{flex:none;display:inline-flex;align-items:center;gap:6px}
.tb-stp-c button{width:38px;height:38px;border-radius:50%;border:1.5px solid #d9cdb4;background:#fffaf2;color:#6e1820;font:inherit;font-size:1.25rem;font-weight:700;cursor:pointer;line-height:1}
.tb-stp-c button:disabled{opacity:.35;cursor:default}
.tb-stp-c output{min-width:30px;text-align:center;font-size:1.15rem;font-weight:800;color:#0f0f23}
.tb-tot-n{margin:8px 0 0;font-size:.9rem;color:#6e1820;font-weight:700}
.tb-own{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px}
.tb-own label{display:flex;flex-direction:column;gap:5px;font-size:.88rem;font-weight:700;color:#1f2937;min-width:0}
.tb-own small{font-weight:400;color:#6b7280}
.tb-own input,.tb-sel select{font:inherit;font-size:1rem;padding:10px 12px;border:1.5px solid #d9cdb4;border-radius:12px;background:#fffdf8;width:100%;min-width:0}
.tb-baht{position:relative}.tb-baht::before{content:"\\0E3F";position:absolute;left:12px;top:50%;transform:translateY(-50%);color:#a3242c;font-weight:700}.tb-baht input{padding-left:28px}
.tb-area{margin:20px 0 8px;font-size:.75rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#a3242c}
.tb-area:first-of-type{margin-top:4px}
.tb-sights{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px}
.tb-sight{display:flex;gap:10px;align-items:flex-start;padding:11px 12px;border:1.5px solid #eadfcb;border-radius:14px;cursor:pointer;background:#fff;min-width:0}
.tb-sight:has(input:checked){border-color:#a3242c;background:#fbf0ec}
.tb-sight input{flex:none;width:20px;height:20px;margin:1px 0 0;accent-color:#a3242c}
.tb-sight b{display:block;font-size:.93rem;line-height:1.3;color:#1f2937}.tb-sight em{display:block;font-style:normal;font-size:.82rem;color:#6e1820;margin-top:2px}
.tb-sel{display:flex;flex-direction:column;gap:5px;font-size:.88rem;font-weight:700;color:#1f2937;margin-top:10px}
.tb-note{margin:10px 0 0;font-size:.82rem;color:#6b7280;line-height:1.5}
/* the receipt: a temple ticket */
.tb-rc{position:sticky;top:84px;background:#fffdf6;border:2px solid #6e1820;border-radius:18px;overflow:hidden;box-shadow:0 12px 30px rgba(110,24,32,.14)}
.tb-rc-h{background:#a3242c;color:#fff;padding:14px 18px 12px;border-bottom:4px solid #d4a017;display:flex;justify-content:space-between;align-items:baseline;gap:10px}
.tb-rc-h b{font-size:1.05rem}.tb-rc-h span{font-family:'Sarabun','Noto Sans Thai',sans-serif;color:#f6d57a;font-size:1rem}
.tb-rc-b{padding:14px 18px 4px}
.tb-rc-g{margin:10px 0 4px;font-size:.72rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#a3242c}
.tb-rc-g:first-child{margin-top:0}
.tb-ln{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 10px;padding:7px 0;border-bottom:1px dotted #e3d6bd;font-size:.88rem}
.tb-ln span{color:#1f2937;line-height:1.35}.tb-ln b{color:#0f0f23;white-space:nowrap}.tb-ln small{grid-column:1/-1;color:#7a7a7a;font-size:.74rem;line-height:1.35}
.tb-ln.tb-none b{color:#9ca3af;font-weight:500}
.tb-rc-t{margin:12px 18px 0;padding:14px 0 6px;border-top:2px dashed #6e1820;display:flex;justify-content:space-between;align-items:baseline;gap:10px}
.tb-rc-t span{font-weight:800;color:#6e1820}.tb-rc-t b{font-size:2rem;letter-spacing:-.02em;color:#a3242c}
.tb-rc-pp{margin:0 18px;font-size:.88rem;color:#4b5563}
.tb-conv{margin:8px 18px 0;font-size:.95rem;font-weight:700;color:#6e1820;line-height:1.4}.tb-conv small{display:block;font-weight:400;font-size:.76rem;color:#6b7280;margin-top:2px}
.tb-cur{display:flex;align-items:center;flex-wrap:nowrap;gap:8px;margin:10px 18px 0;font-size:.85rem;color:#4b5563}
.tb-cur-l{margin:0;flex:none;white-space:nowrap}
.tb-curs{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:1px;flex:1;min-width:0;max-width:300px;border:1.5px solid #e4cfc0;border-radius:999px;padding:3px;background:#fff;box-sizing:border-box}
.tb-curs button{font:inherit;font-weight:700;font-size:.84rem;min-width:0;min-height:36px;border:0;background:none;border-radius:999px;padding:4px 0;cursor:pointer;color:#374151;white-space:nowrap}
.tb-curs button[aria-checked=true]{background:#f6d57a;color:#0f0f23}
.tb-curs button:focus-visible{outline:2px solid #a3242c;outline-offset:1px}
.tb-rc-a{display:flex;gap:8px;padding:14px 18px 16px;flex-wrap:wrap}
.tb-rc-a button{flex:1 1 auto;white-space:nowrap;font:inherit;font-weight:700;font-size:.9rem;border-radius:12px;padding:10px 12px;cursor:pointer;border:1.5px solid #6e1820;background:#fff;color:#6e1820}
.tb-rc-a button.tb-pri{background:#a3242c;color:#fff;border-color:#a3242c}
.tb-rc-a button{display:inline-flex;align-items:center;justify-content:center;gap:8px}.tb-bi{width:18px;height:18px;flex:none}
.tb-rc-a button:first-child{flex-basis:100%}
.tb-em{padding:0 18px 16px}.tb-em label{display:block;font-weight:700;font-size:.88rem;color:#0f0f23;margin:0 0 6px}
.tb-em-r{display:flex;gap:8px}.tb-em-r input{flex:1 1 auto;min-width:0;font:inherit;font-size:16px;padding:10px 12px;border:1.5px solid #d9c9ad;border-radius:12px}
.tb-em-r button{flex:none;font:inherit;font-weight:700;font-size:.9rem;border-radius:12px;padding:10px 16px;cursor:pointer;border:1.5px solid #a3242c;background:#a3242c;color:#fff}
.tb-em-r button[disabled]{opacity:.6;cursor:wait}
.tb-em-s{margin:8px 0 0;font-size:.78rem;color:#666;line-height:1.45}.tb-em-s a{color:#1f7a6a}
.tb-em-e{margin:8px 0 0;font-size:.85rem;color:#a3242c;font-weight:700}
.tb-em-ok{margin:0;font-size:.9rem;color:#1f5f52;line-height:1.5}.tb-em-ok b{word-break:break-all}
.tb-tips{margin-top:12px;padding:12px;border:1.5px dashed #d9c9ad;border-radius:12px;background:#fffaf0}
.tb-tips p{margin:0 0 8px;font-size:.88rem;line-height:1.45;color:#333}.tb-tips label{display:block;font-size:.82rem;font-weight:700;margin:0 0 4px}
.tb-tips select{width:100%;font:inherit;font-size:16px;padding:8px 10px;border:1.5px solid #d9c9ad;border-radius:10px;margin:0 0 10px;background:#fff}
.tb-tips-b{display:flex;gap:8px;flex-wrap:wrap}.tb-tips-b button{flex:1 1 auto;font:inherit;font-weight:700;font-size:.9rem;border-radius:12px;padding:10px 12px;cursor:pointer;border:1.5px solid #6e1820;background:#fff;color:#6e1820}
.tb-tips-b button.tb-pri{background:#a3242c;color:#fff;border-color:#a3242c}
.tb-rc-f{margin:0;padding:10px 18px 14px;background:#fbf0ec;font-size:.78rem;color:#555;line-height:1.45}
.tb-np{margin-top:6px}.tb-np ul{margin:6px 0 0;padding-left:18px}.tb-np li{font-size:.92rem;line-height:1.5;margin:0 0 6px}
.tb-np li::marker{color:#a3242c}
.tb-nx{margin-top:26px}.tb-nx h2{margin-bottom:2px}
.tb-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px;margin-top:12px}
.tb-tile{display:flex;flex-direction:column;gap:5px;background:#fff;border:1.5px solid #eadfcb;border-radius:16px;padding:14px;min-width:0}
.tb-tile i{display:block;width:40px;height:40px}.tb-tile i svg{width:40px;height:40px}
.tb-tile b{font-size:.98rem;color:#0f0f23}.tb-tile span{font-size:.88rem;color:#555;line-height:1.45}
.tb-tile a{margin-top:auto;padding-top:4px;font-weight:700;color:#a3242c;text-decoration:none}.tb-tile em{font-style:normal;font-size:.75rem;color:#888}
.tb-sep{margin:0;color:#666;font-size:.88rem}
.tb-pill{display:none}
@media (max-width:900px){.tb{grid-template-columns:1fr}.tb-rc{position:static}
.tb-pill{display:flex;position:fixed;left:12px;bottom:calc(14px + env(safe-area-inset-bottom,0px));z-index:900;max-width:calc(100% - 100px);align-items:center;gap:8px;background:#a3242c;color:#fff;border-radius:999px;padding:10px 16px;font-weight:800;font-size:.95rem;text-decoration:none;box-shadow:0 6px 18px rgba(110,24,32,.35),0 0 0 3px #f6d57a;transition:opacity .2s}
.tb-pill small{font-weight:600;opacity:.9}.tb-pill.tb-off{opacity:0;pointer-events:none}}
@media (max-width:600px){.tb-step{padding:16px 14px 14px}.tb-sights{grid-template-columns:1fr}}
@media print{.nav,.footer,.th-band,.hero-blog,.tb-steps,.tb-pill,.tb-nx,.tb-em,.tb-rc-a,.tours-card,#packy-root,.th-how{display:none!important}.tb{display:block}.tb-rc{position:static;box-shadow:none}}
</style>
"""

BODY = """<!-- th-body -->
<main class="th">
<section class="hero-blog has-scene">
<h1>Thailand trip cost calculator</h1>
<p class="th-lead">Add up your trip at Thailand&rsquo;s official prices: temples, national parks, island boats and Bangkok&rsquo;s trains. Your hotel, food and flights go in as your own figures.</p>
<!--SCENE-->
</section>
<div class="th-band"><div class="th-strip" aria-hidden="true"></div><!--GARLAND--><div class="th-band-in">
<p class="th-bc"><a href="/">Home</a><span>&rsaquo;</span><a href="/thailand?src=budget_th">Thailand</a><span>&rsaquo;</span>Trip cost calculator</p>
<p class="th-name"><b>Trip cost</b><em lang="th">ค่าใช้จ่ายการเดินทาง</em></p>
<p class="th-places">Prices in Thai baht, from official pages only</p>
<div class="th-stamp" role="img" aria-label="Checked 16 December 2026"><b lang="th">ตรวจแล้ว</b><small>Checked<br>16 Dec 2026</small></div>
<nav class="th-facts" aria-label="Some official prices">
<a class="th-fact" href="#sights"><small>Grand Palace</small><span>500 baht, free under 120 cm</span></a>
<a class="th-fact" href="#sights"><small>National parks</small><span>100 to 500 baht a person</span></a>
<a class="th-fact" href="#around"><small>BTS Skytrain</small><span>One-Day Pass 150 baht</span></a>
<a class="th-fact" href="#around"><small>Koh Samui</small><span>Catamaran from Donsak 450 baht</span></a>
</nav>
</div></div>

<div class="content">
<div class="tb" id="calc">
<div class="tb-steps">
<section class="tb-step" id="who"><h2><span class="tb-n">1</span>Who&rsquo;s going</h2>
<p>Temples go by height: under 120 cm is free. National parks have a child rate; their fee list gives no age, so check at the gate.</p>
""" + who + """<a class="tb-pkg" id="tbPkg" href=""" + '"' + TR_TOP + '"' + """ target="_blank" rel="nofollow noopener sponsored" data-ps-placement="budget-th-tours-top"><span class="tb-pkgi" aria-hidden="true">""" + tile_icons.DRAW["bus"] + """</span><span class="tb-pkgt"><b>Rather book one package?</b>Compare guided multi-day Thailand tours <small>(partner link) &#8599;</small></span></a></section>
<section class="tb-step" id="nights"><h2><span class="tb-n">2</span>Where, and how many nights</h2>
<p>Your nights set the hotel and food lines below.</p>
""" + nights + """<p class="tb-tot-n" id="tbNights"></p></section>
<section class="tb-step" id="own"><h2><span class="tb-n">3</span>Your own figures</h2>
<p>Hotels, meals and flights vary too much for one price, so put in yours. Leave a box empty to leave it out.</p>
<div class="tb-own">
<label>Hotel, per room per night<small>In baht</small><span class="tb-baht"><input id="tbHotel" type="number" inputmode="numeric" min="0" step="100" placeholder="e.g. 1500"></span></label>
<label>Rooms<small>How many you book</small><input id="tbRooms" type="number" inputmode="numeric" min="1" max="10" value="1"></label>
<label>Food, per person per day<small>In baht</small><span class="tb-baht"><input id="tbFood" type="number" inputmode="numeric" min="0" step="50" placeholder="e.g. 600"></span></label>
<label>Flights, per person<small>Return, in baht</small><span class="tb-baht"><input id="tbFly" type="number" inputmode="numeric" min="0" step="500" placeholder="e.g. 18000"></span></label>
</div>
<p class="tb-note">The examples in grey are only there to show the format; they are not counted. <a href="/flights?src=budget_th" style="color:#1f7a6a;">Compare flights to Thailand</a>. <span data-ps-placement="budget-th-hotels"><a href="https://www.trip.com/hotels/list?city=359&amp;Allianceid=8011242&amp;SID=303108282&amp;trip_sub1=thailand-budget-hotels" target="_blank" rel="nofollow noopener sponsored" style="color:#1f7a6a;">See hotels in Bangkok</a> (partner link)</span>.</p>
</section>
<section class="tb-step" id="sights"><h2><span class="tb-n">4</span>Temples and national parks</h2>
<p>Tick what you plan to visit. Park fees are per person for each park entry.</p>
""" + sights + """<p class="tb-note" data-ps-placement="budget-th-daytours">Rather go with a guide? <a href="https://www.getyourguide.com/s/?q=bangkok&amp;partner_id=D7IXONS&amp;cmp=ps-thailand-budget" target="_blank" rel="nofollow noopener sponsored" style="color:#1f7a6a;">Compare Bangkok tours and day trips</a> (partner link).</p>
<p class="tb-note">Wat Arun and the Doi Suthep temple are not priced: we could not read their own pages. The Doi Suthep&ndash;Pui park fee may not apply to the temple.</p>
</section>
<section class="tb-step" id="around"><h2><span class="tb-n">5</span>Getting around</h2>
<p>Bangkok&rsquo;s trains and boats, and the boats to the Gulf islands.</p>
<label class="tb-sel"><span>From the airport</span><select id="tbArr">""" + arrive + """</select></label>
""" + stepper("tbBts", "BTS Skytrain day passes", ex["bts"], 0, 14, "150 baht a person a day") + stepper(
    "tbBoat", "Chao Phraya river boat rides", ex["boat"], 0, 20, "Orange Line, 18 baht a ride") + ferries + """
<p class="tb-note">Boat prices are per person, as printed in the operators&rsquo; 2026 timetables and fare tables; children may pay less. From 1 January 2027 Bangkok&rsquo;s train fares are planned to change to 17 to 45 baht a trip for riders who register a contactless card in the Thai Pao Tang app. The official pages don&rsquo;t say whether visitors can, so this calculator uses the normal fares.</p>
</section>
</div>

<aside class="tb-rc" id="receipt" aria-label="Your trip cost">
<div class="tb-rc-h"><b>Your Thailand trip</b><span lang="th">ใบเสร็จ</span></div>
<div class="tb-rc-b" id="tbLines" aria-live="polite"></div>
<div class="tb-rc-t"><span>Total</span><b id="tbTotal">&#3647;0</b></div>
<p class="tb-rc-pp" id="tbPP"></p>
<p class="tb-conv" id="tbConv" hidden></p>
<div class="tb-cur"><p class="tb-cur-l" id="tbCurL">Show in</p><div class="tb-curs" id="tbCur" role="radiogroup" aria-labelledby="tbCurL">""" + "".join('<button type="button" role="radio" aria-checked="false" data-cu="%s" aria-label="%s" title="%s">%s</button>' % (c[0], c[1], c[1], c[2]) for c in CUR) + """</div></div>
<div class="tb-rc-a"><button type="button" class="tb-pri" id="tbMail" aria-expanded="false" aria-controls="tbEm"><svg class="tb-bi" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>Email me my budget</button><button type="button" id="tbShare"><svg class="tb-bi" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="5" r="2.6"/><circle cx="6" cy="12" r="2.6"/><circle cx="18" cy="19" r="2.6"/><path d="m8.3 10.8 7.4-4.4M8.3 13.2l7.4 4.4"/></svg>Share with a friend</button><button type="button" id="tbReset">Start again</button></div>
<div class="tb-em" id="tbEm" hidden><form id="tbEmF" novalidate><label for="tbEmA">Your email</label><div class="tb-em-r"><input id="tbEmA" type="email" autocomplete="email" inputmode="email" placeholder="you@example.com" required><button type="submit" class="tb-pri" id="tbEmB">Send</button></div><p class="tb-em-s">One email with your total and a link that opens it again. No sign-up. <a href="/privacy-policy#packy-email-words">Privacy</a></p><p class="tb-em-e" id="tbEmE" role="alert" hidden></p></form></div>
<p class="tb-rc-f">Official prices as read on """ + P.CHECKED + """, each with its source. Prices change: check at the gate or the pier. PackSmart sells nothing on this page.</p>
</aside>
</div>

<h2 id="not-priced">Not priced yet</h2>
<div class="tb-np"><p class="th-sub">We only price what an official page states. These we could not read, so here is where to find them.</p><ul>""" + not_priced + """</ul></div>

<div class="tb-nx">
<h2 id="next">Next for your trip</h2>
<p class="tb-sep">Partner links are marked; we may earn a commission at no cost to you.</p>
<div class="tb-grid">""" + tiles + """</div>
</div>

<!--TOURS-->

<p class="th-how">Every price on this page comes from an official Thai body or the operator&rsquo;s own site, named in the total with the date we read it. Where those pages say nothing, we leave the price out. <a href="/how-we-check">How we check facts</a>. Questions? <a href="/thailand?src=budget_th#ask">Ask Packy on the Thailand hub</a>, or tap Packy below.</p>
</div>
</main>
<a class="tb-pill" id="tbPill" href="#receipt"><span id="tbPillT">&#3647;0</span><small>See my total &darr;</small></a>
"""

SCRIPT = """<!-- th-script -->
<script id="tb-js">
(function(){
var D=""" + JS_DATA + """;
var $=function(i){return document.getElementById(i)};
function ga(step,x){try{if(window.gtag)gtag('event','th_budget',Object.assign({event_category:'engagement',step:step,page_path:location.pathname},x||{}));}catch(e){}}
function esc(t){return String(t).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function fmt(n){return '\\u0E3F'+Math.round(n).toLocaleString('en-US');}
// (B320) the total in another currency, at the round rate on the page; the lines stay in baht
var SHAREI='<svg class="tb-bi" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="5" r="2.6"/><circle cx="6" cy="12" r="2.6"/><circle cx="18" cy="19" r="2.6"/><path d="m8.3 10.8 7.4-4.4M8.3 13.2l7.4 4.4"/></svg>';
var CU='thb';function cur(){return D.cur.filter(function(c){return c[0]===CU;})[0]||D.cur[0];}
function cfmt(n){var c=cur(),v=Math.max(c[4],Math.round(n/c[3]/c[4])*c[4]);return c[2]+v.toLocaleString('en-US');}
function num(id){var v=parseInt(($(id).value||'').replace(/[^0-9]/g,''),10);return isNaN(v)||v<0?0:v;}
function out(id){return parseInt($(id).textContent,10)||0;}
var AREAS=['bkk','cnx','and','gulf'],touched=false,last='';
function calc(){
  var ad=out('tbAd'),kt=out('tbKt'),ks=out('tbKs'),ppl=ad+kt+ks,n=0,t=0,L=[],g;
  AREAS.forEach(function(a){n+=out('tbN_'+a);});
  $('tbNights').textContent=n+' night'+(n===1?'':'s')+', '+(n+1)+' days in all';
  function line(grp,name,amt,src,none){if(grp!==g){L.push('<p class="tb-rc-g">'+grp+'</p>');g=grp;}
    L.push('<div class="tb-ln'+(none?' tb-none':'')+'"><span>'+esc(name)+'</span><b>'+(none?'not added':fmt(amt))+'</b>'+(src?'<small>'+esc(src)+'</small>':'')+'</div>');if(!none)t+=amt;}
  var h=num('tbHotel'),r=Math.max(1,num('tbRooms')||1),f=num('tbFood'),fl=num('tbFly');
  line('Your own figures','Hotel: '+r+' room'+(r>1?'s':'')+' \\u00D7 '+n+' nights',h*r*n,'',!h);
  line('Your own figures','Food: '+ppl+' \\u00D7 '+(n+1)+' days',f*ppl*(n+1),'',!f);
  line('Your own figures','Flights: '+ppl+(fl?' \\u00D7 '+fmt(fl):' '+(ppl>1?'people':'person')),fl*ppl,'',!fl);
  var own=t;
  document.querySelectorAll('[data-sight]:checked').forEach(function(c){
    var s=D.sights.filter(function(x){return x.id===c.getAttribute('data-sight');})[0],a,d;
    if(s.rule==='u120'){a=s.a*(ad+kt);d=(ad+kt)+' \\u00D7 '+s.a+(ks?', '+ks+' under 120 cm free':'');}
    else if(s.rule==='half'){a=s.a*ad+s.c*(kt+ks);d=ad+' \\u00D7 '+s.a+(kt+ks?', '+(kt+ks)+' child \\u00D7 '+s.c:'');}
    else{a=s.a*ppl;d=ppl+' \\u00D7 '+s.a;}
    line('Temples and parks',s.name+' ('+d+')',a,s.src+', read '+D.checked);
  });
  var ar=D.arrive.filter(function(x){return x.v===$('tbArr').value;})[0];
  if(ar&&ar.v!=='none'){line('Getting around',ar.label+(ar.pp?' ('+ppl+' \\u00D7 '+ar.pp+')':' (the 50-baht charge; the meter and tolls are extra)'),ar.pp*ppl+ar.flat,ar.src);}
  var b=out('tbBts');if(b)line('Getting around','BTS One-Day Pass ('+ppl+' \\u00D7 '+b+' day'+(b>1?'s':'')+' \\u00D7 '+D.bts+')',D.bts*ppl*b,'BTS, read '+D.checked);
  var bo=out('tbBoat');if(bo)line('Getting around','River boat, Orange Line ('+ppl+' \\u00D7 '+bo+' ride'+(bo>1?'s':'')+' \\u00D7 '+D.boat+')',D.boat*ppl*bo,'Chao Phraya Express Boat, read '+D.checked);
  document.querySelectorAll('[data-ferry]').forEach(function(sel){if(!sel.value)return;
    var fr=D.ferries.filter(function(x){return x.id===sel.getAttribute('data-ferry');})[0],o=fr.opts.filter(function(x){return x.v===sel.value;})[0];
    line('Island boats',fr.name+' ('+ppl+' \\u00D7 '+o.p+')',o.p*ppl,o.src+', read '+D.checked);});
  $('tbLines').innerHTML=L.join('');
  // (B324) the big total, the per-person line and the floating pill follow the chosen currency; the lines stay in baht
  var X=CU==='thb'?fmt:cfmt,ab=CU==='thb'?'':'\u2248 ';
  $('tbTotal').textContent=ab+X(t);$('tbPillT').textContent=ab+X(t);
  $('tbPP').textContent=ppl>1?'About '+X(t/ppl)+' a person. Official fees and fares: '+X(t-own)+'.':'Official fees and fares: '+X(t-own)+'.';
  var cv=$('tbConv');if(CU==='thb'){cv.hidden=true;}else{cv.hidden=false;cv.innerHTML='In baht: '+esc(fmt(t))+(ppl>1?', '+esc(fmt(t/ppl))+' a person':'')+'<small>At '+esc(D.rateLine[CU])+' ('+esc(D.ratesSrc)+'). You pay in baht; your bank&rsquo;s rate will differ.</small>';}
  last='My Thailand trip ('+ppl+' '+(ppl>1?'people':'person')+', '+n+' nights): '+fmt(t)+(CU!=='thb'?' (about '+cfmt(t)+')':'')+' in all, '+fmt(t-own)+' of it official fees and fares. Worked out on PackSmart: https://www.packsmartapp.com/thailand-budget';
  window.__tbTotal=t;window.__tbQ=qs();saveUrl();
  document.querySelectorAll('[data-step]').forEach(function(bt){var o=$(bt.getAttribute('data-step')),v=parseInt(o.textContent,10),d=+bt.getAttribute('data-d');
    bt.disabled=d<0?v<=+o.getAttribute('data-min'):v>=+o.getAttribute('data-max');});
}
// (B312) the trip in the address: the email's "Open your budget" link opens this exact total
var KEYS={ad:'tbAd',kt:'tbKt',ks:'tbKs',nb:'tbN_bkk',nc:'tbN_cnx',na:'tbN_and',ng:'tbN_gulf',bt:'tbBts',bo:'tbBoat'},OWN={h:'tbHotel',fd:'tbFood',fl:'tbFly'};
function qs(){var q=[];Object.keys(KEYS).forEach(function(k){q.push(k+'='+out(KEYS[k]));});
  Object.keys(OWN).forEach(function(k){var v=num(OWN[k]);if(v)q.push(k+'='+v);});q.push('r='+Math.max(1,num('tbRooms')||1));
  q.push('s='+[].map.call(document.querySelectorAll('[data-sight]:checked'),function(c){return c.getAttribute('data-sight');}).join('.'));
  q.push('ar='+$('tbArr').value);if(CU!=='thb')q.push('cu='+CU);
  q.push('f='+[].filter.call(document.querySelectorAll('[data-ferry]'),function(x){return x.value;}).map(function(x){return x.getAttribute('data-ferry')+'_'+x.value;}).join('.'));
  return q.join('&');}
var KEEPQ=(function(){var k=[];try{new URLSearchParams(location.search).forEach(function(v,n){if(/^(src|gclid|gbraid|wbraid|gad_source|gad_campaignid|fbclid|msclkid|utm_[a-z]+)$/.test(n))k.push(encodeURIComponent(n)+'='+encodeURIComponent(v));});}catch(e){}return k.length?k.join('&')+'&':'';})();
var SAVE=false;function saveUrl(){if(!SAVE)return;try{history.replaceState(null,'',location.pathname+'?'+KEEPQ+qs()+location.hash);}catch(e){}}
// (B320) the currency: from the address, else an India or Philippines ad, else the reader's last choice, else baht
(function(){var P,ok=function(v){return D.cur.some(function(c){return c[0]===v;});},v='';try{P=new URLSearchParams(location.search);v=P.get('cu')||'';
  if(!ok(v)){var src=P.get('src')||'';v=/_in($|[-_])/.test(src)?'inr':'';}}catch(e){}
  if(!ok(v)){try{v=localStorage.getItem('tbCur')||'';}catch(e){}}
  CU=ok(v)?v:'thb';curMark();})();
function curMark(){[].forEach.call($('tbCur').querySelectorAll('[data-cu]'),function(b){b.setAttribute('aria-checked',b.getAttribute('data-cu')===CU?'true':'false');b.tabIndex=b.getAttribute('data-cu')===CU?0:-1;});}
function curSet(v){CU=v;curMark();try{localStorage.setItem('tbCur',CU);}catch(e){}ga('currency',{currency:CU});SAVE=true;calc();}
$('tbCur').addEventListener('click',function(e){var b=e.target.closest('[data-cu]');if(b)curSet(b.getAttribute('data-cu'));});
$('tbCur').addEventListener('keydown',function(e){var k=e.key,L=[].slice.call(this.querySelectorAll('[data-cu]')),i=L.map(function(b){return b.getAttribute('data-cu');}).indexOf(CU);
  if(k!=='ArrowRight'&&k!=='ArrowLeft'&&k!=='ArrowDown'&&k!=='ArrowUp')return;e.preventDefault();i=(i+(k==='ArrowRight'||k==='ArrowDown'?1:L.length-1))%L.length;curSet(L[i].getAttribute('data-cu'));L[i].focus();});
(function load(){var P;try{P=new URLSearchParams(location.search);}catch(e){return;}if(!P.has('ad'))return;
  function cl(o,v){var x=parseInt(v,10);if(isNaN(x))return;$(o).textContent=Math.max(+$(o).getAttribute('data-min'),Math.min(+$(o).getAttribute('data-max'),x));}
  Object.keys(KEYS).forEach(function(k){if(P.has(k))cl(KEYS[k],P.get(k));});
  Object.keys(OWN).forEach(function(k){var v=parseInt(P.get(k),10);$(OWN[k]).value=v>0?v:'';});
  var r=parseInt(P.get('r'),10);if(r>0)$('tbRooms').value=Math.min(10,r);
  var s=String(P.get('s')||'').split('.');document.querySelectorAll('[data-sight]').forEach(function(c){c.checked=s.indexOf(c.getAttribute('data-sight'))>=0;});
  var ar=P.get('ar');if(ar&&[].some.call($('tbArr').options,function(o){return o.value===ar;}))$('tbArr').value=ar;
  var f={};String(P.get('f')||'').split('.').forEach(function(x){var p=x.split('_');if(p[1])f[p[0]]=p[1];});
  document.querySelectorAll('[data-ferry]').forEach(function(x){var v=f[x.getAttribute('data-ferry')]||'';x.value=[].some.call(x.options,function(o){return o.value===v;})?v:'';});
  SAVE=true;ga('open_link');})();
function touch(){SAVE=true;if(!touched){touched=true;ga('change');}calc();}
document.querySelectorAll('[data-step]').forEach(function(bt){bt.addEventListener('click',function(){
  var o=$(bt.getAttribute('data-step')),v=parseInt(o.textContent,10)+(+bt.getAttribute('data-d'));
  o.textContent=Math.max(+o.getAttribute('data-min'),Math.min(+o.getAttribute('data-max'),v));touch();});});
document.querySelectorAll('#calc input,#calc select').forEach(function(el){el.addEventListener(el.tagName==='SELECT'||el.type==='checkbox'?'change':'input',touch);});
// (B321) share the calculator itself, empty, so a friend works out their own trip; the phone's share sheet, else copy the link
$('tbPkg').addEventListener('click',function(){ga('tours_top');});
$('tbShare').addEventListener('click',function(){var b=this,u='https://www.packsmartapp.com/thailand-budget?src=share_th_budget',t='Thailand trip cost calculator: official fees and fares, worked out for your own trip.';
  function lab(x){b.textContent=x;setTimeout(function(){b.innerHTML=SHAREI+'Share with a friend';},2200);}
  if(navigator.share){ga('share',{via:'sheet'});navigator.share({title:'Thailand trip cost calculator',text:t,url:u}).catch(function(){});return;}
  ga('share',{via:'copy'});try{navigator.clipboard.writeText(t+' '+u).then(function(){lab('Link copied \\u2713');},function(){lab('packsmartapp.com/thailand-budget');});}catch(e){lab('packsmartapp.com/thailand-budget');}});
$('tbReset').addEventListener('click',function(){var x=D.ex;ga('reset');
  $('tbAd').textContent=x.ad;$('tbKt').textContent=x.kt;$('tbKs').textContent=x.ks;AREAS.forEach(function(a){$('tbN_'+a).textContent=x.n[a];});
  ['tbHotel','tbFood','tbFly'].forEach(function(i){$(i).value='';});$('tbRooms').value=1;
  document.querySelectorAll('[data-sight]').forEach(function(c){c.checked=x.s.indexOf(c.getAttribute('data-sight'))>=0;});
  $('tbArr').value=x.arr;$('tbBts').textContent=x.bts;$('tbBoat').textContent=x.boat;
  document.querySelectorAll('[data-ferry]').forEach(function(s){s.value=x.f[s.getAttribute('data-ferry')]||'';});calc();});
// (B312) "Email me my budget", then a separate "Yes please" to Thailand trip tips (D58)
var em=$('tbEm'),emf=$('tbEmF'),emerr=$('tbEmE'),SENT='';
function post(b){return fetch('/api/email-chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)}).then(function(r){return r.json();});}
$('tbMail').addEventListener('click',function(){em.hidden=!em.hidden;this.setAttribute('aria-expanded',String(!em.hidden));ga('email_open');
  if(!em.hidden){var a=$('tbEmA');if(a){try{var m=localStorage.getItem('packy_email')||localStorage.getItem('packyEmail');if(m&&!a.value)a.value=m;}catch(x){}a.focus();}}});
function months(){var o='<option value="">Not sure yet</option>',d=new Date(),M=['January','February','March','April','May','June','July','August','September','October','November','December'];
  for(var i=0;i<12;i++){var y=d.getFullYear(),m=d.getMonth();o+='<option value="'+y+'-'+('0'+(m+1)).slice(-2)+'">'+M[m]+' '+y+'</option>';d.setMonth(m+1,1);}return o;}
function topics(){var t=[];if(out('tbN_bkk'))t.push('bangkok');if(out('tbN_cnx'))t.push('chiang_mai');if(out('tbN_and')||out('tbN_gulf'))t.push('islands');return t;}
if(emf)emf.addEventListener('submit',function(e){e.preventDefault();var addr=$('tbEmA').value.trim(),b=$('tbEmB');emerr.hidden=true;
  if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(addr)){emerr.textContent='Please check your email address.';emerr.hidden=false;return;}
  b.disabled=true;b.textContent='Sending…';
  post({kind:'budget',country:'thailand',email:addr,q:qs(),total:window.__tbTotal}).then(function(j){b.disabled=false;b.textContent='Send';
    if(!j||!j.ok){emerr.textContent=(j&&j.error)||'Sorry, that did not work. Please try again.';emerr.hidden=false;ga('email_failed');return;}
    try{localStorage.setItem('packy_email',addr);}catch(x){}SENT=addr;ga('email_sent');try{if(window.gtag)gtag('event','budget_email',{country:'thailand'});}catch(x){}
    var TY=[];try{TY=JSON.parse(localStorage.getItem('pkTipsYes')||'[]');}catch(x){}var said=TY.indexOf('th:'+addr.toLowerCase())>=0;
    em.innerHTML='<p class="tb-em-ok">&#9989; Sent to <b>'+esc(addr)+'</b>. Check your inbox (and the spam folder, just in case).</p>'+(said?'':
      '<div class="tb-tips" id="tbTips"><p><b>Want a few Thailand tips before you go?</b> Three short emails from Packy: the arrival card and your visa check, what to wear at temples, and the number to save. Stop any time.</p>'+
      '<label for="tbMo">When do you fly?</label><select id="tbMo">'+months()+'</select>'+
      '<div class="tb-tips-b"><button type="button" class="tb-pri" id="tbYes">Yes please</button><button type="button" id="tbNo">No thanks</button></div></div>');
    if(said)return;
    $('tbNo').addEventListener('click',function(){ga('tips_no');$('tbTips').outerHTML='<p class="tb-em-ok" style="margin-top:10px">No problem. Have a great trip &#127481;&#127469;</p>';});
    $('tbYes').addEventListener('click',function(){var t=this;t.disabled=true;
      post({update:true,tips:true,from:'budget',country:'thailand',email:SENT,trip:$('tbMo').value,topics:topics()}).then(function(r){
        var box=$('tbTips');if(r&&r.ok){ga('tips_yes');try{TY.push('th:'+SENT.toLowerCase());localStorage.setItem('pkTipsYes',JSON.stringify(TY.slice(-5)));}catch(x){}
          box.outerHTML='<p class="tb-em-ok" style="margin-top:10px">Done. Your first Thailand tip arrives soon &#10003;</p>';}
        else{t.disabled=false;var p=document.createElement('p');p.className='tb-em-e';p.textContent=(r&&r.error)||'Sorry, that did not work. Please try again later.';box.appendChild(p);}},function(){t.disabled=false;});});
  },function(){b.disabled=false;b.textContent='Send';emerr.textContent='Sorry, that did not work. Please try again.';emerr.hidden=false;});});
var pill=$('tbPill'),rc=$('receipt');
if(window.IntersectionObserver){new IntersectionObserver(function(es){es.forEach(function(en){pill.classList.toggle('tb-off',en.isIntersecting);});}).observe(rc);}
document.querySelectorAll('[data-ps-placement] a[rel~="sponsored"]').forEach(function(a){a.addEventListener('click',function(){
  try{if(window.gtag)gtag('event','affiliate_interact',{placement:a.closest('[data-ps-placement]').getAttribute('data-ps-placement'),page:'thailand-budget'});}catch(e){}});});
calc();
})();
</script>
"""

LD = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebApplication","name":"Thailand trip cost calculator",'
      '"url":"%s","description":%s,"applicationCategory":"TravelApplication","operatingSystem":"Any","dateModified":"2026-12-16",'
      '"inLanguage":"en","publisher":{"@type":"Organization","name":"PackSmart","url":"https://www.packsmartapp.com/"}}</script>\n'
      '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
      '{"@type":"ListItem","position":1,"name":"Home","item":"https://www.packsmartapp.com/"},'
      '{"@type":"ListItem","position":2,"name":"Thailand","item":"https://www.packsmartapp.com/thailand"},'
      '{"@type":"ListItem","position":3,"name":"Trip cost calculator","item":"%s"}]}</script>\n') % (
    URL, json.dumps(DESC), URL)

css = tp.hub_css(W)
css = css.replace("</style>", "</style>\n" + CSS, 1)
body = tp.garland(W, BODY)
for ph in ("<!--SCENE-->", "<!--TOURS-->"):
    if body.count(ph) != 1:
        tp.die(W, "the %s placeholder was not found once" % ph)
body = tp.backdrop_html() + body
body = body.replace("<!--SCENE-->", hero_scene.scene("thai-temple"), 1)
body = body.replace("<!--TOURS-->", tours_card.card(
    "tours-thailandbudget", TR, "Thailand", "Rather pay once for the whole trip?",
    "Compare guided multi-day Thailand tours: a set route at one price. Check what each tour includes.",
    "Compare Thailand tours"), 1)
tp.no_outbound(W, body, ("www.tourradar.com", "airalo.tpx.li", "airalo.tpo.lu", "tpo.lu", "safetywing.com", "www.trip.com", "www.getyourguide.com"))
page = tp.assemble(W, TITLE, DESC, URL, LD, css, body, SCRIPT)
changed = tp.write(OUT, page)
if tp.write(MOD, MOD_JS):
    print("w206: api/_th_budget.js written")
tp.sitemap(W, URL)
# (B312) privacy policy: the Thailand calculator's email sits with the Japan one (marker th-budget-email-privacy)
PRIV = os.path.join(PUB, "privacy-policy.html")
pv = open(PRIV, encoding="utf-8").read()
if "th-budget-email-privacy" not in pv:
    a = 'Japan budget calculator to email you your budget,'
    if pv.count(a) != 1:
        tp.die(W, "privacy policy: the budget email sentence changed")
    pv = pv.replace(a, 'Japan budget calculator or our <span id="th-budget-email-privacy"></span>Thailand trip cost calculator to email you your budget,', 1)
    open(PRIV, "w", encoding="utf-8").write(pv)
    print("w206: privacy policy updated")
print("w206 done. /thailand-budget%s" % (" (written)" if changed else ""))
