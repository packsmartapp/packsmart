#!/usr/bin/env python3
"""
w156: new page /blog/japan-cherry-blossoms-2027 (5 Dec 2026, owner's go-ahead: "yes, start with the cherry blossoms
2027", the next page after Himeji). Cherry blossoms in Japan in 2027: when they usually open and reach full bloom in 14
cities (the Japan Meteorological Agency's 1991-2020 normals) with last year's dates beside them, what "first bloom" and
"full bloom" mean, why the JMA no longer forecasts and where the 2027 forecast will appear, the places to see them in
Tokyo, Kyoto, Osaka, Nara and Yoshino, the north in late April and May (Hirosaki, Hakodate, Matsumae) and the Chureito
Pagoda, with each place's own rules (booking, alcohol, sheets, one-way walking), hanami manners in official words,
spring weather and hay fever, and the 2027 holidays. An article without its own Pocket Guide: it points to the Tokyo,
Kyoto and Shin-Osaka and Osaka Pocket Guides. Built from the Himeji generator (w155): same template, helpers, TOC
tiles, FAQ, related posts and the one Sources list. Official sources are NAMED, never linked (D59).

Run from the repo root:  python3 tools/w156_cherry_blossoms_page.py   (right after w155 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (a quiet line under the hub's Plan cards, after the onsen
line), w75 (Packy, topic "japan", starters "sakura"), w76, w77, w79, w87, w92, w120 (the hanami tours row), w137, w97
and w72 (see CLAUDE.md). A card on /blog and a sitemap entry (this script). Links in (marker ps-sakura-link,
idempotent): a sentence after the Japan guide's "Cherry Blossoms (late March-April)" line and one at the end of the
Ueno Station guide's Ueno Park section.

Facts: ONLY from docs/research/cherry-blossom-sources.md (read 5 Dec 2026: the JMA's bloom tables, observation method,
2009 press release and climate normals, JNTO, the Cabinet Office's 2027 holidays, the Tokyo Bureau of Construction and
park association, Taito City, the Ministry of the Environment for Shinjuku Gyoen, Chiyoda City, Meguro City, Kyoto City
and the Kyoto City Tourism Association, Daigoji, the Japan Mint, Osaka Castle Park, the Yoshino Visitors Bureau, the
Hirosaki Tourism and Convention Association, Hakodate City, Matsumae Town and Fujiyoshida's tourism guide) and the notes
it points to (ueno, kyoto-sights, nara, himeji, kanazawa, dazaifu, kamakura, fuji). The note's "Not verified" list is
obeyed: no 2027 dates except Hirosaki's festival and Yoshino's traffic season, no forecaster's numbers, nothing on the
Expo '70 park (search excerpts only), no Shinjuku Gyoen bag checks, no alcohol rule where none was read, no tree counts
for Meguro, Goryokaku, Matsumae, Nara Park or Yoshino, no Mint entry fee either way. 2026 is said to have been early.
Body copy carries no prices (Shinjuku Gyoen, Daigoji and the Nishinomaru night viewing are "a fee"; Packy only).
Partner names never appear in our own words (D47).

Partner blocks (no Klook, no Booking.com, no luggage storage, no transfer box, no car rental): a tours box with a search
for "cherry blossom japan" (placement gyg-japan-cherry-blossoms-2027, cmp ps-japan-cherry-blossoms-2027; the widget's
results checked 5 Dec 2026: Tokyo cherry blossom walking tours, the Kawazu festival) after the Tokyo section, and a row
of two targeted searches under it (placement gyg-japan-cherry-blossoms-2027-picks, cmp -1 and -2; checked: Tokyo cherry
blossom walks with a boat ride, Kyoto cherry blossom tours); the hanami tours row from w120 before the Kyoto section;
the eSIM tiles copied from the Japan guide (placement airalo-japan-cherry-blossoms-2027) before "Plan the trip".
SafetyWing from w64.

Hero: a river at dusk lined with cherry trees in full bloom, paper lanterns, a small red footbridge, a pagoda on the
hill, petals falling, no people (tools/hero_scene.py, kind "sakura-river"). The blog card image
public/images/japan-cherry-blossoms-2027-card-680.webp is drawn here with Pillow (title, a cherry tree and petals); an
existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/japan-cherry-blossoms-2027.html from the site template plus new body content.
  2. Makes public/images/japan-cherry-blossoms-2027-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Himeji card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the links (marker ps-sakura-link) in the Japan guide and the Ueno Station guide.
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
SLUG = "japan-cherry-blossoms-2027"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-05"
READ_MIN = 12   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_sakura"   # ?src= on our own links from this page

TITLE = "Cherry Blossom Season in Japan 2027: Dates by City and Where to See Them | PackSmart Blog"
H1 = "Cherry Blossom Season in Japan 2027: Dates by City"
DESC = ("Japan cherry blossoms 2027: the usual first and full bloom dates in 14 cities, when the forecast comes out, and "
        "where to see them, with each park's rules.")
KEYWORDS = ("Japan cherry blossom 2027, cherry blossom forecast 2027, sakura season Japan, when do cherry blossoms bloom "
            "in Tokyo, Kyoto cherry blossoms, Osaka cherry blossoms, hanami rules, Shinjuku Gyoen booking, Hirosaki "
            "Sakura Festival 2027, Japan Mint Sakura no Torinuke")
CARD_IMG = "japan-cherry-blossoms-2027-card-680.webp"
CARD_TEXT = ("The usual bloom dates in 14 cities from the Japan Meteorological Agency, when the 2027 forecast comes out, "
             "and where to see them, with each place's rules.")

if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 5 December 2026; the URLs are in
#      docs/research/snow-festival-sources.md.
CHECKED = "Checked 5 December 2026."
SRC = {
    "jma": "Japan Meteorological Agency: the cherry blossom first-bloom and full-bloom tables, the observation method, the 2027 status page, the press release of 25 December 2009 and the climate normals",
    "jnto": "JNTO (Japan National Tourism Organization): the cherry blossom forecast page, the spring guide and its hanami manners story",
    "cao": "Cabinet Office: national holidays in 2027",
    "tokyo": "Tokyo Metropolitan Government Bureau of Construction and the Tokyo Metropolitan Park Association: Ueno Park and the cherry blossom notices",
    "taito": "Taito City: the Ueno Sakura Matsuri and the Sumida Park Sakura Matsuri",
    "gyoen": "Ministry of the Environment: Shinjuku Gyoen National Garden (rules, admission, cherry trees, access, the 2 March 2026 booking notice)",
    "chiyoda": "Chiyoda City and Visit Chiyoda: the Chiyoda Sakura Matsuri, Chidorigafuchi, the boats and the picnic rules",
    "meguro": "Meguro City: the mayor's messages and the city bulletin's requests for cherry blossom viewing",
    "kyoto": "Kyoto City and the Kyoto City Tourism Association: Maruyama Park, Arashiyama and the Philosopher's Path",
    "daigoji": "Daigoji official site",
    "mint": "Japan Mint: the Sakura no Torinuke pages, Q&A and 2026 booking rules",
    "osakajo": "Osaka Castle Park: the Osaka Castle Spring Festival 2026",
    "yoshino": "Yoshino Visitors Bureau: the cherry blossoms, access and the 2027 traffic notice",
    "hirosaki": "Hirosaki Tourism and Convention Association: the Hirosaki Sakura Matsuri",
    "hokkaido": "Hakodate City and Matsumae Town: Goryokaku, Hakodate Park and the Matsumae Sakura Matsuri",
    "fuji": "Fujiyoshida's official tourism guide: Arakurayama Sengen Park in cherry blossom season",
    "mofa": "Ministry of Foreign Affairs of Japan: Visa, Exemption of Visa (Short-Term Stay) and the JAPAN eVISA system (read 6 December 2026)",   # 7 Dec 2026: the visa check (w162)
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
    ("When is cherry blossom season in Japan in 2027?",
     "It moves north. On the Japan Meteorological Agency's 1991 to 2020 averages, the first blossoms open around 22 March "
     "in Fukuoka, 24 March in Tokyo, 26 March in Kyoto and 27 March in Osaka, then 8 April in Sendai, 22 April in Aomori "
     "and 1 May in Sapporo. Full bloom follows about a week later in the south and about 4 to 5 days later in the north."),
    ("When will the 2027 cherry blossom forecast come out?",
     "The Japan Meteorological Agency stopped forecasting in 2010 and now only reports the real dates. JNTO publishes a "
     "forecast from the Japan Weather Association each spring; on 5 December 2026 its page still showed 2026."),
    ("What were the dates in 2026?",
     "Tokyo's first bloom was on 19 March and full bloom on 28 March; Kyoto 23 and 30 March; Osaka 26 March and 3 April. "
     "2026 was early almost everywhere, so do not plan on it."),
    ("Do I need to book Shinjuku Gyoen for the cherry blossoms?",
     "Maybe. In 2026 the garden required online booking for 10:00 to 16:00 on the sakura weekends. It says it may do so "
     "again, mainly on weekends and holidays; check its site from early March."),
    ("Can I drink alcohol at hanami?",
     "It depends on the place. Alcohol may not be brought into Shinjuku Gyoen, and Meguro City asks people not to drink "
     "on the street by the Meguro River. Check each park's rules, and take your rubbish home."),
    ("Where can I see cherry blossoms in late April or May?",
     "In the north. The Hirosaki Sakura Matsuri runs from 16 April to 5 May 2027, and on average the blossoms open "
     "around 28 April in Hakodate and 1 May in Sapporo. Late double cherries bloom at Shinjuku Gyoen into late April."),
    ("When is Golden Week in 2027?",
     "Thursday 29 April, then Saturday 1 to Wednesday 5 May 2027; 30 April is a working day. 20 to 22 March 2027 is also "
     "a three-day weekend."),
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
    "about": [{"@type": "Thing", "name": "Cherry blossom season in Japan 2027"}, {"@type": "Place", "name": "Tokyo"},
              {"@type": "Place", "name": "Kyoto"}, {"@type": "Place", "name": "Osaka"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Cherry blossoms in Japan 2027", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: cherry blossoms in 2027"),
    ("visa", "Do you need a visa?"),
    ("when", "When they bloom: 14 cities"),
    ("forecast", "The 2027 forecast"),
    ("tokyo", "Tokyo"),
    ("kyoto", "Kyoto"),
    ("osaka", "Osaka"),
    ("nara", "Nara and Yoshino"),
    ("north", "Late April and May: the north"),
    ("fuji", "Mt Fuji and the Chureito Pagoda"),
    ("more", "More places in our guides"),
    ("manners", "Hanami rules and manners"),
    ("weather", "Weather, clothes and hay fever"),
    ("crowds", "Holidays and crowds in 2027"),
    ("help", "Help on the spot"),
    ("plan", "Plan the trip"),
    ("save-offline", "Pocket Guides for the way there"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "visa": "Visa", "when": "When", "forecast": "Forecast", "tokyo": "Tokyo", "kyoto": "Kyoto",
    "osaka": "Osaka", "nara": "Nara, Yoshino", "north": "The north", "fuji": "Mt Fuji", "more": "More places",
    "manners": "Rules", "weather": "Weather", "crowds": "Crowds", "help": "Help", "plan": "Plan",
    "save-offline": "Pocket Guides", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "2027 in brief"),
    ("when", "&#128197;", "When", "14 cities"),
    ("forecast", "&#128225;", "The forecast", "When it comes"),
    ("tokyo", "&#128508;", "Tokyo", "Parks, rules"),
    ("kyoto", "&#9961;&#65039;", "Kyoto", "Temples, parks"),
    ("osaka", "&#127983;", "Osaka", "Castle, the Mint"),
    ("north", "&#127800;", "Late April, May", "Hirosaki, Hokkaido"),
    ("manners", "&#129530;", "Hanami rules", "Alcohol, sheets"),
    ("crowds", "&#128101;", "Crowds", "2027 holidays"),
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
<h2>Quick answer: cherry blossoms in 2027</h2>
<ul>
<li><strong>When:</strong> on the Japan Meteorological Agency&rsquo;s 1991 to 2020 averages, the first blossoms open around 24 March in Tokyo, 26 March in Kyoto and 27 March in Osaka, with full bloom about a week later. The north follows: about 22 April in Aomori and 1 May in Sapporo.</li>
<li><strong>The 2027 dates:</strong> not fixed yet. The first private forecast (Japan Meteorological Corporation, 17 December 2026) puts Tokyo&rsquo;s first bloom around 19 March and Kyoto&rsquo;s and Osaka&rsquo;s around 24 March; forecasts change with the weather. The Japan Meteorological Agency no longer forecasts; JNTO posts a forecast each spring.</li>
<li><strong>Last year was early:</strong> in 2026 Tokyo opened on 19 March, five days before average (Japan Meteorological Agency), so allow for either.</li>
<li><strong>Book ahead:</strong> Shinjuku Gyoen may need booking on sakura weekends, and the Japan Mint&rsquo;s cherry walk in Osaka was booking only in 2026.</li>
<li><strong>Rules:</strong> no saving spots with an empty sheet, no alcohol at Shinjuku Gyoen, take your rubbish home.</li>
<li><strong>Later in spring:</strong> Hirosaki&rsquo;s festival runs from 16 April to 5 May 2027.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From the Japan Meteorological Agency, JNTO and the parks&rsquo; own pages, checked 5 Dec 2026.</p>
</div>"""

