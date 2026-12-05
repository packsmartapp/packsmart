#!/usr/bin/env python3
"""
w159: new page /blog/otaru-day-trip (5 Dec 2026, owner's go-ahead: "yes, start with Otaru from Sapporo"). The port
town west of Sapporo as a day trip, this winter and spring: the Rapid Airport and the highway bus from Sapporo (and
straight from New Chitose Airport), the last trains back, what to do when snow stops the trains, Otaru Station or
Minami-Otaru, lockers and the tourist information centres, the Otaru Canal (its history, the 63 gas lamps and the
lighting hours, the Blue Canal and the Candle Night), the free night walking tour, the canal cruise in winter,
Sakaimachi-dori and the steam clock, the old Temiya Line and the Otaru Museum, Otaru City's and JR's rules on tracks
and level crossings, the Otaru Snow Light Path 6-13 Feb 2027, the Tenguyama Ropeway and ski area, the aquarium's
winter season, Yoichi and the Nikka distillery, snow and ice, weather, sunset and an example day. An article without its
own Pocket Guide: it points to the Sapporo Station and New Chitose Airport Pocket Guides. Built from the Asakusa
generator (w158): same template, helpers, TOC tiles, FAQ, related posts and the one Sources list. Official sources are
NAMED, never linked (D59).

Run from the repo root:  python3 tools/w159_otaru_page.py   (right after w158 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (a hub card after the Snow Festival card under Sapporo
Station), w75 (Packy, topic "sapporo", starters "otaru"), w76, w77, w79, w87, w92, w137, w97 and w72 (see CLAUDE.md). A
card on /blog and a sitemap entry (this script). Links in (marker ps-otaru-link, idempotent): a sentence after the
Sapporo Station guide's "Sapporo is a good base" line and one at the end of the Snow Festival article's Otaru Snow
Light Path line.

Facts: ONLY from docs/research/otaru-sources.md (read 5 Dec 2026: Otaru City, the Otaru Tourism Association, the Otaru
Snow Light Path's own site, JR Hokkaido (its station timetables for 5 and 6 Dec 2026, the airport-train page, station
data, the disruption page and the keep-off-tracks notice), Hokkaido Chuo Bus, the Otaru Tenguyama Ropeway, Otaru Canal
Cruise, Otaru Aquarium, Otaru Orgel Do, NIKKA WHISKY, JNTO, the JMA (Otaru 47411) and NAOJ (Sapporo)) and the sections
it points to (sapporo-daytrips-sources.md, sapporo-sources.md, snow-festival-sources.md). The note's "Not verified" list
is obeyed: no JR fare, no sea-view side of the train, the last trains said as checked for 5 and 6 Dec 2026 with "check
on the day", no highway bus winter times, no Snow Light Path 2027 hours and no Asarigawa Onsen as a 2027 venue, no Nikka
tour times or fee, no aquarium spring reopening date, no public toilet list. Body copy carries no prices (the cruise,
ropeway, museum, aquarium and the reserved seat are "a fee" or "an extra charge"; Packy only). Partner names never
appear in our own words (D47).

Partner blocks (no Klook, no Booking.com, no transfer box, no car rental, no luggage storage): a tours box with a search
for "otaru walking tour" (placement gyg-otaru-day-trip, cmp ps-otaru-day-trip; the widget's results checked 5 Dec 2026:
Otaru day and night walking tours; "otaru" and "otaru canal" alone showed a Sapporo ski trip and a private charter)
after the canal cruise section, and a row of two targeted searches under it (placement gyg-otaru-day-trip-picks, cmp -1
and -2; checked: "otaru yoichi" Otaru and Yoichi tours, "otaru sapporo day trip" Otaru day trips); the eSIM tiles copied
from the Japan guide (placement airalo-otaru-day-trip) before "Plan the trip". SafetyWing from w64.

Hero: the canal on a snowy night, stone warehouses with snowy roofs, gas lamps and their reflections, floating candle
lanterns, falling snow, no people (tools/hero_scene.py, kind "otaru-canal"). The blog card image
public/images/otaru-day-trip-card-680.webp is drawn here with Pillow (title, a snowy warehouse and a gas lamp); an
existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/otaru-day-trip.html from the site template plus new body content.
  2. Makes public/images/otaru-day-trip-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Asakusa and Senso-ji card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the links (marker ps-otaru-link) in the Sapporo Station guide and the Snow Festival article.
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
SLUG = "otaru-day-trip"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-05"
READ_MIN = 12   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_otaru"   # ?src= on our own links from this page

TITLE = "Otaru Day Trip from Sapporo: Trains, the Canal and Winter Tips | PackSmart Blog"
H1 = "Otaru Day Trip from Sapporo"
DESC = ("Otaru from Sapporo in winter: the trains and the last train back, the canal's gas lamps and cruise, the Snow Light "
        "Path 2027, Tenguyama and Yoichi.")
KEYWORDS = ("Otaru day trip, Sapporo to Otaru, Otaru canal, Otaru last train to Sapporo, Otaru canal cruise winter, Otaru "
            "Snow Light Path 2027, Tenguyama Ropeway, Otaru Aquarium winter, Minami-Otaru, Nikka Yoichi distillery")
CARD_IMG = "otaru-day-trip-card-680.webp"
CARD_TEXT = ("The port town 35 minutes from Sapporo: the trains and the last train back, the canal at night, the cruise "
             "in winter and the Snow Light Path 2027.")

if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 5 December 2026; the URLs are in
#      docs/research/snow-festival-sources.md.
CHECKED = "Checked 5 December 2026."
SRC = {
    "jr": "JR Hokkaido: the station timetables for Sapporo, Otaru, Minami-Otaru, Yoichi and New Chitose Airport (5 and 6 December 2026), the Rapid Airport page, the station data, the disruption page and the Kitaca page",
    "bus": "Hokkaido Chuo Bus: the Highway Otaru bus route pages, the New Chitose Airport to Otaru bus page and the winter timetable change from 11 December 2026",
    "city": "Otaru City: the Otaru Canal and night lighting pages, the Otaru Museum pages and the visitor notices",
    "ota": "Otaru Tourism Association: the access, winter events, basics, useful-information and emergency pages, and its pages for the tourist information centres, the old Temiya Line and the shops of Sakaimachi",
    "yukiakari": "Otaru Snow Light Path: its own site",
    "cruise": "Otaru Canal Cruise: about, timetables for December 2026 to February 2027, and the FAQ",
    "orgel": "Otaru Orgel Do: the shop list, the steam clock page and its New Year notice",
    "tengu": "Otaru Tenguyama Ropeway: the winter notice of 28 November 2026, hours, access and the winter ski area",
    "aquarium": "Otaru Aquarium: hours, access and the winter penguin walk",
    "nikka": "NIKKA WHISKY: the Hokkaido Yoichi Distillery pages (about, visiting, access, FAQ)",
    "jnto": "JNTO: the Otaru page",
    "jma": "Japan Meteorological Agency (Otaru climate normals, 1991-2020) and the National Astronomical Observatory of Japan (sunrise and sunset in Sapporo)",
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
    ("How long is the train from Sapporo to Otaru?",
     "The Rapid Airport takes about 32 to 46 minutes, with no change and no booking; local trains take longer. The "
     "Highway Otaru bus takes about 1 hour from Sapporo Station to Otaru Station."),
    ("What time is the last train from Otaru back to Sapporo?",
     "On JR Hokkaido's timetable for 5 and 6 December 2026, the last Rapid Airport left Otaru at 19:56 and the last "
     "local train at 23:08, reaching Sapporo at 23:59. JR shows the timetable for today and tomorrow only, so check on "
     "the day."),
    ("Should I get off at Otaru Station or Minami-Otaru?",
     "Otaru Station for the canal, about 8 minutes on foot. Minami-Otaru for Sakaimachi-dori, the music box shop and "
     "the steam clock, about 7 minutes. Every Rapid Airport stops at both, 4 minutes apart."),
    ("When are the gas lamps on the Otaru Canal lit?",
     "Every day, the 63 gas lamps on the canal walk are lit from sunset to midnight, and the warehouses from sunset to "
     "22:30, Otaru City says. Sunset in nearby Sapporo is around 16:00 in December."),
    ("Does the Otaru canal cruise run in winter?",
     "Yes. From December to March the boats have a cover and seat heaters, but it is still very cold. Day and night "
     "cruises run about every 30 minutes; there are none on 31 December and 1 January."),
    ("When is the Otaru Snow Light Path 2027?",
     "6 to 13 February 2027, with the canal, the old Temiya Line, Otaru Art Base and Otaru Port Square as the main "
     "venues. The 2027 hours were not published on 5 December 2026."),
    ("Can I visit the Nikka distillery in Yoichi?",
     "Yes, about 25 minutes beyond Otaru by local train. The guided tour must be booked and is in Japanese only; a "
     "visit without booking takes in the museum and shop, last entry 15:30. It is closed from 23 December to "
     "7 January and on the third Wednesday of each month."),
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
    "about": [{"@type": "Place", "name": "Otaru"}, {"@type": "Place", "name": "Otaru Canal"},
              {"@type": "Place", "name": "Sapporo"}, {"@type": "Place", "name": "Hokkaido"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Otaru day trip", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer"),
    ("getting-there", "Getting there from Sapporo and the airport"),
    ("last-trains", "The last trains back to Sapporo"),
    ("snow", "If snow stops the trains"),
    ("stations", "Otaru Station or Minami-Otaru"),
    ("canal", "The Otaru Canal and its lamps"),
    ("cruise", "The canal cruise in winter"),
    ("sakaimachi", "Sakaimachi-dori and the steam clock"),
    ("temiya", "The old Temiya Line and the museum"),
    ("manners", "What Otaru asks of visitors"),
    ("snow-light", "Otaru Snow Light Path 2027"),
    ("tenguyama", "Tenguyama: ropeway and skiing"),
    ("aquarium", "Otaru Aquarium in winter"),
    ("yoichi", "On to Yoichi and the Nikka distillery"),
    ("info", "Tourist information, lockers and toilets"),
    ("winter-wear", "Snow, ice and what to wear"),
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
    "quick": "Quick answer", "getting-there": "Getting there", "last-trains": "Last trains", "snow": "Snow delays",
    "stations": "Which station", "canal": "Canal", "cruise": "Cruise", "sakaimachi": "Sakaimachi",
    "temiya": "Temiya Line", "manners": "Rules", "snow-light": "Snow Light Path", "tenguyama": "Tenguyama",
    "aquarium": "Aquarium", "yoichi": "Yoichi", "info": "Info, lockers", "winter-wear": "Snow, ice",
    "weather": "Weather", "example-day": "Example day", "help": "Help", "plan": "Plan",
    "save-offline": "Pocket Guides", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "In five lines"),
    ("getting-there", "&#128646;", "Getting there", "Train or bus"),
    ("last-trains", "&#127769;", "Last trains", "Back to Sapporo"),
    ("canal", "&#127774;", "Canal", "Gas lamps"),
    ("cruise", "&#128674;", "Cruise", "In winter"),
    ("snow-light", "&#128367;&#65039;", "Snow Light Path", "6 to 13 Feb"),
    ("tenguyama", "&#128673;", "Tenguyama", "Ropeway, skiing"),
    ("yoichi", "&#129347;", "Yoichi", "Nikka distillery"),
    ("example-day", "&#128506;&#65039;", "Example day", "In order"),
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
<h2>Quick answer: Otaru from Sapporo</h2>
<ul>
<li><strong>Getting there:</strong> the JR Rapid Airport, about 32 to 46 minutes from Sapporo with no booking, or the Highway Otaru bus, about 1 hour. IC cards work on both.</li>
<li><strong>Which station:</strong> Otaru for the canal (8 minutes on foot), Minami-Otaru for Sakaimachi-dori (7 minutes).</li>
<li><strong>The canal at night:</strong> 63 gas lamps lit from sunset to midnight, the warehouses to 22:30; in December the sun sets around 16:00.</li>
<li><strong>This winter:</strong> covered canal cruises with seat heaters, the aquarium&rsquo;s winter season from 12 December 2026, and the Snow Light Path from 6 to 13 February 2027.</li>
<li><strong>Last trains:</strong> on 5 and 6 December 2026 the last Rapid Airport left Otaru at 19:56 and the last local at 23:08. Check on the day.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From JR Hokkaido, Otaru City, the Otaru Tourism Association and the operators&rsquo; own pages, checked 5 Dec 2026.</p>
</div>"""

