#!/usr/bin/env python3
"""
w100: new page /blog/beppu-hells (30 Nov 2026). An article for the searches "beppu hells" and "fukuoka to beppu"
(owner's Keyword Planner export of 30 Nov 2026: "beppu hells" 1K to 10K a month, "fukuoka to beppu" 100 to 1K): the
seven hells (Jigoku Meguri) in two areas, the combined ticket and its hours, the order and time to see them, the
Kamenoi buses from Beppu Station and the My Beppu Free pass, the Sonic limited express and the highway bus from Fukuoka,
the Airliner bus from Oita Airport, Beppu Station (Wonder Compass tourist information, coin lockers), Takegawara Onsen
and steam cooking in Kannawa, and the trip cost calculator. Built from the Osaka to Fukuoka generator (w99): same
template, helpers, tables (class "checklist-table"), FAQ, related posts and the one Sources list; official sources are
NAMED in plain text, never linked (D59). No Pocket Guide of its own: it sends readers to the Hakata Station Pocket Guide.

Run from the repo root:  python3 tools/w100_beppu_hells_page.py   (right after w99 in CLAUDE.md's order)
Then: w48 and w49 (the trip picker), w64, w88, w65, w66, w69, w75 (Packy, topic "fukuoka", starters "beppu"), w76,
w77 (band, kind "beyond"), w79, w87, w92, w97 and w72 (see CLAUDE.md for the order). It is a destination article, not a
station guide, so it gets a card on /blog (this script) and no card on Travel Essentials.

Facts: ONLY from docs/research/beppu-sources.md (read 30 Nov 2026 from the Beppu Jigoku association, Kamenoi Bus, Oita
Kotsu, JR Kyushu, the Japan Rail Pass site, Beppu City and Beppu City's tourism site). Train times come from JR Kyushu's
timetable for one weekday, so the page says "about". Not confirmed, so the page gives an action instead: single-hell
prices, the last entry time, card payment at the hells, the regular JR fare Hakata to Beppu, where the station's coin
lockers and ATMs are, and tattoo rules at the baths. Where the association's pages show older bus fares and route
numbers, the page follows Kamenoi Bus's current fare table and stop list (as the note says).

Partner blocks (no Klook, no hotels, no car rental, no luggage, no Shinkansen box: Beppu is on JR Kyushu's limited
express line, not the Shinkansen): a tours and tickets search for Beppu (placement gyg-beppu-hells, cmp ps-beppu-hells-gyg)
with a "Popular" row of two searches under it (Beppu hells tours; Beppu and Yufuin day trips from Fukuoka; placement
gyg-beppu-hells-picks, cmp ps-beppu-hells-1 and -2) and the eSIM tiles copied from the Japan guide (placement
airalo-beppu-hells). SafetyWing comes from w64.

Hero: no photo, a drawn scene (tools/hero_scene.py, kind "onsen": steam rising from Beppu's roofs and a blue hot pool).
The blog card image public/images/beppu-hells-card-680.webp is drawn here with Pillow (a title card with a steaming
pool); an existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/beppu-hells.html from the site template taken from public/blog/japan-travel-packing-guide.html
     (head, CSS, nav, footer, tracking scripts) plus new body content.
  2. Makes public/images/beppu-hells-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Osaka to Fukuoka card.
  4. Adds the page to public/sitemap.xml.
The links to this page from the Hakata Station article and the Osaka to Fukuoka article are written by their own
generators (w98, w99). Aborts without writing anything if an expected anchor is missing.
"""
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import os, re, sys, json, html
from urllib.parse import quote

ROOT = os.getcwd()
BLOG = os.path.join(ROOT, "public", "blog")
SITEMAP = os.path.join(ROOT, "public", "sitemap.xml")
BLOGLIST = os.path.join(ROOT, "public", "blog.html")
TEMPLATE = os.path.join(BLOG, "japan-travel-packing-guide.html")
SLUG = "beppu-hells"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-11-30"
READ_MIN = 12   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_beppu"   # ?src= on our own links from this page

TITLE = "Beppu Hells 2026: The 7 Jigoku, Tickets, Buses and Fukuoka to Beppu | PackSmart Blog"
H1 = "Beppu Hells 2026: The 7 Jigoku, Tickets, Buses and Fukuoka to Beppu"
DESC = ("Beppu's seven hells: the 2,400-yen ticket for all seven, hours, the bus from Beppu Station, the best order, "
        "and Fukuoka to Beppu by train or bus.")
KEYWORDS = ("Beppu hells, Beppu jigoku meguri, Beppu hells ticket, Beppu hells bus, Umi Jigoku, Chinoike Jigoku, "
            "Tatsumaki Jigoku, Fukuoka to Beppu, Hakata to Beppu Sonic, Beppu day trip from Fukuoka, Takegawara Onsen")
