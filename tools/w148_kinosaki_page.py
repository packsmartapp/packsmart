#!/usr/bin/env python3
"""
w148: new page /blog/kinosaki-onsen (5 Dec 2026, owner's go-ahead: "start with Kinosaki", the next onsen town after the onsen
hub). Kinosaki Onsen in northern Hyogo: the one onsen town we cover whose public baths officially allow tattoos (the Kinosaki
Onsen Tourism Association: all its public bathhouses allow tattoos of all sizes; the inns' own baths may differ); getting
there from Kyoto, Osaka, Kobe and Himeji (the all-reserved Limited Express Kinosaki, Kounotori and Hamakaze, JR West's
December 2026 timetables; the direct bus from Osaka and Kobe without times; the flight from Itami); the direct trains both
ways; our own example of a day trip (labelled); the six open public baths with their hours and closing days (Satono-yu closed
for renovation), the day pass and the inn guests' pass; Kinosaki's own bathing steps; yukata, bags, cash and the inn shuttle;
Onsenji Temple and the ropeway; snow and the crab season; help. An article without its own Pocket Guide: it points to the
Kyoto Station and the Shin-Osaka and Osaka Pocket Guides. Built from the Kusatsu generator (w146): same template, helpers,
TOC tiles, FAQ, related posts and the one Sources list. Official sources are NAMED in plain text, never linked (D59).

Run from the repo root:  python3 tools/w148_kinosaki_page.py   (right after w147 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (the hub card after the Nara card), w75 (Packy, topic "japan",
starters "kinosaki"), w76, w77, w79, w87, w92, w137, w97 and w72 (see CLAUDE.md). A card on /blog and a sitemap entry (this
script). Links in, written here (marker ps-kinosaki-link, idempotent): a sentence before "Leaving Kyoto by train or bus" in the
Kyoto Station guide and before "Leaving Osaka by train" in the Osaka Station guide. The onsen hub (w147) has its own town
card for Kinosaki.

Facts: ONLY from docs/research/kinosaki-sources.md (read 5 Dec 2026: the Kinosaki Onsen Tourism Association's (Visit
Kinosaki) pages on the seven bathhouses, each bath's page, the tattoo page, the FAQ, how to take a Japanese bath, manners,
seasons, access, local access and SOZORO; the Kinosaki Onsen Ropeway's pages; JR West's JR Odekake timetables for Kinosaki
Onsen, Kyoto and Shin-Osaka stations and each train, and the Kansai WIDE Area Pass page), plus 110, 119 and the Japan
Visitor Hotline from japan-basics-sources.md. The note's "Gaps" section is obeyed: no bus times or fares, no ropeway hours,
no crab season dates, no inn tattoo rules. Body copy carries no prices at all; baths, the day pass and the ropeway are
"a fee". Partner names never appear in our own words (D47).

Partner blocks (no Klook, no Booking.com, no luggage storage, no transfer box, no car rental): a tours box with a search
for "kinosaki onsen" (placement gyg-kinosaki-onsen, cmp ps-kinosaki-onsen) after the getting-there section, and a row of two
targeted searches under it (placement gyg-kinosaki-onsen-picks, cmp -1 and -2); the eSIM tiles copied from the Japan guide
(placement airalo-kinosaki-onsen) before "Plan the trip". SafetyWing from w64.

Hero: a drawn scene of the willow-lined canal at night, an arched stone bridge, lit wooden inns, lanterns, steam and snow,
no people (tools/hero_scene.py, kind "kinosaki-willow"). The blog card image public/images/kinosaki-onsen-card-680.webp is
drawn here with Pillow (title, the bridge and willows); an existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/kinosaki-onsen.html from the site template plus new body content.
  2. Makes public/images/kinosaki-onsen-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the onsen hub card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the link sentences (marker ps-kinosaki-link) to the Kyoto Station and Osaka Station guides.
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
SLUG = "kinosaki-onsen"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-05"
READ_MIN = 12   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_kinosaki"   # ?src= on our own links from this page

TITLE = "Kinosaki Onsen 2026/27: Trains from Kyoto and Osaka, the Seven Baths and Tattoos | PackSmart Blog"
H1 = "Kinosaki Onsen: Trains, the Baths and Tattoos"
DESC = ("Kinosaki Onsen: the direct trains from Kyoto and Osaka, the public baths that allow tattoos, their hours and closing "
        "days, the day pass, yukata and winter.")
KEYWORDS = ("Kinosaki Onsen, Kinosaki onsen tattoo, Kinosaki from Kyoto, Kinosaki from Osaka, Kinosaki day trip, Yumepa, "
            "Kounotori, Hamakaze, Limited Express Kinosaki, Onsenji, Hyogo onsen, tattoo friendly onsen")
CARD_IMG = "kinosaki-onsen-card-680.webp"
CARD_TEXT = ("The onsen town in northern Hyogo: direct trains from Kyoto and Osaka, six public baths that allow tattoos, "
             "the day pass, yukata and winter.")

if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 5 December 2026; the URLs are in
#      docs/research/kinosaki-sources.md.
CHECKED = "Checked 5 December 2026."
SRC = {
    "assoc": "Kinosaki Onsen Tourism Association (Visit Kinosaki): the seven bathhouses and each bath's page, tattoos in Kinosaki Onsen, the FAQ, taking a Japanese bath, manners, seasons, access, getting around locally and the SOZORO information centre",
    "ropeway": "Kinosaki Onsen Ropeway: the ropeway, its questions and answers, and Onsenji Temple",
    "jrw": "JR West (JR Odekake): the Kinosaki Onsen, Kyoto and Shin-Osaka station timetables and the Kinosaki, Kounotori and Hamakaze train timetables (December 2026), and the Kinosaki Onsen station page",
    "pass": "JR West: the Kansai WIDE Area Pass",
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
    ("Can I go to Kinosaki Onsen with a tattoo?",
     "Yes, in the public baths. The Kinosaki Onsen Tourism Association says all of the town's public bathhouses allow tattoos of all "
     "sizes, with no need to cover them. The baths inside inns may have different rules, so ask your inn about its own baths."),
    ("How do I get from Kyoto to Kinosaki Onsen?",
     "The Limited Express Kinosaki runs direct from Kyoto in about 2 hours 20 to 2 hours 35. In JR West's December 2026 timetable the "
     "direct ones leave Kyoto at 7:32, 11:25, 13:25 and 15:25; others stop short at Fukuchiyama or Toyooka. All seats are reserved, "
     "so book a seat before you board."),
    ("How do I get from Osaka to Kinosaki Onsen?",
     "The Limited Express Kounotori runs direct from Shin-Osaka and Osaka in about 2 hours 50 (on weekdays in December 2026, from "
     "Shin-Osaka at 8:09, 9:04, 10:05 and 12:05). The Limited Express Hamakaze runs from Osaka through Sannomiya and Himeji. There is "
     "also a direct bus from Osaka and Kobe; check its times when you book."),
    ("Can I use the Japan Rail Pass to Kinosaki Onsen?",
     "Yes. The tourism association says a JR Pass or a JR West Rail Pass can be used to reach Kinosaki, and JR West lists Kinosaki "
     "Onsen in the Kansai WIDE Area Pass. Reserve your seat: the limited express trains to Kinosaki are all reserved seats."),
    ("Can I visit Kinosaki Onsen as a day trip?",
     "Yes. Day visitors buy a day pass for the public baths at any of the bathhouses. From Kyoto, the 7:32 train arrives at 9:52 and "
     "the last direct train back leaves at 16:31; from Osaka the last Kounotori back leaves at 18:53. Two of the baths open only "
     "from 15:00."),
    ("Which baths are open, and when?",
     "Six of the seven are open: Kono-yu, Goshono-yu, Ichino-yu and Jizo-yu from 7:00 to 23:00, Mandara-yu and Yanagi-yu from 15:00 to "
     "23:00, each closed one day a week. Satono-yu, next to the station, has been closed for renovation since April 2024."),
    ("Are the baths mixed?",
     "No. The tourism association says none of the public baths are mixed: the sides are men's and women's, and bathing is naked. "
     "Private baths are only for guests at inns that have one."),
    ("Are the baths open over New Year?",
     "Yes. The tourism association says the public baths keep their regular schedules over Christmas and New Year."),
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
    "about": [{"@type": "Place", "name": "Kinosaki Onsen"}, {"@type": "Place", "name": "Kinosaki Onsen Station"},
              {"@type": "Place", "name": "Onsenji Temple"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Kinosaki Onsen", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: Kinosaki Onsen"),
    ("getting-there", "Getting there from Kyoto and Osaka"),
    ("trains", "The direct trains"),
    ("example-day", "A day in Kinosaki (our example)"),
    ("baths", "The public baths: hours and closing days"),
    ("tattoos", "Tattoos in Kinosaki"),
    ("how-to-bathe", "How to bathe, Kinosaki's way"),
    ("town", "Yukata, bags and cash"),
    ("ropeway", "Onsenji Temple and the ropeway"),
    ("winter", "Snow and the crab season"),
    ("help", "Help: phones and emergencies"),
    ("plan", "Plan the trip"),
    ("save-offline", "Pocket Guides for the way there"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "getting-there": "Getting there", "trains": "Trains", "example-day": "A day in Kinosaki",
    "baths": "The baths", "tattoos": "Tattoos", "how-to-bathe": "How to bathe", "town": "Yukata and bags", "ropeway": "Ropeway",
    "winter": "Winter", "help": "Help", "plan": "Plan", "save-offline": "Pocket Guides", "sources": "Sources", "faq": "FAQ",
    "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "The visit in brief"),
    ("getting-there", "&#128645;", "Getting there", "Kyoto, Osaka, Kobe"),
    ("example-day", "&#128339;", "A day in Kinosaki", "Our example"),
    ("baths", "&#9832;&#65039;", "The baths", "Hours, day pass"),
    ("tattoos", "&#9989;", "Tattoos", "Welcome in the baths"),
    ("how-to-bathe", "&#128704;", "How to bathe", "Step by step"),
    ("town", "&#128088;", "Yukata and bags", "Cash, shuttle"),
    ("winter", "&#10052;&#65039;", "Winter", "Snow, crab season"),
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
</style>"""




