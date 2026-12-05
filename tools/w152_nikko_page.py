#!/usr/bin/env python3
"""
w152: new page /blog/nikko-day-trip (5 Dec 2026, owner's go-ahead: "yes, start with Nikko", the next place after
Kamakura). Nikko as a day trip from Tokyo: the Tobu limited expresses from Asakusa (Tobu's English timetable revised 14
March 2026, there and back, and the last train), the Spacia Nikko from Shinjuku, the JR way by Shinkansen to Utsunomiya
and the JR Nikko Line (JR East's December 2026 weekday times, and the last way back), the JAPAN RAIL PASS, the JR East
regional passes and the NIKKO PASS (in Tobu's own words), the buses (the World Heritage loop bus, this winter's weekend
turn-back at Taiyuin, the buses to Lake Chuzenji) with Tobu Bus's official fares (D64), our own example of a day
(labelled), Toshogu, Rinnoji and Taiyuin, Futarasan and the Shinkyo bridge, Kanmangafuchi, Lake Chuzenji and Kegon Falls,
winter and New Year, and help. An article without its own Pocket Guide: it points to the Tokyo Station, Ueno and Shinjuku
Pocket Guides. Built from the Kamakura generator (w151): same template, helpers, TOC tiles, FAQ, related posts and the
one Sources list. Official sources are NAMED, never linked (D59).

Run from the repo root:  python3 tools/w152_nikko_page.py   (right after w151 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (the hub card after the Kamakura card), w75 (Packy, topic
"japan", starters "nikko"), w76, w77, w79, w87, w92, w137, w97 and w72 (see CLAUDE.md). A card on /blog and a sitemap
entry (this script). Links in, written here (marker ps-nikko-link, idempotent): a line in the Tokyo Station guide's
"Leaving Tokyo" list after Kamakura, a sentence after the Kamakura sentence in the Shinjuku Station guide's day trips and a
sentence after the Kusatsu sentence in the Ueno Station guide.

Facts: ONLY from docs/research/nikko-sources.md (read 5 Dec 2026: the Nikko City Tourism Association's Japanese and English
sites, Tobu Railway, Tobu Bus Nikko, JR East's timetables, the JAPAN RAIL PASS official site, Nikko Toshogu, Nikkozan
Rinnoji, Nikko Futarasan Jinja, the Kegon Falls elevator and Nikko City), plus the Japan Visitor Hotline from
japan-basics-sources.md. The note's "Gaps" section is obeyed: no Toshogu photo or shoes rules, nothing on which buildings
are under repair (only the shrine's own "some areas may be restricted"), no special New Year hours, no Tobu or JR train
fares, no Spacia X calendar, no weekend JR times, no count of the Shinjuku trains, no Kinu 156 connection, no monkey rules,
no Kanmangafuchi route or winter path, no Irohazaka winter rules, no Yumoto bath hours, no lake cruise in winter, no highway
buses. Body copy carries no prices except Tobu Bus's official fares in the getting-there table (D64, with the operator and
checked date); shrines, temples, the elevator, passes, lockers and luggage delivery are "a fee". Partner names never appear
in our own words (D47).

Partner blocks (no Klook, no Booking.com, no luggage storage, no transfer box, no car rental): a tours box with a search for
"nikko toshogu" (placement gyg-nikko-day-trip, cmp ps-nikko-day-trip; the widget's results checked 5 Dec 2026: Nikko and
Toshogu tours) after the getting-there section, and a row of two targeted searches under it (placement
gyg-nikko-day-trip-picks, cmp -1 and -2; checked: Nikko day trips from Tokyo, Nikko walking tours); the eSIM tiles copied
from the Japan guide (placement airalo-nikko-day-trip) before "Plan the trip". SafetyWing from w64.

Hero: a drawn scene of the red Shinkyo bridge over the river, cedars, snow and mountains, no people (tools/hero_scene.py,
kind "nikko-shinkyo"). The blog card image public/images/nikko-day-trip-card-680.webp is drawn here with Pillow (title, a
red arched bridge, cedars and the river); an existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/nikko-day-trip.html from the site template plus new body content.
  2. Makes public/images/nikko-day-trip-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Kamakura card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the links (marker ps-nikko-link) to the Tokyo, Shinjuku and Ueno Station guides.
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
SLUG = "nikko-day-trip"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-05"
READ_MIN = 12   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_nikko"   # ?src= on our own links from this page

TITLE = "Nikko Day Trip 2026/27: Trains from Tokyo, Toshogu, Kegon Falls and Winter Hours | PackSmart Blog"
H1 = "Nikko Day Trip from Tokyo: Trains, Toshogu and Kegon Falls"
DESC = ("Nikko from Tokyo: Tobu and JR times there and back, the passes, the loop bus, Toshogu and Rinnoji winter hours, "
        "Lake Chuzenji and Kegon Falls.")
KEYWORDS = ("Nikko day trip, Nikko from Tokyo, Tokyo to Nikko train, Asakusa to Nikko, Nikko Toshogu, Rinnoji, Taiyuin, "
            "Futarasan, Shinkyo bridge, Kanmangafuchi, Lake Chuzenji, Kegon Falls, NIKKO PASS, Nikko JR Pass, Nikko winter")
CARD_IMG = "nikko-day-trip-card-680.webp"
CARD_TEXT = ("Toshogu, Rinnoji and the Shinkyo bridge about two hours from Tokyo: the Tobu and JR times there and back, the "
             "passes, the loop bus and the winter hours.")

if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 5 December 2026; the URLs are in
#      docs/research/nikko-sources.md.
CHECKED = "Checked 5 December 2026."
SRC = {
    "tourism": "Nikko City Tourism Association (its Japanese and English sites): access, the FAQ, basic information, the tourist information centres, the JR East regional passes, the spot pages and the events pages",
    "tobu": "Tobu Railway: the access page, the limited express pages, the English limited express timetable (revised 14 March 2026) and the NIKKO PASS pages",
    "tobubus": "Tobu Bus Nikko: the winter timetable from 1 December 2026, the notices on the World Heritage loop bus and the Chuzenji-onsen stops, the riding guide, the fares and the passes",
    "jr": "JR East: the Tokyo, Utsunomiya and Nikko station timetables and the train pages, December 2026",
    "jrpass": "JAPAN RAIL PASS official site: routes",
    "toshogu": "Nikko Toshogu: visiting hours, the visiting area, the buildings, the museums, the current notices and access",
    "rinnoji": "Nikkozan Rinnoji: hours, the days closed for viewing, New Year and the English leaflet",
    "futarasan": "Nikko Futarasan Jinja: notices, Mt Nantai, the Chugushi treasure hall and New Year",
    "kegon": "Kegon Falls elevator: hours and rules",
    "city": "Nikko City: winter driving, the barrier-free maps and the wildlife warnings",
    "jnto": "Japan National Tourism Organization (JNTO): the Japan Visitor Hotline",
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


# ---------------------------------------------------------------- body content
def esc(s):
    return html.escape(s, quote=False)


FAQ = [
    ("How do I get from Tokyo to Nikko?",
     "The Tobu limited expresses run from Asakusa to Tobu-Nikko in about 1 hour 50 minutes with no change; all seats are "
     "reserved, so buy the limited express ticket before you board. From Shinjuku, the Spacia Nikko runs to Tobu-Nikko in "
     "about 2 hours. The JR way is the Shinkansen from Tokyo or Ueno to Utsunomiya, about 50 minutes, then the JR Nikko "
     "Line to Nikko, about 45 minutes."),
    ("Does the JR Pass cover Nikko?",
     "The JAPAN RAIL PASS covers the Shinkansen to Utsunomiya and the JR Nikko Line in full. On the through trains from "
     "Shinjuku it covers only the JR part: the Tobu part from Kurihashi to Tobu-Nikko is paid separately. It does not "
     "cover the Tobu trains from Asakusa."),
    ("What is the NIKKO PASS?",
     "Tobu's NIKKO PASS is sold only to foreign travellers. The World Heritage Area pass, valid 2 days, gives one round trip "
     "between Asakusa and Shimo-Imaichi, the Tobu trains on to Tobu-Nikko and Kinugawa and Tobu's buses in the World "
     "Heritage area. The All Area pass, valid 4 days, adds the buses to Lake Chuzenji and Yumoto. In Tobu's words, a "
     "limited express ticket needs to be purchased separately, and shrine and temple entry is not included."),
    ("What are Toshogu's opening hours?",
     "From 1 November to 31 March 9:00 to 16:00, and from 1 April to 31 October 9:00 to 17:00. Entry ends 30 minutes "
     "before closing. The ticket counter takes cash only."),
    ("How do I get from the station to Toshogu?",
     "Take the World Heritage loop bus from JR Nikko or Tobu-Nikko Station; this winter the first leaves JR Nikko at 8:22 and "
     "the last at 16:35. On weekends, holidays and at New Year it turns back early, and the nearest stop to Toshogu is then "
     "Yasukawacho. Buses towards Lake Chuzenji stop at Nishisando Iriguchi, which Tobu Bus calls the closest stop to Toshogu, "
     "Rinnoji and Futarasan."),
    ("How do I get to Lake Chuzenji and Kegon Falls?",
     "By Tobu Bus from JR Nikko or Tobu-Nikko Station to Chuzenji-onsen, about 50 minutes; express buses run on some "
     "departures. Kegon Falls is about 5 minutes' walk from the bus stop. The Akechidaira Ropeway is suspended until 31 "
     "August 2027."),
    ("Can I pay by card in Nikko?",
     "Most hotels take credit cards, but few restaurants and souvenir shops do, the tourism association says, and Toshogu, "
     "Futarasan and the Shinkyo bridge take cash only. ATMs at banks, post offices and 7-Eleven take cards from abroad. "
     "The buses in the Nikko and Oku-Nikko areas take a contactless card tap."),
    ("Where can I leave my luggage in Nikko?",
     "There are coin lockers at Tobu-Nikko and JR Nikko stations and at the tourist information centre at Tobu-Nikko. Bags "
     "can also be sent from Tobu-Nikko Station to the World Heritage area, Lake Chuzenji and Yumoto for a fee: hand them in "
     "by 14:00 and they arrive by 17:00."),
    ("How cold is Nikko in winter?",
     "In central Nikko the average high and low are about 8.5 and -1.6 degrees in December and about 5.8 and -4.2 in "
     "January, the tourism association says, and Lake Chuzenji and Yumoto can be 5 degrees or more colder. It advises an "
     "overcoat and shoes with grippy soles for snow and ice."),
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
    "about": [{"@type": "Place", "name": "Nikko"}, {"@type": "Place", "name": "Nikko Toshogu"},
              {"@type": "Place", "name": "Rinnoji"}, {"@type": "Place", "name": "Shinkyo"},
              {"@type": "Place", "name": "Kegon Falls"}, {"@type": "Place", "name": "Lake Chuzenji"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Nikko day trip", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: Nikko in a day"),
    ("getting-there", "Getting there from Tokyo"),
    ("trains", "The trains: times there and back"),
    ("passes", "Passes: the JR Pass and the NIKKO PASS"),
    ("buses", "Getting around: the buses"),
    ("example-day", "A day in Nikko (our example)"),
    ("toshogu", "Nikko Toshogu"),
    ("rinnoji", "Rinnoji and Taiyuin"),
    ("futarasan", "Futarasan and the Shinkyo bridge"),
    ("kanmangafuchi", "Kanmangafuchi"),
    ("lake", "Lake Chuzenji and Kegon Falls"),
    ("winter", "Winter and New Year"),
    ("help", "Help: luggage, money and emergencies"),
    ("plan", "Plan the trip"),
    ("save-offline", "Pocket Guides for the way there"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "getting-there": "Getting there", "trains": "Trains", "passes": "Passes",
    "buses": "Buses", "example-day": "A day here", "toshogu": "Toshogu", "rinnoji": "Rinnoji",
    "futarasan": "Shinkyo", "kanmangafuchi": "Kanmangafuchi", "lake": "Lake and falls", "winter": "Winter", "help": "Help",
    "plan": "Plan", "save-offline": "Pocket Guides", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "The day in brief"),
    ("getting-there", "&#128645;", "Getting there", "Asakusa, Shinjuku, JR"),
    ("trains", "&#128338;", "Train times", "There and back"),
    ("passes", "&#127915;", "Passes", "JR Pass, NIKKO PASS"),
    ("buses", "&#128652;", "The buses", "Loop bus, the lake"),
    ("example-day", "&#128339;", "A day here", "Our example"),
    ("toshogu", "&#9961;&#65039;", "Toshogu", "Hours and what to see"),
    ("lake", "&#127966;&#65039;", "Kegon Falls", "Lake Chuzenji"),
    ("winter", "&#10052;&#65039;", "Winter", "Hours and New Year"),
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
.ps-ok{background:#E7FAF5;border:2px solid #00C9A7;border-radius:14px;padding:16px 18px;margin:20px 0;line-height:1.55}
.ps-ok strong.h{display:block;font-size:1.12rem;color:#0a6f5d;margin:0 0 6px}
.ps-ok p{margin:0}
.ps-warn{background:#FDECEF;border:2px solid #E94560;border-radius:14px;padding:16px 18px;margin:20px 0;line-height:1.55}
.ps-warn strong.h{display:block;font-size:1.12rem;color:#a3243b;margin:0 0 6px}
.ps-warn p{margin:0 0 8px}
.ps-warn p:last-child{margin:0}
.ps-times{list-style:none;padding:0;margin:8px 0 20px;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:6px 18px}
.ps-times li{margin:0;padding:6px 0;border-bottom:1px solid #eee;font-variant-numeric:tabular-nums}
.ps-times span{color:#666;font-size:.92em}
</style>"""




