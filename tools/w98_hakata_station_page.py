#!/usr/bin/env python3
"""
w98: new page /blog/hakata-station-guide + offline /hakata-pocket (30 Nov 2026). The third guide beyond the Golden
Route, after Miyajima (w94) and Hiroshima Station (w95): Hakata Station in Fukuoka, the end of the Sanyo Shinkansen and
the start of the Kyushu Shinkansen. Its two sides (Hakata Gate for Tenjin, Chikushi Gate for the airport), tracks 1 to 8
and 11 to 16, the subway, the bus terminal and the JR Hakata City building; Fukuoka Airport to Hakata and Tenjin (the
subway from the domestic terminal, the free shuttle from the international terminal and the cashless bus to the
Chikushi Exit); getting around (subway fares, the 1 Day Pass, the touch-payment cap, HAYAKAKEN, the Tourist City Pass,
the 150-yen bus zone); the Shinkansen and limited expresses (times read from JR Kyushu's timetable for one weekday, so
given as "about"), the JR Pass extra ticket; the city's yatai rules for visitors; lockers by floor, information
counters, Wi-Fi, nursing rooms and wheelchair loans. Built from the Hiroshima Station generator (w95): same template,
partner-block helpers, Sources list and Pocket Guide shell (flex column, .panels, bottom .tabs, .sheet via openInfo,
storage prefix "hkt" as w44 expects).

Run from the repo root:  python3 tools/w98_hakata_station_page.py
Then, as for the other guides: w44, w45, w46, w47, w48, w49, w55, w56, w59 (Travel Essentials card), w64, w65, w66,
w67, w69, w73 (the hub's stations), w75, w76, w77, w79, w83, w87, w92, w93, w97 and w72 (see CLAUDE.md for the order).

Facts: ONLY from docs/research/fukuoka-sources.md (JR West's Hakata station map, JR Kyushu's station timetable, the
Japan Rail Pass site, Fukuoka City Subway, Fukuoka City and its official tourist guide, Fukuoka Airport, Nishitetsu and
JR Hakata City; read 30 November 2026), plus the Japan Visitor Hotline and the emergency numbers from the basics note.
Anything not in those files is left out, or the page says what to do instead (the note's Gaps): the JR Kyushu Rail
Pass, the Hakata Station tourist office's hours and phone, the exact subway fare from the airport, where the station's
ATMs are, JR lost property, the normal Shinkansen fares, the Hakata Bus Terminal's floors and hours, and the journey
time and first and last buses of the international terminal bus. Where the note lists two official figures, the page
follows the note's stated choice or gives "about" ranges. Official sources are NAMED in plain text, never linked
(D59: outbound links only for affiliate partners); partner prices and partner names never appear in our own words (D47).

Partner blocks (no Klook, no car rental, no hotels): a luggage storage callout with the owner-supplied tracked link
for Fukuoka (30 Nov 2026, placement hakata-station-luggage) after the coin locker facts; the Shinkansen tickets box copied at build time from the Shin-Osaka guide as w95 does (same
tracked link, placement jw-shinkansen-hakata-station); the airport transfer box from the Japan guide's pickups-japan
block (placement pickups-hakata-station, LOCAL=['Fukuoka'], no fare line) after the airport facts; a tours box with a
search for Fukuoka (placement gyg-hakata-station, cmp ps-hakata-station-gyg) after the yatai section, with a "Popular
from Fukuoka" row of three searches under it (placement gyg-hakata-station-picks; Takachiho Gorge and Mt Aso day trips
first, cmp ps-hakata-station-3, added 2 Dec 2026 from GetYourGuide's best-seller list; then -1 and -2); the
eSIM tiles copied from the Japan guide (placement airalo-hakata-station). The Pocket Guide has one labelled partner
offer, a yatai food tour search at the end of the Yatai tab, after the utility tiles (D51).

Hero: no photo. A drawn night scene (tools/hero_scene.py, kind "yatai": a yatai by the river, its lanterns in the
water). The Travel Essentials card image public/images/hakata-station-card-680.webp is drawn here with Pillow (dark
gradient, title, a yatai); an existing copy is kept. og:image stays og-default.png (CLAUDE.md).
Home-screen icons: public/images/hakata-icon-v2-192.png, -512.png, -maskable-512.png and hakata-apple-touch-180.png
(a yatai stall with a red lantern on the Pocket Guide card, drawn as SVG and rendered with Playwright on 30 Nov 2026;
they must exist before this runs).

What it does (idempotent):
  1. Builds public/blog/hakata-station-guide.html from the site template taken from
     public/blog/japan-travel-packing-guide.html (head, CSS, nav, footer, tracking scripts) plus new body content.
  2. Builds public/hakata-pocket.html (offline Pocket Guide), hakata-sw.js and hakata-pocket.webmanifest
     (cache hakata-pocket-v1, network-first; later scripts bump it).
  3. Makes public/images/hakata-station-card-680.webp (680x340 title card) for the Travel Essentials card (w59).
  4. Adds one sentence linking to the new page in the Japan guide (marker: hakata-station-guide link), right after the
     Hiroshima Station sentence that w95 adds.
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
OSAKA_GUIDE = os.path.join(BLOG, "osaka-station-guide.html")   # source of the Shinkansen tickets box (as w95, w96)
SLUG = "hakata-station-guide"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-11-30"
READ_MIN = 15   # placeholder only: w69 sets the real read time from the words on the page

TITLE = "Hakata Station Guide 2026: Fukuoka Airport, Subway, Shinkansen, Lockers & Yatai | PackSmart Blog"
H1 = "Hakata Station Guide 2026: Fukuoka Airport, the Subway, the Shinkansen, Lockers and Yatai"
DESC = ("Hakata Station, Fukuoka: which gate, the subway to the airport, Shinkansen times and the JR Pass, "
        "coin lockers by floor, and the city's yatai rules.")
KEYWORDS = ("Hakata Station, Fukuoka, Fukuoka Airport to Hakata, Hakata Station lockers, Hakata Chikushi Gate, Hakata Gate, "
            "Fukuoka subway day pass, Hakata to Hiroshima Shinkansen, Hakata to Nagasaki, JR Pass Mizuho Hakata, Fukuoka yatai, "
            "Fukuoka Tourist City Pass, Hayakaken")
CARD_IMG = "hakata-station-card-680.webp"

# ---- official sources (docs/research/fukuoka-sources.md), read 30 November 2026. NAMES only (D59: no outbound links).
CHECKED = "Checked 30 November 2026."
_GF = "Fukuoka City official tourist guide: "
SRC = {
    "jrmap": "JR West: Hakata Station map (as of 18 September 2025)",
    "jrktt": "JR Kyushu: Hakata Station departure timetable (Monday 30 November 2026)",
    "jrproute": "Japan Rail Pass: where it is valid",
    "jrpveh": "Japan Rail Pass: trains it covers",
    "jrpnozomi": "Japan Rail Pass: NOZOMI MIZUHO ticket prices",
    "jrwoneway": "JR West: Sanyo Shinkansen One-way Ticket",
    "jrwkh": "JR West: Kansai-Hiroshima Area Pass",
    "subroute": "Fukuoka City Subway: routes and travel times",
    "subfare": "Fukuoka City Subway: fares (Japanese)",
    "sub1day": "Fukuoka City Subway: 1 Day Pass",
    "subtouch": "Fukuoka City Subway: touch payment (Japanese)",
    "subcard": "Fukuoka City Subway: HAYAKAKEN",
    "subhow": "Fukuoka City Subway: how to use, and the Subway Helpline",
    "subtt": "Fukuoka City Subway: Fukuoka Airport, Hakata and Nanakuma Line timetables (from 1 April and 21 November 2026)",
    "subhakata": "Fukuoka City Subway: Hakata and Fukuoka Airport station facilities (Japanese)",
    "airsub": "Fukuoka Airport: access by subway",
    "airbus": "Fukuoka Airport: buses and the free shuttle between the terminals",
    "airinfo": "Fukuoka Airport: tourist information",
    "airatm": "Fukuoka Airport: ATMs and services",
    "nishiakeito": "Nishitetsu: Hakata Station (Chikushi Exit) to the international terminal bus (Japanese)",
    "nishiexp": "Nishitetsu: Airport Express to Tenjin (Japanese)",
    "nishi150": "Nishitetsu: the 150-yen city-centre fare (Japanese)",
    "gfuseful": _GF + "Useful Information",
    "gfpass": _GF + "Fukuoka Tourist City Pass",
    "gfaround": _GF + "Getting around",
    "gfto": _GF + "Getting to Fukuoka",
    "gfwifi": _GF + "Fukuoka City Wi-Fi",
    "gfyatai": _GF + "yatai pages, How to enjoy yatai and The Ins-and-Outs of Yatai",
    "cityyatai": "Fukuoka City: yatai questions and answers, and yatai information (Japanese)",
    "cityconc": "Fukuoka City: the yatai concierge (Japanese, June 2024)",
    "cityplots": "Fukuoka City: the call for new yatai operators (Japanese, April 2026)",
    "hclock": "JR Hakata City: coin lockers (Japanese)",
    "hcsvc": "JR Hakata City: building services (Japanese)",
    "basics": "Japan National Tourism Organization (JNTO): the Japan Visitor Hotline",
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


airalo = block("airalo-japan").replace("airalo-japan", "airalo-hakata-station")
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
# ---- luggage storage callout (owner-supplied tracked link for Fukuoka, 30 Nov 2026), as w95's Hiroshima callout
BAGS_P = '<p data-ps-placement="%s" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">&#129523; %s <a href="https://radicalstorage.tpo.lu/tZIw9Zfa" target="_blank" rel="nofollow noopener sponsored" style="color:#00C9A7;text-decoration:underline;">Store your bags in Fukuoka</a> (partner link) %s</p>'


def esc(s):
    return html.escape(s, quote=False)


FAQ = [
    ("How do I get from Fukuoka Airport to Hakata Station?",
     "From the domestic terminal, take the subway Airport Line: Hakata is the second stop, about 5 minutes. The subway station is connected by escalator "
     "to the south side of the domestic terminal. From the international terminal there is no subway: take the free shuttle bus from stop 5 to the domestic "
     "terminal (about 10 minutes), or the direct bus from stops 6 and 7 to Hakata Station's Chikushi Exit, 380 yen by IC card or contactless card (no cash)."),
    ("Can I pay cash on the bus from the international terminal to Hakata Station?",
     "No. Nishitetsu runs the Hakata Station (Chikushi Exit) to international terminal route as a fully cashless trial: pay with a transit IC card or a "
     "contactless credit card. The adult fare is 400 yen, 20 yen less when you pay by card or IC card on board, which is how everyone pays, so 380 yen. With cash only, take the free shuttle "
     "to the domestic terminal and the subway instead."),
    ("Where are the coin lockers at Hakata Station?",
     "In the JR Hakata City building: Amu Plaza B1F (5:30 to 24:00), Amu Plaza 3F near the 3F ticket gate (9:30 to 21:30), Kooten 9F and 10F (10:00 to 23:00, "
     "cashless only), Hakata Deitos B1F (7:00 to 24:00) and the Deitos Annex 1F (24 hours), plus more on the 1F concourse. They cost 500 yen for a small "
     "locker up to 1,200 yen for an extra large one."),
    ("How long is the Shinkansen from Hakata to Hiroshima, Osaka and Tokyo?",
     "On the fastest train in JR Kyushu's timetable for Monday 30 November 2026: about 1 hour to Hiroshima, about 2 hours 30 minutes to Shin-Osaka and about "
     "5 hours to Tokyo. Times vary by train and by day, so check the timetable for yours."),
    ("Can I use the Japan Rail Pass on the Mizuho or Nozomi from Hakata?",
     "Not on its own. The Japan Rail Pass is not valid on any seat of a Nozomi or Mizuho; take a Hikari, Sakura, Kodama or Tsubame instead. Or buy the "
     "[ONLY WITH JAPAN RAIL PASS] NOZOMI MIZUHO Ticket for the ride: Hakata to Shin-Osaka 4,960 yen, Hakata to Hiroshima 3,400 yen, Hakata to "
     "Kagoshima-Chuo 5,150 yen (Japan Rail Pass site, checked 30 November 2026)."),
    ("What time is the last Shinkansen from Hakata?",
     "In JR Kyushu's timetable for Monday 30 November 2026: to Tokyo about 19:00, to Shin-Osaka about 21:09 (a Mizuho; the last a Japan Rail Pass covers "
     "without the extra ticket is a Hikari at about 20:52), to Hiroshima about 21:52, to Kagoshima-Chuo about 22:20 and to Kumamoto about 23:01. "
     "Check the timetable for your date."),
    ("How do I get from Hakata to Nagasaki?",
     "Take the limited express Relay Kamome to Takeo-Onsen, then the Kamome on the Nishi-Kyushu Shinkansen, across the same platform: about 1 hour 25 "
     "minutes in all. Roughly one an hour, first about 6:00 and last about 22:11 from Hakata. The Japan Rail Pass covers the Kamome."),
    ("Do yatai in Fukuoka take credit cards?",
     "Mostly not. Fukuoka City's tourist guide says most yatai only accept cash and only about 10% of stalls take credit cards, so bring cash. "
     "Stalls must show their prices where customers can see them, and pay when you leave."),
    ("What time do the yatai open, and where are they?",
     "Most open between about 18:30 and 19:00 (some from 18:00) and close around midnight; they have no fixed days off and may not open in rain or storms. "
     "The three main areas are Nakasu, Tenjin (roughly half of them) and Nagahama."),
    ("Is there a day pass for the Fukuoka subway?",
     "Yes: the 1 Day Pass, 640 yen for adults and 320 yen for children, for all three subway lines, valid on the day you buy it from a ticket machine. "
     "Tapping a contactless card also works on every line, and what you pay in a day is capped at 640 yen when you use the same card."),
    ("Where is the tourist information at Hakata Station?",
     "Fukuoka City Tourist Information at the Hakata Station General Information Center, on 1F in the JR Hakata Station central concourse. Its opening hours "
     "and phone number were not on the official pages we could read, so ask there or at a JR ticket gate. At the airport, the tourist information in the "
     "international terminal (1F) is open 8:00 to 21:00."),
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
    "about": {"@type": "TrainStation", "name": "Hakata Station"},
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Hakata Station Guide", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: the airport, the Shinkansen, lockers"),
    ("layout", "The station: Hakata Gate or Chikushi Gate"),
    ("at-the-station", "At the station: lockers, information, cash, Wi-Fi"),
    ("airport", "Fukuoka Airport to Hakata and Tenjin"),
    ("getting-around", "Getting around: subway, passes, buses"),
    ("shinkansen", "The Shinkansen and limited expresses"),
    ("yatai", "Yatai: Fukuoka's food stalls"),
    ("save-offline", "The Hakata Station Pocket Guide"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "layout": "Gates and tracks", "at-the-station": "At the station", "airport": "Airport",
    "getting-around": "Getting around", "shinkansen": "Shinkansen", "yatai": "Yatai", "save-offline": "Pocket Guide",
    "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Airport, trains, lockers"),
    ("airport", "&#9992;&#65039;", "Airport", "Subway, 5 min"),
    ("shinkansen", "&#128644;", "Shinkansen", "Times and the JR Pass"),
    ("layout", "&#129517;", "Gates and tracks", "Hakata or Chikushi?"),
    ("at-the-station", "&#129523;", "At the station", "Lockers, cash, Wi-Fi"),
    ("getting-around", "&#128647;", "Getting around", "Subway, passes, buses"),
    ("yatai", "&#127982;", "Yatai", "Rules, cash, areas"),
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
<h2>Quick answer: Hakata Station</h2>
<ul>
<li><strong>Two sides:</strong> the <strong>Hakata Gate</strong> faces Tenjin and the Hakata Bus Terminal; the <strong>Chikushi Gate</strong> faces the airport side and the bus to the international terminal. The subway has entrances on both.</li>
<li><strong>From Fukuoka Airport:</strong> the subway Airport Line from the <strong>domestic terminal</strong>, about 5 minutes to Hakata, 11 to Tenjin. From the <strong>international terminal</strong>: the free shuttle bus to the domestic terminal, or the bus to the Chikushi Exit, 380 yen by IC card or contactless card, <strong>no cash</strong>.</li>
<li><strong>Shinkansen:</strong> tracks 11 to 16. About 1 hour to Hiroshima, 2 hours 30 minutes to Shin-Osaka, 5 hours to Tokyo, 30 to 40 minutes to Kumamoto on the fastest trains. JR lines: tracks 1 to 8.</li>
<li><strong>Japan Rail Pass:</strong> not valid on Nozomi or Mizuho on its own. Take a Hikari, Sakura, Kodama or Tsubame, or buy the extra NOZOMI MIZUHO ticket (Hakata to Shin-Osaka 4,960 yen).</li>
<li><strong>Lockers:</strong> in the JR Hakata City building, 500 to 1,200 yen; the Kooten 9F and 10F lockers take <strong>cashless payment only</strong>.</li>
<li><strong>Yatai:</strong> most of the food stalls take <strong>cash only</strong>, have no toilets and open from about 18:00 to 19:00 until around midnight.</li>
</ul>
</div>"""

