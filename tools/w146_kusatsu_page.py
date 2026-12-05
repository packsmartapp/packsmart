#!/usr/bin/env python3
"""
w146: new page /blog/kusatsu-onsen (5 Dec 2026, owner's go-ahead: "start with Kusatsu", the next snowy onsen after Ginzan).
Kusatsu Onsen in Gunma in winter 2026/27: what is closed or changed this winter in a warning box (Route 292 over to Shiga
Kogen until 21 April 2027, the Yugama crater area, the December closures of the three big baths, the bus timetable change
on 26 December); getting there from Tokyo (the Limited Express Kusatsu-Shima from Ueno and the JR Bus Kanto local bus from
Naganohara-Kusatsuguchi, its fare under D64 (JR Bus Kanto, checked 5 Dec 2026); local trains via Takasaki; the express bus
from Busta Shinjuku without times); the trains (JR East timetables); our own example of a night in Kusatsu (labelled);
Yubatake, its winter lights and the free baths; the three big day baths with their winter hours and closures; how to bathe
in the acidic water; the yumomi show; staying the night; snow, roads and the volcano; help. An article without its own
Pocket Guide: it points to the Ueno Station guide and its Pocket Guide. Built from the Ginzan generator (w145): same
template, helpers, TOC tiles, FAQ, related posts and the one Sources list. Official sources are NAMED in plain text, never
linked (D59).

Run from the repo root:  python3 tools/w146_kusatsu_page.py   (right after w145 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (the hub card after the Ginzan card), w75 (Packy, topic
"japan", starters "kusatsu"), w76, w77, w79, w87, w92, w137, w97 and w72 (see CLAUDE.md). A card on /blog and a sitemap
entry (this script). Links in, written here (marker ps-kusatsu-link, idempotent): a sentence before "Plan the trip" in the
Ginzan (w145) and Snow Monkey Park (w144) articles, and one before "Sources" in the Ueno Station guide.

Facts: ONLY from docs/research/kusatsu-sources.md (read 5 Dec 2026: the Kusatsu Onsen Tourism Association's pages on
Yubatake, the free and communal baths, the yumomi show, the illumination, Route 292 and the Yugama crater; the Kusatsu
Tourism Public Corporation's pages on the three day baths, their winter hours and closures, the three-bath ticket and how
to bathe; Kusatsu town's volcano and loop bus notices; JR Bus Kanto's Naganohara timetable from 26 Dec 2026, fare table
and express bus notice; JR East's Kusatsu-Shima train pages; the JAPAN RAIL PASS official site), plus 110, 119 and the
Japan Visitor Hotline from japan-basics-sources.md. The note's "Gaps" section is obeyed: no express bus times or fares,
no walking time from the bus terminal, no tattoo rules, no yumomi afternoon times, no snow normals, no ski area facts.
Body copy carries no prices except the local bus fare (D64, in the getting-there table only); baths, the show and the
three-bath ticket are "a fee". Partner names never appear in our own words (D47).

Partner blocks (no Klook, no Booking.com, no luggage storage, no transfer box, no car rental): a tours box with a search
for "kusatsu onsen" (placement gyg-kusatsu-onsen, cmp ps-kusatsu-onsen) after the getting-there section, and a row of two
targeted searches under it (placement gyg-kusatsu-onsen-picks, cmp -1 and -2); the eSIM tiles copied from the Japan guide
(placement airalo-kusatsu-onsen) before "Plan the trip". SafetyWing from w64.

Hero: a drawn scene of the Yubatake at night, the wooden channels, a cascade into a green-blue pool, steam, lit inns and
lamps, snow, no people (tools/hero_scene.py, kind "kusatsu-yubatake"). The blog card image
public/images/kusatsu-onsen-card-680.webp is drawn here with Pillow (title, the channels and steam); an existing copy is
kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/kusatsu-onsen.html from the site template plus new body content.
  2. Makes public/images/kusatsu-onsen-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Ginzan Onsen card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the link sentences (marker ps-kusatsu-link) to the Ginzan, Snow Monkey Park and Ueno Station pages.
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
SLUG = "kusatsu-onsen"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-05"
READ_MIN = 12   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_kusatsu"   # ?src= on our own links from this page

TITLE = "Kusatsu Onsen in Winter 2026/27: Trains from Tokyo, the Baths and Yubatake | PackSmart Blog"
H1 = "Kusatsu Onsen in Winter 2026/27"
DESC = ("Kusatsu Onsen this winter: the train and bus from Tokyo, Yubatake and its lights, the free baths, the three big baths, "
        "the yumomi show and what is closed.")
KEYWORDS = ("Kusatsu Onsen, Kusatsu Onsen winter, Kusatsu Onsen from Tokyo, Yubatake, Kusatsu yumomi, Sainokawara, Otaki-no-yu, "
            "Goza-no-yu, Kusatsu-Shima, Naganohara-Kusatsuguchi, Gunma onsen")
CARD_IMG = "kusatsu-onsen-card-680.webp"
CARD_TEXT = ("The onsen town in Gunma this winter: the train and bus from Ueno, Yubatake and its lights, the free baths, "
             "the three big baths and the yumomi show.")


if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 5 December 2026; the URLs are in
#      docs/research/kusatsu-sources.md.
CHECKED = "Checked 5 December 2026."
SRC = {
    "assoc": "Kusatsu Onsen Tourism Association: Yubatake, Yukemuri-tei and the Onsen-mon footbath, the communal baths, the Netsu-no-yu yumomi show and yumomi experience, the Yubatake illumination 2026, and the Route 292 and Yugama notices",
    "baths": "Kusatsu Tourism Public Corporation: Otaki-no-yu, Goza-no-yu and Sainokawara open-air bath (guides, winter hours, closures), the three-bath ticket, and how to bathe",
    "town": "Kusatsu town: the Kusatsu-Shirane volcano notice (15 May 2026) and the town loop bus detour notice",
    "jrb": "JR Bus Kanto: the Naganohara-Kusatsuguchi to Kusatsu Onsen timetable from 26 December 2026, the fare table from 1 December 2026, and the Joshu Yumeguri winter notice",
    "jre": "JR East: Limited Express Kusatsu-Shima train timetables and the Naganohara-Kusatsuguchi station timetable (December 2026)",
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
    ("How do I get from Tokyo to Kusatsu Onsen?",
     "Take the Limited Express Kusatsu-Shima from Ueno to Naganohara-Kusatsuguchi, then the JR Bus Kanto bus to the Kusatsu Onsen bus "
     "terminal, about 25 minutes. Kusatsu-Shima 1 leaves Ueno at 10:00 and reaches Naganohara-Kusatsuguchi at 12:18; Kusatsu-Shima 3 "
     "leaves at 12:10 and arrives at 14:34 (JR East's December timetable). All ordinary seats are reserved. The bus meets most trains."),
    ("Do I need to book the bus from Naganohara-Kusatsuguchi?",
     "No, and you cannot. JR Bus Kanto says passengers board in the order they queue at the stop, and that a full bus cannot take more, "
     "because every passenger needs a seat. You pay on board when you get off, and IC cards such as Suica work."),
    ("Is Kusatsu Onsen covered by the Japan Rail Pass?",
     "The JAPAN RAIL PASS official site says the pass covers JR limited express trains, so the Kusatsu-Shima is covered (book a seat). "
     "It also covers JR Bus local lines, excluding some, and says validity for particular routes can change, so ask at the bus or a JR "
     "ticket office. Express buses are not listed."),
    ("Is the Yubatake lit up in winter?",
     "Yes. The Kusatsu Onsen Tourism Association lists the Yubatake illumination from 21 November 2026 until late February 2027, lit "
     "from 17:00 to midnight, with a tree about 13 metres tall."),
    ("Are there free baths in Kusatsu?",
     "Yes. Yukemuri-tei by the Yubatake is a free hand and foot bath, open 24 hours, and there is a free footbath at the Onsen-mon square. "
     "The communal baths Shirahata-no-yu, Chiyo-no-yu and Jizo-no-yu are free too, but they are run by local people for their daily "
     "bath: follow the manners, bring no valuables (there are no lockers), and expect cleaning times in the mornings."),
    ("When is the yumomi show in winter?",
     "From 1 December 2026 to 28 February 2027 the morning shows at Netsu-no-yu are at 10:00, 10:30 and 11:00, with three more in the "
     "afternoon; check those times at Netsu-no-yu. Tickets are sold only at the counter from 30 minutes before each show, cash or PayPay "
     "only, and there are no bookings."),
    ("Can I visit the Yugama crater lake this winter?",
     "No. The tourism association says the restriction of about 500 metres around the Yugama crater continues, with no date for reopening, "
     "and the walking trails around Yugama and Motoshirane are closed. Route 292 over the mountain is closed in winter until 21 April 2027 "
     "(planned)."),
    ("Is there mixed bathing at Sainokawara?",
     "On Fridays from 17:30 to 20:00 the men's open-air bath is mixed, except on certain days, according to the bath's own page. The "
     "changing rooms are separate."),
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
    "about": [{"@type": "Place", "name": "Kusatsu Onsen"}, {"@type": "Place", "name": "Yubatake"},
              {"@type": "Place", "name": "Naganohara-Kusatsuguchi Station"}, {"@type": "Place", "name": "Sainokawara open-air bath"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Kusatsu Onsen in Winter", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: Kusatsu Onsen this winter"),
    ("this-winter", "What is closed or changed this winter"),
    ("getting-there", "Getting there from Tokyo"),
    ("from-tokyo", "The trains: Kusatsu-Shima from Ueno"),
    ("example-day", "A night in Kusatsu (our example)"),
    ("yubatake", "Yubatake and the free baths"),
    ("baths", "The three big day baths"),
    ("how-to-bathe", "How to bathe in Kusatsu's water"),
    ("yumomi", "The yumomi show"),
    ("stay", "Staying the night"),
    ("weather", "Snow, roads and the volcano"),
    ("help", "Help: phones and emergencies"),
    ("plan", "Plan the trip"),
    ("save-offline", "The Ueno Pocket Guide"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "this-winter": "This winter", "getting-there": "Getting there", "from-tokyo": "Trains",
    "example-day": "A night in Kusatsu", "yubatake": "Yubatake", "baths": "Day baths", "how-to-bathe": "How to bathe",
    "yumomi": "Yumomi", "stay": "Staying", "weather": "Snow", "help": "Help", "plan": "Plan", "save-offline": "Pocket Guide",
    "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "The visit in brief"),
    ("this-winter", "&#10052;&#65039;", "This winter", "Closures and dates"),
    ("getting-there", "&#128645;", "Getting there", "Train and bus"),
    ("example-day", "&#128339;", "A night in Kusatsu", "Our example"),
    ("yubatake", "&#9832;&#65039;", "Yubatake", "Lights, free baths"),
    ("baths", "&#128704;", "Day baths", "Hours and closures"),
    ("yumomi", "&#127926;", "Yumomi", "The show"),
    ("weather", "&#127784;&#65039;", "Snow and roads", "Route 292, the volcano"),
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
<h2>Quick answer: Kusatsu Onsen this winter</h2>
<ul>
<li><strong>Where:</strong> Kusatsu Onsen, a hot spring town in the mountains of Gunma Prefecture, built around the <strong>Yubatake</strong>, where the hot water runs down wooden channels in clouds of steam.</li>
<li><strong>From Tokyo:</strong> the Limited Express <strong>Kusatsu-Shima</strong> from <strong>Ueno</strong> to <strong>Naganohara-Kusatsuguchi</strong>, about two hours twenty, then the <strong>JR Bus Kanto bus</strong> to the Kusatsu Onsen bus terminal, about 25 minutes.</li>
<li><strong>The bus:</strong> no booking; queue at the stop, pay when you get off, IC cards such as Suica work.</li>
<li><strong>Free to try:</strong> the hand and foot bath by the Yubatake (open 24 hours), and three communal baths run by local people.</li>
<li><strong>The Yubatake is lit</strong> from 17:00 to midnight until late February 2027.</li>
<li><strong>Closed this winter:</strong> Route 292 over to Shiga Kogen (until 21 April 2027, planned) and the area around the Yugama crater lake.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From the Kusatsu Onsen Tourism Association, the Kusatsu Tourism Public Corporation, JR Bus Kanto and JR East, checked 5 Dec 2026.</p>
</div>"""

