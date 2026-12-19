#!/usr/bin/env python3
"""w194: "How we check facts" (/how-we-check) and a trust strip on the home page and the Japan hub (13 Dec 2026, B273).

Owner, 13 Dec 2026: "For the packsmart homepage, I think we need some authority ... we are sourcing from JNTO and
others"; "Japan facts only for now, build both". The claim is kept to Japan, where every fact comes from an official
source with a checked date (the older country guides are not all held to that yet, and the page says so).

Rules: no logos and no wording that suggests a partnership or endorsement ("facts checked against official sources such
as JNTO", never "verified by" or "official partner"); sources named in plain text, not linked (D59).

1. public/how-we-check.html: head, top menu and footer from public/about.html (as w178 and w129 do), this page's own
   part below; indexable, canonical /how-we-check; added to the sitemap. w193 then turns its header section into the
   inside-page band (it is in w193's HERO_PAGES), so run w193 after this script.
2. A slim strip on the home page after "Six places to start" (inside w180's block: re-run this script after w180).
3. On /japan, a "How we check" link after the hero's "Facts come from official sources" line (re-run after w73).

Run after w180, w73 and w129, then w193, w137, w97, w72, w175. Idempotent (markers ps-trust and ps-hwc-link).
"""
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
OUT = os.path.join(PUB, "how-we-check.html")
SITE = "https://www.packsmartapp.com"
URL = SITE + "/how-we-check"
TITLE = "How we check facts | PackSmart"
DESC = ("How PackSmart checks its Japan facts: official sources only (JNTO, the Japan Meteorological Agency, "
        "Japan's Ministry of Foreign Affairs, operators and airports), each with the date we checked it.")
NOTES = len([f for f in os.listdir(os.path.join(ROOT, "docs", "research")) if f.endswith("-sources.md")])


def die(msg):
    print("w194: " + msg)
    sys.exit(1)


def swap(s, rx, new, what):
    s2, n = re.subn(rx, lambda m: new, s, count=1)
    if n != 1:
        die("about.html head: %s not found" % what)
    return s2


CSS = """<style id="hwc-css">
.hwc{max-width:760px;margin:0 auto;padding:2.2rem max(5vw,16px) 3.5rem;font-family:'DM Sans',sans-serif;color:#333}
.hwc h2{font-family:'DM Sans',sans-serif;font-size:1.45rem;line-height:1.25;color:#0f0f23;margin:2.4rem 0 .7rem}
.hwc h2:first-child{margin-top:0}
.hwc p,.hwc li{font-size:1rem;line-height:1.65}
.hwc p{margin:0 0 1rem}
.hwc ul{padding-left:1.3rem;margin:0 0 1rem}
.hwc li{margin-bottom:.45rem}
.hwc a{color:#00a68a;text-decoration:underline}
.hwc .hwc-eg{background:#f0faf7;border-left:3px solid #00C9A7;border-radius:0 8px 8px 0;padding:12px 16px;margin:1rem 0 1.2rem;font-size:.95rem}
.hwc .hwc-eg b{color:#0f0f23}
.hwc .hwc-facts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:0 0 1.6rem}
.hwc .hwc-facts div{background:#fff;border:1px solid #e3e8ef;border-radius:12px;padding:14px 12px;text-align:center;min-width:0}
.hwc .hwc-facts b{display:block;font-size:1.7rem;line-height:1.1;color:#0f0f23}
.hwc .hwc-facts span{display:block;font-size:.82rem;line-height:1.35;color:#555;margin-top:4px}
@media (max-width:520px){.hwc .hwc-facts{grid-template-columns:1fr}.hwc .hwc-facts div{display:flex;gap:10px;align-items:baseline;text-align:left}.hwc .hwc-facts b{font-size:1.35rem;white-space:nowrap}}
</style>
"""

