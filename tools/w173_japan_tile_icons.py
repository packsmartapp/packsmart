#!/usr/bin/env python3
"""
w173: drawn icons on the "What do you need first?" tiles of the Japan articles (9 Dec 2026, owner: "these icons look
dated", then "yes do Japan too"), the same drawings as the country guides (w172) from tools/tile_icons.py.

The Japan pages are the articles whose Packy pop-up is set to Japan (data-country="japan"). Each tile's phone emoji
becomes the drawing for its category (EMOJI in tile_icons.py); an emoji with no category gets the map pin and is listed,
so it can be given one. Idempotent: drawn tiles have no emoji left to swap.

The page generators write the emoji tiles, so run this after them (and after w172):  python3 tools/w173_japan_tile_icons.py
"""
import glob, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tile_icons

changed, tiles, missing = 0, 0, {}
for path in sorted(glob.glob(os.path.join("public", "blog", "*.html"))):
    s = open(path, encoding="utf-8").read()
    if 'data-country="japan"' not in s or 'class="psn-tile"' not in s:
        continue
    new, n, miss = tile_icons.swap_all(s)
    for m in miss:
        missing.setdefault(m, []).append(os.path.basename(path))
    if new != s:
        open(path, "w", encoding="utf-8").write(new)
        changed += 1
        tiles += n
left = sum(1 for p in glob.glob(os.path.join("public", "blog", "*.html"))
           if 'data-country="japan"' in open(p, encoding="utf-8").read() and '<span class="em">' in open(p, encoding="utf-8").read())
print("w173: %d page(s) changed, %d tile(s) drawn; %d Japan page(s) still with an emoji tile" % (changed, tiles, left))
for code, pages in sorted(missing.items()):
    print("  no drawing for &#%s; (map pin) on %s" % (code, ", ".join(pages[:3])))
if left:
    sys.exit(1)
