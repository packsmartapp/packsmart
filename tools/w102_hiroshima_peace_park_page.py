#!/usr/bin/env python3
"""
Changed 1 Dec 2026 (owner): the tours and tickets box, its "Popular" row and its widget script are gone from this page;
in their place the Hiroshima food and sake tours box (tools/arigato_row.py box(), two photo cards, placement arigato-<page>).
w102: new page /blog/hiroshima-peace-park (30 Nov 2026). An article for the search "hiroshima peace park" (owner's
Keyword Planner export of 30 Nov 2026: 1K to 10K a month, no page of ours aimed at it): the visit itself, where the
Hiroshima Station guide (w95) covers getting there. The Peace Memorial Museum (hours, tickets, the WEB-ticket-only
slots, the audio guide, photos, lockers, how long), the memorials in the park, the Atomic Bomb Dome, the National Peace
Memorial Hall, the city's walking courses, the free volunteer walks, paper cranes, the 6 August ceremony, Orizuru Tower,
the tram stops for each part of the park, and the costs. Built from the Nagasaki generator (w101): same template,
helpers, tables, FAQ, related posts and the one Sources list; official sources are NAMED in plain text, never linked
(D59). No Pocket Guide of its own: it sends readers to the Hiroshima Station Pocket Guide.

Tone: a memorial and a museum about the atomic bombing. Plain, quiet wording; the history in the official sources' own
words; no "must-see" or "fun".

Run from the repo root:  python3 tools/w102_hiroshima_peace_park_page.py   (right after w101 in CLAUDE.md's order)
Then: w48 and w49 (the trip picker), w64, w88, w65, w66, w69, w75 (Packy, topic "hiroshima", starters "peacepark"),
w76, w77 (band, kind "beyond"), w79, w87, w92, w97 and w72 (see CLAUDE.md for the order). A card on /blog (this script),
none on Travel Essentials.

Facts: ONLY from docs/research/hiroshima-peace-sources.md (read 30 Nov 2026 from the museum, Hiroshima City, the
National Peace Memorial Hall, the Hiroshima Peace Culture Foundation, Dive! Hiroshima and Orizuru Tower) and the museum
and tram sections of docs/research/hiroshima-sources.md. Not confirmed, so the page says so or gives an action: the
Cenotaph register's current count, the lantern floating's organiser and registration, toilets and Wi-Fi in the open
park, a city walking order that names every memorial (ours is labelled as ours), the museum's re-entry rule.

Partner blocks (no Klook, hotels, car rental or Shinkansen box): a luggage storage callout with the owner's Hiroshima
link (the museum does not allow large bags; placement peace-park-luggage, same tracked link as the station guide), a
tours and tickets search for Hiroshima (placement gyg-hiroshima-peace-park, cmp ps-hiroshima-peace-park-gyg) with a
"Popular" row of two searches (Hiroshima peace walking tours; Hiroshima and Miyajima day trips; placement
gyg-hiroshima-peace-park-picks, cmp ps-hiroshima-peace-park-1 and -2) and the eSIM tiles (airalo-hiroshima-peace-park).
SafetyWing comes from w64.

Hero: no photo, a drawn scene (tools/hero_scene.py, kind "dome-dawn": the Atomic Bomb Dome by the river at dawn, quiet
colours, a pale sun). The blog card image public/images/hiroshima-peace-park-card-680.webp is drawn here with Pillow;
an existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/hiroshima-peace-park.html from the site template plus new body content.
  2. Makes public/images/hiroshima-peace-park-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Nagasaki day trip card.
  4. Adds the page to public/sitemap.xml.
The link to this page from the Hiroshima Station article (its museum section) is written by its own generator (w95). Aborts without writing anything if an expected anchor is missing.
"""
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import os, re, sys, json, html
from urllib.parse import quote

ROOT = os.getcwd()
BLOG = os.path.join(ROOT, "public", "blog")
SITEMAP = os.path.join(ROOT, "public", "sitemap.xml")
BLOGLIST = os.path.join(ROOT, "public", "blog.html")
TEMPLATE = os.path.join(BLOG, "japan-travel-packing-guide.html")
SLUG = "hiroshima-peace-park"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-11-30"
READ_MIN = 14   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_peace_park"   # ?src= on our own links from this page

TITLE = "Hiroshima Peace Memorial Park 2026: Museum Tickets, the Atomic Bomb Dome and What to See | PackSmart Blog"
H1 = "Hiroshima Peace Memorial Park 2026: Museum Tickets, the Atomic Bomb Dome and What to See"
DESC = ("Visiting the Hiroshima Peace Memorial Park: museum hours, tickets and the WEB-ticket slots, the Dome, the "
        "memorials, a walking order and the free guided walks.")
KEYWORDS = ("Hiroshima Peace Memorial Park, Hiroshima Peace Park, Hiroshima Peace Memorial Museum tickets, Atomic Bomb Dome, "
            "Children's Peace Monument, Cenotaph Hiroshima, Peace Memorial Hall, Hiroshima peace park walking tour, paper cranes Hiroshima")
