#!/usr/bin/env python3
"""
Changed 1 Dec 2026 (owner): the tours and tickets box, its "Popular" row and its widget script are gone from this page;
in their place the Hiroshima food and sake tours box (tools/arigato_row.py box(), two photo cards, placement arigato-<page>).
w96: new page /blog/osaka-to-hiroshima (30 Nov 2026). A route article for the searches "osaka to hiroshima" and
"hiroshima day trip from osaka" (Keyword Planner, US/UK/CA/AU): the fastest train and its time, the trains the Japan
Rail Pass covers and the Nozomi rule, the passes (Japan Rail Pass with the NOZOMI MIZUHO ticket, JR West's
Kansai-Hiroshima Area Pass and the discounted Sanyo Shinkansen one-way ticket, in the operators' own words), the big
luggage rule, first and last trains both ways, a day trip against a night in Hiroshima (the Peace Park and museum and
Miyajima, timed from the museum's hours and ticket slots, the ferries and the last trains back), arriving at Hiroshima
Station and the trip cost calculator. Built from the Hiroshima Station generator (w95): same template, helpers,
partner-block helpers, Sources list and title-card hero. No Pocket Guide of its own: it sends readers to the Hiroshima
Station and Miyajima Pocket Guides.

Run from the repo root:  python3 tools/w96_osaka_to_hiroshima_page.py
Then: w48 and w49 (the trip picker, Osaka and Hiroshima ticked), w64, w88, w65, w66, w69, w75 (Packy, topic
"hiroshima"), w76 and w72 (see CLAUDE.md for the order). It is a route article, not a station guide, so it gets a
card on /blog (this script) and no card on Travel Essentials (w59 lists the Pocket Guides' articles).

Facts: ONLY from docs/research/hiroshima-sources.md (its "Osaka to Hiroshima by Shinkansen" section was added for this
page on 30 Nov 2026: the NOZOMI MIZUHO ticket price Shin-Osaka - Hiroshima, the last trains back by train type, the
Kansai-Hiroshima Area Pass re-read, the discounted one-way ticket) and docs/research/miyajima-sources.md, plus the
Japan basics note for JNTO's Shinkansen rules (train types, the baggage reservation is free, JR West's ticket rules).
Shinkansen times were read from JR Central's image timetable, so the page says "about" and links the timetable. Not
confirmed, so the page gives an action instead: the regular Shinkansen fare Shin-Osaka - Hiroshima, the last Hikari or
Sakura from Shin-Osaka, the minutes from Osaka Station to Shin-Osaka, whether the Kansai-Hiroshima Area Pass covers
Nozomi and Mizuho, and the last JR trains from Miyajimaguchi to Hiroshima.

Partner blocks (no Klook, no hotels, no car rental): the Shinkansen tickets box the Japan station guides already carry
(the same tracked link, copied from the Shin-Osaka guide; placement jw-shinkansen-osaka-to-hiroshima), a tours and
tickets search for Hiroshima (placement gyg-osaka-to-hiroshima, cmp ps-osaka-to-hiroshima-gyg) and the eSIM tiles
copied from the Japan guide (placement airalo-osaka-to-hiroshima). SafetyWing comes from w64. Added 30 Nov 2026
(owner-approved): one targeted tour search under the tours box, "Hiroshima and Miyajima day trips from Osaka"
(placement gyg-osaka-to-hiroshima-picks, cmp ps-osaka-to-hiroshima-1), outside the box so it stays if the widget fails.

Hero: no photo, a plain dark title card as on the Hiroshima Station guide. The blog card image
public/images/osaka-to-hiroshima-card-680.webp is drawn here with Pillow in the same style (dark gradient, title, a
bullet train in brand green); an existing copy is kept. og:image stays og-default.png (CLAUDE.md).

What it does (idempotent):
  1. Builds public/blog/osaka-to-hiroshima.html from the site template taken from
     public/blog/japan-travel-packing-guide.html (head, CSS, nav, footer, tracking scripts) plus new body content.
  2. Makes public/images/osaka-to-hiroshima-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Hiroshima to Miyajima card.
  4. Adds one sentence linking to the new page in the Japan guide (marker: osaka-to-hiroshima link), right after the
     Hiroshima Station sentence that w95 adds.
  5. Adds the page to public/sitemap.xml (and moves the Japan guide's lastmod forward, never back).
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
OSAKA_GUIDE = os.path.join(BLOG, "osaka-station-guide.html")   # source of the Shinkansen tickets box
SLUG = "osaka-to-hiroshima"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-11-30"
READ_MIN = 12   # placeholder only: w69 sets the real read time from the words on the page

TITLE = "Osaka to Hiroshima 2026: Shinkansen, JR Pass, Day Trip or Overnight | PackSmart Blog"
H1 = "Osaka to Hiroshima 2026: Shinkansen, JR Pass, Day Trip or Overnight"
DESC = ("Osaka to Hiroshima by Shinkansen: train times, which trains the JR Pass covers, the last trains back, and an "
        "honest day trip to the Peace Park and Miyajima.")
KEYWORDS = ("Osaka to Hiroshima, Hiroshima day trip from Osaka, Shin-Osaka to Hiroshima Shinkansen, Osaka to Hiroshima JR Pass, "
            "Nozomi JR Pass Hiroshima, Kansai-Hiroshima Area Pass, last Shinkansen Hiroshima to Osaka, Osaka to Miyajima day trip")
CARD_IMG = "osaka-to-hiroshima-card-680.webp"
CARD_TEXT = ("The fastest trains, what the Japan Rail Pass covers, first and last trains both ways, and an honest day trip "
             "to the Peace Park and Miyajima.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources (docs/research/hiroshima-sources.md and miyajima-sources.md), checked 30 November 2026
CHECKED = "Checked 30 November 2026."
_HD = "https://www.hiroden.co.jp/"
_PM = "https://hpmmuseum.jp/modules/"
_DV = "https://dive-hiroshima.com/en/information/"
_JP = "https://japanrailpass.net/en/"
_JF = "https://jr-miyajimaferry.co.jp/en/"
SRC = {
    "jrc": ("https://global.jr-central.co.jp/en/info/timetable/", "JR Central: Shinkansen timetable (basic timetable from 14 March 2026)"),
    "osakainfo": ("https://osaka-info.jp/en/information/to-osaka/", "Osaka Convention &amp; Tourism Bureau: getting to Osaka"),
    "jnto": ("https://www.japan.travel/en/plan/getting-around/shinkansen/", "JNTO: the Shinkansen"),
    "jrwbasics": ("https://www.westjr.co.jp/travel-information/en/train-usage-guide/howto/basics/", "JR West: tickets you need"),
    "jrwsearch": ("https://www.westjr.co.jp/travel-information/en/tickets-passes/route-search/", "JR West: online ticket search"),
    "jrproute": (_JP + "about_jrp/route/", "Japan Rail Pass: where it is valid"),
    "jrpnozomi": (_JP + "use/special-ticket/", "Japan Rail Pass: the NOZOMI MIZUHO ticket"),
    "jrpall": ("https://japanrailpass.net/assets/pdf/special-ticket/en/price_for_all_sections_new.pdf", "Japan Rail Pass: NOZOMI MIZUHO ticket prices for all sections (PDF)"),
    "jrpbag": (_JP + "use/oversized-baggage/", "Japan Rail Pass: big suitcases on the Shinkansen"),
    "jrwkh": ("https://www.westjr.co.jp/travel-information/en/tickets-passes/jrwest-rail-pass/kansai_hiroshima/", "JR West: Kansai-Hiroshima Area Pass"),
    "jrwsanyo": ("https://www.westjr.co.jp/travel-information/en/tickets-passes/oneway/sanyo-shinkansen/", "JR West: SANYO-SHINKANSEN One-way Ticket"),
    "jrmap": ("https://www.westjr.co.jp/global/en/timetable/pdf/station_hiroshima.pdf", "JR West: Hiroshima Station map (PDF, as of 5 June 2026)"),
    "city25b": ("https://www.city.hiroshima.lg.jp/www/koho/shimintoshiseir070715/shimintoshisei/topics/top01.html", "Hiroshima City: the tram into the station building (Japanese, July 2025)"),
    "hdmap": (_HD + "en/s-routemap.html", "Hiroden: route map and travel times"),
    "hdsched": (_HD + "en/s-schedules.html", "Hiroden: tram timetables"),
    "hdfare": (_HD + "en/s-fares.html", "Hiroden: tram fares"),
    "pmtop": ("https://hpmmuseum.jp/?lang=eng", "Hiroshima Peace Memorial Museum: hours, admission and days closed"),
    "pmweb": (_PM + "news/index.php?action=PageView&page_id=601&lang=eng", "Hiroshima Peace Memorial Museum: WEB ticket times"),
    "pmaccess": (_PM + "info/index.php?action=PageView&page_id=154&lang=eng", "Hiroshima Peace Memorial Museum: access"),
    "divepark1": (_DV + "faq-004/", "Dive! Hiroshima: FAQ on the Peace Park and the Dome"),
    "diveacc": (_DV + "access-miyajima/", "Dive! Hiroshima: how to get to Miyajima"),
    "divetic": (_DV + "tourist_information_centers/", "Dive! Hiroshima: tourist information centers"),
    "divelug": (_DV + "post-38345/", "Dive! Hiroshima: luggage storage and delivery"),
    "jfaccess": (_JF + "access/", "JR West Miyajima Ferry: access"),
    "jftt": (_JF + "timetable/", "JR West Miyajima Ferry: timetable"),
    "jffare": ("https://jr-miyajimaferry.co.jp/fare", "JR West Miyajima Ferry: fares (Japanese)"),
    "mksched": ("https://www.miyajima-matsudai.co.jp/en/schedule.html", "Miyajima Matsudai Kisen: timetable"),
    "taxcity": ("https://www.city.hatsukaichi.hiroshima.jp/soshiki/9/108494.html", "Hatsukaichi City: Miyajima Visitor Tax (Japanese)"),
    "shrine": ("https://www.itsukushimajinja.jp/en/admission.html", "Itsukushima Shrine: hours and admission"),
    "tide": ("https://www.miyajima.or.jp/english/sio/sio.php", "Miyajima Tourist Association: tide information"),
    "mtafaq": ("https://www.miyajima.or.jp/faq.html", "Miyajima Tourist Association: FAQ (Japanese)"),
    "ropeway": ("https://miyajima-ropeway.info/english/", "Miyajima Ropeway: hours and service"),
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


airalo = block("airalo-japan").replace("airalo-japan", "airalo-osaka-to-hiroshima")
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


# ---------------------------------------------------------------- body content
def esc(s):
    return html.escape(s, quote=False)


def ext(k, label):
    """an inline link to an official page (opens in a new tab)"""
    return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (SRC[k][0], label)


FAQ = [
    ("How long is the Shinkansen from Osaka to Hiroshima?",
     "About 1 hour 25 minutes on the fastest trains, the Nozomi and Mizuho, from Shin-Osaka (for example a Nozomi at about 7:11 reaches Hiroshima about 8:37 "
     "in JR Central's basic timetable). A Hikari or Sakura takes about 1 hour 30 to 35 minutes; Osaka's tourism bureau rounds the trip to 1 hour 30 minutes. "
     "All Shinkansen leave from Shin-Osaka, not from Osaka Station, so add the hop from Umeda."),
    ("Can I use the JR Pass on the Nozomi to Hiroshima?",
     "Not on its own. The Japan Rail Pass is not valid on any seat of a Nozomi or Mizuho; take a Hikari or Sakura instead, which run the same route a little more slowly. "
     "Or buy an [ONLY WITH JAPAN RAIL PASS] NOZOMI MIZUHO Ticket before you board, one per ride: Shin-Osaka to Hiroshima costs 4,170 yen for an adult "
     "and 2,080 yen for a child (Japan Rail Pass site, checked 30 November 2026)."),
    ("What is the last train from Hiroshima to Osaka?",
     "In JR Central's basic timetable from 14 March 2026, the last Shinkansen from Hiroshima to Shin-Osaka is a Mizuho at about 22:12, arriving about 23:37. "
     "The last one the Japan Rail Pass covers without the extra ticket is a Hikari at about 21:59, arriving about 23:32. "
     "Not every train is listed in that timetable, so check the time for your date before you plan the evening."),
    ("Can I do Hiroshima as a day trip from Osaka?",
     "Yes, if you start early: about 1 hour 25 minutes each way on the fastest trains, and Shinkansen back to Shin-Osaka until about 22:12. "
     "The Peace Memorial Park and museum fit easily. Adding Miyajima makes a long, rushed day: Miyajima's tourist association says most visitors spend 2 to 3 hours there, "
     "and from Hiroshima Station it is about 30 minutes by JR to Miyajimaguchi, about 5 minutes on foot to the pier and a 10-minute ferry, each way. A night in Hiroshima gives you the island's evening light-up and an unhurried museum visit."),
    ("Which station in Osaka does the Shinkansen to Hiroshima leave from?",
     "Shin-Osaka. Osaka Station (Umeda) has no Shinkansen. Osaka's tourism bureau says JR and Osaka Metro trains run between Osaka Station and Shin-Osaka every 5 to 10 minutes."),
    ("How much is the Shinkansen from Osaka to Hiroshima?",
     "The regular fare was not on the official pages we could read, so check it at a JR ticket machine or in JR West's online ticket search before you buy. "
     "Official figures we could confirm: the NOZOMI MIZUHO ticket for Japan Rail Pass holders, 4,170 yen Shin-Osaka to Hiroshima; and JR West's discounted "
     "SANYO-SHINKANSEN One-way Ticket for foreign visitors, 7,900 yen from Osaka City to Hiroshima City, which is sold only through travel agencies outside Japan."),
    ("Does the Kansai-Hiroshima Area Pass cover the Shinkansen?",
     "Yes, between Shin-Osaka and Hiroshima: JR West lists reserved seats on the Sanyo Shinkansen on that stretch, plus JR lines in the area and the JR ferry to Miyajima, "
     "for 5 days at 17,000 yen (child 8,500 yen; JR West says its prices are as of 1 August 2024). It does not cover Hiroshima to Hakata or the Shinkansen to Tokyo. "
     "Its page does not say whether Nozomi and Mizuho are included, so ask at the JR ticket office when you reserve."),
    ("Do I need to book a seat for my big suitcase?",
     "Yes, if it is large. On the Tokaido, Sanyo and Kyushu Shinkansen, luggage with total dimensions of 160 to 250 cm needs an advance reservation "
     "for both your seat and the baggage area. JNTO says there is no extra charge for reserving the space."),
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
    "about": [{"@type": "City", "name": "Osaka"}, {"@type": "City", "name": "Hiroshima"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Osaka to Hiroshima", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)



TOC = [
    ("quick", "Quick answer: fastest train, the JR Pass, last trains"),
    ("trains", "The trains: Nozomi, Mizuho, Sakura, Hikari, Kodama"),
    ("passes", "The Japan Rail Pass and the regional passes"),
    ("luggage", "Big suitcases: reserve a seat with space"),
    ("first-last", "First and last trains, both ways"),
    ("day-trip", "Day trip or overnight? A sample day"),
    ("arriving", "Arriving at Hiroshima Station"),
    ("costs", "What it costs: the trip planner"),
    ("save-offline", "The Hiroshima and Miyajima Pocket Guides"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "trains": "Trains", "passes": "JR Pass", "luggage": "Big luggage", "first-last": "First and last",
    "day-trip": "Day trip", "arriving": "Arriving", "costs": "Costs", "save-offline": "Pocket Guides", "sources": "Sources",
    "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Fastest train, last train"),
    ("trains", "&#128644;", "Trains", "About 1 h 25 min"),
    ("passes", "&#127915;", "JR Pass", "The Nozomi rule"),
    ("first-last", "&#128338;", "First and last", "Both ways"),
    ("day-trip", "&#9961;&#65039;", "Day trip", "Peace Park and Miyajima"),
    ("arriving", "&#128650;", "Arriving", "Tram from 2F"),
    ("luggage", "&#129523;", "Big luggage", "160 to 250 cm"),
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
<h2>Quick answer: Osaka to Hiroshima</h2>
<ul>
<li><strong>Fastest:</strong> a <strong>Nozomi</strong> or <strong>Mizuho</strong> Shinkansen from <strong>Shin-Osaka</strong>, about <strong>1 hour 25 minutes</strong> (for example about 7:11 to 8:37). All Shinkansen leave from Shin-Osaka, not Osaka Station.</li>
<li><strong>From Umeda:</strong> JR and Osaka Metro trains run between Osaka Station and Shin-Osaka every 5 to 10 minutes (Osaka&rsquo;s tourism bureau).</li>
<li><strong>Japan Rail Pass:</strong> covers the <strong>Hikari, Sakura and Kodama</strong>, not the Nozomi or Mizuho. A Hikari or Sakura takes about 1 hour 30 to 35 minutes. For a Nozomi, buy the extra NOZOMI MIZUHO ticket first: 4,170 yen Shin-Osaka to Hiroshima (__JRPNOZOMI__, checked 30 Nov 2026).</li>
<li><strong>Last train back to Shin-Osaka:</strong> about <strong>22:12</strong> (Mizuho). With the Japan Rail Pass alone, about <strong>21:59</strong> (Hikari).</li>
<li><strong>Big suitcase</strong> (160 to 250 cm in total): reserve a seat with the baggage area before you board.</li>
<li><strong>Day trip?</strong> Yes for the Peace Park and museum. With Miyajima as well it is a long day; a night in Hiroshima is easier.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">Times were read from JR Central&rsquo;s basic timetable from 14 March 2026, which does not list every train: check __JRC__ for your date.</p>
</div>""".replace("__JRPNOZOMI__", ext("jrpnozomi", "Japan Rail Pass site")).replace("__JRC__", ext("jrc", "the timetable"))

