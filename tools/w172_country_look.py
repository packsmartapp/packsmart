#!/usr/bin/env python3
"""
w172: a fresher look for the country guides, piloted on Portugal (9 Dec 2026, owner: "with Japan mostly done ... amp up
the look, currently it looks a little old", B141, D82).

The country guides open on a dark stock-photo hero and run as one long column of headings and bullet lists. Without
changing a word of the guide's facts, this adds, per country in COUNTRIES:

  * a drawn hero scene from tools/hero_scene.py instead of the stock photo (Portugal: Lisbon with the tram, kind
    "lisbon-tram"), in the country's own colours (Portugal: azulejo blue);
  * a country band right under the hero: a strip of the country's pattern (Portugal: blue-and-white tiles), a breadcrumb
    back to the blog, the country's name and the places the guide covers, and four quick-fact chips that jump to their
    section. Each chip's words are taken from the guide's own text (QUICK), and the script stops if the guide no longer
    says it (FACT), so a chip never states something the page does not;
  * section headings with a small tile mark instead of the plain bar, coloured bullets, the four season cards in season
    colours, and the city tips as one card per city (the cards wrap the guide's own h3 sections, nothing is rewritten);
  * on wide screens (1024px and up, so iPads in landscape get it too), the country's pattern behind a white "paper" panel for the text, like the Japan
    guides (w77). Phones stay plain white.

Partner blocks, the FAQ and everything after the article are left as they are.

Idempotent: the scene, band and city cards sit between <!-- ps-country:... --> markers, the CSS is one
<style id="ps-country-css"> block, and a re-run replaces them. Stops without writing if a page, its hero, an anchor or
a quick fact is missing.

Run after the page generators and w171, before w97/w72/w137:  python3 tools/w172_country_look.py
"""
import os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hero_scene
import tile_icons
import country_backdrops
import wide_boxes

ROOT = os.getcwd()
BLOG = os.path.join(ROOT, "public", "blog")

# A blue-and-white tile, drawn here (not a copy of any real tile): a cobalt quatrefoil with corner quarter-flowers.
AZULEJO = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
           "<rect width='44' height='44' fill='%23f8f6ef'/>"
           "<rect x='.5' y='.5' width='43' height='43' fill='none' stroke='%23d5deef'/>"
           "<path d='M22 6 Q28 16 38 22 Q28 28 22 38 Q16 28 6 22 Q16 16 22 6Z' fill='%23C1C}'/>"
           "<circle cx='22' cy='22' r='5' fill='%23f8f6ef'/><circle cx='22' cy='22' r='2.4' fill='%23C1C}'/>"
           "<path d='M0 8 Q8 8 8 0 M44 8 Q36 8 36 0 M0 36 Q8 36 8 44 M44 36 Q36 36 36 44' fill='none' stroke='%23C1C}' stroke-width='2.2'/>"
           "</svg>")

# Spain: a red-and-saffron eight-pointed star tile; Italy: a terracotta lozenge with olive sprigs; France: a navy
# wrought-iron lattice. All drawn here, not copies of real tiles. C1C} / C2C} are the country's colours.
SPAIN_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
              "<rect width='44' height='44' fill='%23fbf4e6'/>"
              "<path d='M22 4 L27 14 L38 10 L32 20 L40 22 L32 24 L38 34 L27 30 L22 40 L17 30 L6 34 L12 24 L4 22 L12 20 L6 10 L17 14Z' fill='%23C1C}'/>"
              "<circle cx='22' cy='22' r='6' fill='%23C2C}'/><circle cx='22' cy='22' r='2.2' fill='%23fbf4e6'/>"
              "<path d='M0 0 L6 0 L0 6Z M44 0 L38 0 L44 6Z M0 44 L6 44 L0 38Z M44 44 L38 44 L44 38Z' fill='%23C2C}'/>"
              "</svg>")
ITALY_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
              "<rect width='44' height='44' fill='%23faf3e6'/>"
              "<path d='M22 5 L39 22 L22 39 L5 22Z' fill='none' stroke='%23C1C}' stroke-width='2.4'/>"
              "<path d='M22 12 L32 22 L22 32 L12 22Z' fill='%23C1C}'/>"
              "<path d='M3 3 q5 1 6 6 M41 3 q-5 1 -6 6 M3 41 q5 -1 6 -6 M41 41 q-5 -1 -6 -6' fill='none' stroke='%23C2C}' stroke-width='2.2' stroke-linecap='round'/>"
              "<circle cx='22' cy='22' r='2.4' fill='%23faf3e6'/>"
              "</svg>")
