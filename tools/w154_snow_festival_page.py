#!/usr/bin/env python3
"""
w154: new page /blog/sapporo-snow-festival (5 Dec 2026, owner's go-ahead: "yes, start with the Snow Festival", the next
page after Kamikochi). The Sapporo Snow Festival 2027: the dates (4 to 11 February 2027) and the three sites (Odori,
Susukino, Tsudome), the lighting and opening hours, getting there by subway and the Tsudome shuttle, what each site has,
what you can watch before and during the festival, our own example of a day (labelled), February weather and what to wear,
walking on ice, crowds, the rules, help on the spot, and the other winter events in the same weeks. The official site posts
the 2027 details only from mid-December 2026, so anything beyond the dates, the sites, the Odori block plan and the
23 January tour is the 2026 edition and says so. An article without its own Pocket Guide: it points to the New Chitose
Airport and Sapporo Station Pocket Guides. Built from the Kamikochi generator (w153): same template, helpers, TOC tiles,
FAQ, related posts and the one Sources list. Official sources are NAMED, never linked (D59).

Run from the repo root:  python3 tools/w154_snow_festival_page.py   (right after w153 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (the hub's Hokkaido list points here), w75 (Packy, topic
"sapporo", starters "snowfes"), w76, w77, w79, w87, w92, w137, w97 and w72 (see CLAUDE.md). A card on /blog and a sitemap
entry (this script). Links in: the Sapporo Station guide's Snow Festival section (w71, marker ps-snowfes-link) and a
sentence after the New Chitose Airport guide's intro (this script, marker ps-snowfes-link, idempotent).

Facts: ONLY from docs/research/snow-festival-sources.md (read 5 Dec 2026: the festival's own Japanese site and its 2026
results, the Sapporo Tourism Association's site and 2026 guidebook, the Sapporo City Transportation Bureau, the Japan
Meteorological Agency's 1991-2020 normals, the Walk Smart site, the Otaru Snow Light Path and Asahikawa Winter Festival
sites), the subway and airport train times from sapporo-sources.md, the Otaru train from sapporo-daytrips-sources.md and
the Japan Visitor Hotline from japan-basics-sources.md. The note's "Gaps" are obeyed: no 2027 hours, shuttle, sculptures
or contest beyond what is published (said as "in 2026"), no exit numbers per block, no rule on touching or climbing
sculptures, no stroller or Odori pet rule, no 2027 phone numbers (the 2026 ones are left out), no hotel advice ("book
early" is not the festival's), the Odori site as "about 1 km" (the Japanese pages), the JMA normals only. Body copy
carries no prices except the 2026 Tsudome shuttle fare in the getting-there table (D64, with the operator, the edition and
the checked date); luggage, the snow raft, grips and the city's fine are left out or "a fee". Partner names never appear in
our own words (D47).

Partner blocks (no Klook, no Booking.com, no luggage storage, no transfer box, no car rental): a tours box with a search for
"sapporo winter" (placement gyg-sapporo-snow-festival, cmp ps-sapporo-snow-festival; the widget's results checked 5 Dec
2026: winter day tours from Sapporo; "sapporo snow festival" showed the Lake Shikotsu ice festival, so it is not used) after
the getting-there section, and a row of two targeted searches under it (placement gyg-sapporo-snow-festival-picks, cmp -1
and -2; checked: the Otaru Snow Light Path, Sapporo night tours); the eSIM tiles copied from the Japan guide (placement
airalo-sapporo-snow-festival) before "Plan the trip". SafetyWing from w64.

Hero: a drawn winter night in Odori Park, the lit TV Tower, a row of drawn snow sculptures (not any year's real ones), lit
trees and lamps, snow falling, no people (tools/hero_scene.py, kind "snowfes-odori"). The blog card image
public/images/sapporo-snow-festival-card-680.webp is drawn here with Pillow (title, a tower, a snow hall and snowflakes);
an existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/sapporo-snow-festival.html from the site template plus new body content.
  2. Makes public/images/sapporo-snow-festival-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Kamikochi card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the link (marker ps-snowfes-link) after the New Chitose Airport guide's intro.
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
SLUG = "sapporo-snow-festival"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-05"
READ_MIN = 12   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_snowfes"   # ?src= on our own links from this page

TITLE = "Sapporo Snow Festival 2027: Dates, Sites, Getting There and What to Wear | PackSmart Blog"
H1 = "Sapporo Snow Festival 2027: Dates, Sites and Tips"
DESC = ("Sapporo Snow Festival 2027, 4 to 11 February: the three sites, lighting hours, the subway and the Tsudome shuttle, "
        "what to wear and walking on ice.")
KEYWORDS = ("Sapporo Snow Festival 2027, Sapporo Snow Festival dates, Yuki Matsuri, Odori Park snow sculptures, Susukino ice "
            "sculptures, Tsudome, Sapporo in February, what to wear Sapporo winter, Hokkaido winter festival, Otaru Snow Light Path")
CARD_IMG = "sapporo-snow-festival-card-680.webp"
CARD_TEXT = ("4 to 11 February 2027: Odori, Susukino and Tsudome, the lighting hours, the subway and the shuttle, what to "
             "wear and how to walk on ice.")

if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 5 December 2026; the URLs are in
#      docs/research/snow-festival-sources.md.
CHECKED = "Checked 5 December 2026."
SRC = {
    "snowfes": "Sapporo Snow Festival official site (Japanese): the sites, the FAQ, how to walk on ice, loans, the news and the 2026 results",
    "travel": "Sapporo Tourism Association official site: the festival, Otaru Snow Light Path and White Illumination pages, the winter clothing feature and the 2026 official guidebook",
    "subway": "Sapporo City Transportation Bureau: the Odori, Susukino and Sakaemachi station maps and the journey times",
    "jr": "JR Hokkaido: the Airport Train and the Rapid Airport to Otaru",
    "jma": "Japan Meteorological Agency: climate normals for Sapporo, 1991 to 2020",
    "walk": "Walk Smart (Winter Life Promotion Council): walking on snow and ice",
    "otaru": "Otaru Snow Light Path official site",
    "asahikawa": "Asahikawa Winter Festival official site",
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
    ("When is the Sapporo Snow Festival 2027?",
     "From Thursday 4 February to Thursday 11 February 2027 (a national holiday), eight days, at all three sites: Odori Park, "
     "Tsudome and Susukino. It is the 77th festival."),
    ("Is the Sapporo Snow Festival free?",
     "Yes. All three sites are free to enter and need no ticket or booking. Some things inside cost extra, such as the snow "
     "raft at Tsudome, food and drink."),
    ("What time are the snow sculptures lit up?",
     "Odori Park is a public park, open at all times, and the sculptures are lit until 22:00. At Susukino the ice sculptures "
     "are lit until 23:00, and until 22:00 on the last day."),
    ("How do I get to the Tsudome site?",
     "Take the Toho Line to Sakaemachi, then the shuttle bus or walk about 15 minutes. In 2026 the "
     "shuttle ran from Sakaemachi from 9:40 to 14:30 and back from Tsudome until 16:20, cash only. Tsudome is open 10:00 to 16:00 "
     "and has no car park."),
    ("Can I watch the snow sculptures being made?",
     "Odori and Tsudome cannot be entered before the festival. At Susukino the ice carving starts about three days before, "
     "and you can watch it. In 2026 visitors could watch the international teams carve at Odori's 11-chome in the first days "
     "of the festival."),
    ("What should I wear to the Snow Festival?",
     "February in Sapporo averages a high of 0.4 and a low of -6.2 degrees. The festival recommends layers under a proper "
     "winter coat, a hat, ear muffs and gloves, and shoes with grooved winter soles or slip-on grips."),
    ("How many people go to the Snow Festival?",
     "In 2026, 2,539,000 visits were counted at Odori and Tsudome together, and 1,378,000 at Susukino."),
    ("When do the snow sculptures come down?",
     "The morning after the last day, for safety. In 2027 that is the morning of Friday 12 February."),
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
    # The Event is complete enough for Google's event checks (Search Console, 6 Dec 2026: "Missing field location"):
    # facts only from docs/research/snow-festival-sources.md (sites 2027 from news 948, entry free from the FAQ,
    # the Executive Committee runs it). No performer: there is none. No outbound url (D59).
    "about": [{"@type": "Event", "name": "Sapporo Snow Festival 2027", "startDate": "2027-02-04", "endDate": "2027-02-11",
               "description": "Snow and ice sculptures at three sites in Sapporo: Odori Park, Susukino and Tsudome. Entry is free at all sites.",
               "eventStatus": "https://schema.org/EventScheduled",
               "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
               "image": [SITE + "/og-default.png"],
               "location": [
                   {"@type": "Place", "name": "Odori Park (Odori site)",
                    "address": {"@type": "PostalAddress", "streetAddress": "Odori Nishi 1-chome to 11-chome, Chuo-ku",
                                "addressLocality": "Sapporo", "addressRegion": "Hokkaido", "addressCountry": "JP"}},
                   {"@type": "Place", "name": "Susukino (Susukino site)",
                    "address": {"@type": "PostalAddress", "streetAddress": "Ekimae-dori, Minami 4-jo to Minami 6-jo, Chuo-ku",
                                "addressLocality": "Sapporo", "addressRegion": "Hokkaido", "addressCountry": "JP"}},
                   {"@type": "Place", "name": "Tsudome (Tsudome site)",
                    "address": {"@type": "PostalAddress", "addressLocality": "Sapporo", "addressRegion": "Hokkaido", "addressCountry": "JP"}}],
               "organizer": {"@type": "Organization", "name": "Sapporo Snow Festival Executive Committee"},
               "isAccessibleForFree": True,
               "offers": {"@type": "Offer", "price": "0", "priceCurrency": "JPY", "availability": "https://schema.org/InStock",
                          "validFrom": "2026-12-05", "url": URL}},
              {"@type": "Place", "name": "Odori Park"}, {"@type": "Place", "name": "Susukino"}, {"@type": "Place", "name": "Sapporo"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Sapporo Snow Festival 2027", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: the Snow Festival in 2027"),
    ("dates", "Dates, sites and hours"),
    ("getting-there", "Getting there"),
    ("odori", "Odori Park"),
    ("susukino", "Susukino"),
    ("tsudome", "Tsudome"),
    ("watch", "Watching the sculptures being made"),
    ("example-day", "A day at the festival (our example)"),
    ("weather", "Weather, what to wear and walking on ice"),
    ("crowds", "Crowds"),
    ("rules", "The rules"),
    ("help", "Help on the spot"),
    ("nearby", "Other winter events the same weeks"),
    ("plan", "Plan the trip"),
    ("save-offline", "Pocket Guides for the way there"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "dates": "Dates", "getting-there": "Getting there", "odori": "Odori", "susukino": "Susukino",
    "tsudome": "Tsudome", "watch": "Sculptures", "example-day": "A day here", "weather": "What to wear", "crowds": "Crowds",
    "rules": "Rules", "help": "Help", "nearby": "Nearby", "plan": "Plan", "save-offline": "Pocket Guides",
    "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "2027 in brief"),
    ("dates", "&#128197;", "Dates and hours", "4 to 11 February"),
    ("getting-there", "&#128647;", "Getting there", "Subway, shuttle"),
    ("odori", "&#9731;&#65039;", "Odori Park", "Big sculptures"),
    ("susukino", "&#129482;", "Susukino", "Ice sculptures"),
    ("tsudome", "&#128759;", "Tsudome", "Slides, families"),
    ("example-day", "&#128339;", "A day here", "Our example"),
    ("weather", "&#129509;", "What to wear", "Walking on ice"),
    ("help", "&#8505;&#65039;", "Help", "Info, first aid"),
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
<h2>Quick answer: the Snow Festival in 2027</h2>
<ul>
<li><strong>When:</strong> Thursday 4 February to Thursday 11 February 2027, eight days, the 77th festival.</li>
<li><strong>Where:</strong> three sites in Sapporo. <strong>Odori Park</strong> for the big snow sculptures, <strong>Susukino</strong> for the ice sculptures, <strong>Tsudome</strong> for slides and snow play.</li>
<li><strong>Cost:</strong> free at all three sites, with no ticket or booking.</li>
<li><strong>Hours:</strong> Odori is a park, open at all times and lit until 22:00; Susukino is lit until 23:00; Tsudome is open 10:00 to 16:00.</li>
<li><strong>Getting there:</strong> the subway from Sapporo Station: Odori 2 minutes, Susukino 3 minutes. Tsudome is by shuttle bus from Sakaemachi.</li>
<li><strong>Bring:</strong> a proper winter coat, hat and gloves, and shoes that grip on ice.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From the festival&rsquo;s own site and the Sapporo Tourism Association, checked 5 Dec 2026. The festival posts its full 2027 details from mid-December 2026.</p>
</div>"""