WINTER = """<h2 id="this-winter">What is closed or changed this winter</h2>
<div class="ps-warn" role="note">
<strong class="h">Check these dates before you go</strong>
<p><strong>Route 292 (the Shiga-Kusatsu road) is closed in winter</strong> between the Tenguyama gate and Shibu Pass, from 11 November 2026 until 10:00 on 21 April 2027 (planned). There is no road over the mountain to Shiga Kogen until then.</p>
<p><strong>The Yugama crater lake is off limits.</strong> The tourism association says the restriction of about 500 metres around the crater continues, with no date for reopening, and the walking trails around Yugama and Motoshirane are closed.</p>
<p><strong>The big baths close for maintenance in December:</strong> Sainokawara 7 to 9 December, Goza-no-yu 10 to 11 December, Otaki-no-yu 14 to 18 December 2026.</p>
</div>
<ul>
<li><strong>Winter hours</strong> at the three big baths run from 1 December 2026 to 31 March 2027 (see <a href="#baths">the day baths</a>).</li>
<li><strong>A new bus timetable</strong> from Naganohara-Kusatsuguchi starts on 26 December 2026, with some extra buses from then until 31 March.</li>
<li><strong>The town loop bus</strong> does not stop at Yubatake Shirahata-no-yu-mae, Otaki-no-yu and two other stops on its A course from 24 November to 22 December 2026, because of road works.</li>
<li><strong>The yumomi show</strong> starts later in the morning from 1 December 2026 to 28 February 2027 (see <a href="#yumomi">the show</a>).</li>
</ul>
""" + sources(["assoc", "baths", "town", "jrb"])

