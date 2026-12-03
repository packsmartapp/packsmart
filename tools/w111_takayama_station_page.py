#!/usr/bin/env python3
"""
w111: new page /blog/takayama-station-guide + offline /takayama-pocket (1 Dec 2026). Takayama Station (JR Central, the
Limited Express Hida from Nagoya) and the Takayama Nohi Bus Center beside it, the start of the buses to Shirakawa-go,
Kanazawa and Tokyo. The station's two exits (East Exit = Norikura-guchi, West Exit = Hakusan-guchi, joined by a 24-hour
skybridge), the ticket office and the reserved-seat machine, step-free access, tracks; tourist information, coin lockers,
left luggage and hands-free delivery, money exchange machines (no ATM is confirmed near the station, so the page says
where to ask), Wi-Fi, toilets and lost property; getting there (the Hida from Nagoya with its New Year all-reserved
period, Toyama, the one Hida pair to and from Osaka, highway buses from Tokyo, Matsumoto, Nagoya, Kyoto and Osaka, the
Japan Rail Pass and the Takayama-Hokuriku Area Tourist Pass); the buses to Shirakawa-go and Kanazawa on the timetable in
force from 1 December 2026; getting around (walking times, the Machinami, Takumi and Sarubobo buses, the passes,
taxis); the old town and its rules; the morning markets; Takayama Jinya; the festival and the Festival Floats
Exhibition Hall; Hida no Sato with the 2026/27 light-ups; Hida beef (official wording only); winter; Gero Onsen; first
and last trains and buses; help.
Built from the Kanazawa Station generator (w109, itself from w98): same template, partner-block helpers, Sources list
and Pocket Guide shell (flex column, .panels, bottom .tabs, .sheet via openInfo, storage prefix "tky" as w44 expects).
Since w131 (3 Dec 2026) the article's "Osaka, Kyoto and Toyama by train" section ends with a link to the Tateyama Kurobe
Alpine Route (marker ps-alpine-link, /blog/tateyama-kurobe-alpine-route, which w131 builds right after w130).

Run from the repo root:  python3 tools/w111_takayama_station_page.py   (in the chain right after w110)
Then, as for the other guides: w44, w45, w46, w47, w48, w49, w55, w56, w59 (Travel Essentials card), w64, w65, w66,
w67, w69, w73 (the hub's stations), w74, w75, w76, w77, w79, w83, w87, w92, w93, w97 and w72 (see CLAUDE.md).

Facts: ONLY from docs/research/takayama-sources.md (JR Central's March 2026 station timetables, station pages, Wi-Fi,
lost property and Tourist Pass pages, the Japan Rail Pass site, JNTO, Takayama City's hida.jp, the Hida Takayama
Tourism and Convention Association, Nohi Bus, Takayama Jinya, Hida no Sato, Sakurayama Hachimangu Shrine, the two
morning markets and the Gero Onsen Tourism Association; read 1 December 2026), the Shirakawa-go bus timetable from
1 December 2026 in docs/research/shirakawago-sources.md, and 110, 119 and the Japan Visitor Hotline from
docs/research/japan-basics-sources.md (Seven Bank and Japan Post Bank card rules from station-atm-exits-sources.md).
The note's flags are followed: hida.jp's wrong emergency numbers are never copied (110 and 119 only); the superseded
prices are not used (Jinya 500 yen, the Floats Hall 1,000 yen, Nohi's current city bus fares and 2-day pass, the
Gero bath pass 2,500 yen; no 2018 train fares); the old Hida no Sato domain is never named; where official pages
disagree (market hours, walking times, the Bus Center's hours, the locker places) both are given, or "about"; no ATM
is named. Official sources are NAMED in plain text, never linked (D59); partner names and partner prices never appear
in our own words (D47).

Partner blocks: a tours box with a search for Takayama (placement gyg-takayama-station, cmp ps-takayama-station-gyg)
after the Hida no Sato section, with a row of two searches under it (placement gyg-takayama-station-picks, cmp
ps-takayama-station-1 and -2); the eSIM tiles copied from the Japan guide (placement airalo-takayama-station). No
Shinkansen tickets box (the Hida is not a Shinkansen), no luggage, transfer, Klook or car rental blocks. The Pocket
Guide has one labelled partner offer, a walking tour search at the end of the Sights tab, after the utility tiles (D51).

Hero: no photo. A drawn scene (tools/hero_scene.py, kind "old-town-dusk": merchant houses, a sake brewery's cedar ball
and the red Nakabashi bridge). The Travel Essentials card image public/images/takayama-station-card-680.webp is drawn
here with Pillow (dark gradient, title, a red bridge); an existing copy is kept. og:image stays og-default.png.
Home-screen icons: public/images/takayama-icon-v2-192.png, -512.png, -maskable-512.png and takayama-apple-touch-180.png
(made 1 Dec 2026; they must exist before this runs).

What it does (idempotent):
  1. Builds public/blog/takayama-station-guide.html from the site template taken from
     public/blog/japan-travel-packing-guide.html (head, CSS, nav, footer, tracking scripts) plus new body content.
  2. Builds public/takayama-pocket.html (offline Pocket Guide), takayama-sw.js and takayama-pocket.webmanifest
     (cache takayama-pocket-v1, network-first; later scripts bump it).
  3. Makes public/images/takayama-station-card-680.webp (680x340 title card) for the Travel Essentials card (w59).
  4. Adds one sentence linking to the new page in the Japan guide (marker: takayama-station-guide link), right after the
     Kanazawa Station sentence that w109 adds.
  5. Adds the page to public/sitemap.xml (and moves the Japan guide's lastmod forward, never back).
It does NOT touch public/travel-essentials.html (the card comes from w59) or public/blog.html (station guides have no
blog card; they are listed on Travel Essentials and the Japan hub).
Since 2 Dec 2026 (w123) the Hida section and the Pocket Guide's "To Nagoya" sheet link to the Nagoya Station guide.
Aborts without writing anything if an expected anchor is missing.
"""
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import os, re, sys, json, html
from urllib.parse import quote

ROOT = os.getcwd()
BLOG = os.path.join(ROOT, "public", "blog")
SITEMAP = os.path.join(ROOT, "public", "sitemap.xml")
TEMPLATE = os.path.join(BLOG, "japan-travel-packing-guide.html")
SLUG = "takayama-station-guide"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-01"
READ_MIN = 15   # placeholder only: w69 sets the real read time from the words on the page

TITLE = "Takayama Station Guide 2026: Hida Train, Bus Center, Old Town, Morning Markets & Lockers | PackSmart Blog"
H1 = "Takayama Station Guide 2026: the Hida Train, the Bus Center, the Old Town, Morning Markets and Lockers"
DESC = ("Takayama Station and the Nohi Bus Center: lockers, the Hida from Nagoya, buses to Shirakawa-go and Kanazawa, "
        "the old town, morning markets and Jinya.")
KEYWORDS = ("Takayama Station, Takayama, Hida Takayama, Limited Express Hida, Nagoya to Takayama, Takayama Nohi Bus Center, "
            "Takayama to Shirakawa-go bus, Takayama to Kanazawa bus, Takayama old town, Sanmachi, Takayama morning market, "
            "Takayama Jinya, Takayama Festival, Hida no Sato, Hida beef, Takayama lockers, Gero Onsen, Takayama-Hokuriku pass")
CARD_IMG = "takayama-station-card-680.webp"

# ---- official sources (docs/research/takayama-sources.md), read 1 December 2026. NAMES only (D59: no outbound links).
CHECKED = "Checked 1 December 2026."
_HJ = "Takayama City (hida.jp): "
_HTA = "Hida Takayama Tourism and Convention Association: "
SRC = {
    "jrctt": "JR Central: station timetables for Takayama, Gero and Nagoya (March 2026 timetable)",
    "jrcstation": "JR Central: Takayama Station page, English station map and barrier-free page (Japanese and English)",
    "jrcwifi": "JR Central: JR-Central Wi-Fi",
    "jrchc85": "JR Central: the HC85 limited express trains (Japanese)",
    "jrclost": "JR Central: lost and found",
    "touristpass": "JR Central: Takayama-Hokuriku Area Tourist Pass (pass site, pass sheet and sales locations)",
    "jrproute": "Japan Rail Pass: where it is valid",
    "jnto": "Japan National Tourism Organization (JNTO): Takayama and around",
    "basics": "Japan National Tourism Organization (JNTO): the Japan Visitor Hotline, 110 and 119",
    "atm": "Seven Bank and JNTO: ATMs that take cards issued overseas",
    "hjstation": _HJ + "JR Takayama Station",
    "hjtransport": _HJ + "Transportation in Takayama",
    "hjaccess": _HJ + "How to get to Takayama",
    "hjtic": _HJ + "tourist information offices",
    "hjwifi": _HJ + "free Wi-Fi",
    "hjcash": _HJ + "money exchange machines",
    "hjhands": _HJ + "hands-free sightseeing",
    "hjtax": _HJ + "accommodation tax",
    "hjmanners": _HJ + "manners",
    "hjoldtown": _HJ + "Sanmachi Traditional Buildings Preservation Area",
    "hjmarkets": _HJ + "the Miyagawa and Jinya-mae morning markets",
    "hjfestival": _HJ + "the Takayama Festival (overview, spring and autumn pages)",
    "hjsake": _HJ + "local sake",
    "hjbeef": _HJ + "Hida beef",
    "hjclimate": _HJ + "climate, and winter driving",
    "hjevents": _HJ + "December and January event calendars",
    "hjbears": _HJ + "bear sightings",
    "hjgero": _HJ + "Gero Hot Spring",
    "hjmedical": _HJ + "if you become ill or injured, and visiting a hospital",
    "hjsato": _HJ + "Hida Folk Village",
    "hta": _HTA + "questions and answers, and its entries for the station, the Bus Center, the Nakabashi office, the old town and the markets (Japanese)",
    "htawinter": _HTA + "winter light-ups and events (Japanese)",
    "htabeef": _HTA + "Hida beef (Japanese)",
    "nohihighway": "Nohi Bus: highway buses (Shinjuku, Matsumoto, Nagoya, Kyoto and Osaka lines) and highway bus rules",
    "nohishira": "Nohi Bus: the Takayama, Shirakawa-go and Kanazawa line (timetable and fares from 1 December 2026)",
    "nohicity": "Nohi Bus: Takayama City Line timetable and fares (from 2 November 2026)",
    "nohiticket": "Nohi Bus: tickets and passes (English and Japanese)",
    "nohifaq": "Nohi Bus: questions and answers",
    "nohinotice": "Nohi Bus: winter notice (30 November 2026)",
    "nohigero": "Nohi Bus: the Takayama to Gero line",
    "nohitaxi": "Nohi Bus: Nohi Taxi",
    "jinya": "Takayama Jinya (Gifu Prefecture): visitor information, guided tours and the April 2026 fee revision",
    "hachiman": "Sakurayama Hachimangu Shrine: the Festival Floats Exhibition Hall (English and Japanese)",
    "hidanosato": "Hida no Sato (Hida Folk Village): access, English page, questions and answers, and the 2026/27 light-ups (Japanese and English)",
    "asaichi": "Hida Takayama Miyagawa Morning Market Cooperative",
    "jinyaasaichi": "Jinya-mae Morning Market (Japanese)",
    "gerospa": "Gero Onsen Tourism Association (Japanese)",
    "jbo": "Japan Bus Online: the Takayama, Shirakawa-go and Kanazawa line",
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


airalo = block("airalo-japan").replace("airalo-japan", "airalo-takayama-station")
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
    ("How do I get from Takayama to Shirakawa-go?",
     "By highway bus from the Takayama Nohi Bus Center, right by JR Takayama Station: about 50 minutes, 2,900 yen one way. On the timetable from "
     "1 December 2026 the first bus leaves at 7:20 and the last regular one at 17:50 (a 19:00 runs on weekdays only), and the last bus back leaves "
     "Shirakawa-go at 17:30. Many runs need a reservation (Nohi Bus Reservation Center, 0577-32-1688, 9:00 to 17:00, or Japan Bus Online). The 9:10 "
     "from Takayama is a new direct bus to Kanazawa and does not stop at Shirakawa-go."),
    ("Do I need to book the bus from Takayama to Shirakawa-go?",
     "For many runs, yes: 13 of the departures from Takayama are marked \"reservation required\" (7:20, 7:50, 8:10, 9:35, 9:50, 11:20, 12:10, 12:50, 13:10, "
     "13:20, 14:30, 16:20 and 16:30); the others (8:50, 10:50, 11:50, 13:50, 14:50, 17:50) are non-reserved, first come, first served. Bookings open one "
     "month ahead. Nohi Bus warns that delays of two hours or more can happen (parking queues at Shirakawa-go, heavy snow, expressway closures)."),
    ("When are the Takayama morning markets?",
     "Every morning until about noon, at two places: along the Miyagawa river and in front of Takayama Jinya. The Miyagawa market opens at 7:00 from "
     "April to November and at 8:00 from December to March. For the Jinya-mae market official pages differ (from 6:00, 7:00 or 8:00 depending on the "
     "page and the season), so go from 8:00 in winter to be safe. Fewer stalls open in rain and in winter. Entry is free."),
    ("Is the Hida train reserved only at New Year?",
     "JR Central says that from 25 December 2026 to 5 January 2027 all seats on the Limited Express Hida are reserved only, so get a seat reservation "
     "before you board (free for pass holders). For the rest of the year JR Central's pages we read do not show which cars are reserved or "
     "non-reserved: ask at the JR ticket office (6:00 to 20:50) or check at a reserved-seat ticket machine."),
    ("How long is the train from Nagoya to Takayama?",
     "About 2 hours 20 minutes on the Limited Express Hida (JNTO). Ten Hida trains a day leave Nagoya from track 11, the first at 7:43 and the last "
     "at 20:17 (March 2026 timetable). From Toyama it is about 1 hour 30 minutes. The Japan Rail Pass covers the Hida."),
    ("Where can I leave my luggage at Takayama Station?",
     "Coin lockers at the station and at the Nohi Bus Center next to it: 400, 600 or 700 yen by size, cash only, up to 3 days. A bag too big for a "
     "locker can be left at the Nohi Bus Center for 500 yen a day. Staffed storage near the station and at the Nakabashi tourist information "
     "office, and a hands-free service that delivers bags in the Takayama area, are listed in the article."),
    ("Is there an ATM at Takayama Station?",
     "We could not confirm one: no official page we read names an ATM in or next to the station. Ask at the Hida Takayama Tourist Information "
     "Office (5-51 Hanasato-machi, +81-577-32-5328). In Japan, cards issued abroad work at Seven Bank ATMs (in 7-Eleven stores) and Japan Post Bank "
     "ATMs. The Nohi Bus Center has a money exchange machine, and Takayama's town buses take cash only."),
    ("How do I get to Hida no Sato from Takayama Station?",
     "Take the Sarubobo Bus from the Takayama Bus Terminal: about 9 minutes to the Hida no Sato (Hida Folk Village) stop, departures from 9:00 to "
     "17:00. Or walk, about 20 to 30 minutes. A combination ticket with admission and the round-trip bus costs 1,000 yen for adults. Hida no Sato is "
     "open every day, 8:30 to 17:00; adults 700 yen."),
    ("What are Takayama Jinya's opening hours and admission?",
     "From 1 April to 31 October 8:45 to 17:00; from 1 November to 31 March 8:45 to 16:30; the ticket window closes 30 minutes earlier. Closed 29 "
     "December to 3 January. Admission 500 yen (since 1 April 2026); 18 and under free. Shoes come off inside and no slippers are lent in winter, "
     "so bring thick socks."),
    ("How do I get from Takayama to Tokyo?",
     "By highway bus to the Shinjuku Expressway Bus Terminal: about 5 hours 30 minutes, 8,000 yen for a daytime bus, reservation required, toilets on "
     "board. In winter the last bus from Takayama leaves at 15:00. By train, JNTO says trains from Nagoya and Toyama serve Takayama."),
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
    "about": {"@type": "TrainStation", "name": "Takayama Station"},
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Takayama Station Guide", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: trains, buses, lockers, the old town"),
    ("layout", "The station and the Nohi Bus Center"),
    ("at-the-station", "At the station: information, lockers, bags, cash, Wi-Fi"),
    ("getting-there", "Getting to Takayama: the Hida, buses, passes"),
    ("shirakawa-go", "Shirakawa-go and Kanazawa by bus"),
    ("getting-around", "Getting around: walking, town buses, taxis"),
    ("old-town", "The old town (Sanmachi) and its rules"),
    ("markets", "The morning markets"),
    ("jinya", "Takayama Jinya"),
    ("festival", "The Takayama Festival and the floats hall"),
    ("hida-no-sato", "Hida no Sato (Hida Folk Village)"),
    ("hida-beef", "Hida beef"),
    ("winter", "Takayama in winter"),
    ("gero", "Gero Onsen, a nearby trip"),
    ("first-last", "First and last trains and buses"),
    ("help", "Help: emergencies, doctors, tourist offices"),
    ("save-offline", "The Takayama Station Pocket Guide"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "layout": "Exits and tracks", "at-the-station": "At the station", "getting-there": "Getting there",
    "shirakawa-go": "Shirakawa-go", "getting-around": "Getting around", "old-town": "Old town", "markets": "Markets",
    "jinya": "Jinya", "festival": "Festival", "hida-no-sato": "Hida no Sato", "hida-beef": "Hida beef", "winter": "Winter",
    "gero": "Gero", "first-last": "First and last", "help": "Help", "save-offline": "Pocket Guide", "sources": "Sources",
    "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Trains, buses, bags"),
    ("shirakawa-go", "&#127956;&#65039;", "Shirakawa-go", "Bus times, booking"),
    ("old-town", "&#127982;", "Old town", "What it is, the rules"),
    ("markets", "&#129530;", "Morning markets", "Two markets, hours"),
    ("at-the-station", "&#129523;", "At the station", "Lockers, bags, cash"),
    ("getting-there", "&#128646;", "Getting there", "The Hida, buses, passes"),
    ("getting-around", "&#128652;", "Getting around", "Town buses, walking"),
    ("save-offline", "&#128242;", "Pocket Guide", "No app, works offline"),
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
<h2>Quick answer: Takayama Station</h2>
<ul>
<li><strong>Two exits:</strong> the <strong>East Exit</strong> (Norikura-guchi) and the <strong>West Exit</strong> (Hakusan-guchi), joined by a skybridge open 24 hours. The ticket gates are upstairs, on the 2nd floor. The <strong>Nohi Bus Center</strong> (town buses, Shirakawa-go, Kanazawa, Tokyo) is just outside, behind the police box.</li>
<li><strong>Trains:</strong> the <strong>Limited Express Hida</strong> from Nagoya, about 2 hours 20 minutes, 10 a day. <strong>From 25 December 2026 to 5 January 2027 every Hida seat is reserved:</strong> get a seat reservation before you board.</li>
<li><strong>Shirakawa-go:</strong> bus from the Bus Center, about 50 minutes, 2,900 yen; many runs need a reservation. <strong>Kanazawa:</strong> 2 h 5 to 2 h 20, 4,400 yen.</li>
<li><strong>Old town:</strong> about 12 to 15 minutes on foot. <strong>Morning markets:</strong> every day until about noon, from 7:00 (8:00 from December to March).</li>
<li><strong>Bags:</strong> coin lockers 400 to 700 yen, cash only, up to 3 days; bigger bags 500 yen a day at the Bus Center.</li>
<li><strong>Cash:</strong> the town buses take cash only. No ATM is confirmed at the station: ask at the tourist information office. The Bus Center has a money exchange machine.</li>
</ul>
</div>"""

LAYOUT = """<h2 id="layout">The station and the Nohi Bus Center</h2>
<p>Takayama City: &ldquo;Takayama Station ... serves as the entrance to Takayama.&rdquo; The station building opened in 2016. It has two exits, the <strong>East Exit (Norikura-guchi)</strong> and the <strong>West Exit (Hakusan-guchi)</strong>, and you can enter from either side. A skybridge that joins them inside the building is open 24 hours.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Exit</th><th>What is there</th><th>Go this way for</th></tr></thead>
<tbody>
<tr><td><strong>East Exit</strong> (Norikura-guchi)</td><td>On JR Central&rsquo;s station map: coin lockers, the taxi stand and the bus stops. Follow the signs to the <strong>Takayama Nohi Bus Center</strong>, behind the police box</td><td>The Nakabashi bridge and the old town (about 15 min on foot from this exit), and the buses</td></tr>
<tr><td><strong>West Exit</strong> (Hakusan-guchi)</td><td>The Machinami Bus stop &ldquo;Takayama Station Hakusan Gate (west side)&rdquo;. The official pages we read list nothing else on this side</td><td>Arriving or leaving on the west side of the tracks</td></tr>
</tbody></table></div>
<h3>Inside the station</h3>
<ul>
<li><strong>Ticket gates on the 2nd floor</strong>, with waiting rooms and shops. The lower halves of two full-size festival floats are on show, and 14 showcases hold float wheels, decorations and the builders&rsquo; tools.</li>
<li><strong>JR ticket office:</strong> 6:00 to 20:50. A reserved-seat ticket machine with help from a remote operator: 5:20 to 23:00. You can collect EX and smartEX Shinkansen tickets at the ticket office.</li>
<li><strong>Tracks:</strong> three, 1, 2 and 3. Trains towards Gero, Gifu and Nagoya and towards Hida-Furukawa and Toyama can use any of them: in the March 2026 timetable, for example, the 6:45 Hida to Nagoya leaves from track 2 and the 18:48 from track 1, and the Hida trains to Toyama from track 1. Follow the departure board on the day.</li>
<li><strong>Step-free:</strong> track 1 and tracks 2 and 3 each have a lift and an up escalator (no down escalator). The toilet inside the ticket gates is wheelchair accessible, with a baby seat and an ostomate facility.</li>
<li><strong>IC cards:</strong> whether you can use an IC card such as Suica at Takayama was not confirmed on JR Central&rsquo;s pages, so buy a ticket at the office or the machine.</li>
</ul>
<h3>The Takayama Nohi Bus Center</h3>
<ul>
<li>&ldquo;Once you exit from JR Takayama Station, you will find the Nohi Bus Center behind the police box (KOBAN).&rdquo; The town loop buses, the buses into the mountains (Okuhida) and the highway buses to Shirakawa-go, Tokyo and other cities leave from here.</li>
<li><strong>Open every day, 6:30 to 19:00</strong> (the tourism association; the city&rsquo;s older page says from 6:00). Buy a ticket at the ticket office (&ldquo;basic English is spoken&rdquo;), then check your <strong>stand, numbered 1 to 6</strong>, and the time on the display board.</li>
<li>The counter takes credit cards (&ldquo;certain credit card brands may not be accepted&rdquo;). It also has coin lockers, a luggage counter and a money exchange machine (see below).</li>
<li>Nohi Bus: <a href="tel:+81577321160">+81-577-32-1160</a>, English available. Bookings: the Nohi Bus Reservation Center, <a href="tel:+81577321688">0577-32-1688</a>, 9:00 to 17:00, Japanese only.</li>
</ul>
""" + sources(["hjstation", "jrcstation", "jrctt", "hjtransport", "hta", "nohifaq", "nohihighway", "nohicity"], "Tracks can change: follow the boards on the day.")

STATION = """<h2 id="at-the-station">At the station: information, lockers, bags, cash, Wi-Fi</h2>

<h3>Tourist information</h3>
<ul>
<li><strong>Hida Takayama Tourist Information Office:</strong> 5-51 Hanasato-machi, <strong>8:30 to 18:30 (April to October), 8:30 to 17:00 (November to March)</strong>, <a href="tel:+81577325328">+81-577-32-5328</a>. Information in English and Japanese, and maps and leaflets in several languages. The city gives its address; the pages we read do not say exactly where it is in relation to the station, so look for the signs.</li>
<li><strong>Nakabashi Tourist Information Office</strong> (by the old town): 1-2 Hon-machi, 9:00 to 18:00, closed 31 December to 3 January, about 15 minutes on foot from the station, <a href="tel:+81577361011">0577-36-1011</a>. It lends wheelchairs.</li>
<li><strong>Sanmachi Tourist Information Office:</strong> 44 Kami-sannomachi, in the old town, 10:00 to 16:00.</li>
</ul>

<h3>Coin lockers</h3>
<p>Takayama City lists two places with coin lockers by the station, both open 24 hours:</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Where</th><th>Small</th><th>Medium</th><th>Large</th></tr></thead>
<tbody>
<tr><td><strong>i-CAFE</strong></td><td>111</td><td>54</td><td>20</td></tr>
<tr><td><strong>Nohi Bus Center</strong></td><td>56</td><td>32</td><td>14</td></tr>
</tbody></table></div>
<ul>
<li><strong>400, 600 or 700 yen</strong> (small, medium, large). <strong>Cash only.</strong> Up to 3 days, counting the first day.</li>
<li>The tourism association&rsquo;s newer answer puts lockers in one place at the JR East Exit and in three places at the Nohi Bus Center.</li>
</ul>

