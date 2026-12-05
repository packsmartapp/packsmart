#!/usr/bin/env python3
"""
w94: new page /blog/hiroshima-to-miyajima + offline /miyajima-pocket (30 Nov 2026). The first guide beyond the Golden
Route: Hiroshima to Miyajima (Itsukushima), the two ferries, the Miyajima visitor tax, the floating torii and the last
boats back. Built from the Sapporo Station generator (w71): same template, partner-block helpers, Sources list and
Pocket Guide shell (flex column, .panels, bottom .tabs, .sheet via openInfo, storage prefix "myj" as w44 expects).

Run from the repo root:  python3 tools/w94_miyajima_page.py
Then, as for the other guides: w44, w45, w46, w47, w48, w49, w55, w56, w83 (pocket chain), then w64, w65, w66, w67,
w69, w75, w76, w93 and w72 (see CLAUDE.md for the order).

Facts: ONLY from docs/research/miyajima-sources.md (the two ferry operators, JR West, Hiroden, Setonaikai Kisen,
Hatsukaichi City, the Miyajima Tourist Association, Itsukushima Shrine, the Miyajima Ropeway, Hiroshima Prefecture,
Dive! Hiroshima, Japan Post Bank and JNTO; checked 30 November 2026). Anything not in that file is left out, or the page
says what to do instead ("ask at the tourist information office beside Miyajima pier", "check the timetable at
Miyajimaguchi Station or ask station staff"). Not confirmed, so not given: the JR train fare and first/last trains
between Hiroshima and Miyajimaguchi, the Peace Park boat's timetable and fares (only "check the operator"), where the
ATMs are on the island or at Miyajimaguchi, locker sizes and prices, and toilets beyond the nursing-room list.
Official prices (ferries, visitor tax, shrine, ropeway, tram, high-speed boat) are facts with their checked date and
official link; partner prices and partner names never appear in our own words (D47).

Partner blocks (no Klook, no car rental, no hotel links): a tours-and-tickets box with a search for Miyajima
(placement gyg-hiroshima-to-miyajima, cmp ps-hiroshima-to-miyajima-gyg) after the on-the-spot sections, the eSIM tiles
copied from the Japan guide (placement airalo-hiroshima-to-miyajima), and in the Pocket Guide one tours link after the
utility tiles (D51), labelled "(partner link)".
Added 30 Nov 2026 (owner-approved): a "Popular for Miyajima" row of two tour searches under the tours box (placement
gyg-hiroshima-to-miyajima-picks, cmp ps-hiroshima-to-miyajima-1 and -2; outside the box, so it stays if the widget
fails), and a luggage storage callout with the owner-supplied Hiroshima tracked link (placement miyajima-luggage)
after the lockers facts. The Pocket Guide is unchanged.

Hero photo: public/images/miyajima-great-torii-1600.jpg (CC0, Balon Greyjoy, via Wikimedia Commons; checked by eye:
the Great Torii in the sea, mountains behind, no people). og:image stays og-default.png (CLAUDE.md).
Home-screen icons: public/images/miyajima-icon-v2-192.png, -512.png, -maskable-512.png and miyajima-apple-touch-180.png
(a torii on water, drawn as SVG and rendered to PNG on 30 Nov 2026; they must exist before this runs).

What it does (idempotent):
  1. Builds public/blog/hiroshima-to-miyajima.html from the site template taken from
     public/blog/japan-travel-packing-guide.html (head, CSS, nav, footer, tracking scripts) plus new body content.
  2. Builds public/miyajima-pocket.html (offline Pocket Guide), miyajima-sw.js and miyajima-pocket.webmanifest
     (cache miyajima-pocket-v1, network-first; later scripts bump it).
  3. Makes public/images/miyajima-great-torii-card-680.webp (680x340 crop of the hero) for the blog card
     (an existing copy is kept).
  4. Adds one sentence linking to the new page in the Japan guide (marker: hiroshima-to-miyajima link), right after
     the Sapporo Station guide sentence that w71 adds.
  5. Adds the page to public/sitemap.xml (and moves the Japan guide's lastmod forward, never back) and an article card
     to public/blog.html after the Kyoto travel guide card.
It does NOT touch public/travel-essentials.html.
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
SLUG = "hiroshima-to-miyajima"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-11-30"
READ_MIN = 10   # placeholder only: w69 sets the real read time from the words on the page

TITLE = "Hiroshima to Miyajima 2026: Trains, Ferries, the Visitor Tax & the Floating Torii | PackSmart Blog"
H1 = "Hiroshima to Miyajima 2026: Trains, Ferries, the Visitor Tax and the Floating Torii"
DESC = ("Hiroshima to Miyajima: JR train and ferry, tram line 2 or the port boat, the two ferries compared, "
        "the 100-yen visitor tax and when to walk to the torii.")
KEYWORDS = ("Hiroshima to Miyajima, Miyajima ferry, JR Miyajima ferry, Miyajima Matsudai ferry, Miyajima visitor tax, "
            "Miyajimaguchi, Itsukushima Shrine, floating torii, Great Torii low tide, Miyajima ropeway, last ferry from Miyajima, "
            "Japan Rail Pass Miyajima ferry")
HERO = "/images/miyajima-great-torii-1600.jpg"
HERO_CREDIT = ('Photo: <a href="https://commons.wikimedia.org/wiki/File:20181111_Itsukushima_Shrine_torii-2.jpg" target="_blank" '
               'rel="noopener" style="color:inherit;">Balon Greyjoy, CC0, via Wikimedia Commons</a>')
CARD_IMG = "miyajima-great-torii-card-680.webp"

# ---- official sources (docs/research/miyajima-sources.md), checked 30 November 2026
CHECKED = "Checked 30 November 2026."
_JF = "https://jr-miyajimaferry.co.jp/"
_MK = "https://www.miyajima-matsudai.co.jp/"
_HC = "https://www.city.hatsukaichi.hiroshima.jp/soshiki/"
SRC = {
    "jfaccess": (_JF + "en/access/", "JR West Miyajima Ferry: access from Hiroshima"),
    "jfbf": (_JF + "en/barrier-free/", "JR West Miyajima Ferry: barrier-free route from JR Miyajimaguchi Station"),
    "jftt": (_JF + "en/timetable/", "JR West Miyajima Ferry: timetable"),
    "jfpeak": (_JF + "en/timetable/peak/", "JR West Miyajima Ferry: busy-day timetable"),
    "jfny": (_JF + "en/timetable/newyear/", "JR West Miyajima Ferry: New Year timetable"),
    "jffare": (_JF + "fare", "JR West Miyajima Ferry: fares (Japanese)"),
    "jfic": (_JF + "ic_card", "JR West Miyajima Ferry: IC cards (Japanese)"),
    "jfroute": (_JF + "en/route/", "JR West Miyajima Ferry: the Great Torii route"),
    "jfhome": (_JF, "JR West Miyajima Ferry: service notices (Japanese)"),
    "mkaccess": (_MK + "en/access.html", "Miyajima Matsudai Kisen: access"),
    "mksched": (_MK + "en/schedule.html", "Miyajima Matsudai Kisen: timetable"),
    "mkprice": (_MK + "en/price.html", "Miyajima Matsudai Kisen: fares"),
    "mkticket": (_MK + "en/ticket.html", "Miyajima Matsudai Kisen: ferry and ropeway ticket"),
    "jrwpass": ("https://www.westjr.co.jp/global/en/ticket/pass/hiroshima_yamaguchi/", "JR West: Hiroshima-Yamaguchi Area Pass (valid ferry)"),
    "hdsched": ("https://www.hiroden.co.jp/en/s-schedules.html", "Hiroden: tram timetables"),
    "hdfare": ("https://www.hiroden.co.jp/en/s-fares.html", "Hiroden: tram fares"),
    "hdhow": ("https://www.hiroden.co.jp/en/s-howtoride.html", "Hiroden: how to ride"),
    "hd1day": ("https://www.hiroden.co.jp/en/e-1day.html", "Hiroden: 1 Day Streetcar and Ferry Pass"),
    "skboat": ("https://setonaikaikisen.co.jp/kouro/highspeedship/", "Setonaikai Kisen: Hiroshima Port to Miyajima high-speed boat (Japanese, from 1 September 2026)"),
    "mtaprice": ("https://www.miyajima.or.jp/timetable/newryoukin.pdf", "Miyajima Tourist Association: prices and timetables on Miyajima (PDF, Japanese, 1 July 2026)"),
    "mtatide": ("https://www.miyajima.or.jp/english/sio/sio.php", "Miyajima Tourist Association: Tide Info (walk to the torii, floating shrine)"),
    "mtatorii": ("https://www.miyajima.or.jp/english/spot/spot_ootorii.html", "Miyajima Tourist Association: the Great Torii"),
    "mtafaq": ("https://www.miyajima.or.jp/faq.html", "Miyajima Tourist Association: FAQ (Japanese)"),
    "mtamap": ("https://www.miyajima.or.jp/map/map_kanko.html", "Miyajima Tourist Association: sightseeing map (Japanese)"),
    "taxcity": (_HC + "110/59551.html", "Hatsukaichi City: Miyajima Visitor Tax (Japanese)"),
    "taxvisit": (_HC + "9/108494.html", "Hatsukaichi City: the visitor tax for visitors (Japanese)"),
    "taxyear": (_HC + "9/98622.html", "Hatsukaichi City: paying the visitor tax for a year (Japanese)"),
    "shadm": ("https://www.itsukushimajinja.jp/en/admission.html", "Itsukushima Shrine: hours and admission"),
    "shaccess": ("https://www.itsukushimajinja.jp/en/access.html", "Itsukushima Shrine: access"),
    "shroute": ("https://www.itsukushimajinja.jp/en/route.html", "Itsukushima Shrine: route through the shrine"),
    "shworks": ("https://www.itsukushimajinja.jp/jp/construction.html", "Itsukushima Shrine: repair works (Japanese)"),
    "rope": ("https://miyajima-ropeway.info/english/", "Miyajima Ropeway: hours, service status and booking days"),
    "ropefare": ("https://miyajima-ropeway.info/english/fare/", "Miyajima Ropeway: fares"),
    "ropeaccess": ("https://miyajima-ropeway.info/english/access/", "Miyajima Ropeway: access and the free shuttle bus"),
    "diveacc": ("https://dive-hiroshima.com/en/information/access-miyajima/", "Dive! Hiroshima: how to get to Miyajima"),
    "divetic": ("https://dive-hiroshima.com/en/information/tourist_information_centers/", "Dive! Hiroshima: tourist information centers"),
    "divelock": ("https://dive-hiroshima.com/en/information/post-38345/", "Dive! Hiroshima: coin lockers"),
    "deer": ("https://www.pref.hiroshima.lg.jp/site/eco/miyajima-shika.html", "Hiroshima Prefecture: the deer of Miyajima (Japanese)"),
    "jpbank": ("https://www.jp-bank.japanpost.jp/en/ias/en_ias_index.html", "Japan Post Bank: ATMs for cards issued abroad"),
    "jnto": ("https://www.japan.travel/en/destinations/chugoku/hiroshima/miyajima/", "Japan National Tourism Organization: Miyajima"),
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


airalo = block("airalo-japan").replace("airalo-japan", "airalo-hiroshima-to-miyajima")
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
# ---- luggage storage callout (owner-supplied tracked link, a Hiroshima search; 30 Nov 2026), as the Ueno and Narita guides
BAGS_P = '<p data-ps-placement="%s" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">&#129523; %s <a href="https://radicalstorage.tpo.lu/8qZibGHV" target="_blank" rel="nofollow noopener sponsored" style="color:#00C9A7;text-decoration:underline;">Store your bags in Hiroshima</a> (partner link) %s</p>'
BAGS_MIYAJIMA = BAGS_P % ("miyajima-luggage", "Going over to the island with big bags?", "before you set off, and see Miyajima hands-free.")


def esc(s):
    return html.escape(s, quote=False)


def ext(k, label):
    """an inline link to an official page (opens in a new tab)"""
    return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (SRC[k][0], label)


FAQ = [
    ("How do I get from Hiroshima to Miyajima?",
     "The quickest way is the JR Sanyo Line from Hiroshima Station, platform 1, on a train towards Iwakuni, to Miyajimaguchi: about 28 to 30 minutes. "
     "Walk about 5 minutes to the pier, then take a ferry for about 10 minutes. You can also take Hiroden tram line 2 to Hiroden-miyajima-guchi (66 minutes) "
     "or the high-speed boat from Hiroshima Port (about 30 minutes)."),
    ("Which Miyajima ferry should I take, JR or Matsudai?",
     "Both take about 10 minutes and cost 200 yen one way for an adult. The JR ferry runs later (last from Miyajima 22:14, against 20:15), "
     "takes the Japan Rail Pass and JR West passes, and its sailings from Miyajimaguchi between 9:10 and 16:10 take the Great Torii route. "
     "The Matsudai ferry takes contactless credit cards and Hiroden's 1 Day Streetcar and Ferry Pass."),
    ("Is the Miyajima ferry covered by the Japan Rail Pass?",
     "The JR ferry is: JR West Miyajima Ferry says you can use the Japan Rail Pass and JR West rail passes. The Matsudai ferry is not "
     "(JR West: \"Only JR West Miyajima Ferry is valid\"). With a pass you still pay the 100-yen visitor tax when you board."),
    ("How much is the Miyajima visitor tax?",
     "100 yen per person per visit, paid with the ferry fare on the way to the island, not on the way back. Preschool children, school trips and "
     "holders of a disability certificate are exempt. Hatsukaichi City also offers a one-year payment of 500 yen."),
    ("When can I walk to the floating torii?",
     "Only around low tide. The Miyajima Tourist Association's Tide Info page shows a \"Walk to Torii Gate\" window for each date: on 30 November 2026 it was "
     "5:30 to 9:15. The torii looks as if it floats at high tide (12:00 to 16:45 that day). Check the page for your own date."),
    ("What time is the last ferry from Miyajima?",
     "22:14 on the JR ferry and 20:15 on the Matsudai ferry, on their regular timetables checked on 30 November 2026. New Year has its own timetables. "
     "The last high-speed boat to Hiroshima Port leaves Miyajima at 17:00."),
    ("Can I feed the deer on Miyajima?",
     "No. Hiroshima Prefecture says feeding the deer is prohibited: they are wild animals, and food and rubbish from people harm them. "
     "Keep food, paper and rubbish away from them."),
    ("Are there ATMs on Miyajima?",
     "We could not confirm where the cash machines are on the island or at Miyajimaguchi, so bring cash from Hiroshima, and ask at the tourist information "
     "office beside Miyajima pier. Both ferries take transit IC cards, the Matsudai ferry also takes contactless credit cards, and the shrine's Treasure Hall "
     "does not take credit cards."),
    ("How long should I spend on Miyajima?",
     "The Miyajima Tourist Association says most visitors see the island in 2 to 3 hours. Add time if you want the ropeway (last ride down 16:30) "
     "or to walk out to the torii at low tide."),
    ("Is Itsukushima Shrine open in December?",
     "Yes, every day from 6:30 to 17:00 in December (from the shrine's own page). Admission is 300 yen for adults. "
     "Works on the East Corridor run to December 2026 and on the five-storey pagoda to 20 November 2027."),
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
    "about": {"@type": "TouristDestination", "name": "Miyajima (Itsukushima)"},
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Hiroshima to Miyajima", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: the fastest way, time and cost"),
    ("getting-there", "From Hiroshima to Miyajima: train, tram or boat"),
    ("ferries", "The two ferries compared"),
    ("visitor-tax", "The Miyajima visitor tax"),
    ("torii", "Seeing the floating torii, and walking out to it"),
    ("island", "On the island: shrine, ropeway, deer, cash and help"),
    ("connected", "Getting online"),
    ("back", "Getting back: last ferries, trams and boats"),
    ("save-offline", "The Miyajima Pocket Guide"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "getting-there": "From Hiroshima", "ferries": "Ferries", "visitor-tax": "Visitor tax", "torii": "Floating torii",
    "island": "On the island", "connected": "Get online", "back": "Getting back", "save-offline": "Pocket Guide", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Fastest way, time, cost"),
    ("getting-there", "&#128646;", "From Hiroshima", "Train, tram or boat"),
    ("ferries", "&#9972;&#65039;", "The two ferries", "JR or Matsudai?"),
    ("visitor-tax", "&#128180;", "Visitor tax", "100 yen a visit"),
    ("torii", "&#9961;&#65039;", "Floating torii", "Walk out at low tide"),
    ("island", "&#129420;", "On the island", "Shrine, ropeway, deer"),
    ("back", "&#127769;", "Getting back", "Last ferry 22:14"),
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
<h2>Quick answer: Hiroshima to Miyajima</h2>
<ul>
<li><strong>Fastest:</strong> the JR Sanyo Line from Hiroshima Station, <strong>platform 1</strong>, on a train towards Iwakuni, to <strong>Miyajimaguchi</strong>: about 28 to 30 minutes. Walk about 5 minutes to the pier, then take a ferry: about 10 minutes.</li>
<li><strong>Ferry fare:</strong> 200 yen one way for an adult, 100 yen for a child, on either ferry (__JFFARE__, __MKFARE__, checked 30 Nov 2026).</li>
<li><strong>Plus the Miyajima visitor tax:</strong> 100 yen per person, paid with the ferry fare on the way over only (__TAX__).</li>
<li><strong>Japan Rail Pass or a JR West pass?</strong> It covers the JR ferry, not the Matsudai ferry. You still pay the visitor tax.</li>
<li><strong>Train fare:</strong> we did not find it on JR West&rsquo;s English pages. Check the fare chart by the ticket machines at Hiroshima Station.</li>
<li><strong>Last ferries back:</strong> JR ferry 22:14, Matsudai ferry 20:15 (regular timetables).</li>
<li><strong>Floating torii:</strong> you can walk out to it only around low tide. The __TIDE__ gives the time window for each date.</li>
</ul>
</div>""".replace("__JFFARE__", ext("jffare", "JR ferry fares")).replace("__MKFARE__", ext("mkprice", "Matsudai fares")).replace(
    "__TAX__", ext("taxcity", "Hatsukaichi City")).replace("__TIDE__", ext("mtatide", "Tourist Association&rsquo;s tide page"))

