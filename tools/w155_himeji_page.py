#!/usr/bin/env python3
"""
w155: new page /blog/himeji-castle-day-trip (5 Dec 2026, owner's go-ahead: "yes, start with Himeji", the next page
after the Sapporo Snow Festival). A Himeji Castle day trip from Osaka, Kyoto and Kobe, and by Shinkansen from Hiroshima
and Tokyo: the JR Special Rapid and Shinkansen times (JR West's December 2026 timetables), Sanyo Railway, the JR Pass and
JR West's regional passes, Himeji Station (exit, the walk, lockers, the tourist information centre, the winter loop bus),
the castle's hours and closing days, the timed digital tickets and the cap at the keep, what to know before you go in
(shoes off, steep stairs, bags, strollers, wheelchairs), the free volunteer guides and audio guides, this winter (the
11 December free day, the light-up, the illumination, the building work to July 2027), cherry blossoms, Koko-en, Mt
Shosha and Engyoji (the ropeway closed 5 Feb to 28 Oct 2027), our own example day, Himeji and Kobe in one day, food,
weather and help. An article without its own Pocket Guide: it points to the Osaka Station and Kyoto Station Pocket
Guides. Built from the Snow Festival generator (w154): same template, helpers, TOC tiles, FAQ, related posts and the one
Sources list. Official sources are NAMED, never linked (D59).

Run from the repo root:  python3 tools/w155_himeji_page.py   (right after w154 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (a hub card after the Arima card under Osaka Station), w75
(Packy, topic "japan", starters "himeji"), w76, w77, w79, w87, w92, w137, w97 and w72 (see CLAUDE.md). A card on /blog
and a sitemap entry (this script). Links in (marker ps-himeji-link, idempotent): a sentence after the Osaka travel
guide's Himeji paragraph and one after the Arima sentence in the Osaka Station guide.

Facts: ONLY from docs/research/himeji-sources.md (read 5 Dec 2026: Himeji City's castle pages, the Himeji Castle official
site and its digital ticket site, the Himeji Convention & Visitors Bureau, Koko-en, the Mt Shosha Ropeway, Engyoji, a
Shinki Bus notice, JR West's timetables, pass and ICOCA pages, JNTO and the Japan Meteorological Agency), the JAPAN RAIL
PASS wording from japan-itinerary-sources.md and the Japan Visitor Hotline from japan-basics-sources.md. The note's
"Not verified" list is obeyed: no Shinki Bus times or fares, no loop bus hours, no JR or Sanyo fares ("check the fare"),
no station viewing deck directions, no moat boat, no 2027 cherry blossom dates, no Engyoji opening hours, no summer
hours, no "Kansai Area Pass". JNTO's out-of-date price and restoration year are not used. Body copy carries no prices
(the castle, Koko-en, guides, the ropeway and luggage are "a fee"); prices are for Packy only. Partner names never appear
in our own words (D47).

Partner blocks (no Klook, no Booking.com, no luggage storage, no transfer box, no car rental): a tours box with a search
for "himeji castle" (placement gyg-himeji-castle-day-trip, cmp ps-himeji-castle-day-trip; the widget's results checked
5 Dec 2026: Himeji Castle guided tours) after the tickets section, and a row of two targeted searches under it (placement
gyg-himeji-castle-day-trip-picks, cmp -1 and -2; checked: Himeji and Kobe day trips, Kobe beef and sake tours); the eSIM
tiles copied from the Japan guide (placement airalo-himeji-castle-day-trip) before "Plan the trip". SafetyWing from w64.

Hero: the white main keep at dusk on its tall curved stone walls, two smaller keeps, pines in front, a low sun, no people
(tools/hero_scene.py, kind "himeji-white"). The blog card image public/images/himeji-castle-day-trip-card-680.webp is
drawn here with Pillow (title, a white keep on stone walls); an existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/himeji-castle-day-trip.html from the site template plus new body content.
  2. Makes public/images/himeji-castle-day-trip-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Snow Festival card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the links (marker ps-himeji-link) in the Osaka travel guide and the Osaka Station guide.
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
SLUG = "himeji-castle-day-trip"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-05"
READ_MIN = 12   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_himeji"   # ?src= on our own links from this page

TITLE = "Himeji Castle Day Trip: Trains, Tickets, Opening Hours and Tips | PackSmart Blog"
H1 = "Himeji Castle Day Trip: Trains, Tickets and Tips"
DESC = ("Himeji Castle from Osaka, Kyoto or Kobe: train times, the timed tickets, opening hours and closing days, what to know "
        "inside, Koko-en and Mt Shosha.")
KEYWORDS = ("Himeji Castle day trip, Osaka to Himeji, Kyoto to Himeji, Himeji Castle tickets, Himeji Castle opening hours, "
            "Himeji Castle JR Pass, Himeji Station to castle, Koko-en garden, Mt Shosha Engyoji, Himeji and Kobe in one day")
CARD_IMG = "himeji-castle-day-trip-card-680.webp"
CARD_TEXT = ("The Special Rapid and the Shinkansen from Osaka, Kyoto and Kobe, the timed tickets, opening hours, shoes off "
             "and the stairs, Koko-en and Mt Shosha.")

if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 5 December 2026; the URLs are in
#      docs/research/snow-festival-sources.md.
CHECKED = "Checked 5 December 2026."
SRC = {
    "city": "Himeji City: the Himeji Castle pages (visitor guide, tickets, digital tickets, the route, the building work, the light-up, drones, history and World Heritage) and the city FAQ",
    "castle": "Himeji Castle official site (Himeji Castle Management Office): the FAQ, the English guided tour and the audio guide",
    "ticket": "Himeji Castle digital ticket site (Shirasagi Ticket): the English pages and FAQ",
    "bureau": "Himeji Convention & Visitors Bureau (Japanese and English sites): access, lockers and luggage storage, the loop bus, the audio guide and app, the illumination and the local food",
    "jr": "JR West: JR Odekake timetables for Himeji, Osaka and the Shinkansen (December 2026), the JR-WEST RAIL PASS pages and the ICOCA area page",
    "jrpass": "JAPAN RAIL PASS official site",
    "kokoen": "Koko-en official site: visiting, the tea house and the English pages",
    "shosha": "Mt Shosha Ropeway and Shoshazan Engyoji official sites, and a Shinki Bus timetable notice (11 March 2026)",
    "jnto": "JNTO (Japan National Tourism Organization): Himeji Castle and Himeji Castle cherry blossoms",
    "jma": "Japan Meteorological Agency: climate normals for Himeji, 1991 to 2020",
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
    ("Do I need to book Himeji Castle tickets?",
     "There is no booking system, but the castle sells timed digital tickets up to 90 days ahead, 500 for each 30-minute "
     "slot from 9:00 to 15:30. It says there may be times of day when no same-day tickets are sold, and asks visitors to "
     "buy in advance where they can. A ticket is valid only on its day."),
    ("How long do you need at Himeji Castle?",
     "The castle says about 1 hour for the keeps and 1.5 to 2 hours for the whole paid area with the West Bailey. Add about "
     "20 minutes' walk each way from Himeji Station, and up to an hour's wait at the keep on busy days."),
    ("When is Himeji Castle open?",
     "Every day from 9:00 to 17:00, last entry 16:00, except 29 and 30 December. It may close without notice in bad "
     "weather."),
    ("How do I get from Osaka to Himeji?",
     "The JR Special Rapid from Osaka takes about 1 hour and leaves about every 15 minutes. The Shinkansen from "
     "Shin-Osaka takes about 30 minutes. Sanyo Railway's direct limited express from Hanshin Umeda takes about 1 hour 30."),
    ("Is the JR Pass valid to Himeji?",
     "Yes, on JR trains: the Special Rapid and the Hikari, Kodama and Sakura Shinkansen. The Nozomi and Mizuho need the "
     "extra NOZOMI MIZUHO Ticket bought before boarding. Sanyo Railway is a private line and is not covered."),
    ("Can you do Himeji and Kobe in one day?",
     "The Special Rapid between Himeji and Sannomiya takes about 40 minutes and runs about every 15 minutes. The castle's "
     "last entry is 16:00, so visit the castle first and go to Kobe after."),
    ("Is Himeji Castle free on 11 December?",
     "Yes. 11 December is the day the castle became a World Heritage site, and the castle and the facilities around it are "
     "free that day, so no tickets for that date are sold."),
    ("When do the cherry blossoms bloom at Himeji Castle?",
     "Usually from late March to early April, Himeji City says. The 2027 dates are not announced. Keep entry may be "
     "limited in the season, JNTO says."),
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
    "about": [{"@type": "Place", "name": "Himeji Castle"}, {"@type": "Place", "name": "Koko-en"},
              {"@type": "Place", "name": "Engyoji"}, {"@type": "Place", "name": "Himeji"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Himeji Castle day trip", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: Himeji Castle in a day"),
    ("getting-there", "Getting there"),
    ("passes", "The JR Pass and other passes"),
    ("station", "Himeji Station"),
    ("tickets", "Hours and tickets"),
    ("inside", "Before you go in"),
    ("guides", "Guides and audio guides"),
    ("winter", "This winter, and the cherry blossoms"),
    ("kokoen", "Koko-en garden"),
    ("shosha", "Mt Shosha and Engyoji"),
    ("example-day", "A day in Himeji (our example)"),
    ("kobe", "Himeji and Kobe in one day"),
    ("food", "Food and weather"),
    ("help", "Help on the spot"),
    ("plan", "Plan the trip"),
    ("save-offline", "Pocket Guides for the way there"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "getting-there": "Getting there", "passes": "Passes", "station": "Station",
    "tickets": "Tickets", "inside": "Inside", "guides": "Guides", "winter": "This winter", "kokoen": "Koko-en",
    "shosha": "Mt Shosha", "example-day": "A day here", "kobe": "With Kobe", "food": "Food, weather", "help": "Help",
    "plan": "Plan", "save-offline": "Pocket Guides", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "The day in brief"),
    ("getting-there", "&#128645;", "Getting there", "Trains, times"),
    ("station", "&#128682;", "Himeji Station", "Exit, lockers"),
    ("tickets", "&#127915;", "Hours, tickets", "Timed tickets"),
    ("inside", "&#129510;", "Before you go in", "Shoes, stairs"),
    ("winter", "&#10052;&#65039;", "This winter", "Free day, works"),
    ("kokoen", "&#127807;", "Koko-en", "The garden"),
    ("example-day", "&#128339;", "A day here", "Our example"),
    ("help", "&#8505;&#65039;", "Help", "Info, numbers"),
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
<h2>Quick answer: Himeji Castle in a day</h2>
<ul>
<li><strong>Getting there:</strong> the JR Special Rapid takes about 1 hour from Osaka, about 1 hour 30 from Kyoto and 40 minutes from Sannomiya (Kobe), about every 15 minutes. The Shinkansen takes about 30 minutes from Shin-Osaka.</li>
<li><strong>Station to castle:</strong> about 1 km up Otemae-dori from the North exit, a 15 to 20 minute walk.</li>
<li><strong>Open:</strong> 9:00 to 17:00, last entry 16:00, every day except 29 and 30 December.</li>
<li><strong>Tickets:</strong> buy a timed digital ticket in advance if you can; at some times of day no same-day tickets are sold. Free on 11 December.</li>
<li><strong>Allow:</strong> 1.5 to 2 hours inside, the castle says. Shoes come off in the buildings and the stairs are very steep, so bring thick socks.</li>
<li><strong>Bags:</strong> wheeled bags must go in a locker, and the castle has few, so leave them at the station.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From Himeji City, the castle&rsquo;s own site and JR West&rsquo;s timetables, checked 5 Dec 2026.</p>
</div>"""

