#!/usr/bin/env python3
"""
w108: new page /blog/cost-of-living-japan (1 Dec 2026). An article for the search "cost of living in Japan" (owner's
Keyword Planner exports of 1 Dec 2026: about 50K a month, low competition), for people planning a long stay, students,
people moving for work and remote workers. What households spend, rent and moving in, bills, food, getting around, health
insurance and pension, taxes and wages, students and inflation. Built from the Golden Gai generator (w107): same template,
helpers, FAQ, related posts and the one Sources list; official sources are NAMED in plain text, never linked (D59).

Prices in the text (owner, 1 Dec 2026, D60): the figures ARE the article, so unlike other articles the body carries yen
amounts, but only official statistics and official tariffs, each with its period and source. Refresh them when the
Statistics Bureau publishes new data (the household survey each February, the Retail Price Survey each month).

Run from the repo root:  python3 tools/w108_cost_of_living_page.py   (right after w107 in CLAUDE.md's order)
Then: w64, w88, w89, w65, w66, w69, w75 (Packy, topic "japan"), w76, w77 (band, kind "living"), w79, w73, w97 and w72
(see CLAUDE.md for the order). A card on /blog (this script).

Facts: ONLY from docs/research/japan-cost-of-living-sources.md (read 1 Dec 2026 from the Statistics Bureau of Japan and
e-Stat, the Japan Pension Service, the National Tax Agency, Tokyo's Bureaus of Taxation and Waterworks, Tokyo Gas,
Toshima City, Nerima City, MHLW and JASSO). Not confirmed, so the page says so: operator train fares (JR East, Tokyo
Metro refused the sandbox), TEPCO's own electricity example, deposit and key money amounts, employees' insurance rates.

Partner blocks, kept light on purpose (owner, 1 Dec 2026): the eSIM tiles (airalo-cost-of-living-japan) in the "Visiting,
not moving?" box. SafetyWing's box comes from w64 at the end, as on every article; the insurance section itself names no
partner: residents join National Health Insurance (Toshima City: even with travel insurance).

Hero: a drawn evening street of low apartment blocks and a corner shop (tools/hero_scene.py, kind "town-evening"). The
blog card image public/images/cost-of-living-card-680.webp is drawn here with Pillow; an existing copy is kept.

What it does (idempotent):
  1. Builds public/blog/cost-of-living-japan.html from the site template plus new body content.
  2. Makes public/images/cost-of-living-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Golden Gai card.
  4. Adds the page to public/sitemap.xml.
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
SLUG = "cost-of-living-japan"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-01"
READ_MIN = 10   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_living"   # ?src= on our own links from this page

TITLE = "Cost of Living in Japan 2026: Rent, Food, Bills and Insurance | PackSmart Blog"
H1 = "Cost of Living in Japan 2026: Rent, Food, Bills and Insurance, from Official Figures"
DESC = ("What living in Japan costs, from official figures: household spending, rent, bills, food prices, health insurance, "
        "pension, tax and wages, Tokyo and all Japan.")
KEYWORDS = ("cost of living in Japan, cost of living in Tokyo, rent in Tokyo, living expenses Japan, Japan national health insurance, "
            "national pension Japan, minimum wage Japan, international student living costs Japan, moving to Japan")
CARD_IMG = "cost-of-living-card-680.webp"
CARD_TEXT = ("What households spend, rent, bills, food prices, health insurance, pension, tax and wages, from Japan's official figures.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 1 December 2026; the URLs are in
#      docs/research/japan-cost-of-living-sources.md.
CHECKED = "Checked 1 December 2026."
SRC = {
    "fies": "Statistics Bureau of Japan: Family Income and Expenditure Survey, 2025 yearly average (summary, two-or-more-person and one-person household tables) and the latest month",
    "hls": "Statistics Bureau of Japan: 2023 Housing and Land Survey, rented dwellings (Japanese)",
    "rps": "Statistics Bureau of Japan: Retail Price Survey, Tokyo ward area prices for November 2026, via e-Stat (Japanese)",
    "cpi": "Statistics Bureau of Japan: Consumer Price Index, 2025 yearly average, October 2026 (all Japan) and mid-November 2026 (Tokyo ward area)",
    "jasso": "Study in Japan (JASSO): Living Costs and Expenses, Accommodation, and Insurance",
    "tgas": "Tokyo Gas: gas rates for January 2027 meter readings, press release of 27 November 2026 (Japanese)",
    "water": "Tokyo Metropolitan Government Bureau of Waterworks: the basic charge waiver (Japanese)",
    "nenkin": "Japan Pension Service: National Pension enrollment, contributions and exemptions; Employees' Pension Insurance contributions",
    "toshima": "Toshima City: National Health Insurance (NHI)",
    "nerima": "Nerima City: National Health Insurance Guidebook 2026 (English)",
    "nta": "National Tax Agency: Consumption Tax, basic knowledge",
    "taxtokyo": "Tokyo Metropolitan Government Bureau of Taxation: individual resident tax (Japanese)",
    "mhlw": "Ministry of Health, Labour and Welfare: regional minimum wages for FY2026 (Japanese)",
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
    ("How much does it cost to live in Japan per month?",
     "Japan's household survey puts the average spending of a one-person household at 173,042 yen a month in 2025, and of a household of two or more people (2.87 people on average) "
     "at 314,001 yen, or 357,613 yen in Tokyo's 23 wards. JASSO's survey of international students puts their living costs at 105,000 yen a month on average, 130,000 yen in Tokyo, not counting tuition. "
     "These are averages, and the household survey includes people who own their home and pay no rent."),
    ("How much is rent in Tokyo?",
     "The Retail Price Survey puts private rent in Tokyo's 23 wards at 10,098 yen per 3.3 m2 a month in November 2026, so a 20 m2 flat comes to about 61,000 yen (our sum). "
     "JASSO calls 60,000 yen \"a reasonable target\" for an apartment in Tokyo, against 30,000 to 40,000 yen in more rural areas. The national average rent was 59,656 yen a month in the 2023 Housing and Land Survey."),
    ("What do you pay when you move into a flat in Japan?",
     "JASSO: \"In many cases, you will have to pay shiki-kin (security deposit equal to a few months' rent), rei-kin (gratuity money), real estate agent's commissions, or other fees in advance\". "
     "You usually need a guarantor, or a contract with a guarantee company instead. No official source gives typical amounts, so ask for an itemised quote."),
    ("Do foreigners have to join National Health Insurance?",
     "Yes, if you are registered as a resident and not in another public scheme, such as an employer's health insurance. Toshima City: you must enroll \"even if you are enrolled in foreign student life insurance... or travel casualty insurance\". "
     "People staying three months or less are exempt. With the insurance you pay 30% of medical costs at the clinic."),
    ("How much is the National Pension?",
     "17,920 yen a month for fiscal year 2026 (Japan Pension Service). Everyone living in Japan between 20 and 60 must join, whatever their nationality; employees join through their employer instead. "
     "People on a low income can apply for a full or partial exemption, and students can apply to postpone payment."),
    ("What is the minimum wage in Japan?",
     "For FY2026 it is 1,280 yen an hour in Tokyo (from 1 October 2026) and 1,177 yen on average across Japan, weighted by workers. Each prefecture sets its own and the dates differ (MHLW)."),
    ("Is Japan getting more expensive?",
     "Prices rose 3.2% in 2025 and were 2.3% higher in October 2026 than a year before (Consumer Price Index, all Japan). Food rose fastest in 2025, up 6.8%, but rice fell back in 2026: "
     "a 5 kg bag of Koshihikari cost 3,544 yen in Tokyo in November 2026, against 5,448 yen a year earlier."),
    ("What is the consumption tax in Japan?",
     "10%, or 8% on food and non-alcoholic drinks you take away, and on newspapers by subscription. Eating in at a restaurant and alcohol are taxed at 10% (National Tax Agency)."),
    ("Is Tokyo more expensive than Osaka or Fukuoka?",
     "For households of two or more people, yes: 357,613 yen a month in Tokyo's 23 wards in 2025, against 290,595 yen in Osaka city, 301,345 yen in Kyoto and 304,083 yen in Fukuoka. "
     "For students, JASSO puts Tokyo at 130,000 yen a month, Kinki (which includes Osaka) at 101,000 yen and Kyushu at 82,000 yen."),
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
    "about": [{"@type": "Place", "name": "Japan"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Cost of living in Japan", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: what a month costs"),
    ("spending", "What households spend"),
    ("rent", "Rent and moving in"),
    ("bills", "Electricity, gas and water"),
    ("food", "Food and eating out"),
    ("transport", "Getting around"),
    ("insurance", "Health insurance and pension"),
    ("tax", "Taxes and wages"),
    ("students", "International students"),
    ("prices", "Are prices rising?"),
    ("visiting", "Visiting, not moving?"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About these figures"),
]
TOC_SHORT = {
    "quick": "Quick answer", "spending": "Spending", "rent": "Rent", "bills": "Bills", "food": "Food", "transport": "Transport",
    "insurance": "Insurance", "tax": "Tax and wages", "students": "Students", "prices": "Prices", "visiting": "Visiting",
    "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "A month, in yen"),
    ("spending", "&#128202;", "Spending", "Tokyo and all Japan"),
    ("rent", "&#127968;", "Rent", "And moving in"),
    ("bills", "&#128161;", "Bills", "Power, gas, water"),
    ("food", "&#127834;", "Food", "Shop and eat out"),
    ("transport", "&#128643;", "Transport", "Fares and passes"),
    ("insurance", "&#127973;", "Insurance", "NHI and pension"),
    ("students", "&#127891;", "Students", "JASSO figures"),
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
<h2>Quick answer: what a month costs in Japan</h2>
<ul>
<li><strong>Living alone:</strong> one-person households spent <strong>173,042 yen a month</strong> on average in 2025 (all Japan).</li>
<li><strong>A household of two or more</strong> (2.87 people on average): <strong>314,001 yen a month</strong> across Japan, <strong>357,613 yen</strong> in Tokyo&rsquo;s 23 wards.</li>
<li><strong>Students from abroad:</strong> <strong>105,000 yen a month</strong> on average, <strong>130,000 yen in Tokyo</strong>, not counting tuition (JASSO).</li>
<li><strong>Rent:</strong> about <strong>10,100 yen per 3.3 m&sup2;</strong> a month for a private flat in Tokyo&rsquo;s 23 wards; JASSO calls 60,000 yen &ldquo;a reasonable target&rdquo; in Tokyo.</li>
<li><strong>On top, if you live here:</strong> National Health Insurance (set by your city, from last year&rsquo;s income) and the National Pension, <strong>17,920 yen a month</strong> in FY2026.</li>
<li><strong>Prices:</strong> up <strong>2.3%</strong> on a year earlier in October 2026; rice is down by about a third since last November.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From Japan&rsquo;s Statistics Bureau, JASSO and the Japan Pension Service, checked 1 Dec 2026. Household figures are averages per household, not per person, and include people who own their home.</p>
</div>"""

