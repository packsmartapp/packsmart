#!/usr/bin/env python3
"""
w144: new page /blog/jigokudani-snow-monkey-park (5 Dec 2026, owner's go-ahead after the Keyword Planner data: "jigokudani
monkey park" is the top Japan search we did not cover). Jigokudani Yaen-koen, the Snow Monkey Park, as a day trip from
Nagano or Tokyo: this winter's changes in a warning box (from 5 Dec 2026 the Nagano express bus Ex24 runs every 20 to 30
minutes but needs the bus-and-admission set ticket; the Shiga Kogen express no longer stops there; the Shibu Onsen side
road and car park are closed 1 Dec to 31 Mar; the new Ticket Center in Kanbayashi Onsen since 1 Dec; online tickets get
priority entry December to April); when the monkeys bathe (December to March) and the park's own forecast; the two ways
from Nagano in a table with the two Snow Monkey passes' official prices under D64 (Nagaden Bus and Nagano Electric
Railway, checked 5 Dec 2026); the Ex24 times; the local bus from Yudanaka; the 30-minute unpaved walk and what to wear;
the park's rules; our own example day from Tokyo with Zenko-ji (labelled); Zenko-ji (bus, free precincts, the inner
sanctuary ticket, the hours, the morning service and the rosary blessing, the volunteer guides); Shibu Onsen's nine
public baths (guests only) and the Oyu for day visitors; weather; help. An article without its own Pocket Guide: it
points to the Tokyo Station and Kanazawa Station guides and their Pocket Guides. Built from the Hakone day trip generator
(w140): same template, helpers, TOC tiles, FAQ, related posts and the one Sources list. Official sources are NAMED in
plain text, never linked (D59).

Run from the repo root:  python3 tools/w144_jigokudani_page.py   (right after w141 in CLAUDE.md's order)
Then: w48 and w49, w64, w88, w89, w65, w66, w69, w74, w73 (the hub card after the Hakuba card), w75 (Packy, topic
"nagano", starters "jigokudani"), w76, w77, w79, w87, w92, w137, w97 and w72 (see CLAUDE.md). A card on /blog and a
sitemap entry (this script). Links in, written here (marker ps-monkey-link, idempotent): a sentence before "Plan the
trip" in the Hakuba (w112) and Alpine Route (w131) articles, and one before "Sources" in the Kanazawa Station guide (w109).

Facts: ONLY from docs/research/jigokudani-sources.md (read 5 Dec 2026: the park's English pages and notices; Nagaden
Bus's express bus page, winter notice, Ex24 English timetable, local bus timetable and Snow Monkey Pass for Bus page;
Nagano Electric Railway's ticket page and fare table; Zenkoji Temple's English and Japanese pages; the Shibu Onsen
Ryokan Association's English and Japanese pages and notices), the Tokyo to Nagano Shinkansen from hakuba-sources.md, plus
110, 119 and the Japan Visitor Hotline from japan-basics-sources.md. The note's "Not verified" section is obeyed: no
Nagaden limited express fee or train times, no tattoo rule, no taxi fares, no Zenko-ji morning service time. Body copy
carries no prices except the two Snow Monkey passes' official prices (D64: fare products, said with their operator and
checked date, in the getting-there table only); the admission fee, the Oyu and Zenko-ji tickets are "a fee". Partner
names never appear in our own words (D47).

Partner blocks (no Klook, no Booking.com, no luggage storage, no transfer box, no car rental: a train, bus and walk day
trip in snow): a tours box with a search for "snow monkey" (placement gyg-jigokudani-snow-monkey-park, cmp
ps-jigokudani-snow-monkey-park) after the getting-there section, and a row of two targeted searches under it (placement
gyg-jigokudani-snow-monkey-park-picks, cmp -1 and -2); the eSIM tiles copied from the Japan guide (placement
airalo-jigokudani-snow-monkey-park) before "Plan the trip". SafetyWing from w64.

Hero: a drawn scene of snow monkeys in a steaming rock pool in a snowy valley at dusk, no people (tools/hero_scene.py,
kind "snow-monkeys"). The blog card image public/images/jigokudani-snow-monkey-park-card-680.webp is drawn here with
Pillow (title, a pool with steam and a monkey); an existing copy is kept. og:image stays og-default.png.

What it does (idempotent):
  1. Builds public/blog/jigokudani-snow-monkey-park.html from the site template plus new body content.
  2. Makes public/images/jigokudani-snow-monkey-park-card-680.webp (680x340 title card) for the /blog card.
  3. Adds a card to public/blog.html, after the Hakuba card.
  4. Adds the page to public/sitemap.xml.
  5. Adds the link sentences (marker ps-monkey-link) to the Hakuba, Alpine Route and Kanazawa Station pages.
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
SLUG = "jigokudani-snow-monkey-park"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-05"
READ_MIN = 12   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_monkey"   # ?src= on our own links from this page

TITLE = "Jigokudani Snow Monkey Park 2026/27: From Nagano and Tokyo, This Winter's New Bus Ticket and the Walk | PackSmart Blog"
H1 = "Jigokudani Snow Monkey Park 2026/27"
DESC = ("The Snow Monkey Park from Nagano or Tokyo: this winter's new bus ticket, the train and local bus, the snowy walk, "
        "the rules, Zenko-ji and Shibu Onsen.")
KEYWORDS = ("Jigokudani, Jigokudani Monkey Park, Snow Monkey Park, snow monkeys, Nagano snow monkeys, Snow Monkey Pass, "
            "Yudanaka, Shibu Onsen, Kanbayashi Onsen, Zenko-ji, Zenkoji, Nagano day trip")
CARD_IMG = "jigokudani-snow-monkey-park-card-680.webp"
CARD_TEXT = ("The bathing monkeys from Nagano or Tokyo: this winter&rsquo;s new bus ticket, the train and local bus, the snowy walk, "
             "the rules, Zenko-ji and Shibu Onsen.")
if len(DESC) > 160:
    print("ABORT: description is %d characters (160 max)" % len(DESC))
    sys.exit(1)

# ---- official sources, NAMED only (D59: no outbound links except partners). Read 5 December 2026; the URLs are in
#      docs/research/jigokudani-sources.md.
CHECKED = "Checked 5 December 2026."
SRC = {
    "park": "Jigokudani Yaen-koen (the Snow Monkey Park's operator): visitor guide, first-time visitor's guide, rules, access, Ticket Center and notices (English site)",
    "bus": "Nagaden Bus: express buses, the 2026/27 winter timetable notice, the Ex24 Nagano to Snow Monkey Park timetable (English), the Yudanaka local bus timetable and the Snow Monkey Pass for Bus (Japanese)",
    "rail": "Nagano Electric Railway (Nagaden): tickets and the Snow Monkey Pass (Japanese and English), and the fare table",
    "zenkoji": "Zenkoji Temple: visitor guide, access and guided tours (English) and admission tickets (Japanese)",
    "shibu": "Shibu Onsen Ryokan Association: the nine public baths, how to use them, day bathing at the Oyu, access and winter road notices",
    "jre": "JR East: Hokuriku Shinkansen timetable from Tokyo (December 2026)",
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
    ("When can you see the snow monkeys bathing?",
     "The park says the monkeys use its hot spring baths from December to March, when the weather is coldest, and that on a very cold and snowy "
     "day many of them bathe, some for a couple of hours. They do not bathe at all hours, and they are wild: on some days they do not come to the "
     "park at all, especially in the autumn. The park posts a weekly forecast, a live camera and daily updates on its social media."),
    ("How do I get from Tokyo to the Snow Monkey Park?",
     "Take the Hokuriku Shinkansen to Nagano (the park gives 79 minutes on the fastest train). From Nagano Station's East Exit, the Nagaden express "
     "bus to the Snow Monkey Park stop takes about 50 minutes; or take the Nagano Electric Railway's limited express to Yudanaka (about 40 minutes) and "
     "the local bus to the same stop (about 10 minutes). From the stop it is a 30 to 35 minute walk on an unpaved path to the park."),
    ("Do I need to book a ticket this winter?",
     "For the express bus from Nagano, yes in practice: from 5 December 2026 you can only ride it with the Snow Monkey Pass for Bus, which includes "
     "the park's admission. Nagaden Bus sells it online until the day before; same-day tickets at the information office by the East Exit may not be "
     "sold once the limit is reached. For the park itself, the park says online tickets get priority entry from December to April."),
    ("Can I do the Snow Monkey Park as a day trip from Tokyo?",
     "Yes, if you start early. The express buses leave Nagano from 8:00 to 13:30 and come back from the park stop until 17:00, and the park closes at "
     "16:00 in winter; the park asks you to arrive at least 30 minutes before closing. Allow about an hour each way for the bus and walk on top of the "
     "Shinkansen."),
    ("What should I wear for the walk?",
     "The park recommends snow boots or rubber boots in winter and says to buy simple crampons in advance. The path is about 30 minutes, unpaved, with "
     "steps. In winter it is below freezing at the park (850 metres up): the park says temperatures drop to minus 10 and snow falls over a metre deep."),
    ("Can I bathe with the monkeys?",
     "No. The park says bathing with the monkeys is strictly prohibited: the bath is the monkeys' own, and the park is for watching them, not a hot "
     "spring for people. For a bath yourself, Shibu Onsen's Oyu is open to day visitors, and its other eight public baths to guests staying in the town."),
    ("Can I bring a stroller or a wheelchair?",
     "No. The park says no wheelchairs and carts are accessible on either path, because of unpaved ground, uneven surfaces and steps. Hold small "
     "children's hands, and leave pets at home: no animals are allowed, including guide dogs, because dogs are the monkeys' natural enemy."),
    ("Can I fit Zenko-ji into the same day?",
     "Yes. Zenko-ji is a short local bus ride from Nagano Station (about 15 minutes to Zenkoji-Daimon, then 5 minutes on foot). Its grounds are open "
     "all day; the inner sanctuary and the O-kaidan passage under the main hall close at 16:00 from December to February, so go in the morning or "
     "come back from the park by early afternoon."),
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
    "about": [{"@type": "Place", "name": "Jigokudani Yaen-koen (Snow Monkey Park)"}, {"@type": "Place", "name": "Zenko-ji"},
              {"@type": "Place", "name": "Shibu Onsen"}, {"@type": "Place", "name": "Yudanaka"}, {"@type": "Place", "name": "Nagano Station"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Jigokudani Snow Monkey Park", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: the snow monkeys in a day"),
    ("this-winter", "New this winter"),
    ("when", "When the monkeys bathe"),
    ("getting-there", "Getting there from Nagano and Tokyo"),
    ("walk", "The walk to the park"),
    ("rules", "At the park: the rules"),
    ("example-day", "A day from Tokyo (our example)"),
    ("zenkoji", "Zenko-ji in Nagano"),
    ("shibu", "Shibu Onsen and staying the night"),
    ("weather", "Weather and what to wear"),
    ("help", "Help: phones and emergencies"),
    ("plan", "Plan the trip"),
    ("save-offline", "The Tokyo and Kanazawa Pocket Guides"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "this-winter": "New this winter", "when": "When", "getting-there": "Getting there", "walk": "The walk",
    "rules": "Rules", "example-day": "A day from Tokyo", "zenkoji": "Zenko-ji", "shibu": "Shibu Onsen", "weather": "Weather",
    "help": "Help", "plan": "Plan", "save-offline": "Pocket Guides", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "The day in brief"),
    ("this-winter", "&#127915;", "New this winter", "The bus ticket"),
    ("when", "&#128018;", "When they bathe", "December to March"),
    ("getting-there", "&#128652;", "Getting there", "Bus or train"),
    ("walk", "&#129406;", "The walk", "30 minutes, snow"),
    ("rules", "&#128247;", "Rules", "Photos, no feeding"),
    ("zenkoji", "&#9961;&#65039;", "Zenko-ji", "In Nagano"),
    ("shibu", "&#9832;&#65039;", "Shibu Onsen", "The nine baths"),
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
<h2>Quick answer: the snow monkeys in a day</h2>
<ul>
<li><strong>Where:</strong> Jigokudani Yaen-koen, the Snow Monkey Park, 850 metres up a valley in northern Nagano. Wild Japanese macaques come down to the park, and in the cold months some of them sit in its hot spring pool.</li>
<li><strong>When:</strong> the monkeys use the baths from <strong>December to March</strong>. Winter hours 9:00 to 16:00. They are wild, so check the park&rsquo;s forecast and live camera on the day.</li>
<li><strong>From Nagano:</strong> the <strong>express bus</strong> from the East Exit (about 50 minutes, every 20 to 30 minutes in the morning) or the <strong>train to Yudanaka</strong> and the local bus. Then a <strong>30-minute walk</strong> on an unpaved path.</li>
<li><strong>New this winter:</strong> from 5 December 2026 the express bus takes only the <strong>Snow Monkey Pass for Bus</strong>, a bus-and-admission ticket: buy it online before the day.</li>
<li><strong>Wear snow boots,</strong> and bring simple crampons. No strollers or wheelchairs on the path.</li>
<li><strong>No feeding, no touching, no staring;</strong> photos are fine, selfie sticks and drones are not.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From Jigokudani Yaen-koen, Nagaden Bus and Nagano Electric Railway, checked 5 Dec 2026.</p>
</div>"""

