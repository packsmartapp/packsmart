#!/usr/bin/env python3
"""
w115: new page /blog/japan-etiquette (2 Dec 2026). Japanese etiquette for visitors: the manners that matter on a first
trip (greetings, shoes, trains and stations, eating and drinking, shrines and temples, onsen, taking pictures of people,
rubbish, smoking, money), with one clear line between LAW (city ordinances and national laws that carry a fine, in one
table) and CUSTOM (good manners nobody fines you for). That split is the article's own angle. A general Japan article
like the cost of living one (w108): no Pocket Guide, a quiet line under the hub's Plan cards, band kind "trip".
Built from the cost of living generator (w108) with the newer pieces of w113 and w114 (one Sources list, TOC tiles, FAQ
JSON-LD, the tours box and its row of searches, the eSIM tiles, the D47, D59 and placement checks). Official sources are
NAMED in plain text, never linked (D59).

Run from the repo root:  python3 tools/w115_etiquette_page.py   (right after w114 in CLAUDE.md's order)
Then: w64, w88, w89, w65, w66, w69, w74, w73 (the hub line under the Plan cards), w75 (Packy, topic "japan", starters
"etiquette"), w76, w77 (band, kind "trip"), w79, w97 and w72 (see CLAUDE.md for the order). A card on /blog (this
script). Links in: the hub (w73) and the Japan travel & packing guide's "Cultural Etiquette & Customs" section (this
script: the guide is hand-maintained, so one marked sentence is added after the section's first paragraph).

Facts: ONLY from docs/research/etiquette-sources.md (read 2 Dec 2026 from JNTO, the Japan Tourism Agency, GO TOKYO and the
Tokyo Metropolitan Government's manners handbook, the Kyoto City Tourism Association, Kyoto City, Kyoto Prefecture, the
Southern Gionmachi Council, Osaka Convention & Tourism Bureau, Osaka City, Chiyoda City, Shibuya City, Saitama
Prefecture, Nagoya City, Kamakura City, JR West, JR Central, Keio, Meiji Jingu, the Tokyo Sento Association and the
Nishiki Market shop association), plus the facts that note points to in other notes: Shinjuku's street-smoking ban
(golden-gai-sources.md), Takayama's 1,000 yen litter fine (takayama-sources.md; never that page's emergency numbers),
Hakuba's manners ordinance (hakuba-sources.md), eating while walking in Kanazawa (kanazawa-sources.md), drinking outdoors,
the drinking age and the tattoo-seal phrase (japan-daily-life-sources.md). The note's corrections are obeyed and checked
below: tax-free shopping is the refund method since 1 November 2026 (not JNTO's outdated Q&A); no "10,000 yen photo fine"
in Gion (the council's sign and the laws it quotes instead, with a plain note on the figure); the Osaka and Tokyo smoking
pages disagree and the page says so; no official source says which side of an escalator to stand on, and the page says
so, with the two stand-still ordinances (no penalty); cash trays are left out (no official source). The sources' hedges
("generally", "in many places", "some facilities") are kept. Friendly, no scolding: the page fails on an exclamation mark
or a hype word in the visible text.

Partner blocks, light (owner, 2 Dec 2026): a tours box after the shrines and onsen sections with a search for "japan tea
ceremony" (placement gyg-japan-etiquette, cmp ps-japan-etiquette-gyg) and a row of two searches under it (placement
gyg-japan-etiquette-picks, cmp ps-japan-etiquette-1 and -2); the eSIM tiles copied from the Japan guide (placement
airalo-japan-etiquette). No Klook, car rental, luggage storage, transfer or Shinkansen box. SafetyWing from w64.
Added 2 Dec 2026: one quiet food tours row at the end of "Eating and drinking", after its sources line (tools/arigato_row.py
box() with three photo cards (owner, 2 Dec 2026; was a row like w107's "More evening tours"); placement arigato-japan-etiquette, Sub ID japan-etiquette): a Tokyo, a Kyoto and an
Osaka food tour, labels in our words, "(partner link)", rel="nofollow noopener sponsored".

Hero: a drawn genkan, a doorway with shoes left neatly on the floor (tools/hero_scene.py, kind "genkan"). The blog card
image public/images/japan-etiquette-card-680.webp is drawn here with Pillow (title and a pair of shoes on a step); an
existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/japan-etiquette.html from the site template plus new body content.
  2. Makes public/images/japan-etiquette-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Kumamoto card.
  4. Adds the page to public/sitemap.xml (and moves the Japan guide's date forward, as w109 and w111 do).
  5. Adds one marked link sentence to the Japan travel & packing guide's etiquette section.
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
SLUG = "japan-etiquette"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-02"
READ_MIN = 14   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_etiquette"   # ?src= on our own links from this page

TITLE = "Japanese Etiquette for Visitors 2026: Trains, Shoes, Shrines, Onsen and the Rules with Fines | PackSmart Blog"
H1 = "Japanese Etiquette for Visitors 2026: Trains, Shoes, Shrines, Onsen and the Rules with Fines"
DESC = ("Japanese etiquette for a first trip: bowing, shoes, trains, tipping, shrines, onsen and tattoos, photos, rubbish, "
        "and the city rules that carry fines.")
KEYWORDS = ("Japanese etiquette, Japan etiquette for tourists, Japan manners, tipping in Japan, onsen tattoo, shoes off Japan, "
            "Japan train etiquette, shrine etiquette, smoking fine Japan, Gion photo rules, Japan tax-free refund")
CARD_IMG = "japan-etiquette-card-680.webp"
CARD_TEXT = ("Bowing, shoes, trains, tipping, shrines, onsen and tattoos, photos and rubbish, and which rules are city laws "
             "with fines, from official sources.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 2 December 2026 (the facts from other
#      notes 24 Nov to 1 Dec 2026); the URLs are in docs/research/etiquette-sources.md and the notes it names.
CHECKED = "Checked 2 December 2026."
SRC = {
    "jnto_manners": "JNTO (Japan National Tourism Organization): \"Understanding and Mastering Japanese Manners and Etiquette\" and \"Japanese Manners Do's and Don'ts\"",
    "jnto_faq": "JNTO: Frequently Asked Questions",
    "jnto_train": "JNTO: \"How to Travel by Train and Bus in Japan\" and \"Traveling by Rail\"",
    "jnto_food": "JNTO: \"Japanese Food Etiquette Guide\" and \"Dinner at a Japanese Tavern\"",
    "jnto_tip": "JNTO: \"Tipping in Japan\"",
    "jnto_shrine": "JNTO: \"Shrine and Temple Traditions\"",
    "jnto_onsen": "JNTO: \"How to Best Enjoy Japan's Onsen\"; JNTO UK: \"Onsen Hot Springs - On Tattoos and Etiquette\"",
    "jnto_laws": "JNTO: \"Local Laws\"; National Tax Agency: the legal drinking age",
    "jnto_shop": "JNTO: \"Shopping Q&A\" (haggling only; its tax-free answer predates the refund method)",
    "tmg": "Tokyo Metropolitan Government, Bureau of Industrial and Labor Affairs: \"HOW TO ENJOY TOKYO! Manners & Customs Handbook\" (English, via GO TOKYO)",
    "gotokyo": "GO TOKYO: \"Customs & Manners\", \"Tips for Tokyo sightseeing\" and \"How to be a responsible traveler in Tokyo\"",
    "gourmet": "GO TOKYO Gourmet: \"Learning Japanese Dining Etiquette in Tokyo\"",
    "jta": "Japan Tourism Agency: \"Travel Etiquette for the Future\" (page and booklet)",
    "jta_tax": "Japan Tourism Agency, tax-free shop site: \"What is the Refund Method?\"",
    "jrwest": "JR West: \"Train and Station Manners\" and its escalator posters",
    "keio": "Keio Corporation: riding manners (Japanese)",
    "jrcentral": "JR Central: \"Luggage information\" (oversized baggage on the Tokaido, Sanyo and Kyushu Shinkansen)",
    "saitama": "Saitama Prefecture: escalator ordinance and campaign (Japanese)",
    "nagoya": "Nagoya City: escalator ordinance (Japanese, page of 18 November 2026)",
    "meiji": "Meiji Jingu: \"Etiquette\"",
    "sento": "Tokyo Sento Association: \"How to enjoy sento\"",
    "kyoto_kta": "Kyoto City Tourism Association: Responsible Travel, the \"Mind Your Manners When in Kyoto\" poster and \"Smoking on the street\"",
    "gion": "Southern Gionmachi Council (with the Gion Kobu Tea Houses Association, the Gion Geiko Association and Kenninji Temple): message of December 2023 and the \"Rules of the Gion-Machi District\" sign, via the Kyoto City Tourism Association and Kyoto Prefecture",
    "kyoto_city": "Kyoto City: street smoking enforcement areas and its FAQ (Japanese, page of 9 November 2026)",
    "osaka": "Osaka City: smoke-free city flyer (Japanese); Osaka Convention & Tourism Bureau: \"Japanese Manners and Customs\" and its FAQ",
    "chiyoda": "Chiyoda City: street smoking ordinance and its FAQ (Japanese)",
    "shinjuku": "Shinjuku City: street smoking ban (Japanese)",
    "shibuya": "Shibuya City: drinking on the street around Shibuya Station (Japanese)",
    "kamakura": "Kamakura City: Ordinance on Improving Manners in Public Places (Japanese)",
    "nishiki": "Kyoto Nishiki Market shopping street: market manners",
    "kanazawa": "Kanazawa City Tourism Association: \"Know before you go\"",
    "takayama": "Takayama City tourism site: \"Manners\"",
    "hakuba": "Hakuba Village: Manners Ordinance flyer",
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
    ("Do I need to tip in Japan?",
     "No. JNTO: \"Japan does not have a tipping culture. In restaurants, hotels, taxis, and other services, you only need to pay the amount shown on the bill.\" "
     "Tokyo's manners handbook adds that a tip at a restaurant \"will almost certainly be refused\". A private guide or interpreter may accept one, but it is not expected; "
     "if you give one, do it discreetly, in an envelope. A simple \"arigato\" (thank you) is fine."),
    ("Can I go to an onsen with a tattoo?",
     "It depends on the place. JNTO says tattoos are \"generally not permitted\" in hot springs, public bathhouses, pools and gyms, with exceptions, and that this \"is beginning to change\"; "
     "Tokyo's handbook says most communal baths \"do not welcome\" tattoos. Municipal baths and local sento \"tend to be more tolerant\" (JNTO). Check with the facility before you go, "
     "cover a small tattoo with a waterproof sheet where allowed, or book a private bath (kashikiriburo)."),
    ("Is there a fine for smoking on the street in Japan?",
     "In many cities, yes. Smoking on the street is fined 1,000 yen in Kyoto's central enforcement areas (Kyoto Station, Kiyomizu, Gion and the city centre), 1,000 yen anywhere in Osaka City, "
     "and 2,000 yen in Chiyoda City in Tokyo (around Tokyo Station and Akihabara). Shinjuku City bans it too. Use the designated smoking areas."),
    ("Do I have to take my shoes off in Japan?",
     "In homes, yes, and in many ryokan, temple buildings, Japanese-style restaurants, onsen changing rooms and some lodgings. Leave your shoes at the entrance, use the slippers provided, "
     "take the slippers off on tatami, and use the separate toilet slippers if there are some. If you are not sure, ask the staff. Wear socks and shoes that slip on easily."),
    ("Can I talk on the phone on the train in Japan?",
     "Better not. JNTO: speaking on your phone \"is generally frowned upon while riding trains and buses\". Keep it on silent mode, and turn it off near the priority seats where asked. "
     "On the Shinkansen you can take a call in the corridor between cars."),
    ("Which side of the escalator should I stand on in Japan?",
     "No official source we read says which side to stand on in Tokyo or Osaka. What official sources do say is: stand still and hold the handrail, and use the stairs if you are in a hurry. "
     "Saitama Prefecture and Nagoya City have ordinances that say escalator users must stand still; neither has a penalty."),
    ("Is it rude to eat while walking in Japan?",
     "Often, yes, though no law bans it across Japan. Kanazawa's tourism association says it is \"generally considered bad manners\", Nishiki Market in Kyoto asks you to eat at the shop where you bought the food, "
     "and Tokyo's handbook asks you not to eat on paths leading to shrines and temples. Kamakura's manners ordinance names eating while walking in narrow or crowded places as a nuisance, without a ban."),
    ("Can I take photos of geisha in Kyoto?",
     "Not without permission. The Kyoto City Tourism Association: do not stop, touch, follow or take unauthorised photos or videos of geiko or maiko. In Gion, the local council's signs say no photography on private roads and do not take photos of maiko, "
     "and blocking the road to take photos can be fined up to 50,000 yen under the Road Traffic Act."),
    ("What is the otoshi charge at a Japanese bar?",
     "At drinking places like pubs you may be served a small appetiser called otoshi with your first drink. Tokyo's handbook: it \"is often automatically added to your bill as a cover charge.\" "
     "It is not a tip. If you are unsure, ask before you order."),
    ("How does tax-free shopping work in Japan now?",
     "Since 1 November 2026 Japan uses a refund method: you pay the price with tax at a tax-free shop, and the consumption tax is refunded after your goods are confirmed as exported when you leave. "
     "Within 90 days of the purchase, show your passport at a tax-free procedure terminal at the airport or seaport before you check in your bags. Purchases of 5,000 yen or more (before tax) per day at the same store qualify (Japan Tourism Agency)."),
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
    "about": [{"@type": "Place", "name": "Japan"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Japanese etiquette for visitors", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: the things that matter most"),
    ("fines", "Rules with fines vs good manners"),
    ("greetings", "Greetings and bowing"),
    ("shoes", "Shoes and indoors"),
    ("trains", "Trains and stations"),
    ("eating", "Eating and drinking"),
    ("shrines", "Shrines and temples"),
    ("onsen", "Onsen and tattoos"),
    ("photos", "Taking pictures of people"),
    ("rubbish", "Rubbish"),
    ("smoking", "Smoking"),
    ("money", "Money and tax-free shopping"),
    ("words", "Words that help"),
    ("plan", "Plan the rest of the trip"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "fines": "Fines", "greetings": "Greetings", "shoes": "Shoes", "trains": "Trains",
    "eating": "Eating", "shrines": "Shrines", "onsen": "Onsen", "photos": "Photos", "rubbish": "Rubbish",
    "smoking": "Smoking", "money": "Money", "words": "Words", "plan": "Plan", "sources": "Sources", "faq": "FAQ",
    "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "The 10 that matter"),
    ("fines", "&#9878;&#65039;", "Rules with fines", "City laws, in a table"),
    ("shoes", "&#128095;", "Shoes", "Genkan and slippers"),
    ("trains", "&#128643;", "Trains", "Phones, queues, bags"),
    ("eating", "&#127836;", "Eating", "Tipping and otoshi"),
    ("shrines", "&#9961;&#65039;", "Shrines", "Bows, claps, water"),
    ("onsen", "&#9832;&#65039;", "Onsen", "Washing and tattoos"),
    ("photos", "&#128247;", "Photos", "Ask first, Gion rules"),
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


QUICK = """<div class="ps-card" id="quick">
<h2>Quick answer: the things that matter most</h2>
<ul>
<li><strong>A small bow or nod is enough.</strong> &ldquo;In most situations, a polite bow will work as an appropriate greeting&rdquo; (JNTO). Hugs and handshakes are less common.</li>
<li><strong>Shoes off where you see a step up</strong> at the entrance of homes, ryokan, many temple buildings and some restaurants. Slippers off on tatami; separate slippers for the toilet.</li>
<li><strong>Trains are quiet.</strong> Phone on silent, no calls, soft voices. Line up at the door markings and let people off first. Backpack off in a crowded carriage.</li>
<li><strong>Escalators:</strong> stand still and hold the handrail. No official source says which side to stand on.</li>
<li><strong>No tipping.</strong> &ldquo;You only need to pay the amount shown on the bill&rdquo; (JNTO). Bars may add a small cover charge (otoshi).</li>
<li><strong>Shrines:</strong> bow at the torii, walk at the side of the path, rinse your hands, then bow twice, clap twice, bow once. At temples, no clapping.</li>
<li><strong>Onsen:</strong> wash before you get in, no swimsuit, towel out of the water. Tattoo rules differ by facility, so check first.</li>
<li><strong>Ask before you photograph people.</strong> In Gion, Kyoto: no photos on the private roads and none of maiko.</li>
<li><strong>Smoking on the street is fined</strong> in central Kyoto, all of Osaka City and Chiyoda City in Tokyo. Use the smoking areas.</li>
<li><strong>Few bins:</strong> carry your rubbish until you find one, and sort it by the labels.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From JNTO, the Japan Tourism Agency, GO TOKYO and city websites, checked 2 Dec 2026. Most of this is custom, not law: nobody expects a visitor to get everything right, and a smile and &ldquo;sumimasen&rdquo; go a long way.</p>
</div>"""

FINES = """<h2 id="fines">Rules with fines vs good manners</h2>
<p>Almost everything on this page is custom: good manners that make life easier for everyone, with nobody to fine you. A few things are different. Some cities have ordinances with fines, mostly about smoking on the street, and some national laws apply wherever you are. These are the ones a visitor can break without meaning to, with the amounts as the official pages give them.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Place</th><th>Rule</th><th>Fine</th><th>Source</th></tr></thead>
<tbody>
<tr><td><strong>Kyoto:</strong> the city centre, Kyoto Station and around, Kiyomizu and Gion</td><td>No smoking on the street, walking, standing or cycling. The city asks everyone not to smoke outdoors in public places anywhere in Kyoto.</td><td>1,000 yen in these areas. Heated tobacco and e-cigarettes are not fined there but are &ldquo;subject to guidance&rdquo;.</td><td>Kyoto City</td></tr>
<tr><td><strong>Osaka City:</strong> the whole city, since 27 January 2025</td><td>No smoking on the street, heated tobacco included. The city&rsquo;s flyer counts about 300 smoking spots.</td><td>1,000 yen</td><td>Osaka City</td></tr>
<tr><td><strong>Chiyoda City, Tokyo</strong> (Tokyo Station, Marunouchi, Akihabara): the whole ward except the Imperial Palace</td><td>No smoking on roads and in designated public places, even standing still or with a pocket ashtray; cigarettes and heated tobacco.</td><td>2,000 yen &ldquo;for the time being&rdquo; (the ordinance allows up to 20,000 yen), paid on the spot or later by payment slip</td><td>Chiyoda City</td></tr>
<tr><td><strong>Shinjuku City, Tokyo:</strong> the whole city</td><td>No smoking cigarettes or heated tobacco on roads while walking, standing or cycling, except in designated places.</td><td>Not stated on the pages we read</td><td>Shinjuku City</td></tr>
<tr><td><strong>Takayama</strong></td><td>No throwing away cigarette butts or empty cans.</td><td>1,000 yen if you ignore a ranger&rsquo;s instructions</td><td>Takayama City tourism site</td></tr>
<tr><td><strong>Hakuba Village</strong></td><td>Manners Ordinance: no drinking or smoking while walking, no loud noise late at night, no fireworks in public places after 10 p.m., no littering.</td><td>&ldquo;Penalties including fines&rdquo; since 1 July 2026; amounts not stated</td><td>Hakuba Village</td></tr>
<tr><td><strong>Gion, Kyoto</strong> (national law, quoted by the local council)</td><td>Blocking the road or pavement, for example stopping to take photos or stepping out into the road.</td><td>Up to 50,000 yen (Road Traffic Act)</td><td>Southern Gionmachi Council</td></tr>
<tr><td><strong>Gion, Kyoto</strong></td><td>Obstructing or following someone, such as a geiko or maiko.</td><td>Detention of less than 30 days or a fine of less than 10,000 yen (Minor Offenses Act or Kyoto Prefecture&rsquo;s nuisance ordinance)</td><td>Southern Gionmachi Council</td></tr>
<tr><td><strong>Gion, Kyoto</strong></td><td>Entering temples, shrines or private property (&ldquo;places other than stores and roads&rdquo;) without permission.</td><td>Up to three years&rsquo; imprisonment or a fine of up to 100,000 yen</td><td>Southern Gionmachi Council</td></tr>
<tr><td><strong>Gion, Kyoto</strong></td><td>Throwing away rubbish.</td><td>A fine of up to 30,000 yen (ordinance)</td><td>Southern Gionmachi Council</td></tr>
<tr><td><strong>Shinkansen</strong> (Tokaido, Sanyo and Kyushu): a rail company rule, not a law</td><td>Baggage of over 160 cm in total (length, width and height) needs a reserved seat with an oversized baggage area; over 250 cm cannot be taken on board.</td><td>A 1,000 yen baggage fee without that reservation</td><td>JR Central</td></tr>
</tbody></table></div>
<ul>
<li><strong>Anywhere in Japan:</strong> damaging or writing on cultural property is a crime. &ldquo;Damaging cultural property may result in steep fines&rdquo;, as Kyoto&rsquo;s tourism association puts it.</li>
<li><strong>The &ldquo;10,000 yen photo fine&rdquo; in Gion:</strong> you may read about it, but we did not find that figure on the council&rsquo;s sign, in its message or on the Kyoto pages we read. The 10,000 yen in official material is the ceiling for obstructing or following someone, in the table above.</li>
<li><strong>Kyoto&rsquo;s smoking rule, two wordings:</strong> the tourism association says smoking is banned outside designated areas on all the city&rsquo;s streets; the city&rsquo;s own page asks everyone not to smoke outdoors and fines only in the enforcement areas. Either way: use a designated smoking area.</li>
</ul>
<h3>Rules without a fine</h3>
<ul>
<li><strong>Escalators in Saitama Prefecture</strong> (since October 2021) <strong>and Nagoya</strong> (since October 2023): ordinances say escalator users must stand still. Saitama&rsquo;s says &ldquo;There are no penalty provisions&rdquo;, and Nagoya&rsquo;s page states none.</li>
<li><strong>Shibuya, Tokyo:</strong> drinking on the street, in parks and other public places around Shibuya Station is prohibited every day from 18:00 to 05:00 the next morning, under a city ordinance. The page we read gives no penalty.</li>
<li><strong>Kamakura:</strong> the city&rsquo;s manners ordinance names eating or drinking while walking in a narrow or crowded place as a nuisance, but &ldquo;does not prohibit or regulate&rdquo; it.</li>
</ul>
""" + sources(["kyoto_city", "kyoto_kta", "osaka", "chiyoda", "shinjuku", "takayama", "hakuba", "gion", "jrcentral", "jta", "saitama", "nagoya", "shibuya", "kamakura"],
              "Fines are the amounts on the official pages on that date; cities change their rules, so look for the signs.")

GREETINGS = """<h2 id="greetings">Greetings and bowing</h2>
<ul>
<li><strong>Bowing:</strong> &ldquo;Learning every single rule for how and when to bow isn&rsquo;t necessary for non-Japanese people unless you are in a very formal situation. However, a courteous nod or bow of the head when greeting someone or entering and leaving an establishment will go a long way&rdquo; (JNTO).</li>
<li><strong>Touch:</strong> &ldquo;In general, Japanese people are less prone to body contact during everyday interactions.&rdquo; That goes for hugs, kisses and handshakes as greetings. It is not frowned upon as such, so watch how people around you do it.</li>
<li><strong>A few words</strong> help more than a perfect bow: <em>sumimasen</em> (sorry, excuse me, and sometimes thank you), <em>arigato gozaimasu</em> (thank you) and <em>yoroshiku onegaishimasu</em> when someone does something for you or when you meet. More in <a href="#words">Words that help</a>.</li>
<li><strong>Station staff pointing</strong> at a train are checking that it is safe. &ldquo;They aren&rsquo;t pointing at you or other passengers on the platform&rdquo; (Tokyo&rsquo;s manners handbook).</li>
</ul>
""" + sources(["jnto_manners", "tmg"])

SHOES = """<h2 id="shoes">Shoes and indoors</h2>
<ul>
<li><strong>At the entrance:</strong> &ldquo;take off your shoes at the entrance area inside the doorway and slip on the indoor-use slippers provided and then neatly place your shoes either in the shoebox provided or to the side out of the way&rdquo; (JNTO). This entrance is the genkan.</li>
<li><strong>Where:</strong> in &ldquo;the vast majority of Japanese homes&rdquo;, and at &ldquo;many Japanese-style restaurants, temples, hot springs etc.&rdquo;, so &ldquo;always be careful to check&rdquo;. Some hotels and lodgings ask for it too. GO TOKYO: &ldquo;Check with the staff if you are not sure.&rdquo;</li>
<li><strong>Tatami:</strong> slippers off too. &ldquo;Do not enter a tatami room wearing shoes or slippers&rdquo; (Tokyo&rsquo;s handbook). At restaurants, try not to step on the edges of the mats or on the cushions.</li>
<li><strong>Toilet slippers:</strong> if there are slippers at the toilet door, change into them, and back again when you leave.</li>
<li><strong>Temples:</strong> you may need to take your shoes off to go into the buildings: leave them on the shelves, or carry them in the plastic bags some temples give out. &ldquo;Don&rsquo;t forget to wear a good pair of socks&rdquo; (JNTO). In Kyoto, &ldquo;remove your shoes when asked&rdquo; at heritage sites.</li>
<li><strong>Ryokan:</strong> the staff explain the house customs, shoes included. Yukata and slippers &ldquo;can sometimes be worn outside, sometimes not&rdquo;.</li>
<li><strong>Onsen:</strong> shoes off at the entrance, and slippers off before the changing room.</li>
<li><strong>What to wear:</strong> &ldquo;Having easy-to-slip-on shoes will make life easier if you are traveling around&rdquo; (JNTO).</li>
</ul>
""" + sources(["jnto_manners", "gotokyo", "tmg", "gourmet", "jnto_shrine", "kyoto_kta", "jnto_onsen"])

TRAINS = """<h2 id="trains">Trains and stations</h2>
<h3>Phones and voices</h3>
<ul>
<li>&ldquo;While talking in preferably soft voices on the train is certainly acceptable, speaking at any volume on your phone is generally frowned upon while riding trains and buses&rdquo; (JNTO). Keep your phone on silent mode.</li>
<li>Near the <strong>priority seats</strong>, GO TOKYO asks you to turn mobile devices off; some railways ask this too. Rules differ by company, so follow the signs on each line.</li>
<li>On a long-distance train such as the <strong>Shinkansen</strong>, &ldquo;it is okay to use the corridor between cars&rdquo; for a call (JNTO).</li>
</ul>
<h3>Seats and space</h3>
<ul>
<li><strong>Priority seats</strong> in every car are for older people, people with disabilities, illness or injury, pregnant women and people with infants. If someone needs the seat, offer it.</li>
<li><strong>Women-only cars:</strong> JR and private lines &ldquo;generally have women-only cars&rdquo;, usually the first or last car at the morning and evening rush; times and places vary by company and line. Children of elementary school age and younger, people with disabilities and their carers can use them too (GO TOKYO).</li>
<li><strong>Tactile paving</strong> (the raised yellow tiles) marks paths for blind people: don&rsquo;t stand on it or put bags on it.</li>
</ul>
<h3>Queues and getting on</h3>
<ul>
<li>The door positions are marked on the platform. Line up there, keep behind the yellow line, and let people off before you get on.</li>
<li>In the rush, &ldquo;expect some pushing and shoving ... this is not aggressive behavior, just the product of daily life in a metropolis&rdquo; (GO TOKYO). Once you are on, move in from the doors.</li>
</ul>
<h3>Escalators</h3>
<ul>
<li>You will see people standing on one side and walking up the other. <strong>No official source we read says which side to stand on</strong>, in Tokyo, Osaka or anywhere else.</li>
<li>What the official sources do say: &ldquo;For your safety, however, you should stand still while holding the handrail. If you are in a hurry, use the stairs instead&rdquo; (Tokyo&rsquo;s handbook). JR West: hold the handrail, stand within the yellow lines, don&rsquo;t run, and keep hold of your luggage.</li>
<li>Saitama Prefecture and Nagoya City have ordinances that say escalator users must stand still, with no penalty. Saitama asks people to stand on both the left and the right, because some people can only hold one handrail.</li>
<li>So: stand still, hold the handrail, and follow the signs where you are.</li>
</ul>
<h3>Bags and big suitcases</h3>
<ul>
<li>Take your <strong>backpack off</strong> and carry it by hand or put it on the rack, &ldquo;so you don&rsquo;t bump into others&rdquo; (JNTO). Don&rsquo;t leave suitcases by the doors.</li>
<li>Try to avoid the rush hours with large luggage; the Japan Tourism Agency suggests lockers, luggage storage or a luggage courier instead.</li>
<li><strong>Shinkansen:</strong> bags over 160 cm in total need a reserved seat with an oversized baggage area, or there is a 1,000 yen fee (see the <a href="#fines">table</a>).</li>
</ul>
<h3>Eating, walking, smoking</h3>
<ul>
<li>&ldquo;You can eat on long-distance trains such as the Shinkansen and limited express services ... However, eating on local or subway trains is generally considered impolite and should be avoided&rdquo; (JNTO).</li>
<li>Throw food and drink waste in the bins in the station or on the train. Don&rsquo;t walk while looking at your phone in the station, and keep selfie sticks away from the platform edge (JR West).</li>
<li>No smoking or vaping on trains; many stations are fully non-smoking.</li>
</ul>
""" + sources(["jnto_manners", "jnto_train", "jrwest", "gotokyo", "keio", "osaka", "tmg", "saitama", "nagoya", "jta", "jrcentral"],
              "We could not read JR East&rsquo;s, Tokyo Metro&rsquo;s or Toei&rsquo;s own manners pages for this guide, so Tokyo&rsquo;s railway rules come from GO TOKYO and the Tokyo handbook.")

EATING = """<h2 id="eating">Eating and drinking</h2>
<h3>At the table</h3>
<ul>
<li>Say <em>itadakimasu</em> before you eat and <em>gochisosama desu</em> afterwards. In a group, people normally wait until everyone has their food, and it is good manners to ask before you take the last piece from a shared dish (JNTO).</li>
<li>&ldquo;Leaving leftover food is frowned upon, and asking to take home your leftovers is generally not accepted.&rdquo; Most places don&rsquo;t allow outside food either. In a group, you are usually expected to order at least one item each (Tokyo&rsquo;s handbook).</li>
<li>&ldquo;In Japan, it&rsquo;s normal to eat with a bowl in one hand and chopsticks in the other.&rdquo; Take food from a shared platter onto your own small plate first.</li>
</ul>
<h3>Chopsticks</h3>
<ul>
<li>&ldquo;The two biggest no-no&rsquo;s of chopstick use are sticking them vertically in your bowl of rice and passing food from chopsticks to chopsticks&rdquo; (JNTO). Both are linked to funeral customs.</li>
<li>Try not to stab food, point with your chopsticks, or use them to pull plates around. Rest them on the chopstick rest when you are not using them.</li>
</ul>
<h3>Noodles, sushi and drinks</h3>
<ul>
<li><strong>Slurping noodles</strong> is &ldquo;in general, an accepted practice&rdquo;, but &ldquo;don&rsquo;t feel obligated to slurp yourself&rdquo; (JNTO).</li>
<li><strong>Sushi:</strong> dip the fish, not the rice, in soy sauce, and don&rsquo;t mix wasabi into the soy sauce. &ldquo;These rules can be stringent at nicer sushi establishments, but conveyor belt restaurants and chains are more laid back.&rdquo;</li>
<li><strong>Pouring:</strong> pour for others, let them pour for you, and hold your glass up a little. &ldquo;If you&rsquo;re not looking for refills, just leave your glass full.&rdquo;</li>
<li><strong>Drinking outdoors</strong> is legal, &ldquo;especially during the hanami season&rdquo;, but keep it calm and take your litter home (JNTO). The legal drinking age is 20 (National Tax Agency). Around Shibuya Station, street drinking is banned at night (see <a href="#fines">Rules with fines</a>).</li>
</ul>
<h3>Paying, tipping and the otoshi</h3>
<ul>
<li><strong>No tipping:</strong> &ldquo;Japan does not have a tipping culture. In restaurants, hotels, taxis, and other services, you only need to pay the amount shown on the bill&rdquo; (JNTO). A tip at a restaurant &ldquo;will almost certainly be refused&rdquo; (Tokyo&rsquo;s handbook). In Osaka&rsquo;s words, &ldquo;simply saying &lsquo;arigato&rsquo; (thank you) is fine.&rdquo;</li>
<li><strong>The exception:</strong> a private guide or interpreter &ldquo;may accept a tip&rdquo;, but it &ldquo;is not expected and should be done discreetly&rdquo;, in an envelope (JNTO).</li>
<li><strong>Oshibori and water:</strong> many restaurants give you a wet hand towel and a glass of water; the water is normally free.</li>
<li><strong>Otoshi:</strong> at pubs and bars you may get a small appetiser with your drink. It &ldquo;is often automatically added to your bill as a cover charge&rdquo; (Tokyo&rsquo;s handbook). For the seat charges in Shinjuku&rsquo;s small bars, see our <a href="/blog/golden-gai-omoide-yokocho?src=__SRCQ__">Golden Gai and Omoide Yokocho guide</a>.</li>
<li><strong>Paying:</strong> ask whether you pay at the table or at the register. Some places sell meal tickets from a machine by the door, and at some you clear your own tray. Cancel a booking you can&rsquo;t keep: there may be a fee.</li>
<li><strong>Queues:</strong> join the back, and if friends arrive later, &ldquo;it is polite to all go to the back of the queue if wishing to stay together&rdquo; (GO TOKYO).</li>
</ul>
<h3>Eating while walking</h3>
<ul>
<li>No law bans it across Japan, but it is &ldquo;generally considered bad manners in Japan to eat while walking&rdquo; (Kanazawa City Tourism Association). Ask the shop where you can eat what you bought.</li>
<li>Kyoto&rsquo;s Nishiki Market asks you to eat &ldquo;in front of or inside the shop where you bought it&rdquo;. Tokyo&rsquo;s handbook asks you not to eat or drink in galleries and museums, or on paths leading to shrines and temples.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["jnto_manners", "jnto_food", "gourmet", "tmg", "jnto_laws", "shibuya", "jnto_tip", "jnto_faq", "osaka", "gotokyo", "kanazawa", "nishiki"]) + (
    # one quiet food tours row at the end of the section (2 Dec 2026), the same helper as w107's "More evening tours"
    # (owner, 2 Dec 2026) a three-card photo box instead of a link row: the partner's food photos (no faces), the same
    # photos and alt text as on the station and city guides
    "\n" + __import__("arigato_row").box("arigato-" + SLUG, "Food tours with a local guide", [
        ("shibuya-street-food", "/images/tokyo-shibuya-okonomiyaki-800.webp", "Okonomiyaki with noodles, cut open on a hotplate",
         "Tokyo: Shibuya food tour", "Evening, with a local guide: Shibuya's izakaya and street food"),
        ("kyoto-gion-night-tour", "/images/kyoto-gion-sashimi-800.webp", "Sashimi on a bamboo mat with a shiso leaf and a small yellow chrysanthemum",
         "Kyoto: Gion evening food tour", "Evening, with a local guide: Gion and a kaiseki-style dinner"),
        ("osaka-dontonbori-day-tour", "/images/osaka-dotonbori-takoyaki-800.webp", "Takoyaki in a paper boat, held up beside the Dotonbori canal in Osaka",
         "Osaka: Dotonbori food tour", "Daytime, with a local guide: Osaka street food by the canal")]) + "\n")

