#!/usr/bin/env python3
"""w196: shorter <title> tags (B279, 13 Dec 2026).

Bing's Site Scan flagged "Title too long" on every page whose <title> is over 70 characters (102 indexable pages).
Search results cut titles at about 60 to 70 characters, so the long Japan titles (up to 118) lost their end.

What it does: sets the text of the <title> tag on each page in TITLES to "<short title> | PackSmart". Nothing else:
og:title, twitter:title, the H1 and the JSON-LD headline keep the full wording (they are not cut and they say more).
The script only replaces what is between <title> and </title>, so w177's beacon just before <title> stays.

Rules for a short title: the page's main search words first (place, "day trip", "station guide"), the year where the
page is dated, our own facts only (nothing the page does not cover), at most 65 characters, with " | PackSmart" where it fits (B404, 19 Dec 2026: the cap went from 70
to 65 after the outside site review; a title that would go over keeps its words and drops the suffix, since Google
shows the site name above each result).

When to run: last in the chain, with w195 (after any page generator, since the generators write the long title).
A new page with a title over 65 characters gets an entry here. Idempotent. Fails if a page is missing, has no single
<title> in its head (SVG drawings in the body have their own), or a short title is over 65 characters; `--check` also lists any indexable page still over 65.
"""
import glob
import html
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")
SUFFIX = " | PackSmart"
MAX = 65