SPENDING = """<h2 id="spending">What households spend</h2>
<p>Japan&rsquo;s Family Income and Expenditure Survey records what thousands of households spend each month. Its 2025 averages, in yen per household per month:</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>What</th><th>All Japan</th><th>Tokyo&rsquo;s 23 wards</th></tr></thead>
<tbody>
<tr><td><strong>Total spending</strong></td><td><strong>314,001</strong></td><td><strong>357,613</strong></td></tr>
<tr><td>Food</td><td>89,754</td><td>107,063</td></tr>
<tr><td>&nbsp;&nbsp;of which eating out</td><td>14,446</td><td>22,740</td></tr>
<tr><td>Housing (see the note on rent)</td><td>18,665</td><td>28,050</td></tr>
<tr><td>Electricity, gas and water</td><td>24,544</td><td>21,656</td></tr>
<tr><td>Furniture and household goods</td><td>12,869</td><td>13,459</td></tr>
<tr><td>Clothes and shoes</td><td>9,702</td><td>12,698</td></tr>
<tr><td>Medical care</td><td>15,785</td><td>20,205</td></tr>
<tr><td>Transport and phone</td><td>45,562</td><td>38,805</td></tr>
<tr><td>Education</td><td>11,936</td><td>18,697</td></tr>
<tr><td>Culture and leisure</td><td>30,796</td><td>41,896</td></tr>
<tr><td>Other</td><td>54,387</td><td>55,083</td></tr>
</tbody></table></div>
<ul>
<li><strong>Who this is:</strong> households of two or more people, 2.87 people on average across Japan and 2.9 in Tokyo&rsquo;s 23 wards. Divide by household size for a rough figure per person.</li>
<li><strong>Living alone:</strong> one-person households spent 173,042 yen a month in 2025: food 44,659, housing 21,667, electricity, gas and water 13,333, transport and phone 19,190, culture and leisure 20,250. One-person households in Japan&rsquo;s major cities spent 183,824 yen. The survey publishes no Tokyo figure for people living alone.</li>
<li><strong>Other cities</strong> (two or more people): Osaka 290,595 yen, Kyoto 301,345 yen, Fukuoka 304,083 yen a month.</li>
<li><strong>Cars or trains:</strong> Tokyo households spent 10,161 yen a month on public transport and 18,310 yen on cars; across Japan it was 5,593 and 28,308 yen.</li>
<li><strong>The rent figure is low for a reason:</strong> it is averaged over everyone, and most households in the survey own their home. Only 15.7% of the Tokyo households (and 35.1% of people living alone, across Japan) paid rent. If you will rent, use the next section.</li>
</ul>
""" + sources(["fies"])

