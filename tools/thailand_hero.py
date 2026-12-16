"""thailand_hero: the "Welcome to Thailand" hero of /thailand (w205), 16 Dec 2026, B304.

Owner, 16 Dec 2026, with a screenshot of the /japan hub's hero: "Can you design the Thailand page like this". So the
same parts as Japan's (w73), drawn for Thailand, sharing no code with it: a greeting pill (ยินดีต้อนรับ, "Yindee ton
rap"), "Welcome to Thailand" in a display serif, the lead with "How we check", one main button (the visa check, in
10 seconds), Packy's hello bubble ("Sawasdee!"), live chips (the time in Thailand, Bangkok and Chiang Mai weather from
/api/weather, the season), and on the right a drawn temple by the river (an ordination hall, a white stupa, a
long-tail boat, lotus) that the reader can see through Thailand's three seasons: cool, hot and rainy. The seasons and
their wording come from the Tourism Authority of Thailand and the Thai Meteorological Department, as in
docs/research/thailand/money-safety-sources.md and the hub's "When to go" cards. ?season=cool|hot|rainy previews one.
Not a page; it lives in tools/.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def packy_face():
    js = open(os.path.join(ROOT, "public", "packy.js"), encoding="utf-8").read()
    m = re.search(r"var FACE = ((?:'[^']*'\s*\+?\s*)+);", js)
    if not m:
        raise SystemExit("thailand_hero: Packy's face (var FACE) not found in public/packy.js")
    return "".join(re.findall(r"'([^']*)'", m.group(1)))


def _palm(x, y, s=1.0, flip=False):
    k = -1 if flip else 1
    t = ('<path d="M{x} {y} q{a} -40 {b} -78" stroke="#6b4a2b" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
         .format(x=x, y=y, a=6 * k * s, b=10 * k * s, w=5 * s))
    cx, cy = x + 10 * k * s, y - 78 * s
    fr = ""
    for dx, dy in ((-34, 6), (-24, -14), (0, -22), (24, -14), (34, 8), (14, 14), (-16, 14)):
        fr += ('<path class="pf" d="M{cx} {cy} q{qx} {qy} {ex} {ey}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
               .format(cx=cx, cy=cy, qx=dx * .5 * s, qy=(dy - 14) * s, ex=dx * s, ey=dy * s, w=5 * s))
    return t + fr


SCENE = ('<svg class="thh-svg" viewBox="0 0 520 320" xmlns="http://www.w3.org/2000/svg" role="img" '
         'aria-label="A drawn Thai temple and white stupa by a river, with a long-tail boat and lotus flowers">'
         '<defs><linearGradient id="thhSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="sk0"/><stop offset="1" class="sk1"/></linearGradient>'
         '<linearGradient id="thhWater" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="wt0"/><stop offset="1" class="wt1"/></linearGradient>'
         '<clipPath id="thhArch"><path d="M12 320 V122 C12 62 118 32 260 4 C402 32 508 62 508 122 V320 Z"/></clipPath><radialGradient id="thhGlow"><stop offset="0" stop-color="#fff6c9" stop-opacity=".9"/><stop offset="1" stop-color="#fff6c9" stop-opacity="0"/></radialGradient></defs>'
         '<g clip-path="url(#thhArch)"><rect width="520" height="250" fill="url(#thhSky)"/>'
         '<g class="sun"><circle cx="410" cy="96" r="70" fill="url(#thhGlow)"/><circle cx="410" cy="96" r="30" class="sunc"/></g>'
         '<g class="cl"><path d="M60 70 q10 -22 32 -14 q12 -18 32 -4 q22 -2 22 18 z" fill="#fff" opacity=".85"/>'
         '<path d="M300 50 q8 -16 26 -10 q10 -14 26 -2 q18 0 18 14 z" fill="#fff" opacity=".75"/></g>'
         '<g class="rc"><path d="M20 80 q14 -30 44 -20 q16 -26 46 -8 q30 -4 32 24 z"/><path d="M200 60 q14 -28 42 -18 q18 -24 46 -6 q30 -2 30 24 z"/>'
         '<path d="M360 74 q12 -26 40 -16 q16 -22 42 -4 q28 0 30 22 z"/></g>'
         '<path class="hl" d="M0 214 Q70 186 150 204 T310 198 T520 192 V250 H0z"/>'
         # the white stupa (chedi)
         '<g class="chedi"><rect x="350" y="214" width="84" height="12" fill="#efe3cf"/><rect x="358" y="204" width="68" height="12" fill="#f8f1e4"/>'
         '<path d="M362 204 Q362 164 392 154 Q422 164 422 204z" fill="#fbf7ef" stroke="#e2d3b6" stroke-width="2"/>'
         '<rect x="383" y="142" width="18" height="12" fill="#f8f1e4" stroke="#e2d3b6" stroke-width="1.5"/>'
         '<path d="M386 142 L398 142 L392 84z" fill="#d4a017"/>'
         '<path d="M387 132 h10 M388 122 h8 M389 112 h6 M390 102 h4" stroke="#a87a0c" stroke-width="1.5"/></g>'
         # the ordination hall (ubosot): platform, white walls, two red roof tiers with green trim, a gold gable and finials
         '<g class="wat"><rect x="104" y="214" width="214" height="14" fill="#efe3cf"/><rect x="96" y="226" width="230" height="8" fill="#e2d3b6"/>'
         '<rect x="128" y="168" width="166" height="46" fill="#fbf4e6"/>'
         '<path d="M136 172 v42 M158 172 v42 M264 172 v42 M286 172 v42" stroke="#e8d7b6" stroke-width="5"/>'
         '<path d="M196 214 v-26 a15 15 0 0 1 30 0 v26z" fill="#8a5a12"/><path d="M211 214 v-40" stroke="#d4a017" stroke-width="2"/>'
         '<path d="M150 214 v-18 a8 8 0 0 1 16 0 v18z M256 214 v-18 a8 8 0 0 1 16 0 v18z" fill="#8a5a12"/>'
         '<path d="M112 172 L310 172 L288 138 L134 138z" fill="#b3262e"/><path d="M112 172 L310 172 L307 167 L115 167z" fill="#2e7d5b"/>'
         '<path d="M134 138 L288 138 L268 106 L154 106z" fill="#c4352d"/><path d="M134 138 L288 138 L285 133 L137 133z" fill="#2e7d5b"/>'
         '<path d="M170 106 L252 106 L211 66z" fill="#c4352d" stroke="#d4a017" stroke-width="4" stroke-linejoin="round"/>'
         '<path d="M188 100 L234 100 L211 78z" fill="none" stroke="#d4a017" stroke-width="2"/>'
         '<path d="M211 66 q2 -16 12 -18" stroke="#d4a017" stroke-width="4" fill="none" stroke-linecap="round"/>'
         '<path d="M112 172 q-10 -2 -12 -14 M310 172 q10 -2 12 -14 M134 138 q-9 -2 -11 -12 M288 138 q9 -2 11 -12 M154 106 q-8 -2 -10 -11 M268 106 q8 -2 10 -11" '
         'stroke="#d4a017" stroke-width="4" fill="none" stroke-linecap="round"/></g>'
         + _palm(46, 236, 1.0) + _palm(78, 240, .8) + _palm(486, 238, .95, True) +
         '<rect y="234" width="520" height="86" fill="url(#thhWater)"/>'
         '<path class="rf" d="M130 252 h150 M150 264 h110 M360 252 h70 M372 264 h46 M40 276 h60 M420 284 h70" stroke="#fff" stroke-width="2.5" stroke-linecap="round" opacity=".55"/>'
         # long-tail boat with a garland on the prow
         '<g class="boat"><path d="M236 288 q60 12 140 -4 l-10 12 q-62 10 -124 0z" fill="#7a3f1d"/><path d="M236 288 q-12 -12 -6 -26" stroke="#7a3f1d" stroke-width="5" fill="none" stroke-linecap="round"/>'
         '<path d="M231 266 l6 8 l-8 4" stroke="#f39c12" stroke-width="3" fill="none"/><circle cx="233" cy="272" r="3" fill="#e94560"/>'
         '<path d="M290 286 v-16 h60 v14" stroke="#5a2e14" stroke-width="3" fill="none"/><path d="M286 272 h68 l-6 -8 h-56z" fill="#1f7a6a"/>'
         '<path d="M376 284 l30 10" stroke="#555" stroke-width="3" stroke-linecap="round"/></g>'
         # lotus in the foreground
         '<g class="lotus"><ellipse cx="70" cy="300" rx="26" ry="6" fill="#3f8f6a"/><ellipse cx="470" cy="304" rx="28" ry="6" fill="#3f8f6a"/>'
         '<path d="M70 296 q-8 -10 0 -20 q8 10 0 20z M70 296 q-14 -4 -16 -14 q12 0 16 14z M70 296 q14 -4 16 -14 q-12 0 -16 14z" fill="#f2a6be" stroke="#d9768f" stroke-width="1"/>'
         '<path d="M470 300 q-7 -9 0 -18 q7 9 0 18z M470 300 q-12 -4 -14 -12 q10 0 14 12z M470 300 q12 -4 14 -12 q-10 0 -14 12z" fill="#f7c2d2" stroke="#d9768f" stroke-width="1"/></g>'
         '<g class="rn" stroke="#dfe8ee" stroke-width="2" stroke-linecap="round" opacity=".8">'
         + "".join('<path d="M%d %d l-8 18"/>' % (x, y) for x, y in
                   ((30, 100), (90, 130), (150, 96), (210, 140), (270, 110), (330, 136), (390, 100), (450, 128), (500, 104),
                    (60, 170), (180, 176), (300, 168), (420, 176), (120, 60), (240, 70), (360, 64), (480, 60)))
         + '</g></g><path d="M12 320 V122 C12 62 118 32 260 4 C402 32 508 62 508 122 V320 Z" fill="none" stroke="#d4a017" stroke-width="6"/>'
         '<path d="M24 320 V126 C24 72 124 44 260 18 C396 44 496 72 496 126 V320" fill="none" stroke="#a3242c" stroke-width="2" opacity=".55"/></svg>')

# Thailand's seasons, from the Tourism Authority of Thailand (the hub's "When to go" cards)
SEASONS = [("cool", "Cool", "🌤️", "Nov to Feb"), ("hot", "Hot", "☀️", "Mar to May"), ("rainy", "Rainy", "🌧️", "May to Oct")]

CSS = """
/* the hero (tools/thailand_hero.py), after the /japan hub's: light ground, greeting pill, a serif "Welcome to
   Thailand", one main button, Packy's hello, live chips, and a drawn temple that changes with the season */
