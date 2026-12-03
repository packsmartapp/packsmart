#!/usr/bin/env python3
"""
w131: new page /blog/tateyama-kurobe-alpine-route (3 Dec 2026). The Tateyama Kurobe Alpine Route for the 2027 season:
what it is, the planned 2027 season (15 April to 30 November 2027) and the winter closure, the snow walls at Murodo
(Yuki-no-Otani: the official "mid-April till late June", the 2026 walk dates, the height as the Toyama Tourism
Organization and JNTO give it, since the route's own site gives none), every vehicle in order from Dentetsu Toyama to
Ogizawa with the official times (a table that turns into cards on a phone), which direction to take, booking (the three
ways to buy, timed boarding on the two legs that need it, the web ticket rules, validity, online sales for 2027 from
around early March), the Toyama end (Hokuriku Shinkansen, Toyama Chihou Railway to Tateyama) and the Nagano end
(Ogizawa, Shinano-Omachi, Nagano), the same-day luggage forwarding (no fees), Murodo (temperatures, facilities, rules),
the Kurobe Gorge Railway (full line again since 1 October 2026, with the limits at Keyakidaira) and the Kurobe-Unazuki
Canyon Route (guided tours only), Toyama Station basics (help desks, lockers, the luggage counter, the tram, the airport
bus) and help. An article without its own Pocket Guide (like Fukui, w130): it points to the Kanazawa and Takayama
Station Pocket Guides. Built from the Fukui generator (w130): same template, helpers, TOC tiles, FAQ, related posts and
the one Sources list. Official sources are NAMED in plain text, never linked (D59).

Run from the repo root:  python3 tools/w131_alpine_route_page.py   (right after w130 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (the hub card after the Takayama card, before Hakuba), w75
(Packy, topic "japan", starters "alpine"), w76, w77 (band, kind "central"), w79, w87, w92, w125 (car rental, pick-up
Toyama), w97 and w72 (see CLAUDE.md). A card on /blog (this script, after the Fukui card). Links in: the Kanazawa Station
guide's "Next stop" section (w109, marker ps-alpine-link), the Takayama Station guide's trains to Toyama (w111, marker
ps-alpine-link) and the Hakuba article's "From Kanazawa, Osaka, Nagoya and Matsumoto" section (w112, marker
ps-alpine-link).

Facts: ONLY from docs/research/toyama-sources.md (read 2 Dec 2026 from the Tateyama Kurobe Alpine Route's own site, the
Toyama Tourism Organization, JNTO, Kurobe Gorge Railway, Toyama Prefecture's Canyon Route site, Toyama Chihou Railway,
Toyama Airport, JR East's December 2026 train pages and JR Central's Tourist Pass site), plus the pointers it gives:
docs/research/kanazawa-sources.md (the Kagayaki is all-reserved, what the Japan Rail Pass, the Hokuriku Arch Pass and the
Hokuriku Area Pass cover, 110, 119 and the Japan Visitor Hotline), takayama-sources.md (the Hida trains between Takayama
and Toyama) and hakuba-sources.md (the Kagayaki to Nagano, the Oito Line at Shinano-Omachi, the Japan Rail Pass on
private railways). The note's disagreements and gaps are said, not guessed: the Dentetsu Toyama - Tateyama times (60,
65, 70 and 75 minutes) are all given; the snow wall height is credited to the Toyama Tourism Organization and JNTO,
with a line that the route's site gives none; the 2027 snow wall walk dates, luggage forwarding period, web ticket
products and timetables are "not announced"; the Kurobe Gorge Railway's 2027 season is "not announced"; JR Toyama
Station's own facilities and the walk to Dentetsu-Toyama are not described (JR West's pages were not read); the
"Portram" name is not used. Body copy carries no prices (owner's rule): fares are described in words and the official
pages are named. Partner names never appear in our own words (D47).

Partner blocks (no Klook, no Booking.com, no luggage storage, no transfer box): a tours box with a search for the route
(placement gyg-tateyama-kurobe-alpine-route, cmp ps-tateyama-kurobe-alpine-route) and its "See more" search link after
the booking section; the Shinkansen tickets box copied from the Osaka Station guide (placement
jw-shinkansen-tateyama-kurobe-alpine-route) in the getting-there section: the Hokuriku Shinkansen is a JR East and JR
West line, and the box's own text says the company's tickets cover both (checked below, so the box is dropped loudly
if that wording ever goes); the eSIM tiles copied from the Japan guide (placement airalo-tateyama-kurobe-alpine-route)
before "Plan the trip". The car rental box comes from w125 (pick-up city Toyama, which the widget serves: checked 3 Dec
2026 on widget.discovercars.com/locations/japan/toyama, "Toyama Airport (TOY)", "Toyama Railway Station North" and
"Toyama Ushijimacho"); its lines say that private cars cannot drive the route. SafetyWing from w64.

Hero: a drawn scene of a road between towering snow walls with a small bus, snowy peaks and a blue sky behind
(tools/hero_scene.py, kind "snow-wall"). The blog card image public/images/alpine-route-card-680.webp is drawn here with
Pillow (title, the snow walls, the road and a bus); an existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/tateyama-kurobe-alpine-route.html from the site template plus new body content.
  2. Makes public/images/alpine-route-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Fukui Dinosaur Museum card.
  4. Adds the page to public/sitemap.xml.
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
OSAKA_GUIDE = os.path.join(BLOG, "osaka-station-guide.html")
SLUG = "tateyama-kurobe-alpine-route"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-03"
READ_MIN = 14   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_alpine"   # ?src= on our own links from this page

TITLE = "Tateyama Kurobe Alpine Route 2027: Snow Walls, the Route Step by Step, Booking and Getting There | PackSmart Blog"
H1 = "Tateyama Kurobe Alpine Route 2027: Snow Walls, the Route Step by Step and Booking"
DESC = ("The Tateyama Kurobe Alpine Route in 2027: the Murodo snow walls, every vehicle from Toyama to Nagano, timed "
        "boarding, web tickets, luggage and getting there.")
KEYWORDS = ("Tateyama Kurobe Alpine Route, Alpine Route 2027, snow walls, Yuki-no-Otani, Murodo, Kurobe Dam, Tateyama "
            "Station, Ogizawa, Toyama, Shinano-Omachi, Kurobe Gorge Railway")
CARD_IMG = "alpine-route-card-680.webp"
CARD_TEXT = ("The snow walls at Murodo, every vehicle from Toyama to Ogizawa in order, timed boarding and web tickets for "
             "2027, luggage forwarding, and the Kurobe Gorge Railway.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 2 December 2026; the URLs are in
#      docs/research/toyama-sources.md (and kanazawa-, takayama- and hakuba-sources.md).
CHECKED = "Checked 2 December 2026."
SRC = {
    "alpen": "Tateyama Kurobe Alpine Route (official site): modes of transportation, FAQ, getting here, rules and etiquette, how to enjoy, the 2027 season notice, the winter schedule, the seasons calendar, the snow wall page, the timetable page, fares, same-day tickets, the web ticket guide and the baggage forwarding service (English and Japanese pages)",
    "tto": "Toyama Tourism Organization (visit-toyama-japan.com): the Alpine Route story, Getting to Toyama, Getting around Toyama, its Toyama Station visitor page and the Kurobe Unazuki Canyon Route story, and the Fugan Canal Kansui Park, Toyama Castle Park and first-timers pages",
    "jnto": "Japan National Tourism Organization (JNTO): Toyama",
    "glass": "Toyama Glass Art Museum: visitor information, collection and exhibitions (English and Japanese pages)",
    "kurotetu": "Kurobe Gorge Railway: timetable, route guide, information, access, FAQ, fares and its notices of 2024 to 2026 (the autumn 2026 timetable read from a scanned PDF)",
    "canyon": "Toyama Prefecture Tourism Promotion Bureau: the Kurobe-Unazuki Canyon Route site and its opening notice",
    "chitetsu": "Toyama Chihou Railway: the English FAQ, trams, railways and tickets pages, and the Japanese tram fare and airport bus pages",
    "airport": "Toyama Airport: the access and bus pages (route images read visually)",
    "jre": "JR East: Hokuriku Shinkansen train pages for December 2026",
    "jrc": "JR Central Tourist Pass site: the Alpine-Takayama-Matsumoto Area Tourist Pass",
    "kanazawa": "JR West, the Japan Rail Pass site and the Kanazawa City Tourism Association: the Kagayaki’s all-reserved seats, the passes for the Hokuriku Shinkansen and the emergency numbers (as read for our Kanazawa Station guide, 1 December 2026)",
    "hakuba": "JR East, the Japan Rail Pass site and the Hakuba Valley Promotion Board: the Kagayaki to Nagano, the Oito Line at Shinano-Omachi and the pass on private railways (as read for our Hakuba guide, 1 December 2026)",
    "takayama": "JR Central and JNTO: the Hida trains between Takayama and Toyama (as read for our Takayama Station guide, 1 December 2026)",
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


# ---- the Shinkansen tickets box, as on the Osaka Station guide (copied as w109, w114 and w130 do; its own placement id).
#      Tokyo, Nagano, Toyama and Kanazawa are on the Hokuriku Shinkansen, a JR East and JR West line; the box's own text says
#      the company's tickets cover the JR East and JR West Shinkansen lines (checked below, so the box is dropped loudly if
#      that wording ever goes).
if not os.path.isfile(OSAKA_GUIDE):
    die("Osaka Station guide not found: " + OSAKA_GUIDE)
_og = open(OSAKA_GUIDE, encoding="utf-8").read().split("\n")
_jb = next((l for l in _og if l.lstrip().startswith('<div data-ps-placement="jw-shinkansen-osaka"')), None)
if _jb is None:
    die("Shinkansen tickets box (jw-shinkansen-osaka) not found on the Osaka Station guide")
if _jb.count("<div") != _jb.count("</div>"):
    die("Shinkansen tickets box is not on one line any more (Osaka Station guide changed?)")
JB_LINK = "https://www.japan-bullettrain.com/?via=packsmart"
if _jb.count(JB_LINK) < 2:
    die("Shinkansen tickets box: tracked link not found")
if "JR West" not in _jb or "JR East" not in _jb:
    die("Shinkansen tickets box: its text no longer says it covers the JR East and JR West Shinkansen lines (the Hokuriku Shinkansen's two companies): leave the box out?")
_RN = '<div class="jb-rn"><span class="jb-dot"></span><strong style="color:#0f0f23;font-size:1rem;">%s</strong></div>'
for _o, _n in (('data-ps-placement="jw-shinkansen-osaka"', 'data-ps-placement="jw-shinkansen-%s"' % SLUG),
               (_RN % "Shin-Osaka Station", _RN % "Tokyo Station"),
               (_RN % "Tokyo" + _RN % "Hiroshima", _RN % "Nagano" + _RN % "Toyama"),
               ('Going on by bullet train?', 'Taking the Shinkansen to Toyama or Nagano?'),
               ('Shinkansen to Tokyo, Nagoya, Hiroshima and Hakata leave from Shin-Osaka Station. ',
                'The Hokuriku Shinkansen from Tokyo Station stops at Nagano and Toyama; from Kanazawa, Toyama is about 20 minutes. ')):
    if _jb.count(_o) != 1:
        die("Shinkansen tickets box: text not found once: %r" % _o[:80])
    _jb = _jb.replace(_o, _n)
JB_BOX = _jb.strip()


# ---------------------------------------------------------------- body content
def esc(s):
    return html.escape(s, quote=False)


FAQ = [
    ("When does the Tateyama Kurobe Alpine Route open in 2027?",
     "The route plans to run from 15 April to 30 November 2027 (its notice of 1 December 2026). The 2026 season ended on 30 November 2026, "
     "so there is no service between Tateyama Station and Ogizawa in winter."),
    ("When can I see the snow walls (Yuki-no-Otani)?",
     "The official FAQ says snow wall touring can be enjoyed from mid-April till late June. In 2026 the Yuki-no-Otani Walk ran from 15 April to 25 June, "
     "9:30 to 15:00; the 2027 walk dates were not announced when we checked on 2 December 2026. The highest point of the walls is a 15-minute walk "
     "from the designated entrance at Murodo."),
    ("How high are the snow walls?",
     "The Toyama Tourism Organization says they can reach up to 20 metres, and JNTO also speaks of 20-metre walls. The route's own site, as we read it, "
     "gives no height. The Toyama Tourism Organization adds that the walls get lower towards the end of the season as it warms up."),
    ("How long does the full crossing take?",
     "The official FAQ: Tateyama Station to Ogizawa usually takes 6 to 8 hours, including transfers and sightseeing. From Dentetsu Toyama, the same-day "
     "ticket page gives 7 to 8 hours one way."),
    ("Do I need to book the Alpine Route in advance?",
     "Only two legs need a set boarding time: the Tateyama Cable Car from Tateyama Station and the Kanden Tunnel Electric Bus from Ogizawa. You can buy "
     "a web ticket in advance on the official site, buy through a travel agency, or buy same-day tickets at the stations (not the day before). When web "
     "tickets sell out, same-day tickets stay on sale, but the departure you want may be full. Online sales for 2027 are planned to open around early "
     "March 2027, with details by mid-February."),
    ("Which direction should I go?",
     "The official site recommends a one-way trip. The simplest is to start from the end nearer to where you are coming from: Toyama if you come from "
     "Kanazawa or Takayama, Ogizawa if you come from Nagano or Shinano-Omachi. In November the route itself advises entering from the Ogizawa side, "
     "because the highland bus on the Toyama side may be suspended by snow."),
    ("Can I send my luggage across?",
     "Yes, with the route's same-day baggage forwarding service, between Dentetsu Toyama Station or hotels near Tateyama Station and Shinano-Omachi "
     "Station or the Omachi hot springs. In 2026 it ran from 15 April to 8 November; the 2027 dates were not posted yet. It is cash only and needs "
     "no booking: arrive at the counter 20 to 30 minutes before you leave."),
    ("Does the Japan Rail Pass cover the Alpine Route?",
     "Toyama Chihou Railway says the Japan Rail Pass may not be used on its trains (holders of a JR West Pass get 10% off between Dentetsu-Toyama and "
     "Tateyama), and the Japan Rail Pass site says the fare must be paid on private railways. JR Central's Alpine-Takayama-Matsumoto Area Tourist Pass "
     "includes the Alpine Route between Dentetsu-Toyama and Shinano-Omachi; its 2027 dates were not on its page yet."),
    ("Is the Kurobe Gorge Railway open again?",
     "Yes. After damage from the 2024 Noto Peninsula Earthquake, the full line from Unazuki to Keyakidaira reopened on 1 October 2026, but you cannot "
     "go beyond Keyakidaira Station and its visitor centre, trains to Keyakidaira have a limited number of places and trains no longer stop at Nekomata. "
     "The 2026 season ended on 6 December; the 2027 dates had not been announced when we checked."),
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
    "about": [{"@type": "Place", "name": "Tateyama Kurobe Alpine Route"}, {"@type": "Place", "name": "Murodo"},
              {"@type": "Place", "name": "Kurobe Dam"}, {"@type": "Place", "name": "Toyama"},
              {"@type": "Place", "name": "Kurobe Gorge Railway"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Tateyama Kurobe Alpine Route", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: season, time and booking"),
    ("what", "What the Alpine Route is"),
    ("snow-walls", "The snow walls (Yuki-no-Otani)"),
    ("route", "The route step by step"),
    ("direction", "Which direction to take"),
    ("booking", "Booking and tickets for 2027"),
    ("getting-there", "Getting to the Toyama end"),
    ("nagano-end", "Getting to the Nagano end"),
    ("luggage", "Sending your luggage across"),
    ("murodo", "At Murodo: the cold, facilities and rules"),
    ("kurobe-gorge", "Add-on: the Kurobe Gorge Railway"),
    ("toyama", "Toyama basics: help, lockers, tram, airport bus"),
    ("toyama-city", "Toyama in a few hours"),
    ("help", "Help: altitude, phones, emergencies"),
    ("plan", "Plan the trip"),
    ("save-offline", "The Kanazawa and Takayama Pocket Guides"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "what": "What it is", "snow-walls": "Snow walls", "route": "Route", "direction": "Direction", "booking": "Booking",
    "getting-there": "Toyama end", "nagano-end": "Nagano end", "luggage": "Luggage", "murodo": "Murodo",
    "kurobe-gorge": "Kurobe Gorge", "toyama": "Toyama", "toyama-city": "Toyama city", "help": "Help", "plan": "Plan", "save-offline": "Pocket Guides",
    "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Season, time, booking"),
    ("snow-walls", "&#10052;&#65039;", "Snow walls", "Mid-April to late June"),
    ("route", "&#128673;", "Step by step", "Every vehicle in order"),
    ("booking", "&#127915;", "Booking", "Timed boarding, web tickets"),
    ("getting-there", "&#128644;", "Getting there", "Toyama and Nagano ends"),
    ("luggage", "&#129523;", "Luggage", "Sent across the same day"),
    ("murodo", "&#127777;&#65039;", "At Murodo", "Cold, rules, lockers"),
    ("kurobe-gorge", "&#128643;", "Kurobe Gorge", "Trolley train, reopened"),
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
.ps-warn{background:#FDECEF;border:2px solid #E94560;border-radius:14px;padding:16px 18px;margin:20px 0;line-height:1.55}
.ps-warn strong.h{display:block;font-size:1.12rem;color:#a3243b;margin:0 0 6px}
.ps-warn p{margin:0 0 8px}
.ps-warn p:last-child{margin:0}
</style>"""



