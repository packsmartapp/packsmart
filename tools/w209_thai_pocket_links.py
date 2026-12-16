#!/usr/bin/env python3
"""
w209: the Bangkok airport Pocket Guides and the Thailand trip planner ticket on the two Thailand articles
(16 Dec 2026, B309, owner: "Yes let's do it", after "make the two new guides easier to find").

On /blog/thailand-travel-packing-guide (before "Pre-Departure Checklist") and /blog/thailand-7-day-itinerary-mid-range
(before Day 1, the landing day): a "Landing in Bangkok?" card with the Suvarnabhumi (w207) and Don Mueang (w208)
Pocket Guides, ?src=th_art, GA4 save_cta (step pick, guide). On both: the floating "Trip planner" ticket from
tools/budget_banner_th.py (FLOAT, as on /thailand, B306), ?src=float_budget, GA4 budget_float.
No partner links, no prices. Wording: "Pocket Guide", "No app, works offline", never "free" or "app".

Idempotent: everything sits between <!-- ps-thpg:start --> / <!-- ps-thpg:end --> and <!-- ps-thfloat:start --> /
<!-- ps-thfloat:end --> markers and is replaced on each run. Asserting: stops if an anchor is not found once.
Run after the Thailand page generators and w172, then w69 (read times), w97, w72:
    python3 tools/w209_thai_pocket_links.py
"""
import os
import re
import sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import budget_banner_th  # noqa: E402

PAGES = [
    ("blog/thailand-travel-packing-guide.html", '<h2 id="pre-departure">'),
    ("blog/thailand-7-day-itinerary-mid-range.html", '<h3 id="day-1">'),
]
for key in ("bkk", "dmk", "hkt", "cnx"):
    if not os.path.isfile(os.path.join(PUB, key + "-pocket.html")):
        sys.exit("w209: %s-pocket.html missing (run w207 and w208 first)" % key)

CARD = """<!-- ps-thpg:start -->
<style>
.thpg{margin:26px 0;border:2px solid #ecd9c4;border-radius:20px;background:#fffaf2;padding:18px 18px 14px;font-family:'DM Sans',sans-serif}
.thpg h3{margin:0 0 4px!important;font-size:1.2rem;color:#6e1820;line-height:1.25}
.thpg p{margin:0 0 12px!important;font-size:.95rem;color:#4a3436;line-height:1.5}
.thpg-g{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.thpg a.c{display:flex;gap:10px;align-items:center;background:#fff;border:2px solid #ecd9c4;border-radius:14px;padding:10px;text-decoration:none!important;color:#2a1a1c;min-width:0}
.thpg a.c:hover,.thpg a.c:focus-visible{border-color:#a3242c}
.thpg a.c img{width:48px;height:48px;border-radius:12px;flex:none}
.thpg a.c b{display:block;font-size:.98rem;color:#6e1820;line-height:1.2}
.thpg a.c span{display:block;font-size:.8rem;color:#5b4446;line-height:1.35;margin-top:2px}
.thpg small{display:block;margin-top:10px;font-size:.8rem;color:#7b6264}
@media (max-width:560px){.thpg-g{grid-template-columns:1fr}}
</style>
<div class="thpg" data-ps-placement="th-pocket-guides">
<h3>Landing in Thailand? Save the airport Pocket Guide</h3>
<p>Arrival steps, ATMs, SIM cards, the way into town and help numbers, from the airport operator's own pages. No app, works offline once it is on your Home Screen.</p>
<div class="thpg-g">
<a class="c" href="/bkk-pocket?src=th_art" data-g="bkk"><img src="/images/bkk-icon-192.png" alt="" width="48" height="48" loading="lazy"><div><b>Suvarnabhumi (BKK)</b><span>The Airport Rail Link, taxis, cash and SIM</span></div></a>
<a class="c" href="/dmk-pocket?src=th_art" data-g="dmk"><img src="/images/dmk-icon-192.png" alt="" width="48" height="48" loading="lazy"><div><b>Don Mueang (DMK)</b><span>Two terminals, the Red Line, buses</span></div></a>
<a class="c" href="/hkt-pocket?src=th_art" data-g="hkt"><img src="/images/hkt-icon-192.png" alt="" width="48" height="48" loading="lazy"><div><b>Phuket (HKT)</b><span>The Smart Bus to the beaches, taxis</span></div></a>
<a class="c" href="/cnx-pocket?src=th_art" data-g="cnx"><img src="/images/cnx-icon-192.png" alt="" width="48" height="48" loading="lazy"><div><b>Chiang Mai (CNX)</b><span>The City Bus and vans to the old city</span></div></a>
</div>
<small>Flying into Bangkok? Check your ticket for the airport code: the two Bangkok airports are about an hour apart by road.</small>
</div>
<script>(function(){var d=document.querySelector('.thpg');if(!d)return;d.addEventListener('click',function(e){var a=e.target.closest('a.c');if(!a)return;
try{if(window.gtag)gtag('event','save_cta',{step:'pick',guide:a.getAttribute('data-g'),page:location.pathname})}catch(err){}})})();</script>
<!-- ps-thpg:end -->
"""
FLOAT = "<!-- ps-thfloat:start -->\n" + budget_banner_th.FLOAT.strip() + "\n<!-- ps-thfloat:end -->\n"

# the card's last line repeats the hub's (from the airports note): stop if the hub changed it
if "about an hour apart" not in open(os.path.join(ROOT, "tools", "thailand_hub_body.html"), encoding="utf-8").read():
    sys.exit("w209: the hub no longer says the airports are about an hour apart; re-check the card's last line")

for rel, anchor in PAGES:
    p = os.path.join(PUB, rel)
    s = open(p, encoding="utf-8").read()
    old = s
    s = re.sub(r"<!-- ps-thpg:start -->.*?<!-- ps-thpg:end -->\n?", "", s, flags=re.S)
    s = re.sub(r"<!-- ps-thfloat:start -->.*?<!-- ps-thfloat:end -->\n?", "", s, flags=re.S)
    if s.count(anchor) != 1:
        sys.exit("w209: %s: the anchor %s was not found once" % (rel, anchor))
    s = s.replace(anchor, CARD + anchor, 1)
    if s.count("</body>") != 1:
        sys.exit("w209: %s: </body> not found once" % rel)
    s = s.replace("</body>", FLOAT + "</body>", 1)
    if re.search(r"\bfree\b", re.sub(r"<[^>]+>", " ", CARD), re.I):
        sys.exit("w209: the word 'free' in the card")
    if s != old:
        open(p, "w", encoding="utf-8").write(s)
        print("w209: %s written" % rel)
print("w209 done.")
