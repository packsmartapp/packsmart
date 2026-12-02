#!/usr/bin/env python3
"""
w130: new page /blog/fukui-dinosaur-museum (2 Dec 2026). The Fukui Prefectural Dinosaur Museum as a day trip from
Kanazawa: what the museum is (in its own words), hours, the closed days for winter 2026/27 from its planning calendar,
the dated and timed tickets (on sale 60 days ahead, same-day tickets only while any are left); the Hokuriku Shinkansen
from Kanazawa to Fukui (the December 2026 trains both ways, which passes cover it), the change at Fukui (out through the
JR gates on the 1st floor, up to Echizen Railway's 2nd-floor platform, about 10 minutes), Echizen Railway to Katsuyama,
the bus or a taxi to the museum, and a sample day put together from those timetables and labelled as our example; the
winter closures outside (the Field Station dig site until spring 2027, the park's fossil digging and Dino Park); two
short add-ons, Eiheiji (hours, the visitors' rules, cash only, the bus and the Eiheiji Liner) and Tojinbo (no bus from
Fukui Station, the train and bus, the trial Komatsu Airport bus until 28 February 2027); help (lockers, ICOCA on Echizen
Railway, phones, 110 and 119). An article without its own Pocket Guide (like Shirakawa-go, w110): it points to the
Kanazawa Station guide and its Pocket Guide. Built from the Mt Fuji generator (w122): same template, helpers, TOC tiles,
FAQ, related posts and the one Sources list. Official sources are NAMED in plain text, never linked (D59).

Run from the repo root:  python3 tools/w130_fukui_dinosaur_page.py   (right after w123 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (the hub card after Shirakawa-go, under the Kanazawa card),
w75 (Packy, topic "kanazawa", starters "dinosaur"), w76, w77 (band, kind "central"), w79, w87, w92, w125 (car rental,
pick-up Fukui), w97 and w72 (see CLAUDE.md). A card on /blog (this script). The link in from the Kanazawa Station guide's
"Next stop" section is written by w109 (marker ps-fukui-link).

Facts: ONLY from docs/research/fukui-sources.md (read 2 Dec 2026 from the Fukui Prefectural Dinosaur Museum, the Fukui
Prefectural Tourism Federation, Echizen Railway and its bus connection sheets, Keifuku Bus, Daihonzan Eiheiji, DMO
Sakai, the Katsuyama Dinosaur Forest's manager, JR East's December 2026 train pages and JNTO), plus Kanazawa basics from
docs/research/kanazawa-sources.md (the Kagayaki is all-reserved, what the Japan Rail Pass, the Hokuriku Arch Pass and the
Hokuriku Area Pass cover, Kanazawa Station's lockers and tourist information centre, 110, 119 and the Japan Visitor
Hotline, snow in Kanazawa). The note's "Gaps / blocked" section is obeyed: no regular Kanazawa - Fukui fare and no
Tsurugi times from Kanazawa (JR West's search was not read); no times or fares for the direct buses from Fukui Station
to the museum (booking site not read); the museum's out-of-date English pages are not used for fees, and its locker
details are given as the English FAQ's; Eiheiji's two closed-day statements are both given, and its route 88 bus counts
are hedged ("check on the day"); nothing is said about safety rules at the Tojinbo cliff edge (no official page); no
reason is given for the 25 to 28 January 2027 closure. Body copy carries no prices (owner's rule): tickets are
described in words and the official pages are named for the fares. Partner names never appear in our own words (D47).

Partner blocks (no Klook, no Booking.com, no luggage storage, no transfer box): the Shinkansen tickets box copied from
the Osaka Station guide (placement jw-shinkansen-fukui-dinosaur-museum; its own text says the company's tickets cover
the JR West Shinkansen lines, which run the Hokuriku Shinkansen between Kanazawa and Fukui) in the getting-there
section; a tours box with a search for the museum (placement gyg-fukui-dinosaur-museum, cmp ps-fukui-dinosaur-museum)
and its "See more" search link after the tickets section; the eSIM tiles copied from the Japan guide (placement
airalo-fukui-dinosaur-museum) before "Plan the trip". The car rental box comes from w125 (pick-up city Fukui, which the
widget serves: checked 2 Dec 2026 on widget.discovercars.com/locations/japan/fukui, "Fukui Railway Station"). SafetyWing
from w64. No row of tour searches under the box yet: the sandbox could not open the tours site to see whether searches
for Eiheiji and Tojinbo return matching tours.

Hero: a drawn scene of a dinosaur skeleton under the museum's silver egg-shaped dome at dusk, snowy mountains behind
(tools/hero_scene.py, kind "dino-dome"). The blog card image public/images/fukui-dinosaur-card-680.webp is drawn here
with Pillow (title, the dome and a skeleton); an existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/fukui-dinosaur-museum.html from the site template plus new body content.
  2. Makes public/images/fukui-dinosaur-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Shirakawa-go card.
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
SLUG = "fukui-dinosaur-museum"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-02"
READ_MIN = 14   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_fukui"   # ?src= on our own links from this page

TITLE = "Fukui Dinosaur Museum Day Trip from Kanazawa 2026/27: Timed Tickets, Trains, Bus and Winter Closures | PackSmart Blog"
H1 = "Fukui Dinosaur Museum: A Day Trip from Kanazawa 2026/27"
DESC = ("The Fukui Dinosaur Museum from Kanazawa: timed tickets, the Shinkansen, Echizen Railway and bus, winter closed "
        "days, plus Eiheiji and Tojinbo.")
KEYWORDS = ("Fukui Dinosaur Museum, Fukui Prefectural Dinosaur Museum, Katsuyama, Kanazawa day trip, Kanazawa to Fukui, "
            "Echizen Railway, Katsuyama Station, dinosaur museum tickets, Eiheiji, Tojinbo")
CARD_IMG = "fukui-dinosaur-card-680.webp"
CARD_TEXT = ("The museum's timed tickets, the Shinkansen from Kanazawa, Echizen Railway and the bus to Katsuyama, the "
             "winter closed days, and Eiheiji and Tojinbo nearby.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 2 December 2026; the URLs are in
#      docs/research/fukui-sources.md (and kanazawa-sources.md).
CHECKED = "Checked 2 December 2026."
SRC = {
    "museum": "Fukui Prefectural Dinosaur Museum: about the museum, opening hours and fees, ticket sales, how to enter, access, the visit-planning calendar and the home page notices (Japanese pages)",
    "museumen": "Fukui Prefectural Dinosaur Museum: the English home page, visitor information and FAQ (older than the Japanese pages)",
    "field": "Fukui Prefectural Dinosaur Museum: the Field Station (outdoor dinosaur museum) page",
    "forest": "Katsuyama Dinosaur Forest (its designated manager): the 2026 fossil digging and Dino Park notices",
    "jre": "JR East: Hokuriku Shinkansen train pages for December 2026 (Kanazawa - Fukui, both ways)",
    "jrpass": "JR West and the Japan Rail Pass site: the Hokuriku Arch Pass, the Hokuriku Area Pass, trains with all reserved seats, and the Japan Rail Pass's routes (as read for our Kanazawa Station guide, 1 December 2026)",
    "echizen": "Echizen Railway: the Fukui and Katsuyama station pages, connections with JR Fukui Station, IC cards and special tickets",
    "dinobus": "Daifuku Kotsu: the Katsuyama Station - Dinosaur Museum bus timetable (revised 1 April 2026), as posted by Echizen Railway",
    "jnto": "Japan National Tourism Organization (JNTO): Fukui, the Fukui Prefectural Dinosaur Museum, Eiheiji and Tojinbo",
    "fukue": "Fukui Prefectural Tourism Federation (fuku-e.com): the Dinosaur Museum, Eiheiji, Tojinbo and getting around Fukui",
    "eiheiji": "Daihonzan Eiheiji: its Japanese and English pages, visiting, the FAQs and the monastery's daily schedule",
    "keifuku": "Keifuku Bus: the Eiheiji Liner and Tojinbo route pages and the printed timetable of 1 October 2026; Echizen Railway's Eiheiji bus connection sheets (1 October 2026)",
    "sakai": "DMO Sakai (Sakai City's official tourism guide): Tojinbo and Oshima, and the Komatsu Airport - Tojinbo trial bus",
    "kanazawa": "Kanazawa City Tourism Association: Kanazawa Station's lockers and tourist information centre, emergencies, and winter weather (as read for our Kanazawa Station guide, 1 December 2026)",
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


# ---- the Shinkansen tickets box, as on the Osaka Station guide (copied as w109 and w114 do; its own placement id).
#      Kanazawa to Fukui is on the Hokuriku Shinkansen, run by JR West there; the box's own text says the company's
#      tickets cover the JR West Shinkansen lines (checked below, so the box is dropped loudly if that wording ever goes).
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
if "JR West" not in _jb:
    die("Shinkansen tickets box: its text no longer says it covers the JR West Shinkansen lines (leave the box out?)")
_RN = '<div class="jb-rn"><span class="jb-dot"></span><strong style="color:#0f0f23;font-size:1rem;">%s</strong></div>'
for _o, _n in (('data-ps-placement="jw-shinkansen-osaka"', 'data-ps-placement="jw-shinkansen-%s"' % SLUG),
               (_RN % "Shin-Osaka Station", _RN % "Kanazawa Station"),
               (_RN % "Tokyo" + _RN % "Hiroshima", _RN % "Fukui" + _RN % "Tsuruga"),
               ('Going on by bullet train?', 'Taking the Shinkansen to Fukui?'),
               ('Shinkansen to Tokyo, Nagoya, Hiroshima and Hakata leave from Shin-Osaka Station. ',
                'The Hokuriku Shinkansen to Fukui and Tsuruga leaves from Kanazawa Station. ')):
    if _jb.count(_o) != 1:
        die("Shinkansen tickets box: text not found once: %r" % _o[:80])
    _jb = _jb.replace(_o, _n)
JB_BOX = _jb.strip()


# ---------------------------------------------------------------- body content
def esc(s):
    return html.escape(s, quote=False)


FAQ = [
    ("How long does it take from Kanazawa to the Fukui Dinosaur Museum?",
     "About two hours each way. The Hokuriku Shinkansen to Fukui takes about 22 to 36 minutes, the museum asks you to allow about 10 minutes to change "
     "to Echizen Railway, the train to Katsuyama takes about 54 minutes and the bus to the museum 12 to 19 minutes. In our example from the December 2026 "
     "timetables, the 08:45 Kagayaki from Kanazawa reaches the museum at 10:39."),
    ("Do I need to book tickets for the Fukui Dinosaur Museum?",
     "Yes, in practice. The museum says entry needs a ticket for a set date and time, bought in advance on its website; tickets go on sale 60 days ahead. "
     "Same-day tickets are sold at the ticket machines only until the day's limit is reached, and on busy days such as long weekends there may be none. "
     "There are no phone bookings."),
    ("When is the Fukui Dinosaur Museum closed in winter 2026/27?",
     "On the museum's calendar read on 2 December 2026: 9, 23 and 31 December 2026; 1, 13 and 25 to 28 January 2027; 10 and 24 February 2027; and "
     "10 March 2027. Its rule is the 2nd and 4th Wednesdays and 31 December and 1 January, and it can close at short notice, so check the calendar for your date."),
    ("Can I visit the dinosaur dig site (Field Station) in winter?",
     "No. The Field Station has closed for the 2026 season and plans to reopen around mid to late April 2027; the date will be on the museum's website. "
     "It can only be visited on the dedicated bus tour from the museum."),
    ("Does the Japan Rail Pass cover the trip to the Dinosaur Museum?",
     "It covers the Hokuriku Shinkansen between Kanazawa and Fukui (the Kagayaki and Hakutaka are not excluded). No official page we read says that a JR pass "
     "covers Echizen Railway or the bus from Katsuyama Station, so plan to pay for those separately. The Hokuriku Area Pass gives non-reserved seats only, "
     "so it cannot be used on the all-reserved Kagayaki."),
    ("Can I use an IC card on Echizen Railway?",
     "ICOCA works, including Mobile ICOCA and ICOCA in Apple Pay, and it is sold at staffed stations. Discount fares do not apply when you pay by IC card. "
     "Echizen Railway shows its other accepted cards only as logos, which we could not read, so ask at the station if you carry a different card."),
    ("Where can I leave luggage?",
     "Kanazawa Station has 892 coin lockers in five places. Echizen Railway's Fukui Station has 68 coin lockers (20 inside the gates) and Katsuyama Station "
     "has 12. At the museum, the English FAQ says the coin lockers are next to the reception desk on the 3rd floor, and staff keep suitcases at reception "
     "if the lockers are full."),
    ("Can I combine the Dinosaur Museum with Eiheiji?",
     "Both are on Echizen Railway's Katsuyama Eiheiji Line: Eiheijiguchi, for the bus to Eiheiji, is 25 minutes from Fukui and Katsuyama 54 minutes. "
     "Eiheiji's gates open from 8:30 to 16:30 and the temple asks visitors to arrive by 16:00. We have not checked a timed plan for both in one day "
     "against the timetables, so work it out from the current timetables before you go."),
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
    "about": [{"@type": "Place", "name": "Fukui Prefectural Dinosaur Museum"}, {"@type": "Place", "name": "Katsuyama"},
              {"@type": "Place", "name": "Eiheiji"}, {"@type": "Place", "name": "Tojinbo"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Fukui Dinosaur Museum", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: the trip and the tickets"),
    ("museum", "The museum: what it is"),
    ("hours", "Hours and the winter 2026/27 closed days"),
    ("tickets", "Timed tickets: how booking works"),
    ("getting-there", "Getting there from Kanazawa"),
    ("sample-day", "A sample day (check the timetables)"),
    ("winter", "Winter: the dig site and the park outside"),
    ("eiheiji", "Add-on: Eiheiji temple"),
    ("tojinbo", "Add-on: the Tojinbo cliffs"),
    ("help", "Help and practical: lockers, cards, cash, phones"),
    ("plan", "Plan the trip"),
    ("save-offline", "The Kanazawa Station Pocket Guide"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "museum": "Museum", "hours": "Closed days", "tickets": "Tickets", "getting-there": "Getting there",
    "sample-day": "Sample day", "winter": "Winter", "eiheiji": "Eiheiji", "tojinbo": "Tojinbo", "help": "Help",
    "plan": "Plan", "save-offline": "Pocket Guide", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "The trip, the tickets"),
    ("tickets", "&#127915;", "Timed tickets", "On sale 60 days ahead"),
    ("hours", "&#128197;", "Closed days", "Winter 2026/27"),
    ("getting-there", "&#128644;", "Getting there", "Shinkansen, train, bus"),
    ("sample-day", "&#128338;", "A sample day", "From the timetables"),
    ("winter", "&#10052;&#65039;", "Winter", "Dig site closed"),
    ("eiheiji", "&#9961;&#65039;", "Eiheiji", "Zen temple, cash only"),
    ("help", "&#129523;", "Help", "Lockers, ICOCA, phones"),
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
<h2>Quick answer: the Dinosaur Museum from Kanazawa</h2>
<ul>
<li><strong>How long:</strong> about <strong>two hours each way</strong>: the Hokuriku Shinkansen to Fukui (about 22 to 36 minutes), a change of about 10 minutes, Echizen Railway to Katsuyama (about 54 minutes), then a bus (12 to 19 minutes) or a taxi (about 10 minutes).</li>
<li><strong>Book ahead:</strong> entry needs a <strong>ticket for a set date and time</strong>, bought on the museum&rsquo;s website. Tickets go on sale <strong>60 days ahead</strong>; same-day tickets are sold only while any are left, and busy days can sell out.</li>
<li><strong>Hours:</strong> 9:00 to 17:00, last entry 16:30. Closed on the 2nd and 4th Wednesdays, and this winter also 31 December, 1 January and 25 to 28 January 2027.</li>
<li><strong>Winter:</strong> the outdoor Field Station dig site is closed until spring 2027 (planned for mid to late April). The museum inside is open.</li>
<li><strong>Passes:</strong> the Japan Rail Pass covers the Shinkansen to Fukui; no official page we read says a JR pass covers Echizen Railway or the bus.</li>
<li><strong>Cards:</strong> ICOCA works on Echizen Railway. The museum&rsquo;s ticket machines take cash, cards, e-money and QR payments.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From the Fukui Prefectural Dinosaur Museum, Echizen Railway, JR East&rsquo;s timetables and JR West, checked 2 Dec 2026.</p>
</div>"""