TRAINS = """<h2 id="trains">The trains: Nozomi, Mizuho, Sakura, Hikari, Kodama</h2>
<p>Osaka to Hiroshima is one stretch of the <strong>Sanyo Shinkansen</strong>, which runs from Shin-Osaka to Hakata. There is no change of train. Osaka&rsquo;s tourism bureau puts the trip at about 1 hour 30 minutes; the faster trains take a little less. The times below are examples read from JR Central&rsquo;s timetable, which is published as images, so they are <strong>approximate</strong>. Check __JRC__ for your train.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Train</th><th>Shin-Osaka to Hiroshima, example</th><th>Japan Rail Pass</th></tr></thead>
<tbody>
<tr><td><strong>Nozomi</strong></td><td>About 7:11 to 8:37 (about 1 h 26 min)</td><td>Not valid on its own: buy the NOZOMI MIZUHO ticket</td></tr>
<tr><td><strong>Mizuho</strong></td><td>About 6:00 to 7:26 (the first train of the day)</td><td>Not valid on its own: buy the NOZOMI MIZUHO ticket</td></tr>
<tr><td><strong>Sakura</strong></td><td>About 6:25 to 7:58</td><td>Valid</td></tr>
<tr><td><strong>Hikari</strong></td><td>About 7:34 to 9:05</td><td>Valid</td></tr>
<tr><td><strong>Kodama</strong></td><td>Slower, with more stops; check the timetable</td><td>Valid</td></tr>
</tbody></table></div>
<ul>
<li><strong>Stops:</strong> JNTO says the Nozomi &ldquo;stops at fewer stations&rdquo;. On the evening timetable from Hiroshima, a Kodama takes about 62 minutes to Okayama where a Hikari takes about 42, and some Kodama end at Okayama, so check where yours goes.</li>
<li><strong>Busy periods:</strong> &ldquo;All seats on Nozomi trains on the Tokaido and Sanyo Shinkansen are reserved seats during the major peak periods&rdquo; (JR Central). This winter that is 25 December 2026 to 5 January 2027 and 9 to 11 January 2027 (JR Central and JR West, checked 1 December 2026).</li>
<li><strong>Tickets:</strong> JR West says you need a limited express ticket (reserved or non-reserved) in addition to the basic fare ticket. You can book Sanyo Shinkansen seats online with JR West from one month before, from 10:00 Japan time (__JRWSEARCH__).</li>
<li><strong>The fare:</strong> the regular fare from Shin-Osaka to Hiroshima was not on the official pages we could read. Check it at a JR ticket machine or in JR West&rsquo;s online ticket search before you buy, and compare the passes below.</li>
</ul>

<h3>From Osaka Station (Umeda) to Shin-Osaka</h3>
<p>&ldquo;If you use the Shinkansen, the terminal is Shin-Osaka. Osaka Station is the key station for accessing the city, and JR and Osaka Metro run frequently between Shin-Osaka Station and Osaka Station every 5 to 10 minutes&rdquo; (Osaka Convention &amp; Tourism Bureau). Leave time for the change and to find the Shinkansen gates. Our <a href="/blog/osaka-station-guide">Shin-Osaka and Osaka Station guide</a> shows the lines, platforms and lockers at both.</p>
""" + sources(["jrc", "osakainfo", "jnto", "jrwbasics", "jrwsearch"], "Times were read from timetable images: check the official timetable for your train.")
TRAINS = TRAINS.replace("__JRC__", ext("jrc", "JR Central&rsquo;s timetable")).replace("__JRWSEARCH__", ext("jrwsearch", "JR West"))

