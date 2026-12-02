#!/usr/bin/env python3
"""
w101: new page /blog/nagasaki-day-trip (30 Nov 2026). An article for the searches "nagasaki day trip", "fukuoka to
nagasaki" and "gunkanjima tour" (owner's Keyword Planner export of 30 Nov 2026, 100 to 1K a month each; "nagasaki"
itself 10K to 100K): the train from Hakata (Relay Kamome and the Nishi-Kyushu Shinkansen Kamome, one change at
Takeo-Onsen), the rail passes, the Kyushu-go highway bus, Nagasaki Station, the tram and its 1-day ticket, the Atomic
Bomb Museum, Peace Park and the hypocentre, Dejima, Oura Cathedral and Glover Garden, the Gunkanjima landing tours and
their rules, the Mt Inasa night view, a sample day from Fukuoka, the airport bus and the trip cost calculator. Built
from the Beppu generator (w100): same template, helpers, tables, FAQ, related posts and the one Sources list; official
sources are NAMED in plain text, never linked (D59). No Pocket Guide of its own: it sends readers to the Hakata Station
Pocket Guide.

Run from the repo root:  python3 tools/w101_nagasaki_day_trip_page.py   (right after w100 in CLAUDE.md's order)
Then: w48 and w49 (the trip picker), w64, w88, w65, w66, w69, w75 (Packy, topic "fukuoka", starters "nagasaki"), w76,
w77 (band, kind "beyond"), w79, w87, w92, w97 and w72 (see CLAUDE.md for the order). A destination article, not a station
guide: a card on /blog (this script), none on Travel Essentials.

Facts: ONLY from docs/research/nagasaki-sources.md (read 30 Nov 2026 from JR Kyushu, the Japan Rail Pass site, Kyushu
Kyuko Bus, Nagasaki Ken-ei Bus, Nagasaki Airport, Nagasaki Electric Tramway, the Atomic Bomb Museum, Glover Garden,
Dejima, Oura Cathedral, Nagasaki City and its tourism site, the prefecture's English guide and, for the Gunkanjima
landing rules only, one licensed operator's FAQ, named as such). Train times come from JR Kyushu's timetable for one
weekday, so the page says "about". The sample day is ours, built from those timetables and hours, and says so. Not
confirmed, so the page gives an action: the regular JR fare, first and last trams, which station exit leads to the
tram, coin lockers at the station, Gunkanjima tour prices and landing rates, and the ropeway's shuttle bus details.

Partner blocks (no Klook, hotels, car rental, luggage or Shinkansen box): a tours and tickets search for Nagasaki
(placement gyg-nagasaki-day-trip, cmp ps-nagasaki-day-trip-gyg) with a "Popular" row of two searches under it
(Gunkanjima landing tours; Nagasaki night view tours; placement gyg-nagasaki-day-trip-picks, cmp
ps-nagasaki-day-trip-1 and -2) and the eSIM tiles copied from the Japan guide (placement airalo-nagasaki-day-trip).
SafetyWing comes from w64.

Hero: no photo, a drawn scene (tools/hero_scene.py, kind "harbour-night": the city's lights on the hills round the
harbour, a bridge and a boat). The blog card image public/images/nagasaki-day-trip-card-680.webp is drawn here with
Pillow; an existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/nagasaki-day-trip.html from the site template taken from
     public/blog/japan-travel-packing-guide.html plus new body content.
  2. Makes public/images/nagasaki-day-trip-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Beppu Hells card.
  4. Adds the page to public/sitemap.xml.
The links to this page from the Hakata Station article and the Beppu article are written by their own generators (w98,
w100). Aborts without writing anything if an expected anchor is missing.
"""
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import os, re, sys, json, html
from urllib.parse import quote

ROOT = os.getcwd()
BLOG = os.path.join(ROOT, "public", "blog")
SITEMAP = os.path.join(ROOT, "public", "sitemap.xml")
BLOGLIST = os.path.join(ROOT, "public", "blog.html")
TEMPLATE = os.path.join(BLOG, "japan-travel-packing-guide.html")
SLUG = "nagasaki-day-trip"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-11-30"
READ_MIN = 14   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_nagasaki"   # ?src= on our own links from this page

TITLE = "Nagasaki Day Trip from Fukuoka 2026: Train, Tram, Peace Park, Gunkanjima | PackSmart Blog"
H1 = "Nagasaki Day Trip from Fukuoka 2026: Train, Tram, Peace Park, Gunkanjima"
DESC = ("Fukuoka to Nagasaki in about 1 h 25 by train, the 600-yen tram pass, the Atomic Bomb Museum, Glover Garden, "
        "Gunkanjima landing tours and the night view.")
KEYWORDS = ("Nagasaki day trip, Fukuoka to Nagasaki, Hakata to Nagasaki Kamome, Nagasaki JR Pass, Nagasaki tram day pass, "
            "Nagasaki Atomic Bomb Museum, Gunkanjima tour, Hashima landing, Glover Garden, Mt Inasa night view")
