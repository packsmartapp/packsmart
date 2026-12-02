#!/usr/bin/env python3
"""
w114: new page /blog/kumamoto (2 Dec 2026). A day trip to Kumamoto from Fukuoka: the Kyushu Shinkansen from Hakata (the
three train types, journey times, first and last trains both ways, seats, the Japan Rail Pass Mizuho rule and its extra
ticket, the JR Kyushu Rail Pass only as far as the note goes); Kumamoto Station (exits, the tourist information centre,
lockers, where the city says to get cash, the tram and bus stops); getting around (the tram's flat fare, IC cards and
both day-pass figures, the Shiromegurin loop bus that does not take Suica or nimoca, the castle's free shuttle);
Kumamoto Castle (hours and fees as published, with the plain caveat that the restoration status page we could read is
dated December 2025, before the July 2026 earthquake); Sakura-no-baba Josaien; Suizenji Jojuen; Mount Aso (the JR Hohi
Line and the buses, the eruption alert level and crater restrictions as read on 1 Dec 2026, the official ban for people
with asthma, bronchial or heart disease or feeling unwell, how gas closures are announced); Kumamon Square; food in the
official tourism words; the airport bus; help, including the city's disaster information for foreign visitors.

The 2026 earthquake (owner, 2 Dec 2026, option 1: publish with a respectful note): a magnitude 7.1 (preliminary)
earthquake struck the Kumamoto region on 28 July 2026. Right after the intro a calm note in the neutral .ps-about style
(never the red warning box) gives what happened and when, that some facilities closed and are reopening (Wakuwakuza on
1 December), that Kumamoto City opens the castle and 13 other facilities free on 19 and 20 December 2026 for "all
visitors, wherever they live", and to check each place's own notice. No partner offer in or next to the note; quiet tone
throughout (this script fails on an exclamation mark or a hype word in the visible text).

An article without its own Pocket Guide (like Dazaifu, w113): it points to the Hakata Station guide and its Pocket Guide.
Built from the Dazaifu generator (w113): same template, helpers, TOC tiles, FAQ, related posts and the one Sources list.
Official sources are NAMED in plain text, never linked (D59).

Run from the repo root:  python3 tools/w114_kumamoto_page.py   (right after w113 in CLAUDE.md's order)
Then: w48 and w49 (Fukuoka ticked), w64, w88, w89, w65, w66, w69, w74, w73 (the hub card after the Dazaifu card), w75
(Packy, topic "fukuoka", starters "kumamoto"), w76, w77 (band, kind "beyond"), w79, w87, w92, w97 and w72 (see CLAUDE.md
for the order). A card on /blog (this script). Links in: the Hakata Station guide (w98) and the Nagasaki article (w101).

Facts: ONLY from docs/research/kumamoto-sources.md (read 1 Dec 2026 from JR Kyushu's timetable site, the Japan Rail Pass
site, Kumamoto Castle, Kumamoto City and its tourism portal, the Transportation Bureau's tram leaflet, Shiromegurin,
Josaien, Suizenji Jojuen, Kumamoto Prefecture, Kumamon Square, the Japan Meteorological Agency, the Aso Volcano Disaster
Prevention Council, Kyushu Sanko Bus, the Aso Volcano Museum, Aso Kumamoto Airport, the Kumamoto International
Foundation and JNTO), Hakata Station from docs/research/fukuoka-sources.md, and 110, 119, the Japan Visitor Hotline and the
ATMs that take cards from abroad from docs/research/japan-basics-sources.md. The note's "Gaps / blocked" section is
obeyed: no ATM is claimed at Kumamoto Station; no phone number for its tourist information centre; no regular
Hakata-Kumamoto fare; no tram first or last times; no Aso ropeway facts; whether the castle took new damage in July 2026
is not stated, so the page says so; the JR Kyushu Rail Pass only as recorded on 30 Nov 2026, with "check"; both tram
day-pass figures (700 yen paper and 500 yen mobile from the operator; 500 yen on the city's FAQ). Partner names and
partner prices never appear in our own words (D47); official fares and admissions are given, as on the Nagasaki and
Dazaifu articles. Food in the official tourism words only, no restaurants.

Partner blocks (no Klook, no car rental, no luggage storage, no transfer): the Shinkansen tickets box copied from the
Osaka Station guide (placement jw-shinkansen-kumamoto; its own text says the company's tickets cover the JR Kyushu
Shinkansen lines) in the Shinkansen section; a tours box after the Mount Aso section with a search for Kumamoto
(placement gyg-kumamoto, cmp ps-kumamoto-gyg) and a row of three searches under it (placement gyg-kumamoto-picks, cmp
ps-kumamoto-1 to -3; -3, Takachiho Gorge and Mt Aso day trips from Fukuoka, added 2 Dec 2026); the eSIM tiles copied from the Japan guide (placement airalo-kumamoto). SafetyWing from w64.

Hero: a drawn scene of the castle's stone walls at dawn (tools/hero_scene.py, kind "castle-dawn"). The blog card image
public/images/kumamoto-card-680.webp is drawn here with Pillow in quiet colours (title and a simple castle silhouette);
an existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/kumamoto.html from the site template plus new body content.
  2. Makes public/images/kumamoto-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Dazaifu card.
  4. Adds the page to public/sitemap.xml.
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
OSAKA_GUIDE = os.path.join(BLOG, "osaka-station-guide.html")
SLUG = "kumamoto"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-02"
READ_MIN = 16   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_kumamoto"   # ?src= on our own links from this page

TITLE = "Kumamoto Day Trip from Fukuoka 2026: Shinkansen, the Castle, Trams and Mount Aso | PackSmart Blog"
H1 = "Kumamoto Day Trip from Fukuoka 2026: Shinkansen, the Castle, Trams and Mount Aso"
DESC = ("Kumamoto from Hakata: the Shinkansen and last trains back, trams and the loop bus, Kumamoto Castle, "
        "Suizenji and Mount Aso, checked against official sources.")
KEYWORDS = ("Kumamoto, Kumamoto day trip, Fukuoka to Kumamoto, Hakata to Kumamoto, Kumamoto Castle, Kumamoto tram, "
            "Shiromegurin, Suizenji Jojuen, Mount Aso, Kusasenri, Kumamon Square")
CARD_IMG = "kumamoto-card-680.webp"
CARD_TEXT = ("The Shinkansen from Hakata and the last trains back, the trams and loop bus, Kumamoto Castle, Suizenji and "
             "Mount Aso, with a note on reopening after the July 2026 earthquake.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 1 December 2026; the URLs are in
#      docs/research/kumamoto-sources.md (and fukuoka-sources.md, japan-basics-sources.md).
CHECKED = "Checked 1 December 2026."
SRC = {
    "quake": "Kumamoto Prefecture: the Kumamoto Local Meteorological Observatory's briefing on the earthquake of 28 July 2026, the damage report of 25 November 2026 and the prefecture's safety advice",
    "cityfree": "Kumamoto City: the free opening of 14 city facilities on 19 and 20 December 2026",
    "jrktt": "JR Kyushu: the station timetables for Hakata, Kumamoto and Aso, and each train's detail page (Wednesday 2 December 2026)",
    "jrp": "Japan Rail Pass (the JR Group): routes and vehicles, and the [ONLY WITH JAPAN RAIL PASS] NOZOMI MIZUHO Ticket price table",
    "jrkpass": "JR Kyushu: the JR Kyushu Rail Pass page, as read on 30 November 2026 (JR Kyushu's site could not be reached on 1 December 2026)",
    "hakata": "JR Kyushu and JR Hakata City: Hakata Station's platforms and information counters, as checked for our Hakata Station guide",
    "cityguide": "Kumamoto City tourism (kumamoto-guide.jp, run by Kumamoto City): access from Kyushu and within Kumamoto Prefecture, inner city transport, getting to the main sights, the FAQ, the tourist information centres, baggage and currency exchange",
    "tram": "Kumamoto City Transportation Bureau: the tram route map and boarding guide (English leaflet)",
    "shiro": "Shiromegurin, the Kumamoto Castle loop bus: its official site",
    "castle": "Kumamoto Castle (official site, run by Kumamoto City): visitor information in English and Japanese, access and parking, the Grand Unveiling page, the recovery status page (as of December 2025) and its news of 18, 24 and 27 November 2026",
    "josaien": "Sakuranobaba Josaien: its English page",
    "suizenji": "Suizenji Jojuen: its guide pages in English and Japanese, and the Lux Night KUMAMOTO 2026 page",
    "jma": "Japan Meteorological Agency: Aso volcano activity (commentary of 27 November 2026) and the Aso eruption alert level leaflet",
    "asovolc": "Aso Volcano Disaster Prevention Council: crater restriction information, cautions for visitors and the Aso-san Park Road hours",
    "sanko": "Kyushu Sanko Bus: the Aso crater shuttle, the Aso Station to Aso-sanjo bus, the Kumamoto to Aso-sanjo bus and the airport limousine bus",
    "asomuse": "Aso Volcano Museum: opening hours and admission",
    "kumamon": "Kumamon Square (Kumamoto Prefecture's Kumamon division): its page and the December 2026 stage calendar",
    "pref": "Kumamoto Prefecture tourism (kumamoto.guide): its food pages, the Aso page and its English home page",
    "airport": "Aso Kumamoto Airport: access, and its notices of 24 July and 21 October 2026",
    "help": "Kumamoto City tourism: In Case of Emergency; the Kumamoto International Foundation; Kumamoto City's call centre",
    "basics": "Japan National Tourism Organization (JNTO): the Japan Visitor Hotline, emergency numbers, and cash and ATMs",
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

# ---- the Shinkansen tickets box, as on the Osaka Station guide (copied as w109 and w112 do; its own placement id).
#      Hakata to Kumamoto is on the Kyushu Shinkansen; the box's own text says the company's tickets cover the JR Kyushu
#      Shinkansen lines (checked below, so the box is dropped loudly if that wording ever goes).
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
if "JR Kyushu Shinkansen lines" not in _jb:
    die("Shinkansen tickets box: its text no longer says it covers the JR Kyushu Shinkansen lines (leave the box out?)")
_RN = '<div class="jb-rn"><span class="jb-dot"></span><strong style="color:#0f0f23;font-size:1rem;">%s</strong></div>'
for _o, _n in (('data-ps-placement="jw-shinkansen-osaka"', 'data-ps-placement="jw-shinkansen-kumamoto"'),
               (_RN % "Shin-Osaka Station", _RN % "Hakata Station"),
               (_RN % "Tokyo" + _RN % "Hiroshima", _RN % "Kumamoto" + _RN % "Kagoshima-Chuo"),
               ('Going on by bullet train?', 'Taking the Shinkansen to Kumamoto?'),
               ('Shinkansen to Tokyo, Nagoya, Hiroshima and Hakata leave from Shin-Osaka Station. ',
                'The Kyushu Shinkansen to Kumamoto and Kagoshima-Chuo leaves from Hakata Station. ')):
    if _jb.count(_o) != 1:
        die("Shinkansen tickets box: text not found once: %r" % _o[:80])
    _jb = _jb.replace(_o, _n)
JB_BOX = _jb.strip()


# ---------------------------------------------------------------- body content
def esc(s):
    return html.escape(s, quote=False)



FAQ = [
    ("How long is the Shinkansen from Hakata to Kumamoto?",
     "About 32 to 36 minutes on a Mizuho, 38 to 41 on a Sakura and 48 to 50 on a Tsubame, which stops at every station (JR Kyushu's train pages "
     "for 2 December 2026). Kumamoto City gives about 33 minutes. There are two to four trains an hour, from 6:10 to 23:01."),
    ("Does the Japan Rail Pass cover the Shinkansen to Kumamoto?",
     "Yes on the Sakura and the Tsubame. The Japan Rail Pass is not valid on Mizuho trains unless you also buy the "
     "[ONLY WITH JAPAN RAIL PASS] NOZOMI MIZUHO Ticket before boarding: 2,890 yen for an adult and 1,440 yen for a child between Hakata and Kumamoto."),
    ("What time is the last train from Kumamoto back to Hakata?",
     "On 2 December 2026 the last train was the Tsubame leaving Kumamoto at 22:34 (Hakata 23:23). The last Sakura left at 21:11 and the last Mizuho "
     "at 20:35. Times can differ at weekends, on holidays and on some dates, so check the timetable for your day."),
    ("Is it OK to visit Kumamoto after the 2026 earthquake?",
     "Kumamoto City is opening Kumamoto Castle and 13 other city facilities free of charge on 19 and 20 December 2026 for \"all visitors, wherever they "
     "live\", as part of its recovery project after the earthquake of 28 July 2026. Some facilities closed after the earthquake and are reopening "
     "(the castle's Wakuwakuza museum reopened on 1 December 2026), so check each facility's own notice before you go."),
    ("Is Kumamoto Castle open?",
     "On 1 December 2026 the castle's news list showed no closure of the castle itself, and it published hours of 9:00 to 17:00 (last admission 16:00), "
     "closed on 29 December. The restoration status page we could read is dated December 2025, before the July 2026 earthquake, and no official page we "
     "read says whether the castle took new damage, so check the castle's own notices before you go."),
    ("How do I get from Kumamoto Station to Kumamoto Castle?",
     "Take the tram from the Kumamoto Station stop (A Route) to Kumamoto Castle/City Hall, about 15 to 20 minutes, 200 yen, then walk through "
     "Sakura-no-baba Josaien. Or take the Shiromegurin loop bus from stop 2 in front of the station, 200 yen, every 20 to 30 minutes from 9:00 to 17:00."),
    ("Can I use Suica in Kumamoto?",
     "On the tram, yes: it takes Suica, nimoca, SUGOCA, ICOCA and the other nationwide IC cards, and contactless credit cards. On the Shiromegurin loop "
     "bus, no: its site says nationwide IC cards such as Suica and nimoca, including mobile versions, cannot be used. It takes contactless credit cards "
     "and local cards."),
    ("Can I see the Aso crater now?",
     "Not on 1 December 2026. Aso has been at eruption alert level 2 since 1 September 2026, and the area within about 1 km of the crater is off-limits, "
     "so the crater cannot be viewed. The summit area and Kusasenri, outside that zone, can be reached; the crater shuttle bus and the Aso-san Park Road "
     "are closed. The level and the gas restrictions change, so check the official status on the day."),
    ("How do I get from Kumamoto to Mount Aso?",
     "Take the JR Hohi Line to Aso Station, about 1 hour 30 minutes (limited expresses at 8:25, 9:57, 11:51, 13:36 and 15:23 on 2 December 2026), "
     "then the Kyushu Sanko bus to Kusasenri (about 26 minutes) and Aso-sanjo Terminal, 1,000 yen. A direct bus from Kumamoto Station to Aso-sanjo "
     "runs once a day each way and needs a reservation."),
    ("Where can I leave luggage at Kumamoto Station?",
     "In the coin lockers at the Shirakawa Exit (East Exit) and the Shinkansen Exit (West Exit): large 700 yen, medium 600 yen and small 400 yen a day, "
     "open 24 hours; they take 100-yen coins. There are no lockers inside the castle's ticketed area."),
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
    "about": [{"@type": "Place", "name": "Kumamoto Castle"}, {"@type": "Place", "name": "Kumamoto"}, {"@type": "Place", "name": "Mount Aso"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Kumamoto", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)

TOC = [
    ("earthquake", "A note on the July 2026 earthquake"),
    ("quick", "Quick answer: train, tram, castle, Aso"),
    ("shinkansen", "Hakata to Kumamoto by Shinkansen"),
    ("station", "Kumamoto Station"),
    ("getting-around", "Getting around: tram, loop bus, walking"),
    ("castle", "Kumamoto Castle"),
    ("josaien", "Sakura-no-baba Josaien"),
    ("suizenji", "Suizenji Jojuen garden"),
    ("aso", "Mount Aso"),
    ("kumamon", "Kumamon Square and the city"),
    ("food", "Food"),
    ("airport", "Kumamoto Airport to the city"),
    ("help", "Help and emergencies"),
    ("plan", "Plan the day"),
    ("save-offline", "The Hakata Pocket Guide"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "earthquake": "2026 note", "quick": "Quick answer", "shinkansen": "Shinkansen", "station": "Station",
    "getting-around": "Getting around", "castle": "Castle", "josaien": "Josaien", "suizenji": "Suizenji", "aso": "Aso",
    "kumamon": "Kumamon", "food": "Food", "airport": "Airport", "help": "Help", "plan": "Plan", "save-offline": "Pocket Guide",
    "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Train, tram, castle, Aso"),
    ("shinkansen", "&#128645;", "Shinkansen", "Hakata 32 to 50 min"),
    ("station", "&#128188;", "Kumamoto Station", "Lockers, info, stops"),
    ("getting-around", "&#128651;", "Getting around", "Tram 200 yen, loop bus"),
    ("castle", "&#127983;", "Kumamoto Castle", "Hours as published"),
    ("aso", "&#127755;", "Mount Aso", "Status on 1 Dec 2026"),
    ("suizenji", "&#127807;", "Suizenji", "Hours, tram stop"),
    ("help", "&#127973;", "Help", "110, 119, disaster info"),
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



# ---- the 2026 earthquake: a calm note right after the intro (owner, 2 Dec 2026). Neutral grey box (.ps-about), the
#      official sources' own facts, no partner block in or next to it (checked below).
QUAKE = """<div class="ps-about" id="earthquake">
<h2>A note on the July 2026 earthquake</h2>
<p>At about 16:27 on 28 July 2026 an earthquake of magnitude 7.1 (preliminary) struck the Kumamoto region, in the words of the Kumamoto Local Meteorological Observatory. Kumamoto Prefecture calls it the Reiwa 8 Kumamoto Earthquake. Its report of 25 November 2026 counts 43 deaths and 94,930 damaged houses.</p>
<p>Some facilities closed after the earthquake and are reopening. Kumamoto Castle&rsquo;s museum, Wakuwakuza, closed because of the earthquake, reopened on 1 December 2026.</p>
<p>On Saturday 19 and Sunday 20 December 2026, Kumamoto City opens Kumamoto Castle and 13 other city facilities free of charge for &ldquo;all visitors, wherever they live&rdquo;, as part of its recovery project after the earthquake.</p>
<p>The opening times and transport on this page were checked on 1 December 2026. Before you go, check each place&rsquo;s own opening notice.</p>
<p style="margin:0;font-size:0.85rem;color:#666;">From Kumamoto Prefecture, Kumamoto City and Kumamoto Castle&rsquo;s official site, checked 1 December 2026.</p>
</div>
""" + sources(["quake", "castle", "cityfree"])

QUICK = """<div class="ps-card" id="quick">
<h2>Quick answer: Kumamoto from Fukuoka</h2>
<ul>
<li><strong>The train:</strong> the Kyushu Shinkansen from Hakata, <strong>about 32 minutes</strong> on a Mizuho, 38 to 41 on a Sakura, 48 to 50 on a Tsubame. Two to four trains an hour.</li>
<li><strong>Japan Rail Pass:</strong> fine on the Sakura and the Tsubame. On a Mizuho only with the extra ticket, <strong>2,890 yen</strong> for an adult between Hakata and Kumamoto.</li>
<li><strong>Going back:</strong> the last train to Hakata left Kumamoto at <strong>22:34</strong> on 2 December 2026 (a Tsubame); the last Sakura at 21:11.</li>
<li><strong>In town:</strong> the tram is <strong>200 yen</strong> a ride, any distance, and takes Suica and contactless cards. The Shiromegurin loop bus to the castle does <strong>not</strong> take Suica or nimoca.</li>
<li><strong>Kumamoto Castle:</strong> 9:00 to 17:00 as published (last admission 16:00), adults 800 yen. Check its own notices before you go.</li>
<li><strong>Mount Aso:</strong> on 1 December 2026 the crater could not be viewed (alert level 2); Kusasenri and the summit area could be reached. Check the official status on the day.</li>
<li><strong>Help:</strong> the tourist information centre in Kumamoto Station has English-speaking staff, 9:00 to 17:30 every day. Emergencies: <strong>110</strong> police, <strong>119</strong> ambulance and fire.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From JR Kyushu, the Japan Rail Pass site, Kumamoto City, Kumamoto Castle and the Japan Meteorological Agency, checked 1 Dec 2026.</p>
</div>"""

SHINKANSEN = """<h2 id="shinkansen">Hakata to Kumamoto by Shinkansen</h2>
<p>The Kyushu Shinkansen runs south from Hakata to Kumamoto and Kagoshima-Chuo. Three train types stop at Kumamoto: <strong>Mizuho</strong>, <strong>Sakura</strong> and <strong>Tsubame</strong>. The times below were read from JR Kyushu&rsquo;s timetables for one day, <strong>Wednesday 2 December 2026</strong>; JR Kyushu says the timetable &ldquo;changes date at 4 a.m.&rdquo; and times may differ at weekends, on holidays and on some dates.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Train</th><th>Hakata to Kumamoto</th><th>Trains that day</th><th>Japan Rail Pass</th></tr></thead>
<tbody>
<tr><td><strong>Mizuho</strong> (fewest stops)</td><td>32 to 36 min</td><td>8</td><td>Only with the extra ticket</td></tr>
<tr><td><strong>Sakura</strong></td><td>about 38 to 41 min</td><td>23</td><td>Covered</td></tr>
<tr><td><strong>Tsubame</strong> (every station)</td><td>48 to 50 min</td><td>20</td><td>Covered</td></tr>
</tbody></table></div>
<ul>
<li><strong>How often:</strong> 51 trains from Hakata stopped at Kumamoto that day, two to four an hour; only two an hour between 13:00 and 15:00. Kumamoto City gives &ldquo;Approx. 33 min.&rdquo;</li>
<li><strong>Morning examples:</strong> Tsubame 6:10 (Kumamoto 7:00, the first train); Sakura 7:58 (8:36); Tsubame 8:10 (8:59); Mizuho 8:30 (9:02); Sakura 8:40 (9:18); Sakura 9:06 (9:44); Sakura 9:28 (10:06); Tsubame 9:36 (10:24); Mizuho 9:53 (10:28); Mizuho 10:20 (10:52).</li>
<li><strong>Coming back, afternoon examples:</strong> Sakura 15:04 (Hakata 15:43); Sakura 16:04 (16:43); Sakura 17:04 (17:43); Mizuho 17:47 (18:20); Sakura 18:04 (18:43); Mizuho 18:41 (19:13); Sakura 19:02 (19:40); Mizuho 19:13 (19:46).</li>
<li><strong>Last trains back to Hakata:</strong> the last Mizuho at <strong>20:35</strong> (Hakata 21:07); the last Sakura at <strong>21:11</strong> (21:50); Tsubame 21:56 (22:45); and the last train of the day, a Tsubame, at <strong>22:34</strong> (Hakata 23:23), covered by the Japan Rail Pass without the extra ticket.</li>
<li><strong>Last train out:</strong> the Sakura at 23:01 from Hakata reaches Kumamoto at 23:49.</li>
<li><strong>Platforms:</strong> on JR Kyushu&rsquo;s train pages, trains to Kumamoto left Hakata from tracks 11, 14, 15 and 16 (most Sakura and Mizuho from 15; trains that start at Hakata mostly from 11). At Kumamoto most arrive on track 13 or 14. Platforms can change: follow the departure boards. Our <a href="/blog/hakata-station-guide?src=__SRCQ__">Hakata Station guide</a> has the gates, the lockers and the information counters.</li>
<li><strong>Seats:</strong> the N700 trains (8 cars, which the Mizuho use) have a reserved Green Car and ordinary cars that are partly reserved, partly non-reserved. The 800-series trains (6 cars, used by most Tsubame) have no Green Car, and their ordinary cars are also partly reserved. All cars are non-smoking.</li>
<li><strong>Since 20 November 2026</strong> some Sakura and Mizuho no longer run beyond Kumamoto to Kagoshima-Chuo, and JR Kyushu marks two other trains as running from that date. JR Kyushu&rsquo;s pages give no reason; the Hakata to Kumamoto section is not affected.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["jrktt", "cityguide", "hakata"]) + """
<h3>The Japan Rail Pass and the Mizuho</h3>
<p>The Japan Rail Pass site: &ldquo;The JAPAN RAIL PASS is not valid for any seats, reserved or non-reserved, on &ldquo;NOZOMI&rdquo; and &ldquo;MIZUHO&rdquo; trains on the Tokaido, Sanyo and Kyushu Shinkansen lines. Please use &ldquo;HIKARI,&rdquo; &ldquo;SAKURA,&rdquo; &ldquo;KODAMA&rdquo; and &ldquo;TSUBAME&rdquo; trains.&rdquo; A Mizuho can be used only with the <strong>[ONLY WITH JAPAN RAIL PASS] NOZOMI MIZUHO Ticket</strong>, bought separately before boarding: <strong>2,890 yen</strong> for an adult and 1,440 yen for a child between Hakata and Kumamoto. Some Sakura and Tsubame (the 800 series) have no Green Car. The pass also covers JR limited express, rapid and local trains, so the Hohi Line to Aso is included (the DX Green seats cost extra).</p>
""" + sources(["jrp"]) + """
<h3>Other tickets</h3>
<ul>
<li><strong>JR Kyushu Rail Pass:</strong> JR Kyushu&rsquo;s own site could not be reached on 1 December 2026. As read on 30 November 2026, the Northern Kyushu pass covers &ldquo;northern Kyushu including Fukuoka, Oita, Kumamoto, Nagasaki, Saga&rdquo; (adult 3 days 15,000 yen, 5 days 17,000 yen) and the All Kyushu pass all of Kyushu. We could not read whether Aso and the Hohi Line are inside the Northern Kyushu area: ask at a JR ticket office before you buy.</li>
<li><strong>A regular ticket:</strong> we could not read the regular fare and Shinkansen charge from Hakata to Kumamoto on any official page. The ticket machines and the JR ticket office at Hakata show it.</li>
<li><strong>By highway bus:</strong> Kumamoto City gives the &ldquo;Hinokuni-go&rdquo; bus about 2 hours 20 minutes from Hakata Station and about 2 hours 1 minute from Tenjin Bus Center to Kumamoto Sakuramachi Bus Terminal. We could not read its timetable or fares.</li>
</ul>
""" + sources(["jrkpass", "cityguide"]) + "\n" + JB_BOX