QUICK = """<div class="ps-card" id="quick">
<h2>Quick answer: Nikko in a day</h2>
<ul>
<li><strong>What:</strong> a mountain town north of Tokyo with the World Heritage shrines and temples of Nikko (Toshogu, Rinnoji and Futarasan), the red Shinkyo bridge, and Lake Chuzenji and Kegon Falls higher up.</li>
<li><strong>From Asakusa:</strong> Tobu&rsquo;s limited expresses to Tobu-Nikko, about 1 hour 50 minutes, no change. All seats are reserved: buy the limited express ticket before you board.</li>
<li><strong>With the JR Pass:</strong> the Shinkansen from Tokyo or Ueno to Utsunomiya, about 50 minutes, then the JR Nikko Line, about 45 minutes. Both are covered.</li>
<li><strong>Getting around:</strong> the World Heritage loop bus from the stations to the shrines; Tobu&rsquo;s buses up to Lake Chuzenji, about 50 minutes.</li>
<li><strong>Winter hours:</strong> Toshogu 9:00 to 16:00, Rinnoji 8:00 to 16:00, last entry 30 minutes before. The last loop bus leaves JR Nikko at 16:35. Start early.</li>
<li><strong>Bring cash:</strong> Toshogu, Futarasan and the Shinkyo bridge take cash only, and few restaurants take cards.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From the Nikko City Tourism Association, Tobu Railway, Tobu Bus, JR East, Nikko Toshogu and Rinnoji, checked 5 Dec 2026.</p>
</div>"""