MUSEUM = """<h2 id="museum">The museum: what it is</h2>
<p>In its own words (translated), the Fukui Prefectural Dinosaur Museum is &ldquo;a geology and palaeontology museum centred on dinosaurs, built in Katsuyama, Fukui, a major source of dinosaur fossils&rdquo;. Its English page calls it &ldquo;one of the leading dinosaur museums in the world&rdquo;.</p>
<ul>
<li><strong>Inside the silver dome:</strong> the exhibition rooms are &ldquo;inside the shining silver dome&rdquo; and have three zones, &ldquo;The World of Dinosaurs&rdquo;, &ldquo;Science of the Earth&rdquo; and &ldquo;History of Life&rdquo;. The museum counts <strong>51 dinosaur skeletons</strong> and well over a thousand specimens in 4,500 m&sup2; of rooms, with large dioramas and films.</li>
<li><strong>Robots:</strong> the English page: &ldquo;Visitors can have a close look at spectacular dinosaur animatronics (robots) showing powerful and realistic motions.&rdquo; JNTO describes &ldquo;a 3/4-scale Tyrannosaurus Rex robot&rdquo; guarding the skeletons, including the locally found Fukuiraptor and Fukuisaurus.</li>
<li><strong>Watch the technicians:</strong> on the first floor, JNTO says, you can watch the Fossil Preparation Lab &ldquo;through the window&rdquo;.</li>
<li><strong>Special exhibitions</strong> are &ldquo;held annually, typically from July to November&rdquo; (JNTO) and are ticketed separately.</li>
<li><strong>Fossil research experience:</strong> a hands-on session of about 120 minutes, booked together with the museum ticket, for primary school age and up (primary pupils with an adult). From 13 November 2026 to 5 April 2027 its T. rex skull activity is replaced by &ldquo;fossil dig plus&rdquo;.</li>
<li><strong>Where:</strong> 51-11 Terao, Muroko-cho, Katsuyama, in the Katsuyama Dinosaur Forest park. Phone <a href="tel:+81779880001">0779-88-0001</a>. The museum opened on 14 July 2000 and has since added a new wing.</li>
<li><strong>House rules</strong> (English page): &ldquo;Please refrain from eating, drinking, and smoking inside the museum.&rdquo; &ldquo;Flash photography and the use of tripods are strictly prohibited inside the museum.&rdquo; No pets, except service dogs. There is a museum shop and a restaurant.</li>
</ul>
""" + sources(["museum", "museumen", "jnto", "fukue"]) + """
<h3 id="hours">Hours and the winter 2026/27 closed days</h3>
<ul>
<li><strong>Hours:</strong> 9:00 to 17:00, last entry 16:30 (re-entry included). In the summer holidays the hours are longer (in 2026, 8:30 to 18:00 from 18 July to 16 August).</li>
<li><strong>The rule:</strong> closed on the 2nd and 4th Wednesdays (the next day when the Wednesday is a holiday; no closed days in the summer holidays) and on 31 December and 1 January. It &ldquo;may close at short notice for exhibition changes or maintenance&rdquo; (translated).</li>
</ul>
<p>The museum&rsquo;s visit-planning calendar, read on 2 December 2026, marks these days closed:</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Month</th><th>Closed</th></tr></thead>
<tbody>
<tr><td><strong>December 2026</strong></td><td>9, 23 and 31 December</td></tr>
<tr><td><strong>January 2027</strong></td><td>1 and 13 January, and Monday 25 to Thursday 28 January</td></tr>
<tr><td><strong>February 2027</strong></td><td>10 and 24 February</td></tr>
<tr><td><strong>March 2027</strong></td><td>10 March (24 March was not marked closed)</td></tr>
</tbody></table></div>
<p>The pages we read give no reason for the 25 to 28 January closure. The same calendar marks December weekdays as normal and weekends and 29 and 30 December as busy. Check the calendar again for your date before you book.</p>
""" + sources(["museum"]) + """
<h3 id="tickets">Timed tickets: how booking works</h3>
<ul>
<li><strong>Book on the museum&rsquo;s website:</strong> &ldquo;entry needs a ticket for a set date and time; buy it in advance from the museum&rsquo;s website&rdquo; (translated). Tickets go on sale <strong>60 days ahead</strong>. There are no phone bookings or sales.</li>
<li><strong>Entry slots:</strong> hourly from 9:00&ndash;10:00 to 15:00&ndash;16:00, then 16:00&ndash;16:30. A slot&rsquo;s tickets are sold until 15 minutes before it ends. Once inside there is no time limit, and you can go out and back in on the same day.</li>
<li><strong>Running late?</strong> &ldquo;If you are late because of transport, tell the staff at the entry gate&rdquo; (translated).</li>
<li><strong>Same-day tickets:</strong> sold at the ticket machines and the 3rd-floor reception until the day&rsquo;s limit is reached. On busy days such as the Obon holidays and three-day weekends tickets can sell out in advance, and then no same-day tickets are sold.</li>
<li><strong>Paying:</strong> online by credit card, Paidy or PayPay; at the museum&rsquo;s machines by cash, card, e-money or QR payment. Tickets are also sold at convenience stores (no refunds or discounts there). You can cancel until 16:30 on the day.</li>
<li><strong>Getting in:</strong> web tickets (a QR code) go through the entry gate on the main building&rsquo;s 3rd floor.</li>
<li><strong>Prices:</strong> there are adult, student, child and 70-and-over tickets; we give no prices because they change. Use the museum&rsquo;s Japanese fee page: its English &ldquo;Access &amp; Fee&rdquo; page and English FAQ are out of date (they still carry a COVID booking notice and an older rule for visitors over 70).</li>
</ul>
""" + sources(["museum", "museumen"])