STATION = """<h2 id="station">Kumamoto Station</h2>
<ul>
<li><strong>Exits:</strong> Kumamoto City names two, the &ldquo;Bullet train Exit (West Exit)&rdquo; and the &ldquo;Shirakawa Exit (East Exit)&rdquo;. Both have a taxi stand.</li>
<li><strong>Kumamoto Station Tourist Information Center</strong>, inside the JR Kumamoto Station building: <strong>9:00 to 17:30</strong>, open all year. English-speaking staff, the 1-day ride pass on sale, and &ldquo;Batteries for charging phones in case of emergency are available&rdquo;. The Japanese page adds help in writing and a counter for wheelchair users. The city&rsquo;s pages give no phone number for it.</li>
<li><strong>Coin lockers</strong> at the Shirakawa Exit (East Exit) and the Shinkansen Exit (West Exit): large 700 yen, medium 600 yen, small 400 yen a day, open 24 hours. More inside Higo Yokamon Market, same prices, 8:00 to 23:00. &ldquo;Please be prepared to use 100-yen coins.&rdquo;</li>
<li><strong>Cash:</strong> the city lists no ATM at the station. It says currency exchange and ATMs are &ldquo;Available at Sakura-no-Baba Josaien and convenience stores&rdquo;, and &ldquo;Seven Bank ATMs at 7-Eleven stores in Japan offer 24-hour access to cash with foreign cards&rdquo;. JNTO also names Japan Post Bank ATMs. Ask at the tourist information centre for the nearest one.</li>
<li><strong>The tram stop</strong> &ldquo;Kumamoto Station&rdquo; (&#29066;&#26412;&#39365;&#21069;) is on the tram&rsquo;s A Route; the B Route does not serve it. The official map does not say which station exit is nearer: ask at the tourist information centre.</li>
<li><strong>Bus stops in front of the station:</strong> the Shiromegurin loop bus from <strong>stop 2</strong>; the direct bus to Aso-sanjo from <strong>stop 7</strong>.</li>
</ul>
""" + sources(["cityguide", "tram", "shiro", "sanko", "basics"])