TITLES = {
    # (B404, 19 Dec 2026) the outside site review: titles over 65 characters are cut in search results
    "blog.html": "Destination Guides, Itineraries and Packing Lists",
    "blog/beach-vacation-packing-list.html": "Beach Packing List: 40 Essentials and 12 Things People Forget",
    "blog/carry-on-packing-list.html": "Carry-On Only Packing List: How to Travel Light in 2026",
    "blog/france-travel-packing-guide.html": "France Travel & Packing Guide 2026: Complete Checklist",
    "blog/japan-tax-refund-guide.html": "Japan Tax Refund at the Airport: 2026 Step by Step",
    "blog/mexico-7-day-itinerary-mid-range.html": "Mexico 7-Day Itinerary: Mexico City, Oaxaca and Tulum",
    "blog/mexico-travel-packing-guide.html": "Mexico Travel & Packing Guide 2026: Complete Checklist",
    "blog/solo-travel-tips-beginners.html": "Solo Travel Tips for Beginners: The Complete Guide (2026)",
    "blog/train-travel-tips-beginners.html": "Train Travel Tips: The Complete Guide for Beginners (2026)",
    "blog/travel-insurance-guide.html": "Travel Insurance Guide 2026: What You Need & How to Choose",
    "blog/travel-toiletries-checklist.html": "Travel Toiletries Checklist 2026: TSA-Approved Essentials",
    "blog/usa-travel-packing-guide.html": "USA Travel Guide 2026: ESTA, Visa, Customs & Packing List",
    "blog/winter-travel-packing-list.html": "How to Pack for a Winter Trip: Winter Packing List 2027",
    "japan-budget.html": "Japan Trip Cost Calculator: Trains, Disney, Taxis and More",
    "pocket-guides.html": "Pocket Guides: Japan and Thailand Stations and Airports",
    "thailand.html": "Thailand Travel Hub: Visa, Bangkok Airports and Transport",
    "where-to-eat-in-hakuba.html": "Where to Eat in Hakuba: Restaurants by Area and Food Type",
    "where-to-eat-in-tokyo.html": "Where to Eat in Tokyo: Restaurants by Area and Food Type",
    "where-to-stay-in-tokyo.html": "Where to Stay in Tokyo: Hotels by Area, Budget to Luxury",
    "blog/arima-onsen.html": "Arima Onsen 2026/27: Buses, Kin no Yu, Gin no Yu & Tattoos",
    "blog/asakusa-senso-ji.html": "Asakusa and Senso-ji: Hours, Stations and Winter Events",
    "blog/australia-travel-packing-guide.html": "Australia Travel Guide 2026: ETA, Biosecurity & Packing",
    "blog/baku-travel-packing-guide.html": "Baku & Azerbaijan Travel Guide 2026: e-Visa & Packing List",
    "blog/bali-10-day-itinerary-mid-range.html": "Bali 10-Day Itinerary 2026: Ubud, Uluwatu & Nusa Penida",
    "blog/bali-travel-packing-guide.html": "Bali Travel Guide 2026: Visa, Tourist Levy & Packing List",
    "blog/beppu-hells.html": "Beppu Hells 2026: The 7 Jigoku, Tickets and Buses",
    "blog/best-summer-travel-destinations-india-2027.html": "Best Summer Destinations from India 2027: Beat the Heat",
    "blog/budget-travel-destinations-2026.html": "15 Best Budget Travel Destinations in 2026",
    "blog/canada-travel-packing-guide.html": "Canada Travel Guide 2026: eTA, Customs & Packing List",
    "blog/china-travel-packing-guide.html": "China Travel Guide 2026: Visa-Free Entry & Packing List",
    "blog/cost-of-living-japan.html": "Cost of Living in Japan 2026: Rent, Food and Bills",
    "blog/costa-rica-packing-list.html": "Costa Rica Packing List 2026: Rainforest & Beach Gear",
    "blog/dazaifu.html": "Dazaifu Day Trip from Fukuoka 2026/27: Trains and Tenmangu",
    "blog/do-i-need-a-visa-for-japan.html": "Do I Need a Visa for Japan? 2026/27 Rules by Passport",
    "blog/dubai-travel-packing-guide.html": "Dubai Travel & Packing Guide 2026: Visa and Weather",
    "blog/europe-travel-packing-list.html": "Europe Packing List 2026: What to Pack for Any Season",
    "blog/family-summer-vacation-packing-list.html": "Family Vacation Packing List 2027: Babies, Kids & Teens",
    "blog/family-travel-tips-with-kids.html": "Family Travel Tips 2026: Traveling with Kids",
    "blog/female-solo-travel-guide.html": "Female Solo Travel Guide 2026: Safety & Destinations",
    "blog/first-time-flying.html": "First Time Flying? Everything to Know (2026 Guide)",
    "blog/fukui-dinosaur-museum.html": "Fukui Dinosaur Museum Day Trip from Kanazawa 2026/27",
    "blog/fukuoka-yatai.html": "Fukuoka Yatai 2026: Where to Find Them, What to Order",
    "blog/fushimi-inari-arashiyama.html": "Fushimi Inari and Arashiyama in One Day: Trains and Times",
    "blog/ginzan-onsen-winter.html": "Ginzan Onsen in Winter 2026/27: Shuttle and Trains",
    "blog/golden-gai-omoide-yokocho.html": "Golden Gai and Omoide Yokocho: Shinjuku's Old Alleys",
    "blog/greece-travel-packing-guide.html": "Greece Travel & Packing Guide 2026: Islands & Mainland",
    "blog/hakata-station-guide.html": "Hakata Station Guide 2026: Airport, Shinkansen, Lockers",
    "blog/hakodate-guide.html": "Hakodate Travel Guide: Mt Hakodate and Winter 2026/27",
    "blog/hakone-day-trip.html": "Hakone Day Trip from Tokyo 2026/27: Romancecar & Ropeway",
    "blog/hakuba.html": "Hakuba Ski Trip 2026/27: Getting There and Lift Passes",
    "blog/haneda-airport-guide.html": "Haneda Airport Guide 2026: Trains & Offline Pocket Guide",
    "blog/himeji-castle-day-trip.html": "Himeji Castle Day Trip: Trains, Tickets and Hours",
    "blog/hiroshima-peace-park.html": "Hiroshima Peace Memorial Park 2026: Museum and Dome",
    "blog/hiroshima-station-guide.html": "Hiroshima Station Guide 2026: Shinkansen, Trams, Lockers",
    "blog/hiroshima-to-miyajima.html": "Hiroshima to Miyajima 2026: Trains, Ferries & Visitor Tax",
    "blog/honeymoon-packing-list.html": "Honeymoon Packing List 2026: Complete Guide for Couples",
    "blog/international-travel-checklist.html": "International Travel Checklist 2026: Documents & Prep",
    "blog/italy-7-day-itinerary-mid-range.html": "Italy in 7 Days: Rome, Florence & Venice Itinerary",
    "blog/japan-7-day-itinerary-budget.html": "Japan 7-Day Budget Itinerary 2026: Tokyo, Kyoto, Osaka",
    "blog/japan-cherry-blossoms-2027.html": "Cherry Blossom Season in Japan 2027: Dates by City",
    "blog/japan-etiquette.html": "Japanese Etiquette for Visitors 2026: Rules and Fines",
    "blog/japan-itinerary-10-14-days.html": "Japan Itinerary for 10 and 14 Days 2026/27, Day by Day",
    "blog/japan-onsen-guide.html": "Onsen in Japan 2026/27: How to Bathe, Tattoos, Towns",
    "blog/japan-travel-medical-insurance.html": "Travel Medical Insurance for Japan: SafetyWing Explained",
    "blog/japan-travel-packing-guide-from-india.html": "Japan Travel Tips for Indian Travellers 2027: Visa, Budget",
    "blog/japan-travel-packing-guide.html": "Japan Travel Tips 2027: Packing, Trains, Budget, Etiquette",
    "blog/jigokudani-snow-monkey-park.html": "Jigokudani Snow Monkey Park 2026/27: Getting There",
    "blog/kamakura-day-trip.html": "Kamakura Day Trip 2026/27: Trains, Great Buddha, Enoden",
    "blog/kamikochi-spring.html": "Kamikochi in Spring 2027: Opening, Buses and Walks",
    "blog/kanazawa-station-guide.html": "Kanazawa Station Guide 2026: Kenrokuen, Buses, Lockers",
    "blog/kansai-airport-guide.html": "Kansai Airport Guide 2026: Trains & Offline Pocket Guide",
    "blog/kinosaki-onsen.html": "Kinosaki Onsen 2026/27: Trains, the Seven Baths, Tattoos",
    "blog/kumamoto.html": "Kumamoto Day Trip from Fukuoka 2026: Castle and Aso",
    "blog/kusatsu-onsen.html": "Kusatsu Onsen in Winter 2026/27: Trains and Yubatake",
    "blog/kyoto-station-guide.html": "Kyoto Station Guide 2026: Exits, Buses, Luggage & Trains",
    "blog/kyoto-travel-guide.html": "Kyoto Travel Guide 2026: Tea Ceremony, Nara & Day Trips",
    "blog/malaysia-travel-packing-guide.html": "Malaysia Travel Guide 2026: Visa, Weather & Packing List",
    "blog/maldives-travel-packing-guide.html": "Maldives Travel Guide 2026: Visa, Weather & Packing List",
    "blog/matsumoto-castle.html": "Matsumoto Castle 2026/27: Trains, Tickets and Light Show",
    "blog/minimalist-packing-guide.html": "Minimalist Packing: How to Travel with Just a Backpack",
    "blog/mt-fuji-day-trip.html": "Mt Fuji Day Trips from Tokyo: Kawaguchiko, Gotemba & More",
    "blog/nagasaki-day-trip.html": "Nagasaki Day Trip from Fukuoka 2026: Train, Tram, Sights",
    "blog/nagoya-station-guide.html": "Nagoya Station Guide 2026: Ghibli Park, Exits & Lockers",
    "blog/nara-day-trip.html": "Nara Day Trip from Kyoto or Osaka 2026/27: Trains & Deer",
    "blog/narita-airport-guide.html": "Narita Airport Guide 2026: Trains & Offline Pocket Guide",
    "blog/nepal-travel-packing-guide.html": "Nepal Travel Guide 2026: Visa, Permits & Packing List",
    "blog/new-chitose-airport-guide.html": "New Chitose Airport Guide 2026: Trains & Pocket Guide",
    "blog/new-zealand-travel-packing-guide.html": "New Zealand Travel Guide 2026: NZeTA & Packing List",
    "blog/nikko-day-trip.html": "Nikko Day Trip 2026/27: Trains, Toshogu and Kegon Falls",
    "blog/okinawa-guide.html": "Okinawa Travel Guide: Naha, Shuri Castle and Churaumi",
    "blog/osaka-station-guide.html": "Osaka Station Guide 2026: Shin-Osaka, Umeda & Luggage",
    "blog/osaka-to-fukuoka.html": "Osaka to Fukuoka 2026: Shinkansen, JR Pass or Flights",
    "blog/osaka-to-hiroshima.html": "Osaka to Hiroshima 2026: Shinkansen, JR Pass, Day Trip",
    "blog/osaka-travel-guide.html": "Osaka Travel Guide 2026: Kobe Beef, Sumo & Day Trips",
    "blog/otaru-day-trip.html": "Otaru Day Trip from Sapporo: Trains, Canal, Winter Tips",
    "blog/portugal-travel-packing-guide.html": "Portugal Packing List 2026: Lisbon, Porto & Algarve",
    "blog/sapporo-snow-festival.html": "Sapporo Snow Festival 2027: Dates, Sites and What to Wear",
    "blog/sapporo-station-guide.html": "Sapporo Station Guide 2026: Subway, Lockers, Snow Festival",
    "blog/shibuya-station-guide.html": "Shibuya Station Guide 2026: Exits, Airport Trains, Lockers",
    "blog/shinjuku-station-guide.html": "Shinjuku Station Guide 2026: Exits, Platforms & Luggage",
    "blog/ship-cruise-travel-tips.html": "Ship & Cruise Travel Tips: A Beginner's Guide (2026)",
    "blog/shirakawa-go.html": "Shirakawa-go 2026/27: Buses and the Winter Light-up",
    "blog/singapore-travel-packing-guide.html": "Singapore Travel Guide 2026: Visa, Weather & Packing List",
    "blog/south-korea-travel-packing-guide.html": "South Korea Travel Guide 2026: K-ETA & Packing List",
    "blog/spain-10-day-itinerary-mid-range.html": "Spain 10-Day Itinerary 2026: Barcelona, Madrid, Seville",
    "blog/sri-lanka-travel-packing-guide.html": "Sri Lanka Travel Guide 2026: Visa, Weather & Packing List",
    "blog/switzerland-travel-packing-guide.html": "Switzerland Travel & Packing Guide 2026: Checklist",
    "blog/takayama-station-guide.html": "Takayama Station Guide 2026: Hida Train, Old Town, Lockers",
    "blog/tateyama-kurobe-alpine-route.html": "Tateyama Kurobe Alpine Route 2027: Snow Walls & Booking",
    "blog/thailand-7-day-itinerary-mid-range.html": "Thailand 7-Day Itinerary 2026: Bangkok, Chiang Mai & More",
    "blog/thailand-travel-packing-guide.html": "Thailand Travel Guide 2026: Visa, Arrival Card & Packing",
    "blog/tokyo-station-guide.html": "Tokyo Station Guide 2026: Marunouchi vs Yaesu & Luggage",
    "blog/ueno-station-guide.html": "Ueno Station Guide 2026: Skyliner, Park & Cherry Blossoms",
    "blog/uk-travel-packing-guide.html": "UK Travel & Packing Guide 2026: ETA, Costs & Checklist",
    "blog/vietnam-10-day-itinerary-mid-range.html": "Vietnam Itinerary 10 Days (2027): Hanoi, Hoi An & Saigon",
    "blog/vietnam-travel-packing-guide.html": "Vietnam Travel Guide 2026: E-Visa & Packing List",
    "blog/visa-free-countries-indian-passport.html": "Visa-Free Countries for Indian Passport Holders 2026",
    "blog/weekend-trip-packing-list.html": "Weekend Trip Packing List 2026: 2–3 Day Checklist",
    "hotels.html": "Hotels by City: Compare Prices in Japan, Asia & Europe",
    "japan.html": "Japan Travel Guides: Airports, Stations & Pocket Guides",
    "travel-essentials.html": "Travel Essentials: Visas, eSIM, Insurance & Packing",
}