<h3>Bigger bags, and sending bags on</h3>
<ul>
<li><strong>Nohi Bus Center:</strong> a bag that does not fit a locker, 500 yen a day.</li>
<li><strong>Staffed storage</strong> (tourism association): TARC Rental Cycle, 2 minutes on foot from the station, 500 to 700 yen by size, 9:00 to 18:00, closed Sundays, <a href="tel:+81577578751">0577-57-8751</a>; Tabino Satellite in front of the station, 500 to 1,200 yen by size, <a href="tel:+81577321155">0577-32-1155</a>; and the Nakabashi Tourist Information Office, 300 to 800 yen by size.</li>
<li><strong>Hands-free sightseeing</strong> (Takayama City): a counter at 1-2 Honmachi, near the old town and Takayama Jinya, 9:00 to 18:00, keeps bags for 800 yen, and a service collects bags at a station or your hotel at a time you choose and delivers them within the former Takayama city area. The city also lists Yamato Transport near the station for sending luggage.</li>
</ul>

<h3>Cash, cards and money exchange</h3>
<ul>
<li><strong>ATMs: not confirmed.</strong> No official page we read names an ATM in or next to Takayama Station, or the nearest post office. Ask at the Hida Takayama Tourist Information Office (<a href="tel:+81577325328">+81-577-32-5328</a>). In Japan, cards issued abroad work at <strong>Seven Bank</strong> ATMs (in 7-Eleven stores and other places) and <strong>Japan Post Bank</strong> ATMs; some cards may not work.</li>
<li><strong>Money exchange machines</strong> (19 currencies, including US dollars, euros, pounds, Australian dollars, yuan and won): at the <strong>Takayama Nohi Bus Center</strong> (6:00 to 19:00 on the city&rsquo;s page, every day); the Hidashinyo Bank Honmachi Satellite Branch, 1-2 Honmachi, 7:00 to 21:00, closed over New Year; Funasaka Shuzo sake brewery, 105 Kamisannomachi, 8:30 to 20:00; and Hotel Associa Takayama Resort, 24 hours.</li>
<li><strong>The town buses take cash only:</strong> no IC cards (Suica, PASMO), no credit cards, no phone payments. The change machine on board does not take 2,000, 5,000 or 10,000-yen notes. The Bus Center counter takes cards.</li>
<li>Many shops close on Tuesdays or Wednesdays (each shop differs).</li>
<li><strong>Accommodation tax</strong> (since 1 October 2025), per person per night: 100 yen under 10,000 yen a night, 200 yen from 10,000 to under 30,000 yen, 300 yen from 30,000 yen. Children are exempt until the first 31 March after their 12th birthday.</li>
</ul>

<h3>Wi-Fi and getting online</h3>
<ul>
<li><strong>In the station:</strong> JR-Central Wi-Fi. Choose &ldquo;JR-Central_Free&rdquo; and register an e-mail address or social media account; you log in again every 30 minutes. The Hida trains have it in every car.</li>
<li><strong>In town:</strong> &ldquo;Free Wi-Fi Takayama&rdquo; downtown, for 7 days per person. Choose it, follow the steps and you get a user ID and password by e-mail (Gmail is not supported).</li>
<li><strong>eSIM:</strong> set it up on your phone before the trip and switch it on when you need it. It needs an eSIM-ready, unlocked phone.</li>
</ul>
"""
STATION2 = """
<h3>Toilets, police, lost property</h3>
<ul>
<li><strong>Toilet:</strong> inside the ticket gates, wheelchair accessible, with a baby seat and an ostomate facility.</li>
<li><strong>Police box (koban):</strong> outside the station, in front of the Nohi Bus Center. Its phone number and hours were not on an official page we read.</li>
<li><strong>Lost on a JR train or in the station:</strong> JR Central&rsquo;s online &ldquo;find chat&rdquo; form asks for the date, the times, the section, the train name or number, the car and the seat, so note them.</li>
<li><strong>Lost on a Nohi bus:</strong> use Nohi Bus&rsquo;s inquiry form; items are handed to the police on the following Wednesday.</li>
</ul>
""" + sources(["hjtic", "hta", "hjstation", "hjtransport", "hjhands", "hjcash", "atm", "nohifaq", "hjtax", "jrcwifi", "hjwifi", "jrcstation", "jrclost"], "Hours change, so check on the day.")

THERE = """<h2 id="getting-there">Getting to Takayama: the Hida, buses, passes</h2>
<p>JNTO: &ldquo;Trains from Nagoya and Toyama serve Takayama. The journey from Nagoya takes about 2 hours 20 minutes, and from Toyama it takes around 1 hour 30 minutes. Highway buses also operate to Takayama from Matsumoto.&rdquo;</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>From</th><th>How</th><th>About</th></tr></thead>
<tbody>
<tr><td><strong>Nagoya</strong></td><td>Limited Express <strong>Hida</strong> (JR Central), 10 a day; or a highway bus, 12 a day, 3,600 yen (3,300 yen booked on the web)</td><td>Train 2 h 20 min (JNTO); bus 2 h 40 min</td></tr>
<tr><td><strong>Toyama</strong></td><td>Limited Express Hida (4 a day go through), or a highway bus (3,900 yen)</td><td>Train 1 h 30 min (JNTO)</td></tr>
<tr><td><strong>Osaka and Kyoto</strong></td><td>One Hida a day each way runs through to Osaka; or a highway bus, 3 a day, reservation required: Kyoto 6,500 yen, Osaka 7,000 yen</td><td>Bus 5 h 40 min</td></tr>
<tr><td><strong>Tokyo (Shinjuku)</strong></td><td>Highway bus, reservation required, toilets on board: 8,000 yen by day</td><td>5 h 30 min (5 h 45 min on another Nohi page)</td></tr>
<tr><td><strong>Matsumoto</strong></td><td>Highway bus, reservation required, 4,400 yen</td><td>2 h 20 min</td></tr>
<tr><td><strong>Kanazawa</strong></td><td>Highway bus by Shirakawa-go, or the new direct bus, 4,400 yen (see the next section)</td><td>2 h 5 to 2 h 20 min</td></tr>
</tbody></table></div>

<div class="ps-warn"><strong class="h">New Year: every Hida seat is reserved, 25 December 2026 to 5 January 2027</strong>
<p>JR Central: &ldquo;From December 25, 2026, to January 5, 2027, all seats on the Limited Express &lsquo;Hida&rsquo; trains will be reserved only. Please make sure to obtain a reserved-seat ticket (free of charge) before boarding.&rdquo; The note is written for pass holders, but it describes the trains, so book a seat whatever ticket you have.</p></div>

<h3>The Limited Express Hida from Nagoya</h3>
<ul>
<li><strong>From Nagoya</strong> (track 11, the same every day in the March 2026 timetable): 7:43 (Hida 1), 8:43 (Hida 3), 9:39 (Hida 5), 10:48 (Hida 7), 11:43 (Hida 9), 12:48 (Hida 11), 14:48 (Hida 13), 16:03 (Hida 15), 18:12 (Hida 17) and 20:17 (Hida 19, the last).</li>
<li>The Hida stops at Gifu, Mino-Ota, Gero, Takayama, Hida-Furukawa, Inotani, Etchu-Yatsuo and Toyama (some trains differ). Arrival times at Takayama were not on the pages we could read: plan on about 2 hours 20 minutes.</li>
<li>The trains are JR Central&rsquo;s HC85 hybrids (on the Hida since July 2022), with three wheelchair spaces per train and free JR-Central Wi-Fi in every car.</li>
<li><strong>Not confirmed:</strong> the fare from Nagoya, and which cars are reserved or non-reserved outside the New Year period. Ask at a JR ticket office.</li>
<li>Changing at Nagoya? The Shinkansen gates, track 11, lockers and the train from Centrair Airport are in our <a href="/blog/nagoya-station-guide?src=art_takayama">Nagoya Station guide</a>.</li>
</ul>

<h3>Osaka, Kyoto and Toyama by train</h3>
<ul>
<li><strong>Osaka and Kyoto:</strong> the 15:34 from Takayama is two trains running together, the Hida 16 to Nagoya and the <strong>Hida 36 to Osaka</strong>, which after Gifu stops at Ogaki, Maibara, Kusatsu, Kyoto, Shin-Osaka and Osaka. Northbound, the Hida 25 from Osaka runs with the Hida 5 (it leaves Gero at 11:30). The times from Osaka and Kyoto are on JR West&rsquo;s pages, which we could not read.</li>
<li><strong>Toyama:</strong> the Hida trains that go through to Toyama leave Takayama at 11:03, 13:17, 15:17 and 17:18. Local trains from Takayama go only as far as Inotani.</li>
<li>From Tokyo by train you come through Nagoya or Toyama; the pages we read give no through times, so check a route planner or a JR ticket office.</li>
</ul>
<p id="ps-alpine-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">Going on from Toyama? The <a href="/blog/tateyama-kurobe-alpine-route?src=art_takayama" style="color:#00C9A7;text-decoration:underline;">Tateyama Kurobe Alpine Route</a> crosses the North Japan Alps from Toyama to the Nagano side by train, cable car, bus and ropeway, from mid-April to November (closed in winter). Our guide has the snow walls, the timed boarding and the luggage service.</p>

<h3>Highway buses</h3>
<ul>
<li><strong>Tokyo (Shinjuku):</strong> from Takayama 6:30, 8:30, 10:30, 13:30 and 15:00 (and 17:10 on set dates in spring, Golden Week and summer); reaching the Shinjuku Expressway Bus Terminal about 5 h 45 min later (the 6:30 arrives at 12:15). The 8:30 also boards at Takayama Green Hotel and goes on to Bus Terminal Tokyo Yaesu. From Shinjuku 7:05, 8:15, 9:15, 11:05 and 16:05, plus an overnight bus on set dates. All stop at Hirayu Onsen. Daytime 8,000 yen, overnight 9,000 yen; to Tokyo Yaesu 8,500 and 9,500 yen. There is a women-only seating area.</li>
<li><strong>Matsumoto:</strong> from Takayama 6:50, 7:50, 11:50, 13:50, 14:50 and 16:50; from Matsumoto 7:40, 9:55, 10:55, 11:55, 13:05 and 17:45. 4,400 yen.</li>
<li><strong>Kyoto and Osaka:</strong> from Takayama 8:00, 10:10 and 13:40 (Kyoto Station Hachijoguchi about 4 h 20 min later, Osaka Higashi-Umeda about 5 h 30 min later); from Osaka 7:55, 8:55 and 14:45, Kyoto 9:00, 10:00 and 15:50.</li>
<li><strong>Booking:</strong> every bus on these lines needs a reservation, from one month before (the same day of the month before). The Nohi Bus Reservation Center, <a href="tel:+81577321688">0577-32-1688</a> (9:00 to 17:00, Japanese only), the Keio reservation centre for the Shinjuku line, <a href="tel:+81353762222">03-5376-2222</a> (9:00 to 20:00), or online on &ldquo;highwaybus.com&rdquo;. Pay within 3 days of booking (and by the day before departure), or the booking is cancelled.</li>
<li><strong>Rules:</strong> tickets are sold until 15 minutes before departure; changes and cancellations only at the counter where you bought the ticket, before departure, not by phone. Keep valuables, fragile items and mobile batteries out of the luggage hold. The Shinjuku, Nagoya, Kyoto and Osaka buses have toilets; local buses do not.</li>
</ul>

<h3>Rail passes</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Pass</th><th>Price</th><th>For Takayama</th></tr></thead>
<tbody>
<tr><td><strong>Japan Rail Pass</strong></td><td>See our Japan guide</td><td>Covers JR limited express trains, so the Hida. On buses it covers only JR Bus local lines; the Nohi buses are another company.</td></tr>
<tr><td><strong>Takayama-Hokuriku Area Tourist Pass</strong> (5 days in a row)</td><td>19,800 yen, child (6 to 11) 9,900 yen</td><td>Non-reserved seats on JR trains between Nagoya and Toyama via Takayama, between Tsuruga, Kyoto and Osaka, and Osaka to Kansai Airport; the Hokuriku Shinkansen between Toyama and Tsuruga; reserved seats free up to 6 times; and the buses Takayama &ndash; Shirakawa-go &ndash; Kanazawa or Toyama, and to Shin-Takaoka (reservation required, with some exceptions). Not the Tokaido Shinkansen between Kyoto and Shin-Osaka.</td></tr>
</tbody></table></div>
<ul>
<li>The Takayama-Hokuriku pass is only for visitors with a passport issued outside Japan and a &ldquo;Temporary Visitor&rdquo; stamp or seal: if you use the automated gates at the airport, ask the staff for a stamp. Bought in Japan, it must start within one month of the date it is issued. Online booking runs through JR West&rsquo;s online reservation, up to one month before boarding.</li>
<li><strong>Booking a bus seat with the pass:</strong> by phone only, the Nohi Bus Reservation Center <a href="tel:+81577321688">0577-32-1688</a> (9:00 to 17:00); for Takayama &ndash; Shirakawa-go &ndash; Kanazawa also Hokutetsu, <a href="tel:+81762340123">+81-76-234-0123</a> (9:00 to 18:00, Japanese and English). Then show the pass at the ticket counter before boarding to get your seat ticket.</li>
<li>JR Central lists the Takayama JR ticket office among the pass&rsquo;s sales points; its hours for the pass were not readable, so check before you rely on it.</li>
</ul>
""" + sources(["jnto", "jrctt", "touristpass", "jrchc85", "jrcwifi", "nohihighway", "nohishira", "jrproute", "hjaccess", "nohifaq"], "Times were read for the March 2026 train timetable and the current bus timetables: check yours.")

SHIRAKAWA = """<h2 id="shirakawa-go">Shirakawa-go and Kanazawa by bus</h2>
<p>Nohi Bus: &ldquo;It takes about 50 minutes by bus from Takayama Nohi Bus Center to Shirakawago.&rdquo; The line goes on to Kanazawa, and some buses to Toyama and Takaoka. It changed its times and fares on <strong>1 December 2026</strong>; the times below are the ones in force from that day.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Takayama to Shirakawa-go</th><th>Departures from the Takayama Bus Terminal</th></tr></thead>
<tbody>
<tr><td><strong>Reservation required</strong></td><td>7:20, 7:50, 8:10, 9:35, 9:50, 11:20, 12:10, 12:50, 13:10, 13:20, 14:30, 16:20, 16:30</td></tr>
<tr><td><strong>Non-reserved</strong> (first come, first served)</td><td>8:50, 10:50, 11:50, 13:50, 14:50, 17:50; and 19:00 on weekdays only</td></tr>
</tbody></table></div>
<ul>
<li><strong>Fare:</strong> 2,900 yen one way (from 1 December 2026). About 50 minutes; some non-reserved runs take about an hour.</li>
<li><strong>Back from Shirakawa-go:</strong> from 6:43 to 17:30; the last bus reaches Takayama at 18:35.</li>
<li><strong>Not this one:</strong> the <strong>9:10 from Takayama</strong> is a new direct bus to Kanazawa (arrives 11:10) and <strong>does not stop at Shirakawa-go</strong>.</li>
<li><strong>Book:</strong> the Nohi Bus Reservation Center, <a href="tel:+81577321688">0577-32-1688</a> (9:00 to 17:00), or online on &ldquo;Japan Bus Online&rdquo;; bookings open one month ahead. On a non-reserved bus you may be asked to wait for the next one when it is full.</li>
<li><strong>Delays:</strong> Nohi Bus warns that buses &ldquo;may be significantly delayed&rdquo;, by two hours or more, because of car-park queues at Shirakawa-go, heavy snow or closed expressways. Leave room before a train.</li>
<li><strong>Winter light-up 2027</strong> (11, 17, 24 and 31 January): by advance reservation only, and there are no regular buses back after it. On light-up days you must reach Shirakawa-go by 15:20; on the new timetable the 14:30 from Takayama arrives at 15:20.</li>
</ul>
<h3>Kanazawa and Toyama</h3>
<ul>
<li><strong>Kanazawa:</strong> 2 h 5 to 2 h 20 min, 4,400 yen, reservation required. The last bus from Takayama to Kanazawa leaves at 16:30 (arrives 18:45); the last from Kanazawa leaves at 16:00 (arrives 18:15).</li>
<li><strong>Toyama:</strong> 3,900 yen; the last bus from Takayama leaves at 14:30 (arrives 16:50).</li>
</ul>
<p>The village&rsquo;s rules, what to see and the light-up are in our <a href="/blog/shirakawa-go?src=art_takayama">Shirakawa-go guide</a>, and Kanazawa&rsquo;s station, buses and sights in our <a href="/blog/kanazawa-station-guide?src=art_takayama">Kanazawa Station guide</a>.</p>
""" + sources(["nohishira", "jbo", "nohifaq"], "Bus times change: check before you travel.")

AROUND = """<h2 id="getting-around">Getting around: walking, town buses, taxis</h2>
<p>The tourism association: the main sights in town can be reached on foot; the loop buses help if walking is hard, or for sights further out. Official walking times from the station differ from page to page:</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>From the station to</th><th>On foot, about</th></tr></thead>
<tbody>
<tr><td><strong>The old town</strong> (Sanmachi)</td><td>12 min (the city) or 15 min (the tourism association)</td></tr>
<tr><td><strong>Takayama Jinya</strong></td><td>10 min (the Jinya itself) or 15 min (an older city page)</td></tr>
<tr><td><strong>Jinya-mae morning market</strong></td><td>7 to 10 min</td></tr>
<tr><td><strong>Miyagawa morning market</strong></td><td>15 min</td></tr>
<tr><td><strong>Nakabashi bridge</strong></td><td>15 min from the East Exit</td></tr>
<tr><td><strong>Festival Floats Exhibition Hall</strong></td><td>20 min (1.3 km)</td></tr>
<tr><td><strong>Hida no Sato</strong></td><td>20 to 30 min</td></tr>
</tbody></table></div>

<h3>The town buses (Nohi Bus, timetable from 2 November 2026)</h3>
<p>All leave from the <strong>Takayama Bus Terminal</strong> at the Nohi Bus Center. No reservation is needed.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Bus</th><th>Where it goes</th><th>Departures</th></tr></thead>
<tbody>
<tr><td><strong>Machinami Bus</strong>, clockwise</td><td>A loop of about 39 minutes: Takayama Station Hakusan Gate (west side), Kokubunji Temple, Sakurayama Hachiman-gu shrine, Kusakabe Folk Museum, Sanmachi-dori (+26 min), Takayama Historical Government Office (the Jinya, +29 min)</td><td>7:30 (weekdays only), then 8:30 to 16:30 on the half hour (none at 12:30)</td></tr>
<tr><td><strong>Machinami Bus</strong>, counter-clockwise</td><td>The other way: the Jinya +8 min, Sanmachi-dori +9 min</td><td>8:00 (weekdays only), then 9:00 to 17:00 on the hour (none at 12:00)</td></tr>
<tr><td><strong>Takumi Bus</strong></td><td>A 20-minute loop by Sanmachi-dori (+2 min), the Takayama Museum of History and Art, Kusakabe Folk Museum and Kokubunji Temple</td><td>28 a day, 8:05 to 16:50</td></tr>
<tr><td><strong>Sarubobo Bus</strong></td><td>Hida no Sato (Hida Folk Village), 9 min; the runs on the hour go on to Matsurinomori and the Hida Earth Wisdom Center</td><td>9:00 to 17:00 (16 a day); the last one back reaches the Bus Terminal at 17:25</td></tr>
</tbody></table></div>
<ul>
<li><strong>Fares:</strong> Takumi and Machinami buses 100 yen a ride (no child fare); the Sarubobo Bus 100 to 210 yen (children 6 to 12 half). <strong>Cash only</strong>: no IC cards, credit cards or phone payments, and the change machine does not take 2,000, 5,000 or 10,000-yen notes.</li>
<li><strong>Takayama City Two-Day Open Ticket:</strong> 1,000 yen for adults, unlimited rides for two days on the Sarubobo, Machinami and Takumi buses (and the Takanegou bus), with discounts at main sights. Buy it at the Takayama Nohi Bus Terminal. An older city page still gives other fares and a one-day pass; Nohi Bus&rsquo;s current page is used here.</li>
<li><strong>Hida Folk Village Combination Ticket:</strong> admission and the round-trip bus, 1,000 yen for adults, valid that day only.</li>
<li><strong>Winter:</strong> Nohi Bus warns that the town buses may not run to time because of traffic in town.</li>
<li>Free carry-on on route buses: up to 10 kg, within 0.027 cubic metres and 1 metre long.</li>
</ul>

