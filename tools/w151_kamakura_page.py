#!/usr/bin/env python3
"""
w151: new page /blog/kamakura-day-trip (5 Dec 2026, owner's go-ahead: "yes, start with Kamakura", the next place after
Matsumoto). Kamakura as a day trip from Tokyo: the JR Yokosuka Line from Tokyo Station and the Shonan-Shinjuku Line from
Shinjuku and Shibuya (JR East's December 2026 weekday times, there and back, and the last trains), the Odakyu way with
the Enoshima-Kamakura Freepass, Kamakura Station (the IC-card-only transfer gate to the Enoden since 14 July 2026, the
tourist information centre, luggage), the Enoden with its official fares (D64), our own example of a day (labelled), the
Great Buddha (Kotoku-in), Hasedera, Tsurugaoka Hachimangu (only in the tourism association's and JNTO's words: the
shrine's own site did not load), Kita-Kamakura's Zen temples, Hokokuji's bamboo grove, the coast (the Kamakurakokomae
crossing, Enoshima), the city's manners rules (eating while walking is not banned), winter and New Year, and help. An
article without its own Pocket Guide: it points to the Tokyo Station, Shinjuku and Shibuya Pocket Guides. Built from the
Matsumoto generator (w150): same template, helpers, TOC tiles, FAQ, related posts and the one Sources list. Official
sources are NAMED, never linked (D59).

Run from the repo root:  python3 tools/w151_kamakura_page.py   (right after w150 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (the hub card after the Tokyo Station card), w75 (Packy,
topic "japan", starters "kamakura"), w76, w77, w79, w87, w92, w137, w97 and w72 (see CLAUDE.md). A card on /blog and a
sitemap entry (this script). Links in, written here (marker ps-kamakura-link, idempotent): a line in the Tokyo Station
guide's "Leaving Tokyo" list after Tokyo Disney Resort, a sentence after the Matsumoto sentence in the Shinjuku Station
guide's day trips and a sentence before "Plan the trip" in the Hakone article.

Facts: ONLY from docs/research/kamakura-sources.md (read 5 Dec 2026: the Kamakura City Tourism Association's Japanese and
English sites, Kamakura City, Kotoku-in, Hasedera, Kenchoji, Engakuji, Hokokuji, the Enoshima Electric Railway, JR East's
Kamakura timetables and train pages, Odakyu's Enoshima-Kamakura Freepass page, the Fujisawa City Tourism Association,
the JAPAN RAIL PASS official site and JNTO), plus 110, 119 and the Japan Visitor Hotline from japan-basics-sources.md. The
note's "Gaps" section is obeyed: nothing from Tsurugaoka Hachimangu's own site (no hours: the "Royal gate" times are not
used), no Dankazura, no names of the streets closed at New Year, no extra New Year trains, no weekend JR times, no JR or
Odakyu fares, no Ofuna change times, no Enoden entry limits, nothing on whether the Kamakurakokomae guards are still
there, no hydrangea ticket details, no Benten-kutsu hours, no Enoshima Aquarium hours, no lodging tax. Body copy carries
no prices except the Enoden's official fares in the getting-there table (D64, with the operator and checked date);
temples, passes and luggage are "a fee". Eating while walking is never "banned" or "fined" (the city's ordinance says it
bans nothing). Partner names never appear in our own words (D47).

Partner blocks (no Klook, no Booking.com, no luggage storage, no transfer box, no car rental): a tours box with a search for
"kamakura great buddha" (placement gyg-kamakura-day-trip, cmp ps-kamakura-day-trip; the widget's results checked 5 Dec
2026: Great Buddha and Kamakura temple tours; a bare "kamakura" search showed a snow monkey tour first) after the
getting-there section, and a row of two targeted searches under it (placement gyg-kamakura-day-trip-picks, cmp -1 and
-2; checked: Kamakura walking tours, Kamakura and Enoshima day trips); the eSIM tiles copied from the Japan guide
(placement airalo-kamakura-day-trip) before "Plan the trip". SafetyWing from w64.

Hero: a drawn scene of the Great Buddha sitting in the open air at dusk, wooded hills and pines, a stone lantern, and
the sea on the left with a small local train on the shore, no people (tools/hero_scene.py, kind "kamakura-daibutsu"). The
blog card image public/images/kamakura-day-trip-card-680.webp is drawn here with Pillow (title, a seated Buddha and the
sea); an existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/kamakura-day-trip.html from the site template plus new body content.
  2. Makes public/images/kamakura-day-trip-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Matsumoto Castle card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the links (marker ps-kamakura-link) to the Tokyo and Shinjuku Station guides and the Hakone article.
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
SLUG = "kamakura-day-trip"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-05"
READ_MIN = 12   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_kamakura"   # ?src= on our own links from this page

TITLE = "Kamakura Day Trip 2026/27: Trains from Tokyo, the Great Buddha, Hasedera and the Enoden | PackSmart Blog"
H1 = "Kamakura Day Trip from Tokyo: Trains, the Great Buddha and the Enoden"
DESC = ("Kamakura from Tokyo, Shinjuku or Shibuya: JR times there and back, the Enoden, the Great Buddha and Hasedera hours, "
        "the Zen temples, manners and New Year.")
KEYWORDS = ("Kamakura day trip, Kamakura from Tokyo, Tokyo to Kamakura train, Kamakura Great Buddha, Kotoku-in, Hasedera, "
            "Enoden, Enoshima, Kita-Kamakura, Engakuji, Kenchoji, Hokokuji bamboo, Tsurugaoka Hachimangu, Kamakura New Year")
CARD_IMG = "kamakura-day-trip-card-680.webp"
CARD_TEXT = ("The Great Buddha, Hasedera and the Zen temples an hour from Tokyo: the JR times there and back, the Enoden, "
             "the manners rules and New Year.")

if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 5 December 2026; the URLs are in
#      docs/research/kamakura-sources.md.
CHECKED = "Checked 5 December 2026."
SRC = {
    "tourism": "Kamakura City Tourism Association (its Japanese and English sites): access, transport, the FAQ, the tourist information centres, luggage storage, passes, the hiking trails, seasons, the Respect Kamakura guidelines and the pages on Tsurugaoka Hachimangu, Kenchoji, Engakuji, Hokokuji and Hasedera",
    "city": "Kamakura City: the manners ordinance, Kamakurakokomae Station, the New Year and weekend traffic rules",
    "kotokuin": "Kotoku-in (the Great Buddha): opening hours, announcements, FAQ and the overview of the Great Buddha",
    "hasedera": "Hasedera: admission and access, the introduction, the garden, visitor rules and the New Year and Kannon notices",
    "kenchoji": "Kenchoji: admission and access",
    "engakuji": "Engakuji: visiting hours and access",
    "hokokuji": "Hokokuji: the visitor guide and the notices on the tea house and the January evening openings",
    "enoden": "Enoshima Electric Railway (Enoden): fares, journey times, station timetables, the day pass, the FAQ, the rules for passengers and the notice on the Kamakura transfer gate",
    "jr": "JR East: the Kamakura and Kita-Kamakura station timetables and the train pages, December 2026",
    "odakyu": "Odakyu: the Enoshima-Kamakura Freepass page",
    "fujisawa": "Fujisawa City Tourism Association: Enoshima Shrine, the Enoshima Escar, the Sea Candle and the Iwaya caves",
    "jrpass": "JAPAN RAIL PASS official site: scope of validity",
    "jnto": "Japan National Tourism Organization (JNTO): the Kamakura and Tsurugaoka Hachimangu pages, the Japan Visitor Hotline and emergency numbers",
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
    ("How do I get from Tokyo to Kamakura?",
     "From Tokyo Station, the JR Yokosuka Line runs to Kamakura in about an hour with no change, 5 to 8 trains an hour on "
     "weekdays; it also stops at Shinagawa and Yokohama. From Shinjuku or Shibuya, take the JR Shonan-Shinjuku Line: some "
     "trains run through to Kamakura in about an hour, and with the others you change at Ofuna."),
    ("Does the JR Pass cover Kamakura?",
     "The JAPAN RAIL PASS covers JR's rapid and local trains, so the JR Yokosuka and Shonan-Shinjuku lines to Kamakura. "
     "It does not cover the Enoden, a private railway, or the Enoden's day pass."),
    ("How do I get to the Great Buddha from Kamakura Station?",
     "Take the Enoden to Hase, 5 minutes, then walk about 7 minutes. Or take a bus from the East Exit to Daibutsu-mae, about "
     "10 minutes. Hasedera is about 5 minutes' walk from the Great Buddha."),
    ("What are the Great Buddha's opening hours?",
     "From April to September 8:00 to 17:30, from October to March 8:00 to 17:00; you can go in up to 15 minutes before "
     "closing. The inside of the statue is open from 8:00 to 16:30. On 13 December 2026 the gate opens at 11:00 for the "
     "yearly cleaning."),
    ("Can I eat while walking in Kamakura?",
     "Kamakura City's manners ordinance does not ban it. It asks people not to eat or drink while walking in narrow or "
     "crowded places, where food can soil other people's clothes. Kotoku-in, the Great Buddha's temple, does not allow "
     "eating or drinking in its grounds and does not let in people who are eating while walking."),
    ("Is there a day pass for the Enoden?",
     "Yes, the Noriorikun gives unlimited rides on the whole Enoden for one day, on the day you buy it, from the ticket "
     "machines at any station or in the EMot app. The JR Pass cannot be used for it. From Shinjuku, Odakyu's "
     "Enoshima-Kamakura Freepass covers the trip there and back and the Enoden for a day."),
    ("Can I take photos at the Kamakurakokomae crossing?",
     "Yes, with care. The city's manners ordinance names stopping on the road to take photos and taking photos near the "
     "tracks as a nuisance, and the Enoden asks you to stay behind the yellow line and not photograph other people or the "
     "neighbours. The city has asked visitors not to stand on the pavements and pointed them to the park next door."),
    ("Where can I leave my luggage in Kamakura?",
     "The Kamakura City Tourism Association keeps bags for a fee at its office on the 4th floor of the Enoden Building, by "
     "the JR West Exit, from 9:00 to 17:00. There are only a few coin lockers around Kamakura Station; the Enoden's "
     "Kamakura, Hase, Enoshima and Fujisawa stations have coin lockers too."),
    ("Is Kamakura busy at New Year?",
     "Yes, very: many people come for hatsumode, the first shrine or temple visit of the year. The police close the roads "
     "around Kamakura Station from 23:00 on 31 December to 17:00 on 1 January, and from 9:00 to 17:00 on 2 and 3 January, "
     "so come by train."),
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
    "about": [{"@type": "Place", "name": "Kamakura"}, {"@type": "Place", "name": "Kotoku-in"},
              {"@type": "Place", "name": "Hasedera"}, {"@type": "Place", "name": "Tsurugaoka Hachimangu"},
              {"@type": "Place", "name": "Enoshima"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Kamakura day trip", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: Kamakura in a day"),
    ("getting-there", "Getting there from Tokyo"),
    ("trains", "The trains: JR times there and back"),
    ("station", "At Kamakura Station"),
    ("enoden", "The Enoden"),
    ("example-day", "A day in Kamakura (our example)"),
    ("great-buddha", "The Great Buddha (Kotoku-in)"),
    ("hasedera", "Hasedera"),
    ("shrine-zen", "Tsurugaoka Hachimangu and the Zen temples"),
    ("coast", "The coast: Kamakurakokomae and Enoshima"),
    ("manners", "Manners: what the city asks"),
    ("winter", "Winter and New Year"),
    ("help", "Help: luggage, phones and emergencies"),
    ("plan", "Plan the trip"),
    ("save-offline", "Pocket Guides for the way there"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "getting-there": "Getting there", "trains": "Trains", "station": "The station",
    "enoden": "Enoden", "example-day": "A day here", "great-buddha": "Great Buddha", "hasedera": "Hasedera",
    "shrine-zen": "Shrine and Zen", "coast": "The coast", "manners": "Manners", "winter": "Winter", "help": "Help",
    "plan": "Plan", "save-offline": "Pocket Guides", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "The day in brief"),
    ("getting-there", "&#128645;", "Getting there", "Tokyo, Shinjuku, Shibuya"),
    ("trains", "&#128338;", "Train times", "There and back"),
    ("enoden", "&#128643;", "The Enoden", "Times, fares, day pass"),
    ("example-day", "&#128339;", "A day here", "Our example"),
    ("great-buddha", "&#129704;", "Great Buddha", "Hours and rules"),
    ("hasedera", "&#127983;", "Hasedera", "Kannon and the view"),
    ("manners", "&#128588;", "Manners", "What the city asks"),
    ("winter", "&#10052;&#65039;", "Winter", "New Year crowds"),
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
<h2>Quick answer: Kamakura in a day</h2>
<ul>
<li><strong>What:</strong> a seaside town of temples and shrines south of Yokohama, with the open-air Great Buddha, Hasedera, Tsurugaoka Hachimangu and the Zen temples of Kita-Kamakura.</li>
<li><strong>From Tokyo:</strong> the JR Yokosuka Line from Tokyo Station, about an hour, no change, 5 to 8 trains an hour on weekdays.</li>
<li><strong>From Shinjuku or Shibuya:</strong> the JR Shonan-Shinjuku Line, about an hour; some trains run through, with the others change at Ofuna.</li>
<li><strong>Getting around:</strong> the Enoden, a small local railway, from Kamakura to Hase (5 minutes) for the Great Buddha and Hasedera, and on along the coast to Enoshima.</li>
<li><strong>Opening hours:</strong> the temples mostly close between 16:00 and 17:30, so start early. The Great Buddha is open 8:00 to 17:00 in winter.</li>
<li><strong>Manners:</strong> eating while walking is not banned, but the city asks you not to in narrow or crowded streets; the Great Buddha&rsquo;s temple allows no food at all.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From the Kamakura City Tourism Association, Kamakura City, Kotoku-in, the Enoshima Electric Railway and JR East, checked 5 Dec 2026.</p>
</div>"""

