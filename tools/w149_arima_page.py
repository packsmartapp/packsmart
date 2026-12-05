#!/usr/bin/env python3
"""
w149: new page /blog/arima-onsen (5 Dec 2026, owner's go-ahead: "start with Arima", the next onsen town after Kinosaki).
Arima Onsen in Kobe, on the north side of Mount Rokko: the two public baths, Kin no Yu (the brown "golden" water) and Gin no
Yu (the clear "silver" water), which the Kobe Tourism Bureau lists as tattoo-friendly; getting there from Kobe, Osaka, Kyoto
and the airports (the association's access pages and the Kobe Tourism Bureau); the all-reserved highway buses from Osaka
(Umeda) and Kyoto (Hachijo exit) with Hankyu Kanko Bus's times (read 5 Dec 2026); our own example of a day trip (labelled);
the baths' hours, closing days and what they provide; tattoos (the two public baths only; nothing official for Taiko no Yu or
the inns); how to bathe (pointing to the onsen hub); the springs and the town (the Taiko no Yudono-kan museum, Zuihoji Park,
the tourist information center); the Rokko-Arima Ropeway; winter and New Year; help. An article without its own Pocket Guide:
it points to the Shin-Osaka and Osaka and the Kyoto Station Pocket Guides. Built from the Kinosaki generator (w148): same
template, helpers, TOC tiles, FAQ, related posts and the one Sources list. Official sources are NAMED, never linked (D59).

Run from the repo root:  python3 tools/w149_arima_page.py   (right after w148 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (the hub card after the Osaka Station card), w75 (Packy, topic
"japan", starters "arima"), w76, w77, w79, w87, w92, w137, w97 and w72 (see CLAUDE.md). A card on /blog and a sitemap entry
(this script). Links in, written here (marker ps-arima-link, idempotent): a sentence before "Leaving Kyoto by train or bus"
in the Kyoto Station guide and before "Leaving Osaka by train" in the Osaka Station guide. The onsen hub (w147) has its own
town card for Arima.

Facts: ONLY from docs/research/arima-sources.md (read 5 Dec 2026: the Arima Onsen tourism association's Japanese and English
sites, the Kobe Tourism Bureau's English site, the public baths' own site (Kin no Yu, Gin no Yu, Taiko no Yudono-kan), Kobe
Rope (the Rokko-Arima Ropeway), Hankyu Kanko Bus's Osaka and Kyoto timetables and Kobe Electric Railway's New Year notice),
plus 110, 119 and the Japan Visitor Hotline from japan-basics-sources.md. The note's "Gaps" section is obeyed: no Arima
Express (JR bus) or Shintetsu times, no Taiko no Yu hours or tattoo rule, no inn tattoo rules, no snow figures. Body copy
carries no prices at all; the baths, the museum and the ropeway are "a fee". Partner names never appear in our own words (D47).

Partner blocks (no Klook, no Booking.com, no luggage storage, no transfer box, no car rental): a tours box with a search for
"arima onsen" (placement gyg-arima-onsen, cmp ps-arima-onsen; the widget's results checked 5 Dec 2026: Arima and Rokko tours)
after the getting-there section, and a row of two targeted searches under it (placement gyg-arima-onsen-picks, cmp -1 and
-2); the eSIM tiles copied from the Japan guide (placement airalo-arima-onsen) before "Plan the trip". SafetyWing from w64.

Hero: a drawn scene of the town at dusk, wooden houses stepping up the valley, a steaming spring source and a footbath of
the brown golden water, lamps and a ropeway line, no people (tools/hero_scene.py, kind "arima-kinsen"). The blog card image
public/images/arima-onsen-card-680.webp is drawn here with Pillow (title, the brown pool and steam); an existing copy is kept.
og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/arima-onsen.html from the site template plus new body content.
  2. Makes public/images/arima-onsen-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Kinosaki Onsen card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the link sentences (marker ps-arima-link) to the Kyoto Station and Osaka Station guides.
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
SLUG = "arima-onsen"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-05"
READ_MIN = 12   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_arima"   # ?src= on our own links from this page

TITLE = "Arima Onsen 2026/27: Buses from Osaka and Kyoto, Kin no Yu, Gin no Yu and Tattoos | PackSmart Blog"
H1 = "Arima Onsen: Getting There, the Two Baths and Tattoos"
DESC = ("Arima Onsen near Kobe: trains and buses from Osaka, Kyoto and Kobe, Kin no Yu and Gin no Yu (tattoo-friendly), "
        "their hours, closing days and winter.")
KEYWORDS = ("Arima Onsen, Arima Onsen tattoo, Kin no Yu, Gin no Yu, Arima Onsen from Osaka, Arima Onsen from Kyoto, "
            "Arima Onsen day trip, Kobe onsen, Rokko Arima ropeway, kinsen, ginsen, tattoo friendly onsen")
CARD_IMG = "arima-onsen-card-680.webp"
CARD_TEXT = ("Kobe&rsquo;s hot spring town: trains and buses from Osaka, Kyoto and Kobe, the golden and silver baths that "
             "welcome tattoos, the ropeway and winter.")

if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 5 December 2026; the URLs are in
#      docs/research/arima-sources.md.
CHECKED = "Checked 5 December 2026."
SRC = {
    "assoc": "Arima Onsen tourism association (Japanese and English sites): access from Hyogo, Osaka, Kyoto and the airports, the spring quality page, the introduction and the news",
    "kobe": "Kobe Tourism Bureau (Feel KOBE): Arima Onsen, Kin no Yu, Gin no Yu, Taiko no Yu, Zuihoji Park, Winter in Kobe and the tourist information centres",
    "kingin": "Arima Onsen Kin no Yu, Gin no Yu and Taiko no Yudono-kan (the baths' and the museum's own pages)",
    "hankyu": "Hankyu Kanko Bus: the Osaka (Umeda) to Arima Onsen and Kyoto Station to Arima Onsen highway bus timetables and booking notes",
    "shintetsu": "Kobe Electric Railway (Shintetsu): tickets and IC cards, and the New Year timetable notice",
    "ropeway": "Kobe Rope: the Rokko-Arima Ropeway, its hours, service status and access",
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
    ("Can I go to Arima Onsen with a tattoo?",
     "Yes, at the two public baths. The Kobe Tourism Bureau's pages for Kin no Yu and Gin no Yu say: \"We are a tattoo-friendly "
     "facility and welcome all guests to enjoy our springs.\" We found no official word for Taiko no Yu or the inns' own baths, so "
     "ask them before you go."),
    ("How do I get from Osaka to Arima Onsen?",
     "By train, about an hour from JR Osaka: the JR Kobe Line to Sannomiya, the subway to Tanigami, then the Kobe Electric Railway "
     "(Shintetsu) via Arima-guchi. Or the highway bus from Umeda (Hankyu Sanbangai), about an hour; some buses also stop at "
     "Shin-Osaka or Osaka (Itami) Airport. All seats on the bus are reserved, so buy a ticket before you board."),
    ("How do I get from Kyoto to Arima Onsen?",
     "The highway bus from the Hachijo exit of Kyoto Station (stop H2) takes about 1 hour 15. From 1 December 2026 to 31 March 2027 "
     "it runs four times a day each way: from Kyoto at 9:30, 12:30, 15:10 and 17:10, and from Arima at 9:20, 11:30, 14:20 and 17:20. "
     "All seats are reserved."),
    ("How do I get from Kobe to Arima Onsen?",
     "From Sannomiya or Shin-Kobe, about 30 minutes: the subway to Tanigami, then Shintetsu via Arima-guchi to Arima Onsen. IC cards "
     "such as ICOCA work on Shintetsu."),
    ("What is the difference between kinsen and ginsen?",
     "Kinsen, the golden spring, is iron and salt water that comes out clear and soon turns brown; you bathe in it at Kin no Yu. "
     "Ginsen, the silver spring, is clear carbonated and radium water; you bathe in it at Gin no Yu."),
    ("When are Kin no Yu and Gin no Yu closed?",
     "Kin no Yu closes on the 2nd and 4th Tuesday of the month, Gin no Yu on the 1st and 3rd Tuesday, and both on 1 January. When a "
     "closing Tuesday is a public holiday, the bath opens and closes the next day instead."),
    ("Do I need to bring a towel?",
     "Bring one, or buy one there: towels are sold at both public baths. Body soap, shampoo and hair dryers are provided."),
    ("Can I combine Arima Onsen with Mount Rokko?",
     "Yes. The Rokko-Arima Ropeway runs from Arima Onsen to the top of Mount Rokko in 12 minutes, every 20 minutes. In winter (1 "
     "December to 19 March) it runs from 9:30 to 17:10 every day, and it may stop in strong wind."),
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
    "about": [{"@type": "Place", "name": "Arima Onsen"}, {"@type": "Place", "name": "Kin no Yu"},
              {"@type": "Place", "name": "Gin no Yu"}, {"@type": "Place", "name": "Rokko-Arima Ropeway"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Arima Onsen", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: Arima Onsen"),
    ("getting-there", "Getting there from Kobe, Osaka and Kyoto"),
    ("buses", "The buses from Osaka and Kyoto"),
    ("example-day", "A day in Arima (our example)"),
    ("baths", "Kin no Yu and Gin no Yu: hours and closing days"),
    ("tattoos", "Tattoos in Arima"),
    ("how-to-bathe", "How to bathe"),
    ("town", "The springs and the town"),
    ("ropeway", "The ropeway to Mount Rokko"),
    ("winter", "Winter and New Year"),
    ("help", "Help: phones and emergencies"),
    ("plan", "Plan the trip"),
    ("save-offline", "Pocket Guides for the way there"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "getting-there": "Getting there", "buses": "Buses", "example-day": "A day in Arima",
    "baths": "The baths", "tattoos": "Tattoos", "how-to-bathe": "How to bathe", "town": "The town", "ropeway": "Ropeway",
    "winter": "Winter", "help": "Help", "plan": "Plan", "save-offline": "Pocket Guides", "sources": "Sources", "faq": "FAQ",
    "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "The visit in brief"),
    ("getting-there", "&#128645;", "Getting there", "Kobe, Osaka, Kyoto"),
    ("buses", "&#128652;", "Buses", "Osaka and Kyoto times"),
    ("example-day", "&#128339;", "A day in Arima", "Our example"),
    ("baths", "&#9832;&#65039;", "The baths", "Golden and silver"),
    ("tattoos", "&#9989;", "Tattoos", "The two public baths"),
    ("town", "&#127983;", "The town", "Springs, museum, park"),
    ("ropeway", "&#128673;", "Ropeway", "Up to Mount Rokko"),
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
<h2>Quick answer: Arima Onsen</h2>
<ul>
<li><strong>Where:</strong> Arima Onsen, a hot spring town in Kobe, linked by ropeway to the top of Mount Rokko, one of the &ldquo;Three Ancient Springs&rdquo; of eighth-century writing, the Kobe Tourism Bureau says.</li>
<li><strong>Tattoos:</strong> the two public baths, Kin no Yu and Gin no Yu, call themselves tattoo-friendly on the Kobe Tourism Bureau&rsquo;s pages. For other baths and the inns, ask.</li>
<li><strong>Two waters:</strong> the brown <strong>kinsen</strong> (golden spring) at Kin no Yu and the clear <strong>ginsen</strong> (silver spring) at Gin no Yu.</li>
<li><strong>From Kobe:</strong> about 30 minutes from Sannomiya or Shin-Kobe by subway and the Kobe Electric Railway (Shintetsu).</li>
<li><strong>From Osaka:</strong> about an hour by train via Sannomiya, or by highway bus from Umeda (all seats reserved).</li>
<li><strong>From Kyoto:</strong> a highway bus from the Hachijo exit, about 1 hour 15, four a day each way this winter.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From the Arima Onsen tourism association, the Kobe Tourism Bureau, the baths and Hankyu Kanko Bus, checked 5 Dec 2026.</p>
</div>"""

