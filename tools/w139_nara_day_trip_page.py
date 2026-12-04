#!/usr/bin/env python3
"""
w139: new page /blog/nara-day-trip (4 Dec 2026, backlog B110 step 2). Nara as a day trip from Kyoto or Osaka, for the
search "nara day trip": the two stations (Kintetsu Nara, closer to the park, and JR Nara), the trains from Kyoto and
Osaka with the official "about" times (the Kintetsu limited express needs a separate limited express ticket; the Japan
Rail Pass covers JR only; the KINTETSU RAIL PASS 1day for foreign visitors), getting around (the Loop Bus, the bus day
pass, walking); Nara Park and the deer with the official rules in a warning box (wild animals and a natural monument,
deer crackers only, no rubbish bins, stags in autumn, the deer advice line); Todai-ji and the Great Buddha Hall (hours,
the hall's rules, Nigatsu-do); Kasuga Taisha (hours, the lanterns, the morning prayer, no pets or drones); Kofuku-ji
(the five-storied pagoda under restoration, the sources' differing last entry); Naramachi, Gango-ji and Isuien (closed
Tuesdays); a walking day labelled as our example; seasons and events (the winter deer calling on Tobihino with its
official 2026/27 dates, Wakakusa Yamayaki on the fourth Saturday of January with the 2027 date "not announced",
Omizutori 1 to 14 March, blossom and autumn leaves, the antler cutting); help (luggage at the Nara City Tourist
Information Center by JR Nara, the Naramachi centres, phones, 110, 119, the Japan Visitor Hotline) and manners at
temples and shrines. An article without its own Pocket Guide: it points to the Kyoto Station guide, the Kyoto and Osaka
travel guides and the Kyoto and Osaka Pocket Guides. Built from the Fukui Dinosaur Museum generator (w130): same
template, helpers, TOC tiles, FAQ, related posts and the one Sources list. Official sources are NAMED in plain text,
never linked (D59).

Run from the repo root:  python3 tools/w139_nara_day_trip_page.py   (right after w138 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (the hub card after the Kyoto Station card), w75 (Packy,
topic "nara", starters "nara"), w76, w77 (band, kind "kansai"), w79, w87, w92, w97 and w72 (see CLAUDE.md). A card on
/blog and a sitemap entry (this script). Links in, written here (marker ps-nara-link, idempotent): a sentence under
"Nara: Todai-ji and the deer" in the Kyoto travel guide, under "Nara" in the Osaka travel guide, and after "Nara by
JR" in the Kyoto Station guide.

Facts: ONLY from docs/research/nara-sources.md (read 4 Dec 2026: the Nara City Tourism Association's access, tourist
information, seasons and first-timers pages; Todai-ji's annual events; the Nara Deer Preservation Foundation's deer
calling and antler cutting pages) and docs/research/nara-sights-sources.md (read 2 Dec 2026: Nara Park and the deer,
Todai-ji, Kasuga Taisha, Kofuku-ji, Naramachi and Gango-ji, Isuien, Kintetsu's pass, manners), plus the Nara Park deer
lines of japan-safety-sources.md, the JR Pass line of japan-basics-sources.md and 110, 119 and the Japan Visitor
Hotline from japan-basics-sources.md. The notes' "Not verified" sections are obeyed: nothing about the Nara National
Museum's hours (its site was not read), no end date for Kofuku-ji's pagoda repairs, no 2027 date for Wakakusa Yamayaki
given as fact, nothing about fawn season, no JR limited express between Osaka and Nara, no claim about IC cards. Body
copy carries no prices (owner's rule; fees are named as "a fee" and the official pages are named). Partner names never
appear in our own words (D47).

Partner blocks (no Klook, no Booking.com, no luggage storage, no transfer box, no car rental: Nara is a train day trip,
like Dazaifu, which has none): a tours box with a search for "nara day trip" (placement gyg-nara-day-trip, cmp
ps-nara-day-trip) after getting there, and a row of two targeted searches under it (placement gyg-nara-day-trip-picks,
cmp ps-nara-day-trip-1 and -2, as w113); the eSIM tiles copied from the Japan guide (placement airalo-nara-day-trip)
before "Plan the trip". SafetyWing from w64. No food tour row: tools/arigato_row.py has no Nara tour.

Hero: a drawn scene of a five-storied pagoda at dusk over Nara Park, a stone lantern, pines and three deer on the lawn,
no people (tools/hero_scene.py, kind "nara-deer-pagoda"). The blog card image public/images/nara-day-trip-card-680.webp
is drawn here with Pillow (title, a pagoda and a deer); an existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/nara-day-trip.html from the site template plus new body content.
  2. Makes public/images/nara-day-trip-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Kyoto travel guide card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the link sentences (marker ps-nara-link) to the Kyoto travel guide, the Osaka travel guide and the Kyoto
     Station guide.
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
SLUG = "nara-day-trip"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-04"
READ_MIN = 14   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_nara"   # ?src= on our own links from this page

TITLE = "Nara Day Trip from Kyoto or Osaka 2026/27: Trains, Deer Rules, Todai-ji and Kasuga Taisha | PackSmart Blog"
H1 = "Nara Day Trip from Kyoto or Osaka 2026/27"
DESC = ("A Nara day trip from Kyoto or Osaka: Kintetsu or JR, the official deer rules, Todai-ji, Kasuga Taisha, "
        "Naramachi, luggage and the winter deer calling.")
KEYWORDS = ("Nara day trip, Nara day trip from Kyoto, Nara day trip from Osaka, Kyoto to Nara, Osaka to Nara, Nara Park deer, "
            "Todai-ji, Kasuga Taisha, Kofuku-ji, Naramachi, Isuien, Kintetsu Nara, JR Nara")
CARD_IMG = "nara-day-trip-card-680.webp"
CARD_TEXT = ("Kintetsu or JR from Kyoto and Osaka, the official deer rules, Todai-ji, Kasuga Taisha, Naramachi, luggage "
             "and the winter deer calling.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 2 and 4 December 2026; the URLs are
#      in docs/research/nara-sources.md and nara-sights-sources.md.
CHECKED = "Checked 4 December 2026."
SRC = {
    "nct": "Nara City Tourism Association: access, tourist information centres and luggage storage, Nara Park, the deer, Naramachi, Gango-ji, the four seasons and Nara for first-timers (English pages)",
    "visitnara": "Visit Nara (Nara Prefectural Government Tourism Bureau): Nara Park, Todai-ji, Kasuga Taisha, Kofuku-ji and Isuien",
    "pref": "Nara Prefecture, Nara Park quick guide: the deer page (updated 11 September 2026) and how to treat the deer in Nara Park (Japanese)",
    "deerfound": "Nara Deer Preservation Foundation: deer injuries, the deer calling (Shika-yose) and the antler cutting (Japanese)",
    "todaiji": "Todai-ji: opening hours, the Great Buddha Hall, access and the annual events list",
    "kasuga": "Kasuga Taisha: general information, access and the morning prayer (English and Japanese pages)",
    "isuien": "Isuien Garden: the English and Japanese access and opening pages",
    "kintetsu": "Kintetsu Railway: the KINTETSU RAIL PASS 1day and its conditions",
    "jrpass": "Japan Rail Pass official site: the railways the pass covers (as read for our Japan guides, 24 November 2026)",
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
    ("How do I get from Kyoto to Nara?",
     "Two railways run from Kyoto Station. Kintetsu goes to Kintetsu Nara Station, the closer one to Nara Park: the Nara City Tourism Association gives "
     "35 minutes by limited express, which needs a limited express ticket on top of the fare, and Todai-ji gives about 50 minutes. JR goes to JR Nara "
     "Station: about 45 minutes on the Miyakoji Rapid. There is no direct bus between Kyoto and Nara."),
    ("How do I get from Osaka to Nara?",
     "From Osaka Namba, Kintetsu takes about 40 minutes on a direct service to Kintetsu Nara. From Osaka Station, the JR Yamatoji Rapid takes about "
     "50 minutes to JR Nara, and from Tennoji about 36 minutes. All three times are the Nara City Tourism Association's."),
    ("Which station is better for Nara Park, Kintetsu Nara or JR Nara?",
     "Kintetsu Nara. The Nara City Tourism Association gives about an 8-minute walk from Kintetsu Nara to Nara Park, and about 20 minutes on foot from "
     "JR Nara, or 7 minutes on the city loop bus to the Kencho-mae stop. Kofuku-ji is about 5 minutes from Kintetsu Nara."),
    ("Does the Japan Rail Pass cover the trip to Nara?",
     "It covers JR trains, so it covers the JR Miyakoji Rapid from Kyoto and the Yamatoji Rapid from Osaka to JR Nara. Kintetsu is a private railway, "
     "and the official Japan Rail Pass site says private railway sections are extra or not covered."),
    ("Is it safe to feed the deer in Nara?",
     "Only with deer crackers, and with care. Nara Prefecture says the deer are wild animals and sometimes attack: they can charge, butt with their "
     "antlers, bite or kick. Give the crackers one by one and quickly, do not tease them, and when you have none left, show your empty hands. The "
     "Nara City Tourism Association says stags can become aggressive, especially in autumn. Keep small children close."),
    ("What time does Todai-ji open?",
     "Todai-ji's Great Buddha Hall opens 8:00 to 17:00 from November to March and 7:30 to 17:30 from April to October. The Hokke-do and the museum keep "
     "their own hours, which are on the temple's opening hours page."),
    ("Can I leave luggage in Nara for the day?",
     "Yes. The Nara City Tourist Information Center in front of JR Nara Station (East exit) stores suitcases and bags from 9:00 to 18:00 for a fee. "
     "Collect them by 18:00: after that you can only collect them from 9:00 the next day, with an extra day's charge. It does not take valuables, "
     "liquids or dangerous items."),
    ("Can I see the deer calling in winter?",
     "Yes, on Tobihino on Kasuga Taisha's grounds at 10:00. The Nara Deer Preservation Foundation lists the free sessions: 1 to 14 December 2026 "
     "(not on the 13th), then Sundays and public holidays from 10 January to 28 February 2027 (not on 24 January). No booking is needed. They go ahead "
     "in rain and are called off in stormy weather, and the organisers can change the dates."),
    ("When is Wakakusa Yamayaki in 2027?",
     "The Nara City Tourism Association says the burning of Mt Wakakusa is held on the fourth Saturday of January, which in 2027 is 23 January. When "
     "we checked on 4 December 2026 the 2027 programme had not been announced, so check the organisers' announcement before you plan around it."),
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
    "about": [{"@type": "Place", "name": "Nara"}, {"@type": "Place", "name": "Nara Park"}, {"@type": "Place", "name": "Todai-ji"},
              {"@type": "Place", "name": "Kasuga Taisha"}, {"@type": "Place", "name": "Kofuku-ji"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Nara Day Trip", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: Nara in a day"),
    ("getting-there", "Getting there from Kyoto and Osaka"),
    ("around", "Getting around Nara"),
    ("deer", "Nara Park and the deer: the official rules"),
    ("todaiji", "Todai-ji and the Great Buddha"),
    ("kasuga", "Kasuga Taisha"),
    ("kofukuji", "Kofuku-ji"),
    ("naramachi", "Naramachi, Gango-ji and Isuien"),
    ("walk", "A walking day (our example)"),
    ("seasons", "Seasons and events 2026/27"),
    ("help", "Help: luggage, information, phones, manners"),
    ("plan", "Plan the trip"),
    ("save-offline", "The Kyoto and Osaka Pocket Guides"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "getting-there": "Getting there", "around": "Getting around", "deer": "Deer rules",
    "todaiji": "Todai-ji", "kasuga": "Kasuga Taisha", "kofukuji": "Kofuku-ji", "naramachi": "Naramachi", "walk": "A walking day",
    "seasons": "Seasons", "help": "Help", "plan": "Plan", "save-offline": "Pocket Guides", "sources": "Sources", "faq": "FAQ",
    "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Nara in a day"),
    ("getting-there", "&#128646;", "Getting there", "Kintetsu or JR"),
    ("deer", "&#129420;", "The deer", "The official rules"),
    ("todaiji", "&#9961;&#65039;", "Todai-ji", "The Great Buddha"),
    ("kasuga", "&#127982;", "Kasuga Taisha", "Lanterns, hours"),
    ("walk", "&#128694;", "A walking day", "Our example"),
    ("seasons", "&#128197;", "Seasons", "Deer calling, Yamayaki"),
    ("help", "&#129523;", "Help", "Luggage, phones"),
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
<h2>Quick answer: Nara in a day</h2>
<ul>
<li><strong>How long:</strong> from Kyoto, about <strong>35 to 50 minutes</strong> by Kintetsu or about <strong>45 minutes</strong> by JR; from Osaka, about <strong>40 minutes</strong> from Namba by Kintetsu or about <strong>50 minutes</strong> from Osaka Station by JR. There is no direct bus.</li>
<li><strong>Which station:</strong> <strong>Kintetsu Nara</strong> is the closer one, about 8 minutes on foot from Nara Park. JR Nara is about 20 minutes on foot, or 7 minutes on the loop bus.</li>
<li><strong>Tickets:</strong> the Kintetsu limited express needs a <strong>limited express ticket</strong> on top of the fare. The Japan Rail Pass covers JR only, not Kintetsu.</li>
<li><strong>The deer</strong> are wild animals: feed them only deer crackers, quickly, and keep maps and bags out of reach. Stags can be aggressive, especially in autumn.</li>
<li><strong>The big three</strong> are close together in Nara Park: Kofuku-ji (5 minutes from Kintetsu Nara), Todai-ji and its Great Buddha (about 20 minutes on foot) and Kasuga Taisha (about 25 minutes).</li>
<li><strong>Winter 2026/27:</strong> free deer calling on Tobihino at 10:00 on set days in December, January and February; the Great Buddha Hall opens 8:00 to 17:00 from November to March.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From the Nara City Tourism Association, Todai-ji, Kasuga Taisha, Nara Prefecture and the Nara Deer Preservation Foundation, checked 2 and 4 Dec 2026.</p>
</div>"""

