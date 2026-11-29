#!/usr/bin/env python3
"""
w91: the owner's own October 2026 photos on the Japan attraction tiles (29 Nov 2026, owner: the ticket seller has not
replied about using its photos, so we use our own). Each tile in the "Book Japan's big attractions ahead" box
(<a class="ps-kd-t" data-aid="japan-att-...">) has a coloured square with an emoji (<span class="ps-kd-ph ...">);
for the attractions in PHOTOS this script puts the photo in that square instead, with a small "Our photo" credit.

The photos are the owner's own, checked before use: they show what the tile sells (the Harry Potter studio tour
entrance, teamLab Borderless, the Sanrio Puroland entrance, teamLab Planets, DisneySea's Mediterranean Harbor with the volcano), with no
identifiable faces; files in public/images/att-*.webp, 640x360. One exception, marked with its own credit: the USJ
tile uses a public-domain (CC0) photo from Wikimedia Commons, since the owner has not been to USJ.

Idempotent: a tile that already has the photo is left as it is (marker: class "ps-kd-img"). Run after the scripts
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
    # not ours: Rebirth10, CC0 (public domain), via Wikimedia Commons, File:USJ_2018.09-24.jpg; credited anyway
    # not ours: Dick Thomas Johnson, CC BY 2.0 (credit required), via Wikimedia Commons,
    # File:Tokyo_Disneyland_Cinderella_Castle_(53441923868).jpg; the linked credit goes in the line under the box (CREDITS)
    "disneyland": ("att-disneyland", "Cinderella Castle at Tokyo Disneyland with a pond in front, under a clear blue sky", "Photo: Dick Thomas Johnson, CC BY 2.0"),
    # not ours: PeterW1950, CC0, via Wikimedia Commons, File:Shinkansen_700_series_2016-10-22.jpg (the train tiles)
    "shinkansen": ("att-shinkansen", "A white and blue Shinkansen bullet train waiting at a station platform", "Photo: PeterW1950, CC0"),
    # not ours: PH1 (AW) M. Clayton Farrington, public domain (US Navy), via Wikimedia Commons, File:Sumoworkout.JPG;
    # cropped to the ring and the wrestlers' legs so no face is shown
    "sumo-practice": ("att-sumo", "Sumo wrestlers in loincloths stepping around the rope ring of a stable's practice floor", "Photo: M. C. Farrington, public domain"),
    # the owner's own: the valley road in Hakuba under the Alps (the private car with driver, "you plan the route")
    "fuji-hakone": ("att-private-car", "A quiet road through farmland in Hakuba with the Japanese Alps behind", "Our photo"),
    "usj": ("att-usj", "The entrance arch of Universal Studios Japan in Osaka under a blue sky", "Photo: Rebirth10, CC0"),
}
# Full credits with links, added once under each box that holds a photo from another photographer (CC BY asks for the
# author, the licence and a link; a tile is itself a link, so the linked credit sits in the box's footer instead)
CREDITS = {
    "disneyland": 'Tokyo Disneyland photo: <a href="https://commons.wikimedia.org/wiki/File:Tokyo_Disneyland_Cinderella_Castle_(53441923868).jpg" rel="noopener">Dick Thomas Johnson</a>, <a href="https://creativecommons.org/licenses/by/2.0" rel="noopener">CC BY 2.0</a>, via Wikimedia Commons, cropped.',
    "shinkansen": 'Shinkansen photo: <a href="https://commons.wikimedia.org/wiki/File:Shinkansen_700_series_2016-10-22.jpg" rel="noopener">PeterW1950</a>, CC0, via Wikimedia Commons.',
    "sumo-practice": 'Sumo photo: <a href="https://commons.wikimedia.org/wiki/File:Sumoworkout.JPG" rel="noopener">PH1 (AW) M. Clayton Farrington</a>, public domain, via Wikimedia Commons, cropped.',
    "usj": 'USJ photo: <a href="https://commons.wikimedia.org/wiki/File:USJ_2018.09-24.jpg" rel="noopener">Rebirth10</a>, CC0, via Wikimedia Commons.',
}
FOOT = re.compile(r'(<p class="ps-kd-f">[^<]*</p>)(?:\n<p class="ps-kd-cr">.*?</p>)?')

CSS = ('<style id="ps-kd-img-css">.ps-kd-ph.ps-kd-img{position:relative;padding:0;overflow:hidden;background:#eee}'
       '.ps-kd-ph.ps-kd-img img{width:100%;height:100%;object-fit:cover;display:block}'
       '.ps-kd-ph.ps-kd-img small{position:absolute;right:6px;bottom:5px;font-size:10px;line-height:1;color:#fff;'
       'background:rgba(15,15,35,.55);padding:3px 6px;border-radius:999px}'
       '.ps-kd-cr{font-size:11px;color:#999;margin:4px 0 0;text-align:center}.ps-kd-cr a{color:#888}</style>\n')
TILE = re.compile(r'(<a class="ps-kd-t" data-aid="japan-(?:att|rail|car)-(%s)"[^>]*>)<span class="ps-kd-ph[^"]*" aria-hidden="true">[^<]*</span>' % "|".join(PHOTOS))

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