WINTER = """<h2 id="this-winter">New this winter</h2>
<div class="ps-warn" role="note">
<strong class="h">The express bus from Nagano now needs a set ticket</strong>
<p><strong>From 5 December 2026,</strong> Nagaden Bus runs a direct express bus, route <strong>Ex24</strong>, from Nagano Station&rsquo;s East Exit to the Snow Monkey Park stop every 20 to 30 minutes. You can ride it only with the <strong>Snow Monkey Pass for Bus</strong>, which includes one admission to the park. No fares are taken on board.</p>
<p>Buy it <strong>online, up to the day before</strong>. On the day, the ticket machine at the bus information office by the East Exit sells it only until the day&rsquo;s limit is reached; at New Year and on other busy days there may be none.</p>
<p>The <strong>Shiga Kogen express bus (Ex23) no longer stops</strong> at the Snow Monkey Park this winter.</p>
</div>
<ul>
<li><strong>A new Ticket Center</strong> opened on 1 December 2026 in Kanbayashi Onsen, near the park&rsquo;s car park, with ticket machines, a gift shop, coin lockers and news of whether the monkeys are at the park. No ticket yet? The park asks you to buy one there before you walk up.</li>
<li><strong>Online tickets first:</strong> from December to April, the park gives priority entry to people who bought their tickets online.</li>
<li><strong>The Shibu Onsen side is closed</strong> to cars from 1 December 2026 to 31 March 2027 (the forest road and its car park). Drivers use the Kanbayashi Onsen car park.</li>
<li><strong>New prices</strong> from 1 December 2026: the park&rsquo;s visitor guide gives the admission fee, with a lower price for web tickets.</li>
</ul>
""" + sources(["bus", "park", "shibu"])