DATES = """<h2 id="dates">Dates, sites and hours</h2>
<div class="ps-warn"><strong class="h">The 2027 details come out in mid-December</strong>
<p>On 5 December 2026 the festival&rsquo;s site gave the 2027 dates, the sites and the plan for Odori Park. Every site page says its other details are from 2026 and that the 2027 details will be posted from mid-December 2026. So on this page, anything marked &ldquo;in 2026&rdquo; is last year&rsquo;s and may change.</p></div>
<ul>
<li><strong>Dates:</strong> Thursday 4 February to Thursday 11 February 2027 (11 February is a national holiday), the same eight days at Odori, Tsudome and Susukino.</li>
<li><strong>Odori Park:</strong> from Nishi 1-chome to Nishi 11-chome, about 1 km. A public park, so you can walk through at any time; the sculptures are lit until 22:00.</li>
<li><strong>Susukino:</strong> on Ekimae-dori from Minami 4-jo to Minami 6-jo. The ice sculptures can be seen at any time and are lit until 23:00, and until 22:00 on the last day.</li>
<li><strong>Tsudome:</strong> Sapporo&rsquo;s indoor and outdoor sports dome in Higashi-ku, 10:00 to 16:00. Some attractions may stop taking people earlier when it is busy.</li>
<li><strong>Free:</strong> &ldquo;全会場無料です&rdquo; (every site is free), the festival says. No ticket or booking is needed.</li>
<li><strong>Right after it:</strong> the Sapporo Snow Sports Park 2027 at the Daiwa House Premist Dome, 12 to 14 February 2027, a linked event, not a festival site.</li>
</ul>
""" + sources(["snowfes", "travel"])

