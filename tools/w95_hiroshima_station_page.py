#!/usr/bin/env python3
"""
Changed 1 Dec 2026 (owner): the tours and tickets box, its "Popular" row and its widget script are gone from this page;
in their place the Hiroshima food and sake tours box (tools/arigato_row.py box(), two photo cards, placement arigato-<page>).
w95: new page /blog/hiroshima-station-guide + offline /hiroshima-pocket (30 Nov 2026). The second guide beyond the
Golden Route, next to Miyajima (w94): Hiroshima Station's floors and two sides (the station is being rebuilt), the tram
that runs into the 2nd floor of the new station building since 3 August 2025 and on to the Peace Memorial Park and the
Atomic Bomb Dome, the Shinkansen (times read from JR Central's image timetable, so given as "about"), the JR Pass on
Nozomi and Mizuho, the airport limousine bus, luggage, Wi-Fi, lost property and the Peace Memorial Museum's hours and
reserved entry slots. Built from the Miyajima generator (w94): same template, partner-block helpers, Sources list and
Pocket Guide shell (flex column, .panels, bottom .tabs, .sheet via openInfo, storage prefix "hir" as w44 expects).

Run from the repo root:  python3 tools/w95_hiroshima_station_page.py
Then, as for the other guides: w44, w45, w46, w47, w48, w49, w55, w56, w59 (Travel Essentials card), w64, w65, w66,
w67, w69, w73 (the hub's stations), w75, w76, w83, w93 and w72 (see CLAUDE.md for the order).
30 Nov 2026: its Shinkansen section links the Osaka to Hiroshima article (w96) and the Hakata Station guide (w98); run w96
and w98 after this script.

Facts: ONLY from docs/research/hiroshima-sources.md (JR West, JR Central, the Japan Rail Pass site, Hiroden, Hiroshima
City, the Hiroshima Peace Memorial Museum and Dive! Hiroshima; checked 30 November 2026), plus the Miyajima note for the
platform to Miyajimaguchi and Japan Post Bank's card list, and the station ATM note for Seven Bank's card list. Anything
not in those files is left out, or the page says what to do instead. Not confirmed, so not given: locker sizes and
prices, where the ATMs are, the JR ticket office's and the lost-and-found counter's hours, toilets beyond "on JR's map",
the loop bus's fares and hours, the city bus number to the Peace Park (two official sources disagree), and the side of
the station the luggage service is on. Official prices are facts with their checked date and official link; partner
prices and partner names never appear in our own words (D47).

Partner blocks (no Klook, no car rental, no hotel links): a tours-and-tickets box with a search for Hiroshima
(placement gyg-hiroshima-station, cmp ps-hiroshima-station-gyg) after the museum section, the eSIM tiles copied from
the Japan guide (placement airalo-hiroshima-station), and in the Pocket Guide one tours link after the utility tiles
(D51), labelled "(partner link)".
Added 30 Nov 2026 (owner-approved list): the Shinkansen tickets box copied at build time from the Shin-Osaka guide as
w96 does (same tracked link, placement jw-shinkansen-hiroshima-station) at the end of the Shinkansen section; the
[removed 2 Dec 2026: the transfer partner's own city list has no Hiroshima, so the box could not be used] airport transfer box copied from the Japan guide's pickups-japan block as w53's pickups_block does (placement
pickups-hiroshima-station, LOCAL=['Hiroshima'], no fare line) after the airport bus facts (utility first); and a
"Popular from Hiroshima" row of two tour searches under the tours box (placement gyg-hiroshima-station-picks,
cmp ps-hiroshima-station-1 and -2). The row sits outside the tours box, so it stays when the widget fails to load.
Also 30 Nov 2026: a luggage storage callout with the owner-supplied tracked link for Hiroshima (placement
hiroshima-station-luggage) after the lockers and luggage service facts. The Pocket Guide has none of these.

Hero: no photo. A plain dark title card, as the New Chitose guide (w70). The blog card image
public/images/hiroshima-station-card-680.webp is drawn here with Pillow the same way (dark gradient, title, a tram);
an existing copy is kept. og:image stays og-default.png (CLAUDE.md).
Home-screen icons: public/images/hiroshima-icon-v2-192.png, -512.png, -maskable-512.png and hiroshima-apple-touch-180.png
(a Hiroden tram front on the Pocket Guide card, drawn as SVG and rendered with Playwright on 30 Nov 2026; they must exist
before this runs).

What it does (idempotent):
  1. Builds public/blog/hiroshima-station-guide.html from the site template taken from
     public/blog/japan-travel-packing-guide.html (head, CSS, nav, footer, tracking scripts) plus new body content.
  2. Builds public/hiroshima-pocket.html (offline Pocket Guide), hiroshima-sw.js and hiroshima-pocket.webmanifest
     (cache hiroshima-pocket-v1, network-first; later scripts bump it).
  3. Makes public/images/hiroshima-station-card-680.webp (680x340 title card) for the Travel Essentials card (w59).
  4. Adds one sentence linking to the new page in the Japan guide (marker: hiroshima-station-guide link), right after
     the Miyajima sentence that w94 adds.
  5. Adds the page to public/sitemap.xml (and moves the Japan guide's lastmod forward, never back).
It does NOT touch public/travel-essentials.html (the card comes from w59) or public/blog.html (station guides have no
blog card; they are listed on Travel Essentials and the Japan hub).
Aborts without writing anything if an expected anchor is missing.
"""
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import os, re, sys, json, html
from urllib.parse import quote

ROOT = os.getcwd()
BLOG = os.path.join(ROOT, "public", "blog")
SITEMAP = os.path.join(ROOT, "public", "sitemap.xml")
TEMPLATE = os.path.join(BLOG, "japan-travel-packing-guide.html")
OSAKA_GUIDE = os.path.join(BLOG, "osaka-station-guide.html")   # source of the Shinkansen tickets box (as w96)
SLUG = "hiroshima-station-guide"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-11-30"
READ_MIN = 15   # placeholder only: w69 sets the real read time from the words on the page

TITLE = "Hiroshima Station Guide 2026: Shinkansen, Trams to the Peace Park, Airport Bus & Lockers | PackSmart Blog"
H1 = "Hiroshima Station Guide 2026: Shinkansen, Trams to the Peace Park, the Airport Bus and Lockers"
DESC = ("Hiroshima Station: the tram from the 2nd floor to the Atomic Bomb Dome, Shinkansen times and the JR Pass, "
        "the airport bus, luggage and the Peace Museum.")
KEYWORDS = ("Hiroshima Station, Hiroshima Station tram, Hiroshima Station to Atomic Bomb Dome, Hiroshima Station to Peace Memorial Park, "
            "Hiroden tram fare, Hiroshima Shinkansen, Hiroshima to Osaka Shinkansen, JR Pass Nozomi Hiroshima, Hiroshima Airport limousine bus, "
            "Hiroshima Station lockers, Hiroshima Peace Memorial Museum hours, minamoa")
CARD_IMG = "hiroshima-station-card-680.webp"

# ---- official sources (docs/research/hiroshima-sources.md), checked 30 November 2026
CHECKED = "Checked 30 November 2026."
_HD = "https://www.hiroden.co.jp/"
_PM = "https://hpmmuseum.jp/modules/"
_DV = "https://dive-hiroshima.com/en/information/"
_JP = "https://japanrailpass.net/en/"
SRC = {
    "jrmap": ("https://www.westjr.co.jp/global/en/timetable/pdf/station_hiroshima.pdf", "JR West: Hiroshima Station map (PDF, as of 5 June 2026)"),
    "jrtt": ("https://www.westjr.co.jp/global/en/timetable/", "JR West: station maps"),
    "city25a": ("https://www.city.hiroshima.lg.jp/www/koho/shimintoshiseir070315/shimintoshisei/topics/top01.html", "Hiroshima City: the new station building (Japanese, March 2025)"),
    "city25b": ("https://www.city.hiroshima.lg.jp/www/koho/shimintoshiseir070715/shimintoshisei/topics/top01.html", "Hiroshima City: the tram into the station building (Japanese, July 2025)"),
    "hdrel1": (_HD + "topics/2026/pdf/0328-loopline/0212_release.pdf", "Hiroden: more trams from Hiroshima Station (Japanese, February 2026)"),
    "hdrel2": (_HD + "topics/2026/pdf/0328-loopline/0303_release.pdf", "Hiroden: Hondori stop renamed Peace Memorial Park East (Japanese, March 2026)"),
    "hdmap": (_HD + "en/s-routemap.html", "Hiroden: route map and travel times"),
    "hdsched": (_HD + "en/s-schedules.html", "Hiroden: tram timetables"),
    "hdfare": (_HD + "en/s-fares.html", "Hiroden: tram fares"),
    "hdhow": (_HD + "en/s-howtoride.html", "Hiroden: how to ride"),
    "hdic": (_HD + "topics/2026/0604-mobirydays.html", "Hiroden: IC cards, touch on and off from 1 July 2026 (Japanese)"),
    "hd1day": (_HD + "en/e-1day.html", "Hiroden: 1 Day Streetcar Pass and Streetcar and Ferry Pass"),
    "hdair": (_HD + "bus/airport/hiroshima.html", "Hiroden: Hiroshima Airport limousine bus (Japanese)"),
    "hdairtt": (_HD + "bus/pdf/airport_jikoku_20261025.pdf", "Hiroden: limousine bus timetable from 25 October 2026 (PDF, Japanese)"),
    "hdlost": (_HD + "inquery/lostitem.html", "Hiroden: lost property on trams and buses (Japanese)"),
    "pmtop": ("https://hpmmuseum.jp/?lang=eng", "Hiroshima Peace Memorial Museum: hours, admission and days closed"),
    "pmaccess": (_PM + "info/index.php?action=PageView&page_id=154&lang=eng", "Hiroshima Peace Memorial Museum: access"),
    "pmcrowd": (_PM + "info/index.php?action=PageView&page_id=443&lang=eng", "Hiroshima Peace Memorial Museum: crowds and admission limits"),
    "pmweb": (_PM + "news/index.php?action=PageView&page_id=601&lang=eng", "Hiroshima Peace Memorial Museum: WEB ticket times"),
    "jrc": ("https://global.jr-central.co.jp/en/info/timetable/", "JR Central: Shinkansen timetable (basic timetable from 14 March 2026)"),
    "jrproute": (_JP + "about_jrp/route/", "Japan Rail Pass: where it is valid"),
    "jrpveh": (_JP + "about_jrp/vehicle/", "Japan Rail Pass: trains it covers"),
    "jrpnozomi": (_JP + "use/special-ticket/", "Japan Rail Pass: the NOZOMI MIZUHO ticket"),
    "jrpbag": (_JP + "use/oversized-baggage/", "Japan Rail Pass: big suitcases on the Shinkansen"),
    "jrwkh": ("https://www.westjr.co.jp/travel-information/en/tickets-passes/jrwest-rail-pass/kansai_hiroshima/", "JR West: Kansai-Hiroshima Area Pass"),
    "jrwwifi": ("https://www.westjr.co.jp/travel-information/en/train-usage-guide/wifi/", "JR West: free Wi-Fi"),
    "jrwhelp": ("https://www.westjr.co.jp/global/en/travel_support/", "JR West: travel support and emergency numbers"),
    "divetic": (_DV + "tourist_information_centers/", "Dive! Hiroshima: tourist information centers"),
    "divelug": (_DV + "post-38345/", "Dive! Hiroshima: luggage storage and delivery"),
    "divewifi": (_DV + "wifi/", "Dive! Hiroshima: free Wi-Fi"),
    "diveair": (_DV + "faq-001/", "Dive! Hiroshima: from Hiroshima Airport"),
    "divepark1": (_DV + "faq-004/", "Dive! Hiroshima: FAQ on the Peace Park and the Dome"),
    "divepark2": (_DV + "faq-009/", "Dive! Hiroshima: FAQ on the Peace Park and the Dome (second page)"),
    "divewheel": (_DV + "faq-006/", "Dive! Hiroshima: wheelchairs in the Peace Park"),
    "diveacc": (_DV + "access-miyajima/", "Dive! Hiroshima: how to get to Miyajima"),
    "jpbank": ("https://www.jp-bank.japanpost.jp/en/ias/en_ias_index.html", "Japan Post Bank: ATMs for cards issued abroad"),
    "sevenbank": ("https://www.sevenbank.co.jp/intlcard/index2.html", "Seven Bank: ATMs for cards issued abroad"),
}

def a_src(k, label=None):
    u, n = SRC[k]
    return '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (u, label or n)


def sources(keys, extra=""):
    parts = [a_src(k) for k in keys]
    s = parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]
    return '<p class="ps-note">Sources: %s. %s%s</p>' % (s, CHECKED, (" " + extra) if extra else "")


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


airalo = block("airalo-japan").replace("airalo-japan", "airalo-hiroshima-station")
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
# ---- luggage storage callout (owner-supplied tracked link for Hiroshima, 30 Nov 2026), as the Ueno and Narita guides
BAGS_P = '<p data-ps-placement="%s" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">&#129523; %s <a href="https://radicalstorage.tpo.lu/8qZibGHV" target="_blank" rel="nofollow noopener sponsored" style="color:#00C9A7;text-decoration:underline;">Store your bags in Hiroshima</a> (partner link) %s</p>'