WHEN = """<h2 id="when">When the monkeys bathe</h2>
<ul>
<li><strong>December to March:</strong> the park says the monkeys use the hot spring baths in the coldest months. On a very cold, snowy day many of them bathe, some for a couple of hours. They bathe to keep warm, not all day, and some monkeys do not like it.</li>
<li><strong>Spring</strong> brings babies; in the <strong>autumn</strong> there is plenty of food in the mountains, so the monkeys may not come to the park every day.</li>
<li><strong>Not a zoo:</strong> the monkeys are wild and come down because staff feed them at set times. On some days they do not come at all. Neither of the Snow Monkey passes is refunded if the monkeys are away.</li>
<li><strong>The park&rsquo;s forecast:</strong> its weekly forecast for late November predicted the monkeys coming down between 9:00 and 10:00 and going back up between 14:30 and 15:30, and suggested visiting between 10:30 and 15:30. The park also has a live camera, a crowd calendar and daily updates on Facebook and X.</li>
<li><strong>Hours:</strong> November to March 9:00 to 16:00; April to October 8:30 to 17:00. Open every day, but the park may shorten its hours or close without notice for weather, the monkeys&rsquo; behaviour or a disaster. It asks you to be at the park at least 30 minutes before closing.</li>
</ul>
""" + sources(["park", "bus", "rail"])

