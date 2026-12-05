#!/usr/bin/env python3
"""
w160: new page /blog/hakodate-guide (5 Dec 2026, owner's go-ahead: "yes, start with Hakodate"). Hakodate this winter
and spring: the Limited Express Hokuto from Sapporo and the last train back, the Shinkansen from Tokyo with the Hakodate
Liner, Shin-Hakodate-Hokuto or Hakodate Station, the airport bus, the tram and buses, Mt Hakodate in winter (the ropeway
hours, the summit road closed to all vehicles, the evening shuttle bus, the crowds after sunset), the Morning Market,
Christmas Fantasy 1-25 Dec 2026, Hakodate Winter Lights 1 Dec 2026 to 28 Feb 2027 and the winter fireworks, Goryokaku
Tower and Park and the Magistrate's Office, Motomachi and the Bay Area, Yunokawa Onsen and the monkeys' hot spring, what
to eat in the tourism site's words, snow and ice, weather, sunset, lockers, help and a two-day plan. An article without
its own Pocket Guide: it points to the Sapporo Station and Tokyo Station Pocket Guides. Built from the Otaru generator
(w159): same template, helpers, TOC tiles, FAQ, related posts and the one Sources list. Official sources are NAMED,
never linked (D59).

Run from the repo root:  python3 tools/w160_hakodate_page.py   (right after w159 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (a hub card after the Otaru card under Sapporo Station), w75
(Packy, topic "sapporo", starters "hakodate"), w76, w77, w79, w87, w92, w137, w97 and w72 (see CLAUDE.md). A card on
/blog and a sitemap entry (this script). Links in (marker ps-hakodate-link, idempotent): a sentence in the Sapporo
Station guide's "To Hakodate and the Shinkansen" item and one in the New Chitose Airport guide's "Going on to Hakodate"
item.

Facts: ONLY from docs/research/hakodate-sources.md (read 5 Dec 2026: Hakodate City (the tram, the Tropical Botanical
Garden, winter walking, the night clinic), the city's tourism site and the Hakodate International Tourism and Convention
Association, Hakodate Winter Lights, Hakodate Mt. Ropeway, Hakodate Bus, the Teisan airport shuttle, Hakodate Airport,
Goryokaku Tower, the Hakodate Magistrate's Office, the Old Public Hall, the Morning Market, Kanemori, the Tropical
Botanical Garden, JR Hokkaido (station timetables for 5 and 6 Dec 2026, the Hakodate and Shinkansen pages, the Kitaca
page, station data, the locker list), the JMA (Hakodate 47430) and NAOJ (Sapporo and Aomori)) and the sections it points
to. The note's "Not verified" list is obeyed: no JR East page, no Shinkansen fare or seat rules, every train time said
as checked for 5 and 6 Dec 2026, no Hakodate Liner fare or exact number of runs, no IC cards on the Shinkansen, no
weekend tram times, no 2027 ropeway inspection dates, spring hours or road rules (12 Apr 2027 "planned"), no night tour
bus, no Goryokaku closure details, no tower New Year or Golden Week 2027 hours, no 2027 cherry blossom or festival
dates, no languages for the information centre, no shuttle timetable after 4 Jan 2027, no squid pond, no shop hours for
the two local chains, no New Year loop bus. Body copy carries no prices (the ropeway, tower, passes and museums are "a
fee"; Packy only). Partner names never appear in our own words (D47).

Partner blocks (no Klook, no Booking.com, no transfer box, no car rental, no luggage storage): a tours box with a search
for "hakodate walking tour" (placement gyg-hakodate-guide, cmp ps-hakodate-guide; the widget's results checked 5 Dec
2026: Hakodate walking tours, Motomachi and the red brick warehouses, a port walk with the ropeway) after the Mt Hakodate
section, and a row of two targeted searches under it (placement gyg-hakodate-guide-picks, cmp -1 and -2; checked:
"hakodate night view" Mt Hakodate night view tours, "hakodate morning market" a Morning Market tour); the eSIM tiles
copied from the Japan guide (placement airalo-hakodate-guide) before "Plan the trip". SafetyWing from w64.

Hero: the night view from Mt Hakodate in winter, the city's lights on the hourglass neck of land between two bays, no
people (tools/hero_scene.py, kind "hakodate-night"). The blog card image public/images/hakodate-guide-card-680.webp is
drawn here with Pillow (title, the mountain and the lights between two bays); an existing copy is kept. og:image stays
og-default.png.

What it does (idempotent):
  1. Builds public/blog/hakodate-guide.html from the site template plus new body content.
  2. Makes public/images/hakodate-guide-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Otaru day trip card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the links (marker ps-hakodate-link) in the Sapporo Station and New Chitose Airport guides.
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
SLUG = "hakodate-guide"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-05"
READ_MIN = 14   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_hakodate"   # ?src= on our own links from this page

TITLE = "Hakodate Travel Guide: Trains, Mt Hakodate and Winter 2026/27 | PackSmart Blog"
H1 = "Hakodate Travel Guide: Winter and Spring 2027"
DESC = ("Hakodate this winter: trains from Sapporo and Tokyo, the last train back, Mt Hakodate by ropeway, Christmas "
        "Fantasy, Winter Lights and Goryokaku.")
KEYWORDS = ("Hakodate travel guide, Sapporo to Hakodate, Tokyo to Hakodate Shinkansen, Mt Hakodate ropeway winter, "
            "Hakodate night view, Hakodate Christmas Fantasy 2026, Hakodate Winter Lights, Goryokaku Tower, Hakodate "
            "Morning Market, Yunokawa Onsen, Shin-Hakodate-Hokuto")
CARD_IMG = "hakodate-guide-card-680.webp"
CARD_TEXT = ("Hakodate this winter and spring: the trains from Sapporo and Tokyo, Mt Hakodate by ropeway, Christmas "
             "Fantasy, Winter Lights, Goryokaku and the Morning Market.")

if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 5 December 2026; the URLs are in
#      docs/research/snow-festival-sources.md.
CHECKED = "Checked 5 December 2026."
SRC = {
    "jr": "JR Hokkaido: the station timetables for Hakodate, Sapporo and Shin-Hakodate-Hokuto (5 and 6 December 2026), the Hakodate and Hokkaido Shinkansen pages, the Kitaca page, the station data and the locker list",
    "hakobura": "Hakodate's official tourism site (with the Hakodate International Tourism and Convention Association): access, getting around, tourist information, the Mt Hakodate guide, the Winter Lights guide, the event, spot, food and FAQ pages",
    "city": "Hakodate City: the tram fares, tickets and timetables (City Transportation Bureau), the Tropical Botanical Garden, walking on winter roads and the night emergency clinic",
    "ropeway": "Hakodate Mt. Ropeway: hours, the year-end notice of 23 November 2026, the summit road notices, access, crowds and the daily status page",
    "bus": "Hakodate Bus: the Mt Hakodate, airport and Shin-Hakodate-Hokuto access pages, the passes and IC card pages, and the route 2 and route 3 timetables for 9 November 2026 to 31 March 2027",
    "airport": "Hakodate Airport (its official site) and the Teisan airport shuttle bus (Hakodate Taxi)",
    "goryokaku": "Goryokaku Tower: hours, access and the notice of 30 November 2026; the Hakodate Magistrate's Office",
    "motomachi": "the Old Public Hall of Hakodate Ward (its winter and year-end notices) and Kanemori Red Brick Warehouse",
    "asaichi": "Hakodate Morning Market: about, hours and access",
    "lights": "Hakodate Winter Lights: its own site",
    "garden": "Hakodate Tropical Botanical Garden: its own site",
    "jma": "Japan Meteorological Agency (Hakodate climate normals, 1991-2020) and the National Astronomical Observatory of Japan (sunrise and sunset in Sapporo and Aomori)",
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
    ("How long is the train from Sapporo to Hakodate?",
     "The Limited Express Hokuto takes about 3 hours 30 minutes to 4 hours, with 11 trains a day each way on JR "
     "Hokkaido's timetable for 5 and 6 December 2026. All seats are reserved, and IC cards cannot be used for the whole "
     "trip: buy a ticket."),
    ("What time is the last train from Hakodate to Sapporo?",
     "On JR Hokkaido's timetable for 5 and 6 December 2026, the last Hokuto left Hakodate at 18:43 and reached Sapporo at "
     "22:41; the one before left at 17:55. JR shows only today's and tomorrow's timetable, so check on the day."),
    ("How do I get from Tokyo to Hakodate by train?",
     "Take the Hayabusa Shinkansen from Tokyo to Shin-Hakodate-Hokuto, about 4 to 4.5 hours, then the Hakodate Liner to "
     "Hakodate Station, 15 to 22 minutes. Shin-Hakodate-Hokuto is about 18 km from the city centre."),
    ("Can I go up Mt Hakodate in winter?",
     "Yes, by ropeway only. It runs from 10:00 to 21:00 (last car up 20:30) until 19 April. The summit road is closed to "
     "all vehicles, the summit bus and taxis included, from 9 November 2026 to 12 April 2027 (planned)."),
    ("When is the best time for the Mt Hakodate night view?",
     "The night view starts about 30 minutes after sunset, which is around 16:00 in December. That is also the busiest "
     "time; the ropeway company suggests coming from about an hour after the night view begins."),
    ("When is Hakodate Christmas Fantasy 2026?",
     "1 to 25 December 2026, in front of the Kanemori red brick warehouses, free. The tree is lit 16:30 to 17:45 and "
     "18:00 to 22:00, with fireworks every day at 18:00."),
    ("What time does the Hakodate Morning Market open?",
     "From 5:00 in December and from 6:00 from January to April, until just after 14:00, every day; each shop keeps its "
     "own hours. It is about 1 minute on foot from JR Hakodate Station."),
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
    "about": [{"@type": "Place", "name": "Hakodate"}, {"@type": "Place", "name": "Mount Hakodate"},
              {"@type": "Place", "name": "Goryokaku"}, {"@type": "Place", "name": "Hokkaido"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Hakodate travel guide", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer"),
    ("getting-there", "Getting there from Sapporo and Tokyo"),
    ("last-trains", "The last trains out"),
    ("stations", "Shin-Hakodate-Hokuto or Hakodate Station"),
    ("airport", "From Hakodate Airport"),
    ("getting-around", "Trams, buses and day tickets"),
    ("mt-hakodate", "Mt Hakodate in winter"),
    ("morning-market", "The Morning Market"),
    ("christmas", "Christmas Fantasy 2026"),
    ("winter-lights", "Winter Lights and winter fireworks"),
    ("goryokaku", "Goryokaku Tower, the park and the Magistrate&rsquo;s Office"),
    ("motomachi", "Motomachi and the Bay Area"),
    ("yunokawa", "Yunokawa Onsen and the monkeys&rsquo; hot spring"),
    ("food", "What to eat"),
    ("info", "Tourist information and lockers"),
    ("winter-wear", "Snow, ice and what to wear"),
    ("weather", "Weather and daylight"),
    ("spring", "Spring 2027"),
    ("two-days", "Two days in winter"),
    ("help", "Help on the spot"),
    ("plan", "Plan the trip"),
    ("save-offline", "Pocket Guides for the way there"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "getting-there": "Getting there", "last-trains": "Last trains", "stations": "Which station",
    "airport": "Airport", "getting-around": "Trams, buses", "mt-hakodate": "Mt Hakodate", "morning-market": "Morning Market",
    "christmas": "Christmas", "winter-lights": "Winter Lights", "goryokaku": "Goryokaku", "motomachi": "Motomachi",
    "yunokawa": "Yunokawa", "food": "Food", "info": "Info, lockers", "winter-wear": "Snow, ice", "weather": "Weather",
    "spring": "Spring", "two-days": "Two days", "help": "Help", "plan": "Plan", "save-offline": "Pocket Guides",
    "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "In five lines"),
    ("getting-there", "&#128646;", "Getting there", "Sapporo, Tokyo"),
    ("last-trains", "&#127769;", "Last trains", "To Sapporo, Tokyo"),
    ("mt-hakodate", "&#128673;", "Mt Hakodate", "Ropeway only"),
    ("christmas", "&#127876;", "Christmas", "1 to 25 Dec"),
    ("winter-lights", "&#10024;", "Winter Lights", "To 28 Feb"),
    ("goryokaku", "&#11088;", "Goryokaku", "Tower and fort"),
    ("morning-market", "&#129424;", "Morning Market", "From 5:00 or 6:00"),
    ("two-days", "&#128506;&#65039;", "Two days", "In order"),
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
<h2>Quick answer: Hakodate this winter</h2>
<ul>
<li><strong>From Sapporo:</strong> the Limited Express Hokuto, about 3 hours 30 minutes to 4 hours, all seats reserved. <strong>From Tokyo:</strong> the Shinkansen to Shin-Hakodate-Hokuto, then the Hakodate Liner into town.</li>
<li><strong>Last trains:</strong> on 5 and 6 December 2026 the last Hokuto to Sapporo left at 18:43, and the last Shinkansen to Tokyo left Shin-Hakodate-Hokuto at 18:40. Check on the day.</li>
<li><strong>Mt Hakodate:</strong> the ropeway is the only way up this winter (10:00 to 21:00, last car up 20:30); the summit road is closed to all vehicles until 12 April 2027 (planned).</li>
<li><strong>This winter:</strong> Christmas Fantasy 1 to 25 December 2026, Hakodate Winter Lights to 28 February 2027, winter fireworks on Fridays and Saturdays in January and February.</li>
<li><strong>Getting around:</strong> the tram links the station, Motomachi and the Bay Area, Goryokaku and Yunokawa Onsen; IC cards work, except Sapporo&rsquo;s SAPICA.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From JR Hokkaido, Hakodate City, Hakodate&rsquo;s official tourism site and the operators&rsquo; own pages, checked 5 Dec 2026.</p>
</div>"""

