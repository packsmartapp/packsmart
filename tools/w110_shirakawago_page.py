#!/usr/bin/env python3
"""
w110: new page /blog/shirakawa-go (1 Dec 2026). Visiting Shirakawa-go (Ogimachi, Shirakawa Village, Gifu), the
thatched gassho-zukuri village, from Kanazawa and Takayama: the bus timetable in force from 1 December 2026 (every
Kanazawa run reservation only), how to book, fares, journey times and the stop; Takayama, Toyama and Takaoka on the same
line, and the new direct Takayama - Kanazawa buses that skip Shirakawa-go; the delay warning; arriving (bus terminal,
lockers, tourist information, toilets, cash; no ATM confirmed); the village's rules for visitors in its own words; what
to see (the Shiroyama viewpoint and its shuttle, the Wada, Kanda and Nagase houses, Myozenji, the open-air museum);
winter and the 2027 light-up (advance reservation only, no day-of entry, the 15:20 rule, no buses back); staying
overnight; Gokayama briefly; help. An article without its own Pocket Guide (like the Nagasaki day trip, w101): it points
to the Kanazawa Station guide and its Pocket Guide. Built from the Golden Gai generator (w107): same template, helpers,
TOC tiles, FAQ, related posts and the one Sources list; the tours box and its picks row as in w101. Official sources are
NAMED in plain text, never linked (D59).

Since w111 (1 Dec 2026) the Takayama section and the closing tip link our Takayama Station guide (/blog/takayama-station-guide).

Run from the repo root:  python3 tools/w110_shirakawago_page.py   (right after w109 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (the hub card after Kanazawa), w75 (Packy, topic "kanazawa",
starters "shirakawago"), w76, w77 (band, kind "central"), w79, w87, w92, w97 and w72 (see CLAUDE.md for the order).
A card on /blog (this script).

Facts: ONLY from docs/research/shirakawago-sources.md (read 1 Dec 2026 from Nohi Bus, Japan Bus Online, Shirakawa Village
Office, the Shirakawa-go Tourist Association, the Gasshozukuri Minkaen open-air museum, the World Heritage Center,
Kaetsuno Bus, the Gokayama Tourist Information Center and the Kanazawa City Tourism Association), plus 110, 119 and the
Japan Visitor Hotline from docs/research/japan-basics-sources.md. The note's "Gaps / blocked" section is obeyed: where
sources conflict both are given (shuttle fare and hours, Minkaen admission and house count, Wada House child fee, Kanda
House closing time, Nohi phone hours, walking times); the Kanazawa stand number is credited to Japan Bus Online only; no
ATM is claimed for the village; no car-free hours, smoking-area locations, check-in times or room prices are given;
the World Heritage Bus timetable was not read, so the page says where to check. Partner names and partner prices never
appear in our own words (D47); official bus fares and admission fees are given, as on the other route articles.

Partner blocks (no Klook, no car rental, no luggage storage, no transfer box): a tours box with a search for
Shirakawa-go (placement gyg-shirakawa-go, cmp ps-shirakawa-go-gyg) and a row of two searches under it (placement
gyg-shirakawa-go-picks, cmp ps-shirakawa-go-1 and -2); the eSIM tiles copied from the Japan guide (placement
airalo-shirakawa-go). SafetyWing from w64.

Hero: a drawn scene of gassho houses under snow (tools/hero_scene.py, kind "gassho-snow"). The blog card image
public/images/shirakawa-go-card-680.webp is drawn here with Pillow (title and a snowy A-frame roof); an existing copy is
kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/shirakawa-go.html from the site template plus new body content.
  2. Makes public/images/shirakawa-go-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the cost of living card (there is no Kanazawa card: station guides have none).
  4. Adds the page to public/sitemap.xml.
The links from the Kanazawa Station guide and its Pocket Guide to this page are made by w109 itself.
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
SLUG = "shirakawa-go"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-01"
READ_MIN = 14   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_shirakawago"   # ?src= on our own links from this page

TITLE = "Shirakawa-go 2026/27: Buses from Kanazawa and Takayama, the Winter Light-up and a Visit | PackSmart Blog"
H1 = "Shirakawa-go 2026/27: Buses from Kanazawa and Takayama, the Winter Light-up and a Visit"
DESC = ("Shirakawa-go by bus from Kanazawa or Takayama: the timetable from 1 Dec 2026, booking and fares, the 2027 light-up "
        "rules, the village's rules and what to see.")
KEYWORDS = ("Shirakawa-go, Shirakawago, Kanazawa to Shirakawa-go bus, Takayama to Shirakawa-go bus, Shirakawa-go light-up 2027, "
            "Shirakawa-go winter, Ogimachi, gassho-zukuri, Gokayama, Shirakawa-go day trip")
CARD_IMG = "shirakawa-go-card-680.webp"
CARD_TEXT = ("The buses from Kanazawa and Takayama from 1 December 2026, booking, the village&rsquo;s rules, what to see and the "
             "2027 winter light-up.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 1 December 2026; the URLs are in
#      docs/research/shirakawago-sources.md.
CHECKED = "Checked 1 December 2026."
SRC = {
    "nohi": "Nohi Bus: the Takayama - Shirakawa-go - Kanazawa/Toyama/Takaoka line (route page, the timetable and fare notices from 1 December 2026, highway bus rules)",
    "jbo": "Japan Bus Online (the online booking channel Nohi Bus links): the Takayama, Shirakawa-go and Kanazawa line",
    "vk": "Kanazawa City Tourism Association: getting to Kanazawa",
    "vill": "Shirakawa Village Office: visitor pages, FAQ, bus terminal, Responsible Tourism, the manners manga and road notices",
    "villbus": "Shirakawa Village Office: the observation deck shuttle bus timetable and fares (Japanese)",
    "sta": "Shirakawa-go Tourist Association: access, FAQ, facilities and stays",
    "lightup": "Shirakawa-go Tourist Association: the 41st Shirakawa-go Light-Up (2027) overview and booking updates",
    "nohilu": "Nohi Bus: Shirakawa-go Light-up 2027 bus tours",
    "minkaen": "Gasshozukuri Minkaen open-air museum: admission and winter opening (Japanese)",
    "whc": "Historic Villages of Shirakawa-go and Gokayama World Heritage Center",
    "kaetsuno": "Kaetsuno Bus: the World Heritage Bus (Japanese)",
    "gokayama": "Gokayama Tourist Information Center: access",
    "clinic": "Shirakawa Village Office: clinics and night and holiday care (Japanese)",
    "basics": "Japan National Tourism Organization (JNTO): the Japan Visitor Hotline and emergency numbers",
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
    ("How do I get from Kanazawa to Shirakawa-go?",
     "By highway bus from Kanazawa Station (West Exit), about 1 hour 15 to 25 minutes, 2,900 yen one way from 1 December 2026. On the timetable from "
     "1 December 2026 every Kanazawa run needs a reservation: book online on Japan Bus Online or by phone with the Hokurikutetsudou Reservation Center "
     "(076-234-0123, 9:00 to 18:00). Bookings open one month ahead."),
    ("Do I need to book the bus to Shirakawa-go?",
     "From Kanazawa, yes: every run on the timetable from 1 December 2026 is marked \"reservation required\". From Takayama, some runs need a "
     "reservation and some are non-reserved. Tickets are sold until 15 minutes before departure, and a seat may be given away if you are not at the stop "
     "by the departure time."),
    ("How long is the bus from Takayama to Shirakawa-go?",
     "About 50 minutes from the Takayama Nohi Bus Center (some non-reserved runs take about an hour), 2,900 yen one way. The new direct buses between "
     "Takayama and Kanazawa (9:10 from Takayama, 15:00 from Kanazawa) do not stop at Shirakawa-go."),
    ("Can I go to the Shirakawa-go light-up without a booking?",
     "No. The 2027 light-up (11, 17, 24 and 31 January, 17:30 to 19:30) is by advance reservation only: visitors without a reservation are not let in, "
     "and no tickets are sold on the day. From 15:30 a gate closes the village to anyone without a ticket, and there are no regular buses back after the "
     "light-up."),
    ("Is there an entrance fee for Shirakawa-go?",
     "No fee to walk around the village, says the Tourist Association; the houses and museums you go into charge admission, for example Wada House "
     "400 yen and the Gasshozukuri Minkaen open-air museum 800 yen for adults. Drivers pay to park at the village car parks."),
    ("Can I use a credit card in Shirakawa-go?",
     "Many shops don't take cards, says the village, so bring yen. The bus terminal has a currency exchange machine for 12 currencies. "
     "We could not confirm an ATM in the village that takes cards from abroad."),
    ("Can I fly a drone in Shirakawa-go?",
     "No. Drones are prohibited in the village, to protect the residents' privacy and the World Heritage houses. The village suggests the view from "
     "the observation deck instead."),
    ("Can I go into the gassho houses?",
     "Only the ones open to visitors, such as Wada House, Kanda House, Nagase House, the Myozenji Temple Museum and the open-air museum. The other "
     "houses are people's homes: the village asks you not to enter private premises or fields, open doors or look through windows."),
    ("How do I get to the Shirakawa-go viewpoint?",
     "The Ogimachi Castle Site observation deck (Shiroyama) is free. Walk up in about 15 to 20 minutes from behind Wada House, or take the shuttle bus "
     "from next to Wada House (300 yen one way, cash, last bus up 15:40). Its car park is closed, and the shuttle may not run in snow or poor visibility."),
    ("Is Shirakawa-go open at night?",
     "Not to day visitors. The village does not accept tourists at night, to protect residents' lives and privacy; only overnight guests at its inns "
     "can stay after dark. The car park is open 8:00 to 17:00."),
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
    "about": [{"@type": "Place", "name": "Shirakawa-go"}, {"@type": "Place", "name": "Ogimachi, Shirakawa Village, Gifu"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Shirakawa-go", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: buses, booking, the rules"),
    ("from-kanazawa", "The bus from Kanazawa"),
    ("from-takayama", "The bus from Takayama, Toyama and Takaoka"),
    ("delays", "Delays and the last buses back"),
    ("arriving", "Arriving: the bus terminal, bags, cash"),
    ("rules", "The village's rules for visitors"),
    ("see", "What to see"),
    ("winter", "Winter: snow and what to wear"),
    ("lightup", "The 2027 light-up"),
    ("stay", "Staying overnight"),
    ("gokayama", "Gokayama: Ainokura and Suganuma"),
    ("help", "Help and emergencies"),
    ("plan", "Plan the trip"),
    ("save-offline", "The Kanazawa Pocket Guide"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "from-kanazawa": "From Kanazawa", "from-takayama": "From Takayama", "delays": "Delays",
    "arriving": "Arriving", "rules": "Rules", "see": "What to see", "winter": "Winter", "lightup": "Light-up", "stay": "Stay",
    "gokayama": "Gokayama", "help": "Help", "plan": "Plan", "save-offline": "Pocket Guide", "sources": "Sources", "faq": "FAQ",
    "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Buses, booking, rules"),
    ("from-kanazawa", "&#128652;", "From Kanazawa", "About 1 h 15, book first"),
    ("from-takayama", "&#128652;", "From Takayama", "About 50 min"),
    ("delays", "&#9888;&#65039;", "Delays", "2 hours or more"),
    ("arriving", "&#128188;", "Arriving", "Lockers, cash, toilets"),
    ("rules", "&#128683;", "Rules", "No drones, no entering homes"),
    ("see", "&#127968;", "What to see", "Viewpoint, houses"),
    ("lightup", "&#10052;&#65039;", "Light-up 2027", "Booking only"),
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
<h2>Quick answer: Shirakawa-go by bus</h2>
<ul>
<li><strong>From Kanazawa:</strong> highway bus from Kanazawa Station, about <strong>1 h 15 to 1 h 25</strong>, <strong>2,900 yen</strong> one way. From 1 December 2026 <strong>every Kanazawa run needs a reservation</strong>; bookings open one month ahead.</li>
<li><strong>From Takayama:</strong> about <strong>50 minutes</strong>, 2,900 yen; some runs need a reservation, some don&rsquo;t.</li>
<li><strong>Delays</strong> of two hours or more can happen (snow, car-park queues, closed expressways). Last buses back leave Shirakawa-go at about 17:30.</li>
<li><strong>In the village:</strong> no fee to walk around, about 2 to 3 hours on foot; the houses and museums charge. <strong>Bring cash</strong>: many shops don&rsquo;t take cards.</li>
<li><strong>The rules:</strong> don&rsquo;t enter homes or fields, no drones, smoke only in the three smoking areas, take your rubbish with you, and no visits at night unless you stay over.</li>
<li><strong>Light-up 2027</strong> (11, 17, 24 and 31 January): <strong>advance reservation only</strong>, no tickets on the day, and no regular buses back afterwards.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From Nohi Bus, Shirakawa Village and the Shirakawa-go Tourist Association, checked 1 Dec 2026.</p>
</div>"""