GETTING = """<h2 id="getting-there">Getting there from Nagano and Tokyo</h2>
<p><strong>From Tokyo</strong>, take the Hokuriku Shinkansen to <strong>Nagano</strong>: the park gives 79 minutes on the fastest train, and JR East&rsquo;s first Kagayaki of the day leaves Tokyo at 6:16 and reaches Nagano at 7:36. From Nagano there are two ways to the <strong>Snow Monkey Park bus stop</strong>. Both include the park&rsquo;s admission (Nagaden Bus and Nagano Electric Railway, checked 5 December 2026).</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Way</th><th>From</th><th>About</th><th>Ticket</th><th>Good to know</th></tr></thead>
<tbody>
<tr><td><strong>Express bus Ex24</strong>, direct</td><td>Nagano Station East Exit, stop 24</td><td>50 minutes to the Snow Monkey Park stop</td><td>Snow Monkey Pass for Bus: <span class="ps-fare">6,800 yen round trip, or 3,800 yen one way</span> (adult), with the park&rsquo;s admission</td><td>The only ticket for this bus from 5 Dec 2026; online until the day before; board in queue order, and if it is full, take the next one</td></tr>
<tr><td><strong>Nagano Electric Railway</strong> limited express to Yudanaka, then the <strong>local bus</strong></td><td>Nagano Station (Nagano Electric Railway)</td><td>About 40 minutes by train, then 10 minutes by bus</td><td>Snow Monkey Pass (train): <span class="ps-fare">5,100 yen</span> (adult), with the park&rsquo;s admission</td><td>All-day train travel on the line, unreserved limited express seats, one bus round trip; sold only at the line&rsquo;s ticket machines, from 5 Dec 2026 to about mid-March 2027</td></tr>
</tbody></table></div>
<ul>
<li><strong>Express bus times</strong> (every day, 5 December 2026 to 5 April 2027): from Nagano at 8:00, 8:20, 8:40, 9:00, 9:20, 9:40, 10:00, 10:20, 10:40, 11:00, then every 30 minutes to 13:30. Back from the Snow Monkey Park stop from 11:00 to 17:00, every 20 to 30 minutes, about 55 minutes to Nagano. Roads can delay it; Nagaden asks you to allow at least 20 minutes to catch a Shinkansen.</li>
<li><strong>Round trip or one way:</strong> the one-way set covers the bus there only. Coming back another way, the bus ticket is also sold at the Snow Monkey Park stop. Children (elementary school) pay half.</li>
<li><strong>The local bus from Yudanaka</strong> runs about 19 times a day in winter, from 7:10 to 18:43 (some weekdays only), and takes 10 minutes; buses back run from about 6:50 to 19:00. It also stops in Shibu Onsen.</li>
<li><strong>Where to buy the train pass:</strong> at the ticket machines of Nagano Electric Railway&rsquo;s stations, Nagano and Yudanaka included; not at the counters. It is valid on the day you buy it. If the park closes for the day, it is not sold.</li>
<li><strong>Two different passes:</strong> the bus pass and the train pass cannot be swapped. Neither is refunded if the monkeys are not there.</li>
<li><strong>The Japan Rail Pass</strong> is for JR: the Shinkansen to Nagano is JR East, but the Nagano Electric Railway and Nagaden buses are separate companies with their own tickets.</li>
<li><strong>By car:</strong> Shinshu Nakano interchange, then Route 292 for 16 km to Kanbayashi Onsen and the park&rsquo;s free car park; the walk is the same.</li>
</ul>
""" + sources(["bus", "rail", "park", "jre"])

