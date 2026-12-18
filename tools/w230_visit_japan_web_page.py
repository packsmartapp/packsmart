#!/usr/bin/env python3
"""
w230: new page /blog/visit-japan-web-guide, "Visit Japan Web: How to Use It, Step by Step" (18 Dec 2026, B390,
owner: "first comes traffic", "maximise Japan, Thai and South Korea"; the plan the owner agreed: task pages for the
forms every traveller fills in before landing, each with a "Before you fly" step). The Japanese twin of the Thailand
arrival card page (w229): what Visit Japan Web is, that it is free, optional and a website (no app), the look-alike
sites, when to do it, what to have ready, the steps in the order of the official manual with its button names,
families, what happens on arrival (immigration, the Integrated Kiosks, customs and the e-Gates), no signal or no
phone, who cannot use it, the common mistakes, tax-free shopping, and a "Before you fly" step (eSIM, airport
transfer, travel medical insurance; placements vjw-next-*).

Run from the repo root:  python3 tools/w230_visit_japan_web_page.py   (right after w164 in CLAUDE.md's order: it adds a
line to the visa page, which w164 rewrites)
Then: w64, w88, w89, w65, w66, w69, w75 (Packy, topic "japan", starters "guide"), w76, w77, w79, w87, w92, w173, w137,
w121, w97, w72, w179, w226 and the chain (w175, w200, w195, w196, w198, w199).
A card on /blog after the visa page's card and a sitemap entry (this script). Links in (marker ps-vjwpage-link,
idempotent, checked before writing): the visa page's "At the border" section, the Japan travel guide's Visit Japan
Web tip (its unchecked "minutes instead of hours" claim replaced), and the "Do I need Visit Japan Web?" answers in
the Narita, Haneda and Kansai Airport guides.

Facts: ONLY from docs/research/visit-japan-web-sources.md (the Digital Agency's Visit Japan Web pages and
announcements, the Visit Japan Web Instruction Manual version 3.17 of 1 November 2026, the site's FAQ and screen
wording, Japan Customs, the Immigration Services Agency of Japan and JNTO), read 18 December 2026. Each sentence in
MUST must still be in the note, or the run fails. Its "Not verified" list is obeyed: no list of airports for the
immigration code, no deadline in hours, no priority lane, nothing on airside transit beyond "ask your airline", no
minimum age. No prices or fees in the body. "Rules can change": hedged. PackSmart is not linked to the Digital Agency.

Partner blocks: the "Before you fly" tiles (eSIM, airport transfer, SafetyWing with the shared Japan guides campaign
ari---blog---japan-guides---dec-2026, as w89 sets) and w64's SafetyWing box. No tours, no car rental, no Klook, no Booking.com.

Hero: arriving at dusk, Mt Fuji faint behind the terminal, a plane landing, a phone with a made-up two-dimensional code
on a suitcase (tools/hero_scene.py, kind "vjw-qr"). The blog card image public/images/visit-japan-web-guide-card-680.webp
is drawn here with Pillow; an existing copy is kept. og:image stays og-default.png.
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
NOTE = os.path.join(ROOT, "docs", "research", "visit-japan-web-sources.md")
SLUG = "visit-japan-web-guide"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-18"
READ_MIN = 9   # placeholder only: w69 sets the real read time from the words on the page
SRCQ = "art_vjw"   # ?src= on our own links from this page

TITLE = "Visit Japan Web: How to Use It, Step by Step | PackSmart Blog"
H1 = "Visit Japan Web: How to Use It, Step by Step"
DESC = ("How to use Visit Japan Web, Japan's free official arrival site: what to have ready, each step, the QR code at "
        "immigration and customs, and what to do with no signal.")
KEYWORDS = ("Visit Japan Web, Visit Japan Web QR code, how to use Visit Japan Web, Japan arrival card, Japan customs "
            "declaration online, Japan disembarkation card, Visit Japan Web family, Visit Japan Web screenshot, "
            "Visit Japan Web offline, Japan e-Gate, Integrated Kiosk Japan")
CARD_IMG = SLUG + "-card-680.webp"
CARD_TEXT = ("Japan&rsquo;s free official site for the arrival card and customs form, screen by screen: what to have ready, "
             "the QR code, families and no signal.")


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


# ---- the note must still say what the page says
if not os.path.isfile(NOTE):
    die("research note missing: " + NOTE)
_note = re.sub(r"\s+", " ", open(NOTE, encoding="utf-8").read())
MUST = [
    "the Digital Agency Japan never request Visit Japan Web users to pay some fees",
    "This service does not provide any apps.",
    "Registration is not required",
    "Japan Customs recommends submitting declarations electronically",
    "The existing paper version of the Customs Declaration Form can still be used",
    "please enter it before you arrive at the immigration inspection area",
    "both procedures were made available with one unified 2D code",
    "You can register up to 10 family members traveling with you.",
    "one account is required for each person",
    "Entry and return procedures will be processed one person at a time.",
    "you will need to present your 2D code at the time of immigration procedures using your smartphone or tablet",
    "The QR code can also be used as a screenshot",
    "Screenshots cannot be used.",
    "If you stay logged in, QR code for Entry/return can be used offline.",
    "Please use the free Wi-Fi at the airport and connect to the internet.",
    "New Chitose Airport, Narita International Airport, Haneda Airport, Chubu Centrair International Airport, Kansai International Airport, Fukuoka Airport, Naha Airport.",
    "It is necessary to have an IC passport for the e-Gate.",
    "a child less than 100 cm tall is able to pass through the gate with a family member",
    "persons under 135 cm in height are not eligible to use the system",
    "Even when passengers declare electrically, their baggage may be inspected by Customs officers.",
    "enter a number of days of 90 or less",
    "will not be automatically updated",
    "one and a half years after your last login",
    "Japanese, English, Simplified Chinese, Traditional Chinese, Korean, Vietnamese, Thai, German, French",
    "before check-in (baggage drop)",
    "Customs_WiFi_For_TaxRefund",
    "Temporary Visitor, Diplomat, or Official",
    "For codeshare flights, please enter the main operating flight.",
    "Answers will not be registered in this service.",
    "Agree and display the QR Code",
    "The above entry is true and correct",
    "Scan with camera",
    "Register new planned entry/return",
    "Details of family members traveling with you",
    "Immigration clearance and Customs declaration",
    "Quarantine (Confirmation of Health Condition)",
    "re-entry (including special re-entry), special landing",
    "Kansai Terminal 1: from 1 Apr 2025, arrival route and inside the immigration hall, 08:00 to 22:00.",
    "Kansai Terminal 2: from 1 Apr 2025, inside the immigration hall, 09:00 to 21:00.",
    "Haneda Terminal 2: from 1 Apr 2025, arrival route and inside the immigration hall, 04:30 to 23:30.",
    "Haneda Terminal 3: from 11 Apr 2025, arrival route and inside the immigration hall, 24 hours.",
    "07:00 to 21:30",
    "Fukuoka: from 1 Dec 2025, arrival route and inside the immigration hall, 07:00 to 21:00.",
    "Operating hours may change depending on passenger flight schedules",
    "Travel insurance (strongly recommended)",
    "2D codes created by the Customs Declaration App can no longer be effective",
    "Customs declaration forms are available on the plane, the ship, or at Customs.",
    "in English or Japanese",
    "Please use the chatbot for inquiries.",
]
for _m in MUST:
    if _m not in _note:
        die("visit-japan-web-sources.md no longer says %r" % _m)


# ---- official sources, NAMED only (D59: no outbound links except partners)
CHECKED = "Checked 18 December 2026."
SRC = {
    "da": "Digital Agency, Government of Japan: Visit Japan Web (the official information page) and How to use",
    "news": "Digital Agency: Visit Japan Web announcements of 14 December 2023, 25 January 2024, 5 June 2025 and 2 November 2026",
    "manual": "Visit Japan Web Instruction Manual, version 3.17 (1 November 2026)",
    "faq": "Visit Japan Web: its FAQ and its own screen wording",
    "isa": "Immigration Services Agency of Japan: the Disembarkation Card for Foreigner page and the Integrated Kiosks page (in Japanese)",
    "customs": "Japan Customs: Procedures of Passenger Clearance, Declaration of Accompanied Articles, the e-Gates page and the Integrated KIOSKs page",
    "refund": "Japan Customs: Online Procedure Details (Tax Exemption (Refund) Program for Foreign Visitors)",
    "jnto": "Japan National Tourism Organization (JNTO): Visa Information",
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
    ("Is Visit Japan Web mandatory?",
     "No. JNTO says registration is not required. Japan Customs and the Immigration Services Agency recommend it, and the "
     "paper arrival card and paper customs form are still accepted. Rules can change, so check before you travel."),
    ("Is Visit Japan Web free?",
     "Yes. The Digital Agency, which runs it, says it never asks Visit Japan Web users to pay fees, and it has warned "
     "about a look-alike site that asked for an application fee. Use only the official site."),
    ("Is there a Visit Japan Web app?",
     "No. The Digital Agency says the service does not provide any apps, and it has warned about suspicious apps using "
     "the name. It is a website; you can add it to your Home Screen so it opens like an app."),
    ("When should I fill in Visit Japan Web?",
     "Before you reach the immigration area: that is all the Immigration Services Agency says, and the official pages "
     "give no deadline in hours. Doing it at home, with your flight and hotel details to hand, is easiest."),
    ("Can I use a screenshot of the Visit Japan Web QR code?",
     "For immigration and customs, yes: the Immigration Services Agency says the code can be used as a screenshot, but "
     "if you change anything you must create the code again. The Tax-Free code cannot be a screenshot."),
    ("Do children need their own Visit Japan Web QR code?",
     "Yes. Family members who go through immigration with you at the same time can be added to your account, up to 10, "
     "but each person gets their own code and is processed one at a time."),
    ("What if my phone has no signal when I land?",
     "If you logged in beforehand and stayed logged in, the immigration and customs code shows offline. The site's FAQ "
     "also points to the airport's free Wi-Fi. If the phone fails, the paper forms are still accepted."),
    ("Does Visit Japan Web replace a visa?",
     "No. It is for the arrival card and customs declaration. If your passport needs a visa for Japan, you still apply "
     "for one; Visit Japan Web only lets you link an eVISA you already have."),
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
    "about": [{"@type": "Thing", "name": "Visit Japan Web"}, {"@type": "Country", "name": "Japan"}],
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Visit Japan Web, step by step", "item": URL},
    ],
}

# the steps, in the official manual's order and with its button names (bold); the HowTo below is made from them
STEPS = [
    ("Create an account",
     "On the Visit Japan Web login screen tap <b>Create an account</b>, tick the terms of use and the privacy policy, "
     "and enter your email address and a password (at least 10 characters with capitals, small letters, numbers and a "
     "symbol). After a picture check, a confirmation code arrives by email from an address ending @vjw.digital.go.jp. "
     "Keep the screen open while you wait: closing it cancels the code."),
    ("Register your details",
     "In <b>Your Details</b>, a visitor answers No to the Japanese passport and re-entry permit questions. Then "
     "<b>Scan with camera</b> to read your passport, or type it in. Check every field the scan filled in, add your "
     "occupation and home address, and tap <b>Register</b>."),
    ("Add your family (if they travel with you)",
     "Under <b>Details of family members traveling with you</b>, tap <b>Add</b> for each person, up to 10. Only people "
     "who go through immigration with you at the same time belong here."),
    ("Register your trip",
     "Tap <b>Register new planned entry/return</b>: your arrival date, airline, flight number and where you boarded, "
     "then your address in Japan (the hotel&rsquo;s name, postal code, address and phone number). Tick the family "
     "members on this trip and tap <b>Register plan</b>."),
    ("Answer the health questions",
     "On the trip&rsquo;s procedure screen, <b>Quarantine (Confirmation of Health Condition)</b> shows a message from "
     "the Ministry of Health, Labour and Welfare. The site&rsquo;s FAQ says your answers are not registered in the service."),
    ("Fill in immigration and customs",
     "Open <b>Immigration clearance and Customs declaration</b>: the purpose of your visit and how long you will stay, "
     "the arrival card&rsquo;s yes-or-no questions, then the customs questions and how much alcohol, tobacco and perfume "
     "you carry. Tick <b>The above entry is true and correct</b> and tap <b>Register</b>."),
    ("Show the QR code",
     "Tap <b>Display QR Code</b>, read the notes and tap <b>Agree and display the QR Code</b>. For a family, pick each "
     "person from the drop-down: everyone has their own code."),
    ("Save it for the airport",
     "Add the site to your Home Screen and stay logged in, so the code opens with no signal. A screenshot also works for "
     "immigration and customs."),
]
for _t, _b in STEPS:
    for _btn in re.findall(r"<b>(.*?)</b>", _b):
        _btn = html.unescape(_btn)
        if _btn not in _note:
            die("button name not in the note: %r" % _btn)

ld_howto = {
    "@context": "https://schema.org",
    "@type": "HowTo",
    "name": "How to use Visit Japan Web before you arrive in Japan",
    "description": "Register on Japan's official Visit Japan Web site and get the QR code for immigration and customs.",
    "step": [{"@type": "HowToStep", "position": i + 1, "name": t,
              "text": html.unescape(re.sub(r"<[^>]+>", "", b))} for i, (t, b) in enumerate(STEPS)],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer"),
    ("fake", "Fake sites and apps"),
    ("when", "When to do it"),
    ("ready", "What to have ready"),
    ("steps", "Step by step"),
    ("family", "Families and children"),
    ("arrival", "On arrival"),
    ("before", "Before you fly"),
    ("offline", "No signal or no phone"),
    ("who", "Who cannot use it"),
    ("mistakes", "Common mistakes"),
    ("taxfree", "Tax-free shopping"),
    ("visa", "Do you need a visa?"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "fake": "Fakes", "when": "When", "ready": "Have ready", "steps": "Steps", "family": "Families",
    "arrival": "On arrival", "before": "Before you fly", "offline": "No signal", "who": "Who can&rsquo;t", "mistakes": "Mistakes",
    "taxfree": "Tax-free", "visa": "Visa", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("steps", "&#128241;", "Step by step", "Every screen, in order"),
    ("ready", "&#128203;", "Have ready", "Passport, flight, hotel"),
    ("family", "&#128706;", "Families", "A code for each person"),
    ("arrival", "&#9992;&#65039;", "On arrival", "Where to show the code"),
    ("offline", "&#128246;", "No signal", "Offline and paper forms"),
    ("mistakes", "&#9888;&#65039;", "Mistakes", "What trips people up"),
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
<li><strong>Visit Japan Web</strong> is the Japanese government&rsquo;s own website, run by the Digital Agency, for your arrival card (immigration) and your customs declaration, and later for tax-free shopping.</li>
<li><strong>It is not required.</strong> The paper arrival card and paper customs form are still accepted, but Japan Customs and the Immigration Services Agency recommend it.</li>
<li><strong>It is free, and a website, not an app.</strong> The Digital Agency never asks users to pay fees.</li>
<li><strong>One QR code covers immigration and customs,</strong> and every traveller, children included, gets their own.</li>
<li><strong>Do it before you land,</strong> at home if you can. Stay logged in, and the code shows with no signal.</li>
</ul>
<p style="margin:0;font-size:0.9rem;color:#555;">From the Digital Agency&rsquo;s, Japan Customs&rsquo; and the Immigration Services Agency&rsquo;s own pages and the Visit Japan Web manual, as named under Sources. Rules can change, so check them before you travel.</p>
</div>"""