INTRO_WHAT = """<p>Shirakawa-go is the old name for what is now Shirakawa Village, in the north-west of Gifu Prefecture; its gassho-style settlement is <strong>Ogimachi</strong>. In December 1995 it was registered as a UNESCO World Heritage Site, the &ldquo;Historic Villages of Shirakawa-go and Gokayama&rdquo;, with Ainokura and Suganuma in Toyama. Gassho means &ldquo;praying hands&rdquo;: the steep thatched roofs, angled at about 45 to 60 degrees, look like hands pressed together. Counts differ by source: Nohi Bus says the village has 114 thatched gassho houses; the World Heritage Center counts 59 in the protected district, 60 with Myozenji&rsquo;s main hall. Nearly 500 people live in and look after the village, and the residents agreed in 1971 to &ldquo;Do not sell&rdquo;, &ldquo;Do not rent&rdquo; and &ldquo;Do not destroy&rdquo;.</p>
""" + sources(["vill", "whc", "nohi", "sta"])

KANAZAWA = """<h2 id="from-kanazawa">The bus from Kanazawa</h2>
<p>Nohi Bus runs the Takayama &ndash; Shirakawa-go &ndash; Kanazawa line jointly with Hokuriku Railroad and others. It changed its times and fares on <strong>1 December 2026</strong>; the timetable below is the one in force from that day (it has no end date).</p>
<table class="ps-tt checklist-table">
<thead><tr><th>Leaves Kanazawa Station</th><th>Arrives Shirakawa-go</th></tr></thead>
<tbody>
<tr><td>8:10</td><td>9:25</td></tr>
<tr><td>8:40</td><td>10:05</td></tr>
<tr><td>9:10</td><td>10:35</td></tr>
<tr><td>9:40</td><td>11:05</td></tr>
<tr><td>11:10</td><td>12:25</td></tr>
<tr><td>13:00</td><td>14:25</td></tr>
<tr><td>13:20</td><td>14:35</td></tr>
<tr><td>14:00</td><td>15:25</td></tr>
<tr><td>16:00</td><td>17:15</td></tr>
</tbody></table>
<table class="ps-tt checklist-table">
<thead><tr><th>Leaves Shirakawa-go</th><th>Arrives Kanazawa Station</th></tr></thead>
<tbody>
<tr><td>8:50</td><td>10:05</td></tr>
<tr><td>10:25</td><td>11:50</td></tr>
<tr><td>10:55</td><td>12:20</td></tr>
<tr><td>11:25</td><td>12:50</td></tr>
<tr><td>12:20</td><td>13:35</td></tr>
<tr><td>13:50</td><td>15:05</td></tr>
<tr><td>15:10</td><td>16:35</td></tr>
<tr><td>15:55</td><td>17:20</td></tr>
<tr><td>17:30</td><td>18:45</td></tr>
</tbody></table>
<ul>
<li><strong>Every run above needs a reservation</strong> (marked R on Nohi Bus&rsquo;s timetable). Bookings open one month ahead.</li>
<li><strong>Not this one:</strong> the <strong>15:00 from Kanazawa</strong> is the new direct bus to Takayama (arrives 17:00) and does not stop at Shirakawa-go.</li>
<li><strong>Journey:</strong> about 1 h 15 to 1 h 25 on the timetable. The Tourist Association says &ldquo;about 1 hours 20 minutes&rdquo;, the Kanazawa City Tourism Association 1 hr 15 min.</li>
<li><strong>Fare from 1 December 2026:</strong> <strong>2,900 yen</strong> adult, one way (up 100 yen from 2,800). &ldquo;Child under 6 is no-charge. However, if child occupies a seat, a child fare will be charged.&rdquo; Nohi Bus also lists a bus and open-air museum set ticket (adult 6,400 yen, child 3,200 yen); ask the reservation centre which journeys it covers.</li>
</ul>
<h3>How to book</h3>
<ul>
<li><strong>Online:</strong> on &ldquo;Japan Bus Online&rdquo;, the booking site Nohi Bus links from its route page, for the reserved-seat services.</li>
<li><strong>By phone:</strong> the Hokurikutetsudou Reservation Center (Kanazawa Line), <a href="tel:+81762340123">076-234-0123</a>, 9:00 to 18:00; or the Nohi Bus Reservation Center, <a href="tel:+81577321688">0577-32-1688</a> (9:00 to 17:00 on Nohi Bus&rsquo;s page, 9:00 to 18:00 on Japan Bus Online&rsquo;s).</li>
<li><strong>With the Hokuriku Area Tourist Pass:</strong> Japan Bus Online says you cannot book through its site; call the Nohi Bus Reservation Center instead.</li>
<li><strong>Mobile tickets</strong> are for non-reserved buses only, so not for the Kanazawa runs.</li>
</ul>
<h3>Where it leaves</h3>
<ul>
<li>Nohi Bus&rsquo;s timetable names the stop &ldquo;Kanazawa Station West Exit&rdquo;. Japan Bus Online gives &ldquo;Kanazawa Sta. West Exit Bus Stop No.4&rdquo;; Nohi Bus&rsquo;s own pages give no stand number, so check the stop on your booking.</li>
<li>Which exit is which, the lockers and the tourist information centre are in our <a href="/blog/kanazawa-station-guide?src=__SRCQ__">Kanazawa Station guide</a>.</li>
<li>In Shirakawa-go the stop is &ldquo;Shirakawago (Ogimachi)&rdquo;, at the bus terminal.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["nohi", "jbo", "sta", "vk"], "Nohi Bus revised this timetable on 1 December 2026; check it again before you go.")

TAKAYAMA = """<h2 id="from-takayama">The bus from Takayama, Toyama and Takaoka</h2>
<p>The same line runs from the <strong>Takayama Nohi Bus Center</strong> (by JR Takayama Station; our <a href="/blog/takayama-station-guide?src=art_shirakawago">Takayama Station guide</a> has the station, the Bus Center, its lockers and the Hida trains from Nagoya). Nohi Bus: &ldquo;It takes about 50 minutes by bus from Takayama Nohi Bus Center to Shirakawago.&rdquo; Some runs need a reservation, others are non-reserved (first come, first served). From 1 December 2026:</p>
<ul>
<li><strong>Takayama to Shirakawa-go, reservation needed:</strong> 7:20, 7:50, 8:10, 9:35, 9:50, 11:20, 12:10, 12:50, 13:10, 13:20, 14:30, 16:20, 16:30.</li>
<li><strong>Takayama to Shirakawa-go, non-reserved:</strong> 8:50, 10:50, 11:50, 13:50, 14:50, 17:50, and 19:00 on weekdays only. Some of these take about an hour.</li>
<li><strong>Shirakawa-go to Takayama, reservation needed:</strong> 9:35, 10:05, 10:30, 11:10, 11:40, 12:35, 13:30, 14:00, 14:45, 15:45, 16:35, 17:25.</li>
<li><strong>Shirakawa-go to Takayama, non-reserved:</strong> 6:43, 10:55, 13:15, 15:15, 16:15, 17:30 (the last, arriving 18:35). The non-reserved runs also stop at Hatogaya and Iijima, except on weekends, holidays, 13 to 15 August and 29 December to 3 January.</li>
<li><strong>Fare:</strong> 2,900 yen adult, one way. Takayama to Kanazawa through Shirakawa-go is 4,400 yen and takes 2 h 5 to 2 h 20.</li>
<li><strong>The new direct buses skip Shirakawa-go:</strong> from 1 December 2026 the <strong>9:10 from Takayama</strong> runs straight to Kanazawa (arrives 11:10) and the 15:00 from Kanazawa straight to Takayama. Don&rsquo;t board them for Shirakawa-go.</li>
<li><strong>Holidays:</strong> 13 to 15 August and 29 December to 3 January run on the weekend and holiday timetable.</li>
</ul>
<h3>From Toyama and Takaoka</h3>
<ul>
<li><strong>Toyama Station</strong> to Shirakawa-go (all reservation only): 9:00, 10:10 and 12:00, about 1 h 20. Back: 9:10, 14:10 and 15:30. Fare 2,400 yen. Bookings: Toyama Chihou Highway Bus Reservation Center, <a href="tel:+81764334890">076-433-4890</a>, 8:30 to 19:00.</li>
<li><strong>Takaoka Station</strong> to Shirakawa-go (all reservation only; Shin-Takaoka about 15 minutes later): 8:15, 9:20, 12:05, 13:50 and 14:45, about 1 h 40 to 1 h 45. Back: 8:20, 10:35, 13:10, 14:20 and 17:20. Fare 2,200 yen. Bookings: Kaetsuno Highway Bus Center, <a href="tel:+81766224890">0766-22-4890</a>, or the Kitokito Liner Reservation Center, <a href="tel:+81766217777">0766-21-7777</a>.</li>
</ul>
""" + sources(["nohi", "jbo"])

DELAYS = """<h2 id="delays">Delays and the last buses back</h2>
<div class="ps-warn"><strong class="h">Leave room for a late bus</strong>
<p>Nohi Bus: &ldquo;Buses may be significantly delayed. Delays of two hours or more can occur due to traffic from waiting for private car parking at Shirakawa-go, heavy snowfall, or expressway closures.&rdquo; And: &ldquo;fare refunds will not be provided in the event of delays&rdquo;. Don&rsquo;t plan a tight connection to a train or flight.</p></div>
<ul>
<li><strong>Last buses from Shirakawa-go</strong> (from 1 December 2026): to Kanazawa 17:30, to Takayama 17:30, to Takaoka 17:20, to Toyama 15:30.</li>
<li><strong>Be on time:</strong> &ldquo;if you do not arrive at the boarding point by the departure time, your seat may be given to another passenger.&rdquo; Tickets are sold until 15 minutes before departure.</li>
<li><strong>Changes and cancellations:</strong> at the counter where you bought the ticket, before the departure time; &ldquo;procedures cannot be handled over the phone&rdquo;.</li>
<li><strong>Luggage:</strong> &ldquo;Due to limited space, we may be unable to accommodate large items.&rdquo; Mobile batteries go in the cabin with you, not in the trunk.</li>
</ul>
""" + sources(["nohi"])

ARRIVING = """<h2 id="arriving">Arriving: the bus terminal, bags, information and cash</h2>
<ul>
<li><strong>Shirakawa-go Bus Terminal</strong> is on the north side of the village, at 1086 Ogimachi; the village is about a minute&rsquo;s walk away. It has traffic information, a village map, a waiting area, bus ticket sales and reservations, coin lockers and multi-purpose toilets with a breast-feeding room. The village gives its hours as 8:30 to 17:30 and notes the page may be out of date.</li>
<li><strong>Coin lockers</strong> at the terminal, 8:00 to 17:00 (Tourist Association): small and medium 500 yen, large 1,000 yen each time. There is also a luggage storage service just next to the terminal, until 17:00. The village&rsquo;s tip: &ldquo;Backpacks work better than suitcases!&rdquo;</li>
<li><strong>Tourist information:</strong> the Shirakawa-go Tourist Association, at the same address as the terminal, <a href="tel:+81576961013">05769-6-1013</a>, 9:00 to 17:00. A second centre, Deainoyakata, is next to the Seseragi Park car park (9:00 to 17:00 on an older village page).</li>
<li><strong>Cash:</strong> &ldquo;You can&rsquo;t use credit cards at many shops in Shirakawa-go,&rdquo; says the village. The bus terminal has an automatic currency exchange machine for 12 currencies, including the US dollar, euro, pound, Australian dollar, yuan, won and Singapore dollar.</li>
<li><strong>ATM:</strong> not confirmed. The village names the JA Hida Shirakawa branch and the Hatogaya and Miboro post offices, but no official page we read says there is an ATM in Ogimachi itself or which machines take cards from abroad. Bring enough yen, and ask at the tourist information office if you run short.</li>
<li><strong>Toilets:</strong> &ldquo;Please only use the designated public toilets.&rdquo;</li>
<li><strong>Wi-Fi:</strong> &ldquo;SHIRAKAWA-Go Free Wi-Fi&rdquo; at the bus terminal, Deainoyakata, Wada House and by the open-air museum and Myozenji.</li>
<li><strong>Getting around:</strong> &ldquo;Roughly, it take about 2-3 hours to walk around the village&rdquo;; there is no sightseeing bus, and everything is within walking distance. Free wheelchairs: two at the bus terminal, four at the Seseragi car park information centre.</li>
</ul>
""" + sources(["vill", "sta"])

RULES = """<h2 id="rules">The village&rsquo;s rules for visitors</h2>
<p>People live in these houses. The village&rsquo;s five &ldquo;etiquette pro tips&rdquo;, in its own words:</p>
<ol style="padding-left:1.6rem;">
<li><strong>Parking:</strong> &ldquo;There is no parking lot in the Gassho-style Village ... Tourist vehicles are kindly requested not to enter the UNESCO World Heritage area.&rdquo; Drivers park at Seseragi Parking across the Shogawa river and walk over the Deai Bridge, a footbridge.</li>
<li><strong>Fire:</strong> &ldquo;all travelers are asked to refrain from smoking, littering cigarettes butts and also using fireworks. If you must smoke (paper or electronic cigarettes), you are requested to use only them in the designated smoking areas. There are three smoking areas in the village.&rdquo;</li>
<li><strong>Rubbish:</strong> &ldquo;There are no rubbish bins in the village ... everything you bring into the village, please take it away with you.&rdquo; Rubbish from village shops can go back to the shops.</li>
<li><strong>Night:</strong> &ldquo;We are not open to tourists at night in order to protect the residents&rsquo; lives and privacy.&rdquo; The car park is open 8:00 to 17:00 (last entry 16:30); only overnight guests stay after dark.</li>
<li><strong>Drones:</strong> &ldquo;drones are prohibited in the village in order to protect the privacy of the residents and the Gassho-style houses as a UNESCO World Heritage Site.&rdquo;</li>
</ol>
<ul>
<li><strong>Private homes and fields:</strong> &ldquo;Please do not enter private premises or fields, open doors, or peek through windows without express permission.&rdquo; Don&rsquo;t pick the flowers, vegetables or crops: the residents grow them.</li>
<li><strong>Also not allowed:</strong> camping in the World Heritage village, fireworks and bonfires, and smoking while walking.</li>
<li><strong>The roads are not pedestrian zones:</strong> &ldquo;Vehicles use them in daily life&rdquo;, and children walk to and from school on them. The village&rsquo;s manners comics also cover photos for social media (don&rsquo;t go onto private property for them), selfie sticks, children on their way to school, and funerals.</li>
<li><strong>No fee to walk around:</strong> &ldquo;To walk around the village is no admission fee.&rdquo; The houses and museums you go into charge admission (below). The car parks charge drivers (2,000 yen for a car since 1 October 2025), and part of the fee goes to the World Heritage site&rsquo;s preservation.</li>
</ul>
""" + sources(["vill", "sta"], "The village says where the three smoking areas are on its own maps; we could not read one, so we don&rsquo;t say where they are.")

SEE = """<h2 id="see">What to see</h2>
<h3>The viewpoint: Ogimachi Castle Site (Shiroyama)</h3>
<ul>
<li><strong>Free.</strong> The classic view over the thatched roofs. Walk up in about 15 to 20 minutes on the trail behind Wada House, or take the gentler path that starts east of Wada House.</li>
<li><strong>No car park:</strong> it has been closed since 28 December 2023; &ldquo;Access to the Ogimachi Castle Site Observatory is limited to shuttle buses or on foot.&rdquo;</li>
<li><strong>The shuttle bus</strong> leaves from next to Wada House. Up: every 20 minutes from 9:00 to 11:40 and 14:00 to 15:40, plus 13:20 and 13:40 (none in the 12:00 hour); <strong>last bus up 15:40</strong>. Down: from 9:10 to 16:10. <strong>300 yen</strong> one way, cash on board (child 150 yen). It may run late or not at all in snow, ice or poor visibility.</li>
<li>The figures are the village&rsquo;s (updated October 2024). The Tourist Association&rsquo;s FAQ still gives an older 200 yen and 10:00 to 14:40.</li>
<li><strong>A second viewpoint,</strong> the Tenshukaku Observatory, is free but on private property: &ldquo;Please use it with consideration.&rdquo;</li>
</ul>
<h3>Houses and museums you can go into</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Place</th><th>Hours</th><th>Adult / child</th><th>Closed</th></tr></thead>
<tbody>
<tr><td><strong>Wada House</strong>: the largest gassho house, a National Important Cultural Property; two floors open, English on the second</td><td>9:00 to 17:00</td><td>400 / 200 yen (250 on the village&rsquo;s page), cash</td><td>Irregular days</td></tr>
<tr><td><strong>Kanda House</strong>: &ldquo;took about 10 years to complete&rdquo;</td><td>9:00 to 16:00 (17:00 on an older village page)</td><td>400 / 200 yen</td><td>Wednesdays (open if a holiday)</td></tr>
<tr><td><strong>Nagase House</strong>: five floors, built in 1890; a film of the 2001 re-thatching by about 500 volunteers</td><td>9:00 to 17:00</td><td>300 / 150 yen, cash</td><td>Irregular days</td></tr>
<tr><td><strong>Myozenji Temple Museum</strong>: temple buildings in gassho style, the gate from 1801; &ldquo;The fireplace here is always lit&rdquo;</td><td>December to March 9:00 to 16:00; April to November 8:30 to 17:00</td><td>300 / 100 yen, cash or WAON</td><td>Irregular days</td></tr>
<tr><td><strong>Gasshozukuri Minkaen</strong> open-air museum: 25 or 26 gassho buildings (sources differ), nine of them prefectural Important Cultural Properties; by the Seseragi car park, about 15 minutes on foot from the bus terminal</td><td>1 Dec 2026 to 28 Feb 2027: 9:00 to 16:00, last entry 15:40</td><td>800 / 400 yen (school pupils; under school age free)</td><td>Thursdays in winter (the day before if Thursday is a holiday); open every day 25 Dec to 6 Jan</td></tr>
</tbody></table></div>
<ul>
<li><strong>Minkaen prices:</strong> the museum&rsquo;s own site gives 800 yen from 1 October 2025; some Tourist Association and village pages still say 600. It may close fully or partly in heavy snow.</li>
<li><strong>Walking times</strong> from the bus terminal to Wada, Kanda and Nagase houses are a few minutes each (Nohi Bus says 1, 5 and 6 minutes, the Tourist Association 3, 7 and 8).</li>
<li><strong>Also nearby:</strong> the Shirakawa-go no Yu hot spring, about a minute from the bus terminal (adult 900 yen, child 500); and Kanmachi, &ldquo;one of the representative sceneries of Shirakawago&rdquo;, about 20 minutes on foot from the terminal.</li>
<li><strong>Silkworms:</strong> Wada House plans to breed them in July and August, as the attics once did.</li>
</ul>
""" + sources(["vill", "villbus", "sta", "minkaen", "nohi"])

WINTER = """<h2 id="winter">Winter: snow, what to wear, roads</h2>
<ul>
<li><strong>Snow:</strong> &ldquo;In recent years, the first snowfall is around early December ... snow will continue to accumulate from late December to late February.&rdquo; In February it can reach 170 cm or more; the village speaks of 2 to 3 m over the area in a winter.</li>
<li><strong>Cold:</strong> temperatures &ldquo;may fall below freezing, even during the day&rdquo;.</li>
<li><strong>What to wear</strong> (the village): &ldquo;please dress warmly, waterproofed coats are recommended, as are long boots or warm shoes with grippy soles&rdquo;. No heels. Wear rainwear or a poncho rather than carry an umbrella when it is snowing.</li>
<li><strong>Stay on cleared paths:</strong> &ldquo;there is a danger of fresh snow obscuring holes, ponds, or irrigation ditches.&rdquo;</li>
<li><strong>Inside:</strong> brush the snow off before you go into shops or inns.</li>
<li><strong>Driving:</strong> from December to March &ldquo;all drivers must equip their vehicles with snow tires&rdquo;, and roads may close for snow clearing. Route 360 over the Amo Pass, Prefectural Road 451 and the Hakusan Shirakawa-go White Road are closed for the winter; the buses use the expressway.</li>
</ul>
""" + sources(["sta", "vill"])

LIGHTUP = """<h2 id="lightup">The 2027 light-up: booking only</h2>
<p>On four January evenings the houses are lit up after dark: <strong>11 January 2027</strong> (a public holiday), <strong>17, 24 and 31 January 2027</strong>, 17:30 to 19:30. It may be cancelled if a severe cold wave is expected to disrupt transport.</p>
<div class="ps-warn"><strong class="h">No booking, no entry</strong>
<p>&ldquo;This event is strictly by advance reservation only ... Visitors who arrive on the day without an advance reservation will NOT be permitted to participate ... Admission tickets will NOT be sold on the day of the event.&rdquo;</p>
<p>&ldquo;From 15:30 onward, an entrance gate will be set up, and visitors without an admission ticket will not be permitted to enter Shirakawa-go. In particular, visitors arriving by regular bus after sightseeing during the daytime must take a bus that arrives in Shirakawa-go by 15:20.&rdquo;</p></div>
<ul>
<li><strong>No buses back:</strong> &ldquo;The final regular bus services departing from Shirakawa-go operate between approximately 16:00 and 17:00, before the Light-Up Event begins. There are no regular bus services available for returning after viewing the Light-Up Event.&rdquo; Hakusan Taxi does not run that day.</li>
<li><strong>Arriving by 15:20:</strong> on the timetable from 1 December 2026 that means, for example, the 13:20 from Kanazawa (arrives 14:35) or the 14:30 from Takayama (arrives 15:20). The 14:00 from Kanazawa arrives at 15:25. This is our reading of the timetable, not the organisers&rsquo;.</li>
<li><strong>The five ways in:</strong> (1) a night in the village on the day, by lottery (applications closed on 31 October 2026); (2) a reserved parking space for your own car; (3) by taxi; (4) a bus tour run by one of the bus companies; (5) a travel agency&rsquo;s bus tour (no observation deck ticket).</li>
<li><strong>Status on 1 December 2026:</strong> the extra accommodation was sold out, and the second round of parking was &ldquo;SOLD OUT ... no further parking reservations will be offered&rdquo;. Nohi Bus sold its own light-up tours online from 13 October to 2 November 2026, with no waiting list. Travel agencies&rsquo; light-up tours are listed on the Tourist Association&rsquo;s site from 13:00 on 2 December 2026.</li>
<li><strong>The observation deck</strong> at night needs an &ldquo;Observation Deck Ticket&rdquo;, which &ldquo;will not be sold separately&rdquo;. Tripods are banned there. That day private cars may not go up, and the walking route is open until 15:45 and closes at 16:10; the shuttle keeps its normal daytime timetable.</li>
<li><strong>Bring:</strong> warm clothes (about &minus;10&deg;C to 0&deg;C at night) and a flashlight. Drones are prohibited.</li>
<li><strong>Questions:</strong> the Shirakawa-go Light-Up Event Committee at the Tourist Association, <a href="tel:+81576961013">05769-6-1013</a>, 9:00 to 17:00.</li>
</ul>
""" + sources(["lightup", "nohilu", "nohi"])

STAY = """<h2 id="stay">Staying overnight</h2>
<ul>
<li><strong>Only guests stay after dark.</strong> &ldquo;only overnight guests with village accommodations are able to enjoy the wonderful starry sky and dreamy early morning scenery.&rdquo;</li>
<li><strong>What there is:</strong> &ldquo;over 40 inns and guesthouses built in the gassho style or with traditional Japanese architecture ... all require reservations.&rdquo; Some &ldquo;may not be able to respond to reservation requests in languages other than Japanese&rdquo;. Rooms come with or without meals.</li>
<li><strong>Booking:</strong> the Tourist Association&rsquo;s website (its &ldquo;Stay&rdquo; pages, with an availability calendar) takes online bookings about three months ahead. The village keeps a short list of inns that can take bookings in English by phone or fax.</li>
<li><strong>At night:</strong> &ldquo;Please bring a flashlight when you go for a stroll at night ... The inns can loan you one.&rdquo; And once you have checked out, the room is someone else&rsquo;s.</li>
<li><strong>By car:</strong> use your inn&rsquo;s parking.</li>
<li><strong>Not on the official pages we read:</strong> check-in times, house rules and prices. Ask the inn.</li>
</ul>
""" + sources(["sta", "vill"])

GOKAYAMA = """<h2 id="gokayama">Gokayama: Ainokura and Suganuma</h2>
<p>The other two villages of the same World Heritage site are in Nanto City, Toyama: <strong>Ainokura</strong>, with 20 gassho houses, and <strong>Suganuma</strong>, with nine, between Shirakawa-go and Ainokura.</p>
<ul>
<li><strong>Not on the Kanazawa bus this winter:</strong> some Nohi buses stop at &ldquo;Gokayama Suganuma&rdquo;, but only from April to November, so not from 1 December 2026 to 31 March 2027.</li>
<li><strong>The World Heritage Bus</strong> (Kaetsuno Bus) links Takaoka and Johana with Gokayama (Ainokura-guchi, Suganuma) and Shirakawa-go. Most seats need no reservation; 16 per bus can be booked from a month ahead to the day before. Some runs are suspended for now. A two-day Gokayama and Shirakawa-go ticket (adult 4,000 yen) is sold at the Shirakawa-go Bus Terminal among other places. Its timetable is published as an image we could not read: check it at the bus terminal or with Kaetsuno Bus.</li>
<li><strong>Taxi:</strong> Gokayama has one taxi company with two cars and a jumbo taxi; book by phone, in Japanese: Gokayama Taxi, <a href="tel:+81763662046">0763-66-2046</a>.</li>
<li>The visitor rules for Ainokura and Suganuma were not on the pages we read; follow the same courtesy as in Shirakawa-go.</li>
</ul>
""" + sources(["whc", "nohi", "kaetsuno", "gokayama", "vk"])

HELP = """<h2 id="help">Help and emergencies</h2>
<ul>
<li><strong>Emergency:</strong> <a href="tel:119">119</a> for an ambulance or fire, <a href="tel:110">110</a> for the police. The <strong>Japan Visitor Hotline</strong>, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours in English, Chinese and Korean.</li>
<li><strong>Clinics in the village</strong> (weekdays only, 9:00 to 12:00 and 14:00 to 17:00): Shirakawa Clinic in Hatogaya, <a href="tel:+81576961019">05769-6-1019</a>, Monday, Wednesday and Friday; Hirase Clinic, <a href="tel:+81576952019">05769-5-2019</a>, Tuesday and Thursday.</li>
<li><strong>Nights and holidays:</strong> the village lists hospitals outside it, and asks you to phone before you go, for example Takayama Red Cross Hospital, <a href="tel:+81577321111">0577-32-1111</a>, and Nanto Municipal Hospital, <a href="tel:+81763530001">0763-53-0001</a>.</li>
<li><strong>Tourist information:</strong> the Tourist Association at the bus terminal, <a href="tel:+81576961013">05769-6-1013</a>, 9:00 to 17:00. Its guided village walks are available in English, French and Chinese. Shirakawa village office: <a href="tel:+81576961311">05769-6-1311</a>.</li>
<li><strong>Languages:</strong> the village&rsquo;s visitor pages are in Japanese, English, Chinese and French.</li>
</ul>
""" + sources(["basics", "clinic", "sta", "vill"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Most visitors come from Kanazawa. Our <a href="/blog/kanazawa-station-guide?src=__SRCQ__">Kanazawa Station guide</a> has the West Exit, the lockers, cash and the trains from Tokyo, Kyoto and Osaka; the <a href="/kanazawa-pocket?src=__SRCQ__">Kanazawa Station Pocket Guide</a> has the same on your phone, offline, with the Shirakawa-go bus. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures.</p>
""".replace("__SRCQ__", SRCQ)

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Kanazawa Station Pocket Guide: no app, works offline</h3>
<p>Your day starts and ends at Kanazawa Station: the exits, lockers, cash, the Shirakawa-go bus and its booking number, and the trains on, on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/kanazawa-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Kanazawa Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 1 December 2026 against Nohi Bus, Japan Bus Online, Shirakawa Village Office, the Shirakawa-go Tourist Association, the Gasshozukuri Minkaen open-air museum, the Shirakawa-go and Gokayama World Heritage Center, Kaetsuno Bus, the Gokayama Tourist Information Center, the Kanazawa City Tourism Association and JNTO. Where the official sources differ (the shuttle bus fare and hours, the open-air museum&rsquo;s price, house opening times, walking times) we give both or say &ldquo;about&rdquo;. Where an official page did not tell us something (an ATM in the village, the three smoking areas, the World Heritage Bus timetable, inn check-in times and prices) we say so instead of guessing. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>1 Dec 2026:</strong> first version: the buses from Kanazawa, Takayama, Toyama and Takaoka on the timetable from 1 December 2026, arriving, the village&rsquo;s rules, what to see, winter, the 2027 light-up, staying overnight, Gokayama and help.</li>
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
    + _card("Kanazawa Station Guide 2026", "Which exit, lockers and bags, the Loop Bus, Kenrokuen and Higashi Chaya, and the trains from Tokyo and Kyoto.", "/blog/kanazawa-station-guide", "Station Guide")
    + _card("Japan Travel &amp; Packing Guide 2026", "What to pack, entry rules, money, transport and etiquette for a first trip.", "/blog/japan-travel-packing-guide", "Destination Guide")
    + _card("Japan 7-Day Itinerary on a Budget", "Tokyo and Kyoto in a week, day by day, with what it costs.", "/blog/japan-7-day-itinerary-budget", "Itinerary")
    + '    </div>\n</div>')


