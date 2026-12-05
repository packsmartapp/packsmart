#!/usr/bin/env python3
"""
w125: the car rental box on 11 newer Japan pages that had none (owner, 2 Dec 2026, after an audit: only Mt Fuji and
Nagoya had one). The box is the Shinjuku Station guide's DiscoverCars block (as w122 copies it), with its own placement
id, a heading and two lines in our words for the page, and the pick-up chips replaced by one fixed pick-up city: the
nearest city the car rental widget serves. Cities were checked on 2 Dec 2026 against widget.discovercars.com/locations/
japan/<city>: hiroshima, fukuoka, kanazawa, nagoya, nagano, kumamoto, oita and nagasaki are served; takayama, hakuba,
beppu and hakata are not (they return the widget's not-found page), so those pages use Nagoya, Nagano, Oita and Fukuoka.
Toyama (w131, 3 Dec 2026) was checked the same way on 3 Dec 2026 and is served.
Naha (w161, 5 Dec 2026) was checked the same way on 5 Dec 2026 and is served ("okinawa" lists no locations).
No place slug: the widget then searches the whole city. The reader can change the city in the widget.

Goes before the FAQ heading (<h2 id="faq">), with a short h2 and line. One car box per page (CLAUDE.md). Idempotent
(placement discovercars-<page>; an older box with the same id is replaced) and asserting (aborts without writing if the
Shinjuku block or an anchor is not found exactly once). Run after w124, before w97 and w72:
    python3 tools/w125_car_rental_boxes.py
"""
import os
import re
import sys

ROOT = os.getcwd()
BLOG = os.path.join(ROOT, "public", "blog")
SRC = os.path.join(BLOG, "shinjuku-station-guide.html")
SRC_PID = "discovercars-shinjuku-station"