GETTING = """<h2 id="getting-there">Getting there from Sapporo and Tokyo</h2>
<h3>From Sapporo by train</h3>
<ul>
<li><strong>The Limited Express Hokuto:</strong> 11 trains a day each way. On JR Hokkaido&rsquo;s timetable for Saturday 5 and Sunday 6 December 2026 they took 3 hours 29 minutes to 3 hours 59 minutes, most about 3 hours 45 to 55 minutes. They leave Sapporo from 6:00 to 18:46 (the last reaches Hakodate at 22:31).</li>
<li><strong>Seats:</strong> all reserved. You need a reserved-seat limited express ticket as well as the basic fare ticket.</li>
<li><strong>IC cards</strong> work around Sapporo and around Hakodate, but not for a trip between the two: JR says to buy a ticket for Sapporo to Hakodate.</li>
<li><strong>Stops:</strong> every Hokuto stops at Shin-Hakodate-Hokuto, and all but one (No.2) at Goryokaku Station, 5 minutes before Hakodate.</li>
<li><strong>By bus:</strong> the city&rsquo;s tourism site lists day buses from Sapporo of about 5 to 6 hours 20 minutes, and an overnight bus.</li>
</ul>
<h3>From Tokyo by Shinkansen</h3>
<ul>
<li><strong>The Hayabusa</strong> runs from Tokyo to Shin-Hakodate-Hokuto, the end of the Hokkaido Shinkansen. On 5 and 6 December 2026 the trips took 3 hours 57 minutes to 4 hours 27 minutes; the first left Tokyo at 6:32 and the last at 19:20 (arriving 23:29). These times are from JR Hokkaido&rsquo;s timetable; we could not read JR East&rsquo;s own pages.</li>
<li><strong>Then the Hakodate Liner</strong> to Hakodate Station: 15 to 22 minutes, JR says, timed to meet the Shinkansen. IC cards work between Shin-Hakodate-Hokuto and Hakodate.</li>
<li><strong>Arriving late:</strong> the last train from Tokyo met the last Hakodate Liner at 23:38, reaching Hakodate at 23:57 (5 and 6 December 2026).</li>
</ul>
<h3>By air</h3>
<ul>
<li>The tourism site lists flights from Haneda (about 1 hour 20 minutes), Narita, Itami, Chubu, New Chitose and Okadama (about 40 minutes), and from Taipei and Incheon. See <a href="#airport">From Hakodate Airport</a> below.</li>
</ul>
""" + sources(["jr", "hakobura"])

