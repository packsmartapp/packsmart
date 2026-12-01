#!/usr/bin/env python3
"""
w91: the owner's own October 2026 photos on the Japan attraction tiles (29 Nov 2026, owner: the ticket seller has not
replied about using its photos, so we use our own). Each tile in the "Book Japan's big attractions ahead" box
(<a class="ps-kd-t" data-aid="japan-att-...">) has a coloured square with an emoji (<span class="ps-kd-ph ...">);
for the attractions in PHOTOS this script puts the photo in that square instead, with a small "Our photo" credit.

The photos are the owner's own, checked before use: they show what the tile sells (the Harry Potter studio tour
entrance, teamLab Borderless, the Sanrio Puroland entrance, teamLab Planets, DisneySea's Mediterranean Harbor with the volcano), with no
identifiable faces; files in public/images/att-*.webp, 640x360. Since 1 Dec 2026 the Disneyland, USJ, aquarium, sumo,
Shinkansen and Rail Pass tiles use AI-made images the owner supplied, labelled "AI image" (they replaced Wikimedia photos).

Idempotent: re-running rewrites each listed tile's picture and label from PHOTOS, so a change here reaches the pages. Run after the scripts
that write the attraction boxes:  python3 tools/w91_attraction_photos.py
Stops without writing if a listed page has none of the tiles.
"""
import os, re, sys

ROOT = os.getcwd()
PAGES = ["japan-travel-packing-guide", "japan-travel-packing-guide-from-india", "japan-7-day-itinerary-budget"]
PHOTOS = {   # data-aid suffix: (file, alt)
    "harrypotter": ("att-harrypotter", "Visitors walking up to the glass entrance of the Making of Harry Potter studio tour in Tokyo"),
    "teamlab-borderless": ("att-teamlab-borderless", "A room of glowing amber and silver light spheres at teamLab Borderless in Tokyo"),
    "sanrio": ("att-sanrio", "The rainbow-arched entrance of Sanrio Puroland under a blue sky"),
    "teamlab": ("att-teamlab-planets", "Glowing egg-shaped light sculptures on grass at teamLab Planets in Toyosu"),
    "disneysea": ("att-disneysea", "Tokyo DisneySea's harbour plaza with the volcano behind on a sunny day"),
    # AI-made images the owner supplied (1 Dec 2026, owner: "You can crop and use these images"), labelled
    # "AI image" on the tile so no one reads them as our own photos. Cropped to 640x360; the sumo crop shows no faces,
    # and the invented dates and price on the rail pass ticket are blurred. They replaced the Wikimedia photos.
    "disneyland": ("att-disneyland", "Illustration of Cinderella Castle at Tokyo Disneyland under a clear evening sky", "AI image"),
    "shinkansen": ("att-shinkansen", "Illustration of a white and blue Shinkansen bullet train at a station platform", "AI image"),
    "sumo-practice": ("att-sumo", "Illustration of two sumo wrestlers pushing against each other on a stable's practice ring, shown from the shoulders down", "AI image"),
    # the owner's own: the valley road in Hakuba under the Alps (the private car with driver, "you plan the route")
    "fuji-hakone": ("att-private-car", "A quiet road through farmland in Hakuba with the Japanese Alps behind", "Our photo"),
    "usj": ("att-usj", "Illustration of the colourful Super Nintendo World area at Universal Studios Japan", "AI image"),
    "kaiyukan": ("att-kaiyukan", "Illustration of a whale shark swimming in a huge blue aquarium tank", "AI image"),
    "jrpass": ("att-jrpass", "Illustration of a hand holding a Japan Rail Pass in front of a Shinkansen", "AI image"),
}
# Full credits with links, added once under each box that holds a photo from another photographer (CC BY asks for the
# author, the licence and a link; a tile is itself a link, so the linked credit sits in the box's footer instead)
CREDITS = {}   # no photos from other photographers left (1 Dec 2026); kept for any future CC BY photo
FOOT = re.compile(r'(<p class="ps-kd-f">[^<]*</p>)(?:\n<p class="ps-kd-cr">.*?</p>)?')

CSS = ('<style id="ps-kd-img-css">.ps-kd-ph.ps-kd-img{position:relative;padding:0;overflow:hidden;background:#eee}'
       '.ps-kd-ph.ps-kd-img img{width:100%;height:100%;object-fit:cover;display:block}'
       '.ps-kd-ph.ps-kd-img small{position:absolute;right:6px;bottom:5px;font-size:10px;line-height:1;color:#fff;'
       'background:rgba(15,15,35,.55);padding:3px 6px;border-radius:999px}'
       '.ps-kd-cr{font-size:11px;color:#999;margin:4px 0 0;text-align:center}.ps-kd-cr a{color:#888}</style>\n')
TILE = re.compile(r'(<a class="ps-kd-t" data-aid="japan-(?:att|rail|car)-(%s)"[^>]*>)<span class="ps-kd-ph[^"]*"(?: aria-hidden="true")?>(?:<img[^>]*><small>[^<]*</small>|[^<]*)</span>' % "|".join(PHOTOS))

plans, problems = {}, []
for slug in PAGES:
    path = os.path.join(ROOT, "public", "blog", slug + ".html")
    s = open(path, encoding="utf-8").read()
    if 'data-aid="japan-att-' not in s:
        problems.append(slug + " (no attraction tiles)")
        continue
    def put(m):
        f, alt, credit = (PHOTOS[m.group(2)] + ("Our photo",))[:3]
        return (m.group(1) + '<span class="ps-kd-ph ps-kd-img"><img src="/images/%s.webp" alt="%s" width="640" height="360" loading="lazy">'
                '<small>%s</small></span>') % (f, alt, credit)
    new = TILE.sub(put, s)
    # a credit line under each box whose tiles use someone else's photo
    out, pos = [], 0
    for m in FOOT.finditer(new):
        start = new.rfind('class="ps-kd-g', 0, m.start())
        box = new[start:m.start()] if start >= 0 else ""
        cr = [CREDITS[k] for k in CREDITS if re.search(r'data-aid="japan-(?:att|rail|car)-%s"' % re.escape(k), box) and '/images/%s.webp' % PHOTOS[k][0] in box]
        out.append(new[pos:m.start()] + m.group(1) + ('\n<p class="ps-kd-cr">%s</p>' % " ".join(cr) if cr else ""))
        pos = m.end()
    new = "".join(out) + new[pos:]
    new = re.sub(r'<style id="ps-kd-img-css">.*?</style>\n', '', new, flags=re.S)
    new = new.replace("</head>", CSS + "</head>", 1)
    if new != s:
        plans[path] = new
if problems:
    sys.exit("w91 aborted, nothing written: " + "; ".join(problems))
for path, s in plans.items():
    open(path, "w", encoding="utf-8").write(s)
print("w91 done. Own photos on the attraction tiles of %d page(s); %d file(s) changed." % (len(PAGES), len(plans)))