RENT = """<h2 id="rent">Rent and moving in</h2>
<ul>
<li><strong>All Japan:</strong> the 2023 Housing and Land Survey puts the average rent at <strong>59,656 yen a month</strong>, up 7.1% on 2018. A private flat in a concrete or steel building averaged 68,548 yen, a wooden one 54,409 yen, public housing 24,961 yen. Per tatami mat, rent averaged 3,403 yen.</li>
<li><strong>Tokyo&rsquo;s 23 wards:</strong> private rent was <strong>10,098 yen per 3.3 m&sup2;</strong> a month in November 2026 (9,902 yen a year earlier), so a 20 m&sup2; studio comes to about 61,000 yen (our sum). UR housing averaged 5,387 yen per 3.3 m&sup2;.</li>
<li><strong>JASSO&rsquo;s guide for students:</strong> &ldquo;In more rural areas, you may find an apartment for around 30,000 yen to 40,000 yen a month, but within Tokyo 60,000 yen would be reasonable target.&rdquo; A room in the dormitory of JASSO&rsquo;s own Tokyo Japanese language centre costs 28,000 yen.</li>
<li><strong>Moving in:</strong> &ldquo;In many cases, you will have to pay shiki-kin (security deposit equal to a few months&rsquo; rent), rei-kin (gratuity money), real estate agent&rsquo;s commissions, or other fees in advance&rdquo; (JASSO). You generally need a guarantor, or a contract with a guarantee company instead. No official source gives typical amounts, so ask the agent for an itemised quote before you sign.</li>
<li><strong>Dormitories</strong> need &ldquo;no shiki-kin (security deposit), rei-kin (gratuity money) or renewal fees&rdquo; (JASSO).</li>
</ul>
""" + sources(["hls", "rps", "jasso"])