def esc(s):
    return html.escape(s, quote=False)


def ext(k, label):
    """an inline link to an official page (opens in a new tab)"""
    return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (SRC[k][0], label)


FAQ = [
    ("How do I get from Hiroshima Station to the Atomic Bomb Dome?",
     "Take Hiroden tram line 2 (towards Hiroden-miyajima-guchi) or line 6 (towards Eba) from the tram stop on the 2nd floor of the station building, "
     "and get off at Genbaku Dome-mae: about 15 to 20 minutes. The fare is a flat 240 yen for adults and 120 yen for children, paid as you get off; "
     "transit IC cards work. You cannot go inside the Dome: it is seen from outside."),
    ("Where is the tram stop at Hiroshima Station?",
     "Since 3 August 2025 the trams run into the 2nd floor of the new station building, minamoa, on the south (city) side. "
     "The stop is on the same floor as JR's Central gate, so the change between JR and the tram is short."),
    ("How do I get from Hiroshima Station to the Peace Memorial Museum?",
     "Take tram line 1 (towards Hiroshima Port) to Hondori, which also carries the name Peace Memorial Park East since 28 March 2026, or to Fukuro-machi, "
     "then walk west about 400 metres. Lines 2 and 6 to Genbaku Dome-mae work too. The museum says about 25 minutes by tram; a taxi takes about 15 minutes."),
    ("How long is the Shinkansen from Hiroshima to Osaka, Tokyo and Hakata?",
     "On the fastest trains in JR Central's basic timetable: about 1 hour 25 minutes to Shin-Osaka, just under 4 hours to Tokyo and about 1 hour to Hakata. "
     "Times vary by train, so check the official timetable for yours."),
    ("Can I use the Japan Rail Pass on the Nozomi to Hiroshima?",
     "Not on its own. The Japan Rail Pass is not valid on Nozomi or Mizuho trains; take a Hikari, Sakura or Kodama instead. "
     "Or buy an [ONLY WITH JAPAN RAIL PASS] NOZOMI MIZUHO Ticket before you board, one for each ride: Tokyo to Hiroshima 6,500 yen, "
     "Shin-Osaka to Hakata 4,960 yen (Japan Rail Pass site, checked 30 November 2026)."),
    ("What time is the last Shinkansen from Hiroshima?",
     "In JR Central's basic timetable from 14 March 2026: to Tokyo about 20:02, to Kyoto about 21:03, to Shin-Osaka about 22:12 and to Hakata about 22:45. "
     "It is a basic timetable and not every train is listed, so check the timetable for your date."),
    ("How do I get from Hiroshima Station to Hiroshima Airport?",
     "There is no train to the airport. Take the airport limousine bus from stop 5 at the Shinkansen Exit (the north side): about 50 minutes, "
     "1,500 yen one way for an adult (750 yen for a child), first bus 5:55 and last 19:00 from the station. All seats are unreserved."),
    ("What are the Hiroshima Peace Memorial Museum's opening hours?",
     "From 7:30 every day, closing at 18:00 from December to February, 19:00 from March to July and September to November, and 20:00 in August; "
     "last entry 30 minutes before closing. It is closed on 30 and 31 December and in the middle of February (15 to 20 February 2027). "
     "Adults pay 200 yen. The first hour and the last part of the day are for visitors with a WEB ticket only."),
    ("Where are the coin lockers at Hiroshima Station?",
     "JR West's station map marks coin lockers, but not their sizes or prices, and parts of the station are still being rebuilt. "
     "Follow the coin locker signs, or ask at a tourist information office (South Exit 1F, or the Shinkansen Exit concourse 2F, both 9:00 to 17:30). "
     "There is also a luggage service inside the station: 800 yen a piece, 9:00 to 20:00."),
    ("How do I get from Hiroshima Station to Miyajima?",
     "Take a JR Sanyo Line train from platform 1, towards Iwakuni, to Miyajimaguchi (about 28 to 30 minutes), then a 10-minute ferry. "
     "Tram line 2 to Hiroden-miyajima-guchi also works but is slower. Our Hiroshima to Miyajima guide has the ferries, the visitor tax and the last boats."),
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
    "about": {"@type": "TrainStation", "name": "Hiroshima Station"},
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Hiroshima Station Guide", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: trams, Shinkansen, the airport"),
    ("layout", "The station: which floor, which side"),
    ("trams", "Trams to the Peace Park and the Atomic Bomb Dome"),
    ("shinkansen", "The Shinkansen: times, last trains, the JR Pass"),
    ("miyajima", "To Miyajima"),
    ("airport", "Hiroshima Airport: the limousine bus"),
    ("at-the-station", "At the station: information, luggage, cash, Wi-Fi"),
    ("museum", "The Peace Memorial Museum: hours and tickets"),
    ("save-offline", "The Hiroshima Station Pocket Guide"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "layout": "Floors and sides", "trams": "Trams", "shinkansen": "Shinkansen", "miyajima": "Miyajima",
    "airport": "Airport bus", "at-the-station": "At the station", "museum": "Museum", "save-offline": "Pocket Guide", "sources": "Sources",
    "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Tram, train, airport"),
    ("trams", "&#128650;", "Trams", "To the Dome, 240 yen"),
    ("shinkansen", "&#128644;", "Shinkansen", "Times and the JR Pass"),
    ("airport", "&#128652;", "Airport bus", "Stop 5, about 50 min"),
    ("layout", "&#129517;", "Floors and sides", "North or south?"),
    ("at-the-station", "&#129523;", "At the station", "Luggage, cash, Wi-Fi"),
    ("museum", "&#127963;&#65039;", "Peace Museum", "Hours and tickets"),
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
<h2>Quick answer: Hiroshima Station</h2>
<ul>
<li><strong>To the Atomic Bomb Dome and the Peace Park:</strong> tram line 2 or 6 from the tram stop on the <strong>2nd floor</strong> of the station building to <strong>Genbaku Dome-mae</strong>, about 15 to 20 minutes. For the museum, line 1 to <strong>Hondori (Peace Memorial Park East)</strong>.</li>
<li><strong>Tram fare:</strong> a flat 240 yen for adults, 120 yen for children, paid as you get off; transit IC cards work (__HDFARE__, checked 30 Nov 2026).</li>
<li><strong>Shinkansen:</strong> tracks 11 to 14 on the 3rd floor. About 1 hour 25 minutes to Shin-Osaka, just under 4 hours to Tokyo, about 1 hour to Hakata on the fastest trains.</li>
<li><strong>Japan Rail Pass:</strong> not valid on Nozomi or Mizuho on its own. Take a Hikari, Sakura or Kodama, or buy the extra NOZOMI MIZUHO ticket before you board.</li>
<li><strong>Airport:</strong> no train. The limousine bus leaves from <strong>stop 5 at the Shinkansen Exit</strong> (north side): about 50 minutes, 1,500 yen.</li>
<li><strong>Miyajima:</strong> JR Sanyo Line <strong>platform 1</strong>, towards Iwakuni, to Miyajimaguchi, then the ferry.</li>
<li><strong>Lockers:</strong> on JR&rsquo;s map, but sizes and prices are not published. Ask at a tourist information office, or use the luggage service inside the station.</li>
</ul>
</div>""".replace("__HDFARE__", ext("hdfare", "Hiroden fares"))

LAYOUT = """<h2 id="layout">The station: which floor, which side</h2>
<div class="ps-warn"><strong class="h">The station is being rebuilt</strong>
<p>JR West&rsquo;s station map is dated &ldquo;As of June 5 2026&rdquo; and warns: &ldquo;Some parts of the station layout have significantly changed as we are currently undergoing renovations.&rdquo; Several areas are marked &ldquo;Under construction&rdquo;. Hiroshima City expects the south side to be finished in spring 2029. Follow the signs on the day, and check __JRMAP__ before you go.</p></div>
<p>Hiroshima Station has two sides. The <strong>Shinkansen side</strong> is the north side (the Shinkansen Exit, <em>Shinkansen-guchi</em>): the airport bus and the sightseeing loop bus leave from here. The <strong>city side</strong> is the south side, towards the city centre and the Peace Park: the South Exit, the new station building <strong>minamoa</strong> and, since 2025, the tram on the 2nd floor.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Floor</th><th>What is there</th></tr></thead>
<tbody>
<tr><td><strong>3F</strong></td><td>Shinkansen tracks 11 to 14 (for Hakata, and for Shin-Osaka and Tokyo), with waiting rooms</td></tr>
<tr><td><strong>2F</strong></td><td>Shinkansen concourse and Shinkansen ticket gate; the transfer gate between Shinkansen and local lines; the <strong>Central gate</strong>; the minamoa gate (IC cards only); shops; the <strong>Hiroden tram platform</strong></td></tr>
<tr><td><strong>1F</strong></td><td>Local JR tracks 1 to 9 (Sanyo Line towards Iwakuni one way, Okayama the other); the <strong>North gate</strong>; a Shinkansen ticket gate; on the north side the <strong>airport bus</strong>, the regular tour bus and the station rental car office</td></tr>
<tr><td><strong>B1F</strong></td><td>Underground walkways and the <strong>South gate</strong> (IC cards only)</td></tr>
</tbody></table></div>
<ul>
<li><strong>The new station building:</strong> minamoa opened on 24 March 2025, with an east-west passage through the building and decks to the next buildings: the west deck links 2F to Hiroshima JP Building, the east deck runs towards Mazda Stadium (Hiroshima City).</li>
<li><strong>On JR&rsquo;s map:</strong> the JR ticket office (Midori-no-madoguchi), ticket machines, the fare adjustment office, Information, Lost &amp; Found, the baggage room, coin lockers, toilets and wheelchair-accessible toilets, lifts, escalators, AEDs and free Wi-Fi points. The map shows where they are, but no hours, sizes or prices.</li>
<li><strong>Still to come</strong> (Hiroshima City): a 2F square on the south side from spring 2028, and the 1F south bus and taxi plaza in full in spring 2029.</li>
</ul>
""".replace("__JRMAP__", ext("jrmap", "JR West&rsquo;s station map")) + sources(["jrmap", "jrtt", "city25a", "city25b"], "The layout is changing, so follow the signs on the day.")

TRAMS = """<h2 id="trams">Trams to the Peace Park and the Atomic Bomb Dome</h2>
<p>Since <strong>3 August 2025</strong> the Hiroden trams run on a new route over the Ekimae Ohashi bridge straight into the <strong>2nd floor of the station building</strong>. Hiroshima City: &ldquo;JR Hiroshima Station&rsquo;s Central gate and the new stop will be on the same floor, shortening the transfer time between tram and JR.&rdquo; The city says it is the first time in Japan that a tram runs on an elevated track into the 2nd floor of a JR station building, and that the new route is about 4 minutes quicker to the Kamiya-cho and Hatchobori area.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Line</th><th>Goes to</th><th>How often</th><th>For</th></tr></thead>
<tbody>
<tr><td><strong>Line&nbsp;2</strong></td><td>Hiroden-miyajima-guchi, via Kamiya-cho</td><td>About every 10 min</td><td>Genbaku Dome-mae (the Atomic Bomb Dome); also Miyajima, slowly</td></tr>
<tr><td><strong>Line&nbsp;6</strong></td><td>Eba, via Kamiya-cho</td><td>About every 15 min</td><td>Genbaku Dome-mae (the Atomic Bomb Dome)</td></tr>
<tr><td><strong>Line&nbsp;1</strong></td><td>Hiroshima Port, via Kamiya-cho-higashi</td><td>About every 12 min</td><td>Hondori (Peace Memorial Park East) and Fukuro-machi, for the museum</td></tr>
<tr><td><strong>Line&nbsp;5</strong></td><td>Hiroshima Port, via Hijiyama-shita</td><td>About every 12 min</td><td>Not via the city centre</td></tr>
</tbody></table></div>

<h3>To the Atomic Bomb Dome</h3>
<ul>
<li><strong>Line 2 or line 6</strong> to <strong>Genbaku Dome-mae</strong>. Hiroden&rsquo;s travel-time map adds up to about 13 minutes of riding (Hiroshima Sta. to Inari-machi 2 min, to Hatchobori 5, to Kamiya-cho 3, to Genbaku Dome-mae 3) and warns that times change with conditions; Dive! Hiroshima says about 20 minutes. Allow about 15 to 20 minutes.</li>
<li>You cannot go inside the Dome. Dive! Hiroshima: &ldquo;It is not a facility where you can enter, so it will be a tour from the outside.&rdquo;</li>
<li>The Dome is about 2 kilometres from the station in a straight line.</li>
</ul>