GETTING = """<h2 id="getting-there">From Hiroshima to Miyajima: train, tram or boat</h2>
<p>Miyajima is an island, so every route ends on a boat. Most people take the JR train to Miyajimaguchi and a 10-minute ferry from there.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Route</th><th>Time</th><th>Fare (checked 30 Nov 2026)</th><th>Good to know</th></tr></thead>
<tbody>
<tr><td><strong>JR train + ferry</strong></td><td>About 28 to 30 min on the train, about 5 min on foot, about 10 min on the ferry</td><td>Train: check at the station. Ferry: 200 yen, plus 100 yen visitor tax</td><td>Platform 1 at Hiroshima Station. The quickest way</td></tr>
<tr><td><strong>Tram line 2 + ferry</strong></td><td>66 min on the tram, then about 10 min on the ferry</td><td>Tram: 240 yen (child 120 yen), flat fare. Ferry and tax as above</td><td>Slow but simple; stops by the Matsudai ferry terminal</td></tr>
<tr><td><strong>High-speed boat from Hiroshima Port</strong></td><td>About 30 min</td><td>2,500 yen one way (child 1,250 yen), plus 100 yen visitor tax</td><td>Book by email or phone. Fewer sailings in winter</td></tr>
<tr><td><strong>Boat from Peace Park</strong></td><td>Check the operator</td><td>Check the operator</td><td>We could not read the operator&rsquo;s own timetable</td></tr>
</tbody></table></div>

<h3>By JR train: platform 1 to Miyajimaguchi</h3>
<ol>
<li>At Hiroshima Station, go to <strong>Sanyo Line platform 1</strong>: &ldquo;The route for Miyajimaguchi is Sanyo Line Platform 1&rdquo; (__DIVE__, the city and prefecture&rsquo;s tourism site).</li>
<li>Take a train <strong>towards Iwakuni</strong> on the JR Sanyo Main Line and get off at <strong>Miyajimaguchi</strong>. JR West Miyajima Ferry gives about 28 minutes; Itsukushima Shrine, JNTO and Dive! Hiroshima say about 30.</li>
<li>Leave through the ticket gates and walk through the underpass to the <strong>Miyajimaguchi Passenger Terminal</strong> for the JR ferry, about 5 minutes on foot: a lift down to the basement, a wide underpass, then stairs or a lift up to the pier. The Matsudai ferry terminal is about 6 minutes on foot from the station.</li>
<li>Buy a ferry ticket at the counter or ticket machine, or go straight to the gate with a transit IC card (the fare and the visitor tax are taken together).</li>
</ol>
<p><strong>Step-free:</strong> JR West Miyajima Ferry describes a __BF__ from JR Miyajimaguchi Station to its pier.</p>
<p><strong>Train fare and first and last trains:</strong> these were not on JR West&rsquo;s English pages, and its station pages could not be read. Check the fare chart and the timetable at the station, or ask station staff.</p>

<h3>By tram: Hiroden line 2</h3>
<ul>
<li><strong>The route:</strong> line 2 runs from Hiroshima Station via Kamiya-cho to <strong>Hiroden-miyajima-guchi</strong>, about every 10 minutes; Hiroden gives 66 minutes, Dive! Hiroshima about 70. From Hiroshima Station, the first tram towards Miyajima-guchi leaves at 6:44 and the last at 22:31 (__HDSCHED__).</li>
<li><strong>Fare:</strong> a flat 240 yen for adults and 120 yen for children, for example from Genbaku Dome-mae by the Peace Park (__HDFARE__). Tickets are not sold: pay as you get off. IC cards work: Kitaca, PASMO, Suica, manaca, TOICA, ICOCA, HAYAKAKEN, nimoca and SUGOCA.</li>
<li><strong>To the ferry:</strong> from the tram stop, cross one pedestrian crossing to the Matsudai ferry terminal, about 1 minute, with no stairs or steps (Matsudai Kisen).</li>
<li><strong>1 Day Streetcar and Ferry Pass:</strong> 1,000 yen (child 550 yen), including the visitor tax: all tram lines plus the Matsudai ferry to Miyajima. It is <strong>not valid on the JR ferry</strong> or JR trains. Sold at Hiroshima Station&rsquo;s transportation information center, on the trams and at major hotels (__HD1DAY__). A tram-only 1 Day Streetcar Pass costs 700 yen (child 350 yen).</li>
</ul>

<h3>By high-speed boat from Hiroshima Port</h3>
<ul>
<li><strong>The route:</strong> Setonaikai Kisen&rsquo;s Seto Inland Sea Line runs Hiroshima Port, the Prince Hotel pier (Grand Prince Hotel Hiroshima), Miyajima port: about 30 minutes from Hiroshima Port.</li>
<li><strong>From Hiroshima Port:</strong> 9:25, 10:25, 11:25, 14:25, 15:25 and 16:25, plus 8:25 and 12:25 on Saturdays, Sundays and holidays from March to November only (not December to February). Prince Hotel pier departures are 5 to 6 minutes later.</li>
<li><strong>Fares from 1 September 2026:</strong> 2,500 yen one way (child 1,250 yen), with the 100-yen visitor tax charged separately. A round trip, valid for 2 days, costs 4,900 yen (child 2,500 yen) and includes the tax (__SKBOAT__).</li>
<li><strong>Booking:</strong> book by email or phone (reservations 082-254-1701); without a booking you board only if seats are left. Bookings close at 17:00 the day before. Check-in opens 30 minutes before departure and closes 5 minutes before, and it is some way from the ticket counter to the boat.</li>
<li><strong>New Year:</strong> extra sailings on 1 to 3 January 2027, first come first served.</li>
</ul>

<h3>By boat from Peace Park</h3>
<p>A boat also runs from Peace Park straight to Miyajima (Aqua Net Hiroshima&rsquo;s World Heritage Sea Route). We could not read the operator&rsquo;s own timetable, and the Miyajima Tourist Association warns that some sailings cannot run on some days because of the tides. <strong>Check with the operator</strong> (tel. 082-240-5955, from the __MTAPRICE__) before you plan around it.</p>
""" + sources(["jfaccess", "diveacc", "shaccess", "jnto", "mkaccess", "jfbf", "hdsched", "hdfare", "hdhow", "hd1day", "skboat", "mtaprice"], "Times change, so check the operator.")
GETTING = (GETTING.replace("__DIVE__", ext("diveacc", "Dive! Hiroshima")).replace("__BF__", ext("jfbf", "barrier-free route"))
           .replace("__HDSCHED__", ext("hdsched", "Hiroden timetable")).replace("__HDFARE__", ext("hdfare", "Hiroden fares"))
           .replace("__HD1DAY__", ext("hd1day", "Hiroden")).replace("__SKBOAT__", ext("skboat", "Setonaikai Kisen, Japanese"))
           .replace("__MTAPRICE__", ext("mtaprice", "Tourist Association&rsquo;s price list")))

