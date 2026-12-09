#!/usr/bin/env python3
"""
w171: images on the day-trip tiles of the country guides (9 Dec 2026, owner: "this is looking so bad", B140).

The "Book <country>'s big days out ahead" boxes (w5, w6 and the waves around them) show each tour as a tile with an emoji
on a coloured square (<span class="ps-kd-ph gN">&#127984;</span>) and a typed price ("from US$45") with
"Prices as of 15 Nov." under the box. This script, for every tile listed in IMAGES:
  - puts the image in the square instead of the emoji (same markup and CSS as w91's Japan tiles, no credit label);
  - replaces the typed price with "See today's price" (the prices were a month old and we cannot re-check them);
  - and, once no tile in a box shows a typed price, drops "Prices as of <date>. " from the box's footer.

The images are AI-made in Canva (owner, 9 Dec 2026: "AI images"), each looked at before use: it shows the place the tile
sells, no identifiable faces, no text or logos; 800x450 webp in public/images/tile-<aid>.webp. Like w91's AI images they
carry no credit label and are never called "our photo".

Idempotent (rewrites each listed tile from IMAGES). Stops without writing if a listed tile is not found.
Run after the scripts that write the boxes:  python3 tools/w171_country_tile_images.py
"""
import os, re, sys
from collections import defaultdict

ROOT = os.getcwd()
IMAGES = {   # data-aid: alt text
    "portugal-att-sintra": "The yellow, red and grey towers of Pena Palace on a wooded hilltop in Sintra under a blue sky",
    "portugal-att-douro": "Terraced vineyards above the Douro River at golden hour, with a wooden rabelo boat on the water",
}
CSS = ('<style id="ps-kd-img-css">.ps-kd-ph.ps-kd-img{position:relative;padding:0;overflow:hidden;background:#eee}'
       '.ps-kd-ph.ps-kd-img img{width:100%;height:100%;object-fit:cover;display:block}'
       '.ps-kd-ph.ps-kd-img small{position:absolute;right:6px;bottom:5px;font-size:10px;line-height:1;color:#fff;'
       'background:rgba(15,15,35,.55);padding:3px 6px;border-radius:999px}'
       '.ps-kd-cr{font-size:11px;color:#999;margin:4px 0 0;text-align:center}.ps-kd-cr a{color:#888}</style>\n')
TODAY_CSS = ('<style id="ps-kd-today-css">.ps-kd .ps-kd-t .ps-kd-p.ps-kd-today{color:#0b6b57!important;font-size:.88rem;'
             'font-weight:700}</style>\n')
PRICE_NOTE = '<span class="ps-kd-p ps-kd-today">See today&rsquo;s price &rarr;</span>'

blog = os.path.join(ROOT, "public", "blog")
found, out = defaultdict(int), {}
for name in sorted(os.listdir(blog)):
    if not name.endswith(".html"):
        continue
    path = os.path.join(blog, name)
    s = orig = open(path, encoding="utf-8").read()
    if 'class="ps-kd-t"' not in s:
        continue
    def put(m):
        aid = m.group(2)
        if aid not in IMAGES:
            return m.group(0)
        found[aid] += 1
        img = ('<span class="ps-kd-ph ps-kd-img"><img src="/images/tile-%s.webp" alt="%s" width="800" height="450" loading="lazy"></span>'
               % (aid, IMAGES[aid]))
        body = re.sub(r'<span class="ps-kd-p[^"]*">[^<]*</span>', PRICE_NOTE, m.group(4))
        return m.group(1) + img + body + "</a>"
    s = re.sub(r'(<a class="ps-kd-t" data-aid="([a-z0-9-]+)"[^>]*>)(<span class="ps-kd-ph[^"]*"(?: aria-hidden="true")?>'
               r'(?:<img[^>]*>(?:<small>[^<]*</small>)?|[^<]*)</span>)(.*?)</a>', put, s)
    if s == orig:
        continue
    # a box's footer loses its price date once none of its tiles shows a typed price
    def foot(m):
        box = m.group(0)
        if re.search(r'from US\$\d', box):
            return box
        return re.sub(r'<p class="ps-kd-f">Prices as of [0-9]+ [A-Za-z]+\. ', '<p class="ps-kd-f">', box)
    s = re.sub(r'<div class="ps-kd ps-kd-img".*?<p class="ps-kd-f">[^<]*</p>', foot, s, flags=re.S)
    for sid, css in (("ps-kd-img-css", CSS), ("ps-kd-today-css", TODAY_CSS)):
        if 'id="%s"' % sid not in s:
            assert s.count("</head>") == 1, name
            s = s.replace("</head>", css + "</head>")
    out[path] = s

missing = [a for a in IMAGES if not found[a]]
nofile = [a for a in IMAGES if not os.path.exists(os.path.join(ROOT, "public", "images", "tile-%s.webp" % a))]
if missing or nofile:
    sys.exit("w171: tile not found %s / image file missing %s; nothing written" % (missing, nofile))
for path, s in out.items():
    open(path, "w", encoding="utf-8").write(s)
print("w171: %d tile(s) on %d page(s) changed" % (sum(found.values()), len(out)))
