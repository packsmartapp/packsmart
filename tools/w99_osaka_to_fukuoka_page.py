#!/usr/bin/env python3
"""
Changed 1 Dec 2026 (owner): a "Starting in Osaka? Food tours" photo box after the tours box (tools/arigato_row.py box(), placement arigato-osaka-to-fukuoka).
w99: new page /blog/osaka-to-fukuoka (30 Nov 2026). A route article for the search "osaka to fukuoka": the fastest
Shinkansen from Shin-Osaka to Hakata and its time, the trains the Japan Rail Pass covers and the Nozomi and Mizuho rule
(the NOZOMI MIZUHO ticket, 4,960 yen Shin-Osaka to Hakata), the passes in the operators' own words (JR West's discounted
SANYO-SHINKANSEN One-way Ticket, the Kansai-Hiroshima Area Pass that stops at Hiroshima), first and last trains both
ways, the big luggage rule, breaking the trip at Hiroshima (the Peace Park and Miyajima), flying, the bus and the ferry
in one short section, arriving at Hakata Station and the trip cost calculator. Built from the Osaka to Hiroshima
generator (w96): same template, helpers, partner-block helpers, tables (class "checklist-table"), FAQ and related
posts; official sources are NAMED in plain text in one Sources list, never linked (D59, as w98). No Pocket Guide of
its own: it sends readers to the Hakata Station and Hiroshima Station Pocket Guides.

Run from the repo root:  python3 tools/w99_osaka_to_fukuoka_page.py   (right after w98 in CLAUDE.md's order)
Then: w48 and w49 (the trip picker, Osaka and Fukuoka ticked), w64, w88, w65, w66, w69, w75 (Packy, topic "fukuoka"),
w76, w77 (band, kind "beyond"), w79, w87, w92, w97 and w72 (see CLAUDE.md for the order). It is a route article, not a
station guide, so it gets a card on /blog (this script) and no card on Travel Essentials.

Facts: ONLY from docs/research/fukuoka-sources.md (its "Osaka to Fukuoka by Shinkansen" section was added for this page
on 30 Nov 2026 from JR Central's west bound timetable and the Osaka Convention & Tourism Bureau; the JR Kyushu
timetable, the Japan Rail Pass and JR West sections; the station map, the airport subway and the subway timetables),
the Hiroshima note (its "Osaka to Hiroshima by Shinkansen" and Shinkansen sections, the tram, luggage and Miyajima
facts) and the Japan basics note (JNTO's Shinkansen rules and its Osaka to Fukuoka times). Shinkansen times were read
from timetable images and one weekday's timetable, so the page says "about". Not confirmed, so the page gives an
action instead: the regular Shinkansen fare Shin-Osaka - Hakata, whether a regular ticket or the discounted one-way
ticket allows a stop at Hiroshima, which train types the discounted ticket covers, the JR Kyushu Rail Pass, the
airlines, flight times and fares between Osaka and Fukuoka, and the bus and ferry operators.

Partner blocks (no Klook, no hotels, no car rental, no luggage): the Shinkansen tickets box the Japan station guides
already carry (the same tracked link, copied from the Shin-Osaka guide; placement jw-shinkansen-osaka-to-fukuoka, route
Shin-Osaka to Hakata), a tours and tickets search for Fukuoka (placement gyg-osaka-to-fukuoka, cmp
ps-osaka-to-fukuoka-gyg) with a "Popular" row of two searches under it (yatai food tours in Fukuoka, Hiroshima and
Miyajima day trips; placement gyg-osaka-to-fukuoka-picks, cmp ps-osaka-to-fukuoka-1 and -2) and the eSIM tiles copied
from the Japan guide (placement airalo-osaka-to-fukuoka). SafetyWing comes from w64.

Hero: no photo, a drawn scene (tools/hero_scene.py, kind "shinkansen-night": the w96 bullet train under the moon, for
an evening arrival in Fukuoka). The blog card image public/images/osaka-to-fukuoka-card-680.webp is drawn here with
Pillow in the style of osaka-to-hiroshima-card-680.webp; an existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/osaka-to-fukuoka.html from the site template taken from
     public/blog/japan-travel-packing-guide.html (head, CSS, nav, footer, tracking scripts) plus new body content.
  2. Makes public/images/osaka-to-fukuoka-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Osaka to Hiroshima card.
  4. Adds the page to public/sitemap.xml.
The links to this page from the Hakata Station article and the Osaka to Hiroshima article are written by their own
generators (w98, w96). Aborts without writing anything if an expected anchor is missing.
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
SLUG = "osaka-to-fukuoka"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-11-30"
READ_MIN = 12   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_osaka_fukuoka"   # ?src= on our own links from this page

TITLE = "Osaka to Fukuoka 2026: Shinkansen, JR Pass, Flights or a Stop in Hiroshima | PackSmart Blog"
H1 = "Osaka to Fukuoka 2026: Shinkansen, JR Pass, Flights or a Stop in Hiroshima"
DESC = ("Osaka to Fukuoka by Shinkansen: about 2 h 30 to Hakata, which trains the JR Pass covers, first and last trains, "
        "and how to stop at Hiroshima on the way.")
KEYWORDS = ("Osaka to Fukuoka, Shin-Osaka to Hakata Shinkansen, Osaka to Fukuoka JR Pass, Mizuho JR Pass Hakata, "
            "Osaka to Hakata last train, Osaka to Fukuoka flight, Osaka to Fukuoka via Hiroshima, Hakata to Shin-Osaka")
CARD_IMG = "osaka-to-fukuoka-card-680.webp"
CARD_TEXT = ("The fastest trains to Hakata, what the Japan Rail Pass covers, first and last trains both ways, and how to "
             "break the trip at Hiroshima.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 30 November 2026; the URLs are in
#      docs/research/fukuoka-sources.md, hiroshima-sources.md and japan-basics-sources.md.
CHECKED = "Checked 30 November 2026."
_GF = "Fukuoka City official tourist guide: "
SRC = {
    "jrc": "JR Central: Shinkansen timetable (basic timetable from 14 March 2026, west and east bound)",
    "jrk": "JR Kyushu: Hakata Station departure timetable (Monday 30 November 2026, Japanese)",
    "osakainfo": "Osaka Convention & Tourism Bureau: getting to Osaka",
    "jnto": "Japan National Tourism Organization (JNTO): the Shinkansen",
    "jntofuk": "Japan National Tourism Organization (JNTO): Fukuoka City",
    "gfto": _GF + "Getting to Fukuoka",
    "jrwbasics": "JR West: tickets you need",
    "jrwsearch": "JR West: online ticket search",
    "jrproute": "Japan Rail Pass: where it is valid",
    "jrpnozomi": "Japan Rail Pass: the NOZOMI MIZUHO ticket",
    "jrpall": "Japan Rail Pass: NOZOMI MIZUHO ticket prices for all sections (PDF)",
    "jrpbag": "Japan Rail Pass: big suitcases on the Shinkansen",
    "jrwkh": "JR West: Kansai-Hiroshima Area Pass",
    "jrwsanyo": "JR West: SANYO-SHINKANSEN One-way Ticket",
    "jrwhakata": "JR West: Hakata Station map (PDF, as of 18 September 2025)",
    "airsub": "Fukuoka Airport: access by subway",
    "subroute": "Fukuoka City Subway: route map and travel times",
    "subtt": "Fukuoka City Subway: Fukuoka Airport and Hakata timetables (from 1 April 2026)",
    "jrmap": "JR West: Hiroshima Station map (PDF, as of 5 June 2026)",
    "hdmap": "Hiroden: route map and travel times",
    "hdfare": "Hiroden: tram fares",
    "pmtop": "Hiroshima Peace Memorial Museum: hours, admission and days closed",
    "divelug": "Dive! Hiroshima: luggage storage and delivery",
    "diveacc": "Dive! Hiroshima: how to get to Miyajima",
    "jfaccess": "JR West Miyajima Ferry: access",
    "taxcity": "Hatsukaichi City: Miyajima Visitor Tax (Japanese)",
    "mtafaq": "Miyajima Tourist Association: FAQ (Japanese)",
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


airalo = block("airalo-japan").replace("airalo-japan", "airalo-osaka-to-fukuoka")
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
    ("How long is the Shinkansen from Osaka to Fukuoka?",
     "About 2 hours 30 minutes from Shin-Osaka to Hakata on the fastest trains, the Nozomi and Mizuho (for example a Nozomi at about 7:11 reaches Hakata about 9:39 "
     "in JR Central's basic timetable). A Sakura takes about 2 hours 35 to 40 minutes; some Hikari stop more often and take longer. Osaka's tourism bureau rounds the trip to "
     "2 hours 30 minutes, JNTO to around 2 hours 20 minutes. All Shinkansen leave from Shin-Osaka, not from Osaka Station, and there is no change of train."),
    ("Can I use the JR Pass on the Mizuho to Hakata?",
     "Not on its own. The Japan Rail Pass is not valid on any seat of a Nozomi or Mizuho; take a Sakura or Hikari instead, which run the same line a little more slowly. "
     "Or buy an [ONLY WITH JAPAN RAIL PASS] NOZOMI MIZUHO Ticket before you board, one per ride: Shin-Osaka to Hakata costs 4,960 yen for an adult "
     "and 2,480 yen for a child (Japan Rail Pass site, checked 30 November 2026)."),
    ("What is the last train from Hakata to Shin-Osaka?",
     "In JR Kyushu's Hakata timetable for Monday 30 November 2026, the last Shinkansen to Shin-Osaka is a Mizuho at about 21:09, arriving about 23:37. "
     "The last one the Japan Rail Pass covers without the extra ticket is a Hikari at about 20:52, arriving about 23:32. "
     "Times can change on weekends, holidays and some dates, so check the timetable for your day."),
    ("What is the last Shinkansen from Osaka to Fukuoka?",
     "In JR Central's basic timetable from 14 March 2026, the last train from Shin-Osaka to Hakata is a Nozomi at about 21:23, arriving about 23:51. "
     "With the Japan Rail Pass alone, the last is a Sakura at about 20:20, arriving about 22:59. Not every train is listed in that timetable, so check the time for your date."),
    ("Can I stop at Hiroshima on the way from Osaka to Fukuoka?",
     "Yes, Hiroshima is on the line: about 1 hour 25 minutes from Shin-Osaka on the fastest trains and about 1 hour on to Hakata. With the Japan Rail Pass, the pass covers "
     "each ride on a Sakura or Hikari, so you can get off and catch a later train. The extra NOZOMI MIZUHO ticket is not valid any more once you get off before its destination, "
     "so for a stop buy two: Shin-Osaka to Hiroshima 4,170 yen and Hiroshima to Hakata 3,400 yen. Whether an ordinary ticket or JR West's discounted one-way ticket lets you break "
     "the journey was not on the official pages we read: ask at the JR ticket office, or the travel agency, before you plan the stop."),
    ("Is it faster to fly from Osaka to Fukuoka?",
     "The flight itself is shorter: Osaka's tourism bureau gives about 1 hour 20 minutes from Itami or Kansai Airport to Fukuoka Airport, and JNTO 1 hour 15 minutes from Itami. "
     "Add the trip to the airport in Osaka and the time there. In Fukuoka the subway from the domestic terminal reaches Hakata in about 5 minutes. "
     "The Shinkansen runs centre to centre in about 2 hours 30 minutes. Airlines, flight times and fares were not on the official pages we read, so compare them for your date."),
    ("How much is the Shinkansen from Osaka to Fukuoka?",
     "The regular fare was not on the official pages we could read, so check it at a JR ticket machine or in JR West's online ticket search before you buy. "
     "Official figures we could confirm: the NOZOMI MIZUHO ticket for Japan Rail Pass holders, 4,960 yen Shin-Osaka to Hakata; and JR West's discounted "
     "SANYO-SHINKANSEN One-way Ticket for foreign visitors, 10,900 yen from Osaka City to Kokura or Hakata, which is sold only through travel agencies outside Japan."),
    ("Does the Kansai-Hiroshima Area Pass go to Fukuoka?",
     "No. JR West lists the Sanyo Shinkansen between Hiroshima and Hakata under the trains the pass cannot be used on. It covers the Shinkansen between Shin-Osaka and Hiroshima, "
     "so with it you would need a separate ticket from Hiroshima to Hakata."),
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
    "about": [{"@type": "City", "name": "Osaka"}, {"@type": "City", "name": "Fukuoka"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Osaka to Fukuoka", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)



TOC = [
    ("quick", "Quick answer: fastest train, the JR Pass, last trains"),
    ("trains", "The trains: Nozomi, Mizuho, Sakura, Hikari, Kodama"),
    ("passes", "The Japan Rail Pass and the other tickets"),
    ("first-last", "First and last trains, both ways"),
    ("luggage", "Big suitcases: reserve a seat with space"),
    ("hiroshima-stop", "Break the trip at Hiroshima"),
    ("flying", "Flying, the bus or the ferry instead"),
    ("arriving", "Arriving at Hakata Station"),
    ("costs", "What it costs: the trip planner"),
    ("save-offline", "The Hakata and Hiroshima Pocket Guides"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "trains": "Trains", "passes": "JR Pass", "first-last": "First and last", "luggage": "Big luggage",
    "hiroshima-stop": "Hiroshima stop", "flying": "Flying", "arriving": "Arriving", "costs": "Costs", "save-offline": "Pocket Guides",
    "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Fastest train, last train"),
    ("trains", "&#128644;", "Trains", "About 2 h 30 min"),
    ("passes", "&#127915;", "JR Pass", "The Mizuho rule"),
    ("first-last", "&#128338;", "First and last", "Both ways"),
    ("hiroshima-stop", "&#9961;&#65039;", "Hiroshima stop", "Peace Park, Miyajima"),
    ("arriving", "&#127982;", "Arriving", "Two gates, the subway"),
    ("flying", "&#9992;&#65039;", "Flying", "About 1 h 20 in the air"),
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
<h2>Quick answer: Osaka to Fukuoka</h2>
<ul>
<li><strong>Fastest:</strong> a <strong>Nozomi</strong> or <strong>Mizuho</strong> Shinkansen from <strong>Shin-Osaka</strong> to <strong>Hakata</strong> (Fukuoka), about <strong>2 hours 30 minutes</strong> (for example about 7:11 to 9:39). One train, no change. All Shinkansen leave from Shin-Osaka, not Osaka Station.</li>
<li><strong>From Umeda:</strong> JR and Osaka Metro trains run between Osaka Station and Shin-Osaka every 5 to 10 minutes (Osaka&rsquo;s tourism bureau).</li>
<li><strong>Japan Rail Pass:</strong> covers the <strong>Sakura, Hikari and Kodama</strong>, not the Nozomi or Mizuho. A Sakura takes about 2 hours 40 minutes (for example about 6:25 to 9:04). For a Nozomi or Mizuho, buy the extra NOZOMI MIZUHO ticket first: <strong>4,960 yen</strong> Shin-Osaka to Hakata (Japan Rail Pass site, checked 30 Nov 2026).</li>
<li><strong>Last train to Hakata:</strong> about <strong>21:23</strong> from Shin-Osaka (Nozomi, Hakata about 23:51). With the Japan Rail Pass alone, about <strong>20:20</strong> (Sakura, Hakata about 22:59).</li>
<li><strong>Last train back to Shin-Osaka:</strong> about <strong>21:09</strong> from Hakata (Mizuho). With the pass alone, about <strong>20:52</strong> (Hikari).</li>
<li><strong>Big suitcase</strong> (160 to 250 cm in total): reserve a seat with the baggage area before you board.</li>
<li><strong>Stop at Hiroshima?</strong> Easy: it is on the line, about 1 hour 25 minutes from Shin-Osaka and about 1 hour from Hakata.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">Times were read from JR Central&rsquo;s basic timetable from 14 March 2026 and JR Kyushu&rsquo;s Hakata timetable for one weekday. Neither lists every train or every date, so check the times for your day at the station or a JR ticket machine.</p>
</div>"""

