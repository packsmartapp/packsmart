#!/usr/bin/env python3
"""
w75: Packy, the pop-up travel helper, on the pages where its knowledge is solid (24 Nov 2026, D56).

One Packy, scoped by country: each page loads public/packy.js with its country and topic, e.g.
    <script src="/packy.js" data-country="japan" data-topic="sapporo" defer></script>
The topic picks Packy's example questions and the guide it points to (see packy.js and api/ask.js).

Stage 1 (this list): the Japan hub and the guides whose official-source knowledge is solid. Narita, Haneda and Kansai
follow once their research notes exist; Pocket Guides follow after real questions have been reviewed (they are
offline-first and Packy needs internet).

Run after w73 and before w72, and again after every edit to public/packy.js (the link's ?v= version comes from
the file, so browsers holding the 30-day cached copy fetch the new one):  python3 tools/w75_packy_rollout.py
Idempotent: removes any Packy line (the generators copy one from the Japan guide's footer), then adds the right one
to each listed page. Aborts without writing if a listed page or its </body> is missing.
"""
import os, sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
PAGES = {  # page: (country, topic, extra attributes)
    # no data-hide-when="#ask": hiding the button while the hub's Ask box was on screen looked like Packy vanishing (25 Nov)
    "japan.html": ("japan", "japan", ""),
    # 16 Dec 2026 (B304, w205): the Thailand hub and its two articles, Packy scoped to Thailand (api/_ask_thailand.js)
    "thailand.html": ("thailand", "thailand", ""),
    "thailand-budget.html": ("thailand", "thailand", ""),
    "thailand-visa.html": ("thailand", "thailand", ""),
    "thailand-arrival-card.html": ("thailand", "thailand", ""),
    "blog/thailand-travel-packing-guide.html": ("thailand", "thailand", ' data-starters="guide"'),
    "blog/thailand-7-day-itinerary-mid-range.html": ("thailand", "thailand", ' data-starters="itinerary"'),
    # 17 Dec 2026 (B341, w218): the South Korea hub and guide, Packy scoped to Korea (api/_ask_korea.js)
    "south-korea.html": ("korea", "korea", ""),
    "south-korea-budget.html": ("korea", "korea", ""),  # (B347) the trip cost calculator
    "south-korea-k-eta-arrival-card.html": ("korea", "korea", ""),  # (B391, w231) the K-ETA and arrival card page
    "blog/south-korea-travel-packing-guide.html": ("korea", "korea", ' data-starters="guide"'),
    "go.html": ("japan", "japan", ' data-hide-when=".btn.ask"'),   # 11 Dec 2026: the /go link menu for social profiles; its "Ask Packy" card opens the pop-up
    "blog/japan-travel-packing-guide.html": ("japan", "japan", ' data-starters="guide"'),
    "blog/sapporo-station-guide.html": ("japan", "sapporo", ""),
    "blog/new-chitose-airport-guide.html": ("japan", "new-chitose", ""),
    "blog/ueno-station-guide.html": ("japan", "ueno", ""),
    "blog/shinjuku-station-guide.html": ("japan", "shinjuku", ""),
    "blog/tokyo-station-guide.html": ("japan", "tokyo", ""),
    "blog/kyoto-station-guide.html": ("japan", "kyoto", ""),
    "blog/osaka-station-guide.html": ("japan", "osaka", ""),
    # 25 Nov: the rest of the Japan pages (the owner found Packy missing on some): the three airports, the two city
    # guides (their own city's topic) and the two general articles (the Japan-wide topic)
    "blog/narita-airport-guide.html": ("japan", "narita", ""),
    "blog/haneda-airport-guide.html": ("japan", "haneda", ""),
    "blog/kansai-airport-guide.html": ("japan", "kansai", ""),
    "blog/kyoto-travel-guide.html": ("japan", "kyoto", ' data-starters="kyoto-city"'),
    "blog/osaka-travel-guide.html": ("japan", "osaka", ' data-starters="osaka-city"'),
    "blog/japan-travel-packing-guide-from-india.html": ("japan", "japan", ' data-starters="india"'),
    # 29 Nov: the 7-day itinerary's opening questions are about planning the week
    "blog/japan-7-day-itinerary-budget.html": ("japan", "japan", ' data-starters="itinerary"'),
    # 29 Nov: the SafetyWing article, health starters and only SafetyWing among partner buttons (its bonus rules)
    "blog/japan-travel-medical-insurance.html": ("japan", "health", ' data-offers="safetywing"'),
    # 27 Nov: Fuku's Phrasebook (w81), for any Japan question next to the phrases (needs internet; the page works offline)
    "japan-phrasebook.html": ("japan", "japan", ""),
    # 30 Nov 2026: the Miyajima guide (w94), its own topic and opening questions
    "blog/hiroshima-to-miyajima.html": ("japan", "miyajima", ' data-starters="miyajima"'),
    # 30 Nov 2026: the Hiroshima Station guide (w95); its opening questions come from its topic
    "blog/hiroshima-station-guide.html": ("japan", "hiroshima", ""),
    # 30 Nov 2026: Osaka to Hiroshima (w96), the Hiroshima topic and its opening questions
    "blog/osaka-to-hiroshima.html": ("japan", "hiroshima", ' data-starters="hiroshima"'),
    # 30 Nov 2026: the Hakata Station guide (w98), its own topic and opening questions
    "blog/hakata-station-guide.html": ("japan", "fukuoka", ' data-starters="fukuoka"'),
    # 30 Nov 2026: Osaka to Fukuoka (w99), the Fukuoka topic and its opening questions
    "blog/osaka-to-fukuoka.html": ("japan", "fukuoka", ' data-starters="fukuoka"'),
    "blog/beppu-hells.html": ("japan", "fukuoka", ' data-starters="beppu"'),   # 30 Nov 2026 (w100)
    "blog/nagasaki-day-trip.html": ("japan", "fukuoka", ' data-starters="nagasaki"'),   # 30 Nov 2026 (w101)
    "blog/hiroshima-peace-park.html": ("japan", "hiroshima", ' data-starters="peacepark"'),   # 30 Nov 2026 (w102)
    "blog/fukuoka-yatai.html": ("japan", "fukuoka", ' data-starters="yatai"'),   # 30 Nov 2026 (w103)
    "blog/golden-gai-omoide-yokocho.html": ("japan", "shinjuku", ' data-starters="goldengai"'),   # 1 Dec 2026 (w107)
    "blog/cost-of-living-japan.html": ("japan", "japan", ' data-starters="living"'),   # 1 Dec 2026 (w108)
    "blog/kanazawa-station-guide.html": ("japan", "kanazawa", ""),   # 1 Dec 2026 (w109), its own topic and opening questions
    "blog/shirakawa-go.html": ("japan", "kanazawa", ' data-starters="shirakawago"'),   # 1 Dec 2026 (w110)
    "blog/takayama-station-guide.html": ("japan", "takayama", ""),   # 1 Dec 2026 (w111), its own topic and opening questions
    "blog/nagoya-station-guide.html": ("japan", "nagoya", ' data-starters="nagoya"'),   # 2 Dec 2026 (w123), its own topic and opening questions
    "blog/shibuya-station-guide.html": ("japan", "shibuya", ""),   # 4 Dec 2026 (w138), its own topic and opening questions
    "blog/hakuba.html": ("japan", "japan", ' data-starters="hakuba"'),   # 1 Dec 2026 (w112): no Pocket Guide of its own, so the Japan topic
    "blog/dazaifu.html": ("japan", "fukuoka", ' data-starters="dazaifu"'),   # 1 Dec 2026 (w113)
    "blog/kumamoto.html": ("japan", "fukuoka", ' data-starters="kumamoto"'),   # 2 Dec 2026 (w114)
    "blog/japan-etiquette.html": ("japan", "japan", ' data-starters="etiquette"'),   # 2 Dec 2026 (w115)
    "blog/mt-fuji-day-trip.html": ("japan", "japan", ' data-starters="fuji"'),
    "blog/tateyama-kurobe-alpine-route.html": ("japan", "japan", ' data-starters="alpine"'),   # 3 Dec 2026 (w131): no Pocket Guide of its own, so the Japan topic (as Hakuba)
    "blog/japan-itinerary-10-14-days.html": ("japan", "japan", ' data-starters="itinerary"'),   # 4 Dec 2026 (w141): as the 7-day itinerary (its starters ask about the JR Pass)
    "blog/hakone-day-trip.html": ("japan", "hakone", ' data-starters="hakone"'),
    "blog/ginzan-onsen-winter.html": ("japan", "japan", ' data-starters="ginzan"'),
    "blog/kusatsu-onsen.html": ("japan", "japan", ' data-starters="kusatsu"'),   # 5 Dec 2026 (w146)
    "blog/kinosaki-onsen.html": ("japan", "japan", ' data-starters="kinosaki"'),   # 5 Dec 2026 (w148)
    "blog/arima-onsen.html": ("japan", "japan", ' data-starters="arima"'),   # 5 Dec 2026 (w149)
    "blog/matsumoto-castle.html": ("japan", "japan", ' data-starters="matsumoto"'),   # 5 Dec 2026 (w150)
    "blog/kamakura-day-trip.html": ("japan", "japan", ' data-starters="kamakura"'),   # 5 Dec 2026 (w151)
    "blog/nikko-day-trip.html": ("japan", "japan", ' data-starters="nikko"'),   # 5 Dec 2026 (w152)
    "blog/kamikochi-spring.html": ("japan", "japan", ' data-starters="kamikochi"'),   # 5 Dec 2026 (w153)
    "blog/sapporo-snow-festival.html": ("japan", "sapporo", ' data-starters="snowfes"'),   # 5 Dec 2026 (w154)
    "blog/himeji-castle-day-trip.html": ("japan", "japan", ' data-starters="himeji"'),   # 5 Dec 2026 (w155)
    "blog/japan-cherry-blossoms-2027.html": ("japan", "japan", ' data-starters="sakura"'),   # 5 Dec 2026 (w156)
    "blog/fushimi-inari-arashiyama.html": ("japan", "kyoto", ' data-starters="inari"'),   # 5 Dec 2026 (w157): the Kyoto topic
    "blog/asakusa-senso-ji.html": ("japan", "tokyo", ' data-starters="asakusa"'),   # 5 Dec 2026 (w158): the Tokyo topic
    "blog/otaru-day-trip.html": ("japan", "sapporo", ' data-starters="otaru"'),   # 5 Dec 2026 (w159): the Sapporo topic
    "blog/hakodate-guide.html": ("japan", "sapporo", ' data-starters="hakodate"'),   # 5 Dec 2026 (w160): the Sapporo topic
    "blog/okinawa-guide.html": ("japan", "japan", ' data-starters="okinawa"'),   # 5 Dec 2026 (w161)
    "blog/visit-japan-web-guide.html": ("japan", "japan", ' data-starters="guide"'),   # 18 Dec 2026 (w230)
    "blog/japan-tax-refund-guide.html": ("japan", "japan", ' data-starters="guide"'),   # 19 Dec 2026 (w232)
    "blog/do-i-need-a-visa-for-japan.html": ("japan", "japan", ' data-starters="guide"'),   # 7 Dec 2026 (w164): the general Japan starters, the first is the visa question
    "blog/japan-onsen-guide.html": ("japan", "japan", ' data-starters="onsen"'),   # 5 Dec 2026 (w147)   # 5 Dec 2026 (w145): no Pocket Guide of its own, so the Japan topic
    "blog/jigokudani-snow-monkey-park.html": ("japan", "japan", ' data-starters="monkey"'),   # 5 Dec 2026 (w144): no Pocket Guide of its own, so the Japan topic (as Hakuba)   # 4 Dec 2026 (w140): its own topic (Hakone notes first); the Shinjuku Station Pocket Guide in the chat
    "blog/nara-day-trip.html": ("japan", "nara", ' data-starters="nara"'),   # 4 Dec 2026 (w139): its own topic (Nara notes first); the Kyoto Station Pocket Guide in the chat
    "blog/fukui-dinosaur-museum.html": ("japan", "kanazawa", ' data-starters="dinosaur"'),   # 2 Dec 2026 (w130): the Kanazawa topic (as Shirakawa-go)   # 2 Dec 2026 (w122): no Pocket Guide of its own, so the Japan topic (as Hakuba)
}