SHRINES = """<h2 id="shrines">Shrines and temples</h2>
<h3>At a shrine</h3>
<ol>
<li><strong>The torii gate:</strong> &ldquo;Bowing once in front of the torii gate is the correct&mdash;if not always practiced&mdash;way to enter&rdquo; (JNTO). The centre of the path is &ldquo;technically reserved for the enshrined deity&rdquo;, so walk to one side (GO TOKYO).</li>
<li><strong>The water basin:</strong> scoop water with the ladle in your right hand and rinse your left hand; then hold it in your left and rinse your right; pour a little into your left hand, rinse your mouth and spit beside the basin. &ldquo;Never touch the ladle directly to your mouth&rdquo;, and one scoop does all three steps (JNTO). Meiji Jingu adds: rinse your left hand again, let the last water run down the handle, and don&rsquo;t throw coins into the water.</li>
<li><strong>Praying:</strong> put a coin in the offering box if you like, ring the bell if there is one, bow twice, clap twice, make your wish with your hands together, and bow once more.</li>
</ol>
<h3>At a temple</h3>
<ul>
<li>&ldquo;Temples are not as strict as shrines in terms of prayer ritual. However, please behave in a calm and respectful manner&rdquo; (JNTO).</li>
<li><strong>Don&rsquo;t clap.</strong> &ldquo;This rite is reserved for Shinto shrines&rdquo; (GO TOKYO). Pray quietly.</li>
<li><strong>Incense:</strong> light it, put the flame out &ldquo;by waving your hand (rather than blowing it out with your mouth)&rdquo;, place it in the burner and pray.</li>
</ul>
<h3>At both</h3>
<ul>
<li>&ldquo;Behave quietly and follow the posted signs and instructions. Please avoid wearing overly revealing clothing, and do not enter areas marked as restricted&rdquo; (JNTO).</li>
<li><strong>Photos:</strong> some areas are off-limits &ldquo;due to their sacred nature&rdquo;, so look for signs. At Meiji Jingu: no photos or videos at the main sanctuary where people pray, no drones, and eating, drinking or smoking only in the designated areas. Each shrine and temple sets its own rules.</li>
<li><strong>Don&rsquo;t touch or mark anything:</strong> damaging cultural property is a crime (Japan Tourism Agency, GO TOKYO).</li>
</ul>
""" + sources(["jnto_shrine", "gotokyo", "meiji", "jnto_faq", "jta"])

