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
(D59), labelled. No email yet (api/email-chat.js has no Thailand kind). Prices in baht.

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
DESC = ("Add up a Thailand trip: the Grand Palace, Wat Pho, national park fees, island ferries and Bangkok's trains at "
        "their official prices, plus your own hotel and food. Checked 16 December 2026.")
TR = ("https://www.tourradar.com/d/thailand?utm_source=partner-traveller-1471305&amp;utm_medium=ambassador"
      "&amp;utm_campaign=ps-thailandbudget-tours")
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

DATA = {
    "sights": [{"id": s[0], "area": s[1], "name": s[2], "a": s[3], "c": s[4], "rule": s[5], "src": s[6]} for s in P.SIGHTS],
    "ferries": [{"id": f[0], "name": f[1], "opts": [{"v": o[0], "label": o[1], "p": o[2], "src": o[3]} for o in f[2]]}
                for f in P.FERRIES],
    "arrive": [{"v": a[0], "label": a[1], "pp": a[2], "flat": a[3], "src": a[4]} for a in P.ARRIVE],
    "bts": P.BTS_PASS, "boat": P.BOAT_ORANGE, "ex": P.EXAMPLE, "checked": P.CHECKED,
}
JS_DATA = json.dumps(DATA, ensure_ascii=False).replace("</", "<\\/")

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
.tb-rc-a{display:flex;gap:8px;padding:14px 18px 16px;flex-wrap:wrap}
.tb-rc-a button{flex:1 1 auto;white-space:nowrap;font:inherit;font-weight:700;font-size:.9rem;border-radius:12px;padding:10px 12px;cursor:pointer;border:1.5px solid #6e1820;background:#fff;color:#6e1820}
.tb-rc-a button.tb-pri{background:#a3242c;color:#fff;border-color:#a3242c}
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
@media print{.nav,.footer,.th-band,.hero-blog,.tb-steps,.tb-pill,.tb-nx,.tours-card,#packy-root,.th-how{display:none!important}.tb{display:block}.tb-rc{position:static;box-shadow:none}}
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
""" + who + """</section>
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
<p class="tb-note">The examples in grey are only there to show the format; they are not counted. <a href="/flights?src=budget_th" style="color:#1f7a6a;">Compare flights to Thailand</a>.</p>
</section>
<section class="tb-step" id="sights"><h2><span class="tb-n">4</span>Temples and national parks</h2>
<p>Tick what you plan to visit. Park fees are per person for each park entry.</p>
""" + sights + """<p class="tb-note">Wat Arun and the Doi Suthep temple are not priced: we could not read their own pages. The Doi Suthep&ndash;Pui park fee may not apply to the temple.</p>
</section>
<section class="tb-step" id="around"><h2><span class="tb-n">5</span>Getting around</h2>
<p>Bangkok&rsquo;s trains and boats, and the boats to the Gulf islands.</p>
<label class="tb-sel"><span>From the airport</span><select id="tbArr">""" + arrive + """</select></label>
""" + stepper("tbBts", "BTS Skytrain day passes", ex["bts"], 0, 14, "150 baht a person a day") + stepper(
    "tbBoat", "Chao Phraya river boat rides", ex["boat"], 0, 20, "Orange Line, 18 baht a ride") + ferries + """
<p class="tb-note">Boat prices are per person, as printed in the operators&rsquo; 2026 timetables and fare tables; children may pay less. From 1 January 2027 Bangkok&rsquo;s train fares are planned to change to 17 to 45 baht a trip.</p>
</section>
</div>

<aside class="tb-rc" id="receipt" aria-label="Your trip cost">
<div class="tb-rc-h"><b>Your Thailand trip</b><span lang="th">ใบเสร็จ</span></div>
<div class="tb-rc-b" id="tbLines" aria-live="polite"></div>
<div class="tb-rc-t"><span>Total</span><b id="tbTotal">&#3647;0</b></div>
<p class="tb-rc-pp" id="tbPP"></p>
<div class="tb-rc-a"><button type="button" class="tb-pri" id="tbCopy">Copy my total</button><button type="button" id="tbPrint">Print</button><button type="button" id="tbReset">Start again</button></div>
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
  $('tbTotal').textContent=fmt(t);$('tbPillT').textContent=fmt(t);
  $('tbPP').textContent=ppl>1?'About '+fmt(t/ppl)+' a person. Official fees and fares: '+fmt(t-own)+'.':'Official fees and fares: '+fmt(t-own)+'.';
  last='My Thailand trip ('+ppl+' '+(ppl>1?'people':'person')+', '+n+' nights): '+fmt(t)+' in all, '+fmt(t-own)+' of it official fees and fares. Worked out on PackSmart: https://www.packsmartapp.com/thailand-budget';
  window.__tbTotal=t;
  document.querySelectorAll('[data-step]').forEach(function(bt){var o=$(bt.getAttribute('data-step')),v=parseInt(o.textContent,10),d=+bt.getAttribute('data-d');
    bt.disabled=d<0?v<=+o.getAttribute('data-min'):v>=+o.getAttribute('data-max');});
}
function touch(){if(!touched){touched=true;ga('change');}calc();}
document.querySelectorAll('[data-step]').forEach(function(bt){bt.addEventListener('click',function(){
  var o=$(bt.getAttribute('data-step')),v=parseInt(o.textContent,10)+(+bt.getAttribute('data-d'));
  o.textContent=Math.max(+o.getAttribute('data-min'),Math.min(+o.getAttribute('data-max'),v));touch();});});
document.querySelectorAll('#calc input,#calc select').forEach(function(el){el.addEventListener(el.tagName==='SELECT'||el.type==='checkbox'?'change':'input',touch);});
$('tbPrint').addEventListener('click',function(){ga('print');window.print();});
$('tbCopy').addEventListener('click',function(){var b=this;ga('copy');
  function ok(){b.textContent='Copied \\u2713';setTimeout(function(){b.textContent='Copy my total';},1800);}
  try{navigator.clipboard.writeText(last).then(ok,function(){b.textContent='Select and copy the total';});}catch(e){b.textContent='Select and copy the total';}});
$('tbReset').addEventListener('click',function(){var x=D.ex;ga('reset');
  $('tbAd').textContent=x.ad;$('tbKt').textContent=x.kt;$('tbKs').textContent=x.ks;AREAS.forEach(function(a){$('tbN_'+a).textContent=x.n[a];});
  ['tbHotel','tbFood','tbFly'].forEach(function(i){$(i).value='';});$('tbRooms').value=1;
  document.querySelectorAll('[data-sight]').forEach(function(c){c.checked=x.s.indexOf(c.getAttribute('data-sight'))>=0;});
  $('tbArr').value=x.arr;$('tbBts').textContent=x.bts;$('tbBoat').textContent=x.boat;
  document.querySelectorAll('[data-ferry]').forEach(function(s){s.value=x.f[s.getAttribute('data-ferry')]||'';});calc();});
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
tp.no_outbound(W, body, ("www.tourradar.com", "airalo.tpx.li", "safetywing.com"))
page = tp.assemble(W, TITLE, DESC, URL, LD, css, body, SCRIPT)
changed = tp.write(OUT, page)
tp.sitemap(W, URL)
print("w206 done. /thailand-budget%s" % (" (written)" if changed else ""))