BODY = """<section class="page-hero">
    <span class="tag">How we work</span>
    <h1>How we check facts</h1>
    <p>Our Japan guides use official sources only, and every fact shows the date we checked it.</p>
</section>
<main class="hwc">
<div class="hwc-facts">
<div><b>%(notes)d</b><span>source notes for Japan, each from official pages</span></div>
<div><b>3 months</b><span>between re-checks of fares and timetables</span></div>
<div><b>17</b><span>Pocket Guides with facts from the airports and stations</span></div>
</div>

<h2>Where our Japan facts come from</h2>
<p>Before we write about a place in Japan, we read the official pages for it and keep notes of what each one says, with the date we read it. Our pages, our Pocket Guides and Packy, our travel helper, are written only from those notes. The sources are:</p>
<ul>
<li>the Japan National Tourism Organization (JNTO), Japan's national tourism board</li>
<li>the Japan Meteorological Agency, for weather, seasons and cherry blossom dates</li>
<li>Japan's Ministry of Foreign Affairs, for visas and entry</li>
<li>rail, bus and ferry operators, such as the JR companies, for routes, times and fares</li>
<li>the airports' and stations' own pages, for exits, lockers, ATMs and transfers</li>
<li>city and prefecture tourism offices, and the temples, castles, parks and museums themselves</li>
</ul>
<p>We don't use blogs, forums, other travel sites or AI answers as sources. When an official page doesn't say something, our page says so ("please ask station staff", "not announced yet") instead of guessing. None of these organizations reviews or endorses PackSmart; we read their public pages like any traveller can.</p>

<h2>Every fact shows when we checked it</h2>
<p>Times, fares, opening hours and rules change, so a fact on our Japan pages comes with its source and the date we read it:</p>
<p class="hwc-eg"><b>For example:</b> the bus fare, then "(the operator's name, checked 1 December 2026)".</p>
<p>We name the source in plain text so you can look up its current page yourself. Most links that take you off PackSmart are partner links, labelled "(partner link)". The others are our own social media and Ko-fi pages and, on our where-to-stay pages, each hotel's own website, which earns us nothing.</p>

<h2>How often we re-check</h2>
<ul>
<li>Fares and timetables are re-checked every three months. Only a real re-check moves the date; we never update a date without reading the source again.</li>
<li>Things that are not announced yet, such as next year's festival dates, are kept on a re-check list with the date to look again.</li>
<li>Promotions and closures with an end date are taken off the page once they end.</li>
</ul>

<h2>What we leave out</h2>
<ul>
<li>Prices in the text of our articles: they go out of date quickly. The exceptions are official fares, always with their operator and checked date, our trip cost calculator, which names where each price comes from, and the "from" fares on our flights page, which come from our flight partner's recent search data and are labelled as such.</li>
<li>Advice we can't back with a source. Visa and entry rules are given with "check the current rules" and the official page to check. PackSmart is not a visa agent.</li>
</ul>

<h2>Packy, our travel helper</h2>
<p>Packy answers from the same source notes as our pages. When the notes don't hold the answer, Packy says so instead of making one up, and points you to the official page or our own guide.</p>

<h2>Our other destinations</h2>
<p>This page describes our Japan guides. Our guides for other countries are being brought to the same standard; until then, check entry rules and prices on the official government and operator sites before you travel.</p>

<h2>How we earn</h2>
<p>PackSmart is free to use, with no sign-up. We earn a commission when you book through a partner link, at no extra cost to you. Partners don't see our pages before they go live and don't decide what we write. See our <a href="/affiliate-disclosure">affiliate disclosure</a>.</p>

<h2>Spotted something wrong?</h2>
<p>Email <a href="mailto:hello@packsmartapp.com">hello@packsmartapp.com</a> with the page and what you saw. We check it against the source, fix the page and give it a new checked date.</p>
</main>
"""

STRIP_CSS = ("<style id=\"ps-trust-css\">.ps-trust{margin:22px 0 0;display:flex;gap:14px;align-items:center;"
             "background:#fff;border:1px solid #e3e8ef;border-radius:14px;padding:14px 18px;font-family:'DM Sans',sans-serif}"
             ".ps-trust .st{flex:0 0 auto;width:44px;height:44px;border:2px solid #c8102e;border-radius:50%;color:#c8102e;"
             "display:flex;align-items:center;justify-content:center;font-size:.95rem;font-weight:700;transform:rotate(-8deg)}"
             ".ps-trust p{margin:0;font-size:.95rem;line-height:1.5;color:#333;min-width:0}"
             ".ps-trust b{color:#0f0f23}.ps-trust a{color:#00a68a;font-weight:700;white-space:nowrap;text-decoration:underline}"
             "@media (max-width:600px){.ps-trust{padding:12px 14px;gap:12px}.ps-trust p{font-size:.9rem}}</style>")