LAST = """<h2 id="last-trains">The last trains out</h2>
<p>From JR Hokkaido&rsquo;s timetables for Saturday 5 and Sunday 6 December 2026. JR shows only today&rsquo;s and tomorrow&rsquo;s times, so check on the day, especially over New Year and after the March 2027 timetable change.</p>
<ul>
<li><strong>To Sapporo:</strong> the last Hokuto left Hakodate at 18:43 (Goryokaku 18:48, Shin-Hakodate-Hokuto 19:01) and reached Sapporo at 22:41. The one before left at 17:55, arriving 21:41.</li>
<li><strong>To Tokyo:</strong> the last Shinkansen through to Tokyo left Shin-Hakodate-Hokuto at 18:40, arriving 23:04. To catch it, take the Hakodate Liner from Hakodate at 18:06 (arriving 18:30) or the 17:55 Hokuto. Later trains went only as far as Sendai, Morioka or Shin-Aomori.</li>
</ul>
""" + sources(["jr"])

STATIONS = """<h2 id="stations">Shin-Hakodate-Hokuto or Hakodate Station</h2>
<ul>
<li><strong>Hakodate Station</strong> is in the city centre, next to the Morning Market and on the tram. Most of this guide starts here.</li>
<li><strong>Shin-Hakodate-Hokuto</strong> is the Shinkansen station, in Hokuto City, about 18 km away (30 to 40 minutes by car). Change there to the Hakodate Liner; the Hokuto stops at both.</li>
<li><strong>Goryokaku Station is not by Goryokaku Park:</strong> Goryokaku Tower and the city&rsquo;s tourism site both suggest getting off at Hakodate Station and taking the tram or a bus, which run more often.</li>
<li><strong>Buses</strong> from Shin-Hakodate-Hokuto to Hakodate Station take about 53 to 91 minutes; the train is quicker. Fixed-fare taxis also run from there.</li>
<li><strong>Ticket offices:</strong> Hakodate 6:30 to 19:00, Shin-Hakodate-Hokuto 6:00 to 19:00. Both have coin lockers.</li>
</ul>
""" + sources(["hakobura", "goryokaku", "bus", "jr"])