LAYOUT = """<h2 id="layout">The station: Hakata Gate or Chikushi Gate</h2>
<p>Hakata Station has two sides, named after their gates on JR West&rsquo;s station map. The JR station sits inside a big building, <strong>JR Hakata City</strong> (Amu Plaza, Amu Est, Hakata Hankyu, Kooten and more), and the Fukuoka City Subway runs underneath.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Side</th><th>What is there</th><th>Go this way for</th></tr></thead>
<tbody>
<tr><td><strong>Hakata Gate</strong> (博多口, &ldquo;For Tenjin&rdquo;)</td><td>Hakata Bus Terminal (city and highway buses, with an information desk), Kitte Hakata, Amu Plaza, a police box, a subway entrance</td><td>Tenjin, Nakasu, highway buses</td></tr>
<tr><td><strong>Chikushi Gate</strong> (筑紫口, &ldquo;For Fukuoka Airport&rdquo;)</td><td>Nishitetsu bus stops, Hakata Deitos, a second police box, a subway entrance; since 26 April 2025 the bus to the airport&rsquo;s international terminal leaves from the Chikushi Exit</td><td>The international terminal bus</td></tr>
</tbody></table></div>
<h3>Tracks</h3>
<ul>
<li><strong>Tracks 1 to 8:</strong> JR conventional lines, signed &ldquo;For Kumamoto/Saga&rdquo; and &ldquo;For Kita-Kyushu/Shimonoseki&rdquo;. On Monday 30 November 2026 the limited express Sonic to Beppu left from track 2 or 3 and the Relay Kamome for Nagasaki from track 4 or 6.</li>
<li><strong>Tracks 11 to 16:</strong> the Shinkansen, signed &ldquo;For Tokyo/Shin-Osaka&rdquo;, &ldquo;For Kagoshima-Chuo&rdquo; and &ldquo;For Hakata-Minami&rdquo;. That day, trains towards Shin-Osaka and Tokyo left from tracks 12 to 16, and the Kyushu Shinkansen to Kumamoto and Kagoshima-Chuo from tracks 11 and 15.</li>
<li>Platforms can change: follow the departure boards.</li>
</ul>
<h3>Gates and floors</h3>
<ul>
<li>JR&rsquo;s map shows floors 1F, M2F (with a central and an east passage), 2F and 3F. Its ticket gates include the <strong>Central</strong> and <strong>North</strong> ticket gates, the <strong>Shinkansen Central</strong> and <strong>Shinkansen Hikari Square</strong> ticket gates, and two transfer gates between the Shinkansen and the JR lines, plus gates into the shops (Amu Plaza, Hankyu and others).</li>
<li><strong>Also on JR&rsquo;s map</strong>, without hours or prices: an Information Center with JR Rent-A-Car on the concourse, the JR ticket office (Midori-no-madoguchi), ticket machines, the fare adjustment office, Lost &amp; Found, a Baggage Room, coin lockers, toilets and wheelchair-accessible toilets, lifts, escalators, AEDs, free Wi-Fi points, a smoking area, nursing rooms and waiting rooms.</li>
<li><strong>The subway:</strong> Hakata station is on the Airport Line (to the airport one way, Tenjin the other) and is the end of the Nanakuma Line. For the lifts, use the Central Exit: from the ground (the JR concourse) to the subway concourse, then to the platform. The platforms have doors.</li>
<li><strong>Hakata Bus Terminal:</strong> on the Hakata Gate side, with city and highway buses and an information desk. Its floors, counters and hours were not on the official pages we could read: ask at its information desk or at the Hakata Station General Information Center (1F, central concourse).</li>
</ul>
<h3>Rules in the JR Hakata City building</h3>
<ul>
<li>&ldquo;No photography anywhere in the building (except the rooftop).&rdquo;</li>
<li>The whole building is non-smoking; smoking rooms are on 9F, 10F and B1F.</li>
</ul>
""" + sources(["jrmap", "jrktt", "subhakata", "nishiakeito", "hcsvc"], "Platforms can change: follow the boards on the day.")

STATION = """<h2 id="at-the-station">At the station: lockers, information, cash, Wi-Fi</h2>

<h3>Coin lockers by floor</h3>
<p>JR Hakata City lists these lockers in the station building (prices as listed; the page does not say per day):</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Where</th><th>Open</th><th>Sizes and prices</th><th>Paying</th></tr></thead>
<tbody>
<tr><td><strong>Amu Plaza B1F</strong></td><td>5:30 to 24:00</td><td>Small 500 yen (4), large 1,000 yen (20), extra large 1,200 yen (4)</td><td>IC cards accepted</td></tr>
<tr><td><strong>Amu Plaza 3F</strong>, near the 3F ticket gate</td><td>9:30 to 21:30</td><td>Small 500, medium 800, large 1,000 yen</td><td>Cash in some. After Amu Plaza closes, reach 3F by the 2F deck</td></tr>
<tr><td><strong>Kooten 9F and 10F</strong></td><td>10:00 to 23:00</td><td>Small 500 to extra large 1,200 yen</td><td><strong>Cashless only</strong> (since October 2026; the free first 3 hours ended in October)</td></tr>
<tr><td><strong>Hakata Deitos B1F</strong></td><td>7:00 to 24:00</td><td>500, 800 and 1,000 yen</td><td>Not stated</td></tr>
<tr><td><strong>Deitos Annex 1F</strong></td><td>24 hours</td><td>Small 500, large 1,000 yen</td><td>IC cards accepted</td></tr>
</tbody></table></div>
<ul>
<li>There are more on the 1F concourse and the 1F sub-concourse passage. The JR lockers inside the station are on JR Kyushu&rsquo;s &ldquo;Locker Concierge&rdquo;, which we could not read: follow the coin locker signs (コインロッカー).</li>
<li><strong>Bags held or sent on:</strong> the building lists a temporary baggage storage service run by JR Kyushu Shoji, and JR&rsquo;s map shows a Baggage Room; their hours and prices were not given, so ask at the General Information Center. To send a bag to your next hotel, the building lists parcel counters: Sagawa (Amu Est 1F) and Yamato (inside JR Kyushu Hakata Station). The city&rsquo;s guide also suggests asking your hotel or a convenience store.</li>
<li><strong>Going to a yatai?</strong> Fukuoka&rsquo;s guide asks you not to take luggage to the stalls: leave it in a locker or at your hotel.</li>
</ul>
__BAGS__

<h3>Tourist information</h3>
<ul>
<li><strong>Hakata Station General Information Center</strong> (Fukuoka City Tourist Information): <strong>1F, JR Hakata Station central concourse</strong>. The city&rsquo;s guide says staff typically speak Japanese and English, some Chinese or Korean, with leaflets in several languages. Its opening hours and phone number were not on the official pages we could read: ask there, or call JR Kyushu Hakata Station (below).</li>
<li><strong>Other counters in the building:</strong> Amu Plaza information (1F and 3F), the Amu Est and Deitos service counter (Amu Est 1F), Hakata Hankyu information (B1F and 1F).</li>
<li><strong>In Tenjin:</strong> Fukuoka City Tourist Information (Tenjin), 2-1-1 Tenjin.</li>
</ul>

<h3>Phone numbers</h3>
<ul>
<li><strong>JR Kyushu Hakata Station:</strong> <a href="tel:+81924744282">092-474-4282</a>, 7:30 to 22:00.</li>
<li><strong>JR West Shinkansen Hakata Station:</strong> <a href="tel:+81570077330">0570-077-330</a>, 8:30 to 22:00. JR Kyushu Information Center: <a href="tel:+81570041717">0570-04-1717</a>.</li>
<li><strong>Subway Helpline</strong> (fares, timetables, lost property): <a href="tel:+81927347800">092-734-7800</a>, 8:00 to 20:00 every day. Every subway customer service counter has free phone interpreting in 17 languages.</li>
<li><strong>Nishitetsu</strong> (buses): <a href="tel:+81570001010">0570-00-1010</a>, 6:00 to midnight. The city&rsquo;s pass page lists 050-3616-2150 instead; both are on its own guide.</li>
<li><strong>Hakata Station Police Box:</strong> <a href="tel:+81924316557">092-431-6557</a>.</li>
</ul>

<h3>Cash and cards</h3>
<ul>
<li><strong>Not confirmed:</strong> the subway&rsquo;s Hakata station lists ATMs of Japan Post Bank, Seven Bank, Fukuoka Bank, Nishi-Nippon City Bank, MUFG Bank and others among its facilities, but not where or when they are open, and JR Hakata City lists none. Ask at the General Information Center or a subway customer service counter.</li>
<li><strong>At the airport:</strong> a Seven Bank ATM in the international terminal, 1F, before security, 5:00 to 21:40; more in the domestic terminal (Seven Bank on 1F and 2F, Japan Post Bank on B1F and 2F).</li>
<li><strong>Keep some cash:</strong> the city&rsquo;s guide says many businesses take cards, &ldquo;but you should always carry some cash with you&rdquo;: some small places take cash only, and taxis may not always take cards. Most yatai take cash only.</li>
</ul>

<h3>Wi-Fi and getting online</h3>
<ul>
<li><strong>JR HAKATA CITY:</strong> the building&rsquo;s free Wi-Fi; answer a short survey and agree to the terms.</li>
<li><strong>Fukuoka City Wi-Fi:</strong> free at major transport hubs, including every subway station, with no time limit. The first time, register with a name and email address or a social media account; it then works for six months.</li>
<li><strong>eSIM:</strong> set it up on your phone before the trip and switch it on when you need it. It needs an eSIM-ready, unlocked phone.</li>
</ul>
"""
STATION = STATION.replace("__BAGS__", BAGS_P % ("hakata-station-luggage", "No locker free, or a bag too big for one?", "and explore hands-free."))
STATION2 = """
<h3>Families, wheelchairs and toilets</h3>
<ul>
<li><strong>Nursing rooms:</strong> Amu Plaza 6F, 7F, 9F and 10F, Hakata Deitos B1F, Hakata Hankyu 7F; JR&rsquo;s map shows two more inside the station. Nappy-changing on every Amu Plaza floor except 1F, 2F and the rooftop, Amu Est B1F and Hankyu 7F.</li>
<li><strong>Wheelchairs</strong> (free loan): Amu Plaza information 1F and 3F, the Amu Est 1F service counter, Hakata Hankyu 1F information. <strong>Pushchairs</strong> (free): Amu Plaza 1F and 3F, Hakata Hankyu 1F and 7F.</li>
<li><strong>Accessible toilets</strong> (&ldquo;Minna no toilet&rdquo;): on every Amu Plaza floor except 1F, 2F and the rooftop; JR&rsquo;s map marks toilets and wheelchair-accessible toilets in the station. The subway&rsquo;s Hakata station has 6 multi-purpose toilets.</li>
</ul>

<h3>Lost something?</h3>
<ul>
<li><strong>On the subway:</strong> the Subway Helpline, <a href="tel:+81927347800">092-734-7800</a> (8:00 to 20:00).</li>
<li><strong>In the station or on a JR train:</strong> JR&rsquo;s map shows a Lost &amp; Found counter, but we could not read its hours or phone number. Ask at a JR ticket gate, or call JR Kyushu Hakata Station (<a href="tel:+81924744282">092-474-4282</a>) or JR West Shinkansen Hakata Station (<a href="tel:+81570077330">0570-077-330</a>).</li>
</ul>

<h3>Help in English</h3>
<ul>
<li><strong>Emergency:</strong> 119 for an ambulance or fire, 110 for the police.</li>
<li><strong>Japan Visitor Hotline:</strong> <a href="tel:+815038162787">050-3816-2787</a>, 24 hours, in English, Chinese and Korean.</li>
</ul>
""" + sources(["hclock", "hcsvc", "jrmap", "subhakata", "subhow", "gfuseful", "airatm", "gfwifi", "gfyatai", "basics"], "Hours change, so check on the day.")

