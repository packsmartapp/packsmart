"""
budget_banner: the "What will your Japan trip cost?" banner for the trip cost calculator (/japan-budget), shaped like a
train ticket (owner's pick, 29 Nov 2026). Used by w73 (the Japan hub) and w87 (the 15 Japan articles), so both stay the
same. The route uses the calculator's own tab buttons, with the icons read from tools/w86_japan_budget.py.
Not a page and not run on its own; it lives in tools/, never under public/.
"""
import json, os, re

ROOT = os.getcwd()

def _bud_steps():
    """The calculator's own tab buttons (icons from tools/w86_japan_budget.py), as the route on the hub banner (owner, 29 Nov)."""
    src = open(os.path.join(ROOT, "tools", "w86_japan_budget.py"), encoding="utf-8").read()
    icons = json.loads(re.search(r"var ICON=window\.__ICON=(\{.*?\});\n", src).group(1))
    steps = [("people", "Travelers"), ("torii", "Cities"), ("hotel", "Stays"), ("plane", "Flight"), ("castle", "Attractions"), ("receipt", "Total")]
    out = []
    for i, (k, t) in enumerate(steps):
        out.append('<span class="jp-bud-t%s"><span class="jp-bud-ti">%s</span>%s</span>' % (" jp-bud-end" if i == len(steps) - 1 else "", icons[k], t))
    return '<i aria-hidden="true">›</i>'.join(out)
def html(src, extra=''):
    return ('<a class="jp-bud" href="/japan-budget?src=' + src + '"' + extra + '>'
    '<span class="jp-bud-m"><span class="jp-bud-k">Trip cost calculator</span>'
    '<b class="jp-bud-h">What will your Japan trip cost?</b>'
    '<span class="jp-bud-p">A few quick taps, one live total. Every price says where it comes from.</span>'
    '<span class="jp-bud-r">' + _bud_steps() + '</span></span>'
    '<span class="jp-bud-s"><span><small>Example · 4 people · 9 nights</small><b>About ¥748,000</b></span><span class="jp-bud-go">Work out mine <i aria-hidden="true">→</i></span></span></a>')

CSS = """.jp-bud{display:grid;grid-template-columns:minmax(0,1fr) 270px;margin:0 0 22px;border-radius:22px;text-decoration:none;color:#0f0f23;box-shadow:0 12px 30px rgba(15,15,35,.15);transition:transform .15s}
.jp-bud:hover{transform:translateY(-2px)}
.jp-bud-m{display:flex;flex-direction:column;gap:8px;background:#fff;padding:24px 28px;border:2px solid #1e2433;border-right:0;border-radius:22px 0 0 22px}
.jp-bud-k{align-self:flex-start;font-size:.72rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#FFE66D;background:#1e2433;border-radius:999px;padding:4px 10px}
.jp-bud-h{font-size:1.6rem;line-height:1.15;letter-spacing:-.01em}.jp-bud-p{color:#4b5563;line-height:1.5}
.jp-bud-r{display:flex;flex-wrap:wrap;align-items:center;gap:8px 6px;margin-top:6px}.jp-bud-r>i{font-style:normal;font-weight:800;color:#c0c4cc}.jp-bud-t{display:inline-flex;align-items:center;gap:7px;font-weight:700;font-size:.86rem;color:#1e2433;background:#fff;border:2px solid #efece4;border-radius:16px;padding:6px 12px 6px 6px;white-space:nowrap}.jp-bud-ti{display:inline-flex;width:26px;height:26px;padding:3px;box-sizing:border-box;border-radius:8px;background:#f6f3ec}.jp-bud-ti svg{width:100%;height:100%}.jp-bud-end{background:#FFE4EA;border-color:#F49AB0;box-shadow:0 3px 0 #E94560}.jp-bud-end .jp-bud-ti{background:#fff}@media(max-width:760px){.jp-bud-r>i{display:none}.jp-bud-t{font-size:.8rem;padding:5px 10px 5px 5px}.jp-bud-ti{width:22px;height:22px;padding:2px}}
.jp-bud-s{position:relative;display:flex;flex-direction:column;justify-content:space-between;gap:14px;background:linear-gradient(160deg,#FFF3D1 0%,#FFE4EA 55%,#E3F7F1 100%);padding:24px 22px;border:2px solid #1e2433;border-left:3px dashed #1e2433;border-radius:0 22px 22px 0}
.jp-bud-s:before,.jp-bud-s:after{content:"";position:absolute;left:-14px;width:24px;height:24px;border-radius:50%;background:var(--bud-hole,#fff);border:2px solid #1e2433}.jp-bud-s:before{top:-14px}.jp-bud-s:after{bottom:-14px}
.jp-bud-s small{display:block;font-size:.7rem;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#1e2433}.jp-bud-s b{display:block;font-size:1.55rem;color:#1e2433;margin-top:4px}
.jp-bud-go{position:relative;overflow:hidden;isolation:isolate;animation:jpBudRing 3.2s ease-out infinite;display:flex;justify-content:center;align-items:center;gap:8px;background:#1e2433;color:#fff;font-weight:800;font-size:1rem;border-radius:14px;padding:12px 18px}.jp-bud-go i{font-style:normal;display:inline-block;animation:jpBudNudge 3.2s ease-in-out infinite}.jp-bud:hover .jp-bud-go{background:#E94560}
.jp-bud-go:before{content:"";position:absolute;top:0;bottom:0;left:-60%;width:45%;z-index:-1;background:linear-gradient(100deg,transparent,rgba(255,255,255,.35),transparent);transform:skewX(-20deg);animation:jpBudShine 3.2s ease-in-out infinite}
@keyframes jpBudShine{0%,55%{left:-60%}80%,100%{left:130%}}
@keyframes jpBudRing{0%,50%{box-shadow:0 0 0 0 rgba(233,69,96,.45)}75%{box-shadow:0 0 0 10px rgba(233,69,96,0)}100%{box-shadow:0 0 0 0 rgba(233,69,96,0)}}
@keyframes jpBudNudge{0%,55%,100%{transform:none}65%{transform:translateX(5px)}75%{transform:none}85%{transform:translateX(5px)}}
@media (prefers-reduced-motion:reduce){.jp-bud-go,.jp-bud-go i,.jp-bud-go:before{animation:none}}
@media(max-width:760px){.jp-bud{grid-template-columns:1fr}.jp-bud-m{border-right:2px solid #1e2433;border-radius:22px 22px 0 0;padding:20px 18px}.jp-bud-h{font-size:1.35rem}
.jp-bud-s{border-left:2px solid #1e2433;border-top:3px dashed #1e2433;border-radius:0 0 22px 22px;padding:18px}.jp-bud-s:before,.jp-bud-s:after{display:none}}
"""
