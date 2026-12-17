"""korea_hero: the "Welcome to South Korea" hero of /south-korea (w218), 17 Dec 2026.

Modelled on tools/thailand_hero.py (the owner asked for the Thailand hub to look like the /japan hub's hero, 16 Dec
2026), drawn for Korea and sharing no code with either: a greeting pill (환영합니다, "Hwanyeonghamnida"), "Welcome to
South Korea" in a display serif, the lead with "How we check", one main button (the K-ETA and entry section), Packy's
hello bubble ("Annyeong!"), live chips (the time in Korea, Seoul and Busan weather from /api/weather, the season), and
on the right a drawn palace pavilion under the mountains, in a dancheong frame, that the reader can see through Korea's
four seasons. The months and wording of the seasons come from the Korea Meteorological Administration, as in
docs/research/korea/money-safety-seasons-sources.md and the hub's "When to go" cards. ?season=spring|summer|autumn|winter
previews one. Not a page; it lives in tools/.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def packy_face():
    js = open(os.path.join(ROOT, "public", "packy.js"), encoding="utf-8").read()
    m = re.search(r"var FACE = ((?:'[^']*'\s*\+?\s*)+);", js)
    if not m:
        raise SystemExit("korea_hero: Packy's face (var FACE) not found in public/packy.js")
    return "".join(re.findall(r"'([^']*)'", m.group(1)))


def _tree(x, y, s=1.0):
    """A broad tree: trunk and branches, a crown whose colour is the season (blossom, green, gold, bare)."""
    t = ('<path d="M{x} {y} v-{h} M{x} {b} l-{d} -{e} M{x} {c} l{d} -{e}" stroke="#5b4030" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
         .format(x=x, y=y, h=62 * s, b=y - 34 * s, c=y - 46 * s, d=18 * s, e=16 * s, w=5 * s))
    cr = ""
    for dx, dy, r in ((-22, -66, 20), (0, -80, 24), (22, -66, 20), (-12, -54, 16), (14, -52, 16), (0, -62, 20)):
        cr += '<circle cx="%.1f" cy="%.1f" r="%.1f"/>' % (x + dx * s, y + dy * s, r * s)
    return t + '<g class="crown">' + cr + '</g>'


def _pavilion():
    """A palace pavilion: a stone platform and steps, red pillars, a blue-green dancheong band, an upswept tiled roof."""
    g = '<g class="pav">'
    g += '<rect x="120" y="224" width="280" height="14" fill="#d9d2c3"/><rect x="108" y="236" width="304" height="10" fill="#c9c0ae"/>'
    g += '<path d="M236 246 h48 l6 12 h-60z" fill="#c9c0ae"/><path d="M236 252 h48 M233 257 h54" stroke="#b3a993" stroke-width="1.5"/>'
    g += '<rect x="142" y="170" width="236" height="54" fill="#f4ead6"/>'
    for x in (150, 192, 234, 278, 320, 362):
        g += '<rect x="%d" y="166" width="9" height="58" fill="#a52a2a"/>' % x
    for x0, x1 in ((159, 192), (201, 234), (243, 278), (287, 320), (329, 362)):
        w = x1 - x0
        g += '<rect x="%d" y="186" width="%d" height="38" fill="#e8dcc0"/><path d="M%d 196 h%d M%d 206 h%d M%d 216 h%d M%d 186 v38" stroke="#b77b3a" stroke-width="1.2"/>' % (
            x0, w, x0, w, x0, w, x0, w, x0 + w / 2)
    g += '<rect x="138" y="134" width="244" height="20" fill="#2a2d33"/>'
    # the dancheong band under the eaves: green ground, blue and red marks
    g += '<rect x="134" y="152" width="252" height="16" fill="#2f7d6b"/>'
    for i in range(14):
        cx = 143 + i * 18
        g += '<circle cx="%d" cy="160" r="4.2" fill="#1f4e8c"/><circle cx="%d" cy="160" r="1.8" fill="#c8312f"/>' % (cx, cx)
    g += '<path d="M134 152 h252" stroke="#c8312f" stroke-width="2"/>'
    # the roof: curved eaves that sweep up at the corners, a dark tile field, a ridge with upturned ends
    g += ('<path class="roof" d="M88 160 Q110 150 134 146 Q260 132 386 146 Q410 150 432 160 Q414 150 404 140 '
          'L352 98 Q260 86 168 98 L116 140 Q106 150 88 160z" fill="#3b3f46"/>')
    g += ''.join('<path d="M%d %d L%d 144" stroke="#2a2d33" stroke-width="1.3" opacity=".55"/>' % (x, 100, 260 + (x - 260) * 1.32) for x in range(176, 350, 12))
    g += '<path d="M134 146 Q260 132 386 146" stroke="#25282d" stroke-width="3" fill="none"/>'
    g += '<path d="M168 98 Q260 86 352 98" stroke="#2a2d33" stroke-width="8" fill="none" stroke-linecap="round"/>'
    g += '<path d="M168 97 q-9 -2 -13 -11 M352 97 q9 -2 13 -11" stroke="#2a2d33" stroke-width="6" fill="none" stroke-linecap="round"/>'
    # snow on the roof (winter only)
    g += ('<path class="snowroof" d="M94 157 Q112 148 134 143 Q260 129 386 143 Q408 148 426 157 Q408 150 386 146 Q260 134 134 146 Q112 150 94 157z '
          'M172 100 L120 140 L128 140 L176 103z M348 100 L400 140 L392 140 L344 103z" fill="#fff"/>')
    g += '<path class="snowroof" d="M166 94 Q260 82 354 94" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return g + '</g>'


def _fall(cls, shape):
    out = '<g class="fall %s">' % cls
    for x, y in ((40, 30), (100, 80), (160, 20), (230, 60), (300, 26), (360, 74), (420, 34), (480, 66),
                 (70, 130), (200, 120), (330, 140), (460, 118), (130, 176), (270, 190), (400, 180), (20, 200)):
        out += shape % (x, y)
    return out + '</g>'


SCENE = ('<svg class="krh-svg" viewBox="0 0 520 320" xmlns="http://www.w3.org/2000/svg" role="img" '
         'aria-label="A drawn Korean palace pavilion with painted eaves under the mountains, with a tree that changes with the seasons">'
         '<defs><linearGradient id="krhSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="sk0"/><stop offset="1" class="sk1"/></linearGradient>'
         '<clipPath id="krhWin"><rect x="14" y="14" width="492" height="292" rx="6"/></clipPath></defs>'
         '<g clip-path="url(#krhWin)"><rect width="520" height="320" fill="url(#krhSky)"/>'
         '<circle class="sun" cx="430" cy="70" r="26"/>'
         '<g class="cl"><path d="M50 64 q10 -20 30 -12 q12 -16 30 -4 q20 -2 20 16 z" fill="#fff" opacity=".85"/>'
         '<path d="M250 44 q8 -14 24 -9 q10 -12 24 -2 q16 0 16 12 z" fill="#fff" opacity=".7"/></g>'
         # mountains: two ridges, the far one paler, snow caps in winter
         '<path class="mt2" d="M0 190 L60 120 L110 150 L170 96 L240 150 L300 110 L360 146 L430 92 L520 160 V320 H0z"/>'
         '<path class="mtsnow" d="M170 96 L156 112 L166 110 L176 116 L184 106z M430 92 L414 110 L426 106 L436 114 L446 104z M60 120 L50 132 L60 130 L70 136z" fill="#fff"/>'
         '<path class="mt1" d="M0 214 Q80 170 150 196 Q220 168 300 194 Q380 172 520 200 V320 H0z"/>'
         + _pavilion() +
         '<rect y="258" width="520" height="62" class="gr"/>'
         '<path class="snowgr" d="M0 258 H520 V272 Q400 266 260 270 Q120 274 0 266z" fill="#fff"/>'
         + _tree(56, 262, 1.15) + _tree(470, 262, 1.0) +
         _fall("petal", '<ellipse cx="%d" cy="%d" rx="3.4" ry="2.2"/>') +
         _fall("leaf", '<path d="M%d %d q5 -4 9 0 q-4 5 -9 0z"/>') +
         _fall("flake", '<circle cx="%d" cy="%d" r="2.6"/>') +
         '</g>'
         # the frame: a dancheong-painted window, blue, green and red
         '<rect x="10" y="10" width="500" height="300" rx="8" fill="none" stroke="#1f4e8c" stroke-width="7"/>'
         '<rect x="19" y="19" width="482" height="282" rx="5" fill="none" stroke="#2f7d6b" stroke-width="3"/>'
         '<rect x="24" y="24" width="472" height="272" rx="4" fill="none" stroke="#c8312f" stroke-width="1.5" opacity=".7"/></svg>')

# Korea's four seasons; the months shown come from the KMA note (filled in by w218 from SEASON_TEXT)
SEASONS = [("spring", "Spring", "🌸"), ("summer", "Summer", "☀️"), ("autumn", "Autumn", "🍁"), ("winter", "Winter", "❄️")]

CSS = """
/* the hero (tools/korea_hero.py), after the /thailand hub's: light ground, greeting pill, a serif "Welcome to
   South Korea", one main button, Packy's hello, live chips, and a drawn palace that changes with the season */
