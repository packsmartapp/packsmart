#!/usr/bin/env python3
"""
w123: new page /blog/nagoya-station-guide + offline /nagoya-pocket (2 Dec 2026). Nagoya Station (JR Central, the Tokaido
Shinkansen and the Limited Express Hida), with Meitetsu, Kintetsu, the subway and the Aonami line beside it, and the day
trips people come for: Ghibli Park first (the biggest search), LEGOLAND Japan and the SCMaglev and Railway Park on the
Aonami line, the Port of Nagoya Public Aquarium, the two Toyota museums (the plant tours are suspended), Nagoya Castle
(the keep is closed, the Hommaru Palace is open), Atsuta Jingu and Inuyama Castle; arriving from Chubu Centrair; the
station's two sides (Sakura-dori and Taiko-dori), the Shinkansen gates and tracks, tourist information, lockers and bags,
Wi-Fi and cash; the Shinkansen and trains onward (Tokyo, Kyoto and Osaka, the Nozomi all-reserved peak dates and the
Japan Rail Pass Nozomi rule, the Hida to Takayama, Kintetsu to Ise); what to eat in Nagoya; getting around (passes,
Me~guru, IC cards); weather; help.
Built from the Takayama Station generator (w111, itself from w109 and w98): same template, partner-block helpers,
Sources list and Pocket Guide shell (flex column, .panels, bottom .tabs, .sheet via openInfo, storage prefix "ngy" as w44
expects).

Run from the repo root:  python3 tools/w123_nagoya_station_page.py   (in the chain right after w122)
Then, as for the other guides: w44, w45, w46, w47, w48, w49, w55, w56, w59 (Travel Essentials card), w64, w65, w66,
w67, w69, w73 (the hub's stations), w74, w75, w76, w77, w79, w83, w87, w92, w93, w119, w121, w97 and w72 (see CLAUDE.md).

Facts: ONLY from docs/research/nagoya-sources.md (JR Central's station map, timetable PDFs, Wi-Fi, luggage, TOICA and
Nozomi peak pages; the Japan Rail Pass site; Meitetsu; Kintetsu; the Nagoya City Transportation Bureau; Linimo; Ghibli
Park; Nagoya Castle; Inuyama Castle; the Port of Nagoya Public Aquarium; JR Central's SCMAGLEV and Railway Park; the two
Toyota museums and Toyota Motor Corporation; the Nagoya Convention & Visitors Bureau; MAFF; JMA; the Nagoya International
Center; Aichi Prefecture; read 2 December 2026), with 110, 119 and the Japan Visitor Hotline from
docs/research/japan-basics-sources.md. The note's flags are followed: Ghibli Park leads the sights, with its ticket rules,
the sale rule and the dated February 2027 sale, the scheduled closures and the maintenance closure to 8 December 2026;
its official ticket page is NAMED, and its overseas sellers are not named or linked; no reopening year for Nagoya
Castle's keep; the Toyota plant tours are suspended; the Port of Nagoya Public Aquarium is open; the Inuyama Castle
veranda works of January and February 2027; the visitor bureau's phone numbers are never copied (its Travel Tips page
prints a wrong hotline number): 110, 119 and the Japan Visitor Hotline only, plus numbers from the operators' own pages;
where pages disagree (Atsuta Jingu's Treasure Hall days) the safer wording
is given; journey times are "about". No prices in the article's own words (CLAUDE.md): fares and tickets are named, with
the official page for the current price. Official sources are NAMED in plain text, never linked (D59); partner names
never appear in our own words (D47).

Partner blocks: the Shinkansen tickets box copied from the Shin-Osaka guide (placement jw-shinkansen-nagoya-station) in
the Shinkansen section; a luggage storage line (placement nagoya-station-luggage, the partner's Nagoya page, made through
Travelpayouts on 2 Dec 2026) under the lockers; the eSIM tiles from the Japan guide (placement airalo-nagoya-station); a
tours box with a search for "nagoya tour" (placement gyg-nagoya-station, cmp ps-nagoya-station-guide) after the sights,
with a row of three searches under it (placement gyg-nagoya-station-picks, cmp ps-nagoya-station-guide-1 to -3: Ghibli
Park tours, LEGOLAND Japan, Inuyama Castle tours); the car rental box copied from the Shinkansen's Shinjuku guide
(placement discovercars-nagoya-station-guide) after Getting around. No airport transfer block (the
transfer partner's Nagoya coverage could not be confirmed: its site and Centrair's are behind bot walls) and no Klook
(D46). The Pocket Guide has one labelled partner offer, a tours search at the end of the Sights tab, after the utility
tiles (D51).

Hero: no photo. A drawn scene (tools/hero_scene.py, kind "nagoya-castle-dusk": the castle keep with its green roofs and
the two golden shachihoko). The Travel Essentials and /blog card image public/images/nagoya-station-card-680.webp is
drawn here with Pillow (dark gradient, title, the keep); an existing copy is kept. og:image stays og-default.png.
Home-screen icons: public/images/nagoya-icon-v2-192.png, -512.png, -maskable-512.png and nagoya-apple-touch-180.png
(made 2 Dec 2026 with Playwright; they must exist before this runs).

What it does (idempotent):
  1. Builds public/blog/nagoya-station-guide.html from the site template taken from
     public/blog/japan-travel-packing-guide.html (head, CSS, nav, footer, tracking scripts) plus new body content.
  2. Builds public/nagoya-pocket.html (offline Pocket Guide), nagoya-sw.js and nagoya-pocket.webmanifest
     (cache nagoya-pocket-v1, network-first; later scripts bump it).
  3. Makes public/images/nagoya-station-card-680.webp (680x340 title card) for the Travel Essentials card (w59) and the
     /blog card.
  4. Adds one sentence linking to the new page in the Japan guide (marker: nagoya-station-guide link), right after the
     Takayama Station sentence that w111 adds.
  5. Adds a card to public/blog.html, after the Mt Fuji day trips card (w122).
  6. Adds the page to public/sitemap.xml (and moves the Japan guide's lastmod forward, never back).
It does NOT touch public/travel-essentials.html (the card comes from w59). The Takayama Station guide's link to this page
belongs to w111.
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
OSAKA_GUIDE = os.path.join(BLOG, "osaka-station-guide.html")      # source of the Shinkansen tickets box (as w109)
SJ_GUIDE = os.path.join(BLOG, "shinjuku-station-guide.html")      # source of the car rental box (as w122)
SLUG = "nagoya-station-guide"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-02"
READ_MIN = 18   # placeholder only: w69 sets the real read time from the words on the page

TITLE = "Nagoya Station Guide 2026: Ghibli Park, Shinkansen, Exits, Lockers & Day Trips | PackSmart Blog"
H1 = "Nagoya Station Guide 2026: Ghibli Park, the Shinkansen, Exits, Lockers and Day Trips"
DESC = ("Nagoya Station: which side, Shinkansen gates, lockers, the train from Centrair, and how to reach Ghibli Park, "
        "LEGOLAND, Nagoya Castle and Inuyama.")
KEYWORDS = ("Nagoya Station, Nagoya, Ghibli Park, Ghibli Park tickets, how to get to Ghibli Park, LEGOLAND Japan, SCMaglev and "
            "Railway Park, Nagoya Castle, Atsuta Jingu, Inuyama Castle, Toyota museum, Port of Nagoya Public Aquarium, Centrair "
            "to Nagoya, Nagoya to Takayama, Nagoya Shinkansen, Nagoya lockers, hitsumabushi, Nagoya food, Me~guru")
CARD_IMG = "nagoya-station-card-680.webp"
CARD_TEXT = ("Which side of the station, the Shinkansen gates, lockers, the train from Centrair, and how to reach Ghibli Park, "
             "LEGOLAND, Nagoya Castle, the Toyota museums and Inuyama Castle.")

# ---- official sources (docs/research/nagoya-sources.md), read 2 December 2026. NAMES only (D59: no outbound links).
CHECKED = "Checked 2 December 2026."
_NCVB = "Nagoya Convention & Visitors Bureau: "
SRC = {
    "jrcmap": "JR Central: Nagoya Station map and platform guide (English)",
    "jrcstation": "JR Central: Nagoya Station page (Japanese)",
    "jrctt": "JR Central: Tokaido and Sanyo Shinkansen timetable (from 14 March 2026)",
    "jrcnozomi": "JR Central: Nozomi trains are all reserved seating during the peak periods",
    "jrcluggage": "JR Central: Shinkansen luggage information",
    "jrcwifi": "JR Central: JR-Central Free Wi-Fi Service",
    "jrctoica": "JR Central: Tokai IC Card (TOICA)",
    "jrcmuseum": "JR Central: SCMAGLEV and Railway Park (facilities and access)",
    "jrp": "Japan Rail Pass (JR Group): use of Nozomi and Mizuho trains",
    "jrchida": "JR Central: the Limited Express Hida timetable (March 2026) and its New Year all-reserved notice",
    "meitetsu": "Meitetsu: from and to the airport, the first class car ticket (μticket) and Tap to Ride",
    "manaca": "Meitetsu: IC card manaca",
    "kintetsu": "Kintetsu Railway: from Chubu Centrair, time to each tourist spot, and the Kintetsu Rail Pass",
    "kotsu": "Nagoya City Transportation Bureau: City Bus & Subway Guide (December 2026)",
    "linimo": "Aichi Rapid Transit (Linimo): stations and journey times, and the year-end timetable (Japanese)",
    "aonami": "Nagoya Rinkai Rapid Transit (Aonami Line): tickets (Japanese)",
    "ghibli": "Ghibli Park: what it is, tickets (overseas purchase), calendar, FAQs, directions and access (English and Japanese), and its notices of 8 and 24 November 2026",
    "castle": "Nagoya Castle (Nagoya City): visitor information, the Hommaru Palace, the tower keep and its restoration, and the 2026 admission change",
    "inuyama": "Inuyama Castle Management Office: hours, questions and answers, access and the 2027 veranda works notice (Japanese)",
    "aqua": "Port of Nagoya Public Aquarium: news, questions and answers, tickets, floor guide and access (Japanese and English)",
    "tcmit": "Toyota Commemorative Museum of Industry and Technology: hours, calendar, location and admission",
    "tam": "Toyota Automobile Museum: hours, calendar, access and admission",
    "toyota": "Toyota Motor Corporation: Toyota Kaikan Museum and the plant tours notice",
    "atsuta": "Atsuta Jingu: its site's maintenance notice",
    "ncvbinfo": _NCVB + "tourist information centres (English and Japanese)",
    "ncvbtips": _NCVB + "travel tips",
    "ncvbspots": _NCVB + "spot pages for LEGOLAND Japan, SEA LIFE Nagoya and Atsuta Jingu (English and Japanese)",
    "ncvbmeguru": _NCVB + "Me~guru route, days, fares and tickets (English and Japanese)",
    "ncvbfood": _NCVB + "Nagoya-meshi digest (English and Japanese)",
    "maff": "Ministry of Agriculture, Forestry and Fisheries (MAFF): Our Regional Cuisines (Aichi, kishimen, miso-nikomi udon)",
    "jma": "Japan Meteorological Agency (JMA): Nagoya climate normals 1991-2020, the Tokai rainy season and typhoon normals",
    "nic": "Nagoya International Center: home page and its year-end notice",
    "aichiqq": "Aichi Prefecture: Aichi Emergency Medical Guide",
    "basics": "Japan National Tourism Organization (JNTO): the Japan Visitor Hotline, 110 and 119",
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


airalo = block("airalo-japan").replace("airalo-japan", "airalo-nagoya-station")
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
    ("How do I get Ghibli Park tickets?",
     "Only in advance, for a set date: Ghibli Park says park tickets cannot be bought at the park. Tickets for overseas buyers go on sale two months "
     "ahead, on the 10th of the month at 2 p.m. Japan time; the park says February 2027 tickets go on sale on 10 December 2026 at 2 p.m. Japan time. "
     "Tickets are in one name, everyone in the group enters with that person, and you bring your passport. There are no refunds or changes, and "
     "resale is prohibited. Buy through the park's own ticket page for overseas purchase, which lists its official sellers."),
    ("How do I get from Nagoya Station to Ghibli Park?",
     "Take the subway Higashiyama Line to Fujigaoka, the end of the line, then the Linimo to Ai-Chikyuhaku-kinen-koen, about 13 minutes on Linimo's "
     "diagram; the park is just outside Exit 2. On the park's opening days a bus also runs from the Meitetsu Bus Center at Nagoya Station, 4th floor, "
     "stand 24. There is no parking for Ghibli Park."),
    ("Is Ghibli Park open now?",
     "It is closed for maintenance from 30 November to 8 December 2026 and welcomes visitors again from 9 December. It is also closed on Tuesdays (and "
     "on 24 February 2027, a Wednesday after a holiday) and from 28 December 2026 to 3 January 2027. Hours: weekdays 10:00 to 17:00, weekends and "
     "holidays 9:00 to 17:00. The park says dates and hours can change and it may close without notice in bad weather."),
    ("Is Nagoya Castle open?",
     "Yes, but the main keep is closed: Nagoya City closed the 1959 concrete keep because of its low earthquake resistance, and a wooden rebuild is "
     "in progress with no completion date given. The Hommaru Palace is open, 9:00 to 16:00, with a castle ticket. The castle grounds are open 9:00 "
     "to 16:30 (entry until 16:00) and closed from 29 December to 1 January."),
    ("How do I get from Centrair Airport to Nagoya Station?",
     "By Meitetsu train to Meitetsu Nagoya: about 29 minutes on the μSKY limited express or 38 minutes on a limited express. Every μSKY car is first "
     "class and needs a μticket on top of the regular ticket, with a reserved seat; buying on board costs more, and you may have to stand if it is "
     "full. Ordinary cars on other limited expresses need only the regular ticket. A contactless credit card works at the airport and Meitetsu "
     "Nagoya gates (adult fares, one card per person)."),
    ("How do I get to LEGOLAND Japan from Nagoya Station?",
     "Take the Aonami Line to Kinjo-futo, about 24 minutes (JR Central). Its passage is at the south end of the station's Taiko-dori side, by the "
     "Taiko-Dori South Ticket Gate. The city's tourist pages differ on the walk from Kinjo-futo Station (just outside, or about 10 minutes), and "
     "Check LEGOLAND Japan's own site for its opening calendar and hours before you go."),
    ("How long is the train from Nagoya to Takayama?",
     "About 2 hours 20 minutes on the Limited Express Hida, ten a day from track 11, the first at 7:43 and the last at 20:17 (March 2026 timetable). "
     "From 25 December 2026 to 5 January 2027 every Hida seat is reserved. The Japan Rail Pass covers the Hida."),
    ("Does the Japan Rail Pass cover the Nozomi from Nagoya?",
     "Not on its own. The Japan Rail Pass site says pass holders may ride a Nozomi if they buy a special Nozomi ticket for pass holders before "
     "boarding, each time; it goes on sale from one month before the day of boarding."),
    ("Are the Toyota factory tours open?",
     "Not near Toyota City: Toyota says it suspended the plant tours at its headquarters area (Motomachi, Takaoka and Tsutsumi) from 12 July 2021 until further notice. Its Japanese site lists tours at some other plants, including Tahara in Aichi, so check Toyota's own plant tour page. It also offers a virtual plant "
     "tour online. The Toyota Kaikan Museum is open, and so are the Toyota Commemorative Museum of Industry and Technology near Nagoya Station and the "
     "Toyota Automobile Museum in Nagakute."),
    ("Where are the coin lockers at Nagoya Station?",
     "JR Central's station map shows coin-locker symbols at several points, inside and outside the ticket gates, and Kintetsu mentions lockers along "
     "the passage in the JR station building. No official page we read gives locker sizes or a staffed left-luggage counter at the station, so follow "
     "the locker signs or ask at the Tourist Information desk on the central concourse. Ghibli Park has no storage service and does not allow large "
     "bags or suitcases."),
    ("What should I eat in Nagoya?",
     "The city's own list of Nagoya food starts with miso katsu, tebasaki and hitsumabushi. Hitsumabushi is grilled eel on rice eaten three ways (as it "
     "is, with condiments, then with dashi or tea). Also try kishimen flat noodles, miso-nikomi udon in an earthenware pot, tenmusu (small rice balls "
     "with shrimp tempura) and a coffee shop's morning service, where a drink comes with toast or a boiled egg."),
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
    "about": {"@type": "TrainStation", "name": "Nagoya Station"},
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Nagoya Station Guide", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: sides, Shinkansen, lockers, Ghibli Park"),
    ("centrair", "Arriving from Chubu Centrair Airport"),
    ("layout", "The station: JR, Meitetsu, Kintetsu, subway, Aonami Line"),
    ("at-the-station", "At the station: information, lockers, bags, Wi-Fi, cash"),
    ("shinkansen", "Shinkansen and trains onward: Tokyo, Kyoto, Osaka, Takayama, Ise"),
    ("ghibli", "Ghibli Park: tickets, closed days, getting there"),
    ("legoland", "LEGOLAND Japan and the SCMaglev and Railway Park"),
    ("aquarium", "Port of Nagoya Public Aquarium"),
    ("toyota", "The Toyota museums (and the plant tours)"),
    ("castle", "Nagoya Castle"),
    ("atsuta", "Atsuta Jingu"),
    ("inuyama", "Inuyama Castle"),
    ("food", "What to eat in Nagoya"),
    ("getting-around", "Getting around: passes, Me~guru, IC cards"),
    ("weather", "Weather"),
    ("help", "Help: emergencies, doctors, lost property"),
    ("save-offline", "The Nagoya Station Pocket Guide"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "centrair": "From Centrair", "layout": "The station", "at-the-station": "At the station",
    "shinkansen": "Shinkansen", "ghibli": "Ghibli Park", "legoland": "LEGOLAND", "aquarium": "Aquarium", "toyota": "Toyota",
    "castle": "Castle", "atsuta": "Atsuta Jingu", "inuyama": "Inuyama", "food": "Food", "getting-around": "Getting around",
    "weather": "Weather", "help": "Help", "save-offline": "Pocket Guide", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("ghibli", "&#127807;", "Ghibli Park", "Tickets, closed days"),
    ("quick", "&#9889;", "Quick answer", "Sides, lockers, trains"),
    ("centrair", "&#9992;&#65039;", "From the airport", "Centrair by train"),
    ("shinkansen", "&#128645;", "Shinkansen", "Tokyo, Kyoto, Osaka"),
    ("layout", "&#128682;", "Which side?", "Gates, lines, platforms"),
    ("legoland", "&#129521;", "LEGOLAND", "The Aonami Line"),
    ("castle", "&#127983;", "Nagoya Castle", "What is open"),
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
<h2>Quick answer: Nagoya Station</h2>
<ul>
<li><strong>Two sides:</strong> the <strong>Sakura-dori side</strong> (east: the towers, the subway Higashiyama Line, Meitetsu and Kintetsu) and the <strong>Taiko-dori side</strong> (west: the <strong>Shinkansen gates</strong>, JR buses, taxis and the Aonami Line). The central concourse joins them.</li>
<li><strong>Shinkansen:</strong> tracks 14 and 15 for Tokyo, 16 and 17 for Kyoto and Shin-Osaka. About 1 hour 35 minutes to Tokyo and 34 minutes to Kyoto by Nozomi. <strong>Every Nozomi seat is reserved from 25 December 2026 to 5 January 2027.</strong></li>
<li><strong>Ghibli Park:</strong> tickets only in advance, for a date, in one name, no refunds. Closed for maintenance until 8 December 2026, and on Tuesdays. Subway to Fujigaoka, then the Linimo.</li>
<li><strong>From Centrair Airport:</strong> Meitetsu to Meitetsu Nagoya, about 29 minutes on the μSKY (an extra seat ticket) or 38 minutes on a limited express.</li>
<li><strong>Bags:</strong> coin lockers at several points on JR&rsquo;s map; no staffed counter confirmed. Ghibli Park takes no large bags or suitcases.</li>
<li><strong>Nagoya Castle:</strong> the main keep is closed; the Hommaru Palace is open.</li>
</ul>
</div>"""