GETTING = """<h2 id="getting-there">Getting there from Tokyo</h2>
<p>Nikko is about two hours from Tokyo, the tourism association says. There are two stations: <strong>Tobu-Nikko</strong> for Tobu&rsquo;s trains and <strong>JR Nikko</strong> for the JR Nikko Line. The buses to the shrines and to Lake Chuzenji call at both.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Way</th><th>From</th><th>Time</th><th>Good to know</th></tr></thead>
<tbody>
<tr><td><strong>Tobu limited express</strong> (Spacia X, Revaty Kegon, Kegon)</td><td>Asakusa (also Tokyo Skytree, Kita-Senju)</td><td>About 1 h 50 min</td><td>No change. All seats reserved: buy the limited express ticket before boarding. Times below</td></tr>
<tr><td><strong>Tobu local and rapid trains</strong></td><td>Asakusa</td><td>About an hour longer</td><td>About half the fare of the limited express, the tourism association says</td></tr>
<tr><td><strong>Spacia Nikko</strong> (through train, JR and Tobu)</td><td>Shinjuku (also Ikebukuro, Omiya)</td><td>About 2 h</td><td>Leaves JR Shinjuku from Track 5 or 6. You cannot board with Suica or PASMO: buy the limited express ticket and the basic fare ticket in advance</td></tr>
<tr><td><strong>Shinkansen and JR Nikko Line</strong></td><td>Tokyo, Ueno</td><td>About 50 min to Utsunomiya, then about 45 min</td><td>One change at Utsunomiya; the JR Nikko Line runs about once an hour. Fully covered by the JR Pass</td></tr>
<tr><td><strong>From Narita Airport</strong></td><td>Narita</td><td>About 2 h 45 min to Utsunomiya by bus</td><td>No direct transport: the &ldquo;Maronier-go&rdquo; bus to Utsunomiya, then the JR Nikko Line; or the Skyliner into Tokyo, then Tobu</td></tr>
<tr><td><strong>From Haneda Airport</strong></td><td>Haneda</td><td>About 40 min to Asakusa</td><td>The Keikyu Line to Asakusa, then Tobu, just under 2 hours</td></tr>
<tr><td><strong>Tobu Bus</strong> (in Nikko)</td><td>JR Nikko, Tobu-Nikko</td><td>5 to 7 min to Shinkyo, about 50 min to Chuzenji-onsen</td><td><span class="ps-fare">220 yen to Shinkyo, 350 yen to Nishisando Iriguchi, 1,250 yen to Chuzenji-onsen, 1,950 yen to Yumoto-onsen</span> one way (Tobu Bus, checked 5 December 2026)</td></tr>
</tbody></table></div>
<ul>
<li><strong>Buying Tobu tickets:</strong> the Spacia X and Revaty seats are all reserved, and Tobu asks you to buy the limited express ticket before boarding. The Revaty has free Wi-Fi and power outlets.</li>
<li><strong>Passes:</strong> the JR Pass and the NIKKO PASS cover different trains; see <a href="#passes">Passes</a> below.</li>
</ul>
""" + sources(["tourism", "tobu", "jr", "tobubus"])

TRAINS = """<h2 id="trains">The trains: times there and back</h2>
<p><strong>Tobu, Asakusa to Tobu-Nikko.</strong> From Tobu&rsquo;s English limited express timetable, revised 14 March 2026: check it for your date before you go. Trains also stop at Tokyo Skytree about 3 minutes and Kita-Senju about 13 minutes after Asakusa. Leaves Asakusa &rarr; arrives Tobu-Nikko:</p>
<ul class="ps-times">
<li><strong>6:30</strong> &rarr; 8:25 <span>(Revaty Kegon)</span></li>
<li><strong>7:50</strong> &rarr; 9:39 <span>(Spacia X)</span></li>
<li><strong>9:00</strong> &rarr; 10:50 <span>(Spacia X)</span></li>
<li><strong>9:30</strong> &rarr; 11:22 <span>(Revaty Kegon)</span></li>
<li><strong>10:00</strong> &rarr; 11:49 <span>(Spacia X)</span></li>
<li><strong>11:00</strong> &rarr; 12:51 <span>(Revaty Kegon)</span></li>
</ul>
<p>Some Spacia X trains go to Kinugawa-Onsen, not Tobu-Nikko: check the destination when you book.</p>
<p><strong>Tobu, back to Asakusa.</strong> Leaves Tobu-Nikko &rarr; arrives Asakusa:</p>
<ul class="ps-times">
<li><strong>14:57</strong> &rarr; 16:45 <span>(Kegon)</span></li>
<li><strong>16:20</strong> &rarr; 18:15 <span>(Revaty Kegon)</span></li>
<li><strong>17:22</strong> &rarr; 19:15 <span>(Revaty Kegon)</span></li>
<li><strong>17:44</strong> &rarr; 19:35 <span>(Spacia X)</span></li>
</ul>
<p>The <strong>last daily limited express</strong> from Tobu-Nikko leaves at 18:41 (Asakusa 20:35).</p>
<p><strong>From Shinjuku.</strong> The Spacia Nikko leaves Shinjuku at 9:34 every day (Ikebukuro 9:40, Omiya 10:04) and reaches Tobu-Nikko at 11:31. Back, it leaves Tobu-Nikko at 16:38 and reaches Shinjuku at 18:35.</p>
<p><strong>The JR way.</strong> JR East&rsquo;s December 2026 timetable, <strong>weekdays</strong>; weekend and holiday times differ. The Tohoku Shinkansen from Tokyo to Utsunomiya takes about 48 to 54 minutes, for example 8:07 &rarr; 9:00. The JR Nikko Line from Utsunomiya runs about once an hour, for example 8:46 &rarr; Nikko 9:28 and 9:36 &rarr; Nikko 10:18, about 43 minutes.</p>
<p><strong>Back by JR.</strong> An easy way: Nikko 19:19 &rarr; Utsunomiya 20:02, then the Shinkansen at 20:23 &rarr; Tokyo 21:12. The <strong>last way back</strong>: the last train from Nikko at 21:52 &rarr; Utsunomiya 22:32, then the Shinkansen at 22:54 &rarr; Ueno 23:38, Tokyo 23:44.</p>
""" + sources(["tobu", "jr"])