FERRIES = """<h2 id="ferries">The two ferries compared: JR or Matsudai?</h2>
<p>Two companies sail from Miyajimaguchi to Miyajima: <strong>JR West Miyajima Ferry</strong> (the JR ferry) and <strong>Miyajima Matsudai Kisen</strong> (the Matsudai ferry). Both take about 10 minutes and charge the same. The main differences are the last sailing, rail passes and the Great Torii route.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th></th><th>JR ferry</th><th>Matsudai ferry</th></tr></thead>
<tbody>
<tr><td><strong>Crossing</strong></td><td>About 10 min</td><td>About 10 min</td></tr>
<tr><td><strong>One way, adult / child</strong></td><td>200 / 100 yen</td><td>200 / 100 yen (round trip 400 / 200 yen)</td></tr>
<tr><td><strong>Child fare</strong></td><td>Ages 6 to 12. Up to two preschool children free with one paying passenger; under 12 months free</td><td>Primary school pupils. One preschool child free per paying person; 0-year-olds free</td></tr>
<tr><td><strong>Japan Rail Pass, JR West passes</strong></td><td>Yes</td><td>No (JR West: only the JR ferry is valid)</td></tr>
<tr><td><strong>Hiroden 1 Day Streetcar and Ferry Pass</strong></td><td>No</td><td>Yes</td></tr>
<tr><td><strong>Pay with</strong></td><td>Counter or ticket machine; 10 transit IC cards (top up before you board)</td><td>Cash (yen), transit IC card, contactless credit card</td></tr>
<tr><td><strong>First from Miyajimaguchi</strong></td><td>6:25</td><td>7:15</td></tr>
<tr><td><strong>Last from Miyajimaguchi</strong></td><td>22:42</td><td>20:35</td></tr>
<tr><td><strong>First from Miyajima</strong></td><td>5:45</td><td>7:00</td></tr>
<tr><td><strong>Last from Miyajima</strong></td><td>22:14</td><td>20:15</td></tr>
<tr><td><strong>Daytime</strong></td><td>Every 15 min from 8:10 to 18:25 (from Miyajimaguchi)</td><td>Every 15 min for most of the day</td></tr>
<tr><td><strong>Great Torii route</strong></td><td>Yes: sailings from Miyajimaguchi between 9:10 and 16:10</td><td>Not mentioned</td></tr>
</tbody></table></div>
<p class="ps-note">Regular timetables and fares from the two operators&rsquo; own sites (JR Miyajima Ferry and Miyajima Matsudai Kisen), checked 30 November 2026. JR&rsquo;s English fare page still shows an older picture with 180 and 90 yen; its Japanese fare page and the Tourist Association&rsquo;s July 2026 list both say 200 and 100 yen.</p>

<h3>Busy days and New Year</h3>
<ul>
<li><strong>Busy days:</strong> both ferries switch to a busy-day timetable, about every 10 minutes in the middle of the day (JR: 9:10 to 16:40 from Miyajimaguchi). The first and last sailings stay the same. JR&rsquo;s timetable page has a calendar showing which timetable runs on which day.</li>
<li><strong>New Year:</strong> 31 December, 1 January and 2 to 3 January have their own timetables. On 31 December the JR ferry runs every 15 minutes until 23:55, and on 1 January it runs through the night (__JFNY__). The Matsudai ferry has its own 1 January and 2 to 3 January timetables, with boats from about 22:45 on 31 December through the night.</li>
<li><strong>Pets</strong> travel on deck only, on a leash or in a cage, on both ferries.</li>
</ul>

<h3>The JR ferry&rsquo;s Great Torii route</h3>
<p>JR ferries leaving Miyajimaguchi between 9:10 and 16:10 (shown in blue in the timetable) take the Great Torii route; the travel time is the same. It runs only towards Miyajima. JR&rsquo;s tip: &ldquo;Enjoy the breathtaking view on the right side when facing the forward direction.&rdquo; When high tides affect them, these sailings take a different route. JR&rsquo;s notice for December 2026 gives these times, approximately: on 24 December a different route from about 10:55 to 11:10; on 25 December about 9:40 to 11:55; on 26 December about 10:25 to 12:40; on 27 December about 11:10 to 13:25. JR adds that the plan may change if a low-pressure system pushes the tide higher than forecast (__JFHOME__, Japanese).</p>

<h3>Ferry and ropeway in one ticket (Matsudai)</h3>
<p>Matsudai Kisen sells a combined ticket: its ferry both ways (with the 100-yen visitor tax) plus the Miyajima Ropeway both ways, 2,100 yen for adults (Matsudai says &ldquo;Save 400 yen&rdquo;) and 1,100 yen for children. It is sold only at the Matsudai counter at Miyajima-guchi, 8:30 to 15:00, is valid for 2 days including the day you buy it, is not sold on the island, and is not sold on 31 December and 1 January (__MKTICKET__). Matsudai also does not sell it while the ropeway is closed for inspection, which this winter is 18 January to 1 March 2027 (Matsudai Kisen and Miyajima Ropeway, checked 5 December 2026).</p>
""" + sources(["jftt", "jfpeak", "jfny", "jffare", "jfic", "jfroute", "jfhome", "mksched", "mkprice", "mkticket", "jrwpass", "hd1day"], "Timetables change, so check the operator.")
FERRIES = (FERRIES.replace("__JFTT__", ext("jftt", "JR timetable")).replace("__JFFARE__", ext("jffare", "JR fares, Japanese"))
           .replace("__MKSCHED__", ext("mksched", "Matsudai timetable")).replace("__MKPRICE__", ext("mkprice", "Matsudai fares"))
           .replace("__JFNY__", ext("jfny", "JR New Year timetable")).replace("__JFHOME__", ext("jfhome", "JR notice"))
           .replace("__MKTICKET__", ext("mkticket", "Matsudai Kisen")))

TAX = """<h2 id="visitor-tax">The Miyajima visitor tax</h2>
<p>Since 1 October 2023, Hatsukaichi City has charged a <strong>Miyajima Visitor Tax</strong> to people who visit the island by boat (__TAXCITY__, checked 30 November 2026).</p>
<ul>
<li><strong>How much:</strong> 100 yen per person per visit, or 500 yen per person for one year, paid in one go.</li>
<li><strong>How you pay:</strong> to the ferry company, together with the fare, when you board towards Miyajima. Ticket machines and counters add it to your ticket. At the automatic gates of both the JR ferry and the Matsudai ferry, a transit IC card pays the fare and the tax together.</li>
<li><strong>Only on the way in:</strong> the tax applies from Miyajimaguchi to Miyajima. The Tourist Association&rsquo;s English list says &ldquo;No tax for return&rdquo;.</li>
<li><strong>With a rail pass:</strong> the Japan Rail Pass or a JR West pass covers the JR ferry fare, but JR West says the 100-yen tax &ldquo;must be paid upon boarding&rdquo;.</li>
<li><strong>Package tickets and vouchers:</strong> show them at the ferry counter and pay the tax separately, but some already include it, so check when you buy. Hiroden&rsquo;s 1 Day Streetcar and Ferry Pass, the high-speed boat&rsquo;s round trip from Hiroshima Port and Matsudai&rsquo;s ferry-and-ropeway ticket all include it.</li>
<li><strong>Who does not pay:</strong> preschool children; pupils on school trips or other school activities, with their teachers (with a school certificate; not universities); and holders of a Japanese disability certificate, who show it. Residents of Miyajima and people who commute there are not liable.</li>
<li><strong>The one-year payment (500 yen):</strong> apply before your first visit, by the 10th of the month before, at Hatsukaichi City Hall&rsquo;s tax section or its Miyajima or Ono branch, with photo ID; or through the city&rsquo;s LINE account with My Number Card authentication (__TAXYEAR__, Japanese).</li>
<li><strong>What it pays for:</strong> visitor facilities (tourist information, toilets, the Mt. Misen paths and observation deck), care of the cultural properties, ecotourism and water servers.</li>
</ul>
""" + sources(["taxcity", "taxvisit", "taxyear", "mtaprice", "jrwpass", "jfaccess", "mkprice"])
TAX = TAX.replace("__TAXCITY__", ext("taxcity", "Hatsukaichi City, Japanese")).replace("__TAXYEAR__", ext("taxyear", "Hatsukaichi City"))

TORII = """<h2 id="torii">Seeing the floating torii, and walking out to it</h2>
<figure style="margin:20px 0 24px;text-align:center;"><img src="/images/miyajima-great-torii-1600.jpg" alt="The Great Torii of Itsukushima Shrine standing in the sea at high tide, with the mainland behind" width="1600" height="1067" style="width:100%;height:auto;border-radius:12px;" loading="lazy"><figcaption style="font-size:0.82rem;color:#777;margin-top:8px;">The Great Torii at high tide. @@CREDIT@@</figcaption></figure>
<p>The Great Torii (O-torii) of Itsukushima Shrine stands in the sea about 16.8 metres tall, held up by its own weight, about 212.7 metres from the shrine&rsquo;s main worship hall. The current gate, the ninth, dates from 1875 (Miyajima Tourist Association). Its repairs were completed in December 2022, says the shrine, so ignore older pages that still call it under restoration.</p>
<p><strong>Floating or walkable depends on the tide.</strong> The Miyajima Tourist Association&rsquo;s <strong>Tide Info</strong> page gives, for any date you pick:</p>
<ul>
<li><strong>&ldquo;Walk to Torii Gate&rdquo;:</strong> &ldquo;You can walk right down to the Great Torii Gate during the time indicated above.&rdquo;</li>
<li><strong>&ldquo;Watch Floating Shrine&rdquo;:</strong> when &ldquo;the shrine looks as if floating on the sea&rdquo;.</li>
<li>The hourly tide levels, and the high and low tides.</li>
</ul>
<p>For example, on 30 November 2026 the walk window was 5:30 to 9:15, and the shrine looked as if it floated from 0:00 to 2:00 and from 12:00 to 16:45 (low tide 7:27, high tide 14:13). The times change every day, so check the tide windows for your own date on the Tourist Association&rsquo;s Tide Info page before you go.</p>
<ul>
<li><strong>After dark:</strong> the Great Torii, the shrine buildings, the five-storey pagoda and the Tahoto are lit up every evening from 30 minutes after sunset until 11 pm; the Tourist Association says it is cancelled once or twice a year for rituals or events.</li>
<li><strong>From the ferry:</strong> take a JR ferry between 9:10 and 16:10 for the Great Torii route, and stand on the right side, facing forward.</li>
</ul>
""" + sources(["mtatide", "mtatorii", "shworks", "mtafaq", "jfroute"], "Tide windows change every day.")
TORII = TORII.replace("@@CREDIT@@", HERO_CREDIT.replace(' style="color:inherit;"', ""))