STRIP = ('<!-- ps-trust -->%s<div class="ps-trust" data-ps-trust><span class="st" lang="ja" aria-hidden="true">確認</span>'
         '<p><b>Japan facts from official sources:</b> JNTO, the Japan Meteorological Agency, Japan\'s Ministry of Foreign '
         'Affairs, rail operators and airports. Every fact shows the date we checked it. '
         '<a href="/how-we-check?src=home_trust">How we check &rarr;</a></p></div><!-- /ps-trust -->' % STRIP_CSS)


def build_page():
    about = open(os.path.join(PUB, "about.html"), encoding="utf-8").read()
    i_hero, i_foot = about.find("<!-- HERO -->"), about.find('<footer class="footer">')
    if i_hero < 0 or i_foot < i_hero:
        die("about.html: the HERO comment or the footer was not found")
    head, tail = about[:i_hero], about[i_foot:]
    if '<nav class="nav" id="nav">' not in head or "ps-social" not in tail:
        die("about.html: the top menu or the footer social row was not found")
    head = swap(head, r"<title>[^<]*</title>", "<title>%s</title>" % html.escape(TITLE, quote=False), "title")
    head = swap(head, r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % html.escape(DESC), "description")
    head = swap(head, r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % URL, "canonical")
    head = swap(head, r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % URL, "og:url")
    head = swap(head, r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % html.escape(TITLE), "og:title")
    head = swap(head, r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % html.escape(DESC), "og:description")
    head = swap(head, r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % html.escape(TITLE), "twitter:title")
    head = swap(head, r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % html.escape(DESC), "twitter:description")
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", head, flags=re.S)
    if head.count("</head>") != 1:
        die("about.html head: </head> not found once")
    head = head.replace("</head>", CSS + "</head>", 1)
    page = head + BODY % {"notes": NOTES} + tail
    if page.count('id="nav"') != 1 or page.count('<footer class="footer">') != 1 or page.count("<h1>") != 1:
        die("how-we-check.html: menu, title or footer not found exactly once")
    # keep w193's band if it is already there: rebuild only when the page's own text changed
    old = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
    if old and BODY.split("<main", 1)[1] % {"notes": NOTES} in old and html.escape(DESC) in old and CSS in old:
        print("w194: public/how-we-check.html already up to date")
    else:
        open(OUT, "w", encoding="utf-8").write(page)
        print("w194: wrote public/how-we-check.html (run w193 next)")


def sitemap():
    p = os.path.join(PUB, "sitemap.xml")
    sm = open(p, encoding="utf-8").read()
    if "<loc>%s</loc>" % URL in sm:
        return
    if sm.count("</urlset>") != 1:
        die("sitemap.xml: </urlset> not found once")
    sm = sm.replace("</urlset>", "  <url>\n    <loc>%s</loc>\n    <lastmod>2026-12-13</lastmod>\n    <changefreq>monthly</changefreq>\n"
                    "    <priority>0.5</priority>\n  </url>\n</urlset>" % URL, 1)
    open(p, "w", encoding="utf-8").write(sm)
    print("w194: added /how-we-check to the sitemap")


def home():
    p = os.path.join(PUB, "index.html")
    s = open(p, encoding="utf-8").read()
    s2 = re.sub(r"<!-- ps-trust -->.*?<!-- /ps-trust -->", "", s, flags=re.S)
    anchor = '</div></div></section><section class="hm-list"'
    if s2.count(anchor) != 1:
        die("index.html: the end of \"Six places to start\" was not found once")
    s2 = s2.replace(anchor, "</div>" + STRIP + '</div></section><section class="hm-list"', 1)
    if s2 != s:
        open(p, "w", encoding="utf-8").write(s2)
        print("w194: trust strip on the home page")
    else:
        print("w194: home page already up to date")


def hub():
    p = os.path.join(PUB, "japan.html")
    s = open(p, encoding="utf-8").read()
    if "ps-hwc-link" in s:
        print("w194: Japan hub already up to date")
        return
    old = "Facts come from official sources, with the date we checked them."
    if s.count(old) != 1:
        die("japan.html: the hero's official-sources line was not found once")
    s = s.replace(old, old + ' <a class="ps-hwc-link" href="/how-we-check?src=hub_japan" '
                  'style="color:inherit;text-decoration:underline;white-space:nowrap">How we check</a>', 1)
    open(p, "w", encoding="utf-8").write(s)
    print("w194: How we check link on the Japan hub")


build_page()
sitemap()
home()
hub()
