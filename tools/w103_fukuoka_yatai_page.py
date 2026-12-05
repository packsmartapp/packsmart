#!/usr/bin/env python3
"""
w103: new page /blog/fukuoka-yatai (30 Nov 2026). An article for the search "fukuoka yatai" (owner's Keyword Planner
export of 30 Nov 2026: 1K to 10K a month, low competition; until now only a section of the Hakata Station guide and a
tab of its Pocket Guide). The visit itself: the areas (Nakasu and Neo-Nakasu, Tenjin, Nagahama, the smaller spots), the
subway to each, what to order, a visit step by step with the city guide's phrases, paying (cash, some cards or QR, the
city's LINE account that shows which stalls are open), rules and manners (children, going alone, luggage, toilets),
weather, food safety, why the stalls survive, and the Hakata Pocket Guide. Built from the Peace Park generator (w102):
same template, helpers, tables, FAQ, related posts and the one Sources list; official sources are NAMED in plain text,
never linked (D59).

Run from the repo root:  python3 tools/w103_fukuoka_yatai_page.py   (right after w102 in CLAUDE.md's order)
Then: w48 and w49 (the trip picker), w64, w88, w65, w66, w69, w75 (Packy, topic "fukuoka", starters "yatai"), w76,
w77 (band, kind "beyond"), w79, w87, w92, w97 and w72 (see CLAUDE.md for the order). A card on /blog (this script).

Facts: ONLY from docs/research/fukuoka-yatai-sources.md (read 30 Nov 2026 from Fukuoka City, its official tourist guide
in English and Japanese, the city guide's English yatai map and Fukuoka City Subway) and the "Yatai food stalls" and
subway sections of docs/research/fukuoka-sources.md. No prices from single stalls (the note gives them only as examples).
Not confirmed, so the page says so: a typical spend, rules on smoking and photographing other customers, the last
trains back from Tenjin and Nakasu-Kawabata, which bank of the river the Nakasu stalls stand on; the sources differ on
how many stalls take cards, so the page says "carry cash; some take cards or QR payment".

Partner blocks (no Klook, hotels, car rental or Shinkansen box): a tours and tickets search for Fukuoka yatai food tours
(placement gyg-fukuoka-yatai, cmp ps-fukuoka-yatai-gyg) with a "Popular" row of two searches (Fukuoka food tours;
Dazaifu day trips; placement gyg-fukuoka-yatai-picks, cmp ps-fukuoka-yatai-1 and -2), a luggage storage callout with the
owner's Fukuoka link (the city guide says to leave luggage in lockers or at the hotel; placement fukuoka-yatai-luggage,
same tracked link as the Hakata guide) and the eSIM tiles (airalo-fukuoka-yatai). SafetyWing comes from w64.

Hero: the drawn yatai-by-the-river night scene the Hakata guide uses (tools/hero_scene.py, kind "yatai"). The blog card
image public/images/fukuoka-yatai-card-680.webp is drawn here with Pillow (a stall with its lanterns); an existing copy
is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/fukuoka-yatai.html from the site template plus new body content.
  2. Makes public/images/fukuoka-yatai-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Peace Memorial Park card.
  4. Adds the page to public/sitemap.xml.
The link to this page from the Hakata Station article (its yatai section) is written by its own generator (w98).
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
SLUG = "fukuoka-yatai"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-11-30"
READ_MIN = 12   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_yatai"   # ?src= on our own links from this page

TITLE = "Fukuoka Yatai 2026: Where to Find the Food Stalls, What to Order and How It Works | PackSmart Blog"
H1 = "Fukuoka Yatai 2026: Where to Find the Food Stalls, What to Order and How It Works"
DESC = ("Fukuoka's yatai food stalls: the areas and the subway to each, opening hours, what to order, how to sit, order "
        "and pay, and the city's rules.")
KEYWORDS = ("Fukuoka yatai, Fukuoka food stalls, yatai Nakasu, yatai Tenjin, Nagahama yatai, Hakata ramen yatai, "
            "how to order at a yatai, yatai cash or card, Fukuoka yatai open today, Fukuoka yatai etiquette")
CARD_IMG = "fukuoka-yatai-card-680.webp"
CARD_TEXT = ("Where the stalls are and the subway to each, the hours, what to order, how to sit, order and pay, and the "
             "city's own rules.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 30 November 2026; the URLs are in
#      docs/research/fukuoka-yatai-sources.md and fukuoka-sources.md.
CHECKED = "Checked 30 November 2026."
_GF = "Fukuoka City official tourist guide: "
_CY = "Fukuoka City: "
SRC = {
    "gfyatai": _GF + "Yatai food stalls",
    "gfhowto": _GF + "how to enjoy yatai",
    "gffood": _GF + "regular yatai favorites",
    "gfmap": _GF + "Fukuoka Yatai Official Map and useful information (PDF, April 2026)",
    "gfins": _GF + "The Ins-and-Outs of Yatai, and the Nagahama and new stall articles",
    "yoka": "Yokanavi (Fukuoka City official city guide, Japanese): the yatai list, beginners' and families' guides, and food safety",
    "cyqa": _CY + "yatai questions and answers (Japanese)",
    "cyord": _CY + "Yatai Basic Ordinance (Japanese)",
    "cylist": _CY + "stalls holding a permit, and the 2026 open call plot maps (Japanese)",
    "cyline": _CY + "the FUKUOKA GUIDE LINE account and yatai opening status (Japanese)",
    "cyhist": _CY + "yatai history, the open calls and the number of stalls by year (Japanese)",
    "subroute": "Fukuoka City Subway: route map and travel times",
    "subfare": "Fukuoka City Subway: 1 Day Pass and touch payment",
    "airinfo": "Fukuoka Airport: tourist information (the yatai concierge)",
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


airalo = block("airalo-japan").replace("airalo-japan", "airalo-fukuoka-yatai")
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
    ("Where are the yatai in Fukuoka?",
     "In three main areas: Nakasu (by the Naka River, including the Neo-Nakasu stalls at the north tip of Nakasu), Tenjin (along major streets such as Watanabe-dori and Showa-dori; "
     "about half of all the stalls) and Nagahama (near the port, about 10 minutes' walk from Akasaka Station). A few stand elsewhere, for example near Hakata Station's Chikushi exit."),
    ("What time do the yatai open?",
     "Fukuoka's official guide: \"Some stalls open as early as 6:00 p.m. but most stalls open between 6:30 p.m. and 7:00 p.m. Most of the stalls close around midnight.\" "
     "They have no fixed days off; many close on stormy or rainy nights, sometimes without warning."),
    ("How do I know which yatai are open tonight?",
     "Fukuoka City's official LINE account, FUKUOKA GUIDE, shows which stalls are open: a light bulb on each stall reports when it is switched on, from about 18:00. "
     "The account can be set to English, and you can search by area, by food or by \"open now\"."),
    ("Do yatai take credit cards?",
     "Some do, most do not. The official guide says to carry cash; its list of stalls marks 18 of 97 as taking cards and more as taking some cashless payment such as QR codes. "
     "Pay when you leave."),
    ("What should I order at a yatai?",
     "The official guide's favourites are tonkotsu ramen (one bowl each, not shared), yakiramen (stir-fried ramen with no soup), yakitori, oden (served at about 80% of stalls and quick to come), "
     "bite-sized gyoza and mentaiko omelette. Order at least one drink and one dish per person."),
    ("Can I bring children to a yatai?",
     "Yes. The city guide says children are welcome and suggests going early, before the queues; its list marks 78 of 97 stalls as children OK. "
     "The stalls stand on pavements close to the road, so keep a small child seated beside you."),
    ("Can I go to a yatai alone?",
     "Yes. \"It's also fine to go on your own\" (official guide); many people do. Stalls seat about 10 and you share benches, so groups of 2 or 3 are easiest to fit in."),
    ("Is there a toilet at a yatai?",
     "No: \"There are no toilets in yatai. Ask the staff where the nearest toilets are.\" Every stall must have a toilet it can direct you to, and the official map marks public toilets."),
    ("Can I take yatai food away?",
     "No. \"Takeout is not allowed at yatai. Order only what you can eat.\" Stalls also cannot serve raw food: no sashimi, salads or seared dishes."),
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
    "about": [{"@type": "City", "name": "Fukuoka"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Fukuoka Yatai", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)



TOC = [
    ("quick", "Quick answer: where, when, cash"),
    ("areas", "The yatai areas"),
    ("getting-there", "Getting there by subway"),
    ("what-to-eat", "What to order"),
    ("how-it-works", "How a visit works, step by step"),
    ("paying", "Paying, and finding stalls that are open"),
    ("manners", "Rules and manners: children, bags, toilets"),
    ("weather", "Rain, wind and winter"),
    ("safety", "Is the food safe?"),
    ("history", "Why Fukuoka still has yatai"),
    ("save-offline", "The Hakata Pocket Guide"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "areas": "Areas", "getting-there": "Subway", "what-to-eat": "What to order",
    "how-it-works": "Step by step", "paying": "Paying", "manners": "Manners", "weather": "Weather", "safety": "Food safety",
    "history": "History", "save-offline": "Pocket Guide", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Where, when, cash"),
    ("areas", "&#127982;", "Areas", "Nakasu, Tenjin, Nagahama"),
    ("getting-there", "&#128647;", "Subway", "5 to 10 min from Hakata"),
    ("what-to-eat", "&#127836;", "What to order", "Ramen, oden, yakitori"),
    ("how-it-works", "&#128101;", "Step by step", "Sit, order, pay"),
    ("paying", "&#128180;", "Paying", "Cash, open tonight?"),
    ("manners", "&#128118;", "Manners", "Kids, bags, toilets"),
    ("weather", "&#9748;", "Weather", "Rain and winter"),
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
<h2>Quick answer: Fukuoka&rsquo;s yatai</h2>
<ul>
<li><strong>What:</strong> about 100 open-air food stalls on Fukuoka&rsquo;s streets and riverside, &ldquo;the most yatai of any city in Japan&rdquo;. About 10 seats each, shared benches.</li>
<li><strong>When:</strong> most open between <strong>18:30 and 19:00</strong> and close <strong>around midnight</strong>. No fixed days off, but many close on rainy or stormy nights.</li>
<li><strong>Where:</strong> <strong>Tenjin</strong> (about half of the stalls), <strong>Nakasu</strong> by the river, and <strong>Nagahama</strong> by the port. The subway from Hakata takes about 5 to 10 minutes.</li>
<li><strong>Open tonight?</strong> Fukuoka City&rsquo;s LINE account &ldquo;FUKUOKA GUIDE&rdquo; shows which stalls are open, in English, from about 18:00.</li>
<li><strong>Pay:</strong> carry <strong>cash</strong>; some stalls take cards or QR payment. Pay when you leave.</li>
<li><strong>Order:</strong> at least one drink and one dish each. No takeaway, no raw food.</li>
<li><strong>No toilets</strong> at the stalls and little room for bags: leave luggage at your hotel or in a locker.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From Fukuoka City and its official tourist guide, checked 30 Nov 2026. Stalls change, so check the city&rsquo;s map or LINE account on the night.</p>
</div>"""