GETTING = """<h2 id="getting-there">Getting there from Kanazawa</h2>
<p>The museum&rsquo;s own directions (translated): &ldquo;at JR Fukui Station change to Echizen Railway; ride the Katsuyama Eiheiji Line to Katsuyama, the last stop, then take a bus or taxi.&rdquo; So there are three legs.</p>
<h3>1. Kanazawa to Fukui: the Hokuriku Shinkansen</h3>
<ul>
<li><strong>Journey:</strong> on JR East&rsquo;s December 2026 train pages the Kagayaki takes about 22 to 31 minutes and the Hakutaka 34 to 36 minutes. JNTO gives &ldquo;About 35 minutes from Kanazawa on the Hokuriku Shinkansen&rdquo;.</li>
<li><strong>Morning trains to Fukui</strong> that run every day in December 2026: Kagayaki 501, Kanazawa 08:45 (Fukui 09:12); Kagayaki 503, 09:46 (10:09); Kagayaki 505, 10:47 (11:09); Kagayaki 507, 11:54 (12:25); Kagayaki 509, 12:51 (13:22).</li>
<li><strong>Back to Kanazawa,</strong> every day in December 2026: Kagayaki 510, Fukui 15:23 (Kanazawa 15:55); Kagayaki 512, 16:23 (16:47); Kagayaki 514, 17:31 (17:55); Kagayaki 516, 18:54 (19:19); Kagayaki 518, 20:33 (21:01). The Hakutaka 566 (13:20) and 568 (14:09) run on most days.</li>
<li><strong>Other trains:</strong> JR West&rsquo;s Tsurugi trains also run between Kanazawa and Fukui, about twice an hour into Fukui, but we could not read their Kanazawa times. The station&rsquo;s departure boards and the JR ticket office have them.</li>
<li><strong>Seats:</strong> every seat on the <strong>Kagayaki</strong> is reserved, so book a seat before you board; the Hakutaka also has non-reserved cars.</li>
<li><strong>Passes:</strong> the Japan Rail Pass covers the Kagayaki and the Hakutaka. The Hokuriku Arch Pass covers reserved seats on the Hokuriku Shinkansen between Tsuruga and Tokyo, which takes in Kanazawa to Fukui. The Hokuriku Area Pass gives non-reserved seats only, so not the Kagayaki. No official page we read says that a JR pass covers Echizen Railway or the bus to the museum.</li>
<li><strong>Fare:</strong> we could not read the regular Kanazawa to Fukui fare on an official page. The ticket machines and the JR ticket office at Kanazawa show it.</li>
</ul>
""" + sources(["jre", "jnto", "echizen", "jrpass"]) + "\n" + JB_BOX + """
<h3>2. The change at Fukui</h3>
<p>Echizen Railway (translated): to change from the Hokuriku Shinkansen &ldquo;you leave JR Fukui&rsquo;s 2nd-floor platform through the 1st-floor gates, then go up to Echizen Railway Fukui Station&rsquo;s 2nd-floor platform&rdquo;, and &ldquo;please allow about 10 minutes to change&rdquo;. Eiheiji&rsquo;s directions add that JR Fukui Station&rsquo;s <strong>east exit</strong> is the easy way to Echizen Railway.</p>
""" + sources(["echizen", "eiheiji"]) + """
<h3>3. Echizen Railway to Katsuyama, then the bus</h3>
<ul>
<li><strong>The line:</strong> the Katsuyama Eiheiji Line runs from Fukui (E1) to <strong>Katsuyama</strong> (E23, the end of the line) in about <strong>54 minutes</strong> in the daytime, passing Eiheijiguchi (E12) after 25 minutes.</li>
<li><strong>From Fukui:</strong> 8:05, 8:28, 8:57, then 9:25, 9:55 and every half hour (:25 and :55) until 20:55. Some early trains do not run on weekends and holidays, and Echizen Railway asks you to check running days over New Year.</li>
<li><strong>Back from Katsuyama:</strong> in the daytime at :19 and :49 past each hour.</li>
<li><strong>Tickets:</strong> ICOCA works (see Help). On museum open days there is a transport set ticket, sold at staffed stations, with an Echizen Railway one-day ticket and unlimited rides on the Daifuku Kotsu buses in Katsuyama; museum entry is not included, and the railway suggests you book your museum ticket first. A plain one-day ticket is sold only on Saturdays, Sundays, holidays and from 29 December to 3 January.</li>
</ul>
<p><strong>Katsuyama Station to the museum</strong> (Daifuku Kotsu, timetable revised 1 April 2026): two lines, the direct <strong>D-Line</strong>, which runs on days the museum is open, and the <strong>C-Line</strong> loop, which runs daily (its 8:03 from Katsuyama does not run on Sundays and holidays). The ride takes 12 to 19 minutes. Times marked (C) are the C-Line.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Direction</th><th>Departures</th></tr></thead>
<tbody>
<tr><td><strong>Katsuyama Station to the museum</strong></td><td>8:03 (C), 9:05, 9:33 (D and C), 10:00, 10:23 (C), 11:00, 11:30, 11:53 (C), 12:30, 13:00, 13:23 (C), 14:00, 14:30, 15:00, 15:30, 15:53 (C), 16:00, 16:30, 16:53 (C)</td></tr>
<tr><td><strong>The museum to Katsuyama Station</strong></td><td>8:22 (C), 9:17, 9:45, 9:49 (C), 10:13, 10:39 (C), 11:13, 11:43, 12:09 (C), 12:43, 13:13, 13:39 (C), 14:13, 14:43, 15:13, 15:43, 16:09 (C), 16:13, 16:43, 17:09 (C), and the last at <strong>17:13</strong></td></tr>
</tbody></table></div>
<ul>
<li><strong>By taxi:</strong> the museum&rsquo;s English page gives about 10 minutes from Katsuyama Station. The museum names Katsuyama Taxi, <a href="tel:+81779880251">0779-88-0251</a>, and Daifuku Taxi, <a href="tel:+81779881331">0779-88-1331</a>.</li>
<li><strong>Direct buses from JR Fukui Station:</strong> the museum also lists an XR bus straight to the museum, which it says runs daily; the Dinosaur Bus on Saturdays, Sundays, holidays and busy periods (1 April 2026 to 31 March 2027); a tour bus; and a direct bus from Awara on Fridays to Sundays and holidays. Their times and fares are on a booking site, and we could not read their times or fares.</li>
<li><strong>From Komatsu Airport:</strong> the museum points to the airport bus to Fukui or a rental car.</li>
</ul>
""" + sources(["museum", "museumen", "jnto", "echizen", "dinobus"])

