#!/usr/bin/env python3
"""
w112: new page /blog/hakuba (1 Dec 2026). Hakuba in winter 2026/27, for a ski or snow trip: getting there from Tokyo
(the Hokuriku Shinkansen to Nagano and the Alpico express bus with its winter timetable, reserved and non-reserved runs,
fares and the East Exit stop; the direct highway bus from Busta Shinjuku; the Azusa from Shinjuku; the airport buses,
which could not be confirmed; the Japan Rail Pass), from Kanazawa, Itoigawa, Osaka, Nagoya and Matsumoto; arriving (the
Happo Information Center, Hakuba Station, cash); the Hakuba Valley shuttle buses, night buses and taxis; the
All-Mountain Pass and the ten resorts; snow and mountain safety in the official words; JMA's winter averages; the
village's manners ordinance; help; and Hakuba outside the ski season. An article without its own Pocket Guide (like
Shirakawa-go, w110): it points to the Tokyo Station guide and its Pocket Guide. Built from the Shirakawa-go generator
(w110): same template, helpers, TOC tiles, FAQ, related posts and the one Sources list; the tours box and its picks row
as in w110; the Shinkansen tickets box copied from the Shin-Osaka guide as w109 does. Official sources are NAMED in
plain text, never linked (D59).

Run from the repo root:  python3 tools/w112_hakuba_page.py   (right after w111 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (the hub card after Takayama), w75 (Packy, topic "japan",
starters "hakuba"), w76, w77 (band, kind "central"), w79, w87, w92, w97 and w72 (see CLAUDE.md for the order).
A card on /blog (this script). Since w131 (3 Dec 2026) the "From Kanazawa, Osaka, Nagoya and Matsumoto" section ends with a
link to the Tateyama Kurobe Alpine Route (marker ps-alpine-link, /blog/tateyama-kurobe-alpine-route, which w131 builds
right after w130; its Ogizawa end is a bus ride from Shinano-Omachi, from toyama-sources.md).

Facts: ONLY from docs/research/hakuba-sources.md (read 1 Dec 2026 from the Hakuba Valley Promotion Board, Alpico, JR
East, the Japan Rail Pass site, Hakuba Village, Hakuba Happo-one, Nagano Prefecture, the Nagano Prefectural Police, the
Japan Meteorological Agency and JNTO), plus 110, 119 and the Japan Visitor Hotline from
docs/research/japan-basics-sources.md. The note's "Gaps / blocked" section is obeyed: no airport bus times or fares
(Alpico's own pages conflict); where sources conflict both are given (the Line-V shuttle fare, the Shinjuku bus fares,
the lift card deposit, where the daily Azusa ends); no ATM, locker or tourist desk is claimed for Hakuba Station; no
resort season dates beyond Happo-one's price periods and Goryu's night-operation period; no night-skiing hours; no
shuttle times (they could not be read off the sheet); the manners ordinance's fine amounts are not on its flyer, so
none are given. Safety: the official rules and leaflets are quoted, with no advice of our own on insurance, skiing
ability or the backcountry. Partner names and partner prices never appear in our own words (D47); official fares and
lift-pass prices are given, as on the other route articles.

Photos: the owner's own, taken in October 2026 (autumn, no snow), so they sit only in the non-winter places: the intro,
the lift passes and resorts section (captioned as October) and "Hakuba outside the ski season". Never under the snow,
weather or safety sections.

Partner blocks (no Klook, no car rental (winter roads), no luggage storage, no transfer box): the Shinkansen tickets box
(placement jw-shinkansen-hakuba) in "Getting there from Tokyo"; a tours box with a search for Hakuba (placement
gyg-hakuba, cmp ps-hakuba-gyg) and a row of two searches under it (placement gyg-hakuba-picks, cmp ps-hakuba-1 and -2);
the eSIM tiles copied from the Japan guide (placement airalo-hakuba). SafetyWing from w64.

Hero: a drawn scene of the snowy Northern Alps at dusk (tools/hero_scene.py, kind "alps-snow"). The blog card image
public/images/hakuba-card-680.webp is drawn here with Pillow (title and snowy peaks); an existing copy is kept.
og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/hakuba.html from the site template plus new body content.
  2. Makes public/images/hakuba-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Shirakawa-go card.
  4. Adds the page to public/sitemap.xml.
The link from the Kanazawa Station guide ("Going on to Hakuba?") is made by w109 itself.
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
SLUG = "hakuba"
OUT = os.path.join(BLOG, SLUG + ".html")
OSAKA_GUIDE = os.path.join(BLOG, "osaka-station-guide.html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-01"
READ_MIN = 18   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_hakuba"   # ?src= on our own links from this page

TITLE = "Hakuba Ski Trip 2026/27: Getting There from Tokyo, Shuttle Buses, Lift Passes and Snow Safety | PackSmart Blog"
H1 = "Hakuba Ski Trip 2026/27: Getting There from Tokyo, Shuttle Buses, Lift Passes and Snow Safety"
DESC = ("Hakuba in winter 2026/27: Shinkansen and bus from Tokyo, booking the Nagano bus, the valley shuttles, the "
        "All-Mountain Pass and the official snow safety rules.")
KEYWORDS = ("Hakuba, Hakuba ski trip, Tokyo to Hakuba, Nagano to Hakuba bus, Hakuba shuttle bus, Hakuba Valley lift pass, "
            "All-Mountain Pass, Happo-one, Hakuba backcountry, Hakuba winter weather")
CARD_IMG = "hakuba-card-680.webp"
CARD_TEXT = ("Getting there from Tokyo by Shinkansen and bus, the 2026/27 shuttle buses, the All-Mountain Pass and the "
             "official snow safety rules.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 1 December 2026; the URLs are in
#      docs/research/hakuba-sources.md.
CHECKED = "Checked 1 December 2026."
SRC = {
    "hvpb": "Hakuba Valley Promotion Board: About Hakuba Valley, Access, the Day Pass and its online shop, Ski Resort Info and the FAQ",
    "shuttle": "Hakuba Valley Promotion Board: the 2026/27 shuttle bus timetable and route sheet (25 November 2026) and the shuttle bus page",
    "safety": "Hakuba Valley Promotion Board: Safety Tips",
    "alpico": "Alpico: the Nagano - Hakuba limited express bus (winter timetable dated 31 October 2026, fares, stops, booking and the Nagano Station stop page; Japanese and English pages)",
    "alpicoshin": "Alpico (with Keio Bus): the Busta Shinjuku - Hakuba highway bus (winter timetable, fares, booking, luggage)",
    "alpicoair": "Alpico: the Hakuba - Narita and Hakuba - Haneda route pages (Japanese and English)",
    "alpicomat": "Alpico: the Matsumoto - Hakuba bus (winter, Japanese and English pages)",
    "jre": "JR East: December 2026 timetables (Tokyo, Matsumoto and Hakuba stations; the Kagayaki, Hakutaka, Asama, Azusa and the limited express Hakuba)",
    "jrp": "Japan Rail Pass (JR Group): scope of validity",
    "vill": "Hakuba Village: the Manners Ordinance flyer, the village rules page, the rubbish pages and the Oito Line extra buses",
    "clinic": "Hakuba Village: the winter ski injury clinic and the holiday on-duty clinics (October to December 2026)",
    "happo": "Hakuba Happo-one Snow Resort: general information, tickets, the lift report and news",
    "pref": "Nagano Prefecture: the 2026 winter mountain Safety Book",
    "police": "Nagano Prefectural Police: the \"Beyond the Rope\" leaflet, mountain information, winter roads and the Omachi Police Station page",
    "jma": "Japan Meteorological Agency: climate normals for Hakuba (1991-2020) and the multilingual weather pages",
    "jnto": "Japan National Tourism Organization (JNTO): Hakuba",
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



# ---------------------------------------------------------------- body content
def esc(s):
    return html.escape(s, quote=False)



FAQ = [
    ("How do I get from Tokyo to Hakuba?",
     "The quickest way is the Hokuriku Shinkansen from Tokyo Station to Nagano (about 1 hour 20 minutes on a Kagayaki), then the Alpico express bus "
     "from Nagano Station East Exit (stop 26, some winter buses from stop 25) to Hakuba, about 1 hour 10 minutes to Happo on the direct runs. The "
     "Hakuba Valley Promotion Board says from 2 hours 50 minutes in all. There is also a direct highway bus from Busta Shinjuku (about 5 hours 13 "
     "minutes) and the Azusa 5 train from Shinjuku at 8:00, arriving in Hakuba at 11:40."),
    ("Do I need to book the bus from Nagano to Hakuba?",
     "Not always. In the winter timetable (12 December 2026 to 26 March 2027) Alpico runs both reserved and non-reserved buses. Reserved buses are "
     "booked online from 04:00 two months before the day; without a booking you may not be able to board. Non-reserved buses cannot be booked: "
     "same-day tickets only, first come, first served, from the machine in the JR ticket office on the 2nd floor of Nagano Station (6:00 to 20:00) "
     "or on board (Visa contactless or cash). The last bus leaves Nagano at 20:30."),
    ("How much is the Hakuba Valley lift pass?",
     "The Hakuba Valley All-Mountain Pass for 2026-27 is 11,100 yen for 1 day for adults (13 and over) and 6,400 yen for children (6 to 12); "
     "2 days are 21,800 and 12,500 yen, 5 days 53,400 and 29,700 yen. Under 6 ride free (under 3 at Jigatake and Kashimayari). It is valid at all "
     "ten resorts, several on the same day. Happo-one's own peak-season 1-day ticket is 9,800 yen for adults."),
    ("Is the shuttle bus free with the lift pass?",
     "Yes, with the All-Mountain Season Pass or All-Mountain Lift Pass, on the days you ski: tap the pass on the reader when you board. Using only "
     "the shuttle without skiing still uses up a day of the pass. Without a pass, Line-V costs 1,000 yen for adults and 500 yen for children on the "
     "2026/27 timetable (the shuttle web page still showed last season's 800 and 400 yen), paid online or by tapping a card: no cash on the bus."),
    ("Is there a bus from Narita or Haneda to Hakuba?",
     "We could not confirm one for winter 2026/27. Alpico's Japanese route pages say there is no service at present, while its English pages point "
     "to another booking website, so we give no times or fares. The confirmed way is into Tokyo Station, then the Shinkansen to Nagano and the bus."),
    ("Does the Japan Rail Pass cover the bus to Hakuba?",
     "The pass covers JR trains, including the Hokuriku Shinkansen to Nagano (Gran Class costs extra), the Azusa and the JR Oito Line. The Alpico "
     "buses are not JR buses and are not on the pass's list of what it covers, so budget for the bus fare. That is our reading: the pass site does "
     "not name Alpico."),
    ("Can I ski the backcountry in Hakuba?",
     "Only through the designated backcountry gates, which are at ABLE Hakuba Goryu, Happo-one, Tsugaike, Hakuba Norikura and Hakuba Cortina. "
     "Backcountry access via Jigatake, Kashimayari, Sanosaka, Hakuba47 and Iwatake is prohibited. The resorts ask for an avalanche transceiver, "
     "probe and shovel and a Mountain-Climbing Registration Form before you buy tickets, and they accept no liability for backcountry accidents."),
    ("How cold is Hakuba in winter?",
     "On the valley floor (the Japan Meteorological Agency's station at 703 m), the 1991-2020 average for January is -2.8 °C, with an average "
     "daily low of -7.2 °C and high of 1.4 °C. January averages 216 cm of snowfall there. The resorts' slopes are higher up."),
    ("Is there an ATM or a locker at Hakuba Station?",
     "We could not confirm either: no official page we could read covers Hakuba Station's lockers, ATMs or tourist desk. The Happo Information "
     "Center (8:00 to 17:00, every day) has coin lockers and an automatic currency exchange machine. Bring enough yen, and ask there or at your "
     "accommodation."),
    ("What are the rules in Hakuba village?",
     "Hakuba Village's Manners Ordinance: no skiing or snowboarding on the road, no excessive noise late at night, no walking while drinking or "
     "smoking, no fireworks in public places after 10 p.m., no parking on private property without permission, no graffiti or stickers, and no "
     "littering. Penalties, including fines, are enforced from 1 July 2026."),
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
    "about": [{"@type": "Place", "name": "Hakuba"}, {"@type": "Place", "name": "Hakuba Valley, Nagano"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Hakuba", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: trains, buses, passes"),
    ("from-tokyo", "Getting there from Tokyo"),
    ("from-elsewhere", "From Kanazawa, Osaka, Nagoya and Matsumoto"),
    ("arriving", "Arriving: Happo, Hakuba Station, cash"),
    ("around", "Getting around: shuttle buses and taxis"),
    ("passes", "Lift passes and the ten resorts"),
    ("safety", "Snow and mountain safety"),
    ("weather", "Winter weather, snow and roads"),
    ("rules", "The village's rules"),
    ("help", "Help and emergencies"),
    ("green", "Hakuba outside the ski season"),
    ("plan", "Plan the trip"),
    ("save-offline", "The Tokyo Station Pocket Guide"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "from-tokyo": "From Tokyo", "from-elsewhere": "Other routes", "arriving": "Arriving",
    "around": "Shuttles", "passes": "Lift passes", "safety": "Safety", "weather": "Weather", "rules": "Rules", "help": "Help",
    "green": "Green season", "plan": "Plan", "save-offline": "Pocket Guide", "sources": "Sources", "faq": "FAQ",
    "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Trains, buses, passes"),
    ("from-tokyo", "&#128645;", "From Tokyo", "From 2 h 50 via Nagano"),
    ("arriving", "&#128188;", "Arriving", "Lockers, exchange, info"),
    ("around", "&#128652;", "Shuttle buses", "Lines, fares, night buses"),
    ("passes", "&#127935;", "Lift passes", "All ten resorts"),
    ("safety", "&#9888;&#65039;", "Snow safety", "Gates, ropes, avalanches"),
    ("weather", "&#10052;&#65039;", "Weather", "JMA winter averages"),
    ("help", "&#127973;", "Help", "Clinics, 110, 119"),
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



# ---- the Shinkansen tickets box, as on the Shin-Osaka guide (copied as w109 does; its own placement id). Tokyo to
#      Nagano is on the Hokuriku Shinkansen.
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
for _o, _n in (('data-ps-placement="jw-shinkansen-osaka"', 'data-ps-placement="jw-shinkansen-hakuba"'),
               (_RN % "Shin-Osaka Station", _RN % "Tokyo Station"),
               (_RN % "Tokyo" + _RN % "Hiroshima", _RN % "Nagano" + _RN % "Kanazawa"),
               ('Going on by bullet train?', 'Taking the bullet train to Nagano?'),
               ('Shinkansen to Tokyo, Nagoya, Hiroshima and Hakata leave from Shin-Osaka Station. ',
                'The Hokuriku Shinkansen to Nagano, for the bus to Hakuba, leaves from Tokyo Station. ')):
    if _jb.count(_o) != 1:
        die("Shinkansen tickets box: text not found once: %r" % _o[:80])
    _jb = _jb.replace(_o, _n)
JB_BOX = _jb.strip()


def fig(src, w, h, alt, cap):
    """One of the owner's own photos, as w107's figures (October 2026: autumn, never under a winter heading)."""
    return ('<figure style="margin:24px 0;text-align:center;">\n'
            '    <img src="/images/%s" alt="%s" width="%d" height="%d" style="width:100%%;height:auto;border-radius:12px;object-fit:cover;" loading="lazy">\n'
            '    <figcaption style="font-size:0.82rem;color:#999;margin-top:8px;font-style:italic;">%s Our photo.</figcaption>\n'
            '</figure>') % (src, html.escape(alt), w, h, cap)


FIG_RIVER = fig("hakuba-river-mountains-800.webp", 800, 501,
                "A stony river in the Hakuba valley in autumn, with the rocky peaks of the Hakuba range behind under a blue sky",
                "The Hakuba range from a river in the valley, in October, before the snow.")
FIG_LIFT = fig("hakuba-chairlift-autumn-800.webp", 800, 533,
               "A chairlift at a Hakuba ski area in October, among autumn colours, looking across the valley to the grassy ski slopes on the far side",
               "A chairlift in October, with the ski slopes on the far side of the valley.")
FIG_TREES = fig("hakuba-autumn-trees-800.webp", 800, 533,
                "Autumn trees in red, orange and gold in Hakuba, with grassy ski slopes and the mountains of the Northern Alps behind",
                "Autumn colours in October, with the ski slopes and the Alps behind.")


QUICK = """<div class="ps-card" id="quick">
<h2>Quick answer: Hakuba in winter</h2>
<ul>
<li><strong>From Tokyo:</strong> the Hokuriku Shinkansen to <strong>Nagano</strong> (about 1 h 20 on a Kagayaki), then the <strong>Alpico express bus</strong> from Nagano Station East Exit, about 1 h 10 to Happo on the direct runs, <strong>3,500 yen</strong>. The Hakuba Valley Promotion Board: from 2 h 50 in all.</li>
<li><strong>Booking the bus:</strong> this winter (12 December 2026 to 26 March 2027) there are <strong>reserved</strong> runs (book online from two months ahead) and <strong>non-reserved</strong> runs (same-day tickets only, first come, first served). Last bus from Nagano: <strong>20:30</strong>. Until 11 December 2026 the spring-to-autumn timetable runs instead.</li>
<li><strong>Direct from Shinjuku:</strong> the highway bus from Busta Shinjuku, about 5 h 13, 6,400 to 7,800 yen; or the Azusa 5 train, Shinjuku 8:00 to Hakuba 11:40.</li>
<li><strong>Airport buses</strong> from Narita and Haneda: <strong>not confirmed</strong> for 2026/27.</li>
<li><strong>In the valley:</strong> shuttle buses link the ten resorts, free with the All-Mountain Pass on the days you ski. <strong>No cash</strong> on Line-V.</li>
<li><strong>Lift pass:</strong> the Hakuba Valley All-Mountain Pass, <strong>11,100 yen</strong> for an adult day, valid at all ten resorts.</li>
<li><strong>Off the piste:</strong> only through the designated backcountry gates, with an avalanche transceiver, probe and shovel and a registration form. Emergencies: <strong>110</strong> police, <strong>119</strong> ambulance and fire.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From the Hakuba Valley Promotion Board, Alpico, JR East and Nagano Prefecture, checked 1 Dec 2026.</p>
</div>"""

INTRO_WHAT = """<p>&ldquo;Hakuba Valley&rdquo; is the name for the area at the foot of the Northern Alps in northern Nagano Prefecture: Hakuba Village, Otari Village and Omachi City, with <strong>ten ski resorts</strong> on one shared lift pass. JNTO speaks of &ldquo;around 11 meters of annual snowfall&rdquo; and &ldquo;10 resorts, 106 lifts, and over 200 runs&rdquo;, and says &ldquo;the 1998 Winter Olympics really brought it to the international stage.&rdquo; The Hakuba Valley Promotion Board counts over 700,000 international visitors in winter.</p>
<p>Where you stay shapes your days. The Happo area is, in JNTO&rsquo;s words, &ldquo;just a short walk from the slopes&rdquo;, while &ldquo;staying in the adjacent Echoland area requires taking a shuttle to the slopes&rdquo;.</p>
""" + FIG_RIVER + "\n" + sources(["hvpb", "jnto"])

FROM_TOKYO = """<h2 id="from-tokyo">Getting there from Tokyo</h2>
<p>JNTO: &ldquo;From Tokyo, the fastest and simplest option is the Shinkansen from Tokyo Station to Nagano, then transferring to a bus at Nagano Station.&rdquo; The Hakuba Valley Promotion Board&rsquo;s fastest times (&ldquo;in as little as&rdquo;): <strong>2 h 50</strong> by Hokuriku Shinkansen and express bus, <strong>3 h 40</strong> by the limited express Azusa from Shinjuku. The direct highway bus from Busta Shinjuku takes about <strong>5 h 13</strong>.</p>
<h3>1. The Shinkansen from Tokyo to Nagano</h3>
<table class="ps-tt checklist-table">
<thead><tr><th>Train</th><th>Tokyo</th><th>Nagano</th></tr></thead>
<tbody>
<tr><td>Kagayaki 501 (first)</td><td>6:16</td><td>7:36</td></tr>
<tr><td>Hakutaka 551</td><td>6:28</td><td>8:03</td></tr>
<tr><td>Asama 601</td><td>6:52</td><td>8:35</td></tr>
<tr><td>Asama 633 (last)</td><td>22:08</td><td>23:50</td></tr>
</tbody></table>
<ul>
<li>These are JR East&rsquo;s December 2026 times for the first trains of the day and the last; many more run in between. Some trains are marked &ldquo;check running days&rdquo;.</li>
<li><strong>Seats:</strong> the Kagayaki is all reserved; the Hakutaka and the Asama (which ends at Nagano) have some non-reserved ordinary cars.</li>
<li><strong>Mind the last bus:</strong> the last bus from Nagano to Hakuba leaves at <strong>20:30</strong>, so a late train gets you to Nagano, not to Hakuba.</li>
<li>Our <a href="/blog/tokyo-station-guide?src=__SRCQ__">Tokyo Station guide</a> has the Shinkansen platforms and the lockers.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["jnto", "hvpb", "jre", "alpicoshin"]) + "\n" + JB_BOX + """
<h3>2. The Alpico express bus from Nagano Station</h3>
<ul>
<li><strong>Winter timetable:</strong> 12 December 2026 to 26 March 2027. Until 11 December 2026 the spring-to-autumn timetable runs.</li>
<li><strong>Where:</strong> Nagano Station <strong>East Exit, stop 26</strong>; in the winter timetable some buses leave from <strong>stop 25</strong>. Alpico: down the stairs from the JR East Exit (escalator and lift), about 7 minutes on foot. Its English page says it is within 10 minutes&rsquo; walk of the ticket gate, but &ldquo;depending on train delays or if you have a lot of luggage, there is a possibility that you may not make it in time.&rdquo;</li>
<li><strong>Non-reserved buses:</strong> &ldquo;You cannot reserve a seat or buy a ticket in advance, even one day prior. Boarding is on a first-come, first-served basis.&rdquo; Most run direct between Nagano Station and Happo Bus Terminal, several at the same time when it is busy, and the ticket is good on any non-reserved bus that day.</li>
<li><strong>Reserved buses:</strong> &ldquo;Only one bus is available for each scheduled trip, and there will be no additional buses.&rdquo; Book on Highway Bus.com, Alpico&rsquo;s booking site, from 04:00 two months before the day, up to 30 minutes before the first stop&rsquo;s departure; without a booking you may not be able to board. Seats free on the day: pay the driver.</li>
<li><strong>Leaving Nagano East Exit</strong> (winter): 7:55, 8:05, 8:15, 8:25, 9:00, 9:10, 9:30, 9:40, 9:50, 10:20, 10:30, 11:20, 11:30, 12:30, 13:00, 13:10, 13:30, 14:00, 14:10, 14:30, 15:10, 15:20, 17:00, 17:10, 18:20 and two at 20:30. Some end at Happo, some go on to Iwatake, Tsugaike or Cortina. For example: 7:55 to Hakuba Goryu 9:00, Hakuba Station 9:05, Happo Bus Terminal 9:10; the direct 8:15 to Happo 9:25; the last, 20:30 to Hakuba Station 21:37, and a direct 20:30 to Happo 21:40.</li>
<li><strong>Back to Nagano</strong> from Hakuba Happo Bus Terminal: 6:30 (weekends and holidays 12 December to 22 March, and every day 29 December to 3 January), 8:10, 9:10, 10:10, 10:40, 11:10, 11:40, 13:40, 14:40, 15:30 (two), 16:20, 16:50, 17:10, and the last at 17:55 (Nagano 19:10). On other weekdays a 6:30 runs to the Nagano Prefectural Office and Nagano Bus Terminal instead.</li>
<li><strong>Journey:</strong> 1 h 10 to 2 h 5 depending on the run and the stop. No rest stop and no toilet on board. In winter you cannot ride this bus between the stops from Hakuba Goryu to Hakuba Cortina: use the village shuttle buses.</li>
<li><strong>Fare</strong> (adult, one way): <strong>3,500 yen</strong> to Goryu Escal Plaza, Hakuba Goryu, Hakuba Station, Snow Peak Land Station, Happo Bus Terminal, Hakuba Iwatake or Kirikubo; <strong>3,800 yen</strong> to Ochikura, Tsugaike Kogen, Hakuba Norikura or Hakuba Cortina. Ages 1 to 12 pay half. &ldquo;Only one-way tickets are available&rdquo;, valid on the day you buy them. (Alpico&rsquo;s Japanese fare table is still headed with a 13 December 2025 revision date; the English page gives the same prices.)</li>
<li><strong>Paying:</strong> on the bus, Visa contactless or cash. At Nagano Station, non-reserved tickets from the vending machine inside the JR ticket office on the 2nd floor, 6:00 to 20:00 (cash, credit cards and IC cards). Alpico&rsquo;s counter in the West Plaza building by the station: 6:20 to 19:00, every day.</li>
<li><strong>Luggage:</strong> &ldquo;There are no restrictions on the number or size of items&rdquo; in the luggage compartment; skis, snowboards and snowshoes go in covers or bags. Child seats can&rsquo;t be fitted (two-point seat belts); Alpico suggests a taxi instead.</li>
<li><strong>Wi-Fi:</strong> free &ldquo;ALPICO FREE Wi-Fi&rdquo; on board, 180 minutes per connection.</li>
</ul>
""" + sources(["alpico"], "Alpico&rsquo;s winter timetable is dated 31 October 2026; check it again before you go.") + """
<h3>3. The direct highway bus from Busta Shinjuku</h3>
<table class="ps-tt checklist-table">
<thead><tr><th>Busta Shinjuku</th><th>Happo Bus Terminal</th><th>Runs</th></tr></thead>
<tbody>
<tr><td>7:35</td><td>12:48</td><td>19 Dec to 31 Mar</td></tr>
<tr><td>9:35</td><td>14:57</td><td>5 Dec to 7 Mar</td></tr>
<tr><td>10:25</td><td>15:38</td><td>5 Dec to 30 Mar</td></tr>
<tr><td>15:05</td><td>20:27</td><td>12 Dec to 19 Mar</td></tr>
<tr><td>17:05</td><td>22:18</td><td>19 Dec to 7 Mar</td></tr>
<tr><td>23:05 (night bus)</td><td>5:50</td><td>4 Dec to 30 Mar</td></tr>
</tbody></table>
<table class="ps-tt checklist-table">
<thead><tr><th>Happo Bus Terminal</th><th>Busta Shinjuku</th><th>Runs</th></tr></thead>
<tbody>
<tr><td>7:00</td><td>12:13</td><td>6 Dec to 7 Mar</td></tr>
<tr><td>9:00</td><td>14:22</td><td>19 Dec to 31 Mar</td></tr>
<tr><td>10:40</td><td>16:02</td><td>Every day</td></tr>
<tr><td>15:00</td><td>20:13</td><td>12 Dec to 7 Mar</td></tr>
<tr><td>16:40</td><td>22:02</td><td>Every day</td></tr>
<tr><td>18:00</td><td>23:13</td><td>19 Dec to 19 Mar</td></tr>
</tbody></table>
<ul>
<li><strong>Winter timetable</strong> 5 December 2026 to 31 March 2027, run by Alpico with Keio Bus. Stops in Hakuba: Goryu Escal Plaza (some buses), Hakuba Goryu, Hakubacho, Snow Peak Land Station Hakuba and Happo Bus Terminal. Extra buses may arrive at Shinjuku West Exit instead of Busta Shinjuku.</li>
<li><strong>Fare:</strong> 6,400 to 7,800 yen one way on Alpico&rsquo;s English page. Its Japanese fare table from 5 December 2026: Monday to Thursday 6,400 yen, Fridays and days before holidays 6,800, weekends and holidays 7,200, busy days 7,800 (25 December 2026 to 3 January 2027, 11 to 14 and 20 to 23 February 2027), and a variable web fare &ldquo;from 6,600 yen&rdquo;. The night bus adds 2,000 yen. Children pay half. The booking page shows the price for your day.</li>
<li><strong>Booking:</strong> &ldquo;This bus can be reserved 1 month prior to the travel date. Please purchase your ticket online.&rdquo; No bookings by phone or email. Seats left on the day are sold at the Busta Shinjuku counter (5:50 to 23:55, credit cards accepted), 2 minutes from JR Shinjuku Station&rsquo;s New South Gate.</li>
<li><strong>Luggage:</strong> Alpico&rsquo;s day buses have no fixed limit, but it strongly recommends &ldquo;up to two items in total&rdquo; (a suitcase and a pair of skis, or two suitcases). On Alpico&rsquo;s night bus: &ldquo;Skis, snowboards, and bicycles are not allowed, even in the trunk.&rdquo; Keio Bus: one suitcase or one pair of skis (or one snowboard) each, skis and boards in a cover bag. There is usually a toilet on board.</li>
<li>Our <a href="/blog/shinjuku-station-guide?src=__SRCQ__">Shinjuku Station guide</a> has the station and Busta Shinjuku.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["alpicoshin"]) + """
<h3>4. The Azusa train from Shinjuku</h3>
<ul>
<li><strong>Azusa 5:</strong> Shinjuku 8:00, Matsumoto 10:37, Hakuba 11:40 (3 h 40), on weekdays and at weekends in JR East&rsquo;s December 2026 to February 2027 tables. All ordinary seats reserved.</li>
<li><strong>Azusa 83, the &ldquo;Hakuba Express&rdquo;:</strong> Shinjuku 10:02, Matsumoto 13:01, Hakuba 14:10, on set days only, for example 19, 20, 26, 27, 30 and 31 December 2026, 1, 9, 10, 11, 16 and 17 January 2027 and weekends in late January and February. All ordinary seats reserved.</li>
<li><strong>Back to Tokyo:</strong> Azusa 38, Hakuba 13:43, Matsumoto 14:47, Hachioji 16:49, Tachikawa 16:58, Shinjuku 17:26.</li>
<li>JNTO says the daily Azusa runs on to Minami-Otari; JR East&rsquo;s December 2026 pages show the Azusa 5 ending at Hakuba.</li>
</ul>
""" + sources(["jre", "jnto"]) + """
<h3>From Narita and Haneda airports</h3>
<ul>
<li><strong>Direct airport buses: not confirmed for 2026/27.</strong> Alpico&rsquo;s Japanese route pages for Hakuba &ndash; Narita and Hakuba &ndash; Haneda say there is no service at present; its English pages say this winter&rsquo;s bookings are on another website, which is not the operator&rsquo;s own. So we give no times or fares: check with Alpico before you plan on one. Alpico on its airport buses: &ldquo;We cannot wait for delayed flights&rdquo;.</li>
<li><strong>The confirmed way:</strong> into Tokyo Station, then the Shinkansen and the bus above. Our <a href="/blog/narita-airport-guide?src=__SRCQ__">Narita</a> and <a href="/blog/haneda-airport-guide?src=__SRCQ__">Haneda</a> airport guides have the trains and buses into Tokyo.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["alpicoair"]) + """
<h3>The Japan Rail Pass</h3>
<ul>
<li>The pass covers JR trains: the Shinkansen (on the Hokuriku Shinkansen, Gran Class costs extra), limited expresses such as the Azusa, rapid and local trains such as the JR Oito Line, and &ldquo;Local lines of JR Bus&rdquo;.</li>
<li><strong>Not the Alpico buses:</strong> they are not JR buses and are not on the pass&rsquo;s list. That is our reading; the pass site does not name Alpico. Budget for the bus fare.</li>
</ul>
""" + sources(["jrp"])