PASSES = """<h2 id="passes">The Japan Rail Pass and the regional passes</h2>
<h3>Japan Rail Pass: the Nozomi rule</h3>
<ul>
<li>&ldquo;The JAPAN RAIL PASS is not valid for any seats, reserved or non-reserved, on &lsquo;NOZOMI&rsquo; and &lsquo;MIZUHO&rsquo; trains on the Tokaido, Sanyo and Kyushu Shinkansen lines. Please use &lsquo;HIKARI,&rsquo; &lsquo;SAKURA,&rsquo; &lsquo;KODAMA&rsquo; and &lsquo;TSUBAME&rsquo; trains.&rdquo; Between Osaka and Hiroshima that means a Hikari or Sakura, a few minutes slower than a Nozomi.</li>
<li><strong>The extra ticket:</strong> with a valid pass, an [ONLY WITH JAPAN RAIL PASS] NOZOMI MIZUHO Ticket lets you ride a Nozomi or Mizuho. <strong>Shin-Osaka to Hiroshima: 4,170 yen adult, 2,080 yen child</strong>, tax included, the same price for a reserved, non-reserved or Green Car seat on the ticket (__JRPALL__, checked 30 Nov 2026).</li>
<li><strong>Buy one for each ride</strong>, before you board: from one month before until the day itself, at reserved-seat ticket machines, JR ticket offices (Midori-no-madoguchi), Travel Centers and some travel agencies. It is valid for one day; seats are limited, so it can sell out even when the train has empty seats.</li>
<li><strong>Rules worth knowing:</strong> if you get off before the station on the ticket, the rest of it is no longer valid. A reserved or Green Car ticket can be changed once, before the train leaves. Refunds before travel cost 340 yen (reserved or Green) or 220 yen (non-reserved); &ldquo;After the start of travel ... No refund will be granted.&rdquo;</li>
</ul>

<h3>JR West&rsquo;s Kansai-Hiroshima Area Pass</h3>
<ul>
<li>&ldquo;Get unlimited rides from Kansai to Hiroshima! It also includes the use of JR West Miyajima Ferry for Miyajima Island!&rdquo; <strong>5 days, 17,000 yen adult, 8,500 yen child</strong>; JR West says &ldquo;Prices are subject to change&rdquo; and that its page is &ldquo;current as of August 1, 2024&rdquo; (__JRWKH__).</li>
<li><strong>Shinkansen:</strong> &ldquo;Reserved seats on Bullet Train &lsquo;SANYO SHINKANSEN&rsquo; (Shin-Osaka&hArr;Hiroshima)&rdquo;; its table also marks non-reserved seats as valid, and Green Cars as needing extra tickets. It does <strong>not</strong> cover Hiroshima to Hakata, the Tokaido Shinkansen to Tokyo or the Kyushu Shinkansen.</li>
<li><strong>Not confirmed:</strong> the page does not name the train types, so it does not say whether Nozomi and Mizuho are included. Ask at the JR ticket office when you reserve your seats.</li>
<li><strong>Also covered:</strong> JR West local and rapid trains in the area, limited expresses such as HARUKA (Kansai Airport) and the <strong>JR West Miyajima Ferry</strong> (the 100-yen Miyajima visitor tax is paid separately). The pass runs on consecutive days.</li>
<li><strong>Who can buy it:</strong> &ldquo;A rail pass user must be holding a passport issued by a foreign government&rdquo; and entering Japan as a &ldquo;Temporary Visitor&rdquo;. Buy it from a travel agency abroad, through JR-WEST ONLINE TRAIN RESERVATION (credit card, from one month before) or from a travel agency in Japan. To collect it at a ticket machine you need a passport with an IC chip; otherwise use the ticket office.</li>
</ul>

<h3>The discounted SANYO-SHINKANSEN One-way Ticket</h3>
<p>JR West sells a discounted one-way Shinkansen ticket to foreign visitors with &ldquo;Temporary Visitor&rdquo; status: <strong>Osaka City to Hiroshima City 7,900 yen adult, 3,950 yen child</strong>, ordinary car, reserved or non-reserved (__JRWSANYO__, checked 30 Nov 2026). It is bought only as an e-ticket from selected travel agencies outside Japan: &ldquo;The &lsquo;Discounted One-way Ticket&rsquo; is not available for purchase within Japan.&rdquo;</p>
<p><strong>Which is cheaper</strong> depends on the rest of your trip and on the regular fare, which we could not confirm. Compare at the JR ticket office or JR West&rsquo;s site before you buy.</p>
""" + sources(["jrproute", "jrpnozomi", "jrpall", "jrwkh", "jrwsanyo"])
PASSES = (PASSES.replace("__JRPALL__", ext("jrpall", "Japan Rail Pass price table")).replace("__JRWKH__", ext("jrwkh", "JR West"))
          .replace("__JRWSANYO__", ext("jrwsanyo", "JR West")))