_ROWS = (("Fukuoka", "22 Mar", "31 Mar", "24 Mar", "3 Apr"), ("Kochi", "22 Mar", "30 Mar", "16 Mar", "31 Mar"),
         ("Tokyo", "24 Mar", "31 Mar", "19 Mar", "28 Mar"), ("Nagoya", "24 Mar", "2 Apr", "17 Mar", "30 Mar"),
         ("Hiroshima", "25 Mar", "3 Apr", "19 Mar", "30 Mar"), ("Kyoto", "26 Mar", "4 Apr", "23 Mar", "30 Mar"),
         ("Osaka", "27 Mar", "4 Apr", "26 Mar", "3 Apr"), ("Nara", "28 Mar", "4 Apr", "24 Mar", "31 Mar"),
         ("Kanazawa", "3 Apr", "8 Apr", "29 Mar", "3 Apr"), ("Sendai", "8 Apr", "13 Apr", "31 Mar", "4 Apr"),
         ("Nagano", "11 Apr", "16 Apr", "31 Mar", "6 Apr"), ("Aomori", "22 Apr", "26 Apr", "13 Apr", "16 Apr"),
         ("Hakodate", "28 Apr", "2 May", "18 Apr", "20 Apr"), ("Sapporo", "1 May", "6 May", "18 Apr", "24 Apr"))
