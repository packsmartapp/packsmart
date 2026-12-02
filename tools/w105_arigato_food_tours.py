#!/usr/bin/env python3
"""
w105: food and drink tour links on seven Golden Route pages (owner, 30 Nov 2026: the Arigato tours, which tools/
arigato_row.py also places on the Hiroshima pages). One row per page, in our own words with "(partner link)" (D47),
each a tour page with the owner's tracking code, rel="nofollow noopener sponsored". The tours were matched to the area
each page covers, and every tour page was checked to load (the Nishiki Market tour's page was not found, so it is left
out). Partner-run tours (ramen tours, Underground Tokyo) are excluded from the programme's commission and are not used.

  page                     after the section                          tours
  shinjuku-station-guide   Day trips from Shinjuku                    Omoide Yokocho, Kabukicho and Golden Gai (evening)
  ueno-station-guide       Ueno Park and the cherry blossoms          Old Town Tokyo food tour, Yanaka (daytime)
  tokyo-station-guide      Eating in the station                      Tsukiji breakfast; Hidden gem food tour, Shinbashi (evening)
  kyoto-station-guide      Car rental for day trips by road           Gion and kaiseki (evening); Pontocho food tour (evening)
  kyoto-travel-guide       What to eat                                Gion and kaiseki; Pontocho; sake brewery; matcha green tea
  osaka-station-guide      Airport transfer and car rental            Umeda craft beer and bar hopping (evening)
  osaka-travel-guide       What to eat                                Shinsekai street food (evening); Dotonbori (daytime); Absolute Osaka food tour

Added 2 Dec 2026 (owner): photo boxes on the Narita guide (Yanaka and Asakusa, before "Narita or Haneda?") and the
Haneda guide (Tsukiji and Shinbashi, before "Haneda or Narita?"), and the Find-tab line in the Narita and Haneda Pocket Guides.

A row goes right before the heading of the section that follows. Placement ids "arigato-<page>". Idempotent (a row
already there is left as it is) and asserting (aborts without writing if a heading is missing or not unique).
Run after the page generators and w93, before w97 and w72:  python3 tools/w105_arigato_food_tours.py

Changed 1 Dec 2026 (owner: the partner's placements everywhere in Kyoto, Osaka and Hiroshima): on the Kyoto Station guide,
the Kyoto travel guide and the Osaka travel guide the row becomes a photo box (tools/arigato_row.py box(); also the Osaka Station guide: Umeda craft beer and Dotonbori; the Gion and
Pontocho cards, the Dotonbori and Shinsekai cards; a page's other tours stay as a short row under it, placement
arigato-<page>-more); an older row with the same placement is replaced. New: a row on the Kansai Airport guide, and a
"Food tours (partner link)" line at the end of the Find tab of the Kyoto, Osaka, Miyajima, Tokyo, Shinjuku and Ueno Pocket Guides, before the
trip planner card (id foodOffer; the Hiroshima Pocket Guide has its own from w95).
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arigato_row import row, box, url, KYOTO_CARDS, OSAKA_CARDS, UMEDA_CARDS, UENO_CARDS, SHINJUKU_CARDS, TOKYO_ST_CARDS  # noqa: E402

ROOT = os.getcwd()
BLOG = os.path.join(ROOT, "public", "blog")
PUB = os.path.join(ROOT, "public")

# page, the heading the block goes before, title, tours (text row), photo cards (box) or None
PAGES = [
    ("shinjuku-station-guide", "Car rental for trips outside Tokyo", "Food tours from Shinjuku", [], SHINJUKU_CARDS),
    ("ueno-station-guide", "Getting online: eSIM", "Food tours near Ueno",
     [("Ten Tastes of Tokyo: Ueno and Ameyoko", "ten-tastes-ueno"), ("Asakusa family food tour (daytime)", "tokyo-asakusa-tour")], UENO_CARDS),   # 2 Dec 2026
    ("tokyo-station-guide", "Find it fast", "Food tours near Tokyo Station",
     [("Mt Fuji day trip: Fujinomiya food tour by bullet train (meets near Tokyo Station)", "mt-fuji-food-tour")], TOKYO_ST_CARDS),   # 2 Dec 2026: partner confirmed it earns commission
    ("kyoto-station-guide", "Leaving Kyoto by train or bus", "Kyoto food tours", [], KYOTO_CARDS),
    ("kyoto-travel-guide", "Getting to and around Kyoto", "Eat and drink with a guide in Kyoto",
     [("Sake brewery tour (daytime)", "kyoto-sake-brewery"), ("Matcha green tea tour (daytime)", "kyoto-matcha-tour")], KYOTO_CARDS),
    ("osaka-station-guide", "Leaving Osaka by train", "Food and drink tours from Umeda", [], UMEDA_CARDS),
    ("osaka-travel-guide", "Getting to and around Osaka", "Eat Osaka with a guide",
     [("Absolute Osaka food tour (evening)", "osaka-night-tour")], OSAKA_CARDS),
    # the two Tokyo airports (owner, 2 Dec 2026: "the Tokyo food tours with Arigato"): the tours near where each
    # airport's trains arrive (Narita: Ueno and Asakusa; Haneda: Hamamatsucho, next to Shinbashi), before the airport comparison
    ("narita-airport-guide", "Narita or Haneda?", "Food tours near Ueno and Asakusa", [], UENO_CARDS),
    ("haneda-airport-guide", "Haneda or Narita?", "Food tours near Shinbashi and Tsukiji", [], TOKYO_ST_CARDS),
    ("kansai-airport-guide", "Sending your suitcase to your hotel", "Food tours in Osaka and Kyoto",
     [("Dotonbori food tour (daytime)", "osaka-dontonbori-day-tour"), ("Shinsekai street food (evening)", "osaka-shinsekai-evening"),
      ("Gion and kaiseki, Kyoto (evening)", "kyoto-gion-night-tour")], None),
]

# Pocket Guides: a line before the trip planner card at the end of the Find tab
POCKETS = [
    ("kyoto-pocket", [("Gion and kaiseki", "kyoto-gion-night-tour"), ("Pontocho", "kyoto-pontocho-tour")]),
    ("osaka-pocket", [("Dotonbori", "osaka-dontonbori-day-tour"), ("Shinsekai", "osaka-shinsekai-evening")]),
    ("miyajima-pocket", [("Hiroshima evening food tour", "best-of-hiroshima-tour"), ("Saijo sake tour", "hiroshima-sake-town-day")]),
    ("tokyo-pocket", [("Tsukiji breakfast", "tsukiji-breakfast-tour"), ("Shinbashi evening", "shinbashi-tour")]),
    ("shinjuku-pocket", [("Golden Gai evening", "shinjuku-golden-gai-tour"), ("Shibuya evening", "shibuya-street-food")]),
    ("ueno-pocket", [("Yanaka daytime", "yanaka-food-tour"), ("Asakusa twilight", "asakusa-twilight")]),
    ("narita-pocket", [("Yanaka daytime", "yanaka-food-tour"), ("Asakusa twilight", "asakusa-twilight")]),
    ("haneda-pocket", [("Tsukiji breakfast", "tsukiji-breakfast-tour"), ("Shinbashi evening", "shinbashi-tour")]),
]


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


out, changed = {}, []
for page, next_heading, title, tours, cards in PAGES:
    path = os.path.join(BLOG, page + ".html")
    if not os.path.isfile(path):
        die("page missing: " + path)
    s = open(path, encoding="utf-8").read()
    pid = "arigato-" + page
    if cards:
        block = box(pid, title, cards) + ("\n" + row(pid + "-more", "More tours", tours) if tours else "")
    else:
        block = row(pid, title, tours)
    if block in s:
        continue
    # an older version of this block (a text row, or a box with an older credit or no Sub ID) is replaced
    s = re.sub(r'<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s(?:-more)?"[^>]*>.*?</p>\n*' % re.escape(pid), "", s, flags=re.S)
    s = re.sub(r'<div class="ar-box" data-ps-placement="%s">.*?<p class="ar-cr">[^<]*</p>\n</div>\n*' % re.escape(pid), "", s, flags=re.S)
    hs = list(re.finditer(r'<h2\b[^>]*>\s*%s\s*</h2>' % re.escape(next_heading), s))
    if len(hs) != 1:
        die("heading %r found %d times on %s" % (next_heading, len(hs), page))
    i = hs[0].start()
    s = s[:i] + block + "\n\n" + s[i:]
    out[path] = s
    changed.append(page)

for key, tours in POCKETS:
    path = os.path.join(PUB, key + ".html")
    if not os.path.isfile(path):
        die("pocket guide missing: " + path)
    s = open(path, encoding="utf-8").read()
    links = " &middot; ".join('<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="font-weight:800;color:#0a8f78;">%s</a>'
                              % (html.escape(url(slug, "pk-" + key.replace("-pocket", ""))), lab) for lab, slug in tours)
    line = ('<p class="offer" id="foodOffer" style="margin:12px 0 0;font-size:.9rem;color:#3d4659;text-align:center">'
            'Food tours (partner link): %s</p>\n' % links)
    if line in s:
        continue
    s = re.sub(r'<p class="offer" id="foodOffer"[^>]*>.*?</p>\n', "", s, flags=re.S)   # an older line (no Sub ID)
    if s.count("<!-- ps-pg-plan -->") != 1:
        die("planner card anchor not found once in " + key)
    s = s.replace("<!-- ps-pg-plan -->", line + "<!-- ps-pg-plan -->", 1)
    out[path] = s
    changed.append(key)

for p, s in out.items():
    open(p, "w", encoding="utf-8").write(s)
print("w105 done. %s" % ("added to: " + ", ".join(changed) if changed else "nothing to do (already applied)"))