GETTING = """<h2 id="getting-there">Getting there from Kobe, Osaka and Kyoto</h2>
<p>Arima Onsen has its own station, Arima Onsen, on the Kobe Electric Railway (Shintetsu), about 5 minutes&rsquo; walk from the public baths. Most trips go through Kobe&rsquo;s Sannomiya; highway buses run direct from Osaka and Kyoto.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Way</th><th>From</th><th>Time</th><th>Good to know</th></tr></thead>
<tbody>
<tr><td><strong>Subway and Shintetsu</strong></td><td>Kobe Sannomiya, Shin-Kobe</td><td>About 30 min</td><td>The subway to Tanigami, then Shintetsu via Arima-guchi to Arima Onsen. Shin-Kobe is the Shinkansen station</td></tr>
<tr><td><strong>Train</strong></td><td>JR Osaka</td><td>About 1 h</td><td>The JR Kobe Line to Sannomiya, then the subway and Shintetsu as above</td></tr>
<tr><td><strong>Train</strong></td><td>Shin-Osaka</td><td>About 1 h 10</td><td>Via Sannomiya</td></tr>
<tr><td><strong>Train</strong></td><td>Hankyu or Hanshin Umeda</td><td>About 1 h 20</td><td>Via Shinkaichi; some trains run direct from Shinkaichi to Arima Onsen in the mornings and evenings</td></tr>
<tr><td><strong>Highway bus</strong></td><td>Osaka Umeda (Hankyu Sanbangai)</td><td>About 1 h</td><td>Some also stop at Shin-Osaka or Osaka (Itami) Airport. All seats reserved; times below</td></tr>
<tr><td><strong>Highway bus</strong></td><td>Kyoto Station, Hachijo exit (stop H2)</td><td>About 1 h 15</td><td>All seats reserved; times below</td></tr>
<tr><td><strong>Highway bus (Arima Express)</strong></td><td>Shin-Kobe, Sannomiya</td><td>About 30 min</td><td>A JR bus, the tourism association says; we could not read the times or fares</td></tr>
<tr><td><strong>Train</strong></td><td>JR Himeji</td><td>About 1 h 30</td><td>Via Sannomiya</td></tr>
</tbody></table></div>
<p><strong>From the airports</strong> (the tourism association&rsquo;s times):</p>
<ul>
<li><strong>Osaka (Itami) Airport:</strong> some of the Umeda buses stop there; about 30 minutes to Arima.</li>
<li><strong>Kansai Airport:</strong> about 2 hours, by the airport limousine bus to Kobe Sannomiya and on by subway and Shintetsu, or about 2 hours 10 by JR via Osaka.</li>
<li><strong>Kobe Airport:</strong> about 1 hour 10 by the Port Liner and train; a direct bus runs once a day to Arima and three times a day back.</li>
</ul>
<ul>
<li><strong>IC cards:</strong> Shintetsu takes ICOCA, PiTaPa and the other transport IC cards.</li>
<li><strong>Over New Year</strong> Shintetsu runs its weekend and holiday timetable from 29 December 2026 to 3 January 2027.</li>
</ul>
""" + sources(["assoc", "kobe", "shintetsu"])