QUICK = """<div class="ps-card" id="quick">
<h2>Quick answer: the Alpine Route in 2027</h2>
<ul>
<li><strong>What it is:</strong> a chain of trains, cable cars, buses and a ropeway across the North Japan Alps, between <strong>Tateyama Station</strong> on the Toyama side and <strong>Ogizawa</strong> on the Nagano side. Private cars are not allowed between the two.</li>
<li><strong>Season:</strong> planned from <strong>15 April to 30 November 2027</strong>. It is closed in winter: the 2026 season ended on 30 November.</li>
<li><strong>How long:</strong> Tateyama Station to Ogizawa &ldquo;usually takes <strong>6-8 hours</strong>, including transfers and sightseeing time&rdquo;; from Dentetsu Toyama allow 7 to 8 hours.</li>
<li><strong>Book:</strong> only two legs need a set boarding time: the <strong>Tateyama Cable Car from Tateyama Station</strong> and the <strong>Kanden Tunnel Electric Bus from Ogizawa</strong>. Online sales for 2027 are planned to open <strong>around early March 2027</strong>, with details by mid-February.</li>
<li><strong>Snow walls:</strong> the official FAQ gives &ldquo;mid-April till late June&rdquo;. The 2027 snow wall walk dates are not announced yet.</li>
<li><strong>Way round:</strong> the official site recommends a one-way trip, and a same-day luggage service carries bags between the two ends.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From the Tateyama Kurobe Alpine Route&rsquo;s own site, the Toyama Tourism Organization and JNTO, checked 2 Dec 2026.</p>
</div>"""

