#!/usr/bin/env python3
"""
w164: new page /blog/do-i-need-a-visa-for-japan (7 Dec 2026, B122, owner: "If you think it makes sense, do it", after
asking five AI assistants who visits Japan without a visa: none named PackSmart, and our visa facts sat inside the
from-India guide and the hub). One global page that answers the question in its title from the Ministry of Foreign
Affairs of Japan's own pages: who can visit without a visa and for how many days (the 74 countries and regions, built
from api/_visa.js so the page, Packy and the visa check say the same), the passport conditions in MOFA's notes, how to
apply when you need a visa, the JAPAN eVISA (who applies where, and the live "visa issuance notice" at check-in), longer
stays, what happens at the border, fake visa sites, and a pointer for residents of India to the from-India guide.

The visa check (w162) sits near the top between the ps-visa markers: this script writes empty markers and w162 fills
them (where "article": no preset, not the hub's wide layout). Run w162 after this script (CLAUDE.md order: w162 already
runs after w73, which is after the page generators).

Run from the repo root:  python3 tools/w164_japan_visa_page.py   (right after w161 in CLAUDE.md's order)
Then: w64, w88, w89, w65, w66, w69, w73, w162, w75 (Packy, topic "japan", starters "guide"), w76, w137, w97 and w72.
A card on /blog and a sitemap entry (this script). Links in (marker ps-visapage-link, idempotent): a sentence after the
Japan travel guide's visa list; w162 adds a line to the check itself on the hub and the from-India guide.

Facts: ONLY from docs/research/japan-visa-sources.md (MOFA's Visa page dated 24 June 2026, Exemption of Visa dated
1 September 2025, the JAPAN eVISA page dated 15 May 2026 and its FAQ, the visa issuance notice sheet, the application
form; JNTO on travel insurance; the Consulate-General of Japan in Medan on JAVES; the Embassy of Japan in India and VFS
Global for the India pointer), read 6 and 7 December 2026. Its "Not verified" list is obeyed: nothing on how long JAVES
takes, no JAVES address, no screenshot rule for JAVES (the screenshot rule is the eVISA's), insurance never a visa
requirement. No prices or fees in the body. "Rules can change": hedged, and PackSmart is not a visa agent.

Partner blocks: none of its own. The visa check's "Next for your trip" step carries the eSIM, insurance and transfer
links (w162), and w64 adds SafetyWing. No tours, no car rental, no Klook, no Booking.com.

Hero: an airport terminal at dusk, a plane climbing away and an open passport with a red stamp, no lettering, no people
(tools/hero_scene.py, kind "passport-arrival"). The blog card image public/images/do-i-need-a-visa-for-japan-card-680.webp
is drawn here with Pillow; an existing copy is kept. og:image stays og-default.png.
"""
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import os, re, sys, json, html, subprocess
from urllib.parse import quote

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
BLOG = os.path.join(PUB, "blog")
SITEMAP = os.path.join(PUB, "sitemap.xml")
BLOGLIST = os.path.join(PUB, "blog.html")
TEMPLATE = os.path.join(BLOG, "japan-travel-packing-guide.html")
SLUG = "do-i-need-a-visa-for-japan"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-07"
READ_MIN = 9   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_visa"   # ?src= on our own links from this page

TITLE = "Do I Need a Visa for Japan? 2026/27 Rules by Passport and the eVISA | PackSmart Blog"
H1 = "Do I Need a Visa for Japan?"
DESC = ("Check your passport against Japan's official list of 74 visa-exempt countries: how many days you get, the ePassport "
        "rules, the eVISA and how to apply.")
KEYWORDS = ("Japan visa, do I need a visa for Japan, Japan visa exemption, Japan visa free countries, Japan eVISA, visa issuance "
            "notice, Japan tourist visa, how long can I stay in Japan, JAVES, Japan visa on arrival")
CARD_IMG = SLUG + "-card-680.webp"
CARD_TEXT = ("The 74 visa-free countries and how many days each gets, the passport conditions, the eVISA and what to show "
             "at check-in, from Japan's Ministry of Foreign Affairs.")


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


# ---- the visa-free list, from api/_visa.js (one source for Packy, the visa check and this page)
_js = ("import('" + ROOT + "/api/_visa.js').then(V => console.log(JSON.stringify({ex: V.EXEMPT, online: V.EVISA_ONLINE, "
       "agency: V.EVISA_AGENCY, names: V.PASSPORTS, checked: V.CHECKED})))")
try:
    V = json.loads(subprocess.check_output(["node", "-e", _js], text=True))
except Exception as e:
    die("could not read api/_visa.js: %s" % e)
