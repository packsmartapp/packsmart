#!/usr/bin/env python3
"""
w236: moves the links to the two refreshed 2027 articles (B397, 19 Dec 2026), after w234 and w235:
  diwali-2026-international-trips-from-india  -> diwali-2027-international-trips-from-india
  best-summer-travel-destinations-india-2026  -> best-summer-travel-destinations-india-2027
in public/ (pages, sitemap) and tools/ (except w234 and w235, which name the old files), and adds 301s from the old
addresses (with and without .html) to vercel.json. Idempotent. Run:  python3 -I tools/w236_move_2027_slugs.py
"""
import json
import os
import re

MOVES = {"diwali-2026-international-trips-from-india": "diwali-2027-international-trips-from-india",
         "best-summer-travel-destinations-india-2026": "best-summer-travel-destinations-india-2027"}
SKIP = {"w234_diwali_2027.py", "w235_summer_2027.py", "w236_move_2027_slugs.py"}


def main():
    changed = []
    for top in ("public", "tools"):
        for d, _, fs in os.walk(top):
            for f in fs:
                if f in SKIP or not f.endswith((".html", ".xml", ".txt", ".py", ".json", ".js")):
                    continue
                p = os.path.join(d, f)
                t = open(p, encoding="utf-8").read()
                n = t
                for a, b in MOVES.items():
                    n = n.replace(a, b)
                if n != t:
                    open(p, "w", encoding="utf-8").write(n)
                    changed.append(p)
    v = open("vercel.json", encoding="utf-8").read()
    add = []
    for a, b in MOVES.items():
        for s in ("/blog/" + a, "/blog/" + a + ".html"):
            if '"source": "%s"' % s not in v:
                add.append('    {\n      "source": "%s",\n      "destination": "/blog/%s",\n      "permanent": true\n    },\n' % (s, b))
    if add:
        i = v.index('"redirects": [') + len('"redirects": [')
        i = v.index("\n", i) + 1
        v = v[:i] + "".join(add) + v[i:]
        json.loads(v)
        open("vercel.json", "w", encoding="utf-8").write(v)
    print("w236: %d files, %d redirects" % (len(changed), len(add)))
    for p in changed:
        print("  " + p)


if __name__ == "__main__":
    main()