INTRO_WHAT = """<h2 id="what">What the Alpine Route is</h2>
<p>The route&rsquo;s own site: &ldquo;Experience various modes of transportation and enjoy the diverse scenery across an elevation change of 2,000 m.&rdquo; The Toyama Tourism Organization says it &ldquo;runs for roughly 90 kilometers eastward through the North Japan Alps&rdquo;, the range dubbed the &ldquo;Roof of Japan&rdquo;, and that &ldquo;the majority of the Alpine Route&rsquo;s sights are on the Toyama side of the border&rdquo;. The area is in a national park.</p>
<ul>
<li><strong>Along the way:</strong> the snow walls at Murodo in spring; Mikurigaike, &ldquo;the largest of the volcanic ponds dotted around Murodo&rdquo; at 2,405 m, &ldquo;typically free of snow and ice between July and October&rdquo;; the Midagahara wetlands, a Ramsar site; the Bijodaira cedars, some &ldquo;over 1,000 years old&rdquo;; and Kurobe Dam, which JNTO calls &ldquo;Japan&rsquo;s tallest dam&rdquo;.</li>
<li><strong>A side trip:</strong> Shomyo Falls, &ldquo;some 350 meters high, is the tallest waterfall in Japan&rdquo; (Toyama Tourism Organization), by the Shomyo Bus from Tateyama Station.</li>
<li><strong>The seasons</strong> (the route&rsquo;s calendar): the whole route opens in mid-April, the summer mountain season opens in early July and the route closes at the end of November. The FAQ gives mid-September to early November as the best time for autumn leaves.</li>
</ul>
""" + sources(["alpen", "tto", "jnto"])

SNOW = """<h2 id="snow-walls">The snow walls (Yuki-no-Otani): when and how high</h2>
<ul>
<li><strong>When:</strong> the official FAQ: &ldquo;Snow wall touring can be enjoyed from mid-April till late June.&rdquo; The Toyama Tourism Organization says the same: the path is &ldquo;typically open to visitors to walk through from mid-April until late June&rdquo;.</li>
<li><strong>2027 dates:</strong> not announced yet. For reference, in 2026 the Yuki-no-Otani Walk ran from <strong>15 April to 25 June 2026</strong>, 9:30 to 15:00, in the walking zone at Murodo; the other 2026 snow events ran from 15 April to 6 May.</li>
<li><strong>Where:</strong> &ldquo;After getting off the bus at Murodo Station, the highest point of the snow wall is a 15 min walk from the designated entrance.&rdquo;</li>
<li><strong>How high:</strong> the Toyama Tourism Organization says the snow banks &ldquo;can reach heights of up to 20 meters&rdquo;, and JNTO speaks of &ldquo;20-meter tall snow walls&rdquo;. The route&rsquo;s own site, as we read it, gives no height. &ldquo;Towards the end of this period the walls diminish in height as the temperature rises&rdquo; (Toyama Tourism Organization).</li>
<li><strong>Crowds:</strong> the FAQ says the full crossing &ldquo;is expected to be particularly busy during the snow wall season and on Japanese holidays&rdquo;, and the same-day ticket page warns that &ldquo;sales of some tickets may be restricted&rdquo; at the opening of the route in early May and in mid-August and early October.</li>
<li><strong>Cold:</strong> Murodo&rsquo;s average high is 6&deg;C in April, 10&deg;C in May and 14&deg;C in June, with lows of &minus;3&deg;C, 3&deg;C and 7&deg;C (see <a href="#murodo">At Murodo</a>).</li>
</ul>
""" + sources(["alpen", "tto", "jnto"])

