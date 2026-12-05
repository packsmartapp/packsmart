#!/usr/bin/env python3
"""
w161: new page /blog/okinawa-guide (5 Dec 2026, owner's go-ahead: "yes, start with Okinawa"). Okinawa's main island this
winter and spring, based in Naha: getting there by air, Yui Rail from Naha Airport with the first and last trains, which IC
cards work where (Suica on the monorail and the Yanbaru Express, OKICA or cash on the route buses), the buses without a
car, the express buses to Churaumi Aquarium and its winter hours, Shuri Castle with the rebuilt Seiden (open since 23 Nov
2026, timed slots booked ahead), Kokusai-dori, the First Makishi Public Market, Tsuboya and Naminoue, the south (the Peace
Memorial Museum, Okinawa World, Sefa-utaki and its winter restriction), the Kerama ferries from Tomari, whale watching
from Zamami, the hikanzakura, beach seasons and the jellyfish warning, driving (licence, bus lanes), food in the tourism
bureau's words, tourist information and lockers, weather, sunset, help and a three-day plan. An article without its own
Pocket Guide: it points to the Haneda and Kansai Airport Pocket Guides. Built from the Hakodate generator (w160): same
template, helpers, TOC tiles, FAQ, related posts and the one Sources list. Official sources are NAMED, never linked (D59).

Run from the repo root:  python3 tools/w161_okinawa_page.py   (right after w160 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (a card at the end of "Beyond the Golden Route", after Beppu),
w75 (Packy, topic "japan", starters "okinawa"), w76, w77 (kind "okinawa"), w79, w87, w92, w125 (the car rental box, pick-up
Naha), w137, w97 and w72 (see CLAUDE.md). A card on /blog and a sitemap entry (this script). Link in (marker
ps-okinawa-link, idempotent): a sentence after the cherry blossom article's Okinawa line (w156 runs before this script).

Facts: ONLY from docs/research/okinawa-sources.md (read 5 Dec 2026: Yui Rail (its timetable data to 28 Feb 2027, fares,
IC card and pass pages), OKICA, Naha City (its 2026 transport handbook, wording only, and the Kokusai-dori traffic
report), Naha Bus and Ryukyu Bus Kotsu, Okinawa Bus, Yanbaru Express (the timetable valid from 1 Nov 2025, linked on its
site on 5 Dec 2026), the Okinawa Airport Shuttle, Naha Airport, Shurijo Castle Park, Okinawa Prefecture, the prefectural
police bus-lane map, Okinawa Churaumi Aquarium, the Peace Memorial Museum, the Sefa-utaki site, Okinawa World, the First
Makishi Public Market, the Naha City Tourism Association, Naminoue-gu, Tokashiki and Zamami villages, the Zamami Village
Whale Watching Association, the Okinawa Convention & Visitors Bureau, JNTO, the JMA (Naha 47936) and NAOJ) and the notes
it points to (japan-basics for the flight times from Osaka, the licence rules, 110, 119 and the visitor hotline, the
rainy season and typhoons; cherry-blossom for Naha's hikanzakura). The note's "Not verified" list is obeyed: no Yui Rail
times after 28 Feb 2027, no Yui Rail station lockers, no route 111 or 117 or limousine bus times, no shuttle arrival
times, no Yanbaru Express New Year times or trip 15, no bus-lane roads, no "Y-number" plates, no flight times from Tokyo,
no Shuri Castle New Year hours or walking minutes beyond the bureau's 15, no Fukushu-en or Okinawa World closed days, no
Multilingual Contact Center number, no 2027 sakura festival dates, no whale-watching tour times, no March 2027 ferry
times, no sea temperatures, no Okinawa soba (a search snippet only), no American Village description. Body copy carries
no prices (passes, tickets, ferries and the aquarium are "a fee"; Packy only). Partner names never appear in our own
words (D47).

Partner blocks (no Klook, no Booking.com, no transfer box, no luggage storage): a tours box with a search for "okinawa"
(placement gyg-okinawa-guide, cmp ps-okinawa-guide; the widget's results checked 5 Dec 2026: Kerama Islands snorkelling
from Naha, whale watching from Chatan and from Naha) after the whale-watching section, and a row of two targeted searches
under it (placement gyg-okinawa-guide-picks, cmp -1 and -2; checked: "okinawa whale watching" whale-watching tours from
Naha and Chatan, "kerama islands" Kerama snorkelling trips; "churaumi aquarium" was NOT used: it showed Perth); the eSIM
tiles copied from the Japan guide (placement airalo-okinawa-guide) before "Plan the trip"; the car rental box from w125
(pick-up Naha, checked on widget.discovercars.com/locations/japan/naha on 5 Dec 2026). SafetyWing from w64.

Hero: a shisa on the ridge of a red-tiled roof over a turquoise sea, no people (tools/hero_scene.py, kind
"okinawa-shisa"). The blog card image public/images/okinawa-guide-card-680.webp is drawn here with Pillow (title, the sea,
a red roof and the sun); an existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/okinawa-guide.html from the site template plus new body content.
  2. Makes public/images/okinawa-guide-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Hakodate card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the link (marker ps-okinawa-link) in the cherry blossom article.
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
SLUG = "okinawa-guide"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-05"
READ_MIN = 15   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_okinawa"   # ?src= on our own links from this page

TITLE = "Okinawa Travel Guide: Naha, Shuri Castle, Churaumi and Winter 2026/27 | PackSmart Blog"
H1 = "Okinawa Travel Guide: Winter and Spring 2027"
DESC = ("Okinawa this winter: Yui Rail from Naha Airport, Suica, buses to Churaumi, the rebuilt Shuri Castle, Kerama "
        "ferries, whales and cherry blossoms.")
KEYWORDS = ("Okinawa travel guide, Naha Airport to Naha, Yui Rail, Suica Okinawa, Churaumi Aquarium bus, Shuri Castle "
            "Seiden reservation, Kokusai-dori, Kerama Islands ferry, Zamami whale watching, Okinawa cherry blossoms, "
            "Okinawa in winter, Sefa-utaki")
CARD_IMG = "okinawa-guide-card-680.webp"
CARD_TEXT = ("Okinawa this winter and spring: Yui Rail and IC cards, the buses to Churaumi, Shuri Castle&rsquo;s rebuilt "
             "Seiden, the Kerama ferries, whales and the hikanzakura.")

if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 5 December 2026; the URLs are in
#      docs/research/okinawa-sources.md.
CHECKED = "Checked 5 December 2026."
SRC = {
    "yui": "Okinawa Urban Monorail (Yui Rail): the Naha Airport timetable and its timetable data to 28 February 2027, the IC card, OKICA and day-pass pages",
    "okica": "OKICA (Okinawa IC Card): the top page, how to use it and the FAQ",
    "naha": "Naha City: the 2026 public transport handbook and the 2025 Kokusai-dori traffic report; the Naha City Tourism Association and its tourist information centre page",
    "bus": "Naha Bus and Ryukyu Bus Kotsu (how to ride, the FAQ, passes and the notices of 30 November and 2 December 2026), Okinawa Bus (route list and the airport limousine bus), bus navi Okinawa and the route bus Shuyu Pass site",
    "ykb": "Yanbaru Express: its timetable (valid from 1 November 2025, the one on its site on 5 December 2026) and payment page; the Okinawa Airport Shuttle: its timetable to 31 January 2027",
    "airport": "Naha Airport: access, bus stops, tourist information, coin lockers and baggage storage",
    "shuri": "Shurijo Castle Park: hours and closures, the Seiden viewing ticket guide and the notices of 28 September, 9 October, 21 November and 30 November 2026; Okinawa Prefecture: the Governor&rsquo;s comment of 4 June 2026",
    "churaumi": "Okinawa Churaumi Aquarium: hours and closures, access and the dolphin show page",
    "south": "Okinawa Prefectural Peace Memorial Museum, Okinawa World (Gyokusendo) and the Sefa-utaki site (hours, closed days, admission, access and the notice of 15 October 2026)",
    "market": "the First Makishi Public Market (its official site) and Naminoue-gu",
    "ferry": "Zamami Village (the ferry page and the December 2026 to February 2027 sailings, fares and booking) and Tokashiki Village (the ship page and its December 2026 to February 2027 schedules)",
    "whale": "the Zamami Village Whale Watching Association",
    "ocvb": "the Okinawa Convention &amp; Visitors Bureau: getting around, by bus, rental vehicles, Naha, the beach pages, Okinawan food culture, the three-day trip and the Sefa-utaki notice of 10 March 2026",
    "pref": "Okinawa Prefecture: the Habu jellyfish page and the Okinawa Multilingual Contact Center page; the Okinawa Prefectural Police bus-lane map",
    "jnto": "JNTO: the Naha and main island page, the cars page and the FAQ; the Osaka Convention &amp; Tourism Bureau (flight times from Osaka)",
    "jma": "Japan Meteorological Agency (Naha climate normals, 1991-2020, and the cherry blossom normals) and the National Astronomical Observatory of Japan (sunrise and sunset in Naha)",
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
    ("Can I visit Shuri Castle now?",
     "Yes. The rebuilt Seiden, the main hall, opened to the public at noon on 23 November 2026. To go inside you need a "
     "timed slot booked in advance; there is no extra charge on the paid-area ticket. From December to March the paid "
     "area is open 8:30 to 18:00 (last entry 17:30), and no closure days are planned."),
    ("Is Churaumi Aquarium open in winter?",
     "Yes: 8:30 to 18:30 (last entry 17:30). The aquarium says no closures are planned until 31 March 2027, except for "
     "typhoons, and it plans to open over New Year. The dolphin shows are suspended from 4 to 9 January 2027."),
    ("How do I get from Naha Airport to Kokusai-dori?",
     "Take Yui Rail, the monorail, from Naha Airport Station: 13 minutes to Kenchomae (Prefectural Office) at one end of "
     "Kokusai-dori, or 16 minutes to Makishi at the other. From the airport the first train is at 6:00 and the last at 23:30."),
    ("Can I use Suica in Okinawa?",
     "On Yui Rail, yes: Suica, PASMO, ICOCA and the other nationwide IC cards work. The Yanbaru Express bus takes them "
     "too. On the main route buses (Naha Bus, Ryukyu Bus Kotsu) the companies list cash, OKICA and, on some routes, a "
     "contactless credit card; OKICA does not work with Suica or PASMO."),
    ("How do I get to Churaumi Aquarium without a car?",
     "By express bus from Naha Airport or central Naha. On the Yanbaru Express timetable it is about 2 hours 15 minutes "
     "from the airport to Kinen-koen-mae; the aquarium says about 2 hours 30 minutes, then about 10 minutes on foot. The "
     "last bus back leaves Kinen-koen-mae at 17:15."),
    ("Can I swim in Okinawa in winter?",
     "Not at the official beaches: their swimming seasons start in March or April (Naminoue in Naha from mid-April). "
     "Okinawa Prefecture&rsquo;s Habu jellyfish warning runs from 1 June to 30 September."),
    ("When is whale watching in Okinawa?",
     "The Zamami Village Whale Watching Association gives 8 January to 28 March 2027. The Queen Zamami leaves Tomari "
     "Port in Naha at 9:00 and comes back from Zamami at 16:20, which leaves time for a tour."),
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
    "about": [{"@type": "Place", "name": "Okinawa"}, {"@type": "Place", "name": "Naha"},
              {"@type": "Place", "name": "Shuri Castle"}, {"@type": "Place", "name": "Okinawa Churaumi Aquarium"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Okinawa travel guide", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer"),
    ("getting-there", "Getting there"),
    ("yui-rail", "From Naha Airport by Yui Rail"),
    ("ic-cards", "Suica, OKICA and paying"),
    ("buses", "Getting around without a car"),
    ("shuri", "Shuri Castle and the rebuilt Seiden"),
    ("churaumi", "Churaumi Aquarium"),
    ("naha", "Naha: Kokusai-dori, the market, Tsuboya"),
    ("south", "The south: the Peace Memorial Museum, Okinawa World, Sefa-utaki"),
    ("kerama", "The Kerama Islands by ferry"),
    ("whales", "Whale watching"),
    ("sakura", "Cherry blossoms in January"),
    ("beaches", "Beaches and the sea in winter"),
    ("driving", "Driving"),
    ("food", "What to eat"),
    ("info", "Tourist information and lockers"),
    ("weather", "Weather and daylight"),
    ("three-days", "Three days in winter"),
    ("help", "Help on the spot"),
    ("plan", "Plan the trip"),
    ("save-offline", "Pocket Guides for the way there"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "getting-there": "Getting there", "yui-rail": "Yui Rail", "ic-cards": "IC cards",
    "buses": "Buses", "shuri": "Shuri Castle", "churaumi": "Churaumi", "naha": "Naha", "south": "The south",
    "kerama": "Kerama ferries", "whales": "Whales", "sakura": "Cherry blossoms", "beaches": "Beaches",
    "driving": "Driving", "food": "Food", "info": "Info, lockers", "weather": "Weather", "three-days": "Three days",
    "help": "Help", "plan": "Plan", "save-offline": "Pocket Guides", "sources": "Sources", "faq": "FAQ",
    "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "In five lines"),
    ("yui-rail", "&#128669;", "Yui Rail", "Airport to town"),
    ("ic-cards", "&#128179;", "IC cards", "Suica or OKICA"),
    ("shuri", "&#127983;", "Shuri Castle", "Book the Seiden"),
    ("churaumi", "&#128011;", "Churaumi", "Bus, hours"),
    ("kerama", "&#9972;", "Kerama ferries", "From Tomari"),
    ("whales", "&#128051;", "Whales", "8 Jan to 28 Mar"),
    ("beaches", "&#127958;&#65039;", "Beaches", "Seasons, jellyfish"),
    ("three-days", "&#128506;&#65039;", "Three days", "In order"),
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
<h2>Quick answer: Okinawa this winter</h2>
<ul>
<li><strong>Getting there:</strong> you fly, to Naha Airport. <strong>Into town:</strong> Yui Rail, the monorail, 13 minutes to Kenchomae and 16 to Makishi, the two ends of Kokusai-dori; 27 to Shuri.</li>
<li><strong>Shuri Castle:</strong> the rebuilt Seiden opened on 23 November 2026. Going inside needs a timed slot booked ahead, at no extra charge on the paid-area ticket.</li>
<li><strong>Churaumi Aquarium:</strong> 8:30 to 18:30, no closures planned until 31 March 2027; about 2 hours 15 minutes from the airport on the Yanbaru Express.</li>
<li><strong>Paying:</strong> Suica and the other nationwide IC cards work on Yui Rail and the Yanbaru Express; on the main route buses pay cash, OKICA or, on some routes, a contactless card.</li>
<li><strong>Winter:</strong> no swimming at the official beaches (their seasons start in March or April), whale watching from Zamami from 8 January to 28 March 2027, and the hikanzakura from mid-January.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From Yui Rail, Shurijo Castle Park, the aquarium, the bus and ferry operators, Okinawa Prefecture and the Okinawa Convention &amp; Visitors Bureau, checked 5 Dec 2026.</p>
</div>"""