GETTING = """<h2 id="getting-there">Getting there from Tokyo</h2>
<p>Kamakura is about an hour by train from Tokyo, the tourism association says. The roads near the sights are busy on weekdays and weekends, so it asks visitors to come by public transport. There are two JR stations: <strong>Kita-Kamakura</strong> for Engakuji and Kenchoji, and <strong>Kamakura</strong>, 3 minutes further on, for everything else.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Way</th><th>From</th><th>Time</th><th>Good to know</th></tr></thead>
<tbody>
<tr><td><strong>JR Yokosuka Line</strong></td><td>Tokyo Station</td><td>About 55 to 60 min</td><td>No change; also stops at Shinagawa (about 50 min) and Yokohama (about 25 min). Times below</td></tr>
<tr><td><strong>JR Shonan-Shinjuku Line</strong></td><td>Shinjuku, Shibuya</td><td>About 1 h</td><td>Only some trains run through to Kamakura; with the others, change at Ofuna</td></tr>
<tr><td><strong>Odakyu Line and the Enoden</strong></td><td>Shinjuku</td><td>Varies</td><td>The Odakyu Line to Fujisawa or Katase-Enoshima, then the Enoden along the coast; Odakyu&rsquo;s Enoshima-Kamakura Freepass covers it</td></tr>
<tr><td><strong>Narita Express</strong></td><td>Narita Airport</td><td>About 110 min, then about 10 min</td><td>To Ofuna, then the Yokosuka Line</td></tr>
<tr><td><strong>Keikyu Line and JR</strong></td><td>Haneda Airport</td><td>About 30 min to Yokohama</td><td>Then the Yokosuka Line. The airport buses to Kamakura and Ofuna are suspended</td></tr>
<tr><td><strong>Enoden</strong> (local railway)</td><td>Kamakura</td><td>5 min to Hase, 23 to Enoshima, 34 to Fujisawa</td><td><span class="ps-fare">200 yen to Hase, 260 yen to Enoshima or Kamakurakokomae, 310 yen to Fujisawa</span> one way, adults; children half (Enoshima Electric Railway, checked 5 December 2026)</td></tr>
</tbody></table></div>
<ul>
<li><strong>The JR Pass:</strong> the JAPAN RAIL PASS covers JR&rsquo;s rapid and local trains, so the JR lines to Kamakura. Private railways such as the Enoden are paid separately, and the pass cannot be used for the Enoden&rsquo;s day pass.</li>
<li><strong>The Enoshima-Kamakura Freepass</strong> (Odakyu): a discounted return from Shinjuku or Tokyo by Odakyu, plus a day of unlimited rides on the Enoden and on the Odakyu Line between Fujisawa and Katase-Enoshima, with discounts at temples and sights. The Romancecar needs its own limited express ticket. It is sold as a mobile ticket or on paper at Odakyu&rsquo;s ticket machines and sightseeing service centre; show the paper ticket to the Enoden&rsquo;s staff.</li>
<li><strong>From Ofuna to Enoshima:</strong> the Shonan Monorail runs to Shonan-Enoshima in about 14 minutes.</li>
</ul>
""" + sources(["tourism", "jr", "enoden", "odakyu", "jrpass", "jnto"])