TRAINS = """<h2 id="trains">The trains: Nozomi, Mizuho, Sakura, Hikari, Kodama</h2>
<p>Osaka to Fukuoka is the whole length of the <strong>Sanyo Shinkansen</strong>, from Shin-Osaka to Hakata, with Hiroshima about halfway. There is no change of train. Osaka&rsquo;s tourism bureau and Fukuoka&rsquo;s official tourist guide put the trip at about 2 hours 30 minutes; JNTO says around 2 hours 20 minutes. The times below are examples read from JR Central&rsquo;s timetable (published as images) and from JR Kyushu&rsquo;s Hakata timetable for one weekday, so they are <strong>approximate</strong>.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Train</th><th>Shin-Osaka to Hakata, example</th><th>Hakata to Shin-Osaka, example</th><th>Japan Rail Pass</th></tr></thead>
<tbody>
<tr><td><strong>Nozomi</strong></td><td>About 7:11 to 9:39 (about 2 h 28 min)</td><td>About 10:15 to 12:43 (about 2 h 28 min)</td><td>Not valid on its own: buy the NOZOMI MIZUHO ticket</td></tr>
<tr><td><strong>Mizuho</strong></td><td>About 6:00 to 8:28 (the first train of the day)</td><td>About 7:53 to 10:21</td><td>Not valid on its own: buy the NOZOMI MIZUHO ticket</td></tr>
<tr><td><strong>Sakura</strong></td><td>About 6:25 to 9:04 (about 2 h 39 min)</td><td>About 10:23 to 12:59 (about 2 h 36 min)</td><td>Valid</td></tr>
<tr><td><strong>Hikari</strong></td><td>About 7:34 to 10:11 (about 2 h 37 min); the 6:06 stops more often and arrives about 9:19</td><td>About 20:52 to 23:32 (the last train the pass covers)</td><td>Valid</td></tr>
<tr><td><strong>Kodama</strong></td><td>Stops at every station; the ones we saw run only part of the way</td><td>For example Hakata 6:07 to Okayama only</td><td>Valid</td></tr>
</tbody></table></div>
<ul>
<li><strong>Stops:</strong> JNTO says the Nozomi &ldquo;stops at fewer stations&rdquo;. Every Nozomi, Mizuho and Sakura in the Shin-Osaka to Hakata examples stops at Hiroshima and Kokura; check where a Kodama ends before you board.</li>
<li><strong>Busy periods:</strong> &ldquo;All seats on Nozomi trains on the Tokaido and Sanyo Shinkansen are reserved seats during the major peak periods&rdquo; (JR Central). JR Kyushu&rsquo;s timetable marks some Nozomi from Hakata as all-reserved on stated peak days. This winter every seat on every Nozomi is reserved from 25 December 2026 to 5 January 2027 and from 9 to 11 January 2027 (JR Central and JR West, checked 1 December 2026).</li>
<li><strong>Tickets:</strong> JR West says you need a limited express ticket (reserved or non-reserved) in addition to the basic fare ticket. You can book Sanyo Shinkansen seats online with JR West from one month before, from 10:00 Japan time.</li>
<li><strong>The fare:</strong> the regular fare from Shin-Osaka to Hakata was not on the official pages we could read. Check it at a JR ticket machine or in JR West&rsquo;s online ticket search before you buy, and compare the tickets below.</li>
</ul>

<h3>From Osaka Station (Umeda) to Shin-Osaka</h3>
<p>&ldquo;If you use the Shinkansen, the terminal is Shin-Osaka. Osaka Station is the key station for accessing the city, and JR and Osaka Metro run frequently between Shin-Osaka Station and Osaka Station every 5 to 10 minutes&rdquo; (Osaka Convention &amp; Tourism Bureau). Leave time for the change and to find the Shinkansen gates. Our <a href="/blog/osaka-station-guide">Shin-Osaka and Osaka Station guide</a> shows the lines, platforms and lockers at both.</p>
""" + sources(["jrc", "jrk", "osakainfo", "gfto", "jntofuk", "jnto", "jrwbasics", "jrwsearch"], "Times were read from timetable images and one weekday&rsquo;s timetable: check the official timetable for your train.")

