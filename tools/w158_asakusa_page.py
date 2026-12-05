#!/usr/bin/env python3
"""
w158: new page /blog/asakusa-senso-ji (5 Dec 2026, owner's go-ahead: "yes, start with Asakusa and Senso-ji"). Tokyo's
oldest temple and the old town round it: Senso-ji (the Kaminarimon, Nakamise, the Hozomon, the Main Hall and the
pagoda, the hours and the evening lights, praying, the omikuji, manners), Asakusa Shrine, this winter (the Hagoita Market
17-19 Dec 2026, the stand-in image on 13 Dec, the midnight bell and New Year prayers, Setsubun), spring 2027 (Sumida
Park's cherries, the Sanja Matsuri 14-16 May 2027), when it is quieter, the four Asakusa stations and their exits,
getting there from Tokyo, Shinjuku, Ueno and the airports, the Asakusa Culture Tourist Information Center and its free
terrace, the Sumida River Walk to TOKYO SKYTREE, the boats from Asakusa, Kappabashi and Hanayashiki, toilets and
luggage, weather and an example day. An article without its own Pocket Guide: it points to the Ueno Station and Tokyo
Station Pocket Guides. Built from the Fushimi Inari and Arashiyama generator (w157): same template, helpers, TOC tiles,
FAQ, related posts and the one Sources list. Official sources are NAMED, never linked (D59).

Run from the repo root:  python3 tools/w158_asakusa_page.py   (right after w157 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (a hub card after the Ueno Station card), w75 (Packy, topic
"japan", starters "asakusa"), w76, w77, w79, w87, w92, w137, w97 and w72 (see CLAUDE.md). A card on /blog and a sitemap
entry (this script). Links in (marker ps-asakusa-link, idempotent): a sentence at the end of the Ueno Station guide's
Ginza and Hibiya "Lines" line and one at the end of the Tokyo Station guide's Yamanote Line line.

Facts: ONLY from docs/research/asakusa-sources.md (read 5 Dec 2026: Senso-ji's Japanese and English sites, Asakusa
Shrine, Taito City and TAITO odekake navi, GO TOKYO, JNTO, the Nakamise association, the Kappabashi association,
Hanayashiki, the Tsukuba Express, Keisei, Tokyo Cruise, the Tokyo Mizube Line, the JMA and NAOJ) and the sections it
points to (tokyo-sights-sources.md "Senso-ji and Asakusa", haneda-sources.md for Keikyu, nikko-sources.md for Tobu,
cherry-blossom-sources.md for Sumida Park). The note's "Not verified" list is obeyed: no exits, lifts or lockers at the
Ginza, Toei or Tobu stations beyond the note, no last trains, no New Year hours or crowd measures at Senso-ji, no 2027
Setsubun times (2026's pattern only, said as 2026), no photo rule in the Main Hall, no omikuji fee, no Nakamise hours
beyond JNTO's "close around 5 p.m.", nothing on rickshaws or Hoppy-dori, no walking time to TOKYO SKYTREE, no Ueno to
Asakusa minutes, no Hanayashiki closed days. Never "open 24 hours", never that the pagoda can be entered, and eating
while walking is never "banned" (Taito City asks not to touch goods with hands you ate with and to bin or carry
rubbish). Body copy carries no prices (the boats, Hanayashiki and the goshuin are "a fee"; Packy only). Partner names
never appear in our own words (D47).

Partner blocks (no Klook, no Booking.com, no transfer box, no car rental, no luggage storage): a tours box with a search
for "asakusa senso-ji" (placement gyg-asakusa-senso-ji, cmp ps-asakusa-senso-ji; the widget's results checked 5 Dec
2026: Asakusa and Senso-ji walking tours in Tokyo; "asakusa" alone showed an airport transfer and a sushi class) after
the manners section, and a row of two targeted searches under it (placement gyg-asakusa-senso-ji-picks, cmp -1 and -2;
checked: "asakusa kimono" kimono rental in Asakusa, "sumida river cruise" Sumida River cruises); the eSIM tiles copied
from the Japan guide (placement airalo-asakusa-senso-ji) before "Plan the trip". SafetyWing from w64.

Hero: the Kaminarimon with its big red lantern at dusk, the pagoda to the left, a tower to the right, street lanterns,
no people (tools/hero_scene.py, kind "asakusa-kaminarimon"). The blog card image
public/images/asakusa-senso-ji-card-680.webp is drawn here with Pillow (title, a red gate and its lantern); an existing
copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/asakusa-senso-ji.html from the site template plus new body content.
  2. Makes public/images/asakusa-senso-ji-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Fushimi Inari and Arashiyama card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the links (marker ps-asakusa-link) in the Ueno Station guide and the Tokyo Station guide.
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
SLUG = "asakusa-senso-ji"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-05"
READ_MIN = 12   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_asakusa"   # ?src= on our own links from this page

TITLE = "Asakusa and Senso-ji: Hours, Stations and Winter Events | PackSmart Blog"
H1 = "Asakusa and Senso-ji: Hours, Stations and Tips"
DESC = ("Senso-ji's hours and evening lights, which Asakusa exit to take, the Hagoita Market and New Year, the river walk "
        "to TOKYO SKYTREE and the boats.")
KEYWORDS = ("Asakusa, Senso-ji, Sensoji opening hours, Senso-ji at night, Kaminarimon, Nakamise, Asakusa station exit, "
            "Hagoita Market 2026, Senso-ji New Year, Sanja Matsuri 2027, Sumida River Walk, Kappabashi")
CARD_IMG = "asakusa-senso-ji-card-680.webp"
CARD_TEXT = ("Tokyo's oldest temple: the hours and evening lights, the right station exit, the Hagoita Market and New "
             "Year, and the river walk to TOKYO SKYTREE.")

if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 5 December 2026; the URLs are in
#      docs/research/snow-festival-sources.md.
CHECKED = "Checked 5 December 2026."
SRC = {
    "sensoji": "Senso-ji: its Japanese and English sites (the guide to the grounds, the FAQ, the light-up notice, this month's events, the yearly events and the news)",
    "shrine": "Asakusa Shrine: its Japanese and English sites, the yearly calendar, the map and the Sanja Matsuri 2027 schedule",
    "taito": "Taito City: the Asakusa Culture Tourist Information Center pages and the notice on its luggage service, and TAITO odekake navi (the city's tourism site and its manners page)",
    "gotokyo": "GO TOKYO (Tokyo Convention & Visitors Bureau): the Senso-ji, Asakusa, Hagoita Market, Setsubun, Sumida Park, TOKYO mizumachi, Kappabashi and Asakusa walk pages",
    "jnto": "JNTO: the Sensoji Temple, Nakamise-dori, Sanja Festival and Night Walk on Nakamise Street pages",
    "nakamise": "The Nakamise shopping street association",
    "trains": "Tsukuba Express (Asakusa station), Keisei (to Asakusa from Narita) and Keikyu (times from Haneda)",
    "cruise": "Tokyo Cruise: the Asakusa pier page, the timetable for December 2026 and January 2027 and its booking notice",
    "mizube": "Tokyo Mizube Line (Tokyo Metropolitan Park Association): the route, its notices and the Asakusa Nitenmon pier page",
    "kappabashi": "Kappabashi Dougugai Promotion Association",
    "hanayashiki": "Hanayashiki: its own site",
    "jma": "Japan Meteorological Agency (Tokyo climate normals, 1991-2020) and the National Astronomical Observatory of Japan (sunrise and sunset in Tokyo)",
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
    ("What time does Senso-ji open and close?",
     "The Main Hall opens at 6:30 from October to March and at 6:00 from April, and closes at 17:00. Senso-ji lights "
     "the Main Hall, the pagoda, the Hozomon and the Kaminarimon every day from sunset until about 23:00. There is no "
     "entry fee."),
    ("Is Senso-ji worth visiting at night?",
     "The halls close at 17:00, but the buildings are lit until about 23:00. JNTO says that after the shops close "
     "around 5 p.m. you can see the main hall and pagoda without the crowds, and the painted shutters of Nakamise."),
    ("Which Asakusa station is closest to Senso-ji?",
     "All four Asakusa stations (Tokyo Metro Ginza Line, Toei Asakusa Line, Tobu and Tsukuba Express) are about 5 "
     "minutes on foot from Senso-ji. GO TOKYO says to look for exits marked \u201cKaminarimon\u201d. Ginza Line exit 2 is "
     "1 minute from the tourist centre facing the Kaminarimon; on the Tsukuba Express take exit A1."),
    ("Can I eat while walking on Nakamise?",
     "Senso-ji, the Nakamise association and Taito City do not forbid it in words. Taito City asks visitors not to "
     "touch goods with hands they have eaten with, and to put rubbish in a bin or take it with them."),
    ("What if I get a bad fortune at Senso-ji?",
     "Senso-ji says its fortunes are the old ones as they always were, so bad-luck draws are common, and a patient, "
     "sincere life turns them to good. Tie the paper at the place set aside in the grounds, and always put the stick "
     "back in its container."),
    ("When is the Sanja Matsuri in 2027?",
     "Asakusa Shrine's own schedule gives 14 to 16 May 2027 and says it may change. The grand procession is on Friday "
     "14 May at 13:00, about 100 neighbourhood mikoshi set off on Saturday 15 May, and the shrine's three main mikoshi "
     "leave the grounds at 7:00 on Sunday 16 May."),
    ("Is there luggage storage in Asakusa?",
     "The Asakusa Culture Tourist Information Center stopped storing suitcases on 31 March 2026. We did not find an "
     "official list of coin lockers at the Asakusa stations, so leave large bags at your hotel."),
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
    "about": [{"@type": "Place", "name": "Senso-ji"}, {"@type": "Place", "name": "Asakusa"},
              {"@type": "Place", "name": "Asakusa Shrine"}, {"@type": "Place", "name": "Tokyo"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Asakusa and Senso-ji", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer"),
    ("sensoji", "Senso-ji: the gates, the hall and the pagoda"),
    ("hours", "Opening hours and the evening lights"),
    ("visit", "Praying, the omikuji and manners"),
    ("shrine", "Asakusa Shrine"),
    ("winter", "This winter: Hagoita Market, New Year, Setsubun"),
    ("spring", "Spring 2027: cherries and the Sanja Matsuri"),
    ("crowds", "When it is quieter"),
    ("stations", "Which station and exit"),
    ("getting-there", "Getting there"),
    ("tic", "The tourist centre and its free terrace"),
    ("river", "To TOKYO SKYTREE on foot, and the boats"),
    ("nearby", "Kappabashi, Hanayashiki and Rokku"),
    ("luggage", "Toilets, lifts and luggage"),
    ("weather", "Weather and daylight"),
    ("example-day", "An example day"),
    ("help", "Help on the spot"),
    ("plan", "Plan the trip"),
    ("save-offline", "Pocket Guides for the way there"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "sensoji": "Senso-ji", "hours": "Hours", "visit": "Manners", "shrine": "Shrine",
    "winter": "This winter", "spring": "Spring 2027", "crowds": "Crowds", "stations": "Exits",
    "getting-there": "Getting there", "tic": "Terrace", "river": "River, boats", "nearby": "Nearby",
    "luggage": "Toilets, bags", "weather": "Weather", "example-day": "Example day", "help": "Help", "plan": "Plan",
    "save-offline": "Pocket Guides", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "In five lines"),
    ("hours", "&#128336;", "Hours", "And the lights"),
    ("sensoji", "&#9961;&#65039;", "Senso-ji", "Gates, hall"),
    ("winter", "&#10052;&#65039;", "This winter", "Market, New Year"),
    ("stations", "&#128647;", "Exits", "Four stations"),
    ("getting-there", "&#9992;&#65039;", "Getting there", "Tokyo, airports"),
    ("tic", "&#127961;&#65039;", "Free terrace", "8th floor view"),
    ("river", "&#128675;", "River, boats", "To the Skytree"),
    ("example-day", "&#128506;&#65039;", "Example day", "In order"),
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
<h2>Quick answer: Asakusa and Senso-ji</h2>
<ul>
<li><strong>Hours:</strong> the Main Hall is open 6:30 to 17:00 from October to March (from 6:00 from April); the buildings are lit from sunset to about 23:00 every day. No entry fee.</li>
<li><strong>Getting there:</strong> four Asakusa stations, each about 5 minutes on foot; follow the exits marked &ldquo;Kaminarimon&rdquo;. From Tokyo Station about 20 minutes via Kanda and the Ginza Line.</li>
<li><strong>The view:</strong> the tourist centre opposite the Kaminarimon has a free 8th-floor terrace over Asakusa and TOKYO SKYTREE, open 9:00 to 22:00.</li>
<li><strong>This winter:</strong> the Hagoita Market 17 to 19 December 2026, the midnight bell on New Year&rsquo;s Eve, New Year prayers 1 to 7 January, Setsubun in early February.</li>
<li><strong>Luggage:</strong> the tourist centre stopped storing suitcases on 31 March 2026; come without large bags.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From Senso-ji, Asakusa Shrine, Taito City, GO TOKYO, JNTO and the operators&rsquo; own pages, checked 5 Dec 2026.</p>
</div>"""

