#!/usr/bin/env python3
"""
w141: new page /blog/japan-itinerary-10-14-days (4 Dec 2026, backlog B110 step 4). A Japan itinerary for 10 days and for
14 days, day by day, for the searches "japan itinerary 10 days" and "japan itinerary 14 days", with an "Is the Japan Rail
Pass worth it?" section that does the sum for each route.

The 10-day route: Tokyo (three days), a day trip to Hakone or Mt Fuji, the Shinkansen to Kyoto, Kyoto, a Nara day trip,
Osaka, and home from Kansai Airport or back to Tokyo. The 14-day routes: the same nine days plus Hiroshima and Miyajima
(back to Tokyo for the flight home), or Tokyo, then Kanazawa, Shirakawa-go and Takayama, then Kyoto, Nara and Osaka. Each
day links to our own city, station and day-trip guides instead of repeating them, and each travel leg gives the official
"about" time with its source and checked date. It does not repeat the 7-day budget itinerary
(/blog/japan-7-day-itinerary-budget): the two pages link to each other (marker ps-itin14-link on the 7-day page).

The JR Pass section (D64, and the owner's decision of 4 Dec 2026: JAPAN RAIL PASS prices may appear like official fares,
each with its source and checked date, the source named and never linked, D59): the pass prices and the NOZOMI MIZUHO
Ticket prices from the official JAPAN RAIL PASS site (read again 4 Dec 2026), the Shinkansen single fares from the Smart
EX fare table (JR Central, JR West, JR Kyushu; checked 3 Dec 2026), JR West's HARUKA and SANYO-SHINKANSEN One-way
Tickets, the sum for each route and a plain verdict. Fares not on any page we could read (Kyoto to Nara and to Osaka by
JR, the Hokuriku Shinkansen to Kanazawa, the Limited Express Hida) are "check the fare", never guessed. All yen figures
sit inside that one section; the script fails if a price appears anywhere else in the body or in the FAQ.

Facts: ONLY from docs/research/japan-itinerary-sources.md (new, 4 Dec 2026) and the notes it points to
(japan-prices-sources.md, japan-basics-sources.md, nagoya-sources.md, hiroshima-sources.md, miyajima-sources.md,
kanazawa-sources.md, shirakawago-sources.md, takayama-sources.md, nara-sources.md, hakone-sources.md, fuji-sources.md,
and the sights notes for Tokyo, Ueno, Kyoto, Osaka, Kanazawa, Takayama and Hiroshima Castle). Body copy names no partner
(D47).

Partner blocks (no Klook, no Booking.com, no luggage storage, no car rental: this is a rail itinerary, like the Nara and
Hakone pages): the Shinkansen ticket box copied from the 7-day itinerary (placement jw-shinkansen-japan-itinerary-10-14-days)
in the JR Pass section; a tours box with a search for "kyoto" (placement gyg-japan-itinerary-10-14-days, cmp
ps-japan-itinerary-10-14-days) after the 10-day route and a row of four city searches under it (placement
gyg-japan-itinerary-10-14-days-picks, cmp -1 to -4); the eSIM tiles from the Japan guide (placement
airalo-japan-itinerary-10-14-days) before "Plan the trip". SafetyWing from w64; the airport transfer box (Narita or
Haneda to a Tokyo hotel) from w53, after day 1.

Hero: a drawn line of stops at dusk (Tokyo's towers, Mt Fuji, a Kyoto pagoda, Osaka Castle, Miyajima's torii) with a
Shinkansen in front (tools/hero_scene.py, kind "route-stops"). The /blog card image
public/images/japan-itinerary-10-14-days-card-680.webp is drawn here with Pillow; an existing copy is kept. og:image stays
og-default.png.

Run from the repo root:  python3 tools/w141_japan_10_14_day_itinerary_page.py   (right after w140 in CLAUDE.md's order)
Then: w53 (transfer box), w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (a line under the hub's Plan cards), w75
(Packy, topic "japan", starters "itinerary14"), w76, w77 (band, kind "trip"), w79, w87, w92, w137, w97 and w72.

What it does (idempotent):
  1. Builds public/blog/japan-itinerary-10-14-days.html from the site template plus new body content.
  2. Makes public/images/japan-itinerary-10-14-days-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the 7-day itinerary card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the link sentence (marker ps-itin14-link) to the 7-day itinerary, before its budget breakdown.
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
SEVEN = os.path.join(BLOG, "japan-7-day-itinerary-budget.html")
SLUG = "japan-itinerary-10-14-days"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-04"
READ_MIN = 18   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_itin14"   # ?src= on our own links from this page

TITLE = "Japan Itinerary for 10 and 14 Days 2026/27: Day by Day, and Is the JR Pass Worth It? | PackSmart Blog"
H1 = "Japan Itinerary for 10 and 14 Days (2026/27)"
DESC = ("A 10-day and a 14-day Japan itinerary, day by day: Tokyo, Hakone, Kyoto, Nara, Osaka, Hiroshima or Kanazawa, "
        "and the Japan Rail Pass sum for each.")
KEYWORDS = ("Japan itinerary 10 days, Japan itinerary 14 days, 2 weeks in Japan, 10 days in Japan, Japan Rail Pass worth it, "
            "JR Pass, Tokyo Kyoto Osaka itinerary, Hiroshima Miyajima, Kanazawa Takayama, Shinkansen")
CARD_IMG = "japan-itinerary-10-14-days-card-680.webp"
CARD_TEXT = ("Two routes day by day, Tokyo to Kyoto, Nara and Osaka, then Hiroshima or Kanazawa and Takayama, and the "
             "Japan Rail Pass sum done for each.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). The URLs and read dates are in
#      docs/research/japan-itinerary-sources.md and the notes it points to.
CHECKED = "Checked."
SRC = {
    "jrp": "JAPAN RAIL PASS official site (JR Group): Types and prices, Use of NOZOMI/MIZUHO trains and the special ticket's prices for all sections, and the scope of validity (read 24 November, 1 December and 4 December 2026)",
    "smartex": "Smart EX Service (JR Central, JR West, JR Kyushu): reserved-seat fare table as of 1 April 2025, for bookings made by 30 June 2027, and the service rules (read 27 November and 3 December 2026)",
    "jrc": "JR Central: Shinkansen timetable from 14 March 2026, the Nozomi peak periods, and the Takayama Station departure sheet (read 1, 2 and 30 November 2026... see the notes)",
    "jrw": "JR West: HARUKA One-way Ticket, SANYO-SHINKANSEN One-way Ticket and the baggage rules for the Tokaido and Sanyo Shinkansen (read 24 November and 1 December 2026)",
    "jre": "JR East: Hokuriku Shinkansen timetable for December 2026 (read 1 December 2026)",
    "miyajimaferry": "JR West Miyajima Ferry: access from Hiroshima Station and the crossing (read 30 November 2026)",
    "odakyu": "Odakyu Electric Railway: Tokyo to Hakone, every route compared (read 4 December 2026)",
    "fujikyu": "Fujikyu Bus: Shinjuku to Kawaguchiko Station highway bus (read 2 December 2026)",
    "kyotocity": "Kyoto City Official Travel Guide (Kyoto City Tourism Association): getting to Kyoto and the main sights (read 24 November and 2 December 2026)",
    "nara": "Nara City Tourism Association: access from Kyoto and Osaka (read 4 December 2026)",
    "osakainfo": "Osaka Convention & Tourism Bureau: getting to and from Osaka and the main sights (read 30 November and 2 December 2026)",
    "jnto": "Japan National Tourism Organization (JNTO): destination pages for Osaka, Hiroshima, Kanazawa and Takayama (read 24 November and 1 December 2026)",
    "gotokyo": "GO TOKYO (Tokyo Convention & Visitors Bureau) and the sights' own sites: Senso-ji, Meiji Jingu, the Tokyo Metropolitan Government Building, the East Gardens of the Imperial Palace, and Ueno Park (Tokyo Metropolitan Park Association) (read 23 November and 2 December 2026)",
    "nohi": "Nohi Bus: Takayama, Shirakawa-go and Kanazawa line, timetable from 1 December 2026 (read 1 December 2026)",
    "hokuriku": "Kanazawa City Tourism Association, Ishikawa Prefecture, Takayama Jinya and the Takayama tourist information pages (read 1 December 2026)",
    "hiroshimacastle": "Hiroshima Castle and Shukkeien garden: their own sites (read 3 December 2026)",
}
SRC["jrc"] = "JR Central: Shinkansen timetable from 14 March 2026, the Nozomi peak periods, and the Takayama Station departure sheet (read 30 November, 1 December and 2 December 2026)"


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


def block_in(text, pid):
    """A placement block from inside a longer line (balanced <div>), for the 7-day itinerary's one-line boxes."""
    i = text.find('data-ps-placement="%s"' % pid)
    if i < 0:
        die("placement block not found: " + pid)
    st = text.rfind("<div", 0, i)
    depth = 0
    for m in re.finditer(r"<div\b|</div>", text[st:]):
        depth += 1 if m.group(0).startswith("<div") else -1
        if depth == 0:
            return text[st:st + m.end()]
    die("unbalanced block: " + pid)