FRANCE_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
               "<rect width='44' height='44' fill='%23f7f5f0'/>"
               "<path d='M0 0 L44 44 M44 0 L0 44' stroke='%23C1C}' stroke-width='1.6'/>"
               "<path d='M22 10 Q27 16 22 22 Q17 16 22 10Z M22 34 Q27 28 22 22 Q17 28 22 34Z M10 22 Q16 17 22 22 Q16 27 10 22Z M34 22 Q28 17 22 22 Q28 27 34 22Z' fill='none' stroke='%23C1C}' stroke-width='1.6'/>"
               "<circle cx='22' cy='22' r='2.6' fill='%23C2C}'/><circle cx='0' cy='0' r='3' fill='%23C2C}'/><circle cx='44' cy='0' r='3' fill='%23C2C}'/><circle cx='0' cy='44' r='3' fill='%23C2C}'/><circle cx='44' cy='44' r='3' fill='%23C2C}'/>"
               "</svg>")

COUNTRIES = {
    "portugal-travel-packing-guide": {
        "code": "pt",
        "name": "Portugal",
        "region": "Europe",
        "places": "Lisbon · Porto · Sintra · the Algarve · Madeira",
        "scene": "lisbon-tram",
        "c1": "1f4e9c",     # azulejo cobalt
        "c1dark": "16326b",
        "c2": "f2b705",     # tram yellow
        "c3": "c8553d",     # terracotta
        "tint": "eef3fb",
        # (icon, label, text, anchor, FACT that must be in the page, case-insensitive)
        "quick": [
            ("&#128706;", "Visa-free stay", "Up to 90 days in any 180 for US, UK, Canadian and Australian passports",
             "visa-requirements", "Up to 90 days within a 180-day period"),
            ("&#128176;", "Money", "Euro. Tipping is not expected; rounding up is appreciated",
             "budget", "Rounding up to nearest euro or 5-10% for good service is appreciated, not expected"),
            ("&#128172;", "Say", "Olá, Obrigado, Desculpe", "cultural-etiquette", "Olá, Obrigado, Desculpe"),
            ("&#128646;", "Lisbon to Porto", "About 2.5 hours by express train", "transportation",
             "Lisbon to Porto takes 2.5 hours express"),
        ],
        # the h2 whose h3 sections become city cards
        "cities": "city-guides",
    },
    "spain-travel-packing-guide": {
        "code": "es", "name": "Spain", "region": "Europe",
        "places": "Barcelona · Madrid · Seville · San Sebastián · Mallorca",
        "scene": "seville-sunset", "tile": SPAIN_TILE,
        "c1": "b3262e", "c1dark": "7a1a22", "c2": "f2a900", "c3": "1f6f8b", "tint": "fbf0e6",
        "hero": ("3b1530", "8e2b3a", "8e2b3a"),
        "quick": [
            ("&#128706;", "Visa-free stay", "90 days in any 180 for US, UK, Canadian and Australian passports",
             "visa", "allowed 90 days within any 180-day period"),
            ("&#128176;", "Money", "Euro. Tipping is not expected; 5-10% for exceptional service is appreciated",
             "culture", "Leaving 5-10% for exceptional service is appreciated but not expected"),
            ("&#128172;", "Say", "Hola, Gracias, Por favor", "culture", "Gracias"),
            ("&#128646;", "Madrid to Barcelona", "About 2.5 hours by high-speed AVE train", "transport",
             "Madrid-Barcelona takes 2.5 hours"),
        ],
        "cities": "cities",
    },
    # the Spain 10-day itinerary in Spain's look (owner, 9 Dec 2026: "of course give it the Spain look"); no city cards
    "spain-10-day-itinerary-mid-range": {
        "code": "es", "name": "Spain in 10 days", "region": "Europe",
        "places": "Barcelona · Madrid · Seville · Granada",
        "scene": "seville-sunset", "tile": SPAIN_TILE,
        "c1": "b3262e", "c1dark": "7a1a22", "c2": "f2a900", "c3": "1f6f8b", "tint": "fbf0e6",
        "hero": ("3b1530", "8e2b3a", "8e2b3a"),
        "quick": [
            ("&#128506;", "The route", "Barcelona 3 days, Madrid 3, Seville 2, Granada 2",
             "the-route-barcelona-madrid", "Barcelona (3 days) &rarr; Madrid (3 days) &rarr; Seville (2 days) &rarr; Granada (2 days)"),
            ("&#128646;", "Barcelona to Madrid", "About 2.5 hours by high-speed AVE train",
             "the-route-barcelona-madrid", "Barcelona &rarr; Madrid: 2.5 hours"),
            ("&#127984;", "The Alhambra", "It sells out weeks ahead: book your ticket first",
             "day-9-granada-the", "the Alhambra sells out weeks ahead"),
            ("&#128179;", "Paying by card", "Choose \"charge in euros\" at the card machine",
             "quick-budget-overview-10", "Always select &ldquo;charge in euros&rdquo;"),
        ],
        "cities": None,
        "hero_pad": 200,
    },
    "italy-travel-packing-guide": {
        "code": "it", "name": "Italy", "region": "Europe",
        "places": "Rome · Venice · Florence · Milan · the Amalfi Coast",
        "scene": "florence-dusk", "tile": ITALY_TILE,
        "c1": "b4533a", "c1dark": "7d3624", "c2": "5f7f3f", "c3": "d9a05b", "tint": "faf0e6",
        "hero": ("1d2340", "4b3a6b", "9b5f7f"),
        "quick": [
            ("&#128706;", "Visa-free stay", "Up to 90 days in any 180 for US, UK, Canadian and Australian passports",
             "visa-requirements", "up to 90 days within a 180-day period"),
            ("&#128176;", "Money", "Euro. Tipping is not mandatory; rounding up is appreciated",
             "cultural-etiquette", "Tipping: Not mandatory. Rounding up or 5-10% for excellent service is appreciated, not expected"),
            ("&#128172;", "Say", "Buongiorno, Grazie", "cultural-etiquette", "Grazie"),
            ("&#127837;", "Meal times", "Lunch 1-3 PM, dinner 8-10 PM; few full meals between 3 and 7",
             "cultural-etiquette", "Lunch is 1-3 PM (main meal). Dinner is 8-10 PM"),
        ],
        "cities": "city-guides",
    },
    "france-travel-packing-guide": {
        "code": "fr", "name": "France", "region": "Europe",
        "places": "Paris · Nice · Provence · Lyon · Marseille · Alsace · the Loire",
        "scene": "paris-evening", "tile": FRANCE_TILE,
        "c1": "23395d", "c1dark": "16243e", "c2": "c0392b", "c3": "b98a3e", "tint": "eef1f7",
        "hero": ("141b3a", "283a6e", "6f6fa8"),
        "quick": [
            ("&#128706;", "Visa-free stay", "Up to 90 days in any 180 for US, UK, Canadian and Australian passports",
             "visa-requirements", "up to 90 days within a 180-day period"),
            ("&#128176;", "Money", "Euro. Service is included in the bill; rounding up is appreciated",
             "food-drink", "Service charge included in bill"),
            ("&#128172;", "Say", "Bonjour first, then S'il vous plaît, Merci", "cultural-etiquette",
             "Greeting people with \"Bonjour\" before any interaction is important"),
            ("&#128646;", "Paris by train", "Lyon about 2 hours, Nice about 5.5 hours", "transportation",
             "Paris-Nice: 5.5 hours; Paris-Lyon: 2 hours"),
        ],
        "cities": "city-guides",
    },
}