FROM_ELSE = """<h2 id="from-elsewhere">From Kanazawa, Osaka, Nagoya and Matsumoto</h2>
<ul>
<li><strong>From Kanazawa:</strong> a Kagayaki from Kanazawa to Nagano takes about 1 h 5 (all seats reserved), then the same bus from Nagano Station East Exit. The Promotion Board gives &ldquo;in as little as&rdquo; 2 h 40 from Kanazawa by the Hokuriku Shinkansen and the JR Oito Line. Our <a href="/blog/kanazawa-station-guide?src=__SRCQ__">Kanazawa Station guide</a> has the station and its trains.</li>
<li><strong>From Itoigawa</strong> (on the Hokuriku Shinkansen, at the northern end of the Oito Line): Hakuba Village says extra buses run between Itoigawa Station and Hakuba Station from December 2026 to March 2027, three round trips a day, also stopping at Happo Bus Terminal. Same fare as the Oito Line (train tickets are valid), no booking, and they do not wait for trains.</li>
<li><strong>From Osaka and Nagoya:</strong> the Promotion Board&rsquo;s fastest are 4 h 50 from Osaka (the Shinkansen to Nagoya, then the limited express Shinano and the limited express Azusa) and 3 h 30 from Nagoya by the limited express Shinano.</li>
<li><strong>From Matsumoto by bus</strong> (winter only, 12 December 2026 to 7 March 2027): Matsumoto Bus Terminal 7:10, Hakuba Goryu 9:00, Hakuba Station 9:05, Happo Bus Terminal 9:10, Iwatake 9:15. Back: Iwatake 15:45, Happo 15:55, Hakuba Station 16:00, Matsumoto Bus Terminal 17:55. Adult 3,500 yen, child 1,750 yen; bookable two months ahead, and paying online is by credit card only.</li>
<li><strong>From Matsumoto by train:</strong> most Oito Line trains end at Shinano-Omachi; only a few run through to Hakuba or Minami-Otari. The limited express &ldquo;Hakuba&rdquo; runs Matsumoto 13:41 to Hakuba 14:46 on a few days only (5, 6, 12 and 13 December 2026 and 2 and 3 January 2027 in the months JR East shows). All ordinary seats reserved.</li>
</ul>
<p id="ps-alpine-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">Here outside the ski season? From Shinano-Omachi, where most Oito Line trains from Matsumoto end, a local bus runs to Ogizawa, the Nagano end of the <a href="/blog/tateyama-kurobe-alpine-route?src=art_hakuba" style="color:#00C9A7;text-decoration:underline;">Tateyama Kurobe Alpine Route</a> across the North Japan Alps to Toyama. It is closed in winter; the 2027 season is planned for 15 April to 30 November.</p>
""".replace("__SRCQ__", SRCQ) + sources(["jre", "hvpb", "vill", "alpicomat"])