GETTING = """<h2 id="getting-there">Getting there</h2>
<ul>
<li><strong>By air:</strong> JNTO says that to reach Okinawa from Japan&rsquo;s main cities you have to fly. Naha Airport (OKA) is the gateway to all the Okinawa islands, with planes from dozens of places in Japan.</li>
<li><strong>From Osaka:</strong> about 2 hours 10 minutes from Itami or 2 hours 20 minutes from Kansai Airport, the Osaka Convention &amp; Tourism Bureau says. We could not confirm official flight times from Tokyo.</li>
<li><strong>At Naha Airport:</strong> Naha Airport Station, for Yui Rail, is reached by the walkway from the 2nd floor of the domestic area. The buses leave from stops 1 to 6 outside.</li>
</ul>
""" + sources(["jnto", "airport"])

YUI = """<h2 id="yui-rail">From Naha Airport by Yui Rail</h2>
<p>Yui Rail is a single monorail line from the airport through central Naha to Shuri and on to Tedako-Uranishi, 19 stations in about 40 minutes.</p>
<ul>
<li><strong>Minutes from Naha Airport:</strong> Akamine 4, Onoyama Park 7, Asahibashi 11 (for the Naha Bus Terminal), Kenchomae 13, Miebashi 14, Makishi 16, Omoromachi 19, Shuri 27, Tedako-Uranishi 37.</li>
<li><strong>How often:</strong> on weekdays every 6 to 8 minutes for most of the day, every 4 to 5 minutes at the morning and evening peaks, every 10 to 15 minutes after 22:00. On Saturdays, Sundays and holidays about every 10 minutes.</li>
<li><strong>From the airport:</strong> first train 6:00, last 23:30, every day. On Fridays and on 31 December an extra late train leaves the airport at 0:00 for Makishi.</li>
<li><strong>To the airport:</strong> the last trains leave Shuri at 23:38, Makishi at 23:50 and Kenchomae at 23:54, arriving at 0:07. The first leaves Kenchomae at 5:44 and arrives at 5:57.</li>
<li><strong>Extra holiday trains</strong> are planned on 12, 19, 26, 27 and 31 December and 1 to 3 January; Yui Rail says they may be cancelled. These times come from Yui Rail&rsquo;s timetable up to 28 February 2027; we could not see a timetable for March.</li>
<li><strong>Day passes:</strong> a 1-day pass (24 hours from when you buy it) and a 2-day pass (48 hours), sold at every station; Yui Rail suggests buying it just before you ride. Showing a valid pass gives a discount at Shuri Castle and other sights. A fee.</li>
</ul>
""" + sources(["yui", "airport", "ocvb"])