def css(c):
    tile = "url(\"data:image/svg+xml;utf8,%s\")" % c.get("tile", AZULEJO).replace("C1C}", c["c1"]).replace("C2C}", c["c2"])
    hero = c.get("hero", (c["c1dark"], c["c1"], "3f6fb8"))
    k = ".ps-c-" + c["code"]
    return ('<style id="ps-country-css">'
            # hero in the country's colours, the drawn scene a little larger on phones
            + k + ' .hero-blog.has-scene{position:relative;overflow:hidden;background:linear-gradient(180deg,#%s 0%%,#%s 55%%,#%s 100%%)!important}' % hero
            + '@media (max-width:600px){' + k + ' .ps-scene>svg:last-child{left:50%;width:190%;transform:translateX(-50%)}}'
            # a long title (four lines on a phone) needs more room above the drawing ("hero_pad", phones only)
            + ('@media (max-width:600px){body%s .hero-blog.has-scene{padding-bottom:%dpx!important}}' % (k, c["hero_pad"]) if c.get("hero_pad") else '')
            # the text column as wide as the Japan guides (900px, 2rem sides)
            + '@media (min-width:901px){' + k + ' .content{max-width:900px!important;padding-left:2rem!important;padding-right:2rem!important}}'
            # on wide screens the white panel lines up with the /japan hub's cards (852px, 1272px from 1500px)
            # the partner boxes span the panel, photo beside text (wide_boxes, shared with the Japan pages; owner, 9 Dec 2026)
            + '@media (min-width:1024px){:root{--gw:852px}' + k + ' .content{max-width:852px!important}.ps-cband .ps-cband-in{max-width:852px}'
            + k + ' .content [data-ps-placement],' + k + ' .content .ps-kd{max-width:none!important}'
            # a car box or related guides after the panel (the itineraries) as wide as the panel
            + k + '>#rent-a-car,' + k + '>.related-posts{max-width:852px!important;box-sizing:border-box}'
            # the Travel Essentials strip after the panel (an inline-styled div) centred at the panel width, not edge to edge
            + k + '>div[style*="#E8FFF9"]{max-width:var(--gw);box-sizing:border-box;margin-left:auto!important;margin-right:auto!important}'
            # the tours widget stays compact (760px, centred) as on the Japan pages (w169; owner, 9 Dec 2026: "more compact")
            + k + ' .content .ps-gyg[data-ps-placement],' + k + ' .content .ps-gyg-picks[data-ps-placement]{max-width:760px!important;margin-left:auto!important;margin-right:auto!important}'
            # the footer on its own solid paper, so the backdrop's skirting and flowers do not show through it (owner, 9 Dec 2026)
            + k + ' footer.footer{position:relative;background:#faf8f4!important}}'
            + '@media (min-width:1500px){:root{--gw:1272px}' + k + '>#rent-a-car,' + k + '>.related-posts{max-width:1272px!important}' + k + ' .content{max-width:1272px!important}.ps-cband .ps-cband-in{max-width:1272px}'
            # long lines are hard to read: text stays at a reading width, boxes and cards use the panel
            + k + ' .content>p,' + k + ' .content>ul,' + k + ' .content>ol,' + k + ' .content>h3,' + k + ' .content>h4,.ps-city>p,.ps-city>ul{max-width:860px}}'
            # the band
            + '.ps-cband{background:#fff;border-bottom:1px solid #e6ebf3}'
            '.ps-cband-strip{height:22px;background-image:' + tile + ';background-size:22px 22px}'
            '.ps-cband-in{max-width:900px;margin:0 auto;padding:18px 2rem 20px}'
            '.ps-cband-bc{font-size:.8rem;color:#6b7280;margin:0 0 6px}.ps-cband-bc a{color:#6b7280;text-decoration:none}'
            '.ps-cband-bc a:hover{text-decoration:underline}.ps-cband-bc span{margin:0 6px;color:#b0b6c3}'
            '.ps-cband-name{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin:0 0 14px}'
            '.ps-cband-name b{font-size:1.9rem;line-height:1.1;letter-spacing:-.02em;color:#%s}' % c["c1"]
            + '.ps-cband-name em{font-style:normal;font-size:.95rem;color:#4b5563}'
            '.ps-cfacts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}'
            '.ps-cfact{display:block;min-width:0;background:#%s;border-radius:12px;padding:10px 12px 11px;text-decoration:none;color:#1f2937;border:1px solid transparent;transition:border-color .15s}' % c["tint"]
            + '.ps-cfact:hover,.ps-cfact:focus-visible{border-color:#%s}' % c["c1"]
            + '.ps-cfact i{font-style:normal;font-size:1.05rem;display:block;margin-bottom:2px}'
            '.ps-cfact small{display:block;font-size:.7rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:#%s}' % c["c1"]
            + '.ps-cfact span{display:block;font-size:.86rem;line-height:1.35;margin-top:2px}'
            '@media (max-width:760px){.ps-cfacts{grid-template-columns:repeat(2,minmax(0,1fr))}.ps-cband-in{padding:16px 1rem 18px}.ps-cband-name b{font-size:1.6rem}}'
            # headings, bullets
            + k + ' .content>h2{border-left:0!important;padding-left:44px!important;position:relative;color:#0f0f23}'
            + k + ' .content>h2::before{content:"";position:absolute;left:0;top:50%;width:32px;height:32px;margin-top:-16px;border-radius:6px;background-image:' + tile + ';background-size:32px 32px;box-shadow:0 0 0 1px #d5deef}'
            + k + ' .content>ul>li::marker,' + k + ' .ps-city ul>li::marker{color:#%s}' % c["c1"]
            + k + ' .content>h3{color:#%s}' % c["c1dark"]
            # season cards
            + k + ' .weather-card{background:#fff!important;border:1px solid #e6ebf3!important;border-top:5px solid #5aa469!important;border-radius:14px!important;box-shadow:0 2px 10px rgba(15,15,35,.05)}'
            + k + ' .weather-card h4{color:#3f8a50!important}'
            + k + ' .weather-card:nth-child(2){border-top-color:#%s!important}' % c["c2"] + k + ' .weather-card:nth-child(2) h4{color:#9a7400!important}'
            + k + ' .weather-card:nth-child(3){border-top-color:#%s!important}' % c["c3"] + k + ' .weather-card:nth-child(3) h4{color:#a9442f!important}'
            + k + ' .weather-card:nth-child(4){border-top-color:#%s!important}' % c["c1"] + k + ' .weather-card:nth-child(4) h4{color:#%s!important}' % c["c1"]
            # city cards
            + '.ps-city{background:#fff;border:1px solid #e6ebf3;border-top:5px solid #%s;border-radius:14px;padding:6px 20px 8px;margin:18px 0;box-shadow:0 2px 10px rgba(15,15,35,.05)}' % c["c1"]
            + '.ps-city>h3{display:flex;align-items:center;gap:8px;color:#%s!important}' % c["c1dark"]
            + '.ps-city>h3::before{content:"";width:12px;height:12px;border-radius:50%%;background:#%s;box-shadow:0 0 0 3px #%s}' % (c["c3"], c["tint"])
            + '.ps-city:nth-of-type(2n){border-top-color:#%s}.ps-city:nth-of-type(3n){border-top-color:#%s}' % (c["c3"], c["c2"])
            + '@media (max-width:600px){.ps-city{padding:4px 14px 6px}}'
            # wide screens: the pattern behind a white paper panel
            + '@media (min-width:1024px){' + k + '{background-color:#%s;background-image:linear-gradient(rgba(255,255,255,.95),rgba(255,255,255,.95)),' % c["tint"] + tile + ';background-size:auto,72px 72px;background-attachment:fixed}'
            + k + ' .content{background:#fff;border-radius:18px;box-shadow:0 4px 28px rgba(15,15,35,.08);margin-top:28px!important;margin-bottom:28px!important;padding:3rem 2rem!important}'
            + k + ' .ps-cband{background:#fff}}'
            + wide_boxes.CSS.replace('\n', '')
            + '</style>\n')


