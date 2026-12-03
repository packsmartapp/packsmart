#!/usr/bin/env python3
"""
w122: new page /blog/mt-fuji-day-trip (2 Dec 2026). Mt Fuji day trips from Tokyo: Fuji-Q Highland, Lake Kawaguchi,
Gotemba and Fuji Safari Park. Which side to go to (the Fuji Five Lakes or Gotemba); the highway bus from Busta Shinjuku
(and the move of its online booking to Fujiyama Connect); the trains (the Fuji Excursion, which has no unreserved seats,
and the JR Chuo Line to Otsuki with the Fujikyu line; what the Japan Rail Pass does not cover); Fuji-Q Highland (free to
enter, ride tickets in words, the winter 2026/27 closed days and ride closures, face recognition and metal detectors, the
coaster limits, lockers, ATMs); Lake Kawaguchi and its sightseeing buses; the Chureito Pagoda and the crowd and parking
rules; Gotemba Premium Outlets (the shuttle, the direct buses, tax-free in the outlets' own words); getting to Gotemba
(the Odakyu Romancecar "Fujisan", the JR Gotemba Line, which station exit for which bus); Fuji Safari Park (no entry on
foot, the Jungle Bus or your own car, winter hours, phone before going in snow); seeing Mt Fuji and the weather (JMA
normals); the climbing season basics; help. An article without its own Pocket Guide (like Hakuba, w112): it points to
the Shinjuku Station guide and its Pocket Guide. Built from the Hakuba generator (w112): same template, helpers, TOC
tiles, FAQ, related posts and the one Sources list. Official sources are NAMED in plain text, never linked (D59).

Run from the repo root:  python3 tools/w122_mt_fuji_page.py   (right after w115 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (the hub card after Golden Gai, under Shinjuku), w75 (Packy,
topic "japan", starters "fuji"), w76, w77 (band, kind "central"), w79, w87, w92, w97 and w72 (see CLAUDE.md).
A card on /blog and the link from the Shinjuku Station guide's "Day trips from Shinjuku" section (this script).

Facts: ONLY from docs/research/fuji-sources.md (read 2 Dec 2026 from Fujikyu Bus, the Fujikyu Railway, Fuji-Q Highland,
the Japan Rail Pass site, Busta Shinjuku, Fujikawaguchiko Town and its tourism federation, Fujiyoshida City and its
tourism guide, Gotemba Premium Outlets, Odakyu, JR Central, Fuji Safari Park, the Mt. Fuji climbing site, the Fuji 5th
Station Tourism Association and the Japan Meteorological Agency), plus 110, 119 and the Japan Visitor Hotline from
docs/research/japan-basics-sources.md. The note's "Gaps / blocked" section is obeyed: no JR East pass products, no JR
Chuo Line times (JR East refused the sandbox); the Odakyu "Fujisan" times that need a visual check of the PDF (the
afternoon returns from Gotemba and the weekend times) are not printed; where sources conflict both are given (the
outlets' closing day, the shuttle's journey time, the Gotemba Line's journey time, the Fujikyu phone numbers, the
Chureito walk); no lockers or tourist desk are claimed for Gotemba Station; nothing on the convenience-store viewpoint
screen. Body copy carries no prices (owner's rule): tickets and passes are described in words; the 26 June 2026
earthquake is mentioned once, calmly, as the town's tourism federation and JMA put it. Partner names never appear in
our own words (D47).

Partner blocks (no Klook, no luggage storage, no transfer box, no Shinkansen box): a tours box with a search for Mt Fuji
day trips from Tokyo (placement gyg-mt-fuji-day-trip, cmp ps-mt-fuji-day-trip) and a row of three searches under it
(placement gyg-mt-fuji-day-trip-picks, cmp ps-mt-fuji-day-trip-1 to -3); the eSIM tiles copied from the Japan guide
(placement airalo-mt-fuji-day-trip); the car rental box copied from the Shinjuku Station guide (placement
discovercars-mt-fuji-day-trip, after Fuji Safari Park, which you visit by car or park bus). SafetyWing from w64. Food
and drink tours (2 Dec 2026, the partner confirmed they earn commission): a row of the Gotemba tours at the end of the Gotemba section and a row of the Fujinomiya and Yamanashi wine day trips under the tours searches; formerly waiting for the partner (the comment "arigato-gotemba: pending partner
confirmation" marks the place, at the end of the Gotemba section).

Hero: a drawn scene of Mt Fuji over a lake at dawn (tools/hero_scene.py, kind "fuji-lake"). The blog card image
public/images/mt-fuji-card-680.webp is drawn here with Pillow (title and Mt Fuji); an existing copy is kept.
og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/mt-fuji-day-trip.html from the site template plus new body content.
  2. Makes public/images/mt-fuji-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Japanese etiquette card.
  4. Adds the page to public/sitemap.xml.
  5. Adds a link to this page in the Shinjuku Station guide's "Day trips from Shinjuku" section (marker ps-fuji-link).
Aborts without writing anything if an expected anchor is missing.
"""
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import os, re, sys, json, html
from urllib.parse import quote
from arigato_row import row as ar_row, box as ar_box   # the food tour partner's rows (2 Dec 2026: the partner confirmed the Fuji-area tours earn commission)

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
BLOG = os.path.join(PUB, "blog")
SITEMAP = os.path.join(PUB, "sitemap.xml")
BLOGLIST = os.path.join(PUB, "blog.html")
TEMPLATE = os.path.join(BLOG, "japan-travel-packing-guide.html")
SJ_GUIDE = os.path.join(BLOG, "shinjuku-station-guide.html")
SLUG = "mt-fuji-day-trip"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-02"
READ_MIN = 18   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_fuji"   # ?src= on our own links from this page

TITLE = "Mt Fuji Day Trips from Tokyo: Fuji-Q Highland, Lake Kawaguchi, Gotemba and Fuji Safari Park | PackSmart Blog"
H1 = "Mt Fuji Day Trips from Tokyo: Fuji-Q Highland, Lake Kawaguchi, Gotemba and Fuji Safari Park"
DESC = ("Mt Fuji from Tokyo in a day: the bus and trains from Shinjuku, Fuji-Q Highland's winter closures, Lake "
        "Kawaguchi, Gotemba outlets and Fuji Safari Park.")
KEYWORDS = ("Mt Fuji day trip from Tokyo, Shinjuku to Kawaguchiko bus, Fuji Excursion, Fuji-Q Highland, Lake Kawaguchi, "
            "Chureito Pagoda, Gotemba Premium Outlets, Fuji Safari Park, Mt Fuji view, Mt Fuji climbing season")