.thh{position:relative;padding:96px max(5vw,16px) 26px;color:#0f0f23;background-color:#fff6ee;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='44' height='44'%3E%3Cg fill='none' stroke='%23e9b9a6' stroke-width='1.2' opacity='.55'%3E%3Cpath d='M22 6 C28 13 28 21 22 27 C16 21 16 13 22 6z'/%3E%3Cpath d='M22 27 C14 25 10 20 9 14 M22 27 C30 25 34 20 35 14'/%3E%3Cpath d='M0 44 l4 -4 l4 4 l-4 4z M44 44 l-4 -4 l-4 4 l4 4z M0 0 l4 4 l4 -4 M36 0 l4 4 l4 -4'/%3E%3C/g%3E%3C/svg%3E")}
.thh-in{max-width:1100px;margin:0 auto;display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:1.2rem;align-items:center}
.thh-text{min-width:0}
.thh-bc{margin:0 0 12px;font-size:.82rem;color:#6b7280}.thh-bc a{color:#6b7280;text-decoration:none}.thh-bc span{margin:0 6px;color:#b0b6c3}
.thh-kick{display:inline-flex;align-items:center;gap:8px;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;background:#fff;color:#a3242c;border:1px solid #efcfc4;border-radius:999px;padding:6px 14px;box-shadow:0 4px 14px rgba(163,36,44,.08)}
.thh-kick span[lang=th]{font-family:'Sarabun','Noto Sans Thai',sans-serif;letter-spacing:0;font-size:.95rem;text-transform:none}
.thh h1{font-family:'Instrument Serif',Georgia,serif;font-weight:400;font-size:clamp(3rem,6.4vw,4.6rem);line-height:1;letter-spacing:-.01em;margin:.7rem 0 .6rem;color:#0f0f23}
.thh h1 em{font-style:italic;color:#a3242c}
.thh-lead{font-size:1.12rem;line-height:1.6;max-width:640px;color:#3f4a5c;margin:0 0 1.2rem}
.thh-lead a{color:#3f4a5c}
.thh-cta{display:flex;align-items:center;gap:14px;max-width:640px;background:#1d1838;color:#fff;text-decoration:none;border-radius:18px;padding:16px 20px;box-shadow:0 5px 0 #d4a017,0 12px 26px rgba(29,24,56,.25);margin:0 0 1.2rem;transition:transform .15s}
.thh-cta:hover{transform:translateY(-2px)}
.thh-cta .ic{flex:none;width:40px;height:40px}.thh-cta .ic svg{width:40px;height:40px;display:block}
.thh-cta b{display:block;font-size:1.15rem}.thh-cta small{display:block;font-size:.92rem;color:#d9d4ea;margin-top:2px}
.thh-cta>i{margin-left:auto;font-style:normal;font-weight:800;font-size:1.4rem;color:#f6d57a}
.thh-hello{display:flex;align-items:center;gap:10px;background:none;border:0;padding:0;color:#0f0f23;font:inherit;cursor:pointer;text-align:left;margin:0 0 1.1rem}
.thh-hello .av{flex:none;width:50px;height:50px;background:#fff;border-radius:14px;padding:3px;box-shadow:0 6px 18px rgba(163,36,44,.18)}.thh-hello .av svg{width:100%;height:100%;display:block}
.thh-hello .bub{background:#fff;border-radius:16px 16px 16px 4px;padding:10px 15px;font-weight:600;font-size:.98rem;box-shadow:0 6px 18px rgba(163,36,44,.12)}
.thh-hello .bub b{color:#a3242c}
.thh-live{display:flex;flex-wrap:wrap;gap:8px}
.thh-live span{display:inline-flex;align-items:center;gap:6px;font-size:.88rem;font-weight:700;background:#fff;color:#0f0f23;border:1px solid #efcfc4;border-radius:999px;padding:7px 13px}
.thh-live span[hidden]{display:none}
.thh-scene{position:relative;min-width:0}
.thh-svg{display:block;width:100%;height:auto;filter:drop-shadow(0 10px 22px rgba(110,24,32,.18))}
.thh-scene .th-stamp{position:absolute;left:-2%;top:-4%;z-index:2}
.thh-seasons{display:flex;justify-content:center;align-items:center;gap:12px;margin-top:6px}
.thh-seasons small{font-size:.7rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#1f7a6a;text-align:right;line-height:1.35;width:160px}
.thh-seasons small i{font-style:normal;color:#a3242c}
.thh-srow{display:inline-flex;align-items:center;gap:4px;background:rgba(255,255,255,.95);border:1px solid #bfe0d6;border-radius:999px;padding:3px;box-shadow:0 6px 16px rgba(31,122,106,.12)}
.thh-srow button{width:30px;height:30px;border:0;border-radius:50%;background:#e6f4ef;color:#1f7a6a;font-size:1.25rem;line-height:1;font-weight:800;cursor:pointer}
.thh-srow button:hover{background:#1f7a6a;color:#fff}
.thh-srow b{min-width:132px;text-align:center;font-size:.95rem;padding:0 6px}
/* the seasons */
.thh-scene .sk0{stop-color:#8fcbef}.thh-scene .sk1{stop-color:#e6f3fa}.thh-scene .wt0{stop-color:#4f9fb3}.thh-scene .wt1{stop-color:#2f7890}
.thh-scene .sunc{fill:#ffe9a6}.thh-scene .hl{fill:#7fae8f}.thh-scene .pf{stroke:#2f7a4f}
.thh-scene .rc,.thh-scene .rn{display:none}
.thh-scene[data-season=hot] .sk0{stop-color:#f6a94a}.thh-scene[data-season=hot] .sk1{stop-color:#fde6b0}
.thh-scene[data-season=hot] .sunc{fill:#ffd257}.thh-scene[data-season=hot] .hl{fill:#b5a36a}.thh-scene[data-season=hot] .cl{opacity:.35}
.thh-scene[data-season=hot] .wt0{stop-color:#4aa7b0}
.thh-scene[data-season=rainy] .sk0{stop-color:#7d8d9c}.thh-scene[data-season=rainy] .sk1{stop-color:#c8d2da}
.thh-scene[data-season=rainy] .sun,.thh-scene[data-season=rainy] .cl{display:none}.thh-scene[data-season=rainy] .rc{display:inline;fill:#6f7c88}
.thh-scene[data-season=rainy] .rn{display:inline}.thh-scene[data-season=rainy] .hl{fill:#4f9a6a}.thh-scene[data-season=rainy] .pf{stroke:#1f6b3e}
.thh-scene[data-season=rainy] .wt0{stop-color:#4b7f8c}.thh-scene[data-season=rainy] .wt1{stop-color:#2e5d6c}
.thh-svg .boat{animation:thhBob 4s ease-in-out infinite}.thh-svg .cl{animation:thhDrift 22s ease-in-out infinite alternate}
.thh-svg .rn{animation:thhRain .8s linear infinite}
@keyframes thhBob{50%{transform:translateY(3px)}}@keyframes thhDrift{to{transform:translateX(26px)}}@keyframes thhRain{to{transform:translate(-8px,18px)}}
@media (prefers-reduced-motion:reduce){.thh-svg .boat,.thh-svg .cl,.thh-svg .rn{animation:none}}
@media (min-width:1024px){.thh{background:none}.thh-in{max-width:852px}}
@media (min-width:1500px){.thh-in{max-width:1272px}}
@media (min-width:1024px) and (max-width:1499px){.thh-in{grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr)}.thh h1{font-size:3.1rem}.thh-lead{font-size:1.02rem}.thh-seasons small{display:none}}
@media (max-width:900px){.thh-in{grid-template-columns:1fr}.thh-scene{order:-1;max-width:520px;margin:0 auto;width:100%}}
@media (max-width:600px){.thh{padding-top:84px}.thh h1{font-size:2.9rem}.thh-lead{font-size:1rem}.thh-cta{padding:14px 16px}.thh-cta b{font-size:1.02rem}.thh-cta small{font-size:.84rem}
.thh-hello .bub{font-size:.9rem}.thh-live span{font-size:.76rem;font-weight:600;padding:5px 10px}#thSeason{display:none}.thh-seasons small{display:none}
.thh-scene .th-stamp{width:70px;height:70px}.thh-scene .th-stamp b{font-size:.8rem}.thh-scene .th-stamp small{font-size:.52rem}}

/* the Ask box sits in the hero, on the pattern, like the /japan hub's; Chang the elephant peeks over it like Fuku */
.thh-ask{max-width:1100px;margin:4.6rem auto 0}
.thh .th-ask{margin:0;border:2px solid #bfe0d6;box-shadow:0 14px 36px rgba(31,122,106,.1)}
.th-chang{position:absolute;right:-18px;top:-92px;width:112px;cursor:pointer;z-index:3;filter:drop-shadow(0 6px 10px rgba(15,15,35,.12))}
.th-chang svg{position:relative;z-index:2;width:100%;height:auto;display:block}
.th-chang .trunk{transform-box:view-box;transform-origin:120px 58px;animation:thTrunk 2.6s ease-in-out infinite}
@keyframes thTrunk{0%,100%{transform:rotate(0)}50%{transform:rotate(-14deg)}}
.th-chang-say{position:absolute;right:70%;top:6%;z-index:1;white-space:nowrap;background:linear-gradient(135deg,#a3242c,#c4532d);color:#fff;font-size:.82rem;font-weight:800;padding:8px 34px 8px 13px;border-radius:18px 6px 18px 18px;box-shadow:0 8px 20px rgba(163,36,44,.28);opacity:0;transform:translateX(6px) scale(.9);transform-origin:top right;transition:opacity .18s,transform .18s;pointer-events:none}
.th-chang-say span{color:#f6d57a;margin-right:4px;font-family:'Sarabun','Noto Sans Thai',sans-serif}.th-chang-say small{display:block;font-size:.68rem;font-weight:700;opacity:.92;margin-top:2px}
.th-chang:hover .th-chang-say,.th-chang.on .th-chang-say,.th-chang:not(.heard) .th-chang-say{opacity:1;transform:none}
.th-chang:hover .trunk,.th-chang.on .trunk{animation-duration:.8s}
.th-chang:focus-visible{outline:2px solid #1f7a6a;outline-offset:4px;border-radius:12px}
@media (prefers-reduced-motion:reduce){.th-chang .trunk{animation:none}}
@media (min-width:1024px){.thh-ask{max-width:852px}}@media (min-width:1500px){.thh-ask{max-width:1272px}}
@media (max-width:600px){.thh-ask{margin-top:4rem}.th-chang{right:4px;top:-68px;width:80px}.th-chang-say{font-size:.74rem}}
"""


CHANG = ('<span class="th-chang" id="thChang" role="button" tabindex="0" aria-label="Chang the elephant: tap to hear Sawasdee">'
         '<span class="th-chang-say" role="status"><span lang="th">สวัสดี!</span> Sawasdee! 👋<small>🔊 Say hi to Chang</small></span>'
         + """<svg viewBox="0 0 150 130" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false"><ellipse cx="75" cy="122" rx="50" ry="7" fill="#ecd9c8"/><path d="M30 84q-10 4 -12 14" stroke="#0f0f23" stroke-width="3" fill="none" stroke-linecap="round"/><rect x="30" y="56" width="84" height="58" rx="28" fill="#a9b4c6" stroke="#0f0f23" stroke-width="3"/><rect x="38" y="96" width="18" height="24" rx="7" fill="#a9b4c6" stroke="#0f0f23" stroke-width="3"/><rect x="86" y="96" width="18" height="24" rx="7" fill="#a9b4c6" stroke="#0f0f23" stroke-width="3"/><path d="M44 60h52v24q-26 11 -52 0z" fill="#a3242c" stroke="#0f0f23" stroke-width="2.5"/><path d="M44 78q26 10 52 0" stroke="#d4a017" stroke-width="3" fill="none"/><path d="M60 68l4 -4l4 4l-4 4z M76 68l4 -4l4 4l-4 4z" fill="#d4a017"/><ellipse cx="82" cy="50" rx="19" ry="25" fill="#c9d1de" stroke="#0f0f23" stroke-width="3"/><circle cx="102" cy="50" r="28" fill="#b7c1d1" stroke="#0f0f23" stroke-width="3"/><path d="M86 28q16 -16 32 0l-4 7h-24z" fill="#d4a017" stroke="#0f0f23" stroke-width="2.5" stroke-linejoin="round"/><circle cx="102" cy="27" r="3.5" fill="#a3242c"/><path d="M104 46q5 -5 10 0" stroke="#0f0f23" stroke-width="3.5" fill="none" stroke-linecap="round"/><circle cx="114" cy="57" r="4.5" fill="#f4a6b8"/><path d="M104 64q5 4 10 0" stroke="#0f0f23" stroke-width="2.5" fill="none" stroke-linecap="round"/><path d="M110 70q8 4 4 13q-6 -3 -6 -11z" fill="#fff" stroke="#0f0f23" stroke-width="2"/><g class="trunk"><path d="M120 58q18 2 21 -16q2 -13 -8 -19" stroke="#0f0f23" stroke-width="15" fill="none" stroke-linecap="round"/><path d="M120 58q18 2 21 -16q2 -13 -8 -19" stroke="#b7c1d1" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M127 50l4 4M134 42l5 2M137 32l5 0" stroke="#8d98aa" stroke-width="2" stroke-linecap="round"/></g></svg>""" + '</span>')


def html(passport_icon, ask=""):
    return """<section class="thh" aria-labelledby="thHeroT"><div class="thh-in">
<div class="thh-text">
<p class="thh-bc"><a href="/">Home</a><span>&rsaquo;</span>Asia<span>&rsaquo;</span>Thailand</p>
<span class="thh-kick">🇹🇭 <span lang="th">ยินดีต้อนรับ</span> · Yindee ton rap</span>
<h1 id="thHeroT">Welcome to <em>Thailand</em></h1>
<p class="thh-lead">Every PackSmart guide for Thailand in one place, from the immigration desk to the Skytrain. Facts come from official Thai sources, with the date we checked them. <a href="/how-we-check">How we check</a></p>
<a class="thh-cta" href="#visa-check" id="thCta"><span class="ic" aria-hidden="true">""" + passport_icon + """</span><span><b>Check your visa in 10 seconds</b><small>Pick your passport. Official lists, checked 16 Dec 2026.</small></span><i aria-hidden="true">›</i></a>
<button type="button" class="thh-hello" id="thHello"><span class="av" aria-hidden="true">""" + packy_face() + """</span><span class="bub"><b>Sawasdee!</b> I'm Packy 👋 Where are you landing? Ask me anything.</span></button>
<div class="thh-live" aria-label="Thailand right now"><span id="thClock">🕐 Thailand time</span><span id="thWx" hidden></span><span id="thSeason"></span></div>
</div>
<div class="thh-scene" data-season="cool">
<div class="th-stamp" role="img" aria-label="Checked 16 December 2026"><b lang="th">ตรวจแล้ว</b><small>Checked<br>16 Dec 2026</small></div>
""" + SCENE + """
<div class="thh-seasons" role="group" aria-label="See the temple in each season"><small>See Thailand through the seasons <i aria-hidden="true">→</i></small><span class="thh-srow"><button type="button" id="thSPrev" aria-label="Previous season">&#8249;</button><b id="thSLbl" aria-live="polite"></b><button type="button" id="thSNext" aria-label="Next season">&#8250;</button></span></div>
</div>
</div>
<div class="thh-ask">""" + ask.replace('<div class="th-ask-top">', CHANG + '<div class="th-ask-top">', 1) + """</div></section>"""


JS = """<script id="thh-js">
(function(){
function track(s){try{if(window.gtag)gtag('event','hub_thailand',{event_category:'engagement',status:s,page_path:location.pathname});}catch(e){}}
var $=function(i){return document.getElementById(i)};
var ck=$('thClock');function tick(){try{ck.textContent='🕐 '+new Date().toLocaleTimeString('en-GB',{timeZone:'Asia/Bangkok',hour:'2-digit',minute:'2-digit'})+' in Thailand';}catch(e){}}
tick();setInterval(tick,30000);
var m=+new Date().toLocaleString('en-US',{timeZone:'Asia/Bangkok',month:'numeric'})||1;
// Tourism Authority of Thailand's seasons; the Thai Meteorological Department on the Gulf coast's rain to mid-December
var S={1:'🌤️ Cool season: about 18 to 28°C',2:'🌤️ Cool season: about 18 to 28°C',3:'☀️ Hot season: April is the hottest month',4:'☀️ Hot season: April is the hottest month',5:'🌦️ The rains start in May',
6:'🌧️ Rainy season: the southwest monsoon',7:'🌧️ Rainy season: the southwest monsoon',8:'🌧️ Rainy season: the southwest monsoon',9:'🌧️ Rainy season: September is usually the wettest',10:'🌧️ Rainy season ends in October',
11:'🌤️ Cool season; the Gulf islands stay rainy to mid-December',12:'🌤️ Cool season; the Gulf islands stay rainy to mid-December'};
$('thSeason').textContent=S[m];
var K=""" + str([k for k, _, _, _ in SEASONS]).replace("'", '"') + """,L={cool:'🌤️ Cool',hot:'☀️ Hot',rainy:'🌧️ Rainy'},R={cool:'Nov to Feb',hot:'Mar to May',rainy:'May to Oct'};
var now=m>=11||m<=2?'cool':m<=4?'hot':'rainy',q=(location.search.match(/[?&]season=(cool|hot|rainy)/)||[])[1],cur=q||now,sc=document.querySelector('.thh-scene');
function setS(s){cur=s;sc.setAttribute('data-season',s);$('thSLbl').textContent=L[s]+' · '+(s===now?'now':R[s]);}
setS(cur);
$('thSPrev').addEventListener('click',function(){setS(K[(K.indexOf(cur)+2)%3]);track('season');});
$('thSNext').addEventListener('click',function(){setS(K[(K.indexOf(cur)+1)%3]);track('season');});
$('thHello').addEventListener('click',function(){track('hero_packy');var i=$('thAskInput');if(i){i.scrollIntoView({behavior:'smooth',block:'center'});i.focus({preventScroll:true});}else if(window.Packy)Packy.open();});
$('thCta').addEventListener('click',function(){track('hero_visa');});
// Chang the elephant says Sawasdee (a Thai voice where the device has one)
var ch=$('thChang'),thV=null;function pv(){try{var v=speechSynthesis.getVoices().filter(function(x){return /^th(-|_|$)/i.test(x.lang);});thV=v[0]||null;}catch(e){}}
if('speechSynthesis' in window){pv();try{speechSynthesis.addEventListener('voiceschanged',pv);}catch(e){}}
function hi(){ch.classList.add('on','heard');setTimeout(function(){ch.classList.remove('on');},1600);track('chang');
 try{if(!('speechSynthesis' in window))return;speechSynthesis.cancel();var u=new SpeechSynthesisUtterance(thV?'สวัสดีครับ':'Sa-wat-dee');if(thV){u.voice=thV;u.lang=thV.lang;}u.rate=.9;speechSynthesis.speak(u);}catch(e){}}
if(ch){ch.addEventListener('click',hi);ch.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();hi();}});setTimeout(function(){ch.classList.add('heard');},6000);}
var wx=$('thWx');function show(d){if(d&&d.b!=null&&d.c!=null){wx.textContent='🌡️ Bangkok '+d.b+'° · Chiang Mai '+d.c+'°';wx.hidden=false;}}
var c=null;try{c=JSON.parse(sessionStorage.getItem('th_wx')||'null');}catch(e){}
if(c&&Date.now()-c.at<1800000)show(c);else{
 var g=function(city){return fetch('/api/weather?city='+encodeURIComponent(city)).then(function(r){return r.json();}).then(function(j){return j&&j.success?Math.round(j.weather.temp):null;}).catch(function(){return null;});};
 Promise.all([g('Bangkok,TH'),g('Chiang Mai,TH')]).then(function(v){var d={b:v[0],c:v[1],at:Date.now()};show(d);try{sessionStorage.setItem('th_wx',JSON.stringify(d));}catch(e){}});
}
})();
</script>
"""
