#!/usr/bin/env python3
"""
w145: new page /blog/ginzan-onsen-winter (5 Dec 2026, owner's go-ahead: "start with Ginzan", the next snowy onsen after
the Snow Monkey Park). Ginzan Onsen in Yamagata in winter 2026/27, when day visitors need a booked shuttle: the winter
rules in a warning box (19 Dec 2026 to 7 Mar 2027, cars and route-bus riders without an admission booking change at
Taisho Roman-kan, no walking, numbers limited by time band, evening waits); the four ways in (car or route bus and the
shuttle, the association's own bus tour from Oishida Station, the three reserved taxis) in a table with the shuttle's
fares and the route bus fare under D64 (Ginzan Onsen association and Hanagasa Bus, checked 5 Dec 2026); how to book the
shuttle; the Yamagata Shinkansen from Tokyo to Oishida (JR East timetables); our own example day from Tokyo with the
official tour (labelled); in the town (the river-side tiles, falling snow from roofs, the Oyu, Omokage-yu, Shirogane-yu,
the footbath, the falls, the silver mine closed in snow); staying the night; snow and roads; help. An article without
its own Pocket Guide: it points to the Tokyo and Ueno Station guides and their Pocket Guides. Built from the Snow Monkey
Park generator (w144): same template, helpers, TOC tiles, FAQ, related posts and the one Sources list. Official sources
are NAMED in plain text, never linked (D59).

Run from the repo root:  python3 tools/w145_ginzan_page.py   (right after w144 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (the hub card after the Snow Monkey Park card), w75 (Packy,
topic "japan", starters "ginzan"), w76, w77, w79, w87, w92, w137, w97 and w72 (see CLAUDE.md). A card on /blog and a
sitemap entry (this script). Links in, written here (marker ps-ginzan-link, idempotent): a sentence before "Plan the
trip" in the Snow Monkey Park (w144) and Hakuba (w112) articles, and one before "Sources" in the Ueno Station guide.

Facts: ONLY from docs/research/ginzan-sources.md (read 5 Dec 2026: the Ginzan Onsen association's winter transport page
2026-2027 in Japanese and English, its tours and taxis page and booking notice, its town, walking and access pages; the
Obanazawa city route bus timetable and Hanagasa Bus fare table; JR East's Oishida station and Tsubasa train timetables;
the JAPAN RAIL PASS official site), plus 110, 119 and the Japan Visitor Hotline from japan-basics-sources.md. The note's
"Gaps" section is obeyed: no route bus times (the city's timetable is from 2022), no Taisho Roman-kan address or parking
fee, no shuttle journey time, no bath hours other than the Oyu's and Omokage-yu's, no tripod or drone rule, no snow
normals. Body copy carries no prices except the shuttle's round-trip fares and the route bus fare (D64, in the
getting-there table only); the bus tour, taxis and baths are "a fee". Partner names never appear in our own words (D47).

Partner blocks (no Klook, no Booking.com, no luggage storage, no transfer box, no car rental: this winter the town is
closed to day visitors' cars): a tours box with a search for "ginzan onsen" (placement gyg-ginzan-onsen-winter, cmp
ps-ginzan-onsen-winter) after the getting-there section, with a line asking readers to check that a tour includes entry
this winter, and a row of two targeted searches under it (placement gyg-ginzan-onsen-winter-picks, cmp -1 and -2); the
eSIM tiles copied from the Japan guide (placement airalo-ginzan-onsen-winter) before "Plan the trip". SafetyWing from w64.

Hero: a drawn scene of the onsen town at night, wooden inns on both banks of the river with lit windows, gas lamps, a
small bridge and snow, no people (tools/hero_scene.py, kind "ginzan-night"). The blog card image
public/images/ginzan-onsen-winter-card-680.webp is drawn here with Pillow (title, inns and lamps in the snow); an
existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/ginzan-onsen-winter.html from the site template plus new body content.
  2. Makes public/images/ginzan-onsen-winter-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Snow Monkey Park card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the link sentences (marker ps-ginzan-link) to the Snow Monkey Park, Hakuba and Ueno Station pages.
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
SLUG = "ginzan-onsen-winter"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-05"
READ_MIN = 12   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_ginzan"   # ?src= on our own links from this page

TITLE = "Ginzan Onsen in Winter 2026/27: The Booked Shuttle, Trains from Tokyo and the Rules | PackSmart Blog"
H1 = "Ginzan Onsen in Winter 2026/27"
DESC = ("Ginzan Onsen this winter: the booked shuttle from Taisho Roman-kan, the bus tour from Oishida, trains from Tokyo, "
        "the rules in town and the baths.")
KEYWORDS = ("Ginzan Onsen, Ginzan Onsen winter, Ginzan Onsen shuttle, Ginzan Onsen day trip, Taisho Roman-kan, Oishida, "
            "Yamagata Shinkansen, Tsubasa, Obanazawa, Yamagata onsen, Ginzan Onsen from Tokyo")
CARD_IMG = "ginzan-onsen-winter-card-680.webp"
CARD_TEXT = ("The snowy onsen town in Yamagata this winter: the booked shuttle, the bus tour from Oishida, trains from Tokyo, "
             "the rules in town and the baths.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 5 December 2026; the URLs are in
#      docs/research/ginzan-sources.md.
CHECKED = "Checked 5 December 2026."
SRC = {
    "assoc": "Ginzan Onsen association (Ginzan Onsen Kumiai): the 2026-2027 winter transport page (Japanese and English), tours and reserved taxis, the shuttle booking notice, the onsen town and walking pages, and access",
    "city": "Obanazawa city: route bus timetables and the Hanagasa Bus fare table for the Ginzan line",
    "jre": "JR East: Oishida station timetable and Yamagata Shinkansen Tsubasa train timetables (December 2026)",
    "jrp": "JAPAN RAIL PASS official site: what the pass covers",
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
    ("Do I need to book to visit Ginzan Onsen in winter?",
     "As a day visitor, yes in practice. From 19 December 2026 to 7 March 2027, cars stop at Taisho Roman-kan and day visitors ride a shuttle bus "
     "into the town, with a ticket for a set departure time. Tickets go on sale online ahead of time, by credit card, until 17:00 the day before. "
     "On the day, the ticket machines at Taisho Roman-kan sell tickets only if seats are left. The association's own bus tour from Oishida Station "
     "and three taxi companies' booked rides are the other ways in."),
    ("How do I get from Tokyo to Ginzan Onsen?",
     "Take the Yamagata Shinkansen Tsubasa to Oishida: for example, Tsubasa 131 leaves Tokyo at 9:24 and reaches Oishida at 12:16 (JR East's "
     "December timetable). From Oishida, take the association's bus tour from the West Exit (from 25 December), book one of the three listed taxis, "
     "or take the route bus and change to the shuttle at Taisho Roman-kan."),
    ("Can I walk from Taisho Roman-kan to Ginzan Onsen?",
     "No. The association asks visitors not to walk in winter: the pavement is not cleared, snowbanks narrow the road, and whiteouts happen."),
    ("Can I arrive in the evening to see the lamps?",
     "Plan for queues. The association says numbers are limited by time band, that waits are longer in the evening, and that some visitors have "
     "waited three hours. Entry is not allowed just because it is night or no staff are around. The last shuttle into the town leaves at 18:00 and "
     "the last one back at 19:30."),
    ("Does the bus to Ginzan Onsen take me into the town?",
     "Not always this winter. The association says route-bus riders without an admission booking will be asked to get off at Taisho Roman-kan and "
     "change to the shuttle, even if the bus says Ginzan Onsen on the front."),
    ("Is the Yamagata Shinkansen covered by the Japan Rail Pass?",
     "The JAPAN RAIL PASS official site says the pass covers JR's Shinkansen except the Nozomi and Mizuho trains, with some exceptions, and does not "
     "list the Yamagata Shinkansen as one. The route bus, the shuttle and the taxis are separate and paid on their own."),
    ("Are there baths for day visitors?",
     "The Oyu (Kajika-yu) is open 8:00 to 20:00 for a fee, free for children 12 and under and for guests staying in the town. Omokage-yu is a private "
     "family bath, 50 minutes per group, booked from 10:00 to 17:00 at Izakaya Choromatsu. There is also a footbath at the entrance of the town."),
    ("Can I visit the silver mine in winter?",
     "No. The association says the mine tunnels cannot be entered from the first snow until Greenery Day (4 May), because the footing is poor. "
     "Shirogane Falls, a 22 metre waterfall, is at the top of the town."),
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
    "about": [{"@type": "Place", "name": "Ginzan Onsen"}, {"@type": "Place", "name": "Taisho Roman-kan"},
              {"@type": "Place", "name": "Oishida Station"}, {"@type": "Place", "name": "Obanazawa"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Ginzan Onsen in Winter", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: Ginzan Onsen this winter"),
    ("this-winter", "The winter rules 2026/27"),
    ("getting-there", "Four ways in"),
    ("shuttle", "Booking the shuttle"),
    ("from-tokyo", "From Tokyo to Oishida"),
    ("example-day", "A day from Tokyo (our example)"),
    ("in-town", "In the town: walking, baths, the falls"),
    ("stay", "Staying the night"),
    ("weather", "Snow and roads"),
    ("help", "Help: phones and emergencies"),
    ("plan", "Plan the trip"),
    ("save-offline", "The Tokyo and Ueno Pocket Guides"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "this-winter": "Winter rules", "getting-there": "Ways in", "shuttle": "The shuttle", "from-tokyo": "From Tokyo",
    "example-day": "A day from Tokyo", "in-town": "In the town", "stay": "Staying", "weather": "Snow", "help": "Help", "plan": "Plan",
    "save-offline": "Pocket Guides", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "The visit in brief"),
    ("this-winter", "&#10052;&#65039;", "Winter rules", "19 Dec to 7 Mar"),
    ("getting-there", "&#128652;", "Ways in", "Shuttle, tour, taxi"),
    ("shuttle", "&#127915;", "The shuttle", "Book ahead"),
    ("from-tokyo", "&#128645;", "From Tokyo", "Tsubasa to Oishida"),
    ("example-day", "&#128339;", "A day from Tokyo", "Our example"),
    ("in-town", "&#9832;&#65039;", "In the town", "Baths and the falls"),
    ("weather", "&#127784;&#65039;", "Snow and roads", "Winter closures"),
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
<h2>Quick answer: Ginzan Onsen this winter</h2>
<ul>
<li><strong>Where:</strong> Ginzan Onsen, an old onsen town of wooden inns along a narrow river in Obanazawa, Yamagata Prefecture.</li>
<li><strong>The winter rules:</strong> from <strong>19 December 2026 to 7 March 2027</strong>, day visitors cannot drive or walk in. They park at <strong>Taisho Roman-kan</strong> and ride a <strong>booked shuttle</strong>, every 20 minutes from 9:00 to 18:00.</li>
<li><strong>Book ahead:</strong> shuttle tickets are sold online for a set time, by credit card, until 17:00 the day before. On the day, only if seats are left.</li>
<li><strong>From Tokyo:</strong> the Yamagata Shinkansen <strong>Tsubasa</strong> to <strong>Oishida</strong>, about three hours. From there, the association&rsquo;s own bus tour, a booked taxi, or the route bus and the shuttle.</li>
<li><strong>Evenings are busy:</strong> numbers are limited by time band, and visitors have waited up to three hours.</li>
<li><strong>In the town,</strong> walk on the river side of the street, away from snow falling off the roofs.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From the Ginzan Onsen association and JR East, checked 5 Dec 2026.</p>
</div>"""

