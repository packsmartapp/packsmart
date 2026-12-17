#!/usr/bin/env python3
"""w221: build public/south-korea-budget.html, the South Korea trip cost calculator (17 Dec 2026, B347).

Owner, 17 Dec 2026: "Korea budget calculator". Built like the Thailand one (w206): who is going, nights per area, the
reader's own hotel, food and flight figures, then the official prices (the Seoul palaces, Seoul's towers, Gyeongju
and Jeju sights, the airport trains and buses, the Climate Card, the KORAIL PASS and the K-ETA), each with its source
and read date, and a "Not priced yet" list for what we could not read (KTX fares, Hallasan, Busan sights). The prices
are in tools/korea_prices.py; this script fails if a quote they stand on is no longer in its note.

Korea's fee tables go by age, so "who" is five bands (adults 19 to 64, 65 and over, 13 to 18, 7 to 12, under 7). The
palaces are free for foreign visitors 18 and under and 65 and over, and for anyone in hanbok (a tick box); when five
palace tickets cost more than the Integrated Palace Ticket, the total uses the ticket. One compute() (COMPUTE_JS) runs
on the page and in api/_kr_budget.js (written here), which works the total out again for "Email me my budget" (kind
budget, country korea, sendBudgetKr); a separate "Yes please" joins the South Korea trip tips (door budget).

The page shares the Korea look and frame with /south-korea (tools/korea_page.py). Partner links only in the "Next
for your trip" tiles, the hotels and tours lines and the tours card (D59), labelled. Prices in won; the total can be
shown in another currency at round rates from the ECB's reference rates of 16 December 2026.

Then run w75 (Packy, data-country="korea"), w137, w200, w195, w97, w72, w175, w196, w199 and tools/check_jsonld.py.
Adds /south-korea-budget to sitemap.xml once and a privacy-policy mention (kr-budget-email-privacy). Idempotent.
"""
import html
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
OUT = os.path.join(PUB, "south-korea-budget.html")
URL = "https://www.packsmartapp.com/south-korea-budget"
sys.path.insert(0, os.path.join(ROOT, "tools"))
import hero_scene  # noqa: E402
import tours_card  # noqa: E402
import tile_icons  # noqa: E402
import korea_page as kp  # noqa: E402
import korea_prices as P  # noqa: E402
import korea_visa_block  # noqa: E402

W = "w221"
TITLE = "South Korea Trip Cost Calculator: Official Prices | PackSmart"
DESC = ("Add up a South Korea trip: Seoul's palaces, N Seoul Tower, the AREX train, the Climate Card, the KORAIL PASS "
        "and Jeju sights at their official prices, plus your own hotel and food. Checked 17 December 2026.")
TR = ("https://www.tourradar.com/d/south-korea?utm_source=partner-traveller-1471305&amp;utm_medium=ambassador"
      "&amp;utm_campaign=ps-southkoreabudget-tours")
TR_TOP = TR.replace("ps-southkoreabudget-tours", "ps-southkoreabudget-tours-top")
e = html.escape

for name, quotes in P.QUOTES.items():
    note = open(os.path.join(ROOT, "docs", "research", "korea", name), encoding="utf-8").read()
    for q in quotes:
        if q not in note:
            kp.die(W, "%s no longer says %r" % (name, q))

# the total in another currency, at round rates from the European Central Bank's euro reference rates of 16 December
# 2026 (read 17 December 2026); every line stays in won, the price at the gate. [code, name, sign, won per unit, round]
ECB_DATE = "16 December 2026"
ECB = {"USD": 1.0704, "GBP": 0.83885, "AUD": 1.6723, "INR": 98.5785, "KRW": 1446.65}
_per = lambda c: ECB["KRW"] / ECB[c]          # won per unit of c
CUR = [["krw", "Korean won", "\u20a9", 1, 1],
       ["usd", "US dollars", "US$", round(_per("USD")), 1],
       ["eur", "Euros", "\u20ac", round(ECB["KRW"]), 1],
       ["gbp", "British pounds", "\u00a3", round(_per("GBP")), 1],
       ["aud", "Australian dollars", "A$", round(_per("AUD")), 1],
       ["inr", "Indian rupees", "\u20b9", round(_per("INR"), 1), 10]]
RATE_LINE = {"usd": "about %s won to the US dollar" % format(round(_per("USD")), ","),
             "eur": "about %s won to the euro" % format(round(ECB["KRW"]), ","),
             "gbp": "about %s won to the pound" % format(round(_per("GBP")), ","),
             "aud": "about %d won to the Australian dollar" % round(_per("AUD")),
             "inr": "about %.1f won to the rupee" % _per("INR")}
RATES_SRC = "European Central Bank reference rates of " + ECB_DATE

DATA = {
    "sights": [{"id": s[0], "area": s[1], "name": s[2], "p": s[3], "k": s[4], "src": s[6], "note": s[7]} for s in P.SIGHTS],
    "arrive": [{"v": a[0], "label": a[1], "p": a[2], "src": a[3], "note": a[4]} for a in P.ARRIVE],
    "climate": P.CLIMATE, "card": P.CLIMATE_CARD, "korail": P.KORAIL, "keta": P.KETA, "pass": P.PALACE_PASS,
    "ex": P.EXAMPLE, "checked": P.CHECKED, "cur": CUR, "rateLine": RATE_LINE, "ratesSrc": RATES_SRC,
}
JS_DATA = json.dumps(DATA, ensure_ascii=False).replace("</", "<\\/")