GETTING = """<h2 id="getting-there">Getting there</h2>
<p>Himeji is west of Kobe on the JR line from Kyoto and Osaka, and a stop on the Sanyo Shinkansen. The times below are from JR West&rsquo;s timetables for December 2026 and the castle&rsquo;s own access page.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>From</th><th>How</th><th>Time</th><th>Good to know</th></tr></thead>
<tbody>
<tr><td><strong>Osaka</strong></td><td>JR Special Rapid (Shinkaisoku) from Osaka Station</td><td>About 1 hour</td><td>Leaves at :00, :15, :30 and :45 through the day, platform 4 or 5</td></tr>
<tr><td><strong>Shin-Osaka</strong></td><td>Shinkansen</td><td>About 30 minutes</td><td>Not every Nozomi stops at Himeji; check the train</td></tr>
<tr><td><strong>Kyoto</strong></td><td>JR Special Rapid, the same trains via Osaka</td><td>About 1 hour 30</td><td>The Shinkansen from Kyoto takes about 45 minutes</td></tr>
<tr><td><strong>Kobe (Sannomiya)</strong></td><td>JR Special Rapid</td><td>About 40 minutes</td><td>Or Sanyo Railway&rsquo;s direct limited express from Kobe-Sannomiya, about 1 hour</td></tr>
<tr><td><strong>Umeda (Hanshin)</strong></td><td>Sanyo Railway&rsquo;s direct limited express to Sanyo Himeji</td><td>About 1 hour 30</td><td>A private line, no change of train; Sanyo Himeji is next to JR Himeji</td></tr>
<tr><td><strong>Hiroshima</strong></td><td>Shinkansen</td><td>About 1 hour</td><td>Okayama is about 20 minutes away</td></tr>
<tr><td><strong>Tokyo</strong></td><td>Shinkansen (Nozomi)</td><td>About 3 hours</td><td>The Hikari takes about 3 hours 30</td></tr>
</tbody></table></div>
<ul>
<li><strong>Sample trains:</strong> the Special Rapid leaving Kyoto at 9:45 calls at Shin-Osaka 10:09, Osaka 10:15 and Sannomiya 10:38, and reaches Himeji at 11:18. Going back, the 11:12 from Himeji reaches Sannomiya 11:51, Osaka 12:13 and Kyoto 12:44.</li>
<li><strong>A Seat:</strong> some Special Rapids have a paid reserved car, &ldquo;A Seat&rdquo;; the other cars need no reservation.</li>
<li><strong>Last trains back:</strong> the last Special Rapids toward Osaka and Kyoto leave Himeji at 22:35 and 22:56 (Osaka 23:57, Kyoto 0:30 on the later one). The last Shinkansen to Tokyo leaves at 20:02. Check on the day; JR West says its times are a guide.</li>
<li><strong>Fares:</strong> we have not read the JR or Sanyo fares from the operators, so check the fare for your trip.</li>
<li><strong>From the airports:</strong> the Himeji bureau lists airport buses from Itami (about 1 hour 20, four a day each way) and Kansai Airport (about 2 hours 20, five a day each way). From Kobe Airport, the Port Liner to Sannomiya and then the Special Rapid take about 1 hour in all.</li>
</ul>
""" + sources(["jr", "castle", "bureau"])