AREAS = """<h2 id="areas">The yatai areas</h2>
<p>The city&rsquo;s English yatai map (April 2026) names three main areas, &ldquo;The ability to hop between these areas is part of the fun.&rdquo; The city guide listed 97 stalls on 30 November 2026: Tenjin 50, Nakasu 35, Nagahama 6, elsewhere 6.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Area</th><th>Where</th><th>The city&rsquo;s words</th><th>Nearest subway</th></tr></thead>
<tbody>
<tr><td><strong>Tenjin</strong></td><td>Along big streets such as Watanabe-dori and Showa-dori, near the Bank of Japan, Daimaru and Mitsukoshi, and BiVi Fukuoka</td><td>&ldquo;Find your favorites&rdquo;: &ldquo;perfect for going straight from a shopping spree to a yatai&rdquo;; coffee and bar-themed stalls</td><td>Tenjin or Tenjin-minami, 1 to 2 min&rsquo;s walk (depends on the stall)</td></tr>
<tr><td><strong>Nakasu</strong> and <strong>Neo-Nakasu</strong></td><td>By the Naka River: Neo-Nakasu at the north tip of Nakasu, the other Nakasu stalls in Seiryu Park and near Higashi-Nakashima Bridge</td><td>&ldquo;Sparkling and vibrant&rdquo;; known for &ldquo;sticking to the basics. Ramen, yakiramen, and oden&rdquo;, and often queues</td><td>Nakasu-Kawabata: Exit 2, about 3 to 5 min for Neo-Nakasu; Exit 1, 6 to 10 min for Seiryu Park</td></tr>
<tr><td><strong>Nagahama</strong></td><td>Nagahama Yatai Street, 3-14 Nagahama, near the port; revived in 2023</td><td>&ldquo;Leisurely and relaxing&rdquo;: the birthplace of the thin Nagahama ramen noodles; mentaiko and Chinese dishes</td><td>Akasaka, about 10 min&rsquo;s walk</td></tr>
<tr><td><strong>Elsewhere</strong></td><td>A few near Hakata Station&rsquo;s Chikushi exit, in Gion, Akasaka and Kashii</td><td>&nbsp;</td><td>Hakata Station&rsquo;s Chikushi side, about 2 min&rsquo;s walk</td></tr>
</tbody></table></div>
<ul>
<li><strong>Arriving early</strong> helps: the city guide suggests &ldquo;aiming early around 18:00 to grab a spot&rdquo; in Tenjin.</li>
<li><strong>The map:</strong> the city guide&rsquo;s &ldquo;Fukuoka Yatai Official Map&rdquo; (April 2026) shows the stalls by area, 15 recommended for beginners, cards-accepted icons and the public toilets. It is published on the city guide&rsquo;s site, in English.</li>
<li><strong>Help at the airport:</strong> the city&rsquo;s yatai concierge at the international terminal&rsquo;s tourist information recommends stalls to visitors from abroad.</li>
</ul>
""" + sources(["gfmap", "gfyatai", "gfins", "cylist", "yoka", "airinfo"])