# 7 Dec 2026 (owner: "the visa check box in the hub page can come here also"; readers from countries that need a visa
# must apply before the blossoms): empty ps-visa markers that w162 fills (article width, link to the visa page)
VISA = """<h2 id="visa">Do you need a visa?</h2>
<p>It depends on your passport. Japan&rsquo;s Ministry of Foreign Affairs lists 74 countries and regions whose citizens can visit for a short stay without a visa; everyone else needs one before travelling, and it cannot be obtained on arrival. Check yours here: it takes 10 seconds.</p>
<!-- ps-visa:start --><!-- ps-visa:end -->
""" + sources(["mofa"])

WHEN = ("""<h2 id="when">When they bloom: 14 cities</h2>
<p>The table gives the Japan Meteorological Agency&rsquo;s averages for 1991 to 2020, and the dates it recorded in 2026. Use the averages to plan and watch the forecast in the new year; 2026 was early almost everywhere.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>City</th><th>First bloom (average)</th><th>Full bloom (average)</th><th>First bloom 2026</th><th>Full bloom 2026</th></tr></thead>
<tbody>
""" + "".join("<tr><td><strong>%s</strong></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>\n" % r for r in _ROWS) + """</tbody></table></div>
<ul>
<li><strong>What the dates mean:</strong> &ldquo;first bloom&rdquo; is the first day five or six flowers are open on the city&rsquo;s sample tree; &ldquo;full bloom&rdquo; is the first day about 80% of its buds are open. The tree is mostly a Somei-yoshino; Tokyo&rsquo;s stands at Yasukuni Shrine.</li>
<li><strong>From first to full bloom:</strong> about 7 to 9 days from Fukuoka to Nara on these averages, and about 4 to 5 days in the north.</li>
<li><strong>The front:</strong> the Somei-yoshino opens in Kyushu, Shikoku, Kansai and Kanto in late March, reaches Hokuriku and southern Tohoku around 10 April, and northern Hokkaido in mid-May.</li>
<li><strong>Okinawa</strong> has a different tree, the hikanzakura, which opens in mid-January (Naha on average 16 January, full bloom 4 February).</li>
<li><strong>In 2026</strong> Sapporo opened 13 days and Nagano 11 days before average.</li>
</ul>
""") + sources(["jma", "jnto"])