GETTING = """<h2 id="getting-there">Getting there</h2>
<p>The festival asks visitors to come by public transport. Odori and Susukino are in the city centre; Tsudome is in Higashi-ku, by shuttle bus from the subway.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Site</th><th>How</th><th>Time</th><th>Good to know</th></tr></thead>
<tbody>
<tr><td><strong>Odori Park</strong></td><td>Subway to Odori (Namboku, Tozai or Toho Line)</td><td>2 min from Sapporo Station on the Namboku Line</td><td>The site is right by the station. Exits 3, 4 and 9 at Odori were shown closed on the station map</td></tr>
<tr><td><strong>Susukino</strong></td><td>Namboku Line to Susukino</td><td>3 min from Sapporo Station</td><td>The site starts at Minami 4-jo, where the station exits come up</td></tr>
<tr><td><strong>Tsudome</strong></td><td>Toho Line to Sakaemachi, then the shuttle bus or a walk</td><td>11 min from Sapporo Station to Sakaemachi; walk about 15 min</td><td>In 2026 the shuttle ran from Sakaemachi 9:40 to 14:30, about every 5 to 10 minutes, and back from Tsudome 12:00 to 16:20. No car park</td></tr>
<tr><td><strong>Shuttle fare, 2026</strong></td><td>Sakaemachi to Tsudome</td><td>One way</td><td><span class="ps-fare">200 yen for adults, cash only; IC cards not accepted</span> (the festival&rsquo;s shuttle with Hokkaido Chuo Bus, 2026 festival, checked 5 December 2026; 2027 fare not announced)</td></tr>
</tbody></table></div>
<ul>
<li><strong>The shuttle stop</strong> in 2026 was outside exit 2 of Sakaemachi Station on weekdays and outside exit 1 on the weekend and the holiday. There was no discount for changing from the subway. Children of primary-school age and under rode free.</li>
<li><strong>Changing lines at Sapporo Station:</strong> the Namboku and Toho Lines both stop at Sapporo, but changing between them means going out through the gates and back in within 30 minutes. From Odori, Sakaemachi is 13 minutes on the Toho Line.</li>
<li><strong>From New Chitose Airport:</strong> the Airport Train to Sapporo takes 33 minutes at the fastest, JR Hokkaido says. The airport buses stop at Odori Park and Minami 3-jo Susukino on the way to Sapporo Station.</li>
<li><strong>Roads</strong> around all three sites have traffic restrictions during the festival; taxis can drive in to Tsudome, but there is no place to drop people off by private car.</li>
</ul>
""" + sources(["snowfes", "travel", "subway", "jr"])