AROUND = """<h2 id="getting-around">Getting around: tram, loop bus, walking</h2>
<h3>The tram</h3>
<ul>
<li><strong>Flat fare:</strong> &ldquo;Flat Fare No Matter Where You Get On or Off&rdquo;: adults (12 and over) <strong>200 yen</strong>, children 100 yen, under 1 free. You pay when you get off.</li>
<li><strong>On and off:</strong> board through the middle or rear door. IC cards: tap on when you board and again when you get off. Cash: &ldquo;Please insert the exact fare&rdquo;; the changer takes 1,000-yen notes only. To change between the A and B Routes at Karashimacho, &ldquo;Please transfer within 20 minutes&rdquo; (tap on and off both trams, or take a transfer ticket if you pay cash).</li>
<li><strong>Cards:</strong> the operator&rsquo;s map shows SUGOCA, Hayakaken, nimoca, Kitaca, Suica, PASMO, manaca, TOICA, ICOCA, PiTaPa and two local cards, touch payment with Visa, Mastercard, JCB, American Express, Diners Club, Discover and UnionPay, and several QR payments.</li>
<li><strong>Day passes</strong> (two sources give different prices, so ask when you buy):
<ul>
<li>The operator&rsquo;s leaflet and the city&rsquo;s transport page: &ldquo;1-Day Pass&rdquo; paper scratch card, adults <strong>700 yen</strong>, children 350 yen; the 1-Day Pass Mobile Edition, adults <strong>500 yen</strong>, children 250 yen; the Mobile 24-Hour Pass, adults 600 yen, children 300 yen.</li>
<li>The city&rsquo;s FAQ: &ldquo;KUMAMOTO CITY TRAM 1 DAY PASS Fare Adult: 500 yen Child: 250 yen&rdquo;, sold at the Kumamoto Station Tourist Information Center and Sakuramachi Bus Terminal.</li>
</ul></li>
<li>&ldquo;Free WiFi is available in the tram.&rdquo; We could not read the tram&rsquo;s first and last times or how often it runs.</li>
</ul>
<h3>To the castle and the garden</h3>
<ul>
<li><strong>Kumamoto Castle:</strong> the city: &ldquo;From the city tram &ldquo;Kumamoto Ekimae&rdquo;, take the tram bound for Kenguncho, get off at &ldquo;Kumamoto Castle City Hall&rdquo; (about 20 minutes), and then go through Sakura Babajo Saien (about 15 minutes on foot).&rdquo; Josaien&rsquo;s own page gives about 15 minutes on the tram plus 7 on foot to Josaien. The tram operator: the castle is a &ldquo;10-min walk from Hanabatacho or Kumamoto Castle/Shiyakusho-mae&rdquo;.</li>
<li><strong>Suizenji Jojuen:</strong> the tram to &ldquo;Suizenji Park&rdquo;, about 34 minutes from Kumamoto Station, then about 4 minutes on foot.</li>
</ul>
<h3>The Shiromegurin loop bus</h3>
<ul>
<li>The city: it &ldquo;links Kumamoto Ekimae with Kumamoto Castle and the sights around it&rdquo;, every day, every 20 to 30 minutes from 9:00 to 17:00. It boards at stop 2 in front of Kumamoto Station; about 23 minutes to Josaien.</li>
<li><strong>Fares:</strong> adults 200 yen, children 100 yen a ride; the 1DAY PASS adults 500 yen, children 250 yen, unlimited rides on the day you buy it. Board at the rear door and pay when you get off.</li>
</ul>
<div class="ps-about" style="margin:16px 0;"><strong>Suica does not work on this bus.</strong> Its site: &ldquo;Note: nationwide transport IC cards such as Suica and nimoca, including mobile versions, cannot be used&rdquo; (translated). It takes contactless credit cards, the local Kumamon IC card and Odekake IC card, the Wakuwaku 1-day pass and the SUNQ Pass. Suica works on the tram.</div>
<ul>
<li><strong>At the castle:</strong> a free shuttle runs &ldquo;Sakurano-Baba Josaien &#8660; South Gate &#8660; Ninomaru Parking Lot&rdquo;, 9:00 to 17:00 (last departure from Ninomaru), every 10 to 15 minutes.</li>
<li><strong>Other passes:</strong> the city names the &ldquo;WAKUWAKU 1-day PASS&rdquo;, &ldquo;three types of tickets: 700 yen, 900 yen, and 2,000 yen&rdquo;, for Sanko, Dentetsu and city buses and the tram, &ldquo;Not available for Kumamoto buses&rdquo;.</li>
<li><strong>Free Wi-Fi:</strong> &ldquo;Kumamoto Free Wi-Fi&rdquo; (one-time registration) at Josaien, the tourist information centres and parts of the castle, including inside the keep.</li>
</ul>
""" + sources(["tram", "cityguide", "josaien", "shiro", "castle"])

