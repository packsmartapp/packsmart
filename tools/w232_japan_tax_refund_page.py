#!/usr/bin/env python3
"""
w232: new page /blog/japan-tax-refund-guide, "Japan Tax Refund at the Airport: The 2026 System, Step by Step"
(19 Dec 2026, B392, owner: "yes do that" to "Japan tax refund at the airport: the new 2026 system, step by step";
travellers ask how the new system works, e.g. after missing the Visit Japan Web refund confirmation). A task page
like w230 (Visit Japan Web): since 1 November 2026 a visitor pays the consumption tax at the shop and gets it back after
Japan Customs confirms at departure that the goods leave Japan. What changed, what counts (5,000 yen or more, tax
excluded, per store per day, the official threshold, stated as a rule with its source), what to do at the shop, the
kiosk at the airport step by step (HowTo), the online check with Visit Japan Web at seven airports, bags, connections
and ships, missing or used items, getting the money (Haneda's machines), and a "Before you go" step (eSIM, airport
transfer, travel medical insurance; placements taxrefund-next-*).

Run from the repo root:  python3 tools/w232_japan_tax_refund_page.py   (right after w230 in CLAUDE.md's order: it adds a
line to the Visit Japan Web page, which w230 rewrites)
Then: w64, w88, w89, w65, w66, w69, w75 (Packy, topic "japan", starters "guide"), w76, w77, w79, w87, w92, w173, w137,
w121, w97, w72, w179, w226 and the chain (w175, w200, w195, w196, w198, w199).
A card on /blog after the Visit Japan Web card and a sitemap entry (this script). Links in (marker ps-taxrefund-link,
idempotent, checked before writing): the Visit Japan Web page's tax-free section, the Japan travel guide's tax-free
quick fact, and the "Shopped tax-free?" lines of the Narita, Haneda and Kansai Airport guides.

Facts: ONLY from docs/research/japan-tax-refund-sources.md (Japan Customs' Tax Exemption (Refund) Program pages, its
leaflet and kiosk map page, the Japan Tourism Agency's Japan Tax-free Shop site and FAQ, the National Tax Agency's guide
to the online procedure, Haneda Airport's tax refund page and JNTO), read 19 December 2026. Each sentence in MUST must
still be in the note, or the run fails. Its "Not verified" list is obeyed: no refund amounts, fees or timings, no way to
claim after leaving Japan promised or ruled out, nothing on an entry stamp, no kiosk places beyond Haneda's Terminal 1
line. No prices in the body: only the two official thresholds, "5,000 yen or more (tax excluded)" and "1,000,000 yen or
more", stated as rules. "Rules can change": hedged. PackSmart is not linked to Japan Customs or any government office.

Partner blocks: the "Before you go" tiles (eSIM, airport transfer, SafetyWing with the shared Japan guides campaign
ari---blog---japan-guides---dec-2026, as w89 sets) and w64's SafetyWing box. No tours, no car rental, no Klook, no
Booking.com.

Hero: the drawn passport-at-arrival scene (tools/hero_scene.py, kind "passport-arrival"; the passport is what the kiosk
reads). The blog card image public/images/japan-tax-refund-guide-card-680.webp is drawn here with Pillow (a receipt
with a green tick); an existing copy is kept. og:image stays og-default.png.
"""
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import os, re, sys, json, html, subprocess
from urllib.parse import quote
import tile_icons

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
BLOG = os.path.join(PUB, "blog")
SITEMAP = os.path.join(PUB, "sitemap.xml")
BLOGLIST = os.path.join(PUB, "blog.html")
TEMPLATE = os.path.join(BLOG, "japan-travel-packing-guide.html")
NOTE = os.path.join(ROOT, "docs", "research", "japan-tax-refund-sources.md")
SLUG = "japan-tax-refund-guide"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-19"
READ_MIN = 8   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_taxrefund"   # ?src= on our own links from this page

TITLE = "Japan Tax Refund at the Airport: 2026 Step by Step | PackSmart Blog"
H1 = "Japan Tax Refund at the Airport: The 2026 System, Step by Step"
DESC = ("Japan's tax-free shopping is a refund since November 2026: what counts, the kiosk before check-in, Visit Japan "
        "Web, your bags and how the money comes back.")
KEYWORDS = ("Japan tax refund, Japan tax free 2026, Japan tax refund airport, Japan tax refund kiosk, tax free shopping "
            "Japan refund method, Visit Japan Web tax refund, Japan tax refund Haneda, Japan tax refund Narita, Japan "
            "consumption tax refund tourist, Japan tax free minimum")
CARD_IMG = SLUG + "-card-680.webp"
CARD_TEXT = ("Since November 2026 you pay the tax and get it back as you leave: what counts, the kiosk before check-in, "
             "Visit Japan Web and how the money comes back.")
# the two official thresholds the page may state (Japan Customs, the Japan Tourism Agency); any other yen figure fails
ALLOWED_FIGURES = ("5,000 yen or more (tax excluded)", "1,000,000 yen or more")


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


# ---- the note must still say what the page says
if not os.path.isfile(NOTE):
    die("research note missing: " + NOTE)
