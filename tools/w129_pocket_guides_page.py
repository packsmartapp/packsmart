#!/usr/bin/env python3
"""
w129: the /pocket-guides page, every Pocket Guide in one list (owner, 2 Dec 2026: the hub's "See all 16 pocket guides"
button, from w46 and w47, linked to /pocket-guides, which did not exist; with 16 Japan guides the hubs show 12).

Built from tools/pocket_guides.json, grouped by country and then by the registry's stop_order (Tokyo, Kyoto, ...), each a
card with the guide's icon, name, type and blurb, linking to /<key>-pocket?src=all. The head, top menu and footer come
from public/about.html (already post-processed: w76 menu, w128 social row), with this page's own title, description,
canonical and share tags; the About page's own sections are not copied. Wording rules: "Pocket Guides", never "app" or
"free"; "No app, works offline", "Add it to your Home Screen". No partner links.

Also adds the page to sitemap.xml once. Idempotent (rebuilt whole each run) and asserting (aborts without writing if an
About anchor is missing). Run after w48 (the guides' registry is final), before w76:
    python3 tools/w129_pocket_guides_page.py
"""
import html
import json
import os
import re
import sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
OUT = os.path.join(PUB, "pocket-guides.html")
URL = "https://www.packsmartapp.com/pocket-guides"


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


reg = json.load(open(os.path.join(ROOT, "tools", "pocket_guides.json"), encoding="utf-8"))
guides = reg["guides"]
if not guides:
    die("no guides in the registry")
for g in guides:
    if not os.path.isfile(os.path.join(PUB, g["key"] + "-pocket.html")):
        die("guide page missing: %s-pocket.html" % g["key"])
    if not os.path.isfile(os.path.join(PUB, "images", g["icon"])):
        die("guide icon missing: images/" + g["icon"])

# The emailed words (api/email-chat.js, POCKET_ICONS) show every guide's icon: fail if one is missing there (4 Dec 2026).
_mail = open(os.path.join(ROOT, "api", "email-chat.js"), encoding="utf-8").read()
for g in guides:
    if "['%s', " % g["key"] not in _mail:
        die("api/email-chat.js POCKET_ICONS lacks the %s guide" % g["key"])

# The Thailand guides (16 Dec 2026, B309): built by w207 and w208, not in the registry (a dozen Japan scripts read it),
# listed here so the page shows every guide. Their email card comes later, so no POCKET_ICONS check for them yet.
THAI = [
    {"key": "bkk", "name": "Suvarnabhumi Airport", "type": "Airport", "rank": -1, "country": "Thailand", "stop": "Bangkok",
     "icon": "bkk-icon-192.png", "blurb": "Arrival steps, the train, taxis and buses into Bangkok, ATMs, SIM cards and help numbers."},
    {"key": "dmk", "name": "Don Mueang Airport", "type": "Airport", "country": "Thailand", "stop": "Bangkok",
     "icon": "dmk-icon-192.png", "blurb": "Which terminal, the Red Line, buses and taxis, ATMs, SIM cards, connections and help."},
    {"key": "hkt", "name": "Phuket Airport", "type": "Airport", "country": "Thailand", "stop": "Phuket",
     "icon": "hkt-icon-192.png", "blurb": "The Smart Bus to Patong and the beaches, the bus to Phuket Town, taxis, ATMs, SIM cards and help."},
    {"key": "cnx", "name": "Chiang Mai Airport", "type": "Airport", "country": "Thailand", "stop": "Chiang Mai",
     "icon": "cnx-icon-192.png", "blurb": "Opening hours, the City Bus, vans and taxis into the old city, ATMs, SIM cards and help."},
]
for g in THAI:
    if not os.path.isfile(os.path.join(PUB, g["key"] + "-pocket.html")):
        die("guide page missing: %s-pocket.html" % g["key"])
    if not os.path.isfile(os.path.join(PUB, "images", g["icon"])):
        die("guide icon missing: images/" + g["icon"])
guides = guides + THAI