WINTER = """<h2 id="this-winter">The winter rules 2026/27</h2>
<div class="ps-warn" role="note">
<strong class="h">Day visitors change to a booked shuttle at Taisho Roman-kan</strong>
<p><strong>From 19 December 2026 to 7 March 2027,</strong> the Ginzan Onsen association closes the town to day visitors&rsquo; cars. Park at <strong>Taisho Roman-kan</strong> and ride the shuttle bus, with a ticket for a set departure time. The dates may be extended if the snow lasts; the association will update its page in early February 2027.</p>
<p><strong>Route buses too:</strong> without an admission booking, you will be asked to get off at Taisho Roman-kan and change to the shuttle, even if the bus says Ginzan Onsen on the front.</p>
<p><strong>Do not walk</strong> between Taisho Roman-kan and the town in winter: the pavement is not cleared, snowbanks narrow the road by about 1 to 1.5 metres, and whiteouts happen.</p>
</div>
<ul>
<li><strong>Numbers are limited by time band.</strong> Waits are longer in the evening; the association says visitors have waited three hours.</li>
<li><strong>No way round it:</strong> the association says entry is not allowed just because it is night or no staff are present.</li>
<li><strong>Staying at an inn?</strong> The rules on this page are for day visitors. Ask your inn how to arrive.</li>
<li><strong>Follow the staff</strong> at Taisho Roman-kan and in the town, and keep your voice down.</li>
<li><strong>Unlicensed rides:</strong> the association warns about unlicensed paid transport. Check that a taxi or transfer is licensed before you pay.</li>
</ul>
""" + sources(["assoc"])