# The one sum, on the page and in the email. st: ad se te ch u (people), ns nb nj ng (nights), r h fd fl (own), s (sight
# ids), ar, cc (Climate Card days), kp (KORAIL PASS days), ke (K-ETA), hb (hanbok). all=true adds "not added" own lines.
COMPUTE_JS = r"""function compute(st, all) {
  const cnt = [st.ad, st.se, st.te, st.ch, st.u], ppl = cnt.reduce((a, b) => a + b, 0), n = st.ns + st.nb + st.nj + st.ng, L = [];
  let t = 0;
  const X = '\u00D7', W = v => '\u20A9' + Math.round(v).toLocaleString('en-US'), rd = ', read ' + D.checked;
  const line = (g, name, amt, src, none) => { L.push([g, name, amt, src || '', !!none]); if (!none) t += amt; };
  // "2 × ₩29,000, 1 × ₩23,000, 1 free" from the people in each band and that band's price
  const parts = p => { const m = {}, o = []; cnt.forEach((c, i) => { if (c) m[p[i]] = (m[p[i]] || 0) + c; });
    Object.keys(m).map(Number).sort((a, b) => b - a).forEach(v => o.push(v ? m[v] + ' ' + X + ' ' + W(v) : m[v] + ' free')); return o.join(', '); };
  const sum = p => p.reduce((a, v, i) => a + v * cnt[i], 0);
  if (st.h || all) line('Your own figures', 'Hotel: ' + st.r + ' room' + (st.r > 1 ? 's' : '') + ' ' + X + ' ' + n + ' nights', st.h * st.r * n, '', !st.h);
  if (st.fd || all) line('Your own figures', 'Food: ' + ppl + ' ' + X + ' ' + (n + 1) + ' days', st.fd * ppl * (n + 1), '', !st.fd);
  if (st.fl || all) line('Your own figures', 'Flights: ' + ppl + (st.fl ? ' ' + X + ' ' + W(st.fl) : ' ' + (ppl === 1 ? 'person' : 'people')), st.fl * ppl, '', !st.fl);
  const own = t;
  if (st.ke && st.ad) line('Before you fly', 'K-ETA (' + st.ad + ' ' + X + ' ' + W(D.keta) + '; under 18 and 65 and over exempt; plus a 3% payment fee)', D.keta * st.ad, 'Ministry of Justice K-ETA site' + rd + '; only if your passport needs one');
  // the Secret Garden needs the Changdeokgung palace ticket too
  const want = new Set(st.s); if (want.has('huwon')) want.add('cdg');
  const sel = D.sights.filter(s => want.has(s.id)), pal = sel.filter(s => s.k === 'palace');
  const free = st.se + st.te + st.ch + st.u, ft = free ? ', ' + free + ' free' : '', ksrc = 'Korea Heritage Service' + rd;
  if (pal.length && st.hb) line('Palaces', 'In hanbok: ' + pal.map(s => s.name).join(', ') + ' (free for everyone in hanbok)', 0, ksrc);
  else if (pal.length) {
    const one = pal.reduce((a, s) => a + s.p[0], 0);
    if (one > D.pass) line('Palaces', 'Integrated Palace Ticket (' + st.ad + ' ' + X + ' ' + W(D.pass) + ft + '); single tickets would be ' + W(one) + ' each', D.pass * st.ad, ksrc + '; valid 6 months, one entry per site');
    else pal.forEach(s => line('Palaces', s.name + ' (' + (st.ad ? st.ad + ' ' + X + ' ' + W(s.p[0]) : '') + (st.ad && free ? ', ' : '') + (free ? free + ' free' : '') + ')', s.p[0] * st.ad, ksrc));
  }
  sel.filter(s => s.k !== 'palace').forEach(s => line(s.k === 'garden' ? 'Palaces' : 'Sights', s.name + ' (' + (sum(s.p) || !ppl ? parts(s.p) : 'free') + ')', sum(s.p), s.src + rd + (s.note ? '; ' + s.note : '')));
  const ar = D.arrive.find(x => x.v === st.ar);
  if (ar && ar.v !== 'none') line('Getting around', ar.label + ' (' + parts(ar.p) + ')', sum(ar.p), ar.src + (ar.note ? '; ' + ar.note : ''));
  const cc = D.climate.find(x => x[0] === st.cc), riders = st.ad + st.se + st.te + st.ch;
  if (cc && riders) line('Getting around', 'Climate Card, ' + cc[0] + '-day pass and the card (' + riders + ' ' + X + ' (' + W(cc[1]) + ' + ' + W(D.card) + '))', (cc[1] + D.card) * riders, 'Seoul city' + rd + '; Seoul subways and city buses; under 6 ride free');
  const kr = D.korail.find(x => x[0] === st.kp), big = st.ad + st.se + st.te;
  if (kr && (big || st.ch)) line('Getting around', 'KORAIL PASS, ' + kr[0] + '-day Select (' + [big ? big + ' ' + X + ' ' + W(kr[1]) : '', st.ch ? st.ch + ' child ' + X + ' ' + W(kr[2]) : '', st.u ? st.u + ' under 7 free' : ''].filter(Boolean).join(', ') + ')', kr[1] * big + kr[2] * st.ch, 'KORAIL' + rd + '; one child under 6 free per adult, a 6-year-old pays the child price');
  return { ppl, n, lines: L, total: t, official: t - own };
}"""