IC = """<h2 id="ic-cards">Suica, OKICA and paying</h2>
<ul>
<li><strong>On Yui Rail:</strong> Suica and the cards that work with it (PASMO, ICOCA, Kitaca, TOICA, manaca, PiTaPa, SUGOCA, nimoca and Hayakaken), on a card or a phone. You can top up at the counters and machines. Naha City says contactless credit and debit cards work too.</li>
<li><strong>OKICA</strong> is Okinawa&rsquo;s own card, for Yui Rail, the route buses (not tour or limousine buses), taxis and shops. OKICA&rsquo;s own FAQ says it cannot be used with Suica or PASMO, in either direction.</li>
<li><strong>On the route buses</strong> of Naha Bus and Ryukyu Bus Kotsu: cash, OKICA, or a contactless credit card on some routes (only buses with the touch-payment sticker). Their pages do not mention Suica, so check on the bus. Bring coins and small notes: drivers cannot change large notes.</li>
<li><strong>On the Yanbaru Express</strong> (to Churaumi): Suica and the nationwide cards (not PiTaPa), contactless cards and phone payments; not OKICA.</li>
</ul>
""" + sources(["yui", "okica", "naha", "bus", "ykb"])

BUSES = """<h2 id="buses">Getting around without a car</h2>
<ul>
<li><strong>The bus network:</strong> the Okinawa Convention &amp; Visitors Bureau describes local buses, airport limousine buses to the big resort hotels, shuttle buses between the main sights and tour buses. Route numbers are the same whichever company runs the bus.</li>
<li><strong>Paying on the bus:</strong> on Naha Bus city routes numbered below 20 (except 10 and 12) you pay as you get on. On the other Naha Bus and Ryukyu Bus routes you pay as you get off: take a numbered ticket, or tap OKICA, when you get on.</li>
<li><strong>Kokusai-dori stops:</strong> only city buses stop at Matsuo 1-chome and Tembusu-mae, and only buses leaving the city at Hotel Collective-mae and Makishi.</li>
<li><strong>Sundays 12:00 to 18:00:</strong> Kokusai-dori is a transit mall, closed to all traffic except Naha Bus route 10; other buses take a detour.</li>
<li><strong>At Naha Airport:</strong> stop 1 for the limousine buses, the Okinawa Airport Shuttle and the Yanbaru Express; stop 2 for the highway buses 111 and 117 (117 runs direct to Churaumi Aquarium).</li>
<li><strong>Holidays:</strong> the buses run holiday timetables from 31 December to 3 January.</li>
<li><strong>Passes</strong> (a fee each): Naha Bus&rsquo;s 1-day pass for Naha city; the Bus-Mono Pass, which adds Yui Rail; a Saturday, Sunday and holiday pass for Naha Bus and Ryukyu Bus; the Okinawa route bus Shuyu Pass, for visitors only (you may be asked for your passport and return ticket; it includes a Yui Rail 1-day ticket); and the Shuri Castle restoration 1-day pass, on sale and valid from 13 October 2026 to 31 March 2027, for the four route-bus companies (not the 111, the 117, tour or limousine buses) and all of Yui Rail, sold only at counters.</li>
<li><strong>Luggage</strong> on Naha Bus and Ryukyu Bus route buses: up to 10 kg and 1 m long; no surfboards, and no eating or drinking.</li>
<li><strong>New this winter:</strong> a trial weekend bus between Tedako-Uranishi Station and Chatan, on Saturdays, Sundays and holidays from 5 December 2026 to the end of February 2027 (not over New Year); cash or OKICA only.</li>
</ul>
""" + sources(["ocvb", "naha", "bus", "airport"])

