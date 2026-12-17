#!/usr/bin/env python3
"""w205: build public/thailand.html, the Thailand travel hub (16 Dec 2026, B304).

Owner, 16 Dec 2026: "start the Thailand hub ... Japan hub page code need not be touched ... it is for inspiration."
So this page shares nothing with w73 (the /japan hub). Like /pocket-guides (w129) and the 404 page (w178), the head, top
menu and footer come from public/about.html (already post-processed: w76 menu, w128 social row, w137 icon), so they stay
in step. The page's own part (styles scoped under .th, the Ask Packy box, the fact cards and the script) lives in
tools/thailand_hub_body.html: edit it there, not in public/thailand.html. The hero (since 16 Dec 2026, after the /japan hub's) is tools/thailand_hero.py
(the Thailand guide's), the tours card is tools/tours_card.py with campaign ps-thailandhub-tours.

Every fact on the page comes from docs/research/thailand/*-sources.md (official sources, read 16 Dec 2026), the same
notes Packy answers from (w204 builds api/_thailand_kb.js; node tools/thailand_eval.mjs checks the search). Entry
rules are hedged ("check current rules", "PackSmart is not a visa agent"). No prices in the body except official
transport fares with their operator and checked date (D64); the Grand Palace and Wat Pho are "a fee". No outbound
links (D59): official sites are named in plain text.

Packy loads through w75 (data-country="thailand"); re-run w75 after this script. Then w137, w97, w72, w175, w200, w195,
w196, w199 and tools/check_jsonld.py. Adds /thailand to sitemap.xml once. Idempotent and asserting.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
OUT = os.path.join(PUB, "thailand.html")
URL = "https://www.packsmartapp.com/thailand"
sys.path.insert(0, os.path.join(ROOT, "tools"))
import tours_card  # noqa: E402
import tile_icons  # noqa: E402
import thailand_page as tp  # noqa: E402
import thailand_visa_block  # noqa: E402
import thailand_hero  # noqa: E402
import budget_banner_th  # noqa: E402

TITLE = "Thailand Travel Hub: Visa, Bangkok Airports and Transport | PackSmart"
DESC = ("Thailand from official sources: the 30-day visa exemption, the TDAC, Bangkok's airports, BTS and MRT, "
        "scams, laws and seasons. Checked 16 December 2026.")
TR = ("https://www.tourradar.com/d/thailand?utm_source=partner-traveller-1471305&amp;utm_medium=ambassador"
      "&amp;utm_campaign=ps-thailandhub-tours")


W = "w205"
LD = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebPage","name":"Thailand travel hub",'
      '"url":"%s","description":%s,"dateModified":"2026-12-16","inLanguage":"en",'
      '"publisher":{"@type":"Organization","name":"PackSmart","url":"https://www.packsmartapp.com/"}}</script>\n'
      '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
      '{"@type":"ListItem","position":1,"name":"Home","item":"https://www.packsmartapp.com/"},'
      '{"@type":"ListItem","position":2,"name":"Thailand","item":"%s"}]}</script>\n') % (URL, '"' + DESC.replace('"', '\\"') + '"', URL)

css, body, script = tp.split_part(W, tp.HUB_PART)
css = tp.look_css(W, css)
body = tp.garland(W, body)
for name in re.findall(r"\{\{ICON:(\w+)\}\}", body):
    if name not in tile_icons.DRAW:
        tp.die(W, "tile_icons has no drawing called " + name)
    body = body.replace("{{ICON:%s}}" % name, tile_icons.DRAW[name])
for ph in ("<!--VISA-->", "<!--HERO-->", "<!--TOURS-->", "<!--BUDGET-->"):
    if body.count(ph) != 1:
        tp.die(W, "tools/thailand_hub_body.html: the %s placeholder was not found once" % ph)
body = body.replace("<!--VISA-->", thailand_visa_block.block(tile_icons.DRAW), 1)
body = body.replace("<!--BUDGET-->", budget_banner_th.html("hub_thailand"), 1)
body = tp.backdrop_html() + body
body = body + budget_banner_th.FLOAT  # the floating Trip planner ticket (B306)
body = body.replace("{{FACE}}", thailand_hero.packy_face(), 1)
# the Ask box moves up into the hero, on the pattern, like the /japan hub's (owner, 16 Dec 2026)
i_ask = body.find('<section class="th-ask"'); j_ask = body.find("</section>", i_ask) + len("</section>")
if i_ask < 0 or j_ask < i_ask:
    tp.die(W, "the Ask Packy section was not found")
ask_html, body = body[i_ask:j_ask], body[:i_ask] + body[j_ask:]
body = body.replace("<!--HERO-->", thailand_hero.html(tile_icons.DRAW["passport"], ask_html), 1)
script = script.rstrip() + "\n" + thailand_hero.JS
body = body.replace("<!--TOURS-->", tours_card.card(
    "tours-thailandhub", TR, "Thailand", "Rather not book every train and hotel yourself?",
    "Compare guided multi-day Thailand tours: a set route you book once. Check what each tour includes.",
    "Compare Thailand tours"), 1)
css = css.replace("</style>", budget_banner_th.CSS + thailand_hero.CSS + "</style>", 1)
tp.no_outbound(W, body, ("www.tourradar.com", "airalo.tpx.li", "airalo.tpo.lu", "tpo.lu", "safetywing.com", "www.trip.com", "www.getyourguide.com"))
page = tp.assemble(W, TITLE, DESC, URL, LD, css, body, script)
changed = tp.write(OUT, page)
tp.sitemap(W, URL)
# (B314) privacy policy: the Thailand visa check's email sits with the Japan one (marker th-visa-email-privacy)
PV = os.path.join(ROOT, "public", "privacy-policy.html")
pv = open(PV, encoding="utf-8").read()
if "th-visa-email-privacy" not in pv:
    a = 'or our <span id="visa-email-privacy"></span>Japan visa check to email you your visa check'
    if pv.count(a) != 1:
        tp.die(W, "privacy policy: the Japan visa check sentence was not found once")
    pv = pv.replace(a, 'or our <span id="visa-email-privacy"></span>Japan visa check or <span id="th-visa-email-privacy"></span>Thailand visa check to email you your visa check', 1)
    open(PV, "w", encoding="utf-8").write(pv)
    print("w205: privacy policy line for the Thailand visa email added")
print("w205 done. /thailand%s" % (" (written)" if changed else ""))
