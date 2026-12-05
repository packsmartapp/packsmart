#!/usr/bin/env python3
"""
w157: new page /blog/fushimi-inari-arashiyama (5 Dec 2026, owner's go-ahead: "yes, start with Fushimi Inari and
Arashiyama", the first page after the B110 list). Kyoto's two biggest sights in one guide, and in one day: Fushimi Inari
Taisha (the torii up Mt Inari, the stops on the way, when to go, the shrine's rules, this winter's festivals, JR Inari or
Keihan Fushimi-Inari), the JR trip on to Arashiyama via Kyoto Station, Arashiyama (the Bamboo Grove path, Tenryu-ji,
Togetsu-kyo, Kyoto's crowd forecast), the Monkey Park, the quieter temples to the north, the Sagano Romantic Train (no
trains from 30 Dec 2026 to 28 Feb 2027, new cars from 1 March 2027), the Hozugawa River Boat in winter, Randen's
Arashiyama Station, the last trains back to Kyoto and Osaka, IC cards and the JR Pass, luggage, weather and an example
day. An article without its own Pocket Guide: it points to the Kyoto Station and Shin-Osaka and Osaka Pocket Guides.
Built from the cherry blossom generator (w156): same template, helpers, TOC tiles, FAQ, related posts and the one
Sources list. Official sources are NAMED, never linked (D59).

Run from the repo root:  python3 tools/w157_fushimi_arashiyama_page.py   (right after w156 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (a hub card after the Nara card under Kyoto Station), w75
(Packy, topic "japan", starters "inari"), w76, w77, w79, w87, w92, w137, w97 and w72 (see CLAUDE.md). A card on /blog
and a sitemap entry (this script). Links in (marker ps-inari-link, idempotent): a sentence at the end of the Kyoto
Station guide's Arashiyama line and one at the end of the Kyoto travel guide's "Quick trains" line.

Facts: ONLY from docs/research/fushimi-arashiyama-sources.md (read 5 Dec 2026: Fushimi Inari Taisha, the Kyoto City
Tourism Association and its crowd forecast and hands-free pages, the Kyoto City Transportation Bureau, JR West's
December 2026 timetables, Keihan, Hankyu, Keifuku (Randen and its Arashiyama Station), the Sagano Scenic Railway, the
Hozugawa River Boat, the Arashiyama Monkey Park, Nonomiya, Jojakko-ji, Adashino Nenbutsu-ji, Otagi Nenbutsu-ji,
Tenryu-ji, the Kyoto Hanatouro council, the JAPAN RAIL PASS official site, the JMA and NAOJ) and the sections it points
to in kyoto-sights-sources.md (Fushimi Inari, Arashiyama, manners). The note's "Not verified" list is obeyed: no times
or distances to Okusha, Yotsutsuji or the summit (only "round the mountain 4 km, about 2 hours"), nothing on lighting
the mountain path, toilets on the mountain or lockers at the shrine, no 2027 Hatsuuma date, no hours for Okochi Sanso,
Hogon-in or Gio-ji, no Hozugawa times for 14-28 Dec 2026, no lockers or lifts at the two JR stations, no Hankyu
connections at Katsura. Body copy carries no prices (the boat, the train, the park and the temples are "a fee"; Packy
only). Partner names never appear in our own words (D47).

Partner blocks (no Klook, no Booking.com, no transfer box, no car rental, no luggage storage): a tours box with a search
for "fushimi inari arashiyama" (placement gyg-fushimi-inari-arashiyama, cmp ps-fushimi-inari-arashiyama; the widget's
results checked 5 Dec 2026: Fushimi Inari and Arashiyama walking and day tours in Kyoto; "fushimi inari" alone showed
Inari in Finland) after the Arashiyama section, and a row of two targeted searches under it (placement
gyg-fushimi-inari-arashiyama-picks, cmp -1 and -2; checked: "fushimi inari kyoto" Fushimi Inari tours, "kyoto
arashiyama bamboo" Arashiyama bamboo grove tours); the eSIM tiles copied from the Japan guide (placement
airalo-fushimi-inari-arashiyama) before "Plan the trip". SafetyWing from w64.

Hero: a tunnel of vermilion torii climbing a slope at dusk, two stone foxes, stone lanterns and bamboo past both edges,
no people (tools/hero_scene.py, kind "inari-bamboo"). The blog card image
public/images/fushimi-inari-arashiyama-card-680.webp is drawn here with Pillow (title, a torii and bamboo); an existing
copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/fushimi-inari-arashiyama.html from the site template plus new body content.
  2. Makes public/images/fushimi-inari-arashiyama-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the cherry blossom card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the links (marker ps-inari-link) in the Kyoto Station guide and the Kyoto travel guide.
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
SLUG = "fushimi-inari-arashiyama"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-05"
READ_MIN = 12   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_inari"   # ?src= on our own links from this page

TITLE = "Fushimi Inari and Arashiyama in One Day: Trains, Times and Tips | PackSmart Blog"
H1 = "Fushimi Inari and Arashiyama in One Day"
DESC = ("Fushimi Inari and Arashiyama from Kyoto Station: the torii walk, the Bamboo Grove, the trains between them, the "
        "last trains back and what runs in winter.")
KEYWORDS = ("Fushimi Inari, Arashiyama, Fushimi Inari and Arashiyama in one day, Arashiyama Bamboo Grove, Fushimi Inari "
            "hike how long, Kyoto Station to Arashiyama, Sagano Romantic Train winter, Hozugawa River Boat winter, "
            "Iwatayama Monkey Park, Tenryu-ji")
CARD_IMG = "fushimi-inari-arashiyama-card-680.webp"
CARD_TEXT = ("The torii walk up Mt Inari and the Bamboo Grove in one day from Kyoto Station: the trains, the last trains "
             "back, the crowds and what runs this winter.")

if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 5 December 2026; the URLs are in
#      docs/research/snow-festival-sources.md.
CHECKED = "Checked 5 December 2026."
SRC = {
    "inari": "Fushimi Inari Taisha: its English and Japanese sites (Inariyama and the spots on the map, the requests to visitors, the rites and festivals, the topics page)",
    "kyoto": "Kyoto City Tourism Association: Kyoto Kanko Navi, the Fushimi Inari and Saga-Arashiyama pages, the access articles, the Kyoto Travel Congestion Forecast and the manners article",
    "handsfree": "Kyoto City: HANDS FREE KYOTO (same-day luggage delivery)",
    "kotsu": "Kyoto City Transportation Bureau: the tourist express buses and the autumn 2026 bus notice",
    "jr": "JR West: JR Odekake station and train timetables for Kyoto, Inari and Saga-Arashiyama, read for 15 and 19 December 2026",
    "keihan": "Keihan Electric Railway: Fushimi-Inari station information",
    "hankyu": "Hankyu Railway: Arashiyama Station and its timetables",
    "keifuku": "Keifuku Electric Railroad: the Randen timetable, how to ride, and its Arashiyama Station site",
    "tenryuji": "Tenryu-ji official site",
    "sagano": "Sagano Scenic Railway: the 2026 calendar and timetable, the news of 25 November 2026, the press release of 23 October 2026, the station pages and FAQ",
    "hozu": "Hozugawa River Boat: the timetable, FAQ and notices",
    "monkey": "Arashiyama Monkey Park Iwatayama: the Japanese and English pages and the rules",
    "temples": "Nonomiya Shrine, Jojakko-ji, Adashino Nenbutsu-ji and Otagi Nenbutsu-ji: their own sites",
    "hanatouro": "Kyoto Hanatouro council",
    "jrpass": "JAPAN RAIL PASS official site",
    "jma": "Japan Meteorological Agency (Kyoto climate normals, 1991-2020) and the National Astronomical Observatory of Japan (sunrise and sunset in Kyoto)",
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
    ("How long does the Fushimi Inari hike take?",
     "The walk round the mountain is about 4 km and takes about 2 hours, the Kyoto City Tourism Association says; it "
     "suggests allowing about 120 minutes for the whole visit, mountain included. The shrine gives no times to the "
     "points on the way."),
    ("Is Fushimi Inari open at night?",
     "Yes. The grounds have no closing time and people come to worship day and night. The prayer office keeps "
     "8:30 to 16:30 hours and the charm office 8:00 to 18:00. The shrine says nothing about lighting on the mountain "
     "path."),
    ("Can I do Fushimi Inari and Arashiyama in one day?",
     "Yes, both are on JR lines from Kyoto Station: Inari is 5 minutes on the Nara Line, and Saga-Arashiyama 11 "
     "minutes by Rapid on the Sagano Line. Going from one to the other means changing at Kyoto Station."),
    ("When is the Arashiyama Bamboo Grove least crowded?",
     "The Kyoto City Tourism Association suggests going early in the morning, through Kameyama Park. Its Kyoto Travel "
     "Congestion Forecast rates the bamboo path on a 5-point scale by date, time and weather, with live cameras."),
    ("Is the Sagano Romantic Train running in winter?",
     "Not in January or February. The current cars make their last run on 29 December 2026, there are no trains from "
     "30 December, and the new cars start on 1 March 2027. Tickets are sold online from 30 days ahead; for 1 March "
     "from 1 February 2027."),
    ("Does the Hozugawa River Boat run in winter?",
     "Yes. From 5 January to 9 March 2027 boats leave at 10:00, 11:30, 13:00 and 14:30. There are no boats from 29 "
     "December to 4 January or on 1 and 10 February 2027, and the boats have no heating."),
    ("Does the JR Pass cover Fushimi Inari and Arashiyama?",
     "The JR Nara and Sagano lines are JR lines. Keihan, Hankyu, Randen and the subway are not JR, and the Sagano "
     "Romantic Train says the JR Pass cannot be used on it."),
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
    "about": [{"@type": "Place", "name": "Fushimi Inari Taisha"}, {"@type": "Place", "name": "Arashiyama"},
              {"@type": "Place", "name": "Tenryu-ji"}, {"@type": "Place", "name": "Kyoto"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Fushimi Inari and Arashiyama", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: both in one day"),
    ("inari", "Fushimi Inari: the walk up Mt Inari"),
    ("inari-tips", "Fushimi Inari: when to go, rules, this winter"),
    ("trains", "Trains: Kyoto, Inari and Arashiyama"),
    ("arashiyama", "Arashiyama: the Bamboo Grove and Tenryu-ji"),
    ("monkeys", "The Monkey Park"),
    ("sagano", "The quieter north: Nonomiya to Otagi"),
    ("romantic-train", "The Sagano Romantic Train"),
    ("river-boat", "The Hozugawa River Boat"),
    ("last-trains", "Last trains back"),
    ("passes", "IC cards and the JR Pass"),
    ("luggage", "Luggage"),
    ("weather", "Weather and daylight"),
    ("example-day", "An example day"),
    ("help", "Help on the spot"),
    ("plan", "Plan the trip"),
    ("save-offline", "Pocket Guides for the way there"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "inari": "Mt Inari", "inari-tips": "Inari tips", "trains": "Trains",
    "arashiyama": "Arashiyama", "monkeys": "Monkeys", "sagano": "Sagano", "romantic-train": "Romantic Train",
    "river-boat": "River boat", "last-trains": "Last trains", "passes": "JR Pass", "luggage": "Luggage",
    "weather": "Weather", "example-day": "Example day", "help": "Help", "plan": "Plan",
    "save-offline": "Pocket Guides", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "One day, both"),
    ("inari", "&#9961;&#65039;", "Mt Inari", "The torii walk"),
    ("trains", "&#128646;", "Trains", "Between the two"),
    ("arashiyama", "&#127885;", "Arashiyama", "Bamboo, Tenryu-ji"),
    ("romantic-train", "&#128642;", "Romantic Train", "Winter break"),
    ("river-boat", "&#128675;", "River boat", "Winter boats"),
    ("last-trains", "&#127769;", "Last trains", "Kyoto, Osaka"),
    ("example-day", "&#128506;&#65039;", "Example day", "In order"),
    ("passes", "&#127915;", "JR Pass", "What it covers"),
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
<h2>Quick answer: Fushimi Inari and Arashiyama in one day</h2>
<ul>
<li><strong>Both on JR from Kyoto Station:</strong> Inari is 5 minutes on the Nara Line, Saga-Arashiyama 11 minutes by Rapid on the Sagano Line. Between them, change at Kyoto Station.</li>
<li><strong>Fushimi Inari never closes:</strong> the walk round Mt Inari is about 4 km and about 2 hours.</li>
<li><strong>Arashiyama early:</strong> the tourism association suggests the Bamboo Grove early in the morning; Tenryu-ji&rsquo;s garden opens at 8:30.</li>
<li><strong>This winter:</strong> the Sagano Romantic Train stops after 29 December 2026 and restarts with new cars on 1 March 2027; the Hozugawa River Boat keeps a winter timetable, unheated.</li>
<li><strong>Last trains:</strong> from Saga-Arashiyama the last JR train to Kyoto leaves at 23:22; for an easy trip back to Osaka, leave Arashiyama by about 22:30.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From Fushimi Inari Taisha, the Kyoto City Tourism Association, JR West and the operators&rsquo; own pages, checked 5 Dec 2026.</p>
</div>"""