BUSES = """<h2 id="buses">The buses from Osaka and Kyoto</h2>
<p>Hankyu Kanko Bus&rsquo;s timetables, read on 5 December 2026. <strong>All seats are reserved</strong> on both routes: buy a ticket before you board. Times can change: check your date when you book.</p>
<p><strong>Osaka (Umeda, Hankyu Sanbangai) to Arima Onsen,</strong> about an hour. Leaves Umeda &rarr; arrives Arima Onsen:</p>
<ul class="ps-times">
<li><strong>9:00</strong> &rarr; 10:00 <span>(via Shin-Osaka 9:09)</span></li>
<li><strong>9:50</strong> &rarr; 10:45</li>
<li><strong>10:10</strong> &rarr; 11:10 <span>(via Itami Airport 10:40)</span></li>
<li><strong>10:50</strong> &rarr; 11:50 <span>(via Shin-Osaka 10:59)</span></li>
<li><strong>11:50</strong> &rarr; 12:50</li>
<li><strong>12:50</strong> &rarr; 13:50</li>
<li><strong>13:20</strong> &rarr; 14:20 <span>(via Itami Airport 13:50)</span></li>
<li><strong>13:50</strong> &rarr; 14:45</li>
<li><strong>14:30</strong> &rarr; 15:30 <span>(via Shin-Osaka 14:39)</span></li>
<li><strong>15:20</strong> &rarr; 16:15</li>
<li><strong>16:20</strong> &rarr; 17:20 <span>(via Itami Airport 16:50)</span></li>
</ul>
<p><strong>Back from Arima Onsen to Umeda.</strong> Leaves Arima Onsen &rarr; arrives Umeda:</p>
<ul class="ps-times">
<li><strong>10:25</strong> &rarr; 11:20</li>
<li><strong>11:10</strong> &rarr; 12:10 <span>(via Shin-Osaka 12:01)</span></li>
<li><strong>11:30</strong> &rarr; 12:25</li>
<li><strong>12:15</strong> &rarr; 13:15 <span>(via Itami Airport 12:45)</span></li>
<li><strong>13:10</strong> &rarr; 14:05</li>
<li><strong>14:10</strong> &rarr; 15:05</li>
<li><strong>14:40</strong> &rarr; 15:40</li>
<li><strong>15:10</strong> &rarr; 16:05</li>
<li><strong>15:55</strong> &rarr; 16:55</li>
<li><strong>16:40</strong> &rarr; 17:40 <span>(via Itami Airport 17:10)</span></li>
<li><strong>17:40</strong> &rarr; 18:35</li>
</ul>
<p><strong>Kyoto Station (Hachijo exit, stop H2) and Arima Onsen,</strong> about 1 hour 15. From 1 December 2026 to 31 March 2027 two extra seasonal trips run, so there are four a day each way:</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Direction</th><th>Leaves</th><th>Arrives</th></tr></thead>
<tbody>
<tr><td>Kyoto to Arima</td><td>9:30, 12:30, 15:10, 17:10</td><td>10:45, 13:45, 16:25, 18:25</td></tr>
<tr><td>Arima to Kyoto</td><td>9:20, 11:30, 14:20, 17:20</td><td>10:35, 12:45, 15:35, 18:35</td></tr>
</tbody></table></div>
<p>Seats go on sale at 9:00 on the same date of the month before. Our <a href="/blog/osaka-station-guide?src=__SRCQ__">Shin-Osaka and Osaka Station guide</a> and <a href="/blog/kyoto-station-guide?src=__SRCQ__">Kyoto Station guide</a> have the exits, lockers and help at the other end.</p>
""".replace("__SRCQ__", SRCQ) + sources(["hankyu"])