ONSEN = """<h2 id="onsen">Onsen and tattoos</h2>
<ul>
<li><strong>No swimsuit:</strong> &ldquo;Most facilities have separate baths for male and female guests. In these facilities, remove all clothing before entering. A few facilities will have shared baths, and in these places, a swimsuit is required&rdquo; (JNTO). Some mixed baths give you a bathing garment (yuami-gi). &ldquo;If you are unsure, just ask.&rdquo;</li>
<li><strong>Wash first,</strong> sitting at one of the washing stations, with soap and shampoo, and rinse off well; remove makeup. Then pour hot water over yourself before you get in (kakeyu). Turn the shower off when you&rsquo;re not using it, and don&rsquo;t splash your neighbours.</li>
<li><strong>The small towel</strong> is for washing and covering up on the way, &ldquo;not for use in the bath&rdquo;: fold it on your head or by the side. Tie up long hair.</li>
<li><strong>In the water:</strong> speak softly, don&rsquo;t swim or put your head under, and towel off lightly before you go back to the changing room. No laundry in the bath.</li>
<li><strong>No phones or cameras</strong> in the bathing area. JNTO calls photos there &ldquo;absolutely forbidden&rdquo;, for everyone&rsquo;s privacy.</li>
<li><strong>No alcohol before a bath:</strong> &ldquo;it can affect your judgment&rdquo; (JNTO). Tokyo&rsquo;s sento are usually around 42 &deg;C.</li>
<li><strong>Valuables</strong> go in the locker; at a Tokyo sento, take the key into the bath with you.</li>
</ul>
<h3>Tattoos: rules differ by facility</h3>
<ul>
<li>JNTO: &ldquo;Tattoos are generally not permitted in hot springs, public bathhouses, swimming pools, or gyms. However, there are some exceptions depending on the type of establishment and the individual owner.&rdquo; Municipal and outdoor-style baths &ldquo;tend to be more tolerant&rdquo;, and &ldquo;local sentos also often allow tattoos.&rdquo;</li>
<li>JNTO&rsquo;s onsen guide says this &ldquo;is beginning to change&rdquo;; Tokyo&rsquo;s handbook says most communal baths &ldquo;do not welcome those with tattoos&rdquo;; GO TOKYO and Osaka say &ldquo;some facilities&rdquo; refuse entry. The official sources don&rsquo;t agree on how common it is.</li>
<li><strong>What to do:</strong> check the facility&rsquo;s rules before you go. Tattoo cover sheets are sold at many onsen but &ldquo;are generally only suitable for very small tattoos&rdquo;. A private bath (kashikiriburo) is the easy option, and many ryokan have one.</li>
<li>Outside the bath, &ldquo;Tattoos generally do not cause problems in everyday life in Japan&rdquo; (JNTO).</li>
</ul>
""" + sources(["jnto_manners", "jnto_onsen", "jnto_faq", "gotokyo", "tmg", "sento", "osaka"])