CENTRAIR = """<h2 id="centrair">Arriving from Chubu Centrair Airport</h2>
<p><strong>Before the train:</strong> Centrair&rsquo;s floor guide lists ATMs in the 2F Arrival Lobby (Seven Bank, whose ATMs take cards issued abroad, and AEON Bank) and in the Access Plaza on the way to the trains (an E-Net ATM in the FamilyMart, 7:00&ndash;23:00, and MUFG Bank), left luggage on 2F and 3F, and SIM and Wi-Fi rental counters in the 2F Arrival Lobby and the Access Plaza. Tourist information: Terminal 1, 2F arrivals (9:00&ndash;19:30), and the Meitetsu centre next to the station ticket gate (10:00&ndash;19:00). <strong>Terminal 2</strong> is about a 7-minute walk from the airport&rsquo;s train station: left after the ticket gate through the Access Plaza, the moving walkway, then through FLIGHT OF DREAMS. Some bus routes do not stop at Terminal 2. When we checked, Terminal 2 was used by Cebu Pacific, Jeju Air, Spring Airlines and Tigerair Taiwan; most other airlines, Peach and Jetstar Japan included, use Terminal 1. <strong>Buses:</strong> when we checked, the daytime bus to Nagoya Station and the bus to Kinjo-futo (LEGOLAND) were suspended; a late-night and early-flight bus runs to Nagoya Station&rsquo;s West Gate (about 55 minutes), and Meitetsu Buses run to Ghibli Park (about 85 minutes). A <strong>taxi</strong> to Nagoya Station takes about 50 minutes, from the pick-up zone by the Access Plaza. The trains below come from the railway companies. The train from the airport is <strong>Meitetsu</strong>; it arrives at <strong>Meitetsu Nagoya</strong>, on the Sakura-dori side of the JR station.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>From the airport to</th><th>μSKY limited express</th><th>Other trains</th></tr></thead>
<tbody>
<tr><td><strong>Meitetsu Nagoya</strong> (NH36)</td><td>About 29 min</td><td>About 38 min by limited express</td></tr>
<tr><td><strong>Kanayama</strong> (NH34)</td><td>About 24 min</td><td>About 32 min</td></tr>
<tr><td><strong>Jingu-mae</strong> (NH33, for Atsuta Jingu)</td><td>About 21 min</td><td>About 29 min</td></tr>
<tr><td><strong>Inuyama</strong> (IY15)</td><td>About 57 min</td><td>About 84 min by semi express</td></tr>
</tbody></table></div>
<p class="ps-note">Meitetsu: &ldquo;The travel times indicate the shortest times including transfer times.&rdquo; Kintetsu&rsquo;s page says about 30 minutes by μSKY, and about 45 minutes by the express trains that run early in the morning and late at night.</p>
<ul>
<li><strong>Tickets:</strong> &ldquo;Tickets and μtickets can be purchased at the left of the gate&rdquo; at the airport station. The μSKY leaves from <strong>platform 1</strong>; other trains from platform 2 or 3.</li>
<li><strong>The μSKY is all first class:</strong> &ldquo;A first class car ticket (μticket) is required in addition to the regular train ticket.&rdquo; Every seat is reserved; μtickets go on sale a month before. Buying one on board costs more, and if the train is full you stand. A μticket is &ldquo;not valid after the train specified on the ticket has departed&rdquo;, with no changes or refunds if you miss it.</li>
<li><strong>On the other limited expresses</strong> (the 2200 series), cars 1 and 2 are first class and the ordinary cars need only the regular ticket.</li>
<li><strong>Contactless card:</strong> Meitetsu&rsquo;s Tap to Ride works at the airport and at Meitetsu Nagoya: it charges adult fares, and one card covers one person. Meitetsu&rsquo;s page does not say whether a μticket can be paid this way.</li>
<li><strong>Straight to Ghibli Park:</strong> the park lists a Meitetsu Bus from Centrair Terminal 1 to the park, by way of Fujigaoka.</li>
<li>Free Wi-Fi on the μSKY and the 2200 series trains (Meitetsu Free Wi-Fi).</li>
</ul>
""" + sources(["meitetsu", "kintetsu", "ghibli"], "Fares change: Meitetsu&rsquo;s airport page shows the current ones.")

LAYOUT = """<h2 id="layout">The station: JR, Meitetsu, Kintetsu, subway, Aonami Line</h2>
<p>JR Central&rsquo;s station map names the two street sides of Nagoya Station: the <strong>Sakura-Dori Gate</strong> on the east and the <strong>Taiko-Dori Gate</strong> on the west, joined by the <strong>Central Walkway</strong> (the central concourse), with a North and a South Walkway too.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Side</th><th>What is there</th><th>Go this way for</th></tr></thead>
<tbody>
<tr><td><strong>Sakura-dori side</strong> (east)</td><td>The towers; the JR Sakura-Dori, Central and Hirokoji ticket gates; the gold clock meeting point; Lost &amp; Found</td><td>The subway <strong>Higashiyama Line</strong> (for Ghibli Park), <strong>Meitetsu</strong> (Centrair, Inuyama) and <strong>Kintetsu</strong> (Ise, Nara, Osaka-Namba)</td></tr>
<tr><td><strong>Taiko-dori side</strong> (west)</td><td>The <strong>Shinkansen North and South Ticket Gates</strong>; the JR Central North and Taiko-Dori South gates; the silver clock; the JR Bus stop and taxis; a tourist information centre in the west square</td><td>The Shinkansen, and the <strong>Aonami Line</strong> (LEGOLAND, the SCMaglev and Railway Park), from the south end next to the Taiko-Dori South Ticket Gate</td></tr>
</tbody></table></div>
<h3>Changing at Nagoya</h3>
<ul>
<li><strong>JR to the Shinkansen:</strong> use the <strong>Shinkansen North or South Transfer Gate</strong> from the JR concourse, inside the gates. The Shinkansen tracks are on the Taiko-dori side.</li>
<li><strong>To the subway:</strong> the Higashiyama Line from the Sakura-Dori Gate side; the Sakura-dori Line from the central walkway. Subway exit numbers at Nagoya were not on the pages we read: follow the signs.</li>
<li><strong>Meitetsu to Kintetsu:</strong> Kintetsu says to leave Meitetsu Nagoya by the <strong>West Gates</strong> (&ldquo;the easiest access to the Kintetsu Line&rdquo;) and go to Kintetsu-Nagoya on the 1st basement floor. With large luggage: up the escalator to the street, left into the JR station building, right along the coin lockers, then a lift down to the Kintetsu gates.</li>
<li><strong>Meeting points:</strong> the gold clock on the Sakura-dori side of the central concourse, in front of the Towers escalator (JR Central&rsquo;s suggested meeting spot), and the silver clock on the Taiko-dori side.</li>
</ul>
<h3>JR platforms</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Tracks</th><th>Line</th></tr></thead>
<tbody>
<tr><td><strong>14 and 15</strong></td><td>Tokaido Shinkansen for <strong>Tokyo</strong></td></tr>
<tr><td><strong>16 and 17</strong></td><td>Tokaido and Sanyo Shinkansen for <strong>Kyoto and Shin-Osaka</strong></td></tr>
<tr><td><strong>11</strong></td><td>The <strong>Limited Express Hida</strong> to Takayama (shown on the map under the Kansai Main Line colour)</td></tr>
<tr><td><strong>11 to 13</strong></td><td>Kansai Main Line (for Kameyama)</td></tr>
<tr><td><strong>7, 8 and 10</strong></td><td>Chuo Main Line (for Tajimi)</td></tr>
<tr><td><strong>2 to 6</strong></td><td>Tokaido Line (2 and 3 for Toyohashi, 5 and 6 for Gifu, 4 both ways). Track 1 has been closed since 2019</td></tr>
</tbody></table></div>
""" + sources(["jrcmap", "jrcstation", "kintetsu", "meitetsu"], "Tracks can change: follow the departure boards.")

STATION = """<h2 id="at-the-station">At the station: information, lockers, bags, Wi-Fi, cash</h2>

<h3>Tourist information</h3>
<ul>
<li><strong>Nagoya Station Tourist Information Center:</strong> inside JR Nagoya Station, on the central concourse next to the Central Ticket Gate. <strong>8:30 to 19:00</strong> (2 and 3 January 8:30 to 17:00); closed 29 December to 1 January. English; sightseeing tickets and leaflets; free Wi-Fi. Volunteers help at weekends and on holidays, 9:00 to 15:00.</li>
<li><strong>Tourist Information Center, Taiko-dori Exit:</strong> in the west station square, &ldquo;right after getting off the Shinkansen&rdquo;: 9:00 to 17:00, closed 29 December to 1 January. English and touch screens.</li>
<li>JR&rsquo;s own <strong>JR Information center</strong> and <strong>ticket office</strong> are on the central walkway; the ticket office is open 5:30 to 23:00.</li>
</ul>

<h3>Coin lockers and bags</h3>
<ul>
<li>JR Central&rsquo;s station map shows <strong>coin-locker symbols</strong> at several points, inside and outside the gates, and Kintetsu&rsquo;s directions mention lockers along the passage in the JR station building. No official page we read gives locker sizes, a locker company or a staffed left-luggage counter at Nagoya Station.</li>
<li>The station&rsquo;s tourist information centre does not list baggage storage; the city&rsquo;s Oasis 21 i Center in Sakae does.</li>
<li><strong>Ghibli Park:</strong> &ldquo;Large bags and suitcases are not allowed&rdquo; and the park &ldquo;does not provide storage services&rdquo;; it has a few lockers at the North Gate Information Center, the Global Center and the West Gate. Leave big bags in the city first.</li>
<li><strong>Nagoya Castle:</strong> suitcases go in the free lockers inside the Hommaru Palace entrance.</li>
</ul>
__BAGS__
<h3>Big suitcases on the Shinkansen</h3>
<ul>
<li>JR Central: bags up to 160 cm (length, width and height added up) go at your feet or on the racks. Bags of <strong>161 to 250 cm</strong> &ldquo;must be placed in the baggage space located behind seats with an oversized baggage space&rdquo;, and you need a <strong>reservation</strong> for that seat; without one, a baggage fee is charged on board. Over 250 cm cannot be taken on board.</li>
</ul>

<h3>Wi-Fi and getting online</h3>
<ul>
<li><strong>JR-Central Wi-Fi</strong> (&ldquo;JR-Central_Free&rdquo;) near the access points around the Shinkansen ticket gates and waiting rooms, on the Shinkansen platforms near the access points, and around the JR Information Center and Tourist Information. You log in again every 60 minutes. On the Shinkansen: &ldquo;Shinkansen_Free_Wi-Fi&rdquo;, every 30 minutes.</li>
<li><strong>eSIM:</strong> set it up on your phone before the trip and switch it on when you need it. It needs an eSIM-ready, unlocked phone.</li>
</ul>
"""
STATION2 = """
<h3>Cash and ATMs</h3>
<ul>
<li><strong>ATMs in the station: not confirmed.</strong> No official list of ATMs inside Nagoya Station could be read, and JR&rsquo;s map shows none. The city&rsquo;s visitor bureau says Seven Bank ATMs are in 7-Eleven stores and many other places, Japan Post Bank ATMs are in post offices, and &ldquo;some ATMs may not be able to assist your requests&rdquo;.</li>
<li>Nagoya Castle&rsquo;s ticket counter takes cash, credit cards and IC cards; the castle&rsquo;s combined ticket with Tokugawaen is cash only. Ghibli Park&rsquo;s shops take prepaid transport cards.</li>
</ul>
<h3>Lost property</h3>
<ul>
<li><strong>JR (Nagoya Station):</strong> the lost property office is open 9:00 to 20:00.</li>
<li><strong>Subway:</strong> the lost and found is next to the Transportation Bureau&rsquo;s Sakae Service Center, in front of the Sakae Station southwest gate, 9:00 to 20:00 (closed 1 and 2 January), <a href="tel:+81529593847">052-959-3847</a>.</li>
</ul>
""" + sources(["ncvbinfo", "jrcmap", "jrcstation", "kintetsu", "ghibli", "castle", "jrcluggage", "jrcwifi", "ncvbtips", "kotsu"], "Hours change, so check on the day.")

SHINKANSEN = """<h2 id="shinkansen">Shinkansen and trains onward: Tokyo, Kyoto, Osaka, Takayama, Ise</h2>
<p>A sample of trains from JR Central&rsquo;s timetable (from 14 March 2026) gives these journey times; JNTO&rsquo;s round figures are about 1 hour 40 minutes to Tokyo, 35 minutes to Kyoto and 50 minutes to Osaka.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>From Nagoya to</th><th>Train</th><th>About</th></tr></thead>
<tbody>
<tr><td><strong>Tokyo</strong></td><td>Tokaido Shinkansen from track 14 or 15: Nozomi, or Hikari</td><td>1 h 35 min by Nozomi; 1 h 47 min by Hikari</td></tr>
<tr><td><strong>Kyoto</strong></td><td>Shinkansen from track 16 or 17</td><td>34 min by Nozomi</td></tr>
<tr><td><strong>Shin-Osaka</strong></td><td>Shinkansen from track 16 or 17</td><td>47 min by Nozomi</td></tr>
<tr><td><strong>Takayama</strong></td><td>Limited Express Hida, track 11, 10 a day</td><td>2 h 20 min (JNTO)</td></tr>
<tr><td><strong>Ise</strong> (Iseshi, Ujiyamada)</td><td>Kintetsu limited express from Kintetsu-Nagoya</td><td>85 min</td></tr>
<tr><td><strong>Osaka-Namba, Nara, Kyoto</strong></td><td>Kintetsu limited express</td><td>Namba 130 min, Nara 155 min, Kyoto 165 min</td></tr>
</tbody></table></div>
<p class="ps-note">JR Central: &ldquo;Please note that this is a basic timetable and not all trains are listed.&rdquo;</p>

<div class="ps-warn"><strong class="h">Every Nozomi seat is reserved at peak times</strong>
<p>JR Central: &ldquo;During the peak periods, Nozomi trains do not have non-reserved seat setting available.&rdquo; The next peak periods are <strong>25 December 2026 to 5 January 2027</strong>, <strong>9 to 11 January 2027</strong> and <strong>20 to 22 March 2027</strong>. With a non-reserved ticket you may still board and stand in the passageway, but not in the Green Cars (cars 8 to 10). Reserved seats go on sale at 10:00 one month before the day.</p></div>

<h3>The Japan Rail Pass and the Nozomi</h3>
<ul>
<li>The Japan Rail Pass site: &ldquo;&lsquo;NOZOMI&rsquo; and &lsquo;MIZUHO&rsquo; trains on the Tokaido and Sanyo Shinkansen Lines are not covered by the JAPAN RAIL PASS.&rdquo; A pass holder may ride one after buying the special Nozomi and Mizuho ticket for pass holders before boarding, <strong>each time</strong>; it goes on sale from one month before the day. The Japan Rail Pass site gives its current price.</li>
</ul>
__JB__
<h3>The Limited Express Hida to Takayama</h3>
<ul>
<li><strong>From track 11</strong>, ten a day, the <strong>first at 7:43 and the last at 20:17</strong> (JR Central&rsquo;s March 2026 timetable); about 2 hours 20 minutes. The Japan Rail Pass covers it.</li>
<li>JR Central: &ldquo;From December 25, 2026, to January 5, 2027, all seats on the Limited Express &lsquo;Hida&rsquo; trains will be reserved only.&rdquo; Get a seat reservation before you board.</li>
<li>Free JR-Central Wi-Fi in every car of the Hida.</li>
<li>Takayama&rsquo;s station, buses to Shirakawa-go and old town are in our <a href="/blog/takayama-station-guide?src=art_nagoya">Takayama Station guide</a>.</li>
</ul>

<h3>Kintetsu: Ise, Nara and Osaka-Namba</h3>
<ul>
<li>Kintetsu-Nagoya is on the 1st basement floor on the Sakura-dori side (see <a href="#layout">Changing at Nagoya</a>); Kintetsu&rsquo;s limited express ticket office is at its gates.</li>
<li>Journey times above are from Kintetsu&rsquo;s own chart, as &ldquo;about&rdquo;. The <strong>KINTETSU RAIL PASS</strong> has been digital only since 1 April 2025; Kintetsu&rsquo;s English site gives the passes and prices.</li>
</ul>
""" + sources(["jrctt", "jrcmap", "jrcnozomi", "jrp", "jrchida", "jrcwifi", "kintetsu"], "Times are a sample from the timetable: check your train.")