# ---- tours box: a search for Shirakawa-go (partner D7IXONS, its own cmp so clicks can be told apart), copied from w101.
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

GYG_Q = "shirakawa-go"
GYG_CMP = "ps-shirakawa-go-gyg"
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-shirakawa-go").replace("__HEAD__", "Day trips and tours to Shirakawa-go")
           .replace("__BLURB__", "Day trips and tours that include Shirakawa-go, as listed by our partner. Check what is included, the meeting point and the return time before you book.")
           .replace("__MORE__", "See more day trips and tours to Shirakawa-go")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", "Shirakawa-go").replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w101's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-shirakawa-go-picks"
GYG_PICKS = [("Shirakawa-go day trips from Kanazawa", "shirakawa-go day trip from kanazawa"),
             ("Shirakawa-go and Takayama tours", "shirakawa-go takayama tour")]
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">Popular on this trip</strong> (partner link): %s</p>') % (
    GYG_PICKS_PID, " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-shirakawa-go-%d" % (quote(q), GYG_PARTNER, n)), lab)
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
    '<p>Shirakawa-go&rsquo;s thatched farmhouses sit in a mountain valley about an hour and a quarter by bus from Kanazawa and under an hour from Takayama. '
    'The buses changed on 1 December 2026, and every run from Kanazawa now needs a booking. This guide puts the official answers in one place, from the timetable, '
    'booking and fares to the village&rsquo;s rules, what to see, winter and the 2027 light-up, with a clear note where we could not confirm something.</p>',
    INTRO_WHAT,
    toc_html,
    QUICK,
    KANAZAWA,
    TAKAYAMA,
    DELAYS,
    ARRIVING,
    RULES,
    SEE,
    GYG_BOX,
    GYG_PICKS_ROW,
    WINTER,
    LIGHTUP,
    STAY,
    GOKAYAMA,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Coming from Tokyo, Kyoto or Osaka?</strong> Our <a href="/blog/kanazawa-station-guide">Kanazawa Station guide</a> has the trains to Kanazawa '
    'and what to see there before or after Shirakawa-go. Coming through Nagoya on the Hida instead? See our <a href="/blog/takayama-station-guide">Takayama Station guide</a>.\n</div>',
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
           'read on 1 December 2026. Timetables, fares, opening hours and the light-up arrangements change, so check them for your date.</p>\n'
           + '<details class="ps-srcbox"><summary>Show all %d official sources</summary>\n<ul class="ps-sources">\n' % len(_src_keys)
           + "".join("<li>%s</li>\n" % esc(SRC[k]) for k in _src_keys) + "</ul></details>")