ROUTE = """<h2 id="route">The route step by step: Toyama to Nagano</h2>
<p>In order from the Toyama side, with the &ldquo;time required&rdquo; the route gives for each leg. These are ride times only: the whole crossing &ldquo;usually takes 6-8 hours, including transfers and sightseeing time&rdquo;. The 2027 timetables are not posted yet.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Leg</th><th>From and to</th><th>Time</th><th>Good to know</th></tr></thead>
<tbody>
<tr><td><strong>1. Toyama Chihou Railway</strong></td><td>Dentetsu Toyama to Tateyama Station</td><td>65 min</td><td>34 km. The official pages differ on this ride (see below).</td></tr>
<tr><td><strong>2. Tateyama Cable Car</strong></td><td>Tateyama Station to Bijodaira</td><td>7 min</td><td>1.3 km, climbing 502 m at an average of 24 degrees. <strong>Set boarding time</strong> when you start here.</td></tr>
<tr><td><strong>3. Tateyama Highland Bus</strong></td><td>Bijodaira to Murodo</td><td>50 min</td><td>23 km. You can get off at Midagahara or Tengudaira; to get back on, reserve at that stop.</td></tr>
<tr><td><strong>4. Tateyama Tunnel Electric Bus</strong></td><td>Murodo to Daikanbo</td><td>10 min</td><td>3.7 km in a tunnel through Mt Tateyama; &ldquo;the highest altitude Electric bus in Japan (2450 m)&rdquo;.</td></tr>
<tr><td><strong>5. Tateyama Ropeway</strong></td><td>Daikanbo to Kurobedaira</td><td>7 min</td><td>1.7 km; &ldquo;the only ropeway in Japan without pylons along its span&rdquo;.</td></tr>
<tr><td><strong>6. Kurobe Cable Car</strong></td><td>Kurobedaira to Kurobeko</td><td>5 min</td><td>0.8 km; &ldquo;the only underground cable car in Japan&rdquo;.</td></tr>
<tr><td><strong>7. Kurobe Dam</strong></td><td>Kurobeko and Kurobe Dam</td><td>On foot</td><td>The fare search lists &ldquo;Kurobeko / Kurobe Dam&rdquo; as one stop. Water sprays from the dam &ldquo;throughout the day from June 26 to October 15&rdquo;.</td></tr>
<tr><td><strong>8. Kanden Tunnel Electric Bus</strong></td><td>Kurobe Dam to Ogizawa</td><td>16 min</td><td>6.1 km, crossing from Toyama into Nagano. <strong>Set boarding time</strong> when you start from Ogizawa.</td></tr>
<tr><td><strong>9a. Local bus</strong></td><td>Ogizawa to Shinano-Omachi</td><td>40 min</td><td>18 km, to the JR Oito Line.</td></tr>
<tr><td><strong>9b. Express bus</strong></td><td>Ogizawa to Nagano</td><td>100 min</td><td>61 km; &ldquo;Nagano Station is connected to the Hokuriku Shinkansen&rdquo;.</td></tr>
</tbody></table></div>
<ul>
<li><strong>Dentetsu Toyama to Tateyama:</strong> the official pages differ. The Alpine Route says 65 minutes; Toyama Chihou Railway &ldquo;about one hour&rdquo;; Toyama Airport&rsquo;s route map about 60 minutes; the Toyama Tourism Organization &ldquo;around 1 hour and 15 minutes&rdquo; on one page and &ldquo;Approx. 1 hr 10 min&rdquo; on another. At Tateyama, Toyama Chihou Railway says: &ldquo;Get off the train and head to the second floor to board the cable car.&rdquo;</li>
<li><strong>Shomyo Falls:</strong> the Shomyo Bus from Tateyama Station takes 15 minutes; &ldquo;the observation deck is approximately 30 mins walk from the bus stop&rdquo;.</li>
<li><strong>Murodo</strong> is the highest point of the route, at 2,450 m.</li>
</ul>
<h3 id="direction">Which direction to take</h3>
<ul>
<li><strong>One way:</strong> &ldquo;To fully enjoy the nature of Tateyama Kurobe, we recommend taking a one-way trip.&rdquo; Tickets are valid for 5 days from the first day of use, so the crossing need not be done in one day.</li>
<li><strong>Which end to start from:</strong> the simplest is the end nearer to where you are coming from. From Kanazawa or Takayama, the Toyama end (Toyama is on the Hokuriku Shinkansen and the Hida line); from Nagano or Shinano-Omachi, the Ogizawa end. Wherever you start, your set boarding time is for the first leg: the cable car from Tateyama Station, or the electric bus from Ogizawa.</li>
<li><strong>Late in the season:</strong> for November the route warns: &ldquo;the Tateyama Highland Bus on the Tateyama (Toyama Prefecture) side may be suspended due to snowfall. Please note that this is highly likely, especially from mid-November onward. When visiting, we recommend entering from the Ogizawa (Nagano Prefecture) side.&rdquo; In 2026 the Murodo lodges closed after the last stays on 24 November, so from 25 November the route could only be used for day trips, and from 4 November the first and last departures changed &ldquo;significantly&rdquo;.</li>
<li><strong>Places to stay before or after</strong> (the FAQ): Toyama City, around Tateyama Station, Matsumoto City, Omachi City, the Omachi hot springs and Nagano City.</li>
</ul>
""" + sources(["alpen", "chitetsu", "tto", "airport"])

BOOKING = """<h2 id="booking">Booking and tickets for 2027</h2>
<ul>
<li><strong>When:</strong> the route&rsquo;s notice of 1 December 2026: &ldquo;Online ticket bookings for the 2027 season are scheduled to open around early March 2027. Details regarding the offerings and the schedule will be announced on our official website and the online ticketing portal by mid-February.&rdquo; The 2027 web ticket products are not announced yet. Groups of 15 or more book through a separate group channel.</li>
<li><strong>Three ways to buy</strong> (the FAQ): a web ticket in advance on the official site (you collect it from a ticket machine before boarding); a ticket from a travel agency, which you exchange on the day, when you also reserve your departure time; or a same-day ticket at an Alpine Route station. &ldquo;Tickets cannot be purchased the day before travel.&rdquo;</li>
<li><strong>Timed boarding:</strong> &ldquo;Only the Tateyama Cable Car departing Tateyama Station, and the Kanden Tunnel Electric Bus departing Ogizawa, require a designated boarding time.&rdquo; For the other legs, check the timetable and go to the boarding gate.</li>
<li><strong>Sold out online?</strong> &ldquo;Even when web tickets are sold out, same day tickets will remain available, but your desired departure time may be fully booked.&rdquo;</li>
<li><strong>Validity:</strong> &ldquo;Your ticket is valid for 5 days from the first day of use, for both one-way &amp; round-trip travel.&rdquo;</li>
</ul>
<h3>Web tickets: the rules</h3>
<ul>
<li><strong>An account:</strong> you register as a member with an email address.</li>
<li><strong>Cards:</strong> credit cards only (Visa, Mastercard, JCB, American Express and Diners Club). Debit cards and prepaid or top-up cards cannot be used.</li>
<li><strong>The time you book</strong> is your departure from Tateyama Station on the Toyama side, or from Ogizawa on the Nagano side.</li>
<li><strong>Collecting the ticket:</strong> at the ticket machines at Ogizawa, Tateyama or Dentetsu Toyama, from noon the day before. In busy periods, arrive at your departure station 30 minutes early and finish collecting the ticket 15 minutes before your boarding time.</li>
</ul>
<h3>On the day: windows, cards and passes</h3>
<ul>
<li><strong>Ticket windows:</strong> &ldquo;At Tateyama Station it opens 20 min before the first departure time, and at Ogizawa Station it is 40 min in advance.&rdquo; At Dentetsu Toyama the window &ldquo;usually opens at 7:30 but may open as early as 5:00 on certain days&rdquo;; the same-day ticket page gives 7:30 to 11:00 there, closed after the November winter schedule starts.</li>
<li><strong>Paying:</strong> same-day tickets by &ldquo;Cash or credit cards&rdquo;. Through tickets from Dentetsu Toyama are sold at the Alpine Route sales counter next to Dentetsu-Toyama Station (&ldquo;Only same-day tickets may be purchased&rdquo;), and web tickets can be printed at the ticket machine there.</li>
<li><strong>Children:</strong> &ldquo;Adult: 12 years old and above／Child: 6 to 11 years old／Infant: under 6 years old (no fare)&rdquo;.</li>
<li><strong>Prices:</strong> we give none because they change: the route&rsquo;s fare page itself says its fares may change. Use the route&rsquo;s official fare and same-day ticket pages.</li>
<li><strong>Japan Rail Pass:</strong> Toyama Chihou Railway says the Japan Rail Pass &ldquo;may not be used&rdquo; on its trains, and &ldquo;those with a JR West Pass will receive a 10% discount for travel between Dentetsu-Toyama and Tateyama&rdquo;. The Japan Rail Pass site says that on a private railway &ldquo;the fare and fee for the section used must be paid&rdquo;.</li>
<li><strong>A JR pass that includes the route:</strong> JR Central&rsquo;s Alpine-Takayama-Matsumoto Area Tourist Pass (5 consecutive days) covers JR trains from Nagoya to Toyama by the Takayama line and from Shinano-Omachi to Nagoya, plus the Alpine Route &ldquo;between Dentetsu-Toyama and Shinano-Omachi&rdquo;. With it you collect a &ldquo;boarding pass&rdquo; at the counter at Tateyama or Ogizawa. Its 2026 use period was 15 April to 10 November 2026; the 2027 dates were not on its page yet.</li>
</ul>
""" + sources(["alpen", "chitetsu", "jrc", "hakuba"])