GETTING = """<h2 id="getting-there">Four ways in</h2>
<p>This winter there are four ways for a day visitor to reach the town. The station for Ginzan Onsen is <strong>Oishida</strong> on the Yamagata Shinkansen; the shuttle fares are round trips, by the time you go in (Ginzan Onsen association and Hanagasa Bus, checked 5 December 2026).</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Way</th><th>From</th><th>Ticket</th><th>Good to know</th></tr></thead>
<tbody>
<tr><td><strong>Your own car</strong>, then the <strong>shuttle</strong></td><td>Taisho Roman-kan, Obanazawa</td><td>Shuttle, round trip: <span class="ps-fare">700 to 1,200 yen booked ahead, 1,000 to 1,500 yen on the day</span>, by time band; children of elementary school age and under free, up to the number of adults</td><td>Every 20 minutes, 9:00 to 18:00 in, 9:10 to 19:30 back. Book online by 17:00 the day before</td></tr>
<tr><td><strong>Route bus</strong> (Ginzan line), then the <strong>shuttle</strong></td><td>Oishida Station</td><td>Route bus: <span class="ps-fare">1,000 yen one way</span> to the Ginzan Onsen stop, plus the shuttle ticket</td><td>Without an admission booking you change to the shuttle at Taisho Roman-kan. Check the bus times at Oishida Station or with Hanagasa Bus</td></tr>
<tr><td>The association&rsquo;s own <strong>bus tour</strong></td><td>Oishida Station, West Exit bus rotary</td><td>A tour ticket with admission arranged for priority entry, booked online</td><td>From 25 December 2026 to 7 March 2027: 14:30 and 16:10 from Oishida, about two hours in the town. Book by 17:00 the day before</td></tr>
<tr><td><strong>Booked taxi</strong> from one of three companies</td><td>Yamagata Airport, Oishida Station or central Obanazawa</td><td>The taxi fare, agreed with the company</td><td>Tell the company you want its booked ride to Ginzan Onsen; other taxis and unbooked rides are not covered</td></tr>
</tbody></table></div>
<ul>
<li><strong>The bus tour:</strong> 14:30 from Oishida, in the town at 15:10, back from Ginzanso at 17:20, at Oishida at 18:00. Or 16:10 from Oishida, in the town at 16:50, back at 19:00, at Oishida at 19:40. Meet 10 minutes before at the West Exit bus rotary. It goes from Oishida to Ginzanso without a change at Taisho Roman-kan; booking and card payment are online only.</li>
<li><strong>The three taxi companies:</strong> Tsubasa Taxi, Shinonome Taxi and Obanazawa Taxi (phone numbers under Help). Book by phone and agree the pick-up, the fare and the way back.</li>
<li><strong>By car:</strong> the association gives about 30 minutes from the Obanazawa interchange to Ginzan Onsen; this winter you stop at Taisho Roman-kan. Its page gives a map but not the parking details.</li>
<li><strong>The Japan Rail Pass</strong> covers JR&rsquo;s Shinkansen except the Nozomi and Mizuho, with some exceptions (JAPAN RAIL PASS official site). The route bus, the shuttle, the tour and the taxis are separate.</li>
</ul>
""" + sources(["assoc", "city", "jrp"])

