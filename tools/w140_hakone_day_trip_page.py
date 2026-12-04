#!/usr/bin/env python3
"""
w140: new page /blog/hakone-day-trip (4 Dec 2026, backlog B110 step 3). Hakone as a day trip from Tokyo, for the search
"hakone day trip": the four ways there from Odakyu's own route comparison (the Romancecar from Shinjuku, the Odakyu
Express with a change at Odawara, the Shinkansen to Odawara, the highway bus to Togendai; the Metro Hakone from
Otemachi), with Odakyu's official fares under D64 (operator and checked date, no pass prices); the Hakone Freepass in
plain words (what it covers, the Romancecar ticket on top, "2 days does not mean 48 hours", one digital pass per phone);
the classic loop leg by leg (Tozan Train, cable car, ropeway via Owakudani, the Lake Ashi cruise, the bus back) with
Hakone Navi's official times; the Hakone Ropeway's two maintenance closures this winter (7 to 24 Dec 2026 between
Owakudani and Sounzan, 12 Jan to 26 Feb 2027 between Togendai and Owakudani, replacement buses) in a warning box and
Odakyu's recommended route during the December works; which way round (our example, labelled); Owakudani and the
volcano (Hakone Town and JMA: alert level 1 since 7 Oct 2019, no warning in force on 4 Dec 2026, the ropeway stops in
strong wind); Lake Ashi and Hakone Shrine (the 10-minute walk from Moto-Hakone-ko, the bus stop not served 10:00 to
16:00); the Open-Air Museum and its hot-spring footbath; luggage (no large bags on the ropeway, the same-day delivery
from Hakone-Yumoto, the Service Center storage, lockers); weather and crowds (winter averages, snow days, the Hakone
Ekiden on 2 and 3 January); help (the information centres, lost property numbers, 110, 119, the Japan Visitor Hotline).
An article without its own Pocket Guide: it points to the Shinjuku Station and Tokyo Station guides and their Pocket
Guides. Built from the Nara day trip generator (w139): same template, helpers, TOC tiles, FAQ, related posts and the one
Sources list. Official sources are NAMED in plain text, never linked (D59).

Run from the repo root:  python3 tools/w140_hakone_day_trip_page.py   (right after w139 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (the hub card after the Mt Fuji card under Shinjuku), w75
(Packy, topic "hakone", starters "hakone"), w76, w77 (band, kind "central"), w79, w87, w92, w137, w97 and w72 (see
CLAUDE.md). A card on /blog and a sitemap entry (this script). Links in, written here (marker ps-hakone-link,
idempotent): a sentence after the Mt Fuji link in the Shinjuku Station guide's "Day trips from Shinjuku" (w58, w122) and
one before "Plan the trip" in the Mt Fuji day trip article (w122).

Facts: ONLY from docs/research/hakone-sources.md (read 4 Dec 2026: Odakyu's route comparison, Hakone Freepass and
baggage pages; Hakone Navi's transport, station, FAQ and seasons pages and the ropeway maintenance notice; Hakone Town's
volcano page; JMA's volcanic warnings; Hakone Shrine's access page; the Hakone Open-Air Museum's own pages), plus 110, 119 and the Japan Visitor Hotline from japan-basics-sources.md. The note's "Not verified" section is
obeyed: no Tozan Train journey time from Hakone-Yumoto to Gora, no Hakone Shrine hours, no other museums' hours, no
onsen tattoo rule. Body copy carries no prices except the official train and bus fares (D64, 3 Dec 2026), each with its
operator and checked date; pass prices and admission fees are named as "a fee" and the official page is named. Partner
names never appear in our own words (D47).

Partner blocks (no Klook, no Booking.com, no luggage storage, no transfer box, no car rental: Hakone is a train and
ropeway day trip, like Nara): a tours box with a search for "hakone day trip" (placement gyg-hakone-day-trip, cmp
ps-hakone-day-trip) after the Freepass, and a row of two targeted searches under it (placement gyg-hakone-day-trip-picks,
cmp ps-hakone-day-trip-1 and -2); the eSIM tiles copied from the Japan guide (placement airalo-hakone-day-trip) before
"Plan the trip". SafetyWing from w64.

Hero: a drawn scene of a ropeway with two gondolas over a steaming volcanic valley at dusk, Lake Ashi with a red torii
in the water and a small boat, no people (tools/hero_scene.py, kind "hakone-ropeway"). The blog card image
public/images/hakone-day-trip-card-680.webp is drawn here with Pillow (title, a torii and a gondola); an existing copy is
kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/hakone-day-trip.html from the site template plus new body content.
  2. Makes public/images/hakone-day-trip-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Mt Fuji day trip card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the link sentences (marker ps-hakone-link) to the Shinjuku Station guide and the Mt Fuji day trip article.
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
SLUG = "hakone-day-trip"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-04"
READ_MIN = 14   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_hakone"   # ?src= on our own links from this page

TITLE = "Hakone Day Trip from Tokyo 2026/27: Romancecar, Freepass, the Loop and Ropeway Closures | PackSmart Blog"
H1 = "Hakone Day Trip from Tokyo 2026/27"
DESC = ("A Hakone day trip from Tokyo: the Romancecar or Shinkansen, the Freepass in plain words, the loop step by step, "
        "this winter's ropeway closures and luggage.")
KEYWORDS = ("Hakone day trip, Hakone day trip from Tokyo, Tokyo to Hakone, Hakone Freepass, Romancecar, Hakone loop, Owakudani, "
            "Hakone Ropeway, Lake Ashi cruise, Hakone Shrine, Hakone-Yumoto, Gora, Togendai")
CARD_IMG = "hakone-day-trip-card-680.webp"
CARD_TEXT = ("The Romancecar or Shinkansen from Tokyo, the Freepass in plain words, the loop step by step, this winter&rsquo;s "
             "ropeway closures and luggage.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 4 December 2026; the URLs are in
#      docs/research/hakone-sources.md.
CHECKED = "Checked 4 December 2026."
SRC = {
    "odakyu": "Odakyu Electric Railway: Tokyo to Hakone, every route compared (November 2026), the Hakone Freepass page and Baggage Service (English site)",
    "navi": "Hakone Navi (Odakyu Hakone Group): getting around Hakone, the station guides, the Hakone Tozan Train, Hakone Ropeway, Hakone Sightseeing Cruise and Hakone Tozan Bus pages, FAQ, crowd forecast and seasonal highlights",
    "ropewayworks": "Odakyu Hakone, Hakone Ropeway notice: replacement bus service during scheduled maintenance (September 2026), and Hakone Navi's recommended alternative route to Owakudani, 7 to 24 December 2026",
    "town": "Hakone Town: volcanic and seismic activity around Hakone (Japanese, updated 7 July 2022)",
    "jma": "Japan Meteorological Agency: volcanic warnings and the volcano list (Hakoneyama)",
    "shrine": "Hakone Shrine: access (Japanese)",
    "oam": "The Hakone Open-Air Museum: opening hours, access and the footbath (Japanese)",
    "jnto": "Japan National Tourism Organization (JNTO): the Japan Visitor Hotline and emergency numbers",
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
    ("How do I get from Tokyo to Hakone?",
     "The easiest way, Odakyu says, is the Romancecar limited express from Shinjuku: about 80 minutes direct to Hakone-Yumoto, all seats reserved. "
     "From Tokyo Station, the Tokaido Shinkansen reaches Odawara in about 35 minutes (Kodama trains, and a Hikari about every two hours), then the "
     "Hakone Tozan Train takes 15 minutes to Hakone-Yumoto: about an hour in all. The cheapest way is an Odakyu Express or Rapid Express to Odawara "
     "and the Hakone Tozan Train, about 2 hours, with no reserved seats. The highway bus from Busta Shinjuku goes straight to Togendai on Lake Ashi "
     "in about 2 hours 25 minutes."),
    ("Is the Hakone Freepass worth it for a day trip?",
     "Odakyu says there is no 1-day pass, but even on a day trip the 2-day pass pays for itself if you go all the way round Hakone. It gives unlimited "
     "rides on the Hakone Tozan Train, the cable car, the ropeway, the Lake Ashi cruise and the buses in its area; the version from Shinjuku also "
     "includes a round trip on the Odakyu Line. The Romancecar needs a limited express ticket on top. Odakyu's pass page gives the prices."),
    ("Does the Japan Rail Pass cover Hakone?",
     "Only as far as Odawara. Odakyu says the Hakone Tozan Train, the Romancecar, and the buses and ropeway in Hakone are not JR services, so they need "
     "separate tickets. With a JR Pass, take the Shinkansen to Odawara and use the Hakone Freepass from Odawara for Hakone itself."),
    ("Is the Hakone Ropeway open in December 2026 and January 2027?",
     "Partly. For maintenance, the section between Owakudani and Sounzan is closed from 7 to 24 December 2026, and the section between Togendai, Ubako "
     "and Owakudani from 12 January to 26 February 2027. Replacement buses run about every 15 minutes, and the Freepass is valid on them. The "
     "operator expects the buses to be very crowded and advises reaching Owakudani by the part of the ropeway that is running."),
    ("Is it safe to visit Owakudani?",
     "Owakudani is an active volcanic area. Hakone Town says the volcanic alert level for Hakoneyama was lowered to level 1 on 7 October 2019 and the "
     "area reopened to visitors on 15 November 2019. When we checked on 4 December 2026, the Japan Meteorological Agency's list of volcanoes with a "
     "warning in force did not include Hakoneyama. Check the agency's volcanic warnings and Hakone Navi's service status on the day: access can close "
     "at short notice."),
    ("Can I take my suitcase on the Hakone loop?",
     "Not on the ropeway: Hakone Navi says you cannot ride it with large luggage. Leave bags at the Odakyu Sightseeing Service Center at Shinjuku, "
     "Odawara or Hakone-Yumoto, or in coin lockers. If you stay the night, the luggage delivery counter in Hakone-Yumoto Station takes bags by noon to "
     "participating hotels the same day."),
    ("How long does the Hakone loop take?",
     "The legs with official times: the ropeway takes about 15 minutes for each of its three sections (Sounzan, Owakudani, Ubako, Togendai), the cruise "
     "across Lake Ashi about 25 to 35 minutes one way, and the bus from Moto-Hakone-ko or Hakone-machi-ko back to Hakone-Yumoto about 25 to 40 "
     "minutes. Add the Tozan Train and cable car, the stops and the queues: start early, as the ropeway's last boarding is 16:15 in December and "
     "January."),
    ("Where is the best place to see Mt Fuji in Hakone?",
     "Hakone Navi names the ropeway between Ubako and Owakudani and midway between Owakudani and Sounzan, and the cruise on Lake Ashi, where Mt Fuji and "
     "Hakone Shrine's torii in the lake can be in one view. On the Romancecar from Shinjuku, Odakyu says Mt Fuji is on the right (seats C and D). "
     "Mornings are best in summer; in winter there are more clear days."),
    ("What should I wear in Hakone in winter?",
     "A thick coat, hat and gloves. Hakone Navi says Hakone is colder than Tokyo, with snowy days in winter, and that Lake Ashi and Owakudani are about "
     "3 to 4 degrees colder than Hakone-Yumoto. Its January average is 0.4°C."),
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
    "about": [{"@type": "Place", "name": "Hakone"}, {"@type": "Place", "name": "Owakudani"}, {"@type": "Place", "name": "Lake Ashi"},
              {"@type": "Place", "name": "Hakone Shrine"}, {"@type": "Place", "name": "Hakone-Yumoto Station"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Hakone Day Trip", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: Hakone in a day"),
    ("ropeway-works", "Ropeway closures this winter"),
    ("getting-there", "Getting there from Tokyo"),
    ("freepass", "The Hakone Freepass in plain words"),
    ("loop", "The Hakone loop, leg by leg"),
    ("which-way", "Which way round (our example)"),
    ("owakudani", "Owakudani and the volcano"),
    ("lake-ashi", "Lake Ashi and Hakone Shrine"),
    ("onsen", "Hot springs and the Open-Air Museum"),
    ("luggage", "Luggage"),
    ("seasons", "Weather and crowds"),
    ("help", "Help: information, phones, emergencies"),
    ("plan", "Plan the trip"),
    ("save-offline", "The Shinjuku and Tokyo Pocket Guides"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "ropeway-works": "Ropeway closures", "getting-there": "Getting there", "freepass": "Freepass",
    "loop": "The loop", "which-way": "Which way round", "owakudani": "Owakudani", "lake-ashi": "Lake Ashi", "onsen": "Hot springs",
    "luggage": "Luggage", "seasons": "Weather", "help": "Help", "plan": "Plan", "save-offline": "Pocket Guides", "sources": "Sources",
    "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Hakone in a day"),
    ("ropeway-works", "&#128679;", "Ropeway closures", "Dec, Jan, Feb"),
    ("getting-there", "&#128646;", "Getting there", "Romancecar or JR"),
    ("freepass", "&#127915;", "The Freepass", "In plain words"),
    ("loop", "&#128672;", "The loop", "Leg by leg"),
    ("owakudani", "&#9832;&#65039;", "Owakudani", "The volcano"),
    ("luggage", "&#129523;", "Luggage", "Not on the ropeway"),
    ("seasons", "&#10052;&#65039;", "Weather", "Winter, crowds"),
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
<h2>Quick answer: Hakone in a day</h2>
<ul>
<li><strong>How long:</strong> the <strong>Romancecar</strong> from Shinjuku takes about <strong>80 minutes</strong> direct to Hakone-Yumoto; the <strong>Shinkansen</strong> from Tokyo Station to Odawara and the Hakone Tozan Train take <strong>about an hour</strong> in all.</li>
<li><strong>Tickets:</strong> the Romancecar needs a <strong>limited express ticket</strong> on top of the fare; on sale from 10:00 Japan time one month ahead, and weekend mornings often sell out. The Japan Rail Pass covers you only as far as Odawara.</li>
<li><strong>The Freepass</strong> covers the Tozan Train, the cable car, the ropeway, the Lake Ashi cruise and the buses in its area. There is no 1-day version; Odakyu says the 2-day pass pays for itself on a full loop.</li>
<li><strong>This winter:</strong> the ropeway is partly closed for maintenance, <strong>7 to 24 December 2026</strong> (Owakudani to Sounzan) and <strong>12 January to 26 February 2027</strong> (Togendai to Owakudani), with replacement buses.</li>
<li><strong>Luggage:</strong> no large bags on the ropeway. Leave them at Shinjuku, Odawara or Hakone-Yumoto first.</li>
<li><strong>Owakudani</strong> is an active volcanic area: alert level 1 since 2019, but check the day&rsquo;s status before you go.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From Odakyu, Hakone Navi (Odakyu Hakone Group), Hakone Town and the Japan Meteorological Agency, checked 4 Dec 2026.</p>
</div>"""