airalo = block("airalo-japan").replace("airalo-japan", "airalo-" + SLUG)
_a = "Install it before you fly, switch it on when you land. No airport SIM queue."
if _a not in airalo:
    die("airalo tagline not found")
airalo = airalo.replace(_a, "Set it up on your phone before the trip and switch it on when you land. No counter, no queue.")
for _o, _n in ((", opens Airalo", ", opens our eSIM partner"),
               ("Airalo asks you to verify your ID before you buy.", "The provider asks you to verify your ID before you buy.")):
    if _o not in airalo and _n not in airalo:   # the Japan guide may already carry the neutral wording (w65)
        die("eSIM block text not found: " + _o)
    airalo = airalo.replace(_o, _n)

# the Shinkansen ticket box from the 7-day itinerary (our own words already, no partner name: w65 checks that page)
if not os.path.isfile(SEVEN):
    die("the 7-day itinerary was not found")
_seven = open(SEVEN, encoding="utf-8").read()
JW_PID = "jw-shinkansen-" + SLUG
jw = block_in(_seven, "jw-shinkansen-itinerary").replace('data-ps-placement="jw-shinkansen-itinerary"', 'data-ps-placement="%s"' % JW_PID)
if "Going on to Kyoto or Osaka?" not in jw:
    die("the Shinkansen box heading changed on the 7-day itinerary")
jw = jw.replace("Going on to Kyoto or Osaka?", "Skipping the pass? Book the Shinkansen ahead", 1)


# ---------------------------------------------------------------- body content
def esc(s):
    return html.escape(s, quote=False)


def L(slug, text):
    """A link to one of our own pages, with this page's ?src= tag."""
    if not os.path.isfile(os.path.join(PUB, slug + ".html")):
        die("linked page missing: public/%s.html" % slug)
    return '<a href="/%s?src=%s">%s</a>' % (slug, SRCQ, text)


FAQ = [
    ("How many days do you need in Japan?",
     "It depends on what you want to see. Our 10-day route covers Tokyo, a day trip to Hakone or Mt Fuji, Kyoto, a day in Nara and "
     "Osaka. With 14 days you can add Hiroshima and Miyajima, or Kanazawa, Shirakawa-go and Takayama in the mountains. These are our "
     "own suggestions, built from the official travel times."),
    ("Is the Japan Rail Pass worth it for 10 days?",
     "Not for the 10-day routes on this page. The 7-day pass costs 50,000 yen bought online (JAPAN RAIL PASS official site, checked 4 December 2026). "
     "The Shinkansen from Tokyo to Kyoto is 13,970 yen and the airport train from Osaka to Kansai Airport 1,900 yen, so 15,870 yen plus local trains; "
     "going back to Tokyo instead comes to 28,490 yen (Smart EX fares, one adult, reserved Nozomi seat, checked 3 December 2026)."),
    ("Is the Japan Rail Pass worth it for 2 weeks?",
     "Not for our Hiroshima route: its three Shinkansen rides cost 44,280 yen (Smart EX fares, checked 3 December 2026), and they fall nine days apart, "
     "so you would need the 14-day pass at 80,000 yen. A pass pays off when you pack several long rides into 7 days: Tokyo to Hiroshima, Hakata "
     "(Fukuoka) and back comes to 52,600 yen, more than the 7-day pass at 50,000 yen. "
     "For the Kanazawa and Takayama route we could not confirm every fare, so check them on the operators' sites."),
    ("Does the Japan Rail Pass cover the Nozomi?",
     "Not on its own. The JAPAN RAIL PASS site says the Nozomi and Mizuho are not covered, but a pass holder can buy a special ticket "
     "for each ride to use them. The Hikari and Kodama on the same line are covered, and so are the Kagayaki and Hakutaka to Kanazawa."),
    ("How long is the Shinkansen from Tokyo to Kyoto?",
     "About 130 minutes on the Nozomi and 170 minutes on the Hikari, the Kyoto City Official Travel Guide says. JR Central's timetable "
     "has the first Nozomi leaving Tokyo at 6:00 and reaching Kyoto at 8:09."),
    ("Should I fly into Tokyo and out of Osaka?",
     "If your flights allow it, flying into Tokyo and home from Kansai Airport saves the ride back to Tokyo at the end: the 10-day "
     "route then ends in Osaka. It is our suggestion, not a rule; compare the flight prices for both ways."),
    ("Can I take a big suitcase on the Shinkansen?",
     "Yes, with a booking for a large one. JR West says baggage of 160 to 250 cm in total (length, width and height added together) "
     "needs a seat with a baggage area reserved on the Tokaido, Sanyo and Kyushu Shinkansen, and anything over 250 cm is not allowed."),
    ("Does the Japan Rail Pass cover Hakone and Nara?",
     "Not fully. For Hakone it takes you only as far as Odawara: the Romancecar and the transport in Hakone are not JR. For Nara, ride "
     "JR to JR Nara Station; the Kintetsu trains to Kintetsu-Nara Station are a private railway."),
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
    "about": [{"@type": "Place", "name": n} for n in ("Tokyo", "Kyoto", "Nara", "Osaka", "Hiroshima", "Kanazawa", "Takayama")],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Japan Itinerary for 10 and 14 Days", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: which route"),
    ("ten-days", "10 days: Tokyo, Kyoto, Nara and Osaka"),
    ("fourteen-hiroshima", "14 days: add Hiroshima and Miyajima"),
    ("fourteen-mountains", "14 days: Kanazawa, Shirakawa-go and Takayama"),
    ("jr-pass", "Is the Japan Rail Pass worth it?"),
    ("before-you-go", "Before you go: luggage, peak days, flights"),
    ("plan", "Plan the trip"),
    ("save-offline", "The Pocket Guides"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "ten-days": "10 days", "fourteen-hiroshima": "14 days: Hiroshima", "fourteen-mountains": "14 days: Kanazawa",
    "jr-pass": "JR Pass", "before-you-go": "Before you go", "plan": "Plan", "save-offline": "Pocket Guides", "sources": "Sources",
    "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Which route"),
    ("ten-days", "&#128197;", "10 days", "Tokyo to Osaka"),
    ("fourteen-hiroshima", "&#9961;&#65039;", "14 days", "Hiroshima, Miyajima"),
    ("fourteen-mountains", "&#127956;&#65039;", "14 days", "Kanazawa, Takayama"),
    ("jr-pass", "&#127915;", "JR Pass", "Worth it? The sum"),
    ("before-you-go", "&#129523;", "Before you go", "Luggage, peak days"),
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