PASSES = """<h2 id="passes">The JR Pass and other passes</h2>
<ul>
<li><strong>JAPAN RAIL PASS:</strong> covers the Special Rapid and the Hikari, Kodama and Sakura Shinkansen to Himeji. The Nozomi and Mizuho are not covered unless you also buy the NOZOMI MIZUHO Ticket before boarding, the JAPAN RAIL PASS official site says.</li>
<li><strong>Kansai WIDE Area Pass</strong> (JR West, five days in a row): Himeji is in its area. It covers the Special Rapid, and reserved seats on the Sanyo Shinkansen between Shin-Osaka and Okayama, Nozomi and Mizuho included. Book the seat before you board.</li>
<li><strong>Kansai-Hiroshima Area Pass</strong> (JR West, five days): covers the Sanyo Shinkansen between Shin-Osaka and Hiroshima, so Himeji too.</li>
<li><strong>Kansai Mini Pass</strong> (JR West, three days): its area ends at Maiko, west of Kobe, so it does not reach Himeji.</li>
<li><strong>Not covered by JR passes:</strong> Sanyo Railway, the city buses and the Mt Shosha Ropeway.</li>
<li><strong>IC cards:</strong> ICOCA and other IC cards cannot be used on the Shinkansen, JR West says. The castle&rsquo;s ticket counters take IC cards.</li>
</ul>
""" + sources(["jrpass", "jr", "city"])

