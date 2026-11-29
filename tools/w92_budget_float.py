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
    "japan-travel-packing-guide-from-india", "japan-7-day-itinerary-budget")]
BLOCK = re.compile(r"<!-- ps-budget-float -->.*?<!-- /ps-budget-float -->\n", re.S)

FLOAT = r"""<!-- ps-budget-float -->
<style>
.ps-bf{position:fixed;left:16px;bottom:calc(16px + env(safe-area-inset-bottom));z-index:99;display:flex;align-items:stretch;
 width:min(400px,calc(100% - 200px));height:58px;box-sizing:border-box;text-decoration:none;color:#1e2433;
 font:800 16px/1.15 "DM Sans","Plus Jakarta Sans",sans-serif;filter:drop-shadow(0 4px 10px rgba(15,15,35,.14));
 opacity:0;transform:translateY(16px);pointer-events:none;transition:opacity .25s,transform .25s}
.ps-bf.on{opacity:1;transform:none;pointer-events:auto}
.ps-bf .m{flex:1;display:flex;align-items:center;gap:10px;min-width:0;background:#fff;border:2px solid #1e2433;border-right:0;border-radius:16px 0 0 16px;padding:0 12px 0 8px}
.ps-bf .m i{font-style:normal;flex:0 0 auto;display:flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:10px;background:#FFE4EA;padding:5px;box-sizing:border-box}.ps-bf .m i svg{width:100%;height:100%}
.ps-bf .m span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ps-bf .s{position:relative;flex:0 0 auto;display:flex;align-items:center;justify-content:center;width:58px;
 background:linear-gradient(160deg,#FFF3D1 0%,#FFE4EA 60%,#E3F7F1 100%);border:2px solid #1e2433;border-left:2px dashed #1e2433;border-radius:0 16px 16px 0;font-size:22px}
.ps-bf:hover .s{background:#E94560;color:#fff}.ps-bf:focus-visible{outline:3px solid #E94560;outline-offset:3px;border-radius:16px}
@media (max-width:600px){.ps-bf{left:12px;height:54px;font-size:14px;line-height:1.1}.ps-bf .m{gap:7px;padding:0 6px 0 6px}.ps-bf .m i{width:32px;height:32px;padding:4px;border-radius:8px}.ps-bf .m span{white-space:normal;overflow:visible}.ps-bf .s{width:40px;font-size:19px}}
/* the white strip behind the planner bar and Packy, styled like the top menu */
.ps-bf-strip{position:fixed;left:0;right:0;bottom:0;z-index:98;height:calc(84px + env(safe-area-inset-bottom));background:rgba(255,255,255,.97);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border-top:1px solid #e9f3f0;box-shadow:0 -4px 14px rgba(15,15,35,.06);transform:translateY(110%);transition:transform .25s ease-out,bottom .2s;pointer-events:none}
.ps-bf-strip.on{transform:none}.ps-bf-pad{height:84px}
@media (max-width:600px){.ps-bf-strip{height:calc(80px + env(safe-area-inset-bottom))}.ps-bf-pad{height:80px}}
@media print{.ps-bf,.ps-bf-strip,.ps-bf-pad{display:none!important}}
@media (prefers-reduced-motion:reduce){.ps-bf,.ps-bf-strip{transition:none}}
</style>
<div class="ps-bf-pad" aria-hidden="true"></div><div class="ps-bf-strip" id="psBfStrip" aria-hidden="true"></div>
<a class="ps-bf" id="psBf" href="/japan-budget?src=float_budget" aria-label="My Japan trip planner: work out what your trip costs"><span class="m"><i aria-hidden="true">%%ICON%%</i><span>My Japan trip planner</span></span><span class="s" aria-hidden="true">→</span></a>
<script>(function(){var b=document.getElementById('psBf'),st=document.getElementById('psBfStrip');if(!b)return;var banner=false,bar=document.getElementById('psPocketBar');
function upd(){var on=scrollY>150&&!banner;b.classList.toggle('on',on);if(st)st.classList.toggle('on',on);
 /* stay clear of a guide's bottom "Pocket Guide" bar, as Packy does */
 var lift=(bar&&bar.classList.contains('on'))?bar.getBoundingClientRect().height:0;b.style.bottom=lift?(lift+12)+'px':'';if(st)st.style.bottom=lift?lift+'px':'';
 /* fill the space left of Packy's button (about two thirds of a phone's width) */
 var k=document.querySelector('.pk-fab');if(k&&!k.hidden){var r=k.getBoundingClientRect();if(r.width)b.style.width=Math.min(400,Math.max(180,r.left-10-b.getBoundingClientRect().left))+'px';}}
if(bar&&'MutationObserver' in window)new MutationObserver(upd).observe(bar,{attributes:true,attributeFilter:['class']});
var t=document.querySelector('.jp-bud');if(t&&'IntersectionObserver' in window){new IntersectionObserver(function(e){banner=e[0].isIntersecting;upd();}).observe(t);}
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