ISLAND = """<h2 id="island">On the island: shrine, ropeway, deer, cash and help</h2>

<h3>The tourist information office</h3>
<ul>
<li><strong>Miyajima Tourist Information Office:</strong> beside Miyajima pier (1162-18 Miyajima-cho). Dive! Hiroshima gives 9:00 to 18:00, English always, and free Wi-Fi; tel. <a href="tel:+81829442011">0829-44-2011</a>. Its wheelchair loan runs 9:00 to 17:30, so check the closing time before you rely on it.</li>
<li><strong>Ropeway Information Center:</strong> in front of Miyajima pier, with ropeway tickets, island information, souvenirs and English-speaking staff, 9:00 to 12:00 and 13:00 to 17:30.</li>
</ul>

<h3>Itsukushima Shrine</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Dates</th><th>Open</th></tr></thead>
<tbody>
<tr><td>1 January</td><td>0:00 to 18:30</td></tr>
<tr><td>2 to 3 January</td><td>6:30 to 18:30</td></tr>
<tr><td>4 January to the end of February</td><td>6:30 to 17:30</td></tr>
<tr><td>1 March to 14 October</td><td>6:30 to 18:00</td></tr>
<tr><td>15 October to 30 November</td><td>6:30 to 17:30</td></tr>
<tr><td>1 to 31 December</td><td>6:30 to 17:00</td></tr>
</tbody></table></div>
<ul>
<li><strong>Admission</strong> (__SHADM__, checked 30 Nov 2026): 300 yen adults, 200 yen high school students, 100 yen elementary and junior high school students. A shrine and Treasure Hall ticket costs 500, 300 and 150 yen, sold only at the shrine entrance. The Treasure Hall is open 8:00 to 17:00 and does not take credit cards. Hokoku Shrine (Senjokaku): 100 yen, 8:30 to 16:30.</li>
<li><strong>Works:</strong> the shrine lists structural work on the East Corridor (April 2024 to December 2026) and repairs to the five-storey pagoda (January 2025 to 20 November 2027).</li>
<li><strong>Shoes:</strong> the corridors have small gaps between the floorboards: &ldquo;High heels may get stuck in the spaces.&rdquo;</li>
<li><strong>Disability certificate:</strong> show it at the entrance. The Tourist Association says the shrine is barrier-free.</li>
<li>Shrine office: tel. <a href="tel:+81829442020">0829-44-2020</a> (9:00 to 16:00).</li>
</ul>

<h3>The Miyajima Ropeway (up Mt. Misen)</h3>
<ul>
<li><strong>Hours:</strong> up 9:00 to 16:00, down 9:20 to 16:30; the last ride down leaves at 16:30. It stops in bad weather (strong winds, thunderstorms) and for maintenance twice a year. This winter the whole line is closed for inspection from 18 January to 1 March 2027 (Miyajima Ropeway, checked 5 December 2026).</li>
<li><strong>Fares</strong> (__ROPEFARE__, checked 30 Nov 2026): adults (12 and over) 2,000 yen round trip, 1,100 yen one way; children (6 to 12) 1,000 and 550 yen; seniors 65 and over, with ID, 1,800 and 1,000 yen. One preschool child per adult rides free.</li>
<li><strong>Booking days:</strong> on some peak days you must book online in advance; the ropeway&rsquo;s top page lists them for the next three months. None were listed for December 2026 or January 2027 when we checked.</li>
<li><strong>Paying:</strong> at Momijidani Station (the bottom station) by credit card, transit IC card or PayPay. &ldquo;Cashless payments are not accepted at Shishiiwa Station.&rdquo;</li>
<li><strong>Two lines:</strong> the Momijidani Line, small gondolas about every minute (about 10 minutes), then the Shishiiwa Line, every 15 minutes or less (about 4 minutes). From Shishiiwa Station to the top of Mt. Misen is about 30 minutes on foot (Matsudai Kisen).</li>
<li><strong>Not on board:</strong> pets (service dogs are allowed), and strollers or wheelchairs, which you can leave at the Momijidani Station office.</li>
<li><strong>Free shuttle bus:</strong> from the Momijidani Park entrance to Momijidani Station, about every 20 minutes from 9:50; the last bus is at 15:45, and none run towards the station from 12:10 to 13:10.</li>
</ul>

<h3>The deer: do not feed them</h3>
<p>Hiroshima Prefecture says the deer of Miyajima are wild animals and that <strong>feeding them is prohibited</strong>. Deer that crowd into the town have hurt visitors, and they fall ill from eating things they should not. So do not feed them, and keep food, paper and rubbish away from them.</p>

<h3>Cash and ATMs</h3>
<ul>
<li><strong>Not confirmed:</strong> we could not find where the cash machines are on Miyajima or at Miyajimaguchi on the official pages. Bring the cash you need from Hiroshima, and ask at the tourist information office beside the pier if you run short.</li>
<li><strong>Cards that work at Japan Post Bank ATMs:</strong> Visa, PLUS, Mastercard, Maestro, Cirrus, JCB, China UnionPay and Discover. Japan Post Bank says some foreign cards pay a fee of 220 yen per withdrawal, and one withdrawal is limited to 50,000 yen.</li>
<li><strong>Without cash:</strong> both ferries take transit IC cards; the Matsudai ferry also takes contactless credit cards; the ropeway takes cards, IC cards and PayPay at Momijidani Station. The shrine&rsquo;s Treasure Hall does not take credit cards.</li>
</ul>

<h3>Lockers, toilets, nursing rooms and wheelchairs</h3>
<ul>
<li><strong>Coin lockers:</strong> Dive! Hiroshima lists coin lockers at Miyajimaguchi (the station and ferry terminal) and in the Miyajima passenger terminal, but no sizes or prices. Follow the signs, or ask at the ferry ticket office or the tourist information office.</li>
<li><strong>Nursing rooms:</strong> four on the island: the Miyajima ferry terminal, the TOTO Miyajima omotenashi toilet, the Miyajima Aquarium and Itsukushima Shrine. The Tourist Association warns they get very crowded.</li>
<li><strong>Toilets:</strong> barrier-free toilets are marked on the Tourist Association&rsquo;s &ldquo;Miyajima anshin guide map&rdquo;. For anything else, ask at the tourist information office.</li>
<li><strong>Wheelchairs:</strong> free loan at the Miyajima tourist information office, 9:00 to 17:30, about 15 chairs, same day only, no booking.</li>
<li><strong>Dogs</strong> are allowed on the island; on both ferries they stay on deck, not in the cabin.</li>
</ul>
__BAGS__

<h3>How long to stay</h3>
<p>&ldquo;Most visitors see Miyajima in 2 to 3 hours,&rdquo; says the Tourist Association. Add time for the ropeway (last ride down at 16:30) or to walk out to the torii at low tide. The Omotesando shopping street and the roads around the shrine are closed to vehicles from 10:00 to 17:30. Other hours: Daishoin 8:00 to 17:00; Daiganji 8:30 to 17:00; Miyajima Aquarium 9:00 to 17:00 (last entry 16:00); the History and Folklore Museum 9:00 to 17:00, closed on Mondays.</p>
""" + sources(["divetic", "rope", "shadm", "shroute", "shworks", "ropefare", "ropeaccess", "deer", "jpbank", "divelock", "mtafaq", "mtamap", "mtaprice", "mkticket"], "Hours change, so check before you go.")
ISLAND = ISLAND.replace("__BAGS__", BAGS_MIYAJIMA)
ISLAND = ISLAND.replace("__SHADM__", ext("shadm", "Itsukushima Shrine")).replace("__ROPEFARE__", ext("ropefare", "Miyajima Ropeway"))

CONNECTED = """<h2 id="connected">Getting online</h2>
<p>You will want a connection for maps, the ferry timetables and the tide page.</p>
<ul>
<li><strong>Free Wi-Fi:</strong> at the Miyajima Tourist Information Office beside the pier (Dive! Hiroshima).</li>
<li><strong>eSIM:</strong> set it up on your phone before the trip and switch it on when you need it. It needs an eSIM-ready, unlocked phone.</li>
</ul>
"""

BACK = """<h2 id="back">Getting back: last ferries, trams and boats</h2>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Last departure</th><th>From</th><th>Time</th></tr></thead>
<tbody>
<tr><td><strong>High-speed boat</strong> to Hiroshima Port</td><td>Miyajima port</td><td>17:00 (via the Prince Hotel pier, at Hiroshima Port 17:29)</td></tr>
<tr><td><strong>Matsudai ferry</strong> to Miyajima-guchi</td><td>Miyajima</td><td>20:15</td></tr>
<tr><td><strong>Tram line 2</strong> to Hiroshima Station</td><td>Hiroden-miyajima-guchi</td><td>21:55 (to Hiroden-nishi-hiroshima: 22:30)</td></tr>
<tr><td><strong>JR ferry</strong> to Miyajimaguchi</td><td>Miyajima</td><td>22:14</td></tr>
<tr><td><strong>JR train</strong> to Hiroshima</td><td>Miyajimaguchi</td><td>Not confirmed: check the timetable at Miyajimaguchi Station, or ask station staff</td></tr>
</tbody></table></div>
<ul>
<li><strong>No visitor tax on the way back.</strong> You pay it only on the way to the island.</li>
<li><strong>Japan Rail Pass:</strong> it covers the JR ferry back, not the Matsudai ferry.</li>
<li><strong>The high-speed boat back</strong> leaves Miyajima at 10:00, 11:00, 13:55, 15:00, 16:00 and 17:00, plus 9:00 and 11:55 on Saturdays, Sundays and holidays from March to November. Its round-trip ticket is valid for 2 days.</li>
<li><strong>Busy days</strong> keep the same last sailings; <strong>New Year</strong> has its own timetables (see the two ferries above).</li>
<li><strong>Going on by Shinkansen?</strong> Our <a href="/blog/osaka-station-guide">Shin-Osaka and Osaka Station guide</a> and <a href="/blog/kyoto-station-guide">Kyoto Station guide</a> cover the next stops.</li>
</ul>
""" + sources(["jftt", "mksched", "hdsched", "skboat", "mtaprice", "jfaccess"], "Times change, so check the operator.")

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Miyajima Pocket Guide: no app, works offline</h3>
<p>The two ferries side by side, the last boats back, the visitor tax, the tide link, the deer rules and Japanese phrases for the pier, on one page that works with no signal. Add the Miyajima Pocket Guide to your home screen first. Then open it from the icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/miyajima-pocket?src=art_miyajima" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Open the Miyajima Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>"""

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 30 November 2026 against the two ferry operators, JR West, Hiroden, Setonaikai Kisen, Hatsukaichi City, the Miyajima Tourist Association, Itsukushima Shrine, the Miyajima Ropeway, Hiroshima Prefecture, Dive! Hiroshima, Japan Post Bank and JNTO. Where an official page did not tell us something (the JR train fare and the first and last trains, the Peace Park boat&rsquo;s timetable, where the ATMs are, locker sizes and prices) we say so instead of guessing. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>30 Nov 2026:</strong> first version: the routes from Hiroshima, the two ferries, the visitor tax, the floating torii and the tide page, the shrine, the ropeway, help on the island and the last boats back.</li>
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
    + _card("Japan Travel and Packing Guide 2026", "What to pack, rail passes, etiquette and a budget breakdown for a first trip to Japan.", "/blog/japan-travel-packing-guide", "Destination Guide")
    + _card("Shin-Osaka and Osaka Station Guide 2026", "Going on by Shinkansen? Shin-Osaka and Osaka/Umeda, platforms, lockers and the trains to Kyoto and the airport.", "/blog/osaka-station-guide", "Station Guide")
    + _card("Japan 7-Day Itinerary on a Budget", "A week in Tokyo and Kyoto with the costs, the trains and what to book ahead.", "/blog/japan-7-day-itinerary-budget", "Itinerary")
    + '    </div>\n</div>')

if not os.path.isfile(os.path.join(ROOT, "public", HERO.lstrip("/"))):
    die("hero photo not found: public" + HERO)
HERO_URL = HERO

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
<div id="psPocketBar" role="region" aria-label="Miyajima Pocket Guide">
<div class="t"><b>Get the Miyajima Pocket Guide</b><span>No app, no sign-up. Works offline at the pier.</span></div>
<a class="go" href="/miyajima-pocket?src=bar">Get it</a>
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

# ---- GetYourGuide box: tours and tickets for a search on Miyajima (partner D7IXONS, its own cmp so clicks can be told apart).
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

GYG_Q = "miyajima"
GYG_CMP = "ps-hiroshima-to-miyajima-gyg"
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-hiroshima-to-miyajima").replace("__HEAD__", "Tours and tickets for Miyajima")
           .replace("__BLURB__", "Popular tours and tickets for Miyajima, as listed by our partner. Check what is included, and the meeting point, before you book.")
           .replace("__MORE__", "See more tours and tickets for Miyajima")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", "Miyajima").replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (owner-approved list, 30 Nov 2026): our own words, no partner name,
