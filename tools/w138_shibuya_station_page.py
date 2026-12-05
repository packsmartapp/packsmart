#!/usr/bin/env python3
"""
w138: new page /blog/shibuya-station-guide + offline /shibuya-pocket (4 Dec 2026, backlog B110). Shibuya Station: JR (the
Yamanote Line, the Saikyo and Shonan-Shinjuku Lines and the Narita Express), Tokyu (Toyoko and Den-en-toshi), the Keio
Inokashira Line and Tokyo Metro (Ginza, Hanzomon, Fukutoshin) around the Scramble Crossing. Utility first (D51): which exit
(A8 for the Scramble and Hachiko), the JR gates and tracks, the first and last Narita Express and Yamanote trains, the airport
buses (shibuya-san in Shibuya Fukuras, and Mark City for Haneda), the tourist desks, luggage, ATMs and toilets, then SHIBUYA
SKY (the entrance on 14F, not Hikarie 11F; last entry; no suitcases; the passport rule; the roof in bad weather), the
Scramble Crossing and Hachiko, and the street-drinking ban.
Built from the Nagoya Station generator (w123, itself from w111): same template, partner-block helpers, Sources list and
Pocket Guide shell (flex column, .panels, bottom .tabs, .sheet via openInfo, storage prefix "sby" as w44 expects).

Run from the repo root:  python3 tools/w138_shibuya_station_page.py   (in the chain right after w131)
Then, as for the other guides: w53 (the airport transfer box), w44, w45, w46, w47, w48, w49, w55, w56, w59, w64, w65,
w66, w67, w69, w73 (the hub's stations), w74, w75, w76, w77, w79, w83, w87, w92, w93, w119, w121, w97 and w72 (see
CLAUDE.md).

Facts: ONLY from docs/research/shibuya-sources.md (Tokyu's station page and floor maps; JR East's station map, from the
owner's screenshots, and its timetables; the Shibuya City Tourism Association; the Tokyo tourist-information directory;
shibuya-san; SHIBUYA SKY; read 4 December 2026), with 110, 119 and the Japan Visitor Hotline from
docs/research/japan-basics-sources.md, the Seven Bank card facts from docs/research/station-atm-exits-sources.md, and the
Shibuya lines already in the tokyo-sights (GO TOKYO), etiquette (Shibuya City), haneda (Haneda Airport) and fuji (Fujikyu
Bus, Gotemba Premium Outlets) notes. The note's "Not verified" list is followed: no JR-side lockers or ATMs, no Ginza Line
or Metro exit details, no Keio first or last trains, no locker sizes or prices, no airport bus timetables: those answers say
"We did not find this on the official station pages. Please ask station staff." No prices in the article's own words
(CLAUDE.md): the luggage counters charge "a fee". Official sources are NAMED in plain text, never linked (D59); partner
names never appear in our own words (D47).

Partner blocks: the eSIM tiles from the Japan guide (placement airalo-shibuya-station); a luggage storage line (placement
shibuya-station-luggage, the partner's Tokyo page, the same short link as the other Tokyo pages; w121 gives it this
page's Sub ID); a tours box with a search for "shibuya" (placement gyg-shibuya-station, cmp ps-shibuya-station-guide)
after the Scramble Crossing, with a row of three searches under it (placement gyg-shibuya-station-picks, cmp
ps-shibuya-station-guide-1 to -3). The Narita and Haneda private transfer box comes from w53 (placement
pickups-shibuya-station, as on the Shinjuku guide). No car rental box (Tokyo pages already carry one each, and Shibuya is
not a pick-up point the widget lists) and no Klook (D46). The Pocket Guide has one labelled partner offer, a tours
search at the end of the Sights tab, after the utility tiles (D51), and the luggage line in the Bags sheet.

Hero: no photo. A drawn scene (tools/hero_scene.py, kind "shibuya-scramble": the crossing from above at dusk). The Travel
Essentials and /blog card image public/images/shibuya-station-card-680.webp is drawn here with Pillow (dark gradient,
title, the crossing's stripes); an existing copy is kept. og:image stays og-default.png.
Home-screen icons: public/images/shibuya-icon-v2-192.png, -512.png, -maskable-512.png and shibuya-apple-touch-180.png
(made 4 Dec 2026 with Playwright; they must exist before this runs).

What it does (idempotent):
  1. Builds public/blog/shibuya-station-guide.html from the site template taken from
     public/blog/japan-travel-packing-guide.html (head, CSS, nav, footer, tracking scripts) plus new body content.
  2. Builds public/shibuya-pocket.html (offline Pocket Guide), shibuya-sw.js and shibuya-pocket.webmanifest
     (cache shibuya-pocket-v1, network-first; later scripts bump it).
  3. Makes public/images/shibuya-station-card-680.webp (680x340 title card) for the Travel Essentials card (w59) and the
     /blog card.
  4. Adds one sentence linking to the new page in the Japan guide (marker: shibuya-station-guide link), right after the
     Shinjuku Station sentence.
  5. Adds a card to public/blog.html, after the Nagoya Station guide card (w123).
  6. Adds the page to public/sitemap.xml (and moves the Japan guide's lastmod forward, never back).
  7. Adds a link callout to the Shinjuku Station guide, before its "Day trips from Shinjuku" section (marker
     ps-sby-link).
It does NOT touch public/travel-essentials.html (the card comes from w59).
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
SJ_GUIDE = os.path.join(BLOG, "shinjuku-station-guide.html")      # gets a link to this page (step 7)
SLUG = "shibuya-station-guide"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-04"
READ_MIN = 14   # placeholder only: w69 sets the real read time from the words on the page

TITLE = "Shibuya Station Guide 2026: Exits, Narita Express, Airport Buses, Lockers & Shibuya Sky | PackSmart Blog"
H1 = "Shibuya Station Guide 2026: Which Exit, the Narita Express, Airport Buses, Lockers and Shibuya Sky"
DESC = ("Shibuya Station: which exit for the Scramble Crossing, JR tracks, the Narita Express and airport buses, "
        "lockers, ATMs and the Shibuya Sky entrance.")
KEYWORDS = ("Shibuya Station, Shibuya, Shibuya Scramble Crossing, Hachiko exit, Shibuya exit A8, Shibuya Sky entrance, "
            "Narita Express Shibuya, Shibuya to Narita, Shibuya to Haneda bus, Shibuya Mark City, shibuya-san, "
            "Shibuya luggage storage, Shibuya coin lockers, Shibuya ATM, Yamanote Line last train, Shibuya drinking ban")
CARD_IMG = "shibuya-station-card-680.webp"
CARD_TEXT = ("Which exit for the Scramble Crossing, the JR tracks, the Narita Express and the airport buses, luggage, "
             "ATMs, and the way into Shibuya Sky.")

# ---- official sources (docs/research/shibuya-sources.md), read 4 December 2026. NAMES only (D59: no outbound links).
CHECKED = "Checked 4 December 2026."
SRC = {
    "tokyu": "Tokyu Corporation: Shibuya Station page and floor maps (as of 21 August 2026)",
    "jrmap": "JR East: Shibuya Station map (as of November 2026)",
    "jrtt": "JR East: Shibuya Station timetables for the Narita Express and the Yamanote Line (December 2026 edition)",
    "assoc": "Shibuya City Tourism Association: tourist information centres, getting to Shibuya, and the SHIBUYA DAY area map",
    "ticdir": "Tokyo tourist information directory: SHIBU HACHI BOX and WANDER COMPASS SHIBUYA",
    "shibuyasan": "shibuya-san tourist information & art center: home page",
    "sky": "SHIBUYA SKY (Shibuya Scramble Square): access and FAQ (Japanese)",
    "haneda": "Haneda Airport: buses and trains to central Tokyo",
    "gotokyo": "GO TOKYO: Shibuya Scramble Crossing, and Shibuya",
    "city": "Shibuya City: drinking on the street around Shibuya Station",
    "sevenbank": "Seven Bank: ATMs for cards issued outside Japan",
    "fujikyu": "Fujikyu Bus: highway bus routes",
    "outlets": "Gotemba Premium Outlets: access by bus",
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


airalo = block("airalo-japan").replace("airalo-japan", "airalo-shibuya-station")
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
    ("Which exit is the Scramble Crossing and Hachiko at Shibuya Station?",
     "Underground, take exit A8: Tokyu's station map labels it for the Hachiko-mae crossing (the Scramble), the JR lines, the Ginza "
     "Line and the West Exit buses. From the JR lines, leave by the Hachiko Gate on the ground floor. The SHIBU HACHI BOX tourist "
     "information centre is on Hachiko Square, about 2 minutes on foot from exit A8."),
    ("Which track is the Narita Express at Shibuya?",
     "JR East's station map shows the Narita Express on both track 3 and track 4, which it shares with the Saikyo and "
     "Shonan-Shinjuku Lines, so follow the Narita Express signs and the departure boards. Tracks 1 and 2 are the Yamanote Line."),
    ("What time is the first and last Narita Express from Shibuya?",
     "On JR East's December 2026 timetable the first Narita Express from Shibuya to Narita Airport leaves at 6:01 and the last at "
     "19:45, every day. The trip to Terminal 1 takes about 80 minutes (for example, 8:10 from Shibuya, 9:29 at Terminal 1). Trains "
     "from the airport reach Shibuya from 9:13 (9:14 on Saturdays and holidays) to 23:07."),
    ("How do I get from Shibuya to Haneda Airport?",
     "By train, about 45 minutes, or by bus: Haneda Airport's bus page lists Shibuya Station (Mark City), about 40 minutes, "
     "arriving at Haneda at stop 9 (Terminal 1), stop 10 (Terminal 2) or stop 4 (Terminal 3). shibuya-san says airport buses to "
     "Haneda and Narita also use the stop in front of the JR West Exit. We could not read the bus timetables, so ask at "
     "shibuya-san for the next bus."),
    ("Where is the Shibuya Sky entrance?",
     "On the 14th floor of Shibuya Scramble Square: take the elevator from the building's outside ground floor. It is not the Sky "
     "Lobby on the 11th floor of Shibuya Hikarie, which SHIBUYA SKY says many people mix up. Underground, the entrance number is B6. "
     "SHIBUYA SKY is open 10:00 to 22:30, last entry 21:20, and closed on 1 January."),
    ("Can I take a suitcase to Shibuya Sky?",
     "No. SHIBUYA SKY has only small lockers on the 46th floor, for things not allowed on the roof, and asks you to leave "
     "suitcases and large bags in lockers outside before you come. shibuya-san and WANDER COMPASS SHIBUYA in the station both store "
     "luggage, for a fee."),
    ("Where can I leave luggage at Shibuya Station?",
     "shibuya-san, on the ground floor of Shibuya Fukuras by the JR West Exit, stores luggage from 10:00 to 19:30; WANDER COMPASS "
     "SHIBUYA, on the Tokyu B1F concourse, from 10:00 to 19:00. Both charge a fee and can be full. Tokyu's map shows coin lockers "
     "at many points on B1F and B2F; we did not find their sizes or prices on the official station pages."),
    ("Is there an ATM for foreign cards at Shibuya Station?",
     "Tokyu's map shows a Seven Bank ATM on B2F by the Miyamasuzaka East Gate, next to a Mitsui Sumitomo one. Seven Bank says its "
     "ATMs take cards issued outside Japan (Visa, Mastercard and others), though some cards may not work and fees vary by card. "
     "We did not find this ATM's hours on the official pages."),
    ("What time is the last Yamanote Line train from Shibuya?",
     "On JR East's December 2026 timetable, the last clockwise train (for Shinjuku and Ikebukuro) leaves at 0:33 and goes as far "
     "as Ikebukuro; the last anticlockwise train (for Shinagawa and Tokyo) leaves at 0:48 and goes as far as Osaki. The first "
     "trains are at 4:37 and 4:49."),
    ("Can I drink on the street in Shibuya?",
     "Not in the evening: Shibuya City says drinking on the street, in parks and in other public places around Shibuya Station is "
     "prohibited every day from 18:00 to 05:00 the next morning."),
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
    "about": {"@type": "TrainStation", "name": "Shibuya Station"},
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Shibuya Station Guide", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: exits, tracks, airports, bags"),
    ("exits", "Which exit? The underground exits and the JR exits"),
    ("jr", "JR: gates, tracks and the ticket office"),
    ("lines", "Tokyu, Tokyo Metro and the Keio Inokashira Line"),
    ("airport", "To and from Narita and Haneda"),
    ("at-the-station", "At the station: information, luggage, ATMs, toilets"),
    ("last-trains", "First and last trains"),
    ("sky", "SHIBUYA SKY: the entrance and the rules"),
    ("scramble", "The Scramble Crossing and Hachiko"),
    ("getting-around", "Getting around: Shinjuku, Harajuku, Mt Fuji"),
    ("help", "Help: emergencies, lost property"),
    ("save-offline", "The Shibuya Station Pocket Guide"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "exits": "Which exit?", "jr": "JR", "lines": "Tokyu, Metro, Keio", "airport": "Airports",
    "at-the-station": "At the station", "last-trains": "Last trains", "sky": "Shibuya Sky", "scramble": "Scramble",
    "getting-around": "Getting around", "help": "Help", "save-offline": "Pocket Guide", "sources": "Sources", "faq": "FAQ",
    "about-this-guide": "About",
}
TOC_TILES = [
    ("exits", "&#128682;", "Which exit?", "A8 for the Scramble"),
    ("quick", "&#9889;", "Quick answer", "Exits, tracks, bags"),
    ("airport", "&#9992;&#65039;", "Airports", "Narita Express, buses"),
    ("jr", "&#128649;", "JR tracks", "Yamanote, N'EX"),
    ("at-the-station", "&#129523;", "Bags and ATMs", "Luggage, cash, toilets"),
    ("sky", "&#127747;", "Shibuya Sky", "Entrance on 14F"),
    ("last-trains", "&#127769;", "Last trains", "Yamanote, N'EX"),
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

NONE_TXT = "We did not find this on the official station pages. Please ask station staff."

QUICK = """<div class="ps-card" id="quick">
<h2>Quick answer: Shibuya Station</h2>
<ul>
<li><strong>Scramble Crossing and Hachiko:</strong> underground, take <strong>exit A8</strong>. From the JR lines, the <strong>Hachiko Gate</strong> on the ground floor.</li>
<li><strong>JR tracks:</strong> <strong>1</strong> Yamanote Line for Shinjuku, Ikebukuro and Ueno; <strong>2</strong> for Shinagawa and Tokyo; <strong>3 and 4</strong> the Saikyo and Shonan-Shinjuku Lines and the <strong>Narita Express</strong> (follow its signs).</li>
<li><strong>To Narita:</strong> the Narita Express from <strong>6:01</strong>; the <strong>last at 19:45</strong>. About 80 minutes to Terminal 1.</li>
<li><strong>Airport buses:</strong> the stop in front of the <strong>JR West Exit</strong>, at shibuya-san (Shibuya Fukuras, ground floor). Haneda Airport lists its Shibuya bus at <strong>Mark City</strong>, about 40 minutes.</li>
<li><strong>Bags:</strong> shibuya-san (10:00 to 19:30) and WANDER COMPASS SHIBUYA on B1F (10:00 to 19:00) store luggage, for a fee.</li>
<li><strong>Cash:</strong> a Seven Bank ATM on B2F by the Miyamasuzaka East Gate.</li>
<li><strong>SHIBUYA SKY:</strong> the entrance is on <strong>14F of Shibuya Scramble Square</strong>, not Shibuya Hikarie 11F. Last entry 21:20. No suitcases.</li>
<li><strong>No drinking on the street</strong> around the station from 18:00 to 05:00, every day.</li>
</ul>
</div>"""

EXITS = """<h2 id="exits">Which exit? The underground exits and the JR exits</h2>
<p>Shibuya Station has two kinds of exit. The <strong>underground exits</strong> have letters and numbers (A0, A8, B6&hellip;): Tokyu&rsquo;s maps number them, and they serve the Tokyu lines and the Tokyo Metro lines that share its underground station. The <strong>JR exits</strong> are on the ground floor and have names (Hachiko, West, East). JR East&rsquo;s map says large parts of the station are under construction, so routes can change: follow the signs on the day.</p>
<h3>Underground exits (Tokyu&rsquo;s map)</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Exit</th><th>Where it leads</th></tr></thead>
<tbody>
<tr><td><strong>A8</strong></td><td><strong>The Scramble Crossing (Hachiko-mae crossing)</strong>, the JR lines, the Ginza Line, the West Exit buses</td></tr>
<tr><td><strong>A5</strong></td><td>The Keio Inokashira Line, the West Exit buses, Shibuya Mark City, Shibuya Excel Hotel Tokyu, Cerulean Tower Tokyu Hotel, Shibuya Fukuras</td></tr>
<tr><td><strong>A6</strong></td><td>Q FRONT; towards Jinnan and NHK</td></tr>
<tr><td><strong>A2</strong></td><td>Bunkamura, SHIBUYA109</td></tr>
<tr><td><strong>A0</strong></td><td>The SHIBUYA109 side. Open weekdays 4:35 to 0:45; Saturdays, Sundays and holidays 4:35 to 0:35</td></tr>
<tr><td><strong>A1</strong></td><td>Shibuya Solasta; towards Dogenzaka</td></tr>
<tr><td><strong>A4</strong></td><td>Towards Dogenzaka-shita</td></tr>
<tr><td><strong>A12</strong></td><td>MAGNET by SHIBUYA109</td></tr>
<tr><td><strong>B2</strong></td><td>Towards Miyashita Park</td></tr>
<tr><td><strong>B5</strong></td><td>The Ginza Line, Shibuya Hikarie</td></tr>
<tr><td><strong>B6</strong></td><td>The JR lines, the East Exit buses; the underground entrance to SHIBUYA SKY</td></tr>
<tr><td><strong>B7</strong></td><td>The JR lines, the East Exit buses, the East Exit plaza</td></tr>
<tr><td><strong>C1, C2</strong></td><td>Shibuya Stream; open from the first to the last train</td></tr>
</tbody></table></div>
<h3>JR exits (JR East&rsquo;s map)</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>JR exit</th><th>Use it for</th></tr></thead>
<tbody>
<tr><td><strong>Hachiko Exit</strong> (Hachiko Gate, ground floor)</td><td>The Scramble Crossing and Hachiko; the Keio Inokashira Line and the Hanzomon Line</td></tr>
<tr><td><strong>West Exit</strong> (by the South Gate, ground floor)</td><td>The <strong>airport bus stop</strong> and shibuya-san in Shibuya Fukuras; towards the Keio Inokashira Line</td></tr>
<tr><td><strong>East Exit</strong> (by the South Gate, ground floor)</td><td>The East Exit side and its buses</td></tr>
<tr><td><strong>Miyamasuzaka Exit</strong> (Hachiko Gate)</td><td>The Hanzomon and Fukutoshin Lines and the Tokyu Toyoko and Den-en-toshi Lines</td></tr>
</tbody></table></div>
""" + sources(["tokyu", "jrmap"], "Exits close or move during building work: follow the signs on the day.")

JR = """<h2 id="jr">JR: gates, tracks and the ticket office</h2>
<p>JR&rsquo;s platforms are on 2F. Its gates are on the ground floor and on 3F.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Track</th><th>Line and direction</th></tr></thead>
<tbody>
<tr><td><strong>1</strong></td><td>Yamanote Line for <strong>Shinjuku, Ikebukuro and Ueno</strong></td></tr>
<tr><td><strong>2</strong></td><td>Yamanote Line for <strong>Shinagawa, Hamamatsucho and Tokyo</strong></td></tr>
<tr><td><strong>3</strong></td><td>Saikyo Line for Shinjuku, Ikebukuro, Akabane and Omiya; Shonan-Shinjuku Line for Omiya, Utsunomiya and Takasaki; <strong>Narita Express</strong></td></tr>
<tr><td><strong>4</strong></td><td>Saikyo Line for Ebisu, Osaki, the Rinkai Line and the Sotetsu Line; Shonan-Shinjuku Line for Yokohama, Ofuna, Odawara and Zushi; <strong>Narita Express</strong></td></tr>
</tbody></table></div>
<p class="ps-note">JR East&rsquo;s map shows the Narita Express on both track 3 and track 4: follow the Narita Express signs and the departure boards.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>JR gate</th><th>Floor</th><th>What is there</th></tr></thead>
<tbody>
<tr><td><strong>Hachiko Gate</strong></td><td>Ground floor</td><td>The Hachiko Exit and the Miyamasuzaka Exit; tickets and fare adjustment</td></tr>
<tr><td><strong>South Gate</strong></td><td>Ground floor</td><td>The West Exit and the East Exit beside it; tickets and fare adjustment nearby</td></tr>
<tr><td><strong>Central Gate</strong></td><td>3F</td><td>For the Ginza, Hanzomon and Fukutoshin Lines and the Tokyu Toyoko and Den-en-toshi Lines</td></tr>
<tr><td><strong>New South Gate</strong></td><td>3F</td><td>Tickets and fare adjustment; <strong>lost and found</strong> next to it</td></tr>
</tbody></table></div>
<ul>
<li><strong>Ticket office and passport reader:</strong> JR East&rsquo;s map shows a ticket office and a passport reader with a reserved-seat ticket machine on the ground floor, outside the gates, between the South Gate and the West Exit.</li>
<li><strong>JR EAST Travel Service Center:</strong> just outside the South Gate, for tickets and tourist information. We did not find its hours on the official station pages.</li>
<li><strong>Lifts:</strong> lifts A to F go up to the platforms. The map marks accessible toilets near the New South Gate (3F), by the South Gate and by the Hachiko Gate.</li>
<li><strong>Coin lockers and ATMs on the JR side:</strong> """ + NONE_TXT + """</li>
</ul>
""" + sources(["jrmap"], "Tracks can change: follow the departure boards.")

LINES = """<h2 id="lines">Tokyu, Tokyo Metro and the Keio Inokashira Line</h2>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Line</th><th>Where</th><th>Way in</th></tr></thead>
<tbody>
<tr><td><strong>Tokyu Toyoko Line</strong> and the <strong>Fukutoshin Line</strong></td><td>B5F, platforms 3 to 6 (towards Yokohama one way; towards Shinjuku-sanchome and Wakoshi the other)</td><td>Tokyu gates on B2F: Dogenzaka, Hachiko, Miyamasuzaka Central, Miyamasuzaka East</td></tr>
<tr><td><strong>Tokyu Den-en-toshi Line</strong> and the <strong>Hanzomon Line</strong></td><td>B3F</td><td>The same gates, or the Shibuya Hikarie 1 and 2 gates on B3F</td></tr>
<tr><td><strong>Ginza Line</strong></td><td>Exit B5 (with Shibuya Hikarie) and exit A8 lead to it</td><td>Platform and gates: """ + NONE_TXT + """</td></tr>
<tr><td><strong>Keio Inokashira Line</strong></td><td>Exit A5; JR&rsquo;s Hachiko Exit and West Exit lead towards it</td><td>Station details: """ + NONE_TXT + """</td></tr>
</tbody></table></div>
<ul>
<li><strong>From JR to the underground lines:</strong> JR&rsquo;s <strong>Central Gate</strong> on 3F is the one JR East labels for the Ginza, Hanzomon and Fukutoshin Lines and the Tokyu lines.</li>
<li><strong>Lost property on the Tokyu lines:</strong> the office is on B3F by the Shibuya Hikarie 2 gate.</li>
</ul>
""" + sources(["tokyu", "jrmap", "assoc"], "")

AIRPORT = """<h2 id="airport">To and from Narita and Haneda</h2>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>To</th><th>By train</th><th>By bus</th></tr></thead>
<tbody>
<tr><td><strong>Narita Airport</strong></td><td>Narita Express from track 3 or 4, about 80 minutes to Terminal 1 (JR East); the tourism association&rsquo;s figure is 1 hour 40 minutes by train</td><td>About 1 hour 55 minutes by airport limousine bus (tourism association), from the stop in front of the JR West Exit</td></tr>
<tr><td><strong>Haneda Airport</strong></td><td>About 45 minutes (Haneda Airport and the tourism association)</td><td>Shibuya Station (Mark City), about 40 minutes, to Haneda stop 9 (Terminal 1), 10 (Terminal 2) or 4 (Terminal 3) (Haneda Airport); the tourism association says 55 minutes</td></tr>
</tbody></table></div>
<h3>The Narita Express from Shibuya</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Narita Express</th><th>Every day (December 2026 timetable)</th></tr></thead>
<tbody>
<tr><td><strong>First to Narita</strong></td><td>6:01</td></tr>
<tr><td><strong>Morning</strong></td><td>6:40, 7:13, 7:33, 8:10, 9:11 (9:10 on Saturdays and holidays), 9:45</td></tr>
<tr><td><strong>10:00 to 17:00</strong></td><td>At :14 and :44 past each hour, 10:14 to 16:44</td></tr>
<tr><td><strong>Evening</strong></td><td>17:15, 17:45, 18:15, 18:45</td></tr>
<tr><td><strong>Last to Narita</strong></td><td><strong>19:45</strong></td></tr>
<tr><td><strong>From Narita to Shibuya</strong></td><td>Arrivals from 9:13 (9:14 on Saturdays and holidays) to 23:07</td></tr>
</tbody></table></div>
<p class="ps-note">An example: the 8:10 from Shibuya stops at Shinagawa at 8:18, reaches Narita Terminal 2&middot;3 at 9:25 and Terminal 1 at 9:29.</p>
<ul>
<li><strong>The airport bus stop:</strong> shibuya-san says the stop is &ldquo;right in front of JR Shibuya Station&rsquo;s West Exit&rdquo;, where the buses from Narita and Haneda arrive; it lists Tokyu Bus and Airport Limousine Bus services to Haneda and to Narita. shibuya-san itself is on the ground floor of <strong>Shibuya Fukuras</strong>, 1 minute on foot from the JR South Gate&rsquo;s West Exit.</li>
<li><strong>Haneda Airport&rsquo;s bus page</strong> names the Shibuya stop as <strong>Shibuya Station (Mark City)</strong>. Underground, exit A5 leads to both Mark City and Shibuya Fukuras.</li>
<li><strong>Bus times and fares:</strong> """ + NONE_TXT + """ shibuya-san, by the stop, can tell you the next bus.</li>
</ul>
""" + sources(["jrtt", "jrmap", "assoc", "shibuyasan", "haneda", "tokyu"], "Timetables change: check the departure boards on the day.")

STATION = """<h2 id="at-the-station">At the station: information, luggage, ATMs, toilets</h2>