INARI = """<h2 id="inari">Fushimi Inari: the walk up Mt Inari</h2>
<p>Fushimi Inari Taisha is the head shrine of all Inari shrines, of which there are around 30,000 in Japan, the shrine says. Its around 10,000 torii lead up Inariyama, a holy mountain 233 m high, and the whole mountain counts as part of the shrine. Climbing it and praying at its sacred sites is called &ldquo;oyama suru&rdquo;, &ldquo;doing the mountain&rdquo;.</p>
<ul>
<li><strong>Senbon Torii:</strong> the famous double row, the &ldquo;Thousand Torii&rdquo;.</li>
<li><strong>Okusha Hohaisho (Okuno-in):</strong> at the end of the Senbon Torii, where people pray to the mountain&rsquo;s three peaks behind it. Try the Omokaruishi stone lanterns: if the stone feels lighter than you expected, the shrine says, your wish will come true.</li>
<li><strong>Kumatakasha:</strong> by the pond Shin-ike, where people looking for someone lost clap their hands.</li>
<li><strong>Yotsutsuji:</strong> the crossroads marked on the shrine&rsquo;s map, where the loop round the peaks begins.</li>
<li><strong>Ichinomine:</strong> the highest peak, 233 m.</li>
<li><strong>Kojingamine:</strong> with a view over the centre of Kyoto and the north.</li>
<li><strong>On the north side:</strong> Gozendani and, about 200 m downhill, the Kiyotaki falls, where a path leads west to Tofukuji and Sennyuji.</li>
<li><strong>How long:</strong> round the mountain is about 4 km and about 2 hours; allow about 120 minutes for the whole visit, the tourism association says. The shrine gives no times to the points on the way.</li>
<li><strong>Rest stops:</strong> Teichoan, a cafe with a terrace by Yashimagaike Pond, and the Sanshuden restaurant for worshippers. Eat only there: eating while walking is on the shrine&rsquo;s list of banned acts.</li>
<li><strong>Foxes:</strong> they are the messengers of the deity, the shrine explains, not the deity itself.</li>
</ul>
""" + sources(["inari", "kyoto"])