WORKS = """<h2 id="ropeway-works">Ropeway closures this winter</h2>
<div class="ps-warn" role="note">
<strong class="h">The Hakone Ropeway is partly closed for maintenance</strong>
<p><strong>7 to 24 December 2026:</strong> no ropeway between <strong>Owakudani and Sounzan</strong> (the Gora side). Replacement buses take about 10 minutes.</p>
<p><strong>12 January to 26 February 2027:</strong> no ropeway between <strong>Togendai, Ubako and Owakudani</strong> (the Lake Ashi side). Replacement buses take about 15 minutes.</p>
<p>The replacement buses leave about every 15 minutes, on the ropeway&rsquo;s own schedule, and take the Hakone Freepass and other valid ropeway tickets. Odakyu Hakone expects them to be <strong>very crowded</strong>, with traffic on the road, and advises reaching Owakudani by the part of the ropeway that is running.</p>
</div>
<p><strong>In December</strong>, Hakone Navi&rsquo;s recommended route to Owakudani goes the other way round from the lake: bus from Hakone-Yumoto to Moto-Hakone-ko, 10 minutes&rsquo; walk to Hakone Shrine and back, the cruise to Togendai, the ropeway up to Owakudani and back down to Togendai, then the bus to Hakone-Yumoto. <strong>From 12 January</strong> the lake side of the ropeway is the closed part, so the open way up to Owakudani is the classic one: Tozan Train, cable car and ropeway from Sounzan. Outside these dates the ropeway runs end to end; the operator also stops it in strong wind or bad weather.</p>
""" + sources(["ropewayworks", "navi"])