WALK = """<h2 id="walk">The walk to the park</h2>
<ul>
<li><strong>About 30 minutes</strong> on an unpaved path from the car park or the bus stop (the park&rsquo;s access page says 35 minutes from the bus stop). In winter it is packed snow and ice.</li>
<li><strong>Footwear:</strong> the park recommends snow boots or rubber boots in winter and hiking shoes in the warmer months, and says to buy simple crampons in advance for a safer walk.</li>
<li><strong>No strollers or wheelchairs:</strong> the park says neither path is accessible, with unpaved ground, uneven surfaces and steps. Hold small children&rsquo;s hands.</li>
<li><strong>The Ticket Center</strong> by the car park in Kanbayashi Onsen has toilets and coin lockers (cash only). Its ticket machines take cash and cards; at the park itself, cards and electronic money are taken, but not QR code payments.</li>
<li><strong>Allow time to get back:</strong> the path back is the same 30 minutes, and the last express bus leaves the stop at 17:00.</li>
</ul>
""" + sources(["park", "bus"])

RULES = """<h2 id="rules">At the park: the rules</h2>
<p>There are <strong>no fences</strong> between you and the monkeys, so the park&rsquo;s rules matter. Visitors who break them are asked to leave.</p>
<ul>
<li><strong>No feeding.</strong> Do not show or give them food; the park sells no animal food.</li>
<li><strong>Do not touch or shout,</strong> and keep your distance, even from curious babies: step away if one comes close. A frightened monkey can bite.</li>
<li><strong>Do not stare</strong> into a monkey&rsquo;s eyes: staring with an open mouth means a threat.</li>
<li><strong>No pets,</strong> including guide and hearing dogs: dogs are the monkeys&rsquo; natural enemy.</li>
<li><strong>Photos and video are fine,</strong> flash included. Not allowed: selfie sticks, drones, putting your camera into the bath, or holding it too close to a monkey.</li>
<li><strong>The bath is the monkeys&rsquo;.</strong> It is not a hot spring for people, and bathing with the monkeys is strictly prohibited.</li>
<li><strong>Before you leave,</strong> the park has an information display and a gift shop.</li>
</ul>
""" + sources(["park"])

DAY = """<h2 id="example-day">A day from Tokyo (our example)</h2>
<p>This is <strong>our own example</strong>, put together from the official times above, not an official plan. It adds Zenko-ji in the afternoon.</p>
<ol>
<li><strong>6:16</strong> Kagayaki from Tokyo, <strong>7:36</strong> at Nagano (JR East&rsquo;s December timetable).</li>
<li><strong>8:00</strong> express bus from the East Exit, <strong>8:50</strong> at the Snow Monkey Park stop. Walk up: about 30 minutes.</li>
<li><strong>Morning at the park,</strong> while the monkeys are down from the mountain.</li>
<li><strong>13:00</strong> express bus back, <strong>13:55</strong> at Nagano.</li>
<li><strong>Zenko-ji:</strong> the local bus to Zenkoji-Daimon, about 15 minutes, then 5 minutes on foot. The inner sanctuary closes at 16:00 from December to February.</li>
<li><strong>Evening:</strong> the Shinkansen back to Tokyo, or on to Kanazawa.</li>
</ol>
<p>Later starts work too: the last bus up leaves Nagano at 13:30, and the park closes at 16:00. With a night in Shibu Onsen or Yudanaka, take the train to Yudanaka instead and the local bus in the morning.</p>
""" + sources(["jre", "bus", "zenkoji"])

ZENKOJI = """<h2 id="zenkoji">Zenko-ji in Nagano</h2>
<ul>
<li><strong>Getting there:</strong> from bus stop 1 in front of Nagano Station&rsquo;s Zenkoji Exit, any bus to Zenkoji-Daimon (about 15 minutes), then about 5 minutes on foot to the main hall.</li>
<li><strong>Free:</strong> the temple grounds, open all day, and the outer hall of the main hall (the part with the wooden floor).</li>
<li><strong>With a ticket:</strong> the inner sanctuary (the tatami part), the <strong>O-kaidan</strong> passage under the main hall, and the history museum. Ticket machines are on the right as you enter the main hall; the temple&rsquo;s visitor guide gives the fee.</li>
<li><strong>Hours of the main hall:</strong> from an hour before the morning service until 16:00 from December to February, 16:15 in March and November, and 16:30 from April to October. On 28 December it closes after the morning service, and on 31 December at 13:00. The sutra hall is closed for an inspection of the old building.</li>
<li><strong>The morning service</strong> (O-asaji) is held every day; its time moves a minute a day with the sunrise, so check the temple&rsquo;s chart. When the abbot or abbess comes to and from it, they give the rosary blessing (O-juzu chodai) to people waiting on the path in front of the main hall: anyone can join, with no booking or charge.</li>
<li><strong>Volunteer guides</strong> (Bonsho no Kai) show visitors round in English, German, French and Chinese, for half an hour to 2 hours.</li>
</ul>
""" + sources(["zenkoji"])