_faq = BODY.index('<h2 id="faq">')
BODY = BODY[:_faq] + SOURCES + "\n\n" + BODY[_faq:]

# hero button: a quiet way to the Kanazawa Pocket Guide from the top of the article (as w101 does for Hakata)
HERO_CTA = ('        <div style="margin:48px 0 0;text-align:center;">'
            '<a href="#save-offline" onclick="try{window.gtag&&gtag(\'event\',\'pocket_prompt\',{event_category:\'engagement\',action:\'open_hero\',page_path:location.pathname});}catch(e){}" '
            'style="display:inline-flex;align-items:center;gap:12px;background:#00C9A7;color:#0f0f23;text-align:left;padding:12px 14px 12px 20px;width:340px;max-width:100%;box-sizing:border-box;border-radius:12px;text-decoration:none;min-height:44px;box-shadow:0 6px 18px rgba(0,0,0,.28);line-height:1.2;">'
            '<span style="flex:1;min-width:0;text-align:left;">'
            '<span style="display:block;font-weight:700;font-size:0.8rem;opacity:0.8;">Save to your phone</span>'
            '<span style="display:block;font-weight:800;font-size:1.05rem;margin-top:2px;">Kanazawa Station Pocket Guide</span>'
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
    GYG_HEAD,
    GYG_CSS,
    ld(ld_faq),
    "</head>",
    "<body>",
    "\n".join(t[NAV0:NAV1 + 1]),
    "",
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, 1 Dec 2026)
    __import__("hero_scene").scene("gassho-snow"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Destination Guide • Japan · Published 1 Dec 2026 · __READ__ min read</div>',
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
for _bad in ("Golden Gai", "Omoide", "Shinjuku", "Kabukicho", "Nagasaki", "Hakata", "hakata-pocket", "shinjuku-pocket", "yakitori"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover text from another guide in the Shirakawa-go article: %r" % _bad)
# D47: no partner names in our own words (the partner links' own URLs are allowed)
_words = re.sub(r'(href|src)="[^"]*"', "", _vis)
for _p in ("GetYourGuide", "Airalo", "Klook", "Arigato"):
    if _p.lower() in re.sub(r"<[^>]+>", " ", _words).lower():
        die("partner name in our own words: " + _p)
if re.search(r"__[A-Z][A-Z_]+__", page):
    die("placeholder left in the page: %r" % re.search(r"__[A-Z][A-Z_]+__", page).group(0))
# no outbound links except partner links (D59): every <a href="http..."> in the body must be a partner link
for _h in re.findall(r'<a [^>]*href="(https?://[^"]+)"', BODY):
    if not re.match(r"https?://(www\.)?(packsmartapp\.com|getyourguide\.com|[a-z.]*airalo[a-z.]*|[a-z.]*tpx\.li|[a-z.]*tpo\.lu|wa\.me|api\.whatsapp\.com|twitter\.com|x\.com|www\.facebook\.com|facebook\.com|www\.linkedin\.com|pinterest\.com|www\.pinterest\.com)", html.unescape(_h)):
        die("outbound link that is not a partner link: " + _h[:120])
# every partner link on the page sends the referrer and is labelled sponsored (w72 checks this too)
for _a in re.findall(r'<a [^>]*href="https?://(?:www\.)?(?:japan-bullettrain\.com|getyourguide\.com|[a-z.]*airalo|airalo\.tpx\.li|[a-z.]*tpx\.li|[a-z.]*tpo\.lu)[^"]*"[^>]*>', page):
    _rel = re.search(r'rel="([^"]*)"', _a)
    if not _rel or not {"nofollow", "noopener", "sponsored"} <= set(_rel.group(1).split()) or "noreferrer" in _rel.group(1):
        die("partner link without rel=\"nofollow noopener sponsored\": %s" % _a[:160])
for _pid in ("gyg-shirakawa-go", "gyg-shirakawa-go-picks", "airalo-shirakawa-go"):
    if page.count('data-ps-placement="%s"' % _pid) != 1:
        die("placement %s not on the page exactly once" % _pid)
PUB = os.path.join(ROOT, "public")
for _p in ("kanazawa-pocket.html", "blog/kanazawa-station-guide.html", "blog/japan-travel-packing-guide.html", "blog/japan-7-day-itinerary-budget.html", "japan-budget.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)


# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/cost-of-living-japan" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the cost of living card (anchor for the new card) was not found: run w108 first")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Shirakawa-go: title card with a thatched gassho roof under snow" width="680" height="340" loading="lazy">\n'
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
    """A plain dark title card in the style of the other route cards: the name and a thatched A-frame roof under snow."""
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
    rnd = random.Random(7)
    W, H, S = 680, 340, 2
    im = Image.new("RGB", (W * S, H * S))
    px = im.load()
    c0, c1 = (15, 15, 35), (30, 64, 175)
    for y in range(H * S):
        for x in range(W * S):
            t_ = min(1.0, max(0.0, (x / (W * S)) * 0.55 + (y / (H * S)) * 0.45))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t_) for i in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    big = ImageFont.truetype(fb, 46 * S)
    small = ImageFont.truetype(fr, 21 * S)
    d.text((44 * S, 92 * S), "Shirakawa-go", font=big, fill=(255, 255, 255))
    d.text((44 * S, 150 * S), "by bus, 2026/27", font=ImageFont.truetype(fb, 30 * S), fill=(255, 255, 255))
    d.text((46 * S, 218 * S), "From Kanazawa and Takayama", font=small, fill=(201, 209, 240))
    def P(pts, c):
        d.polygon([(x * S, y * S) for x, y in pts], fill=c)
    P(((380, 300), (470, 250), (560, 236), (680, 256), (680, 300)), (58, 65, 118))          # hills behind
    # a gassho house: a steep thatched A-frame almost to the ground, snow on the roof, a lit window under the eaves
    P(((452, 284), (556, 92), (660, 284)), (120, 86, 52))                                    # thatch
    P(((474, 244), (556, 92), (638, 244), (622, 244), (556, 120), (490, 244)), (244, 246, 252))   # snow on the slopes
    P(((556, 92), (540, 122), (572, 122)), (244, 246, 252))                                  # snow at the ridge
    d.rectangle((486 * S, 260 * S, 626 * S, 290 * S), fill=(74, 52, 36))                     # wall band under the eaves
    for x in (504, 548, 592):
        d.rectangle((x * S, 266 * S, (x + 20) * S, 282 * S), fill=(255, 209, 102))           # lit windows
    P(((440, 290), (672, 290), (680, 300), (430, 300)), (244, 246, 252))                    # snow on the ground
    d.rectangle((0, 300 * S, W * S, H * S), fill=(232, 236, 248))
    for _ in range(90):                                                                      # falling snow
        x, y = rnd.randint(420, 676), rnd.randint(20, 296)
        r = rnd.choice((1.2, 1.6, 2.0))
        d.ellipse((int((x - r) * S), int((y - r) * S), int((x + r) * S), int((y + r) * S)), fill=(255, 255, 255, rnd.randint(120, 230)))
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