about = open(os.path.join(PUB, "about.html"), encoding="utf-8").read()
i_hero = about.find("<!-- HERO -->")
i_foot = about.find('<footer class="footer">')
if i_hero < 0 or i_foot < 0 or i_foot < i_hero:
    die("about.html: the HERO comment or the footer was not found")
head, tail = about[:i_hero], about[i_foot:]

N = len(guides)
TITLE = "Pocket Guides: Japan and Thailand Stations and Airports | PackSmart"
DESC = ("All %d PackSmart Pocket Guides for Japan's stations and airports and Thailand's airports: exits, cash, SIM and help. "
        "No app, works offline once added to your Home Screen.") % N


def swap(s, rx, new, what):
    s2, n = re.subn(rx, lambda m: new, s, count=1)
    if n != 1:
        die("about.html head: %s not found" % what)
    return s2


head = swap(head, r"<title>[^<]*</title>", "<title>%s</title>" % html.escape(TITLE, quote=False), "title")
head = swap(head, r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % html.escape(DESC), "description")
head = swap(head, r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % URL, "canonical")
head = swap(head, r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % html.escape(TITLE), "og:title")
head = swap(head, r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % html.escape(DESC), "og:description")
head = swap(head, r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % URL, "og:url")
head = swap(head, r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % html.escape(TITLE), "twitter:title")
head = swap(head, r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % html.escape(DESC), "twitter:description")
# the About page's own structured data does not describe this page
head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", head, flags=re.S)

CSS = """<style id="pg-all-css">
.pga{max-width:1080px;margin:0 auto;padding:7.5rem 1.25rem 3rem;font-family:'DM Sans',sans-serif;color:#333}
.pga-hero{text-align:center;max-width:720px;margin:0 auto 2rem}
.pga-hero h1{font-size:clamp(1.8rem,4vw,2.6rem);color:#0f0f23;margin:.4rem 0 .8rem;line-height:1.2}
.pga-hero p{color:#555;line-height:1.6;margin:0 0 .6rem}
.pga-pill{display:inline-block;background:#e6faf6;color:#0a8f78;font-weight:700;font-size:.85rem;padding:6px 14px;border-radius:999px}
.pga h2{font-size:1.25rem;color:#0f0f23;margin:2rem 0 .8rem;padding-bottom:6px;border-bottom:2px solid #e6faf6}
.pga-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px}
.pga-card{display:flex;gap:12px;align-items:flex-start;background:#fff;border:1px solid #e6ece9;border-radius:14px;padding:14px;
 text-decoration:none;color:#333;box-shadow:0 2px 10px rgba(15,15,35,.04);transition:border-color .15s,box-shadow .15s}
.pga-card:hover,.pga-card:focus-visible{border-color:#00C9A7;box-shadow:0 4px 16px rgba(0,201,167,.15)}
.pga-card img{width:56px;height:56px;border-radius:14px;flex:none}
.pga-card b{display:block;color:#0f0f23;font-size:1rem}
.pga-card small{display:block;color:#0a8f78;font-weight:700;font-size:.78rem;margin:1px 0 4px;text-transform:uppercase;letter-spacing:.04em}
.pga-card span{display:block;font-size:.88rem;line-height:1.45;color:#555}
.pga-how{background:#f0faf7;border-left:3px solid #00C9A7;border-radius:0 12px 12px 0;padding:16px 18px;margin:2.4rem 0 0;line-height:1.6}
.pga-how h2{border:0;margin:0 0 .4rem;padding:0}
.pga-how ol{margin:.2rem 0 0;padding-left:1.2rem}
</style>
"""
if head.count("</head>") != 1:
    die("about.html head: </head> not found once")
# The guides as an ItemList, so search and AI tools see all of them and the count (7 Dec 2026).
_ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "PackSmart Pocket Guides for Japan's stations and airports and Thailand's airports",
       "numberOfItems": N, "itemListElement": [
           {"@type": "ListItem", "position": i + 1, "name": g["name"] + " Pocket Guide",
            "url": "https://www.packsmartapp.com/%s-pocket" % g["key"]} for i, g in enumerate(guides)]}