PASSES = """<h2 id="passes">The Japan Rail Pass and the other tickets</h2>
<h3>Japan Rail Pass: the Nozomi and Mizuho rule</h3>
<ul>
<li>&ldquo;The JAPAN RAIL PASS is not valid for any seats, reserved or non-reserved, on &lsquo;NOZOMI&rsquo; and &lsquo;MIZUHO&rsquo; trains on the Tokaido, Sanyo and Kyushu Shinkansen lines. Please use &lsquo;HIKARI,&rsquo; &lsquo;SAKURA,&rsquo; &lsquo;KODAMA&rsquo; and &lsquo;TSUBAME&rsquo; trains.&rdquo; Between Osaka and Fukuoka that means a <strong>Sakura or Hikari</strong>, about 10 minutes slower than a Nozomi on the examples above.</li>
<li><strong>The extra ticket:</strong> with a valid pass, an [ONLY WITH JAPAN RAIL PASS] NOZOMI MIZUHO Ticket lets you ride a Nozomi or Mizuho. <strong>Shin-Osaka to Hakata: 4,960 yen adult, 2,480 yen child</strong>, tax included, the same price for a reserved, non-reserved or Green Car seat on the ticket (Japan Rail Pass price table, checked 30 Nov 2026).</li>
<li><strong>Buy one for each ride</strong>, before you board: from one month before until the day itself, at reserved-seat ticket machines, JR ticket offices (Midori-no-madoguchi), Travel Centers and some travel agencies. It is valid for one day; seats are limited, so it can sell out even when the train has empty seats.</li>
<li><strong>Rules worth knowing:</strong> &ldquo;When the user gets off the train at a station that is before the destination, the ticket will become invalid for the remaining section.&rdquo; A reserved or Green Car ticket can be changed once, before the train leaves. Refunds before travel cost 340 yen (reserved or Green) or 220 yen (non-reserved); &ldquo;After the start of travel ... No refund will be granted.&rdquo;</li>
</ul>

<h3>The discounted SANYO-SHINKANSEN One-way Ticket</h3>
<p>JR West: &ldquo;Save on Shinkansen tickets between Shin-Osaka and Hakata!&rdquo; It sells a discounted one-way ticket to visitors with a foreign passport and &ldquo;Temporary Visitor&rdquo; status: <strong>Osaka City to Kokura or Hakata 10,900 yen adult, 5,450 yen child</strong> (checked 30 Nov 2026). It is bought only as an e-ticket from selected travel agencies outside Japan; it is &ldquo;not available for purchase within Japan&rdquo;. &ldquo;Reserved seat tickets can be reserved at a ticket vending machine or a station ticket office.&rdquo;</p>
<p><strong>Not confirmed:</strong> JR West&rsquo;s table says only &ldquo;Bullet Train SANYO SHINKANSEN in the valid area&rdquo;, not which train types (Nozomi, Mizuho, Sakura, Hikari) the ticket covers. Ask the travel agency before you buy.</p>

<h3>Regional passes</h3>
<ul>
<li><strong>Kansai-Hiroshima Area Pass</strong> (JR West, 5 days, 17,000 yen adult): it covers the Shinkansen between Shin-Osaka and Hiroshima, but JR West lists the &ldquo;SANYO SHINKANSEN (Hiroshima&hArr;Hakata)&rdquo; under &ldquo;Trains below cannot be used!&rdquo;. It does <strong>not</strong> reach Fukuoka; with it you would need a separate ticket from Hiroshima to Hakata.</li>
<li><strong>JR Kyushu&rsquo;s rail passes:</strong> JR Kyushu&rsquo;s own site, which has them, could not be read when we checked, so we cannot say what they cost or cover. Check on JR Kyushu&rsquo;s site or at the JR Kyushu desk before you buy one.</li>
</ul>
<p><strong>Which is cheaper</strong> depends on the rest of your trip and on the regular fare, which we could not confirm. Compare at the JR ticket office or on JR West&rsquo;s site before you buy.</p>
""" + sources(["jrproute", "jrpnozomi", "jrpall", "jrwsanyo", "jrwkh"])