QUICK = """<div class="ps-card" id="quick">
<h2>Quick answer: Kinosaki Onsen</h2>
<ul>
<li><strong>Where:</strong> Kinosaki Onsen, a hot spring town in northern Hyogo, one stop from the Sea of Japan, with willows along a canal and public bathhouses you walk between in a yukata.</li>
<li><strong>Tattoos:</strong> all of the town&rsquo;s public bathhouses allow tattoos of all sizes, the tourism association says. Inns&rsquo; own baths may differ.</li>
<li><strong>From Kyoto:</strong> the Limited Express <strong>Kinosaki</strong>, direct, about 2 hours 20 to 2 hours 35.</li>
<li><strong>From Osaka:</strong> the Limited Express <strong>Kounotori</strong> from Shin-Osaka or Osaka, direct, about 2 hours 50; from Kobe and Himeji, the <strong>Hamakaze</strong>.</li>
<li><strong>All seats are reserved</strong> on these trains: book before you board. The JR Pass and JR West&rsquo;s Kansai WIDE Area Pass cover them.</li>
<li><strong>Six baths are open</strong>, each closed one day a week. Day visitors buy a day pass at any of them.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From the Kinosaki Onsen Tourism Association and JR West, checked 5 Dec 2026.</p>
</div>"""

GETTING = """<h2 id="getting-there">Getting there from Kyoto and Osaka</h2>
<p>Kinosaki Onsen has its own station on the JR San&rsquo;in Line, a short walk from the baths. Limited express trains run direct from Kyoto, Osaka, Kobe (Sannomiya) and Himeji, and the tourism association says every one of them needs a seat reserved in advance.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Way</th><th>From</th><th>Time</th><th>Good to know</th></tr></thead>
<tbody>
<tr><td><strong>Limited Express Kinosaki</strong></td><td>Kyoto</td><td>About 2 h 20 to 2 h 35</td><td>Four direct trains a day; the others end at Fukuchiyama or Toyooka. All seats reserved</td></tr>
<tr><td><strong>Limited Express Kounotori</strong></td><td>Shin-Osaka, Osaka</td><td>About 2 h 50</td><td>Via the Fukuchiyama Line. Some end at Fukuchiyama or Toyooka; more run on Saturdays. All seats reserved</td></tr>
<tr><td><strong>Limited Express Hamakaze</strong></td><td>Osaka, Sannomiya, Himeji</td><td>From Himeji, about 1 h 50</td><td>Via the Bantan Line; two trains a day go through Kinosaki Onsen. All seats reserved</td></tr>
<tr><td><strong>Direct bus</strong></td><td>Osaka, Kobe</td><td>Check when you book</td><td>Zentan Bus runs direct buses, the tourism association says; we could not read the times or fares</td></tr>
<tr><td><strong>Flight</strong></td><td>Osaka Itami</td><td>Check when you book</td><td>Daily flights to Kounotori Tajima Airport; a direct bus leaves for Kinosaki Onsen soon after each arrival</td></tr>
</tbody></table></div>
<ul>
<li><strong>Passes:</strong> the tourism association says a JR Pass or a JR West Rail Pass can be used to reach Kinosaki. JR West lists Kinosaki Onsen in its Kansai WIDE Area Pass, valid on reserved seats of limited express trains such as the Kounotori; book your seats before boarding.</li>
<li><strong>From Amanohashidate</strong> the route changes from the Kyoto Tango Railway to JR, and the JR Pass is not accepted on the Kyoto Tango Railway.</li>
<li><strong>At the station:</strong> a JR ticket office (8:45 to 17:45), ticket machines, coin lockers, and ICOCA at the gates.</li>
</ul>
""" + sources(["assoc", "jrw", "pass"])

