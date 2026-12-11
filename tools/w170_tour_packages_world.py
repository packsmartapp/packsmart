#!/usr/bin/env python3
"""
w170: one guided multi-day tour line on the country guides and itineraries outside Japan (owner, 9 Dec 2026, D80, B138).

The same tours card as w168 (Japan), from tools/tours_card.py (a card since 9 Dec 2026, B139: the one-line version got
lost in the copy): drawn bus icon, the route (itineraries) or country as a kicker, "Rather not book every train and hotel
yourself?", a red "Compare <Country> tours" button and "(partner link)". Some readers would rather book one package than plan piece by
piece; the tour partner pays on bookings with a 90-day cookie. One line per page, no photos (the partner's widget photos
show faces), no partner name in our words (D47), each page with its own utm_campaign so the partner's report shows which
pages earn. Read the campaigns after three to four weeks and drop the lines on pages that earn nothing.

Where the line goes (the place a reader decides how to travel):
  itineraries          before the h2 that follows "The Route: ..." (right after the route)
  country guides       before the first budget h2
  female solo guide    before the h2 that follows "Best Destinations ..." (solo travel groups page)

Destinations were checked on 9 Dec 2026: each URL returned 200 and the page title named that country's tours. The UK guide
links the partner's England page (no UK or Great Britain page), the Bali pages its Bali page (/v/islands-bali), the solo
guide its solo travel groups page (/s/solo). Not on Dubai, Maldives, Singapore, Malaysia (short or resort stays) or the
minimalist packing guide. Since 11 Dec 2026 also the Costa Rica and Europe packing lists, the Baku guide (Azerbaijan),
and three Japan city pages: the Osaka travel guide (Osaka), the Kyoto travel guide (Japan, kicker Kyoto) and the Hakodate
guide (Hokkaido), after their day trips or before "Plan the trip". Okinawa (owner, 11 Dec 2026, "anyway"): the Japan page, kicker Okinawa, its own sentence: the tours visit places like Tokyo
and Kyoto, check whether one includes Okinawa (the partner has no Okinawa page).

Idempotent (marker ps-tours-line; a line found away from its anchor is moved there); asserting: aborts without writing if
an anchor is missing or not unique.
Run after w168 and before w121, w97 and w72:  python3 tools/w170_tour_packages_world.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tours_card  # noqa: E402

ROOT = os.getcwd()
BLOG = os.path.join(ROOT, "public", "blog")
TR = "https://www.tourradar.com/%s?utm_source=partner-traveller-1471305&amp;utm_medium=ambassador&amp;utm_campaign=%s"

# slug, tag, partner path, country (as the card names it), anchor kind (route | budget | after:<h2 text start>)
PAGES = [
    ("italy-7-day-itinerary-mid-range", "italy7", "d/italy", "Italy", "route"),
    ("spain-10-day-itinerary-mid-range", "spain10", "d/spain", "Spain", "route"),
    ("vietnam-10-day-itinerary-mid-range", "vietnam10", "d/vietnam", "Vietnam", "route"),
    ("thailand-7-day-itinerary-mid-range", "thailand7", "d/thailand", "Thailand", "route"),
    ("mexico-7-day-itinerary-mid-range", "mexico7", "d/mexico", "Mexico", "route"),
    ("bali-10-day-itinerary-mid-range", "bali10", "v/islands-bali", "Bali", "route"),
    ("italy-travel-packing-guide", "italy", "d/italy", "Italy", "budget"),
    ("spain-travel-packing-guide", "spain", "d/spain", "Spain", "budget"),
    ("greece-travel-packing-guide", "greece", "d/greece", "Greece", "budget"),
    ("portugal-travel-packing-guide", "portugal", "d/portugal", "Portugal", "budget"),
    ("france-travel-packing-guide", "france", "d/france", "France", "budget"),
    ("switzerland-travel-packing-guide", "switzerland", "d/switzerland", "Switzerland", "budget"),
    ("germany-travel-packing-guide", "germany", "d/germany", "Germany", "budget"),
    ("uk-travel-packing-guide", "uk", "d/england", "England", "budget"),
    ("mexico-travel-packing-guide", "mexico", "d/mexico", "Mexico", "budget"),
    ("usa-travel-packing-guide", "usa", "d/usa", "USA", "budget"),
    ("canada-travel-packing-guide", "canada", "d/canada", "Canada", "budget"),
    ("australia-travel-packing-guide", "australia", "d/australia", "Australia", "budget"),
    ("new-zealand-travel-packing-guide", "nz", "d/new-zealand", "New Zealand", "budget"),
    ("china-travel-packing-guide", "china", "d/china", "China", "budget"),
    ("south-korea-travel-packing-guide", "korea", "d/south-korea", "South Korea", "budget"),
    ("nepal-travel-packing-guide", "nepal-india", "d/nepal", "Nepal", "budget"),
    ("sri-lanka-travel-packing-guide", "srilanka-india", "d/sri-lanka", "Sri Lanka", "budget"),
    ("thailand-travel-packing-guide", "thailand-india", "d/thailand", "Thailand", "budget"),
    ("vietnam-travel-packing-guide", "vietnam-india", "d/vietnam", "Vietnam", "budget"),
    ("bali-travel-packing-guide", "bali-india", "v/islands-bali", "Bali", "budget"),
    ("female-solo-travel-guide", "solo", "s/solo", "solo", "after:Best Destinations"),
    # 11 Dec 2026, owner ("this kind of packages will do well"): seven more pages, each destination page checked that day
    # (Costa Rica 55 tours, Azerbaijan 19, Europe, Osaka 86, Hokkaido 17; the partner has no Kyoto page, so Kyoto links its
    # Japan page, whose tours visit Kyoto; no Okinawa page either, and its Japan tours do not go there, so Okinawa got no card at first; added on the owner's word below)
    ("costa-rica-packing-list", "costarica", "d/costa-rica", "Costa Rica", "budget"),
    ("baku-travel-packing-guide", "baku", "d/azerbaijan", "Azerbaijan", "budget"),
    ("europe-travel-packing-list", "europe", "d/europe", "Europe", "after:City-Specific Packing Tips"),
    ("osaka-travel-guide", "osaka", "d/osaka", "Osaka", "after:Day trips from Osaka"),
    ("kyoto-travel-guide", "kyoto", "srp/d-japan", "Japan", "after:Day trips from Kyoto", "Kyoto"),
    ("hakodate-guide", "hakodate", "v/islands-hokkaido", "Hokkaido", "after:Help on the spot"),
    # owner, 11 Dec 2026: "add the tours card to Okinawa anyway". The partner has no Okinawa page and its Japan tours
    # visit places like Tokyo and Kyoto, so the card links its Japan page and says so in its own sentence
    ("okinawa-guide", "okinawa", "srp/d-japan", "Japan", "after:Help on the spot", "Okinawa"),
    # 11 Dec 2026, owner: "add the tours card to more Japan pages". 24 day-trip, route and planning articles (not the
    # station and airport guides: readers there need exits and trains), each with the partner's closest page, checked
    # that day (title and its "visiting places like ..." line): Mount Fuji (41 tours; Tokyo and Hakone), Kansai (56;
    # Kyoto and Osaka), Kyushu (15; Fukuoka and Kumamoto), Takayama (6; Takayama and Tokyo), Matsumoto (19; Tokyo and
    # Matsumoto), Nagano (6; Tokyo and Nagano), Sapporo (15; Sapporo and Noboribetsu), Hokkaido (17; Sapporo and
    # Asahikawa), Central Japan (97; Tokyo and Kyoto), Kanto (34; Tokyo and Hakone), Japan (Tokyo and Kyoto). Where the
    # page's own place is not in the partner's line, the card says to check whether a tour includes it (CHECK below).
    # The card sits before "Plan the trip" (or "Plan the day" / "Plan the rest of the trip"), else before "Sources".
    ("mt-fuji-day-trip", "fuji", "v/mountain-mount-fuji", "Mt Fuji", "before:Plan the"),
    ("hakone-day-trip", "hakone", "v/mountain-mount-fuji", "Mt Fuji", "before:Plan the", "Hakone"),
    ("nara-day-trip", "nara", "v/region-kansai", "Kansai", "before:Plan the", "Nara"),
    ("fushimi-inari-arashiyama", "inari", "v/region-kansai", "Kansai", "before:Plan the", "Kyoto"),
    ("himeji-castle-day-trip", "himeji", "v/region-kansai", "Kansai", "before:Plan the", "Himeji"),
    ("hiroshima-to-miyajima", "miyajima", "srp/d-japan", "Japan", "before:Sources", "Hiroshima and Miyajima"),
    ("hiroshima-peace-park", "peacepark", "srp/d-japan", "Japan", "before:Sources", "Hiroshima"),
    ("osaka-to-hiroshima", "osakahiroshima", "srp/d-japan", "Japan", "before:Sources", "Osaka &rarr; Hiroshima"),
    ("kumamoto", "kumamoto", "v/islands-kyushu", "Kyushu", "before:Plan the", "Kumamoto"),
    ("nagasaki-day-trip", "nagasaki", "v/islands-kyushu", "Kyushu", "before:Sources", "Nagasaki"),
    ("beppu-hells", "beppu", "v/islands-kyushu", "Kyushu", "before:Sources", "Beppu"),
    ("osaka-to-fukuoka", "osakafukuoka", "v/islands-kyushu", "Kyushu", "before:Sources", "Osaka &rarr; Fukuoka"),
    ("shirakawa-go", "shirakawago", "d/takayama", "Takayama", "before:Plan the", "Shirakawa-go"),
    ("matsumoto-castle", "matsumoto", "d/matsumoto", "Matsumoto", "before:Plan the"),
    ("kamikochi-spring", "kamikochi", "d/matsumoto", "Matsumoto", "before:Plan the", "Kamikochi"),
    ("tateyama-kurobe-alpine-route", "alpine", "v/region-central-japan", "Central Japan", "before:Plan the", "Alpine Route"),
    ("jigokudani-snow-monkey-park", "monkeys", "d/nagano", "Nagano", "before:Plan the", "Snow monkeys"),
    ("otaru-day-trip", "otaru", "v/islands-hokkaido", "Hokkaido", "before:Plan the", "Otaru"),
    ("sapporo-snow-festival", "snowfes", "d/sapporo", "Sapporo", "before:Plan the", "Snow Festival"),
    ("kamakura-day-trip", "kamakura", "v/region-kanto", "Tokyo and Kanto", "before:Plan the", "Kamakura"),
    ("nikko-day-trip", "nikko", "v/region-kanto", "Tokyo and Kanto", "before:Plan the", "Nikko"),
    ("asakusa-senso-ji", "asakusa", "srp/d-japan", "Japan", "before:Plan the", "Tokyo"),
    ("japan-etiquette", "etiquette", "srp/d-japan", "Japan", "before:Plan the"),
    ("japan-onsen-guide", "onsen", "srp/d-japan", "Japan", "before:Plan the", "Onsen"),
]
# the partner's own "visiting places like ..." line for its page, and the place a reader should check for
LIKE = {"v/mountain-mount-fuji": "Tokyo and Hakone", "v/region-kansai": "Kyoto and Osaka", "srp/d-japan": "Tokyo and Kyoto",
        "v/islands-kyushu": "Fukuoka and Kumamoto", "d/takayama": "Takayama and Tokyo", "d/matsumoto": "Tokyo and Matsumoto",
        "d/nagano": "Tokyo and Nagano", "d/sapporo": "Sapporo and Noboribetsu", "v/islands-hokkaido": "Sapporo and Asahikawa",
        "v/region-central-japan": "Tokyo and Kyoto", "v/region-kanto": "Tokyo and Hakone"}
CHECK = {"nara": "Nara", "himeji": "Himeji", "miyajima": "Hiroshima and Miyajima", "peacepark": "Hiroshima",
         "osakahiroshima": "Hiroshima", "nagasaki": "Nagasaki", "beppu": "Beppu", "shirakawago": "Shirakawa-go",
         "kamikochi": "Kamikochi", "alpine": "the Alpine Route", "monkeys": "the Snow Monkey Park", "otaru": "Otaru",
         "kamakura": "Kamakura", "nikko": "Nikko", "onsen": "a night at an onsen town"}
NAMED = {"hakone", "inari", "kumamoto", "osakafukuoka", "asakusa", "matsumoto"}   # the partner's line names the place
# a card's own sentence where the default would promise more than the partner's page shows
SENTENCE = {
    "snowfes": "Compare guided multi-day Sapporo tours: a set route you book once. They visit places like Sapporo and "
               "Noboribetsu, so check that a tour's dates fall in the festival week.",
    # in the partner's own words: its Japan page lists tours "visiting places like Tokyo and Kyoto" (checked 11 Dec 2026)
    "okinawa": "Compare guided multi-day Japan tours: a set route you book once. They visit places like Tokyo and Kyoto, "
               "so check whether a tour includes Okinawa.",
}
for _slug, _tag, _path, _c, _k, *_ in PAGES:
    if _tag in CHECK:
        SENTENCE[_tag] = ("Compare guided multi-day %s tours: a set route you book once. They visit places like %s, so check "
                          "whether a tour includes %s." % (_c, LIKE[_path], CHECK[_tag]))
    elif _tag in NAMED:
        SENTENCE[_tag] = ("Compare guided multi-day %s tours: a set route you book once. They visit places like %s. "
                          "Check what each tour includes." % (_c, LIKE[_path]))
H2 = re.compile(r"<h2[^>]*>(.*?)</h2>", re.S)


def make(tag, path, country, route, kicker=None):
    url = TR % (path, "ps-%s-tours" % tag)
    if country == "solo":
        return tours_card.card("tours-solo", url, "Solo travellers", "Rather travel with a small group?",
                               "Small-group tours for solo travellers: a set route you book once. Check what each tour includes.",
                               "Compare tours for solo travellers", icon="solo")
    return tours_card.card("tours-%s" % tag, url, route or kicker or country, "Rather not book every train and hotel yourself?",
                           SENTENCE.get(tag, "Compare guided multi-day %s tours: a set route you book once. Check what each tour includes." % country),
                           "Compare %s tours" % country)


def route_of(s):
    """'Rome &rarr; Florence &rarr; Venice' from an itinerary's "The Route: ..." heading, else None."""
    for m in H2.finditer(s):
        t = re.sub(r"<[^>]+>", "", m.group(1)).strip()
        if t.startswith("The Route:"):
            return t.split(":", 1)[1].strip()
    return None