FORECAST = """<h2 id="forecast">The 2027 forecast</h2>
<ul>
<li><strong>The Japan Meteorological Agency does not forecast.</strong> It forecast every spring from 1955 and stopped from 2010, it said in December 2009, because private forecasters offer the same; it still observes and reports the real dates.</li>
<li><strong>First private forecast:</strong> published 17 December 2026 by Japan Meteorological Corporation: Tokyo first bloom around 19 March and full bloom around 27 March, Kyoto and Osaka first bloom around 24 March. Forecasts are updated through the spring; its next is due on 5 January 2027.</li>
<li><strong>Its live page for 2027</strong> is already up, updated three times a day from December to June, with each city&rsquo;s average and last year&rsquo;s date until the first 2027 blossoms are seen.</li>
<li><strong>JNTO</strong> publishes a forecast each spring from the Japan Weather Association. On 5 December 2026 its page still showed 2026 and gave no date for 2027. Forecasts change with the weather.</li>
<li><strong>Tokyo&rsquo;s parks</strong> posted the bloom in eight stages, from &ldquo;not yet open&rdquo; to &ldquo;leaves&rdquo;, on weekdays from 13 March in 2026.</li>
<li><strong>Yoshino</strong> posted its own expected dates every Friday from 6 March in 2026.</li>
</ul>
""" + sources(["jma", "jnto", "tokyo", "yoshino"])

TOKYO = """<h2 id="tokyo">Tokyo</h2>
<h3>Ueno Park</h3>
<ul>
<li><strong>What:</strong> about 1,200 cherry trees, two minutes from JR Ueno; open 5:00 to 23:00, free. The cherries last about two months, from the early kanzakura to the Somei-yoshino, the park office says.</li>
<li><strong>Parties:</strong> in recent seasons sitting parties were allowed only in parts of the park, and the main Sakura-dori avenue was one way, for walking only. No drones.</li>
<li><strong>Ueno Sakura Matsuri:</strong> in 2026 from 14 March to 5 April, with paper lanterns lit along the avenue after dark. 2027 not announced. More in our <a href="/blog/ueno-station-guide?src=__SRCQ__#park">Ueno Station guide</a>.</li>
</ul>
<h3>Shinjuku Gyoen</h3>
<ul>
<li><strong>What:</strong> a national garden with about 900 cherry trees of about 70 kinds, so something is in bloom from January (kanzakura) to late April (kanzan). The Somei-yoshino, about 300 trees, bloom from late March to early April.</li>
<li><strong>Hours:</strong> 9:00 to 18:00 from 15 March (last entry 17:30). Usually closed on Mondays, but open every day from 25 March to 24 April. Admission is a fee; IC cards are accepted at the gate.</li>
<li><strong>Booking:</strong> in 2026 the garden required online booking for 10:00 to 16:00 on the sakura weekends; before 10:00 and after 16:00 no booking was needed. It says it may do so again, mainly at weekends and on holidays. Check its site from early March.</li>
<li><strong>Rules:</strong> no alcohol may be brought in, no smoking anywhere, no stoves, no tents, no climbing trees, no drones, no running in sakura season, and no taking a spot on the lawn or a bench for a long time.</li>
<li><strong>Gates:</strong> the Shinjuku Gate is 10 minutes from Shinjuku Station&rsquo;s South Exit and 5 from Shinjuku-sanchome; the Sendagaya Gate is 5 minutes from JR Sendagaya.</li>
</ul>
<h3>Chidorigafuchi</h3>
<ul>
<li><strong>What:</strong> a walk of about 700 m along the Imperial Palace moat, 5 minutes from Kudanshita Station (exit 2).</li>
<li><strong>At night:</strong> in 2026 lit from about 18:00 to 21:00, 26 March to 6 April. On light-up weekends walking is one way, as the police direct, and the Hanzomon-side entrance is closed. 2027 not announced.</li>
<li><strong>Boats:</strong> rowing boats for up to three, with timed tickets sold in advance and on the day in 2026; closed in rain or strong wind.</li>
<li><strong>Rules:</strong> sheets only in the marked parks, never left to save a place; no fires, generators or karaoke; take rubbish home; no drones without permission.</li>
</ul>
<h3>Meguro River</h3>
<ul>
<li><strong>Meguro City asks nine things:</strong> keep walking, one way; keep your voice down; avoid drinking or eating on the street; take your rubbish home; smoke only in marked places; no sheets or parties; stay out of the river and the planting; use the marked toilets; no viewing after the lanterns go off at 20:00.</li>
<li><strong>Don&rsquo;t stop on the bridges,</strong> the mayor asks: it causes crowds and accidents. Mornings are quieter, and Ikejiri-Ohashi and Meguro stations are alternatives to Naka-Meguro.</li>
</ul>
<h3>Sumida Park</h3>
<ul>
<li><strong>What:</strong> about 510 cherry trees by the Sumida River, 3 minutes from Asakusa Station (Ginza Line and Tobu); the Sumida Park Sakura Matsuri ran from 15 March to 5 April 2026.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["tokyo", "taito", "gyoen", "chiyoda", "meguro"])

KYOTO = """<h2 id="kyoto">Kyoto</h2>
<ul>
<li><strong>Maruyama Park:</strong> its weeping cherry, the second of its line, grown from the first tree&rsquo;s seed and over 90 years old, was lit from 18:00 to 22:00 from 24 March to 8 April 2026. Saving a spot with a blue sheet is banned, and the park asks you not to break branches or tie fortune papers to the trees. About 10 minutes on foot from Gion-Shijo Station. 2027 not announced.</li>
<li><strong>The Philosopher&rsquo;s Path:</strong> about 2 km of canal path between Ginkaku-ji and Nyakuoji, known across Japan for its cherry blossoms; free.</li>
<li><strong>Arashiyama:</strong> usually at its best in early April, seen across the Togetsukyo Bridge; JR Saga-Arashiyama or Randen Arashiyama Station. Many visitors, the tourism association says.</li>
<li><strong>Daigoji:</strong> called &ldquo;Daigo of the flowers&rdquo; since the Heian period; its cherries follow one another for about three weeks, ending with the great red weeping cherry at Sanboin. A spring fee applies from 20 March to the third Sunday of April, and the hours may change. The Hideyoshi hanami procession was cancelled in 2026; 2027 not announced. About 10 minutes on foot from Daigo Station (Tozai Line).</li>
</ul>
""" + sources(["kyoto", "daigoji"])

OSAKA = """<h2 id="osaka">Osaka</h2>
<ul>
<li><strong>The Japan Mint&rsquo;s cherry walk</strong> (Sakura no Torinuke): for one week when the late double cherries bloom, usually in early to mid-April, the Mint opens a path of about 560 m by the Okawa river, one way from the south gate (Temmabashi side). In 2026: 9 to 15 April, 331 trees of 140 kinds. The 2027 week is usually decided in mid-March.</li>
<li><strong>Booking:</strong> in 2026 entry was by online booking only, first come first served, in 30-minute slots, up to five people per booking; bookings opened on 18 March. Bags are checked; no eating or drinking and no smoking inside; no selfie sticks. Each entrance is about 15 minutes on foot from Temmabashi or Osaka-jo Kitazume Station. Weekday daytime is quietest.</li>
<li><strong>Osaka Castle Park, Nishinomaru Garden:</strong> about 300 Somei-yoshino and weeping cherries under the castle; in 2026 the garden opened at night, 9:00 to 21:00 from 20 March to 12 April, for a special fee. Barbecues are banned in the park all year except in a paid area. 2027 not announced.</li>
</ul>
""" + sources(["mint", "osakajo"])

NARA = """<h2 id="nara">Nara and Yoshino</h2>
<ul>
<li><strong>Nara Park:</strong> around the Ukimido pavilion the weeping cherries bloom in late March to early April, the mountain and Yoshino cherries in early April and the Nara double cherry in mid-April, the Nara City Tourism Association says. Our <a href="/blog/nara-day-trip?src=__SRCQ__">Nara day trip guide</a> has the trains.</li>
<li><strong>Yoshino:</strong> a mountain of cherries in four areas, Shimo-senbon, Naka-senbon, Kami-senbon and Oku-senbon, reached from Kintetsu Yoshino Station. In 2026 the ropeway and temporary buses ran from 20 March and the lower and upper areas were lit from 18:00 to 22:00 until 19 April.</li>
<li><strong>Driving to Yoshino:</strong> the 2027 traffic season runs from 20 March to 10 May; at peak times cars can be stopped from entering the mountain, the local traffic council says, so it asks visitors to come by train or on a tour. Coin lockers are only at Yoshino Station, and few.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["yoshino"])