GETTING = """<h2 id="getting-there">Getting there from Tokyo</h2>
<p>Most day trips start at <strong>Hakone-Yumoto</strong>, the gateway station at the bottom of the hills. Odakyu, which runs the Romancecar and most of the transport in Hakone, compares four ways there. The fares are one adult, one way, from Odakyu&rsquo;s route page (Odakyu, checked 4 December 2026).</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Route</th><th>From</th><th>About</th><th>Fare</th><th>Good to know</th></tr></thead>
<tbody>
<tr><td><strong>Romancecar limited express</strong></td><td>Shinjuku (Odakyu)</td><td>80 minutes, direct</td><td><span class="ps-fare">1,270 yen fare + 1,200 yen limited express ticket</span></td><td>All seats reserved; some trains have space for large cases</td></tr>
<tr><td><strong>Odakyu Express or Rapid Express</strong>, change at Odawara</td><td>Shinjuku (Odakyu)</td><td>2 hours</td><td><span class="ps-fare">1,270 yen</span></td><td>No reserved seats: you may have to stand</td></tr>
<tr><td><strong>Tokaido Shinkansen</strong> to Odawara, then the Hakone Tozan Train</td><td>Tokyo Station</td><td>1 hour in all</td><td><span class="ps-fare">360 yen</span> for the Hakone Tozan Train from Odawara; the Shinkansen fare is JR&rsquo;s</td><td>Kodama trains, and a Hikari about every two hours; Nozomi do not stop at Odawara</td></tr>
<tr><td><strong>Highway bus</strong> to Lake Ashi</td><td>Busta Shinjuku (Shinjuku Expressway Bus Terminal)</td><td>2 hours 25 minutes to Togendai</td><td><span class="ps-fare">2,560 yen</span></td><td>All seats reserved; seven or eight buses a day; traffic can delay it</td></tr>
</tbody></table></div>
<ul>
<li><strong>The Romancecar</strong> leaves from <strong>platforms 2 and 3</strong> on the ground floor of Odakyu Shinjuku Station: in through the West Ground Gate (1F), the West Underground Gate (B1F) or the South Gate (2F). From a JR train, use a JR transfer gate and allow about 15 minutes. Our <a href="/blog/shinjuku-station-guide?src=__SRCQ__">Shinjuku Station guide</a> has the West side in detail.</li>
<li><strong>Two tickets:</strong> the Romancecar needs a limited express ticket as well as the fare. A Suica or PASMO card, or a Hakone Freepass from Shinjuku, can pay the fare part, but not the limited express ticket. Odakyu sells them online, at ticket machines and at the counters; they go on sale at <strong>10:00 Japan time, one month before</strong>, and can be changed or refunded only until the train leaves.</li>
<li><strong>Sold out?</strong> Odakyu says the Romancecar often sells out on weekend mornings, and the trains back fill up on weekend and holiday evenings: book the return with the outward trip. The Express to Odawara needs no limited express ticket and takes 30 to 40 minutes longer.</li>
<li><strong>Mt Fuji from the train:</strong> going to Hakone, it is on the <strong>right</strong> (seats C and D, D at the window), best between Shin-Matsuda and Kayama.</li>
<li><strong>From near Tokyo Station:</strong> the Metro Hakone is a Romancecar from Otemachi, Kasumigaseki or Omote-sando straight to Hakone-Yumoto, 1 hour 45 minutes to 2 hours from Otemachi; one round trip on weekdays and three at weekends and on holidays. It does not stop at Shinjuku.</li>
<li><strong>With a Japan Rail Pass:</strong> it takes you only as far as <strong>Odawara</strong>. The Hakone Tozan Train, the Romancecar and the buses and ropeway in Hakone are not JR. At Odawara you change inside the station: follow the signs to the Odakyu Line and Hakone Tozan Line gates; the Tozan Train leaves from platform 11.</li>
<li><strong>Coming back:</strong> the Romancecar runs straight from Hakone-Yumoto to Shinjuku; for the Shinkansen, take the Tozan Train back to Odawara.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["odakyu", "navi"])

FREEPASS = """<h2 id="freepass">The Hakone Freepass in plain words</h2>
<ul>
<li><strong>What it covers:</strong> unlimited rides on the Hakone Tozan Train, the Hakone Tozan Cable Car, the Hakone Ropeway, the Hakone Sightseeing Cruise on Lake Ashi and the buses in its area (Hakone Tozan Bus, the sightseeing loop bus, and set parts of the Odakyu Highway Bus and Tokai Bus), with discounts at about 70 places.</li>
<li><strong>Two versions:</strong> <strong>from Shinjuku</strong>, which also includes one round trip on the Odakyu Line between Shinjuku and Odawara; and <strong>from Odawara</strong>, for Hakone only, which Odakyu suggests if you arrive by Shinkansen or on a JR Pass.</li>
<li><strong>Not included:</strong> the Romancecar&rsquo;s limited express ticket, bought on top. On the cruise, the special room costs extra each time.</li>
<li><strong>2 or 3 days, no 1-day pass.</strong> The day you buy it is day one, whatever the time, and a 2-day pass ends after the last train or bus of the next day: Odakyu says &ldquo;2 days does not mean 48 hours&rdquo;.</li>
<li><strong>On your phone or on paper.</strong> A digital pass shows a QR code at the gates; one digital pass per phone, so each traveller, children included, needs their own phone, unless you buy a group set of up to six on one device and travel together. Children under 6 need no ticket.</li>
<li><strong>Where to buy:</strong> online, at ticket machines at Odakyu stations, and at the Odakyu Sightseeing Service Centers at Shinjuku and Odawara; in Hakone at Hakone-Yumoto, Gora and Sounzan. The machines take cash, Suica or PASMO and the main cards.</li>
<li><strong>Price:</strong> Odakyu&rsquo;s Hakone Freepass page gives it for adults and children. If weather stops a service, Odakyu refunds the section you could not use; contact its support desk.</li>
</ul>
""" + sources(["odakyu", "navi"])

LOOP = """<h2 id="loop">The Hakone loop, leg by leg</h2>
<p>The classic loop links six kinds of transport in a circle. The times are Hakone Navi&rsquo;s; see <a href="#ropeway-works">the closures</a> before you go between 7 December and 26 February.</p>
<ol>
<li><strong>Hakone Tozan Train, Hakone-Yumoto to Gora.</strong> A mountain railway that climbs by <strong>switchbacks</strong>: at three places the train reverses and the driver and conductor change ends. Suica and PASMO work on the train. Stops on the way include Miyanoshita, Kowakidani and Chokoku-no-mori (for the Open-Air Museum).</li>
<li><strong>Hakone Tozan Cable Car, Gora to Sounzan.</strong> It climbs 209 metres. At Gora it leaves from the same gate as Tozan Train platform 2. IC cards do not work on the cable car.</li>
<li><strong>Hakone Ropeway, Sounzan to Owakudani,</strong> about 15 minutes. The entrance is in the same building, about 2 minutes&rsquo; walk from the cable car. Between Sounzan and Owakudani the gondola passes about 130 metres above the valley floor. Gondolas for 18 people come about every minute.</li>
<li><strong>Owakudani,</strong> the volcanic valley. You can get off and get back on: buy a ticket to your final stop.</li>
<li><strong>Hakone Ropeway, Owakudani to Togendai,</strong> changing at Owakudani, via Ubako: about 15 minutes for each section. Mt Fuji can be seen between Ubako and Owakudani on a clear day.</li>
<li><strong>Hakone Sightseeing Cruise, Togendai-ko to Moto-Hakone-ko or Hakone-machi-ko,</strong> about 25 to 35 minutes, longer on some winter crossings (the winter timetable runs from 1 December to 19 March). Drinks and snacks are sold on board; every boat has toilets. The terminal is about 3 minutes&rsquo; walk from the ropeway.</li>
<li><strong>Hakone Tozan Bus back to Hakone-Yumoto:</strong> from Hakone-machi-ko or Moto-Hakone-ko, about 25 minutes by the R line over the Hakone Shindo road, about 40 minutes by the H line, or about 35 minutes from Moto-Hakone-ko by the K line along the old Tokaido road. Buses also go on to Odawara Station. Suica and PASMO work on every Hakone Tozan Bus route.</li>
</ol>
<ul>
<li><strong>Last boarding:</strong> the ropeway boards from 9:00 to <strong>17:00 from February to November</strong> and to <strong>16:15 in December and January</strong>. Start early enough to reach it.</li>
<li><strong>Weather stops things:</strong> the ropeway stops in winds of 30 metres a second or more and in bad weather; the cruise can change its time or port, or stop, in fog or strong wind. Hakone Navi shows each line&rsquo;s status live.</li>
<li><strong>No cruise?</strong> Hakone Navi says a highway bus (the W route) runs from Togendai round the lake, but it has few departures.</li>
<li><strong>Buses can be full:</strong> when we checked, Hakone Navi warned that you may not be able to board the bus you are waiting for when it is crowded.</li>
</ul>
""" + sources(["navi"])

WHICHWAY = """<h2 id="which-way">Which way round (our example)</h2>
<p>This is <strong>our own example</strong>, put together from the official times above, not an official route. Check the closures and the day&rsquo;s status first.</p>
<ol>
<li><strong>Morning:</strong> Romancecar or Shinkansen to Hakone-Yumoto. Leave any big bag at the Service Center there, or before you set off (see <a href="#luggage">Luggage</a>).</li>
<li><strong>Up the mountain:</strong> Tozan Train to Gora, with a stop at Chokoku-no-mori for the Open-Air Museum if you like; cable car to Sounzan.</li>
<li><strong>Midday:</strong> ropeway to Owakudani; look round and eat there, then the ropeway down to Togendai.</li>
<li><strong>Afternoon:</strong> the cruise to Moto-Hakone-ko, 10 minutes on foot to Hakone Shrine and its torii in the lake.</li>
<li><strong>Back:</strong> bus to Hakone-Yumoto and the train to Tokyo.</li>
</ol>
<p><strong>The other way round</strong> (bus to the lake first, then up) is Hakone Navi&rsquo;s own advice for 7 to 24 December 2026, while the ropeway is closed on the Gora side. From 12 January to 26 February 2027 the lake side is closed, so go up from Gora as above and come back the same way, or take the replacement bus.</p>
""" + sources(["navi", "ropewayworks"])

OWAKUDANI = """<h2 id="owakudani">Owakudani and the volcano</h2>
<p>Owakudani is a bare volcanic valley of steam vents above the ropeway, with a viewing area at the ropeway station. Owakudani Station has toilets, lifts, coin lockers, a first-aid room, a shop and a restaurant. Black eggs are sold at two shops there.</p>
<div class="ps-warn" role="note">
<strong class="h">An active volcano: check before you go</strong>
<p>Hakone Town says the volcanic alert level for <strong>Hakoneyama</strong> was lowered from 2 to <strong>level 1</strong> (&ldquo;potential for increased activity&rdquo;) on 7 October 2019, and visitors were allowed back into Owakudani from 15 November 2019. In July 2022 a short restriction for volcanic gas was lifted when the gas levels fell.</p>
<p>When we checked on 4 December 2026, the Japan Meteorological Agency&rsquo;s list of volcanoes with a warning in force did <strong>not</strong> include Hakoneyama. Access can close at short notice for gas or volcanic activity: check the agency&rsquo;s volcanic warnings and Hakone Navi&rsquo;s service status on the day.</p>
</div>
<ul>
<li><strong>Dress warmly:</strong> Hakone Navi says that in winter your body can get below freezing even in the day at Owakudani, and that Owakudani and Lake Ashi are about 3 to 4 degrees colder than Hakone-Yumoto.</li>
<li><strong>Mt Fuji:</strong> best in the morning in summer; in winter there are more days when you can see it.</li>
</ul>
""" + sources(["town", "jma", "navi"])

LAKE = """<h2 id="lake-ashi">Lake Ashi and Hakone Shrine</h2>
<p>Hakone Shrine was founded in 757, Odakyu says, and its &ldquo;Torii of Peace&rdquo; stands at the water&rsquo;s edge so that it seems to float on Lake Ashi; from the cruise you can have the torii and, on a clear day, Mt Fuji in one view.</p>
<ul>
<li><strong>Getting there:</strong> the shrine says it is <strong>10 minutes on foot from Moto-Hakone-ko</strong>, where the cruise and the buses stop. By bus from Hakone-Yumoto it gives about 60 minutes, and from Odawara about 75.</li>
<li><strong>The nearest bus stop</strong>, Hakone-jinja Iriguchi, is <strong>not served between 10:00 and 16:00</strong>: get off at Moto-Hakone-ko instead.</li>
<li><strong>Kuzuryu Shrine Hongu</strong>, on the lakeshore further north, is reached by boat or a lakeside path of about 30 minutes each way, the shrine says.</li>
<li><strong>Coin lockers</strong> are at Moto-Hakone-ko by the bus stands, and in the Togendai terminal.</li>
<li><strong>Onward:</strong> from Moto-Hakone-ko and Hakone-machi-ko a Tokai bus goes to Mishima Station, on the Tokaido Shinkansen.</li>
</ul>
<p>We did not find the shrine&rsquo;s opening hours on its own site, so we give none here.</p>
""" + sources(["shrine", "odakyu", "navi"])

ONSEN = """<h2 id="onsen">Hot springs and the Open-Air Museum</h2>
<p>Hakone is known for its hot springs. We did not read an official list of day-visit baths or a Hakone-wide rule on tattoos, so check the bath&rsquo;s own page for its rules, opening times and charges. Our <a href="/blog/japan-etiquette?src=__SRCQ__">Japanese etiquette guide</a> covers how to use a public bath and tattoos.</p>
<ul>
<li><strong>The Hakone Open-Air Museum</strong> is a sculpture park <strong>2 minutes on foot from Chokoku-no-mori Station</strong> on the Tozan Train. It opens every day, <strong>9:00 to 17:00</strong> (last entry 16:30), and charges admission; parts sometimes close for a change of display.</li>
<li><strong>Its footbath,</strong> fed by the museum&rsquo;s own hot spring, looks out over the hills, with a hand bath and seats for wheelchair users: a way to try Hakone&rsquo;s water without a full bath.</li>
<li><strong>Lockers</strong> at the museum entrance return your coin; Chokoku-no-mori Station has paid lockers too. No drones, and no flash, video, tripods or selfie sticks in the indoor galleries.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["navi", "oam"])