_note = re.sub(r"\s+", " ", open(NOTE, encoding="utf-8").read())
MUST = [
    "for purchases made on or after November 1, 2026, the system will shift to the Refund Method",
    "Purchasers will buy tax-free goods at tax-inclusive prices at tax-free shops.",
    "have been able to buy items at tax-exclusive prices (tax-free)",
    "Purchases totaling 5,000 yen or more (tax excluded) per store per day are eligible.",
    "Gold and platinum bullion and items exempt from consumption tax are excluded.",
    "items that you can personally carry",
    "if consumables such as food, beverages, or cosmetics are consumed in Japan, you will not be eligible",
    "can be combined at the procedure counter",
    "please inquire directly with the shop regarding whether overseas shipping is available",
    "If tax-exempt goods are shipped separately before customs confirmation, you will not receive a refund.",
    "Within 90 days from the date of purchase",
    "(Green Result)",
    "(Red Result)",
    "The procedure must be completed before check-in (baggage drop)",
    "Follow the instructions on the screen.",
    "either checked in or carried with you",
    "you cannot retrieve baggage once it has been checked",
    "if you check tax-exempt goods before completing the procedure, you will not be eligible for a tax refund.",
    "only takes a few seconds",
    "please arrive at the airport or seaport early",
    "neither the airline nor customs will provide compensation",
    "international departure lobby before baggage check-in",
    "Tax Refund Kiosks are not available on a permanent basis at some airports and seaports.",
    "you must complete the procedure at the departure airport (the final airport from which you leave Japan)",
    "carry your purchased tax-exempt goods as carry-on baggage",
    "It is not always necessary to have or present receipts",
    "certificate of authenticity or warranty",
    "unit price of 1,000,000 yen or more excluding tax",
    "If you are not in possession of even one",
    "you must declare this to a customs officer (at the counter)",
    "you will be subject to penalties",
    "At Narita, Haneda, Kansai, Chubu Centrair International Airport, Fukuoka, New Chitose, and Naha airports",
    "Customs_WiFi_For_TaxRefund",
    "jcustoms",
    "If you are unable to complete the procedure using VJW, please use the Tax Refund Kiosk.",
    '"Temporary Visitor," "Diplomat," or "Official,"',
    "your refund will be issued by the tax-free or other relevant retailer through the method you registered",
    "Instructions will be provided at the tax-free shop when you purchase tax-free goods.",
    "Specific refund methods vary depending on the tax-free shop",
    "There is no Tax refunds service in Terminal 1.",
    "refunds (cash) after customs confirmation are collected in the area after departure",
    "The sales tax refund will be given to you in cash (Japanese yen) on the spot.",
    "about one minute",
    "Some duty-free shops are not eligible for refunds under this service.",
    "the procedure cannot be completed at domestic ports of call along the way",
    "(If the procedure cannot be completed, a refund will not be issued.)",
    "It is strongly recommended that all travelers to Japan get travel insurance",
]
for _m in MUST:
    if _m not in _note:
        die("japan-tax-refund-sources.md no longer says %r" % _m)


# ---- official sources, NAMED only (D59: no outbound links except partners)
CHECKED = "Checked 19 December 2026."
SRC = {
    "customs": "Japan Customs: Tax Exemption (Refund) Program for Foreign Visitors, and its leaflet, the Tax Exemption (Refund) Procedure Guide for Foreign Visitors",
    "vjw": "Japan Customs: Online Procedure Details (Tax Exemption (Refund) Program for Foreign Visitors)",
    "map": "Japan Customs: Locations of Tax Refund Kiosks and Customs Inspection Areas",
    "jta": "Japan Tourism Agency, Japan Tax-free Shop site: What is the Refund Method? and its FAQ (Purchasing Tax-Free Goods; Departure Procedures and Customs Confirmation; Tax Refund Procedures)",
    "nta": "National Tax Agency: Guide to Online Customs Verification Procedures (Verification of Items Taken Out of Japan Upon Departure)",
    "haneda": "Haneda Airport: Tax Refund",
    "jnto": "Japan National Tourism Organization (JNTO): Japan's tax exemption, and its travel insurance page",
}