EX = V["ex"]
if len(EX) != 74:
    die("api/_visa.js has %d visa-exempt entries, MOFA lists 74" % len(EX))
NAMES = dict(V["names"])
# MOFA's regions, in MOFA's order: the first key of each region in api/_visa.js's EXEMPT (which keeps MOFA's order)
REGIONS = [("brunei", "Asia"), ("canada", "North America"), ("argentina", "Latin America and the Caribbean"),
           ("australia", "Oceania"), ("israel", "Middle East"), ("lesotho", "Africa"), ("andorra", "Europe")]
_keys = [e[0] for e in EX]
for k, _ in REGIONS:
    if k not in _keys:
        die("region start not in api/_visa.js: " + k)
_starts = [_keys.index(k) for k, _ in REGIONS] + [len(EX)]
if _starts != sorted(_starts):
    die("api/_visa.js EXEMPT is not in MOFA's region order")
# a short mark for each condition, said in full under the table
def _mark(e):
    c = e[3]
    if not c:
        return ""
    if "registered an ICAO-compliant ePassport" in c:
        return "registered ePassport"
    if "ePassport in compliance" in c:
        return "ePassport"
    if "Machine-Readable Passport" in c:
        return "machine-readable passport"
    if "up to 6 months" in c:
        return "up to 6 months"
    if "personal ID number" in c:
        return "ID number"
    if "HKSAR" in c or "Macao SAR" in c:
        return "SAR passport"
    if "Uruguayan" in c:
        return "old passport version"
    die("unknown condition in api/_visa.js: " + c[:60])


def _cell(e):
    bits = []
    if e[2] != 90:
        bits.append("%d days" % e[2])
    m = _mark(e)
    if m:
        bits.append(m)
    return html.escape(e[1]) + (' <span class="vf-c">(%s)</span>' % ", ".join(bits) if bits else "")


VF_ROWS = "".join(
    '<tr><td>%s</td><td>%s</td></tr>' % (name, ", ".join(_cell(e) for e in EX[_starts[i]:_starts[i + 1]]))
    for i, (_, name) in enumerate(REGIONS))


# ---- official sources, NAMED only (D59: no outbound links except partners). Read from the owner's screenshots and
#      files on 6 and 7 December 2026; the pages' own dates are in docs/research/japan-visa-sources.md.
CHECKED = "Checked 6 December 2026."
SRC = {
    "mofa": "Ministry of Foreign Affairs of Japan (MOFA): Visa (page dated 24 June 2026)",
    "exempt": "MOFA: Exemption of Visa (Short-Term Stay) (page dated 1 September 2025)",
    "evisa": "MOFA: The JAPAN eVISA system (page dated 15 May 2026), FAQ about JAPAN eVISA (dated 11 November 2024) and How to display the visa issuance notice",
    "form": "MOFA: Visa Application Form to Enter Japan",
    "medan": "Consulate-General of Japan in Medan: Informasi Visa (page dated 4 November 2026, read 7 December 2026)",
    "jnto": "Japan National Tourism Organization (JNTO): travel insurance",
    "india": "Embassy of Japan in India: Visa; VFS Global: Japan visa site for India (E-Visa)",
}


def sources(keys, extra=""):
    """A section's sources, gathered into the one Sources list before the FAQ (names only, no links: D59)."""
    for k in keys:
        if k not in SRC:
            die("unknown source key: " + k)
    return '<p class="ps-note" data-src="%s">%s%s</p>' % (" ".join(keys), CHECKED, (" " + extra) if extra else "")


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



# ---------------------------------------------------------------- body content
def esc(s):
    return html.escape(s, quote=False)