NORTH = """<h2 id="north">Late April and May: the north</h2>
<ul>
<li><strong>Hirosaki Park:</strong> about 2,600 cherry trees of 52 kinds. The Hirosaki Sakura Matsuri 2027 runs from Friday 16 April to Wednesday 5 May, and may move with the bloom. In 2026 the park was lit from sunset to 22:00; most of the park is free, the castle area and the botanical garden have a fee. No drones, bicycles or pets during the festival.</li>
<li><strong>Hakodate:</strong> on average the blossoms open around 28 April. In 2026 Goryokaku and Hakodate Park had lanterns from 19:00 to 21:00 from 21 April to 6 May. Inside the star fort: no fires and no bins, so take rubbish home; outside the walls grills were allowed in marked areas.</li>
<li><strong>Matsumae:</strong> over 250 kinds of cherry, the town says; the 2026 Matsumae Sakura Matsuri ran from 18 April to 10 May. 2027 not announced.</li>
<li><strong>Sapporo:</strong> on average first bloom 1 May and full bloom 6 May.</li>
</ul>
""" + sources(["hirosaki", "hokkaido", "jma"])

FUJI = """<h2 id="fuji">Mt Fuji and the Chureito Pagoda</h2>
<div class="ps-warn"><strong class="h">No festival at Chureito in 2026</strong>
<p>Fujiyoshida held no cherry blossom festival at Arakurayama Sengen Park in 2026, because of the strain of overtourism on the people who live there. From 1 to 17 April 2026 cars could not drive near the park, the nearest car park was closed, and the observation deck had timed entry with waits of 1 to 3 hours. The city asks visitors to stay out of the houses&rsquo; streets and not to photograph residents. 2027 not announced.</p></div>
<ul>
<li><strong>Getting there:</strong> about 10 minutes on foot from Shimoyoshida Station (Fujikyu) to the park, then 398 steps up to the deck. Our <a href="/blog/mt-fuji-day-trip?src=__SRCQ__">Mt Fuji day trips guide</a> has the trains.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["fuji"])

MORE = """<h2 id="more">More places in our guides</h2>
<ul>
<li><strong>Himeji Castle:</strong> over 1,000 cherry trees, usually from late March to early April; free in the outer grounds. <a href="/blog/himeji-castle-day-trip?src=__SRCQ__">Himeji Castle day trip</a>.</li>
<li><strong>Kanazawa:</strong> on average first bloom 3 April and full bloom 8 April; Kenrokuen announces its cherry season night openings on its news page. <a href="/blog/kanazawa-station-guide?src=__SRCQ__">Kanazawa Station guide</a>.</li>
<li><strong>Dazaifu:</strong> about 500 cherry trees at Dazaifu Tenmangu, late March to mid-April. <a href="/blog/dazaifu?src=__SRCQ__">Dazaifu day trip</a>.</li>
<li><strong>Kamakura:</strong> late March to early April. <a href="/blog/kamakura-day-trip?src=__SRCQ__">Kamakura day trip</a>.</li>
<li><strong>Kamikochi</strong> opens only from mid-April, after the cherries in the cities. <a href="/blog/kamikochi-spring?src=__SRCQ__">Kamikochi in spring</a>.</li>
</ul>
""".replace("__SRCQ__", SRCQ)

MANNERS = """<h2 id="manners">Hanami rules and manners</h2>
<ul>
<li><strong>Alcohol depends on the place:</strong> it may not be brought into Shinjuku Gyoen; the Mint asks for no eating or drinking on its walk; Meguro City asks people to avoid drinking on the street. Elsewhere, check the park&rsquo;s own rules.</li>
<li><strong>Saving a place:</strong> first come, first served, JNTO says, and taking more space than you need is &ldquo;extremely rude&rdquo;. An empty sheet left to hold a spot is banned at Maruyama Park and Chidorigafuchi, and sheets and parties are banned by the Meguro River.</li>
<li><strong>Rubbish:</strong> there are few public bins; take your rubbish home.</li>
<li><strong>The trees:</strong> do not break branches or pull flowers, and do not climb them.</li>
<li><strong>Fire:</strong> no stoves at Shinjuku Gyoen, no fire at Chidorigafuchi, no barbecues at Osaka Castle Park except the paid area; Hakodate allowed grills only in marked areas.</li>
<li><strong>Drones:</strong> banned at Ueno Park and Shinjuku Gyoen, and without permission at Chidorigafuchi and Hirosaki Park.</li>
<li><strong>Bring:</strong> warm clothes for sitting outside, JNTO says, and expect long lines at the food stalls around lunchtime. Our <a href="/blog/japan-etiquette?src=__SRCQ__">Japanese etiquette guide</a> has the rest.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["jnto", "gyoen", "mint", "meguro", "kyoto", "chiyoda", "osakajo", "hokkaido", "tokyo", "hirosaki"])