GETTING = """<h2 id="getting-there">Getting to the Toyama end</h2>
<h3>To Toyama by the Hokuriku Shinkansen</h3>
<ul>
<li><strong>From Tokyo:</strong> &ldquo;Approx. 2 hr 10 min&rdquo; (Toyama Tourism Organization); JNTO says about 2 hours. In JR East&rsquo;s December 2026 timetable the first Kagayaki leaves Tokyo at 6:16 and reaches Toyama at 8:23; the Hakutaka at 6:28 arrives at 9:08 with more stops; the last Kagayaki leaves Tokyo at 21:04 and reaches Toyama at 23:10. Kagayaki trains are all reserved; Hakutaka trains have non-reserved cars.</li>
<li><strong>From Kanazawa:</strong> about 20 minutes. The first Kagayaki of the day from Kanazawa leaves at 6:02 and calls at Toyama at 6:21 on its way to Tokyo.</li>
<li><strong>From Kyoto and Osaka:</strong> the Thunderbird to Tsuruga (55 minutes from Kyoto), then the Hokuriku Shinkansen to Toyama, which the Toyama Tourism Organization gives as &ldquo;Approx. 1 hour 20 min&rdquo; from Kyoto and &ldquo;Approx. 1 hr 15 min&rdquo; from Osaka on the same page.</li>
<li><strong>Passes:</strong> the Japan Rail Pass covers the Hokuriku Shinkansen (Gran Class costs extra), and the Hokuriku Arch Pass gives reserved seats on it between Tsuruga and Tokyo. The Hokuriku Area Pass gives non-reserved seats only, so not on the all-reserved Kagayaki.</li>
</ul>
""" + sources(["tto", "jnto", "jre", "kanazawa"]) + "\n" + "__JB_BOX__" + """
<h3>From Takayama by the Hida line, and by air</h3>
<ul>
<li><strong>From Takayama:</strong> &ldquo;Approx. 1 hr 40 min&rdquo; by the JR Hida line (Toyama Tourism Organization); JNTO says &ldquo;around 1 hour 30 minutes&rdquo;. The Hida trains that go through to Toyama leave Takayama at 11:03, 13:17, 15:17 and 17:18 (the timetable read for our <a href="/blog/takayama-station-guide?src=__SRCQ__">Takayama Station guide</a>).</li>
<li><strong>By air:</strong> about 1 hour from Haneda to Toyama Airport, then the bus to Toyama Station (see <a href="#toyama">Toyama basics</a>). Toyama Airport&rsquo;s route map gives about 20 minutes by bus to the station and about 60 minutes on to Tateyama by train.</li>
</ul>
<h3>Toyama Chihou Railway to Tateyama</h3>
<ul>
<li><strong>Where:</strong> its trains leave from <strong>Dentetsu-Toyama Station</strong> (電鉄富山駅), the railway&rsquo;s terminal at Toyama, with coin lockers and Wi-Fi. The Alpine Route ticket counter is next to it. The pages we could read do not describe the walk from the JR station.</li>
<li><strong>The ride:</strong> about an hour to Tateyama (the official times differ, see <a href="#route">the route table</a>). On a limited express you need a limited express ticket on top of the basic fare.</li>
<li><strong>Cash:</strong> &ldquo;All standard tickets and special base fare tickets (reduced-fare tickets) must be paid for in cash.&rdquo;</li>
<li><strong>Toilets:</strong> none on the trains, except on the Alps Express and Canyon Express scenic trains.</li>
<li><strong>By car:</strong> &ldquo;Since private vehicles are not permitted between Tateyama Station and Ogizawa, visitors traveling through the route are encouraged to use the vehicle transfer service.&rdquo;</li>
</ul>
""" + sources(["tto", "jnto", "takayama", "airport", "chitetsu", "alpen"]) + """
<h3 id="nagano-end">Getting to the Nagano end: Ogizawa</h3>
<ul>
<li><strong>From Shinano-Omachi</strong> (JR Oito Line): a local bus to Ogizawa, 40 minutes. From Matsumoto, most Oito Line trains end at Shinano-Omachi.</li>
<li><strong>From Nagano</strong> (Hokuriku Shinkansen): the express bus to Ogizawa, 100 minutes. In JR East&rsquo;s December 2026 timetable the first Kagayaki leaves Tokyo at 6:16 and reaches Nagano at 7:36; from Kanazawa, a Kagayaki to Nagano takes about 1 hour 5 minutes.</li>
<li><strong>At Ogizawa:</strong> the ticket window opens 40 minutes before the first departure, and the station has coin lockers and lifts.</li>
<li><strong>Going on to Hakuba?</strong> Hakuba is further up the JR Oito Line from Shinano-Omachi. Our <a href="/blog/hakuba?src=__SRCQ__">Hakuba guide</a> has the trains and buses there (written for the ski season, when the Alpine Route is closed).</li>
</ul>
""" + sources(["alpen", "jre", "hakuba"])

LUGGAGE = """<h2 id="luggage">Sending your luggage across (same day)</h2>
<p>The route&rsquo;s own service: &ldquo;Enjoy sightseeing along the Alpine Route without the burden of carrying your luggage by using our same-day baggage forwarding service.&rdquo; It is run by Tateyama Kurobe Service Co., Ltd. (Alpine Porter Service).</p>
<ul>
<li><strong>When:</strong> in 2026 it ran from 15 April to 8 November 2026. The 2027 dates are not posted yet.</li>
<li><strong>Where:</strong> between Dentetsu Toyama Station or hotels near Tateyama Station and Shinano-Omachi Station or the Omachi hot springs; also between Dentetsu Toyama and hotels near Tateyama Station, and between Shinano-Omachi Station and the Omachi hot springs. &ldquo;Services are not available on routes other than those listed above.&rdquo;</li>
<li><strong>Paying:</strong> a fee per item, &ldquo;Cash only&rdquo;. See the route&rsquo;s baggage page for the fees.</li>
<li><strong>No booking:</strong> &ldquo;Reservations are not required, but please arrive at the reception counter 20&ndash;30 minutes before departure.&rdquo;</li>
<li><strong>Times in 2026:</strong> at Dentetsu Toyama Station, bags were taken from 5:00 to 10:00 and collected from 15:30 to 18:00; at Shinano-Omachi Station, taken from 7:40 to 10:30 and collected from 15:00 to 17:45; at the listed hotels, hand them in by 8:30 and collect them after 16:30. Toyama Chihou Railway says the service is available from the Dentetsu-Toyama ticket gate from the first train until 10:00.</li>
<li><strong>Collecting:</strong> the same day or the next day.</li>
<li><strong>Not accepted:</strong> &ldquo;Cash, valuables, and baggage that may be damaged&rdquo;.</li>
</ul>
""" + sources(["alpen", "chitetsu"])

