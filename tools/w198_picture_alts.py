#!/usr/bin/env python3
"""w198: real alt text for our drawn pictures (B279, 13 Dec 2026).

Bing's Site Scan counts alt="" as "Alt attribute missing". Empty alt is right for an icon that sits beside its own
name (the Pocket Guide icons, Packy), so those stay empty. The drawn pictures do show something, so they get a short
description: the tour pictures (`/images/tours/<key>.svg`, from w187, w193 and the tour cards) and the drawn scenes
(`/images/scenes/<kind>.svg`, on the home page and in the plan view). Each description was written from the drawing
itself (contact sheets checked 13 Dec 2026), not from the place's name alone.

Only <img ... alt=""> tags in the HTML are changed, never inside <script> (images built by JS keep their own alt).
When to run: last in the chain, with w195 to w197 (after w180, w187, w189, w193 or any page generator). Idempotent.
Fails if a page has an empty-alt tour picture or scene that is not in the lists below (add a description for it).
"""
import glob
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")

TOURS = {
    "australia": "Drawing of the Sydney Opera House and city towers at dusk",
    "azerbaijan": "Drawing of Baku's Maiden Tower and the Flame Towers at dusk",
    "bali": "Drawing of a Balinese split gate among rice terraces and palms",
    "canada": "Drawing of snowy mountains above a turquoise lake with a canoe",
    "central": "Drawing of thatched gassho farmhouses in snow at night",
    "china": "Drawing of the Great Wall winding over hills at sunset",
    "costarica": "Drawing of a volcano above the rainforest with a toucan",
    "dubai": "Drawing of the Dubai skyline and the creek at dusk",
    "england": "Drawing of Big Ben, a red bus and a red phone box in London",
    "europe": "Drawing of a train crossing a stone viaduct at sunset",
    "france": "Drawing of the Eiffel Tower over Paris rooftops and a cafe",
    "fuji": "Drawing of Mount Fuji with snow, reflected in a lake",
    "germany": "Drawing of a Christmas market with half-timbered houses",
    "greece": "Drawing of a whitewashed island village with blue domes above the sea",
    "hiroshima": "Drawing of the Atomic Bomb Dome by the river at night",
    "hokkaido": "Drawing of a snowy canal with lamps at night",
    "italy": "Drawing of Florence's cathedral dome and the river at dusk",
    "japan": "Drawing of cherry trees and a red bridge by a river at night",
    "kansai": "Drawing of a tunnel of red torii gates with fox statues",
    "kanto": "Drawing of a great bronze Buddha among pine trees",
    "korea": "Drawing of a Korean palace gate with ginkgo trees",
    "kyushu": "Drawing of a lantern-lit food stall at night",
    "malaysia": "Drawing of the Petronas Towers over colourful shophouses",
    "maldives": "Drawing of overwater villas on a turquoise lagoon",
    "mexico": "Drawing of a stepped pyramid beside colourful houses and agaves",
    "nepal": "Drawing of a white stupa with prayer flags below snowy peaks",
    "nz": "Drawing of a waterfall and a steep peak above a fiord with a boat",
    "okinawa": "Drawing of a turquoise sea and a beach under a sunny sky",
    "portugal": "Drawing of a yellow tram on Lisbon's hillside with a red bridge",
    "selfie-london": "Drawing of two travellers taking a selfie at Tower Bridge",
    "selfie-pisa": "Drawing of two travellers taking a selfie at the Leaning Tower of Pisa",
    "selfie-wall": "Drawing of a traveller taking a selfie on the Great Wall",
    "singapore": "Drawing of Marina Bay Sands over shophouses and orchids",
    "spain": "Drawing of Seville's cathedral tower over white houses with orange trees",
    "srilanka": "Drawing of Sigiriya rock, tea fields and a train on a viaduct",
    "switzerland": "Drawing of a red train below an alpine peak with chalets",
    "thailand": "Drawing of a Thai temple and long-tail boat at sunset",
    "usa": "Drawing of the Statue of Liberty and the New York skyline at dusk",
    "vietnam": "Drawing of Hoi An lanterns and limestone islands at dusk",
}

SCENES = {
    "bali-terraces": "Drawing of a Balinese split gate among rice terraces and palms",
    "europe-rail": "Drawing of a train on a stone viaduct beside a station platform",
    "florence-dusk": "Drawing of Florence's cathedral dome and the river at dusk",
    "genkan": "Drawing of a Japanese entrance with shoes left below the step",
    "hoian-halong": "Drawing of Hoi An lanterns and limestone islands at dusk",
    "maldives-lagoon": "Drawing of overwater villas on a turquoise lagoon",
    "mexico-pyramid": "Drawing of a stepped pyramid beside colourful houses and agaves",
    "passport-arrival": "Drawing of an open passport, an airport and a plane at dusk",
    "route-stops": "Drawing of a bullet train passing Tokyo, Mount Fuji, Kyoto and a torii",
    "sakura-river": "Drawing of cherry trees and a red bridge by a river at night",
    "seville-sunset": "Drawing of Seville's cathedral tower over white houses with orange trees",
    "shibuya-scramble": "Drawing of the Shibuya scramble crossing at night",
    "shinkansen-night": "Drawing of a bullet train under a full moon",
    "thai-temple": "Drawing of a Thai temple and long-tail boat at sunset",
}

IMG = re.compile(r'<img\b[^>]*\balt=""[^>]*>')
SRC = re.compile(r'src="/images/(tours|scenes)/([a-z0-9-]+)\.svg')
SCRIPT = re.compile(r"(<script\b.*?</script>)", re.S)


def fix_html(part, rel, missing):
    def one(m):
        tag = m.group(0)
        s = SRC.search(tag)
        if not s:
            return tag
        table = TOURS if s.group(1) == "tours" else SCENES
        alt = table.get(s.group(2))
        if alt is None:
            missing.add("%s/%s (%s)" % (s.group(1), s.group(2), rel))
            return tag
        return tag.replace('alt=""', 'alt="%s"' % alt, 1)
    return IMG.sub(one, part)


changed = 0
missing = set()
for p in sorted(glob.glob(os.path.join(ROOT, "*.html")) + glob.glob(os.path.join(ROOT, "blog", "*.html"))):
    rel = os.path.relpath(p, ROOT)
    s = open(p, encoding="utf-8").read()
    parts = SCRIPT.split(s)
    new = "".join(x if i % 2 else fix_html(x, rel, missing) for i, x in enumerate(parts))
    if new != s:
        open(p, "w", encoding="utf-8").write(new)
        changed += 1
assert not missing, "no description for: " + ", ".join(sorted(missing))
print("w198: %d page(s) changed" % changed)