TRAINS = """<h2 id="trains">The trains: JR times there and back</h2>
<p>JR East&rsquo;s December 2026 timetable, <strong>weekdays</strong>. Weekend and holiday times differ, so check your date before you go.</p>
<p><strong>Tokyo Station to Kamakura (Yokosuka Line).</strong> 5 to 8 trains an hour. Morning examples, leaves Tokyo &rarr; arrives Kamakura:</p>
<ul class="ps-times">
<li><strong>7:13</strong> &rarr; 8:08</li>
<li><strong>7:34</strong> &rarr; 8:31</li>
<li><strong>8:05</strong> &rarr; 9:02</li>
<li><strong>8:13</strong> &rarr; 9:10 <span>(Shinagawa 8:22, Yokohama 8:46)</span></li>
<li><strong>8:38</strong> &rarr; 9:34</li>
<li><strong>9:00</strong> &rarr; 10:04</li>
</ul>
<p><strong>Shinjuku and Shibuya to Kamakura (Shonan-Shinjuku Line, direct).</strong> Leaves Shinjuku (Shibuya) &rarr; arrives Kamakura:</p>
<ul class="ps-times">
<li><strong>8:19</strong> (8:24) &rarr; 9:18</li>
<li><strong>8:50</strong> (8:54) &rarr; 9:53</li>
<li><strong>9:50</strong> (9:55) &rarr; 10:48</li>
<li><strong>10:15</strong> (10:21) &rarr; 11:14</li>
</ul>
<p><strong>Back to Tokyo.</strong> 5 to 8 trains an hour from Kamakura. Examples: 9:21 &rarr; Tokyo 10:17, 17:21 &rarr; Tokyo 18:15, 22:43 &rarr; Tokyo 23:36. The <strong>last train to Tokyo</strong> leaves Kamakura at 23:07 (Tokyo 24:00); the 23:20 and 23:39 run only as far as Shinagawa.</p>
<p><strong>Back to Shibuya and Shinjuku.</strong> From 10:00 to 15:00 two direct trains an hour, at about :07 (rapid) and :37. Examples: 10:10 &rarr; Shibuya 11:03, Shinjuku 11:08; 16:06 &rarr; Shibuya 17:02, Shinjuku 17:08. The <strong>last direct train</strong> leaves Kamakura at 21:16 (Shinjuku 22:13); after that, go via Tokyo or change on the way.</p>
<p><strong>Last trains to Kamakura:</strong> from Tokyo at 23:35 (Kamakura 24:31); direct from Shinjuku at 21:45 (Kamakura 22:47).</p>
""" + sources(["jr"])

