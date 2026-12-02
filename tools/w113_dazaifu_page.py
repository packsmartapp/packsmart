#!/usr/bin/env python3
"""
w113: new page /blog/dazaifu (1 Dec 2026). A day trip to Dazaifu from Fukuoka, for winter 2026/27: the Nishitetsu
train from Tenjin (the April 2026 fares, the change at Futsukaichi, the direct morning expresses and the Tabito
sightseeing train), the cashless Tabito liner bus from Hakata Bus Terminal, JR to Futsukaichi, the passes (which cover
the Tabito bus and which do not), the first and last trains and buses back; arriving at Nishitetsu Dazaifu Station
(the tourist information centre, lockers, bicycles, cash, the east gate without a card reader); Dazaifu Tenmangu (gate
times, free entry, the museums and the combination ticket, the main hall open for worship again since 19 September
2026, plum blossoms, events, the filming and drone rules); New Year 2026/27 at the shrine (the gates open day and night,
the road closures, come by train); the approach street; the Kyushu National Museum; Komyozenji (what is not
published); the other sights; help. An article without its own Pocket Guide (like Nagasaki, w101): it points to the
Hakata Station guide and its Pocket Guide. Built from the Hakuba generator (w112): same template, helpers, TOC tiles,
FAQ, related posts and the one Sources list; the tours box and its picks row as in w101 and w112. Official sources are
NAMED in plain text, never linked (D59).

Run from the repo root:  python3 tools/w113_dazaifu_page.py   (right after w112 in CLAUDE.md's order)
Then: w48 and w49 (Fukuoka ticked), w64, w88, w89, w65, w66, w69, w74, w73 (the hub card after the Fukuoka yatai card,
and a line in the New Year list), w75 (Packy, topic "fukuoka", starters "dazaifu"), w76, w77 (band, kind "beyond"),
w79, w87, w92, w97 and w72 (see CLAUDE.md for the order). A card on /blog (this script). Links in: the Hakata Station
guide (w98) and the Fukuoka yatai article (w103).

Facts: ONLY from docs/research/dazaifu-sources.md (read 1 Dec 2026 from Dazaifu Tenmangu, Nishitetsu, the Dazaifu
Tourism Association, Dazaifu City, the Kyushu National Museum, the JR Kyushu timetable site, Fukuoka City's official
guide and JNTO), the subway and Hakata Station from docs/research/fukuoka-sources.md, and 110, 119, the Japan Visitor
Hotline and the ATMs that take cards from abroad from docs/research/japan-basics-sources.md. The note's "Gaps /
blocked" section is obeyed: no ATM is claimed at the station (ask at the tourist information centre); no hours, fee or
photo rules for Komyozenji; no rule on eating while walking; no JR fare to Futsukaichi and no JR times back to Hakata;
no hours for the museum's escalator and Rainbow Tunnel; no extra New Year trains (none posted on 1 Dec 2026); the latest
Tenjin train that connects to the last Dazaifu train is not given; whether the Tabito liner is in the 27 Feb 2027 bus
fare rise is left open. Where sources conflict both are given or "about" is used (the journey time from Tenjin and
from Hakata, the walk between the two Futsukaichi stations). The shrine's own figures are used for visitors and the
collection; the 660-yen bicycle price (the older Tabito liner page still says 500 yen). Partner names and partner
prices never appear in our own words (D47); official fares, passes and admissions are given, as on the Nagasaki and
Beppu articles. The coffee shop on the approach is "a coffee shop designed by Kengo Kuma", not named.

Partner blocks (no Klook, no car rental, no luggage storage, no transfer, no Shinkansen box): a tours box with a search
for Dazaifu (placement gyg-dazaifu, cmp ps-dazaifu-gyg) and a row of two searches under it (placement
gyg-dazaifu-picks, cmp ps-dazaifu-1 and -2); the eSIM tiles copied from the Japan guide (placement airalo-dazaifu).
SafetyWing from w64.

Hero: a drawn scene of a shrine bridge over a pond with plum blossom (tools/hero_scene.py, kind "plum-shrine"). The
blog card image public/images/dazaifu-card-680.webp is drawn here with Pillow (title, a red arched bridge and a plum
branch); an existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/dazaifu.html from the site template plus new body content.
  2. Makes public/images/dazaifu-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Hakuba card.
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
SLUG = "dazaifu"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-01"
READ_MIN = 16   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_dazaifu"   # ?src= on our own links from this page

TITLE = "Dazaifu Day Trip from Fukuoka 2026/27: Trains, the Tabito Bus, Tenmangu and New Year | PackSmart Blog"
H1 = "Dazaifu Day Trip from Fukuoka 2026/27: Trains, the Tabito Bus, Tenmangu and New Year"
DESC = ("Dazaifu from Fukuoka: the train from Tenjin, the cashless Tabito bus from Hakata, last trains back, "
        "Dazaifu Tenmangu's hours and New Year 2026/27.")
KEYWORDS = ("Dazaifu, Dazaifu day trip, Fukuoka to Dazaifu, Hakata to Dazaifu, Dazaifu Tenmangu, Tabito bus, "
            "Nishitetsu Dazaifu, Kyushu National Museum, Dazaifu New Year, Dazaifu plum blossoms")
CARD_IMG = "dazaifu-card-680.webp"
CARD_TEXT = ("The train from Tenjin and the cashless Tabito bus from Hakata, last trains back, Dazaifu Tenmangu and its "
             "museums, and New Year 2026/27.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 1 December 2026; the URLs are in
#      docs/research/dazaifu-sources.md (and fukuoka-sources.md, japan-basics-sources.md).
CHECKED = "Checked 1 December 2026."
SRC = {
    "tenmangu": "Dazaifu Tenmangu: getting to the shrine, the FAQ (English and Japanese), first-time visitors, visiting, the grounds pages, events and its news posts (the main hall, the temporary hall, filming)",
    "tmnewyear": "Dazaifu Tenmangu: the New Year notices of 1 December 2026 (visiting hours, and the traffic restrictions with the Fukuoka Prefectural Chikushino Police Station maps)",
    "nntrain": "Nishitetsu: the train timetables for Fukuoka (Tenjin), Futsukaichi and Dazaifu stations (timetable of 14 March 2026), the April 2026 fare revision and touch payment",
    "tabito": "Nishitetsu: the Tabito sightseeing train (its page, timetable and December 2026 schedule)",
    "liner": "Nishitetsu: the Dazaifu liner bus Tabito (route, timetable, fares), the cashless bus trial and the 2027 bus fare notice",
    "passes": "Nishitetsu: the Dazaifu Sansaku Ticket, the Dazaifu-Yanagawa Sightseeing Ticket, the FUKUOKA 1DAY PASS and the Fukuoka City + Tabito liner 1-day ticket",
    "citypass": "Fukuoka City's official guide: the Fukuoka Tourist City Pass",
    "jrk": "JR Kyushu: the Hakata station timetable (December 2026)",
    "subway": "Fukuoka City Subway: routes, fares, the 1 Day Pass and touch payment",
    "assoc": "Dazaifu Tourism Association: the tourist information centre, access, the FAQ (English and Japanese), the sights pages and its news",
    "bike": "Nishitetsu: rental bicycles at Dazaifu Station and station facilities",
    "kyuhaku": "Kyushu National Museum: visiting information, the route from Dazaifu Station, questions and answers, and exhibitions",
    "city": "Dazaifu City: the Mahoroba community bus (timetable revised 1 April 2026) and the city site",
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



# ---------------------------------------------------------------- body content
def esc(s):
    return html.escape(s, quote=False)



FAQ = [
    ("How do I get from Hakata to Dazaifu?",
     "Dazaifu Tenmangu recommends the Tabito liner bus from Hakata Bus Terminal (1st floor, stop 11), next to Hakata Station: about 40 minutes "
     "(33 minutes on the non-stop runs), 800 yen, or 780 yen by IC card or contactless card. It is a cashless bus. Or take the subway to Tenjin "
     "and the Nishitetsu train, around 50 minutes including transfers in the shrine's words (the tourism association says about 45)."),
    ("How do I get from Tenjin to Dazaifu?",
     "Take the Nishitetsu train from Nishitetsu Fukuoka (Tenjin) Station and change at Nishitetsu Futsukaichi for the Dazaifu Line: around 30 "
     "minutes in the shrine's English words (about 35 on its Japanese page), 480 yen one way since the fare rise of 1 April 2026. Direct expresses "
     "with no change leave Tenjin at 9:18, 9:48, 10:18, 10:48, 11:18 and 11:48."),
    ("Does the Tabito bus take cash?",
     "In principle, no. Since 1 October 2025 the Tabito liner has been a fully cashless trial route: pay with an IC card (nimoca, SUGOCA, "
     "Hayakaken, Suica, ICOCA and others), a contactless credit card, a pass such as the Fukuoka City + Tabito 1-day ticket, or a ticket from the "
     "machines at Hakata Bus Terminal or Fukuoka Airport. Nishitetsu asks people with only cash to buy an IC card or ticket first; if that is "
     "impossible, tell the driver and pay in cash."),
    ("Is Dazaifu Tenmangu free, and when is it open?",
     "Entry is free. The gates open at 6:30 from the autumn equinox (6:00 from the spring equinox) and close at 18:30 from December to March, "
     "19:00 in April, May and September to November, and 19:30 from June to August. The Treasure Hall (500 yen) and the Kanko Historical Museum "
     "(200 yen) charge admission; last entry 16:00."),
    ("Is Dazaifu Tenmangu open on New Year's Eve?",
     "Yes. The gates open at 6:30 on 31 December 2026 and stay open day and night until 21:00 on 4 January 2027; from 5 January the hours are "
     "6:30 to 18:30. Roads around the shrine are closed or restricted, and the shrine and the police ask visitors to come by Nishitetsu or JR "
     "train: at peak times the drive from the Dazaifu expressway exit can take more than 2 hours."),
    ("What time is the last train from Dazaifu back to Fukuoka?",
     "The last trains from Futsukaichi towards Fukuoka (Tenjin) leave at 23:24 and 23:26, so leave Dazaifu by about 23:00 (the 23:05 reaches "
     "Futsukaichi at 23:12) and check the timetable for your day. The last Tabito liner bus back to Hakata leaves Dazaifu at 17:45 on weekdays "
     "and 18:40 at weekends and on holidays."),
    ("Does the Fukuoka Tourist City Pass cover the Tabito bus?",
     "No. Fukuoka City's guide says the \"Fukuoka City and Dazaifu\" version of the pass (2,800 yen) \"is not available for Dazaifu Liner Bus "
     "Tabito\". Nishitetsu's Fukuoka City + Tabito liner 1-day ticket (2,100 yen) does cover it, with the Fukuoka city buses."),
    ("Where can I leave luggage in Dazaifu?",
     "There is nowhere to store luggage at the shrine. Nishitetsu Dazaifu Station has coin lockers that take 100-yen coins, in several sizes, but "
     "they are limited in number and may be full. The luggage service at Dazaifu-kan is suspended until 22 December 2026."),
    ("Is there an ATM at Dazaifu Station?",
     "We could not confirm one: no official page names an ATM at the station. The shrine says there are ATMs at convenience stores and banks "
     "nearby; ask at the tourist information centre in the station, which also handles questions about changing money. Bring cash: the shrine's "
     "amulet counters take cash only."),
    ("When do the plum blossoms bloom in Dazaifu?",
     "The shrine says the plum trees usually begin to bloom in late January and continue into early March, best from February to early March, "
     "with about 6,000 trees of about 200 varieties. The Plum Blossom Ceremony is on 25 February."),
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
    "about": [{"@type": "Place", "name": "Dazaifu Tenmangu"}, {"@type": "Place", "name": "Dazaifu, Fukuoka"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Dazaifu", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: train, bus, shrine"),
    ("getting-there", "Getting there from Tenjin and Hakata"),
    ("passes", "Passes and tickets"),
    ("last-trains", "First and last trains and buses"),
    ("arriving", "Arriving: Dazaifu Station"),
    ("tenmangu", "Dazaifu Tenmangu"),
    ("new-year", "New Year 2026/27 at the shrine"),
    ("approach", "The approach street"),
    ("museum", "Kyushu National Museum"),
    ("komyozenji", "Komyozenji"),
    ("more-sights", "More of Dazaifu"),
    ("help", "Help and emergencies"),
    ("plan", "Plan the day"),
    ("save-offline", "The Hakata Pocket Guide"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "getting-there": "Getting there", "passes": "Passes", "last-trains": "Last trains",
    "arriving": "Arriving", "tenmangu": "Tenmangu", "new-year": "New Year", "approach": "Approach", "museum": "Museum",
    "komyozenji": "Komyozenji", "more-sights": "More sights", "help": "Help", "plan": "Plan", "save-offline": "Pocket Guide",
    "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Train, bus, shrine"),
    ("getting-there", "&#128643;", "Getting there", "Tenjin 30 min, Hakata 40"),
    ("last-trains", "&#128338;", "Last trains", "Leave by about 23:00"),
    ("arriving", "&#128188;", "Arriving", "Lockers, info, cash"),
    ("tenmangu", "&#9961;&#65039;", "Tenmangu", "Hours, museums, rules"),
    ("new-year", "&#127885;", "New Year", "Open day and night"),
    ("museum", "&#127963;&#65039;", "National Museum", "Hours, closed days"),
    ("help", "&#127973;", "Help", "110, 119, info desk"),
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



NY_CSS = """<style>
.ps-ny{background:#FFF7F0;border:2px solid #E94560;border-radius:16px;padding:20px 22px;margin:28px 0}
.ps-ny h2{margin-top:0!important}
.ps-ny .ps-ny-k{display:inline-block;font-size:.78rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#fff;background:#E94560;border-radius:20px;padding:3px 12px;margin:0 0 8px}
.ps-ny ul{margin:0 0 12px 1.2rem;padding:0}
.ps-ny li{margin:0 0 8px;line-height:1.6}
@media(max-width:600px){.ps-ny{padding:16px}}
</style>"""


QUICK = """<div class="ps-card" id="quick">
<h2>Quick answer: Dazaifu from Fukuoka</h2>
<ul>
<li><strong>From Tenjin:</strong> the Nishitetsu train, changing at Nishitetsu Futsukaichi, around <strong>30 minutes</strong>, <strong>480 yen</strong> one way (fares rose on 1 April 2026). Direct morning expresses need no change.</li>
<li><strong>From Hakata Station:</strong> the <strong>Tabito liner bus</strong> from Hakata Bus Terminal, 1st floor, <strong>stop 11</strong>: about 40 minutes, <strong>800 yen</strong> (780 yen by IC or contactless card). It is a <strong>cashless</strong> bus: bring an IC card or a contactless card.</li>
<li><strong>The shrine:</strong> Dazaifu Tenmangu is <strong>free</strong>, about 5 minutes&rsquo; walk from Dazaifu Station. From December to March the gates are open 6:30 to <strong>18:30</strong>.</li>
<li><strong>Going back:</strong> leave Dazaifu by about <strong>23:00</strong> to get back to Tenjin by train. Last bus to Hakata: <strong>17:45</strong> on weekdays, 18:40 at weekends.</li>
<li><strong>New Year:</strong> the gates stay open day and night from 6:30 on <strong>31 December</strong> to 21:00 on <strong>4 January</strong>. Roads are closed: come by train.</li>
<li><strong>Help:</strong> the tourist information centre inside Dazaifu Station has English-speaking staff, 9:00 to 17:00 every day. Emergencies: <strong>110</strong> police, <strong>119</strong> ambulance and fire.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From Dazaifu Tenmangu, Nishitetsu and the Dazaifu Tourism Association, checked 1 Dec 2026.</p>
</div>"""

INTRO_WHAT = """<p>In the shrine&rsquo;s own words: &ldquo;Enshrining Sugawara Michizane, or Tenjin, the deity of learning, culture, and the arts, Dazaifu Tenmangu welcomes more than 10 million visitors a year. It is one of Japan&rsquo;s most important Shinto shrines, the head of 12,000 Tenjin shrines nationwide.&rdquo; Its main sanctuary &ldquo;enshrines and is built over the burial site of Sugawara Michizane.&rdquo;</p>
<p>The town keeps two spellings: the Dazaifu Tourism Association writes &#22823;&#23472;&#24220; for the historic government office and its ruins, and &#22826;&#23472;&#24220; for the city and the shrine.</p>
""" + sources(["tenmangu", "assoc"])

GETTING = """<h2 id="getting-there">Getting there from Tenjin and Hakata</h2>
<p>There are two easy ways: the Nishitetsu train from Tenjin, or the Tabito liner bus from Hakata Bus Terminal, next to Hakata Station. Both end in front of Nishitetsu Dazaifu Station, a 5-minute walk from the shrine. There is no car park at the shrine: &ldquo;we recommend visiting by public transport.&rdquo;</p>
<h3>1. The Nishitetsu train from Tenjin</h3>
<ul>
<li><strong>Route:</strong> from Nishitetsu Fukuoka (Tenjin) Station, &ldquo;Ride the Nishitetsu-Tenjin-Omuta Line bound for Omuta or Nishitetsu-Ogori and change at Nishitetsu-Futsukaichi Station to the Nishitetsu-Dazaifu Line for Dazaifu Station. The total trip takes around 30 minutes.&rdquo; The shrine&rsquo;s Japanese page says about 35 minutes; Futsukaichi to Dazaifu is about 6.</li>
<li><strong>Direct trains, no change:</strong> expresses to Dazaifu leave Tenjin at <strong>9:18, 9:48, 10:18, 10:48, 11:18 and 11:48</strong>, on weekdays, weekends and holidays alike. The 9:18 reaches Dazaifu at 9:47 (29 minutes). Every other train needs the change at Futsukaichi.</li>
<li><strong>Fares</strong> (adult, one way): Tenjin to Dazaifu <strong>480 yen</strong>; Tenjin to Futsukaichi 420 yen; Futsukaichi to Dazaifu 180 yen. Nishitetsu raised its fares on 1 April 2026, its first general rise since 1997, so older figures you find are out of date.</li>
<li><strong>Paying:</strong> tap a contactless Visa, JCB, American Express, Diners Club, Discover, UnionPay or Mastercard card, phone or watch at the gate when you go in and when you come out, at every Nishitetsu station. One adult fare per card, and no breaking the journey. IC cards work too.</li>
<li><strong>At Dazaifu, use the central gate</strong> if you pay by card: the station&rsquo;s east gate has no touch-payment reader.</li>
</ul>
""" + sources(["tenmangu", "nntrain"]) + """
<h3>The Tabito sightseeing train</h3>
<ul>
<li>Nishitetsu&rsquo;s sightseeing train &ldquo;Tabito&rdquo;: &ldquo;No reservation and no extra charge&rdquo;. Inside, &ldquo;an interior design that incorporates five good-luck patterns&rdquo;, and free &ldquo;Good-luck cards&rdquo; on board.</li>
<li>It runs as the <strong>9:48 and 11:48</strong> direct expresses from Tenjin (Dazaifu 10:17 and 12:17), then shuttles between Futsukaichi and Dazaifu through the afternoon. Going back towards Tenjin, change at Futsukaichi.</li>
<li><strong>December 2026:</strong> not running on 8, 18 and 28 December (&ldquo;other trains run instead&rdquo;); on 29, 30 and 31 December it runs to the weekend and holiday timetable. Nishitetsu updates the schedule around the 20th of the month before.</li>
</ul>
""" + sources(["tabito"]) + """
<h3>2. From Hakata Station: the subway and the train</h3>
<ul>
<li>The shrine: &ldquo;Take the Kuko subway line to Tenjin, then walk to Nishitetsu Fukuoka (Tenjin) Station&rdquo;, &ldquo;around 50 minutes, including transfers&rdquo;. The tourism association says about 45 minutes.</li>
<li>The subway takes contactless cards too, capped at 640 yen a day on the same card and device; the subway&rsquo;s own 1 Day Pass is 640 yen. Our <a href="/blog/hakata-station-guide?src=__SRCQ__">Hakata Station guide</a> has the subway, the gates and the lockers.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["tenmangu", "assoc", "subway"]) + """
<h3>3. The Tabito liner bus from Hakata Bus Terminal</h3>
<p>The shrine&rsquo;s advice: &ldquo;From the area around Hakata Station, the direct bus service departing from Hakata Bus Terminal is most convenient.&rdquo;</p>
<ul>
<li><strong>Where:</strong> Hakata Bus Terminal, <strong>1st floor, stop 11</strong>. Buses from Dazaifu set you down at the 2nd-floor drop-off. The route: Hakata Bus Terminal, Fukuoka Airport international terminal (not a stop to get off at from Hakata), Dazaifu Seicho ruins (Sakamoto Hachimangu entrance), Dazaifu City Hall, Dazaifu.</li>
<li><strong>No booking:</strong> &ldquo;No reservation needed. If the bus is full you may not be able to board.&rdquo;</li>
<li><strong>Journey:</strong> about 40 minutes (42 at weekends); the 8:00 and every bus from 14:00 run <strong>non-stop</strong>, about 33 minutes. &ldquo;Delays depend on the roads.&rdquo;</li>
<li><strong>From Hakata</strong> (December 2026 timetable): weekdays 8:00, 8:30, 9:00, 9:15, 9:25, 9:45, then every 15 minutes to 11:45, every 20 minutes to 14:40, then 15:00, 15:20, 15:40, 16:10 and the last at <strong>16:40</strong>. Weekends and holidays 8:00 to <strong>17:10</strong>, every 12 to 20 minutes. 28 buses on weekdays, 36 at weekends.</li>
<li><strong>Back from Dazaifu:</strong> weekdays 9:00 to <strong>17:45</strong> (at Hakata 18:18); weekends and holidays 9:15 to <strong>18:40</strong> (at Hakata 19:13).</li>
<li><strong>Fare:</strong> Hakata Bus Terminal to Dazaifu <strong>800 yen</strong>, or 780 yen by IC card or contactless card. Suica, nimoca and the other nationwide IC cards work, and credit cards by touch only.</li>
</ul>
<div class="ps-warn"><strong class="h">A cashless bus</strong>
<p>Since 1 October 2025 the Tabito liner has been a &ldquo;fully cashless bus&rdquo; trial route. Accepted: IC cards (nimoca, SUGOCA, Hayakaken, Suica, ICOCA and others), touch payment (Visa, JCB, Mastercard, American Express and others), passes such as the Fukuoka City + Tabito 1-day ticket and the SUNQ Pass, and tickets from the machines at Hakata Bus Terminal and Fukuoka Airport.</p>
<p>If you only have cash, Nishitetsu asks you to buy an IC card or a ticket first; &ldquo;if unavoidable, tell the driver and pay in cash.&rdquo; nimoca cards are sold at Hakata Bus Terminal and the airport bus terminals.</p></div>
<ul>
<li><strong>Fares from 27 February 2027:</strong> Nishitetsu has applied to raise its Fukuoka-area ordinary bus fares by 30 yen, with a 30-yen discount for cashless payment. The notice does not say whether the Tabito liner is included: check the fare on the day.</li>
<li><strong>From Fukuoka Airport:</strong> the same bus from the international terminal, about 25 minutes, 700 yen (680 yen by card). There is no Tabito liner between the airport and Hakata Bus Terminal.</li>
</ul>
""" + sources(["liner", "tenmangu"]) + """
<h3>4. By JR to Futsukaichi</h3>
<ul>
<li>JR Kagoshima Line trains from Hakata stop at <strong>JR Futsukaichi</strong>: 120 a day heading south, from 5:13 to 23:46. Local trains take about 21 to 29 minutes, rapid trains about 15 to 19; some limited expresses stop too (they need a limited express ticket). We could not read the JR fare: check it at the station.</li>
<li>The shrine&rsquo;s warning: &ldquo;there are two stations in Futsukaichi, so be careful not to confuse Nishitetsu-Futsukaichi Station with JR Futsukaichi Station. The two stations are not adjacent, but can be reached on foot from one another in under 15 minutes.&rdquo; Its Japanese page says about a 10-minute walk, then the Nishitetsu Dazaifu Line, about 20 minutes in all; a bus or taxi takes about 15 minutes.</li>
</ul>
""" + sources(["jrk", "tenmangu", "assoc"])

PASSES = """<h2 id="passes">Passes and tickets</h2>
<p>Two singles on the train from Tenjin come to 960 yen. The tourism association: the special tickets are &ldquo;not sold in Dazaifu City; buy them at transport counters in Fukuoka city before you come&rdquo;.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Ticket</th><th>What it covers</th><th>Adult / child</th><th>Good to know</th></tr></thead>
<tbody>
<tr><td><strong>Dazaifu Sansaku Ticket</strong></td><td>Return train Tenjin &ndash; Dazaifu, plus one umegae mochi voucher at 16 shops on the approach</td><td>1,040 / 600 yen paper; 1,000 / 580 yen digital</td><td>Paper sold at Fukuoka (Tenjin) only; digital in Nishitetsu&rsquo;s &ldquo;my route&rdquo; app. Valid 2 days.</td></tr>
<tr><td><strong>Fukuoka City + Tabito liner 1-day ticket</strong></td><td>Fukuoka city buses and the Tabito liner bus</td><td>2,100 / 1,050 yen</td><td>Scratch card, not sold on buses; at Hakata Bus Terminal, the Tenjin and airport bus terminals and others. 100 yen off a rental bicycle at Dazaifu.</td></tr>
<tr><td><strong>Fukuoka Tourist City Pass</strong>, Fukuoka City and Dazaifu</td><td>One day of buses, trains, subways and ferries</td><td>2,800 / 1,400 yen</td><td><strong>&ldquo;Not available for Dazaifu Liner Bus Tabito.&rdquo;</strong> For overseas visitors on a short-stay visa only; show your passport.</td></tr>
<tr><td><strong>Dazaifu-Yanagawa Sightseeing Ticket</strong></td><td>Train Tenjin &ndash; Dazaifu &ndash; Yanagawa and back, plus a Yanagawa river punt</td><td>3,620 / 1,810 yen digital; 3,730 / 1,870 yen paper</td><td>Valid 2 days. Show it at the staffed gate. Punt last reception 15:00.</td></tr>
<tr><td><strong>FUKUOKA 1DAY PASS</strong></td><td>Nishitetsu trains (Tenjin &ndash; Yanagawa, the Dazaifu and Amagi lines) and Nishitetsu local buses</td><td>2,980 / 1,490 yen</td><td>Scratch card; staffed gate only.</td></tr>
</tbody></table></div>
<ul>
<li>The Sansaku, City Pass and Yanagawa tickets also give group fares at the shrine&rsquo;s museums (and some at the Kanzeonji treasure house).</li>
<li>The digital Yanagawa ticket is sold through a browser service with &ldquo;no restriction on country of registration&rdquo;; the &ldquo;my route&rdquo; app registers numbers from Japan, Korea, Thailand and Taiwan only.</li>
</ul>
""" + sources(["passes", "citypass", "assoc"])

LAST = """<h2 id="last-trains">First and last trains and buses</h2>
<table class="ps-tt checklist-table">
<thead><tr><th>Going back</th><th>Last</th></tr></thead>
<tbody>
<tr><td>Train, Dazaifu to Futsukaichi</td><td>23:53</td></tr>
<tr><td>Train, Futsukaichi to Tenjin</td><td>23:24 (express), 23:26</td></tr>
<tr><td>Tabito liner, Dazaifu to Hakata (weekdays)</td><td>17:45</td></tr>
<tr><td>Tabito liner, Dazaifu to Hakata (weekends, holidays)</td><td>18:40</td></tr>
</tbody></table>
<ul>
<li><strong>Back to Tenjin by train:</strong> the 23:05 from Dazaifu reaches Futsukaichi at 23:12, in time for the last trains to Tenjin; the next, 23:21, arrives too late. So <strong>leave Dazaifu by about 23:00</strong>, and check the timetable for your day.</li>
<li><strong>First trains:</strong> from Dazaifu at 5:26 every day; weekdays a train every 10 to 18 minutes or so.</li>
<li><strong>Late into Dazaifu:</strong> the last train to Dazaifu leaves Futsukaichi at 23:40. The 23:30 express from Tenjin reaches Futsukaichi at 23:46, too late for it.</li>
<li><strong>Back to Hakata by JR:</strong> we could not count the trains from JR Futsukaichi to Hakata; check at the station.</li>
</ul>
""" + sources(["nntrain", "liner", "jrk"])

ARRIVING = """<h2 id="arriving">Arriving: Nishitetsu Dazaifu Station</h2>
<ul>
<li><strong>Dazaifu City Tourist Information Center</strong>, inside the station: &ldquo;designated by JNTO as a Visit Japan category 1 information centre for foreign visitors; English-speaking staff are always on duty.&rdquo; Open <strong>9:00 to 17:00, every day</strong>, <a href="tel:+81929251880">092-925-1880</a>. Free wheelchair loan; pushchairs 100 yen an hour (9:00 to 16:30).</li>
<li><strong>Coin lockers:</strong> &ldquo;There is nowhere to store luggage at Dazaifu Tenmangu, but there are coin-operated lockers at Dazaifu Station. They take 100 yen coins and vary in size.&rdquo; The tourism association: &ldquo;limited in number, so they may be full&rdquo;.</li>
<li><strong>Luggage storage at Dazaifu-kan</strong> (800 yen an item, cash, 10:30 to 17:00, closed Wednesdays) is <strong>suspended until 22 December 2026</strong> while the building is closed for work.</li>
<li><strong>Toilets:</strong> accessible toilets and a nursing room inside the station&rsquo;s ticket gates.</li>
<li><strong>Cash:</strong> no official page names an ATM at the station. The shrine says &ldquo;there are ATMs at convenience stores and banks nearby&rdquo;; ask at the tourist information centre, which the shrine also names for questions about changing money. JNTO: Japan Post Bank and Seven Bank ATMs take cards from abroad. The shrine&rsquo;s museum and its information centre take credit cards, but &ldquo;at amulet counters and other locations, only cash is accepted.&rdquo;</li>
<li><strong>Paying by card on the train?</strong> Go through the <strong>central gate</strong>: the east gate has no touch-payment reader.</li>
<li><strong>Rental bicycles</strong> at the station: 660 yen a day, electric 1,100 yen (insurance included), 9:00 to 20:00, return at Dazaifu or Tofuro-mae; <a href="tel:+818070170067">080-7017-0067</a>. Suspended in the busy year-end and New Year period. (An older Nishitetsu bus page still says 500 yen.)</li>
<li><strong>Free Wi-Fi</strong> at the shrine: &ldquo;Connect to the Dazaifu City Wi-Fi network and register with your email address.&rdquo;</li>
</ul>
""" + sources(["assoc", "tenmangu", "bike", "nntrain", "basics"])

TENMANGU = """<h2 id="tenmangu">Dazaifu Tenmangu</h2>
<p>&ldquo;The shrine grounds are an easy 5-minute walk from Dazaifu Station.&rdquo; Entry is free: &ldquo;You can visit the main sanctuary and stroll the grounds free of charge.&rdquo;</p>
<table class="ps-tt checklist-table">
<thead><tr><th>Gates</th><th>Open</th><th>Close</th></tr></thead>
<tbody>
<tr><td>December to March</td><td>6:30 (6:00 from the spring equinox)</td><td>18:30</td></tr>
<tr><td>April and May</td><td>6:00</td><td>19:00</td></tr>
<tr><td>June to August</td><td>6:00</td><td>19:30</td></tr>
<tr><td>September to November</td><td>6:00 (6:30 from the autumn equinox)</td><td>19:00</td></tr>
</tbody></table>
<ul>
<li>The gates open at 6:00 from the spring equinox and at 6:30 from the autumn equinox. Morning prayers &ldquo;every morning from 8:30, anyone may attend&rdquo;.</li>
<li><strong>The main hall is open for worship again.</strong> The main hall (honden), built in 1591 and an Important Cultural Property, has had its &ldquo;first major restoration in 124 years&rdquo;, for the 1,125th anniversary grand festival in 2027 (held every 25 years). On 19 September 2026 the shrine announced: &ldquo;From today, worship in front of the main hall has resumed after about three and a half years.&rdquo; The temporary hall by the architect Sou Fujimoto, with trees on its roof, is now being dismantled; its trees are to be replanted in the shrine forest.</li>
<li><strong>The Tobiume</strong>, the sacred plum tree, stands to the right of the main hall. <strong>Tenkai Inari</strong> is &ldquo;located behind the main sanctuary. It takes about 10 minutes on foot.&rdquo;</li>
<li><strong>Prayer ceremonies</strong>: in the Seishinkan Gishikiden, 9:00 to 16:30; no booking for individuals.</li>
<li><strong>Help in the grounds:</strong> the shrine&rsquo;s information centre, &ldquo;at the right, at the end of the approach&rdquo;, 9:00 to 17:00, with maps, wheelchair loan and &ldquo;free guides by volunteers who completed a one-year training&rdquo;; &ldquo;English is also supported&rdquo;. Five toilets in the grounds, all wheelchair accessible.</li>
</ul>
<h3>The shrine&rsquo;s museums</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Museum</th><th>Hours</th><th>Closed</th><th>Adults</th></tr></thead>
<tbody>
<tr><td><strong>Treasure Hall</strong> (the Dazaifu Tenmangu Museum)</td><td>9:00 to 16:30, entry by 16:00</td><td>Mondays (open on holidays)</td><td>500 yen (high school and university 200, younger 100)</td></tr>
<tr><td><strong>Kanko Historical Museum</strong></td><td>9:00 to 16:30, entry by 16:00</td><td>Tuesdays and Wednesdays</td><td>200 yen (high school and university 150, younger 100)</td></tr>
</tbody></table></div>
<ul>
<li>The Treasure Hall holds about 10,000 cultural properties, including Michizane&rsquo;s sword and the national treasure &ldquo;Kan&rsquo;en&rdquo;; bird-and-flower paintings are on show until 13 December 2026. The Kanko Historical Museum tells Michizane&rsquo;s life in costumed Hakata-doll dioramas.</li>
<li><strong>Combination ticket, 1,000 yen:</strong> the Treasure Hall, the Kanko Historical Museum and the Kyushu National Museum&rsquo;s collection gallery (&ldquo;normally 500 yen, 200 yen, and 700 yen&rdquo;), sold at all three.</li>
</ul>
<h3>Manners, photos and drones</h3>
<ul>
<li>&ldquo;Dazaifu Tenmangu is a place of worship.&rdquo; Purify at the font, then &ldquo;Bow twice and then clap twice. Silently offer your prayer and, when ready, give a final bow.&rdquo; The centre of the approach is the path of the deity: walk to the side.</li>
<li>Pets may not enter the romon gate and cloister area (guide, hearing and service dogs may). Smoking only at the smoking areas near the escalator entrance to the Kyushu National Museum and at the rest house.</li>
<li><strong>Photos:</strong> personal snapshots are fine, but inside the romon gate keep to the dignity of the place and do not bother others. Not allowed: photography inside the main hall, long shoots in one place with tripods, <strong>drones</strong>, <strong>live streaming</strong> or similar video filming, and commercial filming (including monetised posting).</li>
</ul>
<h3>Plum blossoms and the year&rsquo;s events</h3>
<ul>
<li><strong>Plum blossoms:</strong> &ldquo;The plum trees usually begin to bloom in late January and continue through into early March, but each year is slightly different&rdquo;; best from February to early March, with about 6,000 white and red plum trees of about 200 varieties. Cherry blossoms late March to mid April; irises late May to early June; the chrysanthemum show about 1 to 20 November.</li>
<li><strong>7 January:</strong> Usokae, from 18:00 at Tenjin Hiroba (wooden bullfinches 2,000 yen from about 16:00, &ldquo;limited to 1,000 participants, first come&rdquo;), and the Onisube fire festival from about 19:00, with viewing restrictions near the fire.</li>
<li><strong>3 February</strong> Setsubun; <strong>25 February</strong> the Plum Blossom Ceremony; the <strong>first Sunday in March</strong> the poetry ceremony (Kyokusui no En); <strong>30 June and 31 December</strong> the Great Purification; <strong>24 and 25 July</strong> the summer festival; <strong>21 to 25 September</strong> Jinkoshiki, &ldquo;Dazaifu Tenmangu&rsquo;s most important annual event dating to 1101&rdquo;; October, special prayers for exams.</li>
</ul>
""" + sources(["tenmangu", "kyuhaku", "assoc"])

NEWYEAR = """<div class="ps-ny" id="new-year">
<span class="ps-ny-k">&#27491;&#26376; &middot; New Year</span>
<h2>New Year 2026/27 at Dazaifu Tenmangu</h2>
<p>The first shrine visit of the year is called hatsumode. The shrine published its New Year notices for 2026/27 on 1 December 2026.</p>
<ul>
<li><strong>Open day and night:</strong> &ldquo;From 6:30 on 31 December to 21:00 on 4 January the gates stay open day and night.&rdquo; 31 December opens 6:30; 1 to 3 January open 24 hours; 4 January closes 21:00; from 5 January, 6:30 to 18:30. Amulets, prayers and goshuin are offered while the gates are open.</li>
<li><strong>Come by train:</strong> &ldquo;Roads will be congested, so please use Nishitetsu trains and JR as far as possible.&rdquo; Traffic restrictions (with the Chikushino Police Station): 31 December 23:00 to 1 January 18:00, and 2 and 3 January 9:00 to 18:00; the pedestrian-only roads close to cars from 22:00 on 31 December. &ldquo;At peak times, Dazaifu IC to the shrine can take more than 2 hours.&rdquo;</li>
<li><strong>Walking:</strong> one-way walking routes are marked around the shrine: &ldquo;please follow the one-way flow&rdquo; and &ldquo;be considerate of those around you while queuing&rdquo;.</li>
<li><strong>Not allowed:</strong> &ldquo;live streaming or similar video filming without permission, and flying drones&rdquo;; pets inside the romon gate and cloister (assistance dogs may enter); smoking outside the smoking areas.</li>
<li><strong>Trains:</strong> no extra New Year trains or Tabito liner changes were posted by Nishitetsu on 1 December 2026: check again in late December. The Tabito sightseeing train runs the weekend timetable on 29 to 31 December.</li>
<li><strong>Kamado Shrine:</strong> the community bus Mahoroba does not run at all on 1, 2 and 3 January. A free bus runs between the Tenkai Inari-shita car park and the Kamado Shrine car park from the night of 31 December to 3 January, but &ldquo;may not run depending on conditions&rdquo;.</li>
<li><strong>Light-up:</strong> &ldquo;Light-up in Reiwa no Miyako Dazaifu&rdquo; at Kanzeonji and Kaidan-in, 31 December 17:00 to 3:00 (Kaidan-in to 1:00); Dazaifu City&rsquo;s tourism section, <a href="tel:+81929212121">092-921-2121</a>.</li>
<li><strong>Closed days:</strong> the Kyushu National Museum is closed <strong>24 to 31 December</strong>, then open from 1 January (9:30 to 17:00; to 19:00 on 2 and 9 January; closed 4 January). The Dazaifu Exhibition Hall is closed 28 December to 4 January. Rental bicycles pause over the year-end and New Year.</li>
<li><strong>After New Year:</strong> the shrine&rsquo;s FAQ says companies&rsquo; first-workday prayers make 4, 5 and 6 January busy, mostly in the mornings. Usokae and Onisube are on 7 January.</li>
</ul>
<p style="margin:0;">Our <a href="/japan?src=__SRCQ__#newyear">Japan hub</a> has what closes across Japan over New Year: banks, ATMs, the Shinkansen and museums.</p>
</div>
""".replace("__SRCQ__", SRCQ) + sources(["tmnewyear", "tenmangu", "tabito", "city", "kyuhaku", "assoc"])

APPROACH = """<h2 id="approach">The approach street</h2>
<ul>
<li>The shrine: &ldquo;The approach to Dazaifu Tenmangu is along the pedestrian street that leads east from Dazaifu Station. Shops and eateries line the approach, and many of them sell umegaemochi, a traditional sweet with close ties to Dazaifu Tenmangu. After walking a couple of hundred meters and passing under the first few torii gates, you enter the shrine grounds.&rdquo; The museum&rsquo;s route guide counts about 300 metres and three torii.</li>
<li><strong>Umegae mochi</strong>, in the shrine&rsquo;s words: &ldquo;Umegaemochi rice cakes are toasted on a metal plate for a crispy outside and are stuffed with warm, sweet, azuki bean paste. The umegaemochi are stamped with the distinctive plum blossom crest that is the symbol of Dazaifu Tenmangu.&rdquo; They commemorate &ldquo;the kindness shown Sugawara Michizane by an elderly local woman during his exile from Kyoto&rdquo;.</li>
<li><strong>Shop hours:</strong> &ldquo;Most of the stores and cafes keep similar hours to the shrine, closing around dusk&rdquo;; the shrine&rsquo;s Japanese FAQ says most shops usually close around 17:00.</li>
<li>The shrine also points to a coffee shop on the approach designed by the architect Kengo Kuma.</li>
<li><strong>Eating while walking:</strong> we found no official rule for the approach. Ask at the shop, and follow any signs.</li>
</ul>
""" + sources(["tenmangu", "kyuhaku"])

MUSEUM = """<h2 id="museum">Kyushu National Museum</h2>
<ul>
<li><strong>Hours:</strong> 9:30 to 17:00, last entry 16:30; during special exhibitions, Saturdays to 19:00 (last entry 18:30). &ldquo;The museum is closed on Mondays. If a public holiday or substitute holiday falls on a Monday, the Museum will be open that day and closed on the following working day.&rdquo;</li>
<li><strong>Year-end:</strong> closed from Thursday 24 December to Thursday 31 December 2026 (see New Year above).</li>
<li><strong>Admission</strong>, the collection gallery (4th floor): adults <strong>700 yen</strong>, university students 350 yen; under 18 and over 70 free. Special exhibition tickets include the collection. Now on: &ldquo;Himiko and Her Mirrors&rdquo;, 31 October 2026 to 11 January 2027, adults 2,000 yen. The 1,000-yen combination ticket with the shrine&rsquo;s two museums is sold at the 1st-floor counter.</li>
<li><strong>From the shrine:</strong> after the third bridge, &ldquo;turn right before the torii gate&rdquo;, pass the Treasure Hall and find the access tunnel: &ldquo;make use of the escalators or stairs&rdquo;; the &ldquo;Rainbow tunnel&rdquo; has two travelators, and a platform lift serves wheelchairs and pushchairs. About 5 minutes from the main sanctuary, about 10 from the station. We could not find the tunnel&rsquo;s own hours.</li>
<li><strong>Photos and food:</strong> photos are allowed in the collection gallery (4th floor) and in Ajippa (1st floor); special exhibitions vary. &ldquo;No eating is allowed within the museum.&rdquo;</li>
<li><a href="tel:+81929182807">092-918-2807</a> (&ldquo;only in Japanese&rdquo;).</li>
</ul>
""" + sources(["kyuhaku"])

KOMYO = """<h2 id="komyozenji">Komyozenji</h2>
<p>For Komyozenji temple we found only one official mention: the Kyushu National Museum names a &ldquo;K&#333;my&#333;zenji Temple path to the west of the museum (Kokuhaku Road)&rdquo;, with a staffed platform lift. No official page we could read gives the temple&rsquo;s opening hours, fee or photo rules, so we give none: ask at the tourist information centre in Dazaifu Station (<a href="tel:+81929251880">092-925-1880</a>) or check at the gate on the day.</p>
""" + sources(["kyuhaku", "assoc"])

MORE = """<h2 id="more-sights">More of Dazaifu</h2>
<ul>
<li><strong>Dazaifu Government Office ruins</strong> (&#22823;&#23472;&#24220;&#25919;&#24193;&#36321;): the office that &ldquo;governed Kyushu through the Nara and Heian periods, Japan&rsquo;s western defence and window for dealings with other countries&rdquo;, now a park and a Special Historic Site. The Dazaifu Exhibition Hall: 9:00 to 16:30, closed Mondays (the next weekday if Monday is a holiday) and 28 December to 4 January; adults 400 yen, high school and university 200, younger free. About 5 minutes from Dazaifu Station on the Tabito liner (stop &ldquo;Dazaifu Seicho ruins&rdquo;), about 30 minutes on foot, or 15 minutes&rsquo; walk from Nishitetsu Tofuro-mae.</li>
<li><strong>Kanzeonji</strong> treasure house: 16 Buddhist statues, all Important Cultural Properties. Monday to Thursday 9:00 to 16:30 (entry by 16:00), Friday to Sunday 9:00 to 17:00 (entry by 16:30); adults 600 yen, high school and university 400, primary and junior high 150. About 20 minutes&rsquo; walk from Dazaifu Station.</li>
<li><strong>Kamado Shrine</strong>, &ldquo;loved as a deity of matchmaking&rdquo;, at the foot of Mt Homan (829 m): about 40 minutes on foot from Dazaifu Station, or the Mahoroba community bus to &ldquo;Uchiyama (Kamado Shrine)&rdquo;, 8 minutes. The bus is 100 yen any distance (cash or nimoca and other IC cards; a 1-day ticket is 300 yen), from the station 7:22 to 18:48, roughly every 30 minutes with some longer gaps; the last bus back leaves the shrine at 18:30. A taxi from the station is &ldquo;around 1,000 yen&rdquo;, in the shrine&rsquo;s words. The autumn leaves light-up runs until 6 December 2026. We could not read Kamado Shrine&rsquo;s own hours.</li>
</ul>
""" + sources(["assoc", "city", "tenmangu"])

HELP = """<h2 id="help">Help and emergencies</h2>
<ul>
<li><strong>Emergency:</strong> <a href="tel:110">110</a> for the police, <a href="tel:119">119</a> for fire and ambulance. The <strong>Japan Visitor Hotline</strong>, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day, 365 days a year, in English, Chinese and Korean.</li>
<li><strong>Dazaifu City Tourist Information Center</strong>, in the station, English-speaking staff, 9:00 to 17:00 every day: <a href="tel:+81929251880">092-925-1880</a>.</li>
<li><strong>Dazaifu Tenmangu:</strong> <a href="tel:+81929228225">092-922-8225</a>. <strong>Dazaifu City Hall:</strong> <a href="tel:+81929212121">092-921-2121</a>.</li>
<li><strong>Trains and buses:</strong> the Nishitetsu Customer Center, <a href="tel:+815036162150">050-3616-2150</a> (if you cannot dial it, <a href="tel:0570001010">0570-00-1010</a>).</li>
<li><strong>Languages:</strong> the shrine&rsquo;s website is in English, Korean, Chinese, French and Thai; the city&rsquo;s site offers machine translation.</li>
</ul>
""" + sources(["basics", "assoc", "tenmangu", "city", "tabito"])

PLAN = """<h2 id="plan">Plan the day</h2>
<p>Most days in Dazaifu start and end at Hakata or Tenjin. Our <a href="/blog/hakata-station-guide?src=__SRCQ__">Hakata Station guide</a> has the two gates, the subway, the lockers and the bus terminal, and the <a href="/hakata-pocket?src=__SRCQ__">Hakata Pocket Guide</a> has the same on your phone, offline. Back in town for the evening? Our <a href="/blog/fukuoka-yatai?src=__SRCQ__">Fukuoka yatai guide</a> has the food stalls: where they are, when they open and how to order. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with Fukuoka nights and your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Hakata Pocket Guide: no app, works offline</h3>
<p>Your day starts and ends at Hakata: its two gates, the subway to Tenjin and the airport, the lockers and the yatai rules, on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/hakata-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Hakata Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 1 December 2026 against Dazaifu Tenmangu (including its New Year notices of that day), Nishitetsu, the Dazaifu Tourism Association, Dazaifu City, the Kyushu National Museum, the JR Kyushu timetable site, Fukuoka City&rsquo;s official guide, the Fukuoka City Subway and JNTO. Train and bus times come from the timetables valid on that day. Where the official sources differ (the journey time from Tenjin and from Hakata, the walk between the two Futsukaichi stations, the bicycle price) we give both or say &ldquo;about&rdquo;. Where an official page did not tell us something (an ATM at the station, Komyozenji&rsquo;s hours and fee, a rule on eating while walking, the JR fare, extra New Year trains, whether the Tabito liner&rsquo;s fare changes in February 2027) we say so instead of guessing. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>1 Dec 2026:</strong> first version: the train from Tenjin, the Tabito bus from Hakata, JR, the passes, first and last trains, Dazaifu Station, Dazaifu Tenmangu, New Year 2026/27, the approach, the Kyushu National Museum, Komyozenji, more sights and help.</li>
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
    + _card("Fukuoka Yatai 2026", "The food stalls: where they are, when they open, what to order and how to sit, order and pay.", "/blog/fukuoka-yatai", "Food Guide")
    + _card("Nagasaki Day Trip from Fukuoka 2026", "The train from Hakata, the tram, the Peace Park, Glover Garden and Gunkanjima in one day.", "/blog/nagasaki-day-trip", "Destination Guide")
    + '    </div>\n</div>')

# ---- tours box: a search for Dazaifu (partner D7IXONS, its own cmp so clicks can be told apart), as in w101 and w112.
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

GYG_Q = "dazaifu"
GYG_CMP = "ps-dazaifu-gyg"
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-dazaifu").replace("__HEAD__", "Tours and day trips to Dazaifu")
           .replace("__BLURB__", "Guided day trips and tours to Dazaifu from Fukuoka, as listed by our partner. Check what is included, the meeting point and the pick-up before you book.")
           .replace("__MORE__", "See more tours to Dazaifu")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", "Dazaifu").replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w101's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-dazaifu-picks"
GYG_PICKS = [("Dazaifu day trips from Fukuoka", "dazaifu day trip from fukuoka"),
             ("Dazaifu and Yanagawa tours", "dazaifu yanagawa tour")]
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">Popular from Fukuoka</strong> (partner link): %s</p>') % (
    GYG_PICKS_PID, " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-dazaifu-%d" % (quote(q), GYG_PARTNER, n)), lab)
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
    NY_CSS,
    '<p>Dazaifu, home of Dazaifu Tenmangu, is a day trip from Fukuoka: about 30 minutes by train from Tenjin, or 40 by bus from Hakata Station. '
    'This guide puts the official answers in one place: the trains and the cashless bus, the passes, the last trains back, Dazaifu Station, the shrine and its museums, '
    'the Kyushu National Museum and where to get help, with a clear note where we could not confirm something. Going over New Year? '
    '<a href="#new-year">Jump to New Year 2026/27</a>: the shrine stays open day and night.</p>',
    INTRO_WHAT,
    toc_html,
    QUICK,
    GETTING,
    PASSES,
    LAST,
    ARRIVING,
    TENMANGU,
    NEWYEAR,
    APPROACH,
    GYG_BOX,
    GYG_PICKS_ROW,
    MUSEUM,
    KOMYO,
    MORE,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Planning more of Kyushu?</strong> Our <a href="/blog/nagasaki-day-trip">Nagasaki day trip guide</a> and <a href="/blog/beppu-hells">Beppu Hells guide</a> '
    'are both about two hours from Hakata by train.\n</div>',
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
    __import__("hero_scene").scene("plum-shrine"),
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
for _bad in ("Hakuba", "Nagano", "Alpico", "Shirakawa", "Takayama", "Golden Gai", "Starbucks", "lift pass", "kanazawa-pocket", "tokyo-pocket"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover text from another guide in the Dazaifu article: %r" % _bad)
# the note's gaps: no ATM claimed at the station, no Komyozenji hours or fee, no eating-while-walking rule (dazaifu-sources.md)
_kom = re.search(r'<h2 id="komyozenji">.*?(?=<h2 id=)', BODY, re.S)
if not _kom or re.search(r"\d{1,2}:\d\d|yen", _kom.group(0)):
    die("the Komyozenji section must give no hours or fee (none is published)")
if re.search(r"\bthere is an ATM (?:inside|at) (?:the|Dazaifu) station", _vis, re.I):
    die("an ATM at Dazaifu Station is claimed, but no official page names one")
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
for _pid in ("gyg-dazaifu", "gyg-dazaifu-picks", "airalo-dazaifu"):
    if page.count('data-ps-placement="%s"' % _pid) != 1:
        die("placement %s not on the page exactly once" % _pid)
PUB = os.path.join(ROOT, "public")
for _p in ("hakata-pocket.html", "japan.html", "japan-budget.html", "blog/hakata-station-guide.html", "blog/fukuoka-yatai.html",
           "blog/nagasaki-day-trip.html", "blog/beppu-hells.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/hakuba" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Hakuba card (anchor for the new card) was not found: run w112 first")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Dazaifu: title card with a red arched shrine bridge and plum blossom" width="680" height="340" loading="lazy">\n'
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
    """A plain dark title card in the style of the other route cards: the name, a red arched shrine bridge over water
    and a plum branch in blossom."""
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
    rnd = random.Random(13)
    W, H, S = 680, 340, 2
    im = Image.new("RGB", (W * S, H * S))
    px = im.load()
    c0, c1 = (15, 15, 35), (58, 30, 78)
    for y in range(H * S):
        for x in range(W * S):
            t_ = min(1.0, max(0.0, (x / (W * S)) * 0.55 + (y / (H * S)) * 0.45))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t_) for i in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    big = ImageFont.truetype(fb, 52 * S)
    small = ImageFont.truetype(fr, 21 * S)
    d.text((44 * S, 88 * S), "Dazaifu", font=big, fill=(255, 255, 255))
    d.text((44 * S, 152 * S), "day trip from Fukuoka", font=ImageFont.truetype(fb, 28 * S), fill=(255, 255, 255))
    d.text((46 * S, 218 * S), "Train, Tabito bus, New Year", font=small, fill=(232, 205, 220))
    # a pond along the bottom right
    d.rectangle((0, 262 * S, W * S, H * S), fill=(30, 44, 86))
    for i in range(6):
        y = 276 + i * 10
        d.line((410 * S + i * 12 * S, y * S, 640 * S - i * 8 * S, y * S), fill=(90, 110, 170, 90), width=2 * S)
    # the red arched bridge: a thick arc with a railing and posts
    red, dark = (214, 48, 49), (150, 28, 30)
    cx, cy, rx, ry = 540, 300, 140, 62
    for k in range(0, 14):
        d.arc(((cx - rx) * S, (cy - ry - k * 0.6) * S, (cx + rx) * S, (cy + ry - k * 0.6) * S), 180, 360, fill=red, width=3 * S)
    d.arc(((cx - rx) * S, (cy - ry - 26) * S, (cx + rx) * S, (cy + ry - 26) * S), 195, 345, fill=red, width=4 * S)   # railing
    import math
    for a in range(200, 345, 18):
        r_ = math.radians(a)
        x0, y0 = cx + rx * math.cos(r_), cy + ry * math.sin(r_) - 8
        d.line((x0 * S, y0 * S, x0 * S, (y0 - 18) * S), fill=dark, width=3 * S)
    # a plum branch from the top right, with pink and white blossoms
    br = (92, 58, 44)
    pts = [(680, 30), (620, 52), (575, 60), (540, 82), (512, 90)]
    d.line([(x * S, y * S) for x, y in pts], fill=br, width=6 * S, joint="curve")
    d.line([(620 * S, 52 * S), (600 * S, 100 * S), (590 * S, 126 * S)], fill=br, width=4 * S, joint="curve")
    d.line([(575 * S, 60 * S), (560 * S, 36 * S)], fill=br, width=3 * S)
    for (x, y) in ((512, 90), (528, 78), (548, 70), (560, 36), (578, 58), (600, 98), (590, 126), (612, 46), (640, 40), (604, 76), (660, 34), (536, 94)):
        col = rnd.choice(((247, 168, 196), (255, 240, 246), (236, 120, 160)))
        for p in range(5):
            a = math.radians(p * 72 + rnd.randint(0, 30))
            ox, oy = x + 6 * math.cos(a), y + 6 * math.sin(a)
            d.ellipse(((ox - 5) * S, (oy - 5) * S, (ox + 5) * S, (oy + 5) * S), fill=col + (235,))
        d.ellipse(((x - 2) * S, (y - 2) * S, (x + 2) * S, (y + 2) * S), fill=(250, 214, 90))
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
