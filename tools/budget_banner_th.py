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
