#!/usr/bin/env python3
"""
w107: new page /blog/golden-gai-omoide-yokocho (1 Dec 2026). An article for the searches "golden gai" and "omoide
yokocho" (owner's Keyword Planner exports of 1 Dec 2026, all locations: both in the top bracket, low competition; until
now only a tours box on the Shinjuku Station guide). Both alleys, getting there from Shinjuku Station, when to go, the
house rules, charges and cash, photos, touts and overcharging, help nearby and the history. Built from the Fukuoka yatai
generator (w103): same template, helpers, FAQ, related posts and the one Sources list; official sources are NAMED in
plain text, never linked (D59).

Run from the repo root:  python3 tools/w107_golden_gai_page.py   (right after w103 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w75 (Packy, topic "shinjuku"), w76, w77 (band, kind "city"), w79,
w87, w92, w105, w97 and w72 (see CLAUDE.md for the order). A card on /blog (this script).

Facts: ONLY from docs/research/golden-gai-sources.md (read 1 Dec 2026 from GO TOKYO, the two Golden Gai shop
associations, the official Omoide Yokocho site, Shinjuku's tourism bureau, Shinjuku City and the Tokyo Metropolitan Police
Department). Body copy carries no prices: the seat charge's yen range and the photo fees stay out (CLAUDE.md); the article
says "ask first". Not confirmed, so the page says so: an exit-by-exit route and a route between the two alleys, hours for
Omoide Yokocho as a whole, closed days, cards in Golden Gai, whether a phone snapshot counts as street photography; the
official bar counts differ, so the page gives them all.

Partner blocks (no tours and tickets box, no hotels, car rental or luggage link): the food tour partner's Shinjuku photo
box (tools/arigato_row.py SHINJUKU_CARDS: the Golden Gai and Omoide Yokocho evening tour and the Shibuya evening tour;
placement arigato-golden-gai-omoide-yokocho) and the eSIM tiles (airalo-golden-gai-omoide-yokocho). SafetyWing from w64.

Hero: a drawn lantern-lit alley with Shinjuku's towers behind (tools/hero_scene.py, kind "alley-night"). The blog card
image public/images/golden-gai-card-680.webp is drawn here with Pillow; an existing copy is kept. og:image stays
og-default.png.

What it does (idempotent):
  1. Builds public/blog/golden-gai-omoide-yokocho.html from the site template plus new body content.
  2. Makes public/images/golden-gai-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Fukuoka yatai card.
  4. Adds the page to public/sitemap.xml.
  6. Adds a "Night out" card with the short rules to the Shinjuku Pocket Guide's Find tab (marker id="ggNight").
  5. Adds a link to this page in the Shinjuku Station guide, just before its "Car rental" section (marker ps-gg-link).
Aborts without writing anything if an expected anchor is missing.
"""
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import os, re, sys, json, html
from urllib.parse import quote

ROOT = os.getcwd()
BLOG = os.path.join(ROOT, "public", "blog")
SITEMAP = os.path.join(ROOT, "public", "sitemap.xml")
BLOGLIST = os.path.join(ROOT, "public", "blog.html")
TEMPLATE = os.path.join(BLOG, "japan-travel-packing-guide.html")
SLUG = "golden-gai-omoide-yokocho"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-01"
READ_MIN = 9   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_goldengai"   # ?src= on our own links from this page

TITLE = "Golden Gai and Omoide Yokocho 2026: A Guide to Shinjuku's Old Alleys | PackSmart Blog"
H1 = "Golden Gai and Omoide Yokocho 2026: A Guide to Shinjuku's Old Alleys"
DESC = ("Shinjuku's Golden Gai and Omoide Yokocho: where they are, when they open, the house rules and seat charges, photos, "
        "touts, and a first visit.")
KEYWORDS = ("Golden Gai, Shinjuku Golden Gai, Omoide Yokocho, Memory Lane Shinjuku, Golden Gai bars, Golden Gai cover charge, "
            "Golden Gai rules, Omoide Yokocho hours, Shinjuku nightlife, Kabukicho touts")