SHURI = """<h2 id="shuri">Shuri Castle and the rebuilt Seiden</h2>
<div class="ps-warn"><strong class="h">Going inside the Seiden needs a booked slot</strong><p>Slots are timed and sold online on the castle park&rsquo;s ticket site, first come, first served, from 13:00 on the 1st of the month two months ahead (February 2027 went on sale on 1 December 2026, March on 1 January 2027). A slot costs nothing on top of the paid-area ticket. On the day, slots are sold only if any are left: online up to 15 minutes before, or at the Kofukumon ticket counter. Annual pass holders and visitors who enter free need a slot too (preschool children do not).</p></div>
<ul>
<li><strong>The Seiden is back:</strong> the rebuilt main hall opened to the public at noon on 23 November 2026, the date Okinawa Prefecture&rsquo;s Governor announced on 4 June 2026.</li>
<li><strong>Hours, December to March:</strong> the free area 8:00 to 18:30; the paid area 8:30 to 18:00 (last entry 17:30); the last Seiden slot 17:00 to 17:29. From April to November: free area 8:00 to 19:30, paid area 8:30 to 19:00 (last entry 18:30), last slot 18:00 to 18:29. The park says no closure days are planned; it had not posted New Year hours.</li>
<li><strong>Inside:</strong> shoes off, about 15 minutes in the hall; 90 to 120 minutes for the whole visit from Shuri Mori-kan. The park says to allow 40 to 50 minutes from arriving at Shuri Station to your slot.</li>
<li><strong>Not on show for now:</strong> the foundation remains under the Seiden&rsquo;s floor are covered through the cooler, drier months, until about June 2027.</li>
<li><strong>Getting there:</strong> Yui Rail to Shuri, then about a 15-minute walk, the tourism bureau says; or the city buses 7, 14, 17 and 346.</li>
<li><strong>The park&rsquo;s website:</strong> its English, Korean and Chinese translation was switched off on 9 October 2026; the Japanese pages work as usual.</li>
</ul>
""" + sources(["shuri", "ocvb", "yui"])