INTRO = ('<p>Visit Japan Web is where you fill in Japan&rsquo;s arrival card and customs form before you fly, so at the '
         'airport you show one QR code instead of writing on paper. This page walks through it screen by screen, with '
         'the button names from the official manual, and says what happens when you land, what to do with no signal, '
         'and the mistakes the Immigration Services Agency sees most.</p>')

FAKE = """<h2 id="fake">Fake sites and apps</h2>
<div class="ps-warn" role="note">
<strong class="h">Visit Japan Web is free, and there is no app</strong>
<p>The Digital Agency warned in June 2025 about a site that charged Visit Japan Web users an application fee, and says it &ldquo;never request[s] Visit Japan Web users to pay some fees&rdquo;. In December 2023 it warned about suspicious apps using the name: &ldquo;This service does not provide any apps.&rdquo;</p>
<p>The real service is at www.vjw.digital.go.jp, and its emails come from addresses ending @vjw.digital.go.jp. PackSmart is not linked to the Digital Agency and takes no forms.</p>
</div>
""" + sources(["news", "manual"])

WHEN = """<h2 id="when">When to do it</h2>
<p>The Immigration Services Agency asks you to fill in the arrival card &ldquo;before you arrive at the immigration inspection area&rdquo;. The official pages give no deadline in hours, and you can register a trip months ahead (plans can be registered up to 31 December of the following year).</p>
<p>Home is the easiest place: the trip screen asks for your flight and your hotel&rsquo;s address and phone number. You can register on a computer, but at the airport you show the code on your phone or tablet. The site works in Japanese, English, Simplified Chinese, Traditional Chinese, Korean, Vietnamese, Thai, German and French.</p>
""" + sources(["isa", "manual", "da", "faq"])

