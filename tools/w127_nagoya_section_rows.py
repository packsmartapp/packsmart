#!/usr/bin/env python3
"""
w127: a booking row at the end of four sights sections of the Nagoya Station guide (owner, 2 Dec 2026: "don't we have
affiliate links?"). Plain search rows like w118's: our own words, "(partner link)" (D47), each a GetYourGuide search for
what it names (partner_id D7IXONS, cmp ps-nagoya-station-guide-<section>), rel="nofollow noopener sponsored".

  section (ends before)        placement                  search
  ghibli   (<h2 id="legoland">)  gyg-nagoya-ghibli          Ghibli Park tours
  legoland (<h2 id="aquarium">)  gyg-nagoya-legoland        LEGOLAND Japan tickets
  aquarium (<h2 id="toyota">)    gyg-nagoya-aquarium        Port of Nagoya Public Aquarium
  toyota   (<h2 id="castle">)    gyg-nagoya-toyota          Toyota museum tours and tickets

Idempotent (exact row present: nothing to do; an older row with the same placement is replaced) and asserting (aborts
without writing if an anchor is not found exactly once). Run after w126, before w97 and w72:
    python3 tools/w127_nagoya_section_rows.py
"""
import html
import os
import re
import sys
from urllib.parse import quote

PATH = os.path.join(os.getcwd(), "public", "blog", "nagoya-station-guide.html")
ROWS = [
    ("ghibli", '<h2 id="legoland">', "Going to Ghibli Park?", [("Ghibli Park tours from Nagoya", "ghibli park")]),
    ("legoland", '<h2 id="aquarium">', "Going to LEGOLAND Japan?", [("LEGOLAND Japan tickets", "legoland japan")]),
    ("aquarium", '<h2 id="toyota">', "Going to the aquarium?", [("Port of Nagoya Public Aquarium tickets", "port of nagoya public aquarium")]),
    ("toyota", '<h2 id="castle">', "Into cars?", [("Toyota museum tours and tickets", "toyota museum nagoya")]),
]


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


def row(key, title, picks):
    pid = "gyg-nagoya-" + key
    links = " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=D7IXONS&cmp=ps-nagoya-station-guide-%s" % (quote(q), key)), html.escape(lab))
        for lab, q in picks)
    return pid, ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                 '<strong style="color:#0f0f23;">%s</strong> (partner link): %s</p>') % (pid, html.escape(title), links)


s = open(PATH, encoding="utf-8").read()
orig = s
if "closest('[data-ps-placement]')" not in s:
    die("GA4 placement script missing")
for key, anchor, title, picks in ROWS:
    pid, block = row(key, title, picks)
    if block in s:
        continue
    s = re.sub(r'<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s"[^>]*>.*?</p>\n*' % re.escape(pid), "", s, flags=re.S)
    if s.count(anchor) != 1:
        die("anchor %r found %d times" % (anchor, s.count(anchor)))
    s = s.replace(anchor, block + "\n\n" + anchor, 1)
if ".ps-gyg-s{" not in s:
    die("row style missing on the page")
if s != orig:
    open(PATH, "w", encoding="utf-8").write(s)
    print("w127 done. rows written")
else:
    print("w127 done. nothing to do (already applied)")
