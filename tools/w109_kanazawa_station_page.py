#!/usr/bin/env python3
"""
w109: new page /blog/kanazawa-station-guide + offline /kanazawa-pocket (1 Dec 2026). Kanazawa Station, on the Hokuriku
Shinkansen from Tokyo, and the city's two big sights: Kenrokuen (the owner's first priority) and the Higashi Chaya
district with its gold leaf shops (second). The station's two exits (East Exit = Kenrokuen Exit, with the Tsuzumi-mon
drum gate and the Motenashi Dome; West Exit = Kanazawa Port Exit), the Shinkansen tracks, the tourist information centre,
892 coin lockers by location, the left luggage counter, same-day delivery to your hotel, ATMs with hours, Wi-Fi and
toilets; the Loop Bus (RL and LL), the ONE DAY PASS and the IC card rule (not on Hokutetsu local buses), the stop for
each sight, taxis, walking times and the Saturday Light-up Bus; getting there (Tokyo by Kagayaki and Hakutaka with first
and last trains, Kyoto and Osaka via Tsuruga, Nagoya, the Japan Rail Pass, the Hokuriku Arch Pass, the other JR West
passes and the one-way ticket); Kenrokuen (hours by season with last entry, admission, free days, free early-morning
entry, gates and stops, yukitsuri and the February 2027 light-up, the December bridge works, rules); Kanazawa Castle
Park; Higashi Chaya and gold leaf; Omicho Market; the Komatsu Airport bus; winter; help; and the bus to Shirakawa-go.
Built from the Hakata Station generator (w98): same template, partner-block helpers, Sources list and Pocket Guide shell
(flex column, .panels, bottom .tabs, .sheet via openInfo, storage prefix "knz" as w44 expects).

Since w112 (1 Dec 2026) the Tokyo trains section has a "Going on to Hakuba?" line linking our Hakuba guide (/blog/hakuba).
Since w130 (2 Dec 2026) the "Day trips from Kanazawa" section (3 Dec 2026: four cards, then the Shirakawa-go bus details; was "Next stop") has a card to the Fukui Dinosaur Museum day trip (marker ps-fukui-link,
/blog/fukui-dinosaur-museum, which w130 builds right after w123), and since w131 (3 Dec 2026) with one to the Tateyama Kurobe
Alpine Route (marker ps-alpine-link, /blog/tateyama-kurobe-alpine-route, which w131 builds right after w130).

Run from the repo root:  python3 tools/w109_kanazawa_station_page.py   (in the chain right after w108)
Then, as for the other guides: w44, w45, w46, w47, w48, w49, w55, w56, w59 (Travel Essentials card), w64, w65, w66,
w67, w69, w73 (the hub's stations), w75, w76, w77, w79, w83, w87, w92, w93, w97 and w72 (see CLAUDE.md for the order).

Facts: ONLY from docs/research/kanazawa-sources.md (JR East's December 2026 timetable pages, JR West, the Japan Rail
Pass site, Kanazawa City Tourism Association, Ishikawa Prefecture's Kanazawa Castle and Kenrokuen Garden Management
Office, the Kenrokuen Tourism Association, Kanazawa City, Kanazawa Hyakubangai, IR Ishikawa Railway, Komatsu Airport,
Nohi Bus, Omicho Market and JNTO; read 1 December 2026), plus the Japan Visitor Hotline, 110 and 119 and the Seven Bank
card rules from the basics notes. The note's instructions are followed: no large-luggage booking rule is stated for the
Hokuriku Shinkansen; Kenrokuen's hours and payment come from the prefecture's Japanese page; the Light-up Bus runs on
Saturdays (the tourism association's schedule, not the older "daily" one); the castle's evening openings are "every
Saturday" (the Japanese page); where two official figures differ both are given, or "about". Anything not in the notes
is left out, or the page says where to ask (the station's tourist information centre, 076-232-6200, 8:30 to 20:00).
Official sources are NAMED in plain text, never linked (D59); partner names and partner prices never appear in our own
words (D47).
The Shirakawa-go bus (article section, FAQ and the Pocket Guide's tile) follows the timetable in force from 1 December
2026 in docs/research/shirakawago-sources.md (updated with w110, 1 Dec 2026), and links to /blog/shirakawa-go.

Partner blocks (no Klook, no car rental, no hotels, no luggage storage callout: there is no tracked link for Kanazawa;
no airport transfer box: Komatsu is not in the transfer partner's list as far as we know): the Shinkansen tickets box
copied at build time from the Shin-Osaka guide as w98 does (placement jw-shinkansen-kanazawa-station) in "Getting to
Kanazawa"; a tours box with a search for Kanazawa (placement gyg-kanazawa-station, cmp ps-kanazawa-station-gyg) after
the Higashi Chaya section, with a row of two searches under it (placement gyg-kanazawa-station-picks, cmp
ps-kanazawa-station-1 and -2); the eSIM tiles copied from the Japan guide (placement airalo-kanazawa-station). The
Pocket Guide has one labelled partner offer, a walking tour search at the end of the Sights tab, after the utility
tiles (D51).

Hero: no photo. A drawn scene (tools/hero_scene.py, kind "tsuzumi-dusk": the Tsuzumi-mon gate in front of the Motenashi
Dome at dusk). The Travel Essentials card image public/images/kanazawa-station-card-680.webp is drawn here with Pillow
(dark gradient, title, a drum gate); an existing copy is kept. og:image stays og-default.png (CLAUDE.md).
Home-screen icons: public/images/kanazawa-icon-v2-192.png, -512.png, -maskable-512.png and kanazawa-apple-touch-180.png
(made 1 Dec 2026; they must exist before this runs).

What it does (idempotent):
  1. Builds public/blog/kanazawa-station-guide.html from the site template taken from
     public/blog/japan-travel-packing-guide.html (head, CSS, nav, footer, tracking scripts) plus new body content.
  2. Builds public/kanazawa-pocket.html (offline Pocket Guide), kanazawa-sw.js and kanazawa-pocket.webmanifest
     (cache kanazawa-pocket-v1, network-first; later scripts bump it).
  3. Makes public/images/kanazawa-station-card-680.webp (680x340 title card) for the Travel Essentials card (w59).
  4. Adds one sentence linking to the new page in the Japan guide (marker: kanazawa-station-guide link), right after the
     Hakata Station sentence that w98 adds.
  5. Adds the page to public/sitemap.xml (and moves the Japan guide's lastmod forward, never back).
It does NOT touch public/travel-essentials.html (the card comes from w59) or public/blog.html (station guides have no
blog card; they are listed on Travel Essentials and the Japan hub).
Aborts without writing anything if an expected anchor is missing.
"""
import sys as _s, os as _o; _s.path.insert(0, _o.path.dirname(_o.path.abspath(__file__)))
import os, re, sys, json, html
from urllib.parse import quote

ROOT = os.getcwd()
BLOG = os.path.join(ROOT, "public", "blog")
SITEMAP = os.path.join(ROOT, "public", "sitemap.xml")
TEMPLATE = os.path.join(BLOG, "japan-travel-packing-guide.html")
OSAKA_GUIDE = os.path.join(BLOG, "osaka-station-guide.html")   # source of the Shinkansen tickets box (as w95, w96, w98)
SLUG = "kanazawa-station-guide"
OUT = os.path.join(BLOG, SLUG + ".html")
SITE = "https://www.packsmartapp.com"
URL = "%s/blog/%s" % (SITE, SLUG)
TODAY = "2026-12-01"
READ_MIN = 15   # placeholder only: w69 sets the real read time from the words on the page

TITLE = "Kanazawa Station Guide 2026: Kenrokuen, Higashi Chaya, Loop Bus, Shinkansen & Lockers | PackSmart Blog"
H1 = "Kanazawa Station Guide 2026: Kenrokuen, Higashi Chaya, the Loop Bus, the Shinkansen and Lockers"
DESC = ("Kanazawa Station: the East Exit and the drum gate, lockers, the Loop Bus to Kenrokuen and Higashi Chaya, "
        "Shinkansen times from Tokyo and the rail passes.")
KEYWORDS = ("Kanazawa Station, Kanazawa, Kenrokuen, Kenrokuen opening hours, Higashi Chaya, Kanazawa gold leaf, Kanazawa Loop Bus, "
            "Kanazawa one day pass, Kanazawa Station lockers, Tsuzumi-mon gate, Tokyo to Kanazawa Shinkansen, Kanazawa to Kyoto, "
            "Hokuriku Arch Pass, Omicho Market, Komatsu Airport to Kanazawa, Kanazawa to Shirakawa-go")
CARD_IMG = "kanazawa-station-card-680.webp"

# ---- official sources (docs/research/kanazawa-sources.md), read 1 December 2026. NAMES only (D59: no outbound links).
CHECKED = "Checked 1 December 2026."
_VK = "Kanazawa City Tourism Association: "
SRC = {
    "jrett": "JR East: Hokuriku Shinkansen timetables and train pages for Tokyo, Omiya and Kanazawa (December 2026)",
    "jrwres": "JR West: trains with all reserved seats",
    "jrwtsu": "JR West: changing trains at Tsuruga",
    "jrwarch": "JR West: Hokuriku Arch Pass",
    "jrwkh": "JR West: Kansai-Hokuriku Area Pass",
    "jrwhok": "JR West: Hokuriku Area Pass",
    "jrwoneway": "JR West: HOKURIKU One-way Ticket",
    "jrwlug": "JR West: luggage on the Shinkansen",
    "jrproute": "Japan Rail Pass: where it is valid",
    "jrpveh": "Japan Rail Pass: trains it covers",
    "vkto": _VK + "Getting to Kanazawa",
    "vkshin": _VK + "the Hokuriku Shinkansen",
    "vkaround": _VK + "Getting around Kanazawa",
    "vkbus": _VK + "how to ride the buses",
    "vklight": _VK + "Kanazawa Light-up Bus",
    "vkstation": _VK + "Kanazawa Station and the Tsuzumi-mon gate",
    "vktic": _VK + "Kanazawa Station Tourist Information Center",
    "vkcentral": _VK + "Kanazawa Central Tourist Information Center",
    "vklock": _VK + "coin lockers and luggage storage at Kanazawa Station",
    "vkdeliv": _VK + "same-day baggage delivery (Hands-Free Travel)",
    "vkcash": _VK + "currency exchange",
    "vkwifi": _VK + "free Wi-Fi",
    "vkfaq": _VK + "frequently asked questions",
    "vketi": _VK + "Know before you go (etiquette)",
    "vkwinter": _VK + "Kanazawa in winter",
    "vkemerg": _VK + "in an emergency",
    "vkkenroku": _VK + "Kenrokuen Garden",
    "vkcastle": _VK + "Kanazawa Castle Park",
    "vkhigashi": _VK + "Higashi Chaya District",
    "vkteahouse": _VK + "the Shima and Kaikaro tea houses, and the closing-day chart (as of 28 October 2024)",
    "vkgold": _VK + "gold leaf pages and gold leaf shops",
    "vkomicho": _VK + "Omicho Market",
    "hyaku": "Kanazawa Hyakubangai: station shopping centre information (Japanese)",
    "irish": "IR Ishikawa Railway: Kanazawa Station (Japanese)",
    "prefkenroku": "Ishikawa Prefecture: Kenrokuen opening hours, admission and early opening (Japanese and English)",
    "prefaccess": "Ishikawa Prefecture: access to Kenrokuen",
    "prefnews": "Ishikawa Prefecture: notices on the 2026 yukitsuri, the December bridge repairs and Culture Day (Japanese)",
    "prefcastle": "Ishikawa Prefecture: Kanazawa Castle Park hours, fees and evening openings (Japanese and English)",
    "kenrokuta": "Kenrokuen Tourism Association: access, questions and answers, and the 2026 light-up schedule (Japanese)",
    "goldmuseum": "Kanazawa City: Kanazawa Yasue Gold Leaf Museum",
    "clinic": "Kanazawa City: Kanazawa Area Emergency Clinic (Japanese)",
    "omicho": "Omicho Market (Japanese)",
    "komatsu": "Komatsu Airport: limousine bus to Kanazawa (Japanese) and routes",
    "nohi": "Nohi Bus: the Takayama, Shirakawa-go and Kanazawa line",
    "jnto": "Japan National Tourism Organization (JNTO): Kanazawa",
    "sevenbank": "Seven Bank: ATMs for cards issued overseas",
    "basics": "Japan National Tourism Organization (JNTO): the Japan Visitor Hotline",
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


airalo = block("airalo-japan").replace("airalo-japan", "airalo-kanazawa-station")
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
    ("What are Kenrokuen's opening hours?",
     "Kenrokuen is open every day. From 1 March to 15 October: 7:00 to 18:00, last entry 17:30. From 16 October to the end of February: 8:00 to 17:00, "
     "last entry 16:30 (Ishikawa Prefecture, checked 1 December 2026). Before the paid opening there is a free early-morning entry through the Renchi-mon "
     "and Zuishinzaka gates only, from 6:00 in November to February; you must leave 15 minutes before the paid opening."),
    ("How much does Kenrokuen cost, and when is it free?",
     "Adults (18 and over) 320 yen, children 6 to 17 100 yen; visitors 65 and over enter free with an official ID that shows their age. Entry is also free "
     "on set days: about 7 days in the cherry blossom season (late March to early April), 3 days at the Hyakumangoku Festival in early June, 14 to 16 August, "
     "3 November and 31 December to 3 January. The prefecture announces the exact dates about a week before each."),
    ("How do I get from Kanazawa Station to Kenrokuen?",
     "Leave by the East Exit (the Kenrokuen Exit, with the big wooden drum gate) and take the Kanazawa Loop Bus to the Kenrokuen Garden and Kanazawa Castle "
     "Park stop, about 3 minutes on foot from the garden. The ride is 220 yen. A taxi takes about 10 to 15 minutes; the tourism association gives about "
     "1,800 yen and up."),
    ("How do I get from Kanazawa Station to Higashi Chaya?",
     "Take the Loop Bus (or a Hokutetsu or West JR bus) from the East Exit to the Hashiba-cho stop, then walk about 5 minutes. By taxi it is about 11 "
     "minutes, from about 1,600 yen. From Kenrokuen's Katsurazaka gate it is about a 20-minute walk."),
    ("Does the Kanazawa Loop Bus take Suica or other IC cards?",
     "Yes: the Loop Bus takes cash, Suica, PASMO, ICOCA and other nationwide IC cards, contactless credit cards and the ONE DAY PASS. But Hokutetsu local "
     "buses do not take nationwide IC cards: pay cash, by contactless card or with the ONE DAY PASS. West JR buses take IC cards but not contactless "
     "credit cards."),
    ("Is there a day pass for buses in Kanazawa?",
     "Yes: the ONE DAY PASS, 800 yen for adults and 400 yen for children, valid on the day you use it on the Loop Bus, local buses in the downtown area, "
     "the Shopping Bus and the Flat Bus. It is not sold on the buses: buy it at the Kanazawa Station Tourist Information Center or the Hokutetsu Ekimae "
     "Center at the West Exit bus terminal. The tourism association recommends it if you ride 4 or more times. It is not valid on the Saturday Light-up Bus."),
    ("How long is the Shinkansen from Tokyo to Kanazawa?",
     "About 2 hours 30 minutes on the Kagayaki (2 hours 27 minutes on the first one in JR East's December 2026 timetable); about 3 hours on the Hakutaka, "
     "which stops more. Every seat on the Kagayaki is reserved, so book a seat before you board. The Japan Rail Pass covers both."),
    ("How do I get from Kyoto or Osaka to Kanazawa?",
     "Since 16 March 2024 you change at Tsuruga: the limited express Thunderbird from Kyoto or Osaka to Tsuruga, then the Hokuriku Shinkansen to Kanazawa. "
     "JNTO gives about 2 hours in all; the tourism association gives 2 hours 9 minutes from Osaka. Every Thunderbird seat is reserved. At Tsuruga, put all "
     "your paper tickets into the transfer gate together."),
    ("Where can I leave my luggage at Kanazawa Station?",
     "There are 892 coin lockers in 5 places in the station and its Anto and Rinto shopping areas, 500 to 1,100 yen a day, paid by cash or IC card. "
     "For a bag too big for a locker there is a staffed left luggage counter at the Anto East Entrance, near the JR ticket office. The tourist information "
     "centre in the station can also send your bags to your hotel in Kanazawa the same day."),
    ("How do I get from Kanazawa to Shirakawa-go?",
     "By highway bus from Kanazawa Station, about 1 hour 15 to 25 minutes, 2,900 yen one way. On the timetable from 1 December 2026 every run needs a "
     "reservation; the first bus leaves Kanazawa at 8:10, the last at 16:00, and the last one back leaves Shirakawa-go at 17:30. Nohi Bus warns that delays "
     "of two hours or more can happen (parking queues at Shirakawa-go, heavy snow, road closures)."),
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
    "about": {"@type": "TrainStation", "name": "Kanazawa Station"},
}
ld_crumbs = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
        {"@type": "ListItem", "position": 3, "name": "Kanazawa Station Guide", "item": URL},
    ],
}


def ld(obj):
    return '<script type="application/ld+json">\n%s\n</script>' % json.dumps(obj, ensure_ascii=False)