GETTING = """<h2 id="getting-there">Getting there from Tokyo</h2>
<p>There is no railway station in Kusatsu itself. The station is <strong>Naganohara-Kusatsuguchi</strong> on the JR Agatsuma Line, and a JR Bus Kanto bus runs from there up to the <strong>Kusatsu Onsen bus terminal</strong> (JR Bus Kanto, checked 5 December 2026).</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Way</th><th>From</th><th>Ticket</th><th>Good to know</th></tr></thead>
<tbody>
<tr><td><strong>Limited Express Kusatsu-Shima</strong>, then the <strong>bus</strong></td><td>Ueno</td><td>Train: a reserved seat (all ordinary seats are reserved). Bus: <span class="ps-fare">900 yen one way</span>, paid on board when you get off; IC cards such as Suica work</td><td>Two trains a day each way, plus extra trains on certain days. The bus meets most trains and takes about 25 minutes. No bus bookings: queue at the stop</td></tr>
<tr><td><strong>Local trains via Takasaki</strong>, then the <strong>bus</strong></td><td>Takasaki</td><td>Train fare, plus the bus as above</td><td>JR East&rsquo;s timetable shows local trains on the Agatsuma Line between Takasaki and Naganohara-Kusatsuguchi through the day; you reach Takasaki by Shinkansen or on the Takasaki Line</td></tr>
<tr><td><strong>Express bus</strong> (Joshu Yumeguri)</td><td>Busta Shinjuku</td><td>A booked express bus ticket</td><td>JR Bus Kanto runs it to Kusatsu Onsen; check the times and the fare when you book. The Japan Rail Pass does not list express buses</td></tr>
</tbody></table></div>
<ul>
<li><strong>The bus fills up:</strong> JR Bus Kanto says passengers board in the order they queue, and because every passenger needs a seat, a full bus cannot take more.</li>
<li><strong>The Japan Rail Pass</strong> covers JR limited express trains, so the Kusatsu-Shima is covered with a seat reservation. It also covers JR Bus local lines, excluding some, and says that can change for particular routes: ask at the bus or a JR ticket office (JAPAN RAIL PASS official site).</li>
<li><strong>Help with the bus:</strong> the JR Bus Kanto Naganohara office (phone under <a href="#help">Help</a>).</li>
</ul>
""" + sources(["jrb", "jre", "jrp"])