<h3>Tourist information</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Centre</th><th>Where</th><th>Hours</th></tr></thead>
<tbody>
<tr><td><strong>SHIBU HACHI BOX</strong></td><td>Hachiko Square, about 2 minutes on foot from exit A8. English; Wi-Fi, tickets, dining information</td><td>10:00 to 20:00; closed 29 December to 3 January</td></tr>
<tr><td><strong>shibuya-san</strong></td><td>Shibuya Fukuras, ground floor, by the JR West Exit and the airport bus stop. English and other languages; <strong>luggage storage</strong>, currency exchange, free Wi-Fi, phone charging</td><td>10:00 to 20:00; closed 1 to 3 January</td></tr>
<tr><td><strong>WANDER COMPASS SHIBUYA</strong></td><td>Tokyu B1F concourse, between exits A3/A4 and A5. English; <strong>luggage storage</strong>, currency exchange, tickets</td><td>10:00 to 19:00, open all year (Tokyu&rsquo;s map adds that it closes on some days)</td></tr>
<tr><td><strong>JR EAST Travel Service Center</strong></td><td>Just outside the JR South Gate</td><td>""" + NONE_TXT + """</td></tr>
</tbody></table></div>

<h3>Luggage and coin lockers</h3>
<ul>
<li><strong>shibuya-san:</strong> luggage storage 10:00 to 19:30, for a fee per bag; a bag over 130 cm tall counts as oversized. It can be full.</li>
<li><strong>WANDER COMPASS SHIBUYA:</strong> a luggage counter on B1F, 10:00 to 19:00, for a fee.</li>
<li><strong>Coin lockers:</strong> Tokyu&rsquo;s map shows coin lockers at many points on B1F and B2F. Sizes and prices: """ + NONE_TXT + """</li>
<li><strong>Going up SHIBUYA SKY?</strong> Leave suitcases first: it has only small lockers.</li>
</ul>
__BAGS__