SENSOJI = """<h2 id="sensoji">Senso-ji: the gates, the hall and the pagoda</h2>
<p>Senso-ji is &ldquo;the oldest temple in Tokyo&rdquo;, the temple says, founded in 628, and it &ldquo;draws 30 million worshippers every year&rdquo;. Its name is read Sensoji, the temple adds, not Asakusa-dera. From the street you walk through it in this order:</p>
<ul>
<li><strong>Kaminarimon:</strong> the main outer gate, formally Furaijin-mon, after the gods of wind and thunder on either side. Its red lantern is 3.9 m tall, 3.3 m wide and about 700 kg, with a carved dragon underneath; the gate was rebuilt in 1960. On the back stand two water gods, the goddess Kinryu and the god Tenryu.</li>
<li><strong>Nakamise:</strong> the main approach, about 250 m of red shops on both sides from the Kaminarimon to the Hozomon, about 90 shops in all. It is one of the oldest shopping streets in Japan, the temple says, dating from about 1685.</li>
<li><strong>Hozomon:</strong> the temple&rsquo;s main gate, also called the Nio-mon after its two guardian statues. Its lantern is 3.75 m tall and about 450 kg. It also stores sutras and temple treasures, hence the name, &ldquo;treasure-house gate&rdquo;; rebuilt in 1964.</li>
<li><strong>Main Hall:</strong> destroyed in the air raid of 10 March 1945 and rebuilt in 1958, with a steeply sloping roof. The principal image sits in a small shrine in the inner sanctum and is never shown.</li>
<li><strong>Five-Storied Pagoda:</strong> first built in 942, burned in 1945 and rebuilt in 1973; it holds Buddha&rsquo;s ashes, a gift from a royal temple in Sri Lanka. You see it from the grounds; no official page says it can be entered.</li>
<li><strong>Niten-mon:</strong> the east gate, built in 1649, an Important Cultural Property.</li>
<li><strong>The time bell:</strong> on Bentenyama, recast in 1692; locals came to call it &ldquo;the time bell&rdquo;. It is the bell rung at midnight on New Year&rsquo;s Eve.</li>
<li><strong>Denbo-in garden:</strong> a National Place of Scenic Beauty, closed to the public apart from special openings at irregular times; none is announced now.</li>
</ul>
""" + sources(["sensoji", "nakamise", "gotokyo"])