PAGE_CSS = """<style>
.ps-card{background:#fff;border:2px solid #00C9A7;border-radius:14px;padding:22px 24px;margin:24px 0;}
.ps-card h2{margin-top:0!important;}
.ps-card ul{margin:0 0 14px 1.2rem;padding:0;}
.ps-card li{font-size:1.08rem;line-height:1.55;margin:0 0 9px;}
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
.ps-btn2{font:inherit;font-size:1rem;font-weight:700;color:#0f0f23;background:#fff;border:2px solid #00C9A7;border-radius:10px;padding:12px 18px;cursor:pointer;margin:6px 6px 0 0;}
.ps-btn2:hover,.ps-btn2:focus-visible{background:#00C9A7;color:#fff;}
.ps-about{background:#f8f9fa;border-radius:12px;padding:16px 20px;margin:28px 0;font-size:0.95rem;line-height:1.6;}
.ps-about h2{margin:0 0 6px!important;font-size:1.15rem!important;}
.ps-about ul{margin:6px 0 0 1.2rem;padding:0;}
.ps-day{border-left:4px solid #00C9A7;background:#fff;border-radius:0 12px 12px 0;padding:2px 0 2px 16px;margin:0 0 18px;}
.ps-day h3{margin:10px 0 6px!important;font-size:1.15rem!important;color:#0f0f23;}
.ps-day h3 .n{display:inline-block;min-width:4.2em;color:#0a8f78;font-weight:800;}
.ps-day p{margin:0 0 8px;line-height:1.65;}
.ps-day .leg{display:block;font-size:0.92rem;color:#3f5f58;background:#f0faf7;border-radius:8px;padding:8px 12px;margin:6px 0 10px;}
.ps-same{background:#f8f9fa;border-radius:12px;padding:14px 18px;margin:0 0 18px;line-height:1.6;}
.ps-verdict{display:inline-block;font-weight:800;border-radius:999px;padding:2px 10px;font-size:0.9rem;}
.ps-verdict.no{background:#FDECEF;color:#a3243b;}
.ps-verdict.yes{background:#E7FAF5;color:#0a8f78;}
.ps-verdict.check{background:#FFF6E0;color:#8a5a00;}
.ps-fare{white-space:nowrap;}
</style>"""


def day(n, title, body, leg=None, did=None):
    """One day of a route: a numbered heading, the plan, and the travel leg with its official time and source."""
    return ('<div class="ps-day"%s><h3><span class="n">Day %s</span> %s</h3>\n%s%s</div>'
            % (' id="%s"' % did if did else "", n, title, body, ('<span class="leg">&#128646; %s</span>' % leg) if leg else ""))


QUICK = """<div class="ps-card" id="quick">
<h2>Quick answer: which route</h2>
<ul>
<li><strong>10 days:</strong> Tokyo for three days and a day trip to Hakone or Mt Fuji, the Shinkansen to Kyoto, two days in Kyoto, a day in Nara, then Osaka. Fly home from Kansai Airport, or take the Shinkansen back to Tokyo.</li>
<li><strong>14 days, west:</strong> the same nine days, then <strong>Hiroshima and Miyajima</strong> and the Shinkansen back to Tokyo for the flight home.</li>
<li><strong>14 days, the mountains:</strong> Tokyo, then <strong>Kanazawa, Shirakawa-go and Takayama</strong>, then Kyoto, Nara and Osaka. The buses to Shirakawa-go need a reservation.</li>
<li><strong>Japan Rail Pass:</strong> for the 10-day routes and the Hiroshima route, single Shinkansen tickets cost less than the pass. <a href="#jr-pass">See the sum</a>.</li>
<li><strong>Travel times</strong> below are the official &ldquo;about&rdquo; times, each with its source. The routes are our own suggestion.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">Times and prices from JR Central, JR West, JR East, the JAPAN RAIL PASS site, the Smart EX fare table, Nohi Bus, Odakyu and the city tourism offices, checked between 24 November and 4 December 2026.</p>
</div>"""

INTRO_7 = ('<p>Only have a week? Our <a href="/blog/japan-7-day-itinerary-budget?src=%s">7-day Japan itinerary on a budget</a> covers Tokyo, '
           'Kyoto, Nara and Osaka in seven days with a cost breakdown. This page is for 10 days or two weeks: more time in each place, '
           'a day trip from Tokyo, and two ways to add a week&rsquo;s worth of Japan beyond the Golden Route.</p>') % SRCQ