GETTING = """<h2 id="getting-there">Getting there from Sapporo and the airport</h2>
<h3>By train from Sapporo</h3>
<ul>
<li><strong>The Rapid Airport:</strong> about 32 to 46 minutes, stopping in Otaru at Otaruchikko, Minami-Otaru and Otaru. On JR&rsquo;s timetable for 5 and 6 December 2026 (a weekend) they leave Sapporo every 30 minutes from 9:10 to 16:30 (the Special Rapid at :30 is the faster one), then less often until 22:53.</li>
<li><strong>Local trains:</strong> from 6:28 to 23:50, slower. Trains for &ldquo;Teine&rdquo; or &ldquo;Hoshimi&rdquo; do not reach Otaru.</li>
<li><strong>Seats:</strong> no booking needed. Car 4 is the reserved u-Seat, for an extra charge; the other five cars are unreserved.</li>
<li><strong>IC cards</strong> (Suica, PASMO, ICOCA, Kitaca and the rest) work between New Chitose Airport, Sapporo and Otaru, but not beyond Otaru.</li>
</ul>
<h3>By bus from Sapporo</h3>
<ul>
<li><strong>The Highway Otaru bus</strong> runs from Sapporo Station to Otaru Station in about 1 hour, by day every 5 to 10 minutes, the operator says. Pay when you get off; IC cards work. Large bags go in the hold.</li>
<li><strong>From 11 December 2026</strong> the winter timetable has fewer buses on the Boyodai route; we could not read the new times yet.</li>
</ul>
<h3>Straight from New Chitose Airport</h3>
<ul>
<li><strong>Train:</strong> some Rapid Airport trains run through to Otaru, 74 to 94 minutes; on 5 and 6 December 2026 the last left the airport at 22:05. Otherwise change at Sapporo.</li>
<li><strong>Bus:</strong> a direct bus to Otaru Station and the hotels by the canal, about 90 minutes, no booking.</li>
</ul>
""" + sources(["jr", "ota", "bus", "jnto"])