HOURS = """<h2 id="hours">Opening hours and the evening lights</h2>
<ul>
<li><strong>Main Hall:</strong> 6:30 to 17:00 from October to March; from April it opens at 6:00. For the other halls, the temple says to ask.</li>
<li><strong>Lights:</strong> the Main Hall, the pagoda, the Hozomon and the Kaminarimon are lit every day from sunset until about 23:00. Sunset in Tokyo is around 16:30 in December and January, so the lights come on early.</li>
<li><strong>At night:</strong> the halls close at 17:00 and no official page says the grounds are open all night; the buildings are lit until about 23:00. JNTO says the shops of Nakamise close around 5 p.m.</li>
<li><strong>Entry:</strong> no fee for the grounds or the Main Hall.</li>
<li><strong>13 December:</strong> the stand-in for the hidden image is shown once a year, at 14:00 in the Main Hall (Sunday 13 December 2026). On Saturday 12 December from 17:00 the yearly cleaning closes the inner sanctum to visitors.</li>
</ul>
""" + sources(["sensoji", "jnto"])

VISIT = """<h2 id="visit">Praying, the omikuji and manners</h2>
<ul>
<li><strong>The water first:</strong> the purification fountain is to the right in front of the Main Hall. The temple&rsquo;s steps: hold the ladle in your right hand and wash your left; switch and wash your right; pour water into your left hand to rinse your mouth, never touching the ladle with your lips; then tilt the ladle upright to rinse the handle.</li>
<li><strong>Praying:</strong> place your hands together and say &ldquo;Namu Kanzeon Bosatsu&rdquo;, the temple&rsquo;s English page says. Senso-ji is a temple, and its pages say nothing about clapping. GO TOKYO adds: burn some incense &ldquo;to heal what ails you&rdquo;.</li>
<li><strong>The omikuji (fortunes):</strong> shake a numbered stick from the canister and find the drawer with your number; the fortunes come with an English translation. Senso-ji&rsquo;s are the old &ldquo;Kannon hundred lots&rdquo;, so bad-luck draws are common, as they always were. Put the stick back in its container. If you draw bad luck, tie the paper at the place set aside in the grounds. It costs a small offering.</li>
<li><strong>Temple stamps:</strong> the goshuin office is in Yogodo Hall on the west side of the grounds.</li>
<li><strong>Taito City&rsquo;s manners for visitors:</strong> take your rubbish with you or use the bins, do not block the way, do not touch goods with hands you have eaten with, smoke only in the marked areas, take care with large bags, think of others when filming, and keep quiet at night. Taito City&rsquo;s staff hand out take-home rubbish bags and patrol Asakusa with bins, because litter from visitors is a problem.</li>
<li><strong>Eating on Nakamise:</strong> none of the temple, the street&rsquo;s association or the city forbids it in words; just follow the city&rsquo;s two points above about hands and rubbish.</li>
<li><strong>Photos:</strong> we found no rule on Senso-ji&rsquo;s pages about photos inside the Main Hall; be considerate of people praying.</li>
</ul>
""" + sources(["sensoji", "gotokyo", "taito"])