TRAINS = """<h2 id="trains">The direct trains</h2>
<p>These run direct between Kinosaki Onsen and Kyoto or Osaka on weekdays in JR West&rsquo;s December 2026 timetable (checked for Tuesday 15 December 2026, and the same direct trains on the Saturdays we checked, with extra Kounotori on Saturdays). Times can change: check your date in JR West&rsquo;s timetable.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Train</th><th>Leaves</th><th>Arrives</th></tr></thead>
<tbody>
<tr><td>Kinosaki 1</td><td>Kyoto 7:32</td><td>Kinosaki Onsen 9:52</td></tr>
<tr><td>Kinosaki 5</td><td>Kyoto 11:25</td><td>Kinosaki Onsen 13:49</td></tr>
<tr><td>Kinosaki 7</td><td>Kyoto 13:25</td><td>Kinosaki Onsen 15:49</td></tr>
<tr><td>Kinosaki 9</td><td>Kyoto 15:25</td><td>Kinosaki Onsen 18:00</td></tr>
<tr><td>Kounotori 1</td><td>Shin-Osaka 8:09, Osaka 8:14</td><td>Kinosaki Onsen 10:58</td></tr>
<tr><td>Kounotori 3</td><td>Shin-Osaka 9:04</td><td>Kinosaki Onsen 11:52</td></tr>
<tr><td>Kounotori 5</td><td>Shin-Osaka 10:05</td><td>Kinosaki Onsen 12:51</td></tr>
<tr><td>Kounotori 9</td><td>Shin-Osaka 12:05</td><td>Kinosaki Onsen 14:54</td></tr>
<tr><td>Hamakaze 1</td><td>Osaka 7:48, Sannomiya 8:13, Himeji 8:58</td><td>Kinosaki Onsen 10:46</td></tr>
<tr><td>Hamakaze 3</td><td>Osaka 12:23, Sannomiya 12:42, Himeji 13:25</td><td>Kinosaki Onsen 15:08</td></tr>
</tbody></table></div>
<p><strong>Back from Kinosaki Onsen:</strong></p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Train</th><th>Leaves Kinosaki Onsen</th><th>Arrives</th></tr></thead>
<tbody>
<tr><td>Kinosaki 12, 16, 18, 20</td><td>10:34, 12:31, 14:35, 16:31</td><td>Kyoto 13:06, 15:06, 17:06, 19:07</td></tr>
<tr><td>Kounotori 12, 14, 18, 22, 28</td><td>9:33, 11:33, 13:29, 15:30, 18:53</td><td>Shin-Osaka 12:29, 14:29, 16:28, 18:28, 21:44</td></tr>
<tr><td>Hamakaze 2, 4, 6</td><td>7:13, 14:14, 17:17</td><td>Osaka 10:01, 17:05, 20:05 (via Himeji and Sannomiya)</td></tr>
</tbody></table></div>
<p>Our <a href="/blog/kyoto-station-guide?src=__SRCQ__">Kyoto Station guide</a> and <a href="/blog/osaka-station-guide?src=__SRCQ__">Shin-Osaka and Osaka Station guide</a> have the platforms, lockers and help at the other end.</p>
""".replace("__SRCQ__", SRCQ) + sources(["jrw"])