CASTLE = """<h2 id="castle">Kumamoto Castle</h2>
<p>In the castle&rsquo;s own words it was completed &ldquo;in 1607 by Kato Kiyomasa&rdquo;. &ldquo;In 1877, Kumamoto Castle became the battleground for the Satsuma Rebellion&rdquo;; just before the war &ldquo;the castle towers and the entire Honmaru-Goten palace burned to the ground&rdquo;, and &ldquo;In 1960, the exteriors of the large and small castle towers were reconstructed of steel-reinforced concrete.&rdquo;</p>
<div class="ps-about" style="margin:16px 0;"><strong>Before you go: the castle&rsquo;s current state</strong>
<p style="margin:6px 0 0;">The official restoration status page we could read is dated December 2025, before the July 2026 earthquake. No official page we read says whether the castle took new damage in July 2026. On 1 December 2026 the castle&rsquo;s news list showed no closure of the castle itself; a one-way traffic restriction around Kato Shrine, put in place because of the earthquake, was lifted on 18 November after emergency works. Check the castle&rsquo;s own notices before you go.</p></div>
<h3>Hours and tickets, as published</h3>
<ul>
<li><strong>Hours:</strong> &ldquo;9:00 am to 5:00 pm (Last admission 4:00 pm)&rdquo;; &ldquo;The final admission to the main castle tower is at 4:30 pm.&rdquo; The Japanese page adds July and August hours of 9:00 to 19:00 (last entry 18:00), and says the Ninomaru ticket office sells tickets until 16:00 all year. &ldquo;Closing Day December 29th&rdquo;; &ldquo;May be closed due to severe weather.&rdquo;</li>
<li><strong>Gates:</strong> &ldquo;Weekday access is limited to the South Gate only. On weekend and national holidays, access is available through both the North and South Gates.&rdquo;</li>
<li><strong>Admission:</strong> high school students and older <strong>800 yen</strong>; primary and junior high 300 yen; under 6 free. The Two-Facility Pass with Wakuwakuza is 850 yen (children 300 yen); the Three-Facility Pass with Wakuwakuza and Kumamoto City Museum 1,100 yen (children 400 yen). These combined tickets went back on sale on 1 December 2026, when Wakuwakuza reopened.</li>
<li><strong>Paying:</strong> cash, credit cards, &ldquo;Transportation IC cards&rdquo; and QR payments (UnionPay and Discover not at the ticket machines). Web tickets can be bought in advance, but cannot be cancelled, changed or refunded.</li>
<li><strong>19 and 20 December 2026:</strong> free admission, part of the city&rsquo;s recovery project (see the note at the top).</li>
</ul>
<h3>The keep and the restoration</h3>
<ul>
<li>&ldquo;With the complete restoration of the entire Tenshukaku, Kumamoto Castle is exhibiting its overall renewal from June 28, 2021. Now, visitors can enjoy top-floor views from this castle tower.&rdquo; The basement shows an Edo-era kitchen; floors 1 to 4 cover the Kato and Hosokawa eras, the modern era and the present day, including the 2016 earthquake and the repairs; &ldquo;The 6th Floor ... overlooks the reconstruction taking place in Kumamoto Castle and the surrounding city.&rdquo; The official app gives audio guidance in Japanese, English, Mandarin, Cantonese and Korean.</li>
<li><strong>After the 2016 earthquakes</strong> (translated): &ldquo;The 2016 Kumamoto Earthquake caused severe damage to Kumamoto Castle, with stone walls collapsing and buildings falling. While restoration works continue, the Kumamoto Castle special opening began in 2019, letting visitors see the damage and the restoration works.&rdquo; Visitors walk on a special viewing walkway, built in 2019 and 2020 as a temporary walkway to be removed when the restoration is finished.</li>
<li>As of December 2025 the keep, the long wall and the Kenmotsu turret were restored; the Uto turret, several other turrets, the main gates, the former Hosokawa Gyobu residence and the Honmaru Palace&rsquo;s great hall were still under restoration or being designed.</li>
</ul>
<h3>Good to know</h3>
<ul>
<li><strong>Bags:</strong> &ldquo;There are no luggage lockers for storing large luggage within the ticketed area ... wheeled luggage is not allowed inside the main castle tower.&rdquo; Use the paid lockers in front of the Ninomaru Rest Area or the Tourist Information Center at Josaien.</li>
<li><strong>Photos:</strong> &ldquo;Photography and video recording are permitted for personal use only ... Posting or streaming photos/videos on social media is not allowed.&rdquo; No tripods or selfie sticks when it is crowded (the Japanese page bans them inside the keep). Guides and tour conductors may not give explanations inside the main castle tower.</li>
<li><strong>Getting around inside:</strong> three elevators in the keep for wheelchair and pushchair users and people who find stairs difficult; free wheelchairs at the ticket offices. &ldquo;The pathways are slippery when it rains.&rdquo;</li>
<li><strong>Time:</strong> the castle&rsquo;s model routes take about 2 hours, 3 hours 30 minutes to 4 hours, or 4 to 5 hours, the longer ones with the nearby facilities.</li>
<li><strong>A free view:</strong> the Kumamoto City Hall 14th Floor Observatory Lobby: &ldquo;You can see the Tenshukaku main castle tower and the Honmaru Goten Palace from here.&rdquo; Weekdays 8:00 to 22:00, weekends and holidays 9:00 to 22:00, closed over the New Year holidays.</li>
<li><strong>Questions:</strong> the Kumamoto Castle Administration Management Center, 9:00 to 17:00, <a href="tel:+81962235011">096-223-5011</a>.</li>
</ul>
""" + sources(["castle"])