SHRINE = """<h2 id="shrine">Asakusa Shrine</h2>
<ul>
<li><strong>What:</strong> the shrine next to the Main Hall honours the three men linked to the temple&rsquo;s founding in 628, so locals call it &ldquo;Sanja-sama&rdquo;, the three shrines. Its hall, given by the shogun Tokugawa Iemitsu in 1649, is an Important Cultural Property.</li>
<li><strong>Office hours:</strong> weekdays 9:00 to 16:00, weekends and holidays 9:00 to 16:30.</li>
<li><strong>Its year:</strong> on 31 December the year-end purification at 15:00 and the New Year&rsquo;s Eve rite at 22:00; on 1 January a New Year rite at 11:00; on 3 February the Setsubun rite at 14:30, which visitors may attend.</li>
<li><strong>No parking</strong> for visitors, and cars cannot come in from the Senso-ji side.</li>
</ul>
""" + sources(["shrine", "sensoji"])

WINTER = """<h2 id="winter">This winter: Hagoita Market, New Year, Setsubun</h2>
<h3>Hagoita Market, 17 to 19 December 2026</h3>
<ul>
<li><strong>What:</strong> the year-end market of decorated battledores (hagoita), with dozens of stalls in the grounds near the halls and gates; it has a history of around 360 years, GO TOKYO says, and in 2026 it was made an Intangible Folk Cultural Property of Taito City.</li>
<li><strong>When:</strong> 17 to 19 December 2026, all day each day; GO TOKYO gives 9:00 to 19:30, to 19:00 on the last day, with craft workshops and a taiko performance.</li>
<li><strong>18 December</strong> is the last Kannon fair day of the year and &ldquo;especially crowded&rdquo;, the temple says.</li>
</ul>
<h3>New Year 2026/27</h3>
<div class="ps-warn"><strong class="h">New Year hours not published yet</strong>
<p>On 5 December 2026 Senso-ji had not posted its Main Hall hours or any crowd measures for New Year 2026/27. Check the temple&rsquo;s site in late December.</p></div>
<ul>
<li><strong>New Year&rsquo;s Eve:</strong> after dusk the grounds slowly fill with people waiting for midnight. At midnight the bell on Bentenyama is struck: three strokes, then 108 by members of the temple&rsquo;s bell association, about 40 minutes in all.</li>
<li><strong>New Year prayers:</strong> the New Year service runs from New Year&rsquo;s Eve to 6 January, and special prayers from 1 to 7 January, every 30 minutes or hour from midnight on 1 January until near closing.</li>
<li><strong>New Year stamps:</strong> a New Year-only goshuin for 2027 with the sheep of the zodiac in cut paper, in limited numbers, and a 2027 zodiac charm.</li>
<li><strong>Trains:</strong> we could not read the subway and Tobu plans for New Year&rsquo;s Eve; check the operators before you go.</li>
</ul>
<h3>Setsubun (early February)</h3>
<ul>
<li>Senso-ji held Setsubun on a large scale first in Edo. People born in the year&rsquo;s zodiac sign walk from Denbo-in to the Main Hall and throw beans from a stage east of it. Since there are no demons near Kannon, the call is not &ldquo;Demons out&rdquo; but &ldquo;Long life, welcome good fortune&rdquo;. Lucky beans are given to those who want them.</li>
<li>The 2027 times are not announced. In 2026 the parades started at around 11:30 and 13:30 and the bean-throwing at around 16:00.</li>
</ul>
""" + sources(["sensoji", "gotokyo", "shrine"])