DAY = """<h2 id="example-day">A day in Kinosaki (our example)</h2>
<p>This is <strong>our own example</strong>, put together from the official times above, not an official plan. A night in an inn gives you the bath pass, the evening walk in a yukata and the crab dinners in winter; a day trip still works.</p>
<ol>
<li><strong>7:32</strong> Kinosaki 1 from Kyoto (or <strong>8:09</strong> Kounotori 1 from Shin-Osaka), at Kinosaki Onsen at <strong>9:52</strong> (or 10:58).</li>
<li><strong>Morning:</strong> leave your bag in a coin locker or at the counter in front of the station, buy a day pass at the first bath you reach, and start with one of the baths that open at 7:00.</li>
<li><strong>Midday:</strong> the ropeway up to Onsenji Temple and the summit view, about 7 minutes one way.</li>
<li><strong>From 15:00:</strong> Mandara-yu and Yanagi-yu open; walk between them along the canal.</li>
<li><strong>16:31</strong> Kinosaki 20 back to Kyoto (19:07), or <strong>18:53</strong> Kounotori 28 to Osaka and Shin-Osaka (21:44).</li>
</ol>
<p>Check each bath&rsquo;s closing day (in the table below) against the day you go.</p>
""" + sources(["jrw", "assoc", "ropeway"])