FAQ = [
    ("Do I need a visa for Japan?",
     "It depends on your passport. Japan has visa exemption arrangements with 74 countries and regions: with one of their "
     "passports you can visit for a short stay (tourism, business meetings, visiting friends or relatives, no paid work) "
     "without a visa, for up to 90 days, or 30 days for Brunei and Qatar and 15 days for Indonesia and Thailand. Some of them "
     "need an ePassport. Everyone else needs a visa before they travel. Rules can change, so check the Ministry of Foreign "
     "Affairs of Japan's visa page before you book."),
    ("How long can I stay in Japan without a visa?",
     "Up to 90 days for most of the 74 visa-exempt countries and regions, 30 days for Brunei and Qatar, and 15 days for "
     "Indonesia and Thailand, the Ministry of Foreign Affairs says. For Austria, Germany, Ireland, Liechtenstein, Mexico, "
     "Switzerland and the United Kingdom the exemption permits stays of up to 6 months, but to stay more than 90 days you "
     "apply for an extension at a Regional Immigration Bureau before your permitted stay ends."),
    ("Can I get a visa on arrival in Japan?",
     "No. The Ministry of Foreign Affairs says visas are issued at Japan's embassies and consulates abroad and cannot be "
     "obtained when you arrive or while you are in Japan."),
    ("Who can apply for the Japan eVISA?",
     "It depends on where you live, not only on your passport. The JAPAN eVISA is a single-entry tourist visa for up to "
     "90 days. Residents of Australia, Brazil, Cambodia, Canada, Saudi Arabia, South Africa, Taiwan, the United Kingdom and "
     "the United States apply online on the JAPAN eVISA website. Residents of Hong Kong, India, Indonesia, Macau, Mongolia, "
     "the Republic of Korea, Singapore and the United Arab Emirates apply through an accredited agency. Only ordinary "
     "passports, and only for travel by air or by the scheduled ferries from Busan or Shanghai."),
    ("Can I show a screenshot or printout of my Japan eVISA?",
     "No. At check-in you show the visa issuance notice live on your phone or tablet, with internet: you scan the barcode "
     "you were given, enter the details asked and tap Display, and a countdown timer shows the notice is valid. The "
     "Ministry says PDF data, screenshots and printed copies are not accepted."),
    ("How long does a Japan visa take?",
     "About one week once all the documents are in, the Ministry of Foreign Affairs says, and longer if the embassy or "
     "consulate needs to consult the Ministry in Tokyo. Embassies may ask for more documents or an interview, so apply "
     "early."),
    ("Do I need travel insurance for a Japan visa?",
     "None of the official document lists we read asks for it. The Ministry of Foreign Affairs highly recommends travel "
     "medical insurance, and JNTO says it is strongly recommended that all travellers get it. JNTO adds that since 2021, "
     "visitors with unpaid medical bills in Japan may be restricted or refused entry."),
    ("Does a visa or visa exemption guarantee entry to Japan?",
     "No. The Ministry says a visa is one of the requirements for entering Japan and does not guarantee entry: landing "
     "permission is given by the immigration officer when you arrive."),
]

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
    "about": [{"@type": "Thing", "name": "Visa policy of Japan"}, {"@type": "Country", "name": "Japan"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Do I need a visa for Japan?", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer"),
    ("check", "Check your passport"),
    ("visa-free", "Who can visit without a visa"),
    ("conditions", "Passport conditions"),
    ("apply", "If you need a visa"),
    ("evisa", "The JAPAN eVISA"),
    ("longer", "Longer stays, work and study"),
    ("border", "At the border"),
    ("scams", "Fake visa websites"),
    ("india", "Living in India?"),
    ("plan", "Plan the trip"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "check": "Check", "visa-free": "Visa-free list", "conditions": "Conditions", "apply": "Apply",
    "evisa": "eVISA", "longer": "Longer stays", "border": "Border", "scams": "Scams", "india": "India", "plan": "Plan",
    "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("check", "&#128706;", "Check my passport", "The answer for you"),
    ("visa-free", "&#127758;", "Visa-free list", "74 countries, days"),
    ("conditions", "&#128179;", "Passport rules", "ePassport and more"),
    ("apply", "&#128221;", "If you need a visa", "How to apply"),
    ("evisa", "&#128241;", "The eVISA", "Who and how"),
    ("border", "&#9992;&#65039;", "At the border", "What decides entry"),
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


VF_CSS = """<style>
.vf-t{width:100%;border-collapse:collapse;margin:0 0 6px}
.vf-t td,.vf-t th{vertical-align:top;line-height:1.6;padding:10px 14px;text-align:left}
.vf-t th{background:#00C9A7;color:#fff;font-weight:700}
.vf-t td{border-bottom:1px solid #E9ECEF}
.vf-t td:first-child{font-weight:700;white-space:nowrap;padding-right:14px}
.vf-c{color:#a3243b;font-size:.88em;font-weight:600}
.vf-days{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:16px 0 18px}
.vf-day{background:#fff;border:1.5px solid #cdeee5;border-radius:14px;padding:14px 16px;min-width:0}
.vf-day b{display:block;font-size:1.9rem;line-height:1.05;color:#0f0f23;letter-spacing:-.02em}
.vf-day span{display:block;font-size:.92rem;color:#444;margin-top:4px}
.vf-steps{counter-reset:vf;list-style:none;padding:0;margin:14px 0 18px}
.vf-steps li{counter-increment:vf;position:relative;padding:0 0 12px 46px;line-height:1.6}
.vf-steps li::before{content:counter(vf);position:absolute;left:0;top:0;width:32px;height:32px;border-radius:50%;background:#0f0f23;color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:.95rem}
.vf-two{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:14px 0 18px}
.vf-box{background:#fff;border:1.5px solid #cdeee5;border-radius:14px;padding:16px 18px;min-width:0}
.vf-box h3{margin:0 0 6px!important;font-size:1.05rem!important}
.vf-box p{margin:0 0 8px;font-size:.96rem;line-height:1.6}
.vf-box p:last-child{margin:0}
@media(max-width:600px){.vf-days,.vf-two{grid-template-columns:1fr}.vf-t td:first-child{white-space:normal}}
</style>"""

QUICK = """<div class="ps-card" id="quick">
<h2>Quick answer</h2>
<ul>
<li><strong>74 countries and regions</strong> can visit Japan without a visa for a short stay (tourism, business meetings, visiting friends or relatives, no paid work), according to the Ministry of Foreign Affairs of Japan, checked 6 December 2026.</li>
<li><strong>How long:</strong> up to 90 days for most, 30 days for Brunei and Qatar, 15 days for Indonesia and Thailand.</li>
<li><strong>Some need the right passport:</strong> an ePassport for Brazil, Malaysia, Thailand, the United Arab Emirates and others; Indonesia and Qatar register theirs with Japan first.</li>
<li><strong>Everyone else needs a visa before they travel.</strong> There is no visa on arrival, and you cannot get one inside Japan.</li>
<li><strong>The tourist eVISA</strong> depends on where you live: online for residents of nine countries and regions, through an accredited agency in eight more.</li>
<li><strong>Neither a visa nor an exemption guarantees entry:</strong> the immigration officer decides when you land.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From the Ministry of Foreign Affairs of Japan&rsquo;s own pages, as named under Sources. Rules can change, so check them before you book.</p>
</div>"""

CHECK = """<h2 id="check">Check your passport</h2>
<p>Pick your passport and the country you live in. The answer comes from the same official list as the rest of this page, with the way to apply from where you live if you need a visa.</p>
<!-- ps-visa:start --><!-- ps-visa:end -->"""

VISAFREE = ("""<h2 id="visa-free">Who can visit without a visa</h2>
<p>Japan has reciprocal visa exemption arrangements with 74 countries and regions, the Ministry of Foreign Affairs says. With one of their passports you need no visa for a short stay: &ldquo;tourism, business, visiting friends or relatives, etc. that does not include remunerative activities&rdquo;.</p>
<div class="vf-days">
<div class="vf-day"><b>90 days</b><span>Most of the 74 countries and regions</span></div>
<div class="vf-day"><b>30 days</b><span>Brunei and Qatar</span></div>
<div class="vf-day"><b>15 days</b><span>Indonesia and Thailand</span></div>
</div>
<div class="ps-scroll"><table class="vf-t">
<thead><tr><th>Region</th><th>Passports (90 days unless marked)</th></tr></thead>
<tbody>""" + VF_ROWS + """</tbody></table></div>
<p style="font-size:.92rem;color:#555;">The marks in red are conditions from the Ministry&rsquo;s notes: see <a href="#conditions" style="color:#0a8f78;">Passport conditions</a>, and for &ldquo;up to 6 months&rdquo; <a href="#longer" style="color:#0a8f78;">Longer stays</a>. A country not in this table is not on the list, so its passport needs a visa.</p>
""" + sources(["exempt", "mofa"]))

CONDITIONS = """<h2 id="conditions">Passport conditions</h2>
<p>For some countries the exemption holds only with a certain passport. In the Ministry&rsquo;s notes:</p>
<ul>
<li><strong>Registered ePassport (Indonesia and Qatar):</strong> visas are not required only for holders who have registered an ICAO-compliant ePassport with Japan&rsquo;s diplomatic missions. The registration is valid for three years, or until the passport expires. In Indonesia you can register online on the JAVES site and receive a Visa Exemption Registration Notice; then you do not need to go to the visa centre for the sticker, the Consulate-General of Japan in Medan says.</li>
<li><strong>ePassport (Brazil, Montenegro, Panama, Paraguay, Peru, Serbia, Thailand, the United Arab Emirates):</strong> only for holders of an ICAO-standard ePassport. Without one, get a visa in advance, &ldquo;otherwise will be refused to enter Japan&rdquo;.</li>
<li><strong>ePassport (Malaysia):</strong> only ePassport holders are exempt; others are advised to get a visa in advance, or they will be strictly examined and may be refused entry.</li>
<li><strong>Machine-readable passport (Barbados, Lesotho, Turkiye):</strong> only for holders of an ICAO-standard machine-readable passport; others are advised to get a visa in advance.</li>
<li><strong>Hong Kong and Macao:</strong> HKSAR passports, or British National Overseas passports with the right of residence in Hong Kong; Macao SAR passports.</li>
<li><strong>Taiwan:</strong> limited to passport holders with a personal ID number.</li>
<li><strong>Uruguay:</strong> the new ordinary passport issued after 16 April 2025 without a place of birth is not recognised as valid; the old version still qualifies.</li>
<li><strong>Colombia</strong> is not on the list: the Ministry advises Colombian nationals to get a visa in advance, or they will be strictly examined and may be refused entry.</li>
</ul>
""" + sources(["exempt", "medan"])

APPLY = """<h2 id="apply">If you need a visa</h2>
<p>The visa for a holiday is the short-term stay visa: up to 90 days, with no paid work. It is issued only at Japan&rsquo;s embassies and consulates abroad, never on arrival or inside Japan. The Ministry&rsquo;s steps:</p>
<ol class="vf-steps">
<li><strong>Find the embassy or consulate for where you live.</strong> Each mission&rsquo;s own website has its requirements, which &ldquo;may vary depending on the local situation&rdquo; and the purpose of your visit.</li>
<li><strong>Prepare the documents</strong> it lists. If someone in Japan invites you or guarantees your trip, they send their documents to you, not to the Ministry or the embassy.</li>
<li><strong>Apply</strong> where the mission says: at its consular section, an accredited agency, a Japan Visa Application Centre, or online.</li>
<li><strong>Wait about one week,</strong> once everything is in. It can take longer if the mission consults the Ministry in Tokyo, and it may ask for more documents or an interview.</li>
<li><strong>Get the result:</strong> the mission or the accredited agency tells you.</li>
</ol>
<p><strong>The form:</strong> the Ministry&rsquo;s visa application form takes a 45&nbsp;mm by 35&nbsp;mm photo and asks for your passport details, the purpose and length of your stay, your arrival date, port and airline, where you will stay, your previous stays in Japan, your job, and anyone who guarantees or invites you, plus six yes-or-no questions on past convictions and deportation.</p>
""" + sources(["mofa", "form"])

EVISA = """<h2 id="evisa">The JAPAN eVISA</h2>
<p>The JAPAN eVISA is a single-entry short-term visa for tourism, for up to 90 days. Who can get one depends on where you live:</p>
<div class="vf-two">
<div class="vf-box"><h3>Apply online yourself</h3><p>Residents of Australia, Brazil, Cambodia, Canada, Saudi Arabia, South Africa, Taiwan, the United Kingdom and the United States, on the JAPAN eVISA website.</p></div>
<div class="vf-box"><h3>Apply through an accredited agency</h3><p>Residents of Hong Kong, India, Indonesia, Macau, Mongolia, the Republic of Korea (except the area of the Consulate-General in Jeju), Singapore and the United Arab Emirates. Check the website of the Japanese embassy or consulate for your area.</p></div>
</div>
<p>China, the Philippines and Viet Nam have their own conditions. For visits to family or friends, business, study, work or transit, apply on paper at the embassy or consulate; that visa is a sticker in your passport.</p>
<ul>
<li><strong>Only ordinary passports,</strong> and only for travel by air or on the scheduled passenger ferries between Japan and Busan or Shanghai.</li>
<li><strong>You may be asked to come in</strong> to the embassy or consulate for an interview.</li>
<li><strong>An incomplete application is cancelled</strong> without processing, and you apply again.</li>
</ul>
<div class="ps-warn" role="note">
<strong class="h">At check-in: the notice on your phone, live</strong>
<p>There is no sticker in your passport. When you check in for your flight you show the &ldquo;visa issuance notice&rdquo; on your phone or tablet, with internet. PDF data, screenshots and printed copies are not accepted, the Ministry says.</p>
<p>How it works, on the Ministry&rsquo;s instruction sheet: the agency gives you a &ldquo;Visa Issuance Notice&rdquo; (printed or PDF) with a two-dimensional barcode. Scan the barcode with your phone, enter the details it asks for and tap &ldquo;Display&rdquo;. The notice appears with a countdown timer at the top right; the running timer is what shows it is valid.</p>
</div>
""" + sources(["evisa"])

LONGER = """<h2 id="longer">Longer stays, work and study</h2>
<ul>
<li><strong>Work, study or more than 90 days:</strong> you should in principle get a Certificate of Eligibility from the Immigration Services Agency of Japan before you apply for the visa, the Ministry says.</li>
<li><strong>Up to 6 months on an exemption:</strong> for Austria, Germany, Ireland, Liechtenstein, Mexico, Switzerland and the United Kingdom the exemption permits stays of up to 6 months. To stay more than 90 days, apply for an extension to the Ministry of Justice (a Regional Immigration Bureau) before your permitted stay ends.</li>
<li><strong>No paid work</strong> on a short-term stay, with a visa or without one.</li>
</ul>
""" + sources(["mofa", "exempt"])

BORDER = """<h2 id="border">At the border</h2>
<ul>
<li><strong>Entry is decided on arrival.</strong> &ldquo;A visa is one of the requirements for entering Japan ... and it does not guarantee to enter Japan&rdquo;: the landing permission is granted by the immigration officer at the port of entry. The form&rsquo;s own declaration says the same of your period of stay.</li>
<li><strong>Travel medical insurance:</strong> the Ministry highly recommends it, and JNTO says &ldquo;It is strongly recommended that all travelers to Japan get travel insurance&rdquo;. It is not a visa requirement in any document list we read. JNTO adds that since 2021, foreigners with unpaid medical bills in Japan may be restricted or refused entry.</li>
<li><strong>Emergencies in Japan:</strong> ambulance <a href="tel:119">119</a>.</li>
</ul>
""" + sources(["mofa", "form", "jnto"])

SCAMS = """<h2 id="scams">Fake visa websites</h2>
<p>The Ministry warns of &ldquo;fraudulent website, social media, and emails in an attempt to extract payments from visa applicants&rdquo;, and of fraud websites that look like the JAPAN eVISA website. Apply only through the official JAPAN eVISA website, your embassy or consulate, or the agency it names. PackSmart is not a visa agent and takes no applications.</p>
""" + sources(["mofa", "evisa"])

INDIA = """<h2 id="india">Living in India?</h2>
<p>Residents of India, Indian and foreign nationals, apply at the Japan Visa Application Centres run by VFS Global, which have taken eVISA applications since 1 April 2024: you submit there as before and receive the visa in electronic form. Our <a href="/blog/japan-travel-packing-guide-from-india?src=__SRCQ__#visa">Japan from India guide</a> has the documents list, timing, family visits, students and the multiple-entry visa.</p>
""".replace("__SRCQ__", SRCQ) + sources(["india", "evisa"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Once the visa is sorted: our <a href="/blog/international-travel-checklist?src=__SRCQ__">trip checklist</a> puts the tasks before you fly in order, with dates. Our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises the trip from official prices where they exist. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

_PG = ("<a class=\"ps-btn2\" href=\"/%s-pocket?src=__SRCQ__\" onclick=\"try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}\" "
       "style=\"display:inline-block;text-decoration:none;margin:0 8px 8px 0;\">%s</a>")
SAVE_BOX = ("""<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">For the day you land: airport Pocket Guides, no app, works offline</h3>
<p>Immigration, customs, SIM, trains and buses into the city, on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p>""" + "\n".join(_PG % (k, n) for k, n in (("narita", "Narita Airport Pocket Guide"), ("haneda", "Haneda Airport Pocket Guide"),
                                           ("kix", "Kansai Airport Pocket Guide"))) + """</p>
<p style="margin:0;"><a href="/pocket-guides?src=__SRCQ__">All Pocket Guides &rarr;</a></p>
</div>""").replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Every rule on this page comes from the Ministry of Foreign Affairs of Japan&rsquo;s own pages, the Consulate-General of Japan in Medan (for JAVES), JNTO (for insurance) and, for the India paragraph, the Embassy of Japan in India and VFS Global&rsquo;s Japan site, read on 6 and 7 December 2026. PackSmart is not a visa agent and is not linked to any embassy or visa centre. There are no fees on this page: they differ by country and the embassy or consulate gives them. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>7 Dec 2026:</strong> first version.</li>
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
    + _card("Japan Travel &amp; Packing Guide", "Seasons, what to pack, entry rules, trains, money and manners for a first trip.", "/blog/japan-travel-packing-guide", "Destination Guide")
    + _card("International Travel Checklist", "The tasks before you fly, in order, with dates for Japan, the UK and the USA.", "/blog/international-travel-checklist", "Travel Tips")
    + _card("Japanese Etiquette for Visitors", "Shoes, trains, temples, baths and the city fines that visitors can break.", "/blog/japan-etiquette", "Travel Tips")
    + '    </div>\n</div>')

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
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published December 7, 2026 · Last updated December 2026 · Facts checked 6 Dec 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    WARN_CSS,
    VF_CSS,
    '<p>Whether you need a visa for Japan depends on your passport, and for the tourist eVISA on where you live. This page '
    'puts the Ministry of Foreign Affairs of Japan&rsquo;s own answers in one place: the 74 countries and regions that can '
    'visit without a visa and for how many days, the passport conditions, how to apply if you need a visa, and the eVISA you '
    'show live on your phone at check-in.</p>',
    toc_html,
    QUICK,
    CHECK,
    VISAFREE,
    CONDITIONS,
    APPLY,
    EVISA,
    LONGER,
    BORDER,
    SCAMS,
    INDIA,
    PLAN,
    SAVE_BOX,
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
SOURCES = ('<h2 id="sources">Sources</h2>\n<p>Every rule on this page comes from the official sources below, '
           'read on 6 December 2026 (the Medan consulate&rsquo;s page on 7 December). Visa rules change, so check them for your trip.</p>\n'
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
    ld(ld_faq),
    "</head>",
    "<body>",
    "\n".join(t[NAV0:NAV1 + 1]),
    "",
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "passport-arrival", 7 Dec 2026)
    __import__("hero_scene").scene("passport-arrival"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Travel Tips • Japan · Published 7 Dec 2026 · __READ__ min read</div>',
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

# GA4 click names for the Sakura and Japan Bullet Train partner links (idempotent)
for _dom, _nm in (("p.sakuramobile.jp", "Sakura_Mobile"), ("japan-bullettrain.com", "Japan_Bullet_Train"), ("klook.tpo.lu", "Klook")):
    if "'%s'" % _dom not in page:
        page = page.replace("'klook.tpx.li': 'Klook',", "'%s': '%s',\n        'klook.tpx.li': 'Klook'," % (_dom, _nm), 1)
    if "'%s'" % _dom not in page:
        die("could not add %s to the affiliate click map" % _dom)


_vis = re.sub(r"<script[^>]*>.*?</script>", "", BODY, flags=re.S)
_vis = re.sub(r"<style[^>]*>.*?</style>", "", _vis, flags=re.S)
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
# global page: India only in its own section (the visa check's India details are w162's, shown only to residents of India)
_no_india = _text.replace(re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", INDIA.split('<p class="ps-note"')[0]))), "")
for _w in ("₹", "INR", "rupee", "Aadhaar", "lakh"):   # VFS Global is named in the India section, the Sources and About
    if _w in _no_india:
        die("India-only wording outside the India section: %r" % _w)
# no prices or fees in our own words
_money = re.findall(r"(?:¥|￥|₹|\$|€|£)\s?\d|\d[\d,]*\s?(?:yen|円|INR|USD|rupees?)\b", _text)
if _money:
    die("a price or fee in the body copy: %r" % _money[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥|₹|\$|€|£)\s?\d|\d[\d,]*\s?(?:yen|円|INR|USD)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# what the note requires, said; and its "Not verified" list kept off the page
for _need in ("74 countries and regions", "15 days for Indonesia and Thailand", "30 days for Brunei and Qatar", "does not guarantee",
              "cannot get one inside Japan", "screenshots and printed copies are not accepted", "countdown timer", "JAVES",
              "Certificate of Eligibility", "up to 6 months", "not a visa requirement", "not a visa agent", "Rules can change",
              "Busan or Shanghai", "16 April 2025"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
for _w in ("JAVES takes", "javes.", "5 working days", "at least 5", "visa on arrival is available", "screenshot of the JAVES",
           "insurance is required", "required insurance", "180 days"):
    if _w.lower() in _text.lower():
        die("not verified, keep off the page: %r" % _w)
if len(re.findall(r"<tr><td", BODY)) != len(REGIONS):
    die("the visa-free table does not have one row per region")
_listed = sum(len(re.sub(r'<span class="vf-c">.*?</span>', "", r).split(", ")) for r in re.findall(r'<td data-label="Passports[^"]*">(.*?)</td>', page))
if _listed != 74:
    die("the visa-free table lists %d passports, MOFA 74" % _listed)
# quiet tone
_plain = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", _vis.replace(share, ""))))
if "!" in _plain:
    die("exclamation mark in the visible text: %r" % _plain[max(0, _plain.index("!") - 60):_plain.index("!") + 5])
for _w in ("must-see", "hidden gem", "stunning", "breathtaking", "amazing", "hassle-free", "guaranteed approval", "fast-track"):
    if _w in _plain.lower():
        die("hype word in the visible text: %r" % _w)
# the Pocket Guide wording (CLAUDE.md)
for _w in ("Install", "the app", "free Pocket Guide", "Pocket Guide app"):
    if re.search(r"\b%s\b" % re.escape(_w), _text):
        die("Pocket Guide wording: %r" % _w)
# D47: no partner names in our own words
for _p in ("GetYourGuide", "Airalo", "Klook", "Arigato", "DiscoverCars", "Discover Cars", "Welcome Pickups", "Booking.com"):
    if _p.lower() in _text.lower():
        die("partner name in our own words: " + _p)
if re.search(r"__[A-Z][A-Z_]+__", page):
    die("placeholder left in the page: %r" % re.search(r"__[A-Z][A-Z_]+__", page).group(0))
# no outbound links in the body (D59): the visa check's partner links come from w162
for _h in re.findall(r'<a [^>]*href="(https?://[^"]+)"', BODY):
    if not re.match(r"https?://(www\.)?(packsmartapp\.com|wa\.me|api\.whatsapp\.com|twitter\.com|x\.com|www\.facebook\.com|facebook\.com|www\.linkedin\.com|pinterest\.com|www\.pinterest\.com)", html.unescape(_h)):
        die("outbound link in the body: " + _h[:120])
if page.count("<!-- ps-visa:start -->") != 1 or page.count("<!-- ps-visa:end -->") != 1:
    die("the visa check markers are not on the page exactly once")
for _p in ("narita-pocket.html", "haneda-pocket.html", "kix-pocket.html", "pocket-guides.html", "japan.html", "japan-budget.html",
           "blog/international-travel-checklist.html", "blog/japan-travel-packing-guide-from-india.html", "blog/japan-travel-packing-guide.html",
           "blog/japan-etiquette.html", "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/okinawa-guide" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Okinawa card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Do I need a visa for Japan: title card with an open passport and a plane at dusk" width="680" height="340" loading="lazy">\n'
            '            <div class="blog-card-body">\n'
            '                <span class="tag">Travel Tips</span>\n'
            '                <h2>%s</h2>\n'
            '                <p>%s</p>\n'
            '                <span class="meta">December 7, 2026 &middot; %d min read</span>\n'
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
    """A dark title card like the other route cards: the question, and an open passport with a red stamp."""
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
    d.text((44 * S, 62 * S), "Do I need a", font=ImageFont.truetype(fb, 40 * S), fill=(255, 255, 255))
    d.text((44 * S, 112 * S), "visa for Japan?", font=ImageFont.truetype(fb, 40 * S), fill=(255, 255, 255))
    d.text((46 * S, 182 * S), "74 visa-free countries", font=ImageFont.truetype(fb, 22 * S), fill=(220, 226, 246))
    d.text((46 * S, 224 * S), "Days, ePassports, the eVISA", font=ImageFont.truetype(fr, 19 * S), fill=(201, 209, 240))

    def P(pts, c):
        d.polygon([(x * S, y * S) for x, y in pts], fill=c)

    def E(box, c, w=0, o=None):
        d.ellipse(tuple(v * S for v in box), fill=c, outline=o, width=w * S)
    P(((452, 210), (560, 196), (560, 312), (452, 322)), (244, 241, 232))                     # left page
    P(((560, 196), (664, 204), (664, 318), (560, 312)), (251, 248, 240))                     # right page
    d.line([(560 * S, 196 * S), (560 * S, 312 * S)], fill=(201, 194, 174), width=2 * S)
    d.rectangle(tuple(v * S for v in (470, 224, 500, 262)), fill=(201, 211, 234))           # photo
    for y in (232, 246, 260):
        d.line([(508 * S, y * S), (548 * S, (y - 2) * S)], fill=(185, 178, 158), width=3 * S)
    for y in (280, 296):
        d.line([(470 * S, y * S), (548 * S, (y - 2) * S)], fill=(185, 178, 158), width=3 * S)
    E((582, 226, 642, 286), None, 4, (233, 69, 96))                                           # stamp
    E((594, 238, 630, 274), None, 2, (233, 69, 96))
    E((560, 40, 620, 100), (233, 69, 96))                                                     # sun
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-visapage-link): a sentence after the Japan travel guide's visa list. Checked before writing.
CALLOUT = ('<p class="ps-visapage-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
           'font-size:0.92rem;margin:20px 0;">%s</p>')
LINK_A = '<a href="/blog/%s?src=%%s" style="color:#00C9A7;text-decoration:underline;">%%s</a>' % SLUG
_TIP = '<div class="tip-box">\n    <strong>Pro Tip:</strong> Use the Visit Japan Web portal'
LINKS = [
    ("japan-travel-packing-guide.html", _TIP,
     CALLOUT % ("Not sure about your passport? " + LINK_A % ("japan_guide_visa", "Do I need a visa for Japan?")
                + " has the 74 visa-free countries with the days each gets, the passport conditions and the eVISA.") + "\n\n" + _TIP),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-visapage-link" in _txt:
        continue
    if _txt.count(_old) != 1:
        die("link anchor not found once in %s: %r" % (_f, _old[:60]))
    link_writes.append((_path, _f, _txt.replace(_old, _new, 1)))


make_card_img(write=False)

# ---- write (all checks passed). The visa check is kept: w162 fills the markers, so an existing block is carried over.
changed = []
_n = make_card_img(write=True)
if _n:
    changed.append(_n)
old = open(OUT, encoding="utf-8").read() if os.path.isfile(OUT) else None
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
    changed.append(_f + " (link to the visa page)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