ODORI = """<h2 id="odori">Odori Park</h2>
<ul>
<li><strong>The plan for 2027:</strong> five large snow sculptures at 4, 5, 7, 8 and 10-chome, medium and small sculptures at 6 and 9-chome, small sculptures at 3-chome, winter attractions at 1-chome, the Sapporo International Art Festival 2027 at 2-chome and the International Snow Sculpture Contest at 11-chome. About 80 sculptures made by local people stand at 3 and 9-chome.</li>
<li><strong>The large sculptures</strong> are more than 10 m tall, about the height of a four- or five-storey building, the festival says; they take about a month to build from snow brought in from around Sapporo.</li>
<li><strong>In 2026</strong> Odori had about 135 sculptures, projection mapping on the large sculptures at 5 and 8-chome every evening from 17:30, sculptures with slides at 7-chome, an ice rink and a free heated rest area at 3-chome, food and drink stands, and a foot bath.</li>
<li><strong>One way:</strong> in 2026 the walk through Odori was one way; follow the signs.</li>
</ul>
""" + sources(["snowfes", "travel"])

SUSU = """<h2 id="susukino">Susukino</h2>
<ul>
<li><strong>What:</strong> the ice site, &ldquo;Susukino Ice World&rdquo;, on Susukino&rsquo;s main street, Ekimae-dori, from Minami 4-jo to Minami 6-jo. In 2026 it had 60 ice sculptures, some with fish frozen inside, an ice-carving contest and live carving demonstrations.</li>
<li><strong>Car-free hours, 2026:</strong> the street was closed to traffic from 15:00 on weekdays and from 10:00 on the weekend and the holiday, until 23:00 (22:00 on the last day), so you could walk up close to the ice. After that, move back onto the pavement.</li>
<li><strong>Good to know:</strong> the site was cut to two-thirds of its size in 2026. In mild weather one sculpture fell at night with no one hurt, and the space kept between visitors and the ice was widened.</li>
</ul>
""" + sources(["snowfes"])