WEATHER = """<h2 id="weather">Weather, clothes and hay fever</h2>
<ul>
<li><strong>Tokyo</strong> (Japan Meteorological Agency normals, 1991 to 2020): March highs of 14.2&deg;C and lows of 5.0&deg;C; April 19.4&deg;C and 9.8&deg;C.</li>
<li><strong>Kyoto:</strong> March 14.1&deg;C and 4.3&deg;C; April 20.1&deg;C and 9.2&deg;C. <strong>Osaka:</strong> March 14.2&deg;C and 6.0&deg;C; April 19.9&deg;C and 10.9&deg;C.</li>
<li><strong>Evenings are cool:</strong> light outerwear and sweaters are enough by day, JNTO says, but temperatures can drop suddenly, so bring extra layers for night viewing.</li>
<li><strong>Hay fever:</strong> spring brings plenty of pollen, JNTO warns; if you have allergies, prepare before you go.</li>
</ul>
""" + sources(["jma", "jnto"])

CROWDS = """<h2 id="crowds">Holidays and crowds in 2027</h2>
<ul>
<li><strong>20 to 22 March 2027</strong> is a three-day weekend: the spring equinox falls on Sunday 21 March, and Monday 22 March is the substitute holiday.</li>
<li><strong>Golden Week 2027:</strong> Thursday 29 April, then Saturday 1 to Wednesday 5 May; 30 April is a working day. JNTO calls it a peak travel time.</li>
<li><strong>Crowd measures</strong> seen last spring: one-way walking at Ueno, Chidorigafuchi, the Meguro River and the Mint; timed booking at Shinjuku Gyoen and the Mint; traffic limits at Yoshino, Hakodate, Matsumae and Fujiyoshida.</li>
<li><strong>Quieter:</strong> weekday daytime at the Mint, and mornings by the Meguro River, the organisers say.</li>
<li><strong>Need a visa?</strong> Apply well before you fly: the Ministry of Foreign Affairs says processing takes about one week once all the documents are in, and longer if the embassy or consulate has to consult Tokyo. <a href="#visa">Check your passport</a>.</li>
</ul>
""" + sources(["cao", "jnto", "mofa"])

HELP = """<h2 id="help">Help on the spot</h2>
<ul>
<li><strong>Emergencies:</strong> police <a href="tel:110">110</a>; fire and ambulance <a href="tel:119">119</a>. The Japan Visitor Hotline, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day in English, Chinese and Korean.</li>
<li><strong>Lost something in a park?</strong> Ask the park office or the nearest police box (koban).</li>
</ul>
"""

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Our <a href="/blog/japan-itinerary-10-14-days?src=__SRCQ__">Japan itinerary for 10 and 14 days</a> follows the bloom from Tokyo to Kyoto and Osaka, and our <a href="/blog/japan-7-day-itinerary-budget?src=__SRCQ__">7-day itinerary</a> fits a short trip. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