TEN = "\n".join([
    '<h2 id="ten-days">10 days: Tokyo, Kyoto, Nara and Osaka</h2>',
    '<p>The classic first trip, at a pace that leaves room for jet lag and rain. Three nights in Tokyo plus a day trip, four nights in Kyoto with a day in Nara, and two nights in Osaka.</p>',
    day(1, "Arrive in Tokyo",
        "<p>Land at Narita or Haneda and get to your hotel: our %s and %s have the trains, buses and the way out of arrivals, and each has a Pocket Guide for your phone. If you have energy left, see the %s at dusk, or the lantern-lit alleys of %s.</p>\n"
        % (L("blog/narita-airport-guide", "Narita Airport guide"), L("blog/haneda-airport-guide", "Haneda Airport guide"),
           L("blog/shibuya-station-guide", "Shibuya Scramble Crossing"), L("blog/golden-gai-omoide-yokocho", "Golden Gai and Omoide Yokocho")),
        did="day-1"),
    day(2, "Tokyo: Asakusa, Ueno and the old east side",
        "<p>Start early at <strong>Senso-ji</strong> in Asakusa, the oldest Buddhist temple in the capital, through the Kaminarimon gate and Nakamise shopping street. Then <strong>Ueno Park</strong>, known for its cherry blossoms and Shinobazu Pond: our %s has the exits for the park. End the day in Akihabara for electronics, anime and games.</p>\n"
        % L("blog/ueno-station-guide", "Ueno Station guide")),
    day(3, "Tokyo: Harajuku, Shibuya and Shinjuku",
        "<p><strong>Meiji Jingu</strong>, a shrine in a forest a minute from Harajuku Station, then Takeshita Street. Cross the Scramble Crossing in Shibuya (our %s has the exit), and finish in Shinjuku at the Tokyo Metropolitan Government Building&rsquo;s free observatories, 202 metres up. Our %s has its exits and the way to the west side.</p>\n"
        % (L("blog/shibuya-station-guide", "Shibuya Station guide"), L("blog/shinjuku-station-guide", "Shinjuku Station guide"))),
    day(4, "Day trip: Hakone or Mt Fuji",
        "<p><strong>Hakone</strong> is the hot-spring hills, a ropeway over a volcanic valley and a boat across Lake Ashi: see our %s, including this winter&rsquo;s ropeway closures. <strong>Mt Fuji</strong> and Lake Kawaguchi are the other classic: see our %s. Both leave from Shinjuku, and neither is covered by the Japan Rail Pass all the way.</p>\n"
        % (L("blog/hakone-day-trip", "Hakone day trip guide"), L("blog/mt-fuji-day-trip", "Mt Fuji day trip guide")),
        leg="Shinjuku to Hakone-Yumoto by Romancecar: about 80 minutes (Odakyu, checked 4 December 2026). Busta Shinjuku to Kawaguchiko Station by bus: about 1 hour 45 minutes, traffic permitting (Fujikyu Bus, checked 2 December 2026)."),
    day(5, "Tokyo to Kyoto",
        "<p>Take the Tokaido Shinkansen from Tokyo Station (our %s has the Shinkansen gates). In Kyoto, start at the station with our %s, then spend the afternoon at <strong>Fushimi Inari Taisha</strong> and its tunnels of vermilion torii; there is no closing gate.</p>\n"
        % (L("blog/tokyo-station-guide", "Tokyo Station guide"), L("blog/kyoto-station-guide", "Kyoto Station guide")),
        leg="Tokyo to Kyoto: about 130 minutes by Nozomi, about 170 minutes by Hikari (Kyoto City Official Travel Guide, checked 24 November 2026). JR Central&rsquo;s timetable: Nozomi 1, Tokyo 6:00, Kyoto 8:09 (checked 2 December 2026)."),
    day(6, "Kyoto: temples and the geiko district",
        "<p><strong>Kiyomizu-dera</strong> early (it opens at 6:00), then walk down to <strong>Gion</strong> and Hanamikoji by Yasaka Shrine: photos on its private roads and of maiko are not allowed. Our %s has the sights, the buses and what to eat.</p>\n"
        % L("blog/kyoto-travel-guide", "Kyoto travel guide")),
    day(7, "Kyoto: Arashiyama and the Golden Pavilion",
        "<p>Arashiyama&rsquo;s Tenryu-ji garden and the Bamboo Grove path in the morning, <strong>Kinkaku-ji</strong>, the Golden Pavilion, in the afternoon (9:00 to 17:00), and Nishiki Market, where you eat at the shop, not while walking.</p>\n"),
    day(8, "Day trip to Nara",
        "<p>Todai-ji&rsquo;s Great Buddha, Kasuga Taisha and the deer of Nara Park. Our %s has the trains, the deer rules and the temples&rsquo; hours. Kintetsu-Nara Station is the closer one to the park.</p>\n"
        % L("blog/nara-day-trip", "Nara day trip guide"),
        leg="Kyoto to Nara: about 45 minutes by JR Miyakoji Rapid to JR Nara, or about 35 minutes by Kintetsu limited express (an extra limited express ticket) to Kintetsu-Nara (Nara City Tourism Association, checked 4 December 2026)."),
    day(9, "Kyoto to Osaka",
        "<p>A short ride to Osaka. See <strong>Osaka Castle</strong> and its park in the afternoon, and Dotonbori by the canal in the evening. Our %s covers the sights and food, and our %s Shin-Osaka and Umeda.</p>\n"
        % (L("blog/osaka-travel-guide", "Osaka travel guide"), L("blog/osaka-station-guide", "Osaka Station guide")),
        leg="Kyoto to Osaka by JR Special Rapid Service: about 30 minutes (Kyoto City Official Travel Guide, checked 24 November 2026)."),
    day(10, "Osaka, then home",
        "<p>A last morning in Osaka (Shinsekai and Tsutenkaku, or Universal Studios Japan if you add a day), then fly home from Kansai Airport with our %s, or take the Shinkansen back to Tokyo for a flight from Narita or Haneda.</p>\n"
        % L("blog/kansai-airport-guide", "Kansai Airport guide"),
        leg="Shin-Osaka to Tokyo: about two and a half hours by Shinkansen (JNTO, checked 24 November 2026)."),
    sources(["gotokyo", "odakyu", "fujikyu", "kyotocity", "jrc", "nara", "osakainfo", "jnto"]),
])

HIRO = "\n".join([
    '<h2 id="fourteen-hiroshima">14 days: add Hiroshima and Miyajima</h2>',
    '<p class="ps-same"><strong>Days 1 to 9:</strong> as the <a href="#ten-days">10-day route</a>, ending with a night in Osaka. Then go west on the Sanyo Shinkansen, and come back to Tokyo for the flight home.</p>',
    day(10, "Osaka to Hiroshima",
        "<p>Leave Osaka in the morning. In Hiroshima, the <strong>Peace Memorial Park</strong> and its museum take most of an afternoon: see our %s. Our %s has the trams and the way out of the station.</p>\n"
        % (L("blog/hiroshima-peace-park", "Peace Memorial Park guide"), L("blog/hiroshima-station-guide", "Hiroshima Station guide")),
        leg="Shin-Osaka to Hiroshima: about 1 hour 30 minutes by Shinkansen (Osaka Convention &amp; Tourism Bureau). JR Central&rsquo;s timetable: Nozomi 101, Shin-Osaka 7:11, Hiroshima 8:37 (checked 30 November 2026). Our %s compares the trains." % L("blog/osaka-to-hiroshima", "Osaka to Hiroshima guide")),
    day(11, "Miyajima",
        "<p>Itsukushima Shrine and the Great Torii in the sea; you can walk to the torii at low tide, so check the tide times for your day. Our %s has the trains, the two ferries and the island&rsquo;s visitor tax.</p>\n"
        % L("blog/hiroshima-to-miyajima", "Hiroshima to Miyajima guide"),
        leg="Hiroshima to Miyajimaguchi by JR: about 28 minutes, then the JR ferry: about 10 minutes (JR West Miyajima Ferry, checked 30 November 2026)."),
    day(12, "Hiroshima at a slower pace",
        "<p>The museum again if you ran out of time, <strong>Shukkeien</strong>, a garden from 1620 a short tram ride from the station, and the grounds of <strong>Hiroshima Castle</strong>: its main keep has been closed since March 2026, but the grounds stay open and are free.</p>\n"),
    day(13, "Hiroshima to Tokyo",
        "<p>The long ride back, with time for a last evening in Tokyo. If your flight leaves from Kansai Airport instead, go back to Shin-Osaka and stay in Osaka.</p>\n",
        leg="Hiroshima to Tokyo: around four hours by Shinkansen (JNTO). JR Central&rsquo;s timetable: Nozomi 74, Hiroshima 6:00, Tokyo 9:57 (checked 30 November 2026)."),
    day(14, "Fly home",
        "<p>From Narita or Haneda: allow time for the train or bus to the airport, which our airport guides list.</p>\n"),
    sources(["osakainfo", "jrc", "miyajimaferry", "jnto", "hiroshimacastle"]),
])