.krh{position:relative;padding:96px max(5vw,16px) 26px;color:#0f0f23;background-color:#fbf8f1;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='44' height='44'%3E%3Cg fill='none' stroke='%23b9c8de' stroke-width='1.2' opacity='.55'%3E%3Crect x='8' y='8' width='28' height='28'/%3E%3Cpath d='M8 22 H36 M22 8 V36 M15 8 V15 H8 M29 36 V29 H36'/%3E%3C/g%3E%3C/svg%3E")}
.krh-in{max-width:1100px;margin:0 auto;display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:1.2rem;align-items:center}
.krh-text{min-width:0}
.krh-bc{margin:0 0 12px;font-size:.82rem;color:#6b7280}.krh-bc a{color:#6b7280;text-decoration:none}.krh-bc span{margin:0 6px;color:#b0b6c3}
.krh-kick{display:inline-flex;align-items:center;gap:8px;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;background:#fff;color:#1f4e8c;border:1px solid #c9d6ea;border-radius:999px;padding:6px 14px;box-shadow:0 4px 14px rgba(31,78,140,.08)}
.krh-kick span[lang=ko]{font-family:'Gowun Batang','Noto Serif KR',serif;letter-spacing:0;font-size:.95rem;text-transform:none}
.krh h1{font-family:'Instrument Serif',Georgia,serif;font-weight:400;font-size:clamp(3rem,6.4vw,4.6rem);line-height:1;letter-spacing:-.01em;margin:.7rem 0 .6rem;color:#0f0f23}
.krh h1 em{font-style:italic;color:#1f4e8c}
.krh-lead{font-size:1.12rem;line-height:1.6;max-width:640px;color:#3f4a5c;margin:0 0 1.2rem}
.krh-lead a{color:#3f4a5c}
.krh-cta{display:flex;align-items:center;gap:14px;max-width:640px;background:#173a6a;color:#fff;text-decoration:none;border-radius:18px;padding:16px 20px;box-shadow:0 5px 0 #c8312f,0 12px 26px rgba(23,58,106,.25);margin:0 0 1.2rem;transition:transform .15s}
.krh-cta:hover{transform:translateY(-2px)}
.krh-cta .ic{flex:none;width:40px;height:40px}.krh-cta .ic svg{width:40px;height:40px;display:block}
.krh-cta b{display:block;font-size:1.15rem}.krh-cta small{display:block;font-size:.92rem;color:#d7e1f0;margin-top:2px}
.krh-cta>i{margin-left:auto;font-style:normal;font-weight:800;font-size:1.4rem;color:#ffd3cc}
.krh-hello{display:flex;align-items:center;gap:10px;background:none;border:0;padding:0;color:#0f0f23;font:inherit;cursor:pointer;text-align:left;margin:0 0 1.1rem}
.krh-hello .av{flex:none;width:50px;height:50px;background:#fff;border-radius:14px;padding:3px;box-shadow:0 6px 18px rgba(31,78,140,.18)}.krh-hello .av svg{width:100%;height:100%;display:block}
.krh-hello .bub{background:#fff;border-radius:16px 16px 16px 4px;padding:10px 15px;font-weight:600;font-size:.98rem;box-shadow:0 6px 18px rgba(31,78,140,.12)}
.krh-hello .bub b{color:#1f4e8c}
.krh-live{display:flex;flex-wrap:wrap;gap:8px}
.krh-live span{display:inline-flex;align-items:center;gap:6px;font-size:.88rem;font-weight:700;background:#fff;color:#0f0f23;border:1px solid #c9d6ea;border-radius:999px;padding:7px 13px}
.krh-live span[hidden]{display:none}
.krh-scene{position:relative;min-width:0}
.krh-svg{display:block;width:100%;height:auto;filter:drop-shadow(0 10px 22px rgba(23,58,106,.18))}
.krh-scene .kr-stamp{position:absolute;left:-2%;top:-4%;z-index:2}
.krh-seasons{display:flex;justify-content:center;align-items:center;gap:12px;margin-top:6px}
.krh-seasons small{font-size:.7rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#2f7d6b;text-align:right;line-height:1.35;width:160px}
.krh-seasons small i{font-style:normal;color:#1f4e8c}
.krh-srow{display:inline-flex;align-items:center;gap:4px;background:rgba(255,255,255,.95);border:1px solid #c4dcd3;border-radius:999px;padding:3px;box-shadow:0 6px 16px rgba(47,125,107,.12)}
.krh-srow button{width:30px;height:30px;border:0;border-radius:50%;background:#e7f2ee;color:#2f7d6b;font-size:1.25rem;line-height:1;font-weight:800;cursor:pointer}
.krh-srow button:hover{background:#2f7d6b;color:#fff}
.krh-srow b{min-width:132px;text-align:center;font-size:.95rem;padding:0 6px}
/* the seasons (spring, summer, autumn, winter) */
.krh-scene .sk0{stop-color:#9fd0f0}.krh-scene .sk1{stop-color:#eef6fb}.krh-scene .sun{fill:#ffe9a6}.krh-scene .mt2{fill:#9bb7a8}.krh-scene .mt1{fill:#6f9a7c}.krh-scene .gr{fill:#7fae6a}
.krh-scene .crown{fill:#4f8f4a}.krh-scene .fall,.krh-scene .snowroof,.krh-scene .snowgr,.krh-scene .mtsnow{display:none}
.krh-scene[data-season=spring] .crown{fill:#f6b8c8}.krh-scene[data-season=spring] .petal{display:inline;fill:#f7c6d4}.krh-scene[data-season=spring] .gr{fill:#9cc27a}
.krh-scene[data-season=summer] .sk0{stop-color:#5fb4e8}.krh-scene[data-season=summer] .crown{fill:#2f7a3a}.krh-scene[data-season=summer] .mt1{fill:#3f8a55}.krh-scene[data-season=summer] .gr{fill:#4f9a4a}
.krh-scene[data-season=autumn] .sk0{stop-color:#8ec3e6}.krh-scene[data-season=autumn] .crown{fill:#e0a020}.krh-scene[data-season=autumn] .mt1{fill:#b0703a}.krh-scene[data-season=autumn] .mt2{fill:#c69a62}.krh-scene[data-season=autumn] .gr{fill:#b59a54}.krh-scene[data-season=autumn] .leaf{display:inline;fill:#d9822b}
.krh-scene[data-season=winter] .sk0{stop-color:#b8c6d4}.krh-scene[data-season=winter] .sk1{stop-color:#eef2f6}.krh-scene[data-season=winter] .crown{display:none}.krh-scene[data-season=winter] .snowroof,.krh-scene[data-season=winter] .snowgr,.krh-scene[data-season=winter] .mtsnow{display:inline}.krh-scene[data-season=winter] .flake{display:inline;fill:#fff}.krh-scene[data-season=winter] .mt1{fill:#8fa3a8}.krh-scene[data-season=winter] .mt2{fill:#b7c4c8}.krh-scene[data-season=winter] .gr{fill:#e9eef2}.krh-scene[data-season=winter] .sun{fill:#fff3cf}
.krh-svg .fall{animation:krhFall 7s linear infinite}.krh-svg .cl{animation:krhDrift 22s ease-in-out infinite alternate}
@keyframes krhFall{from{transform:translate(0,-20px)}to{transform:translate(-14px,40px)}}@keyframes krhDrift{to{transform:translateX(26px)}}
@media (prefers-reduced-motion:reduce){.krh-svg .fall,.krh-svg .cl{animation:none}}
@media (min-width:1024px){.krh{background:none}.krh-in{max-width:852px}}
@media (min-width:1500px){.krh-in{max-width:1272px}}
@media (min-width:1024px) and (max-width:1499px){.krh-in{grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr)}.krh h1{font-size:3.1rem}.krh-lead{font-size:1.02rem}.krh-seasons small{display:none}}
@media (max-width:900px){.krh-in{grid-template-columns:1fr}.krh-scene{order:-1;max-width:520px;margin:0 auto;width:100%}}
@media (max-width:600px){.krh{padding-top:84px}.krh h1{font-size:2.9rem}.krh-lead{font-size:1rem}.krh-cta{padding:14px 16px}.krh-cta b{font-size:1.02rem}.krh-cta small{font-size:.84rem}
.krh-hello .bub{font-size:.9rem}.krh-live span{font-size:.76rem;font-weight:600;padding:5px 10px}#krSeason{display:none}.krh-seasons small{display:none}
.krh-scene .kr-stamp{width:70px;height:70px}.krh-scene .kr-stamp b{font-size:.8rem}.krh-scene .kr-stamp small{font-size:.52rem}}

/* the Ask box sits in the hero, on the pattern, like the /japan and /thailand hubs' */
.krh-ask{max-width:1100px;margin:3rem auto 0}
.krh .kr-ask{margin:0;border:2px solid #c4dcd3;box-shadow:0 14px 36px rgba(47,125,107,.1)}
@media (min-width:1024px){.krh-ask{max-width:852px}}@media (min-width:1500px){.krh-ask{max-width:1272px}}
@media (max-width:600px){.krh-ask{margin-top:2rem}}
"""


def html(cta_icon, ask="", checked="17 Dec 2026"):
    return """<section class="krh" aria-labelledby="krHeroT"><div class="krh-in">
<div class="krh-text">
<p class="krh-bc"><a href="/">Home</a><span>&rsaquo;</span>Asia<span>&rsaquo;</span>South Korea</p>
<span class="krh-kick">🇰🇷 <span lang="ko">환영합니다</span> · Hwanyeonghamnida</span>
<h1 id="krHeroT">Welcome to <em>South Korea</em></h1>
<p class="krh-lead">Every PackSmart guide for South Korea in one place, from the K-ETA to the Seoul subway. Facts come from official Korean sources, with the date we checked them. <a href="/how-we-check">How we check</a></p>
<a class="krh-cta" href="#entry" id="krCta"><span class="ic" aria-hidden="true">""" + cta_icon + """</span><span><b>Visa, K-ETA and the arrival card</b><small>What official Korean pages say, checked """ + checked + """.</small></span><i aria-hidden="true">›</i></a>
<button type="button" class="krh-hello" id="krHello"><span class="av" aria-hidden="true">""" + packy_face() + """</span><span class="bub"><b>Annyeong!</b> I'm Packy 👋 Landing at Incheon? Ask me anything.</span></button>
<div class="krh-live" aria-label="South Korea right now"><span id="krClock">🕐 Korea time</span><span id="krWx" hidden></span><span id="krSeason"></span></div>
</div>
<div class="krh-scene" data-season="winter">
<div class="kr-stamp" role="img" aria-label="Checked """ + checked + """"><b lang="ko">확인</b><small>Checked<br>""" + checked + """</small></div>
""" + SCENE + """
<div class="krh-seasons" role="group" aria-label="See the palace in each season"><small>See Korea through the seasons <i aria-hidden="true">→</i></small><span class="krh-srow"><button type="button" id="krSPrev" aria-label="Previous season">&#8249;</button><b id="krSLbl" aria-live="polite"></b><button type="button" id="krSNext" aria-label="Next season">&#8250;</button></span></div>
</div>
</div>
<div class="krh-ask">""" + ask + """</div></section>"""


def js(chip, ranges):
    """chip: month number -> the season line (from the KMA note); ranges: season key -> its months, e.g. 'Mar to May'."""
    import json
    return """<script id="krh-js">
(function(){
function track(s){try{if(window.gtag)gtag('event','hub_korea',{event_category:'engagement',status:s,page_path:location.pathname});}catch(e){}}
var $=function(i){return document.getElementById(i)};
var ck=$('krClock');function tick(){try{ck.textContent='🕐 '+new Date().toLocaleTimeString('en-GB',{timeZone:'Asia/Seoul',hour:'2-digit',minute:'2-digit'})+' in Korea';}catch(e){}}
tick();setInterval(tick,30000);
var m=+new Date().toLocaleString('en-US',{timeZone:'Asia/Seoul',month:'numeric'})||1;
// the Korea Meteorological Administration's seasons (docs/research/korea/money-safety-seasons-sources.md)
var S=""" + json.dumps(chip, ensure_ascii=False) + """;
$('krSeason').textContent=S[m]||'';
var K=""" + json.dumps([k for k, _, _ in SEASONS]) + """,L=""" + json.dumps({k: e + " " + n for k, n, e in SEASONS}, ensure_ascii=False) + """,R=""" + json.dumps(ranges) + """;
var now=m>=3&&m<=5?'spring':m<=8&&m>=6?'summer':m>=9&&m<=11?'autumn':'winter',q=(location.search.match(/[?&]season=(spring|summer|autumn|winter)/)||[])[1],cur=q||now,sc=document.querySelector('.krh-scene');
function setS(s){cur=s;sc.setAttribute('data-season',s);$('krSLbl').textContent=L[s]+' · '+(s===now?'now':R[s]);}
setS(cur);
$('krSPrev').addEventListener('click',function(){setS(K[(K.indexOf(cur)+3)%4]);track('season');});
$('krSNext').addEventListener('click',function(){setS(K[(K.indexOf(cur)+1)%4]);track('season');});
$('krHello').addEventListener('click',function(){track('hero_packy');var i=$('krAskInput');if(i){i.scrollIntoView({behavior:'smooth',block:'center'});i.focus({preventScroll:true});}else if(window.Packy)Packy.open();});
$('krCta').addEventListener('click',function(){track('hero_entry');});
var wx=$('krWx');function show(d){if(d&&d.s!=null&&d.b!=null){wx.textContent='🌡️ Seoul '+d.s+'° · Busan '+d.b+'°';wx.hidden=false;}}
var c=null;try{c=JSON.parse(sessionStorage.getItem('kr_wx')||'null');}catch(e){}
if(c&&Date.now()-c.at<1800000)show(c);else{
 var g=function(city){return fetch('/api/weather?city='+encodeURIComponent(city)).then(function(r){return r.json();}).then(function(j){return j&&j.success?Math.round(j.weather.temp):null;}).catch(function(){return null;});};
 Promise.all([g('Seoul,KR'),g('Busan,KR')]).then(function(v){var d={s:v[0],b:v[1],at:Date.now()};show(d);try{sessionStorage.setItem('kr_wx',JSON.stringify(d));}catch(e){}});
}
})();
</script>
"""