SHIBU = """<h2 id="shibu">Shibu Onsen and staying the night</h2>
<p>Shibu Onsen, about 2.5 km down the valley from the park, is an old hot-spring town of inns along narrow stone-paved streets. In winter its road up to the park is closed, so go by the local bus from the Shibu Onsen stops.</p>
<ul>
<li><strong>Nine public baths</strong> (soto-yu) that the townspeople use every day, each fed by its own hot spring water. They are <strong>for guests staying in Shibu Onsen only</strong>: your inn lends you the key, and bathing is included, from 6:00 to 22:00.</li>
<li><strong>Not staying?</strong> Day visitors can use only the ninth bath, the <strong>Oyu</strong>, 10:00 to 17:00, for a fee: buy a ticket at the Shibu Onsen tourist information office or an inn near the Oyu, then one of the inns or shops nearby unlocks it. It has a steam bath and a footbath on the roof.</li>
<li><strong>Simple baths:</strong> no showers, soap or shampoo, and no lockers for valuables; bring a towel. Wash before you get in, sitting down. Shoes off at the door.</li>
<li><strong>The water is very hot</strong>, straight from the source: add cold water if you need to, and turn the tap off afterwards.</li>
<li><strong>The nine-bath walk:</strong> guests go round in a yukata and wooden sandals and stamp a prayer towel at each bath; the inns sell the towels.</li>
</ul>
""" + sources(["shibu"])

WEATHER = """<h2 id="weather">Weather and what to wear</h2>
<ul>
<li><strong>Cold and deep snow:</strong> the park is 850 metres up and covered in snow for about a third of the year; in winter the temperature drops to minus 10 and the snow lies over a metre deep.</li>
<li><strong>Wear</strong> a warm coat, hat and gloves, and snow boots or rubber boots with simple crampons. In the warmer months, sneakers or hiking shoes.</li>
<li><strong>Roads close in winter:</strong> Route 292 over the Shiga-Kusatsu pass is closed from 11 November 2026 to 21 April 2027, so there is no bus to Kusatsu that way until it reopens.</li>
<li><strong>Wild animals:</strong> the park warns of poisonous snakes, bees and thorny plants, and asks you not to take plants or insects.</li>
</ul>
""" + sources(["park", "shibu", "bus"])

HELP = """<h2 id="help">Help: phones and emergencies</h2>
<ul>
<li><strong>Trains and buses:</strong> Nagano Electric Railway and Nagaden Bus, <a href="tel:+81262963208">026-296-3208</a> (the number on the park&rsquo;s access page).</li>
<li><strong>Taxis:</strong> Nagaden Taxi in Yudanaka, <a href="tel:+81269333161">0269-33-3161</a>.</li>
<li><strong>Is the park open, are the monkeys there?</strong> The park&rsquo;s website, its live camera and its Facebook and X posts, or ask at the Ticket Center.</li>
<li><strong>Emergencies:</strong> police <a href="tel:110">110</a>; fire and ambulance <a href="tel:119">119</a>. The Japan Visitor Hotline, <a href="tel:+815038162787">050-3816-2787</a>, answers 24 hours a day in English, Chinese and Korean.</li>
</ul>
""" + sources(["park", "jnto"])

