#!/usr/bin/env python3
"""
w147: new page /blog/japan-onsen-guide (5 Dec 2026, owner's go-ahead: "start with the onsen hub"). A hub for onsen in Japan
that sends readers to the onsen pages we already have: how to bathe (JNTO and the Tokyo bath association's manners), tattoos
(JNTO's own hedged wording: rules differ by facility, check in advance, private baths), private baths and footbaths for
people who would rather not bathe naked, the onsen towns we cover (Kusatsu, Ginzan, Shibu Onsen and the Snow Monkey Park,
Hakone, Beppu, Gero from Takayama, Noboribetsu and the New Chitose Airport Onsen, Hakuba's footbaths, and since 5 Dec 2026
(w148) Kinosaki and (w149) Arima) with a line each and a
link to our page, free footbaths, onsen towns in winter, and staying well in hot water. An article without its own Pocket
Guide: it points to the station guides on the way (Ueno, Shinjuku, Hakata, Takayama, New Chitose). Built from the Kusatsu
generator (w146): same template, helpers, TOC tiles, FAQ, related posts and the one Sources list. Official sources are
NAMED in plain text, never linked (D59).

Run from the repo root:  python3 tools/w147_onsen_hub_page.py   (right after w146 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (a line under the hub's Plan cards), w75 (Packy, topic "japan",
starters "onsen"), w76, w77, w79, w87, w92, w137, w97 and w72 (see CLAUDE.md). A card on /blog and a sitemap entry (this
script). Links in, written here (marker ps-onsen-link, idempotent): a sentence before "Plan the trip" in the Kusatsu,
Ginzan and Snow Monkey Park articles, one at the end of the Beppu Hells article's onsen section (before "What it costs"),
and one at the end of the etiquette guide's onsen section (before "Taking pictures of people").

Facts: ONLY from the notes that docs/research/onsen-hub-sources.md lists (etiquette, daily life, Kusatsu, Ginzan,
Jigokudani, Hakone, Beppu, Takayama, Sapporo and Sapporo day trips, Hakuba), each read on the date its note gives. The
note's "Gaps" are obeyed: no town's own tattoo rule except Kinosaki's (its tourism association's own page, kinosaki-sources.md) and Arima's two
public baths (the Kobe Tourism Bureau's pages, arima-sources.md), no prices, nothing on Hakone's public baths. Body
copy carries no prices at all. Partner names never appear in our own words (D47).

Partner blocks (no Klook, no Booking.com, no luggage storage, no transfer box, no car rental): a tours box with a search for
"onsen japan" (placement gyg-japan-onsen-guide, cmp ps-japan-onsen-guide) after the towns section, and a row of two targeted
searches under it (placement gyg-japan-onsen-guide-picks, cmp -1 and -2); the eSIM tiles copied from the Japan guide
(placement airalo-japan-onsen-guide) before "Plan the trip". SafetyWing from w64.

Hero: a drawn open-air rock bath at dusk in the snow, steam, a wooden roof, a bamboo fence, a lit stone lantern, no people
(tools/hero_scene.py, kind "rotenburo-snow"). The blog card image public/images/japan-onsen-guide-card-680.webp is drawn
here with Pillow; an existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/japan-onsen-guide.html from the site template plus new body content.
  2. Makes public/images/japan-onsen-guide-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Kusatsu Onsen card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the link sentences (marker ps-onsen-link) to the Kusatsu, Ginzan, Snow Monkey Park, Beppu and etiquette pages.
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
SLUG = "japan-onsen-guide"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-05"
READ_MIN = 12   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_onsen"   # ?src= on our own links from this page

TITLE = "Onsen in Japan 2026/27: How to Bathe, Tattoos and Onsen Towns to Visit | PackSmart Blog"
H1 = "Onsen in Japan: How to Bathe and Where to Go"
DESC = ("Onsen in Japan: how to bathe, what the official guides say about tattoos, private baths and footbaths, and the onsen "
        "towns we cover, from Kusatsu to Beppu.")
KEYWORDS = ("onsen Japan, onsen etiquette, how to use an onsen, onsen tattoo, Japanese hot springs, onsen towns, Kusatsu Onsen, "
            "Ginzan Onsen, Hakone onsen, Beppu onsen, Shibu Onsen, Gero Onsen, Noboribetsu, footbath")
CARD_IMG = "japan-onsen-guide-card-680.webp"
CARD_TEXT = ("How to bathe, what the official guides say about tattoos, private baths and footbaths, and the onsen towns we "
             "cover, from Kusatsu and Ginzan to Beppu.")


# ---- official sources, NAMED only (D59: no outbound links except partners). Read 5 December 2026; the URLs are in
#      docs/research/kusatsu-sources.md.
CHECKED = "Checked 5 December 2026."
SRC = {
    "jnto": "Japan National Tourism Organization (JNTO): How to Best Enjoy Japan's Onsen, the manners guide, the FAQ, Onsen Hot Springs: On Tattoos and Etiquette, the Noboribetsu page, and the Japan Visitor Hotline",
    "tokyo": "Tokyo Metropolitan Government and GO TOKYO: customs and manners, and the Tokyo handbook for visitors; Tokyo Sento Association: how to enjoy a sento",
    "kusatsu": "Kusatsu Onsen Tourism Association, Kusatsu Tourism Public Corporation, JR Bus Kanto and JR East (see our Kusatsu Onsen guide)",
    "ginzan": "Ginzan Onsen association (Ginzan Onsen Kumiai): the 2026-2027 winter transport pages (see our Ginzan Onsen guide)",
    "shibu": "Shibu Onsen Ryokan Association: the nine public baths, how to use them and day visits; Jigokudani Yaen-koen (see our Snow Monkey Park guide)",
    "hakone": "Odakyu: Tokyo to Hakone, every route compared; Hakone Open-Air Museum (see our Hakone guide)",
    "beppu": "Beppu City (Takegawara Onsen, the onsen FAQ), Beppu City tourism (bath manners), Beppu Jigoku association (see our Beppu guide)",
    "gero": "Takayama City (hida.jp) and the Gero Onsen Tourism Association",
    "hokkaido": "New Chitose Airport (the airport onsen), Donan Bus (the airport to Noboribetsu Onsen bus) and JR Hokkaido (Noboribetsu)",
    "hakuba": "Hakuba Valley Promotion Board: hot springs",
    "kinosaki": "Kinosaki Onsen Tourism Association (Visit Kinosaki): the bathhouses and tattoos in Kinosaki Onsen; JR West (see our Kinosaki Onsen guide)",
    "arima": "Kobe Tourism Bureau (Feel KOBE): Arima Onsen, Kin no Yu and Gin no Yu; the Arima Onsen tourism association: access (see our Arima Onsen guide)",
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
    ("How do you use an onsen in Japan?",
     "Wash at the washing stations first and rinse off completely, then pour hot water over yourself before you get in. "
     "Keep the small towel out of the water (fold it on your head or by the bath), tie up long hair, speak softly, leave "
     "your phone outside, and do not swim or splash. That is JNTO's advice; most baths also have an instruction poster."),
    ("Can I go to an onsen with a tattoo?",
     "It depends on the bath. JNTO says tattoos are generally not permitted in hot springs and public baths, with exceptions "
     "depending on the place and the owner, and that baths run by the town, including in some regional hot spring towns, tend "
     "to be more tolerant. Check in advance, or book a private bath. Cover sheets are only suitable for very small tattoos. "
     "Two towns say it plainly: Kinosaki Onsen's tourism association says all its public baths allow tattoos of all sizes, and the "
     "Kobe Tourism Bureau lists Arima Onsen's two public baths, Kin no Yu and Gin no Yu, as tattoo-friendly."),
    ("Do I have to be naked in an onsen?",
     "In the shared baths, yes: the Tokyo Sento Association says swimsuits and underwear cannot be worn. If you would rather "
     "not, JNTO suggests a private bath (kashikiri), a room with its own bath, or a footbath."),
    ("Are onsen mixed?",
     "Most public onsen are separated into men's (often blue) and women's (often red) baths, JNTO says, but mixed baths do exist. "
     "In Kusatsu, Sainokawara's men's open-air bath is mixed on Friday evenings, except on certain days."),
    ("Which onsen town is easiest from Tokyo?",
     "Hakone: the Romancecar runs from Shinjuku to Hakone-Yumoto in about 80 minutes, Odakyu says. Kusatsu Onsen takes the "
     "Kusatsu-Shima from Ueno and a 25-minute bus. Ginzan Onsen is about three hours by Shinkansen to Oishida, and this winter "
     "day visitors need a booked shuttle."),
    ("Are there free onsen?",
     "Footbaths are often free: Yukemuri-tei by the Yubatake in Kusatsu (open 24 hours), four of the Beppu hells, and footbaths "
     "around Gero and Hakuba. Kusatsu's communal baths are free too, but they are run by local people for their daily bath, "
     "so follow the manners and bring no valuables."),
    ("Can I drink alcohol before an onsen?",
     "JNTO and GO TOKYO advise against it: alcohol before bathing can affect your judgement and make you unwell. Kusatsu's "
     "tourism corporation also says to keep the first soak short and to drink water and rest afterwards."),
    ("Can I take photos in an onsen?",
     "No. JNTO says phones and cameras in the bathing area are absolutely forbidden, out of respect for other bathers' privacy, "
     "particularly children's."),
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
    "about": [{"@type": "Thing", "name": "Onsen"}, {"@type": "Place", "name": "Kusatsu Onsen"}, {"@type": "Place", "name": "Ginzan Onsen"},
              {"@type": "Place", "name": "Hakone"}, {"@type": "Place", "name": "Beppu"}, {"@type": "Place", "name": "Shibu Onsen"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Onsen in Japan", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: onsen in Japan"),
    ("how-to-bathe", "How to bathe, step by step"),
    ("tattoos", "Tattoos: what the official guides say"),
    ("private", "Private baths and footbaths"),
    ("towns", "The onsen towns we cover"),
    ("footbaths", "Free footbaths and free baths"),
    ("winter", "Onsen towns in winter"),
    ("staying-well", "Staying well in hot water"),
    ("help", "Help: phones and emergencies"),
    ("plan", "Plan the trip"),
    ("save-offline", "Pocket Guides for the way there"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "how-to-bathe": "How to bathe", "tattoos": "Tattoos", "private": "Private baths",
    "towns": "Onsen towns", "footbaths": "Footbaths", "winter": "Winter", "staying-well": "Staying well", "help": "Help",
    "plan": "Plan", "save-offline": "Pocket Guides", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Onsen in brief"),
    ("how-to-bathe", "&#128704;", "How to bathe", "Step by step"),
    ("tattoos", "&#10067;", "Tattoos", "Check first"),
    ("private", "&#128273;", "Private baths", "And footbaths"),
    ("towns", "&#9832;&#65039;", "Onsen towns", "Where to go"),
    ("footbaths", "&#129462;", "Footbaths", "Often free"),
    ("winter", "&#10052;&#65039;", "In winter", "Snow and closures"),
    ("staying-well", "&#128167;", "Staying well", "Heat and alcohol"),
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




TOWN = ('<div class="ps-town"><h3>%s</h3><p class="ps-town-how">%s</p><p>%s</p><p class="ps-town-go">%s</p></div>')

QUICK = """<div class="ps-card" id="quick">
<h2>Quick answer: onsen in Japan</h2>
<ul>
<li><strong>Wash first,</strong> then ease in. The small towel stays out of the water, long hair is tied up, and you bathe without a swimsuit in shared baths.</li>
<li><strong>Tattoos:</strong> rules differ by bath. JNTO says they are generally not permitted, with exceptions; check in advance, or book a private bath. Kinosaki Onsen&rsquo;s public baths allow them, its tourism association says, and Arima Onsen&rsquo;s two public baths call themselves tattoo-friendly.</li>
<li><strong>Rather not bathe naked?</strong> A private bath, a room with its own bath, or a footbath.</li>
<li><strong>Easiest from Tokyo:</strong> Hakone (about 80 minutes from Shinjuku by Romancecar) and Kusatsu (a train from Ueno and a bus). From Kyoto: Kinosaki, direct by train. From Kobe: Arima, about 30 minutes.</li>
<li><strong>In the snow:</strong> Ginzan, Kusatsu and Shibu Onsen by the Snow Monkey Park. This winter Ginzan&rsquo;s day visitors need a booked shuttle.</li>
<li><strong>No phones or cameras</strong> in the bathing area, and no alcohol before you bathe.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From JNTO, GO TOKYO, the Tokyo Sento Association and each town&rsquo;s own official pages, as named under Sources.</p>
</div>"""

HOWTO = """<h2 id="how-to-bathe">How to bathe, step by step</h2>
<p>Every bath has its own house rules, and most have an instruction poster. These steps are the ones JNTO, GO TOKYO and the Tokyo Sento Association give:</p>
<ol>
<li><strong>Undress in the changing room</strong> and leave your clothes and valuables there; most onsen have lockers. Swimsuits and underwear are not worn in the bath.</li>
<li><strong>Wash at a washing station</strong> before you get in: soap and shampoo, then rinse off completely. Turn off the water when you are done.</li>
<li><strong>Pour hot water over yourself</strong> (kakeyu) to get used to the heat, then ease in slowly. Do not jump in.</li>
<li><strong>The small towel stays out of the water.</strong> Fold it on your head or on the side of the bath. Tie up long hair.</li>
<li><strong>In the bath:</strong> speak softly, do not swim, splash or put your head under, and do not wash clothes.</li>
<li><strong>Before the changing room,</strong> towel off lightly so you do not drip on the floor.</li>
</ol>
<p><strong>Phones and cameras</strong> stay out of the bathing area: JNTO calls it &ldquo;absolutely forbidden&rdquo;, out of respect for other bathers, particularly children. Our <a href="/blog/japan-etiquette?src=__SRCQ__">Japanese etiquette guide</a> has more on manners.</p>
""".replace("__SRCQ__", SRCQ) + sources(["jnto", "tokyo"])

TATTOOS = """<h2 id="tattoos">Tattoos: what the official guides say</h2>
<div class="ps-warn" role="note">
<strong class="h">Rules differ by bath: check before you go</strong>
<p>JNTO says tattoos are &ldquo;generally not permitted in hot springs, public bathhouses, swimming pools, or gyms&rdquo;, with exceptions depending on the type of place and the owner. Baths run by the town, including in some regional hot spring towns, &ldquo;tend to be more tolerant&rdquo;, and local sento often allow tattoos.</p>
</div>
<ul>
<li><strong>Check in advance</strong> with the bath or your inn. Of the towns on this page, two give an official word. Kinosaki&rsquo;s tourism association says all its public baths allow tattoos of all sizes, with no need to cover them. At Arima, the Kobe Tourism Bureau&rsquo;s pages for the two public baths, Kin no Yu and Gin no Yu, say: &ldquo;We are a tattoo-friendly facility and welcome all guests to enjoy our springs.&rdquo; Inns&rsquo; own baths may differ.</li>
<li><strong>Cover sheets:</strong> many onsen offer or sell small tattoo cover sheets, JNTO says, but they suit only very small tattoos.</li>
<li><strong>A private bath</strong> (kashikiri) or a room with its own bath avoids the question; ryokan often have private baths.</li>
<li><strong>A phrase to ask:</strong> &ldquo;Tatu shiiru ga arimasu ka?&rdquo; (Do you have tattoo cover sheets?)</li>
</ul>
""" + sources(["jnto", "tokyo", "kinosaki", "arima"])

PRIVATE = """<h2 id="private">Private baths and footbaths</h2>
<p>Most public onsen are separated into men&rsquo;s (often blue) and women&rsquo;s (often red) baths, though mixed baths do exist. If you would rather not bathe with strangers, JNTO suggests:</p>
<ul>
<li><strong>A private bath</strong> (kashikiri) for your group, booked by time: Ginzan&rsquo;s Omokage-yu is one, 50 minutes per group.</li>
<li><strong>A room with its own bath</strong> at an inn.</li>
<li><strong>A footbath</strong> (ashiyu): keep your clothes on and put your feet in. See <a href="#footbaths">the free footbaths</a>.</li>
</ul>
<p>Mixed bathing on a timetable: at Kusatsu&rsquo;s Sainokawara open-air bath, the men&rsquo;s bath is mixed on Fridays from 17:30 to 20:00, except on certain days; the changing rooms stay separate.</p>
""" + sources(["jnto", "ginzan", "kusatsu"])

TOWNS = """<h2 id="towns">The onsen towns we cover</h2>
<p>Each has its own guide on PackSmart with the official times, rules and help numbers. Start with the one nearest your route.</p>
<div class="ps-towns">
""" + "\n".join(TOWN % t for t in [
    ("Kusatsu Onsen, Gunma", "From Ueno: the Kusatsu-Shima to Naganohara-Kusatsuguchi, then a 25-minute bus",
     "The Yubatake&rsquo;s steaming wooden channels, lit until late February 2027; free communal baths and three big day baths; very acidic water, so keep the first soak short.",
     '<a href="/blog/kusatsu-onsen?src=__SRCQ__">Kusatsu Onsen guide &rarr;</a>'),
    ("Ginzan Onsen, Yamagata", "From Tokyo: the Tsubasa to Oishida, about three hours",
     "Wooden inns along a narrow river. From 19 December 2026 to 7 March 2027 day visitors ride a booked shuttle from Taisho Roman-kan; there is a public bath and a footbath in town.",
     '<a href="/blog/ginzan-onsen-winter?src=__SRCQ__">Ginzan Onsen guide &rarr;</a>'),
    ("Shibu Onsen and the Snow Monkey Park, Nagano", "From Nagano: the express bus to the park, or the train to Yudanaka",
     "Nine public baths for guests staying in Shibu, and one, Kubanyu Oyu, for day visitors. No showers or soap, and the water is extremely hot. The monkeys bathe in the park&rsquo;s own pool.",
     '<a href="/blog/jigokudani-snow-monkey-park?src=__SRCQ__">Snow Monkey Park guide &rarr;</a>'),
    ("Hakone, Kanagawa", "From Shinjuku: the Romancecar to Hakone-Yumoto, about 80 minutes",
     "The volcanic valley of Owakudani, Lake Ashi and the forest footbath at the Hakone Open-Air Museum, which uses the museum&rsquo;s own hot spring.",
     '<a href="/blog/hakone-day-trip?src=__SRCQ__">Hakone guide &rarr;</a>'),
    ("Beppu, Oita", "From Hakata: the limited express Sonic, about two hours",
     "The seven &ldquo;hells&rdquo;, four of them with free footbaths, and the city-run Takegawara Onsen from 1879 (in its 1938 building), with a sand bath. City baths take no reservations.",
     '<a href="/blog/beppu-hells?src=__SRCQ__">Beppu guide &rarr;</a>'),
    ("Gero Onsen, Gifu", "From Takayama: about an hour by bus or JR",
     "Named with Arima and Kusatsu as one of Japan&rsquo;s three famous hot springs; free footbaths around the town and a bath-hopping pass for day visits.",
     '<a href="/blog/takayama-station-guide?src=__SRCQ__">Takayama Station guide &rarr;</a>'),
    ("Noboribetsu Onsen and the airport onsen, Hokkaido", "From New Chitose Airport: a direct bus to Noboribetsu Onsen, booking required",
     "Noboribetsu Onsen is about 8 km from JR Noboribetsu Station, and many hotel baths take day visitors, JNTO says. New Chitose Airport has its own onsen on the domestic terminal&rsquo;s 4F, open 23 hours.",
     '<a href="/blog/new-chitose-airport-guide?src=__SRCQ__">New Chitose Airport guide &rarr;</a>'),
    ("Hakuba, Nagano", "From Tokyo: the Hokuriku Shinkansen to Nagano, then the bus",
     "Six hot spring sources in one valley, and warm-water footbaths around the village between ski days.",
     '<a href="/blog/hakuba?src=__SRCQ__">Hakuba guide &rarr;</a>'),
    ("Kinosaki Onsen, Hyogo", "From Kyoto: the Limited Express Kinosaki, direct, about 2 h 20 to 2 h 35",
     "Six public bathhouses along a willow-lined canal, walked between in a yukata; all of them allow tattoos, the tourism association says. A day pass covers them all.",
     '<a href="/blog/kinosaki-onsen?src=__SRCQ__">Kinosaki Onsen guide &rarr;</a>'),
    ("Arima Onsen, Hyogo", "From Kobe Sannomiya: the subway and the Shintetsu line, about 30 minutes",
     "Two waters, the brown golden kinsen and the clear silver ginsen, at the two public baths, Kin no Yu and Gin no Yu, which call themselves tattoo-friendly; a free footbath beside Kin no Yu.",
     '<a href="/blog/arima-onsen?src=__SRCQ__">Arima Onsen guide &rarr;</a>'),
]).replace("__SRCQ__", SRCQ) + """
</div>
""" + sources(["kusatsu", "ginzan", "shibu", "hakone", "beppu", "gero", "hokkaido", "hakuba", "kinosaki", "arima", "jnto"])

FOOTBATHS = """<h2 id="footbaths">Free footbaths and free baths</h2>
<ul>
<li><strong>Kusatsu:</strong> Yukemuri-tei by the Yubatake, a hand and foot bath, free and open 24 hours; a free footbath at the Onsen-mon square.</li>
<li><strong>Beppu:</strong> free footbaths at four of the hells (Umi, Chinoike, Kamado and Oniishi Bozu); the one at Umi is roofed, with handrails for wheelchair users.</li>
<li><strong>Ginzan:</strong> the Waraku footbath by the river at the entrance of the town, fed straight from the spring.</li>
<li><strong>Hakone:</strong> the forest footbath at the Hakone Open-Air Museum, with a hand bath and seats for wheelchair users.</li>
<li><strong>Gero and Hakuba:</strong> footbaths around the town and the village.</li>
</ul>
<p><strong>Communal baths</strong> are a different thing. Kusatsu&rsquo;s three (Shirahata-no-yu, Chiyo-no-yu, Jizo-no-yu) are free, but they were built for local people&rsquo;s daily bath: follow the manners, bring no valuables (no lockers), and expect cleaning times in the morning. Beppu&rsquo;s city tourism site adds that local baths often have no shower, soap, shampoo or towels: bring your own, greet people, and ask before adding cold water.</p>
""" + sources(["kusatsu", "beppu", "ginzan", "hakone", "gero", "hakuba"])

WINTER = """<h2 id="winter">Onsen towns in winter</h2>
<ul>
<li><strong>Ginzan Onsen:</strong> from 19 December 2026 to 7 March 2027, day visitors change to a booked shuttle at Taisho Roman-kan and cannot walk in. Book by 17:00 the day before.</li>
<li><strong>Kusatsu Onsen:</strong> Route 292 over to Shiga Kogen is closed until 21 April 2027 (planned), and the area around the Yugama crater is off limits. The bath maintenance days are in December.</li>
<li><strong>Shibu Onsen:</strong> the Shibu side car park and forest road to the Snow Monkey Park are closed from 1 December 2026 to 31 March 2027; drivers use the Kanbayashi Onsen car park.</li>
<li><strong>Dress for snow:</strong> streets in these towns are snowy and icy. Boots with grip, a hat and gloves; our <a href="/blog/winter-travel-packing-list?src=__SRCQ__">winter packing list</a> has the rest.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["ginzan", "kusatsu", "shibu"])

