#!/usr/bin/env python3
"""
w150: new page /blog/matsumoto-castle (5 Dec 2026, owner's go-ahead: "yes, start with Matsumoto", the next place after the
onsen towns). Matsumoto Castle and the old town as a day trip or a stop on the way to the Alps: the trains from Shinjuku
(the Azusa, one every hour on the hour on weekdays, with JR East's December 2026 times) and from Nagoya (the Shinano),
the highway bus, the Town Sneaker loop bus from the station, the castle's timed tickets, what the climb inside is like and
its rules, the "Crow Castle" name the castle office does not use, our own example of a day (labelled), the winter light
show and ice carving festival (Matsumoto Katchin), Nakamachi and Nawate streets, the Former Kaichi School and the Yayoi
Kusama rooms at the Matsumoto City Museum of Art, winter and New Year, and help. An article without its own Pocket Guide:
it points to the Shinjuku and Nagoya Pocket Guides. Built from the Arima generator (w149): same template, helpers, TOC
tiles, FAQ, related posts and the one Sources list. Official sources are NAMED, never linked (D59).

Run from the repo root:  python3 tools/w150_matsumoto_page.py   (right after w149 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (the hub card after the Hakone card under Shinjuku), w75 (Packy,
topic "japan", starters "matsumoto"), w76, w77, w79, w87, w92, w137, w97 and w72 (see CLAUDE.md). A card on /blog and a
sitemap entry (this script). Links in, written here (marker ps-matsumoto-link, idempotent): a sentence after the Hakone
sentence in the Shinjuku Station guide's day trips, before "Ghibli Park" in the Nagoya Station guide and before
"Arriving" in the Hakuba article.

Facts: ONLY from docs/research/matsumoto-sources.md (read 5 Dec 2026: Matsumoto Castle's own site and notices, Visit
Matsumoto, the Matsumoto Katchin festival site, JR East's Matsumoto and Shinjuku timetables and train pages, Alpico Kotsu's
highway bus and Town Sneaker pages, the Former Kaichi School and the Matsumoto City Museum of Art), plus 110, 119 and the
Japan Visitor Hotline from japan-basics-sources.md. The note's "Gaps" section is obeyed: no Nagoya-to-Matsumoto Shinano
times, no weekend Azusa times, no fares, no tourist centre hours, nothing on whether the light show costs anything, no
Japan Ukiyo-e Museum. Body copy carries no prices at all; the castle, the school and the museum are "a fee", the Town
Sneaker "a flat fare". Partner names never appear in our own words (D47).

Partner blocks (no Klook, no Booking.com, no luggage storage, no transfer box, no car rental): a tours box with a search for
"matsumoto castle" (placement gyg-matsumoto-castle, cmp ps-matsumoto-castle; the widget's results checked 5 Dec 2026:
Matsumoto Castle tours) after the getting-there section, and a row of two targeted searches under it (placement
gyg-matsumoto-castle-picks, cmp -1 and -2; checked: Matsumoto day trips from Tokyo, Matsumoto walking tours); the eSIM
tiles copied from the Japan guide (placement airalo-matsumoto-castle) before "Plan the trip". SafetyWing from w64.

Hero: a drawn scene of the black keep lit up at night, the smaller keep and the red-railed moon-viewing tower, the moat
with its reflection and the snowy Northern Alps behind, no people (tools/hero_scene.py, kind "matsumoto-night"). The blog
card image public/images/matsumoto-castle-card-680.webp is drawn here with Pillow (title, a black keep and white peaks);
an existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/matsumoto-castle.html from the site template plus new body content.
  2. Makes public/images/matsumoto-castle-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Arima Onsen card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the link sentences (marker ps-matsumoto-link) to the Shinjuku and Nagoya Station guides and the Hakuba article.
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
SLUG = "matsumoto-castle"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-05"
READ_MIN = 11   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_matsumoto"   # ?src= on our own links from this page

TITLE = "Matsumoto Castle 2026/27: Trains from Tokyo and Nagoya, Tickets and the Winter Light Show | PackSmart Blog"
H1 = "Matsumoto Castle and the Old Town: Getting There, Tickets and Winter"
DESC = ("Matsumoto Castle from Tokyo or Nagoya: the Azusa and Shinano times, the timed tickets, the climb inside, the old town, "
        "the winter light show and New Year hours.")
KEYWORDS = ("Matsumoto Castle, Matsumoto day trip, Matsumoto from Tokyo, Matsumoto from Nagoya, Azusa Shinjuku Matsumoto, "
            "Matsumoto Castle tickets, Matsumoto Castle New Year, Town Sneaker, Nakamachi, Nawate, Kaichi School, Yayoi Kusama Matsumoto")
CARD_IMG = "matsumoto-castle-card-680.webp"
CARD_TEXT = ("The black castle under the Alps: the trains from Shinjuku and Nagoya, the timed tickets, the steep climb inside, "
             "the old town and this winter&rsquo;s light show.")

if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 5 December 2026; the URLs are in
#      docs/research/matsumoto-sources.md.
CHECKED = "Checked 5 December 2026."
SRC = {
    "castle": "Matsumoto Castle (the castle management office's site): general information, FAQ, access, volunteer guides, the keep and its structure, winter events, and the notices on New Year opening, e-tickets and the moat works",
    "visit": "Visit Matsumoto (the city's tourism site): transport, access, the first-timers' guide and the projection mapping event page",
    "katchin": "Matsumoto Katchin (the winter festival's site): the projection mapping and the ice carving festival dates",
    "jr": "JR East: the Matsumoto and Shinjuku station timetables and the train pages for the Azusa and Shinano, December 2026",
    "alpico": "Alpico Kotsu: the Matsumoto to Shinjuku highway bus and the Town Sneaker courses, timetables and fares",
    "kaichi": "Former Kaichi School (Matsumoto City Museum): about the school, opening hours, closed days and access",
    "art": "Matsumoto City Museum of Art: opening hours and closed days, access and the collection exhibitions",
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
    ("How do I get from Tokyo to Matsumoto?",
     "By the Limited Express Azusa from Shinjuku, about 2 hours 30. On weekdays one leaves every hour on the hour from 7:00 to "
     "21:00, plus one at 7:30. All seats are reserved, and a seat-unspecified ticket lets you use an empty seat; the JR Pass "
     "covers the seat reservation. The highway bus from Busta Shinjuku takes about 3 hours 20."),
    ("How do I get from Nagoya to Matsumoto?",
     "By the Limited Express Shinano, about 2 hours. It has unreserved cars and the JR Pass works on it, but from 25 December to "
     "5 January all ordinary seats are reserved. From Kyoto or Osaka, change at Nagoya: about 3 hours in all."),
    ("Do I need to book a ticket for Matsumoto Castle?",
     "You can buy a timed e-ticket online for a time slot, even on the day if a slot is free, and show its QR code at the Kuromon "
     "ticket office. It cannot be changed or refunded. Paper tickets are also sold on the day."),
    ("How long does Matsumoto Castle take?",
     "Inside the keep, 30 to 40 minutes when it is quiet and about an hour when it is crowded, the castle says. Golden Week and "
     "Obon are the busiest times, with limits on how many people go in."),
    ("Is Matsumoto Castle open over New Year?",
     "It is closed from 29 to 31 December 2026. From 1 to 3 January 2027 it opens from 10:00 to 15:30 (last entry 15:00), and "
     "from 4 January the normal hours, 8:30 to 17:00, are back."),
    ("Can I see Matsumoto Castle at night?",
     "Yes. The keep is lit up from sundown to 22:00 all year. From 12 December 2026 to 14 February 2027 a projection mapping "
     "show plays on the keep from 18:00 to 21:30, about 15 minutes, again and again."),
    ("Is Matsumoto Castle called Crow Castle?",
     "Not by the castle itself. The castle management office says no old document calls it Karasu-jo (Crow Castle); its other "
     "name is Fukashi-jo, after the castle that stood there before."),
    ("Is the castle keep accessible?",
     "No. The keep has six floors, steep narrow stairs and no elevator: about 140 steps to the top floor, some as steep as 61 "
     "degrees. Wheelchairs cannot go into the keep. You take your shoes off and carry them in a bag."),
    ("Where can I leave my bags at Matsumoto Castle?",
     "There are coin lockers on the castle grounds for smaller bags, and larger bags can be left at the shop, the castle says."),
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
    "about": [{"@type": "Place", "name": "Matsumoto Castle"}, {"@type": "Place", "name": "Matsumoto"},
              {"@type": "Place", "name": "Former Kaichi School"}, {"@type": "Place", "name": "Matsumoto City Museum of Art"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Matsumoto Castle", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: Matsumoto Castle"),
    ("getting-there", "Getting there from Tokyo, Nagoya and beyond"),
    ("trains", "The trains: Azusa and Shinano times"),
    ("station", "At Matsumoto Station: the Town Sneaker bus"),
    ("example-day", "A day in Matsumoto (our example)"),
    ("castle", "Matsumoto Castle: tickets, hours and the climb"),
    ("light-show", "The winter light show and ice carving"),
    ("old-town", "The old town, the Kaichi School and Kusama"),
    ("winter", "Winter and New Year"),
    ("help", "Help: phones and emergencies"),
    ("plan", "Plan the trip"),
    ("save-offline", "Pocket Guides for the way there"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "getting-there": "Getting there", "trains": "Trains", "station": "The station",
    "example-day": "A day here", "castle": "The castle", "light-show": "Light show", "old-town": "Old town",
    "winter": "Winter", "help": "Help", "plan": "Plan", "save-offline": "Pocket Guides", "sources": "Sources", "faq": "FAQ",
    "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "The visit in brief"),
    ("getting-there", "&#128645;", "Getting there", "Tokyo, Nagoya, bus"),
    ("trains", "&#128338;", "Train times", "Azusa and Shinano"),
    ("station", "&#128652;", "The station", "Town Sneaker bus"),
    ("example-day", "&#128339;", "A day here", "Our example"),
    ("castle", "&#127983;", "The castle", "Tickets and the climb"),
    ("light-show", "&#10024;", "Light show", "12 Dec to 14 Feb"),
    ("old-town", "&#128694;", "Old town", "Streets and museums"),
    ("winter", "&#10052;&#65039;", "Winter", "New Year closures"),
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
<h2>Quick answer: Matsumoto Castle</h2>
<ul>
<li><strong>What:</strong> a National Treasure, the oldest surviving keep of its kind with five tiers and six floors inside, black-walled, with the Northern Alps behind.</li>
<li><strong>From Tokyo:</strong> the Azusa from Shinjuku, about 2 hours 30; on weekdays one every hour on the hour from 7:00 to 21:00.</li>
<li><strong>From Nagoya:</strong> the Shinano, about 2 hours; from Kyoto or Osaka change at Nagoya.</li>
<li><strong>Open:</strong> 8:30 to 17:00 (last entry 16:30). Closed 29 to 31 December; 10:00 to 15:30 from 1 to 3 January.</li>
<li><strong>Tickets:</strong> timed e-tickets online, or paper tickets on the day. Shoes off inside, about 140 steep steps, no elevator.</li>
<li><strong>Winter evenings:</strong> a projection mapping show on the keep from 12 December 2026 to 14 February 2027, 18:00 to 21:30.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From Matsumoto Castle, Visit Matsumoto, JR East and Alpico Kotsu, checked 5 Dec 2026.</p>
</div>"""