JOSAIEN = """<h2 id="josaien">Sakura-no-baba Josaien</h2>
<p>Sakura-no-baba Josaien sits at the foot of the castle, on the walk up from the tram.</p>
<ul>
<li><strong>Wakuwakuza</strong>, the castle&rsquo;s museum: 9:00 to 17:30 (last admission 17:00), closed at the end of the year; adults 300 yen, children (6 to 15) 100 yen. It reopened on 1 December 2026 after closing because of the earthquake.</li>
<li><strong>Tourist Information Center:</strong> 9:00 to 17:30, open all year, English spoken, maps in four languages; <a href="tel:+81963225060">096-322-5060</a>. Coin lockers: large 500 yen, medium 400 yen, small 200 yen a day, 8:00 to 22:30.</li>
<li><strong>Sakuranokouji:</strong> 23 shops; souvenir shops 9:00 to 18:00, restaurants 11:00 to 18:00.</li>
<li><strong>Cash:</strong> the &ldquo;ATM of Josaien&rdquo; (1-1-3 Ninomaru), 9:00 to 21:00 all year, which the city lists for currency exchange.</li>
<li>Josaien has &ldquo;shows featuring Kumamoto City&rsquo;s mascot character, Higomaru, as well as a troupe of samurai performers called Kumamotojou Omotenashi Bushotai&rdquo;.</li>
</ul>
""" + sources(["josaien", "cityguide", "castle"])

SUIZENJI = """<h2 id="suizenji">Suizenji Jojuen garden</h2>
<p>In the garden&rsquo;s words (translated), &ldquo;a strolling garden built in the early Edo period by Lord Hosokawa Tadatoshi&rdquo;, with a hill that stands for Mount Fuji and scenery modelled on the 53 stations of the Tokaido, a spring-fed pond, a Noh stage and Izumi Shrine.</p>
<ul>
<li><strong>Hours:</strong> &ldquo;8:30 AM &ndash; 5:00 PM (Last admission at 4:30 PM) Open daily, year-round&rdquo;; hours may differ during events.</li>
<li><strong>Admission:</strong> adults (16 and over) <strong>500 yen</strong>, children (6 to 15) 200 yen, since the revision of 1 April 2026. Credit cards, QR codes and transport IC cards accepted.</li>
<li><strong>Time:</strong> &ldquo;the garden can be walked in about 30 to 40 minutes&rdquo; (translated). Use the main gate or the north gate. Coin lockers by the main-gate ticket office; free Wi-Fi at the rest house; no smoking, no pets except assistance dogs; no car park of its own.</li>
<li><strong>Getting there:</strong> the tram to &ldquo;Suizenji Park&rdquo;, about 34 minutes from Kumamoto Station, then about 4 minutes on foot; or the JR Hohi Line to Shin-Suizenji (about 7 minutes) and about 10 minutes on foot.</li>
<li><strong>Guided walks</strong> in Japanese or English on Mondays, Tuesdays, Thursdays and Fridays, 1,000 yen a person, booked in advance (Yusuitei, <a href="tel:+81962858893">096-285-8893</a>). The garden: <a href="tel:+81963830074">096-383-0074</a>.</li>
<li><strong>Evening light-up:</strong> &ldquo;Lux Night KUMAMOTO 2026&rdquo;, until 6 December 2026, 18:00 to 21:00 (last entry 20:30), 2,000 yen (1,800 yen online).</li>
</ul>
""" + sources(["suizenji", "cityguide"])