PLAN = """<h2 id="plan">Plan the trip</h2>
<p>Coming from Tokyo, our <a href="/blog/tokyo-station-guide?src=__SRCQ__">Tokyo Station guide</a> has the Shinkansen gates; from the other side of the Alps, our <a href="/blog/kanazawa-station-guide?src=__SRCQ__">Kanazawa Station guide</a>. Skiing too? Our <a href="/blog/hakuba?src=__SRCQ__">Hakuba winter guide</a> starts at Nagano Station as well, and in spring the <a href="/blog/tateyama-kurobe-alpine-route?src=__SRCQ__">Tateyama Kurobe Alpine Route</a> ends near it. To see the whole trip&rsquo;s cost, our <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> itemises it from official prices where they exist, with your own hotel, food and flight figures. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Tokyo and Kanazawa Pocket Guides: no app, works offline</h3>
<p>Your trip to Nagano starts on the Hokuriku Shinkansen, from Tokyo or from Kanazawa. Each Pocket Guide has the exits, the platforms, lockers and help on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/tokyo-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;margin:0 8px 8px 0;">Tokyo Station Pocket Guide</a>
<a class="ps-btn2" href="/kanazawa-pocket?src=__SRCQ__" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;margin:0 8px 8px 0;">Kanazawa Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 5 December 2026 against Jigokudani Yaen-koen (the park&rsquo;s operator), Nagaden Bus, Nagano Electric Railway, Zenkoji Temple, the Shibu Onsen Ryokan Association, JR East and JNTO. Where two official pages differ (the park&rsquo;s access page still names the Shiga Kogen bus, which Nagaden Bus says no longer stops there this winter), we follow the operator. Where an official page did not tell us something (the train&rsquo;s timetable and limited express fee, a tattoo rule at the baths) we say so or leave it out instead of guessing. The only prices are the two Snow Monkey passes, with the date we checked them; admission and temple fees change, and the official pages show them. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>5 Dec 2026:</strong> first version: this winter&rsquo;s bus ticket, when the monkeys bathe, getting there from Nagano and Tokyo, the walk, the rules, an example day, Zenko-ji, Shibu Onsen, weather and help.</li>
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
    + _card("Hakuba in Winter 2026/27", "The Shinkansen to Nagano and the bus to Hakuba, lift passes, the shuttle buses and snow safety.", "/blog/hakuba", "Destination Guide")
    + _card("Kanazawa Station Guide 2026", "The East and West Exits, lockers, the Loop Bus, Kenrokuen and day trips from Kanazawa.", "/blog/kanazawa-station-guide", "Station Guide")
    + _card("Tokyo Station Guide 2026", "The Marunouchi and Yaesu sides, the Shinkansen gates, lockers and help.", "/blog/tokyo-station-guide", "Station Guide")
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




GYG_Q = "snow monkey"   # 5 Dec 2026: "snow monkey park" made the widget show Menorca tours
GYG_CMP = "ps-" + SLUG
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-" + SLUG).replace("__HEAD__", "Tours to the snow monkeys")
           .replace("__BLURB__", "Guided trips to the Snow Monkey Park, as listed by our partner. Check what is included (the park ticket, the bus), the meeting point and the pick-up before you book.")
           .replace("__MORE__", "See more snow monkey tours")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", GYG_Q).replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (as w140's row): our own words, no partner name; outside the box, so
#      the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-%s-picks" % SLUG
GYG_PICKS = [("Snow monkey tours from Tokyo", "snow monkey tour from tokyo"),
             ("Snow monkeys and Zenko-ji from Nagano", "snow monkey zenkoji nagano")]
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
    '<p>In a snowy valley above Yudanaka in northern Nagano, wild Japanese macaques come down from the forest every day, and in the coldest months some of '
    'them sit in a steaming hot spring pool with snow on their heads. This is Jigokudani Yaen-koen, the Snow Monkey Park, and it is a day trip from Nagano '
    'or an early start from Tokyo. This guide puts the official answers in one place: this winter&rsquo;s new bus ticket, the bus and train from Nagano, '
    'the walk, the park&rsquo;s rules, Zenko-ji and Shibu Onsen, with a clear note where we could not confirm something.</p>',
    toc_html,
    QUICK,
    WINTER,
    WHEN,
    GETTING,
    GYG_BOX,
    GYG_PICKS_ROW,
    WALK,
    RULES,
    DAY,
    ZENKOJI,
    SHIBU,
    WEATHER,
    HELP,
    airalo,
    PLAN,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Going on to the Alps?</strong> Our <a href="/blog/hakuba">Hakuba winter guide</a> has the bus from Nagano Station, '
    'and our <a href="/blog/japan-etiquette">Japanese etiquette guide</a> covers temples and public baths.\n</div>',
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
if "data-src=" in BODY or len(_src_keys) < 7:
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "snow-monkeys", 5 Dec 2026)
    __import__("hero_scene").scene("snow-monkeys"),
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
for _bad in ("Hakone", "Romancecar", "Odakyu", "Owakudani", "Nara", "deer", "Osaka", "Kyoto", "Dazaifu", "kyoto-pocket", "shinjuku-pocket"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover or unwanted text in the Snow Monkey Park article: %r" % _bad)
# no prices in our own words (owner's rule), except the two Snow Monkey passes' official prices (D64), which sit only in
# <span class="ps-fare"> inside the getting-there table, said with their operators and checked date
_fares = re.findall(r'<span class="ps-fare">(.*?)</span>', _vis, re.S)
if len(_fares) != 2:
    die("expected the 2 official pass prices in the getting-there table, found %d" % len(_fares))
if "(Nagaden Bus and Nagano Electric Railway, checked 5 December 2026)" not in _vis:
    die("the prices are not said with their operators and checked date (D64)")
_vis_nf = re.sub(r'<span class="ps-fare">.*?</span>', "", _vis, flags=re.S)
_text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis))))
_text_nf = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r'(href|src)="[^"]*"', "", _vis_nf))))
_yen = re.findall(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b|\bJPY\s?\d", _text_nf)
if _yen:
    die("a price in the body copy outside the pass prices: %r" % _yen[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥)\s?\d|\d[\d,]*\s?(?:yen|円)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# the note's changes and limits (jigokudani-sources.md): said, not guessed
for _need in ("From 5 December 2026", "Snow Monkey Pass for Bus", "no longer stops", "online, up to the day before", "December to March",
              "not a zoo", "our own example", "No strollers or wheelchairs", "No feeding", "selfie sticks", "guests staying in Shibu Onsen only",
              "1 December 2026 to 31 March 2027", "priority entry", "is refunded if the monkeys are away"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# not verified (jigokudani-sources.md): no limited express fee or train times, no tattoo rule, no taxi fare, no admission price
for _w in ("1,660", "1,000 yen", "880 yen", "800 yen", "tattoos are", "tattoos allowed", "tattoo-friendly", "limited express fee is"):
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
for _p in ("tokyo-pocket.html", "kanazawa-pocket.html", "japan.html", "japan-budget.html", "blog/tokyo-station-guide.html", "blog/kanazawa-station-guide.html",
           "blog/hakuba.html", "blog/tateyama-kurobe-alpine-route.html", "blog/japan-etiquette.html", "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)

# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/hakuba" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the Hakuba card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Snow Monkey Park: title card with a monkey in a steaming pool in the snow" width="680" height="340" loading="lazy">\n'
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
    """A dark title card in the style of the other route cards: the name, a steaming pool in the snow and a monkey's head."""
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
    c0, c1 = (15, 15, 35), (70, 74, 128)
    for y in range(H * S):
        for x in range(W * S):
            t_ = min(1.0, max(0.0, (x / (W * S)) * 0.4 + (y / (H * S)) * 0.6))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t_) for i in range(3))
    d = ImageDraw.Draw(im, "RGBA")
    d.text((44 * S, 62 * S), "Snow", font=ImageFont.truetype(fb, 50 * S), fill=(255, 255, 255))
    d.text((44 * S, 122 * S), "Monkey Park", font=ImageFont.truetype(fb, 40 * S), fill=(255, 255, 255))
    d.text((46 * S, 182 * S), "Jigokudani, Nagano", font=ImageFont.truetype(fb, 22 * S), fill=(220, 226, 246))
    d.text((46 * S, 224 * S), "New bus ticket, walk, rules", font=ImageFont.truetype(fr, 19 * S), fill=(201, 209, 240))

    def E(box, c):
        d.ellipse(tuple(v * S for v in box), fill=c)
    d.polygon([(x * S, y * S) for x, y in ((380, 250), (460, 196), (540, 214), (620, 180), (680, 200), (680, 340), (380, 340))], fill=(223, 228, 243))   # snowy slope
    E((430, 262, 650, 312), (47, 111, 142))                                                    # the pool
    E((450, 270, 630, 300), (127, 208, 214))
    for k, x in enumerate((480, 540, 600)):                                                   # steam
        for j in range(3):
            E((x - 8 + j * 3, 236 - j * 22 - k % 2 * 6, x + 10 + j * 3, 254 - j * 22 - k % 2 * 6), (244, 246, 252, 90))
    fur, face = (140, 127, 122), (229, 143, 140)
    E((508, 262, 560, 290), fur)                                                               # the monkey: shoulders, head, face
    E((514, 226, 554, 266), fur)
    E((522, 236, 546, 262), face)
    E((527, 244, 532, 249), (42, 29, 29))
    E((536, 244, 541, 249), (42, 29, 29))
    d.arc(((516) * S, (222) * S, (552) * S, (240) * S), 200, 340, fill=(244, 246, 252), width=4 * S)   # snow on its head
    for x, y in ((400, 60), (470, 40), (560, 70), (640, 36), (610, 120), (430, 140), (660, 150), (520, 110)):
        E((x - 3, y - 3, x + 3, y + 3), (255, 255, 255, 190))                               # falling snow
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-monkey-link): a sentence before "Plan the trip" in the Hakuba and Alpine Route articles, and one
#      before "Sources" in the Kanazawa Station guide. Checked before anything is written.
CALLOUT = ('<p class="ps-monkey-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
           'font-size:0.92rem;margin:20px 0;">%s</p>')