TSU = """<h2 id="tsudome">Tsudome</h2>
<ul>
<li><strong>What:</strong> the family site, outdoors and indoors. In 2026: tube slides (a numbered ticket on weekends and holidays), a sledding slope with sleds to borrow, a snow raft pulled by a snowmobile (for a fee), an ice slide, a snow maze, snow play areas, and indoors a giant slide about 12 m high, a kids&rsquo; park (for a fee), food stands and heated rest areas.</li>
<li><strong>Hats and gloves</strong> are needed for the attractions, the festival says.</li>
<li><strong>Hours:</strong> 10:00 to 16:00; some attractions may stop early when it is busy.</li>
<li><strong>Toilets:</strong> the arena toilets get very busy; the festival asks you to use the outdoor ones where you can.</li>
<li><strong>No car park</strong> and no drop-off place for private cars; seven parking places for disabled visitors, with the original certificate.</li>
</ul>
""" + sources(["snowfes"])

WATCH = """<h2 id="watch">Watching the sculptures being made</h2>
<ul>
<li><strong>Before the festival:</strong> Odori and Tsudome cannot be entered while the sculptures are being built. At Susukino the ice carving starts about three days before, and you can watch it.</li>
<li><strong>A building tour, 23 January 2027:</strong> a guided look at the large sculptures being built at Odori, by lottery, in Japanese only; applications ran from 25 November to 13 December 2026.</li>
<li><strong>During the festival:</strong> in 2026 the international teams carved at Odori&rsquo;s 11-chome from 3 to 6 February, and visitors could watch them from the opening day. The 2027 contest dates are not announced.</li>
<li><strong>Afterwards:</strong> the sculptures are knocked down the next morning, for safety.</li>
</ul>
""" + sources(["snowfes"])

DAY = """<h2 id="example-day">A day at the festival (our example)</h2>
<p>This is <strong>our own example</strong> for one day, put together from the official hours; the shuttle times are from <strong>2026</strong>, so check the 2027 ones.</p>
<ol>
<li><strong>Morning: Tsudome.</strong> The Toho Line from Sapporo to Sakaemachi (11 minutes), then the shuttle; the site opens at 10:00. Best with children.</li>
<li><strong>Midday: Odori Park.</strong> Back on the Toho Line to Odori (13 minutes from Sakaemachi), and walk the park, following the one-way signs.</li>
<li><strong>Evening:</strong> stay at Odori after dark for the lighting; in 2026 the projection mapping at 5 and 8-chome started at 17:30.</li>
<li><strong>Night: Susukino.</strong> One stop south on the Namboku Line; the ice is lit until 23:00.</li>
</ol>
""" + sources(["snowfes", "subway"])

WEATHER = """<h2 id="weather">Weather, what to wear and walking on ice</h2>
<ul>
<li><strong>February in Sapporo</strong> (Japan Meteorological Agency normals, 1991 to 2020): an average of -2.7&deg;C, a daily high of 0.4&deg;C and a low of -6.2&deg;C, 116 cm of snow in the month and snow on about 25 days. Late January to early February is the coldest time of the year, the festival says.</li>
<li><strong>What to wear,</strong> from the festival: layers of shirts and sweaters under a proper winter coat or parka (a thin coat is likely to be too cold), plus a hat or ear muffs and gloves. The Sapporo Tourism Association adds thermal underwear, windproof trousers, snow boots and a scarf. Indoors is well heated, so wear layers you can take off. Our <a href="/blog/winter-travel-packing-list?src=__SRCQ__">winter packing list</a> has a Sapporo preset.</li>
<li><strong>Shoes:</strong> &ldquo;冬用の裏面に溝を切ってある靴でないと滑ります&rdquo; (without winter shoes with grooved soles, you will slip). If you have none, slip-on grips are sold at the Odori official shop, convenience stores and station kiosks.</li>
<li><strong>Walking on ice:</strong> take short steps, put your whole sole down, take your time, and don&rsquo;t walk while looking at your phone. Walk on the gritted parts and take care on pedestrian crossings, at the edges of heated pavement, at subway entrances and on tiled floors indoors, where grips slip.</li>
<li><strong>The sites are very slippery,</strong> the festival warns. A hat and gloves also soften a fall.</li>
</ul>
""".replace("__SRCQ__", SRCQ) + sources(["jma", "snowfes", "travel", "walk"])