def anchor_pos(s, kind, rel):
    heads = [(m.start(), re.sub(r"<[^>]+>", "", m.group(1)).strip()) for m in H2.finditer(s)]
    if kind == "route":
        hits = [i for i, (_, t) in enumerate(heads) if t.startswith("The Route")]
    elif kind == "budget":
        # "Money and Costs" is the budget section of the guides made global (D83, 10 Dec 2026);
        # China's is "Money and Paying in China" (B149)
        hits = [i for i, (_, t) in enumerate(heads)
                if "budget" in t.lower() or "money and costs" in t.lower() or "money and paying" in t.lower()][:1]
        if hits:
            return heads[hits[0]][0]
        sys.exit("w170: %s: no budget heading, nothing written" % rel)
    elif kind.startswith("before:"):
        start = kind.split(":", 1)[1]
        hits = [i for i, (_, t) in enumerate(heads) if t.startswith(start)]
        if len(hits) != 1:
            sys.exit("w170: %s: heading %r found %d times, nothing written" % (rel, start, len(hits)))
        return heads[hits[0]][0]
    else:
        start = kind.split(":", 1)[1]
        hits = [i for i, (_, t) in enumerate(heads) if t.startswith(start)]
    if len(hits) != 1 or hits[0] + 1 >= len(heads):
        sys.exit("w170: %s: anchor for %r found %d times, nothing written" % (rel, kind, len(hits)))
    return heads[hits[0] + 1][0]