def sources(keys, extra=""):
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
    ("How does the Japan tax refund work since November 2026?",
     "For purchases made on or after 1 November 2026 you pay the tax-inclusive price at a tax-free shop. When you leave "
     "Japan, Japan Customs confirms that the goods are going with you, and then the shop or its refund service pays the "
     "tax back by the method you registered. Rules can change, so check before you travel."),
    ("What is the minimum spend for a tax refund in Japan?",
     "Japan Customs: purchases totaling 5,000 yen or more (tax excluded) per store per day are eligible. Where shops "
     "use a shared procedure counter, purchases at several stores on the same day can be added together there."),
    ("Where do I claim the tax refund at the airport?",
     "At a tax refund kiosk in places such as the international departure lobby, before baggage check-in. At Narita, "
     "Haneda, Kansai, Chubu Centrair, Fukuoka, New Chitose and Naha you can also do it online with Visit Japan Web, on "
     "the customs Wi-Fi before security. Haneda says there is no tax refund service in Terminal 1."),
    ("Can I check in my bags before the tax refund?",
     "Not with the tax-free goods in them. You need every tax-free item with you for the procedure, checked baggage "
     "cannot be taken back out for it, and Japan Customs says goods checked in before the procedure are not eligible "
     "for a refund. After the procedure they can go in the hold."),
    ("How long do I have to claim the refund?",
     "The customs check has to happen when you leave Japan, within 90 days from the date of purchase."),
    ("Do I need my receipts at the airport?",
     "Not always: the Japan Tourism Agency says receipts are not always needed at the kiosk or the inspection area, "
     "but customs may ask to see them, so keep them. For an item of 1,000,000 yen or more (unit price, tax excluded), "
     "customs may ask for a certificate of authenticity or the warranty."),
    ("Can I get the tax refund in cash?",
     "It depends on the shop: refund methods vary from shop to shop, so ask when you buy. At Haneda, self-service "
     "refund machines after departure pay cash in yen on the spot, but some tax-free shops are not covered."),
    ("I ate some of the snacks I bought tax-free. What now?",
     "Tell a customs officer at the counter instead of using the kiosk. Customs checks per receipt: if even one item "
     "from a purchase is missing, nothing on that receipt can be confirmed for a refund."),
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
    "about": [{"@type": "Thing", "name": "Tax-free shopping in Japan"}, {"@type": "Country", "name": "Japan"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Japan tax refund, step by step", "item": URL},
    ],
}

# the kiosk steps at the airport, from Japan Customs' leaflet and the Japan Tourism Agency; the HowTo is made from them.
# Words in bold are the official names and must be in the note.
STEPS = [
    ("Get to the airport early",
     "The kiosk itself only takes a few seconds, the Japan Tourism Agency says, but if customs wants to see the goods "
     "you show them to an officer, so it asks you to arrive early. Do all of this before you check in."),
    ("Find a tax refund kiosk before check-in",
     "The kiosks are in places such as the international departure lobby, before baggage check-in. Japan Customs has "
     "maps for many airports and seaports; at some there is no map or no permanent kiosk, so ask a customs officer there."),
    ("Scan your passport, with every item you bought",
     "Within 90 days of the purchase date, with all your tax-free goods with you and not in a checked bag, scan your "
     "passport at the kiosk and follow the instructions on the screen."),
    ("Green or red",
     "A <b>Green Result</b> means no inspection is needed: the customs check is done. A <b>Red Result</b> means you take "
     "your tax-free goods to the customs inspection area for verification."),
    ("Check in and go to the gate",
     "Once the procedure is complete, check in as normal. The tax-free goods can go in the hold or with you."),
    ("Get your refund",
     "The tax-free shop or its refund service pays you back by the method you registered when you bought. At Haneda, "
     "self-service machines after departure pay cash in yen."),
]
# the online procedure, in the National Tax Agency's order
ONLINE_STEPS = [
    ("Set up Visit Japan Web before the airport",
     "Register and have it ready to use before the customs check. The online procedure is only for visitors whose "
     "status of residence is Temporary Visitor, Diplomat or Official."),
    ("Connect to the customs Wi-Fi",
     "In the international departure lobby, before security: network <b>Customs_WiFi_For_TaxRefund</b>, password "
     "<b>jcustoms</b>."),
    ("Tap Refund Procedure",
     "Log in to Visit Japan Web and tap <b>Refund Procedure</b>."),
    ("Check your purchases and confirm",
     "Review the purchase records it shows and tap <b>Confirm</b>."),
    ("Check the result",
     "If the status is <b>Not Completed</b>, go to the customs inspection area for verification."),
]
for _t, _b in STEPS + ONLINE_STEPS:
    for _btn in re.findall(r"<b>(.*?)</b>", _b):
        _btn = html.unescape(_btn)
        if _btn not in _note:
            die("official name not in the note: %r" % _btn)