MURODO = """<h2 id="murodo">At Murodo: the cold, what to wear, facilities and rules</h2>
<p>&ldquo;At the highest point on the Alpine Route (Murodo 2,450 m), temperatures are about 15&#8451; (60&#8457;) lower than at sea level.&rdquo; The route&rsquo;s seasons page adds that the weather changes suddenly. Average highs and lows at Murodo, from the FAQ:</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Month</th><th>Average high</th><th>Average low</th></tr></thead>
<tbody>
<tr><td><strong>April</strong></td><td>6&deg;C</td><td>&minus;3&deg;C</td></tr>
<tr><td><strong>May</strong></td><td>10&deg;C</td><td>3&deg;C</td></tr>
<tr><td><strong>June</strong></td><td>14&deg;C</td><td>7&deg;C</td></tr>
<tr><td><strong>July</strong></td><td>16&deg;C</td><td>11&deg;C</td></tr>
<tr><td><strong>August</strong></td><td>18&deg;C</td><td>12&deg;C</td></tr>
<tr><td><strong>September</strong></td><td>15&deg;C</td><td>9&deg;C</td></tr>
<tr><td><strong>October</strong></td><td>10&deg;C</td><td>3&deg;C</td></tr>
<tr><td><strong>November</strong></td><td>2&deg;C</td><td>&minus;5&deg;C</td></tr>
</tbody></table></div>
<ul>
<li><strong>What to wear:</strong> the official pages give these temperatures, not a packing list. Plan layers for the month you go, a few degrees around freezing in spring and late autumn; our <a href="/blog/japan-travel-packing-guide?src=__SRCQ__">Japan packing guide</a> has the basics.</li>
<li><strong>Coin lockers</strong> at Tateyama, Bijodaira, Midagahara, Murodo, Kurobe Dam and Ogizawa stations.</li>
<li><strong>Water</strong> at Tateyama, Murodo, Kurobedaira and Kurobe Dam stations.</li>
<li><strong>Lifts</strong> &ldquo;are only in operation at Ogizawa Station and Tateyama Nature Conservation Center (Murodo)&rdquo;. &ldquo;When boarding with a wheelchair, assistance from a companion or staff member will be required.&rdquo;</li>
<li><strong>Mikurigaike pond:</strong> &ldquo;Go up the stairs at Murodo Station and turn left from the rooftop. You will reach the photo spot in about 15 min.&rdquo;</li>
<li><strong>The rules:</strong> &ldquo;Please walk only on designated paths.&rdquo; &ldquo;Please do not collect plants.&rdquo; &ldquo;Please take all your litter with you.&rdquo; &ldquo;Please do not bring any pets.&rdquo; &ldquo;Please do not use unmanned aerial vehicles (drones).&rdquo;</li>
<li><strong>Altitude:</strong> &ldquo;some visitors may experience symptoms such as headaches or ringing in the ears. If you begin to feel unwell, please inform a staff member.&rdquo;</li>
</ul>
""" + sources(["alpen"])

KUROBE = """<h2 id="kurobe-gorge">Add-on: the Kurobe Gorge Railway</h2>
<p>A separate trip, not part of the Alpine Route: a small trolley train up the Kurobe Gorge from Unazuki. In the railway&rsquo;s words, its &ldquo;open carriage with its four-person bench seat is a great way to see the Kurobe Gorge&rdquo;; the relax cars have windows and are heated in cold weather, for an extra ticket. The stations are Unazuki, Kuronagi, Kanetsuri and Keyakidaira.</p>
<ul>
<li><strong>Reopened after the earthquake:</strong> rockfall in the 2024 Noto Peninsula Earthquake damaged the bridge at Kanetsuri, and in 2024 the trains ran only from Unazuki to Nekomata. In 2026 they ran to Nekomata from 20 April to 30 September, and from the first train on <strong>1 October 2026</strong> the full line from Unazuki to Keyakidaira reopened.</li>
<li><strong>Still limited:</strong> recovery work goes on, so you cannot go beyond Keyakidaira Station and the Keyakidaira Visitor Center (you can see part of the station square, the view from the roof and the visitor centre). Trains to Keyakidaira have a limited number of places, and since 1 October trains no longer stop at Nekomata. Allow at least 20 minutes at Kanetsuri or Keyakidaira, even if you come straight back.</li>
<li><strong>2027:</strong> the season dates are not announced yet (the 2026 season ended on 6 December 2026 with a short shuttle to Sasadaira). Seats can be booked from three months ahead until 15:00 the day before; bookings for April to June open on 1 April. Same-day tickets are sold at Unazuki from 7:40.</li>
<li><strong>Times, for an idea:</strong> in autumn 2026 the first train left Unazuki at 8:17 and reached Keyakidaira at 9:33; the last left at 14:56 and arrived at 16:18. The 2027 timetable may differ.</li>
<li><strong>On board:</strong> &ldquo;There are no toilet facilities on the train&rdquo;. Coin lockers at Unazuki and Keyakidaira (up to 80 &times; 35 &times; 48 cm); bigger bags can be left at Unazuki, Kanetsuri or Keyakidaira stations for a fee.</li>
<li><strong>Getting there:</strong> Toyama Chihou Railway says &ldquo;about 90 minutes to Unazuki-Onsen Station and a 10 minute walk after that&rdquo;; the gorge railway asks you to allow at least 20 minutes for that change. Or take the Hokuriku Shinkansen to Kurobe-Unazukionsen (about 35 minutes from Kanazawa) and change to Toyama Chihou Railway at Shin-Kurobe.</li>
<li><strong>Autumn colours</strong> usually from mid-October to mid-November.</li>
</ul>
<h3>The Kurobe-Unazuki Canyon Route: guided tours only</h3>
<ul>
<li><strong>What it is:</strong> &ldquo;A route connecting the Kurobe Dam and Keyakidaira in the Kurobe Gorge&rdquo;, built for the Kurobe River power stations: a 200 m vertical shaft lift, the High Temperature Tunnel (&ldquo;even now the temperature of the rock is some 40&deg;C&rdquo;), Sennindani and a funicular of about 20 minutes.</li>
<li><strong>Opened late:</strong> tours began on 2 October 2026; the opening had been postponed because the earthquake kept the gorge railway from fully reopening. The packages were sold through travel agencies in Japan.</li>
<li><strong>How to go:</strong> the Toyama Tourism Organization: &ldquo;Visitors must join a guided package tour booked in advance, and walk-in participation is not possible.&rdquo; Travellers must generally be at least 11 years old, and luggage is limited to &ldquo;roughly one backpack&rdquo;.</li>
<li><strong>2027:</strong> &ldquo;the start date for the 2027 season has not yet been announced. More full-scale operations for international visitors are expected to begin from 2028.&rdquo;</li>
</ul>
""" + sources(["kurotetu", "chitetsu", "tto", "canyon"])