STATION = """<h2 id="station">At Kamakura Station</h2>
<ul>
<li><strong>East Exit:</strong> the Kamakura City Tourist Information Center, to the left after the gate, next to the JR ticket office: open 9:00 to 17:00 every day, in Japanese and English, with maps and pamphlets. The bus terminal is outside, with signs in English. Tsurugaoka Hachimangu is about 10 minutes&rsquo; walk.</li>
<li><strong>West Exit:</strong> the Enoden station and, on the 4th floor of the Enoden Building, the tourism association&rsquo;s office, which keeps luggage (see Help).</li>
<li><strong>Changing between JR and the Enoden:</strong> since 14 July 2026 the transfer gate between them takes <strong>transport IC cards only</strong> (Suica, PASMO and the others), one card for both. With a paper ticket, a QR ticket or a credit card tap, go out and use the Enoden&rsquo;s West Exit gate. Enoden tickets are no longer sold at the JR East Exit.</li>
<li><strong>Coin lockers:</strong> the tourism association says there are only a few around Kamakura Station.</li>
</ul>
""" + sources(["tourism", "enoden"])

ENODEN = """<h2 id="enoden">The Enoden</h2>
<p>The Enoshima Electric Railway, the Enoden, is a small local line of about 10 km and 15 stations between Kamakura and Fujisawa, running along the coast past Hase, Kamakurakokomae and Enoshima.</p>
<ul>
<li><strong>How often:</strong> about every 14 minutes for most of the day, all week. The first train from Kamakura leaves at 5:20 and the last to Fujisawa at 23:05. The last trains back to Kamakura leave Hase at 23:44, Kamakurakokomae at 23:32 and Enoshima at 23:27.</li>
<li><strong>Paying:</strong> Suica, PASMO and the other nationwide IC cards, or a tap of a Visa, JCB, American Express, Diners Club or Discover card at every station (adult fare only, one card per person). The ticket machines have an English button. At the unstaffed stations, tap the green reader when you get on and the yellow one when you get off.</li>
<li><strong>Day pass:</strong> the <strong>Noriorikun</strong>, for a fee, gives unlimited rides on the whole line on the day you buy it, from the ticket machines at any station or in the EMot app, with discounts at Hasedera, the Enoshima Sea Candle, the aquarium and more than 20 inns and restaurants. The JR Pass cannot be used for it.</li>
<li><strong>Luggage:</strong> up to two pieces, length, width and height together 2.5 m or less and under 30 kg; it may be refused when the train is crowded.</li>
<li><strong>Taking photos:</strong> stay behind the yellow line, no flash, no tripods or stepladders, never step onto the tracks, and do not photograph other passengers or the neighbours.</li>
<li><strong>Kamakura Free Kankyo Tegata:</strong> a one-day ticket for the Enoden between Kamakura and Hase and the local buses from the East Exit to Kita-Kamakura, Jomyoji (for Hokokuji) and Daibutsu-mae, sold at the Enoden&rsquo;s Kamakura and Hase stations from 6:50 to 17:00.</li>
</ul>
""" + sources(["enoden", "tourism"])

DAY = """<h2 id="example-day">A day in Kamakura (our example)</h2>
<p>This is <strong>our own example</strong> for a weekday in winter, put together from the official times on this page, not an official plan. The tourism association&rsquo;s advice is to avoid the crowded middle of the day where you can.</p>
<ol>
<li><strong>8:05</strong> Yokosuka Line from Tokyo; get off at <strong>Kita-Kamakura</strong>, 3 minutes before Kamakura (9:02).</li>
<li><strong>Engakuji,</strong> 1 minute from the station (8:30 to 16:00 from December to February).</li>
<li><strong>Kenchoji,</strong> about 15 minutes&rsquo; walk on; bring cash for the entry fee.</li>
<li><strong>Tsurugaoka Hachimangu</strong> and lunch around <strong>Komachi-dori</strong>, the shopping street from Kamakura Station.</li>
<li><strong>Afternoon:</strong> the Enoden from Kamakura to <strong>Hase</strong> (5 minutes), the <strong>Great Buddha</strong> (7 minutes&rsquo; walk, until 17:00 in winter) and <strong>Hasedera</strong> (5 minutes from the Buddha, last entry 16:30).</li>
<li><strong>Sunset:</strong> on along the coast by Enoden to Enoshima, where the &ldquo;Shonan no Hoseki&rdquo; illuminations run from 1 December 2026 to 28 February 2027.</li>
<li><strong>Back:</strong> the Enoden to Kamakura and the Yokosuka Line to Tokyo (for example 17:21, at Tokyo 18:15), or the direct train to Shinjuku, the last at 21:16.</li>
</ol>
""" + sources(["jr", "engakuji", "kenchoji", "tourism", "enoden", "kotokuin", "hasedera", "jnto"])