STATION = """<h2 id="station">Himeji Station</h2>
<ul>
<li><strong>Which exit:</strong> the North exit (the bureau calls it the Himeji Castle exit). The castle stands at the end of Otemae-dori, about 1 km straight ahead: a 15 to 20 minute walk, or about 5 minutes by bus to the Otemon-mae stop and a 5-minute walk from there.</li>
<li><strong>From the gate to the keep:</strong> about 15 minutes on foot inside the castle, uphill, the castle says.</li>
<li><strong>Lockers:</strong> coin lockers outside the JR gates by the South exit and by the Himeji Castle exit (6:30 to 24:00), in the Grand Festa underground mall (6:30 to 21:30) and at Sanyo Himeji station. The castle has only a few lockers, the bureau says, so leave bags at the station first.</li>
<li><strong>Bag storage:</strong> two shops near the station keep bags for the day for a fee, 9:00 to 18:00, with a limit on how many; one takes cash only.</li>
<li><strong>Tourist information:</strong> the Himeji tourist information centre (Navi Port) is in the station&rsquo;s central concourse, on the north-west side, 8:30 to 18:30, closed 29 and 30 December.</li>
<li><strong>Loop bus:</strong> the castle loop bus from platform 6 at the North exit stops at the castle&rsquo;s Otemon gate and Koko-en. This winter it runs only on Saturdays, Sundays and holidays (December to February) and may not run at New Year. Its hours were not readable on the operator&rsquo;s site.</li>
</ul>
""" + sources(["city", "castle", "bureau", "jnto"])

TICKETS = """<h2 id="tickets">Hours and tickets</h2>
<ul>
<li><strong>Open:</strong> 9:00 to 17:00, last entry 16:00. To see the main keep, be at its entrance by 16:10; windows start closing at 16:30.</li>
<li><strong>Closed:</strong> 29 and 30 December. Open on 31 December and New Year&rsquo;s Day. The castle may close without notice in bad weather.</li>
<li><strong>Timed digital tickets:</strong> on sale 90 days ahead, 500 for each 30-minute arrival slot from 9:00 to 15:30, up to 10 people per purchase, by credit card. A ticket is valid only on its day and can be cancelled while unused.</li>
<li><strong>Same-day tickets</strong> are still sold at the windows and machines, but Himeji City says there may be times of day when none are sold, depending on the digital sales. Buy in advance if you can.</li>
<li><strong>Waiting at the keep:</strong> the keep takes up to 1,000 people an hour, so on busy days you queue at its entrance, up to about an hour. A digital ticket does not skip that queue. There is no re-entry.</li>
<li><strong>Price:</strong> there is an admission fee for adults (18 and over); under 18s enter free (choose &ldquo;Child&rdquo; online and show a passport). Since 1 March 2026 Himeji residents pay less; visitors pay the general price. A combined ticket with Koko-en is sold too.</li>
<li><strong>Paying at the castle:</strong> cash, credit cards, transport IC cards and QR payments.</li>
</ul>
""" + sources(["city", "castle", "ticket"])