READY = """<h2 id="ready">What to have ready</h2>
<div class="vj-ready">
<div><h3>Email and a password</h3><p>One email address for each account. The password needs at least 10 characters, with capitals, small letters, numbers and a symbol.</p></div>
<div><h3>Your passport</h3><p>Valid and not expired; the site warns you if it has less than 6 months left. The phone camera can scan it.</p></div>
<div><h3>Your flight</h3><p>Airline, flight number, where you boarded and the arrival date. For a codeshare, the flight number of the airline that operates it.</p></div>
<div><h3>Where you stay</h3><p>The hotel&rsquo;s name, postal code, address and phone number in Japan.</p></div>
<div><h3>Your trip</h3><p>The purpose of your visit and how long you will stay, plus your occupation and home city.</p></div>
<div><h3>For customs</h3><p>How much alcohol, tobacco and perfume you carry, and any other goods above the per-item value the form gives.</p></div>
</div>
""" + sources(["manual"])

STEPS_H = ("""<h2 id="steps">Step by step</h2>
<p>The Digital Agency&rsquo;s own outline has five steps: create an account, register your details, register your trip, fill in the procedures, and show the code. Here they are with the screens in between, in the order of the Visit Japan Web manual (version 3.17, 1 November 2026). The buttons are in bold as the manual names them; the live screens may differ a little.</p>
<ol class="vj-steps">
""" + "".join("<li><strong>%s</strong>%s</li>\n" % (esc(t), b) for t, b in STEPS) + """</ol>
""" + sources(["da", "manual", "faq"]))