TITLE_RE = re.compile(r"<title>(.*?)</title>", re.S)


def esc(t):
    return t.replace("&", "&amp;")


def main():
    changed = 0
    for rel, short in TITLES.items():
        full = short + SUFFIX
        if len(full) > MAX:   # (B404) Google shows the site name above each result, so the suffix goes first
            full = short
        assert len(full) <= MAX, "%s: %d characters: %s" % (rel, len(full), full)
        path = os.path.join(ROOT, rel)
        assert os.path.exists(path), "missing page " + rel
        s = open(path, encoding="utf-8").read()
        head, sep, body = s.partition("</head>")
        assert sep and len(TITLE_RE.findall(head)) == 1, "no single <title> in the head of " + rel
        new = TITLE_RE.sub(lambda m: "<title>" + esc(full) + "</title>", head, count=1) + sep + body
        if new != s:
            open(path, "w", encoding="utf-8").write(new)
            changed += 1
    long_left = []
    for p in sorted(glob.glob(os.path.join(ROOT, "*.html")) + glob.glob(os.path.join(ROOT, "blog", "*.html"))):
        s = open(p, encoding="utf-8").read()
        if re.search(r"<meta[^>]+noindex", s):
            continue
        m = TITLE_RE.search(s.partition("</head>")[0])
        if m and len(html.unescape(m.group(1).strip())) > MAX:
            long_left.append(os.path.relpath(p, ROOT))
    print("w196: %d titles changed, %d in the list" % (changed, len(TITLES)))
    if long_left:
        print("still over %d characters: %s" % (MAX, ", ".join(long_left)))
        if "--check" in sys.argv:
            sys.exit(1)


if __name__ == "__main__":
    main()