AIRPORT = """<h2 id="airport">Fukuoka Airport to Hakata and Tenjin</h2>
<p>Fukuoka Airport has two terminals: the <strong>domestic terminal</strong>, which has the subway station, and the <strong>international terminal</strong>, which does not. Coming from abroad, you arrive at the international terminal.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>From</th><th>How</th><th>To Hakata</th><th>Paying</th></tr></thead>
<tbody>
<tr><td><strong>Domestic terminal</strong></td><td>Subway Airport Line from Fukuoka-kuko (Airport) station</td><td>About 5 min (Tenjin about 11 min)</td><td>By distance; contactless cards, IC cards and tickets</td></tr>
<tr><td><strong>International terminal</strong></td><td>Free shuttle bus from stop 5 to the domestic terminal, then the subway</td><td>About 10 min on the shuttle, then 5 min</td><td>Shuttle free</td></tr>
<tr><td><strong>International terminal</strong></td><td>Direct bus from stops 6 and 7 to <strong>Hakata Station, Chikushi Exit</strong></td><td>Journey time not confirmed</td><td><strong>380 yen, no cash:</strong> IC card or contactless card (400 yen less the 20-yen card discount)</td></tr>
</tbody></table></div>

<h3>The subway from the domestic terminal</h3>
<ul>
<li>Fukuoka Airport: the subway station &ldquo;is directly connected by escalator to the south side of the Domestic Terminal Building&rdquo;. The ticket gate is in the <strong>B2F Access Hall</strong>; from arrivals (north side) head right, and use the South Elevator or the escalators down to B2F.</li>
<li>Travel times (subway): Higashi-Hie 3 minutes, <strong>Hakata 5</strong>, Gion 7, Nakasu-Kawabata 9, <strong>Tenjin 11</strong> (the city&rsquo;s &ldquo;Getting to&rdquo; page says 10), Ohorikoen 15. Trains every 3 to 6 minutes at rush hour and 6 to 8 minutes in the day.</li>
<li><strong>First and last trains</strong> (timetable from 1 April 2026, weekdays and weekends): from the airport first about 5:43, last about 0:35; from Hakata to the airport first about 5:50, last about 0:38.</li>
<li><strong>Fare:</strong> by distance (see Getting around). The exact airport to Hakata and airport to Tenjin fares were not on the pages we read: check the fare chart above the ticket machines (press &ldquo;English&rdquo;), or just tap a contactless card at the gate.</li>
<li><strong>Going the other way from Tenjin?</strong> The subway warns that trains for Fukuoka-kuko and for Kaizuka use the same platforms between Meinohama and Tenjin: take one for Fukuoka-kuko.</li>
<li>At the airport subway station: coin lockers and a Seven Bank ATM.</li>
</ul>

<h3>From the international terminal</h3>
<ul>
<li><strong>Free shuttle bus:</strong> &ldquo;exit through the arrival gate and board the free shuttle bus at bus stop 5&rdquo;, then get off at the next stop, the Domestic Passenger Terminal Building South Bus Boarding Area, near the subway entrances. About 10 minutes. From the international terminal first about 6:17, then every 6 to 7 minutes, last about 23:21; back from the domestic terminal first about 6:00, last about 23:19. Departure times are estimates; all buses have wheelchair ramps.</li>
<li><strong>Direct bus to Hakata Station (Chikushi Exit):</strong> Nishitetsu, from stops 6 and 7. Adult 400 yen, 20 yen less when you pay by credit card or IC card on board, so 380 yen, because it runs as a <strong>fully cashless trial</strong>: pay with a transit IC card or a contactless credit card; cash is not taken. Since 26 April 2025 it stops at the Chikushi Exit, not the Hakata Bus Terminal. From Hakata, board by the middle or rear door and touch your card when you get on and off; from the airport, board at the front door and pay as you get on (Nishitetsu, checked 5 December 2026). Its journey time and first and last buses were not on the page: ask at the airport&rsquo;s tourist information (below) and check before you travel.</li>
<li><strong>To Tenjin:</strong> the Airport Express runs between the international terminal (stand 8) and the Nishitetsu Tenjin Expressway Bus Terminal (stand 6), with no stops on the way. Adult 500 yen (480 yen with an IC card), child 250 yen. &ldquo;Credit cards cannot be used.&rdquo;</li>
<li>Other buses to Hakata and Tenjin leave from stand 11; we could not read their operator&rsquo;s page.</li>
</ul>

<h3>At the airport</h3>
<ul>
<li><strong>Tourist information:</strong> international terminal, 1F, before security, 8:00 to 21:00 (&ldquo;may change depending on flight conditions&rdquo;). Information on all of Kyushu, brochures and maps; the city&rsquo;s yatai concierge sits here (see Yatai).</li>
<li><strong>Cash:</strong> the Seven Bank ATM in the international terminal, 1F, before security, 5:00 to 21:40; currency exchange counters in the international terminal.</li>
<li><strong>Taxi:</strong> the basic fare for a standard taxi in the city is 590 yen (city guide). Fukuoka City Taxi Association: <a href="tel:+81924345100">092-434-5100</a>, weekdays 9:00 to 17:00, Japanese only.</li>
</ul>
""" + sources(["airsub", "airbus", "airinfo", "airatm", "subroute", "subtt", "subhakata", "subhow", "nishiakeito", "nishiexp", "gfaround", "gfto", "gfuseful"], "Times change, so check before you travel.")

AROUND = """<h2 id="getting-around">Getting around: subway, passes, buses</h2>
<p>Fukuoka City Subway has three lines: the <strong>Airport Line</strong> (Meinohama to Fukuoka Airport, through Tenjin and Hakata), the <strong>Hakozaki Line</strong> (Nakasu-Kawabata to Kaizuka) and the <strong>Nanakuma Line</strong> (Hashimoto to Hakata). Change between the Airport and Hakozaki Lines at Nakasu-Kawabata. Between the Nanakuma Line and the other two, use the transfer gate &ldquo;and don&rsquo;t forget your ticket&rdquo;. From Hakata, Nanakuma Line trains run from about 5:30 to 0:30 (timetable from 21 November 2026).</p>
<h3>Single fares</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Distance</th><th>Adult</th><th>Child</th></tr></thead>
<tbody>
<tr><td><strong>Up to 3 km</strong></td><td>210 yen</td><td>110 yen</td></tr>
<tr><td><strong>Up to 7 km</strong></td><td>260 yen</td><td>130 yen</td></tr>
<tr><td><strong>Up to 11 km</strong></td><td>300 yen</td><td>150 yen</td></tr>
<tr><td><strong>Up to 15 km</strong></td><td>340 yen</td><td>170 yen</td></tr>
<tr><td><strong>Up to 19 km</strong></td><td>360 yen</td><td>180 yen</td></tr>
<tr><td><strong>Over 19 km</strong></td><td>380 yen</td><td>190 yen</td></tr>
</tbody></table></div>
<ul>
<li>Adults are 12 and over (12-year-olds still in primary school pay the child fare); children 6 to 11; under 6 free with a guardian. Tickets are valid on the day, from the station where you bought them. The machines have an English button and do not take 1-yen or 5-yen coins.</li>
<li><strong>1 Day Pass:</strong> all three subway lines for a day, adult 640 yen, child 320 yen, from any ticket machine; valid only on the date you buy it. Show it for discounts at places along the line.</li>
<li><strong>Tap a contactless card:</strong> since 1 April 2024, Visa, Mastercard, JCB, American Express, Diners Club, Discover and UnionPay contactless cards (and phones and watches) work at every station, with no registration. What you pay in a day is <strong>capped at 640 yen</strong> (320 yen child) when you use the same card on the same device: a card and the same card in your phone count separately. One card per person. For a child&rsquo;s fare, tell staff at the counter before you go in, every time. Not on the JR Chikuhi Line.</li>
<li><strong>HAYAKAKEN</strong> (the subway&rsquo;s IC card): sold for 1,000 to 10,000 yen, each including a 500-yen deposit. It also works on trains and buses across Japan that show the IC mark. The unregistered card is for adults only and cannot be reissued if lost.</li>
</ul>
<h3>Fukuoka Tourist City Pass</h3>
<ul>
<li>One day of unlimited rides on buses, trains, subways and ferries: <strong>Fukuoka City</strong> adult 2,500 yen, child 1,250 yen; <strong>Fukuoka City and Dazaifu</strong> adult 2,800 yen, child 1,400 yen. Not valid on the Dazaifu Liner Bus &ldquo;Tabito&rdquo;.</li>
<li>Only for overseas visitors on a short-stay visa: show your passport when you buy it. Sold at the Hakata Bus Terminal, the Hakata Station General Information Center, the subway customer service centres at Hakata and Tenjin, the airport bus terminals and other places.</li>
<li>Scratch off the date (paper pass) or tap &ldquo;Start of use&rdquo; (digital), then show it to the bus driver as you get off and to station staff at the gates.</li>
<li>Compare with what you will ride: the subway&rsquo;s 1 Day Pass is 640 yen.</li>
</ul>
<h3>Buses: the 150-yen zone</h3>
<ul>
<li>Nishitetsu: &ldquo;Within the area linking Hakata Station, Kuramoto, Tenjin and Yakuin-ekimae, whichever bus you take, the fare is 150 yen&rdquo; (child 80 yen). From Tenjin and Hakata Station to Hakata Riverain, Hakata-za, Kamikawabata shopping street and Canal City Hakata it is 150 yen too.</li>
<li>How you pay depends on the route: some buses take only cash or IC cards (such as SUGOCA or Suica), while some, like the airport bus above, take contactless cards. Check before you board.</li>
</ul>
""" + sources(["subroute", "subfare", "sub1day", "subtouch", "subcard", "subhow", "subtt", "gfpass", "nishi150", "gfaround"], "Fares change, so check at the machines.")