ARRIVING = """<h2 id="arriving">Arriving: Happo Bus Terminal, Hakuba Station, bags and cash</h2>
<ul>
<li><strong>Happo Information Center</strong>, &ldquo;located at the entrance of Hakuba Happo-one&rdquo;: open every day 8:00 to 17:00, English spoken, <a href="tel:+81261723066">+81-261-72-3066</a>. Free Wi-Fi, toilets including a multipurpose toilet, an automatic currency exchange machine, and bus tickets for the Shinjuku, Nagano and Kyoto/Osaka buses (8:00 to 17:00).</li>
<li><strong>Coin lockers</strong> there: 200 to 1,000 yen, small and large (the largest W 52 &times; D 56 &times; H 116 cm), during opening hours. A free changing room, 8:00 to 17:00. &ldquo;Luggage pick-up isn&rsquo;t available at Happo Information Center. Please send your luggage directly to your hotel.&rdquo;</li>
<li><strong>Bus tickets at Happo:</strong> for the non-reserved buses, &ldquo;please buy your ticket from the vending machine (cash only)&rdquo;. Alpico notes that &ldquo;the Hakuba Happo Bus Terminal is NOT operated by Alpico.&rdquo; Alpico&rsquo;s own Hakuba office, by the Hakubacho stop: 6:30 to 18:00, cash only, <a href="tel:+81261723155">0261-72-3155</a>.</li>
<li><strong>Hakuba Station</strong> (JR Oito Line; the Nagano buses stop there too): we could not find an official page on its staff, lockers, Wi-Fi, toilets or a tourist desk, and the village tourism sites could not be reached when we checked. Ask at the Happo Information Center or your accommodation.</li>
<li><strong>Cash:</strong> we could not confirm an ATM in Hakuba that takes cards from abroad, because the bank ATM finders could not be searched. The only official cash service we read about is the currency exchange machine at the Happo Information Center. Bring enough yen: the bus ticket machine at Happo and Alpico&rsquo;s Hakuba office take cash only.</li>
<li><strong>Lost property:</strong> Happo-one ski resort <a href="tel:+81261722258">+81-261-72-2258</a>; on the Happo shuttle buses <a href="tel:+81261723066">+81-261-72-3066</a>.</li>
<li><strong>Hakuba Valley Promotion Board</strong> office: 5723 Hokujo, Hakuba, weekdays 9:00 to 17:00.</li>
</ul>
""" + sources(["happo", "alpicoshin", "alpico", "hvpb"])

