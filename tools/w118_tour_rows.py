#!/usr/bin/env python3
"""
w118: one quiet row of tour searches on the Osaka and Kyoto travel guides (2 Dec 2026, owner: from GetYourGuide's
best-seller list for Japan). Plain text links, no widget and no new box: the same markup as the "Popular from Fukuoka"
row of w98 (class "ps-gyg-s ps-gyg-picks"), in our own words with "(partner link)" (D47), each a GetYourGuide search
for what the link names (partner_id D7IXONS, its own cmp tag), rel="nofollow noopener sponsored" (never noreferrer).

  page                 placement                       where                                         searches (cmp)
  osaka-travel-guide   gyg-osaka-travel-guide-more     end of "The main sights in the city" (after   Sumo shows (-more-1),
                                                       Dotonbori ... USJ), before "What to eat"     Dotonbori river cruise (-more-2)
  kyoto-travel-guide   gyg-kyoto-travel-guide-more     end of "Day trips from Kyoto" (after the      Sagano train and Hozugawa river
                                                       Amanohashidate boxes), before the sights     boat (-more-1), Fushimi Inari, Arashiyama
                                                                                                     and Kinkaku-ji tours (-more-2)

The row's look comes from the page's .ps-gyg-s rule (w38 and w41 put it there); if a page lacks it, a small <style>
with the marker ps-w118-css is added once before </head>. The GA4 placement script is already on both pages (checked).

Idempotent (the exact row already there is left as it is; an older row with the same placement is replaced) and
asserting (aborts without writing anything if an anchor heading is not found exactly once or the placement script is
missing). Run right after w105, before w97 and w72:  python3 tools/w118_tour_rows.py
"""
import html
import os
import re
import sys
from urllib.parse import quote

ROOT = os.getcwd()
BLOG = os.path.join(ROOT, "public", "blog")
PARTNER = "D7IXONS"

# page, the heading the row goes before (regex on the <h2> tag, optional w116 marker before it), title, picks
PAGES = [
    ("osaka-travel-guide", r'(?:<!-- ps-food-v\d+ -->\n)?<h2 id="food">', "More things to book in Osaka",
     [("Sumo shows", "osaka sumo show"), ("Dotonbori river cruise", "dotonbori river cruise")]),
    ("kyoto-travel-guide", r'<h2 id="sights">', "More things to book from Kyoto",
     [("Sagano train and Hozugawa river boat", "sagano romantic train hozugawa river"),
      ("Fushimi Inari, Arashiyama and Kinkaku-ji tours", "kyoto fushimi inari arashiyama kinkakuji tour")]),   # not Amanohashidate: the page has its own boxes just above (2 Dec 2026)
]

CSS = ('<style>/* ps-w118-css */.ps-gyg-s{text-align:center;font-size:.85rem;color:#3f7f70;margin:0 0 14px}</style>\n')


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


def row(page, title, picks):
    pid = "gyg-%s-more" % page
    links = " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=ps-%s-more-%d" % (quote(q), PARTNER, page, n)),
            html.escape(lab))
        for n, (lab, q) in enumerate(picks, 1))
    return pid, ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">%s</strong> (partner link): %s</p>') % (pid, html.escape(title), links)


out, changed = {}, []
for page, anchor, title, picks in PAGES:
    path = os.path.join(BLOG, page + ".html")
    if not os.path.isfile(path):
        die("page missing: " + path)
    s = open(path, encoding="utf-8").read()
    orig = s
    if "closest('[data-ps-placement]')" not in s:
        die("GA4 placement script missing on " + page)
    pid, block = row(page, title, picks)
    if block not in s:
        s = re.sub(r'<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s"[^>]*>.*?</p>\n*' % re.escape(pid), "", s, flags=re.S)
        hs = list(re.finditer(anchor, s))
        if len(hs) != 1:
            die("anchor %r found %d times on %s" % (anchor, len(hs), page))
        i = hs[0].start()
        s = s[:i] + block + "\n\n" + s[i:]
    if ".ps-gyg-s{" not in s:
        if s.count("</head>") != 1:
            die("</head> not found once on " + page)
        s = s.replace("</head>", CSS + "</head>", 1)
    if s.count('data-ps-placement="%s"' % pid) != 1:
        die("placement %s not on %s exactly once" % (pid, page))
    if s != orig:
        out[path] = s
        changed.append(page)

for p, s in out.items():
    open(p, "w", encoding="utf-8").write(s)
print("w118 done. %s" % ("added to: " + ", ".join(changed) if changed else "nothing to do (already applied)"))