SPRING = """<h2 id="spring">Spring 2027: cherries and the Sanja Matsuri</h2>
<ul>
<li><strong>Sumida Park:</strong> a few minutes&rsquo; walk from Asakusa Station along the river, about 510 cherry trees, lit at night and &ldquo;especially crowded&rdquo; during the festival, GO TOKYO says. You can also see them from the waterbus. Our <a href="/blog/japan-cherry-blossoms-2027?src=__SRCQ__">cherry blossom guide for 2027</a> has the average bloom dates for Tokyo.</li>
<li><strong>At Senso-ji:</strong> on 18 March the Golden Dragon dance, on 8 April the Hana Matsuri (Buddha&rsquo;s birthday), and the White Heron dance on the second Sunday of April.</li>
<li><strong>Sanja Matsuri, 14 to 16 May 2027:</strong> from Asakusa Shrine&rsquo;s own schedule, which says it may change. Friday 14 May at 13:00, the grand procession through the Kaminarimon and Nakamise to the shrine (cancelled in rain); Saturday 15 May from 12:00, about 100 neighbourhood mikoshi set off one by one from behind the Main Hall; Sunday 16 May at 7:00, the shrine&rsquo;s three main mikoshi leave the grounds. On that last morning, JNTO says, spectators are not allowed through Senso-ji&rsquo;s gates for safety.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["gotokyo", "sensoji", "shrine", "jnto"])

CROWDS = """<h2 id="crowds">When it is quieter</h2>
<ul>
<li><strong>Busiest:</strong> 18 December, New Year&rsquo;s Eve after dusk, New Year&rsquo;s Day prayers, and Sumida Park during the cherry blossom festival.</li>
<li><strong>Evening:</strong> after the shops close around 5 p.m., JNTO suggests the lit main hall and pagoda &ldquo;without the crowds&rdquo;, and the Asakusa Emaki, the yearly events painted on the closed shutters of Nakamise, stretching about 400 m.</li>
<li><strong>Early morning:</strong> the Main Hall opens at 6:30 in winter. No official page says mornings are quieter; that is our own suggestion.</li>
</ul>
""" + sources(["jnto", "sensoji", "gotokyo"])

STATIONS = """<h2 id="stations">Which station and exit</h2>
<p>Four stations are called Asakusa, and each is about 5 minutes on foot from Senso-ji. GO TOKYO&rsquo;s tip: &ldquo;navigating the station can be tricky&rdquo;, so look for exits marked &ldquo;Kaminarimon&rdquo;.</p>
<ul>
<li><strong>Tokyo Metro Ginza Line:</strong> exit 2 is 1 minute from the tourist centre, which faces the Kaminarimon. Exit 5 for the Sumida River Walk (7 minutes) and the Nitenmon water-bus pier (8 minutes).</li>
<li><strong>Toei Asakusa Line:</strong> exit A4, 5 minutes to Senso-ji and 2 to the tourist centre; exit A3 for the Nitenmon pier (10 minutes).</li>
<li><strong>Tobu Skytree Line:</strong> the North Exit for the Sumida River Walk (3 minutes) and the Nitenmon pier (8 minutes). The station&rsquo;s Ekimise has restaurants and souvenir shops, GO TOKYO says.</li>
<li><strong>Tsukuba Express:</strong> a separate station further west. Exit A1 for Senso-ji and Kokusai-dori, exit A2 for Kappabashi. It lists escalators, lifts and a multi-function toilet.</li>
<li><strong>Not checked:</strong> Tokyo Metro&rsquo;s, Toei&rsquo;s and Tobu&rsquo;s own station pages did not open for us, so we have no lifts or lockers for those three stations.</li>
</ul>
""" + sources(["gotokyo", "taito", "trains", "mizube"])

GETTING = """<h2 id="getting-there">Getting there</h2>
<ul>
<li><strong>From Tokyo Station:</strong> the JR Yamanote Line to Kanda, then the Ginza Line, about 20 minutes (GO TOKYO).</li>
<li><strong>From Shinjuku:</strong> the JR Chuo Line to Kanda, then the Ginza Line, about 35 minutes (GO TOKYO).</li>
<li><strong>From Ueno:</strong> the Ginza Line runs straight to Asakusa. We did not find an official time.</li>
<li><strong>From Haneda:</strong> Keikyu gives about 40 minutes to Asakusa, and some trains run straight through onto the Toei Asakusa Line; GO TOKYO says about 50 minutes.</li>
<li><strong>From Narita:</strong> about 50 to 85 minutes depending on the train. Keisei gives 50 minutes from Terminal 2&middot;3 on its Access Express through onto the Toei Asakusa Line, not counting changes; JNTO says about 75 minutes.</li>
<li><strong>On to TOKYO SKYTREE:</strong> Tobu from Asakusa, about 3 minutes, or on foot over the Sumida River Walk (below).</li>
<li><strong>On to Nikko:</strong> Tobu&rsquo;s limited expresses leave from Asakusa; our <a href="/blog/nikko-day-trip?src=__SRCQ__">Nikko day trip</a> has the times.</li>
<li><strong>Last trains:</strong> we could not read the last trains from Asakusa on any official page.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["gotokyo", "trains", "jnto"])

TIC = """<h2 id="tic">The tourist centre and its free terrace</h2>
<p>The Asakusa Culture Tourist Information Center is Taito City&rsquo;s own, right across the road from the Kaminarimon (2-18-9 Kaminarimon). It is open every day, apart from maintenance days.</p>
<ul>
<li><strong>8th floor:</strong> an observation terrace with a free view over Asakusa and TOKYO SKYTREE, 9:00 to 22:00, and a cafe to 20:00.</li>
<li><strong>1st floor:</strong> information in Japanese, English, Chinese and Korean, currency exchange, pocket Wi-Fi rental, theatre tickets, wheelchair and pushchair loans and an accessible toilet.</li>
<li><strong>2nd floor:</strong> phone power banks, sockets and a nursing room. <strong>6th floor:</strong> seats where you may rest and eat a packed lunch (not during events).</li>
<li><strong>Toilets</strong> in the basement, free Wi-Fi on all floors, most floors 9:00 to 20:00.</li>
<li><strong>No luggage:</strong> its suitcase storage ended on 31 March 2026, Taito City says, because suitcases add to the crowding in the streets.</li>
</ul>
""" + sources(["taito", "gotokyo"])