out, done = {}, []
for slug, tag, path, country, kind, *kick in PAGES:
    rel = slug + ".html"
    fp = os.path.join(BLOG, rel)
    s = open(fp, encoding="utf-8").read()
    new = make(tag, path, country, route_of(s) if kind == "route" else None, kick[0] if kick else None)
    orig = s
    sp = tours_card.span(s, "tours-%s" % tag)   # the card, or the one-line version it replaces
    if sp:
        s = s[:sp[0]] + s[sp[1]:]
    i = anchor_pos(s, kind, rel)
    j = s.rindex("\n", 0, i) + 1
    while j > 1:   # a comment line that labels the next section stays with it ("<!-- eSIM callout -->")
        k = s.rindex("\n", 0, j - 1) + 1
        prev = s[k:j].strip()
        if not (prev.startswith("<!--") and prev.endswith("-->")):
            break
        j = k
    if j <= s.rindex("\n", 0, i):
        i = j + len(s[j:i]) - len(s[j:i].lstrip(" "))
    indent = s[j:i] if s[j:i].strip() == "" else ""
    s = s[:j] + indent + new + s[j:] if indent else s[:i] + new + s[i:]
    if s == orig:
        done.append(rel)
        continue
    out[fp] = s

for fp, s in out.items():
    open(fp, "w", encoding="utf-8").write(s)
print("w170: added or moved %d, already there %d" % (len(out), len(done)))