MOD = os.path.join(ROOT, "api", "_kr_budget.js")
MOD_JS = ("// Generated by tools/w221_korea_budget.py from tools/korea_prices.py. Do not edit by hand.\n"
          "// The South Korea trip cost calculator's prices and its total, for \"Email me my budget\" (B347).\n"
          "export const D = " + json.dumps(DATA, ensure_ascii=False) + ";\n" + r"""
export const AREAS = [['ns', 'Seoul'], ['nb', 'Busan'], ['ng', 'Gyeongju'], ['nj', 'Jeju']];
const NUM = { ad: [0, 10], se: [0, 10], te: [0, 8], ch: [0, 8], u: [0, 8], ns: [0, 30], nb: [0, 30], ng: [0, 30], nj: [0, 30], r: [1, 10], cc: [0, 7], kp: [0, 5], ke: [0, 1], hb: [0, 1], h: [0, 1e8], fd: [0, 1e7], fl: [0, 1e9] };
// the address the page keeps: short keys, numbers, sight ids joined by "."
export function parse(q) {
  if (!/^[a-z]{1,3}=[a-z0-9_.]{0,200}(&[a-z]{1,3}=[a-z0-9_.]{0,200}){0,30}$/.test(String(q || ''))) return null;
  const P = Object.fromEntries(String(q).split('&').map(x => x.split('=')));
  if (!('ad' in P)) return null;
  const st = {};
  for (const k in NUM) { const v = parseInt(P[k], 10); st[k] = Math.max(NUM[k][0], Math.min(NUM[k][1], isNaN(v) ? NUM[k][0] : v)); }
  st.s = String(P.s || '').split('.').filter(id => D.sights.some(x => x.id === id));
  st.ar = D.arrive.some(x => x.v === P.ar) ? P.ar : 'none';
  st.cu = D.cur.some(c => c[0] === P.cu) ? P.cu : 'krw';
  return st;
}
// a won amount in the reader's chosen currency, at the round rate on the page; '' for won
export function conv(cu, n) {
  const c = D.cur.find(x => x[0] === cu);
  if (!c || cu === 'krw') return '';
  const v = Math.max(c[4], Math.round(n / c[3] / c[4]) * c[4]);
  return c[2] + v.toLocaleString('en-US');
}
export function rateNote(cu) { return cu && cu !== 'krw' && D.rateLine[cu] ? D.rateLine[cu] + ' (' + D.ratesSrc + '); your bank\'s rate will differ' : ''; }
// the same sum as the page; lines are [group, name, won, source, not-added]
export """ + COMPUTE_JS + "\n")


def stepper(id_, label, val, lo, hi, hint=""):
    return ('<div class="kb-stp"><span class="kb-stp-l"><b>%s</b>%s</span><span class="kb-stp-c">'
            '<button type="button" data-step="%s" data-d="-1" aria-label="Fewer: %s">&minus;</button>'
            '<output id="%s" data-min="%d" data-max="%d" aria-live="polite">%d</output>'
            '<button type="button" data-step="%s" data-d="1" aria-label="More: %s">+</button></span></div>') % (
        label, ('<small>%s</small>' % hint) if hint else "", id_, e(label), id_, lo, hi, val, id_, e(label))


ex = P.EXAMPLE
who = (stepper("kbAd", "Adults, 19 to 64", ex["ad"], 0, 10, "Pay at the palaces") +
       stepper("kbSe", "65 and over", ex["se"], 0, 10, "Free at the palaces") +
       stepper("kbTe", "Teens, 13 to 18", ex["te"], 0, 8, "Free at the palaces") +
       stepper("kbCh", "Children, 7 to 12", ex["ch"], 0, 8, "Child prices") +
       stepper("kbU", "Under 7", ex["u7"], 0, 8))
AREAS = [("ns", "Seoul"), ("nb", "Busan"), ("ng", "Gyeongju"), ("nj", "Jeju")]
EXN = {"ns": ex["n"]["sel"], "nb": ex["n"]["bus"], "ng": ex["n"]["gj"], "nj": ex["n"]["jeju"]}
nights = "".join(stepper("kbN_" + k, n, EXN[k], 0, 30) for k, n in AREAS)

areas_order = []
for s in P.SIGHTS:
    if s[1] not in areas_order:
        areas_order.append(s[1])
sights = ""
for a in areas_order:
    cards = "".join(
        '<label class="kb-sight"><input type="checkbox" data-sight="%s"%s><span><b>%s</b><em>%s</em></span></label>' % (
            s[0], " checked" if s[0] in ex["s"] else "", e(s[2]), s[5])
        for s in P.SIGHTS if s[1] == a)
    sights += '<p class="kb-area">%s</p><div class="kb-sights">%s</div>' % (e(a), cards)

arrive = "".join('<option value="%s"%s>%s</option>' % (a[0], " selected" if a[0] == ex["arr"] else "", e(a[1]))
                 for a in P.ARRIVE)
climate = '<option value="0">Not buying one</option>' + "".join(
    '<option value="%d"%s>%d-day pass (%s won)</option>' % (d, " selected" if d == ex["cc"] else "", d, format(p, ","))
    for d, p in P.CLIMATE)
korail = '<option value="0">Not buying one</option>' + "".join(
    '<option value="%d"%s>%d-day Select (%s won, child %s)</option>' % (d, " selected" if d == ex["kp"] else "", d, format(a, ","), format(c, ","))
    for d, a, c in P.KORAIL)
not_priced = "".join("<li><b>%s.</b> %s</li>" % (e(n), e(t)) for n, t in P.NOT_PRICED)

NEXT = [(k, ic, what, why, btn, (link.replace("src=visa_check_kr", "src=budget_kr") if not p else link), p)
        for k, ic, what, why, btn, link, p in korea_visa_block.NEXT]
tiles = "".join(
    '<div class="kb-tile"%s><i aria-hidden="true">%s</i><b>%s</b><span>%s</span><a href="%s"%s>%s&nbsp;&rarr;</a>%s</div>' % (
        ' data-ps-placement="budget-kr-next-%s"' % k if p else "", tile_icons.DRAW[ic], what, why, link,
        ' target="_blank" rel="nofollow noopener sponsored"' if p else "", btn, "<em>(partner link)</em>" if p else "")
    for k, ic, what, why, btn, link, p in NEXT)

CSS = open(os.path.join(ROOT, "tools", "korea_budget.css"), encoding="utf-8").read()