<h3>Cash and ATMs</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>ATM</th><th>Where (Tokyu&rsquo;s map)</th></tr></thead>
<tbody>
<tr><td><strong>Seven Bank</strong> and Mitsui Sumitomo</td><td>B2F, by the <strong>Miyamasuzaka East Gate</strong></td></tr>
<tr><td>Resona</td><td>B1F near exits A2 and A3, and B2F by the Dogenzaka Gate</td></tr>
<tr><td>Mizuho</td><td>B2F near exit A12</td></tr>
</tbody></table></div>
<ul>
<li><strong>Cards from abroad:</strong> Seven Bank says its ATMs take cards issued outside Japan with the Visa, Mastercard, UnionPay, American Express, JCB, Discover and Diners Club marks; some cards may not work, and fees vary by card. You choose the language after you put the card in.</li>
<li>Hours of the Seven Bank ATM in the station: """ + NONE_TXT + """</li>
<li><strong>Currency exchange:</strong> at shibuya-san and WANDER COMPASS SHIBUYA.</li>
</ul>
"""
STATION2 = """
<h3>Toilets and lifts</h3>
<ul>
<li>Tokyu&rsquo;s map shows toilets with accessible and baby facilities on <strong>B1F by exit A3</strong> (open from the first to the last train), on <strong>B2F near the Dogenzaka Gate</strong>, on <strong>B2F by the Miyamasuzaka East Gate</strong>, <strong>by exit B7</strong> (run by the city) and on <strong>B4F</strong>.</li>
<li>Lifts and accessible toilets inside the Tokyu gates: near the Dogenzaka Gate, near the Miyamasuzaka East Gate, and on B4F below the Shibuya Hikarie 1 gate.</li>
<li>On the JR side: accessible toilets near the New South Gate (3F), by the South Gate and by the Hachiko Gate.</li>
</ul>
<h3>Wi-Fi and getting online</h3>
<ul>
<li>Free Wi-Fi at SHIBU HACHI BOX and shibuya-san; pocket Wi-Fi to rent at shibuya-san and WANDER COMPASS SHIBUYA.</li>
<li><strong>eSIM:</strong> set it up on your phone before the trip and switch it on when you need it. It needs an eSIM-ready, unlocked phone.</li>
</ul>
<h3>Lost property</h3>
<ul>
<li><strong>JR:</strong> lost and found next to the New South Gate (3F).</li>
<li><strong>Tokyu:</strong> the lost-property office on B3F by the Shibuya Hikarie 2 gate.</li>
</ul>
""" + sources(["assoc", "ticdir", "shibuyasan", "tokyu", "jrmap", "sevenbank", "sky"], "Hours change, so check on the day.")

LAST = """<h2 id="last-trains">First and last trains</h2>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>From Shibuya</th><th>First</th><th>Last</th></tr></thead>
<tbody>
<tr><td><strong>Yamanote Line, track 1</strong> (for Shinjuku and Ikebukuro)</td><td>4:37</td><td><strong>0:33</strong>, to Ikebukuro only</td></tr>
<tr><td><strong>Yamanote Line, track 2</strong> (for Shinagawa and Tokyo)</td><td>4:49</td><td><strong>0:48</strong>, to Osaki only</td></tr>
<tr><td><strong>Narita Express</strong> to Narita Airport</td><td>6:01</td><td><strong>19:45</strong></td></tr>
<tr><td><strong>Exit A0</strong> (SHIBUYA109 side)</td><td>4:35</td><td>0:45 on weekdays, 0:35 on weekends and holidays</td></tr>
<tr><td><strong>Tokyu, Tokyo Metro and Keio lines</strong></td><td colspan="2">""" + NONE_TXT + """</td></tr>
</tbody></table></div>
<p class="ps-note">The same times on weekdays and at weekends (JR East&rsquo;s December 2026 timetable).</p>
""" + sources(["jrtt", "tokyu"], "")

SKY = """<h2 id="sky">SHIBUYA SKY: the entrance and the rules</h2>
<div class="ps-warn"><strong class="h">The entrance is on 14F of Shibuya Scramble Square</strong>
<p>Take the elevator from the building&rsquo;s outside ground floor to 14F, where the entrance and the ticket counter are. It is <strong>not</strong> the &ldquo;Sky Lobby&rdquo; on 11F of Shibuya Hikarie: SHIBUYA SKY warns that many people mix them up.</p></div>
<ul>
<li><strong>From the station:</strong> the underground entrance is <strong>B6</strong>. From JR, head for the East Exit through the Central Gate or the South Gate. From the Ginza Line, take the gate for Shibuya Scramble Square, then turn left.</li>
<li><strong>Hours:</strong> 10:00 to 22:30, <strong>last entry 21:20</strong>; the ticket counter is open 10:00 to 21:20. Closed on 1 January; other closures are announced on SHIBUYA SKY&rsquo;s own site.</li>
<li><strong>Weather:</strong> the rooftop can close without notice for rain, lightning, strong wind or heat, and there are no refunds or discounts once you are in.</li>
<li><strong>Bags:</strong> only small lockers on 46F, for things not allowed on the roof. <strong>Leave suitcases and large bags</strong> in lockers or at a luggage counter before you come.</li>
<li><strong>Passports:</strong> tickets bought on the official site by people living outside Japan, or through some resellers, need <strong>every visitor&rsquo;s passport</strong> at the entrance.</li>
<li>No re-entry; no time limit once inside. Tripods and selfie sticks only indoors on 46F, not on the roof.</li>
</ul>
""" + sources(["sky"], "SHIBUYA SKY&rsquo;s own site gives the current ticket prices.")

SCRAMBLE = """<h2 id="scramble">The Scramble Crossing and Hachiko</h2>
<ul>
<li><strong>The Scramble Crossing:</strong> GO TOKYO calls it an iconic landmark, with &ldquo;upwards of 1,000 people crossing the multi-cornered intersection at a time&rdquo;, and free to see. Start from the station end and cross towards Shibuya Center Gai. The tourism association&rsquo;s map says the crossing was created in 1973. Take <strong>exit A8</strong>, or the JR <strong>Hachiko Gate</strong>.</li>
<li><strong>Hachiko:</strong> the Hachiko statue stands on Hachiko Square, by exit A8. The statue there now is the second one, unveiled on 15 August 1948, and a memorial service is held there every 8 April.</li>
<li><strong>SHIBU HACHI BOX</strong>, the tourist information centre on Hachiko Square, is open 10:00 to 20:00.</li>
</ul>
<div class="ps-warn"><strong class="h">No drinking on the street, 18:00 to 05:00</strong>
<p>Shibuya City: drinking on the street, in parks and in other public places around Shibuya Station is prohibited every day from 18:00 to 05:00 the next morning.</p></div>
""" + sources(["gotokyo", "assoc", "city", "tokyu"], "")

AROUND = """<h2 id="getting-around">Getting around: Shinjuku, Harajuku, Mt Fuji</h2>
<ul>
<li><strong>Yamanote Line:</strong> about <strong>7 minutes to Shinjuku</strong> and <strong>23 minutes to Tokyo Station</strong> (the tourism association&rsquo;s times). Our <a href="/blog/shinjuku-station-guide">Shinjuku Station guide</a> and <a href="/blog/tokyo-station-guide">Tokyo Station guide</a> cover those stations.</li>
<li><strong>On foot:</strong> about 20 minutes to Aoyama, Omotesando and Harajuku, and about 15 minutes to Daikanyama.</li>
<li><strong>Mt Fuji and Lake Kawaguchiko:</strong> Fujikyu Bus lists highway buses from Shibuya to the Kawaguchiko area, about 2 hours. Gotemba Premium Outlets lists a direct bus from <strong>Shibuya Mark City</strong>. Our <a href="/blog/mt-fuji-day-trip">Mt Fuji day trips guide</a> has the rest.</li>
<li><strong>Arriving by air:</strong> our <a href="/blog/narita-airport-guide">Narita</a> and <a href="/blog/haneda-airport-guide">Haneda</a> airport guides cover the airport end.</li>
</ul>
""" + sources(["assoc", "fujikyu", "outlets"], "")

HELP = """<h2 id="help">Help: emergencies, lost property</h2>
<ul>
<li><strong>Emergency:</strong> <a href="tel:119">119</a> for an ambulance or fire, <a href="tel:110">110</a> for the police.</li>
<li><strong>Japan Visitor Hotline</strong> (JNTO): <a href="tel:+815038162787">050-3816-2787</a>, 24 hours, every day, in English, Chinese and Korean, for accidents, illness and disasters.</li>
<li><strong>Tourist help:</strong> SHIBU HACHI BOX on Hachiko Square, <a href="tel:+81334628311">03-3462-8311</a>, 10:00 to 20:00.</li>
<li><strong>Lost property:</strong> JR next to the New South Gate (3F); Tokyu on B3F by the Shibuya Hikarie 2 gate.</li>
</ul>
""" + sources(["basics", "ticdir", "jrmap", "tokyu"], "")

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Shibuya Station Pocket Guide: no app, works offline</h3>
<p>Which exit, the JR gates and tracks, the Narita Express and the airport buses, the first and last trains, luggage, ATMs, toilets, the way into SHIBUYA SKY and Japanese phrases for staff, on one page that works with no signal. Add the Shibuya Station Pocket Guide to your Home Screen first. Then open it from the icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/shibuya-pocket?src=art_shibuya" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Open the Shibuya Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>"""

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 4 December 2026 against Tokyu&rsquo;s station page and floor maps, JR East&rsquo;s station map and timetables, the Shibuya City Tourism Association, the Tokyo tourist information directory, shibuya-san, SHIBUYA SKY, Haneda Airport, GO TOKYO, Shibuya City, Seven Bank, Fujikyu Bus and Gotemba Premium Outlets. Some official sites could not be read from our side (Tokyo Metro, Keio and the airport bus companies). Where an official page did not tell us something (the Ginza Line platform, Keio and Metro first and last trains, locker sizes and prices, the bus timetables) we say so instead of guessing. We print no prices: fares and tickets change, so we name the official page for each. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>4 Dec 2026:</strong> first version: exits, JR gates and tracks, the other lines, Narita and Haneda, tourist information, luggage, ATMs, toilets, first and last trains, SHIBUYA SKY, the Scramble Crossing and Hachiko, getting around and help.</li>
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
    + _card("Shinjuku Station Guide 2026", "Which side, which exit, the trains to the airports, lockers and help, 7 minutes from Shibuya on the Yamanote Line.", "/blog/shinjuku-station-guide", "Station Guide")
    + _card("Narita Airport Guide 2026", "Trains, buses and taxis into Tokyo, cash, SIM cards and help at Narita.", "/blog/narita-airport-guide", "Airport Guide")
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
<div id="psPocketBar" role="region" aria-label="Shibuya Station Pocket Guide">
<div class="t"><b>Get the Shibuya Station Pocket Guide</b><span>No app, no sign-up. Works offline in the station.</span></div>
<a class="go" href="/shibuya-pocket?src=bar">Get it</a>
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
# ---- GetYourGuide box: tours and tickets for a search on Shibuya (partner D7IXONS, its own cmp so clicks can be told apart).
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