# page, widget city, the city in our words, h2, first line (why a car), second line (where to pick up)
PAGES = [
    ("hiroshima-station-guide", "hiroshima", "Hiroshima", "Car rental for trips beyond the tram lines",
     "The Seto Inland Sea coast and the hills around Hiroshima are easiest with your own car.",
     "Skip the car in the city centre, where the trams are quicker; collect it as you leave town."),
    ("hakata-station-guide", "fukuoka", "Fukuoka", "Car rental for trips around Kyushu",
     "Kyushu&rsquo;s onsen towns and coast are easier to string together with your own car.",
     "Skip the car in Fukuoka itself, where the subway is quicker; collect it as you leave town."),
    ("kanazawa-station-guide", "kanazawa", "Kanazawa", "Car rental for the Noto coast and the mountains",
     "The Noto Peninsula and the mountain villages are a long way from the train lines.",
     "In winter, mountain roads can be snowy: ask for winter tyres when you book."),
    ("takayama-station-guide", "nagoya", "Nagoya", "Car rental for the Hida mountains",
     "Mountain villages and onsen around Takayama are easier with your own car.",
     "Pick up in Nagoya, where the Hida line begins, or search another pick-up place. In winter, ask for winter tyres."),
    ("hakuba", "nagano", "Nagano", "Car rental for Hakuba and the Northern Alps",
     "Other ski areas and onsen in the valley are easier to reach with your own car.",
     "Pick up in Nagano, where the Shinkansen stops. Mountain roads are snowy in winter: ask for winter tyres or chains."),
    ("shirakawa-go", "kanazawa", "Kanazawa", "Car rental for Shirakawa-go and the mountains",
     "Shirakawa-go and the nearby villages are a long way from any station.",
     "Pick up in Kanazawa, or search another pick-up place. In winter, ask for winter tyres."),
    ("kumamoto", "kumamoto", "Kumamoto", "Car rental for Aso and the Kumamoto countryside",
     "The Aso volcano area and the countryside beyond the city are easier with your own car.",
     "Skip the car in the city centre, where the trams are quicker; collect it as you leave town."),
    ("beppu-hells", "oita", "Oita", "Car rental for Beppu and Oita",
     "The hells are spread across two areas of Beppu, and the onsen towns around it are easier by car.",
     "Pick up in Oita, the main city next to Beppu, or search another pick-up place."),
    ("nagasaki-day-trip", "nagasaki", "Nagasaki", "Car rental around Nagasaki",
     "The coast and the countryside around Nagasaki are easier with your own car.",
     "Skip the car in the city centre, where the trams are quicker; collect it as you leave town."),
    ("osaka-to-hiroshima", "hiroshima", "Hiroshima", "Car rental at the Hiroshima end",
     "The Shinkansen is the quick way between the two cities; a car is for the coast and hills once you are there.",
     "Pick up in Hiroshima as you head out of town."),
    # 2 Dec 2026 (w130): Fukui is served (the widget lists "Fukui Railway Station"); the snow line is the museum's own advice
    ("fukui-dinosaur-museum", "fukui", "Fukui", "Car rental for the Dinosaur Museum and the Fukui coast",
     "The museum, Eiheiji and the Tojinbo cliffs are each a train and a bus apart; with your own car you can link them in a day.",
     "Pick up in Fukui, where the Shinkansen stops. The museum says the area has snow in winter and drivers need studless winter tyres."),
    # 3 Dec 2026 (w131): Toyama is served (the widget lists "Toyama Airport (TOY)", "Toyama Railway Station North" and "Toyama
    # Ushijimacho"); the route bans private cars between Tateyama Station and Ogizawa and offers a vehicle transfer (toyama-sources.md)
    ("tateyama-kurobe-alpine-route", "toyama", "Toyama", "Car rental around Toyama",
     "Private cars are not allowed on the Alpine Route between Tateyama Station and Ogizawa, but a car is handy for the rest of Toyama.",
     "Pick up in Toyama, where the Shinkansen stops. Driving to one end of the route? It encourages drivers crossing it to use its vehicle transfer service."),
    # 4 Dec 2026 (w141): the 10 and 14 day itinerary's mountain route (Kanazawa, Shirakawa-go, Takayama); Kanazawa is served
    ("japan-itinerary-10-14-days", "kanazawa", "Kanazawa", "Car rental for the mountain route",
     "On the 14-day mountain route, Shirakawa-go and the villages around it are a long way from any station.",
     "Skip the car in Tokyo, Kyoto and Osaka, where trains are quicker. Pick up in Kanazawa, or search another pick-up place. In winter, ask for winter tyres."),
    # 5 Dec 2026 (w144): Nagano is served (as for Hakuba); the Shibu side road and car park close 1 Dec 2026 to 31 Mar 2027,
    # drivers use the Kanbayashi Onsen car park (jigokudani-sources.md)
    ("jigokudani-snow-monkey-park", "nagano", "Nagano", "Car rental for the Snow Monkey Park",
     "With your own car you can add Shibu Onsen and Zenko-ji to the same day; the park has a free car park in Kanbayashi Onsen.",
     "Pick up in Nagano, where the Shinkansen stops. This winter the Shibu Onsen road to the park is closed: park in Kanbayashi Onsen. Mountain roads are snowy in winter: ask for winter tyres or chains."),
    # 5 Dec 2026 (w161): Naha is served (the widget lists Naha Airport (OKA), Naha Downtown, Tomari Port and others; "okinawa"
    # itself has no locations); the bus lanes are the prefectural police's (okinawa-sources.md)
    ("okinawa-guide", "naha", "Naha", "Car rental for the north and the south",
     "Churaumi, the north of the island and the sights in the south are spread out; with your own car you are not tied to bus times.",
     "Pick up in Naha, at the airport or in town. In Naha, keep out of the bus lanes on weekdays from 7:30 to 9:00 and 17:30 to 19:00."),
    ("osaka-to-fukuoka", "fukuoka", "Fukuoka", "Car rental at the Fukuoka end",
     "The Shinkansen is the quick way to Kyushu; a car is for the onsen towns and coast once you are there.",
     "Pick up in Fukuoka as you head out of town."),
]


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