MOUNT = "\n".join([
    '<h2 id="fourteen-mountains">14 days: Kanazawa, Shirakawa-go and Takayama</h2>',
    '<p>Instead of going west, cross Japan through the mountains: the Hokuriku Shinkansen to Kanazawa, the bus to the thatched village of Shirakawa-go and on to Takayama, then the train down to Kyoto. In winter this route is snowy; the buses to Shirakawa-go need a reservation all year.</p>',
    '<p class="ps-same"><strong>Days 1 to 4:</strong> Tokyo and the day trip, as the <a href="#ten-days">10-day route</a>.</p>',
    day(5, "Tokyo to Kanazawa",
        "<p>The Hokuriku Shinkansen from Tokyo Station. Our %s has the station&rsquo;s Tsuzumi-mon gate, the Loop Bus and lockers.</p>\n"
        % L("blog/kanazawa-station-guide", "Kanazawa Station guide"),
        leg="Tokyo to Kanazawa by Kagayaki: 2 hours 27 minutes (JR East timetable for December 2026, checked 1 December 2026); JNTO says about 2 hours 30 minutes."),
    day(6, "Kanazawa",
        "<p><strong>Kenrokuen</strong> garden and Kanazawa Castle Park next to it, the Higashi Chaya geisha district with its gold leaf shops, and Omicho Market for Sea of Japan seafood. In winter, the snow ropes on Kenrokuen&rsquo;s pines.</p>\n"),
    day(7, "Shirakawa-go, then Takayama",
        "<p>Morning bus to <strong>Shirakawa-go</strong>&rsquo;s gassho farmhouses, then on to Takayama in the afternoon. Book both buses ahead: see our %s for the village&rsquo;s rules and the bus times.</p>\n"
        % L("blog/shirakawa-go", "Shirakawa-go guide"),
        leg="Kanazawa Station to Shirakawa-go: about 1 hour 15 minutes to 1 hour 25 minutes, every bus reservation only; Shirakawa-go to Takayama: about 50 minutes, for example 10:05 to 10:55 (Nohi Bus, timetable from 1 December 2026, checked 1 December 2026)."),
    day(8, "Takayama",
        "<p>The old town of Sanmachi, the Miyagawa and Jinya-mae morning markets, and <strong>Takayama Jinya</strong>. Our %s has the station, the bus centre and the sights.</p>\n"
        % L("blog/takayama-station-guide", "Takayama Station guide")),
    day(9, "Takayama to Kyoto",
        "<p>The Limited Express Hida down to Nagoya, then the Shinkansen to Kyoto. Our %s has the change. One Hida a day runs through to Kyoto and Osaka without the change (the 15:34 from Takayama).</p>\n"
        % L("blog/nagoya-station-guide", "Nagoya Station guide"),
        leg="Takayama to Nagoya by Hida: about 2 hours 20 minutes (JNTO, checked 1 December 2026); Nagoya to Kyoto by Nozomi: 34 minutes (JR Central timetable, checked 2 December 2026)."),
    '<p class="ps-same"><strong>Days 10 to 14:</strong> Kyoto (days 10 and 11, with Fushimi Inari, Kiyomizu-dera and Gion, or Arashiyama), the Nara day trip (day 12), Osaka (day 13), and home from Kansai Airport (day 14), as in <a href="#ten-days">the 10-day route</a>.</p>',
    sources(["jre", "jnto", "hokuriku", "nohi", "jrc"]),
])

# ---- the JR Pass section: the only place on the page with yen figures (D64, and JR Pass prices with their source and
#      checked date: owner, 4 Dec 2026). Every figure sits in <span class="ps-fare">.
def F(s):
    return '<span class="ps-fare">%s</span>' % s


JRPASS = "\n".join([
    '<h2 id="jr-pass">Is the Japan Rail Pass worth it?</h2>',
    '<p>The JAPAN RAIL PASS is a JR Group ticket for visitors from abroad who enter Japan as a &ldquo;temporary visitor&rdquo;. It gives 7, 14 or 21 days in a row on JR trains, so the question is simple: do your JR rides in that time cost more than the pass? Here is the sum for the routes on this page.</p>',
    '<h3>What it covers on these routes</h3>',
    '<ul>',
    '<li><strong>Covered:</strong> JR trains and the Shinkansen, including the Hikari and Kodama on the Tokaido and Sanyo Shinkansen and the Kagayaki to Kanazawa; the Limited Express Hida; the JR ferry to Miyajima.</li>',
    '<li><strong>Not without an extra ticket:</strong> the <strong>Nozomi</strong> and Mizuho. A pass holder buys an &ldquo;[ONLY WITH JAPAN RAIL PASS] NOZOMI MIZUHO Ticket&rdquo; for each ride.</li>',
    '<li><strong>Not covered:</strong> subways, private railways and their buses: the Romancecar and the transport in Hakone (the pass takes you only as far as Odawara), the bus to Mt Fuji, Kintetsu to Nara, and the Nohi Bus to Shirakawa-go and Takayama.</li>',
    '</ul>',
    '<h3>What it costs</h3>',
    '<p>Standard car, one adult (JAPAN RAIL PASS official site, checked 4 December 2026). Children 6 to 11 have their own lower prices, and the Green Car pass costs more.</p>',
    '<div class="ps-scroll"><table class="checklist-table">',
    '<thead><tr><th>Pass</th><th>Bought online on the official site</th><th>Bought at an overseas agency</th></tr></thead>',
    '<tbody>',
    '<tr><td><strong>7 days</strong></td><td>%s</td><td>%s</td></tr>' % (F("50,000 yen"), F("53,000 yen")),
    '<tr><td><strong>14 days</strong></td><td>%s</td><td>%s</td></tr>' % (F("80,000 yen"), F("84,000 yen")),
    '<tr><td><strong>21 days</strong></td><td>%s</td><td>%s</td></tr>' % (F("100,000 yen"), F("105,000 yen")),
    '</tbody></table></div>',
    '<p>The Nozomi ticket for pass holders, one ride, from the same site (checked 4 December 2026): Tokyo to Kyoto %s, Tokyo to Shin-Osaka %s, Tokyo to Hiroshima %s; Shin-Osaka to Hiroshima %s (checked 30 November 2026).</p>'
    % (F("4,960 yen"), F("4,960 yen"), F("6,500 yen"), F("4,170 yen")),
    '<h3>The sum for each route</h3>',
    '<p>Single Shinkansen fares: one adult, one way, a reserved seat on the Nozomi in the normal season, from the Smart EX fare table of JR Central, JR West and JR Kyushu (checked 3 December 2026). The airport train: JR West&rsquo;s HARUKA One-way Ticket for visitors (checked 24 November 2026). Local JR trains (Kyoto to Nara, Kyoto to Osaka, to Miyajimaguchi) are not in the sum: we could not read their fares on an official page, so check the fare at the station.</p>',
    '<div class="ps-scroll"><table class="checklist-table">',
    '<thead><tr><th>Route</th><th>Single tickets</th><th>Pass needed</th><th>Verdict</th></tr></thead>',
    '<tbody>',
    '<tr><td><strong>10 days</strong>, home from Kansai Airport</td><td>Tokyo to Kyoto %s, Osaka to Kansai Airport %s: %s plus local trains</td><td>7 days, %s</td><td><span class="ps-verdict no">Not worth it</span></td></tr>'
    % (F("13,970 yen"), F("1,900 yen"), F("15,870 yen"), F("50,000 yen")),
    '<tr><td><strong>10 days</strong>, back to Tokyo</td><td>Tokyo to Kyoto %s, Shin-Osaka to Tokyo %s: %s plus local trains</td><td>7 days, %s</td><td><span class="ps-verdict no">Not worth it</span></td></tr>'
    % (F("13,970 yen"), F("14,520 yen"), F("28,490 yen"), F("50,000 yen")),
    '<tr><td><strong>14 days</strong>, Hiroshima and Miyajima</td><td>Tokyo to Kyoto %s, Shin-Osaka to Hiroshima %s, Hiroshima to Tokyo %s: %s plus local trains</td><td>14 days, %s (the Shinkansen days are day 5 and day 13)</td><td><span class="ps-verdict no">Not worth it</span></td></tr>'
    % (F("13,970 yen"), F("10,750 yen"), F("19,560 yen"), F("44,280 yen"), F("80,000 yen")),
    '<tr><td><strong>14 days</strong>, Kanazawa and Takayama</td><td>Tokyo to Kanazawa and Takayama to Nagoya: check the fare (not on a page we could read); Nagoya to Kyoto %s</td><td>Depends on the fares</td><td><span class="ps-verdict check">Do the sum</span></td></tr>'
    % F("5,710 yen"),
    '</tbody></table></div>',
    '<p><strong>When does the pass pay off?</strong> When you pack several long rides into the pass&rsquo;s days. From the same fare table, Tokyo to Hiroshima %s, Hiroshima to Hakata (Fukuoka) %s and Hakata back to Tokyo %s come to %s, more than the 7-day pass at %s. Two things move the line: with the pass you ride the Hikari for nothing extra or pay the Nozomi ticket on top, and Smart EX&rsquo;s reserved seats cost a little more or less by season.</p>'
    % (F("19,560 yen"), F("9,430 yen"), F("23,610 yen"), F("52,600 yen"), F("50,000 yen")),
    '<p><strong>Cheaper tickets for visitors:</strong> JR West sells discounted one-way tickets to visitors before they travel, such as the SANYO-SHINKANSEN One-way Ticket from Osaka to Hiroshima at %s (checked 24 November 2026). Smart EX bookings can be changed as many times as you like, free, before you pass the ticket gate (Smart EX, checked 27 November 2026).</p>'
    % F("7,900 yen"),
    '<p>To see your own sum, with your travellers, cities and nights, use our <a href="/japan-budget?src=%s">Japan trip cost calculator</a>: it itemises the pass and the single fares from the same official prices.</p>' % SRCQ,
    jw,
    sources(["jrp", "smartex", "jrw"]),
])