SHINKANSEN = """<h2 id="shinkansen">The Shinkansen and limited expresses</h2>
<p>Hakata is where the <strong>Sanyo Shinkansen</strong> from Shin-Osaka (and Tokyo, on the Tokaido Shinkansen) meets the <strong>Kyushu Shinkansen</strong> to Kumamoto and Kagoshima-Chuo. The times below were read from JR Kyushu&rsquo;s Hakata departure timetable for <strong>one weekday, Monday 30 November 2026</strong>, so they are <strong>approximate</strong> for other days. JR Kyushu: &ldquo;times may change, or trains may not run or may run extra, on weekends, holidays and some dates.&rdquo; Check JR Kyushu&rsquo;s timetable for your train.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>From Hakata to</th><th>Fastest, about</th><th>First train, about</th><th>Last train, about</th></tr></thead>
<tbody>
<tr><td><strong>Hiroshima</strong></td><td>1 h (Nozomi, 1 h 2 min)</td><td>6:00 (Nozomi, at Hiroshima 7:07)</td><td>21:52 (Sakura, at Hiroshima 23:01)</td></tr>
<tr><td><strong>Shin-Osaka</strong></td><td>2 h 30 min (Nozomi, 2 h 28 min)</td><td>6:00 (Nozomi, at Shin-Osaka 8:28)</td><td>21:09 (Mizuho, at Shin-Osaka 23:37)</td></tr>
<tr><td><strong>Tokyo</strong></td><td>5 h</td><td>6:00 (Nozomi, at Tokyo 10:57)</td><td>19:00 (Nozomi, at Tokyo 23:45)</td></tr>
<tr><td><strong>Kumamoto</strong></td><td>30 to 40 min (Mizuho, 32 min)</td><td>6:10 (Tsubame, at Kumamoto 7:00)</td><td>23:01 (Sakura, at Kumamoto 23:49)</td></tr>
<tr><td><strong>Kagoshima-Chuo</strong></td><td>1 h 20 min to 1 h 40 min (Mizuho, 1 h 23 min)</td><td>6:10 (Tsubame, at Kagoshima-Chuo 8:03)</td><td>22:20 (Mizuho, at Kagoshima-Chuo 23:44)</td></tr>
<tr><td><strong>Nagasaki</strong> (Relay Kamome, change at Takeo-Onsen)</td><td>1 h 25 min</td><td>6:00 (at Nagasaki 7:33)</td><td>22:11 (at Nagasaki 23:44)</td></tr>
<tr><td><strong>Beppu</strong> (limited express Sonic)</td><td>1 h 54 min</td><td>6:21 (at Beppu 8:33)</td><td>22:06 (at Beppu 0:25)</td></tr>
</tbody></table></div>
<ul>
<li><strong>Kodama</strong> (stops everywhere): to Hiroshima about 1 h 31 min. Later Kodama go only as far as Shin-Shimonoseki or Kokura.</li>
<li><strong>Coming into Hakata late:</strong> the Mizuho that leaves Shin-Osaka about 19:54 arrives about 22:18; the Sakura that leaves Shin-Osaka about 20:20 arrives about 22:59.</li>
<li><strong>Busy days:</strong> some Nozomi run with all seats reserved on stated peak days (for example 25 December to 5 January).</li>
<li><strong>Kumamoto:</strong> the Kyushu Shinkansen, about 32 minutes on a Mizuho, 38 on a Sakura. Our <a href="/blog/kumamoto">Kumamoto day trip guide</a> has the trams, Kumamoto Castle, Suizenji and getting to Mount Aso.</li>
<li><strong>Nagasaki:</strong> the limited express Relay Kamome to Takeo-Onsen connects with the Kamome on the Nishi-Kyushu Shinkansen &ldquo;on the same platform at Takeo-Onsen Station&rdquo;. Roughly one an hour, more at peak times. Our <a href="/blog/nagasaki-day-trip">Nagasaki day trip guide</a> has the tram, the Peace Park, Glover Garden and Gunkanjima.</li>
<li><strong>Beppu and Oita:</strong> the limited express Sonic leaves at about :00 and :20 past each hour through the day, via Kokura; the faster ones take just under 2 hours to Beppu. Our <a href="/blog/beppu-hells">Beppu Hells guide</a> has the seven hells, the ticket for all of them and the buses from Beppu Station.</li>
<li><strong>Dazaifu:</strong> not on these trains. Take the Tabito bus from Hakata Bus Terminal (1F, stop 11), or the subway to Tenjin and the Nishitetsu train. Our <a href="/blog/dazaifu">Dazaifu day trip guide</a> has the fares, the last trains back and New Year at the shrine.</li>
<li><strong>Coming from Hiroshima?</strong> Our <a href="/blog/hiroshima-station-guide">Hiroshima Station guide</a> has the trams, the airport bus and the last trains there.</li>
<li><strong>Coming from Osaka?</strong> Our <a href="/blog/osaka-to-fukuoka">Osaka to Fukuoka guide</a> compares the trains and tickets from Shin-Osaka, the first and last trains both ways, and how to stop at Hiroshima on the way.</li>
</ul>

<h3>The Japan Rail Pass on Nozomi and Mizuho</h3>
<ul>
<li>The Japan Rail Pass &ldquo;is not valid for any seats, reserved or non-reserved, on NOZOMI and MIZUHO trains&rdquo; on the Tokaido, Sanyo and Kyushu Shinkansen. Take a <strong>Hikari, Sakura, Kodama or Tsubame</strong>. The last train to Shin-Osaka the pass covers without an extra ticket was a Hikari at about 20:52 (Shin-Osaka about 23:32).</li>
<li><strong>Or buy the extra ticket:</strong> with a valid pass, the [ONLY WITH JAPAN RAIL PASS] NOZOMI MIZUHO Ticket lets you ride a Nozomi or Mizuho for the section on the ticket.</li>
</ul>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>NOZOMI MIZUHO Ticket</th><th>Adult</th><th>Child</th></tr></thead>
<tbody>
<tr><td><strong>Hakata to Hiroshima</strong></td><td>3,400 yen</td><td>1,700 yen</td></tr>
<tr><td><strong>Hakata to Shin-Osaka</strong></td><td>4,960 yen</td><td>2,480 yen</td></tr>
<tr><td><strong>Hakata to Kyoto</strong></td><td>5,390 yen</td><td>2,690 yen</td></tr>
<tr><td><strong>Hakata to Tokyo</strong></td><td>8,140 yen</td><td>4,070 yen</td></tr>
<tr><td><strong>Hakata to Kumamoto</strong></td><td>2,890 yen</td><td>1,440 yen</td></tr>
<tr><td><strong>Hakata to Kagoshima-Chuo</strong></td><td>5,150 yen</td><td>2,570 yen</td></tr>
</tbody></table></div>
<ul>
<li>Tax included (Japan Rail Pass site, checked 30 Nov 2026). &ldquo;This ticket cannot be used on sections where the Nozomi or Mizuho train does not stop.&rdquo;</li>
<li><strong>Nagasaki:</strong> the pass covers the Kamome on the Nishi-Kyushu Shinkansen (no Green Cars on the Kamome); &ldquo;DX Green&rdquo; seats on JR Kyushu trains such as the Relay Kamome need a separate charge and surcharge.</li>
<li>The JR Kyushu Jet Ferry between Hakata and Busan (Korea) is not covered.</li>
<li><strong>JR West&rsquo;s Kansai-Hiroshima Area Pass</strong> does not reach Hakata: it lists the Sanyo Shinkansen between Hiroshima and Hakata under trains it cannot be used on.</li>
</ul>

<h3>Other tickets</h3>
<ul>
<li><strong>JR West&rsquo;s Sanyo Shinkansen One-way Ticket</strong> (&ldquo;Save on Shinkansen tickets between Shin-Osaka and Hakata!&rdquo;): for foreign passport holders with &ldquo;Temporary Visitor&rdquo; status, sold as an e-ticket by select overseas travel agencies only, &ldquo;not available for purchase within Japan&rdquo;. Osaka city area to Kokura or Hakata adult 10,900 yen, child 5,450 yen; Hiroshima city area to Hakata 6,300 yen and 3,150 yen. Reserve seats at a ticket machine or ticket office. Its page does not say which train types are included.</li>
<li><strong>JR Kyushu Rail Pass</strong> (All Kyushu, Northern and Southern Kyushu): <strong>not confirmed.</strong> JR Kyushu&rsquo;s own site could not be read when we checked, so we give no prices, lengths or rules. Check with JR Kyushu, or ask at the Hakata Station General Information Center or a JR ticket office before you buy.</li>
<li><strong>Normal Shinkansen fares</strong> (without a pass) were not on the pages we could read: ask at a JR ticket office (Midori-no-madoguchi), or check a reserved-seat ticket machine.</li>
</ul>
""" + sources(["jrktt", "jrproute", "jrpveh", "jrpnozomi", "jrwoneway", "jrwkh", "jrmap", "gfto"], "Times were read for one weekday: check the timetable for your train.")

YATAI = """<h2 id="yatai">Yatai: Fukuoka&rsquo;s food stalls</h2>
<p>The full step-by-step, what to order and the subway to each area are in our <a href="/blog/fukuoka-yatai">Fukuoka yatai guide</a>; the short version for the station is below.</p>
<p>Fukuoka City counts about 100 yatai, open-air food stalls on roads and in parks, and says Fukuoka has the most of any city in Japan. The city sets rules for them, and some of those rules help you as a guest.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Area</th><th>What to expect</th></tr></thead>
<tbody>
<tr><td><strong>Nakasu</strong></td><td>&ldquo;Often thronged with lines of locals and tourists alike&rdquo;; about 10 stalls in north Nakasu too</td></tr>
<tr><td><strong>Tenjin</strong></td><td>&ldquo;Roughly half of all the yatai in Fukuoka&rdquo;; go early, around 18:00, to get a seat</td></tr>
<tr><td><strong>Nagahama</strong></td><td>&ldquo;The birthplace of the Nagahama style of tonkotsu ramen&rdquo;</td></tr>
</tbody></table></div>
<h3>When they open</h3>
<ul>
<li>&ldquo;Some stalls open as early as 6:00 p.m. but most stalls open between 6:30 p.m. and 7:00 p.m. Most of the stalls close around midnight.&rdquo; The city allows them from 17:00 to 4:00, setting up and packing away included.</li>
<li>No fixed days off: many close now and then, and a stall may not open in stormy or rainy weather, or if the owner is unwell.</li>
</ul>
<h3>Paying</h3>
<ul>
<li><strong>Bring cash:</strong> &ldquo;Most yatai only accept cash. Only about 10% of stalls accept credit cards.&rdquo;</li>
<li>Most do not charge a cover charge or serve a set starter you must pay for, but some bar-style yatai do. Pay when you leave.</li>
</ul>
<h3>What the city&rsquo;s rules mean for you</h3>
<ul>
<li><strong>Prices must be shown</strong> where customers can easily see them. For dishes priced by the day&rsquo;s market, the stall must show that day&rsquo;s price: writing &ldquo;market price&rdquo; is not allowed. The city suggests checking the prices, and how the starter (otoshi) and ordering work, before you sit down.</li>
<li><strong>No raw food</strong>, and no takeaway or delivery.</li>
<li><strong>No toilets at the stalls:</strong> each stall must have a toilet it can send you to, so ask the staff where the nearest one is.</li>
<li>City staff patrol the stalls and publish how well each one keeps the rules.</li>
</ul>
<h3>Yatai manners</h3>
<ul>
<li>Groups of 2 or 3 are best; going alone is fine. Few stalls take bookings.</li>
<li>If there is a queue, join the end of it.</li>
<li>Order at least one drink and one dish each: the city&rsquo;s guide calls it polite.</li>
<li>Leave big bags in a locker or at your hotel: the stalls are small. Our <a href="#at-the-station">lockers list</a> has the ones in the station.</li>
</ul>
<h3>Help choosing</h3>
<ul>
<li>The city&rsquo;s <strong>yatai concierge</strong> recommends stalls to overseas visitors at the tourist information in the airport&rsquo;s international terminal, 1F. The airport gives its hours as 8:00 to 21:00, which may change with flights (the city&rsquo;s own pages give 8:00 to 20:00 and 8:00 to 21:30).</li>
<li>In the station, ask at the Hakata Station General Information Center (1F, central concourse).</li>
<li>The yatai rules and manners are also in the <a href="/hakata-pocket?src=art_hakata#yatai">Pocket Guide&rsquo;s Yatai tab</a>, offline.</li>
</ul>
""" + sources(["gfyatai", "cityyatai", "cityconc", "cityplots", "airinfo"], "Stalls open and close at short notice.")

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Hakata Station Pocket Guide: no app, works offline</h3>
<p>Which gate, the subway and the cashless bus to the airport, the Shinkansen and the JR Pass, lockers, cash, Wi-Fi, the yatai rules and Japanese phrases for staff and stall owners, on one page that works with no signal. Add the Hakata Station Pocket Guide to your Home Screen first. Then open it from the icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/hakata-pocket?src=art_hakata" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Open the Hakata Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>"""

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 30 November 2026 against JR West, JR Kyushu&rsquo;s timetable, the Japan Rail Pass site, Fukuoka City Subway, Fukuoka City and its official tourist guide, Fukuoka Airport, Nishitetsu and JR Hakata City. Where an official page did not tell us something (the JR Kyushu Rail Pass, the tourist office&rsquo;s hours, the exact subway fare from the airport, where the ATMs are, JR lost property, normal Shinkansen fares, the bus terminal&rsquo;s floors, the airport bus&rsquo;s journey time) we say so and tell you who to ask, instead of guessing. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>30 Nov 2026:</strong> first version: the station&rsquo;s two sides and tracks, lockers and help at the station, Fukuoka Airport, getting around, the Shinkansen and the JR Pass, and the yatai rules.</li>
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
    + _card("Hiroshima Station Guide 2026", "The tram from the station to the Peace Park and the Atomic Bomb Dome, the Shinkansen, the airport bus and lockers.", "/blog/hiroshima-station-guide", "Station Guide")
    + _card("Osaka to Hiroshima 2026", "Shinkansen times, the JR Pass on Nozomi and Mizuho, and a day trip or a night in Hiroshima.", "/blog/osaka-to-hiroshima", "Route Guide")
    + _card("Hiroshima to Miyajima 2026", "Platform 1 to Miyajimaguchi, the two ferries, the visitor tax, the floating torii and the last boats back.", "/blog/hiroshima-to-miyajima", "Island Guide")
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
<div id="psPocketBar" role="region" aria-label="Hakata Station Pocket Guide">
<div class="t"><b>Get the Hakata Station Pocket Guide</b><span>No app, no sign-up. Works offline in the station.</span></div>
<a class="go" href="/hakata-pocket?src=bar">Get it</a>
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

# ---- GetYourGuide box: tours and tickets for a search on Fukuoka (partner D7IXONS, its own cmp so clicks can be told apart).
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

GYG_Q = "fukuoka"
GYG_CMP = "ps-hakata-station-gyg"
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-hakata-station").replace("__HEAD__", "Tours and tickets in Fukuoka")
           .replace("__BLURB__", "Popular tours and tickets in Fukuoka, as listed by our partner. Check what is included, and the meeting point, before you book.")
           .replace("__MORE__", "See more tours and tickets in Fukuoka")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", "Fukuoka").replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (owner-approved list, 30 Nov 2026). Our own words, no partner name;
