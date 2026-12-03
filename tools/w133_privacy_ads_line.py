#!/usr/bin/env python3
"""
w133: one paragraph in the privacy policy about visits from Google ads (owner, 3 Dec 2026, before the Google Search ad
test on the trip cost calculator; D-29 Nov tracking). What the calculator actually does (tools/w86_japan_budget.py,
ATTR): it notes in the browser (localStorage psAttr, 30 days) that the visit came from an ad, from the gclid, gbraid or
wbraid in the link or utm_medium=cpc, and the landing ?src= code; its events carry src and paid; tour links get "-ads"
on their campaign tag. It never sends the click ID anywhere itself; Google Analytics and Google Ads receive what they
normally receive from the link.

The paragraph goes right after the Pocket Guides' Usage Data paragraph, with the marker id="ads-privacy", and the page's
"Last updated" moves to the date the text changed (a real content change). Idempotent (the exact paragraph present:
nothing to do; an older one with the marker is replaced) and asserting (aborts without writing if an anchor is not found
exactly once). Run after w128, before w104:
    python3 tools/w133_privacy_ads_line.py
"""
import os
import re
import sys

PATH = os.path.join(os.getcwd(), "public", "privacy-policy.html")
UPDATED = "December 3, 2026"
PARA = ('<p id="ads-privacy">If you arrive on our trip cost calculator from a Google ad, the calculator notes in your '
        'browser, for 30 days, that the visit came from an ad (from the ad click code Google adds to the link), so we '
        'can tell whether the ad was useful. We use this only to measure our ads; it does not identify you, and we do '
        'not sell it or use it for anything else. Google handles ad clicks under its own privacy policy.</p>')
ANCHOR_RX = r'(<p>Our offline Pocket Guides count anonymous taps[^<]*</p>)'


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


s = open(PATH, encoding="utf-8").read()
o = s
if PARA not in s:
    s = re.sub(r'\n?\s*<p id="ads-privacy">.*?</p>', "", s, flags=re.S)
    m = re.findall(ANCHOR_RX, s)
    if len(m) != 1:
        die("the Pocket Guides usage paragraph found %d times" % len(m))
    s = s.replace(m[0], m[0] + "\n    " + PARA, 1)
    n = len(re.findall(r"<p>Last updated: [^<]*</p>", s))
    if n != 1:
        die("Last updated line found %d times" % n)
    s = re.sub(r"<p>Last updated: [^<]*</p>", "<p>Last updated: %s</p>" % UPDATED, s, count=1)
if s != o:
    open(PATH, "w", encoding="utf-8").write(s)
    print("w133 done. paragraph written")
else:
    print("w133 done. nothing to do (already applied)")