FROMTOKYO = """<h2 id="from-tokyo">The trains: Kusatsu-Shima from Ueno</h2>
<p>The Limited Express <strong>Kusatsu-Shima</strong> runs from <strong>Ueno</strong> (track 14) through Omiya and Takasaki to <strong>Naganohara-Kusatsuguchi</strong>, where it ends. These trains run every day in JR East&rsquo;s December 2026 timetable:</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Train</th><th>Leaves</th><th>Arrives</th></tr></thead>
<tbody>
<tr><td>Kusatsu-Shima 1</td><td>Ueno 10:00</td><td>Naganohara-Kusatsuguchi 12:18</td></tr>
<tr><td>Kusatsu-Shima 3</td><td>Ueno 12:10</td><td>Naganohara-Kusatsuguchi 14:34</td></tr>
<tr><td>Kusatsu-Shima 2</td><td>Naganohara-Kusatsuguchi 13:07</td><td>Ueno 15:26</td></tr>
<tr><td>Kusatsu-Shima 4</td><td>Naganohara-Kusatsuguchi 15:43</td><td>Ueno 18:09</td></tr>
</tbody></table></div>
<p>Extra Kusatsu-Shima trains back towards Tokyo run on certain days in December, January and February, one of them to Shinjuku; check your date in JR East&rsquo;s timetable. Our <a href="/blog/ueno-station-guide?src=__SRCQ__">Ueno Station guide</a> has the platforms, exits and lockers there.</p>
""".replace("__SRCQ__", SRCQ) + sources(["jre"])

