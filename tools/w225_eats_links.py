#!/usr/bin/env python3
"""w225: a "where to eat" line under the stays banner on three Japan articles (18 Dec 2026, B370, owner: "Add the links").

Our own where-to-eat pages (w224, D93) get a light callout right after w223's stays banner (<!--ps-stays:end-->), between
<!--ps-eats:start--> and <!--ps-eats:end--> markers: the Shinjuku Station guide and the Golden Gai article to
/where-to-eat-in-tokyo#shinjuku, the Hakuba article to /where-to-eat-in-hakuba. The count comes from the eats JSON. Not an
ad: no partner, no affiliate link. Idempotent: an old block is removed and the new one put back after the stays banner.
Run after w223 (it moves the stays banner) and w224, then w69 (read times).
    python3 -I tools/w225_eats_links.py
"""
import json
import os
import re
import sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")


def die(msg):
    print("ABORT w225: " + msg)
    sys.exit(1)


def area(place, key):
    d = json.load(open(os.path.join(ROOT, "tools", place + "_eats.json"), encoding="utf-8"))
    for a in d["areas"]:
        if a["key"] == key and a.get("live"):
            return a
    die("%s_eats.json: no live area %s" % (place, key))


PAGES = [  # article, eats page, area key, place name, src
    ("blog/shinjuku-station-guide.html", "tokyo", "shinjuku", "Shinjuku", "art_shinjuku"),
    ("blog/golden-gai-omoide-yokocho.html", "tokyo", "shinjuku", "Shinjuku", "art_goldengai"),
    ("blog/hakuba.html", "hakuba", "happo", "Hakuba", "art_hakuba"),
]
BLOCK = re.compile(r"<!--ps-eats:start-->.*?<!--ps-eats:end-->\n\n?", re.S)
END = "<!--ps-stays:end-->\n\n"
changed = 0
for rel, place, key, name, src in PAGES:
    path = os.path.join(PUB, rel)
    s = open(path, encoding="utf-8").read()
    s0 = s
    a = area(place, key)
    href = "/where-to-eat-in-%s?src=%s#%s" % (place, src, key)
    types = len({p["type"] for p in a["places"]})
    block = ('<!--ps-eats:start--><p style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;'
             'border-radius:0 8px 8px 0;font-size:0.92rem;margin:-14px 0 28px;">Hungry? <a href="%s" '
             'style="color:#00C9A7;text-decoration:underline;font-weight:700;" '
             'onclick="if(window.gtag)gtag(\'event\',\'eats_link\',{page:\'%s\'})">Where to eat in %s</a>: %d places '
             'we checked ourselves, %d kinds of food. Not an ad, no affiliate links.</p><!--ps-eats:end-->\n'
             % (href, src, name, len(a["places"]), types))
    s = BLOCK.sub("", s)
    if s.count(END) != 1:
        die("%s: the stays banner's end marker was not found once (run w223 first)" % rel)
    s = s.replace(END, END + block + "\n", 1)   # after the blank line, so w223's own block pattern still matches
    if s.count("<!--ps-eats:start-->") != 1:
        die("%s: eats block not placed once" % rel)
    if s != s0:
        open(path, "w", encoding="utf-8").write(s)
        changed += 1
print("w225 done. %d page(s) changed; the eats line is on %d articles." % (changed, len(PAGES)))