FAMILY = """<h2 id="family">Families and children</h2>
<ul>
<li><strong>One account for each person, in principle,</strong> each with its own email address. But family members who go through immigration with you at the same time can be added to your account instead, up to 10.</li>
<li><strong>Everyone gets their own QR code</strong> and is processed one at a time, at immigration and at customs. Enter each person&rsquo;s details one by one.</li>
<li><strong>Customs answers can be copied</strong> to the family members on the trip (&ldquo;Input for accompanying family members at the same time&rdquo;); this overwrites any answers already entered for them.</li>
<li><strong>Height limits at the machines:</strong> at the customs e-Gates, a child under 100&nbsp;cm goes through with a family member. The Integrated Kiosks are not for anyone under 135&nbsp;cm.</li>
</ul>
""" + sources(["faq", "manual", "isa", "customs"])

KIOSKS = [("Narita Terminals 1 and 2", "07:00 to 21:30"), ("Narita Terminal 3", "07:00 to 21:30"),
          ("Haneda Terminal 2", "04:30 to 23:30"), ("Haneda Terminal 3", "24 hours"),
          ("Kansai Terminal 1", "08:00 to 22:00"), ("Kansai Terminal 2", "09:00 to 21:00"),
          ("Fukuoka Airport", "07:00 to 21:00")]
