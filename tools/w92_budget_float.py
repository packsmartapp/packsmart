#!/usr/bin/env python3
"""
w92: a floating "What will my trip cost?" button for the trip cost calculator (29 Nov 2026, owner: the calculator is a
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
    "japan-travel-packing-guide-from-india", "japan-7-day-itinerary-budget")]
BLOCK = re.compile(r"<!-- ps-budget-float -->.*?<!-- /ps-budget-float -->\n", re.S)

FLOAT = r"""<!-- ps-budget-float -->
<style>
.ps-bf{position:fixed;left:16px;bottom:calc(16px + env(safe-area-inset-bottom));z-index:99;display:flex;align-items:center;gap:8px;
 text-decoration:none;color:#1e2433;background:linear-gradient(135deg,#FFF3D1 0%,#FFE4EA 60%,#E3F7F1 100%);border:2px solid #1e2433;
 border-radius:999px;padding:6px 16px 6px 6px;min-height:52px;box-sizing:border-box;font:800 15px/1 "DM Sans","Plus Jakarta Sans",sans-serif;
 box-shadow:0 8px 22px rgba(15,15,35,.22);opacity:0;transform:translateY(16px);pointer-events:none;transition:opacity .25s,transform .25s}
.ps-bf.on{opacity:1;transform:none;pointer-events:auto}
.ps-bf i{font-style:normal;display:flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:50%;background:#fff;font-size:20px;
 box-shadow:0 1px 3px rgba(0,0,0,.12)}
.ps-bf:hover{transform:translateY(-2px)}.ps-bf:focus-visible{outline:3px solid #E94560;outline-offset:3px}
@media (max-width:600px){.ps-bf{padding:5px;min-height:0;width:54px;height:54px;justify-content:center}.ps-bf span{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}.ps-bf i{width:42px;height:42px}}
@media print{.ps-bf{display:none!important}}
@media (prefers-reduced-motion:reduce){.ps-bf{transition:none}}
</style>
<a class="ps-bf" id="psBf" href="/japan-budget?src=float_budget" aria-label="What will my Japan trip cost? Open the trip cost calculator"><i aria-hidden="true">🧮</i><span>What will my trip cost?</span></a>
<script>(function(){var b=document.getElementById('psBf');if(!b)return;var banner=false;
var bar=document.getElementById('psPocketBar');
function upd(){b.classList.toggle('on',scrollY>500&&!banner);
 /* stay clear of a guide's bottom "Pocket Guide" bar, as Packy does */
 var lift=(bar&&bar.classList.contains('on'))?bar.getBoundingClientRect().height:0;b.style.bottom=lift?(lift+12)+'px':'';}
if(bar&&'MutationObserver' in window)new MutationObserver(upd).observe(bar,{attributes:true,attributeFilter:['class']});
var t=document.querySelector('.jp-bud');if(t&&'IntersectionObserver' in window){new IntersectionObserver(function(e){banner=e[0].isIntersecting;upd();}).observe(t);}
addEventListener('scroll',upd,{passive:true});upd();
b.addEventListener('click',function(){try{if(window.gtag)gtag('event','budget_float',{event_category:'navigation',status:location.pathname});}catch(e){}});})();</script>
<!-- /ps-budget-float -->
"""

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