BODY = """<!-- kr-body -->
<main class="kr">
<section class="hero-blog has-scene">
<h1>South Korea trip cost calculator</h1>
<p class="kr-lead">Add up your trip at South Korea&rsquo;s official prices: Seoul&rsquo;s palaces and towers, Gyeongju and Jeju sights, the airport train and the rail and subway passes. Your hotel, food and flights go in as your own figures.</p>
<!--SCENE-->
</section>
<div class="kr-band"><div class="kr-strip" aria-hidden="true"></div><!--GARLAND--><div class="kr-band-in">
<p class="kr-bc"><a href="/">Home</a><span>&rsaquo;</span><a href="/south-korea?src=budget_kr">South Korea</a><span>&rsaquo;</span>Trip cost calculator</p>
<p class="kr-name"><b>Trip cost</b><em lang="ko">여행 경비</em></p>
<p class="kr-places">Prices in Korean won, from official pages only</p>
<div class="kr-stamp" role="img" aria-label="Checked 17 December 2026"><b lang="ko">확인</b><small>Checked<br>17 Dec 2026</small></div>
<nav class="kr-facts" aria-label="Some official prices">
<a class="kr-fact" href="#sights"><small>Gyeongbokgung</small><span>3,000 won, free under 19 and in hanbok</span></a>
<a class="kr-fact" href="#sights"><small>Five palaces</small><span>One ticket, 6,000 won</span></a>
<a class="kr-fact" href="#around"><small>AREX Express</small><span>Incheon to Seoul Station 13,000 won</span></a>
<a class="kr-fact" href="#around"><small>Climate Card</small><span>Seoul pass from 5,000 won a day</span></a>
</nav>
</div></div>

<div class="content">
<div class="kb" id="calc">
<div class="kb-steps">
<section class="kb-step" id="who"><h2><span class="kb-n">1</span>Who&rsquo;s going</h2>
<p>Korea&rsquo;s prices go by age. At the palaces only adults 19 to 64 pay; younger and older foreign visitors go free.</p>
""" + who + """<a class="kb-pkg" id="kbPkg" href=""" + '"' + TR_TOP + '"' + """ target="_blank" rel="nofollow noopener sponsored" data-ps-placement="budget-kr-tours-top"><span class="kb-pkgi" aria-hidden="true">""" + tile_icons.DRAW["bus"] + """</span><span class="kb-pkgt"><b>Rather book one package?</b>Compare guided multi-day South Korea tours <small>(partner link) &#8599;</small></span></a></section>
<section class="kb-step" id="nights"><h2><span class="kb-n">2</span>Where, and how many nights</h2>
<p>Your nights set the hotel and food lines below.</p>
""" + nights + """<p class="kb-tot-n" id="kbNights"></p></section>
<section class="kb-step" id="own"><h2><span class="kb-n">3</span>Your own figures</h2>
<p>Hotels, meals and flights vary too much for one price, so put in yours. Leave a box empty to leave it out.</p>
<div class="kb-own">
<label>Hotel, per room per night<small>In won</small><span class="kb-won"><input id="kbHotel" type="number" inputmode="numeric" min="0" step="10000" placeholder="e.g. 120000"></span></label>
<label>Rooms<small>How many you book</small><input id="kbRooms" type="number" inputmode="numeric" min="1" max="10" value="1"></label>
<label>Food, per person per day<small>In won</small><span class="kb-won"><input id="kbFood" type="number" inputmode="numeric" min="0" step="5000" placeholder="e.g. 50000"></span></label>
<label>Flights, per person<small>Return, in won</small><span class="kb-won"><input id="kbFly" type="number" inputmode="numeric" min="0" step="10000" placeholder="e.g. 900000"></span></label>
</div>
<p class="kb-note">The examples in grey are only there to show the format; they are not counted. <a href="/flights?src=budget_kr" style="color:#1f7a6a;">Compare flights to South Korea</a>. <span data-ps-placement="budget-kr-hotels"><a href="https://www.trip.com/t/bpTM4unn6U2" target="_blank" rel="nofollow noopener sponsored" style="color:#1f7a6a;">See hotels in Seoul</a> (partner link)</span>.</p>
</section>
<section class="kb-step" id="sights"><h2><span class="kb-n">4</span>Palaces and sights</h2>
<p>Tick what you plan to visit. Pick five palace sites and the total uses the Integrated Palace Ticket, which is cheaper.</p>
<label class="kb-hb"><input type="checkbox" id="kbHanbok"><span><b>We&rsquo;ll wear hanbok to the palaces</b><em>Anyone in hanbok gets in free, Korean or foreign (Korea Heritage Service). Not the Secret Garden tour.</em></span></label>
""" + sights + """<p class="kb-note" data-ps-placement="budget-kr-daytours">Rather go with a guide? <a href="https://www.getyourguide.com/s/?q=seoul&amp;partner_id=D7IXONS&amp;cmp=ps-south-korea-budget" target="_blank" rel="nofollow noopener sponsored" style="color:#1f7a6a;">Compare Seoul tours and day trips</a> (partner link).</p>
<p class="kb-note">The palaces close one day a week: Changdeokgung, Deoksugung and Changgyeonggung on Mondays, Gyeongbokgung and Jongmyo on Tuesdays. Wednesday is Culture Day, free at most palaces but not Gyeongbokgung or the Secret Garden. The Secret Garden is a guided tour with limited places and needs the Changdeokgung ticket too, so the total adds it. N Seoul Tower and the cable car give no ages for their child price; Jeju&rsquo;s fee tables start at 7. Where a table gives no price for a child, we count them at the nearest price it does give, never as free. News reports mention a palace fee rise in 2027; the palace site does not show one yet.</p>
</section>
<section class="kb-step" id="around"><h2><span class="kb-n">5</span>Getting around</h2>
<p>From the airport, around Seoul and across the country, plus the K-ETA if your passport needs one.</p>
<label class="kb-sel"><span>From Incheon Airport</span><select id="kbArr">""" + arrive + """</select></label>
<label class="kb-sel"><span>Climate Card, Seoul subways and buses</span><select id="kbCc">""" + climate + """</select></label>
<label class="kb-sel"><span>KORAIL PASS, for the KTX between cities</span><select id="kbKp">""" + korail + """</select></label>
<label class="kb-hb"><input type="checkbox" id="kbKeta"><span><b>Add the K-ETA</b><em>10,000 won for each adult 19 to 64, if your passport needs one. Many passports are exempt until 31 December 2027: <a href="/south-korea?src=budget_kr#visa" style="color:#1f7a6a;">check yours</a>.</em></span></label>
<p class="kb-note">The Climate Card counts everyone 7 and over plus the 3,000 won card each; it covers Seoul&rsquo;s subways and city buses, not airport buses, and you can ride to Incheon Airport on it but not board there. The KORAIL PASS is for foreign visitors; a 6-year-old pays the child price.</p>
</section>
</div>

<aside class="kb-rc" id="receipt" aria-label="Your trip cost">
<div class="kb-rc-h"><b>Your South Korea trip</b><span lang="ko">영수증</span></div>
<div class="kb-rc-b" id="kbLines" aria-live="polite"></div>
<div class="kb-rc-t"><span>Total</span><b id="kbTotal">&#8361;0</b></div>
<p class="kb-rc-pp" id="kbPP"></p>
<p class="kb-conv" id="kbConv" hidden></p>
<div class="kb-cur"><p class="kb-cur-l" id="kbCurL">Show in</p><div class="kb-curs" id="kbCur" role="radiogroup" aria-labelledby="kbCurL">""" + "".join('<button type="button" role="radio" aria-checked="false" data-cu="%s" aria-label="%s" title="%s">%s</button>' % (c[0], c[1], c[1], c[2]) for c in CUR) + """</div></div>
<div class="kb-rc-a"><button type="button" class="kb-pri" id="kbMail" aria-expanded="false" aria-controls="kbEm"><svg class="kb-bi" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>Email me my budget</button><button type="button" id="kbShare"><svg class="kb-bi" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="5" r="2.6"/><circle cx="6" cy="12" r="2.6"/><circle cx="18" cy="19" r="2.6"/><path d="m8.3 10.8 7.4-4.4M8.3 13.2l7.4 4.4"/></svg>Share with a friend</button><button type="button" id="kbReset">Start again</button></div>
<div class="kb-em" id="kbEm" hidden><form id="kbEmF" novalidate><label for="kbEmA">Your email</label><div class="kb-em-r"><input id="kbEmA" type="email" autocomplete="email" inputmode="email" placeholder="you@example.com" required><button type="submit" class="kb-pri" id="kbEmB">Send</button></div><p class="kb-em-s">One email with your total and a link that opens it again. No sign-up. <a href="/privacy-policy#packy-email-words">Privacy</a></p><p class="kb-em-e" id="kbEmE" role="alert" hidden></p></form></div>
<p class="kb-rc-f">Official prices as read on """ + P.CHECKED + """, each with its source. Prices change: check at the gate or the station. PackSmart sells nothing on this page.</p>
</aside>
</div>

<h2 id="not-priced">Not priced yet</h2>
<div class="kb-np"><p class="kr-sub">We only price what an official page states. These we could not read, so here is where to find them.</p><ul>""" + not_priced + """</ul></div>

<div class="kb-nx">
<h2 id="next">Next for your trip</h2>
<p class="kb-sep">Partner links are marked; we may earn a commission at no cost to you.</p>
<div class="kb-grid">""" + tiles + """</div>
</div>

<!--TOURS-->

<p class="kr-how">Every price on this page comes from an official Korean body or the operator&rsquo;s own site, named in the total with the date we read it. Where those pages say nothing, we leave the price out. <a href="/how-we-check">How we check facts</a>. Questions? <a href="/south-korea?src=budget_kr#ask">Ask Packy on the South Korea hub</a>, or tap Packy below.</p>
</div>
</main>
<a class="kb-pill" id="kbPill" href="#receipt"><span id="kbPillT">&#8361;0</span><small>See my total &darr;</small></a>
"""