ARRIVAL = ("""<h2 id="arrival">On arrival</h2>
<div class="vj-flow">
<div><b>1. Immigration</b><span>Show your passport and the QR code at the counter, or use an Integrated Kiosk where there is one. An officer still examines you and takes your fingerprints and photo, unless you are exempt.</span></div>
<div><b>2. Baggage</b><span>While you wait for your bags, use an electronic declaration terminal: hold your IC passport and the QR code over its scanner.</span></div>
<div><b>3. Customs</b><span>Then the e-Gate (it needs an IC passport) or the customs desk. Your bags may still be inspected.</span></div>
</div>
<p><strong>Customs e-Gates</strong> are at seven airports: New Chitose, Narita, Haneda, Chubu Centrair, Kansai, Fukuoka and Naha. Take off a mask or sunglasses for the camera. Customs says it deletes the face photos as soon as you pass the gate.</p>
<p><strong>Integrated Kiosks</strong> do immigration and customs in one: you scan the QR code and your IC passport, then follow the letter the kiosk shows (a, b, c or d) to a dedicated immigration booth. Where and when, from the Immigration Services Agency:</p>
<div class="ps-scroll"><table class="vj-t">
<thead><tr><th>Airport</th><th>Hours</th></tr></thead>
<tbody>""" + "".join("<tr><td>%s</td><td>%s</td></tr>" % k for k in KIOSKS) + """</tbody></table></div>
<p style="font-size:.92rem;color:#555;">The agency says the hours may change with flight schedules. A QR code made in the old customs app no longer works: make it in Visit Japan Web.</p>
""" + sources(["customs", "isa"]))

SW = ("https://safetywing.com/nomad-insurance?referenceID=26492686&amp;campaign=ari---blog---japan-guides---dec-2026"
      "&amp;utm_campaign=ari---blog---japan-guides---dec-2026&amp;utm_source=26492686&amp;utm_medium=Ambassador")
NEXT = [  # key, icon, what, why, button, link
    ("esim", "phone", "Mobile data when you land",
     "Logging back in to Visit Japan Web, making the Tax-Free code and finding your train all need a connection. A Japan eSIM is set up on your phone before you fly.",
     "See eSIM plans for Japan", "https://airalo.tpo.lu/u2N5qgJl"),
    ("transfer", "car", "A driver waiting in arrivals",
     "A private car from the airport to your hotel, booked before you fly.",
     "Book a private airport transfer", "https://tpo.lu/hPV4u7AE"),
    ("insurance", "shield", "Travel medical insurance",
     "Visit Japan Web&rsquo;s own home screen links to travel insurance, marked &ldquo;strongly recommended&rdquo;. It is not an entry requirement.",
     "Get a travel medical insurance quote", SW),
]
for _k, _ic, *_ in NEXT:
    if _ic not in tile_icons.DRAW:
        die("tile_icons has no %r drawing" % _ic)
BEFORE = ("""<h2 id="before">Before you fly</h2>
<p>Three things travellers to Japan sort out at the same time as Visit Japan Web:</p>
<div class="vj-next">""" + "".join(
    '<div class="vj-next-tile" data-ps-placement="vjw-next-%s"><i aria-hidden="true">%s</i><b>%s</b><span>%s</span>'
    '<a href="%s" target="_blank" rel="nofollow noopener sponsored">%s&nbsp;&rarr;</a><em>(partner link)</em></div>' % (
        k, tile_icons.DRAW[ic], what, why, link, esc(btn)) for k, ic, what, why, btn, link in NEXT)
    + "</div>\n" + sources(["manual"]))

