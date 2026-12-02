#!/usr/bin/env python3
"""
w124: winter tour searches (owner, 2 Dec 2026, after the tours partner's advice that the Sapporo Snow Festival and
New Year cultural experiences convert well from December to March). Plain search rows in our own words, "(partner
link)" (D47), each a GetYourGuide search for what it names (partner_id D7IXONS, its own cmp tag), rel="nofollow
noopener sponsored" (never noreferrer). Hakuba is not touched: its tours row already offers ski and snowboard lessons.

  page                         where                                                   placement                    until
  sapporo-station-guide        end of "Sapporo Snow Festival 2027" (before the        gyg-sapporo-snow-festival    12 Feb 2027
                               "To New Chitose Airport" heading)
  sapporo-pocket               a line before the trip planner card (Find tab)          gyg-sapporo-pk-snow          12 Feb 2027
  japan (the hub)              inside "New Year in Japan 2026/27", before its last     gyg-hub-newyear              5 Jan 2027
                               line (w73 drops the whole section on 5 Jan 2027)

The festival runs 4 to 11 February 2027 (snowfes.com, in docs/research/sapporo-sources.md). After each "until" date the
script removes what it added, so the pages tidy themselves on the next chain run; the hub row also goes when w73 drops
the New Year section. Idempotent (exact block present: nothing to do) and asserting (aborts without writing anything if
an anchor is not found exactly once while the row is due).
Run after w118 (and w73), before w97 and w72:  python3 tools/w124_winter_tour_rows.py
"""
import datetime
import html
import os
import re
import sys
from urllib.parse import quote

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
TODAY = datetime.date.today()
CSS = '<style>/* ps-w124-css */.ps-gyg-s{text-align:center;font-size:.85rem;color:#3f7f70;margin:0 0 14px}</style>\n'


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


def links(cmp, picks, style):
    return " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="%s">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=D7IXONS&cmp=%s-%d" % (quote(q), cmp, n)), style, html.escape(lab))
        for n, (lab, q) in enumerate(picks, 1))


def row(pid, title, cmp, picks, font="font-family:'DM Sans',sans-serif;"):
    # the hub has its own fonts: its row takes them (font="")
    return ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;%s">'
            '<strong style="color:#0f0f23;">%s</strong> (partner link): %s</p>') % (
        pid, font, html.escape(title), links(cmp, picks, "color:#0a8f78;font-weight:700;"))


SNOW = [("Sapporo Snow Festival tours", "sapporo snow festival")]
JOBS = [
    # path, placement, block, anchor regex, before?, until
    ("blog/sapporo-station-guide.html", "gyg-sapporo-snow-festival",
     row("gyg-sapporo-snow-festival", "Going for the Snow Festival?", "ps-sapporo-station-guide-snow", SNOW),
     r'<h2\b[^>]*>\s*To New Chitose Airport: the Airport Train\s*</h2>', True, datetime.date(2027, 2, 12)),
    ("sapporo-pocket.html", "gyg-sapporo-pk-snow",
     ('<p class="offer" id="snowOffer" data-ps-placement="gyg-sapporo-pk-snow" style="margin:12px 0 0;font-size:.9rem;'
      'color:#3d4659;text-align:center">Snow Festival, 4 to 11 February (partner link): %s</p>\n') % links(
         "ps-sapporo-pocket-snow", SNOW, "font-weight:800;color:#0a8f78;"),
     r'<!-- ps-pg-plan -->', True, datetime.date(2027, 2, 12)),
    ("japan.html", "gyg-hub-newyear",
     row("gyg-hub-newyear", "New Year experiences", "ps-japan-hub-newyear",
         [("Tokyo", "tokyo new year"), ("Kyoto", "kyoto new year"), ("Osaka", "osaka new year")], font=""),
     r'<p class="jp-esim-line">📞 Booking dinners or a ryokan by phone over New Year\?', True, datetime.date(2027, 1, 5)),
]

out, changed = {}, []
for rel, pid, block, anchor, before, until in JOBS:
    path = os.path.join(PUB, rel)
    s = open(path, encoding="utf-8").read()
    orig = s
    due = TODAY < until
    if not (due and block in s):
        # remove any version of this row or line
        s = re.sub(r'<p [^>]*data-ps-placement="%s"[^>]*>.*?</p>\n*' % re.escape(pid), "", s, flags=re.S)
        if due:
            hs = list(re.finditer(anchor, s))
            if rel == "japan.html" and not hs:
                pass   # w73 has dropped the New Year section: nothing to add to
            elif len(hs) != 1:
                die("anchor %r found %d times in %s" % (anchor, len(hs), rel))
            else:
                i = hs[0].start()
                s = s[:i] + block + ("\n\n" if rel.startswith("blog/") else "") + s[i:]
                if "closest('[data-ps-placement]')" not in s and rel != "sapporo-pocket.html":
                    die("GA4 placement script missing in " + rel)
                if rel != "sapporo-pocket.html" and ".ps-gyg-s{" not in s:
                    if s.count("</head>") != 1:
                        die("</head> not found once in " + rel)
                    s = s.replace("</head>", CSS + "</head>", 1)
    if s != orig:
        out[path] = s
        changed.append(rel)

for p, s in out.items():
    open(p, "w", encoding="utf-8").write(s)
print("w124 done. %s" % ("changed: " + ", ".join(changed) if changed else "nothing to do (already applied)"))