SHUTTLE = """<h2 id="shuttle">Booking the shuttle</h2>
<ul>
<li><strong>Every time slot needs a ticket</strong> for a set departure time. Buy it online through the association&rsquo;s booking calendar, by <strong>credit card only</strong>, until <strong>17:00 the day before</strong> (Japan time); a small booking fee is added.</li>
<li><strong>When tickets go on sale:</strong> departures from 9:00 to 14:00 for the whole winter went on sale on 1 November 2026. Later departures go on sale month by month: January&rsquo;s on 1 December 2026, and 1 February to 7 March on 1 January 2027 (both at midnight, Japan time).</li>
<li><strong>On the day:</strong> the ticket machines at Taisho Roman-kan sell timed tickets only if seats are left.</li>
<li><strong>Times:</strong> into the town at :00, :20 and :40 past the hour, from 9:00 to 18:00; back at :10, :30 and :50, from 9:10 to 19:30.</li>
<li><strong>Coming back:</strong> you get priority on a return bus <strong>90 minutes</strong> after your outbound departure; the time is on your ticket. An earlier bus only if seats are free, and if you miss yours, the priority ends.</li>
<li><strong>Your group:</strong> people cannot be added to a booking; book again for them. Bath fees are not included.</li>
<li><strong>Booking from abroad:</strong> the association says the booking page can show the day before in some time zones. Check the event date and the Japan-time departure before you pay.</li>
</ul>
""" + sources(["assoc"])