<h3>To the Peace Memorial Park and Museum</h3>
<ul>
<li><strong>Line&nbsp;1</strong> (towards Hiroshima Port) to <strong>Hondori</strong> or <strong>Fukuro-machi</strong>, then walk west about 400 metres. Since 28 March 2026 the Hondori stop also carries the name <strong>Peace Memorial Park East</strong> (&ldquo;本通（平和記念公園東）&rdquo;), so visitors find it more easily (__HDREL2__).</li>
<li>Or lines 2 and 6 to Genbaku Dome-mae and walk through the park. The museum gives about 25 minutes by tram.</li>
<li><strong>Taxi:</strong> about 15 minutes (the museum). There is no public parking at the park or the museum, except for visitors with disabilities.</li>
<li><strong>Wheelchairs:</strong> the tourist information centre in the park&rsquo;s Rest House lends wheelchairs for the Dome and the park; no advance booking.</li>
</ul>

<h3>Paying: 240 yen, cash or IC card</h3>
<ul>
<li><strong>Fare:</strong> a flat 240 yen for adults and 120 yen for children (6 to 11), for example Hiroshima Station to Genbaku Dome-mae. Up to three infants travel free with each adult or child (__HDFARE__).</li>
<li><strong>Boarding:</strong> &ldquo;You can board from all doors.&rdquo; Tickets are not sold: pay as you get off. With cash, put the fare in the fare box; it has a change machine.</li>
<li><strong>IC cards:</strong> Kitaca, PASMO, Suica, manaca, TOICA, ICOCA, HAYAKAKEN, nimoca and SUGOCA. Since <strong>1 July 2026</strong>, touch the reader when you board <strong>and</strong> when you get off, until it makes its &ldquo;thank you&rdquo; sound. An adult riding alone can get off through any door. Paying for several people, or a child? Tell the crew: a child&rsquo;s ICOCA is not charged half fare automatically. PiTaPa cannot be used (__HDIC__).</li>
<li><strong>Day passes:</strong> the 1 Day Streetcar Pass (700 yen) and the 1 Day Streetcar and Ferry Pass with the Miyajima ferry (1,000 yen) are sold at the station&rsquo;s transportation information center (__HD1DAY__).</li>
</ul>

<h3>First and last trams</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>From Hiroshima Station</th><th>First</th><th>Last</th></tr></thead>
<tbody>
<tr><td><strong>Line&nbsp;1</strong> to Hiroshima Port</td><td>6:01</td><td>22:01 (22:40 to Hiroden-honsha-mae)</td></tr>
<tr><td><strong>Line&nbsp;2</strong> to Hiroden-miyajima-guchi</td><td>6:44</td><td>22:31 (23:09 to Hiroden-hatsukaichi)</td></tr>
<tr><td><strong>Line&nbsp;5</strong> to Hiroshima Port</td><td>5:56</td><td>22:05 (22:25 to Ujina nichome)</td></tr>
<tr><td><strong>Line&nbsp;6</strong> to Eba</td><td>6:21</td><td>22:33</td></tr>
</tbody></table></div>
<p><strong>Back to the station at night:</strong> the last trams from Kamiya-cho, the stop before Genbaku Dome-mae, are line 2 at 22:49 (Kamiya-cho-nishi) or 22:50 (Kamiya-cho-higashi), line 1 at 22:20 (Kamiya-cho-higashi) and line 6 at 22:13 (Kamiya-cho-nishi) (__HDSCHED__).</p>

<h3>Other ways to the Peace Park</h3>
<ul>
<li><strong>Sightseeing loop bus (Hiroshima Meipuru-pu):</strong> from the Shinkansen Exit to the Heiwa kinen koen (Peace Memorial Park) stop, about 17 minutes. The museum says both the orange and green routes stop there; Dive! Hiroshima names the orange route. We could not read the operator&rsquo;s own page for fares, hours and passes: ask at a tourist information office.</li>
<li><strong>City bus:</strong> the museum names Hiroshima Bus No. 24 from the South Exit; Dive! Hiroshima names No. 25. The two official sources disagree, so ask at the tourist information office (South Exit 1F) before you get on.</li>
</ul>
""" + sources(["hdmap", "hdsched", "hdfare", "hdhow", "hdic", "hd1day", "hdrel1", "hdrel2", "city25b", "pmaccess", "divepark1", "divepark2", "divewheel"], "Times change, so check the operator.")
TRAMS = (TRAMS.replace("__HDFARE__", ext("hdfare", "Hiroden fares")).replace("__HDIC__", ext("hdic", "Hiroden, Japanese"))
         .replace("__HD1DAY__", ext("hd1day", "Hiroden")).replace("__HDSCHED__", ext("hdsched", "Hiroden timetable"))
         .replace("__HDREL2__", ext("hdrel2", "Hiroden, Japanese")))

SHINKANSEN = """<h2 id="shinkansen">The Shinkansen: times, last trains, the JR Pass</h2>
<p>The Shinkansen leaves from <strong>tracks 11 to 14 on the 3rd floor</strong>; the Shinkansen concourse and ticket gate are on 2F. The times below were read from JR Central&rsquo;s timetable, which is published as images: they are <strong>approximate</strong>. JR Central calls it &ldquo;a basic timetable and not all trains are listed&rdquo;, and extra trains run on busy days. Check __JRC__ for your train.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>From Hiroshima to</th><th>Fastest, about</th><th>First train, about</th><th>Last train, about</th></tr></thead>
<tbody>
<tr><td><strong>Shin-Osaka</strong></td><td>1 h 25 min</td><td>6:00 (Nozomi, at Shin-Osaka about 7:28)</td><td>22:12 (Mizuho, at Shin-Osaka about 23:37)</td></tr>
<tr><td><strong>Kyoto</strong></td><td>About 1 h 45 min</td><td>6:00 (Nozomi, at Kyoto about 7:45)</td><td>21:03 (Nozomi, at Kyoto about 22:46)</td></tr>
<tr><td><strong>Tokyo</strong></td><td>About 3 h 50 min</td><td>6:00 (Nozomi, at Tokyo about 9:57)</td><td>20:02 (Nozomi, at Tokyo about 23:45)</td></tr>
<tr><td><strong>Hakata</strong></td><td>About 1 h</td><td>6:05 (Kodama, at Hakata about 7:33)</td><td>22:45 (Nozomi, at Hakata about 23:51)</td></tr>
</tbody></table></div>
<ul>
<li><strong>Last trains into Hiroshima:</strong> the last Nozomi from Tokyo leaves about 20:00 and reaches Hiroshima about 23:54 (Shin-Osaka about 22:29).</li>
<li><strong>Busy periods:</strong> &ldquo;All seats on Nozomi trains on the Tokaido and Sanyo Shinkansen are reserved seats during the major peak periods&rdquo; (JR Central).</li>
<li><strong>Coming from Osaka?</strong> Our <a href="/blog/osaka-to-hiroshima">Osaka to Hiroshima guide</a> compares the trains, the passes and the last trains back, and plans a day trip with Miyajima.</li>
<li><strong>Going on to Kyushu?</strong> Our <a href="/blog/hakata-station-guide">Hakata Station guide</a> has Fukuoka Airport, the subway, the Shinkansen to Kumamoto and Kagoshima, lockers and the yatai rules.</li>
</ul>

<h3>The Japan Rail Pass on Nozomi and Mizuho</h3>
<ul>
<li>The Japan Rail Pass is <strong>not valid on any seat of Nozomi or Mizuho</strong> trains on the Tokaido, Sanyo and Kyushu Shinkansen. Take a <strong>Hikari, Sakura or Kodama</strong> instead.</li>
<li><strong>Or buy the extra ticket:</strong> with a valid pass, an [ONLY WITH JAPAN RAIL PASS] NOZOMI MIZUHO Ticket lets you ride a Nozomi or Mizuho, one ticket per ride, valid for one day. Tokyo to Hiroshima 6,500 yen, Shin-Osaka to Hakata 4,960 yen, tax included (__JRPNOZOMI__, checked 30 Nov 2026).</li>
<li><strong>Where and when:</strong> from one month before the day you travel until the day itself, at reserved-seat ticket machines at JR stations, JR ticket offices (Midori-no-madoguchi), Travel Centers and some travel agencies. Seats are limited: the ticket can sell out even when the train has empty seats.</li>
<li><strong>JR West&rsquo;s Kansai-Hiroshima Area Pass</strong> (5 days, 17,000 yen adult, 8,500 yen child, prices &ldquo;as of August 1, 2024&rdquo; on JR West&rsquo;s page) covers reserved seats on the Sanyo Shinkansen between Shin-Osaka and Hiroshima, but not Hiroshima to Hakata or the Tokaido Shinkansen to Tokyo. Its page does not say which train types are included, so check with JR West before you plan on a Nozomi. Book seats before you board; you need a passport issued by a foreign government and &ldquo;Temporary Visitor&rdquo; status.</li>
</ul>

<h3>Big suitcases</h3>
<p>On the Tokaido, Sanyo and Kyushu Shinkansen, baggage with total dimensions of 160 to 250 cm needs an <strong>advance reservation for your seat and the baggage area</strong> (__JRPBAG__).</p>
""" + sources(["jrc", "jrproute", "jrpveh", "jrpnozomi", "jrpbag", "jrwkh", "jrmap"], "Times were read from timetable images: check the official timetable for your train.")
SHINKANSEN = (SHINKANSEN.replace("__JRC__", ext("jrc", "JR Central&rsquo;s timetable")).replace("__JRPNOZOMI__", ext("jrpnozomi", "Japan Rail Pass site"))
              .replace("__JRPBAG__", ext("jrpbag", "Japan Rail Pass site")))

MIYAJIMA = """<h2 id="miyajima">To Miyajima</h2>
<p>For Miyajima and the floating torii, take a <strong>JR Sanyo Line train from platform 1</strong>, towards Iwakuni, to <strong>Miyajimaguchi</strong> (about 28 to 30 minutes), then a 10-minute ferry. Tram line 2 goes to Hiroden-miyajima-guchi too, more slowly. The ferries, the 100-yen visitor tax, the tide windows and the last boats back are in our <a href="/blog/hiroshima-to-miyajima">Hiroshima to Miyajima guide</a>, and on the island the <a href="/miyajima-pocket?src=art_hiroshima">Miyajima Pocket Guide</a> works offline.</p>
""" + sources(["diveacc", "hdsched"])

AIRPORT = """<h2 id="airport">Hiroshima Airport: the limousine bus</h2>
<p>There is no railway to Hiroshima Airport. The airport limousine bus runs between the <strong>Shinkansen Exit</strong> (north side) and the airport via the Hiroshima East interchange, run jointly by five bus companies.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th></th><th>Station to airport</th><th>Airport to station</th></tr></thead>
<tbody>
<tr><td><strong>Where</strong></td><td>Stop 5, Shinkansen Exit</td><td>Set down at the Shinkansen Exit</td></tr>
<tr><td><strong>Time</strong></td><td>About 50 min</td><td>About 50 min</td></tr>
<tr><td><strong>First bus</strong></td><td>5:55 (at the airport 6:45)</td><td>7:20 (at the station 8:10)</td></tr>
<tr><td><strong>Last bus</strong></td><td>19:00 (at the airport 19:50)</td><td>21:55 (at the station 22:45)</td></tr>
<tr><td><strong>How often</strong></td><td>About every 10 to 20 min</td><td>About every 10 to 20 min</td></tr>
</tbody></table></div>
<ul>
<li><strong>Fares</strong> (fare table from 1 February 2025): one way 1,500 yen adult, 750 yen child, valid on the day; round trip 2,620 yen adult, 1,310 yen child, valid 7 days (__HDAIR__, checked 30 Nov 2026). Some older pages still show 1,370 yen.</li>
<li><strong>Paying:</strong> with cash, buy a ticket at the ticket machine. Transit IC cards and credit cards: tell the driver when you board. Contactless cards: touch the separate reader on the fare box when you board (one way only); travelling as a group or with children, tell the driver first. PiTaPa cannot be used. Smartphone tickets: MOBIRY TRAVEL.</li>
<li><strong>Seats:</strong> all unreserved; you cannot book a seat. Free Wi-Fi on board.</li>
<li><strong>Delays:</strong> buses may be suspended if the expressway closes or traffic is very heavy, and departures from the airport can change with flight arrivals. Leave time to spare for your flight.</li>
<li><strong>Wheelchair users:</strong> buses with a lift run 5 return trips a day; book by phone from one month before until 17:45 the day before: Hiroden bus telephone centre <a href="tel:+81822071073">082-207-1073</a> (9:00 to 17:45).</li>
<li><strong>Service status and lost property:</strong> Hiroden call centre <a href="tel:+81570550700">0570-550700</a>.</li>
<li><strong>By train instead:</strong> Dive! Hiroshima gives about 1 hour with a change: a bus or taxi from the airport to JR Shiraichi Station (about 15 minutes), then about 45 minutes by JR to Hiroshima.</li>
</ul>
""" + sources(["hdair", "hdairtt", "diveair", "jrmap"], "Times change, so check the timetable.")
AIRPORT = AIRPORT.replace("__HDAIR__", ext("hdair", "Hiroden, Japanese"))

STATION = """<h2 id="at-the-station">At the station: information, luggage, cash, Wi-Fi</h2>

