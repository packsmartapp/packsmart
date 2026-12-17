#!/usr/bin/env python3
"""w222: /where-to-stay-in-tokyo, "Where to stay in Tokyo, area by area" (17 Dec 2026, B349, owner: "start the Shinjuku
pilot"). The pilot has one area, Shinjuku; the other areas show as tabs marked "Coming soon" until their hotels are in.

Data: tools/tokyo_stays.json (areas, then hotels). Every hotel fact comes from the hotel's own website, and the airport
bus stops from the Airport Limousine's own site, as read in docs/research/tokyo-stays/<area>-stays-sources.md; the
area facts from the area's station note (docs/research/shinjuku-sources.md). No prices anywhere (they change nightly);
the tiers are by kind of hotel (hostel, capsule and business hotels; city hotels; luxury hotels), not by price.

Each hotel card: kind, the hotel's own access words, check-in and check-out, luggage, whether the airport bus stops at
the door, two or three facts, who it suits (our words), and one button "Hotel's own website" to the hotel's own site
(D88, 17 Dec 2026, owner: no booking partner on this page; the listing opens a conversation with each hotel, and a
reader sent to its own site is a direct booking it pays no commission on; an exception to D59 that w97 allows only for
the exact addresses in tools/tokyo_stays.json). The link carries utm_source=packsmartapp.com, so the hotel sees our
visits in its own analytics, and sends the referrer. A hotel that confirms its facts gets "confirmed" (the date) in the
JSON and a "Facts confirmed by the hotel" line on its card; a hotel that asks to be removed is removed; a hotel that
does not reply stays (the facts are from its own site). Each card carries
data-ps-placement="stays-<area>-<id>", so GA4's affiliate_view and affiliate_interact count views and taps per hotel
(the numbers a hotel will want to see before it pays to be featured). Area tabs and tier tabs are buttons; every card
is in the HTML (search engines read the hidden tabs too). A tab is kept in the address (#shinjuku-luxury).

Head, top menu and footer from public/about.html (like w129). Adds the URL to sitemap.xml once. Idempotent, asserting.
Run after w76 and w128 (About's menu and footer), then w137, w97, w72, w175, w200, w195, w196, w199 and
python3 -I tools/check_jsonld.py.
    python3 tools/w222_tokyo_stays.py
"""
import html
import json
import os
import re
import sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
# One generator, two pages (B359, 17 Dec 2026): Tokyo by default; "--place hakuba" builds /where-to-stay-in-hakuba from
# tools/hakuba_stays.json with Hakuba's own words (tools/w223_hakuba_stays.py runs it). Everything else is shared.
PLACES = {
    "tokyo": {
        "slug": "where-to-stay-in-tokyo", "data": "tokyo_stays.json", "name": "Tokyo",
        "title": "Where to Stay in Tokyo: Hotels by Area, Budget to Luxury | PackSmart",
        "desc": ("Tokyo hotels area by area, starting with %s: budget, premium and luxury picks with the walk from the "
                 "station, luggage help and the airport bus, from each hotel's own site."),
        "tiers": [("budget", "Budget", "Hostels, capsule hotels and simple business hotels"),
                  ("premium", "Premium", "Full-service city hotels"),
                  ("luxury", "Luxury", "Five-star hotels with the views and the service")],
        "lead": ('Pick the area first, then the hotel. For each one: how far it is from the station in the hotel&rsquo;s own words, '
                 'whether it holds your bags, and whether the airport bus stops at the door.'),
        "bus_sum": "say the airport bus stops at or near the door", "bus_label": "Airport bus",
        "how1": ('<li><b>Close to the station.</b> About ten minutes&rsquo; walk at most, in the hotel&rsquo;s own words, '
                 'spread around the sides of the station.</li>'),
        "how2": ('<li><b>Facts from the hotel itself.</b> Check-in, luggage and the airport bus, read on the hotel&rsquo;s own '
                 'website, with the date we read them.</li>'),
        "min_tier": 2, "pg_line": "exits, lockers, cash and the last trains",
    },
    "hakuba": {
        "slug": "where-to-stay-in-hakuba", "data": "hakuba_stays.json", "name": "Hakuba",
        "title": "Where to Stay in Hakuba: Hotels and Lodges by Area | PackSmart",
        "desc": ("Hakuba hotels and lodges area by area, starting with %s: budget, premium and luxury picks with the walk "
                 "to the lifts, luggage help and shuttles, from each hotel's own site."),
        "tiers": [("budget", "Budget", "Lodges, pensions, hostels and simple hotels"),
                  ("premium", "Premium", "Full-service hotels and serviced apartments"),
                  ("luxury", "Luxury", "The valley’s top hotels")],
        "lead": ('Pick the area first, then the place to stay. For each one: how far it is from the lifts or the bus stop in its '
                 'own words, whether it holds your bags, and whether it runs its own shuttle.'),
        "bus_sum": "say they run their own shuttle", "bus_label": "Own shuttle",
        "how1": ('<li><b>Close to the lifts or the bus.</b> In the areas skiers stay in, with the walk or shuttle to the '
                 'slopes in the hotel&rsquo;s own words.</li>'),
        "how2": ('<li><b>Facts from the hotel itself.</b> Check-in, luggage and shuttles, read on the hotel&rsquo;s own '
                 'website, with the date we read them.</li>'),
        # Hakuba's lodges are small: one good place can stand alone in a tier (B359; Tokyo needs two)
        "min_tier": 1, "pg_line": "the buses, the lifts and help in the valley",
    },
}
PLACE = sys.argv[sys.argv.index("--place") + 1] if "--place" in sys.argv else "tokyo"
if PLACE not in PLACES:
    print("ABORT w222: unknown place %s" % PLACE)
    sys.exit(1)
