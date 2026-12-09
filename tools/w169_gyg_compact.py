#!/usr/bin/env python3
"""
w169: the tours widget boxes, compact on wide screens and with one links row (owner, 9 Dec 2026: "this part looks loose,
can we compact it a bit", then "check this in other pages as well").

On the Japan pages' wide layout (w77) every partner block runs the full width of the white panel, so the tours widget's
three cards and photos come out very large. Two changes, on every page with a tours widget box (`.ps-gyg`):

1. CSS (`<style id="ps-gyg-compact">` before </head>, only on pages with the wide layout): from 1200 px wide the box and
   the links row under it are 760 px wide and centred, so the cards are smaller. Phones and tablets are unchanged.
2. One links row instead of two: where the box ends with its own "See more ..." line and the next element is that box's
   own row of searches (placement `gyg-...-picks`), the "See more" link moves to the front of the row and its line goes.
   Same links, same campaigns. The row's "(partner link)" becomes "(partner links)". If the widget does not load the box
   hides itself (its script), and the row with every search stays, which is also why the link moves out of the box.

The cherry blossom page's generator (w156) already does both for its box; this script finds nothing more to do there.

Idempotent (style id, and a merged box has no "See more" line left). Run after w120 and before w168:
  python3 tools/w169_gyg_compact.py
"""
import glob
import os
import re

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
CSS = ('<style id="ps-gyg-compact">@media(min-width:1200px){:is(.content,.article) .ps-gyg[data-ps-placement],'
       ':is(.content,.article) .ps-gyg-picks[data-ps-placement]{max-width:760px!important;margin-left:auto!important;'
       'margin-right:auto!important}}</style>\n')
WIDE = ':is(.content,.article) [data-ps-placement]'   # w77's wide layout
SEE = re.compile(r'<p class="ps-gyg-s" style="margin:8px 0 0;">(<a href="[^"]*" target="_blank" rel="nofollow noopener sponsored"'
                 r' style="color:#0a8f78;font-weight:700;">[^<]*</a>) \(partner link\)</p>\n')
ROW = re.compile(r'(<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="gyg-[^"]+" style=")margin:4px 0 24px;'
                 r'([^"]*">)(<strong[^>]*>[^<]*</strong>) \(partner link\): ')

pages = sorted(glob.glob(os.path.join(PUB, "*.html")) + glob.glob(os.path.join(PUB, "blog", "*.html")))
css_n = merged = 0
changed = []
for path in pages:
    s = open(path, encoding="utf-8").read()
    if 'class="ps-gyg"' not in s:
        continue
    t = s
    if WIDE in t and 'id="ps-gyg-compact"' not in t:
        assert t.count("</head>") == 1, path
        t = t.replace("</head>", CSS + "</head>")
        css_n += 1
    for m in list(re.finditer(r'<div class="ps-gyg" data-ps-placement="[^"]+"', t))[::-1]:
        i = m.start()
        e = t.index("</script>\n</div>", i) + len("</script>\n</div>")
        box = t[i:e]
        sm = SEE.search(box)
        if not sm:
            continue
        rest = t[e:]
        lead = len(rest) - len(rest.lstrip("\n"))
        rm = ROW.match(rest, lead)
        if not rm:
            continue
        row = rm.group(1) + "margin:-6px 0 24px;" + rm.group(2) + rm.group(3) + " (partner links): " + sm.group(1) + " &middot; "
        t = t[:i] + box[:sm.start()] + box[sm.end():] + rest[:lead] + row + rest[rm.end():]
        merged += 1
    if t != s:
        open(path, "w", encoding="utf-8").write(t)
        changed.append(os.path.relpath(path, PUB))
print("w169: %d page(s) changed; compact CSS added on %d, %d links row(s) merged" % (len(changed), css_n, merged))