BILLS = """<h2 id="bills">Electricity, gas and water</h2>
<ul>
<li><strong>What households pay:</strong> 24,544 yen a month for electricity, gas and water for households of two or more (2025, all Japan), 13,333 yen for people living alone, of which electricity 7,337 yen.</li>
<li><strong>Electricity in Tokyo:</strong> the Retail Price Survey&rsquo;s sample bill for 402 kWh a month was <strong>15,775 yen</strong> in November 2026 (14,340 yen a year earlier).</li>
<li><strong>Gas:</strong> Tokyo Gas&rsquo;s standard household bill, for 30 m&sup3; a month, is <strong>6,718 yen</strong> for December 2026 meter readings and 6,726 yen for January 2027 readings, the January bill after a government subsidy of 4 yen per m&sup3; (6,846 yen without it). On Tokyo Gas&rsquo;s rate for 21 to 80 m&sup3; a month, the basic charge is 1,206 yen a month.</li>
<li><strong>Water:</strong> in Tokyo&rsquo;s 23 wards, 20 m&sup3; a month cost 2,475 yen for water and 2,068 yen for sewerage in November 2026, the same as a year before. The basic water charge for the pipe most homes have is 860 yen a month before tax; Tokyo waived it for four months in the summers of 2025 and 2026.</li>
</ul>
""" + sources(["fies", "rps", "tgas", "water"], "TEPCO&rsquo;s own electricity examples could not be read for this guide, so the electricity figure is the Statistics Bureau&rsquo;s.")