LD = '<script type="application/ld+json">\n%s\n</script>\n' % json.dumps(_ld, ensure_ascii=False).replace("</", "<\\/")
head = head.replace("</head>", CSS + LD + "</head>", 1)

countries = (reg.get("country_order") or sorted({g["country"] for g in guides if g["country"] != "Thailand"})) + ["Thailand"]
stops = reg.get("stop_order", {})
body = ['<main class="pga">',
        '<section class="pga-hero"><span class="pga-pill">No app, works offline</span>',
        '<h1>Pocket Guides</h1>',
        '<p>%d station and airport guides for Japan and Thailand, on your phone: exits, platforms, lockers, cash, first and last trains, and where to '
        'get help. Facts come from the stations&rsquo; and airports&rsquo; own pages, each with the date we checked it.</p>' % N,
        '<p>Open one before you travel and add it to your Home Screen, and it keeps working with no signal.</p></section>']
for c in countries:
    mine = [g for g in guides if g["country"] == c]
    order = stops.get(c, [])
    by_stop = {}
    for g in mine:
        by_stop.setdefault(g.get("stop") or c, []).append(g)
    keys = [s for s in order if s in by_stop] + sorted(s for s in by_stop if s not in order)
    if len(countries) > 1:
        body.append('<h2 style="font-size:1.5rem">%s</h2>' % html.escape(c))
    for s in keys:
        body.append('<h2>%s</h2><div class="pga-grid">' % html.escape(s))
        for g in sorted(by_stop[s], key=lambda g: (g["type"] != "Airport", g.get("rank", 0), g["name"])):
            body.append('<a class="pga-card" href="/%s-pocket?src=all"><img src="/images/%s" alt="" width="56" height="56" loading="lazy">'
                        '<div><b>%s</b><small>%s</small><span>%s</span></div></a>' % (
                            g["key"], g["icon"], html.escape(g["name"]), html.escape(g["type"]), html.escape(g["blurb"])))
        body.append("</div>")
body.append('<section class="pga-how"><h2>How to keep one on your phone</h2><ol>'
            '<li>Open the guide while you have signal.</li>'
            '<li>Add it to your Home Screen (on iPhone: Share, then Add to Home Screen; on Android: the menu, then Add to Home screen).</li>'
            '<li>Open it once from the new icon while still online, and wait for &ldquo;Ready offline &#10003;&rdquo;.</li></ol></section>')
# 8 Dec 2026 (B126): a channel code on this page (agent-, yt-, wa-) goes on to the guide the reader opens, so a card
# handed out by a travel agency still counts as that agency's inside the guide; every other visit keeps src=all.
# 11 Dec 2026 (B182): so does a code from the /go link menu (yt_go, ig_go, fb_go: the platform, then _go).
body.append('<script>(function(){var m=/[?&]src=((?:agent|yt|wa)-[a-z0-9_-]{1,36}|[a-z0-9]{1,20}_go)(?:&|#|$)/.exec(location.search+"&");'
            'if(!m)return;document.querySelectorAll("a.pga-card").forEach(function(a){a.href=a.getAttribute("href").replace("src=all","src="+m[1]);});})();</script>')
body.append("</main>\n\n")

page = head + "\n".join(body) + tail
if re.search(r"\bfree\b", re.sub(r"<[^>]+>", " ", "\n".join(body)), re.I):
    die("the word 'free' in the page text (never sell the guides as free)")
old = open(OUT, encoding="utf-8").read() if os.path.isfile(OUT) else ""
if page != old:
    open(OUT, "w", encoding="utf-8").write(page)

# sitemap: add the URL once
sm_path = os.path.join(PUB, "sitemap.xml")
sm = open(sm_path, encoding="utf-8").read()
if "<loc>%s</loc>" % URL not in sm:
    if sm.count("</urlset>") != 1:
        die("sitemap.xml: </urlset> not found once")
    sm = sm.replace("</urlset>", "  <url>\n    <loc>%s</loc>\n    <lastmod>2026-12-02</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n</urlset>" % URL, 1)
    open(sm_path, "w", encoding="utf-8").write(sm)
print("w129 done. /pocket-guides with %d guides%s" % (N, "" if page == old else " (written)"))