ASO = """<h2 id="aso">Mount Aso</h2>
<p>Kumamoto Prefecture describes Nakadake as the place where &ldquo;you find the active crater where smoke still billows out&rdquo;, in &ldquo;the Aso caldera which stretches 25 km from north to south and 18 km from east to west&rdquo;. Aso is an active volcano, and what you can reach changes with its activity and its gas.</p>
<div class="ps-about" style="margin:16px 0;"><strong>Status as read on 1 December 2026</strong>
<ul>
<li>The Japan Meteorological Agency: a near-crater warning, <strong>eruption alert level 2</strong>, since 16:00 on 1 September 2026 (lowered from level 3). Its commentary of 27 November: &ldquo;The near-crater warning (level 2) continues.&rdquo;</li>
<li>The Aso Volcano Disaster Prevention Council: &ldquo;The area within 1km from the crater is off-limits.&rdquo; So <strong>the crater cannot be viewed</strong>.</li>
<li>Since 9:00 on 2 September 2026, the summit square area and Kusasenri, outside that zone, can be reached by road.</li>
<li>The crater shuttle bus is suspended because the Aso-san Park Road is closed; at level 2 the road cannot be used.</li>
</ul>
<p style="margin:8px 0 0;">This changes. On the day, check the Japan Meteorological Agency&rsquo;s Aso page and the Aso Volcano Disaster Prevention Council&rsquo;s crater restriction information. Questions about the restrictions: Aso City Hall, <a href="tel:+81967223111">0967-22-3111</a>.</p></div>
<div class="ps-warn"><strong class="h">Who must not go near the crater</strong>
<p>The Council (translated): &ldquo;Toxic volcanic gas flows near the crater. People with the respiratory conditions below may die from the gas, so climbing is always prohibited for them: people with asthma; people with bronchial disease; people with heart disease; people feeling unwell.&rdquo; &ldquo;If you feel unwell after breathing volcanic gas, come down immediately.&rdquo;</p></div>
<h3>How closures are announced</h3>
<ul>
<li><strong>Gas, at any level:</strong> &ldquo;Depending on volcanic gas conditions, the zones you may enter can be restricted&rdquo; (translated). The Council keeps automatic gas monitors at six points and closes access when the gas goes above a set level.</li>
<li><strong>Each morning:</strong> Kyushu Sanko Bus says the restriction information &ldquo;is announced just before opening time&rdquo;, and if restrictions are issued during the day the shuttle stops until they are lifted (translated).</li>
<li><strong>The road&rsquo;s hours</strong> when it is open (Japanese page, 1 December to 19 March): 9:00 to 17:00, gate closing 16:30; no entry at night. The English page swaps the two times.</li>
<li><strong>Drones:</strong> banned within 1 km of the crater, in off-limits areas and over all of Sunasenri-ga-hama.</li>
</ul>
""" + sources(["jma", "asovolc", "sanko", "pref"]) + """
<h3>Getting there from Kumamoto</h3>
<ul>
<li><strong>By train:</strong> the JR Hohi Line to <strong>Aso Station</strong>, about 1 hour 30 minutes in the city&rsquo;s words. Direct trains on 2 December 2026:
<ul>
<li>Limited express Kyushu Odan Tokkyu (&#20061;&#24030;&#27178;&#26029;&#29305;&#24613;): Kumamoto 8:25 (Aso 9:54), 11:51 (13:16), 15:23 (16:45); ordinary cars partly reserved.</li>
<li>Limited express Aso Boy: Kumamoto 9:57 (Aso 11:22), 13:36 (15:03); all seats reserved. JR Kyushu&rsquo;s calendar shows it every day in December 2026; it does not run 25 to 28 January or 15 to 19 February.</li>
<li>One local train runs through: Kumamoto 13:48, Aso 15:41. Other local trains end at Higo-Ozu.</li>
</ul></li>
<li><strong>Back from Aso:</strong> 10:08 (Kumamoto 11:21), 12:12 (13:20), 13:57 (15:05), 15:56 (17:08), 17:25 (18:48); the last through train, a local, 21:56 (23:23).</li>
<li><strong>Bus, Aso Station to Kusasenri and the summit</strong> (Kyushu Sanko Bus, timetable of 11 May 2026, same every day): from Aso Ekimae 9:40, 10:25, 11:50, 12:45, 13:25, 14:10, 14:35; Kusasenri Aso Volcano Museum about 26 minutes later, Aso-sanjo Terminal about 35. Back from Aso-sanjo Terminal 11:05, 11:55, 12:40, 13:15, 13:50, 14:25, 14:50, 15:40 and the last at <strong>16:30</strong> (Aso Ekimae 17:03); from Kusasenri 3 minutes later. Fare 1,000 yen to Kusasenri or Aso-sanjo; Kusasenri to Aso-sanjo 330 yen. The bus company: you may not get on the bus you want when it is crowded, and connections with other transport are not guaranteed. Its page showed no suspension notice on 1 December 2026.</li>
<li><strong>Direct bus, Kumamoto Station to Aso-sanjo:</strong> one round trip a day, reservation required. From Kumamoto Ekimae stop 7 at 9:33 (Sakuramachi Bus Terminal 9:45, the airport 10:29, Kusasenri 11:32, Aso-sanjo Terminal 11:39); back from Aso-sanjo at 16:00, Kumamoto Ekimae 17:59. Fares (from 1 August 2026): 2,000 yen to Kusasenri, 2,200 yen to Aso-sanjo. The timetable on the bus company&rsquo;s page is dated 1 April 2023, so confirm the times when you book: the Kumamoto Highway Bus Reservation Center, <a href="tel:+81570093533">0570-09-3533</a> (9:00 to 17:00).</li>
<li><strong>Highway bus:</strong> the city gives the Yamabiko-go bus about 1 hour 53 minutes between Kumamoto Kotsu Center and Aso Station. We could not read its timetable or fares.</li>
</ul>
""" + sources(["jrktt", "cityguide", "sanko", "jrp"]) + """
<h3>Kusasenri and the Aso Volcano Museum</h3>
<ul>
<li><strong>Aso Volcano Museum</strong>, at Kusasenri: 9:00 to 17:00 (last entry 16:30); adults (junior high and older) 1,300 yen, primary 650 yen, 65 and over 1,100 yen, ages 4 to school age 350 yen. It runs live crater cameras and a real-time projection of the crater, so you can see the crater there while it is closed. <a href="tel:+81967342111">0967-34-2111</a>.</li>
<li><strong>The Aso ropeway:</strong> no official page could be reached on 1 December 2026, so we give nothing for it.</li>
</ul>
""" + sources(["asomuse"])

KUMAMON = """<h2 id="kumamon">Kumamon Square and the city</h2>
<ul>
<li><strong>Kumamon Square</strong>, in the prefecture&rsquo;s words (translated) &ldquo;the base of Kumamon, Kumamoto Prefecture&rsquo;s Sales Manager and Happiness Manager&rdquo;: Tetoria Kumamoto Building 1F, 8-2 Tetori-honcho; 10:00 to 19:00; <a href="tel:+81963279066">096-327-9066</a>.</li>
<li><strong>Stage times</strong> on the December 2026 calendar: most weekdays 14:00 to 14:30; Saturdays 11:30 to 12:00 and 16:30 to 17:00; Sundays 11:30 to 12:00 and 14:00 to 14:30. No stage on Tuesdays 1, 8, 15 and 22 December; two stages a day from 25 to 29 December. The square says Kumamon appears &ldquo;almost every day&rdquo; (translated).</li>
<li><strong>Two mascots:</strong> Kumamon is the prefecture&rsquo;s; the city&rsquo;s own mascot, Higomaru, appears at Josaien.</li>
<li><strong>Tap water:</strong> &ldquo;Kumamoto City&mdash;the prefecture&rsquo;s most populous city&mdash;uses 100% natural groundwater for its tap water.&rdquo;</li>
</ul>
""" + sources(["kumamon", "cityguide", "castle", "pref"])