def source_block():
    s = open(SRC, encoding="utf-8").read()
    start = s.index('<div id="rent-a-car" data-ps-placement="%s"' % SRC_PID)
    depth, i = 0, start
    for m in re.finditer(r"<div\b|</div>", s[start:]):
        depth += 1 if m.group(0) != "</div>" else -1
        if depth == 0:
            return s[start:start + m.end()]
    die("Shinjuku car box not balanced")


BLOCK = source_block()
if BLOCK.count(SRC_PID) < 3:
    die("Shinjuku car box: placement id not found where expected")


def make(page, city, city_words, h2, p1, p2):
    b = BLOCK.replace(SRC_PID, "discovercars-" + page)
    b, n = re.subn(r'<h3 style="margin: 0 0 16px 0; color: #0f0f23; font-size: 1.3rem;">[^<]*</h3>',
                   '<h3 style="margin: 0 0 16px 0; color: #0f0f23; font-size: 1.3rem;">Rent a Car in %s: Go Where Trains and Buses Don\'t</h3>' % city_words, b, count=1)
    if n != 1:
        die("car box heading not found")
    paras = list(re.finditer(r'(<p style="margin: 0 0 10px 0; color: #(?:444|666); font-size: 0.95rem; line-height: 1.7;">)[^<]*(</p>)', b))
    if len(paras) < 2:
        die("car box lines not found")
    b = b[:paras[0].start()] + paras[0].group(1) + p1 + " You stop when you like, and the luggage rides with you." + paras[0].group(2) \
        + b[paras[0].end():paras[1].start()] + paras[1].group(1) + p2 + paras[1].group(2) + b[paras[1].end():]
    # one fixed pick-up city: drop the chips row and point the widget at the city (no place slug)
    b, n = re.subn(r'\s*<div class="ps-dc-chips".*?</div>', "", b, count=1, flags=re.S)
    if n != 1:
        die("car box chips not found")
    b, n = re.subn(r"country=japan&city=[a-z-]+&place=[a-z0-9-]+&", "country=japan&city=%s&" % city, b, count=1)
    if n != 1:
        die("car box widget city not found")
    b = re.sub(r"\s*<script>\(function\(\)\{var box=document\.querySelector\('\[data-ps-placement=\"discovercars-%s\"\]'\).*?</script>" % re.escape(page), "", b, count=1, flags=re.S)
    return ('<h2 id="car-rental">%s</h2>\n<p>For trips by road, compare self-drive rentals below (partner link).</p>\n' % h2) + b + "\n\n"


out, changed = {}, []
for page, city, city_words, h2, p1, p2 in PAGES:
    path = os.path.join(BLOG, page + ".html")
    if not os.path.isfile(path):
        die("page missing: " + path)
    s = open(path, encoding="utf-8").read()
    orig = s
    block = make(page, city, city_words, h2, p1, p2)
    if block not in s:
        # remove an older version (its h2, line and box)
        s = re.sub(r'<h2 id="car-rental">[^<]*</h2>\n<p>For trips by road[^<]*</p>\n<div id="rent-a-car" data-ps-placement="discovercars-%s".*?\n</div>\n\n' % re.escape(page), "", s, flags=re.S)
        if re.search(r'(?<!\[)data-ps-placement="discovercars-%s"' % re.escape(page), s):
            die("an older car box on %s could not be removed" % page)
        hs = list(re.finditer(r'<h2 id="faq">', s))
        if len(hs) != 1:
            die("FAQ heading found %d times on %s" % (len(hs), page))
        s = s[:hs[0].start()] + block + s[hs[0].start():]
    if len(re.findall(r'(?<!\[)data-ps-placement="discovercars-%s"' % re.escape(page), s)) != 1:   # not the box's own CSS selector
        die("car box not on %s exactly once" % page)
    if "closest('[data-ps-placement]')" not in s:
        die("GA4 placement script missing on " + page)
    if s != orig:
        out[path] = s
        changed.append(page)

for p, s in out.items():
    open(p, "w", encoding="utf-8").write(s)
print("w125 done. %s" % ("added to: " + ", ".join(changed) if changed else "nothing to do (already applied)"))