import glob, re
TAG_RX = re.compile(r'<script src="/packy\.js(?:\?v=[0-9a-f]+)?"[^>]*></script>\n?')
# The site caches .js files for 30 days as "immutable" (vercel.json), so the link carries a version made from
# packy.js itself: any change to Packy gets a new link and every browser fetches the new file at once.
import hashlib
VER = hashlib.md5(open(os.path.join(PUB, "packy.js"), "rb").read()).hexdigest()[:10]
# The page generators copy their footer from the Japan guide, so a Packy line can arrive on pages that are not on
# the list. Remove it everywhere first, then add the right one to each listed page.
plans, added = {}, 0
for path in sorted(glob.glob(os.path.join(PUB, "**", "*.html"), recursive=True)):
    rel = os.path.relpath(path, PUB).replace(os.sep, "/")
    s = open(path, encoding="utf-8").read()
    new = TAG_RX.sub("", s)
    if rel in PAGES:
        country, topic, extra = PAGES[rel]
        if new.count("</body>") != 1:
            sys.exit("w75 aborted, nothing written: </body> not found exactly once in " + rel)
        new = new.replace("</body>", '<script src="/packy.js?v=%s" data-country="%s" data-topic="%s"%s defer></script>\n</body>' % (VER, country, topic, extra), 1)
        added += 1
    if new != s:
        plans[path] = new
missing = [r for r in PAGES if not os.path.isfile(os.path.join(PUB, r))]
if missing:
    sys.exit("w75 aborted, nothing written: missing " + ", ".join(missing))

for path, s in plans.items():
    open(path, "w", encoding="utf-8").write(s)
print("w75 done. Packy on %d page(s); %d file(s) changed." % (added, len(plans)))