CARD_IMG = "nagasaki-day-trip-card-680.webp"
CARD_TEXT = ("The train from Hakata, the tram and its day pass, the Peace Park and museum, Glover Garden, Gunkanjima "
             "landing tours and the night view, in one day.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 30 November 2026; the URLs are in
#      docs/research/nagasaki-sources.md.
CHECKED = "Checked 30 November 2026."
SRC = {
    "jrkhakata": "JR Kyushu: Hakata Station departure timetable (Monday 30 November 2026, Japanese)",
    "jrknagasaki": "JR Kyushu: Nagasaki Station departure timetable (Monday 30 November 2026, Japanese)",
    "jrkkamome": "JR Kyushu: Relay KAMOME and Nishi Kyushu Shinkansen KAMOME",
    "jrkpass": "JR Kyushu: JR KYUSHU RAIL PASS",
    "jrkst": "JR Kyushu: Nagasaki Station",
    "jrproute": "Japan Rail Pass: where it is valid, and the trains and cars it covers",
    "dnaccess": "Discover Nagasaki (Nagasaki Prefecture's official guide): access",
    "kyg": "Kyushu Kyuko Bus: Kyushu-go, timetable from 1 April 2026 and fares (Japanese)",
    "kenei": "Nagasaki Ken-ei Bus: highway bus to Fukuoka (Japanese)",
    "keneiair": "Nagasaki Ken-ei Bus: airport limousine bus and timetable, 1 December 2026 to 4 January 2027 (Japanese)",
    "ngsair": "Nagasaki Airport: buses",
    "tic": "Nagasaki City tourism: General Tourist Information Center and hands-free sightseeing (Japanese)",
    "tram": "Nagasaki Electric Tramway: how to ride, fares, transfers, 1-day and mobile tickets, routes and nearest stops",
    "abm": "Nagasaki Atomic Bomb Museum: hours, admission, FAQ, access and the renewal notice (Japanese)",
    "peace": "Nagasaki City peace site: the Atomic Bomb Museum",
    "atpeace": "Nagasaki City tourism: Peace Park and the hypocentre (Japanese)",
    "glover": "Glover Garden: hours, admission and access (Japanese)",
    "oura": "Oura Cathedral: visitor guide",
    "atoura": "Nagasaki City tourism: Glover Garden and Oura Cathedral (Japanese)",
    "dejima": "Dejima: hours and admission (Japanese)",
    "atdejima": "Nagasaki City tourism: Dejima (Japanese)",
    "atgun": "Nagasaki City tourism: Gunkanjima and the landing tours (Japanese)",
    "dngun": "Discover Nagasaki: Gunkanjima landing tours",
    "citygun": "Nagasaki City: Gunkanjima facility fee (Japanese)",
    "yamasa": "Yamasa Kaiun (a licensed Gunkanjima tour operator): questions and answers (Japanese)",
    "atinasa": "Nagasaki City tourism: Mt Inasa and the Nagasaki Ropeway (Japanese)",
    "dninasa": "Discover Nagasaki: getting to Mt Inasa",
    "yakei": "Nagasaki City night view site (Japanese)",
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


airalo = block("airalo-japan").replace("airalo-japan", "airalo-nagasaki-day-trip")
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
    ("How do I get from Fukuoka to Nagasaki?",
     "By train from Hakata: the limited express Relay Kamome to Takeo-Onsen, then the Nishi-Kyushu Shinkansen Kamome on the same platform to Nagasaki. "
     "About 1 hour 25 minutes on the fastest trains and up to about 1 hour 49 minutes on others, 22 a day (JR Kyushu's timetable for Monday 30 November 2026). "
     "Or the Kyushu-go highway bus from Hakata Bus Terminal or Tenjin: about 2 hours 7 to 2 hours 23 minutes on the Super Non-Stop buses from Tenjin, 2,900 yen one way."),
    ("Does the JR Pass cover the Kamome to Nagasaki?",
     "Yes. The Japan Rail Pass covers the Relay Kamome (a limited express) and the Nishi-Kyushu Shinkansen Kamome; the Nozomi and Mizuho rule does not apply. "
     "The Kamome has no Green Car, and the Relay Kamome's DX Green seats cost extra. JR Kyushu's Northern Kyushu and All Kyushu passes cover both trains too."),
    ("Can you do Nagasaki as a day trip from Fukuoka?",
     "Yes. The first train leaves Hakata at about 6:00 (Nagasaki 7:33), and the last train back leaves Nagasaki at about 22:10 (Hakata 23:41), "
     "so you can see the Peace Park and museum, Dejima, Glover Garden and even the night view from Mt Inasa in one day. Times are from one weekday's timetable, so check your date."),
    ("How much is the tram in Nagasaki?",
     "A flat 150 yen for adults and 80 yen for children, wherever you go. The 1-day ticket costs 600 yen (child 300 yen); it is not sold on the tram, so buy it at the tourist information centre "
     "in Nagasaki Station, a hotel on the line or in an app. IC cards and contactless credit cards work, and with them a change at four stops is free within 30 minutes."),
    ("How much is the Nagasaki Atomic Bomb Museum?",
     "200 yen for adults (15 and over); high school students and younger are free. It is open 8:30 to 17:30 (to 18:30 from May to August), closed 29 to 31 December. "
     "The audio guide costs 160 yen. Parts of the exhibition are closed for renewal until March 2027; the rest stays open."),
    ("How do I visit Gunkanjima?",
     "Only on a landing tour by one of the five boat companies Nagasaki City allows, each with a morning and an afternoon sailing; all need booking. Tours take about 1 hour 30 minutes to 3 hours 10 minutes. "
     "The city charges a facility fee of 650 yen for adults (320 yen for children) on top of the boat fare. Landing needs waves of 0.5 m or less and wind of 5 m/s or less, "
     "so tours can sail without landing, even on a calm-looking day."),
    ("Can children land on Gunkanjima?",
     "One licensed operator, Yamasa Kaiun, says children below primary school age cannot land and wait on board with a guardian, and that visitors must be able to walk the tour unaided. "
     "Ask your operator before you book, as the city's own pages we read do not state an age rule."),
    ("How do I get to the Mt Inasa night view?",
     "Take a bus (No. 3 or 4) from the Nagasaki Ekimae stop to Ropeway-mae, about 6 minutes, then walk about 3 minutes to the Nagasaki Ropeway. The ropeway runs 9:00 to 22:00 "
     "and costs 1,900 yen return for adults. Nagasaki City's tourism site also lists a free shuttle bus from city hotels, booked on the ropeway's site on the day."),
    ("How do I get from Nagasaki Airport to the city?",
     "By the airport limousine bus: 1,400 yen (child 700 yen), about 43 minutes to Nagasaki Station on the route via Shinchi Chinatown, or about 55 minutes on the route via the Peace Park. "
     "No reservation; pay when you get off, by cash or IC card."),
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
    "about": [{"@type": "City", "name": "Nagasaki"}, {"@type": "City", "name": "Fukuoka"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Nagasaki Day Trip", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)



TOC = [
    ("quick", "Quick answer: train, tram, the big sights"),
    ("train", "Fukuoka to Nagasaki by train"),
    ("passes", "The JR Pass and JR Kyushu's passes"),
    ("bus", "The highway bus instead"),
    ("station", "Nagasaki Station: help and bags"),
    ("tram", "The tram and its 1-day ticket"),
    ("peace", "The Atomic Bomb Museum and Peace Park"),
    ("south", "Dejima, Chinatown, Oura Cathedral and Glover Garden"),
    ("gunkanjima", "Gunkanjima: the landing tours"),
    ("night", "The night view from Mt Inasa"),
    ("day", "A day from Fukuoka, start to finish"),
    ("airport", "From Nagasaki Airport"),
    ("costs", "What it costs: the trip planner"),
    ("save-offline", "The Hakata Pocket Guide"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "train": "Train", "passes": "JR Pass", "bus": "Bus", "station": "Station", "tram": "Tram",
    "peace": "Peace Park", "south": "Glover Garden", "gunkanjima": "Gunkanjima", "night": "Night view", "day": "A day",
    "airport": "Airport", "costs": "Costs", "save-offline": "Pocket Guide", "sources": "Sources", "faq": "FAQ",
    "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Train, tram, sights"),
    ("train", "&#128645;", "Train", "About 1 h 25 from Hakata"),
    ("tram", "&#128651;", "Tram", "150 yen, 600 a day"),
    ("peace", "&#128330;&#65039;", "Peace Park", "The museum, 200 yen"),
    ("south", "&#9962;", "Glover Garden", "Oura, Dejima"),
    ("gunkanjima", "&#9973;", "Gunkanjima", "Landing tours"),
    ("night", "&#127747;", "Night view", "Mt Inasa ropeway"),
    ("day", "&#128336;", "A day", "Start to finish"),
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
<h2>Quick answer: a Nagasaki day trip from Fukuoka</h2>
<ul>
<li><strong>Train:</strong> from <strong>Hakata</strong>, the limited express <strong>Relay Kamome</strong> to Takeo-Onsen, then the <strong>Kamome</strong> Shinkansen on the same platform to Nagasaki: about <strong>1 h 25</strong> on the fastest trains, 22 a day. One ticket covers both if you change without leaving the gates.</li>
<li><strong>JR Pass:</strong> covers both trains (no Nozomi-style rule). JR Kyushu&rsquo;s Northern Kyushu pass covers them too.</li>
<li><strong>Last train back:</strong> about <strong>22:10</strong> from Nagasaki (Hakata about 23:41).</li>
<li><strong>Tram:</strong> a flat <strong>150 yen</strong>, or a <strong>600-yen</strong> 1-day ticket (not sold on the tram). IC cards and contactless cards work.</li>
<li><strong>Atomic Bomb Museum:</strong> <strong>200 yen</strong>, 8:30 to 17:30; about 12 minutes by tram from the station.</li>
<li><strong>Gunkanjima:</strong> only on a booked landing tour (five licensed boat companies); landing depends on the waves and wind.</li>
<li><strong>Night view:</strong> the Nagasaki Ropeway up Mt Inasa runs to 22:00, so it fits before the last train.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">Times are from JR Kyushu&rsquo;s timetable for one weekday; prices and hours from the operators and Nagasaki City, checked 30 Nov 2026. Check them for your date.</p>
</div>"""

TRAIN = """<h2 id="train">Fukuoka to Nagasaki by train</h2>
<p>There is no through train. From Hakata the limited express <strong>Relay Kamome</strong> runs to <strong>Takeo-Onsen</strong>, where the <strong>Nishi-Kyushu Shinkansen Kamome</strong> waits &ldquo;on the same platform&rdquo; for Nagasaki: the change is usually 3 minutes. JR Kyushu: &ldquo;If you transfer to the &lsquo;Nishi Kyushu Shinkansen KAMOME&rsquo; without exiting the ticket gate on the day of boarding, a single ticket will be issued.&rdquo;</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Train</th><th>Hakata to Nagasaki, example</th><th>Nagasaki to Hakata, example</th></tr></thead>
<tbody>
<tr><td><strong>Fastest</strong></td><td>About 10:03 to 11:28 (1 h 25 min)</td><td>About 9:50 to 11:10 (1 h 20 min)</td></tr>
<tr><td><strong>Slower</strong></td><td>About 7:16 to 8:59 (1 h 43 min)</td><td>About 7:46 to 9:25 (1 h 39 min)</td></tr>
<tr><td><strong>First</strong></td><td>About 6:00 to 7:33</td><td>About 6:17 to 7:55</td></tr>
<tr><td><strong>Last</strong></td><td>About 22:11 to 23:44</td><td>About 22:10 to 23:41</td></tr>
</tbody></table></div>
<ul>
<li><strong>How often:</strong> 22 a day each way, about one an hour (two in some morning and evening hours). From Hakata there is none between about 8:54 and 10:03.</li>
<li><strong>Times</strong> are from JR Kyushu&rsquo;s timetable for Monday 30 November 2026; all those trains run daily, but times can change on some dates. Check your day.</li>
<li><strong>Seats:</strong> the Kamome has 6 cars, reserved seats in car 1 and non-reserved in cars 4 to 6, no Green Car, &ldquo;A space for storing large luggage ... near the entrances of all the carriages&rdquo;, charging ports at all seats and free Wi-Fi. The Relay Kamome has no on-board sales.</li>
<li><strong>The fare</strong> (the base fare plus the limited express and Shinkansen charges) was not on the official pages we could read: check it at a JR ticket machine or office. Children 6 to 11 pay half.</li>
<li><strong>Prefer the bus?</strong> The highway bus is cheaper and slower; see below.</li>
</ul>
""" + sources(["jrkhakata", "jrknagasaki", "jrkkamome", "dnaccess"], "Train times were read from one weekday&rsquo;s timetable: check the official timetable for your train.")

PASSES = """<h2 id="passes">The JR Pass and JR Kyushu&rsquo;s passes</h2>
<ul>
<li><strong>Japan Rail Pass:</strong> it covers limited express trains, so the Relay Kamome, and the Japan Rail Pass site puts &ldquo;all trains on the ... Nishi Kyushu Shinkansen lines&rdquo; with the Hikari and Sakura: the ordinary cars are covered. The Nozomi and Mizuho rule does not touch the Kamome. &ldquo;There are no Green Cars ... on all &lsquo;KAMOME&rsquo; trains&rdquo;; the Relay Kamome&rsquo;s DX Green seats need a separate charge.</li>
<li><strong>JR Kyushu Rail Pass:</strong> the Kamome and Relay Kamome are covered by the <strong>Northern Kyushu</strong> pass (3 days 15,000 yen, 5 days 17,000 yen, adult) and the <strong>All Kyushu</strong> pass (3 days 22,000 yen), not the Southern Kyushu pass. Consecutive days; foreign passport and temporary visitor status; carry your passport.</li>
<li><strong>Seat reservations with the JR Kyushu pass:</strong> JR Kyushu says these two trains are not in its online pass booking: reserve at a JR station ticket counter after you arrive, or ride in a non-reserved car with the pass alone. The Northern Kyushu pass includes up to 6 reservations, the All Kyushu pass unlimited; a Kamome and its Relay Kamome count as one.</li>
<li><strong>Buying a pass at Nagasaki:</strong> both passes can be bought and exchanged at Nagasaki Station (ticket counters 7:00 to 21:00).</li>
</ul>
""" + sources(["jrproute", "jrkpass", "jrkkamome", "jrkst"])

BUS = """<h2 id="bus">The highway bus instead</h2>
<ul>
<li><strong>Kyushu-go</strong> (Kyushu Kyuko Bus) runs from <strong>Hakata Bus Terminal</strong>, the <strong>Nishitetsu Tenjin Expressway Bus Terminal</strong> and some buses from Fukuoka Airport&rsquo;s international terminal to <strong>Nagasaki Ekimae</strong>, also stopping at Heiwa Koen (Peace Park).</li>
<li><strong>Time:</strong> the &ldquo;Super Non-Stop&rdquo; buses take &ldquo;roughly 2 h 7 min. to 2 h 23 min. between Fukuoka (Tenjin) and Nagasaki Ekimae&rdquo;; the stopping buses take longer.</li>
<li><strong>Fare:</strong> <strong>2,900 yen</strong> adult one way, children half; a return ticket costs 5,400 yen. The IC card nimoca can be used (not on extra buses).</li>
<li><strong>Booking:</strong> &ldquo;It is a reservation system&rdquo;, and &ldquo;It is often full, mainly at weekends.&rdquo; Empty seats on the day can be taken without a booking.</li>
<li><strong>Times</strong> (from 1 April 2026): from Hakata Bus Terminal 5:59 to 22:34, about every 15 to 30 minutes in the day; from Nagasaki 5:30 to 21:15. Some run only on Fridays to Sundays and holidays.</li>
<li>On board: free Wi-Fi, charging plugs and a toilet (extra buses may have none of these).</li>
</ul>
""" + sources(["kyg", "kenei", "dnaccess"])

STATION = """<h2 id="station">Nagasaki Station: help and bags</h2>
<ul>
<li><strong>Tourist information:</strong> the Nagasaki City General Tourist Information Center is &ldquo;inside JR Nagasaki Station, next to the Shinkansen ticket gates&rdquo;, <strong>8:00 to 19:00</strong> every day, help in Japanese, English and French. It has no phone number any more. It sells the tram 1-day ticket, the bus 1-day ticket and ropeway tickets.</li>
<li><strong>Hands-free sightseeing:</strong> leave your bags at the centre between 9:00 and 14:00 for <strong>1,000 yen a piece</strong>, no booking, and they are delivered by 18:00 to one of the listed hotels in the city.</li>
<li><strong>Coin lockers:</strong> JR Kyushu lists coin lockers at Nagasaki Station; the city tourism site mentions about 600 yen. Where they are and their sizes are not stated: ask at the centre.</li>
<li><strong>The tram:</strong> the stop is <strong>Nagasaki Ekimae</strong> (Nagasaki Station). Which exit leads to it is not on the pages we read; follow the tram signs or ask at the centre.</li>
</ul>
""" + sources(["tic", "jrkst", "tram"])

TRAM = """<h2 id="tram">The tram and its 1-day ticket</h2>
<ul>
<li><strong>Fare:</strong> a flat <strong>150 yen</strong> adult, 80 yen child, &ldquo;regardless of the section&rdquo;. Board at the rear, get off at the front and pay as you leave.</li>
<li><strong>Paying:</strong> &ldquo;nationwide IC transport cards, credit card touch and cash&rdquo;. With a card, touch the reader when you board and when you get off. Cash: &ldquo;Only coins and 1,000 yen notes are accepted&rdquo; by the change machines, and no change is given at the fare box.</li>
<li><strong>Free change:</strong> with an IC or contactless card, a change at <strong>Shinchi Chukagai</strong>, Shiyakusho, Nagasaki Ekimae or Nishihama-machi makes the second ride free, if you board within 30 minutes. Cash riders pay again.</li>
<li><strong>1-day ticket:</strong> <strong>600 yen</strong> adult, 300 yen child, all lines all day. &ldquo;Not sold on the tram&rdquo;: buy it at the tourist information centre in the station, hotels on the line or the tram company&rsquo;s offices, or as a mobile ticket in an app (also a 24-hour ticket, 700 yen). Show it to the driver when you get off. Four rides or more and it pays off.</li>
<li><strong>Children ride free</strong> on every third Sunday of the month.</li>
</ul>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>For</th><th>Tram stop</th><th>Route</th><th>From Nagasaki Ekimae, about</th></tr></thead>
<tbody>
<tr><td><strong>Atomic Bomb Museum</strong></td><td>Genbaku Shiryokan (Atomic Bomb Museum)</td><td>1 or 3, bound for Akasako</td><td>12 min, then about 5 min on foot</td></tr>
<tr><td><strong>Peace Park, hypocentre</strong></td><td>Heiwa Koen (Peace Park)</td><td>1 or 3, bound for Akasako</td><td>13 to 15 min</td></tr>
<tr><td><strong>Dejima</strong></td><td>Dejima</td><td>1</td><td>6 min</td></tr>
<tr><td><strong>Chinatown</strong></td><td>Shinchi Chukagai</td><td>1 (then 5)</td><td>9 min</td></tr>
<tr><td><strong>Oura Cathedral, Glover Garden</strong></td><td>Oura Tenshudo</td><td>1 to Shinchi Chukagai, change to 5</td><td>About 7 + 4 min, then 5 to 7 min on foot</td></tr>
</tbody></table></div>
<p>Route 1 runs about every 7 minutes in the day, route 3 about every 10, route 5 about every 11. The first and last trams were not readable on the tram company&rsquo;s timetables, so check them at the stop if you are out early or late.</p>
""" + sources(["tram", "atpeace", "atoura", "atdejima"])

PEACE = """<h2 id="peace">The Atomic Bomb Museum and Peace Park</h2>
<p>&ldquo;At 11:02 a.m. on August 9, 1945, the explosion of an atomic bomb devastated Nagasaki&rdquo; (Nagasaki City). The museum, the hypocentre and the Peace Park are a few minutes&rsquo; walk apart, north of the station.</p>
<ul>
<li><strong>Nagasaki Atomic Bomb Museum:</strong> <strong>200 yen</strong> for adults (15 and over); high school students and younger are free. Open <strong>8:30 to 17:30</strong> (last entry 17:00), 8:30 to 18:30 from May to August, to 20:00 from 7 to 9 August; closed 29 to 31 December; free on 9 August. Pay by cash, card, e-money or QR code. Allow &ldquo;about 1 hour&rdquo;.</li>
<li><strong>Renewal work:</strong> parts of the exhibition are closed until March 2027 (planned); &ldquo;Areas not under work can be seen as usual&rdquo;.</li>
<li><strong>Audio guide:</strong> 160 yen, in 11 languages including English, Chinese, Korean, Spanish, German and French; it cannot be booked. Free volunteer &ldquo;Peace Guides&rdquo; from 10:00 to 16:00, ask at the entrance.</li>
<li><strong>Photos:</strong> allowed, but no flash, tripods or selfie sticks in the exhibition rooms, and none of two named works (the &ldquo;Atomic Bomb Panels&rdquo; and &ldquo;The boy standing by the crematory&rdquo;).</li>
<li><strong>Bags:</strong> coin lockers (100 yen, returned) and 200-yen lockers for suitcases.</li>
<li><strong>The hypocentre:</strong> a black granite pillar marks where the bomb &ldquo;exploded about 500 m above&rdquo;; part of the wall of the former Urakami Cathedral stands beside it. About 1 minute from the Heiwa Koen tram stop.</li>
<li><strong>Peace Park:</strong> &ldquo;on a small hill north of the hypocentre park&rdquo;, up stone steps from the tram stop: the 9.7 m Peace Statue, whose &ldquo;right hand pointing to the sky shows the threat of the atomic bomb, the left hand stretched out level shows peace&rdquo;, and the Fountain of Peace.</li>
</ul>
""" + sources(["abm", "peace", "atpeace"], "Hours and the renewal dates can change: check the museum before you go.")

SOUTH = """<h2 id="south">Dejima, Chinatown, Oura Cathedral and Glover Garden</h2>
<ul>
<li><strong>Dejima:</strong> for about 200 years &ldquo;Japan&rsquo;s only window open to the West&rdquo;, with 16 restored buildings. <strong>1,100 yen</strong> adult, 550 yen students; <strong>8:00 to 21:00</strong> (last entry 20:40), every day; no re-entry. Cards and IC cards accepted. Tram to Dejima, &ldquo;right there&rdquo;.</li>
<li><strong>Shinchi Chinatown:</strong> the Shinchi Chukagai tram stop, where you change to route 5 for Oura.</li>
<li><strong>Oura Cathedral:</strong> a National Treasure, part of the World Heritage &ldquo;Hidden Christian Sites in the Nagasaki Region&rdquo;, &ldquo;the oldest existing church in Japan&rdquo; (1864). <strong>1,000 yen</strong> adult (with the museum next door); 8:30 to 18:00 from March to October, to 17:30 from November to February, last entry 30 minutes before. &ldquo;Taking photographs inside the church is prohibited.&rdquo; A long staircase leads up to it.</li>
<li><strong>Glover Garden:</strong> just above Oura: nine historic houses, and the former Glover House, part of the World Heritage &ldquo;Sites of Japan&rsquo;s Meiji Industrial Revolution&rdquo;. <strong>1,300 yen</strong> adult, 650 yen students. Open 8:00 to 18:00, and <strong>to 20:00 from 1 November to 31 December</strong> (last entry 20 minutes before closing). One of its gates does not take cards.</li>
<li><strong>Easier on the legs:</strong> the free Glover Sky Road lift (6:00 to 23:30), about 3 minutes from the Ishibashi tram stop, takes you up to the top of the garden; moving walkways and escalators help inside.</li>
</ul>
""" + sources(["dejima", "atdejima", "oura", "atoura", "glover", "tram"])

GUNKANJIMA = """<h2 id="gunkanjima">Gunkanjima: the landing tours</h2>
<p>Gunkanjima (Hashima), &ldquo;about 40 minutes by boat from Nagasaki Port&rdquo;, was a coal-mining island of about 5,300 people that closed in 1974. It is part of the World Heritage &ldquo;Sites of Japan&rsquo;s Meiji Industrial Revolution&rdquo;.</p>
<ul>
<li><strong>Only on a tour:</strong> &ldquo;To land on Gunkanjima you must join a Gunkanjima landing tour run by one of the boat companies.&rdquo; Five companies are allowed (Yamasa Kaiun, Gunkanjima Concierge, Gunkanjima Cruise, Seaman Company and 7th Ebisumaru), each with a morning and an afternoon sailing. &ldquo;All need advance booking.&rdquo;</li>
<li><strong>How long:</strong> about 1 hour 30 minutes to 3 hours 10 minutes from departure to return, depending on the company; a little under an hour on the island, in a guided group. Each company leaves from its own pier, and check-in is before the departure time.</li>
<li><strong>Facility fee:</strong> Nagasaki City charges <strong>650 yen</strong> (15 and over) and <strong>320 yen</strong> (children) on top of the boat fare.</li>
<li><strong>The weather rule:</strong> &ldquo;landing needs ... a wave height of 0.5 m or less and a wind speed of 5 m/s or less&rdquo;. The prefecture: &ldquo;you might not be able to land even when the weather seems calm.&rdquo; One operator says the decision to sail is made 30 minutes before departure.</li>
<li><strong>What to bring:</strong> &ldquo;No high heels ... or sandals&rdquo;, &ldquo;No umbrellas&rdquo; (a raincoat instead), &ldquo;No toilet&rdquo; on the island and no vending machines, so bring a drink; seasickness tablets if you need them. No luggage storage on the island.</li>
<li><strong>Children:</strong> one licensed operator (Yamasa Kaiun) says children below primary school age cannot land and wait on board with a guardian, and visitors must walk the tour unaided. Ask your operator before you book.</li>
<li><strong>Prices and landing rates:</strong> we have not checked the companies&rsquo; tour prices or how often they land. Compare them before you book.</li>
</ul>
<p>Planning it into a day trip: a tour takes most of a morning or afternoon, so leave the Peace Park or Glover Garden for the other half, and book a seat on a later train home.</p>
""" + sources(["atgun", "dngun", "citygun", "yamasa"])

NIGHT = """<h2 id="night">The night view from Mt Inasa</h2>
<ul>
<li><strong>The claim, in the prefecture&rsquo;s words:</strong> &ldquo;In 2021, the night view of Nagasaki city is internationally recognized as one of the &lsquo;World&rsquo;s New Top 3 Night Views,&rsquo; alongside Monaco and Shanghai.&rdquo;</li>
<li><strong>Nagasaki Ropeway:</strong> about 5 minutes up to the 333 m summit, then 3 minutes&rsquo; walk to the observatory. <strong>9:00 to 22:00</strong>, every day (runs may stop for weather). Return <strong>1,900 yen</strong> adult and high school, 950 yen primary; one way 1,040 yen.</li>
<li><strong>Getting there:</strong> bus No. 3 or 4 from the Nagasaki Ekimae bus stop to Ropeway-mae, about 6 minutes, then about 3 minutes&rsquo; walk to the ropeway&rsquo;s Fuchi Jinja station. The prefecture puts station to summit at about 20 to 30 minutes.</li>
<li><strong>Free shuttle bus:</strong> Nagasaki City&rsquo;s tourism site lists a free bus from city-centre hotels to the ropeway, booked on the ropeway&rsquo;s own site on the day; the prefecture says 19:00 to 22:00. We could not read the ropeway&rsquo;s site, so check the stops and times there.</li>
<li><strong>Back to Fukuoka the same night:</strong> the last train leaves Nagasaki at about 22:10, so come down by about 21:00 to be safe.</li>
</ul>
""" + sources(["atinasa", "dninasa", "yakei"])

DAY = """<h2 id="day">A day from Fukuoka, start to finish</h2>
<p>A sample day we put together from JR Kyushu&rsquo;s timetable for one weekday and the opening hours above. It is not an official plan: check the times for your date.</p>
<ol>
<li><strong>About 8:12</strong> from Hakata (Relay Kamome, change at Takeo-Onsen), Nagasaki about 9:54. Buy a tram 1-day ticket at the tourist information centre in the station, and leave big bags there or in a locker.</li>
<li><strong>Peace Park, the hypocentre and the Atomic Bomb Museum:</strong> tram 1 or 3 towards Akasako; allow about 2 hours.</li>
<li><strong>Lunch in Shinchi Chinatown</strong>, then <strong>Dejima</strong> (open to 21:00).</li>
<li><strong>Oura Cathedral and Glover Garden:</strong> change to route 5 at Shinchi Chukagai; Glover Garden stays open to 20:00 in November and December.</li>
<li><strong>Mt Inasa</strong> after dark: bus to Ropeway-mae, the ropeway to the top.</li>
<li><strong>About 21:18 or 22:10</strong> back from Nagasaki (Hakata about 22:47 or 23:41).</li>
</ol>
<p><strong>With Gunkanjima:</strong> swap one half of the day for a landing tour, and keep the other for the Peace Park or Glover Garden.</p>
""" + sources(["jrkhakata", "jrknagasaki", "abm", "dejima", "glover", "atinasa"])

AIRPORT = """<h2 id="airport">From Nagasaki Airport</h2>
<ul>
<li>The <strong>airport limousine bus</strong> (Nagasaki Ken-ei Bus and Nagasaki Bus): via the expressway and Shinchi Chinatown from airport stop 5, about <strong>43 minutes</strong> to Nagasaki Ekimae (for example 9:15 to 9:58); or via the Peace Park from stop 4, about 55 minutes.</li>
<li><strong>Fare:</strong> <strong>1,400 yen</strong> adult, 700 yen child. &ldquo;No seat reservation needed&rdquo;; &ldquo;Pay when you get off&rdquo;, by cash or IC card (no change for 2,000-yen and bigger notes).</li>
<li><strong>Times</strong> (1 December 2026 to 4 January 2027): first from the airport 8:55, last 21:55. Going back, Ken-ei asks you to &ldquo;take a bus that arrives two hours before your flight&rdquo;.</li>
</ul>
""" + sources(["keneiair", "ngsair"])

COSTS = """<h2 id="costs">What it costs: the trip planner</h2>
<p>The official prices on this page, checked on 30 November 2026: the tram 1-day ticket, 600 yen; the Atomic Bomb Museum, 200 yen; Dejima, 1,100 yen; Oura Cathedral, 1,000 yen; Glover Garden, 1,300 yen; the ropeway, 1,900 yen return; the Gunkanjima facility fee, 650 yen plus the tour; the highway bus from Fukuoka, 2,900 yen; the airport bus, 1,400 yen. The JR fare from Hakata is the one to check yourself (or use your rail pass).</p>
<p>To see the whole trip in one place, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises your trip from official prices where they exist, with Fukuoka nights and your own hotel, food and flight figures.</p>
""".replace("__SRCQ__", SRCQ)

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Hakata Pocket Guide: no app, works offline</h3>
<p>Your day starts and ends at Hakata: its two gates, the subway to the airport and Tenjin, the trains to Nagasaki and the yatai rules, on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/hakata-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Hakata Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 30 November 2026 against JR Kyushu, the Japan Rail Pass site, Kyushu Kyuko Bus, Nagasaki Ken-ei Bus, Nagasaki Airport, Nagasaki Electric Tramway, the Nagasaki Atomic Bomb Museum, Dejima, Oura Cathedral, Glover Garden, Nagasaki City and its tourism site, and Nagasaki Prefecture&rsquo;s guide; for the Gunkanjima landing rules also the questions page of one licensed boat company. Train times were read from one weekday&rsquo;s timetable, so they are given as &ldquo;about&rdquo;. Where an official page did not tell us something (the regular JR fare, first and last trams, the station&rsquo;s lockers, Gunkanjima tour prices and landing rates, the ropeway&rsquo;s shuttle bus) we say so and tell you where to check, instead of guessing. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>30 Nov 2026:</strong> first version: the train and the bus from Fukuoka, the passes, Nagasaki Station, the tram, the Peace Park and museum, Dejima, Oura and Glover Garden, Gunkanjima, the night view, a sample day, the airport bus and the costs.</li>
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
    + _card("Hakata Station Guide 2026", "Which gate, the subway to Fukuoka Airport and Tenjin, the trains on to Kyushu, lockers by floor and the yatai rules.", "/blog/hakata-station-guide", "Station Guide")
    + _card("Beppu Hells 2026", "The seven hells and one ticket for all of them, the buses from Beppu Station, and the train or bus from Fukuoka.", "/blog/beppu-hells", "Destination Guide")
    + _card("Osaka to Fukuoka 2026", "Shinkansen to Hakata, what the JR Pass covers, first and last trains, and a stop in Hiroshima.", "/blog/osaka-to-fukuoka", "Route Guide")
    + '    </div>\n</div>')


# ---- GetYourGuide box: tours and tickets for a search on Nagasaki (partner D7IXONS, its own cmp so clicks can be told apart).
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

GYG_Q = "nagasaki"
GYG_CMP = "ps-nagasaki-day-trip-gyg"
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-nagasaki-day-trip").replace("__HEAD__", "Tours and tickets in Nagasaki")
           .replace("__BLURB__", "Popular tours and tickets in Nagasaki, as listed by our partner. Check what is included, and the meeting point, before you book.")
           .replace("__MORE__", "See more tours and tickets in Nagasaki")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", "Nagasaki").replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w98's and w99's rows): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-nagasaki-day-trip-picks"
GYG_PICKS = [("Gunkanjima landing tours", "gunkanjima tour"),
             ("Nagasaki night view tours", "nagasaki night view")]
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">Popular on this trip</strong> (partner link): %s</p>') % (
    GYG_PICKS_PID, " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-nagasaki-day-trip-%d" % (quote(q), GYG_PARTNER, n)), lab)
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
    '<p>Nagasaki is about an hour and a half from Hakata by train, close enough for a day trip and full enough for three: the Peace Park and the Atomic Bomb Museum, '
    'Dejima, Oura Cathedral and Glover Garden, the ruined island of Gunkanjima and a famous night view. A flat-fare tram links most of it. '
    'This guide puts the official answers in one place, from the trains and the tram to the landing rules for Gunkanjima, with a clear note where we could not confirm something.</p>',
    toc_html,
    QUICK,
    TRAIN,
    PASSES,
    BUS,
    STATION,
    TRAM,
    PEACE,
    SOUTH,
    GYG_BOX,
    GYG_PICKS_ROW,
    GUNKANJIMA,
    NIGHT,
    DAY,
    AIRPORT,
    airalo,
    COSTS,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Planning more of Kyushu?</strong> Our <a href="/blog/beppu-hells">Beppu Hells guide</a> has the hot springs on the other side of the island, '
    'and our <a href="/blog/osaka-to-fukuoka">Osaka to Fukuoka guide</a> the Shinkansen to Hakata. Closer to Hakata, our <a href="/blog/kumamoto">Kumamoto day trip guide</a> has the castle, the trams and Mount Aso.\n</div>',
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
if "data-src=" in BODY or len(_src_keys) < 10:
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

# hero button: a quiet way to the Hakata Pocket Guide from the top of the article (as w96, w99, w100)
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
    __import__("hero_scene").scene("harbour-night"),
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


for _bad in ("Sapporo", "sapporo-pocket", "Odori", "Chitose", "Narita", "Haneda", "Miyajima", "Kannawa", "Jigoku"):
    if re.search(r"\b%s\b" % re.escape(_bad), re.sub(r"<script[^>]*>.*?</script>", "", BODY, flags=re.S)):
        die("leftover text from another guide in the Nagasaki article: %r" % _bad)
if re.search(r"__[A-Z][A-Z_]+__", page):
    die("placeholder left in the page: %r" % re.search(r"__[A-Z][A-Z_]+__", page).group(0))
# every partner link on the page sends the referrer and is labelled sponsored (w72 checks this too)
for _a in re.findall(r'<a [^>]*href="https?://(?:www\.)?(?:japan-bullettrain\.com|getyourguide\.com|[a-z.]*airalo|airalo\.tpx\.li|[a-z.]*tpx\.li|[a-z.]*tpo\.lu)[^"]*"[^>]*>', page):
    _rel = re.search(r'rel="([^"]*)"', _a)
    if not _rel or not {"nofollow", "noopener", "sponsored"} <= set(_rel.group(1).split()) or "noreferrer" in _rel.group(1):
        die("partner link without rel=\"nofollow noopener sponsored\": %s" % _a[:160])
for _pid in ("gyg-nagasaki-day-trip", "gyg-nagasaki-day-trip-picks", "airalo-nagasaki-day-trip"):
    if page.count('data-ps-placement="%s"' % _pid) != 1:
        die("placement %s not on the page exactly once" % _pid)
PUB = os.path.join(ROOT, "public")
for _p in ("hakata-pocket.html", "blog/hakata-station-guide.html", "blog/osaka-to-fukuoka.html", "blog/beppu-hells.html", "japan-budget.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)


# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/beppu-hells" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Beppu Hells card (anchor for the new card) was not found: run w100 first")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Nagasaki day trip: title card with the harbour at night" width="680" height="340" loading="lazy">\n'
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
    """A plain dark title card in the style of beppu-hells-card-680.webp: a name and the harbour lights at night."""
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
    import random
    rnd = random.Random(11)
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
    d.text((44 * S, 92 * S), "Nagasaki", font=big, fill=(255, 255, 255))
    d.text((44 * S, 146 * S), "day trip", font=big, fill=(255, 255, 255))
    d.text((46 * S, 218 * S), "From Fukuoka, about 1 h 25", font=small, fill=(201, 209, 240))
    # a hill with city lights over the water, on the right
    d.polygon([(x * S, y * S) for x, y in ((400, 300), (430, 250), (500, 210), (570, 228), (640, 196), (680, 210), (680, 300))], fill=(38, 42, 92))
    for _ in range(170):
        x, y = rnd.randint(410, 676), rnd.randint(214, 296)
        if y < 260 - (x - 400) // 8 and x < 520:
            continue
        r = rnd.choice((1.4, 1.8, 2.2))
        c = (255, 209, 102, rnd.randint(150, 255)) if rnd.random() < .75 else (244, 245, 251, rnd.randint(150, 255))
        d.ellipse((int((x - r) * S), int((y - r) * S), int((x + r) * S), int((y + r) * S)), fill=c)
    d.rectangle((0, 300 * S, W * S, H * S), fill=(29, 33, 80))
    for x, w in ((440, 40), (520, 60), (610, 30)):
        d.rounded_rectangle((x * S, 312 * S, (x + w) * S, 315 * S), radius=S, fill=(255, 209, 102, 110))
    d.ellipse((600 * S, 44 * S, 640 * S, 84 * S), fill=(246, 231, 176))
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