BUDDHA = """<h2 id="great-buddha">The Great Buddha (Kotoku-in)</h2>
<p>The Great Buddha of Kamakura is a seated copper Amida Buddha, a National Treasure, as the temple puts it, about 11.3 m tall and about 121 tonnes. Work on it began in 1252, the temple says; the hall that first housed it was destroyed by typhoons in 1334 and 1369 and an earthquake in 1498, and the Buddha has sat in the open air since, which is rare for a large Buddha in Japan.</p>
<ul>
<li><strong>Hours:</strong> April to September 8:00 to 17:30, October to March 8:00 to 17:00; you can go in up to 15 minutes before closing. No booking.</li>
<li><strong>Inside the statue:</strong> open 8:00 to 16:30 all year, for a small extra fee. No filming and no selfie sticks inside.</li>
<li><strong>13 December 2026:</strong> the gate opens at 11:00, after the yearly cleaning.</li>
<li><strong>Food:</strong> no eating or drinking in the grounds and no food or drink brought in (sealed bottles are fine, cups are not). People eating while walking are not let in. There are no bins: take your rubbish with you.</li>
<li><strong>Other rules:</strong> no drones, no smoking; pets only in a cage or carrier. If you leave, you pay again to go back in.</li>
<li><strong>Getting there:</strong> 7 minutes&rsquo; walk from the Enoden&rsquo;s Hase Station, or a bus from Kamakura Station&rsquo;s East Exit to Daibutsu-mae, about 10 minutes.</li>
<li><strong>Access:</strong> ramps, a wheelchair toilet, and wheelchairs to borrow from 9:00 to 16:00.</li>
</ul>
""" + sources(["kotokuin"])

HASE = """<h2 id="hasedera">Hasedera</h2>
<p>Hasedera is a temple on the hillside above Hase, 5 minutes&rsquo; walk from the Enoden&rsquo;s Hase Station. Its Eleven-headed Kannon, 9.18 m tall, is one of the largest wooden Buddhist statues in Japan.</p>
<ul>
<li><strong>Hours:</strong> July to March 8:00 to 17:00 (last entry 16:30); April to June 8:00 to 17:30 (last entry 17:00).</li>
<li><strong>Until 18 December 2026</strong> the whole Kannon is shown down to its feet, which happens once every 12 years.</li>
<li><strong>The cave and the view:</strong> Benten-kutsu, a cave with Benzaiten and sixteen attendants carved into its walls, and the observation platform on the upper grounds, with a view over Kamakura and the sea.</li>
<li><strong>Rules:</strong> no photos or video inside the Kannon hall or the Kannon Museum, no smoking, pets only fully inside a carrier. Don&rsquo;t leave things by the strollers under the main gate: the temple warns that the crows will take them.</li>
<li><strong>Paying:</strong> the ticket machines take Suica and PASMO.</li>
<li><strong>Morning service:</strong> at 8:00 every day in the Kannon hall, about 30 minutes; visitors are welcome.</li>
<li><strong>Hydrangeas</strong> in June; the hydrangea path needs a booked ticket in that season.</li>
</ul>
""" + sources(["hasedera"])

SHRINE = """<h2 id="shrine-zen">Tsurugaoka Hachimangu and the Zen temples</h2>
<p>We could not open the shrine&rsquo;s own site, so what we say about Tsurugaoka Hachimangu comes from the Kamakura City Tourism Association and JNTO.</p>
<ul>
<li><strong>Tsurugaoka Hachimangu:</strong> Kamakura&rsquo;s main shrine, about 10 minutes&rsquo; walk from Kamakura Station&rsquo;s East Exit. Minamoto no Yoritomo moved it to this spot (in 1180, JNTO says). You go in through red torii, past two ponds that stand for the Minamoto and Taira clans, and up a great stone staircase to the main shrine. Its great ginkgo fell in 2010, and new shoots grow from the stump. The Treasure Hall is open 9:00 to 16:00.</li>
<li><strong>Komachi-dori:</strong> the street from Kamakura Station alongside the shrine&rsquo;s approach, with shops, restaurants, cafes and sweet shops.</li>
<li><strong>Engakuji:</strong> a Zen temple 1 minute&rsquo;s walk from Kita-Kamakura Station, the second of Kamakura&rsquo;s Five Great Zen Temples; its Shariden is a National Treasure. Open 8:30 to 16:30 from March to November and 8:30 to 16:00 from December to February.</li>
<li><strong>Kenchoji:</strong> the first of the Five Great Zen Temples, about 15 minutes&rsquo; walk from Kita-Kamakura or 10 minutes by bus from Kamakura. Open 8:30 to 16:30. The entry fee is <strong>cash only</strong>. No tripods or monopods; stay on the paths. Kenchinjiru, a vegetable soup, is believed to have started here.</li>
<li><strong>Hokokuji:</strong> the temple with the bamboo grove, 3 minutes&rsquo; walk from the Jomyoji bus stop (buses from the East Exit) or about 35 minutes&rsquo; walk from the station. Open 9:00 to 16:00; matcha in the bamboo garden until 15:30. No tripods, monopods or selfie sticks.</li>
<li><strong>Walking between them:</strong> the Daibutsu hiking trail runs from Kita-Kamakura to the Great Buddha and Hase, about 3 km and 1 hour 30, for beginners. Some of the city&rsquo;s trails are still closed after the 2019 typhoons, the tourism association says: check before you go, wear proper shoes and take your rubbish home.</li>
</ul>
""" + sources(["tourism", "jnto", "engakuji", "kenchoji", "hokokuji"])