FOOD = """<h2 id="food">Food and eating out</h2>
<p>Average prices in Tokyo&rsquo;s 23 wards, November 2026, from the Statistics Bureau&rsquo;s monthly Retail Price Survey, with November 2025 for comparison. Supermarkets and brands vary, so treat these as a guide.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Item</th><th>Nov 2026</th><th>Nov 2025</th></tr></thead>
<tbody>
<tr><td>Rice, Koshihikari, 5 kg</td><td>3,544 yen</td><td>5,448 yen</td></tr>
<tr><td>White bread, 1 kg</td><td>574 yen</td><td>538 yen</td></tr>
<tr><td>Milk, 1 litre</td><td>260 yen</td><td>264 yen</td></tr>
<tr><td>Eggs, 10</td><td>324 yen</td><td>315 yen</td></tr>
<tr><td>Chicken, 100 g</td><td>167 yen</td><td>157 yen</td></tr>
<tr><td>Pork belly, 100 g</td><td>303 yen</td><td>287 yen</td></tr>
<tr><td>Cabbage, 1 kg</td><td>293 yen</td><td>197 yen</td></tr>
<tr><td>Onions, 1 kg</td><td>300 yen</td><td>479 yen</td></tr>
<tr><td>Rice ball (onigiri)</td><td>189 yen</td><td>182 yen</td></tr>
<tr><td>Bento (makunouchi)</td><td>655 yen</td><td>631 yen</td></tr>
<tr><td>Beer, 6 &times; 350 ml</td><td>1,098 yen</td><td>1,202 yen</td></tr>
<tr><td>Toilet paper, 1,000 m</td><td>986 yen</td><td>843 yen</td></tr>
</tbody></table></div>
<p><strong>Eating out in Tokyo</strong>, November 2026: a bowl of ramen 624 yen, curry rice 932 yen, a beef bowl (gyudon) 495 yen, a hamburger 280 yen, one plate at a conveyor-belt sushi restaurant 257 yen, coffee at a self-service caf&eacute; 314 yen or at a traditional coffee shop (kissaten) 611 yen, and 500 ml of beer in a restaurant 664 yen.</p>
<p>Households of two or more spent 89,754 yen a month on food in 2025 across Japan, 107,063 yen in Tokyo; people living alone spent 44,659 yen.</p>
""" + sources(["rps", "fies"], "The survey pages read do not say whether these prices include consumption tax.")

TRANSPORT = """<h2 id="transport">Getting around</h2>
<ul>
<li><strong>A train ticket in Tokyo:</strong> the Retail Price Survey&rsquo;s private railway fare for 11 km was 260 yen in November 2026.</li>
<li><strong>A commuter pass</strong> (teiki) for the same 11 km: 54,268 yen for six months, about 9,000 yen a month; a student pass 23,668 yen for six months.</li>
<li><strong>Bus and taxi:</strong> a city bus ride of 7 km 230 yen; a 4 km taxi ride 1,800 yen.</li>
<li><strong>Petrol:</strong> 172 yen a litre in Tokyo, November 2026.</li>
<li><strong>Phone:</strong> households of two or more spent 11,661 yen a month on phones and post across Japan in 2025; people living alone 6,403 yen.</li>
</ul>
""" + sources(["rps", "fies"], "JR East&rsquo;s and Tokyo Metro&rsquo;s own fare pages could not be read for this guide, so the fares are the Statistics Bureau&rsquo;s.")