LAST = """<h2 id="last-trains">The last trains back to Sapporo</h2>
<p>From JR Hokkaido&rsquo;s station timetable for Saturday 5 and Sunday 6 December 2026. JR shows only today&rsquo;s and tomorrow&rsquo;s timetable, so check the times on the day, especially over New Year.</p>
<ul>
<li><strong>Last Rapid Airport:</strong> Otaru 19:56, Sapporo 20:47.</li>
<li><strong>Then local trains only:</strong> 20:22, 20:38, 20:57, 21:16, 21:37, 21:59, 22:31 and the last at 23:08, which reaches Sapporo at 23:59.</li>
<li><strong>From Minami-Otaru</strong> each train leaves 3 minutes later.</li>
</ul>
""" + sources(["jr"])

SNOW = """<h2 id="snow">If snow stops the trains</h2>
<ul>
<li><strong>In the station:</strong> watch the boards and announcements; JR says some boards are in Japanese only, so use a translation app.</li>
<li><strong>Other ways:</strong> JR lists a bus between Sapporo and Otaru (about 60 to 80 minutes) and a taxi (about 40 to 60 minutes), but warns that buses may be very crowded when trains are cancelled, and may be slow or stop in bad weather.</li>
<li><strong>Tickets:</strong> paper tickets for a cancelled trip are refunded in full, and the station can give you a certificate.</li>
<li><strong>Before you go:</strong> the Otaru Tourism Association points to Hokkaido&rsquo;s travel safety site for transport, road and weather news, in Japanese and English.</li>
</ul>
""" + sources(["jr", "ota"])