FIRSTLAST = """<h2 id="first-last">First and last trains, both ways</h2>
<p>Shin-Osaka to Hakata from JR Central&rsquo;s basic timetable from 14 March 2026, read from images; Hakata to Shin-Osaka from JR Kyushu&rsquo;s Hakata timetable for Monday 30 November 2026. So all times are <strong>about</strong>: extra trains run on busy days, some dates differ and not every train is listed. Check the times for your day.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Direction</th><th>First train, about</th><th>First with the Japan Rail Pass alone</th><th>Last train, about</th><th>Last with the Japan Rail Pass alone</th></tr></thead>
<tbody>
<tr><td><strong>Shin-Osaka to Hakata</strong></td><td>6:00, Mizuho (Hakata 8:28)</td><td>6:06, Hikari (Hakata 9:19), or 6:25, Sakura (Hakata 9:04)</td><td>21:23, Nozomi (Hakata 23:51)</td><td>20:20, Sakura (Hakata 22:59)</td></tr>
<tr><td><strong>Hakata to Shin-Osaka</strong></td><td>6:00, Nozomi (Shin-Osaka 8:28)</td><td>6:59, Sakura (Shin-Osaka 9:37)</td><td>21:09, Mizuho (Shin-Osaka 23:37)</td><td>20:52, Hikari (Shin-Osaka 23:32)</td></tr>
</tbody></table></div>
<ul>
<li><strong>Into Hakata in the evening:</strong> a Mizuho at about 19:54 from Shin-Osaka arrives about 22:18; a Nozomi at about 20:41 arrives about 23:09.</li>
<li><strong>Arriving late:</strong> the subway from Hakata towards Tenjin runs until about 0:40, and towards the airport until about 0:38 (timetables from 1 April 2026), so even the last Shinkansen connects.</li>
<li><strong>Going on from Hakata?</strong> Our <a href="/blog/hakata-station-guide#shinkansen">Hakata Station guide</a> has the trains to Kumamoto, Kagoshima, Nagasaki and Beppu; for Beppu itself, see our <a href="/blog/beppu-hells">Beppu Hells guide</a>.</li>
</ul>
""" + sources(["jrc", "jrk", "subtt"], "Times were read from timetable images and one weekday&rsquo;s timetable: check the official timetable for your train.")