ld_howto = {
    "@context": "https://schema.org",
    "@type": "HowTo",
    "name": "How to claim the Japan tax refund at the airport",
    "description": "Japan's refund method from 1 November 2026: the customs check at a tax refund kiosk before you check in, then the refund from the shop.",
    "step": [{"@type": "HowToStep", "position": i + 1, "name": t,
              "text": html.unescape(re.sub(r"<[^>]+>", "", b))} for i, (t, b) in enumerate(STEPS)],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer"),
    ("changed", "What changed"),
    ("counts", "What counts"),
    ("shop", "At the shop"),
    ("steps", "At the airport, step by step"),
    ("online", "Online with Visit Japan Web"),
    ("bags", "Bags, connections and ships"),
    ("missing", "Missing, used or expensive items"),
    ("money", "Getting the money"),
    ("before", "Before you go"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "changed": "What changed", "counts": "What counts", "shop": "At the shop",
    "steps": "At the airport", "online": "Visit Japan Web", "bags": "Bags", "missing": "Missing items",
    "money": "The money", "before": "Before you go", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("steps", "&#9992;&#65039;", "At the airport", "The kiosk, step by step"),
    ("online", "&#128241;", "Visit Japan Web", "Do it on your phone"),
    ("counts", "&#128717;&#65039;", "What counts", "Which buys qualify"),
    ("bags", "&#129523;", "Your bags", "Before you check in"),
    ("missing", "&#9888;&#65039;", "Missing items", "One receipt, all or nothing"),
    ("money", "&#128179;", "The money", "Who pays it back"),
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


VJW_CSS = """<style>
.vj-steps{counter-reset:vj;list-style:none;padding:0;margin:14px 0 18px}
.vj-steps li{counter-increment:vj;position:relative;padding:0 0 16px 50px;line-height:1.65}
.vj-steps li::before{content:counter(vj);position:absolute;left:0;top:0;width:34px;height:34px;border-radius:50%;background:#0f0f23;color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:.98rem}
.vj-steps li>strong{display:block;font-size:1.08rem;color:#0f0f23;margin:4px 0 2px}
.vj-steps b{font-weight:700;color:#0a6b5a}
.vj-ready{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:14px 0 18px}
.vj-ready div{background:#fff;border:1.5px solid #cdeee5;border-radius:14px;padding:14px 16px;min-width:0}
.vj-ready h3{margin:0 0 6px!important;font-size:1.02rem!important}
.vj-ready p{margin:0;font-size:.95rem;line-height:1.55}
.vj-flow{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:14px 0 18px}
.vj-flow div{background:#F1FBF9;border-radius:14px;padding:14px 16px;min-width:0;border-top:4px solid #00C9A7}
.vj-flow b{display:block;font-size:1.02rem;margin-bottom:4px}
.vj-flow span{font-size:.93rem;line-height:1.5;display:block}
.vj-t{width:100%;border-collapse:collapse;margin:0 0 6px}
.vj-t td,.vj-t th{vertical-align:top;line-height:1.5;padding:9px 12px;text-align:left}
.vj-t th{background:#00C9A7;color:#fff;font-weight:700}
.vj-t td{border-bottom:1px solid #E9ECEF}
.vj-next{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:16px 0 8px}
.vj-next-tile{background:#fff;border:1.5px solid #cdeee5;border-radius:16px;padding:16px;display:flex;flex-direction:column;gap:6px;min-width:0}
.vj-next-tile i{display:block;width:44px;height:44px}
.vj-next-tile i svg{width:100%;height:100%}
.vj-next-tile b{font-size:1.04rem;color:#0f0f23}
.vj-next-tile span{font-size:.93rem;line-height:1.5;color:#444;flex:1}
.vj-next-tile a{display:inline-block;margin-top:4px;font-weight:700;color:#fff!important;background:#00C9A7;border-radius:10px;padding:10px 14px;text-decoration:none!important;text-align:center}
.vj-next-tile a:hover,.vj-next-tile a:focus-visible{background:#00b396}
.vj-next-tile em{font-size:.78rem;color:#777;font-style:normal;text-align:center}
@media(max-width:760px){.vj-next,.vj-flow{grid-template-columns:1fr}}
@media(max-width:600px){.vj-ready{grid-template-columns:1fr}}
</style>"""


QUICK = """<div class="ps-card" id="quick">
<h2>Quick answer</h2>
<ul>
<li><strong>Since 1 November 2026 it is a refund.</strong> You pay the tax-inclusive price at a tax-free shop, and the tax comes back after Japan Customs confirms, as you leave, that the goods are going with you.</li>
<li><strong>What counts:</strong> purchases of 5,000 yen or more (tax excluded) per store per day, that you take out of Japan and can carry yourself.</li>
<li><strong>At the airport or seaport,</strong> within 90 days of buying, scan your passport at a tax refund kiosk, or do it on your phone with Visit Japan Web at seven airports.</li>
<li><strong>Before you check in your bags.</strong> You need every tax-free item with you, and checked bags cannot be taken back out for it.</li>
<li><strong>The money</strong> comes from the shop or its refund service, by the method you registered when you bought.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From Japan Customs&rsquo;, the Japan Tourism Agency&rsquo;s, the National Tax Agency&rsquo;s, Haneda Airport&rsquo;s and JNTO&rsquo;s own pages, as named under Sources. Rules can change, so check them before you travel.</p>
</div>"""

INTRO = ('<p>Since 1 November 2026, tax-free shopping in Japan works the other way round: you pay the consumption tax at '
         'the shop and get it back after Japan Customs confirms, as you leave, that the goods are going with you. This '
         'page walks through what counts, what to do at the shop, the kiosk at the airport and the Visit Japan Web option, '
         'what to do with your bags, and how the money reaches you, in the words of the official pages.</p>')

CHANGED = """<h2 id="changed">What changed on 1 November 2026</h2>
<div class="vf-two">
<div class="vf-box"><h3>Until 31 October 2026</h3><p>Visitors were exempted from consumption tax at the shop and paid tax-exclusive prices there.</p></div>
<div class="vf-box"><h3>From 1 November 2026</h3><p>You pay the tax-inclusive price at the tax-free shop. The amount equal to the consumption tax is refunded after a customs inspection at the airport or seaport confirms the goods are leaving Japan.</p></div>
</div>
<p>Japan Customs calls it the Refund Method, JNTO the &ldquo;refund method&rdquo;. It applies to purchases made on or after 1 November 2026. Rules can change, so check them before you travel.</p>
""" + sources(["customs", "jnto"])

COUNTS = """<h2 id="counts">What counts</h2>
<ul>
<li><strong>5,000 yen or more (tax excluded) per store per day:</strong> that is Japan Customs&rsquo; threshold. Where a tax-free shop hands its procedures to a procedure counter, purchases you make at several stores on the same day can be added together at that counter to reach it.</li>
<li><strong>Goods you take out of Japan,</strong> and only as many as you can carry yourself when you leave: you must be able to show all of them to customs at your departure airport or seaport.</li>
<li><strong>Not gold or platinum bullion,</strong> and not items that are exempt from consumption tax anyway.</li>
<li><strong>Food, drinks and cosmetics:</strong> the special packaging for these is gone, but anything you eat, drink or use up in Japan no longer qualifies.</li>
<li><strong>Shipping it home?</strong> Whether a shop ships abroad differs from shop to shop, so ask it. Japan Customs: goods shipped separately before the customs check get no refund.</li>
</ul>
""" + sources(["customs", "jta"])

SHOP = """<h2 id="shop">At the shop</h2>
<ul>
<li><strong>You pay the full price, tax included,</strong> at a tax-free shop.</li>
<li><strong>The shop tells you how to register your refund method</strong> when you buy. For details, the Japan Tourism Agency says to ask the shop or the refund service it names.</li>
<li><strong>Want cash?</strong> Refund methods vary from shop to shop, so ask before you pay.</li>
<li><strong>Keep each purchase together.</strong> Customs checks per receipt: if one item from a receipt is not with you when you leave, nothing on that receipt is refunded.</li>
<li><strong>Visit Japan Web</strong> can hold a Tax-Free QR code to show at shops that accept it, and it does the departure check online at seven airports (below). Our <a href="/blog/visit-japan-web-guide?src=__SRCQ__#taxfree">Visit Japan Web guide</a> shows how to set it up.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["jta", "customs"])

STEPS_H = ("""<h2 id="steps">At the airport, step by step</h2>
<p>This is the kiosk route, in the order of Japan Customs&rsquo; leaflet. It works at airports and seaports; at seven airports you can use Visit Japan Web instead (next section).</p>
<ol class="vj-steps">
""" + "".join("<li><strong>%s</strong>%s</li>\n" % (esc(t), b) for t, b in STEPS) + """</ol>
<p><strong>At Haneda,</strong> the tax refund terminals are in the general area before departure, and Haneda says there is no tax refund service in Terminal 1. Our <a href="/blog/narita-airport-guide?src=__SRCQ__">Narita</a>, <a href="/blog/haneda-airport-guide?src=__SRCQ__">Haneda</a> and <a href="/blog/kansai-airport-guide?src=__SRCQ__">Kansai</a> Airport guides cover the rest of the airport.</p>
""".replace("__SRCQ__", SRCQ) + sources(["customs", "jta", "map", "haneda"]))

ONLINE = ("""<h2 id="online">Online with Visit Japan Web</h2>
<p>At Narita, Haneda, Kansai, Chubu Centrair, Fukuoka, New Chitose and Naha you can do the same customs check on your phone instead of at a kiosk, on a dedicated Wi-Fi network in the international departure lobby, before security. Japan Customs: it &ldquo;must be completed before check-in (baggage drop)&rdquo;.</p>
<ol class="vj-steps">
""" + "".join("<li><strong>%s</strong>%s</li>\n" % (esc(t), b) for t, b in ONLINE_STEPS) + """</ol>
<p>If it does not work, Japan Customs says to use the tax refund kiosk instead. Setting up Visit Japan Web, including the passport and landing seal steps, is in our <a href="/blog/visit-japan-web-guide?src=__SRCQ__">Visit Japan Web guide</a>.</p>
""".replace("__SRCQ__", SRCQ) + sources(["vjw", "nta", "customs", "jta"]))

BAGS = """<h2 id="bags">Bags, connections and ships</h2>
<div class="ps-warn" role="note">
<strong class="h">Do the tax refund before you check in your bags</strong>
<p>You need every tax-free item with you for the procedure, and the Japan Tourism Agency says baggage cannot be taken back once it has been checked. Japan Customs: if you check tax-free goods before completing the procedure, you will not be eligible for a tax refund.</p>
</div>
<ul>
<li><strong>Flying out via another Japanese airport?</strong> Do the procedure at the final airport you leave Japan from. Carry the tax-free goods in your hand luggage rather than checking them through, or collect your checked bags when you reach the international departure airport.</li>
<li><strong>Leaving by cruise ship or ferry?</strong> Do it at the final port in Japan: it cannot be done at ports along the way, and without it there is no refund.</li>
<li><strong>Short of time?</strong> If you give up the inspection halfway, for example to catch your flight, you do not get the customs confirmation, and neither the airline nor customs compensates you if you miss the flight.</li>
</ul>
""" + sources(["jta", "customs"])

MISSING = """<h2 id="missing">Missing, used or expensive items</h2>
<ul>
<li><strong>One receipt is all or nothing.</strong> If even one item from a purchase is not with you, none of the goods on that receipt can be confirmed, including the ones you still have.</li>
<li><strong>Ate or used some of it?</strong> Tell a customs officer at the counter instead of using the kiosk.</li>
<li><strong>Receipts</strong> are not always needed at the kiosk or the inspection area, but customs may ask to see them, so keep them.</li>
<li><strong>Items of 1,000,000 yen or more</strong> (unit price, tax excluded): customs may ask for a certificate of authenticity or the warranty.</li>
<li><strong>Once confirmed, the goods must leave Japan.</strong> If they do not, the tax is collected and penalties apply.</li>
</ul>
""" + sources(["jta"])

MONEY = """<h2 id="money">Getting the money</h2>
<p>After the customs check, the tax-free shop or the refund service it uses pays you back through the method you registered. Questions about your refund go to the shop. Whether you can get cash depends on the shop.</p>
<p><strong>At Haneda,</strong> refunds in cash are collected after departure: self-service refund machines pay in yen, on the spot, in about a minute once you scan your passport. Some tax-free shops are not covered by these machines.</p>
<p>The official pages we read describe no way to do the customs check after you have left Japan. If something went wrong, contact the shop or the refund service it named.</p>
""" + sources(["customs", "jta", "haneda"])

SW = ("https://safetywing.com/nomad-insurance?referenceID=26492686&amp;campaign=ari---blog---japan-guides---dec-2026"
      "&amp;utm_campaign=ari---blog---japan-guides---dec-2026&amp;utm_source=26492686&amp;utm_medium=Ambassador")
NEXT = [  # key, icon, what, why, button, link
    ("esim", "phone", "Mobile data for the trip",
     "Visit Japan Web, maps and your train to the airport all need a connection. A Japan eSIM is set up on your phone before you fly.",
     "See eSIM plans for Japan", "https://airalo.tpo.lu/u2N5qgJl"),
    ("transfer", "car", "A car to the airport",
     "A private car between the airport and your hotel, booked ahead, so you arrive with time for the customs check.",
     "Book a private airport transfer", "https://tpo.lu/hPV4u7AE"),
    ("insurance", "shield", "Travel medical insurance",
     "JNTO: &ldquo;It is strongly recommended that all travelers to Japan get travel insurance.&rdquo;",
     "Get a travel medical insurance quote", SW),
]
for _k, _ic, *_ in NEXT:
    if _ic not in tile_icons.DRAW:
        die("tile_icons has no %r drawing" % _ic)
BEFORE = ("""<h2 id="before">Before you go</h2>
<p>Three things travellers to Japan sort out for the trip:</p>
<div class="vj-next">""" + "".join(
    '<div class="vj-next-tile" data-ps-placement="taxrefund-next-%s"><i aria-hidden="true">%s</i><b>%s</b><span>%s</span>'
    '<a href="%s" target="_blank" rel="nofollow noopener sponsored">%s&nbsp;&rarr;</a><em>(partner link)</em></div>' % (
        k, tile_icons.DRAW[ic], what, why, link, esc(btn)) for k, ic, what, why, btn, link in NEXT)
    + "</div>\n" + sources(["jnto"]))

PLAN = """<h2 id="plan">Plan the rest</h2>
<p>Our <a href="/blog/visit-japan-web-guide?src=__SRCQ__">Visit Japan Web guide</a> covers the arrival card and customs form for the way in, the <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> adds up the trip from official prices, and everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Every fact on this page comes from Japan Customs&rsquo; Tax Exemption (Refund) Program pages and leaflet, the Japan Tourism Agency&rsquo;s Japan Tax-free Shop site and FAQ, the National Tax Agency&rsquo;s guide to the online procedure, Haneda Airport and JNTO, read on 19 December 2026. The system is new, so details may change as it settles in. PackSmart is not linked to Japan Customs or any government office, and is not a tax-free shop or refund service. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>19 Dec 2026:</strong> first version.</li>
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
    + _card("Visit Japan Web, Step by Step", "Japan&rsquo;s free official site for the arrival card, the customs form and the Tax-Free code.", "/blog/visit-japan-web-guide", "Travel Tips")
    + _card("Narita Airport Guide", "Immigration, customs, SIM cards and every way into Tokyo from Narita.", "/blog/narita-airport-guide", "Airport Guide")
    + _card("Haneda Airport Guide", "Arriving at Haneda: immigration, customs, trains, buses and taxis into the city.", "/blog/haneda-airport-guide", "Airport Guide")
    + '    </div>\n</div>')


_PG = ("<a class=\"ps-btn2\" href=\"/%s-pocket?src=__SRCQ__\" onclick=\"try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}\" "
       "style=\"display:inline-block;text-decoration:none;margin:0 8px 8px 0;\">%s</a>")
SAVE_BOX = ("""<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">Your airport on one page: Pocket Guides, no app, works offline</h3>
<p>Narita, Haneda and Kansai each have a Pocket Guide that works with no signal. Add it to your Home Screen, then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p>""" + "\n".join(_PG % (k, n) for k, n in (("narita", "Narita Airport Pocket Guide"), ("haneda", "Haneda Airport Pocket Guide"),
                                           ("kix", "Kansai Airport Pocket Guide"))) + """</p>
<p style="margin:0;"><a href="/pocket-guides?src=__SRCQ__">All Pocket Guides &rarr;</a></p>
</div>""").replace("__SRCQ__", SRCQ)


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
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published December 19, 2026 · Last updated December 2026 · Facts checked 19 Dec 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    WARN_CSS,
    VF_CSS,
    VJW_CSS,
    INTRO,
    toc_html,
    QUICK,
    CHANGED,
    COUNTS,
    SHOP,
    STEPS_H,
    ONLINE,
    BAGS,
    MISSING,
    MONEY,
    BEFORE,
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
SOURCES = ('<h2 id="sources">Sources</h2>\n<p>Every fact on this page comes from the official sources below, '
           'read on 19 December 2026. Rules can change, so check them before you travel.</p>\n'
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
    ld(ld_howto),
    "\n".join(t[84:454]),
    line(462),
    ld(ld_faq),
    "</head>",
    "<body>",
    "\n".join(t[NAV0:NAV1 + 1]),
    "",
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "passport-arrival", 19 Dec 2026)
    __import__("hero_scene").scene("passport-arrival"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Travel Tips • Japan · Published 19 Dec 2026 · __READ__ min read</div>',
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



_vis = re.sub(r"<script[^>]*>.*?</script>", "", BODY.replace(share, ""), flags=re.S)
_vis = re.sub(r"<style[^>]*>.*?</style>", "", _vis, flags=re.S)
_vis = re.sub(r"<svg.*?</svg>", "", _vis, flags=re.S)
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis)))).replace("\xa0", " ")
# no prices or fees in our own words
_mtext = _text
for _ok in ALLOWED_FIGURES:
    _mtext = _mtext.replace(_ok, "")