GETTING = """<h2 id="getting-there">Getting there by subway</h2>
<ul>
<li><strong>From Hakata Station</strong> (Airport Line): Nakasu-Kawabata about 4 minutes, Tenjin about 6, Akasaka (for Nagahama) about 8. The Nanakuma Line from Hakata reaches Kushida Shrine in about 1 minute and Tenjin-minami in about 3.</li>
<li><strong>From Fukuoka Airport</strong> (Airport Line): Nakasu-Kawabata about 9 minutes, Tenjin about 11, Akasaka about 13.</li>
<li><strong>Fares:</strong> the subway&rsquo;s 1 Day Pass is 640 yen (child 320); a contactless card is capped at the same 640 yen a day.</li>
<li><strong>Last trains:</strong> the subway timetables show the last trains from Hakata at 0:38 towards the airport and 0:40 towards Tenjin, and around 0:30 on the Nanakuma Line. We could not read the last trains back from Tenjin or Nakasu-Kawabata, so check them at the station before a late night.</li>
<li><strong>Hopping between areas:</strong> Nakasu-Kawabata and Tenjin are next to each other on the Airport Line.</li>
</ul>
<p>Coming from Hakata Station? Its two gates, the subway entrances and the lockers by floor are in our <a href="/blog/hakata-station-guide">Hakata Station guide</a>.</p>
""" + sources(["subroute", "subfare", "gfmap"], "Check the last train for your station on the night.")

