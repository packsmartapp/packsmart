"""w223: links into our where-to-stay pages (17 Dec 2026, B360, owner: "for both Tokyo and Hakuba, there is no where
these 2 pages can be accessed from").

One green callout line on nine Japan articles, each before a fixed heading (marker class ps-stays-link):
- the Shinjuku, Shibuya, Tokyo Station and Ueno Station guides and the Asakusa article link to their own area of
  /where-to-stay-in-tokyo (#shinjuku, #shibuya, #tokyostation, #ueno, #asakusa);
- the Japan travel guide (after its accommodation section), its from-India version, the 7-day itinerary (after
  "Where to Stay on a Budget") and the 10/14-day itinerary (end of "Plan the trip") link to the page itself.
The Hakuba article's line comes from w222 --place hakuba, the hub's two tiles from w73 (MORE), /hotels' lines from
w191, Packy's buttons from api/_offers.js. It checks all of those are there.

Idempotent. Re-run after the generator of any page above (w36/w38/w42/w58/w68/w138/w141/w158 and the Japan guide's),
then w69 (read times).
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")


def die(msg):
    print("ABORT w223: " + msg)
    sys.exit(1)


TK = json.load(open(os.path.join(ROOT, "tools", "tokyo_stays.json"), encoding="utf-8"))
LIVE = [a for a in TK["areas"] if a.get("live")]
AREA = {a["key"]: a["name"] for a in LIVE}
N = len(LIVE)
WORDS = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}

STYLE = ('background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
         'font-size:0.92rem;margin:20px 0;')
A = 'style="color:#00C9A7;text-decoration:underline;"'


def area_line(slug, key, near):
    if key not in AREA:
        die("no live Tokyo stays area " + key)
    return ('Staying near %s? Our <a href="/where-to-stay-in-tokyo?src=art_%s#%s" %s>where to stay in Tokyo</a> page '
            'lists hotels in %s, budget to luxury, with each one&rsquo;s walk, check-in and luggage help from its own website.'
            % (near, slug, key, A, AREA[key]))


def city_line(slug):
    return ('Choosing where to stay in Tokyo? Our <a href="/where-to-stay-in-tokyo?src=art_%s" %s>where to stay in Tokyo</a> '
            'page covers %s areas, from Shinjuku to Asakusa, with hotels budget to luxury and the facts from each hotel&rsquo;s '
            'own website.' % (slug, A, WORDS.get(N, str(N))))


PAGES = [   # article, heading the line goes before, line
    ("shinjuku-station-guide", '<h2 id="daytrips">', area_line("shinjuku", "shinjuku", "Shinjuku Station")),
    ("shibuya-station-guide", '<h2 id="getting-around">', area_line("shibuya", "shibuya", "Shibuya Station")),
    ("tokyo-station-guide", '<h2 id="leaving">', area_line("tokyostation", "tokyostation", "Tokyo Station")),
    ("ueno-station-guide", '<h2 id="leaving">', area_line("ueno", "ueno", "Ueno Station")),
    ("asakusa-senso-ji", '<h2 id="plan">', area_line("asakusa", "asakusa", "Senso-ji")),
    ("japan-travel-packing-guide", '<h2 id="useful-apps">', city_line("japan")),
    ("japan-travel-packing-guide-from-india", '<h2 id="apps">', city_line("japan_india")),
    ("japan-7-day-itinerary-budget", '<h2 id="saving-tips">', city_line("itin7")),
    ("japan-itinerary-10-14-days", '<h2 id="sources">', city_line("itin14")),
]

added = 0
for slug, anchor, line in PAGES:
    p = os.path.join(PUB, "blog", slug + ".html")
    s = open(p, encoding="utf-8").read()
    if 'class="ps-stays-link"' in s:
        continue
    if s.count(anchor) != 1:
        die("%s: %s not found once" % (slug, anchor))
    s = s.replace(anchor, '<p class="ps-stays-link" style="%s">%s</p>\n\n%s' % (STYLE, line, anchor))
    open(p, "w", encoding="utf-8").write(s)
    added += 1

# the other ways in, made by their own scripts
CHECKS = [
    ("japan.html", 'href="/where-to-stay-in-tokyo?src=hub_plan"', "w73 (MORE)"),
    ("japan.html", 'href="/where-to-stay-in-hakuba?src=hub_plan"', "w73 (MORE)"),
    ("blog/hakuba.html", 'class="ps-hkstays-link"', "w222 --place hakuba"),
    ("hotels.html", 'href="/where-to-stay-in-tokyo?src=hotels"', "w191"),
    ("hotels.html", 'href="/where-to-stay-in-hakuba?src=hotels"', "w191"),
]
for f, needle, who in CHECKS:
    if needle not in open(os.path.join(PUB, f), encoding="utf-8").read():
        die("%s has no %s: re-run %s" % (f, needle, who))
print("w223 done: %d line(s) added, %d pages carry one" % (added, len(PAGES)))