BATHS = """<h2 id="baths">The public baths: hours and closing days</h2>
<p>The town&rsquo;s public bathhouses (sotoyu) are all natural hot springs, about 42 &deg;C, and close enough to walk between: going round them is called onsen meguri. Each bath is men&rsquo;s or women&rsquo;s, none is mixed, and bathing is naked. Six are open:</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Bath</th><th>Open</th><th>Closed on</th><th>Good to know</th></tr></thead>
<tbody>
<tr><td><strong>Kono-yu</strong></td><td>7:00 to 23:00</td><td>Tuesday</td><td>The oldest bathhouse building; an outdoor bath in the trees at the back of the town</td></tr>
<tr><td><strong>Goshono-yu</strong></td><td>7:00 to 23:00</td><td>Thursday</td><td>Built in the likeness of Kyoto&rsquo;s Imperial Palace; an outdoor bath by a waterfall. Stairs, with a ramp beside them</td></tr>
<tr><td><strong>Ichino-yu</strong></td><td>7:00 to 23:00</td><td>Wednesday</td><td>A front like a Kabuki theatre; a cave bath of natural boulders</td></tr>
<tr><td><strong>Jizo-yu</strong></td><td>7:00 to 23:00</td><td>Monday</td><td>A local favourite, with a lukewarm bath for children</td></tr>
<tr><td><strong>Mandara-yu</strong></td><td>15:00 to 23:00</td><td>Wednesday</td><td>Kinosaki&rsquo;s first hot spring in legend; two small outdoor baths</td></tr>
<tr><td><strong>Yanagi-yu</strong></td><td>15:00 to 23:00</td><td>Thursday</td><td>The smallest, with a cypress bath</td></tr>
</tbody></table></div>
<ul>
<li><strong>Satono-yu,</strong> next to the station, has been closed for renovation since 1 April 2024, with no reopening date.</li>
<li><strong>Day visitors</strong> buy a day pass for all the public baths at any bathhouse, or pay at each one.</li>
<li><strong>Staying at an inn?</strong> Most give a free pass at check-in. It has a barcode you scan at each bath, and it is valid until 13:00 on the day you check out.</li>
<li><strong>New Year:</strong> the baths keep their regular schedules over Christmas and New Year.</li>
<li><strong>Crowds:</strong> the tourism association&rsquo;s site shows how busy each bath is right now.</li>
<li><strong>Private baths</strong> are only for guests at inns that have one; day visitors cannot book one. The baths in guest rooms use ordinary heated water, the association says.</li>
</ul>
""" + sources(["assoc"])