TOYAMA = """<h2 id="toyama">Toyama basics: help desks, lockers, tram and airport bus</h2>
<ul>
<li><strong>Help desks at Toyama Station:</strong> one on the 1st floor of Toyama Station Clart&eacute;, sightseeing help 9:00 to 20:00 and ticket sales 9:00 to 16:00, open all year (ticket sales closed at New Year), in Japanese, Chinese, English and Korean; the other on the south&ndash;north free passage side, &ldquo;just outside the JR ticket gates&rdquo;, 8:00 to 20:00, open all year, with German as well.</li>
<li><strong>Coin lockers:</strong> just outside the ticket gates along the passage towards Toyamarch&eacute; and Noren Yokocho, small to large, cash or IC cards such as Suica and ICOCA, 4:30 to 1:30 the next day. Cash-only lockers near the Toyamarch&eacute; entrance (same hours) and, open 24 hours, near the drop-off and pick-up area past the tram platform.</li>
<li><strong>Luggage counter</strong> (staffed) in Toyamarch&eacute;: 9:00 to 20:30, until 20:00 from December to February.</li>
<li><strong>Money and Wi-Fi:</strong> two foreign currency exchange machines, one at the Clart&eacute; help desk and one outside Noren Yokocho. &ldquo;Free Wi-Fi is available at Toyama Station.&rdquo; Bike share has around 30 stations in the city; one-day passes are sold for cash at the Clart&eacute; desk.</li>
<li><strong>The tram</strong> (&ldquo;Shiden&rdquo;) links the south and north sides of Toyama Station, the city centre and Iwasehama Beach. One flat fare, in cash or with a nationwide transport IC card. Get on by the middle or rear door, press the button to stop, and pay as you leave by the front door. &ldquo;Please note that fare boxes cannot produce change&rdquo;, and 10,000, 5,000 and 2,000 notes are not accepted.</li>
<li><strong>Airport bus:</strong> Toyama Airport now calls itself &ldquo;Toyama-Takayama Sushi Airport&rdquo;. Buses run between the airport and Toyama Station (Toyama-ekimae), about 20 minutes (the airport) or about 30 (the Toyama Tourism Organization). From the airport the direct bus leaves about 10 minutes after a flight arrives; to the airport it leaves from stop 6 in front of Toyama Station, timed to the flights. Seats only, so you may not get on if it is full. No notes of 2,000 or more on the bus or at the airport ticket machine; contactless credit cards work on the direct bus, touched as you get off. Timetables for 25 October 2026 to 27 March 2027 are on the operator&rsquo;s page (we could not read them). Toyama Chihou Railway: <a href="tel:+81764323456">076-432-3456</a> (weekdays 8:30 to 17:30).</li>
<li><strong>Winter:</strong> JNTO: &ldquo;Winter is severe in Toyama with Siberian winds and blankets of snow.&rdquo; The Alpine Route is closed until its planned opening on 15 April 2027.</li>
</ul>
""" + sources(["tto", "chitetsu", "airport", "jnto"])

CITY = """<h2 id="toyama-city">Toyama in a few hours</h2>
<p>If you start or end the route in Toyama, three sights are within a short walk or tram ride of the station, and the city sits on a bay known for its seafood.</p>
<ul>
<li><strong>Toyama Glass Art Museum:</strong> the Glass Art Garden on the 6th floor has installations &ldquo;by the great master of contemporary glass art, Dale Chihuly&rdquo;. Open 9:30 to 18:00 (last admission 30 minutes before); closed on the first and third Wednesdays and at New Year. From Toyama Station, the City Loop Line tram to Grand Plaza Mae, then 2 minutes on foot.</li>
<li><strong>Fugan Canal Kansui Park:</strong> &ldquo;a romantic park overlooking a picturesque canal&rdquo;, about 9 minutes on foot from the station&rsquo;s North Exit. The towers of the Tenmon-kyo Bridge &ldquo;offer sweeping views of the park and the Tateyama mountains&rdquo; (open 9:00 to 21:30), and the bridge and fountain are lit up in the evening.</li>
<li><strong>Toyama Castle Park:</strong> on the site of a castle &ldquo;constructed in 1543&rdquo;, with a reconstructed keep that houses a museum, a Japanese garden and cherry blossoms over the moat in spring. Entry to the park costs nothing; a tourist information centre inside lets visitors try on samurai armour. About 10 minutes on foot from the station.</li>
<li><strong>Toyama Bay seafood:</strong> the Toyama Tourism Organization says the bay &ldquo;is one of the country&rsquo;s best places at which to enjoy fresh fish and seafood, and the glass shrimp, crab, and yellowtail caught here are especially prized.&rdquo;</li>
</ul>
""" + sources(["glass", "tto"])