INSURANCE = """<h2 id="insurance">Health insurance and pension</h2>
<p>If you live in Japan, two monthly costs come on top of everyday spending.</p>
<ul>
<li><strong>National Health Insurance (NHI):</strong> &ldquo;Foreigners registered as residents in Japan must also enroll in the NHI if they will not enroll in any other public health insurance&rdquo; (Toshima City). People in another public scheme, such as an employer&rsquo;s health insurance, don&rsquo;t join NHI. People staying three months or less are exempt. Register at your city or ward office within 14 days, and you must join &ldquo;even if you are enrolled in foreign student life insurance... or travel casualty insurance&rdquo;.</li>
<li><strong>What you pay at the clinic:</strong> 30% of the bill (20% for young children).</li>
<li><strong>What NHI costs:</strong> each city sets its own premium, per household, from last year&rsquo;s income and the number of members. In Nerima City (Tokyo), FY2026, the medical part is 7.51% of income plus 47,600 yen a year per member, with further parts for elderly care support and, for members aged 40 to 64, long-term care. JASSO: &ldquo;Premiums are reduced if your previous year&rsquo;s income is below a certain threshold. However, your income must be declared in order to qualify.&rdquo; Toshima City: &ldquo;There are no student discounts.&rdquo;</li>
<li><strong>Don&rsquo;t fall behind:</strong> with unpaid premiums &ldquo;you may not be able to change your status of residence or renew your visa&rdquo; (Toshima City).</li>
<li><strong>National Pension:</strong> &ldquo;All residents of Japan between age 20 and 60, regardless of nationality, must enroll.&rdquo; The contribution is <strong>17,920 yen a month</strong> in FY2026. On a low income you can apply for a partial exemption (leaving 4,480, 8,960 or 13,440 yen a month to pay), and students can apply to postpone payment. Employees pay into the Employees&rsquo; Pension Insurance through their salary, shared half and half with the employer.</li>
</ul>
""" + sources(["toshima", "nerima", "jasso", "nenkin"], "The employees&rsquo; pension and health insurance rates were not on the pages read, so we give none.")

TAX = """<h2 id="tax">Taxes and wages</h2>
<ul>
<li><strong>Consumption tax:</strong> 10% on most things; 8% on food and non-alcoholic drinks you take away and on newspapers by subscription. Eating in and alcohol are taxed at 10%.</li>
<li><strong>Resident tax:</strong> if you have an address in Tokyo on 1 January, you pay resident tax on the previous year&rsquo;s income: 10% (4% to Tokyo and 6% to your ward or city), plus a flat 4,000 yen a year and the national forest environment tax of 1,000 yen collected with it.</li>
<li><strong>Minimum wage, FY2026:</strong> <strong>1,280 yen an hour in Tokyo</strong> (from 1 October 2026), 1,231 yen in Osaka, 1,180 yen in Kyoto, 1,114 yen in Fukuoka, and 1,177 yen on average across Japan. Each prefecture sets its own, and the start dates differ.</li>
<li><strong>Household income:</strong> working households of two or more had a disposable income of 532,408 yen a month in 2025 across Japan, 631,827 yen in Tokyo. People living alone and working: 314,148 yen.</li>
</ul>
""" + sources(["nta", "taxtokyo", "mhlw", "fies"])

STUDENTS = """<h2 id="students">International students</h2>
<p>JASSO&rsquo;s 2023 survey of privately funded international students puts their living costs, not counting tuition, at <strong>105,000 yen a month</strong> on average:</p>
<ul>
<li><strong>Where the money goes:</strong> housing 41,000 yen (57,000 yen in Tokyo), food 32,000, utilities 8,000, hobbies and fun 8,000, getting to school 4,000, insurance and medical 3,000, other 9,000 yen.</li>
<li><strong>By region:</strong> Tokyo 130,000 yen; Kanto 123,000; Kinki (Osaka, Kyoto) 101,000; Hokkaido 94,000; Chubu 89,000; Chugoku 84,000; Tohoku and Kyushu 82,000; Shikoku 80,000 yen.</li>
<li><strong>Insurance:</strong> students staying three months or more join National Health Insurance like everyone else.</li>
</ul>
""" + sources(["jasso"])