STATIONS = """<h2 id="stations">Otaru Station or Minami-Otaru</h2>
<ul>
<li><strong>Otaru Station for the canal:</strong> about 8 minutes on foot, Otaru City says; the cruise operator says walk straight towards the port, about 10 minutes, to Chuo-bashi bridge. Asakusa-bashi, the viewpoint with a tourist information centre, is about 15 minutes.</li>
<li><strong>Minami-Otaru for Sakaimachi:</strong> about 7 minutes to the Sakaimachi-dori information centre and the Merchen crossroads.</li>
<li><strong>Our suggestion:</strong> arrive at one, walk the canal and Sakaimachi, and leave from the other. Every Rapid Airport stops at both, 4 minutes apart.</li>
<li><strong>Ticket offices:</strong> Otaru 7:00 to 19:00, Minami-Otaru 7:00 to 18:00. Both stations have coin lockers.</li>
</ul>
""" + sources(["city", "cruise", "ota", "jr"])

CANAL = """<h2 id="canal">The Otaru Canal and its lamps</h2>
<ul>
<li><strong>What it is:</strong> finished in 1923 by filling in the shore, not by digging, which is why it curves. Ships anchored offshore and barges brought the goods to the warehouses. In 1986, after more than ten years of argument, part was filled in and the walkway of today was laid out. It is 1,140 m long, and the stone warehouses along it are used as restaurants and shops.</li>
<li><strong>Lights, every day:</strong> the 63 gas lamps on the walkway from sunset to midnight; the warehouses from sunset to 22:30; the historic bank buildings until 22:30. Two buildings may stay dark in the snow season because of snow falling from their roofs.</li>
<li><strong>Blue Canal:</strong> blue lighting from Asakusa-bashi to Chuo-bashi, sunset to 22:30, until 31 January 2027.</li>
<li><strong>Canal Candle Night, 18 to 27 December 2026:</strong> oil lanterns by the canal at Otaru Port Square, about 10 minutes from the station, lit 16:00 to 20:00, with a candle market; details were still being prepared.</li>
<li><strong>Free night walk:</strong> the volunteer guides of Otaru lead a free walk of about 1 hour on Saturdays 5, 12 and 19 December 2026 and 9, 16 and 23 January 2027. Sign up on the day from 16:00 at the Otaru International Information Center; the first 20 people; cancelled in stormy weather. The language is not stated.</li>
</ul>
""" + sources(["city", "ota", "jnto"])

CRUISE = """<h2 id="cruise">The canal cruise in winter</h2>
<ul>
<li><strong>What:</strong> about 40 minutes round the canal and the port from Chuo-bashi, where the ticket office is. The captain speaks Japanese; free earphones give an audio guide in English, Chinese and Korean.</li>
<li><strong>Winter:</strong> from December to March the boats have a cover and seat heaters, but it is very cold: wear a down jacket or coat, a scarf and gloves. No cruises on 31 December and 1 January.</li>
<li><strong>Times:</strong> day cruises about every 30 minutes from 10:00, and night cruises from about 16:00 to 18:00 in December and January (16:30 in January). During the Snow Light Path, night cruises run until 20:00 and the route avoids the stretch from Asakusa-bashi to Chuo-bashi.</li>
<li><strong>Booking:</strong> recommended for weekends, holidays, night cruises and groups. Web sales close 1 hour before; be there 15 minutes before. No refund for your own change of plans.</li>
<li><strong>Dusk is popular:</strong> the last day cruise or the first night cruise, the operator says; the harbour faces east, so there is no sunset over the water.</li>
<li><strong>Good to know:</strong> no toilet on board and no bag storage (use the lockers at the International Information Center, 1 minute away); about 10 steps down to the boat, so wheelchairs cannot be wheeled aboard. The operator warns of services with similar names.</li>
</ul>
""" + sources(["cruise"])