CHURA = """<h2 id="churaumi">Churaumi Aquarium</h2>
<ul>
<li><strong>Hours:</strong> 8:30 to 18:30, last entry 17:30. The aquarium says no closures are planned until 31 March 2027, except for typhoons, and its New Year hours are planned as usual. The dolphin shows are suspended from 4 to 9 January 2027. A fee.</li>
<li><strong>Where:</strong> in the north of the main island. The aquarium gives about 2 hours 30 minutes by express bus, then about 10 minutes on foot from the Kinen-koen-mae stop; about 2 hours by car on the expressway.</li>
<li><strong>The Yanbaru Express</strong> (from Naha Airport stop 1): on the timetable on its site on 5 December 2026 (valid from 1 November 2025), buses leave the airport at 10:10, 11:30, 12:30 and 14:10, and later in the day; two earlier buses start at Kenchomae north exit at 6:40 and 8:40 (8:40 arrives at 10:45). About 2 hours 15 minutes from the airport, with a short rest stop. Pay for everyone in your group as you get on; no booking.</li>
<li><strong>Back to Naha</strong> from Kinen-koen-mae: 13:15, 14:15, 15:15, 16:15 and the last at 17:15, which reaches the airport at 19:45. Check the New Year times on the day.</li>
<li><strong>The Okinawa Airport Shuttle</strong> runs from Naha Airport only, about 2 hours on its express runs; its timetable to 31 January 2027 lists airport departures at 9:00, 10:20, 11:00, 11:30, 12:30, 13:45, 15:30 and 17:00. It suggests booking online, as the stop can be crowded.</li>
<li><strong>Route 117,</strong> the highway bus direct to the aquarium, leaves from airport stop 2; we could not read its timetable.</li>
</ul>
""" + sources(["churaumi", "ykb", "airport", "bus"])

NAHA = """<h2 id="naha">Naha: Kokusai-dori, the market, Tsuboya</h2>
<ul>
<li><strong>Kokusai-dori</strong> is Naha&rsquo;s main street, 1.6 km of shops, caf&eacute;s and bars, the tourism bureau says; between Kenchomae and Makishi stations. Closed to traffic on Sundays from 12:00 to 18:00.</li>
<li><strong>The First Makishi Public Market</strong> reopened in its new building on 19 March 2023: fish, meat and produce on the ground floor, and you can have what you buy there cooked upstairs (last orders 19:45 for cooking, 20:00 in the dining area). Open 8:00 to 22:00, hours vary by shop; closed on the 4th Sunday of the month, but open every day in December; New Year, the lunar New Year and Obon vary by shop. About 9 minutes on foot from Makishi Station.</li>
<li><strong>Tsuboya,</strong> just outside the market area, was the Ryukyu Kingdom&rsquo;s pottery centre; the Naha tourism association suggests Yachimun-dori for its atmosphere. The Tsuboya Pottery Museum is closed until 31 March 2027 (reopening planned on 1 April).</li>
<li><strong>Naminoue</strong> is the only swimming beach in the city, with a lifeguard, a jellyfish net, showers and lockers in its season (mid-April to October). Naminoue-gu shrine&rsquo;s office is open 9:00 to 16:45.</li>
<li><strong>Chatan&rsquo;s American Village</strong> is the tourism bureau&rsquo;s pick for lunch and the sunset on its own three-day route.</li>
</ul>
""" + sources(["ocvb", "market", "naha", "yui"])

SOUTH = """<h2 id="south">The south: the Peace Memorial Museum, Okinawa World, Sefa-utaki</h2>
<div class="ps-warn"><strong class="h">Sefa-utaki this winter: only to the entrance gate</strong><p>Because of drainage work, from 2 November 2026 to 5 January 2027 (planned) visitors can go only as far as Ujo-guchi, the entrance gate, and entry is free. The full site is planned to reopen on 6 January 2027.</p></div>
<ul>
<li><strong>Okinawa Prefectural Peace Memorial Museum:</strong> 9:00 to 17:00 (into the permanent exhibition until 16:30); closed from 29 December to 3 January and when a typhoon approaches. Cash only. A fee.</li>
<li><strong>Okinawa World</strong> (the Gyokusendo cave): 9:00 to 17:30, last entry 16:00; plan on 3 to 5 hours. Ryukyu Bus 83 from Naha Airport, or 54 or 83 from the Naha Bus Terminal, to Gyokusendo-mae; about 30 minutes from the airport by car. A fee.</li>
<li><strong>Sefa-utaki,</strong> the World Heritage sacred site: from November to February 9:00 to 17:30 (last ticket 16:45, last entry 17:00), from March to October 9:00 to 18:00. Buy tickets at the Nanjo City Regional Products Center, then walk about 500 m (7 to 10 minutes) to the entrance; allow 50 to 60 minutes. Closed to everyone six days a year by the lunar calendar: in 2027, 5 to 7 June and 29 to 31 October.</li>
<li><strong>Sefa-utaki&rsquo;s rules:</strong> no wheelchairs or pushchairs (stone paths, slopes and steps); swap high heels for the free loan shoes; dress without much bare skin; take nothing in or out.</li>
<li><strong>Sefa-utaki by bus:</strong> Yui Rail to Asahibashi, walk to the Naha Bus Terminal, then Toyo Bus 338 from platform 7, about 60 minutes, to Sefa-utaki-iriguchi.</li>
</ul>
""" + sources(["south", "ocvb"])

KERAMA = """<h2 id="kerama">The Kerama Islands by ferry</h2>
<p>Zamami and Tokashiki, the main Kerama islands, are a day trip from Tomari Port in Naha. Times from the two villages&rsquo; schedules for December 2026 to February 2027; weather can change them, and March 2027 was not published yet.</p>
<ul>
<li><strong>Zamami by the Queen Zamami</strong> (fast boat, Tomari Port north bank): Tomari 9:00, Zamami 9:50; back from Zamami 16:20, Tomari 17:10. That is about six and a half hours on the island. On a few days the order of calls changes.</li>
<li><strong>Zamami by Ferry Zamami</strong> (south bank, by Tomarin): Tomari 10:00, Zamami 12:00; back 14:00, Tomari 16:00. Not on 19 and 26 February 2027.</li>
<li><strong>Booking Zamami:</strong> by phone from a month before up to the day before, or online from 55 days before; no same-day booking. Collect the tickets on the day at the Tomarin counter, and board 10 minutes before. A small island entry tax is added.</li>
<li><strong>Tokashiki by the Marine Liner</strong> (fast boat): out of service until 11 December 2026; from 12 December Tomari 9:00 and 16:00, 40 minutes; back from Tokashiki 10:00 and 17:00.</li>
<li><strong>Tokashiki by Ferry Tokashiki:</strong> Tomari 10:00, Tokashiki 11:10; back 15:30, Tomari 16:40. Off for inspection on 15, 17, 18, 20, 21, 22, 23, 25, 27 and 28 February 2027.</li>
</ul>
""" + sources(["ferry", "ocvb"])