CARD_IMG = "hiroshima-peace-park-card-680.webp"
CARD_TEXT = ("The museum's hours, tickets and WEB-ticket slots, the Atomic Bomb Dome and the memorials, a walking order "
             "and the free guided walks.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 30 November 2026; the URLs are in
#      docs/research/hiroshima-peace-sources.md and hiroshima-sources.md.
CHECKED = "Checked 30 November 2026."
_PM = "Hiroshima Peace Memorial Museum: "
_CY = "Hiroshima City: "
SRC = {
    "pmtop": _PM + "hours, days closed and admission",
    "pmweb": _PM + "WEB tickets and the early and late entry slots",
    "pmcrowd": _PM + "congestion, and the WEB ticket flyer",
    "pmguide": _PM + "Visitor Guide for the Main Building (PDF)",
    "pmaudio": _PM + "guide services and the audio guide",
    "pmrules": _PM + "visitor guidelines, accessibility and facilities",
    "pmvol": _PM + "Hiroshima Peace Volunteers",
    "pmaccess": _PM + "access",
    "hall": "Hiroshima National Peace Memorial Hall for the Atomic Bomb Victims: visiting, floor guide and questions",
    "pcf": "Hiroshima Peace Culture Foundation: guide to the cenotaphs and monuments in and around the park",
    "cydome": _CY + "the Atomic Bomb Dome",
    "cycranes": _CY + "offering paper cranes to the Children's Peace Monument",
    "cymap": _CY + "recommended walking courses (guide map, PDF)",
    "cycer": _CY + "Peace Memorial Ceremony, 6 August 2026",
    "cyrem": _CY + "Exhibit Facility for Atomic-Bombed Remnants",
    "dive": "Dive! Hiroshima (official tourism guide): Peace Memorial Park, the Atomic Bomb Dome and the Peace Bell",
    "hdmap": "Hiroden: route map and travel times",
    "hdfare": "Hiroden: tram fares",
    "orizuru": "HIROSHIMA ORIZURU TOWER: hours, tickets and questions",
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


airalo = block("airalo-japan").replace("airalo-japan", "airalo-hiroshima-peace-park")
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
    ("How much is the Hiroshima Peace Memorial Museum?",
     "200 yen for adults, 100 yen for high school students, and free for junior high school students and younger. Visitors 65 and over pay 100 yen with their passport. "
     "The park, the Atomic Bomb Dome (seen from outside) and the National Peace Memorial Hall are free."),
    ("What are the Peace Memorial Museum's opening hours?",
     "It opens at 7:30. It closes at 18:00 from December to February, 19:00 from March to July and September to November, and 20:00 in August (21:00 on 5 and 6 August). "
     "Last entry is 30 minutes before closing. It is closed on 30 and 31 December and in the middle of February (15 to 20 February 2027)."),
    ("Do I need to book the Hiroshima Peace Memorial Museum?",
     "Only for the early and late slots: from 7:30 to 8:30 and in the last part of the day only visitors with a WEB ticket can enter, and WEB tickets can sell out. "
     "In between, tickets are sold at the counter (8:30 to 16:30 from December to February). The museum is busiest from 11:00 to 15:00 and recommends buying online in advance."),
    ("How long do you need at the Hiroshima Peace Memorial Park?",
     "The museum's own guide gives about 30 minutes for the Main Building's suggested course and about 30 minutes for the East Building, so about an hour inside. "
     "The city's walking courses round the park take 30 minutes (with the Dome) or 40 minutes (adding the Peace Memorial Hall), not counting time in the museum or the Hall."),
    ("Can you go inside the Atomic Bomb Dome?",
     "No. Hiroshima City fenced it off in 1962 because of falling bricks, and entrance is prohibited. It can be seen from outside the fence at any time, and it is free. "
     "It has been a World Heritage site since 5 December 1996."),
    ("Can I take photos in the Hiroshima Peace Memorial Museum?",
     "Yes, for personal use without flash; tripods and selfie sticks are not allowed. The museum asks visitors to keep quiet and not to talk on the phone in the exhibition rooms."),
    ("Can I bring luggage to the Peace Memorial Museum?",
     "Large bags are not allowed in. The museum has 96 coin lockers on the 1st floor of the East Building (a 100-yen coin, returned), up to a few super-large ones about 120 cm tall. "
     "With a big suitcase, leave it at Hiroshima Station or a luggage service first."),
    ("Are there free guided tours of the Peace Park?",
     "Yes. Hiroshima Peace Volunteers lead free walks in English from the museum at 10:45 and 14:00, about 1 to 1.5 hours, up to 10 people, first come first served; check in at their desk "
     "on the East Building's 1st floor 15 minutes before. No walks in July, August and September, on Heat Stroke Alert days, 1 to 3 January, 6 August and 29 December."),
    ("Can I leave paper cranes at the Children's Peace Monument?",
     "Yes: \"Everyone is free to make offerings of folded paper cranes to the Children's Peace Monument.\" Tie them in bundles with strong string, ideally within 150 cm long and 25 cm wide. "
     "You can also post them to Hiroshima City, which places them for you; for more than 10,000 cranes, contact the city first."),
    ("Can visitors attend the Peace Memorial Ceremony on 6 August?",
     "Yes, the ceremony is open to the public, from 8:00 to 8:50 in front of the Cenotaph, with a minute of silent prayer at 8:15. In 2026 about 1,200 seats were for the general public, "
     "and the park was restricted from 5:00 to 9:00 with bag checks and metal detectors."),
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
    "about": [{"@type": "TouristAttraction", "name": "Hiroshima Peace Memorial Park"}, {"@type": "City", "name": "Hiroshima"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Hiroshima Peace Memorial Park", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)



TOC = [
    ("quick", "Quick answer: tickets, hours, how long"),
    ("museum", "The Peace Memorial Museum"),
    ("inside", "Inside the museum: audio guide, photos, bags"),
    ("memorials", "The memorials in the park"),
    ("dome", "The Atomic Bomb Dome"),
    ("hall", "The National Peace Memorial Hall"),
    ("walk", "A walking order, and how long"),
    ("guides", "Free guided walks"),
    ("cranes", "Paper cranes"),
    ("august6", "6 August: the Peace Memorial Ceremony"),
    ("orizuru", "Orizuru Tower, next to the Dome"),
    ("getting-there", "Getting there: the tram stops"),
    ("costs", "What it costs: the trip planner"),
    ("save-offline", "The Hiroshima Pocket Guide"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "museum": "Museum", "inside": "Inside", "memorials": "Memorials", "dome": "The Dome",
    "hall": "Memorial Hall", "walk": "Walking order", "guides": "Guided walks", "cranes": "Paper cranes",
    "august6": "6 August", "orizuru": "Orizuru Tower", "getting-there": "Getting there", "costs": "Costs",
    "save-offline": "Pocket Guide", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Tickets, hours"),
    ("museum", "&#127979;", "Museum", "200 yen, WEB slots"),
    ("memorials", "&#128330;&#65039;", "Memorials", "Cenotaph, Children's"),
    ("dome", "&#127963;&#65039;", "The Dome", "Seen from outside"),
    ("walk", "&#128694;", "Walking order", "30 to 40 minutes"),
    ("guides", "&#128101;", "Guided walks", "Free, 10:45 and 14:00"),
    ("cranes", "&#128038;", "Paper cranes", "How to offer them"),
    ("getting-there", "&#128651;", "Getting there", "Tram stops"),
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
<h2>Quick answer: visiting the Peace Memorial Park</h2>
<ul>
<li><strong>The park</strong> is open all year round and free, and so is the National Peace Memorial Hall. The Atomic Bomb Dome is seen from outside its fence, at any time.</li>
<li><strong>The museum:</strong> <strong>200 yen</strong> adult, 100 yen high school, free for younger; 65 and over 100 yen with a passport. Opens <strong>7:30</strong>; closes 18:00 in winter, 19:00 most of the year, 20:00 in August.</li>
<li><strong>WEB tickets:</strong> from 7:30 to 8:30 and in the last part of the day <strong>only WEB-ticket holders can enter</strong>. Busiest 11:00 to 15:00.</li>
<li><strong>How long:</strong> about an hour in the museum (the museum&rsquo;s own two 30-minute courses), plus 30 to 40 minutes on the city&rsquo;s walk round the park.</li>
<li><strong>Big bags</strong> are not allowed in the museum; it has coin lockers.</li>
<li><strong>Getting there:</strong> the tram from Hiroshima Station, 240 yen, to <strong>Genbaku Dome-mae</strong> (the Dome) or Hondori / Peace Memorial Park East.</li>
<li><strong>Free guided walk</strong> in English from the museum at 10:45 and 14:00 (not July to September).</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From the museum, Hiroshima City, the Peace Memorial Hall and Hiroden, checked 30 Nov 2026. Hours change, so check them for your date.</p>
</div>"""

MUSEUM = """<h2 id="museum">The Peace Memorial Museum</h2>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Months</th><th>Open</th><th>WEB ticket only</th><th>Ticket counter</th></tr></thead>
<tbody>
<tr><td><strong>December to February</strong></td><td>7:30 to 18:00</td><td>7:30 to 8:30 and 16:30 to 18:00</td><td>8:30 to 16:30</td></tr>
<tr><td><strong>March to July, September to November</strong></td><td>7:30 to 19:00</td><td>7:30 to 8:30 and 17:30 to 19:00</td><td>8:30 to 17:30</td></tr>
<tr><td><strong>August</strong></td><td>7:30 to 20:00 (to 21:00 on 5 and 6 August)</td><td>7:30 to 8:30 and 18:30 to 20:00</td><td>8:30 to 18:30</td></tr>
</tbody></table></div>
<ul>
<li><strong>Last entry</strong> is 30 minutes before closing.</li>
<li><strong>Closed:</strong> 30 and 31 December, and in the middle of February; the next closure, to change the exhibition, is 15 to 20 February 2027.</li>
<li><strong>Admission:</strong> adults 200 yen (groups of 30 or more 160 yen), high school students 100 yen, junior high school students and younger free. &ldquo;Visitors 65 years and older can enter the museum for 100 yen by showing their passport.&rdquo;</li>
<li><strong>WEB tickets:</strong> in the early and late slots only visitors with a WEB ticket can enter, and &ldquo;WEB tickets may be sold out before the last entry&rdquo;. Buy them on the museum&rsquo;s own site.</li>
<li><strong>Crowds:</strong> &ldquo;Most crowded hours 11:00 15:00&rdquo;, and busiest in cherry blossom season, the spring holidays, school-trip seasons, 5 and 6 August and Obon. The museum may limit entry when it is busy, so you may have to wait even with a WEB ticket.</li>
<li><strong>Two buildings:</strong> you enter by the East Building (its 1st floor and basement are free: information, shop, ticket counter, the Visitor&rsquo;s Lounge); the permanent exhibition is on its 2nd and 3rd floors and in the Main Building, reached by a corridor from the 3rd floor.</li>
</ul>
""" + sources(["pmtop", "pmweb", "pmcrowd", "pmrules"], "Hours change, so check the museum.")

INSIDE = """<h2 id="inside">Inside the museum: audio guide, photos, bags</h2>
<ul>
<li><strong>How long:</strong> the museum&rsquo;s visitor guide suggests starting in the East Building (escalator to the 3rd floor), then the Main Building, &ldquo;about 500 items&rdquo;: &ldquo;Approx. 30 minutes&rdquo; for its suggested course, and &ldquo;Approx. 30 minutes&rdquo; for the East Building &ldquo;if time allows&rdquo;.</li>
<li><strong>Audio guide:</strong> <strong>500 yen</strong>, about 70 minutes, in 15 languages including English, Chinese, Korean, French, Spanish and German; rent it on the East Building&rsquo;s 1st floor.</li>
<li><strong>Photos:</strong> &ldquo;Video and photography without flash is allowed for personal purposes&rdquo;; &ldquo;tripods and selfie sticks are not allowed&rdquo;.</li>
<li><strong>Manners:</strong> &ldquo;Please keep quiet&rdquo;, no phone calls in the exhibition rooms, and eat and drink only in the Visitor&rsquo;s Lounge. No smoking anywhere in the park or the museum.</li>
<li><strong>Bags:</strong> &ldquo;Large bags are not allowed into the Museum.&rdquo; There are 96 coin lockers on the East Building&rsquo;s 1st floor (a 100-yen coin, returned), from small to a few &ldquo;super-large&rdquo; ones about 120 cm tall. No staffed cloakroom is mentioned, so with a suitcase leave it at the station first.</li>
<li><strong>Access:</strong> 6 wheelchairs and 4 strollers to borrow free at the information counter; lifts; priority entry for visitors with disabilities, expectant mothers and visitors with preschool children (ask staff at the entrance). Free Wi-Fi in the museum.</li>
<li><strong>Food:</strong> the Visitor&rsquo;s Lounge on the East Building&rsquo;s 1st floor (light meals, drinks, open to everyone).</li>
</ul>
__BAGS__
""" + sources(["pmguide", "pmaudio", "pmrules"])

MEMORIALS = """<h2 id="memorials">The memorials in the park</h2>
<p>The park, about 122,100 m&sup2;, was built near the hypocentre on what was the Nakajima District, before the bombing &ldquo;the political, administrative and commercial center&rdquo; of Hiroshima, where about 6,500 people lived. It was completed in 1954 to a design by a team including Kenzo Tange. Over 60 memorials and sites stand in and around it; these are the main ones.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Memorial</th><th>What it is</th></tr></thead>
<tbody>
<tr><td><strong>Cenotaph for the A-bomb Victims</strong></td><td>An arch &ldquo;in part because of the desire to shelter the souls of the victims from the elements&rdquo;. Inscribed &ldquo;Let all the souls here rest in peace; For we shall not repeat the evil.&rdquo; The stone chest holds the register of the names of those who died, &ldquo;regardless of nationality&rdquo;.</td></tr>
<tr><td><strong>Flame of Peace</strong></td><td>Lit on 1 August 1964, to burn &ldquo;until the day when all such weapons shall have disappeared from the earth&rdquo;. Its base suggests two hands with the palms turned up to the sky.</td></tr>
<tr><td><strong>Children&rsquo;s Peace Monument</strong></td><td>Built in 1958 after the death of Sadako Sasaki, who was two when the bomb fell and died of leukaemia in 1955: a girl holding up a golden crane. &ldquo;This is our cry. This is our prayer.&rdquo; About 10 million paper cranes are offered here each year.</td></tr>
<tr><td><strong>Peace Bell</strong></td><td>A bell with a world map without borders. Dive! Hiroshima says visitors can ring it: &ldquo;Anyone who visits can ring it&rdquo;.</td></tr>
<tr><td><strong>Atomic Bomb Memorial Mound</strong></td><td>&ldquo;The vault lies under the mound and contains the ashes of roughly 70,000 victims&rdquo;, people whose families had all died or who could not be identified.</td></tr>
<tr><td><strong>Peace Clock Tower</strong></td><td>By the Dome; its chime sounds every day at 8:15, the time of the bombing.</td></tr>
<tr><td><strong>Gates of Peace</strong></td><td>Ten glass gates on the north side of Peace Boulevard with the word &ldquo;peace&rdquo; in 49 languages, lit at night.</td></tr>
<tr><td><strong>The hypocentre</strong></td><td>Just outside the park, above Shima Hospital: the bomb &ldquo;exploded at an altitude of 600 meters&rdquo;.</td></tr>
</tbody></table></div>
<p>Also in the park: the <strong>Rest House</strong>, a former kimono shop 170 m from the hypocentre, now with the tourist information centre, and the <strong>Exhibit Facility for Atomic-Bombed Remnants</strong>, where the ruins of the Nakajima district are shown where they were found (free; hours as the Memorial Hall).</p>
""" + sources(["pcf", "cycranes", "dive", "cyrem"])

DOME = """<h2 id="dome">The Atomic Bomb Dome</h2>
<ul>
<li><strong>What it was:</strong> built in 1915 as the Hiroshima Prefectural Commercial Exhibition Hall. The bomb exploded about 160 m from it; &ldquo;as the blast struck from almost directly above, the building&rsquo;s central part miraculously withstood the impact. Everyone working in the building at the time perished instantly&rdquo; (Hiroshima City).</li>
<li><strong>World Heritage</strong> since 5 December 1996, as the &ldquo;Hiroshima Peace Memorial (Genbaku Dome)&rdquo;.</li>
<li><strong>You cannot go in:</strong> falling bricks &ldquo;had made the vicinity dangerous. A fence was built around it in 1962, and entrance was prohibited.&rdquo; It &ldquo;can be viewed from outside the fence at any time&rdquo;, free.</li>
<li><strong>What to look for:</strong> the city points out the surviving cast-iron spiral staircase on the south side of the courtyard and the holes left for the beams.</li>
<li><strong>Getting there:</strong> tram 2 or 6 to <strong>Genbaku Dome-mae</strong>, a minute&rsquo;s walk.</li>
</ul>
""" + sources(["cydome", "dive"])

HALL = """<h2 id="hall">The National Peace Memorial Hall</h2>
<p>A national memorial to the victims, near the west end of the Motoyasu-bashi Bridge, about 180 m from the museum. Where the museum shows the bombing through objects, the Hall &ldquo;primarily uses the thoughts and words of the victims&rdquo;.</p>
<ul>
<li><strong>Free</strong>; open 8:30 to 18:00 (to 17:00 from December to February, to 19:00 in August, to 20:00 on 5 and 6 August); closed 30 and 31 December.</li>
<li><strong>Inside:</strong> the Hall of Remembrance, a 360&deg; panorama of the city after the bombing as seen from the hypocentre, made of about 140,000 tiles, &ldquo;the number of those estimated to have passed away by the end of 1945&rdquo;, &ldquo;a place for quiet reflection&rdquo;; the names and portraits of victims; memoirs and testimony videos in over 20 languages.</li>
<li><strong>Practical:</strong> 12 coin lockers (100 yen, returned), three wheelchairs, water coolers; no food or vending machines.</li>
</ul>
""" + sources(["hall"])

WALK = """<h2 id="walk">A walking order, and how long</h2>
<p>Hiroshima City publishes walking courses that start and end at the museum. The times include walking, finding the A-bombed trees and reading the plaques, but not time inside the museum or the Hall.</p>
<ul>
<li><strong>30 minutes (course A):</strong> the museum, the Cenotaph, the Rest House, Motoyasu-bashi Bridge, the hypocentre, the Atomic Bomb Dome, and back over the bridge to the museum.</li>
<li><strong>40 minutes (course B):</strong> the same, with the National Peace Memorial Hall after the Cenotaph.</li>
<li>Longer courses (70 minutes to 4 hours) add the Honkawa Elementary School Peace Museum, Aioi Bridge and the castle area. The map is free at the museum and the city&rsquo;s tourist information centres.</li>
</ul>
<p><strong>Our suggestion</strong> for the memorials the city&rsquo;s short courses do not name: from the Cenotaph walk north past the Flame of Peace to the Children&rsquo;s Peace Monument, the Peace Bell and the Memorial Mound, then on to the Dome. This order is ours, not the city&rsquo;s.</p>
<p><strong>A day&rsquo;s shape:</strong> the museum early (a WEB ticket from 7:30, before the 11:00 to 15:00 rush), then the park on foot. In Miyajima the same day? The tram from Genbaku Dome-mae runs on to the ferry; see our <a href="/blog/hiroshima-to-miyajima">Hiroshima to Miyajima guide</a>.</p>
""" + sources(["cymap", "pmcrowd"])

GUIDES = """<h2 id="guides">Free guided walks</h2>
<ul>
<li><strong>Hiroshima Peace Volunteers</strong> lead free walks in English round the monuments, from the museum: <strong>10:45 to 12:15</strong> and <strong>14:00 to 15:30</strong>, up to 10 people, first come first served. &ldquo;Advance reservations are NOT accepted.&rdquo;</li>
<li><strong>How to join:</strong> check in at the Peace Volunteers&rsquo; desk near the information desk on the East Building&rsquo;s 1st floor, from 15 minutes before. You do not need a museum ticket for the park walk, and you can leave it at any point.</li>
<li><strong>Not offered</strong> &ldquo;in July, August, and September, or on days when a Heat Stroke Alert is issued&rdquo;, on 1 to 3 January, 6 August and 29 December, and in bad weather.</li>
<li><strong>Inside the museum</strong> guided tours are suspended for now: use the audio guide.</li>
</ul>
""" + sources(["pmvol"])

CRANES = """<h2 id="cranes">Paper cranes</h2>
<ul>
<li>&ldquo;Everyone is free to make offerings of folded paper cranes to the Children&rsquo;s Peace Monument in Peace Memorial Park.&rdquo; They hang in the booths behind the monument.</li>
<li><strong>How:</strong> &ldquo;Please be sure to tie the strings of cranes in bundles&rdquo;, with strong string, ideally within 150 cm long and 25 cm wide. Any paper works, even wrapping paper. You can add a strip of paper with your name and a message.</li>
<li><strong>By post:</strong> Hiroshima City places posted cranes for you, but not on a date you choose, and you pay the postage. For more than 10,000 cranes, contact the city first.</li>
<li><strong>What happens to them:</strong> when the booths are full the city stores them, gives some to groups that reuse them, and some are recycled into paper sold at the Rest House and Orizuru Tower.</li>
<li>Orizuru Tower does not take cranes you bring; it has its own paper for its crane wall (see below).</li>
</ul>
""" + sources(["cycranes", "dive", "orizuru"])

AUG6 = """<h2 id="august6">6 August: the Peace Memorial Ceremony</h2>
<ul>
<li>Hiroshima City holds the ceremony every year in front of the Cenotaph, <strong>8:00 to 8:50</strong>. At 8:15 &ldquo;the Peace Bell rings, sirens sound all over the city, and for one minute&rdquo; there is silent prayer. &ldquo;The ceremony is open to the public.&rdquo;</li>
<li><strong>Seats:</strong> in 2026 about 1,200 were for the general public, closed once full; an indoor broadcast was held at the International Conference Center next door.</li>
<li><strong>Restrictions</strong> (2026): from 5:00 to 9:00 the park was restricted, with bag checks and metal detectors from 6:00; no banners, loud objects or drones. The city asks visitors to be considerate of survivors and families.</li>
<li><strong>That evening:</strong> Dive! Hiroshima describes a lantern floating on the Motoyasu River across from the Dome, open to anyone who registers. The organiser and how to register were not on the official pages we read.</li>
<li>The museum stays open later on 5 and 6 August, and the park walks do not run on 6 August.</li>
</ul>
""" + sources(["cycer", "dive", "pmtop", "pmvol"])

ORIZURU = """<h2 id="orizuru">Orizuru Tower, next to the Dome</h2>
<p>A private building just east of the Dome with a rooftop wooden deck: &ldquo;On clear sunny days, visitors can expect panoramic views of Peace Memorial Park and the Atomic Bomb Dome&rdquo;. On the 12th floor you fold a crane from the tower&rsquo;s own paper and drop it into its crane wall.</p>
<ul>
<li><strong>Hours:</strong> 10:00 to 18:00, tickets until 30 minutes before. Closed 12 and 13 January 2027.</li>
<li><strong>Tickets:</strong> adult (18 and over) <strong>2,200 yen</strong>, 12 to 17 1,400 yen, 6 to 11 900 yen; the crane wall 100 yen more. Part of the sales goes to preserving the Dome, the tower says.</li>
<li>No outside food or drink; large luggage may be refused (coin lockers at the gate). Cards at the ticket counter, not the machines.</li>
</ul>
""" + sources(["orizuru"])

GETTING = """<h2 id="getting-there">Getting there: the tram stops</h2>
<ul>
<li><strong>Genbaku Dome-mae</strong> (trams 2 and 6): the Dome and Orizuru Tower, a minute&rsquo;s walk; the museum about 10 minutes on foot.</li>
<li><strong>Hondori</strong>, also named &ldquo;Peace Memorial Park East&rdquo; (tram 1): the Memorial Hall about 5 minutes on foot.</li>
<li><strong>Fukuro-machi</strong> (tram 1): the museum&rsquo;s own suggestion for its entrance.</li>
<li><strong>From Hiroshima Station:</strong> about 13 minutes&rsquo; riding to Genbaku Dome-mae, a flat <strong>240 yen</strong>. The tram, the bus and the station itself are in our <a href="/blog/hiroshima-station-guide#trams">Hiroshima Station guide</a>.</li>
<li><strong>No parking</strong> for the public at the park, the museum or the Hall.</li>
</ul>
""" + sources(["pmaccess", "hall", "dive", "hdmap", "hdfare"])

COSTS = """<h2 id="costs">What it costs: the trip planner</h2>
<p>The official prices on this page, checked on 30 November 2026: the museum, 200 yen (100 yen high school, free younger); the audio guide, 500 yen; the park, the Dome and the Memorial Hall, free; the tram, 240 yen a ride; Orizuru Tower, 2,200 yen. The free volunteer walks cost nothing.</p>
<p>To see the whole trip in one place, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises your trip from official prices where they exist, including a Miyajima day trip.</p>
""".replace("__SRCQ__", SRCQ)

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Hiroshima Pocket Guide: no app, works offline</h3>
<p>Which side of the station, the tram to the Dome and the Peace Park, the Shinkansen and the JR Pass, the airport bus and luggage, on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/hiroshima-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Hiroshima Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 30 November 2026 against the Hiroshima Peace Memorial Museum, Hiroshima City, the Hiroshima National Peace Memorial Hall for the Atomic Bomb Victims, the Hiroshima Peace Culture Foundation, Dive! Hiroshima, Hiroden and Orizuru Tower. The history is given in the official sources&rsquo; own words. Where an official page did not tell us something (the Cenotaph register&rsquo;s current count, the lantern floating&rsquo;s organiser, toilets and Wi-Fi in the open park, the museum&rsquo;s re-entry rule) we say so instead of guessing, and the walking order for the memorials the city&rsquo;s short courses leave out is marked as ours. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>30 Nov 2026:</strong> first version: the museum, inside the museum, the memorials, the Dome, the Memorial Hall, a walking order, the free guided walks, paper cranes, 6 August, Orizuru Tower, getting there and the costs.</li>
</ul>
</div>"""

CTA = """<div class="cta-box">
            <h3>Planning the rest of Japan?</h3>
            <p>Use PackSmart to create your personalized Japan packing list with smart recommendations based on your travel dates and destinations.</p>
            <a href="https://www.packsmartapp.com/#plan">Start Your Packing List</a>
        </div>"""

# ---- luggage storage callout: the owner's Hiroshima tracked link (as the station guide, w95), its own placement
BAGS_P = ('<p data-ps-placement="peace-park-luggage" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">'
          '&#129523; Coming with a suitcase? <a href="https://radicalstorage.tpo.lu/8qZibGHV" target="_blank" rel="nofollow noopener sponsored" style="color:#00C9A7;text-decoration:underline;">Store your bags in Hiroshima</a> (partner link) and visit the museum hands-free.</p>')
INSIDE = INSIDE.replace("__BAGS__", BAGS_P)


def _card(title, text, slug, tag):
    return ('        <div class="related-card">\n            <div class="related-card-body">\n                <h4>%s</h4>\n                <p>%s</p>\n'
            '                <a href="https://www.packsmartapp.com%s">Read More <span class="related-arrow">&rarr;</span></a>\n                <div class="related-tag">%s</div>\n            </div>\n        </div>\n') % (title, text, slug, tag)


RELATED = ('<div class="related-posts">\n    <h3>Related Guides</h3>\n    <div class="related-grid">\n'
    + _card("Hiroshima Station Guide 2026", "Which side of the station, the tram to the Peace Park, the Shinkansen and the JR Pass, the airport bus and lockers.", "/blog/hiroshima-station-guide", "Station Guide")
    + _card("Hiroshima to Miyajima 2026", "The ferries side by side, the visitor tax, the floating torii and the last boats back.", "/blog/hiroshima-to-miyajima", "Destination Guide")
    + _card("Osaka to Hiroshima 2026", "Shinkansen times, the JR Pass on Nozomi and Mizuho, and a day trip or a night in Hiroshima.", "/blog/osaka-to-hiroshima", "Route Guide")
    + '    </div>\n</div>')


# ---- GetYourGuide box: tours and tickets for a search on Hiroshima (partner D7IXONS, its own cmp so clicks can be told apart).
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

GYG_Q = "hiroshima"
GYG_CMP = "ps-hiroshima-peace-park-gyg"
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-hiroshima-peace-park").replace("__HEAD__", "Tours and tickets in Hiroshima")
           .replace("__BLURB__", "Popular tours and tickets in Hiroshima, as listed by our partner. Check what is included, and the meeting point, before you book.")
           .replace("__MORE__", "See more tours and tickets in Hiroshima")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", "Hiroshima").replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w98's and w99's rows): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-hiroshima-peace-park-picks"
GYG_PICKS = [("Hiroshima peace walking tours", "hiroshima peace memorial park walking tour"),
             ("Hiroshima and Miyajima day trips", "hiroshima and miyajima day trip")]
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">Sightseeing tours</strong> (partner link): %s</p>') % (
    GYG_PICKS_PID, " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-hiroshima-peace-park-%d" % (quote(q), GYG_PARTNER, n)), lab)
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
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published November 30, 2026 · Last updated November 2026 · Facts checked 30 Nov 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    WARN_CSS,
    '<p>At 8:15 on 6 August 1945 an atomic bomb exploded over Hiroshima. The Peace Memorial Park was built near the hypocentre, '
    'with the Peace Memorial Museum, the Cenotaph and the ruined Atomic Bomb Dome across the river. This guide is for planning a visit: '
    'the museum\'s hours and tickets, what is where in the park, how long it takes, and the free guided walks, from the official sources, with a clear note where we could not confirm something.</p>',
    toc_html,
    QUICK,
    MUSEUM,
    INSIDE,
    MEMORIALS,
    DOME,
    HALL,
    WALK,
    GUIDES,
    CRANES,
    AUG6,
    __import__('arigato_row').box('arigato-hiroshima-peace-park'),
    GYG_PICKS_ROW,   # sightseeing the food tour partner does not sell (owner, 1 Dec 2026)   # the Hiroshima food and sake tours box, in place of the tours and tickets box (owner, 1 Dec 2026)
    ORIZURU,
    GETTING,
    airalo,
    COSTS,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Planning more of Hiroshima?</strong> Our <a href="/blog/hiroshima-to-miyajima">Hiroshima to Miyajima guide</a> has the ferries and the floating torii, '
    'and our <a href="/blog/osaka-to-hiroshima">Osaka to Hiroshima guide</a> the Shinkansen.\n</div>',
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
           'read on 30 November 2026. Timetables, fares and opening hours change, so check them for your date.</p>\n'
           + '<details class="ps-srcbox"><summary>Show all %d official sources</summary>\n<ul class="ps-sources">\n' % len(_src_keys)
           + "".join("<li>%s</li>\n" % esc(SRC[k]) for k in _src_keys) + "</ul></details>")
_faq = BODY.index('<h2 id="faq">')
BODY = BODY[:_faq] + SOURCES + "\n\n" + BODY[_faq:]

# hero button: a quiet way to the Hakata Pocket Guide from the top of the article (as w96, w99, w100, w101)
HERO_CTA = ('        <div style="margin:48px 0 0;text-align:center;">'
            '<a href="#save-offline" onclick="try{window.gtag&&gtag(\'event\',\'pocket_prompt\',{event_category:\'engagement\',action:\'open_hero\',page_path:location.pathname});}catch(e){}" '
            'style="display:inline-flex;align-items:center;gap:12px;background:#00C9A7;color:#0f0f23;text-align:left;padding:12px 14px 12px 20px;width:340px;max-width:100%;box-sizing:border-box;border-radius:12px;text-decoration:none;min-height:44px;box-shadow:0 6px 18px rgba(0,0,0,.28);line-height:1.2;">'
            '<span style="flex:1;min-width:0;text-align:left;">'
            '<span style="display:block;font-weight:700;font-size:0.8rem;opacity:0.8;">Save to your phone</span>'
            '<span style="display:block;font-weight:800;font-size:1.05rem;margin-top:2px;">Hiroshima Station Pocket Guide</span>'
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
    # (no tours and tickets widget here since 1 Dec 2026: the Hiroshima tours box needs no script)
    ld(ld_faq),
    "</head>",
    "<body>",
    "\n".join(t[NAV0:NAV1 + 1]),
    "",
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, 30 Nov 2026)
    __import__("hero_scene").scene("dome-dawn"),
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
for _dom, _nm in (("p.sakuramobile.jp", "Sakura_Mobile"), ("japan-bullettrain.com", "Japan_Bullet_Train"), ("klook.tpo.lu", "Klook")):
    if "'%s'" % _dom not in page:
        page = page.replace("'klook.tpx.li': 'Klook',", "'%s': '%s',\n        'klook.tpx.li': 'Klook'," % (_dom, _nm), 1)
    if "'%s'" % _dom not in page:
        die("could not add %s to the affiliate click map" % _dom)


for _bad in ("Sapporo", "sapporo-pocket", "Odori", "Chitose", "Narita", "Haneda", "Kannawa", "Jigoku", "Gunkanjima", "Hakata"):
    if re.search(r"\b%s\b" % re.escape(_bad), re.sub(r"<script[^>]*>.*?</script>", "", BODY, flags=re.S)):
        die("leftover text from another guide in the Peace Park article: %r" % _bad)
if re.search(r"__[A-Z][A-Z_]+__", page):
    die("placeholder left in the page: %r" % re.search(r"__[A-Z][A-Z_]+__", page).group(0))
# every partner link on the page sends the referrer and is labelled sponsored (w72 checks this too)
for _a in re.findall(r'<a [^>]*href="https?://(?:www\.)?(?:japan-bullettrain\.com|getyourguide\.com|[a-z.]*airalo|airalo\.tpx\.li|[a-z.]*tpx\.li|[a-z.]*tpo\.lu)[^"]*"[^>]*>', page):
    _rel = re.search(r'rel="([^"]*)"', _a)
    if not _rel or not {"nofollow", "noopener", "sponsored"} <= set(_rel.group(1).split()) or "noreferrer" in _rel.group(1):
        die("partner link without rel=\"nofollow noopener sponsored\": %s" % _a[:160])
for _pid in ("arigato-hiroshima-peace-park", "gyg-hiroshima-peace-park-picks", "airalo-hiroshima-peace-park", "peace-park-luggage"):
    if page.count('data-ps-placement="%s"' % _pid) != 1:
        die("placement %s not on the page exactly once" % _pid)
PUB = os.path.join(ROOT, "public")
for _p in ("hiroshima-pocket.html", "blog/hiroshima-station-guide.html", "blog/hiroshima-to-miyajima.html", "blog/osaka-to-hiroshima.html", "japan-budget.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)


# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/nagasaki-day-trip" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Nagasaki day trip card (anchor for the new card) was not found: run w101 first")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Hiroshima Peace Memorial Park: title card with the Atomic Bomb Dome at dawn" width="680" height="340" loading="lazy">\n'
            '            <div class="blog-card-body">\n'
            '                <span class="tag">Destination Guide</span>\n'
            '                <h2>%s</h2>\n'
            '                <p>%s</p>\n'
            '                <span class="meta">November 30, 2026 &middot; %d min read</span>\n'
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
    """A plain dark title card in the style of the other route cards: a name and the Atomic Bomb Dome at dawn."""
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
    c0, c1 = (15, 15, 35), (30, 64, 175)
    for y in range(H * S):
        for x in range(W * S):
            t_ = min(1.0, max(0.0, (x / (W * S)) * 0.55 + (y / (H * S)) * 0.45))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t_) for i in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    big = ImageFont.truetype(fb, 44 * S)
    small = ImageFont.truetype(fr, 21 * S)
    d.text((44 * S, 92 * S), "Hiroshima", font=big, fill=(255, 255, 255))
    d.text((44 * S, 146 * S), "Peace Park", font=big, fill=(255, 255, 255))
    d.text((46 * S, 218 * S), "The museum, the Dome, the memorials", font=small, fill=(201, 209, 240))
    # the Dome: wings, centre tower, the steel frame of the cupola, on the right over the river
    Wc = (58, 65, 128)
    def R(x0, y0, x1, y1, c):
        d.rectangle((x0 * S, y0 * S, x1 * S, y1 * S), fill=c)
    R(470, 246, 650, 296, Wc)
    R(530, 214, 590, 296, Wc)
    R(538, 206, 582, 216, Wc)
    for x in range(480, 524, 14):
        R(x, 256, x + 8, 270, (26, 29, 66))
    for x in range(598, 642, 14):
        R(x, 256, x + 8, 270, (26, 29, 66))
    for x in (540, 556, 572):
        R(x, 226, x + 7, 240, (26, 29, 66))
    rib = (154, 163, 216)
    for k in (0, 7, 14):
        d.arc(((538 + k) * S, (166 + k) * S, (582 - k) * S, (246 - k) * S), 180, 360, fill=rib, width=3 * S)
    d.line((560 * S, 166 * S, 560 * S, 206 * S), fill=rib, width=3 * S)
    R(0, 296, W, H, (29, 33, 80))
    R(470, 304, 650, 318, (154, 163, 216, 40))
    d.ellipse((610 * S, 40 * S, 650 * S, 80 * S), fill=(246, 231, 176, 180))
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