AROUND = """<h2 id="around">Getting around: the Hakuba Valley shuttle buses</h2>
<p>The ten resorts are spread along the valley, and the shuttle buses link them with the villages and the stations. The 2026/27 timetable and route map (a sheet dated 25 November 2026) are on the Hakuba Valley Promotion Board&rsquo;s site; its shuttle bus page was still showing last season when we checked.</p>
<ul>
<li><strong>Free with the lift pass:</strong> &ldquo;Holders of a Hakuba Valley All-Mountain Season Pass or All-Mountain Lift Pass can use the shuttle bus free of charge.&rdquo; Tap the pass on the reader when you board. But it is free &ldquo;only on days when you use the ski resorts. Even if you use only the shuttle bus without skiing, one day will still be deducted from your lift pass.&rdquo;</li>
<li><strong>Line-V, &ldquo;Bound for all ski resorts&rdquo;:</strong> adults 1,000 yen, children 500 yen on the 2026/27 sheet (the shuttle web page still said 800 and 400 yen, from last season). &ldquo;Pay online or tap to pay for smooth boarding! No cash accepted on the bus.&rdquo; <strong>V1</strong> Happo &ndash; Jigatake: 26 December 2026 to 14 March 2027. <strong>V2</strong> Cortina &ndash; Hakuba Goryu, by Norikura, Tsugaike, Iwatake, Happo Bus Terminal, JR Hakuba Station, Happo Nakiyama, Echoland and Hakuba47: every service 23 December 2026 to 8 March 2027, some services only from 14 to 22 December and in March. Phone <a href="tel:+81261723155">0261-72-3155</a> (Japanese only).</li>
<li><strong>Free resort shuttles</strong> (lines N, T, I, E, H, R and others): &ldquo;Basically, the service can only be used between the ski resort and the accommodation you are staying at, and transfers are not allowed. Some bus stops are for boarding only, while others are for alighting only.&rdquo; Line-T (Tsugaike), Line-I (Iwatake) and Line-E (Iwatake and Happo) run 18 December 2026 to 28 March 2027; Line-H (Happo loop) 19 December to 28 March; Line-R (Sanosaka and Kashimayari) 19 December to 22 March; Line-N (Norikura) 26 December to 28 February.</li>
<li><strong>Line-GO</strong>, the Omachi &ndash; Hakuba community ski bus (JR Shinano-Omachi Station, Omachi Onsenkyo, Sanosaka, Goryu, Happo Nakiyama, Iwatake): 26 December 2026 to 21 February 2027, <a href="tel:+81261220190">0261-22-0190</a>.</li>
<li><strong>Times:</strong> we could not read the times off the sheet, so check the timetable for your stop. The sheet has a QR code that shows where the shuttle buses are in real time.</li>
<li><strong>Crowds:</strong> &ldquo;Hakuba Valley Shuttle buses cannot be boarded once they reach full capacity.&rdquo; &ldquo;Buses in the late afternoon, especially the final service of the day, are expected to be crowded. We recommend arriving at the bus stop early.&rdquo; And: &ldquo;The timetable and route are subject to change without notice.&rdquo;</li>
</ul>
<h3>Night buses</h3>
<ul>
<li><strong>Line-HAS, the Hakuba Apr&egrave;s-ski Shuttle</strong>, between Happo Bus Terminal and Echoland: 500 yen (adults and children), 18 December 2026 to 28 February 2027, 16:00 to 23:00, about every 10 minutes. <a href="tel:+81261757898">0261-75-7898</a> (no English, 9:00 to 18:00).</li>
<li><strong>Line-KN, the Otari &ndash; Hakuba &ldquo;Konayuki&rdquo; Night Bus</strong> (Happo Bus Terminal, Ochikura, Tsugaike, Norikura, Cortina, JR Minami-Otari Station): adults 500 yen, children 250 yen, 19 December 2026 to 21 February 2027, <a href="tel:+81261854150">0261-85-4150</a>.</li>
<li>The 1-day pass is &ldquo;Not valid for night skiing or the night shuttle bus.&rdquo;</li>
</ul>
<h3>Taxis</h3>
<ul>
<li>Listed on the shuttle sheet: Alpico Taxi (Hakuba) <a href="tel:+81261722236">0261-72-2236</a>; Alpico Taxi (Omachi) <a href="tel:+81261232323">0261-23-2323</a>; Alps Daiichi Kotsu (Hakuba Valley) <a href="tel:+81261222121">0261-22-2121</a>; JAMJAM Taxi (Hakuba Valley) <a href="tel:+81261852899">0261-85-2899</a>; Otari Kanko Taxi (Otari) <a href="tel:+81261822045">0261-82-2045</a>, Japanese only. The sheet also has a QR code for a taxi app.</li>
<li>Travelling with a child seat? Alpico suggests a taxi rather than its buses.</li>
</ul>
""" + sources(["shuttle", "hvpb", "alpico"])

