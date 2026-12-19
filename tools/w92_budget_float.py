#!/usr/bin/env python3
"""
w92: a floating "My Japan trip planner" bar, styled as the banner's ticket, for the trip cost calculator (29 Nov 2026, owner: the calculator is a
key product and should be as easy to find as Packy). Bottom-left (Packy is bottom-right), in the budget banner's
peach and pink. It appears once the reader has scrolled a little and hides while the budget banner itself is on screen,
so the two never show together. On phones it is a round button with the calculator icon. A tap opens /japan-budget with
?src=float_budget and sends the GA4 event "budget_float" (status = the page).

Pages: the Japan hub and the 15 Japan pages that carry the banner (the w77 list), not the calculator itself.
The button sits between <!-- ps-budget-float --> markers just before </body> and is replaced as a whole, so re-running
is safe. Run after w87, before w76 and w72:  python3 tools/w92_budget_float.py
Stops without writing if a listed page is missing or has no single </body>.
"""
import os, re, sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
PAGES = ["japan.html"] + ["blog/%s.html" % s for s in (
    "tokyo-station-guide", "shinjuku-station-guide", "ueno-station-guide", "kyoto-station-guide", "osaka-station-guide",
    "sapporo-station-guide", "narita-airport-guide", "haneda-airport-guide", "kansai-airport-guide",
    "new-chitose-airport-guide", "kyoto-travel-guide", "osaka-travel-guide", "japan-travel-packing-guide",
    "japan-travel-packing-guide-from-india", "japan-7-day-itinerary-budget",
    "hiroshima-station-guide", "hiroshima-to-miyajima", "osaka-to-hiroshima", "hakata-station-guide", "kanazawa-station-guide", "takayama-station-guide", "nagoya-station-guide", "shibuya-station-guide", "osaka-to-fukuoka", "beppu-hells", "nagasaki-day-trip", "hiroshima-peace-park", "fukuoka-yatai", "golden-gai-omoide-yokocho", "shirakawa-go", "hakuba", "dazaifu", "kumamoto", "mt-fuji-day-trip", "fukui-dinosaur-museum", "tateyama-kurobe-alpine-route", "nara-day-trip", "hakone-day-trip", "jigokudani-snow-monkey-park", "ginzan-onsen-winter", "kusatsu-onsen", "kinosaki-onsen", "arima-onsen", "matsumoto-castle", "kamakura-day-trip", "nikko-day-trip", "kamikochi-spring", "sapporo-snow-festival", "himeji-castle-day-trip", "japan-cherry-blossoms-2027", "fushimi-inari-arashiyama", "asakusa-senso-ji", "otaru-day-trip", "hakodate-guide", "okinawa-guide", "do-i-need-a-visa-for-japan", "japan-itinerary-10-14-days", "visit-japan-web-guide", "japan-tax-refund-guide")]
BLOCK = re.compile(r"<!-- ps-budget-float -->.*?<!-- /ps-budget-float -->\n", re.S)