LUGGAGE = """<h2 id="luggage">Luggage</h2>
<ul>
<li><strong>Not on the ropeway:</strong> Hakone Navi says you cannot ride the ropeway with large luggage. Leave it somewhere first.</li>
<li><strong>Odakyu Sightseeing Service Centers</strong> keep bags for the day (up to 160 cm added together and 25 kg, up to 3 days), for a fee: Shinjuku West, drop off 8:00 to 16:00, collect by 19:00; Shinjuku South, 8:00 to 18:30, by 19:00; Odawara, 8:30 to 16:00, by 16:30; Hakone-Yumoto, 9:00 to 17:30, by 18:00. Bring ID.</li>
<li><strong>Staying the night?</strong> The luggage delivery counter inside <strong>Hakone-Yumoto Station</strong> (8:30 to 18:30) takes bags by <strong>12:00</strong> and delivers them to participating hotels the same day; on the way home, the hotel sends them back and you collect them at the station between 13:30 and 18:30. Odakyu suggests booking online; same-day online booking closes at 11:30.</li>
<li><strong>Coin lockers</strong> are at Hakone-Yumoto, Gora, Sounzan, Owakudani and Togendai; Gora also has a staffed drop-off for a fee.</li>
<li><strong>On the Romancecar,</strong> some trains have space for large cases by the doors: Odakyu&rsquo;s booking site shows the train type.</li>
</ul>
""" + sources(["odakyu", "navi"])