LUGGAGE = """<h2 id="luggage">Big suitcases: reserve a seat with space</h2>
<ul>
<li>On the Tokaido, Sanyo and Kyushu Shinkansen, for baggage with &ldquo;total dimensions ... 160 cm to 250 cm&rdquo;, &ldquo;passengers are required to make an advance reservation for both their seat and baggage area&rdquo; (__JRPBAG__). JNTO says there is no extra charge for reserving the space.</li>
<li><strong>On a day trip</strong>, leave the big bag in Osaka. In Hiroshima Station the luggage service (Crosta Hiroshima) keeps bags for 800 yen a piece, 1,000 yen for a large piece (the three sides add up to 140 cm or more, or one side is 69 cm or more), 9:00 to 20:00 every day, and can deliver to 65 hotels in the city the same day if you hand the bag in by 14:00 (1,500 yen a piece). JR&rsquo;s station map marks coin lockers too, but not their sizes or prices.</li>
</ul>
""" + sources(["jrpbag", "jnto", "divelug", "jrmap"])
LUGGAGE = LUGGAGE.replace("__JRPBAG__", ext("jrpbag", "Japan Rail Pass site"))

FIRSTLAST = """<h2 id="first-last">First and last trains, both ways</h2>
<p>From JR Central&rsquo;s basic timetable from 14 March 2026, read from images, so <strong>about</strong>. Extra trains run on busy days and not every train is listed: check __JRC__ for your date.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Direction</th><th>First train, about</th><th>Last train, about</th><th>Last with the Japan Rail Pass alone</th></tr></thead>
<tbody>
<tr><td><strong>Shin-Osaka to Hiroshima</strong></td><td>6:00, Mizuho (Hiroshima 7:26). First Sakura 6:25 (Hiroshima 7:58)</td><td>22:29, Nozomi (Hiroshima 23:54)</td><td>Not confirmed: check the timetable</td></tr>
<tr><td><strong>Hiroshima to Shin-Osaka</strong></td><td>6:00, Nozomi (Shin-Osaka 7:28)</td><td>22:12, Mizuho (Shin-Osaka 23:37)</td><td>21:59, Hikari (Shin-Osaka 23:32)</td></tr>
</tbody></table></div>
<ul>
<li>The Sakura at about 21:25 from Hiroshima reaches Shin-Osaka about 22:53, if you want an earlier train the pass covers.</li>
<li>Going on to Kyoto? The last Nozomi from Hiroshima that runs through to Kyoto leaves about 21:03 (Kyoto about 22:46); our <a href="/blog/hiroshima-station-guide#shinkansen">Hiroshima Station guide</a> has the Tokyo and Hakata trains too.</li>
<li>Going on to Fukuoka? Our <a href="/blog/osaka-to-fukuoka">Osaka to Fukuoka guide</a> has the trains from Shin-Osaka to Hakata, the JR Pass and how to break the trip in Hiroshima.</li>
</ul>
""" + sources(["jrc"], "Times were read from timetable images: check the official timetable for your train.")
FIRSTLAST = FIRSTLAST.replace("__JRC__", ext("jrc", "JR Central&rsquo;s timetable"))