DAY = """<h2 id="example-day">A night in Kusatsu (our example)</h2>
<p>This is <strong>our own example</strong>, put together from the official times above, not an official plan. A day trip leaves less than two hours in the town between the trains, so we suggest a night. The bus times are from JR Bus Kanto&rsquo;s timetable from 26 December 2026; before that, check the times at the stop.</p>
<ol>
<li><strong>Day 1, 10:00</strong> Kusatsu-Shima 1 from Ueno, <strong>12:18</strong> at Naganohara-Kusatsuguchi; the <strong>12:31</strong> bus, at the Kusatsu Onsen bus terminal at about <strong>12:55</strong>.</li>
<li><strong>Afternoon:</strong> the Yubatake and the free hand and foot bath at Yukemuri-tei, then one of the big baths: Sainokawara open-air bath or Otaki-no-yu.</li>
<li><strong>From 17:00:</strong> the Yubatake lit up (until late February 2027).</li>
<li><strong>Day 2, morning:</strong> the yumomi show at Netsu-no-yu at 10:00, 10:30 or 11:00 (tickets from 30 minutes before, cash or PayPay).</li>
<li><strong>12:00</strong> the bus back, at Naganohara-Kusatsuguchi at about <strong>12:25</strong>; <strong>13:07</strong> Kusatsu-Shima 2, <strong>15:26</strong> at Ueno.</li>
</ol>
""" + sources(["jre", "jrb", "assoc"])

YUBATAKE = """<h2 id="yubatake">Yubatake and the free baths</h2>
<ul>
<li><strong>The Yubatake</strong> is in the middle of the town: the hot water flows along wooden channels in clouds of steam. This winter it is <strong>lit from 17:00 to midnight</strong>, from 21 November 2026 until late February 2027, with a tree about 13 metres tall and about 30,000 lights.</li>
<li><strong>Yukemuri-tei,</strong> by the Yubatake, is a hand and foot bath: free and open 24 hours.</li>
<li><strong>The Onsen-mon square</strong> has a free footbath, and a free car park for 101 cars, open 24 hours.</li>
</ul>
<p><strong>The communal baths</strong> (kyodo-yu) are free, but the tourism association explains that they were built for the daily life of local people, who look after them. Follow the manners, <strong>bring no valuables</strong> (there are no lockers), and expect cleaning times, mostly in the morning.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Bath</th><th>Where</th><th>Open</th></tr></thead>
<tbody>
<tr><td>Shirahata-no-yu (the largest)</td><td>Beside the Yubatake</td><td>8:00 to 23:00</td></tr>
<tr><td>Chiyo-no-yu</td><td>2 minutes&rsquo; walk from the Yubatake</td><td>6:00 to 23:00</td></tr>
<tr><td>Jizo-no-yu (slightly milky water)</td><td>3 minutes&rsquo; walk from the Yubatake</td><td>8:00 to 22:00</td></tr>
</tbody></table></div>
<p>New to public baths? Our <a href="/blog/japan-etiquette?src=__SRCQ__">Japanese etiquette guide</a> covers the basics.</p>
""".replace("__SRCQ__", SRCQ) + sources(["assoc"])

BATHS = """<h2 id="baths">The three big day baths</h2>
<p>Three larger baths, run by the town&rsquo;s tourism corporation, charge a fee and have changing rooms. Winter hours run from 1 December 2026 to 31 March 2027.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Bath</th><th>Winter hours</th><th>Closed</th><th>Good to know</th></tr></thead>
<tbody>
<tr><td><strong>Sainokawara open-air bath</strong></td><td>9:00 to 20:00 (last entry 19:30)</td><td>7 to 9 December 2026; until 17:00 on 13 January, 10 February and 10 March 2027 (cleaning)</td><td>A large open-air bath in the woods. On Fridays from 17:30 to 20:00 the men&rsquo;s bath is mixed, except on certain days. Free car park at Tenguyama (no. 1)</td></tr>
<tr><td><strong>Otaki-no-yu</strong></td><td>9:00 to 21:00 (last entry 20:00)</td><td>14 to 18 December 2026</td><td>Towel sets for hire. Cards, e-money and QR payment accepted. Car park for 100 cars</td></tr>
<tr><td><strong>Goza-no-yu</strong></td><td>8:00 to 21:00 (last entry 20:30)</td><td>10 to 11 December 2026</td><td>Next to the Yubatake; use the paid Yubatake car park. Yukata to wear around the town can be hired for three hours</td></tr>
</tbody></table></div>
<ul>
<li><strong>The three-bath ticket</strong> gives one entry to each of the three, has no expiry date, and is sold at each of them.</li>
</ul>
""" + sources(["baths"])

HOWTO = """<h2 id="how-to-bathe">How to bathe in Kusatsu&rsquo;s water</h2>
<p>Kusatsu&rsquo;s water is strongly acidic, about pH 2. The tourism corporation&rsquo;s own advice:</p>
<ul>
<li><strong>Before you get in,</strong> pour hot water over your head and neck to warm up, then start with a half-body soak.</li>
<li><strong>Keep the first soak short,</strong> 5 to 10 minutes; the water is on the hot side.</li>
<li><strong>Not after drinking</strong> (rest at least two hours), and wait 30 minutes to an hour after a meal.</li>
<li><strong>At most three baths a day.</strong></li>
<li><strong>Afterwards,</strong> drink water and rest for 30 minutes to an hour.</li>
</ul>
""" + sources(["baths"])