PHOTOS = """<h2 id="photos">Taking pictures of people</h2>
<ul>
<li>&ldquo;When taking photos of people, it is best to ask for permission beforehand&rdquo; (JNTO). Osaka&rsquo;s tourism bureau adds that people in your snapshots &ldquo;can assert rights to the usage of their images&rdquo;.</li>
<li>Some shops and facilities have &ldquo;no photography&rdquo; signs. Don&rsquo;t go into off-limits areas or out into the road for a picture, and take great care near trains: &ldquo;Taking photos near a train is very dangerous&rdquo; (Tokyo&rsquo;s handbook).</li>
<li>The Japan Tourism Agency&rsquo;s short version: be considerate when taking photos, and stay off private property.</li>
</ul>
<h3>Kyoto and Gion</h3>
<ul>
<li>&ldquo;Do not stop, touch, follow, or take unauthorized photos/videos of any geiko (regional term for geisha) or maiko (apprentice geisha) you see walking around. The geiko and maiko are not tourist attractions&rdquo; (Kyoto City Tourism Association). &ldquo;Photography is prohibited in many Gion areas, in parts of shrines and temples, and in some restaurants.&rdquo;</li>
<li><strong>The signs in Gion</strong> (&ldquo;Rules of the Gion-Machi District&rdquo;): no photography on private roads; do not stop on public roads or walk in the roadway; do not take photos of maiko; take your rubbish with you.</li>
<li>The local council&rsquo;s message: Gion &ldquo;is therefore not a theme park, but a place where people live their daily lives&rdquo;, and &ldquo;a report by a resident may result in police officers being called to the scene.&rdquo; The laws it quotes are in the <a href="#fines">fines table</a>.</li>
<li>At busy places such as Kiyomizudera, Nishiki Market and Arashiyama, try not to stop the flow of people for photos. Speak quietly in the residential streets. Our <a href="/blog/kyoto-travel-guide?src=__SRCQ__">Kyoto travel guide</a> has the rest of Kyoto.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["jnto_faq", "osaka", "tmg", "jta", "kyoto_kta", "gion"])

RUBBISH = """<h2 id="rubbish">Rubbish</h2>
<ul>
<li><strong>Few bins:</strong> &ldquo;Public trash cans can be limited, so you may need to carry your trash with you until you find one&rdquo; (JNTO). GO TOKYO suggests carrying a small bag to take your rubbish back to where you are staying.</li>
<li><strong>Sort it:</strong> most bins have separate openings for burnable rubbish, non-burnable rubbish and recyclables such as cans, glass and plastic bottles. Check the labels. Rules differ by city, and lodgings have their own.</li>
<li><strong>Takeaway:</strong> Kyoto asks you to buy takeaway food from places that have their own bins, and &ldquo;Do not litter under any circumstances.&rdquo;</li>
<li><strong>Toilets:</strong> &ldquo;Put toilet paper in the toilet, not in the trash can&rdquo; (GO TOKYO).</li>
</ul>
""" + sources(["jnto_faq", "gotokyo", "jta", "tmg", "kyoto_kta", "jrwest"])

SMOKING = """<h2 id="smoking">Smoking</h2>
<ul>
<li>&ldquo;Japan has designated places for smoking in public. Smoking while walking on the street or throwing your butts on the ground is prohibited and may incur a fine&rdquo; (JNTO). The designated outdoor areas are limited, so look for them on maps and signs. Vaping is prohibited in many public places too.</li>
<li><strong>Indoors:</strong> GO TOKYO says smoking is &ldquo;in principle&rdquo; prohibited at dining, shopping and accommodation facilities, except in designated smoking areas, and JNTO says smoking &ldquo;is not allowed in most restaurants and bars, except in designated areas&rdquo;. One Osaka tourism page still describes smoking as generally tolerated in restaurants and caf&eacute;s; we follow GO TOKYO and JNTO, and so should you: expect non-smoking indoors except in a designated room or area.</li>
<li><strong>Where it is fined:</strong> the street-smoking ordinances of Kyoto, Osaka, Chiyoda and Shinjuku are in the <a href="#fines">table</a>. Even where there is no fine, many places ask you not to smoke outside: Tokyo&rsquo;s handbook says &ldquo;Many localities also prohibit smoking outside, including on the street and in parks.&rdquo;</li>
</ul>
""" + sources(["jnto_manners", "jnto_faq", "gotokyo", "jnto_laws", "osaka", "tmg"])

MONEY = """<h2 id="money">Money and tax-free shopping</h2>
<ul>
<li><strong>Carry some cash:</strong> most shops and restaurants take cards, but &ldquo;Japan is still a cash culture. In particular, small stores and guest houses may only accept cash&rdquo; (JNTO). Many shops show the payment methods they accept at the door or the register.</li>
<li><strong>Buses:</strong> on many buses you pay the exact fare as you get off; most have a change machine, and you get no change if you put in too much (JNTO).</li>
<li><strong>Prices are as marked:</strong> &ldquo;Very few shops in Japan allow haggling over prices&rdquo; (Tokyo&rsquo;s handbook). Ask before trying clothes on, don&rsquo;t open a product before you pay, and put back what you don&rsquo;t buy where you found it.</li>
<li><strong>Tax-free shopping changed on 1 November 2026.</strong> It is now a refund: at a tax-free shop you pay the price with tax, and the consumption tax is refunded after your goods are confirmed as exported when you leave Japan. Within 90 days of buying, show your passport at a tax-free procedure terminal at the airport or seaport <strong>before you check in your bags</strong>. Purchases of 5,000 yen or more (before tax) per day at the same store qualify; things you eat or use up in Japan get no refund. For how the refund is paid, ask the tax-free shop (Japan Tourism Agency).</li>
<li>Some JNTO pages still describe the old in-store exemption; they predate the change.</li>
</ul>
""" + sources(["jnto_faq", "tmg", "jnto_train", "jnto_shop", "jta_tax"])

WORDS = """<h2 id="words">Words that help</h2>
<ul>
<li><strong>Sumimasen:</strong> sorry, excuse me, and sometimes thank you.</li>
<li><strong>Arigato gozaimasu:</strong> thank you.</li>
<li><strong>Yoroshiku onegaishimasu:</strong> when someone does something for you, or when you meet.</li>
<li><strong>Ojamashimasu:</strong> as you go into someone&rsquo;s home, like &ldquo;sorry for barging in&rdquo;.</li>
<li><strong>Itadakimasu</strong> before a meal and <strong>gochisosama desu</strong> after it.</li>
<li><strong>Tatu shiiru ga arimasu ka?</strong> &ldquo;Do you have any tattoo seals?&rdquo;, at an onsen (JNTO UK).</li>
</ul>
<p>To hear them said out loud, try <a href="/japan-phrasebook?src=__SRCQ__">Fuku&rsquo;s Phrasebook</a>, our tap-to-hear Japanese starter words, which also work offline.</p>
""".replace("__SRCQ__", SRCQ) + sources(["jnto_manners", "jnto_onsen"])

PLAN = """<h2 id="plan">Plan the rest of the trip</h2>
<p>Our <a href="/japan?src=__SRCQ__">Japan hub</a> has the airport and station guides, the Pocket Guides and the routes beyond Tokyo and Kyoto. To see what the whole trip costs, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. For packing, visas and seasons, see our <a href="/blog/japan-travel-packing-guide?src=__SRCQ__">Japan travel and packing guide</a>.</p>
""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Every fact was checked on 2 December 2026 against JNTO, the Japan Tourism Agency, GO TOKYO and the Tokyo Metropolitan Government&rsquo;s manners handbook, the Kyoto City Tourism Association, Kyoto City, the Southern Gionmachi Council, Osaka City and its tourism bureau, Chiyoda, Shinjuku, Shibuya, Kamakura and Nagoya cities, Saitama Prefecture, JR West, JR Central, Keio, Meiji Jingu and the Tokyo Sento Association. We keep the sources&rsquo; own hedges (&ldquo;generally&rdquo;, &ldquo;in many places&rdquo;), and we mark which rules are laws with fines and which are custom. Where an official page did not tell us something (which side of an escalator to stand on, Shinjuku&rsquo;s fine, a 10,000 yen photo fine in Gion) we say so instead of guessing. We could not read the Tokyo railway companies&rsquo; own manners pages or the Association of Shinto Shrines&rsquo; pages for this version. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>2 Dec 2026:</strong> first version.</li>
</ul>
</div>"""

CTA = """<div class="cta-box">
            <h3>Packing for Japan?</h3>
            <p>Use PackSmart to create your personalized Japan packing list with smart recommendations based on your travel dates and destinations.</p>
            <a href="https://www.packsmartapp.com/#plan">Start Your Packing List</a>
        </div>"""


def _card(title, text, slug, tag):
    return ('        <div class="related-card">\n            <div class="related-card-body">\n                <h4>%s</h4>\n                <p>%s</p>\n'
            '                <a href="https://www.packsmartapp.com%s">Read More <span class="related-arrow">&rarr;</span></a>\n                <div class="related-tag">%s</div>\n            </div>\n        </div>\n') % (title, text, slug, tag)


RELATED = ('<div class="related-posts">\n    <h3>Related Guides</h3>\n    <div class="related-grid">\n'
    + _card("Japan Travel &amp; Packing Guide 2026", "What to pack, entry rules, money, transport and seasons for a first trip.", "/blog/japan-travel-packing-guide", "Destination Guide")
    + _card("Golden Gai and Omoide Yokocho", "Shinjuku&rsquo;s small bars and yakitori alleys: hours, seat charges and the house rules.", "/blog/golden-gai-omoide-yokocho", "City Guide")
    + _card("Kyoto Travel Guide", "Temples, Gion, getting around and where to stay in Kyoto.", "/blog/kyoto-travel-guide", "Destination Guide")
    + '    </div>\n</div>')

# ---- tours box: a search for tea ceremonies (partner D7IXONS, its own cmp so clicks can be told apart), as in w114.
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

GYG_Q = "japan tea ceremony"
GYG_CMP = "ps-japan-etiquette-gyg"
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-japan-etiquette").replace("__HEAD__", "Tea ceremony and cultural experiences")
           .replace("__BLURB__", "Tea ceremonies and other hands-on cultural experiences, as listed by our partner, where a host shows you the manners step by step. Check what is included, the meeting point and the language before you book.")
           .replace("__MORE__", "See more tea ceremony experiences")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted searches under the tours box (as w114's row): our own words, no partner name; outside the box, so the row
#      stays if the widget does not load.
GYG_PICKS_PID = "gyg-japan-etiquette-picks"
GYG_PICKS = [("Tea ceremony in Kyoto", "tea ceremony kyoto"),
             ("Tea ceremony in Tokyo", "tea ceremony tokyo")]
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">By city</strong> (partner link): %s</p>') % (
    GYG_PICKS_PID, " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-japan-etiquette-%d" % (quote(q), GYG_PARTNER, n)), lab)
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
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published December 2, 2026 · Last updated December 2026 · Facts checked 2 Dec 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    '<p>First time in Japan? Most of what people worry about is custom, not law, and nobody expects a visitor to get it all right. '
    'This guide puts the official advice in one place: greetings, shoes, trains, eating and tipping, shrines and temples, onsen and tattoos, photos, rubbish and smoking. '
    'It also marks the few rules that are city laws with real fines, so you know which ones to take seriously.</p>',
    toc_html,
    QUICK,
    FINES,
    GREETINGS,
    SHOES,
    TRAINS,
    EATING,
    SHRINES,
    ONSEN,
    GYG_BOX,
    GYG_PICKS_ROW,
    PHOTOS,
    RUBBISH,
    SMOKING,
    MONEY,
    WORDS,
    airalo,
    PLAN,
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
if "data-src=" in BODY or len(_src_keys) < 20:
    die("source notes not gathered (%d sources)" % len(_src_keys))
_unused = sorted(set(SRC) - set(_src_keys))
if _unused:
    die("sources listed but not used on the page: %r" % _unused)
SOURCES = ('<h2 id="sources">Sources</h2>\n<p>Every fact on this page comes from the official sources below, '
           'read on 2 December 2026. Rules, fines and house rules change, so look for the signs where you are.</p>\n'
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, 2 Dec 2026)
    __import__("hero_scene").scene("genkan"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Travel Guide • Japan · Published 2 Dec 2026 · __READ__ min read</div>',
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
if "data-ps-placement=\"pickups-japan\"" in page or "airalo-japan\"" in page:
    die("placement id rename failed")

# GA4 click names for partner links the template's click map lacks (idempotent)
for _dom, _nm in (("p.sakuramobile.jp", "Sakura_Mobile"), ("japan-bullettrain.com", "Japan_Bullet_Train"), ("klook.tpo.lu", "Klook")):
    if "'%s'" % _dom not in page:
        page = page.replace("'klook.tpx.li': 'Klook',", "'%s': '%s',\n        'klook.tpx.li': 'Klook'," % (_dom, _nm), 1)
    if "'%s'" % _dom not in page:
        die("could not add %s to the affiliate click map" % _dom)


_vis = re.sub(r"<script[^>]*>.*?</script>", "", BODY, flags=re.S)
for _bad in ("Kumamoto", "Dazaifu", "Mizuho", "Tenmangu", "lift pass", "kumamoto-pocket", "hakata-pocket", "Statistics Bureau"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover text from another guide in the etiquette article: %r" % _bad)
_txt = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", _vis)))
# the note's corrections (etiquette-sources.md): no "10,000 yen photo fine" stated as fact; tax-free is the refund method
# since 1 Nov 2026 and the old in-store deduction is never given as current; no escalator side claimed; no cash trays
if re.search(r"(?:10,000|10000) yen (?:fine )?for (?:taking )?(?:photos|photographs|pictures)", _txt, re.I):
    die("a 10,000 yen photo fine is stated, but no official Gion source gives it")
for _need in ("we did not find that figure on the council", "Tax-free shopping changed on 1 November 2026", "before you check in your bags",
              "No official source we read says which side to stand on", "There are no penalty provisions",
              "One Osaka tourism page still describes smoking as generally tolerated", "Rules differ by facility".lower(),
              "1,000 yen in these areas", "2,000 yen", "Up to 50,000 yen"):
    if _need not in _txt and _need not in _txt.lower():
        die("missing on the page: %r" % _need)
if re.search(r"deducted from your purchase|special bag|tax (?:is|will be) (?:immediately )?(?:deducted|exempted) (?:at|in) the (?:shop|store)", _txt, re.I):
    die("the old in-store tax-free method is described as current")
if re.search(r"stand on the (?:left|right)(?: side)? in (?:Tokyo|Osaka|Kyoto)", _txt, re.I):
    die("an escalator side is claimed for a city, but no official source says it")
if re.search(r"cash tray|money tray|small tray", _txt, re.I):
    die("cash trays are mentioned, but no official source covers them")
# friendly tone: no exclamation marks or hype words in our visible text
_plain = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"<style[^>]*>.*?</style>", "", re.sub(r'<details class="ps-srcbox">.*?</details>', "", _vis.replace(share, ""), flags=re.S), flags=re.S))))   # the share row's own JS says "Copied!"; the Tokyo handbook's official title has one
if "!" in _plain:
    die("exclamation mark in the visible text: %r" % _plain[max(0, _plain.index("!") - 60):_plain.index("!") + 5])
for _w in ("must-see", "must see", "must-eat", "must eat", "hidden gem", "stunning", "breathtaking", "amazing", "unmissable", "bucket list", "never ever", "you must never"):
    if _w in _plain.lower():
        die("hype or scolding word in the visible text: %r" % _w)
# D47: no partner names in our own words (the partner links' own URLs are allowed)
_words = re.sub(r'(href|src)="[^"]*"', "", _vis)
_words = re.sub(r"Photos?: Arigato Travel\.", "", _words)   # the photo credit the partner asked for (a D47 exception)
for _p in ("GetYourGuide", "Airalo", "Klook", "Arigato Travel", "Japan Bullet Train", "japan-bullettrain", "SafetyWing", "Welcome Pickups", "DiscoverCars"):
    if _p.lower() in re.sub(r"<[^>]+>", " ", _words).lower():
        die("partner name in our own words: " + _p)
if re.search(r"__[A-Z][A-Z_]+__", page):
    die("placeholder left in the page: %r" % re.search(r"__[A-Z][A-Z_]+__", page).group(0))
# no outbound links except partner links (D59): every <a href="http..."> in the body must be a partner link
for _h in re.findall(r'<a [^>]*href="(https?://[^"]+)"', BODY):
    if not re.match(r"https?://(www\.)?(packsmartapp\.com|getyourguide\.com|[a-z.]*airalo[a-z.]*|[a-z.]*tpx\.li|[a-z.]*tpo\.lu|tours\.arigatojapan\.co\.jp|wa\.me|api\.whatsapp\.com|twitter\.com|x\.com|www\.facebook\.com|facebook\.com|www\.linkedin\.com|pinterest\.com|www\.pinterest\.com)", html.unescape(_h)):
        die("outbound link that is not a partner link: " + _h[:120])
# every partner link on the page sends the referrer and is labelled sponsored (w72 checks this too)
for _a in re.findall(r'<a [^>]*href="https?://(?:www\.)?(?:japan-bullettrain\.com|getyourguide\.com|tours\.arigatojapan\.co\.jp|[a-z.]*airalo|airalo\.tpx\.li|[a-z.]*tpx\.li|[a-z.]*tpo\.lu)[^"]*"[^>]*>', page):
    _rel = re.search(r'rel="([^"]*)"', _a)
    if not _rel or not {"nofollow", "noopener", "sponsored"} <= set(_rel.group(1).split()) or "noreferrer" in _rel.group(1):
        die("partner link without rel=\"nofollow noopener sponsored\": %s" % _a[:160])
for _pid in ("gyg-japan-etiquette", "gyg-japan-etiquette-picks", "airalo-japan-etiquette", "arigato-japan-etiquette"):
    if page.count('data-ps-placement="%s"' % _pid) != 1:
        die("placement %s not on the page exactly once" % _pid)
# light on partners (owner, 2 Dec 2026): none of these on this page
for _no in ("klook", "discovercars", "economybookings", "radicalstorage", "welcomepickups", "japan-bullettrain", "data-ps-placement=\"jw-"):
    if _no in BODY.lower():
        die("a partner block that does not belong on this page: " + _no)
# the tours box sits after the shrines and onsen sections, not above them
if not (BODY.index('<h2 id="shrines"') < BODY.index('<h2 id="onsen"') < BODY.index('data-ps-placement="gyg-japan-etiquette"') < BODY.index('<h2 id="photos"')):
    die("the tours box is not between the onsen and photos sections")
PUB = os.path.join(ROOT, "public")
for _p in ("japan.html", "japan-budget.html", "japan-phrasebook.html", "blog/japan-travel-packing-guide.html",
           "blog/golden-gai-omoide-yokocho.html", "blog/kyoto-travel-guide.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card, the Japan guide link and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/kumamoto" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Kumamoto card (anchor for the new card) was not found: run w114 first")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Japanese etiquette for visitors: title card with a pair of shoes left on a step" width="680" height="340" loading="lazy">\n'
            '            <div class="blog-card-body">\n'
            '                <span class="tag">Destination Guide</span>\n'
            '                <h2>%s</h2>\n'
            '                <p>%s</p>\n'
            '                <span class="meta">December 2, 2026 &middot; %d min read</span>\n'
            '                <br><span class="read-more">Read more &rarr;</span>\n'
            '            </div>\n'
            '        </a>\n') % (SLUG, CARD_IMG, esc(H1), CARD_TEXT, READ_MIN)
    bl_new = bl.replace(m.group(1), m.group(1) + card, 1)

# the Japan travel & packing guide is hand-maintained: one marked sentence after the etiquette section's first paragraph
MARK = "<!-- japan-etiquette link -->"
jp = "\n".join(t)
jp_new = jp
if MARK not in jp:
    anchor = re.search(r'(<h2 id="cultural-etiquette">[^<]*</h2>\n<p>[^\n]*</p>)', jp)
    if not anchor:
        die("anchor for the Japan guide link (the Cultural Etiquette section's first paragraph) not found")
    add = ('\n\n%s\n<p style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">'
           'Which rules are city laws with fines, and which are just good manners? Our <a href="/blog/%s" style="color:#00C9A7;text-decoration:underline;">Japanese etiquette guide</a> '
           'covers trains, shoes, shrines, onsen and tattoos, photos in Gion and the street-smoking fines, from official sources.</p>') % (MARK, SLUG)
    jp_new = jp.replace(anchor.group(1), anchor.group(1) + add, 1)

sm = open(SITEMAP, encoding="utf-8").read()
orig = sm
if ("/blog/%s</loc>" % SLUG) not in sm:
    entry = ("  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n") % (URL, TODAY)
    if "</urlset>" not in sm:
        die("sitemap has no </urlset>")
    sm = sm.replace("</urlset>", entry + "</urlset>", 1)
rx = re.compile(r"(<loc>%s/blog/japan-travel-packing-guide</loc>\s*<lastmod>)[^<]*(</lastmod>)" % re.escape(SITE))
if not rx.search(sm):
    die("sitemap entry for the Japan guide not found")
sm = rx.sub(lambda _m: _m.group(0) if re.search(r"<lastmod>([^<]*)", _m.group(0)).group(1) >= TODAY else _m.group(1) + TODAY + _m.group(2), sm, count=1)  # only move the date forward


def make_card_img(write=False):
    """A plain title card in the style of the other cards: the title and a pair of slip-on shoes left neatly on a wooden
    step (the genkan), toes pointing out. No people."""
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
    W, H, S = 680, 340, 2   # drawn at twice the size, then scaled down for smooth edges
    im = Image.new("RGB", (W * S, H * S))
    px = im.load()
    c0, c1 = (15, 15, 35), (30, 64, 175)
    for y in range(H * S):
        for x in range(W * S):
            t_ = min(1.0, max(0.0, (x / (W * S)) * 0.55 + (y / (H * S)) * 0.45))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t_) for i in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    d.text((44 * S, 84 * S), "Japanese", font=ImageFont.truetype(fb, 46 * S), fill=(255, 255, 255))
    d.text((44 * S, 138 * S), "etiquette", font=ImageFont.truetype(fb, 46 * S), fill=(255, 255, 255))
    d.text((46 * S, 214 * S), "Manners, and the rules with fines", font=ImageFont.truetype(fr, 20 * S), fill=(201, 209, 240))
    # a lit shoji panel behind, a wooden step, and a pair of shoes on it, toes out
    d.rectangle((452 * S, 36 * S, 640 * S, 214 * S), fill=(246, 232, 196))
    for x in (499, 546, 593):
        d.rectangle(((x - 2) * S, 36 * S, (x + 2) * S, 214 * S), fill=(150, 112, 70))
    for y in (80, 125, 170):
        d.rectangle((452 * S, (y - 2) * S, 640 * S, (y + 2) * S), fill=(150, 112, 70))
    d.rectangle((446 * S, 30 * S, 646 * S, 36 * S), fill=(120, 84, 50))
    d.rectangle((446 * S, 214 * S, 646 * S, 222 * S), fill=(120, 84, 50))
    d.rectangle((420 * S, 236 * S, 680 * S, 254 * S), fill=(176, 128, 80))   # the step (agari-kamachi)
    d.rectangle((420 * S, 254 * S, 680 * S, 262 * S), fill=(120, 84, 50))
    d.rectangle((0, 262 * S, W * S, H * S), fill=(29, 33, 80))   # the stone floor of the entrance
    def shoe(cx, col, sole):
        # seen from above: a slim slip-on shoe, heel at the step, toe towards the viewer, the opening near the heel
        d.ellipse(((cx - 17) * S, 266 * S, (cx + 17) * S, 334 * S), fill=sole)
        d.ellipse(((cx - 15) * S, 265 * S, (cx + 15) * S, 330 * S), fill=col)
        d.ellipse(((cx - 10) * S, 270 * S, (cx + 10) * S, 298 * S), fill=(40, 30, 30))
        d.line(((cx - 9) * S, 304 * S, (cx + 9) * S, 304 * S), fill=(255, 255, 255, 90), width=2 * S)
    shoe(530, (233, 69, 96), (120, 30, 45))
    shoe(570, (233, 69, 96), (120, 30, 45))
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
if jp_new != jp:
    open(TEMPLATE, "w", encoding="utf-8").write(jp_new)
    changed.append("japan-travel-packing-guide.html (link added)")
if sm != orig:
    open(SITEMAP, "w", encoding="utf-8").write(sm)
    changed.append("sitemap.xml")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