<h3>Tourist information</h3>
<ul>
<li><strong>South Exit (city side), 1F:</strong> Hiroshima City Tourist Information Center, at the General Information Counter next to the ticket reservation office. 9:00 to 17:30, English always (Chinese and Korean sometimes), tel. <a href="tel:+81822611877">082-261-1877</a>. This address was written before the station was rebuilt: if you cannot find it, ask station staff.</li>
<li><strong>Shinkansen Exit (north side), concourse 2F:</strong> a second centre, 9:00 to 17:30, same languages. No phone number is listed.</li>
<li><strong>In the Peace Park:</strong> the Rest House centre (tel. 082-247-6738), 8:30 to 17:00 from October to March, 9:30 to 18:00 from April to September and 9:30 to 19:00 from 1 to 15 August.</li>
</ul>

<h3>Luggage: lockers, storage and delivery</h3>
<ul>
<li><strong>Coin lockers:</strong> JR West&rsquo;s station map marks them, but gives no sizes, prices or payment, and the layout is changing. Follow the coin locker signs (コインロッカー), or ask at a tourist information office.</li>
<li><strong>Luggage service inside the station (Crosta Hiroshima):</strong> 800 yen a piece, the same for any size except large; 1,000 yen for a large piece (the three sides add up to 140 cm or more, or one side is 69 cm or more). Open 9:00 to 20:00, every day. Pay with cash or a transit IC card. Tel. <a href="tel:+819028674941">090-2867-4941</a>. Dive! Hiroshima does not say where in the station it is, so ask at a tourist information office.</li>
<li><strong>Delivery to your hotel:</strong> the same service delivers to 65 hotels in Hiroshima city, 1,500 yen a piece, if you hand it in by 14:00 for the same day.</li>
</ul>
__BAGS__

<h3>Cash and cards</h3>
<ul>
<li><strong>Not confirmed:</strong> we could not find an official list of the cash machines inside or next to Hiroshima Station. Ask at a tourist information office.</li>
<li><strong>Machines that take cards from abroad:</strong> Seven Bank ATMs (at 7-Eleven stores and many other places, including major stations) take Visa, Mastercard, UnionPay, American Express, JCB, Discover and Diners Club cards, though Seven Bank says some cards with these marks may not be accepted; Japan Post Bank ATMs take Visa, PLUS, Mastercard, Maestro, Cirrus, JCB, China UnionPay and Discover (some foreign cards pay 220 yen a withdrawal).</li>
<li><strong>Without cash:</strong> the trams and the airport bus take transit IC cards; the airport bus also takes credit cards; the luggage service takes IC cards.</li>
</ul>

<h3>Wi-Fi and getting online</h3>
<ul>
<li><strong>JR-WEST Free Wi-Fi:</strong> JR&rsquo;s map shows free Wi-Fi points on the concourses; it works where you see its sign.</li>
<li><strong>HIROSHIMA FREE Wi-Fi</strong> (Hiroshima City): free, 30 minutes a session, as many sessions a day as you like; register with an email address or a social media login.</li>
<li><strong>eSIM:</strong> set it up on your phone before the trip and switch it on when you need it. It needs an eSIM-ready, unlocked phone.</li>
</ul>
"""
STATION = STATION.replace("__BAGS__", BAGS_P % ("hiroshima-station-luggage", "No locker free, or a bag too big for one?", "and explore hands-free."))
STATION2 = """
<h3>Lost something?</h3>
<ul>
<li><strong>In the station or on a JR train:</strong> JR&rsquo;s map shows a Lost &amp; Found counter, but we could not read its hours or phone number. Ask at a JR ticket gate or the Lost &amp; Found counter.</li>
<li><strong>On a tram or a Hiroden bus:</strong> call <a href="tel:+81570550700">0570-550700</a> (6:30 to 21:00, every day). Hiroden asks you to wait about 1 to 4 hours, while the item is registered. Items are kept 1 to 7 days, then go to the police. Show your number: calls from withheld numbers are refused.</li>
</ul>

<h3>Help in English</h3>
<ul>
<li><strong>Emergency:</strong> 119 for an ambulance or fire, 110 for the police.</li>
<li><strong>Japan Visitor Hotline:</strong> <a href="tel:+815038162787">050-3816-2787</a>, listed on JR West&rsquo;s travel support page.</li>
<li><strong>Toilets, lifts and the JR ticket office:</strong> all on JR&rsquo;s station map, but their hours were not confirmed. Follow the signs, or ask station staff.</li>
</ul>
""" + sources(["divetic", "divelug", "jrmap", "jrwwifi", "divewifi", "sevenbank", "jpbank", "hdlost", "jrwhelp"], "Hours change, so check on the day.")

MUSEUM = """<h2 id="museum">The Peace Memorial Museum: hours and tickets</h2>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Months</th><th>Open</th><th>WEB ticket only</th><th>Ticket counter</th></tr></thead>
<tbody>
<tr><td><strong>December to February</strong></td><td>7:30 to 18:00</td><td>7:30 to 8:30 and 16:30 to 18:00</td><td>8:30 to 16:30</td></tr>
<tr><td><strong>March to July, September to November</strong></td><td>7:30 to 19:00</td><td>7:30 to 8:30 and 17:30 to 19:00</td><td>8:30 to 17:30</td></tr>
<tr><td><strong>August</strong></td><td>7:30 to 20:00 (to 21:00 on 5 and 6 August)</td><td>7:30 to 8:30 and 18:30 to 20:00</td><td>8:30 to 18:30</td></tr>
</tbody></table></div>
<ul>
<li><strong>Last entry</strong> is 30 minutes before closing.</li>
<li><strong>Closed:</strong> 30 and 31 December, and in the middle of February; the next closure, to change the exhibition, is 15 to 20 February 2027.</li>
<li><strong>Admission:</strong> adults 200 yen (groups of 30 or more 160 yen), high school students 100 yen, junior high school students and younger free (__PMTOP__, checked 30 Nov 2026).</li>
<li><strong>WEB tickets:</strong> in the early and late slots only visitors with a WEB ticket can enter, and WEB tickets can sell out. Buy them on the museum&rsquo;s own site.</li>
<li><strong>Crowds:</strong> the museum may limit entry when it is busy, so you may have to wait even with a WEB ticket. Its &ldquo;State of Congestion&rdquo; page has live camera views of the entrance.</li>
<li><strong>Planning the visit?</strong> Our <a href="/blog/hiroshima-peace-park">Peace Memorial Park guide</a> has the memorials, a walking order, the audio guide, lockers and the free guided walks.</li>
<li><strong>Short on time?</strong> The museum offers a visitor guide to see the main building in about 30 minutes (PDF on its top page).</li>
<li>Address: 1-2 Nakajima-cho, Naka-ku, Hiroshima. Tel. <a href="tel:+81822414004">082-241-4004</a>.</li>
</ul>
""" + sources(["pmtop", "pmweb", "pmcrowd", "pmaccess"], "Hours change, so check the museum.")
MUSEUM = MUSEUM.replace("__PMTOP__", ext("pmtop", "the museum"))

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Hiroshima Station Pocket Guide: no app, works offline</h3>
<p>Which side of the station, the tram to the Dome and the Peace Park, the Shinkansen and the JR Pass, the airport bus, luggage, cash, Wi-Fi and Japanese phrases for station staff, on one page that works with no signal. Add the Hiroshima Station Pocket Guide to your home screen first. Then open it from the icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/hiroshima-pocket?src=art_hiroshima" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Open the Hiroshima Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>"""

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 30 November 2026 against JR West, JR Central, the Japan Rail Pass site, Hiroden, Hiroshima City, the Hiroshima Peace Memorial Museum, Dive! Hiroshima, Japan Post Bank and Seven Bank. The station is being rebuilt, so the layout can change. Where an official page did not tell us something (locker sizes and prices, where the ATMs are, the JR ticket office&rsquo;s and lost-and-found counter&rsquo;s hours, the loop bus&rsquo;s fares, which city bus to take) we say so and tell you who to ask, instead of guessing. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>30 Nov 2026:</strong> first version: the station&rsquo;s floors and sides, the tram to the Peace Park and the Dome, the Shinkansen and the JR Pass, Miyajima, the airport bus, help at the station and the Peace Memorial Museum.</li>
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
    + _card("Hiroshima to Miyajima 2026", "Platform 1 to Miyajimaguchi, the two ferries, the visitor tax, the floating torii and the last boats back.", "/blog/hiroshima-to-miyajima", "Island Guide")
    + _card("Shin-Osaka and Osaka Station Guide 2026", "Going on by Shinkansen? Shin-Osaka and Osaka/Umeda, platforms, lockers and the trains to Kyoto and the airport.", "/blog/osaka-station-guide", "Station Guide")
    + _card("Japan Travel and Packing Guide 2026", "What to pack, rail passes, etiquette and a budget breakdown for a first trip to Japan.", "/blog/japan-travel-packing-guide", "Destination Guide")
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
<div id="psPocketBar" role="region" aria-label="Hiroshima Station Pocket Guide">
<div class="t"><b>Get the Hiroshima Station Pocket Guide</b><span>No app, no sign-up. Works offline in the station.</span></div>
<a class="go" href="/hiroshima-pocket?src=bar">Get it</a>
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

# ---- GetYourGuide box: tours and tickets for a search on Hiroshima (partner D7IXONS, its own cmp so clicks can be told apart).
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

GYG_Q = "hiroshima"
GYG_CMP = "ps-hiroshima-station-gyg"
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-hiroshima-station").replace("__HEAD__", "Tours and tickets in Hiroshima")
           .replace("__BLURB__", "Popular tours and tickets in Hiroshima, as listed by our partner. Check what is included, and the meeting point, before you book.")
           .replace("__MORE__", "See more tours and tickets in Hiroshima")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", "Hiroshima").replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (owner-approved list, 30 Nov 2026). Our own words, no partner name;
#      outside the box, so the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-hiroshima-station-picks"
GYG_PICKS = [("Hiroshima Peace Park guided tours", "hiroshima peace memorial park tour"),
             ("Miyajima day trips from Hiroshima", "miyajima day trip from hiroshima")]
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">Sightseeing tours</strong> (partner link): %s</p>') % (
    GYG_PICKS_PID, " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-hiroshima-station-%d" % (quote(q), GYG_PARTNER, n)), lab)
        for n, (lab, q) in enumerate(GYG_PICKS, 1)))

# ---- the Shinkansen tickets box, as on the Shin-Osaka guide (same tracked link and wording as w96; its own placement id)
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
for _o, _n in (('data-ps-placement="jw-shinkansen-osaka"', 'data-ps-placement="jw-shinkansen-hiroshima-station"'),
               (_RN % "Shin-Osaka Station", _RN % "Hiroshima Station"),
               (_RN % "Tokyo" + _RN % "Hiroshima", _RN % "Shin-Osaka" + _RN % "Tokyo"),
               ('Shinkansen to Tokyo, Nagoya, Hiroshima and Hakata leave from Shin-Osaka Station. ',
                'Shinkansen to Shin-Osaka, Kyoto, Tokyo and Hakata leave from Hiroshima Station&rsquo;s tracks on the 3rd floor. ')):
    if _jb.count(_o) != 1:
        die("Shinkansen tickets box: text not found once: %r" % _o[:80])
    _jb = _jb.replace(_o, _n)
if "Going on by bullet train?" not in _jb:
    die("Shinkansen tickets box: heading not found")
JB_BOX = _jb.strip()

# ---- airport transfer box: the Japan guide's pickups-japan block, as w53's pickups_block (no fare line, own LOCAL list)
def pickups_block(pid, heading, local):
    b = block("pickups-japan").replace("pickups-japan", pid)
    old = "var LOCAL=['Tokyo','Osaka','Sapporo']"
    if b.count(old) != 1:
        die("pickups LOCAL list not found")
    b = b.replace(old, "var LOCAL=[%s]" % ",".join("'%s'" % c for c in local), 1)
    m = re.search(r'<p data-ps-anchor="pickups"[^>]*>Typical fares[^<]*</p>\n?', b)
    if not m:
        die("pickups fare line not found")
    b = b.replace(m.group(0), "")
    for need in ("tpwdg.com/content?", "campaign_id=627&promo_id=8951", "powered_by=false"):
        if need not in b:
            die("pickups widget script changed in the Japan guide: " + need)
    k = b.find("</style>")
    if k < 0:
        die("pickups style close not found")
    k += len("</style>")
    h3 = ('\n    <h3 style="margin:0 0 16px 0;color:#0f0f23;font-size:1.3rem;line-height:1.3;">' + heading + "</h3>")
    return b[:k] + h3 + b[k:]