AIRPORT = """<h2 id="airport">From Hakodate Airport</h2>
<ul>
<li><strong>The airport shuttle bus</strong> runs to Yunokawa Onsen, Hakodate Station and the Bay Area, timed to every domestic arrival and departure; about 20 minutes to the station. No booking; pay when you get off at the airport end (stop 3) and when you get on at the station (stop 11). From 1 December 2026 to 4 January 2027 the last bus from the airport is at 20:20. The tram and bus day tickets are not valid on it.</li>
<li><strong>Hakodate Bus</strong> also runs from the airport: to Hakodate Station (route 8 about 25 minutes, route 96 about 32), to Goryokaku Tower (route 5, about 23 minutes), and to Yunokawa Onsen, where you can change to the tram.</li>
<li><strong>Help:</strong> the airport information desk on the arrivals floor is open 8:00 to about 19:30.</li>
</ul>
""" + sources(["airport", "bus", "hakobura"])

AROUND = """<h2 id="getting-around">Trams, buses and day tickets</h2>
<ul>
<li><strong>The tram</strong> links Hakodate Station, Motomachi and the Bay Area, Goryokaku and Yunokawa Onsen, every 7 or 14 minutes. Pay when you get off, by distance, in cash or by IC card. Up to four children under school age ride free with each adult.</li>
<li><strong>IC cards:</strong> Suica, PASMO, ICOCA, Kitaca and the other national cards work on the tram and on Hakodate Bus. Sapporo&rsquo;s SAPICA does not. They do not work on the Isaribi Railway.</li>
<li><strong>Tram 1-day ticket:</strong> a paper scratch card sold on board (ask the driver while the tram is stopped), at the tourist information centre in the station and in hotels and shops; a fee. The tram and bus tickets for one or two days are sold only as phone tickets.</li>
<li><strong>Times:</strong> on the weekday timetable, Yunokawa to Goryokaku-koen-mae is about 15 minutes and to Hakodate-ekimae about 31. The last tram towards Yunokawa leaves Jujigai at 22:40 and Hakodate-ekimae at 22:46; the last from Yunokawa towards the station leaves at 21:45. We could not read the weekend timetable.</li>
<li><strong>The Motomachi and Bay Area loop bus</strong> (route 3) leaves Hakodate Station stop 4 every 40 minutes from 9:00 to 16:20, daily until 31 March 2027, a loop of about 40 minutes past the Morning Market, the warehouses, the ropeway and Motomachi. It may change or stop in bad weather or on bad roads.</li>
<li><strong>Bicycles:</strong> rental bikes are only for the months without snow.</li>
</ul>
""" + sources(["city", "bus", "hakobura"])

MT = """<h2 id="mt-hakodate">Mt Hakodate in winter</h2>
<div class="ps-warn"><strong class="h">This winter the ropeway is the only way up</strong><p>The summit road is closed to all vehicles from 11:00 on 9 November 2026 to 11:00 on 12 April 2027 (planned), so the summit bus, taxis, private cars and rental cars cannot go up. Snow can close the summit or change the hours at short notice.</p></div>
<ul>
<li><strong>Ropeway hours:</strong> from 1 October to 19 April, 10:00 to 21:00; the last car up is at 20:30 (buy the ticket by 20:28) and the last down at 21:00. Cars leave every 15 minutes, every 5 to 10 when busy, and the ride takes about 3 minutes. A fee.</li>
<li><strong>New Year:</strong> from 31 December 2026 to 3 January 2027, 10:00 to 19:00, last car up 17:30.</li>
<li><strong>When to go:</strong> the night view starts about 30 minutes after sunset; on 5 December 2026 the ropeway company gave sunset at about 16:06 and the night view from about 16:37. That is also the peak: queues start about an hour before sunset and can be 30 minutes or more up, up to an hour down. The company suggests coming from about an hour after the night view begins. Long queues wait outdoors, so dress for the cold.</li>
<li><strong>Getting to the ropeway:</strong> the tram to Jujigai (about 25 minutes from the station in all, with a steep walk up), or 10 minutes by taxi. By day the route 3 loop bus stops at Ropeway-mae.</li>
<li><strong>The evening shuttle bus</strong> (route 2), daily from 9 November 2026 to 31 March 2027: from Hakodate Station stop 4 at 16:50, 17:20, 17:50, 18:20, 18:50 and 19:20 (11 minutes to the ropeway), back at 17:05, 17:35, 18:05, 18:35, 19:05 and 19:35. It does not run when the ropeway is stopped. IC cards and the tram and bus tickets are accepted.</li>
<li><strong>At the top:</strong> the ropeway company says the park to the left of the summit station is relatively quiet. Wheelchair users can ride and reach the rooftop observatory by lift. Cards, IC cards and QR payments are accepted, and tickets are sold online in advance.</li>
</ul>
""" + sources(["ropeway", "bus", "hakobura"])

MARKET = """<h2 id="morning-market">The Morning Market</h2>
<ul>
<li><strong>Hours:</strong> every day; from 5:00 in May to December and from 6:00 from January to April, until just after 14:00. Each shop keeps its own hours.</li>
<li><strong>What:</strong> about 250 shops selling crab, salmon and other seafood and farm produce, and eateries serving seafood bowls; the city&rsquo;s tourism site describes an alley of about 20 seafood-bowl eateries under one roof, with a free rest area.</li>
<li><strong>Shops with the federation&rsquo;s sign</strong> promise no pushy touting and to explain their goods and prices.</li>
<li><strong>Where:</strong> about 1 minute on foot from JR Hakodate Station, 2 minutes from the Hakodate-ekimae tram stop.</li>
</ul>
""" + sources(["asaichi", "hakobura"])