CARD_IMG = "golden-gai-card-680.webp"
CARD_TEXT = ("Where the two alleys are, when they open, the house rules and seat charges, photos, and the touts to avoid.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 1 December 2026; the URLs are in
#      docs/research/golden-gai-sources.md.
CHECKED = "Checked 1 December 2026."
SRC = {
    "gtgg": "GO TOKYO (Tokyo's official travel guide): Shinjuku Golden Gai",
    "gtom": "GO TOKYO: Omoide Yokocho",
    "ggassoc": "Shinjuku Golden Gai Shopping District Promotion Association: its English pages and \"Drinking Lessons\", its history and photo rules",
    "sanko": "Shinjuku Sanko Shopping District Promotion Association (Golden Gai): about, filming rules, festivals and the shop map (Japanese)",
    "omoide": "Omoide Yokocho official site (Shinjuku Nishiguchi Shopping District Promotion Association): about, history, for first-time visitors, access and filming",
    "kanko": "Shinjuku Convention & Visitors Bureau: Golden Gai and the Shinjuku Tourist Information Center (Japanese)",
    "city": "Shinjuku City: Golden Gai town planning, the anti-touting ordinance and the street smoking ban (Japanese)",
    "mpd": "Tokyo Metropolitan Police Department: Shinjuku Police Station's \"Tips for Safe Drinking in Shinjuku\" and its advice for tourists",
    "gttic": "GO TOKYO: Tokyo Tourist Information Centers",
}

def sources(keys, extra=""):
    """A section's sources, gathered into the one Sources list before the FAQ (names only, no links: D59)."""
    for k in keys:
        if k not in SRC:
            die("unknown source key: " + k)
    return '<p class="ps-note" data-src="%s">%s%s</p>' % (" ".join(keys), CHECKED, (" " + extra) if extra else "")


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


if not os.path.isfile(TEMPLATE):
    die("template not found: " + TEMPLATE)
t = open(TEMPLATE, encoding="utf-8").read().split("\n")


def line(n):
    return t[n - 1]


# ---- sanity checks on the template anchors (1-indexed lines)
checks = [
    (25, 'rel="preconnect" href="https://fonts.googleapis.com"'),
    (28, "fonts.googleapis.com/css2"),
    (29, "googletagmanager.com/gtag/js"),
    (85, "<style>"),
    (454, "</style>"),
]
for n, needle in checks:
    if needle not in line(n):
        die("template line %d does not contain %r (template changed?)" % (n, needle))
NAV0 = next((i for i, l in enumerate(t) if '<nav class="nav" id="nav">' in l), None)
if NAV0 is None:
    die("nav not found in template")
NAV1 = next((i for i in range(NAV0, len(t)) if "</nav>" in t[i]), None)
if NAV1 is None:
    die("nav end not found in template")
FOOT = next((i for i, l in enumerate(t) if '<footer class="footer">' in l), None)
if FOOT is None:
    die("footer not found in template")
if "</html>" not in "\n".join(t[-3:]):
    die("template does not end with </html>")


# ---- helper: extract a placement block by id (balanced <div>)
def block(pid):
    start = None
    for i, l in enumerate(t):
        if ('data-ps-placement="%s"' % pid) in l and l.lstrip().startswith("<div"):
            start = i
            break
    if start is None:
        die("placement block not found: " + pid)
    depth = 0
    for j in range(start, len(t)):
        depth += len(re.findall(r"<div\b", t[j])) - len(re.findall(r"</div>", t[j]))
        if depth == 0:
            return "\n".join(t[start:j + 1])
    die("unbalanced block: " + pid)


airalo = block("airalo-japan").replace("airalo-japan", "airalo-" + SLUG)
_a = "Install it before you fly, switch it on when you land. No airport SIM queue."
if _a not in airalo:
    die("airalo tagline not found")
airalo = airalo.replace(_a, "Set it up on your phone before the trip and switch it on when you need it. No counter, no queue.")
# no partner names in our own words (D47): neutral labels on the eSIM tiles
for _o, _n in ((", opens Airalo", ", opens our eSIM partner"),
               ("Airalo asks you to verify your ID before you buy.", "The provider asks you to verify your ID before you buy.")):
    if _o not in airalo and _n not in airalo:   # the Japan guide may already carry the neutral wording (w65)
        die("eSIM block text not found: " + _o)
    airalo = airalo.replace(_o, _n)



# ---------------------------------------------------------------- body content
def esc(s):
    return html.escape(s, quote=False)


FAQ = [
    ("Where is Golden Gai?",
     "In Kabukicho 1-chome, Shinjuku, at the south-east edge of Kabukicho next to Hanazono Shrine. GO TOKYO puts it \"a few minutes from Shinjuku Station's east exit\", about 5 minutes on foot; "
     "Shinjuku-sanchome Station (Tokyo Metro Fukutoshin Line and Toei Shinjuku Line) is also about 5 minutes away."),
    ("What time does Golden Gai open?",
     "GO TOKYO: \"most bars in Golden Gai open relatively late in the evening, typically around 20:00.\" Each bar sets its own hours; one of the two shop associations gives the area's "
     "business hours as about 7 p.m. to 5 a.m. No closed days are published for the area as a whole."),
    ("Is there a cover charge in Golden Gai?",
     "Usually, yes. The Golden Gai association says \"most pubs charge an admission fee or otoshi-dai\" (a small snack served as you sit down), separate from the drinks, and that it differs "
     "from pub to pub. Some bars waive it for visitors from abroad. Ask about the charge before you order."),
    ("Can I take photos in Golden Gai and Omoide Yokocho?",
     "Both alleys are on private land, and both associations say street photography and filming need their permission, and a fee. Inside a bar, ask the bar. "
     "Neither says in words whether a quick phone snapshot counts, so ask first, and never photograph other customers without asking."),
    ("Where is Omoide Yokocho?",
     "By the West Exit of Shinjuku Station, in Nishi-Shinjuku 1-chome: GO TOKYO says about 2 minutes on foot. It sits on the opposite side of the JR tracks from Golden Gai."),
    ("Do the bars in Omoide Yokocho take cards?",
     "Some do, many don't. The alley's official site said in April 2021 that \"some sixty percent of shops still accept only cash payment\" and asks visitors to bring cash."),
    ("Are Golden Gai bars open to tourists?",
     "Many are. GO TOKYO: \"some bars are for members only, while others are open to everyone.\" Bars seat five or six, so go in a small group (the association suggests 2 to 3) "
     "and ask at the door before you sit down."),
    ("Is Golden Gai safe?",
     "Tokyo's police warn about street touts in Kabukicho who lead visitors to bars that overcharge: \"Do not follow street touts under any circumstance.\" "
     "Touting is banned in Kabukicho and around the West Exit. In trouble, call 110 (English available), or #9110 if it is not an emergency."),
    ("Can I smoke in the alleys?",
     "No. Both associations ban smoking in the alleys (the buildings are old and wooden), and Shinjuku City bans smoking while walking or standing on its streets, except in designated places. "
     "Some bars allow smoking inside."),
]
FAQ_STYLE = ('<details style="margin-bottom:12px;background:#f8f9fa;border-radius:10px;border:1px solid #e9ecef;">\n'
             '  <summary style="padding:16px 20px;font-weight:600;cursor:pointer;color:#0f0f23;font-size:1.05rem;">%s</summary>\n'
             '  <div style="padding:0 20px 16px;color:#555;font-size:0.98rem;line-height:1.8;">%s</div>\n</details>')


def faq_html():
    out = ['<h2 id="faq">Frequently Asked Questions</h2>', '<div style="margin:20px 0 30px;">']
    for q, a in FAQ:
        out.append(FAQ_STYLE % (esc(q), esc(a)))
    out.append("</div>")
    return "\n".join(out)


ld_faq = {
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ
    ],
}
ld_article = {
    "@context": "https://schema.org",
    "@type": "Article",
    "headline": H1,
    "description": DESC,
    "image": SITE + "/og-default.png",
    "datePublished": TODAY,
    "dateModified": TODAY,
    "author": {"@type": "Organization", "name": "PackSmart"},
    "publisher": {"@type": "Organization", "name": "PackSmart",
                  "logo": {"@type": "ImageObject", "url": SITE + "/logo.png"}},
    "mainEntityOfPage": URL,
    "about": [{"@type": "Place", "name": "Shinjuku Golden Gai"}, {"@type": "Place", "name": "Omoide Yokocho"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Golden Gai and Omoide Yokocho", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: where, when, the rules"),
    ("golden-gai", "Golden Gai: around 280 bars in six alleys"),
    ("omoide-yokocho", "Omoide Yokocho: skewers by the West Exit"),
    ("getting-there", "Getting there from Shinjuku Station"),
    ("when", "When to go"),
    ("rules", "House rules, charges and cash"),
    ("photos", "Taking photos"),
    ("safety", "Touts and overcharging"),
    ("help", "Help nearby"),
    ("history", "How the alleys survived"),
    ("save-offline", "The Shinjuku Pocket Guide"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "golden-gai": "Golden Gai", "omoide-yokocho": "Omoide Yokocho", "getting-there": "Getting there",
    "when": "When", "rules": "Rules", "photos": "Photos", "safety": "Touts", "help": "Help", "history": "History",
    "save-offline": "Pocket Guide", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Where, when, rules"),
    ("golden-gai", "&#127862;", "Golden Gai", "280 tiny bars"),
    ("omoide-yokocho", "&#127982;", "Omoide Yokocho", "Skewers, West Exit"),
    ("getting-there", "&#128694;", "Getting there", "2 to 5 min on foot"),
    ("when", "&#128339;", "When", "Most open around 20:00"),
    ("rules", "&#128180;", "Rules", "Charges, cash, groups"),
    ("photos", "&#128247;", "Photos", "Permission needed"),
    ("safety", "&#9888;&#65039;", "Touts", "Don't follow them"),
]


TOC_CSS = """<style>
html{scroll-behavior:smooth}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
""" + ",".join("#%s" % i for i, _ in TOC) + """{scroll-margin-top:var(--psn-off,150px)}
.psn-now{background:#E7FAF5;border:1px solid #cdeee5;border-left:4px solid #00C9A7;border-radius:14px;padding:20px;margin:24px 0}
.psn-now h3{margin:0 0 4px;font-size:1.2rem;color:#0f0f23}
.psn-now p.psn-sub{margin:0 0 14px;font-size:.95rem;color:#555}
.psn-tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(138px,1fr));gap:10px}
.psn-tile{display:flex;flex-direction:column;gap:2px;background:#fff;border:1.5px solid #cdeee5;border-radius:12px;padding:14px 14px 12px;text-decoration:none!important;color:#0f0f23!important;transition:border-color .15s,box-shadow .15s}
.psn-tile:hover,.psn-tile:focus-visible{border-color:#00C9A7;box-shadow:0 2px 10px rgba(0,201,167,.25)}
.psn-tile .em{font-size:1.6rem;line-height:1.1;margin-bottom:4px}
.psn-tile b{font-size:1.02rem}
.psn-tile small{color:#666;font-size:.82rem}
.psn-now details{margin-top:12px}
.psn-now summary{cursor:pointer;font-weight:700;color:#0a8f78;font-size:.95rem;padding:6px 0}
.psn-now ol{columns:2;column-gap:24px;margin:8px 0 0;padding-left:1.3rem;font-size:.92rem}
.psn-now li{margin:0 0 6px;break-inside:avoid}
.psn-now li a{color:#0f0f23}
#psnBar{position:fixed;left:0;right:0;top:var(--psn-top,64px);z-index:40;background:rgba(255,255,255,.97);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border-bottom:1px solid #e9f3f0;padding:10px 0;transform:translateY(-130%);visibility:hidden;transition:transform .25s ease-out,visibility .25s}
#psnBar.on{transform:none;visibility:visible}
#psnBar .in{max-width:800px;margin:0 auto;padding:0 20px;display:flex;gap:8px;align-items:center}
#psnBar .rail{flex:1;min-width:0;display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch;align-items:center}
#psnBar .rail::-webkit-scrollbar{display:none}
#psnBar .chip{flex:none;text-decoration:none;font-weight:700;font-size:.92rem;color:#0f0f23;background:#fff;border:1.5px solid #cdeee5;border-radius:999px;padding:8px 14px;white-space:nowrap;transition:background .15s,border-color .15s}
#psnBar .chip:hover{border-color:#00C9A7}
#psnBar .chip.cur{background:#00C9A7;border-color:#00C9A7}
#psnBar .up{flex:none;width:38px;height:38px;border-radius:50%;border:1.5px solid #00C9A7;background:#fff;color:#0a8f78;font-size:1.1rem;font-weight:800;display:flex;align-items:center;justify-content:center;cursor:pointer;padding:0;font-family:inherit}
@media (max-width:600px){.psn-now ol{columns:1}.psn-tiles .psn-tile:last-child:nth-child(odd){grid-column:1/-1}}
@media print{#psnBar{display:none!important}}
</style>"""
toc_html = (
    TOC_CSS
    + '\n<div class="psn-now" id="contents"><h3>What do you need first?</h3><p class="psn-sub">Tap a card to jump straight there.</p>'
    + '<div class="psn-tiles">'
    + "".join('<a class="psn-tile" href="#%s" data-psn="tile-%s"><span class="em">%s</span><b>%s</b><small>%s</small></a>' % (i, i, e, esc(b), esc(sm)) for i, e, b, sm in TOC_TILES)
    + '</div>\n<details><summary>See all %d sections</summary><ol>' % len(TOC)
    + "".join('<li><a href="#%s" data-psn="list-%s">%s</a></li>' % (i, i, esc(n)) for i, n in TOC)
    + '</ol></details></div>\n'
    + '<div id="psnBar" role="navigation" aria-label="Jump to a section"><div class="in">'
    + '<button type="button" class="up" aria-label="Back to the top of the page" data-psn="up">&uarr;</button><div class="rail">'
    + "".join('<a class="chip" href="#%s" data-id="%s" data-psn="chip-%s">%s</a>' % (i, i, i, esc(TOC_SHORT[i])) for i, _ in TOC)
    + '</div></div></div>\n'
    + """<script>
(function(){
  var bar=document.getElementById('psnBar'); if(!bar) return;
  var rail=bar.querySelector('.rail'), chips=[].slice.call(rail.querySelectorAll('.chip')), nav=document.getElementById('nav');
  var ids=chips.map(function(c){return c.getAttribute('data-id')}), cur=null, tick=false;
  function ev(a){ try{ if(window.gtag) gtag('event','toc_nav',{event_category:'engagement',action:a,page_path:location.pathname}); }catch(e){} }
  function setTop(){ var h=nav?Math.round(nav.getBoundingClientRect().bottom):64; if(h<0||h>140) h=64; document.documentElement.style.setProperty('--psn-top',h+'px'); document.documentElement.style.setProperty('--psn-off',(h+84)+'px'); }
  function current(){ var y=window.pageYOffset+260, c=null; ids.forEach(function(id){ var e=document.getElementById(id); if(e&&e.getBoundingClientRect().top+window.pageYOffset<=y) c=id; }); return c; }
  function paint(){
    tick=false;
    var box=document.getElementById('contents'), on=box?box.getBoundingClientRect().bottom<(parseInt(getComputedStyle(document.documentElement).getPropertyValue('--psn-top'),10)||64):window.pageYOffset>520;
    bar.classList.toggle('on',on);
    var c=on?current():null;
    if(c===cur) return; cur=c;
    chips.forEach(function(a){
      var is=a.getAttribute('data-id')===c; a.classList.toggle('cur',is);
      if(is){ a.setAttribute('aria-current','true'); var t=a.offsetLeft-rail.offsetLeft-rail.clientWidth/2+a.offsetWidth/2; if(Math.abs(rail.scrollLeft-t)>8) rail.scrollTo({left:t}); } else a.removeAttribute('aria-current');
    });
  }
  function req(){ if(!tick){ tick=true; requestAnimationFrame(paint); } }
  window.addEventListener('scroll',req,{passive:true}); window.addEventListener('resize',function(){ setTop(); req(); });
  setTop(); paint();
  bar.querySelector('.up').addEventListener('click',function(){ try{ window.scrollTo({top:0,behavior:'smooth'}); }catch(e){ window.scrollTo(0,0); } });
  document.addEventListener('click',function(e){ var a=e.target.closest&&e.target.closest('[data-psn]'); if(a) ev(a.getAttribute('data-psn')); });
})();
</script>"""
)

PRINT_CSS = """<style>
.ps-card{background:#fff;border:2px solid #00C9A7;border-radius:14px;padding:22px 24px;margin:24px 0;}
.ps-card h2{margin-top:0!important;}
.ps-card ul{margin:0 0 14px 1.2rem;padding:0;}
.ps-card li{font-size:1.08rem;line-height:1.55;margin:0 0 9px;}
.ps-print-btn{font:inherit;font-size:1rem;font-weight:700;color:#fff;background:#00C9A7;border:0;border-radius:10px;padding:12px 20px;cursor:pointer;}
.ps-print-btn:hover,.ps-print-btn:focus-visible{background:#00b396;}
.ps-note{font-size:0.82rem;color:#777;line-height:1.5;margin:6px 0 18px;}
.ps-sources{font-size:0.9rem;line-height:1.6;}.ps-srcbox{margin:0 0 24px}.ps-srcbox summary{cursor:pointer;color:#0a8f78;font-weight:700;padding:8px 0;min-height:44px;display:flex;align-items:center}
.ps-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:0 0 20px;}
.ps-scroll table{min-width:560px;}
@media(max-width:600px){
  .ps-scroll{overflow:visible;}
  .ps-scroll table{min-width:0;display:block;border:0;box-shadow:none;}
  .ps-scroll thead{display:none;}
  .ps-scroll tbody{display:block;}
  .ps-scroll tr{display:block;border:1px solid #E9ECEF;border-radius:10px;margin:0 0 12px;padding:6px 0;background:#fff;}
  .ps-scroll td{display:block;border:0!important;padding:5px 14px!important;font-size:1rem;}
  .ps-scroll td:first-child{font-size:1.08rem;padding-top:8px!important;}
  .ps-scroll td[data-label]:not(:first-child)::before{content:attr(data-label);display:block;font-size:0.72rem;font-weight:700;color:#00967d;text-transform:uppercase;letter-spacing:0.03em;}
}

.ps-fig{margin:22px 0;text-align:center;}
.ps-fig svg{width:100%;max-width:480px;height:auto;display:block;margin:0 auto;}
.ps-fig figcaption{font-size:0.85rem;color:#777;margin-top:6px;}
.ps-btn2{font:inherit;font-size:1rem;font-weight:700;color:#0f0f23;background:#fff;border:2px solid #00C9A7;border-radius:10px;padding:12px 18px;cursor:pointer;margin:6px 6px 0 0;}
.ps-btn2:hover,.ps-btn2:focus-visible{background:#00C9A7;color:#fff;}
.ps-finder{background:#fff;border:2px solid #00C9A7;border-radius:14px;padding:22px 24px;margin:24px 0;}
.ps-finder h2{margin-top:0!important;}
.ps-step-h{font-weight:700;font-size:1.1rem;margin:14px 0 6px;}
.ps-chips{display:flex;flex-wrap:wrap;gap:10px;}
.ps-chip{font:inherit;font-size:1.05rem;font-weight:600;min-height:48px;padding:10px 16px;border-radius:12px;border:2px solid #E9ECEF;background:#fff;color:#0f0f23;cursor:pointer;}
.ps-chip:hover{border-color:#00C9A7;}
.ps-chip[aria-pressed="true"]{background:#00C9A7;border-color:#00C9A7;color:#fff;}
.ps-result{margin-top:18px;padding:16px 18px;border-radius:12px;background:#F1FBF9;border-left:5px solid #00C9A7;font-size:1.2rem;line-height:1.5;}
.ps-result small{display:block;font-size:0.88rem;color:#666;margin-top:8px;line-height:1.45;}
.ps-about{background:#f8f9fa;border-radius:12px;padding:16px 20px;margin:28px 0;font-size:0.95rem;line-height:1.6;}
.ps-about h2{margin:0 0 6px!important;font-size:1.15rem!important;}
.ps-about ul{margin:6px 0 0 1.2rem;padding:0;}
@media(max-width:600px){.ps-finder{padding:16px;}.ps-chip{flex:1 1 100%;text-align:left;}}
@media(max-width:820px){.ps-qr.ps-qr-screen{display:none}}
.ps-qr{display:flex;align-items:center;gap:14px;margin:4px 0 16px;padding:12px 14px;border:1px solid #E9ECEF;border-radius:12px;background:#fff;}
.ps-qr svg{width:116px;height:116px;flex:none;}
.ps-qr p{margin:0;font-size:0.95rem;line-height:1.45;color:#333;}
.ps-qr .u{display:block;font-weight:700;font-size:1rem;color:#0f0f23;margin-top:4px;word-break:break-all;}
.ps-qr.ps-qr-print{display:none;}
@media print{
  body *:not(.ps-card):not(.ps-card *):not(:has(.ps-card)){display:none!important}
  body *{visibility:hidden!important}
  .ps-card,.ps-card *{visibility:visible!important}
  .ps-qr.ps-qr-print{display:flex!important}
  .ps-qr.ps-qr-screen{display:none!important}
  .ps-card{position:absolute;left:0;top:0;width:100%;border:0;box-shadow:none}
  .ps-print-btn{display:none!important}
}
</style>"""

WARN_CSS = """<style>
.ps-warn{background:#FDECEF;border:2px solid #E94560;border-radius:14px;padding:16px 18px;margin:20px 0;line-height:1.55}
.ps-warn strong.h{display:block;font-size:1.12rem;color:#a3243b;margin:0 0 6px}
.ps-warn p{margin:0 0 8px}
.ps-warn p:last-child{margin:0}
</style>"""



QUICK = """<div class="ps-card" id="quick">
<h2>Quick answer: Shinjuku&rsquo;s old alleys</h2>
<ul>
<li><strong>Golden Gai:</strong> &ldquo;Around 280 bars&rdquo; in a block of six narrow alleys in Kabukicho, most seating five or six. About <strong>5 minutes on foot</strong> from Shinjuku Station&rsquo;s East Exit side.</li>
<li><strong>Omoide Yokocho:</strong> about 60 small bars and restaurants, mostly yakitori and grilled offal, in a lane <strong>by the West Exit</strong>, about 2 minutes on foot.</li>
<li><strong>When:</strong> most Golden Gai bars open <strong>around 20:00</strong>; in Omoide Yokocho each shop keeps its own hours.</li>
<li><strong>Charges:</strong> most Golden Gai bars add a seat or snack charge on top of drinks; some Omoide Yokocho shops have a table charge or a time limit. <strong>Ask first.</strong></li>
<li><strong>Bring cash</strong>, go in a <strong>small group</strong>, and ask before you sit down.</li>
<li><strong>No smoking or drinking in the alleys</strong>, and photos there need the associations&rsquo; permission.</li>
<li><strong>Never follow a street tout</strong> into a bar (Tokyo police).</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From GO TOKYO, the alleys&rsquo; own associations, Shinjuku City and the Tokyo police, checked 1 Dec 2026. Bars come and go, so we name none.</p>
</div>"""

GOLDEN = """<h2 id="golden-gai">Golden Gai: around 280 bars in six alleys</h2>
<p>&ldquo;Around 280 bars fit into a tight six-row block of alleys situated in the middle of the otherwise ultra-modern neighborhood of Shinjuku,&rdquo; says GO TOKYO, Tokyo&rsquo;s official travel guide. &ldquo;Many bars are specifically themed and cater to a specific type of clientele, seating only five or six patrons at a time.&rdquo;</p>
<ul>
<li><strong>How many bars:</strong> the official counts differ a little. GO TOKYO and one of the two shop associations say about 280, the other association about 290, and Shinjuku&rsquo;s tourism bureau &ldquo;more than 200&rdquo;.</li>
<li><strong>In the associations&rsquo; words:</strong> &ldquo;The Shinjuku Golden Gai is not a tourist destination, but a collection of approximately 280 bars and pubs in which a unique &lsquo;pub culture&rsquo; has come about.&rdquo; And: &ldquo;every bar has its unique rules and ambience.&rdquo;</li>
<li><strong>Members only, or open to all:</strong> &ldquo;some bars are for members only, while others are open to everyone&rdquo; (GO TOKYO). Some will only let you in if a regular introduces you.</li>
<li><strong>Upstairs:</strong> many bars are on the first to third floors above the alley, or in a basement, reached by narrow stairs; in some, people drink standing.</li>
<li><strong>Where exactly:</strong> Kabukicho 1-chome, at the south-east edge of Kabukicho next to Hanazono Shrine, with the Shiki no Michi promenade along its west side. The alleys have names such as G1-dori, G2-dori and Maneki-dori.</li>
<li><strong>Private land:</strong> &ldquo;The Golden Gai is located on private property, which is administered by two associations.&rdquo;</li>
</ul>
""" + sources(["gtgg", "ggassoc", "sanko", "kanko"])

OMOIDE = """<h2 id="omoide-yokocho">Omoide Yokocho: grilled skewers by the West Exit</h2>
<p>&ldquo;Located by the West Exit (Shinjuku Nishiguchi) of Shinjuku Station in Tokyo, Omoide Yokocho is a bar district reminiscent of the good old days, still retaining a nostalgic atmosphere,&rdquo; says the alley&rsquo;s official site.</p>
<figure style="margin:24px 0;text-align:center;">
    <img src="/images/omoide-yokocho-alley-800.webp" alt="A narrow lane in Omoide Yokocho, Shinjuku, with red and yellow paper lanterns and yakitori shop signs" width="800" height="533" style="width:100%;height:auto;border-radius:12px;object-fit:cover;" loading="lazy">
    <figcaption style="font-size:0.82rem;color:#999;margin-top:8px;font-style:italic;">A lane in Omoide Yokocho, lined with yakitori counters and paper lanterns. Photo: Arigato Travel.</figcaption>
</figure>
<ul>
<li><strong>What&rsquo;s there:</strong> &ldquo;approximately 80 premises, including ticket shops and some 60 bars and restaurants, mostly motsuyakiya (broiled offal restaurants) and yakitoriya (chicken skewer restaurants)&rdquo;, in about 2,000 m&sup2;.</li>
<li><strong>Tight:</strong> &ldquo;This tiny alley barely fits two people across,&rdquo; with &ldquo;each eatery seating only five or six patrons&rdquo; (GO TOKYO). Look for &ldquo;smoky stalls, and red lanterns&rdquo;.</li>
<li><strong>The lanes:</strong> Omote-dori, Naka-dori and Yanagi-dori, with the Shinjuku Palette Building at one end.</li>
<li><strong>This winter:</strong> the lanes have had lights up since 20 November 2026, &ldquo;planned for about three months&rdquo;.</li>
</ul>
""" + sources(["omoide", "gtom"])

GETTING = """<h2 id="getting-there">Getting there from Shinjuku Station</h2>
<ul>
<li><strong>Golden Gai:</strong> &ldquo;a few minutes from Shinjuku Station&rsquo;s east exit&rdquo;, about 5 minutes on foot (GO TOKYO). Shinjuku-sanchome Station, on the Tokyo Metro Fukutoshin Line and the Toei Shinjuku Line, is also about 5 minutes away.</li>
<li><strong>Omoide Yokocho:</strong> by the West Exit, about 2 minutes on foot (GO TOKYO). Its official site lists the nearest stations as JR, Odakyu, Keio and Tokyo Metro Marunouchi Line Shinjuku, Seibu-Shinjuku, and Shinjuku-nishiguchi on the Toei Oedo Line.</li>
<li><strong>Between the two:</strong> they are on opposite sides of the JR tracks, Omoide Yokocho on the west side and Golden Gai at the east edge of Kabukicho. No official page gives a walking route or time between them, so we don&rsquo;t either.</li>
</ul>
<p>Which exit is which, and how to cross the station from west to east, is in our <a href="/blog/shinjuku-station-guide">Shinjuku Station guide</a>.</p>
""" + sources(["gtgg", "gtom", "kanko", "omoide"], "Station pages could not be read for this guide, so we give no exit-by-exit route.")

WHEN = """<h2 id="when">When to go</h2>
<ul>
<li><strong>Golden Gai:</strong> &ldquo;most bars in Golden Gai open relatively late in the evening, typically around 20:00&rdquo; (GO TOKYO). Each bar keeps its own hours; one of the associations gives the area&rsquo;s business hours as about 7 p.m. to 5 a.m.</li>
<li><strong>Omoide Yokocho:</strong> no hours for the alley as a whole. Each shop sets its own; some open in the afternoon.</li>
<li><strong>Closed days:</strong> none are published for either alley. Over New Year, check with the bar.</li>
<li><strong>Festivals:</strong> Golden Gai&rsquo;s associations hold street festivals in spring, summer and autumn, when participating bars drop the seat charge. The 2027 dates were not announced when we checked.</li>
</ul>
""" + sources(["gtgg", "sanko", "omoide", "gtom"])

RULES = """<h2 id="rules">House rules, charges and cash</h2>
<h3>Golden Gai</h3>
<p>The Golden Gai association&rsquo;s six rules, in its own words:</p>
<ol>
<li>&ldquo;Smoking is prohibited on the pathway. (This town is made up of wooden row houses. Fire safety precautions are taken seriously)&rdquo;</li>
<li>&ldquo;Drinking while walking or taking drinks from the bars onto the pathway or streets is prohibited.&rdquo;</li>
<li>&ldquo;Proper approval must be obtained for photos or video recordings.&rdquo;</li>
<li>&ldquo;Please do not hang around, sit around or make noise in the pathway and alleys.&rdquo;</li>
<li>&ldquo;There are public toilets nearby. Please do not urinate in the back alleys of the Golden Gai.&rdquo;</li>
<li>&ldquo;Do not damage signs or bars, vandalism and graffiti is strictly prohibited.&rdquo;</li>
</ol>
<ul>
<li><strong>The seat charge:</strong> &ldquo;most pubs charge an admission fee or ot&omacr;shi-dai (ot&omacr;shi is a small dish/snack that is served as soon as the guest sits down) which is separate from the drink charge.&rdquo; It &ldquo;differs from pub to pub&rdquo;; some bars waive it for visitors from abroad, and some have no menu at all. &ldquo;It is advised to clarify the prices beforehand.&rdquo;</li>
<li><strong>Small groups:</strong> &ldquo;Avoid entering bars in large groups.&rdquo; The association suggests 2 to 3 people, and asking at the door before you go in. A few bars are double-size, for 10 to 20.</li>
<li><strong>Give up your seat:</strong> &ldquo;As soon as the bar fills up and gets crowded, it is therefore considered as courteous in the Golden Gai to give up your seat to new guests.&rdquo;</li>
<li><strong>Ask for the next bar:</strong> &ldquo;it&rsquo;s worth asking the owners for recommendations on where to go next.&rdquo;</li>
<li><strong>Alone:</strong> &ldquo;Recently there are many pubs where women on their own can feel safe and comfortable.&rdquo;</li>
<li><strong>Cards:</strong> the associations don&rsquo;t say whether bars take cards. Ask, and carry some cash.</li>
</ul>
<h3>Omoide Yokocho</h3>
<ul>
<li><strong>Cash:</strong> &ldquo;some sixty percent of shops still accept only cash payment&rdquo; (the official site, April 2021): &ldquo;please bring cash when you visit&rdquo;.</li>
<li><strong>Each shop&rsquo;s rules:</strong> &ldquo;there are shops that have a table charge, shops that require each customer to order one drink and one food item as they enter, shops that set a time limit of 90 minutes on each group of customers. Be sure to check before you go in.&rdquo;</li>
<li><strong>Smoking:</strong> &ldquo;smoking is prohibited on the street&rdquo;, and inside only where a shop allows it: &ldquo;Omoide Yokocho is very sensitive about fire.&rdquo;</li>
<li><strong>Toilets:</strong> the shops on Naka-dori have none of their own and share one communal toilet.</li>
</ul>
<figure style="margin:24px 0;text-align:center;">
    <img src="/images/omoide-yokocho-yakitori-800.webp" alt="Yakitori skewers of chicken, leek and green pepper on a white plate" width="800" height="450" style="width:100%;height:auto;border-radius:12px;object-fit:cover;" loading="lazy">
    <figcaption style="font-size:0.82rem;color:#999;margin-top:8px;font-style:italic;">Yakitori, the chicken skewers most of Omoide Yokocho&rsquo;s counters serve. Photo: Arigato Travel.</figcaption>
</figure>
<p>Across Shinjuku City, smoking while walking or standing on the street is banned, except in designated places.</p>
""" + sources(["ggassoc", "sanko", "omoide", "city"])

PHOTOS = """<h2 id="photos">Taking photos</h2>
<ul>
<li><strong>Golden Gai:</strong> &ldquo;Photography is not allowed without permission&rdquo; (GO TOKYO). The association says filming and photography in the area need permission and a fee, &ldquo;even close-ups of the street scenery or of signs alone&rdquo;; inside a bar, ask the bar. People photographing without permission are charged, and the police are called if they keep going.</li>
<li><strong>Omoide Yokocho:</strong> &ldquo;Prior application, consultation and permission is required for street photography within the area&rdquo;; tripods and flash are not allowed, and unauthorised filming is charged on the spot.</li>
<li><strong>A quick phone photo?</strong> Neither association says in words whether that counts. Their rules cover street photography, so ask first, and never photograph other customers without asking.</li>
</ul>
""" + sources(["gtgg", "ggassoc", "sanko", "omoide"])

SAFETY = """<h2 id="safety">Touts and overcharging</h2>
<div class="ps-warn"><strong class="h">Never follow a street tout into a bar</strong>
<p>Shinjuku Police Station: &ldquo;The number of cases where customers follow street touts and are overcharged in bars has been increasing in the Kabukicho area lately although touting on the street is prohibited by the law in Shinjuku.&rdquo; The Tokyo police&rsquo;s advice for tourists: &ldquo;Do not follow street touts under any circumstance.&rdquo;</p></div>
<ul>
<li><strong>How it works:</strong> some touts &ldquo;lure you to their partner bars, and while you are drunk, charge excessive fees or use your credit card without your knowledge&rdquo; (Tokyo police).</li>
<li><strong>Before you order:</strong> on an all-you-can-drink plan, &ldquo;check whether or not the drink you would like to order is included in the menu&rdquo;, and &ldquo;check reviews of bars online in advance&rdquo;.</li>
<li><strong>The law:</strong> Shinjuku City bans touting for bars and clubs in public places, with special anti-touting districts covering Kabukicho 1 and 2 chome and Nishi-Shinjuku 1-chome, so both alleys&rsquo; surroundings.</li>
<li><strong>In trouble:</strong> call <strong>110</strong> (the emergency number, English available) or go to a police box (koban). If it is not an emergency, call <strong>#9110</strong>.</li>
</ul>
<p>The police don&rsquo;t say the alleys&rsquo; own bars are the problem; the warning is about touts in the streets around them.</p>
""" + sources(["mpd", "city"])

HELP = """<h2 id="help">Help nearby</h2>
<ul>
<li><strong>Shinjuku Tourist Information Center</strong> (Shinjuku&rsquo;s tourism bureau): 3-37-2 Shinjuku, 10:00 to 19:00, closed 29 December to 3 January. Free Wi-Fi, an ATM and currency exchange, and coin lockers.</li>
<li><strong>Tokyo Tourist Information Center, Busta Shinjuku</strong> (the expressway bus terminal, 3F): 6:30 to 21:00, every day; luggage storage and currency exchange.</li>
<li><strong>Tokyo Tourist Information Center, Tokyo Metropolitan Government</strong> (Main Building No. 1, 1F, on the west side): 9:30 to 18:30, every day except over New Year.</li>
<li>None of the three is open late, when the alleys are busiest: save the numbers above before you go out.</li>
</ul>
""" + sources(["kanko", "gttic", "mpd"])

HISTORY = """<h2 id="history">How the alleys survived</h2>
<p><strong>Golden Gai</strong> began after the war, in 1947, as a black market. Its two associations go back to two groups of stalls that moved here when the markets by the station were cleared, which is why there are two. After 1958 it became a district of small bars, known in the 1960s and 70s for its literary regulars. It held out against land buyers in the late-1980s bubble, came back as a new generation opened bars in the 2000s, and was partly damaged by a fire in April 2016. Since 2017 Shinjuku City and the local associations have been working towards &ldquo;a town that keeps its character and is safer from disasters&rdquo;.</p>
<p><strong>Omoide Yokocho</strong> grew from a market of street stalls &ldquo;around 1946&rdquo;, where &ldquo;many of the stalls began to sell roast giblets&rdquo;. About 300 shops and stalls were moved out around 1959 for redevelopment; the ones that remained are today&rsquo;s alley. A fire on 24 November 1999 burned about a third of it, and 24 November is now &ldquo;Omoide Yokocho Day&rdquo;.</p>
""" + sources(["ggassoc", "sanko", "city", "omoide"])

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Shinjuku Pocket Guide: no app, works offline</h3>
<p>Shinjuku Station&rsquo;s exits and sides, the trains, lockers and help on one page that works with no signal, handy for finding your way back after a late night. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/shinjuku-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Shinjuku Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""".replace("__SRCQ__", SRCQ)

WORDS = """<p style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">A few words go a long way at a five-seat counter. <a href="/japan-phrasebook?src=__SRCQ__" style="color:#00C9A7;text-decoration:underline;">Fuku&rsquo;s Phrasebook</a> has the ones for eating out, tap to hear them.</p>""".replace("__SRCQ__", SRCQ)

COSTS = """<p>Planning the whole trip? Our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with Tokyo nights, food tours and your own food budget.</p>""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 1 December 2026 against GO TOKYO, the two Golden Gai shop associations, the official Omoide Yokocho site, Shinjuku&rsquo;s tourism bureau, Shinjuku City and the Tokyo Metropolitan Police Department. Bars come and go, so we name none. Where an official page did not tell us something (a walking route between the two alleys, hours for Omoide Yokocho as a whole, whether Golden Gai bars take cards, whether a phone snapshot counts as street photography) we say so instead of guessing, and where the sources differ (how many bars Golden Gai has) we give both. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>1 Dec 2026:</strong> first version: both alleys, getting there, when to go, the house rules, photos, touts, help nearby and the history.</li>
</ul>
</div>"""

CTA = """<div class="cta-box">
            <h3>Planning the rest of Japan?</h3>
            <p>Use PackSmart to create your personalized Japan packing list with smart recommendations based on your travel dates and destinations.</p>
            <a href="https://www.packsmartapp.com/#plan">Start Your Packing List</a>
        </div>"""

# the food tour partner's Shinjuku tours (owner, 1 Dec 2026: the partner's evening tour covers Omoide Yokocho, Kabukicho
# and Golden Gai), the same two photo cards as the Shinjuku Station guide (tools/arigato_row.py)
TOURS_BOX = (__import__("arigato_row").box("arigato-" + SLUG, "Food and drink tours in Shinjuku", __import__("arigato_row").SHINJUKU_CARDS) + "\n"
             # more evening tours from the partner's tour sheet (owner, 1 Dec 2026): one quiet row, its own Sub ID
             + __import__("arigato_row").row("arigato-" + SLUG + "-more", "More evening tours",
                                             [("Sake, cocktail and whisky tour (evening)", "tokyo-luxury-whiskey-cocktail"),
                                              ("Golden Gai tour in Spanish", "golden-gai-spanish")]))


def _card(title, text, slug, tag):
    return ('        <div class="related-card">\n            <div class="related-card-body">\n                <h4>%s</h4>\n                <p>%s</p>\n'
            '                <a href="https://www.packsmartapp.com%s">Read More <span class="related-arrow">&rarr;</span></a>\n                <div class="related-tag">%s</div>\n            </div>\n        </div>\n') % (title, text, slug, tag)


RELATED = ('<div class="related-posts">\n    <h3>Related Guides</h3>\n    <div class="related-grid">\n'
    + _card("Shinjuku Station Guide 2026", "Which side, which exit, the trains to the airports, lockers and help.", "/blog/shinjuku-station-guide", "Station Guide")
    + _card("Japan Travel &amp; Packing Guide 2026", "What to pack, entry rules, money, transport and etiquette for a first trip.", "/blog/japan-travel-packing-guide", "Destination Guide")
    + _card("Japan 7-Day Itinerary on a Budget", "Tokyo and Kyoto in a week, day by day, with what it costs.", "/blog/japan-7-day-itinerary-budget", "Itinerary")
    + '    </div>\n</div>')


AFFILIATE_P = ('<p style="font-size:0.82rem;color:#999;margin-bottom:0.5rem;padding-bottom:0.8rem;border-bottom:1px solid #eee;">'
               'This article contains affiliate links. If you make a purchase through these links, we may earn a small commission at no extra cost to you. '
               '<a href="/affiliate-disclosure" style="color:#00C9A7;">Learn more</a>.</p>')
# take the exact affiliate disclosure paragraph from the template if present
for l in t:
    if l.startswith('<p style="font-size:0.82rem;color:#999;margin-bottom:0.5rem') and "affiliate links" in l:
        AFFILIATE_P = l
        break

# share row, adapted from the template
sr_start = next(i for i, l in enumerate(t) if 'class="share-row"' in l)
sr_end = next(i for i in range(sr_start, len(t)) if t[i].strip() == "</div>")
share = "\n".join(t[sr_start:sr_end + 1])
enc_title = quote(H1, safe="")
share = share.replace("japan-travel-packing-guide", SLUG)
share = re.sub(r"text=[^&\"']*?(?=(%20https|&url|\"))", "text=" + enc_title, share)
share = re.sub(r"media=[^&\"']*", "media=" + quote(SITE + "/og-default.png", safe=""), share)
share = re.sub(r"description=[^\"']*", "description=" + enc_title, share)


BODY = "\n\n".join([
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published December 1, 2026 · Last updated December 2026 · Facts checked 1 Dec 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    WARN_CSS,
    '<p>Two of Tokyo&rsquo;s last post-war alleys sit a few minutes either side of Shinjuku Station: Golden Gai, around 280 tiny bars in six lanes, and Omoide Yokocho, a smoky row of yakitori counters. '
    'Both are easy to enjoy once you know their rules. This guide puts the official answers in one place, from where they are and when they open to seat charges, photos and touts, with a clear note where we could not confirm something.</p>',
    toc_html,
    QUICK,
    GOLDEN,
    OMOIDE,
    GETTING,
    WHEN,
    RULES,
    WORDS,
    PHOTOS,
    TOURS_BOX,
    SAFETY,
    HELP,
    HISTORY,
    airalo,
    COSTS,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>More of Tokyo by night?</strong> Our <a href="/blog/shinjuku-station-guide">Shinjuku Station guide</a> covers the exits and the last trains to the airports.\n</div>',
    share,
    faq_html(),
    CTA,
    ABOUT,
    RELATED,
])
# one Sources list before the FAQ instead of a note under each section (as w98), names only (D59)
_src_keys = []
def _gather(m):
    for k in m.group(1).split():
        if k not in _src_keys:
            _src_keys.append(k)
    rest = m.group(2).split(CHECKED, 1)[1].strip() if CHECKED in m.group(2) else m.group(2).strip()
    return '<p class="ps-note">%s</p>' % rest if rest else ""
BODY = re.sub(r'<p class="ps-note" data-src="([^"]*)">(.*?)</p>\n?', _gather, BODY, flags=re.S)
if "data-src=" in BODY or len(_src_keys) < 8:
    die("source notes not gathered (%d sources)" % len(_src_keys))
_unused = sorted(set(SRC) - set(_src_keys))
if _unused:
    die("sources listed but not used on the page: %r" % _unused)
SOURCES = ('<h2 id="sources">Sources</h2>\n<p>Every fact on this page comes from the official sources below, '
           'read on 1 December 2026. Opening hours, house rules and charges change, so check them on the night.</p>\n'
           + '<details class="ps-srcbox"><summary>Show all %d official sources</summary>\n<ul class="ps-sources">\n' % len(_src_keys)
           + "".join("<li>%s</li>\n" % esc(SRC[k]) for k in _src_keys) + "</ul></details>")
_faq = BODY.index('<h2 id="faq">')
BODY = BODY[:_faq] + SOURCES + "\n\n" + BODY[_faq:]

# hero button: a quiet way to the Shinjuku Pocket Guide from the top of the article (as w96, w99, w100, w101, w102)
HERO_CTA = ('        <div style="margin:48px 0 0;text-align:center;">'
            '<a href="#save-offline" onclick="try{window.gtag&&gtag(\'event\',\'pocket_prompt\',{event_category:\'engagement\',action:\'open_hero\',page_path:location.pathname});}catch(e){}" '
            'style="display:inline-flex;align-items:center;gap:12px;background:#00C9A7;color:#0f0f23;text-align:left;padding:12px 14px 12px 20px;width:340px;max-width:100%;box-sizing:border-box;border-radius:12px;text-decoration:none;min-height:44px;box-shadow:0 6px 18px rgba(0,0,0,.28);line-height:1.2;">'
            '<span style="flex:1;min-width:0;text-align:left;">'
            '<span style="display:block;font-weight:700;font-size:0.8rem;opacity:0.8;">Save to your phone</span>'
            '<span style="display:block;font-weight:800;font-size:1.05rem;margin-top:2px;">Shinjuku Station Pocket Guide</span>'
            '<span style="display:block;font-weight:600;font-size:0.8rem;margin-top:2px;opacity:0.8;">No app, works offline</span></span>'
            '<span aria-hidden="true" style="flex:none;width:40px;height:40px;border-radius:50%;background:#F97316;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 6px rgba(0,0,0,.18);">'
            '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><rect x="6.5" y="2.5" width="11" height="19" rx="2.6"/><path d="M12 8.5v6M9 11.5h6"/></svg></span>'
            '</a></div>')

head = "\n".join([
    "<!DOCTYPE html>",
    '<html lang="en">',
    "<head>",
    '    <meta charset="UTF-8">',
    '    <meta name="viewport" content="width=device-width, initial-scale=1.0">',
    '<meta name="robots" content="max-image-preview:large">',
    "    <title>%s</title>" % esc(TITLE),
    '    <meta name="description" content="%s">' % html.escape(DESC),
    '    <meta name="keywords" content="%s">' % html.escape(KEYWORDS),
    '    <link rel="canonical" href="%s">' % URL,
    '    <meta property="og:title" content="%s">' % html.escape(TITLE),
    '    <meta property="og:description" content="%s">' % html.escape(DESC),
    '    <meta property="og:url" content="%s">' % URL,
    '    <meta property="og:type" content="article">',
    '    <meta property="og:site_name" content="PackSmart">',
    '    <meta property="og:image" content="%s/og-default.png">' % SITE,
    '    <meta name="twitter:card" content="summary_large_image">',
    '    <meta name="twitter:title" content="%s">' % html.escape(TITLE),
    '    <meta name="twitter:description" content="%s">' % html.escape(DESC),
    '    <meta name="twitter:image" content="%s/og-default.png">' % SITE,
    '    <meta property="article:author" content="PackSmart">',
    '    <meta property="article:section" content="Travel">',
    line(25), line(26), line(28),
    "\n".join(t[28:35]),
    ld(ld_article),
    ld(ld_crumbs),
    "\n".join(t[84:454]),
    line(462),
    ld(ld_faq),
    "</head>",
    "<body>",
    "\n".join(t[NAV0:NAV1 + 1]),
    "",
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, 30 Nov 2026)
    __import__("hero_scene").scene("alley-night"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Destination Guide • Japan · Published 1 Dec 2026 · __READ__ min read</div>',
    HERO_CTA,
    "</div>",
    "",
    '    <div class="content">',
    "",
])
tail = "\n".join(["    </div>", ""] + t[FOOT:])

page = head + "\n" + BODY + "\n\n" + tail
page = page.replace("__READ__", str(READ_MIN))


def add_labels(m):
    tbl = m.group(0)
    heads = [re.sub(r"<[^>]+>", "", h).strip() for h in re.findall(r"<th>(.*?)</th>", tbl, re.S)]
    def row(r):
        i = [0]
        def cell(c):
            lab = heads[i[0]] if i[0] < len(heads) else ""
            i[0] += 1
            return '<td data-label="%s">' % html.escape(lab, quote=True)
        return re.sub(r"<td>", cell, r.group(0))
    return re.sub(r"<tr>(?:(?!</tr>).)*</tr>", row, tbl, flags=re.S)


page = re.sub(r'<div class="ps-scroll">.*?</div>', add_labels, page, flags=re.S)
if "India" in re.sub(r"<script[^>]*>.*?</script>", "", page, flags=re.S) and False:
    pass
# neutral rule check (visible text and JSON-LD)
bad = re.findall(r"\b(India|Indian|INR|Rs\.?|rupee|lakh|Aadhaar|UPI|VFS|BLS)\b|₹", page)
if bad:
    die("neutral-rule violation in generated page: %r" % sorted(set(map(str, bad))))
if "data-ps-placement=\"pickups-japan\"" in page or "airalo-japan" in page:
    die("placement id rename failed")

# GA4 click names for the Sakura and Japan Bullet Train partner links (idempotent)
for _dom, _nm in (("p.sakuramobile.jp", "Sakura_Mobile"), ("japan-bullettrain.com", "Japan_Bullet_Train"), ("klook.tpo.lu", "Klook")):
    if "'%s'" % _dom not in page:
        page = page.replace("'klook.tpx.li': 'Klook',", "'%s': '%s',\n        'klook.tpx.li': 'Klook'," % (_dom, _nm), 1)
    if "'%s'" % _dom not in page:
        die("could not add %s to the affiliate click map" % _dom)


for _bad in ("Fukuoka", "yatai", "Hakata", "Nakasu", "Tenjin", "Nagahama", "hakata-pocket", "oden"):
    if re.search(r"\b%s\b" % re.escape(_bad), re.sub(r"<script[^>]*>.*?</script>", "", BODY, flags=re.S)):
        die("leftover text from another guide in the Golden Gai article: %r" % _bad)
if re.search(r"__[A-Z][A-Z_]+__", page):
    die("placeholder left in the page: %r" % re.search(r"__[A-Z][A-Z_]+__", page).group(0))
# every partner link on the page sends the referrer and is labelled sponsored (w72 checks this too)
for _a in re.findall(r'<a [^>]*href="https?://(?:www\.)?(?:japan-bullettrain\.com|getyourguide\.com|[a-z.]*airalo|airalo\.tpx\.li|[a-z.]*tpx\.li|[a-z.]*tpo\.lu)[^"]*"[^>]*>', page):
    _rel = re.search(r'rel="([^"]*)"', _a)
    if not _rel or not {"nofollow", "noopener", "sponsored"} <= set(_rel.group(1).split()) or "noreferrer" in _rel.group(1):
        die("partner link without rel=\"nofollow noopener sponsored\": %s" % _a[:160])
for _pid in ("arigato-" + SLUG, "arigato-" + SLUG + "-more", "airalo-" + SLUG):
    if page.count('data-ps-placement="%s"' % _pid) != 1:
        die("placement %s not on the page exactly once" % _pid)
PUB = os.path.join(ROOT, "public")
for _p in ("shinjuku-pocket.html", "blog/shinjuku-station-guide.html", "blog/japan-travel-packing-guide.html", "blog/japan-7-day-itinerary-budget.html", "japan-phrasebook.html", "japan-budget.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)


# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/fukuoka-yatai" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Fukuoka yatai card (anchor for the new card) was not found: run w103 first")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Golden Gai and Omoide Yokocho: title card with red lanterns" width="680" height="340" loading="lazy">\n'
            '            <div class="blog-card-body">\n'
            '                <span class="tag">Destination Guide</span>\n'
            '                <h2>%s</h2>\n'
            '                <p>%s</p>\n'
            '                <span class="meta">December 1, 2026 &middot; %d min read</span>\n'
            '                <br><span class="read-more">Read more &rarr;</span>\n'
            '            </div>\n'
            '        </a>\n') % (SLUG, CARD_IMG, esc(H1), CARD_TEXT, READ_MIN)
    bl_new = bl.replace(m.group(1), m.group(1) + card, 1)

sm = open(SITEMAP, encoding="utf-8").read()
orig = sm
if ("/blog/%s</loc>" % SLUG) not in sm:
    entry = ("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n") % (URL, TODAY)
    if "</urlset>" not in sm:
        die("sitemap has no </urlset>")
    sm = sm.replace("</urlset>", entry + "</urlset>", 1)


def make_card_img(write=False):
    """A plain dark title card in the style of the other route cards: the two names and a row of red lanterns."""
    dst = os.path.join(PUB, "images", CARD_IMG)
    if os.path.isfile(dst):
        return None
    try:
        from PIL import Image, ImageDraw, ImageFont
    except Exception:
        die("Pillow is needed once to make public/images/" + CARD_IMG)
    fb = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    fr = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    if not (os.path.isfile(fb) and os.path.isfile(fr)):
        die("DejaVu Sans is needed once to make public/images/" + CARD_IMG)
    if not write:
        return None
    W, H, S = 680, 340, 2
    im = Image.new("RGB", (W * S, H * S))
    px = im.load()
    c0, c1 = (15, 15, 35), (30, 64, 175)
    for y in range(H * S):
        for x in range(W * S):
            t_ = min(1.0, max(0.0, (x / (W * S)) * 0.55 + (y / (H * S)) * 0.45))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t_) for i in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    big = ImageFont.truetype(fb, 46 * S)
    small = ImageFont.truetype(fr, 21 * S)
    d.text((44 * S, 92 * S), "Golden Gai", font=big, fill=(255, 255, 255))
    d.text((44 * S, 146 * S), "& Omoide Yokocho", font=ImageFont.truetype(fb, 34 * S), fill=(255, 255, 255))
    d.text((46 * S, 218 * S), "Shinjuku's old alleys", font=small, fill=(201, 209, 240))
    def P(pts, c):
        d.polygon([(x * S, y * S) for x, y in pts], fill=c)
    def R(x0, y0, x1, y1, c):
        d.rectangle((x0 * S, y0 * S, x1 * S, y1 * S), fill=c)
    for i, cx in enumerate((470, 520, 570, 620)):                                # a row of red lanterns
        cy = 70 + (i % 2) * 14
        d.line((cx * S, (cy - 34) * S, cx * S, (cy - 16) * S), fill=(20, 22, 58), width=2 * S)
        d.ellipse(((cx - 30) * S, (cy - 30) * S, (cx + 30) * S, (cy + 30) * S), fill=(255, 179, 71, 45))
        d.ellipse(((cx - 15) * S, (cy - 20) * S, (cx + 15) * S, (cy + 20) * S), fill=(233, 69, 96))
        d.line(((cx - 13) * S, (cy - 4) * S, (cx + 13) * S, (cy - 4) * S), fill=(20, 22, 58), width=2 * S)
        d.line(((cx - 13) * S, (cy + 6) * S, (cx + 13) * S, (cy + 6) * S), fill=(20, 22, 58), width=2 * S)
    R(0, 284, W, H, (29, 33, 80))
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


make_card_img(write=False)

# ---- a link from the Shinjuku Station guide (indexed) to this page, before its "Car rental" section, where w105 puts the
#      food tour box sits too (idempotent: marker ps-gg-link)
SJ = os.path.join(BLOG, "shinjuku-station-guide.html")
sj = open(SJ, encoding="utf-8").read()
sj_new = sj
if "ps-gg-link" not in sj:
    _h = list(re.finditer(r'<h2\b[^>]*>\s*Car rental for trips outside Tokyo\s*</h2>', sj))
    if len(_h) != 1:
        die("Shinjuku Station guide: the car rental heading (anchor for the link) was not found once")
    _link = ('<p id="ps-gg-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">'
             'Going out in Shinjuku tonight? Our <a href="/blog/%s?src=sj_guide" style="color:#00C9A7;text-decoration:underline;">Golden Gai and Omoide Yokocho guide</a> '
             'covers the two old alleys, the house rules and seat charges, and the touts to avoid.</p>\n\n') % SLUG
    sj_new = sj[:_h[0].start()] + _link + sj[_h[0].start():]

# ---- a "Night out" card in the Shinjuku Pocket Guide's Find tab, before the trip planner card (owner, 1 Dec 2026):
#      the short rules offline, from the same official sources; a <details> card, so it needs no script
#      (marker id="ggNight")
PK = os.path.join(PUB, "shinjuku-pocket.html")
pk = open(PK, encoding="utf-8").read()
pk_new = pk
if 'id="ggNight"' not in pk:
    if pk.count("<!-- ps-pg-plan -->") != 1:
        die("Shinjuku Pocket Guide: the planner card anchor was not found once")
    _night = ('<details class="card" id="ggNight" style="margin:14px 0 4px"><summary style="cursor:pointer;font-weight:800;font-size:1.02rem">'
              '&#127982; Night out: Golden Gai and Omoide Yokocho</summary>'
              '<ul style="margin:10px 0 0 1.1rem;padding:0;font-size:.95rem;line-height:1.5">'
              '<li><b>Golden Gai:</b> about 5 min on foot from the East Exit side, in Kabukicho 1-chome. Most bars open around 20:00.</li>'
              '<li><b>Omoide Yokocho:</b> by the West Exit, about 2 min on foot.</li>'
              '<li><b>Ask first:</b> most Golden Gai bars add a seat or snack charge on top of drinks; some Omoide Yokocho shops have a table charge, a one-drink-one-dish rule or a time limit.</li>'
              '<li><b>Bring cash</b>, go in a small group, and ask before you sit down.</li>'
              '<li><b>No smoking or drinking in the alleys.</b> Photos there need the associations&rsquo; permission.</li>'
              '<li><b>Never follow a street tout.</b> In trouble: <a href="tel:110">110</a> (English available); not an emergency: <a href="tel:%239110">#9110</a>.</li>'
              '</ul><p style="margin:10px 0 0;font-size:.85rem;color:#555">From GO TOKYO, the alleys&rsquo; associations and the Tokyo police, checked 1 Dec 2026. '
              '<a href="/blog/__SLUG__?src=pk_shinjuku">The full guide</a> (needs internet).</p></details>\n').replace("__SLUG__", SLUG)
    pk_new = pk.replace("<!-- ps-pg-plan -->", _night + "<!-- ps-pg-plan -->", 1)

# ---- write (all checks passed)
changed = []
_n = make_card_img(write=True)
if _n:
    changed.append(_n)
old = open(OUT, encoding="utf-8").read() if os.path.isfile(OUT) else None
if old != page:
    open(OUT, "w", encoding="utf-8").write(page)
    changed.append("%s.html (%s bytes)" % (SLUG, len(page.encode("utf-8"))))
if bl_new != bl:
    open(BLOGLIST, "w", encoding="utf-8").write(bl_new)
    changed.append("blog.html (article card)")
if sj_new != sj:
    open(SJ, "w", encoding="utf-8").write(sj_new)
    changed.append("shinjuku-station-guide.html (link to this page)")
if pk_new != pk:
    open(PK, "w", encoding="utf-8").write(pk_new)
    changed.append("shinjuku-pocket.html (Night out card)")
if sm != orig:
    open(SITEMAP, "w", encoding="utf-8").write(sm)
    changed.append("sitemap.xml")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