SAMPLE = """<h2 id="sample-day">A sample day (check the timetables)</h2>
<p>This is <strong>our own example</strong>, put together from the official timetables above as they stood on 2 December 2026; it is not an official journey. Times change, so check each leg for your date.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Leg</th><th>Leave</th><th>Arrive</th></tr></thead>
<tbody>
<tr><td><strong>Hokuriku Shinkansen</strong> (Kagayaki 501, reserve a seat)</td><td>Kanazawa 08:45</td><td>Fukui 09:12</td></tr>
<tr><td><strong>Change at Fukui</strong> (allow about 10 minutes)</td><td>JR gates, 1st floor</td><td>Echizen Railway, 2nd floor</td></tr>
<tr><td><strong>Echizen Railway</strong></td><td>Fukui 9:25</td><td>Katsuyama 10:19</td></tr>
<tr><td><strong>Bus</strong></td><td>Katsuyama Station 10:23</td><td>The museum 10:39</td></tr>
<tr><td><strong>Bus back</strong></td><td>The museum 15:13</td><td>Katsuyama Station 15:26</td></tr>
<tr><td><strong>Echizen Railway</strong></td><td>Katsuyama 15:49</td><td>Fukui 16:42</td></tr>
<tr><td><strong>Hokuriku Shinkansen</strong> (Kagayaki 514)</td><td>Fukui 17:31</td><td>Kanazawa 17:55</td></tr>
</tbody></table></div>
<ul>
<li><strong>Which ticket slot:</strong> arriving at 10:39, a 10:00&ndash;11:00 entry slot fits. If a train runs late, the museum asks you to tell the staff at the entry gate.</li>
<li><strong>More time:</strong> later buses leave the museum every half hour or so; the last, at 17:13, reaches Fukui at 18:42 on the same sheet, in time for the Kagayaki 516 at 18:54.</li>
<li><strong>The bus sheet</strong> pairs the trains and buses itself: for example Fukui 9:25, Katsuyama 10:19, bus 10:23, museum 10:39; and back, museum 15:13, Katsuyama 15:26, train 15:49, Fukui 16:42.</li>
</ul>
""" + sources(["jre", "echizen", "dinobus", "museum"])

