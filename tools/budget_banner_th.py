"""budget_banner_th: the "What will your Thailand trip cost?" banner for /thailand (w205), linking the trip cost
calculator /thailand-budget (w206), 16 Dec 2026, B304. Shaped like the Japan banner (tools/budget_banner.py, a
ticket), in the Thai colours: a white ticket with a red edge and a gold-to-teal stub. The example total is the
calculator's own opening state, worked out by tools/thailand_prices.py. Not a page; it lives in tools/.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import thailand_prices as P  # noqa: E402
import tile_icons  # noqa: E402

STEPS = [("passport", "Who"), ("calendar", "Nights"), ("house", "Your stay"), ("landmark", "Sights"),
         ("boat", "Boats"), ("ticket", "Total")]


def html(src):
    route = '<i aria-hidden="true">›</i>'.join(
        '<span class="th-bud-t"><span class="th-bud-ti" aria-hidden="true">%s</span>%s</span>' % (tile_icons.DRAW[ic], t)
        for ic, t in STEPS)
    e = P.EXAMPLE
    nights = sum(e["n"].values())
    return ('<a class="th-bud" href="/thailand-budget?src=%s">'
            '<span class="th-bud-m"><span class="th-bud-k">Trip cost calculator</span>'
            '<b class="th-bud-h">What will your Thailand trip cost?</b>'
            '<span class="th-bud-p">Temples, national parks, island boats and Bangkok&rsquo;s trains at their official prices, '
            'plus your own hotel, food and flights. Every price says where it comes from.</span>'
            '<span class="th-bud-r">%s</span></span>'
            '<span class="th-bud-s"><span><small>Example &middot; %d people &middot; %d nights</small><b>&#3647;%s</b>'
            '<em>in official fees and fares</em></span>'
            '<span class="th-bud-go">Work out mine <i aria-hidden="true">→</i></span></span></a>') % (
        src, route, e["ad"] + e["kt"] + e["ks"], nights, format(P.example_total(), ","))


CSS = """.th-bud{display:grid;grid-template-columns:minmax(0,1fr) 260px;margin:26px 0 8px;border-radius:22px;text-decoration:none;color:#0f0f23;box-shadow:0 12px 30px rgba(110,24,32,.16);transition:transform .15s}
.th-bud:hover{transform:translateY(-2px)}
.th-bud-m{display:flex;flex-direction:column;gap:8px;background:#fff;padding:24px 28px;border:2px solid #6e1820;border-right:0;border-radius:22px 0 0 22px;min-width:0}
.th-bud-k{align-self:flex-start;font-size:.72rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#f6d57a;background:#a3242c;border-radius:999px;padding:4px 10px}
.th-bud-h{font-size:1.6rem;line-height:1.15;letter-spacing:-.01em}.th-bud-p{color:#4b5563;line-height:1.5}
.th-bud-r{display:flex;flex-wrap:wrap;align-items:center;gap:8px 6px;margin-top:6px}.th-bud-r>i{font-style:normal;font-weight:800;color:#d9c39a}
.th-bud-t{display:inline-flex;align-items:center;gap:6px;font-weight:700;font-size:.84rem;color:#6e1820;background:#fbf0ec;border:1.5px solid #efcfc4;border-radius:999px;padding:4px 10px 4px 5px}
.th-bud-ti{display:inline-block;width:24px;height:24px}.th-bud-ti svg{width:24px;height:24px;display:block}
.th-bud-s{position:relative;display:flex;flex-direction:column;justify-content:space-between;gap:14px;background:linear-gradient(160deg,#fff3c9 0%,#fbe3d9 55%,#dff1ec 100%);padding:24px 22px;border:2px solid #6e1820;border-left:3px dashed #6e1820;border-radius:0 22px 22px 0}
.th-bud-s:before,.th-bud-s:after{content:"";position:absolute;left:-14px;width:24px;height:24px;border-radius:50%;background:#fff;border:2px solid #6e1820}.th-bud-s:before{top:-14px}.th-bud-s:after{bottom:-14px}
.th-bud-s small{display:block;font-size:.7rem;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#6e1820}.th-bud-s b{display:block;font-size:1.9rem;color:#a3242c;margin-top:4px;letter-spacing:-.01em}
.th-bud-s em{display:block;font-style:normal;font-size:.85rem;color:#4b5563}
.th-bud-go{display:flex;justify-content:center;align-items:center;gap:8px;background:#a3242c;color:#fff;font-weight:800;font-size:1rem;border-radius:14px;padding:12px 18px;box-shadow:0 3px 0 #d4a017}.th-bud-go i{font-style:normal}
@media(max-width:760px){.th-bud{grid-template-columns:1fr}.th-bud-m{border-right:2px solid #6e1820;border-radius:22px 22px 0 0;padding:20px 18px}.th-bud-h{font-size:1.35rem}
.th-bud-s{border-left:2px solid #6e1820;border-top:3px dashed #6e1820;border-radius:0 0 22px 22px;padding:18px}.th-bud-s:before,.th-bud-s:after{display:none}}
"""


# The floating "Trip planner" ticket (16 Dec 2026, B306, owner: "we need to have something like this on Thailand page"),
# the Thai version of w92's Japan button: bottom-left (Packy is bottom-right), shows after a little scrolling, hides
# while the banner above (.th-bud) or the hero's visa button is on screen; opens /thailand-budget?src=float_budget,
# GA4 budget_float (status = the page).
RECEIPT = ('<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><path d="M16 6h32v52l-6-4-5 4-5-4-5 4-5-4-6 4z" '
           'fill="#fff" stroke="#6e1820" stroke-width="3" stroke-linejoin="round"/><path d="M22 18h20M22 26h20M22 34h12" fill="none" '
           'stroke="#6e1820" stroke-width="3" stroke-linecap="round"/><text x="32" y="50" text-anchor="middle" font-size="13" '
           'font-weight="800" fill="#a3242c">&#3647;</text></svg>')

FLOAT = """<style>
.th-bf{position:fixed;left:16px;bottom:calc(16px + env(safe-area-inset-bottom,0px));z-index:99;display:flex;align-items:stretch;
 width:160px;height:54px;box-sizing:border-box;text-decoration:none;color:#3a0f14;font:800 14px/1.1 "DM Sans",sans-serif;
 filter:drop-shadow(0 4px 10px rgba(110,24,32,.18));opacity:0;transform:translateY(16px);pointer-events:none;transition:opacity .25s,transform .25s}
.th-bf.on{opacity:1;transform:none;pointer-events:auto}
.th-bf .m{flex:1;display:flex;align-items:center;gap:7px;min-width:0;background:#fff;border:2px solid #6e1820;border-right:0;border-radius:16px 0 0 16px;padding:0 6px 0 5px}
.th-bf .m i{font-style:normal;flex:0 0 auto;display:flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:10px;background:#fbe3dc;padding:6px;box-sizing:border-box}
.th-bf .m i svg{width:100%;height:100%}
.th-bf .s{flex:0 0 auto;display:flex;align-items:center;justify-content:center;width:30px;background:linear-gradient(160deg,#f6d57a 0%,#fbe3dc 60%,#d9efe8 100%);
 border:2px solid #6e1820;border-left:2px dashed #6e1820;border-radius:0 16px 16px 0;font-size:17px}
.th-bf:hover .s{background:#a3242c;color:#fff}.th-bf:focus-visible{outline:3px solid #d4a017;outline-offset:3px;border-radius:16px}
@media (max-width:600px){.th-bf{left:12px}}
@media print{.th-bf{display:none!important}}
@media (prefers-reduced-motion:reduce){.th-bf{transition:none}}
</style>
<a class="th-bf" id="thBf" href="/thailand-budget?src=float_budget" aria-label="My Thailand trip planner: work out what your trip costs"><span class="m"><i aria-hidden="true">@@RECEIPT@@</i><span>Trip planner</span></span><span class="s" aria-hidden="true">&rarr;</span></a>
<script>(function(){var b=document.getElementById('thBf');if(!b)return;var vis={};
function hide(){for(var k in vis)if(vis[k])return true;return false}
function upd(){b.classList.toggle('on',scrollY>150&&!hide());
 var k=document.querySelector('.pk-fab');if(k&&!k.hidden){var r=k.getBoundingClientRect();if(r.width){b.style.width=Math.max(150,Math.round(r.width))+'px';b.style.height=Math.round(r.height)+'px';}}}
['.th-bud','#thCta'].forEach(function(q){var t=document.querySelector(q);if(t&&'IntersectionObserver' in window)new IntersectionObserver(function(e){vis[q]=e[0].isIntersecting;upd()}).observe(t)});
addEventListener('scroll',upd,{passive:true});addEventListener('resize',upd);setTimeout(upd,1500);upd();
b.addEventListener('click',function(){try{if(window.gtag)gtag('event','budget_float',{event_category:'navigation',status:location.pathname})}catch(e){}});})();</script>
""".replace("@@RECEIPT@@", RECEIPT)