def band(slug, c, page):
    plain = " ".join(re.sub(r"<[^>]+>", "", page).split()).lower()
    for icon, label, text, anchor, fact in c["quick"]:
        if fact.lower() not in plain:
            sys.exit("w172: %s no longer says %r (quick fact %s); nothing written" % (slug, fact, label))
        if 'id="%s"' % anchor not in page:
            sys.exit("w172: %s has no #%s; nothing written" % (slug, anchor))
    chips = "".join('<a class="ps-cfact" href="#%s"><i aria-hidden="true">%s</i><small>%s</small><span>%s</span></a>'
                    % (anchor, icon, label, text) for icon, label, text, anchor, fact in c["quick"])
    return ('<!-- ps-country:band -->'
            '<div class="ps-cband"><div class="ps-cband-strip" aria-hidden="true"></div><div class="ps-cband-in">'
            '<p class="ps-cband-bc"><a href="/blog">Blog</a><span>&rsaquo;</span>%s<span>&rsaquo;</span>%s</p>'
            '<p class="ps-cband-name"><b>%s</b><em>%s</em></p>'
            '<nav class="ps-cfacts" aria-label="%s at a glance">%s</nav>'
            '</div></div><!-- /ps-country:band -->\n' % (c["region"], c["name"], c["name"], c["places"], c["name"], chips))