_PG = ("<a class=\"ps-btn2\" href=\"/%s-pocket?src=__SRCQ__\" onclick=\"try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}\" "
       "style=\"display:inline-block;text-decoration:none;margin:0 8px 8px 0;\">%s</a>")
SAVE_BOX = ("""<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">Pocket Guides for the way there: no app, works offline</h3>
<p>Most cherry blossom trips pass through Tokyo, Kyoto or Osaka. Each Pocket Guide has the exits, the platforms, lockers and help on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p>""" + "\n".join(_PG % (k, n) for k, n in (("tokyo", "Tokyo Station Pocket Guide"), ("kyoto", "Kyoto Station Pocket Guide"), ("osaka", "Shin-Osaka and Osaka Pocket Guide"))) + """</p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""").replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 5 December 2026 against the Japan Meteorological Agency, JNTO, the Cabinet Office and the official pages of each park, temple, city and festival named above. Most 2027 dates are not announced yet, so where we give a date from 2026 we say so; we will check again when the forecasts and the parks&rsquo; plans come out in the new year. The days from first to full bloom are our own sums from the agency&rsquo;s averages. There are no prices on this page. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>5 Dec 2026:</strong> first version: the bloom dates for 14 cities, the forecast, Tokyo, Kyoto, Osaka, Nara and Yoshino, the north, the Chureito Pagoda, hanami rules, weather and the 2027 holidays.</li>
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
    + _card("Japan Itinerary for 10 and 14 Days", "Tokyo, Kyoto, Osaka and beyond, and whether the JR Pass pays off.", "/blog/japan-itinerary-10-14-days", "Itinerary")
    + _card("Ueno Station Guide", "Ueno Park and its cherry trees, the Skyliner to Narita and the exits.", "/blog/ueno-station-guide", "Station Guide")
    + _card("Japanese Etiquette", "Manners for visitors, and the local rules that carry fines.", "/blog/japan-etiquette", "Travel Guide")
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
/* compact on wide screens (owner, 9 Dec 2026: "looks loose"): smaller cards, centred */
@media(min-width:1200px){.content .ps-gyg[data-ps-placement],.content .ps-gyg-picks[data-ps-placement]{max-width:760px!important;margin-left:auto!important;margin-right:auto!important}.content .ps-gyg-w{min-height:420px}}
</style>"""
GYG_HEAD = ('<script async defer src="https://widget.getyourguide.com/dist/pa.umd.production.min.js" data-gyg-partner-id="%s"></script>\n'
            '<style>[data-gyg-widget]{overflow:hidden!important} [data-gyg-widget]>span{display:none!important} '
            '[data-gyg-widget] iframe{clip-path:inset(0 0 35px 0)!important;margin-bottom:-35px!important}</style>' % GYG_PARTNER)

GYGQ_TPL = """<div class="ps-gyg" data-ps-placement="__PID__">
<strong class="ps-gyg-h">__HEAD__</strong>
<p class="ps-gyg-s">__BLURB__</p>
<div class="ps-gyg-w"><div class="ps-gyg-slot" data-gyg-href="https://widget.getyourguide.com/default/activities.frame" data-gyg-locale-code="en-US" data-gyg-number-of-items="3" data-gyg-partner-id="__PARTNER__"></div></div>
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