GETTING = """<h2 id="getting-there">Getting there from Tokyo, Nagoya and beyond</h2>
<p>Matsumoto is in the middle of Nagano Prefecture. The castle is about 15 minutes&rsquo; walk from Matsumoto Station, or a short ride on the Town Sneaker bus.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Way</th><th>From</th><th>Time</th><th>Good to know</th></tr></thead>
<tbody>
<tr><td><strong>Limited Express Azusa</strong></td><td>Shinjuku</td><td>About 2 h 30 to 2 h 50</td><td>All seats reserved; a seat-unspecified ticket lets you use an empty seat. The JR Pass covers the seat reservation. Times below</td></tr>
<tr><td><strong>Shinkansen and Shinano</strong></td><td>Tokyo, via Nagano</td><td>About 1 h 20, then about 50 min</td><td>The Hokuriku Shinkansen to Nagano, then the Shinano or the Shinonoi Line</td></tr>
<tr><td><strong>Limited Express Shinano</strong></td><td>Nagoya</td><td>About 2 h</td><td>Unreserved cars, and the JR Pass works; from 25 December to 5 January all ordinary seats are reserved</td></tr>
<tr><td><strong>Train via Nagoya</strong></td><td>Kyoto, Osaka</td><td>About 3 h</td><td>Change at Nagoya to the Shinano</td></tr>
<tr><td><strong>Highway bus</strong></td><td>Busta Shinjuku</td><td>About 3 h 20</td><td>To Matsumoto Bus Terminal. Book with the bus company; some trips are not running</td></tr>
<tr><td><strong>Highway bus</strong></td><td>Narita, Nagoya, Osaka, Takayama</td><td>Varies</td><td>To Matsumoto Bus Terminal</td></tr>
<tr><td><strong>Plane</strong></td><td>Sapporo (New Chitose), Fukuoka, Kobe</td><td>About 30 min to town</td><td>Flights to Shinshu Matsumoto Airport, then the shuttle bus to the city</td></tr>
</tbody></table></div>
<ul>
<li><strong>Driving in winter:</strong> from December to March the roads can be icy, and winter tyres are required by law, Visit Matsumoto says.</li>
<li><strong>Going on to the Alps:</strong> the 8:00 Azusa from Shinjuku runs on past Matsumoto to Hakuba; Takayama has a highway bus from Matsumoto Bus Terminal.</li>
</ul>
""" + sources(["visit", "jr", "alpico", "art"])