GHIBLI = """<h2 id="ghibli">Ghibli Park: tickets, closed days, getting there</h2>
<p>Ghibli Park: &ldquo;Ghibli Park is a park that represents the world of Studio Ghibli, and the five areas are spread out across the massive grounds of Expo 2005 Aichi Commemorative Park (Moricoro Park).&rdquo; The five areas are Ghibli&rsquo;s Grand Warehouse (indoors), Hill of Youth, Dondoko Forest (with Satsuki and Mei&rsquo;s House), Mononoke Village and Valley of Witches. It is not the Ghibli Museum in Mitaka, Tokyo: &ldquo;Ghibli Park tickets are not valid at Ghibli Museum, Mitaka, and vice versa.&rdquo;</p>

<div class="ps-warn"><strong class="h">Closed for maintenance until 8 December 2026</strong>
<p>Ghibli Park: the park and Rotunda Kazegaoka &ldquo;will be closed for maintenance from November 30th through December 8th, 2026 ... We look forward to welcoming you again from December 9th.&rdquo;</p></div>

<h3>Tickets: in advance only</h3>
<ul>
<li>&ldquo;Advanced reservation specific to the date of entry is required.&rdquo; &ldquo;Please note that park tickets cannot be purchased at any area of Ghibli Park.&rdquo;</li>
<li><strong>When they go on sale:</strong> day passes for overseas buyers go on sale &ldquo;two months in advance, on the 10th at 2 p.m. (Japan time)&rdquo;. The park says: <strong>&ldquo;Reservations for February 2027 go on sale December 10th 2026 at 2 p.m. (Japan time).&rdquo;</strong></li>
<li><strong>Two kinds of day pass:</strong> the <strong>O-Sanpo Day Pass Premium</strong> (all five areas and the buildings inside them) and the <strong>O-Sanpo Day Pass Standard</strong> (the Grand Warehouse, Mononoke Village and Valley of Witches). Prices differ on weekdays and at weekends; the park&rsquo;s ticket page gives them, with a service charge on top.</li>
<li><strong>The rules:</strong> each ticket type can be bought &ldquo;once per month&rdquo;, up to six tickets. Tickets are in one name, and &ldquo;All members of your party must enter each area at the same time as the person whose name is on the tickets.&rdquo; &ldquo;Please bring your passport.&rdquo; No refunds or changes to the date, time, ticket type or number of tickets; resale and buying as a gift are &ldquo;strictly prohibited&rdquo;. No discounted tickets.</li>
<li><strong>Where to buy:</strong> Ghibli Park&rsquo;s own &ldquo;Tickets (Overseas Purchase)&rdquo; page, which lists the park&rsquo;s official sellers. Tickets cannot be bought by phone. The domestic sales page is in Japanese only.</li>
<li><strong>The Grand Warehouse</strong> has entry times from 9:00 to 14:00; enter &ldquo;no later than one hour after your reservation time. Early entry is not allowed.&rdquo; Final entry to the other areas is at 16:30. Premium holders must collect their wristband by 12:00.</li>
<li><strong>Re-entry:</strong> with Premium, to each area (to the Grand Warehouse only after 15:00); with Standard, only to Valley of Witches. Standard holders can try for limited same-day tickets to the Valley of Witches buildings with vouchers handed out near the Ticket Truck in the morning.</li>
</ul>

<h3>Open days and hours</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Month</th><th>Closed (park calendar)</th></tr></thead>
<tbody>
<tr><td><strong>December 2026</strong></td><td>1 to 8 (maintenance), 15, 22, 28 to 31</td></tr>
<tr><td><strong>January 2027</strong></td><td>1 to 3, 5, 12, 19, 26</td></tr>
<tr><td><strong>February 2027</strong></td><td>2, 9, 16, 24</td></tr>
<tr><td><strong>March 2027</strong></td><td>2, 9, 16, 23, 30</td></tr>
</tbody></table></div>
<ul>
<li>That is every Tuesday, the New Year closure from 28 December to 3 January, and 24 February (a Wednesday after a Tuesday holiday). <strong>Hours:</strong> weekdays 10:00 to 17:00; weekends and holidays 9:00 to 17:00. &ldquo;Dates and hours of operation are subject to change.&rdquo;</li>
<li>&ldquo;In case of inclement weather, the park may close without prior notice.&rdquo; After an earthquake on 8 November 2026 the park closed that day and opened again after safety checks.</li>
</ul>

<h3>Getting there from Nagoya Station</h3>
<ul>
<li><strong>By train:</strong> the subway <strong>Higashiyama Line</strong> (from the Sakura-dori side) to <strong>Fujigaoka</strong>, where the line ends, then the <strong>Linimo</strong> to <strong>Ai-Chikyuhaku-kinen-koen</strong>: about 13 minutes on Linimo&rsquo;s own diagram. &ldquo;The park is just outside the station from Exit 2.&rdquo; The subway time to Fujigaoka was not on the pages we read.</li>
<li><strong>By bus:</strong> a Meitetsu Bus from the <strong>Meitetsu Bus Center</strong> at Nagoya Station, <strong>4th floor, stand 24</strong>: on weekdays 9 a day (7 non-stop), at weekends and on holidays 10 (all non-stop). It &ldquo;operates only on Ghibli Park opening days&rdquo;, and some runs are cashless.</li>
<li>No parking for Ghibli Park. Over New Year (29 December 2026 to 3 January 2027) the Linimo runs its weekend timetable.</li>
<li>The park around it, Expo 2005 Aichi Commemorative Park, needs no ticket.</li>
</ul>

<h3>On the day</h3>
<ul>
<li>No large bags or suitcases, and no storage service (a few lockers at the gates). Photos are &ldquo;prohibited except for some locations&rdquo;; no tripods or selfie sticks. &ldquo;You may only eat food purchased inside Ghibli Park.&rdquo; No pets. Some rides close in rain.</li>
<li>Summer (May to mid-October) is hot: bring water and sun protection. In winter &ldquo;Temperatures may fall below 0&#8451;, and it may snow.&rdquo;</li>
<li>Help line during opening hours: <a href="tel:+815036262455">+81 50 3626 2455</a> (from abroad). &ldquo;Ticket reservations/purchases cannot be made over the phone.&rdquo;</li>
</ul>
""" + sources(["ghibli", "linimo"], "The park&rsquo;s calendar can change: check it before you go.")

LEGO = """<h2 id="legoland">LEGOLAND Japan and the SCMaglev and Railway Park</h2>
<p>Both are at <strong>Kinjo-futo</strong>, the end of the <strong>Aonami Line</strong>: about 24 minutes from Nagoya Station (JR Central). The Aonami Line starts at the south end of the station&rsquo;s Taiko-dori side, next to the Taiko-Dori South Ticket Gate. manaca and other IC cards work on it.</p>
<h3>LEGOLAND Japan</h3>
<ul>
<li>LEGOLAND Japan: &ldquo;Over 40 rides, live shows and attractions&rdquo; in 7 themed lands, outdoors and open all year; best, in the park&rsquo;s words, for &ldquo;children from 2 to 12 years of age along with their entire family.&rdquo; SEA LIFE Nagoya, an aquarium, is in the LEGOLAND Japan Hotel next door.</li>
<li><strong>Hours and closed days:</strong> on 2 December 2026 the park showed 10:00&ndash;17:00; hours change by date. Its calendar shows the park <strong>closed on 13&ndash;14 and 19&ndash;21 January 2027</strong> and 11&ndash;13 May 2027, with no closed days in December, February or March (the calendar can change).</li><li><strong>Food and bags:</strong> no outside food or drinks (bottles, cans, lunch boxes, rice balls, snacks). Allowed, shown at the security check: baby food, lunch boxes for food allergies, and a water bottle or thermos small enough to fit in your bag. <strong>No large luggage with wheels</strong>, outdoor wagons, tripods or pets (guide dogs allowed): leave suitcases in a locker or luggage storage first.</li><li><strong>Not the same as the LEGOLAND Discovery Centers</strong> in Tokyo and Osaka, which are indoor attractions.</li><li><strong>Paying:</strong> major credit cards (Visa, Mastercard, JCB, American Express, Diners, Discover, UnionPay), contactless cards, and QR payments including Alipay+, WeChat Pay and PayPay.</li>
<li><strong>Tickets:</strong> LEGOLAND Japan&rsquo;s own ticket page sells 1-day tickets online, priced by date, with child tickets for ages 3 to 18 and adult tickets from 19. A ticket that adds SEA LIFE Nagoya costs a little more, and there is an overnight plan with the hotel.</li>
<li><strong>Getting there:</strong> the Aonami Line from Nagoya Station to Kinjo-futo, about 24 minutes (from Sakae, about 5 minutes to Nagoya Station first). From Kinjo-futo Station, follow the pedestrian bridge and walkway past Maker&rsquo;s Pier to the park (LEGOLAND Japan&rsquo;s access page).</li><li><strong>By car:</strong> LEGOLAND Japan has no car park of its own; it points drivers to the city&rsquo;s Kinjo Futo Parking and asks visitors to come by public transport when they can, as the car parks get crowded.</li><li><strong>Opening times</strong> change by date, and on busy days such as weekends and holidays admission may start before the opening time: check LEGOLAND Japan&rsquo;s calendar before you go. Phone: <a href="tel:+815058400505">050-5840-0505</a> from abroad (automated information 24 hours a day).</li>
</ul>
<h4>LEGOLAND Japan: height rules</h4>
<p>From the park&rsquo;s own height list (checked 2 December 2026). Measure your child before you go.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Rule</th><th>Rides</th></tr></thead>
<tbody>
<tr><td><strong>Must be taller than</strong></td><td>Flying NINJAGO 125&nbsp;cm; Splash Pad water slide 102&nbsp;cm (Splash Pad temporarily closed); Beetle Bounce 90&nbsp;cm. The Dragon: maximum 195&nbsp;cm.</td></tr>
<tr><td><strong>With an adult below</strong></td><td>130&nbsp;cm: Submarine Adventure, Lost Kingdom Adventure. 125&nbsp;cm: Coast Guard HQ, Kai&rsquo;s Sky Masters. 120&nbsp;cm: The Dragon (from 105&nbsp;cm), Cat Cloud Busters, S.Q.U.I.D. Surfer, Merlin&rsquo;s Challenge, Merlin&rsquo;s Flying Machines, Splash Battle. 110&nbsp;cm: Brick Party, Rescue Academy. 105&nbsp;cm: Cargo Ace, Dragon&rsquo;s Apprentice, Anchors Away! 100&nbsp;cm: LEGO Factory Tour, LEGO NINJAGO Live, DUPLO Express, Palace Cinema, Observation Tower, Imagination Celebration, City Airport.</td></tr>
<tr><td><strong>No height limit</strong></td><td>Miniland, DUPLO Play, the Driving School and Jr. Driving School, Build a Boat, The Wharf, LEGO Creative Workshop, Robotic Play Centre, Castaway Camp, the climbing wall and the games.</td></tr>
</tbody></table></div>
<h3>SCMaglev and Railway Park (JR Central)</h3>
<ul>
<li>&ldquo;We have 39 rolling stock displays, which include Maglev and conventional rolling stock&rdquo;, &ldquo;the largest diorama in Japan&rdquo;, and Shinkansen and conventional train driving simulators (first come, first served, with a same-day admission ticket).</li>
<li><strong>10:00 to 17:30</strong>, last entry 30 minutes before closing. <strong>Closed on Tuesdays</strong> (when a Tuesday is a national holiday it opens and closes the next day; some Tuesdays open in Golden Week, Obon and early January) and from 28 December to 1 January.</li>
<li>&ldquo;Just a short walk (about two minutes) from Kinjofuto Station on the Aonami Line.&rdquo; No parking. A free audio guide in 8 languages runs on the museum&rsquo;s Wi-Fi.</li>
</ul>
""" + sources(["ncvbspots", "jrcmuseum", "aonami", "manaca", "jrcmap"], "LEGOLAND Japan&rsquo;s own pages (tickets, access, calendar, FAQ and height list), checked 2 December 2026.")

AQUA = """<h2 id="aquarium">Port of Nagoya Public Aquarium</h2>
<ul>
<li><strong>Open:</strong> the aquarium posted news on 1 December 2026 (two bottlenose dolphins from Niigata on show from that day), and no closure notice was found.</li>
<li><strong>Closed on Mondays</strong> (the next day when a Monday is a holiday), but open every day in Golden Week, July to September, the New Year period and spring holidays. Maintenance closures are on its calendar.</li>
<li><strong>Hours:</strong> 9:30 to 17:30; in winter (December to mid-March) 9:30 to 17:00; in Golden Week and summer (late July and August) to 20:00. Last entry one hour before closing. Same-day re-entry with a hand stamp at the exits.</li>
<li><strong>Getting there:</strong> subway <strong>Meiko Line</strong> to <strong>Nagoyako</strong>, exit 3, then 5 minutes on foot. The aquarium&rsquo;s directions from Nagoya Station: the Higashiyama Line to Sakae, then the Meijo Line to Nagoyako; from Meitetsu or JR, change at Kanayama to the Meiko Line.</li>
<li>The orca and dolphins are on its floor guide, but shows and training sessions &ldquo;are subject to cancellation or changes due to weather or the conditions of the animals&rdquo;.</li>
</ul>
""" + sources(["aqua"], "")

TOYOTA = """<h2 id="toyota">The Toyota museums (and the plant tours)</h2>
<div class="ps-warn"><strong class="h">Toyota City&rsquo;s plant tours are suspended</strong>
<p>Toyota: &ldquo;Please note we have suspended plant tours (Motomachi, Takaoka and Tsutsumi Plants) offered at Toyota Motor Corporation headquarters area. Period of suspension: from July 12, 2021 until further notice.&rdquo; Toyota offers a virtual plant tour online, and its Japanese site lists plant tours at some of its other plants, including Tahara in Aichi Prefecture: check Toyota&rsquo;s own plant tour page for what is open. The Toyota Kaikan Museum itself is open.</p></div>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Museum</th><th>Where</th><th>Open</th></tr></thead>
<tbody>
<tr><td><strong>Toyota Commemorative Museum of Industry and Technology</strong></td><td>&ldquo;Near Nagoya station&rdquo;: 3 min on foot from Sako Station (Meitetsu Nagoya Line), the Me~guru bus from Nagoya Station stop 11, or about 5 min by taxi</td><td>9:30 to 17:00 (entry until 16:30). Closed Mondays (Tuesday if Monday is a holiday) and over New Year</td></tr>
<tr><td><strong>Toyota Automobile Museum</strong></td><td>In Nagakute: 5 min on foot from Geidai-dori Station (exit 1) on the Linimo, about 9 min from Fujigaoka; or the Meitetsu Bus</td><td>9:30 to 17:00 (entry until 16:30). Closed Mondays (Tuesday if Monday is a holiday) and over New Year</td></tr>
</tbody></table></div>
<ul>
<li>The car museum&rsquo;s special exhibition &ldquo;Japan&rsquo;s Motorization Journey&rdquo; runs from 11 September 2026 to 28 February 2027.</li>
<li>Both may close in bad weather; the industry museum also closes when a storm warning is in force or after a strong earthquake. A combined ticket for both exists (cash only); each museum&rsquo;s site gives the prices, and the industry museum gives a discount with a subway 1-Day Ticket, the Donichi Eco Kippu or the Me~guru One-Day Pass.</li>
<li>The car museum is on the same Linimo line as Ghibli Park.</li>
</ul>
""" + sources(["toyota", "tcmit", "tam", "linimo"], "")

CASTLE = """<h2 id="castle">Nagoya Castle</h2>
<div class="ps-warn"><strong class="h">The main keep is closed</strong>
<p>Nagoya Castle: &ldquo;Nagoya Castle is open today. (The tower keep and some other structures cannot be entered.)&rdquo; The city closed the reconstructed keep because of its low earthquake resistance, and a wooden rebuild of the keep is in progress. No completion date is given. A full-size model of the planned staircase and a VR video can be seen.</p></div>
<ul>
<li><strong>Open:</strong> the <strong>Hommaru Palace</strong>, 9:00 to 16:00, with a castle ticket. Inside: no food or drink, no mobile phone use, low lighting, and no air conditioning or toilets. Suitcases go in the free lockers inside the entrance.</li>
<li><strong>Castle hours:</strong> 9:00 to 16:30 (entry until 16:00); last entry to the Hommaru Palace and the Nishinomaru Okura Museum 16:00. Closed 29 December to 1 January. It is about 10 minutes on foot from the Main or East Gate to the Hommaru Palace.</li>
<li><strong>Admission</strong> changed on 1 October 2026 (the castle&rsquo;s page gives the price); junior high school age and younger are free. The counter takes cash, credit cards and IC cards (manaca, TOICA, Suica and others).</li>
<li><strong>Free English guided tours</strong> (AGGN) every day except 29 December to 4 January, at 12:30 from the Main Gate and the East Gate, no booking; they can be cancelled.</li>
<li><strong>Getting there:</strong> subway Meijo Line to Nagoyajo (M07), Tsurumai Line to Sengencho (T05), the Meitetsu Seto Line to Higashi-ote, the Me~guru bus or a city bus.</li>
</ul>
""" + sources(["castle"], "")

ATSUTA = """<h2 id="atsuta">Atsuta Jingu</h2>
<p>The shrine&rsquo;s own website is &ldquo;temporarily stopped for system maintenance&rdquo;, so this comes from the city&rsquo;s visitor bureau; recheck on the shrine&rsquo;s site when it is back.</p>
<ul>
<li><strong>Open for prayer around the clock</strong> (the bureau&rsquo;s English page: &ldquo;Shrine is open for 24 hours to pray&rdquo;).</li>
<li><strong>Getting there</strong> (the bureau&rsquo;s Japanese page): the main (south) gate is 7 minutes from <strong>Atsuta Jingu Temmacho</strong> (subway Meijo Line, exit 1); the west gate 7 minutes from <strong>Atsuta Jingu Nishi</strong> (Meijo Line, exit 2); the east gate 3 minutes from <strong>Jingu-mae</strong> (Meitetsu Nagoya Line); 8 minutes from JR <strong>Atsuta</strong> (Tokaido Line). Jingu-mae is also on the line from Centrair, about 21 minutes by μSKY.</li>
<li><strong>Treasure Hall and Kusanagi-kan:</strong> 9:00 to 16:30, entry until 16:00. Its closed days differ between the bureau&rsquo;s English and Japanese pages; the Japanese page says, as a rule, the last Thursday of the month and the day before, and 25 to 31 December.</li>
</ul>
""" + sources(["atsuta", "ncvbspots", "meitetsu"], "Check the shrine&rsquo;s own site when it is back.")