SCRIPT = """<!-- kr-script -->
<script id="kb-js">
(function(){
var D=""" + JS_DATA + """;
var $=function(i){return document.getElementById(i)};
""" + COMPUTE_JS + """
function ga(step,x){try{if(window.gtag)gtag('event','kr_budget',Object.assign({event_category:'engagement',step:step,page_path:location.pathname},x||{}));}catch(e){}}
function esc(t){return String(t).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function fmt(n){return '\\u20A9'+Math.round(n).toLocaleString('en-US');}
var SHAREI='<svg class="kb-bi" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="5" r="2.6"/><circle cx="6" cy="12" r="2.6"/><circle cx="18" cy="19" r="2.6"/><path d="m8.3 10.8 7.4-4.4M8.3 13.2l7.4 4.4"/></svg>';
var CU='krw';function cur(){return D.cur.filter(function(c){return c[0]===CU;})[0]||D.cur[0];}
function cfmt(n){var c=cur(),v=Math.max(c[4],Math.round(n/c[3]/c[4])*c[4]);return c[2]+v.toLocaleString('en-US');}
function num(id){var v=parseInt(($(id).value||'').replace(/[^0-9]/g,''),10);return isNaN(v)||v<0?0:v;}
function out(id){return parseInt($(id).textContent,10)||0;}
var touched=false,last='';
function state(){return {ad:out('kbAd'),se:out('kbSe'),te:out('kbTe'),ch:out('kbCh'),u:out('kbU'),ns:out('kbN_ns'),nb:out('kbN_nb'),ng:out('kbN_ng'),nj:out('kbN_nj'),
  r:Math.max(1,num('kbRooms')||1),h:num('kbHotel'),fd:num('kbFood'),fl:num('kbFly'),
  s:[].map.call(document.querySelectorAll('[data-sight]:checked'),function(c){return c.getAttribute('data-sight');}),
  ar:$('kbArr').value,cc:+$('kbCc').value,kp:+$('kbKp').value,ke:$('kbKeta').checked?1:0,hb:$('kbHanbok').checked?1:0};}
function calc(){
  var st=state(),R=compute(st,true),t=R.total,own=R.total-R.official,ppl=R.ppl,n=R.n,g,L=[];
  $('kbNights').textContent=n+' night'+(n===1?'':'s')+', '+(n+1)+' days in all';
  R.lines.forEach(function(l){if(l[0]!==g){L.push('<p class="kb-rc-g">'+esc(l[0])+'</p>');g=l[0];}
    L.push('<div class="kb-ln'+(l[4]?' kb-none':'')+'"><span>'+esc(l[1])+'</span><b>'+(l[4]?'not added':fmt(l[2]))+'</b>'+(l[3]?'<small>'+esc(l[3])+'</small>':'')+'</div>');});
  $('kbLines').innerHTML=L.join('');
  var X=CU==='krw'?fmt:cfmt,ab=CU==='krw'?'':'\\u2248 ';
  $('kbTotal').textContent=ab+X(t);$('kbPillT').textContent=ab+X(t);
  $('kbPP').textContent=ppl>1?'About '+X(t/ppl)+' a person. Official fees and fares: '+X(t-own)+'.':'Official fees and fares: '+X(t-own)+'.';
  var cv=$('kbConv');if(CU==='krw'){cv.hidden=true;}else{cv.hidden=false;cv.innerHTML='In won: '+esc(fmt(t))+(ppl>1?', '+esc(fmt(t/ppl))+' a person':'')+'<small>At '+esc(D.rateLine[CU])+' ('+esc(D.ratesSrc)+'). You pay in won; your bank&rsquo;s rate will differ.</small>';}
  window.__kbTotal=t;window.__kbOfficial=R.official;window.__kbQ=qs();saveUrl();
  document.querySelectorAll('[data-step]').forEach(function(bt){var o=$(bt.getAttribute('data-step')),v=parseInt(o.textContent,10),d=+bt.getAttribute('data-d');
    bt.disabled=d<0?v<=+o.getAttribute('data-min'):v>=+o.getAttribute('data-max');});
}
// the trip in the address: the email's "Open your budget" link opens this exact total
var KEYS={ad:'kbAd',se:'kbSe',te:'kbTe',ch:'kbCh',u:'kbU',ns:'kbN_ns',nb:'kbN_nb',ng:'kbN_ng',nj:'kbN_nj'},OWN={h:'kbHotel',fd:'kbFood',fl:'kbFly'},SELS={ar:'kbArr',cc:'kbCc',kp:'kbKp'},TICKS={ke:'kbKeta',hb:'kbHanbok'};
function qs(){var q=[];Object.keys(KEYS).forEach(function(k){q.push(k+'='+out(KEYS[k]));});
  Object.keys(OWN).forEach(function(k){var v=num(OWN[k]);if(v)q.push(k+'='+v);});q.push('r='+Math.max(1,num('kbRooms')||1));
  q.push('s='+[].map.call(document.querySelectorAll('[data-sight]:checked'),function(c){return c.getAttribute('data-sight');}).join('.'));
  Object.keys(SELS).forEach(function(k){q.push(k+'='+$(SELS[k]).value);});
  Object.keys(TICKS).forEach(function(k){if($(TICKS[k]).checked)q.push(k+'=1');});
  if(CU!=='krw')q.push('cu='+CU);
  return q.join('&');}
var KEEPQ=(function(){var k=[];try{new URLSearchParams(location.search).forEach(function(v,n){if(/^(src|gclid|gbraid|wbraid|gad_source|gad_campaignid|fbclid|msclkid|utm_[a-z]+)$/.test(n))k.push(encodeURIComponent(n)+'='+encodeURIComponent(v));});}catch(e){}return k.length?k.join('&')+'&':'';})();
var SAVE=false;function saveUrl(){if(!SAVE)return;try{history.replaceState(null,'',location.pathname+'?'+KEEPQ+qs()+location.hash);}catch(e){}}
// the currency: from the address, else an India ad, else the reader's last choice, else won
(function(){var P,ok=function(v){return D.cur.some(function(c){return c[0]===v;});},v='';try{P=new URLSearchParams(location.search);v=P.get('cu')||'';
  if(!ok(v)){var src=P.get('src')||'';v=/_in($|[-_])/.test(src)?'inr':'';}}catch(e){}
  if(!ok(v)){try{v=localStorage.getItem('kbCur')||'';}catch(e){}}
  CU=ok(v)?v:'krw';curMark();})();
function curMark(){[].forEach.call($('kbCur').querySelectorAll('[data-cu]'),function(b){b.setAttribute('aria-checked',b.getAttribute('data-cu')===CU?'true':'false');b.tabIndex=b.getAttribute('data-cu')===CU?0:-1;});}
function curSet(v){CU=v;curMark();try{localStorage.setItem('kbCur',CU);}catch(e){}ga('currency',{currency:CU});SAVE=true;calc();}
$('kbCur').addEventListener('click',function(e){var b=e.target.closest('[data-cu]');if(b)curSet(b.getAttribute('data-cu'));});
$('kbCur').addEventListener('keydown',function(e){var k=e.key,L=[].slice.call(this.querySelectorAll('[data-cu]')),i=L.map(function(b){return b.getAttribute('data-cu');}).indexOf(CU);
  if(k!=='ArrowRight'&&k!=='ArrowLeft'&&k!=='ArrowDown'&&k!=='ArrowUp')return;e.preventDefault();i=(i+(k==='ArrowRight'||k==='ArrowDown'?1:L.length-1))%L.length;curSet(L[i].getAttribute('data-cu'));L[i].focus();});
(function load(){var P;try{P=new URLSearchParams(location.search);}catch(e){return;}if(!P.has('ad'))return;
  function cl(o,v){var x=parseInt(v,10);if(isNaN(x))return;$(o).textContent=Math.max(+$(o).getAttribute('data-min'),Math.min(+$(o).getAttribute('data-max'),x));}
  Object.keys(KEYS).forEach(function(k){if(P.has(k))cl(KEYS[k],P.get(k));});
  Object.keys(OWN).forEach(function(k){var v=parseInt(P.get(k),10);$(OWN[k]).value=v>0?v:'';});
  var r=parseInt(P.get('r'),10);if(r>0)$('kbRooms').value=Math.min(10,r);
  var s=String(P.get('s')||'').split('.');document.querySelectorAll('[data-sight]').forEach(function(c){c.checked=s.indexOf(c.getAttribute('data-sight'))>=0;});
  Object.keys(SELS).forEach(function(k){var v=P.get(k),el=$(SELS[k]);el.value=v!==null&&[].some.call(el.options,function(o){return o.value===v;})?v:el.options[0].value;});
  Object.keys(TICKS).forEach(function(k){$(TICKS[k]).checked=P.get(k)==='1';});
  SAVE=true;ga('open_link');})();
function touch(){SAVE=true;if(!touched){touched=true;ga('change');}calc();}
document.querySelectorAll('[data-step]').forEach(function(bt){bt.addEventListener('click',function(){
  var o=$(bt.getAttribute('data-step')),v=parseInt(o.textContent,10)+(+bt.getAttribute('data-d'));
  o.textContent=Math.max(+o.getAttribute('data-min'),Math.min(+o.getAttribute('data-max'),v));touch();});});
document.querySelectorAll('#calc input,#calc select').forEach(function(el){el.addEventListener(el.tagName==='SELECT'||el.type==='checkbox'?'change':'input',touch);});
// the Secret Garden needs the Changdeokgung ticket: ticking the garden ticks the palace
document.querySelector('[data-sight="huwon"]').addEventListener('change',function(){if(this.checked){$('kbCdg').checked=true;calc();}});
$('kbPkg').addEventListener('click',function(){ga('tours_top');});
$('kbShare').addEventListener('click',function(){var b=this,u='https://www.packsmartapp.com/south-korea-budget?src=share_kr_budget',t='South Korea trip cost calculator: official fees and fares, worked out for your own trip.';
  function lab(x){b.textContent=x;setTimeout(function(){b.innerHTML=SHAREI+'Share with a friend';},2200);}
  if(navigator.share){ga('share',{via:'sheet'});navigator.share({title:'South Korea trip cost calculator',text:t,url:u}).catch(function(){});return;}
  ga('share',{via:'copy'});try{navigator.clipboard.writeText(t+' '+u).then(function(){lab('Link copied \\u2713');},function(){lab('packsmartapp.com/south-korea-budget');});}catch(e){lab('packsmartapp.com/south-korea-budget');}});
$('kbReset').addEventListener('click',function(){var x=D.ex;ga('reset');
  $('kbAd').textContent=x.ad;$('kbSe').textContent=x.se;$('kbTe').textContent=x.te;$('kbCh').textContent=x.ch;$('kbU').textContent=x.u7;
  $('kbN_ns').textContent=x.n.sel;$('kbN_nb').textContent=x.n.bus;$('kbN_ng').textContent=x.n.gj;$('kbN_nj').textContent=x.n.jeju;
  ['kbHotel','kbFood','kbFly'].forEach(function(i){$(i).value='';});$('kbRooms').value=1;
  document.querySelectorAll('[data-sight]').forEach(function(c){c.checked=x.s.indexOf(c.getAttribute('data-sight'))>=0;});
  $('kbArr').value=x.arr;$('kbCc').value=String(x.cc);$('kbKp').value=String(x.kp);$('kbKeta').checked=!!x.keta;$('kbHanbok').checked=!!x.hb;calc();});
// "Email me my budget", then a separate "Yes please" to South Korea trip tips (D58)
var em=$('kbEm'),emf=$('kbEmF'),emerr=$('kbEmE'),SENT='';
function post(b){return fetch('/api/email-chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)}).then(function(r){return r.json();});}
$('kbMail').addEventListener('click',function(){em.hidden=!em.hidden;this.setAttribute('aria-expanded',String(!em.hidden));ga('email_open');
  if(!em.hidden){var a=$('kbEmA');if(a){try{var m=localStorage.getItem('packy_email')||localStorage.getItem('packyEmail');if(m&&!a.value)a.value=m;}catch(x){}a.focus();}}});
function months(){var o='<option value="">Not sure yet</option>',d=new Date(),M=['January','February','March','April','May','June','July','August','September','October','November','December'];
  for(var i=0;i<12;i++){var y=d.getFullYear(),m=d.getMonth();o+='<option value="'+y+'-'+('0'+(m+1)).slice(-2)+'">'+M[m]+' '+y+'</option>';d.setMonth(m+1,1);}return o;}
if(emf)emf.addEventListener('submit',function(e){e.preventDefault();var addr=$('kbEmA').value.trim(),b=$('kbEmB');emerr.hidden=true;
  if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(addr)){emerr.textContent='Please check your email address.';emerr.hidden=false;return;}
  b.disabled=true;b.textContent='Sending…';
  post({kind:'budget',country:'korea',email:addr,q:qs(),total:window.__kbTotal}).then(function(j){b.disabled=false;b.textContent='Send';
    if(!j||!j.ok){emerr.textContent=(j&&j.error)||'Sorry, that did not work. Please try again.';emerr.hidden=false;ga('email_failed');return;}
    try{localStorage.setItem('packy_email',addr);}catch(x){}SENT=addr;ga('email_sent');try{if(window.gtag)gtag('event','budget_email',{country:'korea'});}catch(x){}
    var TY=[];try{TY=JSON.parse(localStorage.getItem('pkTipsYes')||'[]');}catch(x){}var said=TY.indexOf('kr:'+addr.toLowerCase())>=0;
    em.innerHTML='<p class="kb-em-ok">&#9989; Sent to <b>'+esc(addr)+'</b>. Check your inbox (and the spam folder, just in case).</p>'+(said?'':
      '<div class="kb-tips" id="kbTips"><p><b>Want a few South Korea tips before you go?</b> Three short emails from Packy: the arrival card and your visa check, the one transport card to buy, and the number to save. Stop any time.</p>'+
      '<label for="kbMo">When do you fly?</label><select id="kbMo">'+months()+'</select>'+
      '<div class="kb-tips-b"><button type="button" class="kb-pri" id="kbYes">Yes please</button><button type="button" id="kbNo">No thanks</button></div></div>');
    if(said)return;
    $('kbNo').addEventListener('click',function(){ga('tips_no');$('kbTips').outerHTML='<p class="kb-em-ok" style="margin-top:10px">No problem. Have a great trip &#127472;&#127479;</p>';});
    $('kbYes').addEventListener('click',function(){var t=this;t.disabled=true;
      post({update:true,tips:true,from:'budget',country:'korea',email:SENT,trip:$('kbMo').value}).then(function(r){
        var box=$('kbTips');if(r&&r.ok){ga('tips_yes');try{TY.push('kr:'+SENT.toLowerCase());localStorage.setItem('pkTipsYes',JSON.stringify(TY.slice(-5)));}catch(x){}
          box.outerHTML='<p class="kb-em-ok" style="margin-top:10px">Done. Your first South Korea tip arrives soon &#10003;</p>';}
        else{t.disabled=false;var p=document.createElement('p');p.className='kb-em-e';p.textContent=(r&&r.error)||'Sorry, that did not work. Please try again later.';box.appendChild(p);}},function(){t.disabled=false;});});
  },function(){b.disabled=false;b.textContent='Send';emerr.textContent='Sorry, that did not work. Please try again.';emerr.hidden=false;});});
var pill=$('kbPill'),rc=$('receipt');
if(window.IntersectionObserver){new IntersectionObserver(function(es){es.forEach(function(en){pill.classList.toggle('kb-off',en.isIntersecting);});}).observe(rc);}
document.querySelectorAll('[data-ps-placement] a[rel~="sponsored"]').forEach(function(a){a.addEventListener('click',function(){
  try{if(window.gtag)gtag('event','affiliate_interact',{placement:a.closest('[data-ps-placement]').getAttribute('data-ps-placement'),page:'south-korea-budget'});}catch(e){}});});
calc();
})();
</script>
"""
# the Changdeokgung box gets an id so the Secret Garden can tick it
if BODY.count('data-sight="cdg"') != 1:
    kp.die(W, "no Changdeokgung box")