#      outside the box, so the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-hakata-station-picks"
#      Takachiho Gorge and Mt Aso first (2 Dec 2026, owner: GetYourGuide's best-seller list for Japan names it their top
#      seller out of Fukuoka); each pick keeps its own cmp number, so the older links' tags do not change.
GYG_PICKS = [(3, "Takachiho Gorge and Mt Aso day trips", "takachiho aso day trip from fukuoka"),
             (1, "Yatai food tours in Fukuoka", "fukuoka yatai food tour"),
             (2, "Dazaifu day trips from Fukuoka", "dazaifu day trip from fukuoka")]
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">Popular from Fukuoka</strong> (partner link): %s</p>') % (
    GYG_PICKS_PID, " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-hakata-station-%d" % (quote(q), GYG_PARTNER, n)), lab)
        for n, lab, q in GYG_PICKS))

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
for _o, _n in (('data-ps-placement="jw-shinkansen-osaka"', 'data-ps-placement="jw-shinkansen-hakata-station"'),
               (_RN % "Shin-Osaka Station", _RN % "Hakata Station"),
               (_RN % "Tokyo" + _RN % "Hiroshima", _RN % "Hiroshima" + _RN % "Shin-Osaka"),
               ('Shinkansen to Tokyo, Nagoya, Hiroshima and Hakata leave from Shin-Osaka Station. ',
                'Shinkansen to Hiroshima, Shin-Osaka and Tokyo, and the Kyushu Shinkansen to Kumamoto and Kagoshima-Chuo, leave from Hakata Station&rsquo;s tracks 11 to 16. ')):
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


# 2 Dec 2026 (owner): the first transfer partner's own city list has no Fukuoka, so the second partner's search widget in the
# same frame (tools/transfer_box.py), the owner's code with Sub ID hakata-station-guide ("Fukouka" in the code corrected).
from transfer_box import transfer_box
PICKUPS = transfer_box("kiwitaxi-hakata-station", "Your Driver at Fukuoka Airport, to Your Fukuoka Hotel",
    "https://tpwdg.com/content?currency=USD&amp;trs=508747&amp;shmarker=711400.hakata-station-guide&amp;language=en&amp;from=Fukuoka%20airport"
    "&amp;to=Fukuoka&amp;theme=4&amp;powered_by=false&amp;campaign_id=1&amp;promo_id=1486")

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
    '<p>Hakata Station is Fukuoka&rsquo;s main station: the end of the Sanyo Shinkansen from Osaka and Hiroshima, the start of the Kyushu Shinkansen to Kumamoto and Kagoshima, '
    'and two subway stops from Fukuoka Airport. This guide puts the official facts in one place: which gate and which track, lockers and help in the station, '
    'the airport, getting around, the Shinkansen and the Japan Rail Pass, and the city&rsquo;s rules for its yatai food stalls.</p>',
    toc_html,
    QUICK,
    LAYOUT,
    STATION,
    airalo,
    STATION2,
    AIRPORT,
    PICKUPS,
    AROUND,
    SHINKANSEN,
    JB_BOX,
    YATAI,
    GYG_BOX,
    GYG_PICKS_ROW,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Planning more of Japan?</strong> Our <a href="/blog/japan-travel-packing-guide">Japan travel and packing guide</a> covers what to pack, rail passes, etiquette and a budget breakdown. '
    'Heading east by Shinkansen? See our <a href="/blog/hiroshima-station-guide">Hiroshima Station guide</a> and <a href="/blog/osaka-station-guide">Shin-Osaka and Osaka Station guide</a>.\n</div>',
    "<!-- FIRST-HAND NOTES: add notes and photos from a visit to Hakata Station here -->",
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
           'read on 30 November 2026. Timetables, fares and opening hours change, so check on the day.</p>\n'
           + '<details class="ps-srcbox"><summary>Show all %d official sources</summary>\n<ul class="ps-sources">\n' % len(_src_keys)
           + "".join("<li>%s</li>\n" % esc(SRC[k]) for k in _src_keys) + "</ul></details>")