FOOD = """<h2 id="food">Food</h2>
<p>In the official tourism words, with no restaurants named:</p>
<ul>
<li><strong>Horse meat (basashi):</strong> the prefecture (translated) calls it &ldquo;the representative local dish of Kumamoto&rdquo;: &ldquo;Horse fat has a low melting point, so even the marbled parts melt in the mouth and taste light.&rdquo; The city: &ldquo;Not only specialty restaurants, but also most izakaya (Japanese pubs) have it on their menu.&rdquo;</li>
<li><strong>Kumamoto ramen:</strong> &ldquo;a gentle tonkotsu soup blending pork skull and chicken bones, medium-thick noodles that go down smoothly, topped with garlic chips burnt or fried and &lsquo;mayu&rsquo; (garlic-fried oil) ... Kikurage (wood ear mushroom) is always among the toppings&rdquo; (translated).</li>
<li><strong>Karashi renkon:</strong> &ldquo;boiled lotus root stuffed with spicy mustard and miso, fried in yellow batter&rdquo;, said to have been devised in the Edo period for the sickly third lord, Hosokawa Tadatoshi.</li>
<li><strong>Also named by the city:</strong> Taipiien, &ldquo;a Chinese dish that can only be found in Kumamoto&rdquo;; dagojiru, &ldquo;a special winter dish&rdquo;; ikinari dango (sweet potato and red bean paste in steamed dough); the Aso &ldquo;Red Wagyu&rdquo; (akaushi) rice bowl; and hitomoji guruguru. The prefecture adds Kuma shochu.</li>
</ul>
""" + sources(["pref", "cityguide"])

AIRPORT = """<h2 id="airport">Kumamoto Airport to the city</h2>
<ul>
<li><strong>Airport limousine bus:</strong> no reservation; seats first come, first served. To Kumamoto Sakuramachi Bus Terminal <strong>1,400 yen</strong>, about 45 minutes on the special rapid (platform 3) or 55 minutes (platform 4); to Kumamoto Station 1,400 yen, about 65 minutes (platform 4); Suizenji Koen-mae 1,000 yen, 35 minutes. Fares rose on 1 August 2026 and the timetable changed on 1 November 2026.</li>
<li><strong>To Aso:</strong> the direct bus to Aso-sanjo Terminal, about 1 hour 10 minutes, 1,800 yen (platform 3); the Yamabiko-go to Aso Station, about 1 hour, 1,500 yen. Or the &ldquo;Airport Liner&rdquo; to JR Higo-Ozu Station, 15 minutes, 200 yen (platform 6), for the Hohi Line.</li>
<li>The airport&rsquo;s English pages are machine translated; the Japanese page gives the same fares.</li>
</ul>
""" + sources(["airport", "sanko"])

HELP = """<h2 id="help">Help and emergencies</h2>
<ul>
<li><strong>Emergency:</strong> <a href="tel:110">110</a> for the police, <a href="tel:119">119</a> for fire and ambulance (&ldquo;24 hours, free of charge&rdquo;, in the prefecture&rsquo;s words). The <strong>Japan Visitor Hotline</strong>, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day, 365 days a year, in English, Chinese and Korean, for &ldquo;tourist information or assistance in the case of accidents and emergencies&rdquo;.</li>
<li><strong>If there is a disaster:</strong> the city names the Kumamoto City International Center as its &ldquo;Emergency Response &amp; Evacuation Facility for Foreign Visitors&rdquo;: &ldquo;In the event of a natural disaster, information updates from public organizations and the city will be provided in multiple languages at the Kumamoto International Center. Furthermore, the facility can be used as an evacuation shelter during a disaster.&rdquo; Short-stay visitors can register an email address there for evacuation warnings. 4-18 Hanabatacho, Chuo-ku; <a href="tel:+81963592121">096-359-2121</a>.</li>
<li><strong>Apps:</strong> the city suggests the &ldquo;Safety tips&rdquo; app (in 5 languages) and the &ldquo;Japan Official Travel App&rdquo; for earthquake early warnings, and says &ldquo;Please refer directly to national, prefectural, and municipal administrations for accurate information.&rdquo;</li>
<li><strong>After the earthquake,</strong> the prefecture&rsquo;s safety advice: keep away from block walls and buildings that might fall.</li>
<li><strong>Tourist information:</strong> Kumamoto Station, 9:00 to 17:30 every day (no phone number published); Josaien, 9:00 to 17:30, <a href="tel:+81963225060">096-322-5060</a>.</li>
<li><strong>Kumamoto City&rsquo;s call centre</strong> (Higomaru Call, a Japanese-language page): <a href="tel:+81963341500">096-334-1500</a>, every day 8:00 to 20:00.</li>
<li><strong>Kumamoto Castle:</strong> <a href="tel:+81962235011">096-223-5011</a>. <strong>Aso crater restrictions:</strong> Aso City Hall, <a href="tel:+81967223111">0967-22-3111</a>.</li>
</ul>
""" + sources(["basics", "help", "quake", "cityguide", "castle", "sanko"])