RIVER = """<h2 id="river">To TOKYO SKYTREE on foot, and the boats</h2>
<ul>
<li><strong>Sumida River Walk:</strong> open 7:00 to 22:00, a 160 m footbridge beside the railway with a glass floor over the river, &ldquo;the fastest way&rdquo; on foot from the Senso-ji area to TOKYO SKYTREE TOWN, GO TOKYO says. At sunset the bridge and the tower light up together. Under the tracks beyond it is TOKYO mizumachi, with shops and cafes that keep their own hours. We found no official walking time to the tower.</li>
<li><strong>Tokyo Cruise from the Asakusa pier</strong> (1 minute from the Ginza Line and Tobu stations): boats to Hama-rikyu (getting off only, the garden entry is included; about 35 minutes), Hinode Pier (about 40 minutes) and Odaiba Marine Park (50 to 65 minutes, depending on the boat). In December and January boats to Hinode Pier leave at 11:40, 14:20 and 15:55 on most days. Book online until 17:00 the day before, except Hama-rikyu, which is tickets from the machines at the pier only. Check the day&rsquo;s service status, as some sailings skip set days.</li>
<li><strong>Tokyo Mizube Line from Asakusa Nitenmon pier</strong> (8 minutes from Senso-ji&rsquo;s Niten-mon gate): to Ryogoku and Odaiba Marine Park under the bridges. Wednesday to Sunday, but no Wednesday sailings in December and January, and none from 30 December 2026 to 7 January 2027. Tickets on the web or same-day at the office until 5 minutes before departure; the Odaiba ticket office takes no cash.</li>
</ul>
""" + sources(["gotokyo", "cruise", "mizube"])

NEARBY = """<h2 id="nearby">Kappabashi, Hanayashiki and Rokku</h2>
<ul>
<li><strong>Kappabashi:</strong> the kitchenware street, about 160 shops selling knives, lacquerware, food samples and pro cooking gear, and almost all of them sell to anyone. 5 minutes from Tawaramachi (Ginza Line) or the Tsukuba Express (exit A2), about 15 from Ueno. Most shops open on Saturdays and about 30% on Sundays; GO TOKYO gives 10:00 to 17:00, varying by shop.</li>
<li><strong>Hanayashiki:</strong> Japan&rsquo;s oldest amusement park, opened as a flower garden in 1853. 10:00 to 18:00, varying by season and weather, last entry 30 minutes before closing; its closed days are on its calendar. A fee.</li>
<li><strong>Rokku Broadway:</strong> once Japan&rsquo;s best-known theatre street, now about 300 m of restaurants and theatres; Asakusa Engei Hall puts on rakugo, in Japanese only.</li>
<li><strong>Azuma-bashi:</strong> the bridge for a view of TOKYO SKYTREE across the river.</li>
</ul>
""" + sources(["kappabashi", "gotokyo", "hanayashiki", "trains"])

LUGGAGE = """<h2 id="luggage">Toilets, lifts and luggage</h2>
<ul>
<li><strong>Toilets at Senso-ji:</strong> multi-purpose toilets to the right of the Hozomon and behind the Main Hall. <strong>Lift:</strong> to the left of the Main Hall.</li>
<li><strong>The tourist centre:</strong> toilets in the basement, accessible toilets on the 1st and 7th floors, 9:00 to 20:00. Taito City&rsquo;s map of toilets and smoking areas is on its tourism site.</li>
<li><strong>Luggage:</strong> the tourist centre no longer stores suitcases (since 31 March 2026), and we did not find an official list of coin lockers at the Asakusa stations. Leave large bags at your hotel.</li>
</ul>
""" + sources(["sensoji", "taito"])

WEATHER = """<h2 id="weather">Weather and daylight</h2>
<ul>
<li><strong>Tokyo</strong> (Japan Meteorological Agency normals, 1991 to 2020): December highs of 12.0&deg;C and lows of 3.8&deg;C; January 9.8&deg;C and 1.2&deg;C; February 10.9&deg;C and 2.1&deg;C; March 14.2&deg;C and 5.0&deg;C; April 19.4&deg;C and 9.8&deg;C. Snow falls on about 3 days in January and 3 to 4 in February.</li>
<li><strong>Sunset in Tokyo:</strong> 16:28 on 1 December 2026, 16:38 on 1 January 2027, 17:08 on 1 February, 17:36 on 1 March and 18:02 on 1 April. The temple&rsquo;s lights come on at sunset.</li>
</ul>
""" + sources(["jma"])

EXAMPLE = """<h2 id="example-day">An example day</h2>
<p>Our own suggestion, built from the hours above.</p>
<ol>
<li><strong>Early:</strong> through the Kaminarimon, along Nakamise and the Hozomon to the Main Hall, open from 6:30 in winter. Then the purification fountain, the pagoda and an omikuji.</li>
<li><strong>Next:</strong> Asakusa Shrine beside the Main Hall, and out by the Niten-mon gate.</li>
<li><strong>From 9:00:</strong> the free terrace on the 8th floor of the tourist centre, opposite the Kaminarimon.</li>
<li><strong>Late morning:</strong> Kappabashi, if it is not a Sunday, when most shops are shut.</li>
<li><strong>Afternoon:</strong> the Sumida River Walk to TOKYO mizumachi and TOKYO SKYTREE, or a boat from the Asakusa pier.</li>
<li><strong>After dark:</strong> back to Senso-ji, lit until about 23:00, and the painted shutters of Nakamise.</li>
</ol>
"""