BODY = BODY.replace('data-sight="cdg"', 'data-sight="cdg" id="kbCdg"', 1)

LD = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebApplication","name":"South Korea trip cost calculator",'
      '"url":"%s","description":%s,"applicationCategory":"TravelApplication","operatingSystem":"Any","dateModified":"2026-12-17",'
      '"inLanguage":"en","publisher":{"@type":"Organization","name":"PackSmart","url":"https://www.packsmartapp.com/"}}</script>\n'
      '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
      '{"@type":"ListItem","position":1,"name":"Home","item":"https://www.packsmartapp.com/"},'
      '{"@type":"ListItem","position":2,"name":"South Korea","item":"https://www.packsmartapp.com/south-korea"},'
      '{"@type":"ListItem","position":3,"name":"Trip cost calculator","item":"%s"}]}</script>\n') % (
    URL, json.dumps(DESC), URL)

css = kp.hub_css(W)
css = css.replace("</style>", "</style>\n" + CSS, 1)
body = kp.garland(W, BODY)
for ph in ("<!--SCENE-->", "<!--TOURS-->"):
    if body.count(ph) != 1:
        kp.die(W, "the %s placeholder was not found once" % ph)
body = kp.backdrop_html() + body
body = body.replace("<!--SCENE-->", hero_scene.scene("kr-palace"), 1)
body = body.replace("<!--TOURS-->", tours_card.card(
    "tours-southkoreabudget", TR, "South Korea", "Rather pay once for the whole trip?",
    "Compare guided multi-day South Korea tours: a set route at one price. Check what each tour includes.",
    "Compare South Korea tours"), 1)
kp.no_outbound(W, body, ("www.tourradar.com", "airalo.tpx.li", "airalo.tpo.lu", "tpo.lu", "safetywing.com", "www.trip.com", "www.getyourguide.com"))
page = kp.assemble(W, TITLE, DESC, URL, LD, css, body, SCRIPT)
changed = kp.write(OUT, page)
if kp.write(MOD, MOD_JS):
    print("w221: api/_kr_budget.js written")
kp.sitemap(W, URL)
# privacy policy: the Korea calculator's email sits with the Japan and Thailand ones (marker kr-budget-email-privacy)
PRIV = os.path.join(PUB, "privacy-policy.html")
pv = open(PRIV, encoding="utf-8").read()
if "kr-budget-email-privacy" not in pv:
    a = 'Thailand trip cost calculator to email you your budget,'
    if pv.count(a) != 1:
        kp.die(W, "privacy policy: the budget email sentence changed")
    pv = pv.replace(a, 'Thailand trip cost calculator or our <span id="kr-budget-email-privacy"></span>South Korea trip cost calculator to email you your budget,', 1)
    open(PRIV, "w", encoding="utf-8").write(pv)
    print("w221: privacy policy updated")
print("w221 done. /south-korea-budget%s" % (" (written)" if changed else ""))