LUGGAGE = """<h2 id="luggage">Big suitcases: reserve a seat with space</h2>
<ul>
<li>On the Tokaido, Sanyo and Kyushu Shinkansen, for baggage with &ldquo;total dimensions ... 160 cm to 250 cm&rdquo;, &ldquo;passengers are required to make an advance reservation for both their seat and baggage area&rdquo; (Japan Rail Pass site). JNTO says there is no extra charge for reserving the space.</li>
<li><strong>Stopping at Hiroshima on the way</strong> with a big bag? The luggage service in Hiroshima Station (Crosta Hiroshima) keeps bags for 800 yen a piece, 1,000 yen for a large piece (the three sides add up to 140 cm or more, or one side is 69 cm or more), 9:00 to 20:00 every day.</li>
<li><strong>At Hakata:</strong> coin lockers by floor are in our <a href="/blog/hakata-station-guide#at-the-station">Hakata Station guide</a>.</li>
</ul>
""" + sources(["jrpbag", "jnto", "divelug"])

HIROSHIMA = """<h2 id="hiroshima-stop">Break the trip at Hiroshima</h2>
<p>Hiroshima is about halfway, and every Nozomi, Mizuho and Sakura in the examples above stops there: about 1 hour 25 minutes from Shin-Osaka on the fastest trains, then about 1 hour on to Hakata (JR Kyushu&rsquo;s timetable shows 1 hour 2 minutes on a Nozomi; Fukuoka&rsquo;s tourist guide says 1 hour 10 minutes). A few hours there, or a night, gives you the <strong>Peace Memorial Park and museum</strong> or <strong>Miyajima</strong> on the way.</p>
<h3>Which ticket for a stop</h3>
<ul>
<li><strong>Japan Rail Pass:</strong> the pass covers each ride on a Sakura or Hikari, so get off at Hiroshima and take a later train on to Hakata.</li>
<li><strong>With the NOZOMI MIZUHO ticket:</strong> it is no longer valid once you get off before its destination, so buy two: <strong>Shin-Osaka to Hiroshima 4,170 yen</strong> and <strong>Hiroshima to Hakata 3,400 yen</strong> (adult), instead of 4,960 yen in one ride.</li>
<li><strong>The discounted one-way ticket</strong> is sold for each leg too: Osaka City to Hiroshima City 7,900 yen, Hiroshima City to Hakata 6,300 yen (JR West), against 10,900 yen for Osaka to Hakata.</li>
<li><strong>Not confirmed:</strong> whether an ordinary ticket, or the discounted Osaka to Hakata ticket, lets you break the journey at Hiroshima. Ask at the JR ticket office (or the travel agency) before you plan the stop.</li>
<li><strong>Kansai-Hiroshima Area Pass:</strong> covers Shin-Osaka to Hiroshima and the JR ferry to Miyajima, not Hiroshima to Hakata (see above).</li>
</ul>
<h3>What fits into a stop</h3>
<ul>
<li><strong>Peace Memorial Park:</strong> tram line 2 or 6 from the station&rsquo;s 2nd floor to Genbaku Dome-mae, a flat 240 yen. The Peace Memorial Museum opens at 7:30 every day (adults 200 yen); in its first hour and the last part of the day only visitors with a WEB ticket can enter.</li>
<li><strong>Miyajima:</strong> JR Sanyo Line from Hiroshima to Miyajimaguchi (about 30 minutes), about 5 minutes on foot, then a 10-minute ferry; a 100-yen visitor tax on the way in. The island&rsquo;s tourist association says most visitors spend 2 to 3 hours there.</li>
<li><strong>On to Hakata in the evening:</strong> from Hiroshima, the last Sakura (Japan Rail Pass) leaves about 21:52 (Hakata about 22:59) and the last Nozomi about 22:45 (Hakata about 23:51).</li>
<li><strong>Bags:</strong> leave them at the station&rsquo;s luggage service while you go out (see Big suitcases).</li>
</ul>
<p>Step by step: the trains, the passes and a sample day are in our <a href="/blog/osaka-to-hiroshima">Osaka to Hiroshima guide</a>; the trams, the museum and the station in our <a href="/blog/hiroshima-station-guide">Hiroshima Station guide</a>; the ferries, the tide and the last boats in our <a href="/blog/hiroshima-to-miyajima">Hiroshima to Miyajima guide</a>.</p>
""" + sources(["jrpnozomi", "jrpall", "jrwsanyo", "jrwkh", "jrc", "jrk", "gfto", "jrmap", "hdmap", "hdfare", "pmtop", "diveacc", "jfaccess", "taxcity", "mtafaq"], "Hours and timetables change, so check them for your date.")