BEFORE = """<h2 id="before-you-go">Before you go: luggage, peak days, flights</h2>
<ul>
<li><strong>Big suitcase on the Shinkansen:</strong> JR West says baggage of <strong>160 to 250 cm</strong> in total (length, width and height added together) needs a seat with a baggage area reserved on the Tokaido, Sanyo and Kyushu Shinkansen; over 250 cm is not allowed. Book the space when you book the seat.</li>
<li><strong>New Year:</strong> JR Central makes every seat on the Nozomi reserved in its peak periods, including <strong>25 December 2026 to 5 January 2027</strong>, 9 to 11 January and 20 to 22 March 2027. Book early for those days.</li>
<li><strong>Flights:</strong> on the 10-day and the mountain routes, flying into Tokyo and home from Kansai Airport saves the ride back at the end. That is our suggestion; compare both ways when you book.</li>
<li class="ps-visapage-link"><strong>Visa:</strong> check your passport in our <a href="/blog/do-i-need-a-visa-for-japan?src=art_itin14" style="color:#00C9A7;text-decoration:underline;">Do I need a visa for Japan?</a>: 74 countries and regions need no visa for a short stay, everyone else applies before travelling.</li>
<li><strong>Two big stations:</strong> Tokyo and Shinjuku are the stations most people get lost in. Our Pocket Guides for them work offline (below).</li>
</ul>
""" + sources(["jrw", "jrc"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Pack with our <a href="/blog/japan-travel-packing-guide?src=__SRCQ__">Japan travel and packing guide</a>, and see the whole trip&rsquo;s cost in our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a>, which itemises it from official prices where they exist, with your own hotel, food and flight figures. Every Japan guide is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

_PG = [("tokyo", "Tokyo Station"), ("shinjuku", "Shinjuku Station"), ("kyoto", "Kyoto Station"), ("osaka", "Shin-Osaka and Osaka"),
       ("hiroshima", "Hiroshima Station"), ("kanazawa", "Kanazawa Station")]
for _k, _n in _PG:
    if not os.path.isfile(os.path.join(PUB, _k + "-pocket.html")):
        die("Pocket Guide missing: %s-pocket.html" % _k)
SAVE_BOX = ('<div class="ps-about" id="save-offline">\n'
            '<h3 style="margin:0 0 6px;">The Pocket Guides: no app, works offline</h3>\n'
            '<p>Each big station on these routes has a Pocket Guide: the exits, the platforms, lockers and help on one page that works with no signal. Add the ones you need to your Home Screen before you go. Then open each from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>\n<p>'
            + "\n".join('<a class="ps-btn2" href="/%s-pocket?src=%s" onclick="try{window.gtag&amp;&amp;gtag(\'event\',\'pocket_prompt\',{event_category:\'engagement\',action:\'open_box\',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;margin:0 8px 8px 0;">%s</a>' % (k, SRCQ, n) for k, n in _PG)
            + '</p>\n<p><a href="/pocket-guides?src=%s">See all the Pocket Guides</a></p>\n' % SRCQ
            + '<ul>\n<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>\n'
            '<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>\n</ul>\n</div>')
SAVE_BOX = SAVE_BOX.replace("&amp;&amp;", "&&")

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. The routes are our own suggestion; the travel times are the official &ldquo;about&rdquo; times from JR Central, JR East, JR West, JNTO, Nohi Bus, Odakyu, Fujikyu Bus and the Kyoto, Nara and Osaka tourism offices, each with the date we checked it. The prices in the Japan Rail Pass section come from the official JAPAN RAIL PASS site, the Smart EX fare table and JR West, with their dates. Where we could not read a fare on an official page (local JR trains, the Hokuriku Shinkansen, the Hida) we say so instead of guessing. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>4 Dec 2026:</strong> first version: a 10-day route, two 14-day routes and the Japan Rail Pass sum for each.</li>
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
    + _card("Japan 7-Day Itinerary on a Budget", "Tokyo, Kyoto, Nara and Osaka in a week, with a cost breakdown.", "/blog/japan-7-day-itinerary-budget", "Itinerary Guide")
    + _card("Japan Travel &amp; Packing Guide", "Visas, seasons, money and what to pack for Japan.", "/blog/japan-travel-packing-guide", "Destination Guide")
    + _card("Kyoto Travel Guide", "The sights, the buses and what to eat in Kyoto.", "/blog/kyoto-travel-guide", "Destination Guide")
    + '    </div>\n</div>')

# ---- tours box: a search for Kyoto (partner D7IXONS, this page's own cmp), as w140. Hides itself if the widget does not
#      load. Heading and blurb in our own words (D47).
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

GYG_Q = "kyoto"
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Tours and tickets in Kyoto")
           .replace("__BLURB__", "Guided walks, tea ceremonies and day trips in Kyoto, as listed by our partner. Check what is included and the meeting point before you book.")
           .replace("__MORE__", "See more tours in Kyoto")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Tokyo tours", "tokyo"), ("Osaka tours", "osaka"), ("Hiroshima and Miyajima tours", "hiroshima miyajima"),
             ("Shirakawa-go tours", "shirakawa-go")]
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">More along the route</strong> (partner link): %s</p>') % (
    GYG_PICKS_PID, " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-%s-%d" % (quote(q), GYG_PARTNER, SLUG, n)), lab)
        for n, (lab, q) in enumerate(GYG_PICKS, 1)))