LINK_A = '<a href="/blog/jigokudani-snow-monkey-park?src=%s" style="color:#00C9A7;text-decoration:underline;">%s</a>'
LINKS = [
    ("hakuba.html", '<h2 id="plan">Plan the trip</h2>',
     CALLOUT % ("Changing at Nagano? The bathing snow monkeys are about an hour away. Our " + LINK_A % ("hakuba_monkey", "Snow Monkey Park guide")
     + " has this winter&rsquo;s new bus ticket, the walk and the rules.") + "\n" + '<h2 id="plan">Plan the trip</h2>'),
    ("tateyama-kurobe-alpine-route.html", '<h2 id="plan">Plan the trip</h2>',
     CALLOUT % ("The route ends near Nagano. From Nagano Station, our " + LINK_A % ("alpine_monkey", "Snow Monkey Park guide")
     + " has the bus and train to the park, the walk and the rules.") + "\n" + '<h2 id="plan">Plan the trip</h2>'),
    ("kanazawa-station-guide.html", '<h2 id="sources">Sources</h2>',
     CALLOUT % ("Nagano is on the same Shinkansen line. Our " + LINK_A % ("kz_monkey", "Snow Monkey Park guide")
     + " has the bus from Nagano Station to the bathing snow monkeys, the walk and Zenko-ji.") + "\n" + '<h2 id="sources">Sources</h2>'),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-monkey-link" in _txt:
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
    changed.append(_f + " (link to the Snow Monkey Park article)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