# the private transfer box (owner, 2 Dec 2026): the first transfer partner does not serve Hiroshima, so the second one's
# search widget (the owner's code, Sub ID hiroshima-station-guide; "to" set to Hiroshima, not "Your hotel", so the search
# lands on the route the owner checked: Hiroshima Airport (HIJ) to Hiroshima, about 1 h 20 min) in the same frame as the
# other Japan pages' transfer boxes (tools/transfer_box.py).
from transfer_box import transfer_box
TRANSFER_LINE = transfer_box("kiwitaxi-hiroshima-station", "Your Driver at Hiroshima Airport, to Your Hiroshima Hotel",
    "https://tpwdg.com/content?currency=USD&amp;trs=508747&amp;shmarker=711400.hiroshima-station-guide&amp;language=en&amp;from=Hiroshima%20airport"
    "&amp;to=Hiroshima&amp;theme=4&amp;powered_by=false&amp;campaign_id=1&amp;promo_id=1486")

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
    '<p>Hiroshima Station is the city&rsquo;s Shinkansen stop, on the line between Shin-Osaka and Hakata, and the start of the trams to the Peace Memorial Park. '
    'It is also in the middle of a rebuild: since August 2025 the trams run straight into the 2nd floor of the new station building. '
    'This guide puts the official facts in one place: which floor and which side, the tram to the Atomic Bomb Dome, the Shinkansen and the Japan Rail Pass, '
    'the airport bus, luggage, cash and Wi-Fi, and the Peace Memorial Museum&rsquo;s hours.</p>',
    toc_html,
    QUICK,
    LAYOUT,
    TRAMS,
    SHINKANSEN,
    JB_BOX,
    MIYAJIMA,
    AIRPORT,
    TRANSFER_LINE,
    STATION,
    airalo,
    STATION2,
    MUSEUM,
    __import__('arigato_row').box('arigato-hiroshima-station'),
    GYG_PICKS_ROW,   # sightseeing the food tour partner does not sell (owner, 1 Dec 2026)   # the Hiroshima food and sake tours box, in place of the tours and tickets box (owner, 1 Dec 2026)
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Planning more of Japan?</strong> Our <a href="/blog/japan-travel-packing-guide">Japan travel and packing guide</a> covers what to pack, rail passes, etiquette and a budget breakdown. '
    'Heading on by Shinkansen? See our <a href="/blog/osaka-station-guide">Shin-Osaka and Osaka Station guide</a> and <a href="/blog/kyoto-station-guide">Kyoto Station guide</a>.\n</div>',
    "<!-- FIRST-HAND NOTES: add notes and photos from a visit to Hiroshima Station here -->",
    share,
    faq_html(),
    CTA,
    ABOUT,
    RELATED,
    POCKET_BAR,
])
# one Sources list before the FAQ instead of a note under each section (as w71).
_src_links = []
def _gather(m):
    body = m.group(1)
    for a in re.findall(r'<a [^>]*>.*?</a>', body):
        if a not in _src_links:
            _src_links.append(a)
    rest = body.split(CHECKED, 1)[1].strip() if CHECKED in body else ""
    return '<p class="ps-note">%s</p>' % rest if rest else ""
BODY = re.sub(r'<p class="ps-note">Sources: (.*?)</p>\n?', _gather, BODY, flags=re.S)
if "Sources: " in BODY or len(_src_links) < 30:
    die("source notes not gathered (%d links)" % len(_src_links))
SOURCES = ('<h2 id="sources">Sources</h2>\n<p>Every fact on this page comes from the official sites below, '
           'checked on 30 November 2026. Timetables change and the station is being rebuilt, so check on the day.</p>\n'
           + '<details class="ps-srcbox"><summary>Show all %d official pages</summary>\n<ul class="ps-sources">\n' % len(_src_links)
           + "".join("<li>%s</li>\n" % a for a in _src_links) + "</ul></details>")