TATTOOS = """<h2 id="tattoos">Tattoos in Kinosaki</h2>
<div class="ps-ok" role="note">
<strong class="h">Tattoos are welcome in the public baths</strong>
<p>The Kinosaki Onsen Tourism Association says all of the town&rsquo;s public hot springs allow tattoos of all sizes, with no need to cover them up.</p>
</div>
<ul>
<li><strong>The inns&rsquo; own baths</strong> may have different rules: ask your inn before you book.</li>
<li><strong>Elsewhere in Japan</strong> rules differ by bath. Our <a href="/blog/japan-onsen-guide?src=__SRCQ__">onsen guide</a> has what JNTO says and how to check.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["assoc"])

HOWTO = """<h2 id="how-to-bathe">How to bathe, Kinosaki&rsquo;s way</h2>
<p>The tourism association&rsquo;s own steps for the public baths:</p>
<ol>
<li><strong>At the door,</strong> take off your shoes or geta. With an inn pass, scan it; otherwise use a shoe locker and buy a ticket at the front desk or the machine beside it.</li>
<li><strong>Find your side:</strong> red curtains for women, blue (sometimes purple) for men.</li>
<li><strong>In the changing room,</strong> put everything in a locker, wear the key on your wrist, and take only the small towel in. No swimsuits or underwear in the bath.</li>
<li><strong>Shower first,</strong> sitting down, and rinse the stool.</li>
<li><strong>In the bath:</strong> towels out of the water, long hair tied up, speak quietly, no swimming or splashing.</li>
<li><strong>Dry off</strong> before you go back to the changing room.</li>
</ol>
<p><strong>No photos or videos</strong> in the baths. <strong>Bring</strong> your pass, a towel and a hair tie; soap, shampoo, conditioner and a hair dryer are there. Wheelchairs, crutches and canes may come into the changing area but not the bathing area.</p>
""" + sources(["assoc"])

TOWN = """<h2 id="town">Yukata, bags and cash</h2>
<ul>
<li><strong>Yukata:</strong> &ldquo;the whole town is considered one large ryokan&rdquo;, the tourism association says, and you can walk the streets in the yukata from your inn.</li>
<li><strong>Cash:</strong> cards are generally accepted, but many small shops and the public bathhouses take cash only. The ATMs are in the FamilyMart and Lawson convenience stores.</li>
<li><strong>Bags:</strong> the Kinosaki Onsen Ryokan Service Center in front of the station takes bags and sends them to most inns, for a fee; SOZORO keeps bags for a fee (no sending on); there are coin lockers around the station.</li>
<li><strong>Inn shuttle:</strong> a free shuttle for staying guests meets the limited express trains, generally from 12:30 to 18:00; staff wait at the station entrance.</li>
<li><strong>SOZORO,</strong> just outside the station, is the information and tour centre, open 9:30 to 17:45 with English-speaking staff, bicycle hire and the local bus counter.</li>
<li><strong>Manners in town:</strong> keep your voice low, especially at night; take your litter with you; smoke only where it is allowed; ask before photographing people.</li>
<li><strong>Booking an inn:</strong> most open bookings 4 to 6 months ahead.</li>
</ul>
""" + sources(["assoc"])

ROPEWAY = """<h2 id="ropeway">Onsenji Temple and the ropeway</h2>
<p>Onsenji Temple, on the hill above the town, goes back to the monk Dochi Shonin, whose thousand days of prayer brought forth the hot spring, the temple says, in 717. Bathers traditionally went there first.</p>
<ul>
<li><strong>The ropeway</strong> takes about 7 minutes to the summit, stopping at Onsenji on the way (3 minutes). With a summit return ticket you can get off at Onsenji on the way down.</li>
<li><strong>At the top:</strong> a viewing deck over the town, the Maruyama River and the Sea of Japan in the distance, and a terrace caf&eacute;.</li>
<li><strong>From the station</strong> to the ropeway is about 20 minutes on foot.</li>
<li><strong>The stone steps</strong> up to Onsenji (about 500) are not recommended at present, the ropeway company says, because bears may appear. Take the ropeway.</li>
<li><strong>Wheelchair users:</strong> there are 97 steps from the ropeway entrance to the base station, and the platforms have steps; you need someone to help.</li>
</ul>
""" + sources(["ropeway"])

WINTER = """<h2 id="winter">Snow and the crab season</h2>
<ul>
<li><strong>Winter</strong> runs from mid December to early March, the tourism association says. Snow usually falls, but it is hard to predict when; on its figures January and February are the snowiest months.</li>
<li><strong>Crab season:</strong> in winter the inns serve large snow crabs at dinner, most of them landed at the nearby port, and the town is busy.</li>
<li><strong>Dress for snow:</strong> boots with grip, a hat and gloves for walking between the baths; our <a href="/blog/winter-travel-packing-list?src=__SRCQ__">winter packing list</a> has the rest.</li>
<li><strong>By car:</strong> snow tyres are needed when it snows, and the town&rsquo;s streets are narrow and full of people walking.</li>
<li><strong>Skiing:</strong> the Kannabe Highlands south of the town have three ski areas, open from late December or early January to the end of March, snow permitting.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["assoc"])