INUYAMA = """<h2 id="inuyama">Inuyama Castle</h2>
<p>Inuyama Castle: &ldquo;天守は現存する日本最古のものです&rdquo; (its keep is the oldest surviving in Japan), built around 1537.</p>
<div class="ps-warn"><strong class="h">4 January to 28 February 2027: no walk round the top balcony</strong>
<p>The railing and veranda of the 4th floor are being repaired. The keep stays open, but you cannot walk around the 4th-floor veranda. Admission does not change, and there is no scaffolding outside.</p></div>
<ul>
<li><strong>9:00 to 17:00</strong>, last entry 16:30; entry may be limited when crowded. Closed 29 to 31 December. A visit takes 30 to 40 minutes, but at weekends and in busy seasons waits can be over an hour. No reservations; the castle&rsquo;s site shows the live wait.</li>
<li>Inside the keep: no toilets or rest areas, no lifts, not wheelchair accessible. Pamphlets in English, Chinese and Korean at the gate.</li>
<li><strong>Getting there:</strong> from Meitetsu Nagoya, an Inuyama Line Express or Semi Express for Shin-Unuma to <strong>Inuyama</strong>, about 25 minutes; from Centrair, the μSKY for Shin-Unuma without changing, about 55 minutes. From Inuyama Station (west exit) about 20 minutes on foot.</li>
</ul>
""" + sources(["inuyama", "meitetsu"], "")

FOOD = """<h2 id="food">What to eat in Nagoya</h2>
<p>The city&rsquo;s visitor bureau calls Nagoya&rsquo;s local food <em>Nagoya-meshi</em>: dishes unique to the area, &ldquo;such as miso katsu, tebasaki and hitsumabushi, widely loved in and around Nagoya&rdquo; (translated from the Japanese).</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Dish</th><th>What it is</th></tr></thead>
<tbody>
<tr><td><strong>Hitsumabushi</strong></td><td>Grilled eel cut into strips on hot rice in a wooden tub. &ldquo;A gourmet dish in which a single serve is enjoyed in three different ways&rdquo;: the first bowl as it is, the second with condiments, the third with dashi or tea poured over</td></tr>
<tr><td><strong>Miso katsu</strong></td><td>Pork cutlet with a sauce made from bean miso (skewers too); some shops pour the sauce over, some dip the cutlet in a pot of it</td></tr>
<tr><td><strong>Tebasaki</strong></td><td>Chicken wing tips fried plain, brushed with a sweet and salty sauce and sprinkled with spices and sesame</td></tr>
<tr><td><strong>Kishimen</strong></td><td>MAFF: &ldquo;Flat udon ... It is the soul food of Aichi Prefecture&rdquo;; served cold in summer as &ldquo;Koro&rdquo;</td></tr>
<tr><td><strong>Miso-nikomi udon</strong></td><td>MAFF: chewy udon simmered in Hatcho-miso soup in an earthenware pot, the noodles made &ldquo;from wheat and water only without salt&rdquo;; add rice at the end to make ojiya</td></tr>
<tr><td><strong>Morning service</strong></td><td>At a coffee shop in the morning, order a drink and toast or a boiled egg comes with it. Try ogura toast: toast with butter or margarine and sweet red bean paste</td></tr>
<tr><td><strong>Tenmusu</strong></td><td>Small rice balls with a small shrimp tempura inside, wrapped in nori, about half the size of a usual rice ball; &ldquo;Originally from Tsu City, it became a Nagoya staple&rdquo;</td></tr>
</tbody></table></div>
<p>Also on the bureau&rsquo;s list: Nagoya Cochin chicken, ankake spaghetti, miso oden, dote-ni, Taiwan ramen, ebi-furai and curry udon.</p>
""" + sources(["ncvbfood", "maff"], "")

AROUND = """<h2 id="getting-around">Getting around: passes, Me~guru, IC cards</h2>
<h3>Subway and city bus passes (Nagoya City Transportation Bureau)</h3>
<ul>
<li><strong>City Bus &amp; Subway 1-Day Ticket</strong> and <strong>Subway 24-Hour Ticket</strong>; a <strong>City Bus 1-Day Ticket</strong> too.</li>
<li>The <strong>Donichi Eco Kippu</strong> (Weekend Eco Ticket): a 1-day ticket for city buses and subways &ldquo;available only on Saturdays, Sundays, and national holidays ... and the 8th day of each month&rdquo;.</li>
<li>Subway fares go by distance, in five zones; city buses charge one flat fare. Board a city bus at the front and pay as you get on. The Transportation Bureau&rsquo;s guide gives the current fares.</li>
</ul>
<h3>Me~guru, the sightseeing bus</h3>
<ul>
<li>From <strong>Nagoya Station bus stop 11</strong>, by the Toyota Commemorative Museum, Noritake Garden, Shikemichi, Nagoya Castle, the Tokugawa area and Sakae. The 8:30 and 9:00 from Nagoya Station run straight to Nagoya Castle; the 17:00 runs a short route.</li>
<li>Runs <strong>Tuesday to Sunday</strong>; not on Mondays (the next weekday when Monday is a holiday) or from 29 December to 3 January. Every 20 to 40 minutes at weekends and on holidays, every 30 to 60 minutes on weekdays.</li>
<li>It takes the Me~guru 1DAY ticket (sold on the bus), the Donichi Eco Kippu, the 1-Day Ticket and manaca, but not the Subway 24-Hour Ticket.</li>
</ul>
<h3>IC cards</h3>
<ul>
<li><strong>manaca</strong> works on Meitetsu, the subway and city buses, the Aonami Line and the Linimo; &ldquo;Other companies&rsquo; IC cards can be used in the manaca area.&rdquo;</li>
<li><strong>TOICA</strong> is JR Central&rsquo;s card: bought with cash only, and it works in the other main IC card areas, but &ldquo;It is not possible to use toica card to travel between disjoined IC card areas.&rdquo;</li>
</ul>
""" + sources(["kotsu", "ncvbmeguru", "manaca", "jrctoica", "tcmit"], "Fares change: check the operator&rsquo;s page.")

WEATHER = """<h2 id="weather">Weather</h2>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Month</th><th>Average</th><th>Notes</th></tr></thead>
<tbody>
<tr><td><strong>January</strong></td><td>4.8&#8451; (highs 9.3, lows 1.1)</td><td>The coldest month; a little snow is possible</td></tr>
<tr><td><strong>April</strong></td><td>14.6&#8451;</td><td></td></tr>
<tr><td><strong>June to July</strong></td><td>23.0 to 26.9&#8451;</td><td>Rainy season in Tokai, normally from about 6 June to about 19 July</td></tr>
<tr><td><strong>August</strong></td><td>28.2&#8451; (highs 33.2, lows 24.7)</td><td>The hottest month</td></tr>
<tr><td><strong>September</strong></td><td>24.5&#8451;</td><td>The wettest month (231.6 mm); typhoons are most likely to come near in September</td></tr>
<tr><td><strong>November</strong></td><td>12.6&#8451;</td><td></td></tr>
</tbody></table></div>
<p class="ps-note">JMA, Nagoya, 1991-2020 normals. Ghibli Park warns of summer heat from May to mid-October, and that in winter it can fall below 0&#8451; and snow.</p>
""" + sources(["jma", "ghibli"], "")

HELP = """<h2 id="help">Help: emergencies, doctors, lost property</h2>
<ul>
<li><strong>Emergency:</strong> <a href="tel:119">119</a> for an ambulance or fire, <a href="tel:110">110</a> for the police.</li>
<li><strong>Japan Visitor Hotline</strong> (JNTO): <a href="tel:+815038162787">050-3816-2787</a>, 24 hours, every day, in English, Chinese and Korean, for accidents, illness and disasters. (A city tourism page prints a different number for this hotline: use this one.)</li>
<li><strong>Finding a hospital or clinic:</strong> Aichi Prefecture&rsquo;s Aichi Emergency Medical Guide searches hospitals and clinics in Aichi, with foreign-language support, and has an automated phone and fax service for information on medical institutions, <a href="tel:+815058105884">050-5810-5884</a>. It gives no medical advice.</li>
<li><strong>Nagoya International Center</strong> (English support, including medical services in foreign languages): closed from 28 December 2026 to 4 January 2027.</li>
<li><strong>Ghibli Park</strong> help line, during opening hours: <a href="tel:+815036262455">+81 50 3626 2455</a>.</li>
<li><strong>Lost property:</strong> JR at Nagoya Station, 9:00 to 20:00; the subway, by the Sakae Station southwest gate, <a href="tel:+81529593847">052-959-3847</a>.</li>
<li><strong>Tourist help:</strong> the Nagoya Station Tourist Information Center on the central concourse, 8:30 to 19:00.</li>
</ul>
""" + sources(["basics", "ncvbtips", "aichiqq", "nic", "ghibli", "jrcstation", "kotsu", "ncvbinfo"], "")

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Nagoya Station Pocket Guide: no app, works offline</h3>
<p>Which side of the station, the Shinkansen gates and tracks, lockers and bags, the train from Centrair, the lines to Ghibli Park, LEGOLAND and Takayama, the Nozomi peak dates, Nagoya Castle, the Toyota museums, Inuyama Castle and Japanese phrases for staff, on one page that works with no signal. Add the Nagoya Station Pocket Guide to your Home Screen first. Then open it from the icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/nagoya-pocket?src=art_nagoya" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Open the Nagoya Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>"""

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 2 December 2026 against JR Central (the station map, timetable, Wi-Fi, luggage, TOICA and Nozomi pages, and the SCMaglev and Railway Park), the Japan Rail Pass site, Meitetsu, Kintetsu, the Nagoya City Transportation Bureau, Linimo, Ghibli Park, Nagoya Castle, Inuyama Castle, the Port of Nagoya Public Aquarium, the two Toyota museums and Toyota Motor Corporation, the Nagoya Convention &amp; Visitors Bureau, MAFF, JMA, the Nagoya International Center and Aichi Prefecture. Some official sites could not be read: Centrair and LEGOLAND Japan (bot walls) and Atsuta Jingu (down for maintenance). Where an official page did not tell us something (locker sizes, ATMs in the station, subway exits, the subway time to Fujigaoka) we say so instead of guessing; where pages disagree we give the safer wording. We print no prices: fares and tickets change, so we name the official page for each. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>2 Dec 2026:</strong> first version: Centrair, the station and its lines, lockers and bags, the Shinkansen, the Hida and Kintetsu, Ghibli Park, LEGOLAND and the SCMaglev and Railway Park, the aquarium, the Toyota museums, Nagoya Castle, Atsuta Jingu, Inuyama Castle, Nagoya food, getting around, weather and help.</li>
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
    + _card("Takayama Station Guide 2026", "The Hida from Nagoya, the Bus Center and its buses to Shirakawa-go, the old town and the morning markets.", "/blog/takayama-station-guide", "Station Guide")
    + _card("Kyoto Station Guide 2026", "Which side, platforms, buses and lockers at Kyoto Station, about 34 minutes from Nagoya by Nozomi.", "/blog/kyoto-station-guide", "Station Guide")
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
<div id="psPocketBar" role="region" aria-label="Nagoya Station Pocket Guide">
<div class="t"><b>Get the Nagoya Station Pocket Guide</b><span>No app, no sign-up. Works offline in the station.</span></div>
<a class="go" href="/nagoya-pocket?src=bar">Get it</a>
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

# ---- GetYourGuide box: tours and tickets for a search on Nagoya (partner D7IXONS, its own cmp so clicks can be told apart).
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

GYG_Q = "nagoya tour"
GYG_CMP = "ps-nagoya-station-guide"
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-nagoya-station").replace("__HEAD__", "Tours and tickets in Nagoya")
           .replace("__BLURB__", "Popular tours and tickets in and around Nagoya, as listed by our partner. Check what is included, and the meeting point, before you book.")
           .replace("__MORE__", "See more tours and tickets in Nagoya")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", "Nagoya").replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (2 Dec 2026): searches only, our own words, no partner name; outside the
#      box, so the row stays if the widget does not load. Ghibli Park tickets themselves come only from the park's own sales
#      page (the article says so); these are tours that a partner lists.
GYG_PICKS_PID = "gyg-nagoya-station-picks"
GYG_PICKS = [("Ghibli Park tours", "ghibli park tour"),
             ("LEGOLAND Japan", "legoland japan"),
             ("Inuyama Castle tours", "inuyama castle tour")]
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">Popular from Nagoya</strong> (partner link): %s</p>') % (
    GYG_PICKS_PID, " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-nagoya-station-guide-%d" % (quote(q), GYG_PARTNER, n)), lab)
        for n, (lab, q) in enumerate(GYG_PICKS, 1)))

# ---- the Shinkansen tickets box, as on the Shin-Osaka guide (same tracked link and wording as w109; its own placement id)
if not os.path.isfile(OSAKA_GUIDE):
    die("Shin-Osaka guide not found: " + OSAKA_GUIDE)
_og = open(OSAKA_GUIDE, encoding="utf-8").read().split("\n")
_jb = next((l for l in _og if l.lstrip().startswith('<div data-ps-placement="jw-shinkansen-osaka"')), None)
if _jb is None:
    die("Shinkansen tickets box (jw-shinkansen-osaka) not found on the Shin-Osaka guide")
if _jb.count("<div") != _jb.count("</div>"):
    die("Shinkansen tickets box is not on one line any more (Shin-Osaka guide changed?)")
JB_LINK = "https://www.japan-bullettrain.com/?via=packsmart"
if _jb.count(JB_LINK) < 2:
    die("Shinkansen tickets box: tracked link not found")
_RN = '<div class="jb-rn"><span class="jb-dot"></span><strong style="color:#0f0f23;font-size:1rem;">%s</strong></div>'
for _o, _n in (('data-ps-placement="jw-shinkansen-osaka"', 'data-ps-placement="jw-shinkansen-nagoya-station"'),
               (_RN % "Shin-Osaka Station", _RN % "Nagoya Station"),
               (_RN % "Tokyo" + _RN % "Hiroshima", _RN % "Tokyo" + _RN % "Shin-Osaka"),
               ('Shinkansen to Tokyo, Nagoya, Hiroshima and Hakata leave from Shin-Osaka Station. ',
                'The Tokaido Shinkansen to Tokyo, and to Kyoto and Shin-Osaka, leaves from Nagoya Station. ')):
    if _jb.count(_o) != 1:
        die("Shinkansen tickets box: text not found once: %r" % _o[:80])
    _jb = _jb.replace(_o, _n)
if "Going on by bullet train?" not in _jb:
    die("Shinkansen tickets box: heading not found")
JB_BOX = _jb.strip()

# ---- luggage storage line (as the Hiroshima and Hakata guides). The partner's Nagoya page was checked on 2 Dec 2026 (it
#      exists and names Nagoya Station); the short link was made through Travelpayouts that day. w121 gives it this page's Sub ID.
BAGS_P = ('<p data-ps-placement="nagoya-station-luggage" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">'
          '&#129523; No locker free, or a bag too big for one? <a href="https://radicalstorage.tpo.lu/suzToCTm" target="_blank" rel="nofollow noopener sponsored" '
          'style="color:#00C9A7;text-decoration:underline;">Store your bags in Nagoya</a> (partner link) and explore hands-free, or leave them before Ghibli Park.</p>')


# ---- the car rental box, copied from the Shinjuku Station guide (as w122), with its own placement id. The pick-up chips stay
#      the ones checked there; the search box takes any place, so the text tells readers to type Nagoya.
#      Placed after Getting around.
def block_in(pid, lines):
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


if not os.path.isfile(SJ_GUIDE):
    die("Shinjuku Station guide not found: " + SJ_GUIDE)
cars = block_in("discovercars-shinjuku-station", open(SJ_GUIDE, encoding="utf-8").read().split("\n"))
if cars.count("discovercars-shinjuku-station") != 4:
    die("car rental box: expected the placement id four times (attribute, style, script, GA4 event)")
cars = cars.replace("discovercars-shinjuku-station", "discovercars-" + SLUG)
for _o, _n in (("Rent a Car near Tokyo: Go Where Trains and Buses Don't", "Rent a Car around Nagoya: Go Where Trains and Buses Don't"),
               ("Lakeside roads below Mount Fuji and mountain villages sit a long way from any station. With your own car you stop when you like, and the luggage rides with you.",
                "Inuyama Castle and the Toyota car museum in Nagakute are easy to string together with your own car. With your own car you stop when you like, and the luggage rides with you."),
               ("Skip the car inside Tokyo, where trains are quicker. Choose a pick-up point, collect the car as you leave town, then compare prices below. Japan drives on the left.",
                "Skip the car inside Nagoya, where the subway is quicker, and for Ghibli Park, which has no parking. Type Nagoya or the airport in the search box, collect the car as you leave town, then compare prices below. Japan drives on the left.")):
    if cars.count(_o) != 1:
        die("car rental box: text not found once: %r" % _o[:80])
    cars = cars.replace(_o, _n)
if "campaign_id=117" not in cars or "powered_by=false" not in cars:
    die("car rental box: not the DiscoverCars widget with campaign 117 and powered_by=false")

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