WELL = """<h2 id="staying-well">Staying well in hot water</h2>
<ul>
<li><strong>No alcohol before you bathe:</strong> JNTO says it can affect your judgement, and GO TOKYO that it can make you unwell.</li>
<li><strong>Some water is very hot.</strong> Beppu&rsquo;s city says its baths are &ldquo;relatively hot&rdquo;, and Shibu Onsen warns its source is &ldquo;extremely hot&rdquo;; where it is allowed, add cold water and turn it off again.</li>
<li><strong>Short soaks first.</strong> Kusatsu&rsquo;s tourism corporation suggests 5 to 10 minutes for the first soak, at most three baths a day, and water and a rest afterwards.</li>
</ul>
""" + sources(["jnto", "tokyo", "beppu", "shibu", "kusatsu"])

HELP = """<h2 id="help">Help: phones and emergencies</h2>
<ul>
<li><strong>Emergencies:</strong> police <a href="tel:110">110</a>; fire and ambulance <a href="tel:119">119</a>.</li>
<li><strong>The Japan Visitor Hotline,</strong> <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day in English, Chinese and Korean.</li>
<li><strong>Each town&rsquo;s own numbers</strong> (baths, buses, tourist information) are on its guide above.</li>
</ul>
""" + sources(["jnto"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>For manners beyond the bath, our <a href="/blog/japan-etiquette?src=__SRCQ__">Japanese etiquette guide</a>. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

_PG = ("<a class=\"ps-btn2\" href=\"/%s-pocket?src=__SRCQ__\" onclick=\"try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}\" "
       "style=\"display:inline-block;text-decoration:none;margin:0 8px 8px 0;\">%s</a>")
SAVE_BOX = ("""<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">Pocket Guides for the way there: no app, works offline</h3>
<p>The trains to these towns leave from Ueno (Kusatsu), Shinjuku (Hakone), Hakata (Beppu) and Takayama (Gero), and the Noboribetsu bus from New Chitose Airport. Each Pocket Guide has the exits, the platforms, lockers and help on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p>""" + "\n".join(_PG % (k, n) for k, n in (("ueno", "Ueno Station Pocket Guide"), ("shinjuku", "Shinjuku Station Pocket Guide"),
                                           ("hakata", "Hakata Station Pocket Guide"), ("takayama", "Takayama Station Pocket Guide"),
                                           ("new-chitose", "New Chitose Airport Pocket Guide"))) + """</p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""").replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Every fact comes from official pages we read for our onsen town guides (each guide says when), and from JNTO, GO TOKYO and the Tokyo Sento Association on bathing and tattoos. Kinosaki and Arima are the only towns here with an official word on tattoos for their public baths; for the others we give JNTO&rsquo;s general wording and say to check with the bath. There are no prices on this page; each town&rsquo;s guide and the official pages have them. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>5 Dec 2026:</strong> first version: how to bathe, tattoos, private baths and footbaths, eight onsen towns we cover, free footbaths, winter, staying well, and help.</li>
<li><strong>5 Dec 2026:</strong> Kinosaki Onsen added, with its tattoo rule.</li>
<li><strong>5 Dec 2026:</strong> Arima Onsen added, with what its two public baths say on tattoos.</li>
</ul>
</div>"""

TOWN_CSS = """<style>
.ps-towns{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px;margin:18px 0 8px}
.ps-town{background:#fff;border:1.5px solid #cdeee5;border-radius:14px;padding:16px 18px;min-width:0}
.ps-town h3{margin:0 0 4px;font-size:1.08rem;color:#0f0f23}
.ps-town p{margin:0 0 8px;font-size:.95rem;line-height:1.6}
.ps-town .ps-town-how{font-size:.86rem;color:#0a8f78;font-weight:700}
.ps-town .ps-town-go{margin:0}
.ps-town .ps-town-go a{color:#00C9A7;font-weight:700}
</style>"""

CTA = """<div class="cta-box">
            <h3>Planning the rest of Japan?</h3>
            <p>Use PackSmart to create your personalized Japan packing list with smart recommendations based on your travel dates and destinations.</p>
            <a href="https://www.packsmartapp.com/#plan">Start Your Packing List</a>
        </div>"""


def _card(title, text, slug, tag):
    return ('        <div class="related-card">\n            <div class="related-card-body">\n                <h4>%s</h4>\n                <p>%s</p>\n'
            '                <a href="https://www.packsmartapp.com%s">Read More <span class="related-arrow">&rarr;</span></a>\n                <div class="related-tag">%s</div>\n            </div>\n        </div>\n') % (title, text, slug, tag)


RELATED = ('<div class="related-posts">\n    <h3>Related Guides</h3>\n    <div class="related-grid">\n'
    + _card("Kusatsu Onsen in Winter 2026/27", "The train and bus from Ueno, the Yubatake lights, the free baths and the yumomi show.", "/blog/kusatsu-onsen", "Destination Guide")
    + _card("Ginzan Onsen in Winter 2026/27", "The snowy onsen town in Yamagata: this winter&rsquo;s booked shuttle, trains from Tokyo and the rules.", "/blog/ginzan-onsen-winter", "Destination Guide")
    + _card("Japanese Etiquette for Visitors", "Shoes, trains, temples, baths and the city fines that visitors can break.", "/blog/japan-etiquette", "Travel Tips")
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




GYG_Q = "onsen japan"
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Onsen tours and day trips")
           .replace("__BLURB__", "Onsen trips and experiences in Japan, as listed by our partner. Check what is included, whether bath entry is part of it, the meeting point and the pick-up before you book.")
           .replace("__MORE__", "See more onsen tours")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w140's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Onsen day trips from Tokyo", "onsen day trip from tokyo"),
             ("Hakone onsen tours", "hakone onsen")]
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
    '<p>An onsen is a hot spring bath, and bathing in one is among the easiest ways into everyday Japan. It also comes with '
    'rules that nobody explains at the door. This guide puts the official answers in one place: how to bathe, what JNTO says about '
    'tattoos, private baths and footbaths, and the onsen towns we have written up, each with its own guide, with a clear note where '
    'the official pages do not say.</p>',
    toc_html,
    QUICK,
    HOWTO,
    TATTOOS,
    PRIVATE,
    TOWN_CSS,
    TOWNS,
    GYG_BOX,
    GYG_PICKS_ROW,
    FOOTBATHS,
    WINTER,
    WELL,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Packing for an onsen trip in winter?</strong> Our <a href="/blog/winter-travel-packing-list">winter packing list</a> '
    'builds a list for the cold, the nights and the snow.\n</div>',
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "rotenburo-snow", 5 Dec 2026)
    __import__("hero_scene").scene("rotenburo-snow"),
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
if "data-ps-placement=\"pickups-japan\"" in page or "data-ps-placement=\"airalo-japan\"" in page:   # the slug starts with "japan-", so match the whole id
    die("placement id rename failed")

# GA4 click names for the Sakura and Japan Bullet Train partner links (idempotent)
for _dom, _nm in (("p.sakuramobile.jp", "Sakura_Mobile"), ("japan-bullettrain.com", "Japan_Bullet_Train"), ("klook.tpo.lu", "Klook")):
    if "'%s'" % _dom not in page:
        page = page.replace("'klook.tpx.li': 'Klook',", "'%s': '%s',\n        'klook.tpx.li': 'Klook'," % (_dom, _nm), 1)
    if "'%s'" % _dom not in page:
        die("could not add %s to the affiliate click map" % _dom)




_vis = re.sub(r"<script[^>]*>.*?</script>", "", BODY, flags=re.S)
_vis = re.sub(r"<style[^>]*>.*?</style>", "", _vis, flags=re.S)
for _bad in ("Romancecar is", "Nagaden", "Nara", "Osaka", "kyoto-pocket", "tokyo-pocket", "Arima Onsen is"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the onsen hub: %r" % _bad)
# no prices in our own words (owner's rule), except the shuttle and route bus fares (D64), which sit only in
# <span class="ps-fare"> inside the getting-there table, said with their operators and checked date
_fares = re.findall(r'<span class="ps-fare">(.*?)</span>', _vis, re.S)
if _fares:
    die("the onsen hub carries no fares, found %d" % len(_fares))
_vis_nf = re.sub(r'<span class="ps-fare">.*?</span>', "", _vis, flags=re.S)
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_text_nf = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis_nf))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text_nf)
if _yen:
    die("a price in the body copy: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the official wording the notes require (onsen-hub-sources.md): said, not guessed
for _need in ("generally not permitted", "tend to be more tolerant", "check in advance", "only very small tattoos", "private bath",
              "absolutely forbidden", "kakeyu", "out of the water", "No alcohol", "19 December 2026 to 7 March 2027", "21 April 2027",
              "1 December 2026 to 31 March 2027", "bring no valuables", "Tatu shiiru ga arimasu ka", "tattoos of all sizes", "tattoo-friendly facility"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# not verified or prices kept off the page (onsen-hub-sources.md Gaps): prices, a town's own tattoo rule, Hakone's baths
for _w in ("300 yen", "800 yen", "1,200", "2,500", "2,470", "620", "tattoo-friendly town", "tattoos are welcome",
           "Hakone's public baths", "journey takes"):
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
for _p in ("ueno-pocket.html", "shinjuku-pocket.html", "hakata-pocket.html", "takayama-pocket.html", "new-chitose-pocket.html", "japan.html",
           "japan-budget.html", "blog/kusatsu-onsen.html", "blog/ginzan-onsen-winter.html", "blog/jigokudani-snow-monkey-park.html",
           "blog/hakone-day-trip.html", "blog/beppu-hells.html", "blog/takayama-station-guide.html", "blog/new-chitose-airport-guide.html",
           "blog/hakuba.html", "blog/japan-etiquette.html", "blog/winter-travel-packing-list.html", "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/kusatsu-onsen" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Kusatsu Onsen card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Onsen in Japan: title card with a steaming open-air bath in the snow" width="680" height="340" loading="lazy">\n'
            '            <div class="blog-card-body">\n'
            '                <span class="tag">Travel Tips</span>\n'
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
    d.text((44 * S, 62 * S), "Onsen", font=ImageFont.truetype(fb, 50 * S), fill=(255, 255, 255))
    d.text((44 * S, 122 * S), "in Japan", font=ImageFont.truetype(fb, 36 * S), fill=(255, 255, 255))
    d.text((46 * S, 182 * S), "How to bathe, where to go", font=ImageFont.truetype(fb, 22 * S), fill=(220, 226, 246))
    d.text((46 * S, 224 * S), "Manners, tattoos, 8 onsen towns", font=ImageFont.truetype(fr, 19 * S), fill=(201, 209, 240))

    def R(box, c):
        d.rectangle(tuple(v * S for v in box), fill=c)

    def E(box, c):
        d.ellipse(tuple(v * S for v in box), fill=c)
    R((380, 270, 680, 340), (233, 237, 248))                                                  # snow
    R((380, 236, 680, 270), (138, 106, 58))                                                   # bamboo fence
    for x in range(380, 680, 8):
        R((x, 236, x + 2, 270), (107, 79, 42))
    R((380, 232, 680, 237), (242, 244, 251))
    E((420, 280, 660, 318), (63, 170, 165))                                                   # the bath
    for x, y, rx, ry in ((430, 296, 30, 12), (650, 298, 32, 12), (540, 318, 130, 10)):
        E((x - rx, y - ry, x + rx, y + ry), (91, 95, 114))                                    # rocks
    for x, y, rx, ry in ((480, 250, 50, 24), (560, 236, 58, 28), (630, 252, 44, 22), (530, 190, 40, 22), (600, 180, 36, 20)):
        E((x - rx, y - ry, x + rx, y + ry), (255, 255, 255, 70))                              # steam
    for x, y in ((400, 60), (470, 40), (560, 70), (640, 36), (610, 120), (430, 110), (660, 150), (520, 100)):
        E((x - 3, y - 3, x + 3, y + 3), (255, 255, 255, 190))                               # falling snow
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-onsen-link): a sentence before "Plan the trip" in the Kusatsu, Ginzan and Snow Monkey Park
#      articles, and one at the end of the onsen sections of the Beppu Hells article and the etiquette guide.
#      Checked before anything is written.
CALLOUT = ('<p class="ps-onsen-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
           'font-size:0.92rem;margin:20px 0;">%s</p>')
LINK_A = '<a href="/blog/japan-onsen-guide?src=%s" style="color:#00C9A7;text-decoration:underline;">%s</a>'
_MORE = " has how to bathe, what the official guides say about tattoos, and the other onsen towns we cover."
LINKS = [
    ("kusatsu-onsen.html", '<h2 id="plan">Plan the trip</h2>',
     CALLOUT % ("First time in an onsen? Our " + LINK_A % ("kusatsu_onsen", "onsen guide") + _MORE) + "\n" + '<h2 id="plan">Plan the trip</h2>'),
    ("ginzan-onsen-winter.html", '<h2 id="plan">Plan the trip</h2>',
     CALLOUT % ("First time in an onsen? Our " + LINK_A % ("ginzan_onsen", "onsen guide") + _MORE) + "\n" + '<h2 id="plan">Plan the trip</h2>'),
    ("jigokudani-snow-monkey-park.html", '<h2 id="plan">Plan the trip</h2>',
     CALLOUT % ("Bathing in Shibu or Yudanaka? Our " + LINK_A % ("monkey_onsen", "onsen guide") + _MORE) + "\n" + '<h2 id="plan">Plan the trip</h2>'),
    ("beppu-hells.html", '<h2 id="costs">What it costs: the trip planner</h2>',
     CALLOUT % ("New to onsen? Our " + LINK_A % ("beppu_onsen", "onsen guide") + _MORE) + "\n" + '<h2 id="costs">What it costs: the trip planner</h2>'),
    ("japan-etiquette.html", '<h2 id="photos">Taking pictures of people</h2>',
     CALLOUT % ("Where to try it: our " + LINK_A % ("etiquette_onsen", "onsen guide") + " has the bathing steps in order and the onsen towns we cover, from Kusatsu to Beppu.") + "\n" + '<h2 id="photos">Taking pictures of people</h2>'),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-onsen-link" in _txt:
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
    changed.append(_f + " (link to the onsen guide)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
