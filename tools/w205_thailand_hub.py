#!/usr/bin/env python3
"""w205: build public/thailand.html, the Thailand travel hub (16 Dec 2026, B304).

Owner, 16 Dec 2026: "start the Thailand hub ... Japan hub page code need not be touched ... it is for inspiration."
So this page shares nothing with w73 (the /japan hub). Like /pocket-guides (w129) and the 404 page (w178), the head, top
menu and footer come from public/about.html (already post-processed: w76 menu, w128 social row, w137 icon), so they stay
in step. The page's own part (styles scoped under .th, the Ask Packy box, the fact cards and the script) lives in
tools/thailand_hub_body.html: edit it there, not in public/thailand.html. The drawn hero is hero_scene "thai-temple"
(the Thailand guide's), the tours card is tools/tours_card.py with campaign ps-thailandhub-tours.

Every fact on the page comes from docs/research/thailand/*-sources.md (official sources, read 16 Dec 2026), the same
notes Packy answers from (w204 builds api/_thailand_kb.js; node tools/thailand_eval.mjs checks the search). Entry
rules are hedged ("check current rules", "PackSmart is not a visa agent"). No prices in the body except official
transport fares with their operator and checked date (D64); the Grand Palace and Wat Pho are "a fee". No outbound
links (D59): official sites are named in plain text.

Packy loads through w75 (data-country="thailand"); re-run w75 after this script. Then w137, w97, w72, w175, w200, w195,
w196, w199 and tools/check_jsonld.py. Adds /thailand to sitemap.xml once. Idempotent and asserting.
"""
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
OUT = os.path.join(PUB, "thailand.html")
PART = os.path.join(ROOT, "tools", "thailand_hub_body.html")
URL = "https://www.packsmartapp.com/thailand"
sys.path.insert(0, os.path.join(ROOT, "tools"))
import hero_scene  # noqa: E402
import tours_card  # noqa: E402

TITLE = "Thailand Travel Hub: Visa, Bangkok Airports and Transport | PackSmart"
DESC = ("Thailand from official sources: the 30-day visa exemption, the TDAC, Bangkok's airports, BTS and MRT, "
        "scams, laws and seasons. Checked 16 December 2026.")
DM_SANS = ('<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&display=swap" '
           'rel="stylesheet">\n')
TR = ("https://www.tourradar.com/d/thailand?utm_source=partner-traveller-1471305&amp;utm_medium=ambassador"
      "&amp;utm_campaign=ps-thailandhub-tours")


def die(msg):
    print("w205: " + msg)
    sys.exit(1)


about = open(os.path.join(PUB, "about.html"), encoding="utf-8").read()
i_hero = about.find("<!-- HERO -->")
i_foot = about.find('<footer class="footer">')
if i_hero < 0 or i_foot < 0 or i_foot < i_hero:
    die("about.html: the HERO comment or the footer was not found")
head, tail = about[:i_hero], about[i_foot:]
if head.count('<nav class="nav" id="nav">') != 1 or "<!-- ps-menu -->" not in head:
    die("about.html: the top menu (w76) was not found before the HERO comment")
if "ps-social" not in tail or "menuBtn" not in tail:
    die("about.html: the footer social row (w128) or the menu script was not found after the footer")


def swap(s, rx, new, what):
    s2, n = re.subn(rx, lambda m: new, s, count=1)
    if n != 1:
        die("about.html head: %s not found" % what)
    return s2


T, D = html.escape(TITLE), html.escape(DESC)
head = swap(head, r"<title>[^<]*</title>", "<title>%s</title>" % html.escape(TITLE, quote=False), "title")
head = swap(head, r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % D, "description")
head = swap(head, r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % URL, "canonical")
head = swap(head, r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % URL, "og:url")
head = swap(head, r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % T, "og:title")
head = swap(head, r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % D, "og:description")
head = swap(head, r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % T, "twitter:title")
head = swap(head, r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % D, "twitter:description")
head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", head, flags=re.S)
LD = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebPage","name":"Thailand travel hub",'
      '"url":"%s","description":%s,"dateModified":"2026-12-16","inLanguage":"en",'
      '"publisher":{"@type":"Organization","name":"PackSmart","url":"https://www.packsmartapp.com/"}}</script>\n'
      '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
      '{"@type":"ListItem","position":1,"name":"Home","item":"https://www.packsmartapp.com/"},'
      '{"@type":"ListItem","position":2,"name":"Thailand","item":"%s"}]}</script>\n') % (URL, '"' + DESC.replace('"', '\\"') + '"', URL)

part = open(PART, encoding="utf-8").read()
i_body = part.find("<!-- th-body -->")
i_js = part.find("<!-- th-script -->")
if i_body < 0 or i_js < i_body or '<style id="th-css">' not in part[:i_body]:
    die("tools/thailand_hub_body.html: the th-css style, th-body or th-script marker was not found")
css, body, script = part[:i_body], part[i_body:i_js], part[i_js:]

scene = hero_scene.scene("thai-temple")
if body.count("<!--SCENE-->") != 1 or body.count("<!--TOURS-->") != 1:
    die("tools/thailand_hub_body.html: the SCENE or TOURS placeholder was not found once")
body = body.replace("<!--SCENE-->", scene, 1)
body = body.replace("<!--TOURS-->", tours_card.card(
    "tours-thailandhub", TR, "Thailand", "Rather not book every train and hotel yourself?",
    "Compare guided multi-day Thailand tours: a set route you book once. Check what each tour includes.",
    "Compare Thailand tours"), 1)

if head.count("</head>") != 1 or head.count("<body") != 1:
    die("about.html head: </head> or <body> not found once")
head = head.replace("</head>", DM_SANS + LD + css + "</head>", 1)
if tail.count("</body>") != 1:
    die("about.html: </body> not found once")
tail = tail.replace("</body>", script.rstrip() + "\n</body>", 1)
page = head + body + tail

if page.count('id="nav"') != 1 or page.count('class="th"') != 1 or page.count('<footer class="footer">') != 1:
    die("thailand.html: menu, body or footer not found exactly once")
for bad in ("about-hero", "Our Story"):
    if bad in body:
        die("thailand.html: About's own content leaked in: " + bad)
# D59: the only outbound link in our part is the tours card's partner link
for m in re.finditer(r'href="(https?://[^"]+)"', body):
    if "tourradar.com" not in m.group(1):
        die("thailand.html: a non-partner outbound link in the body: " + m.group(1))

old = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
if old != page:
    open(OUT, "w", encoding="utf-8").write(page)

sm_path = os.path.join(PUB, "sitemap.xml")
sm = open(sm_path, encoding="utf-8").read()
if "<loc>%s</loc>" % URL not in sm:
    if sm.count("</urlset>") != 1:
        die("sitemap.xml: </urlset> not found once")
    sm = sm.replace("</urlset>", "  <url>\n    <loc>%s</loc>\n    <lastmod>2026-12-16</lastmod>\n    <changefreq>monthly</changefreq>\n"
                    "    <priority>0.8</priority>\n  </url>\n</urlset>" % URL, 1)
    open(sm_path, "w", encoding="utf-8").write(sm)
print("w205 done. /thailand%s" % ("" if old == page else " (written)"))