OFFLINE = """<h2 id="offline">No signal or no phone</h2>
<ul>
<li><strong>Stay logged in.</strong> The site&rsquo;s FAQ: &ldquo;If you stay logged in, QR code for Entry/return can be used offline.&rdquo; Log in once while you are online, and do not log out on the plane: logging in again needs a connection.</li>
<li><strong>Add it to your Home Screen.</strong> The manual shows how: in Safari, Add to Home Screen; in Chrome on Android, add Visit Japan Web to the Home Screen. Offline you can still see your trips, edit the immigration and customs details and show the code; you cannot create an account or add a trip.</li>
<li><strong>Use the airport&rsquo;s free Wi-Fi,</strong> as the FAQ suggests, if the code will not open.</li>
<li><strong>No phone, or it fails?</strong> The paper forms still work. Customs forms are on the plane, the ship or at Customs, and the form can also be printed on A4 in advance. The Immigration Services Agency suggests the paper arrival card if you are not used to a smartphone; fill it in in English or Japanese.</li>
</ul>
""" + sources(["faq", "manual", "customs", "isa"])

WHO = """<h2 id="who">Who cannot use it</h2>
<ul>
<li><strong>The electronic arrival card</strong> is for foreign nationals entering Japan newly. The Immigration Services Agency says &ldquo;re-entry (including special re-entry), special landing&rdquo; and people under the Japan-US and UN Forces status of forces agreements and the RAA are not eligible.</li>
<li><strong>Japanese passport holders and residents with a re-entry permit</strong> use only the customs declaration in Visit Japan Web, not the arrival card.</li>
<li><strong>Changing planes in Japan without entering?</strong> The official pages we read do not cover your case: ask your airline.</li>
</ul>
""" + sources(["isa", "manual"])

MISTAKES = """<h2 id="mistakes">Common mistakes</h2>
<ul>
<li><strong>The length of stay.</strong> The Immigration Services Agency says mistakes in the number of days are frequent: for a short stay (sightseeing, business, visiting relatives) &ldquo;enter a number of days of 90 or less&rdquo;.</li>
<li><strong>Editing your details does not update the form.</strong> The manual: the registered immigration and customs information &ldquo;will not be automatically updated&rdquo;, so edit it there too.</li>
<li><strong>An old screenshot.</strong> After any change, create the code again; a screenshot of the old one is out of date.</li>
<li><strong>Not checking the passport scan.</strong> Check every field the camera filled in, and scan again or correct it by hand.</li>
<li><strong>The wrong person&rsquo;s code.</strong> On the QR code screen, pick each family member from the drop-down.</li>
<li><strong>No confirmation email.</strong> Check spam, do not block @vjw.digital.go.jp, and use &ldquo;Reissue confirmation code&rdquo;.</li>
<li><strong>An expired passport.</strong> Register the new one before the trip.</li>
</ul>
<p>Stuck? The &ldquo;?&rdquo; at the top of each screen opens the FAQ and a chat; the Digital Agency asks you to use its chatbot for questions. Your account is deleted one and a half years after your last login.</p>
""" + sources(["isa", "manual", "faq", "da"])

TAXFREE = """<h2 id="taxfree">Tax-free shopping</h2>
<ul>
<li><strong>Who:</strong> foreign nationals whose status of residence is Temporary Visitor, Diplomat or Official.</li>
<li><strong>After you land,</strong> register your passport&rsquo;s face image and scan the QR code on the landing permission seal, the sticker immigration puts in your passport. Then show the Tax-Free QR code at shops that accept it. Screenshots of that code cannot be used, and you still carry your passport.</li>
<li><strong>When you leave</strong> from New Chitose, Narita, Haneda, Chubu, Kansai, Fukuoka or Naha, you can do the customs check for tax-free goods in Visit Japan Web instead of at a kiosk. Japan Customs: it &ldquo;must be completed before check-in (baggage drop)&rdquo;, on the dedicated Wi-Fi in the international departure lobby before security (network Customs_WiFi_For_TaxRefund).</li>
</ul>
""" + sources(["da", "manual", "faq", "news", "refund"])

VISA = """<h2 id="visa">Do you need a visa?</h2>
<p>Visit Japan Web is not a visa. It only lets you link an eVISA you already have. Our <a href="/blog/do-i-need-a-visa-for-japan?src=__SRCQ__">Do I need a visa for Japan?</a> page checks your passport against the Ministry of Foreign Affairs&rsquo; list of 74 visa-free countries.</p>
""".replace("__SRCQ__", SRCQ) + sources(["faq", "jnto"])

PLAN = """<h2 id="plan">Plan the rest</h2>
<p>Our <a href="/blog/international-travel-checklist?src=__SRCQ__">trip checklist</a> puts the tasks before you fly in order, with dates, and the <a href="/japan-budget?src=__SRCQ__">Japan trip cost calculator</a> adds up the trip from official prices. Everything else for Japan is on our <a href="/japan?src=__SRCQ__">Japan hub</a>.</p>
""".replace("__SRCQ__", SRCQ)

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Every fact on this page comes from the Digital Agency&rsquo;s Visit Japan Web pages and announcements, the Visit Japan Web Instruction Manual (version 3.17, 1 November 2026) and the site&rsquo;s own FAQ, Japan Customs, the Immigration Services Agency of Japan and JNTO, read on 18 December 2026. We did not create an account to test it, so the live screens may differ a little from the manual. PackSmart is not linked to the Digital Agency or any government office. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>18 Dec 2026:</strong> first version.</li>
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
    + _card("Do I Need a Visa for Japan?", "The 74 visa-free countries, the days each gets, the passport conditions and the eVISA.", "/blog/do-i-need-a-visa-for-japan", "Travel Tips")
    + _card("Narita Airport Guide", "Immigration, customs, SIM cards and every way into Tokyo from Narita.", "/blog/narita-airport-guide", "Airport Guide")
    + _card("Haneda Airport Guide", "Arriving at Haneda: immigration, customs, trains, buses and taxis into the city.", "/blog/haneda-airport-guide", "Airport Guide")
    + '    </div>\n</div>')