FROMTOKYO = """<h2 id="from-tokyo">From Tokyo to Oishida</h2>
<p>The Yamagata Shinkansen <strong>Tsubasa</strong> runs from Tokyo to Yamagata and on to Shinjo, stopping at <strong>Oishida</strong>. On weekdays 11 Tsubasa run towards Shinjo and 13 back towards Tokyo; some run only on certain days. Some are coupled to a Yamabiko from Tokyo to Fukushima, where the two split: sit in the Tsubasa cars.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Train</th><th>Leaves</th><th>Arrives</th></tr></thead>
<tbody>
<tr><td>Tsubasa 121</td><td>Tokyo 6:12</td><td>Oishida 9:40</td></tr>
<tr><td>Tsubasa 123 (with Yamabiko 123 to Fukushima)</td><td>Tokyo 7:12</td><td>Oishida 10:29</td></tr>
<tr><td>Tsubasa 131 (with Yamabiko 131 to Fukushima)</td><td>Tokyo 9:24</td><td>Oishida 12:16</td></tr>
<tr><td>Tsubasa 150 (with Yamabiko 150 from Fukushima)</td><td>Oishida 15:32</td><td>Tokyo 18:48</td></tr>
<tr><td>Tsubasa 156 (with Yamabiko 156 from Fukushima)</td><td>Oishida 17:27</td><td>Tokyo 20:48</td></tr>
<tr><td>Tsubasa 158</td><td>Oishida 18:58</td><td>Tokyo 22:24</td></tr>
</tbody></table></div>
<p>Weekday times from JR East&rsquo;s timetable for December 2026; the timetable shows some days with different times, so check your date. Our <a href="/blog/ueno-station-guide?src=__SRCQ__">Ueno Station guide</a> has the Shinkansen platforms there.</p>
""".replace("__SRCQ__", SRCQ) + sources(["jre"])

DAY = """<h2 id="example-day">A day from Tokyo (our example)</h2>
<p>This is <strong>our own example</strong>, put together from the official times above, not an official plan. It uses the association&rsquo;s bus tour, which runs from 25 December 2026.</p>
<ol>
<li><strong>9:24</strong> Tsubasa 131 from Tokyo, <strong>12:16</strong> at Oishida (JR East&rsquo;s December timetable).</li>
<li><strong>14:30</strong> the association&rsquo;s bus tour from the West Exit bus rotary (be there 10 minutes before), <strong>15:10</strong> at Ginzanso.</li>
<li><strong>About two hours in the town:</strong> the river and the inns, the footbath, the Oyu, and Shirogane Falls at the top.</li>
<li><strong>17:20</strong> back from Ginzanso, <strong>18:00</strong> at Oishida.</li>
<li><strong>18:58</strong> Tsubasa 158, <strong>22:24</strong> at Tokyo.</li>
</ol>
<p>Before 25 December, or if the tour is full: a booked taxi from Oishida, or the route bus to Taisho Roman-kan and a shuttle ticket bought ahead.</p>
""" + sources(["jre", "assoc"])