SAKAI = """<h2 id="sakaimachi">Sakaimachi-dori and the steam clock</h2>
<ul>
<li><strong>Sakaimachi-dori:</strong> the shopping street about 7 minutes from Minami-Otaru, with free Wi-Fi along about 1,200 m of it and Ironai-odori.</li>
<li><strong>The steam clock</strong> at the Merchen crossroads, in front of the Otaru Orgel Do music box shop: 5.5 m of bronze, made by the maker of the Gastown clock in Vancouver and set up in 1994. Steam sounds its five whistles every 15 minutes.</li>
<li><strong>Otaru Orgel Do (main hall):</strong> one of Japan&rsquo;s largest music box shops, in a building from 1915; 9:00 to 18:00 (upper floors to 17:45); on 31 December 9:00 to 17:00 and on 1 January 10:00 to 16:00.</li>
<li><strong>Glass and sweets:</strong> the Otaru Tourism Association lists Kitaichi Glass (Japanese and Western glass and stained glass) and LeTAO&rsquo;s main shop opposite the music box shop, both 9:00 to 18:00.</li>
</ul>
""" + sources(["ota", "orgel"])

TEMIYA = """<h2 id="temiya">The old Temiya Line and the museum</h2>
<ul>
<li><strong>The old Temiya Line:</strong> part of Hokkaido&rsquo;s first railway, opened from Temiya to Sapporo in 1880 to carry coal to the port; passenger trains ended in 1962 and the line closed in 1985. About 1,600 m is now a walking path to the Otaru Museum, open all year, about 15 minutes from Otaru Station. The tourism association says you may stand on these old rails for pictures; live JR tracks are another matter (below).</li>
<li><strong>Otaru Museum:</strong> two buildings, the main building at Temiya (railway history and about 50 railway vehicles) and the Canal Museum in the old Otaru Warehouse (Otaru&rsquo;s history). Both 9:30 to 17:00, last entry 16:30; the main building is closed on Tuesdays; both close from 29 December to 3 January. In winter part of the outdoor yard is closed and the Temiya entrance is shut (use the main entrance). A fee.</li>
<li><strong>Getting there:</strong> the Canal Museum is about 10 minutes on foot from Otaru Station. For the main building, take the bus for the aquarium via Takashima (route 10) from stop 3 at the Otaru Station bus terminal, about 9 minutes, then walk about 3 minutes; the Akaiwa route does not pass it. On foot along the North Canal the two buildings are about 20 minutes apart.</li>
</ul>
""" + sources(["ota", "city"])

MANNERS = """<h2 id="manners">What Otaru asks of visitors</h2>
<ul>
<li><strong>Otaru City and the police:</strong> staying on railway tracks, going onto private property, parking where it is not allowed, littering, and blocking traffic to take pictures on the road are crimes that can bring a fine or prison. The city made its posters because crowds and bad manners have disrupted residents&rsquo; lives.</li>
<li><strong>JR Hokkaido:</strong> &ldquo;Keep off tracks&rdquo;, even from level crossings or where there is no fence, and do not stop on level crossings to take pictures. Trains cannot stop suddenly.</li>
<li><strong>On trains and buses:</strong> queue, keep your voice down and make no phone calls; smoke only where there are ashtrays.</li>
</ul>
""" + sources(["city", "jr", "ota"])

SNOWLIGHT = """<h2 id="snow-light">Otaru Snow Light Path 2027</h2>
<ul>
<li><strong>When:</strong> 6 to 13 February 2027, the Otaru Tourism Association says. It overlaps the end of the Sapporo Snow Festival.</li>
<li><strong>Where:</strong> the main venues are the canal, the old Temiya Line, Otaru Art Base and Otaru Port Square (with a &ldquo;World Soups&rdquo; food fair and a big slide).</li>
<li><strong>What:</strong> hand-made by the people of Otaru since 1999, with some 120,000 simple candles over the week and over 2,000 volunteers: candles in old glass fishing floats on the canal and along the snowy old railway.</li>
<li><strong>Hours:</strong> not published for 2027 on 5 December 2026; the event&rsquo;s own site still showed 2026. Check before you go.</li>
<li><strong>Getting back:</strong> plan your train back to Sapporo before you set out (see the last trains above).</li>
</ul>
""" + sources(["ota", "yukiakari"])

TENGU = """<h2 id="tenguyama">Tenguyama: ropeway and skiing</h2>
<ul>
<li><strong>The ropeway:</strong> winter season 28 November 2026 to 28 March 2027, 9:00 to 20:00 (last up 19:48), every 12 minutes. Shorter hours on 31 December and 1 to 3 January. It can stop without notice in strong wind or a snowstorm. The operator calls the view one of Hokkaido&rsquo;s three great night views. A fee.</li>
<li><strong>Getting there:</strong> bus route 9 from stop 4 at the Otaru Station bus terminal, about 20 minutes, 2 or 3 an hour; more direct buses from 11 December 2026.</li>
<li><strong>Skiing:</strong> 19 December 2026 to 22 March 2027, 9:00 to 15:00 in December and 9:00 to 16:00 from January (weekends and holidays only in March), no night skiing. Mostly intermediate and advanced runs, a beginners&rsquo; area at the base, rental at the snow school.</li>
</ul>
""" + sources(["tengu", "bus", "jnto"])