WINTER = """<h2 id="winter">Winter: the dig site and the park outside</h2>
<ul>
<li><strong>The Field Station</strong> (the outdoor dinosaur museum at the dig site in Kitadani, Katsuyama, &ldquo;Japan&rsquo;s largest dinosaur fossil dig site&rdquo;) has closed for the 2026 season, which ran from 17 April to 3 November. The museum plans to reopen it &ldquo;around mid to late April 2027&rdquo; and will post the date on its website. It can only be visited on the dedicated bus tour from the museum (about 120 minutes), with tour tickets online until 23:59 the day before.</li>
<li><strong>The park around the museum</strong> (the Katsuyama Dinosaur Forest): its outdoor fossil digging for families ended for 2026 on 30 November and plans to reopen from the spring holidays &ldquo;after the snow melts&rdquo;; the Dino Park with its life-size dinosaur models is closed in winter, from late November to the end of March.</li>
<li><strong>Snow:</strong> the museum warns that the area has snow in winter, and that studless winter tyres are a must for drivers. In Kanazawa, snow &ldquo;usually begins to fall around late December and continues frequently through February&rdquo;, and the tourism association suggests shoes with good grip, such as waterproof snow boots.</li>
<li><strong>Inside:</strong> the museum itself stays open in winter, apart from the closed days above, and the fossil research experience runs with its winter activity (&ldquo;fossil dig plus&rdquo;) until 5 April 2027.</li>
</ul>
""" + sources(["field", "museumen", "forest", "museum", "kanazawa"])