TOC = [
    ("quick", "Quick answer: Kenrokuen, Higashi Chaya, the bus, lockers"),
    ("layout", "The station: East Exit or West Exit"),
    ("at-the-station", "At the station: information, lockers, bags, cash, Wi-Fi"),
    ("getting-around", "Getting around: the Loop Bus, the day pass, taxis"),
    ("getting-there", "Getting to Kanazawa: Tokyo, Kyoto, Osaka, the passes"),
    ("kenrokuen", "Kenrokuen: hours, tickets, free days, gates"),
    ("castle", "Kanazawa Castle Park"),
    ("higashi-chaya", "Higashi Chaya and gold leaf"),
    ("omicho", "Omicho Market"),
    ("airport", "Komatsu Airport to Kanazawa"),
    ("winter", "Kanazawa in winter"),
    ("help", "Help: emergencies, a night clinic, tourist centres"),
    ("day-trips", "Day trips from Kanazawa"),
    ("save-offline", "The Kanazawa Station Pocket Guide"),
    ("sources", "Sources"),
    ("faq", "FAQ"),
    ("about-this-guide", "About this guide"),
]
TOC_SHORT = {
    "quick": "Quick answer", "layout": "Exits and tracks", "at-the-station": "At the station", "getting-around": "Getting around",
    "getting-there": "Getting there", "kenrokuen": "Kenrokuen", "castle": "Castle", "higashi-chaya": "Higashi Chaya",
    "omicho": "Omicho", "airport": "Airport", "winter": "Winter", "help": "Help", "day-trips": "Day trips",
    "save-offline": "Pocket Guide", "sources": "Sources", "faq": "FAQ", "about-this-guide": "About",
}
TOC_TILES = [
    ("quick", "&#9889;", "Quick answer", "Sights, bus, lockers"),
    ("kenrokuen", "&#127795;", "Kenrokuen", "Hours, tickets, free days"),
    ("higashi-chaya", "&#10024;", "Higashi Chaya", "Tea houses, gold leaf"),
    ("getting-around", "&#128652;", "Getting around", "Loop Bus, day pass"),
    ("at-the-station", "&#129523;", "At the station", "Lockers, bags, cash"),
    ("getting-there", "&#128644;", "Getting there", "Tokyo, Kyoto, passes"),
    ("layout", "&#129517;", "Exits and tracks", "East or West?"),
    ("save-offline", "&#128242;", "Pocket Guide", "No app, works offline"),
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

WARN_CSS = """<style>
.ps-warn{background:#FDECEF;border:2px solid #E94560;border-radius:14px;padding:16px 18px;margin:20px 0;line-height:1.55}
.ps-warn strong.h{display:block;font-size:1.12rem;color:#a3243b;margin:0 0 6px}
.ps-warn p{margin:0 0 8px}
.ps-warn p:last-child{margin:0}
</style>"""

QUICK = """<div class="ps-card" id="quick">
<h2>Quick answer: Kanazawa Station</h2>
<ul>
<li><strong>Two exits:</strong> the <strong>East Exit</strong> (the Kenrokuen Exit, under the big wooden drum gate) for the sights, the Loop Bus and the taxis to the historic areas; the <strong>West Exit</strong> (the Kanazawa Port Exit) for the Komatsu Airport bus.</li>
<li><strong>Kenrokuen:</strong> Loop Bus from the East Exit to the Kenrokuen Garden and Kanazawa Castle Park stop, about 3 minutes on foot. Open every day; from 16 October to the end of February <strong>8:00 to 17:00, last entry 16:30</strong>. Adults 320 yen. Free early-morning entry by two gates.</li>
<li><strong>Higashi Chaya:</strong> Loop Bus to Hashiba-cho, about 5 minutes on foot. Kanazawa makes over 99% of Japan&rsquo;s gold leaf.</li>
<li><strong>Loop Bus:</strong> 220 yen a ride; cash, IC cards (Suica, ICOCA), contactless cards, or the <strong>ONE DAY PASS</strong> (800 yen). <strong>Hokutetsu local buses do not take IC cards.</strong></li>
<li><strong>Trains:</strong> Tokyo about 2 hours 30 minutes on the Kagayaki (all seats reserved). Kyoto and Osaka: change at Tsuruga, about 2 hours in all.</li>
<li><strong>Bags:</strong> 892 coin lockers, 500 to 1,100 yen a day; a staffed counter for big bags; same-day delivery to your hotel from the tourist information centre (8:30 to 20:00).</li>
</ul>
</div>"""

LAYOUT = """<h2 id="layout">The station: East Exit or West Exit</h2>
<p>Kanazawa Station has two sides. The tourism association calls them the <strong>Kenrokuen Exit (East Exit)</strong> and the <strong>Kanazawa Port Exit (West Exit)</strong>. The shopping areas Anto, Anto West and Rinto (Kanazawa Hyakubangai) sit in and beside the station.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Exit</th><th>What is there</th><th>Go this way for</th></tr></thead>
<tbody>
<tr><td><strong>East Exit</strong> (Kenrokuen Exit)</td><td>The Tsuzumi-mon drum gate and the glass Motenashi Dome; the East Exit bus terminal (the Loop Bus, Hokutetsu city buses, the Saturday Light-up Bus); a covered taxi stand to the right as you come out</td><td>Kenrokuen, the castle, Higashi Chaya, Omicho Market and the other sights</td></tr>
<tr><td><strong>West Exit</strong> (Kanazawa Port Exit)</td><td>The West Exit bus terminal with the Hokutetsu Ekimae Center (it sells the ONE DAY PASS); the Komatsu Airport bus (stand 3); a taxi stand</td><td>The airport bus, the prefectural government office, the port cruise terminal, the Ono and Kanaiwa districts</td></tr>
</tbody></table></div>
<h3>The drum gate and the dome</h3>
<ul>
<li>The <strong>Tsuzumi-mon</strong> gate, 13.7 metres tall, is shaped like the tsuzumi hand drums of Kanazawa&rsquo;s Noh theatre. The <strong>Motenashi Dome</strong> behind it stands for &ldquo;offering an umbrella to travelers&rdquo; in a city known for rain and snow.</li>
<li>From sunset to midnight the gate is lit. Every hour, on the hour, for 2 minutes, it shows one of the five traditional Kaga colours, a different one each weekday; on weekends and holidays all five colours, 2 minutes each.</li>
<li>Step-free: tactile paving, step-free routes inside, a wheelchair-accessible lift and an accessible toilet.</li>
</ul>
<h3>Tracks and lines</h3>
<ul>
<li><strong>Hokuriku Shinkansen:</strong> on JR East&rsquo;s December 2026 train pages, trains from Tokyo arrive on <strong>tracks 13 and 14</strong>, and trains to Tokyo leave from <strong>tracks 11 and 12</strong>. Tracks can change: follow the departure boards.</li>
<li><strong>IR Ishikawa Railway</strong> (the former JR line): west to Komatsu, Kaga-Onsen and Daishoji, east to Tsubata. Its ticket window is open 7:00 to 20:00. Adult fares from Kanazawa include Komatsu 580 yen and Kaga-Onsen 880 yen (from 16 March 2026).</li>
<li><strong>Hokuriku Railroad Asanogawa Line:</strong> its own Kanazawa station is next to the JR station.</li>
<li><strong>Not confirmed:</strong> JR West publishes no English station map for Kanazawa and its station pages could not be read, so the JR ticket office hours, JR lost property and the exact layout inside are not on this page. Ask at the tourist information centre (below) or a JR ticket gate.</li>
</ul>
""" + sources(["vkstation", "vkaround", "jrett", "irish", "hyaku"], "Tracks can change: follow the boards on the day.")

STATION = """<h2 id="at-the-station">At the station: information, lockers, bags, cash, Wi-Fi</h2>

<h3>Tourist information</h3>
<ul>
<li><strong>Kanazawa Station Tourist Information Center:</strong> inside JR Kanazawa Station, <strong>8:30 to 20:00, every day of the year</strong>, <a href="tel:+81762326200">076-232-6200</a>. Help in English, city maps and leaflets in several languages, Wi-Fi. It covers the city&rsquo;s sights, transport, shops, hotels and restaurants, and how to reach Kaga, Noto, Takayama, Shirakawa-go, Tokyo and Kyoto.</li>
<li>It sells the <strong>ONE DAY PASS</strong> for the buses, arranges <strong>same-day delivery of your bags</strong> to your hotel (below), and in snow lends <strong>free rubber boots</strong> (see Winter).</li>
<li>Its exact place inside the station was not on the pages we could read: follow the signs, or ask station staff.</li>
<li><strong>In town:</strong> the Kanazawa Central Tourist Information Center, 4-1 Minami-cho, near Oyama Jinja Shrine, 10:00 to 21:00 every day, <a href="tel:+81762545020">076-254-5020</a>.</li>
</ul>

<h3>Coin lockers</h3>
<p>The tourism association counts <strong>892 coin lockers in 5 places</strong> in the station and the Anto and Rinto shopping areas:</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Lockers</th><th>Where</th><th>Open</th><th>How many</th></tr></thead>
<tbody>
<tr><td><strong>A</strong></td><td>Anto East Entrance, next to the left luggage counter</td><td>24 hours</td><td>88</td></tr>
<tr><td><strong>B</strong></td><td>Anto West Entrance</td><td>24 hours</td><td>369</td></tr>
<tr><td><strong>C</strong></td><td>South side of Anto (East&ndash;West Pedestrian Passage)</td><td>24 hours</td><td>344</td></tr>
<tr><td><strong>D</strong></td><td>Inside Anto, next to Yamato Transport</td><td>8:30 to 22:00</td><td>36</td></tr>
<tr><td><strong>F</strong></td><td>Inside Rinto, next to Nippon Travel Agency</td><td>5:30 to 22:00</td><td>55</td></tr>
</tbody></table></div>
<ul>
<li><strong>Per day:</strong> small 500 yen, medium 700 yen, large 1,000 yen, extra large 1,100 yen. Pay with cash or a transport IC card such as Suica or ICOCA.</li>
<li><strong>Too big for a locker, or all full?</strong> The staffed <strong>left luggage counter</strong> at the Anto East Entrance, near the JR ticket office, takes suitcases, bicycles, golf bags, ski equipment, pushchairs and wheelchairs: 600 yen a day for an item that fits a locker, 1,200 yen for an oversized one. No reservations. It opens at 9:30; the tourism association says it closes at 19:00, the station shopping centre says 19:30, so plan for 19:00.</li>
<li><strong>Storage you book ahead:</strong> at Nippon Travel Agency Tis Kanazawa (inside Rinto), 10:00 to 17:00 (last pick-up 16:30), closed Thursdays, 1,000 yen an item, reservation and online payment required.</li>
</ul>

<h3>Same-day delivery to your hotel</h3>
<ol>
<li>Buy a baggage delivery ticket at the counter of the <strong>Kanazawa Station Tourist Information Center</strong> (credit cards, transport IC cards and e-money accepted).</li>
<li>Fill in the form and leave your bags at the <strong>Hands-Free Travel counter</strong>, on the left of the same counter.</li>
<li>Collect them at your hotel the same day. No reservation is needed.</li>
</ol>
<ul>
<li>It delivers to hotels and ryokan in Kanazawa City, and to the Noto area, the Kaga hot springs and hotels and inns in Awara City (Fukui). Not to places without a front desk, such as a whole rented house. No valuables, fragile items or food.</li>
<li>You cannot choose a delivery time, and the last time to hand bags in depends on where they go: ask at the counter (8:30 to 20:00, <a href="tel:+81762326200">076-232-6200</a>). The price was not on the page. The service can be cancelled without notice when snow or events block the roads.</li>
</ul>

<h3>Cash and ATMs</h3>
<p>The station shopping centre lists ATMs in three places. For cards issued abroad, use <strong>Seven Bank</strong> or <strong>Japan Post Bank</strong>; Seven Bank takes Visa, Mastercard, UnionPay, American Express, JCB, Discover and Diners Club cards, though some cards may not work.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Where</th><th>ATM</th><th>Hours</th></tr></thead>
<tbody>
<tr><td><strong>Anto West</strong>, in the 7-Eleven Heart-in</td><td>Seven Bank</td><td>5:00 to 1:30 (25:30)</td></tr>
<tr><td><strong>Anto</strong></td><td>Seven Bank</td><td>7:00 to 22:00</td></tr>
<tr><td><strong>Anto</strong>, next to the Kanazawa Station post office</td><td>Japan Post Bank</td><td>8:00 to 21:00</td></tr>
<tr><td><strong>Rinto</strong>, in the souvenir corner</td><td>Seven Bank</td><td>7:00 to 21:00</td></tr>
</tbody></table></div>
<ul>
<li>Anto also has Hokkoku Bank, Hokuriku Bank, Kanazawa Shinkin, JA Bank and Hokuriku Rokin ATMs.</li>
<li><strong>Currency exchange:</strong> Travelex, at Nippon Travel Agency Tis Kanazawa, facing the concourse.</li>
</ul>

<h3>Wi-Fi and getting online</h3>
<ul>
<li><strong>In the station shopping centre:</strong> free Wi-Fi, SSID <strong>100bangai_Free</strong> (you register first).</li>
<li><strong>Around town:</strong> &ldquo;Kanazawa-Free Wi-Fi&rdquo; at the main sights (registration required); the &ldquo;Japan Wi-Fi auto-connect&rdquo; app connects to it automatically. The tourist information centre has Wi-Fi too.</li>
<li><strong>SIM cards near the station</strong> (tourism association): Familymart Kanazawa Refare, Lawson Kanazawa Station Kanazawa Port Exit, and Travelex at Tis Kanazawa.</li>
<li><strong>eSIM:</strong> set it up on your phone before the trip and switch it on when you need it. It needs an eSIM-ready, unlocked phone.</li>
</ul>
"""
STATION2 = """
<h3>Toilets, families, wheelchairs</h3>
<ul>
<li><strong>Multi-purpose toilets:</strong> in Anto, Anto West 3F and Rinto. <strong>Nursing rooms:</strong> Anto, Rinto, and Anto West 2F (women only).</li>
<li><strong>Wheelchairs</strong> are lent at the information counters in Anto (8:30 to 20:00) and Rinto (10:00 to 20:00).</li>
<li><strong>Smoking:</strong> not inside. Outdoor smoking areas at the West Exit, and at the East Exit opposite the Ishikawa Ongakudo concert hall.</li>
<li><strong>Shops</strong> are open 8:30 to 20:00 and restaurants 11:00 to 22:00 (some differ). Anto has a post office and a Yamato parcel counter.</li>
</ul>

<h3>Lost something?</h3>
<ul>
<li><strong>In the shopping areas:</strong> the Kanazawa Hyakubangai lost property centre, <a href="tel:+81762603710">076-260-3710</a>.</li>
<li><strong>On a JR train or in the JR station:</strong> JR West&rsquo;s station pages could not be read, so we have no number. Ask at a JR ticket gate, or at the tourist information centre (<a href="tel:+81762326200">076-232-6200</a>).</li>
<li><strong>IR Ishikawa Railway:</strong> Kanazawa station, <a href="tel:+81570055521">0570-055-521</a>, 9:30 to 17:00.</li>
</ul>
""" + sources(["vktic", "vkcentral", "vklock", "vkdeliv", "vkfaq", "hyaku", "vkcash", "vkwifi", "sevenbank", "irish", "vkwinter"], "Hours change, so check on the day.")

AROUND = """<h2 id="getting-around">Getting around: the Loop Bus, the day pass, taxis</h2>
<p>The tourism association says almost all the main sights are within a 2-kilometre radius of Kanazawa Castle. The easy way round is the <strong>Kanazawa Loop Bus</strong> from the station&rsquo;s East Exit; the Kenrokuen Tourism Association gives its stand as <strong>number 6</strong>.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Loop Bus</th><th>Which way round</th><th>How often</th></tr></thead>
<tbody>
<tr><td><strong>Right Loop (RL)</strong>, usually red</td><td>East Gate, Omicho Market, Higashi Chaya, Kenrokuen and the castle, the 21st Century Museum, Nagamachi, Oyama Jinja Shrine, Omicho Market, back to the station</td><td>Every 15 minutes, 8:30 to 18:00</td></tr>
<tr><td><strong>Left Loop (LL)</strong>, usually green</td><td>The other way round, via Katamachi and Nishi Chaya</td><td>Every 20 minutes, 8:38 to 17:58 (another page says about 8:30 to 18:00)</td></tr>
</tbody></table></div>
<ul>
<li><strong>Fare:</strong> 220 yen for adults, 110 yen for children, per ride. Pay with cash, a nationwide IC card (Suica, PASMO, ICOCA and others), a contactless credit card, or the ONE DAY PASS.</li>
<li>Check the route code, <strong>RL or LL</strong>, on the front of the bus. Get on at the rear door and off at the front, paying as you leave. With cash, take a numbered ticket as you board and put the exact fare and the ticket in the fare box; the machine changes 1,000-yen notes but not 5,000 or 10,000-yen notes. With a contactless card, tap when you get on <strong>and</strong> when you get off.</li>
<li>First and last buses were not confirmed by the operator, Hokutetsu, whose site could not be read.</li>
</ul>

<h3>Which stop for which sight</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Going to</th><th>Get off at</th><th>Then</th></tr></thead>
<tbody>
<tr><td><strong>Kenrokuen</strong> and <strong>Kanazawa Castle Park</strong></td><td>Kenrokuen Garden &middot; Kanazawa Castle Park</td><td>About 3 minutes on foot to the garden, 5 to the castle park</td></tr>
<tr><td><strong>Higashi Chaya</strong> and the Gold Leaf Museum</td><td>Hashiba-cho</td><td>About 5 minutes on foot (3 to 4 to the museum)</td></tr>
<tr><td><strong>Omicho Market</strong></td><td>Musashigatsuji &middot; Omicho Market</td><td>1 minute on foot</td></tr>
<tr><td>Central Tourist Information Center</td><td>Minami-cho &middot; Oyama Jinja Shrine (RL13 or LL2)</td><td>About 3 minutes on foot</td></tr>
</tbody></table></div>

<h3>The ONE DAY PASS and IC cards</h3>
<ul>
<li><strong>ONE DAY PASS:</strong> 800 yen for adults, 400 yen for children, valid only on the day you use it. It covers the Loop Bus, local buses in the downtown area (Hokuriku Railroad group and West JR Bus), the Shopping Bus, the Flat Bus and set sections of the Asanogawa and Ishikawa railway lines, and gives discounts at 27 sights. The tourism association suggests it if you ride 4 or more times.</li>
<li><strong>Where to buy it:</strong> the Kanazawa Station Tourist Information Center, the Hokutetsu Ekimae Center at the West Exit bus terminal, Hokutetsu&rsquo;s service centres and major hotels. <strong>Not sold on the bus.</strong> There is also a web ticket (&ldquo;Norimasshi Kanazawa&rdquo;) you show the driver when you get off.</li>
<li><strong>IC cards:</strong> the official line is that nationwide IC cards such as Suica, PASMO and ICOCA <strong>cannot be used on Hokutetsu local buses</strong>: there, pay cash, by contactless card or with the ONE DAY PASS. The Loop Bus does take IC cards.</li>
<li><strong>West JR Bus</strong> (bright blue): IC cards, cash and the Japan Rail Pass, the JR-WEST RAIL PASS and the Kansai-Hokuriku Area Pass are accepted, but <strong>not contactless credit cards</strong>; the Hokuriku Arch Pass is not valid on it.</li>
</ul>

<h3>Taxis and walking</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>From the station to</th><th>Taxi, about</th><th>On foot</th></tr></thead>
<tbody>
<tr><td><strong>Omicho Market</strong></td><td>7 min, from 800 yen</td><td>About 15 min</td></tr>
<tr><td><strong>Higashi Chaya</strong></td><td>11 min, from 1,600 yen</td><td>&ndash;</td></tr>
<tr><td><strong>Kenrokuen</strong></td><td>10 to 15 min, from 1,800 yen</td><td>&ndash;</td></tr>
</tbody></table></div>
<ul>
<li>Taxis for the historic areas: the covered stand to the right of the East Exit. Late-night and early-morning rides cost extra.</li>
<li>On foot: Omicho Market to the castle&rsquo;s Otemon Gate about 9 minutes; Kenrokuen&rsquo;s Katsurazaka gate to Higashi Chaya about 20 minutes.</li>
</ul>

<h3>Saturday evenings: the Light-up Bus</h3>
<ul>
<li>From April 2026 to March 2027 the <strong>Kanazawa Light-up Bus</strong> runs <strong>every Saturday</strong> (none in January 2027). It leaves stand <strong>7</strong> of the East Exit bus terminal every 20 minutes from 19:00 to 21:40, by Musashigatsuji (Omicho), Owari-cho, Hashiba-cho and Kenrokuen and the castle (Ishikawa-mon) to Korinbo and back. Buses after 21:00 end at the station; the last one arrives at 22:25.</li>
<li>300 yen a ride (child 150), or an unlimited-ride pass for 600 yen (child 300), not sold on the bus. <strong>The ONE DAY PASS is not valid on it.</strong></li>
</ul>
""" + sources(["vkaround", "vkbus", "vklight", "kenrokuta", "omicho", "prefaccess", "vkcentral"], "Fares and times change, so check before you ride.")

THERE = """<h2 id="getting-there">Getting to Kanazawa: Tokyo, Kyoto, Osaka, the passes</h2>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>From</th><th>How</th><th>About</th></tr></thead>
<tbody>
<tr><td><strong>Tokyo</strong></td><td>Hokuriku Shinkansen, direct: the <strong>Kagayaki</strong> (fewer stops, all seats reserved) or the <strong>Hakutaka</strong> (more stops, some non-reserved cars)</td><td>2 h 30 min (Kagayaki 501: 2 h 27 min); Hakutaka 551: 3 h 4 min</td></tr>
<tr><td><strong>Osaka</strong></td><td>Limited express <strong>Thunderbird</strong> to Tsuruga, then the Hokuriku Shinkansen</td><td>2 h 9 min (tourism association); legs of 1 h 20 min and 40 min</td></tr>
<tr><td><strong>Kyoto</strong></td><td>Thunderbird to Tsuruga, then the Hokuriku Shinkansen</td><td>About 2 h (JNTO); the tourism association gives 45 min to Tsuruga, then 40 min or 1 h on the Shinkansen</td></tr>
<tr><td><strong>Nagoya</strong></td><td>Shinkansen to Maibara, limited express <strong>Shirasagi</strong> to Tsuruga, then the Hokuriku Shinkansen</td><td>30 min + 2 h + 40 min</td></tr>
<tr><td><strong>Express bus</strong></td><td>From Osaka, Kyoto or Nagoya</td><td>6 h, 4 h 30 min and 3 h 50 min</td></tr>
</tbody></table></div>

<h3>Tokyo and Kanazawa: first and last trains</h3>
<p>From JR East&rsquo;s weekday timetable for December 2026. Some trains run only on marked days, and weekends can differ: check your train.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Train</th><th>Leaves</th><th>Arrives</th></tr></thead>
<tbody>
<tr><td><strong>First to Kanazawa</strong> (Kagayaki 501)</td><td>Tokyo 6:16 (track 22)</td><td>Kanazawa 8:43 (track 13)</td></tr>
<tr><td><strong>Last to Kanazawa</strong> (Kagayaki 519)</td><td>Tokyo 21:04 (track 22)</td><td>Kanazawa 23:30 (track 14)</td></tr>
<tr><td><strong>First to Tokyo</strong> (Kagayaki 500)</td><td>Kanazawa 6:02 (track 11)</td><td>Tokyo 8:29</td></tr>
<tr><td><strong>First Hakutaka to Tokyo</strong> (552)</td><td>Kanazawa 6:16 (track 12)</td><td>&ndash;</td></tr>
<tr><td><strong>Last Hakutaka to Tokyo</strong> (578)</td><td>Kanazawa 20:20 (track 12)</td><td>Tokyo 23:24</td></tr>
<tr><td><strong>Last to Tokyo</strong> (Kagayaki 518)</td><td>Kanazawa 21:03 (track 12)</td><td>Tokyo 23:32</td></tr>
</tbody></table></div>
<ul>
<li><strong>Reserve a seat on the Kagayaki:</strong> JR West lists it, the Thunderbird and the Shirasagi among trains with all seats reserved: &ldquo;ensure you book your seats before boarding the train.&rdquo; The Hakutaka has some non-reserved cars.</li>
<li>The Kagayaki stops at Ueno, Omiya, Nagano and Toyama between Tokyo and Kanazawa; some go on to Tsuruga. Asama trains end at Nagano and do not reach Kanazawa.</li>
<li><strong>Going on to Hakuba?</strong> Change at Nagano for the bus to the ski resorts: our <a href="/blog/hakuba?src=art_kanazawa">Hakuba guide</a> has the bus, the shuttles and the lift passes.</li>
<li><strong>Coming from the airports:</strong> Narita to Tokyo Station 50 minutes to 1 hour, Haneda to Tokyo Station about 30 minutes (tourism association). Our <a href="/blog/tokyo-station-guide">Tokyo Station guide</a> has the station.</li>
</ul>

<h3>Kyoto and Osaka: the change at Tsuruga</h3>
<ul>
<li>&ldquo;From 16th of March 2024, passengers who go to Kyoto/Osaka from Kanazawa and vice versa, need to change trains at Tsuruga&rdquo;: the Hokuriku Shinkansen between Kanazawa and Tsuruga, and the <strong>Thunderbird</strong> (reservation needed) or a local train between Tsuruga and Kyoto or Osaka.</li>
<li><strong>At Tsuruga</strong> there is a transfer gate between the Shinkansen and the limited express. With paper tickets, put <strong>all your tickets into the gate at the same time</strong> (4 or more tickets: see the station staff). With an IC card or a mobile pass, touch to pass (not for some sections). Tickets bought from the train crew cannot go through the automatic gate: see the staff.</li>
<li><strong>Not confirmed:</strong> the Thunderbird timetable, the connection times at Tsuruga and the last train from Kanazawa to Kyoto or Osaka, because JR West&rsquo;s timetable pages could not be read. Ask at a JR ticket office or the tourist information centre before you rely on a late train.</li>
<li>Our <a href="/blog/kyoto-station-guide">Kyoto Station guide</a> and <a href="/blog/osaka-station-guide">Shin-Osaka and Osaka Station guide</a> cover the other end.</li>
</ul>

<h3>Rail passes and the one-way ticket</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Pass</th><th>Price</th><th>For Kanazawa</th></tr></thead>
<tbody>
<tr><td><strong>Japan Rail Pass</strong></td><td>See our Japan guide</td><td>Covers the Kagayaki and the Hakutaka (GranClass costs extra) and local JR Bus lines; not JR Bus express routes. IR Ishikawa Railway only for the whole Kanazawa to Tsubata section, without getting off on the way.</td></tr>
<tr><td><strong>Hokuriku Arch Pass</strong> (7 days)</td><td>35,000 yen, child 17,500 yen</td><td>Reserved seats on the Hokuriku Shinkansen between Tsuruga and Tokyo and on limited expresses such as the Thunderbird and the Haruka. <strong>Not</strong> the Tokaido or Sanyo Shinkansen.</td></tr>
<tr><td><strong>Kansai-Hokuriku Area Pass</strong> (7 days)</td><td>19,000 yen, child 9,500 yen</td><td>Reserved seats on the Hokuriku Shinkansen between Tsuruga and Joetsu-Myoko and on the Thunderbird; <strong>not</strong> on to Tokyo, not the Tokaido Shinkansen.</td></tr>
<tr><td><strong>Hokuriku Area Pass</strong> (4 days)</td><td>7,000 yen, child 3,500 yen</td><td>Only within Toyama, Ishikawa and Fukui: non-reserved seats on the Hokuriku Shinkansen between Tsuruga and Kurobe-Unazukionsen, so not on all-reserved trains such as the Kagayaki.</td></tr>
<tr><td><strong>HOKURIKU One-way Ticket</strong></td><td>Osaka to Kanazawa 8,000 yen; Kyoto to Kanazawa 6,500 yen (child half)</td><td>One trip: the Thunderbird plus the Hokuriku Shinkansen.</td></tr>
</tbody></table></div>
<ul>
<li>The Hokuriku Arch Pass and the one-way ticket are for visitors with a passport issued by a foreign government, entering Japan as a &ldquo;Temporary Visitor&rdquo;; Japanese nationals cannot use them. The Arch Pass is sold online from one month before you travel, its price depends on the date you buy it, and Green Car and GranClass need separate tickets.</li>
<li><strong>Normal fares</strong> (without a pass) between Tokyo or Osaka and Kanazawa were not on the pages we read: ask at a JR ticket office, or check a reserved-seat ticket machine.</li>
<li><strong>Very large suitcases:</strong> JR West&rsquo;s reservation rule for bags of 160 to 250 cm is published for the Tokaido, Sanyo, Kyushu and Nishi Kyushu Shinkansen; its page does not mention the Hokuriku Shinkansen. Ask at a JR ticket office before you travel with one.</li>
</ul>
""" + sources(["jrett", "vkto", "vkshin", "jnto", "jrwres", "jrwtsu", "jrproute", "jrpveh", "jrwarch", "jrwkh", "jrwhok", "jrwoneway", "vkbus", "jrwlug"], "Times were read for one month's weekday timetable: check yours.")

KENROKUEN = """<h2 id="kenrokuen">Kenrokuen: hours, tickets, free days, gates</h2>
<p>Kenrokuen is Kanazawa&rsquo;s great garden, 11.4 hectares beside the castle. Its name means &ldquo;having six factors&rdquo;: spaciousness, tranquillity, artifice, antiquity, water and magnificent views. It is run by Ishikawa Prefecture, whose Japanese page has the most detail; the times below come from it.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Dates</th><th>Open</th><th>Last entry</th></tr></thead>
<tbody>
<tr><td><strong>1 March to 15 October</strong></td><td>7:00 to 18:00</td><td>17:30</td></tr>
<tr><td><strong>16 October to the end of February</strong></td><td>8:00 to 17:00</td><td>16:30</td></tr>
</tbody></table></div>
<ul>
<li><strong>Open every day of the year.</strong> Evening openings in the cherry blossom and autumn leaf seasons are announced on the prefecture&rsquo;s news page.</li>
<li>The paths are gravel, and some are slippery.</li>
</ul>

<h3>Tickets</h3>
<ul>
<li><strong>Adults (18 and over) 320 yen, children (6 to 17) 100 yen.</strong> Groups of 30 or more: 250 and 80 yen.</li>
<li><strong>Free:</strong> visitors 65 and over, with an official ID that shows their age (the Japanese page accepts a copy; the English page asks for a passport); disabled visitors with a certificate, and one carer.</li>
<li><strong>Kenrokuen+1 ticket:</strong> 500 yen, for the garden and one more cultural facility.</li>
<li><strong>Paying:</strong> the Japanese page lists cash, credit cards (JCB, Visa, Mastercard, American Express, Diners, UnionPay), transport IC cards (Suica, ICOCA, PASMO and others) and e-money at the ticket window. The English page still says cash only, so carry some cash.</li>
</ul>

<h3>Free days</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>When</th><th>Free entry</th></tr></thead>
<tbody>
<tr><td><strong>Cherry blossom season</strong></td><td>Late March to early April, about 7 days</td></tr>
<tr><td><strong>Hyakumangoku Festival</strong></td><td>Early June, 3 days</td></tr>
<tr><td><strong>Obon</strong></td><td>14 to 16 August</td></tr>
<tr><td><strong>Culture Day</strong></td><td>3 November</td></tr>
<tr><td><strong>New Year</strong></td><td>31 December to 3 January (4 days)</td></tr>
</tbody></table></div>
<ul>
<li>The prefecture posts the details about a week before each. The New Year 2026/27 notice was not up yet on 1 December 2026.</li>
<li>Ishikawa residents enter free on Saturdays and Sundays with ID.</li>
</ul>

<h3>Free early-morning entry</h3>
<p>Before the paid opening, the garden opens free, but only through the <strong>Renchi-mon</strong> and <strong>Zuishinzaka</strong> entrances, and you must leave 15 minutes before the paid opening.</p>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Dates</th><th>Free early entry</th><th>Last entry</th></tr></thead>
<tbody>
<tr><td><strong>1 to 31 March</strong></td><td>5:00 to 6:45</td><td>6:30</td></tr>
<tr><td><strong>1 April to 31 August</strong></td><td>4:00 to 6:45</td><td>6:30</td></tr>
<tr><td><strong>1 September to 15 October</strong></td><td>5:00 to 6:45</td><td>6:30</td></tr>
<tr><td><strong>16 to 31 October</strong></td><td>5:00 to 7:45</td><td>7:30</td></tr>
<tr><td><strong>1 November to the end of February</strong></td><td>6:00 to 7:45</td><td>7:30</td></tr>
</tbody></table></div>

<h3>Gates and bus stops</h3>
<ul>
<li><strong>Katsurazaka gate</strong> (with the castle&rsquo;s Ishikawa-mon gate across the road): bus stop &ldquo;Kenroku-en shita&rdquo;. The Loop Bus stop &ldquo;Kenrokuen Garden &middot; Kanazawa Castle Park&rdquo; is about 3 minutes on foot.</li>
<li><strong>Mayumi-zaka gate:</strong> bus stop &ldquo;Hirosaka&rdquo; (also the castle&rsquo;s Imori-zaka gate).</li>
<li><strong>Kodatsuno gate:</strong> bus stop &ldquo;Dewa-machi&rdquo;.</li>
<li><strong>Free wheelchairs</strong> at the Katsura-zaka, Renchi-mon, Kodatsuno and Zuishinzaka entrances. Garden office: <a href="tel:+81762343800">076-234-3800</a>.</li>
</ul>

<h3>Winter: yukitsuri and the February light-up</h3>
<ul>
<li><strong>Yukitsuri</strong>, the rope cones that hold the branches up under snow: in 2026 the work began on 1 November with the Karasaki pine (5 poles, about 800 ropes) and is planned to end in mid-December, about 4,000 kg of straw rope in all. Visit between 1 November and mid-December and you may see the ropes going up. They stay until early March (the tourism association&rsquo;s FAQ) or mid-March (its winter guide).</li>
<li><strong>Winter light-up 2027</strong> (Kenrokuen Tourism Association, provisional, may change without notice): <strong>6 to 10 February, 13, 20 and 27 February 2027</strong>.</li>
<li><strong>December 2026 works:</strong> the old wooden bridge beside the Asahi-zakura cherry tree is being repaired from 1 to 25 December; it is closed from 9 to 21 December and a temporary bridge is put up. Dates may shift.</li>
<li><strong>Shigure-tei</strong> tea house in the garden: 9:00 to 16:30 (last entry 16:00), closed 29 December to 3 January.</li>
</ul>

<h3>Rules</h3>
<ul>
<li>No smoking, no pets, no bicycles or motorbikes. No picnics on mats: eat at the tea houses.</li>
<li>Filming, events and similar activities in the park need permission in advance.</li>
</ul>
""" + sources(["prefkenroku", "prefaccess", "prefnews", "kenrokuta", "vkkenroku", "vkfaq", "vkwinter"], "Free days and light-up dates are announced shortly before: check on the day.")

CASTLE = """<h2 id="castle">Kanazawa Castle Park</h2>
<p>The castle park is across the road from Kenrokuen. <strong>The park itself is free</strong>; three rebuilt buildings charge.</p>
<ul>
<li><strong>Park grounds:</strong> 1 March to 15 October 7:00 to 18:00; 16 October to the end of February 8:00 to 17:00. No closing days. Early opening from 6:00 in November to February (4:00 from April to August, 5:00 in March and September to October).</li>
<li><strong>Paid buildings</strong> (Hishi-yagura, Gojikken-nagaya, Hashizume-mon Tsuzuki-yagura): every day 9:00 to 16:30 (last entry 16:00). Adults 320 yen, children (6 to 17) 100 yen, over 65s free with government ID; the Kenrokuen+1 ticket is 500 yen. Cash, e-money or credit card.</li>
<li><strong>Gates:</strong> the Kahoku-mon and Nezumita-mon gates, 9:00 to 16:30, free. The Gyokusen-an rest house: 9:00 to 12:00 and 13:00 to 16:30 (last entry 16:00), closed 29 December to 3 January.</li>
<li><strong>Evening openings:</strong> every Saturday, and in busy seasons such as the cherry blossoms, from sunset to 21:00 (last entry 20:45), free, by the Ishikawa-mon, Nezumita-mon and Gyokusen&rsquo;inmaru entrances. The outer stone walls and the Ishikawa-mon and Nezumita-mon gates are lit every day from sunset to 22:00.</li>
<li>The <strong>Ishikawa-mon</strong> gate (rebuilt in 1788) and the <strong>Sanjikken Nagaya</strong> (1858) are important cultural assets; the Gyokusen&rsquo;inmaru Garden was rebuilt in 2015.</li>
<li><strong>Getting there:</strong> about 5 minutes on foot from the Kenrokuen Garden &middot; Kanazawa Castle Park bus stop; about 9 minutes on foot from Omicho Market to the Otemon Gate.</li>
</ul>
""" + sources(["prefcastle", "vkcastle", "kenrokuta", "vkaround"], "Evening opening dates change: check the prefecture's calendar.")

HIGASHI = """<h2 id="higashi-chaya">Higashi Chaya and gold leaf</h2>
<p>In 1820 Kanazawa&rsquo;s geisha houses were moved to three districts away from the centre. <strong>Higashi Chaya</strong> is the largest, and the tourism association calls it one of the city&rsquo;s largest geisha districts. Its tea houses (chaya) have a fine lattice, <em>kimusuko</em>, on the ground floor and Japanese-style guest rooms upstairs. The district is a designated cultural asset, like Kazue-machi in Kanazawa and Gion in Kyoto, and the banks of the Asano River are 3 minutes away on foot.</p>
<h3>Getting there</h3>
<ul>
<li><strong>Bus:</strong> the Loop Bus, a Hokutetsu bus or a West JR bus from the East Exit to <strong>Hashiba-cho</strong>, then about 5 minutes on foot. Or the Flat Bus (Zaimoku route) to Asanogawa Ohashi, about 5 minutes on foot.</li>
<li><strong>Taxi:</strong> about 11 minutes from the station, from about 1,600 yen. <strong>On foot</strong> from Kenrokuen&rsquo;s Katsurazaka gate: about 20 minutes.</li>
<li>Allow about 60 minutes. It is a street, so it has no opening hours; each shop keeps its own. In the evening, gas lamps light the lanes.</li>
</ul>
<h3>Tea houses you can visit</h3>
<div class="ps-scroll"><table class="checklist-table">
<thead><tr><th>Tea house</th><th>Open</th><th>Entry</th></tr></thead>
<tbody>
<tr><td><strong>Shima</strong>: built with the district in 1820, an important cultural asset</td><td>9:30 to 17:30 (March to November), 9:30 to 17:00 (December to February), every day</td><td>Adults 500 yen, 16 and under 300 yen; tea extra. About 15 minutes</td></tr>
<tr><td><strong>Kaikaro</strong>: a refurbished tea house more than 200 years old</td><td>10:00 to 17:00; no fixed closing days (the tourism association&rsquo;s chart, dated October 2024, says it may close on Tuesdays)</td><td>Adults 750 yen, 7 to 18 500 yen, under 6 free; tea extra</td></tr>
</tbody></table></div>
<h3>Gold leaf</h3>
<ul>
<li>The name Kanazawa means &ldquo;marsh of gold&rdquo;. The tourism association says the city makes <strong>over 99% of Japan&rsquo;s gold leaf</strong> (JNTO says 99 percent), beaten to less than 1/10,000 of a millimetre, and that it has been used to restore national treasures such as the Yomeimon Gate at Nikko Toshogu Shrine and Kinkakuji, the Golden Pavilion.</li>
<li><strong>Kanazawa Yasue Gold Leaf Museum</strong> (the city&rsquo;s museum, 1-3-10 Higashiyama, where goldbeaters worked at the end of the Edo period): 9:30 to 17:00, last entry 16:30. Adults 310 yen, over 65s 210 yen, students up to high school free. Closed on Tuesdays (the next weekday when Tuesday is a holiday), 29 December to 3 January and while exhibits change; its notice lists closures on 1, 7 to 11, 15, 22 and 29 to 31 December 2026 and 1 to 5, 12, 19 and 26 January 2027. From the Hashibacho stop, 3 to 4 minutes on foot. <a href="tel:+81762518950">076-251-8950</a>.</li>
<li><strong>Gold leaf shops and workshops:</strong> JNTO points to gold leaf crafts in Higashi Chaya, at the museum and in the station&rsquo;s shopping complex. Several shops in and near the district sell gold leaf crafts and run hands-on workshops, some only by reservation; each keeps its own hours and closing days (the two the tourism association lists open about 9:00 to 18:00). Ask at the tourist information centre which one suits you.</li>
</ul>
<h3>Manners in the chaya districts</h3>
<ul>
<li><strong>Geisha:</strong> do not photograph geisha you happen to see in the street without their consent (it may infringe their portrait rights), and do not speak to them in the street: they may be on their way to work.</li>
<li><strong>Inside tea houses:</strong> wear socks, never go barefoot; on rainy days bring a spare pair.</li>
<li><strong>Shops:</strong> ask before you take photos. Do not eat while walking: ask where you can eat what you bought. There are very few bins: ask the shop to take your rubbish, or carry a small bag.</li>
<li>A city and Kanazawa University pilot shows which public toilets are free, in real time, on a digital map of the Higashi Chaya and Kazuemachi area.</li>
</ul>
""" + sources(["vkhigashi", "vkteahouse", "vkgold", "goldmuseum", "jnto", "vkfaq", "vketi", "vkaround"], "Shops and tea houses set their own hours: check on the day.")

OMICHO = """<h2 id="omicho">Omicho Market</h2>
<ul>
<li>&ldquo;The kitchen of Kanazawa&rsquo;s people&rdquo; for about 300 years: more than 170 shops, with seafood from the Sea of Japan (crab, yellowtail and shrimp around November).</li>
<li><strong>Hours:</strong> the tourism association gives 9:00 to 16:00, varying from shop to shop; the market&rsquo;s own site gives no market-wide hours. Closed over the New Year holidays, and more shops close on <strong>Wednesdays</strong> than on other days (a chart dated October 2024).</li>
<li><strong>Getting there:</strong> about 15 minutes on foot from the station; or a Hokutetsu bus from East Exit stands 6 to 9, or the Loop Bus, to <strong>Musashigatsuji &middot; Omicho Market</strong>, 1 minute on foot. 50-1 Kamiomicho, <a href="tel:+81762311462">076-231-1462</a>.</li>
</ul>
""" + sources(["vkomicho", "omicho", "vkteahouse"], "")

AIRPORT = """<h2 id="airport">Komatsu Airport to Kanazawa</h2>
<ul>
<li>Komatsu is the nearest airport, about 1 hour from Haneda by air. Its English site lists routes to Haneda, Sapporo, Fukuoka, Naha, Seoul, Shanghai and Taipei.</li>
<li><strong>Limousine bus</strong> (Hokutetsu) from airport stand 1 to <strong>Kanazawa Station West Exit, stand 3</strong>: about <strong>40 minutes</strong>; some runs go on to Korinbo (about 55 minutes), mainly in the morning and evening. Adults 1,400 yen, children 700 yen (from 1 August 2026).</li>
<li>From the airport the bus leaves about 15 minutes after each flight arrives (except some flights). Towards the airport, departures are timed to the flights; the timetable is on Hokutetsu&rsquo;s site, which we could not read, so check at the West Exit or the tourist information centre.</li>
<li>Buy a ticket from the machine at the West Exit or the airport stop, or pay cash when you get off.</li>
</ul>
""" + sources(["komatsu", "vkto", "vkfaq"], "")

WINTER = """<h2 id="winter">Kanazawa in winter</h2>
<ul>
<li>Snow usually starts around late December and falls often until February. It is usually only a few centimetres, sometimes several tens of centimetres. The main streets have snow-melting water systems, but they stay wet and slippery: wear waterproof shoes with good grip.</li>
<li><strong>Free rubber boots:</strong> the tourist information centre in the station lends rubber boots to anyone, men&rsquo;s sizes 24.5 to 29 cm and women&rsquo;s 21.5 to 26 cm. The Central Tourist Information Center in town lends umbrellas, rain boots and wheelchairs free.</li>
<li>Pack a winter coat or down jacket, sweaters, a scarf, gloves and waterproof boots for December to February, and an umbrella: the tourism association says Kanazawa is known for sudden showers.</li>
<li>Autumn leaves are usually at their best from late November to early December; cherry blossoms usually start in early to mid-April.</li>
<li>Same-day bag delivery can be cancelled without notice when snow blocks the roads.</li>
</ul>
""" + sources(["vkwinter", "vkfaq", "vkcentral", "vkaround", "vkdeliv"], "")

HELP = """<h2 id="help">Help: emergencies, a night clinic, tourist centres</h2>
<ul>
<li><strong>Emergency:</strong> <a href="tel:119">119</a> for an ambulance or fire, <a href="tel:110">110</a> for the police.</li>
<li><strong>Japan Visitor Hotline</strong> (JNTO): <a href="tel:+815038162787">050-3816-2787</a>, 24 hours, every day, in English, Chinese and Korean, for accidents, illness and disasters.</li>
<li><strong>Night clinic:</strong> the Kanazawa Area Emergency Clinic, Ekinishi Welfare Health Centre 1F, Sainen 3-4-25, on the West Exit side: paediatrics and internal medicine, <strong>every day 19:30 to 23:00</strong> (reception from 19:00). First aid only, usually one day&rsquo;s medicine; without Japanese health insurance you pay the full cost.</li>
<li><strong>Tourist help in person:</strong> the Kanazawa Station Tourist Information Center, <a href="tel:+81762326200">076-232-6200</a> (8:30 to 20:00), and the Central Tourist Information Center, <a href="tel:+81762545020">076-254-5020</a> (10:00 to 21:00), both every day, both with English. They can also help with a restaurant booking.</li>
<li><strong>Buses:</strong> the Hokutetsu telephone service centre, <a href="tel:+81762375115">076-237-5115</a> (8:00 to 19:00).</li>
<li><strong>Not found:</strong> a police box at the station and a multilingual city help line were not on an official page we could read. In an emergency, call 110 or ask station staff.</li>
</ul>
""" + sources(["vkemerg", "basics", "clinic", "vketi", "prefaccess"], "")

SHIRAKAWA = """<h2 id="day-trips">Day trips from Kanazawa</h2>
<p>Four trips start well from Kanazawa Station: two by highway bus into the mountains, one by Shinkansen and local train to Fukui, and, from spring, the Alpine Route from Toyama.</p>
<style>.ps-dt{display:grid;grid-template-columns:1fr;gap:12px;margin:16px 0 26px}@media(min-width:640px){.ps-dt{grid-template-columns:1fr 1fr}}
.ps-dt a{display:block;background:#fff;border:1px solid #e6ece9;border-left:3px solid #00C9A7;border-radius:12px;padding:14px 16px;text-decoration:none;color:#333;box-shadow:0 2px 10px rgba(15,15,35,.04)}
.ps-dt a:hover,.ps-dt a:focus-visible{border-color:#00C9A7}
.ps-dt b{display:block;color:#0f0f23;font-size:1rem;margin:0 0 4px}.ps-dt span{display:block;font-size:.88rem;line-height:1.5;color:#555}
.ps-dt i{display:block;font-style:normal;font-weight:700;color:#0a8f78;font-size:.85rem;margin-top:8px}</style>
<div class="ps-dt">
<a href="#shirakawa-go"><b>Shirakawa-go</b><span>Thatched gassho-style houses, a UNESCO World Heritage Site. About 1 hour 15 to 25 minutes by highway bus; every Kanazawa run needs a reservation.</span><i>Bus details below &darr;</i></a>
<a href="/blog/takayama-station-guide?src=art_kanazawa"><b>Takayama</b><span>The old town, morning markets and Takayama Jinya. 2 hours 5 to 20 minutes on the same bus line (a stop at Shirakawa-go on the way, except the direct 15:00).</span><i>Takayama guide &rarr;</i></a>
<a id="ps-fukui-link" href="/blog/fukui-dinosaur-museum?src=art_kanazawa"><b>Fukui Dinosaur Museum</b><span>About two hours by Shinkansen, a local train and a bus. Tickets are for a set date and time, so book ahead.</span><i>Dinosaur Museum guide &rarr;</i></a>
<a id="ps-alpine-link" href="/blog/tateyama-kurobe-alpine-route?src=art_kanazawa"><b>Tateyama Kurobe Alpine Route</b><span>From Toyama, about 20 minutes by Shinkansen; across the North Japan Alps to Nagano. Closed in winter (planned 2027 season: 15 April to 30 November).</span><i>Alpine Route guide &rarr;</i></a>
</div>
<h3 id="shirakawa-go">Shirakawa-go by bus</h3>
<p>Shirakawa-go, a UNESCO World Heritage Site since 1995 with 114 thatched gassho-style houses, is reached from Kanazawa Station by the highway bus run by Nohi Bus and Hokuriku Railroad (the line to Takayama).</p>
<ul>
<li><strong>Journey:</strong> about 1 hour 15 to 25 minutes to Shirakawa-go (Ogimachi). Takayama is 2 hours 5 to 20 minutes from Kanazawa.</li>
<li><strong>Fare:</strong> 2,900 yen one way to Shirakawa-go, 4,400 yen to Takayama (adult fares from 1 December 2026; Nohi Bus, checked 1 December 2026). Children under 6 ride free unless they take a seat.</li>
<li><strong>Times from 1 December 2026:</strong> from Kanazawa Station 8:10, 8:40, 9:10, 9:40, 11:10, 13:00, 13:20, 14:00 and 16:00; back from Shirakawa-go 8:50 to 17:30 (the last arrives at 18:45). The 15:00 from Kanazawa is a new direct bus to Takayama and does not stop at Shirakawa-go.</li>
<li><strong>Book:</strong> every Kanazawa run now needs a reservation, from one month ahead: the Hokurikutetsudou Reservation Center (Kanazawa Line), <a href="tel:+81762340123">076-234-0123</a>, 9:00 to 18:00, or online on &ldquo;Japan Bus Online&rdquo;.</li>
<li><strong>Delays:</strong> Nohi Bus warns that buses &ldquo;may be significantly delayed&rdquo;, by two hours or more, because of car-park queues at Shirakawa-go, heavy snow or closed expressways. Leave room before your train.</li>
<li><strong>Winter light-up 2027:</strong> 11, 17, 24 and 31 January 2027, by advance reservation only. There are no regular buses back after it.</li>
</ul>
<p>The full timetable, the village&rsquo;s rules, what to see and the light-up are in our <a href="/blog/shirakawa-go?src=art_kanazawa">Shirakawa-go guide</a>.</p>
""" + sources(["nohi", "vkto", "vktic"], "")

SAVE_BOX = """<div class="ps-about" id="save-offline">
<h3 style="margin:0 0 6px;">The Kanazawa Station Pocket Guide: no app, works offline</h3>
<p>Which exit, lockers and bags, cash, the Loop Bus and the day pass, the stop for each sight, Kenrokuen&rsquo;s hours and free days, Higashi Chaya&rsquo;s manners, the trains to Tokyo, Kyoto and Osaka, and Japanese phrases for staff, on one page that works with no signal. Add the Kanazawa Station Pocket Guide to your Home Screen first. Then open it from the icon while you have signal and wait for &ldquo;Ready offline &#10003;&rdquo;.</p>
<p><a class="ps-btn2" href="/kanazawa-pocket?src=art_kanazawa" onclick="try{window.gtag&&gtag('event','pocket_prompt',{event_category:'engagement',action:'open_box',page_path:location.pathname});}catch(e){}" style="display:inline-block;text-decoration:none;">Open the Kanazawa Station Pocket Guide</a></p>
<ul>
<li><strong>iPhone:</strong> open it in Safari, tap the Share button, then &ldquo;Add to Home Screen&rdquo;.</li>
<li><strong>Android:</strong> open it in Chrome, tap the menu (three dots), then &ldquo;Add to Home screen&rdquo;.</li>
</ul>
</div>"""

ABOUT = """<div class="ps-about" id="about-this-guide">
<h2>About this guide</h2>
<p>Written by PackSmart. Facts were checked on 1 December 2026 against JR East&rsquo;s timetable, JR West, the Japan Rail Pass site, the Kanazawa City Tourism Association, Ishikawa Prefecture (Kenrokuen and Kanazawa Castle Park), the Kenrokuen Tourism Association, Kanazawa City, Kanazawa Hyakubangai, IR Ishikawa Railway, Komatsu Airport, Nohi Bus, Omicho Market and JNTO. Where an official page did not tell us something (the JR ticket office and JR lost property, the Thunderbird timetable and the last train to Kyoto and Osaka, normal fares, the first and last Loop Bus, the airport bus timetable, the price of bag delivery, a police box at the station) we say so and tell you who to ask, instead of guessing. Spotted something out of date? <a href="/contact">Tell us</a>.</p>
<ul>
<li><strong>1 Dec 2026:</strong> first version: the station&rsquo;s two exits, lockers, bags and help, the Loop Bus and the passes, the trains, Kenrokuen, the castle, Higashi Chaya and gold leaf, Omicho, Komatsu Airport, winter and Shirakawa-go.</li>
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
    + _card("Tokyo Station Guide 2026", "Marunouchi or Yaesu, the Shinkansen platforms, lockers and the trains on from Tokyo.", "/blog/tokyo-station-guide", "Station Guide")
    + _card("Kyoto Station Guide 2026", "Central or Hachijo side, platforms, the buses into the city, lockers and help.", "/blog/kyoto-station-guide", "Station Guide")
    + _card("Shin-Osaka and Osaka Station Guide 2026", "Which station, the platforms, lockers and the trains to Kyoto and the airport.", "/blog/osaka-station-guide", "Station Guide")
    + '    </div>\n</div>')

HERO_URL = None   # no photo: a plain dark title card, as the New Chitose guide (w70)

# ---- Klook placements: none on this page (D46: no new Klook links). KLK stays empty, so klp() renders nothing.
KLK = {}


def klp(key, text):
    link = KLK.get(key, "")
    if not link:
        return ""
    return ('<p data-ps-placement="%s">%s, a partner link. Check the listing for the current price and terms: '
            '<a href="%s" target="_blank" rel="nofollow noopener sponsored">see the listing</a>.</p>' % (key, text, link))
KL_ROWS = []
KLOOK_TRANSPORT = ""

POCKET_BAR = """<style>
#psPocketBar{display:none}
@media (max-width:820px){
#psPocketBar{position:fixed;left:0;right:0;bottom:0;z-index:90;display:flex;align-items:center;gap:10px;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:#1a1a3e;color:#fff;box-shadow:0 -6px 20px rgba(15,15,35,.25);transform:translateY(110%);transition:transform .25s ease-out;visibility:hidden}
#psPocketBar.on{transform:none;visibility:visible}
#psPocketBar .t{flex:1;min-width:0;line-height:1.25;font-size:15px}
#psPocketBar .t b{display:block;font-size:16px}
#psPocketBar .t span{color:#C9D1F0;font-size:13px}
#psPocketBar a.go{flex:none;background:#00C9A7;color:#0f0f23;font-weight:800;font-size:16px;text-decoration:none;border-radius:12px;padding:12px 16px;min-height:44px;display:flex;align-items:center}
#psPocketBar button.x{flex:none;background:none;border:0;color:#fff;font-size:26px;line-height:1;width:44px;height:44px;cursor:pointer;opacity:.8}
html.ps-pb body{padding-bottom:84px}
}
@media (prefers-reduced-motion:reduce){#psPocketBar{transition:none}}
@media print{#psPocketBar{display:none!important}}
</style>
<div id="psPocketBar" role="region" aria-label="Kanazawa Station Pocket Guide">
<div class="t"><b>Get the Kanazawa Station Pocket Guide</b><span>No app, no sign-up. Works offline in the station.</span></div>
<a class="go" href="/kanazawa-pocket?src=bar">Get it</a>
<button type="button" class="x" aria-label="Hide this message">&times;</button>
</div>
<script>
(function(){
  var bar=document.getElementById('psPocketBar'); if(!bar) return;
  var KEY='psPocketBar', DAYS=30, shown=false;
  function ls(k,v){ try{ if(v===undefined) return localStorage.getItem(k); localStorage.setItem(k,v); }catch(e){} return null; }
  function ev(a){ try{ if(window.gtag) gtag('event','pocket_prompt',{event_category:'engagement',action:a,page_path:location.pathname}); }catch(e){} }
  var mq=window.matchMedia&&window.matchMedia('(max-width: 820px)');
  if(!mq||!mq.matches) return;
  if(window.navigator.standalone) return;
  var last=parseInt(ls(KEY)||'0',10); if(last&&Date.now()-last<DAYS*864e5) return;
  var hold=document.getElementById('save-offline'), inView=false;
  function paint(){
    var want=(window.pageYOffset||document.documentElement.scrollTop)>500&&!inView;
    if(want&&!shown){ shown=true; ev('view'); }
    bar.classList.toggle('on',want);
    document.documentElement.classList.toggle('ps-pb',want);
  }
  if(hold&&'IntersectionObserver' in window){ new IntersectionObserver(function(en){ inView=en[0].isIntersecting; paint(); }).observe(hold); }
  window.addEventListener('scroll',paint,{passive:true}); paint();
  bar.querySelector('.go').addEventListener('click',function(){ ev('open'); ls(KEY,String(Date.now())); });
  bar.querySelector('.x').addEventListener('click',function(){ ev('dismiss'); ls(KEY,String(Date.now())); bar.classList.remove('on'); document.documentElement.classList.remove('ps-pb'); window.removeEventListener('scroll',paint); });
})();
</script>"""

# ---- GetYourGuide box: tours and tickets for a search on Kanazawa (partner D7IXONS, its own cmp so clicks can be told apart).
#      Hides itself if the widget does not load.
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

GYG_Q = "kanazawa"
GYG_CMP = "ps-kanazawa-station-gyg"
GYG_SEARCH = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s" % (quote(GYG_Q), GYG_PARTNER, GYG_CMP)
GYG_BOX = (GYGQ_TPL.replace("__PID__", "gyg-kanazawa-station").replace("__HEAD__", "Tours and tickets in Kanazawa")
           .replace("__BLURB__", "Popular tours and tickets in Kanazawa, as listed by our partner. Check what is included, and the meeting point, before you book.")
           .replace("__MORE__", "See more tours and tickets in Kanazawa")
           .replace("__PARTNER__", GYG_PARTNER).replace("__SEARCH__", html.escape(GYG_SEARCH))
           .replace("__Q__", "Kanazawa").replace("__CMP__", GYG_CMP))

# ---- targeted tour searches under the tours box (owner-approved list, 1 Dec 2026). Our own words, no partner name;
#      outside the box, so the row stays if the widget does not load.
GYG_PICKS_PID = "gyg-kanazawa-station-picks"
GYG_PICKS = [("Kanazawa walking tours", "kanazawa walking tour"),
             ("Shirakawa-go day trips from Kanazawa", "shirakawa-go day trip from kanazawa")]
GYG_PICKS_ROW = ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">Popular from Kanazawa</strong> (partner link): %s</p>') % (
    GYG_PICKS_PID, " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-kanazawa-station-%d" % (quote(q), GYG_PARTNER, n)), lab)
        for n, (lab, q) in enumerate(GYG_PICKS, 1)))

# ---- the Shinkansen tickets box, as on the Shin-Osaka guide (same tracked link and wording as w96 and w98; its own placement id)
if not os.path.isfile(OSAKA_GUIDE):
    die("Shin-Osaka guide not found: " + OSAKA_GUIDE)
_og = open(OSAKA_GUIDE, encoding="utf-8").read().split("\n")
_jb = next((l for l in _og if l.lstrip().startswith('<div data-ps-placement="jw-shinkansen-osaka"')), None)
if _jb is None:
    die("Shinkansen tickets box (jw-shinkansen-osaka) not found on the Shin-Osaka guide")
if _jb.count("<div") != _jb.count("</div>"):
    die("Shinkansen tickets box is not on one line any more (Shin-Osaka guide changed?)")
JB_LINK = "https://www.japan-bullettrain.com/?via=packsmart"
if _jb.count(JB_LINK) < 2:
    die("Shinkansen tickets box: tracked link not found")
_RN = '<div class="jb-rn"><span class="jb-dot"></span><strong style="color:#0f0f23;font-size:1rem;">%s</strong></div>'
for _o, _n in (('data-ps-placement="jw-shinkansen-osaka"', 'data-ps-placement="jw-shinkansen-kanazawa-station"'),
               (_RN % "Shin-Osaka Station", _RN % "Kanazawa Station"),
               (_RN % "Tokyo" + _RN % "Hiroshima", _RN % "Tokyo" + _RN % "Tsuruga"),
               ('Shinkansen to Tokyo, Nagoya, Hiroshima and Hakata leave from Shin-Osaka Station. ',
                'The Hokuriku Shinkansen to Tokyo, and to Tsuruga for Kyoto and Osaka, leaves from Kanazawa Station. ')):
    if _jb.count(_o) != 1:
        die("Shinkansen tickets box: text not found once: %r" % _o[:80])
    _jb = _jb.replace(_o, _n)
if "Going on by bullet train?" not in _jb:
    die("Shinkansen tickets box: heading not found")
JB_BOX = _jb.strip()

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
    '<p style="font-size:0.85rem;color:#666;margin:0 0 0.6rem;">Published December 1, 2026 · Last updated December 2026 · Facts checked 1 Dec 2026</p>',
    AFFILIATE_P,
    share,
    PRINT_CSS,
    WARN_CSS,
    '<p>Kanazawa Station is the Hokuriku Shinkansen&rsquo;s stop for Kanazawa, about 2 hours 30 minutes from Tokyo, and the start of most visits to Kenrokuen, '
    'Kanazawa Castle, the Higashi Chaya tea house district and Omicho Market. This guide puts the official facts in one place: which exit, lockers and bags, '
    'cash and help in the station, the Loop Bus and the day pass, the trains and the passes, Kenrokuen&rsquo;s hours and free days, and Higashi Chaya&rsquo;s gold leaf and manners.</p>',
    toc_html,
    QUICK,
    LAYOUT,
    STATION,
    airalo,
    STATION2,
    AROUND,
    THERE,
    JB_BOX,
    KENROKUEN,
    CASTLE,
    HIGASHI,
    GYG_BOX,
    GYG_PICKS_ROW,
    OMICHO,
    AIRPORT,
    WINTER,
    HELP,
    SHIRAKAWA,
    SAVE_BOX,
    '<div class="tip-box">\n    <strong>Planning more of Japan?</strong> Our <a href="/blog/japan-travel-packing-guide">Japan travel and packing guide</a> covers what to pack, rail passes, etiquette and a budget breakdown. '
    'Coming from Tokyo? See our <a href="/blog/tokyo-station-guide">Tokyo Station guide</a>. Going on to Kyoto or Osaka? See our <a href="/blog/kyoto-station-guide">Kyoto Station guide</a> and <a href="/blog/osaka-station-guide">Shin-Osaka and Osaka Station guide</a>.\n</div>',
    "<!-- FIRST-HAND NOTES: add notes and photos from a visit to Kanazawa Station here -->",
    share,
    faq_html(),
    CTA,
    ABOUT,
    RELATED,
    POCKET_BAR,
])
# one Sources list before the FAQ instead of a note under each section (as w95), names only (D59)
_src_keys = []
def _gather(m):
    for k in m.group(1).split():
        if k not in _src_keys:
            _src_keys.append(k)
    rest = m.group(2).split(CHECKED, 1)[1].strip() if CHECKED in m.group(2) else m.group(2).strip()
    return '<p class="ps-note">%s</p>' % rest if rest else ""
BODY = re.sub(r'<p class="ps-note" data-src="([^"]*)">(.*?)</p>\n?', _gather, BODY, flags=re.S)
if "data-src=" in BODY or len(_src_keys) < 35:
    die("source notes not gathered (%d sources)" % len(_src_keys))
SOURCES = ('<h2 id="sources">Sources</h2>\n<p>Every fact on this page comes from the official sources below, '
           'read on 1 December 2026. Timetables, fares and opening hours change, so check on the day.</p>\n'
           + '<details class="ps-srcbox"><summary>Show all %d official sources</summary>\n<ul class="ps-sources">\n' % len(_src_keys)
           + "".join("<li>%s</li>\n" % esc(SRC[k]) for k in _src_keys) + "</ul></details>")
_faq = BODY.index('<h2 id="faq">')
BODY = BODY[:_faq] + SOURCES + "\n\n" + BODY[_faq:]
# hero button: a quiet way into the Pocket Guide from the top of the article (as w71)
HERO_CTA = ('        <div style="margin:48px 0 0;text-align:center;">'
            '<a href="/kanazawa-pocket?src=hero" onclick="try{window.gtag&&gtag(\'event\',\'pocket_prompt\',{event_category:\'engagement\',action:\'open_hero\',page_path:location.pathname});}catch(e){}" '
            'style="display:inline-flex;align-items:center;gap:12px;background:#00C9A7;color:#0f0f23;text-align:left;padding:12px 14px 12px 20px;width:340px;max-width:100%;box-sizing:border-box;border-radius:12px;text-decoration:none;min-height:44px;box-shadow:0 6px 18px rgba(0,0,0,.28);line-height:1.2;">'
            '<span style="flex:1;min-width:0;text-align:left;">'
            '<span style="display:block;font-weight:700;font-size:0.8rem;opacity:0.8;">Save to your phone</span>'
            '<span style="display:block;font-weight:800;font-size:1.05rem;margin-top:2px;">Kanazawa Station Pocket Guide</span>'
            '<span style="display:block;font-weight:600;font-size:0.8rem;margin-top:2px;opacity:0.8;">No app, works offline</span></span>'
            '<span aria-hidden="true" style="flex:none;width:40px;height:40px;border-radius:50%;background:#F97316;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 6px rgba(0,0,0,.18);">'
            '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><rect x="6.5" y="2.5" width="11" height="19" rx="2.6"/><path d="M12 8.5v6M9 11.5h6"/></svg></span>'
            '</a></div>')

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
    '    <div class="hero-blog has-scene" style="position:relative; background: linear-gradient(135deg, #0f0f23 0%, #1a1a3e 100%);">',   # no photo: a drawn scene (tools/hero_scene.py, 1 Dec 2026)
    __import__("hero_scene").scene("tsuzumi-dusk"),
    "        <h1>%s</h1>" % esc(H1),
    '        <div class="meta">Station Guide • Japan · Published 1 Dec 2026 · __READ__ min read</div>',
    HERO_CTA,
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
if "India" in re.sub(r"<script[^>]*>.*?</script>", "", page, flags=re.S) and False:
    pass
# neutral rule check (visible text and JSON-LD)
bad = re.findall(r"\b(India|Indian|INR|Rs\.?|rupee|lakh|Aadhaar|UPI|VFS|BLS)\b|₹", page)
if bad:
    die("neutral-rule violation in generated page: %r" % sorted(set(map(str, bad))))
if "data-ps-placement=\"pickups-japan\"" in page or "airalo-japan" in page:
    die("placement id rename failed")

# GA4 click names for the Sakura and Japan Bullet Train partner links (idempotent)
for _dom, _nm in (("p.sakuramobile.jp", "Sakura_Mobile"), ("japan-bullettrain.com", "Japan_Bullet_Train"), ("klook.tpo.lu", "Klook"),
                  ("radicalstorage.tpo.lu", "Radical_Storage")):
    if "'%s'" % _dom not in page:
        page = page.replace("'klook.tpx.li': 'Klook',", "'%s': '%s',\n        'klook.tpx.li': 'Klook'," % (_dom, _nm), 1)
    if "'%s'" % _dom not in page:
        die("could not add %s to the affiliate click map" % _dom)


_vis = re.sub(r"<script[^>]*>.*?</script>", "", page, flags=re.S)
for _bad in ("Hakata", "hakata-pocket", "Chikushi", "Tenjin", "yatai", "Yatai", "Hiroden", "Fukuoka Airport"):
    if re.search(r"\b%s\b" % re.escape(_bad), _vis):
        die("leftover Hakata, Hiroshima or Sapporo text in the Kanazawa Station article: %r" % _bad)
# D59: no outbound links except partner links (w97 checks the whole site too)
_PARTNER_HOSTS = ("japan-bullettrain.com", "getyourguide.com", "airalo", "tpx.li", "tpo.lu", "tp.media", "safetywing.com", "welcomepickups.com",
                  "packsmartapp.com", "wa.me", "whatsapp.com", "twitter.com", "x.com", "facebook.com", "linkedin.com", "pinterest.com", "instagram.com", "youtube.com", "trip.com",   # (our own social profiles, D62: w128; w97 checks the exact URLs)
                  "sakuramobile.jp", "tourradar.com")
for _h in re.findall(r'<a\b[^>]*\bhref="https?://([^/"]+)', page):
    if not any(p in _h for p in _PARTNER_HOSTS):
        die("outbound link that is not a partner link (D59): " + _h)

# every partner link on the page sends the referrer and is labelled sponsored (w72 checks this too)
for _a in re.findall(r'<a [^>]*href="https?://(?:www\.)?(?:japan-bullettrain\.com|getyourguide\.com|[a-z.]*airalo|airalo\.tpx\.li|[a-z.]*tpx\.li|[a-z.]*tpo\.lu)[^"]*"[^>]*>', page):
    _rel = re.search(r'rel="([^"]*)"', _a)
    if not _rel or not {"nofollow", "noopener", "sponsored"} <= set(_rel.group(1).split()) or "noreferrer" in _rel.group(1):
        die("partner link without rel=\"nofollow noopener sponsored\": %s" % _a[:160])
for _pid in ("jw-shinkansen-kanazawa-station", "gyg-kanazawa-station", "gyg-kanazawa-station-picks", "airalo-kanazawa-station"):
    if len(re.findall(r'(?<!\[)data-ps-placement="%s"' % re.escape(_pid), page)) != 1:   # not the box's own querySelector
        die("placement %s not on the page exactly once" % _pid)
_hrefs = " ".join(re.findall(r'href="([^"]*)"', page)).lower() + " ".join(re.findall(r'data-ps-placement="([^"]*)"', page))
for _no in ("pickups-", "radicalstorage", "klook", "discovercars", "economybookings"):   # links and placements only (the click map names them all)
    if _no in _hrefs:
        die("unexpected partner block on the Kanazawa page: " + _no)
if page.count('<table class="checklist-table">') < 10:
    die("tables must use class checklist-table")

# ---- Kanazawa Station Pocket Guide: standalone page + service worker + manifest (works offline once visited)
POCKET_PATH = "/kanazawa-pocket"
THEME = "#b8862b"   # gold leaf, one colour per guide
GUIDE_ID = "kanazawa"
AIRPORT_CODE = "KANAZAWA"
GA_ID = "G-0C4Z7VVGPE"
AUTO_INSTALL_SHEET = True   # False = never auto-open the install sheet on first visit (the quiet strip stays)
SPONSOR = None              # one labelled slot under the Find tab. Example:
# SPONSOR = {"id": "acme", "brand": "Acme Hotels", "line": "Rooms near the station", "cta": "See offer", "url": "https://example.com/kanazawa"}
if os.environ.get("PG_SPONSOR_DEMO"):
    SPONSOR = {"id": "demo", "brand": "Demo Brand", "line": "A short line about the offer", "cta": "Learn more", "url": "https://example.com/offer"}
if SPONSOR:
    if not SPONSOR["url"].startswith("https://"):
        die("sponsor url must be https")
    SPONSOR = dict(SPONSOR, url=SPONSOR["url"] + ("&" if "?" in SPONSOR["url"] else "?") + "utm_source=packsmartapp&utm_medium=pocket_guide&utm_campaign=%s_find" % GUIDE_ID)
PG_BOOT = r"""(function(){
  var ID='__GA__', G='__GUIDE__', AP='__AP__', W=window;
  var dbg=/[?&]pgdebug\b/.test(location.search||'');
  function ls(k,v){ try{ if(v===undefined) return localStorage.getItem(k); localStorage.setItem(k,v); }catch(e){} return null; }
  var dnt=(navigator.doNotTrack==='1'||W.doNotTrack==='1'||navigator.globalPrivacyControl===true);
  W.pgDnt=dnt;
  function off(){ return dnt||ls('pgOff')==='1'; }
  var MODE=(navigator.standalone||(W.matchMedia&&W.matchMedia('(display-mode: standalone)').matches))?'app':'web';
  W.dataLayer=W.dataLayer||[]; function gt(){ W.dataLayer.push(arguments); }
  var loaded=false;
  function loadGA(){
    if(loaded||off()||!navigator.onLine) return; loaded=true;
    var cfg={transport_type:'beacon',allow_google_signals:false,allow_ad_personalization_signals:false,page_title:'Pocket Guide: '+G};
    if(dbg) cfg.debug_mode=true;
    gt('js',new Date()); gt('config',ID,cfg);
    var s=document.createElement('script'); s.async=true; s.src='https://www.googletagmanager.com/gtag/js?id='+ID; document.head.appendChild(s);
  }
  function qread(){ try{ return JSON.parse(ls('pgQ')||'[]'); }catch(e){ return []; } }
  function flush(){
    if(off()||!navigator.onLine) return; var a=qread(); if(!a.length) return; ls('pgQ','[]'); loadGA();
    var now=Date.now(); a.forEach(function(x){ if(!x||now-x.t>7*864e5) return; var p=x.p||{}; p.queued=1; p.age_min=Math.round((now-x.t)/6e4); gt('event',x.n,p); });
  }
  W.pgTrack=function(n,p){
    if(off()) return;
    p=p||{}; p.guide=G; p.airport=AP; p.mode=MODE;
    for(var k in p){ if(typeof p[k]==='string') p[k]=p[k].replace(/\s+/g,' ').trim().slice(0,100); }
    if(dbg||W.__pgTest){ (W.__pgLog=W.__pgLog||[]).push({n:n,p:p,online:navigator.onLine}); if(dbg&&W.console) console.log('[pg]',n,p); }
    if(!navigator.onLine){ var a=qread(); a.push({n:n,p:p,t:Date.now()}); ls('pgQ',JSON.stringify(a.slice(-60))); return; }
    loadGA(); flush(); gt('event',n,p);
  };
  W.addEventListener('online',flush);
  var errs=0; W.addEventListener('error',function(e){ if(errs++<3) W.pgTrack('pg_error',{msg:String(e&&e.message||'error')}); });
})();"""
PG_BOOT = PG_BOOT.replace("__GA__", GA_ID).replace("__GUIDE__", GUIDE_ID).replace("__AP__", AIRPORT_CODE)

PG_HOOKS = r"""/* analytics: taps only (see PG_BOOT). One delegated listener, so tiles need no code of their own. */
  var AUTO_INSTALL_SHEET=__AUTO__;
  var instVia='help';
  function tabNow(){ var p=document.querySelector('.panel:not([hidden])'); return p?p.id.replace('p-',''):''; }
  function whereNow(){ return ((!sheet.hidden&&shT.textContent)||tabNow()).replace(/^[^A-Za-z0-9]+/,''); }
  function bare(h){ return String(h||'').replace(/^www\./,''); }
  function linkEv(a){
    var h=a.getAttribute('href')||''; if(!h||h.charAt(0)==='#'||a.hasAttribute('data-sp')) return;
    if(/^tel:/i.test(h)){ var d=h.replace(/^tel:/i,'').replace(/[^0-9+]/g,''); var nm={'119':'fire_ambulance','110':'police','+815038162787':'visitor_hotline','+81762326200':'tourist_info','+81762545020':'central_info','+81762343800':'kenrokuen','+81762603710':'lost_property','+81570055521':'ir_ishikawa','+81762375115':'hokutetsu','+81762340123':'bus_booking','+81762518950':'gold_museum','+81762311462':'omicho'}; pgTrack('pg_call',{dest:nm[d]||d,where:whereNow()}); return; }
    if(/^mailto:/i.test(h)) return;
    if(/(^|\s)sponsored(\s|$)/.test(a.getAttribute('rel')||'')){ pgTrack('pg_partner',{partner:a.textContent,host:a.hostname,where:whereNow()}); return; }
    if(a.hostname&&bare(a.hostname)!==bare(location.hostname)&&a.hostname!=='packsmartapp.com'){ pgTrack('pg_outbound',{host:a.hostname,where:whereNow()}); return; }
    pgTrack('pg_internal',{path:a.pathname,where:whereNow()});
  }
  document.addEventListener('click',function(e){
    var el=e.target&&e.target.closest?e.target.closest('a,button'):null; if(!el) return;
    if(el.tagName==='A'){ linkEv(el); return; }
    var id=el.id||'', tab=tabNow(), tx;
    if(el.getAttribute('role')==='tab'&&el.getAttribute('data-tab')){ pgTrack('pg_tab',{tab:el.getAttribute('data-tab')}); return; }
    if(el.classList.contains('tile')){
      if(el.classList.contains('more')){ pgTrack('pg_slide',{tab:tab,to:el.classList.contains('pgnext')?'more':'back'}); return; }
      tx=el.querySelector('.tx'); var lab=el.getAttribute('data-id')||(tx?tx.textContent:'');
      if(el.closest('#askTiles')) pgTrack('pg_phrase',{cat:askCat,item:lab});
      else pgTrack('pg_tile',{tab:tab,item:lab,terminal:term});
      return;
    }
    if(el.hasAttribute('data-t')&&el.closest('.seg')){ pgTrack('pg_terminal',{terminal:el.getAttribute('data-t'),from:tab}); return; }
    if(el.hasAttribute('data-c')&&el.closest('#askCats')){ pgTrack('pg_phrase_cat',{cat:el.getAttribute('data-c')}); return; }
    if(el.hasAttribute('data-d')){ pgTrack('pg_dep_view',{view:el.getAttribute('data-d')}); return; }
    if(el.classList.contains('stp')){ tx=el.querySelector('b'); pgTrack('pg_step',{tab:tab,step:tx?tx.textContent:'',done:el.getAttribute('aria-pressed')==='true'?1:0}); return; }
    if(id==='playJp'){ var en=shB.querySelector('.en2'); pgTrack('pg_play',{item:en?en.textContent:''}); return; }
    if(id==='shareBtn'){ pgTrack('pg_share',{}); return; }
    if(id==='instGo'){ pgTrack('pg_install_tap',{}); return; }
    if(id==='instLater'){ pgTrack('pg_install_later',{}); return; }
    if(id==='instDone'){ pgTrack('pg_install_claimed',{}); return; }
  });
  (function(){
    var n=parseInt(flag('pgVisits')||'0',10)+1; flag('pgVisits',String(n));
    var sp=new URLSearchParams(location.search), src=(sp.get('src')||'').replace(/[^a-z0-9_-]/gi,'').slice(0,20);
    if(src&&!flag('pgSrc')) flag('pgSrc',src);
    var ref=''; try{ if(document.referrer){ var rh=bare(new URL(document.referrer).hostname); ref=(rh===bare(location.hostname)||rh==='packsmartapp.com')?'packsmartapp.com':rh; } }catch(e){}
    pgTrack('pg_open',{os:isIOS?'ios':isAnd?'android':'desktop',src:src,src_first:flag('pgSrc')||'',ref:ref,visit:Math.min(n,20),online:navigator.onLine?1:0,lang:(navigator.language||'').slice(0,5).toLowerCase()});
    if(standalone&&!flag('pgApp')){ flag('pgApp','1'); pgTrack('pg_first_app_open',{os:isIOS?'ios':isAnd?'android':'desktop'}); }
  })();
  /* transparency line + off switch */
  (function(){
    var po=$('pgOpt'); if(!po) return;
    function paintOpt(){ if(window.pgDnt){ po.textContent='Counting is off (your browser asks sites not to track).'; po.removeAttribute('href'); } else { po.textContent=flag('pgOff')==='1'?'Turn counting back on':'Turn off counting'; } }
    po.addEventListener('click',function(e){ e.preventDefault(); if(window.pgDnt) return; if(flag('pgOff')==='1'){ flag('pgOff','0'); } else { flag('pgOff','1'); flag('pgQ','[]'); } paintOpt(); });
    paintOpt();
  })();
  /* the one sponsor slot (off unless SPONSOR is set in the generator) */
  (function(){
    var SP=__SPONSOR__, box=$('sponsor'); if(!SP||!box||!/^https:\/\//.test(SP.url)) return;
    var a=document.createElement('a'); a.href=SP.url; a.target='_blank'; a.rel='sponsored nofollow noopener'; a.className='spon-a'; a.setAttribute('data-sp','1');
    var l=document.createElement('span'); l.className='spon-l'; l.textContent='Sponsor';
    var b=document.createElement('b'); b.textContent=SP.brand;
    var s=document.createElement('span'); s.className='spon-t'; s.textContent=SP.line;
    var c=document.createElement('span'); c.className='spon-c'; c.textContent=SP.cta||'Learn more';
    a.appendChild(l); a.appendChild(b); a.appendChild(s); a.appendChild(c); box.appendChild(a);
    function vis(){ box.hidden=!navigator.onLine; } vis(); window.addEventListener('online',vis); window.addEventListener('offline',vis);
    a.addEventListener('click',function(){ pgTrack('pg_sponsor_click',{brand:SP.id,slot:'find_bottom'}); });
    if('IntersectionObserver' in window){ var seen=false; new IntersectionObserver(function(en){ if(en[0].isIntersecting&&!seen&&!box.hidden){ seen=true; pgTrack('pg_sponsor_view',{brand:SP.id,slot:'find_bottom'}); } },{threshold:0.5}).observe(box); }
  })();
  """
PG_HOOKS = PG_HOOKS.replace("__AUTO__", "true" if AUTO_INSTALL_SHEET else "false").replace("__SPONSOR__", json.dumps(SPONSOR).replace("</", "<\\/") if SPONSOR else "null")


POCKET_CSS = """
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html{-webkit-text-size-adjust:100%;height:100%}
body{margin:0;height:100%;height:100dvh;display:flex;flex-direction:column;overflow:hidden;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;font-size:18px;line-height:1.5;color:#0f0f23;background:#EEF3F4;--tabh:calc(64px + env(safe-area-inset-bottom))}
.top{flex:none;background:linear-gradient(135deg,#1a1a3e 0%,#0f0f23 55%,#a33a2c 140%);color:#fff;padding:calc(10px + env(safe-area-inset-top)) 16px 12px;display:flex;justify-content:space-between;align-items:center;gap:10px;border-bottom:3px solid #00C9A7}
.top strong{display:block;font-size:1.15rem;line-height:1.2}
.top .by{display:block;font-size:0.78rem;color:#B9C3E6;margin-top:2px}
.status{flex:none;font-size:0.8rem;font-weight:700;border-radius:20px;padding:5px 11px;background:rgba(255,255,255,.16);color:#fff;white-space:nowrap}
.status.saved{background:#00C9A7;color:#0f0f23}
.status.off{background:#FFB84D;color:#3a2400}
.panels{flex:1;min-height:0;overflow-y:auto;-webkit-overflow-scrolling:touch;padding-bottom:12px}
.panel{max-width:560px;margin:0 auto;padding:12px 14px 4px}
.panel[hidden]{display:none}
.seg-h{font-weight:700;font-size:0.95rem;color:#333;margin:2px 2px 8px}
.seg{display:grid;grid-template-columns:repeat(2,1fr) .8fr;gap:8px}
.seg button{font:inherit;min-height:54px;border:2px solid #D5DCE0;background:#fff;color:#0f0f23;border-radius:14px;cursor:pointer;padding:4px 2px;line-height:1.1;display:flex;flex-direction:column;align-items:center;justify-content:center}
.seg button small{font-size:0.7rem;font-weight:600;color:#666}
.seg button b{font-size:1.05rem}
.seg button.txt{font-weight:700;font-size:0.95rem}
.seg button[aria-pressed="true"]{background:#1a1a3e;border-color:#1a1a3e;color:#fff;box-shadow:0 3px 0 #00C9A7}
.seg button[aria-pressed="true"] small{color:#B9C3E6}
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:6px}
.tile{font:inherit;display:flex;align-items:center;gap:10px;min-height:64px;padding:8px 10px;border-radius:16px;border:2px solid #E1E8EB;background:#fff;color:#0f0f23;cursor:pointer;text-align:left;box-shadow:0 2px 0 rgba(15,15,35,.06)}
.tile:active{transform:translateY(1px)}
.tile .ic{flex:none;width:42px;height:42px;border-radius:14px;display:flex;align-items:center;justify-content:center;font-size:1.65rem;background:#D9F7EF}
.tile.c1 .ic{background:#FDE4E9}
.tile.c2 .ic{background:#E6E6F5}
.tile .tx{font-weight:700;font-size:1rem;line-height:1.2}
.hint{margin:8px 2px 0;font-size:0.82rem;color:#555;text-align:center}
#sponsor{margin:12px 0 0}
#sponsor[hidden]{display:none}
.spon-a{display:block;text-decoration:none;color:inherit;border:1px solid #e3e3ea;border-radius:12px;padding:10px 12px;background:#fff}
.spon-l{display:block;font-size:0.68rem;letter-spacing:0.06em;text-transform:uppercase;color:#666;margin-bottom:2px}
.spon-a b{display:block;font-size:0.95rem;color:#1a1a3e}
.spon-t{display:block;font-size:0.85rem;color:#444;margin-top:2px}
.spon-c{display:inline-block;margin-top:6px;font-size:0.85rem;font-weight:600;color:#1a1a3e;text-decoration:underline}
.card{background:#fff;border-radius:16px;padding:14px 16px;margin:0 0 10px;border:2px solid #E1E8EB}
.card h2{margin:0 0 6px;font-size:1.1rem}
.card p{margin:0 0 6px}
.small{font-size:0.82rem;color:#555}
.tmap{display:flex;flex-direction:column}
.seg2{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:0 0 10px}
.seg2 button{font:inherit;font-weight:800;font-size:0.95rem;min-height:46px;border:2px solid #D5DCE0;background:#fff;color:#0f0f23;border-radius:14px;cursor:pointer}
.seg2 button[aria-pressed="true"]{background:#1a1a3e;border-color:#1a1a3e;color:#fff;box-shadow:0 3px 0 #00C9A7}
.sheet a{color:#00776a;font-weight:700}
.tcard{position:relative;display:flex;gap:14px;align-items:center;border-radius:20px;padding:14px 14px;border:2px solid #CDEFE8;background:linear-gradient(135deg,#E6FAF5,#fff 70%);box-shadow:0 3px 0 rgba(15,15,35,.06)}
.tcard h3{margin:0 0 4px;font-size:1.25rem;line-height:1.1}
.tcard.here{border-color:#00A98C;box-shadow:0 0 0 3px rgba(0,201,167,.35)}
.tcard .heretag{display:inline-block;background:#00A98C;color:#fff;font-weight:800;font-size:.78rem;border-radius:20px;padding:2px 10px;margin:0 0 4px}
.tcard .route{font-weight:700;color:#2a2f45;margin-top:6px}
.tlink[hidden]{display:none}
.tcard p{margin:2px 0;font-size:0.95rem;line-height:1.3}
.tcard .tb{min-width:0}
.badge{flex:none;width:54px;height:54px;border-radius:16px;display:flex;align-items:center;justify-content:center;font-size:1.9rem;font-weight:800;color:#fff;background:linear-gradient(135deg,#00C9A7,#0b8f7c);box-shadow:0 3px 0 rgba(0,0,0,.12)}
.t2{border-color:#D3D3EE;background:linear-gradient(135deg,#ECECF9,#fff 70%)}
.t2 .badge{background:linear-gradient(135deg,#34346e,#1a1a3e)}
.t3{border-color:#F6CBD3;background:linear-gradient(135deg,#FDECEF,#fff 70%)}
.t3 .badge{background:linear-gradient(135deg,#E94560,#c92f4a)}
.wing{display:inline-block;font-size:0.72rem;font-weight:800;letter-spacing:.02em;text-transform:uppercase;background:#1a1a3e;color:#fff;border-radius:6px;padding:1px 6px;margin-right:4px;vertical-align:1px}
.stn{display:inline-block;margin-top:6px!important;font-weight:700;color:#0b6b59;background:#fff;border:1.5px solid #BFEADF;border-radius:10px;padding:3px 9px}
.t2 .stn{color:#1a1a3e;border-color:#D3D3EE}
.stn.warn{color:#a3243b;border-color:#F6CBD3}
.tlink.warn{color:#a3243b;border-left-color:#E94560}
.tlink{display:flex;gap:10px;align-items:center;margin:0 0 0 27px;padding:6px 0 6px 20px;border-left:3px dashed #B9C3D0;font-size:0.9rem;font-weight:600;color:#2a2f45;line-height:1.25}
.tlink span:first-child{font-size:1.3rem}
.steps{list-style:none;margin:0;padding:0}
.steps li{margin:0 0 7px}
.stp{font:inherit;width:100%;display:flex;gap:12px;align-items:flex-start;text-align:left;background:#fff;border:2px solid #E1E8EB;border-radius:14px;padding:8px 12px;line-height:1.28;color:#0f0f23;cursor:pointer;box-shadow:0 2px 0 rgba(15,15,35,.05)}
.stp .n{flex:none;width:34px;height:34px;border-radius:50%;background:linear-gradient(135deg,#00C9A7,#0b8f7c);color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;margin-top:1px}
.stp b{display:block;font-size:1.02rem}
.stp .tx{font-size:0.9rem;color:#333}
.stp[aria-pressed="true"]{background:#F1FBF9;border-color:#00C9A7}
.stp[aria-pressed="true"] .n{background:#0b6b59}
.stp[aria-pressed="true"] b::after{content:" · Done";font-size:0.8rem;font-weight:700;color:#0b6b59}
.reset[hidden]{display:none}
.reset{font:inherit;font-size:0.85rem;font-weight:700;color:#0b6b59;background:none;border:0;text-decoration:underline;cursor:pointer;padding:8px 4px;margin:0 0 0 2px}
.lead2{margin:0 2px 8px;font-size:0.9rem;color:#555}
.sheet .jp{font-size:2.1rem;font-weight:800;line-height:1.35;text-align:center;margin:10px 0 6px;color:#0f0f23}
.sheet .rom{font-size:1.15rem;text-align:center;color:#444;margin:0 0 8px}
.sheet .en2{font-size:1.15rem;text-align:center;font-weight:700;margin:0 0 8px;color:#00776a}
.heroline{display:flex;gap:12px;align-items:center;background:linear-gradient(135deg,#1a1a3e,#0f0f23);color:#fff;border-radius:14px;padding:8px 14px;margin:0 0 8px}
.heroline .big2{flex:none;font-size:1.7rem;font-weight:800;line-height:1;color:#00C9A7}
.heroline span{font-size:0.9rem;line-height:1.25}
.sec-h{font-weight:800;font-size:0.95rem;margin:10px 2px 4px;color:#1a1a3e}
#p-help .tiles{grid-template-columns:repeat(2,minmax(0,1fr))}
#p-help .sec-h{margin-top:16px}
.cats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px;margin:10px 0 12px}
.cats button{font:inherit;font-weight:700;font-size:.78rem;line-height:1.1;min-height:58px;padding:6px 2px;border-radius:14px;border:2px solid #DCE3E8;background:#F4F7F8;color:#2a2f45;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;overflow-wrap:break-word;min-width:0}
.cats button .ci{font-size:1.25rem;line-height:1}
.cats button[aria-pressed=true]{background:#1a1a3e;border-color:#1a1a3e;color:#fff}
#p-help .tile{padding:8px;gap:8px}
#p-help .tile .ic{width:38px;height:38px;font-size:1.45rem}
#p-help .tile .tx{font-size:.95rem;min-width:0;overflow-wrap:break-word}
.sheet ul.pl{margin:6px 0 6px 1.1rem;padding:0;font-size:1.05rem}
.sheet ul.pl li{margin:0 0 6px}
.sheet p.n2{margin:6px 0;font-size:1.05rem}
.sheet .sm{font-size:0.85rem;color:#555;margin:6px 0 0}
.tiles .tile:last-child:nth-child(odd){grid-column:1/-1}
.pager{overflow:hidden;margin-top:6px}
.track{display:flex;align-items:flex-start;transition:transform .28s ease}
.tiles.pane{flex:0 0 100%;min-width:0;margin-top:0;visibility:visible}
.tiles.pane.off{visibility:hidden}
.hpane{flex:0 0 100%;min-width:0}
.hpane.off{visibility:hidden;height:0;overflow:hidden}
#p-help .tiles.hnav{grid-template-columns:minmax(0,1fr);margin:2px 0 12px}
@media (max-width:380px){#p-help .tile{padding:7px 6px;gap:6px}#p-help .tile .ic{width:32px;height:32px;font-size:1.25rem}#p-help .tile .tx{font-size:.86rem}}
@media (max-width:340px){#p-help .tile{padding:6px 5px;gap:5px}#p-help .tile .ic{width:26px;height:26px;font-size:1.05rem}#p-help .tile .tx{font-size:.78rem}}
.card.slim{padding:10px 12px}
.quiet{margin-top:18px}
.quiet .card.slim{background:#E8EEF1;border-color:#E8EEF1;padding:8px 12px;margin-bottom:6px}
.quiet .card.slim h2{font-size:.92rem}
.quiet .card.slim p{font-size:.85rem;color:#3d4659}
.quiet .card.slim button.big{padding:7px 12px;font-size:.88rem;border-color:#9DB4BC;background:#fff}
.quiet>.small{margin-top:10px}
.card.slim .row{display:flex;gap:10px;align-items:center}
.card.slim .row>div:first-child{flex:1;min-width:0}
.card.slim h2{font-size:1rem;margin:0 0 2px}
.card.slim p{margin:0;font-size:.9rem}
.card.slim p.small{font-size:.8rem;margin-top:2px}
.card.slim button.big{flex:none;padding:10px 14px;font-size:.95rem}
#p-help .tile.more{padding:4px 12px;gap:8px;min-height:46px;background:#EAF8F4;border:2px solid #BCE8DD;color:#0b6f60}
#p-help .tile.more .ic{width:30px;height:30px;font-size:1.15rem}
#p-help .tile.more .tx{font-size:1rem}
.tiles.pane .tile:last-child:nth-child(odd):not(.more){grid-column:auto}
.tiles .tile.more{grid-column:1/-1;min-height:50px;padding:5px 12px;gap:8px;background:#fff;border:3px solid #00C9A7;box-shadow:none;color:#0b6f60}
.tiles .tile.more .ic{width:36px;height:36px;border-radius:50%;background:#00C9A7;color:#fff;font-weight:900;font-size:1.35rem;line-height:1;justify-content:center}
.tiles .tile.more .tx{font-weight:800;line-height:1.15}
.tiles .tile.more small{display:block;font-weight:700;font-size:.8em;color:#4a5568;margin-top:1px}
.tiles .tile.pgnext{flex-direction:row-reverse;justify-content:space-between}
.tiles.pane .tile:not(.more){flex-direction:row;justify-content:flex-start;text-align:left;min-height:76px;gap:8px;padding:8px 10px}
.tiles.pane .tile:not(.more) .ic{width:42px;height:auto;flex:none;background:transparent;font-size:2.15rem;line-height:1.1}
.tiles.pane .tile:not(.more) .tx{flex:1;min-width:0;text-align:left;line-height:1.15}
.tiles.pane .tile:not(.more).c0{background:linear-gradient(180deg,#F3FDFA,#CFF4EB);border:2px solid #8EE3D2;box-shadow:0 4px 0 #00A98C}
.tiles.pane .tile:not(.more).c1{background:linear-gradient(180deg,#FFF5F7,#FFD9E0);border:2px solid #FFA3B3;box-shadow:0 4px 0 #C93550}
.tiles.pane .tile:not(.more).c2{background:linear-gradient(180deg,#F6F6FF,#DADAF8);border:2px solid #AFAFEE;box-shadow:0 4px 0 #5959BE}
@media (prefers-reduced-motion:reduce){.track{transition:none}}
a{color:#00776a}
a.num{display:flex;align-items:center;gap:12px;text-decoration:none;color:#fff;border-radius:16px;padding:12px 14px;margin:8px 0 0;min-height:60px}
a.num .ni{font-size:1.9rem;line-height:1;flex:none}
a.num .nt{display:flex;flex-direction:column;min-width:0;line-height:1.2}
a.num .nt b{font-size:1rem;font-weight:800}
a.num .nt span{font-size:1.25rem;font-weight:800;overflow-wrap:anywhere}
a.num .nt small{font-size:.85rem;font-weight:600;opacity:.92;margin-top:2px}
a.num.air{background:linear-gradient(135deg,#1a1a3e,#2c2c63);box-shadow:0 3px 0 #0b0b22}
a.num.em{background:linear-gradient(135deg,#E94560,#c92f4a);box-shadow:0 3px 0 #9d2238;margin:0}
a.num.hot{background:linear-gradient(135deg,#00B398,#00897a);box-shadow:0 3px 0 #006b5e}
.numgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin-top:8px}
.numgrid a.num{padding:10px 10px;gap:8px;min-height:56px}
.numgrid a.num .ni{font-size:1.6rem}
.numgrid a.num .nt b{font-size:.9rem}
details.card summary{font-weight:700;font-size:1.05rem;cursor:pointer;min-height:36px;display:flex;align-items:center}
details.card[open] summary{margin-bottom:6px}
button.big{font:inherit;font-weight:700;font-size:1.05rem;background:#fff;border:2px solid #00C9A7;border-radius:12px;padding:12px 18px;cursor:pointer}
.tabs{flex:none;display:grid;grid-template-columns:repeat(5,1fr);background:#fff;border-top:1px solid #D5DCE0;padding-bottom:env(safe-area-inset-bottom);box-shadow:0 -4px 14px rgba(15,15,35,.08);position:relative;z-index:6}
.tabs button{font:inherit;height:64px;border:0;background:none;color:#5a6070;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;font-size:0.74rem;font-weight:700;cursor:pointer;position:relative}
.tabs button span{font-size:1.5rem;line-height:1}
.tabs button[aria-selected="true"]{color:#0b6b59}
.tabs button[aria-selected="true"]::before{content:"";position:absolute;top:0;left:22%;right:22%;height:4px;border-radius:0 0 4px 4px;background:#00C9A7}
.inst-strip{flex:none;display:flex;align-items:center;gap:10px;width:100%;border:0;border-bottom:2px solid #00C9A7;background:#D9F7EF;color:#0f3a33;font:inherit;font-size:0.95rem;line-height:1.25;padding:8px 14px;text-align:left;cursor:pointer;min-height:48px}
.inst-strip[hidden]{display:none}
.inst-strip .ico{font-size:1.4rem;flex:none}
.inst-strip .go{margin-left:auto;flex:none;font-weight:800;background:#1a1a3e;color:#fff;border-radius:20px;padding:6px 14px;font-size:0.9rem}
.istep{list-style:none;margin:12px 0;padding:0}
.istep li{display:flex;gap:12px;align-items:center;margin:0 0 12px;font-size:1.1rem;line-height:1.3}
.istep .n{flex:none;width:34px;height:34px;border-radius:50%;background:#1a1a3e;color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center}
.istep svg{flex:none;width:32px;height:32px;color:#0b6b59;background:#F1FBF9;border-radius:8px;padding:3px}
.tipbox{background:#FFF4D6;border-radius:12px;padding:10px 12px;font-size:0.95rem;margin:8px 0;line-height:1.35}
.sheet .lede{margin:2px 0 4px;color:#333;font-size:1rem}
.sheet .row2{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.sheet .close.ghost{background:#fff;color:#1a1a3e;border:2px solid #1a1a3e}
.scrim{position:fixed;inset:0;background:rgba(15,15,35,.45);z-index:7}
.scrim[hidden],.sheet[hidden]{display:none}
.sheet{position:fixed;left:0;right:0;bottom:var(--tabh);z-index:8;background:#fff;border-radius:22px 22px 0 0;box-shadow:0 -10px 30px rgba(15,15,35,.25);padding:16px 18px 16px;max-height:calc(100dvh - var(--tabh) - 70px);overflow-y:auto;max-width:560px;margin:0 auto;animation:up .18s ease-out}
@keyframes up{from{transform:translateY(24px);opacity:.4}to{transform:none;opacity:1}}
.sheet h2{margin:0 0 4px;font-size:1.3rem;display:flex;align-items:center;gap:10px}
.sheet .ans{font-size:1.35rem;line-height:1.4;margin:8px 0;padding:12px 14px;border-radius:12px;background:#F1FBF9;border-left:6px solid #00C9A7}
.sheet .ans em{display:block;font-style:normal;font-weight:800;font-size:0.85rem;color:#0b6b59;margin-bottom:2px}
.sheet .ans.mini{font-size:1.05rem;margin:6px 0}
.sheet .close{font:inherit;font-weight:800;width:100%;min-height:54px;margin-top:8px;border:0;border-radius:14px;background:#1a1a3e;color:#fff;font-size:1.1rem;cursor:pointer}
@media (prefers-reduced-motion:reduce){.sheet{animation:none}.tile:active{transform:none}}
@media (max-height:640px){.tile{min-height:62px}.tabs button{height:58px}body{--tabh:calc(58px + env(safe-area-inset-bottom))}}
"""
POCKET_CSS += """
.conn{display:flex;align-items:center;gap:12px;width:100%;box-sizing:border-box;min-height:56px;margin:0 0 12px;padding:8px 14px;border:2px solid #1a1a3e;border-radius:14px;background:#fff;color:#0f0f23;font:inherit;text-align:left;cursor:pointer}
.conn .ic{font-size:1.6rem;line-height:1;flex:none;width:40px;height:40px;display:flex;align-items:center;justify-content:center}
.conn .tx{flex:1;min-width:0}.conn b{display:block;font-size:1.05rem;line-height:1.25}.conn small{display:block;font-size:.85rem;color:#555;line-height:1.3}
.conn .go{margin-left:auto;font-size:1.5rem;font-weight:800;color:#0b6b59}
.fx{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:8px;margin:0 0 10px}
.fcol{background:#fff;border:2px solid #E1E8EB;border-radius:16px;padding:10px 10px 8px;min-width:0}
.fcol h3{margin:0 0 6px;font-size:1.02rem;line-height:1.15}
.fcol.jr h3{color:#a33a2c}.fcol.mk h3{color:#1a1a3e}
.fcol dl{margin:0}.fcol dt{font-size:.7rem;font-weight:800;letter-spacing:.04em;text-transform:uppercase;color:#5a6378;margin:6px 0 0}
.fcol dd{margin:0;font-size:.92rem;font-weight:700;line-height:1.25;overflow-wrap:anywhere}
.fcol dd small{display:block;font-weight:600;font-size:.78rem;color:#555}
.lastl{list-style:none;margin:0 0 10px;padding:0}
.lastl li{display:flex;gap:12px;align-items:center;background:#fff;border:2px solid #E1E8EB;border-radius:16px;padding:10px 12px;margin:0 0 8px}
.lastl .tm{flex:none;min-width:64px;font-weight:800;font-size:1.35rem;color:#0f0f23;font-variant-numeric:tabular-nums}
.lastl .tm.q{font-size:1.1rem;color:#a3243b}
.lastl .wh{min-width:0;line-height:1.25;font-size:.95rem}
.lastl .wh b{display:block;font-size:1rem}
.lastl li.hot{border-color:#00A98C;box-shadow:0 0 0 3px rgba(0,201,167,.25)}
.tidebtn{display:block;text-align:center;text-decoration:none;font-weight:800;background:#1a1a3e;color:#fff!important;border-radius:14px;padding:12px 14px;margin:8px 0 0}
.offer{margin:12px 0 0;font-size:.9rem;color:#3d4659;text-align:center}
.offer a{font-weight:800}
"""

# ---- Find tab: what you need in the station, per side (T1 = the East Exit, the Kenrokuen Exit; T2 = the West Exit, the
#      Kanazawa Port Exit). Where an official page did not tell us, the answer says what to do instead of guessing.
_ASK_TIC = "Ask at the Kanazawa Station Tourist Information Center (inside the station, 8:30 to 20:00, 076-232-6200)."
_INFO = ("Kanazawa Station Tourist Information Center: inside JR Kanazawa Station, 8:30 to 20:00 every day, 076-232-6200. Help in English, "
         "maps in several languages, Wi-Fi. It sells the ONE DAY PASS, sends bags to your hotel the same day and lends free rubber boots in snow. "
         "Its exact place inside the station was not confirmed: follow the signs. In town: the Central Tourist Information Center, 4-1 Minami-cho, 10:00 to 21:00, 076-254-5020.")
_LOCK_ALL = ("892 lockers in 5 places, per day: small 500, medium 700, large 1,000, extra large 1,100 yen; cash or IC card (Suica, ICOCA). "
             "A: Anto East Entrance, next to the left luggage counter, 24 hours (88). B: Anto West Entrance, 24 hours (369). "
             "C: south side of Anto, East-West Pedestrian Passage, 24 hours (344). D: inside Anto, next to Yamato Transport, 8:30 to 22:00 (36). "
             "F: inside Rinto, next to Nippon Travel Agency, 5:30 to 22:00 (55).")
_BAGS = ("Left luggage counter (staffed): Anto East Entrance, near the JR ticket office. Opens 9:30; closes 19:00 (tourism association) or 19:30 (station shopping centre). "
         "600 yen a day for a bag that fits a locker, 1,200 yen oversized; also bikes, golf bags, skis, pushchairs. No reservations. "
         "Same-day delivery to your hotel: buy a ticket at the Tourist Information Center counter (cards, IC cards, e-money), fill in the form, "
         "leave the bags at the Hands-Free Travel counter on its left; no reservation, no delivery time, not to places without a front desk. "
         "Booked storage: Nippon Travel Agency Tis Kanazawa (Rinto), 10:00 to 17:00, closed Thursdays, 1,000 yen an item, reservation required.")
_CASH = ("Cards from abroad: Seven Bank or Japan Post Bank. Anto West, 7-Eleven Heart-in: Seven Bank 5:00 to 1:30 (25:30). Anto: Seven Bank 7:00 to 22:00; "
         "Japan Post Bank next to the station post office 8:00 to 21:00. Rinto souvenir corner: Seven Bank 7:00 to 21:00. "
         "Currency exchange: Travelex at Nippon Travel Agency Tis Kanazawa, facing the concourse.")
_WIFI = ("Station shopping centre: free Wi-Fi, SSID 100bangai_Free (register first). Around town: Kanazawa-Free Wi-Fi at the main sights (register; "
         "the Japan Wi-Fi auto-connect app joins it for you). The Tourist Information Center has Wi-Fi. "
         "SIM cards near the station: Familymart Kanazawa Refare, Lawson Kanazawa Station Kanazawa Port Exit, Travelex at Tis Kanazawa.")
_TOILET = ("Multi-purpose toilets: Anto, Anto West 3F, Rinto. Nursing rooms: Anto, Rinto, Anto West 2F (women only). "
           "Wheelchairs lent at the Anto (8:30 to 20:00) and Rinto (10:00 to 20:00) information counters. The station is step-free with a lift. "
           "No smoking inside; outdoor smoking areas at both exits.")
_TICKETS = ("JR ticket office: near the Anto East Entrance (the left luggage counter is next to it); its hours were not confirmed. "
            "Kagayaki to Tokyo: all seats reserved, book a seat before you board. Thunderbird (from Tsuruga to Kyoto and Osaka): all seats reserved. "
            "Shinkansen to Tokyo leave from tracks 11 and 12 (December 2026). IR Ishikawa Railway ticket window: 7:00 to 20:00, 0570-055-521 (9:30 to 17:00).")
_LOST = ("Shops and shopping areas: Kanazawa Hyakubangai lost property centre, 076-260-3710. "
         "JR train or JR station: no number was on a page we could read; ask at a JR ticket gate, or " + _ASK_TIC[7:] + " "
         "IR Ishikawa Railway: 0570-055-521 (9:30 to 17:00).")
_UNWELL = ("Emergency, free, 24 hours: 119 for an ambulance or fire, 110 for the police (Help tab). Help in English: the Japan Visitor Hotline, 050-3816-2787, 24 hours. "
           "Night clinic: Kanazawa Area Emergency Clinic, Ekinishi Welfare Health Centre 1F, on the West Exit side, every day 19:30 to 23:00 (reception from 19:00); "
           "without Japanese health insurance you pay the full cost. A police box at the station was not on an official page we could read.")
FINDER_DATA = {
    "terms": [["T1", "East Exit (Kenrokuen Exit)"], ["T2", "West Exit (Kanazawa Port Exit)"]],
    "items": [
        ["info", "Tourist information", {"T1": _INFO, "T2": _INFO}],
        ["lockers", "Coin lockers", {"T1": _LOCK_ALL, "T2": _LOCK_ALL}],
        ["luggage", "Left luggage and hotel delivery", {"T1": _BAGS, "T2": _BAGS}],
        ["bus", "Buses", {
            "T1": "This side has the East Exit bus terminal for the sights: the Loop Bus (stand 6, per the Kenrokuen Tourism Association), Hokutetsu buses to Omicho (stands 6 to 9) "
                  "and the Saturday Light-up Bus (stand 7). Loop Bus 220 yen: cash, IC cards, contactless cards or the ONE DAY PASS (800 yen). Hokutetsu local buses do not take IC cards.",
            "T2": "This side has the West Exit bus terminal: the Komatsu Airport bus (stand 3, about 40 min, 1,400 yen) and the Hokutetsu Ekimae Center, which sells the ONE DAY PASS. "
                  "For the Loop Bus to Kenrokuen and Higashi Chaya, cross to the East Exit.",
        }],
        ["money", "Cash and ATMs", {"T1": _CASH, "T2": _CASH}],
        ["taxi", "Taxis", {
            "T1": "Covered taxi stand to the right as you come out: use it for all the historic areas. About 7 min to Omicho Market (from 800 yen), 11 min to Higashi Chaya (from 1,600 yen), "
                  "10 to 15 min to Kenrokuen (from 1,800 yen). Late-night and early-morning rides cost extra.",
            "T2": "West Exit taxi stand: best for the prefectural government office, the Kanazawa Port Cruise Terminal, Ikiiki Fish Market and the Ono and Kanaiwa districts. "
                  "For Kenrokuen, Higashi Chaya and Omicho, use the East Exit stand.",
        }],
        ["wifi", "Wi-Fi and SIM cards", {"T1": _WIFI, "T2": _WIFI}],
        ["toilet", "Toilets, nursing, wheelchairs", {"T1": _TOILET, "T2": _TOILET}],
        ["tickets", "Train tickets", {"T1": _TICKETS, "T2": _TICKETS}],
        ["lost", "Lost something", {"T1": _LOST, "T2": _LOST}],
        ["unwell", "Feeling unwell", {"T1": _UNWELL, "T2": _UNWELL}],
    ],
}

POCKET_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Kanazawa Station Pocket Guide | PackSmart</title>
<meta name="description" content="A simple Kanazawa Station helper that works offline: which exit, lockers and bags, the Loop Bus and the day pass, Kenrokuen's hours and free days, Higashi Chaya and the trains to Tokyo, Kyoto and Osaka. By PackSmart.">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="__GUIDE_URL__">
<meta name="theme-color" content="#1a1a3e">
<link rel="manifest" href="/kanazawa-pocket.webmanifest">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/images/kanazawa-apple-touch-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Kanazawa">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<script>__PG_BOOT__</script>
<style>__CSS__</style>
</head>
<body>
<header class="top">
<div><strong>Kanazawa Station Pocket Guide</strong><span class="by">by PackSmart &middot; 1 Dec 2026</span></div>
<div class="status" id="status" role="status">Checking...</div>
</header>
<button type="button" class="inst-strip" id="instStrip" hidden><span class="ico" aria-hidden="true">&#128242;</span><span><b>Add this to your home screen</b><br>so it works with no internet</span><span class="go">How</span></button>
<div class="panels" id="panels">
<section class="panel" id="p-find" role="tabpanel" aria-labelledby="t-find">
<button type="button" class="conn slim" id="domeBtn"><span class="ic" aria-hidden="true">&#127795;</span><span class="tx"><b>To Kenrokuen</b><small>Loop Bus from the East Exit, then about 3 min on foot</small></span><span class="go" aria-hidden="true">&rsaquo;</span></button>
<p class="seg-h">Which side of the station are you on?</p>
<div class="seg" id="seg"></div>
<p class="seg-h" style="margin-top:14px">What do you need? <span class="small">Tap one.</span></p>
<div class="pager" id="pager"><div class="track" id="track"><div class="tiles pane" id="tiles"></div><div class="tiles pane off" id="tiles2" aria-hidden="true"></div></div></div>
<p class="hint">Not sure? Ask at the Tourist Information Center in the station, 8:30 to 20:00.</p>
<div id="sponsor" hidden></div>
<noscript><p class="card">This guide needs JavaScript. Please turn it on, or ask at the Tourist Information Center in the station.</p></noscript>
</section>
<section class="panel" id="p-buses" role="tabpanel" aria-labelledby="t-buses" hidden>
<div class="heroline"><span class="big2">220&nbsp;yen</span><span><b>Loop Bus, a ride, from the East Exit.</b><br>Cash, IC cards, contactless cards. Day pass 800 yen.</span></div>
<ul class="lastl">
<li class="hot"><span class="tm">RL</span><span class="wh"><b>Right Loop, usually red</b>Every 15 min, 8:30 to 18:00. Omicho, Higashi Chaya, Kenrokuen first</span></li>
<li><span class="tm">LL</span><span class="wh"><b>Left Loop, usually green</b>Every 20 min, about 8:30 to 18:00. The other way round</span></li>
<li><span class="tm q">No IC</span><span class="wh"><b>Hokutetsu local buses</b>No Suica or other IC cards: cash, contactless card or the day pass</span></li>
<li><span class="tm">Sat</span><span class="wh"><b>Light-up Bus, Saturday evenings</b>Stand 7, 19:00 to 21:40. Day pass not valid</span></li>
</ul>
<div class="tiles" id="busTiles"></div>
<p class="hint">Check the route code, RL or LL, on the front of the bus.</p>
</section>
<section class="panel" id="p-trains" role="tabpanel" aria-labelledby="t-trains" hidden>
<div class="heroline"><span class="big2">2&nbsp;h&nbsp;30</span><span><b>To Tokyo on the Kagayaki.</b><br>All seats reserved. Tracks 11 and 12 (Dec 2026).</span></div>
<ul class="lastl">
<li><span class="tm">6:02</span><span class="wh"><b>First Kagayaki to Tokyo</b>At Tokyo 8:29</span></li>
<li class="hot"><span class="tm">21:03</span><span class="wh"><b>Last Kagayaki to Tokyo</b>At Tokyo 23:32. Last Hakutaka 20:20</span></li>
<li><span class="tm">2 h</span><span class="wh"><b>Kyoto and Osaka</b>Change at Tsuruga to the Thunderbird, about 2 h in all</span></li>
<li><span class="tm">23:30</span><span class="wh"><b>Last arrival from Tokyo</b>Kagayaki 519, Tokyo 21:04</span></li>
</ul>
<p class="small" style="text-align:center;margin:0 0 6px">JR East&rsquo;s weekday timetable for December 2026. Some trains run on set days only.</p>
<div class="tiles" id="trainTiles"></div>
<p class="hint">Follow the departure boards: tracks can change.</p>
</section>
<section class="panel" id="p-sights" role="tabpanel" aria-labelledby="t-sights" hidden>
<div class="heroline"><span class="big2">8:00</span><span><b>Kenrokuen opens (16 Oct to Feb).</b><br>Closes 17:00, last entry 16:30. Adults 320 yen.</span></div>
<ul class="lastl">
<li class="hot"><span class="tm">6:00</span><span class="wh"><b>Free early entry, Nov to Feb</b>Renchi-mon and Zuishinzaka gates only, out by 7:45</span></li>
<li><span class="tm">Free</span><span class="wh"><b>Kenrokuen free days</b>31 Dec to 3 Jan, 3 Nov, 14 to 16 Aug, blossom week, early June</span></li>
<li><span class="tm">5 min</span><span class="wh"><b>Higashi Chaya</b>From the Hashiba-cho stop. Ask before photos</span></li>
<li><span class="tm">Free</span><span class="wh"><b>Kanazawa Castle Park</b>The grounds are free; three buildings charge</span></li>
</ul>
<div class="tiles" id="sightTiles"></div>
<p class="hint">Hours change with the seasons: check on the day.</p>
<p class="offer" id="toursOffer">Kanazawa walking tours (partner link, needs internet): <a href="__GYG_POCKET__" target="_blank" rel="nofollow noopener sponsored">see what is on</a></p>
</section>
<section class="panel" id="p-help" role="tabpanel" aria-labelledby="t-help" hidden>
<div class="pager" id="hpager"><div class="track" id="htrack">
<div class="hpane" id="hp1">
<div class="card" id="sayCard"><h2>Say it in Japanese</h2><p class="small">Tap one, then show your phone. Or tap Play.</p><div class="cats" id="askCats" role="group" aria-label="Phrase groups"></div><div class="tiles" id="askTiles"></div></div>
<div class="tiles hnav" id="hnav1"></div>
</div>
<div class="hpane off" id="hp2" aria-hidden="true">
<div class="card" id="numCard"><h2>Useful phone numbers</h2><p class="small">Tap a number to call. Your phone company may charge for calls abroad.</p>
<p class="sec-h">Emergency (free, 24 hours)</p>
<div class="numgrid"><a class="num em" href="tel:119"><span class="ni" aria-hidden="true">&#128657;</span><span class="nt"><b>Ambulance or fire</b><span>119</span></span></a><a class="num em" href="tel:110"><span class="ni" aria-hidden="true">&#128659;</span><span class="nt"><b>Police</b><span>110</span></span></a></div>
<p class="sec-h">Help in English</p>
<a class="num hot" href="tel:+815038162787"><span class="ni" aria-hidden="true">&#128222;</span><span class="nt"><b>Japan Visitor Hotline</b><span>050-3816-2787</span><small>24 hours. English, Chinese, Korean</small></span></a>
<p class="sec-h">At the station</p>
<a class="num air" href="tel:+81762326200"><span class="ni" aria-hidden="true">&#8505;&#65039;</span><span class="nt"><b>Station Tourist Information Center</b><span>076-232-6200</span><small>8:30 to 20:00, every day. English</small></span></a>
<a class="num air" href="tel:+81762603710"><span class="ni" aria-hidden="true">&#128230;</span><span class="nt"><b>Station shops: lost property</b><span>076-260-3710</span><small>Kanazawa Hyakubangai (not JR)</small></span></a>
<a class="num air" href="tel:+81570055521"><span class="ni" aria-hidden="true">&#128646;</span><span class="nt"><b>IR Ishikawa Railway, Kanazawa</b><span>0570-055-521</span><small>9:30 to 17:00</small></span></a>
<p class="sec-h">In Kanazawa</p>
<a class="num air" href="tel:+81762545020"><span class="ni" aria-hidden="true">&#8505;&#65039;</span><span class="nt"><b>Central Tourist Information Center</b><span>076-254-5020</span><small>10:00 to 21:00, every day</small></span></a>
<a class="num air" href="tel:+81762375115"><span class="ni" aria-hidden="true">&#128652;</span><span class="nt"><b>Hokutetsu buses</b><span>076-237-5115</span><small>8:00 to 19:00</small></span></a>
<a class="num air" href="tel:+81762343800"><span class="ni" aria-hidden="true">&#127795;</span><span class="nt"><b>Kenrokuen office</b><span>076-234-3800</span></span></a>
<a class="num air" href="tel:+81762340123"><span class="ni" aria-hidden="true">&#128652;</span><span class="nt"><b>Shirakawa-go bus bookings</b><span>076-234-0123</span><small>9:00 to 18:00</small></span></a>
</div>
<div class="tiles hnav" id="hnav2"></div>
</div>
</div></div>
<div class="quiet"><div class="card slim" id="shareCard" hidden><div class="row"><div><h2>Helping someone travel?</h2><p>Send them this guide for offline use.</p></div><button type="button" class="big" id="shareBtn">Send it</button></div></div>
<div class="card slim install" id="install"><div class="row"><div><h2>Keep this on your phone</h2><p>Add it to your home screen. Works offline.</p><p class="small" id="instDesk">Open this page on your phone, then add it to your home screen.</p></div><div id="instHow" hidden><button type="button" class="big" id="instBtn">Show me</button></div></div></div>
<p class="small">Details come from JR East&rsquo;s timetable, JR West, the Japan Rail Pass site, the Kanazawa City Tourism Association, Ishikawa Prefecture, the Kenrokuen Tourism Association, Kanazawa City, Kanazawa Hyakubangai, IR Ishikawa Railway, Komatsu Airport, Nohi Bus and Omicho Market, checked 1 December 2026. Timetables and hours change. If you cannot find something, ask at the Tourist Information Center in the station (8:30 to 20:00). Found something out of date? <a href="/contact">Tell us</a> (needs internet). We count anonymous taps to improve this guide: no name, no account. <a href="/privacy-policy">Privacy</a> &middot; <a href="#" id="pgOpt">Turn off counting</a>. The full guide is at <a href="__GUIDE_URL__">packsmartapp.com</a> (needs internet).</p></div>
</section>
</div>
<nav class="tabs" role="tablist" aria-label="Sections">
<button type="button" role="tab" id="t-find" data-tab="find" aria-selected="true"><span aria-hidden="true">&#128269;</span>Find</button>
<button type="button" role="tab" id="t-buses" data-tab="buses" aria-selected="false"><span aria-hidden="true">&#128652;</span>Buses</button>
<button type="button" role="tab" id="t-trains" data-tab="trains" aria-selected="false"><span aria-hidden="true">&#128644;</span>Trains</button>
<button type="button" role="tab" id="t-sights" data-tab="sights" aria-selected="false"><span aria-hidden="true">&#127795;</span>Sights</button>
<button type="button" role="tab" id="t-help" data-tab="help" aria-selected="false"><span aria-hidden="true">&#128587;</span>Help</button>
</nav>
<div class="scrim" id="scrim" hidden></div>
<div class="sheet" id="inst" role="dialog" aria-modal="true" aria-labelledby="instT" hidden>
<h2 id="instT"><span aria-hidden="true">&#128242;</span>Add to your home screen</h2>
<div id="instBody"></div>
</div>
<div class="sheet" id="sheet" role="dialog" aria-modal="true" aria-labelledby="shTitle" hidden>
<h2 id="shTitle"></h2>
<div id="shBody" aria-live="polite"></div>
<button type="button" class="close" id="shClose">Close</button>
</div>
<script>
(function(){
  var D=__FINDER_JSON__;
  var ICON={info:'\\u2139\\uFE0F',lockers:'\\uD83D\\uDCE6',luggage:'\\uD83E\\uDDF3',bus:'\\uD83D\\uDE8C',money:'\\uD83D\\uDCB4',taxi:'\\uD83D\\uDE95',wifi:'\\uD83D\\uDCF6',toilet:'\\uD83D\\uDEBB',tickets:'\\uD83C\\uDFAB',lost:'\\uD83D\\uDCF1',unwell:'\\uD83C\\uDFE5'};
  var SHORT={info:'Tourist information',lockers:'Coin lockers',luggage:'Bags and delivery',bus:'Buses',money:'Cash and ATMs',taxi:'Taxis',wifi:'Wi-Fi, SIM',toilet:'Toilets, nursing',tickets:'Train tickets',lost:'Lost something',unwell:'Feeling unwell'};
  var term='ALL', lastTile=null;
  try{ var s=localStorage.getItem('knzTerm'); if(s&&/^(ALL|T1|T2)$/.test(s)) term=s; }catch(e){}
  function $(id){return document.getElementById(id);}
  /* side selector */
  var seg=$('seg');
  function segBtn(id,html,cls){
    var b=document.createElement('button'); b.type='button'; b.setAttribute('data-t',id); if(cls) b.className=cls;
    b.innerHTML=html; b.addEventListener('click',function(){ term=id; try{localStorage.setItem('knzTerm',id);}catch(e){} paintSeg(); }); return b;
  }
  var CAP={T1:['For the sights','East Exit'],T2:['Airport bus','West Exit']};
  D.terms.forEach(function(t){ seg.appendChild(segBtn(t[0],'<small>'+CAP[t[0]][0]+'</small><b>'+CAP[t[0]][1]+'</b>')); });
  seg.appendChild(segBtn('ALL','Not sure','txt'));
  function paintSeg(){ [].forEach.call(seg.children,function(b){ b.setAttribute('aria-pressed',b.getAttribute('data-t')===term?'true':'false'); }); }
  paintSeg();
  /* need tiles */
  var tiles=$('tiles'), tiles2=$('tiles2'), track=$('track'), pager=$('pager'), page=0, offTimer=null;
  var MAIN=8;
  function pill(cls,iconTxt,label,sub,fn){
    var b=document.createElement('button'); b.type='button'; b.className='tile more'+(cls?' '+cls:'');
    var ic=document.createElement('span'); ic.className='ic'; ic.setAttribute('aria-hidden','true'); ic.textContent=iconTxt;
    var tx=document.createElement('span'); tx.className='tx'; tx.appendChild(document.createTextNode(label));
    var sm=document.createElement('small'); sm.textContent=sub; tx.appendChild(sm);
    b.appendChild(ic); b.appendChild(tx); b.addEventListener('click',fn); return b;
  }
  function slideTo(p){
    page=p; if(offTimer){ clearTimeout(offTimer); offTimer=null; }
    var on=p?tiles2:tiles, off=p?tiles:tiles2;
    on.classList.remove('off'); on.removeAttribute('aria-hidden'); on.inert=false;
    off.setAttribute('aria-hidden','true'); off.inert=true;
    track.style.transform='translateX('+(p?'-100%':'0')+')';
    offTimer=setTimeout(function(){ off.classList.add('off'); offTimer=null; },320);
  }
  tiles2.inert=true;
  var LIST=['info','lockers','luggage','bus','money','taxi','wifi','toilet','tickets','lost','unwell'].map(function(id){ return item(id); });
  LIST.forEach(function(it,n){
    var b=document.createElement('button'); b.type='button'; b.className='tile c'+(n%3); b.setAttribute('data-id',it[0]);
    var ic=document.createElement('span'); ic.className='ic'; ic.setAttribute('aria-hidden','true'); ic.textContent=ICON[it[0]]||'\\u2022';
    var tx=document.createElement('span'); tx.className='tx'; tx.textContent=SHORT[it[0]]||it[1];
    b.appendChild(ic); b.appendChild(tx);
    b.addEventListener('click',function(){ openSheet(it,b); });
    (n<MAIN?tiles:tiles2).appendChild(b);
    if(n===MAIN-1){ tiles.appendChild(pill('pgnext','\\u2192','More','Train tickets, lost property, feeling unwell',function(){ slideTo(1); })); }
  });
  tiles2.appendChild(pill('pgback','\\u2190','Back','Main places',function(){ slideTo(0); }));
  /* swipe between the two screens */
  (function(){
    var sx=0, sy=0, on=false;
    pager.addEventListener('touchstart',function(e){ if(e.touches.length!==1){on=false;return;} on=true; sx=e.touches[0].clientX; sy=e.touches[0].clientY; },{passive:true});
    pager.addEventListener('touchend',function(e){
      if(!on) return; on=false; var t=e.changedTouches[0], dx=t.clientX-sx, dy=t.clientY-sy;
      if(Math.abs(dx)>60 && Math.abs(dx)>1.6*Math.abs(dy)){ if(dx<0 && page===0) slideTo(1); else if(dx>0 && page===1) slideTo(0); }
    },{passive:true});
  })();
  /* answer sheet */
  var sheet=$('sheet'), scrim=$('scrim'), shT=$('shTitle'), shB=$('shBody');
  var NONE='We did not find this on the official pages. Ask station staff, or the Tourist Information Center in the station (8:30 to 20:00).';
  function ans(label,txt,mini){
    var d=document.createElement('div'); d.className='ans'+(mini?' mini':'');
    if(label){ var e=document.createElement('em'); e.textContent=label; d.appendChild(e); }
    d.appendChild(document.createTextNode(txt||NONE)); return d;
  }
  function openSheet(it,btn){
    lastTile=btn; shT.textContent=''; shB.textContent='';
    var ic=document.createElement('span'); ic.setAttribute('aria-hidden','true'); ic.textContent=ICON[it[0]]||''; shT.appendChild(ic);
    shT.appendChild(document.createTextNode(it[1]));
    if(term==='ALL'&&D.terms.every(function(t){return it[2][t[0]]===it[2][D.terms[0][0]];})){ shB.appendChild(ans('Both sides',it[2][D.terms[0][0]],false)); }
    else if(term==='ALL'){ D.terms.forEach(function(t){ shB.appendChild(ans(t[1],it[2][t[0]],true)); }); }
    else { var tn=D.terms.filter(function(t){return t[0]===term;})[0][1]; shB.appendChild(ans(tn,it[2][term],false)); }
    hideAll(); sheet.hidden=false; scrim.hidden=false; sheet.scrollTop=0; $('shClose').focus();
  }
  var inst=$('inst');
  function hideAll(){ sheet.hidden=true; inst.hidden=true; scrim.hidden=true; }
  function closeSheet(){ hideAll(); if(lastTile) lastTile.focus(); }
  $('shClose').addEventListener('click',closeSheet); scrim.addEventListener('click',closeSheet);
  document.addEventListener('keydown',function(e){ if(e.key==='Escape'&&(!sheet.hidden||!inst.hidden)) closeSheet(); });
  /* answer sheet for info tiles (static text only) */
  function openInfo(icon,title,html,btn){
    lastTile=btn||null; shT.textContent='';
    var ic=document.createElement('span'); ic.setAttribute('aria-hidden','true'); ic.textContent=icon; shT.appendChild(ic);
    shT.appendChild(document.createTextNode(title)); shB.innerHTML=html;
    hideAll(); sheet.hidden=false; scrim.hidden=false; sheet.scrollTop=0; $('shClose').focus();
  }
  function item(id){ return D.items.filter(function(i){return i[0]===id;})[0]; }
  var KLP=__KLP_JSON__;
  function klp(k,t){ return KLP[k]?'<p class="sm">'+t+' (partner link): <a href="'+KLP[k]+'" target="_blank" rel="sponsored nofollow noopener">Check the listing</a></p>':''; }
  var GUIDE='__GUIDE_URL__';
  function more(a){ return '<p class="sm"><a href="'+GUIDE+a+'">More in the full guide</a> (needs internet)</p>'; }
  function src(t){ return '<p class="sm">Source: '+t+', checked 30 November 2026.</p>'; }
  function src(t){ return '<p class="sm">Source: '+t+', checked 1 December 2026.</p>'; }
  /* Buses tab */
  function loopHTML(){
    return '<p class="n2"><b>Kanazawa Loop Bus</b> from the East Exit (stand 6, per the Kenrokuen Tourism Association): <b>220 yen</b> a ride, child 110.</p>'
      +'<ul class="pl"><li><b>Right Loop (RL)</b>, usually red: every 15 min, 8:30 to 18:00. Station, Omicho Market, Higashi Chaya, Kenrokuen and the castle, the 21st Century Museum, Nagamachi, Oyama Jinja, Omicho, station.</li>'
      +'<li><b>Left Loop (LL)</b>, usually green: every 20 min, 8:38 to 17:58 (another page: about 8:30 to 18:00). The other way round, via Katamachi and Nishi Chaya.</li>'
      +'<li>Pay with cash, a nationwide IC card (Suica, PASMO, ICOCA), a contactless credit card or the ONE DAY PASS.</li>'
      +'<li>Get on at the rear, pay and get off at the front. Cash: take a numbered ticket; the machine changes 1,000-yen notes only. Contactless card: tap on <b>and</b> off.</li></ul>'
      +src('Kanazawa City Tourism Association')+more('#getting-around');
  }
  function stopsHTML(){
    return '<ul class="pl"><li><b>Kenrokuen and Kanazawa Castle Park:</b> stop &ldquo;Kenrokuen Garden &middot; Kanazawa Castle Park&rdquo;, about 3 min on foot to the garden, 5 to the castle park.</li>'
      +'<li><b>Higashi Chaya</b> and the Gold Leaf Museum: stop &ldquo;Hashiba-cho&rdquo;, about 5 min on foot.</li>'
      +'<li><b>Omicho Market:</b> stop &ldquo;Musashigatsuji &middot; Omicho Market&rdquo;, 1 min on foot. Or walk from the station, about 15 min.</li>'
      +'<li><b>Central Tourist Information Center:</b> stop &ldquo;Minami-cho &middot; Oyama Jinja Shrine&rdquo; (RL13 or LL2), about 3 min on foot.</li></ul>'
      +src('Kanazawa City Tourism Association')+more('#getting-around');
  }
  function passHTML(){
    return '<p class="n2"><b>ONE DAY PASS:</b> 800 yen, child 400, valid only on the day you use it.</p>'
      +'<ul class="pl"><li>Covers the Loop Bus, local buses in the downtown area (Hokutetsu and West JR Bus), the Shopping Bus and the Flat Bus. Worth it for 4 or more rides; discounts at 27 sights.</li>'
      +'<li><b>Not sold on the bus.</b> Buy it at the Tourist Information Center in the station, the Hokutetsu Ekimae Center at the West Exit, or as the &ldquo;Norimasshi Kanazawa&rdquo; web ticket.</li>'
      +'<li><b>Not valid</b> on the Saturday Light-up Bus.</li></ul>'
      +src('Kanazawa City Tourism Association')+more('#getting-around');
  }
  function icHTML(){
    return '<p class="n2"><b>Hokutetsu local buses do not take Suica, PASMO, ICOCA or other nationwide IC cards.</b></p>'
      +'<ul class="pl"><li>On them: cash, a contactless credit card (tap on and off) or the ONE DAY PASS.</li>'
      +'<li>The <b>Loop Bus</b> does take IC cards.</li>'
      +'<li><b>West JR Bus</b> (bright blue): IC cards, cash and the JR passes (Japan Rail Pass, JR-WEST RAIL PASS, Kansai-Hokuriku Area Pass); <b>no contactless credit cards</b>, and not the Hokuriku Arch Pass.</li>'
      +'<li>The fare machine changes 1,000-yen notes, not 5,000 or 10,000-yen notes.</li></ul>'
      +src('Kanazawa City Tourism Association')+more('#getting-around');
  }
  function lightHTML(){
    return '<p class="n2"><b>Kanazawa Light-up Bus:</b> every Saturday evening (none in January 2027).</p>'
      +'<ul class="pl"><li>From East Exit stand <b>7</b>, every 20 min, 19:00 to 21:40, via Omicho, Hashiba-cho and Kenrokuen to Korinbo and back. Last bus back at the station 22:25.</li>'
      +'<li>300 yen a ride (child 150); unlimited-ride pass 600 yen (child 300), not sold on board. The ONE DAY PASS is not valid.</li>'
      +'<li>The Tsuzumi-mon gate at the East Exit is lit from sunset to midnight; on the hour it shows the Kaga colours.</li></ul>'
      +src('Kanazawa City Tourism Association')+more('#getting-around');
  }
  function taxiHTML(){
    return '<ul class="pl"><li><b>East Exit</b> taxi stand, under the roof to the right: for all the historic areas.</li>'
      +'<li>About 7 min to Omicho Market (from 800 yen), 11 min to Higashi Chaya (from 1,600 yen), 10 to 15 min to Kenrokuen (from 1,800 yen).</li>'
      +'<li>Late-night and early-morning rides cost extra.</li>'
      +'<li><b>On foot:</b> Omicho to the castle&rsquo;s Otemon Gate about 9 min; Kenrokuen&rsquo;s Katsurazaka gate to Higashi Chaya about 20 min.</li></ul>'
      +src('Kanazawa City Tourism Association and Ishikawa Prefecture')+more('#getting-around');
  }
  function airHTML(){
    return '<p class="n2"><b>Komatsu Airport bus:</b> West Exit, stand 3. About 40 min, 1,400 yen (child 700).</p>'
      +'<ul class="pl"><li>From the airport it leaves about 15 min after each flight arrives (not all flights). Some runs go on to Korinbo (about 55 min).</li>'
      +'<li>To the airport, departures are timed to the flights: the timetable was not confirmed, so check at the West Exit or the Tourist Information Center.</li>'
      +'<li>Ticket machine at the stop, or pay cash when you get off.</li></ul>'
      +src('Komatsu Airport')+more('#airport');
  }
  function shiraHTML(){
    return '<p class="n2"><b>Shirakawa-go:</b> highway bus from Kanazawa Station, about 1 h 15 to 1 h 25, <b>2,900 yen</b> one way.</p>'
      +'<ul class="pl"><li><b>Every run needs a reservation</b> (from 1 Dec 2026): 076-234-0123 (9:00 to 18:00) or online on Japan Bus Online.</li>'
      +'<li><b>From Kanazawa:</b> 8:10, 8:40, 9:10, 9:40, 11:10, 13:00, 13:20, 14:00, 16:00. The 15:00 goes straight to Takayama and does not stop at Shirakawa-go.</li>'
      +'<li><b>Back:</b> 8:50 to 17:30 from Shirakawa-go (the last arrives 18:45).</li>'
      +'<li>Delays of two hours or more can happen (parking queues, heavy snow, road closures).</li></ul>'
      +src('Nohi Bus')+more('#shirakawa-go')
      +'<p class="sm"><a href="/blog/shirakawa-go?src=pk_kanazawa">Our Shirakawa-go guide</a> (needs internet)</p>';
  }
  /* Trains tab */
  function tokyoHTML(){
    return '<p class="n2"><b>Hokuriku Shinkansen to Tokyo</b> (JR East weekday timetable, December 2026):</p>'
      +'<ul class="pl"><li><b>First:</b> Kagayaki 500, 6:02 (track 11), Tokyo 8:29. First Hakutaka 552, 6:16 (track 12).</li>'
      +'<li><b>Last:</b> Hakutaka 578, 20:20 (track 12), Tokyo 23:24; Kagayaki 518, 21:03 (track 12), Tokyo 23:32.</li>'
      +'<li><b>From Tokyo:</b> first Kagayaki 501, 6:16, here 8:43; last Kagayaki 519, 21:04, here 23:30.</li>'
      +'<li><b>Kagayaki:</b> about 2 h 30, all seats reserved. <b>Hakutaka:</b> about 3 h, more stops, some non-reserved cars.</li>'
      +'<li>Some trains run on set days only: check yours.</li></ul>'
      +src('JR East')+more('#getting-there');
  }
  function kansaiHTML(){
    return '<p class="n2"><b>Kyoto and Osaka:</b> Shinkansen to <b>Tsuruga</b>, then the limited express <b>Thunderbird</b>. About 2 h in all.</p>'
      +'<ul class="pl"><li>Osaka: 2 h 9 min (tourism association). Kyoto: about 2 h (JNTO).</li>'
      +'<li>Every Thunderbird seat is reserved: book before you board.</li>'
      +'<li>At Tsuruga, put <b>all your paper tickets into the transfer gate together</b>. IC card or mobile pass: touch to pass. Tickets bought on the train: see the staff.</li>'
      +'<li>The last train to Kyoto and Osaka was not confirmed: ask at a JR ticket office.</li></ul>'
      +src('JR West, JNTO and the Kanazawa City Tourism Association')+more('#getting-there');
  }
  function nagoyaHTML(){
    return '<ul class="pl"><li><b>Nagoya:</b> Shinkansen to Tsuruga, limited express <b>Shirasagi</b> to Maibara, then the Tokaido Shinkansen: about 40 min + 2 h + 30 min. The Shirasagi is all reserved.</li>'
      +'<li><b>Express buses</b> to Nagoya about 3 h 50, Kyoto 4 h 30, Osaka 6 h.</li></ul>'
      +src('Kanazawa City Tourism Association and JR West')+more('#getting-there');
  }
  function jrpHTML(){
    return '<p class="n2">The <b>Japan Rail Pass</b> covers the Kagayaki and the Hakutaka (GranClass costs extra).</p>'
      +'<ul class="pl"><li><b>Hokuriku Arch Pass</b>, 7 days, 35,000 yen (child 17,500): Tokyo to Tsuruga on the Hokuriku Shinkansen and the Thunderbird; not the Tokaido or Sanyo Shinkansen.</li>'
      +'<li><b>Kansai-Hokuriku Area Pass</b>, 7 days, 19,000 yen: Tsuruga to Joetsu-Myoko and the Thunderbird; not to Tokyo.</li>'
      +'<li><b>Hokuriku Area Pass</b>, 4 days, 7,000 yen: non-reserved seats only, so not the Kagayaki.</li>'
      +'<li><b>HOKURIKU One-way Ticket:</b> Osaka to Kanazawa 8,000 yen, Kyoto 6,500 yen.</li>'
      +'<li>JR West&rsquo;s passes: foreign passport, &ldquo;Temporary Visitor&rdquo; status. IR Ishikawa: Japan Rail Pass only for the whole Kanazawa to Tsubata section.</li></ul>'
      +src('the Japan Rail Pass site and JR West')+more('#getting-there');
  }
  function tracksHTML(){
    return '<ul class="pl"><li><b>To Tokyo:</b> tracks 11 and 12. <b>From Tokyo:</b> tracks 13 and 14 (JR East, December 2026). Tracks can change.</li>'
      +'<li><b>IR Ishikawa Railway</b> (former JR line) to Komatsu (580 yen) and Kaga-Onsen (880 yen); ticket window 7:00 to 20:00.</li>'
      +'<li>The Hokuriku Railroad Asanogawa Line has its own station next door.</li>'
      +'<li>JR ticket office: near the Anto East Entrance. Its hours, and JR lost property, were not confirmed.</li></ul>'
      +src('JR East, IR Ishikawa Railway and the Kanazawa City Tourism Association')+more('#layout');
  }
  /* Sights tab */
  function kenHoursHTML(){
    return '<p class="n2"><b>Kenrokuen</b> is open every day.</p>'
      +'<ul class="pl"><li><b>1 Mar to 15 Oct:</b> 7:00 to 18:00, last entry 17:30.</li>'
      +'<li><b>16 Oct to end of Feb:</b> 8:00 to 17:00, last entry 16:30.</li>'
      +'<li><b>Free early entry</b> by the Renchi-mon and Zuishinzaka gates only: Nov to Feb from 6:00 and 16 to 31 Oct from 5:00 (last in 7:30); Mar and 1 Sep to 15 Oct from 5:00, Apr to Aug from 4:00 (last in 6:30). Leave 15 min before the paid opening.</li>'
      +'<li>Shigure-tei tea house: 9:00 to 16:30 (last entry 16:00), closed 29 Dec to 3 Jan.</li></ul>'
      +src('Ishikawa Prefecture')+more('#kenrokuen');
  }
  function kenFeeHTML(){
    return '<p class="n2">Adults (18+) <b>320 yen</b>, children 6 to 17 <b>100 yen</b>.</p>'
      +'<ul class="pl"><li><b>Free:</b> 65 and over with official ID showing age; disabled visitors with a certificate, and one carer.</li>'
      +'<li><b>Free days:</b> about 7 days in the cherry blossom season (late Mar to early Apr), 3 days at the Hyakumangoku Festival (early June), 14 to 16 Aug, 3 Nov, <b>31 Dec to 3 Jan</b>. Dates are posted about a week before.</li>'
      +'<li>Kenrokuen+1 ticket (with one more facility): 500 yen.</li>'
      +'<li>Cash, cards, IC cards and e-money at the window (Japanese page); the English page says cash only, so carry cash.</li></ul>'
      +src('Ishikawa Prefecture')+more('#kenrokuen');
  }
  function kenGateHTML(){
    return '<ul class="pl"><li><b>Katsurazaka gate:</b> Loop Bus stop &ldquo;Kenrokuen Garden &middot; Kanazawa Castle Park&rdquo;, about 3 min; bus stop &ldquo;Kenroku-en shita&rdquo;.</li>'
      +'<li><b>Mayumi-zaka gate:</b> bus stop &ldquo;Hirosaka&rdquo;. <b>Kodatsuno gate:</b> bus stop &ldquo;Dewa-machi&rdquo;.</li>'
      +'<li><b>Renchi-mon and Zuishinzaka:</b> the early-morning entrances.</li>'
      +'<li>Free wheelchairs at Katsura-zaka, Renchi-mon, Kodatsuno and Zuishinzaka. Office 076-234-3800.</li>'
      +'<li>No smoking, no pets, no bikes, no picnic mats. Gravel paths can be slippery.</li></ul>'
      +src('Ishikawa Prefecture and the Kenrokuen Tourism Association')+more('#kenrokuen');
  }
  function kenWinterHTML(){
    return '<ul class="pl"><li><b>Yukitsuri</b> (rope cones over the trees): put up from 1 Nov 2026, finished by about mid-December; they stay until early or mid-March.</li>'
      +'<li><b>Winter light-up 2027:</b> 6 to 10 Feb, 13, 20 and 27 Feb (provisional).</li>'
      +'<li><b>December 2026:</b> the wooden bridge by the Asahi-zakura is repaired 1 to 25 Dec, closed 9 to 21 Dec (temporary bridge).</li>'
      +'<li>Snow: free rubber boots at the Tourist Information Center in the station.</li></ul>'
      +src('Ishikawa Prefecture, the Kenrokuen Tourism Association and the Kanazawa City Tourism Association')+more('#kenrokuen');
  }
  function castleHTML(){
    return '<p class="n2"><b>Kanazawa Castle Park:</b> the grounds are <b>free</b>, open with Kenrokuen&rsquo;s hours (8:00 to 17:00 from 16 Oct to Feb).</p>'
      +'<ul class="pl"><li>Paid buildings (Hishi-yagura, Gojikken-nagaya, Hashizume-mon Tsuzuki-yagura): 9:00 to 16:30, last entry 16:00, adults 320 yen.</li>'
      +'<li><b>Evening opening:</b> every Saturday and in busy seasons, sunset to 21:00 (last entry 20:45), free.</li>'
      +'<li>The walls and gates are lit every day, sunset to 22:00.</li></ul>'
      +src('Ishikawa Prefecture')+more('#castle');
  }
  function higashiHTML(){
    return '<p class="n2"><b>Higashi Chaya:</b> Kanazawa&rsquo;s largest geisha district, laid out in 1820. Loop Bus to <b>Hashiba-cho</b>, about 5 min on foot.</p>'
      +'<ul class="pl"><li>A street: no opening hours; shops keep their own. Allow about an hour.</li>'
      +'<li><b>Shima</b> tea house: 9:30 to 17:00 (Dec to Feb; 17:30 Mar to Nov), every day, adults 500 yen.</li>'
      +'<li><b>Kaikaro</b> tea house: 10:00 to 17:00, adults 750 yen; no fixed closing days.</li>'
      +'<li>Taxi from the station about 11 min, from 1,600 yen.</li></ul>'
      +src('the Kanazawa City Tourism Association')+more('#higashi-chaya');
  }
  function goldHTML(){
    return '<p class="n2">Kanazawa makes <b>over 99%</b> of Japan&rsquo;s gold leaf.</p>'
      +'<ul class="pl"><li><b>Yasue Gold Leaf Museum</b> (city): 9:30 to 17:00, last entry 16:30, 310 yen, students free. Closed Tuesdays and 1, 7 to 11, 15, 22, 29 to 31 Dec; 1 to 5, 12, 19, 26 Jan. From Hashibacho, 3 to 4 min.</li>'
      +'<li><b>Gold leaf shops and workshops</b> in and near Higashi Chaya: some workshops by reservation only; each shop keeps its own hours.</li>'
      +'<li>Gold leaf crafts are also sold in the station&rsquo;s shopping complex.</li></ul>'
      +src('Kanazawa City, the Kanazawa City Tourism Association and JNTO')+more('#higashi-chaya');
  }
  function mannersHTML(){
    return '<ul class="pl"><li><b>Geisha:</b> no photos without their consent, and do not speak to them in the street.</li>'
      +'<li><b>Tea houses:</b> wear socks, never barefoot. On rainy days, bring a spare pair.</li>'
      +'<li><b>Shops:</b> ask before you take photos.</li>'
      +'<li>Do not eat while walking: ask where you can eat. Few bins: carry a small bag for rubbish.</li></ul>'
      +src('the Kanazawa City Tourism Association')+more('#higashi-chaya');
  }
  function omichoHTML(){
    return '<p class="n2"><b>Omicho Market:</b> about 170 shops, seafood from the Sea of Japan.</p>'
      +'<ul class="pl"><li>About 9:00 to 16:00, varying by shop. More shops close on <b>Wednesdays</b>; closed over New Year.</li>'
      +'<li>Bus to &ldquo;Musashigatsuji &middot; Omicho Market&rdquo;, 1 min on foot; or about 15 min on foot from the station.</li></ul>'
      +src('the Kanazawa City Tourism Association and Omicho Market')+more('#omicho');
  }
  function addTiles(id,list){
    var box=$(id);
    list.forEach(function(n,k){
      var b=document.createElement('button'); b.type='button'; b.className='tile c'+(k%3);
      var ic=document.createElement('span'); ic.className='ic'; ic.setAttribute('aria-hidden','true'); ic.textContent=n[0];
      var tx=document.createElement('span'); tx.className='tx'; tx.textContent=n[1]; b.appendChild(ic); b.appendChild(tx);
      b.addEventListener('click',function(){ openInfo(n[0],n[1],n[2](),b); }); box.appendChild(b);
    });
  }
  addTiles('busTiles',[['\\uD83D\\uDE8C','Loop Bus',loopHTML],['\\uD83E\\uDDED','Which stop for which sight',stopsHTML],['\\uD83C\\uDFAB','ONE DAY PASS',passHTML],['\\uD83D\\uDCB3','IC cards: where not',icHTML],['\\uD83C\\uDF19','Saturday Light-up Bus',lightHTML],['\\uD83D\\uDE95','Taxis and walking',taxiHTML],['\\u2708\\uFE0F','Komatsu Airport bus',airHTML],['\\uD83C\\uDFD4\\uFE0F','Shirakawa-go bus',shiraHTML]]);
  addTiles('trainTiles',[['\\u23F0','To Tokyo: first and last',tokyoHTML],['\\uD83D\\uDE86','Kyoto and Osaka',kansaiHTML],['\\uD83C\\uDFAB','Passes',jrpHTML],['\\uD83D\\uDE84','Nagoya and buses',nagoyaHTML],['\\uD83D\\uDEAA','Tracks and lines',tracksHTML]]);
  addTiles('sightTiles',[['\\uD83D\\uDD52','Kenrokuen: hours',kenHoursHTML],['\\uD83D\\uDCB4','Kenrokuen: tickets, free days',kenFeeHTML],['\\uD83D\\uDEAA','Kenrokuen: gates',kenGateHTML],['\\u2744\\uFE0F','Kenrokuen in winter',kenWinterHTML],['\\uD83C\\uDFEF','Kanazawa Castle Park',castleHTML],['\\uD83C\\uDFEE','Higashi Chaya',higashiHTML],['\\u2728','Gold leaf',goldHTML],['\\uD83D\\uDE47','Manners',mannersHTML],['\\uD83D\\uDC1F','Omicho Market',omichoHTML]]);
  /* tabs */
  var tabs=[].slice.call(document.querySelectorAll('.tabs button'));
  function go(name,focus){
    hideAll();
    tabs.forEach(function(b){ var on=b.getAttribute('data-tab')===name; b.setAttribute('aria-selected',on?'true':'false'); b.tabIndex=on?0:-1; $('p-'+(b.getAttribute('data-tab')==='arrive'?'arrive':b.getAttribute('data-tab'))).hidden=!on; });
    $('panels').scrollTop=0;
    try{ history.replaceState(null,'','#'+name); }catch(e){}
    if(focus){ var cur=tabs.filter(function(b){return b.getAttribute('data-tab')===name;})[0]; if(cur) cur.focus(); }
  }
  tabs.forEach(function(b,i){
    b.addEventListener('click',function(){ go(b.getAttribute('data-tab')); });
    b.addEventListener('keydown',function(e){ var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0; if(d){ e.preventDefault(); go(tabs[(i+d+tabs.length)%tabs.length].getAttribute('data-tab'),true); } });
  });
  var h=(location.hash||'').replace('#',''); go(/^(find|buses|trains|sights|help)$/.test(h)?h:'find');
  function kenGoHTML(){
    return '<p class="n2">Leave by the <b>East Exit</b> (the Kenrokuen Exit, under the drum gate) and take the <b>Loop Bus</b> (220 yen) to &ldquo;Kenrokuen Garden &middot; Kanazawa Castle Park&rdquo;: about 3 min on foot to the Katsurazaka gate. Taxi: about 10 to 15 min, from about 1,800 yen.</p>';
  }
  $('domeBtn').addEventListener('click',function(){ try{ pgTrack('pg_tile',{tab:'find',item:'kenrokuen_shortcut'}); }catch(e){} openInfo('\\uD83C\\uDF33','To Kenrokuen',kenGoHTML()+kenHoursHTML(),$('domeBtn')); });
  /* offline status and install */
  var st=$('status'), saved=false;
  function paint(){
    if(!navigator.onLine){ st.className='status off'; st.textContent=saved?'Offline: saved copy':'Offline'; }
    else if(saved){ st.className='status saved'; st.textContent='Saved for offline use'; }
    else { st.className='status'; st.textContent='Online'; }
  }
  window.addEventListener('online',paint); window.addEventListener('offline',paint); paint();
  if('serviceWorker' in navigator){
    navigator.serviceWorker.register('/kanazawa-sw.js',{scope:'/kanazawa-pocket',updateViaCache:'none'})
      .then(function(){ return navigator.serviceWorker.ready; })
      .then(function(){ return caches.has('kanazawa-pocket-v1'); })
      .then(function(ok){ saved=!!ok; if(!saved){ setTimeout(function(){ caches.has('kanazawa-pocket-v1').then(function(k){ saved=!!k; paint(); }); },2500);} paint(); })
      .catch(function(){ paint(); });
  }
  /* install help: shown first, in the person's own phone type */
  var ua=navigator.userAgent||'';
  var isIOS=/iPad|iPhone|iPod/.test(ua)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
  var isAnd=/Android/.test(ua);
  var mobile=isIOS||isAnd;
  var standalone=!!(window.navigator.standalone||(window.matchMedia&&window.matchMedia('(display-mode: standalone)').matches));
  function flag(k,v){ try{ if(v===undefined) return localStorage.getItem(k); localStorage.setItem(k,v); }catch(e){} return null; }
  var strip=$('instStrip'), dp=null;
  function needed(){ return mobile&&!standalone&&flag('knzInstalled')!=='1'; }
  function refresh(){
    var n=needed(); strip.hidden=!n;
    $('instHow').hidden=!n; $('instDesk').hidden=mobile;
    if(standalone||flag('knzInstalled')==='1'){ $('install').hidden=true; }
  }
  var SHARE='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12"/><path d="M8 7l4-4 4 4"/><path d="M6 11H5a1 1 0 0 0-1 1v8a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-8a1 1 0 0 0-1-1h-1"/></svg>';
  var PLUS='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="3"/><path d="M12 8v8M8 12h8"/></svg>';
  var DOTS='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="12" cy="5" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="12" cy="19" r="2"/></svg>';
  var DOWN='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11"/><path d="M7 11l5 5 5-5"/><path d="M5 20h14"/></svg>';
  function steps(list){ return '<ol class="istep">'+list.map(function(x,i){ return '<li><span class="n">'+(i+1)+'</span>'+x[0]+'<span>'+x[1]+'</span></li>'; }).join('')+'</ol>'; }
  function openInst(){
    pgTrack('pg_install_view',{via:instVia}); instVia='help';
    var h='<p class="lede">Do this once, now, while you have signal. Then it opens like an app, even with no internet.</p>';
    if(isIOS){
      h+=steps([[SHARE,'Tap the <b>Share</b> button (a square with an arrow) in Safari'],[PLUS,'Scroll down and tap <b>Add to Home Screen</b>'],['','Tap <b>Add</b>']]);
      h+='<div class="tipbox">Cannot see Share? Tap the <b>&middot;&middot;&middot;</b> button first. Not in Safari (for example Chrome, Instagram or Facebook)? Open this page in <b>Safari</b> first.</div>';
    } else if(dp){
      h+='<button type="button" class="close" id="instGo">Install now</button>';
      h+='<div class="tipbox">Or tap the menu <b>&#8942;</b> in Chrome, then <b>Install app</b> or <b>Add to Home screen</b>.</div>';
    } else {
      h+=steps([[DOTS,'Tap the menu <b>&#8942;</b> (three dots) in Chrome'],[DOWN,'Tap <b>Install app</b> or <b>Add to Home screen</b>'],['','Tap <b>Install</b> or <b>Add</b>']]);
      h+='<div class="tipbox">Do not see it? Open this page in Chrome and try again.</div>';
    }
    h+='<div class="row2"><button type="button" class="close ghost" id="instLater">Later</button><button type="button" class="close" id="instDone">I added it</button></div>';
    $('instBody').innerHTML=h;
    lastTile=document.activeElement&&document.activeElement.focus?document.activeElement:null;
    hideAll(); inst.hidden=false; scrim.hidden=false; inst.scrollTop=0;
    var go=$('instGo'); if(go){ go.addEventListener('click',function(){ if(!dp) return; dp.prompt(); try{ dp.userChoice.then(function(r){ if(r&&r.outcome) pgTrack('pg_install_prompt',{outcome:r.outcome}); if(r&&r.outcome==='accepted') markInstalled(); }); }catch(e){} dp=null; closeSheet(); }); }
    $('instLater').addEventListener('click',closeSheet);
    $('instDone').addEventListener('click',function(){ markInstalled(); closeSheet(); });
    (go||$('instDone')).focus();
  }
  function markInstalled(){ flag('knzInstalled','1'); refresh(); }
  strip.addEventListener('click',function(){ instVia='strip'; openInst(); });
  $('instBtn').addEventListener('click',function(){ instVia='help'; openInst(); });
  /* show this to staff */
  var ASK=[
    ['basics','👋','Hello','こんにちは。','Konnichiwa.','Hello.'],
    ['basics','🙏','Thank you','ありがとうございます。','Arigatou gozaimasu.','Thank you very much.'],
    ['basics','🙇','Excuse me','すみません。','Sumimasen.','Excuse me. Or: I am sorry.'],
    ['basics','👌','No thanks','大丈夫です。','Daijoubu desu.','I am fine, no thank you.'],
    ['basics','❓','I do not understand','分かりません。','Wakarimasen.','I do not understand.'],
    ['basics','🐢','Slowly, please','ゆっくりお願いします。','Yukkuri onegai shimasu.','Please speak slowly.'],
    ['basics','🔁','Once more','もう一度お願いします。','Mou ichido onegai shimasu.','One more time, please.'],
    ['basics','⏳','One moment','ちょっと待ってください。','Chotto matte kudasai.','Please wait a moment.'],
    ['basics','✍️','Write it down','書いてください。','Kaite kudasai.','Please write it down.'],
    ['basics','🗣️','English?','英語を話せる人はいますか？','Eigo o hanaseru hito wa imasu ka?','Is there someone who speaks English?'],
    ['where','🚻','Toilet','トイレはどこですか？','Toire wa doko desu ka?','Where is the toilet?'],
    ['where','🚪','Exit','出口はどこですか？','Deguchi wa doko desu ka?','Where is the exit?'],
    ['where','➡️','Entrance','入口はどこですか？','Iriguchi wa doko desu ka?','Where is the entrance?'],
    ['where','🛗','Lift','エレベーターはどこですか？','Erebeetaa wa doko desu ka?','Where is the lift?'],
    ['where','☕','Coffee','コーヒーはどこですか？','Koohii wa doko desu ka?','Where is the coffee?'],
    ['where','💧','Water','お水はどこですか？','Omizu wa doko desu ka?','Where is the water?'],
    ['where','🏪','Konbini','コンビニはどこですか？','Konbini wa doko desu ka?','Where is a convenience store?'],
    ['where','🍜','Food','食事ができる所はどこですか？','Shokuji ga dekiru tokoro wa doko desu ka?','Where can I eat?'],
    ['where','🏧','ATM','ATMはどこですか？','Eetiiemu wa doko desu ka?','Where is an ATM?'],
    ['where','🔐','Coin locker','コインロッカーはどこですか？','Koin rokkaa wa doko desu ka?','Where are the coin lockers?'],
    ['where','ℹ️','Information','案内所はどこですか？','Annaijo wa doko desu ka?','Where is the information counter?'],
    ['where','💊','Pharmacy','薬局はどこですか？','Yakkyoku wa doko desu ka?','Where is a pharmacy?'],
    ['shop','💴','How much?','いくらですか？','Ikura desu ka?','How much is it?'],
    ['shop','👉','This one','これをください。','Kore o kudasai.','This one, please.'],
    ['shop','💳','Card OK?','カードは使えますか？','Kaado wa tsukaemasu ka?','Can I pay by card?'],
    ['shop','♨️','Heat it up','温めてください。','Atatamete kudasai.','Please heat it up.'],
    ['shop','🛍️','A bag, please','袋をください。','Fukuro o kudasai.','A bag, please.'],
    ['shop','🙅','No bag','袋はいりません。','Fukuro wa irimasen.','I do not need a bag.'],
    ['shop','🧾','Receipt','レシートをください。','Reshiito o kudasai.','A receipt, please.'],
    ['shop','🏷️','Tax-free?','免税で買えますか？','Menzei de kaemasu ka?','Can I buy this tax-free?'],
    ['shop','👗','Fitting room','試着室はどこですか？','Shichakushitsu wa doko desu ka?','Where is the fitting room?'],
    ['shop','📏','Bigger size?','もっと大きいサイズはありますか？','Motto ookii saizu wa arimasu ka?','Do you have a bigger size?'],
    ['eat','👥','Two people','二人です。','Futari desu.','Two people.'],
    ['eat','👤','One person','一人です。','Hitori desu.','One person.'],
    ['eat','📖','Menu, please','メニューをください。','Menyuu o kudasai.','The menu, please.'],
    ['eat','🔤','English menu?','英語のメニューはありますか？','Eigo no menyuu wa arimasu ka?','Do you have an English menu?'],
    ['eat','🥤','Water, please','お水をください。','Omizu o kudasai.','Water, please.'],
    ['eat','🍴','A fork','フォークをください。','Fooku o kudasai.','A fork, please.'],
    ['eat','🧾','The bill','お会計をお願いします。','Okaikei o onegai shimasu.','The bill, please.'],
    ['eat','😋','Delicious','おいしいです。','Oishii desu.','It is delicious.'],
    ['eat','🌶️','Not spicy?','辛くないものはありますか？','Karakunai mono wa arimasu ka?','Do you have something not spicy?'],
    ['eat','🥗','No meat or fish','肉と魚は食べません。','Niku to sakana wa tabemasen.','I do not eat meat or fish.'],
    ['eat','⚠️','Food allergy','食物アレルギーがあります。','Shokumotsu arerugii ga arimasu.','I have a food allergy. Write or point to what you cannot eat.'],
    ['sights','🎟️','Ticket counter','チケット売り場はどこですか？','Chiketto uriba wa doko desu ka?','Where is the ticket counter?'],
    ['sights','⏱️','Wait time','待ち時間はどのくらいですか？','Machijikan wa dono kurai desu ka?','How long is the wait?'],
    ['sights','🚶','End of the line','列の最後尾はどこですか？','Retsu no saikoubi wa doko desu ka?','Where is the end of the line?'],
    ['sights','📸','Photo, please','写真を撮っていただけますか？','Shashin o totte itadakemasu ka?','Could you take a photo of us?'],
    ['sights','🕒','Open until?','何時まで開いていますか？','Nanji made aite imasu ka?','Until what time is it open?'],
    ['sights','🪑','Place to rest','休める所はどこですか？','Yasumeru tokoro wa doko desu ka?','Where can I rest?'],
    ['sights','🗺️','Map, please','地図をください。','Chizu o kudasai.','A map, please.'],
    ['sights','👶','Stroller','ベビーカーを借りられますか？','Bebiikaa o kariraremasu ka?','Can I rent a stroller?'],
    ['sights','♿','Wheelchair rental','車いすを借りられますか？','Kuruma-isu o kariraremasu ka?','Can I rent a wheelchair?'],
    ['sights','📦','Lost and found','落とし物の窓口はどこですか？','Otoshimono no madoguchi wa doko desu ka?','Where is the lost and found?'],
    ['go','🗺️','Show on map','この場所へはどう行けばいいですか？','Kono basho e wa dou ikeba ii desu ka?','How do I get to this place? Show it on your phone.'],
    ['go','🥾','Is it far?','遠いですか？','Tooi desu ka?','Is it far?'],
    ['go','🚉','Nearest station','一番近い駅はどこですか？','Ichiban chikai eki wa doko desu ka?','Where is the nearest station?'],
    ['go','🔢','Which platform?','何番ホームですか？','Nanban hoomu desu ka?','Which platform is it?'],
    ['go','🎫','Buy a ticket','切符はどこで買えますか？','Kippu wa doko de kaemasu ka?','Where can I buy a ticket?'],
    ['go','🌙','Last train','終電は何時ですか？','Shuuden wa nanji desu ka?','What time is the last train?'],
    ['go','\U0001F68C','Loop Bus','周遊バスの乗り場はどこですか？','Shuuyuu basu no noriba wa doko desu ka?','Where is the Loop Bus stop?'],
    ['go','✈️','Komatsu Airport?','これは小松空港に行きますか？','Kore wa Komatsu Kuukou ni ikimasu ka?','Does this go to Komatsu Airport?'],
    ['go','\U0001F333','Kenrokuen?','これは兼六園に行きますか？','Kore wa Kenrokuen ni ikimasu ka?','Does this go to Kenrokuen?'],
    ['go','\U0001F689','Kanazawa Station?','これは金沢駅に行きますか？','Kore wa Kanazawa-eki ni ikimasu ka?','Does this go to Kanazawa Station?'],
    ['go','\U0001F3EE','Higashi Chaya?','ひがし茶屋街はどこですか？','Higashi Chaya-gai wa doko desu ka?','Where is the Higashi Chaya district?'],
    ['go','\U0001F4DE','Call a taxi','タクシーを呼んでください。','Takushii o yonde kudasai.','Please call a taxi.'],
    ['go','\U0001F4CD','Take me here','この住所までお願いします。','Kono juusho made onegai shimasu.','Please take me to this address. Show the address on your phone.'],
    ['stn','\U0001F684','Shinkansen?','新幹線の乗り場はどこですか？','Shinkansen no noriba wa doko desu ka?','Where is the Shinkansen platform?'],
    ['stn','\U0001F3AB','JR Pass OK?','ジャパン・レール・パスは使えますか？','Japan Reeru Pasu wa tsukaemasu ka?','Can I use the Japan Rail Pass?'],
    ['stn','\U0001F4BA','Reserve a seat','指定席をお願いします。','Shiteiseki o onegai shimasu.','A reserved seat, please.'],
    ['stn','\U0001F9F3','Big suitcase','大きなスーツケースがあります。','Ooki na suutsukeesu ga arimasu.','I have a big suitcase.'],
    ['stn','✈️','Airport bus','小松空港行きのバスはどこですか？','Komatsu Kuukou iki no basu wa doko desu ka?','Where is the bus to Komatsu Airport?'],
    ['stn','\U0001F6AA','East Exit','兼六園口（東口）はどこですか？','Kenrokuen-guchi (Higashi-guchi) wa doko desu ka?','Where is the Kenrokuen Exit (East Exit)?'],
    ['stn','\U0001F6AA','West Exit','金沢港口（西口）はどこですか？','Kanazawa-kou-guchi (Nishi-guchi) wa doko desu ka?','Where is the Kanazawa Port Exit (West Exit)?'],
    ['stn','\U0001F9F3','Left luggage','手荷物預かり所はどこですか？','Tenimotsu azukarisho wa doko desu ka?','Where is the left luggage counter?'],
    ['stn','\U0001F3AB','Bus day pass','ワンデーパスはどこで買えますか？','Wan dee pasu wa doko de kaemasu ka?','Where can I buy the ONE DAY PASS for the buses?'],
    ['stn','ℹ️','Tourist information','観光案内所はどこですか？','Kankou annaijo wa doko desu ka?','Where is the tourist information office?'],
    ['stn','\U0001F9F3','Coin lockers','コインロッカーはどこですか？','Koin rokkaa wa doko desu ka?','Where are the coin lockers?'],
    ['stn','\U0001F3E7','ATM','近くにATMはありますか？','Chikaku ni eetiiemu wa arimasu ka?','Is there an ATM near here?'],
    ['stn','\U0001F4B4','Cash only?','現金だけですか？','Genkin dake desu ka?','Is it cash only?'],
    ['stn','\U0001F4E6','Lost property','忘れ物をしました。','Wasuremono o shimashita.','I left something behind.'],
    ['help','🆘','Help me','すみません、助けてください。','Sumimasen, tasukete kudasai.','Excuse me, please help me.'],
    ['help','🤒','I feel sick','具合が悪いです。助けてください。','Guai ga warui desu. Tasukete kudasai.','I feel sick. Please help me.'],
    ['help','🚑','Ambulance','救急車を呼んでください。','Kyuukyuusha o yonde kudasai.','Please call an ambulance.'],
    ['help','🚓','Police','警察を呼んでください。','Keisatsu o yonde kudasai.','Please call the police.'],
    ['help','🏥','Hospital','病院はどこですか？','Byouin wa doko desu ka?','Where is a hospital?'],
    ['help','💊','Need medicine','薬が欲しいです。','Kusuri ga hoshii desu.','I need medicine.'],
    ['help','♿','Wheelchair','車いすをお願いします。','Kuruma-isu o onegai shimasu.','A wheelchair, please.'],
    ['help','🛂','Lost passport','パスポートをなくしました。','Pasupooto o nakushimashita.','I lost my passport.'],
    ['help','👛','Lost wallet','財布をなくしました。','Saifu o nakushimashita.','I lost my wallet.'],
    ['help','📱','Lost phone','スマホをなくしました。','Sumaho o nakushimashita.','I lost my phone.'],
    ['help','🧳','Lost bag','かばんをなくしました。','Kaban o nakushimashita.','I lost my bag.'],
    ['help','🧒','Lost child','子どもがいなくなりました。助けてください。','Kodomo ga inaku narimashita. Tasukete kudasai.','My child is missing. Please help me.']];
  var ASKC=[['basics','Basics','👋'],['where','Where is&hellip;?','📍'],['shop','Shopping','🛍️'],['eat','Eating out','🍜'],['sights','Sights','🎡'],['go','Getting around','🚆'],['stn','At the station','\U0001F689'],['help','Help','🆘']];
  var askCat='basics'; try{ var sc=localStorage.getItem('knzAskCat'); if(sc&&ASKC.some(function(c){return c[0]===sc;})) askCat=sc; }catch(e){}
  var askT=$('askTiles'), askC=$('askCats');
  function jaVoices(){ try{ return window.speechSynthesis.getVoices().filter(function(v){return /^ja/i.test(v.lang);}); }catch(e){ return []; } }
  function canSpeak(){ try{ if(!('speechSynthesis' in window)||typeof SpeechSynthesisUtterance==='undefined') return false; var all=window.speechSynthesis.getVoices(); return !all.length||jaVoices().length>0; }catch(e){ return false; } }
  function speakJp(txt){ try{ var ss=window.speechSynthesis; ss.cancel(); var u=new SpeechSynthesisUtterance(txt); u.lang='ja-JP'; u.rate=0.85; var vs=jaVoices(); if(vs.length) u.voice=vs[0]; ss.speak(u); }catch(e){} }
  try{ window.speechSynthesis.getVoices(); window.speechSynthesis.addEventListener('voiceschanged',function(){}); }catch(e){}
  function paintAsk(){
    [].forEach.call(askC.children,function(b){ b.setAttribute('aria-pressed',b.getAttribute('data-c')===askCat?'true':'false'); });
    askT.textContent=''; var n=0;
    ASK.filter(function(a){return a[0]===askCat;}).forEach(function(a){
      var b=document.createElement('button'); b.type='button'; b.className='tile c'+(n++%3);
      var ic=document.createElement('span'); ic.className='ic'; ic.setAttribute('aria-hidden','true'); ic.textContent=a[1];
      var tx=document.createElement('span'); tx.className='tx'; tx.textContent=a[2];
      b.appendChild(ic); b.appendChild(tx);
      b.addEventListener('click',function(){
        var h='<p class="jp"></p><p class="rom"></p><p class="en2"></p>'+(canSpeak()?'<p><button type="button" class="big" id="playJp" style="width:100%;font-size:1.15rem">&#128266; Play</button></p>':'');
        openInfo(a[1],'Show this, or play it',h,b);
        var q=shB.querySelectorAll('p'); q[0].textContent=a[3]; q[1].textContent=a[4]; q[2].textContent=a[5];
        var pb=$('playJp'); if(pb) pb.addEventListener('click',function(){ speakJp(a[3]); });
      });
      askT.appendChild(b);
    });
  }
  ASKC.forEach(function(c){
    var b=document.createElement('button'); b.type='button'; b.setAttribute('data-c',c[0]); var ci=document.createElement('span'); ci.className='ci'; ci.setAttribute('aria-hidden','true'); ci.textContent=c[2]; var cl=document.createElement('span'); cl.innerHTML=c[1]; b.appendChild(ci); b.appendChild(cl);
    b.addEventListener('click',function(){ askCat=c[0]; try{localStorage.setItem('knzAskCat',c[0]);}catch(e){} paintAsk(); });
    askC.appendChild(b);
  });
  paintAsk();
  /* Help: two screens (phrases, then phone numbers) */
  (function(){
    var hp1=$('hp1'), hp2=$('hp2'), htrack=$('htrack'), hpager=$('hpager'), hpage=0, hTimer=null;
    function hslide(p){
      hpage=p; if(hTimer){ clearTimeout(hTimer); hTimer=null; }
      var pn=document.querySelector('.panels'); if(pn) pn.scrollTop=0;
      var on=p?hp2:hp1, off=p?hp1:hp2;
      on.classList.remove('off'); on.removeAttribute('aria-hidden'); on.inert=false;
      off.setAttribute('aria-hidden','true'); off.inert=true;
      htrack.style.transform='translateX('+(p?'-100%':'0')+')';
      hTimer=setTimeout(function(){ off.classList.add('off'); hTimer=null; },320);
    }
    hp2.inert=true;
    $('hnav1').appendChild(pill('pgnext','\\u2192','Phone numbers','Emergency, help in English, the station',function(){ hslide(1); }));
    $('hnav2').appendChild(pill('pgback','\\u2190','Back','Say it in Japanese',function(){ hslide(0); }));
    var sx=0, sy=0, on=false;
    hpager.addEventListener('touchstart',function(e){ if(e.touches.length!==1){on=false;return;} on=true; sx=e.touches[0].clientX; sy=e.touches[0].clientY; },{passive:true});
    hpager.addEventListener('touchend',function(e){
      if(!on) return; on=false; var t=e.changedTouches[0], dx=t.clientX-sx, dy=t.clientY-sy;
      if(Math.abs(dx)>60 && Math.abs(dx)>1.6*Math.abs(dy)){ if(dx<0 && hpage===0) hslide(1); else if(dx>0 && hpage===1) hslide(0); }
    },{passive:true});
  })();
  /* send this guide */
  if(navigator.share){
    $('shareCard').hidden=false;
    $('shareBtn').addEventListener('click',function(){ try{ navigator.share({title:'Kanazawa Station Pocket Guide',url:location.origin+location.pathname+'?src=share'}); }catch(e){} });
  }
  window.addEventListener('beforeinstallprompt',function(e){ e.preventDefault(); dp=e; });
  window.addEventListener('appinstalled',function(){ pgTrack('pg_installed',{via:'browser'}); markInstalled(); if(!inst.hidden) closeSheet(); });
  /*__PG_HOOKS__*/
  refresh();
  if(needed()&&!flag('knzIntro')&&AUTO_INSTALL_SHEET){ flag('knzIntro','1'); setTimeout(function(){ if(sheet.hidden&&inst.hidden){ instVia='auto'; openInst(); } },700); }
})();
</script>
</body>
</html>
"""
_GYG_POCKET = "https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-kanazawa-pocket" % (quote("kanazawa walking tour"), GYG_PARTNER)
POCKET_HTML = (POCKET_HTML.replace("__CSS__", POCKET_CSS).replace("__FINDER_JSON__", json.dumps(FINDER_DATA, ensure_ascii=False)).replace("__KLP_JSON__", json.dumps({k: v for k, v in KLK.items() if v}))
               .replace("__PG_BOOT__", PG_BOOT).replace("/*__PG_HOOKS__*/", PG_HOOKS).replace("__GUIDE_URL__", URL)
               .replace("__GYG_POCKET__", html.escape(_GYG_POCKET)))
if re.search(r"\b(India|Indian|INR|Rs\.?|rupee|lakh|Aadhaar|UPI|VFS|BLS)\b|₹", re.sub(r"<script[^>]*>.*?</script>", "", POCKET_HTML, flags=re.S)):
    die("neutral-rule violation in the pocket guide")
for _bad in ("hakata", "Hakata", "hktTerm", "hktInstalled", "hktIntro", "hktAskCat", "Chikushi", "Tenjin", "yatai", "Yatai", "Fukuoka", "Sapporo", "airDomHTML", "yataiTiles"):
    if _bad in POCKET_HTML:
        die("leftover Hakata or Sapporo text in the Kanazawa Station Pocket Guide: %r" % _bad)
if re.search(r"__[A-Z][A-Z_]+__", POCKET_HTML):
    die("placeholder left in the Kanazawa Station Pocket Guide: %r" % re.search(r"__[A-Z][A-Z_]+__", POCKET_HTML).group(0))
for _bad in (" app.", " app ", "free Pocket", "Install the", "Install this"):
    if _bad in re.sub(r"<script[^>]*>.*?</script>", "", POCKET_HTML, flags=re.S):
        die("Pocket Guide wording rule: %r" % _bad)

POCKET_SW = """/* Kanazawa Station Pocket Guide service worker. Bump V when the page changes shape. */
var V='kanazawa-pocket-v1';
var PAGE='/kanazawa-pocket';
var SHELL=[PAGE,'/kanazawa-pocket.webmanifest','/favicon-32.png','/images/kanazawa-icon-v2-192.png','/images/kanazawa-icon-v2-512.png','/images/kanazawa-icon-v2-maskable-512.png','/images/kanazawa-apple-touch-180.png'];
self.addEventListener('install',function(e){
  e.waitUntil(caches.open(V).then(function(c){return c.addAll(SHELL);}).then(function(){return self.skipWaiting();}));
});
self.addEventListener('activate',function(e){
  e.waitUntil(caches.keys().then(function(ks){
    return Promise.all(ks.filter(function(k){return k.indexOf('kanazawa-pocket-')===0&&k!==V;}).map(function(k){return caches.delete(k);}));
  }).then(function(){return self.clients.claim();}));
});
function pageFirst(req){
  return new Promise(function(resolve){
    var done=false;
    function fromCache(){ return caches.match(PAGE).then(function(m){ if(m&&!done){done=true;resolve(m);} return m; }); }
    var t=setTimeout(fromCache,3000);
    fetch(req).then(function(res){
      clearTimeout(t);
      var cp=(res&&res.ok)?res.clone():null;
      if(!done){done=true;resolve(res);}
      if(cp){ caches.open(V).then(function(c){c.put(PAGE,cp);}); }
    }).catch(function(){
      clearTimeout(t);
      fromCache().then(function(m){ if(!m&&!done){done=true;resolve(Response.error());} });
    });
  });
}
self.addEventListener('fetch',function(e){
  var r=e.request;
  if(r.method!=='GET') return;
  var u=new URL(r.url);
  if(u.origin!==location.origin) return;
  if(r.mode==='navigate'){
    if(u.pathname!==PAGE) return;
    e.respondWith(pageFirst(r));
    return;
  }
  e.respondWith(caches.match(r).then(function(m){return m||fetch(r);}));
});
"""
POCKET_MANIFEST = json.dumps({
    "name": "Kanazawa Station Pocket Guide",
    "short_name": "Kanazawa",
    "description": "A simple Kanazawa Station helper that works offline: which exit, lockers, the Loop Bus, Kenrokuen, Higashi Chaya and the trains.",
    "start_url": POCKET_PATH,
    "scope": POCKET_PATH,
    "display": "standalone",
    "background_color": THEME,
    "theme_color": "#1a1a3e",
    "lang": "en",
    "icons": [
        {"src": "/images/kanazawa-icon-v2-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "/images/kanazawa-icon-v2-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "/images/kanazawa-icon-v2-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}, indent=2) + "\n"
PUB = os.path.join(ROOT, "public")
for _ic in ("kanazawa-icon-v2-192.png", "kanazawa-icon-v2-512.png", "kanazawa-icon-v2-maskable-512.png", "kanazawa-apple-touch-180.png"):
    if not os.path.isfile(os.path.join(PUB, "images", _ic)):
        die("pocket guide icon missing: public/images/" + _ic + " (the service worker would fail to install without it)")


# ---- anchors for the Japan guide link and the sitemap: check everything before writing anything
MARK = "kanazawa-station-guide link"
jp = open(TEMPLATE, encoding="utf-8").read()
jp_new = jp
if MARK not in jp:
    anchor = re.search(r'(<!-- hakata-station-guide link -->\s*<p>.*?</p>)', jp, re.S)
    if not anchor:
        die("anchor for the Japan guide link (Hakata Station sentence) not found: run the Hakata Station generator (w98) first")
    add = ('\n\n<!-- %s -->\n<p>Heading to Kanazawa on the Hokuriku Shinkansen? Our <a href="/blog/%s">Kanazawa Station guide</a> covers the exits, the lockers and same-day bag delivery, '
           'the Loop Bus and its day pass, the trains from Tokyo, Kyoto and Osaka, Kenrokuen&rsquo;s hours and free days, and the Higashi Chaya tea house district.</p>') % (MARK, SLUG)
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
    """A plain dark title card (as hakata-station-card-680.webp): no photo, so a name and the drawn Tsuzumi-mon drum gate."""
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
            t = min(1.0, max(0.0, (x / (W * S)) * 0.55 + (y / (H * S)) * 0.45))
            px[x, y] = tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3))
    d = ImageDraw.Draw(im)
    big = ImageFont.truetype(fb, 46 * S)
    small = ImageFont.truetype(fr, 21 * S)
    d.text((44 * S, 112 * S), "Kanazawa", font=big, fill=(255, 255, 255))
    d.text((44 * S, 166 * S), "Station", font=big, fill=(255, 255, 255))
    d.text((46 * S, 238 * S), "Kenrokuen, Higashi Chaya, Loop Bus", font=small, fill=(201, 209, 240))
    # the Tsuzumi-mon drum gate: a flat roof on two pillars shaped like hand drums (wide at top and bottom, narrow in the middle)
    wood, dark, light, ink = (200, 146, 42), (122, 85, 20), (255, 209, 102), (15, 15, 35)
    ox, oy = 452 * S, 70 * S

    def P(x, y):
        return (ox + x * S, oy + y * S)

    def pillar(cx):
        pts = []
        for i in range(21):   # left edge, top to bottom, then the right edge back up
            y = 34 + i * 7
            w = 22 - 12 * (1 - abs((y - 104) / 70.0)) ** 1.5
            pts.append(P(cx - w, y))
        for i in range(20, -1, -1):
            y = 34 + i * 7
            w = 22 - 12 * (1 - abs((y - 104) / 70.0)) ** 1.5
            pts.append(P(cx + w, y))
        d.polygon(pts, fill=wood)
        for y in (48, 72, 96, 120, 144, 166):
            d.line(P(cx - 16, y) + P(cx + 14, y + 8), fill=dark, width=3 * S)
    d.rectangle(P(0, 18) + P(190, 30), fill=dark)
    d.rectangle(P(12, 30) + P(178, 35), fill=(94, 65, 16))
    pillar(46)
    pillar(144)
    d.line(P(-6, 176) + P(230, 176), fill=(0, 201, 167), width=5 * S)
    d.ellipse(P(178, -6) + P(196, 12), fill=light)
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
for _name, _content in (("kanazawa-pocket.html", POCKET_HTML), ("kanazawa-sw.js", POCKET_SW), ("kanazawa-pocket.webmanifest", POCKET_MANIFEST)):
    _p = os.path.join(PUB, _name)
    _old = open(_p, encoding="utf-8").read() if os.path.isfile(_p) else None
    if _old != _content:
        open(_p, "w", encoding="utf-8").write(_content)
        changed.append("%s (%s bytes)" % (_name, len(_content.encode("utf-8"))))
if jp_new != jp:
    open(TEMPLATE, "w", encoding="utf-8").write(jp_new)
    changed.append("japan-travel-packing-guide.html (link added)")
if sm != orig:
    open(SITEMAP, "w", encoding="utf-8").write(sm)
    changed.append("sitemap.xml")

print("changed:" if changed else "nothing to do (already applied)")
for c in changed:
    print("  - " + c)

