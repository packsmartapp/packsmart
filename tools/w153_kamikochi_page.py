#!/usr/bin/env python3
"""
w153: new page /blog/kamikochi-spring (5 Dec 2026, owner's go-ahead: "yes, start with Kamikochi", the next place after
Nikko). Kamikochi for the spring 2027 season: when it opens (usually 17 April for the buses and 27 April for the opening
ceremony; the 2027 dates are not announced, and the page says so), the private-car ban and how drivers get in (Sawando,
Akandana), the Alpico train and bus from Matsumoto (booking needed), the Nohi Bus and shuttle from Takayama via Hirayu,
the direct highway buses, last season's (2026) times labelled as such, our own example of a day (labelled), the bus
terminal and Kappa-bashi, the walks with the official times, spring weather and clothes, bears and the park rules, where to
stay, and help. An article without its own Pocket Guide: it points to the Shinjuku and Takayama Pocket Guides. Built from
the Nikko generator (w152): same template, helpers, TOC tiles, FAQ, related posts and the one Sources list. Official
sources are NAMED, never linked (D59).

Run from the repo root:  python3 tools/w153_kamikochi_page.py   (right after w152 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (the hub card after the Matsumoto Castle card), w75 (Packy,
topic "japan", starters "kamikochi"), w76, w77, w79, w87, w92, w137, w97 and w72 (see CLAUDE.md). A card on /blog and a
sitemap entry (this script). Links in, written here (marker ps-kamikochi-link, idempotent): the Kamikochi line in the
Matsumoto Castle article's winter list, and a sentence after the Alpine Route sentence in the Takayama Station guide.

Facts: ONLY from docs/research/kamikochi-sources.md (read 5 Dec 2026: the Kamikochi official site in Japanese and English,
Alpico Kotsu's bus, rail and highway bus pages and their 2026 timetables and fares, Nohi Bus's route pages, the Ministry
of the Environment's Chubu Sangaku National Park and bear pages, the Kamikochi Visitor Center, Matsumoto City's tourism
site) and the Azusa times from matsumoto-sources.md (JR East). The note's "Gaps" are obeyed: no 2027 dates (only "usually"
and "not announced"), no 2027 timetables or fares, no snow or trail-closure claims for spring paths, no Hirayu shuttle
fare, no highway bus times, no inn opening dates for 2027, no toilet tip amount, no clinic phone, no Myojin Pond hours, no
Kappa-bashi length. Last season's times are said as "in 2026". Body copy carries no prices except Alpico's 2026-season
fares in the getting-there table (D64, with the operator, the season and the checked date); parking, taxis, luggage and
Myojin Pond are "a fee". Partner names never appear in our own words (D47).

Partner blocks (no Klook, no Booking.com, no luggage storage, no transfer box, no car rental): a tours box with a search for
"kamikochi day trip" (placement gyg-kamikochi-spring, cmp ps-kamikochi-spring; the widget's results checked 5 Dec 2026:
Kamikochi day trips from Matsumoto, Nagano and Tokyo) after the getting-there section, and a row of two targeted searches
under it (placement gyg-kamikochi-spring-picks, cmp -1 and -2; checked: Kamikochi guided hikes, Kamikochi tours from
Takayama); the eSIM tiles copied from the Japan guide (placement airalo-kamikochi-spring) before "Plan the trip".
SafetyWing from w64.

Hero: a drawn spring morning, the Kappa-bashi suspension footbridge over the clear Azusa river, the snowy Hotaka peaks,
larches and birches, no people (tools/hero_scene.py, kind "kamikochi-kappabashi"). The blog card image
public/images/kamikochi-spring-card-680.webp is drawn here with Pillow (title, a footbridge, snowy peaks and larches); an
existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/kamikochi-spring.html from the site template plus new body content.
  2. Makes public/images/kamikochi-spring-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Nikko card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the links (marker ps-kamikochi-link) to the Matsumoto Castle article and the Takayama Station guide.
Aborts without writing anything if an expected anchor is missing.
"""
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import os, re, sys, json, html
from urllib.parse import quote

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
BLOG = os.path.join(PUB, "blog")
SITEMAP = os.path.join(PUB, "sitemap.xml")
BLOGLIST = os.path.join(PUB, "blog.html")
TEMPLATE = os.path.join(BLOG, "japan-travel-packing-guide.html")
SLUG = "kamikochi-spring"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-05"
READ_MIN = 12   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_kamikochi"   # ?src= on our own links from this page

TITLE = "Kamikochi in Spring 2027: Opening, Buses from Matsumoto and Takayama, Walks and Bears | PackSmart Blog"
H1 = "Kamikochi in Spring: Opening, Buses and Walks"
DESC = ("Kamikochi for spring 2027: when it usually opens, no cars, the booked bus from Matsumoto, the shuttle from Takayama, "
        "the walks, what to wear and bears.")
KEYWORDS = ("Kamikochi, Kamikochi spring, Kamikochi opening 2027, Kamikochi from Matsumoto, Kamikochi from Takayama, "
            "Kamikochi bus, Kappa-bashi, Taisho-ike, Myojin, Kamikochi walks, Kamikochi bears, Japan Alps, Sawando, Hirayu")
CARD_IMG = "kamikochi-spring-card-680.webp"
CARD_TEXT = ("The Alps valley that opens each spring: when it usually opens, no cars, the booked bus from Matsumoto, the "
             "shuttle from Takayama, the walks and the bears.")