PASSES = """<h2 id="passes">Passes: the JR Pass and the NIKKO PASS</h2>
<ul>
<li><strong>JAPAN RAIL PASS:</strong> covers the Shinkansen to Utsunomiya and the JR Nikko Line in full. On the through trains from Shinjuku it covers only the JR part; the Tobu part, Kurihashi to Tobu-Nikko, is paid separately. The Tobu trains from Asakusa are not JR.</li>
<li><strong>JR East regional passes</strong> (the JR TOKYO Wide Pass, the JR EAST PASS for Tohoku or for Nagano and Niigata, and the JR East-South Hokkaido Rail Pass): valid on reserved seats in the ordinary cars of the through trains from Shinjuku, on Tobu&rsquo;s local and rapid trains from Shimo-Imaichi to Tobu-Nikko and Kinugawa-Onsen, and on local JR buses. Not on Tobu&rsquo;s own limited expresses from Asakusa, the tourism association says.</li>
<li><strong>NIKKO PASS</strong> (Tobu), &ldquo;only available to foreign travelers&rdquo;. The <strong>World Heritage Area</strong> pass, valid 2 days: one round trip Asakusa to Shimo-Imaichi, all Tobu trains between Shimo-Imaichi, Tobu-Nikko and Shin-Fujiwara, and Tobu&rsquo;s buses in the World Heritage area. The <strong>All Area</strong> pass, valid 4 days, adds all of Tobu&rsquo;s buses in Nikko, to Lake Chuzenji and Yumoto. For both, in Tobu&rsquo;s words: &ldquo;A limited express ticket needs to be purchased separately.&rdquo; Shrine and temple entry is not included. Tobu says the Shinjuku and Ikebukuro route is not covered.</li>
<li><strong>Bus day pass:</strong> the loop bus has its own day pass, the Sekai-isan Meguri Tegata, for a fee, valid only on the day you use it; Tobu Bus also sells passes to Chuzenji-onsen and Yumoto-onsen. Sold at the Tobu-Nikko Station Tourist Center (8:20 to 16:20, every day) and as mobile tickets in the NIKKO MaaS and Jorudan apps.</li>
</ul>
""" + sources(["jrpass", "tourism", "tobu", "tobubus"])

BUSES = """<h2 id="buses">Getting around: the buses</h2>
<ul>
<li><strong>World Heritage loop bus:</strong> from JR Nikko and Tobu-Nikko past Shinkyo, Omotesando and Taiyuin Futarasan Jinja-mae and back to the stations. This winter (1 December 2026 to 31 March 2027) the first leaves JR Nikko at 8:22 and the last at 16:35, about every 10 to 15 minutes; some run only on weekends and holidays. From the stations, about 5 to 7 minutes to Shinkyo, 10 to 13 to Omotesando and 15 to 16 to Taiyuin.</li>
<li><strong>This winter&rsquo;s weekend turn-back:</strong> on weekends, holidays, some Mondays and at New Year, the loop bus turns back at Taiyuin Futarasan Jinja-mae, and from 1 to 3 January at Nishisando. On those days the nearest stop to Toshogu is <strong>Yasukawacho</strong>, Tobu Bus says.</li>
<li><strong>The buses towards Lake Chuzenji</strong> also stop at <strong>Nishisando Iriguchi</strong>, which Tobu Bus calls the closest stop to Toshogu, Rinnoji and Futarasan.</li>
<li><strong>Paying:</strong> the stops are numbered. Paying cash, take a numbered ticket when you get on. IC cards, a credit card tap and QR codes are accepted; the buses in the Nikko and Oku-Nikko areas take contactless cards, while those around Kinugawa and further north are generally cash only.</li>
<li><strong>To Lake Chuzenji:</strong> see <a href="#lake">Lake Chuzenji and Kegon Falls</a>.</li>
</ul>
""" + sources(["tobubus", "tourism"])

DAY = """<h2 id="example-day">A day in Nikko (our example)</h2>
<p>This is <strong>our own example</strong> for a weekday in winter, put together from the official times on this page, not an official plan. Everything closes early in winter, so the day starts early.</p>
<ol>
<li><strong>7:50</strong> Spacia X from Asakusa, at Tobu-Nikko 9:39. Pick up a map at the tourist information centre in the station (8:30 to 17:00).</li>
<li><strong>Loop bus to Shinkyo,</strong> 5 to 7 minutes. The bridge is open to walk on from 9:30 to 15:30 in winter; cash only.</li>
<li><strong>Rinnoji&rsquo;s Sanbutsudo,</strong> the main hall, about 30 minutes. In winter the set ticket with Taiyuin is sold only until 13:30, so buy it in the morning.</li>
<li><strong>Toshogu,</strong> 9:00 to 16:00, last entry 15:30: the Yomeimon gate, the three monkeys, the sleeping cat and the steps up to Ieyasu&rsquo;s tomb. Bring cash for the ticket.</li>
<li><strong>Futarasan and Taiyuin,</strong> by the Taiyuin Futarasan Jinja-mae bus stop; allow about an hour for Taiyuin.</li>
<li><strong>Back:</strong> the loop bus to the stations (the last leaves JR Nikko at 16:35), then Tobu at 17:22 (Asakusa 19:15) or 17:44 (Asakusa 19:35).</li>
</ol>
<p>Lake Chuzenji and Kegon Falls make a long day on top of the shrines in winter, with the buses about 50 minutes each way and the falls&rsquo; elevator closing at 16:30.</p>
""" + sources(["tobu", "tourism", "tobubus", "rinnoji", "toshogu", "kegon"])

