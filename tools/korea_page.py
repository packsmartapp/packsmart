"""korea_page: the shared frame of the South Korea hub (/south-korea from w218), 17 Dec 2026; a copy of thailand_page.

The head, top menu and footer come from public/about.html (already post-processed: w76 menu, w128 social row, w137
icon), so they stay in step with the site. assemble() swaps in the page's title, description, canonical, share tags
and JSON-LD, adds DM Sans, Instrument Serif and Gowun Batang (for Hangul), the page's CSS, the body class "ps-country ps-c-kr"
(the Korea backdrop from tools/country_backdrops.py: hanji paper, silk lanterns, pine, the dancheong band) and the
page's script, and checks the result. look_css() is the Korea look itself: the CSS of tools/korea_hub_body.html with
the window-lattice tile and the backdrop and phone lanterns filled in. Not a page and not run on its own; it lives in tools/, never under public/.
"""
import ast
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
HUB_PART = os.path.join(ROOT, "tools", "korea_hub_body.html")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import country_backdrops  # noqa: E402

FONTS = ('<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Instrument+Serif:ital@0;1&family=Gowun+Batang:wght@700&display=swap" '
         'rel="stylesheet">\n')
# the window-lattice tile, read from w172's source (importing w172 would run it)
_w172 = ast.parse(open(os.path.join(ROOT, "tools", "w172_country_look.py"), encoding="utf-8").read())
KR_TILE = next(ast.literal_eval(n.value) for n in _w172.body
                 if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "KR_TILE")
TILE = "url(\"data:image/svg+xml;utf8,%s\")" % KR_TILE.replace("C1C}", "1f4e8c").replace("C2C}", "c8312f")


def die(who, msg):
    print("%s: %s" % (who, msg))
    sys.exit(1)


def split_part(who, path):
    """A page's own part: (css, body, script), split at <!-- kr-body --> and <!-- kr-script -->."""
    part = open(path, encoding="utf-8").read()
    i_body, i_js = part.find("<!-- kr-body -->"), part.find("<!-- kr-script -->")
    if i_body < 0 or i_js < i_body or "<style id=" not in part[:i_body]:
        die(who, "%s: the style, kr-body or kr-script marker was not found" % os.path.basename(path))
    return part[:i_body], part[i_body:i_js], part[i_js:]


def look_css(who, css):
    """Fill TILE (twice in the hub's CSS) and add the Korea backdrop and phone lantern CSS."""
    if css.count("TILE") != 2:
        die(who, "the Korea CSS: TILE not found twice")
    css = css.replace("TILE", TILE)
    bd, ph = country_backdrops.backdrop("kr"), country_backdrops.phone("kr")
    if not bd or not ph:
        die(who, "country_backdrops: no Korea backdrop or phone lanterns")
    return css.replace("</style>", bd[0] + ph[0] + "</style>", 1)


def hub_css(who):
    return look_css(who, split_part(who, HUB_PART)[0])


def backdrop_html():
    return "<!-- kr-bg -->" + country_backdrops.backdrop("kr")[1] + "<!-- /kr-bg -->\n"


def garland(who, body):
    if body.count("<!--GARLAND-->") != 1:
        die(who, "the GARLAND placeholder was not found once")
    return body.replace("<!--GARLAND-->", country_backdrops.phone("kr")[1].replace("<svg ", '<svg aria-hidden="true" ', 1), 1)


def assemble(who, title, desc, url, ld, css, body, script):
    about = open(os.path.join(PUB, "about.html"), encoding="utf-8").read()
    i_hero, i_foot = about.find("<!-- HERO -->"), about.find('<footer class="footer">')
    if i_hero < 0 or i_foot < 0 or i_foot < i_hero:
        die(who, "about.html: the HERO comment or the footer was not found")
    head, tail = about[:i_hero], about[i_foot:]
    if head.count('<nav class="nav" id="nav">') != 1 or "<!-- ps-menu -->" not in head:
        die(who, "about.html: the top menu (w76) was not found before the HERO comment")
    if "ps-social" not in tail or "menuBtn" not in tail:
        die(who, "about.html: the footer social row (w128) or the menu script was not found after the footer")

    def swap(s, rx, new, what):
        s2, n = re.subn(rx, lambda m: new, s, count=1)
        if n != 1:
            die(who, "about.html head: %s not found" % what)
        return s2
    T, D = html.escape(title), html.escape(desc)
    head = swap(head, r"<title>[^<]*</title>", "<title>%s</title>" % html.escape(title, quote=False), "title")
    head = swap(head, r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % D, "description")
    head = swap(head, r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, "canonical")
    head = swap(head, r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, "og:url")
    head = swap(head, r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % T, "og:title")
    head = swap(head, r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % D, "og:description")
    head = swap(head, r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % T, "twitter:title")
    head = swap(head, r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % D, "twitter:description")
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", head, flags=re.S)
    if head.count("</head>") != 1 or head.count("<body") != 1:
        die(who, "about.html head: </head> or <body> not found once")
    head = head.replace("</head>", FONTS + ld + css + "</head>", 1)
    head, nb = re.subn(r"<body>", '<body class="ps-country ps-c-kr">', head, count=1)
    if nb != 1:
        die(who, "about.html: a plain <body> was not found")
    if tail.count("</body>") != 1:
        die(who, "about.html: </body> not found once")
    tail = tail.replace("</body>", script.rstrip() + "\n</body>", 1)
    page = head + body + tail
    if page.count('id="nav"') != 1 or page.count('class="kr"') != 1 or page.count('<footer class="footer">') != 1:
        die(who, "menu, body or footer not found exactly once")
    for bad in ("about-hero", "Our Story"):
        if bad in body:
            die(who, "About's own content leaked in: " + bad)
    return page


def no_outbound(who, body, allowed):
    """D59: the only outbound links in our part are partner links."""
    for m in re.finditer(r'href="(https?://[^"]+)"', body):
        if not re.match(r"https://(%s)/" % "|".join(re.escape(a) for a in allowed), m.group(1)):
            die(who, "a non-partner outbound link in the body: " + m.group(1))


def write(path, page):
    old = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    if old != page:
        open(path, "w", encoding="utf-8").write(page)
    return old != page


def sitemap(who, url, prio="0.8"):
    sm_path = os.path.join(PUB, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    if "<loc>%s</loc>" % url not in sm:
        if sm.count("</urlset>") != 1:
            die(who, "sitemap.xml: </urlset> not found once")
        sm = sm.replace("</urlset>", "  <url>\n    <loc>%s</loc>\n    <lastmod>2026-12-17</lastmod>\n    <changefreq>monthly</changefreq>\n"
                        "    <priority>%s</priority>\n  </url>\n</urlset>" % (url, prio), 1)
        open(sm_path, "w", encoding="utf-8").write(sm)