AFFILIATE_P = ('<p style="font-size:0.82rem;color:#999;margin-bottom:0.5rem;padding-bottom:0.8rem;border-bottom:1px solid #eee;">'
               'This article contains affiliate links. If you make a purchase through these links, we may earn a small commission at no extra cost to you. '
               '<a href="/affiliate-disclosure" style="color:#00C9A7;">Learn more</a>.</p>')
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
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published December 4, 2026 · Last updated December 2026 · Facts checked 4 Dec 2026, sources first read from 24 Nov</p>',
    AFFILIATE_P,
    share,
    PAGE_CSS,
    '<p>Ten days is enough for Tokyo, a day in the mountains, Kyoto, Nara and Osaka without rushing; two weeks lets you add Hiroshima and '
    'Miyajima, or the mountain towns of Kanazawa and Takayama. This page lays out both, day by day, with the official travel time for every '
    'leg, and then does the sum everyone asks about: is the Japan Rail Pass worth it for these routes?</p>',
    INTRO_7,
    toc_html,
    QUICK,
    TEN,
    GYG_BOX,
    GYG_PICKS_ROW,
    HIRO,
    MOUNT,
    JRPASS,
    BEFORE,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>First time in Japan?</strong> Our <a href="/blog/japan-etiquette">Japanese etiquette guide</a> covers trains, temples and '
    'the rules that carry fines, and our <a href="/blog/japan-travel-medical-insurance">guide to travel medical insurance for Japan</a> what to know before you fly.\n</div>',
    share,
    faq_html(),
    CTA,
    ABOUT,
    RELATED,
])
# one Sources list before the FAQ instead of a note under each section (as w140), names only (D59)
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
SOURCES = ('<h2 id="sources">Sources</h2>\n<p>Every time and price on this page comes from the official sources below, '
           'read between 24 November and 4 December 2026. Timetables, fares, pass prices and ticket rules change, so check them for your dates.</p>\n'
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "route-stops", 4 Dec 2026)
    __import__("hero_scene").scene("route-stops"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Itinerary Guide • Japan · Published 4 Dec 2026 · __READ__ min read</div>',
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
BODY = re.sub(r'<div class="ps-scroll">.*?</div>', add_labels, BODY, flags=re.S)
# neutral rule check (visible text and JSON-LD)
bad = re.findall(r"\b(India|Indian|INR|Rs\.?|rupee|lakh|Aadhaar|UPI|VFS|BLS)\b|₹", page)
if bad:
    die("neutral-rule violation in generated page: %r" % sorted(set(map(str, bad))))
if "data-ps-placement=\"pickups-japan\"" in page or "airalo-japan\"" in page:
    die("placement id rename failed")

# GA4 click names for the partner links on this page (idempotent)
for _dom, _nm in (("p.sakuramobile.jp", "Sakura_Mobile"), ("japan-bullettrain.com", "Japan_Bullet_Train"), ("klook.tpo.lu", "Klook")):
    if "'%s'" % _dom not in page:
        page = page.replace("'klook.tpx.li': 'Klook',", "'%s': '%s',\n        'klook.tpx.li': 'Klook'," % (_dom, _nm), 1)
    if "'%s'" % _dom not in page:
        die("could not add %s to the affiliate click map" % _dom)

_vis = re.sub(r"<script[^>]*>.*?</script>", "", BODY, flags=re.S)
_vis = re.sub(r"<style[^>]*>.*?</style>", "", _vis, flags=re.S)
_vis = re.sub(r"<svg[^>]*>.*?</svg>", "", _vis, flags=re.S)
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
# prices only inside the JR Pass section (D64 and the owner's 4 Dec 2026 decision), each said with its source and date
_i0, _i1 = _vis.index('<h2 id="jr-pass">'), _vis.index('<h2 id="before-you-go">')
_jr, _rest = _vis[_i0:_i1], _vis[:_i0] + _vis[_i1:]
_rest = _rest.replace(re.sub(r"<script[^>]*>.*?</script>|<style[^>]*>.*?</style>|<svg[^>]*>.*?</svg>", "", jw, flags=re.S), "")
_PRICE = r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円|YEN)\b|\bJPY\s?\d"
_rest_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _rest))))
if re.search(_PRICE, _rest_text):
    die("a price outside the JR Pass section: %r" % re.findall(_PRICE, _rest_text)[:5])
_jr_nofare = re.sub(r'<span class="ps-fare">.*?</span>', "", _jr, flags=re.S)
_jr_nofare = _jr_nofare.replace(re.sub(r"<script[^>]*>.*?</script>|<style[^>]*>.*?</style>|<svg[^>]*>.*?</svg>", "", jw, flags=re.S), "")
if re.search(_PRICE, html.unescape(re.sub(r"<[^>]+>", " ", _jr_nofare))):
    die("a yen figure in the JR Pass section outside a ps-fare span")
if len(re.findall(r'<span class="ps-fare">', _jr)) < 20:
    die("the JR Pass section lost its fares")
for _need in ("JAPAN RAIL PASS official site, checked 4 December 2026", "Smart EX fare table of JR Central, JR West and JR Kyushu (checked 3 December 2026)",
              "HARUKA One-way Ticket for visitors (checked 24 November 2026)", "(checked 30 November 2026)", "check the fare"):
    if _need not in html.unescape(_jr):
        die("the JR Pass section does not say: %r" % _need)
for _q, _a in FAQ:
    if re.search(_PRICE, _q + _a):
        die("a price in the FAQ: " + _q)
# the sums add up (the figures in the table are the fare table's, so a changed fare must change its total)
for _parts, _tot in (((13970, 1900), 15870), ((13970, 14520), 28490), ((13970, 10750, 19560), 44280), ((19560, 9430, 23610), 52600)):
    if sum(_parts) != _tot:
        die("a JR Pass sum does not add up: %r" % (_parts,))
# every travel leg names its source and a checked date
for _leg in re.findall(r'<span class="leg">(.*?)</span>', _vis, re.S):
    if "checked" not in _leg:
        die("a travel leg without its checked date: " + _leg[:80])
for _need in ("our own suggestion", "reservation only", "Nozomi", "check the tide times", "not covered", "only as far as Odawara"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# not confirmed (japan-itinerary-sources.md): no figures for these
if re.search(r"Kansai Airport[^.]{0,40}Kyoto[^.]{0,30}\d+ minutes", _text):
    die("a Kansai Airport to Kyoto time (the official figures differ)")
# the Pocket Guide wording (CLAUDE.md): never "app" for the guide, never "Install" or "free" for it
for _w in ("Install", "the app", "free Pocket Guide", "Pocket Guide app"):
    if re.search(r"\b%s\b" % re.escape(_w), _text):
        die("Pocket Guide wording: %r" % _w)
# quiet tone: no exclamation marks or hype words in our visible text
_plain = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'\son\w+="[^"]*"', "", _vis))))   # the share row's own JS says "Copied!"
if "!" in _plain:
    die("exclamation mark in the visible text: %r" % _plain[max(0, _plain.index("!") - 60):_plain.index("!") + 5])