WHALES = """<h2 id="whales">Whale watching</h2>
<ul>
<li><strong>Season:</strong> the Zamami Village Whale Watching Association gives 8 January to 28 March 2027.</li>
<li><strong>Booking:</strong> with one of its member shops, ideally by the day before; tours can change with the weather and sea. Boats keep at least 100 m from the whales, nobody swims with them, and everyone wears a life jacket.</li>
<li><strong>A day trip from Naha:</strong> the Queen Zamami out at 9:00 and back at 16:20 leaves time for a tour; check the shop&rsquo;s tour times before you book the boat.</li>
</ul>
""" + sources(["whale", "ferry"])

SAKURA = """<h2 id="sakura">Cherry blossoms in January</h2>
<ul>
<li><strong>A different tree:</strong> Okinawa has the deep-pink hikanzakura, not the Somei-yoshino of Tokyo and Kyoto. In Naha the Japan Meteorological Agency&rsquo;s average first bloom is 16 January and full bloom 4 February; in 2026 they came on 18 January and 3 February.</li>
<li><strong>Festivals:</strong> we found no official 2027 dates for the sakura festivals in the north of the island. Our <a href="/blog/japan-cherry-blossoms-2027?src=__SRCQ__">cherry blossom guide</a> has the rest of Japan.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["jma"])

BEACH = """<h2 id="beaches">Beaches and the sea in winter</h2>
<ul>
<li><strong>Swimming seasons:</strong> each official beach sets its own. In the tourism bureau&rsquo;s listings, Naminoue is mid-April to October, Ginowan Tropical Beach mid-April to 30 October, Minna Beach April to October, Sesoko Beach March to November, Zamami&rsquo;s Furuzamami, Ama and Nishibama beaches 18 April to 30 November, and Kouri Beach late June to mid-October. Seasons and times can change with the weather.</li>
<li><strong>So in December to February</strong> none of these beaches is in its swimming season. A walk on the beach is another matter.</li>
<li><strong>Jellyfish:</strong> Okinawa Prefecture&rsquo;s Habu jellyfish warning runs from 1 June to 30 September, the months with the most stings. It also warns about the Portuguese man-of-war and a toxic seaweed.</li>
</ul>
""" + sources(["ocvb", "pref"])

DRIVE = """<h2 id="driving">Driving</h2>
<ul>
<li><strong>Your licence:</strong> with a foreign licence you need the booklet-type International Driving Permit, with your passport and home licence; card or phone permits are not valid, JNTO says. Licences from France, Switzerland, Germany, Belgium, Monaco and Taiwan need an official Japanese translation instead.</li>
<li><strong>The rules:</strong> cars drive on the left. Seat belts for everyone, no phone while driving and no alcohol at all.</li>
<li><strong>The tourism bureau&rsquo;s tips:</strong> roads made with limestone are slippery after rain; about 80% of accidents happen in car parks; free street parking is rare. After an accident stay at the scene, call 110 (119 if anyone is hurt) and the rental company.</li>
<li><strong>Bus lanes in Naha:</strong> 7:30 to 9:00 and 17:30 to 19:00 on weekdays, not at weekends, on holidays or on 2 and 3 January (Okinawa Prefectural Police). Do not stop near bus stops while buses are running.</li>
</ul>
""" + sources(["ocvb", "jnto", "pref", "naha"])

FOOD = """<h2 id="food">What to eat</h2>
<p>In the words of the Okinawa Convention &amp; Visitors Bureau:</p>
<ul>
<li><strong>Goya champuru:</strong> a stir-fry of bitter melon with tofu and other vegetables.</li>
<li><strong>Also named:</strong> hana-ika (sliced squid), minudaru (steamed pork in a black sesame sauce), gunbomachi (burdock root wrapped in roasted pork) and ashi tibichi (pig&rsquo;s feet slow-cooked with kelp and daikon). The bureau also writes about awamori, Okinawa&rsquo;s own spirit.</li>
<li><strong>At the market:</strong> buy fish or meat on the ground floor of the First Makishi Public Market and have it cooked upstairs.</li>
</ul>
""" + sources(["ocvb", "market"])

INFO = """<h2 id="info">Tourist information and lockers</h2>
<ul>
<li><strong>Naha Airport tourist information:</strong> domestic area, 1st floor arrivals, 9:00 to 21:00; international area, 1st floor arrivals (in the Visitor Service Center), 9:00 to 19:00.</li>
<li><strong>Naha City Tourist Information Center,</strong> on Kokusai-dori, ground floor of Tembusu Naha: 9:00 to 19:00, English, Chinese and Korean; closed 31 December to 2 January and until 17:30 on 30 December. Same-day coin lockers 9:00 to 20:00. A notice of 3 December 2026 mentions a temporary closure, so check before you go.</li>
<li><strong>The Okinawa Tourist Information Center</strong> on the 2nd floor of the Naha Bus Terminal sells the Shuyu bus pass.</li>
<li><strong>At Naha Airport:</strong> coin lockers on the 1st, 2nd and 3rd floors, and staffed baggage counters, among them Yamato Transport on the domestic 1st floor (7:30 to 20:00). We found no lockers listed for the Yui Rail stations.</li>
</ul>
""" + sources(["airport", "naha"])

WEATHER = """<h2 id="weather">Weather and daylight</h2>
<ul>
<li><strong>Naha</strong> (Japan Meteorological Agency normals, 1991 to 2020): December highs of 21.5&deg;C and lows of 16.8&deg;C; January 19.8&deg;C and 14.9&deg;C; February 20.2&deg;C and 15.1&deg;C; March 21.9&deg;C and 16.7&deg;C; April 24.3&deg;C and 19.1&deg;C; May 27.0&deg;C and 22.1&deg;C. Rain on about 10 days a month, about 93 hours of sunshine in January and in February, and no snow.</li>
<li><strong>Wind:</strong> from December to March the wind blows mostly from the north, about 5 m/s on average, so bring a jacket for the boats and the coast.</li>
<li><strong>Later in the year:</strong> the rainy season usually runs from about 10 May to 21 June, and typhoons come mostly from July to September. JNTO calls spring and autumn the best time for the beaches and suggests avoiding Golden Week, the first week of May.</li>
<li><strong>Sunset in Naha:</strong> 17:37 on 1 December, 17:49 on 1 January, 18:12 on 1 February, 18:30 on 1 March, 18:46 on 1 April and 19:01 on 1 May 2027. Sunrise is latest in mid-January, about 7:18.</li>
</ul>
""" + sources(["jma", "jnto"])

EXAMPLE = """<h2 id="three-days">Three days in winter</h2>
<p>Our own suggestion, built from the hours and times above.</p>
<ol>
<li><strong>Day 1, Naha:</strong> Yui Rail from the airport; Shuri Castle with a booked Seiden slot (allow 40 to 50 minutes from Shuri Station); then Kokusai-dori, the First Makishi Public Market and Tsuboya. Sunset is about 17:40 to 18:10 in December and January.</li>
<li><strong>Day 2, Churaumi:</strong> the 8:40 Yanbaru Express from Kenchomae north exit (Kinen-koen-mae 10:45), the aquarium, and back on the 15:15 or the last bus at 17:15.</li>
<li><strong>Day 3, choose:</strong> the south, with Sefa-utaki by Toyo Bus 338 (only to the gate until 5 January 2027) and the Peace Memorial Museum (closed 29 December to 3 January) or Okinawa World; or Zamami on the 9:00 Queen Zamami, back at 16:20, booked ahead, with whale watching from 8 January.</li>
</ol>
"""

HELP = """<h2 id="help">Help on the spot</h2>
<ul>
<li><strong>Emergencies:</strong> police <a href="tel:110">110</a>; fire and ambulance <a href="tel:119">119</a>. The Japan Visitor Hotline, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day in English, Chinese and Korean.</li>
<li><strong>Okinawa Multilingual Contact Center</strong> (Okinawa Prefecture): 9:00 to 19:00 every day, in English, Chinese, Korean and Thai, for tourist information, interpreting and help in a typhoon; it has a free internet phone you can use over Wi-Fi.</li>
<li><strong>Numbers:</strong> Shurijo Castle Park <a href="tel:+81988862020">098-886-2020</a>; Churaumi Aquarium <a href="tel:+81980483748">0980-48-3748</a>; Zamami ferry bookings <a href="tel:+81988684567">098-868-4567</a>; Tokashiki ferry <a href="tel:+81988687541">098-868-7541</a>; Naha Airport tourist information <a href="tel:+81988576884">098-857-6884</a>; Naha City Tourist Information Center <a href="tel:+81988684887">098-868-4887</a>.</li>
</ul>
""" + sources(["pref", "shuri", "churaumi", "ferry", "airport", "naha"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Flying from Tokyo? Our <a href="/blog/haneda-airport-guide?src=__SRCQ__">Haneda Airport guide</a> has the terminals and the trains. From Osaka, our <a href="/blog/kansai-airport-guide?src=__SRCQ__">Kansai Airport guide</a>. For the whole trip, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

_PG = ("<a class=\"ps-btn2\" href=\"/%s-pocket?src=__SRCQ__\" onclick=\"try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}\" "
       "style=\"display:inline-block;text-decoration:none;margin:0 8px 8px 0;\">%s</a>")
SAVE_BOX = ("""<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">Pocket Guides for the way there: no app, works offline</h3>
<p>Most trips to Okinawa start with a flight from Tokyo or Osaka. Each airport Pocket Guide has the terminals, the trains, lockers and help on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p>""" + "\n".join(_PG % (k, n) for k, n in (("haneda", "Haneda Airport Pocket Guide"), ("kix", "Kansai Airport Pocket Guide"))) + """</p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""").replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 5 December 2026 against Yui Rail, OKICA, Naha City, Naha Bus and Ryukyu Bus Kotsu, Okinawa Bus, the Yanbaru Express, the Okinawa Airport Shuttle, Naha Airport, Shurijo Castle Park, Okinawa Prefecture and its police, Okinawa Churaumi Aquarium, the Peace Memorial Museum, Okinawa World, the Sefa-utaki site, the First Makishi Public Market, the Naha City Tourism Association, Naminoue-gu, Zamami and Tokashiki villages, the Zamami Village Whale Watching Association, the Okinawa Convention &amp; Visitors Bureau, JNTO, the Japan Meteorological Agency and the National Astronomical Observatory of Japan. The three-day plan is our own reading of the timetables. There are no prices on this page. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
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
    + _card("Haneda Airport Guide", "The terminals, the trains into Tokyo, lockers and help.", "/blog/haneda-airport-guide", "Airport Guide")
    + _card("Kansai Airport Guide", "The terminals, the trains to Osaka and Kyoto, lockers and help.", "/blog/kansai-airport-guide", "Airport Guide")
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




GYG_Q = "okinawa"   # widget results checked 5 Dec 2026: Kerama Islands snorkelling from Naha, whale watching from Chatan and from Naha
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Okinawa tours")
           .replace("__BLURB__", "Kerama Islands boat trips and whale watching from Naha, as listed by our partner. Check what is included, the meeting point and the cancellation terms before you book.")
           .replace("__MORE__", "See more Okinawa tours")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w140's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Whale-watching tours", "okinawa whale watching"),   # checked 5 Dec 2026: whale watching from Naha and Chatan
             ("Kerama Islands trips", "kerama islands")]          # checked 5 Dec 2026: Kerama snorkelling trips from Naha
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
    '<p>Okinawa is Japan&rsquo;s southernmost prefecture, a chain of subtropical islands; Naha, its capital, is on the main island. '
    'This guide puts the official answers for a winter or spring visit in one place: Yui Rail from the airport and which IC cards work, '
    'the buses to Churaumi Aquarium, how to see inside Shuri Castle&rsquo;s rebuilt Seiden, the ferries to the Kerama Islands and the whales, '
    'and what winter means for the beaches.</p>',
    toc_html,
    QUICK,
    GETTING,
    YUI,
    IC,
    BUSES,
    SHURI,
    CHURA,
    NAHA,
    SOUTH,
    KERAMA,
    WHALES,
    GYG_BOX,
    GYG_PICKS_ROW,
    SAKURA,
    BEACH,
    DRIVE,
    FOOD,
    INFO,
    WEATHER,
    EXAMPLE,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Going on to Tokyo or Osaka?</strong> Our <a href="/blog/haneda-airport-guide">Haneda Airport guide</a> and <a href="/blog/kansai-airport-guide">Kansai Airport guide</a> have the trains into town. '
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "okinawa-shisa", 5 Dec 2026)
    __import__("hero_scene").scene("okinawa-shisa"),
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
for _bad in ("Hokuto", "Goryokaku", "Motomachi", "SAPICA", "Kanemori", "Hakodate", "Sapporo"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the Okinawa article: %r" % _bad)
# no prices in our own words (owner's rule): none at all on this page
if "ps-fare" in _vis:
    die("a fare span on the Okinawa page")
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text)
if _yen:
    die("a price in the body copy: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the note's facts: said, not guessed
for _need in ("23 November 2026", "13:00 on the 1st", "17:00 to 17:29", "8:30 to 18:00", "about June 2027",
              "31 March 2027", "4 to 9 January 2027", "6:00, last 23:30", "23:54", "0:00", "28 February 2027",
              "OKICA", "PASMO", "10:10", "17:15", "19:45", "about 2 hours 30 minutes", "Kinen-koen-mae", "16:20",
              "11 December 2026", "19 and 26 February 2027", "8 January to 28 March 2027", "16 January", "4 February",
              "1 June to 30 September", "7:30 to 9:00", "5 January 2027", "5 to 7 June", "29 December to 3 January",
              "4th Sunday", "19 March 2023", "17:37", "21.5", "Toyo Bus 338", "10 kg", "Monaco"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# not verified or prices kept off the page (okinawa-sources.md "Prices" and "Not verified")
for _w in ("2,180", "3,950", "3,300", "2,900", "2,200", "1,440", "840", "3,500", "2,520", "Y-number", "Okinawa soba",
           "taco rice", "rafute", "sea temperature", "Michelin", "iconic", "hidden gem", "must-see", "Fukushu-en is open",
           "Yaedake Sakura Festival 2027", "Nago Sakura Festival 2027"):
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
for _p in ("haneda-pocket.html", "kix-pocket.html", "japan.html", "japan-budget.html",
           "blog/haneda-airport-guide.html", "blog/kansai-airport-guide.html", "blog/japan-cherry-blossoms-2027.html",
           "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/hakodate-guide" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Hakodate card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Okinawa travel guide: title card with a turquoise sea, a red-tiled roof and the sun" width="680" height="340" loading="lazy">\n'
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
    """A dark title card in the style of the other route cards: the name, a turquoise sea, a red-tiled roof and the sun."""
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
    d.text((44 * S, 62 * S), "Okinawa", font=ImageFont.truetype(fb, 46 * S), fill=(255, 255, 255))
    d.text((44 * S, 118 * S), "Winter & spring", font=ImageFont.truetype(fb, 32 * S), fill=(255, 255, 255))
    d.text((46 * S, 178 * S), "Naha, Shuri, Churaumi", font=ImageFont.truetype(fb, 22 * S), fill=(200, 220, 255))
    d.text((46 * S, 220 * S), "Yui Rail, buses, ferries", font=ImageFont.truetype(fr, 19 * S), fill=(214, 220, 235))

    d.ellipse((538 * S, 168 * S, 582 * S, 212 * S), fill=(255, 214, 140))                                           # sun
    d.ellipse((546 * S, 176 * S, 574 * S, 204 * S), fill=(255, 246, 216))
    d.polygon(((420 * S, 236 * S), (460 * S, 222 * S), (500 * S, 236 * S)), fill=(63, 127, 143))                  # islands
    d.polygon(((600 * S, 236 * S), (640 * S, 226 * S), (680 * S, 236 * S)), fill=(63, 127, 143))
    for i, c in enumerate(((15, 111, 168), (26, 163, 184), (95, 224, 208))):                                        # sea
        d.rectangle((400 * S, (236 + i * 22) * S, 680 * S, (258 + i * 22) * S), fill=c)
    d.rectangle((400 * S, 302 * S, 680 * S, 340 * S), fill=(251, 241, 216))                                         # sand
    d.polygon(((470 * S, 340 * S), (510 * S, 296 * S), (640 * S, 296 * S), (680 * S, 340 * S)), fill=(200, 69, 46))   # red roof
    for k in range(1, 8):
        x0 = 510 + k * 16
        d.line(((x0 * S, 296 * S), ((470 + k * 26) * S, 340 * S)), fill=(244, 239, 230), width=2 * S)
    d.line((((506) * S, 296 * S), (644 * S, 296 * S)), fill=(244, 239, 230), width=4 * S)
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-okinawa-link): a sentence after the cherry blossom article's Okinawa line. Checked before
#      writing.
LINK_A = '<a href="/blog/okinawa-guide?src=%s" style="color:#00C9A7;text-decoration:underline;">%s</a>'
_SAK = "<li><strong>Okinawa</strong> has a different tree, the hikanzakura, which opens in mid-January (Naha on average 16 January, full bloom 4 February).</li>"
LINKS = [
    ("japan-cherry-blossoms-2027.html", _SAK,
     _SAK[:-5] + ' <span class="ps-okinawa-link">Our ' + LINK_A % ("sakura", "Okinawa guide") + " has the rest of a winter trip there.</span></li>"),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-okinawa-link" in _txt:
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
    changed.append(_f + " (link to the Okinawa article)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