PASSES = """<h2 id="passes">Lift passes and the ten resorts</h2>
""" + FIG_LIFT + """
<p>The <strong>Hakuba Valley All-Mountain Pass</strong> covers all ten resorts: &ldquo;Can be used at multiple resorts on the same day.&rdquo; 2026&ndash;27 prices in yen, tax included:</p>
<table class="ps-tt checklist-table" style="max-width:560px;">
<thead><tr><th>Days</th><th>Adult (13+)</th><th>Child (6&ndash;12)</th><th>Use within</th></tr></thead>
<tbody>
<tr><td>1</td><td>11,100</td><td>6,400</td><td>The day</td></tr>
<tr><td>2</td><td>21,800</td><td>12,500</td><td>4 days</td></tr>
<tr><td>3</td><td>32,200</td><td>18,100</td><td>6 days</td></tr>
<tr><td>4</td><td>42,800</td><td>23,900</td><td>8 days</td></tr>
<tr><td>5</td><td>53,400</td><td>29,700</td><td>10 days</td></tr>
<tr><td>6</td><td>63,900</td><td>35,900</td><td>11 days</td></tr>
<tr><td>7</td><td>74,500</td><td>41,700</td><td>12 days</td></tr>
<tr><td>8</td><td>85,100</td><td>47,600</td><td>13 days</td></tr>
<tr><td>9</td><td>95,500</td><td>52,900</td><td>14 days</td></tr>
<tr><td>10</td><td>106,100</td><td>58,800</td><td>16 days</td></tr>
</tbody></table>
<ul>
<li><strong>Free</strong> under age 6 (under 3 at Jigatake and Kashimayari).</li>
<li><strong>When it starts:</strong> &ldquo;The validity period for each lift ticket begins upon your first ride on a lift or the HAKUBAVALLEY Shuttle Bus&rdquo;; days left over after the validity period are lost.</li>
<li><strong>Buying online:</strong> you get a QR code and a pick-up code; show them at a ticket window or scan the QR code at a SKIOSK machine. The Day Pass page lists credit card, PayPay, au PAY and Paidy (through an asoview! account); the online shop page says Visa and Mastercard only. &ldquo;Once purchased, tickets cannot be cancelled or refunded&rdquo;, and it takes about 30 minutes before the lift gates and ticket offices know your purchase. Reloading a card you already have needs its 23-digit code.</li>
<li><strong>Deposit:</strong> none for the pass itself, but a 500-yen deposit on the ticket card at ABLE Hakuba Goryu, Hakuba47 and Kashimayari (the FAQ also lists Hakuba Cortina), refunded when you return the ticket. &ldquo;Lost tickets cannot be reissued.&rdquo;</li>
<li><strong>Gates:</strong> a shared gate system at 9 of the 10 resorts; at Jigatake you exchange the ticket. Keep the RFID pass in your left jacket pocket, on its own: not with another pass, a phone, a wallet, coins or foil.</li>
<li><strong>Epic Pass</strong> holders get &ldquo;five consecutive complimentary days with no blackout dates&rdquo; at the ten resorts.</li>
</ul>
<h3>The ten resorts</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Resort</th><th>Longest run</th><th>Highest point</th><th>Lowest point</th></tr></thead>
<tbody>
<tr><td><strong>Hakuba Happo-One</strong></td><td>8,000 m</td><td>1,831 m</td><td>760 m</td></tr>
<tr><td><strong>Hakuba47</strong></td><td>6,400 m</td><td>1,614 m</td><td>820 m</td></tr>
<tr><td><strong>Tsugaike</strong></td><td>5,000 m</td><td>1,704 m</td><td>800 m</td></tr>
<tr><td><strong>ABLE Hakuba GORYU</strong></td><td>5,000 m</td><td>1,676 m</td><td>750 m</td></tr>
<tr><td><strong>Kashimayari</strong></td><td>4,100 m</td><td>1,320 m</td><td>830 m</td></tr>
<tr><td><strong>Hakuba Cortina</strong></td><td>3,500 m</td><td>1,402 m</td><td>872 m</td></tr>
<tr><td><strong>Hakuba Iwatake</strong></td><td>3,300 m</td><td>1,289 m</td><td>750 m</td></tr>
<tr><td><strong>Sanosaka</strong></td><td>2,600 m</td><td>1,200 m</td><td>740 m</td></tr>
<tr><td><strong>Hakuba Norikura Onsen</strong></td><td>2,500 m</td><td>1,598 m</td><td>800 m</td></tr>
<tr><td><strong>Jigatake</strong></td><td>1,500 m</td><td>1,200 m</td><td>940 m</td></tr>
</tbody></table></div>
<ul>
<li><strong>Season dates:</strong> we could not confirm each resort&rsquo;s 2026/27 opening and closing dates. Happo-one&rsquo;s ticket price periods are early season 1 to 18 December 2026, peak 19 December 2026 to 22 March 2027 and spring 23 March to 5 May 2027; these are price periods, not a promise that the slopes are open. Most shuttle lines run from mid or late December to late March.</li>
<li><strong>Happo-one&rsquo;s own tickets</strong> (window prices, adult 18 to 64 / child 6 to 17): peak 1 day 9,800 / 4,900 yen, 2 days 19,600 / 9,800 yen, half day 8,100 / 4,050 yen; early season 1 day 6,400 / 3,200 yen. Children 5 and under ride free.</li>
<li><strong>Gondolas</strong> (Nagano Prefecture&rsquo;s Safety Book): Hakuba Goryu up 8:00 to 15:45, last down 16:00; Happo-one up 8:30 to 15:30, last down 16:00; Tsugaike Kogen up 8:00 to 16:10, last down 16:40. Last times can change with the weather, and service can stop with the snow conditions. On 1 December 2026 Happo-one&rsquo;s own lift report showed its Adam gondola from 8:00, last up 14:00 (early season).</li>
<li><strong>Night skiing:</strong> ABLE Hakuba Goryu has &ldquo;Hakuba&rsquo;s largest night skiing area&rdquo;; its night-operation period is 19 December 2026 to 19 March 2027. We could not confirm the hours, or night skiing at the other resorts.</li>
<li><strong>Wind:</strong> lifts stop in strong wind; Happo-one suspended its Adam gondola for wind on 28 November 2026.</li>
</ul>
""" + sources(["hvpb", "happo", "pref", "alpicoshin"])