for _w in ("must-see", "must see", "hidden gem", "stunning", "breathtaking", "amazing", "unmissable", "bucket list", "best in the world"):
    if _w in _plain.lower():
        die("hype word in the visible text: %r" % _w)
# D47: no partner names in our own words (the partner links' own URLs are allowed)
for _p in ("GetYourGuide", "Airalo", "Klook", "Arigato", "DiscoverCars", "Discover Cars", "Japan Bullet Train", "japan-bullettrain", "Booking.com", "Welcome Pickups"):
    if _p.lower() in _text.lower():
        die("partner name in our own words: " + _p)
if re.search(r"__[A-Z][A-Z_]+__", page):
    die("placeholder left in the page: %r" % re.search(r"__[A-Z][A-Z_]+__", page).group(0))
# no outbound links except partner links (D59): every <a href="http..."> in the body must be a partner link
for _h in re.findall(r'<a [^>]*href="(https?://[^"]+)"', BODY):
    if not re.match(r"https?://(www\.)?(packsmartapp\.com|getyourguide\.com|japan-bullettrain\.com|[a-z.]*airalo[a-z.]*|[a-z.]*tpx\.li|[a-z.]*tpo\.lu|wa\.me|api\.whatsapp\.com|twitter\.com|x\.com|www\.facebook\.com|facebook\.com|www\.linkedin\.com|pinterest\.com|www\.pinterest\.com)", html.unescape(_h)):
        die("outbound link that is not a partner link: " + _h[:120])
for _a in re.findall(r'<a [^>]*href="https?://(?:www\.)?(?:japan-bullettrain\.com|getyourguide\.com|[a-z.]*airalo|airalo\.tpx\.li|[a-z.]*tpx\.li|[a-z.]*tpo\.lu)[^"]*"[^>]*>', page):
    _rel = re.search(r'rel="([^"]*)"', _a)
    if not _rel or not {"nofollow", "noopener", "sponsored"} <= set(_rel.group(1).split()) or "noreferrer" in _rel.group(1):
        die("partner link without rel=\"nofollow noopener sponsored\": %s" % _a[:160])
for _h in re.findall(r'href="(https://www\.getyourguide\.com[^"]*)"', BODY):
    _u = html.unescape(_h)
    if not re.match(r"https://www\.getyourguide\.com/s/\?q=[^&]+&partner_id=D7IXONS&cmp=ps-%s(-\d+)?$" % re.escape(SLUG), _u):
        die("tours link is not a search with this page's campaign tag: " + _u)
for _pid in ("gyg-" + SLUG, "gyg-%s-picks" % SLUG, "airalo-" + SLUG, JW_PID):
    if len(re.findall(r'<(?:div|p)\b[^>]* data-ps-placement="%s"' % re.escape(_pid), page)) != 1:
        die("placement %s not on the page exactly once" % _pid)
for _no in ("klook", "radicalstorage", "welcomepickups", "booking.com", "kiwitaxi", "discovercars"):
    if _no in BODY.lower():
        die("a block this page should not have: " + _no)
for _p in ("japan.html", "japan-budget.html", "pocket-guides.html", "contact.html", "blog/japan-etiquette.html",
           "blog/japan-travel-medical-insurance.html", "blog/japan-travel-packing-guide.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/japan-7-day-itinerary-budget" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the 7-day itinerary card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Japan itinerary for 10 and 14 days: title card with a Shinkansen and a line of stops" width="680" height="340" loading="lazy">\n'
            '            <div class="blog-card-body">\n'
            '                <span class="tag">Itinerary Guide</span>\n'
            '                <h2>%s</h2>\n'
            '                <p>%s</p>\n'
            '                <span class="meta">December 4, 2026 &middot; %d min read</span>\n'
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
    """A dark title card in the style of the other route cards: the name, and a Shinkansen over a line of five stops."""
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
    c0, c1 = (15, 15, 35), (70, 58, 112)
    for y in range(H * S):
        for x in range(W * S):
            t_ = min(1.0, max(0.0, (x / (W * S)) * 0.4 + (y / (H * S)) * 0.6))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t_) for i in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    d.text((44 * S, 52 * S), "Japan", font=ImageFont.truetype(fb, 56 * S), fill=(255, 255, 255))
    d.text((44 * S, 122 * S), "10 & 14 days", font=ImageFont.truetype(fb, 34 * S), fill=(255, 255, 255))
    d.text((46 * S, 172 * S), "Day by day, and is the", font=ImageFont.truetype(fr, 19 * S), fill=(201, 209, 240))
    d.text((46 * S, 198 * S), "JR Pass worth it?", font=ImageFont.truetype(fr, 19 * S), fill=(201, 209, 240))
    # the route: a dotted teal line with five stops and their names
    y0 = 284
    for x in range(30, 660, 16):
        d.line((x * S, y0 * S, (x + 8) * S, y0 * S), fill=(0, 201, 167), width=3 * S)
    for x, name in ((70, "Tokyo"), (200, "Kyoto"), (320, "Nara"), (440, "Osaka"), (580, "Hiroshima")):
        d.ellipse(((x - 8) * S, (y0 - 8) * S, (x + 8) * S, (y0 + 8) * S), fill=(15, 15, 35), outline=(0, 201, 167), width=4 * S)
        d.text(((x - 22) * S, (y0 + 14) * S), name, font=ImageFont.truetype(fr, 13 * S), fill=(220, 226, 246))
    # a Shinkansen nose on the right, above the line
    def P(pts, c):
        d.polygon([(x * S, y * S) for x, y in pts], fill=c)
    P(((420, 250), (600, 250), (650, 238), (604, 222), (420, 222)), (244, 245, 251))
    d.line((420 * S, 242 * S, 630 * S, 242 * S), fill=(47, 111, 214), width=4 * S)
    for k in range(7):
        d.rounded_rectangle(((432 + k * 22) * S, 228 * S, (446 + k * 22) * S, 235 * S), radius=2 * S, fill=(43, 57, 112))
    d.rectangle((380 * S, 252 * S, 680 * S, 258 * S), fill=(20, 22, 58))
    # Mt Fuji, small, top right
    P(((480, 170), (556, 96), (574, 92), (650, 170)), (90, 99, 166))
    P(((542, 110), (556, 96), (574, 92), (588, 110), (576, 118), (565, 108), (554, 118)), (244, 245, 251))
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- link in (marker ps-itin14-link): a sentence on the 7-day itinerary before its budget breakdown. Checked before
#      anything is written.
CALLOUT = ('<p class="ps-itin14-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
           'font-size:0.92rem;margin:20px 0;">Have 10 days or two weeks? Our <a href="/blog/%s?src=itin7_itin14" style="color:#00C9A7;text-decoration:underline;">'
           'Japan itinerary for 10 and 14 days</a> adds a day trip from Tokyo, Hiroshima and Miyajima or Kanazawa and Takayama, and does the '
           'Japan Rail Pass sum for each route.</p>') % SLUG
link_writes = []
_anchor = '<h2 id="full-budget">'
if "ps-itin14-link" not in _seven:
    if _seven.count(_anchor) != 1:
        die("link anchor not found once in the 7-day itinerary: %r" % _anchor)
    link_writes.append((SEVEN, "japan-7-day-itinerary-budget.html", _seven.replace(_anchor, CALLOUT + "\n\n" + _anchor, 1)))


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
    changed.append(_f + " (link to the 10 and 14 day itinerary)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