INTOWN = """<h2 id="in-town">In the town: walking, baths, the falls</h2>
<ul>
<li><strong>Walk on the river side</strong> of the diamond-shaped tiles in the middle of the street. The building side is a danger zone for snow falling off the roofs.</li>
<li><strong>The Oyu</strong> (Kajika-yu), the town&rsquo;s public bath: 8:00 to 20:00, for a fee; free for children 12 and under and for guests staying in the town.</li>
<li><strong>Omokage-yu:</strong> a private family bath, 50 minutes per group, booked from 10:00 to 17:00 at Izakaya Choromatsu (<a href="tel:+81237282493">0237-28-2493</a>).</li>
<li><strong>Shirogane-yu</strong> is a newer public bath near Shirogane bridge, and the <strong>Waraku footbath</strong> by the river at the entrance of the town uses the spring water as it comes out of the ground. The association&rsquo;s pages do not give their hours.</li>
<li><strong>Shirogane Falls,</strong> a 22 metre waterfall, is at the top of the town; the walk there is about 0.8 km, about 20 minutes.</li>
<li><strong>The silver mine is closed in snow:</strong> the association says the tunnels cannot be entered from the first snow until Greenery Day (4 May), because the footing is poor.</li>
</ul>
""" + sources(["assoc"])

STAY = """<h2 id="stay">Staying the night</h2>
<p>The winter rules on the association&rsquo;s page are written for day visitors: the shuttle, the tour and the taxis. If you are staying at one of the inns, ask the inn how to get there and when to arrive. A night in the town also means the Oyu is free for you.</p>
""" + sources(["assoc"])

WEATHER = """<h2 id="weather">Snow and roads</h2>
<ul>
<li><strong>Deep snow:</strong> the association warns of snowstorms, whiteouts and icy roads, and of snowbanks that narrow the road.</li>
<li><strong>Roads closed in winter:</strong> Route 347 is closed in winter, and the association asks drivers never to use Prefectural Route 29 over the Seaburi pass from Murayama.</li>
<li><strong>Dress for snow:</strong> a warm coat, hat and gloves, and boots with grip for the snowy streets.</li>
<li><strong>Delays:</strong> Obanazawa city says snow can disrupt the bus timetables. Leave time for your train back.</li>
</ul>
""" + sources(["assoc", "city"])