SAFETY = """<h2 id="safety">Snow and mountain safety: the official rules</h2>
<p>These are the rules and warnings of the Hakuba Valley resorts, Nagano Prefecture and the Nagano Prefectural Police, in their own words. We add no advice of our own on skiing, the backcountry or insurance.</p>
<div class="ps-warn"><strong class="h">Beyond the rope</strong>
<p>Nagano Prefectural Police: &ldquo;&lsquo;Uncontrolled powder slopes&rsquo; means: Closed areas &lsquo;beyond the rope&rsquo; inside a ski resort. Backcountry &lsquo;beyond the rope&rsquo; &ndash; outside a ski resort boundary.&rdquo; &ldquo;Your safety depend on YOUR decision making.&rdquo; &ldquo;Powder snow is 90% air, but we can still suffocate in deep snow.&rdquo;</p>
<p>Hakuba Valley: &ldquo;Even areas as close as 1metre outside of the resort boundaries are not controlled by ski patrol ... Hakuba Valley snow resorts accept no liability for accidents that occur in the backcountry.&rdquo;</p></div>
<h3>On the slopes</h3>
<ul>
<li><strong>Signs:</strong> &ldquo;The poles painted with yellow and black on the upper side are &lsquo;boundary&rsquo; signs while others painted with yellow are &lsquo;closed area&rsquo; signs of ski resorts in Hakuba Valley.&rdquo; Signs, ropes and boundaries follow the &ldquo;Safety Standards for Snow Sports&rdquo;, a rule common to all ski resorts in Japan.</li>
<li>&ldquo;Leashes are mandatory for snowboards&rdquo;; the owner of a runaway snowboard &ldquo;will be held liable for any costs&rdquo;.</li>
<li>&ldquo;Wearing a helmet is highly recommended.&rdquo;</li>
<li>&ldquo;Do not enter deep powder areas alone. Death caused by suffocation happens in areas of deep snow every year.&rdquo;</li>
<li>&ldquo;Ski resorts are off-limits outside operating hours.&rdquo;</li>
<li>&ldquo;Skiers and snowboarders who violate rules will immediately have their lift tickets suspended and be asked to leave the resort.&rdquo;</li>
</ul>
<h3>The backcountry gates</h3>
<ul>
<li>&ldquo;Backcountry gates are set up at ABLE Hakuba Goryu, Happo-one, Tsugaike, Hakuba Norikura, and Hakuba Cortina. You must access the backcountry through these designated gates. Backcountry access via Jigatake, Kashimayari, Sanosaka, Hakuba47, and Iwatake is prohibited as these resorts do not have designated gates.&rdquo;</li>
<li><strong>Kit:</strong> &ldquo;you will need not only an avalanche safety kit (an avalanche transceiver, a probe, and a shovel), but also any essential items&rdquo;. The police leaflet puts it as &ldquo;20 people, 20 hours vs. 1 person, 5 minutes&rdquo;: finding a buried person by probing alone, against one person with a beacon.</li>
<li><strong>Registration:</strong> &ldquo;Be sure to submit a Mountain-Climbing Registration Form at a designated ticket window in advance to go outside of the ski resort boundaries&rdquo;; online submissions are accepted too, and &ldquo;The Mountain-Climbing Registration Form must be submitted before purchasing tickets&rdquo;. Nagano Prefecture&rsquo;s Safety Book: make a climbing plan and submit it before you go into the mountains, and avoid going alone.</li>
<li><strong>Avalanche information:</strong> the Promotion Board names the Nagano Prefectural Police&rsquo;s &ldquo;Mountain Information&rdquo;, the &ldquo;Shinshu Mountain Information&rdquo; and the Japan Avalanche Network&rsquo;s &ldquo;Avalanche Information&rdquo;, &ldquo;updated daily&rdquo;. &ldquo;Once the Avalanche Danger Scale rises to Level 3, inexperienced backcountry skiers and snowboarders are recommended to stay within the resort&rsquo;s boundaries.&rdquo; &ldquo;Never go backcountry alone.&rdquo;</li>
<li><strong>Guides:</strong> &ldquo;make sure that your guide is certified by a national guide organization recognized by the International Federation of Mountain Guides Association (IFMGA). In Japan, the &lsquo;Japan Mountain Guides Association&rsquo; is a member of IFMGA.&rdquo;</li>
<li><strong>Why the ropes are there:</strong> the Safety Book says ropes and warning signs are there to prevent avalanches and to stop skiers and snowboarders straying out of the resort by mistake. It says that every year there are many accidents in the backcountry of this range, including outside resort-managed areas, from avalanches, getting lost and lack of skill, and that in a winter pressure pattern the range gets blizzards, with bad weather that can last a long time.</li>
<li><strong>Mountain desks:</strong> from 28 to 31 December, mountain consultation desks at the Goryu Toomi gondola station and near the Happo and Tsugaike Kogen gondola stations.</li>
</ul>
<h3>Emergencies and rescue costs</h3>
<ul>
<li>&ldquo;Call the police (110) or the fire department (119) immediately in case of an emergency ... Use the GPS on your smartphone or other devices to advise responders of your current location.&rdquo;</li>
<li>The Promotion Board: &ldquo;If a private rescue team is dispatched due to the accident location or rescue situation, search and rescue expenses shall be borne by the person being rescued. Guests are encouraged to enroll in travel insurance that covers accidents and gear loss or breakage.&rdquo;</li>
<li>The Nagano Prefectural Police&rsquo;s mountain safety division (main number, not for emergencies): <a href="tel:+81262330110">026-233-0110</a>. It posts weekly mountain accident reports on its mountain information page.</li>
</ul>
""" + sources(["safety", "police", "pref"])