DAY = """<h2 id="example-day">A day in Arima (our example)</h2>
<p>This is <strong>our own example</strong>, put together from the official times above, not an official plan. Check the baths&rsquo; closing Tuesdays against the day you go.</p>
<ol>
<li><strong>9:50</strong> bus from Umeda, at Arima Onsen at <strong>10:45</strong> (from Kyoto, the <strong>9:30</strong> bus arrives at 10:45 too).</li>
<li><strong>Morning:</strong> a map at the tourist information center, then the brown water at <strong>Kin no Yu</strong> (open from 8:00), with the footbath next door.</li>
<li><strong>Midday:</strong> the springs around the town, starting with the Tenjin spring as the Kobe Tourism Bureau suggests, and the Taiko no Yudono-kan museum (9:00 to 17:00).</li>
<li><strong>Afternoon:</strong> the clear water at <strong>Gin no Yu</strong>, or the ropeway up Mount Rokko (last car down 17:10 in winter).</li>
<li><strong>15:55</strong> or <strong>17:40</strong> bus back to Umeda (16:55 or 18:35), or the <strong>17:20</strong> bus to Kyoto (18:35).</li>
</ol>
""" + sources(["hankyu", "kingin", "kobe", "ropeway"])

BATHS = """<h2 id="baths">Kin no Yu and Gin no Yu: hours and closing days</h2>
<p>Arima has two public day baths (sotoyu), each with its own water, about 5 minutes&rsquo; walk from Arima Onsen Station:</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Bath</th><th>Open</th><th>Closed on</th><th>The water</th></tr></thead>
<tbody>
<tr><td><strong>Kin no Yu</strong> (金の湯)</td><td>8:00 to 22:00 (last entry 21:30)</td><td>The 2nd and 4th Tuesday, and 1 January</td><td>Kinsen, the golden spring: iron and salt, clear when it comes out, then it turns brown; strongly salty</td></tr>
<tr><td><strong>Gin no Yu</strong> (銀の湯)</td><td>9:00 to 21:00 (last entry 20:30)</td><td>The 1st and 3rd Tuesday, and 1 January</td><td>Ginsen, the silver spring: carbonated and radium springs, clear. A steam sauna too</td></tr>
</tbody></table></div>
<ul>
<li><strong>Public holidays:</strong> when a closing Tuesday is a holiday, the bath opens and closes the next day instead.</li>
<li><strong>What to bring:</strong> body soap, shampoo and hair dryers are there; towels are sold, so bring one if you like.</li>
<li><strong>Tickets:</strong> pay at each bath, for a fee, or buy a ticket for both baths (another adds the museum). Entry may be limited when it is busy.</li>
<li><strong>The footbath</strong> next to Kin no Yu is free and keeps Kin no Yu&rsquo;s hours and closing days.</li>
<li><strong>Closures:</strong> none announced for this winter on the baths&rsquo; own site when we read it on 5 December 2026.</li>
<li><strong>Taiko no Yu</strong> is a large private day spa, &ldquo;the biggest hot spring resort in Arima Onsen&rdquo; on the Kobe Tourism Bureau&rsquo;s page, with 26 baths and stone saunas, a restaurant and a food court; towels and bathwear are provided. We could not read its current hours or rules, so check before you go.</li>
</ul>
""" + sources(["kingin", "assoc", "kobe"])