_money = re.findall(r"(?:¥|￥|₹|\$|€|£)\s?\d|\d[\d,]*\s?(?:yen|円|INR|USD|rupees?)\b", _mtext)
if _money:
    die("a price or fee in the body copy: %r" % _money[:5])
for _q, _a in FAQ:
    _qa = _q + _a
    for _ok in ALLOWED_FIGURES:
        _qa = _qa.replace(_ok, "")
    if re.search(r"(?:¥|￥|₹|\$|€|£)\s?\d|\d[\d,]*\s?(?:yen|円|INR|USD)\b", _qa):
        die("a price in the FAQ: " + _q)
# what the page must say
for _need in ("tax-inclusive price", "5,000 yen or more (tax excluded) per store per day", "within 90 days",
              "before you check in", "Customs_WiFi_For_TaxRefund", "jcustoms", "Green Result", "Red Result",
              "no tax refund service in Terminal 1", "the method you registered", "final airport you leave Japan from",
              "final port in Japan", "all or nothing", "Tell a customs officer at the counter", "Rules can change",
              "not linked to Japan Customs", "contact the shop", "Temporary Visitor, Diplomat or Official"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# the note's "Not verified" list stays off the page
for _w in ("entry stamp", "guarantee", "percent", "10%", "8%", "handling fee", "service fee", "refund fee",
           "after you get home", "by post", "by mail", "within a week", "business days", "all airports",
           "every airport", "credit card refund", "duty free", "duty-free"):
    if _w.lower() in _text.lower():
        die("not verified, keep off the page: %r" % _w)
# quiet tone
_plain = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", _vis)))
if "!" in _plain:
    die("exclamation mark in the visible text: %r" % _plain[max(0, _plain.index("!") - 60):_plain.index("!") + 5])
for _w in ("must-see", "hidden gem", "stunning", "breathtaking", "amazing", "hassle-free", "skip the line", "fast-track", "in minutes"):
    if _w in _plain.lower():
        die("hype word in the visible text: %r" % _w)
for _w in ("Install", "free Pocket Guide", "Pocket Guide app"):
    if re.search(r"\b%s\b" % re.escape(_w), _text):
        die("Pocket Guide wording: %r" % _w)
# D47: no partner names in our own words
for _p in ("GetYourGuide", "Airalo", "Klook", "Arigato", "DiscoverCars", "Discover Cars", "Welcome Pickups", "Booking.com"):
    if _p.lower() in _text.lower():
        die("partner name in our own words: " + _p)
if re.search(r"__[A-Z][A-Z_]+__", page):
    die("placeholder left in the page: %r" % re.search(r"__[A-Z][A-Z_]+__", page).group(0))
# no outbound links in the body except the three partner tiles (D59)
for _h in re.findall(r'<a [^>]*href="(https?://[^"]+)"', BODY):
    _u = html.unescape(_h)
    if re.match(r"https?://(airalo\.tpo\.lu|tpo\.lu|safetywing\.com)/", _u):
        continue
    if not re.match(r"https?://(www\.)?(packsmartapp\.com|wa\.me|api\.whatsapp\.com|twitter\.com|x\.com|www\.facebook\.com|facebook\.com|www\.linkedin\.com|pinterest\.com|www\.pinterest\.com)", _u):
        die("outbound link in the body: " + _h[:120])
if len(re.findall(r'data-ps-placement="taxrefund-next-', BODY)) != 3:
    die("the three Before you go tiles are not on the page")
for _p in ("narita-pocket.html", "haneda-pocket.html", "kix-pocket.html", "pocket-guides.html", "japan.html", "japan-budget.html",
           "blog/international-travel-checklist.html", "blog/do-i-need-a-visa-for-japan.html", "blog/narita-airport-guide.html",
           "blog/haneda-airport-guide.html", "blog/kansai-airport-guide.html", "blog/visit-japan-web-guide.html", "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)


# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/visit-japan-web-guide" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Visit Japan Web card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Japan tax refund at the airport: title card with a receipt and a green tick" width="680" height="340" loading="lazy">\n'
            '            <div class="blog-card-body">\n'
            '                <span class="tag">Travel Tips</span>\n'
            '                <h2>%s</h2>\n'
            '                <p>%s</p>\n'
            '                <span class="meta">December 19, 2026 &middot; %d min read</span>\n'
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
    """A dark title card like the other route cards: the title, and a receipt with a green tick."""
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
    d.text((44 * S, 62 * S), "Japan tax refund", font=ImageFont.truetype(fb, 40 * S), fill=(255, 255, 255))
    d.text((44 * S, 112 * S), "at the airport", font=ImageFont.truetype(fb, 40 * S), fill=(255, 255, 255))
    d.text((46 * S, 182 * S), "The 2026 refund method", font=ImageFont.truetype(fb, 22 * S), fill=(220, 226, 246))
    d.text((46 * S, 224 * S), "Passport, kiosk, then check in", font=ImageFont.truetype(fr, 19 * S), fill=(201, 209, 240))

    def E(box, c, w=0, o=None):
        d.ellipse(tuple(v * S for v in box), fill=c, outline=o, width=w * S)
    # a receipt with a zigzag foot, printed lines and a green tick (drawn; no shop name, no figures)
    pts = [(530, 70), (630, 70), (630, 280)]
    for k in range(10):
        pts.append((630 - k * 10 - 5, 288 if k % 2 == 0 else 280))
    pts.append((530, 280))
    d.polygon([(x * S, y * S) for x, y in pts], fill=(247, 248, 255))
    for k, yy in enumerate(range(96, 200, 16)):
        d.rounded_rectangle(tuple(v * S for v in (546, yy, 614 - (k % 3) * 14, yy + 6)), radius=3 * S, fill=(196, 202, 228))
    d.rectangle(tuple(v * S for v in (546, 206, 614, 208)), fill=(120, 128, 170))
    E((564, 218, 596, 250), (0, 201, 167))
    d.line([(572 * S, 234 * S), (578 * S, 240 * S), (590 * S, 226 * S)], fill=(255, 255, 255), width=4 * S)
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-taxrefund-link): checked before writing
LINK_A = '<a href="/blog/%s?src=%%s" style="color:#00C9A7;text-decoration:underline;">%%s</a>' % SLUG
_VJW_OLD = "(network Customs_WiFi_For_TaxRefund).</li>\n</ul>"
_VJW_NEW = ("(network Customs_WiFi_For_TaxRefund).</li>\n<li class=\"ps-taxrefund-link\"><strong>The whole refund, step by step:</strong> "
            "our " + LINK_A % ("vjw_page", "Japan tax refund guide") + " covers what counts, the kiosk, your bags and how the money comes back.</li>\n</ul>")
_JP_OLD = "it is refunded after customs checks the goods as you leave."
_JP_NEW = (_JP_OLD + ' <span class="ps-taxrefund-link">' + LINK_A % ("japan_guide_fact", "How the refund works, step by step") + ".</span>")
LINKS = [
    ("visit-japan-web-guide.html", _VJW_OLD, _VJW_NEW),
    ("japan-travel-packing-guide.html", _JP_OLD, _JP_NEW),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-taxrefund-link" in _txt:
        continue
    if _txt.count(_old) != 1:
        die("link anchor not found once in %s: %r" % (_f, _old[:60]))
    link_writes.append((_path, _f, _txt.replace(_old, _new, 1)))
# the "Shopped tax-free?" lines in the three airport guides: a sentence before the line's end
_SHOP_Q = "<li><strong>Shopped tax-free?</strong>"
for _f, _src in (("narita-airport-guide.html", "narita_guide"), ("haneda-airport-guide.html", "haneda_guide"), ("kansai-airport-guide.html", "kansai_guide")):
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-taxrefund-link" in _txt:
        continue
    if _txt.count(_SHOP_Q) != 1:
        die("the Shopped tax-free? line is not on %s once" % _f)
    _a = _txt.index(_SHOP_Q)
    _end = _txt.index("</li>", _a)
    _txt = (_txt[:_end] + ' <span class="ps-taxrefund-link">Every step, your bags and how the money comes back: our '
            + LINK_A % (_src, "Japan tax refund guide") + ".</span>" + _txt[_end:])
    link_writes.append((_path, _f, _txt))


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
    changed.append(_f + " (link to the tax refund page)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