PRICES = """<h2 id="prices">Are prices rising?</h2>
<ul>
<li><strong>2025:</strong> consumer prices rose <strong>3.2%</strong> across Japan; food rose 6.8%, electricity, gas and water 3.6%, housing 1.0%.</li>
<li><strong>Now:</strong> prices in October 2026 were <strong>2.3%</strong> higher than a year earlier across Japan, and 2.8% higher in Tokyo&rsquo;s 23 wards in the mid-November early figure. Rice (other than Koshihikari) was down 29.8% on a year earlier; hotel stays were up 6.7%.</li>
<li><strong>Household spending</strong> rose 4.6% in 2025 (0.9% after inflation) for households of two or more.</li>
</ul>
""" + sources(["cpi", "fies"])

VISIT = """<div class="ps-about" id="visiting">
<h2>Visiting, not moving?</h2>
<p>A trip costs something different: hotels, rail tickets and sights instead of rent and insurance. Our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises a trip from official prices where they exist, and our <a href="/japan?src=__SRCQ__">Japan hub</a> has the airport and station guides.</p>
</div>""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About these figures</h2>
<p>Written by PackSmart. Every figure was checked on 1 December 2026 against Japan&rsquo;s Statistics Bureau (the household survey, the Retail Price Survey, the Housing and Land Survey and the Consumer Price Index), the Japan Pension Service, the National Tax Agency, Tokyo&rsquo;s Bureaus of Taxation and Waterworks, Tokyo Gas, Toshima and Nerima cities, the Ministry of Health, Labour and Welfare and JASSO. Household figures are averages per household. We add nothing of our own except one clearly marked sum. Where an official page did not tell us something (deposit and key money amounts, employees&rsquo; insurance rates, the rail operators&rsquo; own fares) we say so. We update the page when the Statistics Bureau publishes new figures. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>1 Dec 2026:</strong> first version.</li>
</ul>
</div>"""

CTA = """<div class="cta-box">
            <h3>Packing for a long stay in Japan?</h3>
            <p>Use PackSmart to create your personalized Japan packing list with smart recommendations based on your travel dates and destinations.</p>
            <a href="https://www.packsmartapp.com/#plan">Start Your Packing List</a>
        </div>"""


def _card(title, text, slug, tag):
    return ('        <div class="related-card">\n            <div class="related-card-body">\n                <h4>%s</h4>\n                <p>%s</p>\n'
            '                <a href="https://www.packsmartapp.com%s">Read More <span class="related-arrow">&rarr;</span></a>\n                <div class="related-tag">%s</div>\n            </div>\n        </div>\n') % (title, text, slug, tag)


RELATED = ('<div class="related-posts">\n    <h3>Related Guides</h3>\n    <div class="related-grid">\n'
    + _card("Japan Travel &amp; Packing Guide 2026", "What to pack, entry rules, money, transport and etiquette for a first trip.", "/blog/japan-travel-packing-guide", "Destination Guide")
    + _card("Japan Trip Cost Calculator", "Itemise a trip: nights, rail, airports and sights, from official prices where they exist.", "/japan-budget", "Planner")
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
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published December 1, 2026 · Last updated December 2026 · Figures checked 1 Dec 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    '<p>Thinking of moving to Japan, studying there or staying a few months? This guide puts Japan&rsquo;s own official figures in one place: what households spend, rent and moving in, '
    'bills, food prices, getting around, health insurance and pension, taxes and wages. Every number has its date and source, and where an official page did not tell us something, we say so.</p>',
    toc_html,
    QUICK,
    SPENDING,
    RENT,
    BILLS,
    FOOD,
    TRANSPORT,
    INSURANCE,
    TAX,
    STUDENTS,
    PRICES,
    VISIT,
    airalo,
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
           'read on 1 December 2026. Prices, premiums and tax rules change, so check the current figures with each source.</p>\n'
           + '<details class="ps-srcbox"><summary>Show all %d official sources</summary>\n<ul class="ps-sources">\n' % len(_src_keys)
           + "".join("<li>%s</li>\n" % esc(SRC[k]) for k in _src_keys) + "</ul></details>")
_faq = BODY.index('<h2 id="faq">')
BODY = BODY[:_faq] + SOURCES + "\n\n" + BODY[_faq:]