TATTOOS = """<h2 id="tattoos">Tattoos in Arima</h2>
<div class="ps-ok" role="note">
<strong class="h">Tattoos are welcome at Kin no Yu and Gin no Yu</strong>
<p>The Kobe Tourism Bureau&rsquo;s pages for both public baths say: &ldquo;We are a tattoo-friendly facility and welcome all guests to enjoy our springs.&rdquo;</p>
</div>
<ul>
<li><strong>Taiko no Yu and the inns&rsquo; own baths:</strong> we found no official word. Ask them before you go or book.</li>
<li><strong>Elsewhere in Japan</strong> rules differ by bath. Our <a href="/blog/japan-onsen-guide?src=__SRCQ__">onsen guide</a> has what JNTO says and how to check.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["kobe"])

HOWTO = """<h2 id="how-to-bathe">How to bathe</h2>
<p>New to Japanese baths? Wash at the showers before you get in, and keep the small towel out of the water. Our <a href="/blog/japan-onsen-guide?src=__SRCQ__#how-to-bathe">onsen guide</a> has JNTO&rsquo;s steps one by one, with what to do about tattoos elsewhere and how to stay well in hot water.</p>
""".replace("__SRCQ__", SRCQ)

TOWN = """<h2 id="town">The springs and the town</h2>
<ul>
<li><strong>History:</strong> the tourism association says Arima is Japan&rsquo;s oldest hot spring, with the visit of Emperor Jomei in 631 recorded in the Nihon Shoki; the springs are not volcanic. Toyotomi Hideyoshi loved them, the Kobe Tourism Bureau says.</li>
<li><strong>The water:</strong> of the ten main kinds of medicinal spring the Ministry of the Environment lists, Arima&rsquo;s water has eight, the association says (all but sulphur and acidic springs).</li>
<li><strong>The springs:</strong> the Kobe Tourism Bureau suggests touring all seven springs around the town, beginning with the Tenjin spring.</li>
<li><strong>Taiko no Yudono-kan:</strong> a Kobe city museum over the excavated remains of Hideyoshi&rsquo;s steam bath and rock bath. Open 9:00 to 17:00 (last entry 16:30), closed on the 2nd Wednesday of the month.</li>
<li><strong>Zuihoji Park:</strong> pines and maples, autumn colour and cherry blossoms in spring, and Hideyoshi&rsquo;s stone go board.</li>
<li><strong>To take home:</strong> tansan senbei (carbonated crackers), sansho pepper goods, Arima brushes and bamboo work. Arima geiko still perform, the Kobe Tourism Bureau says.</li>
<li><strong>Arima Onsen Tourism Information Center:</strong> open 9:30 to 17:00 all year, with shorter hours over New Year.</li>
</ul>
""" + sources(["assoc", "kobe", "kingin"])

ROPEWAY = """<h2 id="ropeway">The ropeway to Mount Rokko</h2>
<ul>
<li><strong>The Rokko-Arima Ropeway</strong> runs from its Arima Onsen station to the Rokko summit station (Rokko Garden Terrace) in 12 minutes, every 20 minutes, more often when it is busy.</li>
<li><strong>Winter hours</strong> (1 December to 19 March): 9:30 to 17:10 (last car), every day. It may stop in strong wind.</li>
<li><strong>From Arima Onsen Station</strong> to the ropeway is about 15 minutes on foot. The ropeway stations are barrier-free, but there are steps and steep slopes around them.</li>
<li><strong>On to Kobe:</strong> at the top, the Rokko Sanjo bus runs to the Rokko Cable, which goes down to the city, so you can come in one way and leave the other.</li>
</ul>
""" + sources(["ropeway"])

WINTER = """<h2 id="winter">Winter and New Year</h2>
<ul>
<li><strong>1 January:</strong> Kin no Yu and Gin no Yu are both closed.</li>
<li><strong>Trains:</strong> Shintetsu runs its weekend and holiday timetable from 29 December 2026 to 3 January 2027.</li>
<li><strong>The tourist information center</strong> keeps shorter hours over New Year.</li>
<li><strong>Buses from Kyoto:</strong> the four-a-day winter timetable runs to 31 March 2027.</li>
<li><strong>The Christmas tree</strong> in the town is lit from 28 November 2026, the tourism association says.</li>
<li><strong>Snow:</strong> the Kobe Tourism Bureau writes of Arima&rsquo;s &ldquo;snowscapes of winter&rdquo;. Shoes with grip help in snow, and our <a href="/blog/winter-travel-packing-list?src=__SRCQ__">winter packing list</a> has the rest.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["kingin", "shintetsu", "kobe", "hankyu", "assoc"])