_faq = BODY.index('<h2 id="faq">')
BODY = BODY[:_faq] + SOURCES + "\n\n" + BODY[_faq:]
# hero button: a quiet way into the Pocket Guide from the top of the article (as w71)
HERO_CTA = ('        <div style="margin:48px 0 0;text-align:center;">'
            '<a href="/hakata-pocket?src=hero" onclick="try{window.gtag&&gtag(\'event\',\'pocket_prompt\',{event_category:\'engagement\',action:\'open_hero\',page_path:location.pathname});}catch(e){}" '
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
    __import__("hero_scene").scene("yatai"),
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


_vis = re.sub(r"<script[^>]*>.*?</script>", "", page, flags=re.S)
for _bad in ("Sapporo", "sapporo-pocket", "Odori", "Genbaku", "minamoa", "Hiroden", "limousine", "hiroshima-pocket", "Crosta"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover Hiroshima or Sapporo text in the Hakata Station article: %r" % _bad)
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
for _pid in ("jw-shinkansen-hakata-station", "kiwitaxi-hakata-station", "gyg-hakata-station",
             "gyg-hakata-station-picks", "airalo-hakata-station", "hakata-station-luggage"):
    if len(re.findall(r'(?<!\[)data-ps-placement="%s"' % re.escape(_pid), page)) != 1:   # not the box's own querySelector
        die("placement %s not on the page exactly once" % _pid)
if "pickups-hakata-station" in page or "Typical fares" in page:
    die("the first transfer partner's box is back: it does not serve Fukuoka (owner, 2 Dec 2026)")
if page.count('<table class="checklist-table">') < 6:
    die("tables must use class checklist-table")

# ---- Hakata Station Pocket Guide: standalone page + service worker + manifest (works offline once visited)
POCKET_PATH = "/hakata-pocket"
THEME = "#a33a2c"   # lantern red, one colour per guide
GUIDE_ID = "hakata"
AIRPORT_CODE = "FUKUOKA"
GA_ID = "G-0C4Z7VVGPE"
AUTO_INSTALL_SHEET = True   # False = never auto-open the install sheet on first visit (the quiet strip stays)
SPONSOR = None              # one labelled slot under the Find tab. Example:
# SPONSOR = {"id": "acme", "brand": "Acme Hotels", "line": "Rooms near the station", "cta": "See offer", "url": "https://example.com/fukuoka"}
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
    if(/^tel:/i.test(h)){ var d=h.replace(/^tel:/i,'').replace(/[^0-9+]/g,''); var nm={'119':'fire_ambulance','110':'police','+815038162787':'visitor_hotline','+81924744282':'jr_kyushu','+81570077330':'jr_west','+81927347800':'subway','+81570001010':'nishitetsu','+81924316557':'police_box','+81924345100':'taxi','+81570041717':'jr_kyushu_info'}; pgTrack('pg_call',{dest:nm[d]||d,where:whereNow()}); return; }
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

# ---- Find tab: what you need in the station, per side (T1 = the Hakata Gate side, for Tenjin; T2 = the Chikushi Gate
#      side, for the airport). Where an official page did not tell us, the answer says what to do instead of guessing.
_ASK_GIC = "Ask at the Hakata Station General Information Center, 1F, JR Hakata Station central concourse."
_LOCK_ALSO = ("Also: Kooten 9F and 10F, 10:00 to 23:00, 500 to 1,200 yen, cashless only. More lockers on the 1F concourse and the 1F sub-concourse passage; "
              "JR's own lockers in the station: follow the coin locker signs (コインロッカー). Prices as listed by JR Hakata City.")
_INFO = ("Hakata Station General Information Center (Fukuoka City Tourist Information): 1F, JR Hakata Station central concourse. "
         "Staff typically speak Japanese and English. Its hours and phone were not on the official pages we read. "
         "Other counters: Amu Plaza information 1F and 3F, the Amu Est and Deitos service counter (Amu Est 1F), Hakata Hankyu B1F and 1F.")
_CASH = ("Where the station's ATMs are, and when they open, is not confirmed: the subway's Hakata station lists Japan Post Bank, Seven Bank and other bank ATMs, "
         "but not where. " + _ASK_GIC + " Or ask at a subway customer service counter. "
         "At the airport: Seven Bank ATM in the international terminal, 1F, 5:00 to 21:40. Bring cash for the yatai: most take cash only.")
_WIFI = ("JR HAKATA CITY: the building's free Wi-Fi (answer a short survey, agree to the terms). "
         "Fukuoka City Wi-Fi: free at every subway station, no time limit; register once with a name and email address or a social media account, then it works for six months. "
         "JR's map shows free Wi-Fi points in the station.")
_TOILET = ("Nursing rooms: Amu Plaza 6F, 7F, 9F and 10F, Hakata Deitos B1F, Hakata Hankyu 7F, and two inside the station (JR's map). "
           "Accessible toilets: every Amu Plaza floor except 1F, 2F and the rooftop. JR's map marks toilets and wheelchair-accessible toilets in the station. "
           "Wheelchairs, free: Amu Plaza information 1F and 3F, Amu Est 1F, Hakata Hankyu 1F. Pushchairs, free: Amu Plaza 1F and 3F, Hakata Hankyu 1F and 7F.")
_SUB = ("Subway entrances on both sides of the station. Lifts: use the Central Exit (JR concourse to the subway concourse to the platform). "
        "Airport Line: to Fukuoka Airport about 5 min (first about 5:50, last about 0:38), to Tenjin about 6 min. Nanakuma Line from Hakata: about 5:30 to 0:30. "
        "1 Day Pass 640 yen; or tap a contactless card (capped at 640 yen a day). Subway Helpline 092-734-7800, 8:00 to 20:00.")
_TICKETS = ("JR ticket office (Midori-no-madoguchi) and ticket machines: on JR's station map; the office's hours were not confirmed. "
            "JR Kyushu Hakata Station 092-474-4282 (7:30 to 22:00); JR West Shinkansen Hakata Station 0570-077-330 (8:30 to 22:00). "
            "Japan Rail Pass holders: the NOZOMI MIZUHO ticket for a Nozomi or Mizuho, before you board.")
_LOST = ("On the subway: Subway Helpline 092-734-7800 (8:00 to 20:00). "
         "In the station or on a JR train: JR's map shows a Lost & Found counter, but its hours and phone were not confirmed. Ask at a JR ticket gate, "
         "or call JR Kyushu Hakata Station 092-474-4282.")
_POLICE = ("Police boxes on both sides of the station (JR's map). Hakata Station Police Box: 092-431-6557. Emergency: 110 for the police (Help tab).")
_UNWELL = ("Emergency, free, 24 hours, anywhere in Japan: 119 for an ambulance or fire, 110 for the police (Help tab). "
           "Help in English: the Japan Visitor Hotline, 050-3816-2787, 24 hours. Station staff can help you call.")
FINDER_DATA = {
    "terms": [["T1", "Hakata Gate (for Tenjin)"], ["T2", "Chikushi Gate (for the airport)"]],
    "items": [
        ["info", "Tourist information", {"T1": _INFO, "T2": _INFO}],
        ["lockers", "Coin lockers", {
            "T1": "On this side, in Amu Plaza: B1F, 5:30 to 24:00, 500 / 1,000 / 1,200 yen, IC cards OK; 3F near the 3F ticket gate, 9:30 to 21:30, 500 / 800 / 1,000 yen "
                  "(after Amu Plaza closes, reach 3F by the 2F deck). " + _LOCK_ALSO,
            "T2": "On this side, in Hakata Deitos: B1F, 7:00 to 24:00, 500 / 800 / 1,000 yen; Deitos Annex 1F, 24 hours, 500 / 1,000 yen, IC cards OK. " + _LOCK_ALSO,
        }],
        ["subway", "The subway", {"T1": _SUB, "T2": _SUB}],
        ["money", "Cash and ATMs", {"T1": _CASH, "T2": _CASH}],
        ["bus", "Buses", {
            "T1": "Hakata Bus Terminal is on this side: city and highway buses, with an information desk. Its floors, counters and hours were not confirmed: ask at its information desk. "
                  "City buses within Hakata Station, Tenjin, Kuramoto and Yakuin-ekimae: 150 yen. The bus to the airport's international terminal leaves from the other side, the Chikushi Exit.",
            "T2": "Nishitetsu bus stops are on this side, including the bus to the airport's international terminal (from the Chikushi Exit since 26 April 2025): 380 yen by IC card or contactless card, no cash. Board by the middle or rear door and touch your card on and off. "
                  "Hakata Bus Terminal (highway buses) is on the other side, the Hakata Gate.",
        }],
        ["wifi", "Wi-Fi", {"T1": _WIFI, "T2": _WIFI}],
        ["toilet", "Toilets, nursing, wheelchairs", {"T1": _TOILET, "T2": _TOILET}],
        ["tickets", "JR tickets", {"T1": _TICKETS, "T2": _TICKETS}],
        ["luggage", "Bags held or sent on", {
            "T1": "JR Hakata City lists a temporary baggage storage service (JR Kyushu Shoji) and JR's map shows a Baggage Room; hours and prices were not given. " + _ASK_GIC + " "
                  "Sending a bag on: Sagawa counter (Amu Est 1F) or Yamato (inside JR Kyushu Hakata Station), or ask your hotel.",
            "T2": "JR Hakata City lists a temporary baggage storage service (JR Kyushu Shoji) and JR's map shows a Baggage Room; hours and prices were not given. " + _ASK_GIC + " "
                  "Sending a bag on: Sagawa counter (Amu Est 1F) or Yamato (inside JR Kyushu Hakata Station), or ask your hotel.",
        }],
        ["lost", "Lost something", {"T1": _LOST, "T2": _LOST}],
        ["police", "Police box", {"T1": _POLICE, "T2": _POLICE}],
        ["unwell", "Feeling unwell", {"T1": _UNWELL, "T2": _UNWELL}],
    ],
}

POCKET_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Hakata Station Pocket Guide | PackSmart</title>
<meta name="description" content="A simple Hakata Station helper that works offline: which gate, the subway and the cashless bus to Fukuoka Airport, the Shinkansen and the JR Pass, lockers, cash, Wi-Fi and the yatai rules. By PackSmart.">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="__GUIDE_URL__">
<meta name="theme-color" content="#1a1a3e">
<link rel="manifest" href="/hakata-pocket.webmanifest">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/images/hakata-apple-touch-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Hakata">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<script>__PG_BOOT__</script>
<style>__CSS__</style>
</head>
<body>
<header class="top">
<div><strong>Hakata Station Pocket Guide</strong><span class="by">by PackSmart &middot; 30 Nov 2026</span></div>
<div class="status" id="status" role="status">Checking...</div>
</header>
<button type="button" class="inst-strip" id="instStrip" hidden><span class="ico" aria-hidden="true">&#128242;</span><span><b>Add this to your home screen</b><br>so it works with no internet</span><span class="go">How</span></button>
<div class="panels" id="panels">
<section class="panel" id="p-find" role="tabpanel" aria-labelledby="t-find">
<button type="button" class="conn slim" id="domeBtn"><span class="ic" aria-hidden="true">&#9992;&#65039;</span><span class="tx"><b>To Fukuoka Airport</b><small>Subway, about 5 min to the domestic terminal</small></span><span class="go" aria-hidden="true">&rsaquo;</span></button>
<p class="seg-h">Which side of the station are you on?</p>
<div class="seg" id="seg"></div>
<p class="seg-h" style="margin-top:14px">What do you need? <span class="small">Tap one.</span></p>
<div class="pager" id="pager"><div class="track" id="track"><div class="tiles pane" id="tiles"></div><div class="tiles pane off" id="tiles2" aria-hidden="true"></div></div></div>
<p class="hint">Not sure? Ask at the Hakata Station General Information Center, 1F, central concourse.</p>
<div id="sponsor" hidden></div>
<noscript><p class="card">This guide needs JavaScript. Please turn it on, or ask at the General Information Center in the station.</p></noscript>
</section>
<section class="panel" id="p-airport" role="tabpanel" aria-labelledby="t-airport" hidden>
<div class="heroline"><span class="big2">5&nbsp;min</span><span><b>Subway: domestic terminal to Hakata.</b><br>Airport Line, 2 stops. Tenjin about 11 min.</span></div>
<ul class="lastl">
<li class="hot"><span class="tm">Intl</span><span class="wh"><b>Arriving from abroad?</b>No subway at the international terminal: free shuttle from stop 5 (about 10 min), or the bus to Hakata</span></li>
<li><span class="tm q">No cash</span><span class="wh"><b>Bus to Hakata, Chikushi Exit</b>Stops 6 and 7, 380 yen by IC card or contactless card. Board at the front door</span></li>
<li><span class="tm">5:43</span><span class="wh"><b>First subway from the airport</b>Last about 0:35</span></li>
<li><span class="tm">0:38</span><span class="wh"><b>Last subway from Hakata to the airport</b>First about 5:50</span></li>
</ul>
<p class="small" style="text-align:center;margin:0 0 6px">Subway timetable from 1 April 2026. Shuttle about 6:17 to 23:21 from the international terminal.</p>
<div class="tiles" id="airTiles"></div>
<p class="hint">Check the times before you travel.</p>
</section>
<section class="panel" id="p-trains" role="tabpanel" aria-labelledby="t-trains" hidden>
<div class="heroline"><span class="big2">11&ndash;16</span><span><b>Shinkansen tracks.</b><br>JR lines: tracks 1 to 8. Follow the departure boards.</span></div>
<ul class="lastl">
<li><span class="tm">1 h</span><span class="wh"><b>Hiroshima</b>About 1 h on the fastest trains</span></li>
<li><span class="tm">2 h 30</span><span class="wh"><b>Shin-Osaka</b>About 2 h 30 min on a Nozomi</span></li>
<li><span class="tm">5 h</span><span class="wh"><b>Tokyo</b>About 5 h on a Nozomi</span></li>
<li><span class="tm">1 h 25</span><span class="wh"><b>Nagasaki</b>Relay Kamome, change at Takeo-Onsen</span></li>
<li><span class="tm">32 min</span><span class="wh"><b>Kumamoto</b>Kagoshima-Chuo about 1 h 20 to 1 h 40</span></li>
</ul>
<p class="small" style="text-align:center;margin:0 0 6px">Approximate: read from JR Kyushu&rsquo;s timetable for Monday 30 Nov 2026.</p>
<div class="tiles" id="trainTiles"></div>
<p class="hint">Check the departure boards and JR Kyushu&rsquo;s timetable for your train.</p>
</section>
<section class="panel" id="p-yatai" role="tabpanel" aria-labelledby="t-yatai" hidden>
<div class="heroline"><span class="big2">Cash</span><span><b>Most yatai take cash only.</b><br>About 1 stall in 10 takes cards. Pay when you leave.</span></div>
<ul class="lastl">
<li class="hot"><span class="tm">18:30</span><span class="wh"><b>Most open 18:30 to 19:00</b>Some from 18:00. Most close around midnight</span></li>
<li><span class="tm">3</span><span class="wh"><b>Nakasu, Tenjin, Nagahama</b>The three main areas. Tenjin has roughly half</span></li>
<li><span class="tm q">WC</span><span class="wh"><b>No toilets at the stalls</b>Ask the staff for the nearest one</span></li>
<li><span class="tm">1+1</span><span class="wh"><b>One drink and one dish each</b>The polite minimum, says the city&rsquo;s guide</span></li>
</ul>
<div class="tiles" id="yataiTiles"></div>
<p class="hint">Stalls may not open in rain or storms.</p>
<p class="offer" id="toursOffer">Yatai food tours in Fukuoka (partner link, needs internet): <a href="__GYG_POCKET__" target="_blank" rel="nofollow noopener sponsored">see what is on</a></p>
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
<a class="num air" href="tel:+81924744282"><span class="ni" aria-hidden="true">&#128649;</span><span class="nt"><b>JR Kyushu Hakata Station</b><span>092-474-4282</span><small>7:30 to 22:00</small></span></a>
<a class="num air" href="tel:+81570077330"><span class="ni" aria-hidden="true">&#128644;</span><span class="nt"><b>JR West Shinkansen Hakata Station</b><span>0570-077-330</span><small>8:30 to 22:00</small></span></a>
<a class="num air" href="tel:+81927347800"><span class="ni" aria-hidden="true">&#128647;</span><span class="nt"><b>Subway Helpline</b><span>092-734-7800</span><small>Fares, timetables, lost property. 8:00 to 20:00</small></span></a>
<a class="num air" href="tel:+81570001010"><span class="ni" aria-hidden="true">&#128652;</span><span class="nt"><b>Nishitetsu buses</b><span>0570-00-1010</span><small>6:00 to midnight</small></span></a>
<a class="num air" href="tel:+81924316557"><span class="ni" aria-hidden="true">&#128659;</span><span class="nt"><b>Hakata Station Police Box</b><span>092-431-6557</span></span></a>
<a class="num air" href="tel:+81924345100"><span class="ni" aria-hidden="true">&#128661;</span><span class="nt"><b>Fukuoka City Taxi Association</b><span>092-434-5100</span><small>Weekdays 9:00 to 17:00. Japanese only</small></span></a>
</div>
<div class="tiles hnav" id="hnav2"></div>
</div>
</div></div>
<div class="quiet"><div class="card slim" id="shareCard" hidden><div class="row"><div><h2>Helping someone travel?</h2><p>Send them this guide for offline use.</p></div><button type="button" class="big" id="shareBtn">Send it</button></div></div>
<div class="card slim install" id="install"><div class="row"><div><h2>Keep this on your phone</h2><p>Add it to your home screen. Works offline.</p><p class="small" id="instDesk">Open this page on your phone, then add it to your home screen.</p></div><div id="instHow" hidden><button type="button" class="big" id="instBtn">Show me</button></div></div></div>
<p class="small">Details come from JR West, JR Kyushu&rsquo;s timetable, the Japan Rail Pass site, Fukuoka City Subway, Fukuoka City and its official tourist guide, Fukuoka Airport, Nishitetsu and JR Hakata City, checked 30 November 2026. Timetables and hours change. If you cannot find something, ask at the Hakata Station General Information Center (1F, central concourse). Found something out of date? <a href="/contact">Tell us</a> (needs internet). We count anonymous taps to improve this guide: no name, no account. <a href="/privacy-policy">Privacy</a> &middot; <a href="#" id="pgOpt">Turn off counting</a>. The full guide is at <a href="__GUIDE_URL__">packsmartapp.com</a> (needs internet).</p></div>
</section>
</div>
<nav class="tabs" role="tablist" aria-label="Sections">
<button type="button" role="tab" id="t-find" data-tab="find" aria-selected="true"><span aria-hidden="true">&#128269;</span>Find</button>
<button type="button" role="tab" id="t-airport" data-tab="airport" aria-selected="false"><span aria-hidden="true">&#9992;&#65039;</span>Airport</button>
<button type="button" role="tab" id="t-trains" data-tab="trains" aria-selected="false"><span aria-hidden="true">&#128644;</span>Trains</button>
<button type="button" role="tab" id="t-yatai" data-tab="yatai" aria-selected="false"><span aria-hidden="true">&#127982;</span>Yatai</button>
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
  var ICON={info:'\\u2139\\uFE0F',lockers:'\\uD83D\\uDCE6',subway:'\\uD83D\\uDE87',money:'\\uD83D\\uDCB4',bus:'\\uD83D\\uDE8C',wifi:'\\uD83D\\uDCF6',toilet:'\\uD83D\\uDEBB',tickets:'\\uD83C\\uDFAB',luggage:'\\uD83E\\uDDF3',lost:'\\uD83D\\uDCF1',police:'\\uD83D\\uDE93',unwell:'\\uD83C\\uDFE5'};
  var SHORT={info:'Tourist information',lockers:'Coin lockers',subway:'The subway',money:'Cash and ATMs',bus:'Buses',wifi:'Wi-Fi',toilet:'Toilets, nursing',tickets:'JR tickets',luggage:'Bags held or sent',lost:'Lost something',police:'Police box',unwell:'Feeling unwell'};
  var term='ALL', lastTile=null;
  try{ var s=localStorage.getItem('hktTerm'); if(s&&/^(ALL|T1|T2)$/.test(s)) term=s; }catch(e){}
  function $(id){return document.getElementById(id);}
  /* side selector */
  var seg=$('seg');
  function segBtn(id,html,cls){
    var b=document.createElement('button'); b.type='button'; b.setAttribute('data-t',id); if(cls) b.className=cls;
    b.innerHTML=html; b.addEventListener('click',function(){ term=id; try{localStorage.setItem('hktTerm',id);}catch(e){} paintSeg(); }); return b;
  }
  var CAP={T1:['For Tenjin','Hakata Gate'],T2:['For the airport','Chikushi Gate']};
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
  var LIST=['info','lockers','subway','money','bus','wifi','toilet','tickets','luggage','lost','police','unwell'].map(function(id){ return item(id); });
  LIST.forEach(function(it,n){
    var b=document.createElement('button'); b.type='button'; b.className='tile c'+(n%3); b.setAttribute('data-id',it[0]);
    var ic=document.createElement('span'); ic.className='ic'; ic.setAttribute('aria-hidden','true'); ic.textContent=ICON[it[0]]||'\\u2022';
    var tx=document.createElement('span'); tx.className='tx'; tx.textContent=SHORT[it[0]]||it[1];
    b.appendChild(ic); b.appendChild(tx);
    b.addEventListener('click',function(){ openSheet(it,b); });
    (n<MAIN?tiles:tiles2).appendChild(b);
    if(n===MAIN-1){ tiles.appendChild(pill('pgnext','\\u2192','More','Bags, lost property, police, feeling unwell',function(){ slideTo(1); })); }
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
  var NONE='We did not find this on the official pages. Ask station staff, or the Hakata Station General Information Center, 1F, central concourse.';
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
  /* Airport tab */
  function airDomHTML(){
    return '<p class="n2">Subway <b>Airport Line</b> from Fukuoka-kuko (Airport) station: <b>Hakata</b> about 5 min, <b>Tenjin</b> about 11 min.</p>'
      +'<ul class="pl"><li>The subway station is joined by escalator to the <b>south side</b> of the domestic terminal. Ticket gate in the <b>B2F Access Hall</b>: from arrivals head right, then the South Elevator or the escalators.</li>'
      +'<li>Trains every 3 to 6 min at rush hour, 6 to 8 min in the day.</li>'
      +'<li><b>First and last</b> from the airport: about 5:43 and 0:35. From Hakata to the airport: about 5:50 and 0:38.</li>'
      +'<li>Coin lockers and a Seven Bank ATM at the airport subway station.</li></ul>'
      +src('Fukuoka Airport and Fukuoka City Subway')+more('#airport');
  }
  function airIntlHTML(){
    return '<p class="n2">No subway at the international terminal. Take the <b>free shuttle bus from stop 5</b> to the domestic terminal: about 10 min.</p>'
      +'<ul class="pl"><li>Exit through the arrival gate to stop 5; get off at the next stop, the domestic terminal&rsquo;s South Bus Boarding Area, near the subway entrances.</li>'
      +'<li>From the international terminal: first about 6:17, every 6 to 7 min, last about 23:21. Back from the domestic terminal: about 6:00 to 23:19.</li>'
      +'<li>Times are estimates. All shuttle buses have wheelchair ramps.</li></ul>'
      +src('Fukuoka Airport')+more('#airport');
  }
  function airBusHTML(){
    return '<p class="n2">Bus from the international terminal, stops 6 and 7, to <b>Hakata Station, Chikushi Exit</b>: <b>380 yen, no cash.</b></p>'
      +'<ul class="pl"><li>A <b>fully cashless trial</b>: pay with a transit IC card or a contactless credit card. The fare is 400 yen less the 20-yen card discount. At the airport, board at the front door and pay as you get on.</li>'
      +'<li>From Hakata: the Chikushi Exit (since 26 April 2025). Board by the middle or rear door; touch your card when you get on and off.</li>'
      +'<li>Journey time and first and last buses were not on Nishitetsu&rsquo;s page: ask at the airport&rsquo;s tourist information (international terminal 1F, 8:00 to 21:00).</li>'
      +'<li>Only cash? Take the free shuttle and the subway.</li></ul>'
      +src('Nishitetsu')+more('#airport');
  }
  function airTenjinHTML(){
    return '<ul class="pl"><li><b>Subway</b> from the domestic terminal: about 11 min to Tenjin.</li>'
      +'<li><b>Airport Express bus</b> between the international terminal (stand 8) and the Nishitetsu Tenjin Expressway Bus Terminal (stand 6), no stops on the way. Adult 500 yen (480 with an IC card), child 250 yen. <b>No credit cards.</b></li>'
      +'<li>From Tenjin to the airport by subway: take a train for <b>Fukuoka-kuko</b>, not Kaizuka; they share the platforms.</li></ul>'
      +src('Nishitetsu and Fukuoka City Subway')+more('#airport');
  }
  function airFareHTML(){
    return '<p class="n2">Subway fares go by distance: <b>210 to 380 yen</b> for adults, 110 to 190 yen for children.</p>'
      +'<ul class="pl"><li>The exact airport to Hakata fare was not confirmed: check the chart above the ticket machines (press English), or tap a contactless card at the gate.</li>'
      +'<li><b>Contactless cards</b> (Visa, Mastercard, JCB, Amex, Diners, Discover, UnionPay): all lines, no registration, <b>capped at 640 yen a day</b> on the same card and device.</li>'
      +'<li><b>1 Day Pass:</b> 640 yen (child 320), from any ticket machine, valid on the day you buy it.</li>'
      +'<li><b>HAYAKAKEN</b> IC card: 1,000 to 10,000 yen with a 500-yen deposit; works on IC-mark trains and buses across Japan.</li></ul>'
      +src('Fukuoka City Subway')+more('#getting-around');
  }
  function airInfoHTML(){
    return '<ul class="pl"><li><b>Tourist information:</b> international terminal, 1F, before security, 8:00 to 21:00 (may change with flights). All of Kyushu, maps and brochures, and the city&rsquo;s <b>yatai concierge</b>.</li>'
      +'<li><b>ATM:</b> Seven Bank, international terminal 1F, before security, 5:00 to 21:40. More in the domestic terminal (Seven Bank 1F and 2F, Japan Post Bank B1F and 2F).</li>'
      +'<li>Currency exchange counters in the international terminal.</li></ul>'
      +src('Fukuoka Airport')+more('#airport');
  }
  function airTaxiHTML(){
    return '<ul class="pl"><li>The basic fare for a standard taxi in Fukuoka is <b>590 yen</b> (city guide).</li>'
      +'<li>Taxis may not always take cards: keep some cash.</li>'
      +'<li>Fukuoka City Taxi Association: <a href="tel:+81924345100">092-434-5100</a>, weekdays 9:00 to 17:00, Japanese only.</li></ul>'
      +src('Fukuoka City official tourist guide')+more('#airport');
  }
  function passHTML(){
    return '<p class="n2"><b>Fukuoka Tourist City Pass:</b> one day of buses, trains, subways and ferries. City 2,500 yen (child 1,250); with Dazaifu 2,800 yen (child 1,400).</p>'
      +'<ul class="pl"><li>Overseas visitors on a short-stay visa only: show your passport to buy it. Not on the Dazaifu Liner Bus &ldquo;Tabito&rdquo;.</li>'
      +'<li>Sold at the Hakata Bus Terminal, the Hakata Station General Information Center, the subway customer service centres at Hakata and Tenjin, and the airport bus terminals.</li>'
      +'<li><b>City buses:</b> 150 yen (child 80) within Hakata Station, Kuramoto, Tenjin and Yakuin-ekimae, and to Canal City Hakata. Some buses take only cash or IC cards.</li></ul>'
      +src('Fukuoka City official tourist guide and Nishitetsu')+more('#getting-around');
  }
  /* Trains tab */
  function shinHTML(){
    return '<p class="n2">From Hakata, first and last, <b>about</b> (Monday 30 Nov 2026):</p>'
      +'<ul class="pl"><li><b>Hiroshima:</b> first 6:00 (Nozomi), last 21:52 (Sakura, at 23:01).</li>'
      +'<li><b>Shin-Osaka:</b> first 6:00 (at 8:28), last 21:09 (Mizuho, at 23:37). Last with a JR Pass and no extra ticket: Hikari 20:52 (at 23:32).</li>'
      +'<li><b>Tokyo:</b> first 6:00 (at 10:57), last 19:00 (Nozomi, at 23:45).</li>'
      +'<li><b>Kumamoto:</b> 6:10 to 23:01. <b>Kagoshima-Chuo:</b> 6:10 to 22:20 (at 23:44).</li>'
      +'<li>One weekday&rsquo;s timetable: weekends and holidays can differ. Check before you rely on a time.</li></ul>'
      +src('JR Kyushu')+more('#shinkansen');
  }
  function jrpHTML(){
    return '<p class="n2">The Japan Rail Pass is <b>not valid on Nozomi or Mizuho</b>. Take a <b>Hikari, Sakura, Kodama or Tsubame</b>.</p>'
      +'<ul class="pl"><li><b>Or buy the extra ticket</b> before you board: [ONLY WITH JAPAN RAIL PASS] NOZOMI MIZUHO Ticket. From Hakata: Hiroshima 3,400 yen, Shin-Osaka 4,960, Kyoto 5,390, Tokyo 8,140, Kumamoto 2,890, Kagoshima-Chuo 5,150 (adult).</li>'
      +'<li>Not valid where the Nozomi or Mizuho does not stop.</li>'
      +'<li><b>25 Dec 2026 to 5 Jan 2027, and 9 to 11 Jan 2027:</b> every seat on every Nozomi is reserved. Book a seat before you board (JR Central and JR West, checked 1 December 2026).</li>'
      +'<li>Covers the <b>Kamome</b> to Nagasaki; DX Green seats cost extra. Not the Hakata to Busan ferry.</li>'
      +'<li>JR West&rsquo;s Kansai-Hiroshima Area Pass does not reach Hakata.</li></ul>'
      +src('the Japan Rail Pass site and JR West')+more('#shinkansen');
  }
  function kyushuHTML(){
    return '<p class="n2"><b>Kyushu Shinkansen</b>, tracks 11 and 15 (30 Nov 2026):</p>'
      +'<ul class="pl"><li><b>Kumamoto:</b> about 32 min on a Mizuho, 38 min on a Sakura; the Tsubame stops everywhere.</li>'
      +'<li><b>Kagoshima-Chuo:</b> about 1 h 23 min (Mizuho) to 1 h 41 min (Sakura).</li>'
      +'<li>Japan Rail Pass: Sakura and Tsubame yes; Mizuho only with the extra ticket.</li></ul>'
      +src('JR Kyushu')+more('#shinkansen');
  }
  function nagaHTML(){
    return '<p class="n2"><b>Relay Kamome</b> (tracks 4 or 6) to <b>Takeo-Onsen</b>, then the <b>Kamome</b> on the same platform to Nagasaki: about <b>1 h 25 min</b>.</p>'
      +'<ul class="pl"><li>Roughly one an hour. First about 6:00 (Nagasaki 7:33), last about 22:11 (Nagasaki 23:44).</li>'
      +'<li>The Japan Rail Pass covers it; DX Green seats cost extra.</li></ul>'
      +src('JR Kyushu and the Japan Rail Pass site')+more('#shinkansen');
  }
  function beppuHTML(){
    return '<p class="n2">Limited express <b>Sonic</b> (tracks 2 or 3), via Kokura: about <b>1 h 54 min</b> to Beppu on the faster trains.</p>'
      +'<ul class="pl"><li>About :00 and :20 past each hour. First about 6:21 (Beppu 8:33), last about 22:06 (Beppu 0:25).</li></ul>'
      +src('JR Kyushu')+more('#shinkansen');
  }
  function krpHTML(){
    return '<p class="n2"><b>JR Kyushu Rail Pass: not confirmed.</b></p>'
      +'<ul class="pl"><li>JR Kyushu&rsquo;s own site could not be read when we checked, so we give no prices, lengths or rules.</li>'
      +'<li>Ask at the Hakata Station General Information Center (1F, central concourse) or a JR ticket office before you buy.</li>'
      +'<li>Normal Shinkansen fares were not confirmed either: ask at the JR ticket office (Midori-no-madoguchi).</li></ul>'
      +src('JR Kyushu (site not readable on 30 Nov 2026)')+more('#shinkansen');
  }
  function floorsHTML(){
    return '<ul class="pl"><li><b>Tracks 1 to 8:</b> JR lines (For Kumamoto/Saga, For Kita-Kyushu/Shimonoseki).</li>'
      +'<li><b>Tracks 11 to 16:</b> Shinkansen (For Tokyo/Shin-Osaka, For Kagoshima-Chuo).</li>'
      +'<li><b>Gates:</b> Central and North ticket gates; Shinkansen Central and Hikari Square gates; two transfer gates between the Shinkansen and JR lines.</li>'
      +'<li><b>Hakata Gate</b> (博多口): Tenjin, the bus terminal, Amu Plaza. <b>Chikushi Gate</b> (筑紫口): Deitos, the bus to the international terminal.</li></ul>'
      +src('JR West')+more('#layout');
  }
  /* Yatai tab */
  function yRulesHTML(){
    return '<p class="n2">Fukuoka City&rsquo;s rules that help you:</p>'
      +'<ul class="pl"><li><b>Prices must be shown</b> where you can see them. For dishes priced by the market, the day&rsquo;s price must be shown: &ldquo;market price&rdquo; is not allowed.</li>'
      +'<li>Check the prices, and how the starter (otoshi) and ordering work, before you sit down.</li>'
      +'<li><b>No raw food</b>, no takeaway, no delivery.</li>'
      +'<li>Each stall must have a toilet it can send you to.</li></ul>'
      +src('Fukuoka City')+more('#yatai');
  }
  function yMannersHTML(){
    return '<ul class="pl"><li>Groups of 2 or 3 are best; alone is fine. Few stalls take bookings.</li>'
      +'<li>Queue? Join the end.</li>'
      +'<li>Order <b>at least one drink and one dish each</b>.</li>'
      +'<li>Leave big bags in a locker or at your hotel (Find tab: Coin lockers).</li>'
      +'<li><b>Pay when you leave.</b></li></ul>'
      +src('Fukuoka City official tourist guide')+more('#yatai');
  }
  function yWhereHTML(){
    return '<ul class="pl"><li><b>Nakasu:</b> often busy, with queues of locals and visitors.</li>'
      +'<li><b>Tenjin:</b> roughly half of all the yatai. Go early, around 18:00, for a seat.</li>'
      +'<li><b>Nagahama:</b> the birthplace of Nagahama-style tonkotsu ramen.</li>'
      +'<li>About 100 yatai in all, on roads and in parks.</li></ul>'
      +src('Fukuoka City official tourist guide and Fukuoka City')+more('#yatai');
  }
  function yHoursHTML(){
    return '<ul class="pl"><li>Most open <b>18:30 to 19:00</b> (some from 18:00) and close <b>around midnight</b>.</li>'
      +'<li>No fixed days off: many close now and then, and some do not open in rain or storms, or if the owner is unwell.</li>'
      +'<li>The city allows them from 17:00 to 4:00, setting up and packing away included.</li></ul>'
      +src('Fukuoka City official tourist guide and Fukuoka City')+more('#yatai');
  }
  function yPayHTML(){
    return '<p class="n2"><b>Bring cash.</b> Most yatai only accept cash; about 10% take credit cards.</p>'
      +'<ul class="pl"><li>Most charge no cover; some bar-style stalls serve a starter or charge a cover.</li>'
      +'<li>ATMs at Hakata Station: where they are was not confirmed. Ask at the General Information Center, 1F.</li></ul>'
      +src('Fukuoka City official tourist guide')+more('#yatai');
  }
  function yConcHTML(){
    return '<p class="n2">The city&rsquo;s <b>yatai concierge</b> recommends stalls to overseas visitors.</p>'
      +'<ul class="pl"><li>At the tourist information in the airport&rsquo;s international terminal, 1F: 8:00 to 21:00 (the airport&rsquo;s hours; may change).</li>'
      +'<li>At the station: ask at the Hakata Station General Information Center.</li></ul>'
      +src('Fukuoka City and Fukuoka Airport')+more('#yatai');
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
  addTiles('airTiles',[['\\uD83D\\uDE87','Domestic terminal: subway',airDomHTML],['\\uD83D\\uDE8C','International terminal',airIntlHTML],['\\uD83D\\uDCB3','Bus to Hakata, no cash',airBusHTML],['\\uD83D\\uDEB6','To Tenjin',airTenjinHTML],['\\uD83C\\uDFAB','Fares and passes',airFareHTML],['\\u2139\\uFE0F','Tourist info and ATMs',airInfoHTML],['\\uD83D\\uDE95','Taxi',airTaxiHTML],['\\uD83E\\uDDED','City pass and buses',passHTML]]);
  addTiles('trainTiles',[['\\u23F0','First and last trains',shinHTML],['\\uD83C\\uDFAB','Japan Rail Pass',jrpHTML],['\\uD83D\\uDE84','Kumamoto, Kagoshima',kyushuHTML],['\\uD83D\\uDE86','To Nagasaki',nagaHTML],['\\u2668\\uFE0F','To Beppu',beppuHTML],['\\u26A0\\uFE0F','Kyushu Rail Pass',krpHTML],['\\uD83D\\uDEAA','Tracks and gates',floorsHTML]]);
  addTiles('yataiTiles',[['\\uD83D\\uDCB4','Paying: cash',yPayHTML],['\\uD83E\\uDDFE','Rules and prices',yRulesHTML],['\\uD83C\\uDF5C','Manners',yMannersHTML],['\\uD83D\\uDDFA\\uFE0F','Where: the areas',yWhereHTML],['\\uD83C\\uDF19','Hours and weather',yHoursHTML],['\\u2139\\uFE0F','Yatai concierge',yConcHTML]]);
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
  var h=(location.hash||'').replace('#',''); go(/^(find|airport|trains|yatai|help)$/.test(h)?h:'find');
  $('domeBtn').addEventListener('click',function(){ try{ pgTrack('pg_tile',{tab:'find',item:'airport_shortcut'}); }catch(e){} openInfo('\\u2708\\uFE0F','To Fukuoka Airport',airDomHTML()+airIntlHTML(),$('domeBtn')); });
  /* offline status and install */
  var st=$('status'), saved=false;
  function paint(){
    if(!navigator.onLine){ st.className='status off'; st.textContent=saved?'Offline: saved copy':'Offline'; }
    else if(saved){ st.className='status saved'; st.textContent='Saved for offline use'; }
    else { st.className='status'; st.textContent='Online'; }
  }
  window.addEventListener('online',paint); window.addEventListener('offline',paint); paint();
  if('serviceWorker' in navigator){
    navigator.serviceWorker.register('/hakata-sw.js',{scope:'/hakata-pocket',updateViaCache:'none'})
      .then(function(){ return navigator.serviceWorker.ready; })
      .then(function(){ return caches.has('hakata-pocket-v1'); })
      .then(function(ok){ saved=!!ok; if(!saved){ setTimeout(function(){ caches.has('hakata-pocket-v1').then(function(k){ saved=!!k; paint(); }); },2500);} paint(); })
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
  function needed(){ return mobile&&!standalone&&flag('hktInstalled')!=='1'; }
  function refresh(){
    var n=needed(); strip.hidden=!n;
    $('instHow').hidden=!n; $('instDesk').hidden=mobile;
    if(standalone||flag('hktInstalled')==='1'){ $('install').hidden=true; }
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
  function markInstalled(){ flag('hktInstalled','1'); refresh(); }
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
    ['go','\U0001F687','Subway','地下鉄の乗り場はどこですか？','Chikatetsu no noriba wa doko desu ka?','Where is the subway?'],
    ['go','✈️','Fukuoka Airport?','これは福岡空港に行きますか？','Kore wa Fukuoka Kuukou ni ikimasu ka?','Does this go to Fukuoka Airport?'],
    ['go','\U0001F3D9️','Tenjin?','これは天神に行きますか？','Kore wa Tenjin ni ikimasu ka?','Does this go to Tenjin?'],
    ['go','\U0001F689','Hakata Station?','これは博多駅に行きますか？','Kore wa Hakata-eki ni ikimasu ka?','Does this go to Hakata Station?'],
    ['go','\U0001F3EE','Yatai?','屋台はどこですか？','Yatai wa doko desu ka?','Where are the yatai food stalls?'],
    ['go','\U0001F4DE','Call a taxi','タクシーを呼んでください。','Takushii o yonde kudasai.','Please call a taxi.'],
    ['go','\U0001F4CD','Take me here','この住所までお願いします。','Kono juusho made onegai shimasu.','Please take me to this address. Show the address on your phone.'],
    ['stn','\U0001F684','Shinkansen?','新幹線の乗り場はどこですか？','Shinkansen no noriba wa doko desu ka?','Where is the Shinkansen platform?'],
    ['stn','\U0001F3AB','JR Pass OK?','ジャパン・レール・パスは使えますか？','Japan Reeru Pasu wa tsukaemasu ka?','Can I use the Japan Rail Pass?'],
    ['stn','\U0001F4BA','Reserve a seat','指定席をお願いします。','Shiteiseki o onegai shimasu.','A reserved seat, please.'],
    ['stn','\U0001F9F3','Big suitcase','大きなスーツケースがあります。','Ooki na suutsukeesu ga arimasu.','I have a big suitcase.'],
    ['stn','✈️','Airport bus','国際線ターミナル行きのバスはどこですか？','Kokusaisen taaminaru iki no basu wa doko desu ka?','Where is the bus to the international terminal?'],
    ['stn','\U0001F6AA','Hakata Gate','博多口はどこですか？','Hakata-guchi wa doko desu ka?','Where is the Hakata Gate?'],
    ['stn','\U0001F6AA','Chikushi Gate','筑紫口はどこですか？','Chikushi-guchi wa doko desu ka?','Where is the Chikushi Gate?'],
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
  var askCat='basics'; try{ var sc=localStorage.getItem('hktAskCat'); if(sc&&ASKC.some(function(c){return c[0]===sc;})) askCat=sc; }catch(e){}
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
    b.addEventListener('click',function(){ askCat=c[0]; try{localStorage.setItem('hktAskCat',c[0]);}catch(e){} paintAsk(); });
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
    $('shareBtn').addEventListener('click',function(){ try{ navigator.share({title:'Hakata Station Pocket Guide',url:location.origin+location.pathname+'?src=share'}); }catch(e){} });
  }
  window.addEventListener('beforeinstallprompt',function(e){ e.preventDefault(); dp=e; });
  window.addEventListener('appinstalled',function(){ pgTrack('pg_installed',{via:'browser'}); markInstalled(); if(!inst.hidden) closeSheet(); });
  /*__PG_HOOKS__*/
  refresh();
  if(needed()&&!flag('hktIntro')&&AUTO_INSTALL_SHEET){ flag('hktIntro','1'); setTimeout(function(){ if(sheet.hidden&&inst.hidden){ instVia='auto'; openInst(); } },700); }
})();
</script>
</body>
</html>
"""
_GYG_POCKET = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-hakata-pocket" % (quote("fukuoka yatai food tour"), GYG_PARTNER)
POCKET_HTML = (POCKET_HTML.replace("__CSS__", POCKET_CSS).replace("__FINDER_JSON__", json.dumps(FINDER_DATA, ensure_ascii=False)).replace("__KLP_JSON__", json.dumps({k: v for k, v in KLK.items() if v}))
               .replace("__PG_BOOT__", PG_BOOT).replace("/*__PG_HOOKS__*/", PG_HOOKS).replace("__GUIDE_URL__", URL)
               .replace("__GYG_POCKET__", html.escape(_GYG_POCKET)))
if re.search(r"\b(India|Indian|INR|Rs\.?|rupee|lakh|Aadhaar|UPI|VFS|BLS)\b|₹", re.sub(r"<script[^>]*>.*?</script>", "", POCKET_HTML, flags=re.S)):
    die("neutral-rule violation in the pocket guide")
for _bad in ("sapporo", "Sapporo", "hirTerm", "hirInstalled", "hirIntro", "hirAskCat", "hiroshima-sw", "hiroshima-pocket-v", "Odori", "Chitose", "Genbaku", "Hiroden", "minamoa", "domeHTML", "tramTiles"):
    if _bad in POCKET_HTML:
        die("leftover Sapporo or Hiroshima text in the Hakata Station Pocket Guide: %r" % _bad)
if re.search(r"__[A-Z][A-Z_]+__", POCKET_HTML):
    die("placeholder left in the Hakata Station Pocket Guide: %r" % re.search(r"__[A-Z][A-Z_]+__", POCKET_HTML).group(0))
for _bad in (" app.", " app ", "free Pocket", "Install the", "Install this"):
    if _bad in re.sub(r"<script[^>]*>.*?</script>", "", POCKET_HTML, flags=re.S):
        die("Pocket Guide wording rule: %r" % _bad)

POCKET_SW = """/* Hakata Station Pocket Guide service worker. Bump V when the page changes shape. */
var V='hakata-pocket-v1';
var PAGE='/hakata-pocket';
var SHELL=[PAGE,'/hakata-pocket.webmanifest','/favicon-32.png','/images/hakata-icon-v2-192.png','/images/hakata-icon-v2-512.png','/images/hakata-icon-v2-maskable-512.png','/images/hakata-apple-touch-180.png'];
self.addEventListener('install',function(e){
  e.waitUntil(caches.open(V).then(function(c){return c.addAll(SHELL);}).then(function(){return self.skipWaiting();}));
});
self.addEventListener('activate',function(e){
  e.waitUntil(caches.keys().then(function(ks){
    return Promise.all(ks.filter(function(k){return k.indexOf('hakata-pocket-')===0&&k!==V;}).map(function(k){return caches.delete(k);}));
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
    "name": "Hakata Station Pocket Guide",
    "short_name": "Hakata",
    "description": "A simple Hakata Station helper that works offline: which gate, the subway to Fukuoka Airport, the Shinkansen, lockers and the yatai rules.",
    "start_url": POCKET_PATH,
    "scope": POCKET_PATH,
    "display": "standalone",
    "background_color": THEME,
    "theme_color": "#1a1a3e",
    "lang": "en",
    "icons": [
        {"src": "/images/hakata-icon-v2-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "/images/hakata-icon-v2-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "/images/hakata-icon-v2-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}, indent=2) + "\n"
PUB = os.path.join(ROOT, "public")
for _ic in ("hakata-icon-v2-192.png", "hakata-icon-v2-512.png", "hakata-icon-v2-maskable-512.png", "hakata-apple-touch-180.png"):
    if not os.path.isfile(os.path.join(PUB, "images", _ic)):
        die("pocket guide icon missing: public/images/" + _ic + " (the service worker would fail to install without it)")


# ---- anchors for the Japan guide link and the sitemap: check everything before writing anything
MARK = "hakata-station-guide link"
jp = open(TEMPLATE, encoding="utf-8").read()
jp_new = jp
if MARK not in jp:
    anchor = re.search(r'(<!-- hiroshima-station-guide link -->\s*<p>.*?</p>)', jp, re.S)
    if not anchor:
        die("anchor for the Japan guide link (Hiroshima Station sentence) not found: run the Hiroshima Station generator (w95) first")
    add = ('\n\n<!-- %s -->\n<p>Going on to Kyushu? Our <a href="/blog/%s">Hakata Station guide</a> covers Fukuoka Airport, the subway and the passes, '
           'the Shinkansen to Hiroshima, Osaka, Kumamoto and Kagoshima, the lockers in the station, and the city&rsquo;s rules for its yatai food stalls.</p>') % (MARK, SLUG)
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
    """A plain dark title card (as hiroshima-station-card-680.webp): no photo, so a name and a drawn yatai."""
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
    d.text((44 * S, 112 * S), "Hakata", font=big, fill=(255, 255, 255))
    d.text((44 * S, 166 * S), "Station", font=big, fill=(255, 255, 255))
    d.text((46 * S, 238 * S), "Fukuoka: airport, Shinkansen, yatai", font=small, fill=(201, 209, 240))
    # a yatai stall: red roof, red and white curtain, a lantern, the counter and wheels
    red, white, gold, wood, ink = (233, 69, 96), (244, 245, 251), (255, 209, 102), (168, 106, 60), (15, 15, 35)
    ox, oy = 440 * S, 96 * S

    def P(x, y):
        return (ox + x * S, oy + y * S)
    d.polygon([P(0, 40), P(24, 8), P(176, 8), P(200, 40)], fill=red)
    for i in range(6):
        d.rectangle(P(12 + i * 29.3, 40) + P(12 + (i + 1) * 29.3, 74), fill=red if i % 2 == 0 else white)
    d.rectangle(P(16, 74) + P(24, 120), fill=(201, 211, 232))
    d.rectangle(P(176, 74) + P(184, 120), fill=(201, 211, 232))
    d.rectangle(P(4, 116) + P(196, 128), fill=gold)
    d.rectangle(P(12, 128) + P(188, 150), fill=wood)
    d.ellipse(P(30, 142) + P(52, 164), fill=ink, outline=white, width=3 * S)
    d.ellipse(P(148, 142) + P(170, 164), fill=ink, outline=white, width=3 * S)
    d.line(P(212, 40) + P(212, 52), fill=white, width=2 * S)
    d.ellipse(P(198, 52) + P(226, 88), fill=red)
    d.line(P(201, 64) + P(223, 64), fill=ink, width=2 * S)
    d.line(P(200, 76) + P(224, 76), fill=ink, width=2 * S)
    d.line(P(-20, 168) + P(230, 168), fill=(0, 201, 167), width=5 * S)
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
for _name, _content in (("hakata-pocket.html", POCKET_HTML), ("hakata-sw.js", POCKET_SW), ("hakata-pocket.webmanifest", POCKET_MANIFEST)):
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