FLYING = """<h2 id="flying">Flying, the bus or the ferry instead</h2>
<ul>
<li><strong>Flying:</strong> Osaka has two airports with flights to Fukuoka, Osaka International (Itami) and Kansai. Osaka&rsquo;s tourism bureau gives about <strong>1 hour 20 minutes</strong> by plane from either; JNTO says &ldquo;Flights from Osaka&rsquo;s Itami Airport to Fukuoka Airport take one hour and 15 minutes.&rdquo; Add the trip to the airport in Osaka and the time there.</li>
<li><strong>At Fukuoka Airport</strong> the subway station is directly connected to the domestic terminal, and the subway reaches Hakata in about 5 minutes and Tenjin in about 11. Our <a href="/blog/hakata-station-guide#airport">Hakata Station guide</a> has the international terminal shuttle and the buses.</li>
<li><strong>Not confirmed:</strong> which airlines fly, how often and the fares were not on the official pages we read. Check the airlines&rsquo; and airports&rsquo; own timetables for your date.</li>
<li><strong>Bus and ferry:</strong> Osaka&rsquo;s tourism bureau also lists a bus from Osaka to Fukuoka (approximately 9 to 10 hours) and a ferry from Osaka South Port to &ldquo;Fukuoka Shinmoji Port&rdquo; (12 hours 30 minutes). We have not checked the operators, times or fares: look them up before you plan on either.</li>
</ul>
""" + sources(["osakainfo", "jntofuk", "airsub", "subroute"])