TRAINS = """<h2 id="trains">The trains: Azusa and Shinano times</h2>
<p>JR East&rsquo;s December 2026 timetable, <strong>weekdays</strong>. Weekend times differ, and some extra trains run on some days: check your date when you book.</p>
<p><strong>Shinjuku to Matsumoto (Limited Express Azusa).</strong> Leaves Shinjuku &rarr; arrives Matsumoto:</p>
<ul class="ps-times">
<li><strong>7:00</strong> &rarr; 9:38 <span>(Azusa 1)</span></li>
<li><strong>7:30</strong> &rarr; 10:23 <span>(Azusa 3)</span></li>
<li><strong>8:00</strong> &rarr; 10:37 <span>(Azusa 5, on to Hakuba)</span></li>
<li><strong>9:00</strong> &rarr; 11:39 <span>(Azusa 9)</span></li>
<li><strong>10:00</strong> &rarr; 12:37 <span>(Azusa 13)</span></li>
<li><strong>11:00</strong> &rarr; 13:36 <span>(Azusa 17)</span></li>
<li><strong>12:00</strong> &rarr; 14:35 <span>(Azusa 21)</span></li>
<li><strong>13:00</strong> &rarr; 15:37 <span>(Azusa 25)</span></li>
<li><strong>14:00</strong> &rarr; 16:39 <span>(Azusa 29)</span></li>
<li><strong>15:00</strong> &rarr; 17:37 <span>(Azusa 33)</span></li>
<li><strong>16:00</strong> &rarr; 18:29 <span>(Azusa 37)</span></li>
<li><strong>17:00</strong> &rarr; 19:41 <span>(Azusa 41, from Tokyo 16:45)</span></li>
<li><strong>18:00</strong> &rarr; 20:42 <span>(Azusa 45)</span></li>
<li><strong>19:00</strong> &rarr; 21:46 <span>(Azusa 49)</span></li>
<li><strong>20:00</strong> &rarr; 22:40 <span>(Azusa 53, from Tokyo 19:45)</span></li>
<li><strong>21:00</strong> &rarr; 23:49 <span>(Azusa 55)</span></li>
</ul>
<p><strong>Back to Shinjuku.</strong> The Azusa leaves Matsumoto at 10:10, 11:10, 12:10, 13:10, 13:45, 14:50, 15:10, 15:50, 16:30, 18:40 and 20:10; the 6:30, 7:10, 8:10 and 9:10 trains run through to Tokyo. The 10:10 reaches Shinjuku at 12:46 and the 20:10 at 22:46.</p>
<p><strong>Matsumoto to Nagoya (Limited Express Shinano).</strong> Leaves Matsumoto at 7:04, 8:38, 9:52, 10:51, 11:53, 12:53, 13:56, 14:54, 15:53, 16:54, 17:52, 19:07 and 20:32. The 10:51 reaches Nagoya at 13:01 and the 20:32 at 22:42. We could not read the times from Nagoya, so check them when you book.</p>
""" + sources(["jr"])