P = PLACES[PLACE]
OUT = os.path.join(PUB, P["slug"] + ".html")
URL = "https://www.packsmartapp.com/" + P["slug"]
DATA = os.path.join(ROOT, "tools", P["data"])
TITLE = P["title"]
DESC = P["desc"]  # %s: the live areas, filled below
# the hotel's own website (D88); utm tags so the hotel sees PackSmart in its own analytics
UTM = "utm_source=packsmartapp.com&amp;utm_medium=referral&amp;utm_campaign=" + P["slug"]
TIERS = P["tiers"]


def die(msg):
    print("ABORT w222: " + msg)
    sys.exit(1)


def e(s):
    return html.escape(s, quote=False)


data = json.load(open(DATA, encoding="utf-8"))
areas = data["areas"]
live = [a for a in areas if a.get("live")]
if not live:
    die("no live area in tools/%s" % P["data"])
# 17 Dec 2026 (Shibuya added): the description, summary box and skyline count every live area
def names(xs):
    xs = [x.get("short", x["name"]) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
DESC = DESC % names(live)
for k in ("reviewed", "next_review"):
    if not data.get(k):
        die("tools/%s: missing %s" % (P["data"], k))
for a in live:
    for t, _, _ in TIERS:
        n = sum(1 for h in a["hotels"] if h["tier"] == t)
        # an area may leave a tier empty when nothing passed our checks (D90, B355): it names where to look instead
        emp = a.get("empty", {}).get(t)
        if emp:
            if n:
                die("%s: %s is marked empty but has %d hotels" % (a["key"], t, n))
            for k in emp.get("see", []):
                if not any(b["key"] == k and sum(1 for h in b["hotels"] if h["tier"] == t) for b in live):
                    die("%s: empty %s points to %s, which has no live %s hotels" % (a["key"], t, k, t))
            if not emp.get("line") or not emp.get("see"):
                die("%s: empty %s needs a line and a see list" % (a["key"], t))
        elif n < P["min_tier"]:
            die("%s: only %d %s hotels" % (a["key"], n, t))
    for h in a["hotels"]:
        for k in ("id", "name", "tier", "kind", "site", "walk", "checkin", "checkout", "luggage", "facts", "suits", "url"):
            if not h.get(k):
                die("%s/%s: missing %s" % (a["key"], h.get("id"), k))
        if not re.fullmatch(r"https://[a-z0-9.-]+\.[a-z]{2,}/[^\s\"'<>&]*", h["url"]):
            die("%s/%s: url is not a plain https address" % (a["key"], h["id"]))
        if h.get("confirmed") and not re.fullmatch(r"\d{1,2} [A-Z][a-z]+ 20\d\d", h["confirmed"]):
            die("%s/%s: confirmed must be a date like 20 December 2026" % (a["key"], h["id"]))
        if re.search(r"[¥$€]|\byen\b|\bJPY\b", json.dumps(h, ensure_ascii=False), re.I):
            die("%s/%s: a price in the hotel's words" % (a["key"], h["id"]))

# ---- head, menu and footer from About (as w129) ----
about = open(os.path.join(PUB, "about.html"), encoding="utf-8").read()
i_hero, i_foot = about.find("<!-- HERO -->"), about.find('<footer class="footer">')
if i_hero < 0 or i_foot < 0 or i_foot < i_hero:
    die("about.html: the HERO comment or the footer was not found")
head, tail = about[:i_hero], about[i_foot:]


def swap(s, rx, new, what):
    s2, n = re.subn(rx, lambda m: new, s, count=1)
    if n != 1:
        die("about.html head: %s not found" % what)
    return s2


head = swap(head, r"<title>[^<]*</title>", "<title>%s</title>" % e(TITLE), "title")
head = swap(head, r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % html.escape(DESC), "description")
head = swap(head, r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % URL, "canonical")
head = swap(head, r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % html.escape(TITLE), "og:title")
head = swap(head, r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % html.escape(DESC), "og:description")
head = swap(head, r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % URL, "og:url")
head = swap(head, r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % html.escape(TITLE), "twitter:title")
head = swap(head, r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % html.escape(DESC), "twitter:description")
head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", head, flags=re.S)

FONT = '<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet" id="ts-font">\n'
CSS = """<style id="ts-css">
:root{--ts-navy:#0f0f23;--ts-ink:#1d1d35;--ts-red:#E94560;--ts-teal:#00C9A7;--ts-tealdk:#0a8f78;--ts-paper:#f7f2ea;--ts-line:#e7e2d8}
body{background:var(--ts-paper)}
/* the dark menu of the inside pages (w193), since About's copy of it sits after its HERO comment */
.nav,.nav.scrolled{background:rgba(15,15,35,.94);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border-bottom:1px solid rgba(255,255,255,.08)}
.nav .nav-brand,.nav .nav-links>a:not(.nav-cta-btn),.nav .nav-links .nav-dd-top{color:#fff}
.nav-links>a:not(.nav-cta-btn):hover,.nav-dd-top:hover{color:#5ee6cc}
@media (max-width:1024px){.nav-links.open{background:#0f0f23!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}.nav-links.open a:not(.nav-cta-btn),.nav-links.open .nav-dd-top{color:#fff!important}}
.mobile-menu-btn span{background:#fff}
.ts,.ts button{font-family:'DM Sans',sans-serif;color:#333}
.ts h1,.ts h2,.ts h3{font-family:'DM Sans',sans-serif}
.ts-hero{background:var(--ts-navy);color:#fff;padding:6.5rem max(5vw,16px) 0;position:relative;overflow:hidden}
.ts-hero-in{max-width:1080px;margin:0 auto;position:relative;z-index:1;padding-bottom:1.4rem;display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:28px;align-items:end}
.ts-sum{background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.14);border-radius:16px;padding:16px 18px;color:#e7e7f5}
.ts-sum b{display:block;font-size:2.4rem;line-height:1;color:#fff}
.ts-sum span{display:block;font-size:.9rem;margin:.2rem 0 .7rem;color:#b9bad6}
.ts-sum ul{list-style:none;margin:0;padding:0;font-size:.92rem;line-height:1.7}
.ts-sum li i{font-style:normal;color:#ff8fa3;font-weight:700}
.ts-kicker{display:inline-block;background:rgba(0,201,167,.16);color:#7ff0dc;font-weight:700;font-size:.82rem;padding:5px 12px;border-radius:999px}
.ts-hero h1{font-size:clamp(1.9rem,4.6vw,2.9rem);line-height:1.08;letter-spacing:-.02em;margin:.7rem 0 .7rem;max-width:16ch}
.ts-hero p{color:#cfd0e6;line-height:1.6;max-width:60ch;margin:0 0 .4rem;font-size:1rem}
.ts-sky{display:block;width:calc(100% + 2*max(5vw,16px));max-width:none;height:170px;margin:0 calc(-1*max(5vw,16px))}
.ts-wrap{max-width:1080px;margin:0 auto;padding:0 max(5vw,16px) 3rem}
.ts-areas{display:flex;gap:8px;overflow-x:auto;padding:18px 0 6px;scrollbar-width:none;-webkit-overflow-scrolling:touch}
.ts-areas::-webkit-scrollbar{display:none}
.ts-area{flex:none;font:700 .95rem 'DM Sans',sans-serif;border:1.5px solid var(--ts-line);background:#fff;color:var(--ts-ink);
 border-radius:999px;padding:9px 16px;cursor:pointer;white-space:nowrap}
.ts-area[aria-selected="true"]{background:var(--ts-navy);border-color:var(--ts-navy);color:#fff}
.ts-area[disabled]{cursor:default;color:#9a98a8;background:transparent}
.ts-area small{font-weight:500;font-size:.72rem;margin-left:5px}
.ts-panel{padding-top:10px}
.ts-intro{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:18px;align-items:start;margin:6px 0 18px}
.ts-intro h2{font-size:clamp(1.5rem,3.4vw,2rem);color:var(--ts-navy);margin:.2rem 0 .4rem;letter-spacing:-.01em}
.ts-intro h2 span{font-size:.6em;color:var(--ts-red);margin-left:8px;font-weight:700;white-space:nowrap;display:inline-block}
.ts-intro p{line-height:1.6;margin:0 0 .6rem}
.ts-facts{background:#fff;border:1px solid var(--ts-line);border-radius:14px;padding:14px 16px;margin:0}
.ts-facts h3{font-size:.95rem;margin:0 0 .5rem;color:var(--ts-navy)}
.ts-facts ul{margin:0;padding-left:1.1rem;line-height:1.5;font-size:.92rem}
.ts-facts li{margin:.25rem 0}
.ts-facts .ts-src{font-size:.8rem;color:#777;margin:.6rem 0 0}
.ts-pg{display:flex;gap:10px;align-items:center;margin-top:10px;background:#f0faf7;border-left:3px solid var(--ts-teal);
 border-radius:0 10px 10px 0;padding:10px 12px;font-size:.92rem;line-height:1.45}
.ts-pg img{width:40px;height:40px;border-radius:10px;flex:none}
.ts-pg a{color:var(--ts-tealdk);font-weight:700}
.ts-tiers{display:flex;gap:0;border-bottom:2px solid var(--ts-line);margin:8px 0 16px}
.ts-tier{flex:1 1 0;min-width:0;font:700 1rem 'DM Sans',sans-serif;background:none;border:0;border-bottom:3px solid transparent;
 margin-bottom:-2px;padding:10px 6px;color:#77758a;cursor:pointer}
.ts-tier[aria-selected="true"]{color:var(--ts-navy);border-bottom-color:var(--ts-red)}
.ts-tier small{display:block;font-weight:500;font-size:.74rem;color:#8a889a;margin-top:2px}
.ts-tierp p.ts-tierline{margin:0 0 12px;color:#555;font-size:.95rem}
.ts-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}
.ts-empty{grid-column:1/-1;margin:0;padding:16px 18px;background:#fff;border:1px dashed #b9c6c2;border-radius:12px;font-size:1rem;line-height:1.55}
.ts-empty a{color:#0a8f78;font-weight:700}
.ts-card{background:#fff;border:1px solid var(--ts-line);border-radius:16px;padding:16px 16px 14px;display:flex;flex-direction:column;min-width:0}
.ts-card h3{font-size:1.12rem;line-height:1.25;color:var(--ts-navy);margin:0 0 2px;text-wrap:balance}
.ts-kind{font-size:.76rem;font-weight:700;color:var(--ts-tealdk);text-transform:uppercase;letter-spacing:.04em}
.ts-walk{margin:10px 0 8px;font-size:.93rem;line-height:1.45;display:flex;gap:8px}
.ts-walk svg{flex:none;margin-top:2px}
.ts-badges{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 8px}
.ts-badge{font-size:.78rem;font-weight:700;border-radius:999px;padding:4px 9px;background:#f3f1ec;color:#4a4860}
.ts-bus{display:flex;gap:8px;align-items:flex-start;background:#eef6f4;border-radius:10px;padding:8px 10px;margin:0 0 8px;font-size:.86rem;line-height:1.4;color:#24414a}
.ts-bus svg{flex:none;margin-top:1px}
.ts-bus b{color:var(--ts-navy)}
.ts-bus small{display:block;color:#6b7c80;font-size:.76rem;margin-top:1px}
.ts-card dl{margin:0 0 8px;font-size:.88rem;line-height:1.45;display:grid;grid-template-columns:auto minmax(0,1fr);gap:3px 10px}
.ts-card dt{color:#77758a}
.ts-card dd{margin:0}
.ts-card ul{margin:0 0 8px;padding-left:1.05rem;font-size:.9rem;line-height:1.45}
.ts-suits{font-size:.88rem;color:#555;margin:0 0 10px}
.ts-suits b{color:var(--ts-navy)}
.ts-ok{display:flex;gap:6px;align-items:center;margin:-2px 0 8px;font-size:.84rem;font-weight:700;color:#0a8f78}
.ts-btn{margin-top:auto;display:block;text-align:center;background:var(--ts-red);color:#fff;font-weight:700;text-decoration:none;
 border-radius:999px;padding:10px 14px;font-size:.95rem;line-height:1.2;white-space:nowrap}
.ts-btn small{display:block;font-weight:500;font-size:.72rem;opacity:.85;margin-top:2px}
.ts-btn:hover,.ts-btn:focus-visible{background:#cf3550}
.ts-note{font-size:.84rem;color:#666;line-height:1.55;margin:18px 0 0}
.ts-how{background:#fff;border:1px solid var(--ts-line);border-radius:14px;padding:16px 18px;margin:26px 0 0;line-height:1.6}
.ts-how h2{font-size:1.15rem;margin:0 0 .4rem;color:var(--ts-navy)}
.ts-how ol{margin:.4rem 0 .8rem;padding-left:1.3rem}.ts-how li{margin:0 0 .45rem}.ts-how li b{color:var(--ts-navy)}
.ts-howlead{margin:0 0 .2rem}
.ts-review{display:flex;flex-wrap:wrap;gap:8px 18px;background:#eef6f4;border-radius:10px;padding:10px 14px;margin:0 0 .8rem;font-size:.92rem;color:#24414a}
.ts-hero .ts-rv{font-size:.9rem;opacity:.9}.ts-hero .ts-rv a{color:#fff;text-decoration:underline}
.ts-soon{background:#fff;border:1px dashed var(--ts-line);border-radius:14px;padding:22px;text-align:center;color:#666}
@media(max-width:760px){
 .ts-intro{grid-template-columns:minmax(0,1fr)}
 .ts-grid{grid-template-columns:minmax(0,1fr)}
 .ts-tier small{display:none}
 .ts-hero{padding-top:5.6rem}
 .ts-hero-in{grid-template-columns:minmax(0,1fr);gap:14px}
 .ts-sum{display:none}
 .ts-sky{height:110px}
}
</style>
"""

LD = {"@context": "https://schema.org", "@type": "ItemList",
      "name": "Where to stay in %s: hotels by area" % P["name"],
      "itemListElement": []}
pos = 0
for a in live:
    for t, _, _ in TIERS:
        for h in [h for h in a["hotels"] if h["tier"] == t]:
            pos += 1
            LD["itemListElement"].append({"@type": "ListItem", "position": pos,
                                          "item": {"@type": "Hotel", "name": h["name"],
                                                   "address": h.get("address") or "%s, Japan" % P["name"], "url": h["url"]}})
LDS = '<script type="application/ld+json">\n%s\n</script>\n' % json.dumps(LD, ensure_ascii=False).replace("</", "<\\/")
if head.count("</head>") != 1:
    die("about.html head: </head> not found once")
head = head.replace("</head>", FONT + CSS + LDS + "</head>", 1)

TICK = ('<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="#0a8f78"/>'
        '<path d="M7 12.5l3.2 3.2L17 9" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
PIN = ('<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7z" '
       'fill="#E94560"/><circle cx="12" cy="9" r="2.6" fill="#fff"/></svg>')

BUS = ('<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="3" width="16" height="15" rx="3" fill="#0a8f78"/>'
       '<rect x="6" y="6" width="12" height="5" rx="1" fill="#fff"/><circle cx="8" cy="15" r="1.4" fill="#fff"/><circle cx="16" cy="15" r="1.4" fill="#fff"/>'
       '<rect x="6" y="18" width="3" height="3" rx="1" fill="#0a8f78"/><rect x="15" y="18" width="3" height="3" rx="1" fill="#0a8f78"/></svg>')

# a drawn skyline of Shinjuku's west side towers at dusk (our own drawing)
def skyline():
    towers = [(0, 120, 70), (60, 80, 55), (110, 40, 60), (165, 95, 45), (205, 20, 70), (270, 70, 50), (315, 55, 40),
              (350, 0, 64), (410, 60, 48), (452, 30, 58), (505, 85, 42), (542, 50, 66), (604, 100, 40), (640, 35, 54),
              (690, 75, 60), (745, 15, 50), (790, 90, 44), (830, 45, 62), (888, 110, 40), (924, 60, 56), (976, 95, 48),
              (1020, 40, 60), (1076, 105, 52), (1124, 70, 46), (1166, 120, 34)]
    out = ['<svg class="ts-sky" viewBox="0 0 1200 200" preserveAspectRatio="xMidYMax slice" aria-hidden="true">',
           '<defs><linearGradient id="tsg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f0f23"/>'
           '<stop offset="1" stop-color="#2a2552"/></linearGradient></defs><rect width="1200" height="200" fill="url(#tsg)"/>',
           '<circle cx="980" cy="70" r="26" fill="#E94560" opacity=".85"/>']
    for i, (x, y, w) in enumerate(towers):
        top = 40 + y
        out.append('<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (x, top, w, 200 - top, "#1b1a3a" if i % 2 else "#24224a"))
        for wy in range(top + 10, 196, 14):
            for wx in range(x + 6, x + w - 6, 10):
                if (wx * 7 + wy * 3 + i) % 5 == 0:
                    out.append('<rect x="%d" y="%d" width="4" height="5" fill="#f5d27a" opacity=".8"/>' % (wx, wy))
    out.append('</svg>')
    return "".join(out)


# Hakuba: the Northern Alps at dusk over the valley, snow on the peaks, lit chalet windows (our own drawing)
def mountains():
    out = ['<svg class="ts-sky" viewBox="0 0 1200 200" preserveAspectRatio="xMidYMax slice" aria-hidden="true">',
           '<defs><linearGradient id="tsg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f0f23"/>'
           '<stop offset="1" stop-color="#2a2552"/></linearGradient></defs><rect width="1200" height="200" fill="url(#tsg)"/>',
           '<circle cx="980" cy="56" r="22" fill="#E94560" opacity=".85"/>']
    # far range: the peaks with snow caps
    peaks = [(-40, 150), (90, 62), (210, 120), (330, 40), (470, 110), (590, 52), (720, 104), (850, 30), (990, 96), (1110, 58), (1260, 150)]
    pts = " ".join("%d,%d" % p for p in peaks)
    out.append('<polygon points="%s 1260,200 -40,200" fill="#2f2c5c"/>' % pts)
    for (x0, y0), (x1, y1), (x2, y2) in zip(peaks, peaks[1:], peaks[2:]):
        if y1 < y0 and y1 < y2:   # a summit: a snow cap a third of the way down each side
            out.append('<polygon points="%d,%d %d,%d %d,%d %d,%d %d,%d" fill="#eef1fb" opacity=".92"/>' % (
                x1 + (x0 - x1) * .3, y1 + (y0 - y1) * .3, x1, y1, x1 + (x2 - x1) * .3, y1 + (y2 - y1) * .3,
                x1 + (x2 - x1) * .14, y1 + (y2 - y1) * .22, x1 + (x0 - x1) * .12, y1 + (y0 - y1) * .24))
    # near ridge and the snowy valley floor
    out.append('<path d="M0 160 Q150 128 300 150 T600 146 T900 152 T1200 140 V200 H0Z" fill="#1b1a3a"/>')
    out.append('<path d="M0 184 Q300 172 600 182 T1200 178 V200 H0Z" fill="#dfe4f2"/>')
    # small firs and chalets with lit windows
    for x in range(30, 1200, 74):
        h = 18 + (x * 7) % 14
        out.append('<polygon points="%d,%d %d,%d %d,%d" fill="#14132c"/>' % (x, 176 - h, x - 8, 178, x + 8, 178))
    for x in (160, 420, 640, 880, 1080):
        out.append('<rect x="%d" y="160" width="34" height="20" fill="#24224a"/><polygon points="%d,162 %d,146 %d,162" fill="#eef1fb"/>'
                   '<rect x="%d" y="166" width="7" height="7" fill="#f5d27a"/><rect x="%d" y="166" width="7" height="7" fill="#f5d27a" opacity=".7"/>'
                   % (x, x - 5, x + 17, x + 39, x + 6, x + 21))
    out.append('</svg>')
    return "".join(out)


SCENE = mountains if PLACE == "hakuba" else skyline


def summary():
    hs = [h for a in live for h in a["hotels"]]
    bus = sum(1 for h in hs if h.get("limo"))
    rows = "".join("<li><i>%d</i> %s</li>" % (sum(1 for h in hs if h["tier"] == t), label) for t, label, _ in TIERS)
    return ('<aside class="ts-sum" aria-label="On this page"><b>%d</b><span>hotels in %s so far</span><ul>%s'
            '<li><i>%d</i> %s</li></ul></aside>' % (len(hs), e(names(live)), rows, bus, P["bus_sum"]))


def card(a, h):
    sub = "stays-%s-%s" % (a["key"], h["id"])
    url = e(h["url"]) + ("&amp;" if "?" in h["url"] else "?") + UTM
    ok = ('<p class="ts-ok">%s<span>Facts confirmed by the hotel, %s</span></p>' % (TICK, e(h["confirmed"]))) if h.get("confirmed") else ""
    host = re.sub(r"^www\.", "", h["url"].split("/")[2])
    bus = h.get("limo")
    badges = []
    for b in h.get("badges", []):
        badges.append('<span class="ts-badge">%s</span>' % e(b))
    facts = "".join("<li>%s</li>" % e(f) for f in h["facts"])
    return ('<article class="ts-card" data-ps-placement="%s">'
            '<span class="ts-kind">%s</span><h3>%s</h3>%s'
            '<p class="ts-walk">%s<span>%s</span></p>'
            '%s%s'
            '<dl><dt>Check-in</dt><dd>%s</dd><dt>Check-out</dt><dd>%s</dd><dt>Luggage</dt><dd>%s</dd></dl>'
            '<ul>%s</ul>'
            '<p class="ts-suits"><b>Suits:</b> %s</p>'
            '<a class="ts-btn" href="%s" target="_blank" rel="noopener" '
            'onclick="if(window.gtag)gtag(\'event\',\'stay_click\',{area:\'%s\',hotel:\'%s\',tier:\'%s\'})">'
            'Hotel&rsquo;s own website<small>%s</small></a></article>') % (
        sub, e(h["kind"]), e(h["name"]), ok, PIN, e(h["walk"]),
        ('<p class="ts-bus">%s<span><b>%s:</b> %s<small>From the hotel&rsquo;s own site</small></span></p>' % (BUS, P["bus_label"], e(bus))) if bus else "",
        '<div class="ts-badges">%s</div>' % "".join(badges) if badges else "",
        e(h["checkin"]), e(h["checkout"]), e(h["luggage"]), facts, e(h["suits"]),
        url, a["key"], h["id"], h["tier"], e(host))


body = ['<main class="ts">',
        '<section class="ts-hero"><div class="ts-hero-in"><div><span class="ts-kicker">Hotels by area</span>',
        '<h1>Where to stay in %s</h1>' % P["name"],
        '<p>%s</p>' % P["lead"],
        '<p>Facts from each hotel&rsquo;s own website, checked %s. No prices: they change by the night, so check them '
        'on the hotel&rsquo;s own site.</p><p class="ts-rv">Reviewed every three months, last on %s. '
        '<a href="#how-we-pick">How we pick</a></p></div>%s</div>%s</section>' % (e(data["checked"]), e(data["reviewed"]), summary(), SCENE()),
        '<div class="ts-wrap">',
        '<div class="ts-areas" role="tablist" aria-label="%s areas">' % P["name"]]
for a in areas:
    if a.get("live"):
        body.append('<button class="ts-area" role="tab" id="tab-%s" aria-controls="area-%s" aria-selected="%s" data-area="%s">%s</button>'
                    % (a["key"], a["key"], "true" if a is live[0] else "false", a["key"], e(a["name"])))
    else:
        body.append('<button class="ts-area" role="tab" aria-selected="false" disabled>%s<small>soon</small></button>' % e(a["name"]))
body.append('</div>')

for a in live:
    body.append('<section class="ts-panel" id="area-%s" role="tabpanel" aria-labelledby="tab-%s"%s>'
                % (a["key"], a["key"], "" if a is live[0] else " hidden"))
    body.append('<div class="ts-intro"><div><h2>%s<span lang="ja">%s</span></h2>' % (e(a["name"]), e(a.get("jp", ""))))
    for p in a["intro"]:
        body.append("<p>%s</p>" % e(p))
    if a.get("pocket"):
        # the guide's own icon from its manifest (names differ: shinjuku-icon-192, shibuya-icon-v2-192)
        man = json.load(open(os.path.join(PUB, "%s-pocket.webmanifest" % a["pocket"]), encoding="utf-8"))
        icon = next((i["src"] for i in man["icons"] if i.get("sizes") == "192x192"), None) or die("no 192 icon for %s" % a["pocket"])
        if not os.path.isfile(os.path.join(PUB, icon.lstrip("/").split("?")[0])):
            die("icon %s missing" % icon)
        body.append('<div class="ts-pg"><img src="%s" alt="" width="40" height="40" loading="lazy">'
                    '<span>Staying here? Keep the <a href="/%s-pocket?src=stays">%s Pocket Guide</a> on your phone: %s'
                    '. No app, works offline.</span></div>' % (e(icon), a["pocket"], e(a["pocket_name"]), P["pg_line"]))
    body.append('</div><aside class="ts-facts"><h3>Good to know in %s</h3><ul>' % e(a["name"]))
    for f in a["facts"]:
        body.append("<li>%s</li>" % e(f))
    body.append('</ul><p class="ts-src">%s</p></aside></div>' % e(a["facts_source"]))
    body.append('<div class="ts-tiers" role="tablist" aria-label="%s hotels by kind">' % e(a["name"]))
    for i, (t, label, line) in enumerate(TIERS):
        n = sum(1 for h in a["hotels"] if h["tier"] == t)
        body.append('<button class="ts-tier" role="tab" id="tt-%s-%s" aria-controls="tp-%s-%s" aria-selected="%s" data-tier="%s">%s<small>%s</small></button>'
                    % (a["key"], t, a["key"], t, "true" if i == 0 else "false", t, label, ("%d hotels" % n) if n else "none yet"))
    body.append('</div>')
    for i, (t, label, line) in enumerate(TIERS):
        body.append('<div class="ts-tierp" id="tp-%s-%s" role="tabpanel" aria-labelledby="tt-%s-%s"%s><p class="ts-tierline">%s.</p><div class="ts-grid">'
                    % (a["key"], t, a["key"], t, "" if i == 0 else " hidden", e(line)))
        for h in [h for h in a["hotels"] if h["tier"] == t]:
            body.append(card(a, h))
        emp = a.get("empty", {}).get(t)
        if emp:
            see = [b for k in emp["see"] for b in live if b["key"] == k]
            links = " or ".join('<a href="#%s-%s">%s</a>' % (b["key"], t, e(b["name"])) for b in see)
            body.append('<p class="ts-empty">%s For %s nearby, see %s.</p>' % (e(emp["line"]), e(label.lower()), links))
        body.append('</div></div>')
    body.append('</section>')

body.append('<p class="ts-note">Each button goes to the hotel&rsquo;s own website, so you book with the hotel itself. '
            'We earn nothing from these links, and no hotel paid to be on this page. Hotels change their rules: check check-in '
            'times and luggage help with the hotel before you go.</p>')
# "How we pick" (17 Dec 2026, B352, owner: "an incredibly important section"): what we actually do, nothing more.
# Guest ratings are read from one major booking site (docs/research/tokyo-stays/<area>-stays-sources.md, "Guest
# ratings"); say "sites" only once a second source is read. Scores are used to pick, never shown (D89).
body.append('<section class="ts-how" id="how-we-pick"><h2>How we pick</h2>'
            '<p class="ts-howlead">Four things decide which hotels are here, and the list changes as they change.</p><ol>'
            + P["how1"] + P["how2"] +
            '<li><b>Rated well by guests.</b> We read each hotel&rsquo;s public guest rating and number of reviews on a '
            'major booking site. A hotel needs a good score from enough reviews to stay on the list.</li>'
            '<li><b>Reviewed every three months.</b> Hotels whose ratings slip drop off, and hotels guests rate well '
            'come in.</li></ol>'
            '<p class="ts-review"><span>Last reviewed: <b>%s</b></span><span>Next review: <b>%s</b></span></p>'
            '<p>No hotel can pay to be listed. A hotel can confirm its facts with us, which adds &ldquo;Facts confirmed '
            'by the hotel&rdquo; to its card, but that does not decide whether it is listed. Tiers go by kind of hotel, '
            'not by price.</p></section>' % (e(data["reviewed"]), e(data["next_review"])))
body.append('</div>')
body.append(r"""<script>(function(){
function pick(area,tier){
 var A=document.querySelectorAll('.ts-area[data-area]');var ok=false;
 A.forEach(function(b){var on=b.getAttribute('data-area')===area;if(on)ok=true;b.setAttribute('aria-selected',on);
  document.getElementById('area-'+b.getAttribute('data-area')).hidden=!on;});
 if(!ok)return;
 var P=document.getElementById('area-'+area);
 P.querySelectorAll('.ts-tier').forEach(function(b){var on=b.getAttribute('data-tier')===tier;b.setAttribute('aria-selected',on);
  document.getElementById('tp-'+area+'-'+b.getAttribute('data-tier')).hidden=!on;});
}
function cur(area){var b=document.querySelector('#area-'+area+' .ts-tier[aria-selected="true"]');return b?b.getAttribute('data-tier'):'budget';}
document.querySelectorAll('.ts-area[data-area]').forEach(function(b){b.addEventListener('click',function(){var a=b.getAttribute('data-area');
 pick(a,cur(a));try{history.replaceState(null,'','#'+a)}catch(e){}});});
document.querySelectorAll('.ts-tier').forEach(function(b){b.addEventListener('click',function(){var a=b.closest('.ts-panel').id.slice(5),t=b.getAttribute('data-tier');
 pick(a,t);try{history.replaceState(null,'','#'+a+'-'+t)}catch(e){}if(window.gtag)gtag('event','stay_tier',{area:a,tier:t});});});
function fromHash(go){var m=/^#([a-z]+)(?:-(budget|premium|luxury))?$/.exec(location.hash);if(!m)return;pick(m[1],m[2]||'budget');
 if(go){var t=document.querySelector('.ts-areas');if(t)t.scrollIntoView({block:'start'});}}
fromHash(false);window.addEventListener('hashchange',function(){fromHash(true);});
})();</script>""")
# the GA4 placement script, the same as w179's (affiliate_view per card once half on screen, affiliate_interact on a tap)
w179 = open(os.path.join(ROOT, "tools", "w179_placement_script.py"), encoding="utf-8").read()
m = re.search(r'SCRIPT = """(.*?)"""', w179, re.S)
if not m:
    die("w179's SCRIPT not found")
body.append(m.group(1))
body.append("</main>\n\n")

page = head + "\n".join(body) + tail
old = open(OUT, encoding="utf-8").read() if os.path.isfile(OUT) else ""
if page != old:
    open(OUT, "w", encoding="utf-8").write(page)

sm_path = os.path.join(PUB, "sitemap.xml")
sm = open(sm_path, encoding="utf-8").read()
if "<loc>%s</loc>" % URL not in sm:
    if sm.count("</urlset>") != 1:
        die("sitemap.xml: </urlset> not found once")
    sm = sm.replace("</urlset>", "  <url>\n    <loc>%s</loc>\n    <lastmod>2026-12-17</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n</urlset>" % URL, 1)
    open(sm_path, "w", encoding="utf-8").write(sm)
# B359: a line in the Hakuba article (w112) after "Arriving", where it says to send bags to your hotel.
# Re-run w222 --place hakuba after w112.
if PLACE == "hakuba":
    ap = os.path.join(PUB, "blog", "hakuba.html")
    art = open(ap, encoding="utf-8").read()
    if "ps-hkstays-link" not in art:
        anchor = '<h2 id="around">'
        if art.count(anchor) != 1:
            die("hakuba.html: the Getting around heading not found once")
        line = ('<p class="ps-hkstays-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;'
                'border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">Choosing a base? Our '
                '<a href="/where-to-stay-in-hakuba?src=art_hakuba" style="color:#00C9A7;text-decoration:underline;">'
                'where to stay in Hakuba</a> page lists hotels and lodges in Happo, Goryu and Tsugaike, '
                'with which ones hold your bags and which run their own shuttle.</p>\n\n')
        art = art.replace(anchor, line + anchor)
        open(ap, "w", encoding="utf-8").write(art)
        print("w222: link added to /blog/hakuba")

print("w222 done. /%s, %d live area(s), %d hotels%s" % (P["slug"], len(live), pos, "" if page == old else " (written)"))
