#!/usr/bin/env python3
"""w178: build public/404.html, our "page not found" page, with the site's own top menu and footer (11 Dec 2026, B184).

Owner, 11 Dec 2026: the hand-made 404 page "doesn't have the navigation of PackSmart". Like /pocket-guides (w129),
the head, top menu and footer now come from public/about.html (already post-processed: w76 menu, w128 social row,
w137 icon), so they stay in step whenever the menu or footer changes. This page's own part (styles scoped under .nf,
the "Did you mean" guesses, the search, the popular pages, the Japan row and the script) lives in
tools/404_body.html; edit it there, not in public/404.html.

Vercel serves public/404.html for any address with no page, keeping the 404 status (no blanket redirect: a redirect to
the home page is a soft 404 to Google and loses what the reader wanted; a page that moved gets its own 301 in
vercel.json). The script guesses the page from the address (sitemap.xml plus EXTRA, the pages left out of it: add a new
noindex page there), searches the same list as the reader types, puts the Japan row first when the address is about
Japan, keeps ?src= on its links and sends GA4 page_404 {path, guess} and page_404_search {term, found}.

The page is noindex, with no canonical, og:url or JSON-LD. Every link in About's head and footer must be absolute,
because the 404 page answers at any depth (/blog/a/b): a relative href would point at another missing page.

Run after w76 and w128 (and after any change to about.html's menu or footer), then w137, w97, w72, w175.
Idempotent: the output depends only on about.html and tools/404_body.html.
"""
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
OUT = os.path.join(PUB, "404.html")
PART = os.path.join(ROOT, "tools", "404_body.html")

TITLE = "Page not found | PackSmart"
DESC = "That page is not here. Here is where it may be, a search of our guides and the main PackSmart pages."
DM_SANS = ('<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&display=swap" '
           'rel="stylesheet">\n')


def die(msg):
    print("w178: " + msg)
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


def drop(s, rx, what):
    s2, n = re.subn(rx, "", s, count=1)
    if n != 1:
        die("about.html head: %s not found" % what)
    return s2


head = swap(head, r"<title>[^<]*</title>", "<title>%s</title>" % html.escape(TITLE, quote=False), "title")
head = swap(head, r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % html.escape(DESC), "description")
head = swap(head, r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="noindex">', "robots")
head = drop(head, r'[ \t]*<link rel="canonical" href="[^"]*">\n?', "canonical")
head = drop(head, r'[ \t]*<meta property="og:url" content="[^"]*">\n?', "og:url")
head = swap(head, r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % html.escape(TITLE), "og:title")
head = swap(head, r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % html.escape(DESC), "og:description")
head = swap(head, r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % html.escape(TITLE), "twitter:title")
head = swap(head, r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % html.escape(DESC), "twitter:description")
head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", head, flags=re.S)

part = open(PART, encoding="utf-8").read()
i_body = part.find("<!-- nf-body -->")
i_js = part.find("<!-- nf-script -->")
if i_body < 0 or i_js < i_body or '<style id="nf-css">' not in part[:i_body]:
    die("tools/404_body.html: the nf-css style, nf-body or nf-script marker was not found")
css, body, script = part[:i_body], part[i_body:i_js], part[i_js:]
css = css[css.index('<style id="nf-css">'):]

if head.count("</head>") != 1:
    die("about.html head: </head> not found once")
head = head.replace("</head>", DM_SANS + css + "</head>", 1)
if head.count("<body") != 1:
    die("about.html head: <body> not found once")

# the 404 page answers at any depth, so relative links in the shared parts become absolute
def absolute(s):
    return re.sub(r'(href|src)="(?!https?:|/|#|mailto:|tel:|data:)([^"]+)"',
                  lambda m: '%s="/%s"' % (m.group(1), re.sub(r"\.html$", "", m.group(2))), s)


head, tail = absolute(head), absolute(tail)
# the 404 body goes in after the nav; its script goes in after the footer's own scripts
if tail.count("</body>") != 1:
    die("about.html: </body> not found once")
tail = tail.replace("</body>", script.rstrip() + "\n</body>", 1)
page = head + body + tail

for bad in ('rel="canonical"', 'og:url', 'application/ld+json', 'href="flights.html"'):
    if bad in page:
        die("404.html still has " + bad)
if page.count('id="nav"') != 1 or page.count('class="nf"') != 1 or page.count('<footer class="footer">') != 1:
    die("404.html: menu, body or footer not found exactly once")
_markup = re.sub(r"<script\b.*?</script>", "", page, flags=re.S)
_rel = re.search(r'(href|src)="(?!https?:|/|#|mailto:|tel:|data:)[^"]*"', _markup)
if _rel:
    die("404.html: a relative link is left: " + _rel.group(0))

old = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
if old == page:
    print("w178: public/404.html already up to date")
else:
    open(OUT, "w", encoding="utf-8").write(page)
    print("w178: wrote public/404.html (%d bytes)" % len(page))
