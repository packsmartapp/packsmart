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
# Fuku, the hub's lucky cat (maneki-neko, a money charm, holding a koban coin), waves from the ticket stub (owner, 29 Nov)
CAT = '<svg viewBox="40 20 140 165" aria-hidden="true" focusable="false"><ellipse cx="100" cy="168" rx="52" ry="12" fill="#F2D7DC"/><rect x="52" y="96" width="96" height="74" rx="40" fill="#fff" stroke="#0f0f23" stroke-width="3"/><path d="M60 64l-6-34 30 20M140 64l6-34-30 20" fill="#fff" stroke="#0f0f23" stroke-width="3" stroke-linejoin="round"/><path d="M58 32l18 14M142 32l-18 14" stroke="#F49AB0" stroke-width="6" stroke-linecap="round"/><ellipse cx="100" cy="78" rx="50" ry="40" fill="#fff" stroke="#0f0f23" stroke-width="3"/><path d="M70 76q8-8 16 0M114 76q8-8 16 0" fill="none" stroke="#0f0f23" stroke-width="4" stroke-linecap="round"/><path d="M94 90q6 5 12 0" fill="none" stroke="#0f0f23" stroke-width="3" stroke-linecap="round"/><circle cx="100" cy="87" r="3" fill="#E94560"/><path d="M62 86h-18M62 92h-16M138 86h18M138 92h16" stroke="#0f0f23" stroke-width="2"/><circle cx="124" cy="42" r="10" fill="#E94560"/><circle cx="76" cy="46" r="7" fill="#26335c"/><path d="M60 118c30 10 50 10 80 0" stroke="#E94560" stroke-width="9" fill="none"/><circle cx="100" cy="132" r="9" fill="#F5C542" stroke="#0f0f23" stroke-width="2"/><ellipse cx="100" cy="152" rx="30" ry="12" fill="#F5C542" stroke="#0f0f23" stroke-width="2"/><text x="100" y="157" font-size="12" text-anchor="middle" font-weight="800" fill="#0f0f23">千万両</text><g class="jp-bud-paw"><path d="M146 112q22-10 18-46" stroke="#0f0f23" stroke-width="3" fill="#fff"/><ellipse cx="162" cy="62" rx="15" ry="17" fill="#fff" stroke="#0f0f23" stroke-width="3"/><path d="M156 56v8M162 54v10M168 56v8" stroke="#F49AB0" stroke-width="2" stroke-linecap="round"/></g></svg>'

def html(src, extra=''):
    return ('<a class="jp-bud" href="/japan-budget?src=' + src + '"' + extra + '>'
    '<span class="jp-bud-m"><span class="jp-bud-k">Trip cost calculator</span>'
    '<b class="jp-bud-h">What will your Japan trip cost?</b>'
    '<span class="jp-bud-p">A few quick taps, one live total. Every price says where it comes from.</span>'
    '<span class="jp-bud-r">' + _bud_steps() + '</span></span>'
    '<span class="jp-bud-s"><span><small>Example · 4 people · 9 nights</small><b>About ¥748,000</b></span><span class="jp-bud-cat" aria-hidden="true">' + CAT + '</span><span class="jp-bud-go">Work out mine <i aria-hidden="true">→</i></span></span></a>')