HELP = """<h2 id="help">Help: phones and emergencies</h2>
<ul>
<li><strong>Ginzan Onsen information office:</strong> <a href="tel:+81237283933">0237-28-3933</a>.</li>
<li><strong>Route bus (Ginzan line):</strong> Hanagasa Bus, <a href="tel:+81237222206">0237-22-2206</a>.</li>
<li><strong>Booked taxis:</strong> Tsubasa Taxi <a href="tel:+81237361231">0237-36-1231</a>, Shinonome Taxi <a href="tel:+81237352525">0237-35-2525</a>, Obanazawa Taxi <a href="tel:+81237232525">0237-23-2525</a>.</li>
<li><strong>Emergencies:</strong> police <a href="tel:110">110</a>; fire and ambulance <a href="tel:119">119</a>. The Japan Visitor Hotline, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day in English, Chinese and Korean.</li>
</ul>
""" + sources(["assoc", "city", "jnto"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Leaving from Tokyo, our <a href="/blog/tokyo-station-guide?src=__SRCQ__">Tokyo Station guide</a> has the Shinkansen gates, and our <a href="/blog/ueno-station-guide?src=__SRCQ__">Ueno Station guide</a> the platforms there. Another snowy day out: the <a href="/blog/jigokudani-snow-monkey-park?src=__SRCQ__">Snow Monkey Park</a> from Nagano. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Tokyo and Ueno Pocket Guides: no app, works offline</h3>
<p>The Tsubasa leaves from Tokyo Station, and the Yamagata Shinkansen also stops at Ueno. Each Pocket Guide has the exits, the platforms, lockers and help on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/tokyo-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;margin:0 8px 8px 0;">Tokyo Station Pocket Guide</a>
<a class="ps-btn2" href="/ueno-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;margin:0 8px 8px 0;">Ueno Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 5 December 2026 against the Ginzan Onsen association, Obanazawa city, JR East, the JAPAN RAIL PASS official site and JNTO. Where an official page did not tell us something (the route bus times this winter, the parking at Taisho Roman-kan, the shuttle&rsquo;s journey time, the hours of Shirogane-yu and the footbath) we say so or leave it out instead of guessing. The only prices are the shuttle and route bus fares, with the date we checked them; the tour, taxi and bath prices change, and the official pages show them. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>5 Dec 2026:</strong> first version: the winter rules, four ways in, booking the shuttle, trains from Tokyo, an example day, the town, staying the night, snow and roads, and help.</li>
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
    + _card("Jigokudani Snow Monkey Park 2026/27", "The bathing snow monkeys from Nagano: this winter&rsquo;s bus ticket, the walk and the rules.", "/blog/jigokudani-snow-monkey-park", "Destination Guide")
    + _card("Ueno Station Guide 2026", "The Shinkansen platforms, exits, lockers and help.", "/blog/ueno-station-guide", "Station Guide")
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




GYG_Q = "ginzan onsen"
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Tours to Ginzan Onsen")
           .replace("__BLURB__", "Guided trips to Ginzan Onsen, as listed by our partner. This winter, check that the tour includes entry to the town (admission or the shuttle), the meeting point and the pick-up before you book.")
           .replace("__MORE__", "See more Ginzan Onsen tours")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w140's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Ginzan Onsen tours from Tokyo", "ginzan onsen tour from tokyo"),
             ("Ginzan Onsen tours from Yamagata", "ginzan onsen yamagata")]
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
    '<p>Ginzan Onsen is a small onsen town of wooden inns along a narrow river in the mountains of Yamagata, and in the snow it is one of the '
    'most photographed places in Japan. That has a cost: this winter the town is closed to day visitors&rsquo; cars, and getting in means a booked '
    'shuttle, the association&rsquo;s own bus tour or a booked taxi. This guide puts the official answers in one place: the winter rules, the four '
    'ways in, booking the shuttle, trains from Tokyo and the town itself, with a clear note where we could not confirm something.</p>',
    toc_html,
    QUICK,
    WINTER,
    GETTING,
    GYG_BOX,
    GYG_PICKS_ROW,
    SHUTTLE,
    FROMTOKYO,
    DAY,
    INTOWN,
    STAY,
    WEATHER,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>More snow in Japan?</strong> Our <a href="/blog/jigokudani-snow-monkey-park">Snow Monkey Park guide</a> is a day out from Nagano, '
    'and our <a href="/blog/japan-etiquette">Japanese etiquette guide</a> covers public baths and inns.\n</div>',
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "ginzan-night", 5 Dec 2026)
    __import__("hero_scene").scene("ginzan-night"),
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
for _bad in ("Hakone", "Romancecar", "Nagaden", "Yudanaka", "Zenko-ji", "Shibu", "Nara", "Osaka", "Kyoto", "kyoto-pocket", "kanazawa-pocket"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the Ginzan Onsen article: %r" % _bad)
# no prices in our own words (owner's rule), except the shuttle and route bus fares (D64), which sit only in
# <span class="ps-fare"> inside the getting-there table, said with their operators and checked date
_fares = re.findall(r'<span class="ps-fare">(.*?)</span>', _vis, re.S)
if len(_fares) != 2:
    die("expected the shuttle and route bus fares in the getting-there table, found %d" % len(_fares))
if "(Ginzan Onsen association and Hanagasa Bus, checked 5 December 2026)" not in _vis:
    die("the prices are not said with their operators and checked date (D64)")
_vis_nf = re.sub(r'<span class="ps-fare">.*?</span>', "", _vis, flags=re.S)
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_text_nf = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis_nf))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text_nf)
if _yen:
    die("a price in the body copy outside the two fares: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the note's rules and limits (ginzan-sources.md): said, not guessed
for _need in ("19 December 2026 to 7 March 2027", "Taisho Roman-kan", "Do not walk", "credit card only", "17:00 the day before",
              "only if seats are left", "90 minutes", "our own example", "even if the bus says Ginzan Onsen", "three hours",
              "river side", "falling off the roofs", "Route 347", "Greenery Day", "unlicensed", "early February 2027"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# not verified or prices kept off the page (ginzan-sources.md): tour, Tendo tour and bath prices, the booking fee, route bus
# times from the 2022 timetable, tripod or drone rules, tattoos
for _w in ("5,500", "9,800", "300 yen", "165", "12:35", "14:10", "15:55", "tripod", "drone", "tattoo", "journey takes"):
    if re.search(r"(?<![\d,])" + re.escape(_w), _text):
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
for _p in ("tokyo-pocket.html", "ueno-pocket.html", "japan.html", "japan-budget.html", "blog/tokyo-station-guide.html", "blog/ueno-station-guide.html",
           "blog/jigokudani-snow-monkey-park.html", "blog/hakuba.html", "blog/japan-etiquette.html", "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/jigokudani-snow-monkey-park" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Snow Monkey Park card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Ginzan Onsen: title card with wooden inns and lamps in the snow" width="680" height="340" loading="lazy">\n'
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
    """A dark title card in the style of the other route cards: the name, and inns with lit windows and lamps in the snow."""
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
    c0, c1 = (15, 15, 35), (58, 63, 114)
    for y in range(H * S):
        for x in range(W * S):
            t_ = min(1.0, max(0.0, (x / (W * S)) * 0.4 + (y / (H * S)) * 0.6))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t_) for i in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    d.text((44 * S, 62 * S), "Ginzan", font=ImageFont.truetype(fb, 50 * S), fill=(255, 255, 255))
    d.text((44 * S, 122 * S), "Onsen in winter", font=ImageFont.truetype(fb, 36 * S), fill=(255, 255, 255))
    d.text((46 * S, 182 * S), "Obanazawa, Yamagata", font=ImageFont.truetype(fb, 22 * S), fill=(220, 226, 246))
    d.text((46 * S, 224 * S), "Booked shuttle, trains, rules", font=ImageFont.truetype(fr, 19 * S), fill=(201, 209, 240))

    def R(box, c):
        d.rectangle(tuple(v * S for v in box), fill=c)

    def E(box, c):
        d.ellipse(tuple(v * S for v in box), fill=c)
    d.rectangle((380 * S, 300 * S, 680 * S, 340 * S), fill=(233, 237, 248))                     # snowy bank
    for x0, w, fl, wood in ((420, 110, 4, (104, 67, 48)), (540, 120, 3, (90, 58, 38))):        # two inns
        top = 300 - fl * 34
        R((x0, top, x0 + w, 300), wood)
        for f in range(fl):
            for k in range(4):
                gx = x0 + 8 + k * (w - 12) / 4
                R((gx, top + 8 + f * 34, gx + (w - 12) / 4 - 6, top + 24 + f * 34), (255, 207, 115))
        d.polygon([((x0 - 10) * S, (top + 2) * S), ((x0 + w / 2) * S, (top - 22) * S), ((x0 + w + 10) * S, (top + 2) * S)], fill=(242, 244, 251))
    for lx in (405, 532, 668):                                                                 # gas lamps
        E((lx - 16, 262, lx + 16, 294), (255, 217, 138, 80))
        R((lx - 1, 276, lx + 2, 302), (42, 42, 51))
        R((lx - 5, 268, lx + 5, 280), (255, 227, 160))
    for x, y in ((400, 60), (470, 40), (560, 70), (640, 36), (610, 120), (430, 120), (660, 150), (520, 100)):
        E((x - 3, y - 3, x + 3, y + 3), (255, 255, 255, 190))                               # falling snow
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-ginzan-link): a sentence before "Plan the trip" in the Snow Monkey Park and Hakuba articles, and
#      one before "Sources" in the Ueno Station guide. Checked before anything is written.
CALLOUT = ('<p class="ps-ginzan-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
           'font-size:0.92rem;margin:20px 0;">%s</p>')
LINK_A = '<a href="/blog/ginzan-onsen-winter?src=%s" style="color:#00C9A7;text-decoration:underline;">%s</a>'
LINKS = [
    ("jigokudani-snow-monkey-park.html", '<h2 id="plan">Plan the trip</h2>',
     CALLOUT % ("Another snowy onsen town: our " + LINK_A % ("monkey_ginzan", "Ginzan Onsen winter guide")
     + " has this winter&rsquo;s booked shuttle and the Tsubasa from Tokyo.") + "\n" + '<h2 id="plan">Plan the trip</h2>'),
    ("hakuba.html", '<h2 id="plan">Plan the trip</h2>',
     CALLOUT % ("Snow and an old onsen town: our " + LINK_A % ("hakuba_ginzan", "Ginzan Onsen winter guide")
     + " has the winter rules, the shuttle and the trains from Tokyo.") + "\n" + '<h2 id="plan">Plan the trip</h2>'),
    ("ueno-station-guide.html", '<h2 id="sources">Sources</h2>',
     CALLOUT % ("The Yamagata Shinkansen stops at Ueno. Our " + LINK_A % ("ueno_ginzan", "Ginzan Onsen winter guide")
     + " has the Tsubasa to Oishida and this winter&rsquo;s booked shuttle into the town.") + "\n" + '<h2 id="sources">Sources</h2>'),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-ginzan-link" in _txt:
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
    changed.append(_f + " (link to the Ginzan Onsen article)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