FOOD = """<h2 id="what-to-eat">What to order</h2>
<p>&ldquo;Many offer ramen of course, but you can enjoy plenty of original offerings too&rdquo; (the city guide). Its favourites, in its own words:</p>
<ul>
<li><strong>Ramen:</strong> &ldquo;most of which are made with tonkotsu (pork bone) soup&rdquo;, topped with charsiu pork and green onions. &ldquo;Ordering one bowl per person is standard&rdquo;: eat it yourself, don&rsquo;t share.</li>
<li><strong>Yakiramen:</strong> ramen noodles stir-fried in pork bone broth, with no soup: &ldquo;A Fukuoka soul food said to have originated in a yatai.&rdquo;</li>
<li><strong>Oden:</strong> eggs, white radish, konjac, beef tendon and more, simmered in dashi; served at about 80% of stalls and &ldquo;especially popular during the winter months&rdquo;. &ldquo;Oden can be served as soon as it is ordered, so we recommend you order it right after entering.&rdquo; The yellow paste is Japanese mustard.</li>
<li><strong>Yakitori:</strong> grilled skewers, mostly chicken, usually with salt and pepper: &ldquo;order about three skewers per person first and then order more after&rdquo;.</li>
<li><strong>Gyoza:</strong> &ldquo;Fukuoka&rsquo;s bite-sized gyōza are famous&rdquo;; the red paste is a spicy yuzu-pepper or chilli sauce.</li>
<li><strong>Mentai tamagoyaki:</strong> an omelette with mentaiko, the spiced pollock roe that is a Fukuoka speciality, usually shared.</li>
<li><strong>Drinks:</strong> beer, sake, shochu, highballs, oolong tea (served cold unless you ask), cola and orange juice. In winter, shochu with hot water is &ldquo;highly recommended&rdquo;.</li>
</ul>
<p><strong>Prices</strong> are on each stall&rsquo;s menu, and the city requires stalls to show them, including the day&rsquo;s price for &ldquo;market price&rdquo; items. There is no official typical spend; check the menu before you order.</p>
""" + sources(["gffood", "gfyatai", "gfmap", "yoka", "gfins", "cyqa"])

HOWTO = """<h2 id="how-it-works">How a visit works, step by step</h2>
<ol>
<li><strong>Choose by the menu:</strong> many stalls show their recommended dishes at the entrance. A quieter stall is easier for a first visit. If there is a queue, join the end of it.</li>
<li><strong>Ask before you sit:</strong> &ldquo;Ask a staff member, &lsquo;Two people. OK?&rsquo;&rdquo;, or show the number on your fingers. &ldquo;Taking a seat without a word may startle the staff.&rdquo; Even a full-looking stall may make room; in winter, put your head between the plastic sheets and ask.</li>
<li><strong>Sit close:</strong> seats are shared, about 10 a stall; on a bench sit towards the middle, not the very end.</li>
<li><strong>Order:</strong> check the prices on the menu, then a drink and at least one dish each. Oden comes fastest. Speak up: it is noisy.</li>
<li><strong>Talk, or don&rsquo;t:</strong> &ldquo;you do not have to talk just because it is a yatai&rdquo;, and not everyone wants to chat.</li>
<li><strong>Move on:</strong> &ldquo;Don&rsquo;t linger at one stall—go yatai hopping.&rdquo; The city guide suggests about three stalls in a night, and leaving when you have finished eating if it is busy.</li>
<li><strong>Pay as you leave:</strong> &ldquo;Check please.&rdquo;</li>
</ol>
<h3>Phrases from the city&rsquo;s map</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>English</th><th>Japanese</th></tr></thead>
<tbody>
<tr><td>How long is the wait?</td><td>Dono kurai machi masuka?</td></tr>
<tr><td>What do you recommend?</td><td>Osusume wa nan desuka?</td></tr>
<tr><td>I&rsquo;ll have the same.</td><td>Onaji mono wo kudasai.</td></tr>
<tr><td>Cheers!</td><td>Kampai!</td></tr>
<tr><td>It&rsquo;s very delicious.</td><td>Totemo oishii desu.</td></tr>
</tbody></table></div>
""" + sources(["gfhowto", "gfmap", "yoka", "gfins"])