#      outside the box so the row stays if the widget does not load.
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="gyg-hiroshima-to-miyajima-picks" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">Popular for Miyajima</strong> (partner link): %s</p>') % " &middot; ".join(
    '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
        html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-hiroshima-to-miyajima-%d" % (quote(q), GYG_PARTNER, n)), lab)
    for n, (lab, q) in enumerate([('Miyajima tours', 'miyajima tour'), ('Hiroshima and Miyajima day trips', 'hiroshima and miyajima day trip')], 1))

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
    '<p>Miyajima, the island of Itsukushima Shrine and its Great Torii standing in the sea, is the classic half-day trip from Hiroshima. '
    'Getting there is easy once you know the pattern: a train or tram to Miyajimaguchi, then a 10-minute ferry. This guide puts the official facts in one place: '
    'which platform, which ferry, what the 100-yen visitor tax is, when you can walk out to the torii, and when the last boats leave.</p>',
    toc_html,
    QUICK,
    GETTING,
    FERRIES,
    TAX,
    TORII,
    ISLAND,
    CONNECTED,
    airalo,
    GYG_BOX,
    GYG_PICKS_ROW,
    BACK,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Planning more of Japan?</strong> Our <a href="/blog/japan-travel-packing-guide">Japan travel and packing guide</a> covers what to pack, rail passes, etiquette and a budget breakdown. '
    'Heading on by Shinkansen? See our <a href="/blog/osaka-station-guide">Shin-Osaka and Osaka Station guide</a> and <a href="/blog/kyoto-station-guide">Kyoto Station guide</a>.\n</div>',
    "<!-- FIRST-HAND NOTES: add notes and photos from a Miyajima visit here -->",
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
if "Sources: " in BODY or len(_src_links) < 25:
    die("source notes not gathered (%d links)" % len(_src_links))
SOURCES = ('<h2 id="sources">Sources</h2>\n<p>Every fact on this page comes from the official sites below, '
           'checked on 30 November 2026. Timetables and tides change, so check the operator on the day.</p>\n'
           + '<details class="ps-srcbox"><summary>Show all %d official pages</summary>\n<ul class="ps-sources">\n' % len(_src_links)
           + "".join("<li>%s</li>\n" % a for a in _src_links) + "</ul></details>")