CARD_IMG = "mt-fuji-card-680.webp"
CARD_TEXT = ("The bus and trains from Shinjuku, Fuji-Q Highland's winter closures, Lake Kawaguchi, the Chureito Pagoda, "
             "Gotemba's outlets and Fuji Safari Park.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 2 December 2026; the URLs are in
#      docs/research/fuji-sources.md.
CHECKED = "Checked 2 December 2026."
SRC = {
    "bus": "Fujikyu Bus: the Shinjuku Station - Fuji-Q Highland, Kawaguchiko Station route page and its timetable, the FAQ, the top page and the news of 6 August 2026 on the move to Fujiyama Connect",
    "busta": "Busta Shinjuku: floor guide (English top page)",
    "rail": "Fujikyu Railway: the Fuji Excursion page and timetable (from 14 March 2026), the Otsuki and Kawaguchiko station timetables, the Fujisan Express page, the Chureito access page, the station Wi-Fi page and the service notice on the English top page",
    "jrp": "Japan Rail Pass (JR Group): scope of validity and conditions for use",
    "fujiq": "Fuji-Q Highland: tickets, park hours (December 2026 to February 2027), ride criteria and attraction pages, rules and manners, service list, payment, directions, areas and news",
    "sight": "Fujikyu Bus: the Kawaguchiko sightseeing buses (Red, Green and Blue lines), the Fujikko-go, the Mt. Fuji and Fuji Five Lakes Passport and the Mt. Fuji Pass",
    "gotembabus": "Fujikyu Bus: the Gotemba Premium Outlets - Fuji-Q Highland, Kawaguchiko Station bus, and the Fuji Safari Park bus set ticket",
    "fed": "Fujikawaguchiko Town Tourism Federation: Oishi Park, its crowding notice of 13 October 2026, the photo-manners and responsible-travel features, the winter events, the tourist information centres and Kawaguchiko Station",
    "town": "Fujikawaguchiko Town: the accommodation tax notice",
    "fyguide": "Fujiyoshida official tourism guide: Arakurayama Sengen Park and the Chureito Pagoda, the Shimoyoshida tourist information centre and the Subaru Line 5th Station",
    "fycity": "Fujiyoshida City: the notice on paid parking at Arakurayama Sengen Park (updated 27 March 2025)",
    "outlets": "Gotemba Premium Outlets: the English top page, access by train and bus (with the access data the page loads) and services",
    "odakyu": "Odakyu Electric Railway: the Romancecar timetables from 14 March 2026, the Shinjuku - Gotemba charges page and the Romancecar page of its English site",
    "jrc": "JR Central: Gotemba Station guide",
    "safari": "Fuji Safari Park: admission and fees, the English detail page, the Jungle Bus, the route bus timetable, the weather FAQ and the access page",
    "climb": "Official Web Site for Mt. Fuji Climbing (Council for the Promotion of Appropriate Use of Mt. Fuji): status, Mt. Fuji outside of the climbing season, things to know before climbing and facility operating periods",
    "fifth": "Fuji 5th Station Tourism Association; Fujikyu Bus: the Shinjuku - 5th Station route FAQ",
    "jma": "Japan Meteorological Agency: climate normals for Kawaguchiko and Gotemba (1991-2020) and its volcano warning data",
    "basics": "Japan National Tourism Organization (JNTO): the Japan Visitor Hotline and emergency numbers",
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

# ---- the car rental box, copied from the Shinjuku Station guide (the trip starts there; its block has no
#      country-specific framing), with its own placement id. Fuji Safari Park is visited by car or by the park's bus.
if not os.path.isfile(SJ_GUIDE):
    die("Shinjuku Station guide not found: " + SJ_GUIDE)
_sjl = open(SJ_GUIDE, encoding="utf-8").read().split("\n")
cars = block("discovercars-shinjuku-station", _sjl)
if cars.count("discovercars-shinjuku-station") != 4:
    die("car rental box: expected the placement id four times (attribute, style, script, GA4 event)")
cars = cars.replace("discovercars-shinjuku-station", "discovercars-" + SLUG)
for _o, _n in (("Rent a Car near Tokyo: Go Where Trains and Buses Don't", "Rent a Car for Mt Fuji: Go Where Trains and Buses Don't"),
               ("Lakeside roads below Mount Fuji and mountain villages sit a long way from any station. With your own car you stop when you like, and the luggage rides with you.",
                "The lakes below Mount Fuji and the Safari Park&rsquo;s drive-through zone are easiest with your own car. With your own car you stop when you like, and the luggage rides with you.")):
    if cars.count(_o) != 1:
        die("car rental box: text not found once: %r" % _o[:80])
    cars = cars.replace(_o, _n)
if "campaign_id=117" not in cars or "powered_by=false" not in cars:
    die("car rental box: not the DiscoverCars widget with campaign 117 and powered_by=false")


# ---------------------------------------------------------------- body content
def esc(s):
    return html.escape(s, quote=False)


FAQ = [
    ("How do I get from Tokyo to Mt Fuji for a day trip?",
     "The simplest way to the Fuji Five Lakes is the highway bus from the 4th floor of Busta Shinjuku: about 1 hour 40 minutes to Fuji-Q Highland and "
     "1 hour 45 minutes to Kawaguchiko Station, with reserved seats, booked from one month ahead on Fujikyu's official site, Fujiyama Connect. By train, "
     "the Fuji Excursion runs from Shinjuku to Kawaguchiko (fastest 1 hour 53 minutes, no unreserved seats), or take the JR Chuo Line to Otsuki and change "
     "to the Fujikyu line (about 2 hours from Shinjuku). For Gotemba, the Odakyu Romancecar Fujisan takes about 95 minutes from Shinjuku."),
    ("Does the Japan Rail Pass cover the Fuji Excursion?",
     "Only the JR part. The Japan Rail Pass site lists the Fuji Excursion as a JR train running through onto a non-JR line: the Fujikyu Railway section "
     "from Otsuki to Kawaguchiko must be paid separately. The Odakyu line from Shinjuku towards Gotemba is not covered either. The Fuji Excursion has no "
     "unreserved seats, so reserve one."),
    ("Is Fuji-Q Highland open in winter?",
     "Yes, with closed days. Checked 2 December 2026: closed Thursday 10 December 2026; 13, 14, 20, 21, 27 and 28 January 2027; and 4 February 2027. "
     "The Ferris wheel is closed until 31 January 2027, Tentekomai until late July 2027 (planned) and Red Tower for now. Rides can stop for weather "
     "without notice and One Day Passes are not refunded, so check the park's own calendar for your date."),
    ("What do I need to know before entering Fuji-Q Highland?",
     "Everyone's bags are checked and everyone goes through a metal detector at the entrance. Face recognition is needed to enter and to use the rides "
     "(except infants), and resold tickets are not valid. Entry to the park itself is free; rides need a pass or ride tickets."),
    ("Can I walk into Fuji Safari Park?",
     "No. The park says you cannot enter on foot: you check in from your car at the toll gate, or, if you come by route bus or taxi, at the information "
     "desk beside the toll gate, and then see the Safari Zone from the park's Jungle Bus. Jungle Bus tickets can sell out early at weekends and on holidays."),
    ("How do I get to Gotemba Premium Outlets from Tokyo?",
     "Direct buses run from Busta Shinjuku, Tokyo Station, Shibuya, Ikebukuro and other stops, all with reserved seats. By train, take the Odakyu "
     "Romancecar Fujisan from Shinjuku (about 95 minutes) or the Shinkansen to Mishima and the JR Gotemba Line, then the outlets' free shuttle from "
     "Gotemba Station's Otome exit side, stand 2, at :00, :15, :30 and :45."),
    ("When is the best time to see Mt Fuji?",
     "Fuji Safari Park says Mt Fuji is often clear in the morning and in cloud by the afternoon, and that the clearer air of the cold season gives a "
     "better chance of seeing it than summer. The Japan Meteorological Agency's averages for Kawaguchiko agree: about 200 hours of sunshine a month from "
     "December to February, against about 120 in June and September."),
    ("Can I climb Mt Fuji in winter?",
     "No. The official climbing site says all trails to the summit are closed outside the climbing season (usually 1 July or 10 July to 10 September), "
     "and using them is prohibited under the Road Act. Buses still run to the Subaru Line 5th Station in winter unless the road is closed, but its "
     "shops close from January to late March because of snow."),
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
    "about": [{"@type": "Place", "name": "Mount Fuji"}, {"@type": "Place", "name": "Lake Kawaguchi"},
              {"@type": "Place", "name": "Gotemba"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Mt Fuji day trips", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Mt Fuji on one page"),
    ("which-side", "Which side: the Fuji Five Lakes or Gotemba"),
    ("bus", "By highway bus from Busta Shinjuku"),
    ("train", "By train: the Fuji Excursion, or Otsuki and the Fujikyu line"),
    ("fujiq", "Fuji-Q Highland"),
    ("kawaguchiko", "Lake Kawaguchi and the sightseeing buses"),
    ("chureito", "The Chureito Pagoda"),
    ("gotemba", "Gotemba Premium Outlets"),
    ("to-gotemba", "Getting to Gotemba"),
    ("safari", "Fuji Safari Park"),
    ("seeing", "Seeing Mt Fuji, and the weather"),
    ("climbing", "Climbing season basics"),
    ("help", "Help and emergencies"),
    ("plan", "Plan the trip"),
    ("save-offline", "The Shinjuku Station Pocket Guide"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "which-side": "Which side", "bus": "Bus", "train": "Train", "fujiq": "Fuji-Q",
    "kawaguchiko": "Kawaguchiko", "chureito": "Chureito", "gotemba": "Gotemba", "to-gotemba": "To Gotemba",
    "safari": "Safari Park", "seeing": "Seeing Fuji", "climbing": "Climbing", "help": "Help", "plan": "Plan",
    "save-offline": "Pocket Guide", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Bus, train, closures"),
    ("bus", "&#128652;", "Bus", "Busta Shinjuku, 1 h 45"),
    ("train", "&#128645;", "Train", "Fuji Excursion, Otsuki"),
    ("fujiq", "&#127906;", "Fuji-Q Highland", "Closed days, rules"),
    ("kawaguchiko", "&#127748;", "Kawaguchiko", "Lake and buses"),
    ("gotemba", "&#128717;&#65039;", "Gotemba", "Outlets, shuttle"),
    ("safari", "&#129409;", "Safari Park", "Car or Jungle Bus"),
    ("seeing", "&#128507;", "Seeing Fuji", "Best months, weather"),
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
<h2>Mt Fuji on one page</h2>
<ul>
<li><strong>Two sides:</strong> the <strong>Fuji Five Lakes</strong> (Kawaguchiko, Fuji-Q Highland, the Chureito Pagoda) to the north, and <strong>Gotemba</strong> (the outlets, Fuji Safari Park) to the east. A reserved bus links the two in about 1 h 10.</li>
<li><strong>Bus:</strong> from the 4th floor of <strong>Busta Shinjuku</strong>, about 1 h 40 to Fuji-Q Highland and 1 h 45 to Kawaguchiko Station. Reserved seats; book online on Fujikyu&rsquo;s <strong>Fujiyama Connect</strong> (the old booking site has closed).</li>
<li><strong>Train:</strong> the <strong>Fuji Excursion</strong> from Shinjuku (fastest 1 h 53; <strong>no unreserved seats</strong>), or the JR Chuo Line to Otsuki and the Fujikyu line. The Japan Rail Pass does <strong>not</strong> cover the Fujikyu section.</li>
<li><strong>Fuji-Q Highland:</strong> closed 10 December 2026; 13, 14, 20, 21, 27 and 28 January 2027; 4 February 2027. Bag checks, metal detectors and face recognition at the entrance.</li>
<li><strong>Fuji Safari Park:</strong> no entry on foot: your own car, or the park&rsquo;s Jungle Bus. Winter hours 10:00 to 15:30 (admission).</li>
<li><strong>Climbing:</strong> the trails to the summit are closed outside the summer season.</li>
<li><strong>Emergencies:</strong> <strong>110</strong> police, <strong>119</strong> ambulance and fire.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From Fujikyu Bus, the Fujikyu Railway, Fuji-Q Highland, Fuji Safari Park and the official climbing site, checked 2 Dec 2026.</p>
</div>"""

WHICH = """<h2 id="which-side">Which side: the Fuji Five Lakes or Gotemba</h2>
<p>Mt Fuji stands between Yamanashi and Shizuoka. Most day trips from Tokyo go to one of two sides, and each has its own buses and trains from Shinjuku.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Side</th><th>What is there</th><th>From Shinjuku</th><th>Good to know</th></tr></thead>
<tbody>
<tr><td><strong>Fuji Five Lakes</strong> (Kawaguchiko, Fujiyoshida)</td><td>Fuji-Q Highland, Lake Kawaguchi and Oishi Park, the Chureito Pagoda, the sightseeing buses</td><td>Highway bus about 1 h 45; Fuji Excursion from 1 h 53; JR and the Fujikyu line about 2 h</td><td>The busiest side: the town and Fujiyoshida ask visitors to come early, not to park on the roads, and to take rubbish home</td></tr>
<tr><td><strong>Gotemba</strong> (and Susono)</td><td>Gotemba Premium Outlets, Fuji Safari Park</td><td>Odakyu Romancecar Fujisan about 95 min, or a direct bus to the outlets</td><td>Two exits at Gotemba Station: the outlet shuttle and the Safari Park bus leave from different sides</td></tr>
</tbody></table></div>
<ul>
<li><strong>Both in one day:</strong> a reserved highway bus runs from Kawaguchiko Station (stand 6) by Fuji-Q Highland to Gotemba Premium Outlets in about 1 h 10. Departures in the timetable we read: from Kawaguchiko 9:10, 10:10, 12:10 and 15:10; from the outlets 10:40, 12:40, 14:40 and 16:40. You cannot use it only between Kawaguchiko Station and Fuji-Q Highland, or only between Gotemba Station and the outlets. The outlets also list a local route bus from Kawaguchiko Station stand 6 that needs no booking.</li>
</ul>
""" + sources(["bus", "rail", "outlets", "odakyu", "gotembabus", "fed"])

BUS = """<h2 id="bus">By highway bus from Busta Shinjuku</h2>
<ul>
<li><strong>Where:</strong> &ldquo;Buses depart from highway bus terminal on the 4th floor of &lsquo;Busta Shinjuku,&rsquo; which is directly connected to the south exit of Shinjuku Station.&rdquo; Arrivals come in on the 3rd floor. There is a staffed ticket office and ticket machines. Our <a href="/blog/shinjuku-station-guide?src=__SRCQ__">Shinjuku Station guide</a> has the station around it.</li>
<li><strong>How long:</strong> about 1 h 40 to Fuji-Q Highland and 1 h 45 to Kawaguchiko Station (Fuji-Q Highland is the stop before). Fujikyu Bus: times &ldquo;may vary depending on traffic conditions&rdquo;, and if the bus arrives late, the fare is not refunded. Stops on the way can include Hachioji, Sagamiko, Uenohara, Tsuru and Shimoyoshida.</li>
<li><strong>Booking:</strong> all seats are reserved. Bookings open one month before the day and close 10 minutes before departure. Buy your ticket at least 10 minutes before the bus leaves; &ldquo;even if you have a ticket, if you do not arrive at the boarding area by the departure time, your seat may be given to another passenger.&rdquo;</li>
<li><strong>Booking online has moved:</strong> the old booking site (SEKITORI) stopped taking new bookings on 30 September 2026 and closed on 31 October 2026. Fujikyu&rsquo;s online bookings are now on its official portal, <strong>Fujiyama Connect</strong>, which takes same-day bookings up to 10 minutes before departure, with some plans cheaper than at the counter.</li>
<li><strong>Counters:</strong> Busta Shinjuku 5:40 to 23:45, Kawaguchiko Station 6:30 to 19:00, Fuji-Q Highland bus terminal 11:00 to 19:00, Mt. Fuji Station 8:50 to 17:00 (closed 12:00 to 13:00).</li>
<li><strong>Times</strong> (the timetable on the route page on 2 December 2026, which gives no validity dates): from Busta Shinjuku the first bus leaves at <strong>6:45</strong> (Fuji-Q Highland 8:25, Kawaguchiko Station 8:30), then about every 10 minutes until 9:55 and every 10 to 30 minutes through the day; the last leaves at <strong>22:25</strong>. Two early buses run on set days only and are &ldquo;suspended on days when Fuji-Q Highland is closed&rdquo;. Back: the first leaves Kawaguchiko Station at 6:30; in the afternoon about every 10 minutes from 14:00 to 17:40; the last at <strong>20:15</strong>, reaching Busta Shinjuku at 22:00. Fujikyu says timetables and fares can change: check when you book.</li>
<li><strong>Bags:</strong> one piece per person on the rack or under the seat; suitcases go in the hold under the floor, and if the hold is full you cannot take a large bag to your seat. Most buses have a toilet. Fujikyu: &ldquo;credit cards and barcode payments are not accepted for cash payments on board the bus&rdquo;.</li>
<li><strong>Children:</strong> under elementary school age ride without a ticket on a lap, but pay the child fare if they take a seat.</li>
<li><strong>Bad weather:</strong> in heavy snow, typhoons or earthquakes, buses may be paused, changed or cancelled; Fujikyu posts news on its site. Phone: the Fujikyu Call Center <a href="tel:+81555738181">0555-73-8181</a> (8:00 to 18:00) on the route page, <a href="tel:0570022956">0570-022956</a> in the FAQ; the Keio Highway Bus Reservation Center <a href="tel:+81353762222">03-5376-2222</a> (9:00 to 20:00).</li>
<li><strong>From elsewhere in Tokyo:</strong> Fujikyu&rsquo;s route list also has buses to the Kawaguchiko area from Tokyo Station and Ueno (about 130 minutes), Shibuya and Akihabara (about 120), Ikebukuro (about 130), Haneda Airport and Shinagawa (about 180) and Narita Airport (about 220).</li>
<li><strong>Bus and Fuji-Q together:</strong> Fujikyu sells a set, the &ldquo;Toku Q Pack&rdquo;, with the round-trip highway bus and a Fuji-Q Highland One Day Pass.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["bus", "busta"])

TRAIN = """<h2 id="train">By train: the Fuji Excursion, or Otsuki and the Fujikyu line</h2>
<h3>The Fuji Excursion from Shinjuku</h3>
<p>The Fuji Excursion (Fuji Kaiyu) is a JR East and Fujikyu through train: four round trips a day from Shinjuku (some from Chiba), plus one more at busy times, running straight through to Kawaguchiko. Between Shinjuku and Otsuki it is coupled to a Kaiji or Azusa. Fastest from Shinjuku to Kawaguchiko: <strong>1 h 53</strong>. It also stops at Shimoyoshida (for the Chureito Pagoda) and at Fuji-Q Highland, two or three minutes before Kawaguchiko.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Train</th><th>Leaves</th><th>Weekdays</th><th>Sat, Sun, holidays</th></tr></thead>
<tbody>
<tr><td><strong>3</strong> to Kawaguchiko</td><td>Shinjuku 7:30</td><td>9:28</td><td>9:28</td></tr>
<tr><td><strong>7</strong> to Kawaguchiko</td><td>Shinjuku 8:30</td><td>10:26</td><td>10:26</td></tr>
<tr><td><strong>81&#9733;</strong> to Kawaguchiko</td><td>Shinjuku 9:02</td><td>&ndash;</td><td>11:15</td></tr>
<tr><td><strong>11</strong> to Kawaguchiko</td><td>Shinjuku 9:30</td><td>11:28</td><td>11:28</td></tr>
<tr><td><strong>15</strong> to Kawaguchiko</td><td>Shinjuku 10:30</td><td>12:24</td><td>12:24</td></tr>
<tr><td><strong>93&#9733;</strong> to Kawaguchiko</td><td>Shinjuku 11:34</td><td>13:31</td><td>&ndash;</td></tr>
<tr><td><strong>32</strong> to Shinjuku</td><td>Kawaguchiko 14:08</td><td>16:08</td><td>16:06</td></tr>
<tr><td><strong>36</strong> to Shinjuku</td><td>Kawaguchiko 14:58</td><td>16:59</td><td>16:58</td></tr>
<tr><td><strong>94&#9733;</strong> to Shinjuku</td><td>Kawaguchiko 15:39</td><td>17:45</td><td>&ndash;</td></tr>
<tr><td><strong>78&#9733;</strong> to Shinjuku</td><td>Kawaguchiko 16:12</td><td>&ndash;</td><td>18:29</td></tr>
<tr><td><strong>44</strong> to Shinjuku</td><td>Kawaguchiko 16:48</td><td>18:48</td><td>18:46</td></tr>
<tr><td><strong>48</strong> to Shinjuku</td><td>Kawaguchiko 17:41</td><td>19:48</td><td>19:40</td></tr>
</tbody></table></div>
<ul>
<li>Arrival times in the table; the timetable is the one from 14 March 2026. &#9733; = set dates only: 93 and 94 on weekdays from 22 October to 29 December and 12 January to 26 February; 81 and 78 on Saturdays and holidays from 24 October to 28 February, and on 30 and 31 December.</li>
<li><strong>No unreserved seats:</strong> &ldquo;富士回遊号では自由席の設定はありません&rdquo; (the Fuji Excursion has no unreserved seats). You buy either a reserved-seat express ticket or a seat-unspecified ticket (a date and a section, no seat), and a fare ticket as well.</li>
<li><strong>On sale</strong> from 10:00 one month before the day: at JR East ticket offices and machines, on eki-net and JR East&rsquo;s train reservation site for visitors, at travel agents and at the Fujikyu stations Kawaguchiko, Fuji-Q Highland, Mt. Fuji, Shimoyoshida and Tsuru Bunka Daigaku-mae. Between Kawaguchiko and Mt. Fuji a plain ticket lets you use a free seat.</li>
</ul>
<h3>The JR Chuo Line to Otsuki, then the Fujikyu line</h3>
<ul>
<li>Fuji-Q Highland and the Fujikyu Railway: take the JR Chuo Line and change at <strong>Otsuki</strong> to the Fujikyu line; from Shinjuku about <strong>2 hours</strong> by rail. Fuji-Q Highland: &ldquo;no booking needed, no traffic jams&rdquo;. We could not read JR East&rsquo;s own Chuo Line times, so check them for your day.</li>
<li><strong>From Otsuki</strong> (timetable from 14 March 2026): the first train for Kawaguchiko leaves at 6:32, the last at 23:10. <strong>From Kawaguchiko</strong> to Otsuki: first 5:18, last 22:10.</li>
<li><strong>Fujisan Express:</strong> the Fujikyu line&rsquo;s own limited express between Otsuki and Kawaguchiko. Car 3 is unreserved; cars 1 (the observation car) and 2 are reserved and need a seat ticket as well as the fare and the express ticket.</li>
<li><strong>IC cards</strong> work on the Fujikyu line; the IC fare differs from the ticket fare by a few yen.</li>
<li><strong>Daily through trains:</strong> two a day each way between Tokyo and Kawaguchiko, and one between Takao and Kawaguchiko (times differ on weekends).</li>
<li><strong>Thomas Land train:</strong> the Fujikyu Railway&rsquo;s &ldquo;Thomas Land 25th Anniversary Train&rdquo; is out of service for inspections from 29 November 2026 to 12 March 2027 (planned); regular trains run instead.</li>
</ul>
<h3>The Japan Rail Pass</h3>
<ul>
<li>&ldquo;When using a private railway, the fare and fee for the section used must be paid.&rdquo; The pass site lists the Fuji Excursion among JR trains running through onto non-JR lines: <strong>the Otsuki &ndash; Kawaguchiko section (Fujikyu Railway) must be paid separately</strong>.</li>
<li>&ldquo;The PASS itself does not guarantee you a seat. If you want to use a reserved seat, be sure to book a reserved seat ... some trains do not have non-reserved seats.&rdquo; The Fuji Excursion is one of them.</li>
<li>The Odakyu line towards Gotemba is not covered either (see Getting to Gotemba).</li>
</ul>
""" + sources(["rail", "fujiq", "jrp"], "We could not read JR East&rsquo;s own pages; the Fuji Excursion facts above are the Fujikyu Railway&rsquo;s and the Japan Rail Pass site&rsquo;s.")

FUJIQ = """<h2 id="fujiq">Fuji-Q Highland</h2>
<p>An amusement park at the foot of Mt Fuji, by Fuji-Q Highland Station on the Fujikyu line and the stop before Kawaguchiko on the Shinjuku bus. Highway buses stop at the bus terminal in the car park of the Highland Resort Hotel &amp; Spa next door; local buses stop near Fuji-Q Highland Station.</p>
<h3>Entry and tickets</h3>
<ul>
<li><strong>Entry is free; rides are paid.</strong> Fuji-Q Highland: &ldquo;富士急ハイランドは入園無料です&rdquo; (free to enter). You apply for a free admission ticket at the ticket windows or online, and every ride needs a ride ticket (from the machines in the park) or a pass.</li>
<li><strong>One Day Pass:</strong> unlimited rides for the day; the price depends on the date (the park publishes a price list for each month). Some rides are not covered by it. &ldquo;Refunds, changes to the number of people, and age categories cannot be made after purchase.&rdquo;</li>
<li><strong>Other passes:</strong> an Afternoon Pass (from 13:00); a Thomas Land Pass for its 12 rides; a Sunset Night Pass, sold on the day from 16:00 at the park only, on days the park stays open after 19:00; and a virtual-queue add-on to the One Day Pass (&ldquo;Bunshin-kun&rdquo;), in limited numbers. The One Day Pass with priority admission (sold online only) is <strong>not sold from December 2026 to 5 February 2027</strong>.</li>
<li><strong>Paying:</strong> the ticket windows take cash, the main international cards and code payments; the touch-screen ride ticket machines take cash (not at ZOKKON), cards and code payments; the button machines and the Thomas Land machines take cash and transport IC cards such as Suica and PASMO.</li>
<li>&ldquo;Tickets prices are subject to change without notice.&rdquo;</li>
</ul>
<h3>Winter 2026/27: hours and closed days</h3>
<div class="ps-warn"><strong class="h">Closed days, checked 2 December 2026</strong>
<p><strong>December 2026:</strong> Thursday 10 December. <strong>January 2027:</strong> 13, 14, 20, 21, 27 and 28 January. <strong>February 2027:</strong> 4 February.</p>
<p>Ride closures: the <strong>Ferris wheel</strong> from 9 November 2026 to 31 January 2027 (renewal works); <strong>Tentekomai</strong> from 5 October 2026 to late July 2027 (planned; building works for a new ride); <strong>Red Tower</strong> for the time being. Rides and park days change: check the park&rsquo;s own calendar for your date before you go.</p></div>
<ul>
<li><strong>December 2026 hours:</strong> weekdays 10:00 to 17:00; Saturdays and Sundays 5&ndash;6, 12&ndash;13 and 19&ndash;20 December 9:00 to 18:00; 26 to 30 December 9:00 to 19:00; 31 December 9:00 to 1:00 the next morning. Ride closures are listed day by day on the park&rsquo;s calendar.</li>
<li><strong>Weather:</strong> &ldquo;Management of Attraction, holding of events, etc. may be partially changed or canceled at any time without prior notice due to season, weather and other circumstances.&rdquo; One Day Passes are not refunded when rides stop.</li>
<li><strong>Coming in 2027:</strong> a large splash coaster next to Eejanaika, opening planned for summer 2027.</li>
<li><strong>Seasonal:</strong> Thomas Land Christmas 2026 runs from 2 November 2026 to 11 January 2027. In La Ville de Gaspard et Lisa, the characters&rsquo; greetings are planned on the 2nd and 4th Saturday of each month.</li>
</ul>
<h3>The rules at the gate and on the rides</h3>
<ul>
<li><strong>Bag checks and metal detectors</strong> for everyone at the entrance.</li>
<li><strong>Face recognition:</strong> &ldquo;当園への入園、アトラクションの利用時には、顔認証が必要となります(但し、幼児を除く)&rdquo; (face recognition is needed to enter the park and to use the rides, except infants).</li>
<li><strong>Resold tickets are not valid.</strong> No filming while riding (a few rides excepted), no drones, no food or drink on the rides. &ldquo;Children under 7 years old must be accompanied by a junior high school student or above.&rdquo;</li>
<li>On the big coasters: &ldquo;Please leave all your baggage in the locker provided at the platform before boarding.&rdquo; On Eejanaika you take off your shoes.</li>
</ul>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Coaster</th><th>Height</th><th>Age</th><th>The park&rsquo;s figures</th></tr></thead>
<tbody>
<tr><td><strong>Fujiyama</strong></td><td>110 cm and up; under 130 cm with someone of junior high school age or older</td><td>Up to 64</td><td>2,045 m of track, 79 m high, 130 km/h</td></tr>
<tr><td><strong>Takabisha</strong></td><td>125 cm and up</td><td>Up to 54</td><td>A 121-degree drop</td></tr>
<tr><td><strong>Eejanaika</strong></td><td>125 to 200 cm</td><td>Up to 54</td><td>14 rotations; shoes off</td></tr>
<tr><td><strong>ZOKKON</strong></td><td>120 to under 195 cm</td><td>Up to 64</td><td>&ndash;</td></tr>
</tbody></table></div>
<p>None of the four takes wheelchair users or pregnant riders.</p>
<h3>Lockers, cash and Wi-Fi</h3>
<ul>
<li><strong>Lockers:</strong> about 700 coin lockers in the park, small to extra large, cash and cashless.</li>
<li><strong>ATMs:</strong> Seven Bank ATMs in the Food Stadium and in the 7-Eleven in the park, and a foreign currency exchange machine in the 7-Eleven.</li>
<li><strong>Wi-Fi:</strong> &ldquo;FUJIYAMA Wi-Fi&rdquo; around the 1st and 2nd entrances, 60 minutes a session, up to 7 times a day.</li>
<li><strong>First aid:</strong> an aid room at the information by Fujiyama (a nurse is not always there) and AEDs around the park.</li>
</ul>
""" + sources(["fujiq", "bus"])

KAWAGUCHIKO = """<h2 id="kawaguchiko">Lake Kawaguchi and the sightseeing buses</h2>
<p>Kawaguchiko Station, at the end of the Fujikyu line (857 m above sea level), is the hub for the lakes. The Fujikawaguchiko Tourist Information Center is in front of it.</p>
<h3>The sightseeing buses from Kawaguchiko Station</h3>
<ul>
<li><strong>Red Line</strong> (the north shore of Lake Kawaguchi: Oishi Park, the Kawaguchiko Muse Museum): every 15 minutes from 9:00 to 17:45. It reaches the ropeway and pleasure boat stop 11 minutes later and the Oishi Park stop (&ldquo;Kawaguchiko Natural Living Center&rdquo;) 27 minutes later; the last bus back from Oishi Park leaves at 18:27.</li>
<li><strong>Green Line</strong> (Lake Saiko, Aokigahara Forest, Narusawa Ice Cave): every 30 minutes from 9:10 to 16:40.</li>
<li><strong>Blue Line</strong> (Lake Shoji, Lake Motosu): 9:35, 10:35, 11:35, 13:35 and 15:35.</li>
<li><strong>Fujikko-go</strong> (Fuji-Q Highland, Mt. Fuji Station, Oshino Hakkai, Lake Yamanaka): 11 times a day from Kawaguchiko Station, first 6:50, last 17:15.</li>
<li>&ldquo;No reservation is required as it is a regularly scheduled local bus&rdquo;; fares go by zone. Suica, PASMO, ICOCA and the other main IC cards work: touch in when you board and when you get off. Special timetables may run on some days, such as over New Year.</li>
<li><strong>Passes:</strong> a 1-day and a 2-day pass for the sightseeing buses (at the Kawaguchiko Station counter, on the bus for the 1-day pass, or online); the 2-day <strong>Mt. Fuji &amp; Fuji Five Lakes Passport</strong>, which adds the local buses and the Fujikyu line between Kawaguchiko and Shimoyoshida (a version covers the whole Fujikyu line), but not the highway buses or the climbing buses; and the <strong>Mt. Fuji Pass</strong>, for visitors from abroad only (passport needed), whose page says its details are &ldquo;current as of November 2024&rdquo;: ask at the counter.</li>
</ul>
<h3>Oishi Park and the lakeside</h3>
<ul>
<li><strong>Oishi Park</strong>, on the north shore, looks across the lake to Mt Fuji, with a flower path about 350 m long (lavender in early summer, red kochia in autumn). Always open, no entry fee. By the Red Line, about 30 minutes to the &ldquo;Kawaguchiko Natural Living Center&rdquo; stop.</li>
<li><strong>Crowds:</strong> on 13 October 2026 the town&rsquo;s tourism federation posted an important notice: very heavy crowds around Oishi Park, with severe congestion on the roads and in the car parks. It asks drivers not to park on the roads or at nearby shops without permission.</li>
<li><strong>Manners</strong> (the tourism federation): some places have few bins, so take your rubbish home; do not go onto private land, do not make noise early in the morning or late at night, and do not fly drones without permission. For photos, do not block paths, mind passers-by with tripods, and try early mornings and weekday mornings, when there are fewer people. It suggests the sightseeing buses and rental bikes.</li>
<li><strong>Events:</strong> the Fuji-san Marathon on 12 and 13 December 2026, with road closures; the winter fireworks (&ldquo;冬花火&rdquo;) at Oike Park, 20:00 to 20:20, on Saturdays and Sundays from 23 January to 21 February 2027 and on 23 February, with traffic restrictions.</li>
<li><strong>Staying the night:</strong> from 1 April 2027, Fujikawaguchiko Town plans an accommodation tax per person per night, at any age.</li>
</ul>
""" + sources(["sight", "fed", "town", "bus"])

CHUREITO = """<h2 id="chureito">The Chureito Pagoda (Arakurayama Sengen Park)</h2>
<p>Fujiyoshida&rsquo;s official tourism guide: from the observation deck at the top of <strong>398 steps</strong> you see the town below and the symmetrical Mt Fuji beyond. The park is in Fujiyoshida, open 24 hours, with toilets. In December, January and February the pagoda is lit from 16:00 to 21:50 (times may change).</p>
<ul>
<li><strong>Getting there:</strong> from <strong>Shimoyoshida Station</strong> on the Fujikyu line (the Fuji Excursion stops there). Fujiyoshida&rsquo;s guide says about 25 minutes on foot to the pagoda; the Fujikyu Railway says about 30 minutes following the signs.</li>
<li><strong>Do not drive up to the pagoda:</strong> &ldquo;visitors are very numerous, so please do not drive up to the square in front of the pagoda&rdquo; (Fujiyoshida&rsquo;s guide, translated). The roads round the park are narrow and coaches cannot reach it: tour groups get on and off at Shimoyoshida Station and must not park there.</li>
<li><strong>Parking costs money</strong> since 1 April 2025. Fujiyoshida City made the car parks paid because of overtourism: traffic jams from the surge in cars, and littering. There are four car parks; one of them is closed during the spring traffic restrictions.</li>
<li><strong>Shimoyoshida Tourist Information Centre:</strong> 7 minutes on foot from Shimoyoshida Station; September to May 9:00 to 17:00, June to August 9:30 to 18:00; closed 31 December to 2 January (3 January 10:00 to 15:00); no toilet there.</li>
</ul>
""" + sources(["fyguide", "fycity", "rail"])

GOTEMBA = """<h2 id="gotemba">Gotemba Premium Outlets</h2>
<ul>
<li><strong>Hours:</strong> &ldquo;Mar.-Nov. 10:00AM-8:00PM / Dec.-Feb. 10:00AM-7:00PM (Vary by season)&rdquo;. About 290 stores.</li>
<li><strong>Closed one day a year.</strong> The outlets&rsquo; page says &ldquo;The next closing day is scheduled for February 25, 2027&rdquo;; the data behind the page says the third Thursday in February, which would be 18 February 2027. Check before you go in February.</li>
<li><strong>Tax-free, in the outlets&rsquo; own words:</strong> &ldquo;As of November 1, 2026, Japan&rsquo;s Tax-Free Shopping System has switched to a refund method. Pay the tax-inclusive price at the time of purchase and complete Customs procedures at the airport or seaport upon departure from Japan. After Customs confirms that the purchased items are being taken out of Japan, an amount equivalent to the consumption tax will be refunded.&rdquo; There is a minimum spend at one store on one day, and &ldquo;You must depart Japan and complete Customs procedures within 90 days of purchase.&rdquo;</li>
<li><strong>Cash:</strong> Seven Bank ATMs (&ldquo;International cards are acceptable&rdquo;) in the West Zone 7-Eleven, in the East Zone near Swarovski and in Hill Side; currency exchange machines, one in front of the Gotemba Official Tourist Information desk in the East Zone Food Bazaar.</li>
<li><strong>Services:</strong> an Information Center in the West Zone and a Welcome Center by the Hill Side bus rotary; free Wi-Fi (&ldquo;PO Wi-Fi&rdquo;) in all areas; coin lockers (West Zone next to Gap, Hill Side near Tully&rsquo;s), including extra large; taxis from the West Zone and Hill Side bus terminals; and free telephone interpreting in English and other languages at any store.</li>
</ul>
""" + sources(["outlets"]) + "\n" + ar_box("arigato-mt-fuji-gotemba", "Food tours in Gotemba", [("gotemba-zen-tour", "/images/gotemba-fuji-view-800.webp", "Snow-capped Mt Fuji above the houses of Gotemba", "Zen experience and local food", "Daytime, weekdays, with a local guide"), ("gotemba-izakaya-tour", "/images/gotemba-izakaya-toast-800.webp", "Glasses raised in a toast at an izakaya table, hands only", "Izakaya hopping", "Evening, Mondays and Tuesdays, with a local guide")])

TO_GOTEMBA = """<h2 id="to-gotemba">Getting to Gotemba</h2>
<h3>Direct buses to the outlets</h3>
<ul>
<li>The outlets list direct buses from <strong>Busta Shinjuku</strong> (Odakyu Highway Bus and JR Bus; &ldquo;全便予約制&rdquo;, all reserved), <strong>Tokyo Station</strong> Yaesu South Exit and <strong>Ueno Station</strong> Iriya Exit (JR Bus), <strong>Shibuya</strong> Mark City, <strong>Ikebukuro</strong> West Exit (web booking only), <strong>Shinagawa</strong> Konan Exit (&ldquo;Operate on Saturdays, Sundays and holidays ONLY&rdquo;), Yokohama YCAT, Mishima Station, and route buses from Hakone-Yumoto and Gora. Several say tickets cannot be bought at the outlets&rsquo; information centre: book with the bus company.</li>
</ul>
<h3>By train: the Odakyu Romancecar &ldquo;Fujisan&rdquo;</h3>
<ul>
<li>The outlets: Shinjuku &rarr; Odakyu limited express Romancecar &ldquo;Mt.Fuji&rdquo; (Fujisan), <strong>about 95 minutes</strong> &rarr; Gotemba &rarr; the free shuttle bus.</li>
<li><strong>Times</strong> (Odakyu&rsquo;s weekday timetable from 14 March 2026): Fujisan 1 leaves Shinjuku 6:40 (Gotemba 8:13), Fujisan 3 at 10:40 (12:24), Fujisan 5 at 14:40 (16:21). Back, Fujisan 2 leaves Gotemba at 8:48. We could not read the afternoon trains back or the weekend times reliably from Odakyu&rsquo;s timetable, so we do not print them: check Odakyu&rsquo;s timetable for your day.</li>
<li><strong>Tickets:</strong> &ldquo;To ride the Romancecar, you&rsquo;ll need both a limited express ticket and a regular fare ticket.&rdquo; Odakyu&rsquo;s English site: limited express tickets for sections including Matsuda, Suruga-Oyama and Gotemba on the JR Gotemba Line are &ldquo;available ONLY via e-Romancecar&rdquo;. IC cards such as PASMO cannot be used across the Odakyu line and the JR Gotemba Line.</li>
<li><strong>Japan Rail Pass:</strong> the pass site lists the Fujisan among trains running onto non-JR lines; the Odakyu section from Shinjuku to Matsuda must be paid.</li>
</ul>
<h3>By Shinkansen and the JR Gotemba Line</h3>
<ul>
<li>The outlets&rsquo; route from Tokyo Station: the Shinkansen to <strong>Mishima</strong> (about 60 minutes), the JR Tokaido Line to Numazu (6 minutes) and the JR Gotemba Line to Gotemba (36 minutes on the English page, about 33 on the Japanese page), then the shuttle.</li>
</ul>
<h3>Gotemba Station: which exit for which bus</h3>
<ul>
<li><strong>To the outlets:</strong> the free shuttle leaves from the <strong>Otome exit</strong> side (乙女口), the Hakone-Otome-guchi bus rotary, <strong>stand 2</strong>, at :00, :15, :30 and :45 each hour, from 30 minutes before opening to 30 minutes before closing. Back from the outlets (West Zone bus rotary, stand 1) at :10, :25, :40 and :55, until 40 minutes after closing. About 15 minutes (Japanese page) or 20 minutes (English page). &ldquo;満員の際はご乗車いただけません&rdquo; (no boarding when full), and it is not for trips only between the station and the Gotemba interchange.</li>
<li><strong>To Fuji Safari Park:</strong> the route bus leaves from the <strong>Fujisan exit</strong> side (富士山口), <strong>stand 4</strong> (see Fuji Safari Park below).</li>
<li><strong>At the station:</strong> JR Central&rsquo;s ticket office is open 6:30 to 21:00. Fujikyu Bus has a ticket office at Gotemba Station that sells its passes and the Safari Park set ticket. We could not confirm coin lockers or a tourist information centre at the station from an official page; the Gotemba Official Tourist Information desk we found is in the outlets&rsquo; East Zone.</li>
</ul>
""" + sources(["outlets", "odakyu", "jrp", "jrc", "gotembabus", "safari"])

SAFARI = """<h2 id="safari">Fuji Safari Park</h2>
<p>A drive-through safari park in Susono, on the Shizuoka side of Mt Fuji, at about 850 m.</p>
<div class="ps-warn"><strong class="h">You cannot walk in</strong>
<p>Fuji Safari Park: &ldquo;徒歩での入園手続きはできません&rdquo; (you cannot check in on foot). Drivers check in from the car at the entrance toll gate. If you come by route bus or taxi, check in at the information desk beside the toll gate, then see the Safari Zone from the park&rsquo;s <strong>Jungle Bus</strong>. Open cars, canvas tops, trucks, cars with 10 cm or less ground clearance and motorcycles must use the Jungle Bus or the other park buses too.</p></div>
<ul>
<li><strong>Hours</strong> (admission): 11 March to 31 October 9:00 to 16:30; November 9:00 to 15:30; <strong>1 December to 10 March 10:00 to 15:30</strong>. &ldquo;Opening hours may be subject to change without notice.&rdquo; No regular closing day is given.</li>
<li><strong>Snow:</strong> in typhoons or heavy snow the park may open late, close early or close for the day. It faces the Pacific side of Mt Fuji and gets little snow even in winter, but snow can still close it: the park asks you to phone <a href="tel:+81559981313">055-998-1313</a> before setting out. It is colder than the plains, and for a few days after snowfall cars need studless tyres or chains.</li>
<li><strong>Tickets:</strong> adults (high school and older), children (4 to junior high school) and seniors (65 and over) pay different prices; children 3 and under go in without a ticket. A free &ldquo;My SAFARI&rdquo; membership gives a lower price on an e-ticket bought before you arrive. No re-entry. Parking costs nothing. At the entrance toll booths cards are accepted, but not electronic money or code payments.</li>
<li><strong>The Jungle Bus:</strong> about 50 minutes; no windows but a steel mesh, through which you can feed the lions, bears and the animals in the herbivore area. Every 20 to 30 minutes on weekdays and every 10 minutes at weekends and on holidays. About 10% of seats are sold ahead on My SAFARI (until noon the day before) and about 90% on the day after you enter. &ldquo;Bus tickets can be sold out early in the day on weekends or national holidays.&rdquo; It runs in the rain, and rain blows in.</li>
<li><strong>In your own car:</strong> &ldquo;Lock your doors. Do not leave your vehicle or open your window or sunroof under any circumstances.&rdquo; &ldquo;Do not show or give any food to the animals.&rdquo; &ldquo;In case of emergency ... use the horn to attract a ranger&rsquo;s attention.&rdquo; &ldquo;Use the restroom before entering the Safari Zone.&rdquo; No pets anywhere in the park. The drive takes about 50 minutes. A Safari Navigation Car can be hired, but only with someone on board who understands Japanese.</li>
<li><strong>Walking Safari:</strong> late March to the end of November only, and it may be cancelled in bad weather.</li>
<li><strong>Route bus from Gotemba Station</strong> (Fujisan exit, stand 4; take a bus for 十里木, ぐりんぱ or イエティ): daily at 9:00, 11:00, 12:30, 13:55 and 15:00, 34 minutes to the park. Back from the park at 10:39, 12:04, 13:39, 15:04, 16:44 and 18:49. From Mishima Station South Exit at 9:10 and 10:10; back at 13:30, 16:30 and 18:20. The park: times may change by season.</li>
<li><strong>Bus and entry together:</strong> Fujikyu Bus sells a set ticket with park admission and the round-trip route bus from Gotemba Station, Mishima Station or Fuji Station; the Jungle Bus costs extra.</li>
</ul>
""" + sources(["safari", "gotembabus"])

CARS_INTRO = """<p>Driving yourself? The Safari Zone&rsquo;s drive-through route and the lakes are easiest by car. Fuji Safari Park asks for studless tyres or chains for a few days after snow, and Fujiyoshida asks visitors not to drive up to the Chureito Pagoda.</p>"""

SEEING = """<h2 id="seeing">Seeing Mt Fuji, and the weather</h2>
<ul>
<li><strong>Mornings and winter:</strong> Fuji Safari Park: &ldquo;朝はキレイに見えていても、午後には雲の中&rdquo; (often clear in the morning and in cloud by the afternoon); in the cold season the air is clearer, so the chance of seeing Mt Fuji is higher than in summer.</li>
<li><strong>The town&rsquo;s photo advice:</strong> sunrise and dusk for the light, and early mornings and weekday mornings for fewer people.</li>
<li><strong>Live cameras:</strong> the official climbing site lists official live cameras (Fujiyoshida, Lake Tanuki, Shimizu Port, Fujinomiya), and Fujikawaguchiko Town lists a Mt Fuji live camera: worth a look on the morning you go.</li>
</ul>
<p>The Japan Meteorological Agency&rsquo;s averages for its Kawaguchiko station (860 m, 1991 to 2020). Background figures, not a forecast:</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Month</th><th>Average</th><th>Daily low</th><th>Daily high</th><th>Sunshine</th><th>Snowfall</th></tr></thead>
<tbody>
<tr><td><strong>December</strong></td><td>2.3 &deg;C</td><td>&minus;2.9 &deg;C</td><td>8.5 &deg;C</td><td>200 h</td><td>7 cm</td></tr>
<tr><td><strong>January</strong></td><td>&minus;0.4 &deg;C</td><td>&minus;5.7 &deg;C</td><td>5.5 &deg;C</td><td>212 h</td><td>37 cm</td></tr>
<tr><td><strong>February</strong></td><td>0.6 &deg;C</td><td>&minus;4.8 &deg;C</td><td>6.6 &deg;C</td><td>191 h</td><td>28 cm</td></tr>
<tr><td><strong>March</strong></td><td>4.2 &deg;C</td><td>&minus;1.3 &deg;C</td><td>10.5 &deg;C</td><td>&ndash;</td><td>20 cm</td></tr>
<tr><td><strong>July</strong></td><td>21.9 &deg;C</td><td>&ndash;</td><td>27.2 &deg;C</td><td>&ndash;</td><td>&ndash;</td></tr>
<tr><td><strong>August</strong></td><td>22.5 &deg;C</td><td>&ndash;</td><td>28.1 &deg;C</td><td>&ndash;</td><td>&ndash;</td></tr>
</tbody></table></div>
<ul>
<li><strong>Clouds:</strong> sunshine averages about 123 hours in June and in September, against about 200 a month from December to February; the average cloud cover in January and December is about 4 tenths of the sky, against 8.5 in June.</li>
<li><strong>Snow:</strong> about 9 to 10 days with snow a month from January to March, and 5 in December; the average deepest snow is about 25 cm in January and February. Rain falls most in September and October.</li>
<li><strong>Gotemba</strong> (472 m) is milder: averages of 2.7 &deg;C in January and 5.2 &deg;C in December, with a lot more rain over the year than Kawaguchiko.</li>
<li><strong>What to wear:</strong> we found no official clothing advice for day trips to the lakes. Our <a href="/blog/japan-travel-packing-guide?src=__SRCQ__">Japan travel and packing guide</a> has a section on winter.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["jma", "safari", "fed", "climb"])

CLIMBING = """<h2 id="climbing">Climbing season basics</h2>
<ul>
<li><strong>Closed now:</strong> on 2 December 2026 the official climbing site said: &ldquo;Mt. Fuji is currently closed. The 2026 Climbing Season has ended.&rdquo; The Yoshida, Subashiri, Gotemba and Fujinomiya trails are closed from the 5th station to the summit in winter.</li>
<li><strong>The season</strong> (&ldquo;typically&rdquo;): the Yoshida and Subashiri trails 1 July to 10 September; the Gotemba and Fujinomiya trails 10 July to 10 September. &ldquo;Outside of the climbing season, all trails to the summit of Mt. Fuji are closed&rdquo;, and using them is prohibited under the Road Act, with penalties.</li>
<li><strong>In season:</strong> a hiking fee on all trails, booking or registration through the official web system (not a mountain hut booking), and no setting off between 14:00 and 3:00 the next morning unless you stay at a mountain hut.</li>
<li><strong>Why not off-season:</strong> the first-aid centres, toilets and huts are closed in winter, there is almost no phone signal once the season ends, and the summit is below &minus;10 &deg;C from November to April.</li>
<li><strong>The Subaru Line 5th Station</strong> (no climbing needed): the direct bus from Shinjuku runs only in summer, but buses via Fuji-Q Highland and Kawaguchiko Station run outside summer too, &ldquo;depending on road conditions on the Fuji Subaru Line&rdquo;. The 5th Station&rsquo;s shops are closed from January to late March because of snow. The road&rsquo;s own winter hours could not be confirmed.</li>
</ul>
""" + sources(["climb", "fifth", "fyguide"])

HELP = """<h2 id="help">Help and emergencies</h2>
<ul>
<li><strong>Emergency:</strong> <a href="tel:119">119</a> for an ambulance or fire, <a href="tel:110">110</a> for the police. The <strong>Japan Visitor Hotline</strong>, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours in English, Chinese and Korean.</li>
<li><strong>Fujikawaguchiko Tourist Information Center</strong>, in front of Kawaguchiko Station: 9:00 to 17:00, open every day, English spoken, free Wi-Fi, <a href="tel:+81555726700">0555-72-6700</a>. Maps, pamphlets and help with the sightseeing and route buses.</li>
<li><strong>Kawaguchiko Station:</strong> ticket windows 6:30 to 22:00 according to the tourism federation (the Fujikyu Railway says the hours changed and lists them separately: check on the day). Free Wi-Fi in the waiting rooms of Kawaguchiko and Mt. Fuji stations (two 15-minute sessions a day on an undated page).</li>
<li><strong>Cash:</strong> the only ATMs we could confirm on official pages are inside Fuji-Q Highland and at Gotemba Premium Outlets (Seven Bank). Bring enough yen for the lakes.</li>
<li><strong>Buses:</strong> the Fujikyu Call Center <a href="tel:+81555738181">0555-73-8181</a> (8:00 to 18:00); the sightseeing buses <a href="tel:+81555726877">0555-72-6877</a> (9:00 to 17:30).</li>
<li><strong>Volcano news:</strong> after an earthquake in Yamanashi on the night of 26 June 2026, posts linking it to an eruption of Mt Fuji spread online. The town&rsquo;s tourism federation called them unfounded and quoted the Japan Meteorological Agency: no signs of increased volcanic activity. On 2 December 2026, Mt Fuji was not on JMA&rsquo;s list of volcanoes with warnings.</li>
</ul>
""" + sources(["basics", "fed", "rail", "fujiq", "outlets", "bus", "sight", "jma"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Most Mt Fuji day trips start at Shinjuku: our <a href="/blog/shinjuku-station-guide?src=__SRCQ__">Shinjuku Station guide</a> has the exits, Busta Shinjuku and the platforms, and the <a href="/shinjuku-pocket?src=__SRCQ__">Shinjuku Station Pocket Guide</a> has the same on your phone, offline. Coming from Tokyo Station? See our <a href="/blog/tokyo-station-guide?src=__SRCQ__">Tokyo Station guide</a>. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Shinjuku Station Pocket Guide: no app, works offline</h3>
<p>Your day trip to Mt Fuji starts at Shinjuku: the exits, the way to Busta Shinjuku, the platforms and the lockers, on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/shinjuku-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Shinjuku Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 2 December 2026 against Fujikyu Bus, the Fujikyu Railway, Fuji-Q Highland, the Japan Rail Pass site, Busta Shinjuku, Fujikawaguchiko Town and its tourism federation, Fujiyoshida City and its official tourism guide, Gotemba Premium Outlets, Odakyu, JR Central, Fuji Safari Park, the official Mt. Fuji climbing site, the Fuji 5th Station Tourism Association and the Japan Meteorological Agency. Where the official sources differ (the outlets&rsquo; closing day, the shuttle and Gotemba Line journey times, Fujikyu&rsquo;s phone numbers, the walk to the Chureito Pagoda) we give both. Where an official page did not tell us something (JR East&rsquo;s own Chuo Line times, Odakyu&rsquo;s afternoon and weekend Fujisan times, lockers or a tourist desk at Gotemba Station, the Subaru Line&rsquo;s winter hours) we say so instead of guessing. We give no prices: they change, and the operators&rsquo; own pages show them. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>2 Dec 2026:</strong> first version: which side to visit, the bus and trains from Shinjuku, Fuji-Q Highland, Lake Kawaguchi, the Chureito Pagoda, Gotemba Premium Outlets and how to get there, Fuji Safari Park, seeing Mt Fuji and the weather, climbing season basics, and help.</li>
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
    + _card("Shinjuku Station Guide 2026", "Which exit, Busta Shinjuku, the platforms, lockers and the day trips from Shinjuku.", "/blog/shinjuku-station-guide", "Station Guide")
    + _card("Japan Travel &amp; Packing Guide 2026", "What to pack, entry rules, money, transport and etiquette for a first trip.", "/blog/japan-travel-packing-guide", "Destination Guide")
    + _card("Japan 7-Day Itinerary on a Budget", "Tokyo and Kyoto in a week, day by day, with what it costs.", "/blog/japan-7-day-itinerary-budget", "Itinerary")
    + '    </div>\n</div>')


# ---- tours box: a search for Mt Fuji day trips (partner D7IXONS, its own cmp so clicks can be told apart), copied from w112.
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

GYG_Q = "mt fuji day trip from tokyo"
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Mt Fuji day tours from Tokyo")
           .replace("__BLURB__", "Guided day trips to Mt Fuji from Tokyo, as listed by our partner. Check what is included, the meeting point and the pick-up before you book.")
           .replace("__MORE__", "See more Mt Fuji day trips from Tokyo")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w112's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load. Each link is a search for what it names.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Fuji-Q Highland tickets and tours", "fuji q highland"),
             ("Lake Kawaguchi tours", "lake kawaguchi tour"),
             ("Gotemba Premium Outlets bus tours", "gotemba premium outlets bus")]
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">Popular around Mt Fuji</strong> (partner link): %s</p>') % (
    GYG_PICKS_PID, " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-%s-%d" % (quote(q), GYG_PARTNER, SLUG, n)), lab)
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
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published December 2, 2026 · Last updated December 2026 · Facts checked 2 Dec 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    WARN_CSS,
    '<p>Mt Fuji is about two hours from Shinjuku by bus or train, close enough for a day trip. '
    'This guide puts the official answers in one place: which side of the mountain to go to, the bus and trains from Shinjuku and how to book them, '
    'Fuji-Q Highland&rsquo;s winter closed days and gate rules, Lake Kawaguchi and the Chureito Pagoda, Gotemba&rsquo;s outlets and Fuji Safari Park, '
    'when you are most likely to see the mountain, and where to get help, with a clear note where we could not confirm something.</p>',
    toc_html,
    QUICK,
    WHICH,
    GYG_BOX,
    GYG_PICKS_ROW,
    # a photo box (owner, 2 Dec 2026, "do 3"): the wine day trip with a vineyard photo from the partner's kit (no people),
    # the Fujinomiya day trip with the partner's photo of Fujisan Hongu Sengen Taisha (3 Dec 2026; was our own drawing)
    ar_box("arigato-mt-fuji-day-trip", "Guided food day trips from Tokyo", [
        ("mt-fuji-food-tour", "/images/fujinomiya-sengen-fuji-800.webp", "The red torii and stone marker of Fujisan Hongu Sengen Taisha in Fujinomiya, with Mt Fuji behind",
         "Fujinomiya food day trip", "A full day by bullet train with a local guide; meets near Tokyo Station"),
        ("wine-country-day-tour", "/images/yamanashi-koshu-vineyard-800.webp",
         "Koshu grape vines on overhead trellises in a Yamanashi vineyard, under a sign that reads Koshu",
         "Yamanashi wine country day trip", "A premium full day with a local guide; meets in Shibuya")],
        credit="Photos: Arigato Travel."),
    BUS,
    TRAIN,
    FUJIQ,
    KAWAGUCHIKO,
    CHUREITO,
    GOTEMBA,
    TO_GOTEMBA,
    SAFARI,
    CARS_INTRO,
    cars,
    SEEING,
    CLIMBING,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Staying in Tokyo afterwards?</strong> Back at Shinjuku in the evening, our <a href="/blog/golden-gai-omoide-yokocho">Golden Gai and Omoide Yokocho guide</a> has the two old alleys by the station, '
    'and our <a href="/blog/japan-etiquette">Japanese etiquette guide</a> covers onsen, trains and the rules that carry fines.\n</div>',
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
           'read on 2 December 2026. Timetables, park days, opening hours and ticket rules change, so check them for your date.</p>\n'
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, 2 Dec 2026)
    __import__("hero_scene").scene("fuji-lake"),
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
for _bad in ("Hakuba", "Alpico", "Nagano", "lift pass", "Shirakawa", "Takayama", "Dazaifu", "Kumamoto", "Lawson", "kanazawa-pocket", "tokyo-pocket"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the Mt Fuji article: %r" % _bad)
# no prices in our own words (owner's rule): no yen figures in the visible text (the partner widgets render their own)
_text = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis)))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text)
if _yen:
    die("a price in the body copy: %r" % _yen[:5])
# the Odakyu times that need a visual check of the PDF are never printed (fuji-sources.md, Gaps)
for _t in ("14:25", "19:07"):
    if _t in _text:
        die("an unchecked Odakyu time on the page: " + _t)
# D47: no partner names in our own words (the partner links' own URLs are allowed)
# (a photo credit the partner asked for is a D47 exception: the photo box's credit line is left out of this check)
_text_d47 = re.sub(r"(Vineyard photo|Photos?): Arigato Travel\.", "", _text)
for _p in ("GetYourGuide", "Airalo", "Klook", "Arigato", "DiscoverCars", "Discover Cars", "Japan Bullet Train", "japan-bullettrain"):
    if _p.lower() in _text_d47.lower():
        die("partner name in our own words: " + _p)
if re.search(r"__[A-Z][A-Z_]+__", page):
    die("placeholder left in the page: %r" % re.search(r"__[A-Z][A-Z_]+__", page).group(0))
# no outbound links except partner links (D59): every <a href="http..."> in the body must be a partner link
for _h in re.findall(r'<a [^>]*href="(https?://[^"]+)"', BODY):
    if not re.match(r"https?://(www\.)?(packsmartapp\.com|getyourguide\.com|tours\.arigatojapan\.co\.jp|[a-z.]*airalo[a-z.]*|[a-z.]*tpx\.li|[a-z.]*tpo\.lu|wa\.me|api\.whatsapp\.com|twitter\.com|x\.com|www\.facebook\.com|facebook\.com|www\.linkedin\.com|pinterest\.com|www\.pinterest\.com)", html.unescape(_h)):
        die("outbound link that is not a partner link: " + _h[:120])
# every partner link on the page sends the referrer and is labelled sponsored (w72 checks this too)
for _a in re.findall(r'<a [^>]*href="https?://(?:www\.)?(?:getyourguide\.com|[a-z.]*airalo|airalo\.tpx\.li|[a-z.]*tpx\.li|[a-z.]*tpo\.lu)[^"]*"[^>]*>', page):
    _rel = re.search(r'rel="([^"]*)"', _a)
    if not _rel or not {"nofollow", "noopener", "sponsored"} <= set(_rel.group(1).split()) or "noreferrer" in _rel.group(1):
        die("partner link without rel=\"nofollow noopener sponsored\": %s" % _a[:160])
# GetYourGuide links are searches for what they name, with our partner id and this page's campaign tag
for _h in re.findall(r'href="(https://www\.getyourguide\.com[^"]*)"', BODY):
    _u = html.unescape(_h)
    if not re.match(r"https://www\.getyourguide\.com/s/\?q=[^&]+&partner_id=D7IXONS&cmp=ps-%s(-\d+)?$" % re.escape(SLUG), _u):
        die("tours link is not a search with this page's campaign tag: " + _u)
for _pid in ("gyg-" + SLUG, "gyg-%s-picks" % SLUG, "airalo-" + SLUG, "discovercars-" + SLUG):
    if len(re.findall(r'<(?:div|p)\b[^>]* data-ps-placement="%s"' % re.escape(_pid), page)) != 1:   # the element itself (the car box's CSS and script name it too)
        die("placement %s not on the page exactly once" % _pid)
for _no in ("klook", "radicalstorage", "welcomepickups", "jw-shinkansen"):
    if _no in BODY.lower().replace("klook.tpo.lu': 'klook'", ""):
        die("a block this page should not have: " + _no)
for _pid in ("arigato-mt-fuji-gotemba", "arigato-mt-fuji-day-trip"):
    if BODY.count('data-ps-placement="%s"' % _pid) != 1:
        die("the food tour row %s is not on the page once" % _pid)
for _p in ("shinjuku-pocket.html", "japan.html", "japan-budget.html", "blog/tokyo-station-guide.html", "blog/shinjuku-station-guide.html",
           "blog/golden-gai-omoide-yokocho.html", "blog/japan-etiquette.html",
           "blog/japan-travel-packing-guide.html", "blog/japan-7-day-itinerary-budget.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/japan-etiquette" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Japanese etiquette card (anchor for the new card) was not found: run w115 first")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Mt Fuji day trips: title card with Mt Fuji over a lake" width="680" height="340" loading="lazy">\n'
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

# ---- a link from the Shinjuku Station guide's "Day trips from Shinjuku" section to this page, after the section's
#      "check the operator" note and before its tours box (idempotent: marker ps-fuji-link). The section belongs to w58;
#      this script adds the link after every rebuild, as w107 does for its Golden Gai link.
sj = open(SJ_GUIDE, encoding="utf-8").read()
sj_new = sj
if "ps-fuji-link" not in sj:
    _d = sj.find('<h2 id="daytrips">')
    _e = sj.find('<h2 id="leaving">', _d)
    if _d < 0 or _e < 0 or sj.count('<h2 id="daytrips">') != 1:
        die("Shinjuku Station guide: the day trips section was not found once")
    _anchor = '<p class="ps-note">Times change, so check the operator.</p>\n'
    _i = sj.find(_anchor, _d)
    if _i < 0 or _i > _e:
        die("Shinjuku Station guide: the day trips note (anchor for the link) was not found in the section")
    _i += len(_anchor)
    _link = ('<p id="ps-fuji-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">'
             'Going to Mt Fuji? Our <a href="/blog/%s?src=sj_guide" style="color:#00C9A7;text-decoration:underline;">Mt Fuji day trip guide</a> '
             'has the bus from Busta Shinjuku, the Fuji Excursion, Fuji-Q Highland&rsquo;s closed days, Lake Kawaguchi, Gotemba and Fuji Safari Park.</p>\n') % SLUG
    sj_new = sj[:_i] + _link + sj[_i:]


def make_card_img(write=False):
    """A dark title card in the style of the other route cards: the name and Mt Fuji with its snow cap."""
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
    c0, c1 = (15, 15, 35), (58, 52, 110)
    for y in range(H * S):
        for x in range(W * S):
            t_ = min(1.0, max(0.0, (x / (W * S)) * 0.45 + (y / (H * S)) * 0.55))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t_) for i in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    big = ImageFont.truetype(fb, 52 * S)
    small = ImageFont.truetype(fr, 21 * S)
    d.text((44 * S, 88 * S), "Mt Fuji", font=big, fill=(255, 255, 255))
    d.text((44 * S, 152 * S), "day trips from Tokyo", font=ImageFont.truetype(fb, 28 * S), fill=(255, 255, 255))
    d.text((46 * S, 218 * S), "Fuji-Q, Kawaguchiko, Gotemba", font=small, fill=(201, 209, 240))

    def P(pts, c):
        d.polygon([(x * S, y * S) for x, y in pts], fill=c)

    def q(p0, p1, p2, n=24):
        return [((1 - k / n) ** 2 * p0[0] + 2 * (1 - k / n) * (k / n) * p1[0] + (k / n) ** 2 * p2[0],
                 (1 - k / n) ** 2 * p0[1] + 2 * (1 - k / n) * (k / n) * p1[1] + (k / n) ** 2 * p2[1]) for k in range(n + 1)]
    d.ellipse((426 * S, 168 * S, 456 * S, 198 * S), fill=(255, 236, 214, 235))                      # a pale dawn sun
    left = q((528, 132), (506, 176), (396, 290))
    right = q((572, 132), (594, 176), (704, 290))
    P(left[::-1] + [(528, 132), (550, 128), (572, 132)] + right + [(704, 300), (396, 300)], (96, 106, 176))    # the cone
    cap = [(528, 132), (550, 128), (572, 132)] + right[:6]
    cap += [(578, 170), (570, 162), (562, 178), (554, 164), (546, 180), (538, 164), (530, 174), (524, 164)] + left[:6][::-1]
    P(cap, (244, 246, 252))                                                                          # the snow cap
    d.rectangle((0, 290 * S, W * S, H * S), fill=(60, 66, 120))                                     # the lake
    P(((396, 290), (704, 290), (604, 318), (496, 318)), (84, 92, 150))                              # its reflection
    for x0, y0, x1 in ((380, 304, 420), (470, 314, 520), (650, 306, 700), (560, 328, 620)):
        d.line((x0 * S, y0 * S, x1 * S, y0 * S), fill=(220, 220, 245, 120), width=2 * S)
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
if sj_new != sj:
    open(SJ_GUIDE, "w", encoding="utf-8").write(sj_new)
    changed.append("shinjuku-station-guide.html (link to this page)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