EIHEIJI = """<h2 id="eiheiji">Add-on: Eiheiji temple</h2>
<p>In the temple&rsquo;s own words: &ldquo;Eiheiji, &lsquo;The Temple of Eternal Peace&rsquo;, is one of the two head temples of Soto Zen.&rdquo; It was founded by Zen Master D&#333;gen in 1244, and &ldquo;over one hundred monks devote themselves wholeheartedly to his practice of shikantaza (&lsquo;single-minded sitting&rsquo;)&rdquo;.</p>
<ul>
<li><strong>Hours:</strong> gates open 8:30 and close 16:30; please arrive by 16:00. Times can change with the monastery&rsquo;s schedule (in December 2026, around the Rohatsu sesshin from 1 to 7 December and the year-end cleaning on 21 and 22 December).</li>
<li><strong>Closed days:</strong> the sources differ. The Japanese page says it is open every day of the year; the English page says &ldquo;Open all year round EXCEPT January 1st&rdquo;. If you plan to go on 1 January, check first.</li>
<li><strong>Paying:</strong> the English FAQ: &ldquo;Do you accept credit cards? No. Cash only.&rdquo; Sutra copying is suspended.</li>
<li><strong>The rules:</strong> &ldquo;All visitors, even those who come only for sightseeing, are received and are expected to behave with respect as participants in religious activities.&rdquo; &ldquo;Please wear neat, modest clothing&rdquo;; &ldquo;Be quiet all times, especially in the zazen, lecture, and ceremony halls&rdquo;; &ldquo;always keep to the left&rdquo;; &ldquo;Photographing the priests and monks is prohibited&rdquo;; &ldquo;Do not step into the gardens, but remain on the wooden corridor&rdquo;.</li>
<li><strong>Practical:</strong> a full look round takes just under an hour. The temple is on a slope with many stairs, but all the buildings are linked by roofed corridors. Wheelchairs reach only some areas; strollers are kept at reception. There is no temple meal for day visitors: have lunch at the shops outside. Reception <a href="tel:+81776633102">0776-63-3102</a>.</li>
<li><strong>Getting there:</strong> Echizen Railway to <strong>Eiheijiguchi</strong> (25 minutes from Fukui), then the Keifuku bus to Eiheiji, about 13 minutes, and a 5-minute walk. Keifuku&rsquo;s own sheet and Echizen Railway&rsquo;s sheet list different numbers of buses from Eiheijiguchi, so check on the day. Or the <strong>Eiheiji Liner</strong> from JR Fukui Station&rsquo;s East Exit, stand 1, about 28 minutes, every day: from Fukui 9:50, then hourly to 14:50 (plus 8:40 at weekends and on holidays); back from Eiheiji 10:40, 11:30, 12:30, 13:30, 14:30, 15:30 and 16:20. Seats are first come, first served, with no reservations; when it is full you cannot board.</li>
</ul>
""" + sources(["eiheiji", "jnto", "fukue", "echizen", "keifuku"])