GYG_Q = "cherry blossom japan"   # widget results checked 5 Dec 2026: Tokyo cherry blossom walking tours, the Kawazu festival
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Cherry blossom tours")
           .replace("__BLURB__", "Walks and day trips from our partner. The bloom moves, so check the dates, what is included and the cancellation terms before you book.")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w140's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("All cherry blossom tours", GYG_Q),   # the box's own search, moved here 9 Dec 2026 (one links row, not two)
             ("Tokyo", "tokyo cherry blossom"),   # checked 5 Dec 2026: Tokyo cherry blossom walks with a boat ride
             ("Kyoto", "kyoto cherry blossom")]   # checked 5 Dec 2026: Kyoto cherry blossom tours
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:-6px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">More tours</strong> (partner links): %s</p>') % (
    GYG_PICKS_PID, " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-%s%s" % (quote(q), GYG_PARTNER, SLUG, '-%d' % n if n else '')), lab)
        for n, (lab, q) in enumerate(GYG_PICKS)))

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
    '<p>Every spring the cherry blossoms open across Japan from south to north, and for about a week in each city the parks fill with people under the trees. '
    'Nobody knows the 2027 dates yet, but the averages are reliable enough to plan around. '
    'This guide puts the official answers in one place: when the blossoms usually open in 14 cities, when the forecast comes out, '
    'where to see them in Tokyo, Kyoto, Osaka and beyond, and each place&rsquo;s own rules on booking, sheets and alcohol.</p>',
    toc_html,
    QUICK,
    VISA,
    WHEN,
    FORECAST,
    TOKYO,
    GYG_BOX,
    GYG_PICKS_ROW,
    KYOTO,
    OSAKA,
    NARA,
    NORTH,
    FUJI,
    MORE,
    MANNERS,
    WEATHER,
    CROWDS,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>After the blossoms?</strong> Our <a href="/blog/japan-onsen-guide">onsen guide</a> has the hot spring towns we cover, '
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "sakura-river", 5 Dec 2026)
    __import__("hero_scene").scene("sakura-river"),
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
for _bad in ("Himeji Station", "Koko-en", "Shosha", "Otemae", "Snow Festival"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the cherry blossom article: %r" % _bad)
# no prices in our own words (owner's rule): none at all on this page
if "ps-fare" in _vis:
    die("a fare span on the cherry blossom page")
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text)
if _yen:
    die("a price in the body copy: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the note's facts: said, not guessed
for _need in ("24 March", "1991 to 2020", "19 Mar", "Yasukuni", "80%", "stopped from 2010", "Japan Weather Association",
              "16 April to 5 May", "20 March to 10 May", "about 1,200", "about 900", "may do so again", "no alcohol",
              "about 560 m", "first come first served", "2,600", "1 to 3 hours", "29 April", "30 April is a working day",
              "20 to 22 March 2027", "2026 was early", "not announced", "hay fever", "Sumida Park", "nine things"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# not verified or prices kept off the page (cherry-blossom-sources.md "Prices" and "Not verified")
for _w in ("500 yen", "1,800", "350 yen", "lottery", "5,500", "Expo", "1,600", "bag check", "Nijo", "forecast for 2027 is",
           "2,200", "free entry to the Mint", "Mint is free", "book early", "must-see", "iconic", "peak bloom will"):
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
for _p in ("tokyo-pocket.html", "kyoto-pocket.html", "osaka-pocket.html", "japan.html", "japan-budget.html",
           "blog/ueno-station-guide.html", "blog/nara-day-trip.html", "blog/mt-fuji-day-trip.html",
           "blog/himeji-castle-day-trip.html", "blog/kanazawa-station-guide.html", "blog/dazaifu.html",
           "blog/kamakura-day-trip.html", "blog/kamikochi-spring.html", "blog/japan-etiquette.html",
           "blog/japan-itinerary-10-14-days.html", "blog/japan-7-day-itinerary-budget.html", "blog/japan-onsen-guide.html",
           "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/himeji-castle-day-trip" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Himeji card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Cherry blossoms in Japan 2027: title card with a cherry tree in bloom and falling petals" width="680" height="340" loading="lazy">\n'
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
    """A dark title card in the style of the other route cards: the name, a cherry tree in bloom and falling petals."""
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
    d.text((44 * S, 62 * S), "Cherry Blossoms", font=ImageFont.truetype(fb, 40 * S), fill=(255, 255, 255))
    d.text((44 * S, 114 * S), "Japan 2027", font=ImageFont.truetype(fb, 36 * S), fill=(255, 255, 255))
    d.text((46 * S, 178 * S), "When and where", font=ImageFont.truetype(fb, 22 * S), fill=(250, 222, 232))
    d.text((46 * S, 220 * S), "14 cities, the forecast, the rules", font=ImageFont.truetype(fr, 19 * S), fill=(230, 210, 225))

    d.line(((560 * S, 340 * S), (566 * S, 250 * S), (540 * S, 180 * S)), fill=(70, 44, 56), width=10 * S)           # trunk
    d.line(((566 * S, 250 * S), (612 * S, 196 * S)), fill=(70, 44, 56), width=7 * S)
    for cx, cy, r, c in ((540, 160, 62, (246, 198, 214)), (610, 170, 56, (243, 179, 201)), (480, 200, 44, (248, 211, 223)),
                         (650, 120, 40, (251, 224, 232)), (575, 110, 46, (246, 198, 214)), (660, 220, 36, (248, 211, 223))):
        d.ellipse(((cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S), fill=c)
    for i in range(40):                                                                                               # petals
        x, y = 380 + (i * 53) % 300, (i * 37) % 330
        d.ellipse(((x - 3) * S, (y - 2) * S, (x + 3) * S, (y + 2) * S), fill=(251, 224, 232, 200))
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-sakura-link): a sentence after the Japan guide's "Cherry Blossoms (late March-April)" line
#      and one at the end of the Ueno Station guide's Ueno Park section. Checked before anything is written.
CALLOUT = ('<p class="ps-sakura-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
           'font-size:0.92rem;margin:20px 0;">%s</p>')
LINK_A = '<a href="/blog/japan-cherry-blossoms-2027?src=%s" style="color:#00C9A7;text-decoration:underline;">%s</a>'
_JTG = "typically late March in Tokyo, early April in Kyoto.</p>\n"
_UENO = "<p class=\"ps-note\">Hours and rules can change, so check the park's pages.</p>\n"
LINKS = [
    ("japan-travel-packing-guide.html", _JTG,
     _JTG + CALLOUT % ("Planning for spring 2027? Our " + LINK_A % ("jtg_sakura", "cherry blossom guide")
     + " has the usual bloom dates in 14 cities, when the forecast comes out, and where to go in Tokyo, Kyoto and Osaka.") + "\n"),
    ("ueno-station-guide.html", _UENO,
     _UENO + CALLOUT % ("Our " + LINK_A % ("ueno_sakura", "cherry blossom guide for 2027")
     + " has the usual bloom dates, the forecast and the rules at Ueno Park, Shinjuku Gyoen and Chidorigafuchi.") + "\n"),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-sakura-link" in _txt:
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
# the visa check is kept: w162 fills the markers, so an existing block is carried over (as w164)
if old and "<!-- ps-visa:start -->" in old:
    _i, _j = old.index("<!-- ps-visa:start -->"), old.index("<!-- ps-visa:end -->") + len("<!-- ps-visa:end -->")
    page = page.replace("<!-- ps-visa:start --><!-- ps-visa:end -->", old[_i:_j], 1)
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
    changed.append(_f + " (link to the cherry blossom article)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