AQUARIUM = """<h2 id="aquarium">Otaru Aquarium in winter</h2>
<ul>
<li><strong>Winter season:</strong> 12 December 2026 to 23 February 2027, 10:00 to 16:00 (last entry 15:30); closed until 11 December. The outdoor sea-mammal park and the amusement park are closed in winter. The spring reopening date was not published yet.</li>
<li><strong>Penguins&rsquo; walk in the snow:</strong> gentoo penguins walk on the snow, in the winter season only; times on the day.</li>
<li><strong>Getting there:</strong> bus from stop 3 at the Otaru Station bus terminal (routes 10 and 11), with more direct buses from 11 December 2026.</li>
</ul>
""" + sources(["aquarium", "bus"])

YOICHI = """<h2 id="yoichi">On to Yoichi and the Nikka distillery</h2>
<ul>
<li><strong>Train:</strong> JR local trains from Otaru, about 23 to 27 minutes, but not many: on 5 and 6 December 2026 they left Otaru at 9:36, 10:59, 12:24, 13:49 and 14:49, and back from Yoichi at 10:23, 12:37, 13:43, 15:02 and 16:01 (with a gap from 10:23 to 12:37).</li>
<li><strong>Tickets:</strong> IC cards do not work beyond Otaru: buy a ticket at the station before you board.</li>
<li><strong>The distillery:</strong> Nikka&rsquo;s first, founded in 1934, still distilling over direct coal fire; about 5 minutes on foot from Yoichi Station.</li>
<li><strong>Visiting:</strong> the guided tour must be booked and is in Japanese only. Without booking you can see the museum and the shop, last entry 15:30, in groups of up to 9. Closed from 23 December to 7 January and on the third Wednesday of each month. The drinking age in Japan is 20.</li>
</ul>
""" + sources(["jr", "nikka"])

INFO = """<h2 id="info">Tourist information, lockers and toilets</h2>
<ul>
<li><strong>Otaru Station Tourist Information Center:</strong> right after the ticket gates, next to the ticket office; 9:00 to 18:00, English.</li>
<li><strong>Otaru International Information Center:</strong> 2 minutes from the canal, 9:00 to 20:00, English, Chinese and Korean (depending on staff); coin lockers, a currency exchange machine, accessible toilets, and a nursing room; wheelchair and pushchair loans.</li>
<li><strong>Otaru Canal Tourist Information Center</strong> at Asakusa-bashi and <strong>Sakaimachi-dori Tourist Information Center:</strong> both 9:00 to 18:00; Sakaimachi has a paid left-luggage service and free umbrellas. Its wheelchair ramp cannot be used in winter because of snow.</li>
<li><strong>Night Information:</strong> 17:00 to 22:00 at the Otaru Yatai-mura Renga Yokocho, 9 minutes from the station; staff suggest and book places for dinner and drinks.</li>
<li><strong>Toilets:</strong> we found no official list of public toilets; use the stations and information centres. Hours change with the season and events.</li>
</ul>
""" + sources(["ota", "jr", "cruise"])

WEAR = """<h2 id="winter-wear">Snow, ice and what to wear</h2>
<ul>
<li><strong>A town of slopes:</strong> snow stays on the ground from mid-December, steps form between road and pavement, and icicles hang from the eaves, the tourism association says. In April snow and puddles still make the streets slippery.</li>
<li><strong>Wear:</strong> a winter coat or down jacket, layers, a scarf, gloves and a hat that covers your ears. Shoes with thick, deeply grooved soles; with ordinary shoes, buy slip-on grips, sold at convenience stores and station kiosks.</li>
</ul>
""" + sources(["ota"])

WEATHER = """<h2 id="weather">Weather and daylight</h2>
<ul>
<li><strong>Otaru</strong> (Japan Meteorological Agency normals, 1991 to 2020): December highs of 1.6&deg;C and lows of &minus;3.8&deg;C; January &minus;0.5&deg;C and &minus;5.8&deg;C; February 0.2&deg;C and &minus;5.7&deg;C; March 4.1&deg;C and &minus;2.4&deg;C; April 10.9&deg;C and 2.6&deg;C. Snow falls on most days from December to February, and the snow is usually deepest in February, about 117 cm.</li>
<li><strong>Sunset in Sapporo</strong> (Otaru is a minute or two later): 16:01 on 1 December 2026, 16:10 on 1 January 2027, 16:46 on 1 February, 17:23 on 1 March and 18:00 on 1 April.</li>
</ul>
""" + sources(["jma"])

EXAMPLE = """<h2 id="example-day">An example day</h2>
<p>Our own suggestion for a winter day, built from the hours and times above.</p>
<ol>
<li><strong>Morning:</strong> the Rapid Airport from Sapporo to Minami-Otaru, then Sakaimachi-dori and the steam clock.</li>
<li><strong>Late morning:</strong> walk on to the canal, and the old Temiya Line or the Canal Museum.</li>
<li><strong>Afternoon:</strong> Tenguyama by bus, or the aquarium from 12 December; or Yoichi by local train (check the times both ways first).</li>
<li><strong>Dusk:</strong> back at the canal as the gas lamps come on, around 16:00 in December, with a cruise at dusk if you booked one.</li>
<li><strong>Evening:</strong> dinner, then a Rapid Airport back by 19:56 or a local train later.</li>
</ol>
"""