TOJINBO = """<h2 id="tojinbo">Add-on: the Tojinbo cliffs</h2>
<p>JNTO: &ldquo;Tojinbo is a precipitous cliff approximately 25 meters high, formed by the rough waves of the Sea of Japan.&rdquo; Sakai City&rsquo;s tourism guide (translated): huge columns of rock formed from lava run for about 1 km along the coast. It is a natural monument and a place of scenic beauty.</p>
<ul>
<li><strong>Open:</strong> at any hour, with no entry fee. The sightseeing boat, about 30 minutes, sails 9:00 to 15:30 from November to March and may not sail in rough weather; JNTO: &ldquo;One of the best ways to view the cliffs is from the sea&rdquo;. Tojinbo Tower is open 9:00 to 16:30 in winter. The shops along the street to the cliffs close at about 16:00 in winter.</li>
<li><strong>Walks:</strong> the Ariso path runs about 2.7 km from Tojinbo to Oshima island (about 40 minutes), which JNTO says is reached by &ldquo;a vermilion bridge&rdquo;. The area is being rebuilt, with a new visitor centre due in fiscal 2027.</li>
<li><strong>Getting there:</strong> Keifuku Bus (translated): &ldquo;there is no bus from Fukui Station to Tojinbo; take the train to the Awara or Mikuni area, then the bus.&rdquo; Echizen Railway&rsquo;s Mikuni Awara Line to <strong>Mikuni</strong>, about 50 minutes from Fukui, then the bus from Mikuni Station, stand 1, about 10 to 12 minutes, and a 5-minute walk. Or Hapi-Line Fukui to <strong>Awara-Onsen</strong>, about 20 minutes, then the bus, about 43 to 45 minutes.</li>
<li><strong>Trial airport bus:</strong> a trial bus links Komatsu Airport, Tojinbo and Echizen Railway&rsquo;s Mikuni Station on Saturdays, Sundays, holidays and over New Year <strong>until 28 February 2027</strong>; first come, first served, no seat reservations; from Mikuni Station stand 3.</li>
<li><strong>Help:</strong> the tourist information at Mikuni Station, <a href="tel:+81776825515">0776-82-5515</a>.</li>
</ul>
""" + sources(["jnto", "sakai", "fukue", "keifuku"])