INSIDE = """<h2 id="inside">Before you go in</h2>
<ul>
<li><strong>Shoes off:</strong> no outdoor shoes in the buildings. At the gate everyone gets a shoulder bag for shoes and belongings, to take home. In winter the floors are very cold, so the castle suggests thick socks with grips or indoor shoes with a heel.</li>
<li><strong>Stairs:</strong> the way up to the keep is &ldquo;like a light mountain climb&rdquo;, the castle says, and the stairs inside are very steep and narrow, with handrails and no lift. Wear clothes you can move in. Visitors who have been drinking are turned away.</li>
<li><strong>Bags:</strong> carry what you bring in a backpack so both hands are free. Wheeled bags must go in a paid locker; large items may be refused.</li>
<li><strong>Strollers:</strong> not used inside the castle; you leave them at a set place when you enter.</li>
<li><strong>Wheelchairs:</strong> the buildings cannot be visited in a wheelchair. With two or three experienced helpers there is a route to the courtyard below the keep. The castle lends canes but not wheelchairs.</li>
<li><strong>Photos:</strong> no tripods, monopods or selfie sticks inside the buildings. No drones over the castle; flying one can be fined.</li>
<li><strong>Other rules:</strong> no smoking, no bins inside (take rubbish with you), and no pets in the paid area except assistance dogs.</li>
<li><strong>Building work:</strong> from July 2026 to about late July 2027 there is scaffolding around turrets and gates near the keep. Himeji City says it affects the visit, the view of the keep and the night light-up, and parts of the route are narrower. Check on the day.</li>
</ul>
<h3>What you see</h3>
<ul>
<li><strong>The main keep:</strong> five roofs outside and six floors plus a basement inside, joined to three smaller keeps by connecting turrets. All of them are National Treasures. Two central pillars of 24.6 m run up through it, and a small shrine sits on the top floor.</li>
<li><strong>The West Bailey</strong> (Nishi-no-maru) and its long corridor, the Hyakken Roka, where the ladies-in-waiting of Princess Senhime lived, and the Kesho Yagura.</li>
<li><strong>On the way:</strong> the Hishi Gate, the biggest gate in the castle, the curved &ldquo;fan&rdquo; stone walls and Okiku&rsquo;s Well.</li>
<li><strong>Its story:</strong> the keep group was finished in 1609. In 400 years the castle never saw battle and escaped the bombing of the Second World War. In 1993 it became one of Japan&rsquo;s first World Heritage sites, and it reopened in March 2015 after the restoration begun in 2009.</li>
</ul>
""" + sources(["castle", "city", "jnto"])

GUIDES = """<h2 id="guides">Guides and audio guides</h2>
<ul>
<li><strong>Free volunteer guides</strong> for visitors from abroad: no booking; when one is free, they stand just inside the ticket gate with a &ldquo;Free Guide&rdquo; sign.</li>
<li><strong>English guided tour</strong> by the castle: every open day at 10:00 and 13:00, about 1 hour 45, up to 10 people; sign up at the information desk on the day. It has a fee, and admission is extra.</li>
<li><strong>Audio guides:</strong> a free audio guide on the castle&rsquo;s official site in six languages, English included, and a rental audio guide at the information room by the ticket gate, for a fee. The bureau also has an AR app, &ldquo;Himeji Castle Discovery&rdquo;.</li>
</ul>
""" + sources(["city", "castle", "bureau"])

WINTER = """<h2 id="winter">This winter, and the cherry blossoms</h2>
<ul>
<li><strong>11 December:</strong> the castle and the facilities around it are free, the day it became a World Heritage site, so no tickets are sold for that date. On 11 December 2026 the first 4,000 visitors get a special shoulder bag.</li>
<li><strong>Light-up:</strong> the castle is lit every night from sunset to midnight, with short colour shows at 20:00 and 21:00. The building work may affect it.</li>
<li><strong>Illumination:</strong> &ldquo;Atarayo no Yumekagami&rdquo; in Sannomaru Square, free, 17:00 to 22:00, from 7 December 2026 to 11 January 2027, with projection mapping on the stone walls.</li>
<li><strong>At night</strong> Sannomaru Square and the area round it close from 0:00 to 5:00.</li>
<li><strong>Winter weather:</strong> January in Himeji averages a high of 9.6&deg;C and a low of 0.2&deg;C (Japan Meteorological Agency, 1991 to 2020), and the castle&rsquo;s floors are cold.</li>
<li><strong>Cherry blossoms:</strong> usually from late March to early April across the castle grounds, Himeji City says; over 1,000 trees, JNTO says. They are free to see in the outer grounds. JNTO says keep entry may be limited in the season. The 2027 dates are not announced.</li>
</ul>
""" + sources(["city", "ticket", "bureau", "jma", "jnto"])

KOKOEN = """<h2 id="kokoen">Koko-en garden</h2>
<ul>
<li><strong>What:</strong> nine walled Japanese gardens in the style of the Edo period on 3.5 hectares, on the west side of the castle, a 5-minute walk away, with the castle as the backdrop.</li>
<li><strong>Hours:</strong> 9:00 to 17:00, last entry 16:30; closed 29 and 30 December. Admission is a fee, under 18s free; a combined ticket with the castle is sold at both ticket offices.</li>
<li><strong>Tea house:</strong> Soju-an serves tea from noon to 16:00 (last order 15:40), with no reservations; it is closed from 21 December to 5 January.</li>
<li><strong>Good to know:</strong> no food or drink may be brought in, and there are a few coin lockers by the office.</li>
</ul>
""" + sources(["kokoen", "bureau"])