GYG_Q = "shibuya"
GYG_CMP = "ps-shibuya-station-guide"
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-shibuya-station").replace("__HEAD__", "Tours and tickets in Shibuya")
           .replace("__BLURB__", "Popular tours and tickets in and around Shibuya, as listed by our partner. Check what is included, and the meeting point, before you book.")
           .replace("__MORE__", "See more tours and tickets in Shibuya")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", "shibuya walking tour").replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (4 Dec 2026): searches only, our own words, no partner name; outside the
#      box, so the row stays if the widget does not load. SHIBUYA SKY tickets bought through a reseller may need every
#      visitor's passport at the entrance: the SHIBUYA SKY section says so.
GYG_PICKS_PID = "gyg-shibuya-station-picks"
GYG_PICKS = [("Shibuya food tours", "shibuya food tour"),
             ("SHIBUYA SKY tickets", "shibuya sky"),
             ("Shibuya night tours", "shibuya night tour")]
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">Popular in Shibuya</strong> (partner link): %s</p>') % (
    GYG_PICKS_PID, " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-shibuya-station-guide-%d" % (quote(q), GYG_PARTNER, n)), lab)
        for n, (lab, q) in enumerate(GYG_PICKS, 1)))

# ---- luggage storage line (as the Shinjuku and Ueno guides): the partner's Tokyo page, the same short link the other Tokyo
#      pages start from; w121 swaps it for a link with this page's Sub ID (tools/tp_subid_links.json).
RS_TOKYO = "https://radicalstorage.tpo.lu/hEstntUb"
BAGS_P = ('<p data-ps-placement="shibuya-station-luggage" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">'
          '&#129523; Counters full, or out of hours? <a href="%s" target="_blank" rel="nofollow noopener sponsored" '
          'style="color:#00C9A7;text-decoration:underline;">Store your bags in Tokyo</a> (partner link) and explore Shibuya hands-free.</p>') % RS_TOKYO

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
BODY = "\n\n".join([
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published December 4, 2026 · Last updated December 2026 · Facts checked 4 Dec 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    WARN_CSS,
    '<p>Shibuya Station is where the JR Yamanote Line, the Saikyo and Shonan-Shinjuku Lines and the Narita Express meet the Tokyu Toyoko and '
    'Den-en-toshi Lines, the Keio Inokashira Line and three Tokyo Metro lines, right beside the <strong>Scramble Crossing</strong>. Much of it is '
    'under construction, and the underground exits have letters and numbers while the JR exits have names. This guide puts the official facts in '
    'one place: which exit, the JR gates and tracks, the Narita Express and the airport buses, luggage, ATMs and toilets, the first and last trains, '
    'and the way into SHIBUYA SKY.</p>',
    toc_html,
    QUICK,
    EXITS,
    JR,
    LINES,
    AIRPORT,
    STATION,
    airalo,
    STATION2,
    LAST,
    SKY,
    SCRAMBLE,
    GYG_BOX,
    GYG_PICKS_ROW,
    AROUND,
    HELP,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Planning more of Japan?</strong> Our <a href="/blog/japan-travel-packing-guide">Japan travel and packing guide</a> covers what to pack, rail passes, etiquette and a budget breakdown. '
    'Going on to Shinjuku or Tokyo Station? See our <a href="/blog/shinjuku-station-guide">Shinjuku Station guide</a> and <a href="/blog/tokyo-station-guide">Tokyo Station guide</a>.\n</div>',
    "<!-- FIRST-HAND NOTES: add notes and photos from a visit to Shibuya Station here -->",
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
if "data-src=" in BODY or len(_src_keys) < 12:
    die("source notes not gathered (%d sources)" % len(_src_keys))
SOURCES = ('<h2 id="sources">Sources</h2>\n<p>Every fact on this page comes from the official sources below, '
           'read on 4 December 2026. Timetables, fares and opening hours change, so check on the day.</p>\n'
           + '<details class="ps-srcbox"><summary>Show all %d official sources</summary>\n<ul class="ps-sources">\n' % len(_src_keys)
           + "".join("<li>%s</li>\n" % esc(SRC[k]) for k in _src_keys) + "</ul></details>")
_faq = BODY.index('<h2 id="faq">')
BODY = BODY[:_faq] + SOURCES + "\n\n" + BODY[_faq:]
# hero button: a quiet way into the Pocket Guide from the top of the article (as w71)
HERO_CTA = ('        <div style="margin:48px 0 0;text-align:center;">'
            '<a href="/shibuya-pocket?src=hero" onclick="try{window.gtag&&gtag(\'event\',\'pocket_prompt\',{event_category:\'engagement\',action:\'open_hero\',page_path:location.pathname});}catch(e){}" '
            'style="display:inline-flex;align-items:center;gap:12px;background:#00C9A7;color:#0f0f23;text-align:left;padding:12px 14px 12px 20px;width:340px;max-width:100%;box-sizing:border-box;border-radius:12px;text-decoration:none;min-height:44px;box-shadow:0 6px 18px rgba(0,0,0,.28);line-height:1.2;">'
            '<span style="flex:1;min-width:0;text-align:left;">'
            '<span style="display:block;font-weight:700;font-size:0.8rem;opacity:0.8;">Save to your phone</span>'
            '<span style="display:block;font-weight:800;font-size:1.05rem;margin-top:2px;">Shibuya Station Pocket Guide</span>'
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, 4 Dec 2026)
    __import__("hero_scene").scene("shibuya-scramble"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Station Guide • Japan · Published 4 Dec 2026 · __READ__ min read</div>',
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
for _bad in ("Ghibli", "Meitetsu", "Kintetsu", "Centrair", "Sakura-dori", "Taiko-dori", "nagoya-pocket", "Hida"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover Nagoya text in the Shibuya Station article: %r" % _bad)
# no prices in our own words (CLAUDE.md): no yen figures in the article's text, outside the partner blocks (which carry none either)
_txt = re.sub(r"<[^>]+>", " ", re.sub(r"<style[^>]*>.*?</style>", "", _vis_body, flags=re.S))
_yen = re.findall(r"[0-9][0-9,]*\s*(?:yen|円)|¥\s?[0-9]", _txt)
if _yen:
    die("a price in the article's own words (no prices in body copy): %r" % _yen[:5])
# the facts the note asks for (docs/research/shibuya-sources.md)
for _must in ("exit A8", "14F of Shibuya Scramble Square", "not</strong> the &ldquo;Sky Lobby&rdquo; on 11F of Shibuya Hikarie", "last entry 21:20",
              "every visitor&rsquo;s passport", "Leave suitcases", "18:00 to 05:00", "6:01", "19:45", "0:33", "0:48", "Miyamasuzaka East Gate",
              "Shibuya Fukuras", "Mark City", "WANDER COMPASS", "050-3816-2787", NONE_TXT):
    if _must not in page:
        die("a fact the note asks for is missing: %r" % _must)
# the note's "Not verified" list: no JR-side lockers or ATMs, no Keio or Metro first/last times, no locker prices, no bus timetable
for _no in (r"Keio[^.]{0,60}\b(first|last) train[^.]{0,20}\d{1,2}:\d\d", r"Ginza Line platform[^.]{0,40}\b\d?F\b", r"5:00\s*(?:to|~|&ndash;)\s*24:00"):
    if re.search(_no, _vis_body):
        die("an unverified fact is on the page: " + _no)
# D59: no outbound links except partner links (w97 checks the whole site too)
_PARTNER_HOSTS = ("getyourguide.com", "airalo", "tpx.li", "tpo.lu", "tp.media", "safetywing.com", "welcomepickups.com",
                  "packsmartapp.com", "wa.me", "whatsapp.com", "twitter.com", "x.com", "facebook.com", "linkedin.com", "pinterest.com", "instagram.com", "youtube.com", "trip.com",   # (our own social profiles, D62: w128; w97 checks the exact URLs)
                  "sakuramobile.jp", "tourradar.com")
for _h in re.findall(r'<a\b[^>]*\bhref="https?://([^/"]+)', page):
    if not any(p in _h for p in _PARTNER_HOSTS):
        die("outbound link that is not a partner link (D59): " + _h)

# every partner link on the page sends the referrer and is labelled sponsored (w72 checks this too)
for _a in re.findall(r'<a [^>]*href="https?://(?:www\.)?(?:getyourguide\.com|[a-z.]*airalo|airalo\.tpx\.li|[a-z.]*tpx\.li|[a-z.]*tpo\.lu)[^"]*"[^>]*>', page):
    _rel = re.search(r'rel="([^"]*)"', _a)
    if not _rel or not {"nofollow", "noopener", "sponsored"} <= set(_rel.group(1).split()) or "noreferrer" in _rel.group(1):
        die("partner link without rel=\"nofollow noopener sponsored\": %s" % _a[:160])
for _pid in ("gyg-shibuya-station", "gyg-shibuya-station-picks", "airalo-shibuya-station", "shibuya-station-luggage"):
    if len(re.findall(r'(?<![\[\'])data-ps-placement="%s"' % re.escape(_pid), page)) != 1:   # not the boxes' own querySelector
        die("placement %s not on the page exactly once" % _pid)
_hrefs = " ".join(re.findall(r'href="([^"]*)"', page)).lower() + " ".join(re.findall(r'data-ps-placement="([^"]*)"', page))
for _no in ("pickups-", "klook", "economybookings", "discovercars", "japan-bullettrain"):   # links and placements only (w53 adds the transfer box after)
    if _no in _hrefs:
        die("unexpected partner block on the Shibuya page: " + _no)
for _q in ("q=shibuya&", "cmp=ps-shibuya-station-guide-1", "cmp=ps-shibuya-station-guide-2", "cmp=ps-shibuya-station-guide-3"):
    if _q not in page:
        die("tours search missing: " + _q)
if page.count('<table class="checklist-table">') < 8:
    die("tables must use class checklist-table (%d)" % page.count('<table class="checklist-table">'))
if len(DESC) > 160:
    die("description longer than 160 characters (%d)" % len(DESC))
if page.index('id="exits"') > page.index('id="sky"') or page.index('id="airport"') > page.index('id="gyg-shibuya-station"' if 'id="gyg-shibuya-station"' in page else 'data-ps-placement="gyg-shibuya-station"'):
    die("utility first (D51): the exits and the airports must come before SHIBUYA SKY and the tours box")
# ---- Shibuya Station Pocket Guide: standalone page + service worker + manifest (works offline once visited)
POCKET_PATH = "/shibuya-pocket"
THEME = "#3b3290"   # indigo, the Shibuya evening; one colour per guide
GUIDE_ID = "shibuya"
AIRPORT_CODE = "SHIBUYA"
GA_ID = "G-0C4Z7VVGPE"
AUTO_INSTALL_SHEET = True   # False = never auto-open the install sheet on first visit (the quiet strip stays)
SPONSOR = None              # one labelled slot under the Find tab. Example:
# SPONSOR = {"id": "acme", "brand": "Acme Hotels", "line": "Rooms near the station", "cta": "See offer", "url": "https://example.com/shibuya"}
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
    if(/^tel:/i.test(h)){ var d=h.replace(/^tel:/i,'').replace(/[^0-9+]/g,''); var nm={'119':'fire_ambulance','110':'police','+815038162787':'visitor_hotline','+81334628311':'shibu_hachi_box'}; pgTrack('pg_call',{dest:nm[d]||d,where:whereNow()}); return; }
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
# ---- Find tab: what you need at the station, per part of it (T1 = the JR side: ground floor and 3F gates, the Yamanote Line and
#      the Narita Express; T2 = underground: the Tokyu and Tokyo Metro station with lettered exits). Where an official page did not
#      tell us, the answer says so (NONE_TXT) instead of guessing. No prices (luggage counters: "a fee").
_ASK = "Ask at SHIBU HACHI BOX on Hachiko Square (10:00 to 20:00), shibuya-san by the West Exit, or station staff."
_INFO = ("SHIBU HACHI BOX: Hachiko Square, 2 min from exit A8. 10:00 to 20:00, closed 29 Dec to 3 Jan. English, Wi-Fi, tickets. "
         "shibuya-san: Shibuya Fukuras ground floor, by the JR West Exit and the airport bus stop. 10:00 to 20:00, closed 1 to 3 Jan. "
         "Luggage, currency exchange, free Wi-Fi. WANDER COMPASS SHIBUYA: Tokyu B1F concourse. 10:00 to 19:00. Luggage, exchange. "
         "JR EAST Travel Service Center: just outside the JR South Gate.")
_EXITS = {
    "T1": "From JR: the Hachiko Gate (ground floor) for the Hachiko Exit, the Scramble Crossing and Hachiko. The South Gate (ground floor) "
          "for the West Exit (airport buses, shibuya-san, Mark City side) and the East Exit. The Central Gate (3F) for the Metro and Tokyu "
          "lines. The New South Gate (3F) has the JR lost and found.",
    "T2": "A8: the Scramble Crossing, Hachiko, JR, the Ginza Line. A5: Mark City, the Keio Inokashira Line, the West Exit buses, Shibuya "
          "Fukuras. A6: Q FRONT. A2: Bunkamura, SHIBUYA109. A0: the SHIBUYA109 side (4:35 to 0:45; weekends and holidays to 0:35). "
          "B5: the Ginza Line, Shibuya Hikarie. B6: JR, the East Exit buses, SHIBUYA SKY. B7: the East Exit plaza. B2: Miyashita Park. "
          "C1, C2: Shibuya Stream. A12: MAGNET.",
}
_JR = ("JR tracks (2F): 1 Yamanote Line for Shinjuku, Ikebukuro, Ueno. 2 for Shinagawa, Tokyo. 3 and 4: Saikyo and Shonan-Shinjuku "
       "Lines and the Narita Express (follow its signs). Gates: Hachiko and South on the ground floor; Central and New South on 3F. "
       "Ticket office and passport reader: ground floor, between the South Gate and the West Exit.")
_LINES = {
    "T1": "To the Tokyu lines, the Fukutoshin, Hanzomon and Ginza Lines: JR's Central Gate (3F). To the Keio Inokashira Line: the Hachiko "
          "Exit or the West Exit side.",
    "T2": "Tokyu Toyoko and Fukutoshin Lines: B5F, platforms 3 to 6. Den-en-toshi and Hanzomon Lines: B3F. Tokyu gates on B2F: Dogenzaka, "
          "Hachiko, Miyamasuzaka Central and East; on B3F the Shibuya Hikarie 1 and 2 gates. Ginza Line: exit B5 or A8 leads to it.",
}
_LOCK = ("Tokyu's map shows coin lockers at many points on B1F and B2F. On the JR side, and for sizes and prices: " + NONE_TXT)
_BAGS = ("shibuya-san (Shibuya Fukuras, ground floor, by the JR West Exit): luggage storage 10:00 to 19:30, a fee per bag; over 130 cm "
         "tall counts as oversized; can be full. WANDER COMPASS SHIBUYA (Tokyu B1F): luggage counter 10:00 to 19:00, a fee. SHIBUYA SKY "
         "takes no suitcases: leave them first.")
_CASH = ("Seven Bank ATM: B2F by the Miyamasuzaka East Gate (with Mitsui Sumitomo). Seven Bank takes cards issued abroad (Visa, "
         "Mastercard and others); some may not work, fees vary. Resona: B1F near A2/A3 and B2F by the Dogenzaka Gate. Mizuho: B2F near "
         "A12. Hours of the station ATMs: " + NONE_TXT + " Currency exchange: shibuya-san, WANDER COMPASS SHIBUYA.")
_AIRBUS = ("Airport buses: the stop in front of the JR West Exit, at shibuya-san (Shibuya Fukuras ground floor); buses to Haneda and "
           "Narita. Haneda Airport lists its Shibuya bus at Mark City, about 40 min. Underground, exit A5 leads to Mark City and Fukuras. "
           "Times and fares: " + NONE_TXT)
_TOILET = ("Toilets with accessible and baby facilities (Tokyu's map): B1F by exit A3 (first to last train), B2F near the Dogenzaka Gate, "
           "B2F by the Miyamasuzaka East Gate, by exit B7, and B4F. JR side: near the New South Gate (3F), by the South Gate and the "
           "Hachiko Gate. Lifts A to F up to the JR platforms.")
_WIFI = ("Free Wi-Fi at SHIBU HACHI BOX and shibuya-san. Pocket Wi-Fi to rent at shibuya-san and WANDER COMPASS SHIBUYA. "
         "Phone charging at shibuya-san.")
_SKY = ("SHIBUYA SKY: entrance and tickets on 14F of Shibuya Scramble Square, by the elevator from its outside ground floor. NOT the "
        "Sky Lobby on Shibuya Hikarie 11F. Underground: entrance B6. 10:00 to 22:30, last entry 21:20. No suitcases.")
_LOST = ("JR: lost and found next to the New South Gate (3F). Tokyu: lost-property office on B3F by the Shibuya Hikarie 2 gate. "
         "Other lines: " + NONE_TXT)
_UNWELL = ("Emergency, free, 24 hours: 119 for an ambulance or fire, 110 for the police (Help tab). Help in English: the Japan Visitor "
           "Hotline, 050-3816-2787, 24 hours. " + _ASK)
FINDER_DATA = {
    "terms": [["T1", "JR (ground floor and 3F)"], ["T2", "Underground (Tokyu, Metro)"]],
    "items": [
        ["exits", "Which exit?", _EXITS],
        ["jr", "JR gates and tracks", {"T1": _JR, "T2": _JR}],
        ["lines", "Tokyu, Metro, Keio", _LINES],
        ["airbus", "Airport buses", {"T1": _AIRBUS, "T2": _AIRBUS}],
        ["luggage", "Leave luggage", {"T1": _BAGS, "T2": _BAGS}],
        ["lockers", "Coin lockers", {"T1": _LOCK, "T2": _LOCK}],
        ["money", "Cash and ATMs", {"T1": _CASH, "T2": _CASH}],
        ["info", "Tourist information", {"T1": _INFO, "T2": _INFO}],
        ["toilet", "Toilets, lifts", {"T1": _TOILET, "T2": _TOILET}],
        ["wifi", "Wi-Fi", {"T1": _WIFI, "T2": _WIFI}],
        ["sky", "SHIBUYA SKY", {"T1": _SKY, "T2": _SKY}],
        ["lost", "Lost something", {"T1": _LOST, "T2": _LOST}],
        ["unwell", "Feeling unwell", {"T1": _UNWELL, "T2": _UNWELL}],
    ],
}

POCKET_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Shibuya Station Pocket Guide | PackSmart</title>
<meta name="description" content="A simple Shibuya Station helper that works offline: which exit, the JR tracks, the Narita Express and airport buses, luggage, ATMs and the way into Shibuya Sky. By PackSmart.">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="__GUIDE_URL__">
<meta name="theme-color" content="#1a1a3e">
<link rel="manifest" href="/shibuya-pocket.webmanifest">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/images/shibuya-apple-touch-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Shibuya">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<script>__PG_BOOT__</script>
<style>__CSS__</style>
</head>
<body>
<header class="top">
<div><strong>Shibuya Station Pocket Guide</strong><span class="by">by PackSmart &middot; 4 Dec 2026</span></div>
<div class="status" id="status" role="status">Checking...</div>
</header>
<button type="button" class="inst-strip" id="instStrip" hidden><span class="ico" aria-hidden="true">&#128242;</span><span><b>Add this to your home screen</b><br>so it works with no internet</span><span class="go">How</span></button>
<div class="panels" id="panels">
<section class="panel" id="p-find" role="tabpanel" aria-labelledby="t-find">
<button type="button" class="conn slim" id="domeBtn"><span class="ic" aria-hidden="true">&#128678;</span><span class="tx"><b>To the Scramble Crossing</b><small>Exit A8 underground, or the JR Hachiko Gate</small></span><span class="go" aria-hidden="true">&rsaquo;</span></button>
<p class="seg-h">Where in the station are you?</p>
<div class="seg" id="seg"></div>
<p class="seg-h" style="margin-top:14px">What do you need? <span class="small">Tap one.</span></p>
<div class="pager" id="pager"><div class="track" id="track"><div class="tiles pane" id="tiles"></div><div class="tiles pane off" id="tiles2" aria-hidden="true"></div></div></div>
<p class="hint">Not sure? Ask at SHIBU HACHI BOX on Hachiko Square (10:00 to 20:00) or station staff.</p>
<div id="sponsor" hidden></div>
<noscript><p class="card">This guide needs JavaScript. Please turn it on, or ask at the tourist information centre.</p></noscript>
</section>
<section class="panel" id="p-airport" role="tabpanel" aria-labelledby="t-airport" hidden>
<div class="heroline"><span class="big2">80&nbsp;min</span><span><b>Narita Express to Narita Terminal 1.</b><br>Tracks 3 and 4: follow the Narita Express signs.</span></div>
<ul class="lastl">
<li><span class="tm">6:01</span><span class="wh"><b>First Narita Express to Narita</b>Every day</span></li>
<li class="hot"><span class="tm">19:45</span><span class="wh"><b>Last Narita Express to Narita</b>After that, ask about the buses at shibuya-san</span></li>
<li><span class="tm">40&nbsp;min</span><span class="wh"><b>Bus to Haneda, from Mark City</b>Haneda stop 9 (T1), 10 (T2), 4 (T3)</span></li>
<li><span class="tm">23:07</span><span class="wh"><b>Last Narita Express in from Narita</b>Arrivals from 9:13</span></li>
</ul>
<div class="tiles" id="airTiles"></div>
<p class="hint">Trains from JR East&rsquo;s timetable; the bus stop from shibuya-san and Haneda Airport.</p>
</section>
<section class="panel" id="p-trains" role="tabpanel" aria-labelledby="t-trains" hidden>
<div class="heroline"><span class="big2">7&nbsp;min</span><span><b>To Shinjuku on the Yamanote Line, track 1.</b><br>Tokyo Station about 23 min, track 2.</span></div>
<ul class="lastl">
<li><span class="tm">4:37</span><span class="wh"><b>First Yamanote for Shinjuku</b>Track 1. For Shinagawa and Tokyo: 4:49, track 2</span></li>
<li class="hot"><span class="tm">0:33</span><span class="wh"><b>Last Yamanote for Shinjuku</b>Goes only as far as Ikebukuro</span></li>
<li class="hot"><span class="tm">0:48</span><span class="wh"><b>Last Yamanote for Shinagawa</b>Goes only as far as Osaki</span></li>
<li><span class="tm">2&nbsp;h</span><span class="wh"><b>Bus to Lake Kawaguchiko</b>Fujikyu highway bus, about 2 hours</span></li>
</ul>
<p class="small" style="text-align:center;margin:0 0 6px">JR East&rsquo;s December 2026 timetable. Tracks can change.</p>
<div class="tiles" id="trainTiles"></div>
<p class="hint">Follow the departure boards on the day.</p>
</section>
<section class="panel" id="p-sights" role="tabpanel" aria-labelledby="t-sights" hidden>
<div class="heroline"><span class="big2">14F</span><span><b>SHIBUYA SKY: the entrance is on 14F of Shibuya Scramble Square,</b><br>not Shibuya Hikarie 11F. Underground: B6.</span></div>
<ul class="lastl">
<li class="hot"><span class="tm">21:20</span><span class="wh"><b>Last entry to SHIBUYA SKY</b>Open 10:00 to 22:30. No suitcases</span></li>
<li><span class="tm">A8</span><span class="wh"><b>The Scramble Crossing and Hachiko</b>Exit A8, or the JR Hachiko Gate</span></li>
<li class="hot"><span class="tm">18:00</span><span class="wh"><b>No drinking on the street</b>Around the station, 18:00 to 05:00</span></li>
<li><span class="tm">20&nbsp;min</span><span class="wh"><b>Walk to Harajuku and Omotesando</b>Daikanyama about 15 min</span></li>
</ul>
<div class="tiles" id="sightTiles"></div>
<p class="hint">Hours change: check on the day.</p>
<p class="offer" id="toursOffer">Tours in Shibuya (partner link, needs internet): <a href="__GYG_POCKET__" target="_blank" rel="nofollow noopener sponsored">see what is on</a></p>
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
<p class="sec-h">At Hachiko Square only</p>
<a class="num air" href="tel:+81334628311"><span class="ni" aria-hidden="true">&#8505;&#65039;</span><span class="nt"><b>SHIBU HACHI BOX</b><span>03-3462-8311</span><small>Hachiko Square, 10:00 to 20:00</small></span></a>
</div>
<div class="tiles hnav" id="hnav2"></div>
</div>
</div></div>
<div class="quiet"><div class="card slim" id="shareCard" hidden><div class="row"><div><h2>Helping someone travel?</h2><p>Send them this guide for offline use.</p></div><button type="button" class="big" id="shareBtn">Send it</button></div></div>
<div class="card slim install" id="install"><div class="row"><div><h2>Keep this on your phone</h2><p>Add it to your home screen. Works offline.</p><p class="small" id="instDesk">Open this page on your phone, then add it to your home screen.</p></div><div id="instHow" hidden><button type="button" class="big" id="instBtn">Show me</button></div></div></div>
<p class="small">Details come from Tokyu, JR East, the Shibuya City Tourism Association, shibuya-san, SHIBUYA SKY, Haneda Airport, GO TOKYO, Shibuya City, Seven Bank and Fujikyu Bus, checked 4 December 2026. Timetables and hours change. If you cannot find something, ask at SHIBU HACHI BOX on Hachiko Square or station staff. Found something out of date? <a href="/contact">Tell us</a> (needs internet). We count anonymous taps to improve this guide: no name, no account. <a href="/privacy-policy">Privacy</a> &middot; <a href="#" id="pgOpt">Turn off counting</a>. The full guide is at <a href="__GUIDE_URL__">packsmartapp.com</a> (needs internet).</p></div>
</section>
</div>
<nav class="tabs" role="tablist" aria-label="Sections">
<button type="button" role="tab" id="t-find" data-tab="find" aria-selected="true"><span aria-hidden="true">&#128269;</span>Find</button>
<button type="button" role="tab" id="t-airport" data-tab="airport" aria-selected="false"><span aria-hidden="true">&#9992;&#65039;</span>Airport</button>
<button type="button" role="tab" id="t-trains" data-tab="trains" aria-selected="false"><span aria-hidden="true">&#128644;</span>Trains</button>
<button type="button" role="tab" id="t-sights" data-tab="sights" aria-selected="false"><span aria-hidden="true">&#127747;</span>Sights</button>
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
  var ICON={exits:'\\uD83D\\uDEAA',jr:'\\uD83D\\uDE83',lines:'\\uD83D\\uDE87',airbus:'\\uD83D\\uDE8C',luggage:'\\uD83E\\uDDF3',lockers:'\\uD83D\\uDCE6',money:'\\uD83D\\uDCB4',info:'\\u2139\\uFE0F',toilet:'\\uD83D\\uDEBB',wifi:'\\uD83D\\uDCF6',sky:'\\uD83C\\uDF03',lost:'\\uD83D\\uDCF1',unwell:'\\uD83C\\uDFE5'};
  var SHORT={exits:'Which exit?',jr:'JR gates, tracks',lines:'Tokyu, Metro, Keio',airbus:'Airport buses',luggage:'Leave luggage',lockers:'Coin lockers',money:'Cash, ATMs',info:'Tourist information',toilet:'Toilets, lifts',wifi:'Wi-Fi',sky:'SHIBUYA SKY',lost:'Lost something',unwell:'Feeling unwell'};
  var term='ALL', lastTile=null;
  try{ var s=localStorage.getItem('sbyTerm'); if(s&&/^(ALL|T1|T2)$/.test(s)) term=s; }catch(e){}
  function $(id){return document.getElementById(id);}
  /* side selector */
  var seg=$('seg');
  function segBtn(id,html,cls){
    var b=document.createElement('button'); b.type='button'; b.setAttribute('data-t',id); if(cls) b.className=cls;
    b.innerHTML=html; b.addEventListener('click',function(){ term=id; try{localStorage.setItem('sbyTerm',id);}catch(e){} paintSeg(); }); return b;
  }
  var CAP={T1:['Yamanote, Narita Express','JR'],T2:['Tokyu, Metro','Underground']};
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
  var LIST=['exits','jr','lines','airbus','luggage','lockers','money','info','toilet','wifi','sky','lost','unwell'].map(function(id){ return item(id); });
  LIST.forEach(function(it,n){
    var b=document.createElement('button'); b.type='button'; b.className='tile c'+(n%3); b.setAttribute('data-id',it[0]);
    var ic=document.createElement('span'); ic.className='ic'; ic.setAttribute('aria-hidden','true'); ic.textContent=ICON[it[0]]||'\\u2022';
    var tx=document.createElement('span'); tx.className='tx'; tx.textContent=SHORT[it[0]]||it[1];
    b.appendChild(ic); b.appendChild(tx);
    b.addEventListener('click',function(){ openSheet(it,b); });
    (n<MAIN?tiles:tiles2).appendChild(b);
    if(n===MAIN-1){ tiles.appendChild(pill('pgnext','\\u2192','More','Toilets, Wi-Fi, Shibuya Sky, help',function(){ slideTo(1); })); }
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
  var NONE='We did not find this on the official station pages. Please ask station staff.';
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
  function src(t){ return '<p class="sm">Source: '+t+', checked 4 December 2026.</p>'; }
  /* Airport tab (JR East's timetable; the bus stop from shibuya-san and Haneda Airport's bus page; times from the tourism association) */
  function nexHTML(){
    return '<p class="n2"><b>Narita Express to Narita Airport</b>: about <b>80 min</b> to Terminal 1, from <b>track 3 or 4</b>: follow the Narita Express signs.</p>'
      +'<ul class="pl"><li><b>First 6:01.</b> Then 6:40, 7:13, 7:33, 8:10, 9:11 (9:10 Sat and holidays), 9:45.</li>'
      +'<li>10:14 to 16:44 at :14 and :44 past each hour. Then 17:15, 17:45, 18:15, 18:45.</li>'
      +'<li><b>Last 19:45.</b></li>'
      +'<li>Example: 8:10 Shibuya, 8:18 Shinagawa, 9:25 Terminal 2&middot;3, 9:29 Terminal 1.</li>'
      +'<li>Ticket office and reserved-seat ticket machine: ground floor, outside the gates, between the South Gate and the West Exit.</li></ul>'
      +src('JR East')+more('#airport');
  }
  function nexInHTML(){
    return '<p class="n2"><b>Narita Express from Narita to Shibuya</b>: arrivals from <b>9:13</b> (9:14 Sat and holidays) to <b>23:07</b>.</p>'
      +'<ul class="pl"><li>At Shibuya, leave by the JR <b>Hachiko Gate</b> for the Scramble Crossing, or the <b>South Gate</b> for the West and East Exits.</li>'
      +'<li>For the Tokyu and Metro lines, use the <b>Central Gate</b> on 3F.</li></ul>'
      +src('JR East')+more('#airport');
  }
  function busStopHTML(){
    return '<p class="n2"><b>The airport bus stop</b> is right in front of the <b>JR West Exit</b>, at <b>shibuya-san</b> on the ground floor of Shibuya Fukuras.</p>'
      +'<ul class="pl"><li>Buses from Narita and Haneda arrive here; shibuya-san lists buses to Haneda and to Narita.</li>'
      +'<li>From JR: the South Gate, then the West Exit, about 1 min. Underground: exit A5.</li>'
      +'<li>Times and fares: '+NONE+' shibuya-san (10:00 to 20:00) can tell you the next bus.</li></ul>'
      +src('shibuya-san and Tokyu')+more('#airport');
  }
  function hanedaHTML(){
    return '<p class="n2"><b>To Haneda Airport</b>: about <b>45 min by train</b>, or the <b>bus</b>.</p>'
      +'<ul class="pl"><li><b>Bus:</b> Haneda Airport lists Shibuya Station (<b>Mark City</b>), about 40 min; at Haneda, stop 9 (Terminal 1), 10 (Terminal 2), 4 (Terminal 3).</li>'
      +'<li>The tourism association gives 55 min by limousine bus and 45 min by train.</li>'
      +'<li>Underground, exit A5 leads to Mark City.</li></ul>'
      +src('Haneda Airport and the Shibuya City Tourism Association')+more('#airport');
  }
  function naritaBusHTML(){
    return '<p class="n2"><b>Bus to Narita</b>: about <b>1 h 55 min</b> by airport limousine bus (the tourism association).</p>'
      +'<ul class="pl"><li>From the stop in front of the JR West Exit, at shibuya-san.</li>'
      +'<li>Times and fares: '+NONE+'</li>'
      +'<li>By train (Narita Express): about 80 min to Terminal 1.</li></ul>'
      +src('the Shibuya City Tourism Association and shibuya-san')+more('#airport');
  }
  function arriveHTML(){
    return '<ul class="pl"><li><b>Scramble Crossing and Hachiko:</b> JR Hachiko Gate, or exit A8 underground.</li>'
      +'<li><b>Bags first?</b> shibuya-san (by the bus stop, 10:00 to 19:30) or WANDER COMPASS SHIBUYA (Tokyu B1F, 10:00 to 19:00), a fee.</li>'
      +'<li><b>Cash:</b> Seven Bank ATM on B2F by the Miyamasuzaka East Gate.</li>'
      +'<li><b>Hotel near Mark City, Excel Hotel or Cerulean Tower?</b> Exit A5.</li></ul>'
      +src('Tokyu, JR East and shibuya-san')+more('#exits');
  }
  /* Trains tab */
  function yamanoteHTML(){
    return '<p class="n2"><b>Yamanote Line</b>: <b>track 1</b> for Shinjuku, Ikebukuro, Ueno; <b>track 2</b> for Shinagawa, Tokyo.</p>'
      +'<ul class="pl"><li>Shinjuku about 7 min, Tokyo Station about 23 min (the tourism association).</li>'
      +'<li><b>First:</b> 4:37 (track 1), 4:49 (track 2).</li>'
      +'<li><b>Last:</b> 0:33 track 1, to Ikebukuro only; 0:48 track 2, to Osaki only.</li></ul>'
      +src('JR East and the Shibuya City Tourism Association')+more('#last-trains');
  }
  function tracksHTML(){
    return '<ul class="pl"><li><b>1</b> Yamanote Line for Shinjuku, Ikebukuro, Ueno.</li>'
      +'<li><b>2</b> Yamanote Line for Shinagawa, Hamamatsucho, Tokyo.</li>'
      +'<li><b>3</b> Saikyo Line for Shinjuku, Ikebukuro, Omiya; Shonan-Shinjuku Line for Omiya, Utsunomiya, Takasaki; Narita Express.</li>'
      +'<li><b>4</b> Saikyo Line for Ebisu, Osaki, the Rinkai and Sotetsu Lines; Shonan-Shinjuku Line for Yokohama, Ofuna, Odawara, Zushi; Narita Express.</li>'
      +'<li>JR&rsquo;s platforms are on 2F; lifts A to F.</li></ul>'
      +src('JR East')+more('#jr');
  }
  function gatesHTML(){
    return '<ul class="pl"><li><b>Hachiko Gate</b> (ground floor): Hachiko Exit, Miyamasuzaka Exit.</li>'
      +'<li><b>South Gate</b> (ground floor): the West Exit and the East Exit.</li>'
      +'<li><b>Central Gate</b> (3F): for the Ginza, Hanzomon and Fukutoshin Lines and the Tokyu lines.</li>'
      +'<li><b>New South Gate</b> (3F): lost and found next to it.</li>'
      +'<li>JR EAST Travel Service Center: just outside the South Gate.</li></ul>'
      +src('JR East')+more('#jr');
  }
  function tokyuHTML(){
    return '<ul class="pl"><li><b>Tokyu Toyoko and Fukutoshin Lines:</b> B5F, platforms 3 to 6.</li>'
      +'<li><b>Den-en-toshi and Hanzomon Lines:</b> B3F.</li>'
      +'<li>Tokyu gates on B2F: Dogenzaka, Hachiko, Miyamasuzaka Central, Miyamasuzaka East. On B3F: Shibuya Hikarie 1 and 2.</li>'
      +'<li>Lost property: B3F by the Shibuya Hikarie 2 gate.</li></ul>'
      +src('Tokyu')+more('#lines');
  }
  function ginzaHTML(){
    return '<p class="n2"><b>Ginza Line and Keio Inokashira Line</b></p>'
      +'<ul class="pl"><li><b>Ginza Line:</b> exits B5 and A8 lead to it; from JR, the Central Gate (3F).</li>'
      +'<li><b>Keio Inokashira Line:</b> exit A5; from JR, the Hachiko Exit or the West Exit side.</li>'
      +'<li>Platforms, first and last trains: '+NONE+'</li></ul>'
      +src('Tokyu and JR East')+more('#lines');
  }
  function lastHTML(){
    return '<p class="n2"><b>Last trains from Shibuya</b> (JR East, every day):</p>'
      +'<ul class="pl"><li><b>0:33</b> Yamanote, track 1, to Ikebukuro only.</li>'
      +'<li><b>0:48</b> Yamanote, track 2, to Osaki only.</li>'
      +'<li><b>19:45</b> the last Narita Express to Narita.</li>'
      +'<li>Exit A0 closes 0:45 (weekends and holidays 0:35).</li>'
      +'<li>Tokyu, Metro and Keio: '+NONE+'</li></ul>'
      +src('JR East and Tokyu')+more('#last-trains');
  }
  function fujiHTML(){
    return '<p class="n2"><b>Mt Fuji and Lake Kawaguchiko</b>: Fujikyu Bus lists highway buses from Shibuya, about <b>2 hours</b>.</p>'
      +'<ul class="pl"><li>Gotemba Premium Outlets lists a direct bus from <b>Shibuya Mark City</b> (exit A5).</li>'
      +'<li>Times and seats: on the bus companies&rsquo; own pages.</li></ul>'
      +src('Fujikyu Bus and Gotemba Premium Outlets')+more('#getting-around')
      +'<p class="sm"><a href="/blog/mt-fuji-day-trip?src=pk_shibuya">Our Mt Fuji day trips guide</a> (needs internet)</p>';
  }
  function walkHTML(){
    return '<ul class="pl"><li><b>On foot:</b> about 20 min to Aoyama, Omotesando and Harajuku; about 15 min to Daikanyama.</li>'
      +'<li><b>Yamanote Line:</b> Shinjuku about 7 min; Tokyo Station about 23 min.</li></ul>'
      +src('the Shibuya City Tourism Association')+more('#getting-around')
      +'<p class="sm"><a href="/blog/shinjuku-station-guide?src=pk_shibuya">Our Shinjuku Station guide</a> (needs internet)</p>';
  }
  /* Sights tab */
  function skyHTML(){
    return '<p class="n2"><b>SHIBUYA SKY</b>: entrance and ticket counter on <b>14F of Shibuya Scramble Square</b>. Take the elevator from the building&rsquo;s outside ground floor.</p>'
      +'<ul class="pl"><li><b>Not</b> the Sky Lobby on 11F of Shibuya Hikarie: many people mix them up.</li>'
      +'<li>Underground: entrance <b>B6</b>. From JR, head for the East Exit via the Central or South Gate. From the Ginza Line, the gate for Scramble Square, then left.</li>'
      +'<li>10:00 to 22:30, <b>last entry 21:20</b>; tickets 10:00 to 21:20. Closed 1 January.</li></ul>'
      +src('SHIBUYA SKY')+more('#sky');
  }
  function skyRulesHTML(){
    return '<p class="n2"><b>SHIBUYA SKY: before you go up</b></p>'
      +'<ul class="pl"><li><b>No suitcases or large bags:</b> only small lockers on 46F. Leave big bags first (shibuya-san or WANDER COMPASS SHIBUYA, a fee).</li>'
      +'<li><b>Passports:</b> tickets bought on the official site by people living outside Japan, or through some resellers, need every visitor&rsquo;s passport.</li>'
      +'<li>No re-entry. Tripods and selfie sticks only indoors on 46F.</li>'
      +'<li><b>Weather:</b> the roof can close without notice for rain, lightning, strong wind or heat; no refunds once inside.</li></ul>'
      +src('SHIBUYA SKY')+more('#sky');
  }
  function scrambleHTML(){
    return '<p class="n2"><b>The Scramble Crossing</b>: upwards of 1,000 people cross at a time (GO TOKYO). Free.</p>'
      +'<ul class="pl"><li>Exit <b>A8</b> underground, or the JR <b>Hachiko Gate</b>.</li>'
      +'<li>Cross from the station end towards Shibuya Center Gai.</li>'
      +'<li>Created in 1973 (the tourism association&rsquo;s map).</li></ul>'
      +src('GO TOKYO, Tokyu and the Shibuya City Tourism Association')+more('#scramble');
  }
  function hachikoHTML(){
    return '<p class="n2"><b>Hachiko</b>: the statue is on Hachiko Square, by exit A8.</p>'
      +'<ul class="pl"><li>The statue there now is the second one, unveiled on 15 August 1948.</li>'
      +'<li>A memorial service is held there every 8 April.</li>'
      +'<li>SHIBU HACHI BOX, the tourist information centre, is on the square: 10:00 to 20:00.</li></ul>'
      +src('the Shibuya City Tourism Association')+more('#scramble');
  }
  function drinkHTML(){
    return '<p class="n2"><b>No drinking on the street</b> around Shibuya Station, every day from <b>18:00 to 05:00</b> the next morning.</p>'
      +'<ul class="pl"><li>Shibuya City: on the street, in parks and in other public places around the station.</li></ul>'
      +src('Shibuya City')+more('#scramble');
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
  addTiles('airTiles',[['\\uD83D\\uDE84','Narita Express to Narita',nexHTML],['\\uD83D\\uDE86','Narita Express in',nexInHTML],['\\uD83D\\uDE8F','The airport bus stop',busStopHTML],['\\u2708\\uFE0F','To Haneda',hanedaHTML],['\\uD83D\\uDE8C','Bus to Narita',naritaBusHTML],['\\uD83D\\uDEAA','Arriving at Shibuya',arriveHTML]]);
  addTiles('trainTiles',[['\\uD83D\\uDE83','Yamanote Line',yamanoteHTML],['\\uD83D\\uDD22','JR tracks',tracksHTML],['\\uD83C\\uDFAB','JR gates',gatesHTML],['\\uD83D\\uDE87','Tokyu, Fukutoshin, Hanzomon',tokyuHTML],['\\uD83D\\uDE88','Ginza Line, Keio',ginzaHTML],['\\uD83C\\uDF19','Last trains',lastHTML],['\\uD83D\\uDDFB','Mt Fuji buses',fujiHTML],['\\uD83D\\uDEB6','Walking, Shinjuku',walkHTML]]);
  addTiles('sightTiles',[['\\uD83C\\uDF03','SHIBUYA SKY: the way in',skyHTML],['\\uD83E\\uDDF3','SHIBUYA SKY: bags, passports',skyRulesHTML],['\\uD83D\\uDEA6','Scramble Crossing',scrambleHTML],['\\uD83D\\uDC15','Hachiko',hachikoHTML],['\\uD83C\\uDF7A','Drinking rule',drinkHTML]]);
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
  function scrambleGoHTML(){
    return '<p class="n2">To the <b>Scramble Crossing</b> and <b>Hachiko</b>: underground, take <b>exit A8</b>. From the JR lines, leave by the <b>Hachiko Gate</b> on the ground floor.</p>'
      +'<ul class="pl"><li>Exit A8 also leads to the JR lines, the Ginza Line and the West Exit buses.</li>'
      +'<li>SHIBU HACHI BOX (tourist information) is on Hachiko Square, about 2 min from A8.</li>'
      +'<li>No drinking on the street around the station, 18:00 to 05:00.</li></ul>'
      +src('Tokyu, JR East and the Shibuya City Tourism Association')+more('#exits');
  }
  $('domeBtn').addEventListener('click',function(){ try{ pgTrack('pg_tile',{tab:'find',item:'scramble_shortcut'}); }catch(e){} openInfo('\\uD83D\\uDEA6','To the Scramble Crossing',scrambleGoHTML(),$('domeBtn')); });
  /* offline status and install */
  var st=$('status'), saved=false;
  function paint(){
    if(!navigator.onLine){ st.className='status off'; st.textContent=saved?'Offline: saved copy':'Offline'; }
    else if(saved){ st.className='status saved'; st.textContent='Saved for offline use'; }
    else { st.className='status'; st.textContent='Online'; }
  }
  window.addEventListener('online',paint); window.addEventListener('offline',paint); paint();
  if('serviceWorker' in navigator){
    navigator.serviceWorker.register('/shibuya-sw.js',{scope:'/shibuya-pocket',updateViaCache:'none'})
      .then(function(){ return navigator.serviceWorker.ready; })
      .then(function(){ return caches.has('shibuya-pocket-v1'); })
      .then(function(ok){ saved=!!ok; if(!saved){ setTimeout(function(){ caches.has('shibuya-pocket-v1').then(function(k){ saved=!!k; paint(); }); },2500);} paint(); })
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
  function needed(){ return mobile&&!standalone&&flag('sbyInstalled')!=='1'; }
  function refresh(){
    var n=needed(); strip.hidden=!n;
    $('instHow').hidden=!n; $('instDesk').hidden=mobile;
    if(standalone||flag('sbyInstalled')==='1'){ $('install').hidden=true; }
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
  function markInstalled(){ flag('sbyInstalled','1'); refresh(); }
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
    ['go','\U0001F687','Subway','地下鉄はどこですか？','Chikatetsu wa doko desu ka?','Where is the subway?'],
    ['go','\U0001F6A6','Scramble Crossing','スクランブル交差点はどこですか？','Sukuranburu kousaten wa doko desu ka?','Where is the Scramble Crossing?'],
    ['go','\U0001F415','Hachiko','ハチ公像はどこですか？','Hachikou-zou wa doko desu ka?','Where is the Hachiko statue?'],
    ['go','\U0001F303','SHIBUYA SKY','渋谷スカイの入口はどこですか？','Shibuya Sukai no iriguchi wa doko desu ka?','Where is the SHIBUYA SKY entrance?'],
    ['go','\U0001F689','Shibuya Station?','これは渋谷駅に行きますか？','Kore wa Shibuya-eki ni ikimasu ka?','Does this go to Shibuya Station?'],
    ['go','\U0001F4DE','Call a taxi','タクシーを呼んでください。','Takushii o yonde kudasai.','Please call a taxi.'],
    ['go','\U0001F4CD','Take me here','この住所までお願いします。','Kono juusho made onegai shimasu.','Please take me to this address. Show the address on your phone.'],
    ['stn','\U0001F6AA','Exit A8','A8出口はどこですか？','Ee-hachi deguchi wa doko desu ka?','Where is exit A8?'],
    ['stn','\U0001F6AA','Hachiko Gate','ハチ公改札はどこですか？','Hachikou kaisatsu wa doko desu ka?','Where is the Hachiko Gate?'],
    ['stn','\U0001F684','Narita Express','成田エクスプレスの乗り場はどこですか？','Narita Ekusupuresu no noriba wa doko desu ka?','Where do I board the Narita Express?'],
    ['stn','\U0001F68C','Airport bus','空港バスの乗り場はどこですか？','Kuukou basu no noriba wa doko desu ka?','Where is the airport bus stop?'],
    ['stn','\U0001F683','Yamanote Line','山手線のホームはどこですか？','Yamanote-sen no hoomu wa doko desu ka?','Where is the Yamanote Line platform?'],
    ['stn','\U0001F688','Ginza Line','銀座線はどこですか？','Ginza-sen wa doko desu ka?','Where is the Ginza Line?'],
    ['stn','\U0001F3AB','JR Pass OK?','ジャパン・レール・パスは使えますか？','Japan Reeru Pasu wa tsukaemasu ka?','Can I use the Japan Rail Pass?'],
    ['stn','\U0001F4BA','Reserve a seat','指定席をお願いします。','Shiteiseki o onegai shimasu.','A reserved seat, please.'],
    ['stn','\U0001F9F3','Leave my luggage','荷物を預けられる所はありますか？','Nimotsu o azukerareru tokoro wa arimasu ka?','Is there somewhere I can leave my luggage?'],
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
  var askCat='basics'; try{ var sc=localStorage.getItem('sbyAskCat'); if(sc&&ASKC.some(function(c){return c[0]===sc;})) askCat=sc; }catch(e){}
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
    b.addEventListener('click',function(){ askCat=c[0]; try{localStorage.setItem('sbyAskCat',c[0]);}catch(e){} paintAsk(); });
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
    $('shareBtn').addEventListener('click',function(){ try{ navigator.share({title:'Shibuya Station Pocket Guide',url:location.origin+location.pathname+'?src=share'}); }catch(e){} });
  }
  window.addEventListener('beforeinstallprompt',function(e){ e.preventDefault(); dp=e; });
  window.addEventListener('appinstalled',function(){ pgTrack('pg_installed',{via:'browser'}); markInstalled(); if(!inst.hidden) closeSheet(); });
  /*__PG_HOOKS__*/
  refresh();
  if(needed()&&!flag('sbyIntro')&&AUTO_INSTALL_SHEET){ flag('sbyIntro','1'); setTimeout(function(){ if(sheet.hidden&&inst.hidden){ instVia='auto'; openInst(); } },700); }
})();
</script>
</body>
</html>
"""
_GYG_POCKET = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-shibuya-pocket" % (quote("shibuya"), GYG_PARTNER)
POCKET_HTML = (POCKET_HTML.replace("__CSS__", POCKET_CSS).replace("__FINDER_JSON__", json.dumps(FINDER_DATA, ensure_ascii=False)).replace("__KLP_JSON__", json.dumps({k: v for k, v in KLK.items() if v}))
               .replace("__PG_BOOT__", PG_BOOT).replace("/*__PG_HOOKS__*/", PG_HOOKS).replace("__GUIDE_URL__", URL)
               .replace("__GYG_POCKET__", html.escape(_GYG_POCKET)))
if re.search(r"\b(India|Indian|INR|Rs\.?|rupee|lakh|Aadhaar|UPI|VFS|BLS)\b|₹", re.sub(r"<script[^>]*>.*?</script>", "", POCKET_HTML, flags=re.S)):
    die("neutral-rule violation in the pocket guide")
for _bad in ("nagoya-pocket", "ngyTerm", "ngyInstalled", "ngyIntro", "ngyAskCat", "Ghibli", "Meitetsu", "Kintetsu", "Centrair", "Sakura-dori", "Taiko-dori", "shinkGoHTML"):
    if _bad in POCKET_HTML:
        die("leftover Nagoya text in the Shibuya Station Pocket Guide: %r" % _bad)
for _n in ("3816-3787", "3510-0110", "541-4301", "581-0100", "551-6115", "551-6111", "671-4151"):
    if _n in POCKET_HTML:
        die("a phone number we do not print is in the Pocket Guide: " + _n)
if re.search(r"(?i)\bklook\b|lawson", POCKET_HTML):
    die("a ticket seller named in the Pocket Guide")
_pvis = re.sub(r"<[^>]+>", " ", POCKET_HTML)
if re.findall(r"[0-9][0-9,]*\s*(?:yen|円)|¥\s?[0-9]", _pvis):
    die("a price in the Pocket Guide: %r" % re.findall(r"[0-9][0-9,]*\s*(?:yen|円)|¥\s?[0-9]", _pvis)[:5])
if re.search(r"__[A-Z][A-Z_]+__", POCKET_HTML):
    die("placeholder left in the Shibuya Station Pocket Guide: %r" % re.search(r"__[A-Z][A-Z_]+__", POCKET_HTML).group(0))
for _bad in (" app.", " app ", "free Pocket", "Install the", "Install this"):
    if _bad in re.sub(r"<script[^>]*>.*?</script>", "", POCKET_HTML, flags=re.S):
        die("Pocket Guide wording rule: %r" % _bad)

POCKET_SW = """/* Shibuya Station Pocket Guide service worker. Bump V when the page changes shape. */
var V='shibuya-pocket-v1';
var PAGE='/shibuya-pocket';
var SHELL=[PAGE,'/shibuya-pocket.webmanifest','/favicon-32.png','/images/shibuya-icon-v2-192.png','/images/shibuya-icon-v2-512.png','/images/shibuya-icon-v2-maskable-512.png','/images/shibuya-apple-touch-180.png'];
self.addEventListener('install',function(e){
  e.waitUntil(caches.open(V).then(function(c){return c.addAll(SHELL);}).then(function(){return self.skipWaiting();}));
});
self.addEventListener('activate',function(e){
  e.waitUntil(caches.keys().then(function(ks){
    return Promise.all(ks.filter(function(k){return k.indexOf('shibuya-pocket-')===0&&k!==V;}).map(function(k){return caches.delete(k);}));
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
    "name": "Shibuya Station Pocket Guide",
    "short_name": "Shibuya",
    "description": "A simple Shibuya Station helper that works offline: which exit, the JR tracks, the Narita Express and airport buses, luggage, ATMs and the way into Shibuya Sky.",
    "start_url": POCKET_PATH,
    "scope": POCKET_PATH,
    "display": "standalone",
    "background_color": THEME,
    "theme_color": "#1a1a3e",
    "lang": "en",
    "icons": [
        {"src": "/images/shibuya-icon-v2-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "/images/shibuya-icon-v2-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "/images/shibuya-icon-v2-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}, indent=2) + "\n"
PUB = os.path.join(ROOT, "public")
for _ic in ("shibuya-icon-v2-192.png", "shibuya-icon-v2-512.png", "shibuya-icon-v2-maskable-512.png", "shibuya-apple-touch-180.png"):
    if not os.path.isfile(os.path.join(PUB, "images", _ic)):
        die("pocket guide icon missing: public/images/" + _ic + " (the service worker would fail to install without it)")

# ---- anchors for the Japan guide link, the blog card, the sitemap and the Shinjuku guide: check everything before writing
MARK = "shibuya-station-guide link"
jp = open(TEMPLATE, encoding="utf-8").read()
jp_new = jp
if MARK not in jp:
    anchor = re.search(r'(<!-- shinjuku-station-guide link -->\s*<p>.*?</p>)', jp, re.S)
    if not anchor:
        die("anchor for the Japan guide link (Shinjuku Station sentence) not found")
    add = ('\n\n<!-- %s -->\n<p>Staying in Shibuya, or going to the Scramble Crossing? Our <a href="/blog/%s">Shibuya Station guide</a> covers which exit, '
           'the JR tracks, the Narita Express and the airport buses, luggage and ATMs, the first and last trains, and the way into SHIBUYA SKY.</p>') % (MARK, SLUG)
    jp_new = jp.replace(anchor.group(1), anchor.group(1) + add, 1)

bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/nagoya-station-guide" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Nagoya Station guide card (anchor for the new card) was not found: run w123 first")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Shibuya Station guide: title card with the Scramble Crossing" width="680" height="340" loading="lazy">\n'
            '            <div class="blog-card-body">\n'
            '                <span class="tag">Station Guide</span>\n'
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
rx = re.compile(r"(<loc>%s/blog/japan-travel-packing-guide</loc>\s*<lastmod>)[^<]*(</lastmod>)" % re.escape(SITE))
if not rx.search(sm):
    die("sitemap entry for the Japan guide not found")
sm = rx.sub(lambda _m: _m.group(0) if re.search(r"<lastmod>([^<]*)", _m.group(0)).group(1) >= TODAY else _m.group(1) + TODAY + _m.group(2), sm, count=1)  # only move the date forward

# ---- a link from the Shinjuku Station guide (indexed) to this page, before its "Day trips from Shinjuku" section
#      (idempotent: marker ps-sby-link). The Shinjuku guide is regenerated earlier in the chain (w39), so this runs again after.
if not os.path.isfile(SJ_GUIDE):
    die("Shinjuku Station guide not found: " + SJ_GUIDE)
sj = open(SJ_GUIDE, encoding="utf-8").read()
sj_new = sj
if "ps-sby-link" not in sj:
    _h = list(re.finditer(r'<h2 id="daytrips">', sj))
    if len(_h) != 1:
        die("Shinjuku Station guide: the day trips heading (anchor for the link) was not found once")
    _link = ('<p id="ps-sby-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">'
             'Going on to Shibuya, 7 minutes away on the Yamanote Line? Our <a href="/blog/%s?src=sj_guide" style="color:#00C9A7;text-decoration:underline;">Shibuya Station guide</a> '
             'covers which exit for the Scramble Crossing, the airport buses, luggage and the way into SHIBUYA SKY.</p>\n\n') % SLUG
    sj_new = sj[:_h[0].start()] + _link + sj[_h[0].start():]


def make_card_img(write=False):
    """A plain dark title card (as nagoya-station-card-680.webp): no photo, so a name and the crossing's zebra stripes."""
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
    c0, c1 = (15, 15, 35), (59, 50, 144)
    for y in range(H * S):
        for x in range(W * S):
            t = min(1.0, max(0.0, (x / (W * S)) * 0.55 + (y / (H * S)) * 0.45))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3))
    d = ImageDraw.Draw(im)
    big = ImageFont.truetype(fb, 46 * S)
    small = ImageFont.truetype(fr, 21 * S)
    d.text((44 * S, 112 * S), "Shibuya", font=big, fill=(255, 255, 255))
    d.text((44 * S, 166 * S), "Station", font=big, fill=(255, 255, 255))
    d.text((46 * S, 238 * S), "Exits, airports, Shibuya Sky", font=small, fill=(201, 209, 240))
    # the crossing from above: grey asphalt, two sets of zebra stripes crossing, and the diagonal ones
    ox, oy = 535 * S, 175 * S

    def P(x, y):
        return (ox + x * S, oy + y * S)
    d.ellipse(P(-112, -112) + P(112, 112), fill=(46, 48, 72))
    white = (236, 238, 246)
    for k in range(-3, 4):   # across the road, left to right and top to bottom, inside the circle
        d.rectangle(P(k * 18 - 5, -90) + P(k * 18 + 5, -60), fill=white)
        d.rectangle(P(k * 18 - 5, 60) + P(k * 18 + 5, 90), fill=white)
        d.rectangle(P(-90, k * 18 - 5) + P(-60, k * 18 + 5), fill=white)
        d.rectangle(P(60, k * 18 - 5) + P(90, k * 18 + 5), fill=white)
    for k in range(-3, 4):   # the diagonal stripes through the middle
        cx, cy = k * 13, k * 13
        d.polygon([P(cx - 12, cy + 2), P(cx - 2, cy - 12 + 0), P(cx + 2, cy - 8), P(cx - 8, cy + 6)], fill=white)
        d.polygon([P(-cx - 2, cy - 12), P(-cx + 12, cy + 2), P(-cx + 8, cy + 6), P(-cx - 2 + 0, cy - 8)], fill=white)
    d.ellipse(P(-112, -112) + P(112, 112), outline=(0, 201, 167), width=4 * S)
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
for _name, _content in (("shibuya-pocket.html", POCKET_HTML), ("shibuya-sw.js", POCKET_SW), ("shibuya-pocket.webmanifest", POCKET_MANIFEST)):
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
if sj_new != sj:
    open(SJ_GUIDE, "w", encoding="utf-8").write(sj_new)
    changed.append("shinjuku-station-guide.html (link to this page)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
