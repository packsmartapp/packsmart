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

A row goes right before the heading of the section that follows. Placement ids "arigato-<page>". Idempotent (a row
already there is left as it is) and asserting (aborts without writing if a heading is missing or not unique).
Run after the page generators and w93, before w97 and w72:  python3 tools/w105_arigato_food_tours.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arigato_row import row  # noqa: E402

ROOT = os.getcwd()
BLOG = os.path.join(ROOT, "public", "blog")

PAGES = [
    ("shinjuku-station-guide", "Car rental for trips outside Tokyo", "Food and drink tours from Shinjuku",
     [("Omoide Yokocho, Kabukicho and Golden Gai food tour (evening)", "shinjuku-golden-gai-tour")]),
    ("ueno-station-guide", "Getting online: eSIM", "A food walk next door",
     [("Old Town Tokyo food tour in Yanaka (daytime)", "yanaka-food-tour")]),
    ("tokyo-station-guide", "Find it fast", "Food tours near Tokyo Station",
     [("Tsukiji breakfast tour", "tsukiji-breakfast-tour"), ("Hidden gem food tour in Shinbashi (evening)", "shinbashi-tour")]),
    ("kyoto-station-guide", "Leaving Kyoto by train or bus", "Kyoto food tours",
     [("Gion and kaiseki tour (evening)", "kyoto-gion-night-tour"), ("Pontocho food tour (evening)", "kyoto-pontocho-tour")]),
    ("kyoto-travel-guide", "Getting to and around Kyoto", "Eat and drink with a guide",
     [("Gion and kaiseki (evening)", "kyoto-gion-night-tour"), ("Pontocho food tour (evening)", "kyoto-pontocho-tour"),
      ("Sake brewery tour", "kyoto-sake-brewery"), ("Matcha green tea tour", "kyoto-matcha-tour")]),
    ("osaka-station-guide", "Leaving Osaka by train", "An evening in Umeda",
     [("Craft beer and bar hopping tour (evening)", "umeda-craft-beer-tour")]),
    ("osaka-travel-guide", "Getting to and around Osaka", "Eat Osaka with a guide",
     [("Shinsekai street food (evening)", "osaka-shinsekai-evening"), ("Dotonbori food tour (daytime)", "osaka-dontonbori-day-tour"),
      ("Absolute Osaka food tour", "osaka-night-tour")]),
]


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


out, changed = {}, []
for page, next_heading, title, tours in PAGES:
    path = os.path.join(BLOG, page + ".html")
    if not os.path.isfile(path):
        die("page missing: " + path)
    s = open(path, encoding="utf-8").read()
    pid = "arigato-" + page
    if ('data-ps-placement="%s"' % pid) in s:
        continue
    hs = list(re.finditer(r'<h2\b[^>]*>\s*%s\s*</h2>' % re.escape(next_heading), s))
    if len(hs) != 1:
        die("heading %r found %d times on %s" % (next_heading, len(hs), page))
    i = hs[0].start()
    s = s[:i] + row(pid, title, tours) + "\n\n" + s[i:]
    out[path] = s
    changed.append(page)

for p, s in out.items():
    open(p, "w", encoding="utf-8").write(s)
print("w105 done. %s" % ("added to: " + ", ".join(changed) if changed else "nothing to do (already applied)"))