HELP = """<h2 id="help">Help on the spot</h2>
<ul>
<li><strong>Emergencies:</strong> police <a href="tel:110">110</a>; fire and ambulance <a href="tel:119">119</a>. The Japan Visitor Hotline, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day in English, Chinese and Korean.</li>
<li><strong>Otaru night emergency clinic:</strong> <a href="tel:+81134224618">0134-22-4618</a>, 18:00 to 7:00 (to 9:00 on Sunday and holiday mornings).</li>
<li><strong>Otaru Station Tourist Information Center:</strong> <a href="tel:+81134291333">0134-29-1333</a>. <strong>Otaru International Information Center:</strong> <a href="tel:+81134331661">0134-33-1661</a>. <strong>JR Hokkaido information:</strong> <a href="tel:+81112227111">011-222-7111</a>.</li>
</ul>
"""

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Our <a href="/blog/sapporo-station-guide?src=__SRCQ__">Sapporo Station guide</a> has the platforms and the other day trips, and our <a href="/blog/new-chitose-airport-guide?src=__SRCQ__">New Chitose Airport guide</a> the trains from the airport. Coming in February? Our <a href="/blog/sapporo-snow-festival?src=__SRCQ__">Sapporo Snow Festival 2027 guide</a> has the dates and the sites. For the whole trip, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

_PG = ("<a class=\"ps-btn2\" href=\"/%s-pocket?src=__SRCQ__\" onclick=\"try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}\" "
       "style=\"display:inline-block;text-decoration:none;margin:0 8px 8px 0;\">%s</a>")
SAVE_BOX = ("""<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">Pocket Guides for the way there: no app, works offline</h3>
<p>Most trips to Otaru start at Sapporo Station or New Chitose Airport. Each Pocket Guide has the exits, the platforms, lockers and help on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p>""" + "\\n".join(_PG % (k, n) for k, n in (("sapporo", "Sapporo Station Pocket Guide"), ("new-chitose", "New Chitose Airport Pocket Guide"))) + """</p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""").replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 5 December 2026 against JR Hokkaido, Hokkaido Chuo Bus, Otaru City, the Otaru Tourism Association, the Otaru Snow Light Path, Otaru Canal Cruise, Otaru Orgel Do, the Otaru Tenguyama Ropeway, Otaru Aquarium, NIKKA WHISKY, JNTO, the Japan Meteorological Agency and the National Astronomical Observatory of Japan. The example day and the choice of stations are our own suggestions. There are no prices on this page. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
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
    + _card("Sapporo Station Guide", "The platforms, the Airport Train, the day trips, lockers and help.", "/blog/sapporo-station-guide", "Station Guide")
    + _card("New Chitose Airport Guide", "The trains and buses to Sapporo and Otaru, and what to do in a snowstorm.", "/blog/new-chitose-airport-guide", "Airport Guide")
    + _card("Sapporo Snow Festival 2027", "Odori, Susukino and Tsudome, 4 to 11 February 2027.", "/blog/sapporo-snow-festival", "Event Guide")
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