<h3>Taxis</h3>
<ul>
<li>Takayama City: call a taxi company or wait at the taxi stand near Takayama Station or on busy streets. Calling one adds 100 yen. The first fare is 660 yen, and 20 to 30 percent is added at night. On weekends, at the end of the year and on snowy days you may wait more than an hour. No tips.</li>
<li>Nohi Taxi (sightseeing hire, 4 to 9 seats): 9:30 to 17:00, through the Nohi Bus Tour Desk, <a href="tel:+81577330131">0577-33-0131</a>.</li>
</ul>
""" + sources(["hta", "hjoldtown", "jinya", "jinyaasaichi", "hjmarkets", "hachiman", "hidanosato", "nohicity", "nohiticket", "hjtransport", "nohinotice", "nohifaq", "nohitaxi"], "Fares and times change, so check before you ride.")

OLDTOWN = """<h2 id="old-town">The old town (Sanmachi) and its rules</h2>
<p>Takayama City: &ldquo;The Kamimachi area flourished as a commercial center in Hida Takayama and is lined with traditional townhouses, many of which are historically significant structures. A distinctive feature is the beautiful townscape of continuous wooden latticework and the clear water channels that run beneath the eaves. The area is also known for its thriving sake brewing industry, with numerous sake breweries marked by spherical ornaments made of cedar leaves hanging at their entrances.&rdquo;</p>
<ul>
<li>It is a nationally designated preservation district for groups of traditional buildings. Nohi Bus says it &ldquo;retains the appearance of the Edo era without any damage caused by war or major fires&rdquo;.</li>
<li><strong>Shops</strong> open about 9:00 to 18:00; many close on Tuesdays or Wednesdays (each shop differs). The tourism association lists food you eat as you stroll among the area&rsquo;s features.</li>
<li><strong>Sake:</strong> the city says there are six breweries in Takayama City. From early January to late February, eight breweries open their brewing rooms to visitors, each for one week in turn.</li>
<li><strong>Getting there:</strong> about 12 to 15 minutes on foot from the station, or the Machinami Bus or Takumi Bus to Sanmachi-dori.</li>
</ul>
<h3>The rules the city sets</h3>
<ul>
<li>&ldquo;In order to protect wooden architecture, smoking is restricted to special designated areas in Takayama City.&rdquo; On festival days smoking around the old town is prohibited.</li>
<li>Throwing away cigarette butts and empty cans, and leaving dog droppings, is prohibited everywhere in the city. A ranger patrols, and someone who does not follow the ranger&rsquo;s instructions is charged a 1,000 yen fine.</li>
<li><strong>&ldquo;Don&rsquo;t enter the road to take photos.&rdquo;</strong> People generally walk on the right side of the road; cars drive on the left.</li>
<li>Some roadside ditches are not covered (the city&rsquo;s festival page): watch your step.</li>
<li><strong>No official rule found</strong> on eating while walking, filming inside shops or private houses in the old town. Follow what each shop asks.</li>
</ul>
""" + sources(["hjoldtown", "nohicity", "hta", "hjsake", "hjmanners", "hjfestival"], "")

MARKETS = """<h2 id="markets">The morning markets</h2>
<p>Takayama City: &ldquo;Takayama morning market is one of the biggest morning markets in Japan. It takes place at two locations: One is held in front of the Takayama Jinya, and the other at the Miyagawa River side.&rdquo; Both are open every day of the year, and free.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Market</th><th>Where</th><th>Hours</th></tr></thead>
<tbody>
<tr><td><strong>Miyagawa morning market</strong></td><td>Along the Miyagawa river, from Kaji-bashi to Yayoi-bashi, about 350 m: about 30 white tents by the river (the market&rsquo;s own site), with permanent shops across the street. About 15 min on foot from the station</td><td>April to November 7:00 to 12:00; December to March 8:00 to 12:00</td></tr>
<tr><td><strong>Jinya-mae morning market</strong></td><td>In front of Takayama Jinya. It started more than 300 years ago, and only farmers may open stalls. About 7 to 10 min on foot</td><td>Until about noon. Official pages differ on the start: 7:00, or 8:00 from December to March (the city); 6:00 from April to December and 7:00 from January to March (one tourism association page). Go from 8:00 in winter to be safe</td></tr>
</tbody></table></div>
<ul>
<li>Fewer stalls open on rainy days and in winter: the city says the Miyagawa market can drop to about 10.</li>
</ul>
""" + sources(["hjmarkets", "asaichi", "hta", "jinyaasaichi"], "")

JINYA = """<h2 id="jinya">Takayama Jinya</h2>
<p>Takayama Jinya is &ldquo;the only site in Japan today of a provincial governor / magistrate&rsquo;s office where the main building still remains&rdquo;. The Edo Shogunate took Hida under its direct control in 1692 and sent 25 generations of governors over 176 years, until 1868; the building was then a local government office until 1969. Its rice granary was moved from Takayama Castle in 1695. It is run by Gifu Prefecture.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Dates</th><th>Open</th></tr></thead>
<tbody>
<tr><td><strong>1 April to 31 October</strong></td><td>8:45 to 17:00</td></tr>
<tr><td><strong>1 November to 31 March</strong></td><td>8:45 to 16:30</td></tr>
</tbody></table></div>
<ul>
<li>The ticket window closes 30 minutes before closing. <strong>Closed 29 December to 3 January</strong>, and on days of inspections or stormy weather.</li>
<li><strong>Admission:</strong> 500 yen (from 1 April 2026); groups of 30 or more 450 yen; 18 and under free.</li>
<li><strong>Shoes off:</strong> shoes are not allowed inside; bring a bag for them. No slippers are lent in winter and the building is not heated, so bring thick socks or indoor shoes.</li>
<li><strong>Wheelchairs:</strong> most floors are tatami. Wheelchair users move to one of the building&rsquo;s wheelchairs; staff help with the four steps at the entrance or set up slopes.</li>
<li><strong>Free guided tours:</strong> in English, about 30 to 40 minutes, for 1 to 15 people; arrive at least 2 hours before closing. Book at the ticket counter or by phone; guides are limited.</li>
<li>1-5 Hachikenmachi, <a href="tel:+81577320643">+81-577-32-0643</a>. About 10 minutes on foot from the station; the Machinami Bus stops at &ldquo;Takayama Historical Government Office&rdquo;.</li>
</ul>
""" + sources(["jinya", "nohicity"], "")

FESTIVAL = """<h2 id="festival">The Takayama Festival and the floats hall</h2>
<ul>
<li><strong>Spring (Sanno Matsuri)</strong>, the festival of Hie Jinja Shrine: <strong>14 and 15 April</strong>, with 12 floats. <strong>Autumn (Hachiman Matsuri)</strong>, the festival of Sakurayama Hachimangu Shrine: <strong>9 and 10 October</strong>, with 11 floats.</li>
<li>The dates are fixed whatever the weekday. The day&rsquo;s schedule is set about a month before. The night festival is on 14 April and 9 October only.</li>
<li><strong>In rain</strong> the procession, the float display, the marionette performances and the night festival are cancelled; the festival is not postponed.</li>
<li><strong>Please:</strong> do not touch the floats, do not block the parade to take photos, and take your rubbish with you (there are no bins for festival visitors). No smoking around the old town.</li>
<li>Festival information headquarters, open only on the festival days: spring <a href="tel:+81577327712">+81-577-32-7712</a>, autumn <a href="tel:+81577361131">+81-577-36-1131</a>.</li>
</ul>
<h3>The Festival Floats Exhibition Hall (Yatai Kaikan)</h3>
<ul>
<li>On the grounds of Sakurayama Hachiman Shrine, 1.3 km from the station, about 20 minutes on foot. It shows <strong>four of the eleven autumn floats</strong>, changed three times a year (late March, late July and mid-November). Since 1 November 2026: Jinma-tai, Kinpo-tai, Daihachi-tai and Hoju-tai, with the shrine&rsquo;s great portable shrine, which it describes as the largest in Japan (about 2.5 tonnes).</li>
<li><strong>Open every day:</strong> 9:00 to 17:00 (March to November), 9:00 to 16:30 (December to February).</li>
<li><strong>Admission</strong> (the shrine&rsquo;s page): adults 1,000 yen, high school students 600 yen, primary and junior high school pupils 500 yen. An older city page still says 900 yen.</li>
<li><a href="tel:+81577325100">0577-32-5100</a>. The Machinami Bus stops at &ldquo;Sakurayama Hachiman-gu shrine&rdquo;.</li>
<li>No time for the hall? The station itself shows the lower halves of two full-size floats.</li>
</ul>
""" + sources(["hjfestival", "hta", "hachiman", "jnto", "nohicity", "hjstation"], "Festival schedules are set about a month before.")

SATO = """<h2 id="hida-no-sato">Hida no Sato (Hida Folk Village)</h2>
<p>An open-air museum on a hill: &ldquo;More than 30 traditional buildings including thatched and shingled houses, shrines, sheds, and others are scattered around the hill. All could be entered and explored as you like.&rdquo;</p>
<ul>
<li><strong>Open every day, 8:30 to 17:00.</strong> Adults 700 yen, primary and junior high school pupils 200 yen; free with a disability certificate. Credit cards accepted. A walk round takes about 40 minutes to an hour. Craft demonstrations 10:00 to 15:00 (subject to change).</li>
<li><strong>Getting there:</strong> the Sarubobo Bus from the Takayama Bus Terminal, about 9 minutes (the city names the stop &ldquo;Hida-no Sato-Shita&rdquo;), or a 20 to 30-minute walk. The combination ticket (admission and the round-trip bus) is 1,000 yen.</li>
<li><strong>Free to borrow:</strong> rubber boots, umbrellas and walking sticks; wheelchairs, electric wheelchairs and pushchairs, but <strong>not from December to March</strong> (snow). Pay lockers.</li>
<li>1-590 Kamiokamoto-machi, <a href="tel:+81577344711">0577-34-4711</a>.</li>
</ul>
<h3>Light-ups 2026/27</h3>
<ul>
<li><strong>Christmas light-up:</strong> 19 to 25 December 2026. <strong>Winter light-up:</strong> 9 January to 28 February 2027. Both 17:30 to 20:30.</li>
<li>During the light-up hours: adults 300 yen, primary and junior high school pupils 100 yen; parking free.</li>
<li>The last Sarubobo Bus back reaches the Bus Terminal at 17:25, so after a light-up walk back (20 to 30 minutes) or take a taxi.</li>
</ul>
""" + sources(["hidanosato", "hjsato", "nohicity", "nohiticket", "htawinter"], "")

BEEF = """<h2 id="hida-beef">Hida beef</h2>
<ul>
<li>Takayama City: &ldquo;&lsquo;Hida-gyu&rsquo; (Hida Beef) is the specific name given to beef from a black-haired Japanese cattle breed, that has been raised in Gifu Prefecture for at least 14 months.&rdquo; To carry the name it must be graded A or B for yield and 5, 4 or 3 for firmness and texture; other grades are called &ldquo;Hida Wagyu&rdquo;.</li>
<li>&ldquo;The unique quality of Hida-gyu is its beautiful marbling.&rdquo; The brand goes back to a bull named Yasufuku, in 1981.</li>
<li>The tourism association describes it as fine-grained and tender, with net-like marbling and a rich flavour, served as steak and also in burgers, soba and sushi. The city lists sirloin and fillet steaks, and thin slices for sukiyaki, shabu-shabu and yakiniku.</li>
<li>Ask at a tourist information office for places to eat it.</li>
</ul>
""" + sources(["hjbeef", "htabeef"], "")

WINTER = """<h2 id="winter">Takayama in winter</h2>
<ul>
<li>Takayama sits on a plateau, 573 metres above sea level, and the city says it &ldquo;snows a lot and is very cold in the winter&rdquo;. From December to February a warm coat is essential, with gloves and a hat, and the city strongly recommends non-skid boots. Snow can start in November; March is still chilly.</li>
<li><strong>Walking:</strong> the tourism association asks you to avoid heels: roads are cleared after heavy snow but can be icy. Wear boots or trekking shoes with grippy soles.</li>
<li><strong>Driving:</strong> driving on snowy or icy roads with normal tyres is against the law. The tourism association says winter tyres are needed from mid-November to late April coming from the Tokyo side, and from late November to early April from the Kansai and Nagoya side.</li>
<li><strong>Buses:</strong> Nohi Bus (30 November 2026) expects heavy traffic and crowding over the winter holidays and warns that the Matsumoto and Shinjuku lines may be badly delayed by congestion on a detour of National Route 158. Allow extra time.</li>
<li><strong>Trains:</strong> every Hida seat is reserved from 25 December 2026 to 5 January 2027.</li>
<li><strong>Bears:</strong> the city reports many bear sightings in Takayama City in recent years: please be careful.</li>
</ul>
<h3>Winter events 2026/27</h3>
<ul>
<li><strong>Nakabashi light-up:</strong> 1 December 2026 to 15 March 2027, 16:30 to 21:30, around the Nakabashi bridge, 15 minutes on foot from the East Exit.</li>
<li><strong>Hida no Sato light-ups:</strong> 19 to 25 December 2026, and 9 January to 28 February 2027, 17:30 to 20:30.</li>
<li><strong>Hyotenka no Mori</strong> (the Subzero Forest, about an hour by car): 1 January to 28 February 2027, lit from sunset to 21:00. A Nohi light-up bus runs from 9 January to 23 February 2027: 17:10 from the Takayama Nohi Bus Center, back at 20:50; adults 3,500 yen, children 1,800 yen.</li>
<li><strong>Fukuji Onsen ice columns (Aodaru):</strong> late December to late March, 17:00 to 22:00, free; 1 hour 10 minutes by bus from the station.</li>
<li><strong>Nijuyokka-ichi:</strong> a crafts fair on 24 January every year since 1872, on a street closed to traffic.</li>
<li><strong>Sake brewery visits:</strong> early January to late February (see the old town).</li>
<li><strong>Takayama Jinya</strong> lends no slippers in winter and has no heating: bring thick socks.</li>
</ul>
""" + sources(["hjclimate", "hta", "nohinotice", "touristpass", "hjbears", "htawinter", "hjevents", "hidanosato", "hjsake", "jinya"], "Light-up dates can change: check before you go.")

GERO = """<h2 id="gero">Gero Onsen, a nearby trip</h2>
<ul>
<li>Takayama City: &ldquo;Gero Hot Spring, with a 1,000-year history, is considered one of Japan&rsquo;s Three Great Hot Springs, along with Arima and Kusatsu Hot Springs.&rdquo; The water is simple alkaline. Gero is &ldquo;about an hour south by bus or JR trains&rdquo;.</li>
<li><strong>Train:</strong> the Hida stops at Gero. From Takayama towards Gero, Hida trains leave at 6:45, 8:00, 9:36, 11:35, 12:35, 13:35, 14:46, 15:34, 16:33 and 18:48, with local trains between. Back from Gero to Takayama, Hida trains at 9:27, 10:15, 11:30, 12:29, 13:28, 14:29, 16:29, 17:59, 20:05 and 22:02; the last local train at 22:26.</li>
<li><strong>Bus</strong> (Nohi Bus, no reservation): from the Takayama Bus Terminal at 9:05, 11:05, 12:05, 13:05, 14:05, 15:05, 16:05 and 18:05, plus 8:05, 17:05 and 19:05 on weekdays only (not on weekends, holidays, 13 to 15 August or 29 December to 3 January); about 1 hour 20 minutes to Gero Station, 1,060 yen.</li>
<li><strong>In Gero</strong> (the Gero Onsen Tourism Association): free foot baths around the town and three public bathhouses. The &ldquo;Yumeguri Tegata&rdquo; bath pass, 2,500 yen (junior high school age and up), gives three day-visit baths at member inns within six months, with a towel and a pouch; it is sold at member inns, convenience stores and souvenir shops.</li>
</ul>
""" + sources(["hjgero", "gerospa", "jrctt", "nohigero"], "")

FIRSTLAST = """<h2 id="first-last">First and last trains and buses</h2>
<p>From JR Central&rsquo;s March 2026 timetable (the same every day) and the current Nohi Bus timetables. Check on the day.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>From Takayama</th><th>First</th><th>Last</th></tr></thead>
<tbody>
<tr><td><strong>Train towards Gero, Gifu, Nagoya</strong></td><td>5:23 local to Gifu (track 1); first Hida 6:45, the Hida 2 (track 2)</td><td>Last Hida 18:48, the Hida 20 (track 1); last train 21:50, a local to Mino-Ota</td></tr>
<tr><td><strong>Train towards Toyama</strong></td><td>5:30 local to Inotani</td><td>Last Hida to Toyama 17:18 (the Hida 13); last train 22:52, a local to Sakakami</td></tr>
<tr><td><strong>Bus to Shirakawa-go</strong></td><td>7:20 (reservation)</td><td>17:50 (19:00 on weekdays)</td></tr>
<tr><td><strong>Bus to Kanazawa</strong></td><td>Not confirmed</td><td>16:30 (arrives 18:45)</td></tr>
<tr><td><strong>Bus to Toyama</strong></td><td>Not confirmed</td><td>14:30 (arrives 16:50)</td></tr>
<tr><td><strong>Bus to Tokyo (Shinjuku)</strong></td><td>6:30</td><td>15:00 (arrives 20:45); 17:10 only on set dates</td></tr>
<tr><td><strong>Bus to Matsumoto</strong></td><td>6:50</td><td>16:50 (arrives 19:23)</td></tr>
<tr><td><strong>Town buses</strong></td><td>7:30 (Machinami, weekdays)</td><td>Takumi 16:50; Machinami and Sarubobo 17:00</td></tr>
</tbody></table></div>
<ul>
<li><strong>Last ways back to Takayama:</strong> the last Hida from Nagoya leaves at 20:17 (the Hida 19, at Gero 22:02; its arrival time was not on the pages we read). The last bus from Shirakawa-go leaves at 17:30, from Kanazawa at 16:00, from Shinjuku at 16:05 (arrives 21:50) and from Matsumoto at 17:45 (arrives 20:18).</li>
</ul>
""" + sources(["jrctt", "nohishira", "nohihighway", "nohicity"], "Times change: check your train or bus.")

HELP = """<h2 id="help">Help: emergencies, doctors, tourist offices</h2>
<ul>
<li><strong>Emergency:</strong> <a href="tel:119">119</a> for an ambulance or fire, <a href="tel:110">110</a> for the police. (An older page on the city&rsquo;s English site prints other numbers: they are wrong. Use 119 and 110.)</li>
<li><strong>Japan Visitor Hotline</strong> (JNTO): <a href="tel:+815038162787">050-3816-2787</a>, 24 hours, every day, in English, Chinese and Korean, for accidents, illness and disasters.</li>
<li><strong>If you are ill or injured</strong> (Takayama City): ask the staff where you are staying; they will check which hospitals can see you. The city names the Japanese Red Cross Takayama Hospital and Kumiai Kosei Hospital, and says to expect at least 60,000 yen in medical fees there, paid in person at the time of treatment (credit cards accepted), even if you have travel insurance. A first visit without a referral adds a fee, unless you came by ambulance. Bring your passport, cash or a card, and the medicines you take. Prescriptions from abroad cannot be used in Japan.</li>
<li>Ambulances are only for serious illness or injury, and not for the trip back from hospital.</li>
<li><strong>Tourist help:</strong> the Hida Takayama Tourist Information Office, <a href="tel:+81577325328">+81-577-32-5328</a> (English and Japanese); the Hida Takayama Tourism and Convention Association, <a href="tel:+81577361011">0577-36-1011</a> (closed 31 December to 3 January).</li>
<li><strong>Buses:</strong> Nohi Bus, <a href="tel:+81577321160">+81-577-32-1160</a> (English available). <strong>Trains:</strong> JR Central&rsquo;s service desk, <a href="tel:+815037723910">050-3772-3910</a>.</li>
<li><strong>Police box:</strong> in front of the station, by the Nohi Bus Center. In an emergency, call 110.</li>
<li><strong>Disasters:</strong> the city points to JNTO&rsquo;s &ldquo;Important Notice&rdquo; pages.</li>
</ul>
""" + sources(["basics", "hjmanners", "hjmedical", "hjtic", "hta", "hjtransport", "jrcstation"], "")

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Takayama Station Pocket Guide: no app, works offline</h3>
<p>Which exit, lockers and bags, cash, the buses to Shirakawa-go, Kanazawa and Tokyo, the town buses, the Hida trains and the New Year reserved-seat period, the old town&rsquo;s rules, the morning markets, Takayama Jinya and Hida no Sato, and Japanese phrases for staff, on one page that works with no signal. Add the Takayama Station Pocket Guide to your Home Screen first. Then open it from the icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/takayama-pocket?src=art_takayama" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Open the Takayama Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>"""

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 1 December 2026 against JR Central (timetables, station pages and the Tourist Pass site), the Japan Rail Pass site, JNTO, Takayama City, the Hida Takayama Tourism and Convention Association, Nohi Bus, Takayama Jinya, Hida no Sato, Sakurayama Hachimangu Shrine, the two morning markets and the Gero Onsen Tourism Association. Where an official page did not tell us something (an ATM near the station, the Hida&rsquo;s arrival times and fares, reserved and non-reserved cars outside New Year, the times from Osaka and Kyoto, IC cards at Takayama, the police box&rsquo;s number) we say so and tell you who to ask, instead of guessing. Where official pages disagree (market hours, walking times, the Bus Center&rsquo;s hours) we give both. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>1 Dec 2026:</strong> first version: the station and the Bus Center, lockers, bags and cash, the Hida and the highway buses, Shirakawa-go and Kanazawa, the town buses, the old town, the markets, Takayama Jinya, the festival, Hida no Sato, Hida beef, winter, Gero, first and last trains and buses, and help.</li>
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
    + _card("Kanazawa Station Guide 2026", "Which exit, lockers and bag delivery, the buses to the sights, and the trains from Tokyo, Kyoto and Osaka.", "/blog/kanazawa-station-guide", "Station Guide")
    + _card("Shirakawa-go 2026/27", "The buses from Kanazawa and Takayama, booking, the village&rsquo;s rules, what to see and the 2027 light-up.", "/blog/shirakawa-go", "Destination Guide")
    + _card("Japan Travel &amp; Packing Guide 2026", "Visa, seasons, rail passes, cash, etiquette and what to pack for Japan.", "/blog/japan-travel-packing-guide", "Destination Guide")
    + '    </div>\n</div>')
HERO_URL = None   # no photo: a plain dark title card, as the New Chitose guide (w70)

# ---- Klook placements: none on this page (D46: no new Klook links). KLK stays empty, so klp() renders nothing.
KLK = {}


def klp(key, text):
    link = KLK.get(key, "")
    if not link:
        return ""
    return ('<p data-ps-placement="%s">%s, a partner link. Check the listing for the current price and terms: '
            '<a href="%s" target="_blank" rel="nofollow noopener sponsored">see the listing</a>.</p>' % (key, text, link))
KL_ROWS = []
KLOOK_TRANSPORT = ""

POCKET_BAR = """<style>
#psPocketBar{display:none}
@media (max-width:820px){
#psPocketBar{position:fixed;left:0;right:0;bottom:0;z-index:90;display:flex;align-items:center;gap:10px;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:#1a1a3e;color:#fff;box-shadow:0 -6px 20px rgba(15,15,35,.25);transform:translateY(110%);transition:transform .25s ease-out;visibility:hidden}
#psPocketBar.on{transform:none;visibility:visible}
#psPocketBar .t{flex:1;min-width:0;line-height:1.25;font-size:15px}
#psPocketBar .t b{display:block;font-size:16px}
#psPocketBar .t span{color:#C9D1F0;font-size:13px}
#psPocketBar a.go{flex:none;background:#00C9A7;color:#0f0f23;font-weight:800;font-size:16px;text-decoration:none;border-radius:12px;padding:12px 16px;min-height:44px;display:flex;align-items:center}
#psPocketBar button.x{flex:none;background:none;border:0;color:#fff;font-size:26px;line-height:1;width:44px;height:44px;cursor:pointer;opacity:.8}
html.ps-pb body{padding-bottom:84px}
}
@media (prefers-reduced-motion:reduce){#psPocketBar{transition:none}}
@media print{#psPocketBar{display:none!important}}
</style>
<div id="psPocketBar" role="region" aria-label="Takayama Station Pocket Guide">
<div class="t"><b>Get the Takayama Station Pocket Guide</b><span>No app, no sign-up. Works offline in the station.</span></div>
<a class="go" href="/takayama-pocket?src=bar">Get it</a>
<button type="button" class="x" aria-label="Hide this message">&times;</button>
</div>
<script>
(function(){
  var bar=document.getElementById('psPocketBar'); if(!bar) return;
  var KEY='psPocketBar', DAYS=30, shown=false;
  function ls(k,v){ try{ if(v===undefined) return localStorage.getItem(k); localStorage.setItem(k,v); }catch(e){} return null; }
  function ev(a){ try{ if(window.gtag) gtag('event','pocket_prompt',{event_category:'engagement',action:a,page_path:location.pathname}); }catch(e){} }
  var mq=window.matchMedia&&window.matchMedia('(max-width: 820px)');
  if(!mq||!mq.matches) return;
  if(window.navigator.standalone) return;
  var last=parseInt(ls(KEY)||'0',10); if(last&&Date.now()-last<DAYS*864e5) return;
  var hold=document.getElementById('save-offline'), inView=false;
  function paint(){
    var want=(window.pageYOffset||document.documentElement.scrollTop)>500&&!inView;
    if(want&&!shown){ shown=true; ev('view'); }
    bar.classList.toggle('on',want);
    document.documentElement.classList.toggle('ps-pb',want);
  }
  if(hold&&'IntersectionObserver' in window){ new IntersectionObserver(function(en){ inView=en[0].isIntersecting; paint(); }).observe(hold); }
  window.addEventListener('scroll',paint,{passive:true}); paint();
  bar.querySelector('.go').addEventListener('click',function(){ ev('open'); ls(KEY,String(Date.now())); });
  bar.querySelector('.x').addEventListener('click',function(){ ev('dismiss'); ls(KEY,String(Date.now())); bar.classList.remove('on'); document.documentElement.classList.remove('ps-pb'); window.removeEventListener('scroll',paint); });
})();
</script>"""

# ---- GetYourGuide box: tours and tickets for a search on Takayama (partner D7IXONS, its own cmp so clicks can be told apart).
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

GYG_Q = "takayama"
GYG_CMP = "ps-takayama-station-gyg"
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-takayama-station").replace("__HEAD__", "Tours and tickets in Takayama")
           .replace("__BLURB__", "Popular tours and tickets in Takayama, as listed by our partner. Check what is included, and the meeting point, before you book.")
           .replace("__MORE__", "See more tours and tickets in Takayama")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", "Takayama").replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (1 Dec 2026). Our own words, no partner name; outside the box, so the
#      row stays if the widget does not load.
GYG_PICKS_PID = "gyg-takayama-station-picks"
GYG_PICKS = [("Takayama walking and food tours", "takayama walking tour"),
             ("Shirakawa-go day trips from Takayama", "shirakawa-go day trip from takayama")]
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">Popular from Takayama</strong> (partner link): %s</p>') % (
    GYG_PICKS_PID, " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-takayama-station-%d" % (quote(q), GYG_PARTNER, n)), lab)
        for n, (lab, q) in enumerate(GYG_PICKS, 1)))

# ---- no Shinkansen tickets box on this page: the Hida is a limited express, not a Shinkansen (1 Dec 2026)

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
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published December 1, 2026 · Last updated December 2026 · Facts checked 1 Dec 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    WARN_CSS,
    '<p>Takayama Station is the stop for Hida Takayama on the Limited Express Hida from Nagoya, about 2 hours 20 minutes away, and the Takayama Nohi Bus Center '
    'beside it is where the buses to Shirakawa-go, Kanazawa and Tokyo start. This guide puts the official facts in one place: which exit, lockers, bags and cash, '
    'the trains and buses with their first and last times, the New Year reserved-seat period on the Hida, the town buses, and the old town, the morning markets, '
    'Takayama Jinya, the festival floats and Hida no Sato.</p>',
    toc_html,
    QUICK,
    LAYOUT,
    STATION,
    airalo,
    STATION2,
    THERE,
    SHIRAKAWA,
    AROUND,
    OLDTOWN,
    MARKETS,
    JINYA,
    FESTIVAL,
    SATO,
    GYG_BOX,
    GYG_PICKS_ROW,
    BEEF,
    WINTER,
    GERO,
    FIRSTLAST,
    HELP,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Planning more of Japan?</strong> Our <a href="/blog/japan-travel-packing-guide">Japan travel and packing guide</a> covers what to pack, rail passes, etiquette and a budget breakdown. '
    'Going on to Shirakawa-go or Kanazawa? See our <a href="/blog/shirakawa-go">Shirakawa-go guide</a> and <a href="/blog/kanazawa-station-guide">Kanazawa Station guide</a>.\n</div>',
    "<!-- FIRST-HAND NOTES: add notes and photos from a visit to Takayama Station here -->",
    share,
    faq_html(),
    CTA,
    ABOUT,
    RELATED,
    POCKET_BAR,
])
# one Sources list before the FAQ instead of a note under each section (as w95), names only (D59)
_src_keys = []
def _gather(m):
    for k in m.group(1).split():
        if k not in _src_keys:
            _src_keys.append(k)
    rest = m.group(2).split(CHECKED, 1)[1].strip() if CHECKED in m.group(2) else m.group(2).strip()
    return '<p class="ps-note">%s</p>' % rest if rest else ""