STATION = """<h2 id="station">At Matsumoto Station: the Town Sneaker bus</h2>
<ul>
<li><strong>Which exit:</strong> the Castle Exit (East Exit, お城口). The Town Sneaker loop bus leaves from the bus stops in front of it. The express and highway buses leave from Matsumoto Bus Terminal, about two minutes&rsquo; walk away.</li>
<li><strong>To the castle:</strong> the Town Sneaker <strong>North Course</strong> from stop 21. On weekdays it leaves at 8:35, then at :05 and :35 past each hour until 16:35, the last at 17:15; on Saturdays, Sundays and holidays at 8:30, then at :10, :30 and :50 until 16:30, the last at 17:15. It reaches the castle stop (Matsumotojo-Shiyakushomae) in about 10 minutes and the Former Kaichi School after that.</li>
<li><strong>To Nakamachi and the art museum:</strong> the East Course, from stop 22.</li>
<li><strong>Paying:</strong> a flat fare on the North and East courses, a little less with an IC card or a credit card tapped on the reader. Suica, PASMO and the other transport IC cards work on all the city&rsquo;s buses. Get on at the back and off at the front; the bus gives no change for large banknotes, so carry coins or small notes. A One Day Travelcard is sold at the Matsumoto Bus Terminal desk.</li>
<li><strong>On foot:</strong> the castle is about 15 minutes&rsquo; walk, the art museum about 12.</li>
<li><strong>Over New Year</strong> (29 December to 3 January) the North Course runs its weekend timetable.</li>
</ul>
""" + sources(["alpico", "visit", "castle", "art"])

DAY = """<h2 id="example-day">A day in Matsumoto (our example)</h2>
<p>This is <strong>our own example</strong>, put together from the official times above, not an official plan. Check the closed days of each place against the day you go.</p>
<ol>
<li><strong>8:00</strong> Azusa from Shinjuku, at Matsumoto at <strong>10:37</strong>. Book a castle time slot for late morning.</li>
<li><strong>Late morning:</strong> the Town Sneaker North Course or a 15-minute walk to the castle; allow about an hour inside the keep.</li>
<li><strong>Lunch:</strong> around Nakamachi-dori; Visit Matsumoto names Shinshu soba among the local food.</li>
<li><strong>Afternoon:</strong> Nawate-dori and Yohashira Shrine, then the Former Kaichi School (closed on Tuesdays in winter) or the Kusama rooms at the art museum (closed on Mondays). Both close at 17:00.</li>
<li><strong>After dark:</strong> the castle lit up, and from 12 December to 14 February the projection mapping show from 18:00.</li>
<li><strong>20:10</strong> Azusa back to Shinjuku (22:46).</li>
</ol>
""" + sources(["jr", "castle", "kaichi", "art", "katchin", "visit"])