CSS = """.jp-bud{display:grid;grid-template-columns:minmax(0,1fr) 270px;margin:0 0 22px;border-radius:22px;text-decoration:none;color:#0f0f23;box-shadow:0 12px 30px rgba(15,15,35,.15);transition:transform .15s}
.jp-bud:hover{transform:translateY(-2px)}
.jp-bud-m{display:flex;flex-direction:column;gap:8px;background:#fff;padding:24px 28px;border:2px solid #1e2433;border-right:0;border-radius:22px 0 0 22px}
.jp-bud-k{align-self:flex-start;font-size:.72rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#FFE66D;background:#1e2433;border-radius:999px;padding:4px 10px}
.jp-bud-h{font-size:1.6rem;line-height:1.15;letter-spacing:-.01em}.jp-bud-p{color:#4b5563;line-height:1.5}
.jp-bud-r{display:flex;flex-wrap:wrap;align-items:center;gap:8px 6px;margin-top:6px}.jp-bud-r>i{font-style:normal;font-weight:800;color:#c0c4cc}.jp-bud-t{display:inline-flex;align-items:center;gap:7px;font-weight:700;font-size:.86rem;color:#1e2433;background:#fff;border:2px solid #efece4;border-radius:16px;padding:6px 12px 6px 6px;white-space:nowrap}.jp-bud-ti{display:inline-flex;width:26px;height:26px;padding:3px;box-sizing:border-box;border-radius:8px;background:#f6f3ec}.jp-bud-ti svg{width:100%;height:100%}.jp-bud-end{background:#FFE4EA;border-color:#F49AB0;box-shadow:0 3px 0 #E94560}.jp-bud-end .jp-bud-ti{background:#fff}@media(max-width:760px){.jp-bud-r>i{display:none}.jp-bud-t{font-size:.8rem;padding:5px 10px 5px 5px}.jp-bud-ti{width:22px;height:22px;padding:2px}}
.jp-bud-s{position:relative;display:flex;flex-direction:column;justify-content:space-between;gap:14px;background:linear-gradient(160deg,#FFF3D1 0%,#FFE4EA 55%,#E3F7F1 100%);padding:24px 22px;border:2px solid #1e2433;border-left:3px dashed #1e2433;border-radius:0 22px 22px 0}
.jp-bud-s:before,.jp-bud-s:after{content:"";position:absolute;left:-14px;width:24px;height:24px;border-radius:50%;background:var(--bud-hole,#fff);border:2px solid #1e2433}.jp-bud-s:before{top:-14px}.jp-bud-s:after{bottom:-14px}
.jp-bud-s small{display:block;font-size:.7rem;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#1e2433}.jp-bud-s b{display:block;font-size:1.55rem;color:#1e2433;margin-top:4px}
.jp-bud-go{display:flex;justify-content:center;align-items:center;gap:8px;background:#1e2433;color:#fff;font-weight:800;font-size:1rem;border-radius:14px;padding:12px 18px}.jp-bud-go i{font-style:normal;display:inline-block;animation:jpBudNudge 1.8s ease-in-out infinite}.jp-bud:hover .jp-bud-go{background:#E94560}
.jp-bud-cat{align-self:center;width:84px;margin:-6px 0;filter:drop-shadow(0 4px 6px rgba(15,15,35,.15));pointer-events:none}.jp-bud-cat svg{display:block;width:100%;height:auto}
.jp-bud-paw{transform-box:view-box;transform-origin:146px 112px;animation:jpBudWave 2.4s ease-in-out infinite}.jp-bud:hover .jp-bud-paw{animation-duration:.8s}
@keyframes jpBudWave{0%,55%,100%{transform:rotate(0)}65%{transform:rotate(-16deg)}75%{transform:rotate(4deg)}85%{transform:rotate(-12deg)}}
@keyframes jpBudNudge{0%,60%,100%{transform:none}75%{transform:translateX(4px)}}
@media (prefers-reduced-motion:reduce){.jp-bud-paw,.jp-bud-go i{animation:none}}
@media(max-width:760px){.jp-bud{grid-template-columns:1fr}.jp-bud-m{border-right:2px solid #1e2433;border-radius:22px 22px 0 0;padding:20px 18px}.jp-bud-h{font-size:1.35rem}
.jp-bud-s{border-left:2px solid #1e2433;border-top:3px dashed #1e2433;border-radius:0 0 22px 22px;padding:18px}.jp-bud-cat{position:absolute;right:14px;top:12px;width:64px;margin:0}.jp-bud-s:before,.jp-bud-s:after{display:none}}
"""