WEATHER = """<h2 id="weather">Winter weather, snow and roads</h2>
<p>The Japan Meteorological Agency&rsquo;s averages (1991 to 2020) for its Hakuba station, on the valley floor at 703 m:</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Month</th><th>Average</th><th>Daily low</th><th>Daily high</th><th>Snowfall</th></tr></thead>
<tbody>
<tr><td><strong>December</strong></td><td>&minus;0.1 &deg;C</td><td>&minus;4.0 &deg;C</td><td>4.5 &deg;C</td><td>130 cm</td></tr>
<tr><td><strong>January</strong></td><td>&minus;2.8 &deg;C</td><td>&minus;7.2 &deg;C</td><td>1.4 &deg;C</td><td>216 cm</td></tr>
<tr><td><strong>February</strong></td><td>&minus;2.4 &deg;C</td><td>&minus;7.3 &deg;C</td><td>2.6 &deg;C</td><td>174 cm</td></tr>
<tr><td><strong>March</strong></td><td>1.2 &deg;C</td><td>&minus;3.6 &deg;C</td><td>7.0 &deg;C</td><td>110 cm</td></tr>
</tbody></table></div>
<ul>
<li><strong>Snow on the ground</strong> (the average deepest each month): 46 cm in December, 82 cm in January, 97 cm in February, 70 cm in March. JNTO&rsquo;s &ldquo;around 11 meters of annual snowfall&rdquo; is for the resort area, higher up; JMA&rsquo;s valley figure is 655 cm a year. The two measure different things. Nagano Prefecture gives the usual New Year snow depth at the Happo-ike mountain hut as 1.0 to 1.5 m.</li>
<li><strong>Warnings:</strong> JMA publishes weather warnings and a heavy rain and heavy snow map; since 12 November 2026 its &ldquo;Snow Analysis and Forecasts&rdquo; are in 15 languages.</li>
<li><strong>Buses in snow:</strong> Alpico says weather and road conditions can stop buses running to time; come to the stop early, and if a bus is full, take the next one. It posts the current operating status on its site.</li>
<li><strong>Lifts</strong> stop in strong wind (above).</li>
<li><strong>Driving:</strong> Hakuba Village: &ldquo;Remove snow covering your vehicle before setting off. Use studless winter tires when driving. Reduce your speed when roads are icy.&rdquo; Its rules page: in winter always fit winter tyres or chains. Nagano Prefectural Police: &ldquo;If you have the studless tires, all 4 tires have to be studless tires. Having only 2 studless tires is not only breaking the law, but also dangerous.&rdquo;</li>
<li><strong>What to wear:</strong> we found no official clothing advice for Hakuba itself. Our <a href="/blog/japan-travel-packing-guide?src=__SRCQ__">Japan travel and packing guide</a> has a section on winter.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["jma", "jnto", "pref", "alpico", "happo", "vill", "police"])

RULES = """<h2 id="rules">The village&rsquo;s rules</h2>
<p>Hakuba Village&rsquo;s Manners Ordinance, in its own words: &ldquo;These rules are already in effect. Effective July 1, 2026, penalties including fines will be enforced.&rdquo; The flyer does not give the amounts.</p>
<ul>
<li>&ldquo;No Skiing on the Road ... Do not ski or snowboard on the road.&rdquo;</li>
<li>&ldquo;No Excessive Noise ... Keep the volume of audio equipment, musical instruments, and conversations low, especially late at night.&rdquo;</li>
<li>&ldquo;Do not walk while drinking or smoking. Do not obstruct the road by walking in a way that blocks the road.&rdquo;</li>
<li>&ldquo;Do not use fireworks in public places after 10 p.m.&rdquo;</li>
<li>&ldquo;Establishments that serve alcohol may not operate between 2 a.m. and 6 a.m.&rdquo;</li>
<li>&ldquo;Parking on private property without permission is prohibited.&rdquo; And &ldquo;No Graffiti or Stickers&rdquo;.</li>
<li>The Clean and Comfortable Environment Ordinance: &ldquo;No Littering. Dispose of all trash in designated bins or take it home. Do not litter.&rdquo; &ldquo;Pick Up after Your Pet&rdquo;.</li>
<li>The village&rsquo;s rules page adds that going into other people&rsquo;s houses or gardens without permission, and drink-driving, are prohibited; and asks you to walk on the right, obey the signals and, in winter too, walk on the pavement, not the road.</li>
<li><strong>Onsen:</strong> the Promotion Board says Hakuba &ldquo;contains six spring sources in a single area&rdquo;, with warm foot baths around the village. We found no official onsen manners or tattoo rules for Hakuba: ask at the onsen.</li>
</ul>
""" + sources(["vill", "hvpb"])

HELP = """<h2 id="help">Help and emergencies</h2>
<ul>
<li><strong>Emergency:</strong> <a href="tel:119">119</a> for an ambulance or fire, <a href="tel:110">110</a> for the police. The <strong>Japan Visitor Hotline</strong>, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours in English, Chinese and Korean.</li>
<li><strong>Minor injuries:</strong> Hakuba Village asks guests not to call an ambulance for a minor injury or illness, &ldquo;or it will be overloaded when there is an emergency&rdquo;, and to request one through the owner or staff of their hotel or inn.</li>
<li><strong>Ski injury clinic, winter 2026/27:</strong> Shintani Clinic, Kamishiro (Iimori), <a href="tel:+81261754177">0261-75-4177</a>, 13:00 to 17:00 on Saturdays, Sundays and holidays and every day from 29 December to 3 January, from 19 December 2026 to 28 March 2027. In that period it is closed on Mondays and Thursdays.</li>
<li><strong>Holiday on-duty clinics:</strong> the village posts a rota (9:00 to 17:00, reception 9:00 to 11:00, phone before you go). In December 2026: Sunday 6 Kurita Clinic (<a href="tel:+81261722428">0261-72-2428</a>), Sunday 13 Kamishiro Clinic (<a href="tel:+81261757050">0261-75-7050</a>), Sunday 20 Hakuba Clinic (<a href="tel:+81261754123">0261-75-4123</a>), Sunday 27 Shintani Clinic. The January to March 2027 rota was not posted yet when we checked. Also in the village: Hakuba International Clinic, <a href="tel:+81261852264">0261-85-2264</a>.</li>
<li><strong>Nights:</strong> for children and internal illness on weekday nights, the North Alps Weekday Night Emergency Center for Pediatrics &amp; Internal Medicine, <a href="tel:+81261266199">0261-26-6199</a>. Not sure where to go at the weekend, on a holiday or at night: the Consultation Center, <a href="tel:0120924444">0120-924-444</a>, 24 hours.</li>
<li><strong>Police:</strong> the Hakuba Village police box, 5854 Hokujo, <a href="tel:+81261722009">0261-72-2009</a>; Omachi Police Station, <a href="tel:+81261220110">0261-22-0110</a>.</li>
<li><strong>Hakuba Village Office:</strong> 7025 Hokujo, <a href="tel:+81261725000">0261-72-5000</a>, weekdays 8:30 to 17:15 (closed 29 December to 3 January). We found no village phone line for visitors in other languages: use the Japan Visitor Hotline.</li>
</ul>
""" + sources(["basics", "clinic", "police", "vill", "safety"])

GREEN = """<h2 id="green">Hakuba outside the ski season</h2>
""" + FIG_TREES + """
<p>JNTO: &ldquo;The mountains of Hakuba are part of the Northern Chubu-Sangaku National Park ... Mountain trekking fans often use Hakuba as a base and many of the lifts operate in summer and autumn for easier access.&rdquo; At its 800-metre elevation it &ldquo;offers a refreshing respite from the heat of the cities.&rdquo; The Promotion Board lists mountain biking, outdoor activity sites, river and sky activities and hot springs, and wooden paths reached by lift: &ldquo;you&rsquo;ll need more than a day to fit everything in!&rdquo;</p>
<p>Outside winter the Nagano bus runs its spring-to-autumn timetable (in 2026, 1 April to 11 December), at 2,500 yen to Ochikura, Tsugaike Kogen, Hakuba Norikura and Hakuba Cortina.</p>
""" + sources(["jnto", "hvpb", "alpico"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Most trips start at Tokyo Station: our <a href="/blog/tokyo-station-guide?src=__SRCQ__">Tokyo Station guide</a> has the Marunouchi and Yaesu sides, the Shinkansen platforms and the lockers, and the <a href="/tokyo-pocket?src=__SRCQ__">Tokyo Station Pocket Guide</a> has the same on your phone, offline. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Tokyo Station Pocket Guide: no app, works offline</h3>
<p>Your trip to Hakuba starts at Tokyo Station: the Marunouchi and Yaesu sides, the Shinkansen platforms and the lockers, on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/tokyo-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Tokyo Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 1 December 2026 against the Hakuba Valley Promotion Board, Alpico, JR East, the Japan Rail Pass site, Hakuba Village, Hakuba Happo-one Snow Resort, Nagano Prefecture, the Nagano Prefectural Police, the Japan Meteorological Agency and JNTO. Where the official sources differ (the Line-V shuttle fare, the Shinjuku bus fares, the lift ticket deposit, where the daily Azusa ends) we give both. Where an official page did not tell us something (the 2026/27 airport buses, Hakuba Station&rsquo;s lockers and ATMs, each resort&rsquo;s season dates, night-skiing hours, the shuttle bus times, the size of the village&rsquo;s fines) we say so instead of guessing. The safety section quotes the official rules and adds no advice of our own. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>1 Dec 2026:</strong> first version: getting there from Tokyo, Kanazawa, Osaka, Nagoya and Matsumoto, arriving, the 2026/27 shuttle buses, lift passes and the ten resorts, snow and mountain safety, winter weather, the village&rsquo;s rules, help, and Hakuba outside the ski season.</li>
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
    + _card("Kanazawa Station Guide 2026", "Which exit, lockers and bags, the Loop Bus, Kenrokuen and Higashi Chaya, and the trains from Tokyo and Kyoto.", "/blog/kanazawa-station-guide", "Station Guide")
    + _card("Japan Travel &amp; Packing Guide 2026", "What to pack, entry rules, money, transport and etiquette for a first trip.", "/blog/japan-travel-packing-guide", "Destination Guide")
    + _card("Japan 7-Day Itinerary on a Budget", "Tokyo and Kyoto in a week, day by day, with what it costs.", "/blog/japan-7-day-itinerary-budget", "Itinerary")
    + '    </div>\n</div>')


# ---- tours box: a search for Hakuba (partner D7IXONS, its own cmp so clicks can be told apart), copied from w101.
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

GYG_Q = "hakuba"
GYG_CMP = "ps-hakuba-gyg"
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-hakuba").replace("__HEAD__", "Ski lessons, snow tours and activities in Hakuba")
           .replace("__BLURB__", "Lessons, guided tours and activities in and around Hakuba, as listed by our partner. Check what is included, the meeting point and the pick-up before you book.")
           .replace("__MORE__", "See more lessons, tours and activities in Hakuba")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", "Hakuba").replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w101's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-hakuba-picks"
GYG_PICKS = [("Ski and snowboard lessons in Hakuba", "hakuba ski lesson"),
             ("Snow monkey tours from Hakuba", "snow monkey tour hakuba")]
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">Popular in Hakuba</strong> (partner link): %s</p>') % (
    GYG_PICKS_PID, " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-hakuba-%d" % (quote(q), GYG_PARTNER, n)), lab)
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
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published December 1, 2026 · Last updated December 2026 · Facts checked 1 Dec 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    WARN_CSS,
    '<p>Hakuba is a ski valley in the Northern Alps of Nagano Prefecture, about three hours from Tokyo by bullet train and bus. '
    'This guide puts the official answers for winter 2026/27 in one place: the trains and buses from Tokyo and when to book them, the shuttle buses between the resorts, '
    'the lift pass, the snow safety rules in the resorts&rsquo; own words, the weather and where to get help, with a clear note where we could not confirm something.</p>',
    INTRO_WHAT,
    toc_html,
    QUICK,
    FROM_TOKYO,
    FROM_ELSE,
    ARRIVING,
    AROUND,
    PASSES,
    GYG_BOX,
    GYG_PICKS_ROW,
    SAFETY,
    WEATHER,
    RULES,
    HELP,
    airalo,
    GREEN,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Going on after Hakuba?</strong> A Kagayaki from Nagano reaches Kanazawa in about 1 h 5: our <a href="/blog/kanazawa-station-guide">Kanazawa Station guide</a> has the station, '
    'and the thatched village of <a href="/blog/shirakawa-go">Shirakawa-go</a> is a bus ride from there.\n</div>',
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
           'read on 1 December 2026. Timetables, fares, lift prices, shuttle routes and opening hours change, so check them for your date.</p>\n'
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
    __import__("hero_scene").scene("alps-snow"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Destination Guide • Japan · Published 1 Dec 2026 · __READ__ min read</div>',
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
for _bad in ("Golden Gai", "Omoide", "Ogimachi", "Gokayama", "Nohi", "gassho", "light-up", "Wada House", "kanazawa-pocket", "Takayama"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover text from another guide in the Hakuba article: %r" % _bad)
# autumn photos stay out of the winter sections (owner's October 2026 photos)
for _sec in ("safety", "weather", "around", "from-tokyo"):
    _m = re.search(r'<h2 id="%s">.*?(?=<h2 id=)' % _sec, BODY, re.S)
    if not _m or "/images/hakuba-" in _m.group(0):
        die("an autumn photo sits in the %s section (or the section is missing)" % _sec)
if BODY.count("Our photo.</figcaption>") != 3:
    die("expected the owner's three photos on the page")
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
for _pid in ("jw-shinkansen-hakuba", "gyg-hakuba", "gyg-hakuba-picks", "airalo-hakuba"):
    if page.count('data-ps-placement="%s"' % _pid) != 1:
        die("placement %s not on the page exactly once" % _pid)
PUB = os.path.join(ROOT, "public")
for _p in ("tokyo-pocket.html", "japan.html", "japan-budget.html", "blog/tokyo-station-guide.html", "blog/shinjuku-station-guide.html",
           "blog/narita-airport-guide.html", "blog/haneda-airport-guide.html", "blog/kanazawa-station-guide.html", "blog/shirakawa-go.html",
           "blog/japan-travel-packing-guide.html", "blog/japan-7-day-itinerary-budget.html",
           "images/hakuba-river-mountains-800.webp", "images/hakuba-chairlift-autumn-800.webp", "images/hakuba-autumn-trees-800.webp"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page or photo missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/shirakawa-go" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Shirakawa-go card (anchor for the new card) was not found: run w110 first")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Hakuba: title card with snowy mountain peaks" width="680" height="340" loading="lazy">\n'
            '            <div class="blog-card-body">\n'
            '                <span class="tag">Destination Guide</span>\n'
            '                <h2>%s</h2>\n'
            '                <p>%s</p>\n'
            '                <span class="meta">December 1, 2026 &middot; %d min read</span>\n'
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
    """A plain dark title card in the style of the other route cards: the name and snowy peaks of the Northern Alps."""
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
    import random
    rnd = random.Random(12)
    W, H, S = 680, 340, 2
    im = Image.new("RGB", (W * S, H * S))
    px = im.load()
    c0, c1 = (15, 15, 35), (30, 64, 175)
    for y in range(H * S):
        for x in range(W * S):
            t_ = min(1.0, max(0.0, (x / (W * S)) * 0.55 + (y / (H * S)) * 0.45))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t_) for i in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    big = ImageFont.truetype(fb, 52 * S)
    small = ImageFont.truetype(fr, 21 * S)
    d.text((44 * S, 88 * S), "Hakuba", font=big, fill=(255, 255, 255))
    d.text((44 * S, 152 * S), "ski trip, 2026/27", font=ImageFont.truetype(fb, 30 * S), fill=(255, 255, 255))
    d.text((46 * S, 218 * S), "From Tokyo by train and bus", font=small, fill=(201, 209, 240))
    def P(pts, c):
        d.polygon([(x * S, y * S) for x, y in pts], fill=c)
    # three peaks of the Northern Alps with snow caps, a lower ridge in front
    P(((380, 300), (470, 150), (520, 200), (580, 96), (640, 180), (680, 150), (680, 300)), (88, 100, 150))
    P(((440, 186), (470, 150), (500, 182), (486, 196), (470, 180), (456, 198)), (244, 246, 252))      # snow, left peak
    P(((548, 150), (580, 96), (616, 146), (600, 160), (582, 140), (566, 162)), (244, 246, 252))       # snow, main peak
    P(((656, 168), (680, 150), (680, 184), (668, 178)), (244, 246, 252))                              # snow, right peak
    P(((360, 300), (430, 246), (500, 270), (570, 232), (680, 262), (680, 300)), (58, 65, 118))        # nearer ridge
    P(((560, 300), (600, 258), (612, 300)), (232, 236, 248))                                          # a ski run on the ridge
    d.rectangle((0, 300 * S, W * S, H * S), fill=(232, 236, 248))
    for _ in range(80):                                                                              # falling snow
        x, y = rnd.randint(400, 676), rnd.randint(20, 296)
        r = rnd.choice((1.2, 1.6, 2.0))
        d.ellipse((int((x - r) * S), int((y - r) * S), int((x + r) * S), int((y + r) * S)), fill=(255, 255, 255, rnd.randint(120, 230)))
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