SHOSHA = """<h2 id="shosha">Mt Shosha and Engyoji</h2>
<div class="ps-warn"><strong class="h">The ropeway closes from 5 February to 28 October 2027</strong>
<p>The Mt Shosha Ropeway closes for major renovation from Friday 5 February to Thursday 28 October 2027, and the temple&rsquo;s shuttle bus on the mountain stops too. Engyoji stays open and can be reached on foot by six trails, about 30 minutes to an hour one way, the temple says.</p></div>
<ul>
<li><strong>What:</strong> Engyoji, a Tendai temple on Mt Shosha (371 m), about 6 km north-west of the castle. The Maniden hall stands on pillars on the slope; the three halls in the western valley were a filming location for &ldquo;The Last Samurai&rdquo; (2003).</li>
<li><strong>Getting there:</strong> a bus from Himeji Station to the ropeway, about 30 minutes, then the ropeway, about 4 minutes, at :00, :15, :30 and :45 from 8:30. This winter the last ride up is at 16:45.</li>
<li><strong>On the mountain:</strong> about 1 km, 15 to 20 minutes on foot, from the top station to the Maniden; allow about 2 hours with the three halls. Entry is by donation, for a fee.</li>
<li><strong>New Year:</strong> on 31 December the ropeway runs at night from 21:00, and on 1 January from 5:30 for the sunrise.</li>
</ul>
""" + sources(["shosha"])

DAY = """<h2 id="example-day">A day in Himeji (our example)</h2>
<p>This is <strong>our own example</strong>, put together from the official times. Buy the castle ticket for a slot that fits your train.</p>
<ol>
<li><strong>Morning:</strong> the 9:45 Special Rapid from Kyoto (Osaka 10:15) reaches Himeji at 11:18. Leave bags in a locker at the station and walk up Otemae-dori, 15 to 20 minutes.</li>
<li><strong>Midday:</strong> the castle, 1.5 to 2 hours with the West Bailey. Socks on, shoes in the bag.</li>
<li><strong>Afternoon:</strong> Koko-en, a 5-minute walk, until 17:00.</li>
<li><strong>Evening:</strong> back to the station; Sannomiya for dinner in Kobe is about 40 minutes, or stay for the castle&rsquo;s light-up after dark.</li>
</ol>
""" + sources(["jr", "city", "kokoen"])