PAYING = """<h2 id="paying">Paying, and finding stalls that are open</h2>
<ul>
<li><strong>Carry cash.</strong> &ldquo;Have cash. Some stalls do not accept credit cards.&rdquo; The official sources differ on how many take cards (the guide&rsquo;s English page says about 10%; its list of stalls marks 18 of 97 for cards and more for some cashless payment such as QR codes), so ask before you order if you need to pay by card.</li>
<li><strong>Charges:</strong> most stalls serve no compulsory starter and charge no cover; some bar-style stalls do. The city guide&rsquo;s list marks 74 of 97 with no charge or starter. Check how it works when you sit down.</li>
<li><strong>English menus:</strong> the city guide&rsquo;s list marks 65 of 97 stalls with a multilingual menu.</li>
<li><strong>Which stalls are open tonight:</strong> Fukuoka City&rsquo;s official LINE account, <strong>FUKUOKA GUIDE</strong>: &ldquo;when the IoT light bulb fitted to a stall is switched on&rdquo;, the account shows it as open, from about 18:00. Search by your location, by food or by &ldquo;open now&rdquo;; it can be set to English, and its chat (&ldquo;AI Oichan, the yatai regular&rdquo;) suggests a stall.</li>
<li><strong>New Year:</strong> fewer stalls, but some open over the holidays.</li>
</ul>
""" + sources(["gfmap", "gfyatai", "yoka", "cyline"])

MANNERS = """<h2 id="manners">Rules and manners: children, bags, toilets</h2>
<ul>
<li><strong>Your part of the rules:</strong> the city&rsquo;s Yatai Basic Ordinance asks customers to use the stalls &ldquo;with consideration for the living environment of the residents&rdquo; nearby. Keep the noise down late at night.</li>
<li><strong>Bags:</strong> &ldquo;Try not to take luggage with you&rdquo;; leave it at your hotel or in a locker, and keep what you bring at your feet. With a suitcase, say so as you come in.</li>
<li><strong>Toilets:</strong> &ldquo;There are no toilets in yatai. Ask the staff where the nearest toilets are.&rdquo; Every stall must have one it can send you to; the official map marks public toilets, some underground ones open until 0:30.</li>
<li><strong>Children:</strong> welcome; go early to avoid the queues. The stalls are on pavements by the road, so keep a small child seated beside you. A &ldquo;children OK&rdquo; stall does not necessarily offer anything special for children.</li>
<li><strong>Alone:</strong> fine, and common; groups of 2 or 3 fit in most easily.</li>
<li><strong>No takeaway:</strong> &ldquo;Order only what you can eat.&rdquo;</li>
<li><strong>Not stated:</strong> the city&rsquo;s yatai pages we read give no rule on smoking or on photographing other customers. Ask before you take a photo of people at the stall.</li>
</ul>
__BAGS__
""" + sources(["gfhowto", "gfmap", "cyord", "cyqa", "yoka"])

WEATHER = """<h2 id="weather">Rain, wind and winter</h2>
<ul>
<li><strong>Rain and wind:</strong> stalls &ldquo;will often be closed in the event of strong winds or heavy rain ... sometimes they may do so without any warning&rdquo;. On a doubtful night, check the LINE account or the stall&rsquo;s own page before you go.</li>
<li><strong>Winter:</strong> the stalls are wrapped in panels and plastic sheeting, &ldquo;warmer than you&rsquo;d think, but still colder than a normal restaurant&rdquo;; bring a warm layer. It is the season for oden and hot shochu.</li>
</ul>
""" + sources(["gfins", "yoka", "gfmap"])

SAFETY = """<h2 id="safety">Is the food safe?</h2>
<ul>
<li><strong>Water:</strong> &ldquo;Fukuoka&rsquo;s yatai have access to the city&rsquo;s water supply&rdquo;: the city has laid water and drains at each site, and stalls cook and wash up with tap water.</li>
<li><strong>Cooked through:</strong> meat and fish are prepared before the stall opens and cooked right through before serving, so there is no sashimi, salad or seared dish at a yatai.</li>
<li><strong>Checked:</strong> only stalls with a business licence that meet hygiene standards may trade; the city patrols and publishes the written instructions it issues, stall by stall.</li>
</ul>
""" + sources(["yoka", "gfmap", "cyqa", "cylist"])