COAST = """<h2 id="coast">The coast: Kamakurakokomae and Enoshima</h2>
<ul>
<li><strong>Kamakurakokomae:</strong> the railway crossing by this Enoden station, with the sea behind it, draws crowds of people taking photos. From October 2025 to March 2026 the city placed guards there to keep order, pointing visitors to Koshigoe Rakko Park next door and asking them not to stop on the pavements. The city&rsquo;s manners ordinance names stopping on the road to take photos and taking photos near the tracks as a nuisance. Neighbours live here: don&rsquo;t step onto private land.</li>
<li><strong>Enoshima:</strong> a small island off the coast, 23 minutes from Kamakura by Enoden. From Enoshima Station the aquarium is about 10 minutes&rsquo; walk and the Sea Candle, the island&rsquo;s observation lighthouse, about 25. Enoshima Shrine is open 8:30 to 17:00; the Enoshima Escar, outdoor escalators, runs up the island from 8:50 to 19:05 (walk down by the stairs); the Sea Candle is open 9:00 to 20:00 (last entry 19:30); the Iwaya caves, lit by candles, from 9:00 to 17:00, depending on the season.</li>
<li><strong>Illuminations:</strong> &ldquo;Shonan no Hoseki&rdquo; runs from 1 December 2026 to 28 February 2027.</li>
</ul>
""" + sources(["city", "enoden", "fujisawa"])

MANNERS = """<h2 id="manners">Manners: what the city asks</h2>
<p>Kamakura City&rsquo;s manners ordinance (in force since April 2019) does <strong>not</strong> ban eating while walking. It names some things as a nuisance and asks people not to do them. There is no penalty in it.</p>
<ul>
<li><strong>Eating while walking</strong> in narrow or crowded places, where food or drink may soil other people&rsquo;s clothes.</li>
<li><strong>Photos on the road</strong> that block traffic, and photos in dangerous places such as near the railway tracks.</li>
<li><strong>On the trails:</strong> leaving the paths, taking plants, running past people where it is narrow or crowded.</li>
<li><strong>Rubbish:</strong> take it back to your hotel; bins are few.</li>
<li><strong>Smoking:</strong> smoking on the street is banned in designated zones, including the way from Kamakura Station to Tsurugaoka Hachimangu; an officer asks you to stop, and refusing an order to stop means a penalty fee.</li>
<li><strong>Animals:</strong> don&rsquo;t feed them. Kites, the birds of prey, snatch food at parks and beaches.</li>
<li><strong>On the pavements:</strong> don&rsquo;t walk spread out across narrow pavements; keep quiet at temples and shrines.</li>
<li><strong>Weekends and holidays:</strong> the police close some roads around Komachi-dori, Onari-dori, Zeniarai Benten and Meigetsuin; the signs on site give the details.</li>
</ul>
""" + sources(["city", "tourism", "kotokuin"])