XMAS = """<h2 id="christmas">Christmas Fantasy 2026</h2>
<ul>
<li><strong>When and where:</strong> 1 to 25 December 2026, the 29th year, in front of the Kanemori red brick warehouses on the water and at the BAY Hakodate event square. Free, no booking.</li>
<li><strong>The tree:</strong> a Hokkaido fir of about 20 m with about 150,000 lights, lit 16:30 to 17:45 and 18:00 to 22:00. It goes dark at 17:45 and comes back on at about 18:00 with fireworks, every day.</li>
<li><strong>Red tree:</strong> three times a night, at 18:30, 19:30 and 20:30, for 15 minutes each.</li>
<li><strong>Bigger fireworks</strong> at 18:00 on 19, 20, 24 and 25 December.</li>
<li><strong>Soup stalls</strong> from 8 local shops, 16:30 to 20:00. Roads around the venue may be closed.</li>
<li><strong>Getting there:</strong> the Jujigai tram stop, 7 minutes on foot. The warehouse shops are open 9:30 to 19:00, and to 20:00 on 23 to 25 December.</li>
</ul>
""" + sources(["hakobura", "motomachi"])

LIGHTS = """<h2 id="winter-lights">Winter Lights and winter fireworks</h2>
<ul>
<li><strong>Hakodate Winter Lights</strong> is new this season: it joins the old winter festival, Yunokawa&rsquo;s winter lights and Goryokaku&rsquo;s star into one event, from 1 December 2026 to 28 February 2027.</li>
<li><strong>Hachiman-zaka and Kaiko-dori</strong> (Motomachi) and <strong>the station front and Daimon:</strong> lit from sunset to 22:00 (planned). Hachiman-zaka&rsquo;s pavement is heated, so it is easier to walk after snow; do not step into the road to take pictures.</li>
<li><strong>Yunokawa:</strong> lights from sunset to 22:00 from the free footbath by the Yunokawa Onsen tram stop along the river.</li>
<li><strong>Goryokaku&rsquo;s star:</strong> about 2,000 lights round the moat in the shape of the fort, sunset to 19:00 every day, best seen from Goryokaku Tower (a fee). This year the lights are outside the moat because of repairs to the stone walls.</li>
<li><strong>Winter fireworks:</strong> about 10 minutes from 18:00 on Fridays and Saturdays: at Yunokawa Onsen from 8 to 30 January 2027, and in the Bay Area near the warehouses from 5 to 27 February 2027. Bad weather can cancel a show.</li>
<li><strong>By tram:</strong> the tourism site says all the main lit areas are about 10 minutes on foot from a tram stop.</li>
</ul>
""" + sources(["hakobura", "lights", "goryokaku"])

GORYO = """<h2 id="goryokaku">Goryokaku Tower, the park and the Magistrate&rsquo;s Office</h2>
<ul>
<li><strong>Goryokaku:</strong> a star-shaped fort finished in 1864, where the last battle of the Boshin War ended in May 1869; a park since 1914 and a Special Historic Site. In winter snow lies on the frozen moat. Inside the fort you can walk from 5:00 to 18:00 (November to March); the park is free. The path round the outside is about 1.8 km.</li>
<li><strong>Goryokaku Tower:</strong> the observation tower beside the park, 9:00 to 18:00 every day (last ticket 17:50). Tickets bought in advance at convenience stores let you go straight to the lift queue. Coin lockers inside the entrance, while the tower is open. A fee.</li>
<li><strong>The Hakodate Magistrate&rsquo;s Office</strong> inside the fort, rebuilt in 2010 with the materials and methods of the time on a third of the original site: 9:00 to 17:00 from November to March (last entry 16:45), closed 31 December to 3 January. Shoes off inside; there is no luggage storage and large bags may be refused. A fee.</li>
<li><strong>Getting there:</strong> the tram from Hakodate-ekimae to Goryokaku-koen-mae, about 16 minutes, then about 10 minutes on foot; or a bus to Goryokaku-koen-iriguchi, about 17 minutes, then 5.</li>
</ul>
""" + sources(["goryokaku", "hakobura", "city"])

MOTO = """<h2 id="motomachi">Motomachi and the Bay Area</h2>
<ul>
<li><strong>The classic Motomachi walk</strong> on the city&rsquo;s tourism site: about 1.5 km, 2 to 3 hours, from the Suehirocho tram stop past the Old British Consulate, Motomachi Park, the Old Public Hall, Hachiman-zaka and the Orthodox Church. Wear shoes that are good on slopes.</li>
<li><strong>Hachiman-zaka</strong> is one of Hakodate&rsquo;s best-known views, a slope running down to the harbour.</li>
<li><strong>The Old Public Hall of Hakodate Ward</strong> (built 1910, an Important Cultural Property): 9:00 to 17:00 (last entry 16:30) from 1 November 2026 to 31 March 2027; closed 31 December 2026 to 3 January 2027 and on 26 January 2027. A fee. Its caf&eacute; is closed from 28 December to 31 March.</li>
<li><strong>The Hakodate Orthodox Church</strong> (the present church dates from 1916): from the afternoon of 25 December to 24 March the inside is closed to visitors, except that people may attend the Saturday 17:00 service (not on the second Saturday) and the Sunday 10:00 service. Otherwise weekdays 10:00 to 17:00, Saturdays 10:00 to 16:00 and Sundays 13:00 to 16:00; a donation is asked.</li>
<li><strong>Kanemori Red Brick Warehouse</strong> in the Bay Area: shops 9:30 to 19:00 every day; 30 and 31 December 9:30 to 17:00, 1 January 10:00 to 17:00, from 2 January 10:00 to 19:00.</li>
</ul>
""" + sources(["hakobura", "motomachi"])