DAYTRIP = """<h2 id="day-trip">Day trip or overnight? A sample day</h2>
<p>A day trip from Osaka works if you start early: the Shinkansen takes about 1 hour 25 minutes each way, and trains run back to Shin-Osaka until about 22:12. The <strong>Peace Memorial Park and museum</strong> fit easily into a day. <strong>Miyajima as well</strong> is possible, but rushed: the island&rsquo;s tourist association says most visitors spend 2 to 3 hours there, on top of the train and ferry each way.</p>

<h3>A sample day with both (December to February hours)</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>About</th><th>What</th><th>Why this time</th></tr></thead>
<tbody>
<tr><td><strong>6:25 or 7:11</strong></td><td>Shinkansen from Shin-Osaka: a Sakura (Japan Rail Pass) arriving about 7:58, or a Nozomi arriving about 8:37</td><td>Gives you the morning in the Peace Park</td></tr>
<tr><td><strong>8:30 to 11:00</strong></td><td>Tram line 2 or 6 from the station&rsquo;s 2nd floor to Genbaku Dome-mae (about 15 to 20 minutes, 240 yen), the Atomic Bomb Dome from outside, the Peace Memorial Park and the museum</td><td>The museum&rsquo;s ticket counter sells from 8:30; before that you need a WEB ticket. The museum has a guide to see its main building in about 30 minutes</td></tr>
<tr><td><strong>11:00 to 12:15</strong></td><td>To Miyajima: back to the station, JR Sanyo Line from platform 1 to Miyajimaguchi (about 28 to 30 minutes), 5 minutes on foot, then a 10-minute ferry</td><td>Tram line 2 also goes to Hiroden-miyajima-guchi, but the whole line takes about 66 minutes</td></tr>
<tr><td><strong>12:15 to 16:00</strong></td><td>Miyajima: Itsukushima Shrine and the Great Torii; the ropeway if the weather is good</td><td>The shrine closes at 17:00 in December; the ropeway&rsquo;s last car up is at 16:00</td></tr>
<tr><td><strong>16:00 to 18:00</strong></td><td>Ferry back, JR to Hiroshima</td><td>Ferries every 15 minutes or so in the day</td></tr>
<tr><td><strong>18:00 to 20:00</strong></td><td>Shinkansen back to Shin-Osaka, about 1 hour 25 to 35 minutes</td><td>Leaves time to spare before the last trains (about 21:59 with the pass, 22:12 without)</td></tr>
</tbody></table></div>
<ul>
<li><strong>Museum hours:</strong> it opens at 7:30 every day and closes at 18:00 from December to February, 19:00 from March to July and September to November and 20:00 in August; last entry 30 minutes before closing. In the first hour and the last part of the day only visitors with a WEB ticket can enter, and WEB tickets can sell out; the counter sells 8:30 to 16:30 from December to February (17:30 from March to July and September to November, 18:30 in August). Closed 30 and 31 December and 15 to 20 February 2027. Adults 200 yen (__PMTOP__, checked 30 Nov 2026).</li>
<li><strong>Crowds:</strong> the museum may hold visitors at the entrance when it is busy, even with a WEB ticket. Allow time.</li>
<li><strong>Miyajima:</strong> the JR ferry (the one the Japan Rail Pass and the Kansai-Hiroshima Area Pass cover) and the Matsudai ferry both take about 10 minutes and cost 200 yen each way, plus the <strong>100-yen visitor tax</strong> on the way in. Itsukushima Shrine is open from 6:30, closing at 17:00 in December (on 1 January from 0:00 to 18:30, and 6:30 to 18:30 on 2 and 3 January), 17:30 from 15 October to 30 November and from 4 January to the end of February, and 18:00 from March to 14 October (adults 300 yen). Whether you can walk to the Great Torii depends on the tide: the tourist association publishes the times for each day.</li>
<li><strong>Getting back from Miyajima:</strong> the last JR ferry leaves the island about 22:14 and the last Matsudai ferry about 20:15. The last JR trains from Miyajimaguchi to Hiroshima are <strong>not confirmed</strong> on the official pages we could read: check them at Miyajimaguchi Station when you arrive. The last tram from Hiroden-miyajima-guchi to the station (21:55) takes about an hour, too late for the last Shinkansen.</li>
<li><strong>Stay the night instead</strong> if you want the island lit up (the Great Torii and the shrine from 30 minutes after sunset until 23:00), an early or late museum slot, or simply less rushing. The last JR ferry leaves the island about 22:14 and the last tram from Hiroden-miyajima-guchi to Hiroshima Station at 21:55.</li>
</ul>
<p>Step by step: the ferries, the visitor tax, the tide windows and the last boats are in our <a href="/blog/hiroshima-to-miyajima">Hiroshima to Miyajima guide</a>; the trams, the museum and luggage in our <a href="/blog/hiroshima-station-guide">Hiroshima Station guide</a>. On the day, the <a href="/hiroshima-pocket?src=art_osaka_hiroshima">Hiroshima Station Pocket Guide</a> and the <a href="/miyajima-pocket?src=art_osaka_hiroshima">Miyajima Pocket Guide</a> work offline on your phone.</p>
""" + sources(["pmtop", "pmweb", "pmaccess", "hdmap", "hdsched", "hdfare", "diveacc", "jfaccess", "jftt", "jffare", "mksched", "taxcity", "shrine", "tide", "mtafaq", "ropeway", "jrc"], "Hours and timetables change, so check them for your date.")
DAYTRIP = DAYTRIP.replace("__PMTOP__", ext("pmtop", "the museum"))