KOBE = """<h2 id="kobe">Himeji and Kobe in one day</h2>
<ul>
<li><strong>Between them:</strong> the Special Rapid between Himeji and Sannomiya takes about 40 minutes, about every 15 minutes; the Shinkansen between Himeji and Shin-Kobe takes 16 to 22 minutes.</li>
<li><strong>Castle first:</strong> last entry is 16:00, so do the castle in the morning or early afternoon and Kobe after.</li>
<li><strong>Arima Onsen,</strong> Kobe&rsquo;s hot spring town, is reached from Sannomiya; our <a href="/blog/arima-onsen?src=__SRCQ__">Arima Onsen guide</a> has the trains and buses.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["jr", "castle"])

FOOD = """<h2 id="food">Food and weather</h2>
<ul>
<li><strong>Local food,</strong> as the Himeji bureau lists it: almond toast at breakfast, Himeji oden with ginger soy sauce, Himeji beef and anago (saltwater eel).</li>
<li><strong>Picnics:</strong> the castle has no bins and no roofed picnic place; you can eat in Sannomaru Square, the square north of it or the peony garden west of it.</li>
<li><strong>Weather</strong> (Japan Meteorological Agency normals, 1991 to 2020): December averages 6.6&deg;C, January 4.4&deg;C, February 5.0&deg;C, March 8.3&deg;C and April 13.6&deg;C.</li>
<li><strong>Closed now:</strong> the Hyogo Prefectural Museum of History is closed, and the Himeji City Museum of Art is closed until the end of 2027.</li>
</ul>
""" + sources(["bureau", "castle", "jma"])

HELP = """<h2 id="help">Help on the spot</h2>
<ul>
<li><strong>At the castle:</strong> the Himeji Castle Management Office, north side of Sannomaru Square, handles lost property and questions: <a href="tel:+81792851146">079-285-1146</a>.</li>
<li><strong>Tourist information:</strong> the centre in the station&rsquo;s central concourse, <a href="tel:+81792870003">079-287-0003</a>.</li>
<li><strong>Emergencies:</strong> police <a href="tel:110">110</a>; fire and ambulance <a href="tel:119">119</a>. The Japan Visitor Hotline, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day in English, Chinese and Korean.</li>
</ul>
""" + sources(["city", "castle"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Our <a href="/blog/osaka-travel-guide?src=__SRCQ__">Osaka travel guide</a> has more day trips from Osaka, and our <a href="/blog/osaka-station-guide?src=__SRCQ__">Shin-Osaka and Osaka Station guide</a> the platforms, lockers and the Shinkansen. From Kyoto, our <a href="/blog/kyoto-station-guide?src=__SRCQ__">Kyoto Station guide</a> has the same. Going on west? Our <a href="/blog/osaka-to-hiroshima?src=__SRCQ__">Osaka to Hiroshima guide</a> has the Shinkansen. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

_PG = ("<a class=\"ps-btn2\" href=\"/%s-pocket?src=__SRCQ__\" onclick=\"try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}\" "
       "style=\"display:inline-block;text-decoration:none;margin:0 8px 8px 0;\">%s</a>")
SAVE_BOX = ("""<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">Pocket Guides for the way there: no app, works offline</h3>
<p>Most day trips to Himeji start at Shin-Osaka, Osaka or Kyoto Station. Each Pocket Guide has the exits, the platforms, lockers and help on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p>""" + "\n".join(_PG % (k, n) for k, n in (("osaka", "Shin-Osaka and Osaka Pocket Guide"), ("kyoto", "Kyoto Station Pocket Guide"))) + """</p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""").replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 5 December 2026 against Himeji City&rsquo;s castle pages, the Himeji Castle official site and its digital ticket site, the Himeji Convention &amp; Visitors Bureau, Koko-en, the Mt Shosha Ropeway and Engyoji, JR West&rsquo;s timetables and pass pages, the JAPAN RAIL PASS official site, JNTO and the Japan Meteorological Agency. Where official pages disagree (the castle&rsquo;s price and the year the restoration began on an older JNTO page, the journey times) we use Himeji City and JR West&rsquo;s timetables. We could not read the bus operator&rsquo;s own site, so there are no bus times or fares on this page, and no train fares. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>5 Dec 2026:</strong> first version: getting there and the passes, Himeji Station, hours and tickets, before you go in, guides, this winter and the cherry blossoms, Koko-en, Mt Shosha, an example day, Himeji and Kobe, food and weather, and help.</li>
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
    + _card("Osaka Travel Guide", "Day trips from Osaka, the main sights and food, and getting around.", "/blog/osaka-travel-guide", "Destination Guide")
    + _card("Shin-Osaka and Osaka Station Guide", "The Shinkansen and JR platforms, lockers and the way to Umeda.", "/blog/osaka-station-guide", "Station Guide")
    + _card("Arima Onsen", "Kobe's hot spring town: trains and buses, the two public baths and their hours.", "/blog/arima-onsen", "Destination Guide")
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




GYG_Q = "himeji castle"   # widget results checked 5 Dec 2026: Himeji Castle guided tours
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Himeji Castle tours")
           .replace("__BLURB__", "Guided tours of Himeji Castle, as listed by our partner. Check what is included, whether the castle ticket is part of it, the meeting point and the dates before you book.")
           .replace("__MORE__", "See more Himeji Castle tours")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w140's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Himeji and Kobe day trips", "himeji kobe day trip"),   # checked 5 Dec 2026: Himeji and Kobe day trips
             ("Kobe beef and sake tours", "kobe beef")]                # checked 5 Dec 2026: Kobe beef lunch and sake tours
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
    '<p>Himeji Castle, the white castle on its hill west of Kobe, is an easy day trip from Osaka, Kyoto or Kobe by JR train. '
    'It has never burned or been fought over, and its keep is one of Japan&rsquo;s original castles. '
    'This guide puts the official answers in one place: the trains and passes, the walk from the station, the timed tickets '
    'and opening hours, what to know before you take your shoes off, this winter&rsquo;s free day and building work, '
    'and the garden and mountain temple nearby.</p>',
    toc_html,
    QUICK,
    GETTING,
    PASSES,
    STATION,
    TICKETS,
    GYG_BOX,
    GYG_PICKS_ROW,
    INSIDE,
    GUIDES,
    WINTER,
    KOKOEN,
    SHOSHA,
    DAY,
    KOBE,
    FOOD,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>More castles?</strong> Our <a href="/blog/matsumoto-castle">Matsumoto Castle guide</a> has Japan&rsquo;s black castle under the Alps, '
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "himeji-white", 5 Dec 2026)
    __import__("hero_scene").scene("himeji-white"),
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
for _bad in ("Snow Festival", "Sapporo", "Odori", "Kamikochi", "Susukino", "Tsudome"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the Himeji article: %r" % _bad)
# no prices in our own words (owner's rule): no fare was read from an operator, so none at all (D64 not used)
if "ps-fare" in _vis:
    die("a fare span on the Himeji page: no operator fare was read")
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text)
if _yen:
    die("a price in the body copy: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the note's facts: said, not guessed
for _need in ("our own example", "9:00 to 17:00", "last entry 16:00", "29 and 30 December", "90 days ahead",
              "500 for each 30-minute", "1,000 people an hour", "11 December", "North exit", "about 1 km",
              "22:56", "20:02", "NOZOMI MIZUHO Ticket", "Kansai WIDE Area Pass", "does not reach Himeji",
              "5 February to 28 October 2027", "late July 2027", "thick socks", "Wheeled bags", "Free Guide",
              "1.5 to 2 hours", "check the fare", "7 December 2026 to 11 January 2027", "9.6", "0.2", "1609", "1993"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# not verified, out of date or prices kept off the page (himeji-sources.md "Prices" and "Not verified")
for _w in ("2,500", "1,000 yen", "2,600", "400 yen", "Kansai Area Pass", "moat boat", "boat ride", "2010",
           "18:00 in summer", "castle view deck", "viewing deck", "Engyoji is open", "100,000", "210 yen", "1,700",
           "book early", "best-preserved"):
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
for _p in ("osaka-pocket.html", "kyoto-pocket.html", "japan.html", "japan-budget.html",
           "blog/osaka-travel-guide.html", "blog/osaka-station-guide.html", "blog/kyoto-station-guide.html",
           "blog/osaka-to-hiroshima.html", "blog/arima-onsen.html", "blog/matsumoto-castle.html", "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/sapporo-snow-festival" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Snow Festival card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Himeji Castle day trip: title card with a white castle keep on stone walls" width="680" height="340" loading="lazy">\n'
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
    """A dark title card in the style of the other route cards: the name and a white keep on stone walls."""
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
    c0, c1 = (15, 15, 35), (44, 62, 112)
    for y in range(H * S):
        for x in range(W * S):
            t_ = min(1.0, max(0.0, (x / (W * S)) * 0.35 + (y / (H * S)) * 0.65))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t_) for i in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    d.text((44 * S, 62 * S), "Himeji Castle", font=ImageFont.truetype(fb, 42 * S), fill=(255, 255, 255))
    d.text((44 * S, 116 * S), "Day Trip", font=ImageFont.truetype(fb, 36 * S), fill=(255, 255, 255))
    d.text((46 * S, 178 * S), "From Osaka, Kyoto and Kobe", font=ImageFont.truetype(fb, 21 * S), fill=(222, 236, 250))
    d.text((46 * S, 220 * S), "Trains, tickets, hours", font=ImageFont.truetype(fr, 19 * S), fill=(204, 220, 240))

    def P(pts, c):
        d.polygon([(x * S, y * S) for x, y in pts], fill=c)
    d.ellipse((600 * S, 60 * S, 640 * S, 100 * S), fill=(246, 180, 143))                                               # sun
    P([(450, 340), (472, 300), (478, 246), (642, 246), (648, 300), (670, 340)], (141, 138, 160))                       # walls
    white, roof, edge = (245, 244, 239), (201, 204, 216), (140, 144, 166)
    for cx, y, w, h in ((560, 206, 120, 40), (560, 166, 100, 40), (560, 130, 80, 36), (560, 98, 60, 32),
                        (490, 216, 46, 30), (630, 216, 46, 30)):
        d.rectangle(((cx - w / 2 + 6) * S, y * S, (cx + w / 2 - 6) * S, (y + h) * S), fill=white)
        for k in range(int((w - 20) // 14)):
            x = cx - w / 2 + 12 + k * 14
            d.rectangle((x * S, (y + h / 2 - 3) * S, (x + 5) * S, (y + h / 2 + 2) * S), fill=(59, 58, 82))
        P([(cx - w / 2 - 10, y + 2), (cx - w / 2 + 6, y - 10), (cx + w / 2 - 6, y - 10), (cx + w / 2 + 10, y + 2)], roof)
        d.line((((cx - w / 2 - 10) * S, (y + 2) * S), ((cx + w / 2 + 10) * S, (y + 2) * S)), fill=edge, width=2 * S)
    P([(540, 88), (560, 74), (580, 88)], roof)
    d.rectangle((420 * S, 330 * S, 680 * S, 340 * S), fill=(27, 29, 66))
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-himeji-link): a sentence after the Osaka travel guide's Himeji paragraph and one after the
#      Arima sentence in the Osaka Station guide. Checked before anything is written.
CALLOUT = ('<p class="ps-himeji-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
           'font-size:0.92rem;margin:20px 0;">%s</p>')
LINK_A = '<a href="/blog/himeji-castle-day-trip?src=%s" style="color:#00C9A7;text-decoration:underline;">%s</a>'
_OTG = "Read the official Himeji Castle page for the day you go.</p>"
_OSG = "has the times, the two public baths and tattoos.</p>"
LINKS = [
    ("osaka-travel-guide.html", _OTG,
     _OTG + "\n" + CALLOUT % ("Going on your own? Our " + LINK_A % ("osaka_himeji", "Himeji Castle day trip guide")
     + " has the train times, the timed tickets, what to know before you go in, and this winter&rsquo;s building work.")),
    ("osaka-station-guide.html", _OSG,
     _OSG + "\n" + CALLOUT % ("Himeji Castle is about 30 minutes by Shinkansen from Shin-Osaka, or about 1 hour by Special Rapid from Osaka. Our "
     + LINK_A % ("osaka_himeji", "Himeji Castle day trip guide") + " has the trains, the tickets and the opening hours.")),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-himeji-link" in _txt:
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
    changed.append(_f + " (link to the Himeji article)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