HELP = """<h2 id="help">Help on the spot</h2>
<ul>
<li><strong>Emergencies:</strong> police <a href="tel:110">110</a>; fire and ambulance <a href="tel:119">119</a>. The Japan Visitor Hotline, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day in English, Chinese and Korean.</li>
<li><strong>Senso-ji:</strong> <a href="tel:+81338420181">03-3842-0181</a> (9:00 to 16:30, not on Sundays or holidays). <strong>Asakusa Culture Tourist Information Center:</strong> <a href="tel:+81338425566">03-3842-5566</a>. <strong>Asakusa Shrine:</strong> <a href="tel:+81338443183">03-3844-3183</a> (its number since 1 July 2026).</li>
</ul>
"""

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Our <a href="/blog/ueno-station-guide?src=__SRCQ__">Ueno Station guide</a> and <a href="/blog/tokyo-station-guide?src=__SRCQ__">Tokyo Station guide</a> have the exits and the lines for the way there. For the whole trip, our <a href="/blog/japan-itinerary-10-14-days?src=__SRCQ__">Japan itinerary for 10 and 14 days</a> and our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a>, which itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

_PG = ("<a class=\"ps-btn2\" href=\"/%s-pocket?src=__SRCQ__\" onclick=\"try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}\" "
       "style=\"display:inline-block;text-decoration:none;margin:0 8px 8px 0;\">%s</a>")
SAVE_BOX = ("""<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">Pocket Guides for the way there: no app, works offline</h3>
<p>The Ginza Line runs from Ueno to Asakusa, and many trips start at Tokyo Station. Each Pocket Guide has the exits, the platforms, lockers and help on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p>""" + "\\n".join(_PG % (k, n) for k, n in (("ueno", "Ueno Station Pocket Guide"), ("tokyo", "Tokyo Station Pocket Guide"))) + """</p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""").replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 5 December 2026 against Senso-ji, Asakusa Shrine, Taito City, GO TOKYO, JNTO, the Nakamise and Kappabashi associations, Hanayashiki, the Tsukuba Express, Keisei, Keikyu, Tokyo Cruise, the Tokyo Mizube Line, the Japan Meteorological Agency and the National Astronomical Observatory of Japan. The example day and the early-morning tip are our own. There are no prices on this page. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>5 Dec 2026:</strong> first version.</li>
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
    + _card("Ueno Station Guide", "The exits, the Ginza Line, the Skyliner to Narita, lockers and help.", "/blog/ueno-station-guide", "Station Guide")
    + _card("Tokyo Station Guide", "Which side, which exit, the bullet trains and the lines to the rest of Tokyo.", "/blog/tokyo-station-guide", "Station Guide")
    + _card("Nikko Day Trip", "The shrines, the Tobu trains from Asakusa and the winter buses.", "/blog/nikko-day-trip", "Day Trip")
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




GYG_Q = "asakusa senso-ji"   # widget results checked 5 Dec 2026: Asakusa and Senso-ji walking tours in Tokyo ("asakusa" alone showed an airport transfer and a sushi class)
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Asakusa and Senso-ji tours")
           .replace("__BLURB__", "Guided walks by day and by night, as listed by our partner. Check what is included, the meeting point and the cancellation terms before you book.")
           .replace("__MORE__", "See more Asakusa and Senso-ji tours")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w140's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Kimono rental in Asakusa", "asakusa kimono"),       # checked 5 Dec 2026: kimono rental in Asakusa
             ("Sumida River cruises", "sumida river cruise")]      # checked 5 Dec 2026: Sumida River cruises in Tokyo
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
    '<p>Senso-ji is Tokyo&rsquo;s oldest temple, and Asakusa, the old town round it, is where many visitors start. '
    'This guide puts the official answers in one place: when the halls open and the lights come on, which of the four Asakusa stations and exits to use, '
    'what is on this winter and next spring, the free view from the tourist centre, the river walk to TOKYO SKYTREE, and the manners Taito City asks of visitors.</p>',
    toc_html,
    QUICK,
    SENSOJI,
    HOURS,
    VISIT,
    GYG_BOX,
    GYG_PICKS_ROW,
    SHRINE,
    WINTER,
    SPRING,
    CROWDS,
    STATIONS,
    GETTING,
    TIC,
    RIVER,
    NEARBY,
    LUGGAGE,
    WEATHER,
    EXAMPLE,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>A day out from Asakusa?</strong> Tobu&rsquo;s limited expresses to Nikko leave from Asakusa: see our <a href="/blog/nikko-day-trip">Nikko day trip</a>. '
    'Our <a href="/japan">Japan hub</a> has the rest of Japan.\n</div>',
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "asakusa-kaminarimon", 5 Dec 2026)
    __import__("hero_scene").scene("asakusa-kaminarimon"),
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
if "data-ps-placement=\"pickups-japan\"" in page or re.search(r'"airalo-japan(?:-\d+gb)?"', page):
    die("placement id rename failed")

# GA4 click names for the Sakura and Japan Bullet Train partner links (idempotent)
for _dom, _nm in (("p.sakuramobile.jp", "Sakura_Mobile"), ("japan-bullettrain.com", "Japan_Bullet_Train"), ("klook.tpo.lu", "Klook")):
    if "'%s'" % _dom not in page:
        page = page.replace("'klook.tpx.li': 'Klook',", "'%s': '%s',\n        'klook.tpx.li': 'Klook'," % (_dom, _nm), 1)
    if "'%s'" % _dom not in page:
        die("could not add %s to the affiliate click map" % _dom)