YUNO = """<h2 id="yunokawa">Yunokawa Onsen and the monkeys&rsquo; hot spring</h2>
<ul>
<li><strong>Yunokawa Onsen</strong> is a hot-spring area you can reach by tram, about 25 minutes from Hakodate-ekimae, and the first stop of the airport shuttle bus. A free footbath is 1 minute from the Yunokawa Onsen tram stop.</li>
<li><strong>The Tropical Botanical Garden&rsquo;s monkeys</strong> bathe in a hot spring from 1 December 2026, planned until around Golden Week. The garden is open 9:30 to 16:30 (1 November 2026 to 31 March 2027), closed 29 December 2026 to 1 January 2027. A fee. It is about 15 minutes on foot from the Yunokawa tram stop, or a bus to Nettai-shokubutsuen-mae.</li>
</ul>
""" + sources(["garden", "city", "hakobura"])

FOOD = """<h2 id="food">What to eat</h2>
<p>In the words of Hakodate&rsquo;s official tourism site:</p>
<ul>
<li><strong>Seafood bowls:</strong> the most common answer to &ldquo;What do you want to eat in Hakodate?&rdquo;, the site says; the Morning Market has a whole alley of them.</li>
<li><strong>Squid:</strong> the city&rsquo;s fish, and Hakodate&rsquo;s signature taste; spear squid in winter and spring.</li>
<li><strong>Hakodate shio ramen:</strong> a light salt ramen.</li>
<li><strong>Two local chains:</strong> Hasegawa Store, a local convenience store known for its yakitori bento (in southern Hokkaido &ldquo;yakitori&rdquo; is mostly pork skewers), and Lucky Pierrot, a burger shop that makes each order fresh, so allow time; its menus are in English, Chinese and Korean.</li>
</ul>
""" + sources(["hakobura", "asaichi"])

INFO = """<h2 id="info">Tourist information and lockers</h2>
<ul>
<li><strong>Hakodate city tourist information centre</strong> in JR Hakodate Station: 9:00 to 18:00, closed over New Year, free Wi-Fi; it also sells the tram 1-day ticket. The pages we read do not say which languages are spoken.</li>
<li><strong>Jujigai:</strong> a town centre with information, 9:00 to 21:00, closed over New Year.</li>
<li><strong>Coin lockers:</strong> Hakodate Station has about 300 in medium and large sizes; Shin-Hakodate-Hokuto and Goryokaku stations have a few. JR&rsquo;s limit is 3 days, including the first.</li>
<li><strong>Bags too big for a locker:</strong> the city&rsquo;s tourism site lists a staffed luggage service inside JR Hakodate Station (9:00 to 17:00), one by the station and one at the airport, with same-day delivery to the airport if you hand the bag in at the station by 10:30.</li>
</ul>
""" + sources(["hakobura", "jr"])

WEAR = """<h2 id="winter-wear">Snow, ice and what to wear</h2>
<ul>
<li><strong>Hakodate City says</strong> many people are taken to hospital after falls on winter roads. Put your whole sole down with your weight slightly forward, take small &ldquo;penguin&rdquo; steps, and watch for thin ice, especially at night.</li>
<li><strong>The most slippery places:</strong> the white lines of crossings, tram rails, building entrances, tiled paving, bus, tram and taxi stops, the edge of heated pavements, slopes (especially going down), and manhole covers. Grit boxes stand on many slopes for anyone to use.</li>
<li><strong>Wear:</strong> layers and a down coat with a hood; for the night view and outdoor events add thermal underwear. A hat, scarf and gloves are a must: the tourism site notes they also protect you if you slip. Waterproof boots with deep treads, or slip-on grips.</li>
<li><strong>Wind:</strong> the waterfront, the area round Goryokaku Tower and the tops of slopes are windy.</li>
</ul>
""" + sources(["city", "hakobura"])

WEATHER = """<h2 id="weather">Weather and daylight</h2>
<ul>
<li><strong>Hakodate</strong> (Japan Meteorological Agency normals, 1991 to 2020): December highs of 3.2&deg;C and lows of &minus;3.6&deg;C; January 0.9&deg;C and &minus;6.0&deg;C; February 1.8&deg;C and &minus;5.7&deg;C; March 5.8&deg;C and &minus;2.2&deg;C; April 12.0&deg;C and 2.8&deg;C; May 17.0&deg;C and 8.0&deg;C. Snow falls on most days from December to March; the snow is usually deepest in February, about 41 cm.</li>
<li><strong>Sunset:</strong> about 16:00 in December, about 16:15 on 1 January and about 16:50 on 1 February, the city&rsquo;s tourism site says. For later dates, Hakodate lies between Sapporo and Aomori: they see sunset at 17:23 and 17:27 on 1 March, 18:00 and 18:01 on 1 April, and 18:35 and 18:33 on 1 May 2027.</li>
</ul>
""" + sources(["jma", "hakobura", "ropeway"])