_faq = BODY.index('<h2 id="faq">')
BODY = BODY[:_faq] + SOURCES + "\n\n" + BODY[_faq:]
# hero button: a quiet way into the Pocket Guide from the top of the article (as w71)
HERO_CTA = ('        <div style="margin:48px 0 0;text-align:center;">'
            '<a href="/miyajima-pocket?src=hero" onclick="try{window.gtag&&gtag(\'event\',\'pocket_prompt\',{event_category:\'engagement\',action:\'open_hero\',page_path:location.pathname});}catch(e){}" '
            'style="display:inline-flex;align-items:center;gap:12px;background:#00C9A7;color:#0f0f23;text-align:left;padding:12px 14px 12px 20px;width:340px;max-width:100%;box-sizing:border-box;border-radius:12px;text-decoration:none;min-height:44px;box-shadow:0 6px 18px rgba(0,0,0,.28);line-height:1.2;">'
            '<span style="flex:1;min-width:0;text-align:left;">'
            '<span style="display:block;font-weight:700;font-size:0.8rem;opacity:0.8;">Save to your phone</span>'
            '<span style="display:block;font-weight:800;font-size:1.05rem;margin-top:2px;">Miyajima Pocket Guide</span>'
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # drawn scene (owner, 30 Nov 2026); the photo is in the torii section
    __import__("hero_scene").scene("torii"),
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
for _dom, _nm in (("p.sakuramobile.jp", "Sakura_Mobile"), ("japan-bullettrain.com", "Japan_Bullet_Train"), ("klook.tpo.lu", "Klook"),
                  ("radicalstorage.tpo.lu", "Radical_Storage")):
    if "'%s'" % _dom not in page:
        page = page.replace("'klook.tpx.li': 'Klook',", "'%s': '%s',\n        'klook.tpx.li': 'Klook'," % (_dom, _nm), 1)
    if "'%s'" % _dom not in page:
        die("could not add %s to the affiliate click map" % _dom)


for _bad in ("Sapporo", "sapporo-pocket", "Odori", "spr"):
    if re.search(r"\b%s\b" % _bad, re.sub(r"<script[^>]*>.*?</script>", "", page, flags=re.S)):
        die("leftover Sapporo text in the Miyajima article: %r" % _bad)

# every partner link on the page sends the referrer and is labelled sponsored (w72 checks this too)
for _a in re.findall(r'<a [^>]*href="https?://(?:www\.)?(?:getyourguide\.com|[a-z.]*airalo|[a-z.]*tpx\.li|[a-z.]*tpo\.lu)[^"]*"[^>]*>', page):
    _rel = re.search(r'rel="([^"]*)"', _a)
    if not _rel or not {"nofollow", "noopener", "sponsored"} <= set(_rel.group(1).split()) or "noreferrer" in _rel.group(1):
        die("partner link without rel=\"nofollow noopener sponsored\": %s" % _a[:160])
for _pid in ("gyg-hiroshima-to-miyajima", "gyg-hiroshima-to-miyajima-picks", "airalo-hiroshima-to-miyajima", "miyajima-luggage"):
    if page.count('data-ps-placement="%s"' % _pid) != 1:
        die("placement %s not on the page exactly once" % _pid)

# ---- Miyajima Pocket Guide: standalone page + service worker + manifest (works offline once visited)
POCKET_PATH = "/miyajima-pocket"
THEME = "#0e4f7a"   # sea blue, one colour per guide
GUIDE_ID = "miyajima"
AIRPORT_CODE = "MIYAJIMA"
GA_ID = "G-0C4Z7VVGPE"
AUTO_INSTALL_SHEET = True   # False = never auto-open the install sheet on first visit (the quiet strip stays)
SPONSOR = None              # one labelled slot under the Find tab. Example:
# SPONSOR = {"id": "acme", "brand": "Acme Hotels", "line": "Rooms near Terminal 2", "cta": "See offer", "url": "https://example.com/narita"}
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
    if(/^tel:/i.test(h)){ var d=h.replace(/^tel:/i,'').replace(/[^0-9+]/g,''); var nm={'119':'fire_ambulance','110':'police','+81829442011':'tourist_office','+81829440035':'jr_ferry_lost','+81829442020':'shrine','+81822405955':'peace_park_boat'}; pgTrack('pg_call',{dest:nm[d]||d,where:whereNow()}); return; }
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

# ---- Find tab: what you need at the pier, per side (T1 = Miyajimaguchi on the mainland, T2 = Miyajima on the island).
#      Where an official page did not tell us, the answer says what to do instead of guessing.
_ASK_TIO = "Ask at the tourist information office beside Miyajima pier."
_ASK_FERRY = "Ask at the ferry ticket office in the passenger terminal."
_DEER = ("Do not feed the deer: Hiroshima Prefecture says feeding is prohibited. They are wild animals; deer crowding into the town have hurt visitors, "
         "and they fall ill from eating things they should not. Keep food, paper and rubbish away from them.")
_CASH = ("Where the ATMs are on Miyajima and at Miyajimaguchi is not confirmed on the official pages, so bring cash from Hiroshima. "
         "Japan Post Bank ATMs take Visa, Mastercard, JCB, UnionPay, Discover, PLUS, Maestro and Cirrus cards (some pay a 220-yen fee). "
         "Without cash: both ferries take transit IC cards, the Matsudai ferry also takes contactless credit cards, and the ropeway takes cards at Momijidani Station. "
         "The shrine's Treasure Hall takes no credit cards. ")
_UNWELL = ("Emergency, free, 24 hours, anywhere in Japan: 119 for an ambulance or fire, 110 for the police (Help tab). "
           "Ferry staff or the tourist information office can help you call.")
FINDER_DATA = {
    "terms": [["T1", "Miyajimaguchi (mainland)"], ["T2", "Miyajima (island)"]],
    "items": [
        ["info", "Information office", {
            "T1": "We did not find a tourist information office at Miyajimaguchi on the official pages. " + _ASK_FERRY + " On the island, the tourist information office is beside the pier.",
            "T2": "Miyajima Tourist Information Office, beside Miyajima pier: 9:00 to 18:00 (Dive! Hiroshima), English always, free Wi-Fi, tel. 0829-44-2011. "
                  "Ropeway Information Center, in front of the pier: 9:00 to 12:00 and 13:00 to 17:30, English-speaking staff, ropeway tickets.",
        }],
        ["lockers", "Coin lockers", {
            "T1": "Coin lockers at Miyajimaguchi, at the station and the ferry terminal (Dive! Hiroshima). Sizes and prices were not given. Follow the signs, or " + _ASK_FERRY[0].lower() + _ASK_FERRY[1:],
            "T2": "Coin lockers in the Miyajima passenger terminal (Dive! Hiroshima). Sizes and prices were not given. " + _ASK_TIO,
        }],
        ["money", "Cash and ATMs", {"T1": _CASH + _ASK_FERRY, "T2": _CASH + _ASK_TIO}],
        ["toilet", "Toilets and nursing rooms", {
            "T1": "We did not find a map of the toilets at Miyajimaguchi on the official pages. " + _ASK_FERRY,
            "T2": "Nursing rooms: four on the island: the Miyajima ferry terminal, the TOTO Miyajima omotenashi toilet, the Miyajima Aquarium and Itsukushima Shrine. They get very crowded. "
                  "Barrier-free toilets are on the Tourist Association's Miyajima anshin guide map. " + _ASK_TIO,
        }],
        ["help", "Wheelchairs and step-free routes", {
            "T1": "JR West Miyajima Ferry has a barrier-free route from JR Miyajimaguchi Station to its pier (see its barrier-free page). From the tram stop, the Matsudai ferry terminal is across one pedestrian crossing, with no stairs or steps.",
            "T2": "Free wheelchair loan at the Miyajima tourist information office: 9:00 to 17:30, about 15 chairs, same day only, no booking. Itsukushima Shrine is barrier-free. "
                  "Wheelchairs and strollers cannot go on the ropeway: leave them at the Momijidani Station office.",
        }],
        ["deer", "The deer", {"T1": _DEER, "T2": _DEER}],
        ["wifi", "Wi-Fi", {
            "T1": "We did not find official Wi-Fi details at Miyajimaguchi. On the island, the tourist information office beside the pier has free Wi-Fi.",
            "T2": "Free Wi-Fi at the Miyajima Tourist Information Office, beside the pier (Dive! Hiroshima).",
        }],
        ["tickets", "Ferry tickets and the visitor tax", {"T1": "", "T2": ""}],
        ["unwell", "Feeling unwell", {"T1": _UNWELL, "T2": _UNWELL}],
    ],
}

POCKET_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Miyajima Pocket Guide | PackSmart</title>
<meta name="description" content="A simple Miyajima helper that works offline: the two ferries side by side, the visitor tax, the floating torii and the tide page, the shrine and ropeway, and the last ferries, trams and boats back to Hiroshima. By PackSmart.">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="__GUIDE_URL__">
<meta name="theme-color" content="#1a1a3e">
<link rel="manifest" href="/miyajima-pocket.webmanifest">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/images/miyajima-apple-touch-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Miyajima">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<script>__PG_BOOT__</script>
<style>__CSS__</style>
</head>
<body>
<header class="top">
<div><strong>Miyajima Pocket Guide</strong><span class="by">by PackSmart &middot; 30 Nov 2026</span></div>
<div class="status" id="status" role="status">Checking...</div>
</header>
<button type="button" class="inst-strip" id="instStrip" hidden><span class="ico" aria-hidden="true">&#128242;</span><span><b>Add this to your home screen</b><br>so it works with no internet</span><span class="go">How</span></button>
<div class="panels" id="panels">
<section class="panel" id="p-find" role="tabpanel" aria-labelledby="t-find">
<button type="button" class="conn slim" id="backBtn"><span class="ic" aria-hidden="true">&#127769;</span><span class="tx"><b>I&rsquo;m heading back</b><small>Last ferries, trams and boats</small></span><span class="go" aria-hidden="true">&rsaquo;</span></button>
<p class="seg-h">Which pier are you at?</p>
<div class="seg" id="seg"></div>
<p class="seg-h" style="margin-top:14px">What do you need? <span class="small">Tap one.</span></p>
<div class="pager" id="pager"><div class="track" id="track"><div class="tiles pane" id="tiles"></div><div class="tiles pane off" id="tiles2" aria-hidden="true"></div></div></div>
<p class="hint">Not sure? Ask at the tourist information office beside Miyajima pier.</p>
<p class="offer" id="toursOffer">Tours and tickets on Miyajima (partner link, needs internet): <a href="__GYG_POCKET__" target="_blank" rel="nofollow noopener sponsored">see what is on</a></p>
<div id="sponsor" hidden></div>
<noscript><p class="card">This guide needs JavaScript. Please turn it on, or ask at the tourist information office beside Miyajima pier.</p></noscript>
</section>
<section class="panel" id="p-ferry" role="tabpanel" aria-labelledby="t-ferry" hidden>
<div class="heroline"><span class="big2">10&nbsp;min</span><span><b>Miyajimaguchi to Miyajima, either ferry.</b><br>200 yen one way (child 100 yen), plus the 100-yen visitor tax on the way over.</span></div>
<div class="fx">
<div class="fcol jr"><h3>JR ferry</h3><dl>
<dt>From Miyajimaguchi</dt><dd>6:25 to 22:42</dd>
<dt>From Miyajima</dt><dd>5:45 to 22:14</dd>
<dt>Japan Rail Pass</dt><dd>Yes<small>JR West passes too</small></dd>
<dt>Pay with</dt><dd>Ticket or IC card</dd>
<dt>Great Torii route</dt><dd>9:10 to 16:10<small>from Miyajimaguchi</small></dd>
</dl></div>
<div class="fcol mk"><h3>Matsudai ferry</h3><dl>
<dt>From Miyajima-guchi</dt><dd>7:15 to 20:35</dd>
<dt>From Miyajima</dt><dd>7:00 to 20:15</dd>
<dt>Japan Rail Pass</dt><dd>No<small>Hiroden day pass: yes</small></dd>
<dt>Pay with</dt><dd>Cash, IC card, contactless card</dd>
<dt>Combined ticket</dt><dd>Ferry + ropeway<small>2,100 yen</small></dd>
</dl></div>
</div>
<p class="small" style="text-align:center;margin:0 0 6px">Regular timetables, checked 30 Nov 2026. Busy days add sailings; New Year has its own times.</p>
<div class="tiles" id="ferryTiles"></div>
<p class="hint">Tap one for the details. Times change, so check the timetable at the pier.</p>
</section>
<section class="panel" id="p-island" role="tabpanel" aria-labelledby="t-island" hidden>
<div class="card" id="tideCard"><h2>Walk to the torii: low tide only</h2><p>The Tourist Association&rsquo;s tide page gives a &ldquo;Walk to Torii Gate&rdquo; window and a &ldquo;Floating Shrine&rdquo; window for each date. The times change every day, so check today&rsquo;s before you walk out, while you still have signal.</p></div>
<div class="tiles" id="islandTiles"></div>
<p class="hint">Do not feed the deer. Ask at the tourist information office beside the pier.</p>
</section>
<section class="panel" id="p-back" role="tabpanel" aria-labelledby="t-back" hidden>
<div class="heroline"><span class="big2">22:14</span><span><b>Last JR ferry from Miyajima.</b><br>Matsudai ferry: last at 20:15. No visitor tax on the way back.</span></div>
<ul class="lastl">
<li><span class="tm">17:00</span><span class="wh"><b>High-speed boat to Hiroshima Port</b>From Miyajima port, via the Prince Hotel pier (at Hiroshima Port 17:29)</span></li>
<li><span class="tm">20:15</span><span class="wh"><b>Matsudai ferry</b>Last from Miyajima to Miyajima-guchi</span></li>
<li><span class="tm">21:55</span><span class="wh"><b>Tram line 2 to Hiroshima Station</b>Last from Hiroden-miyajima-guchi (22:30 to Hiroden-nishi-hiroshima)</span></li>
<li class="hot"><span class="tm">22:14</span><span class="wh"><b>JR ferry</b>Last from Miyajima to Miyajimaguchi</span></li>
<li><span class="tm q">?</span><span class="wh"><b>JR train to Hiroshima</b>Not confirmed. Check the timetable at Miyajimaguchi Station, or ask station staff</span></li>
</ul>
<div class="tiles" id="backTiles"></div>
<p class="hint">Times change. New Year has its own timetables.</p>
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
<p class="sec-h">At the pier</p>
<a class="num air" href="tel:+81829442011"><span class="ni" aria-hidden="true">&#8505;&#65039;</span><span class="nt"><b>Miyajima Tourist Information Office</b><span>0829-44-2011</span><small>Beside Miyajima pier. English spoken</small></span></a>
<a class="num air" href="tel:+81829440035"><span class="ni" aria-hidden="true">&#128230;</span><span class="nt"><b>JR ferry lost property</b><span>0829-44-0035</span><small>Japanese line</small></span></a>
<a class="num air" href="tel:+81829442020"><span class="ni" aria-hidden="true">&#9961;&#65039;</span><span class="nt"><b>Itsukushima Shrine</b><span>0829-44-2020</span><small>9:00 to 16:00</small></span></a>
</div>
<div class="tiles hnav" id="hnav2"></div>
</div>
</div></div>
<div class="quiet"><div class="card slim" id="shareCard" hidden><div class="row"><div><h2>Helping someone travel?</h2><p>Send them this guide for offline use.</p></div><button type="button" class="big" id="shareBtn">Send it</button></div></div>
<div class="card slim install" id="install"><div class="row"><div><h2>Keep this on your phone</h2><p>Add it to your home screen. Works offline.</p><p class="small" id="instDesk">Open this page on your phone, then add it to your home screen.</p></div><div id="instHow" hidden><button type="button" class="big" id="instBtn">Show me</button></div></div></div>
<p class="small">Details come from the JR and Matsudai ferry companies, JR West, Hiroden, Setonaikai Kisen, Hatsukaichi City, the Miyajima Tourist Association, Itsukushima Shrine, the Miyajima Ropeway and Hiroshima Prefecture, checked 30 November 2026. Timetables and tides change. If you cannot find something, ask at the tourist information office beside Miyajima pier. Found something out of date? <a href="/contact">Tell us</a> (needs internet). We count anonymous taps to improve this guide: no name, no account. <a href="/privacy-policy">Privacy</a> &middot; <a href="#" id="pgOpt">Turn off counting</a>. The full guide, with every route from Hiroshima, is at <a href="__GUIDE_URL__">packsmartapp.com</a> (needs internet).</p></div>
</section>
</div>
<nav class="tabs" role="tablist" aria-label="Sections">
<button type="button" role="tab" id="t-find" data-tab="find" aria-selected="true"><span aria-hidden="true">&#128269;</span>Find</button>
<button type="button" role="tab" id="t-ferry" data-tab="ferry" aria-selected="false"><span aria-hidden="true">&#9972;&#65039;</span>Ferry</button>
<button type="button" role="tab" id="t-island" data-tab="island" aria-selected="false"><span aria-hidden="true">&#9961;&#65039;</span>Island</button>
<button type="button" role="tab" id="t-back" data-tab="back" aria-selected="false"><span aria-hidden="true">&#127769;</span>Back</button>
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
  var ICON={info:'\\u2139\\uFE0F',lockers:'\\uD83E\\uDDF3',money:'\\uD83D\\uDCB4',toilet:'\\uD83D\\uDEBB',help:'\\u267F',deer:'\\uD83E\\uDD8C',wifi:'\\uD83D\\uDCF6',tickets:'\\uD83C\\uDFAB',unwell:'\\uD83C\\uDFE5',baby:'\\uD83C\\uDF7C'};
  var SHORT={info:'Information office',lockers:'Lockers',money:'Cash and ATMs',toilet:'Toilets and nursing rooms',help:'Wheelchairs and step-free',deer:'The deer',wifi:'Wi-Fi',tickets:'Ferry tickets and tax',unwell:'Feeling unwell'};
  var term='ALL', lastTile=null;
  try{ var s=localStorage.getItem('myjTerm'); if(s&&/^(ALL|T1|T2)$/.test(s)) term=s; }catch(e){}
  function $(id){return document.getElementById(id);}
  /* pier selector */
  var seg=$('seg');
  function segBtn(id,html,cls){
    var b=document.createElement('button'); b.type='button'; b.setAttribute('data-t',id); if(cls) b.className=cls;
    b.innerHTML=html; b.addEventListener('click',function(){ term=id; try{localStorage.setItem('myjTerm',id);}catch(e){} paintSeg(); }); return b;
  }
  var CAP={T1:['Miyajimaguchi','Mainland'],T2:['Miyajima','Island']};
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
  var LIST=['info','lockers','money','toilet','help','deer','wifi','tickets','unwell'].map(function(id){ return item(id); });
  LIST.forEach(function(it,n){
    var b=document.createElement('button'); b.type='button'; b.className='tile c'+(n%3); b.setAttribute('data-id',it[0]);
    var ic=document.createElement('span'); ic.className='ic'; ic.setAttribute('aria-hidden','true'); ic.textContent=ICON[it[0]]||'\\u2022';
    var tx=document.createElement('span'); tx.className='tx'; tx.textContent=SHORT[it[0]]||it[1];
    b.appendChild(ic); b.appendChild(tx);
    b.addEventListener('click',function(){ if(it[0]==='tickets'){ openInfo(ICON.tickets,'Ferry tickets and the visitor tax',taxHTML(),b); } else { openSheet(it,b); } });
    (n<MAIN?tiles:tiles2).appendChild(b);
    if(n===MAIN-1){ tiles.appendChild(pill('pgnext','\\u2192','More','Feeling unwell',function(){ slideTo(1); })); }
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
  var NONE='We did not find this on the official pages. Ask ferry staff, or the tourist information office beside Miyajima pier.';
  function ans(label,txt,mini){
    var d=document.createElement('div'); d.className='ans'+(mini?' mini':'');
    if(label){ var e=document.createElement('em'); e.textContent=label; d.appendChild(e); }
    d.appendChild(document.createTextNode(txt||NONE)); return d;
  }
  function openSheet(it,btn){
    lastTile=btn; shT.textContent=''; shB.textContent='';
    var ic=document.createElement('span'); ic.setAttribute('aria-hidden','true'); ic.textContent=ICON[it[0]]||''; shT.appendChild(ic);
    shT.appendChild(document.createTextNode(it[1]));
    if(term==='ALL'&&D.terms.every(function(t){return it[2][t[0]]===it[2][D.terms[0][0]];})){ shB.appendChild(ans('Both piers',it[2][D.terms[0][0]],false)); }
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
  /* Ferry tab */
  function taxHTML(){
    return '<p class="n2"><b>100 yen</b> per person per visit, paid with the ferry fare on the way to Miyajima. Nothing on the way back.</p>'
      +'<ul class="pl"><li><b>Ticket machine or counter:</b> the tax is added to your ticket.</li>'
      +'<li><b>IC card:</b> at the automatic gates of both ferries, the fare and the tax are taken together.</li>'
      +'<li><b>Rail pass:</b> it covers the JR ferry fare, but you still pay the 100-yen tax.</li>'
      +'<li><b>Already included:</b> Hiroden&rsquo;s 1 Day Streetcar and Ferry Pass, the high-speed boat&rsquo;s round trip, Matsudai&rsquo;s ferry and ropeway ticket. With other package tickets, show them at the ferry counter.</li>'
      +'<li><b>Free:</b> preschool children, school trips with a certificate, holders of a disability certificate (show it).</li>'
      +'<li><b>One year:</b> 500 yen, applied for before your first visit (Hatsukaichi City).</li></ul>'
      +src('Hatsukaichi City and the ferry companies')+more('#visitor-tax');
  }
  function passHTML(){
    return '<ul class="pl"><li><b>JR ferry:</b> &ldquo;You can use your Japan Rail-Pass &amp; JR-WEST Rail-Pass.&rdquo; You still pay the 100-yen visitor tax.</li>'
      +'<li><b>Matsudai ferry:</b> not on the Japan Rail Pass. JR West: &ldquo;Only JR West Miyajima Ferry is valid.&rdquo;</li>'
      +'<li><b>Hiroden 1 Day Streetcar and Ferry Pass</b> (1,000 yen, child 550 yen, tax included): trams plus the Matsudai ferry. <b>Not</b> the JR ferry, not JR trains.</li>'
      +'<li>A pass user must hold a passport issued by a foreign government (JR West).</li></ul>'
      +src('JR West Miyajima Ferry, JR West and Hiroden')+more('#ferries');
  }
  function routeHTML(){
    return '<p class="n2">JR ferries leaving <b>Miyajimaguchi between 9:10 and 16:10</b> (blue in the timetable) take the Great Torii route. Same travel time. Only towards Miyajima.</p>'
      +'<ul class="pl"><li>Stand on the <b>right side</b>, facing forward.</li>'
      +'<li>At very high tides they take a different route. December 2026, approximately: 24 Dec 10:55 to 11:10; 25 Dec 9:40 to 11:55; 26 Dec 10:25 to 12:40; 27 Dec 11:10 to 13:25.</li></ul>'
      +src('JR West Miyajima Ferry')+more('#ferries');
  }
  function fromHTML(){
    return '<ul class="pl"><li><b>JR train:</b> Hiroshima Station, Sanyo Line <b>platform 1</b>, a train towards Iwakuni, to Miyajimaguchi: about 28 to 30 min. Through the gates and the underpass to the pier, about 5 min. Fare: check at the station.</li>'
      +'<li><b>Tram line 2:</b> Hiroshima Station to Hiroden-miyajima-guchi, 66 min, about every 10 min. 240 yen flat (child 120 yen), pay as you get off; IC cards work. Then one crossing to the Matsudai ferry.</li>'
      +'<li><b>High-speed boat:</b> Hiroshima Port to Miyajima, about 30 min, 2,500 yen one way plus the tax. Book by email or phone (082-254-1701).</li>'
      +'<li><b>Boat from Peace Park:</b> we could not read its timetable. Check with the operator: <a href="tel:+81822405955">082-240-5955</a>.</li></ul>'
      +src('JR West Miyajima Ferry, Dive! Hiroshima, Hiroden and Setonaikai Kisen')+more('#getting-there');
  }
  function busyHTML(){
    return '<ul class="pl"><li><b>Busy days:</b> about every 10 min in the middle of the day on both ferries. First and last sailings stay the same.</li>'
      +'<li><b>31 Dec:</b> JR ferry every 15 min until 23:55.</li>'
      +'<li><b>1 Jan:</b> both ferries run through the night (Matsudai from about 22:45 on 31 Dec).</li>'
      +'<li><b>2 to 3 Jan:</b> their own timetables.</li>'
      +'<li>The timetable at the pier shows which one runs today.</li></ul>'
      +src('JR West Miyajima Ferry and Matsudai Kisen')+more('#ferries');
  }
  function comboHTML(){
    return '<p class="n2">Matsudai ferry both ways (tax included) plus the ropeway both ways: <b>2,100 yen</b> (child 1,100 yen). Not sold 31 Dec and 1 Jan, or while the ropeway is closed, 18 Jan to 1 Mar 2027.</p>'
      +'<ul class="pl"><li>Sold only at the Matsudai counter at <b>Miyajima-guchi</b>, 8:30 to 15:00. Not sold on the island.</li>'
      +'<li>Valid 2 days, including the day you buy it. Not sold on 31 Dec and 1 Jan.</li></ul>'
      +src('Miyajima Matsudai Kisen')+more('#ferries');
  }
  /* Island tab */
  function shrineHTML(){
    return '<p class="n2">Itsukushima Shrine, open every day. <b>December: 6:30 to 17:00.</b></p>'
      +'<ul class="pl"><li>1 Jan 0:00 to 18:30; 2 to 3 Jan 6:30 to 18:30; 4 Jan to Feb 6:30 to 17:30; 1 Mar to 14 Oct 6:30 to 18:00; 15 Oct to 30 Nov 6:30 to 17:30; 1 to 31 Dec 6:30 to 17:00.</li>'
      +'<li><b>Admission:</b> 300 yen adults, 200 yen high school, 100 yen elementary and junior high. With the Treasure Hall: 500, 300, 150 yen (sold only at the shrine entrance).</li>'
      +'<li><b>Treasure Hall:</b> 8:00 to 17:00. No credit cards.</li>'
      +'<li><b>Works:</b> East Corridor to Dec 2026; five-storey pagoda to 20 Nov 2027.</li>'
      +'<li>Gaps between the floorboards: high heels can get stuck.</li></ul>'
      +src('Itsukushima Shrine')+more('#island');
  }
  function walkHTML(){
    return '<p class="n2">You can walk out to the Great Torii only around <b>low tide</b>. At high tide it looks as if it floats.</p>'
      +'<ul class="pl"><li>The Tourist Association&rsquo;s Tide Info page gives a <b>&ldquo;Walk to Torii Gate&rdquo;</b> and a <b>&ldquo;Watch Floating Shrine&rdquo;</b> window for each date.</li>'
      +'<li>Example, 30 Nov 2026: walk 5:30 to 9:15; floating 0:00 to 2:00 and 12:00 to 16:45.</li>'
      +'<li>No signal on the island? Look up your date before you go.</li></ul>'
      +'<p class="sm">Check today&rsquo;s tide windows on the Tourist Association&rsquo;s Tide Info page while you still have signal.</p>'
      +src('Miyajima Tourist Association')+more('#torii');
  }
  function ropeHTML(){
    return '<ul class="pl"><li><b>Hours:</b> up 9:00 to 16:00; last ride down 16:30. Closed for inspection 18 January to 1 March 2027 (Miyajima Ropeway, checked 5 December 2026). Also stops in strong wind or storms.</li>'
      +'<li><b>Fares:</b> 2,000 yen round trip, 1,100 yen one way (12 and over); children 6 to 12: 1,000 and 550 yen; 65 and over with ID: 1,800 and 1,000 yen.</li>'
      +'<li><b>Pay</b> at Momijidani Station: card, IC card or PayPay. No cashless payments at Shishiiwa Station.</li>'
      +'<li>Some peak days need an online booking: see the ropeway&rsquo;s page.</li>'
      +'<li>No pets (service dogs OK). Strollers and wheelchairs stay at the Momijidani Station office.</li>'
      +'<li>Shishiiwa Station to the top of Mt. Misen: about 30 min on foot.</li></ul>'
      +src('Miyajima Ropeway')+more('#island');
  }
  function busHTML(){
    return '<p class="n2">Free shuttle bus from the <b>Momijidani Park entrance</b> to the ropeway&rsquo;s Momijidani Station.</p>'
      +'<ul class="pl"><li>About every 20 min from 9:50. <b>Last bus 15:45.</b></li>'
      +'<li>No buses towards the station from 12:10 to 13:10.</li></ul>'
      +src('Miyajima Ropeway')+more('#island');
  }
  function lightHTML(){
    return '<p class="n2">The Great Torii, the shrine, the five-storey pagoda and the Tahoto are lit up <b>every evening from 30 minutes after sunset until 23:00</b>.</p>'
      +'<ul class="pl"><li>Cancelled once or twice a year for rituals or events.</li>'
      +'<li>Last ferries back: JR 22:14, Matsudai 20:15.</li></ul>'
      +src('Miyajima Tourist Association')+more('#torii');
  }
  function deerHTML(){ return '<p class="n2">'+item('deer')[2].T2+'</p>'+src('Hiroshima Prefecture'); }
  function infoHTML(){ return '<p class="n2">'+item('info')[2].T2+'</p>'+src('Dive! Hiroshima and the Miyajima Ropeway'); }
  function timeHTML(){
    return '<ul class="pl"><li>&ldquo;Most visitors see Miyajima in 2 to 3 hours&rdquo; (Tourist Association).</li>'
      +'<li>Omotesando and the roads around the shrine: no vehicles 10:00 to 17:30.</li>'
      +'<li>Daishoin 8:00 to 17:00. Daiganji 8:30 to 17:00. Aquarium 9:00 to 17:00 (last entry 16:00). History and Folklore Museum 9:00 to 17:00, closed Mondays.</li></ul>'
      +src('Miyajima Tourist Association')+more('#island');
  }
  /* Back tab */
  function boatBackHTML(){
    return '<p class="n2">High-speed boat, Miyajima to Hiroshima Port (via the Prince Hotel pier for the last one).</p>'
      +'<ul class="pl"><li>10:00, 11:00, 13:55, 15:00, 16:00, <b>17:00</b>.</li>'
      +'<li>Plus 9:00 and 11:55 on Saturdays, Sundays and holidays, March to November only.</li>'
      +'<li>Round-trip tickets are valid for 2 days. Booking: 082-254-1701; Miyajima port: 0829-44-0086.</li></ul>'
      +src('Setonaikai Kisen')+more('#back');
  }
  function trainBackHTML(){
    return '<ul class="pl"><li>From Miyajimaguchi Station, take a train towards Hiroshima: about 28 to 30 min.</li>'
      +'<li><b>Last train and fare: not confirmed</b> on JR West&rsquo;s English pages. Check the timetable at Miyajimaguchi Station, or ask station staff.</li>'
      +'<li>Rather take the tram? Line 2 from Hiroden-miyajima-guchi, last to Hiroshima Station 21:55.</li></ul>'
      +src('JR West Miyajima Ferry and Hiroden')+more('#back');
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
  addTiles('ferryTiles',[['\\uD83D\\uDCB4','Visitor tax',taxHTML],['\\uD83C\\uDFAB','Rail passes',passHTML],['\\u26E9\\uFE0F','Great Torii route',routeHTML],['\\uD83D\\uDE86','From Hiroshima',fromHTML],['\\u23F0','Busy days, New Year',busyHTML],['\\uD83D\\uDEA1','Ferry + ropeway ticket',comboHTML]]);
  addTiles('islandTiles',[['\\u26E9\\uFE0F','Itsukushima Shrine',shrineHTML],['\\uD83C\\uDF0A','Walk to the torii',walkHTML],['\\uD83D\\uDEA1','Ropeway',ropeHTML],['\\uD83D\\uDE8C','Free shuttle bus',busHTML],['\\uD83C\\uDF19','Evening light-up',lightHTML],['\\uD83E\\uDD8C','The deer',deerHTML],['\\u2139\\uFE0F','Information office',infoHTML],['\\uD83D\\uDD52','Time and hours',timeHTML]]);
  addTiles('backTiles',[['\\uD83D\\uDE86','JR train back',trainBackHTML],['\\uD83D\\uDCB4','Visitor tax',taxHTML],['\\u23F0','Busy days, New Year',busyHTML],['\\uD83D\\uDEA4','Boat to Hiroshima Port',boatBackHTML]]);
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
  var h=(location.hash||'').replace('#',''); go(/^(find|ferry|island|back|help)$/.test(h)?h:'find');
  $('backBtn').addEventListener('click',function(){ try{ pgTrack('pg_tab',{tab:'back',via:'shortcut'}); }catch(e){} go('back'); });
  /* offline status and install */
  var st=$('status'), saved=false;
  function paint(){
    if(!navigator.onLine){ st.className='status off'; st.textContent=saved?'Offline: saved copy':'Offline'; }
    else if(saved){ st.className='status saved'; st.textContent='Saved for offline use'; }
    else { st.className='status'; st.textContent='Online'; }
  }
  window.addEventListener('online',paint); window.addEventListener('offline',paint); paint();
  if('serviceWorker' in navigator){
    navigator.serviceWorker.register('/miyajima-sw.js',{scope:'/miyajima-pocket',updateViaCache:'none'})
      .then(function(){ return navigator.serviceWorker.ready; })
      .then(function(){ return caches.has('miyajima-pocket-v1'); })
      .then(function(ok){ saved=!!ok; if(!saved){ setTimeout(function(){ caches.has('miyajima-pocket-v1').then(function(k){ saved=!!k; paint(); }); },2500);} paint(); })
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
  function needed(){ return mobile&&!standalone&&flag('myjInstalled')!=='1'; }
  function refresh(){
    var n=needed(); strip.hidden=!n;
    $('instHow').hidden=!n; $('instDesk').hidden=mobile;
    if(standalone||flag('myjInstalled')==='1'){ $('install').hidden=true; }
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
  function markInstalled(){ flag('myjInstalled','1'); refresh(); }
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
    ['go','⛴️','Ferry pier','フェリー乗り場はどこですか？','Ferii noriba wa doko desu ka?','Where is the ferry pier?'],
    ['go','\U0001F3DD️','Miyajima?','これは宮島に行きますか？','Kore wa Miyajima ni ikimasu ka?','Does this go to Miyajima?'],
    ['go','⚓','Miyajimaguchi?','これは宮島口に行きますか？','Kore wa Miyajimaguchi ni ikimasu ka?','Does this go to Miyajimaguchi?'],
    ['go','\U0001F3D9️','Hiroshima Station?','これは広島駅に行きますか？','Kore wa Hiroshima-eki ni ikimasu ka?','Does this go to Hiroshima Station?'],
    ['go','\U0001F54A️','Peace Park?','平和記念公園へはどう行けばいいですか？','Heiwa Kinen Kouen e wa dou ikeba ii desu ka?','How do I get to the Peace Memorial Park?'],
    ['go','\U0001F4DE','Call a taxi','タクシーを呼んでください。','Takushii o yonde kudasai.','Please call a taxi.'],
    ['go','\U0001F4CD','Take me here','この住所までお願いします。','Kono juusho made onegai shimasu.','Please take me to this address. Show the address on your phone.'],
    ['pier','⏰','Last ferry?','最終のフェリーは何時ですか？','Saishuu no ferii wa nanji desu ka?','What time is the last ferry?'],
    ['pier','\U0001F3AB','JR Pass OK?','ジャパン・レール・パスは使えますか？','Japan Reeru Pasu wa tsukaemasu ka?','Can I use the Japan Rail Pass?'],
    ['pier','\U0001F4B4','Visitor tax','宮島訪問税はいくらですか？','Miyajima houmonzei wa ikura desu ka?','How much is the Miyajima visitor tax?'],
    ['pier','\U0001F3AB','One ticket, please','宮島まで大人一枚お願いします。','Miyajima made otona ichimai onegai shimasu.','One adult ticket to Miyajima, please.'],
    ['pier','⛩️','Shrine','厳島神社はどこですか？','Itsukushima Jinja wa doko desu ka?','Where is Itsukushima Shrine?'],
    ['pier','\U0001F30A','Walk to the torii?','今、大鳥居まで歩いて行けますか？','Ima, Ootorii made aruite ikemasu ka?','Can I walk to the Great Torii now?'],
    ['pier','\U0001F6A1','Ropeway','ロープウエーの乗り場はどこですか？','Roopuuee no noriba wa doko desu ka?','Where is the ropeway station?'],
    ['pier','\U0001F68C','Shuttle bus','ロープウエー行きの無料バスはどこですか？','Roopuuee iki no muryou basu wa doko desu ka?','Where is the free bus to the ropeway?'],
    ['pier','ℹ️','Tourist information','観光案内所はどこですか？','Kankou annaijo wa doko desu ka?','Where is the tourist information office?'],
    ['pier','\U0001F9F3','Coin lockers','コインロッカーはどこですか？','Koin rokkaa wa doko desu ka?','Where are the coin lockers?'],
    ['pier','\U0001F3E7','ATM','近くにATMはありますか？','Chikaku ni eetiiemu wa arimasu ka?','Is there an ATM near here?'],
    ['pier','♿','Wheelchair loan','車いすを借りられますか？','Kuruma-isu o kariraremasu ka?','Can I borrow a wheelchair?'],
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
  var ASKC=[['basics','Basics','👋'],['where','Where is&hellip;?','📍'],['shop','Shopping','🛍️'],['eat','Eating out','🍜'],['sights','Sights','🎡'],['go','Getting around','🚆'],['pier','At the pier','⛴️'],['help','Help','🆘']];
  var askCat='basics'; try{ var sc=localStorage.getItem('myjAskCat'); if(sc&&ASKC.some(function(c){return c[0]===sc;})) askCat=sc; }catch(e){}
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
    b.addEventListener('click',function(){ askCat=c[0]; try{localStorage.setItem('myjAskCat',c[0]);}catch(e){} paintAsk(); });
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
    $('hnav1').appendChild(pill('pgnext','\\u2192','Phone numbers','Emergency, the pier, the shrine',function(){ hslide(1); }));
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
    $('shareBtn').addEventListener('click',function(){ try{ navigator.share({title:'Miyajima Pocket Guide',url:location.origin+location.pathname+'?src=share'}); }catch(e){} });
  }
  window.addEventListener('beforeinstallprompt',function(e){ e.preventDefault(); dp=e; });
  window.addEventListener('appinstalled',function(){ pgTrack('pg_installed',{via:'browser'}); markInstalled(); if(!inst.hidden) closeSheet(); });
  /*__PG_HOOKS__*/
  refresh();
  if(needed()&&!flag('myjIntro')&&AUTO_INSTALL_SHEET){ flag('myjIntro','1'); setTimeout(function(){ if(sheet.hidden&&inst.hidden){ instVia='auto'; openInst(); } },700); }
})();
</script>
</body>
</html>
"""
_GYG_POCKET = "https://www.getyourguide.com/s/?q=miyajima&partner_id=%s&cmp=ps-miyajima-pocket" % GYG_PARTNER
POCKET_HTML = (POCKET_HTML.replace("__CSS__", POCKET_CSS).replace("__FINDER_JSON__", json.dumps(FINDER_DATA, ensure_ascii=False)).replace("__KLP_JSON__", json.dumps({k: v for k, v in KLK.items() if v}))
               .replace("__PG_BOOT__", PG_BOOT).replace("/*__PG_HOOKS__*/", PG_HOOKS).replace("__GUIDE_URL__", URL)
               .replace("__TIDE__", SRC["mtatide"][0]).replace("__GYG_POCKET__", html.escape(_GYG_POCKET)))
if re.search(r"\b(India|Indian|INR|Rs\.?|rupee|lakh|Aadhaar|UPI|VFS|BLS)\b|₹", re.sub(r"<script[^>]*>.*?</script>", "", POCKET_HTML, flags=re.S)):
    die("neutral-rule violation in the pocket guide")
for _bad in ("sapporo", "Sapporo", "sprTerm", "sprInstalled", "sprIntro", "sprAskCat", "Odori", "Chitose"):
    if _bad in POCKET_HTML:
        die("leftover Sapporo text in the Miyajima Pocket Guide: %r" % _bad)
if re.search(r"__[A-Z][A-Z_]+__", POCKET_HTML):
    die("placeholder left in the Miyajima Pocket Guide: %r" % re.search(r"__[A-Z][A-Z_]+__", POCKET_HTML).group(0))
for _bad in (" app.", " app ", "free Pocket", "Install the", "Install this"):
    if _bad in re.sub(r"<script[^>]*>.*?</script>", "", POCKET_HTML, flags=re.S):
        die("Pocket Guide wording rule: %r" % _bad)

POCKET_SW = """/* Miyajima Pocket Guide service worker. Bump V when the page changes shape. */
var V='miyajima-pocket-v1';
var PAGE='/miyajima-pocket';
var SHELL=[PAGE,'/miyajima-pocket.webmanifest','/favicon-32.png','/images/miyajima-icon-v2-192.png','/images/miyajima-icon-v2-512.png','/images/miyajima-icon-v2-maskable-512.png','/images/miyajima-apple-touch-180.png'];
self.addEventListener('install',function(e){
  e.waitUntil(caches.open(V).then(function(c){return c.addAll(SHELL);}).then(function(){return self.skipWaiting();}));
});
self.addEventListener('activate',function(e){
  e.waitUntil(caches.keys().then(function(ks){
    return Promise.all(ks.filter(function(k){return k.indexOf('miyajima-pocket-')===0&&k!==V;}).map(function(k){return caches.delete(k);}));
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
    "name": "Miyajima Pocket Guide",
    "short_name": "Miyajima",
    "description": "A simple Miyajima helper that works offline: ferries, the visitor tax, the floating torii and the last boats back.",
    "start_url": POCKET_PATH,
    "scope": POCKET_PATH,
    "display": "standalone",
    "background_color": THEME,
    "theme_color": "#1a1a3e",
    "lang": "en",
    "icons": [
        {"src": "/images/miyajima-icon-v2-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "/images/miyajima-icon-v2-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "/images/miyajima-icon-v2-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}, indent=2) + "\n"
PUB = os.path.join(ROOT, "public")
for _ic in ("miyajima-icon-v2-192.png", "miyajima-icon-v2-512.png", "miyajima-icon-v2-maskable-512.png", "miyajima-apple-touch-180.png"):
    if not os.path.isfile(os.path.join(PUB, "images", _ic)):
        die("pocket guide icon missing: public/images/" + _ic + " (the service worker would fail to install without it)")

# ---- anchors for the Japan guide link, the sitemap and the blog card: check everything before writing anything
MARK = "hiroshima-to-miyajima link"
jp = open(TEMPLATE, encoding="utf-8").read()
jp_new = jp
if MARK not in jp:
    anchor = re.search(r'(<!-- sapporo-station-guide link -->\s*<p>.*?</p>)', jp, re.S)
    if not anchor:
        die("anchor for the Japan guide link (Sapporo Station sentence) not found: run the Sapporo generator (w71) first")
    add = ('\n\n<!-- %s -->\n<p>Going to Hiroshima? Our <a href="/blog/%s">Hiroshima to Miyajima guide</a> covers the train or tram to Miyajimaguchi, '
           'the two ferries and which one the Japan Rail Pass covers, the 100-yen visitor tax, when you can walk out to the floating torii, and the last boats back.</p>') % (MARK, SLUG)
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

bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/kyoto-travel-guide" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Kyoto travel guide card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="The Great Torii of Itsukushima Shrine standing in the sea off Miyajima, with mountains behind" width="680" height="340" loading="lazy">\n'
            '            <div class="blog-card-body">\n'
            '                <span class="tag">Destination Guide</span>\n'
            '                <h2>Hiroshima to Miyajima 2026: Trains, Ferries, the Visitor Tax &amp; the Floating Torii</h2>\n'
            '                <p>Platform 1 to Miyajimaguchi, tram line 2 or the port boat, the JR and Matsudai ferries compared, the 100-yen visitor tax, the tide window for the torii and the last boats back.</p>\n'
            '                <span class="meta">November 30, 2026 &middot; %d min read</span>\n'
            '                <br><span class="read-more">Read more &rarr;</span>\n'
            '            </div>\n'
            '        </a>\n') % (SLUG, CARD_IMG, READ_MIN)
    bl_new = bl.replace(m.group(1), m.group(1) + card, 1)


def make_card_img(write=False):
    dst = os.path.join(PUB, "images", CARD_IMG)
    if os.path.isfile(dst):
        return None
    try:
        from PIL import Image
    except Exception:
        die("Pillow is needed once to make public/images/" + CARD_IMG)
    if not write:
        return None
    im = Image.open(os.path.join(PUB, HERO.lstrip("/"))).convert("RGB")
    w, h = im.size
    ch = int(w / 2)                     # 2:1 crop, a little above the middle so the torii roof stays in
    top = max(0, min(h - ch, int(h * 0.08)))
    im.crop((0, top, w, top + ch)).resize((680, 340), Image.LANCZOS).save(dst, "WEBP", quality=78, method=6)
    return CARD_IMG + " (card crop of the hero)"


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
for _name, _content in (("miyajima-pocket.html", POCKET_HTML), ("miyajima-sw.js", POCKET_SW), ("miyajima-pocket.webmanifest", POCKET_MANIFEST)):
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
if bl_new != bl:
    open(BLOGLIST, "w", encoding="utf-8").write(bl_new)
    changed.append("blog.html (article card)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