HELP = """<h2 id="help">Help: altitude, phones and emergencies</h2>
<ul>
<li><strong>On the route:</strong> if you feel unwell at altitude, &ldquo;please inform a staff member&rdquo;. The 2027 timetables, snow wall dates and web ticket products will be on the route&rsquo;s official site.</li>
<li><strong>In Toyama:</strong> the two help desks at Toyama Station (above) speak English.</li>
<li><strong>Emergency:</strong> <a href="tel:119">119</a> for an ambulance or fire, <a href="tel:110">110</a> for the police. The <strong>Japan Visitor Hotline</strong>, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day, 7 days a week, in case of an accident or emergency.</li>
</ul>
""" + sources(["alpen", "tto", "kanazawa"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Toyama is about 20 minutes from Kanazawa by Shinkansen: our <a href="/blog/kanazawa-station-guide?src=__SRCQ__">Kanazawa Station guide</a> has the exits, the Shinkansen tracks, the lockers and the trains to Tokyo, Kyoto and Osaka. From Takayama, the Hida line runs to Toyama: our <a href="/blog/takayama-station-guide?src=__SRCQ__">Takayama Station guide</a> has the trains. At the Nagano end, our <a href="/blog/hakuba?src=__SRCQ__">Hakuba guide</a> covers the valley up the Oito Line. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Kanazawa and Takayama Station Pocket Guides: no app, works offline</h3>
<p>Coming from Kanazawa or Takayama? The exits, lockers, cash, the trains and the buses for each station are on one page that works with no signal. Add the one you need to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/kanazawa-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Kanazawa Station Pocket Guide</a> <a class="ps-btn2" href="/takayama-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Takayama Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 2 December 2026 against the Tateyama Kurobe Alpine Route&rsquo;s own site, the Toyama Tourism Organization, JNTO, Kurobe Gorge Railway, Toyama Prefecture&rsquo;s Canyon Route site, Toyama Chihou Railway, Toyama Airport, JR East&rsquo;s December 2026 Shinkansen pages and JR Central&rsquo;s Tourist Pass site, with the rail passes, the Hida trains and the Oito Line as checked for our Kanazawa, Takayama and Hakuba guides. Where the official sources differ (the train time from Dentetsu Toyama to Tateyama, the bus time from the airport) we give each. Where an official page did not tell us something (the 2027 snow wall dates, timetables, web ticket products and luggage service dates, the Kurobe Gorge Railway&rsquo;s 2027 season, JR Toyama Station&rsquo;s own facilities and the walk to Dentetsu-Toyama, the airport bus times) we say so instead of guessing. The snow wall height comes from the Toyama Tourism Organization and JNTO, as the route&rsquo;s own site gives none. We give no prices: they change, and the official pages show them. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>3 Dec 2026:</strong> first version: the 2027 season, the snow walls, every vehicle in order, booking, both ends, luggage forwarding, Murodo, the Kurobe Gorge Railway and the Canyon Route, Toyama basics and help.</li>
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
    + _card("Kanazawa Station Guide 2026", "Which exit, the Loop Bus, lockers, Kenrokuen and the trains to Tokyo, Kyoto and Osaka.", "/blog/kanazawa-station-guide", "Station Guide")
    + _card("Takayama Station Guide 2026", "The old town, the morning markets, the Hida trains to Toyama and the bus to Shirakawa-go.", "/blog/takayama-station-guide", "Station Guide")
    + _card("Hakuba in Winter 2026/27", "The ski valley in the Northern Alps: the Shinkansen and bus from Tokyo, the shuttle buses and the lift pass.", "/blog/hakuba", "Destination Guide")
    + '    </div>\n</div>')


# ---- tours box: a search for the route (partner D7IXONS, its own cmp so clicks can be told apart), copied from w130.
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


GYG_Q = "tateyama kurobe alpine route"
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Tours of the Tateyama Kurobe Alpine Route")
           .replace("__BLURB__", "Tours that take in the Alpine Route, as listed by our partner. Check the dates (the route runs from mid-April to November), what is included, whether the timed boarding is arranged for you, and the meeting point before you book.")
           .replace("__MORE__", "See more tours for the Tateyama Kurobe Alpine Route")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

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
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published December 3, 2026 · Last updated December 2026 · Facts checked 2 Dec 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    WARN_CSS,
    '<p>The Tateyama Kurobe Alpine Route crosses the North Japan Alps between Toyama and Nagano by train, cable car, bus and ropeway, and in spring '
    'it runs between walls of snow. It is closed in winter and plans to reopen on 15 April 2027. This guide puts the official answers in one place: '
    'when to see the snow walls, every vehicle in order with its time, which legs need a booked time and how the web tickets work, how to reach '
    'either end, how to send your luggage across, what to expect at Murodo, the reopened Kurobe Gorge Railway nearby and the basics at Toyama Station, '
    'with a clear note where the 2027 details are not out yet.</p>',
    toc_html,
    QUICK,
    INTRO_WHAT,
    SNOW,
    ROUTE,
    BOOKING,
    GYG_BOX,
    GETTING.replace("__JB_BOX__", JB_BOX).replace("__SRCQ__", SRCQ),
    LUGGAGE,
    MURODO.replace("__SRCQ__", SRCQ),
    KUROBE,
    TOYAMA,
    CITY,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>More in Central Japan?</strong> Our <a href="/blog/shirakawa-go">Shirakawa-go guide</a> has the buses to the thatched village, '
    'and our <a href="/blog/japan-etiquette">Japanese etiquette guide</a> covers temples, onsen and trains.\n</div>',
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
           'read on 2 December 2026. Season dates, timetables, ticket rules and services change, so check them for your date.</p>\n'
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "snow-wall", 3 Dec 2026)
    __import__("hero_scene").scene("snow-wall"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Destination Guide • Japan · Published 3 Dec 2026 · __READ__ min read</div>',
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
for _bad in ("Fuji-Q", "Kawaguchiko", "Gotemba", "Kumamoto", "Dazaifu", "Busta", "Lawson", "tokyo-pocket", "shinjuku-pocket",
             "Fukui", "Eiheiji", "Tojinbo", "Katsuyama", "dinosaur", "Portram"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis, re.I):
        die("leftover or unwanted text in the Alpine Route article: %r" % _bad)
# no prices in our own words (owner's rule): no yen figures in the visible text (the partner widgets render their own)
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text)
if _yen:
    die("a price in the body copy: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the note's gaps and disagreements (toyama-sources.md): said, not guessed
for _need in ("The 2027 snow wall walk dates are not announced yet", "gives no height", "the official pages differ",
              "The 2027 dates are not posted yet", "The 2027 timetables are not posted yet", "the season dates are not announced yet",
              "do not describe the walk from the JR station", "we could not read them", "Approx. 1 hr 10 min", "has not yet been announced",
              "15 April to 30 November 2027", "around early March 2027"):
    if _need not in _text:
        die("missing on the page: %r" % _need)
# the snow wall height is never given as the route's own figure
if re.search(r"(route|official site)[^.]{0,80}\b20 ?(m|metres|meters)\b", _text, re.I):
    die("the 20 m snow wall height is credited to the route's own site; the notes give it from the Toyama Tourism Organization and JNTO")
# the Pocket Guide wording (CLAUDE.md): never "app" for the guide, never "Install" or "free" for it
for _w in ("Install", "the app", "free Pocket Guide", "Pocket Guide app"):
    if _w in _text:
        die("Pocket Guide wording: %r" % _w)
# quiet tone: no exclamation marks or hype words in our visible text
_plain = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", _vis.replace(share, ""))))   # the share row's own JS says "Copied!"
if "!" in _plain:
    die("exclamation mark in the visible text: %r" % _plain[max(0, _plain.index("!") - 60):_plain.index("!") + 5])
for _w in ("must-see", "must see", "hidden gem", "stunning", "breathtaking", "amazing", "unmissable", "bucket list"):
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
for _pid in ("gyg-" + SLUG, "airalo-" + SLUG, "jw-shinkansen-" + SLUG):
    if len(re.findall(r'<(?:div|p)\b[^>]* data-ps-placement="%s"' % re.escape(_pid), page)) != 1:
        die("placement %s not on the page exactly once" % _pid)
for _no in ("klook", "radicalstorage", "welcomepickups", "booking.com", "kiwitaxi"):
    if _no in BODY.lower():
        die("a block this page should not have: " + _no)
for _p in ("kanazawa-pocket.html", "takayama-pocket.html", "japan.html", "japan-budget.html", "blog/kanazawa-station-guide.html",
           "blog/shirakawa-go.html", "blog/takayama-station-guide.html", "blog/japan-etiquette.html", "blog/hakuba.html",
           "blog/japan-travel-packing-guide.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/fukui-dinosaur-museum" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Fukui Dinosaur Museum card (anchor for the new card) was not found: run w130 first")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Tateyama Kurobe Alpine Route: title card with a road between tall snow walls and a bus" width="680" height="340" loading="lazy">\n'
            '            <div class="blog-card-body">\n'
            '                <span class="tag">Destination Guide</span>\n'
            '                <h2>%s</h2>\n'
            '                <p>%s</p>\n'
            '                <span class="meta">December 3, 2026 &middot; %d min read</span>\n'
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
    """A dark title card in the style of the other route cards: the name, and a road running between two tall snow
    walls with a small bus, snowy peaks behind."""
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
    c0, c1 = (15, 15, 35), (52, 78, 150)
    for y in range(H * S):
        for x in range(W * S):
            t_ = min(1.0, max(0.0, (x / (W * S)) * 0.5 + (y / (H * S)) * 0.5))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t_) for i in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    d.text((40 * S, 66 * S), "Tateyama Kurobe", font=ImageFont.truetype(fb, 34 * S), fill=(255, 255, 255))
    d.text((40 * S, 112 * S), "Alpine Route", font=ImageFont.truetype(fb, 34 * S), fill=(255, 255, 255))
    d.text((42 * S, 166 * S), "2027: snow walls", font=ImageFont.truetype(fb, 22 * S), fill=(220, 226, 246))
    d.text((42 * S, 206 * S), "Route, booking, getting there", font=ImageFont.truetype(fr, 17 * S), fill=(201, 209, 240))

    def P(pts, c):
        d.polygon([(x * S, y * S) for x, y in pts], fill=c)
    P(((400, 150), (450, 100), (490, 124), (540, 80), (590, 118), (640, 90), (680, 112), (680, 190), (400, 190)), (125, 140, 192))   # peaks
    for x, y in ((450, 100), (540, 80), (640, 90)):
        P(((x - 14, y + 14), (x, y), (x + 14, y + 14)), (244, 247, 253))                       # snow on the peaks
    P(((400, 110), (530, 196), (530, 206), (470, 340), (400, 340)), (232, 238, 250))           # left snow wall
    P(((680, 110), (552, 196), (552, 206), (612, 340), (680, 340)), (205, 214, 236))           # right snow wall
    P(((470, 340), (530, 206), (552, 206), (612, 340)), (63, 70, 104))                         # the road
    for k in range(1, 6):
        yl = 110 + k * 36
        d.line(((400 * S, yl * S), (530 * S, (196 + k * 1.6) * S)), fill=(185, 198, 228), width=2 * S)
        d.line(((680 * S, yl * S), (552 * S, (196 + k * 1.6) * S)), fill=(169, 182, 216), width=2 * S)
    d.rounded_rectangle((526 * S, 214 * S, 556 * S, 238 * S), radius=4 * S, fill=(0, 201, 167))   # the bus
    d.rectangle((529 * S, 217 * S, 553 * S, 225 * S), fill=(205, 238, 229))
    for x in (531, 551):
        d.ellipse(((x - 2) * S, 231 * S, (x + 2) * S, 235 * S), fill=(255, 246, 200))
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