SPRING = """<h2 id="spring">Spring 2027</h2>
<ul>
<li><strong>Cherry blossoms:</strong> Goryokaku Park has about 1,500 cherry trees, and Hakodate&rsquo;s official sample tree stands near the bridge at the rear gate. On average the first blossoms open on 28 April and full bloom is on 2 May; in 2026 they came on 18 and 20 April. Our <a href="/blog/japan-cherry-blossoms-2027?src=__SRCQ__">cherry blossom guide</a> has the rest; Hakodate had announced nothing for 2027 on 5 December 2026.</li>
<li><strong>Mt Hakodate:</strong> the summit road is planned to reopen at 11:00 on 12 April 2027, and from 20 April the ropeway&rsquo;s usual hours run to 22:00 (last car up 21:30). The 2027 rules for cars on the road at night were not announced yet.</li>
<li><strong>The monkeys&rsquo; hot spring</strong> is planned until around Golden Week; the Morning Market opens at 5:00 again from May.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["hakobura", "ropeway", "jma", "garden", "asaichi"])

EXAMPLE = """<h2 id="two-days">Two days in winter</h2>
<p>Our own suggestion, built from the hours and times above.</p>
<ol>
<li><strong>Day 1, morning:</strong> breakfast at the Morning Market, then the loop bus (from 9:00) or the tram to Motomachi: the Old Public Hall, Hachiman-zaka and the Orthodox Church (outside only from the afternoon of 25 December).</li>
<li><strong>Day 1, afternoon:</strong> the Kanemori warehouses in the Bay Area; until 25 December, the Christmas tree from 16:30.</li>
<li><strong>Day 1, evening:</strong> Mt Hakodate by ropeway after the 18:00 fireworks, or from about an hour after the night view begins (last car up 20:30); back by the shuttle bus (last 19:35) or the tram.</li>
<li><strong>Day 2:</strong> the tram to Goryokaku: the tower from 9:00 and the Magistrate&rsquo;s Office; then the tram on to Yunokawa for the monkeys (until 16:30) and the footbath.</li>
<li><strong>Day 2, leaving:</strong> the last Hokuto to Sapporo at 18:43, or the 18:06 Hakodate Liner for the last Shinkansen to Tokyo (times of 5 and 6 December 2026; check them).</li>
</ol>
"""

HELP = """<h2 id="help">Help on the spot</h2>
<ul>
<li><strong>Emergencies:</strong> police <a href="tel:110">110</a>; fire and ambulance <a href="tel:119">119</a>. The Japan Visitor Hotline, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day in English, Chinese and Korean.</li>
<li><strong>Hakodate night emergency clinic</strong> (internal medicine and surgery): <a href="tel:+81138301199">0138-30-1199</a>, 19:30 to midnight every day. After midnight, Hokkaido&rsquo;s emergency medical information line, 24 hours: <a href="tel:0120208699">0120-20-8699</a> (from a mobile <a href="tel:+81112218699">011-221-8699</a>). If it is serious, call an ambulance.</li>
<li><strong>Tourist information centre</strong> (JR Hakodate Station): <a href="tel:+81138235440">0138-23-5440</a>. <strong>Hakodate Mt. Ropeway:</strong> <a href="tel:+81138233105">0138-23-3105</a>. <strong>JR Hokkaido information:</strong> <a href="tel:+81112227111">011-222-7111</a>.</li>
</ul>
"""

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Coming from Sapporo? Our <a href="/blog/sapporo-station-guide?src=__SRCQ__">Sapporo Station guide</a> has the platforms and the other trips, and our <a href="/blog/new-chitose-airport-guide?src=__SRCQ__">New Chitose Airport guide</a> the trains from the airport. Our <a href="/blog/otaru-day-trip?src=__SRCQ__">Otaru day trip guide</a> and <a href="/blog/sapporo-snow-festival?src=__SRCQ__">Sapporo Snow Festival 2027 guide</a> cover the rest of a Hokkaido winter. For the whole trip, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

_PG = ("<a class=\"ps-btn2\" href=\"/%s-pocket?src=__SRCQ__\" onclick=\"try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}\" "
       "style=\"display:inline-block;text-decoration:none;margin:0 8px 8px 0;\">%s</a>")
SAVE_BOX = ("""<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">Pocket Guides for the way there: no app, works offline</h3>
<p>Most trips to Hakodate start at Sapporo Station or Tokyo Station. Each Pocket Guide has the exits, the platforms, lockers and help on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p>""" + "\\n".join(_PG % (k, n) for k, n in (("sapporo", "Sapporo Station Pocket Guide"), ("tokyo", "Tokyo Station Pocket Guide"))) + """</p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""").replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 5 December 2026 against JR Hokkaido, Hakodate City, Hakodate&rsquo;s official tourism site, Hakodate Winter Lights, Hakodate Mt. Ropeway, Hakodate Bus, the airport shuttle bus, Hakodate Airport, Goryokaku Tower, the Hakodate Magistrate&rsquo;s Office, the Old Public Hall, the Morning Market, Kanemori Red Brick Warehouse, the Tropical Botanical Garden, the Japan Meteorological Agency and the National Astronomical Observatory of Japan. The two-day plan and the connections between trains are our own reading of the timetables. There are no prices on this page. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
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
    + _card("Sapporo Station Guide", "The platforms, the Airport Train, the trains to Hakodate, lockers and help.", "/blog/sapporo-station-guide", "Station Guide")
    + _card("Otaru Day Trip from Sapporo", "The canal, the last trains back and what runs in winter.", "/blog/otaru-day-trip", "Destination Guide")
    + _card("Cherry Blossoms in Japan 2027", "When and where, from the Japan Meteorological Agency's averages.", "/blog/japan-cherry-blossoms-2027", "Season Guide")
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




GYG_Q = "hakodate walking tour"   # widget results checked 5 Dec 2026: Hakodate walking tours (Motomachi and the red brick warehouses, a port walk with the ropeway)
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Hakodate tours")
           .replace("__BLURB__", "Walking tours of Motomachi, the Bay Area and Mt Hakodate, as listed by our partner. Check what is included, the meeting point and the cancellation terms before you book.")
           .replace("__MORE__", "See more Hakodate tours")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w140's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Mt Hakodate night view tours", "hakodate night view"),        # checked 5 Dec 2026: night view tours
             ("Morning Market tours", "hakodate morning market")]          # checked 5 Dec 2026: a Morning Market tour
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
    '<p>Hakodate is the port city at the southern tip of Hokkaido, between two bays under Mt Hakodate, where the Shinkansen from Tokyo arrives. '
    'This guide puts the official answers for a winter or spring visit in one place: the trains from Sapporo and Tokyo and the last ones out, '
    'how to get up Mt Hakodate while the road is closed, the Christmas tree and the winter lights, Goryokaku, Motomachi and the Morning Market.</p>',
    toc_html,
    QUICK,
    GETTING,
    LAST,
    STATIONS,
    AIRPORT,
    AROUND,
    MT,
    GYG_BOX,
    GYG_PICKS_ROW,
    MARKET,
    XMAS,
    LIGHTS,
    GORYO,
    MOTO,
    YUNO,
    FOOD,
    INFO,
    WEAR,
    WEATHER,
    SPRING,
    EXAMPLE,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Going on to Sapporo?</strong> Our <a href="/blog/sapporo-station-guide">Sapporo Station guide</a> has the station, and our <a href="/blog/sapporo-snow-festival">Sapporo Snow Festival 2027 guide</a> the February festival. '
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "hakodate-night", 5 Dec 2026)
    __import__("hero_scene").scene("hakodate-night"),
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
for _bad in ("Temiya", "Sakaimachi", "Tenguyama", "Yoichi", "Nikka", "Minami-Otaru", "Snow Light Path"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the Hakodate article: %r" % _bad)
# no prices in our own words (owner's rule): none at all on this page
if "ps-fare" in _vis:
    die("a fare span on the Hakodate page")
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text)
if _yen:
    die("a price in the body copy: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the note's facts: said, not guessed
for _need in ("3 hours 29 minutes", "18:43", "22:41", "17:55", "18:40", "18:06", "23:57", "15 to 22 minutes",
              "about 18 km", "SAPICA", "22:40", "10:00 to 21:00", "20:30", "12 April 2027", "16:37", "19:35",
              "1 to 25 December 2026", "16:30 to 17:45", "150,000", "19, 20, 24 and 25 December",
              "1 December 2026 to 28 February 2027", "8 to 30 January 2027", "5 to 27 February 2027", "1864",
              "9:00 to 18:00", "16:45", "26 January 2027", "24 March", "about 250 shops", "just after 14:00",
              "41 cm", "28 April", "0138-30-1199", "3 days", "about 20 minutes"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# not verified or prices kept off the page (hakodate-sources.md "Prices" and "Not verified")
for _w in ("1,800", "1,200", "9,770", "6,600", "3,170", "440", "800", "Michelin", "night tour bus", "squid fishing",
           "Golden Week 2027 hours", "inspection in 2027", "languages spoken are", "must-see", "must not miss",
           "iconic", "hidden gem", "Eki-net", "eki-net"):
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
for _p in ("sapporo-pocket.html", "tokyo-pocket.html", "japan.html", "japan-budget.html",
           "blog/sapporo-station-guide.html", "blog/new-chitose-airport-guide.html", "blog/sapporo-snow-festival.html",
           "blog/otaru-day-trip.html", "blog/japan-cherry-blossoms-2027.html", "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/otaru-day-trip" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Otaru card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Hakodate travel guide: title card with the mountain and the city lights between two bays" width="680" height="340" loading="lazy">\n'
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
    """A dark title card in the style of the other route cards: the name, the mountain and the lights between two bays."""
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
    d.text((44 * S, 62 * S), "Hakodate", font=ImageFont.truetype(fb, 46 * S), fill=(255, 255, 255))
    d.text((44 * S, 118 * S), "Winter & spring", font=ImageFont.truetype(fb, 32 * S), fill=(255, 255, 255))
    d.text((46 * S, 178 * S), "From Sapporo and Tokyo", font=ImageFont.truetype(fb, 22 * S), fill=(200, 220, 255))
    d.text((46 * S, 220 * S), "Mt Hakodate, trams, lights", font=ImageFont.truetype(fr, 19 * S), fill=(214, 220, 235))

    d.rectangle((400 * S, 236 * S, 680 * S, 340 * S), fill=(24, 32, 72))                                              # bays
    d.polygon(((470 * S, 236 * S), (610 * S, 236 * S), (560 * S, 270 * S), (680 * S, 340 * S), (400 * S, 340 * S), (520 * S, 270 * S)),
              fill=(22, 26, 56))                                                                                        # land
    seed = 11
    for _ in range(220):
        seed = (seed * 1103515245 + 12345) % 2147483648
        y = 238 + (seed % 100) / 100.0 * 100
        seed = (seed * 1103515245 + 12345) % 2147483648
        f = (seed % 1000) / 1000.0 * 2 - 1
        h = 68 - (y - 236) / 34 * 46 if y < 270 else 22 + (y - 270) / 70 * 118
        x = 540 + f * h * 0.95
        c = (255, 214, 122) if seed % 3 else (255, 244, 220)
        d.ellipse(((x - 1.6) * S, (y - 1.6) * S, (x + 1.6) * S, (y + 1.6) * S), fill=c)
    d.polygon(((400 * S, 340 * S), (400 * S, 300 * S), (470 * S, 318 * S), (520 * S, 340 * S)), fill=(220, 228, 245))   # snowy slope
    d.polygon(((680 * S, 340 * S), (680 * S, 300 * S), (610 * S, 318 * S), (560 * S, 340 * S)), fill=(220, 228, 245))
    d.polygon(((430 * S, 236 * S), (520 * S, 200 * S), (560 * S, 214 * S), (650 * S, 236 * S)), fill=(52, 62, 110))      # far hills
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-hakodate-link): a sentence in the Sapporo Station guide's "To Hakodate and the Shinkansen"
#      item and one at the end of the New Chitose Airport guide's "Going on to Hakodate" item. Checked before writing.
LINK_A = '<a href="/blog/hakodate-guide?src=%s" style="color:#00C9A7;text-decoration:underline;">%s</a>'
_SPK = "The Sapporo Tourist Association gives about 3 hours 30 minutes to Hakodate."
_NCA = "Change at Minami-Chitose, where the limited express trains leave from the same platform. JR says all seats on those limited expresses are reserved.</li>"
LINKS = [
    ("sapporo-station-guide.html", _SPK,
     _SPK + ' <span class="ps-hakodate-link">Our ' + LINK_A % ("sapporo_station", "Hakodate guide") + " has the last trains back, Mt Hakodate in winter and the winter lights.</span>"),
    ("new-chitose-airport-guide.html", _NCA,
     _NCA[:-5] + ' <span class="ps-hakodate-link">For Hakodate itself, see our ' + LINK_A % ("new_chitose", "Hakodate guide") + ".</span></li>"),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-hakodate-link" in _txt:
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
    changed.append(_f + " (link to the Hakodate article)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
