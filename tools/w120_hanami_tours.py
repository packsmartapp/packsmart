#!/usr/bin/env python3
"""
w120: cherry blossom (hanami) tours for spring 2027 (owner, 2 Dec 2026). A seasonal row of the food tour partner's
four hanami tours (tools/arigato_row.py row(): our own words, "(partner link)", rel="nofollow noopener sponsored",
the owner's tracking code and a Sub ID per page). The tour pages were read on 2 Dec 2026: each is a 3-hour tour with a
local guide, bookable from March 2027 (Yanaka daytime with a hanami bento lunch; Nakameguro evening; Kyoto evening
around Demachiyanagi; Osaka daytime).

  page                                    where                                                  tours
  japan-travel-packing-guide              after the "Cherry Blossoms (late March-April)" line    all four
  japan-travel-packing-guide-from-india   after the 2027 facts box (w84)                         all four
  japan-7-day-itinerary-budget            after the 2027 facts box (w84)                         all four
  ueno-station-guide                      end of "Ueno Park and the cherry blossoms" (after       Yanaka, Nakameguro
                                          the food tours box, before "Getting online: eSIM")
  kyoto-travel-guide, kyoto-station-guide after the food tours box (w105)                        Kyoto
  osaka-travel-guide                      after the food tours box (w105)                        Osaka
  japan-cherry-blossoms-2027              above the Tokyo tours widget (its "Popular searches"   all four, as a photo box
                                          row stays under the widget)                            (8 Dec 2026)

The cherry blossom article gets a 2 x 2 photo box (arigato_row.box with HANAMI_CARDS: one photo per tour from the
partner's kit, no faces, "Photos: Arigato Travel.") instead of the text row; it is removed on the same date.

Seasonal: from 20 April 2027 (after the blossoms, the tours stop selling) the script REMOVES every row it added, so the
pages tidy themselves on the next chain run. Placement ids "arigato-hanami-<page>".

Idempotent (the exact row already there is left as it is; an older row with the same placement is replaced) and
asserting (aborts without writing anything if an anchor is not found exactly once).
Run right after w118, before w106, w97 and w72:  python3 tools/w120_hanami_tours.py
"""
import datetime
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arigato_row import HANAMI_CARDS, box, row  # noqa: E402

BLOG = os.path.join(os.getcwd(), "public", "blog")
UNTIL = datetime.date(2027, 4, 20)
CSS = '<style>/* ps-w120-css */.ps-gyg-s{text-align:center;font-size:.85rem;color:#3f7f70;margin:0 0 14px}</style>\n'

YANAKA = ("Yanaka daytime hanami, Tokyo", "yanaka-hanami")
NAKAMEGURO = ("Nakameguro evening hanami, Tokyo", "nakameguro-evening-hanami")
KYOTO = ("Hanami in Demachiyanagi, Kyoto", "kyoto-evening-hanami")   # "evening" in the address, "Daytime" in the partner's sheet (8 Dec 2026)
OSAKA = ("Daytime hanami, Osaka", "osaka-cherry-blossom-daytime")
ALL = [YANAKA, NAKAMEGURO, KYOTO, OSAKA]
TITLE = "Cherry blossom tours, spring 2027"

# page, regex for the insertion point (the row goes right AFTER the match, or BEFORE it if before=True), tours
PAGES = [
    ("japan-travel-packing-guide", r"<p><strong>Cherry Blossoms \(late March-April\):</strong>[^\n]*?</p>\n", False, ALL),
    ("japan-travel-packing-guide-from-india", r"Checked against official sources on 24 November 2026\.</p></div>\n", False, ALL),
    ("japan-7-day-itinerary-budget", r"Checked against official sources on 24 November 2026\.</p></div>\n", False, ALL),
    ("ueno-station-guide", r'<h2\b[^>]*>\s*Getting online: eSIM\s*</h2>', True, [YANAKA, NAKAMEGURO]),
    ("kyoto-travel-guide", r'<h2\b[^>]*>\s*Getting to and around Kyoto\s*</h2>', True, [KYOTO]),
    ("kyoto-station-guide", r'<h2\b[^>]*>\s*Leaving Kyoto by train or bus\s*</h2>', True, [KYOTO]),
    ("osaka-travel-guide", r'<h2\b[^>]*>\s*Getting to and around Osaka\s*</h2>', True, [OSAKA]),
    # 5 Dec 2026 (w156); since 8 Dec 2026 a photo box (HANAMI_CARDS), above the Tokyo tours widget
    ("japan-cherry-blossoms-2027", r'<div class="ps-gyg" data-ps-placement="gyg-japan-cherry-blossoms-2027">', True, "box"),
]


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


expired = datetime.date.today() >= UNTIL
out, changed = {}, []
for page, anchor, before, tours in PAGES:
    path = os.path.join(BLOG, page + ".html")
    if not os.path.isfile(path):
        die("page missing: " + path)
    s = open(path, encoding="utf-8").read()
    orig = s
    pid = "arigato-hanami-" + page
    block = box(pid, TITLE, HANAMI_CARDS) if tours == "box" else row(pid, TITLE, tours)
    if expired or block not in s:
        s = re.sub(r'<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s"[^>]*>.*?</p>\n*' % re.escape(pid), "", s, flags=re.S)
        s = re.sub(r'<div class="ar-box" data-ps-placement="%s">.*?<p class="ar-cr">.*?</p>\n</div>\n*' % re.escape(pid), "", s, flags=re.S)
        if not expired:
            hs = list(re.finditer(anchor, s))
            if len(hs) != 1:
                die("anchor %r found %d times on %s" % (anchor, len(hs), page))
            i = hs[0].start() if before else hs[0].end()
            s = s[:i] + block + ("\n\n" if before else "\n") + s[i:]
            if "closest('[data-ps-placement]')" not in s:
                die("GA4 placement script missing on " + page)
            if ".ps-gyg-s{" not in s:
                if s.count("</head>") != 1:
                    die("</head> not found once on " + page)
                s = s.replace("</head>", CSS + "</head>", 1)
    if s != orig:
        out[path] = s
        changed.append(page)

for p, s in out.items():
    open(p, "w", encoding="utf-8").write(s)
verb = "removed (season over) from" if expired else "added to"
print("w120 done. %s" % ((verb + ": " + ", ".join(changed)) if changed else "nothing to do (already applied)"))
