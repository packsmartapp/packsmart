#!/usr/bin/env python3
"""w218: build public/south-korea.html, the South Korea travel hub (17 Dec 2026, B341).

Owner, 17 Dec 2026: "Start Korea hub", after the Thailand hub (w205), which this copies in shape but shares no page
code with. The head, top menu and footer come from public/about.html (tools/korea_page.py), the page's own part
(styles scoped under .kr, the Ask Packy box, the fact cards, the partner boxes and the script) lives in
tools/korea_hub_body.html: edit it there, not in public/south-korea.html. The hero (a palace hall in four seasons) is
tools/korea_hero.py; the backdrop is country_backdrops "kr" (the South Korea guide's, w172); the multi-day tours card
is tools/tours_card.py with campaign ps-koreahub-tours.

Every fact on the page comes from docs/research/korea/*-sources.md (official sources, read 17 Dec 2026), the same notes
Packy answers from (w217 builds api/_korea_kb.js; node tools/korea_eval.mjs checks the search). Entry rules are hedged
("check current rules", "PackSmart is not a visa agent"). No prices in the body except official fares and fees with
their source and checked date (D64). No outbound links (D59): official sites are named in plain text.

Packy loads through w75 (data-country="korea"); re-run w75 after this script. Then w137, w97, w72, w175, w200, w179,
w195, w196, w199 and tools/check_jsonld.py. Adds /south-korea to sitemap.xml once. Idempotent and asserting.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "public", "south-korea.html")
URL = "https://www.packsmartapp.com/south-korea"
sys.path.insert(0, os.path.join(ROOT, "tools"))
import tours_card  # noqa: E402
import tile_icons  # noqa: E402
import korea_page as kp  # noqa: E402
import korea_hero  # noqa: E402
import budget_banner_kr  # noqa: E402
import korea_visa_block  # noqa: E402

TITLE = "South Korea Travel Hub: K-ETA, Airports, Transport | PackSmart"
DESC = ("South Korea from official sources: visa-free entry and the K-ETA, Incheon to Seoul by AREX and bus, "
        "T-money, KTX, money, help numbers and seasons. Checked 17 December 2026.")
TR = ("https://www.tourradar.com/d/south-korea?utm_source=partner-traveller-1471305&amp;utm_medium=ambassador"
      "&amp;utm_campaign=ps-koreahub-tours")
W = "w218"
LD = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebPage","name":"South Korea travel hub",'
      '"url":"%s","description":%s,"dateModified":"2026-12-17","inLanguage":"en",'
      '"publisher":{"@type":"Organization","name":"PackSmart","url":"https://www.packsmartapp.com/"}}</script>\n'
      '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
      '{"@type":"ListItem","position":1,"name":"Home","item":"https://www.packsmartapp.com/"},'
      '{"@type":"ListItem","position":2,"name":"South Korea","item":"%s"}]}</script>\n') % (URL, '"' + DESC.replace('"', '\\"') + '"', URL)

# the hero's month line, from the KMA 1991-2020 normals for Seoul and the rainy-season note (money-safety-seasons)
CHIP = {
    1: "❄️ Winter: Seoul averages -1.9°C in January, its coldest month",
    2: "❄️ Winter: Seoul averages 0.7°C in February",
    3: "🌸 Spring: Seoul averages 6.1°C in March",
    4: "🌸 Spring: Seoul averages 12.6°C in April",
    5: "🌸 Spring: Seoul averages 18.2°C in May",
    6: "☀️ Summer: the rainy season reaches Seoul around 25 June",
    7: "🌧️ Summer: July is Seoul's wettest month",
    8: "☀️ Summer: August is Seoul's hottest month, 26.1°C on average",
    9: "🍁 Autumn: Seoul averages 21.6°C in September",
    10: "🍁 Autumn: Seoul averages 15.0°C in October",
    11: "🍁 Autumn: first snow in Seoul is around 20 November on average",
    12: "❄️ Winter: Seoul averages 0.2°C in December",
}
RANGES = {"spring": "Mar to May", "summer": "Jun to Aug", "autumn": "Sep to Nov", "winter": "Dec to Feb"}

css, body, script = kp.split_part(W, kp.HUB_PART)
css = kp.look_css(W, css)
body = kp.garland(W, body)
for name in re.findall(r"\{\{ICON:(\w+)\}\}", body):
    if name not in tile_icons.DRAW:
        kp.die(W, "tile_icons has no drawing called " + name)
    body = body.replace("{{ICON:%s}}" % name, tile_icons.DRAW[name])
for ph in ("<!--HERO-->", "<!--TOURS-->", "<!--VISA-->", "<!--BUDGET-->"):
    if body.count(ph) != 1:
        kp.die(W, "tools/korea_hub_body.html: the %s placeholder was not found once" % ph)
body = kp.backdrop_html() + body
body = body.replace("<!--VISA-->", korea_visa_block.block(tile_icons.DRAW), 1)  # (B344) the visa check
body = body.replace("<!--BUDGET-->", budget_banner_kr.html("hub_korea"), 1)  # (B347) the trip cost calculator
body = body + budget_banner_kr.FLOAT  # (B347) the floating Trip planner ticket
body = body.replace("{{FACE}}", korea_hero.packy_face(), 1)
i_ask = body.find('<section class="kr-ask"'); j_ask = body.find("</section>", i_ask) + len("</section>")
if i_ask < 0 or j_ask < i_ask:
    kp.die(W, "the Ask Packy section was not found")
ask_html, body = body[i_ask:j_ask], body[:i_ask] + body[j_ask:]
body = body.replace("<!--HERO-->", korea_hero.html(tile_icons.DRAW["passport"], ask_html), 1)
script = script.rstrip() + "\n" + korea_hero.js(CHIP, RANGES)
body = body.replace("<!--TOURS-->", tours_card.card(
    "tours-koreahub", TR, "South Korea", "Rather not book every train and hotel yourself?",
    "Compare guided multi-day South Korea tours: a set route you book once. Check what each tour includes.",
    "Compare South Korea tours"), 1)
css = css.replace("</style>", budget_banner_kr.CSS + korea_hero.CSS + "</style>", 1)
if "{{" in body or "<!--ARRIVE-->" in body or "<!--DAYTOURS-->" in body:
    kp.die(W, "a placeholder was left in the page")
kp.no_outbound(W, body, ("www.tourradar.com", "airalo.tpx.li", "airalo.tpo.lu", "tpo.lu", "safetywing.com", "www.trip.com", "www.getyourguide.com"))
page = kp.assemble(W, TITLE, DESC, URL, LD, css, body, script)
changed = kp.write(OUT, page)
kp.sitemap(W, URL)
# (B345) privacy policy: the South Korea visa check's email sits with the Japan and Thailand ones (kr-visa-email-privacy)
PV = os.path.join(ROOT, "public", "privacy-policy.html")
pv = open(PV, encoding="utf-8").read()
if "kr-visa-email-privacy" not in pv:
    a = 'Japan visa check or <span id="th-visa-email-privacy"></span>Thailand visa check to email you your visa check'
    if pv.count(a) != 1:
        kp.die(W, "privacy policy: the Thailand visa check sentence was not found once")
    pv = pv.replace(a, 'Japan visa check, <span id="th-visa-email-privacy"></span>Thailand visa check or <span id="kr-visa-email-privacy"></span>South Korea visa check to email you your visa check', 1)
    open(PV, "w", encoding="utf-8").write(pv)
    print("w218: privacy policy line for the South Korea visa email added")
print("w218 done. /south-korea%s" % (" (written)" if changed else ""))