GETTING = """<h2 id="getting-there">Getting there from Kyoto and Osaka</h2>
<p>Nara has two main stations about 15 minutes&rsquo; walk apart, on two different railways: <strong>Kintetsu Nara</strong> (Kintetsu Railway) and <strong>JR Nara</strong> (JR). Kintetsu Nara is the closer one to Nara Park and the temples. The Nara City Tourism Association says there is <strong>no direct bus</strong> to or from Osaka or Kyoto.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>From</th><th>Train</th><th>About</th><th>Arrives at</th></tr></thead>
<tbody>
<tr><td><strong>Kyoto Station</strong></td><td>Kintetsu limited express (limited express ticket needed)</td><td>35 minutes</td><td>Kintetsu Nara</td></tr>
<tr><td><strong>Kyoto Station</strong></td><td>Kintetsu, without the limited express (Todai-ji&rsquo;s figure)</td><td>50 minutes</td><td>Kintetsu Nara</td></tr>
<tr><td><strong>Kyoto Station</strong></td><td>JR Miyakoji Rapid</td><td>45 minutes</td><td>JR Nara</td></tr>
<tr><td><strong>Osaka Namba</strong></td><td>Kintetsu, direct service</td><td>40 minutes</td><td>Kintetsu Nara</td></tr>
<tr><td><strong>Osaka Station</strong></td><td>JR Yamatoji Rapid, direct</td><td>50 minutes</td><td>JR Nara</td></tr>
<tr><td><strong>Tennoji (Osaka)</strong></td><td>JR Yamatoji Rapid</td><td>36 minutes</td><td>JR Nara</td></tr>
</tbody></table></div>
<ul>
<li><strong>The Kintetsu limited express</strong> is a separate ticket: the Nara City Tourism Association marks the 35-minute train from Kyoto &ldquo;need surcharge&rdquo;, and Kintetsu says that to board a limited express you buy a limited express ticket as well. Without it, take a train that is not a limited express.</li>
<li><strong>The Japan Rail Pass</strong> covers JR trains, so it takes you to JR Nara. Kintetsu is a private railway: the official Japan Rail Pass site says private railway sections are extra or not covered.</li>
<li><strong>The KINTETSU RAIL PASS 1day</strong> is Kintetsu&rsquo;s own day pass, only for foreign visitors. It covers Kintetsu between Osaka-Namba, Kintetsu-Nara and Kyoto, and Nara Kotsu buses around Nara Park, Nishinokyo and Horyuji. Carry your passport; the limited express still needs its own ticket. It is a digital ticket on your phone. Kintetsu&rsquo;s pass pages give the price and the zones.</li>
<li><strong>At Kyoto Station</strong> the JR and Kintetsu trains leave from different parts of the station: our <a href="/blog/kyoto-station-guide?src=__SRCQ__">Kyoto Station guide</a> has the JR Nara Line platforms and the way to the Kintetsu gate.</li>
<li><strong>Coming back:</strong> the same trains run the other way from the same stations. Check the last train you want on the day, especially if you stay for an evening event.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["nct", "todaiji", "kintetsu", "jrpass"])

AROUND = """<h2 id="around">Getting around Nara</h2>
<ul>
<li><strong>On foot:</strong> from Kintetsu Nara Station, Kofuku-ji is about 5 minutes, Nara Park about 8, Naramachi and Gango-ji about 15, Isuien about 15, Todai-ji about 20 and Kasuga Taisha about 25 (the official pages&rsquo; times).</li>
<li><strong>The Loop Bus:</strong> the Nara City Tourism Association says it &ldquo;runs frequently daily to the main sightseeing destinations around Nara Park and the city center from JR and Kintetsu Nara Stations&rdquo;. From JR Nara, it takes about 7 minutes to the Kencho-mae stop by the park; for Todai-ji, get off at &ldquo;Todai-ji Daibutsuden / Kasuga Taisha-mae&rdquo; and walk about 5 minutes.</li>
<li><strong>A bus day pass:</strong> the Nara Park Nishinokyo 1-Day Pass gives any number of rides on the local buses around Nara Park and Nishinokyo (Yakushi-ji and Toshodai-ji), including the Loop Bus, for one day.</li>
<li><strong>Bicycles and taxis:</strong> the association lists rental bicycles, including power-assisted ones, and sightseeing taxis whose drivers act as guides.</li>
<li><strong>No parking</strong> at Todai-ji or Isuien: the train and bus are the easy way in.</li>
</ul>
""" + sources(["nct", "todaiji", "isuien"])

DEER = """<h2 id="deer">Nara Park and the deer: the official rules</h2>
<p>Nara Park is open all year with no admission fee. Visit Nara describes it as about eight square kilometres taking in Todai-ji, Kofuku-ji and Kasuga Taisha and several museums. Nara Prefecture counted <strong>1,687 deer</strong> in July 2026 (411 stags, 990 does and 286 fawns). It says the deer are <strong>wild animals</strong>, designated a natural monument of Japan, and not kept animals; legend says the god of Kasuga Taisha arrived riding a white deer.</p>
<div class="ps-warn" role="note">
<strong class="h">The deer can hurt you</strong>
<p>Nara Prefecture: the deer are used to people, but because they are wild animals they sometimes attack. They can <strong>charge, butt with their antlers, bite or kick</strong>. Do not touch them carelessly, and do not let children go up to deer on their own. The Nara Deer Preservation Foundation adds: even if a deer seems friendly, do not go close or touch it, and if you do touch one, wash your hands straight away.</p>
<p>The Nara City Tourism Association: the stags can become aggressive, <strong>especially in autumn</strong>.</p>
</div>
<p>What the prefecture and the association ask of visitors:</p>
<ul>
<li><strong>Deer crackers only.</strong> Do not give the deer any other food: it makes them ill (tooth decay, poisoning) and can kill them. The crackers (shika senbei) are rice bran and wheat flour, with no sugar or salt. They are sold at stalls in the park, and from vending machines at Rokuen and the rest area in Kasuga Taisha&rsquo;s car park after the stalls close.</li>
<li><strong>Give them quickly, one by one.</strong> Teasing makes the deer angry. A deer may bow to you when you hold crackers: give it one soon. When you have none left, spread your arms to show your hands are empty. Pretending to have crackers stresses them.</li>
<li><strong>Hold on to your things.</strong> Deer may try to eat plastic bags, maps and leaflets in your hand, and can catch a bag on their antlers.</li>
<li><strong>No rubbish bins:</strong> there are none in Nara Park. Take your rubbish with you: deer eat it and fall ill.</li>
<li><strong>Do not hit, chase or tease them.</strong> Catching or hurting the deer is against the law.</li>
<li><strong>Hurt by a deer,</strong> or worried about one: the Nara Park deer advice line (Nara Prefecture), <a href="tel:+81742267755">0742-26-7755</a>.</li>
</ul>
<p><strong>Where to see them:</strong> the association names the approach to Todai-ji, Tobihino (the lawn on Kasuga Taisha&rsquo;s grounds where the deer calling is held) and Ukigumo-enchi, &ldquo;where you can encounter the most deer&rdquo;.</p>
""" + sources(["pref", "deerfound", "nct", "visitnara"])

TODAIJI = """<h2 id="todaiji">Todai-ji and the Great Buddha</h2>
<p>Todai-ji was completed around 752 on the orders of Emperor Shomu and is a World Heritage site. Its Great Buddha Hall (Daibutsu-den), the temple&rsquo;s main hall, burned in 1180 and 1567; the present hall dates from the Edo period, and the temple calls it &ldquo;the largest wooden structure in the world&rdquo;. Inside sits the Daibutsu, the Vairocana Buddha: Visit Nara gives 15 metres high and over 400 tons of bronze. On the way in you pass the Nandaimon (Great South Gate) with its Nio guardians carved by Unkei and Kaikei.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Hall</th><th>Open</th></tr></thead>
<tbody>
<tr><td><strong>Great Buddha Hall</strong></td><td>April to October 7:30 to 17:30; November to March 8:00 to 17:00</td></tr>
<tr><td><strong>Hokke-do (Sangatsu-do) and the Kaidan-in&rsquo;s Senju-do</strong></td><td>8:30 to 16:00</td></tr>
<tr><td><strong>Todai-ji Museum</strong></td><td>April to October 9:30 to 17:30 (last entry 17:00); November to March 9:30 to 17:00 (last entry 16:30)</td></tr>
</tbody></table></div>
<ul>
<li><strong>Fees</strong> are charged at the Great Buddha Hall, the Hokke-do, the Kaidan-do and the museum, with a joint ticket for the hall and the museum; the temple&rsquo;s opening hours page gives them. An audio guide in English and other languages is just past the hall&rsquo;s ticket gate.</li>
<li><strong>The hall&rsquo;s rules:</strong> no sketching and no flashlights. Photos for yourself are fine in the corridor, along the approach and inside the hall, but no group photos and no tripods.</li>
<li><strong>How long:</strong> the Nara City Tourism Association says the whole temple takes about 4 hours even at a quick pace; short of time, see the Great Buddha Hall first, then the Nigatsu-do.</li>
<li><strong>Getting there:</strong> about 20 minutes on foot east along Noborioji from Kintetsu Nara, or the Loop Bus to &ldquo;Todai-ji Daibutsuden / Kasuga Taisha-mae&rdquo; and 5 minutes on foot. There is no car park.</li>
</ul>
""" + sources(["todaiji", "visitnara", "nct"])

KASUGA = """<h2 id="kasuga">Kasuga Taisha</h2>
<p>Kasuga Taisha was founded in 768, when the gods were enshrined here, and is part of the &ldquo;Historic Monuments of Ancient Nara&rdquo; World Heritage site together with the Kasugayama Primeval Forest behind it. Visit Nara: the approach is &ldquo;an atmospheric forest path, lined with hundreds of stone lanterns&rdquo;. The shrine counts 3,000 donated lanterns; the hanging ones in the corridors are lit twice a year, on 3 February and 14 and 15 August.</p>
<ul>
<li><strong>Hours (the shrine&rsquo;s own table):</strong> the main worship area March to October 6:30 to 17:30, November to February 7:00 to 17:00. The special worship area inside the Main Sanctuary is open 9:00 to 16:00 and is closed on some days (8 to 13 March, 20 December to 7 January, the 2nd Monday of January) and some mornings. The shrine says dates and times can change for shrine events.</li>
<li><strong>Fees:</strong> the main worship area needs no fee. The special worship area, the Kasugataisha Museum (10:00 to 17:00) and the Man&rsquo;yo Botanical Garden (9:00 to 16:30, closed Tuesdays from June to March) charge one.</li>
<li><strong>Morning prayer:</strong> daily except on festival days; gather at about 8:50 by the worship hall. It lasts about 20 minutes, with no charge and no sign-up.</li>
<li><strong>Not allowed:</strong> pets, drones and smoking.</li>
<li><strong>Getting there:</strong> about 25 minutes on foot from Kintetsu Nara; a bus for &ldquo;Kasuga Taisha Honden&rdquo; from JR or Kintetsu Nara, then about 3 minutes on foot; or the Loop Bus to &ldquo;Kasugataisha Omotesando&rdquo; and about 10 minutes on foot. The shrine says the Loop Bus comes more often.</li>
</ul>
""" + sources(["kasuga", "visitnara", "nct"])

KOFUKUJI = """<h2 id="kofukuji">Kofuku-ji</h2>
<p>Kofuku-ji was the family temple of the Fujiwara clan, moved to the new capital at Nara in 710. Its Five-storied Pagoda is a symbol of Nara and, Visit Nara says, the second tallest in Japan; the Nara City Tourism Association says it is <strong>under restoration</strong>, so expect it to be hidden by repair work. We could not find an official end date. The Treasure Hall (Kokuhokan) holds the six-armed Ashura statue.</p>
<ul>
<li><strong>Hours:</strong> 9:00 to 17:00, open all year. The two official tourism pages give different last entries (16:30 and 16:45), so do not arrive at the last minute. Kofuku-ji&rsquo;s own site could not be read when we checked.</li>
<li><strong>Fees</strong> are charged for the Treasure Hall and the halls; the two tourism pages disagree on them, so check at the temple.</li>
<li><strong>Getting there:</strong> about 5 minutes on foot from Kintetsu Nara; from JR Nara, the Loop Bus to Kencho-mae (about 5 minutes).</li>
</ul>
""" + sources(["nct", "visitnara"])

NARAMACHI = """<h2 id="naramachi">Naramachi, Gango-ji and Isuien</h2>
<h3>Naramachi and Gango-ji</h3>
<p>Naramachi, the old merchant quarter next to Nara Park, keeps streets of machiya townhouses from the Edo period to after the war, some of them now cafes and shops. The red cloth dolls hanging by the doors are migawarizaru, &ldquo;scapegoat monkeys&rdquo;, a charm to take misfortune in your place. Naramachi Koshi-no-Ie (the Lattice House) is a rebuilt machiya you can walk into.</p>
<ul>
<li><strong>Gango-ji</strong>, at its heart, is a World Heritage temple that grew from Asuka-dera, Japan&rsquo;s oldest Buddhist temple; the Gokurakudo Hall keeps its original roof tiles. Open 9:00 to 17:00 (last entry 16:30), all year.</li>
<li><strong>Getting there:</strong> about 15 minutes on foot from Kintetsu Nara, about 20 from JR Nara.</li>
<li><strong>Information:</strong> the Naramachi Minami Tourist Information Center &ldquo;Shika no Fune&rdquo; and the Naramachi Information Center, for sights, cafes and local shops.</li>
</ul>
<h3>Isuien Garden</h3>
<p>Isuien is a quiet strolling garden between Todai-ji and Kofuku-ji, in two parts from the Edo and Meiji periods, that borrows the view of Nara&rsquo;s hills and Todai-ji&rsquo;s Great South Gate. It has a small museum of early East Asian art; Visit Nara says an hour is enough.</p>
<ul>
<li><strong>Open</strong> 9:30 to 16:30, enter by 16:00. <strong>Closed on Tuesdays</strong> (the next day when Tuesday is a public holiday), from the end of December to mid January, and in the last third of September.</li>
<li><strong>Good to know:</strong> not accessible by wheelchair; no food and no smoking in the garden; no car park. About 15 minutes on foot from Kintetsu Nara.</li>
</ul>
""" + sources(["nct", "isuien", "visitnara"])

WALK = """<h2 id="walk">A walking day (our example)</h2>
<p>This is <strong>our own example</strong>, put together from the official walking times above, not an official route. Check the hours for your date before you set off.</p>
<ol>
<li><strong>Kintetsu Nara Station.</strong> If you have luggage, leave it first (see <a href="#help">Help</a>).</li>
<li><strong>Kofuku-ji</strong>, about 5 minutes on foot.</li>
<li><strong>Nara Park and the deer</strong> on the way east, then <strong>Todai-ji</strong>, about 20 minutes on foot from the station: the Nandaimon gate, the Great Buddha Hall, then the Nigatsu-do if you have time.</li>
<li><strong>Isuien</strong>, between Todai-ji and Kofuku-ji, if it is not a Tuesday.</li>
<li><strong>Kasuga Taisha</strong> along the lantern path, about 25 minutes on foot from the station.</li>
<li><strong>Naramachi</strong> and Gango-ji in the late afternoon, about 15 minutes on foot from Kintetsu Nara, then back to the station.</li>
</ol>
<p>With more time, the Nara City Tourism Association&rsquo;s nature walk goes from Kasuga Taisha through the Kasugayama Primeval Forest to Mt Wakakusa and down to Todai-ji (about 20, 30 and 40 minutes between them). The climb up Mt Wakakusa takes about 30 to 40 minutes.</p>
""" + sources(["nct"])

SEASONS = """<h2 id="seasons">Seasons and events 2026/27</h2>
<h3>Deer calling (Shika-yose) this winter</h3>
<p>A natural horn calls the deer across Tobihino, the lawn on Kasuga Taisha&rsquo;s grounds; the custom started in 1892. The Nara Deer Preservation Foundation lists these free sessions, one a day, with <strong>no booking</strong>. They go ahead in rain and are called off in stormy weather, and the organisers can change or cancel the dates.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Dates</th><th>Time</th><th>Not on</th></tr></thead>
<tbody>
<tr><td><strong>1 to 14 December 2026</strong></td><td>10:00</td><td>Sunday 13 December</td></tr>
<tr><td><strong>Sundays and public holidays, 10 January to 28 February 2027</strong>: 10, 11, 17 and 31 January; 7, 11, 14, 21, 23 and 28 February</td><td>10:00</td><td>Sunday 24 January</td></tr>
</tbody></table></div>
<p>The spring and summer 2027 sessions were not announced when we checked.</p>
<h3>Through the year</h3>
<ul>
<li><strong>January, Wakakusa Yamayaki:</strong> the burning of the grass on Mt Wakakusa, a joint rite of Kasuga Taisha, Kofuku-ji and Todai-ji. The Nara City Tourism Association says it is held on the fourth Saturday of January, which in 2027 is 23 January; the 2027 programme had not been announced on 4 December 2026, so check the organisers&rsquo; announcement.</li>
<li><strong>3 February and 14 to 15 August:</strong> Kasuga Taisha lights its hanging lanterns.</li>
<li><strong>1 to 14 March, Omizutori (Shuni-e):</strong> Todai-ji&rsquo;s ceremony at the Nigatsu-do, held every year since 752; the association says spring in Nara begins with it.</li>
<li><strong>Plum and cherry blossom:</strong> in Nara Park, plum from late February to mid March; around the Ukimido area, weeping cherries from late March to early April, mountain and Yoshino cherries in early April and Nara&rsquo;s nine-layered cherries in mid April (the association&rsquo;s usual seasons).</li>
<li><strong>Autumn:</strong> leaves in Nara Park from late October to early November, the Shoso-in treasures exhibition in October and November, and the antler cutting in the Rokuen on Kasuga Taisha&rsquo;s grounds, moved from October to November in 2025 (7 and 8 November in 2026). Stags are most likely to be aggressive in autumn.</li>
<li><strong>Winter hours:</strong> from November to March the Great Buddha Hall opens 8:00 to 17:00, and from November to February Kasuga Taisha&rsquo;s main worship area 7:00 to 17:00. Isuien closes from the end of December to mid January.</li>
</ul>
""" + sources(["deerfound", "nct", "todaiji", "kasuga", "isuien"])

HELP = """<h2 id="help">Help: luggage, information, phones, manners</h2>
<ul>
<li><strong>Luggage:</strong> the <strong>Nara City Tourist Information Center</strong>, in front of JR Nara Station (East exit), keeps suitcases and bags for the day, <strong>9:00 to 18:00</strong>, for a fee by size (up to 150 cm or up to 200 cm, the three sides added together). Collect by 18:00: after that you can only collect from 9:00 the next day, with an extra day&rsquo;s charge. It does not take valuables, dangerous items, living things or liquids.</li>
<li><strong>Tourist information:</strong> the same centre by JR Nara, and in Naramachi the &ldquo;Shika no Fune&rdquo; centre and the Naramachi Information Center. Volunteer guide groups (among them the Nara SGG Club, Nara YMCA English Goodwill Guides and the Nara Student Guide) are listed by the Nara City Tourism Association.</li>
<li><strong>Phones:</strong> the Nara Park deer advice line <a href="tel:+81742267755">0742-26-7755</a>; the Nara Park Office <a href="tel:+81742220375">0742-22-0375</a>; Todai-ji <a href="tel:+81742225511">0742-22-5511</a>; Kasuga Taisha <a href="tel:+81742227788">0742-22-7788</a>.</li>
<li><strong>Emergencies:</strong> police <a href="tel:110">110</a>; fire and ambulance <a href="tel:119">119</a>. The Japan Visitor Hotline, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day in English, Chinese and Korean.</li>
<li><strong>At temples and shrines:</strong> the Nara City Tourism Association reminds visitors that they are religious places, not just sights. Check that photos are allowed and keep other people out of your pictures. Do not clap when you pray at a temple; at a shrine, bow twice, clap twice and bow once. Our <a href="/blog/japan-etiquette?src=__SRCQ__">Japanese etiquette guide</a> has more.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["nct", "pref", "todaiji", "kasuga", "jnto"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Most people do Nara from Kyoto or Osaka. Our <a href="/blog/kyoto-travel-guide?src=__SRCQ__">Kyoto travel guide</a> and <a href="/blog/osaka-travel-guide?src=__SRCQ__">Osaka travel guide</a> cover the rest of the stay, and the <a href="/blog/kyoto-station-guide?src=__SRCQ__">Kyoto Station guide</a> has the exits, platforms and the Kintetsu gate. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Kyoto and Osaka Pocket Guides: no app, works offline</h3>
<p>Your day trip starts at a big station: Kyoto, or Shin-Osaka and Osaka (Umeda). Each Pocket Guide has the exits, the platforms, lockers and help on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/kyoto-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;margin:0 8px 8px 0;">Kyoto Station Pocket Guide</a>
<a class="ps-btn2" href="/osaka-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;margin:0 8px 8px 0;">Shin-Osaka and Umeda Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 2 and 4 December 2026 against the Nara City Tourism Association, Visit Nara (Nara Prefecture), Nara Prefecture&rsquo;s Nara Park pages, the Nara Deer Preservation Foundation, Todai-ji, Kasuga Taisha, Isuien, Kintetsu Railway, the Japan Rail Pass site and JNTO. Train times are the official &ldquo;about&rdquo; times; where two official pages differ (the Kintetsu time from Kyoto, Kofuku-ji&rsquo;s last entry) we give both. Where an official page did not tell us something (the 2027 date of Wakakusa Yamayaki, the end of the repairs on Kofuku-ji&rsquo;s pagoda, the Nara National Museum, whose site we could not read) we say so instead of guessing. We give no prices: they change, and the official pages show them. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>4 Dec 2026:</strong> first version: the trains from Kyoto and Osaka, getting around, the deer rules, Todai-ji, Kasuga Taisha, Kofuku-ji, Naramachi and Isuien, a walking day, the winter 2026/27 deer calling and the year&rsquo;s events, and help.</li>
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
    + _card("Kyoto Travel Guide 2026", "A private guide and car, a tea ceremony, day trips and the main sights with their opening times.", "/blog/kyoto-travel-guide", "Destination Guide")
    + _card("Osaka Travel Guide 2026", "The sights, food, day trips and getting around Osaka.", "/blog/osaka-travel-guide", "Destination Guide")
    + _card("Kyoto Station Guide 2026", "Central or Hachijo side, the platforms, the buses, lockers and the trains to Nara.", "/blog/kyoto-station-guide", "Station Guide")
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




GYG_Q = "nara day trip"
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Tours and day trips to Nara")
           .replace("__BLURB__", "Guided day trips to Nara from Kyoto and Osaka, as listed by our partner. Check what is included, the meeting point and the pick-up before you book.")
           .replace("__MORE__", "See more Nara day trips")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w113's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Nara day trips from Kyoto", "nara day trip from kyoto"),
             ("Nara day trips from Osaka", "nara day trip from osaka")]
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
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published December 4, 2026 · Last updated December 2026 · Facts checked 4 Dec 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    WARN_CSS,
    '<p>Nara was Japan&rsquo;s capital in the 8th century, and its great temples, a shrine in the forest and about 1,700 wild deer sit together in one park, '
    'under an hour by train from Kyoto or Osaka. This guide puts the official answers for a day trip in one place: which railway and which station, '
    'the tickets, the deer rules, Todai-ji, Kasuga Taisha, Kofuku-ji, Naramachi and Isuien with their hours, a walking day, the winter deer calling '
    'and the year&rsquo;s events, and where to leave luggage, with a clear note where we could not confirm something.</p>',
    toc_html,
    QUICK,
    GETTING,
    GYG_BOX,
    GYG_PICKS_ROW,
    AROUND,
    DEER,
    TODAIJI,
    KASUGA,
    KOFUKUJI,
    NARAMACHI,
    WALK,
    SEASONS,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Staying on in Kansai?</strong> Our <a href="/blog/osaka-station-guide">Shin-Osaka and Osaka Station guide</a> has the trains and lockers, '
    'and our <a href="/blog/japan-etiquette">Japanese etiquette guide</a> covers temples, shrines and trains.\n</div>',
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
           'read on 2 and 4 December 2026. Timetables, closed days, opening hours and ticket rules change, so check them for your date.</p>\n'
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "nara-deer-pagoda", 4 Dec 2026)
    __import__("hero_scene").scene("nara-deer-pagoda"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Destination Guide • Japan · Published 4 Dec 2026 · __READ__ min read</div>',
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
for _bad in ("Fukui", "Kanazawa", "Dinosaur", "Eiheiji", "Tojinbo", "Fuji-Q", "Hakuba", "Dazaifu", "tokyo-pocket", "kanazawa-pocket"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the Nara article: %r" % _bad)
# no prices in our own words (owner's rule): no yen figures in the visible text (the partner widgets render their own)
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text)
if _yen:
    die("a price in the body copy: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the notes' gaps and disagreements (nara-sources.md, nara-sights-sources.md): said, not guessed
for _need in ("limited express ticket", "private railway sections are extra or not covered", "no direct bus",
              "We could not find an official end date", "give different last entries", "had not been announced on 4 December 2026",
              "our own example", "Nara National Museum, whose site we could not read", "There are no", "especially in autumn"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# never a 2027 Yamayaki date as fact, never fawn-season advice or an IC card claim (not verified)
if re.search(r"Yamayaki[^.]{0,80}\b(?:is|will be) (?:on|held on) 23 January", _text):
    die("Wakakusa Yamayaki 2027 given as a fixed date")
for _w in ("fawn season", "ICOCA", "Suica", "IC card", "Mahoroba"):
    if _w in _text:
        die("not verified, keep off the page: %r" % _w)
# the Pocket Guide wording (CLAUDE.md): never "app" for the guide, never "Install" or "free" for it
for _w in ("Install", "the app", "free Pocket Guide", "Pocket Guide app"):
    if re.search(r"\b%s\b" % re.escape(_w), _text):   # whole words: "the approach" to Todai-ji is fine
        die("Pocket Guide wording: %r" % _w)
# quiet tone: no exclamation marks or hype words in our visible text
_plain = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", _vis.replace(share, ""))))   # the share row's own JS says "Copied!"
if "!" in _plain:
    die("exclamation mark in the visible text: %r" % _plain[max(0, _plain.index("!") - 60):_plain.index("!") + 5])
for _w in ("must-see", "must see", "hidden gem", "stunning", "breathtaking", "amazing", "unmissable", "bucket list"):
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
for _p in ("kyoto-pocket.html", "osaka-pocket.html", "japan.html", "japan-budget.html", "blog/kyoto-station-guide.html", "blog/kyoto-travel-guide.html",
           "blog/osaka-travel-guide.html", "blog/osaka-station-guide.html", "blog/japan-etiquette.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/kyoto-travel-guide" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Kyoto travel guide card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Nara day trip: title card with a five-storied pagoda and a deer" width="680" height="340" loading="lazy">\n'
            '            <div class="blog-card-body">\n'
            '                <span class="tag">Destination Guide</span>\n'
            '                <h2>%s</h2>\n'
            '                <p>%s</p>\n'
            '                <span class="meta">December 4, 2026 &middot; %d min read</span>\n'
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
    """A dark title card in the style of the other route cards: the name, a five-storied pagoda and a deer at dusk."""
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
    c0, c1 = (15, 15, 35), (70, 58, 112)
    for y in range(H * S):
        for x in range(W * S):
            t_ = min(1.0, max(0.0, (x / (W * S)) * 0.4 + (y / (H * S)) * 0.6))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t_) for i in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    d.text((44 * S, 70 * S), "Nara", font=ImageFont.truetype(fb, 56 * S), fill=(255, 255, 255))
    d.text((44 * S, 140 * S), "day trip", font=ImageFont.truetype(fb, 30 * S), fill=(255, 255, 255))
    d.text((46 * S, 186 * S), "from Kyoto or Osaka", font=ImageFont.truetype(fb, 22 * S), fill=(220, 226, 246))
    d.text((46 * S, 228 * S), "Trains, deer rules, temples", font=ImageFont.truetype(fr, 19 * S), fill=(201, 209, 240))

    def P(pts, c):
        d.polygon([(x * S, y * S) for x, y in pts], fill=c)
    P(((330, 300), (400, 262), (470, 276), (560, 250), (640, 270), (680, 262), (680, 300)), (74, 82, 140))   # hills
    d.ellipse((600 * S, 60 * S, 626 * S, 86 * S), fill=(255, 243, 196))                       # moon
    dark = (22, 26, 54)
    y, cx = 296, 530
    for i in range(5):                                                                          # the pagoda, five roofs
        w = 66 - i * 9
        d.rectangle(((cx - w * 0.3) * S, (y - 14) * S, (cx + w * 0.3) * S, y * S), fill=dark)
        y -= 14
        P(((cx - w, y + 2), (cx - w * 0.6, y - 7), (cx + w * 0.6, y - 7), (cx + w, y + 2)), dark)
        y -= 7
    d.rectangle(((cx - 2) * S, (y - 30) * S, (cx + 2) * S, y * S), fill=dark)                  # finial
    for k in range(4):
        d.rectangle(((cx - 7) * S, (y - 26 + k * 6) * S, (cx + 7) * S, (y - 25 + k * 6) * S), fill=dark)
    d.rectangle((0, 296 * S, W * S, H * S), fill=(26, 29, 66))                                  # the lawn
    # a stag on the lawn, facing left
    d.ellipse((400 * S, 260 * S, 444 * S, 280 * S), fill=dark)                                  # body
    for x0, x1 in ((406, 404), (414, 414), (430, 431), (438, 441)):
        d.line(((x0 * S, 276 * S), (x1 * S, 298 * S)), fill=dark, width=3 * S)                  # legs
    d.line(((406 * S, 264 * S), (394 * S, 242 * S)), fill=dark, width=6 * S)                    # neck
    d.ellipse((380 * S, 236 * S, 398 * S, 246 * S), fill=dark)                                  # head
    for pts in (((392, 238), (388, 220), (380, 214)), ((388, 228), (396, 220)), ((396, 238), (402, 222), (410, 218))):
        d.line([(x * S, yy * S) for x, yy in pts], fill=dark, width=2 * S)                     # antlers
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-nara-link): one sentence each on the Kyoto travel guide, the Osaka travel guide and the Kyoto
#      Station guide, so the article is reachable from the pages that mention Nara. Checked before anything is written.
CALLOUT = ('<p class="ps-nara-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
           'font-size:0.92rem;margin:20px 0;">%s</p>')
LINK_A = '<a href="/blog/nara-day-trip?src=%s" style="color:#00C9A7;text-decoration:underline;">%s</a>'
LINKS = [
    ("kyoto-travel-guide.html", "<h3>Nara: Todai-ji and the deer</h3>\n",
     "<h3>Nara: Todai-ji and the deer</h3>\n" + CALLOUT % ("Going for the day? Our " + LINK_A % ("kyoto_nara", "Nara day trip guide")
     + " has Kintetsu or JR, the official deer rules, Todai-ji, Kasuga Taisha, Naramachi and where to leave luggage.") + "\n"),
    ("osaka-travel-guide.html", "\n<h3>Nara</h3>\n",
     "\n<h3>Nara</h3>\n" + CALLOUT % ("Going for the day? Our " + LINK_A % ("osaka_nara", "Nara day trip guide")
     + " has the trains from Namba and Osaka Station, the official deer rules, the temples and where to leave luggage.") + "\n"),
    ("kyoto-station-guide.html", "JNTO says the local train takes about 25 minutes longer.</li>",
     "JNTO says the local train takes about 25 minutes longer. <span class=\"ps-nara-link\">For the day in Nara, see our "
     + LINK_A % ("kyoto_station", "Nara day trip guide") + ".</span></li>"),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-nara-link" in _txt:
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
    changed.append(_f + " (link to the Nara article)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