GYG_Q = "otaru walking tour"   # widget results checked 5 Dec 2026: Otaru day and night walking tours ("otaru" and "otaru canal" alone showed a Sapporo ski trip and a private charter)
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Otaru tours")
           .replace("__BLURB__", "Walking tours by day and by night, as listed by our partner. Check what is included, the meeting point and the cancellation terms before you book.")
           .replace("__MORE__", "See more Otaru tours")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w140's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Otaru and Yoichi tours", "otaru yoichi"),              # checked 5 Dec 2026: Otaru and Yoichi tours
             ("Otaru day trips from Sapporo", "otaru sapporo day trip")]   # checked 5 Dec 2026: Otaru day trips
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
    '<p>Otaru is a port town whose old stone banks and warehouses still stand around its canal, about 35 minutes from Sapporo by train. '
    'This guide puts the official answers for a winter or spring day trip in one place: the trains and the last train back, '
    'when the canal&rsquo;s lamps come on, what runs in winter, the Snow Light Path in February, and the rules Otaru asks visitors to keep.</p>',
    toc_html,
    QUICK,
    GETTING,
    LAST,
    SNOW,
    STATIONS,
    CANAL,
    CRUISE,
    GYG_BOX,
    GYG_PICKS_ROW,
    SAKAI,
    TEMIYA,
    MANNERS,
    SNOWLIGHT,
    TENGU,
    AQUARIUM,
    YOICHI,
    INFO,
    WEAR,
    WEATHER,
    EXAMPLE,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Staying in Sapporo in February?</strong> Our <a href="/blog/sapporo-snow-festival">Sapporo Snow Festival 2027 guide</a> has the sites and the shuttle. '
    'Our <a href="/japan">Japan hub</a> has the rest of Japan.\n</div>',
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "otaru-canal", 5 Dec 2026)
    __import__("hero_scene").scene("otaru-canal"),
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
for _bad in ("Senso-ji", "Kaminarimon", "Nakamise", "Taito", "Tokyo Station guide"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the Otaru article: %r" % _bad)
# no prices in our own words (owner's rule): none at all on this page
if "ps-fare" in _vis:
    die("a fare span on the Otaru page")
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text)
if _yen:
    die("a price in the body copy: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the note's facts: said, not guessed
for _need in ("32 to 46 minutes", "about 1 hour", "8 minutes", "7 minutes", "1923", "1,140 m", "63 gas lamps",
              "sunset to midnight", "22:30", "31 January 2027", "18 to 27 December 2026", "19:56", "23:08", "23:59",
              "22:05", "about 90 minutes", "seat heaters", "every 15 minutes", "1880", "29 December to 3 January",
              "6 to 13 February 2027", "120,000", "28 November 2026 to 28 March 2027", "9:00 to 20:00",
              "12 December 2026 to 23 February 2027", "Japanese only", "15:30", "23 December to 7 January",
              "Keep off tracks", "117 cm", "16:01", "0134-22-4618"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# not verified or prices kept off the page (otaru-sources.md "Prices" and "Not verified")
for _w in ("Asarigawa", "sea view", "side of the train", "730", "1,800", "1,300", "3,500", "1,360",
           "tour starts at", "toilets are at", "reopens on", "must-see", "must not miss", "iconic", "hidden gem"):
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
for _p in ("sapporo-pocket.html", "new-chitose-pocket.html", "japan.html", "japan-budget.html",
           "blog/sapporo-station-guide.html", "blog/new-chitose-airport-guide.html", "blog/sapporo-snow-festival.html",
           "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/asakusa-senso-ji" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Asakusa card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Otaru day trip: title card with a snowy warehouse and a gas lamp" width="680" height="340" loading="lazy">\n'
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
    """A dark title card in the style of the other route cards: the name, a snowy warehouse and a gas lamp."""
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
    d.text((44 * S, 62 * S), "Otaru", font=ImageFont.truetype(fb, 46 * S), fill=(255, 255, 255))
    d.text((44 * S, 118 * S), "Day Trip", font=ImageFont.truetype(fb, 36 * S), fill=(255, 255, 255))
    d.text((46 * S, 178 * S), "From Sapporo by train", font=ImageFont.truetype(fb, 22 * S), fill=(200, 220, 255))
    d.text((46 * S, 220 * S), "Canal, lamps, winter, trains", font=ImageFont.truetype(fr, 19 * S), fill=(214, 220, 235))

    d.rectangle((440 * S, 170 * S, 650 * S, 300 * S), fill=(86, 84, 104))                                            # warehouse
    d.polygon(((428 * S, 172 * S), (545 * S, 110 * S), (662 * S, 172 * S)), fill=(44, 40, 58))
    d.polygon(((428 * S, 172 * S), (545 * S, 110 * S), (662 * S, 172 * S), (545 * S, 124 * S)), fill=(238, 242, 251))
    for x in (466, 516, 566, 616):
        d.rectangle((x * S, 200 * S, (x + 16) * S, 222 * S), fill=(255, 207, 122) if x in (466, 566) else (43, 42, 60))
    d.rectangle((420 * S, 300 * S, 680 * S, 312 * S), fill=(223, 230, 245))
    d.rectangle((400 * S, 312 * S, 700 * S, 340 * S), fill=(28, 36, 72))                                             # water
    d.ellipse((365 * S, 200 * S, 425 * S, 260 * S), fill=(120, 96, 60))                                             # lamp glow
    d.rectangle((393 * S, 236 * S, 397 * S, 312 * S), fill=(26, 26, 38))
    d.rectangle((386 * S, 220 * S, 404 * S, 238 * S), fill=(255, 214, 144))
    d.polygon(((383 * S, 220 * S), (395 * S, 210 * S), (407 * S, 220 * S)), fill=(26, 26, 38))
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-otaru-link): a sentence after the Sapporo Station guide's "Sapporo is a good base" line and
#      one at the end of the Snow Festival article's Otaru Snow Light Path line. Checked before anything is written.
LINK_A = '<a href="/blog/otaru-day-trip?src=%s" style="color:#00C9A7;text-decoration:underline;">%s</a>'
_SPK = "Sapporo is a good base: Otaru, Noboribetsu and Asahikawa are all easy day trips by train."
_SNF = "The Rapid Airport runs from Sapporo to Otaru in about 35 minutes.</li>"
LINKS = [
    ("sapporo-station-guide.html", _SPK,
     _SPK + ' <span class="ps-otaru-link">Our ' + LINK_A % ("sapporo_station", "Otaru day trip guide") + " has the canal, the last trains back and what runs in winter.</span>"),
    ("sapporo-snow-festival.html", _SNF,
     _SNF[:-5] + ' <span class="ps-otaru-link">See our ' + LINK_A % ("snowfes", "Otaru day trip guide") + ".</span></li>"),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-otaru-link" in _txt:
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
    changed.append(_f + " (link to the Otaru day trip article)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