HELP = """<h2 id="help">Help: phones and emergencies</h2>
<ul>
<li><strong>In town:</strong> SOZORO, just outside Kinosaki Onsen Station, helps in English, 9:30 to 17:45.</li>
<li><strong>Emergencies:</strong> police <a href="tel:110">110</a>; fire and ambulance <a href="tel:119">119</a>. The Japan Visitor Hotline, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day in English, Chinese and Korean.</li>
</ul>
""" + sources(["assoc", "jnto"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Leaving from Kyoto or Osaka, our <a href="/blog/kyoto-station-guide?src=__SRCQ__">Kyoto Station guide</a> and <a href="/blog/osaka-station-guide?src=__SRCQ__">Shin-Osaka and Osaka Station guide</a> have the platforms. New to onsen? Our <a href="/blog/japan-onsen-guide?src=__SRCQ__">onsen guide</a> covers how to bathe and the other onsen towns we cover. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

_PG = ("<a class=\"ps-btn2\" href=\"/%s-pocket?src=__SRCQ__\" onclick=\"try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}\" "
       "style=\"display:inline-block;text-decoration:none;margin:0 8px 8px 0;\">%s</a>")
SAVE_BOX = ("""<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">Pocket Guides for the way there: no app, works offline</h3>
<p>The trains to Kinosaki leave from Kyoto, Shin-Osaka and Osaka. Each Pocket Guide has the exits, the platforms, lockers and help on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p>""" + "\n".join(_PG % (k, n) for k, n in (("kyoto", "Kyoto Station Pocket Guide"), ("osaka", "Shin-Osaka and Osaka Pocket Guide"))) + """</p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""").replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 5 December 2026 against the Kinosaki Onsen Tourism Association, the Kinosaki Onsen Ropeway, JR West and JNTO. Where an official page did not tell us something (the direct bus times and fares, the ropeway&rsquo;s hours, the crab season dates, the inns&rsquo; own tattoo rules) we say so or leave it out instead of guessing. There are no prices on this page; bath, pass and ropeway prices change, and the official pages show them. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>5 Dec 2026:</strong> first version: getting there, the direct trains, an example day, the public baths, tattoos, how to bathe, yukata, bags and cash, Onsenji and the ropeway, winter, and help.</li>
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
    + _card("Kyoto Station Guide 2026", "The platforms, exits, lockers and help where the Kinosaki trains leave.", "/blog/kyoto-station-guide", "Station Guide")
    + _card("Nara Day Trip", "Kintetsu or JR from Kyoto and Osaka, the deer rules and the temples.", "/blog/nara-day-trip", "Destination Guide")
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




GYG_Q = "kinosaki onsen"
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Tours to Kinosaki Onsen")
           .replace("__BLURB__", "Guided trips to Kinosaki Onsen, as listed by our partner. Check what is included, whether bath entry is part of it, the meeting point and the pick-up before you book.")
           .replace("__MORE__", "See more Kinosaki Onsen tours")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w140's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Kinosaki Onsen tours from Kyoto", "kinosaki onsen tour from kyoto"),
             ("Amanohashidate and Kinosaki tours", "amanohashidate kinosaki")]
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
    '<p>Kinosaki Onsen is a hot spring town in northern Hyogo, a direct train from Kyoto or Osaka, where people walk between '
    'public bathhouses in a yukata along a willow-lined canal. It is also one of the few onsen towns where the official word on tattoos '
    'is simple: all the public baths allow them. This guide puts the official answers in one place: the trains, the baths and their '
    'closing days, tattoos, how to bathe, the town, the ropeway and winter, with a clear note where we could not confirm something.</p>',
    toc_html,
    QUICK,
    GETTING,
    GYG_BOX,
    GYG_PICKS_ROW,
    TRAINS,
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
    'from Kusatsu and Ginzan to Beppu.\n</div>',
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "kinosaki-willow", 5 Dec 2026)
    __import__("hero_scene").scene("kinosaki-willow"),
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
for _bad in ("Yubatake", "Naganohara", "Kusatsu-Shima", "Ueno", "Gunma", "Oishida", "Tsubasa", "Romancecar", "ueno-pocket", "tokyo-pocket"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the Kinosaki Onsen article: %r" % _bad)
# no prices in our own words (owner's rule): no fare on this page (no bus fare was readable), so no ps-fare at all
if re.findall(r'<span class="ps-fare">', _vis):
    die("no fares on this page (kinosaki-sources.md): a ps-fare span was found")
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text)
if _yen:
    die("a price in the body copy: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the note's rules and limits (kinosaki-sources.md): said, not guessed
for _need in ("tattoos of all sizes", "may have different rules", "all seats are reserved", "our own example", "Satono-yu", "1 April 2024",
              "until 13:00", "cash only", "7:32", "16:31", "18:53", "15:00 to 23:00", "bears may appear", "about 7 minutes",
              "Kansai WIDE Area Pass", "we could not read the times or fares", "none is mixed", "regular schedules"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# not verified or prices kept off the page (kinosaki-sources.md): bath, pass, ropeway and bike prices, ropeway hours, crab
# season dates, bus times, snow figures
for _w in ("1,500", "800 yen", "750", "1,200", "620", "1,600", "12,000", "44 cm", "126 cm", "113 cm", "November to March",
           "crab season runs", "ropeway runs from", "journey takes", "tattoo-friendly inns"):
    if re.search(r"(?<![\d,:])" + re.escape(_w), _text):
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
           "blog/osaka-station-guide.html", "blog/japan-onsen-guide.html", "blog/nara-day-trip.html", "blog/winter-travel-packing-list.html",
           "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/japan-onsen-guide" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the onsen hub card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Kinosaki Onsen: title card with a stone bridge and willows over the canal at night" width="680" height="340" loading="lazy">\n'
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
    """A dark title card in the style of the other route cards: the name, a stone bridge over the canal, willows and lamps."""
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
    d.text((44 * S, 62 * S), "Kinosaki", font=ImageFont.truetype(fb, 50 * S), fill=(255, 255, 255))
    d.text((44 * S, 122 * S), "Onsen", font=ImageFont.truetype(fb, 36 * S), fill=(255, 255, 255))
    d.text((46 * S, 182 * S), "Hyogo, from Kyoto and Osaka", font=ImageFont.truetype(fb, 22 * S), fill=(220, 226, 246))
    d.text((46 * S, 224 * S), "Trains, baths, tattoos, yukata", font=ImageFont.truetype(fr, 19 * S), fill=(201, 209, 240))

    def P(pts, c):
        d.polygon([(x * S, y * S) for x, y in pts], fill=c)

    def E(box, c):
        d.ellipse(tuple(v * S for v in box), fill=c)
    d.rectangle((400 * S, 268 * S, 680 * S, 340 * S), fill=(37, 58, 110))                      # the canal
    d.rectangle((400 * S, 258 * S, 680 * S, 268 * S), fill=(233, 237, 248))                     # snowy bank
    for x in (458, 652):                                                                        # willows: trunk, crown and hanging strands
        d.line(((x * S, 258 * S), (x * S, 178 * S)), fill=(59, 46, 42), width=5 * S)
        for k in range(-7, 8):
            x0 = x + k * 4
            top = 172 + abs(k) * 2
            d.line(((x0 * S, top * S), ((x0 + k * 0.6) * S, (236 - abs(k) * 2) * S)), fill=(118, 132, 96), width=2 * S)
        d.chord(((x - 30) * S, 162 * S, (x + 30) * S, 196 * S), 180, 360, fill=(242, 244, 251))   # snow on the crown
    d.arc(((470 * S, 236 * S), (610 * S, 300 * S)), 180, 360, fill=(201, 206, 224), width=7 * S)   # the arched stone bridge
    d.arc(((476 * S, 232 * S), (604 * S, 296 * S)), 180, 360, fill=(242, 244, 251), width=3 * S)
    for x in (500, 580):                                                                        # lamps
        E((x - 16, 222, x + 16, 254), (255, 217, 138, 80))
        d.rectangle(((x - 5) * S, 232 * S, (x + 5) * S, 244 * S), fill=(255, 227, 160))
    for x, y in ((420, 60), (470, 40), (560, 70), (640, 36), (610, 120), (430, 130), (660, 150), (520, 100)):
        E((x - 3, y - 3, x + 3, y + 3), (255, 255, 255, 190))                                  # falling snow
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-kinosaki-link): a sentence before "Leaving Kyoto by train or bus" in the Kyoto Station guide and
#      before "Leaving Osaka by train" in the Osaka Station guide. Checked before anything is written.
CALLOUT = ('<p class="ps-kinosaki-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
           'font-size:0.92rem;margin:20px 0;">%s</p>')
LINK_A = '<a href="/blog/kinosaki-onsen?src=%s" style="color:#00C9A7;text-decoration:underline;">%s</a>'
LINKS = [
    ("kyoto-station-guide.html", '<h2 id="leaving">Leaving Kyoto by train or bus</h2>',
     CALLOUT % ("The Limited Express Kinosaki runs direct from Kyoto to the onsen town of Kinosaki in about two and a half hours. Our "
     + LINK_A % ("kyoto_kinosaki", "Kinosaki Onsen guide") + " has the trains, the baths and tattoos.")
     + "\n" + '<h2 id="leaving">Leaving Kyoto by train or bus</h2>'),
    ("osaka-station-guide.html", '<h2 id="leaving">Leaving Osaka by train</h2>',
     CALLOUT % ("The Limited Express Kounotori runs direct from Shin-Osaka and Osaka to Kinosaki Onsen in about 2 hours 50. Our "
     + LINK_A % ("osaka_kinosaki", "Kinosaki Onsen guide") + " has the trains, the baths and tattoos.")
     + "\n" + '<h2 id="leaving">Leaving Osaka by train</h2>'),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-kinosaki-link" in _txt:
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
    changed.append(_f + " (link to the Kinosaki Onsen article)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