CROWDS = """<h2 id="crowds">Crowds</h2>
<ul>
<li><strong>In 2026:</strong> 1,926,000 visits were counted at Odori and 613,000 at Tsudome, 2,539,000 together; Susukino counted 1,378,000 on its own. The record was 2,737,000 in 2019.</li>
<li><strong>Busiest:</strong> in 2026 the sunny Saturday was the busiest day, and Tsudome is busiest with families on weekends and holidays.</li>
<li><strong>Live updates:</strong> the festival posts crowds and the weather at each site on its X account during the festival.</li>
</ul>
""" + sources(["snowfes"])

RULES = """<h2 id="rules">The rules</h2>
<ul>
<li><strong>No drones</strong> at the sites. At Tsudome, no drones or balloons may be brought in.</li>
<li><strong>Smoking:</strong> Odori is non-smoking except at the marked smoking areas; Tsudome is non-smoking everywhere, with no smoking area. In central Sapporo, smoking while walking and littering are fined, tourists included.</li>
<li><strong>Pets:</strong> not allowed at Tsudome, except assistance dogs.</li>
<li><strong>Follow the signs:</strong> Odori was one way in 2026.</li>
<li><strong>Things change:</strong> the festival says what it offers may change.</li>
</ul>
""" + sources(["snowfes", "travel"])

HELP = """<h2 id="help">Help on the spot</h2>
<ul>
<li><strong>Odori 6-chome:</strong> in 2026 the lost-child centre, a temporary tourist information office, the first-aid centre, the welfare volunteer house and the police post for lost property were all at 6-chome. Tsudome has an information desk indoors.</li>
<li><strong>In other languages:</strong> volunteers guide foreign visitors at Odori; in 2026 there was free Sapporo City Wi-Fi at Odori and an information point at Susukino.</li>
<li><strong>Free loans:</strong> walking sticks at the official shops in Odori, and snow wheelchairs at the 6-chome volunteer house for people who cannot walk on snow (a limited number). Wheelchairs can be booked.</li>
<li><strong>Warm up and toilets:</strong> near 1 and 2-chome, buildings such as the Sapporo TV Tower, the Chuo Bus Sapporo Terminal, the Marui Imai department store and the Aurora Town underground mall opened free rest areas and toilets in 2026, each with its own hours.</li>
<li><strong>Luggage:</strong> Sapporo City opens temporary luggage storage for the festival, for a fee; in 2026 in Odori subway station and in the tourist information centre at JR Sapporo Station. Food that must be kept cold is not accepted. Tsudome has a cloakroom.</li>
<li><strong>Emergencies:</strong> police <a href="tel:110">110</a>; fire and ambulance <a href="tel:119">119</a>. The Japan Visitor Hotline, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day in English, Chinese and Korean.</li>
</ul>
""" + sources(["snowfes", "travel"])