SEASONS = """<h2 id="seasons">Weather and crowds</h2>
<ul>
<li><strong>Colder than Tokyo:</strong> Hakone Navi gives average temperatures of 7°C in winter at Hakone-Yumoto, and 3 to 4 degrees less at Lake Ashi and Owakudani. Its winter averages: December 3.4°C, January 0.4°C, February 1.7°C, with lows below minus 6. There are snowy days: bring a thick coat, hat and gloves.</li>
<li><strong>Hakone Ekiden, 2 and 3 January:</strong> the university relay race from Tokyo to Lake Ashi; some roads on the course are closed, so expect bus delays.</li>
<li><strong>Busy times:</strong> Golden Week (late April to early May), Obon (about 10 to 16 August) and the autumn leaves in November. Leaves along the ropeway turn from late October to mid November.</li>
<li><strong>Through the year:</strong> 1 January first shrine visits at Hakone Shrine; 5 January the Lake Ashi opening at Moto-Hakone; 3 February Setsubun at Hakone Shrine; hydrangeas along the Tozan Train from around mid June.</li>
</ul>
""" + sources(["navi"])

HELP = """<h2 id="help">Help: information, phones, emergencies</h2>
<ul>
<li><strong>Information:</strong> the Odakyu Sightseeing Service Center at <strong>Hakone-Yumoto</strong> (on the right after the gates, 9:00 to 19:00 every day) sells tickets and the Freepass, changes money and stores bags. The Hakone Tourist Information Center at the station answers in English, Chinese and Korean, with shorter hours for languages other than Japanese. At <strong>Odawara</strong>, the Service Center for visitors opposite the Odakyu gates is open 8:30 to 18:00 every day.</li>
<li><strong>Money:</strong> Hakone-Yumoto Station has an ATM, and Gora Station a currency exchange machine.</li>
<li><strong>Lost something:</strong> Hakone-Yumoto Station <a href="tel:+81460855033">0460-85-5033</a>; Gora Station <a href="tel:+81460822049">0460-82-2049</a>; Sounzan Station <a href="tel:+81460822117">0460-82-2117</a>; the Hakone Ropeway <a href="tel:+81465322205">0465-32-2205</a> (weekdays 9:00 to 17:00).</li>
<li><strong>Taxis:</strong> a rank across the street from Hakone-Yumoto Station, at Gora, and on the ropeway only at Togendai.</li>
<li><strong>Emergencies:</strong> police <a href="tel:110">110</a>; fire and ambulance <a href="tel:119">119</a>. The Japan Visitor Hotline, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day in English, Chinese and Korean.</li>
</ul>
""" + sources(["navi", "jnto"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Most people do Hakone from Tokyo. Our <a href="/blog/shinjuku-station-guide?src=__SRCQ__">Shinjuku Station guide</a> has the way to the Odakyu platforms, and the <a href="/blog/tokyo-station-guide?src=__SRCQ__">Tokyo Station guide</a> the Shinkansen. Going on to Mt Fuji? Our <a href="/blog/mt-fuji-day-trip?src=__SRCQ__">Mt Fuji day trip guide</a> has Lake Kawaguchi and Gotemba. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Shinjuku and Tokyo Pocket Guides: no app, works offline</h3>
<p>Your day trip starts at a big station: Shinjuku for the Romancecar, or Tokyo for the Shinkansen. Each Pocket Guide has the exits, the platforms, lockers and help on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/shinjuku-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;margin:0 8px 8px 0;">Shinjuku Station Pocket Guide</a>
<a class="ps-btn2" href="/tokyo-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;margin:0 8px 8px 0;">Tokyo Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 4 December 2026 against Odakyu Electric Railway, Hakone Navi (the Odakyu Hakone Group, which runs the Tozan Train, the cable car, the ropeway, the cruise and the Tozan buses), the Hakone Ropeway&rsquo;s maintenance notice, Hakone Town, the Japan Meteorological Agency, Hakone Shrine, the Hakone Open-Air Museum and JNTO. Times are the official &ldquo;about&rdquo; times; where two official pages differ (the cruise&rsquo;s crossing time) we give the range. Where an official page did not tell us something (the Tozan Train&rsquo;s time from Hakone-Yumoto to Gora, Hakone Shrine&rsquo;s hours) we say so instead of guessing. The only prices are Odakyu&rsquo;s train and bus fares, with the date we checked them; passes and admissions change, and the official pages show them. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>4 Dec 2026:</strong> first version: getting there from Tokyo, the Freepass, the loop, this winter&rsquo;s ropeway closures, Owakudani and the volcano, Lake Ashi and Hakone Shrine, the Open-Air Museum, luggage, weather and help.</li>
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
    + _card("Shinjuku Station Guide 2026", "The exits, the Odakyu and JR sides, lockers and help, and the day trips from Shinjuku.", "/blog/shinjuku-station-guide", "Station Guide")
    + _card("Mt Fuji Day Trips from Tokyo 2026/27", "Lake Kawaguchi, Gotemba and the Fuji Five Lakes: the trains, the buses and when to see the mountain.", "/blog/mt-fuji-day-trip", "Destination Guide")
    + _card("Tokyo Station Guide 2026", "The Marunouchi and Yaesu sides, the Shinkansen gates, lockers and help.", "/blog/tokyo-station-guide", "Station Guide")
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




GYG_Q = "hakone day trip"
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Tours and day trips to Hakone")
           .replace("__BLURB__", "Guided day trips to Hakone from Tokyo, as listed by our partner. Check what is included, the meeting point and the pick-up before you book.")
           .replace("__MORE__", "See more Hakone day trips")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w113's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Hakone day trips from Tokyo", "hakone day trip from tokyo"),
             ("Mt Fuji and Hakone tours", "mt fuji hakone day trip")]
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
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published December 4, 2026 · Last updated December 2026 · Facts checked 4 Dec 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    WARN_CSS,
    '<p>Hakone is the hot-spring hills about an hour and a half from Tokyo, and most visitors see it in a day by one loop: a mountain railway, a cable car, '
    'a ropeway over the steaming volcanic valley of Owakudani, a boat across Lake Ashi past Hakone Shrine&rsquo;s torii, and a bus back. This guide puts the '
    'official answers for that day in one place: the four ways there from Tokyo with their fares, the Hakone Freepass, each leg of the loop with its times, '
    'this winter&rsquo;s ropeway closures, the volcano, luggage and help, with a clear note where we could not confirm something.</p>',
    toc_html,
    QUICK,
    WORKS,
    GETTING,
    FREEPASS,
    GYG_BOX,
    GYG_PICKS_ROW,
    LOOP,
    WHICHWAY,
    OWAKUDANI,
    LAKE,
    ONSEN,
    LUGGAGE,
    SEASONS,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>More from Tokyo?</strong> Our <a href="/blog/tokyo-station-guide">Tokyo Station guide</a> has the Shinkansen gates and lockers, '
    'and our <a href="/blog/japan-etiquette">Japanese etiquette guide</a> covers shrines, trains and public baths.\n</div>',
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
if "data-src=" in BODY or len(_src_keys) < 8:
    die("source notes not gathered (%d sources)" % len(_src_keys))
_unused = sorted(set(SRC) - set(_src_keys))
if _unused:
    die("sources listed but not used on the page: %r" % _unused)
SOURCES = ('<h2 id="sources">Sources</h2>\n<p>Every fact on this page comes from the official sources below, '
           'read on 4 December 2026. Timetables, closures, opening hours, fares and ticket rules change, so check them for your date.</p>\n'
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "hakone-ropeway", 4 Dec 2026)
    __import__("hero_scene").scene("hakone-ropeway"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Destination Guide • Japan · Published 4 Dec 2026 · __READ__ min read</div>',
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
for _bad in ("Nara", "Todai-ji", "Kintetsu", "deer", "Kyoto", "Osaka", "Fukui", "Kanazawa", "Hakuba", "Dazaifu", "kyoto-pocket", "osaka-pocket"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the Hakone article: %r" % _bad)
# no prices in our own words (owner's rule), except the official train and bus fares (D64), which sit only in
# <span class="ps-fare"> inside the getting-there table, said with their operator and checked date
_fares = re.findall(r'<span class="ps-fare">(.*?)</span>', _vis, re.S)
if len(_fares) != 4:
    die("expected the 4 official fares in the getting-there table, found %d" % len(_fares))
if "(Odakyu, checked 4 December 2026)" not in _vis:
    die("the fares are not said with their operator and checked date (D64)")
_vis_nf = re.sub(r'<span class="ps-fare">.*?</span>', "", _vis, flags=re.S)
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_text_nf = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis_nf))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text_nf)
if _yen:
    die("a price in the body copy outside the fares table: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the notes' gaps and closures (hakone-sources.md): said, not guessed
for _need in ("limited express ticket", "only as far as Odawara", "7 to 24 December 2026", "12 January to 26 February 2027",
              "replacement buses", "our own example", "level 1", "did not include Hakoneyama", "2 days does not mean 48 hours",
              "cannot ride the ropeway with large luggage", "We did not find the shrine", "not served between 10:00 and 16:00"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# not verified (hakone-sources.md): no Tozan Train time to Gora, no shrine hours, no tattoo rule, no pass prices
if re.search(r"(?:Hakone-Yumoto|Yumoto)[^.]{0,60}\bGora\b[^.]{0,30}\b\d+ minutes", _text) or re.search(r"\bGora\b[^.]{0,30}(?:takes|in) (?:about )?\d+ minutes", _text):
    die("a Tozan Train time from Hakone-Yumoto to Gora (not verified)")
for _w in ("7,100", "6,000", "7,500", "6,400", "2,000 yen", "1,800 yen", "tattoos are", "tattoos allowed", "tattoo-friendly"):
    if _w in _text:
        die("not verified or a price, keep off the page: %r" % _w)
# the Pocket Guide wording (CLAUDE.md): never "app" for the guide, never "Install" or "free" for it
for _w in ("Install", "the app", "free Pocket Guide", "Pocket Guide app"):
    if re.search(r"\b%s\b" % re.escape(_w), _text):   # whole words: "the approach" to Todai-ji is fine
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
for _pid in ("gyg-" + SLUG, "gyg-%s-picks" % SLUG, "airalo-" + SLUG):
    if len(re.findall(r'<(?:div|p)\b[^>]* data-ps-placement="%s"' % re.escape(_pid), page)) != 1:
        die("placement %s not on the page exactly once" % _pid)
for _no in ("klook", "radicalstorage", "welcomepickups", "booking.com", "kiwitaxi", "japan-bullettrain", "discovercars"):
    if _no in BODY.lower():
        die("a block this page should not have: " + _no)
for _p in ("shinjuku-pocket.html", "tokyo-pocket.html", "japan.html", "japan-budget.html", "blog/shinjuku-station-guide.html", "blog/tokyo-station-guide.html",
           "blog/mt-fuji-day-trip.html", "blog/japan-etiquette.html", "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/mt-fuji-day-trip" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Mt Fuji day trip card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Hakone day trip: title card with a torii in the lake and a ropeway gondola" width="680" height="340" loading="lazy">\n'
            '            <div class="blog-card-body">\n'
            '                <span class="tag">Destination Guide</span>\n'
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
    """A dark title card in the style of the other route cards: the name, a ropeway gondola, steam and a torii in the lake."""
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
    d.text((44 * S, 70 * S), "Hakone", font=ImageFont.truetype(fb, 56 * S), fill=(255, 255, 255))
    d.text((44 * S, 140 * S), "day trip", font=ImageFont.truetype(fb, 30 * S), fill=(255, 255, 255))
    d.text((46 * S, 186 * S), "from Tokyo", font=ImageFont.truetype(fb, 22 * S), fill=(220, 226, 246))
    d.text((46 * S, 228 * S), "Loop, Freepass, ropeway", font=ImageFont.truetype(fr, 19 * S), fill=(201, 209, 240))

    def P(pts, c):
        d.polygon([(x * S, y * S) for x, y in pts], fill=c)
    P(((330, 268), (420, 206), (470, 222), (540, 170), (620, 214), (680, 196), (680, 268)), (74, 82, 140))   # hills
    for k in range(3):                                                                          # steam from the valley
        d.ellipse(((470 + k * 14) * S, (150 - k * 22) * S, (500 + k * 14) * S, (176 - k * 22) * S), fill=(230, 232, 245, 70))
    d.rectangle((330 * S, 268 * S, W * S, H * S), fill=(40, 58, 110))                            # the lake
    for k in range(5):
        d.line(((360 + k * 60) * S, (288 + k % 2 * 18) * S, (400 + k * 60) * S, (288 + k % 2 * 18) * S), fill=(90, 110, 170), width=2 * S)
    red = (233, 69, 96)                                                                         # the torii in the water
    tx = 580
    d.rectangle(((tx - 30) * S, 230 * S, (tx + 30) * S, 237 * S), fill=red)
    d.rectangle(((tx - 24) * S, 244 * S, (tx + 24) * S, 249 * S), fill=red)
    for x0 in (tx - 20, tx + 14):
        d.rectangle((x0 * S, 237 * S, (x0 + 6) * S, 284 * S), fill=red)
    d.line((340 * S, 70 * S, 680 * S, 150 * S), fill=(201, 209, 240), width=2 * S)             # the ropeway cable
    gx, gy = 470, 100                                                                           # a gondola hanging from it
    d.line((gx * S, (gy - 2) * S, gx * S, (gy + 12) * S), fill=(201, 209, 240), width=2 * S)
    d.rounded_rectangle(((gx - 16) * S, (gy + 12) * S, (gx + 16) * S, (gy + 40) * S), radius=6 * S, fill=(0, 201, 167))
    d.rectangle(((gx - 11) * S, (gy + 17) * S, (gx + 11) * S, (gy + 26) * S), fill=(22, 26, 54))
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-hakone-link): a sentence after the Mt Fuji link in the Shinjuku Station guide's day trips, and
#      one before "Plan the trip" in the Mt Fuji day trip article. Checked before anything is written.
CALLOUT = ('<p class="ps-hakone-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
           'font-size:0.92rem;margin:20px 0;">%s</p>')
LINK_A = '<a href="/blog/hakone-day-trip?src=%s" style="color:#00C9A7;text-decoration:underline;">%s</a>'
_sj = open(os.path.join(BLOG, "shinjuku-station-guide.html"), encoding="utf-8").read()
_m = re.search(r'<p id="ps-fuji-link"[^\n]*?</p>', _sj)
if not _m:
    die("the Mt Fuji link paragraph (anchor) was not found in the Shinjuku Station guide")
LINKS = [
    ("shinjuku-station-guide.html", _m.group(0),
     _m.group(0) + "\n" + CALLOUT % ("Hakone for the day? Our " + LINK_A % ("sj_hakone", "Hakone day trip guide")
     + " has the Romancecar platforms, the Hakone Freepass, the loop step by step and this winter&rsquo;s ropeway closures.")),
    ("mt-fuji-day-trip.html", '<h2 id="plan">Plan the trip</h2>',
     CALLOUT % ("Hakone is the other classic day trip from Shinjuku. Our " + LINK_A % ("fuji_hakone", "Hakone day trip guide")
     + " has the Romancecar, the Freepass, the ropeway over Owakudani and the Lake Ashi cruise.") + "\n" + '<h2 id="plan">Plan the trip</h2>'),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-hakone-link" in _txt:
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
    changed.append(_f + " (link to the Hakone article)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