def cities(s, c):
    # wrap each h3 section under the city h2 (up to the next h2 or the first non-text block) in a card
    s = re.sub(r'<!-- ps-country:city -->(<div class="ps-city">)?|(</div>)?<!-- /ps-country:city -->', "", s)
    m = re.search(r'<h2 id="%s">.*?</h2>' % c["cities"], s)
    if not m:
        sys.exit("w172: no #%s heading; nothing written" % c["cities"])
    start = m.end()
    # walk the section: city h3s are the ones at the top level (an h3 inside a partner box stays in its card); the
    # cards end at the first top-level partner block (<div class="ps-...">) or the next h2
    depth, cuts, end = 0, [], None
    for t in re.finditer(r'<div\b[^>]*>|</div>|<h3>|<h2[ >]', s[start:]):
        g = t.group(0)
        if g.startswith("<div"):
            if depth == 0 and 'class="ps-' in g:
                end = start + t.start()
                break
            depth += 1
        elif g == "</div>":
            depth -= 1
        elif g == "<h3>":
            if depth == 0:
                cuts.append(t.start())
        else:
            end = start + t.start()
            break
    if end is None:
        sys.exit("w172: no end to #%s; nothing written" % c["cities"])
    part = s[start:end]
    head = part[:cuts[0]] if cuts else part
    secs = [part[a:b] for a, b in zip(cuts, cuts[1:] + [len(part)])]
    if len(secs) < 2:
        sys.exit("w172: fewer than two city sections under #%s; nothing written" % c["cities"])
    out = head + "".join('<!-- ps-country:city --><div class="ps-city">%s</div><!-- /ps-country:city -->\n' % x.rstrip() for x in secs)
    return s[:start] + out + s[end:], len(secs)