NEARBY = """<h2 id="nearby">Other winter events the same weeks</h2>
<ul>
<li><strong>Otaru Snow Light Path:</strong> 6 to 13 February 2027, at the Otaru canal, the old Temiya Line, Asarigawa Onsen and other places in town, the Sapporo Tourism Association says (the event&rsquo;s own site still shows 2026). The Rapid Airport runs from Sapporo to Otaru in about 35 minutes.</li>
<li><strong>Asahikawa Winter Festival:</strong> 6 to 11 February 2027, its 68th.</li>
<li><strong>Sapporo White Illumination:</strong> lights in the city centre, including Odori Park and Ekimae-dori, from 20 November 2026 to 14 March 2027 overall; each place has its own dates.</li>
<li><strong>Snow Festival Museum,</strong> at Sapporo Hitsujigaoka Observation Hill: open until 31 March 2027, then closed for renewal until about summer 2028.</li>
</ul>
""" + sources(["travel", "otaru", "asahikawa", "snowfes", "jr"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Our <a href="/blog/new-chitose-airport-guide?src=__SRCQ__">New Chitose Airport guide</a> has the train and buses into Sapporo, and our <a href="/blog/sapporo-station-guide?src=__SRCQ__">Sapporo Station guide</a> the subway, lockers, hotels by the station and day trips to Otaru and beyond. For the cold, our <a href="/blog/winter-travel-packing-list?src=__SRCQ__">winter packing list</a> builds a list for Sapporo. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

_PG = ("<a class=\"ps-btn2\" href=\"/%s-pocket?src=__SRCQ__\" onclick=\"try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}\" "
       "style=\"display:inline-block;text-decoration:none;margin:0 8px 8px 0;\">%s</a>")
SAVE_BOX = ("""<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">Pocket Guides for the way there: no app, works offline</h3>
<p>Most visitors fly into New Chitose and take the train to Sapporo Station. Each Pocket Guide has the exits, the platforms, lockers and help on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p>""" + "\n".join(_PG % (k, n) for k, n in (("new-chitose", "New Chitose Airport Pocket Guide"), ("sapporo", "Sapporo Station Pocket Guide"))) + """</p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""").replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 5 December 2026 against the Sapporo Snow Festival&rsquo;s own Japanese site and its 2026 results, the Sapporo Tourism Association and its 2026 guidebook, the Sapporo City Transportation Bureau, JR Hokkaido, the Japan Meteorological Agency, the Walk Smart site and the Otaru and Asahikawa festival sites. The festival posts its 2027 details from mid-December 2026, so what is marked &ldquo;in 2026&rdquo; is last year&rsquo;s; we will check it again then. Where official pages disagree (the length of the Odori site, the average temperature) we use the festival&rsquo;s Japanese pages and the Japan Meteorological Agency. The only price on this page is the 2026 shuttle fare. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>5 Dec 2026:</strong> first version: dates and hours, getting there, the three sites, watching the sculptures being made, an example day, weather and walking on ice, crowds, rules, help, and the other winter events.</li>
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
    + _card("Sapporo Station Guide", "The subway to Odori and Susukino, lockers, hotels by the station and day trips from Sapporo.", "/blog/sapporo-station-guide", "Station Guide")
    + _card("New Chitose Airport Guide", "The Airport Train and buses into Sapporo, and the ski buses.", "/blog/new-chitose-airport-guide", "Airport Guide")
    + _card("Winter Travel Packing List", "Build a list for the cold: answer three questions, or start from the Sapporo preset.", "/blog/winter-travel-packing-list", "Packing List")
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




GYG_Q = "sapporo winter"   # widget results checked 5 Dec 2026: winter day tours from Sapporo (Lake Toya, Noboribetsu, a snow park)
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Winter tours from Sapporo")
           .replace("__BLURB__", "Winter day trips and tours from Sapporo, as listed by our partner. Check what is included, whether entry fees are part of it, the meeting point and the dates before you book.")
           .replace("__MORE__", "See more winter tours from Sapporo")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w140's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Otaru Snow Light Path trips", "otaru snow light"),   # checked 5 Dec 2026: Otaru Snow Light Path day trips
             ("Sapporo night tours", "sapporo night tour")]           # checked 5 Dec 2026: Sapporo night view and illumination tours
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
    '<p>Every February, Sapporo fills Odori Park with snow sculptures several storeys high, lines a street in Susukino with ice, '
    'and turns a sports dome into a snow playground. It is free and right in the city centre. '
    'This guide puts the official answers in one place for 2027: the dates and hours, the subway and the shuttle, what each site has, '
    'what to wear and how to walk on ice, with last year&rsquo;s details clearly marked until the festival posts the 2027 ones.</p>',
    toc_html,
    QUICK,
    DATES,
    GETTING,
    GYG_BOX,
    GYG_PICKS_ROW,
    ODORI,
    SUSU,
    TSU,
    WATCH,
    DAY,
    WEATHER,
    CROWDS,
    RULES,
    HELP,
    NEARBY,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Warming up after the snow?</strong> Our <a href="/blog/japan-onsen-guide">onsen guide</a> has the onsen towns we cover, '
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "snowfes-odori", 5 Dec 2026)
    __import__("hero_scene").scene("snowfes-odori"),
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
for _bad in ("Kamikochi", "Alpico", "Nikko", "Kappa-bashi", "Matsumoto"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the Snow Festival article: %r" % _bad)
# no prices in our own words (owner's rule), except the 2026 Tsudome shuttle fare (D64), which sit only in one
# <span class="ps-fare"> inside the getting-there table, said with the operator and checked date
_fares = re.findall(r'<span class="ps-fare">(.*?)</span>', _vis, re.S)
if len(_fares) != 1:
    die("expected the shuttle fare in one ps-fare span in the getting-there table, found %d" % len(_fares))
if "(the festival&rsquo;s shuttle with Hokkaido Chuo Bus, 2026 festival, checked 5 December 2026; 2027 fare not announced)" not in _vis:
    die("the fares are not said with their operator and checked date (D64)")
_vis_nf = re.sub(r'<span class="ps-fare">.*?</span>', "", _vis, flags=re.S)
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_text_nf = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis_nf))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text_nf)
if _yen:
    die("a price in the body copy outside the shuttle fare: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the note's rules and limits (snow-festival-sources.md): said, not guessed
for _need in ("4 February", "11 February 2027", "our own example", "mid-December 2026", "in 2026", "free", "22:00", "23:00",
              "10:00 to 16:00", "Sakaemachi", "about 15 minutes", "Nishi 1-chome to Nishi 11-chome", "about 1 km",
              "Minami 4-jo to Minami 6-jo", "-2.7", "0.4", "-6.2", "take short steps", "No drones", "1,926,000",
              "2,539,000", "1,378,000", "23 January 2027", "the next morning", "6 to 13 February 2027", "not a festival site",
              "33 minutes", "cash only"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# not verified or prices kept off the page (snow-festival-sources.md "Prices" and "Gaps"): hotel advice, other prices,
# 2026 phone numbers, the other Odori lengths and temperatures, the English site's 12-chome, a sculpture-touching rule
for _w in ("book early", "book your hotel", "1.5 km", "1.1 km", "12-chome", "-2.3", "-3.1", "136 sculptures", "1,200",
           "1,000 yen", "300 yen", "130 yen", "1,300", "2,500", "3,000 yen", "800 yen", "011-281", "011-242", "011-787",
           "011-222", "do not touch", "don't touch", "no climbing", "strollers", "Premist Dome site", "opens at 9"):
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
for _p in ("new-chitose-pocket.html", "sapporo-pocket.html", "japan.html", "japan-budget.html",
           "blog/new-chitose-airport-guide.html", "blog/sapporo-station-guide.html", "blog/japan-onsen-guide.html",
           "blog/winter-travel-packing-list.html", "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/kamikochi-spring" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Kamikochi card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Sapporo Snow Festival 2027: title card with a snow sculpture and a lit tower at night" width="680" height="340" loading="lazy">\n'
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
    """A dark title card in the style of the other route cards: the name, a lit tower, a snow hall and snowflakes."""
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
    d.text((44 * S, 62 * S), "Sapporo", font=ImageFont.truetype(fb, 46 * S), fill=(255, 255, 255))
    d.text((44 * S, 118 * S), "Snow Festival", font=ImageFont.truetype(fb, 36 * S), fill=(255, 255, 255))
    d.text((46 * S, 178 * S), "4 to 11 February 2027", font=ImageFont.truetype(fb, 22 * S), fill=(222, 236, 250))
    d.text((46 * S, 220 * S), "Odori, Susukino, Tsudome", font=ImageFont.truetype(fr, 19 * S), fill=(204, 220, 240))

    def P(pts, c):
        d.polygon([(x * S, y * S) for x, y in pts], fill=c)
    d.rectangle((400 * S, 270 * S, 680 * S, 340 * S), fill=(233, 241, 251))                                          # snow
    org = (232, 163, 90)
    d.line(((452 * S, 270 * S), (470 * S, 120 * S), (488 * S, 270 * S)), fill=org, width=3 * S)                     # tower
    for y0, w in ((230, 13), (196, 10), (160, 7)):
        d.line((((470 - w) * S, y0 * S), ((470 + w) * S, y0 * S)), fill=org, width=2 * S)
    d.rectangle((460 * S, 140 * S, 480 * S, 152 * S), outline=org, width=2 * S, fill=(46, 61, 110))
    d.line(((470 * S, 120 * S), (470 * S, 100 * S)), fill=org, width=2 * S)
    snow, edge = (246, 250, 255), (169, 196, 230)
    P([(520, 200), (590, 168), (660, 200)], snow)                                                                    # hall
    d.rectangle((522 * S, 198 * S, 658 * S, 204 * S), fill=snow, outline=edge)
    for x in range(530, 652, 20):
        d.rectangle((x * S, 204 * S, (x + 9) * S, 256 * S), fill=snow, outline=edge)
    d.rectangle((514 * S, 256 * S, 666 * S, 270 * S), fill=(223, 234, 250))
    for i in range(60):                                                                                               # flakes
        x, y = 380 + (i * 47) % 300, (i * 29) % 330
        r = 1 + i % 3
        d.ellipse(((x - r) * S, (y - r) * S, (x + r) * S, (y + r) * S), fill=(255, 255, 255, 170))
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-snowfes-link): a sentence after the New Chitose Airport guide's intro. The Sapporo Station
#      guide's Snow Festival section carries its own link from w71. Checked before anything is written.
CALLOUT = ('<p class="ps-snowfes-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
           'font-size:0.92rem;margin:20px 0;">%s</p>')
LINK_A = '<a href="/blog/sapporo-snow-festival?src=%s" style="color:#00C9A7;text-decoration:underline;">%s</a>'
_CTS = 'You can print the one-page card below and carry it with you.</p>'
LINKS = [
    ("new-chitose-airport-guide.html", _CTS,
     _CTS + "\n" + CALLOUT % ("Coming for the Sapporo Snow Festival, 4 to 11 February 2027? Our "
     + LINK_A % ("cts_snowfes", "Snow Festival guide") + " has the three sites, the lighting hours, the subway and the shuttle, and what to wear.")),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-snowfes-link" in _txt:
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
    changed.append(_f + " (link to the Snow Festival article)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