CARD_IMG = "beppu-hells-card-680.webp"
CARD_TEXT = ("The seven hells and the ticket for all of them, the buses from Beppu Station, the best order, and the "
             "train or bus from Fukuoka.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 30 November 2026; the URLs are in
#      docs/research/beppu-sources.md.
CHECKED = "Checked 30 November 2026."
_BJ = "Beppu Jigoku association: "
_KB = "Kamenoi Bus: "
SRC = {
    "bjtop": _BJ + "the seven hells (Japanese)",
    "bjfee": _BJ + "entry fees and hours (Japanese)",
    "bjacc": _BJ + "access (Japanese)",
    "bjdisc": _BJ + "website discount coupon (Japanese)",
    "bjfoot": _BJ + "footbaths (Japanese)",
    "bjleaf": _BJ + "English leaflet (PDF)",
    "bjnews": _BJ + "notice on the Tatsumaki geyser, 15 January 2026",
    "kbhow": _KB + "how to ride and the bus stops at Beppu Station (Japanese)",
    "kbtt": _KB + "weekday timetables, routes 2, 5, 7, 16, 26 and 29 (as of 14 March 2026, Japanese)",
    "kbfare": _KB + "fare table (in force from 17 October 2026, Japanese)",
    "kbfaq": _KB + "questions about route buses (Japanese)",
    "kbfree": _KB + "My Beppu Free passes (Japanese)",
    "kbtour": _KB + "Beppu Jigoku Meguri sightseeing bus (Japanese)",
    "kbhwy": _KB + "highway bus Toyonokuni, Beppu to Fukuoka (timetable from 1 October 2026, Japanese)",
    "jrkhakata": "JR Kyushu: Hakata Station departure timetable (Monday 30 November 2026, Japanese)",
    "jrkbeppu": "JR Kyushu: Beppu Station departure timetable (Monday 30 November 2026, Japanese)",
    "jrksonic": "JR Kyushu: limited express SONIC",
    "jrkpass": "JR Kyushu: JR KYUSHU RAIL PASS",
    "jrkst": "JR Kyushu: Beppu Station (Japanese)",
    "jrklock": "JR Kyushu: coin lockers by station (PDF, as of 28 August 2026, Japanese)",
    "jrproute": "Japan Rail Pass: where it is valid",
    "oktair": "Oita Kotsu: Airliner airport buses, routes, fares and how to pay (Japanese)",
    "okttt": "Oita Kotsu: Airliner timetables, 1 to 23 December 2026 (Japanese)",
    "btinfo": "Beppu City official tourism site: tourist information centres",
    "btcourse": "Beppu City official tourism site: the Jigoku Meguri model course (Japanese)",
    "btmanner": "Beppu City official tourism site: hot spring manners (Japanese)",
    "cytake": "Beppu City: Takegawara Onsen (updated 13 November 2026, Japanese)",
    "cymushi": "Beppu City: Jigoku Mushi Kobo Kannawa (updated 6 March 2026, Japanese)",
    "cyfaq": "Beppu City: hot spring questions (Japanese)",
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


airalo = block("airalo-japan").replace("airalo-japan", "airalo-beppu-hells")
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
    ("How much is the ticket for the Beppu hells?",
     "The combined ticket for all seven hells costs 2,400 yen for adults (high school and over) and 1,200 yen for children (primary and junior high), "
     "the Beppu Jigoku association's prices from 1 February 2025. It is valid on the day you buy it and the next day, with one entry to each hell, "
     "and every hell's ticket office sells it. Single-hell tickets exist, but their price is not on the association's site, so ask at the window."),
    ("What are the opening hours of the Beppu hells?",
     "8:00 to 17:00, open every day of the year, the same at all seven hells (Beppu Jigoku association). The last entry time is not on the association's pages, "
     "so arrive well before 17:00, especially for the two hells 3 km away from the other five."),
    ("How long do you need for the Beppu hells?",
     "Beppu City's tourism site says to allow about 3 hours to 3 hours 30 minutes to see all seven in one go: the five Kannawa hells on foot, a bus of about 10 minutes, "
     "then Chinoike and Tatsumaki. The guided sightseeing bus also takes about 3 hours."),
    ("How do I get from Beppu Station to the hells?",
     "Take a Kamenoi bus from stop 3 at the west exit: routes 5 and 7 are the shortest way, about 17 minutes to Kannawa and about 20 minutes to Umi Jigoku-mae; "
     "routes 2 and 41 also go. The adult fare is 390 yen (Kamenoi's fare table from 17 October 2026), children half. For Chinoike and Tatsumaki, "
     "take route 16, 16A or 29 from Kannawa (about 6 minutes, 220 yen), or route 26 from stop 5 at the east exit (about 30 minutes, 460 yen)."),
    ("How do I get from Fukuoka to Beppu?",
     "By the JR limited express Sonic from Hakata: about 1 hour 55 minutes on the faster trains and up to about 2 hours 12 minutes on the others, about 30 trains a day. "
     "Or by the Toyonokuni highway bus from Hakata Bus Terminal, Tenjin or Fukuoka Airport: about 2 hours 50 minutes, 3,250 yen one way, 12 a day, seat reservation required."),
    ("Does the JR Pass cover the Sonic to Beppu?",
     "The Japan Rail Pass covers JR limited express trains, and the Sonic is a JR Kyushu limited express, so ordinary seats are covered (Green Car seats need the Green pass). "
     "JR Kyushu's own rail pass covers the Sonic too: the Northern Kyushu pass (3 days 15,000 yen, 5 days 17,000 yen for adults) and the All Kyushu pass; "
     "the Southern Kyushu pass does not."),
    ("Can I see the Beppu hells as a day trip from Fukuoka?",
     "Yes. The first Sonic leaves Hakata at about 6:21 and the faster ones take about 1 hour 55 minutes; the hells are open 8:00 to 17:00 and take about 3 hours or more. "
     "The last Sonic back to Hakata leaves Beppu at about 21:38 (Hakata about 23:51), from JR Kyushu's timetable for one weekday, so check the times for your date."),
    ("When does the Tatsumaki geyser erupt?",
     "Beppu City's tourism site says about every 30 to 40 minutes, with an announcement before it goes. The Beppu Jigoku association warned in January 2026 that the waits "
     "had been longer that season and the eruptions less regular. A red lamp above the Tatsumaki Jigoku sign comes on when an eruption is close or under way."),
    ("Can I bathe in the Beppu hells?",
     "No, the hells are for looking at: they are 78 to 99 °C. Several have free footbaths (Umi, Chinoike, Kamado and Oniishi Bozu), and Oniishi Bozu Jigoku has a separate paid bath, "
     "Oniishi no Yu (620 yen for adults). In the town, the city-run Takegawara Onsen costs 300 yen."),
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
    "about": [{"@type": "TouristAttraction", "name": "Beppu Jigoku Meguri (the hells of Beppu)"}, {"@type": "City", "name": "Beppu"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Beppu Hells", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)



TOC = [
    ("quick", "Quick answer: ticket, hours, bus, train"),
    ("hells", "The seven hells, in two areas"),
    ("tickets", "Tickets, hours and the discounts"),
    ("route", "The best order, and how long it takes"),
    ("buses", "Buses from Beppu Station, and the bus pass"),
    ("from-fukuoka", "Fukuoka to Beppu: the Sonic or the bus"),
    ("airport", "From Oita Airport"),
    ("beppu-station", "Beppu Station: tourist information and lockers"),
    ("onsen", "Onsen and steam cooking"),
    ("costs", "What it costs: the trip planner"),
    ("save-offline", "The Hakata Pocket Guide"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "hells": "The 7 hells", "tickets": "Tickets", "route": "Best order", "buses": "Buses",
    "from-fukuoka": "From Fukuoka", "airport": "Oita Airport", "beppu-station": "Station", "onsen": "Onsen",
    "costs": "Costs", "save-offline": "Pocket Guide", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Ticket, hours, bus"),
    ("hells", "&#9832;&#65039;", "The 7 hells", "Blue, red, a geyser"),
    ("tickets", "&#127915;", "Tickets", "2,400 yen for all 7"),
    ("route", "&#129517;", "Best order", "About 3 hours"),
    ("buses", "&#128652;", "Buses", "From Beppu Station"),
    ("from-fukuoka", "&#128645;", "From Fukuoka", "About 1 h 55 by train"),
    ("onsen", "&#9832;&#65039;", "Onsen", "Takegawara, steam cooking"),
    ("costs", "&#129534;", "Costs", "The trip planner"),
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
<h2>Quick answer: the Beppu hells</h2>
<ul>
<li><strong>What:</strong> seven hot springs to look at, not bathe in (78 to 99 &deg;C): a cobalt-blue pond, a red one, boiling grey mud, a geyser and more. Five are together in <strong>Kannawa</strong>; <strong>Chinoike</strong> and <strong>Tatsumaki</strong> are about 3 km away.</li>
<li><strong>Ticket:</strong> one combined ticket for all seven, <strong>2,400 yen</strong> adult, <strong>1,200 yen</strong> child (primary and junior high), sold at every hell. Valid the day you buy it and the next day, one entry per hell.</li>
<li><strong>Hours:</strong> <strong>8:00 to 17:00</strong>, every day of the year. Allow about <strong>3 to 3&frac12; hours</strong> for all seven.</li>
<li><strong>Bus from Beppu Station:</strong> west exit, stop 3, Kamenoi bus <strong>5 or 7</strong> (also 2 and 41): about 17 minutes to Kannawa, 20 to Umi Jigoku-mae, <strong>390 yen</strong>. Cash, IC cards and contactless cards; no change for 2,000-yen and bigger notes.</li>
<li><strong>From Fukuoka:</strong> the JR limited express <strong>Sonic</strong> from Hakata, about <strong>1 h 55</strong> on the faster trains, about 30 a day; covered by the Japan Rail Pass. Or the highway bus, about 2 h 50, 3,250 yen.</li>
<li><strong>Last Sonic back to Hakata:</strong> about <strong>21:38</strong> from Beppu (Hakata about 23:51).</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">Prices and hours are the Beppu Jigoku association&rsquo;s and Kamenoi Bus&rsquo;s, checked 30 Nov 2026. Train times were read from JR Kyushu&rsquo;s timetable for one weekday, so check them for your date.</p>
</div>"""

HELLS = """<h2 id="hells">The seven hells, in two areas</h2>
<p>&ldquo;Jigoku&rdquo; means hell: these are hot springs too hot to bathe in, each with its own colour or trick. In the association&rsquo;s words, &ldquo;The five around Umi Jigoku in the Kannawa area are within walking distance of each other; Chinoike Jigoku and Tatsumaki Jigoku are about 3 km away. Car or bus is recommended for those 3 km.&rdquo; Four of them (Umi, Chinoike, Tatsumaki and Shiraike) are a National Place of Scenic Beauty.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Hell</th><th>Area</th><th>What it is</th><th>Also there</th></tr></thead>
<tbody>
<tr><td><strong>Umi Jigoku</strong> (sea hell)</td><td>Kannawa</td><td>&ldquo;The largest of Beppu&rsquo;s hells&rdquo;: a cobalt-blue pond, about 98 &deg;C and 200 m deep</td><td>Giant water lilies (early May to early November), a free roofed footbath, a shop and caf&eacute;</td></tr>
<tr><td><strong>Oniishi Bozu Jigoku</strong></td><td>Kannawa, next to Umi</td><td>Grey hot mud boiling in bubbles that look like a monk&rsquo;s shaved head, about 99 &deg;C</td><td>A free footbath; a separate paid bath, Oniishi no Yu</td></tr>
<tr><td><strong>Kamado Jigoku</strong> (cooking-pot hell)</td><td>Kannawa</td><td>Several pools, numbered 1-chome to 6-chome; its steam once cooked rice offerings for a shrine festival</td><td>Steam demonstrations, free footbaths, hot spring water to drink</td></tr>
<tr><td><strong>Oniyama Jigoku</strong></td><td>Kannawa</td><td>&ldquo;Also called Wani Jigoku (crocodile hell)&rdquo;: crocodiles kept with the hot spring&rsquo;s heat since 1923</td><td>Crocodile feeding on Saturdays and Sundays from 10:00</td></tr>
<tr><td><strong>Shiraike Jigoku</strong> (white pond hell)</td><td>Kannawa</td><td>Clear water that turns pale blue-white as it cools in the pond; a Japanese garden</td><td>A tropical fish house</td></tr>
<tr><td><strong>Chinoike Jigoku</strong> (blood pond hell)</td><td>Chinoike, about 3 km away</td><td>&ldquo;Japan&rsquo;s oldest natural hell&rdquo;, recorded over 1,300 years ago: &ldquo;a pond of red hot mud&rdquo;</td><td>A free footbath, a shop and a restaurant; dogs welcome</td></tr>
<tr><td><strong>Tatsumaki Jigoku</strong> (tornado hell)</td><td>Next to Chinoike, a short walk</td><td>A geyser: the water would reach about 30 m but is stopped by a roof</td><td>A red lamp over the entrance comes on when an eruption is close</td></tr>
</tbody></table></div>
<ul>
<li><strong>The geyser:</strong> Beppu City&rsquo;s tourism site says it goes about every 30 to 40 minutes, with an announcement first. In January 2026 the association warned of &ldquo;longer waiting times before eruptions&rdquo; that season, so allow time.</li>
<li><strong>Families and wheelchairs:</strong> every hell has a wheelchair-accessible toilet and wheelchairs to borrow (no reservations); Umi and Kamado have nursing rooms. Umi&rsquo;s footbath has handrails so wheelchair users can use it.</li>
<li><strong>Not stated:</strong> rules on photos, and lockers at the hells. Leave big bags at Beppu Station (see below).</li>
</ul>
""" + sources(["bjtop", "bjacc", "bjfoot", "bjleaf", "bjnews", "btcourse"])

TICKETS = """<h2 id="tickets">Tickets, hours and the discounts</h2>
<ul>
<li><strong>Combined ticket for all seven</strong> (from 1 February 2025): adult (high school and over) <strong>2,400 yen</strong>, child (primary and junior high) <strong>1,200 yen</strong>. &ldquo;Buy the combined ticket at the first hell you visit&rdquo;: every hell&rsquo;s ticket office sells it.</li>
<li><strong>Two days:</strong> &ldquo;Valid for two days: the day of purchase and the day after&rdquo;, &ldquo;One entry per hell&rdquo;. So you can see the Kannawa five one day and Chinoike and Tatsumaki the next.</li>
<li><strong>Hours:</strong> 8:00 to 17:00, open every day of the year, the same at all seven. The last entry time is not on the association&rsquo;s pages.</li>
<li><strong>Website discount:</strong> the coupon on the association&rsquo;s own website takes <strong>200 yen</strong> off an adult combined ticket and <strong>100 yen</strong> off a child&rsquo;s, for up to 5 people; printed or shown on a phone. Cash only, at the hells&rsquo; own ticket windows, valid until 31 March 2027.</li>
<li><strong>Bus pass discount:</strong> the paper My Beppu Free bus pass gives the same 200 / 100 yen off (not the digital one). The two discounts cannot be combined.</li>
<li><strong>One hell only?</strong> Single tickets exist, but their price is not on the association&rsquo;s site: ask at the window.</li>
<li><strong>Paying:</strong> whether the ticket offices take cards is not stated; the discount coupon is cash only, so carry cash.</li>
</ul>
""" + sources(["bjfee", "bjdisc", "kbfree"])

ROUTE = """<h2 id="route">The best order, and how long it takes</h2>
<p>Beppu City&rsquo;s tourism site: &ldquo;The Jigoku Meguri is in two areas, and each can be walked. To see them all in one go, allow about 3 hours to 3 hours 30 minutes.&rdquo; Its model course, and the guided sightseeing bus, go in this order:</p>
<ol>
<li><strong>Beppu Station</strong>, west exit: bus to Umi Jigoku-mae, about 20 minutes.</li>
<li><strong>Umi &rarr; Oniishi Bozu &rarr; Kamado &rarr; Oniyama &rarr; Shiraike</strong>, each a short walk from the last (the guided tour allows about 60 minutes on foot for these five).</li>
<li><strong>Kannawa onsen town:</strong> the tourist information, the steam-cooking kitchen and footbaths (see Onsen below).</li>
<li><strong>Bus from Kannawa</strong> to Chinoike Jigoku-mae, about 6 to 10 minutes: route 16, 16A or 29 from Kannawa stop 2.</li>
<li><strong>Chinoike &rarr; Tatsumaki</strong>, a short walk; both use the Chinoike Jigoku-mae stop.</li>
<li><strong>Back to Beppu Station:</strong> a bus from Chinoike Jigoku-mae, about 30 minutes; check the route number at the stop (route 26 runs between the station&rsquo;s east exit and Chinoike).</li>
</ol>
<p><strong>Rather be guided?</strong> Kamenoi Bus runs a sightseeing bus, &ldquo;Beppu Jigoku Meguri&rdquo;, to all seven hells in about 3 hours: 4,500 yen adult, 3,500 yen junior high, 2,300 yen primary and under, the hells&rsquo; entry included. It leaves Beppu Station&rsquo;s east exit, stop 4, at 9:20 and 14:00 (from Kitahama 10 minutes earlier); reservation required. The times were published in March 2024, so check them when you book.</p>
""" + sources(["btcourse", "kbtour", "kbtt"])

BUSES = """<h2 id="buses">Buses from Beppu Station, and the bus pass</h2>
<p>Beppu&rsquo;s city buses are Kamenoi Bus. Beppu Station has a bus side at each exit, and the hells are served from both.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>To</th><th>From</th><th>Routes</th><th>Time, about</th><th>Adult fare</th></tr></thead>
<tbody>
<tr><td><strong>Kannawa, Umi Jigoku-mae</strong> (five hells)</td><td>West exit, stop 3</td><td>5 and 7 (the shortest way), also 2 and 41</td><td>17 min to Kannawa, 20 to Umi Jigoku-mae (route 2 about 24)</td><td>390 yen</td></tr>
<tr><td><strong>Chinoike Jigoku-mae</strong> (Chinoike, Tatsumaki)</td><td>Kannawa, stop 2</td><td>16, 16A, 29</td><td>6 min</td><td>220 yen</td></tr>
<tr><td><strong>Chinoike Jigoku-mae</strong></td><td>Station east exit, stop 5</td><td>26, 26A (via Kamegawa)</td><td>About 30 min</td><td>460 yen</td></tr>
<tr><td><strong>Back to Kannawa</strong></td><td>Chinoike Jigoku-mae</td><td>26</td><td>&nbsp;</td><td>220 yen</td></tr>
</tbody></table></div>
<ul>
<li><strong>Fares:</strong> from Kamenoi&rsquo;s fare table in force from 17 October 2026; children (primary school and under) pay half. Older fares still appear on some official pages; the operator&rsquo;s table is the current one.</li>
<li><strong>How often:</strong> on weekdays route 5 runs about hourly in the day, route 2 every 30 minutes until mid-afternoon, and route 16 from Kannawa about every 30 minutes. Weekend timetables differ.</li>
<li><strong>Paying:</strong> &ldquo;Cash, transport IC cards, and touch payment with credit cards etc. are accepted.&rdquo; Any nationwide IC card works. &ldquo;2,000, 5,000 and 10,000 yen notes cannot be changed on the bus&rdquo;, so have coins or 1,000-yen notes.</li>
<li><strong>Suitcases:</strong> &ldquo;You can bring them on.&rdquo;</li>
<li><strong>Taxi:</strong> the association gives Beppu Station to Umi Jigoku about 15 minutes, about 1,900 yen; to Chinoike or Tatsumaki about 15 minutes, about 2,000 yen.</li>
</ul>
<h3>My Beppu Free: the day pass</h3>
<p>Unlimited rides on Kamenoi&rsquo;s buses for one or two days; not on Oita Kotsu buses, which also run in Beppu.</p>
<ul>
<li><strong>Mini Free</strong> (Beppu city, including Kannawa and the hells): 1 day <strong>1,100 yen</strong> adult, 550 yen child; 2 days 1,700 yen adult, 850 yen child.</li>
<li><strong>Wide Free</strong> (adds Yufuin): 1 day 1,800 yen adult, 900 yen child; 2 days 2,800 yen adult, 1,400 yen child.</li>
<li><strong>Where to buy:</strong> Wonder Compass Beppu at the station, the Kamenoi bus centres at Kitahama and Kannawa, among others. &ldquo;You cannot buy passes on the bus.&rdquo; Not only for foreign visitors.</li>
<li><strong>Worth it?</strong> Station to Kannawa, on to Chinoike and back to the station is 390 + 220 + 460 = 1,070 yen in single fares, so the Mini Free pays off once you add another ride, and the paper pass also takes 200 yen off the hells ticket.</li>
</ul>
""" + sources(["kbhow", "kbtt", "kbfare", "kbfaq", "kbfree", "bjacc"])

FROMFUK = """<h2 id="from-fukuoka">Fukuoka to Beppu: the Sonic or the bus</h2>
<h3>The limited express Sonic</h3>
<p>The JR limited express <strong>Sonic</strong> runs from Hakata to Beppu (and on to Oita) via Kokura, with no change: about 30 trains a day each way, at about :00 and :20 past most hours from Hakata. It is not a Shinkansen; JR Kyushu runs white and blue Sonic trains.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Train</th><th>Hakata to Beppu, example</th><th>Beppu to Hakata, example</th></tr></thead>
<tbody>
<tr><td><strong>Faster Sonic</strong> (fewer stops)</td><td>About 10:00 to 11:54 (1 h 54 min)</td><td>About 10:53 to 12:49 (1 h 56 min)</td></tr>
<tr><td><strong>Slower Sonic</strong></td><td>About 9:21 to 11:33 (2 h 12 min)</td><td>About 10:20 to 12:28 (2 h 8 min)</td></tr>
<tr><td><strong>First</strong></td><td>About 6:21 to 8:33</td><td>About 5:21 to 7:37</td></tr>
<tr><td><strong>Last</strong></td><td>About 22:06 to 0:25</td><td>About 21:38 to 23:51</td></tr>
</tbody></table></div>
<ul>
<li><strong>Times</strong> are from JR Kyushu&rsquo;s timetable for Monday 30 November 2026. &ldquo;Times may change, or trains may not run or may run extra, on weekends, holidays and some dates&rdquo;: check your day.</li>
<li><strong>Seats:</strong> every Sonic has reserved Green Car seats and ordinary cars that are partly reserved. JR Kyushu: &ldquo;on-board sales and Green Car services are not available on the SONIC&rdquo;, so bring water and snacks.</li>
<li><strong>Japan Rail Pass:</strong> it covers JR limited express trains, and the Sonic is a JR Kyushu limited express, so the pass covers its ordinary cars (the Green Car needs the Green pass). No extra ticket like the Shinkansen&rsquo;s Nozomi rule.</li>
<li><strong>JR Kyushu Rail Pass:</strong> the Sonic is covered by the <strong>Northern Kyushu</strong> pass (3 days 15,000 yen, 5 days 17,000 yen, adult) and the All Kyushu pass, not the Southern Kyushu pass. Foreign passport, temporary visitor status, consecutive days; carry your passport (JR Kyushu, checked 30 Nov 2026).</li>
<li><strong>The regular fare</strong> (fare plus limited express charge) was not on the official pages we could read: check it at a JR ticket machine or office before you buy.</li>
<li><strong>Via Yufuin instead:</strong> the limited express Yufu goes the other way round, through Yufuin, about 3 h 20 to Beppu (for example 7:43 to 11:04).</li>
</ul>
<h3>The highway bus Toyonokuni</h3>
<ul>
<li>Kamenoi Bus and Nishitetsu run 12 buses a day each way between Fukuoka and Beppu by expressway: about <strong>2 hours 50 minutes</strong> from Hakata Bus Terminal to Beppu Kitahama. &ldquo;Seat reservation required.&rdquo;</li>
<li><strong>Fare:</strong> <strong>3,250 yen</strong> adult one way, children half; a web return ticket costs 5,760 yen.</li>
<li><strong>In Fukuoka</strong> it calls at Hakata Bus Terminal (stop 34), the Nishitetsu Tenjin Expressway Bus Terminal (stop 5) and Fukuoka Airport&rsquo;s international terminal (stop 2). <strong>In Beppu</strong> at Kannawa (handy for the hells) and Beppu Kitahama.</li>
<li><strong>Times</strong> (from 1 October 2026): from Hakata 7:40 to 21:08 (last into Beppu Kitahama about 23:54); from Beppu Kitahama 6:30 to 20:00. For example Hakata 9:40, Kannawa-guchi 12:16, Kitahama 12:29.</li>
</ul>
<p>Starting at Hakata Station? The platforms, the bus terminal and the subway from Fukuoka Airport are in our <a href="/blog/hakata-station-guide">Hakata Station guide</a>.</p>
""" + sources(["jrkhakata", "jrkbeppu", "jrksonic", "jrproute", "jrkpass", "kbhwy"], "Train times were read from one weekday&rsquo;s timetable: check the official timetable for your train.")

AIRPORT = """<h2 id="airport">From Oita Airport</h2>
<ul>
<li>Oita Kotsu&rsquo;s <strong>Airliner</strong> buses meet the flights. Route B goes to <strong>Beppu Station</strong> (about 53 minutes, for example 8:20 to 9:13); route K stops at Beppu Kitahama (about 47 minutes) and does not call at Beppu Station.</li>
<li><strong>Fare:</strong> <strong>1,600 yen</strong> adult, 800 yen child, between the airport and Beppu.</li>
<li><strong>Paying:</strong> cash (&ldquo;only 1,000 yen notes can be changed on the bus&rdquo;) or nationwide IC cards. &ldquo;At the airport, only the ticket machine next to the Oita Kotsu information counter takes credit cards.&rdquo;</li>
<li><strong>Times</strong> (1 to 23 December 2026): first bus 8:20; last to Beppu Station 18:50, last via Beppu Kitahama 21:55. Departures can move with the flights.</li>
<li><strong>Back to the airport:</strong> Oita Kotsu says to take a bus that reaches the airport one hour before your flight; tickets are not sold at the Beppu Station stop (buy one at Beppu Kitahama, or pay on the bus).</li>
</ul>
""" + sources(["oktair", "okttt"])

STATION = """<h2 id="beppu-station">Beppu Station: tourist information and lockers</h2>
<ul>
<li><strong>Tourist information:</strong> Wonder Compass Beppu, about 1 minute&rsquo;s walk from the <strong>east exit</strong>, <strong>8:45 to 18:00</strong> every day (hours may change over New Year). Multilingual help, currency exchange, luggage storage and wheelchair loan; it sells the My Beppu Free pass and the sightseeing bus, but not IC cards or highway bus tickets.</li>
<li><strong>Coin lockers:</strong> JR lists 122 at Beppu: small 500 yen, medium 700 yen, large 800 yen; &ldquo;the charge day changes at midnight&rdquo;. Where in the station is not stated: ask at the ticket office.</li>
<li><strong>JR ticket office:</strong> 7:00 to 19:00 every day.</li>
<li><strong>Which exit:</strong> the <strong>west exit</strong> for the buses to Kannawa and Umi Jigoku; the <strong>east exit</strong> for Wonder Compass, the bus to Chinoike and the sightseeing bus, and the walk to Takegawara Onsen.</li>
<li><strong>In Kannawa:</strong> a tourist information office (9:00 to 17:00) with luggage storage and Wi-Fi.</li>
<li><strong>Not stated:</strong> where the station&rsquo;s ATMs are. Bring enough cash for the buses and the hells.</li>
</ul>
""" + sources(["jrkst", "jrklock", "btinfo", "kbhow"])

ONSEN = """<h2 id="onsen">Onsen and steam cooking</h2>
<ul>
<li><strong>Takegawara Onsen</strong>, run by the city, &ldquo;a symbol of Beppu Onsen&rdquo; (the building dates from 1938): about 10 minutes on foot from the station along Ekimae-dori. Bath <strong>300 yen</strong> adult, 6:30 to 22:30; sand bath <strong>1,500 yen</strong>, 8:00 to 22:30, last entry 21:30. Closed on the third Wednesday. No reservations. Towels 350 yen.</li>
<li><strong>Steam cooking in Kannawa:</strong> at the city&rsquo;s Jigoku Mushi Kobo you cook your own food over the hot spring steam: a basket costs <strong>400 yen</strong> for up to 15 minutes, 10:00 to 19:00 (last order 18:00), closed on the third Wednesday. Take the bus to the Kannawa stop; it is in the same onsen town as the five Kannawa hells.</li>
<li><strong>At the hells:</strong> free footbaths at Umi, Chinoike, Kamado and Oniishi Bozu (towels at Umi from 250 yen). Oniishi no Yu, at Oniishi Bozu Jigoku, is a full bath: 620 yen adult.</li>
<li><strong>Manners</strong> (Beppu City&rsquo;s tourism site): greet people when you come in and leave, rinse before you get in, ask before you add cold water, keep your towel out of the water and tie up long hair. Local baths often have &ldquo;no shower, no soap, no shampoo or dryer, and no towels for sale&rdquo;, so bring your own. &ldquo;Beppu&rsquo;s hot springs are relatively hot.&rdquo;</li>
<li><strong>Tattoos:</strong> the city&rsquo;s pages do not say. Ask at each bath before you go in.</li>
</ul>
""" + sources(["cytake", "cymushi", "cyfaq", "btmanner", "bjfoot"])

COSTS = """<h2 id="costs">What it costs: the trip planner</h2>
<p>The official prices on this page, checked on 30 November 2026: the hells&rsquo; combined ticket, 2,400 yen adult; the bus from Beppu Station, 390 yen to Kannawa; the My Beppu Free day pass, 1,100 yen; the highway bus from Fukuoka, 3,250 yen; the airport bus, 1,600 yen; Takegawara Onsen, 300 yen. The JR fare from Hakata is the one to check yourself (or use your rail pass).</p>
<p>To see the whole trip in one place, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises your trip from official prices where they exist, with Fukuoka nights, your own hotel, food and flight figures.</p>
""".replace("__SRCQ__", SRCQ)

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Hakata Pocket Guide: no app, works offline</h3>
<p>Coming from Fukuoka? Hakata Station&rsquo;s two gates, the subway to the airport, the trains on to Kyushu and the yatai rules, on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/hakata-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Hakata Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 30 November 2026 against the Beppu Jigoku association, Kamenoi Bus, Oita Kotsu, JR Kyushu, the Japan Rail Pass site, Beppu City and Beppu City&rsquo;s official tourism site. Train times were read from one weekday&rsquo;s timetable, so they are given as &ldquo;about&rdquo;. Where an official page did not tell us something (single-hell prices, the last entry, card payment at the hells, the regular JR fare, where the station&rsquo;s lockers and ATMs are, tattoo rules) we say so and tell you where to ask, instead of guessing. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>30 Nov 2026:</strong> first version: the seven hells, tickets and hours, the best order, the buses and the day pass, Fukuoka to Beppu, Oita Airport, Beppu Station, onsen and the costs.</li>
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
    + _card("Osaka to Fukuoka 2026", "Shinkansen to Hakata, what the JR Pass covers, first and last trains, and a stop in Hiroshima.", "/blog/osaka-to-fukuoka", "Route Guide")
    + _card("Japan Travel & Packing Guide 2026", "What to pack, rail passes, etiquette and a budget breakdown for your Japan trip.", "/blog/japan-travel-packing-guide", "Destination Guide")
    + '    </div>\n</div>')


# ---- GetYourGuide box: tours and tickets for a search on Beppu (partner D7IXONS, its own cmp so clicks can be told apart).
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

GYG_Q = "beppu"
GYG_CMP = "ps-beppu-hells-gyg"
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-beppu-hells").replace("__HEAD__", "Tours and tickets in Beppu")
           .replace("__BLURB__", "Popular tours and tickets in and around Beppu, as listed by our partner. Check what is included, and the meeting point, before you book.")
           .replace("__MORE__", "See more tours and tickets in Beppu")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", "Beppu").replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w98's and w99's rows): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-beppu-hells-picks"
GYG_PICKS = [("Beppu hells tours", "beppu hells tour"),
             ("Beppu and Yufuin day trips from Fukuoka", "beppu yufuin day trip from fukuoka")]
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">Popular on this trip</strong> (partner link): %s</p>') % (
    GYG_PICKS_PID, " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-beppu-hells-%d" % (quote(q), GYG_PARTNER, n)), lab)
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
    '<p>Beppu sits on so much hot water that steam rises from the streets. Its seven &ldquo;hells&rdquo; are the springs too hot to bathe in: '
    'a cobalt-blue pond, a blood-red one, boiling mud and a geyser. One ticket covers all seven, and a city bus gets you there from the station. '
    'This guide puts the official answers in one place, from the ticket and the best order to the train or bus from Fukuoka, with a clear note where we could not confirm something.</p>',
    toc_html,
    QUICK,
    HELLS,
    TICKETS,
    ROUTE,
    GYG_BOX,
    GYG_PICKS_ROW,
    BUSES,
    FROMFUK,
    AIRPORT,
    STATION,
    ONSEN,
    airalo,
    COSTS,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Planning more of Japan?</strong> Our <a href="/blog/japan-travel-packing-guide">Japan travel and packing guide</a> covers what to pack, rail passes, etiquette and a budget breakdown, '
    'our <a href="/blog/osaka-to-fukuoka">Osaka to Fukuoka guide</a> has the Shinkansen to Hakata, and our <a href="/blog/nagasaki-day-trip">Nagasaki day trip guide</a> the other way from Hakata.\n</div>',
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

# hero button: a quiet way to the Hakata Pocket Guide from the top of the article (as w96, w99)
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
    __import__("hero_scene").scene("onsen"),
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


for _bad in ("Sapporo", "sapporo-pocket", "Odori", "Chitose", "Narita", "Haneda", "Miyajima", "Mizuho"):
    if re.search(r"\b%s\b" % re.escape(_bad), re.sub(r"<script[^>]*>.*?</script>", "", BODY, flags=re.S)):
        die("leftover text from another guide in the Beppu article: %r" % _bad)
if re.search(r"__[A-Z][A-Z_]+__", page):
    die("placeholder left in the page: %r" % re.search(r"__[A-Z][A-Z_]+__", page).group(0))
# every partner link on the page sends the referrer and is labelled sponsored (w72 checks this too)
for _a in re.findall(r'<a [^>]*href="https?://(?:www\.)?(?:japan-bullettrain\.com|getyourguide\.com|[a-z.]*airalo|airalo\.tpx\.li|[a-z.]*tpx\.li|[a-z.]*tpo\.lu)[^"]*"[^>]*>', page):
    _rel = re.search(r'rel="([^"]*)"', _a)
    if not _rel or not {"nofollow", "noopener", "sponsored"} <= set(_rel.group(1).split()) or "noreferrer" in _rel.group(1):
        die("partner link without rel=\"nofollow noopener sponsored\": %s" % _a[:160])
for _pid in ("gyg-beppu-hells", "gyg-beppu-hells-picks", "airalo-beppu-hells"):
    if page.count('data-ps-placement="%s"' % _pid) != 1:
        die("placement %s not on the page exactly once" % _pid)
PUB = os.path.join(ROOT, "public")
for _p in ("hakata-pocket.html", "blog/hakata-station-guide.html", "blog/osaka-to-fukuoka.html", "blog/japan-travel-packing-guide.html", "blog/nagasaki-day-trip.html", "japan-budget.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)


# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/osaka-to-fukuoka" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Osaka to Fukuoka card (anchor for the new card) was not found: run w99 first")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Beppu Hells: title card with a steaming hot pool" width="680" height="340" loading="lazy">\n'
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
    """A plain dark title card in the style of osaka-to-fukuoka-card-680.webp: a name and a drawn steaming blue pool."""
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
    W, H, S = 680, 340, 2   # drawn at twice the size, then scaled down for smooth edges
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
    d.text((44 * S, 92 * S), "Beppu", font=big, fill=(255, 255, 255))
    d.text((44 * S, 146 * S), "Hells", font=big, fill=(255, 255, 255))
    d.text((46 * S, 218 * S), "Seven hot springs, one ticket", font=small, fill=(201, 209, 240))
    # a cobalt-blue hot pool with rocks and soft steam, on the right
    cx, cy = 520 * S, 250 * S
    d.ellipse((cx - 120 * S, cy - 26 * S, cx + 120 * S, cy + 26 * S), fill=(30, 127, 214))
    d.ellipse((cx - 100 * S, cy - 18 * S, cx + 100 * S, cy + 14 * S), fill=(62, 198, 232))
    for rx, ry, rw, rh in ((-122, 4, 30, 14), (112, 2, 34, 15), (-80, 22, 26, 10), (70, 22, 30, 10)):
        d.ellipse((cx + (rx - rw) * S, cy + (ry - rh) * S, cx + (rx + rw) * S, cy + (ry + rh) * S), fill=(58, 63, 114))
    for px0, scale in ((-50, 1.0), (0, 1.25), (50, 1.0)):
        for i, (dx, r, a) in enumerate(((0, 9, 150), (-6, 13, 120), (5, 17, 90), (-3, 21, 65), (7, 25, 40))):
            x0, y0 = cx + int((px0 + dx * scale) * S), cy - int((20 + i * 26 * scale) * S)
            rr = int(r * scale * S)
            d.ellipse((x0 - rr, y0 - rr, x0 + rr, y0 + rr), fill=(244, 245, 251, a))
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