INARI_TIPS = """<h2 id="inari-tips">Fushimi Inari: when to go, rules, this winter</h2>
<ul>
<li><strong>Hours:</strong> the grounds have no closing time and people worship day and night. The prayer office is open 8:30 to 16:30 and the charm office 8:00 to 18:00, every day. The shrine gives no lit hours for the mountain path.</li>
<li><strong>Crowds:</strong> the shrine sends visitors to the Kyoto Travel Congestion Forecast and its live cameras on the front and back approaches. The forecast rates the area near the shrine on a 5-point scale by date, time and weather.</li>
<li><strong>Banned on the grounds:</strong> smoking and fires, drones, eating or drinking outside the marked rest areas (eating while walking included), littering, feeding birds or animals, pets, blocking narrow paths to take photos, wedding dresses or costumes, shouting and sitting on the ground. Since September 2026 staff warn anyone blocking paths for photos or dancing.</li>
<li><strong>New Year:</strong> stalls run from New Year&rsquo;s Eve to 5 January and the shrine&rsquo;s car parks close from 30 December to 6 January; the shrine asks visitors to check public transport first. Its hours for New Year 2026/27 were not posted yet on 5 December 2026.</li>
<li><strong>5 January:</strong> the Oyama-sai rite at Gozendani at 13:30.</li>
<li><strong>Setsubun (February):</strong> from 9:00; beans are thrown after the rite, at 11:30 and at 13:00.</li>
<li><strong>Hatsuuma (first Day of the Horse in February):</strong> the shrine&rsquo;s first festival of spring, from 8:00, crowded from the day before. The day changes every year; the 2027 date was not on the shrine&rsquo;s pages.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["inari", "kyoto"])

TRAINS = """<h2 id="trains">Trains: Kyoto, Inari and Arashiyama</h2>
<h3>To Fushimi Inari</h3>
<ul>
<li><strong>JR Nara Line to Inari:</strong> 5 minutes from Kyoto Station (platforms 8 to 10), on both the Miyakoji Rapid and the local. By day trains leave Kyoto at :04, :15, :27, :34, :45 and :57, on weekdays and Saturdays alike. The shrine is right next to the station.</li>
<li><strong>Keihan to Fushimi-Inari:</strong> 5 minutes&rsquo; walk to the shrine. Express, semi-express and local trains stop; the limited expresses do not. About 22 minutes from Gion-Shijo, the tourism association says. The station has a slope, toilets, coin lockers and a currency exchange machine, but no lift and no ATM.</li>
<li><strong>Not the bus:</strong> the tourism association advises against City Bus Minami 5, whose times can vary by more than 24 minutes.</li>
</ul>
<h3>From Fushimi Inari to Arashiyama</h3>
<ul>
<li><strong>Back to Kyoto Station:</strong> 5 minutes from Inari; by day trains leave Inari at :08, :20, :27, :38, :50 and :57.</li>
<li><strong>JR Sagano Line to Saga-Arashiyama:</strong> platforms 31 to 33, which are further away than the other lines; board from the back, where it is less crowded. The Rapid takes 11 minutes and the local 17. By day trains leave Kyoto at :08 (Rapid), :11, :27, :42 and :57.</li>
<li><strong>From Saga-Arashiyama:</strong> about 8 minutes on foot to the Togetsu-kyo area, 13 to Tenryu-ji.</li>
</ul>
<h3>Other ways to Arashiyama</h3>
<ul>
<li><strong>Randen (Keifuku Arashiyama Line):</strong> from Shijo-Omiya 24 minutes, every 10 minutes by day. Board by the front or rear door without touching your IC card; at Shijo-Omiya and Arashiyama pay at the ticket gate, elsewhere at the fare box by the driver. In school holidays and at New Year some trains may run with one car.</li>
<li><strong>Subway plus Randen:</strong> the tourism association&rsquo;s quieter way from Kyoto Station: the Karasuma and Tozai lines to Uzumasa Tenjingawa (about 20 minutes, exit 3), then Randen from Randen-Tenjingawa, which stands in the middle of Sanjo-dori, so obey the traffic lights.</li>
<li><strong>Hankyu:</strong> from Kyoto-Kawaramachi, change at Katsura for the Arashiyama Line; all its trains are locals, about 4 an hour.</li>
<li><strong>Not the bus from Kyoto Station:</strong> crowded and slow, the tourism association says; the tourist express buses EX100 and EX101 go to Kiyomizu-dera, Gion and Ginkaku-ji, not to Arashiyama or Fushimi Inari.</li>
</ul>
""" + sources(["jr", "keihan", "keifuku", "hankyu", "kyoto", "kotsu"])

ARASHIYAMA = """<h2 id="arashiyama">Arashiyama: the Bamboo Grove and Tenryu-ji</h2>
<ul>
<li><strong>The Bamboo Grove path:</strong> about 400 m, from Nonomiya Shrine past Tenryu-ji&rsquo;s North Gate to the Okochi Sanso villa; 10 minutes on foot from Randen Arashiyama, 13 from JR Saga-Arashiyama. It is a public path; the city gives no hours. Do not carve or mark the bamboo: damaged stalks have to be cut down.</li>
<li><strong>Least crowded:</strong> early in the morning, the tourism association says, by the quieter route through Kameyama Park. Its congestion forecast covers the bamboo path and the north end of Togetsu-kyo, with live cameras.</li>
<li><strong>Tenryu-ji:</strong> founded in 1339, first among Kyoto&rsquo;s Five Mountains; its Sogenchi garden has kept its look for nearly seven hundred years and uses the hills behind as &ldquo;borrowed scenery&rdquo;. The garden is open 8:30 to 17:00 (last entry 16:50), with a fee; there is a second entrance at the North Gate, on the bamboo path. The Cloud Dragon in the Dharma Hall is shown only on some days, and not on 2 January 2027.</li>
<li><strong>Togetsu-kyo:</strong> the bridge over the Katsura River in front of Arashiyama, a landmark for over four hundred years; 2 minutes from Randen Arashiyama, 11 from JR.</li>
<li><strong>Randen Arashiyama Station:</strong> the Kimono Forest of 600 poles wrapped in Yuzen-dyed fabric, and a foot bath of Arashiyama Onsen water on the platform (tickets with a towel at the information desk; a fee). The station&rsquo;s rental bikes closed in September 2026.</li>
<li><strong>No Hanatouro:</strong> the Arashiyama Hanatouro lantern evenings ended with the 2021 edition.</li>
<li><strong>Manners:</strong> do not stop in the road for photos, take your rubbish with you (Arashiyama is one of the city&rsquo;s beautification areas, where littering can be fined), do not walk onto the railway tracks, and do not smoke in the street.</li>
</ul>
""" + sources(["kyoto", "tenryuji", "keifuku", "hanatouro"])

MONKEYS = """<h2 id="monkeys">The Monkey Park</h2>
<ul>
<li><strong>What:</strong> about 120 wild Japanese macaques on Mt Iwata, with a rest area at 160 m that looks over Kyoto.</li>
<li><strong>Where:</strong> the entrance is inside Ichitani Munakata Shrine, about 20 m upstream from the south end of Togetsu-kyo; 7 minutes&rsquo; walk from Hankyu Arashiyama, 10 from Randen, 15 from JR.</li>
<li><strong>The climb:</strong> about 20 minutes uphill, starting with 120 steps. Toilets only at the entrance and the top.</li>
<li><strong>Hours:</strong> 9:00 to 16:00 (the top until 16:30). It closes early if the monkeys go back up the mountain, in heavy rain, heavy snow or typhoons, and on 1 January. Cash only.</li>
<li><strong>Rules:</strong> do not touch the monkeys, do not stare at them, keep 2 m away, feed them only from inside the rest area, and keep selfie sticks away from them. No pets, smoking or drones.</li>
</ul>
""" + sources(["monkey"])

SAGANO = """<h2 id="sagano">The quieter north: Nonomiya to Otagi</h2>
<ul>
<li><strong>Nonomiya Shrine:</strong> at the start of the bamboo path, with a black torii of unbarked wood, the oldest style of torii, and a turtle stone for wishes. It appears in The Tale of Genji.</li>
<li><strong>Jojakko-ji:</strong> 9:00 to 17:00 (last entry 16:30), no closing days, no tripods, no evening openings.</li>
<li><strong>Gio-ji:</strong> a quiet temple with a moss garden; its own site did not load, so we have no hours.</li>
<li><strong>Adashino Nenbutsu-ji:</strong> entry until 16:30, until 15:30 in December, January and February; closed when a storm warning is out for Kyoto City and on days of snow or ice.</li>
<li><strong>Otagi Nenbutsu-ji:</strong> 1,200 stone Rakan figures, each with its own face; 9:00 to 16:00, closed on Wednesdays and Saturdays. About an hour uphill on foot from JR Saga-Arashiyama, or Kyoto Bus 94 to Otagi Dera Mae (about 25 minutes from Arashiyama), then downhill through the old Saga-Toriimoto street.</li>
</ul>
""" + sources(["temples", "kyoto"])

ROMANTIC = """<h2 id="romantic-train">The Sagano Romantic Train</h2>
<div class="ps-warn"><strong class="h">No trains from 30 December 2026 to 28 February 2027</strong>
<p>The current cars make their last run on 29 December 2026. New cars start on Monday 1 March 2027, from the 10:02 at Torokko Saga, with glass roofs and covered decks. In December 2026 trains run every day from 1 to 29 December except Wednesday 16 December.</p></div>
<ul>
<li><strong>The line:</strong> Torokko Saga (next to JR Saga-Arashiyama) to Torokko Kameoka, 23 minutes, with stops at Torokko Arashiyama and Hozukyo. Trains leave Saga hourly from 9:02 to 16:02 and Kameoka from 9:30 to 16:30; the operator says the 2027 times may change.</li>
<li><strong>Tickets:</strong> on the operator&rsquo;s website from 0:00, 30 days before; tickets for 1 March 2027 go on sale on 1 February 2027 at about 10:00. Station windows sell same-day tickets only, and trains can be full. No return tickets.</li>
<li><strong>From 1 March 2027:</strong> a seat charge on top of the fare; on the covered decks the fare alone is enough.</li>
<li><strong>Closed days in 2027:</strong> many Wednesdays (in spring 10 March, and 14, 21 and 28 April); check the operator&rsquo;s calendar.</li>
<li><strong>Not on the JR Pass.</strong> Station windows take IC cards (ICOCA, Suica) and cards, not PiTaPa.</li>
<li><strong>Torokko Arashiyama</strong> has about 60 steps up to the platform; wheelchair and cane users are advised to use Torokko Saga.</li>
</ul>
""" + sources(["sagano"])

BOAT = """<h2 id="river-boat">The Hozugawa River Boat</h2>
<ul>
<li><strong>What:</strong> about 16 km down the Hozu River from Kameoka to Arashiyama, about 100 minutes (60 when the water is high, 110 when it is low). In winter allow about 2 hours, the operator says.</li>
<li><strong>Winter boats:</strong> 5 January to 9 March 2027 at 10:00, 11:30, 13:00 and 14:30, with extra boats possible at weekends and on holidays. The normal timetable starts again on 10 March 2027.</li>
<li><strong>No boats:</strong> 29 December to 4 January, and on 1 and 10 February 2027 (safety checks). The December times from 14 to 28 December 2026 were not printed when we checked.</li>
<li><strong>No heating:</strong> dress warmly. In rain the boats run with a canopy; they are cancelled at dangerous water levels, in bad weather or strong wind. Check the operator&rsquo;s service status on the day.</li>
<li><strong>Tickets:</strong> online, or same-day at the landing, first come, about 200 a day; boats leave as each fills (about 24 people). Toilets are in the waiting room only. Children under 80 cm cannot board.</li>
<li><strong>Getting to Kameoka:</strong> the Sagano Romantic Train to Torokko Kameoka (not in January or February), then the local bus, usually one an hour at :35, or a taxi. From the Arashiyama landing it is 15 to 20 minutes on foot to JR Saga-Arashiyama.</li>
</ul>
""" + sources(["hozu", "sagano"])

LAST = """<h2 id="last-trains">Last trains back</h2>
<ul>
<li><strong>JR from Saga-Arashiyama:</strong> the last train to Kyoto leaves at 23:22 and arrives at 23:38 (the one before is 22:46), weekdays and Saturdays.</li>
<li><strong>JR from Kyoto to Osaka:</strong> the last Special Rapid leaves at 23:29 (Osaka 23:58); the last local at 23:58 reaches Osaka at 0:45. So the 23:22 from Saga-Arashiyama catches only that local; for an easy trip back to Osaka, leave Arashiyama by about 22:30.</li>
<li><strong>Randen from Arashiyama:</strong> the last train to Shijo-Omiya leaves at 23:17; later trains go only as far as Sai.</li>
<li><strong>Hankyu from Arashiyama:</strong> the last train to Katsura leaves at 23:51. We did not check the connections at Katsura.</li>
<li><strong>From Inari:</strong> the last JR train to Kyoto leaves at 0:04 (Kyoto 0:09).</li>
<li><strong>New Year&rsquo;s Eve:</strong> JR West runs extra and longer trains on the Nara and Sagano lines over New Year 2026/27, but no trains after the last train on New Year&rsquo;s Eve outside the Osaka Loop and Yumesaki lines.</li>
</ul>
""" + sources(["jr", "keifuku", "hankyu"])

PASSES = """<h2 id="passes">IC cards and the JR Pass</h2>
<ul>
<li><strong>JR Pass:</strong> the JR Nara and Sagano lines are JR lines. Keihan, Hankyu, Randen and the subway are not, and the Sagano Romantic Train says the JR Pass cannot be used on it.</li>
<li><strong>IC cards</strong> (ICOCA, Suica and the rest) work on Randen and on the tourist express buses, and pay for same-day Romantic Train tickets.</li>
</ul>
""" + sources(["jrpass", "keifuku", "sagano", "kotsu"])

LUGGAGE = """<h2 id="luggage">Luggage</h2>
<ul>
<li><strong>Coin lockers</strong> are listed at Keihan Fushimi-Inari and at Randen Shijo-Omiya and Arashiyama. We did not find official lists for JR Inari or JR Saga-Arashiyama.</li>
<li><strong>Hands-free:</strong> Kyoto City&rsquo;s HANDS FREE KYOTO counter at Kyoto Station (8:00 to 20:00) carries luggage between the station and your hotel the same day, and to Kansai Airport and Osaka.</li>
<li><strong>Not on the bus:</strong> the city asks visitors not to take large luggage onto city buses.</li>
</ul>
""" + sources(["handsfree", "keihan", "keifuku", "kyoto"])

WEATHER = """<h2 id="weather">Weather and daylight</h2>
<ul>
<li><strong>Kyoto</strong> (Japan Meteorological Agency normals, 1991 to 2020): December highs of 11.6&deg;C and lows of 3.5&deg;C; January 9.1&deg;C and 1.5&deg;C; February 10.0&deg;C and 1.6&deg;C; March 14.1&deg;C and 4.3&deg;C; April 20.1&deg;C and 9.2&deg;C.</li>
<li><strong>Sunset in Kyoto:</strong> 16:45 on 1 December 2026, 16:56 on 1 January 2027, 17:25 on 1 February, 17:52 on 1 March and 18:18 on 1 April.</li>
<li><strong>Winter days are short:</strong> the shrine gives no lit hours for the Mt Inari path, so in winter plan to be down from the mountain by sunset.</li>
</ul>
""" + sources(["jma", "inari"])

EXAMPLE = """<h2 id="example-day">An example day</h2>
<p>Our own suggestion, built from the hours and times above: Arashiyama in the morning, when the tourism association says it is quieter and Tenryu-ji is open, and Fushimi Inari afterwards, since it never closes.</p>
<ol>
<li><strong>Early:</strong> JR Sagano Line from Kyoto to Saga-Arashiyama (11 minutes by Rapid), then through Kameyama Park to the Bamboo Grove path.</li>
<li><strong>From 8:30:</strong> Tenryu-ji&rsquo;s garden, in by the North Gate on the bamboo path.</li>
<li><strong>Mid-morning:</strong> Togetsu-kyo, then the Monkey Park from 9:00, or the quieter temples to the north.</li>
<li><strong>Lunch</strong> in Arashiyama, and the foot bath at Randen Arashiyama Station.</li>
<li><strong>Early afternoon:</strong> JR back to Kyoto (11 minutes by Rapid), then the Nara Line to Inari (5 minutes).</li>
<li><strong>Afternoon:</strong> the Senbon Torii, Okusha and, if you have about 2 hours, the loop round the peaks, down before sunset in winter.</li>
</ol>
"""

HELP = """<h2 id="help">Help on the spot</h2>
<ul>
<li><strong>Emergencies:</strong> police <a href="tel:110">110</a>; fire and ambulance <a href="tel:119">119</a>. The Japan Visitor Hotline, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day in English, Chinese and Korean.</li>
<li><strong>Fushimi Inari Taisha:</strong> <a href="tel:+81756417331">075-641-7331</a>. <strong>Hozugawa River Boat:</strong> <a href="tel:+81771225846">0771-22-5846</a> (8:00 to 17:00). <strong>Arashiyama Monkey Park:</strong> <a href="tel:+81758720950">075-872-0950</a>.</li>
</ul>
"""

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Our <a href="/blog/kyoto-station-guide?src=__SRCQ__">Kyoto Station guide</a> has the platforms and the exits, and our <a href="/blog/kyoto-travel-guide?src=__SRCQ__">Kyoto travel guide</a> the rest of the city. For the whole trip, our <a href="/blog/japan-itinerary-10-14-days?src=__SRCQ__">Japan itinerary for 10 and 14 days</a> and our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a>, which itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

_PG = ("<a class=\"ps-btn2\" href=\"/%s-pocket?src=__SRCQ__\" onclick=\"try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}\" "
       "style=\"display:inline-block;text-decoration:none;margin:0 8px 8px 0;\">%s</a>")
SAVE_BOX = ("""<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">Pocket Guides for the way there: no app, works offline</h3>
<p>Both trips start at Kyoto Station, and many people come from Osaka. Each Pocket Guide has the exits, the platforms, lockers and help on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p>""" + "\n".join(_PG % (k, n) for k, n in (("kyoto", "Kyoto Station Pocket Guide"), ("osaka", "Shin-Osaka and Osaka Pocket Guide"))) + """</p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""").replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 5 December 2026 against Fushimi Inari Taisha, the Kyoto City Tourism Association, Kyoto City, JR West&rsquo;s December 2026 timetables, Keihan, Hankyu, Keifuku, Tenryu-ji, the Sagano Scenic Railway, the Hozugawa River Boat, the Monkey Park, the temples named above, the Japan Meteorological Agency and the National Astronomical Observatory of Japan. The example day and &ldquo;leave Arashiyama by about 22:30&rdquo; are our own reading of those hours and timetables. There are no prices on this page. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>5 Dec 2026:</strong> first version.</li>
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
    + _card("Kyoto Station Guide", "The exits, the platforms for Inari and Arashiyama, lockers and help.", "/blog/kyoto-station-guide", "Station Guide")
    + _card("Kyoto Travel Guide", "The main sights, getting around, food and day trips.", "/blog/kyoto-travel-guide", "Travel Guide")
    + _card("Nara Day Trip", "Todai-ji, the deer and the trains from Kyoto and Osaka.", "/blog/nara-day-trip", "Day Trip")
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




GYG_Q = "fushimi inari arashiyama"   # widget results checked 5 Dec 2026: Fushimi Inari and Arashiyama tours in Kyoto ("fushimi inari" alone showed Inari, Finland)
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Fushimi Inari and Arashiyama tours")
           .replace("__BLURB__", "Guided walks and day tours, as listed by our partner. Check what is included, the meeting point and the cancellation terms before you book.")
           .replace("__MORE__", "See more Fushimi Inari and Arashiyama tours")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w140's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Fushimi Inari tours", "fushimi inari kyoto"),        # checked 5 Dec 2026: Fushimi Inari tours in Kyoto
             ("Arashiyama bamboo grove tours", "kyoto arashiyama bamboo")]   # checked 5 Dec 2026: Arashiyama bamboo grove tours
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
    '<p>Fushimi Inari&rsquo;s tunnels of red torii and the Arashiyama Bamboo Grove are Kyoto&rsquo;s two best-known sights, '
    'on opposite sides of the city but each a short JR ride from Kyoto Station. '
    'This guide puts the official answers in one place: the walk up Mt Inari, the trains between the two, the last trains back, '
    'what runs this winter, and the rules each place asks you to keep.</p>',
    toc_html,
    QUICK,
    INARI,
    INARI_TIPS,
    TRAINS,
    ARASHIYAMA,
    GYG_BOX,
    GYG_PICKS_ROW,
    MONKEYS,
    SAGANO,
    ROMANTIC,
    BOAT,
    LAST,
    PASSES,
    LUGGAGE,
    WEATHER,
    EXAMPLE,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>One more day in Kyoto?</strong> Our <a href="/blog/nara-day-trip">Nara day trip</a> is 45 minutes away by JR Rapid, '
    'and our <a href="/japan">Japan hub</a> has the rest of Japan.\n</div>',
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "inari-bamboo", 5 Dec 2026)
    __import__("hero_scene").scene("inari-bamboo"),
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
if "data-ps-placement=\"pickups-japan\"" in page or re.search(r'"airalo-japan(?:-\d+gb)?"', page):
    die("placement id rename failed")

# GA4 click names for the Sakura and Japan Bullet Train partner links (idempotent)
for _dom, _nm in (("p.sakuramobile.jp", "Sakura_Mobile"), ("japan-bullettrain.com", "Japan_Bullet_Train"), ("klook.tpo.lu", "Klook")):
    if "'%s'" % _dom not in page:
        page = page.replace("'klook.tpx.li': 'Klook',", "'%s': '%s',\n        'klook.tpx.li': 'Klook'," % (_dom, _nm), 1)
    if "'%s'" % _dom not in page:
        die("could not add %s to the affiliate click map" % _dom)




_vis = re.sub(r"<script[^>]*>.*?</script>", "", BODY, flags=re.S)
_vis = re.sub(r"<style[^>]*>.*?</style>", "", _vis, flags=re.S)
for _bad in ("Shinjuku Gyoen", "Hirosaki", "Chureito", "Himeji Station", "Snow Festival"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the Fushimi Inari article: %r" % _bad)
# no prices in our own words (owner's rule): none at all on this page
if "ps-fare" in _vis:
    die("a fare span on the Fushimi Inari page")
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text)
if _yen:
    die("a price in the body copy: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the note's facts: said, not guessed
for _need in ("about 4 km", "233 m", "around 10,000", "no closing time", "8:30 to 16:30", "5 minutes", "11 minutes",
              "platforms 31 to 33", "about 400 m", "8:30 to 17:00", "29 December 2026", "1 March 2027", "1 February 2027",
              "5 January to 9 March 2027", "No heating", "23:22", "23:29", "about 22:30", "23:17", "23:51", "0:04",
              "120 steps", "2 m away", "Minami 5", "Kameyama Park", "ended with the 2021 edition", "16:45", "8:00 to 20:00",
              "cannot be used"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# not verified or prices kept off the page (fushimi-arashiyama-sources.md "Prices" and "Not verified")
for _w in ("6,000", "880", "620", "800 yen", "1,300", "1,100", "250 yen", "Okochi Sanso is open", "Hogon-in", "lit at night",
           "toilets on the mountain", "30 minutes to the summit", "Hatsuuma 2027 is", "lockers at JR", "heated boat",
           "must-see", "iconic", "hidden gem"):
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
for _p in ("kyoto-pocket.html", "osaka-pocket.html", "japan.html", "japan-budget.html",
           "blog/kyoto-station-guide.html", "blog/kyoto-travel-guide.html", "blog/nara-day-trip.html",
           "blog/japan-itinerary-10-14-days.html", "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/japan-cherry-blossoms-2027" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the cherry blossom card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Fushimi Inari and Arashiyama: title card with a red torii and bamboo" width="680" height="340" loading="lazy">\n'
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
    """A dark title card in the style of the other route cards: the name, a red torii and bamboo."""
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
    c0, c1 = (15, 15, 35), (44, 62, 112)
    for y in range(H * S):
        for x in range(W * S):
            t_ = min(1.0, max(0.0, (x / (W * S)) * 0.35 + (y / (H * S)) * 0.65))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t_) for i in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    d.text((44 * S, 62 * S), "Fushimi Inari", font=ImageFont.truetype(fb, 40 * S), fill=(255, 255, 255))
    d.text((44 * S, 114 * S), "& Arashiyama", font=ImageFont.truetype(fb, 36 * S), fill=(255, 255, 255))
    d.text((46 * S, 178 * S), "In one day from Kyoto", font=ImageFont.truetype(fb, 22 * S), fill=(255, 214, 190))
    d.text((46 * S, 220 * S), "Torii, bamboo, trains, winter", font=ImageFont.truetype(fr, 19 * S), fill=(230, 214, 205))

    for x, w in ((450, 10), (478, 7), (640, 9), (662, 12)):                                                             # bamboo
        d.rectangle(((x * S, 0), ((x + w) * S, 340 * S)), fill=(70, 120, 80))
        for y in range(30, 340, 60):
            d.rectangle(((x * S, y * S), ((x + w) * S, (y + 3) * S)), fill=(40, 70, 48))
    d.rectangle((500 * S, 110 * S, 514 * S, 330 * S), fill=(216, 72, 42))                                         # torii
    d.rectangle((604 * S, 110 * S, 618 * S, 330 * S), fill=(216, 72, 42))
    d.rectangle((488 * S, 128 * S, 630 * S, 138 * S), fill=(196, 62, 34))
    d.rectangle((480 * S, 100 * S, 638 * S, 112 * S), fill=(226, 85, 42))
    d.polygon(((470 * S, 98 * S), (648 * S, 98 * S), (640 * S, 86 * S), (478 * S, 86 * S)), fill=(35, 26, 34))
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-inari-link): a sentence at the end of the Kyoto Station guide's Arashiyama line and one at the
#      end of the Kyoto travel guide's "Quick trains" line. Checked before anything is written.
LINK_A = '<a href="/blog/fushimi-inari-arashiyama?src=%s" style="color:#00C9A7;text-decoration:underline;">%s</a>'
_KST = "JR West's map gives 9 to 10 minutes to Emmachi on the same line.</li>"
_KTG = "Saga-Arashiyama is about 11 minutes by Rapid on the JR Sagano Line. Nara is about 35 to 45 minutes.</li>"
LINKS = [
    ("kyoto-station-guide.html", _KST,
     _KST[:-5] + ' <span class="ps-inari-link">For both in one day, see our ' + LINK_A % ("kyoto_station", "Fushimi Inari and Arashiyama guide") + ".</span></li>"),
    ("kyoto-travel-guide.html", _KTG,
     _KTG[:-5] + ' <span class="ps-inari-link">Our ' + LINK_A % ("kyoto_guide", "Fushimi Inari and Arashiyama guide") + " has the trains between them and the last trains back.</span></li>"),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-inari-link" in _txt:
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
    changed.append(_f + " (link to the Fushimi Inari and Arashiyama article)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
