"""budget_banner_kr: the "What will your South Korea trip cost?" banner for /south-korea (w218), linking the trip cost
calculator /south-korea-budget (w221), 17 Dec 2026, B347. Made from the Thailand one (budget_banner_th.py), in the
Korea colours: a white ticket with a blue edge and a pale blue-to-red stub. The example total is the
calculator's own opening state, worked out by tools/korea_prices.py. Not a page; it lives in tools/.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import korea_prices as P  # noqa: E402
import tile_icons  # noqa: E402

STEPS = [("passport", "Who"), ("calendar", "Nights"), ("house", "Your stay"), ("landmark", "Palaces"),
         ("train", "Trains"), ("ticket", "Total")]


def html(src):
    route = '<i aria-hidden="true">›</i>'.join(
        '<span class="kr-bud-t"><span class="kr-bud-ti" aria-hidden="true">%s</span>%s</span>' % (tile_icons.DRAW[ic], t)
        for ic, t in STEPS)
    e = P.EXAMPLE
    nights = sum(e["n"].values())
    return ('<a class="kr-bud" href="/south-korea-budget?src=%s">'
            '<span class="kr-bud-m"><span class="kr-bud-k">Trip cost calculator</span>'
            '<b class="kr-bud-h">What will your South Korea trip cost?</b>'
            '<span class="kr-bud-p">Seoul&rsquo;s palaces and towers, the airport train and the rail and subway passes at their official prices, '
            'plus your own hotel, food and flights. Every price says where it comes from.</span>'
            '<span class="kr-bud-r">%s</span></span>'
            '<span class="kr-bud-s"><span><small>Example &middot; %d people &middot; %d nights</small><b>&#8361;%s</b>'
            '<em>in official fees and fares</em></span>'
            '<span class="kr-bud-go">Work out mine <i aria-hidden="true">→</i></span></span></a>') % (
        src, route, e["ad"] + e["se"] + e["te"] + e["ch"] + e["u7"], nights, format(P.example_total(), ","))


CSS = """.kr-bud{display:grid;grid-template-columns:minmax(0,1fr) 260px;margin:26px 0 8px;border-radius:22px;text-decoration:none;color:#0f0f23;box-shadow:0 12px 30px rgba(23,58,106,.16);transition:transform .15s}
.kr-bud:hover{transform:translateY(-2px)}
.kr-bud-m{display:flex;flex-direction:column;gap:8px;background:#fff;padding:24px 28px;border:2px solid #173a6a;border-right:0;border-radius:22px 0 0 22px;min-width:0}
.kr-bud-k{align-self:flex-start;font-size:.72rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#cfe0f5;background:#1f4e8c;border-radius:999px;padding:4px 10px}
.kr-bud-h{font-size:1.6rem;line-height:1.15;letter-spacing:-.01em}.kr-bud-p{color:#4b5563;line-height:1.5}
.kr-bud-r{display:flex;flex-wrap:wrap;align-items:center;gap:8px 6px;margin-top:6px}.kr-bud-r>i{font-style:normal;font-weight:800;color:#c9d6ea}
.kr-bud-t{display:inline-flex;align-items:center;gap:6px;font-weight:700;font-size:.84rem;color:#173a6a;background:#eef2f8;border:1.5px solid #c9d6ea;border-radius:999px;padding:4px 10px 4px 5px}
.kr-bud-ti{display:inline-block;width:24px;height:24px}.kr-bud-ti svg{width:24px;height:24px;display:block}
.kr-bud-s{position:relative;display:flex;flex-direction:column;justify-content:space-between;gap:14px;background:linear-gradient(160deg,#f3f6fb 0%,#e3ecf7 55%,#f6e3e2 100%);padding:24px 22px;border:2px solid #173a6a;border-left:3px dashed #173a6a;border-radius:0 22px 22px 0}
.kr-bud-s:before,.kr-bud-s:after{content:"";position:absolute;left:-14px;width:24px;height:24px;border-radius:50%;background:#fff;border:2px solid #173a6a}.kr-bud-s:before{top:-14px}.kr-bud-s:after{bottom:-14px}
.kr-bud-s small{display:block;font-size:.7rem;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#173a6a}.kr-bud-s b{display:block;font-size:1.9rem;color:#1f4e8c;margin-top:4px;letter-spacing:-.01em}
.kr-bud-s em{display:block;font-style:normal;font-size:.85rem;color:#4b5563}
.kr-bud-go{display:flex;justify-content:center;align-items:center;gap:8px;background:#1f4e8c;color:#fff;font-weight:800;font-size:1rem;border-radius:14px;padding:12px 18px;box-shadow:0 3px 0 #c8312f}.kr-bud-go i{font-style:normal}
@media(max-width:760px){.kr-bud{grid-template-columns:1fr}.kr-bud-m{border-right:2px solid #173a6a;border-radius:22px 22px 0 0;padding:20px 18px}.kr-bud-h{font-size:1.35rem}
.kr-bud-s{border-left:2px solid #173a6a;border-top:3px dashed #173a6a;border-radius:0 0 22px 22px;padding:18px}.kr-bud-s:before,.kr-bud-s:after{display:none}}
"""


# The floating "Trip planner" ticket (17 Dec 2026, B347, as on the Thailand hub since B306),
# the Korean version of w92's Japan button: bottom-left (Packy is bottom-right), shows after a little scrolling, hides
# while the banner above (.kr-bud) or the hero's visa button is on screen; opens /south-korea-budget?src=float_budget,
# GA4 budget_float (status = the page).
RECEIPT = ('<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><path d="M16 6h32v52l-6-4-5 4-5-4-5 4-5-4-6 4z" '
           'fill="#fff" stroke="#173a6a" stroke-width="3" stroke-linejoin="round"/><path d="M22 18h20M22 26h20M22 34h12" fill="none" '
           'stroke="#173a6a" stroke-width="3" stroke-linecap="round"/><text x="32" y="50" text-anchor="middle" font-size="13" '
           'font-weight="800" fill="#1f4e8c">&#8361;</text></svg>')

FLOAT = """<style>
.kr-bf{position:fixed;left:16px;bottom:calc(16px + env(safe-area-inset-bottom,0px));z-index:99;display:flex;align-items:stretch;
 width:160px;height:54px;box-sizing:border-box;text-decoration:none;color:#10213b;font:800 14px/1.1 "DM Sans",sans-serif;
 filter:drop-shadow(0 4px 10px rgba(23,58,106,.18));opacity:0;transform:translateY(16px);pointer-events:none;transition:opacity .25s,transform .25s}
.kr-bf.on{opacity:1;transform:none;pointer-events:auto}
.kr-bf .m{flex:1;display:flex;align-items:center;gap:7px;min-width:0;background:#fff;border:2px solid #173a6a;border-right:0;border-radius:16px 0 0 16px;padding:0 6px 0 5px}
.kr-bf .m i{font-style:normal;flex:0 0 auto;display:flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:10px;background:#e3ecf7;padding:6px;box-sizing:border-box}
.kr-bf .m i svg{width:100%;height:100%}
.kr-bf .s{flex:0 0 auto;display:flex;align-items:center;justify-content:center;width:30px;background:linear-gradient(160deg,#cfe0f5 0%,#e3ecf7 60%,#f6e3e2 100%);
 border:2px solid #173a6a;border-left:2px dashed #173a6a;border-radius:0 16px 16px 0;font-size:17px}
.kr-bf:hover .s{background:#1f4e8c;color:#fff}.kr-bf:focus-visible{outline:3px solid #c8312f;outline-offset:3px;border-radius:16px}
@media (max-width:600px){.kr-bf{left:12px}}
@media print{.kr-bf{display:none!important}}
@media (prefers-reduced-motion:reduce){.kr-bf{transition:none}}
</style>
<a class="kr-bf" id="krBf" href="/south-korea-budget?src=float_budget" aria-label="My South Korea trip planner: work out what your trip costs"><span class="m"><i aria-hidden="true">@@RECEIPT@@</i><span>Trip planner</span></span><span class="s" aria-hidden="true">&rarr;</span></a>
<script>(function(){var b=document.getElementById('krBf');if(!b)return;var vis={};
function hide(){for(var k in vis)if(vis[k])return true;return false}
function upd(){b.classList.toggle('on',scrollY>150&&!hide());
 var k=document.querySelector('.pk-fab');if(k&&!k.hidden){var r=k.getBoundingClientRect();if(r.width){b.style.width=Math.max(150,Math.round(r.width))+'px';b.style.height=Math.round(r.height)+'px';}}}
['.kr-bud','#krCta'].forEach(function(q){var t=document.querySelector(q);if(t&&'IntersectionObserver' in window)new IntersectionObserver(function(e){vis[q]=e[0].isIntersecting;upd()}).observe(t)});
addEventListener('scroll',upd,{passive:true});addEventListener('resize',upd);setTimeout(upd,1500);upd();
b.addEventListener('click',function(){try{if(window.gtag)gtag('event','budget_float',{event_category:'navigation',status:location.pathname})}catch(e){}});})();</script>
""".replace("@@RECEIPT@@", RECEIPT)