STATION = STATION.replace("__BAGS__", BAGS_P)
SHINKANSEN = SHINKANSEN.replace("__JB__", JB_BOX)
BODY = "\n\n".join([
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published December 2, 2026 · Last updated December 2026 · Facts checked 2 Dec 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    WARN_CSS,
    '<p>Nagoya Station is where the Tokaido Shinkansen stops between Tokyo and Kyoto, the Limited Express Hida leaves for Takayama, and the trains from '
    'Chubu Centrair Airport come in; Meitetsu, Kintetsu, the subway and the Aonami Line all start beside it. Most visitors come for <strong>Ghibli Park</strong>, '
    'whose tickets are sold only in advance. This guide puts the official facts in one place: which side of the station, the Shinkansen gates and tracks, '
    'lockers and bags, the Nozomi peak dates, and how to reach Ghibli Park, LEGOLAND Japan, the aquarium, the Toyota museums, Nagoya Castle, Atsuta Jingu and Inuyama Castle.</p>',
    toc_html,
    QUICK,
    CENTRAIR,
    LAYOUT,
    STATION,
    airalo,
    STATION2,
    SHINKANSEN,
    GHIBLI,
    LEGO,
    AQUA,
    TOYOTA,
    CASTLE,
    ATSUTA,
    INUYAMA,
    GYG_BOX,
    GYG_PICKS_ROW,
    FOOD,
    AROUND,
    cars,
    WEATHER,
    HELP,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Planning more of Japan?</strong> Our <a href="/blog/japan-travel-packing-guide">Japan travel and packing guide</a> covers what to pack, rail passes, etiquette and a budget breakdown. '
    'Going on to Takayama or Kyoto? See our <a href="/blog/takayama-station-guide">Takayama Station guide</a> and <a href="/blog/kyoto-station-guide">Kyoto Station guide</a>.\n</div>',
    "<!-- FIRST-HAND NOTES: add notes and photos from a visit to Nagoya Station here -->",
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
if "data-src=" in BODY or len(_src_keys) < 25:
    die("source notes not gathered (%d sources)" % len(_src_keys))
SOURCES = ('<h2 id="sources">Sources</h2>\n<p>Every fact on this page comes from the official sources below, '
           'read on 2 December 2026. Timetables, fares and opening hours change, so check on the day.</p>\n'
           + '<details class="ps-srcbox"><summary>Show all %d official sources</summary>\n<ul class="ps-sources">\n' % len(_src_keys)
           + "".join("<li>%s</li>\n" % esc(SRC[k]) for k in _src_keys) + "</ul></details>")
_faq = BODY.index('<h2 id="faq">')
BODY = BODY[:_faq] + SOURCES + "\n\n" + BODY[_faq:]
# hero button: a quiet way into the Pocket Guide from the top of the article (as w71)
HERO_CTA = ('        <div style="margin:48px 0 0;text-align:center;">'
            '<a href="/nagoya-pocket?src=hero" onclick="try{window.gtag&&gtag(\'event\',\'pocket_prompt\',{event_category:\'engagement\',action:\'open_hero\',page_path:location.pathname});}catch(e){}" '
            'style="display:inline-flex;align-items:center;gap:12px;background:#00C9A7;color:#0f0f23;text-align:left;padding:12px 14px 12px 20px;width:340px;max-width:100%;box-sizing:border-box;border-radius:12px;text-decoration:none;min-height:44px;box-shadow:0 6px 18px rgba(0,0,0,.28);line-height:1.2;">'
            '<span style="flex:1;min-width:0;text-align:left;">'
            '<span style="display:block;font-weight:700;font-size:0.8rem;opacity:0.8;">Save to your phone</span>'
            '<span style="display:block;font-weight:800;font-size:1.05rem;margin-top:2px;">Nagoya Station Pocket Guide</span>'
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, 2 Dec 2026)
    __import__("hero_scene").scene("nagoya-castle-dusk"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Station Guide • Japan · Published 2 Dec 2026 · __READ__ min read</div>',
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

# GA4 click names for the partner links (idempotent)
for _dom, _nm in (("p.sakuramobile.jp", "Sakura_Mobile"), ("japan-bullettrain.com", "Japan_Bullet_Train"), ("klook.tpo.lu", "Klook"),
                  ("radicalstorage.tpo.lu", "Radical_Storage")):
    if "'%s'" % _dom not in page:
        page = page.replace("'klook.tpx.li': 'Klook',", "'%s': '%s',\n        'klook.tpx.li': 'Klook'," % (_dom, _nm), 1)
    if "'%s'" % _dom not in page:
        die("could not add %s to the affiliate click map" % _dom)


_vis = re.sub(r"<script[^>]*>.*?</script>", "", page, flags=re.S)
_vis_body = _vis[_vis.index('<div class="content">'):]
for _bad in ("Sanmachi", "Nohi", "Jinya", "Sarubobo", "Kenrokuen", "takayama-pocket", "Hakata", "Gero"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover Takayama, Kanazawa or Hakata text in the Nagoya Station article: %r" % _bad)
# no prices in our own words (CLAUDE.md): no yen figures in the article's text, outside the partner blocks (which carry none either)
_txt = re.sub(r"<[^>]+>", " ", re.sub(r"<style[^>]*>.*?</style>", "", _vis_body, flags=re.S))
_yen = re.findall(r"[0-9][0-9,]*\s*(?:yen|円)|¥\s?[0-9]", _txt)
if _yen:
    die("a price in the article's own words (no prices in body copy): %r" % _yen[:5])
# the visitor bureau's wrong numbers must never be copied (docs/research/nagoya-sources.md, Help), and none of its phone numbers
for _n in ("3816-3787", "3510-0110", "541-4301", "581-0100", "551-6115", "551-6111", "671-4151"):
    if _n in page:
        die("a phone number we do not print is on the page: " + _n)
# Ghibli Park: the park's own ticket page is named; its overseas sellers are neither linked nor named; no keep reopening year
if re.search(r"(?i)\bklook\b|lawson", _vis):
    die("a ticket seller named in the article's own words")
if re.search(r"(?i)keep[^.]{0,80}\b(reopen|complet)\w*[^.]{0,40}\b20[2-4]\d", _vis):
    die("a reopening or completion year for Nagoya Castle's keep")
for _must in ("2 p.m. (Japan time)", "December 10th 2026", "Tickets (Overseas Purchase)", "from November 30th through December 8th, 2026",
              "Fujigaoka", "Linimo", "suspended plant tours", "Hommaru Palace", "4 January to 28 February 2027", "050-3816-2787"):
    if _must not in page:
        die("a fact the note asks for is missing: %r" % _must)
if page.index('id="ghibli"') > min(page.index('id="%s"' % k) for k in ("legoland", "aquarium", "toyota", "castle", "atsuta", "inuyama")):
    die("Ghibli Park must lead the sights")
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
for _pid in ("gyg-nagoya-station", "gyg-nagoya-station-picks", "airalo-nagoya-station", "jw-shinkansen-nagoya-station", "nagoya-station-luggage",
             "discovercars-" + SLUG):
    if len(re.findall(r'(?<![\[\'])data-ps-placement="%s"' % re.escape(_pid), page)) != 1:   # not the boxes' own querySelector
        die("placement %s not on the page exactly once" % _pid)
_hrefs = " ".join(re.findall(r'href="([^"]*)"', page)).lower() + " ".join(re.findall(r'data-ps-placement="([^"]*)"', page))
for _no in ("pickups-", "klook", "economybookings", "welcomepickups"):   # links and placements only (the click map names them all)
    if _no in _hrefs:
        die("unexpected partner block on the Nagoya page: " + _no)
for _q in ("q=nagoya%20tour&", "cmp=ps-nagoya-station-guide-1", "cmp=ps-nagoya-station-guide-2", "cmp=ps-nagoya-station-guide-3"):
    if _q not in page:
        die("tours search missing: " + _q)
if page.count('<table class="checklist-table">') < 8:
    die("tables must use class checklist-table (%d)" % page.count('<table class="checklist-table">'))
if len(DESC) > 160:
    die("description longer than 160 characters (%d)" % len(DESC))
# ---- Nagoya Station Pocket Guide: standalone page + service worker + manifest (works offline once visited)
POCKET_PATH = "/nagoya-pocket"
THEME = "#2f6f62"   # the green copper of the castle roofs, one colour per guide
GUIDE_ID = "nagoya"
AIRPORT_CODE = "NAGOYA"
GA_ID = "G-0C4Z7VVGPE"
AUTO_INSTALL_SHEET = True   # False = never auto-open the install sheet on first visit (the quiet strip stays)
SPONSOR = None              # one labelled slot under the Find tab. Example:
# SPONSOR = {"id": "acme", "brand": "Acme Hotels", "line": "Rooms near the station", "cta": "See offer", "url": "https://example.com/nagoya"}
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
    if(/^tel:/i.test(h)){ var d=h.replace(/^tel:/i,'').replace(/[^0-9+]/g,''); var nm={'119':'fire_ambulance','110':'police','+815038162787':'visitor_hotline','+815058105884':'aichi_medical','+815036262455':'ghibli_park','+81529593847':'subway_lost'}; pgTrack('pg_call',{dest:nm[d]||d,where:whereNow()}); return; }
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
# ---- Find tab: what you need at the station, per side (T1 = the Sakura-dori side, east: towers, subway Higashiyama Line, Meitetsu,
#      Kintetsu; T2 = the Taiko-dori side, west: the Shinkansen gates, JR Bus, taxis, the Aonami Line). Where an official page did not
#      tell us, the answer says what to do instead of guessing. No prices (fares change: the sheets name the official page).
_ASK_TIC = "Ask at the Nagoya Station Tourist Information Center on the central concourse, next to the Central Ticket Gate (8:30 to 19:00)."
_INFO = ("Nagoya Station Tourist Information Center: inside JR Nagoya Station, central concourse, next to the Central Ticket Gate. 8:30 to 19:00 "
         "(2 and 3 Jan 8:30 to 17:00), closed 29 Dec to 1 Jan. English, leaflets, sightseeing tickets, free Wi-Fi. "
         "Tourist Information Center, Taiko-dori Exit: in the west station square, 9:00 to 17:00, closed 29 Dec to 1 Jan. "
         "JR Information center and the JR ticket office (5:30 to 23:00) are on the central walkway.")
_LOCK = ("JR Central's station map shows coin-locker symbols at several points, inside and outside the gates; Kintetsu mentions lockers along the "
         "passage in the JR station building. Sizes, prices and a staffed counter were not on any official page we read: follow the locker signs. "
         "The city's Oasis 21 i Center in Sakae lists baggage storage.")
_BAGS = ("Ghibli Park: no large bags or suitcases, and no storage service (a few lockers at the North Gate, the Global Center and the West Gate): "
         "leave big bags in the city first. Nagoya Castle: free lockers inside the Hommaru Palace entrance for suitcases. "
         "Shinkansen: bags of 161 to 250 cm (three sides added) need a seat with an oversized baggage space, booked ahead; over 250 cm not allowed.")
_LINES = {
    "T1": "This side: the subway Higashiyama Line (for Fujigaoka and Ghibli Park) from the Sakura-Dori Gate; the Sakura-dori Line from the central walkway; "
          "Meitetsu Nagoya (Centrair, Inuyama) and Kintetsu-Nagoya (Ise, Nara, Osaka-Namba, on B1F). Meitetsu to Kintetsu: leave Meitetsu by its West Gates. "
          "Subway exit numbers were not on the pages we read: follow the signs.",
    "T2": "This side: the Shinkansen gates, and the Aonami Line (LEGOLAND, the SCMaglev and Railway Park) from the south end, next to the Taiko-Dori South Ticket Gate. "
          "For the subway, Meitetsu or Kintetsu, cross the central concourse to the Sakura-dori side.",
}
_SHINK = {
    "T1": "The Shinkansen gates are on the other side, Taiko-dori. From inside the JR gates use the Shinkansen North or South Transfer Gate; from the street, "
          "cross the central concourse to the Shinkansen North or South Ticket Gate. Tracks 14 and 15 for Tokyo, 16 and 17 for Kyoto and Shin-Osaka.",
    "T2": "This side: the Shinkansen North and South Ticket Gates. From inside the JR gates use the Shinkansen North or South Transfer Gate. "
          "Tracks 14 and 15 for Tokyo, 16 and 17 for Kyoto and Shin-Osaka.",
}
_CASH = ("ATM in the station: none confirmed (no official list could be read, and JR's map shows none). " + _ASK_TIC +
         " Cards from abroad work at Seven Bank ATMs (in 7-Eleven stores and other places) and Japan Post Bank ATMs (in post offices); some may not work.")
_WIFI = ("JR-Central_Free: near the access points around the Shinkansen gates and waiting rooms, on the Shinkansen platforms, and around the JR Information "
         "Center and Tourist Information. Log in again every 60 min. On the Shinkansen: Shinkansen_Free_Wi-Fi, every 30 min. Free Wi-Fi on Meitetsu's "
         "μSKY too.")
_TOILET = ("JR Central's station map marks toilets, waiting rooms, lifts and AEDs on both sides of the station: follow the signs. "
           "Kintetsu with big bags: a lift from the JR station building down to its gates on B1F.")
_TICKETS = ("JR ticket office on the central walkway: 5:30 to 23:00. Nozomi seats: all reserved 25 Dec 2026 to 5 Jan 2027, 9 to 11 Jan and 20 to 22 Mar 2027; "
            "reserved seats on sale at 10:00 one month before. Kintetsu: limited express ticket office at its gates. "
            "Ghibli Park: no tickets at the park, only in advance online.")
_LOST = ("JR lost property office at Nagoya Station: 9:00 to 20:00. Subway: next to the Sakae Service Center, by the Sakae Station southwest gate, "
         "9:00 to 20:00 (closed 1 and 2 Jan), 052-959-3847.")
_UNWELL = ("Emergency, free, 24 hours: 119 for an ambulance or fire, 110 for the police (Help tab). Help in English: the Japan Visitor Hotline, 050-3816-2787, 24 hours. "
           "Hospitals and clinics in Aichi: the Aichi Emergency Medical Guide, automated phone and fax 050-5810-5884 (no medical advice).")
FINDER_DATA = {
    "terms": [["T1", "Sakura-dori side (east)"], ["T2", "Taiko-dori side (west)"]],
    "items": [
        ["info", "Tourist information", {"T1": _INFO, "T2": _INFO}],
        ["shink", "Shinkansen gates", _SHINK],
        ["lines", "Subway, Meitetsu, Kintetsu, Aonami", _LINES],
        ["lockers", "Coin lockers", {"T1": _LOCK, "T2": _LOCK}],
        ["luggage", "Big bags", {"T1": _BAGS, "T2": _BAGS}],
        ["money", "Cash and ATMs", {"T1": _CASH, "T2": _CASH}],
        ["meet", "Meeting points", {
            "T1": "The gold clock, on the central concourse on the Sakura-dori side, in front of the Towers escalator (JR Central's suggested meeting spot).",
            "T2": "The silver clock, on the Taiko-dori side.",
        }],
        ["taxi", "Taxis and buses", {
            "T1": "Ghibli Park bus: the Meitetsu Bus Center, 4th floor, stand 24 (only on park opening days). Me~guru sightseeing bus: Nagoya Station stop 11 "
                  "(Tuesday to Sunday). JR's map shows the taxis and the JR Bus stop on the Taiko-dori side.",
            "T2": "This side: taxis, the JR Bus stop and JR Expressway Bus tickets. The Ghibli Park bus leaves from the Meitetsu Bus Center, 4th floor, stand 24.",
        }],
        ["wifi", "Wi-Fi", {"T1": _WIFI, "T2": _WIFI}],
        ["toilet", "Toilets, lifts", {"T1": _TOILET, "T2": _TOILET}],
        ["tickets", "Tickets", {"T1": _TICKETS, "T2": _TICKETS}],
        ["lost", "Lost something", {"T1": _LOST, "T2": _LOST}],
        ["unwell", "Feeling unwell", {"T1": _UNWELL, "T2": _UNWELL}],
    ],
}

POCKET_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Nagoya Station Pocket Guide | PackSmart</title>
<meta name="description" content="A simple Nagoya Station helper that works offline: which side, the Shinkansen gates and tracks, lockers, the train from Centrair, and the lines to Ghibli Park, LEGOLAND and Takayama. By PackSmart.">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="__GUIDE_URL__">
<meta name="theme-color" content="#1a1a3e">
<link rel="manifest" href="/nagoya-pocket.webmanifest">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/images/nagoya-apple-touch-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Nagoya">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<script>__PG_BOOT__</script>
<style>__CSS__</style>
</head>
<body>
<header class="top">
<div><strong>Nagoya Station Pocket Guide</strong><span class="by">by PackSmart &middot; 2 Dec 2026</span></div>
<div class="status" id="status" role="status">Checking...</div>
</header>
<button type="button" class="inst-strip" id="instStrip" hidden><span class="ico" aria-hidden="true">&#128242;</span><span><b>Add this to your home screen</b><br>so it works with no internet</span><span class="go">How</span></button>
<div class="panels" id="panels">
<section class="panel" id="p-find" role="tabpanel" aria-labelledby="t-find">
<button type="button" class="conn slim" id="domeBtn"><span class="ic" aria-hidden="true">&#128645;</span><span class="tx"><b>To the Shinkansen</b><small>Gates on the Taiko-dori side. Tokyo 14&ndash;15, Osaka 16&ndash;17</small></span><span class="go" aria-hidden="true">&rsaquo;</span></button>
<p class="seg-h">Which side of the station are you on?</p>
<div class="seg" id="seg"></div>
<p class="seg-h" style="margin-top:14px">What do you need? <span class="small">Tap one.</span></p>
<div class="pager" id="pager"><div class="track" id="track"><div class="tiles pane" id="tiles"></div><div class="tiles pane off" id="tiles2" aria-hidden="true"></div></div></div>
<p class="hint">Not sure? Ask at the Tourist Information Center on the central concourse (8:30 to 19:00).</p>
<div id="sponsor" hidden></div>
<noscript><p class="card">This guide needs JavaScript. Please turn it on, or ask at the tourist information centre.</p></noscript>
</section>
<section class="panel" id="p-airport" role="tabpanel" aria-labelledby="t-airport" hidden>
<div class="heroline"><span class="big2">29&nbsp;min</span><span><b>Centrair to Meitetsu Nagoya by &mu;SKY.</b><br>About 38 min by limited express. Meitetsu trains.</span></div>
<ul class="lastl">
<li class="hot"><span class="tm">1</span><span class="wh"><b>&mu;SKY: platform 1 at the airport</b>All first class: buy a &mu;ticket too, at the left of the gate</span></li>
<li><span class="tm">2&ndash;3</span><span class="wh"><b>Other trains: platform 2 or 3</b>Ordinary cars need only the regular ticket</span></li>
<li><span class="tm">21&nbsp;min</span><span class="wh"><b>To Jingu-mae for Atsuta Jingu</b>By &mu;SKY; Kanayama 24 min</span></li>
<li><span class="tm">57&nbsp;min</span><span class="wh"><b>To Inuyama, no change</b>By the &mu;SKY for Shin-Unuma</span></li>
</ul>
<div class="tiles" id="airTiles"></div>
<p class="hint">Trains from Meitetsu and Kintetsu; cash and bags from Centrair&rsquo;s floor guide.</p>
</section>
<section class="panel" id="p-trains" role="tabpanel" aria-labelledby="t-trains" hidden>
<div class="heroline"><span class="big2">34&nbsp;min</span><span><b>To Kyoto by Nozomi, tracks 16&ndash;17.</b><br>Tokyo about 1 h 35, tracks 14&ndash;15.</span></div>
<ul class="lastl">
<li class="hot"><span class="tm">25 Dec</span><span class="wh"><b>Nozomi all reserved, 25 Dec to 5 Jan</b>Also 9 to 11 Jan and 20 to 22 Mar 2027</span></li>
<li><span class="tm">7:43</span><span class="wh"><b>First Hida to Takayama</b>Track 11, about 2 h 20. 10 a day</span></li>
<li class="hot"><span class="tm">20:17</span><span class="wh"><b>Last Hida to Takayama</b>All seats reserved 25 Dec to 5 Jan</span></li>
<li><span class="tm">85&nbsp;min</span><span class="wh"><b>To Ise by Kintetsu</b>Limited express from Kintetsu-Nagoya (B1F)</span></li>
</ul>
<p class="small" style="text-align:center;margin:0 0 6px">JR Central&rsquo;s timetable from 14 March 2026 (a sample of trains). Tracks can change.</p>
<div class="tiles" id="trainTiles"></div>
<p class="hint">Follow the departure boards on the day.</p>
</section>
<section class="panel" id="p-sights" role="tabpanel" aria-labelledby="t-sights" hidden>
<div class="heroline"><span class="big2">10th</span><span><b>Ghibli Park tickets: on sale the 10th, 2 p.m. Japan time,</b><br>two months ahead. Feb 2027 tickets: 10 Dec 2026.</span></div>
<ul class="lastl">
<li class="hot"><span class="tm">9 Dec</span><span class="wh"><b>Ghibli Park reopens</b>Closed for maintenance 30 Nov to 8 Dec 2026; closed Tuesdays</span></li>
<li><span class="tm">9:00</span><span class="wh"><b>Nagoya Castle opens</b>To 16:30. Keep closed; Hommaru Palace open</span></li>
<li><span class="tm">24&nbsp;min</span><span class="wh"><b>LEGOLAND and the SCMaglev museum</b>Aonami Line to Kinjo-futo</span></li>
<li><span class="tm">25&nbsp;min</span><span class="wh"><b>Inuyama Castle</b>Meitetsu to Inuyama, then 20 min on foot</span></li>
</ul>
<div class="tiles" id="sightTiles"></div>
<p class="hint">Hours change with the seasons: check on the day.</p>
<p class="offer" id="toursOffer">Tours from Nagoya (partner link, needs internet): <a href="__GYG_POCKET__" target="_blank" rel="nofollow noopener sponsored">see what is on</a></p>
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
<p class="sec-h">Doctors</p>
<a class="num air" href="tel:+815058105884"><span class="ni" aria-hidden="true">&#127973;</span><span class="nt"><b>Aichi Emergency Medical Guide</b><span>050-5810-5884</span><small>Automated phone and fax: hospitals and clinics. No medical advice</small></span></a>
<p class="sec-h">At Ghibli Park only</p>
<a class="num air" href="tel:+815036262455"><span class="ni" aria-hidden="true">&#127807;</span><span class="nt"><b>Ghibli Park help line</b><span>+81 50 3626 2455</span><small>During opening hours. No ticket sales by phone</small></span></a>
<p class="sec-h">Lost something on the subway</p>
<a class="num air" href="tel:+81529593847"><span class="ni" aria-hidden="true">&#128230;</span><span class="nt"><b>Subway lost and found</b><span>052-959-3847</span><small>By Sakae Station, 9:00 to 20:00</small></span></a>
</div>
<div class="tiles hnav" id="hnav2"></div>
</div>
</div></div>
<div class="quiet"><div class="card slim" id="shareCard" hidden><div class="row"><div><h2>Helping someone travel?</h2><p>Send them this guide for offline use.</p></div><button type="button" class="big" id="shareBtn">Send it</button></div></div>
<div class="card slim install" id="install"><div class="row"><div><h2>Keep this on your phone</h2><p>Add it to your home screen. Works offline.</p><p class="small" id="instDesk">Open this page on your phone, then add it to your home screen.</p></div><div id="instHow" hidden><button type="button" class="big" id="instBtn">Show me</button></div></div></div>
<p class="small">Details come from JR Central, the Japan Rail Pass site, Meitetsu, Kintetsu, the Nagoya City Transportation Bureau, Linimo, Ghibli Park, Nagoya Castle, Inuyama Castle, the Port of Nagoya Public Aquarium, the Toyota museums, the Nagoya Convention &amp; Visitors Bureau, JMA and Aichi Prefecture, checked 2 December 2026. Timetables and hours change. If you cannot find something, ask at the Tourist Information Center on the central concourse. Found something out of date? <a href="/contact">Tell us</a> (needs internet). We count anonymous taps to improve this guide: no name, no account. <a href="/privacy-policy">Privacy</a> &middot; <a href="#" id="pgOpt">Turn off counting</a>. The full guide is at <a href="__GUIDE_URL__">packsmartapp.com</a> (needs internet).</p></div>
</section>
</div>
<nav class="tabs" role="tablist" aria-label="Sections">
<button type="button" role="tab" id="t-find" data-tab="find" aria-selected="true"><span aria-hidden="true">&#128269;</span>Find</button>
<button type="button" role="tab" id="t-airport" data-tab="airport" aria-selected="false"><span aria-hidden="true">&#9992;&#65039;</span>Airport</button>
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
  var ICON={info:'\\u2139\\uFE0F',shink:'\\uD83D\\uDE85',lines:'\\uD83D\\uDE87',lockers:'\\uD83D\\uDCE6',luggage:'\\uD83E\\uDDF3',money:'\\uD83D\\uDCB4',meet:'\\uD83D\\uDD70\\uFE0F',taxi:'\\uD83D\\uDE95',wifi:'\\uD83D\\uDCF6',toilet:'\\uD83D\\uDEBB',tickets:'\\uD83C\\uDFAB',lost:'\\uD83D\\uDCF1',unwell:'\\uD83C\\uDFE5'};
  var SHORT={info:'Tourist information',shink:'Shinkansen gates',lines:'Subway, Meitetsu, Kintetsu',lockers:'Coin lockers',luggage:'Big bags',money:'Cash, ATMs',meet:'Meeting points',taxi:'Taxis, buses',wifi:'Wi-Fi',toilet:'Toilets, lifts',tickets:'Tickets',lost:'Lost something',unwell:'Feeling unwell'};
  var term='ALL', lastTile=null;
  try{ var s=localStorage.getItem('ngyTerm'); if(s&&/^(ALL|T1|T2)$/.test(s)) term=s; }catch(e){}
  function $(id){return document.getElementById(id);}
  /* side selector */
  var seg=$('seg');
  function segBtn(id,html,cls){
    var b=document.createElement('button'); b.type='button'; b.setAttribute('data-t',id); if(cls) b.className=cls;
    b.innerHTML=html; b.addEventListener('click',function(){ term=id; try{localStorage.setItem('ngyTerm',id);}catch(e){} paintSeg(); }); return b;
  }
  var CAP={T1:['Subway, Meitetsu, Kintetsu','Sakura-dori'],T2:['Shinkansen, Aonami','Taiko-dori']};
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
  var LIST=['shink','lines','lockers','info','luggage','money','meet','taxi','wifi','toilet','tickets','lost','unwell'].map(function(id){ return item(id); });
  LIST.forEach(function(it,n){
    var b=document.createElement('button'); b.type='button'; b.className='tile c'+(n%3); b.setAttribute('data-id',it[0]);
    var ic=document.createElement('span'); ic.className='ic'; ic.setAttribute('aria-hidden','true'); ic.textContent=ICON[it[0]]||'\\u2022';
    var tx=document.createElement('span'); tx.className='tx'; tx.textContent=SHORT[it[0]]||it[1];
    b.appendChild(ic); b.appendChild(tx);
    b.addEventListener('click',function(){ openSheet(it,b); });
    (n<MAIN?tiles:tiles2).appendChild(b);
    if(n===MAIN-1){ tiles.appendChild(pill('pgnext','\\u2192','More','Taxis, Wi-Fi, tickets, feeling unwell',function(){ slideTo(1); })); }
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
  var NONE='We did not find this on the official pages. Ask station staff, or the Tourist Information Center on the central concourse.';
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
  function src(t){ return '<p class="sm">Source: '+t+', checked 2 December 2026.</p>'; }
  /* Airport tab (trains from Meitetsu and Kintetsu; cash and bags from Centrair's floor guide via the owner's screenshots, 2 Dec 2026) */
  function muskyHTML(){
    return '<p class="n2"><b>&mu;SKY limited express</b> to Meitetsu Nagoya: about <b>29 min</b>, from <b>platform 1</b>.</p>'
      +'<ul class="pl"><li><b>All first class:</b> buy a &mu;ticket as well as the regular ticket. Tickets and &mu;tickets are sold at the left of the gate.</li>'
      +'<li>Every seat is reserved; &mu;tickets go on sale a month before. On board it costs more, and if the train is full you stand.</li>'
      +'<li>A &mu;ticket is not valid after its train has left: no changes or refunds if you miss it.</li>'
      +'<li>Free Wi-Fi on board. Kintetsu&rsquo;s page says about 30 min.</li></ul>'
      +src('Meitetsu and Kintetsu')+more('#centrair');
  }
  function ltdHTML(){
    return '<p class="n2"><b>Limited express</b> to Meitetsu Nagoya: about <b>38 min</b>, from platform 2 or 3.</p>'
      +'<ul class="pl"><li>Cars 1 and 2 are first class (a &mu;ticket); the ordinary cars need only the regular ticket.</li>'
      +'<li>Early in the morning and late at night an express runs: about 45 min (Kintetsu&rsquo;s page).</li>'
      +'<li>Meitetsu&rsquo;s airport page gives the current fares.</li></ul>'
      +src('Meitetsu and Kintetsu')+more('#centrair');
  }
  function tapHTML(){
    return '<p class="n2"><b>Tap to Ride</b> (a contactless credit card) works at the airport station and at Meitetsu Nagoya.</p>'
      +'<ul class="pl"><li>It charges adult fares, and one card covers one person.</li>'
      +'<li>Meitetsu&rsquo;s page does not say whether a &mu;ticket can be paid this way: buy the &mu;ticket at the machine.</li>'
      +'<li>manaca and other IC cards work on Meitetsu too.</li></ul>'
      +src('Meitetsu')+more('#centrair');
  }
  function airStopsHTML(){
    return '<p class="n2"><b>Other stops from the airport</b> (shortest times, by &mu;SKY / other trains):</p>'
      +'<ul class="pl"><li><b>Jingu-mae</b> (Atsuta Jingu): 21 / 29 min.</li>'
      +'<li><b>Kanayama</b> (for the Meiko Line to the aquarium): 24 / 32 min.</li>'
      +'<li><b>Inuyama</b> (Inuyama Castle): 57 / 84 min; the &mu;SKY for Shin-Unuma goes without a change.</li>'
      +'<li><b>Ghibli Park:</b> a Meitetsu Bus from Centrair, about 85 min (Centrair&rsquo;s bus page).</li></ul>'
      +src('Meitetsu and Centrair')+more('#centrair');
  }
  function cashAirHTML(){
    return '<p class="n2"><b>Cash at Centrair</b>, from the airport&rsquo;s own floor guide:</p>'
      +'<ul class="pl"><li><b>2F, Arrival Lobby:</b> ATMs of Seven Bank and AEON Bank.</li>'
      +'<li><b>2F, Access Plaza</b> (towards the trains): an E-Net ATM in the FamilyMart (7:00&ndash;23:00) and an MUFG Bank ATM.</li>'
      +'<li><b>Exchange:</b> Access Plaza 6:30&ndash;20:30; Terminal 1 2F arrivals (MUFG Bank) 7:00&ndash;22:00; Terminal 1 3F departures 7:00&ndash;18:00; Terminal 2 1F arrivals, weekdays 11:00&ndash;17:00 only.</li>'
      +'<li>Seven Bank&rsquo;s ATMs take cards issued abroad (Visa, Mastercard and others).</li></ul>'
      +src('Centrair (floor guide and currency exchange page) and Seven Bank');
  }
  function bagsAirHTML(){
    return '<p class="n2"><b>Bags at Centrair</b>, from the airport&rsquo;s own floor guide:</p>'
      +'<ul class="pl"><li><b>Left luggage:</b> Baggage Storage on 2F (northeast) and on 3F (southeast).</li>'
            +'<li><b>Coin lockers:</b> on 3F (by domestic security and by international departures) and on 4F.</li>'
      +'<li>Hours and prices are not on the floor guide: ask at the counter.</li></ul>'
      +src('Centrair floor guide')
      +'<p class="offer">&#129523; Going into Nagoya first? <a href="https://radicalstorage.tpo.lu/suzToCTm" target="_blank" rel="nofollow noopener sponsored">Store your bags in Nagoya</a> (partner link)</p>';
  }
  function busAirHTML(){
    return '<p class="n2"><b>Airport buses</b>, from Centrair&rsquo;s bus page (checked 2 December 2026):</p>'
      +'<ul class="pl"><li><b>To Nagoya Station:</b> the daytime bus to the Meitetsu Bus Center was <b>suspended</b>. A <b>late-night and early-flight bus</b> runs to Nagoya Station West Gate (about 55 min). By day, take the train.</li>'
      +'<li><b>Ghibli Park:</b> a Meitetsu Bus, about 85 min; <b>Fujigaoka</b> about 55 min.</li>'
      +'<li><b>Sakae and Fushimi:</b> about 55 min.</li>'
      +'<li><b>Kinjo-futo</b> (LEGOLAND, SCMaglev): the bus was <b>suspended</b>; take the train via Nagoya and the Aonami Line.</li>'
      +'<li>Timetables and fares: on each bus company&rsquo;s own site.</li></ul>'
      +src('Centrair');
  }
  function taxiAirHTML(){
    return '<p class="n2"><b>Taxi</b> from Terminal 1:</p>'
      +'<ul class="pl"><li>The pick-up zone is reached from the <b>Access Plaza</b>: take the passage from the arrivals lobby.</li>'
      +'<li>About <b>50 min</b> to Nagoya Station, at many times the train fare: Centrair lists the fares by destination.</li></ul>'
      +src('Centrair');
  }
  function t2HTML(){
    return '<p class="n2"><b>Terminal 2</b> is about a <b>7-minute walk</b> from the airport&rsquo;s train station.</p>'
      +'<ul class="pl"><li><b>From the train:</b> after the ticket gate turn <b>left</b> through the Access Plaza, take the <b>moving walkway</b> towards FLIGHT OF DREAMS, and go through FLIGHT OF DREAMS.</li>'
      +'<li>You arrive at the 2nd-floor entrance of the Terminal 2 departures lobby.</li>'
      +'<li><b>By bus:</b> some routes do not stop at Terminal 2. From the Terminal 1 bus stop (1F), walk to Terminal 2 through Centrair Garden.</li>'
      +'<li><b>Airlines at Terminal 2</b> (airport list, 2 December 2026): Cebu Pacific, Jeju Air, Spring Airlines and Tigerair Taiwan. Most others, including Peach and Jetstar Japan, use Terminal 1. Check your booking: airlines can move.</li></ul>'
      +src('Centrair');
  }
  function infoAirHTML(){
    return '<p class="n2"><b>Tourist information</b> at Centrair, three centres:</p>'
      +'<ul class="pl"><li><b>Terminal 1, 2F arrivals lobby:</b> Central Japan Travel Center, 9:00&ndash;19:30.</li>'
      +'<li><b>Next to the airport station&rsquo;s ticket gate:</b> Meitetsu Tourist Information Center, 10:00&ndash;19:00, every day; information mainly on Nagoya&rsquo;s railways, in foreign languages.</li>'
      +'<li><b>Access Plaza, 1F:</b> Tokoname Tourist Information Center, 10:00&ndash;21:00.</li></ul>'
      +src('Centrair');
  }
  function simAirHTML(){
    return '<p class="n2"><b>SIM and Wi-Fi rental counters</b> at Centrair:</p>'
      +'<ul class="pl"><li><b>Terminal 1, 2F arrivals lobby:</b> 7:30&ndash;21:00.</li>'
      +'<li><b>Access Plaza</b> (towards the trains): two counters, 6:30&ndash;22:00.</li>'
      +'<li><b>Terminal 1, 3F departures:</b> 7:00&ndash;22:00.</li>'
      +'<li><b>Terminal 2:</b> 1F arrivals 12:00&ndash;16:00; the 2F counters are mostly unstaffed.</li>'
      +'<li>Prices and stock: ask at each counter. An eSIM set up before you fly avoids the queue.</li></ul>'
      +src('Centrair');
  }
  function medAirHTML(){
    return '<p class="n2"><b>Feeling unwell at Centrair?</b></p>'
      +'<ul class="pl"><li><b>Emergency:</b> tell the nearest airport staff or security guard. There are 74 AEDs around the airport.</li>'
      +'<li><b>Medical clinic:</b> Terminal 1, 2F, with a doctor on duty. Weekdays 9:00&ndash;17:00 (last reception 16:30); closed Saturdays, Sundays, public holidays and 29 December&ndash;3 January.</li>'
      +'<li>Phone: <a href="tel:+81569387050">0569-38-7050</a>.</li>'
      +'<li>The clinic works with various overseas travel insurers: ask your insurer first.</li></ul>'
      +src('Centrair');
  }
  function arriveHTML(){
    return '<ul class="pl"><li>Meitetsu Nagoya is on the <b>Sakura-dori side</b> of the JR station.</li>'
      +'<li><b>To the Shinkansen:</b> cross the central concourse to the Taiko-dori side (Shinkansen North or South Ticket Gate).</li>'
      +'<li><b>To Kintetsu:</b> leave Meitetsu by its <b>West Gates</b>, then down to B1F. With big bags: up to the street, left into the JR building, along the coin lockers, then the lift down.</li>'
      +'<li><b>To the subway:</b> Higashiyama Line from the Sakura-Dori Gate side.</li></ul>'
      +src('JR Central, Meitetsu and Kintetsu')+more('#layout');
  }
  /* Trains tab */
  function tokyoHTML(){
    return '<p class="n2"><b>To Tokyo</b>: tracks <b>14 and 15</b>. About 1 h 35 by Nozomi, 1 h 47 by Hikari.</p>'
      +'<ul class="pl"><li>Examples (from Tokyo): Nozomi 1 Tokyo 6:00, Nagoya 7:34; Hikari 631 Tokyo 6:21, Nagoya 8:08.</li>'
      +'<li>JNTO&rsquo;s round figure: about 1 h 40.</li></ul>'
      +src('JR Central and JNTO')+more('#shinkansen');
  }
  function westHTML(){
    return '<p class="n2"><b>To Kyoto and Shin-Osaka</b>: tracks <b>16 and 17</b>. Kyoto about 34 min, Shin-Osaka about 47 min by Nozomi.</p>'
      +'<ul class="pl"><li>Examples: Nozomi 1 Nagoya 7:35, Kyoto 8:09, Shin-Osaka 8:22. Hikari 631 Nagoya 8:13, Kyoto 9:08. Kodama 861 Nagoya 6:51, Kyoto 7:38.</li>'
      +'<li>A basic timetable: not all trains are listed.</li></ul>'
      +src('JR Central')+more('#shinkansen');
  }
  function peakHTML(){
    return '<p class="n2"><b>Every Nozomi seat is reserved</b> on peak days: <b>25 Dec 2026 to 5 Jan 2027</b>, 9 to 11 Jan 2027, 20 to 22 Mar 2027.</p>'
      +'<ul class="pl"><li>With a non-reserved ticket you may stand in the passageway, not in the Green Cars (cars 8 to 10).</li>'
      +'<li>Reserved seats go on sale at 10:00, one month before the day.</li></ul>'
      +src('JR Central')+more('#shinkansen');
  }
  function jrpHTML(){
    return '<p class="n2">The <b>Japan Rail Pass</b> does not cover the <b>Nozomi</b> on its own.</p>'
      +'<ul class="pl"><li>Buy the special Nozomi and Mizuho ticket for pass holders <b>before boarding, each time</b>; it is sold from one month before the day.</li>'
      +'<li>The pass covers the Limited Express Hida to Takayama.</li>'
      +'<li>The Japan Rail Pass site gives the current price.</li></ul>'
      +src('the Japan Rail Pass site')+more('#shinkansen');
  }
  function hidaHTML(){
    return '<p class="n2"><b>Limited Express Hida to Takayama</b>: about 2 h 20 min (JNTO), from <b>track 11</b>.</p>'
      +'<ul class="pl"><li>10 a day: 7:43, 8:43, 9:39, 10:48, 11:43, 12:48, 14:48, 16:03, 18:12, <b>20:17 the last</b> (March 2026 timetable).</li>'
      +'<li><b>25 Dec 2026 to 5 Jan 2027:</b> all seats reserved. Get a seat reservation before you board.</li>'
      +'<li>Free JR-Central Wi-Fi in every car.</li></ul>'
      +src('JR Central and JNTO')+more('#shinkansen')
      +'<p class="sm"><a href="/blog/takayama-station-guide?src=pk_nagoya">Our Takayama Station guide</a> (needs internet)</p>';
  }
  function kintetsuHTML(){
    return '<p class="n2"><b>Kintetsu</b> from Kintetsu-Nagoya (B1F, Sakura-dori side), by limited express, about:</p>'
      +'<ul class="pl"><li><b>Ise</b> (Iseshi, Ujiyamada) 85 min; Kashikojima 125 min.</li>'
      +'<li><b>Osaka-Namba</b> 130 min; <b>Nara</b> 155 min; <b>Kyoto</b> 165 min.</li>'
      +'<li>Limited express ticket office at its gates. The KINTETSU RAIL PASS is digital only since 1 April 2025.</li></ul>'
      +src('Kintetsu Railway')+more('#shinkansen');
  }
  function bigBagHTML(){
    return '<p class="n2"><b>Big suitcase on the Shinkansen?</b></p>'
      +'<ul class="pl"><li>Up to 160 cm (three sides added): at your feet or on the rack.</li>'
      +'<li><b>161 to 250 cm:</b> book a seat with an oversized baggage space. Without a booking a fee is charged on board.</li>'
      +'<li>Over 250 cm: not allowed on board.</li></ul>'
      +src('JR Central')+more('#at-the-station');
  }
  function tracksHTML(){
    return '<ul class="pl"><li><b>14&ndash;15</b> Shinkansen for Tokyo. <b>16&ndash;17</b> for Kyoto and Shin-Osaka.</li>'
      +'<li><b>11</b> the Hida (Takayama); 11&ndash;13 Kansai Main Line; 7, 8, 10 Chuo Main Line; 2&ndash;6 Tokaido Line. Track 1 is closed.</li>'
      +'<li>Shinkansen gates on the Taiko-dori side; transfer gates from the JR concourse.</li></ul>'
      +src('JR Central')+more('#layout');
  }
  /* Sights tab */
  function ghibliTixHTML(){
    return '<p class="n2"><b>Ghibli Park tickets: in advance only</b>, for a set date. None at the park, none by phone.</p>'
      +'<ul class="pl"><li><b>On sale</b> two months ahead, on the <b>10th at 2 p.m. Japan time</b>. February 2027 tickets: <b>10 Dec 2026, 2 p.m.</b></li>'
      +'<li>Premium (all five areas, all buildings) or Standard (Grand Warehouse, Mononoke Village, Valley of Witches).</li>'
      +'<li>In one name: everyone enters with that person. <b>Bring your passport.</b></li>'
      +'<li>No refunds or changes; no resale. Once a month per ticket type, up to six tickets.</li>'
      +'<li>Buy on the park&rsquo;s own &ldquo;Tickets (Overseas Purchase)&rdquo; page, which lists its official sellers.</li></ul>'
      +src('Ghibli Park')+more('#ghibli');
  }
  function ghibliGoHTML(){
    return '<p class="n2"><b>To Ghibli Park</b>: subway <b>Higashiyama Line</b> to <b>Fujigaoka</b> (the end of the line), then the <b>Linimo</b> to <b>Ai-Chikyuhaku-kinen-koen</b>, about 13 min. Exit 2.</p>'
      +'<ul class="pl"><li><b>Bus:</b> Meitetsu Bus Center, Nagoya Station, <b>4th floor, stand 24</b>; only on park opening days; some runs are cashless.</li>'
      +'<li>No parking. Over New Year the Linimo runs its weekend timetable.</li>'
      +'<li>No large bags or suitcases; no storage at the park.</li></ul>'
      +src('Ghibli Park and Linimo')+more('#ghibli');
  }
  function ghibliDaysHTML(){
    return '<p class="n2"><b>Ghibli Park closed days</b>: Tuesdays, 28 Dec to 3 Jan, and maintenance <b>30 Nov to 8 Dec 2026</b>.</p>'
      +'<ul class="pl"><li>Dec 2026: 1&ndash;8, 15, 22, 28&ndash;31. Jan 2027: 1&ndash;3, 5, 12, 19, 26. Feb: 2, 9, 16, 24. Mar: 2, 9, 16, 23, 30.</li>'
      +'<li>Weekdays 10:00 to 17:00; weekends and holidays 9:00 to 17:00. Grand Warehouse entry times 9:00 to 14:00; last entry to other areas 16:30.</li>'
      +'<li>It may close without notice in bad weather. Help line +81 50 3626 2455.</li></ul>'
      +src('Ghibli Park')+more('#ghibli');
  }
  function legoHTML(){
    return '<p class="n2"><b>LEGOLAND Japan</b>: Aonami Line to <b>Kinjo-futo</b>, about 24 min. The line starts at the south end of the Taiko-dori side.</p>'
      +'<ul class="pl"><li>From Kinjo-futo Station: the pedestrian bridge and walkway past Maker&rsquo;s Pier to the park.</li><li>From 10:00; closing times and closed days vary, and on busy days admission may start earlier: check LEGOLAND Japan&rsquo;s calendar.</li><li>No car park of its own: the park asks visitors to come by train.</li><li>Phone from abroad: <a href="tel:+815058400505">050-5840-0505</a>.</li><li>Tickets online, by date: children 3 to 18, adults from 19.</li><li><b>Taller than:</b> Flying NINJAGO 125&nbsp;cm, Beetle Bounce 90&nbsp;cm. Many rides need an adult with children under 100&ndash;130&nbsp;cm; Miniland, DUPLO Play and the Driving Schools have no limit.</li><li><b>Closed:</b> 13&ndash;14 and 19&ndash;21 January 2027 (park calendar).</li><li><b>No outside food or drinks</b> (baby food, allergy lunch boxes and a small water bottle are allowed) and <b>no large wheeled luggage</b>: use a locker first.</li><li>Cards, contactless and QR payments (Alipay+, WeChat Pay, PayPay) accepted.</li>'
      +'<li>SEA LIFE Nagoya is in the LEGOLAND Japan Hotel.</li></ul>'
      +src('LEGOLAND Japan (access, calendar and ticket pages), the Nagoya Convention &amp; Visitors Bureau and JR Central')+more('#legoland');
  }
  function maglevHTML(){
    return '<p class="n2"><b>SCMaglev and Railway Park</b>: about 2 min on foot from Kinjofuto Station (Aonami Line).</p>'
      +'<ul class="pl"><li>10:00 to 17:30, last entry 17:00. <b>Closed Tuesdays</b> (the next day if Tuesday is a holiday) and 28 Dec to 1 Jan.</li>'
      +'<li>39 trains on show, a big diorama, driving simulators (same-day ticket, first come first served).</li></ul>'
      +src('JR Central')+more('#legoland');
  }
  function aquaHTML(){
    return '<p class="n2"><b>Port of Nagoya Public Aquarium</b>: open. Subway Meiko Line to <b>Nagoyako</b>, exit 3, 5 min.</p>'
      +'<ul class="pl"><li><b>Closed Mondays</b> (next day after a Monday holiday); open daily in Golden Week, Jul to Sep, New Year and spring holidays.</li>'
      +'<li>Winter (Dec to mid-Mar) 9:30 to 17:00; normally to 17:30. Last entry 1 h before closing.</li>'
      +'<li>From Nagoya Station: Higashiyama Line to Sakae, Meijo Line to Nagoyako; or change at Kanayama to the Meiko Line.</li></ul>'
      +src('Port of Nagoya Public Aquarium')+more('#aquarium');
  }
  function toyotaHTML(){
    return '<p class="n2"><b>Toyota City plant tours: suspended</b> since 12 July 2021 (Motomachi, Takaoka, Tsutsumi). Toyota lists tours at some other plants: check its own page. The museums are open.</p>'
      +'<ul class="pl"><li><b>Toyota Commemorative Museum of Industry and Technology</b>, near Nagoya Station: 3 min from Sako Station (Meitetsu), or Me~guru from stop 11. 9:30 to 17:00.</li>'
      +'<li><b>Toyota Automobile Museum</b>, Nagakute: Linimo to Geidai-dori, exit 1, 5 min. 9:30 to 17:00.</li>'
      +'<li>Both closed Mondays (Tuesday after a Monday holiday) and over New Year.</li></ul>'
      +src('Toyota Motor Corporation and the two museums')+more('#toyota');
  }
  function castleHTML(){
    return '<p class="n2"><b>Nagoya Castle</b>: the <b>main keep is closed</b> (low earthquake resistance; a wooden rebuild is under way). The <b>Hommaru Palace is open</b>.</p>'
      +'<ul class="pl"><li>9:00 to 16:30, entry until 16:00. Hommaru Palace to 16:00. Closed 29 Dec to 1 Jan.</li>'
      +'<li>Subway Meijo Line to Nagoyajo, or the Me~guru (8:30 and 9:00 from Nagoya Station run straight there).</li>'
      +'<li>Free English tours at 12:30 from the Main and East Gates (not 29 Dec to 4 Jan).</li>'
      +'<li>Palace: no food, no phone use. Free lockers for suitcases.</li></ul>'
      +src('Nagoya Castle')+more('#castle');
  }
  function atsutaHTML(){
    return '<p class="n2"><b>Atsuta Jingu</b>: open for prayer around the clock.</p>'
      +'<ul class="pl"><li>Main gate: 7 min from Atsuta Jingu Temmacho (Meijo Line, exit 1). East gate: 3 min from Jingu-mae (Meitetsu). JR Atsuta: 8 min.</li>'
      +'<li>Treasure Hall 9:00 to 16:30 (entry to 16:00); its closed days differ between official pages.</li>'
      +'<li>The shrine&rsquo;s own site is down for maintenance.</li></ul>'
      +src('the Nagoya Convention &amp; Visitors Bureau')+more('#atsuta');
  }
  function inuyamaHTML(){
    return '<p class="n2"><b>Inuyama Castle</b>: the oldest surviving keep in Japan.</p>'
      +'<ul class="pl"><li>Meitetsu Nagoya to <b>Inuyama</b> by Express or Semi Express for Shin-Unuma, about 25 min; then about 20 min on foot from the west exit.</li>'
      +'<li>9:00 to 17:00, last entry 16:30. Closed 29 to 31 Dec. Waits of over an hour at weekends.</li>'
      +'<li><b>4 Jan to 28 Feb 2027:</b> keep open, but no walk round the 4th-floor veranda.</li>'
      +'<li>No lifts or toilets inside the keep.</li></ul>'
      +src('Inuyama Castle')+more('#inuyama');
  }
  function foodHTML(){
    return '<p class="n2"><b>What to eat in Nagoya</b> (the city&rsquo;s own list):</p>'
      +'<ul class="pl"><li><b>Hitsumabushi</b>: grilled eel on rice, eaten three ways (plain, with condiments, with dashi or tea).</li>'
      +'<li><b>Miso katsu</b>, <b>tebasaki</b> (fried wing tips), <b>kishimen</b> (flat noodles), <b>miso-nikomi udon</b>, <b>tenmusu</b>.</li>'
      +'<li><b>Morning service</b>: order a drink in the morning and toast or an egg comes with it.</li></ul>'
      +src('the Nagoya Convention &amp; Visitors Bureau and MAFF')+more('#food');
  }
  function aroundHTML(){
    return '<ul class="pl"><li><b>Me~guru</b> sightseeing bus from Nagoya Station stop 11: Tuesday to Sunday (not 29 Dec to 3 Jan); the 1DAY ticket is sold on board.</li>'
      +'<li>Subway and bus: 1-Day Ticket, Subway 24-Hour Ticket, and the Donichi Eco Kippu (weekends, holidays and the 8th of each month).</li>'
      +'<li><b>manaca</b> and other IC cards work on the subway, buses, Meitetsu, the Aonami Line and the Linimo. TOICA is bought with cash only.</li></ul>'
      +src('the Nagoya City Transportation Bureau and Meitetsu')+more('#getting-around');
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
  addTiles('airTiles',[['\\uD83D\\uDE84','\\u03BCSKY to Nagoya',muskyHTML],['\\uD83D\\uDE86','Other trains',ltdHTML],['\\uD83D\\uDCB3','Pay by card',tapHTML],['\\uD83D\\uDCB4','Cash at the airport',cashAirHTML],['\\u2139\\uFE0F','Tourist information',infoAirHTML],['\\uD83D\\uDCF6','SIM and Wi-Fi',simAirHTML],['\\uD83C\\uDFE5','Feeling unwell',medAirHTML],['\\uD83E\\uDDF3','Bags and lockers',bagsAirHTML],['\\uD83D\\uDE8C','Airport buses',busAirHTML],['\\uD83D\\uDE95','Taxi',taxiAirHTML],['\\u2708\\uFE0F','Terminal 2',t2HTML],['\\uD83D\\uDCCD','Other stops, Ghibli bus',airStopsHTML],['\\uD83D\\uDEAA','Arriving at Nagoya',arriveHTML]]);
  addTiles('trainTiles',[['\\uD83D\\uDDFC','To Tokyo',tokyoHTML],['\\uD83D\\uDE85','Kyoto, Shin-Osaka',westHTML],['\\u26A0\\uFE0F','Nozomi peak days',peakHTML],['\\uD83C\\uDFAB','JR Pass and Nozomi',jrpHTML],['\\u23F0','Hida to Takayama',hidaHTML],['\\u26E9\\uFE0F','Kintetsu: Ise, Nara',kintetsuHTML],['\\uD83E\\uDDF3','Big suitcases',bigBagHTML],['\\uD83D\\uDD22','Tracks',tracksHTML]]);
  addTiles('sightTiles',[['\\uD83C\\uDF9F\\uFE0F','Ghibli Park tickets',ghibliTixHTML],['\\uD83C\\uDF3F','Ghibli Park: getting there',ghibliGoHTML],['\\uD83D\\uDCC5','Ghibli Park closed days',ghibliDaysHTML],['\\uD83E\\uDDF1','LEGOLAND Japan',legoHTML],['\\uD83D\\uDE84','SCMaglev museum',maglevHTML],['\\uD83D\\uDC2C','Aquarium',aquaHTML],['\\uD83D\\uDE97','Toyota museums',toyotaHTML],['\\uD83C\\uDFEF','Nagoya Castle',castleHTML],['\\u26E9\\uFE0F','Atsuta Jingu',atsutaHTML],['\\uD83C\\uDFEF','Inuyama Castle',inuyamaHTML],['\\uD83C\\uDF71','What to eat',foodHTML],['\\uD83D\\uDE8C','Buses, passes, IC cards',aroundHTML]]);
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
  var h=(location.hash||'').replace('#',''); go(/^(find|airport|trains|sights|help)$/.test(h)?h:'find');
  function shinkGoHTML(){
    return '<p class="n2">The <b>Shinkansen gates</b> are on the <b>Taiko-dori side</b> (west): the Shinkansen North and South Ticket Gates from the street, or the North and South <b>Transfer Gates</b> from inside the JR gates.</p>'
      +'<ul class="pl"><li>Tracks <b>14 and 15</b> for Tokyo; <b>16 and 17</b> for Kyoto and Shin-Osaka.</li>'
      +'<li>Coming from Meitetsu, Kintetsu or the subway (Sakura-dori side): cross the central concourse.</li>'
      +'<li><b>Nozomi all reserved</b> 25 Dec 2026 to 5 Jan 2027 (and 9 to 11 Jan, 20 to 22 Mar 2027).</li></ul>'
      +src('JR Central')+more('#layout');
  }
  $('domeBtn').addEventListener('click',function(){ try{ pgTrack('pg_tile',{tab:'find',item:'shinkansen_shortcut'}); }catch(e){} openInfo('\\uD83D\\uDE85','To the Shinkansen',shinkGoHTML(),$('domeBtn')); });
  /* offline status and install */
  var st=$('status'), saved=false;
  function paint(){
    if(!navigator.onLine){ st.className='status off'; st.textContent=saved?'Offline: saved copy':'Offline'; }
    else if(saved){ st.className='status saved'; st.textContent='Saved for offline use'; }
    else { st.className='status'; st.textContent='Online'; }
  }
  window.addEventListener('online',paint); window.addEventListener('offline',paint); paint();
  if('serviceWorker' in navigator){
    navigator.serviceWorker.register('/nagoya-sw.js',{scope:'/nagoya-pocket',updateViaCache:'none'})
      .then(function(){ return navigator.serviceWorker.ready; })
      .then(function(){ return caches.has('nagoya-pocket-v1'); })
      .then(function(ok){ saved=!!ok; if(!saved){ setTimeout(function(){ caches.has('nagoya-pocket-v1').then(function(k){ saved=!!k; paint(); }); },2500);} paint(); })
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
  function needed(){ return mobile&&!standalone&&flag('ngyInstalled')!=='1'; }
  function refresh(){
    var n=needed(); strip.hidden=!n;
    $('instHow').hidden=!n; $('instDesk').hidden=mobile;
    if(standalone||flag('ngyInstalled')==='1'){ $('install').hidden=true; }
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
  function markInstalled(){ flag('ngyInstalled','1'); refresh(); }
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
    ['go','\U0001F685','Shinkansen gate','新幹線の改札はどこですか？','Shinkansen no kaisatsu wa doko desu ka?','Where is the Shinkansen ticket gate?'],
    ['go','\U0001F687','Subway','地下鉄はどこですか？','Chikatetsu wa doko desu ka?','Where is the subway?'],
    ['go','\U0001F33F','Ghibli Park?','これはジブリパークに行きますか？','Kore wa Jiburi Paaku ni ikimasu ka?','Does this go to Ghibli Park?'],
    ['go','\U0001F69D','Linimo','リニモの乗り場はどこですか？','Rinimo no noriba wa doko desu ka?','Where do I board the Linimo?'],
    ['go','\U0001F9F1','LEGOLAND?','これはレゴランドに行きますか？','Kore wa Rego Rando ni ikimasu ka?','Does this go to LEGOLAND Japan?'],
    ['go','\U0001F3EF','Nagoya Castle?','これは名古屋城に行きますか？','Kore wa Nagoya-jou ni ikimasu ka?','Does this go to Nagoya Castle?'],
    ['go','\U0001F689','Nagoya Station?','これは名古屋駅に行きますか？','Kore wa Nagoya-eki ni ikimasu ka?','Does this go to Nagoya Station?'],
    ['go','\U0001F4DE','Call a taxi','タクシーを呼んでください。','Takushii o yonde kudasai.','Please call a taxi.'],
    ['go','\U0001F4CD','Take me here','この住所までお願いします。','Kono juusho made onegai shimasu.','Please take me to this address. Show the address on your phone.'],
    ['stn','\U0001F685','Nozomi?','これはのぞみですか？','Kore wa Nozomi desu ka?','Is this the Nozomi?'],
    ['stn','\U0001F3AB','JR Pass OK?','ジャパン・レール・パスは使えますか？','Japan Reeru Pasu wa tsukaemasu ka?','Can I use the Japan Rail Pass?'],
    ['stn','\U0001F4BA','Reserve a seat','指定席をお願いします。','Shiteiseki o onegai shimasu.','A reserved seat, please.'],
    ['stn','\U0001F9F3','Big suitcase seat','特大荷物スペースつき座席をお願いします。','Tokudai nimotsu supeesu tsuki zaseki o onegai shimasu.','A seat with an oversized baggage space, please.'],
    ['stn','\U0001F686','Hida train?','特急ひだの乗り場はどこですか？','Tokkyuu Hida no noriba wa doko desu ka?','Where do I board the Limited Express Hida?'],
    ['stn','✈️','Meitetsu to airport','名鉄の中部国際空港行きはどこですか？','Meitetsu no Chuubu Kokusai Kuukou yuki wa doko desu ka?','Where is the Meitetsu train to Centrair Airport?'],
    ['stn','\U0001F3AB','μticket','ミューチケットをください。','Myuu chiketto o kudasai.','A μticket (μSKY seat ticket), please.'],
    ['stn','\U0001F6AA','Sakura-dori side','桜通口はどこですか？','Sakura-doori-guchi wa doko desu ka?','Where is the Sakura-dori side exit?'],
    ['stn','\U0001F6AA','Taiko-dori side','太閤通口はどこですか？','Taikou-doori-guchi wa doko desu ka?','Where is the Taiko-dori side exit?'],
    ['stn','ℹ️','Tourist information','観光案内所はどこですか？','Kankou annaijo wa doko desu ka?','Where is the tourist information office?'],
    ['stn','\U0001F9F3','Coin lockers','コインロッカーはどこですか？','Koin rokkaa wa doko desu ka?','Where are the coin lockers?'],
    ['stn','\U0001F3E7','ATM','近くにATMはありますか？','Chikaku ni eetiiemu wa arimasu ka?','Is there an ATM near here?'],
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
  var askCat='basics'; try{ var sc=localStorage.getItem('ngyAskCat'); if(sc&&ASKC.some(function(c){return c[0]===sc;})) askCat=sc; }catch(e){}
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
    b.addEventListener('click',function(){ askCat=c[0]; try{localStorage.setItem('ngyAskCat',c[0]);}catch(e){} paintAsk(); });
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
    $('shareBtn').addEventListener('click',function(){ try{ navigator.share({title:'Nagoya Station Pocket Guide',url:location.origin+location.pathname+'?src=share'}); }catch(e){} });
  }
  window.addEventListener('beforeinstallprompt',function(e){ e.preventDefault(); dp=e; });
  window.addEventListener('appinstalled',function(){ pgTrack('pg_installed',{via:'browser'}); markInstalled(); if(!inst.hidden) closeSheet(); });
  /*__PG_HOOKS__*/
  refresh();
  if(needed()&&!flag('ngyIntro')&&AUTO_INSTALL_SHEET){ flag('ngyIntro','1'); setTimeout(function(){ if(sheet.hidden&&inst.hidden){ instVia='auto'; openInst(); } },700); }
})();
</script>
</body>
</html>
"""
_GYG_POCKET = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-nagoya-pocket" % (quote("nagoya tour"), GYG_PARTNER)
POCKET_HTML = (POCKET_HTML.replace("__CSS__", POCKET_CSS).replace("__FINDER_JSON__", json.dumps(FINDER_DATA, ensure_ascii=False)).replace("__KLP_JSON__", json.dumps({k: v for k, v in KLK.items() if v}))
               .replace("__PG_BOOT__", PG_BOOT).replace("/*__PG_HOOKS__*/", PG_HOOKS).replace("__GUIDE_URL__", URL)
               .replace("__GYG_POCKET__", html.escape(_GYG_POCKET)))
if re.search(r"\b(India|Indian|INR|Rs\.?|rupee|lakh|Aadhaar|UPI|VFS|BLS)\b|₹", re.sub(r"<script[^>]*>.*?</script>", "", POCKET_HTML, flags=re.S)):
    die("neutral-rule violation in the pocket guide")
for _bad in ("takayama-pocket", "Sanmachi", "Sarubobo", "tkyTerm", "tkyInstalled", "tkyIntro", "tkyAskCat", "Nohi", "Jinya", "oldTownHTML", "Gero", "Kenrokuen", "Hakata"):
    if _bad in POCKET_HTML:
        die("leftover Takayama, Kanazawa or Hakata text in the Nagoya Station Pocket Guide: %r" % _bad)
for _n in ("3816-3787", "3510-0110", "541-4301", "581-0100", "551-6115", "551-6111", "671-4151"):
    if _n in POCKET_HTML:
        die("a phone number we do not print is in the Pocket Guide: " + _n)
if re.search(r"(?i)\bklook\b|lawson", POCKET_HTML):
    die("a ticket seller named in the Pocket Guide")
_pvis = re.sub(r"<[^>]+>", " ", POCKET_HTML)
if re.findall(r"[0-9][0-9,]*\s*(?:yen|円)|¥\s?[0-9]", _pvis):
    die("a price in the Pocket Guide: %r" % re.findall(r"[0-9][0-9,]*\s*(?:yen|円)|¥\s?[0-9]", _pvis)[:5])
if re.search(r"__[A-Z][A-Z_]+__", POCKET_HTML):
    die("placeholder left in the Nagoya Station Pocket Guide: %r" % re.search(r"__[A-Z][A-Z_]+__", POCKET_HTML).group(0))
for _bad in (" app.", " app ", "free Pocket", "Install the", "Install this"):
    if _bad in re.sub(r"<script[^>]*>.*?</script>", "", POCKET_HTML, flags=re.S):
        die("Pocket Guide wording rule: %r" % _bad)

POCKET_SW = """/* Nagoya Station Pocket Guide service worker. Bump V when the page changes shape. */
var V='nagoya-pocket-v1';
var PAGE='/nagoya-pocket';
var SHELL=[PAGE,'/nagoya-pocket.webmanifest','/favicon-32.png','/images/nagoya-icon-v2-192.png','/images/nagoya-icon-v2-512.png','/images/nagoya-icon-v2-maskable-512.png','/images/nagoya-apple-touch-180.png'];
self.addEventListener('install',function(e){
  e.waitUntil(caches.open(V).then(function(c){return c.addAll(SHELL);}).then(function(){return self.skipWaiting();}));
});
self.addEventListener('activate',function(e){
  e.waitUntil(caches.keys().then(function(ks){
    return Promise.all(ks.filter(function(k){return k.indexOf('nagoya-pocket-')===0&&k!==V;}).map(function(k){return caches.delete(k);}));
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
    "name": "Nagoya Station Pocket Guide",
    "short_name": "Nagoya",
    "description": "A simple Nagoya Station helper that works offline: which side, the Shinkansen gates, lockers, the train from Centrair, and the lines to Ghibli Park, LEGOLAND and Takayama.",
    "start_url": POCKET_PATH,
    "scope": POCKET_PATH,
    "display": "standalone",
    "background_color": THEME,
    "theme_color": "#1a1a3e",
    "lang": "en",
    "icons": [
        {"src": "/images/nagoya-icon-v2-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "/images/nagoya-icon-v2-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "/images/nagoya-icon-v2-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}, indent=2) + "\n"
PUB = os.path.join(ROOT, "public")
for _ic in ("nagoya-icon-v2-192.png", "nagoya-icon-v2-512.png", "nagoya-icon-v2-maskable-512.png", "nagoya-apple-touch-180.png"):
    if not os.path.isfile(os.path.join(PUB, "images", _ic)):
        die("pocket guide icon missing: public/images/" + _ic + " (the service worker would fail to install without it)")

# ---- anchors for the Japan guide link, the blog card and the sitemap: check everything before writing anything
MARK = "nagoya-station-guide link"
jp = open(TEMPLATE, encoding="utf-8").read()
jp_new = jp
if MARK not in jp:
    anchor = re.search(r'(<!-- takayama-station-guide link -->\s*<p>.*?</p>)', jp, re.S)
    if not anchor:
        die("anchor for the Japan guide link (Takayama Station sentence) not found: run the Takayama Station generator (w111) first")
    add = ('\n\n<!-- %s -->\n<p>Changing at Nagoya, or going to Ghibli Park? Our <a href="/blog/%s">Nagoya Station guide</a> covers the two sides of the station, '
           'the Shinkansen gates and tracks, lockers, the train from Centrair Airport, the Nozomi peak dates, and how to reach Ghibli Park, LEGOLAND Japan, '
           'Nagoya Castle and Inuyama Castle.</p>') % (MARK, SLUG)
    jp_new = jp.replace(anchor.group(1), anchor.group(1) + add, 1)

bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/mt-fuji-day-trip" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Mt Fuji day trips card (anchor for the new card) was not found: run w122 first")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Nagoya Station guide: title card with Nagoya Castle and its golden shachihoko" width="680" height="340" loading="lazy">\n'
            '            <div class="blog-card-body">\n'
            '                <span class="tag">Station Guide</span>\n'
            '                <h2>%s</h2>\n'
            '                <p>%s</p>\n'
            '                <span class="meta">December 2, 2026 &middot; %d min read</span>\n'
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
rx = re.compile(r"(<loc>%s/blog/japan-travel-packing-guide</loc>\s*<lastmod>)[^<]*(</lastmod>)" % re.escape(SITE))
if not rx.search(sm):
    die("sitemap entry for the Japan guide not found")
sm = rx.sub(lambda _m: _m.group(0) if re.search(r"<lastmod>([^<]*)", _m.group(0)).group(1) >= TODAY else _m.group(1) + TODAY + _m.group(2), sm, count=1)  # only move the date forward


def make_card_img(write=False):
    """A plain dark title card (as takayama-station-card-680.webp): no photo, so a name and the drawn castle keep with its golden fish."""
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
            t = min(1.0, max(0.0, (x / (W * S)) * 0.55 + (y / (H * S)) * 0.45))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3))
    d = ImageDraw.Draw(im)
    big = ImageFont.truetype(fb, 46 * S)
    small = ImageFont.truetype(fr, 21 * S)
    d.text((44 * S, 112 * S), "Nagoya", font=big, fill=(255, 255, 255))
    d.text((44 * S, 166 * S), "Station", font=big, fill=(255, 255, 255))
    d.text((46 * S, 238 * S), "Shinkansen, Ghibli Park, castles", font=small, fill=(201, 209, 240))
    # the castle keep: a stone base, white tiers under green roofs, and the two golden shachihoko on the top ridge
    stone, white, roof, dark, gold, goldd = (138, 138, 166), (238, 240, 246), (79, 138, 122), (47, 92, 81), (245, 197, 66), (154, 109, 11)
    ox, oy = 540 * S, 250 * S

    def P(x, y):
        return (ox + x * S, oy + y * S)
    d.polygon([P(-88, 0), P(-70, -40), P(70, -40), P(88, 0)], fill=stone)
    for k, (w, h) in enumerate(((120, 26), (96, 22), (72, 20))):
        y = -40 - sum(hh + 10 for _, hh in ((120, 26), (96, 22), (72, 20))[:k])
        d.rectangle(P(-w // 2, y - h) + P(w // 2, y), fill=white)
        for wx in range(-w // 2 + 12, w // 2 - 8, 16):
            d.rectangle(P(wx, y - h // 2 - 3) + P(wx + 6, y - h // 2 + 3), fill=(43, 49, 80))
        d.polygon([P(-w // 2 - 16, y - h + 2), P(-w // 2 + 4, y - h - 12), P(w // 2 - 4, y - h - 12), P(w // 2 + 16, y - h + 2)], fill=roof)
        d.line(P(-w // 2 - 16, y - h + 2) + P(w // 2 + 16, y - h + 2), fill=dark, width=3 * S)
    top = -40 - (26 + 10) - (22 + 10) - 20 - 12
    d.line(P(-30, top) + P(30, top), fill=dark, width=4 * S)
    for sx in (-1, 1):   # the two fish: a head on the ridge, a thick body arching up and out into a forked tail
        hx = sx * 20
        spine = [(0, 0), (3, -8), (7, -15), (9, -22), (8, -28)]   # head to tail, x outward
        wid = [6, 5.5, 4.5, 3.5, 2.5]
        left = [P(hx + sx * (x - w), top - 4 + y) for (x, y), w in zip(spine, wid)]
        right = [P(hx + sx * (x + w), top - 4 + y) for (x, y), w in zip(spine, wid)]
        d.polygon(left + right[::-1], fill=gold, outline=goldd)
        tx, ty = spine[-1]
        d.polygon([P(hx + sx * (tx - 1), top - 4 + ty), P(hx + sx * (tx - 8), top - 4 + ty - 10), P(hx + sx * (tx + 1), top - 4 + ty - 5),
                   P(hx + sx * (tx + 9), top - 4 + ty - 11), P(hx + sx * (tx + 3), top - 4 + ty)], fill=gold, outline=goldd)
        d.ellipse(P(hx - 7, top - 10) + P(hx + 7, top), fill=gold, outline=goldd, width=S)
        d.ellipse(P(hx - sx * 3 - 1, top - 7) + P(hx - sx * 3 + 1, top - 5), fill=(90, 61, 5))
    d.line(P(-110, 4) + P(110, 4), fill=(0, 201, 167), width=5 * S)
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
for _name, _content in (("nagoya-pocket.html", POCKET_HTML), ("nagoya-sw.js", POCKET_SW), ("nagoya-pocket.webmanifest", POCKET_MANIFEST)):
    _p = os.path.join(PUB, _name)
    _old = open(_p, encoding="utf-8").read() if os.path.isfile(_p) else None
    if _old != _content:
        open(_p, "w", encoding="utf-8").write(_content)
        changed.append("%s (%s bytes)" % (_name, len(_content.encode("utf-8"))))
if jp_new != jp:
    open(TEMPLATE, "w", encoding="utf-8").write(jp_new)
    changed.append("japan-travel-packing-guide.html (link added)")
if bl_new != bl:
    open(BLOGLIST, "w", encoding="utf-8").write(bl_new)
    changed.append("blog.html (article card)")
if sm != orig:
    open(SITEMAP, "w", encoding="utf-8").write(sm)
    changed.append("sitemap.xml")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)