TOSHOGU = """<h2 id="toshogu">Nikko Toshogu</h2>
<p>Toshogu is the shrine of Tokugawa Ieyasu, founded in 1617 and rebuilt by Iemitsu in 1636. With Futarasan and Rinnoji it has been a World Heritage Site since 1999, as the &ldquo;Shrines and Temples of Nikko&rdquo;. It has 55 buildings, 8 of them National Treasures, the tourism association says.</p>
<ul>
<li><strong>Hours:</strong> 1 November to 31 March 9:00 to 16:00; 1 April to 31 October 9:00 to 17:00. Entry ends 30 minutes before closing.</li>
<li><strong>Paying:</strong> cash only at the ticket counter. Vouchers bought online are exchanged at the Tobu-Nikko Station Tourist Center, not at the shrine.</li>
<li><strong>What you see:</strong> from the Omotemon gate to the <strong>Yomeimon</strong>, a National Treasure with more than 500 carvings, also called the gate you could gaze at all day; the <strong>sacred stable</strong> with its eight monkey panels, among them the three monkeys, &ldquo;see no evil, speak no evil, hear no evil&rdquo;; the <strong>sleeping cat</strong> in the east cloister, a National Treasure, with the steps behind it up to the <strong>Okumiya</strong>, Ieyasu&rsquo;s tomb; and the Honjido with its crying dragon.</li>
<li><strong>Repairs and events:</strong> the shrine says some areas may be restricted for festivals, events or repair work.</li>
<li><strong>Until 27 December 2026:</strong> two JoJo prints by Araki Hirohiko hang near the sleeping cat, seen as you walk past.</li>
<li><strong>Audio guide</strong> in Japanese, English and Chinese, lent just inside the Omotemon gate, 9:00 to 15:00 from November to March.</li>
<li><strong>Treasure Museum and Art Museum:</strong> the shrine&rsquo;s hours, open all year.</li>
<li><strong>Access:</strong> a wheelchair ramp runs from the Omotemon up to the steps below the Yomeimon.</li>
</ul>
""" + sources(["toshogu", "tourism"])

RINNOJI = """<h2 id="rinnoji">Rinnoji and Taiyuin</h2>
<p>Rinnoji was founded in 766 by Shodo Shonin, the temple says. Its main hall, the <strong>Sanbutsudo</strong>, holds three large statues: the thousand-armed Senju Kannon, Amida and the horse-headed Bato Kannon. <strong>Taiyuin</strong> is the mausoleum of Iemitsu, with 22 National Treasures and Important Cultural Properties.</p>
<ul>
<li><strong>Hours:</strong> November to March 8:00 to 16:00; April to October 8:00 to 17:00. Entry ends 30 minutes before closing.</li>
<li><strong>Winter tickets:</strong> from November to March the Rinnoji set ticket (Sanbutsudo and Taiyuin) is sold until 13:30. The common ticket for the shrines and temple is suspended.</li>
<li><strong>Closed for viewing this winter:</strong> the Sanbutsudo on the morning of 14 December and all day on 3 February; the Treasure Hall and the Shoyoen garden on 27 January and 25 March 2027. The Gomado is closed for prayers on 14 December and limited on 10 December.</li>
<li><strong>Until 31 March 2027:</strong> a special showing of the hidden Bishamonten statue.</li>
<li><strong>Goma fire prayers</strong> every day from 7:30.</li>
<li><strong>How long:</strong> about 30 minutes for the Sanbutsudo and about an hour for Taiyuin, the tourism association suggests.</li>
</ul>
""" + sources(["rinnoji", "tourism"])

FUTARASAN = """<h2 id="futarasan">Futarasan and the Shinkyo bridge</h2>
<ul>
<li><strong>Futarasan:</strong> founded in 766 by Shodo Shonin; its grounds cover 3,400 hectares, including Mt Nantai and Kegon Falls. Open November to March 9:00 to 16:00 and April to October 8:00 to 17:00, last entry 30 minutes before. Cash only at the ticket counter. Mt Nantai is closed to climbers until 24 April.</li>
<li><strong>Shinkyo:</strong> the red bridge over the Daiya River, owned by Futarasan: 28 m long, 7.4 m wide and 10.6 m above the water. Rebuilt in 1636, washed away in 1902 and rebuilt in 1904; it is counted among Japan&rsquo;s three unusual bridges. Walking on it costs a fee, cash only, 9:30 to 15:30 from November to March and 8:30 to 16:30 from April to October. It is lit up at night. About 20 minutes on foot from the stations, or about 5 minutes by bus.</li>
</ul>
""" + sources(["futarasan", "tourism"])

KANMAN = """<h2 id="kanmangafuchi">Kanmangafuchi</h2>
<p>A small gorge on the Daiya River west of the shrines, made by an eruption of Mt Nantai about 7,000 years ago, the tourism association says. About 70 stone jizo statues line the riverside path; &ldquo;the number changes each time you try to count them&rdquo;. Sanskrit letters carved in the cliff are said to be by Kobo Daishi. It is open all year.</p>
<p>We could not confirm how the path is in snow. Ask at the tourist information centre how to get there and whether it is clear before you go.</p>
""" + sources(["tourism"])

LAKE = """<h2 id="lake">Lake Chuzenji and Kegon Falls</h2>
<ul>
<li><strong>Getting there:</strong> Tobu Bus from JR Nikko or Tobu-Nikko to Chuzenji-onsen, about 50 minutes. Examples this winter: JR Nikko 9:32 &rarr; Chuzenji-onsen 10:20; the express via the toll road, Tobu-Nikko 9:35 &rarr; 10:20 and 11:05 &rarr; 11:50. Back by express 15:20 &rarr; Tobu-Nikko 15:50 and 16:25 &rarr; 16:55; the last buses back leave at 18:32 and 20:02.</li>
<li><strong>The stops at Chuzenji-onsen</strong> have moved while the terminal is renovated: 26A for Yumoto, 26B for JR and Tobu-Nikko, 26C for Hangetsusan and Tachiki Kannon.</li>
<li><strong>Kegon Falls:</strong> 97 m high, flowing out of Lake Chuzenji, about 5 minutes&rsquo; walk from the bus stop. A paid elevator takes you down 100 m to a platform at the foot of the falls: 9:00 to 16:30 from 1 December to 28 February, last entry 20 minutes before closing. In January and February the falls freeze.</li>
<li><strong>Lake Chuzenji:</strong> made by an eruption of Mt Nantai about 20,000 years ago, at 1,269 m &ldquo;Japan&rsquo;s highest natural lake&rdquo;, about 25 km round, with old embassy villas on its shore. In winter look for the splash ice at Utagahama, and wear chain spikes.</li>
<li><strong>Chuzenji (Tachiki Kannon)</strong>, part of Rinnoji, by the lake: 8:30 to 15:30 from December to February. Futarasan&rsquo;s Chugushi treasure hall by the lake: 9:30 to 15:30 from November to March, closed on Tuesdays and Wednesdays.</li>
<li><strong>Closed:</strong> the Akechidaira Ropeway is suspended until 31 August 2027. The lake cruise runs only from mid-April to 30 November.</li>
<li><strong>Light Up Okunikko:</strong> lights by the lake until about mid-December, 16:30 to 21:00.</li>
<li><strong>Colder up here:</strong> Lake Chuzenji and Yumoto can be 5&deg;C or more colder than the town.</li>
</ul>
""" + sources(["tobubus", "tourism", "kegon", "tobu", "rinnoji", "futarasan"])