# hero button: a quiet way to the Shinjuku Pocket Guide from the top of the article (as w96, w99, w100, w101, w102)
HERO_CTA = ""   # no Pocket Guide for this page; the calculator is linked in the "Visiting, not moving?" box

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
    __import__("hero_scene").scene("town-evening"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Living in Japan · Published 1 Dec 2026 · __READ__ min read</div>',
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

# GA4 click names for partner links the template's click map lacks (idempotent)
for _dom, _nm in (("p.sakuramobile.jp", "Sakura_Mobile"), ("japan-bullettrain.com", "Japan_Bullet_Train"), ("klook.tpo.lu", "Klook")):
    if "'%s'" % _dom not in page:
        page = page.replace("'klook.tpx.li': 'Klook',", "'%s': '%s',\n        'klook.tpx.li': 'Klook'," % (_dom, _nm), 1)
    if "'%s'" % _dom not in page:
        die("could not add %s to the affiliate click map" % _dom)


for _bad in ("Golden Gai", "Omoide", "yakitori", "Kabukicho", "tout", "shinjuku-pocket"):
    if re.search(r"\b%s\b" % re.escape(_bad), re.sub(r"<script[^>]*>.*?</script>", "", BODY, flags=re.S)):
        die("leftover text from another guide in the cost of living article: %r" % _bad)
if re.search(r"__[A-Z][A-Z_]+__", page):
    die("placeholder left in the page: %r" % re.search(r"__[A-Z][A-Z_]+__", page).group(0))
# every partner link on the page sends the referrer and is labelled sponsored (w72 checks this too)
for _a in re.findall(r'<a [^>]*href="https?://(?:www\.)?(?:japan-bullettrain\.com|getyourguide\.com|[a-z.]*airalo|airalo\.tpx\.li|[a-z.]*tpx\.li|[a-z.]*tpo\.lu)[^"]*"[^>]*>', page):
    _rel = re.search(r'rel="([^"]*)"', _a)
    if not _rel or not {"nofollow", "noopener", "sponsored"} <= set(_rel.group(1).split()) or "noreferrer" in _rel.group(1):
        die("partner link without rel=\"nofollow noopener sponsored\": %s" % _a[:160])
for _pid in ("airalo-" + SLUG,):
    if page.count('data-ps-placement="%s"' % _pid) != 1:
        die("placement %s not on the page exactly once" % _pid)
PUB = os.path.join(ROOT, "public")
for _p in ("japan.html", "blog/japan-travel-packing-guide.html", "blog/japan-7-day-itinerary-budget.html", "japan-budget.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)


# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/golden-gai-omoide-yokocho" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Golden Gai card (anchor for the new card) was not found: run w107 first")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Cost of living in Japan: title card with a shopping receipt in yen" width="680" height="340" loading="lazy">\n'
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
    d.text((44 * S, 92 * S), "Cost of living", font=big, fill=(255, 255, 255))
    d.text((44 * S, 146 * S), "in Japan", font=ImageFont.truetype(fb, 34 * S), fill=(255, 255, 255))
    d.text((46 * S, 218 * S), "From official figures", font=small, fill=(201, 209, 240))
    def P(pts, c):
        d.polygon([(x * S, y * S) for x, y in pts], fill=c)
    def R(x0, y0, x1, y1, c):
        d.rectangle((x0 * S, y0 * S, x1 * S, y1 * S), fill=c)
    # a shopping receipt with a zigzag foot and a yen sign
    P([(470, 40), (610, 40), (610, 230)] + [(610 - k * 14, 230 + (7 if k % 2 else 0)) for k in range(1, 11)] + [(470, 230)], (244, 245, 251))
    for k, y in enumerate(range(96, 200, 18)):
        R(488, y, 488 + (70 if k % 2 else 96), y + 5, (190, 196, 220))
        R(560, y, 592, y + 5, (150, 158, 196))
    d.text((514 * S, 46 * S), "\u00a5", font=ImageFont.truetype(fb, 40 * S), fill=(233, 69, 96))
    R(0, 284, W, H, (29, 33, 80))
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


make_card_img(write=False)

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
if sm != orig:
    open(SITEMAP, "w", encoding="utf-8").write(sm)
    changed.append("sitemap.xml")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