HISTORY = """<h2 id="history">Why Fukuoka still has yatai</h2>
<p>&ldquo;Yatai were destined to disappear,&rdquo; the city writes. There were 427 in 1965 and 120 by 2016. In 2013 Fukuoka made the Yatai Basic Ordinance, &ldquo;the first in Japan&rdquo;, and since 2016 it has chosen new stall owners by open call, for up to 10 years each: five calls have produced 56 stalls, and a sixth, for 23 plots in Nakasu, Tenjin and Nagahama, opens on 1 April 2027. In 2026 there were 100.</p>
""" + sources(["cyhist"])

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Hakata Pocket Guide: no app, works offline</h3>
<p>Hakata Station&rsquo;s two gates, the subway to Tenjin and the airport, the trains on to Kyushu and the yatai rules on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/hakata-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Hakata Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""".replace("__SRCQ__", SRCQ)

COSTS = """<p>Planning the whole trip? Our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with Fukuoka nights and your own food budget.</p>""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 30 November 2026 against Fukuoka City (its yatai pages, the Yatai Basic Ordinance and its lists), the city&rsquo;s official tourist guide in English and Japanese, the city&rsquo;s English yatai map, Fukuoka City Subway and Fukuoka Airport. Stalls come and go, so we name none. Where an official page did not tell us something (a typical spend, smoking and photo rules, the last trains back from Tenjin and Nakasu-Kawabata) we say so instead of guessing, and where the sources differ (how many stalls take cards) we give both. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>30 Nov 2026:</strong> first version: the areas, the subway, what to order, how a visit works, paying and finding open stalls, manners, weather, food safety and the history.</li>
</ul>
</div>"""

CTA = """<div class="cta-box">
            <h3>Planning the rest of Japan?</h3>
            <p>Use PackSmart to create your personalized Japan packing list with smart recommendations based on your travel dates and destinations.</p>
            <a href="https://www.packsmartapp.com/#plan">Start Your Packing List</a>
        </div>"""

# ---- luggage storage callout: the owner's Fukuoka tracked link (as the Hakata guide, w98), its own placement
BAGS_P = ('<p data-ps-placement="fukuoka-yatai-luggage" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">'
          '&#129523; Between check-out and your train? <a href="https://radicalstorage.tpo.lu/tZIw9Zfa" target="_blank" rel="nofollow noopener sponsored" style="color:#00C9A7;text-decoration:underline;">Store your bags in Fukuoka</a> (partner link) and go to the stalls hands-free.</p>')
MANNERS = MANNERS.replace("__BAGS__", BAGS_P)


def _card(title, text, slug, tag):
    return ('        <div class="related-card">\n            <div class="related-card-body">\n                <h4>%s</h4>\n                <p>%s</p>\n'
            '                <a href="https://www.packsmartapp.com%s">Read More <span class="related-arrow">&rarr;</span></a>\n                <div class="related-tag">%s</div>\n            </div>\n        </div>\n') % (title, text, slug, tag)


RELATED = ('<div class="related-posts">\n    <h3>Related Guides</h3>\n    <div class="related-grid">\n'
    + _card("Hakata Station Guide 2026", "Which gate, the subway to Fukuoka Airport and Tenjin, the trains on to Kyushu, lockers by floor.", "/blog/hakata-station-guide", "Station Guide")
    + _card("Osaka to Fukuoka 2026", "Shinkansen to Hakata, what the JR Pass covers, first and last trains, and a stop in Hiroshima.", "/blog/osaka-to-fukuoka", "Route Guide")
    + _card("Nagasaki Day Trip from Fukuoka 2026", "The train from Hakata, the tram, the Peace Park, Glover Garden and Gunkanjima in one day.", "/blog/nagasaki-day-trip", "Destination Guide")
    + '    </div>\n</div>')


# ---- GetYourGuide box: tours and tickets for a search on Fukuoka yatai food tours (partner D7IXONS, its own cmp so clicks can be told apart).
#      Hides itself if the widget does not load.
GYG_PARTNER = "D7IXONS"
GYG_CSS = """<style>
.ps-gyg{margin:24px 0;font-family:"DM Sans",sans-serif}
.ps-gyg-h{display:block;text-align:center;font-size:1.05rem;font-weight:700;color:#0f0f23;margin:0 0 4px}
.ps-gyg-s{text-align:center;font-size:.85rem;color:#3f7f70;margin:0 0 14px}
.ps-gyg-w{min-height:495px;margin-bottom:-30px}
@media(max-width:600px){.ps-gyg-w{min-height:772px;margin-bottom:0}}
</style>"""
GYG_HEAD = ('<script async defer src="https://widget.getyourguide.com/dist/pa.umd.production.min.js" data-gyg-partner-id="%s"></script>\n'
            '<style>[data-gyg-widget]{overflow:hidden!important} [data-gyg-widget]>span{display:none!important} '
            '[data-gyg-widget] iframe{clip-path:inset(0 0 35px 0)!important;margin-bottom:-35px!important}</style>' % GYG_PARTNER)

GYGQ_TPL = """<div class="ps-gyg" data-ps-placement="__PID__">
<strong class="ps-gyg-h">__HEAD__</strong>
<p class="ps-gyg-s">__BLURB__</p>
<div class="ps-gyg-w"><div class="ps-gyg-slot" data-gyg-href="https://widget.getyourguide.com/default/activities.frame" data-gyg-locale-code="en-US" data-gyg-number-of-items="3" data-gyg-partner-id="__PARTNER__"></div></div>
<p class="ps-gyg-s" style="margin:8px 0 0;"><a href="__SEARCH__" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">__MORE__</a> (partner link)</p>
<script>
(function(){
var root=document.currentScript.parentNode;
var q='__Q__',cmp='__CMP__';
var slot=root.querySelector('.ps-gyg-slot'),phone=window.matchMedia('(max-width:600px)'),started=false;
function render(){
slot.setAttribute('data-gyg-widget','activities');
slot.setAttribute('data-gyg-number-of-items',phone.matches?'2':'3');
slot.setAttribute('data-gyg-q',q);
slot.setAttribute('data-gyg-cmp',cmp);
var t=0;(function go(){if(window.GYG&&window.GYG.refresh){window.GYG.refresh()}else if(t++<50){setTimeout(go,200)}})();}
function start(){if(started)return;started=true;render();var n=0;(function watch(){if(slot.querySelector('iframe'))return;if(++n>15){root.style.display='none';return}setTimeout(watch,1000)})()}
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(e){if(e[0].isIntersecting){io.disconnect();start()}},{rootMargin:'400px 0px'});io.observe(root)}else{start()}
if(phone.addEventListener){phone.addEventListener('change',function(){if(started)render()})}
})();
</script>
</div>"""

GYG_Q = "fukuoka yatai food tour"
GYG_CMP = "ps-fukuoka-yatai-gyg"
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-fukuoka-yatai").replace("__HEAD__", "Yatai and food tours in Fukuoka")
           .replace("__BLURB__", "Guided yatai and food tours in Fukuoka, as listed by our partner. Check what is included, and the meeting point, before you book.")
           .replace("__MORE__", "See more food tours in Fukuoka")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", "Fukuoka yatai").replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w98's and w99's rows): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-fukuoka-yatai-picks"
GYG_PICKS = [("Fukuoka food tours", "fukuoka food tour"),
             ("Dazaifu day trips from Fukuoka", "dazaifu day trip from fukuoka")]
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">Popular on this trip</strong> (partner link): %s</p>') % (
    GYG_PICKS_PID, " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-fukuoka-yatai-%d" % (quote(q), GYG_PARTNER, n)), lab)
        for n, (lab, q) in enumerate(GYG_PICKS, 1)))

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
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published November 30, 2026 · Last updated November 2026 · Facts checked 30 Nov 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    WARN_CSS,
    '<p>Every evening about a hundred food stalls roll out onto Fukuoka&rsquo;s pavements and riverside: ten seats, a counter, a pot of oden and a bowl of tonkotsu ramen. '
    'Yatai are easy once you know how they work. This guide puts the official answers in one place, from where the stalls are and when they open to how to sit, order and pay, with a clear note where we could not confirm something.</p>',
    toc_html,
    QUICK,
    AREAS,
    GETTING,
    FOOD,
    HOWTO,
    GYG_BOX,
    GYG_PICKS_ROW,
    PAYING,
    MANNERS,
    WEATHER,
    SAFETY,
    HISTORY,
    airalo,
    COSTS,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Planning more of Kyushu?</strong> Our <a href="/blog/nagasaki-day-trip">Nagasaki day trip guide</a> and <a href="/blog/beppu-hells">Beppu Hells guide</a> are both about two hours from Hakata. Closer in, <a href="/blog/dazaifu">Dazaifu</a> and its shrine are about 30 minutes from Tenjin by Nishitetsu train.\n</div>',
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
           'read on 30 November 2026. Timetables, fares and opening hours change, so check them for your date.</p>\n'
           + '<details class="ps-srcbox"><summary>Show all %d official sources</summary>\n<ul class="ps-sources">\n' % len(_src_keys)
           + "".join("<li>%s</li>\n" % esc(SRC[k]) for k in _src_keys) + "</ul></details>")
_faq = BODY.index('<h2 id="faq">')
BODY = BODY[:_faq] + SOURCES + "\n\n" + BODY[_faq:]

# hero button: a quiet way to the Hakata Pocket Guide from the top of the article (as w96, w99, w100, w101, w102)
HERO_CTA = ('        <div style="margin:48px 0 0;text-align:center;">'
            '<a href="#save-offline" onclick="try{window.gtag&&gtag(\'event\',\'pocket_prompt\',{event_category:\'engagement\',action:\'open_hero\',page_path:location.pathname});}catch(e){}" '
            'style="display:inline-flex;align-items:center;gap:12px;background:#00C9A7;color:#0f0f23;text-align:left;padding:12px 14px 12px 20px;width:340px;max-width:100%;box-sizing:border-box;border-radius:12px;text-decoration:none;min-height:44px;box-shadow:0 6px 18px rgba(0,0,0,.28);line-height:1.2;">'
            '<span style="flex:1;min-width:0;text-align:left;">'
            '<span style="display:block;font-weight:700;font-size:0.8rem;opacity:0.8;">Save to your phone</span>'
            '<span style="display:block;font-weight:800;font-size:1.05rem;margin-top:2px;">Hakata Station Pocket Guide</span>'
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
    GYG_HEAD,
    GYG_CSS,
    ld(ld_faq),
    "</head>",
    "<body>",
    "\n".join(t[NAV0:NAV1 + 1]),
    "",
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, 30 Nov 2026)
    __import__("hero_scene").scene("yatai"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Destination Guide • Japan · Published 30 Nov 2026 · __READ__ min read</div>',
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


for _bad in ("Sapporo", "sapporo-pocket", "Odori", "Chitose", "Narita", "Haneda", "Kannawa", "Jigoku", "Miyajima"):
    if re.search(r"\b%s\b" % re.escape(_bad), re.sub(r"<script[^>]*>.*?</script>", "", BODY, flags=re.S)):
        die("leftover text from another guide in the yatai article: %r" % _bad)
if re.search(r"__[A-Z][A-Z_]+__", page):
    die("placeholder left in the page: %r" % re.search(r"__[A-Z][A-Z_]+__", page).group(0))
# every partner link on the page sends the referrer and is labelled sponsored (w72 checks this too)
for _a in re.findall(r'<a [^>]*href="https?://(?:www\.)?(?:japan-bullettrain\.com|getyourguide\.com|[a-z.]*airalo|airalo\.tpx\.li|[a-z.]*tpx\.li|[a-z.]*tpo\.lu)[^"]*"[^>]*>', page):
    _rel = re.search(r'rel="([^"]*)"', _a)
    if not _rel or not {"nofollow", "noopener", "sponsored"} <= set(_rel.group(1).split()) or "noreferrer" in _rel.group(1):
        die("partner link without rel=\"nofollow noopener sponsored\": %s" % _a[:160])
for _pid in ("gyg-fukuoka-yatai", "gyg-fukuoka-yatai-picks", "airalo-fukuoka-yatai", "fukuoka-yatai-luggage"):
    if page.count('data-ps-placement="%s"' % _pid) != 1:
        die("placement %s not on the page exactly once" % _pid)
PUB = os.path.join(ROOT, "public")
for _p in ("hakata-pocket.html", "blog/hakata-station-guide.html", "blog/osaka-to-fukuoka.html", "blog/nagasaki-day-trip.html", "blog/beppu-hells.html", "japan-budget.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)


# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/hiroshima-peace-park" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Peace Memorial Park card (anchor for the new card) was not found: run w102 first")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Fukuoka yatai: title card with a food stall and lanterns" width="680" height="340" loading="lazy">\n'
            '            <div class="blog-card-body">\n'
            '                <span class="tag">Destination Guide</span>\n'
            '                <h2>%s</h2>\n'
            '                <p>%s</p>\n'
            '                <span class="meta">November 30, 2026 &middot; %d min read</span>\n'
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
    """A plain dark title card in the style of the other route cards: a name and a yatai stall with its lanterns."""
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
    d.text((44 * S, 92 * S), "Fukuoka", font=big, fill=(255, 255, 255))
    d.text((44 * S, 146 * S), "yatai", font=big, fill=(255, 255, 255))
    d.text((46 * S, 218 * S), "The food stalls, step by step", font=small, fill=(201, 209, 240))
    def P(pts, c):
        d.polygon([(x * S, y * S) for x, y in pts], fill=c)
    def R(x0, y0, x1, y1, c):
        d.rectangle((x0 * S, y0 * S, x1 * S, y1 * S), fill=c)
    P(((460, 196), (482, 172), (628, 172), (650, 196)), (233, 69, 96))          # roof
    for i, x in enumerate(range(486, 624, 23)):                                 # noren curtain
        R(x, 196, x + 21, 222, (233, 69, 96) if i % 2 == 0 else (244, 245, 251))
    R(488, 222, 494, 250, (201, 211, 232)); R(616, 222, 622, 250, (201, 211, 232))
    R(470, 248, 640, 256, (255, 209, 102))                                      # counter
    R(478, 256, 632, 272, (168, 106, 60))
    d.ellipse((492 * S, 268 * S, 508 * S, 284 * S), fill=(20, 22, 58)); d.ellipse((602 * S, 268 * S, 618 * S, 284 * S), fill=(20, 22, 58))
    for cx in (460, 650):                                                       # lanterns
        d.ellipse(((cx - 26) * S, (196 - 26) * S, (cx + 26) * S, (196 + 26) * S), fill=(255, 179, 71, 50))
        d.ellipse(((cx - 11) * S, (196 - 14) * S, (cx + 11) * S, (196 + 14) * S), fill=(233, 69, 96))
    R(0, 284, W, H, (29, 33, 80))
    for x, w in ((470, 60), (540, 90), (610, 40)):
        d.rounded_rectangle((x * S, 296 * S, (x + w) * S, 300 * S), radius=S, fill=(255, 209, 102, 110))
    d.ellipse((600 * S, 40 * S, 640 * S, 80 * S), fill=(246, 231, 176))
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