HELP = """<h2 id="help">Help and practical: lockers, cards, cash, phones</h2>
<ul>
<li><strong>Lockers:</strong> Kanazawa Station has 892 coin lockers in five places (cash or IC cards such as Suica and ICOCA). Echizen Railway&rsquo;s Fukui Station has 68 coin lockers, 20 of them inside the gates; Katsuyama Station has 12. At the museum, the English FAQ says the coin lockers are next to the reception desk on the 3rd floor, and that staff keep suitcases at reception if the lockers are full.</li>
<li><strong>IC cards:</strong> Echizen Railway takes ICOCA, including Mobile ICOCA and ICOCA in Apple Pay, and sells it at staffed stations. Discount fares do not apply with an IC card. Its list of other accepted cards is shown only as logos, which we could not read: ask at the station if you carry another card.</li>
<li><strong>Cash:</strong> Eiheiji takes cash only. The museum&rsquo;s ticket machines take cash, cards, e-money and QR payments.</li>
<li><strong>At Katsuyama Station:</strong> staffed 5:15 to 0:15, with toilets, public Wi-Fi and rental bicycles.</li>
<li><strong>Wheelchairs and strollers</strong> are lent at no charge at the museum&rsquo;s 3rd-floor reception.</li>
<li><strong>Phones:</strong> the museum <a href="tel:+81779880001">0779-88-0001</a>; Echizen Railway&rsquo;s customer centre <a href="tel:0120840508">0120-840-508</a> (Monday to Saturday, holidays included, 8:30 to 17:30); the Katsuyama buses (Daifuku Kotsu) <a href="tel:+81779881331">0779-88-1331</a>; Keifuku Bus <a href="tel:+81776577700">0776-57-7700</a>; the Kanazawa Station Tourist Information Center <a href="tel:+81762326200">076-232-6200</a> (8:30 to 20:00, daily, English spoken).</li>
<li><strong>Emergency:</strong> <a href="tel:119">119</a> for an ambulance or fire, <a href="tel:110">110</a> for the police. The <strong>Japan Visitor Hotline</strong>, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day, 7 days a week, in case of an accident or emergency.</li>
</ul>
""" + sources(["kanazawa", "echizen", "museumen", "eiheiji", "museum", "dinobus", "keifuku"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>The day starts and ends at Kanazawa: our <a href="/blog/kanazawa-station-guide?src=__SRCQ__">Kanazawa Station guide</a> has the exits, the Shinkansen tracks, the lockers and the trains to Tokyo, Kyoto and Osaka, and the <a href="/kanazawa-pocket?src=__SRCQ__">Kanazawa Station Pocket Guide</a> has the same on your phone, offline. Another day out from Kanazawa: our <a href="/blog/shirakawa-go?src=__SRCQ__">Shirakawa-go guide</a> has the bus to the thatched village. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with Kanazawa nights and your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Kanazawa Station Pocket Guide: no app, works offline</h3>
<p>Your day trip starts at Kanazawa Station: the exits, the Shinkansen tracks, the lockers and the buses, on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/kanazawa-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Kanazawa Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 2 December 2026 against the Fukui Prefectural Dinosaur Museum, Echizen Railway, the Katsuyama bus timetable, JR East&rsquo;s December 2026 Shinkansen pages, Daihonzan Eiheiji, Keifuku Bus, DMO Sakai, the Fukui Prefectural Tourism Federation, the Katsuyama Dinosaur Forest and JNTO, with Kanazawa&rsquo;s station facts and the rail passes as checked for our Kanazawa Station guide. Train and bus times come from the timetables valid on that day. Where the official sources differ (Eiheiji&rsquo;s closed days, the number of Eiheiji buses, the museum&rsquo;s English and Japanese pages) we say so. Where an official page did not tell us something (the regular Kanazawa to Fukui fare, the Tsurugi trains&rsquo; Kanazawa times, the direct buses from Fukui Station, the reason for the January closure, Echizen Railway&rsquo;s other IC cards) we say so instead of guessing. We give no prices: they change, and the official pages show them. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>2 Dec 2026:</strong> first version: the museum, its hours, winter closed days and timed tickets, the Shinkansen, Echizen Railway and the bus from Kanazawa, a sample day, the winter closures outside, Eiheiji, Tojinbo and help.</li>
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
    + _card("Shirakawa-go 2026/27", "The thatched gassho village: the buses from Kanazawa and Takayama, the rules and the 2027 light-up.", "/blog/shirakawa-go", "Destination Guide")
    + _card("Takayama Station Guide 2026", "The old town, the morning markets, the Hida trains and the bus to Shirakawa-go.", "/blog/takayama-station-guide", "Station Guide")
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


GYG_Q = "fukui dinosaur museum"
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Tours and tickets for the Dinosaur Museum")
           .replace("__BLURB__", "Tours and tickets that take in the museum, as listed by our partner. Check what is included, whether the museum&rsquo;s timed entry is part of it, the meeting point and the pick-up before you book.")
           .replace("__MORE__", "See more tours for the Fukui Dinosaur Museum")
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
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published December 2, 2026 · Last updated December 2026 · Facts checked 2 Dec 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    WARN_CSS,
    '<p>The Fukui Prefectural Dinosaur Museum, in the mountains at Katsuyama, is about two hours from Kanazawa by Shinkansen, a local train and a bus, '
    'close enough for a day trip. This guide puts the official answers in one place: what the museum is, its hours and the winter 2026/27 closed days, '
    'how its timed tickets work, the trains and bus from Kanazawa with a sample day, what is closed outside in winter, two add-ons in Fukui (Eiheiji temple '
    'and the Tojinbo cliffs) and where to get help, with a clear note where we could not confirm something.</p>',
    toc_html,
    QUICK,
    MUSEUM,
    GYG_BOX,
    GETTING,
    SAMPLE,
    WINTER,
    EIHEIJI,
    TOJINBO,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Staying on in Central Japan?</strong> Our <a href="/blog/takayama-station-guide">Takayama Station guide</a> has the old town and the Hida trains, '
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
           'read on 2 December 2026. Timetables, closed days, opening hours and ticket rules change, so check them for your date.</p>\n'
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "dino-dome", 2 Dec 2026)
    __import__("hero_scene").scene("dino-dome"),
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
_vis = re.sub(r"<style[^>]*>.*?</style>", "", _vis, flags=re.S)
for _bad in ("Fuji-Q", "Kawaguchiko", "Gotemba", "Hakuba", "Kumamoto", "Dazaifu", "Busta", "Lawson", "tokyo-pocket", "shinjuku-pocket"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the Fukui article: %r" % _bad)
# no prices in our own words (owner's rule): no yen figures in the visible text (the partner widgets render their own)
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text)
if _yen:
    die("a price in the body copy: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the note's gaps and disagreements (fukui-sources.md): said, not guessed
for _need in ("we could not read their times or fares", "we could not read the regular Kanazawa to Fukui fare",
              "the sources differ", "EXCEPT January 1st", "so check on the day", "our own example",
              "give no reason for the 25 to 28 January closure", "until 28 February 2027", "around mid to late April 2027"):
    if _need not in _text:
        die("missing on the page: %r" % _need)
if re.search(r"Tojinbo[^.]{0,200}\b(fence|railing|safety rule)", _text, re.I):
    die("a safety rule for the Tojinbo cliff edge is claimed, but no official page gives one")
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
for _p in ("kanazawa-pocket.html", "japan.html", "japan-budget.html", "blog/kanazawa-station-guide.html", "blog/shirakawa-go.html",
           "blog/takayama-station-guide.html", "blog/japan-etiquette.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/shirakawa-go" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Shirakawa-go card (anchor for the new card) was not found: run w110 first")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Fukui Dinosaur Museum: title card with a dinosaur skeleton under a silver dome" width="680" height="340" loading="lazy">\n'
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
    """A dark title card in the style of the other route cards: the name, the museum's silver egg-shaped dome and a
    dinosaur skeleton in front of it, snowy hills behind."""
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
    d.text((44 * S, 70 * S), "Fukui", font=ImageFont.truetype(fb, 50 * S), fill=(255, 255, 255))
    d.text((44 * S, 130 * S), "Dinosaur Museum", font=ImageFont.truetype(fb, 30 * S), fill=(255, 255, 255))
    d.text((46 * S, 180 * S), "day trip from Kanazawa", font=ImageFont.truetype(fb, 22 * S), fill=(220, 226, 246))
    d.text((46 * S, 222 * S), "Timed tickets, train, bus", font=ImageFont.truetype(fr, 19 * S), fill=(201, 209, 240))

    def P(pts, c):
        d.polygon([(x * S, y * S) for x, y in pts], fill=c)
    P(((330, 300), (380, 230), (420, 258), (470, 200), (520, 240), (600, 196), (650, 236), (680, 220), (680, 300)), (74, 82, 140))   # mountains
    for x, y in ((380, 230), (470, 200), (600, 196)):
        P(((x - 14, y + 14), (x, y), (x + 14, y + 14)), (233, 237, 248))                               # snow on the peaks
    d.ellipse((430 * S, 168 * S, 660 * S, 380 * S), fill=(201, 207, 230))                     # the silver dome (an egg)
    d.arc((448 * S, 182 * S, 642 * S, 366 * S), 200, 250, fill=(255, 255, 255, 200), width=5 * S)   # its shine
    d.rectangle((0, 296 * S, W * S, H * S), fill=(26, 29, 66))                                  # the ground
    bone = (27, 31, 58)
    d.polygon([(468 * S, 236 * S), (500 * S, 230 * S), (506 * S, 240 * S), (494 * S, 250 * S), (472 * S, 248 * S)], fill=bone)   # skull
    pts = [(506, 240), (524, 240), (532, 246), (570, 240), (610, 246), (640, 266), (664, 290)]
    d.line([(x * S, y * S) for x, y in pts], fill=bone, width=5 * S, joint="curve")             # spine and tail
    for x in range(536, 600, 10):
        d.line(((x * S, 244 * S), ((x + 2) * S, 270 * S)), fill=bone, width=2 * S)             # ribs
    for x0 in (588, 612):
        d.line(((x0 * S, 250 * S), ((x0 - 10) * S, 274 * S), (x0 * S, 296 * S)), fill=bone, width=5 * S, joint="curve")   # legs
    d.line(((540 * S, 252 * S), (546 * S, 266 * S)), fill=bone, width=3 * S)                  # arm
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