FLOAT = r"""<!-- ps-budget-float -->
<style>
.ps-bf{position:fixed;left:16px;bottom:calc(16px + env(safe-area-inset-bottom));z-index:99;display:flex;align-items:stretch;
 width:160px;height:54px;box-sizing:border-box;text-decoration:none;color:#1e2433;
 font:800 14px/1.1 "DM Sans","Plus Jakarta Sans",sans-serif;filter:drop-shadow(0 4px 10px rgba(15,15,35,.14));
 opacity:0;transform:translateY(16px);pointer-events:none;transition:opacity .25s,transform .25s}
.ps-bf.on{opacity:1;transform:none;pointer-events:auto}
.ps-bf .m{flex:1;display:flex;align-items:center;gap:7px;min-width:0;background:#fff;border:2px solid #1e2433;border-right:0;border-radius:16px 0 0 16px;padding:0 6px 0 5px}
.ps-bf .m i{font-style:normal;flex:0 0 auto;display:flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:10px;background:#FFE4EA;padding:6px;box-sizing:border-box}.ps-bf .m i svg{width:100%;height:100%}
.ps-bf .m span{white-space:normal}
.ps-bf .s{position:relative;flex:0 0 auto;display:flex;align-items:center;justify-content:center;width:30px;
 background:linear-gradient(160deg,#FFF3D1 0%,#FFE4EA 60%,#E3F7F1 100%);border:2px solid #1e2433;border-left:2px dashed #1e2433;border-radius:0 16px 16px 0;font-size:17px}
.ps-bf:hover .s{background:#E94560;color:#fff}.ps-bf:focus-visible{outline:3px solid #E94560;outline-offset:3px;border-radius:16px}
@media (max-width:600px){.ps-bf{left:12px}}
@media print{.ps-bf{display:none!important}}
/* B381: the page's end clears the Pocket Guide bar and Packy above it, so the footer's last links can be tapped */
html.ps-pb body{padding-bottom:0!important}html.ps-pb .footer{padding-bottom:190px!important}
@media (prefers-reduced-motion:reduce){.ps-bf{transition:none}}
</style>
<a class="ps-bf" id="psBf" href="/japan-budget?src=float_budget" aria-label="My Japan trip planner: work out what your trip costs"><span class="m"><i aria-hidden="true">%%ICON%%</i><span>Trip planner</span></span><span class="s" aria-hidden="true">→</span></a>
<script>(function(){var b=document.getElementById('psBf');if(!b)return;var banner=false,bar=document.getElementById('psPocketBar');
function upd(){
 /* one bottom promo at a time (B381, 18 Dec 2026): while a guide's "Get the Pocket Guide" bar is up, the ticket steps aside
    instead of stacking above it with Packy (on phones the three covered a third of the screen) */
 var barOn=!!(bar&&bar.classList.contains('on'));var on=scrollY>150&&!banner&&!barOn;b.classList.toggle('on',on);
 /* the same size as Packy's button */
 var k=document.querySelector('.pk-fab');if(k&&!k.hidden){var r=k.getBoundingClientRect();if(r.width){b.style.width=Math.max(150,Math.round(r.width))+'px';b.style.height=Math.round(r.height)+'px';}}}
if(bar&&'MutationObserver' in window)new MutationObserver(upd).observe(bar,{attributes:true,attributeFilter:['class']});
/* also hide while the Save your first Pocket Guide button (w142) is on screen, 4 Dec 2026 */
var vis={};['.jp-bud','.ps-save'].forEach(function(q){var t=document.querySelector(q);if(t&&'IntersectionObserver' in window){new IntersectionObserver(function(e){vis[q]=e[0].isIntersecting;banner=!!(vis['.jp-bud']||vis['.ps-save']);upd();}).observe(t);}});
addEventListener('scroll',upd,{passive:true});addEventListener('resize',upd);setTimeout(upd,1500);upd();
b.addEventListener('click',function(){try{if(window.gtag)gtag('event','budget_float',{event_category:'navigation',status:location.pathname});}catch(e){}});})();</script>
<!-- /ps-budget-float -->
"""

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import json
_src = open(os.path.join(ROOT, "tools", "w86_japan_budget.py"), encoding="utf-8").read()
FLOAT = FLOAT.replace("%%ICON%%", json.loads(re.search(r"var ICON=window\.__ICON=(\{.*?\});\n", _src).group(1))["receipt"])

plans, problems = {}, []
for rel in PAGES:
    path = os.path.join(PUB, rel)
    if not os.path.exists(path):
        problems.append(rel + " (missing)")
        continue
    s = open(path, encoding="utf-8").read()
    new = BLOCK.sub("", s)
    if new.count("</body>") != 1:
        problems.append(rel + " (</body>)")
        continue
    new = new.replace("</body>", FLOAT + "</body>", 1)
    if new != s:
        plans[path] = new
if problems:
    sys.exit("w92 aborted, nothing written: " + "; ".join(problems))
for path, s in plans.items():
    open(path, "w", encoding="utf-8").write(s)
print("w92 done. Floating trip cost button on %d page(s); %d file(s) changed." % (len(PAGES), len(plans)))