YUMOMI = """<h2 id="yumomi">The yumomi show</h2>
<p>At <strong>Netsu-no-yu</strong>, beside the Yubatake, performers stir and cool the hot water with long wooden boards, singing as they go: the &ldquo;yumomi and dance&rdquo; show runs every day.</p>
<ul>
<li><strong>This winter&rsquo;s mornings</strong> (1 December 2026 to 28 February 2027): <strong>10:00, 10:30 and 11:00</strong>. There are three more shows in the afternoon; check those times at Netsu-no-yu.</li>
<li><strong>Tickets</strong> are sold only at the counter, from 30 minutes before each show. No bookings. <strong>Cash or PayPay only</strong>; no credit cards.</li>
<li><strong>Shows can be cancelled</strong> for maintenance or events; extra shows are added on some days in December.</li>
<li><strong>Try it yourself:</strong> the yumomi experience runs on Sundays and Mondays from 11:30 to 13:00 (last entry 12:50), no booking, cash or PayPay.</li>
</ul>
""" + sources(["assoc"])

STAY = """<h2 id="stay">Staying the night</h2>
<p>With two through trains a day each way, a night in Kusatsu gives you the Yubatake lit up after dark and the morning yumomi show. Ask your inn how to reach it from the bus terminal, and whether it has its own baths.</p>
""" + sources(["jre"])

WEATHER = """<h2 id="weather">Snow, roads and the volcano</h2>
<ul>
<li><strong>Route 292</strong> over the mountain to Shiga Kogen is closed in winter until 21 April 2027 (planned). Kusatsu town also keeps a section between the Sessho gate and the Manza Sanmata gate closed for now, after the volcano alert was lowered.</li>
<li><strong>The volcano:</strong> the Japan Meteorological Agency lowered Kusatsu-Shirane&rsquo;s alert level from 2 to 1 on 15 May 2026, Kusatsu town says. The area around the Yugama crater stays closed.</li>
<li><strong>By car:</strong> the free car parks are at the Onsen-mon square (101 cars) and Tenguyama no. 1 (300 cars, for Sainokawara); the Yubatake car park is paid.</li>
<li><strong>Dress for snow:</strong> a warm coat, hat and gloves, and boots with grip for the snowy streets.</li>
</ul>
""" + sources(["assoc", "town", "baths"])