HELP = """<h2 id="help">Help: phones and emergencies</h2>
<ul>
<li><strong>In town:</strong> the Arima Onsen Tourism Information Center, 9:30 to 17:00.</li>
<li><strong>Emergencies:</strong> police <a href="tel:110">110</a>; fire and ambulance <a href="tel:119">119</a>. The Japan Visitor Hotline, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day in English, Chinese and Korean.</li>
</ul>
""" + sources(["kobe", "jnto"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Leaving from Osaka or Kyoto, our <a href="/blog/osaka-station-guide?src=__SRCQ__">Shin-Osaka and Osaka Station guide</a> and <a href="/blog/kyoto-station-guide?src=__SRCQ__">Kyoto Station guide</a> have the exits and lockers. New to onsen? Our <a href="/blog/japan-onsen-guide?src=__SRCQ__">onsen guide</a> covers how to bathe and the other onsen towns we cover, and Hyogo&rsquo;s other onsen town, <a href="/blog/kinosaki-onsen?src=__SRCQ__">Kinosaki Onsen</a>, is a direct train from Kyoto or Osaka. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

_PG = ("<a class=\"ps-btn2\" href=\"/%s-pocket?src=__SRCQ__\" onclick=\"try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}\" "
       "style=\"display:inline-block;text-decoration:none;margin:0 8px 8px 0;\">%s</a>")
SAVE_BOX = ("""<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">Pocket Guides for the way there: no app, works offline</h3>
<p>The trains and buses to Arima leave from Osaka and Kyoto. Each Pocket Guide has the exits, the platforms, lockers and help on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p>""" + "\n".join(_PG % (k, n) for k, n in (("osaka", "Shin-Osaka and Osaka Pocket Guide"), ("kyoto", "Kyoto Station Pocket Guide"))) + """</p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""").replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 5 December 2026 against the Arima Onsen tourism association, the Kobe Tourism Bureau, the baths&rsquo; and museum&rsquo;s own pages, Hankyu Kanko Bus, the Kobe Electric Railway, Kobe Rope and JNTO. Where an official page did not tell us something (the Arima Express bus times, the Shintetsu train times, Taiko no Yu&rsquo;s hours and rules, the inns&rsquo; own tattoo rules) we say so or leave it out instead of guessing. There are no prices on this page; bath, museum, bus and ropeway prices change, and the official pages show them. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>5 Dec 2026:</strong> first version: getting there, the buses from Osaka and Kyoto, an example day, Kin no Yu and Gin no Yu, tattoos, how to bathe, the springs and the town, the ropeway, winter and New Year, and help.</li>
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
    + _card("Onsen in Japan: How to Bathe and Where to Go", "How to bathe, what the official guides say about tattoos, and the onsen towns we cover.", "/blog/japan-onsen-guide", "Travel Tips")
    + _card("Shin-Osaka and Osaka Station Guide", "The exits, platforms, lockers and help where the trains and buses to Arima leave.", "/blog/osaka-station-guide", "Station Guide")
    + _card("Kinosaki Onsen", "Direct trains from Kyoto and Osaka, the public baths that allow tattoos, yukata and winter.", "/blog/kinosaki-onsen", "Destination Guide")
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




GYG_Q = "arima onsen"   # widget results checked 5 Dec 2026: Arima Onsen and Mt Rokko tours
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Tours to Arima Onsen")
           .replace("__BLURB__", "Guided trips to Arima Onsen and Mount Rokko, as listed by our partner. Check what is included, whether bath entry is part of it, the meeting point and the pick-up before you book.")
           .replace("__MORE__", "See more Arima Onsen tours")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w140's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Arima Onsen day trips from Osaka", "arima onsen day trip osaka"),
             ("Mount Rokko and Arima tours", "mount rokko arima")]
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
    '<p>Arima Onsen is a hot spring town in Kobe, a ropeway ride from the top of Mount Rokko and about an hour from Osaka and a bus ride from Kyoto. '
    'It has two kinds of water, the brown &ldquo;golden&rdquo; kinsen and the clear &ldquo;silver&rdquo; ginsen, and two public baths, '
    'Kin no Yu and Gin no Yu, that welcome tattoos. This guide puts the official answers in one place: getting there, the bus times, '
    'the baths and their closing days, tattoos, the town, the ropeway and winter, with a clear note where we could not confirm something.</p>',
    toc_html,
    QUICK,
    GETTING,
    GYG_BOX,
    GYG_PICKS_ROW,
    BUSES,
    DAY,
    BATHS,
    TATTOOS,
    HOWTO,
    TOWN,
    ROPEWAY,
    WINTER,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>More onsen towns?</strong> Our <a href="/blog/japan-onsen-guide">onsen guide</a> has how to bathe and the onsen towns we cover, '
    'from Kinosaki and Kusatsu to Beppu.\n</div>',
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "arima-kinsen", 5 Dec 2026)
    __import__("hero_scene").scene("arima-kinsen"),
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
for _bad in ("Kounotori", "Yumepa", "Satono-yu", "Onsenji", "Mandara-yu", "SOZORO", "Toyooka", "Yubatake", "Ueno", "kinosaki-pocket"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the Arima Onsen article: %r" % _bad)
# no prices in our own words (owner's rule): no fare on this page, so no ps-fare at all
if re.findall(r'<span class="ps-fare">', _vis):
    die("no fares on this page (arima-sources.md): a ps-fare span was found")
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text)
if _yen:
    die("a price in the body copy: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the note's rules and limits (arima-sources.md): said, not guessed
for _need in ("tattoo-friendly facility", "we found no official word", "all seats are reserved", "our own example",
              "2nd and 4th Tuesday", "1st and 3rd Tuesday", "1 January", "9:30 to 17:10", "may stop in strong wind",
              "we could not read the times or fares", "29 December 2026", "31 March 2027", "12 minutes", "8:00 to 22:00",
              "9:00 to 21:00", "eight", "we could not read its current hours"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# not verified or prices kept off the page (arima-sources.md): bath, museum, bus and ropeway prices, Taiko no Yu's old
# hours, the 2015 article's "7 out of the 9", Arima Express and Shintetsu times
for _w in ("800", "650", "550", "1,200", "1,000", "1,400", "1,250", "1,100", "2,000", "2,520", "1,260", "10:00 to 22:00",
           "7 out of the 9", "seven of the nine", "tattoo-friendly inn", "Taiko no Yu is tattoo", "last train"):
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
for _p in ("kyoto-pocket.html", "osaka-pocket.html", "japan.html", "japan-budget.html", "blog/kyoto-station-guide.html",
           "blog/osaka-station-guide.html", "blog/japan-onsen-guide.html", "blog/kinosaki-onsen.html", "blog/winter-travel-packing-list.html",
           "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/kinosaki-onsen" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Kinosaki Onsen card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Arima Onsen: title card with a steaming pool of brown golden water at dusk" width="680" height="340" loading="lazy">\n'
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
    """A dark title card in the style of the other route cards: the name, a pool of the brown golden water, steam and lamps."""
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
    c0, c1 = (15, 15, 35), (52, 57, 108)
    for y in range(H * S):
        for x in range(W * S):
            t_ = min(1.0, max(0.0, (x / (W * S)) * 0.4 + (y / (H * S)) * 0.6))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t_) for i in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    d.text((44 * S, 62 * S), "Arima", font=ImageFont.truetype(fb, 50 * S), fill=(255, 255, 255))
    d.text((44 * S, 122 * S), "Onsen", font=ImageFont.truetype(fb, 36 * S), fill=(255, 255, 255))
    d.text((46 * S, 182 * S), "Kobe, from Osaka and Kyoto", font=ImageFont.truetype(fb, 22 * S), fill=(220, 226, 246))
    d.text((46 * S, 224 * S), "Buses, the two baths, tattoos", font=ImageFont.truetype(fr, 19 * S), fill=(201, 209, 240))

    def E(box, c):
        d.ellipse(tuple(v * S for v in box), fill=c)
    for x, w_, h_ in ((420, 70, 46), (500, 60, 40), (590, 80, 50)):                            # houses on the slope
        d.rectangle((x * S, (250 - h_) * S, (x + w_) * S, 250 * S), fill=(104, 67, 48))
        d.polygon([((x - 6) * S, (252 - h_) * S), ((x + w_ / 2) * S, (238 - h_) * S), ((x + w_ + 6) * S, (252 - h_) * S)], fill=(43, 27, 20))
        for k in range(w_ // 22):
            d.rectangle(((x + 7 + k * 22) * S, (258 - h_) * S, (x + 22 + k * 22) * S, (268 - h_) * S), fill=(255, 207, 115))
    d.rectangle((400 * S, 250 * S, 680 * S, 340 * S), fill=(58, 48, 70))                       # the ground
    E((420, 270, 660, 330), (154, 147, 170))                                                    # the stone rim
    E((436, 278, 644, 322), (180, 96, 40))                                                      # the brown golden water
    for x, y, r in ((500, 250, 26), (540, 226, 32), (580, 250, 24), (530, 196, 30), (560, 170, 26)):
        E((x - r, y - r * 0.6, x + r, y + r * 0.6), (255, 255, 255, 60))                         # steam
    for x in (414, 666):                                                                        # lamps
        E((x - 16, 222, x + 16, 254), (255, 217, 138, 80))
        d.rectangle(((x - 5) * S, 232 * S, (x + 5) * S, 244 * S), fill=(255, 227, 160))
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-arima-link): a sentence before "Leaving Kyoto by train or bus" in the Kyoto Station guide and
#      before "Leaving Osaka by train" in the Osaka Station guide (after the Kinosaki sentence). Checked before anything is written.
CALLOUT = ('<p class="ps-arima-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
           'font-size:0.92rem;margin:20px 0;">%s</p>')
LINK_A = '<a href="/blog/arima-onsen?src=%s" style="color:#00C9A7;text-decoration:underline;">%s</a>'
LINKS = [
    ("kyoto-station-guide.html", '<h2 id="leaving">Leaving Kyoto by train or bus</h2>',
     CALLOUT % ("A highway bus runs from the Hachijo side of Kyoto Station to Arima Onsen, Kobe&rsquo;s hot spring town, in about 1 hour 15. Our "
     + LINK_A % ("kyoto_arima", "Arima Onsen guide") + " has the times, the two public baths and tattoos.")
     + "\n" + '<h2 id="leaving">Leaving Kyoto by train or bus</h2>'),
    ("osaka-station-guide.html", '<h2 id="leaving">Leaving Osaka by train</h2>',
     CALLOUT % ("Arima Onsen, Kobe&rsquo;s hot spring town, is about an hour away by train via Sannomiya or by bus from Umeda. Our "
     + LINK_A % ("osaka_arima", "Arima Onsen guide") + " has the times, the two public baths and tattoos.")
     + "\n" + '<h2 id="leaving">Leaving Osaka by train</h2>'),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-arima-link" in _txt:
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
    changed.append(_f + " (link to the Arima Onsen article)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