PLAN = """<h2 id="plan">Plan the day</h2>
<p>Most Kumamoto days start and end at Hakata. Our <a href="/blog/hakata-station-guide?src=__SRCQ__">Hakata Station guide</a> has the Shinkansen tracks, the gates, the lockers and the information counters, and the <a href="/hakata-pocket?src=__SRCQ__">Hakata Pocket Guide</a> has the same on your phone, offline. Closer to Fukuoka, our <a href="/blog/dazaifu?src=__SRCQ__">Dazaifu day trip guide</a> has the shrine town about 30 minutes from Tenjin. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with Fukuoka nights and your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Hakata Pocket Guide: no app, works offline</h3>
<p>Your day starts and ends at Hakata: its two gates, the Shinkansen tracks, the subway to Tenjin and the airport, and the lockers, on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/hakata-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Hakata Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 1 December 2026 against JR Kyushu&rsquo;s timetables, the Japan Rail Pass site, Kumamoto Castle, Kumamoto City, the Kumamoto City Transportation Bureau, Shiromegurin, Josaien, Suizenji Jojuen, Kumamoto Prefecture, Kumamon Square, the Japan Meteorological Agency, the Aso Volcano Disaster Prevention Council, Kyushu Sanko Bus, the Aso Volcano Museum, Aso Kumamoto Airport and JNTO. Train and bus times come from the timetables valid on that day. Where the official sources differ (the tram day pass, the time from the station to the castle) we give both. Where an official page did not tell us something (whether the castle took new damage in July 2026, an ATM at Kumamoto Station, the regular Shinkansen fare, the tram&rsquo;s first and last times, the Aso ropeway, whether Aso is inside the JR Kyushu Rail Pass&rsquo;s northern area) we say so instead of guessing. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>2 Dec 2026:</strong> first version: the 2026 earthquake note, the Shinkansen from Hakata, Kumamoto Station, the tram and loop bus, Kumamoto Castle, Josaien, Suizenji, Mount Aso, Kumamon Square, food, the airport bus and help.</li>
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
    + _card("Nagasaki Day Trip from Fukuoka 2026", "The train from Hakata, the tram, the Peace Park, Glover Garden and Gunkanjima in one day.", "/blog/nagasaki-day-trip", "Destination Guide")
    + _card("Dazaifu Day Trip from Fukuoka 2026/27", "The train from Tenjin and the cashless Tabito bus from Hakata, last trains back, the shrine and its museums.", "/blog/dazaifu", "Destination Guide")
    + '    </div>\n</div>')

# ---- tours box: a search for Kumamoto (partner D7IXONS, its own cmp so clicks can be told apart), as in w101 and w112.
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

GYG_Q = "kumamoto"
GYG_CMP = "ps-kumamoto-gyg"
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-kumamoto").replace("__HEAD__", "Tours in Kumamoto and around Aso")
           .replace("__BLURB__", "Guided tours of Kumamoto and trips towards Aso, as listed by our partner. Check what is included, the meeting point, the pick-up and how a tour handles the Aso crater restrictions before you book.")
           .replace("__MORE__", "See more tours in Kumamoto")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", "Kumamoto").replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w101's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-kumamoto-picks"
GYG_PICKS = [("Kumamoto Castle and city tours", "kumamoto castle tour"),
             ("Mount Aso tours", "mount aso tour"),
             # 2 Dec 2026 (owner): GetYourGuide's best-seller list for Japan, their top seller out of Fukuoka
             ("Takachiho Gorge and Mt Aso day trips from Fukuoka", "takachiho aso day trip from fukuoka")]
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">Tours by theme</strong> (partner link): %s</p>') % (
    GYG_PICKS_PID, " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-kumamoto-%d" % (quote(q), GYG_PARTNER, n)), lab)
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
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published December 2, 2026 · Last updated December 2026 · Facts checked 1 Dec 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    WARN_CSS,
    '<p>Kumamoto is about 33 minutes from Hakata on the Kyushu Shinkansen, close enough for a day trip from Fukuoka. '
    'This guide puts the official answers in one place: the trains there and back, Kumamoto Station, the tram and the castle loop bus, '
    'Kumamoto Castle, Suizenji Jojuen, getting to Mount Aso and where to get help, with a clear note where we could not confirm something.</p>',
    QUAKE,
    toc_html,
    QUICK,
    SHINKANSEN,
    STATION,
    AROUND,
    CASTLE,
    JOSAIEN,
    SUIZENJI,
    ASO,
    GYG_BOX,
    GYG_PICKS_ROW,
    KUMAMON,
    FOOD,
    AIRPORT,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Planning more of Kyushu?</strong> Our <a href="/blog/nagasaki-day-trip">Nagasaki day trip guide</a> and <a href="/blog/beppu-hells">Beppu Hells guide</a> '
    'cover two more trips by train from Hakata.\n</div>',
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
           'read on 1 December 2026. Timetables, fares, passes and opening hours change, so check them for your date.</p>\n'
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, 1 Dec 2026)
    __import__("hero_scene").scene("castle-dawn"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Destination Guide • Japan · Published 2 Dec 2026 · __READ__ min read</div>',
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
for _bad in ("Hakuba", "Nagano", "Alpico", "Shirakawa-go", "Takayama", "Golden Gai", "Tenmangu", "Futsukaichi", "Komyozenji", "umegae", "lift pass", "kanazawa-pocket", "tokyo-pocket"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover text from another guide in the Kumamoto article: %r" % _bad)
# the note's gaps (kumamoto-sources.md): no ATM claimed at Kumamoto Station, no phone number for its tourist information
# centre, no Aso ropeway hours or fares, no tram first or last times
_txt = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", _vis))
if re.search(r"\bthere (?:is|are) (?:an )?ATMs? (?:inside|at|in) (?:the |JR )?Kumamoto Station", _txt, re.I):
    die("an ATM at Kumamoto Station is claimed, but no official page names one")
_rope = re.search(r"Aso ropeway:(.{0,160})", _txt)
if not _rope or re.search(r"\d{1,2}:\d\d|yen", _rope.group(1)):
    die("the Aso ropeway line must give no hours or fares (no official page was reached)")
# the castle's status caveat and both tram day-pass figures must be on the page
for _need in ("dated December 2025, before the July 2026 earthquake", "No official page we read says whether the castle took new damage",
              "adults 700 yen", "adults 500 yen", "Adult: 500 yen", "2,890 yen", "Suica and nimoca, including mobile versions, cannot be used",
              "people with asthma; people with bronchial disease; people with heart disease; people feeling unwell"):
    if _need not in _txt.replace("&ldquo;", "").replace("&rdquo;", "") and _need not in html.unescape(_txt):
        die("missing on the page: %r" % _need)
# quiet tone (owner, 2 Dec 2026): no exclamation marks or hype words in our visible text
_plain = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"<style[^>]*>.*?</style>", "", _vis.replace(share, ""), flags=re.S))))   # the share row's own JS says "Copied!"
if "!" in _plain:
    die("exclamation mark in the visible text: %r" % _plain[max(0, _plain.index("!") - 60):_plain.index("!") + 5])
for _w in ("must-see", "must see", "must-eat", "must eat", "hidden gem", "stunning", "breathtaking", "amazing", "unmissable", "bucket list"):
    if _w in _plain.lower():
        die("hype word in the visible text: %r" % _w)
# the earthquake note: right after the intro, in the neutral grey box (never the red warning style), with no partner block
# inside it and none before the next section heading
_q0 = BODY.find('<div class="ps-about" id="earthquake">')
if _q0 < 0 or BODY.find("ps-warn", _q0, BODY.find("</div>", _q0)) >= 0:
    die("the earthquake note is missing or not in the neutral .ps-about box")
_q1 = BODY.find('<div class="ps-card" id="quick">', _q0)
if _q1 < 0 or "data-ps-placement" in BODY[max(0, _q0 - 1500):_q1] or "sponsored" in BODY[max(0, _q0 - 1500):_q1]:
    die("a partner block sits in or next to the earthquake note")
# D47: no partner names in our own words (the partner links' own URLs are allowed)
_words = re.sub(r'(href|src)="[^"]*"', "", _vis)
for _p in ("GetYourGuide", "Airalo", "Klook", "Arigato", "Japan Bullet Train", "japan-bullettrain"):
    if _p.lower() in re.sub(r"<[^>]+>", " ", _words).lower():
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
for _pid in ("jw-shinkansen-kumamoto", "gyg-kumamoto", "gyg-kumamoto-picks", "airalo-kumamoto"):
    if page.count('data-ps-placement="%s"' % _pid) != 1:
        die("placement %s not on the page exactly once" % _pid)
PUB = os.path.join(ROOT, "public")
for _p in ("hakata-pocket.html", "japan.html", "japan-budget.html", "blog/hakata-station-guide.html", "blog/dazaifu.html",
           "blog/nagasaki-day-trip.html", "blog/beppu-hells.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/dazaifu" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Dazaifu card (anchor for the new card) was not found: run w113 first")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Kumamoto: title card with a simple drawing of a Japanese castle at dawn" width="680" height="340" loading="lazy">\n'
            '            <div class="blog-card-body">\n'
            '                <span class="tag">Destination Guide</span>\n'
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


def make_card_img(write=False):
    """A plain title card in quiet colours, in the style of the other route cards: the name and a simple castle
    silhouette (stone base, two roofs, a smaller turret) at dawn. No people, no damage, nothing dramatic."""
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
    c0, c1 = (24, 30, 52), (92, 98, 122)   # deep slate to a soft dawn grey
    for y in range(H * S):
        for x in range(W * S):
            t_ = min(1.0, max(0.0, (y / (H * S)) * 0.8 + (x / (W * S)) * 0.2))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t_) for i in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    big = ImageFont.truetype(fb, 52 * S)
    small = ImageFont.truetype(fr, 21 * S)
    d.text((44 * S, 88 * S), "Kumamoto", font=big, fill=(255, 255, 255))
    d.text((44 * S, 152 * S), "day trip from Fukuoka", font=ImageFont.truetype(fb, 28 * S), fill=(255, 255, 255))
    d.text((46 * S, 218 * S), "Shinkansen, castle, Aso", font=small, fill=(214, 222, 232))
    # a low hill line along the bottom
    d.polygon([(0, 300 * S), (200 * S, 288 * S), (420 * S, 296 * S), (680 * S, 282 * S), (680 * S, H * S), (0, H * S)], fill=(20, 24, 40))
    sil = (14, 16, 28)
    def roof(cx, y, half, h):
        """A curved castle roof: a wide eave line with a raised centre."""
        d.polygon([((cx - half) * S, (y + h) * S), ((cx - half + 10) * S, (y + h - 6) * S), ((cx - 14) * S, y * S),
                   ((cx + 14) * S, y * S), ((cx + half - 10) * S, (y + h - 6) * S), ((cx + half) * S, (y + h) * S)], fill=sil)
    # the main keep: sloping stone base, three storeys with roofs
    cx = 540
    d.polygon([((cx - 92) * S, 300 * S), ((cx - 72) * S, 236 * S), ((cx + 72) * S, 236 * S), ((cx + 92) * S, 300 * S)], fill=sil)
    for (half, top, bot) in ((64, 200, 236), (48, 166, 200), (34, 136, 166)):
        d.rectangle(((cx - half + 8) * S, top * S, (cx + half - 8) * S, bot * S), fill=sil)
        roof(cx, top - 4, half + 6, 14)
    roof(cx, 114, 26, 22)
    # the smaller turret to the left
    tx = 430
    d.polygon([((tx - 46) * S, 300 * S), ((tx - 36) * S, 262 * S), ((tx + 36) * S, 262 * S), ((tx + 46) * S, 300 * S)], fill=sil)
    d.rectangle(((tx - 26) * S, 236 * S, (tx + 26) * S, 262 * S), fill=sil)
    roof(tx, 230, 34, 12)
    roof(tx, 212, 22, 16)
    # a few lit windows, soft and warm
    for (x, y) in ((520, 214), (540, 214), (560, 214), (532, 180), (548, 180), (424, 246), (436, 246)):
        d.rectangle(((x - 3) * S, (y - 4) * S, (x + 3) * S, (y + 4) * S), fill=(236, 214, 160, 170))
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