ARRIVING = """<h2 id="arriving">Arriving at Hakata Station</h2>
<ul>
<li><strong>Shinkansen:</strong> tracks <strong>11 to 16</strong>; the local and limited express lines use tracks 1 to 8.</li>
<li><strong>Two sides, named by their gates:</strong> the <strong>Hakata Gate</strong> side is signed &ldquo;For Tenjin&rdquo; (the bus terminal, Kitte Hakata and Amu Plaza); the <strong>Chikushi Gate</strong> side is signed &ldquo;For Fukuoka Airport&rdquo;. Subway entrances are on both sides.</li>
<li><strong>Subway:</strong> Hakata is on the Airport Line, 5 minutes from the airport; the Nanakuma Line also runs from here.</li>
<li><strong>Help:</strong> an Information Center is marked on JR West&rsquo;s map of the concourse.</li>
<li>Everything else, from coin lockers by floor to the yatai food stalls by the river, is in our <a href="/blog/hakata-station-guide">Hakata Station guide</a>. On the day, the <a href="/hakata-pocket?src=__SRCQ__">Hakata Station Pocket Guide</a> works offline on your phone.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["jrwhakata", "subroute", "airsub"])

COSTS = """<h2 id="costs">What it costs: the trip planner</h2>
<p>The official prices on this page, checked on 30 November 2026: the NOZOMI MIZUHO ticket for Japan Rail Pass holders, 4,960 yen from Shin-Osaka to Hakata (4,170 yen to Hiroshima and 3,400 yen on to Hakata if you stop); JR West&rsquo;s discounted one-way ticket, 10,900 yen from Osaka City to Hakata, sold only through travel agencies outside Japan; in Hiroshima, the tram at 240 yen a ride. The regular Shinkansen fare is the one to check yourself.</p>
<p>To see the whole trip in one place, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises your trip from official prices where they exist, with your own hotel, food and flight figures.</p>
""".replace("__SRCQ__", SRCQ)

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Hakata and Hiroshima Pocket Guides: no app, works offline</h3>
<p>Hakata&rsquo;s two gates, the subway to the airport and Tenjin, the trains on to Kyushu and the yatai rules; and in Hiroshima, the tram to the Peace Park, the Shinkansen and the JR Pass. Two pages that work with no signal. Add them to your Home Screen before you leave Osaka. Then open each one from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/hakata-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Hakata Station Pocket Guide</a>
<a class="ps-btn2" href="/hiroshima-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Hiroshima Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 30 November 2026 against JR Central, JR Kyushu, JR West, the Japan Rail Pass site, JNTO, the Osaka Convention &amp; Tourism Bureau, Fukuoka City&rsquo;s official tourist guide, Fukuoka Airport, Fukuoka City Subway, Hiroden, the Hiroshima Peace Memorial Museum, Dive! Hiroshima, JR West Miyajima Ferry and Hatsukaichi City. Shinkansen times were read from timetable images and one weekday&rsquo;s timetable, so they are given as &ldquo;about&rdquo;. Where an official page did not tell us something (the regular Shinkansen fare, whether a ticket lets you stop at Hiroshima, which trains the discounted ticket covers, JR Kyushu&rsquo;s rail passes, the flights, buses and ferries) we say so and tell you where to check, instead of guessing. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>30 Nov 2026:</strong> first version: the trains, the Japan Rail Pass and the other tickets, first and last trains both ways, big luggage, a stop at Hiroshima, flying, arriving at Hakata Station and the costs.</li>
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
    + _card("Hakata Station Guide 2026", "Which gate, the subway to Fukuoka Airport and Tenjin, the Shinkansen and the JR Pass, lockers by floor and the yatai rules.", "/blog/hakata-station-guide", "Station Guide")
    + _card("Osaka to Hiroshima 2026", "Shinkansen times, the JR Pass on Nozomi and Mizuho, and a day trip or a night in Hiroshima.", "/blog/osaka-to-hiroshima", "Route Guide")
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
_RN = '<div class="jb-rn"><span class="jb-dot"></span><strong style="color:#0f0f23;font-size:1rem;">%s</strong></div>'
for _o, _n in (('data-ps-placement="jw-shinkansen-osaka"', 'data-ps-placement="jw-shinkansen-osaka-to-fukuoka"'),
               ('<strong style="display:block;font-size:1.1rem;color:#0f0f23;margin:0 0 12px;">Going on by bullet train?</strong>',
                '<strong style="display:block;font-size:1.1rem;color:#0f0f23;margin:0 0 12px;">Want your Shinkansen tickets sorted before you go?</strong>'),
               (_RN % "Tokyo" + _RN % "Hiroshima", _RN % "Hakata (Fukuoka)"),
               ('Shinkansen to Tokyo, Nagoya, Hiroshima and Hakata leave from Shin-Osaka Station. ', 'The Shinkansen to Hakata (Fukuoka) leaves from Shin-Osaka Station, with no change of train. ')):
    if _jb.count(_o) != 1:
        die("Shinkansen tickets box: text not found once: %r" % _o[:80])
    _jb = _jb.replace(_o, _n)
JB_BOX = _jb.strip()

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
GYG_CMP = "ps-osaka-to-fukuoka-gyg"
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-osaka-to-fukuoka").replace("__HEAD__", "Tours and tickets in Fukuoka")
           .replace("__BLURB__", "Popular tours and tickets in Fukuoka, as listed by our partner. Check what is included, and the meeting point, before you book.")
           .replace("__MORE__", "See more tours and tickets in Fukuoka")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", "Fukuoka").replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w98's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-osaka-to-fukuoka-picks"
GYG_PICKS = [("Yatai food tours in Fukuoka", "fukuoka yatai food tour"),
             ("Hiroshima and Miyajima day trips", "hiroshima and miyajima day trip")]
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">Popular on this trip</strong> (partner link): %s</p>') % (
    GYG_PICKS_PID, " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-osaka-to-fukuoka-%d" % (quote(q), GYG_PARTNER, n)), lab)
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
    '<p>Osaka to Fukuoka is the whole length of one Shinkansen line: from Shin-Osaka to Hakata, no change, about two and a half hours. '
    'The questions are which train your pass covers, how late the last one runs, and whether to stop at Hiroshima on the way. '
    'This guide puts the official answers in one place, with the times and prices we could confirm and a clear note where we could not.</p>',
    toc_html,
    QUICK,
    TRAINS,
    JB_BOX,
    PASSES,
    FIRSTLAST,
    LUGGAGE,
    HIROSHIMA,
    FLYING,
    ARRIVING,
    GYG_BOX,
    GYG_PICKS_ROW,
    __import__('arigato_row').box('arigato-osaka-to-fukuoka', 'Starting in Osaka? Food tours', __import__('arigato_row').OSAKA_CARDS),   # the Osaka end of the trip; the food tour partner has nothing in Fukuoka (owner, 1 Dec 2026)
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
# one Sources list before the FAQ instead of a note under each section (as w98), names only (D59)
_src_keys = []
def _gather(m):
    for k in m.group(1).split():
        if k not in _src_keys:
            _src_keys.append(k)
    rest = m.group(2).split(CHECKED, 1)[1].strip() if CHECKED in m.group(2) else m.group(2).strip()
    return '<p class="ps-note">%s</p>' % rest if rest else ""
BODY = re.sub(r'<p class="ps-note" data-src="([^"]*)">(.*?)</p>\n?', _gather, BODY, flags=re.S)
if "data-src=" in BODY or len(_src_keys) < 20:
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

# hero button: a quiet way to the two Pocket Guides from the top of the article (as w96)
HERO_CTA = ('        <div style="margin:48px 0 0;text-align:center;">'
            '<a href="#save-offline" onclick="try{window.gtag&&gtag(\'event\',\'pocket_prompt\',{event_category:\'engagement\',action:\'open_hero\',page_path:location.pathname});}catch(e){}" '
            'style="display:inline-flex;align-items:center;gap:12px;background:#00C9A7;color:#0f0f23;text-align:left;padding:12px 14px 12px 20px;width:340px;max-width:100%;box-sizing:border-box;border-radius:12px;text-decoration:none;min-height:44px;box-shadow:0 6px 18px rgba(0,0,0,.28);line-height:1.2;">'
            '<span style="flex:1;min-width:0;text-align:left;">'
            '<span style="display:block;font-weight:700;font-size:0.8rem;opacity:0.8;">Save to your phone</span>'
            '<span style="display:block;font-weight:800;font-size:1.05rem;margin-top:2px;">Hakata and Hiroshima Pocket Guides</span>'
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
    __import__("hero_scene").scene("shinkansen-night"),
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
        die("leftover text from another guide in the Osaka to Fukuoka article: %r" % _bad)
if re.search(r"__[A-Z][A-Z_]+__", page):
    die("placeholder left in the page: %r" % re.search(r"__[A-Z][A-Z_]+__", page).group(0))
# every partner link on the page sends the referrer and is labelled sponsored (w72 checks this too)
for _a in re.findall(r'<a [^>]*href="https?://(?:www\.)?(?:japan-bullettrain\.com|getyourguide\.com|[a-z.]*airalo|airalo\.tpx\.li|[a-z.]*tpx\.li|[a-z.]*tpo\.lu)[^"]*"[^>]*>', page):
    _rel = re.search(r'rel="([^"]*)"', _a)
    if not _rel or not {"nofollow", "noopener", "sponsored"} <= set(_rel.group(1).split()) or "noreferrer" in _rel.group(1):
        die("partner link without rel=\"nofollow noopener sponsored\": %s" % _a[:160])
for _pid in ("jw-shinkansen-osaka-to-fukuoka", "gyg-osaka-to-fukuoka", "gyg-osaka-to-fukuoka-picks", "airalo-osaka-to-fukuoka"):
    if page.count('data-ps-placement="%s"' % _pid) != 1:
        die("placement %s not on the page exactly once" % _pid)
PUB = os.path.join(ROOT, "public")
for _p in ("hakata-pocket.html", "hiroshima-pocket.html", "blog/hakata-station-guide.html", "blog/osaka-to-hiroshima.html", "blog/hiroshima-station-guide.html", "blog/hiroshima-to-miyajima.html", "blog/osaka-station-guide.html", "blog/osaka-travel-guide.html", "blog/beppu-hells.html", "japan-budget.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)


# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/osaka-to-hiroshima" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Osaka to Hiroshima card (anchor for the new card) was not found: run w96 first")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Osaka to Fukuoka: title card with a bullet train" width="680" height="340" loading="lazy">\n'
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
    """A plain dark title card in the style of osaka-to-hiroshima-card-680.webp: a name and a drawn bullet train."""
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
    d.text((44 * S, 146 * S), "Fukuoka", font=big, fill=(255, 255, 255))
    d.text((46 * S, 218 * S), "Shinkansen to Hakata, via Hiroshima", font=small, fill=(201, 209, 240))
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
if bl_new != bl:
    open(BLOGLIST, "w", encoding="utf-8").write(bl_new)
    changed.append("blog.html (article card)")
if sm != orig:
    open(SITEMAP, "w", encoding="utf-8").write(sm)
    changed.append("sitemap.xml")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