WINTER = """<h2 id="winter">Winter and New Year</h2>
<ul>
<li><strong>The weather:</strong> about 10&deg;C on average in December and about 7&deg;C in January and February, the tourism association says. Our <a href="/blog/winter-travel-packing-list?src=__SRCQ__">winter packing list</a> has what to wear.</li>
<li><strong>Shorter hours:</strong> Engakuji closes at 16:00 from December to February. Temples and shrines often stop letting people in around 16:00 to 17:00, and the shops near them often close at 17:00 to 18:00.</li>
<li><strong>13 December 2026:</strong> the Great Buddha opens at 11:00.</li>
<li><strong>Hasedera:</strong> the whole Kannon is shown until 18 December 2026. On 31 December it closes as usual, then opens again at 23:00, free, until 8:00 on 1 January, with about 6,000 candles in the upper grounds and, if the weather is clear, the first sunrise from the observation platform. The bell-ringing is booked in advance and full.</li>
<li><strong>Hatsumode:</strong> Kamakura is very crowded at New Year with people making the first shrine visit of the year. The police close the roads around Kamakura Station from 23:00 on 31 December to 17:00 on 1 January and from 9:00 to 17:00 on 2 and 3 January; the bus and taxi stands move. Come by train.</li>
<li><strong>Hokokuji:</strong> closed from 29 December to 3 January. Evening openings on 8 and 16 January 2027, with tickets online. Its tea house in the bamboo grove closes for repairs from 18 January to mid-March 2027.</li>
<li><strong>Plum blossom:</strong> mid-January to late February in the city.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["tourism", "engakuji", "kotokuin", "hasedera", "city", "hokokuji"])

HELP = """<h2 id="help">Help: luggage, phones and emergencies</h2>
<ul>
<li><strong>Luggage:</strong> the Kamakura City Tourism Association keeps suitcases, backpacks and coats for a fee at its office on the 4th floor of the Enoden Building (JR West Exit), 9:00 to 17:00, no booking; after 17:00 you collect them the next day. Closed over New Year. The Enoden&rsquo;s Kamakura, Hase, Enoshima and Fujisawa stations have coin lockers, and Hasedera has some near its car park.</li>
<li><strong>Toilets:</strong> at the Enoden&rsquo;s Kamakura, Hase, Kamakurakokomae, Enoshima and Fujisawa stations, and a paid toilet on the 2nd floor of M&rsquo;s Ark Kamakura near the Tsurugaoka Hachimangu crossing, 10:00 to 17:00.</li>
<li><strong>Cash:</strong> some ATMs around Kamakura and Fujisawa stations take cards from abroad, the Enoden says. Kenchoji takes cash only.</li>
<li><strong>Kamakura City Tourist Information Center</strong> (Kamakura Station East Exit): <a href="tel:+81467223350">0467-22-3350</a>, 9:00 to 17:00.</li>
<li><strong>JR East contact centre:</strong> <a href="tel:+815020161600">050-2016-1600</a>, 6:00 to 24:00. <strong>Enoden Kamakura Station:</strong> <a href="tel:+81467222101">0467-22-2101</a>.</li>
<li><strong>Emergencies:</strong> police <a href="tel:110">110</a>; fire and ambulance <a href="tel:119">119</a>. The Japan Visitor Hotline, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day in English, Chinese and Korean.</li>
</ul>
""" + sources(["tourism", "hasedera", "enoden", "jnto"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Leaving from Tokyo, our <a href="/blog/tokyo-station-guide?src=__SRCQ__">Tokyo Station guide</a> has the platforms, exits and lockers; from the west side of the city, our <a href="/blog/shinjuku-station-guide?src=__SRCQ__">Shinjuku Station guide</a> and <a href="/blog/shibuya-station-guide?src=__SRCQ__">Shibuya Station guide</a>. Another day out from Tokyo? Our <a href="/blog/hakone-day-trip?src=__SRCQ__">Hakone day trip guide</a> covers the hot springs and Lake Ashi, and our <a href="/blog/mt-fuji-day-trip?src=__SRCQ__">Mt Fuji day trips guide</a> the lakes. For manners at temples and shrines, see our <a href="/blog/japan-etiquette?src=__SRCQ__">Japanese etiquette guide</a>. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

_PG = ("<a class=\"ps-btn2\" href=\"/%s-pocket?src=__SRCQ__\" onclick=\"try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}\" "
       "style=\"display:inline-block;text-decoration:none;margin:0 8px 8px 0;\">%s</a>")
SAVE_BOX = ("""<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">Pocket Guides for the way there: no app, works offline</h3>
<p>The trains to Kamakura leave from Tokyo Station, Shinjuku and Shibuya. Each Pocket Guide has the exits, the platforms, lockers and help on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p>""" + "\n".join(_PG % (k, n) for k, n in (("tokyo", "Tokyo Station Pocket Guide"), ("shinjuku", "Shinjuku Station Pocket Guide"), ("shibuya", "Shibuya Station Pocket Guide"))) + """</p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""").replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 5 December 2026 against the Kamakura City Tourism Association, Kamakura City, Kotoku-in, Hasedera, Kenchoji, Engakuji, Hokokuji, the Enoshima Electric Railway, JR East&rsquo;s timetables, Odakyu, the Fujisawa City Tourism Association, the JAPAN RAIL PASS official site and JNTO. Where an official page did not tell us something (the shrine&rsquo;s own hours, weekend train times, which streets close at New Year) we say so or leave it out instead of guessing. The only prices on this page are the Enoden&rsquo;s official fares; entry fees and passes change, and the official pages show them. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>5 Dec 2026:</strong> first version: getting there, the JR times there and back, Kamakura Station, the Enoden, an example day, the Great Buddha, Hasedera, the shrine and the Zen temples, the coast, manners, winter and New Year, and help.</li>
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
    + _card("Tokyo Station Guide", "The exits, platforms, lockers and help where the Yokosuka Line to Kamakura leaves.", "/blog/tokyo-station-guide", "Station Guide")
    + _card("Hakone Day Trip", "Another day out from Tokyo: the Romancecar, the Hakone Freepass and the loop by train, ropeway and boat.", "/blog/hakone-day-trip", "Destination Guide")
    + _card("Japanese Etiquette", "Temples, shrines, trains and eating out: what is a rule, what is a custom and where the fines are.", "/blog/japan-etiquette", "Destination Guide")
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




GYG_Q = "kamakura great buddha"   # widget results checked 5 Dec 2026: Great Buddha and Kamakura temple tours ("kamakura" alone showed a snow monkey tour first)
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Tours in Kamakura")
           .replace("__BLURB__", "Guided tours of Kamakura&rsquo;s Great Buddha and temples, as listed by our partner. Check what is included, whether entry fees are part of it, the meeting point and the dates before you book.")
           .replace("__MORE__", "See more Kamakura tours")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w140's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Kamakura walking tours", "kamakura walking tour"),        # checked 5 Dec 2026: Kamakura temple and shrine walks
             ("Kamakura and Enoshima day trips", "kamakura enoshima")]   # checked 5 Dec 2026: Kamakura and Enoshima trips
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
    '<p>Kamakura is a seaside town of temples and shrines about an hour south of Tokyo by train, with the open-air Great Buddha, '
    'Hasedera on its hillside, Tsurugaoka Hachimangu and the Zen temples of Kita-Kamakura, and a small local railway, the Enoden, running along the coast to Enoshima. '
    'This guide puts the official answers in one place: the trains there and back with their times, the Enoden, the opening hours and rules, '
    'what the city asks of visitors, and New Year, with a clear note where we could not confirm something.</p>',
    toc_html,
    QUICK,
    GETTING,
    GYG_BOX,
    GYG_PICKS_ROW,
    TRAINS,
    STATION,
    ENODEN,
    DAY,
    BUDDHA,
    HASE,
    SHRINE,
    COAST,
    MANNERS,
    WINTER,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>More temples?</strong> Our <a href="/blog/nara-day-trip">Nara day trip guide</a> has the other Great Buddha, at Todaiji, '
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "kamakura-daibutsu", 5 Dec 2026)
    __import__("hero_scene").scene("kamakura-daibutsu"),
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
for _bad in ("Matsumoto", "Azusa", "Shinano", "Kaichi", "Katchin", "Alpico", "nagoya-pocket", "Kuromon", "Kusama"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the Kamakura article: %r" % _bad)
# no prices in our own words (owner's rule), except the Enoden's official fares (D64), which sit only in one
# <span class="ps-fare"> inside the getting-there table, said with the operator and checked date
_fares = re.findall(r'<span class="ps-fare">(.*?)</span>', _vis, re.S)
if len(_fares) != 1:
    die("expected the Enoden fares in one ps-fare span in the getting-there table, found %d" % len(_fares))
if "(Enoshima Electric Railway, checked 5 December 2026)" not in _vis:
    die("the fares are not said with their operator and checked date (D64)")
_vis_nf = re.sub(r'<span class="ps-fare">.*?</span>', "", _vis, flags=re.S)
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_text_nf = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis_nf))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text_nf)
if _yen:
    die("a price in the body copy outside the Enoden fares: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the note's rules and limits (kamakura-sources.md): said, not guessed
for _need in ("our own example", "weekend and holiday times differ", "8:00 to 17:30", "8:00 to 17:00", "8:00 to 16:30",
              "15 minutes before closing", "13 December 2026", "IC cards only", "14 July 2026", "does not ban",
              "no penalty", "cash only", "18 December 2026", "23:07", "21:16", "23:35", "every 14 minutes",
              "cannot be used", "We could not open the shrine", "still closed after the 2019 typhoons",
              "23:00 on 31 December to 17:00 on 1 January", "29 December to 3 January", "18 January", "suspended",
              "only a few"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# not verified or prices kept off the page (kamakura-sources.md): temple, pass and luggage prices, the smoking fine's
# amount, the shrine's "Royal gate" hours, Dankazura, New Year street names and extra trains, Enoden entry limits,
# the lodging tax, "banned"/"fined" for eating while walking, the ended passes
for _w in ("300 yen", "400 yen", "500 yen", "800 yen", "900 yen", "1,640", "2,000", "Royal gate", "6:00 to 20:00", "Dankazura",
           "Wakamiya", "all-night", "extra trains", "entry limits", "lodging tax", "eating while walking is banned",
           "fined for eating", "Kamakura-Enoshima Pass", "Afternoon Pass", "Slam Dunk", "guards are still"):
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
for _p in ("tokyo-pocket.html", "shinjuku-pocket.html", "shibuya-pocket.html", "japan.html", "japan-budget.html",
           "blog/tokyo-station-guide.html", "blog/shinjuku-station-guide.html", "blog/shibuya-station-guide.html",
           "blog/hakone-day-trip.html", "blog/mt-fuji-day-trip.html", "blog/japan-etiquette.html", "blog/nara-day-trip.html",
           "blog/winter-travel-packing-list.html", "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/matsumoto-castle" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Matsumoto Castle card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Kamakura day trip: title card with a seated Buddha and the sea at dusk" width="680" height="340" loading="lazy">\n'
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
    """A dark title card in the style of the other route cards: the name, a seated Buddha, hills and the sea."""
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
    c0, c1 = (15, 15, 35), (96, 62, 104)
    for y in range(H * S):
        for x in range(W * S):
            t_ = min(1.0, max(0.0, (x / (W * S)) * 0.35 + (y / (H * S)) * 0.65))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t_) for i in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    d.text((44 * S, 62 * S), "Kamakura", font=ImageFont.truetype(fb, 46 * S), fill=(255, 255, 255))
    d.text((44 * S, 118 * S), "Day trip", font=ImageFont.truetype(fb, 36 * S), fill=(255, 255, 255))
    d.text((46 * S, 178 * S), "From Tokyo, about 1 hour", font=ImageFont.truetype(fb, 22 * S), fill=(232, 222, 240))
    d.text((46 * S, 220 * S), "Great Buddha, Enoden", font=ImageFont.truetype(fr, 19 * S), fill=(214, 204, 232))

    def P(pts, c):
        d.polygon([(x * S, y * S) for x, y in pts], fill=c)
    d.ellipse((600 * S, 150 * S, 640 * S, 190 * S), fill=(233, 69, 96, 210))                                            # sun
    d.rectangle((380 * S, 236 * S, 680 * S, 340 * S), fill=(47, 63, 116))                                               # sea
    P([(380, 250), (430, 200), (500, 186), (560, 196), (620, 226), (680, 236), (680, 300), (380, 300)], (38, 49, 79))   # hills
    P([(462, 300), (472, 282), (608, 282), (618, 300)], (125, 122, 140))                                                # base
    bronze, dark = (95, 140, 124), (53, 84, 73)
    d.ellipse((474 * S, 238 * S, 606 * S, 290 * S), fill=bronze)                                                         # lap
    P([(490, 258), (498, 210), (518, 196), (562, 196), (582, 210), (590, 258)], bronze)                                                          # body
    d.arc((518 * S, 186 * S, 562 * S, 224 * S), 20, 160, fill=dark, width=2 * S)                                         # robe
    d.ellipse((516 * S, 254 * S, 564 * S, 270 * S), fill=(75, 116, 102))                                                 # hands
    d.rectangle((533 * S, 186 * S, 547 * S, 198 * S), fill=(75, 116, 102))                                              # neck
    d.ellipse((521 * S, 146 * S, 559 * S, 192 * S), fill=bronze)                                                         # head
    d.chord((523 * S, 140 * S, 557 * S, 166 * S), 180, 360, fill=dark)
    d.ellipse((533 * S, 134 * S, 547 * S, 148 * S), fill=dark)                                                           # topknot                                                  # curls
    d.rectangle((380 * S, 300 * S, 680 * S, 340 * S), fill=(29, 26, 46))                                                # ground
    for x, y, w in ((400, 248, 40), (630, 252, 36)):
        d.line(((x * S, y * S), ((x + w) * S, y * S)), fill=(217, 138, 143, 140), width=2 * S)
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-kamakura-link): a line in the Tokyo Station guide's "Leaving Tokyo" list after Tokyo Disney
#      Resort, a sentence after the Matsumoto sentence in the Shinjuku Station guide's day trips and a sentence before
#      "Plan the trip" in the Hakone article. Checked before anything is written.
CALLOUT = ('<p class="ps-kamakura-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
           'font-size:0.92rem;margin:20px 0;">%s</p>')
LINK_A = '<a href="/blog/kamakura-day-trip?src=%s" style="color:#00C9A7;text-decoration:underline;">%s</a>'
_DIS = '<li><strong>To Tokyo Disney Resort.</strong> Keiyo or Musashino Line to Maihama, about 15 minutes (Tokyo Disney Resort).</li>'
_MT = ("Matsumoto Castle guide</a> has the train times, the castle&rsquo;s timed tickets and this winter&rsquo;s light show.</p>")
_HKP = '<h2 id="plan">Plan the trip</h2>'
LINKS = [
    ("tokyo-station-guide.html", _DIS,
     _DIS + "\n" + '<li class="ps-kamakura-link"><strong>To Kamakura.</strong> The JR Yokosuka Line, about an hour with no change (Kamakura City Tourism Association). Our '
     + LINK_A % ("tokyo_kamakura", "Kamakura day trip guide") + " has the train times there and back, the Enoden and the Great Buddha.</li>"),
    ("shinjuku-station-guide.html", _MT,
     _MT + "\n" + CALLOUT % ("Temples by the sea: some Shonan-Shinjuku Line trains run from Shinjuku straight to Kamakura in about an hour. Our "
     + LINK_A % ("sj_kamakura", "Kamakura day trip guide") + " has the times there and back, the Enoden and the Great Buddha&rsquo;s hours.")),
    ("hakone-day-trip.html", _HKP,
     CALLOUT % ("Another day out from Tokyo: Kamakura, about an hour by JR from Tokyo Station. Our "
     + LINK_A % ("hakone_kamakura", "Kamakura day trip guide") + " has the trains, the Great Buddha, Hasedera and the Enoden.")
     + "\n" + _HKP),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-kamakura-link" in _txt:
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
    changed.append(_f + " (link to the Kamakura article)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