CASTLE = """<h2 id="castle">Matsumoto Castle: tickets, hours and the climb</h2>
<p>Matsumoto Castle is a National Treasure. Its keep, the castle says, is the oldest surviving one of its kind with five tiers and six floors inside. The main keep, the smaller Inui keep and the Watari tower that joins them were built in 1593 to 1594, in Matsumoto City&rsquo;s view, for war; the two other towers, Tatsumitsuke and Tsukimi (the moon-viewing tower), came about 40 years later, in peacetime, with almost no defences.</p>
<ul>
<li><strong>Hours:</strong> 8:30 to 17:00, last entry 16:30.</li>
<li><strong>Tickets:</strong> Timed e-tickets online, for a fee, even on the day if a slot is free; the QR code comes by email and is shown at the Kuromon ticket office. No changes or refunds. Paper tickets are sold on the day.</li>
<li><strong>Combination tickets:</strong> With the Former Kaichi School, the City Museum and the art museum, sold online only; the time slot is for the castle only.</li>
<li><strong>The way in:</strong> Only through the Kuromon Gate on the south side. The red Uzumibashi bridge is closed. No re-entry once you leave the grounds.</li>
<li><strong>Inside the keep:</strong> Shoes off: you are given a bag and carry them. Six floors, steep narrow stairs, about 140 steps to the top floor, up to 61 degrees. No elevator, no wheelchair access, no pets.</li>
<li><strong>How long:</strong> 30 to 40 minutes inside when it is quiet, about an hour when it is crowded.</li>
<li><strong>Bags:</strong> Coin lockers on the grounds for smaller bags; larger bags can be left at the shop.</li>
<li><strong>Food:</strong> No eating or drinking on the castle grounds; picnic in Matsumoto Castle Park outside the moat.</li>
<li><strong>At night:</strong> Lit up from sundown to 22:00 all year.</li>
<li><strong>Wheelchairs</strong> for the grounds can be borrowed at the Kuromon ticket office; there are only a few and they cannot be booked.</li>
<li><strong>Free volunteer guides</strong> in English and other languages: the Alps Language Service Association, through the Guide Station at the entrance to the park (you cover the guide&rsquo;s own entry and travel). Not available from 26 December to 9 January.</li>
<li><strong>Busy times:</strong> Golden Week (29 April to 5 May) and Obon in mid-August, when the castle limits how many people go in.</li>
</ul>
<div class="ps-ok" role="note">
<strong class="h">&ldquo;Crow Castle&rdquo;?</strong>
<p>Many people call it Karasu-jo, Crow Castle, for its black walls. The castle management office says no old document uses that name; its other name is Fukashi-jo, after the castle that stood there before.</p>
</div>
""" + sources(["castle"])

LIGHTS = """<h2 id="light-show">The winter light show and ice carving</h2>
<p>Matsumoto&rsquo;s winter festival, <strong>Matsumoto Katchin</strong>, runs from December to February.</p>
<ul>
<li><strong>Projection mapping on the castle:</strong> 12 December 2026 to 14 February 2027, from 18:00 to 21:30, about 15 minutes at a time, again and again (about 10 minutes of the main show, 3 minutes you can join in, 2 minutes of light-up). To 14 January the theme is Matsumoto&rsquo;s winter; from 15 January, creatures from Matsumoto&rsquo;s legends and characters from the film &ldquo;Godzilla Minus Zero&rdquo;, whose director is from Matsumoto. Strike one of the four wooden clappers in the park and the lights change.</li>
<li><strong>The National Treasure Matsumoto Castle Ice Carving Festival:</strong> 22, 23 and 24 January 2027, in Matsumoto Castle Park.</li>
<li><strong>Street lights:</strong> illuminations on Daimyocho-dori and Chitose Bridge.</li>
</ul>
""" + sources(["katchin", "visit", "castle"])

OLDTOWN = """<h2 id="old-town">The old town, the Kaichi School and Kusama</h2>
<ul>
<li><strong>Nakamachi-dori:</strong> black-and-white namako walls, shops with Matsumoto folk furniture and crafts, and cafes.</li>
<li><strong>Nawate-dori:</strong> a pedestrian street along the Metoba River with a frog as its symbol, taiyaki and antiques, on the way to Yohashira Shrine. Both streets are a walk from the castle.</li>
<li><strong>Former Kaichi School:</strong> one of Japan&rsquo;s first public elementary schools, built in 1876 in a Western style by a local carpenter; in 2019 the first modern school building named a National Treasure. Open 9:00 to 17:00 (last entry 16:30), for a fee. Closed every Tuesday from December to February (the next day if Tuesday is a holiday) and from 29 December to 3 January. The Town Sneaker North Course stops there; it is about 25 minutes&rsquo; walk from the station.</li>
<li><strong>Matsumoto City Museum of Art:</strong> a year-round Yayoi Kusama exhibition, &ldquo;The place for my soul&rdquo;. Open 9:00 to 17:00 (last entry 16:30), for a fee. Closed on Mondays (the next weekday if Monday is a holiday), on 22 December, and from 28 December 2026 to 4 January 2027. About 12 minutes&rsquo; walk from the station.</li>
<li><strong>To take home:</strong> Visit Matsumoto names temari balls, Matsumoto folk furniture and daruma dolls, and castle-town sweets, wine and apple sweets.</li>
<li><strong>Hot springs:</strong> the city has 16 hot spring areas; Asama Onsen is about 20 minutes by bus from the Castle Exit.</li>
</ul>
""" + sources(["visit", "kaichi", "art"])