_vis = re.sub(r"<script[^>]*>.*?</script>", "", BODY, flags=re.S)
_vis = re.sub(r"<style[^>]*>.*?</style>", "", _vis, flags=re.S)
for _bad in ("Fushimi", "Arashiyama", "Kyoto Station", "Tenryu-ji", "Sagano"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the Asakusa article: %r" % _bad)
# no prices in our own words (owner's rule): none at all on this page
if "ps-fare" in _vis:
    die("a fare span on the Asakusa page")
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text)
if _yen:
    die("a price in the body copy: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the note's facts: said, not guessed
for _need in ("6:30 to 17:00", "about 23:00", "3.9 m", "about 700 kg", "about 250 m", "about 90 shops", "1958", "1973",
              "628", "Namu Kanzeon Bosatsu", "14:00", "17 to 19 December 2026", "9:00 to 19:30", "about 40 minutes",
              "1 to 7 January", "14 to 16 May 2027", "9:00 to 22:00", "31 March 2026", "exit A1", "exit 2", "exit A4",
              "Kaminarimon", "about 20 minutes", "about 50 to 85 minutes", "7:00 to 22:00", "160 m", "about 160 shops",
              "1853", "16:28", "12.0", "30 December 2026 to 7 January 2027", "about 510"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# not verified or prices kept off the page (asakusa-sources.md "Prices" and "Not verified")
for _w in ("open 24 hours", "24 hours a day at", "enter the pagoda", "banned", "rickshaw", "Hoppy", "1,290", "1,276",
           "4,600", "1,600", "1,180", "2,000", "1,000", "minutes from Ueno", "last train from Asakusa leaves",
           "No photos", "photos are not allowed", "lockers at Asakusa Station are", "iconic", "hidden gem", "must-see"):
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
for _p in ("ueno-pocket.html", "tokyo-pocket.html", "japan.html", "japan-budget.html",
           "blog/ueno-station-guide.html", "blog/tokyo-station-guide.html", "blog/nikko-day-trip.html",
           "blog/japan-cherry-blossoms-2027.html", "blog/japan-itinerary-10-14-days.html", "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/fushimi-inari-arashiyama" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Fushimi Inari card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Asakusa and Senso-ji: title card with a red gate and its big lantern" width="680" height="340" loading="lazy">\n'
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
    """A dark title card in the style of the other route cards: the name, a red gate and its big lantern."""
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
    d.text((44 * S, 62 * S), "Asakusa", font=ImageFont.truetype(fb, 44 * S), fill=(255, 255, 255))
    d.text((44 * S, 118 * S), "& Senso-ji", font=ImageFont.truetype(fb, 36 * S), fill=(255, 255, 255))
    d.text((46 * S, 178 * S), "Tokyo's oldest temple", font=ImageFont.truetype(fb, 22 * S), fill=(255, 214, 190))
    d.text((46 * S, 220 * S), "Hours, exits, winter events", font=ImageFont.truetype(fr, 19 * S), fill=(230, 214, 205))

    d.polygon(((440 * S, 96 * S), (660 * S, 96 * S), (640 * S, 70 * S), (460 * S, 70 * S)), fill=(40, 30, 36))      # gate roof
    d.rectangle((452 * S, 96 * S, 648 * S, 108 * S), fill=(150, 36, 30))
    for x in (466, 498, 590, 622):                                                                                    # pillars
        d.rectangle((x * S, 108 * S, (x + 14) * S, 330 * S), fill=(196, 48, 36))
    d.rectangle((452 * S, 300 * S, 648 * S, 312 * S), fill=(120, 30, 26))
    d.ellipse((520 * S, 124 * S, 580 * S, 232 * S), fill=(214, 52, 38))                                               # lantern
    d.rectangle((516 * S, 118 * S, 584 * S, 130 * S), fill=(40, 30, 36))
    d.rectangle((516 * S, 226 * S, 584 * S, 238 * S), fill=(40, 30, 36))
    for y in (150, 172, 194):
        d.line(((524 * S, y * S), (576 * S, y * S)), fill=(170, 36, 30), width=2 * S)
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-asakusa-link): a sentence at the end of the Ueno Station guide's Ginza and Hibiya "Lines"
#      line and one at the end of the Tokyo Station guide's Yamanote Line line. Checked before anything is written.
LINK_A = '<a href="/blog/asakusa-senso-ji?src=%s" style="color:#00C9A7;text-decoration:underline;">%s</a>'
_UEN = "Ginza Line (G16) and Hibiya Line (H18). Tokyo Metro lists transfers to JR East and to Keisei.</li>"
_TKY = "It links Tokyo Station with Hamamatsucho, where you change for the monorail to Haneda.</li>"
LINKS = [
    ("ueno-station-guide.html", _UEN,
     _UEN[:-5] + ' <span class="ps-asakusa-link">The Ginza Line runs on to Asakusa; our ' + LINK_A % ("ueno_station", "Asakusa and Senso-ji guide") + " has the exits there.</span></li>"),
    ("tokyo-station-guide.html", _TKY,
     _TKY[:-5] + ' <span class="ps-asakusa-link">For Asakusa, change at Kanda for the Ginza Line, about 20 minutes in all; see our ' + LINK_A % ("tokyo_station", "Asakusa and Senso-ji guide") + ".</span></li>"),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-asakusa-link" in _txt:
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
    changed.append(_f + " (link to the Asakusa and Senso-ji article)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