ARRIVING = """<h2 id="arriving">Arriving at Hiroshima Station</h2>
<ul>
<li><strong>Shinkansen:</strong> tracks 11 to 14 on the <strong>3rd floor</strong>; the Shinkansen concourse and ticket gate are on 2F.</li>
<li><strong>Tram to the Peace Park:</strong> since 3 August 2025 the trams run into the <strong>2nd floor</strong> of the new station building, minamoa, on the south (city) side, on the same floor as JR&rsquo;s Central gate. Lines 2 and 6 go to Genbaku Dome-mae; line 1 to Hondori (Peace Memorial Park East) for the museum. A flat 240 yen for adults, paid as you get off; transit IC cards work.</li>
<li><strong>To Miyajima:</strong> JR Sanyo Line, <strong>platform 1</strong>, towards Iwakuni.</li>
<li><strong>Help:</strong> tourist information offices at the South Exit (1F) and the Shinkansen Exit concourse (2F), both 9:00 to 17:30, English always.</li>
<li><strong>The station is being rebuilt</strong> (until spring 2029), so follow the signs on the day. Our <a href="/blog/hiroshima-station-guide">Hiroshima Station guide</a> has the floors, both sides, the airport bus, cash and Wi-Fi.</li>
</ul>
""" + sources(["jrmap", "city25b", "hdfare", "divepark1", "divetic"])