WINTER = """<h2 id="winter">Winter and New Year</h2>
<ul>
<li><strong>The weather:</strong> average high and low in central Nikko about 8.5&deg;C and &minus;1.6&deg;C in December, 5.8&deg;C and &minus;4.2&deg;C in January and 6.3&deg;C and &minus;3.8&deg;C in February. The tourism association says an overcoat is necessary and advises shoes with grippy soles for snow and ice. Our <a href="/blog/winter-travel-packing-list?src=__SRCQ__">winter packing list</a> has what to wear.</li>
<li><strong>Driving:</strong> winter tyres are needed, and roads can be icy even on sunny days, especially up at the lake, Nikko City says.</li>
<li><strong>Shorter hours:</strong> Toshogu 9:00 to 16:00, Rinnoji and Taiyuin 8:00 to 16:00, Futarasan 9:00 to 16:00, the Shinkyo bridge 9:30 to 15:30, all with last entry 30 minutes before; the last loop bus at 16:35.</li>
<li><strong>New Year:</strong> Rinnoji rings its bell 108 times from 0:00 on 1 January, for about an hour. Toshogu holds its New Year&rsquo;s Eve rite on 31 December and its New Year rites and prayers in January; Futarasan&rsquo;s amulet desks are staffed 8:00 to 17:00 from 1 to 5 January. From 1 to 3 January the loop bus turns back at Nishisando. We could not find special New Year opening hours.</li>
<li><strong>Further away:</strong> the Yunishigawa Kamakura Festival, with small snow huts, 29 January to 28 February 2027, Friday to Sunday, 17:30 to 21:00; Heike Akari at Heike no Sato, 8 to 24 January 2027.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["tourism", "city", "rinnoji", "toshogu", "futarasan", "tobubus"])

HELP = """<h2 id="help">Help: luggage, money and emergencies</h2>
<ul>
<li><strong>Tourist information</strong> (English and Japanese): at Tobu-Nikko Station, every day 8:30 to 17:00; at JR Nikko Station, 9:00 to 17:30; and the Nikko Tourist Information Center on the main street, 9:00 to 17:00. Nikko City Tourism Association: <a href="tel:+81288221525">0288-22-1525</a>.</li>
<li><strong>Luggage:</strong> coin lockers at Tobu-Nikko and JR Nikko stations, the tourist information centre at Tobu-Nikko and the Chuzenji-onsen bus terminal. Bags can be sent from Tobu-Nikko Station to the World Heritage area, Lake Chuzenji and Yumoto for a fee by size: hand them in by 14:00 and they arrive by 17:00.</li>
<li><strong>Money:</strong> ATMs at banks, post offices and 7-Eleven take cards from abroad; currency exchange machines in the Tobu-Nikko Station waiting room. Most hotels take credit cards, but few restaurants and souvenir shops do.</li>
<li><strong>Prayer space</strong> at Tobu-Nikko Station.</li>
<li><strong>Getting around safely:</strong> Nikko City publishes barrier-free maps of the way from the stations to Shinkyo and of the shrines and temple, and warns about bears and hornets.</li>
<li><strong>Tobu Bus Nikko:</strong> <a href="tel:+81288541138">0288-54-1138</a>.</li>
<li><strong>Emergencies:</strong> police <a href="tel:110">110</a>; fire and ambulance <a href="tel:119">119</a>. The Japan Visitor Hotline, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day in English, Chinese and Korean.</li>
</ul>
""" + sources(["tourism", "city", "tobubus", "jnto"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Going the JR way, our <a href="/blog/tokyo-station-guide?src=__SRCQ__">Tokyo Station guide</a> and <a href="/blog/ueno-station-guide?src=__SRCQ__">Ueno Station guide</a> have the platforms, exits and lockers; for the Spacia Nikko, our <a href="/blog/shinjuku-station-guide?src=__SRCQ__">Shinjuku Station guide</a>. Another day out from Tokyo? Our <a href="/blog/kamakura-day-trip?src=__SRCQ__">Kamakura day trip guide</a> has the Great Buddha, and our <a href="/blog/hakone-day-trip?src=__SRCQ__">Hakone day trip guide</a> the hot springs and Lake Ashi. For manners at shrines and temples, see our <a href="/blog/japan-etiquette?src=__SRCQ__">Japanese etiquette guide</a>. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

_PG = ("<a class=\"ps-btn2\" href=\"/%s-pocket?src=__SRCQ__\" onclick=\"try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}\" "
       "style=\"display:inline-block;text-decoration:none;margin:0 8px 8px 0;\">%s</a>")
SAVE_BOX = ("""<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">Pocket Guides for the way there: no app, works offline</h3>
<p>The JR trains to Nikko leave from Tokyo Station and Ueno, and the Spacia Nikko from Shinjuku. Each Pocket Guide has the exits, the platforms, lockers and help on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p>""" + "\n".join(_PG % (k, n) for k, n in (("tokyo", "Tokyo Station Pocket Guide"), ("ueno", "Ueno Station Pocket Guide"), ("shinjuku", "Shinjuku Station Pocket Guide"))) + """</p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""").replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 5 December 2026 against the Nikko City Tourism Association, Tobu Railway, Tobu Bus Nikko, JR East&rsquo;s timetables, the JAPAN RAIL PASS official site, Nikko Toshogu, Rinnoji, Futarasan, the Kegon Falls elevator, Nikko City and JNTO. Where an official page did not tell us something (special New Year hours, weekend JR times, Toshogu&rsquo;s visitor rules, Kanmangafuchi in snow) we say so or leave it out instead of guessing. The only prices on this page are Tobu Bus&rsquo;s official fares; entry fees, train fares and passes change, and the official pages show them. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>5 Dec 2026:</strong> first version: getting there, the Tobu and JR times there and back, the passes, the buses, an example day, Toshogu, Rinnoji and Taiyuin, Futarasan and Shinkyo, Kanmangafuchi, Lake Chuzenji and Kegon Falls, winter and New Year, and help.</li>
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
    + _card("Ueno Station Guide", "The exits, platforms, lockers and help where the Shinkansen to Utsunomiya stops.", "/blog/ueno-station-guide", "Station Guide")
    + _card("Kamakura Day Trip", "Another day out from Tokyo: the Great Buddha, the Zen temples and the JR times there and back.", "/blog/kamakura-day-trip", "Destination Guide")
    + _card("Japanese Etiquette", "Temples, shrines, trains and eating out: what is a rule, what is a custom and where the fines are.", "/blog/japan-etiquette", "Destination Guide")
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




GYG_Q = "nikko toshogu"   # widget results checked 5 Dec 2026: Nikko private tour, Nikko shrine day tour, Toshogu and Kegon tour
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Tours in Nikko")
           .replace("__BLURB__", "Guided tours of Nikko&rsquo;s shrines and temples, many from Tokyo, as listed by our partner. Check what is included, whether entry fees are part of it, the meeting point and the dates before you book.")
           .replace("__MORE__", "See more Nikko tours")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w140's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Nikko day trips from Tokyo", "nikko day trip from tokyo"),   # checked 5 Dec 2026: Nikko day trips from Tokyo
             ("Nikko walking tours", "nikko walking tour")]                # checked 5 Dec 2026: World Heritage walking tours
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">Popular searches</strong> (partner link): %s</p>') % (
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
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published December 5, 2026 · Last updated December 2026 · Facts checked 5 Dec 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    WARN_CSS,
    '<p>Nikko is a mountain town about two hours north of Tokyo by train, with the World Heritage shrines and temples of Toshogu, Rinnoji and Futarasan, '
    'the red Shinkyo bridge, and Lake Chuzenji and Kegon Falls higher up in the mountains. '
    'This guide puts the official answers in one place: the trains there and back with their times, the passes, the buses, the opening hours, '
    'winter and New Year, with a clear note where we could not confirm something.</p>',
    toc_html,
    QUICK,
    GETTING,
    GYG_BOX,
    GYG_PICKS_ROW,
    TRAINS,
    PASSES,
    BUSES,
    DAY,
    TOSHOGU,
    RINNOJI,
    FUTARASAN,
    KANMAN,
    LAKE,
    WINTER,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Hot springs nearby?</strong> Our <a href="/blog/japan-onsen-guide">onsen guide</a> has the onsen towns we cover, '
    'and our <a href="/japan">Japan hub</a> the rest of Japan.\n</div>',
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
if "data-src=" in BODY or len(_src_keys) < len(SRC):
    die("source notes not gathered (%d sources)" % len(_src_keys))
_unused = sorted(set(SRC) - set(_src_keys))
if _unused:
    die("sources listed but not used on the page: %r" % _unused)
SOURCES = ('<h2 id="sources">Sources</h2>\n<p>Every fact on this page comes from the official sources below, '
           'read on 5 December 2026. Timetables, closures, opening hours, fares and ticket rules change, so check them for your date.</p>\n'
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "nikko-shinkyo", 5 Dec 2026)
    __import__("hero_scene").scene("nikko-shinkyo"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Destination Guide • Japan · Published 5 Dec 2026 · __READ__ min read</div>',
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
for _bad in ("Enoden", "Hasedera", "Kotoku", "Daibutsu", "Yokosuka", "Komachi", "Matsumoto", "Shonan"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the Nikko article: %r" % _bad)
# no prices in our own words (owner's rule), except Tobu Bus's official fares (D64), which sit only in one
# <span class="ps-fare"> inside the getting-there table, said with the operator and checked date
_fares = re.findall(r'<span class="ps-fare">(.*?)</span>', _vis, re.S)
if len(_fares) != 1:
    die("expected the bus fares in one ps-fare span in the getting-there table, found %d" % len(_fares))
if "(Tobu Bus, checked 5 December 2026)" not in _vis:
    die("the fares are not said with their operator and checked date (D64)")
_vis_nf = re.sub(r'<span class="ps-fare">.*?</span>', "", _vis, flags=re.S)
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_text_nf = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis_nf))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text_nf)
if _yen:
    die("a price in the body copy outside the bus fares: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the note's rules and limits (nikko-sources.md): said, not guessed
for _need in ("our own example", "weekend and holiday times differ", "14 March 2026", "18:41", "21:52", "9:34", "8:22",
              "16:35", "Yasukawacho", "Nishisando Iriguchi", "9:00 to 16:00", "8:00 to 16:00", "9:30 to 15:30", "13:30",
              "cash only", "suspended", "31 August 2027", "only available to foreign travelers",
              "A limited express ticket needs to be purchased separately", "Suica", "Kurihashi", "27 December 2026",
              "may be restricted", "26B", "by 14:00", "We could not confirm how the path is in snow",
              "We could not find special New Year opening hours", "freeze"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# not verified or prices kept off the page (nikko-sources.md "Prices" and "Gaps"): shrine, temple, elevator, pass, locker
# and bus pass prices, train fares, the Kinu 156 connection, the count of Shinjuku trains, monkey rules, highway buses,
# the lake cruise in winter, photo and shoes rules at Toshogu
for _w in ("1,600 yen", "550 yen", "2,400", "3,000 yen", "8,000", "680 yen", "4,800", "600 yen", "300 yen", "500 yen",
           "400 yen", "3,500", "2,300", "1,500 yen", "Kinu 156", "19:53", "three direct", "highway bus", "monkeys in the wild",
           "no photos", "take off your shoes", "Sogokaikan", "cruise runs in winter", "Spacia X calendar"):
    if re.search(r"(?<![\d,:])" + re.escape(_w) + r"(?![\d,])", _text):
        die("not verified or a price, keep off the page: %r" % _w)
# the Pocket Guide wording (CLAUDE.md): never "app" for the guide, never "Install" or "free" for it
for _w in ("Install", "the app", "free Pocket Guide", "Pocket Guide app"):
    if re.search(r"\b%s\b" % re.escape(_w), _text):
        die("Pocket Guide wording: %r" % _w)
# quiet tone: no exclamation marks or hype words in our visible text
_plain = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", _vis.replace(share, ""))))   # the share row's own JS says "Copied!"
if "!" in _plain:
    die("exclamation mark in the visible text: %r" % _plain[max(0, _plain.index("!") - 60):_plain.index("!") + 5])
for _w in ("must-see", "must see", "hidden gem", "stunning", "breathtaking", "amazing", "unmissable", "bucket list", "adorable"):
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
for _pid in ("gyg-" + SLUG, "gyg-%s-picks" % SLUG, "airalo-" + SLUG):
    if len(re.findall(r'<(?:div|p)\b[^>]* data-ps-placement="%s"' % re.escape(_pid), page)) != 1:
        die("placement %s not on the page exactly once" % _pid)
for _no in ("klook", "radicalstorage", "welcomepickups", "booking.com", "kiwitaxi", "japan-bullettrain", "discovercars"):
    if _no in BODY.lower():
        die("a block this page should not have: " + _no)
for _p in ("tokyo-pocket.html", "ueno-pocket.html", "shinjuku-pocket.html", "japan.html", "japan-budget.html",
           "blog/tokyo-station-guide.html", "blog/ueno-station-guide.html", "blog/shinjuku-station-guide.html",
           "blog/kamakura-day-trip.html", "blog/hakone-day-trip.html", "blog/japan-etiquette.html", "blog/japan-onsen-guide.html",
           "blog/winter-travel-packing-list.html", "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/kamakura-day-trip" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Kamakura card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Nikko day trip: title card with a red arched bridge over a river among cedars" width="680" height="340" loading="lazy">\n'
            '            <div class="blog-card-body">\n'
            '                <span class="tag">Destination Guide</span>\n'
            '                <h2>%s</h2>\n'
            '                <p>%s</p>\n'
            '                <span class="meta">December 5, 2026 &middot; %d min read</span>\n'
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
    """A dark title card in the style of the other route cards: the name, a red arched bridge, cedars and the river."""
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
    c0, c1 = (15, 15, 35), (44, 70, 92)
    for y in range(H * S):
        for x in range(W * S):
            t_ = min(1.0, max(0.0, (x / (W * S)) * 0.35 + (y / (H * S)) * 0.65))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t_) for i in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    d.text((44 * S, 62 * S), "Nikko", font=ImageFont.truetype(fb, 46 * S), fill=(255, 255, 255))
    d.text((44 * S, 118 * S), "Day trip", font=ImageFont.truetype(fb, 36 * S), fill=(255, 255, 255))
    d.text((46 * S, 178 * S), "From Tokyo, about 2 hours", font=ImageFont.truetype(fb, 22 * S), fill=(222, 234, 240))
    d.text((46 * S, 220 * S), "Toshogu, Shinkyo bridge", font=ImageFont.truetype(fr, 19 * S), fill=(204, 222, 232))

    def P(pts, c):
        d.polygon([(x * S, y * S) for x, y in pts], fill=c)
    P([(380, 230), (440, 150), (500, 190), (560, 120), (640, 180), (680, 160), (680, 260), (380, 260)], (52, 70, 96))   # mountains
    P([(551, 131), (560, 120), (575, 131), (567, 128), (559, 134)], (235, 240, 248))                                     # snow cap
    for x0, h in ((392, 96), (414, 120), (618, 110), (646, 128)):                                                         # cedars
        P([(x0, 262 - h), (x0 - 16, 262), (x0 + 16, 262)], (26, 58, 48))
        P([(x0, 262 - h), (x0 - 7, 262 - h + 26), (x0 + 7, 262 - h + 26)], (235, 240, 248, 200))
    d.rectangle((380 * S, 262 * S, 680 * S, 340 * S), fill=(35, 58, 92))                                                 # river
    for x, y, w in ((400, 300, 40), (600, 316, 50), (470, 326, 36)):
        d.line(((x * S, y * S), ((x + w) * S, y * S)), fill=(150, 180, 210, 120), width=2 * S)
    red, dark = (204, 52, 45), (120, 30, 28)
    for xp in (458, 602):                                                                                                 # stone piers
        d.rectangle(((xp - 9) * S, 236 * S, (xp + 9) * S, 300 * S), fill=(120, 118, 130))
    d.chord((440 * S, 214 * S, 620 * S, 290 * S), 180, 360, fill=red)                                                    # arch
    d.chord((452 * S, 228 * S, 608 * S, 296 * S), 180, 360, fill=(35, 58, 92))
    d.arc((440 * S, 204 * S, 620 * S, 280 * S), 180, 360, fill=red, width=5 * S)                                         # rail
    for xr in range(452, 612, 16):
        yt = 242 - 36 * (1 - ((xr - 530) / 90.0) ** 2)
        d.line(((xr * S, yt * S), (xr * S, (yt + 12) * S)), fill=dark, width=2 * S)
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-nikko-link): a line in the Tokyo Station guide's "Leaving Tokyo" list after Kamakura, a
#      sentence after the Kamakura sentence in the Shinjuku Station guide's day trips and a sentence after the Kusatsu
#      sentence in the Ueno Station guide. Checked before anything is written.
CALLOUT = ('<p class="ps-nikko-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
           'font-size:0.92rem;margin:20px 0;">%s</p>')
LINK_A = '<a href="/blog/nikko-day-trip?src=%s" style="color:#00C9A7;text-decoration:underline;">%s</a>'
_KAMA_LI = ('has the train times there and back, the Enoden and the Great Buddha.</li>')
_KAMA_SJ = ('has the times there and back, the Enoden and the Great Buddha&rsquo;s hours.</p>')
_KUSATSU = ('has the trains, the bus from Naganohara-Kusatsuguchi and the baths.</p>')
LINKS = [
    ("tokyo-station-guide.html", _KAMA_LI,
     _KAMA_LI + "\n" + '<li class="ps-nikko-link"><strong>To Nikko.</strong> The Tohoku Shinkansen to Utsunomiya, about 50 minutes, then the JR Nikko Line, about 45 minutes; both are covered by the JR Pass (Nikko City Tourism Association, JR East). Our '
     + LINK_A % ("tokyo_nikko", "Nikko day trip guide") + " has the times there and back, the Tobu trains from Asakusa and the shrines&rsquo; winter hours.</li>"),
    ("shinjuku-station-guide.html", _KAMA_SJ,
     _KAMA_SJ + "\n" + CALLOUT % ("Shrines in the mountains: the limited express Spacia Nikko leaves Shinjuku at 9:34 for Tobu-Nikko, about 2 hours, all seats reserved. Our "
     + LINK_A % ("sj_nikko", "Nikko day trip guide") + " has the times there and back, the passes and Toshogu&rsquo;s winter hours.")),
    ("ueno-station-guide.html", _KUSATSU,
     _KUSATSU + "\n" + CALLOUT % ("The Tohoku Shinkansen to Utsunomiya stops at Ueno; from Utsunomiya the JR Nikko Line runs to Nikko in about 45 minutes. Our "
     + LINK_A % ("ueno_nikko", "Nikko day trip guide") + " has the times, the loop bus and Toshogu&rsquo;s winter hours.")),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-nikko-link" in _txt:
        continue
    if _txt.count(_old) != 1:
        die("link anchor not found once in %s: %r" % (_f, _old[:60]))
    link_writes.append((_path, _f, _txt.replace(_old, _new, 1)))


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
    changed.append(_f + " (link to the Nikko article)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