if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 5 December 2026; the URLs are in
#      docs/research/kamikochi-sources.md.
CHECKED = "Checked 5 December 2026."
SRC = {
    "kamikochi": "Kamikochi official site (the Kamikochi Hotel and Tourism Association, Japanese): access, the car restrictions, Sawando, Akandana, the bus terminal, taxis, the rules, the FAQ, the clothing guide, the walks and the news",
    "kamikochi_en": "Kamikochi official English site: the FAQ, the rules and safety guide, weather and clothes, public transport, the spot pages and the 2026 opening and closing schedules",
    "alpico": "Alpico Kotsu: the Kamikochi buses (Matsumoto, Shin-Shimashima, the National Park Liner, the Sawando and Hirayu shuttles), the Kamikochi Line railway, the highway buses, and their 2026 timetables and fares",
    "nohi": "Nohi Bus: the route bus lists and the Takayama, Hirayu and Shinhotaka line",
    "env": "Ministry of the Environment: Chubu Sangaku National Park and the black bear pages and leaflets",
    "vc": "Kamikochi Visitor Center: the Visitor Center, the Information Center and the rules",
    "matsumoto": "Matsumoto City tourism site: the Kamikochi page and the access article",
    "jr": "JR East: the Shinjuku and Matsumoto timetables, December 2026",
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
def block(pid, lines=None):
    lines = t if lines is None else lines
    start = None
    for i, l in enumerate(lines):
        if ('data-ps-placement="%s"' % pid) in l and l.lstrip().startswith("<div"):
            start = i
            break
    if start is None:
        die("placement block not found: " + pid)
    depth = 0
    for j in range(start, len(lines)):
        depth += len(re.findall(r"<div\b", lines[j])) - len(re.findall(r"</div>", lines[j]))
        if depth == 0:
            return "\n".join(lines[start:j + 1])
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
    ("When does Kamikochi open in 2027?",
     "The 2027 dates have not been announced yet. Every year the buses usually start on 17 April and the opening ceremony is "
     "on 27 April, by Kappa-bashi; the season ends on 15 November. Some hotels and shops open only around 27 April."),
    ("Can I drive to Kamikochi?",
     "No. Private cars, rental cars and motorbikes cannot drive into Kamikochi at any time of year. From the Matsumoto side, "
     "park at Sawando; from the Takayama side, at Akandana in Hirayu; then take the shuttle bus or a taxi."),
    ("How do I get from Matsumoto to Kamikochi?",
     "Take the Alpico Kamikochi Line train from Matsumoto Station to Shin-Shimashima, about 30 minutes, then the bus to "
     "Kamikochi, about 65 minutes. The train takes cash only for tickets, not IC cards. A few direct buses run from "
     "Matsumoto Bus Terminal, about 90 minutes."),
    ("Do I need to book the bus to Kamikochi?",
     "On the Matsumoto line, yes: since 2025 Alpico asks for a booking both ways, opening one month before the day. Booked "
     "passengers board first. The shuttles from Sawando and Hirayu are not booked: buy the ticket on the day and queue."),
    ("Does the JR Pass cover Kamikochi?",
     "No. The JR Pass is valid only to Matsumoto or Takayama, the Kamikochi official site says. The Alpico train and the "
     "buses are paid separately."),
    ("Is there an ATM in Kamikochi?",
     "No. There is no bank or ATM, and the post office does not do cash withdrawals. Many places take credit cards, but "
     "bring cash too."),
    ("What should I wear in Kamikochi in spring?",
     "Late April averages a high of 13.7 and a low of 2.2 degrees. The official site recommends winter clothes until early "
     "May: warm layers, a down jacket, gloves, a knit hat and proper rain gear."),
    ("Are there bears in Kamikochi?",
     "Yes, it is a black bear habitat. The Ministry of the Environment asks you to carry a bear bell, never leave food out "
     "and take special care in the morning, evening and on rainy days. If you meet a bear, keep away, don't move suddenly "
     "and back away slowly."),
    ("Where can I leave my luggage in Kamikochi?",
     "There are no coin lockers. The baggage room on the first floor of the bus terminal keeps bags for a fee by the day, "
     "6:00 to 17:00."),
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
    "about": [{"@type": "Place", "name": "Kamikochi"}, {"@type": "Place", "name": "Kappa-bashi"},
              {"@type": "Place", "name": "Taisho Pond"}, {"@type": "Place", "name": "Chubu Sangaku National Park"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Kamikochi in spring", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: Kamikochi in spring"),
    ("season", "When Kamikochi opens"),
    ("getting-there", "Getting there"),
    ("no-cars", "No cars: how drivers get in"),
    ("matsumoto", "From Matsumoto: the train and the bus"),
    ("takayama", "From Takayama and Hirayu"),
    ("direct", "Direct buses from Tokyo and Osaka"),
    ("example-day", "A day in Kamikochi (our example)"),
    ("kappabashi", "The bus terminal and Kappa-bashi"),
    ("walks", "The walks"),
    ("spring", "Spring: weather and what to wear"),
    ("bears", "Bears and the park rules"),
    ("stay", "Staying the night"),
    ("help", "Help: money, luggage and phones"),
    ("plan", "Plan the trip"),
    ("save-offline", "Pocket Guides for the way there"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "season": "Opening", "getting-there": "Getting there", "no-cars": "No cars",
    "matsumoto": "From Matsumoto", "takayama": "From Takayama", "direct": "Direct buses", "example-day": "A day here",
    "kappabashi": "Kappa-bashi", "walks": "Walks", "spring": "Spring", "bears": "Bears", "stay": "Staying", "help": "Help",
    "plan": "Plan", "save-offline": "Pocket Guides", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Spring in brief"),
    ("season", "&#128197;", "Opening", "Usual dates, 2027"),
    ("getting-there", "&#128652;", "Getting there", "Matsumoto, Takayama"),
    ("no-cars", "&#128683;", "No cars", "Sawando, Hirayu"),
    ("example-day", "&#128339;", "A day here", "Our example"),
    ("walks", "&#129406;", "The walks", "Taisho-ike, Myojin"),
    ("spring", "&#129509;", "What to wear", "Cold mornings"),
    ("bears", "&#128059;", "Bears", "Bells and rules"),
    ("help", "&#128176;", "Help", "No ATM, no lockers"),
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
.ps-tt{width:100%;max-width:420px;margin:0 0 16px;}.ps-tt td,.ps-tt th{padding:7px 12px;}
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
.ps-ok{background:#E7FAF5;border:2px solid #00C9A7;border-radius:14px;padding:16px 18px;margin:20px 0;line-height:1.55}
.ps-ok strong.h{display:block;font-size:1.12rem;color:#0a6f5d;margin:0 0 6px}
.ps-ok p{margin:0}
.ps-warn{background:#FDECEF;border:2px solid #E94560;border-radius:14px;padding:16px 18px;margin:20px 0;line-height:1.55}
.ps-warn strong.h{display:block;font-size:1.12rem;color:#a3243b;margin:0 0 6px}
.ps-warn p{margin:0 0 8px}
.ps-warn p:last-child{margin:0}
.ps-times{list-style:none;padding:0;margin:8px 0 20px;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:6px 18px}
.ps-times li{margin:0;padding:6px 0;border-bottom:1px solid #eee;font-variant-numeric:tabular-nums}
.ps-times span{color:#666;font-size:.92em}
</style>"""




QUICK = """<div class="ps-card" id="quick">
<h2>Quick answer: Kamikochi in spring</h2>
<ul>
<li><strong>What:</strong> a valley about 1,500 m up in the Japan Alps, in Chubu Sangaku National Park, with the Azusa river, the Kappa-bashi footbridge and the Hotaka peaks above it.</li>
<li><strong>When:</strong> closed in winter. The buses usually start on 17 April and the opening ceremony is on 27 April; the 2027 dates are not announced yet.</li>
<li><strong>No cars:</strong> private and rental cars cannot drive in at any time of year. You come by bus or taxi.</li>
<li><strong>From Matsumoto:</strong> the Alpico train to Shin-Shimashima, then the bus, about 2 hours in all. Book the bus: it opens one month before the day.</li>
<li><strong>From Takayama:</strong> the bus to Hirayu Onsen, about an hour, then the shuttle, about 25 minutes.</li>
<li><strong>Bring:</strong> cash (there is no ATM), warm layers and rain gear (mornings can freeze until early May), and a bear bell.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From the Kamikochi official site, Alpico, Nohi Bus and the Ministry of the Environment, checked 5 Dec 2026.</p>
</div>"""

SEASON = """<h2 id="season">When Kamikochi opens</h2>
<div class="ps-warn"><strong class="h">The 2027 dates are not announced yet</strong>
<p>Kamikochi is closed from 16 November 2026 to mid-April 2027, with no buses, inns or food. On 5 December 2026 no 2027 opening date, bus timetable or fare had been published. The times on this page are last season&rsquo;s, from 2026; Alpico says its timetable is not expected to change much and is usually updated in late March.</p></div>
<ul>
<li><strong>Every year:</strong> &ldquo;Kamikochi is scheduled to open every year from April 17 to November 15,&rdquo; Alpico says. The buses start on 17 April, but some hotels and shops are not open yet; everything is open from 27 April.</li>
<li><strong>The opening ceremony</strong> is held on 27 April, by Kappa-bashi. In 2026 it was the 56th, from 10:50, with an alphorn, a Shinto rite, the opening of a sake barrel and a lion dance.</li>
<li><strong>Last season, 2026:</strong> the road opened on 17 April and the shuttle buses and taxis ran from 7:00. The Information Center and the Visitor Center opened that day; most hotels opened between 21 and 26 April. The season ended on 15 November.</li>
<li><strong>Spring and early summer:</strong> the official site names late May to early June for fresh green; after the opening the white nirinso anemones flower, for example between Myojin and Tokusawa.</li>
</ul>
""" + sources(["kamikochi", "kamikochi_en", "alpico", "matsumoto"])

GETTING = """<h2 id="getting-there">Getting there</h2>
<p>All the ways in end at the <strong>Kamikochi Bus Terminal</strong>. The times below are from the 2026 season; check the 2027 timetables when they come out.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Way</th><th>From</th><th>Time</th><th>Good to know</th></tr></thead>
<tbody>
<tr><td><strong>Alpico train and bus</strong></td><td>Matsumoto Station (Kamikochi Line, platform 7)</td><td>About 30 min to Shin-Shimashima, then about 65 min by bus</td><td>The train takes cash only for tickets, no IC cards. Book the bus both ways. Details below</td></tr>
<tr><td><strong>National Park Liner</strong> (direct bus)</td><td>Matsumoto Bus Terminal</td><td>About 90 min</td><td>Two a day in 2026, &ldquo;usually fully booked&rdquo;, Alpico says. No direct bus back</td></tr>
<tr><td><strong>Nohi Bus and the shuttle</strong></td><td>Takayama</td><td>About 60 min to Hirayu Onsen, then about 25 min</td><td>The shuttle from Hirayu is not booked; buy the ticket on the day</td></tr>
<tr><td><strong>Highway buses</strong></td><td>Shinjuku, Tokyo Station, Osaka and Kyoto</td><td>Day bus from Shinjuku about 4 h 47</td><td>Booking only, in season. See Direct buses below</td></tr>
<tr><td><strong>Shuttle bus</strong> (drivers)</td><td>Sawando car parks</td><td>About 30 min</td><td>Park at Sawando, then the shuttle or a taxi. See No cars below</td></tr>
<tr><td><strong>Fares, 2026 season</strong></td><td>Alpico</td><td>One way, adults</td><td><span class="ps-fare">710 yen Matsumoto to Shin-Shimashima by train, 3,100 yen Shin-Shimashima to Kamikochi by bus, 1,600 yen Sawando to Kamikochi by shuttle</span> (Alpico, 2026 season, checked 5 December 2026; 2027 fares not announced)</td></tr>
</tbody></table></div>
<ul>
<li><strong>The JR Pass</strong> does not cover the way in: &ldquo;the JR pass is valid only to Matsumoto or Takayama,&rdquo; the Kamikochi official site says.</li>
<li><strong>From Tokyo by train:</strong> the Limited Express Azusa from Shinjuku to Matsumoto takes about 2 hours 40; on weekdays this December one leaves every hour on the hour from 7:00 (for example 7:00 &rarr; Matsumoto 9:38).</li>
</ul>
""" + sources(["kamikochi", "kamikochi_en", "alpico", "nohi", "jr"])

NOCARS = """<h2 id="no-cars">No cars: how drivers get in</h2>
<ul>
<li><strong>The rule:</strong> private cars, rental cars and motorbikes cannot drive into Kamikochi at any time of year; the road is closed to them from the Kama Tunnel. Only buses, taxis and a few permitted vehicles go in. The roads you drive to the car parks are open.</li>
<li><strong>From the Matsumoto side: Sawando.</strong> City and private car parks, and the National Park Gate with an information desk and a waiting room; Alpico suggests setting your navigation to its phone number, 0263-93-3355. In 2026 the shuttle left the Sawando Bus Terminal every 30 minutes from 7:00 to 15:30, then 16:20, about 30 minutes to Kamikochi; earlier buses on set dates. Not booked: buy on the day and queue.</li>
<li><strong>From the Takayama side: Akandana</strong> in Hirayu, a city car park for about 850 cars, open 24 hours from 17 April to 15 November. In 2026 the shuttle left every 30 minutes from 6:20 to 16:50, about 35 minutes to Kamikochi. After 17:00 there may be no taxis waiting.</li>
<li><strong>Taxis</strong> run at fixed fares from the Sawando and Hirayu areas; the last ride is at 18:00.</li>
<li><strong>Gate hours:</strong> the gate is closed at night, from 19:00 in spring and autumn.</li>
<li><strong>Closures:</strong> the road into Kamikochi is sometimes closed after heavy rain or a fallen tree.</li>
</ul>
""" + sources(["kamikochi", "kamikochi_en", "alpico"])

MATSU = """<h2 id="matsumoto">From Matsumoto: the train and the bus</h2>
<ul>
<li><strong>The train:</strong> the Alpico Kamikochi Line leaves from platform 7 at Matsumoto Station, about 30 minutes to Shin-Shimashima. Tickets are cash only, from the machines; IC cards and credit cards cannot be used. With Suica, go out through the gate, buy the ticket and come back in.</li>
<li><strong>The bus needs a booking:</strong> &ldquo;From 2025, all buses between Matsumoto and Kamikochi require reservations for both outbound and return trips,&rdquo; Alpico says. Booking opens one month before the day, online or at the Matsumoto, Shin-Shimashima and Kamikochi ticket windows, not by phone. A booking is for a bus, not a seat; if a bus is not shown on the booking site, it is full.</li>
<li><strong>2026 times, there:</strong> 13 buses a day from Shin-Shimashima, from 7:10 to 15:30, about 65 minutes. For example the train at 6:31 and the bus at 7:10 reach Kamikochi at 8:15; the train at 8:01 and the bus at 8:40 reach it at 9:45. The bus also stops at Taisho-ike, 10 minutes before Kamikochi.</li>
<li><strong>2026 times, back:</strong> from Kamikochi at 7:50, 9:30, 10:40, then about every 40 minutes; the <strong>last bus</strong> left at 17:55 and reached Matsumoto at 19:54 with the train. Examples: 15:15 &rarr; Matsumoto 17:13, 16:00 &rarr; 17:51. Buses back leave from stop 4.</li>
<li><strong>On board:</strong> no toilet on the bus. Bear spray is not allowed in the cabin: put it in the luggage hold, sealed in a bag.</li>
<li><strong>No car park</strong> at Shin-Shimashima.</li>
</ul>
""" + sources(["alpico", "kamikochi", "matsumoto"])

TAKA = """<h2 id="takayama">From Takayama and Hirayu</h2>
<ul>
<li><strong>Takayama to Hirayu Onsen:</strong> Nohi Bus, about an hour. The timetable we read starts at 7:00 (Hirayu 7:58), then 7:40 and every hour at :40; the last bus back from Hirayu leaves at 17:30. The page shows no dates, so check it for your day.</li>
<li><strong>Hirayu to Kamikochi:</strong> the shuttle bus, about 25 minutes; in 2026 every 30 minutes, and back from Kamikochi every 30 minutes from 7:00 to 17:30, from stop 5. It is not booked: buy the ticket on the day at the Hirayu Bus Terminal.</li>
<li><strong>From Kanazawa or Shirakawa-go:</strong> by bus via Takayama and Hirayu, the official English site shows.</li>
</ul>
""" + sources(["nohi", "alpico", "kamikochi_en"])

DIRECT = """<h2 id="direct">Direct buses from Tokyo and Osaka</h2>
<ul>
<li><strong>From Shinjuku (Busta Shinjuku):</strong> the day bus takes about 4 hours 47 and the night bus about 6 hours 55; two or three a day each way. In 2026 they ran from 17 April.</li>
<li><strong>From Tokyo Station (Yaesu South):</strong> one a day each way, about 5 hours by day.</li>
<li><strong>From Osaka and Kyoto:</strong> one or two a day, about 6 hours 34 from Osaka by day.</li>
<li><strong>Booking only,</strong> online, one month before the day; in 2026 booking for the season opened on 17 March. The timetables are taken down for the winter, so we could not read the times; the 2027 season is not announced.</li>
</ul>
""" + sources(["alpico", "kamikochi"])

DAY = """<h2 id="example-day">A day in Kamikochi (our example)</h2>
<p>This is <strong>our own example</strong> for a spring day from Matsumoto, put together from the <strong>2026</strong> timetables; check the 2027 times and book the bus both ways.</p>
<ol>
<li><strong>6:31</strong> Alpico train from Matsumoto, then the 7:10 bus from Shin-Shimashima.</li>
<li><strong>Get off at Taisho-ike</strong> (about 8:05), the pond 10 minutes before the terminal.</li>
<li><strong>Walk the nature trail to Kappa-bashi,</strong> about 75 to 80 minutes. In spring the official site suggests the forest path.</li>
<li><strong>Kappa-bashi to Myojin</strong> by the left bank, about 50 minutes, and back by the right bank past Myojin Pond, about 60 minutes.</li>
<li><strong>Back:</strong> the bus at 15:15 (Matsumoto 17:13) or 16:00 (Matsumoto 17:51). The last bus left at 17:55.</li>
</ol>
""" + sources(["alpico", "kamikochi"])

KAPPA = """<h2 id="kappabashi">The bus terminal and Kappa-bashi</h2>
<ul>
<li><strong>Kamikochi Bus Terminal:</strong> the bus ticket counters are on the second floor of the Kamikochi Tourist Center; Alpico&rsquo;s is open 6:00 to 17:30 and takes cards. Buses to Matsumoto and the highway buses leave from stop 4, the shuttle to Hirayu from stop 5 and the shuttle to Sawando from stop 7; taxis from stop 1.</li>
<li><strong>Kamikochi Information Center,</strong> at the terminal: open late April to 15 November, 8:00 to 17:00, free, with a ranger office; wheelchairs and baby carriers to borrow, and rain gear for sale.</li>
<li><strong>Kappa-bashi:</strong> the wooden suspension footbridge over the Azusa river, about 6 minutes&rsquo; walk from the terminal. Upriver you see the Hotaka peaks and Mt Myojin, downriver Mt Yakedake, an active volcano. It gave its name to Akutagawa&rsquo;s 1927 novel &ldquo;Kappa&rdquo;.</li>
<li><strong>Kamikochi Visitor Center,</strong> at Konashidaira across from Kappa-bashi: 8:00 to 17:00 in season, free, with guided walks every day for a fee.</li>
<li><strong>Height:</strong> about 1,500 m; on average 5 to 10 degrees colder than Matsumoto.</li>
</ul>
""" + sources(["kamikochi", "kamikochi_en", "vc", "alpico"])

WALKS = """<h2 id="walks">The walks</h2>
<p>The official times, walking without stops at about 3 km an hour:</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Walk</th><th>Distance</th><th>Time</th><th>Good to know</th></tr></thead>
<tbody>
<tr><td><strong>Bus terminal to Kappa-bashi</strong></td><td>0.3 km</td><td>About 6 min</td><td>A toilet near the bridge</td></tr>
<tr><td><strong>Kappa-bashi to Taisho-ike</strong></td><td>3.8 to 4.0 km</td><td>About 75 to 80 min</td><td>Or take the bus to the Taisho-ike stop and walk back; in spring the forest path is suggested</td></tr>
<tr><td><strong>Kappa-bashi to Myojin</strong></td><td>2.5 to 3.0 km</td><td>About 50 to 60 min</td><td>Myojin Pond, at the Hotaka Shrine&rsquo;s inner shrine, is a short detour, for a fee</td></tr>
<tr><td><strong>Myojin to Tokusawa</strong></td><td>3.0 km</td><td>About 60 min</td><td>Kappa-bashi to Tokusawa is just over 2 hours one way: flat but long</td></tr>
</tbody></table></div>
<ul>
<li><strong>Shoes:</strong> from Taisho-ike to about Yokoo, everyday trainers are fine on the paths; hiking shoes on wet or muddy days.</li>
<li><strong>Toilets and water:</strong> there are toilets and rest stops along the way, but some stretches are long; carry water.</li>
<li><strong>Closed:</strong> the Mt Yakedake trail from the Kamikochi side is closed until mid-May 2027.</li>
<li><strong>Snow:</strong> we could not find an official word on how much snow is left on the paths in spring. Ask at the Information Center when you arrive.</li>
</ul>
""" + sources(["kamikochi", "kamikochi_en", "vc", "alpico"])

SPRING = """<h2 id="spring">Spring: weather and what to wear</h2>
<ul>
<li><strong>Averages</strong> (2022, from the official clothing guide): late April a high of 13.7&deg;C and a low of 2.2&deg;C; May 16.2&deg;C and 4.7&deg;C; June 20.0&deg;C and 10.0&deg;C.</li>
<li><strong>Freezing mornings:</strong> &ldquo;The lowest temperature sometimes falls below the freezing point,&rdquo; the official English site says, and it recommends winter clothes until early May. Temperatures change a lot within a day.</li>
<li><strong>What to bring</strong> (the official list for spring and autumn): long sleeves, a fleece, a mountain parka, a down jacket, long trousers, a neck warmer, gloves and a knit hat; a backpack rather than a hand bag; proper rain gear, &ldquo;jacket and pants, rather than less reliable ponchos&rdquo;. The sun is strong. Our <a href="/blog/winter-travel-packing-list?src=__SRCQ__">winter packing list</a> helps with the layers.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["kamikochi", "kamikochi_en"])

BEARS = """<h2 id="bears">Bears and the park rules</h2>
<ul>
<li><strong>Bears:</strong> &ldquo;This area is a black bear habitat,&rdquo; the Ministry of the Environment says. Carry a bear bell, don&rsquo;t leave food or food waste out, and take special care in the morning, the evening, at night and on rainy days.</li>
<li><strong>If you meet a bear:</strong> keep as far away as you can (no photos), don&rsquo;t make sudden movements, and back away slowly. Report it to the Kamikochi Information Center, <a href="tel:+81263952433">0263-95-2433</a>.</li>
<li><strong>Don&rsquo;t feed any animals,</strong> &ldquo;not even monkeys and ducks&rdquo;.</li>
<li><strong>The park rules:</strong> stay on the paths; take no plants or creatures; take all your rubbish with you (there are almost no bins); no pets except assistance dogs; no bicycles on the trails; no drones; no smoking while walking.</li>
</ul>
""" + sources(["env", "kamikochi", "kamikochi_en", "vc"])

STAY = """<h2 id="stay">Staying the night</h2>
<ul>
<li><strong>Inside Kamikochi:</strong> hotels such as the Taishoike Hotel and the Kamikochi Imperial Hotel, and lodges at Myojin, Tokusawa and Yokoo. In 2026 most hotels opened between 21 and 26 April; the 2027 dates are not published.</li>
<li><strong>Hot springs:</strong> Lemeiesta Hotel and the Kamikochi Onsen Hotel have natural hot springs, and some inns offer day baths.</li>
<li><strong>Outside the gate:</strong> the Sakamaki and Nakanoyu spa inns are open all year.</li>
<li><strong>Cancelling:</strong> most places charge from 30% three days before to 50% on the day, the official English site says.</li>
</ul>
""" + sources(["kamikochi", "kamikochi_en"])

HELP = """<h2 id="help">Help: money, luggage and phones</h2>
<ul>
<li><strong>Money:</strong> there is no bank or ATM in Kamikochi, and the post office does not do cash withdrawals. Many places take credit cards; bring cash too. There is no convenience store.</li>
<li><strong>Luggage:</strong> no coin lockers. The baggage room on the first floor of the bus terminal keeps bags for a fee by the day, 6:00 to 17:00, overnight too.</li>
<li><strong>Toilets:</strong> most public toilets ask for a tip, in a box at the door.</li>
<li><strong>Phone signal:</strong> around the bus terminal, Kappa-bashi, the Visitor Center, the Weston Relief, Tashiro Pond and Taisho-ike.</li>
<li><strong>If something happens:</strong> tell the nearest hotel or restaurant first, then the clinic next to the bus terminal (10:00 to 13:00 and 14:00 to 19:00 in season). Emergencies: police <a href="tel:110">110</a>; fire and ambulance <a href="tel:119">119</a>. The Japan Visitor Hotline, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day in English, Chinese and Korean.</li>
<li><strong>Phones:</strong> Kamikochi Information Center <a href="tel:+81263952433">0263-95-2433</a> (in season); Alpico at Kamikochi <a href="tel:+81263952103">0263-95-2103</a>.</li>
</ul>
""" + sources(["kamikochi", "kamikochi_en", "vc", "alpico"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Most trips start in Matsumoto: our <a href="/blog/matsumoto-castle?src=__SRCQ__">Matsumoto Castle guide</a> has the Azusa from Shinjuku and the town. From the other side, our <a href="/blog/takayama-station-guide?src=__SRCQ__">Takayama Station guide</a> has the bus centre and the old town. More mountains in spring? Our <a href="/blog/tateyama-kurobe-alpine-route?src=__SRCQ__">Tateyama Kurobe Alpine Route guide</a> has the snow walls. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

_PG = ("<a class=\"ps-btn2\" href=\"/%s-pocket?src=__SRCQ__\" onclick=\"try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}\" "
       "style=\"display:inline-block;text-decoration:none;margin:0 8px 8px 0;\">%s</a>")
SAVE_BOX = ("""<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">Pocket Guides for the way there: no app, works offline</h3>
<p>The Azusa to Matsumoto leaves from Shinjuku, and the buses to Hirayu from Takayama. Each Pocket Guide has the exits, the platforms, lockers and help on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p>""" + "\n".join(_PG % (k, n) for k, n in (("shinjuku", "Shinjuku Station Pocket Guide"), ("takayama", "Takayama Station Pocket Guide"))) + """</p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""").replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 5 December 2026 against the Kamikochi official site in Japanese and English, Alpico, Nohi Bus, the Ministry of the Environment, the Kamikochi Visitor Center, Matsumoto City and JR East. Kamikochi was closed for the winter when we checked, and the 2027 dates, timetables and fares were not out, so the times here are from 2026 and say so. Where an official page did not tell us something (snow on the paths, the highway bus times, the 2027 inn dates) we say so or leave it out instead of guessing. The only prices on this page are Alpico&rsquo;s 2026 fares. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>5 Dec 2026:</strong> first version: the season, getting there, no cars, Matsumoto, Takayama, the direct buses, an example day, the bus terminal and Kappa-bashi, the walks, spring weather, bears and rules, staying, and help.</li>
</ul>
</div>"""

CTA = """<div class="cta-box">
            <h3>Planning the rest of Japan?</h3>
            <p>Use PackSmart to create your personalized Japan packing list with smart recommendations based on your travel dates and destinations.</p>
            <a href="https://www.packsmartapp.com/#plan">Start Your Packing List</a>
        </div>"""


def _card(title, text, slug, tag):
    return ('        <div class="related-card">\n            <div class="related-card-body">\n                <h4>%s</h4>\n                <p>%s</p>\n'
            '                <a href="https://www.packsmartapp.com%s">Read More <span class="related-arrow">&rarr;</span></a>\n                <div class="related-tag">%s</div>\n            </div>\n        </div>\n') % (title, text, slug, tag)


RELATED = ('<div class="related-posts">\n    <h3>Related Guides</h3>\n    <div class="related-grid">\n'
    + _card("Matsumoto Castle", "The black castle under the Alps, where most trips to Kamikochi start: the Azusa from Shinjuku and the town.", "/blog/matsumoto-castle", "Destination Guide")
    + _card("Takayama Station Guide", "The bus centre, the old town and the buses to Hirayu on the Takayama side.", "/blog/takayama-station-guide", "Station Guide")
    + _card("Tateyama Kurobe Alpine Route", "Across the North Alps by train, cable car, bus and ropeway, with the spring snow walls.", "/blog/tateyama-kurobe-alpine-route", "Destination Guide")
    + '    </div>\n</div>')

# ---- tours box: a search for the museum (partner D7IXONS, its own cmp so clicks can be told apart), copied from w122.
#      Hides itself if the widget does not load. Heading and blurb in our own words (D47).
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




GYG_Q = "kamikochi day trip"   # widget results checked 5 Dec 2026: Kamikochi day trips from Matsumoto, Nagano and Tokyo
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Tours to Kamikochi")
           .replace("__BLURB__", "Day trips and guided walks to Kamikochi, as listed by our partner. Tours run only in the open season. Check what is included, whether entry fees are part of it, the meeting point and the dates before you book.")
           .replace("__MORE__", "See more Kamikochi tours")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w140's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Kamikochi guided hikes", "kamikochi hiking"),            # checked 5 Dec 2026: Kamikochi guided hikes
             ("Kamikochi tours from Takayama", "kamikochi takayama")]   # checked 5 Dec 2026: Kamikochi and Shinhotaka tours from Takayama
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">Popular searches</strong> (partner link): %s</p>') % (
    GYG_PICKS_PID, " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-%s-%d" % (quote(q), GYG_PARTNER, SLUG, n)), lab)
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
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published December 5, 2026 · Last updated December 2026 · Facts checked 5 Dec 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    WARN_CSS,
    '<p>Kamikochi is a valley about 1,500 m up in the Japan Alps, with the Azusa river, the Kappa-bashi footbridge and the Hotaka peaks above it. '
    'It closes for the winter and opens again in April, and no private cars may drive in. '
    'This guide puts the official answers in one place for spring 2027: when it usually opens, how to get in by bus from Matsumoto or Takayama, '
    'the walks, what to wear and the bears, with last season&rsquo;s times clearly marked and a clear note where we could not confirm something.</p>',
    toc_html,
    QUICK,
    SEASON,
    GETTING,
    GYG_BOX,
    GYG_PICKS_ROW,
    NOCARS,
    MATSU,
    TAKA,
    DIRECT,
    DAY,
    KAPPA,
    WALKS,
    SPRING,
    BEARS,
    STAY,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Hot springs nearby?</strong> Our <a href="/blog/japan-onsen-guide">onsen guide</a> has the onsen towns we cover, '
    'and our <a href="/japan">Japan hub</a> the rest of Japan.\n</div>',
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
if "data-src=" in BODY or len(_src_keys) < len(SRC):
    die("source notes not gathered (%d sources)" % len(_src_keys))
_unused = sorted(set(SRC) - set(_src_keys))
if _unused:
    die("sources listed but not used on the page: %r" % _unused)
SOURCES = ('<h2 id="sources">Sources</h2>\n<p>Every fact on this page comes from the official sources below, '
           'read on 5 December 2026. Timetables, closures, opening hours, fares and ticket rules change, so check them for your date.</p>\n'
           + '<details class="ps-srcbox"><summary>Show all %d official sources</summary>\n<ul class="ps-sources">\n' % len(_src_keys)
           + "".join("<li>%s</li>\n" % esc(SRC[k]) for k in _src_keys) + "</ul></details>")
_faq = BODY.index('<h2 id="faq">')
BODY = BODY[:_faq] + SOURCES + "\n\n" + BODY[_faq:]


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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "kamikochi-kappabashi", 5 Dec 2026)
    __import__("hero_scene").scene("kamikochi-kappabashi"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Destination Guide • Japan · Published 5 Dec 2026 · __READ__ min read</div>',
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




_vis = re.sub(r"<script[^>]*>.*?</script>", "", BODY, flags=re.S)
_vis = re.sub(r"<style[^>]*>.*?</style>", "", _vis, flags=re.S)
for _bad in ("Toshogu", "Rinnoji", "Tobu", "Nikko", "Enoden", "Kamakura"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the Kamikochi article: %r" % _bad)
# no prices in our own words (owner's rule), except Alpico's 2026-season fares (D64), which sit only in one
# <span class="ps-fare"> inside the getting-there table, said with the operator and checked date
_fares = re.findall(r'<span class="ps-fare">(.*?)</span>', _vis, re.S)
if len(_fares) != 1:
    die("expected the bus fares in one ps-fare span in the getting-there table, found %d" % len(_fares))
if "(Alpico, 2026 season, checked 5 December 2026; 2027 fares not announced)" not in _vis:
    die("the fares are not said with their operator and checked date (D64)")
_vis_nf = re.sub(r'<span class="ps-fare">.*?</span>', "", _vis, flags=re.S)
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_text_nf = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis_nf))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text_nf)
if _yen:
    die("a price in the body copy outside the bus fares: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the note's rules and limits (kamikochi-sources.md): said, not guessed
for _need in ("our own example", "not announced", "17 April", "27 April", "15 November", "from 2026", "in 2026",
              "require reservations for both outbound and return trips", "one month before", "cash only", "IC cards",
              "valid only to Matsumoto or Takayama", "no bank or ATM", "no coin lockers", "black bear habitat",
              "bear bell", "Back away slowly", "17:55", "Sawando", "Akandana", "at any time of year", "13.7",
              "below the freezing point", "We could not find an official word on how much snow", "could not read the times",
              "check it for your day", "not booked", "mid-May 2027"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# not verified or prices kept off the page (kamikochi-sources.md "Prices" and "Gaps"): 2027 dates said as fact, other
# fares, parking, taxi, luggage and pond prices, the Hirayu fare, the tip amount, the clinic phones, highway bus times,
# Route 158 as the closed road
for _w in ("17 April 2027", "27 April 2027", "opens on 17 April", "3,000", "2,800", "1,500 yen", "1,180", "2,090",
           "5,000", "4,600", "8,000", "800 yen", "600 yen", "300 yen", "350 yen", "400 yen", "500 yen", "1,600 yen Takayama",
           "0263-95-2935", "0263-95-2013", "100 yen", "Route 158 is closed", "snow-free", "trails are open"):
    if re.search(r"(?<![\d,:])" + re.escape(_w) + r"(?![\d,])", _text):
        die("not verified or a price, keep off the page: %r" % _w)
# the Pocket Guide wording (CLAUDE.md): never "app" for the guide, never "Install" or "free" for it
for _w in ("Install", "the app", "free Pocket Guide", "Pocket Guide app"):
    if re.search(r"\b%s\b" % re.escape(_w), _text):
        die("Pocket Guide wording: %r" % _w)
# quiet tone: no exclamation marks or hype words in our visible text
_plain = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", _vis.replace(share, ""))))   # the share row's own JS says "Copied!"
if "!" in _plain:
    die("exclamation mark in the visible text: %r" % _plain[max(0, _plain.index("!") - 60):_plain.index("!") + 5])
for _w in ("must-see", "must see", "hidden gem", "stunning", "breathtaking", "amazing", "unmissable", "bucket list", "adorable"):
    if _w in _plain.lower():
        die("hype word in the visible text: %r" % _w)
# D47: no partner names in our own words (the partner links' own URLs are allowed)
for _p in ("GetYourGuide", "Airalo", "Klook", "Arigato", "DiscoverCars", "Discover Cars", "Japan Bullet Train", "japan-bullettrain", "Booking.com"):
    if _p.lower() in _text.lower():
        die("partner name in our own words: " + _p)
if re.search(r"__[A-Z][A-Z_]+__", page):
    die("placeholder left in the page: %r" % re.search(r"__[A-Z][A-Z_]+__", page).group(0))
# no outbound links except partner links (D59): every <a href="http..."> in the body must be a partner link
for _h in re.findall(r'<a [^>]*href="(https?://[^"]+)"', BODY):
    if not re.match(r"https?://(www\.)?(packsmartapp\.com|getyourguide\.com|japan-bullettrain\.com|[a-z.]*airalo[a-z.]*|[a-z.]*tpx\.li|[a-z.]*tpo\.lu|wa\.me|api\.whatsapp\.com|twitter\.com|x\.com|www\.facebook\.com|facebook\.com|www\.linkedin\.com|pinterest\.com|www\.pinterest\.com)", html.unescape(_h)):
        die("outbound link that is not a partner link: " + _h[:120])
# every partner link on the page sends the referrer and is labelled sponsored (w72 checks this too)
for _a in re.findall(r'<a [^>]*href="https?://(?:www\.)?(?:japan-bullettrain\.com|getyourguide\.com|[a-z.]*airalo|airalo\.tpx\.li|[a-z.]*tpx\.li|[a-z.]*tpo\.lu)[^"]*"[^>]*>', page):
    _rel = re.search(r'rel="([^"]*)"', _a)
    if not _rel or not {"nofollow", "noopener", "sponsored"} <= set(_rel.group(1).split()) or "noreferrer" in _rel.group(1):
        die("partner link without rel=\"nofollow noopener sponsored\": %s" % _a[:160])
# GetYourGuide links are searches for what they name, with our partner id and this page's campaign tag
for _h in re.findall(r'href="(https://www\.getyourguide\.com[^"]*)"', BODY):
    _u = html.unescape(_h)
    if not re.match(r"https://www\.getyourguide\.com/s/\?q=[^&]+&partner_id=D7IXONS&cmp=ps-%s(-\d+)?$" % re.escape(SLUG), _u):
        die("tours link is not a search with this page's campaign tag: " + _u)
for _pid in ("gyg-" + SLUG, "gyg-%s-picks" % SLUG, "airalo-" + SLUG):
    if len(re.findall(r'<(?:div|p)\b[^>]* data-ps-placement="%s"' % re.escape(_pid), page)) != 1:
        die("placement %s not on the page exactly once" % _pid)
for _no in ("klook", "radicalstorage", "welcomepickups", "booking.com", "kiwitaxi", "japan-bullettrain", "discovercars"):
    if _no in BODY.lower():
        die("a block this page should not have: " + _no)
for _p in ("shinjuku-pocket.html", "takayama-pocket.html", "japan.html", "japan-budget.html",
           "blog/matsumoto-castle.html", "blog/takayama-station-guide.html", "blog/tateyama-kurobe-alpine-route.html",
           "blog/japan-onsen-guide.html",
           "blog/winter-travel-packing-list.html", "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/nikko-day-trip" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Nikko card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Kamikochi in spring: title card with a footbridge over a river below snowy peaks" width="680" height="340" loading="lazy">\n'
            '            <div class="blog-card-body">\n'
            '                <span class="tag">Destination Guide</span>\n'
            '                <h2>%s</h2>\n'
            '                <p>%s</p>\n'
            '                <span class="meta">December 5, 2026 &middot; %d min read</span>\n'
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
    """A dark title card in the style of the other route cards: the name, snowy peaks, larches and a footbridge."""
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
    c0, c1 = (15, 15, 35), (40, 72, 84)
    for y in range(H * S):
        for x in range(W * S):
            t_ = min(1.0, max(0.0, (x / (W * S)) * 0.35 + (y / (H * S)) * 0.65))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t_) for i in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    d.text((44 * S, 62 * S), "Kamikochi", font=ImageFont.truetype(fb, 46 * S), fill=(255, 255, 255))
    d.text((44 * S, 118 * S), "In spring", font=ImageFont.truetype(fb, 36 * S), fill=(255, 255, 255))
    d.text((46 * S, 178 * S), "Opening, buses, walks", font=ImageFont.truetype(fb, 22 * S), fill=(222, 236, 234))
    d.text((46 * S, 220 * S), "Japan Alps, no cars", font=ImageFont.truetype(fr, 19 * S), fill=(204, 226, 222))

    def P(pts, c):
        d.polygon([(x * S, y * S) for x, y in pts], fill=c)
    ridge = [(400, 230), (430, 170), (452, 186), (480, 126), (500, 150), (528, 104), (552, 136), (578, 112), (606, 150),
             (636, 128), (680, 176), (680, 260), (400, 260)]
    P(ridge, (86, 96, 124))
    P([(430, 170), (441, 178), (452, 186), (466, 156), (480, 126), (490, 138), (500, 150), (514, 127), (528, 104),
       (540, 120), (552, 136), (565, 124), (578, 112), (592, 131), (606, 150), (621, 139), (636, 128), (650, 150),
       (640, 156), (620, 150), (600, 160), (580, 140), (560, 152), (540, 140), (520, 134), (500, 162), (482, 150),
       (462, 176), (440, 186)], (230, 234, 244))
    for x0, h in ((410, 70), (428, 92), (640, 84), (662, 100)):                                                            # larches
        P([(x0, 262 - h), (x0 - 14, 262), (x0 + 14, 262)], (78, 154, 88))
    d.rectangle((400 * S, 262 * S, 680 * S, 340 * S), fill=(46, 118, 128))                                               # river
    for x, y, w in ((420, 300, 40), (600, 316, 50), (480, 326, 36)):
        d.line(((x * S, y * S), ((x + w) * S, y * S)), fill=(220, 246, 240, 150), width=2 * S)
    brown, dark = (139, 100, 70), (60, 60, 68)
    for xt in (466, 614):                                                                                                 # towers
        d.rectangle(((xt - 3) * S, 222 * S, (xt + 3) * S, 270 * S), fill=(107, 75, 52))
    d.line(((466 * S, 224 * S), (540 * S, 250 * S), (614 * S, 224 * S)), fill=dark, width=2 * S, joint="curve")    # cable
    for xr in range(480, 604, 12):
        yc = 224 + 26 * (1 - abs(xr - 540) / 74.0)
        d.line(((xr * S, yc * S), (xr * S, 262 * S)), fill=dark, width=1 * S)
    d.rectangle((456 * S, 262 * S, 624 * S, 268 * S), fill=brown)                                                        # deck
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-kamikochi-link): the Kamikochi line in the Matsumoto Castle article's winter list (made by
#      w150) gets a link, and a sentence after the Alpine Route sentence in the Takayama Station guide. Checked before
#      anything is written.
CALLOUT = ('<p class="ps-kamikochi-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
           'font-size:0.92rem;margin:20px 0;">%s</p>')
LINK_A = '<a href="/blog/kamikochi-spring?src=%s" style="color:#00C9A7;text-decoration:underline;">%s</a>'
_MT_LI = '<li><strong>Kamikochi,</strong> the mountain valley reached by bus from Matsumoto, is closed from mid-November to mid-April.</li>'
_ALP = 'Our guide has the snow walls, the timed boarding and the luggage service.</p>'
LINKS = [
    ("matsumoto-castle.html", _MT_LI,
     '<li class="ps-kamikochi-link"><strong>Kamikochi,</strong> the mountain valley reached by bus from Matsumoto, is closed from mid-November to mid-April. Our '
     + LINK_A % ("mt_kamikochi", "Kamikochi in spring guide") + " has the usual opening dates, the booked bus and the walks.</li>"),
    ("takayama-station-guide.html", _ALP,
     _ALP + "\n" + CALLOUT % ("Kamikochi from Takayama: the bus to Hirayu Onsen, about an hour, then the shuttle, about 25 minutes, in the open season from April to mid-November. Our "
     + LINK_A % ("tk_kamikochi", "Kamikochi in spring guide") + " has the usual opening dates, the walks and the bears.")),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-kamikochi-link" in _txt:
        continue
    if _txt.count(_old) != 1:
        die("link anchor not found once in %s: %r" % (_f, _old[:60]))
    link_writes.append((_path, _f, _txt.replace(_old, _new, 1)))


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
for _path, _f, _txt in link_writes:
    open(_path, "w", encoding="utf-8").write(_txt)
    changed.append(_f + " (link to the Kamikochi article)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