_faq = BODY.index('<h2 id="faq">')
BODY = BODY[:_faq] + SOURCES + "\n\n" + BODY[_faq:]
# hero button: a quiet way into the Pocket Guide from the top of the article (as w71)
HERO_CTA = ('        <div style="margin:48px 0 0;text-align:center;">'
            '<a href="/hiroshima-pocket?src=hero" onclick="try{window.gtag&&gtag(\'event\',\'pocket_prompt\',{event_category:\'engagement\',action:\'open_hero\',page_path:location.pathname});}catch(e){}" '
            'style="display:inline-flex;align-items:center;gap:12px;background:#00C9A7;color:#0f0f23;text-align:left;padding:12px 14px 12px 20px;width:340px;max-width:100%;box-sizing:border-box;border-radius:12px;text-decoration:none;min-height:44px;box-shadow:0 6px 18px rgba(0,0,0,.28);line-height:1.2;">'
            '<span style="flex:1;min-width:0;text-align:left;">'
            '<span style="display:block;font-weight:700;font-size:0.8rem;opacity:0.8;">Save to your phone</span>'
            '<span style="display:block;font-weight:800;font-size:1.05rem;margin-top:2px;">Hiroshima Station Pocket Guide</span>'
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
    # (no tours and tickets widget here since 1 Dec 2026: the Hiroshima tours box needs no script)
    ld(ld_faq),
    "</head>",
    "<body>",
    "\n".join(t[NAV0:NAV1 + 1]),
    "",
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, 30 Nov 2026)
    __import__("hero_scene").scene("tram"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Station Guide • Japan · Published 30 Nov 2026 · __READ__ min read</div>',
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


for _bad in ("Sapporo", "sapporo-pocket", "Odori", "spr", "Great Torii of Itsukushima Shrine at high tide", "Getting back", "visitor-tax"):
    if re.search(r"\b%s\b" % re.escape(_bad), re.sub(r"<script[^>]*>.*?</script>", "", page, flags=re.S)):
        die("leftover Sapporo or Miyajima text in the Hiroshima Station article: %r" % _bad)

# every partner link on the page sends the referrer and is labelled sponsored (w72 checks this too)
for _a in re.findall(r'<a [^>]*href="https?://(?:www\.)?(?:japan-bullettrain\.com|getyourguide\.com|[a-z.]*airalo|airalo\.tpx\.li|[a-z.]*tpx\.li|[a-z.]*tpo\.lu)[^"]*"[^>]*>', page):
    _rel = re.search(r'rel="([^"]*)"', _a)
    if not _rel or not {"nofollow", "noopener", "sponsored"} <= set(_rel.group(1).split()) or "noreferrer" in _rel.group(1):
        die("partner link without rel=\"nofollow noopener sponsored\": %s" % _a[:160])
for _pid in ("jw-shinkansen-hiroshima-station", "kiwitaxi-hiroshima-station", "arigato-hiroshima-station", "gyg-hiroshima-station-picks",
             "airalo-hiroshima-station", "hiroshima-station-luggage"):
    if len(re.findall(r'(?<!\[)data-ps-placement="%s"' % re.escape(_pid), page)) != 1:   # not the box's own querySelector
        die("placement %s not on the page exactly once" % _pid)
if "pickups-hiroshima-station" in page or "Typical fares" in page:
    die("the airport transfer box is back: the partner does not serve Hiroshima (owner, 2 Dec 2026)")

# ---- Hiroshima Station Pocket Guide: standalone page + service worker + manifest (works offline once visited)
POCKET_PATH = "/hiroshima-pocket"
THEME = "#0b5d57"   # tram green, one colour per guide
GUIDE_ID = "hiroshima"
AIRPORT_CODE = "HIROSHIMA"
GA_ID = "G-0C4Z7VVGPE"
AUTO_INSTALL_SHEET = True   # False = never auto-open the install sheet on first visit (the quiet strip stays)
SPONSOR = None              # one labelled slot under the Find tab. Example:
# SPONSOR = {"id": "acme", "brand": "Acme Hotels", "line": "Rooms near the station", "cta": "See offer", "url": "https://example.com/hiroshima"}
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
    if(/^tel:/i.test(h)){ var d=h.replace(/^tel:/i,'').replace(/[^0-9+]/g,''); var nm={'119':'fire_ambulance','110':'police','+81822611877':'tourist_office','+81570550700':'hiroden','+819028674941':'luggage','+81822414004':'museum','+815038162787':'visitor_hotline','+81822071073':'bus_wheelchair'}; pgTrack('pg_call',{dest:nm[d]||d,where:whereNow()}); return; }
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
.top{flex:none;background:linear-gradient(135deg,#1a1a3e 0%,#0f0f23 55%,#0b5d57 140%);color:#fff;padding:calc(10px + env(safe-area-inset-top)) 16px 12px;display:flex;justify-content:space-between;align-items:center;gap:10px;border-bottom:3px solid #00C9A7}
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
.fcol.jr h3{color:#0b5d57}.fcol.mk h3{color:#1a1a3e}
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

# ---- Find tab: what you need in the station, per side (T1 = the Shinkansen side, north; T2 = the city side, south).
#      Where an official page did not tell us, the answer says what to do instead of guessing.
_ASK_TIO = "Ask at a tourist information office: South Exit 1F (tel. 082-261-1877) or the Shinkansen Exit concourse 2F, both 9:00 to 17:30."
_LOCK = ("JR West's station map marks coin lockers, but gives no sizes, prices or payment, and the layout is changing while the station is rebuilt. "
         "Follow the coin locker signs (コインロッカー). Lockers full? Use the luggage service in the station (the Luggage tile). ")
_LUG = ("Luggage service inside JR Hiroshima Station (Crosta Hiroshima): 800 yen a piece; large pieces (the three sides add up to 140 cm or more, or one side 69 cm or more) 1,000 yen. "
        "9:00 to 20:00, every day. Cash or transit IC card. Delivery to 65 hotels in Hiroshima city: 1,500 yen a piece, hand it in by 14:00 for the same day. "
        "Tel. 090-2867-4941. Where in the station it is was not given, so ask at a tourist information office: South Exit 1F or the Shinkansen Exit concourse 2F.")
_CASH = ("Which cash machines are inside or next to the station is not confirmed on the official pages. " + _ASK_TIO + " "
         "Seven Bank ATMs (at 7-Eleven stores and many other places) and Japan Post Bank ATMs take Visa, Mastercard, JCB, UnionPay and Discover cards from abroad "
         "(some foreign cards pay a 220-yen fee at Japan Post Bank). Without cash: the trams and the airport bus take transit IC cards, and the airport bus also takes credit cards.")
_WIFI = ("JR-WEST Free Wi-Fi works where you see its sign; JR's map shows points on the concourses. "
         "HIROSHIMA FREE Wi-Fi (the city's): free, 30 minutes a session, as many sessions as you like; register with an email address or a social media login. "
         "The airport bus has free Wi-Fi on board.")
_LOST = ("In the station or on a JR train: JR's map shows a Lost & Found counter, but its hours and phone were not confirmed. Ask at a JR ticket gate. "
         "On a tram or a Hiroden bus: call 0570-550700 (6:30 to 21:00) about 1 to 4 hours later, and show your number (withheld numbers are refused).")
_TICKETS = ("JR ticket office (Midori-no-madoguchi) and ticket machines: on JR's station map, but the office's hours were not confirmed; ask station staff. "
            "Reserved seats, and the NOZOMI MIZUHO ticket for Japan Rail Pass holders: at the ticket office or a reserved-seat ticket machine. "
            "Tram day passes (700 yen; 1,000 yen with the Miyajima ferry): at the station's transportation information center.")
_TOILET = ("JR's station map marks toilets and wheelchair-accessible toilets, lifts and escalators, but the layout is changing during the rebuilding. "
           "Follow the signs (トイレ), or ask station staff.")
_UNWELL = ("Emergency, free, 24 hours, anywhere in Japan: 119 for an ambulance or fire, 110 for the police (Help tab). "
           "Help in English: the Japan Visitor Hotline, 050-3816-2787. Station staff can help you call.")
FINDER_DATA = {
    "terms": [["T1", "Shinkansen side (north)"], ["T2", "City side (south)"]],
    "items": [
        ["info", "Tourist information", {
            "T1": "Hiroshima City Tourist Information Center, Shinkansen Exit, concourse 2F: 9:00 to 17:30, English always (Chinese and Korean sometimes). "
                  "No phone is listed; the South Exit centre answers on 082-261-1877.",
            "T2": "Hiroshima City Tourist Information Center, South Exit, 1F, at the General Information Counter next to the ticket reservation office: 9:00 to 17:30, "
                  "English always, tel. 082-261-1877. This address was written before the station was rebuilt: if you cannot find it, ask station staff, "
                  "or use the second centre on the Shinkansen Exit concourse, 2F.",
        }],
        ["tram", "The tram stop", {
            "T1": "The tram stop is on the city side: on the 2nd floor of the new station building, minamoa, on the same floor as JR's Central gate. "
                  "Go up to 2F and follow the signs for the trams. Lines 2 and 6 go to Genbaku Dome-mae, the Atomic Bomb Dome.",
            "T2": "On the 2nd floor of minamoa, the new station building, on the same floor as JR's Central gate (since 3 August 2025). "
                  "Lines 2 and 6 go to Genbaku Dome-mae, the Atomic Bomb Dome; line 1 to Hondori (Peace Memorial Park East). 240 yen, pay as you get off.",
        }],
        ["airport", "Airport bus", {
            "T1": "Airport limousine bus: stop 5 at the Shinkansen Exit, 1F. About 50 minutes, 1,500 yen one way (child 750 yen). First 5:55, last 19:00. All seats unreserved.",
            "T2": "The airport bus leaves from the other side: stop 5 at the Shinkansen Exit (north side, 1F). Follow the signs for the Shinkansen Exit (新幹線口). "
                  "About 50 minutes, 1,500 yen one way. Last bus 19:00.",
        }],
        ["lockers", "Coin lockers", {"T1": _LOCK + _ASK_TIO, "T2": _LOCK + _ASK_TIO}],
        ["luggage", "Luggage service", {"T1": _LUG, "T2": _LUG}],
        ["money", "Cash and ATMs", {"T1": _CASH, "T2": _CASH}],
        ["wifi", "Wi-Fi", {"T1": _WIFI, "T2": _WIFI}],
        ["tickets", "JR tickets", {"T1": _TICKETS, "T2": _TICKETS}],
        ["lost", "Lost something", {"T1": _LOST, "T2": _LOST}],
        ["toilet", "Toilets and lifts", {"T1": _TOILET, "T2": _TOILET}],
        ["unwell", "Feeling unwell", {"T1": _UNWELL, "T2": _UNWELL}],
    ],
}

POCKET_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Hiroshima Station Pocket Guide | PackSmart</title>
<meta name="description" content="A simple Hiroshima Station helper that works offline: which side of the station, the tram to the Peace Park and the Atomic Bomb Dome, the Shinkansen and the JR Pass, the airport bus, luggage, cash and Wi-Fi. By PackSmart.">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="__GUIDE_URL__">
<meta name="theme-color" content="#1a1a3e">
<link rel="manifest" href="/hiroshima-pocket.webmanifest">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/images/hiroshima-apple-touch-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Hiroshima">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<script>__PG_BOOT__</script>
<style>__CSS__</style>
</head>
<body>
<header class="top">
<div><strong>Hiroshima Station Pocket Guide</strong><span class="by">by PackSmart &middot; 30 Nov 2026</span></div>
<div class="status" id="status" role="status">Checking...</div>
</header>
<button type="button" class="inst-strip" id="instStrip" hidden><span class="ico" aria-hidden="true">&#128242;</span><span><b>Add this to your home screen</b><br>so it works with no internet</span><span class="go">How</span></button>
<div class="panels" id="panels">
<section class="panel" id="p-find" role="tabpanel" aria-labelledby="t-find">
<button type="button" class="conn slim" id="domeBtn"><span class="ic" aria-hidden="true">&#128650;</span><span class="tx"><b>To the Peace Park and the Dome</b><small>The tram from 2F, 240 yen</small></span><span class="go" aria-hidden="true">&rsaquo;</span></button>
<p class="seg-h">Which side of the station are you on?</p>
<div class="seg" id="seg"></div>
<p class="seg-h" style="margin-top:14px">What do you need? <span class="small">Tap one.</span></p>
<div class="pager" id="pager"><div class="track" id="track"><div class="tiles pane" id="tiles"></div><div class="tiles pane off" id="tiles2" aria-hidden="true"></div></div></div>
<p class="hint">Not sure? Ask at a tourist information office: South Exit 1F or the Shinkansen Exit concourse 2F.</p>
<p class="offer" id="foodOffer">Food and sake tours (partner link): <a href="__AR_FOOD__" target="_blank" rel="nofollow noopener sponsored">evening food tour</a> &middot; <a href="__AR_SAKE__" target="_blank" rel="nofollow noopener sponsored">Saijo sake tour</a></p>
<p class="offer" id="toursOffer">Tours and tickets (partner link): <a href="__GYG_POCKET__" target="_blank" rel="nofollow noopener sponsored">see what is on</a></p>
<div id="sponsor" hidden></div>
<noscript><p class="card">This guide needs JavaScript. Please turn it on, or ask at a tourist information office in the station.</p></noscript>
</section>
<section class="panel" id="p-trams" role="tabpanel" aria-labelledby="t-trams" hidden>
<div class="heroline"><span class="big2">240&nbsp;yen</span><span><b>Any tram, any distance (child 120 yen).</b><br>Board on 2F of the station building. Pay as you get off; IC cards work.</span></div>
<ul class="lastl">
<li class="hot"><span class="tm">2 &middot; 6</span><span class="wh"><b>Genbaku Dome-mae: the Atomic Bomb Dome</b>Line 2 (about every 10 min) or line 6 (about every 15 min). About 15 to 20 min</span></li>
<li><span class="tm">1</span><span class="wh"><b>Hondori (Peace Memorial Park East)</b>Or Fukuro-machi, then walk west about 400 m to the Peace Park and the museum</span></li>
<li><span class="tm">2</span><span class="wh"><b>Hiroden-miyajima-guchi</b>For the Miyajima ferry. Slow: the JR train is quicker (Trains tab)</span></li>
<li><span class="tm">5</span><span class="wh"><b>Hiroshima Port, via Hijiyama-shita</b>Not via the city centre</span></li>
</ul>
<div class="tiles" id="tramTiles"></div>
<p class="hint">Times change. On IC cards, touch on <b>and</b> off.</p>
</section>
<section class="panel" id="p-trains" role="tabpanel" aria-labelledby="t-trains" hidden>
<div class="heroline"><span class="big2">3F</span><span><b>Shinkansen: tracks 11 to 14.</b><br>Shinkansen concourse and gates on 2F. Local JR lines: tracks 1 to 9 on 1F.</span></div>
<ul class="lastl">
<li><span class="tm">1 h 25</span><span class="wh"><b>Shin-Osaka</b>About 1 h 25 min on the fastest trains</span></li>
<li><span class="tm">3 h 50</span><span class="wh"><b>Tokyo</b>About 3 h 50 min to 4 h on a Nozomi</span></li>
<li><span class="tm">1 h</span><span class="wh"><b>Hakata</b>About 1 h on the fastest trains</span></li>
<li class="hot"><span class="tm">P1</span><span class="wh"><b>Miyajimaguchi: platform 1</b>JR Sanyo Line towards Iwakuni, about 28 to 30 min, then the ferry</span></li>
</ul>
<p class="small" style="text-align:center;margin:0 0 6px">Approximate: read from JR Central&rsquo;s basic timetable (from 14 Mar 2026), which does not list every train.</p>
<div class="tiles" id="trainTiles"></div>
<p class="hint">Check the departure boards and the official timetable for your train.</p>
</section>
<section class="panel" id="p-airport" role="tabpanel" aria-labelledby="t-airport" hidden>
<div class="heroline"><span class="big2">50&nbsp;min</span><span><b>Limousine bus to Hiroshima Airport.</b><br>Stop 5, Shinkansen Exit (north side, 1F). 1,500 yen one way.</span></div>
<ul class="lastl">
<li><span class="tm">5:55</span><span class="wh"><b>First bus from the station</b>At the airport about 6:45</span></li>
<li class="hot"><span class="tm">19:00</span><span class="wh"><b>Last bus from the station</b>At the airport about 19:50</span></li>
<li><span class="tm">7:20</span><span class="wh"><b>First bus from the airport</b>At the station about 8:10</span></li>
<li><span class="tm">21:55</span><span class="wh"><b>Last bus from the airport</b>At the station about 22:45</span></li>
</ul>
<p class="small" style="text-align:center;margin:0 0 6px">Timetable from 25 Oct 2026, about every 10 to 20 min. There is no train to the airport.</p>
<div class="tiles" id="airTiles"></div>
<p class="hint">Leave time to spare: the bus can be held up by traffic.</p>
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
<a class="num hot" href="tel:+815038162787"><span class="ni" aria-hidden="true">&#128222;</span><span class="nt"><b>Japan Visitor Hotline</b><span>050-3816-2787</span><small>Help in English, for visitors to Japan</small></span></a>
<p class="sec-h">At the station</p>
<a class="num air" href="tel:+81822611877"><span class="ni" aria-hidden="true">&#8505;&#65039;</span><span class="nt"><b>Tourist information, South Exit</b><span>082-261-1877</span><small>9:00 to 17:30. English spoken</small></span></a>
<a class="num air" href="tel:+81570550700"><span class="ni" aria-hidden="true">&#128230;</span><span class="nt"><b>Hiroden: trams, airport bus, lost property</b><span>0570-550700</span><small>Lost property 6:30 to 21:00. Japanese line</small></span></a>
<a class="num air" href="tel:+819028674941"><span class="ni" aria-hidden="true">&#129523;</span><span class="nt"><b>Luggage service in the station</b><span>090-2867-4941</span><small>9:00 to 20:00</small></span></a>
<a class="num air" href="tel:+81822414004"><span class="ni" aria-hidden="true">&#127963;&#65039;</span><span class="nt"><b>Peace Memorial Museum</b><span>082-241-4004</span><small>From 7:30</small></span></a>
</div>
<div class="tiles hnav" id="hnav2"></div>
</div>
</div></div>
<div class="quiet"><div class="card slim" id="shareCard" hidden><div class="row"><div><h2>Helping someone travel?</h2><p>Send them this guide for offline use.</p></div><button type="button" class="big" id="shareBtn">Send it</button></div></div>
<div class="card slim install" id="install"><div class="row"><div><h2>Keep this on your phone</h2><p>Add it to your home screen. Works offline.</p><p class="small" id="instDesk">Open this page on your phone, then add it to your home screen.</p></div><div id="instHow" hidden><button type="button" class="big" id="instBtn">Show me</button></div></div></div>
<p class="small">Details come from JR West, JR Central, the Japan Rail Pass site, Hiroden, Hiroshima City, the Hiroshima Peace Memorial Museum and Dive! Hiroshima, checked 30 November 2026. The station is being rebuilt and timetables change. If you cannot find something, ask at a tourist information office (South Exit 1F or the Shinkansen Exit concourse 2F). Found something out of date? <a href="/contact">Tell us</a> (needs internet). We count anonymous taps to improve this guide: no name, no account. <a href="/privacy-policy">Privacy</a> &middot; <a href="#" id="pgOpt">Turn off counting</a>. The full guide is at <a href="__GUIDE_URL__">packsmartapp.com</a> (needs internet).</p></div>
</section>
</div>
<nav class="tabs" role="tablist" aria-label="Sections">
<button type="button" role="tab" id="t-find" data-tab="find" aria-selected="true"><span aria-hidden="true">&#128269;</span>Find</button>
<button type="button" role="tab" id="t-trams" data-tab="trams" aria-selected="false"><span aria-hidden="true">&#128650;</span>Trams</button>
<button type="button" role="tab" id="t-trains" data-tab="trains" aria-selected="false"><span aria-hidden="true">&#128644;</span>Trains</button>
<button type="button" role="tab" id="t-airport" data-tab="airport" aria-selected="false"><span aria-hidden="true">&#128652;</span>Airport</button>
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
  var ICON={info:'\\u2139\\uFE0F',tram:'\\uD83D\\uDE8A',airport:'\\uD83D\\uDE8C',lockers:'\\uD83D\\uDCE6',luggage:'\\uD83E\\uDDF3',money:'\\uD83D\\uDCB4',wifi:'\\uD83D\\uDCF6',tickets:'\\uD83C\\uDFAB',lost:'\\uD83D\\uDCF1',toilet:'\\uD83D\\uDEBB',unwell:'\\uD83C\\uDFE5'};
  var SHORT={info:'Tourist information',tram:'The tram stop',airport:'Airport bus',lockers:'Coin lockers',luggage:'Luggage service',money:'Cash and ATMs',wifi:'Wi-Fi',tickets:'JR tickets',lost:'Lost something',toilet:'Toilets and lifts',unwell:'Feeling unwell'};
  var term='ALL', lastTile=null;
  try{ var s=localStorage.getItem('hirTerm'); if(s&&/^(ALL|T1|T2)$/.test(s)) term=s; }catch(e){}
  function $(id){return document.getElementById(id);}
  /* side selector */
  var seg=$('seg');
  function segBtn(id,html,cls){
    var b=document.createElement('button'); b.type='button'; b.setAttribute('data-t',id); if(cls) b.className=cls;
    b.innerHTML=html; b.addEventListener('click',function(){ term=id; try{localStorage.setItem('hirTerm',id);}catch(e){} paintSeg(); }); return b;
  }
  var CAP={T1:['North','Shinkansen side'],T2:['South','City side']};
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
  var LIST=['info','tram','airport','lockers','luggage','money','wifi','tickets','lost','toilet','unwell'].map(function(id){ return item(id); });
  LIST.forEach(function(it,n){
    var b=document.createElement('button'); b.type='button'; b.className='tile c'+(n%3); b.setAttribute('data-id',it[0]);
    var ic=document.createElement('span'); ic.className='ic'; ic.setAttribute('aria-hidden','true'); ic.textContent=ICON[it[0]]||'\\u2022';
    var tx=document.createElement('span'); tx.className='tx'; tx.textContent=SHORT[it[0]]||it[1];
    b.appendChild(ic); b.appendChild(tx);
    b.addEventListener('click',function(){ openSheet(it,b); });
    (n<MAIN?tiles:tiles2).appendChild(b);
    if(n===MAIN-1){ tiles.appendChild(pill('pgnext','\\u2192','More','Lost property, toilets, feeling unwell',function(){ slideTo(1); })); }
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
  var NONE='We did not find this on the official pages. Ask station staff, or a tourist information office: South Exit 1F or the Shinkansen Exit concourse 2F.';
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
  /* Trams tab */
  function domeHTML(){
    return '<p class="n2">Tram <b>line 2</b> (towards Hiroden-miyajima-guchi) or <b>line 6</b> (towards Eba) to <b>Genbaku Dome-mae</b>: about 15 to 20 min. 240 yen.</p>'
      +'<ul class="pl"><li><b>Where:</b> the tram stop on <b>2F</b> of minamoa, the new station building, on the same floor as JR&rsquo;s Central gate.</li>'
      +'<li><b>Peace Memorial Park and Museum:</b> line 1 (towards Hiroshima Port) to <b>Hondori (Peace Memorial Park East)</b> or Fukuro-machi, then walk west about 400 m. Or walk through the park from Genbaku Dome-mae.</li>'
      +'<li>You cannot go inside the Dome: it is seen from outside.</li>'
      +'<li><b>Taxi:</b> about 15 min to the museum. No public parking at the park.</li>'
      +'<li><b>Wheelchairs:</b> the tourist information centre in the park&rsquo;s Rest House lends them for the Dome and the park. No booking.</li></ul>'
      +src('Hiroden, the Peace Memorial Museum and Dive! Hiroshima')+more('#trams');
  }
  function fareHTML(){
    return '<p class="n2"><b>240 yen</b> for adults, <b>120 yen</b> for children 6 to 11, any distance. Up to three infants free with each adult or child.</p>'
      +'<ul class="pl"><li>Board by any door. Tickets are not sold: <b>pay as you get off</b>. Cash goes in the fare box, which has a change machine.</li>'
      +'<li><b>IC cards:</b> Kitaca, PASMO, Suica, manaca, TOICA, ICOCA, HAYAKAKEN, nimoca, SUGOCA. Since 1 July 2026: touch the reader when you get on <b>and</b> when you get off, until the &ldquo;thank you&rdquo; sound.</li>'
      +'<li>Paying for several people, or a child? Tell the crew. PiTaPa cannot be used.</li></ul>'
      +src('Hiroden')+more('#trams');
  }
  function dayHTML(){
    return '<ul class="pl"><li><b>1 Day Streetcar Pass:</b> 700 yen (child 350 yen), all tram lines.</li>'
      +'<li><b>1 Day Streetcar and Ferry Pass:</b> 1,000 yen (child 550 yen), trams plus the Matsudai ferry to Miyajima, visitor tax included. Not the JR ferry.</li>'
      +'<li>Sold at the station&rsquo;s transportation information center, on the trams and at major hotels.</li>'
      +'<li>Three rides at 240 yen already cost more than the 700-yen pass.</li></ul>'
      +src('Hiroden')+more('#trams');
  }
  function tramLastHTML(){
    return '<p class="n2">From Hiroshima Station, first to last:</p>'
      +'<ul class="pl"><li><b>Line 1</b> to Hiroshima Port: 6:01 to 22:01 (22:40 to Hiroden-honsha-mae).</li>'
      +'<li><b>Line 2</b> to Hiroden-miyajima-guchi: 6:44 to 22:31 (23:09 to Hiroden-hatsukaichi).</li>'
      +'<li><b>Line 5</b> to Hiroshima Port: 5:56 to 22:05.</li>'
      +'<li><b>Line 6</b> to Eba: 6:21 to 22:33.</li></ul>'
      +'<p class="n2"><b>Back to the station</b>, last from Kamiya-cho (the stop before Genbaku Dome-mae): line 2 at 22:49 or 22:50, line 1 at 22:20, line 6 at 22:13.</p>'
      +src('Hiroden')+more('#trams');
  }
  function otherHTML(){
    return '<ul class="pl"><li><b>Sightseeing loop bus (Meipuru-pu):</b> from the Shinkansen Exit to the Peace Memorial Park stop (Heiwa kinen koen), about 17 min. Fares and hours were not confirmed: ask at a tourist information office.</li>'
      +'<li><b>City bus:</b> the museum names Hiroshima Bus No. 24 from the South Exit, Dive! Hiroshima names No. 25. Ask at the tourist information office, South Exit 1F, before you get on.</li>'
      +'<li><b>Taxi:</b> about 15 min to the museum.</li></ul>'
      +src('the Peace Memorial Museum and Dive! Hiroshima')+more('#trams');
  }
  function museumHTML(){
    return '<p class="n2">Hiroshima Peace Memorial Museum. Opens <b>7:30</b>; closes 18:00 (Dec to Feb), 19:00 (Mar to Jul, Sep to Nov), 20:00 (Aug). Last entry 30 min before closing.</p>'
      +'<ul class="pl"><li><b>WEB ticket only:</b> 7:30 to 8:30, and the last part of the day (Dec to Feb from 16:30, Mar to Jul and Sep to Nov from 17:30, Aug from 18:30). WEB tickets can sell out.</li>'
      +'<li><b>Ticket counter</b> the rest of the day. Adults 200 yen, high school 100 yen, younger free.</li>'
      +'<li><b>Closed</b> 30 and 31 Dec, and 15 to 20 Feb 2027.</li>'
      +'<li>Entry may be held back when it is crowded, even with a WEB ticket.</li>'
      +'<li>Tel. <a href="tel:+81822414004">082-241-4004</a>.</li></ul>'
      +'<p class="sm">WEB ticket times are on the museum&rsquo;s own site.</p>'
      +src('the Hiroshima Peace Memorial Museum')+more('#museum');
  }
  /* Trains tab */
  function shinHTML(){
    return '<p class="n2">Shinkansen from Hiroshima, first and last, <b>about</b>:</p>'
      +'<ul class="pl"><li><b>To Shin-Osaka and Tokyo:</b> first 6:00 (Nozomi; Shin-Osaka about 7:28, Tokyo about 9:57). Last to Tokyo 20:02, to Kyoto 21:03, to Shin-Osaka 22:12.</li>'
      +'<li><b>To Hakata:</b> first 6:05 (Kodama, about 7:33), first Mizuho 7:26. Last 22:45 (about 23:51).</li>'
      +'<li><b>Into Hiroshima:</b> the last Nozomi from Tokyo leaves about 20:00 and arrives about 23:54.</li>'
      +'<li>Read from JR Central&rsquo;s basic timetable, which does not list every train. Check before you rely on a time.</li></ul>'
      +src('JR Central')+more('#shinkansen');
  }
  function jrpHTML(){
    return '<p class="n2">The Japan Rail Pass is <b>not valid on Nozomi or Mizuho</b>. Take a <b>Hikari, Sakura or Kodama</b>.</p>'
      +'<ul class="pl"><li><b>Or buy the extra ticket</b> before you board: [ONLY WITH JAPAN RAIL PASS] NOZOMI MIZUHO Ticket, one per ride, valid one day. Tokyo to Hiroshima 6,500 yen; Shin-Osaka to Hakata 4,960 yen.</li>'
      +'<li><b>25 Dec 2026 to 5 Jan 2027, and 9 to 11 Jan 2027:</b> every seat on every Nozomi is reserved. Book a seat before you board (JR Central and JR West, checked 1 December 2026).</li>'
      +'<li>Sold from one month before, at reserved-seat ticket machines and JR ticket offices. It can sell out.</li>'
      +'<li><b>Kansai-Hiroshima Area Pass</b> (JR West): reserved seats Shin-Osaka to Hiroshima only, not to Hakata or Tokyo. Which train types it covers is not stated: ask JR West.</li></ul>'
      +src('the Japan Rail Pass site and JR West')+more('#shinkansen');
  }
  function bagHTML(){
    return '<p class="n2">Suitcase with total dimensions of <b>160 to 250 cm</b>? On the Tokaido, Sanyo and Kyushu Shinkansen you must <b>reserve your seat and the baggage area</b> in advance.</p>'
      +'<ul class="pl"><li>Or send it ahead: the luggage service in the station delivers to 65 hotels in Hiroshima city (1,500 yen a piece, by 14:00 for the same day).</li></ul>'
      +src('the Japan Rail Pass site and Dive! Hiroshima')+more('#shinkansen');
  }
  function floorsHTML(){
    return '<ul class="pl"><li><b>3F:</b> Shinkansen tracks 11 to 14.</li>'
      +'<li><b>2F:</b> Shinkansen concourse and gate, the transfer gate, the Central gate, the minamoa gate (IC cards only), the tram platform.</li>'
      +'<li><b>1F:</b> local JR tracks 1 to 9, the North gate; on the north side the airport bus and the tour bus.</li>'
      +'<li><b>B1F:</b> underground walkways, the South gate (IC cards only).</li>'
      +'<li>The station is being rebuilt: JR&rsquo;s map (as of 5 June 2026) warns the layout has changed a lot. Follow the signs.</li></ul>'
      +src('JR West')+more('#layout');
  }
  function miyaHTML(){
    return '<p class="n2"><b>JR Sanyo Line, platform 1</b>, a train towards Iwakuni, to <b>Miyajimaguchi</b>: about 28 to 30 min. Then a 10-minute ferry.</p>'
      +'<ul class="pl"><li>Slower but simple: tram line 2 from 2F to Hiroden-miyajima-guchi.</li>'
      +'<li>The ferries, the visitor tax, the tide and the last boats: the Miyajima Pocket Guide.</li></ul>'
      +'<p><a class="tidebtn" href="/miyajima-pocket?src=pk_hiroshima" data-xg="miyajima" data-via="trains">Open the Miyajima Pocket Guide</a></p>'
      +src('Dive! Hiroshima and Hiroden');
  }
  /* Airport tab */
  function airFareHTML(){
    return '<p class="n2">One way <b>1,500 yen</b> (child 750 yen), valid on the day. Round trip 2,620 yen (child 1,310 yen), valid 7 days.</p>'
      +'<ul class="pl"><li><b>Cash:</b> buy a ticket at the ticket machine.</li>'
      +'<li><b>IC card or credit card:</b> tell the driver when you board.</li>'
      +'<li><b>Contactless card:</b> touch the separate reader on the fare box when you board. Group or children? Tell the driver first.</li>'
      +'<li>PiTaPa cannot be used. Phone tickets: MOBIRY TRAVEL.</li></ul>'
      +src('Hiroden')+more('#airport');
  }
  function airStopHTML(){
    return '<ul class="pl"><li><b>To the airport:</b> stop 5 at the <b>Shinkansen Exit</b> (north side, 1F).</li>'
      +'<li><b>From the airport:</b> the bus sets down at the Shinkansen Exit too.</li>'
      +'<li>On the city side? Follow the signs for the Shinkansen Exit (新幹線口).</li>'
      +'<li>All seats unreserved; no seat bookings. Free Wi-Fi on board.</li></ul>'
      +src('Hiroden and JR West')+more('#airport');
  }
  function airDelayHTML(){
    return '<ul class="pl"><li>Buses may be suspended if the expressway is closed or traffic is very heavy.</li>'
      +'<li>Departures from the airport can change with flight arrivals.</li>'
      +'<li>Service status: Hiroden call centre <a href="tel:+81570550700">0570-550700</a>.</li></ul>'
      +src('Hiroden')+more('#airport');
  }
  function airWheelHTML(){
    return '<p class="n2">Buses with a wheelchair lift: <b>5 return trips a day</b> between the station and the airport.</p>'
      +'<ul class="pl"><li>Book by phone from one month before until 17:45 the day before: <a href="tel:+81822071073">082-207-1073</a> (9:00 to 17:45, every day).</li></ul>'
      +src('Hiroden')+more('#airport');
  }
  function airTrainHTML(){
    return '<p class="n2">No railway goes to the airport. With a change, about 1 hour:</p>'
      +'<ul class="pl"><li>Airport to JR Shiraichi Station: about 15 min.</li>'
      +'<li>Shiraichi to Hiroshima by JR: about 45 min.</li></ul>'
      +src('Dive! Hiroshima')+more('#airport');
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
  addTiles('tramTiles',[['\\uD83D\\uDD4A\\uFE0F','Peace Park and Dome',domeHTML],['\\uD83D\\uDCB4','Fare and IC cards',fareHTML],['\\uD83C\\uDFAB','Day passes',dayHTML],['\\uD83C\\uDF19','First and last trams',tramLastHTML],['\\uD83D\\uDE8C','Loop bus, city bus, taxi',otherHTML],['\\uD83C\\uDFDB\\uFE0F','Peace Museum',museumHTML]]);
  addTiles('trainTiles',[['\\u23F0','First and last trains',shinHTML],['\\uD83C\\uDFAB','Japan Rail Pass',jrpHTML],['\\uD83E\\uDDF3','Big suitcases',bagHTML],['\\uD83E\\uDDED','Floors and gates',floorsHTML],['\\u26E9\\uFE0F','To Miyajima',miyaHTML]]);
  addTiles('airTiles',[['\\uD83D\\uDCB4','Fare and paying',airFareHTML],['\\uD83D\\uDE8C','Where the bus stops',airStopHTML],['\\u26A0\\uFE0F','Delays and flights',airDelayHTML],['\\u267F','Wheelchair lift buses',airWheelHTML],['\\uD83D\\uDE86','By train instead',airTrainHTML]]);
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
  var h=(location.hash||'').replace('#',''); go(/^(find|trams|trains|airport|help)$/.test(h)?h:'find');
  $('domeBtn').addEventListener('click',function(){ try{ pgTrack('pg_tile',{tab:'find',item:'dome_shortcut'}); }catch(e){} openInfo('\\uD83D\\uDE8A','To the Peace Park and the Dome',domeHTML(),$('domeBtn')); });
  /* offline status and install */
  var st=$('status'), saved=false;
  function paint(){
    if(!navigator.onLine){ st.className='status off'; st.textContent=saved?'Offline: saved copy':'Offline'; }
    else if(saved){ st.className='status saved'; st.textContent='Saved for offline use'; }
    else { st.className='status'; st.textContent='Online'; }
  }
  window.addEventListener('online',paint); window.addEventListener('offline',paint); paint();
  if('serviceWorker' in navigator){
    navigator.serviceWorker.register('/hiroshima-sw.js',{scope:'/hiroshima-pocket',updateViaCache:'none'})
      .then(function(){ return navigator.serviceWorker.ready; })
      .then(function(){ return caches.has('hiroshima-pocket-v1'); })
      .then(function(ok){ saved=!!ok; if(!saved){ setTimeout(function(){ caches.has('hiroshima-pocket-v1').then(function(k){ saved=!!k; paint(); }); },2500);} paint(); })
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
  function needed(){ return mobile&&!standalone&&flag('hirInstalled')!=='1'; }
  function refresh(){
    var n=needed(); strip.hidden=!n;
    $('instHow').hidden=!n; $('instDesk').hidden=mobile;
    if(standalone||flag('hirInstalled')==='1'){ $('install').hidden=true; }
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
  function markInstalled(){ flag('hirInstalled','1'); refresh(); }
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
    ['go','\U0001F68A','Tram stop','路面電車の乗り場はどこですか？','Romen densha no noriba wa doko desu ka?','Where is the tram stop?'],
    ['go','\U0001F3DB️','Genbaku Dome-mae?','これは原爆ドーム前に行きますか？','Kore wa Genbaku Doomu-mae ni ikimasu ka?','Does this go to Genbaku Dome-mae (the Atomic Bomb Dome)?'],
    ['go','⛩️','Miyajimaguchi?','これは宮島口に行きますか？','Kore wa Miyajimaguchi ni ikimasu ka?','Does this go to Miyajimaguchi?'],
    ['go','\U0001F3D9️','Hiroshima Station?','これは広島駅に行きますか？','Kore wa Hiroshima-eki ni ikimasu ka?','Does this go to Hiroshima Station?'],
    ['go','\U0001F54A️','Peace Park?','平和記念公園へはどう行けばいいですか？','Heiwa Kinen Kouen e wa dou ikeba ii desu ka?','How do I get to the Peace Memorial Park?'],
    ['go','\U0001F4DE','Call a taxi','タクシーを呼んでください。','Takushii o yonde kudasai.','Please call a taxi.'],
    ['go','\U0001F4CD','Take me here','この住所までお願いします。','Kono juusho made onegai shimasu.','Please take me to this address. Show the address on your phone.'],
    ['stn','\U0001F684','Shinkansen?','新幹線の乗り場はどこですか？','Shinkansen no noriba wa doko desu ka?','Where is the Shinkansen platform?'],
    ['stn','\U0001F3AB','JR Pass OK?','ジャパン・レール・パスは使えますか？','Japan Reeru Pasu wa tsukaemasu ka?','Can I use the Japan Rail Pass?'],
    ['stn','\U0001F4BA','Reserve a seat','指定席をお願いします。','Shiteiseki o onegai shimasu.','A reserved seat, please.'],
    ['stn','\U0001F9F3','Big suitcase','大きなスーツケースがあります。','Ooki na suutsukeesu ga arimasu.','I have a big suitcase.'],
    ['stn','✈️','Airport bus','空港行きのバスはどこですか？','Kuukou iki no basu wa doko desu ka?','Where is the bus to the airport?'],
    ['stn','\U0001F6AA','Shinkansen Exit','新幹線口はどこですか？','Shinkansen-guchi wa doko desu ka?','Where is the Shinkansen Exit?'],
    ['stn','\U0001F6AA','South Exit','南口はどこですか？','Minami-guchi wa doko desu ka?','Where is the South Exit?'],
    ['stn','ℹ️','Tourist information','観光案内所はどこですか？','Kankou annaijo wa doko desu ka?','Where is the tourist information office?'],
    ['stn','\U0001F9F3','Coin lockers','コインロッカーはどこですか？','Koin rokkaa wa doko desu ka?','Where are the coin lockers?'],
    ['stn','\U0001F3E7','ATM','近くにATMはありますか？','Chikaku ni eetiiemu wa arimasu ka?','Is there an ATM near here?'],
    ['stn','\U0001F54A️','Peace Park','平和記念公園へはどう行けばいいですか？','Heiwa Kinen Kouen e wa dou ikeba ii desu ka?','How do I get to the Peace Memorial Park?'],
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
  var askCat='basics'; try{ var sc=localStorage.getItem('hirAskCat'); if(sc&&ASKC.some(function(c){return c[0]===sc;})) askCat=sc; }catch(e){}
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
    b.addEventListener('click',function(){ askCat=c[0]; try{localStorage.setItem('hirAskCat',c[0]);}catch(e){} paintAsk(); });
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
    $('shareBtn').addEventListener('click',function(){ try{ navigator.share({title:'Hiroshima Station Pocket Guide',url:location.origin+location.pathname+'?src=share'}); }catch(e){} });
  }
  window.addEventListener('beforeinstallprompt',function(e){ e.preventDefault(); dp=e; });
  window.addEventListener('appinstalled',function(){ pgTrack('pg_installed',{via:'browser'}); markInstalled(); if(!inst.hidden) closeSheet(); });
  /*__PG_HOOKS__*/
  refresh();
  if(needed()&&!flag('hirIntro')&&AUTO_INSTALL_SHEET){ flag('hirIntro','1'); setTimeout(function(){ if(sheet.hidden&&inst.hidden){ instVia='auto'; openInst(); } },700); }
})();
</script>
</body>
</html>
"""
_GYG_POCKET = "https://www.getyourguide.com/s/?q=hiroshima&partner_id=%s&cmp=ps-hiroshima-pocket" % GYG_PARTNER
POCKET_HTML = (POCKET_HTML.replace("__CSS__", POCKET_CSS).replace("__FINDER_JSON__", json.dumps(FINDER_DATA, ensure_ascii=False)).replace("__KLP_JSON__", json.dumps({k: v for k, v in KLK.items() if v}))
               .replace("__PG_BOOT__", PG_BOOT).replace("/*__PG_HOOKS__*/", PG_HOOKS).replace("__GUIDE_URL__", URL)
               .replace("__GYG_POCKET__", html.escape(_GYG_POCKET))
               .replace("__AR_FOOD__", html.escape(__import__("arigato_row").url("best-of-hiroshima-tour", "pk-hiroshima")))
               .replace("__AR_SAKE__", html.escape(__import__("arigato_row").url("hiroshima-sake-town-day", "pk-hiroshima"))))
if re.search(r"\b(India|Indian|INR|Rs\.?|rupee|lakh|Aadhaar|UPI|VFS|BLS)\b|₹", re.sub(r"<script[^>]*>.*?</script>", "", POCKET_HTML, flags=re.S)):
    die("neutral-rule violation in the pocket guide")
for _bad in ("sapporo", "Sapporo", "myjTerm", "myjInstalled", "myjIntro", "myjAskCat", "miyajima-sw", "miyajima-pocket-v", "Odori", "Chitose", "pier", "Pier", "ferry tickets"):
    if _bad in POCKET_HTML:
        die("leftover Sapporo or Miyajima text in the Hiroshima Station Pocket Guide: %r" % _bad)
if re.search(r"__[A-Z][A-Z_]+__", POCKET_HTML):
    die("placeholder left in the Hiroshima Station Pocket Guide: %r" % re.search(r"__[A-Z][A-Z_]+__", POCKET_HTML).group(0))
for _bad in (" app.", " app ", "free Pocket", "Install the", "Install this"):
    if _bad in re.sub(r"<script[^>]*>.*?</script>", "", POCKET_HTML, flags=re.S):
        die("Pocket Guide wording rule: %r" % _bad)

POCKET_SW = """/* Hiroshima Station Pocket Guide service worker. Bump V when the page changes shape. */
var V='hiroshima-pocket-v1';
var PAGE='/hiroshima-pocket';
var SHELL=[PAGE,'/hiroshima-pocket.webmanifest','/favicon-32.png','/images/hiroshima-icon-v2-192.png','/images/hiroshima-icon-v2-512.png','/images/hiroshima-icon-v2-maskable-512.png','/images/hiroshima-apple-touch-180.png'];
self.addEventListener('install',function(e){
  e.waitUntil(caches.open(V).then(function(c){return c.addAll(SHELL);}).then(function(){return self.skipWaiting();}));
});
self.addEventListener('activate',function(e){
  e.waitUntil(caches.keys().then(function(ks){
    return Promise.all(ks.filter(function(k){return k.indexOf('hiroshima-pocket-')===0&&k!==V;}).map(function(k){return caches.delete(k);}));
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
    "name": "Hiroshima Station Pocket Guide",
    "short_name": "Hiroshima",
    "description": "A simple Hiroshima Station helper that works offline: which side, the tram to the Peace Park, the Shinkansen, the airport bus and luggage.",
    "start_url": POCKET_PATH,
    "scope": POCKET_PATH,
    "display": "standalone",
    "background_color": THEME,
    "theme_color": "#1a1a3e",
    "lang": "en",
    "icons": [
        {"src": "/images/hiroshima-icon-v2-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "/images/hiroshima-icon-v2-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "/images/hiroshima-icon-v2-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}, indent=2) + "\n"
PUB = os.path.join(ROOT, "public")
for _ic in ("hiroshima-icon-v2-192.png", "hiroshima-icon-v2-512.png", "hiroshima-icon-v2-maskable-512.png", "hiroshima-apple-touch-180.png"):
    if not os.path.isfile(os.path.join(PUB, "images", _ic)):
        die("pocket guide icon missing: public/images/" + _ic + " (the service worker would fail to install without it)")


# ---- anchors for the Japan guide link and the sitemap: check everything before writing anything
MARK = "hiroshima-station-guide link"
jp = open(TEMPLATE, encoding="utf-8").read()
jp_new = jp
if MARK not in jp:
    anchor = re.search(r'(<!-- hiroshima-to-miyajima link -->\s*<p>.*?</p>)', jp, re.S)
    if not anchor:
        die("anchor for the Japan guide link (Miyajima sentence) not found: run the Miyajima generator (w94) first")
    add = ('\n\n<!-- %s -->\n<p>Arriving by Shinkansen? Our <a href="/blog/%s">Hiroshima Station guide</a> covers the tram from the station&rsquo;s 2nd floor '
           'to the Peace Memorial Park and the Atomic Bomb Dome, the Shinkansen and the Japan Rail Pass, the airport bus, and where to leave your luggage.</p>') % (MARK, SLUG)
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
    """A plain dark title card (as new-chitose-airport-card-680.webp): no suitable photo, so a name and a drawn tram."""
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
    d.text((44 * S, 112 * S), "Hiroshima", font=big, fill=(255, 255, 255))
    d.text((44 * S, 166 * S), "Station", font=big, fill=(255, 255, 255))
    d.text((46 * S, 238 * S), "Shinkansen, trams and the airport bus", font=small, fill=(201, 209, 240))
    # a tram front in the brand green, as on the Pocket Guide icon
    g = (0, 201, 167)
    ox, oy = 470 * S, 92 * S

    def r(x0, y0, x1, y1, rad, fill):
        d.rounded_rectangle((ox + x0 * S, oy + y0 * S, ox + x1 * S, oy + y1 * S), radius=rad * S, fill=fill)
    d.line((ox + 48 * S, oy + 0, ox + 70 * S, oy - 18 * S, ox + 92 * S, oy + 0), fill=g, width=5 * S)
    r(40, -2, 100, 6, 3, g)
    r(20, 8, 120, 150, 22, g)
    r(36, 22, 104, 40, 6, (15, 15, 35))
    r(32, 50, 108, 96, 10, (15, 15, 35))
    r(20, 112, 120, 150, 0, (226, 250, 245))
    d.ellipse((ox + 34 * S, oy + 122 * S, ox + 50 * S, oy + 138 * S), fill=g)
    d.ellipse((ox + 90 * S, oy + 122 * S, ox + 106 * S, oy + 138 * S), fill=g)
    d.line((ox - 10 * S, oy + 172 * S, ox + 150 * S, oy + 172 * S), fill=g, width=5 * S)
    d.line((ox + 40 * S, oy + 150 * S, ox + 30 * S, oy + 170 * S), fill=g, width=5 * S)
    d.line((ox + 100 * S, oy + 150 * S, ox + 110 * S, oy + 170 * S), fill=g, width=5 * S)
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
for _name, _content in (("hiroshima-pocket.html", POCKET_HTML), ("hiroshima-sw.js", POCKET_SW), ("hiroshima-pocket.webmanifest", POCKET_MANIFEST)):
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