WINTER = """<h2 id="winter">Winter and New Year</h2>
<ul>
<li><strong>29 to 31 December:</strong> the castle keep and the Honmaru garden are closed; the rest of the park is open.</li>
<li><strong>1 to 3 January:</strong> the castle opens from 10:00 to 15:30 (last entry 15:00). The garden is open to all those days; the keep needs a ticket. On 1 January the Kuromon gate opens at about 9:55, and there is New Year calligraphy in the garden at 10:30 and 13:00 (100 people each, not in rain or snow).</li>
<li><strong>From 4 January:</strong> the normal hours again.</li>
<li><strong>The Kaichi School</strong> is closed from 29 December to 3 January and every Tuesday to February; <strong>the art museum</strong> from 28 December to 4 January.</li>
<li><strong>The Shinano</strong> has all ordinary seats reserved from 25 December to 5 January.</li>
<li><strong>The moat works:</strong> from 5 January to about the end of February 2027 the east side of the outer moat is being cleared, from 7:30 to 16:30, and some paths near the Ninomaru palace site change from 7 December 2026.</li>
<li><strong>Snow:</strong> Matsumoto gets relatively little, Visit Matsumoto says, so snow on the castle is luck. The trees in the garden are tied against snow (yukizuri), and big New Year pine decorations stand at the gates. Our <a href="/blog/winter-travel-packing-list?src=__SRCQ__">winter packing list</a> has what to wear.</li>
<li><strong>Kamikochi,</strong> the mountain valley reached by bus from Matsumoto, is closed from mid-November to mid-April.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["castle", "kaichi", "art", "jr", "visit"])

HELP = """<h2 id="help">Help: phones and emergencies</h2>
<ul>
<li><strong>Matsumoto Castle tourist information:</strong> <a href="tel:+81263397176">0263-39-7176</a>.</li>
<li><strong>Emergencies:</strong> police <a href="tel:110">110</a>; fire and ambulance <a href="tel:119">119</a>. The Japan Visitor Hotline, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day in English, Chinese and Korean.</li>
</ul>
""" + sources(["castle", "jnto"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Leaving from Tokyo, our <a href="/blog/shinjuku-station-guide?src=__SRCQ__">Shinjuku Station guide</a> has the platforms, exits and lockers; from the west, our <a href="/blog/nagoya-station-guide?src=__SRCQ__">Nagoya Station guide</a>. Going on into the Alps? Our <a href="/blog/hakuba?src=__SRCQ__">Hakuba guide</a> covers the ski valley up the line, our <a href="/blog/jigokudani-snow-monkey-park?src=__SRCQ__">Snow Monkey Park guide</a> the monkeys near Nagano, and our <a href="/blog/takayama-station-guide?src=__SRCQ__">Takayama Station guide</a> the old town across the mountains. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

_PG = ("<a class=\"ps-btn2\" href=\"/%s-pocket?src=__SRCQ__\" onclick=\"try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}\" "
       "style=\"display:inline-block;text-decoration:none;margin:0 8px 8px 0;\">%s</a>")
SAVE_BOX = ("""<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">Pocket Guides for the way there: no app, works offline</h3>
<p>The trains to Matsumoto leave from Shinjuku and Nagoya. Each Pocket Guide has the exits, the platforms, lockers and help on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p>""" + "\n".join(_PG % (k, n) for k, n in (("shinjuku", "Shinjuku Station Pocket Guide"), ("nagoya", "Nagoya Station Pocket Guide"))) + """</p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""").replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 5 December 2026 against Matsumoto Castle&rsquo;s own site and notices, Visit Matsumoto, the Matsumoto Katchin festival site, JR East&rsquo;s timetables, Alpico Kotsu, the Former Kaichi School, the Matsumoto City Museum of Art and JNTO. Where an official page did not tell us something (the Shinano times from Nagoya, the weekend Azusa times, the tourist information centre&rsquo;s hours) we say so or leave it out instead of guessing. There are no prices on this page; tickets, fares and admission change, and the official pages show them. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>5 Dec 2026:</strong> first version: getting there, the Azusa and Shinano times, the Town Sneaker, an example day, the castle&rsquo;s tickets and rules, the winter light show and ice carving, the old town and museums, winter and New Year, and help.</li>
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
    + _card("Shinjuku Station Guide", "The exits, platforms, lockers and help where the Azusa to Matsumoto leaves.", "/blog/shinjuku-station-guide", "Station Guide")
    + _card("Hakuba in Winter", "The ski valley up the line from Matsumoto: the trains and buses from Tokyo, the shuttles and the lift passes.", "/blog/hakuba", "Destination Guide")
    + _card("Nagoya Station Guide", "The station, the Shinano to Matsumoto, Ghibli Park and the castle.", "/blog/nagoya-station-guide", "Station Guide")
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




GYG_Q = "matsumoto castle"   # widget results checked 5 Dec 2026: Matsumoto Castle tours and a samurai experience
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Tours in Matsumoto")
           .replace("__BLURB__", "Guided tours of Matsumoto and its castle, as listed by our partner. Check what is included, whether castle entry is part of it, the meeting point and the dates in winter before you book.")
           .replace("__MORE__", "See more Matsumoto Castle tours")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w140's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Matsumoto day trips from Tokyo", "matsumoto day trip tokyo"),   # checked 5 Dec 2026: Matsumoto day trips
             ("Matsumoto walking tours", "matsumoto walking tour")]           # checked 5 Dec 2026: castle town walks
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
    '<p>Matsumoto Castle is a black-walled keep with the snowy Northern Alps behind it, a National Treasure in the middle of Nagano Prefecture, '
    'about two and a half hours from Shinjuku and two from Nagoya by train. This guide puts the official answers in one place: getting there and the train times, '
    'the bus from the station, the castle&rsquo;s tickets and rules, the winter light show, the old town and its museums, and New Year, with a clear note where we could not confirm something.</p>',
    toc_html,
    QUICK,
    GETTING,
    GYG_BOX,
    GYG_PICKS_ROW,
    TRAINS,
    STATION,
    DAY,
    CASTLE,
    LIGHTS,
    OLDTOWN,
    WINTER,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>More castles?</strong> Our <a href="/blog/nagoya-station-guide#castle">Nagoya guide</a> has Nagoya Castle and Inuyama Castle, '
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "matsumoto-night", 5 Dec 2026)
    __import__("hero_scene").scene("matsumoto-night"),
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
for _bad in ("Kin no Yu", "Gin no Yu", "Rokko", "Arima", "Hankyu", "Shintetsu", "kinosaki-pocket", "osaka-pocket"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the Matsumoto article: %r" % _bad)
# no prices in our own words (owner's rule): no fare on this page, so no ps-fare at all
if re.findall(r'<span class="ps-fare">', _vis):
    die("no fares on this page (matsumoto-sources.md): a ps-fare span was found")
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text)
if _yen:
    die("a price in the body copy: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the note's rules and limits (matsumoto-sources.md): said, not guessed
for _need in ("our own example", "8:30 to 17:00", "last entry 16:30", "29 to 31 December", "10:00 to 15:30", "no changes or refunds",
              "about 140 steps", "61 degrees", "no elevator", "Kuromon", "Fukashi-jo", "sundown to 22:00", "12 December 2026",
              "14 February 2027", "18:00 to 21:30", "22, 23 and 24 January 2027", "we could not read the times from Nagoya",
              "weekend times differ", "seat-unspecified", "25 December to 5 January", "closed on Mondays", "every Tuesday",
              "5 January to about the end of February", "26 December to 9 January", "a flat fare"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# not verified or prices kept off the page (matsumoto-sources.md): castle, school, museum, bus and train prices, the
# FAQ's old guide season, the armoured greeters' times, "free" for the light show, the Ukiyo-e museum
for _w in ("1,200", "1,300", "1,600", "2,600", "1,500", "1,700", "700", "600", "800", "220", "2,700", "free to watch",
           "the show is free", "mid-April to the end of October", "10:00 to 11:00", "Ukiyo-e", "Crow Castle is its", "last train"):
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
for _p in ("shinjuku-pocket.html", "nagoya-pocket.html", "japan.html", "japan-budget.html", "blog/shinjuku-station-guide.html",
           "blog/nagoya-station-guide.html", "blog/hakuba.html", "blog/jigokudani-snow-monkey-park.html", "blog/takayama-station-guide.html",
           "blog/winter-travel-packing-list.html", "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/arima-onsen" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Arima Onsen card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Matsumoto Castle: title card with a black castle keep and snowy mountains at night" width="680" height="340" loading="lazy">\n'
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
    """A dark title card in the style of the other route cards: the name, a black keep, snowy peaks and the moat."""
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
    c0, c1 = (15, 15, 35), (44, 50, 102)
    for y in range(H * S):
        for x in range(W * S):
            t_ = min(1.0, max(0.0, (x / (W * S)) * 0.4 + (y / (H * S)) * 0.6))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t_) for i in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    d.text((44 * S, 62 * S), "Matsumoto", font=ImageFont.truetype(fb, 46 * S), fill=(255, 255, 255))
    d.text((44 * S, 118 * S), "Castle", font=ImageFont.truetype(fb, 36 * S), fill=(255, 255, 255))
    d.text((46 * S, 178 * S), "From Shinjuku and Nagoya", font=ImageFont.truetype(fb, 22 * S), fill=(220, 226, 246))
    d.text((46 * S, 220 * S), "Trains, tickets, winter", font=ImageFont.truetype(fr, 19 * S), fill=(201, 209, 240))

    def P(pts, c):
        d.polygon([(x * S, y * S) for x, y in pts], fill=c)
    P([(380, 230), (440, 150), (470, 175), (520, 120), (560, 160), (610, 130), (680, 190), (680, 230)], (223, 228, 243))   # peaks
    d.rectangle((380 * S, 222 * S, 680 * S, 240 * S), fill=(29, 36, 72))
    d.ellipse((440 * S, 120 * S, 640 * S, 300 * S), fill=(255, 231, 176, 30))                                       # glow
    P([(470, 290), (478, 272), (622, 272), (630, 290)], (125, 127, 153))                                                # stone base
    for y, w, h in ((250, 92, 22), (228, 80, 20), (208, 66, 18), (190, 52, 16), (174, 40, 14)):                          # tiers
        x0 = 550 - w / 2
        d.rectangle(((x0 + 5) * S, y * S, (x0 + w - 5) * S, (y + h * .45) * S), fill=(241, 240, 234))
        d.rectangle(((x0 + 5) * S, (y + h * .45) * S, (x0 + w - 5) * S, (y + h) * S), fill=(22, 22, 28))
        for k in range(int((w - 16) // 12)):
            d.rectangle(((x0 + 10 + k * 12) * S, (y + h * .45 + 3) * S, (x0 + 14 + k * 12) * S, (y + h * .45 + 6) * S), fill=(255, 217, 138))
        P([(x0 - 7, y + 1), (x0 + w + 7, y + 1), (x0 + w - 3, y - 7), (x0 + 3, y - 7)], (42, 43, 56))
    P([(538, 167), (550, 160), (562, 167)], (42, 43, 56))
    d.rectangle((380 * S, 290 * S, 680 * S, 340 * S), fill=(20, 26, 58))                                                 # moat
    for x, y, w in ((420, 304, 60), (520, 312, 90), (600, 300, 50)):
        d.line(((x * S, y * S), ((x + w) * S, y * S)), fill=(94, 106, 176, 120), width=2 * S)
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-matsumoto-link): a sentence after the Hakone sentence in the Shinjuku Station guide's day trips,
#      before "Ghibli Park" in the Nagoya Station guide and before "Arriving" in the Hakuba article. Checked before anything
#      is written.
CALLOUT = ('<p class="ps-matsumoto-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
           'font-size:0.92rem;margin:20px 0;">%s</p>')
LINK_A = '<a href="/blog/matsumoto-castle?src=%s" style="color:#00C9A7;text-decoration:underline;">%s</a>'
_HK = ("Hakone day trip guide</a> has the Romancecar platforms, the Hakone Freepass, the loop step by step and this winter&rsquo;s "
       "ropeway closures.</p>")
LINKS = [
    ("shinjuku-station-guide.html", _HK,
     _HK + "\n" + CALLOUT % ("A castle under the Alps: the Azusa leaves Shinjuku for Matsumoto every hour on weekdays, about 2 hours 30. Our "
     + LINK_A % ("sj_matsumoto", "Matsumoto Castle guide") + " has the train times, the castle&rsquo;s timed tickets and this winter&rsquo;s light show.")),
    ("nagoya-station-guide.html", '<h2 id="ghibli">Ghibli Park: tickets, closed days, getting there</h2>',
     CALLOUT % ("The Shinano runs from Nagoya to Matsumoto in about 2 hours. Our "
     + LINK_A % ("nagoya_matsumoto", "Matsumoto Castle guide") + " has the times back, the castle&rsquo;s timed tickets and this winter&rsquo;s light show.")
     + "\n" + '<h2 id="ghibli">Ghibli Park: tickets, closed days, getting there</h2>'),
    ("hakuba.html", '<h2 id="arriving">Arriving: Happo Bus Terminal, Hakuba Station, bags and cash</h2>',
     CALLOUT % ("Changing at Matsumoto? The castle is about 15 minutes&rsquo; walk from the station. Our "
     + LINK_A % ("hakuba_matsumoto", "Matsumoto Castle guide") + " has the castle&rsquo;s hours, tickets and the climb inside.")
     + "\n" + '<h2 id="arriving">Arriving: Happo Bus Terminal, Hakuba Station, bags and cash</h2>'),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-matsumoto-link" in _txt:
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
    changed.append(_f + " (link to the Matsumoto Castle article)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