COSTS = """<h2 id="costs">What it costs: the trip planner</h2>
<p>The official prices on this page, checked on 30 November 2026: the NOZOMI MIZUHO ticket for Japan Rail Pass holders, 4,170 yen from Shin-Osaka to Hiroshima; the tram, 240 yen a ride; the Peace Memorial Museum, 200 yen; the Miyajima ferry, 200 yen each way plus the 100-yen visitor tax; Itsukushima Shrine, 300 yen. The regular Shinkansen fare is the one to check yourself.</p>
<p>To see the whole trip in one place, our <a href="/japan-budget?src=art_osaka_hiroshima">Japan trip cost calculator</a> itemises your trip from official prices where they exist, with your own hotel, food and flight figures. Under Attractions, the <strong>Miyajima day trip from Hiroshima</strong> card prices the tram, the ferry, the visitor tax and the shrine for your group.</p>
"""

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Hiroshima and Miyajima Pocket Guides: no app, works offline</h3>
<p>The tram to the Dome and the Peace Park, the Shinkansen and the JR Pass, the ferries, the visitor tax and the last boats back, on two pages that work with no signal. Add them to your home screen before you leave Osaka. Then open each one from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/hiroshima-pocket?src=art_osaka_hiroshima" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Hiroshima Station Pocket Guide</a>
<a class="ps-btn2" href="/miyajima-pocket?src=art_osaka_hiroshima" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Miyajima Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>"""

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 30 November 2026 against JR Central, JR West, the Japan Rail Pass site, JNTO, the Osaka Convention &amp; Tourism Bureau, Hiroden, Hiroshima City, the Hiroshima Peace Memorial Museum, Dive! Hiroshima, the two Miyajima ferries, Hatsukaichi City, Itsukushima Shrine, the Miyajima Tourist Association and the Miyajima Ropeway. Shinkansen times were read from JR Central&rsquo;s timetable images, so they are given as &ldquo;about&rdquo;. Where an official page did not tell us something (the regular Shinkansen fare, the last Hikari or Sakura from Shin-Osaka, whether the Kansai-Hiroshima Area Pass covers the Nozomi, the last JR trains from Miyajimaguchi) we say so and tell you where to check, instead of guessing. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>30 Nov 2026:</strong> first version: the trains, the Japan Rail Pass and the regional passes, big luggage, first and last trains both ways, a sample day with the Peace Park and Miyajima, arriving at Hiroshima Station and the costs.</li>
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
    + _card("Hiroshima Station Guide 2026", "The tram from the 2nd floor to the Peace Park and the Dome, the Shinkansen and the JR Pass, the airport bus and luggage.", "/blog/hiroshima-station-guide", "Station Guide")
    + _card("Hiroshima to Miyajima 2026", "Platform 1 to Miyajimaguchi, the two ferries, the visitor tax, the floating torii and the last boats back.", "/blog/hiroshima-to-miyajima", "Island Guide")
    + _card("Shin-Osaka and Osaka Station Guide 2026", "Where the Shinkansen leaves from, getting between Shin-Osaka and Umeda, platforms, lockers and the trains to the airport.", "/blog/osaka-station-guide", "Station Guide")
    + '    </div>\n</div>')

# ---- the Shinkansen tickets box, as on the Shin-Osaka guide (same tracked link and wording; its own placement id)
_og = open(OSAKA_GUIDE, encoding="utf-8").read().split("\n")
_jb = next((l for l in _og if l.lstrip().startswith('<div data-ps-placement="jw-shinkansen-osaka"')), None)
if _jb is None:
    die("Shinkansen tickets box (jw-shinkansen-osaka) not found on the Shin-Osaka guide")
if _jb.count("<div") != _jb.count("</div>"):
    die("Shinkansen tickets box is not on one line any more (Shin-Osaka guide changed?)")
JB_LINK = "https://www.japan-bullettrain.com/?via=packsmart"
if _jb.count(JB_LINK) < 2:
    die("Shinkansen tickets box: tracked link not found")
_tok = re.search(r'<div class="jb-rn"><span class="jb-dot"></span><strong style="color:#0f0f23;font-size:1rem;">Tokyo</strong></div>', _jb)
for _o, _n in (('data-ps-placement="jw-shinkansen-osaka"', 'data-ps-placement="jw-shinkansen-osaka-to-hiroshima"'),
               ('<strong style="display:block;font-size:1.1rem;color:#0f0f23;margin:0 0 12px;">Going on by bullet train?</strong>',
                '<strong style="display:block;font-size:1.1rem;color:#0f0f23;margin:0 0 12px;">Want your Shinkansen tickets sorted before you go?</strong>'),
               ('<div class="jb-rn"><span class="jb-dot"></span><strong style="color:#0f0f23;font-size:1rem;">Tokyo</strong></div>', ''),
               ('Shinkansen to Tokyo, Nagoya, Hiroshima and Hakata leave from Shin-Osaka Station. ', 'The Shinkansen to Hiroshima leaves from Shin-Osaka Station. ')):
    if _jb.count(_o) != 1:
        die("Shinkansen tickets box: text not found once: %r" % _o[:80])
    _jb = _jb.replace(_o, _n)
JB_BOX = _jb.strip()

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
GYG_CMP = "ps-osaka-to-hiroshima-gyg"
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-osaka-to-hiroshima").replace("__HEAD__", "Tours and tickets in Hiroshima")
           .replace("__BLURB__", "Short on time on a day trip? Guided tours of Hiroshima and Miyajima, as listed by our partner. Check what is included, the meeting point and the end time before you book.")
           .replace("__MORE__", "See more tours and tickets in Hiroshima")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", "Hiroshima").replace("__CMP__", GYG_CMP))

# ---- one targeted tour search under the tours box (owner-approved, 30 Nov 2026): our own words, no partner name,
#      outside the box so it stays if the widget does not load.
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="gyg-osaka-to-hiroshima-picks" style="margin:4px 0 24px;">'
                 '<strong style="color:#0f0f23;">Sightseeing tours</strong> (partner link): '
                 '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">Hiroshima and Miyajima day trips from Osaka</a></p>'
                 % html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-osaka-to-hiroshima-1" % (quote("hiroshima miyajima day trip from osaka"), GYG_PARTNER)))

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
    '<p>Osaka to Hiroshima is one of the easiest long trips in Japan: one Shinkansen from Shin-Osaka, no change, about an hour and a half. '
    'The questions are which train your pass covers, how late you can come back, and whether the Peace Park and Miyajima fit into one day. '
    'This guide puts the official answers in one place, with the times and prices we could confirm and a clear note where we could not.</p>',
    toc_html,
    QUICK,
    TRAINS,
    JB_BOX,
    PASSES,
    LUGGAGE,
    FIRSTLAST,
    DAYTRIP,
    __import__('arigato_row').box('arigato-osaka-to-hiroshima'),
    __import__('arigato_row').box('arigato-osaka-to-hiroshima-osaka', 'Starting in Osaka? Food tours', __import__('arigato_row').OSAKA_CARDS),   # the Osaka end of the trip (owner, 1 Dec 2026)
    GYG_PICKS_ROW,   # sightseeing the food tour partner does not sell   # the Hiroshima food and sake tours box, in place of the tours and tickets box (owner, 1 Dec 2026)
    ARRIVING,
    airalo,
    COSTS,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Planning more of Japan?</strong> Our <a href="/blog/japan-travel-packing-guide">Japan travel and packing guide</a> covers what to pack, rail passes, etiquette and a budget breakdown, '
    'and our <a href="/blog/osaka-travel-guide">Osaka travel guide</a> has the city itself.\n</div>',
    share,
    faq_html(),
    CTA,
    ABOUT,
    RELATED,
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
if "Sources: " in BODY or len(_src_links) < 25:
    die("source notes not gathered (%d links)" % len(_src_links))
SOURCES = ('<h2 id="sources">Sources</h2>\n<p>Every fact on this page comes from the official sites below, '
           'checked on 30 November 2026. Timetables, hours and fares change, so check them for your date.</p>\n'
           + '<details class="ps-srcbox"><summary>Show all %d official pages</summary>\n<ul class="ps-sources">\n' % len(_src_links)
           + "".join("<li>%s</li>\n" % a for a in _src_links) + "</ul></details>")
_faq = BODY.index('<h2 id="faq">')
BODY = BODY[:_faq] + SOURCES + "\n\n" + BODY[_faq:]

# hero button: a quiet way to the two Pocket Guides from the top of the article (as w95, which links its own guide)
HERO_CTA = ('        <div style="margin:48px 0 0;text-align:center;">'
            '<a href="#save-offline" onclick="try{window.gtag&&gtag(\'event\',\'pocket_prompt\',{event_category:\'engagement\',action:\'open_hero\',page_path:location.pathname});}catch(e){}" '
            'style="display:inline-flex;align-items:center;gap:12px;background:#00C9A7;color:#0f0f23;text-align:left;padding:12px 14px 12px 20px;width:340px;max-width:100%;box-sizing:border-box;border-radius:12px;text-decoration:none;min-height:44px;box-shadow:0 6px 18px rgba(0,0,0,.28);line-height:1.2;">'
            '<span style="flex:1;min-width:0;text-align:left;">'
            '<span style="display:block;font-weight:700;font-size:0.8rem;opacity:0.8;">Save to your phone</span>'
            '<span style="display:block;font-weight:800;font-size:1.05rem;margin-top:2px;">Hiroshima and Miyajima Pocket Guides</span>'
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
    __import__("hero_scene").scene("shinkansen"),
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


for _bad in ("Sapporo", "sapporo-pocket", "Odori", "Chitose", "Narita", "Haneda"):
    if re.search(r"\b%s\b" % re.escape(_bad), re.sub(r"<script[^>]*>.*?</script>", "", BODY, flags=re.S)):
        die("leftover text from another guide in the Osaka to Hiroshima article: %r" % _bad)
if re.search(r"__[A-Z][A-Z_]+__", page):
    die("placeholder left in the page: %r" % re.search(r"__[A-Z][A-Z_]+__", page).group(0))
# every partner link on the page sends the referrer and is labelled sponsored (w72 checks this too)
for _a in re.findall(r'<a [^>]*href="https?://(?:www\.)?(?:japan-bullettrain\.com|getyourguide\.com|[a-z.]*airalo|airalo\.tpx\.li|[a-z.]*tpx\.li|[a-z.]*tpo\.lu)[^"]*"[^>]*>', page):
    _rel = re.search(r'rel="([^"]*)"', _a)
    if not _rel or not {"nofollow", "noopener", "sponsored"} <= set(_rel.group(1).split()) or "noreferrer" in _rel.group(1):
        die("partner link without rel=\"nofollow noopener sponsored\": %s" % _a[:160])
for _pid in ("jw-shinkansen-osaka-to-hiroshima", "arigato-osaka-to-hiroshima", "arigato-osaka-to-hiroshima-osaka", "gyg-osaka-to-hiroshima-picks", "airalo-osaka-to-hiroshima"):
    if page.count('data-ps-placement="%s"' % _pid) != 1:
        die("placement %s not on the page exactly once" % _pid)
PUB = os.path.join(ROOT, "public")
for _p in ("hiroshima-pocket.html", "miyajima-pocket.html", "blog/hiroshima-station-guide.html", "blog/hiroshima-to-miyajima.html", "blog/osaka-station-guide.html", "blog/osaka-travel-guide.html", "japan-budget.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)


# ---- anchors for the Japan guide link, the blog card and the sitemap: check everything before writing anything
MARK = "osaka-to-hiroshima link"
jp = open(TEMPLATE, encoding="utf-8").read()
jp_new = jp
if MARK not in jp:
    anchor = re.search(r'(<!-- hiroshima-station-guide link -->\s*<p>.*?</p>)', jp, re.S)
    if not anchor:
        die("anchor for the Japan guide link (Hiroshima Station sentence) not found: run the Hiroshima Station generator (w95) first")
    add = ('\n\n<!-- %s -->\n<p>Coming from Osaka? Our <a href="/blog/%s">Osaka to Hiroshima guide</a> compares the Shinkansen trains, '
           'says which ones the Japan Rail Pass covers and how late you can get back, and plans a day trip to the Peace Park and Miyajima.</p>') % (MARK, SLUG)
    jp_new = jp.replace(anchor.group(1), anchor.group(1) + add, 1)

bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/hiroshima-to-miyajima" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Hiroshima to Miyajima card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Osaka to Hiroshima: title card with a bullet train" width="680" height="340" loading="lazy">\n'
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
rx = re.compile(r"(<loc>%s/blog/japan-travel-packing-guide</loc>\s*<lastmod>)[^<]*(</lastmod>)" % re.escape(SITE))
if not rx.search(sm):
    die("sitemap entry for the Japan guide not found")
sm = rx.sub(lambda _m: _m.group(0) if re.search(r"<lastmod>([^<]*)", _m.group(0)).group(1) >= TODAY else _m.group(1) + TODAY + _m.group(2), sm, count=1)  # only move the date forward


def make_card_img(write=False):
    """A plain dark title card in the style of hiroshima-station-card-680.webp: a name and a drawn bullet train."""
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
    d = ImageDraw.Draw(im)
    big = ImageFont.truetype(fb, 46 * S)
    small = ImageFont.truetype(fr, 21 * S)
    d.text((44 * S, 92 * S), "Osaka to", font=big, fill=(255, 255, 255))
    d.text((44 * S, 146 * S), "Hiroshima", font=big, fill=(255, 255, 255))
    d.text((46 * S, 218 * S), "Shinkansen, JR Pass and a day trip", font=small, fill=(201, 209, 240))
    # a bullet train in side view, in the brand green, running left on a rail line (drawn at K of its design size)
    g, dark, light = (0, 201, 167), (15, 15, 35), (226, 250, 245)
    K = 0.72
    ox, oy = 440 * S, 64 * S

    def X(v):
        return ox + int(v * K * S)

    def Y(v):
        return oy + int(v * K * S)
    d.polygon([(X(x), Y(y)) for x, y in [(0, 150), (0, 96), (6, 86), (150, 86), (196, 96), (236, 120), (252, 140), (252, 150)]], fill=g)
    d.polygon([(X(x), Y(y)) for x, y in [(0, 136), (252, 136), (252, 150), (0, 150)]], fill=light)      # the lower stripe
    d.polygon([(X(x), Y(y)) for x, y in [(162, 92), (196, 100), (224, 118), (170, 118)]], fill=dark)   # the driver's window
    for wx in (14, 46, 78, 110, 138):
        d.rounded_rectangle((X(wx), Y(100), X(wx + 22), Y(116)), radius=int(3 * S), fill=dark)
    w5 = int(5 * K * S) + 1
    d.line((X(-14), Y(166), X(262), Y(166)), fill=g, width=w5)
    for lx in (40, 120, 200):
        d.line((X(lx), Y(150), X(lx), Y(166)), fill=g, width=w5)
    for k, sx in enumerate((-56, -46, -36)):   # speed lines behind the train
        d.line((X(sx - 10 * k), Y(102 + k * 14), X(sx + 30), Y(102 + k * 14)), fill=g, width=w5)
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