BODY = re.sub(r'<p class="ps-note" data-src="([^"]*)">(.*?)</p>\n?', _gather, BODY, flags=re.S)
if "data-src=" in BODY or len(_src_keys) < 30:
    die("source notes not gathered (%d sources)" % len(_src_keys))
SOURCES = ('<h2 id="sources">Sources</h2>\n<p>Every fact on this page comes from the official sources below, '
           'read on 1 December 2026. Timetables, fares and opening hours change, so check on the day.</p>\n'
           + '<details class="ps-srcbox"><summary>Show all %d official sources</summary>\n<ul class="ps-sources">\n' % len(_src_keys)
           + "".join("<li>%s</li>\n" % esc(SRC[k]) for k in _src_keys) + "</ul></details>")
_faq = BODY.index('<h2 id="faq">')
BODY = BODY[:_faq] + SOURCES + "\n\n" + BODY[_faq:]
# hero button: a quiet way into the Pocket Guide from the top of the article (as w71)
HERO_CTA = ('        <div style="margin:48px 0 0;text-align:center;">'
            '<a href="/takayama-pocket?src=hero" onclick="try{window.gtag&&gtag(\'event\',\'pocket_prompt\',{event_category:\'engagement\',action:\'open_hero\',page_path:location.pathname});}catch(e){}" '
            'style="display:inline-flex;align-items:center;gap:12px;background:#00C9A7;color:#0f0f23;text-align:left;padding:12px 14px 12px 20px;width:340px;max-width:100%;box-sizing:border-box;border-radius:12px;text-decoration:none;min-height:44px;box-shadow:0 6px 18px rgba(0,0,0,.28);line-height:1.2;">'
            '<span style="flex:1;min-width:0;text-align:left;">'
            '<span style="display:block;font-weight:700;font-size:0.8rem;opacity:0.8;">Save to your phone</span>'
            '<span style="display:block;font-weight:800;font-size:1.05rem;margin-top:2px;">Takayama Station Pocket Guide</span>'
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, 1 Dec 2026)
    __import__("hero_scene").scene("old-town-dusk"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Station Guide • Japan · Published 1 Dec 2026 · __READ__ min read</div>',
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
for _dom, _nm in (("p.sakuramobile.jp", "Sakura_Mobile"), ("japan-bullettrain.com", "Japan_Bullet_Train"), ("klook.tpo.lu", "Klook"),
                  ("radicalstorage.tpo.lu", "Radical_Storage")):
    if "'%s'" % _dom not in page:
        page = page.replace("'klook.tpx.li': 'Klook',", "'%s': '%s',\n        'klook.tpx.li': 'Klook'," % (_dom, _nm), 1)
    if "'%s'" % _dom not in page:
        die("could not add %s to the affiliate click map" % _dom)


_vis = re.sub(r"<script[^>]*>.*?</script>", "", page, flags=re.S)
for _bad in ("Kenrokuen", "Higashi Chaya", "Tsuzumi", "Loop Bus", "Hakata", "kanazawa-pocket", "Omicho", "Komatsu", "yatai stall"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover Kanazawa or Hakata text in the Takayama Station article: %r" % _bad)
# hida.jp's wrong emergency numbers must never be copied (docs/research/takayama-sources.md, Help)
if re.search(r"\b(?:Dial )?(?:199|100) for (?:an ambulance|the police)", _vis) or 'href="tel:199"' in page or 'href="tel:100"' in page:
    die("the wrong emergency numbers from hida.jp are on the page")
if "hidanosato-tpo" in page:
    die("the old Hida no Sato domain is named on the page")
# D59: no outbound links except partner links (w97 checks the whole site too)
_PARTNER_HOSTS = ("japan-bullettrain.com", "getyourguide.com", "airalo", "tpx.li", "tpo.lu", "tp.media", "safetywing.com", "welcomepickups.com",
                  "packsmartapp.com", "wa.me", "whatsapp.com", "twitter.com", "x.com", "facebook.com", "linkedin.com", "pinterest.com", "instagram.com", "youtube.com", "trip.com",   # (our own social profiles, D62: w128; w97 checks the exact URLs)
                  "sakuramobile.jp", "tourradar.com")
for _h in re.findall(r'<a\b[^>]*\bhref="https?://([^/"]+)', page):
    if not any(p in _h for p in _PARTNER_HOSTS):
        die("outbound link that is not a partner link (D59): " + _h)

# every partner link on the page sends the referrer and is labelled sponsored (w72 checks this too)
for _a in re.findall(r'<a [^>]*href="https?://(?:www\.)?(?:japan-bullettrain\.com|getyourguide\.com|[a-z.]*airalo|airalo\.tpx\.li|[a-z.]*tpx\.li|[a-z.]*tpo\.lu)[^"]*"[^>]*>', page):
    _rel = re.search(r'rel="([^"]*)"', _a)
    if not _rel or not {"nofollow", "noopener", "sponsored"} <= set(_rel.group(1).split()) or "noreferrer" in _rel.group(1):
        die("partner link without rel=\"nofollow noopener sponsored\": %s" % _a[:160])
for _pid in ("gyg-takayama-station", "gyg-takayama-station-picks", "airalo-takayama-station"):
    if len(re.findall(r'(?<!\[)data-ps-placement="%s"' % re.escape(_pid), page)) != 1:   # not the box's own querySelector
        die("placement %s not on the page exactly once" % _pid)
_hrefs = " ".join(re.findall(r'href="([^"]*)"', page)).lower() + " ".join(re.findall(r'data-ps-placement="([^"]*)"', page))
for _no in ("pickups-", "radicalstorage", "klook", "discovercars", "economybookings", "japan-bullettrain", "jw-shinkansen"):   # links and placements only (the click map names them all)
    if _no in _hrefs:
        die("unexpected partner block on the Takayama page: " + _no)
if page.count('<table class="checklist-table">') < 10:
    die("tables must use class checklist-table (%d)" % page.count('<table class="checklist-table">'))
if len(DESC) > 160:
    die("description longer than 160 characters (%d)" % len(DESC))
# ---- Takayama Station Pocket Guide: standalone page + service worker + manifest (works offline once visited)
POCKET_PATH = "/takayama-pocket"
THEME = "#8a3b2a"   # old wood and the red Nakabashi bridge, one colour per guide
GUIDE_ID = "takayama"
AIRPORT_CODE = "TAKAYAMA"
GA_ID = "G-0C4Z7VVGPE"
AUTO_INSTALL_SHEET = True   # False = never auto-open the install sheet on first visit (the quiet strip stays)
SPONSOR = None              # one labelled slot under the Find tab. Example:
# SPONSOR = {"id": "acme", "brand": "Acme Hotels", "line": "Rooms near the station", "cta": "See offer", "url": "https://example.com/takayama"}
if os.environ.get("PG_SPONSOR_DEMO"):
    SPONSOR = {"id": "demo", "brand": "Demo Brand", "line": "A short line about the offer", "cta": "Learn more", "url": "https://example.com/offer"}
if SPONSOR:
    if not SPONSOR["url"].startswith("https://"):
        die("sponsor url must be https")
    SPONSOR = dict(SPONSOR, url=SPONSOR["url"] + ("&" if "?" in SPONSOR["url"] else "?") + "utm_source=packsmartapp&utm_medium=pocket_guide&utm_campaign=%s_find" % GUIDE_ID)
PG_BOOT = r"""(function(){
  var ID='__GA__', G='__GUIDE__', AP='__AP__', W=window;
  var dbg=/[?&]pgdebug\b/.test(location.search||'');
  function ls(k,v){ try{ if(v===undefined) return localStorage.getItem(k); localStorage.setItem(k,v); }catch(e){} return null; }
  var dnt=(navigator.doNotTrack==='1'||W.doNotTrack==='1'||navigator.globalPrivacyControl===true);
  W.pgDnt=dnt;
  function off(){ return dnt||ls('pgOff')==='1'; }
  var MODE=(navigator.standalone||(W.matchMedia&&W.matchMedia('(display-mode: standalone)').matches))?'app':'web';
  W.dataLayer=W.dataLayer||[]; function gt(){ W.dataLayer.push(arguments); }
  var loaded=false;
  function loadGA(){
    if(loaded||off()||!navigator.onLine) return; loaded=true;
    var cfg={transport_type:'beacon',allow_google_signals:false,allow_ad_personalization_signals:false,page_title:'Pocket Guide: '+G};
    if(dbg) cfg.debug_mode=true;
    gt('js',new Date()); gt('config',ID,cfg);
    var s=document.createElement('script'); s.async=true; s.src='https://www.googletagmanager.com/gtag/js?id='+ID; document.head.appendChild(s);
  }
  function qread(){ try{ return JSON.parse(ls('pgQ')||'[]'); }catch(e){ return []; } }
  function flush(){
    if(off()||!navigator.onLine) return; var a=qread(); if(!a.length) return; ls('pgQ','[]'); loadGA();
    var now=Date.now(); a.forEach(function(x){ if(!x||now-x.t>7*864e5) return; var p=x.p||{}; p.queued=1; p.age_min=Math.round((now-x.t)/6e4); gt('event',x.n,p); });
  }
  W.pgTrack=function(n,p){
    if(off()) return;
    p=p||{}; p.guide=G; p.airport=AP; p.mode=MODE;
    for(var k in p){ if(typeof p[k]==='string') p[k]=p[k].replace(/\s+/g,' ').trim().slice(0,100); }
    if(dbg||W.__pgTest){ (W.__pgLog=W.__pgLog||[]).push({n:n,p:p,online:navigator.onLine}); if(dbg&&W.console) console.log('[pg]',n,p); }
    if(!navigator.onLine){ var a=qread(); a.push({n:n,p:p,t:Date.now()}); ls('pgQ',JSON.stringify(a.slice(-60))); return; }
    loadGA(); flush(); gt('event',n,p);
  };
  W.addEventListener('online',flush);
  var errs=0; W.addEventListener('error',function(e){ if(errs++<3) W.pgTrack('pg_error',{msg:String(e&&e.message||'error')}); });
})();"""
PG_BOOT = PG_BOOT.replace("__GA__", GA_ID).replace("__GUIDE__", GUIDE_ID).replace("__AP__", AIRPORT_CODE)

PG_HOOKS = r"""/* analytics: taps only (see PG_BOOT). One delegated listener, so tiles need no code of their own. */
  var AUTO_INSTALL_SHEET=__AUTO__;
  var instVia='help';
  function tabNow(){ var p=document.querySelector('.panel:not([hidden])'); return p?p.id.replace('p-',''):''; }
  function whereNow(){ return ((!sheet.hidden&&shT.textContent)||tabNow()).replace(/^[^A-Za-z0-9]+/,''); }
  function bare(h){ return String(h||'').replace(/^www\./,''); }
  function linkEv(a){
    var h=a.getAttribute('href')||''; if(!h||h.charAt(0)==='#'||a.hasAttribute('data-sp')) return;
    if(/^tel:/i.test(h)){ var d=h.replace(/^tel:/i,'').replace(/[^0-9+]/g,''); var nm={'119':'fire_ambulance','110':'police','+815038162787':'visitor_hotline','+81577325328':'tourist_info','+81577361011':'nakabashi_info','+81577321160':'nohi_bus','+81577321688':'bus_booking','+815037723910':'jr_central','+81577320643':'jinya','+81577344711':'hida_no_sato','+81762340123':'hokutetsu_booking'}; pgTrack('pg_call',{dest:nm[d]||d,where:whereNow()}); return; }
    if(/^mailto:/i.test(h)) return;
    if(/(^|\s)sponsored(\s|$)/.test(a.getAttribute('rel')||'')){ pgTrack('pg_partner',{partner:a.textContent,host:a.hostname,where:whereNow()}); return; }
    if(a.hostname&&bare(a.hostname)!==bare(location.hostname)&&a.hostname!=='packsmartapp.com'){ pgTrack('pg_outbound',{host:a.hostname,where:whereNow()}); return; }
    pgTrack('pg_internal',{path:a.pathname,where:whereNow()});
  }
  document.addEventListener('click',function(e){
    var el=e.target&&e.target.closest?e.target.closest('a,button'):null; if(!el) return;
    if(el.tagName==='A'){ linkEv(el); return; }
    var id=el.id||'', tab=tabNow(), tx;
    if(el.getAttribute('role')==='tab'&&el.getAttribute('data-tab')){ pgTrack('pg_tab',{tab:el.getAttribute('data-tab')}); return; }
    if(el.classList.contains('tile')){
      if(el.classList.contains('more')){ pgTrack('pg_slide',{tab:tab,to:el.classList.contains('pgnext')?'more':'back'}); return; }
      tx=el.querySelector('.tx'); var lab=el.getAttribute('data-id')||(tx?tx.textContent:'');
      if(el.closest('#askTiles')) pgTrack('pg_phrase',{cat:askCat,item:lab});
      else pgTrack('pg_tile',{tab:tab,item:lab,terminal:term});
      return;
    }
    if(el.hasAttribute('data-t')&&el.closest('.seg')){ pgTrack('pg_terminal',{terminal:el.getAttribute('data-t'),from:tab}); return; }
    if(el.hasAttribute('data-c')&&el.closest('#askCats')){ pgTrack('pg_phrase_cat',{cat:el.getAttribute('data-c')}); return; }
    if(el.hasAttribute('data-d')){ pgTrack('pg_dep_view',{view:el.getAttribute('data-d')}); return; }
    if(el.classList.contains('stp')){ tx=el.querySelector('b'); pgTrack('pg_step',{tab:tab,step:tx?tx.textContent:'',done:el.getAttribute('aria-pressed')==='true'?1:0}); return; }
    if(id==='playJp'){ var en=shB.querySelector('.en2'); pgTrack('pg_play',{item:en?en.textContent:''}); return; }
    if(id==='shareBtn'){ pgTrack('pg_share',{}); return; }
    if(id==='instGo'){ pgTrack('pg_install_tap',{}); return; }
    if(id==='instLater'){ pgTrack('pg_install_later',{}); return; }
    if(id==='instDone'){ pgTrack('pg_install_claimed',{}); return; }
  });
  (function(){
    var n=parseInt(flag('pgVisits')||'0',10)+1; flag('pgVisits',String(n));
    var sp=new URLSearchParams(location.search), src=(sp.get('src')||'').replace(/[^a-z0-9_-]/gi,'').slice(0,20);
    if(src&&!flag('pgSrc')) flag('pgSrc',src);
    var ref=''; try{ if(document.referrer){ var rh=bare(new URL(document.referrer).hostname); ref=(rh===bare(location.hostname)||rh==='packsmartapp.com')?'packsmartapp.com':rh; } }catch(e){}
    pgTrack('pg_open',{os:isIOS?'ios':isAnd?'android':'desktop',src:src,src_first:flag('pgSrc')||'',ref:ref,visit:Math.min(n,20),online:navigator.onLine?1:0,lang:(navigator.language||'').slice(0,5).toLowerCase()});
    if(standalone&&!flag('pgApp')){ flag('pgApp','1'); pgTrack('pg_first_app_open',{os:isIOS?'ios':isAnd?'android':'desktop'}); }
  })();
  /* transparency line + off switch */
  (function(){
    var po=$('pgOpt'); if(!po) return;
    function paintOpt(){ if(window.pgDnt){ po.textContent='Counting is off (your browser asks sites not to track).'; po.removeAttribute('href'); } else { po.textContent=flag('pgOff')==='1'?'Turn counting back on':'Turn off counting'; } }
    po.addEventListener('click',function(e){ e.preventDefault(); if(window.pgDnt) return; if(flag('pgOff')==='1'){ flag('pgOff','0'); } else { flag('pgOff','1'); flag('pgQ','[]'); } paintOpt(); });
    paintOpt();
  })();
  /* the one sponsor slot (off unless SPONSOR is set in the generator) */
  (function(){
    var SP=__SPONSOR__, box=$('sponsor'); if(!SP||!box||!/^https:\/\//.test(SP.url)) return;
    var a=document.createElement('a'); a.href=SP.url; a.target='_blank'; a.rel='sponsored nofollow noopener'; a.className='spon-a'; a.setAttribute('data-sp','1');
    var l=document.createElement('span'); l.className='spon-l'; l.textContent='Sponsor';
    var b=document.createElement('b'); b.textContent=SP.brand;
    var s=document.createElement('span'); s.className='spon-t'; s.textContent=SP.line;
    var c=document.createElement('span'); c.className='spon-c'; c.textContent=SP.cta||'Learn more';
    a.appendChild(l); a.appendChild(b); a.appendChild(s); a.appendChild(c); box.appendChild(a);
    function vis(){ box.hidden=!navigator.onLine; } vis(); window.addEventListener('online',vis); window.addEventListener('offline',vis);
    a.addEventListener('click',function(){ pgTrack('pg_sponsor_click',{brand:SP.id,slot:'find_bottom'}); });
    if('IntersectionObserver' in window){ var seen=false; new IntersectionObserver(function(en){ if(en[0].isIntersecting&&!seen&&!box.hidden){ seen=true; pgTrack('pg_sponsor_view',{brand:SP.id,slot:'find_bottom'}); } },{threshold:0.5}).observe(box); }
  })();
  """
PG_HOOKS = PG_HOOKS.replace("__AUTO__", "true" if AUTO_INSTALL_SHEET else "false").replace("__SPONSOR__", json.dumps(SPONSOR).replace("</", "<\\/") if SPONSOR else "null")


POCKET_CSS = """
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html{-webkit-text-size-adjust:100%;height:100%}
body{margin:0;height:100%;height:100dvh;display:flex;flex-direction:column;overflow:hidden;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;font-size:18px;line-height:1.5;color:#0f0f23;background:#EEF3F4;--tabh:calc(64px + env(safe-area-inset-bottom))}
.top{flex:none;background:linear-gradient(135deg,#1a1a3e 0%,#0f0f23 55%,#a33a2c 140%);color:#fff;padding:calc(10px + env(safe-area-inset-top)) 16px 12px;display:flex;justify-content:space-between;align-items:center;gap:10px;border-bottom:3px solid #00C9A7}
.top strong{display:block;font-size:1.15rem;line-height:1.2}
.top .by{display:block;font-size:0.78rem;color:#B9C3E6;margin-top:2px}
.status{flex:none;font-size:0.8rem;font-weight:700;border-radius:20px;padding:5px 11px;background:rgba(255,255,255,.16);color:#fff;white-space:nowrap}
.status.saved{background:#00C9A7;color:#0f0f23}
.status.off{background:#FFB84D;color:#3a2400}
.panels{flex:1;min-height:0;overflow-y:auto;-webkit-overflow-scrolling:touch;padding-bottom:12px}
.panel{max-width:560px;margin:0 auto;padding:12px 14px 4px}
.panel[hidden]{display:none}
.seg-h{font-weight:700;font-size:0.95rem;color:#333;margin:2px 2px 8px}
.seg{display:grid;grid-template-columns:repeat(2,1fr) .8fr;gap:8px}
.seg button{font:inherit;min-height:54px;border:2px solid #D5DCE0;background:#fff;color:#0f0f23;border-radius:14px;cursor:pointer;padding:4px 2px;line-height:1.1;display:flex;flex-direction:column;align-items:center;justify-content:center}
.seg button small{font-size:0.7rem;font-weight:600;color:#666}
.seg button b{font-size:1.05rem}
.seg button.txt{font-weight:700;font-size:0.95rem}
.seg button[aria-pressed="true"]{background:#1a1a3e;border-color:#1a1a3e;color:#fff;box-shadow:0 3px 0 #00C9A7}
.seg button[aria-pressed="true"] small{color:#B9C3E6}
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:6px}
.tile{font:inherit;display:flex;align-items:center;gap:10px;min-height:64px;padding:8px 10px;border-radius:16px;border:2px solid #E1E8EB;background:#fff;color:#0f0f23;cursor:pointer;text-align:left;box-shadow:0 2px 0 rgba(15,15,35,.06)}
.tile:active{transform:translateY(1px)}
.tile .ic{flex:none;width:42px;height:42px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:1.65rem;background:#D9F7EF}
.tile.c1 .ic{background:#FDE4E9}
.tile.c2 .ic{background:#E6E6F5}
.tile .tx{font-weight:700;font-size:1rem;line-height:1.2}
.hint{margin:8px 2px 0;font-size:0.82rem;color:#555;text-align:center}
#sponsor{margin:12px 0 0}
#sponsor[hidden]{display:none}
.spon-a{display:block;text-decoration:none;color:inherit;border:1px solid #e3e3ea;border-radius:12px;padding:10px 12px;background:#fff}
.spon-l{display:block;font-size:0.68rem;letter-spacing:0.06em;text-transform:uppercase;color:#666;margin-bottom:2px}
.spon-a b{display:block;font-size:0.95rem;color:#1a1a3e}
.spon-t{display:block;font-size:0.85rem;color:#444;margin-top:2px}
.spon-c{display:inline-block;margin-top:6px;font-size:0.85rem;font-weight:600;color:#1a1a3e;text-decoration:underline}
.card{background:#fff;border-radius:16px;padding:14px 16px;margin:0 0 10px;border:2px solid #E1E8EB}
.card h2{margin:0 0 6px;font-size:1.1rem}
.card p{margin:0 0 6px}
.small{font-size:0.82rem;color:#555}
.tmap{display:flex;flex-direction:column}
.seg2{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:0 0 10px}
.seg2 button{font:inherit;font-weight:800;font-size:0.95rem;min-height:46px;border:2px solid #D5DCE0;background:#fff;color:#0f0f23;border-radius:14px;cursor:pointer}
.seg2 button[aria-pressed="true"]{background:#1a1a3e;border-color:#1a1a3e;color:#fff;box-shadow:0 3px 0 #00C9A7}
.sheet a{color:#00776a;font-weight:700}
.tcard{position:relative;display:flex;gap:14px;align-items:center;border-radius:20px;padding:14px 14px;border:2px solid #CDEFE8;background:linear-gradient(135deg,#E6FAF5,#fff 70%);box-shadow:0 3px 0 rgba(15,15,35,.06)}
.tcard h3{margin:0 0 4px;font-size:1.25rem;line-height:1.1}
.tcard.here{border-color:#00A98C;box-shadow:0 0 0 3px rgba(0,201,167,.35)}
.tcard .heretag{display:inline-block;background:#00A98C;color:#fff;font-weight:800;font-size:.78rem;border-radius:20px;padding:2px 10px;margin:0 0 4px}
.tcard .route{font-weight:700;color:#2a2f45;margin-top:6px}
.tlink[hidden]{display:none}
.tcard p{margin:2px 0;font-size:0.95rem;line-height:1.3}
.tcard .tb{min-width:0}
.badge{flex:none;width:54px;height:54px;border-radius:16px;display:flex;align-items:center;justify-content:center;font-size:1.9rem;font-weight:800;color:#fff;background:linear-gradient(135deg,#00C9A7,#0b8f7c);box-shadow:0 3px 0 rgba(0,0,0,.12)}
.t2{border-color:#D3D3EE;background:linear-gradient(135deg,#ECECF9,#fff 70%)}
.t2 .badge{background:linear-gradient(135deg,#34346e,#1a1a3e)}
.t3{border-color:#F6CBD3;background:linear-gradient(135deg,#FDECEF,#fff 70%)}
.t3 .badge{background:linear-gradient(135deg,#E94560,#c92f4a)}
.wing{display:inline-block;font-size:0.72rem;font-weight:800;letter-spacing:.02em;text-transform:uppercase;background:#1a1a3e;color:#fff;border-radius:6px;padding:1px 6px;margin-right:4px;vertical-align:1px}
.stn{display:inline-block;margin-top:6px!important;font-weight:700;color:#0b6b59;background:#fff;border:1.5px solid #BFEADF;border-radius:10px;padding:3px 9px}
.t2 .stn{color:#1a1a3e;border-color:#D3D3EE}
.stn.warn{color:#a3243b;border-color:#F6CBD3}
.tlink.warn{color:#a3243b;border-left-color:#E94560}
.tlink{display:flex;gap:10px;align-items:center;margin:0 0 0 27px;padding:6px 0 6px 20px;border-left:3px dashed #B9C3D0;font-size:0.9rem;font-weight:600;color:#2a2f45;line-height:1.25}
.tlink span:first-child{font-size:1.3rem}
.steps{list-style:none;margin:0;padding:0}
.steps li{margin:0 0 7px}
.stp{font:inherit;width:100%;display:flex;gap:12px;align-items:flex-start;text-align:left;background:#fff;border:2px solid #E1E8EB;border-radius:14px;padding:8px 12px;line-height:1.28;color:#0f0f23;cursor:pointer;box-shadow:0 2px 0 rgba(15,15,35,.05)}
.stp .n{flex:none;width:34px;height:34px;border-radius:50%;background:linear-gradient(135deg,#00C9A7,#0b8f7c);color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;margin-top:1px}
.stp b{display:block;font-size:1.02rem}
.stp .tx{font-size:0.9rem;color:#333}
.stp[aria-pressed="true"]{background:#F1FBF9;border-color:#00C9A7}
.stp[aria-pressed="true"] .n{background:#0b6b59}
.stp[aria-pressed="true"] b::after{content:" · Done";font-size:0.8rem;font-weight:700;color:#0b6b59}
.reset[hidden]{display:none}
.reset{font:inherit;font-size:0.85rem;font-weight:700;color:#0b6b59;background:none;border:0;text-decoration:underline;cursor:pointer;padding:8px 4px;margin:0 0 0 2px}
.lead2{margin:0 2px 8px;font-size:0.9rem;color:#555}
.sheet .jp{font-size:2.1rem;font-weight:800;line-height:1.35;text-align:center;margin:10px 0 6px;color:#0f0f23}
.sheet .rom{font-size:1.15rem;text-align:center;color:#444;margin:0 0 8px}
.sheet .en2{font-size:1.15rem;text-align:center;font-weight:700;margin:0 0 8px;color:#00776a}
.heroline{display:flex;gap:12px;align-items:center;background:linear-gradient(135deg,#1a1a3e,#0f0f23);color:#fff;border-radius:14px;padding:8px 14px;margin:0 0 8px}
.heroline .big2{flex:none;font-size:1.7rem;font-weight:800;line-height:1;color:#00C9A7}
.heroline span{font-size:0.9rem;line-height:1.25}
.sec-h{font-weight:800;font-size:0.95rem;margin:10px 2px 4px;color:#1a1a3e}
#p-help .tiles{grid-template-columns:repeat(2,minmax(0,1fr))}
#p-help .sec-h{margin-top:16px}
.cats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px;margin:10px 0 12px}
.cats button{font:inherit;font-weight:700;font-size:.78rem;line-height:1.1;min-height:58px;padding:6px 2px;border-radius:14px;border:2px solid #DCE3E8;background:#F4F7F8;color:#2a2f45;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;overflow-wrap:break-word;min-width:0}
.cats button .ci{font-size:1.25rem;line-height:1}
.cats button[aria-pressed=true]{background:#1a1a3e;border-color:#1a1a3e;color:#fff}
#p-help .tile{padding:8px;gap:8px}
#p-help .tile .ic{width:38px;height:38px;font-size:1.45rem}
#p-help .tile .tx{font-size:.95rem;min-width:0;overflow-wrap:break-word}
.sheet ul.pl{margin:6px 0 6px 1.1rem;padding:0;font-size:1.05rem}
.sheet ul.pl li{margin:0 0 6px}
.sheet p.n2{margin:6px 0;font-size:1.05rem}
.sheet .sm{font-size:0.85rem;color:#555;margin:6px 0 0}
.tiles .tile:last-child:nth-child(odd){grid-column:1/-1}
.pager{overflow:hidden;margin-top:6px}
.track{display:flex;align-items:flex-start;transition:transform .28s ease}
.tiles.pane{flex:0 0 100%;min-width:0;margin-top:0;visibility:visible}
.tiles.pane.off{visibility:hidden}
.hpane{flex:0 0 100%;min-width:0}
.hpane.off{visibility:hidden;height:0;overflow:hidden}
#p-help .tiles.hnav{grid-template-columns:minmax(0,1fr);margin:2px 0 12px}
@media (max-width:380px){#p-help .tile{padding:7px 6px;gap:6px}#p-help .tile .ic{width:32px;height:32px;font-size:1.25rem}#p-help .tile .tx{font-size:.86rem}}
@media (max-width:340px){#p-help .tile{padding:6px 5px;gap:5px}#p-help .tile .ic{width:26px;height:26px;font-size:1.05rem}#p-help .tile .tx{font-size:.78rem}}
.card.slim{padding:10px 12px}
.quiet{margin-top:18px}
.quiet .card.slim{background:#E8EEF1;border-color:#E8EEF1;padding:8px 12px;margin-bottom:6px}
.quiet .card.slim h2{font-size:.92rem}
.quiet .card.slim p{font-size:.85rem;color:#3d4659}
.quiet .card.slim button.big{padding:7px 12px;font-size:.88rem;border-color:#9DB4BC;background:#fff}
.quiet>.small{margin-top:10px}
.card.slim .row{display:flex;gap:10px;align-items:center}
.card.slim .row>div:first-child{flex:1;min-width:0}
.card.slim h2{font-size:1rem;margin:0 0 2px}
.card.slim p{margin:0;font-size:.9rem}
.card.slim p.small{font-size:.8rem;margin-top:2px}
.card.slim button.big{flex:none;padding:10px 14px;font-size:.95rem}
#p-help .tile.more{padding:4px 12px;gap:8px;min-height:46px;background:#EAF8F4;border:2px solid #BCE8DD;color:#0b6f60}
#p-help .tile.more .ic{width:30px;height:30px;font-size:1.15rem}
#p-help .tile.more .tx{font-size:1rem}
.tiles.pane .tile:last-child:nth-child(odd):not(.more){grid-column:auto}
.tiles .tile.more{grid-column:1/-1;min-height:50px;padding:5px 12px;gap:8px;background:#fff;border:3px solid #00C9A7;box-shadow:none;color:#0b6f60}
.tiles .tile.more .ic{width:36px;height:36px;border-radius:50%;background:#00C9A7;color:#fff;font-weight:900;font-size:1.35rem;line-height:1;justify-content:center}
.tiles .tile.more .tx{font-weight:800;line-height:1.15}
.tiles .tile.more small{display:block;font-weight:700;font-size:.8em;color:#4a5568;margin-top:1px}
.tiles .tile.pgnext{flex-direction:row-reverse;justify-content:space-between}
.tiles.pane .tile:not(.more){flex-direction:row;justify-content:flex-start;text-align:left;min-height:76px;gap:8px;padding:8px 10px}
.tiles.pane .tile:not(.more) .ic{width:42px;height:auto;flex:none;background:transparent;font-size:2.15rem;line-height:1.1}
.tiles.pane .tile:not(.more) .tx{flex:1;min-width:0;text-align:left;line-height:1.15}
.tiles.pane .tile:not(.more).c0{background:linear-gradient(180deg,#F3FDFA,#CFF4EB);border:2px solid #8EE3D2;box-shadow:0 4px 0 #00A98C}
.tiles.pane .tile:not(.more).c1{background:linear-gradient(180deg,#FFF5F7,#FFD9E0);border:2px solid #FFA3B3;box-shadow:0 4px 0 #C93550}
.tiles.pane .tile:not(.more).c2{background:linear-gradient(180deg,#F6F6FF,#DADAF8);border:2px solid #AFAFEE;box-shadow:0 4px 0 #5959BE}
@media (prefers-reduced-motion:reduce){.track{transition:none}}
a{color:#00776a}
a.num{display:flex;align-items:center;gap:12px;text-decoration:none;color:#fff;border-radius:16px;padding:12px 14px;margin:8px 0 0;min-height:60px}
a.num .ni{font-size:1.9rem;line-height:1;flex:none}
a.num .nt{display:flex;flex-direction:column;min-width:0;line-height:1.2}
a.num .nt b{font-size:1rem;font-weight:800}
a.num .nt span{font-size:1.25rem;font-weight:800;overflow-wrap:anywhere}
a.num .nt small{font-size:.85rem;font-weight:600;opacity:.92;margin-top:2px}
a.num.air{background:linear-gradient(135deg,#1a1a3e,#2c2c63);box-shadow:0 3px 0 #0b0b22}
a.num.em{background:linear-gradient(135deg,#E94560,#c92f4a);box-shadow:0 3px 0 #9d2238;margin:0}
a.num.hot{background:linear-gradient(135deg,#00B398,#00897a);box-shadow:0 3px 0 #006b5e}
.numgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin-top:8px}
.numgrid a.num{padding:10px 10px;gap:8px;min-height:56px}
.numgrid a.num .ni{font-size:1.6rem}
.numgrid a.num .nt b{font-size:.9rem}
details.card summary{font-weight:700;font-size:1.05rem;cursor:pointer;min-height:36px;display:flex;align-items:center}
details.card[open] summary{margin-bottom:6px}
button.big{font:inherit;font-weight:700;font-size:1.05rem;background:#fff;border:2px solid #00C9A7;border-radius:12px;padding:12px 18px;cursor:pointer}
.tabs{flex:none;display:grid;grid-template-columns:repeat(5,1fr);background:#fff;border-top:1px solid #D5DCE0;padding-bottom:env(safe-area-inset-bottom);box-shadow:0 -4px 14px rgba(15,15,35,.08);position:relative;z-index:6}
.tabs button{font:inherit;height:64px;border:0;background:none;color:#5a6070;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;font-size:0.74rem;font-weight:700;cursor:pointer;position:relative}
.tabs button span{font-size:1.5rem;line-height:1}
.tabs button[aria-selected="true"]{color:#0b6b59}
.tabs button[aria-selected="true"]::before{content:"";position:absolute;top:0;left:22%;right:22%;height:4px;border-radius:0 0 4px 4px;background:#00C9A7}
.inst-strip{flex:none;display:flex;align-items:center;gap:10px;width:100%;border:0;border-bottom:2px solid #00C9A7;background:#D9F7EF;color:#0f3a33;font:inherit;font-size:0.95rem;line-height:1.25;padding:8px 14px;text-align:left;cursor:pointer;min-height:48px}
.inst-strip[hidden]{display:none}
.inst-strip .ico{font-size:1.4rem;flex:none}
.inst-strip .go{margin-left:auto;flex:none;font-weight:800;background:#1a1a3e;color:#fff;border-radius:20px;padding:6px 14px;font-size:0.9rem}
.istep{list-style:none;margin:12px 0;padding:0}
.istep li{display:flex;gap:12px;align-items:center;margin:0 0 12px;font-size:1.1rem;line-height:1.3}
.istep .n{flex:none;width:34px;height:34px;border-radius:50%;background:#1a1a3e;color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center}
.istep svg{flex:none;width:32px;height:32px;color:#0b6b59;background:#F1FBF9;border-radius:8px;padding:3px}
.tipbox{background:#FFF4D6;border-radius:12px;padding:10px 12px;font-size:0.95rem;margin:8px 0;line-height:1.35}
.sheet .lede{margin:2px 0 4px;color:#333;font-size:1rem}
.sheet .row2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.sheet .close.ghost{background:#fff;color:#1a1a3e;border:2px solid #1a1a3e}
.scrim{position:fixed;inset:0;background:rgba(15,15,35,.45);z-index:7}
.scrim[hidden],.sheet[hidden]{display:none}
.sheet{position:fixed;left:0;right:0;bottom:var(--tabh);z-index:8;background:#fff;border-radius:22px 22px 0 0;box-shadow:0 -10px 30px rgba(15,15,35,.25);padding:16px 18px 16px;max-height:calc(100dvh - var(--tabh) - 70px);overflow-y:auto;max-width:560px;margin:0 auto;animation:up .18s ease-out}
@keyframes up{from{transform:translateY(24px);opacity:.4}to{transform:none;opacity:1}}
.sheet h2{margin:0 0 4px;font-size:1.3rem;display:flex;align-items:center;gap:10px}
.sheet .ans{font-size:1.35rem;line-height:1.4;margin:8px 0;padding:12px 14px;border-radius:12px;background:#F1FBF9;border-left:6px solid #00C9A7}
.sheet .ans em{display:block;font-style:normal;font-weight:800;font-size:0.85rem;color:#0b6b59;margin-bottom:2px}
.sheet .ans.mini{font-size:1.05rem;margin:6px 0}
.sheet .close{font:inherit;font-weight:800;width:100%;min-height:54px;margin-top:8px;border:0;border-radius:14px;background:#1a1a3e;color:#fff;font-size:1.1rem;cursor:pointer}
@media (prefers-reduced-motion:reduce){.sheet{animation:none}.tile:active{transform:none}}
@media (max-height:640px){.tile{min-height:62px}.tabs button{height:58px}body{--tabh:calc(58px + env(safe-area-inset-bottom))}}
"""
POCKET_CSS += """
.conn{display:flex;align-items:center;gap:12px;width:100%;box-sizing:border-box;min-height:56px;margin:0 0 12px;padding:8px 14px;border:2px solid #1a1a3e;border-radius:14px;background:#fff;color:#0f0f23;font:inherit;text-align:left;cursor:pointer}
.conn .ic{font-size:1.6rem;line-height:1;flex:none;width:40px;height:40px;display:flex;align-items:center;justify-content:center}
.conn .tx{flex:1;min-width:0}.conn b{display:block;font-size:1.05rem;line-height:1.25}.conn small{display:block;font-size:.85rem;color:#555;line-height:1.3}
.conn .go{margin-left:auto;font-size:1.5rem;font-weight:800;color:#0b6b59}
.fx{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px;margin:0 0 10px}
.fcol{background:#fff;border:2px solid #E1E8EB;border-radius:16px;padding:10px 10px 8px;min-width:0}
.fcol h3{margin:0 0 6px;font-size:1.02rem;line-height:1.15}
.fcol.jr h3{color:#a33a2c}.fcol.mk h3{color:#1a1a3e}
.fcol dl{margin:0}.fcol dt{font-size:.7rem;font-weight:800;letter-spacing:.04em;text-transform:uppercase;color:#5a6378;margin:6px 0 0}
.fcol dd{margin:0;font-size:.92rem;font-weight:700;line-height:1.25;overflow-wrap:anywhere}
.fcol dd small{display:block;font-weight:600;font-size:.78rem;color:#555}
.lastl{list-style:none;margin:0 0 10px;padding:0}
.lastl li{display:flex;gap:12px;align-items:center;background:#fff;border:2px solid #E1E8EB;border-radius:16px;padding:10px 12px;margin:0 0 8px}
.lastl .tm{flex:none;min-width:64px;font-weight:800;font-size:1.35rem;color:#0f0f23;font-variant-numeric:tabular-nums}
.lastl .tm.q{font-size:1.1rem;color:#a3243b}
.lastl .wh{min-width:0;line-height:1.25;font-size:.95rem}
.lastl .wh b{display:block;font-size:1rem}
.lastl li.hot{border-color:#00A98C;box-shadow:0 0 0 3px rgba(0,201,167,.25)}
.tidebtn{display:block;text-align:center;text-decoration:none;font-weight:800;background:#1a1a3e;color:#fff!important;border-radius:14px;padding:12px 14px;margin:8px 0 0}
.offer{margin:12px 0 0;font-size:.9rem;color:#3d4659;text-align:center}
.offer a{font-weight:800}
"""

# ---- Find tab: what you need at the station, per side (T1 = the East Exit, Norikura-guchi, with the Nohi Bus Center;
#      T2 = the West Exit, Hakusan-guchi). Where an official page did not tell us, the answer says what to do instead of guessing.
_ASK_TIC = "Ask at the Hida Takayama Tourist Information Office (5-51 Hanasato-machi, +81-577-32-5328; 8:30 to 17:00 from November to March, to 18:30 from April to October)."
_INFO = ("Hida Takayama Tourist Information Office: 5-51 Hanasato-machi, 8:30 to 18:30 (April to October), 8:30 to 17:00 (November to March), "
         "+81-577-32-5328. English and Japanese, maps in several languages. Its exact place by the station was not confirmed: follow the signs. "
         "By the old town: Nakabashi Tourist Information Office, 1-2 Hon-machi, 9:00 to 18:00, closed 31 Dec to 3 Jan, 0577-36-1011 (lends wheelchairs); "
         "Sanmachi Tourist Information Office, 44 Kami-sannomachi, 10:00 to 16:00.")
_LOCK_ALL = ("Coin lockers, 24 hours, cash only, up to 3 days: small 400, medium 600, large 700 yen. Takayama City lists i-CAFE (111 small, 54 medium, 20 large) "
             "and the Nohi Bus Center (56, 32, 14). The tourism association's newer answer: one place at the JR East Exit and three at the Bus Center.")
_BAGS = ("Too big for a locker: the Nohi Bus Center keeps it for 500 yen a day. Staffed storage: TARC Rental Cycle, 2 min on foot, 500 to 700 yen, 9:00 to 18:00, "
         "closed Sundays, 0577-57-8751; Tabino Satellite in front of the station, 500 to 1,200 yen, 0577-32-1155; Nakabashi Tourist Information Office, 300 to 800 yen. "
         "Hands-free: a counter at 1-2 Honmachi, 9:00 to 18:00, 800 yen, and delivery from a station or hotel within the former Takayama city area. "
         "Yamato Transport near the station sends luggage.")
_CASH = ("ATM: none confirmed in or next to the station. " + _ASK_TIC + " Cards from abroad work at Seven Bank (7-Eleven) and Japan Post Bank ATMs. "
         "Money exchange machines (19 currencies): Nohi Bus Center 6:00 to 19:00; Hidashinyo Bank Honmachi Satellite, 1-2 Honmachi, 7:00 to 21:00 (closed at New Year); "
         "Funasaka Shuzo, 105 Kamisannomachi, 8:30 to 20:00; Hotel Associa Takayama Resort, 24 hours. Town buses: cash only, no 2,000, 5,000 or 10,000-yen notes in the change machine.")
_WIFI = ("Station: JR-Central Wi-Fi, choose JR-Central_Free, register an e-mail or social account, log in again every 30 min. The Hida trains have it in every car. "
         "Downtown: Free Wi-Fi Takayama, 7 days per person, user ID and password by e-mail (not Gmail).")
_TOILET = ("Inside the ticket gates (2nd floor): a wheelchair-accessible toilet with a baby seat and an ostomate facility. Lifts and up escalators to every track; "
           "no down escalators. Waiting rooms and shops upstairs too.")
_TICKETS = ("JR ticket office: 6:00 to 20:50 (EX and smartEX Shinkansen tickets can be collected). Reserved-seat machine with operator help: 5:20 to 23:00. "
            "IC cards at Takayama: not confirmed, so buy a ticket. Hida: all seats reserved 25 Dec 2026 to 5 Jan 2027. "
            "Bus tickets: the Nohi Bus Center counter, 6:30 to 19:00 (cards accepted); sold until 15 min before departure.")
_LOST = ("JR train or station: JR Central's online find chat form; note the date, times, section, train, car and seat. "
         "Nohi bus: Nohi Bus's inquiry form; items go to the police the following Wednesday. Nohi Bus: +81-577-32-1160 (English). "
         "Police box: in front of the station, by the Nohi Bus Center.")
_UNWELL = ("Emergency, free, 24 hours: 119 for an ambulance or fire, 110 for the police (Help tab). Help in English: the Japan Visitor Hotline, 050-3816-2787, 24 hours. "
           "Ill or injured: ask the staff where you are staying which hospital can see you. The city names the Japanese Red Cross Takayama Hospital and Kumiai Kosei Hospital: "
           "expect at least 60,000 yen, paid on the spot (cards accepted). Bring your passport and your medicines.")
FINDER_DATA = {
    "terms": [["T1", "East Exit (Norikura-guchi)"], ["T2", "West Exit (Hakusan-guchi)"]],
    "items": [
        ["info", "Tourist information", {"T1": _INFO, "T2": _INFO}],
        ["lockers", "Coin lockers", {"T1": _LOCK_ALL, "T2": _LOCK_ALL}],
        ["luggage", "Left luggage and delivery", {"T1": _BAGS, "T2": _BAGS}],
        ["bus", "Buses", {
            "T1": "The Nohi Bus Center is outside, behind the police box: town buses, Hida no Sato, Shirakawa-go, Kanazawa, Tokyo, Matsumoto and Gero. "
                  "Buy a ticket at the counter (6:30 to 19:00, basic English), then check your stand, 1 to 6, on the display board. Town buses 100 yen, cash only.",
            "T2": "On this side the Machinami Bus stops at Takayama Station Hakusan Gate (west side). Every other bus leaves from the Nohi Bus Center, "
                  "behind the police box: cross by the skybridge (open 24 hours) and follow the signs.",
        }],
        ["money", "Cash and money exchange", {"T1": _CASH, "T2": _CASH}],
        ["taxi", "Taxis", {
            "T1": "Taxi stand near the station (JR's map shows it on the East Exit side). First fare 660 yen; 20 to 30% more at night; calling one adds 100 yen. "
                  "On weekends, at the end of the year and on snowy days you may wait over an hour. No tips.",
            "T2": "JR's station map shows the taxi stand on the East Exit side: cross by the skybridge. First fare 660 yen; 20 to 30% more at night; "
                  "calling one adds 100 yen. Long waits on snowy days.",
        }],
        ["wifi", "Wi-Fi", {"T1": _WIFI, "T2": _WIFI}],
        ["toilet", "Toilets, lifts", {"T1": _TOILET, "T2": _TOILET}],
        ["tickets", "Train and bus tickets", {"T1": _TICKETS, "T2": _TICKETS}],
        ["lost", "Lost something", {"T1": _LOST, "T2": _LOST}],
        ["unwell", "Feeling unwell", {"T1": _UNWELL, "T2": _UNWELL}],
    ],
}

POCKET_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Takayama Station Pocket Guide | PackSmart</title>
<meta name="description" content="A simple Takayama Station helper that works offline: which exit, lockers and bags, the buses to Shirakawa-go and Kanazawa, the town buses, the Hida trains, the old town and the morning markets. By PackSmart.">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="__GUIDE_URL__">
<meta name="theme-color" content="#1a1a3e">
<link rel="manifest" href="/takayama-pocket.webmanifest">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/images/takayama-apple-touch-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Takayama">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<script>__PG_BOOT__</script>
<style>__CSS__</style>
</head>
<body>
<header class="top">
<div><strong>Takayama Station Pocket Guide</strong><span class="by">by PackSmart &middot; 1 Dec 2026</span></div>
<div class="status" id="status" role="status">Checking...</div>
</header>
<button type="button" class="inst-strip" id="instStrip" hidden><span class="ico" aria-hidden="true">&#128242;</span><span><b>Add this to your home screen</b><br>so it works with no internet</span><span class="go">How</span></button>
<div class="panels" id="panels">
<section class="panel" id="p-find" role="tabpanel" aria-labelledby="t-find">
<button type="button" class="conn slim" id="domeBtn"><span class="ic" aria-hidden="true">&#128694;</span><span class="tx"><b>To the old town</b><small>About 12 to 15 min on foot, or a 100-yen town bus</small></span><span class="go" aria-hidden="true">&rsaquo;</span></button>
<p class="seg-h">Which side of the station are you on?</p>
<div class="seg" id="seg"></div>
<p class="seg-h" style="margin-top:14px">What do you need? <span class="small">Tap one.</span></p>
<div class="pager" id="pager"><div class="track" id="track"><div class="tiles pane" id="tiles"></div><div class="tiles pane off" id="tiles2" aria-hidden="true"></div></div></div>
<p class="hint">Not sure? Ask at the Hida Takayama Tourist Information Office, +81-577-32-5328.</p>
<div id="sponsor" hidden></div>
<noscript><p class="card">This guide needs JavaScript. Please turn it on, or ask at the tourist information office.</p></noscript>
</section>
<section class="panel" id="p-buses" role="tabpanel" aria-labelledby="t-buses" hidden>
<div class="heroline"><span class="big2">50&nbsp;min</span><span><b>To Shirakawa-go by bus, 2,900 yen.</b><br>From the Nohi Bus Center. Many runs need a booking.</span></div>
<ul class="lastl">
<li><span class="tm">7:20</span><span class="wh"><b>First bus to Shirakawa-go</b>Reservation needed. First non-reserved 8:50</span></li>
<li class="hot"><span class="tm">17:50</span><span class="wh"><b>Last bus to Shirakawa-go</b>19:00 on weekdays. Last back from Shirakawa-go 17:30</span></li>
<li><span class="tm">16:30</span><span class="wh"><b>Last bus to Kanazawa</b>Reservation needed, 4,400 yen, arrives 18:45</span></li>
<li><span class="tm">15:00</span><span class="wh"><b>Last bus to Tokyo (Shinjuku)</b>Reservation needed. 17:10 only on set dates</span></li>
<li><span class="tm">17:00</span><span class="wh"><b>Last town buses</b>Machinami and Sarubobo 17:00, Takumi 16:50. From 100 yen, cash only</span></li>
</ul>
<div class="tiles" id="busTiles"></div>
<p class="hint">Next stop (needs internet): our <a href="/blog/shirakawa-go?src=pk_takayama">Shirakawa-go guide</a> and <a href="/blog/kanazawa-station-guide?src=pk_takayama">Kanazawa Station guide</a>.</p>
</section>
<section class="panel" id="p-trains" role="tabpanel" aria-labelledby="t-trains" hidden>
<div class="heroline"><span class="big2">2&nbsp;h&nbsp;20</span><span><b>To Nagoya on the Limited Express Hida.</b><br>About, says JNTO. 10 Hida a day.</span></div>
<ul class="lastl">
<li><span class="tm">6:45</span><span class="wh"><b>First Hida to Nagoya</b>Hida 2, track 2. First train 5:23, a local to Gifu</span></li>
<li class="hot"><span class="tm">18:48</span><span class="wh"><b>Last Hida to Nagoya</b>Hida 20, track 1. Last train 21:50, a local to Mino-Ota</span></li>
<li><span class="tm">17:18</span><span class="wh"><b>Last Hida to Toyama</b>Hida 13. Others 11:03, 13:17, 15:17</span></li>
<li class="hot"><span class="tm">25 Dec</span><span class="wh"><b>All seats reserved, 25 Dec to 5 Jan</b>Get a seat reservation before you board</span></li>
</ul>
<p class="small" style="text-align:center;margin:0 0 6px">JR Central&rsquo;s March 2026 timetable, the same every day. Tracks can change.</p>
<div class="tiles" id="trainTiles"></div>
<p class="hint">Follow the departure board: any of the three tracks can be used.</p>
</section>
<section class="panel" id="p-sights" role="tabpanel" aria-labelledby="t-sights" hidden>
<div class="heroline"><span class="big2">7:00</span><span><b>Morning markets, until about noon.</b><br>From 8:00 December to March. Every day, free.</span></div>
<ul class="lastl">
<li class="hot"><span class="tm">8:45</span><span class="wh"><b>Takayama Jinya opens</b>To 16:30 Nov to Mar, 17:00 Apr to Oct. 500 yen. Closed 29 Dec to 3 Jan</span></li>
<li><span class="tm">12 min</span><span class="wh"><b>The old town (Sanmachi)</b>On foot from the station; 15 min on another official page</span></li>
<li><span class="tm">9:00</span><span class="wh"><b>Festival Floats Exhibition Hall opens</b>To 16:30 Dec to Feb, 17:00 Mar to Nov. 1,000 yen</span></li>
<li><span class="tm">8:30</span><span class="wh"><b>Hida no Sato opens</b>To 17:00, every day. 700 yen. Sarubobo Bus, 9 min</span></li>
</ul>
<div class="tiles" id="sightTiles"></div>
<p class="hint">Hours change with the seasons: check on the day.</p>
<p class="offer" id="toursOffer">Takayama walking tours (partner link, needs internet): <a href="__GYG_POCKET__" target="_blank" rel="nofollow noopener sponsored">see what is on</a></p>
</section>
<section class="panel" id="p-help" role="tabpanel" aria-labelledby="t-help" hidden>
<div class="pager" id="hpager"><div class="track" id="htrack">
<div class="hpane" id="hp1">
<div class="card" id="sayCard"><h2>Say it in Japanese</h2><p class="small">Tap one, then show your phone. Or tap Play.</p><div class="cats" id="askCats" role="group" aria-label="Phrase groups"></div><div class="tiles" id="askTiles"></div></div>
<div class="tiles hnav" id="hnav1"></div>
</div>
<div class="hpane off" id="hp2" aria-hidden="true">
<div class="card" id="numCard"><h2>Useful phone numbers</h2><p class="small">Tap a number to call. Your phone company may charge for calls abroad.</p>
<p class="sec-h">Emergency (free, 24 hours)</p>
<div class="numgrid"><a class="num em" href="tel:119"><span class="ni" aria-hidden="true">&#128657;</span><span class="nt"><b>Ambulance or fire</b><span>119</span></span></a><a class="num em" href="tel:110"><span class="ni" aria-hidden="true">&#128659;</span><span class="nt"><b>Police</b><span>110</span></span></a></div>
<p class="sec-h">Help in English</p>
<a class="num hot" href="tel:+815038162787"><span class="ni" aria-hidden="true">&#128222;</span><span class="nt"><b>Japan Visitor Hotline</b><span>050-3816-2787</span><small>24 hours. English, Chinese, Korean</small></span></a>
<p class="sec-h">At the station</p>
<a class="num air" href="tel:+81577321160"><span class="ni" aria-hidden="true">&#128652;</span><span class="nt"><b>Nohi Bus</b><span>+81-577-32-1160</span><small>English available</small></span></a>
<a class="num air" href="tel:+81577321688"><span class="ni" aria-hidden="true">&#127915;</span><span class="nt"><b>Nohi Bus bookings</b><span>0577-32-1688</span><small>9:00 to 17:00. Japanese only</small></span></a>
<a class="num air" href="tel:+815037723910"><span class="ni" aria-hidden="true">&#128646;</span><span class="nt"><b>JR Central service desk</b><span>050-3772-3910</span></span></a>
<p class="sec-h">In Takayama</p>
<a class="num air" href="tel:+81577325328"><span class="ni" aria-hidden="true">&#8505;&#65039;</span><span class="nt"><b>Hida Takayama Tourist Information Office</b><span>+81-577-32-5328</span><small>8:30 to 17:00 (to 18:30 Apr to Oct). English</small></span></a>
<a class="num air" href="tel:+81577361011"><span class="ni" aria-hidden="true">&#8505;&#65039;</span><span class="nt"><b>Tourism association, Nakabashi office</b><span>0577-36-1011</span><small>9:00 to 18:00. Closed 31 Dec to 3 Jan</small></span></a>
<a class="num air" href="tel:+81577320643"><span class="ni" aria-hidden="true">&#127983;</span><span class="nt"><b>Takayama Jinya</b><span>+81-577-32-0643</span><small>Free guided tours: book here</small></span></a>
<a class="num air" href="tel:+81577344711"><span class="ni" aria-hidden="true">&#127968;</span><span class="nt"><b>Hida no Sato</b><span>0577-34-4711</span></span></a>
<a class="num air" href="tel:+81762340123"><span class="ni" aria-hidden="true">&#128652;</span><span class="nt"><b>Kanazawa line bookings (Hokutetsu)</b><span>+81-76-234-0123</span><small>9:00 to 18:00. Japanese and English</small></span></a>
</div>
<div class="tiles hnav" id="hnav2"></div>
</div>
</div></div>
<div class="quiet"><div class="card slim" id="shareCard" hidden><div class="row"><div><h2>Helping someone travel?</h2><p>Send them this guide for offline use.</p></div><button type="button" class="big" id="shareBtn">Send it</button></div></div>
<div class="card slim install" id="install"><div class="row"><div><h2>Keep this on your phone</h2><p>Add it to your home screen. Works offline.</p><p class="small" id="instDesk">Open this page on your phone, then add it to your home screen.</p></div><div id="instHow" hidden><button type="button" class="big" id="instBtn">Show me</button></div></div></div>
<p class="small">Details come from JR Central, the Japan Rail Pass site, JNTO, Takayama City, the Hida Takayama Tourism and Convention Association, Nohi Bus, Takayama Jinya, Hida no Sato, Sakurayama Hachimangu Shrine, the morning markets and the Gero Onsen Tourism Association, checked 1 December 2026. Timetables and hours change. If you cannot find something, ask at the Hida Takayama Tourist Information Office. Found something out of date? <a href="/contact">Tell us</a> (needs internet). We count anonymous taps to improve this guide: no name, no account. <a href="/privacy-policy">Privacy</a> &middot; <a href="#" id="pgOpt">Turn off counting</a>. The full guide is at <a href="__GUIDE_URL__">packsmartapp.com</a> (needs internet).</p></div>
</section>
</div>
<nav class="tabs" role="tablist" aria-label="Sections">
<button type="button" role="tab" id="t-find" data-tab="find" aria-selected="true"><span aria-hidden="true">&#128269;</span>Find</button>
<button type="button" role="tab" id="t-buses" data-tab="buses" aria-selected="false"><span aria-hidden="true">&#128652;</span>Buses</button>
<button type="button" role="tab" id="t-trains" data-tab="trains" aria-selected="false"><span aria-hidden="true">&#128644;</span>Trains</button>
<button type="button" role="tab" id="t-sights" data-tab="sights" aria-selected="false"><span aria-hidden="true">&#127983;</span>Sights</button>
<button type="button" role="tab" id="t-help" data-tab="help" aria-selected="false"><span aria-hidden="true">&#128587;</span>Help</button>
</nav>
<div class="scrim" id="scrim" hidden></div>
<div class="sheet" id="inst" role="dialog" aria-modal="true" aria-labelledby="instT" hidden>
<h2 id="instT"><span aria-hidden="true">&#128242;</span>Add to your home screen</h2>
<div id="instBody"></div>
</div>
<div class="sheet" id="sheet" role="dialog" aria-modal="true" aria-labelledby="shTitle" hidden>
<h2 id="shTitle"></h2>
<div id="shBody" aria-live="polite"></div>
<button type="button" class="close" id="shClose">Close</button>
</div>
<script>
(function(){
  var D=__FINDER_JSON__;
  var ICON={info:'\\u2139\\uFE0F',lockers:'\\uD83D\\uDCE6',luggage:'\\uD83E\\uDDF3',bus:'\\uD83D\\uDE8C',money:'\\uD83D\\uDCB4',taxi:'\\uD83D\\uDE95',wifi:'\\uD83D\\uDCF6',toilet:'\\uD83D\\uDEBB',tickets:'\\uD83C\\uDFAB',lost:'\\uD83D\\uDCF1',unwell:'\\uD83C\\uDFE5'};
  var SHORT={info:'Tourist information',lockers:'Coin lockers',luggage:'Bags and delivery',bus:'Buses',money:'Cash, exchange',taxi:'Taxis',wifi:'Wi-Fi',toilet:'Toilets, lifts',tickets:'Tickets',lost:'Lost something',unwell:'Feeling unwell'};
  var term='ALL', lastTile=null;
  try{ var s=localStorage.getItem('tkyTerm'); if(s&&/^(ALL|T1|T2)$/.test(s)) term=s; }catch(e){}
  function $(id){return document.getElementById(id);}
  /* side selector */
  var seg=$('seg');
  function segBtn(id,html,cls){
    var b=document.createElement('button'); b.type='button'; b.setAttribute('data-t',id); if(cls) b.className=cls;
    b.innerHTML=html; b.addEventListener('click',function(){ term=id; try{localStorage.setItem('tkyTerm',id);}catch(e){} paintSeg(); }); return b;
  }
  var CAP={T1:['Bus Center, old town','East Exit'],T2:['Hakusan side','West Exit']};
  D.terms.forEach(function(t){ seg.appendChild(segBtn(t[0],'<small>'+CAP[t[0]][0]+'</small><b>'+CAP[t[0]][1]+'</b>')); });
  seg.appendChild(segBtn('ALL','Not sure','txt'));
  function paintSeg(){ [].forEach.call(seg.children,function(b){ b.setAttribute('aria-pressed',b.getAttribute('data-t')===term?'true':'false'); }); }
  paintSeg();
  /* need tiles */
  var tiles=$('tiles'), tiles2=$('tiles2'), track=$('track'), pager=$('pager'), page=0, offTimer=null;
  var MAIN=8;
  function pill(cls,iconTxt,label,sub,fn){
    var b=document.createElement('button'); b.type='button'; b.className='tile more'+(cls?' '+cls:'');
    var ic=document.createElement('span'); ic.className='ic'; ic.setAttribute('aria-hidden','true'); ic.textContent=iconTxt;
    var tx=document.createElement('span'); tx.className='tx'; tx.appendChild(document.createTextNode(label));
    var sm=document.createElement('small'); sm.textContent=sub; tx.appendChild(sm);
    b.appendChild(ic); b.appendChild(tx); b.addEventListener('click',fn); return b;
  }
  function slideTo(p){
    page=p; if(offTimer){ clearTimeout(offTimer); offTimer=null; }
    var on=p?tiles2:tiles, off=p?tiles:tiles2;
    on.classList.remove('off'); on.removeAttribute('aria-hidden'); on.inert=false;
    off.setAttribute('aria-hidden','true'); off.inert=true;
    track.style.transform='translateX('+(p?'-100%':'0')+')';
    offTimer=setTimeout(function(){ off.classList.add('off'); offTimer=null; },320);
  }
  tiles2.inert=true;
  var LIST=['info','lockers','luggage','bus','money','taxi','wifi','toilet','tickets','lost','unwell'].map(function(id){ return item(id); });
  LIST.forEach(function(it,n){
    var b=document.createElement('button'); b.type='button'; b.className='tile c'+(n%3); b.setAttribute('data-id',it[0]);
    var ic=document.createElement('span'); ic.className='ic'; ic.setAttribute('aria-hidden','true'); ic.textContent=ICON[it[0]]||'\\u2022';
    var tx=document.createElement('span'); tx.className='tx'; tx.textContent=SHORT[it[0]]||it[1];
    b.appendChild(ic); b.appendChild(tx);
    b.addEventListener('click',function(){ openSheet(it,b); });
    (n<MAIN?tiles:tiles2).appendChild(b);
    if(n===MAIN-1){ tiles.appendChild(pill('pgnext','\\u2192','More','Tickets, lost property, feeling unwell',function(){ slideTo(1); })); }
  });
  tiles2.appendChild(pill('pgback','\\u2190','Back','Main places',function(){ slideTo(0); }));
  /* swipe between the two screens */
  (function(){
    var sx=0, sy=0, on=false;
    pager.addEventListener('touchstart',function(e){ if(e.touches.length!==1){on=false;return;} on=true; sx=e.touches[0].clientX; sy=e.touches[0].clientY; },{passive:true});
    pager.addEventListener('touchend',function(e){
      if(!on) return; on=false; var t=e.changedTouches[0], dx=t.clientX-sx, dy=t.clientY-sy;
      if(Math.abs(dx)>60 && Math.abs(dx)>1.6*Math.abs(dy)){ if(dx<0 && page===0) slideTo(1); else if(dx>0 && page===1) slideTo(0); }
    },{passive:true});
  })();
  /* answer sheet */
  var sheet=$('sheet'), scrim=$('scrim'), shT=$('shTitle'), shB=$('shBody');
  var NONE='We did not find this on the official pages. Ask station staff, or the Hida Takayama Tourist Information Office (+81-577-32-5328).';
  function ans(label,txt,mini){
    var d=document.createElement('div'); d.className='ans'+(mini?' mini':'');
    if(label){ var e=document.createElement('em'); e.textContent=label; d.appendChild(e); }
    d.appendChild(document.createTextNode(txt||NONE)); return d;
  }
  function openSheet(it,btn){
    lastTile=btn; shT.textContent=''; shB.textContent='';
    var ic=document.createElement('span'); ic.setAttribute('aria-hidden','true'); ic.textContent=ICON[it[0]]||''; shT.appendChild(ic);
    shT.appendChild(document.createTextNode(it[1]));
    if(term==='ALL'&&D.terms.every(function(t){return it[2][t[0]]===it[2][D.terms[0][0]];})){ shB.appendChild(ans('Both sides',it[2][D.terms[0][0]],false)); }
    else if(term==='ALL'){ D.terms.forEach(function(t){ shB.appendChild(ans(t[1],it[2][t[0]],true)); }); }
    else { var tn=D.terms.filter(function(t){return t[0]===term;})[0][1]; shB.appendChild(ans(tn,it[2][term],false)); }
    hideAll(); sheet.hidden=false; scrim.hidden=false; sheet.scrollTop=0; $('shClose').focus();
  }
  var inst=$('inst');
  function hideAll(){ sheet.hidden=true; inst.hidden=true; scrim.hidden=true; }
  function closeSheet(){ hideAll(); if(lastTile) lastTile.focus(); }
  $('shClose').addEventListener('click',closeSheet); scrim.addEventListener('click',closeSheet);
  document.addEventListener('keydown',function(e){ if(e.key==='Escape'&&(!sheet.hidden||!inst.hidden)) closeSheet(); });
  /* answer sheet for info tiles (static text only) */
  function openInfo(icon,title,html,btn){
    lastTile=btn||null; shT.textContent='';
    var ic=document.createElement('span'); ic.setAttribute('aria-hidden','true'); ic.textContent=icon; shT.appendChild(ic);
    shT.appendChild(document.createTextNode(title)); shB.innerHTML=html;
    hideAll(); sheet.hidden=false; scrim.hidden=false; sheet.scrollTop=0; $('shClose').focus();
  }
  function item(id){ return D.items.filter(function(i){return i[0]===id;})[0]; }
  var KLP=__KLP_JSON__;
  function klp(k,t){ return KLP[k]?'<p class="sm">'+t+' (partner link): <a href="'+KLP[k]+'" target="_blank" rel="sponsored nofollow noopener">Check the listing</a></p>':''; }
  var GUIDE='__GUIDE_URL__';
  function more(a){ return '<p class="sm"><a href="'+GUIDE+a+'">More in the full guide</a> (needs internet)</p>'; }
  function src(t){ return '<p class="sm">Source: '+t+', checked 30 November 2026.</p>'; }
  function src(t){ return '<p class="sm">Source: '+t+', checked 1 December 2026.</p>'; }
  /* Buses tab */
  function shiraHTML(){
    return '<p class="n2"><b>Shirakawa-go:</b> from the Takayama Bus Terminal (Nohi Bus Center), about 50 min, <b>2,900 yen</b> one way. Timetable from 1 Dec 2026.</p>'
      +'<ul class="pl"><li><b>Reservation needed:</b> 7:20, 7:50, 8:10, 9:35, 9:50, 11:20, 12:10, 12:50, 13:10, 13:20, 14:30, 16:20, 16:30.</li>'
      +'<li><b>Non-reserved</b> (first come, first served): 8:50, 10:50, 11:50, 13:50, 14:50, 17:50; 19:00 on weekdays only.</li>'
      +'<li><b>Back:</b> 6:43 to 17:30 from Shirakawa-go (the last arrives 18:35).</li>'
      +'<li><b>Not the 9:10:</b> it goes straight to Kanazawa and does not stop at Shirakawa-go.</li>'
      +'<li><b>Book:</b> 0577-32-1688 (9:00 to 17:00) or Japan Bus Online, from one month ahead.</li>'
      +'<li>Delays of two hours or more can happen (parking queues, heavy snow, road closures).</li>'
      +'<li><b>Light-up 2027</b> (11, 17, 24, 31 Jan): advance reservation only; no regular buses back.</li></ul>'
      +src('Nohi Bus')+more('#shirakawa-go')
      +'<p class="sm"><a href="/blog/shirakawa-go?src=pk_takayama">Our Shirakawa-go guide</a> (needs internet)</p>';
  }
  function kanaHTML(){
    return '<p class="n2"><b>Kanazawa:</b> 2 h 5 to 2 h 20 min, <b>4,400 yen</b>, reservation needed.</p>'
      +'<ul class="pl"><li>Most buses go by Shirakawa-go; the <b>9:10</b> is a direct bus (arrives 11:10).</li>'
      +'<li><b>Last bus</b> from Takayama 16:30 (arrives 18:45). Last from Kanazawa 16:00 (arrives 18:15).</li>'
      +'<li><b>Toyama:</b> 3,900 yen, last bus from Takayama 14:30 (arrives 16:50).</li>'
      +'<li>Book: Nohi Bus 0577-32-1688 (9:00 to 17:00), Hokutetsu +81-76-234-0123 (9:00 to 18:00), or Japan Bus Online.</li></ul>'
      +src('Nohi Bus')+more('#shirakawa-go')
      +'<p class="sm"><a href="/blog/kanazawa-station-guide?src=pk_takayama">Our Kanazawa Station guide</a> (needs internet)</p>';
  }
  function tokyoHTML(){
    return '<p class="n2"><b>Tokyo (Shinjuku):</b> highway bus, about 5 h 30 to 5 h 45 min, <b>reservation needed</b>, toilets on board.</p>'
      +'<ul class="pl"><li><b>From Takayama:</b> 6:30, 8:30, 10:30, 13:30, 15:00 (17:10 on set dates only). The 8:30 goes on to Tokyo Yaesu.</li>'
      +'<li><b>From Shinjuku:</b> 7:05, 8:15, 9:15, 11:05, 16:05 (arrives 21:50); an overnight bus on set dates only.</li>'
      +'<li>Daytime 8,000 yen, overnight 9,000 yen; to Tokyo Yaesu 8,500 and 9,500 yen. A women-only seating area.</li>'
      +'<li>Book from one month before: Nohi 0577-32-1688 (Japanese), Keio 03-5376-2222 (9:00 to 20:00) or highwaybus.com. Pay within 3 days.</li>'
      +'<li><b>Winter:</b> Nohi Bus warns of big delays on this line (a detour on Route 158).</li></ul>'
      +src('Nohi Bus')+more('#getting-there');
  }
  function otherBusHTML(){
    return '<ul class="pl"><li><b>Matsumoto:</b> 2 h 20 min, 4,400 yen, reservation needed. From Takayama 6:50, 7:50, 11:50, 13:50, 14:50, 16:50; from Matsumoto 7:40 to 17:45.</li>'
      +'<li><b>Nagoya:</b> 2 h 40 min, 12 a day each way, 6:30 to 19:00 from Takayama, 3,600 yen (3,300 on the web).</li>'
      +'<li><b>Kyoto and Osaka:</b> 5 h 40 min, from Takayama 8:00, 10:10, 13:40; Kyoto 6,500 yen, Osaka 7,000 yen.</li>'
      +'<li>Tickets sold until 15 min before departure. Changes only at the counter where you bought the ticket, not by phone. Mobile batteries stay with you, not in the hold.</li></ul>'
      +src('Nohi Bus')+more('#getting-there');
  }
  function townHTML(){
    return '<p class="n2"><b>Town buses</b> from the Takayama Bus Terminal. No booking. <b>Cash only</b>: no IC cards, cards or phone payments.</p>'
      +'<ul class="pl"><li><b>Machinami Bus</b> (about 39 min round): clockwise 8:30 to 16:30 on the half hour (7:30 weekdays), to Sanmachi-dori +26 min and the Jinya +29; counter-clockwise 9:00 to 17:00 on the hour (8:00 weekdays), the Jinya +8, Sanmachi-dori +9. None at 12:00 or 12:30.</li>'
      +'<li><b>Takumi Bus</b>: a 20-min loop, 28 a day, 8:05 to 16:50; Sanmachi-dori +2 min.</li>'
      +'<li>Takumi and Machinami 100 yen a ride (no child fare). The change machine does not take 2,000, 5,000 or 10,000-yen notes.</li>'
      +'<li>In winter they may run late (traffic in town).</li></ul>'
      +src('Nohi Bus')+more('#getting-around');
  }
  function saruHTML(){
    return '<p class="n2"><b>Sarubobo Bus</b> to <b>Hida no Sato</b> (Hida Folk Village): about 9 min, 100 to 210 yen (children 6 to 12 half).</p>'
      +'<ul class="pl"><li>Departures 9:00 to 17:00 (16 a day); the runs on the hour go on to Matsurinomori.</li>'
      +'<li>The last bus back reaches the Bus Terminal at <b>17:25</b>: after a light-up, walk (20 to 30 min) or take a taxi.</li>'
      +'<li><b>Combination ticket</b>: admission and the round-trip bus, 1,000 yen, that day only.</li></ul>'
      +src('Nohi Bus and Hida no Sato')+more('#hida-no-sato');
  }
  function passHTML(){
    return '<p class="n2"><b>Takayama City Two-Day Open Ticket:</b> 1,000 yen (adult), two days of unlimited rides.</p>'
      +'<ul class="pl"><li>Sarubobo, Machinami and Takumi buses (and the Takanegou bus), with discounts at main sights.</li>'
      +'<li>Buy it at the Takayama Nohi Bus Terminal.</li>'
      +'<li>An older city page gives other fares and a one-day pass; this is Nohi Bus&rsquo;s current page.</li></ul>'
      +src('Nohi Bus')+more('#getting-around');
  }
  function taxiHTML(){
    return '<ul class="pl"><li><b>Taxi stand</b> near the station (JR&rsquo;s map shows it on the East Exit side), or call a taxi company (100 yen extra).</li>'
      +'<li>First fare 660 yen; 20 to 30% more at night. On weekends, at the end of the year and on snowy days you may wait more than an hour. No tips.</li>'
      +'<li><b>On foot:</b> the old town 12 to 15 min, Takayama Jinya 10 to 15 min, the Miyagawa market 15 min, the floats hall 20 min, Hida no Sato 20 to 30 min.</li>'
      +'<li>Nohi Taxi (sightseeing hire): 9:30 to 17:00, 0577-33-0131.</li></ul>'
      +src('Takayama City and Nohi Bus')+more('#getting-around');
  }
  function geroBusHTML(){
    return '<p class="n2"><b>Bus to Gero Onsen</b>: about 1 h 20 min, 1,060 yen, no reservation.</p>'
      +'<ul class="pl"><li>From the Takayama Bus Terminal 9:05, 11:05, 12:05, 13:05, 14:05, 15:05, 16:05, 18:05.</li>'
      +'<li>Also 8:05, 17:05 and 19:05 on weekdays only (not weekends, holidays, 13 to 15 Aug or 29 Dec to 3 Jan).</li></ul>'
      +src('Nohi Bus')+more('#gero');
  }
  /* Trains tab */
  function nagoyaHTML(){
    return '<p class="n2"><b>Limited Express Hida to Nagoya</b>: about 2 h 20 min (JNTO). Stops: Gero, Mino-Ota, Gifu.</p>'
      +'<ul class="pl"><li><b>From Takayama:</b> 6:45 (track 2), 8:00, 9:36, 11:35, 12:35, 13:35, 14:46, 15:34, 16:33, <b>18:48 the last</b> (track 1).</li>'
      +'<li><b>From Nagoya</b> (track 11): 7:43, 8:43, 9:39, 10:48, 11:43, 12:48, 14:48, 16:03, 18:12, <b>20:17 the last</b>.</li>'
      +'<li>First train south: 5:23, a local to Gifu. Last: 21:50, a local to Mino-Ota.</li>'
      +'<li>Fares, arrival times and the reserved and non-reserved cars were not on the pages we read: ask at the ticket office (6:00 to 20:50).</li>'
      +'<li>Free JR-Central Wi-Fi in every car; three wheelchair spaces per train.</li></ul>'
      +src('JR Central and JNTO')+more('#getting-there')
      +'<p class="sm"><a href="/blog/nagoya-station-guide?src=pk_takayama">Our Nagoya Station guide</a> (needs internet)</p>';
  }
  function newYearHTML(){
    return '<p class="n2"><b>25 December 2026 to 5 January 2027: every seat on the Hida is reserved.</b></p>'
      +'<ul class="pl"><li>Get a reserved-seat ticket before you board. JR Central says it is free for pass holders.</li>'
      +'<li>Reserved-seat machine with operator help: 5:20 to 23:00. Ticket office: 6:00 to 20:50.</li>'
      +'<li>The Nohi buses also expect heavy traffic over the winter holidays: allow extra time.</li></ul>'
      +src('JR Central and Nohi Bus')+more('#getting-there');
  }
  function toyamaHTML(){
    return '<p class="n2"><b>Toyama</b>: about 1 h 30 min on the Hida (JNTO).</p>'
      +'<ul class="pl"><li>Hida trains to Toyama: 11:03, 13:17, 15:17, <b>17:18 the last</b> (track 1). The 12:20 goes only to Hida-Furukawa.</li>'
      +'<li>Local trains go only as far as Inotani: first 5:30, last 22:52 (to Sakakami).</li>'
      +'<li>Toyama departures for Takayama are on JR West&rsquo;s pages, which we could not read.</li></ul>'
      +src('JR Central and JNTO')+more('#getting-there');
  }
  function osakaHTML(){
    return '<p class="n2"><b>Osaka and Kyoto</b>: one Hida a day each way runs through.</p>'
      +'<ul class="pl"><li>The <b>15:34</b> from Takayama is two trains together: the Hida 16 to Nagoya and the <b>Hida 36 to Osaka</b> (after Gifu: Ogaki, Maibara, Kusatsu, Kyoto, Shin-Osaka, Osaka).</li>'
      +'<li>Northbound, the Hida 25 from Osaka runs with the Hida 5 (Gero 11:30). Its times from Osaka and Kyoto were not readable (JR West).</li>'
      +'<li>Or the highway bus: 5 h 40 min, Kyoto 6,500 yen, Osaka 7,000 yen, reservation needed.</li></ul>'
      +src('JR Central and Nohi Bus')+more('#getting-there');
  }
  function jrpHTML(){
    return '<p class="n2">The <b>Japan Rail Pass</b> covers the Hida (a JR limited express). Not the Nohi buses.</p>'
      +'<ul class="pl"><li><b>Takayama-Hokuriku Area Tourist Pass</b>, 5 days, 19,800 yen (child 9,900): JR Nagoya to Toyama via Takayama, Tsuruga, Kyoto and Osaka, Osaka to Kansai Airport, the Hokuriku Shinkansen Toyama to Tsuruga, and the buses Takayama to Shirakawa-go and Kanazawa or Toyama. Reserved seats free up to 6 times.</li>'
      +'<li>Foreign passport with a &ldquo;Temporary Visitor&rdquo; stamp: at automated airport gates, ask staff for a stamp.</li>'
      +'<li><b>Bus seats with the pass:</b> by phone only, 0577-32-1688 (9:00 to 17:00), then show the pass at the counter.</li></ul>'
      +src('the Japan Rail Pass site and JR Central')+more('#getting-there');
  }
  function tracksHTML(){
    return '<ul class="pl"><li><b>Three tracks</b> (1, 2, 3); any can be used in either direction. Check the board.</li>'
      +'<li><b>Ticket gates upstairs</b> (2nd floor), with waiting rooms, shops and the accessible toilet.</li>'
      +'<li>Lifts and up escalators to track 1 and to tracks 2 and 3; no down escalators.</li>'
      +'<li>A skybridge between the East and West Exits is open 24 hours.</li>'
      +'<li>IC cards at Takayama: not confirmed. Buy a ticket.</li></ul>'
      +src('JR Central and Takayama City')+more('#layout');
  }
  function geroTrainHTML(){
    return '<p class="n2"><b>Gero Onsen</b> by train: the Hida stops there. About an hour (the city).</p>'
      +'<ul class="pl"><li><b>Hida to Gero:</b> 6:45, 8:00, 9:36, 11:35, 12:35, 13:35, 14:46, 15:34, 16:33, 18:48, plus local trains.</li>'
      +'<li><b>Back from Gero:</b> Hida 9:27, 10:15, 11:30, 12:29, 13:28, 14:29, 16:29, 17:59, 20:05, 22:02; last local 22:26.</li></ul>'
      +src('JR Central and Takayama City')+more('#gero');
  }
  /* Sights tab */
  function oldTownHTML(){
    return '<p class="n2"><b>The old town (Sanmachi):</b> wooden latticework, water channels under the eaves, sake breweries with cedar-leaf balls at the door.</p>'
      +'<ul class="pl"><li>12 to 15 min on foot from the station, or the Machinami or Takumi bus to Sanmachi-dori.</li>'
      +'<li>Shops about 9:00 to 18:00; many close on Tuesdays or Wednesdays.</li>'
      +'<li><b>Sake:</b> early Jan to late Feb, eight breweries open their brewing rooms, one week each in turn.</li></ul>'
      +src('Takayama City and the Hida Takayama Tourism and Convention Association')+more('#old-town');
  }
  function rulesHTML(){
    return '<ul class="pl"><li><b>Smoking:</b> only in designated areas (to protect the wooden buildings); none around the old town on festival days.</li>'
      +'<li><b>No litter:</b> cigarette butts, cans and dog droppings are prohibited everywhere; a ranger can fine 1,000 yen.</li>'
      +'<li><b>Do not step into the road to take photos.</b> People walk on the right; cars drive on the left.</li>'
      +'<li>Watch for uncovered roadside ditches.</li>'
      +'<li>No official rule on eating while walking or filming in shops: follow what each shop asks.</li></ul>'
      +src('Takayama City')+more('#old-town');
  }
  function marketsHTML(){
    return '<p class="n2"><b>Two morning markets</b>, every day, free, until about noon.</p>'
      +'<ul class="pl"><li><b>Miyagawa</b>, along the river (Kaji-bashi to Yayoi-bashi): 7:00 to 12:00 Apr to Nov, 8:00 to 12:00 Dec to Mar. About 15 min on foot.</li>'
      +'<li><b>Jinya-mae</b>, in front of Takayama Jinya, farmers only: official pages differ (from 6:00, 7:00 or 8:00 by season). Go from 8:00 in winter. 7 to 10 min on foot.</li>'
      +'<li>Fewer stalls in rain and in winter.</li></ul>'
      +src('Takayama City and the market associations')+more('#markets');
  }
  function jinyaHTML(){
    return '<p class="n2"><b>Takayama Jinya</b>: the only governor&rsquo;s office in Japan whose main building survives.</p>'
      +'<ul class="pl"><li>8:45 to 17:00 (1 Apr to 31 Oct), 8:45 to 16:30 (1 Nov to 31 Mar). Tickets stop 30 min before. <b>Closed 29 Dec to 3 Jan.</b></li>'
      +'<li>500 yen; 18 and under free.</li>'
      +'<li><b>Shoes off</b>, bring a bag for them. No slippers in winter and no heating: thick socks.</li>'
      +'<li>Free English tours, 30 to 40 min, arrive 2 h before closing; book at the counter or +81-577-32-0643.</li></ul>'
      +src('Takayama Jinya')+more('#jinya');
  }
  function festivalHTML(){
    return '<p class="n2"><b>Takayama Festival:</b> spring 14 and 15 April, autumn 9 and 10 October, fixed dates.</p>'
      +'<ul class="pl"><li>Night festival on 14 April and 9 October only. In rain the parade and float display are cancelled, not postponed.</li>'
      +'<li>Do not touch the floats or block the parade for photos; no bins, so take rubbish with you.</li>'
      +'<li>The station shows the lower halves of two full-size floats.</li></ul>'
      +src('Takayama City and the Hida Takayama Tourism and Convention Association')+more('#festival');
  }
  function hallHTML(){
    return '<p class="n2"><b>Festival Floats Exhibition Hall</b>, at Sakurayama Hachiman Shrine: four of the eleven autumn floats.</p>'
      +'<ul class="pl"><li>9:00 to 17:00 (Mar to Nov), 9:00 to 16:30 (Dec to Feb), every day.</li>'
      +'<li>Adults 1,000 yen, high school 600 yen, primary and junior high 500 yen.</li>'
      +'<li>Floats changed in late Mar, late Jul and mid-Nov. About 20 min on foot (1.3 km), or the Machinami Bus.</li></ul>'
      +src('Sakurayama Hachimangu Shrine')+more('#festival');
  }
  function satoHTML(){
    return '<p class="n2"><b>Hida no Sato</b> (Hida Folk Village): over 30 old buildings, thatched farmhouses among them, all open to walk in.</p>'
      +'<ul class="pl"><li>8:30 to 17:00, every day. Adults 700 yen, children 200 yen. Cards accepted.</li>'
      +'<li>Sarubobo Bus, 9 min (combination ticket 1,000 yen), or 20 to 30 min on foot.</li>'
      +'<li><b>Light-ups:</b> 19 to 25 Dec 2026 and 9 Jan to 28 Feb 2027, 17:30 to 20:30 (300 yen).</li>'
      +'<li>Free rubber boots and umbrellas. No wheelchairs or pushchairs lent Dec to Mar (snow).</li></ul>'
      +src('Hida no Sato')+more('#hida-no-sato');
  }
  function winterHTML(){
    return '<ul class="pl"><li><b>Cold and snowy</b> (573 m up): warm coat, gloves, hat and non-skid boots from December to February. No heels; roads can be icy.</li>'
      +'<li><b>Nakabashi light-up:</b> 1 Dec 2026 to 15 Mar 2027, 16:30 to 21:30, 15 min from the East Exit.</li>'
      +'<li><b>Hida no Sato light-ups:</b> 19 to 25 Dec; 9 Jan to 28 Feb, 17:30 to 20:30.</li>'
      +'<li><b>Hyotenka no Mori</b> light-up bus: 9 Jan to 23 Feb 2027, 17:10 from the Bus Center, 3,500 yen.</li>'
      +'<li><b>Nijuyokka-ichi</b> crafts fair: 24 January.</li>'
      +'<li>Bear sightings are reported in the city: be careful.</li></ul>'
      +src('Takayama City and the Hida Takayama Tourism and Convention Association')+more('#winter');
  }
  function beefHTML(){
    return '<p class="n2"><b>Hida beef (Hida-gyu)</b>: from black-haired Japanese cattle raised in Gifu Prefecture for at least 14 months, graded A or B and 5, 4 or 3; other grades are &ldquo;Hida Wagyu&rdquo;.</p>'
      +'<ul class="pl"><li>Known for its fine marbling. Steaks, sukiyaki, shabu-shabu and yakiniku; the tourism association adds burgers, soba and sushi.</li>'
      +'<li>Ask at a tourist information office for places to eat it.</li></ul>'
      +src('Takayama City and the Hida Takayama Tourism and Convention Association')+more('#hida-beef');
  }
  function geroHTML(){
    return '<p class="n2"><b>Gero Onsen</b>: one of Japan&rsquo;s Three Great Hot Springs, about an hour south by train or bus.</p>'
      +'<ul class="pl"><li>Free foot baths around the town, and three public bathhouses.</li>'
      +'<li><b>Yumeguri Tegata</b> bath pass: 2,500 yen, three day-visit baths at member inns within six months, towel included.</li>'
      +'<li>See the Trains and Buses tabs for times.</li></ul>'
      +src('Takayama City and the Gero Onsen Tourism Association')+more('#gero');
  }
  function addTiles(id,list){
    var box=$(id);
    list.forEach(function(n,k){
      var b=document.createElement('button'); b.type='button'; b.className='tile c'+(k%3);
      var ic=document.createElement('span'); ic.className='ic'; ic.setAttribute('aria-hidden','true'); ic.textContent=n[0];
      var tx=document.createElement('span'); tx.className='tx'; tx.textContent=n[1]; b.appendChild(ic); b.appendChild(tx);
      b.addEventListener('click',function(){ openInfo(n[0],n[1],n[2](),b); }); box.appendChild(b);
    });
  }
  addTiles('busTiles',[['\\uD83C\\uDFD4\\uFE0F','Shirakawa-go bus',shiraHTML],['\\uD83D\\uDE8C','Kanazawa and Toyama',kanaHTML],['\\uD83C\\uDF19','Tokyo (Shinjuku)',tokyoHTML],['\\uD83E\\uDDED','Matsumoto, Nagoya, Kyoto, Osaka',otherBusHTML],['\\uD83D\\uDEB6','Town buses',townHTML],['\\uD83C\\uDFE0','Sarubobo Bus, Hida no Sato',saruHTML],['\\uD83C\\uDFAB','Two-day bus pass',passHTML],['\\uD83D\\uDE95','Taxis and walking',taxiHTML],['\\u2668\\uFE0F','Bus to Gero',geroBusHTML]]);
  addTiles('trainTiles',[['\\u23F0','To Nagoya: first and last',nagoyaHTML],['\\u26A0\\uFE0F','New Year: all reserved',newYearHTML],['\\uD83D\\uDE86','To Toyama',toyamaHTML],['\\uD83D\\uDE84','Osaka and Kyoto',osakaHTML],['\\uD83C\\uDFAB','Passes',jrpHTML],['\\uD83D\\uDEAA','Tracks and step-free',tracksHTML],['\\u2668\\uFE0F','Gero by train',geroTrainHTML]]);
  addTiles('sightTiles',[['\\uD83C\\uDFEE','The old town',oldTownHTML],['\\uD83D\\uDE47','Old town rules',rulesHTML],['\\uD83D\\uDD52','Morning markets',marketsHTML],['\\uD83C\\uDFEF','Takayama Jinya',jinyaHTML],['\\u26E9\\uFE0F','Takayama Festival',festivalHTML],['\\uD83C\\uDFDB\\uFE0F','Festival floats hall',hallHTML],['\\uD83C\\uDFE0','Hida no Sato',satoHTML],['\\u2744\\uFE0F','Winter and light-ups',winterHTML],['\\uD83C\\uDF7D\\uFE0F','Hida beef',beefHTML],['\\u2668\\uFE0F','Gero Onsen',geroHTML]]);
  /* tabs */
  var tabs=[].slice.call(document.querySelectorAll('.tabs button'));
  function go(name,focus){
    hideAll();
    tabs.forEach(function(b){ var on=b.getAttribute('data-tab')===name; b.setAttribute('aria-selected',on?'true':'false'); b.tabIndex=on?0:-1; $('p-'+(b.getAttribute('data-tab')==='arrive'?'arrive':b.getAttribute('data-tab'))).hidden=!on; });
    $('panels').scrollTop=0;
    try{ history.replaceState(null,'','#'+name); }catch(e){}
    if(focus){ var cur=tabs.filter(function(b){return b.getAttribute('data-tab')===name;})[0]; if(cur) cur.focus(); }
  }
  tabs.forEach(function(b,i){
    b.addEventListener('click',function(){ go(b.getAttribute('data-tab')); });
    b.addEventListener('keydown',function(e){ var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0; if(d){ e.preventDefault(); go(tabs[(i+d+tabs.length)%tabs.length].getAttribute('data-tab'),true); } });
  });
  var h=(location.hash||'').replace('#',''); go(/^(find|buses|trains|sights|help)$/.test(h)?h:'find');
  function oldGoHTML(){
    return '<p class="n2">Walk: about <b>12 to 15 min</b> from the station to the old town (Sanmachi); the Nakabashi bridge is about 15 min from the East Exit. Or take the <b>Takumi Bus</b> (a 20-min loop, 8:05 to 16:50) or the <b>Machinami Bus</b> to &ldquo;Sanmachi-dori&rdquo; from the Takayama Bus Terminal: 100 yen, cash only.</p>';
  }
  $('domeBtn').addEventListener('click',function(){ try{ pgTrack('pg_tile',{tab:'find',item:'oldtown_shortcut'}); }catch(e){} openInfo('\\uD83D\\uDEB6','To the old town',oldGoHTML()+rulesHTML(),$('domeBtn')); });
  /* offline status and install */
  var st=$('status'), saved=false;
  function paint(){
    if(!navigator.onLine){ st.className='status off'; st.textContent=saved?'Offline: saved copy':'Offline'; }
    else if(saved){ st.className='status saved'; st.textContent='Saved for offline use'; }
    else { st.className='status'; st.textContent='Online'; }
  }
  window.addEventListener('online',paint); window.addEventListener('offline',paint); paint();
  if('serviceWorker' in navigator){
    navigator.serviceWorker.register('/takayama-sw.js',{scope:'/takayama-pocket',updateViaCache:'none'})
      .then(function(){ return navigator.serviceWorker.ready; })
      .then(function(){ return caches.has('takayama-pocket-v1'); })
      .then(function(ok){ saved=!!ok; if(!saved){ setTimeout(function(){ caches.has('takayama-pocket-v1').then(function(k){ saved=!!k; paint(); }); },2500);} paint(); })
      .catch(function(){ paint(); });
  }
  /* install help: shown first, in the person's own phone type */
  var ua=navigator.userAgent||'';
  var isIOS=/iPad|iPhone|iPod/.test(ua)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
  var isAnd=/Android/.test(ua);
  var mobile=isIOS||isAnd;
  var standalone=!!(window.navigator.standalone||(window.matchMedia&&window.matchMedia('(display-mode: standalone)').matches));
  function flag(k,v){ try{ if(v===undefined) return localStorage.getItem(k); localStorage.setItem(k,v); }catch(e){} return null; }
  var strip=$('instStrip'), dp=null;
  function needed(){ return mobile&&!standalone&&flag('tkyInstalled')!=='1'; }
  function refresh(){
    var n=needed(); strip.hidden=!n;
    $('instHow').hidden=!n; $('instDesk').hidden=mobile;
    if(standalone||flag('tkyInstalled')==='1'){ $('install').hidden=true; }
  }
  var SHARE='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12"/><path d="M8 7l4-4 4 4"/><path d="M6 11H5a1 1 0 0 0-1 1v8a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-8a1 1 0 0 0-1-1h-1"/></svg>';
  var PLUS='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="3"/><path d="M12 8v8M8 12h8"/></svg>';
  var DOTS='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="12" cy="5" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="12" cy="19" r="2"/></svg>';
  var DOWN='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11"/><path d="M7 11l5 5 5-5"/><path d="M5 20h14"/></svg>';
  function steps(list){ return '<ol class="istep">'+list.map(function(x,i){ return '<li><span class="n">'+(i+1)+'</span>'+x[0]+'<span>'+x[1]+'</span></li>'; }).join('')+'</ol>'; }
  function openInst(){
    pgTrack('pg_install_view',{via:instVia}); instVia='help';
    var h='<p class="lede">Do this once, now, while you have signal. Then it opens like an app, even with no internet.</p>';
    if(isIOS){
      h+=steps([[SHARE,'Tap the <b>Share</b> button (a square with an arrow) in Safari'],[PLUS,'Scroll down and tap <b>Add to Home Screen</b>'],['','Tap <b>Add</b>']]);
      h+='<div class="tipbox">Cannot see Share? Tap the <b>&middot;&middot;&middot;</b> button first. Not in Safari (for example Chrome, Instagram or Facebook)? Open this page in <b>Safari</b> first.</div>';
    } else if(dp){
      h+='<button type="button" class="close" id="instGo">Install now</button>';
      h+='<div class="tipbox">Or tap the menu <b>&#8942;</b> in Chrome, then <b>Install app</b> or <b>Add to Home screen</b>.</div>';
    } else {
      h+=steps([[DOTS,'Tap the menu <b>&#8942;</b> (three dots) in Chrome'],[DOWN,'Tap <b>Install app</b> or <b>Add to Home screen</b>'],['','Tap <b>Install</b> or <b>Add</b>']]);
      h+='<div class="tipbox">Do not see it? Open this page in Chrome and try again.</div>';
    }
    h+='<div class="row2"><button type="button" class="close ghost" id="instLater">Later</button><button type="button" class="close" id="instDone">I added it</button></div>';
    $('instBody').innerHTML=h;
    lastTile=document.activeElement&&document.activeElement.focus?document.activeElement:null;
    hideAll(); inst.hidden=false; scrim.hidden=false; inst.scrollTop=0;
    var go=$('instGo'); if(go){ go.addEventListener('click',function(){ if(!dp) return; dp.prompt(); try{ dp.userChoice.then(function(r){ if(r&&r.outcome) pgTrack('pg_install_prompt',{outcome:r.outcome}); if(r&&r.outcome==='accepted') markInstalled(); }); }catch(e){} dp=null; closeSheet(); }); }
    $('instLater').addEventListener('click',closeSheet);
    $('instDone').addEventListener('click',function(){ markInstalled(); closeSheet(); });
    (go||$('instDone')).focus();
  }
  function markInstalled(){ flag('tkyInstalled','1'); refresh(); }
  strip.addEventListener('click',function(){ instVia='strip'; openInst(); });
  $('instBtn').addEventListener('click',function(){ instVia='help'; openInst(); });
  /* show this to staff */
  var ASK=[
    ['basics','👋','Hello','こんにちは。','Konnichiwa.','Hello.'],
    ['basics','🙏','Thank you','ありがとうございます。','Arigatou gozaimasu.','Thank you very much.'],
    ['basics','🙇','Excuse me','すみません。','Sumimasen.','Excuse me. Or: I am sorry.'],
    ['basics','👌','No thanks','大丈夫です。','Daijoubu desu.','I am fine, no thank you.'],
    ['basics','❓','I do not understand','分かりません。','Wakarimasen.','I do not understand.'],
    ['basics','🐢','Slowly, please','ゆっくりお願いします。','Yukkuri onegai shimasu.','Please speak slowly.'],
    ['basics','🔁','Once more','もう一度お願いします。','Mou ichido onegai shimasu.','One more time, please.'],
    ['basics','⏳','One moment','ちょっと待ってください。','Chotto matte kudasai.','Please wait a moment.'],
    ['basics','✍️','Write it down','書いてください。','Kaite kudasai.','Please write it down.'],
    ['basics','🗣️','English?','英語を話せる人はいますか？','Eigo o hanaseru hito wa imasu ka?','Is there someone who speaks English?'],
    ['where','🚻','Toilet','トイレはどこですか？','Toire wa doko desu ka?','Where is the toilet?'],
    ['where','🚪','Exit','出口はどこですか？','Deguchi wa doko desu ka?','Where is the exit?'],
    ['where','➡️','Entrance','入口はどこですか？','Iriguchi wa doko desu ka?','Where is the entrance?'],
    ['where','🛗','Lift','エレベーターはどこですか？','Erebeetaa wa doko desu ka?','Where is the lift?'],
    ['where','☕','Coffee','コーヒーはどこですか？','Koohii wa doko desu ka?','Where is the coffee?'],
    ['where','💧','Water','お水はどこですか？','Omizu wa doko desu ka?','Where is the water?'],
    ['where','🏪','Konbini','コンビニはどこですか？','Konbini wa doko desu ka?','Where is a convenience store?'],
    ['where','🍜','Food','食事ができる所はどこですか？','Shokuji ga dekiru tokoro wa doko desu ka?','Where can I eat?'],
    ['where','🏧','ATM','ATMはどこですか？','Eetiiemu wa doko desu ka?','Where is an ATM?'],
    ['where','🔐','Coin locker','コインロッカーはどこですか？','Koin rokkaa wa doko desu ka?','Where are the coin lockers?'],
    ['where','ℹ️','Information','案内所はどこですか？','Annaijo wa doko desu ka?','Where is the information counter?'],
    ['where','💊','Pharmacy','薬局はどこですか？','Yakkyoku wa doko desu ka?','Where is a pharmacy?'],
    ['shop','💴','How much?','いくらですか？','Ikura desu ka?','How much is it?'],
    ['shop','👉','This one','これをください。','Kore o kudasai.','This one, please.'],
    ['shop','💳','Card OK?','カードは使えますか？','Kaado wa tsukaemasu ka?','Can I pay by card?'],
    ['shop','♨️','Heat it up','温めてください。','Atatamete kudasai.','Please heat it up.'],
    ['shop','🛍️','A bag, please','袋をください。','Fukuro o kudasai.','A bag, please.'],
    ['shop','🙅','No bag','袋はいりません。','Fukuro wa irimasen.','I do not need a bag.'],
    ['shop','🧾','Receipt','レシートをください。','Reshiito o kudasai.','A receipt, please.'],
    ['shop','🏷️','Tax-free?','免税で買えますか？','Menzei de kaemasu ka?','Can I buy this tax-free?'],
    ['shop','👗','Fitting room','試着室はどこですか？','Shichakushitsu wa doko desu ka?','Where is the fitting room?'],
    ['shop','📏','Bigger size?','もっと大きいサイズはありますか？','Motto ookii saizu wa arimasu ka?','Do you have a bigger size?'],
    ['eat','👥','Two people','二人です。','Futari desu.','Two people.'],
    ['eat','👤','One person','一人です。','Hitori desu.','One person.'],
    ['eat','📖','Menu, please','メニューをください。','Menyuu o kudasai.','The menu, please.'],
    ['eat','🔤','English menu?','英語のメニューはありますか？','Eigo no menyuu wa arimasu ka?','Do you have an English menu?'],
    ['eat','🥤','Water, please','お水をください。','Omizu o kudasai.','Water, please.'],
    ['eat','🍴','A fork','フォークをください。','Fooku o kudasai.','A fork, please.'],
    ['eat','🧾','The bill','お会計をお願いします。','Okaikei o onegai shimasu.','The bill, please.'],
    ['eat','😋','Delicious','おいしいです。','Oishii desu.','It is delicious.'],
    ['eat','🌶️','Not spicy?','辛くないものはありますか？','Karakunai mono wa arimasu ka?','Do you have something not spicy?'],
    ['eat','🥗','No meat or fish','肉と魚は食べません。','Niku to sakana wa tabemasen.','I do not eat meat or fish.'],
    ['eat','⚠️','Food allergy','食物アレルギーがあります。','Shokumotsu arerugii ga arimasu.','I have a food allergy. Write or point to what you cannot eat.'],
    ['sights','🎟️','Ticket counter','チケット売り場はどこですか？','Chiketto uriba wa doko desu ka?','Where is the ticket counter?'],
    ['sights','⏱️','Wait time','待ち時間はどのくらいですか？','Machijikan wa dono kurai desu ka?','How long is the wait?'],
    ['sights','🚶','End of the line','列の最後尾はどこですか？','Retsu no saikoubi wa doko desu ka?','Where is the end of the line?'],
    ['sights','📸','Photo, please','写真を撮っていただけますか？','Shashin o totte itadakemasu ka?','Could you take a photo of us?'],
    ['sights','🕒','Open until?','何時まで開いていますか？','Nanji made aite imasu ka?','Until what time is it open?'],
    ['sights','🪑','Place to rest','休める所はどこですか？','Yasumeru tokoro wa doko desu ka?','Where can I rest?'],
    ['sights','🗺️','Map, please','地図をください。','Chizu o kudasai.','A map, please.'],
    ['sights','👶','Stroller','ベビーカーを借りられますか？','Bebiikaa o kariraremasu ka?','Can I rent a stroller?'],
    ['sights','♿','Wheelchair rental','車いすを借りられますか？','Kuruma-isu o kariraremasu ka?','Can I rent a wheelchair?'],
    ['sights','📦','Lost and found','落とし物の窓口はどこですか？','Otoshimono no madoguchi wa doko desu ka?','Where is the lost and found?'],
    ['go','🗺️','Show on map','この場所へはどう行けばいいですか？','Kono basho e wa dou ikeba ii desu ka?','How do I get to this place? Show it on your phone.'],
    ['go','🥾','Is it far?','遠いですか？','Tooi desu ka?','Is it far?'],
    ['go','🚉','Nearest station','一番近い駅はどこですか？','Ichiban chikai eki wa doko desu ka?','Where is the nearest station?'],
    ['go','🔢','Which platform?','何番ホームですか？','Nanban hoomu desu ka?','Which platform is it?'],
    ['go','🎫','Buy a ticket','切符はどこで買えますか？','Kippu wa doko de kaemasu ka?','Where can I buy a ticket?'],
    ['go','🌙','Last train','終電は何時ですか？','Shuuden wa nanji desu ka?','What time is the last train?'],
    ['go','\U0001F68C','Bus Center','濃飛バスセンターはどこですか？','Nouhi basu sentaa wa doko desu ka?','Where is the Nohi Bus Center?'],
    ['go','\U0001F3EE','Old town','古い町並はどこですか？','Furui machinami wa doko desu ka?','Where is the old town (Sanmachi)?'],
    ['go','\U0001F9FA','Morning market','朝市はどこですか？','Asaichi wa doko desu ka?','Where is the morning market?'],
    ['go','\U0001F3D4️','Shirakawa-go?','これは白川郷に行きますか？','Kore wa Shirakawa-gou ni ikimasu ka?','Does this go to Shirakawa-go?'],
    ['go','\U0001F3E0','Hida no Sato?','これは飛騨の里に行きますか？','Kore wa Hida no Sato ni ikimasu ka?','Does this go to Hida no Sato (Hida Folk Village)?'],
    ['go','\U0001F689','Takayama Station?','これは高山駅に行きますか？','Kore wa Takayama-eki ni ikimasu ka?','Does this go to Takayama Station?'],
    ['go','\U0001F4DE','Call a taxi','タクシーを呼んでください。','Takushii o yonde kudasai.','Please call a taxi.'],
    ['go','\U0001F4CD','Take me here','この住所までお願いします。','Kono juusho made onegai shimasu.','Please take me to this address. Show the address on your phone.'],
    ['stn','\U0001F686','Hida train?','特急ひだの乗り場はどこですか？','Tokkyuu Hida no noriba wa doko desu ka?','Where do I board the Limited Express Hida?'],
    ['stn','\U0001F3AB','JR Pass OK?','ジャパン・レール・パスは使えますか？','Japan Reeru Pasu wa tsukaemasu ka?','Can I use the Japan Rail Pass?'],
    ['stn','\U0001F4BA','Reserve a seat','指定席をお願いします。','Shiteiseki o onegai shimasu.','A reserved seat, please.'],
    ['stn','\U0001F68C','Book a bus seat','バスの座席を予約したいです。','Basu no zaseki o yoyaku shitai desu.','I would like to book a seat on the bus.'],
    ['stn','\U0001F9F3','Big suitcase','大きなスーツケースがあります。','Ooki na suutsukeesu ga arimasu.','I have a big suitcase.'],
    ['stn','\U0001F6AA','East Exit','東口はどこですか？','Higashi-guchi wa doko desu ka?','Where is the East Exit?'],
    ['stn','\U0001F6AA','West Exit','西口はどこですか？','Nishi-guchi wa doko desu ka?','Where is the West Exit?'],
    ['stn','\U0001F9F3','Left luggage','手荷物預かり所はどこですか？','Tenimotsu azukarisho wa doko desu ka?','Where can I leave my luggage?'],
    ['stn','\U0001F3AB','Bus pass','２日フリーきっぷはどこで買えますか？','Futsuka furii kippu wa doko de kaemasu ka?','Where can I buy the two-day bus pass?'],
    ['stn','ℹ️','Tourist information','観光案内所はどこですか？','Kankou annaijo wa doko desu ka?','Where is the tourist information office?'],
    ['stn','\U0001F9F3','Coin lockers','コインロッカーはどこですか？','Koin rokkaa wa doko desu ka?','Where are the coin lockers?'],
    ['stn','\U0001F3E7','ATM','近くにATMはありますか？','Chikaku ni eetiiemu wa arimasu ka?','Is there an ATM near here?'],
    ['stn','\U0001F4B4','Cash only?','現金だけですか？','Genkin dake desu ka?','Is it cash only?'],
    ['stn','\U0001F4E6','Lost property','忘れ物をしました。','Wasuremono o shimashita.','I left something behind.'],
    ['help','🆘','Help me','すみません、助けてください。','Sumimasen, tasukete kudasai.','Excuse me, please help me.'],
    ['help','🤒','I feel sick','具合が悪いです。助けてください。','Guai ga warui desu. Tasukete kudasai.','I feel sick. Please help me.'],
    ['help','🚑','Ambulance','救急車を呼んでください。','Kyuukyuusha o yonde kudasai.','Please call an ambulance.'],
    ['help','🚓','Police','警察を呼んでください。','Keisatsu o yonde kudasai.','Please call the police.'],
    ['help','🏥','Hospital','病院はどこですか？','Byouin wa doko desu ka?','Where is a hospital?'],
    ['help','💊','Need medicine','薬が欲しいです。','Kusuri ga hoshii desu.','I need medicine.'],
    ['help','♿','Wheelchair','車いすをお願いします。','Kuruma-isu o onegai shimasu.','A wheelchair, please.'],
    ['help','🛂','Lost passport','パスポートをなくしました。','Pasupooto o nakushimashita.','I lost my passport.'],
    ['help','👛','Lost wallet','財布をなくしました。','Saifu o nakushimashita.','I lost my wallet.'],
    ['help','📱','Lost phone','スマホをなくしました。','Sumaho o nakushimashita.','I lost my phone.'],
    ['help','🧳','Lost bag','かばんをなくしました。','Kaban o nakushimashita.','I lost my bag.'],
    ['help','🧒','Lost child','子どもがいなくなりました。助けてください。','Kodomo ga inaku narimashita. Tasukete kudasai.','My child is missing. Please help me.']];
  var ASKC=[['basics','Basics','👋'],['where','Where is&hellip;?','📍'],['shop','Shopping','🛍️'],['eat','Eating out','🍜'],['sights','Sights','🎡'],['go','Getting around','🚆'],['stn','At the station','\U0001F689'],['help','Help','🆘']];
  var askCat='basics'; try{ var sc=localStorage.getItem('tkyAskCat'); if(sc&&ASKC.some(function(c){return c[0]===sc;})) askCat=sc; }catch(e){}
  var askT=$('askTiles'), askC=$('askCats');
  function jaVoices(){ try{ return window.speechSynthesis.getVoices().filter(function(v){return /^ja/i.test(v.lang);}); }catch(e){ return []; } }
  function canSpeak(){ try{ if(!('speechSynthesis' in window)||typeof SpeechSynthesisUtterance==='undefined') return false; var all=window.speechSynthesis.getVoices(); return !all.length||jaVoices().length>0; }catch(e){ return false; } }
  function speakJp(txt){ try{ var ss=window.speechSynthesis; ss.cancel(); var u=new SpeechSynthesisUtterance(txt); u.lang='ja-JP'; u.rate=0.85; var vs=jaVoices(); if(vs.length) u.voice=vs[0]; ss.speak(u); }catch(e){} }
  try{ window.speechSynthesis.getVoices(); window.speechSynthesis.addEventListener('voiceschanged',function(){}); }catch(e){}
  function paintAsk(){
    [].forEach.call(askC.children,function(b){ b.setAttribute('aria-pressed',b.getAttribute('data-c')===askCat?'true':'false'); });
    askT.textContent=''; var n=0;
    ASK.filter(function(a){return a[0]===askCat;}).forEach(function(a){
      var b=document.createElement('button'); b.type='button'; b.className='tile c'+(n++%3);
      var ic=document.createElement('span'); ic.className='ic'; ic.setAttribute('aria-hidden','true'); ic.textContent=a[1];
      var tx=document.createElement('span'); tx.className='tx'; tx.textContent=a[2];
      b.appendChild(ic); b.appendChild(tx);
      b.addEventListener('click',function(){
        var h='<p class="jp"></p><p class="rom"></p><p class="en2"></p>'+(canSpeak()?'<p><button type="button" class="big" id="playJp" style="width:100%;font-size:1.15rem">&#128266; Play</button></p>':'');
        openInfo(a[1],'Show this, or play it',h,b);
        var q=shB.querySelectorAll('p'); q[0].textContent=a[3]; q[1].textContent=a[4]; q[2].textContent=a[5];
        var pb=$('playJp'); if(pb) pb.addEventListener('click',function(){ speakJp(a[3]); });
      });
      askT.appendChild(b);
    });
  }
  ASKC.forEach(function(c){
    var b=document.createElement('button'); b.type='button'; b.setAttribute('data-c',c[0]); var ci=document.createElement('span'); ci.className='ci'; ci.setAttribute('aria-hidden','true'); ci.textContent=c[2]; var cl=document.createElement('span'); cl.innerHTML=c[1]; b.appendChild(ci); b.appendChild(cl);
    b.addEventListener('click',function(){ askCat=c[0]; try{localStorage.setItem('tkyAskCat',c[0]);}catch(e){} paintAsk(); });
    askC.appendChild(b);
  });
  paintAsk();
  /* Help: two screens (phrases, then phone numbers) */
  (function(){
    var hp1=$('hp1'), hp2=$('hp2'), htrack=$('htrack'), hpager=$('hpager'), hpage=0, hTimer=null;
    function hslide(p){
      hpage=p; if(hTimer){ clearTimeout(hTimer); hTimer=null; }
      var pn=document.querySelector('.panels'); if(pn) pn.scrollTop=0;
      var on=p?hp2:hp1, off=p?hp1:hp2;
      on.classList.remove('off'); on.removeAttribute('aria-hidden'); on.inert=false;
      off.setAttribute('aria-hidden','true'); off.inert=true;
      htrack.style.transform='translateX('+(p?'-100%':'0')+')';
      hTimer=setTimeout(function(){ off.classList.add('off'); hTimer=null; },320);
    }
    hp2.inert=true;
    $('hnav1').appendChild(pill('pgnext','\\u2192','Phone numbers','Emergency, help in English, the station',function(){ hslide(1); }));
    $('hnav2').appendChild(pill('pgback','\\u2190','Back','Say it in Japanese',function(){ hslide(0); }));
    var sx=0, sy=0, on=false;
    hpager.addEventListener('touchstart',function(e){ if(e.touches.length!==1){on=false;return;} on=true; sx=e.touches[0].clientX; sy=e.touches[0].clientY; },{passive:true});
    hpager.addEventListener('touchend',function(e){
      if(!on) return; on=false; var t=e.changedTouches[0], dx=t.clientX-sx, dy=t.clientY-sy;
      if(Math.abs(dx)>60 && Math.abs(dx)>1.6*Math.abs(dy)){ if(dx<0 && hpage===0) hslide(1); else if(dx>0 && hpage===1) hslide(0); }
    },{passive:true});
  })();
  /* send this guide */
  if(navigator.share){
    $('shareCard').hidden=false;
    $('shareBtn').addEventListener('click',function(){ try{ navigator.share({title:'Takayama Station Pocket Guide',url:location.origin+location.pathname+'?src=share'}); }catch(e){} });
  }
  window.addEventListener('beforeinstallprompt',function(e){ e.preventDefault(); dp=e; });
  window.addEventListener('appinstalled',function(){ pgTrack('pg_installed',{via:'browser'}); markInstalled(); if(!inst.hidden) closeSheet(); });
  /*__PG_HOOKS__*/
  refresh();
  if(needed()&&!flag('tkyIntro')&&AUTO_INSTALL_SHEET){ flag('tkyIntro','1'); setTimeout(function(){ if(sheet.hidden&&inst.hidden){ instVia='auto'; openInst(); } },700); }
})();
</script>
</body>
</html>
"""
_GYG_POCKET = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-takayama-pocket" % (quote("takayama walking tour"), GYG_PARTNER)
POCKET_HTML = (POCKET_HTML.replace("__CSS__", POCKET_CSS).replace("__FINDER_JSON__", json.dumps(FINDER_DATA, ensure_ascii=False)).replace("__KLP_JSON__", json.dumps({k: v for k, v in KLK.items() if v}))
               .replace("__PG_BOOT__", PG_BOOT).replace("/*__PG_HOOKS__*/", PG_HOOKS).replace("__GUIDE_URL__", URL)
               .replace("__GYG_POCKET__", html.escape(_GYG_POCKET)))
if re.search(r"\b(India|Indian|INR|Rs\.?|rupee|lakh|Aadhaar|UPI|VFS|BLS)\b|₹", re.sub(r"<script[^>]*>.*?</script>", "", POCKET_HTML, flags=re.S)):
    die("neutral-rule violation in the pocket guide")
for _bad in ("kanazawa-pocket", "Kenrokuen", "kenrokuen", "knzTerm", "knzInstalled", "knzIntro", "knzAskCat", "Higashi Chaya", "Loop Bus", "Komatsu", "Omicho", "Hakata", "Sapporo", "kenGoHTML"):
    if _bad in POCKET_HTML:
        die("leftover Kanazawa, Hakata or Sapporo text in the Takayama Station Pocket Guide: %r" % _bad)
if re.search(r"\b(?:199|100) for (?:an ambulance|the police)", POCKET_HTML) or 'href="tel:199"' in POCKET_HTML or 'href="tel:100"' in POCKET_HTML:
    die("the wrong emergency numbers from hida.jp are in the Pocket Guide")
if re.search(r"__[A-Z][A-Z_]+__", POCKET_HTML):
    die("placeholder left in the Takayama Station Pocket Guide: %r" % re.search(r"__[A-Z][A-Z_]+__", POCKET_HTML).group(0))
for _bad in (" app.", " app ", "free Pocket", "Install the", "Install this"):
    if _bad in re.sub(r"<script[^>]*>.*?</script>", "", POCKET_HTML, flags=re.S):
        die("Pocket Guide wording rule: %r" % _bad)

POCKET_SW = """/* Takayama Station Pocket Guide service worker. Bump V when the page changes shape. */
var V='takayama-pocket-v1';
var PAGE='/takayama-pocket';
var SHELL=[PAGE,'/takayama-pocket.webmanifest','/favicon-32.png','/images/takayama-icon-v2-192.png','/images/takayama-icon-v2-512.png','/images/takayama-icon-v2-maskable-512.png','/images/takayama-apple-touch-180.png'];
self.addEventListener('install',function(e){
  e.waitUntil(caches.open(V).then(function(c){return c.addAll(SHELL);}).then(function(){return self.skipWaiting();}));
});
self.addEventListener('activate',function(e){
  e.waitUntil(caches.keys().then(function(ks){
    return Promise.all(ks.filter(function(k){return k.indexOf('takayama-pocket-')===0&&k!==V;}).map(function(k){return caches.delete(k);}));
  }).then(function(){return self.clients.claim();}));
});
function pageFirst(req){
  return new Promise(function(resolve){
    var done=false;
    function fromCache(){ return caches.match(PAGE).then(function(m){ if(m&&!done){done=true;resolve(m);} return m; }); }
    var t=setTimeout(fromCache,3000);
    fetch(req).then(function(res){
      clearTimeout(t);
      var cp=(res&&res.ok)?res.clone():null;
      if(!done){done=true;resolve(res);}
      if(cp){ caches.open(V).then(function(c){c.put(PAGE,cp);}); }
    }).catch(function(){
      clearTimeout(t);
      fromCache().then(function(m){ if(!m&&!done){done=true;resolve(Response.error());} });
    });
  });
}
self.addEventListener('fetch',function(e){
  var r=e.request;
  if(r.method!=='GET') return;
  var u=new URL(r.url);
  if(u.origin!==location.origin) return;
  if(r.mode==='navigate'){
    if(u.pathname!==PAGE) return;
    e.respondWith(pageFirst(r));
    return;
  }
  e.respondWith(caches.match(r).then(function(m){return m||fetch(r);}));
});
"""
POCKET_MANIFEST = json.dumps({
    "name": "Takayama Station Pocket Guide",
    "short_name": "Takayama",
    "description": "A simple Takayama Station helper that works offline: which exit, lockers, the buses to Shirakawa-go and Kanazawa, the Hida trains, the old town and the markets.",
    "start_url": POCKET_PATH,
    "scope": POCKET_PATH,
    "display": "standalone",
    "background_color": THEME,
    "theme_color": "#1a1a3e",
    "lang": "en",
    "icons": [
        {"src": "/images/takayama-icon-v2-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "/images/takayama-icon-v2-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "/images/takayama-icon-v2-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}, indent=2) + "\n"
PUB = os.path.join(ROOT, "public")
for _ic in ("takayama-icon-v2-192.png", "takayama-icon-v2-512.png", "takayama-icon-v2-maskable-512.png", "takayama-apple-touch-180.png"):
    if not os.path.isfile(os.path.join(PUB, "images", _ic)):
        die("pocket guide icon missing: public/images/" + _ic + " (the service worker would fail to install without it)")


# ---- anchors for the Japan guide link and the sitemap: check everything before writing anything
MARK = "takayama-station-guide link"
jp = open(TEMPLATE, encoding="utf-8").read()
jp_new = jp
if MARK not in jp:
    anchor = re.search(r'(<!-- kanazawa-station-guide link -->\s*<p>.*?</p>)', jp, re.S)
    if not anchor:
        die("anchor for the Japan guide link (Kanazawa Station sentence) not found: run the Kanazawa Station generator (w109) first")
    add = ('\n\n<!-- %s -->\n<p>Going to Takayama on the Limited Express Hida, or on to Shirakawa-go by bus? Our <a href="/blog/%s">Takayama Station guide</a> covers the exits, '
           'the lockers, the Nohi Bus Center and its buses to Shirakawa-go and Kanazawa, the Hida trains and their New Year reserved-seat period, the old town, the morning markets and Takayama Jinya.</p>') % (MARK, SLUG)
    jp_new = jp.replace(anchor.group(1), anchor.group(1) + add, 1)

sm = open(SITEMAP, encoding="utf-8").read()
orig = sm
if ("/blog/%s</loc>" % SLUG) not in sm:
    entry = ("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n") % (URL, TODAY)
    if "</urlset>" not in sm:
        die("sitemap has no </urlset>")
    sm = sm.replace("</urlset>", entry + "</urlset>", 1)
rx = re.compile(r"(<loc>%s/blog/japan-travel-packing-guide</loc>\s*<lastmod>)[^<]*(</lastmod>)" % re.escape(SITE))
if not rx.search(sm):
    die("sitemap entry for the Japan guide not found")
sm = rx.sub(lambda _m: _m.group(0) if re.search(r"<lastmod>([^<]*)", _m.group(0)).group(1) >= TODAY else _m.group(1) + TODAY + _m.group(2), sm, count=1)  # only move the date forward


def make_card_img(write=False):
    """A plain dark title card (as kanazawa-station-card-680.webp): no photo, so a name and the drawn red Nakabashi bridge."""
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
    import math
    W, H, S = 680, 340, 2   # drawn at twice the size, then scaled down for smooth edges
    im = Image.new("RGB", (W * S, H * S))
    px = im.load()
    c0, c1 = (15, 15, 35), (30, 64, 175)
    for y in range(H * S):
        for x in range(W * S):
            t = min(1.0, max(0.0, (x / (W * S)) * 0.55 + (y / (H * S)) * 0.45))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3))
    d = ImageDraw.Draw(im)
    big = ImageFont.truetype(fb, 46 * S)
    small = ImageFont.truetype(fr, 21 * S)
    d.text((44 * S, 112 * S), "Takayama", font=big, fill=(255, 255, 255))
    d.text((44 * S, 166 * S), "Station", font=big, fill=(255, 255, 255))
    d.text((46 * S, 238 * S), "Hida train, buses, old town", font=small, fill=(201, 209, 240))
    # the red Nakabashi bridge: a shallow arch with a railing and posts, over the river
    red, dark, water, light = (214, 48, 49), (120, 24, 26), (64, 112, 196), (255, 209, 102)
    ox, oy = 430 * S, 120 * S

    def P(x, y):
        return (ox + x * S, oy + y * S)

    def arch(y0, rise, x0=0, x1=220):
        return [P(x0 + (x1 - x0) * i / 40.0, y0 - rise * math.sin(math.pi * i / 40.0)) for i in range(41)]
    deck_top, deck_bot = arch(96, 34), arch(108, 34)
    d.polygon(deck_top + deck_bot[::-1], fill=red)
    rail = arch(70, 34)
    d.line(rail, fill=red, width=5 * S)
    for i in range(0, 41, 5):
        x, y = rail[i]
        _, y2 = deck_top[i]
        d.line((x, y, x, y2), fill=red, width=4 * S)
    for x in (30, 190):   # piers
        d.rectangle(P(x - 5, 100 - 34 * math.sin(math.pi * x / 220.0) + 10) + P(x + 5, 150), fill=dark)
    for k, yy in enumerate((150, 160, 170)):   # water
        d.line(P(-10 + k * 12, yy) + P(230 - k * 12, yy), fill=water, width=3 * S)
    d.line(P(-14, 186) + P(236, 186), fill=(0, 201, 167), width=5 * S)
    d.ellipse(P(196, -40) + P(214, -22), fill=light)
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
for _name, _content in (("takayama-pocket.html", POCKET_HTML), ("takayama-sw.js", POCKET_SW), ("takayama-pocket.webmanifest", POCKET_MANIFEST)):
    _p = os.path.join(PUB, _name)
    _old = open(_p, encoding="utf-8").read() if os.path.isfile(_p) else None
    if _old != _content:
        open(_p, "w", encoding="utf-8").write(_content)
        changed.append("%s (%s bytes)" % (_name, len(_content.encode("utf-8"))))
if jp_new != jp:
    open(TEMPLATE, "w", encoding="utf-8").write(jp_new)
    changed.append("japan-travel-packing-guide.html (link added)")
if sm != orig:
    open(SITEMAP, "w", encoding="utf-8").write(sm)
    changed.append("sitemap.xml")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)