HELP = """<h2 id="help">Help: phones and emergencies</h2>
<ul>
<li><strong>The bus:</strong> JR Bus Kanto, Naganohara office, <a href="tel:+81279822028">0279-82-2028</a>.</li>
<li><strong>The yumomi show:</strong> Netsu-no-yu, <a href="tel:+81279883613">0279-88-3613</a> (8:30 to 17:00).</li>
<li><strong>The big baths:</strong> Otaki-no-yu <a href="tel:+81279882600">0279-88-2600</a>, Goza-no-yu <a href="tel:+81279889000">0279-88-9000</a>, Sainokawara <a href="tel:+81279886167">0279-88-6167</a>.</li>
<li><strong>Lost something?</strong> The Kusatsu police box, <a href="tel:+81279882100">0279-88-2100</a>.</li>
<li><strong>Emergencies:</strong> police <a href="tel:110">110</a>; fire and ambulance <a href="tel:119">119</a>. The Japan Visitor Hotline, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day in English, Chinese and Korean.</li>
</ul>
""" + sources(["jrb", "assoc", "baths", "jnto"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Leaving from Ueno, our <a href="/blog/ueno-station-guide?src=__SRCQ__">Ueno Station guide</a> has the platforms. More snowy onsen towns: <a href="/blog/ginzan-onsen-winter?src=__SRCQ__">Ginzan Onsen</a> in Yamagata and the <a href="/blog/jigokudani-snow-monkey-park?src=__SRCQ__">Snow Monkey Park</a> from Nagano. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Ueno Pocket Guide: no app, works offline</h3>
<p>The Kusatsu-Shima leaves from Ueno. The Pocket Guide has the exits, the platforms, lockers and help on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/ueno-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;margin:0 8px 8px 0;">Ueno Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 5 December 2026 against the Kusatsu Onsen Tourism Association, the Kusatsu Tourism Public Corporation, Kusatsu town, JR Bus Kanto, JR East, the JAPAN RAIL PASS official site and JNTO. Where an official page did not tell us something (the express bus times and fare, the walk from the bus terminal, the afternoon yumomi times) we say so or leave it out instead of guessing. The only price is the local bus fare, with the date we checked it; bath, show and ticket prices change, and the official pages show them. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>5 Dec 2026:</strong> first version: this winter&rsquo;s closures, getting there, the trains, an example night, Yubatake and the free baths, the three big baths, how to bathe, the yumomi show, snow, roads and the volcano, and help.</li>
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
    + _card("Ginzan Onsen in Winter 2026/27", "The snowy onsen town in Yamagata: this winter&rsquo;s booked shuttle, trains from Tokyo and the rules.", "/blog/ginzan-onsen-winter", "Destination Guide")
    + _card("Jigokudani Snow Monkey Park 2026/27", "The bathing snow monkeys from Nagano: this winter&rsquo;s bus ticket, the walk and the rules.", "/blog/jigokudani-snow-monkey-park", "Destination Guide")
    + _card("Ueno Station Guide 2026", "The Shinkansen platforms, exits, lockers and help.", "/blog/ueno-station-guide", "Station Guide")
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




GYG_Q = "kusatsu onsen"
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Tours to Kusatsu Onsen")
           .replace("__BLURB__", "Guided trips to Kusatsu Onsen, as listed by our partner. Check what is included, the meeting point and the pick-up before you book; this winter the road over to Shiga Kogen and the Yugama crater are closed.")
           .replace("__MORE__", "See more Kusatsu Onsen tours")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w140's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Kusatsu Onsen tours from Tokyo", "kusatsu onsen tour from tokyo"),
             ("Kusatsu and Ikaho onsen tours", "kusatsu ikaho")]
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
    '<p>Kusatsu Onsen is one of Japan&rsquo;s best-known hot spring towns, high in the mountains of Gunma, and in winter the steam over the '
    'Yubatake and the snow on the inns make it one of the easiest snowy onsen towns to reach from Tokyo: a train from Ueno and a bus. This guide '
    'puts the official answers in one place: what is closed this winter, the train and the bus, the free baths and the big ones, the yumomi show, '
    'and the snow and the volcano, with a clear note where we could not confirm something.</p>',
    toc_html,
    QUICK,
    WINTER,
    GETTING,
    GYG_BOX,
    GYG_PICKS_ROW,
    FROMTOKYO,
    DAY,
    YUBATAKE,
    BATHS,
    HOWTO,
    YUMOMI,
    STAY,
    WEATHER,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>More snow in Japan?</strong> Our <a href="/blog/ginzan-onsen-winter">Ginzan Onsen guide</a> has this winter&rsquo;s booked shuttle, '
    'and our <a href="/blog/jigokudani-snow-monkey-park">Snow Monkey Park guide</a> is a day out from Nagano.\n</div>',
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "kusatsu-yubatake", 5 Dec 2026)
    __import__("hero_scene").scene("kusatsu-yubatake"),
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
for _bad in ("Hakone", "Romancecar", "Nagaden", "Yudanaka", "Zenko-ji", "Oishida", "Taisho Roman-kan", "Tsubasa", "Nara", "Osaka", "Kyoto", "kyoto-pocket", "tokyo-pocket"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the Kusatsu Onsen article: %r" % _bad)
# no prices in our own words (owner's rule), except the shuttle and route bus fares (D64), which sit only in
# <span class="ps-fare"> inside the getting-there table, said with their operators and checked date
_fares = re.findall(r'<span class="ps-fare">(.*?)</span>', _vis, re.S)
if len(_fares) != 1:
    die("expected the local bus fare in the getting-there table, found %d" % len(_fares))
if "(JR Bus Kanto, checked 5 December 2026)" not in _vis:
    die("the prices are not said with their operators and checked date (D64)")
_vis_nf = re.sub(r'<span class="ps-fare">.*?</span>', "", _vis, flags=re.S)
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_text_nf = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis_nf))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text_nf)
if _yen:
    die("a price in the body copy outside the bus fare: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the note's rules and limits (kusatsu-sources.md): said, not guessed
for _need in ("Naganohara-Kusatsuguchi", "21 April 2027", "500 metres", "queue", "bring no valuables", "our own example", "10:00, 10:30 and 11:00",
              "Cash or PayPay only", "17:00 to midnight", "7 to 9 December", "14 to 18 December", "10 to 11 December", "26 December 2026",
              "check the times and the fare when you book", "excluding some", "three baths a day"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# not verified or prices kept off the page (kusatsu-sources.md): bath, show, ticket and hire prices, express bus times, the
# walk from the bus terminal, tattoos, the afternoon show times
for _w in ("1,200", "2,100", "1,700", "2,500", "800 yen", "700 yen", "350 yen", "300 yen", "12:30", "15:00", "15:30", "16:30", "tattoo",
           "minutes from the bus terminal", "walk from the bus terminal is", "journey takes", "pH 2.05"):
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
for _p in ("ueno-pocket.html", "japan.html", "japan-budget.html", "blog/ueno-station-guide.html", "blog/ginzan-onsen-winter.html",
           "blog/jigokudani-snow-monkey-park.html", "blog/japan-etiquette.html", "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/ginzan-onsen-winter" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Ginzan Onsen card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Kusatsu Onsen: title card with the steaming Yubatake channels in the snow" width="680" height="340" loading="lazy">\n'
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
    d.text((44 * S, 62 * S), "Kusatsu", font=ImageFont.truetype(fb, 50 * S), fill=(255, 255, 255))
    d.text((44 * S, 122 * S), "Onsen in winter", font=ImageFont.truetype(fb, 36 * S), fill=(255, 255, 255))
    d.text((46 * S, 182 * S), "Gunma, from Ueno", font=ImageFont.truetype(fb, 22 * S), fill=(220, 226, 246))
    d.text((46 * S, 224 * S), "Train, bus, baths, Yubatake", font=ImageFont.truetype(fr, 19 * S), fill=(201, 209, 240))

    def R(box, c):
        d.rectangle(tuple(v * S for v in box), fill=c)

    def E(box, c):
        d.ellipse(tuple(v * S for v in box), fill=c)
    d.rectangle((380 * S, 300 * S, 680 * S, 340 * S), fill=(233, 237, 248))                     # snowy ground
    d.polygon([(420 * S, 230 * S), (650 * S, 230 * S), (670 * S, 300 * S), (400 * S, 300 * S)], fill=(207, 214, 234))
    for k in range(6):                                                                         # wooden channels with green water
        y = 236 + k * 10.5
        x0, x1 = 420 - k * 3.3, 650 + k * 3.3
        R((x0, y, x1, y + 7), (122, 80, 52))
        R((x0 + 3, y + 2, x1 - 3, y + 5), (127, 224, 207))
    R((480, 300, 590, 318), (122, 80, 52))                                                     # cascade into the pool
    R((488, 300, 582, 318), (167, 239, 227))
    E((450, 314, 620, 334), (63, 170, 165))
    for x, y, rx, ry in ((450, 210, 46, 24), (530, 196, 54, 28), (610, 212, 44, 22), (500, 160, 40, 22), (580, 150, 36, 20)):
        E((x - rx, y - ry, x + rx, y + ry), (255, 255, 255, 70))                              # steam
    for x, y in ((400, 60), (470, 40), (560, 70), (640, 36), (610, 120), (430, 110), (660, 150), (520, 100)):
        E((x - 3, y - 3, x + 3, y + 3), (255, 255, 255, 190))                               # falling snow
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-kusatsu-link): a sentence before "Plan the trip" in the Ginzan and Snow Monkey Park articles,
#      and one before "Sources" in the Ueno Station guide. Checked before anything is written.
CALLOUT = ('<p class="ps-kusatsu-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
           'font-size:0.92rem;margin:20px 0;">%s</p>')
LINK_A = '<a href="/blog/kusatsu-onsen?src=%s" style="color:#00C9A7;text-decoration:underline;">%s</a>'
LINKS = [
    ("ginzan-onsen-winter.html", '<h2 id="plan">Plan the trip</h2>',
     CALLOUT % ("Closer to Tokyo, with no booking to get in: our " + LINK_A % ("ginzan_kusatsu", "Kusatsu Onsen winter guide")
     + " has the train from Ueno, the bus, the free baths and the Yubatake lights.") + "\n" + '<h2 id="plan">Plan the trip</h2>'),
    ("jigokudani-snow-monkey-park.html", '<h2 id="plan">Plan the trip</h2>',
     CALLOUT % ("Another snowy onsen town: our " + LINK_A % ("monkey_kusatsu", "Kusatsu Onsen winter guide")
     + " has the train and bus from Tokyo. In winter the mountain road between Kusatsu and Shiga Kogen is closed.") + "\n" + '<h2 id="plan">Plan the trip</h2>'),
    ("ueno-station-guide.html", '<h2 id="sources">Sources</h2>',
     CALLOUT % ("The Limited Express Kusatsu-Shima leaves from Ueno. Our " + LINK_A % ("ueno_kusatsu", "Kusatsu Onsen winter guide")
     + " has the trains, the bus from Naganohara-Kusatsuguchi and the baths.") + "\n" + '<h2 id="sources">Sources</h2>'),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-kusatsu-link" in _txt:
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
    changed.append(_f + " (link to the Kusatsu Onsen article)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