def close_of(s, i):
    """Index of the </div> that closes the <div> opening at i."""
    depth, j = 0, i
    for m in re.finditer(r'<div\b|</div>', s[i:]):
        depth += 1 if m.group(0) == "<div" else -1
        if depth == 0:
            return i + m.start()
    sys.exit("w172: unbalanced hero; nothing written")


changed = {}
for slug, c in COUNTRIES.items():
    path = os.path.join(BLOG, slug + ".html")
    if not os.path.exists(path):
        sys.exit("w172: %s missing; nothing written" % path)
    s = orig = open(path, encoding="utf-8").read()
    # remove what an earlier run added
    s = re.sub(r'<!-- ps-country:scene -->.*?<!-- /ps-country:scene -->', "", s, flags=re.S)
    s = re.sub(r'<!-- ps-country:band -->.*?<!-- /ps-country:band -->\n?', "", s, flags=re.S)
    s = re.sub(r'<style id="ps-country-css">.*?</style>\n?', "", s, flags=re.S)
    s = re.sub(r'<!-- ps-country:bg -->.*?<!-- /ps-country:bg -->\n?', "", s, flags=re.S)
    # hero: drop the stock photo, add the drawn scene
    m = re.search(r'<div class="hero-blog[^"]*"[^>]*>', s)
    if not m:
        sys.exit("w172: no hero in %s; nothing written" % slug)
    s = s[:m.start()] + '<div class="hero-blog has-scene">' + s[m.end():]
    h_end = close_of(s, s.index('<div class="hero-blog has-scene">'))
    sc = '<!-- ps-country:scene -->' + hero_scene.scene(c["scene"]) + '<!-- /ps-country:scene -->'
    s = s[:h_end] + sc + s[h_end:]
    hero_close = h_end + len(sc) + len("</div>")
    s = s[:hero_close] + "\n" + band(slug, c, s) + s[hero_close:].lstrip("\n")
    # body class
    body = re.search(r'<body([^>]*)>', s)
    cls = "ps-country ps-c-" + c["code"]
    if cls not in body.group(0):
        if 'class="' in body.group(1):
            new = body.group(0).replace('class="', 'class="%s ' % cls, 1)
        else:
            new = '<body class="%s"%s>' % (cls, body.group(1))
        s = s[:body.start()] + new + s[body.end():]
    bd = country_backdrops.backdrop(c["code"])
    if bd:
        body = re.search(r'<body[^>]*>', s)
        s = s[:body.end()] + '\n<!-- ps-country:bg -->' + bd[1] + '<!-- /ps-country:bg -->' + s[body.end():]
    s, n = cities(s, c) if c["cities"] else (s, 0)
    s, _ = tile_icons.swap(s)
    assert s.count("</head>") == 1
    s = s.replace("</head>", css(c).replace("</style>", (bd[0] if bd else "") + "</style>") + "</head>")
    if s != orig:
        changed[path] = (s, n)

for path, (s, n) in changed.items():
    open(path, "w", encoding="utf-8").write(s)
print("w172: %d page(s) changed%s" % (len(changed), "".join(" (%s: %d city cards)" % (os.path.basename(p), v[1]) for p, v in changed.items())))