_PG = ("<a class=\"ps-btn2\" href=\"/%s-pocket?src=__SRCQ__\" onclick=\"try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}\" "
       "style=\"display:inline-block;text-decoration:none;margin:0 8px 8px 0;\">%s</a>")
SAVE_BOX = ("""<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">For the day you land: airport Pocket Guides, no app, works offline</h3>
<p>Immigration, customs, SIM, trains and buses into the city, on one page that works with no signal. Add it to your Home Screen before you go. Then open it from its icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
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
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published December 18, 2026 · Last updated December 2026 · Facts checked 18 Dec 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    WARN_CSS,
    VJW_CSS,
    INTRO,
    toc_html,
    QUICK,
    FAKE,
    WHEN,
    READY,
    STEPS_H,
    FAMILY,
    ARRIVAL,
    BEFORE,
    OFFLINE,
    WHO,
    MISTAKES,
    TAXFREE,
    VISA,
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
           'read on 18 December 2026. Rules and screens change, so check them before you travel.</p>\n'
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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, kind "vjw-qr", 18 Dec 2026)
    __import__("hero_scene").scene("vjw-qr"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Travel Tips • Japan · Published 18 Dec 2026 · __READ__ min read</div>',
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
_money = re.findall(r"(?:¥|￥|₹|\$|€|£)\s?\d|\d[\d,]*\s?(?:yen|円|INR|USD|rupees?)\b", _text)
if _money:
    die("a price or fee in the body copy: %r" % _money[:5])
for _q, _a in FAQ:
    if re.search(r"(?:¥|￥|₹|\$|€|£)\s?\d|\d[\d,]*\s?(?:yen|円|INR|USD)\b", _q + _a):
        die("a price in the FAQ: " + _q)
# what the page must say
for _need in ("not required", "never asks users to pay fees", "not an app", "own QR code", "stay logged in", "90 or less",
              "will not be automatically updated", "Screenshots of that code cannot be used", "100 cm", "135 cm",
              "IC passport", "before check-in (baggage drop)", "Rules can change", "not linked to the Digital Agency",
              "paper forms still work", "ask your airline", "not an entry requirement"):
    if _need.lower() not in _text.lower():
        die("missing on the page: %r" % _need)
# the note's "Not verified" list stays off the page
for _w in ("all airports", "every airport", "seaport", "6 hours", "72 hours", "48 hours", "24 hours before", "priority lane",
           "minimum age", "substitute entry", "face recognition gate", "mandatory for", "is required to enter"):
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
if len(re.findall(r'data-ps-placement="vjw-next-', BODY)) != 3:
    die("the three Before you fly tiles are not on the page")
for _p in ("narita-pocket.html", "haneda-pocket.html", "kix-pocket.html", "pocket-guides.html", "japan.html", "japan-budget.html",
           "blog/international-travel-checklist.html", "blog/do-i-need-a-visa-for-japan.html", "blog/narita-airport-guide.html",
           "blog/haneda-airport-guide.html", "contact.html"):
    if not os.path.isfile(os.path.join(PUB, _p)):
        die("linked page missing: public/" + _p)


# ---- anchors for the blog card and the sitemap: check everything before writing anything
bl = open(BLOGLIST, encoding="utf-8").read()
bl_new = bl
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/do-i-need-a-visa-for-japan" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        die("blog.html: the visa page card (anchor for the new card) was not found")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/%s" alt="Visit Japan Web step by step: title card with a phone showing a QR code" width="680" height="340" loading="lazy">\n'
            '            <div class="blog-card-body">\n'
            '                <span class="tag">Travel Tips</span>\n'
            '                <h2>%s</h2>\n'
            '                <p>%s</p>\n'
            '                <span class="meta">December 18, 2026 &middot; %d min read</span>\n'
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
    """A dark title card like the other route cards: the title, and a phone with a made-up QR code."""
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
    d.text((44 * S, 62 * S), "Visit Japan Web", font=ImageFont.truetype(fb, 40 * S), fill=(255, 255, 255))
    d.text((44 * S, 112 * S), "step by step", font=ImageFont.truetype(fb, 40 * S), fill=(255, 255, 255))
    d.text((46 * S, 182 * S), "Arrival card and customs", font=ImageFont.truetype(fb, 22 * S), fill=(220, 226, 246))
    d.text((46 * S, 224 * S), "One QR code, free, no app", font=ImageFont.truetype(fr, 19 * S), fill=(201, 209, 240))

    def P(pts, c):
        d.polygon([(x * S, y * S) for x, y in pts], fill=c)

    def E(box, c, w=0, o=None):
        d.ellipse(tuple(v * S for v in box), fill=c, outline=o, width=w * S)
    d.rounded_rectangle(tuple(v * S for v in (520, 70, 640, 300)), radius=18 * S, fill=(34, 38, 79))
    d.rounded_rectangle(tuple(v * S for v in (530, 90, 630, 284)), radius=8 * S, fill=(247, 248, 255))
    import random as _r
    _g = _r.Random(2312)
    for r in range(9):
        for c in range(9):
            if (r < 3 and c < 3) or (r < 3 and c > 5) or (r > 5 and c < 3):
                continue
            x0, y0 = 544 + c * 8, 110 + r * 8
            if _g.random() < .5:
                d.rectangle(tuple(v * S for v in (x0, y0, x0 + 8, y0 + 8)), fill=(20, 22, 58))
    for fx, fy in ((544, 110), (592, 110), (544, 158)):
        d.rectangle(tuple(v * S for v in (fx, fy, fx + 24, fy + 24)), fill=(20, 22, 58))
        d.rectangle(tuple(v * S for v in (fx + 4, fy + 4, fx + 20, fy + 20)), fill=(247, 248, 255))
        d.rectangle(tuple(v * S for v in (fx + 8, fy + 8, fx + 16, fy + 16)), fill=(20, 22, 58))
    E((564, 216, 596, 248), (0, 201, 167))
    d.line([(572 * S, 232 * S), (578 * S, 238 * S), (590 * S, 224 * S)], fill=(255, 255, 255), width=4 * S)
    im.resize((W, H), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    return CARD_IMG + " (title card)"


# ---- links in (marker ps-vjwpage-link): checked before writing
CALLOUT = ('<p class="ps-vjwpage-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
           'font-size:0.92rem;margin:20px 0;">%s</p>')
LINK_A = '<a href="/blog/%s?src=%%s" style="color:#00C9A7;text-decoration:underline;">%%s</a>' % SLUG
_FAQ_Q = "<h3>Do I need Visit Japan Web?</h3>\n<p>"
_TIP_OLD = "to pre-complete immigration and customs declarations. You'll get QR codes to scan at immigration, reducing wait times to minutes instead of hours."
_TIP_NEW = ("to fill in the arrival card and customs declaration before you land and get one QR code for both. It is free and optional. "
            '<span class="ps-vjwpage-link">Our ' + LINK_A % ("japan_guide_tip", "Visit Japan Web step by step") + " guide walks through every screen.</span>")
LINKS = [
    ("do-i-need-a-visa-for-japan.html", '<h2 id="border">At the border</h2>\n<ul>\n',
     '<h2 id="border">At the border</h2>\n<ul>\n<li class="ps-vjwpage-link"><strong>The arrival card and customs form:</strong> fill them in before you land on Visit Japan Web, Japan&rsquo;s free official site. Our '
     + LINK_A % ("visa_page", "Visit Japan Web step by step") + ' guide walks through every screen.</li>\n'),
    ("japan-travel-packing-guide.html", _TIP_OLD, _TIP_NEW),
]
link_writes = []
for _f, _old, _new in LINKS:
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-vjwpage-link" in _txt:
        continue
    if _txt.count(_old) != 1:
        die("link anchor not found once in %s: %r" % (_f, _old[:60]))
    link_writes.append((_path, _f, _txt.replace(_old, _new, 1)))
# the "Do I need Visit Japan Web?" answers in the three airport guides: a callout after the answer
for _f, _src in (("narita-airport-guide.html", "narita_faq"), ("haneda-airport-guide.html", "haneda_faq"), ("kansai-airport-guide.html", "kansai_faq")):
    _path = os.path.join(BLOG, _f)
    if not os.path.isfile(_path):
        die("page for the link in not found: public/blog/" + _f)
    _txt = open(_path, encoding="utf-8").read()
    if "ps-vjwpage-link" in _txt:
        continue
    if _txt.count(_FAQ_Q) != 1:
        die("the Visit Japan Web FAQ answer is not on %s once" % _f)
    _a = _txt.index(_FAQ_Q)
    _end = _txt.index("</p>\n", _a) + len("</p>\n")
    _txt = _txt[:_end] + CALLOUT % ("How to fill it in, screen by screen: " + LINK_A % (_src, "Visit Japan Web step by step") + ".") + "\n" + _txt[_end:]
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
    changed.append(_f + " (link to the Visit Japan Web page)")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)
