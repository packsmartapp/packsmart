#!/usr/bin/env python3
"""
w86: Japan trip budget calculator, /japan-budget (27 Nov 2026; launched the same day).

Owner's idea: Packy gets "total cost for a family of 4, 10 days, mostly Tokyo" questions; a calculator where the
reader enters their trip and gets an itemised result fits them better than the itinerary planner.

How it works: the reader enters travellers (adults, children 6-11, under 6), nights per area (Tokyo, Kyoto/Osaka,
Hokkaido, Fukuoka (30 Nov 2026)), the airports, how they get into town, taxi rides, and (optionally) their own hotel, food and flight
figures. The result lists:
  - costs we have CHECKED prices for, each with its official source and checked date (all from
    docs/research/japan-prices-sources.md, checked 24 Nov 2026): airport to city, Tokyo and Sapporo transport day
    tickets, taxis (JNTO's range), the Japan Rail Pass, the departure tax;
  - costs the reader typed in (hotel, food, flights);
  - costs not priced yet (flights unless typed, theme parks and zoos, Kyoto and Osaka city transport, regular
    Shinkansen fares), each with a way to find the price (internal page or partner link).
The total says what it covers. No made-up numbers: anything without an official figure says "not priced yet".

Partner links use the page's own Travelpayouts Sub IDs: budget-esim (eSIM) and budget-transfer (airport transfer), 28 Nov 2026.
Central Japan (1 Dec 2026): Kanazawa, Takayama and Hakuba as cities (city keys nkz, nty, nhk; hotel ranges copied from
comparable cities, as for Hiroshima), their bus passes, the Hokuriku Arch Pass and the Takayama-Hokuriku Area Tourist
Pass, the Kansai - Kanazawa visitor one-way ticket, the Kanazawa - Takayama and Nagano - Hakuba buses, and the Tokyo -
Kanazawa and Tokyo - Nagano Shinkansen as "not priced yet" (no official fare found); day trips and sights: Shirakawa-go,
Kenrokuen, Takayama Jinya, Hida no Sato and the Hakuba Valley All-Mountain lift pass. Facts only from
docs/research/kanazawa-sources.md, shirakawago-sources.md, takayama-sources.md and hakuba-sources.md (read 1 Dec 2026).
Nagoya (2 Dec 2026): Nagoya as a city (city key nng; hotel ranges copied from Osaka's, no Nagoya hotel prices checked), its
"getting there" line (with the Japan Rail Pass: Hikari and Kodama covered, Nozomi only with the NOZOMI MIZUHO ticket, 4,180
yen Tokyo - Nagoya; without a pass "not priced yet", as no regular Tokyo - Nagoya fare is in the note), and with Takayama
nights the Hida line reads Nagoya - Takayama. Sights: Ghibli Park (gp: 1 Premium, 2 Standard, switched on the card; priced
weekday to weekend, teens at the adult price, little ones from free to the child price; how to buy, with the park's own
Tickets (Overseas Purchase) page named, no seller named), LEGOLAND Japan (lj; priced 2 Dec 2026 from its own ticket page, read from the owner's screenshots as its site blocks
the sandbox: from 4,900 / 3,700 yen, up to the visitor bureau's seasonal top; 3 to 18 at the child price), Nagoya Castle (nc; the keep closed) and the SCMAGLEV and Railway
Park (mg). Facts only from docs/research/nagoya-sources.md (read 2 Dec 2026). Also: api/email-chat.js (the city in the
budget email), api/ask.js and api/_offers.js (Packy's budget button prefills Nagoya and the four cards).
Fast first screen for ad visitors (14 Dec 2026, B298): the quick card is in the HTML with its default chips, and a tiny script right after it
(ps-qkpre) shows it and hides the planner, tabs and tray (html.qkpre) until the page script is ready (html.qkready); on a slow phone the
visitor saw a half-built planner for about 5 seconds and many left.
Ad visitors (11 Dec 2026, B176): a paid visit (gclid, utm_medium paid, our src=ads_... or the Google ad's src=gads_...) skips the
"How it works" pop-up, and an "Email me my budget" button after the example trips opens the email box.
11 Dec 2026 (B177): an ad visitor without a trip in the address gets a three-tap card above the planner (#quick: who, how
long, style; each tap sets the planner; since B181 in pesos for src=..._ph and rupiah for src=..._id), and the trip-tips offer after the email names the dated reminders, with a travel month.
14 Dec 2026 (B293): while the card is in the upper part of the screen the step bar and the budget tray hide, so the email box is
not covered on 360 px phones.
Writes public/japan-budget.html. Run after w85 and before w72:  python3 tools/w86_japan_budget.py
"""
import json, os, re, sys

PUB = os.path.join(os.getcwd(), "public")
# Guided multi-day tours (TourRadar): switched on 28 Nov 2026 (owner); TourRadar is on /affiliate-disclosure.
# and allows naming them on /affiliate-disclosure (their terms, 6.6). When on, also add TourRadar to w67 and set
# the "multitour" offer in api/_offers.js to on.
TOURS_ON = True
CHECKED = "24 Nov 2026"

# "Flying from": cities whose travellers often visit Japan, grouped by region. Codes are Travelpayouts city codes
# (metro codes where a city has several airports). api/flight-price.js only accepts these; w86 checks they match.
FROM = [
    ("Southeast Asia", [("SIN", "Singapore"), ("KUL", "Kuala Lumpur"), ("BKK", "Bangkok"), ("JKT", "Jakarta"), ("DPS", "Bali (Denpasar)"),
                        ("MNL", "Manila"), ("SGN", "Ho Chi Minh City"), ("HAN", "Hanoi")]),
    ("East Asia", [("HKG", "Hong Kong"), ("TPE", "Taipei"), ("SEL", "Seoul"), ("PUS", "Busan"), ("SHA", "Shanghai"), ("BJS", "Beijing")]),
    ("South Asia", [("BOM", "Mumbai"), ("DEL", "Delhi"), ("BLR", "Bengaluru"), ("MAA", "Chennai"), ("HYD", "Hyderabad"), ("CCU", "Kolkata"),
                    ("CMB", "Colombo"), ("KTM", "Kathmandu"), ("DAC", "Dhaka")]),
    ("Australia and New Zealand", [("SYD", "Sydney"), ("MEL", "Melbourne"), ("BNE", "Brisbane"), ("PER", "Perth"), ("AKL", "Auckland")]),
    ("Middle East", [("DXB", "Dubai"), ("AUH", "Abu Dhabi"), ("DOH", "Doha"), ("RUH", "Riyadh"), ("IST", "Istanbul")]),
    ("Europe", [("LON", "London"), ("PAR", "Paris"), ("FRA", "Frankfurt"), ("MUC", "Munich"), ("BER", "Berlin"), ("AMS", "Amsterdam"),
                ("ZRH", "Zurich"), ("VIE", "Vienna"), ("MAD", "Madrid"), ("BCN", "Barcelona"), ("ROM", "Rome"), ("MIL", "Milan"),
                ("HEL", "Helsinki"), ("WAW", "Warsaw"), ("MOW", "Moscow")]),
    ("North America", [("LAX", "Los Angeles"), ("SFO", "San Francisco"), ("SEA", "Seattle"), ("NYC", "New York"), ("CHI", "Chicago"),
                       ("HNL", "Honolulu"), ("YVR", "Vancouver"), ("YTO", "Toronto")]),
]

# Every price here is copied from docs/research/japan-prices-sources.md (official pages). [adult, child 6-11] in yen.
DATA = {
    "airport": {
        "narita": {"name": "Narita", "ways": [
            {"id": "skyliner", "k": "train", "s": "Keisei Skyliner", "q": "keisei skyliner narita", "name": "Keisei Skyliner to Ueno / Nippori", "a": 2580, "c": 1290, "src": "Keisei", "url": "https://www.keisei.co.jp/keisei/tetudou/skyliner/us/skyliner/purchase.php"},
            {"id": "nex", "k": "train", "s": "Narita Express", "q": "narita express ticket", "name": "Narita Express round-trip ticket", "a": 5200, "c": 2600, "src": "JR East N'EX TOKYO Round Trip Ticket", "url": "https://www.jreast.co.jp/en/multi/pass/nex.html"},
            {"id": "limo", "k": "bus", "s": "Limousine Bus to Tokyo Station", "q": "narita airport limousine bus", "name": "Airport Limousine Bus to Tokyo Station", "a": 3100, "c": 1550, "src": "Airport Limousine Bus", "url": "https://www.limousinebus.co.jp/en/timetable/detail/Narita-Tokyo/?dir=1"},
            {"id": "taxi", "k": "taxi", "s": "Fixed-fare taxi", "name": "Fixed-fare taxi to Shinjuku, Shibuya, Minato (zone D)", "car": [31500, 32500], "src": "Narita Airport (plus expressway tolls; late-night surcharge)", "url": "https://www.narita-airport.jp/en/access/taxi/"},
        ]},
        "haneda": {"name": "Haneda", "ways": [
            {"id": "limo", "kl": "https://klook.tpo.lu/PwSUuJEu", "k": "bus", "s": "Limousine Bus to Tokyo Station", "q": "airport limousine bus", "name": "Airport Limousine Bus to Tokyo Station", "a": 1200, "c": 600, "src": "Airport Limousine Bus", "url": "https://www.limousinebus.co.jp/en/timetable/detail/Haneda-Tokyo/?dir=1"},
            {"id": "limo2", "kl": "https://klook.tpo.lu/PwSUuJEu", "k": "bus", "s": "Limousine Bus to Shinjuku", "q": "airport limousine bus", "name": "Airport Limousine Bus to Shinjuku", "a": 1400, "c": 700, "src": "Airport Limousine Bus (daytime)", "url": "https://www.limousinebus.co.jp/en/timetable/detail/Haneda-Shinjuku/?dir=1"},
            {"id": "keikyu", "k": "train", "s": "Keikyu train", "name": "Keikyu train to Shinagawa", "a": 330, "c": None, "src": "Keikyu (adult fare; child fare not checked)", "url": "https://www.haneda-tokyo-access.com/en/ride/fares.html"},
        ]},
        "kansai": {"name": "Kansai (KIX)", "ways": [
            {"id": "haruka-k", "kl": "https://klook.tpo.lu/0HgyOcKK", "k": "train", "s": "HARUKA to Kyoto", "q": "haruka express", "name": "HARUKA to Kyoto (visitor one-way ticket, bought online)", "a": 2700, "c": 1350, "src": "JR West", "url": "https://www.westjr.co.jp/travel-information/en/tickets-passes/oneway/haruka/"},
            {"id": "haruka-o", "kl": "https://klook.tpo.lu/0HgyOcKK", "k": "train", "s": "HARUKA to Shin-Osaka", "q": "haruka express", "name": "HARUKA to Shin-Osaka (visitor one-way ticket, bought online)", "a": 1900, "c": 950, "src": "JR West", "url": "https://www.westjr.co.jp/travel-information/en/tickets-passes/oneway/haruka/"},
        ]},
        "chitose": {"name": "New Chitose (Sapporo)", "ways": [
            {"id": "bus", "k": "bus", "s": "Airport bus", "name": "Airport bus to Sapporo Station", "a": 1500, "c": 750, "src": "Hokkaido Chuo Bus", "url": "https://www.chuo-bus.co.jp/airport/timetable/?ope=det&n=34&o=2&t=14"},
        ]},
        # Fukuoka (30 Nov 2026, docs/research/fukuoka-sources.md): flights from abroad land at the international terminal,
        # which has no subway; Nishitetsu's direct bus to Hakata Station (Chikushi Exit) is 400 yen less 20 yen paid by IC
        # card or contactless card, and the route is cashless, so 380 yen. Child fare not on the page.
        "fukuoka": {"name": "Fukuoka", "ways": [
            {"id": "bus", "k": "bus", "s": "Bus to Hakata Station", "name": "Nishitetsu bus, international terminal to Hakata Station (Chikushi Exit)", "a": 380, "c": None, "src": "Nishitetsu: 400 yen, 20 yen off paid by IC card or contactless card, and this bus is cashless (child fare not checked)", "url": "https://www.nishitetsu.jp/bus/rosen/akeito/"},
        ]},
    },
    "tokyoTicket": {"a": 2000, "c": 1000, "days": 3, "src": "Tokyo Subway Ticket, 72 hours (Toei and Tokyo Metro)", "url": "https://www.kotsu.metro.tokyo.jp/eng/tickets/"},
    "kyotoDay": {"a": 1100, "c": 550, "src": "Kyoto Subway & Bus One-Day Pass (city subway and buses)", "url": "https://www.city.kyoto.lg.jp/kotsu/"},
    "osakaDay": {"lo": 620, "hi": 820, "c": 310, "src": "Osaka Metro / Osaka City Bus 1-day pass (weekends 620 yen, weekdays 820 yen)", "url": "https://subway.osakametro.co.jp/en/"},
    "sapporoDay": {"a": 830, "c": 420, "src": "Sapporo subway one-day ticket (weekday)", "url": "https://www.city.sapporo.jp/st/s109/23564.html"},
    "fukuokaDay": {"a": 640, "c": 320, "src": "Fukuoka City Subway 1 Day Pass, all three lines (a contactless card is capped at the same 640 yen a day)", "url": "https://subway.city.fukuoka.lg.jp/eng/fare/one/", "checked": "30 Nov 2026"},
    # The Japan Rail Pass covers Sakura, Hikari and Kodama to Hakata; Nozomi and Mizuho need the NOZOMI MIZUHO ticket
    # (japanrailpass.net, adult / child, checked 30 Nov 2026). Regular fares to Hakata are not checked (JR Kyushu blocked, B68).
    "hiroDay": {"a": 700, "c": 350, "src": "Hiroden 1 Day Streetcar Pass, all tram lines (a single ride is 240 yen, children 120)", "checked": "30 Nov 2026"},
    "hiroNm": {"no": [4170, 2080], "nt": [6500, 0], "src": "the NOZOMI MIZUHO ticket for pass holders, japanrailpass.net, checked 30 Nov 2026"},
    "hakata": {"nm": {"no": [4960, 2480], "nk": [5390, 2690], "nt": [8140, 4070]}, "src": "the NOZOMI MIZUHO ticket for pass holders, japanrailpass.net, checked 30 Nov 2026"},
    "taxi": {"lo": 2500, "hi": 3000, "src": "JNTO: a 7 km daytime ride in Tokyo, about 25 minutes", "url": "https://www.japan.travel/en/plan/getting-around/taxis/"},
    "jrpass": {"a": 50000, "c": 25000, "src": "Japan Rail Pass, 7 days, ordinary, bought online", "url": "https://japanrailpass.net/en/purchase/price/"},
    "disney": {"lo": 10900, "hi": 12400, "src": "Tokyo Disney Resort 1-Day Passport, adult, by date (28 Nov to 5 Dec 2026 shown)", "url": "https://www.tokyodisneyresort.jp/en/", "checked": "27 Nov 2026"},
    "disneyChild": {"j": 10200, "c": 5900, "src": "juniors 12 to 17 about 10,200 yen, children 4 to 11 about 5,900 yen, from a ticket seller's listing for 28 Nov 2026", "checked": "27 Nov 2026"},
    "sanrio": {"lo": 3400, "hi": 4900, "src": "Sanrio Puroland 1-day ticket, age 3 and up: retail 4,900 yen, 3,400 to 3,600 yen discounted on a ticket seller's site", "checked": "27 Nov 2026"},
    "harrypotter": {"usd": 43, "src": "Warner Bros. Studio Tour Tokyo, The Making of Harry Potter: from US$43 a person on a ticket seller's listing (the price on our Japan guide), not the official price; date and time are fixed when you book", "checked": "28 Nov 2026"},
    # Ticket sellers' "from" prices as shown on our own Japan guides (partner tiles, checked 14 to 18 Nov 2026), in US$.
    "tours": {"bl": 23, "kn": 51, "fh": 56, "pv": 309, "su": 107, "src": "a ticket seller's from-price as shown on our Japan guides (checked 14 to 18 Nov 2026), not an official price; it changes by date"},
    "sim": {"a": 3850, "src": "Travel SIM card, data only: from 3,850 yen including tax (3,500 yen before tax), the provider's own plans page", "checked": "28 Nov 2026"},
    "wifi": {"day": 329, "src": "Pocket Wi-Fi: from 329 yen a day including tax (299 yen before tax), the provider's own plans page; the total depends on your dates", "checked": "28 Nov 2026"},
    "usj": {"a": 8400, "src": "Universal Studios Japan 1 Day Studio Pass: adult from 8,400 yen incl. tax; prices vary by date", "url": "https://www.usj.co.jp/web/en/us", "checked": "28 Nov 2026"},
    "shibuyasky": {"lo": 2700, "hi": 3400, "c": 1200, "src": "Shibuya Sky: 12 and over 2,700 yen before 15:00, 3,400 yen from 15:00 (web); children 1,200 yen at the counter on the day; under 6 free", "url": "https://www.shibuya-scramble-square.com/sky/", "checked": "28 Nov 2026"},
    "skytree": {"alo": 1800, "ahi": 3000, "clo": 900, "chi": 1500, "src": "Tokyo Skytree: 15 and over from 1,800 yen (Tembo Deck) to from 3,000 yen (both decks); 6 to 14 from 900 to 1,500 yen; 5 and under free", "url": "https://www.tokyo-skytree.jp/en/", "checked": "28 Nov 2026"},
    # Miyajima day trip from Hiroshima (docs/research/miyajima-sources.md, all official, checked 30 Nov 2026): Hiroden
    # tram line 2 both ways (flat 240 / 120 yen), the ferry both ways (JR or Matsudai, 200 / 100 yen each way), the
    # visitor tax on the way in (100 yen, preschool children exempt), Itsukushima Shrine (300 / 200 high school /
    # 100 yen), and the Miyajima Ropeway round trip as the optional top of the range (2,000 yen from 12, 1,000 yen).
    "miyajima": {"tram": [240, 120], "ferry": [200, 100], "tax": 100, "shrine": [300, 200, 100], "rope": [2000, 1000],
                 "src": "Hiroden tram line 2 240 yen (child 120) each way; ferry 200 yen (child 100) each way; Miyajima visitor tax 100 yen on the way in (preschool children exempt); Itsukushima Shrine 300 yen (high school 200, younger pupils 100); top of the range adds the Miyajima Ropeway round trip, 2,000 yen (12 and over) or 1,000 yen. The JR train from Hiroshima is faster (about 30 min) but its fare is not priced here",
                 "url": "https://jr-miyajimaferry.co.jp/en/", "checked": "30 Nov 2026"},
    # Nagasaki day trip from Fukuoka (docs/research/nagasaki-sources.md, all official, checked 30 Nov 2026), per person
    # [adult, teen 12-17, child 6-11]: the tram 1-day ticket (600 / 600 / 300: junior high and over pay the adult fare),
    # the Atomic Bomb Museum (200 for 15 and over; high school and younger free) and Glover Garden (1,300; 650 for
    # primary to high school students) as the base; Dejima (1,100 / 550 / 550), Oura Cathedral (1,000 / 400 / 300) and the
    # Nagasaki Ropeway return (1,900 / 1,900 / 950) as the top of the range. The train from Hakata is not priced (B72).
    "nagasaki": {"base": [2100, 1250, 950], "extra": [4000, 2850, 1800],
                 "src": "tram 1-day ticket 600 yen (child 300); Atomic Bomb Museum 200 yen (high school and younger free); Glover Garden 1,300 yen (students 650); top of the range adds Dejima 1,100 yen (students 550), Oura Cathedral 1,000 yen (secondary 400, primary 300) and the Nagasaki Ropeway return 1,900 yen (primary 950). The train from Hakata is not priced here: the Japan Rail Pass covers it, or check the fare at a JR ticket machine (the highway bus is 2,900 yen each way)",
                 "checked": "30 Nov 2026"},
    # Beppu day trip from Fukuoka (docs/research/beppu-sources.md, all official, checked 30 Nov 2026), per person
    # [adult, teen 12-17, child 6-11]: the seven hells' combined ticket (2,400 for high school and over, 1,200 for primary
    # and junior high; teens are priced as adults, so the figure does not come out low) and Kamenoi's My Beppu Free Mini
    # 1-day bus pass (1,100 / 1,100 / 550) as the base; Takegawara Onsen's sand bath (1,500, age 6 and over) as the top of
    # the range. The train from Hakata is not priced (B71).
    "beppu": {"base": [3500, 3500, 1750], "extra": [1500, 1500, 1500],
              "src": "the seven hells' combined ticket 2,400 yen (primary and junior high 1,200; valid two days); My Beppu Free 1-day bus pass 1,100 yen (child 550); top of the range adds Takegawara Onsen's sand bath, 1,500 yen (age 6 and over). Teens are counted at adult prices. The train from Hakata is not priced here: the Japan Rail Pass covers the Sonic, or check the fare at a JR ticket machine (the highway bus is 3,250 yen each way)",
              "checked": "30 Nov 2026"},
    # Hiroshima Peace Memorial Park (docs/research/hiroshima-peace-sources.md and hiroshima-sources.md, official, checked
    # 30 Nov 2026), per person [adult, teen 12-17, child 6-11]: the tram from Hiroshima Station and back (240 each way,
    # child 120) and the Peace Memorial Museum (adult 200, high school 100, junior high and younger free; teens at 100)
    # as the base; the park, the Dome and the Memorial Hall are free. The top of the range adds the museum's audio guide
    # (500 a unit, one per adult) and Orizuru Tower (2,200 / 1,400 / 900).
    "peacepark": {"base": [680, 580, 240], "extra": [2700, 1400, 900],
                  "src": "the tram from Hiroshima Station and back, 240 yen each way (child 120); the Peace Memorial Museum 200 yen (high school 100, younger free; teens counted at 100); the park, the Atomic Bomb Dome and the Peace Memorial Hall are free. Top of the range adds the museum's audio guide, 500 yen (one per adult), and Orizuru Tower, 2,200 yen (12 to 17 1,400, 6 to 11 900)",
                  "checked": "30 Nov 2026"},
    # ---- Central Japan (1 Dec 2026). Every figure from docs/research/kanazawa-sources.md, shirakawago-sources.md,
    # takayama-sources.md and hakuba-sources.md, read 1 Dec 2026 from the operators' own pages.
    "kzDay": {"a": 800, "c": 400, "src": "Kanazawa ONE DAY PASS: the Loop Bus, the city-centre Hokutetsu and JR buses and the Flat Bus, valid on the day of use (a single Loop Bus ride is 220 yen, children 110); sold at the tourist information centre in the station, not on the bus (Kanazawa City Tourism Association)", "checked": "1 Dec 2026"},
    # Takayama: the town is walkable; the 2-day pass is the only bus pass priced (adult only; Nohi Bus). hida.jp's older
    # 500-yen one-day pass conflicts and is not used.
    "tyBus": {"a": 1000, "src": "Takayama City Two-Day Open Ticket, all the town buses for two days, adult 1,000 yen (Nohi Bus; the Takumi and Machinami buses are 100 yen a ride); the old town is a 10 to 15 minute walk from the station, so you may not need it", "checked": "1 Dec 2026"},
    # Hakuba: Line-V on the 2026/27 timetable sheet (the shuttle web page still shows last season's 800 / 400 yen).
    "hkBus": {"a": 1000, "c": 500, "src": "Hakuba Valley shuttle Line-V to all the ski resorts, 1,000 yen a ride (children 500) on the 2026/27 timetable sheet (the shuttle web page still shows last season's 800 yen); no cash on the bus. Free with an All-Mountain lift pass on the days you ski, and the resorts' own shuttles between your hotel and their slopes are free", "checked": "1 Dec 2026"},
    "archPass": {"a": 35000, "c": 17500, "src": "JR West Hokuriku Arch Pass, 7 days, adult 35,000 yen (child 17,500): reserved seats on the Hokuriku Shinkansen Tokyo - Tsuruga (Nagano and Kanazawa are on it) and the Thunderbird and HARUKA from Kansai; not the Tokaido or Sanyo Shinkansen, and not the buses. For visitors with a foreign passport on a temporary visitor stay", "checked": "1 Dec 2026"},
    "thPass": {"a": 19800, "c": 9900, "src": "JR Central Takayama-Hokuriku Area Tourist Pass, 5 days in a row, adult 19,800 yen (child 9,900): JR trains Nagoya - Takayama - Toyama and Kansai - Tsuruga, the Hokuriku Shinkansen Toyama - Tsuruga (non-reserved; 6 free seat reservations), and the Nohi buses Takayama - Shirakawa-go - Kanazawa (reserve a seat). For visitors with a foreign passport on a temporary visitor stay", "checked": "1 Dec 2026"},
    "hokuOneWay": {"no": [8000, 4000], "nk": [6500, 3250], "src": "JR West HOKURIKU One-way Ticket for foreign visitors (the Thunderbird and the Hokuriku Shinkansen, changing at Tsuruga): Osaka to Kanazawa 8,000 yen (child 4,000), Kyoto to Kanazawa 6,500 yen (child 3,250)", "checked": "1 Dec 2026"},
    "kzTy": {"a": 4400, "src": "Nohi Bus highway bus Kanazawa - Takayama, 4,400 yen one way from 1 Dec 2026 (child fare not on the page); some runs stop at Shirakawa-go, a new direct one does not; most runs need a reservation", "checked": "1 Dec 2026"},
    "tyFrom": {"src": "Nohi Bus highway buses to Takayama, one way: from Nagoya 3,600 yen (3,300 on the web), Kyoto 6,500 yen, Osaka 7,000 yen (reservation required; child fares not on the page). The Hida limited express from Nagoya (about 2 h 20) is not priced: JR Central's fare search was down", "checked": "1 Dec 2026"},
    "nagBus": {"lo": 3500, "hi": 3800, "src": "Alpico express bus Nagano Station - Hakuba, winter, one way: 3,500 yen to Hakuba Station, Happo or Goryu, 3,800 yen to Tsugaike, Norikura or Cortina; ages 1 to 12 half; no return tickets. The direct Alpico bus from Shinjuku is 6,400 to 7,800 yen one way by date", "checked": "1 Dec 2026"},
    # Shirakawa-go: the bus is 2,900 yen each way from Kanazawa or Takayama from 1 Dec 2026 (Nohi Bus); the open-air
    # museum is 800 yen on its own site since Oct 2025 (the village and tourist association pages still say 600).
    "shirakawago": {"bus": 2900, "museum": [800, 400], "src": "Nohi Bus highway bus from Kanazawa or Takayama, 2,900 yen each way from 1 Dec 2026 (was 2,800); most runs need a reservation; child fare not on the page (under 6 free without their own seat). Top of the range adds the Gasshozukuri Minkaen open-air museum, 800 yen (school pupils 400, preschool free), the museum's own price since October 2025; the village and tourist association pages still show 600 yen. Walking the village is free; buses can run two hours late in snow", "checked": "1 Dec 2026"},
    # 3 Dec 2026: Osaka, Kyoto and Nara sights. Per person [lo, hi] for a = adult, t = teen 12-17, c = child 6-11,
    # i = under 6; free = no ticket; np = not priced. Facts only from osaka-, kyoto- and nara-sights-sources.md.
    "sights": {
        "xoc": {"t": "Osaka Castle Main Tower", "a": [1200, 1200], "tn": [0, 1200], "c": [0, 0], "i": [0, 0], "q": "osaka castle main tower", "g": "/blog/osaka-travel-guide", "gn": "Osaka guide",
                "src": "Osaka Castle Main Tower: adults 1,200 yen; high school and university students 600 yen with a student ID (ISIC for students from overseas); 15 and under free with a passport (Osaka Castle Main Tower)", "x": "teens: free up to 15, 600 yen or the adult price from 16"},
        "xkv": {"t": "Osaka Aquarium Kaiyukan", "a": [2700, 2700], "tn": [1400, 2700], "c": [1400, 1400], "i": [0, 0], "q": "osaka aquarium kaiyukan", "g": "/blog/osaka-travel-guide", "gn": "Osaka guide",
                "src": "Osaka Aquarium Kaiyukan: regular price adults 2,700 yen, children 1,400 yen, prices may vary with the season; 2 and under free (Osaka Convention & Tourism Bureau, Kaiyukan)", "x": "entry times can sell out", "mi": "Kaiyukan tickets for ages 3 to 5"},
        "xum": {"t": "Umeda Sky Building observatory", "a": [2000, 2000], "tn": [500, 2000], "c": [500, 500], "i": [0, 500], "q": "umeda sky building", "g": "/blog/osaka-travel-guide", "gn": "Osaka guide",
                "src": "Umeda Sky Building Kuchu Teien Observatory: adults 2,000 yen, ages 4 to 12 500 yen, under 4 free (Umeda Sky Building)"},
        "xdt": {"t": "Dotonbori in the evening", "free": 1, "g": "/blog/osaka-travel-guide", "gn": "Osaka guide",
                "src": "a shopping and restaurant street by the canal, no ticket; food comes out of your food budget (Osaka Convention & Tourism Bureau)"},
        "xkk": {"t": "Kinkaku-ji, the Golden Pavilion", "a": [500, 500], "tn": [300, 500], "c": [300, 300], "i": [0, 0], "g": "/blog/kyoto-travel-guide", "gn": "Kyoto guide",
                "src": "Kinkaku-ji: high school age and up 500 yen, primary and middle school 300 yen, paid at the gate (Shokoku-ji)", "x": "the price for under-6s is not stated, so it is not counted"},
        "xfu": {"t": "Fushimi Inari Taisha", "free": 1, "g": "/blog/kyoto-travel-guide", "gn": "Kyoto guide",
                "src": "no admission is stated on the shrine's pages and the grounds have no ticket gate; open day and night, allow about 2 hours for the mountain walk (Fushimi Inari Taisha, Kyoto City Tourism Association)"},
        "xnj": {"t": "Nijo-jo Castle", "a": [800, 1300], "tn": [400, 400], "c": [300, 300], "i": [0, 0], "g": "/blog/kyoto-travel-guide", "gn": "Kyoto guide",
                "src": "Nijo-jo Castle: castle ticket 800 yen (junior high and high school 400, elementary 300, younger free); with Ninomaru-goten 1,300 yen for adults (City of Kyoto)", "x": "the top of the range adds Ninomaru-goten for adults"},
        "xas": {"t": "Arashiyama: Tenryu-ji garden", "a": [500, 500], "tn": [300, 500], "c": [300, 300], "i": [0, 0], "g": "/blog/kyoto-travel-guide", "gn": "Kyoto guide",
                "src": "Tenryu-ji garden: high school age and older 500 yen, elementary and middle school 300 yen, preschool children no charge; the halls 300 yen more (Tenryu-ji)"},
        "xkm": {"t": "Kiyomizu-dera", "np": 1, "g": "/blog/kyoto-travel-guide", "gn": "Kyoto guide",
                "src": "the temple's own pages do not state the admission fee, so it is not counted; check it at the temple"},
        "xnr": {"t": "Nara day trip", "a": [2700, 3100], "tn": [2700, 3100], "c": [1350, 1550], "i": [0, 0], "g": "/blog/kyoto-travel-guide", "gn": "Kyoto guide",
                "src": "KINTETSU RAIL PASS 1day 1,900 yen (6 to 11: 950, under 6 free; for visitors from abroad, carry your passport) (Kintetsu Railway); Todai-ji Great Buddha Hall 800 yen (6 to 12: 400), with the museum 1,200 (600) (Todai-ji); Nara Park and its deer are free (Nara City Tourism Association)", "x": "the top of the range adds the Todai-ji Museum"},
        # 3 Dec 2026, second batch: Fukuoka, Kanazawa, Takayama, the Alpine Route. Facts only from dazaifu-, kumamoto-,
        # kanazawa-, fukui-, takayama- and toyama-sources.md (read 1 and 2 Dec 2026).
        "xdz": {"t": "Dazaifu day trip from Fukuoka", "a": [1040, 1740], "tn": [1040, 1040], "c": [600, 600], "i": [0, 0], "g": "/blog/dazaifu", "gn": "Dazaifu guide", "ck": "1 Dec 2026",
                "src": "Dazaifu Sansaku Ticket, the return train Fukuoka (Tenjin) to Dazaifu plus an umegae mochi voucher, 1,040 yen (child 600) (Nishitetsu); Dazaifu Tenmangu has no entry fee; Kyushu National Museum collection 700 yen, under 18 free (Kyushu National Museum)", "x": "the top of the range adds the museum for adults"},
        "xkm2": {"t": "Kumamoto day trip from Fukuoka", "a": [12380, 13580], "tn": [11880, 13580], "c": [6090, 6690], "i": [0, 0], "jrx": {"a": [1500, 1500], "tn": [1000, 1500], "c": [650, 650]}, "g": "/blog/kumamoto", "gn": "Kumamoto guide", "ck": "1 Dec 2026",
                "src": "Kumamoto Castle: high school and older 800 yen, elementary and junior high 300 yen, under 6 free; free for everyone on 19 and 20 Dec 2026 (Kumamoto Castle); tram 1-Day Pass, paper, 700 yen (child 350) (the tram operator); Shinkansen Hakata to Kumamoto and back, 5,640 yen each way (child 2,820), reserved seat, normal season (Smart EX Service fare table)", "x": "the range runs from off-peak to the busiest days; with the Japan Rail Pass the train is covered on Sakura and Tsubame trains and is not counted"},
        "xkc": {"t": "Kanazawa Castle Park", "a": [0, 320], "tn": [0, 100], "c": [0, 100], "i": [0, 0], "g": "/blog/kanazawa-station-guide", "gn": "Kanazawa guide", "ck": "1 Dec 2026",
                "src": "the park is free; the rebuilt Hishi-yagura and Gojikken-nagaya 320 yen (6 to 17: 100), or 500 yen with Kenrokuen (Ishikawa Prefecture)", "x": "the top of the range adds the paid buildings"},
        "xhc": {"t": "Higashi Chaya district", "a": [0, 500], "tn": [0, 300], "c": [0, 300], "i": [0, 0], "g": "/blog/kanazawa-station-guide", "gn": "Kanazawa guide", "ck": "1 Dec 2026",
                "src": "the old geisha district is free to walk; the Shima tea house, an Important Cultural Property, 500 yen (16 and under 300), tea extra (Kanazawa City Tourism Association)", "x": "the top of the range adds the Shima tea house"},
        "xdn": {"t": "Fukui Dinosaur Museum day trip", "a": [3240, 3240], "tn": [2740, 3040], "c": [1920, 1920], "i": [0, 0], "g": "/blog/fukui-dinosaur-museum", "gn": "Dinosaur Museum guide", "ck": "2 Dec 2026",
                "src": "museum: adults 1,000 yen, high school 800, primary and junior high 500, preschool free (Fukui Prefectural Dinosaur Museum); Echizen Railway Fukui to Katsuyama 820 yen each way (child 410) (Echizen Railway); museum bus from Katsuyama 300 yen each way (the museum)", "x": "the bus is counted at 300 yen for everyone, as no child fare is given; the Shinkansen Kanazawa to Fukui is not counted", "mi": "Shinkansen Kanazawa to Fukui and back"},
        "xto": {"t": "Takayama old town and morning markets", "free": 1, "g": "/blog/takayama-station-guide", "gn": "Takayama guide", "ck": "1 Dec 2026",
                "src": "the Sanmachi old streets and the two morning markets (Miyagawa and Jinya-mae) are free; the markets run from 7:00 (8:00 in winter) to noon, all year (Takayama City, hida.jp)"},
        "xyk": {"t": "Festival Floats Exhibition Hall, Takayama", "a": [1000, 1000], "tn": [500, 600], "c": [500, 500], "i": [0, 0], "g": "/blog/takayama-station-guide", "gn": "Takayama guide", "ck": "1 Dec 2026",
                "src": "Takayama Festival Floats Exhibition Hall (Yatai Kaikan): adults 1,000 yen, high school 600, primary and junior high 500 (Sakurayama Hachimangu)", "x": "no price is given for under-6s, so they are not counted"},
        "xal": {"t": "Tateyama Kurobe Alpine Route", "a": [10940, 10940], "tn": [10940, 10940], "c": [5480, 5480], "i": [0, 0], "q": "tateyama kurobe alpine route", "g": "/blog/tateyama-kurobe-alpine-route", "gn": "Alpine Route guide", "ck": "2 Dec 2026",
                "src": "Tateyama Station to Ogizawa, one way, adult 10,940 yen, child 5,480 (2026 season fares; 2027 fares not announced yet) (Tateyama Kurobe Alpine Route)", "x": "open 15 April to 30 November 2027; the trains to Tateyama and from Ogizawa are not counted"},
        # 3 Dec 2026: Hiroshima, from hiroshima-castle-shukkeien-sources.md (the castle's and the garden's own sites).
        "xhj": {"t": "Hiroshima Castle grounds and Ninomaru", "free": 1, "g": "/blog/hiroshima-station-guide", "gn": "Hiroshima guide", "ck": "3 Dec 2026",
                "src": "the park and the restored Ninomaru buildings are free; the main keep closed in March 2026 and can be seen from outside only (Hiroshima Castle)"},
        "xsk": {"t": "Shukkeien garden, Hiroshima", "a": [350, 350], "tn": [0, 0], "c": [0, 0], "i": [0, 0], "g": "/blog/hiroshima-station-guide", "gn": "Hiroshima guide", "ck": "3 Dec 2026",
                "src": "Shukkeien: general 350 yen, university students 150, high school age and younger free, 65 and over free with proof of age (Shukkeien)"},
    },
    "sightsChecked": "2 Dec 2026",
    "kenrokuen": {"a": 320, "c": 100, "src": "Kenrokuen Garden: 18 and over 320 yen, 6 to 17 100 yen, 65 and over free with an official ID (Ishikawa Prefecture)", "checked": "1 Dec 2026"},
    "jinya": {"a": 500, "src": "Takayama Jinya: 500 yen, 18 and under free; closed 29 Dec to 3 Jan (Gifu Prefecture, fee since 1 April 2026)", "checked": "1 Dec 2026"},
    "hidanosato": {"a": 700, "c": 200, "src": "Hida no Sato (Hida Folk Village): adults 700 yen, primary and junior high pupils 200 yen (teens are counted at the adult price); open every day, about 10 minutes by the Sarubobo bus. Nohi's set ticket with the bus both ways is 1,000 yen", "checked": "1 Dec 2026"},
    # ---- Nagoya (2 Dec 2026). Every figure from docs/research/nagoya-sources.md, read 2 Dec 2026 from official pages.
    # The Japan Rail Pass: Hikari and Kodama yes, Nozomi only with the NOZOMI MIZUHO ticket (Tokyo - Nagoya 4,180 yen; no
    # child price in the note). No regular Tokyo - Nagoya fare is in the note, so without a pass the trip is "not priced yet".
    "ngRail": {"nm": 4180, "src": "the NOZOMI MIZUHO ticket for pass holders, 4,180 yen per ride between Tokyo and Nagoya, the same for every seat, bought before each ride, from one month ahead (japanrailpass.net)", "time": "about 1 h 35 from Tokyo by Nozomi (1 h 47 by Hikari), about 35 minutes to Kyoto", "checked": "2 Dec 2026"},
    # Ghibli Park day passes (overseas purchase), [weekday, weekend and holiday]: adults (13 and over) and children 4-12;
    # 0-3 free. Our teens (12-17) are counted at the adult price; little ones (under 6) from free to the child price.
    # LEGOLAND Japan (2 Dec 2026): the online 1-day price "from" its own ticket page (read from the owner's screenshots,
    # because legoland.jp blocks the sandbox), the seasonal top of the range from the Nagoya Convention & Visitors Bureau
    "legoland": {"a": [4900, 7800], "c": [3700, 5200], "src": "LEGOLAND Japan online 1-day ticket: from 4,900 yen for 19 and over and from 3,700 yen for 3 to 18, changing with the date (LEGOLAND Japan ticket page); up to 7,800 and 5,200 yen in the busiest season (Nagoya Convention & Visitors Bureau); with SEA LIFE Nagoya it costs 800 yen more", "checked": "2 Dec 2026"},
    "ghibliPark": {"p": {"a": [7300, 7800], "c": [3650, 3900], "t": "Ghibli Park O-Sanpo Day Pass Premium (all five areas and their buildings), overseas purchase: adults 7,300 yen on weekdays, 7,800 yen at weekends and on holidays; children 4 to 12 3,650 / 3,900 yen"},
                   "s": {"a": [3300, 3800], "c": [1650, 1900], "t": "Ghibli Park O-Sanpo Day Pass Standard (the Grand Warehouse, Mononoke Village and the Valley of Witches), overseas purchase: adults 3,300 yen on weekdays, 3,800 yen at weekends and on holidays; children 4 to 12 1,650 / 1,900 yen"},
                   "src": "0 to 3 free; a service charge will be applied when tickets are issued. Teens are counted at the adult price (12-year-olds pay the child price)",
                   "buy": "Advance reservation only, for a set date: no tickets are sold at the park. Day passes go on sale two months ahead, on the 10th at 2 p.m. Japan time, through the park's own Tickets (Overseas Purchase) page. Closed on most Tuesdays and over New Year: check the park's calendar",
                   "checked": "2 Dec 2026"},
    # Nagoya Castle: 1,000 yen for adults from 1 Oct 2026, junior high and younger free. Our teens (12-17) span junior and
    # senior high, so they are counted free at the bottom of the range and at the adult price at the top.
    "ngCastle": {"a": 1000, "src": "Nagoya Castle: adults 1,000 yen from 1 October 2026 (was 500), junior high and younger free; the Hommaru Palace is included. The main keep is closed (a wooden rebuild is in progress; no reopening date). Open 9:00 to 16:30, last entry 16:00; closed 29 December to 1 January (Nagoya City)", "checked": "2 Dec 2026"},
    # SCMAGLEV and Railway Park (JR Central): adults 1,200, school children 500, children 3 and over 200.
    "scmaglev": {"a": 1200, "s": 500, "c": 200, "src": "SCMAGLEV and Railway Park: adults 1,200 yen, school children 500 yen (teens and children counted here), children 3 and over 200 yen; the Shinkansen driving simulator is 500 yen more. Closed on Tuesdays and 28 December to 1 January; about 24 minutes from Nagoya on the Aonami line (JR Central)", "checked": "2 Dec 2026"},
    # Hakuba Valley All-Mountain Pass 2026/27 (the ten resorts' joint price), 1 to 10 days, [adult 13+, child 6-12].
    "hakubaLift": {"a": [11100, 21800, 32200, 42800, 53400, 63900, 74500, 85100, 95500, 106100], "c": [6400, 12500, 18100, 23900, 29700, 35900, 41700, 47600, 52900, 58800],
                   "src": "Hakuba Valley All-Mountain Pass, the lift operators' own 2026/27 price for all ten resorts: adults 13 and over (teens counted at the adult price), children 6 to 12, under 6 free; it also covers the valley shuttle buses on the days you ski. Not valid for night skiing", "checked": "1 Dec 2026"},
    "ghibli": {"a": 1000, "t": 700, "c": 400, "i": 100, "src": "Ghibli Museum, Mitaka: 19 and over 1,000 yen, 13 to 18 700 yen, 7 to 12 400 yen, 4 to 6 100 yen, 3 and under free; advance reservation only", "url": "https://www.ghibli-museum.jp/en/", "checked": "28 Nov 2026"},
    # Toyota Rent a Car English price list (owner's screenshots, 28 Nov 2026; in JPY, 10% tax included; the special-period, holiday and season rows shown).
    # Compact C1 (Yaris, Vitz, Roomy): up to 24 hours 13,200-14,410, each extra 24 hours 11,660-12,650. C2 (Corolla, Aqua, Yaris): 16,500-17,930, extra 13,970-15,180.
    # Rental car classes: the lowest and highest 8-day totals (US$) seen per class on our car rental partner's own search,
    # Narita pick-up, searched 29 Nov 2026 (owner's screenshots; Black Friday deals included). Per day = total / 8.
    "carhire": {"src": "prices found on our car rental partner's search for an 8-day rental from Narita, 29 Nov 2026, that week's deals included; they change with dates and season", "checked": "29 Nov 2026",
                "classes": [["compact", "Compact", 242.71, 244.84, 4], ["estate", "Estate / large car", 395.60, 395.60, 4], ["suv", "SUV", 417.45, 612.92, 4],
                            ["van", "Minivan (6 to 7 seats)", 422.97, 778.82, 6], ["premium", "Premium van (7 seats)", 809.43, 809.43, 6]]},
    # The airport-transfer partner's booking page (owner's screenshots, 28 Nov 2026), quoted for Mon 30 Nov 12:00, 4 people and 4 bags, taxes and fees included:
    # Narita to Tokyo Station, sedan, EUR 112; Haneda to Tokyo Station, sedan, EUR 87; Kansai to Osaka Station, minivan, EUR 155. Converted at eurJpy.
    "pickup": {"narita": 112, "haneda": 87, "kansai": 155, "src": "the transfer booking site's price for one vehicle with 4 people and 4 bags (Narita and Haneda to Tokyo Station, Kansai to Osaka Station), taxes and fees included; the price depends on the time and your hotel", "checked": "28 Nov 2026"},
    "teamlab": {"lo": 3400, "hi": 4900, "src": "teamLab Planets: a rough guide, about the same as Sanrio Puroland (owner, 28 Nov 2026); the official price is not checked yet, so check it before you book", "checked": "28 Nov 2026"},
    "uenozoo": {"a": 600, "src": "Ueno Zoo: general 600 yen, junior high 200 yen, free up to 6th grade", "url": "https://www.tokyo-zoo.net/english/ueno/", "checked": "27 Nov 2026"},
    "shinkansen": {"a": 13970, "c": 6980, "src": "Smart EX Service, Nozomi, reserved seat, normal season (off-peak 200 yen less, busiest 400 yen more; children half that)", "url": "https://smart-ex.jp/en/", "checked": "27 Nov 2026"},
    "shinkansenOsaka": {"a": 14520, "c": 7250},
    # 3 Dec 2026: every leg between Tokyo, Nagoya, Kyoto, Shin-Osaka, Hiroshima and Hakata, from the Smart EX Service
    # fare table PDF (reserved seat, Nozomi and Mizuho, normal season, one way; "2025年4月1日時点"), see japan-prices-sources.md
    "shinNet": {"f": {"TN": [11100, 5550], "TK": [13970, 6980], "TO": [14520, 7250], "TH": [19560, 9780], "TF": [23610, 11800],
                      "NK": [5710, 2850], "NO": [6480, 3230], "NH": [14610, 7300], "NF": [19110, 9550],
                      "KH": [11740, 5870], "KF": [16580, 8280], "OH": [10750, 5370], "OF": [15820, 7900], "HF": [9430, 4710]},
                "n": {"T": "Tokyo", "N": "Nagoya", "K": "Kyoto", "O": "Shin-Osaka", "H": "Hiroshima", "F": "Hakata"},
                "src": "Smart EX Service fare table: Nozomi and Mizuho, reserved seat, normal season, one way (table as of 1 April 2025, for bookings until 30 June 2027); off-peak 200 yen less, busy 200 yen more, busiest 400 yen more; children about half",
                "checked": "3 Dec 2026"},
    # Kanazawa (nkz) and Takayama (nty) use the Hiroshima ranges (which are Osaka's and Fukuoka's), Hakuba (nhk) the
    # Hokkaido ranges: copied from comparable cities, as Hiroshima was (1 Dec 2026); no hotel prices were checked for them.
    # Nagoya (nng, 2 Dec 2026) uses Osaka's ranges (a big city on the Shinkansen, like Osaka); no Nagoya hotel prices were checked.
    "hotelStyles": {
        "budget": {"name": "Budget", "desc": "business hotels and simple twin rooms", "by": {"nt": [10000, 18000], "nk": [9000, 16000], "no": [8000, 14000], "nh": [7000, 12000], "nf": [8000, 14000], "nhr": [8000, 14000], "nkz": [8000, 14000], "nng": [8000, 14000], "nty": [8000, 14000], "nhk": [7000, 12000]}},
        "mid": {"name": "Mid-range", "desc": "3-star and good business hotels", "by": {"nt": [18000, 35000], "nk": [16000, 30000], "no": [14000, 25000], "nh": [12000, 22000], "nf": [14000, 25000], "nhr": [14000, 25000], "nkz": [14000, 25000], "nng": [14000, 25000], "nty": [14000, 25000], "nhk": [12000, 22000]}},
        "upscale": {"name": "Upscale", "desc": "4-star hotels, including the Disney partner hotels", "by": {"nt": [35000, 70000], "nk": [30000, 60000], "no": [25000, 50000], "nh": [22000, 45000], "nf": [25000, 50000], "nhr": [25000, 50000], "nkz": [25000, 50000], "nng": [25000, 50000], "nty": [25000, 50000], "nhk": [22000, 45000]}},
        "luxury": {"name": "Luxury", "desc": "5-star hotels and top ryokan", "by": {"nt": [80000, 150000], "nk": [70000, 130000], "no": [60000, 110000], "nh": [50000, 100000], "nf": [60000, 110000], "nhr": [60000, 110000], "nkz": [60000, 110000], "nng": [60000, 110000], "nty": [60000, 110000], "nhk": [50000, 100000]}}},
    "foodStyles": {
        "budget": {"name": "Budget", "desc": "convenience stores, bakeries and casual chains (ramen, curry, gyudon)", "lo": 3000, "hi": 5000},
        "mid": {"name": "Mid-range", "desc": "a cafe lunch and an izakaya or family restaurant dinner", "lo": 5000, "hi": 9000},
        "treat": {"name": "Treat yourself", "desc": "sit-down sushi, wagyu or kaiseki dinners", "lo": 12000, "hi": 20000}},
    "styleNote": "a rough guide (November 2026); prices rise in cherry blossom season, Golden Week, New Year and ski season",
    "foodNote": "a rough guide (November 2026)",
    "areaNames": {"nt": "Tokyo", "nk": "Kyoto", "no": "Osaka", "nh": "Hokkaido", "nf": "Fukuoka", "nhr": "Hiroshima", "nng": "Nagoya", "nkz": "Kanazawa", "nty": "Takayama", "nhk": "Hakuba"},
    # Partner prices in US dollars, as the site already shows them (28 Nov 2026): the Japan eSIM plan tiles on the
    # Japan guides, and SafetyWing's own "from around $2 a day for travelers under 40 (roughly $56-63 per 4 weeks)".
    # Converted at a round rate so the total stays in yen; the line says so. Update usdJpy if the yen moves a lot.
    "usdJpy": 155,
    "eurJpy": 170,
    "inrJpy": 1.8,   # rough, stated on the page; update with usdJpy
    # Pesos and rupiah (11 Dec 2026, B181) for the Meta ad readers in the Philippines and Indonesia: round rates crossed
    # from usdJpy (about 58 pesos and 16,400 rupiah to the dollar), stated on the page; update with usdJpy.
    "phpJpy": 2.7,
    "idrPerJpy": 106,
    "esim": {"plans": [[3, 1, 4.0], [7, 3, 8.0], [15, 5, 10.5]], "src": "our Japan eSIM partner's plans as listed on our Japan guides"},
    "swReward": "Code PACKSMART26: 8 weeks of electronics theft cover free with a new Essential plan. Enter it via a pink camera on the Nomad Insurance page before signing up. New members only; it then renews as a paid add-on.",   # SafetyWing's reward code, same as tools/w88 and api/_offers.js
    "insurance": {"lo": 2.0, "hi": 2.25, "src": "SafetyWing: from around US$2 a day under 40; rises with age"},
    "tax": {"each": 3000, "src": "JNTO: International Tourist Tax", "url": "https://www.japan.travel/en/plan/international-tourist-tax/"},
}
# Ways to find what we do not price. Partner links carry the page's own Sub IDs (budget-esim, budget-transfer).
LINKS = {
    "parks": ["Compare Tokyo Disney and theme park tickets", "https://www.getyourguide.com/s/?q=tokyo%20disney%20tickets&partner_id=D7IXONS&cmp=ps-budget-disney", True],
    "sanrio": ["Sanrio Puroland tickets", "https://www.getyourguide.com/s/?q=sanrio%20puroland&partner_id=D7IXONS&cmp=ps-budget-sanrio", True],
    "subway": ["Tokyo Subway Ticket", "https://www.getyourguide.com/s/?q=tokyo%20subway%20ticket&partner_id=D7IXONS&cmp=ps-budget-subway", True],
    "shinkansen": ["Book Shinkansen tickets online", "https://www.japan-bullettrain.com/?via=packsmart", True],
    "transfer": ["Book a private airport transfer", "https://tpo.lu/hPV4u7AE", True],
    "tours": ["Compare guided multi-day Japan tours", "https://www.tourradar.com/d/japan?utm_source=partner-traveller-1471305&utm_medium=ambassador&utm_campaign=budget-tours", True],
    "tours_family": ["Compare family-friendly multi-day Japan tours", "https://www.tourradar.com/srp/d-japan?age_range=13-17%2C7-12&adults=2&children=2&utm_source=partner-traveller-1471305&utm_medium=ambassador&utm_campaign=family-tours", True],
    "esim": ["See eSIM data plans for Japan", "https://airalo.tpo.lu/u2N5qgJl", True],
    "flights": ["Search flights", "https://tp.media/r?campaign_id=111&marker=711400&p=4136&trs=508747&sub_id=budget-flights&u=https%3A%2F%2Fwww.kiwi.com%2Fen%2F", True],   # Kiwi.com flights through Travelpayouts (17 Dec 2026, B334, D87)
    "cars": ["Compare rental car prices", "https://discovercars.tpo.lu/boS5HCXO", True],   # the rental car partner's Travelpayouts link (owner, 29 Nov 2026)
    "hotels": ["Compare hotel prices", "https://www.trip.com/t/EcsTc1Ml6U2", True],   # the Japan hotel link already on the Japan articles (D46 keeps it for hotels); fallback
    "hotels_nt": ["Hotels in Tokyo", "https://www.trip.com/t/e4IyfbKsLX2", True],   # trip_sub1 budget-hotels-tokyo (owner, 28 Nov 2026)
    "hotels_nk": ["Hotels in Kyoto", "https://www.trip.com/t/4JsycAMsLX2", True],   # trip_sub1 budget-hotels-kyoto (owner, 28 Nov 2026)
    "hotels_no": ["Hotels in Osaka", "https://www.trip.com/t/1OsGXPLsLX2", True],   # trip_sub1 budget-hotels-osaka (owner, 28 Nov 2026)
    "hotels_nf": ["Hotels in Fukuoka", "https://www.trip.com/t/3hasj7GSNX2", True],
    "hotels_nhr": ["Hotels in Hiroshima", "https://www.trip.com/t/fTed7Og2OX2", True],   # trip_sub1 budget-hotels-hiroshima (owner, 1 Dec 2026)   # trip.com tracked link for Fukuoka (owner, 30 Nov 2026)
    "hotels_nh": ["Hotels in Sapporo", "https://www.trip.com/t/Fs5qalMsLX2", True],   # trip_sub1 budget-hotels-sapporo (owner, 28 Nov 2026)
    "jrpass": ["Japan Rail Pass", "https://www.getyourguide.com/s/?q=japan%20rail%20pass&partner_id=D7IXONS&cmp=ps-budget-jrpass", True],
    "insurance": ["Get a travel medical insurance quote", "https://safetywing.com/nomad-insurance?referenceID=26492686&campaign=ari---website---trip-planner---dec-2026&utm_campaign=ari---website---trip-planner---dec-2026&utm_source=26492686&utm_medium=Ambassador", True],   # the planner's own campaign (owner created it 1 Dec 2026)
}

PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Japan Trip Cost Calculator: Trains, Disney, Taxis and More | PackSmart</title>
<meta name="description" content="Work out what your Japan trip costs: airport trains, city transport, taxis, rail passes and the departure tax from official prices, plus your own hotel and flights.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="PackSmart">
<meta property="og:title" content="Japan Trip Cost Calculator">
<meta property="og:description" content="What will your Japan trip cost? Airport trains, day passes, the Shinkansen, taxis, Disney and the departure tax from official prices, plus your own hotel and flights.">
<meta property="og:url" content="https://www.packsmartapp.com/japan-budget">
<meta property="og:image" content="https://www.packsmartapp.com/og-default.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://www.packsmartapp.com/og-default.png">
<link rel="canonical" href="https://www.packsmartapp.com/japan-budget">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@500;600;700;800&display=swap" rel="stylesheet">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-0C4Z7VVGPE"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag("js",new Date());gtag("config","G-0C4Z7VVGPE");</script>
<style>
:root{--primary:#00C9A7;--accent:#E94560;--dark:#0f0f23;--ink:#2b3242;--muted:#5a6378;--line:#d9f0ea}
*{box-sizing:border-box}
body{margin:0;font-family:'Nunito',sans-serif;background:#f4faf8;color:var(--ink);-webkit-text-size-adjust:100%}
a{color:#0a8f78}
.top{background:linear-gradient(135deg,#0f0f23,#1a1a3e);color:#fff;padding:14px 16px 18px}
.top a{color:#bfeee4;text-decoration:none;font-size:.85rem;font-weight:700}
.top h1{margin:8px 0 4px;font-size:1.35rem;line-height:1.25}
.top h1 span{color:var(--primary)}
.top p{margin:0;color:#cfd6e6;font-size:.9rem;line-height:1.45}
main{max-width:640px;margin:0 auto;padding:4px 16px 60px}
.card{background:#fff;border:1.5px solid var(--line);border-radius:18px;padding:16px;margin:16px 0 0}
.card h2{margin:0 0 4px;font-size:1.05rem;color:var(--dark)}
.card .h{margin:0 0 12px;font-size:.85rem;color:var(--muted)}
.row{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:8px 0;border-top:1px solid #eef3f2}
.row:first-of-type{border-top:0}
.row label{font-size:.92rem;font-weight:700;color:var(--dark)}
.row.stack{flex-direction:column;align-items:stretch;gap:6px}.row.stack select{max-width:100%;width:100%}
.row label small{display:block;font-weight:500;font-size:.76rem;color:var(--muted)}
.step{display:flex;align-items:center;gap:6px}
.step button{width:36px;height:36px;border-radius:12px;border:1.5px solid var(--line);background:#f4faf8;font:inherit;font-size:1.2rem;font-weight:700;color:var(--dark);cursor:pointer}
.step output{min-width:28px;text-align:center;font-weight:700;font-size:1.05rem}
select,input[type=number]{font:inherit;font-size:.92rem;border:1.5px solid var(--line);border-radius:12px;padding:8px 10px;background:#fff;color:var(--dark);max-width:58%}
input[type=number]{width:130px}
.res{background:var(--dark);color:#fff;border:0}
.res h2{color:#fff}
.tot{display:flex;align-items:baseline;justify-content:space-between;gap:10px;margin:4px 0 2px}
.tot b{font-size:1.9rem;color:var(--primary)}
.tot span{font-size:.85rem;color:#bfc6d6}
.pp{font-size:.85rem;color:#bfc6d6;margin:0 0 12px}
.ln{display:flex;justify-content:space-between;gap:12px;padding:9px 0;border-top:1px solid rgba(255,255,255,.1);font-size:.9rem}
.ln .l{min-width:0}
.ln .l small{display:block;color:#9aa5b5;font-size:.74rem;margin-top:2px;line-height:1.35}
.ln .l small a{color:#7fe6d3}
.ln .v{flex:0 0 auto;font-weight:700;text-align:right}
.grp{margin:14px 0 2px;font-size:.72rem;letter-spacing:.8px;text-transform:uppercase;font-weight:700;color:#7fe6d3}
.np{color:#ffb3c0;font-weight:700}
.go{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:8px 0 0;padding:11px 13px;border-radius:14px;background:#fff;border:1.5px solid #e3e8ec;color:var(--dark);text-decoration:none;font-weight:700;font-size:.9rem}
.go small{flex:0 0 auto;font-weight:500;font-size:.72rem;color:#8a93a6}
.next{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:18px 0 2px;padding:14px 16px;border-radius:16px;background:linear-gradient(135deg,#E94560,#ff6b85);color:#fff;text-decoration:none;font-weight:700;font-size:.98rem}.next i{font-style:normal;font-size:1.3rem}
.two{display:grid;gap:8px;margin:6px 0 2px}.two>div{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:14px;padding:12px 13px}
.row[hidden],.hint[hidden]{display:none}
.hint{margin:2px 0 8px;font-size:.84rem;line-height:1.45;color:var(--muted)}.hint a{font-weight:700}.hint b{color:var(--dark)}
.ln .v{max-width:50%}.bkl{display:block;width:fit-content;margin:6px 0 0 auto;text-align:right;font-size:.8rem;font-weight:700;color:#7fe6d3;text-decoration:underline;text-underline-offset:2px}.ln .l .bkl small,.bkl small{font-weight:500;color:#9aa5b5;text-decoration:none;display:inline;margin:0 0 0 4px;font-size:.72rem}
.kinds{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}.kinds button{font:inherit;font-size:.8rem;font-weight:700;padding:9px 2px 7px;border-radius:12px;border:1.5px solid var(--line);background:#fff;color:var(--dark);cursor:pointer;line-height:1.2}.kinds button span{display:block;font-size:1.15rem;margin-bottom:2px}.kinds button[aria-checked=true]{border-color:var(--primary);background:#e6faf5}.kinds button[disabled]{opacity:.35;cursor:default}
#way[hidden]{display:none}
.q{margin:16px 0 2px;font-weight:700;color:var(--dark);font-size:.98rem}.q:first-of-type{margin-top:6px}.q small{display:block;font-weight:500;font-size:.78rem;color:var(--muted)}
.styles{grid-template-columns:repeat(3,1fr);margin-top:8px}.styles button small{display:block;font-weight:500;font-size:.7rem;color:var(--muted);margin-top:2px}
.sec h2{display:flex;justify-content:space-between;align-items:baseline;gap:8px}.sec h2 .sub{font-size:.92rem;color:#0a8f78;white-space:nowrap}
.cost{margin:12px -16px -16px;padding:4px 16px 10px;background:#f4faf8;border-top:1.5px solid var(--line);border-radius:0 0 16px 16px}
.cost:empty{display:none}
.cost .ln{border-top:1px solid #e1efeb;color:var(--dark)}.cost .ln:first-child{border-top:0}
.cost .ln .l small{color:var(--muted)}.cost .bkl{color:#0a8f78}.cost .np{color:#c0293f}
.res .tot b{font-size:2.1rem}
.lab{margin:14px 0 6px;font-weight:700;font-size:.9rem;color:var(--dark)}.lab small{font-weight:500;color:var(--muted);font-size:.74rem}
.chips{display:flex;flex-wrap:wrap;gap:6px}.chips[hidden]{display:none}
.chips button,.tiles button{font:inherit;font-size:.86rem;font-weight:700;padding:8px 12px;border-radius:999px;border:1.5px solid var(--line);background:#fff;color:var(--dark);cursor:pointer;transition:background .15s,border-color .15s,transform .1s}
.chips button:active,.tiles button:active{transform:scale(.95)}
.chips button[aria-pressed=true]{border-color:var(--primary);background:#e6faf5;color:#07624f}
.chips.sm{margin-top:6px}.chips.sm button{font-size:.78rem;padding:6px 10px}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:8px}
.tiles button{border-radius:16px;padding:12px 4px 10px;font-size:.8rem;line-height:1.25}.tiles button span{display:block;font-size:1.6rem;margin-bottom:4px}
.tiles button[aria-pressed=true]{border-color:var(--primary);background:#e6faf5;box-shadow:0 2px 8px rgba(0,201,167,.18)}
.tiles button[disabled]{opacity:.45;cursor:default}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:0 14px}.grid2 .row{border-top:0;padding:6px 0;flex-direction:column;align-items:flex-start;gap:4px}.grid2 .row label{font-size:.88rem}
.grid2 .step button{width:32px;height:32px}.grid2 .step output{min-width:20px}
details.more summary,details.info summary{cursor:pointer;font-size:.8rem;font-weight:700;color:#0a8f78;margin:8px 0 2px}
details.info[hidden]{display:none}
.bd{margin:12px -16px -16px;border-top:1.5px solid var(--line)}
.bd summary{cursor:pointer;list-style:none;padding:10px 16px;font-size:.84rem;font-weight:700;color:#0a8f78;background:#f4faf8;border-radius:0 0 16px 16px}
.bd summary::-webkit-details-marker{display:none}.bd summary::after{content:' ▾'}.bd[open] summary::after{content:' ▴'}.bd[open] summary{border-radius:0}
.bd .cost{margin:0;border-top:0}
.bar.tick b{animation:tick .45s}@keyframes tick{0%{transform:scale(1)}40%{transform:scale(1.12)}100%{transform:scale(1)}}.bar b{display:inline-block}
.hrow{display:flex;justify-content:space-between;align-items:center}.reset{font:inherit;font-size:.78rem;font-weight:700;color:#c0293f;background:#fff0f3;border:1.5px solid #ffd1da;border-radius:999px;padding:6px 10px;cursor:pointer}
.menu{padding-top:12px}
.mtabs{display:flex;gap:8px;overflow-x:auto;margin:0 -16px 12px;padding:2px 16px 6px;scrollbar-width:none}.mtabs::-webkit-scrollbar{display:none}
.mtabs button{flex:0 0 auto;font:inherit;font-weight:800;font-size:.86rem;padding:9px 14px;border-radius:14px;border:1.5px solid var(--line);background:#fff;color:var(--dark);cursor:pointer}
.mtabs button[aria-selected=true]{background:#ffd166;border-color:#ffd166;box-shadow:0 3px 0 #e0a800}
.mhead{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.mhead h2{margin:0;font-size:1.25rem;font-weight:800}
.mcount{font-size:.74rem;font-weight:800;background:#fff3c4;color:#6b4e00;border-radius:999px;padding:3px 9px}
.items{display:grid;grid-template-columns:1fr;gap:12px;margin-top:10px}@media(min-width:620px){.items{grid-template-columns:1fr 1fr}}
.it{display:flex;flex-direction:column;border:1.5px solid #eef2f1;border-radius:20px;padding:14px 14px 0;background:#fff;box-shadow:0 4px 16px rgba(15,15,35,.05);transition:border-color .15s,box-shadow .15s}
.it.on{border-color:var(--primary);box-shadow:0 6px 18px rgba(0,201,167,.18)}
.it .tags{display:flex;flex-wrap:wrap;gap:5px;align-items:flex-start}.it .tags span{font-size:.7rem;font-weight:800;padding:3px 8px;border-radius:999px;border:1px solid #e3ecea;background:#fff;color:var(--muted)}
.it .tags .fav{margin-left:auto;background:#fff3c4;border-color:#fff3c4;color:#6b4e00}
.it .art{width:96px;height:96px;margin:10px auto 8px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:3rem}
.it h3{margin:0;font-size:1.12rem;font-weight:800;line-height:1.2;color:var(--dark)}.it p{margin:4px 0 12px;font-size:.86rem;color:var(--muted);line-height:1.4;flex:1}
.it .foot{display:flex;align-items:center;justify-content:space-between;gap:10px;border-top:1px solid #f0f3f2;margin:0 -14px;padding:12px 14px 14px}
.it .pr{font-weight:800;font-size:1.2rem;color:var(--dark);line-height:1.15}.it .pr small{display:block;font-size:.66rem;font-weight:800;letter-spacing:.6px;text-transform:uppercase;color:#8a93a6;margin-bottom:2px}.it .pr i{display:block;font-style:normal;font-weight:600;font-size:.72rem;color:var(--muted)}
.it .add{flex:0 0 auto;font:inherit;font-weight:800;font-size:.92rem;border:0;border-radius:14px;padding:11px 14px;background:#ffd166;color:#3a2a00;cursor:pointer;box-shadow:0 3px 0 #e0a800;white-space:nowrap}
.it .add.rm{background:#e6faf5;color:#07624f;box-shadow:none;border:1.5px solid var(--primary)}
.it .qty{flex:0 0 auto;display:flex;align-items:center;gap:6px;border:1.5px solid #ffd166;border-radius:14px;background:#fff8e1;padding:4px}
.it .qty button{width:34px;height:34px;border:0;border-radius:10px;font:inherit;font-size:1.15rem;font-weight:800;cursor:pointer;background:#fff;color:#c0293f}.it .qty button+b+button{background:var(--primary);color:#fff}
.it .qty b{font-size:.88rem;min-width:52px;text-align:center}
.bar.tray{left:0;right:0;bottom:0;transform:none;max-width:none;border-radius:18px 18px 0 0;padding:10px 12px calc(10px + env(safe-area-inset-bottom));gap:10px;white-space:normal}
.tbadge{position:relative;font-size:1.6rem;line-height:1;margin-right:6px}.tbadge i{position:absolute;top:-6px;right:-8px;font-style:normal;font-size:.68rem;font-weight:800;background:var(--accent);color:#fff;border-radius:999px;min-width:18px;height:18px;display:flex;align-items:center;justify-content:center;padding:0 4px}
.tmid{flex:1;min-width:0}.tt{display:block;color:#ffd166;font-size:.9rem}.tchips{display:flex;gap:4px;overflow:hidden;white-space:nowrap;mask-image:linear-gradient(90deg,#000 80%,transparent)}.tchips span{font-size:.68rem;background:rgba(255,255,255,.1);border-radius:999px;padding:2px 7px}
.ttot{text-align:right}.ttot small{display:block;font-size:.62rem;color:#bfc6d6;text-transform:uppercase;letter-spacing:.5px}.ttot b{font-size:1rem}
.tgo{background:var(--primary);color:#0f0f23;font-weight:800;text-decoration:none;border-radius:12px;padding:10px 11px;font-size:.84rem;white-space:nowrap}
main{padding-bottom:110px}
body{background:#fffbf0}
.top.toy{position:sticky;top:0;z-index:15;background:#fff;color:var(--dark);padding:10px 16px 12px;border-bottom:3px solid #ffe7a3;box-shadow:0 4px 14px rgba(15,15,35,.05)}
.top.toy .back{color:#0a8f78;font-size:.78rem}
.brand{display:flex;align-items:center;gap:12px;margin:4px 0 10px}.logo{width:48px;height:48px;border-radius:14px;background:#ffd166;padding:6px;box-shadow:0 3px 0 #e0a800;flex:0 0 auto}
.top.toy h1{margin:0;font-size:1.45rem;font-weight:800;letter-spacing:-.5px;color:#1f2937}.top.toy h1 span{color:#f2a900}.top.toy p{margin:0;color:var(--muted);font-size:.84rem}
.ctrls{display:flex;gap:8px;flex-wrap:wrap;align-items:stretch}
.seg{display:flex;gap:4px;padding:4px;border:2px solid #ffe08a;background:#fff8e1;border-radius:16px}
.seg button{font:inherit;font-weight:800;font-size:.84rem;border:0;background:transparent;border-radius:12px;padding:8px 10px;color:#4b5563;cursor:pointer;white-space:nowrap}.seg button span{margin-right:4px}
.seg button[aria-checked=true]{background:#ffd166;color:#1f2937;box-shadow:0 2px 0 #e0a800}
.easy{display:flex;align-items:center;gap:8px;font:inherit;text-align:left;border:2px solid #9be7d3;background:#f0fcf8;border-radius:16px;padding:5px 12px 5px 8px;cursor:pointer}.easy .ei{width:30px;height:30px}
.easy small{display:block;font-size:.62rem;font-weight:800;letter-spacing:.8px;text-transform:uppercase;color:#0a8f78}.easy b{font-size:.84rem;color:#1f2937}
.easy[aria-pressed=false]{border-color:#e5e7eb;background:#f9fafb}.easy[aria-pressed=false] small{color:#9ca3af}
.reset{font:inherit;font-size:.84rem;font-weight:800;color:#c0293f;background:#fff0f3;border:2px solid #ffd1da;border-radius:16px;padding:8px 12px;cursor:pointer}
.card{border:0;box-shadow:0 6px 20px rgba(15,15,35,.06);border-radius:22px}
.card h2{font-weight:800;letter-spacing:-.3px;font-size:1.15rem}
.it{border:2px solid transparent;box-shadow:0 6px 18px rgba(15,15,35,.07)}.it.on{border-color:#ffd166;box-shadow:0 0 0 3px #fff3c4,0 6px 18px rgba(15,15,35,.07)}
.it .art{padding:14px}.it h3{font-size:1.2rem;letter-spacing:-.3px}
.it .tags span.t0{border-color:#bfe9d9;background:#effbf6;color:#0a7a62}.it .tags span.t1{border-color:#fde7b0;background:#fffaf0;color:#8a5a00}.it .tags span.t2{border-color:#cfe3fb;background:#f2f8ff;color:#2457a6}
.it .pr{font-size:1.35rem;letter-spacing:-.4px}
.mtabs button{border-width:2px;padding:10px 14px}.mtabs button[aria-selected=true]{background:#ffd166;border-color:#f2b300}
.bar.tray{background:#2f3a4f;border-top:3px solid #ffd166;border-radius:22px 22px 0 0;align-items:center}
.tbadge{width:46px;height:46px;border-radius:14px;background:#ffd166;padding:6px;margin-right:4px}.tbadge svg{display:block}
.tth{display:flex;align-items:center;gap:6px}.tt{font-size:1.05rem;font-weight:800;color:#ffd166;white-space:nowrap}.tmode{font-size:.6rem;font-weight:800;letter-spacing:.8px;text-transform:uppercase;background:#47546b;color:#e5e7eb;border-radius:8px;padding:2px 6px}
.tchips{margin-top:4px}.tchips span{display:inline-flex;align-items:center;gap:4px;border:1px solid #5b6880;background:#38445a;color:#fff;font-weight:700;font-size:.68rem;padding:3px 6px 3px 3px;border-radius:10px}
.tchips span i{font-style:normal;width:18px;height:18px;border-radius:50%;background:#fff;display:inline-flex;align-items:center;justify-content:center;font-size:.7rem}.tchips span em{font-style:normal;background:#ffd166;color:#1f2937;border-radius:5px;padding:0 4px;font-size:.62rem}
.ttot small{color:#cbd5e1}.ttot b{font-size:1.1rem;font-weight:800}
.tgo{background:#6ee7b7;color:#0f2f26;border-radius:14px;padding:11px 12px;font-weight:800;box-shadow:0 3px 0 #34b98a}
.bar.tray .tt{color:#ffd166}.bar.tray .ttot b{color:#fff}
@media(max-width:700px){.top.toy{padding:8px 12px 0}.top.toy .back{display:none}.brand{margin:0 0 8px;gap:10px}.logo{width:36px;height:36px;padding:4px;border-radius:11px}.top.toy h1{font-size:1.15rem}.top.toy .brand p{font-size:.74rem}
 .ctrls{flex-wrap:nowrap}.seg{flex:1;justify-content:space-between}.reset{padding:8px 10px;font-size:.78rem}}
@media(max-width:560px){.tchips{display:none}.tbadge{width:40px;height:40px}.ttot b{font-size:1rem;white-space:nowrap}.tgo{padding:10px 10px}.tth{flex-wrap:wrap;gap:2px 6px}}
@media(max-width:400px){.seg button{padding:8px 7px;font-size:.78rem}.seg button span{display:none}.easy{padding:5px 8px}.top.toy h1{font-size:1.25rem}}
h1,h2,h3,.tt,.mtabs button,.add,.tgol,.pr,.seg button,.mcount{font-family:'Fredoka','Nunito',sans-serif}
button,input,select{font-family:inherit}
.pill{display:inline-flex;align-items:center;gap:6px;font:inherit;font-weight:800;font-size:.86rem;border:2px solid #efece4;background:#fff;border-radius:16px;padding:8px 12px;cursor:pointer;color:#1e2433}.pill b{font-weight:800}
.sheet{background:#fff;border:2px solid #ffe7a3;border-radius:18px;padding:6px 14px 12px;margin-top:10px;box-shadow:0 10px 24px rgba(30,36,51,.08)}.sheet[hidden]{display:none}.easy[hidden]{display:none}#kinds[hidden]{display:none}
.done{margin-top:10px;font:inherit;font-weight:800;border:0;border-radius:12px;padding:9px 16px;background:#facc15;color:#1e2433;cursor:pointer;box-shadow:0 3px 0 #d6a50c}
.planner{margin:16px 0 0}
.mtabs{margin:0 -16px 14px;padding:2px 16px 8px}.mtabs button{font-weight:600;font-size:.95rem;padding:10px 14px;border-radius:16px;border:2px solid #efece4;background:#fff}.mtabs button i{font-style:normal;font-size:.7rem;background:#ef4444;color:#fff;border-radius:999px;padding:1px 6px;margin-left:2px}
.mtabs button[aria-selected=true]{background:#facc15;border-color:#f59e0b;box-shadow:0 3px 0 #d6a50c}
.mhead{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.memo{font-size:1.6rem}.mhead h2{font-size:1.6rem;font-weight:700;margin:0;letter-spacing:-.3px}.mcount{background:#fef3c7;color:#92400e;font-weight:600;font-size:.8rem;border-radius:999px;padding:4px 10px}
.msub{margin:4px 0 10px;color:#5a6378;font-size:.92rem}
.filters{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-bottom:12px}.fchips{display:flex;flex-wrap:wrap;gap:6px;background:#fff;border:2px solid #efece4;border-radius:18px;padding:6px}
.fchips button{font:inherit;font-weight:800;font-size:.78rem;border-radius:999px;padding:6px 10px;cursor:pointer;border:2px solid #d1fae5;background:#ecfdf5;color:#047857}
.fchips button[data-fil=rail]{border-color:#fecdd3;background:#fff1f2;color:#be123c}.fchips button[data-fil=nocar]{border-color:#fde68a;background:#fffbeb;color:#92400e}.fchips button[data-fil=budget]{border-color:#bae6fd;background:#f0f9ff;color:#0369a1}
.fchips button[aria-pressed=true]{box-shadow:0 0 0 2px #1e2433}
.rdef{font:inherit;font-weight:800;font-size:.84rem;color:#b45309;background:none;border:0;text-decoration:underline;cursor:pointer}
.extra{background:#fff;border:2px solid #efece4;border-radius:18px;padding:4px 14px 12px;margin-bottom:12px}.extra[hidden]{display:none}.extra .lab:first-child{margin-top:10px}
.items{margin-top:0}@media(min-width:620px){.items{grid-template-columns:1fr 1fr}}@media(min-width:980px){.items{grid-template-columns:1fr 1fr 1fr}}
.it{border:2px solid #efece4;border-radius:22px;box-shadow:0 4px 16px -2px rgba(30,36,51,.05)}.it.on{border-color:#f59e0b;box-shadow:0 8px 24px -4px rgba(245,158,11,.18)}.it.off{opacity:.5}
.it .tags span{font-size:.66rem;font-weight:800;text-transform:uppercase;letter-spacing:.4px;border:0}.it .tags span.tf{background:#fef3c7;color:#92400e}.it .tags span.t0{background:#ecfdf5;color:#047857}.it .tags span.t1{background:#f0f9ff;color:#0369a1}.it .tags span.t2{background:#fff1f2;color:#be123c}
.it .art{width:92px;height:92px;padding:16px}.it h3{font-size:1.15rem;font-weight:700}.it.on h3{color:#d97706}
.it .pr small{font-family:'Nunito',sans-serif;text-transform:uppercase;font-size:.64rem}.it .pr{font-size:1.25rem;font-weight:700}.it .pr em{font-style:normal;font-size:.85rem;color:#5a6378;font-family:'Nunito',sans-serif;font-weight:700}
.it .add{background:#facc15;box-shadow:0 3px 0 #d6a50c;font-weight:600}.it .add[disabled]{cursor:default}.it .add.rm{font-weight:600}
.it .qty{border-color:#f59e0b;background:#fffbeb}.it .qty button{background:#fff}.it .qty button+b+button{background:#facc15;color:#1e2433}
.none{background:#fff;border-radius:18px;padding:16px;color:#5a6378}.none button{font:inherit;font-weight:800;color:#b45309;background:none;border:0;text-decoration:underline;cursor:pointer}
.bar.tray{background:#1e2433;border-top:0;box-shadow:0 -6px 24px -4px rgba(30,36,51,.25);align-items:center;gap:10px}
.tbadge{background:#2a3246;border:2px solid #3a4560}.tt{font-size:1.1rem;font-weight:700}.tmode{background:#2a3246;border:1px solid #3a4560;color:#cbd5e1}
.tsum{font-size:.74rem;color:#cbd5e1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.tgo{display:flex;flex-direction:column;align-items:flex-end;gap:2px;background:#22c55e;color:#06210f;padding:8px 12px;border-radius:16px;box-shadow:0 3px 0 #15803d;text-decoration:none}
.tgo .ttot small{display:block;font-size:.58rem;letter-spacing:.6px;color:#064e2a;text-transform:uppercase;text-align:right;font-family:'Nunito',sans-serif;font-weight:800}.bar.tray .tgo .ttot b{color:#06210f;font-size:1rem;font-family:'Fredoka',sans-serif;white-space:nowrap}
.tgol{font-weight:700;font-size:.86rem;white-space:nowrap}
.tmid{min-width:0}
@media(min-width:700px){.tgo{flex-direction:row;align-items:center;gap:14px;padding:12px 18px}.tgo .ttot b{font-size:1.25rem}.tgol{font-size:1rem}}
.bar.tray{background:#1e2433;border-top:4px solid #facc15;border-radius:0;padding:12px 16px calc(12px + env(safe-area-inset-bottom));gap:12px;align-items:center;box-shadow:0 -6px 24px -4px rgba(30,36,51,.25)}
.bar.tray .tbadge{width:52px;height:52px;border-radius:16px;background:#facc15;border:0;padding:8px;flex:0 0 auto;margin:0}
.bar.tray .tbadge i{top:-7px;right:-7px;background:#ef4444;border:2px solid #fff;min-width:22px;height:22px;font-size:.72rem}
.bar.tray .tt{font-family:'Fredoka',sans-serif;font-size:1.35rem;font-weight:700;color:#facc15;line-height:1}
.bar.tray .tmode{font-family:'Nunito',sans-serif;font-size:.66rem;font-weight:800;letter-spacing:.8px;background:#2a3246;border:0;color:#fde68a;border-radius:8px;padding:3px 8px;white-space:nowrap}
.bar.tray .tsum{font-size:.84rem;font-weight:700;color:#e5e7eb;margin-top:4px}
.bar.tray .ttot{flex:0 0 auto;text-align:right}.bar.tray .ttot small{display:block;font-size:.66rem;font-weight:800;letter-spacing:.8px;color:#cbd5e1;text-transform:uppercase}
.bar.tray .ttot b{font-family:'Fredoka',sans-serif;font-size:1.5rem;font-weight:700;color:#fff;white-space:nowrap;line-height:1.1}
.bar.tray .tgo{flex:0 0 auto;font-family:'Fredoka',sans-serif;font-size:1.05rem;font-weight:700;border:0;border-radius:16px;padding:12px 18px;background:#34d399;color:#1e2433;box-shadow:0 4px 0 #059669;cursor:pointer;white-space:nowrap;display:inline-flex;align-items:center;gap:6px}
@media(max-width:560px){.bar.tray{gap:8px;padding:10px 10px calc(10px + env(safe-area-inset-bottom))}.bar.tray .tbadge{width:42px;height:42px;border-radius:13px;padding:6px}.bar.tray .tt{font-size:1.05rem}.bar.tray .tmode{display:none}
 .bar.tray .tsum{font-size:.7rem}.bar.tray .ttot b{font-size:1.02rem}.bar.tray .ttot small{font-size:.56rem}.bar.tray .tgo{font-size:.9rem;padding:10px 11px}.bar.tray .tgo .long{display:none}.rsum{padding:8px 12px}.rsum div{font-size:.82rem}.rsum .gt{font-size:1.1rem;white-space:nowrap}.rgo{font-size:1.05rem;padding:13px}.rfoot{padding:10px 12px calc(10px + env(safe-area-inset-bottom))}}
@media(max-width:560px){.bar.tray .tgo span[aria-hidden]{display:none}}.bar.tray .tgo{white-space:nowrap;flex-direction:row;align-items:center}
.rsheet{position:fixed;inset:0;z-index:40;background:#fffdf7;display:flex;flex-direction:column}.rsheet[hidden]{display:none}
.rhead{display:flex;align-items:center;gap:12px;background:#1e2433;color:#fff;padding:14px 16px}.rico{width:40px;height:40px;flex:0 0 auto}
.rhead h2{margin:0;font-family:'Fredoka',sans-serif;font-size:1.5rem;color:#facc15;line-height:1.1}.rhead p{margin:2px 0 0;font-weight:700;font-size:.84rem;color:#e5e7eb}
.rx{margin-left:auto;width:46px;height:46px;border-radius:14px;border:2px solid #3a4560;background:transparent;color:#fff;font-size:1.3rem;cursor:pointer}
.rlist{flex:1;overflow-y:auto;padding:14px 16px;display:flex;flex-direction:column;gap:12px;max-width:760px;width:100%;margin:0 auto;box-sizing:border-box}
.rrow{display:flex;align-items:center;gap:12px;background:#fff;border:2px solid #f3f1ea;border-radius:20px;padding:12px;box-shadow:0 2px 10px rgba(30,36,51,.04)}
.rrow .ri{width:56px;height:56px;border-radius:16px;padding:9px;flex:0 0 auto;border:2px solid #fdf3d0}
.rrow .rt{flex:1;min-width:0}.rrow h3{margin:0;font-family:'Fredoka',sans-serif;font-size:1.05rem;color:#1e2433;line-height:1.2}
.rrow .rp{font-family:'Fredoka',sans-serif;font-weight:700;color:#d97706;font-size:1rem}.rrow .rp small{font-family:'Nunito',sans-serif;font-size:.74rem;color:#8a93a6;font-weight:700;margin-left:4px}
.rrow .rs{font-size:.74rem;color:#8a93a6;font-weight:700}
.rq{display:flex;align-items:center;gap:6px;border:2px solid #fde68a;background:#fffbeb;border-radius:16px;padding:4px;flex:0 0 auto}
.rq button{width:36px;height:36px;border:0;border-radius:11px;font:inherit;font-size:1.15rem;font-weight:800;cursor:pointer;background:#fff;color:#ef4444}.rq button.p{background:#34d399;color:#1e2433}.rq b{min-width:22px;text-align:center;font-family:'Fredoka',sans-serif;font-size:1.05rem}
.rrow.rmiss{background:#fffdf7;border-style:dashed;box-shadow:none}.rrow.rmiss h3{color:#5a6378}.rrow.rmiss .ri{opacity:.75}.rch.radd{background:#E94560;border-color:#E94560;color:#fff}
.rchl{color:#0a8f78;font-weight:800;text-decoration:underline;text-underline-offset:2px}
.rch{flex:0 0 auto;font:inherit;font-weight:800;font-size:.8rem;border:2px solid #fde68a;background:#fffbeb;color:#92400e;border-radius:12px;padding:8px 10px;cursor:pointer}
.rfoot{border-top:4px solid #fde68a;background:#fff;padding:14px 16px calc(14px + env(safe-area-inset-bottom))}.rfoot>*{max-width:728px;margin-left:auto;margin-right:auto}
.rsum{background:#fffbeb;border:2px solid #fde68a;border-radius:18px;padding:12px 14px}.rsum div{display:flex;justify-content:space-between;gap:10px;font-weight:700;font-size:.9rem;padding:3px 0}
.rsum .pill{background:#facc15;border:0;border-radius:10px;padding:2px 10px;font-weight:800;font-size:.84rem}.rsum .gt{border-top:1px solid #fde68a;margin-top:6px;padding-top:10px;font-family:'Fredoka',sans-serif;font-size:1.35rem;font-weight:700}
.rgo{display:block;width:100%;margin-top:12px;font-family:'Fredoka',sans-serif;font-size:1.2rem;font-weight:700;border:0;border-radius:18px;padding:15px;background:#34d399;color:#1e2433;box-shadow:0 5px 0 #059669;cursor:pointer}
.card.res{background:#fffdf7;color:#1e2433;padding:0;overflow:hidden;border:2px solid #f3f1ea}
.res .ihead{border-radius:0}.res .ihead h2{font-size:1.35rem}.res .ihead p{font-size:.8rem;line-height:1.35}
.res .grp{margin:16px 16px 6px;color:#92400e;font-size:.74rem}
.res .ln{display:flex;align-items:center;gap:12px;margin:0 12px 10px;background:#fff;border:2px solid #f3f1ea;border-radius:20px;padding:12px;box-shadow:0 2px 10px rgba(30,36,51,.04);color:#1e2433;font-size:.9rem}
.res .ln .li{width:52px;height:52px;border-radius:15px;padding:8px;flex:0 0 auto;border:2px solid #fdf3d0;box-sizing:border-box}
.res .ln .l{flex:1;min-width:0}.res .ln .lt{display:block;font-family:'Fredoka',sans-serif;font-weight:600;font-size:1rem;line-height:1.25}
.res .ln .lp{font-family:'Fredoka',sans-serif;font-weight:700;color:#d97706;font-size:1.02rem;margin-top:2px}.res .ln .lp small{color:#8a93a6}
.res .ln .l small{display:block;color:#8a93a6;font-size:.74rem;font-weight:700;line-height:1.35;margin-top:2px}
.res .ln .lk{flex:0 0 auto;display:flex;flex-direction:column;gap:6px;align-items:flex-end;max-width:42%}
.res .ln .lk .bkl{margin:0;display:block;text-align:center;text-decoration:none;font-family:'Fredoka',sans-serif;font-weight:600;font-size:.84rem;color:#1e2433;background:#fffbeb;border:2px solid #fde68a;border-radius:14px;padding:8px 10px}
.res .ln .lk .bkl:first-child{background:#facc15;border-color:#facc15;box-shadow:0 3px 0 #d6a50c}
.res .np{color:#ef4444}
.res .rsum.total{margin:14px 12px 12px;padding:12px 14px}.res .rsum .soft{color:#8a93a6;font-size:.82rem}
.res .rsum .gt span:last-child{color:#1e2433}
.rsum .tnote{margin:4px 0 8px;font-size:.82rem;line-height:1.45;color:#8a93a6;font-weight:600;text-align:right}.rsum .tnote b{color:#5a6378;white-space:nowrap}
.rsum .tnote.nofly{text-align:left;background:#fff7e6;border:1px solid #fde68a;border-radius:10px;padding:8px 10px;color:#7c4a03;font-size:.86rem}.rsum .tnote.nofly b{color:#7c4a03;white-space:normal}.rsum .tnote.nofly a{color:#0a8f78;font-weight:800;text-decoration:underline}
.res .two{margin:0 12px 14px}.res .two>div{background:#fff;border:2px solid #f3f1ea;color:#1e2433}.res .two span{color:#5a6378}
.res .ln{align-items:flex-start}.res .rsum.total{background:#fffbeb;border-color:#fde68a}.res .rsum .gt{flex-wrap:wrap}.res .ln .lt{overflow-wrap:anywhere}
@media(max-width:560px){.res .ln{flex-wrap:wrap;gap:10px;padding:12px}.res .ln .li{width:44px;height:44px;padding:6px}.res .ln .l{flex:1 1 calc(100% - 60px)}
 .res .ln .lk{max-width:none;flex:1 1 100%;flex-direction:row;padding-left:54px}.res .ln .lk .bkl{flex:1;font-size:.84rem}
 .res .rsum .gt{font-size:1.15rem}}
/* narrow phones: the total moves under its label instead of running off the screen (360px, 3 Dec 2026) */
@media(max-width:400px){.rsum .gt{flex-wrap:wrap;white-space:normal;row-gap:2px}.rsum .gt span:last-child{white-space:nowrap}}
.pill[hidden]{display:none}
.mtabs button{border-radius:999px;padding:10px 16px}.mtabs button[aria-selected=true]{border-color:#2563eb;box-shadow:none}
.mhead .mcount{font-family:'Nunito',sans-serif;font-weight:800}
.fchips{border:0;background:none;padding:0}.fchips button{background:#fff;border:2px solid #efece4;color:#1e2433}.fchips button[aria-pressed=true]{background:#facc15;border-color:#facc15;box-shadow:0 3px 0 #d6a50c}
.panel .phead{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-top:8px}.panel .phead .lab{margin:0;text-transform:uppercase;letter-spacing:.6px;font-size:.8rem;color:#5a6378}.psel{font-weight:800;font-size:.84rem;color:#b45309}
.panel .chips button[aria-pressed=true]{background:#facc15;border-color:#facc15;color:#1e2433}
.it .qty button[disabled]{opacity:.35;cursor:default}
.top.toy .mtabs{margin:10px -16px 0;padding:2px 16px 10px;border-top:1px solid #f3f1ea;padding-top:10px}
@media(max-width:700px){.top.toy .mtabs{margin:8px -12px 0;padding:8px 12px 8px}.top.toy .mtabs button{padding:8px 13px;font-size:.86rem}}
.planner{margin-top:14px}
@media(max-width:700px){.filters{flex-wrap:nowrap;overflow-x:auto;margin:0 -16px 12px;padding:0 16px 4px;scrollbar-width:none}.filters::-webkit-scrollbar{display:none}.fchips{flex-wrap:nowrap}.fchips button,.rdef{white-space:nowrap;flex:0 0 auto}}
.rscroll{flex:1;overflow-y:auto;-webkit-overflow-scrolling:touch}.rscroll .rlist{flex:none;overflow:visible}
.rmore{max-width:760px;margin:0 auto;padding:0 12px 20px;box-sizing:border-box}.rmore .card{margin-top:12px}
@media print{.rsheet{position:static}.rscroll{overflow:visible}.rhead .rx,.rfoot .rgo,.rlist{display:none!important}}
.hrow2{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}.flag{font-size:1.5rem;line-height:1}.brand{margin:0}
.top.toy h1{font-size:1.45rem}.top.toy .brand p{font-size:.84rem}.top.toy .brand p.sr-lead{font-size:.78rem;line-height:1.4;margin-top:3px;opacity:.9}@media(min-width:701px){.top.toy .hrow2{flex-wrap:nowrap}.top.toy .brand{flex:1 1 0;min-width:0}.top.toy .hright{flex:0 0 auto}}
.hright{display:flex;gap:8px;align-items:center}.cur{display:flex;gap:2px;border:1.5px solid #efece4;border-radius:999px;padding:3px;background:#fff}
.cur button{font:inherit;font-weight:800;font-size:.8rem;border:0;background:none;border-radius:999px;padding:6px 10px;cursor:pointer;color:#374151}.cur button[aria-checked=true]{background:#facc15;color:#1e2433}
.top.toy .reset{border-radius:999px;border:1.5px solid #efece4;background:#fff;color:#9a3412;font-size:.84rem;padding:8px 14px}
.prow{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;padding:6px 0}.prow .lab{margin:0;text-transform:uppercase;letter-spacing:.6px;font-size:.78rem;color:#5a6378}
.prow .seg{border-radius:999px;border-width:1.5px;padding:3px}.prow .seg button{border-radius:999px;padding:7px 12px}
.it{border:1.5px solid #f0ece2;border-radius:22px;background:#fff;box-shadow:0 4px 16px -2px rgba(30,36,51,.05);padding:18px 20px 0}
.it.on{background:#fffbeb;border:2px solid #f59e0b;box-shadow:0 8px 24px -4px rgba(245,158,11,.18)}
.it .tags span,.it .tags span.t0,.it .tags span.t1,.it .tags span.t2,.it .tags span.tf{background:#fef3c7;color:#92400e;border:0;font-size:.66rem;letter-spacing:.5px;padding:4px 9px}
.it .tags .fav{margin-left:0}
.it .art{width:84px;height:84px;padding:18px;margin:12px auto 10px}
.it h3{font-size:1.15rem;margin-top:2px}.it.on h3{color:#b45309}.it p{color:#4b5563;font-size:.86rem;margin-bottom:14px}
.it .foot{margin:0 -20px;padding:14px 20px 18px;border-top:1px solid #f3eee2}
.it .pr small{font-size:.62rem;letter-spacing:.7px;color:#6b7280}.it .pr{font-size:1.3rem}
.it .add{border-radius:999px;padding:10px 18px;font-size:.92rem;background:#facc15;box-shadow:none;color:#1e2433}
.it .add.rm{background:#fffbeb;border:2px solid #f59e0b;color:#1e2433}
.it .qty{border-radius:999px;border:2px solid #f59e0b;background:#fffbeb;padding:4px;gap:8px}
.it .qty button{width:32px;height:32px;border-radius:50%;background:#fff;color:#1e2433;box-shadow:0 1px 3px rgba(0,0,0,.08)}.it .qty button+b+button{background:#facc15;color:#1e2433}
.it .qty b{font-family:'Fredoka',sans-serif;font-size:.95rem;min-width:56px}
.mhead h2{font-size:1.6rem}.mhead .mcount{background:#fff;color:#1e2433;border:1.5px solid #e5e7eb;font-size:.82rem;padding:4px 12px}
.bar.tray .tpp{font-family:'Nunito',sans-serif;font-weight:800;font-size:.72rem;letter-spacing:.6px;text-transform:uppercase;background:#facc15;color:#1e2433;border-radius:999px;padding:3px 10px;white-space:nowrap}
.bar.tray .tper{font-size:.8rem;color:#cbd5e1;font-weight:700;white-space:nowrap}
.bar.tray .tsum{font-size:.82rem;color:#e5e7eb;margin-top:5px}
.bar.tray .ttot small{color:#facc15}.bar.tray #barv{display:none}.bar.tray #barfull{display:block;font-family:'Fredoka',sans-serif;font-size:1.6rem;font-weight:700;color:#fff;white-space:nowrap;line-height:1.1}
@media(max-width:700px){.hright{width:100%;justify-content:space-between}.top.toy h1{font-size:1.1rem}.it{padding:14px 16px 0}.it .foot{margin:0 -16px;padding:12px 16px 14px}}
.bar.tray .tt[hidden],.bar.tray .tmode[hidden]{display:none!important}
@media(min-width:900px){main{max-width:1180px}}
@media(min-width:900px){.planner{display:grid;grid-template-columns:1fr auto;column-gap:16px}.planner>.mhead,.planner>.msub{grid-column:1}.planner>.filters{grid-column:2;grid-row:1/3;align-self:center;margin:0}.planner>.extra,.planner>.items{grid-column:1/-1}}
@media(max-width:700px){.top.toy .brand p{display:none}.flag{font-size:1.2rem}.hrow2{gap:8px}.cur button{padding:5px 9px;font-size:.76rem}.top.toy .reset{padding:6px 11px;font-size:.78rem}}
@media(max-width:560px){.bar.tray #barv{display:block}.bar.tray #barfull{display:none}.bar.tray .tper{display:none}.bar.tray .tpp{font-size:.62rem;padding:2px 8px}.bar.tray .tsum{font-size:.7rem}}
.mtabs button[data-tab=review]{background:#d1fae5;border-color:#6ee7b7;color:#065f46}.mtabs button[data-tab=review][aria-selected=true]{background:#34d399;border-color:#2563eb;color:#06210f}.mtabs button[data-tab=book]{background:#E94560;border-color:#E94560;color:#fff}.mtabs button[data-tab=book][aria-selected=true]{background:#c9304b;border-color:#2563eb}
.rpanel[hidden],.filters[hidden]{display:none}.rpanel{margin-top:6px}.rpanel .rlist{padding:0;max-width:none}.rpanel .rsum{margin-top:14px}.rpanel .rgo{margin-top:12px}.rpanel .rmore{padding:0;max-width:none}
.cgrp{grid-column:1/-1;margin:10px 0 -2px;font-family:'Fredoka',sans-serif;font-size:1.1rem;color:#1e2433}.cgrp small{font-family:'Nunito',sans-serif;font-weight:700;font-size:.8rem;color:#8a93a6;margin-left:4px}
.msub{display:none}
.items{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:10px}
@media(min-width:620px){.items{grid-template-columns:repeat(3,minmax(0,1fr))!important}}@media(min-width:980px){.items{grid-template-columns:repeat(4,minmax(0,1fr))!important;gap:14px}}
.it{display:flex;flex-direction:column;padding:12px 12px 0;text-align:center;border-radius:18px}
#styles[hidden]{display:none!important}.it .tags{justify-content:center}.it .art{width:58px;height:58px;padding:11px;margin:6px auto 6px}
.it h3{font-size:.98rem;line-height:1.2}.it p{font-size:.76rem;margin:3px 0 8px}
.it .foot{flex-direction:column;align-items:stretch;gap:8px;margin:auto -12px 0;padding:10px 12px 12px;text-align:center}
.it .pr{font-size:1rem;line-height:1.2}.it .pr small{font-size:.56rem}
.it .add{width:100%;padding:9px 6px;font-size:.84rem}
.it .qty{width:100%;box-sizing:border-box;justify-content:space-between;gap:2px;padding:3px}.it .qty button{width:30px;height:30px;flex:0 0 auto}.it .qty b{min-width:0;flex:1;font-size:.8rem}
@media(max-width:700px){.it .tags,.it p{display:none}.it h3{margin-top:2px}.cgrp{margin:6px 0 -4px;font-size:1rem}}
@media(max-width:700px){.planner>.mhead{display:none}.planner{margin-top:10px}
 .extra .chips{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;margin:0 -14px;padding:0 14px 2px}.extra .chips::-webkit-scrollbar{display:none}.extra .chips button{flex:0 0 auto;white-space:nowrap}
 .panel .chips{flex-wrap:wrap;overflow:visible;margin:0;padding:0}.panel .chips button{font-size:.84rem;padding:7px 11px}
 .prow{flex-wrap:nowrap;padding:4px 0}.prow .lab{display:none}.prow .seg{flex:1}.prow .chips{margin:0;padding:0}}
.it{position:relative}.it.tapc{cursor:pointer;-webkit-tap-highlight-color:transparent;transition:transform .12s,border-color .15s,background .15s}.it.tapc:active{transform:scale(.97)}
.it .tb{position:absolute;top:10px;right:10px;width:28px;height:28px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:1rem;background:#facc15;color:#1e2433;box-shadow:0 2px 0 #d6a50c}
.it.tapc:not(.on) .tb:empty{background:#fff;border:2px solid #e5e7eb;box-shadow:none}
.it .tb.on{background:#22c55e;color:#fff;box-shadow:0 2px 0 #15803d}
.it .foot:empty,.it .foot:not(:has(*)){display:none}
.gpv{display:flex;gap:2px;width:100%;min-width:0;background:#f4faf8;border:1.5px solid var(--line);border-radius:999px;padding:3px}.gpv button{flex:1 1 0;min-width:0;font:inherit;font-weight:800;font-size:.78rem;border:0;background:none;border-radius:999px;padding:7px 2px;cursor:pointer;color:#374151;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.gpv button[aria-checked=true]{background:#facc15;color:#1e2433}
.hokcar{grid-column:1/-1;display:flex;align-items:center;gap:10px;background:#fff1f2;border:2px solid #fecdd3;border-radius:16px;padding:10px 12px}.hokcar>span{font-size:1.6rem}.hokcar div{flex:1;min-width:0}.hokcar b{display:block;font-size:.92rem}.hokcar small{display:block;font-size:.76rem;color:#5a6378;line-height:1.3}
.hokcar button{flex:0 0 auto;font:inherit;font-weight:800;font-size:.82rem;border:0;border-radius:999px;padding:9px 12px;background:#E94560;color:#fff;cursor:pointer}
.carbox{background:#fffbeb;border:2px solid #fde68a}.carbox[hidden]{display:none}.carmount{min-height:120px}
.it.tapc .tags{padding:0 30px}
.fday{padding:2px 0 0}.fdh{margin:2px 0 6px;font-weight:700;font-size:.92rem;color:#1e2433}.fdh small{display:block;font-weight:600;font-size:.74rem;color:#8a93a6}
.fdr{display:flex;align-items:center;gap:8px;padding:5px 0;border-top:1px solid #f3eee2}.fde{font-size:1.1rem;width:22px;text-align:center}.fdr div{flex:1;min-width:0}.fdr b{font-size:.86rem;margin-right:4px}.fdr small{display:inline}.fdr small{display:block;font-size:.74rem;color:#5a6378;line-height:1.25}
.fdp{font-family:'Fredoka',sans-serif;font-weight:700;color:#d97706;white-space:nowrap;font-size:.95rem}.fdr.off{opacity:.5}.fdk{margin:8px 0 2px;font-size:.86rem}.fdl .bkl{display:inline-block;font-weight:800;font-size:.8rem;color:#0a8f78;margin:2px 0 0;padding:0;border:0;background:none}.fdk .bkl{display:inline;font-weight:800;color:#0a8f78;margin:0;padding:0;border:0;background:none}.fdk small{color:#8a93a6;font-size:.74rem}.fdn{margin:6px 0 0;font-size:.74rem;color:#8a93a6;line-height:1.4}
.top.toy .mtabs button{border-radius:16px;border:1.5px solid #eee9dc;background:#fff;box-shadow:0 1px 2px rgba(30,36,51,.04);font-weight:600;display:inline-flex;align-items:center;gap:6px;white-space:nowrap}
.top.toy .mtabs button[aria-selected=true]{background:#f9d35b;border-color:#f2c037;box-shadow:0 2px 6px rgba(242,192,55,.35);color:#1e2433}
.mtabs button i.tp{font-family:'Nunito',sans-serif;font-style:normal;font-weight:800;font-size:.74rem;background:#fdf1cc;color:#b45309;border-radius:999px;padding:3px 9px;margin-left:2px}
.mtabs button[aria-selected=true] i.tp{background:#fff;color:#1e2433}
.mtabs button[data-tab=review] i.tp{background:#fff;color:#065f46}
.extra[data-tab=flight] .phead,.extra[data-tab=flight] .chips{display:none!important}.extra[data-tab=flight][hidden]{display:none!important}
.flyh{grid-column:1/-1;margin:0 0 2px;font-size:.82rem;color:#5a6378}
.it.fc{text-align:left;padding-top:14px}.it.fc .fcode{align-self:flex-start;font-size:.68rem;font-weight:800;letter-spacing:.4px;background:#eef5ff;color:#2457a6;border-radius:999px;padding:3px 9px;margin-bottom:8px}
.it.fc h3{margin:0}.it.fc p.fper{display:block!important;margin:3px 0 10px;font-size:.8rem;color:#5a6378;flex:1}.it.fc .fper small{font-size:.72rem}.it.fc .fper em{font-style:normal;color:#8a93a6}
.it.fc .foot{text-align:left;align-items:flex-start}.it.fc .pr em{font-style:normal;font-size:.8rem;color:#8a93a6;font-family:'Nunito',sans-serif}
/* design lift (28 Nov 2026): header in the tray's navy, the hub's washi waves behind the cards, yellow as the accent */
@media screen{body{background:#FFF8EC url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='80' height='40' viewBox='0 0 80 40'%3E%3Cg fill='none' stroke='%23F59E0B' stroke-width='1.1' opacity='.13'%3E%3Cpath d='M0 40a20 20 0 0 1 40 0M8 40a12 12 0 0 1 24 0M16 40a4 4 0 0 1 8 0'/%3E%3Cpath d='M40 40a20 20 0 0 1 40 0M48 40a12 12 0 0 1 24 0M56 40a4 4 0 0 1 8 0'/%3E%3Cpath d='M-20 20a20 20 0 0 1 40 0M-12 20a12 12 0 0 1 24 0M-4 20a4 4 0 0 1 8 0'/%3E%3Cpath d='M20 20a20 20 0 0 1 40 0M28 20a12 12 0 0 1 24 0M36 20a4 4 0 0 1 8 0'/%3E%3Cpath d='M60 20a20 20 0 0 1 40 0M68 20a12 12 0 0 1 24 0M76 20a4 4 0 0 1 8 0'/%3E%3C/g%3E%3C/svg%3E")}
.top.toy{background:#1e2433!important;color:#fff;border-bottom:3px solid #ffd166!important;box-shadow:0 8px 24px -10px rgba(30,36,51,.45)!important}
.top.toy h1{color:#fff!important}.top.toy .brand p{color:#c3c9d8!important}.top.toy .back{color:#7fe3cf!important}
.top.toy .cur{background:rgba(255,255,255,.07)!important;border-color:rgba(255,255,255,.14)!important}.top.toy .cur button{color:#e6e9f2!important}
.top.toy .cur button[aria-checked=true],.top.toy .cur button[aria-pressed=true],.top.toy .cur button.on{background:#facc15!important;color:#1e2433!important}
.cgrp .cgl{margin-left:auto;font-family:'Nunito',sans-serif;font-size:.82rem;font-weight:800;color:#0a8f78;text-decoration:underline;text-underline-offset:2px;white-space:nowrap}@media(max-width:600px){.cgrp{flex-wrap:wrap}.cgrp .cgl{margin-left:0;flex-basis:100%}}
.why{padding:2px}.why .wyh{display:block;font-family:'Fredoka',sans-serif;font-weight:700;font-size:1.05rem;color:#1e2433;margin:0 0 10px}.why ul{list-style:none;margin:0 0 10px;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:10px}.why li{background:#f4faf8;border-radius:14px;padding:10px 12px;font-size:.84rem;color:#4b5563;line-height:1.4}.why li span{display:block;font-size:1.3rem;margin-bottom:4px}.why li b{display:block;color:#1e2433;font-size:.9rem;margin-bottom:2px}.why .wyn{margin:0;font-size:.82rem;color:#6b7280;line-height:1.45}.why li small{display:block;font-size:inherit}@media(max-width:900px){.why ul{grid-template-columns:1fr 1fr}}@media(max-width:600px){.why ul{gap:8px;margin-bottom:8px}.why li{display:flex;align-items:center;gap:8px;padding:8px 10px}.why li span{display:inline;font-size:1.15rem;margin:0}.why li b{margin:0;font-size:.82rem;line-height:1.25}.why li small{display:none}.why .wyh{font-size:.98rem;margin-bottom:8px}.why .wyn{font-size:.78rem}}
.drive{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:2px;margin:0}.drive .qty{display:flex;align-items:center;gap:6px;border:2px solid #f59e0b;background:#fffbeb;border-radius:999px;padding:4px;flex:0 0 auto}.drive .qty button{width:36px;height:36px;border:0;border-radius:50%;background:#fff;color:#1e2433;font:inherit;font-size:1.2rem;font-weight:800;cursor:pointer;box-shadow:0 1px 3px rgba(0,0,0,.1)}.drive .qty b{font-size:.92rem;text-align:center;white-space:nowrap}.drt b{display:block;font-family:'Fredoka',sans-serif;font-weight:600;color:#1e2433;font-size:1rem}.drt small{display:block;color:#6b7280;font-size:.84rem;margin-top:2px}.drive .qty b{min-width:64px}.drive .qty button:disabled{opacity:.35;cursor:default}
.res .ln .lk:has(.bkl[data-tabgo]){flex-direction:row;align-items:center}.res .ln .lk:has(.bkl[data-tabgo]) .bkl{white-space:nowrap;padding-left:8px;padding-right:8px}.res .ln .lk .bkl[data-tabgo]{order:-1;flex:0 0 auto;white-space:nowrap}
.ln small.swcode{font-size:.72rem;line-height:1.4;margin-top:4px}
.reset .ri{display:none}
.top.toy .help{width:34px;height:34px;flex:0 0 auto;border-radius:999px;border:1.5px solid rgba(255,255,255,.25);background:transparent;color:#e6e9f2;font:inherit;font-weight:800;font-size:.95rem;cursor:pointer}
.top.toy .help.hnew{border-color:#facc15;color:#facc15;box-shadow:0 0 0 3px rgba(250,204,21,.35)}.introov{position:fixed;inset:0;z-index:60;background:rgba(15,15,35,.55);display:flex;align-items:center;justify-content:center;padding:16px}.introov[hidden]{display:none}html.ilock,html.ilock body{overflow:hidden}
.intro .igood{list-style:none;margin:0 0 16px;padding:12px 14px;display:grid;gap:7px;background:#fffbeb;border-radius:14px}.intro .igood li{display:flex;gap:9px;align-items:flex-start;font-size:.85rem;color:#4b5563;line-height:1.35}.intro .igood b{flex:0 0 auto;font-size:.95rem;line-height:1.2}
.intro .isub{margin:0 0 14px;color:#6b7280;font-size:.92rem;line-height:1.4}
.introov .intro{width:100%;max-width:460px;max-height:calc(100dvh - 32px);overflow-y:auto;margin:0;box-shadow:0 18px 50px rgba(15,15,35,.3)}.introov .intro .ih{font-size:1.3rem}.introov .igot:focus{outline:3px solid #fde68a;outline-offset:2px}.introov .igot{display:block;width:100%;padding:13px 18px;font-size:1rem;margin-top:4px}
.intro{position:relative;background:#fff;border:2px solid #fde68a;border-left:6px solid #facc15;border-radius:18px;padding:16px 18px 14px;margin:0 0 14px;box-shadow:0 4px 14px rgba(30,36,51,.06)}
.intro .ih{display:block;font-family:'Fredoka',sans-serif;font-weight:700;font-size:1.05rem;color:#1e2433;margin:0 30px 8px 0}
.intro ol{list-style:none;margin:0 0 12px;padding:0;display:grid;gap:8px}.intro li{display:flex;align-items:center;gap:10px;font-size:.92rem;color:#374151;line-height:1.35}
.intro li span{flex:0 0 26px;height:26px;border-radius:999px;background:#fef3c7;color:#92400e;font-weight:800;font-size:.85rem;display:flex;align-items:center;justify-content:center}
.intro .ix{position:absolute;top:8px;right:10px;width:32px;height:32px;border:0;background:none;font-size:1.4rem;line-height:1;color:#6b7280;cursor:pointer}
.intro .igot{font:inherit;font-weight:800;font-size:.9rem;background:#facc15;color:#1e2433;border:0;border-radius:12px;padding:9px 18px;box-shadow:0 3px 0 #d6a50c;cursor:pointer}
.tsh{flex:0 0 auto;width:44px;height:44px;border-radius:14px;border:1.5px solid rgba(255,255,255,.25);background:rgba(255,255,255,.08);color:#fff;display:flex;align-items:center;justify-content:center;cursor:pointer;margin-right:8px}.tsh[hidden]{display:none}.tsh.ok{background:#34d399;color:#0f2f26}
@media(max-width:560px){.bar.tray.shr .tbadge{display:none}.tsh{width:40px;height:40px;margin-right:6px}}
@media print{.intro,.help,.tsh{display:none!important}}
@media(max-width:700px){.hrow2{flex-wrap:nowrap!important;margin-bottom:8px}.top.toy .brand{min-width:0;flex:1 1 auto}.top.toy h1{font-size:1rem!important;line-height:1.2}.hright{width:auto!important;flex:0 0 auto;gap:6px!important}.cur .cc{display:none}.cur button{min-width:32px;padding:6px 8px!important;font-size:.85rem!important}.reset .rl{display:none}.reset .ri{display:inline;font-size:1.05rem;line-height:1}.top.toy .reset{width:36px;height:36px;padding:0!important;border-radius:999px;display:inline-flex;align-items:center;justify-content:center}}
.top.toy #reset,.top.toy .reset{background:transparent!important;color:#ffd166!important;border-color:rgba(255,209,102,.45)!important}
.top.toy .mtabs{border-top:1px solid rgba(255,255,255,.08)!important}
.top.toy .mtabs button{background:rgba(255,255,255,.06)!important;border:1px solid rgba(255,255,255,.13)!important;color:#eef0f6!important;box-shadow:none!important}
.top.toy .mtabs button[aria-selected=true]{background:#facc15!important;border-color:#facc15!important;color:#1e2433!important;box-shadow:0 4px 14px -4px rgba(250,204,21,.55)!important}
.top.toy .mtabs button i.tp{background:rgba(255,209,102,.14)!important;color:#ffd166!important}
.top.toy .mtabs button[aria-selected=true] i.tp{background:#1e2433!important;color:#ffd166!important}
.top.toy .mtabs button[data-tab=review]{background:rgba(52,211,153,.14)!important;border-color:rgba(52,211,153,.4)!important;color:#a7f3d0!important}.top.toy .mtabs button[data-tab=review] i.tp{background:rgba(52,211,153,.18)!important;color:#a7f3d0!important}
.top.toy .mtabs button[data-tab=review][aria-selected=true]{background:#34d399!important;color:#06210f!important}
.top.toy .mtabs button[data-tab=book]{background:#E94560!important;border-color:#E94560!important;color:#fff!important}
.it{border:1px solid #f1e8d6!important;box-shadow:0 10px 28px -18px rgba(30,36,51,.35)!important}.it.on{border-color:#f59e0b!important;box-shadow:0 0 0 3px #fde68a,0 14px 30px -16px rgba(245,158,11,.4)!important}
.fday,.extra .row,.extra .prow{background:rgba(255,255,255,.92)}}
main{padding-bottom:calc(var(--trayh,90px) + 100px)!important}
.stepnav{position:fixed;left:50%;transform:translateX(-50%);width:calc(100% - 24px);max-width:560px;box-sizing:border-box;bottom:calc(var(--trayh,84px) + 8px);z-index:14;display:flex;align-items:center;justify-content:space-between;gap:8px;margin:0;padding:6px;background:rgba(30,36,51,.92);backdrop-filter:blur(8px);border-radius:999px;box-shadow:0 10px 24px -10px rgba(30,36,51,.5)}
.stepnav button{font:inherit;font-family:'Fredoka','Nunito',sans-serif;font-weight:600;border:0;border-radius:999px;cursor:pointer;white-space:nowrap}
.stepnav .sp{background:transparent;color:#e6e9f2;padding:9px 12px;font-size:.88rem}.stepnav .sn{background:#facc15;color:#1e2433;padding:10px 16px;font-size:.92rem;box-shadow:0 3px 0 #d6a50c}
.stepnav .sdots{color:#9aa3b8;font-size:.74rem;font-weight:800;letter-spacing:.5px}
@media(max-width:380px){.stepnav .sp span{display:none}.stepnav .sdots{display:none}}
@media print{.stepnav{display:none}.carbox,.tray,#stepnav{display:none!important}#mtabs{display:none!important}.ihead{background:#fff!important;border-bottom:1px solid #eee}.ihead h2,.ihead p{color:#1e2433!important}a.bkl[data-tabgo]{display:none!important}a.bkl:not([data-tabgo]){display:inline-block!important;color:#0a8f78!important;text-decoration:underline!important;font-weight:700;margin:4px 12px 0 0;break-inside:avoid}}
html{font-synthesis:none;-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale}
h1,h2,h3,.tt,.mtabs button,.add,.tgol,.pr,.seg button,.mcount,.cgrp,.stepnav button{font-weight:700;letter-spacing:0!important}
.it .pr,.tsum,#barv{font-variant-numeric:tabular-nums;letter-spacing:.2px!important}
.ico{display:inline-flex;align-items:center;justify-content:center;flex:0 0 auto;vertical-align:middle}.ico svg{width:100%;height:100%}
.ico.ti{width:26px;height:26px;padding:3px;box-sizing:border-box;margin-right:2px;border-radius:8px;background:#fff}.mtabs button[aria-selected=true] .ico.ti{box-shadow:0 0 0 1.5px rgba(30,36,51,.12)}
.memo{display:inline-flex}.ico.hi{width:40px;height:40px;padding:6px;border-radius:12px;background:#fff;box-shadow:0 2px 8px -2px rgba(30,36,51,.18)}
.ico.gi{width:26px;height:26px;margin-right:2px}.cgrp{display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.ico.bi{width:22px;height:22px;margin-right:6px}.fdh{display:flex;align-items:center;flex-wrap:wrap;gap:0 5px}.fdh .ico.bi{margin-right:3px}.fdh small{flex-basis:100%}
.ico.fde{width:26px;height:26px;font-size:0}
.planner>.mhead{margin-bottom:14px}.planner>.msub+*{margin-top:0}
.extra[data-tab=trav] .prow{display:block;padding:12px!important}
.extra[data-tab=trav] .prow .lab{display:block!important;margin:0 0 8px;text-align:left}
.extra .chips[data-g=who]{display:grid!important;grid-template-columns:repeat(4,1fr);gap:10px;overflow:visible;margin:0;padding:0;flex-wrap:wrap}
.chips[data-g=who] button.whot{display:flex;flex-direction:column;align-items:center;gap:4px;padding:12px 6px 10px;border-radius:18px;border:2px solid #efe7d6;background:#fff;color:#1e2433;font:inherit;cursor:pointer;white-space:normal;box-shadow:0 4px 12px -8px rgba(30,36,51,.25);transition:transform .12s,border-color .15s}
.chips[data-g=who] button.whot:active{transform:scale(.97)}
.chips[data-g=who] button.whot b{font-family:'Fredoka','Nunito',sans-serif;font-weight:700;font-size:1rem}
.chips[data-g=who] button.whot small{font-size:.72rem;color:#6b7280;font-weight:700;line-height:1.2;text-align:center}
.chips[data-g=who] button.whot[aria-pressed=true]{border-color:#f59e0b;background:#fffbeb;box-shadow:0 0 0 3px #fde68a}
.chips[data-g=who] button.whot[aria-pressed=true] b{color:#b45309}
.ico.wi{width:48px;height:48px;padding:6px;box-sizing:border-box;border-radius:50%;background:#f3f6fb}
.chips[data-g=who] button.whot[aria-pressed=true] .ico.wi{background:#fff3c4}
@media(max-width:380px){.extra .chips[data-g=who]{gap:6px}.ico.wi{width:40px;height:40px}.chips[data-g=who] button.whot{padding:10px 4px 8px}.chips[data-g=who] button.whot b{font-size:.9rem}.chips[data-g=who] button.whot small{font-size:.64rem}}
.it:not(.fc) .art{margin-top:auto!important}.it:not(.fc) p{flex:0 0 auto!important;margin-bottom:auto!important;padding-bottom:14px}.it:not(.fc) .foot{margin-top:0!important}
.extra[data-tab=trav] .prow.seasons{margin-top:10px}.extra .chips.seachips{display:grid!important;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin:0;padding:0;overflow:visible;flex-wrap:wrap}
.extra .chips.seachips button.whot,.extra .chips.seachips button.whot small{white-space:normal!important;overflow-wrap:anywhere;min-width:0}
.seachips .whot{display:flex;flex-direction:column;align-items:center;gap:4px;padding:12px 6px 10px;border-radius:18px;border:2px solid #efe7d6;background:#fff;color:#1e2433;font:inherit;cursor:pointer;white-space:normal;box-shadow:0 4px 12px -8px rgba(30,36,51,.25)}
.seachips .whot b{font-family:'Fredoka','Nunito',sans-serif;font-weight:700;font-size:.98rem;text-align:center}.seachips .whot small{font-size:.7rem;color:#6b7280;font-weight:700;line-height:1.25;text-align:center}
.seachips .whot[aria-pressed=true]{border-color:#f59e0b;background:#fffbeb;box-shadow:0 0 0 3px #fde68a}.seachips .whot[aria-pressed=true] b{color:#b45309}.seachips .whot[aria-pressed=true] .ico.wi{background:#fff3c4}
.seanote{margin:8px 2px 0;font-size:.74rem;color:#6b7280;text-align:left}
/* a package searcher (Google Ads "japan tour packages") sees the tours option on the first step, not only at Review (owner, 9 Dec 2026) */
.pkg{display:flex;align-items:center;gap:12px;margin:14px 0 2px;padding:12px 14px;border-radius:16px;background:#fff;border:1.5px dashed #cbd5e1;color:var(--dark);text-decoration:none;text-align:left}.pkg:hover{border-color:#00C9A7}.pkgi{flex:none;width:40px;height:40px;padding:6px;box-sizing:border-box;border-radius:12px;background:#FFF4DE}.pkgi svg{width:100%;height:100%}.pkgt{font-size:.86rem;line-height:1.35;min-width:0}.pkgt b{display:block;font-size:.92rem}.pkgt small{color:#6b7280;font-weight:400;white-space:nowrap}
@media(max-width:560px){.extra .chips.seachips{grid-template-columns:repeat(2,minmax(0,1fr))}}
.bar.tray .ttot .barr{display:block;font-size:.72rem;font-weight:700;color:#9aa3b8;white-space:nowrap;margin-top:1px}
.planner .it .tags{gap:6px}
.planner .it .tags span,.planner .it .tags span.t0,.planner .it .tags span.t1,.planner .it .tags span.t2,.planner .it .tags span.tf{text-transform:none!important;letter-spacing:0!important;font-family:'Nunito',sans-serif;font-weight:700!important;font-size:.72rem!important;line-height:1.2;padding:4px 9px!important;border-radius:8px!important;border:1px solid #e9e4d8!important;background:#faf8f3!important;color:#5a6378!important}
.planner .it .tags span:first-child{display:inline-flex;align-items:center;gap:5px;background:#ecfaf5!important;border-color:#c8efe3!important;color:#0a7a62!important}
.planner .it .tags span:first-child::before{content:"";width:6px;height:6px;border-radius:50%;background:#00C9A7;flex:0 0 auto}
.planner .it .tags span.tf{background:#fff1f3!important;border-color:#ffd5dc!important;color:#c0293f!important}.planner .it .tags span.tf::before{background:#E94560}
.planner .it.on .tags span:first-child{background:#fff7e0!important;border-color:#fde3a3!important;color:#a15c00!important}.planner .it.on .tags span:first-child::before{background:#f59e0b}
.planner .it .tags:not(:empty){margin-bottom:12px}
.planner .it h3,.planner .it.on h3{color:#1e2433!important;font-weight:600!important;font-size:1.05rem!important;line-height:1.25;letter-spacing:0!important}
.extra.mvx .mvg .lab{margin:0 0 8px}.extra.mvx .mvg+.mvg,.extra.mvx .mvg.mvw{margin-top:12px}
@media(min-width:900px){.extra.mvx:not([hidden]){display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr) minmax(0,.8fr);gap:0 22px;align-items:start}.extra.mvx .mvg+.mvg,.extra.mvx .mvg.mvw{margin-top:0!important}.extra.mvx .mvg{min-width:0}.extra.mvx .mvg:not(:first-child){border-left:1px solid #f1ece0;padding-left:22px}.extra.mvx .kinds{grid-column:1/-1}.extra.mvx .mvg[hidden]{display:none}.extra.mvx .mvg .chips{flex-wrap:wrap!important;overflow:visible!important;margin:0!important;padding:0!important}}
.note{font-size:.78rem;color:var(--muted);line-height:1.5;margin:14px 2px 0}
.ex{margin:30px 0 0;padding:22px 18px;background:#fff;border:2px solid #f3f1ea;border-radius:18px;line-height:1.55}
.ex h2{font-size:1.35rem;margin:0 0 6px;color:var(--dark)}.ex h3{font-size:1.05rem;margin:22px 0 6px;color:var(--dark)}
.ex p{margin:0 0 10px;font-size:.95rem}.ex .exl{font-size:1rem;color:var(--dark)}
.exw{overflow-x:auto;margin:12px 0 8px}.ext{width:100%;border-collapse:collapse;font-size:.9rem}
.ext th{background:var(--primary);color:#fff;text-align:left;padding:9px 10px;font-family:'Fredoka','Nunito',sans-serif;font-weight:600}
.ext td{padding:10px;border-bottom:1px solid var(--line);vertical-align:top}.ext tr:nth-child(even) td{background:#f8fcfb}
.ext td b{display:block;color:var(--dark)}.ext td small{display:block;color:var(--muted);font-size:.78rem;line-height:1.35}
.ext a.exv{color:var(--dark);font-weight:800;text-decoration:underline;text-decoration-color:var(--primary);text-underline-offset:3px;white-space:nowrap}
.exn{font-size:.8rem;color:var(--muted)}
.quick{margin:14px 0 0;padding:16px;background:#fff;border:2px solid #efe7d6;border-radius:20px}.qkk{margin:0;font-size:.8rem;font-weight:800;color:#b45309}.qkt{margin:2px 0 0;font-family:'Fredoka','Nunito',sans-serif;font-weight:700;font-size:2.1rem;line-height:1.1;color:#1e2433}.qkw{margin:4px 0 0;font-weight:700;color:#1e2433}.qks{margin:2px 0 4px;font-size:.85rem;color:#6b7280}.qkg{margin:12px 0 0}.qkl{margin:0 0 6px;font-size:.85rem;font-weight:800;color:#1e2433}.qkc{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px}.qkc[data-qk=sty]{grid-template-columns:repeat(3,minmax(0,1fr))}.qkc button{min-height:48px;padding:6px 4px;border:2px solid #efe7d6;border-radius:12px;background:#fff;font:inherit;font-weight:800;font-size:.86rem;color:#1e2433;cursor:pointer;line-height:1.15}.qkc button small{display:block;font-weight:600;font-size:.7rem;color:#6b7280;margin-top:2px}.qkc button[aria-pressed=true]{border-color:#f59e0b;background:#fffbeb;box-shadow:0 0 0 2px #fde68a}.qkf{margin:16px 0 0;padding:14px;background:#f0faf7;border-radius:14px}.qkfp{margin:0 0 8px;font-size:.85rem;color:#4b5563}.qkfr{display:flex;gap:8px}.qkfr input{flex:1;min-width:0;min-height:48px;padding:8px 12px;border:2px solid #cfe9e1;border-radius:12px;font:inherit;font-size:16px;background:#fff}.qkfr .exbtn{flex:none;min-height:48px}.qkok{margin:16px 0 0;padding:12px 14px;background:#f0faf7;border-radius:14px;font-weight:700;color:#1e2433}.qkok a{color:#0a8f78}
body.qkon .stepnav,body.qkon .bar.tray{visibility:hidden;opacity:0;pointer-events:none}html.qkpre:not(.qkready) .planner,html.qkpre:not(.qkready) .bar.tray,html.qkpre:not(.qkready) .mtabs{visibility:hidden}html.qkpre:not(.qkready) #qkt{color:#9a8f7a}.stepnav,.bar.tray{transition:opacity .2s}
.qkb{display:flex;flex-wrap:wrap;gap:6px 12px;align-items:center;margin:16px 0 0}.qkall{border:0;background:none;font:inherit;font-weight:700;color:#0a8f78;text-decoration:underline;cursor:pointer;min-height:44px;padding:0 4px}.tipsq{margin-top:12px}.tipsq p{margin:0 0 8px;font-size:.9rem;color:var(--dark)}.tipsq label{display:block;font-weight:700;font-size:.85rem;margin:0 0 4px}.tipsq select{font:inherit;min-height:44px;padding:6px 10px;border:2px solid #efe7d6;border-radius:12px;background:#fff;max-width:100%}
.exmail{margin:16px 0 0;padding:14px 16px;background:#f0faf7;border-left:3px solid var(--primary);border-radius:0 12px 12px 0}.exmail p{margin:0 0 10px}.exbtn{border:0;border-radius:12px;background:var(--accent);color:#fff;font:inherit;font-weight:700;padding:11px 18px;cursor:pointer;min-height:44px}.exc{white-space:nowrap}
.exq details{border-bottom:1px solid var(--line);padding:10px 0}.exq summary{cursor:pointer;font-weight:800;color:var(--dark);font-size:.95rem}
.exq details p{margin:8px 0 2px;font-size:.92rem}
@media(max-width:600px){.ext thead{display:none}.ext,.ext tbody,.ext tr,.ext td{display:block;width:auto}.ext tr{border:1px solid var(--line);border-radius:12px;margin:0 0 10px;overflow:hidden}
 .ext td{display:flex;justify-content:space-between;gap:12px;border-bottom:1px solid var(--line);background:#fff!important}.ext td:last-child{border-bottom:0}
 .ext td:first-child{display:block;background:#f4faf8!important}.ext td[data-l]:before{content:attr(data-l);font-weight:700;color:var(--muted);font-size:.82rem;flex:none}
 .ext td[data-l]>span{text-align:right}}
.peek{display:flex;justify-content:space-between;align-items:baseline;gap:10px;margin:0 0 4px;font-size:.9rem;color:#bfc6d6}.peek b{color:var(--primary);font-size:1.05rem}.peek a{color:#7fe6d3;font-weight:700;text-decoration:none;font-size:.82rem}
.total{margin:16px -16px 0;padding:16px;background:rgba(0,201,167,.1);border-top:1px solid rgba(0,201,167,.35);border-bottom:1px solid rgba(0,201,167,.35)}
.total h3{margin:0;font-size:1rem;color:#fff}
.ck{display:flex;gap:10px;align-items:flex-start;padding:12px 0;border-top:1px solid rgba(255,255,255,.1)}
.ck .n{flex:0 0 24px;height:24px;border-radius:50%;background:rgba(0,201,167,.18);color:#7fe6d3;font-size:.8rem;font-weight:700;display:flex;align-items:center;justify-content:center;margin-top:1px}
.ck.done .n{background:#00C9A7;color:#0f0f23}
.bk{display:inline-flex;align-items:center;gap:7px;margin-top:9px;font-size:.8rem;color:#bfc6d6;cursor:pointer}.bk input{width:17px;height:17px;margin:0;accent-color:#00C9A7}
.ck .t{flex:1;min-width:0;font-size:.9rem}.ck .t small{display:block;color:#9aa5b5;font-size:.76rem;margin-top:2px}
.ck .t .go{margin-top:8px}
.ck.done .t>b{color:#9aa5b5}.ck.done .t>b::after{content:' · booked ✓';color:#7fe6d3;font-size:.8rem}
.two b{display:block;margin-bottom:2px}.two span{display:block;font-size:.84rem;color:#cfd6e6;line-height:1.4}
.keep h2{margin:0 0 2px;display:flex;align-items:center;gap:8px}.keep h2 svg{width:22px;height:22px;flex:0 0 auto}
.kp{margin:2px 0 0;font-size:.88rem;color:var(--muted);line-height:1.4}
.em{margin:10px 0 0}.em[hidden]{display:none}
.em form{display:flex;gap:8px}.em input[type=email]{flex:1;min-width:0;font:inherit;font-size:.95rem;border:1.5px solid var(--line);border-radius:12px;padding:10px 12px}
.em button.send{border:0;border-radius:12px;background:var(--accent);color:#fff;font:inherit;font-weight:700;padding:10px 16px;cursor:pointer;white-space:nowrap}
.em .f{display:block;font-size:.76rem;color:var(--muted);margin-top:6px;line-height:1.4}
.em .ok{font-size:.9rem;color:var(--dark);margin:0}.em .tips{margin-top:8px;border:1.5px solid var(--primary);background:#fff;color:#0a8f78;border-radius:12px;font:inherit;font-weight:700;padding:9px 14px;cursor:pointer}
.em .err{color:#c0293f;font-size:.84rem;margin:6px 0 0}
.plan{margin:14px 2px 0;font-size:.9rem;color:var(--muted)}
.srcs{margin:14px 0 0;background:#fff;border:1.5px solid var(--line);border-radius:14px;padding:4px 14px}
.srcs summary{cursor:pointer;font-weight:700;color:var(--dark);font-size:.9rem;padding:10px 0}
.srcs ul{margin:0 0 12px;padding-left:1.1rem;font-size:.84rem;line-height:1.6}
.bar{position:fixed;left:50%;bottom:12px;transform:translateX(-50%);max-width:calc(100% - 24px);display:flex;gap:10px;align-items:center;background:var(--dark);color:#fff;border-radius:999px;padding:9px 16px;font-size:.86rem;box-shadow:0 6px 20px rgba(15,15,35,.3);text-decoration:none;white-space:nowrap;z-index:20}
.bar b{color:var(--primary)}@media(max-width:380px){#barp{display:none}}.bar[hidden]{display:none}
@media print{.ctrls,.planner .mtabs,.filters,.sheet,.extra{display:none!important}.items,.reset,#items{display:none!important}.bd summary,.chips,.tiles,details.info summary,details.more{display:none!important}.bd{margin:0;border:0}.top a,.bar,.keep,.plan,.sh,.go,.row,.kinds,.hint,.q,.card .h,#way{display:none!important}.card{border:0;padding:0;margin:8px 0}.cost{margin:0;background:#fff;border:0}
 body{background:#fff}.res{background:#fff;color:#0f0f23;border:1px solid #ccc}.res h2,.total h3,.ck .t{color:#0f0f23}.ln .l small,.ck .t small,.peek{color:#555}
 .srcs{border:0;padding:0}.srcs[open] summary,.srcs summary{list-style:none}.printsum{display:block!important}}
.printsum{display:none;font-size:.9rem;margin:0 0 8px}
.it .art.ph{padding:0!important;overflow:hidden;background:#f3efe6}.it .art.ph img{width:100%;height:100%;object-fit:cover;display:block}.it .phc{display:block;font-size:.68rem;color:#8a93a6;margin:-2px 0 6px;font-style:italic;text-align:center}
</style>
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"WebApplication","name":"Japan Trip Cost Calculator","url":"https://www.packsmartapp.com/japan-budget","applicationCategory":"TravelApplication","operatingSystem":"Any (web browser)","description":"A Japan trip cost calculator built from official prices: airport trains, city transport, rail passes, taxis, sights and the departure tax, each with the date we checked it. Add your own flights, hotel and food, and it adds up the rest.","publisher":{"@type":"Organization","name":"PackSmart","url":"https://www.packsmartapp.com/"}}
</script>
%%FAQLD%%</head>
<body>
<header class="top toy">
  <a class="back" href="/japan?src=budget">‹ Japan</a>
  <div class="hrow2"><div class="brand"><span class="flag" aria-hidden="true">🇯🇵</span><div><h1>Japan Trip Cost Calculator</h1><p>Tap cards to build your trip and see a live cost estimate</p><p class="sr-lead">A Japan trip cost calculator built from official prices: airport trains, city transport, rail passes, taxis, sights and the departure tax, each with the date we checked it. Add your own flights, hotel and food, and it adds up the rest.</p></div></div><div class="hright"><button type="button" class="help" id="help" aria-label="How it works">?</button><div class="cur" id="cur" role="radiogroup" aria-label="Currency"></div><button type="button" class="reset" id="reset" aria-label="Reset defaults"><span class="rl">Reset defaults</span><span class="ri" aria-hidden="true">↺</span></button></div></div>
  <div class="ctrls">
    <button type="button" class="pill" id="whob" hidden aria-expanded="false" aria-controls="whosheet"><span aria-hidden="true">👨‍👩‍👧‍👦</span> <b id="whol"></b> ▾</button>
    <button type="button" class="pill" id="fromb" hidden aria-expanded="false" aria-controls="fromsheet"><span aria-hidden="true">🛫</span> <b id="froml">Flying from</b> ▾</button>
    <button type="button" class="easy" id="kidsw" hidden><b id="kidsl"></b></button>
  </div>
  <div class="mtabs" id="mtabs" role="tablist" aria-label="Plan your trip"></div>
  <div class="sheet" id="whosheet" hidden></div><div class="sheet" id="fromsheet" hidden></div>
</header>
<main>
  <section class="quick" id="quick" hidden aria-labelledby="qkt"><p class="qkk">Your Japan trip, in three taps</p><p class="qkt" id="qkt">Adding up your trip…</p><p class="qkw" id="qkw">Couple · 1 week · Mid-range</p><p class="qks" id="qks">Hotels, food, trains and more in Japan, from official prices.</p><div class="qkg"><p class="qkl">Who is going?</p><div class="qkc" data-qk="who"><button type="button" data-v="solo" aria-pressed="false">Solo<small>1 adult</small></button><button type="button" data-v="couple" aria-pressed="true">Couple<small>2 adults</small></button><button type="button" data-v="family" aria-pressed="false">Family<small>2 + 2 kids</small></button><button type="button" data-v="friends" aria-pressed="false">Friends<small>4 adults</small></button></div></div><div class="qkg"><p class="qkl">How long?</p><div class="qkc" data-qk="len"><button type="button" data-v="5" aria-pressed="false">5 nights<small>Tokyo, Kyoto</small></button><button type="button" data-v="7" aria-pressed="true">1 week<small>+ Osaka</small></button><button type="button" data-v="10" aria-pressed="false">10 nights<small>Tokyo, Kyoto, Osaka</small></button><button type="button" data-v="13" aria-pressed="false">2 weeks<small>+ Hiroshima</small></button></div></div><div class="qkg"><p class="qkl">Your style</p><div class="qkc" data-qk="sty"><button type="button" data-v="budget" aria-pressed="false">Budget</button><button type="button" data-v="mid" aria-pressed="true">Mid-range</button><button type="button" data-v="comfort" aria-pressed="false">Comfort</button></div></div><form class="qkf" id="qkf" onsubmit="if(!document.documentElement.classList.contains('qkready'))return false"><label class="qkl" for="qkaddr">Send this budget to your email</label><p class="qkfp">Your total and every booking link in one email, easy to forward to whoever you travel with.</p><div class="qkfr"><input type="email" id="qkaddr" required autocomplete="email" placeholder="you@example.com"><button type="submit" class="exbtn" id="qkmail">Email me</button></div><p class="err" id="qkerr" hidden></p></form><p class="qkok" id="qkok" hidden></p><div class="qkb"><button type="button" class="qkall" id="qkall">Change any item &rarr;</button></div></section><script id="ps-qkpre">/* B298: an ad visitor sees the card at once, not the half-built planner while the page script loads */(function(){try{var q=new URLSearchParams(location.search),s=(q.get('src')||q.get('utm_campaign')||'').toLowerCase();if(!(q.has('gclid')||q.has('gbraid')||q.has('wbraid')||/^(cpc|ppc|paid)$/i.test(q.get('utm_medium')||'')||/^g?ads_/.test(s)||/[?&]quick=1/.test(location.search))||/[?&](ad|ch|nt|nk|no|nh|nf|nhr|hs|fs|st)=/.test(location.search))return;document.documentElement.classList.add('qkpre');document.getElementById('quick').hidden=false;}catch(e){}})();</script>
  <section class="planner">
    <div class="mhead"><span class="memo" id="memo" aria-hidden="true"></span><h2 id="mtitle"></h2><span class="mcount" id="mcount"></span></div><p class="msub" id="msub"></p>
    <div class="filters"><div class="fchips" id="fchips"></div></div>
    <div class="extra" data-tab="trav"><div class="prow"><p class="lab">Quick group preset</p><div class="chips" data-g="who"></div></div><div class="prow seasons"><p class="lab">When are you going?</p><div class="chips seachips" id="seas"></div><p class="seanote">Hotels cost more in busy weeks. Pick when you are going and the hotel prices follow; not sure gives the widest range.</p></div><a class="pkg" id="pkg" hidden href="https://www.tourradar.com/d/japan?utm_source=partner-traveller-1471305&amp;utm_medium=ambassador&amp;utm_campaign=budget-tours-top" target="_blank" rel="nofollow noopener sponsored" data-ps-placement="budget-tours-top" data-go="tours_top"><span class="pkgi" id="pkgi" aria-hidden="true"></span><span class="pkgt"><b>Rather book one package?</b>Compare guided multi-day Japan tours <small>(partner link) ↗</small></span></a><div class="seg" id="styles" hidden></div></div>
    <div class="extra" data-tab="stays">
    <div class="fday" id="sday"></div><details class="info" id="hinfo" hidden><summary>ⓘ How we price this</summary><p class="hint" id="hhint"></p></details>
    <div class="row" id="hrooms" hidden><label>Rooms<small>most Japanese rooms sleep 2</small></label><div class="step" data-k="rm"><button type="button" data-d="-1" aria-label="Fewer">−</button><output>2</output><button type="button" data-d="1" aria-label="More">+</button></div></div>
    <div class="row" id="hown" hidden><label for="hotel">Your hotel per night<small>all rooms together</small></label><input type="number" id="hotel" inputmode="numeric" min="0" step="1000" placeholder="e.g. 25000"></div>
    </div>
    <div class="extra panel" data-tab="flight"><div class="phead" hidden><p class="lab">🛫 Flying from</p><span class="psel" id="psel"></span></div><div class="chips" data-g="from" hidden></div>
    <div class="row stack" id="fromrow" hidden><label for="from">Other city</label><select id="from"><option value="">Choose a city</option>%%FROM%%<option value="own">Somewhere else: I'll type my fare</option></select></div>
    <p class="hint" id="flyhint" hidden></p>
    <div class="row" id="flyown" hidden><label for="fly">Flights, total<small>all travellers, return</small></label><input type="number" id="fly" inputmode="numeric" min="0" step="1000" placeholder="e.g. 280000"></div>
    </div>
    <div class="extra" data-tab="food"><div class="fday" id="fday"></div><details class="info" id="finfo" hidden><summary>ⓘ How we price this</summary><p class="hint" id="fhint"></p></details>
      <div class="row" id="fown" hidden><label for="food">Food per person per day</label><input type="number" id="food" inputmode="numeric" min="0" step="500" placeholder="e.g. 5000"></div>
    </div>
    <div class="extra" data-tab="car"><div class="why"><b class="wyh">Why drive in Japan?</b><ul><li><span aria-hidden="true">🗻</span><b>Go where trains don't</b><small>Fuji's five lakes, the Japanese Alps, Hokkaido's open country and Kyushu's coast</small></li><li><span aria-hidden="true">🍡</span><b>Your own timetable</b><small>Stop at roadside stations for local food, onsen towns and viewpoints on the way</small></li><li><span aria-hidden="true">🧳</span><b>Easy with family and bags</b><small>Door to door, with no suitcases to carry through busy stations</small></li><li><span aria-hidden="true">🛣️</span><b>Calm, well-kept roads</b><small>Expressway signs are in English as well as Japanese; Japan drives on the left</small></li></ul></div></div>
    <div class="extra mvx" data-tab="move"><div class="mvg"><p class="lab">Land at</p><div class="chips" data-g="arr"></div></div><div class="mvg"><p class="lab">Fly home from</p><div class="chips" data-g="dep"></div></div><div class="kinds" id="kinds" hidden></div><div class="mvg mvw"><p class="lab" id="waylab">Which one</p><div class="chips sm" data-g="way"></div></div></div>
    <div class="items" id="items"></div>
    <div class="rpanel" id="rpanel" hidden></div>
    <nav class="stepnav" id="stepnav" aria-label="Step through the planner"></nav>
    <div class="rpanel" id="bpanel" hidden></div>
  </section>
  <div id="raw" hidden>
    <div class="row"><label>Adults<small>18 and older</small></label><div class="step" data-k="ad"><button type="button" data-d="-1" aria-label="Fewer">−</button><output>2</output><button type="button" data-d="1" aria-label="More">+</button></div></div>
    <div class="row"><label>Teenagers<small>12 to 17</small></label><div class="step" data-k="tn"><button type="button" data-d="-1" aria-label="Fewer">−</button><output>0</output><button type="button" data-d="1" aria-label="More">+</button></div></div>
    <div class="row"><label>Children<small>6 to 11</small></label><div class="step" data-k="ch"><button type="button" data-d="-1" aria-label="Fewer">−</button><output>2</output><button type="button" data-d="1" aria-label="More">+</button></div></div>
    <div class="row"><label>Little ones<small>under 6</small></label><div class="step" data-k="in"><button type="button" data-d="-1" aria-label="Fewer">−</button><output>0</output><button type="button" data-d="1" aria-label="More">+</button></div></div>
    <div class="row"><label>🗼 Tokyo</label><div class="step" data-k="nt"><button type="button" data-d="-1" aria-label="Fewer">−</button><output>9</output><button type="button" data-d="1" aria-label="More">+</button></div></div>
    <div class="row"><label>⛩️ Kyoto</label><div class="step" data-k="nk"><button type="button" data-d="-1" aria-label="Fewer">−</button><output>0</output><button type="button" data-d="1" aria-label="More">+</button></div></div>
    <div class="row"><label>🏯 Osaka</label><div class="step" data-k="no"><button type="button" data-d="-1" aria-label="Fewer">−</button><output>0</output><button type="button" data-d="1" aria-label="More">+</button></div></div>
    <div class="row"><label>❄️ Hokkaido<small>Sapporo</small></label><div class="step" data-k="nh"><button type="button" data-d="-1" aria-label="Fewer">−</button><output>0</output><button type="button" data-d="1" aria-label="More">+</button></div></div>
    <div class="row"><label>🕊️ Hiroshima</label><div class="step" data-k="nhr"><button type="button" data-d="-1" aria-label="Fewer">−</button><output>0</output><button type="button" data-d="1" aria-label="More">+</button></div></div>
    <div class="row"><label>🏮 Fukuoka<small>Hakata</small></label><div class="step" data-k="nf"><button type="button" data-d="-1" aria-label="Fewer">−</button><output>0</output><button type="button" data-d="1" aria-label="More">+</button></div></div>
    <div class="row"><label>🏯 Nagoya</label><div class="step" data-k="nng"><button type="button" data-d="-1" aria-label="Fewer">−</button><output>0</output><button type="button" data-d="1" aria-label="More">+</button></div></div>
    <div class="row"><label>🍃 Kanazawa</label><div class="step" data-k="nkz"><button type="button" data-d="-1" aria-label="Fewer">−</button><output>0</output><button type="button" data-d="1" aria-label="More">+</button></div></div>
    <div class="row"><label>🏮 Takayama</label><div class="step" data-k="nty"><button type="button" data-d="-1" aria-label="Fewer">−</button><output>0</output><button type="button" data-d="1" aria-label="More">+</button></div></div>
    <div class="row"><label>⛷️ Hakuba</label><div class="step" data-k="nhk"><button type="button" data-d="-1" aria-label="Fewer">−</button><output>0</output><button type="button" data-d="1" aria-label="More">+</button></div></div>
    <div class="row"><label>Tokyo Disney days<small>Disneyland or DisneySea, 1 park a day</small></label><div class="step" data-k="dn"><button type="button" data-d="-1" aria-label="Fewer">−</button><output>0</output><button type="button" data-d="1" aria-label="More">+</button></div></div>
    <div class="row"><label for="sanrio">Sanrio Puroland</label><select id="sanrio"><option value="0">No</option><option value="1">Yes</option></select></div>
    <div class="row"><label for="zoo">Ueno Zoo</label><select id="zoo"><option value="0">No</option><option value="1">Yes</option></select></div>
    <div class="row stack"><label for="hstyle">Hotel style</label><select id="hstyle"><option value="budget">Budget</option><option value="mid" selected>Mid-range</option><option value="upscale">Upscale</option><option value="luxury">Luxury</option><option value="own">I'll type my own price</option></select></div>
    <div class="row stack"><label for="fstyle">Food style</label><select id="fstyle"><option value="budget">Budget</option><option value="mid" selected>Mid-range</option><option value="treat">Treat yourself</option><option value="own">I'll type my own amount</option></select></div>
    <div class="row"><label for="arr">Fly into</label><select id="arr"></select></div>
    <div class="row"><label for="dep">Fly home from</label><select id="dep"></select></div>
    <select id="way" aria-label="Which one"></select>
    <div class="row"><label>Taxi rides in town<small>about 7 km each</small></label><div class="step" data-k="tx"><button type="button" data-d="-1" aria-label="Fewer">−</button><output>6</output><button type="button" data-d="1" aria-label="More">+</button></div></div>
    <div class="row"><label for="jr">Japan Rail Pass<small>7 days, for long train trips</small></label><select id="jr"><option value="0">No</option><option value="1">Yes</option></select></div>
    <div class="row"><label>Rental car days<small>good for Hokkaido and the countryside; most visitors need an International Driving Permit (check current rules)</small></label><div class="step" data-k="cr"><button type="button" data-d="-1" aria-label="Fewer">−</button><output>0</output><button type="button" data-d="1" aria-label="More">+</button></div></div>
  </div>
  <section class="card res" id="res" aria-live="polite"></section>
  <section class="card keep" id="keep"><h2><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="#0f0f23" stroke-width="2" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>Send this budget to my email</h2>
    <p class="kp">Your total, every booking link, and a link that reopens this plan to change it later.</p>
    <div class="em" id="em">
      <form id="emf"><input type="email" id="emaddr" required autocomplete="email" placeholder="you@example.com" aria-label="Your email"><button class="send" type="submit">Email me</button></form>
      <span class="f">One email, easy to forward to your travel group. <a href="/privacy-policy#packy-email-privacy">Privacy</a></span>
      <p class="err" id="emerr" hidden></p>
    </div>
  </section>
  <details class="srcs" id="srcs"><summary>Where these prices come from</summary><ul id="srclist"></ul></details>
  <p class="note">Prices are from the operators' and JNTO's official pages (listed under "Where these prices come from"), checked %%CHECKED%%, and are rounded: they change, so check the official page before you buy. Amounts are in Japanese yen. Partner links are marked; we may earn a commission at no cost to you.</p>
%%EXAMPLES%%
</main>
<div class="introov" id="introov" role="dialog" aria-modal="true" aria-labelledby="introh" hidden><div class="intro"><button type="button" class="ix" data-intro="x" aria-label="Close">×</button><b class="ih" id="introh">How it works</b><p class="isub">Work out what your Japan trip will cost, one step at a time.</p><ol><li><span>1</span>Tap cards to add them to your trip</li><li><span>2</span>Your estimate updates in the bar at the bottom</li><li><span>3</span>Go step by step with Next or a swipe, then Review and Book</li></ol><ul class="igood"><li><b>🧾</b>Each price says where it comes from and how recent it is</li><li><b>💱</b>Switch to ₹ or $ any time, top right</li><li><b>📤</b>Keep it: email it to yourself or share it</li><li><b>🔒</b>No sign-up</li></ul><button type="button" class="igot" data-intro="ok">Start planning →</button></div></div>
<div class="bar tray" id="bar"><span class="tbadge" aria-hidden="true"><svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><rect x="12" y="18" width="40" height="38" rx="7" fill="#7cc4f5" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M24 18v-6a4 4 0 0 1 4-4h8a4 4 0 0 1 4 4v6" fill="none" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M22 18v38M42 18v38" fill="none" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><circle cx="32" cy="34" r="5" fill="#ffd166" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/></svg><i id="tcount">0</i></span><div class="tmid"><div class="tth"><span class="tpp" id="tpp"></span><span class="tper" id="tper"></span><b class="tt" hidden>My Japan Trip</b><span class="tmode" id="tmode" hidden></span></div><div class="tsum" id="tsum"></div><div class="tchips" id="tchips" hidden></div></div><div class="ttot"><small>Est. budget</small><b id="barv"></b><b id="barfull"></b><span class="barr" id="barr"></span></div><button type="button" class="tsh" id="tshare" aria-label="Email this budget to me" hidden><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg></button><button type="button" class="tgo" id="review">Review<span class="long"> Plan</span> <span aria-hidden="true">👉</span></button></div>
<div class="rsheet" id="rsheet" hidden role="dialog" aria-modal="true" aria-labelledby="rtitle"><div class="rhead"><span class="rico" aria-hidden="true"><svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><rect x="12" y="18" width="40" height="38" rx="7" fill="#7cc4f5" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M24 18v-6a4 4 0 0 1 4-4h8a4 4 0 0 1 4 4v6" fill="none" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M22 18v38M42 18v38" fill="none" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><circle cx="32" cy="34" r="5" fill="#ffd166" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/></svg></span><div><h2 id="rtitle">Your Japan Trip</h2><p>Check your trip before you book.</p></div><button type="button" class="rx" id="rclose" aria-label="Close">✕</button></div><div class="rscroll" id="rscroll"><div class="rlist" id="rlist"></div><div class="rmore" id="rmore"></div></div><div class="rfoot"><div class="rsum" id="rsum"></div><button type="button" class="rgo" id="rgo">Next: Book <span aria-hidden="true">→</span></button></div></div>
<script>
(function(){
var D=%%DATA%%,LK=%%LINKS%%,CH='%%CHECKED%%';
var S={se:0,rm:2,ad:2,tn:0,ch:2,in:0,nt:9,nk:0,no:0,nh:0,nf:0,nhr:0,nng:0,nkz:0,nty:0,nhk:0,tx:0,dn:0,ds:0,cr:0,cv:0,es:1,ins:1,tl:0,bl:0,hp:0,kn:0,fh:0,pv:0,su:0,sm:0,wf:0,lg:0,ic:0,us:0,sk:0,tr:0,gh:0,np:0,fi:0,mj:0,ns:0,bp:0,pk:0,yt:0,ftk:0,fky:0,fos:0,fhi:0,sg:0,kr:0,jy:0,hn:0,hb:0,ha:0,th:0,gp:0,lj:0,nc:0,mg:0,xoc:0,xkv:0,xum:0,xdt:0,xkk:0,xfu:0,xnj:0,xas:0,xkm:0,xnr:0,xdz:0,xkm2:0,xkc:0,xhc:0,xdn:0,xto:0,xyk:0,xal:0,xhj:0,xsk:0};var MAX={se:3,rm:10,ad:12,tn:10,ch:10,in:6,nt:30,nk:30,no:30,nh:30,nf:30,nhr:30,nng:30,nkz:30,nty:30,nhk:30,tx:40,dn:10,ds:10,cr:30,cv:4,es:1,ins:1,tl:1,bl:1,hp:1,kn:1,fh:1,pv:1,su:1,sm:1,wf:1,lg:1,ic:1,us:5,sk:1,tr:1,gh:1,np:1,fi:1,mj:1,ns:1,bp:1,pk:1,yt:1,ftk:1,fky:1,fos:1,fhi:1,sg:1,kr:1,jy:1,hn:1,hb:10,ha:1,th:1,gp:2,lj:1,nc:1,mg:1,xoc:1,xkv:1,xum:1,xdt:1,xkk:1,xfu:1,xnj:1,xas:1,xkm:1,xnr:1,xdz:1,xkm2:1,xkc:1,xhc:1,xdn:1,xto:1,xyk:1,xal:1,xhj:1,xsk:1};
// the cities with nights, in one place (1 Dec 2026: Kanazawa, Takayama and Hakuba joined; 2 Dec 2026: Nagoya)
var CK=['nt','nk','no','nhr','nf','nh','nng','nkz','nty','nhk'];function nsum(){return CK.reduce(function(t,k){return t+(S[k]||0);},0);}
var CUR='JPY',CURS={JPY:['¥',1,1],USD:['$',D.usdJpy,1],INR:['₹',D.inrJpy,10],PHP:['₱',D.phpJpy,10],IDR:['Rp',1/D.idrPerJpy,10000]};
function abt(n){var cc=CURS[CUR],rd=CUR==='USD'?100:CUR==='IDR'?100000:1000;return y(Math.round(n/cc[1]/rd)*rd*cc[1]);}
function y(n){var c=CURS[CUR],v=n/c[1];v=Math.round(v/c[2])*c[2];return c[0]+Math.round(v).toLocaleString(CUR==='INR'?'en-IN':'en-US');}
function esc(t){return String(t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
var INTRO=null;function introOn(){if(INTRO!==null)return INTRO;var seen=false;try{seen=localStorage.getItem('budgetIntro')==='1';}catch(e){}INTRO=!seen&&!(ATTR&&ATTR.paid)&&!/[?&](nt|nk|no|nh|nf|nhr|nng|nkz|nty|nhk|ad|ch|dn|ds|fr|hs|fs|cr)=/.test(location.search);return INTRO;}
function introDone(){INTRO=false;try{localStorage.setItem('budgetIntro','1');}catch(e){}}
/* where this visitor came from (owner, 29 Nov 2026: the Google Search ad test). The landing ?src= (sanitised to [a-z0-9_-],
   40 chars) and whether it was a paid click (gclid/gbraid/wbraid, or utm_medium cpc) are kept for 30 days in localStorage
   'psAttr', so a reader who comes back later still counts. A paid visit is not overwritten by our own internal ?src= links.
   Our own ad codes (src=ads_..., e.g. ads_ph-art_sakura from w166 when an ad reader comes on from the cherry blossom page) count as paid too (8 Dec 2026). */
var ATTR=(function(){var q,src='',paid=false,a=null;try{q=new URLSearchParams(location.search);src=(q.get('src')||q.get('utm_campaign')||'').toLowerCase().replace(/[^a-z0-9_-]/g,'').slice(0,40);paid=q.has('gclid')||q.has('gbraid')||q.has('wbraid')||/^(cpc|ppc|paid)$/i.test(q.get('utm_medium')||'')||/^g?ads_/.test(src);}catch(e){}
 try{a=JSON.parse(localStorage.getItem('psAttr')||'null');}catch(e){}
 if(a&&!(Date.now()-a.t<30*864e5))a=null;
 if(paid||(src&&!(a&&a.paid))){a={src:src||(a&&a.src)||'',paid:paid?1:0,t:Date.now()};try{localStorage.setItem('psAttr',JSON.stringify(a));}catch(e){}}
 return a||{src:'',paid:0};})();
function ev(n,p){try{if(window.gtag){p=p||{};p.src=ATTR.src||'(none)';p.paid=ATTR.paid?'yes':'no';p.page_path=location.pathname;gtag('event',n,p);}}catch(e){}}
function track(s,x){ev('budget_calc',{event_category:'engagement',status:s,item:x||''});}
/* every partner link on the page, wherever it sits: affiliate_interact (the site-wide placement event) and budget_partner
   (the key event to import into Google Ads as a conversion). GetYourGuide links carry "-ads" in cmp for a paid visitor. */
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[data-ps-placement]');if(!a)return;var pl=a.getAttribute('data-ps-placement');
 if(ATTR.paid&&/getyourguide\.com/.test(a.href)&&!/cmp=[^&]*-ads/.test(a.href))a.href=a.href.replace(/(cmp=[^&#]*)/,'$1-ads');
 /* the multi-day tour links carry the ad too (13 Dec 2026, B267): budget-tours-gads-in, family-tours-ads-ph, so the tour partner's
    report tells Google, Meta and unpaid visitors apart */
 if(ATTR.paid&&/tourradar\.com/.test(a.href)&&!/utm_campaign=[^&#]*-g?ads-/.test(a.href)){var ac=((ATTR.src||'').match(/^g?ads_[a-z]+/)||['ads'])[0].replace('_','-');a.href=a.href.replace(/(utm_campaign=[^&#]*)/,'$1-'+ac);}
 ev('affiliate_interact',{event_category:'monetization',placement:pl});ev('budget_partner',{placement:pl});},true);
var arr=document.getElementById('arr'),dep=document.getElementById('dep'),way=document.getElementById('way');
Object.keys(D.airport).forEach(function(k){arr.add(new Option(D.airport[k].name,k));dep.add(new Option(D.airport[k].name,k));});
var STY={budget:['Budget','simple hotels, konbini','budget','budget','cheap'],mid:['Mid-range','3-star, cafés','mid','mid','train'],comfort:['Comfort','4-star, dinners out','upscale','treat','taxi']},STYLE='mid';
var SEMO={budget:'💰',mid:'✨',comfort:'💎'};function styleBtns(){document.getElementById('styles').innerHTML=Object.keys(STY).map(function(k){return '<button type="button" role="radio" data-sty="'+k+'" aria-checked="'+(k===STYLE)+'"><span aria-hidden="true">'+SEMO[k]+'</span>'+STY[k][0]+'</button>';}).join('');}
function cheapest(k){var best=null;D.airport[k].ways.forEach(function(w){if(w.car)return;var v=w.a*2+(w.c||0);if(!best||v<best.v)best={w:w,v:v};});return best&&best.w;}
document.getElementById('styles').addEventListener('click',function(e){var b=e.target.closest('[data-sty]');if(!b)return;STYLE=b.getAttribute('data-sty');var st=STY[STYLE];
 document.getElementById('hstyle').value=st[2];document.getElementById('fstyle').value=st[3];
 var av=kindsOf(arr.value);if(st[4]==='cheap'){var c=cheapest(arr.value);if(c){KIND=c.k;ways();way.value=c.id;}}else{KIND=av[st[4]]?st[4]:'train';if(!av[KIND])KIND=D.airport[arr.value].ways[0].k;ways();}
 styleBtns();track('style',STYLE);styleUI();});
var KINDS=[['train','🚆','Train'],['bus','🚌','Bus'],['taxi','🚕','Taxi'],['private','🚐','Private car']],KIND='';
function kindsOf(k){var a=D.airport[k].ways,o={private:1};a.forEach(function(w){o[w.k]=1;});return o;}
function ways(keep){var a=D.airport[arr.value],have=kindsOf(arr.value);if(!have[KIND])KIND=a.ways[0].k;
 document.getElementById('kinds').innerHTML=KINDS.map(function(x){return '<button type="button" role="radio" data-kind="'+x[0]+'" aria-checked="'+(x[0]===KIND)+'"'+(have[x[0]]?'':' disabled')+'><span aria-hidden="true">'+x[1]+'</span>'+x[2]+'</button>';}).join('');
 var list=a.ways.filter(function(w){return w.k===KIND;}),cur=way.value;way.innerHTML='';list.forEach(function(w){way.add(new Option(w.s,w.id));});
 if(KIND==='private')way.add(new Option('Private car','private'));if(keep&&[].some.call(way.options,function(o){return o.value===cur;}))way.value=cur;way.hidden=way.options.length<2;}
document.getElementById('kinds').addEventListener('click',function(e){var b=e.target.closest('[data-kind]');if(!b||b.disabled)return;KIND=b.getAttribute('data-kind');ways();track('kind',KIND);calc();});
// a link from Packy can fill the form: ?ad=2&ch=2&nt=9
S.rm=Math.max(1,Math.ceil((S.ad+S.ch)/2));try{var q=new URLSearchParams(location.search);/* also dn= Disney days */Object.keys(S).forEach(function(k){var v=parseInt(q.get(k),10);if(!isNaN(v))S[k]=Math.max(0,Math.min(MAX[k],v));});}catch(e){}
[].forEach.call(document.querySelectorAll('.step'),function(st){var k=st.getAttribute('data-k');st.querySelector('output').textContent=S[k];
 st.addEventListener('click',function(e){var b=e.target.closest('[data-d]');if(!b)return;S[k]=Math.max(k==='ad'?1:0,Math.min(MAX[k],S[k]+(+b.getAttribute('data-d'))));st.querySelector('output').textContent=S[k];calc();});});
// the likely airport for the trip: Kansai for a Kyoto and Osaka trip, New Chitose for Hokkaido only
var ap=S.nt?'narita':(S.nk||S.no?'kansai':(S.nh?'chitose':(S.nf?'fukuoka':(S.nhr?'kansai':'narita'))));arr.value=ap;dep.value=ap;ways();if(ap==='kansai'&&S.no&&!S.nk)way.value='haruka-o';
var Q0={};try{new URLSearchParams(location.search).forEach(function(v,k){Q0[k]=v;});}catch(e){}
function setSel(id,v){var el=document.getElementById(id);if(v&&[].some.call(el.options,function(o){return o.value===v;}))el.value=v;}
if(Q0.a){setSel('arr',Q0.a);ways();}if(Q0.w){if(Q0.w==='private')KIND='private';else D.airport[arr.value].ways.forEach(function(x){if(x.id===Q0.w)KIND=x.k;});ways();}if(Q0.d){setSel('dep',Q0.d);if(Q0.d!==arr.value)dep.dataset.set='1';}setSel('way',Q0.w);setSel('jr',Q0.jr);setSel('zoo',Q0.zo);setSel('sanrio',Q0.sa);setSel('hstyle',Q0.hs);setSel('fstyle',Q0.fs);setSel('from',Q0.fr);
[['ho','hotel'],['fo','food'],['fl','fly']].forEach(function(x){var v=parseInt(Q0[x[0]],10);if(v>0&&v<1e8)document.getElementById(x[1]).value=v;});
arr.addEventListener('change',function(){ways();if(dep.value!==arr.value&&!dep.dataset.set)dep.value=arr.value;calc();});
dep.addEventListener('change',function(){dep.dataset.set='1';calc();});
[way,document.getElementById('jr'),document.getElementById('zoo'),document.getElementById('sanrio')].forEach(function(x){x.addEventListener('change',calc);});
['hotel','food','fly'].forEach(function(id){document.getElementById(id).addEventListener('input',calc);});
function styleUI(){var hs=document.getElementById('hstyle').value,fs=document.getElementById('fstyle').value,H=D.hotelStyles[hs],F=D.foodStyles[fs];
 var sd=document.getElementById('sday'),CE={nt:'tower',nk:'torii',no:'castle2',nh:'mount',nf:'lantern',nhr:'crane',nng:'castle2',nkz:'leaf',nty:'gassho',nhk:'mount'};
 if(H){var hc=CARDS.filter(function(c){return c[1]==='h:'+hs;})[0],rm=S.rm||1;
  sd.innerHTML='<p class="fdh">'+ico('hotel','bi')+'What you pay: <b>'+esc(hc?hc[4].replace(/^Hotel: /,''):H.name)+'</b></p>'+CK.filter(function(k){return S[k];}).map(function(k){var n=S[k]||0,r=H.by[k];
   return '<div class="fdr'+(n?'':' off')+'">'+ico(CE[k],'fde')+'<div><b>'+esc(D.areaNames[k])+'</b><small>'+(n?n+' night'+(n>1?'s':'')+' × '+rm+' room'+(rm>1?'s':'')+': '+y(r[0]*n*rm)+'–'+y(r[1]*n*rm).replace(/^(Rp|[¥$₹₱])/,''):'not in your trip')+'</small>'+(n?'<span class="fdl">'+(LK['hotels_'+k]?bk('hotels_'+k,'Hotels in '+(k==='nh'?'Sapporo':D.areaNames[k])):bk('hotels','Compare hotel prices'))+'</span>':'')+'</div><span class="fdp">'+y(r[0])+'–'+y(r[1]).replace(/^(Rp|[¥$₹₱])/,'')+'</span></div>';}).join('')
  +(CK.some(function(k){return S[k];})?'':'<p class="fdn">Add a city in the Cities tab to see your hotel cost.</p>')+'<p class="fdn">'+(S.se?'<b>'+esc(SEAS[S.se][1])+'</b> prices (set in Travelers). ':'Set when you are going in Travelers to narrow these. ')+'Per room a night, room only (breakfast is under Food). '+esc(H.desc.charAt(0).toUpperCase()+H.desc.slice(1))+'. A rough guide (November 2026); prices rise in cherry blossom season, Golden Week, New Year and ski season. Tap a style below to compare.</p><p class="fdk"><small>Hotel links are partner links.</small></p>';}
 else sd.innerHTML='<p class="fdh">'+ico('hotel','bi')+'Your own rate <small>per night, all rooms together</small></p><p class="fdk">'+bk('hotels','Compare hotel prices')+' <small>(partner link)</small></p>';
 var hh=document.getElementById('hhint');if(H)hh.innerHTML='<b>'+esc(H.name)+':</b> '+esc(H.desc)+'. Per room per night, room only (breakfast is counted under food): '+CK.map(function(k){return esc(D.areaNames[k])+' '+y(H.by[k][0])+'–'+y(H.by[k][1]);}).join(', ')+'; '+esc(D.styleNote)+'.';
 document.getElementById('hrooms').hidden=!H;document.getElementById('hown').hidden=hs!=='own';
 var MEALS={budget:[['coffee','Breakfast','onigiri and coffee from a konbini, or a bakery',.2],['onigiri','Lunch','ramen, curry or a gyudon bowl',.3],['sushi','Dinner','a set meal at a chain restaurant, or konbini picnic',.5]],
  mid:[['coffee','Breakfast','a café morning set, or the hotel buffet',.2],['onigiri','Lunch','a café lunch or a teishoku set meal',.3],['sushi','Dinner','an izakaya or family restaurant',.5]],
  treat:[['coffee','Breakfast','the hotel buffet',.15],['onigiri','Lunch','a sushi counter or tempura lunch set',.3],['sushi','Dinner','wagyu, kaiseki or omakase sushi',.55]]};
 var fd=document.getElementById('fday'),fk=document.getElementById('fstyle').value;
 if(MEALS[fk]&&F){var fc=CARDS.filter(function(c){return c[1]==='f:'+fk;})[0];fd.innerHTML='<p class="fdh">'+ico('onigiri','bi')+'A day of eating: <b>'+esc(fc?fc[4]:F.name)+'</b></p>'+MEALS[fk].map(function(m){var a=Math.round(F.lo*m[3]/100)*100,b=Math.round(F.hi*m[3]/100)*100;return '<div class="fdr">'+ico(m[0],'fde')+'<div><b>'+m[1]+'</b><small>'+esc(m[2])+'</small></div><span class="fdp">'+y(a)+'–'+y(b).replace(/^(Rp|[¥$₹₱])/,'')+'</span></div>';}).join('')+'<p class="fdn">Per adult, about '+y(F.lo)+'–'+y(F.hi)+' a day (children about half). Breakfast counts, as many hotels charge for it. A rough guide; tap a style below to compare.</p>';}
 else if(fk==='own'){fd.innerHTML='<p class="fdh">Your own amount <small>per person a day, all meals</small></p>';}
 else fd.innerHTML='';
 var fh=document.getElementById('fhint');if(F)fh.innerHTML='<b>'+esc(F.name)+':</b> '+esc(F.desc)+'.'+' About '+y(F.lo)+'–'+y(F.hi)+' per adult per day for three meals, breakfast included, since many hotels charge extra for it (children about half); '+esc(D.foodNote)+'.';
 document.getElementById('fown').hidden=fs!=='own';calc();}
var FARE=null,fareKey='';
function dt(iso){try{return new Date(iso+'T00:00:00').toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'});}catch(e){return iso;}}
function cityTo(){return {narita:'TYO',haneda:'TYO',kansai:'OSA',chitose:'SPK'}[arr.value]||'TYO';}
function fareUI(){var f=document.getElementById('from').value,fh=document.getElementById('flyhint');
 document.getElementById('flyown').hidden=f!=='own';fh.hidden=!f||f==='own';if(!f||f==='own'){FARE=null;calc();return;}
 var key=f+'-'+cityTo();if(key===fareKey&&FARE){calc();return;}fareKey=key;FARE=null;fh.textContent='Looking up recent fares…';calc();
 fetch('/api/flight-price?from='+f+'&to='+cityTo()).then(function(r){return r.json();}).then(function(j){if(key!==fareKey)return;
  if(j&&j.ok){FARE=j;fh.innerHTML='<b>Economy, return:</b> about '+y(j.lo)+'–'+y(j.hi)+' per person, from recent fares found in flight searches (checked '+esc(dt(j.checked))+'). Fares change daily.';}
  else{fh.textContent='No recent fare found for this route yet. Choose "Somewhere else" to type your own.';}calc();})
 .catch(function(){if(key===fareKey){fh.textContent='Fares could not be loaded right now. Choose "Somewhere else" to type your own.';calc();}});}
document.getElementById('from').addEventListener('change',function(){track('from',this.value);fareUI();});
arr.addEventListener('change',function(){if(FARE||fareKey)fareUI();});
['hstyle','fstyle'].forEach(function(id){document.getElementById(id).addEventListener('change',function(){track(id,this.value);STYLE='';styleBtns();styleUI();});});
function num(id){var v=parseFloat(document.getElementById(id).value);return isNaN(v)||v<0?0:v;}
var SRC=[];function reg(o){if(o&&o.url&&!SRC.some(function(x){return x[1]===o.url;}))SRC.push([o.src||'',o.url]);return '';}
function src(name,url){reg({src:name,url:url});return '<small>'+esc(name)+', checked '+CH+'</small>';}
var LICON=[[/Miyajima/,'torii','#ffe3ea'],[/Luggage/,'bag','#e6faf5'],[/ICOCA/,'ticket','#e6efff'],[/teamLab/,'dots','#efe9ff'],[/Universal/,'globe','#e6efff'],[/Shibuya Sky/,'sky','#efe9ff'],[/Skytree/,'tower','#e6efff'],[/Ghibli/,'leaf','#e6faf5'],[/Nara/,'deer','#fff3c4'],[/Fushimi/,'torii','#ffe3e3'],[/Disney|theme park|Theme park/,'castle','#fff3c4'],[/Sanrio/,'bow','#ffe3ea'],[/Zoo/,'panda','#e6f6ea'],[/^Flights/,'plane','#e6efff'],[/^Hotel/,'bag','#fff3c4'],[/^Food/,'coffee','#fff3c4'],
 [/Shinkansen|Rail Pass/,'train','#e6efff'],[/Private car/,'van','#ffe3e3'],[/taxi × 2|Fixed-fare/,'taxi','#fff3c4'],[/Limousine|bus/i,'bus','#e6faf5'],[/Airport|subway|Keikyu|Children/,'train','#e6efff'],
 [/Taxi/,'taxi','#fff3c4'],[/Rental car/,'car','#ffe3e3'],[/Departure tax/,'receipt','#f4faf8'],[/eSIM/,'phone','#e6efff'],[/insurance/,'health','#e6faf5'],[/Hokkaido/,'mount','#e6efff'],[/Fukuoka/,'lantern','#ffe3e3'],[/Nagasaki/,'train','#e6efff'],[/Beppu/,'onsen','#e6faf5'],[/Peace Memorial/,'crane','#e6efff'],[/Ghibli Park/,'leaf','#e6faf5'],[/LEGOLAND/,'castle','#fff3c4'],[/Nagoya Castle/,'castle2','#ffe3e3'],[/SCMAGLEV|Hida limited express|to and from Nagoya/,'train','#e6efff'],[/Shirakawa|Hida no Sato/,'gassho','#fff3c4'],[/Kenrokuen|Kanazawa buses/,'leaf','#e6faf5'],[/Jinya/,'castle2','#ffe3e3'],[/lift pass|Arch Pass|Area Tourist Pass/,'ticket','#e6efff'],[/Hakuba/,'mount','#e6efff'],[/yatai/,'lantern','#ffe3e3'],[/^Tokyo food/,'onigiri','#fff3c4'],[/^Kyoto food/,'sushi','#ffe3e3'],[/^Osaka food/,'coffee','#e6faf5'],[/^Hiroshima food/,'crane','#e6efff']];
function line(label,v,note){var links='',m=note&&note.match(/<a class="bkl"[\s\S]*?<\/a>/g);if(m)m.forEach(function(a){note=note.replace(a,'');links+=a;});
 var t=String(label).replace(/<[^>]+>/g,''),ic=LICON.filter(function(x){return x[0].test(t);})[0]||['receipt','receipt','#f4faf8'];
 return '<div class="ln"><span class="li" style="background:'+ic[2]+'" aria-hidden="true">'+((window.__ICON||{})[ic[1]]||'')+'</span><div class="l"><b class="lt">'+label+'</b><div class="lp">'+v+'</div>'+(note||'')+'</div>'+(links?'<div class="lk">'+links+'</div>':'')+'</div>';}
function bk(k,t){var l=LK[k];if(!l)return '';var off=l[2]==='official';if(off)return '';return '<a class="bkl" href="'+esc(l[1])+'" target="_blank" rel="nofollow noopener sponsored" data-ps-placement="budget-'+k+'" data-go="'+k+'">'+esc(t||'Check final price')+' →</a>';}
function kl(u,tag,t){return '<a class="bkl" href="'+u+'" target="_blank" rel="nofollow noopener sponsored" data-ps-placement="budget-klook-'+tag+'" data-go="'+tag+'">'+esc(t||'Check final price')+' →</a>';}
function gyg(q,tag,t){return '<a class="bkl" href="https://www.getyourguide.com/s/?q='+encodeURIComponent(q)+'&partner_id=D7IXONS&cmp=ps-budget-'+tag+'" target="_blank" rel="nofollow noopener sponsored" data-ps-placement="budget-'+tag+'" data-go="'+tag+'">'+esc(t||'Check final price')+' →</a>';}
function go(k){var l=LK[k],off=l[2]==='official';if(off)return '';return '<a class="go" href="'+esc(l[1])+'"'+(l[2]?' target="_blank" rel="nofollow noopener sponsored" data-ps-placement="budget-'+k+'"':'')+' data-go="'+k+'">'+esc(l[0])+'<small>'+(l[2]?'partner link ↗':'→')+'</small></a>';}
var INSUI=0;
function calc(){
 if((TAB==='stays'||TAB==='food')&&!INSUI){INSUI=1;try{styleUI();}finally{INSUI=0;}}
 SRC=[];var tn=S.tn,ad=S.ad+tn,ch=S.ch,inf=S.in,ppl=ad+ch+inf,nights=nsum(),kan=S.nk+S.no,days=nights+1,cars=Math.ceil(ppl/4),h='',sum=0,lo=0,hi=0,miss=[];
 // airport to town, both ends
 // the airport trips, both ways, as one line: the way back is the same kind from the airport you fly home from
 function pick(k,wid){var a=D.airport[k].ways;return a.filter(function(x){return x.id===wid;})[0]||a.filter(function(x){return x.k===KIND;})[0]||a[0];}
 function cost(w){if(!w)return null;if(w.car)return {lo:w.car[0]*cars,hi:w.car[1]*cars};var v=w.a*ad+(w.c||0)*ch;if(w.c===null&&ch&&miss.indexOf('Children\'s fare on the '+w.s)<0)miss.push('Children\'s fare on the '+w.s);return {lo:v,hi:v};}
 function airLine(){var wi=KIND==='private'?null:pick(arr.value,way.value),wo=KIND==='private'?null:(dep.value===arr.value?wi:pick(dep.value,''));
  var bkCar=bk('transfer',KIND==='taxi'?'Pre-book a private car':KIND==='private'?'Check final price':'Or a private car');
  if(KIND==='private'){var pc=pickCost();if(pc){lo+=pc[0];hi+=pc[1];var pv=Math.ceil(ppl/4);return line('Airport pickup with driver, both ways'+(pv>1?' ('+pv+' vehicles)':''),'about '+y(pc[0]),'<small>'+esc(D.pickup.src)+', checked '+esc(D.pickup.checked)+'</small>'+bkCar);}}
  if(!wi||!wo){var t=KIND==='private'?'Private car, both ways':'Airport transfers';return line(t+(cars>1&&KIND==='private'?' ('+cars+' cars)':''),'<span class="np">not priced yet</span>','<small>'+(KIND==='private'?'a pre-booked car meets you at arrivals':'choose how you will get to and from the airport')+'</small>'+bkCar);}
  var both=wi===wo,nexBoth=both&&wi.id==='nex',ci=cost(wi),co=nexBoth?{lo:0,hi:0}:cost(wo),l=ci.lo+co.lo,h=ci.hi+co.hi;if(l===h)sum+=l;else{lo+=l;hi+=h;}
  var what=nexBoth?'Narita Express round trip':both?wi.s+' × 2':wi.s+' in, '+wo.s+' out';
  return line('Airport transfers, both ways: '+esc(what)+(wi.car&&cars>1?' ('+cars+' cars)':''),l===h?y(l):y(l)+'–'+y(h),src(wi.src,wi.url)+(both?'':src(wo.src,wo.url))+(wi.id==='nex'&&!both?'<small>the Narita Express visitor ticket is a round trip</small>':'')+(wi.kl?kl(wi.kl,'air-'+wi.id.split('-')[0]):wi.q?gyg(wi.q,'air-'+wi.id.split('-')[0]):'')+bkCar);}
 var G={exp:'',fly:'',stay:'',rail:'',move:'',pre:''},NPH='<span class="np">not priced yet</span>';
 G.move+=airLine();
var LGL2={narita:'https://klook.tpo.lu/dc2ejBgY',haneda:'https://klook.tpo.lu/jmWXAbkc',kansai:'https://klook.tpo.lu/YhvjP926'};
 if(S.lg&&LGL2[arr.value])G.move+=line('Luggage delivery, airport ⇄ hotel','<span class="np">not priced yet</span>','<small>priced per bag on the booking page</small>'+kl(LGL2[arr.value],'luggage'));
 if(S.ic&&arr.value==='kansai')G.move+=line('ICOCA card, picked up at Kansai Airport','<span class="np">not priced yet</span>','<small>a tap-in card for trains and buses; you top it up as you go</small>'+kl('https://klook.tpo.lu/bwJN4mpw','icoca'));
 var crc=carCost(S.cr),rcn=rCars();if(S.cr){lo+=crc[0];hi+=crc[1];}if(S.cr)G.move+=line('Rental car, '+carCls()[1]+': '+S.cr+' day'+(S.cr>1?'s':'')+(rcn>1?' ('+rcn+' cars)':''),crc[0]===crc[1]?'from '+y(crc[0]):y(crc[0])+'–'+y(crc[1]),'<small>'+esc(D.carhire.src)+'; at about '+D.usdJpy+' yen to the dollar; compare live prices before you book</small>'+bk('cars','Compare car prices')+'<small>higher at New Year and other peak periods; plus fuel, tolls and parking; most visitors need an International Driving Permit (check current rules)</small>');
 SUBW=null;if(S.nt){var t=D.tokyoTicket,n=Math.ceil((S.nt+1)/t.days),v=n*(t.a*ad+t.c*ch),sw=n+' × 72-hour pass'+(n>1?'es':'')+' each, for '+ad+' at the adult price'+(ch?' and '+ch+' at the child price':'');sum+=v;SUBW={v:v,w:sw};G.move+=line('Tokyo subway: '+sw,y(v),src(t.src,t.url)+bk('subway'));}   // shown on Review and in the Transit tab too (4 Dec 2026)
 if(S.nk){var kd=D.kyotoDay,kv=S.nk*(kd.a*ad+kd.c*ch);sum+=kv;G.move+=line('Kyoto buses and subway: '+S.nk+' one-day pass'+(S.nk>1?'es':''),y(kv),'<small>'+esc(kd.src)+', checked 27 Nov 2026'+reg(kd)+'</small>');}
 if(S.no){var od=D.osakaDay,ol=S.no*(od.lo*ad+od.c*ch),oh=S.no*(od.hi*ad+od.c*ch);lo+=ol;hi+=oh;G.move+=line('Osaka subway and buses: '+S.no+' one-day pass'+(S.no>1?'es':''),y(ol)+'–'+y(oh),'<small>'+esc(od.src)+', checked 27 Nov 2026'+reg(od)+'</small>'+kl('https://klook.tpo.lu/cgJhxL5B','osaka-pass'));}
 if(S.nh){var s=D.sapporoDay,v=S.nh*(s.a*ad+s.c*ch);sum+=v;G.move+=line('Sapporo subway: '+S.nh+' one-day ticket'+(S.nh>1?'s':''),y(v),src(s.src,s.url));}
 if(S.nhr){var hd=D.hiroDay,hv=S.nhr*(hd.a*ad+hd.c*ch);sum+=hv;G.move+=line('Hiroshima trams: '+S.nhr+' one-day pass'+(S.nhr>1?'es':''),y(hv),'<small>'+esc(hd.src)+', checked '+hd.checked+'; sold at Hiroshima Station; up to three infants ride free with each adult or child</small> <a class="bkl" href="/hiroshima-pocket?src=budget">Hiroshima Pocket Guide →</a>');}
 if(S.nkz){var kz=D.kzDay,kzv=S.nkz*(kz.a*ad+kz.c*ch);sum+=kzv;G.move+=line('Kanazawa buses: '+S.nkz+' one-day pass'+(S.nkz>1?'es':''),y(kzv),'<small>'+esc(kz.src)+', checked '+kz.checked+'</small> <a class="bkl" href="/kanazawa-pocket?src=budget">Kanazawa Pocket Guide →</a>');}
 if(S.nty){var tb=D.tyBus,tp2=Math.ceil(S.nty/2),tv2=tp2*tb.a*ad;hi+=tv2;if(ch)miss.push('Children\'s two-day bus pass in Takayama');G.move+=line('Takayama town buses (optional): up to '+tp2+' two-day pass'+(tp2>1?'es':''),y(0)+'–'+y(tv2),'<small>'+esc(tb.src)+', checked '+tb.checked+'</small> <a class="bkl" href="/takayama-pocket?src=budget">Takayama Pocket Guide →</a>');}
 if(S.nhk){var hs3=D.hkBus,hsd=Math.max(0,S.nhk-S.hb),hsv=hsd*2*(hs3.a*ad+hs3.c*ch);hi+=hsv;G.move+=line('Hakuba Valley shuttle (Line-V): '+(hsd?'up to 2 rides a day for '+hsd+' day'+(hsd>1?'s':''):'free on your lift pass days'),hsd?y(0)+'–'+y(hsv):y(0),'<small>'+esc(hs3.src)+', checked '+hs3.checked+'</small> <a class="bkl" href="/blog/hakuba?src=budget">Hakuba guide →</a>');}
 if(S.nf){var fd=D.fukuokaDay,fv=S.nf*(fd.a*ad+fd.c*ch);sum+=fv;G.move+=line('Fukuoka subway: '+S.nf+' one-day pass'+(S.nf>1?'es':''),y(fv),'<small>'+esc(fd.src)+', checked '+fd.checked+reg(fd)+'</small> <a class="bkl" href="/hakata-pocket?src=budget">Hakata Pocket Guide →</a>');}
 if(S.tx){var tl=S.tx*cars*D.taxi.lo,th=S.tx*cars*D.taxi.hi;lo+=tl;hi+=th;G.move+=line('Taxi rides in town: '+S.tx+' ride'+(S.tx>1?'s':'')+(cars>1?' × '+cars+' cars':''),y(tl)+'–'+y(th),src(D.taxi.src,D.taxi.url));}
 if(document.getElementById('jr').value==='1'){var j=D.jrpass,v=j.a*ad+j.c*ch;sum+=v;G.rail+=line('Japan Rail Pass, 7 days',y(v),src(j.src,j.url)+bk('jrpass'));}
 [['dn','Tokyo Disneyland'],['ds','Tokyo DisneySea']].forEach(function(P){var nd=S[P[0]];if(!nd)return;var d=D.disney,dc=D.disneyChild,ga=S.ad,kid=(dc.c*ch+dc.j*tn)*nd,dl=d.lo*ga*nd+kid,dh=d.hi*ga*nd+kid;lo+=dl;hi+=dh;
  var who=[ga+' adult'+(ga>1?'s':''),tn?tn+' teen'+(tn>1?'s':''):'',ch?ch+' child'+(ch>1?'ren':''):''].filter(Boolean).join(' + ');
  G.exp+=line(P[1]+': '+who+' × '+nd+' day'+(nd>1?'s':''),y(dl)+'–'+y(dh),'<small>Adults: '+esc(d.src)+', checked '+d.checked+''+reg(d)+''+(tn||ch?'. '+esc(dc.src).charAt(0).toUpperCase()+esc(dc.src).slice(1)+'.':'')+(inf?' Under 4: free; ages 4 and 5 pay the child price.':'')+'; one park a day, tickets are dated, so book ahead</small>'+bk('parks'));});
 if(document.getElementById('sanrio').value==='1'){var r=D.sanrio,sn=ad+ch,sl=r.lo*sn,sh=r.hi*sn;lo+=sl;hi+=sh;
  G.exp+=line('Sanrio Puroland: '+sn+' × '+y(r.lo)+'–'+y(r.hi),y(sl)+'–'+y(sh),'<small>'+esc(r.src)+', checked '+r.checked+(inf?'. Little ones aged 3 to 5 also need a ticket.':'')+'</small>'+bk('sanrio'));}
 if(S.us){var u=D.usj,ul=u.a*ad*S.us;sum+=ul;if(ch)miss.push('Children\'s USJ tickets');G.exp+=line('Universal Studios Japan: '+ad+' × from '+y(u.a)+' × '+S.us+' day'+(S.us>1?'s':''),'from '+y(ul),'<small>'+esc(u.src)+', checked '+u.checked+reg(u)+'</small>'+kl('https://klook.tpo.lu/zfzbTTzX','usj'));}
 Object.keys(D.sights).forEach(function(k){if(!S[k])return;var d=D.sights[k],v=sgt(k),gl=' <a class="bkl" href="'+d.g+'?src=budget">'+esc(d.gn)+' →</a>';
  if(d.np){G.exp+=line(d.t,'not priced yet','<small>'+esc(d.src)+'</small>'+gl);return;}
  if(v[1]>v[0]){lo+=v[0];hi+=v[1];}else sum+=v[0];
  if(d.mi&&S.in)miss.push(d.mi);
  G.exp+=line(d.t,d.free?'Free':rng(v[0],v[1]),'<small>'+esc(d.src)+', checked '+(d.ck||D.sightsChecked)+(d.x&&!d.free?'; '+esc(d.x):'')+'</small>'+(d.q?gyg(d.q,k):'')+gl);});
 if(S.hp){var hq=Math.round(D.harrypotter.usd*D.usdJpy/100)*100,hv=hq*ad;sum+=hv;if(ch)miss.push('Children\'s Harry Potter tour tickets');G.exp+=line('Harry Potter Studio Tour Tokyo: '+ad+' × from '+y(hq),'from '+y(hv),'<small>'+esc(D.harrypotter.src)+', checked '+D.harrypotter.checked+'; converted at about '+D.usdJpy+' yen to the dollar</small>'+kl('https://klook.tpx.li/tLhdQgTk','harrypotter','See tickets'));}
 var TR=D.tours,tp=ad+ch,TS='<small>'+esc(TR.src)+'; converted at about '+D.usdJpy+' yen to the dollar</small>';
 if(S.bl){var v0=usdY(TR.bl)*tp;sum+=v0;G.exp+=line('teamLab Borderless, Azabudai Hills: '+tp+' × from '+y(usdY(TR.bl)),'from '+y(v0),TS+kl('https://klook.tpo.lu/82rpzXYP','teamlab-borderless','See tickets'));}
 if(S.kn){var v1=usdY(TR.kn)*tp;sum+=v1;G.exp+=line('Kyoto, Nara and Fushimi Inari day tour: '+tp+' × from '+y(usdY(TR.kn)),'from '+y(v1),TS+kl('https://klook.tpx.li/HVuOouMJ','tour-kyoto-nara','See the tour'));}
 if(S.fh){var v2=usdY(TR.fh)*tp;sum+=v2;G.exp+=line('Mt Fuji and Hakone day tour from Tokyo: '+tp+' × from '+y(usdY(TR.fh)),'from '+y(v2),TS+kl('https://klook.tpx.li/qKxn8RwK','tour-fuji-hakone','See the tour'));}
 if(S.pv){var pcs=Math.ceil((ad+ch+inf)/4),v3=usdY(TR.pv)*pcs;sum+=v3;G.exp+=line('Private car with driver, Mt Fuji, Hakone or Nikko: '+pcs+' car'+(pcs>1?'s':'')+' × from '+y(usdY(TR.pv)),'from '+y(v3),'<small>'+esc(TR.src)+'; we assume one car per 4 people, so check the seats for your group; converted at about '+D.usdJpy+' yen to the dollar</small>'+kl('https://klook.tpo.lu/6ozHPPNR','private-car-fuji','See the car'));}
 if(S.su){var v4=usdY(TR.su)*tp;sum+=v4;G.exp+=line('Sumo morning practice, Tokyo: '+tp+' × from '+y(usdY(TR.su)),'from '+y(v4),TS+kl('https://klook.tpo.lu/GmeJ3LGn','sumo','See the session'));}
 if(S.tl){var tq=D.teamlab,tm=ad+ch;lo+=tq.lo*tm;hi+=tq.hi*tm;G.exp+=line('teamLab Planets: '+tm+' × about '+y(tq.lo)+'–'+y(tq.hi),y(tq.lo*tm)+'–'+y(tq.hi*tm),'<small>'+esc(tq.src)+'</small>'+gyg('teamlab planets tickets','teamlab'));}
 if(S.sk){var k2=D.shibuyasky,sl2=k2.lo*ad+k2.c*ch,sh2=k2.hi*ad+k2.c*ch;lo+=sl2;hi+=sh2;G.exp+=line('Shibuya Sky: '+ad+' × '+y(k2.lo)+'–'+y(k2.hi)+(ch?', '+ch+' × '+y(k2.c):''),y(sl2)+'–'+y(sh2),'<small>'+esc(k2.src)+', checked '+k2.checked+reg(k2)+'</small>'+gyg('shibuya sky','shibuyasky'));}
 if(S.tr){var t2=D.skytree,tl2=t2.alo*ad+t2.clo*ch,th2=t2.ahi*ad+t2.chi*ch;lo+=tl2;hi+=th2;G.exp+=line('Tokyo Skytree: '+ad+' adult'+(ad>1?'s':'')+(ch?' + '+ch+' child'+(ch>1?'ren':''):''),y(tl2)+'–'+y(th2),'<small>'+esc(t2.src)+', checked '+t2.checked+'; teens 12 to 14 pay the child price'+reg(t2)+'</small>'+gyg('tokyo skytree','skytree'));}
 if(S.gh){var g2=D.ghibli,gl2=g2.a*S.ad+g2.t*tn+g2.c*ch,gh2=gl2+g2.i*inf;lo+=gl2;hi+=gh2;G.exp+=line('Ghibli Museum, Mitaka',y(gl2)+(gh2>gl2?'–'+y(gh2):''),'<small>'+esc(g2.src)+', checked '+g2.checked+reg(g2)+'</small>');}
 if(S.mj){var mq=D.miyajima,mlo=S.ad*(2*mq.tram[0]+2*mq.ferry[0]+mq.tax+mq.shrine[0])+tn*(2*mq.tram[0]+2*mq.ferry[0]+mq.tax+mq.shrine[1])+ch*(2*mq.tram[1]+2*mq.ferry[1]+mq.tax+mq.shrine[2]),mhi=mlo+(S.ad+tn)*mq.rope[0]+ch*mq.rope[1];lo+=mlo;hi+=mhi;G.exp+=line('Miyajima day trip from Hiroshima (tram, ferry, visitor tax, shrine; ropeway optional)',y(mlo)+'–'+y(mhi),'<small>'+esc(mq.src)+', checked '+mq.checked+'</small> <a class="bkl" href="/miyajima-pocket?src=budget">Miyajima Pocket Guide →</a>');}
 if(S.ns){var nq=D.nagasaki,nlo=S.ad*nq.base[0]+tn*nq.base[1]+ch*nq.base[2],nhi=nlo+S.ad*nq.extra[0]+tn*nq.extra[1]+ch*nq.extra[2];lo+=nlo;hi+=nhi;G.exp+=line('Nagasaki day trip from Fukuoka (tram day ticket, Atomic Bomb Museum, Glover Garden; Dejima, Oura and the ropeway optional)',y(nlo)+'–'+y(nhi),'<small>'+esc(nq.src)+', checked '+nq.checked+'</small> <a class="bkl" href="/blog/nagasaki-day-trip?src=budget">Nagasaki day trip guide →</a>');}
 if(S.bp){var bq=D.beppu,blo=S.ad*bq.base[0]+tn*bq.base[1]+ch*bq.base[2],bhi=blo+S.ad*bq.extra[0]+tn*bq.extra[1]+ch*bq.extra[2];lo+=blo;hi+=bhi;G.exp+=line('Beppu day trip from Fukuoka (the seven hells, a day bus pass; Takegawara sand bath optional)',y(blo)+'–'+y(bhi),'<small>'+esc(bq.src)+', checked '+bq.checked+'</small> <a class="bkl" href="/blog/beppu-hells?src=budget">Beppu Hells guide →</a>');}
 if(S.pk){var pq=D.peacepark,plo=S.ad*pq.base[0]+tn*pq.base[1]+ch*pq.base[2],phi=plo+S.ad*pq.extra[0]+tn*pq.extra[1]+ch*pq.extra[2];lo+=plo;hi+=phi;G.exp+=line('Hiroshima Peace Memorial Park (tram there and back, the museum; audio guide and Orizuru Tower optional)',y(plo)+'–'+y(phi),'<small>'+esc(pq.src)+', checked '+pq.checked+'</small> <a class="bkl" href="/blog/hiroshima-peace-park?src=budget">Peace Memorial Park guide →</a>');}
 if(S.sg){var sq2=sgCost();lo+=sq2[0];hi+=sq2[1];if(ch&&!S.th)miss.push('Children\'s fare on the Shirakawa-go bus');G.exp+=line('Shirakawa-go day trip from Kanazawa or Takayama (highway bus both ways; the open-air museum optional)',sq2[1]>sq2[0]?y(sq2[0])+'–'+y(sq2[1]):y(sq2[0]),'<small>'+(S.th?'The bus is covered by your Takayama-Hokuriku pass (reserve a seat). ':'')+esc(D.shirakawago.src)+', checked '+D.shirakawago.checked+'</small> <a class="bkl" href="/blog/shirakawa-go?src=budget">Shirakawa-go guide →</a>');}
 if(S.kr){var kq2=D.kenrokuen.a*S.ad+D.kenrokuen.c*(tn+ch);sum+=kq2;G.exp+=line('Kenrokuen Garden, Kanazawa',y(kq2),'<small>'+esc(D.kenrokuen.src)+', checked '+D.kenrokuen.checked+'</small> <a class="bkl" href="/blog/kanazawa-station-guide?src=budget">Kanazawa guide →</a>');}
 if(S.jy){var jq2=D.jinya.a*S.ad;sum+=jq2;G.exp+=line('Takayama Jinya',y(jq2),'<small>'+esc(D.jinya.src)+', checked '+D.jinya.checked+'</small> <a class="bkl" href="/blog/takayama-station-guide?src=budget">Takayama guide →</a>');}
 if(S.hn){var hq4=D.hidanosato.a*ad+D.hidanosato.c*ch;sum+=hq4;G.exp+=line('Hida no Sato (Hida Folk Village), Takayama',y(hq4),'<small>'+esc(D.hidanosato.src)+', checked '+D.hidanosato.checked+'</small> <a class="bkl" href="/blog/takayama-station-guide?src=budget">Takayama guide →</a>');}
 // Nagoya (2 Dec 2026): Ghibli Park (Premium or Standard, weekday to weekend), LEGOLAND (not priced), Nagoya Castle, SCMAGLEV
 if(S.gp){var gq=gpCost(),gv=S.gp===2?'Standard':'Premium';lo+=gq[0];hi+=gq[1];G.exp+=line('Ghibli Park, '+gv+' day pass: weekday to weekend',y(gq[0])+'–'+y(gq[1]),'<small>'+esc(D.ghibliPark[S.gp===2?'s':'p'].t)+'; '+esc(D.ghibliPark.src)+', checked '+D.ghibliPark.checked+(inf?'; little ones: under 4 free, 4 and 5 pay the child price':'')+'</small><small>'+esc(D.ghibliPark.buy)+'</small> <a class="bkl" href="/blog/nagoya-station-guide?src=budget">Nagoya guide →</a>');}
 if(S.lj){var lq=ljCost();lo+=lq[0];hi+=lq[1];G.exp+=line('LEGOLAND Japan, Nagoya: 1-day tickets',y(lq[0])+'–'+y(lq[1]),'<small>'+esc(D.legoland.src)+', checked '+D.legoland.checked+(S.in?'; under 3: not priced on the ticket page':'')+'</small> <a class="bkl" href="/blog/nagoya-station-guide?src=budget">Nagoya guide →</a>');}
 if(S.nc){var nq3=ncCost();if(nq3[1]>nq3[0]){lo+=nq3[0];hi+=nq3[1];}else sum+=nq3[0];G.exp+=line('Nagoya Castle and the Hommaru Palace',rng(nq3[0],nq3[1]),'<small>'+esc(D.ngCastle.src)+', checked '+D.ngCastle.checked+(tn?'; teens of junior high age are free, senior high pay the adult price':'')+'</small> <a class="bkl" href="/blog/nagoya-station-guide?src=budget">Nagoya guide →</a>');}
 if(S.mg){var mq3=mgCost();if(mq3[1]>mq3[0]){lo+=mq3[0];hi+=mq3[1];}else sum+=mq3[0];G.exp+=line('SCMAGLEV and Railway Park, Nagoya',rng(mq3[0],mq3[1]),'<small>'+esc(D.scmaglev.src)+', checked '+D.scmaglev.checked+(inf?'; under 3 free':'')+'</small> <a class="bkl" href="/blog/nagoya-station-guide?src=budget">Nagoya guide →</a>');}
 if(S.hb){var hl4=liftCost(S.hb);sum+=hl4;G.exp+=line('Hakuba Valley All-Mountain lift pass: '+S.hb+' day'+(S.hb>1?'s':'')+', '+ad+' adult'+(ad>1?'s':'')+(ch?' + '+ch+' child'+(ch>1?'ren':''):''),y(hl4),'<small>'+esc(D.hakubaLift.src)+', checked '+D.hakubaLift.checked+'</small> <a class="bkl" href="/blog/hakuba?src=budget">Hakuba guide →</a>');}
 if(S.yt)G.exp+=line('Fukuoka yatai night','In your food budget','<small>no official typical spend: each stall shows its prices on the menu (a city rule); bring cash, as some stalls take no cards; order a drink and a dish each</small> <a class="bkl" href="/blog/fukuoka-yatai?src=budget">Fukuoka yatai guide →</a>');
 Object.keys(FT).forEach(function(k){if(!S[k])return;var f=FT[k],v=ftc(k),kids=S.tn+S.ch+S.in;if(v[1]>v[0]){lo+=v[0];hi+=v[1];}else sum+=v[0];
  G.exp+=line(f[0]+': one tour',rng(v[0],v[1]),'<small>Per adult, from: '+f[1].map(function(t){return t[0]+' '+t[2].toLocaleString('en-US')+' yen'+(t[3]?'':' (everyone 20 and over)');}).join(', ')+'. On the all-ages tours children 3 to 12 pay half, 2 and under free, 13 and up the adult price. The tour operator\'s own prices, checked '+FTCK+(kids?'; the range counts only the tours your whole group can join':'; the range runs from the cheapest tour to the dearest')+'</small>'+f[1].map(function(t){return ar(t[1],t[0]);}).join(''));});
 if(S.np)G.exp+=line('Nara Park and its deer','Free','<small>the park is free; deer crackers are sold in the park</small>');
 if(S.fi)G.exp+=line('Fushimi Inari Taisha, Kyoto','Free','<small>the shrine and its gates are free to walk</small>');
 if(document.getElementById('zoo').value==='1'){var z=D.uenozoo,v=z.a*ad;sum+=v;G.exp+=line('Ueno Zoo: '+ad+' × '+y(z.a)+(ch||inf?' (children up to 6th grade free)':''),y(v),'<small>'+esc(z.src)+', checked '+z.checked+''+reg(z)+'</small>');}
 // Shinkansen between Tokyo and Kyoto: one ride if the trip flies into one and out of the other, else there and back
 var jrp=document.getElementById('jr').value==='1';
 var SHN=shin();if(SHN.on&&!jrp){lo+=SHN.lo;hi+=SHN.hi;
  G.rail+=line('Shinkansen: '+SHN.route.join(' → '),y(SHN.lo)+'–'+y(SHN.hi),'<small>Per adult one way: '+SHN.legs.map(function(l){return l.a+' – '+l.b+' '+l.f[0].toLocaleString('en-US')+' yen';}).join(', ')+'. '+esc(SHN.sk.src)+', checked '+SHN.sk.checked+(inf?'; under 6 free on a lap':'')+'</small>'+bk('shinkansen'));}
 if(S.nt&&kan&&jrp)G.rail+=line('Shinkansen Tokyo ⇄ Kyoto','with the pass','<small>The Japan Rail Pass covers Hikari and Kodama trains; Nozomi needs an extra ticket (4,960 yen per ride between Tokyo and Kyoto, japanrailpass.net, checked 24 Nov 2026).</small>');
 if(S.nf&&(S.nt||kan)){var HB=D.hakata,fk=S.no?'no':S.nk?'nk':'nt',fn={no:'Shin-Osaka',nk:'Kyoto',nt:'Tokyo'}[fk],hp=HB.nm[fk],fr2=(arr.value==='fukuoka')!==(dep.value==='fukuoka')?1:2;
  if(jrp)G.rail+=line('Shinkansen '+fn+' ⇄ Hakata (Fukuoka)','with the pass','<small>The Japan Rail Pass covers Sakura, Hikari and Kodama trains; Nozomi and Mizuho need an extra ticket ('+y(hp[0])+' per ride from '+fn+', children '+y(hp[1])+'; '+esc(HB.src)+').</small>');}
 if(S.sm){var smv=D.sim.a*ad;sum+=smv;G.pre+=line('Travel SIM card: '+ad+' × from '+y(D.sim.a),'from '+y(smv),'<small>'+esc(D.sim.src)+', checked '+D.sim.checked+'; one per adult and teen</small>'+sak('sim','Get a travel SIM'));}
 if(S.nhr&&(S.nt||kan||S.nf)){var HN=D.hiroNm,hk2=S.no||S.nk?'no':S.nt?'nt':'',hfr=hk2==='no'?'Shin-Osaka':'Tokyo';
  if(jrp)G.rail+=line('Shinkansen to and from Hiroshima','with the pass','<small>The Japan Rail Pass covers Hikari, Sakura and Kodama trains; Nozomi and Mizuho need an extra ticket'+(hk2?' ('+y(HN[hk2][0])+' per ride from '+hfr+(HN[hk2][1]?', children '+y(HN[hk2][1]):'')+'; '+esc(HN.src)+')':'')+'.</small>');}
 // Central Japan (1 Dec 2026): the two area passes, then each leg; a leg a pass covers says so instead of a price
 if(S.ha){var av=D.archPass.a*ad+D.archPass.c*ch;sum+=av;G.rail+=line('Hokuriku Arch Pass, 7 days',y(av),'<small>'+esc(D.archPass.src)+', checked '+D.archPass.checked+'</small>');}
 if(S.th){var thv=D.thPass.a*ad+D.thPass.c*ch;sum+=thv;G.rail+=line('Takayama-Hokuriku Area Tourist Pass, 5 days',y(thv),'<small>'+esc(D.thPass.src)+', checked '+D.thPass.checked+'</small>');}
 if(S.nkz&&S.nt){if(jrp||S.ha)G.rail+=line('Hokuriku Shinkansen Tokyo ⇄ Kanazawa','with the pass','<small>'+(S.ha?'The Hokuriku Arch Pass covers reserved seats Tokyo - Tsuruga':'The Japan Rail Pass covers the Kagayaki and Hakutaka trains')+'; about 2 h 30 min.</small>');
  else G.rail+=line('Hokuriku Shinkansen Tokyo ⇄ Kanazawa',NPH,'<small>the regular fare was not on any official page we read (1 Dec 2026); a JR ticket machine or JR East\'s booking site shows it. About 2 h 30 min. The Japan Rail Pass and the Hokuriku Arch Pass cover this train.</small>');}
 if(S.nkz&&kan){var kk=S.nk?'nk':'no',kf=kk==='nk'?'Kyoto':'Osaka',ow=D.hokuOneWay[kk],kr2=S.nt?1:2;
  if(jrp||S.ha||S.th)G.rail+=line('Kanazawa ⇄ '+kf+' (Thunderbird and Shinkansen, change at Tsuruga)','with the pass','<small>'+(S.ha?'The Hokuriku Arch Pass':S.th?'The Takayama-Hokuriku pass':'The Japan Rail Pass')+' covers it.</small>');
  else{var owv=kr2*(ow[0]*ad+ow[1]*ch);sum+=owv;G.rail+=line('Kanazawa ⇄ '+kf+': '+kr2+' ride'+(kr2>1?'s':'')+' each, visitor one-way ticket',y(owv),'<small>'+esc(D.hokuOneWay.src)+', checked '+D.hokuOneWay.checked+'</small>');}}
 if(S.nkz&&S.nty){if(S.th)G.rail+=line('Highway bus Kanazawa ⇄ Takayama','with the pass','<small>The Takayama-Hokuriku pass covers the Nohi bus; reserve a seat.</small>');
  else{var ktv=D.kzTy.a*ad;sum+=ktv;if(ch)miss.push('Children\'s fare on the Kanazawa - Takayama bus');G.rail+=line('Highway bus Kanazawa ⇄ Takayama: 1 ride each',y(ktv),'<small>'+esc(D.kzTy.src)+', checked '+D.kzTy.checked+'</small>');}}
 if(S.nng){var NR=D.ngRail;if(jrp)G.rail+=line('Shinkansen to and from Nagoya','with the pass','<small>The Japan Rail Pass covers Hikari and Kodama trains; Nozomi needs an extra ticket: '+esc(NR.src)+', checked '+NR.checked+'. '+esc(NR.time).charAt(0).toUpperCase()+esc(NR.time).slice(1)+'.</small> <a class="bkl" href="/blog/nagoya-station-guide?src=budget">Nagoya guide →</a>');}
 // Takayama: from Nagoya when the trip has Nagoya nights (2 Dec 2026), otherwise from wherever the trip comes from
 if(S.nty&&(S.nt||kan||S.nhr||S.nf||S.nng||!S.nkz)){if(jrp||S.th)G.rail+=line(S.nng?'Hida limited express Nagoya ⇄ Takayama':'Train to and from Takayama','with the pass','<small>'+(S.th?'The Takayama-Hokuriku pass':'The Japan Rail Pass')+' covers the Hida limited express from Nagoya (about 2 h 20).</small>');
  else G.rail+=line(S.nng?'Hida limited express Nagoya ⇄ Takayama':'Getting to and from Takayama',NPH,'<small>'+esc(D.tyFrom.src)+', checked '+D.tyFrom.checked+'.</small> <a class="bkl" href="/blog/takayama-station-guide?src=budget">Takayama guide →</a>');}
 if(S.nhk){if(jrp||S.ha)G.rail+=line('Shinkansen Tokyo ⇄ Nagano','with the pass','<small>'+(S.ha?'The Hokuriku Arch Pass covers reserved seats on the Hokuriku Shinkansen':'The Japan Rail Pass covers the Hokuriku Shinkansen')+'; about 1 h 20 to 1 h 35. Not the bus to Hakuba.</small>');
  else G.rail+=line('Shinkansen Tokyo ⇄ Nagano',NPH,'<small>the regular fare was not on any official page we read (1 Dec 2026); a JR ticket machine or JR East\'s booking site shows it. About 1 h 20 to 1 h 35. The Japan Rail Pass and the Hokuriku Arch Pass cover this train.</small>');
  var nb=D.nagBus,nbl=2*(nb.lo*ad+nb.lo/2*ch),nbh=2*(nb.hi*ad+nb.hi/2*(ch+inf));lo+=nbl;hi+=nbh;G.rail+=line('Express bus Nagano ⇄ Hakuba: 2 rides each',y(nbl)+'–'+y(nbh),'<small>'+esc(nb.src)+', checked '+nb.checked+(inf?'; the top of the range counts little ones aged 1 and over at the child fare':'')+'</small> <a class="bkl" href="/blog/hakuba?src=budget">Hakuba guide →</a>');}
 var wdays=nsum()+1;if(S.wf){var wfv=D.wifi.day*wdays;sum+=wfv;G.pre+=line('Pocket Wi-Fi for the group: 1 device × '+wdays+' days × from '+y(D.wifi.day),'from '+y(wfv),'<small>'+esc(D.wifi.src)+', checked '+D.wifi.checked+'; one device for every phone</small>'+sak('wifi','Rent a pocket Wi-Fi'));}
 var tx=D.tax.each*ppl;sum+=tx;G.pre+=line('Departure tax: '+ppl+' × '+y(D.tax.each),y(tx),'<small>JNTO, checked '+CH+'; check JNTO for who is exempt'+reg(D.tax)+'</small>');
 // the reader's own numbers
 var hs=document.getElementById('hstyle').value,fs=document.getElementById('fstyle').value,H=D.hotelStyles[hs],F=D.foodStyles[fs];
 var fr=document.getElementById('from').value,hot=hs==='own'?num('hotel'):0,food=fs==='own'?num('food'):0,fly=fr==='own'?num('fly'):0,own='',hotDone=!!hot,foodDone=!!food,flyDone=!!fly;
 if(hot){G.stay+=line('Hotel: '+nights+' nights × '+y(hot),y(hot*nights),hotLinks());sum+=hot*nights;}
 if(H&&H.by&&nights){var hl=0,hh2=0,hw=[];CK.forEach(function(k){if(S[k]){hl+=H.by[k][0]*S.rm*S[k];hh2+=H.by[k][1]*S.rm*S[k];hw.push(S[k]+' in '+D.areaNames[k]);}});lo+=hl;hi+=hh2;hotDone=true;G.stay+=line('Hotel, '+esc(H.name.toLowerCase())+': '+S.rm+' room'+(S.rm>1?'s':'')+', '+nights+' night'+(nights>1?'s':''),y(hl)+'–'+y(hh2),'<small>'+esc(hw.join(', '))+'; '+esc(D.styleNote)+'</small>'+hotLinks());}
 if(food){G.stay+=line('Food: '+(ad+ch+inf)+' people × '+days+' days × '+y(food),y(food*ppl*days));sum+=food*ppl*days;}
 if(F&&F.lo){var fw=ad+(ch+inf)/2,fl=Math.round(F.lo*fw*days),fh2=Math.round(F.hi*fw*days);lo+=fl;hi+=fh2;foodDone=true;G.stay+=line('Food, '+esc(F.name.toLowerCase())+': '+ppl+' '+(ppl>1?'people':'person')+' × '+days+' days',y(fl)+'–'+y(fh2),'<small>'+y(F.lo)+'–'+y(F.hi)+' per adult per day, three meals including breakfast'+(ch+inf?'; children about half':'')+'; '+esc(D.foodNote)+'</small>');}
 if(fly){G.fly+=line('Flights',y(fly),bk('flights'));sum+=fly;}
 if(FARE&&fr&&fr!=='own'){var fp=ppl,fl2=FARE.lo*fp,fh3=FARE.hi*fp;lo+=fl2;hi+=fh3;flyDone=true;G.fly+=line('Flights, economy return: '+fp+' × '+y(FARE.lo)+'–'+y(FARE.hi),y(fl2)+'–'+y(fh3),'<small>Recent fares found in flight searches, checked '+esc(dt(FARE.checked))+'. Babies under 2 usually pay much less; fares change daily.</small>'+bk('flights'));}
 // what is not priced
 var np='';
 FLYOK=flyDone;if(!flyDone)G.fly+=line('Flights','<span class="np">city not selected yet</span>','<small>select your city in the Flight tab, or type your fare</small>'+bk('flights','Search flights')+'<a class="bkl" href="#mtabs" data-tabgo="flight">Select your city ↑</a>');
 if(!hotDone)G.stay+=line('Hotels','<span class="np">not priced</span>','<small>choose a hotel level in the Stays tab</small>');
 if(!foodDone)G.stay+=line('Food and drinks','<span class="np">not priced</span>','<small>choose a food style in the Food tab</small>');
 (function(){var some=S.dn||S.ds||document.getElementById('sanrio').value==='1';G.exp+=line(some?'Other theme parks and tickets':'Theme parks and tickets','<span class="np">'+(some?'optional':'not selected yet')+'</span>',bk('parks','See tickets')+'<a class="bkl" href="#mtabs" data-tabgo="fun">'+(some?'Add another park':'Select a park')+' ↑</a>');})();
 if(S.es){var ep=D.esim.plans.filter(function(x){return x[0]>=days;})[0]||D.esim.plans[D.esim.plans.length-1],en=Math.max(1,Math.ceil(days/ep[0])),ev=Math.round(ep[2]*en*ad*D.usdJpy/10)*10;sum+=ev;
 G.pre+=line('eSIM data: '+ad+' phone'+(ad>1?'s':'')+' × '+(en>1?en+' × ':'')+ep[1]+' GB, '+ep[0]+' days',y(ev),'<small>US$'+(ep[2]%1?ep[2].toFixed(2):ep[2])+' each, '+esc(D.esim.src)+'; one per adult and teen; at about ¥'+D.usdJpy+' to US$1</small><small>Need a Japanese phone number, to book restaurants, ryokan or ski lessons by phone (many places book up over New Year)? A travel eSIM with a Japanese number and calls costs more and needs an in-person ID check when you collect it, as its provider states.</small>'+bk('esim')+sak('phone','eSIM with a phone number'));}   // the phone-number tip (owner, 1 Dec 2026, from the provider's December note)
 if(S.ins){var il=Math.round(D.insurance.lo*days*ad*D.usdJpy/100)*100,ih=Math.round(D.insurance.hi*days*ad*D.usdJpy/100)*100;lo+=il;hi+=ih;
 G.pre+=line('Travel medical insurance: '+ad+' × '+days+' days',y(il)+'–'+y(ih),'<small>'+esc(D.insurance.src)+(ch+inf?'; ask about children':'')+'; at about ¥'+D.usdJpy+' to US$1</small><small class="swcode">🎁 '+esc(D.swReward)+'</small>'+bk('insurance','Get a quote'));}
 if(S.nh&&(S.nt||S.nk))G.move+=line('Getting to Hokkaido (usually a domestic flight)','<span class="np">not priced</span>');
 miss.forEach(function(m){G.move+=line(esc(m),'<span class="np">not priced yet</span>');});
  // each section shows its own lines and subtotal (from the line amounts); the summary card adds them up
  function grp(t,x){return x?'<div class="grp">'+t+'</div>'+x:'';}
  var all=G.exp+G.fly+G.stay+G.rail+G.move+G.pre,npn=(all.match(/class="np"/g)||[]).length;
  var tlo=sum+lo,thi=sum+hi,tv=y(tlo)+(thi>tlo?'–'+y(thi).replace(/^(Rp|[¥$₹₱])/,''):'');TOT={lo:Math.round(tlo),hi:Math.round(thi),ppl:ppl,nights:nights};window.PS_TOT=TOT;if(window.qkR)window.qkR();
  h='<div class="rhead ihead"><span class="rico" aria-hidden="true">'+(window.__ICON||{}).bag+'</span><div><h2>Your trip, itemised</h2><p>Check each price, then book. Booking links are partner links: we may earn a commission, at no cost to you.</p></div></div>'+grp('Things to do',G.exp)+grp('Flights, hotel and food',G.fly+G.stay)+grp('Getting around',G.rail+G.move)+grp('Before you go',G.pre)+'<div class="rsum total" id="total"><p class="printsum">'+esc(summary())+'</p><div><span>👨‍👩‍👧‍👦 Who and how long</span><span>'+ppl+' '+(ppl>1?'people':'person')+' · '+nights+' night'+(nights>1?'s':'')+'</span></div>'+
    '<div><span>🙋 Per person</span><span>'+(thi>tlo?'about '+abt((tlo+thi)/2/Math.max(1,ppl)):y(tlo/Math.max(1,ppl)))+'</span></div>'+(npn?'<div class="soft"><span>Not priced yet</span><span>'+npn+' item'+(npn>1?'s':'')+'</span></div>':'')+
    '<div class="gt"><span>Estimated total</span><span>'+(thi>tlo?'About '+abt((tlo+thi)/2):tv)+'</span></div>'+(thi>tlo?'<p class="tnote">Likely between <b>'+tv+'</b>. Hotel and some other prices change with the season, so check the final price when you book.</p>':'')+(flyDone?'':'<p class="tnote nofly">✈️ <b>Flights are not included yet.</b> <a href="#mtabs" data-tabgo="flight">Pick your city</a> to add them.</p>')+(CUR!=='JPY'?'<p class="tnote">Rates: about ¥'+D.usdJpy+' = US$1, '+(CUR==='PHP'?'¥'+D.phpJpy+' = ₱1':CUR==='IDR'?'¥1 = Rp'+D.idrPerJpy:'¥'+D.inrJpy+' = ₹1')+'</p>':'')+'</div>';
  if(%%TOURS%%)h+='<div class="grp">Prefer one booking?</div><div class="two"><div><span>A guided multi-day tour: hotels, trains and a guide arranged by the tour company. Flights are usually separate. Compare its price with your budget above.</span>'+go(ch||inf?'tours_family':'tours')+'</div></div>';
  document.getElementById('res').innerHTML=h;
  var cc=CURS[CUR];function k(n){n=n/cc[1];if(CUR==='INR'&&n>=99500)return (n/1e5).toFixed(n>=1e6?1:2).replace(/\.?0+$/,'')+'L';return n>=995000?(n/1e6).toFixed(CUR==='IDR'?1:2).replace(/\.?0+$/,'')+'M':n>=1e4?Math.round(n/1000)+'K':Math.round(n).toLocaleString('en-US');}var tmid=Math.round((tlo+thi)/2/1000)*1000;document.getElementById('barv').textContent=(thi>tlo?'≈ ':'')+cc[0]+k(tmid);document.getElementById('barr').textContent=thi>tlo?cc[0]+k(tlo)+'–'+k(thi):'';document.getElementById('barv').setAttribute('data-full',tv);document.getElementById('barfull').textContent=thi>tlo?'About '+abt((tlo+thi)/2):y(tlo);document.getElementById('tpp').textContent=ppl+' people · '+nights+' nights';document.getElementById('tper').textContent='about '+y(Math.round(tmid/Math.max(1,ppl)/100)*100)+' / person';
  // the sources are named, not linked: no outbound links except partner links (owner, 30 Nov 2026; tools/w97_no_outbound_links.py)
  document.getElementById('srclist').innerHTML=SRC.filter(function(x,i){return x[0]&&!SRC.slice(0,i).some(function(y){return y[0]===x[0];});}).map(function(x){return '<li>'+esc(x[0])+'</li>';}).join('');
  sync();items();kidsUI();if(TAB==='review')rrows();var bb=document.getElementById('bar');if(bb.getAttribute('data-v')!==tv){bb.setAttribute('data-v',tv);bb.classList.remove('tick');void bb.offsetWidth;bb.classList.add('tick');}
 
 saveUrl();
}
document.getElementById('res').addEventListener('click',function(e){var a=e.target.closest('[data-go]');if(!a)return;track('link',a.getAttribute('data-go'));});
(function(){var a=document.getElementById('pkg');if(!a||!%%TOURS%%)return;a.hidden=false;setTimeout(function(){var i=(window.__ICON||{}).people;if(i)document.getElementById('pkgi').innerHTML=i;},0);a.addEventListener('click',function(){track('link','tours_top');});})();
// the example trips under the calculator (B120): which one was opened
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-ex]');if(!a)return;var h=a.getAttribute('href')||'';track('example',(h.match(/[?&]st=([a-z]+)/)||[])[1]+':'+(h.match(/[?&]ad=(\d+)/)||[])[1]+'a'+(h.match(/[?&]ch=(\d+)/)||[])[1]+'c'+(h.match(/[?&]nt=(\d+)/)||[])[1]+'n');});
// ---- the trip in the address: Copy link, WhatsApp and the email all open this exact budget
var TOT=null,SEL={a:'arr',d:'dep',w:'way',jr:'jr',zo:'zoo',sa:'sanrio',hs:'hstyle',fs:'fstyle',fr:'from'},OWN={ho:'hotel',fo:'food',fl:'fly'};
function qs(){var q=[];Object.keys(S).forEach(function(k){q.push(k+'='+S[k]);});Object.keys(SEL).forEach(function(k){var v=document.getElementById(SEL[k]).value;if(v&&v!=='0')q.push(k+'='+encodeURIComponent(v));});
 Object.keys(OWN).forEach(function(k){var v=num(OWN[k]);if(v)q.push(k+'='+Math.round(v));});q.push('st='+(STYLE||'x'));if(CUR!=='JPY')q.push('cu='+CUR);return q.join('&');}
/* the address keeps where the visitor came from (13 Dec 2026, B266): src, the ad click ids and utm tags stay in front of the
   planner's own values, or GA4 (which reads the address when it loads, after the first save) and Google Ads lose the paid click */
var KEEPQ=(function(){var k=[];try{new URLSearchParams(location.search).forEach(function(v,n){if(/^(src|gclid|gbraid|wbraid|gad_source|gad_campaignid|fbclid|msclkid|utm_[a-z]+)$/.test(n))k.push(encodeURIComponent(n)+'='+encodeURIComponent(v));});}catch(e){}return k.length?k.join('&')+'&':'';})();
function saveUrl(){try{history.replaceState(null,'',location.pathname+'?'+KEEPQ+qs()+location.hash);}catch(e){}}
function summary(){var w=[S.ad+S.tn+' adult'+(S.ad+S.tn>1?'s':'')];if(S.ch)w.push(S.ch+' child'+(S.ch>1?'ren':''));if(S.in)w.push(S.in+' under 6');
 var n=CK.filter(function(k){return S[k];}).map(function(k){return S[k]+' in '+D.areaNames[k];});return 'Japan: '+w.join(', ')+'; '+(n.join(', ')||'no nights yet')+'.';}
function done(){try{return JSON.parse(localStorage.getItem('budgetDone')||'{}')||{};}catch(e){return {};}}
document.getElementById('res').addEventListener('change',function(e){var c=e.target.closest('[data-ck]');if(!c)return;var d=done();if(c.checked)d[c.getAttribute('data-ck')]=1;else delete d[c.getAttribute('data-ck')];
 try{localStorage.setItem('budgetDone',JSON.stringify(d));}catch(x){}c.closest('.ck').classList.toggle('done',c.checked);if(c.checked)track('booked',c.getAttribute('data-ck'));});
var em=document.getElementById('em'),emf=document.getElementById('emf'),emerr=document.getElementById('emerr'),SENT='';
document.getElementById('keep').addEventListener('click',function(e){var b=e.target.closest('[data-sh]');if(!b)return;var k=b.getAttribute('data-sh');track('share',k);
 if(k==='email'){em.hidden=!em.hidden;if(!em.hidden){try{var m=localStorage.getItem('packyEmail');if(m)document.getElementById('emaddr').value=m;}catch(x){}document.getElementById('emaddr').focus();}}});
function post(body){return fetch('/api/email-chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)}).then(function(r){return r.json();});}
function topics(){var t=[];if(S.nt)t.push('tokyo');if(S.nk||S.xkk||S.xfu||S.xnj||S.xas||S.xkm)t.push('kyoto');if(S.no||S.xoc||S.xkv||S.xum||S.xdt)t.push('osaka');if(S.nh)t.push('hokkaido');if(S.nf)t.push('fukuoka');if(S.nhr)t.push('hiroshima');if(S.nng||S.gp||S.lj||S.nc||S.mg)t.push('nagoya');if(S.nkz||S.kr||S.sg)t.push('kanazawa');if(S.nty||S.jy||S.hn)t.push('takayama');if(S.nhk||S.hb)t.push('hakuba');if(S.ns)t.push('nagasaki');if(S.bp)t.push('beppu');if(S.pk)t.push('hiroshima');if(S.yt)t.push('fukuoka');if(S.ftk)t.push('tokyo');if(S.fky)t.push('kyoto');if(S.fos)t.push('osaka');if(S.fhi)t.push('hiroshima');if(S.ftk||S.fky||S.fos||S.fhi)t.push('food_tours');if(S.ch||S.in||S.dn||S.ds||S.lj)t.push('kids');if(document.getElementById('jr').value==='1')t.push('rail_pass');
 if(S.nt&&(S.nk||S.no))t.push('shinkansen');t.push(document.getElementById('arr').value);return t;}
try{var pm=localStorage.getItem('packyEmail');if(pm)document.getElementById('emaddr').value=pm;}catch(x){}
emf.addEventListener('submit',function(e){e.preventDefault();var addr=document.getElementById('emaddr').value.trim(),btn=emf.querySelector('.send');emerr.hidden=true;btn.disabled=true;btn.textContent='Sending…';
 post({kind:'budget',country:'japan',email:addr,q:qs(),lo:TOT&&TOT.lo,hi:TOT&&TOT.hi}).then(function(j){btn.disabled=false;btn.textContent='Email me';
  if(!j||!j.ok){emerr.textContent=(j&&j.error)||'Sorry, that did not work. Please try again.';emerr.hidden=false;track('email','failed');if(window.qkDone){qkDone(false,emerr.textContent);window.qkDone=null;}return;}
  try{localStorage.setItem('packyEmail',addr);}catch(x){}SENT=addr;track('email','sent');ev('budget_email',{});if(window.qkDone){qkDone(true);window.qkDone=null;}
  var TY=[];try{TY=JSON.parse(localStorage.getItem('pkTipsYes')||'[]');}catch(x){}var said=TY.indexOf(addr.toLowerCase())>=0;
  em.innerHTML='<p class="ok">Sent to <b>'+esc(addr)+'</b> ✓ Check your inbox (and the spam folder, just in case).</p>'+(said?'<p class="ok" style="margin-top:10px">You already get our Japan trip tips at this address ✓</p>':'<div class="tipsq" id="tipsq"><p><b>Want reminders for your trip?</b> Pick your travel month and we email you what to sort, and when: cash, IC card and data three weeks before it, your airport Pocket Guide one week before, and three last things as it starts. Plus a few Japan tips over the next week. Only for this trip; stop any time.</p><label for="tipsmo">When do you fly?</label><select id="tipsmo">'+tipMonths()+'</select></div><button type="button" class="tips" id="tipsyes">Yes, remind me</button>');
  if(!said)document.getElementById('tipsyes').addEventListener('click',function(){var t=this;t.disabled=true;var mo=$('tipsmo'),tm=mo?mo.value:'',nw=new Date(),ny=nw.getFullYear()+'-'+('0'+(nw.getMonth()+1)).slice(-2),tl=tm>ny&&mo?mo.options[mo.selectedIndex].text:'';post({update:true,tips:true,from:'budget',country:'japan',email:SENT,topics:topics(),trip:tm}).then(function(r){if(r&&r.ok)ev('budget_tips_yes',{});
   if(r&&r.ok){try{TY.push(SENT.toLowerCase());localStorage.setItem('pkTipsYes',JSON.stringify(TY.slice(-5)));}catch(x){}}
   if(r&&r.ok){var tq=document.getElementById('tipsq');if(tq)tq.remove();}   // the question is answered: only the reply stays
   t.outerHTML=r&&r.ok?'<p class="ok" style="margin-top:10px">Done. Your first Japan trip tip arrives tomorrow'+(tl?', and your reminders before '+esc(tl):'')+' ✓</p>':'<p class="err">'+esc((r&&r.error)||'Sorry, that did not work. Please try again later.')+'</p>';track('tips',r&&r.ok?'yes':'failed');},function(){t.disabled=false;});});
 },function(){btn.disabled=false;btn.textContent='Email me';emerr.textContent='Sorry, that did not work. Please try again.';emerr.hidden=false;if(window.qkDone){qkDone(false,emerr.textContent);window.qkDone=null;}});});
// the floating total while the reader fills in the form; hidden once the full total is on screen
var bar=document.getElementById('bar');  // the tray stays on screen, like the owner's reference
// ---- tap controls (28 Nov): each group sets the original control behind it, so prices, links and shared links work as before
function $(id){return document.getElementById(id);}
function fire(x){x.dispatchEvent(new Event('change'));}
function setS(k,v){S[k]=v;var o=document.querySelector('.step[data-k="'+k+'"] output');if(o)o.textContent=v;}
var WHO={solo:[1,0,0,0,'Solo','1 adult'],couple:[2,0,0,0,'Couple','2 adults'],family:[2,0,2,0,'Family','2 adults, 2 kids'],friends:[4,0,0,0,'Friends','4 adults']};
var POP=['LAX','NYC','LON','SYD','SIN','HKG','SEL','BKK','BOM','TPE'],OTHER=false,FLYC=['SEL','TPE','HKG','BJS','MNL','SIN','LAX','NYC','SYD','LON','PAR','FRA','ROM','MOW','DXB','BOM'],FARES={},FTIMER=0,SUBW=null,FLYOK=false;
// readers in rupees (India time zone or ?cu=INR, the first ad test) see India's six cities first (4 Dec 2026)
var IND=['DEL','BOM','BLR','MAA','HYD','CCU'];function indiaFirst(){POP=IND.concat(['SIN','BKK','DXB','LON']);FLYC=IND.concat(FLYC.filter(function(c){return IND.indexOf(c)<0;}));}
function cityName(c){var o=[].filter.call($('from').options,function(x){return x.value===c;})[0];return o?o.text:c;}
function short(o){return o.map(function(x){return [x[0],x[1].replace(/ \(.*\)/,'')];});}
function opts(sel){return [].map.call(sel.options,function(o){return [o.value,o.text];});}
function GROUPS(){var fv=$('from').value;return {
 who:{o:Object.keys(WHO).map(function(k){return [k,WHO[k][4]];}),v:Object.keys(WHO).filter(function(k){var w=WHO[k];return w[0]===S.ad&&w[1]===S.tn&&w[2]===S.ch&&w[3]===S.in;})[0]||'',
  set:function(v){var w=WHO[v];setS('ad',w[0]);setS('tn',w[1]);setS('ch',w[2]);setS('in',w[3]);setS('rm',Math.max(1,Math.ceil((w[0]+w[1]+w[2])/2)));calc();}},
 from:{o:POP.map(function(c){return [c,cityName(c)];}).concat([['other','Other city ▾']]),v:OTHER?'other':(POP.indexOf(fv)>=0?fv:(fv?'other':'')),
  set:function(v){if(v==='other'){OTHER=true;sync();$('from').focus();return;}OTHER=false;$('from').value=v;fire($('from'));}},
 hstyle:{o:[['budget','Budget'],['mid','Mid-range'],['upscale','Upscale'],['luxury','Luxury'],['own','✏️ My own']],v:$('hstyle').value,set:function(v){$('hstyle').value=v;fire($('hstyle'));}},
 fstyle:{o:[['budget','🍙 Konbini & casual'],['mid','☕ Cafés & izakaya'],['treat','🍣 Treat yourself'],['own','✏️ My own']],v:$('fstyle').value,set:function(v){$('fstyle').value=v;fire($('fstyle'));}},
 arr:{o:short(opts(arr)),v:arr.value,set:function(v){arr.value=v;fire(arr);}},
 dep:{o:short(opts(dep)),v:dep.value,set:function(v){dep.value=v;fire(dep);}},
 way:{o:opts(way),v:way.value,hide:way.options.length<2,set:function(v){way.value=v;fire(way);}},
 tx:{o:[[0,'None'],[3,'A few'],[6,'Some'],[12,'Lots']],v:S.tx,set:function(v){setS('tx',+v);calc();}},
 cr:{o:[[0,'None'],[2,'2 days'],[4,'4 days'],[7,'A week']],v:S.cr,set:function(v){setS('cr',+v);calc();}},
 todo:{tiles:[['dn','🏰','Tokyo Disney'+(S.dn?' ×'+S.dn:''),S.dn>0],['sanrio','🎀','Sanrio Puroland',$('sanrio').value==='1'],['zoo','🐼','Ueno Zoo',$('zoo').value==='1']],
  set:function(v){if(v==='dn'){setS('dn',S.dn>=3?0:S.dn+1);calc();}else{$(v).value=$(v).value==='1'?'0':'1';fire($(v));}}},
 extras:{tiles:[['jr','🎫','Japan Rail Pass, 7 days',$('jr').value==='1']],set:function(v){$(v).value=$(v).value==='1'?'0':'1';fire($(v));}}
};}
function sync(){var G=GROUPS();[].forEach.call(document.querySelectorAll('[data-g]'),function(c){var g=G[c.getAttribute('data-g')];if(!g)return;c.hidden=!!g.hide;
  c.innerHTML=g.tiles?g.tiles.map(function(t){return '<button type="button" data-v="'+t[0]+'" aria-pressed="'+!!t[3]+'"'+(t[4]?' disabled':'')+'><span aria-hidden="true">'+t[1]+'</span>'+esc(t[2])+'</button>';}).join('')
   :c.getAttribute('data-g')==='who'?g.o.map(function(x){var w=WHO[x[0]]||[];return '<button type="button" class="whot" data-v="'+esc(x[0])+'" aria-pressed="'+(String(x[0])===String(g.v))+'">'+ico(x[0],'wi')+'<b>'+esc(x[1])+'</b><small>'+esc(w[5]||'')+'</small></button>';}).join('')
   :g.o.map(function(x){return '<button type="button" data-v="'+esc(x[0])+'" aria-pressed="'+(String(x[0])===String(g.v))+'">'+esc(x[1])+'</button>';}).join('');});
 var fv=$('from').value;$('fromrow').hidden=!(OTHER||(fv&&POP.indexOf(fv)<0));}
document.addEventListener('click',function(e){var b=e.target.closest('[data-g] button');if(!b||b.disabled)return;var g=b.closest('[data-g]').getAttribute('data-g');GROUPS()[g].set(b.getAttribute('data-v'));track('tap',g);});
// ---- The planner (28 Nov, after the owner's design file): five tabs, every piece of the trip is a card with its price for the group
function ljCost(){var L=D.legoland,k=S.tn+S.ch;return [L.a[0]*S.ad+L.c[0]*k,L.a[1]*S.ad+L.c[1]*(k+S.in)];}   // LEGOLAND: 3 to 18 pay the child price
function ppl0(){return {ad:S.ad+S.tn,ch:S.ch,inf:S.in,tn:S.tn,cars:Math.ceil((S.ad+S.tn+S.ch+S.in)/4),days:nsum()+1};}
function rng(a,b){if(a===0&&b>0)return 'Free–'+y(b);return y(a)+(b>a?'–'+y(b).replace(/^(Rp|[¥$₹₱])/,''):'');}
var ICON=window.__ICON={"crane": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M6 30l22 4 8-20 4 22 18-6-16 14H22z\" fill=\"#ff8fa3\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M28 34l8 10 4-8\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "onsen": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M10 44c0-6 10-10 22-10s22 4 22 10-10 10-22 10-22-4-22-10z\" fill=\"#3ec6e8\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M22 28c-4-4 4-8 0-12M32 28c-4-4 4-8 0-14M42 28c-4-4 4-8 0-12\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "lantern": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M32 4v6\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"24\" y=\"10\" width=\"16\" height=\"5\" rx=\"1\" fill=\"#1f2937\"/><ellipse cx=\"32\" cy=\"34\" rx=\"17\" ry=\"20\" fill=\"#ff6b6b\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M16 28h32M15 36h34M18 44h28\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"24\" y=\"53\" width=\"16\" height=\"5\" rx=\"1\" fill=\"#1f2937\"/><path d=\"M32 58v4\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "castle": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M14 54V30h8v-8l4-6 4 6v8h4v-8l4-6 4 6v8h8v24z\" fill=\"#f4c95d\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M26 54V44a6 6 0 0 1 12 0v10\" fill=\"#e9707a\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M26 10v-6l6 3-6 3M42 10v-6l6 3-6 3\" fill=\"#e9707a\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "bow": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M32 30 12 18c-4-2-8 2-6 8l4 12c2 6 10 4 22-8z\" fill=\"#f28ca0\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M32 30l20-12c4-2 8 2 6 8l-4 12c-2 6-10 4-22-8z\" fill=\"#f28ca0\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"32\" cy=\"30\" r=\"6\" fill=\"#e9707a\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M28 36l-6 18 8-4 2 6 2-20\" fill=\"#f28ca0\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "panda": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><circle cx=\"16\" cy=\"16\" r=\"8\" fill=\"#374151\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"48\" cy=\"16\" r=\"8\" fill=\"#374151\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"32\" cy=\"34\" r=\"22\" fill=\"#fff\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><ellipse cx=\"23\" cy=\"32\" rx=\"5\" ry=\"7\" fill=\"#374151\" transform=\"rotate(-20 23 32)\"/><ellipse cx=\"41\" cy=\"32\" rx=\"5\" ry=\"7\" fill=\"#374151\" transform=\"rotate(20 41 32)\"/><circle cx=\"24\" cy=\"31\" r=\"2\" fill=\"#fff\"/><circle cx=\"40\" cy=\"31\" r=\"2\" fill=\"#fff\"/><path d=\"M29 42q3 3 6 0\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><ellipse cx=\"32\" cy=\"39\" rx=\"3\" ry=\"2\" fill=\"#374151\"/></svg>", "ticket": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M8 18h48v8a6 6 0 0 0 0 12v8H8v-8a6 6 0 0 0 0-12z\" fill=\"#7cc4f5\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M22 20v24\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-dasharray=\"3 4\"/><path d=\"M30 28h16M30 36h10\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "taxi": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M10 40l4-14h36l4 14v10H10z\" fill=\"#f4c95d\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M18 26l3-8h22l3 8\" fill=\"#cfe9fb\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"26\" y=\"10\" width=\"12\" height=\"6\" rx=\"2\" fill=\"#e9707a\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"20\" cy=\"50\" r=\"5\" fill=\"#374151\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"44\" cy=\"50\" r=\"5\" fill=\"#374151\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M10 40h44\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "car": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M8 42l6-14h36l6 14v8H8z\" fill=\"#e9707a\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M18 28l4-8h20l4 8\" fill=\"#cfe9fb\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"20\" cy=\"50\" r=\"5\" fill=\"#374151\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"44\" cy=\"50\" r=\"5\" fill=\"#374151\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M30 20v8\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "phone": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><rect x=\"18\" y=\"6\" width=\"28\" height=\"52\" rx=\"6\" fill=\"#7cc4f5\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"23\" y=\"14\" width=\"18\" height=\"30\" rx=\"2\" fill=\"#fff\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M28 30l3 3 6-7\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"32\" cy=\"51\" r=\"2.5\" fill=\"#1f2937\"/></svg>", "health": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M32 56S8 42 8 24a12 12 0 0 1 24-4 12 12 0 0 1 24 4c0 18-24 32-24 32z\" fill=\"#7ad3b8\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M32 24v16M24 32h16\" stroke=\"#fff\" stroke-width=\"5\" stroke-linecap=\"round\"/></svg>", "tower": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M32 6v8M26 54l6-40 6 40\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M22 54h20M27 40h10M29 28h6\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M24 54l2-14h12l2 14z\" fill=\"#f28c8c\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"28\" y=\"22\" width=\"8\" height=\"6\" fill=\"#f28c8c\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "torii": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M8 14q24 6 48 0v6q-24 5-48 0z\" fill=\"#e9707a\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M14 26h36\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M20 20v38M44 20v38\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M30 26v-6M34 26v-6\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "castle2": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M14 30l18-12 18 12z\" fill=\"#7ad3b8\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"20\" y=\"30\" width=\"24\" height=\"10\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M10 46l22-8 22 8z\" fill=\"#7ad3b8\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"16\" y=\"46\" width=\"32\" height=\"12\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M30 58v-6h4v6\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "mount": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M6 54l18-30 10 14 6-8 18 24z\" fill=\"#7cc4f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M18 34l6-10 6 9-4 3-3-3-3 3z\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"48\" cy=\"14\" r=\"5\" fill=\"#ffd166\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "plane": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M8 36l18-4 12-18c2-3 6-2 6 2l-4 14 14 4c3 1 3 5 0 6l-14 4 4 14c0 4-4 5-6 2L26 42 8 38z\" fill=\"#7cc4f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "onigiri": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M32 10c8 0 22 30 22 36s-10 10-22 10-22-4-22-10 14-36 22-36z\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"22\" y=\"40\" width=\"20\" height=\"16\" rx=\"2\" fill=\"#374151\"/></svg>", "coffee": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M14 26h30v14a14 14 0 0 1-28 0z\" fill=\"#f4c95d\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M44 30h4a6 6 0 0 1 0 12h-4\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M24 12q-3 4 0 8M32 10q-3 4 0 8\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "sushi": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><ellipse cx=\"32\" cy=\"40\" rx=\"22\" ry=\"10\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M12 36q20-16 40 0\" fill=\"#f28c8c\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M20 30l4 6M30 27l3 7M40 28l2 7\" stroke=\"#fff\" stroke-width=\"2\"/></svg>", "pen": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M14 50l4-12 26-26 8 8-26 26z\" fill=\"#ffd166\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M38 18l8 8\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M14 50l12-4\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "train": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><rect x=\"14\" y=\"8\" width=\"36\" height=\"40\" rx=\"8\" fill=\"#7cc4f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"20\" y=\"14\" width=\"24\" height=\"12\" rx=\"2\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"22\" cy=\"38\" r=\"3\" fill=\"#1f2937\"/><circle cx=\"42\" cy=\"38\" r=\"3\" fill=\"#1f2937\"/><path d=\"M20 48l-6 8M44 48l6 8\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "bus": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><rect x=\"10\" y=\"12\" width=\"44\" height=\"36\" rx=\"6\" fill=\"#7ad3b8\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M10 30h44\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"16\" y=\"18\" width=\"14\" height=\"8\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"34\" y=\"18\" width=\"14\" height=\"8\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"20\" cy=\"50\" r=\"4\" fill=\"#374151\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"44\" cy=\"50\" r=\"4\" fill=\"#374151\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "van": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M8 44V22h30l12 10h6v12z\" fill=\"#f4c95d\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M38 22v10h12\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"14\" y=\"26\" width=\"18\" height=\"8\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"18\" cy=\"46\" r=\"5\" fill=\"#374151\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"46\" cy=\"46\" r=\"5\" fill=\"#374151\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "receipt": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M16 6h32v52l-6-4-5 4-5-4-5 4-5-4-6 4z\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M22 18h20M22 26h20M22 34h12\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><text x=\"32\" y=\"50\" text-anchor=\"middle\" font-size=\"12\" font-weight=\"800\" fill=\"#1f2937\">¥</text></svg>", "bag": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><rect x=\"12\" y=\"18\" width=\"40\" height=\"38\" rx=\"7\" fill=\"#7cc4f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M24 18v-6a4 4 0 0 1 4-4h8a4 4 0 0 1 4 4v6\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M22 18v38M42 18v38\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"32\" cy=\"34\" r=\"5\" fill=\"#ffd166\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "people": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><circle cx=\"24\" cy=\"22\" r=\"8\" fill=\"#f4c95d\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"42\" cy=\"22\" r=\"8\" fill=\"#f4c95d\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M10 50c0-9 6-15 14-15s14 6 14 15z\" fill=\"#7cc4f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M28 50c0-9 6-15 14-15s14 6 14 15z\" fill=\"#f28ca0\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "child": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><circle cx=\"32\" cy=\"26\" r=\"10\" fill=\"#f4c95d\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M20 20l12-8 12 8\" fill=\"#ffd166\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M16 54c0-9 7-15 16-15s16 6 16 15z\" fill=\"#7ad3b8\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"28\" cy=\"26\" r=\"1.6\" fill=\"#1f2937\"/><circle cx=\"36\" cy=\"26\" r=\"1.6\" fill=\"#1f2937\"/><path d=\"M29 31q3 2 6 0\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "teen": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><circle cx=\"32\" cy=\"24\" r=\"10\" fill=\"#f4c95d\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M20 22a12 12 0 0 1 24 0\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"17\" y=\"21\" width=\"5\" height=\"9\" rx=\"2\" fill=\"#7cc4f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"42\" y=\"21\" width=\"5\" height=\"9\" rx=\"2\" fill=\"#7cc4f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M16 54c0-9 7-15 16-15s16 6 16 15z\" fill=\"#b9a7f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "baby": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><circle cx=\"32\" cy=\"28\" r=\"12\" fill=\"#f4c95d\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M32 16q-4-6 2-8\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"27\" cy=\"27\" r=\"1.6\" fill=\"#1f2937\"/><circle cx=\"37\" cy=\"27\" r=\"1.6\" fill=\"#1f2937\"/><circle cx=\"32\" cy=\"34\" r=\"2.5\" fill=\"#f28ca0\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M20 56c0-7 5-12 12-12s12 5 12 12z\" fill=\"#7cc4f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "hotel": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><rect x=\"16\" y=\"10\" width=\"32\" height=\"46\" rx=\"3\" fill=\"#ffd166\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"22\" y=\"18\" width=\"7\" height=\"7\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"35\" y=\"18\" width=\"7\" height=\"7\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"22\" y=\"31\" width=\"7\" height=\"7\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"35\" y=\"31\" width=\"7\" height=\"7\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M28 56V46h8v10\" fill=\"#e9707a\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "globe": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><circle cx=\"32\" cy=\"30\" r=\"18\" fill=\"#7cc4f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M14 30h36M32 12c-6 6-6 30 0 36M32 12c6 6 6 30 0 36\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><ellipse cx=\"32\" cy=\"30\" rx=\"27\" ry=\"8\" fill=\"none\" stroke=\"#ffd166\" stroke-width=\"4\"/><path d=\"M22 56h20\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "sky": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><rect x=\"22\" y=\"14\" width=\"20\" height=\"42\" rx=\"2\" fill=\"#b9a7f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M18 14h28\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M28 22v4M36 22v4M28 32v4M36 32v4M28 42v4M36 42v4\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"50\" cy=\"12\" r=\"5\" fill=\"#ffd166\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "leaf": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M14 50C14 26 30 12 52 12c0 22-14 38-38 38z\" fill=\"#7ad3b8\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M14 50L40 24\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "deer": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><path d=\"M20 30q12-6 24 0v14q-12 6-24 0z\" fill=\"#e0a96d\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"46\" cy=\"22\" r=\"7\" fill=\"#e0a96d\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M44 15l-4-7M48 15l3-7M40 8l-3 1M51 8l3 1\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M24 44v10M40 44v10\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"28\" cy=\"36\" r=\"1.8\" fill=\"#fff\"/><circle cx=\"34\" cy=\"34\" r=\"1.8\" fill=\"#fff\"/></svg>", "dots": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\"><circle cx=\"24\" cy=\"26\" r=\"11\" fill=\"#b9a7f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"40\" cy=\"26\" r=\"11\" fill=\"#7cc4f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"32\" cy=\"40\" r=\"11\" fill=\"#f28ca0\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>"};
ICON.gassho='<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><path d="M32 6 6 46h52z" fill="#c9a36b" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M32 6 22 46M32 6l10 40" fill="none" stroke="#8b5e3c" stroke-width="2" stroke-linecap="round"/><rect x="14" y="44" width="36" height="14" rx="2" fill="#f6e7c8" stroke="#1f2937" stroke-width="3" stroke-linejoin="round"/><path d="M28 58v-8h8v8" fill="#8b5e3c" stroke="#1f2937" stroke-width="3" stroke-linejoin="round"/><path d="M26 22h12M23 30h18" fill="none" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/></svg>';
ICON.sim='<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><path d="M16 8h24l10 10v38H16z" fill="#f28ca0" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><rect x="22" y="28" width="20" height="18" rx="3" fill="#ffd166" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M32 28v18M22 37h20" fill="none" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/></svg>';
ICON.wifi='<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><rect x="14" y="26" width="36" height="30" rx="7" fill="#7cc4f5" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><rect x="21" y="33" width="22" height="10" rx="2" fill="#fff" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><circle cx="32" cy="50" r="2" fill="#1f2937"/><path d="M20 16q12-10 24 0M25 21q7-5 14 0" fill="none" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/></svg>';
ICON.sumo='<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><path d="M16 52v6h8v-6M40 52v6h8v-6" fill="#f4c95d" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><ellipse cx="32" cy="38" rx="21" ry="16" fill="#f4c95d" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M12 32q-6 4-4 10M52 32q6 4 4 10" fill="none" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M12 44q20 8 40 0v6q-20 8-40 0z" fill="#e9707a" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M28 49v9h8v-9" fill="#e9707a" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><circle cx="32" cy="16" r="8" fill="#f4c95d" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><ellipse cx="32" cy="7" rx="4" ry="3" fill="#374151" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><circle cx="29" cy="16" r="1.4" fill="#1f2937"/><circle cx="35" cy="16" r="1.4" fill="#1f2937"/></svg>';
ICON.suv='<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><path d="M8 44V32l6-12h30l8 12h4v12z" fill="#7ad3b8" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M17 31l4-8h10v8zM35 31v-8h7l5 8z" fill="#cfe9fb" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M14 16h28" fill="none" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><circle cx="20" cy="45" r="6" fill="#374151" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><circle cx="44" cy="45" r="6" fill="#374151" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/></svg>';
ICON.dots2='<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><rect x="8" y="10" width="48" height="44" rx="8" fill="#1e2433" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M14 44q10-16 20-6t16-14" fill="none" stroke="#7cc4f5" stroke-width="4" stroke-linecap="round"/><circle cx="22" cy="22" r="5" fill="#f28ca0"/><circle cx="42" cy="40" r="4" fill="#ffd166"/><circle cx="44" cy="20" r="3" fill="#7ad3b8"/><circle cx="20" cy="44" r="2.5" fill="#b9a7f5"/></svg>';
ICON.globe2='<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><path d="M10 44l14-24h16l14 24z" fill="#e0a96d" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M24 20q8-6 16 0" fill="none" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M28 14q2-4 4 0M34 12q2-4 4 0" fill="none" stroke="#e9707a" stroke-width="3" stroke-linecap="round"/><path d="M6 46q6-5 13 0t13 0 13 0 13 0v10H6z" fill="#7cc4f5" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M12 52q5-3 10 0M36 52q5-3 10 0" fill="none" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/></svg>';
ICON.wand='<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><path d="M14 52 42 24" fill="none" stroke="#1f2937" stroke-width="7" stroke-linecap="round"/><path d="M14 52 42 24" fill="none" stroke="#8b5e3c" stroke-width="3" stroke-linecap="round"/><path d="M46 8l3 7 7 3-7 3-3 7-3-7-7-3 7-3z" fill="#ffd166" stroke="#1f2937" stroke-width="3" stroke-linejoin="round"/><circle cx="22" cy="18" r="2.5" fill="#ffd166" stroke="#1f2937" stroke-width="2"/><circle cx="52" cy="40" r="2.5" fill="#ffd166" stroke="#1f2937" stroke-width="2"/></svg>';
ICON.solo='<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><circle cx="32" cy="24.3" r="8.55" fill="#ffd9a8" stroke="#1f2937" stroke-width="3"/><path d="M17.6 54v-5.4a14.4 14.4 0 0 1 28.8 0v5.4z" fill="#8ec5ff" stroke="#1f2937" stroke-width="3" stroke-linejoin="round"/></svg>';ICON.couple='<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><circle cx="22" cy="27.6" r="7.6" fill="#ffd9a8" stroke="#1f2937" stroke-width="3"/><path d="M9.2 54v-4.8a12.8 12.8 0 0 1 25.6 0v4.8z" fill="#f9a8c0" stroke="#1f2937" stroke-width="3" stroke-linejoin="round"/><circle cx="42" cy="27.6" r="7.6" fill="#ffd9a8" stroke="#1f2937" stroke-width="3"/><path d="M29.2 54v-4.8a12.8 12.8 0 0 1 25.6 0v4.8z" fill="#8ec5ff" stroke="#1f2937" stroke-width="3" stroke-linejoin="round"/></svg>';ICON.family='<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><circle cx="18" cy="29.25" r="7.125" fill="#ffd9a8" stroke="#1f2937" stroke-width="3"/><path d="M6 54v-4.5a12 12 0 0 1 24 0v4.5z" fill="#8ec5ff" stroke="#1f2937" stroke-width="3" stroke-linejoin="round"/><circle cx="46" cy="29.25" r="7.125" fill="#ffd9a8" stroke="#1f2937" stroke-width="3"/><path d="M34 54v-4.5a12 12 0 0 1 24 0v4.5z" fill="#f9a8c0" stroke="#1f2937" stroke-width="3" stroke-linejoin="round"/><circle cx="32" cy="37.85" r="5.225" fill="#ffd9a8" stroke="#1f2937" stroke-width="3"/><path d="M23.2 56v-3.3a8.8 8.8 0 0 1 17.6 0v3.3z" fill="#ffd166" stroke="#1f2937" stroke-width="3" stroke-linejoin="round"/></svg>';ICON.friends='<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><circle cx="14" cy="32.55" r="6.175" fill="#ffd9a8" stroke="#1f2937" stroke-width="3"/><path d="M3.6 54v-3.9a10.4 10.4 0 0 1 20.8 0v3.9z" fill="#b8a4ff" stroke="#1f2937" stroke-width="3" stroke-linejoin="round"/><circle cx="50" cy="32.55" r="6.175" fill="#ffd9a8" stroke="#1f2937" stroke-width="3"/><path d="M39.6 54v-3.9a10.4 10.4 0 0 1 20.8 0v3.9z" fill="#7fe3cf" stroke="#1f2937" stroke-width="3" stroke-linejoin="round"/><circle cx="32" cy="29.25" r="7.125" fill="#ffd9a8" stroke="#1f2937" stroke-width="3"/><path d="M20 54v-4.5a12 12 0 0 1 24 0v4.5z" fill="#ffd166" stroke="#1f2937" stroke-width="3" stroke-linejoin="round"/></svg>';
var TICO={trav:'people',cities:'torii',stays:'hotel',flight:'plane',food:'onigiri',fun:'castle',tour:'mount',move:'train',car:'car',pre:'bag',review:'receipt',book:'ticket'};
function ico(k,c){return ICON[k]?'<span class="ico'+(c?' '+c:'')+'" aria-hidden="true">'+ICON[k]+'</span>':'';}
var TABS=[['trav','👨‍👩‍👧‍👦','Travelers','Who is going, and your travel style. Ages change train, park and flight prices.'],
 ['cities','🗾','Cities','Add the places you will stay and tap + / − for the nights in each. More cities are coming.'],
 ['stays','🏨','Stays','Your hotel level and rooms. Prices are per room a night in your first city.'],
 ['flight','✈️','Flight','Where you fly from. Economy return fares from recent searches.'],
 ['food','🍜','Food','How you like to eat, per day for the group.'],
 ['fun','🎢','Attractions','Big parks, Tokyo favourites and further west. Tap + for more days at Disney or USJ.'],
 ['tour','🧭','Tours','Guided day trips, a private car with a driver, and food and drink tours with a local guide.'],
 ['move','🚆','Transit','Getting into town from the airport, the rail pass and city travel.'],
 ['car','🚗','Self-drive','A car you drive yourself, anywhere in Japan. Pick one to add it; the price is per car.'],
 ['pre','🧳','Essentials','eSIM, insurance and the departure tax.'],
 ['review','🧾','Review','Your whole trip. Change anything here or in the tabs above.'],
 ['book','🛒','Book','Check today\'s price and book each piece, or share and keep your budget.','Your trip, ready to book']],TAB='trav',FIL='';
var FILS=[['kid','🧸','Kid-Friendly'],['rail','🚄','JR Pass / Rail'],['nocar','🚶','No Car Needed'],['budget','🪙','Budget Pick']];
var SEAS=[['sure','Not sure yet','shows the widest range'],['quiet','Quiet season','Jan–Feb, June, early Dec'],['regular','Regular','most other weeks'],['peak','Peak season','cherry blossom, Golden Week, Obon, autumn leaves, New Year']];
var HBASE=JSON.parse(JSON.stringify(D.hotelStyles));
function applySeason(){var f=[[0,1],[0,.4],[.3,.7],[.6,1]][S.se]||[0,1];Object.keys(HBASE).forEach(function(h){Object.keys(HBASE[h].by).forEach(function(c){var r=HBASE[h].by[c],d=r[1]-r[0];D.hotelStyles[h].by[c]=[Math.round((r[0]+d*f[0])/500)*500,Math.round((r[0]+d*f[1])/500)*500];});});}
function seasonUI(){var w=$('seas');if(!w)return;w.innerHTML=SEAS.map(function(x,i){return '<button type="button" class="whot sea" data-se="'+i+'" aria-pressed="'+(S.se===i)+'">'+ico(['dots','mount','leaf','torii'][i]||'dots','wi')+'<b>'+esc(x[1])+'</b><small>'+esc(x[2])+'</small></button>';}).join('');}
var CITYOF={dn:['nt'],ds:['nt'],hp:['nt'],bl:['nt'],tl:['nt'],sk:['nt'],tr:['nt'],sanrio:['nt'],gh:['nt'],zoo:['nt'],su:['nt'],us:['no'],pk:['nhr'],mj:['nhr'],yt:['nf'],ns:['nf'],bp:['nf'],gp:['nng'],lj:['nng'],nc:['nng'],mg:['nng'],sg:['nkz','nty'],kr:['nkz'],jy:['nty'],hn:['nty'],hb:['nhk'],fh:['nt'],pv:['nt'],ftk:['nt'],kn:['nk','no'],fky:['nk'],fos:['no'],fhi:['nhr'],xoc:['no'],xkv:['no'],xum:['no'],xdt:['no'],xkk:['nk'],xfu:['nk'],xnj:['nk'],xas:['nk'],xkm:['nk'],xnr:['no','nk'],xdz:['nf'],xkm2:['nf'],xkc:['nkz'],xhc:['nkz'],xdn:['nkz'],xto:['nty'],xyk:['nty'],xal:['nkz','nty','nhk'],xhj:['nhr'],xsk:['nhr']},CF={};
function sgt(k){var d=D.sights[k];if(d.jrx&&$('jr').value==='1')d=Object.assign({},d,d.jrx);if(d.free||d.np)return [0,0];var r=[0,0];[['a',S.ad],['tn',S.tn],['c',S.ch],['i',S.in]].forEach(function(x){r[0]+=d[x[0]][0]*x[1];r[1]+=d[x[0]][1]*x[1];});return r;}
function cityTabs(){if(TAB!=='fun'&&TAB!=='tour')return null;var hasC=function(x){return CARDS.some(function(c){return c[0]===TAB&&(CITYOF[c[1]]||[]).indexOf(x)>=0;});},cs=CK.filter(function(x){return S[x]&&hasC(x);}).concat(CK.filter(function(x){return !S[x]&&hasC(x);}));if(cs.indexOf(CF[TAB])<0)CF[TAB]=cs[0]||'all';return cs;}
function cityOK(c){var f=CF[c[0]];if(!f||f==='all'||(c[0]!=='fun'&&c[0]!=='tour'))return true;var w=CITYOF[c[1]];return !w||w.indexOf(f)>=0;}
function hotelBy(){return D.hotelStyles[$('hstyle').value];}
function sy(lo,hi){var cc=CURS[CUR];function k(n){n=n/cc[1];if(CUR==='INR'&&n>=99500)return (n/1e5).toFixed(n>=1e6?1:2).replace(/\.?0+$/,'')+'L';return n>=995000?(n/1e6).toFixed(CUR==='IDR'?1:2).replace(/\.?0+$/,'')+'M':n>=1e4?Math.round(n/1000)+'K':Math.round(n).toLocaleString('en-US');}return cc[0]+k(lo)+(hi>lo&&k(hi)!==k(lo)?'–'+k(hi):'');}
function tabSum(t){var g=ppl0(),nn=nsum();
 if(t==='trav'){var pp=g.ad+g.ch+g.inf;return pp+(pp>1?' people':' person');}
 if(t==='cities')return nn+' night'+(nn>1?'s':'');
 if(t==='book')return '';
 if(t==='car'){if(!S.cr)return '';var cc=carCost(S.cr);return sy(cc[0],cc[1]);}
 if(t==='review')return $('barv').textContent;
 if(t==='stays'){var hs=$('hstyle').value,H=D.hotelStyles[hs];if(hs==='own'){var hv=num('hotel')*nn;return hv?sy(hv,hv):'';}if(!H)return '';var a=0,b=0;CK.forEach(function(k){a+=H.by[k][0]*S.rm*S[k];b+=H.by[k][1]*S.rm*S[k];});return a?sy(a,b):'';}
 var lo=0,hi=0,any=0;CARDS.forEach(function(c){if(c[0]!==t)return;var st=state(c);if(st.n&&!st.ppl&&!st.city&&st.pr){lo+=st.pr[0];hi+=st.pr[1];any=1;}});
 if(t==='move'&&SUBW){lo+=SUBW.v;hi+=SUBW.v;any=1;}
 if(t==='flight'&&!any)return '';return any?sy(lo,hi):(t==='fun'||t==='tour'||t==='car'?'':sy(0,0));}
function loadFares(){var to=cityTo(),todo=FLYC.filter(function(c){return !FARES[c+'-'+to];});todo.forEach(function(c){var key=c+'-'+to;FARES[key]='…';
 fetch('/api/flight-price?from='+c+'&to='+to).then(function(r){return r.json();}).then(function(j){FARES[key]=j&&j.ok?j:'x';}).catch(function(){FARES[key]='x';}).then(function(){clearTimeout(FTIMER);FTIMER=setTimeout(function(){if(TAB==='flight')items();},150);});});}
function flyCards(){var to=cityTo(),g=ppl0(),pp=g.ad+g.ch+g.inf,fr=$('from').value,AC={narita:'NRT',haneda:'HND',kansai:'KIX',chitose:'CTS'}[arr.value]||'NRT/HND';loadFares();
 return '<p class="flyh">Economy, return, for '+pp+' traveller'+(pp>1?'s':'')+'. Fares from recent flight searches; they change daily.</p>'+FLYC.map(function(c){var f=FARES[c+'-'+to],on=fr===c,ok=f&&f.lo;
  var per=ok?sy(f.lo,f.hi)+' <small>per adult</small>':f==='x'?'<em>no recent fares</em>':'<em>looking up…</em>';
  return '<div class="it fc tapc'+(on?' on':'')+'" data-fly="'+c+'" role="button" tabindex="0" aria-pressed="'+on+'"><span class="tb'+(on?' on':'')+'" aria-hidden="true">'+(on?'✓':'')+'</span><span class="fcode">'+c+' → '+AC+'</span><h3>'+esc(cityName(c))+'</h3><p class="fper">'+per+'</p><div class="foot"><div class="pr"><small>Group total</small>'+(ok?rng(f.lo*pp,f.hi*pp):'<em>–</em>')+'</div></div></div>';}).join('')
  +'<div class="it fc tapc'+((fr&&FLYC.indexOf(fr)<0)||OTHER?' on':'')+'" data-fly="other" role="button" tabindex="0"><span class="tb'+((fr&&FLYC.indexOf(fr)<0)?' on':'')+'" aria-hidden="true">'+((fr&&FLYC.indexOf(fr)<0)?'✓':'')+'</span><span class="fcode">More cities</span><h3>'+((fr&&FLYC.indexOf(fr)<0&&fr!=='own')?esc(cityName(fr)):'Other city')+'</h3><p class="fper">50+ cities, or type your own fare</p><div class="foot"><div class="pr"><small>Group total</small>'+((fr&&FLYC.indexOf(fr)<0&&FARE)?rng(FARE.lo*pp,FARE.hi*pp):fr==='own'&&num('fly')?rng(num('fly'),num('fly')):'<em>choose below</em>')+'</div></div></div>';}
function hotLinks(){var a=CK.filter(function(k){return S[k];});return a.length?a.map(function(k){return (LK['hotels_'+k]?bk('hotels_'+k,'Hotels in '+(k==='nh'?'Sapporo':D.areaNames[k])):bk('hotels','Compare hotel prices'));}).filter(function(x,i,arr){return arr.indexOf(x)===i;}).join(''):bk('hotels','Compare hotel prices');}
function shin(){var ad=S.ad+S.tn,ch=S.ch,kan=S.nk||S.no,R=D.shinNet,ON=['nt','nng','kan','nhr','nf'];
 var on=function(x){return x==='kan'?!!kan:!!S[x];},path=ON.filter(on),AP={narita:'nt',haneda:'nt',kansai:'kan',fukuoka:'nf'};
 var res={on:path.length>1,jr:$('jr').value==='1',to:S.nk?'Kyoto':'Shin-Osaka',legs:[],route:[],lo:0,hi:0,sk:{src:R.src,checked:R.checked}};if(!res.on)return res;
 var a0=AP[arr.value],d0=AP[dep.value],st=path.indexOf(a0)>=0?a0:path[0],en=path.indexOf(d0)>=0?d0:st,rt=[st],si=path.indexOf(st);
 if(si===path.length-1)path.slice().reverse().forEach(function(x){if(rt.indexOf(x)<0)rt.push(x);});else{if(si>0)rt.push(path[0]);path.forEach(function(x){if(rt.indexOf(x)<0)rt.push(x);});}
 if(rt[rt.length-1]!==en)rt.push(en);
 var code=function(x,other){if(x!=='kan')return {nt:'T',nng:'N',nhr:'H',nf:'F'}[x];var east=ON.indexOf(other)<ON.indexOf('kan');return east?(S.nk?'K':'O'):(S.no?'O':'K');};
 for(var i=1;i<rt.length;i++){var A=code(rt[i-1],rt[i]),B=code(rt[i],rt[i-1]),f=R.f[A+B]||R.f[B+A];if(!f)continue;res.legs.push({a:R.n[A],b:R.n[B],f:f});res.lo+=(f[0]-200)*ad+(f[1]-100)*ch;res.hi+=(f[0]+400)*ad+(f[1]+200)*ch;}
 res.route=rt.map(function(x,k){return x==='kan'&&S.nk&&S.no?'Kyoto, Osaka':R.n[code(x,rt[k?k-1:k+1])];});return res;}
// Shirakawa-go: the bus both ways for adults and teens (covered by the Takayama-Hokuriku pass), the museum on top
function sgCost(){var g=ppl0(),q=D.shirakawago,bus=S.th?0:2*q.bus*g.ad,mus=q.museum[0]*S.ad+q.museum[1]*(g.tn+g.ch);return [bus,bus+mus];}
// Nagoya (2 Dec 2026): Ghibli Park from the weekday to the weekend price (S.gp 1 Premium, 2 Standard), adults and teens at the
// adult price, children 6-11 at the child price, little ones from free (0-3) to the child price (4-5)
function gpCost(){var g=ppl0(),P=D.ghibliPark[S.gp===2?'s':'p'];return [P.a[0]*g.ad+P.c[0]*g.ch,P.a[1]*g.ad+P.c[1]*(g.ch+g.inf)];}
// Nagoya Castle: junior high and younger free; teens from free (junior high) to the adult price (senior high)
function ncCost(){var g=ppl0(),a=D.ngCastle.a;return [a*S.ad,a*g.ad];}
// SCMAGLEV: teens and children at the school price; little ones from free (under 3) to the 3-and-over price
function mgCost(){var g=ppl0(),m=D.scmaglev,b=m.a*S.ad+m.s*(g.tn+g.ch);return [b,b+m.c*g.inf];}
function liftCost(d){var g=ppl0(),L=D.hakubaLift,i=Math.max(1,Math.min(10,d))-1;return L.a[i]*g.ad+L.c[i]*g.ch;}
function usdY(u){return Math.round(u*D.usdJpy/100)*100;}
function ftc(k){var kids=S.tn+S.ch+S.in,r=null;FT[k][1].forEach(function(t){if(kids&&!t[3])return;var p=t[2],h=p/2,v=[p*S.ad+h*S.tn+h*S.ch,p*S.ad+p*S.tn+h*S.ch+h*S.in];r=r?[Math.min(r[0],v[0]),Math.max(r[1],v[1])]:v;});return r||[0,0];}
function ar(slug,t){return '<a class="bkl" href="https://tours.arigatojapan.co.jp/tour/'+slug+'?rfsn=9424402.1c37c6&subid=planner" target="_blank" rel="nofollow noopener sponsored" data-ps-placement="budget-food-'+slug+'" data-go="food-'+slug+'">'+esc(t)+' →</a>';}
function sak(tag,t){return '<a class="bkl" href="https://p.sakuramobile.jp/idevaffiliate.php?id=728" target="_blank" rel="nofollow noopener sponsored" data-ps-placement="budget-sakura-'+tag+'" data-go="'+tag+'">'+esc(t)+' →</a>';}
function carCls(){return D.carhire.classes[S.cv]||D.carhire.classes[0];}
function carDay(c){c=c||carCls();return [Math.round(c[2]/8*D.usdJpy/100)*100,Math.round(c[3]/8*D.usdJpy/100)*100];}
function rCars(c){c=c||carCls();return Math.ceil((S.ad+S.tn+S.ch+S.in)/c[4]);}
function carCost(d){var pd=carDay(),c=rCars();d=Math.max(1,d);return [pd[0]*d*c,pd[1]*d*c];}
function pickCost(){var g=ppl0(),a=D.pickup[arr.value],b=D.pickup[dep.value],v=Math.ceil((g.ad+g.ch+g.inf)/4);if(!a||!b)return null;var t=Math.round((a+b)*v*D.eurJpy/100)*100;return [t,t];}
function airCost(k){var g=ppl0();function pickK(ap,cur){var a=D.airport[ap].ways;return (cur&&a.filter(function(x){return x.id===cur&&x.k===k;})[0])||a.filter(function(x){return x.k===k;})[0]||null;}
 var wi=pickK(arr.value,KIND===k?way.value:''),wo=dep.value===arr.value?wi:pickK(dep.value,'');if(!wi)return null;if(!wo)wo=D.airport[dep.value].ways[0];
 function c(w){return w.car?[w.car[0]*g.cars,w.car[1]*g.cars]:[w.a*g.ad+(w.c||0)*g.ch,w.a*g.ad+(w.c||0)*g.ch];}
 var x=c(wi),z=(wi===wo&&wi.id==='nex')?[0,0]:c(wo);return [x[0]+z[0],x[1]+z[1]];}
var CARDS=[
 ['trav','ad','people','#e6efff','Adults (18+)','Adult fares on trains and flights, adult park tickets and full daily meals',['Primary','18+ yrs'],[]],
 ['trav','ch','child','#fff3c4','Children (6–11)','Child fares on trains and buses (about half), child park tickets, about half on food',['Kid fav','Child fares'],['kid']],
 ['trav','tn','teen','#efe9ff','Teenagers (12–17)','Adult fares on trains and flights; junior tickets at Tokyo Disney',['Youth','12–17 yrs'],['kid']],
 ['trav','in','baby','#ffe9f3','Little ones (under 6)','Usually ride free with an adult; Tokyo Disney is free under 4',['Kid fav','Free on most trains'],['kid']],
 // stays: nights per city; the hotel price follows the hotel style and rooms
 ['cities','nt','tower','#ffe3e3','Tokyo','Shinjuku, Ueno or Tokyo Bay: the base for most first trips',['Kid fav','No car','Per night'],['kid','nocar']],
 ['cities','nk','torii','#fff3c4','Kyoto','Temples, shrines and old streets; easy by bus and subway',['No car','Rail'],['nocar','rail']],
 ['cities','no','castle2','#e6faf5','Osaka','Street food, Osaka Castle and easy day trips',['Kid fav','No car'],['kid','nocar']],
 ['cities','nh','mount','#e6efff','Hokkaido (Sapporo)','Snow, open countryside and fresh food; a car helps outside the city',['Countryside'],[]],
 ['cities','nhr','crane','#e6efff','Hiroshima','The Peace Memorial Park and Miyajima\'s floating torii; trams across the city, the Shinkansen to Osaka and Fukuoka',['No car','Rail'],['nocar','rail']],
 ['cities','nng','castle2','#ffe3e3','Nagoya','The Shinkansen stop between Tokyo and Kyoto; Ghibli Park, LEGOLAND and the Hida train to Takayama',['Kid fav','No car','Rail'],['kid','nocar','rail']],
 ['cities','nkz','leaf','#e6faf5','Kanazawa','Kenrokuen garden, samurai and teahouse streets; 2 h 30 by Shinkansen from Tokyo, buses to Shirakawa-go',['No car','Rail'],['nocar','rail']],
 ['cities','nty','gassho','#fff3c4','Takayama','An old merchant town in the mountains; buses to Shirakawa-go and Kanazawa, the Hida train from Nagoya',['No car','Old town'],['nocar']],
 ['cities','nhk','mount','#e6efff','Hakuba','Ten ski resorts in the Northern Alps; the Shinkansen to Nagano, then an express bus',['Snow','Ski'],[]],
 ['cities','nf','lantern','#ffe3e3','Fukuoka (Hakata)','Yatai food stalls and ramen; two subway stops from the airport, the Shinkansen to Hiroshima and Osaka',['No car','Rail'],['nocar','rail']],
 ['stays','h:budget','hotel','#fff3c4','Hotel: Budget','Business hotels and simple twin rooms',['Budget pick'],['budget']],
 ['stays','h:mid','hotel','#e6efff','Hotel: Mid-range','3-star and good business hotels',['Popular'],['kid']],
 ['stays','h:upscale','hotel','#efe9ff','Hotel: Upscale','4-star hotels, including the Disney partner hotels',['Comfort'],['kid']],
 ['stays','h:luxury','hotel','#ffe9f3','Hotel: Luxury','5-star hotels and top ryokan',['Treat'],[]],
 ['stays','h:own','hotel','#e6faf5','Hotel: My own rate','Type what you expect to pay a night, all rooms together',['Custom'],[]],
 ['fun','dn','castle','#fff3c4','Tokyo Disneyland','The classic castle park; a full day. Dated tickets, popular days sell out',['Kid fav','Tokyo','Book ahead'],['kid','nocar'],'big'],
 ['fun','ds','globe2','#e6efff','Tokyo DisneySea','The sea-themed park next door; a separate ticket and its own full day',['Kid fav','Tokyo','Book ahead'],['kid','nocar'],'big'],
 ['fun','hp','wand','#efe9ff','Harry Potter Studio Tour Tokyo','Walk the film sets in Nerima; book a date and time ahead, no tickets at the door',['Kid fav','Tokyo','Book ahead'],['kid','nocar'],'big'],
 ['fun','us','globe','#e6efff','Universal Studios Japan','Osaka\'s big theme park; prices vary by date',['Kid fav','Osaka','By date'],['kid','nocar'],'big'],
 ['fun','bl','dots2','#e6efff','teamLab Borderless','Digital art rooms that flow into each other at Azabudai Hills; timed entry, book early',['Kid fav','Tokyo','Indoors'],['kid','nocar'],'tokyo'],
 ['fun','tl','dots','#efe9ff','teamLab Planets','Walk-through digital art in Toyosu; you walk barefoot through water rooms',['Kid fav','Tokyo','Indoors'],['kid','nocar'],'tokyo'],
 ['fun','sk','sky','#efe9ff','Shibuya Sky','Open-air rooftop deck above Shibuya; cheaper before 15:00',['Tokyo','Views'],['nocar'],'tokyo'],
 ['fun','tr','tower','#e6efff','Tokyo Skytree','Japan\'s tallest tower; one deck or both',['Tokyo','Views'],['kid','nocar'],'tokyo'],
 ['fun','sanrio','bow','#ffe3ea',"Sanrio Puroland","Hello Kitty's indoor theme park",['Kid fav','Tokyo','Indoors'],['kid','nocar','budget'],'tokyo'],
 ['fun','gh','leaf','#e6faf5','Ghibli Museum, Mitaka','Advance reservation only; tickets are not sold at the museum',['Tokyo','Book ahead'],['kid','nocar','budget'],'tokyo'],
 ['fun','zoo','panda','#e6f6ea','Ueno Zoo','A city zoo in Ueno Park; up to 6th grade free',['Kid fav','Tokyo','Outdoors'],['kid','nocar','budget'],'tokyo'],
 ['fun','su','sumo','#fff3c4','Sumo morning practice','Watch wrestlers train at a stable in Tokyo; a practice session, not a tournament',['Tokyo','Early start'],['nocar'],'tokyo'],
 ['fun','xoc','castle2','#ffe3e3','Osaka Castle Main Tower','The castle keep, a museum inside, with an observation deck on the 8th floor; 15 and under free',['Osaka','History','Official prices'],['kid','nocar','budget'],'osaka'],
 ['fun','xkv','globe2','#e6efff','Osaka Aquarium Kaiyukan','By Osakako Station, built around a Pacific Ocean tank with a whale shark; entry times can sell out',['Kid fav','Osaka','Indoors'],['kid','nocar'],'osaka'],
 ['fun','xum','sky','#efe9ff','Umeda Sky Building','The open-air rooftop ring 173 m up, by Osaka Station; open until 22:30',['Osaka','Views','Official prices'],['nocar'],'osaka'],
 ['fun','xdt','lantern','#fff3c4','Dotonbori in the evening','Giant 3D signs and restaurants along the canal, right outside Namba Station; free to walk, food from your food budget',['Osaka','Evening','Free'],['kid','nocar','budget'],'osaka'],
 ['fun','xkk','torii','#fff3c4','Kinkaku-ji, the Golden Pavilion','The gold-leaf pavilion over its mirror pond; a UNESCO World Heritage Site',['Kyoto','Temple','Official prices'],['kid','nocar','budget'],'kyoto'],
 ['fun','xfu','torii','#ffe3e3','Fushimi Inari Taisha','Thousands of red torii gates up the mountain, next to Inari Station; open day and night',['Kyoto','Shrine','Free'],['kid','nocar','budget'],'kyoto'],
 ['fun','xnj','castle2','#e6faf5','Nijo-jo Castle','The shoguns\' Kyoto residence, with its nightingale floors; under school age free',['Kyoto','History','Official prices'],['kid','nocar','budget'],'kyoto'],
 ['fun','xas','leaf','#e6faf5','Arashiyama and Tenryu-ji','Tenryu-ji\'s 14th-century garden, the Bamboo Grove path and Togetsu-kyo Bridge',['Kyoto','Garden','Official prices'],['kid','nocar','budget'],'kyoto'],
 ['fun','xkm','torii','#efe9ff','Kiyomizu-dera','The temple with the wooden stage on Mt Otowa; opens at 6:00',['Kyoto','Temple'],['kid','nocar','budget'],'kyoto'],
 ['fun','xnr','deer','#e6f6ea','Nara day trip','From Osaka or Kyoto: a 1-day rail pass, the Great Buddha at Todai-ji and the deer in Nara Park',['Osaka','Kyoto','Day trip','Official prices'],['kid','nocar','budget'],'nara'],
 ['tour','fh','mount','#e6efff','Mt Fuji & Hakone day tour','A guided day from Tokyo, about 10 hours; Hakone ropeway ticket included',['Tokyo','Guided'],['kid','nocar'],'tours'],
 ['tour','pv','van','#fff3c4','Private car: Mt Fuji, Hakone or Nikko','Tokyo pick-up and an English-speaking driver for 5 or 10 hours; you plan the route',['Tokyo','Your route'],['kid'],'tours'],
 ['tour','kn','torii','#ffe3e3','Kyoto, Nara & Fushimi Inari day tour','A guided day from Osaka or Kyoto, about 11 hours',['Kyoto','Guided'],['kid','nocar'],'tours'],
 ['fun','pk','crane','#e6efff','Hiroshima Peace Memorial Park','The Peace Memorial Museum and the Atomic Bomb Dome, by tram from the station; the park and the Memorial Hall are free',['Hiroshima','Museum','Official prices'],['kid','nocar','budget'],'beyond'],
 ['fun','mj','torii','#ffe3ea','Miyajima day trip from Hiroshima','The floating torii: tram, ferry, the 100-yen visitor tax and the shrine; ropeway optional',['Hiroshima','Day trip','Official prices'],['kid','nocar','budget'],'beyond'],
 ['fun','xhj','castle2','#e6efff','Hiroshima Castle grounds','The castle park and the restored Ninomaru buildings, free; the main keep closed in March 2026, see it from outside',['Hiroshima','History','Free'],['kid','nocar','budget'],'beyond'],
 ['fun','xsk','leaf','#e6faf5','Shukkeien garden','A daimyo garden from 1620, by the Shukkeien-mae tram stop; high school age and younger free',['Hiroshima','Garden','Official prices'],['kid','nocar','budget'],'beyond'],
 ['fun','yt','lantern','#ffe3e3','Fukuoka yatai night','The food stalls by the river and in Tenjin, from about 18:30; paid from your food budget, cash',['Fukuoka','Evening','Food'],['nocar','budget'],'beyond'],
 ['fun','ns','train','#e6efff','Nagasaki day trip from Fukuoka','About 1 h 25 by train: tram day ticket, the Atomic Bomb Museum and Glover Garden; Dejima, Oura Cathedral and the night-view ropeway optional',['Fukuoka','Day trip','Official prices'],['kid','nocar','budget'],'beyond'],
 ['fun','bp','onsen','#e6faf5','Beppu day trip from Fukuoka','About 2 h by train: the seven hells on one ticket and a day bus pass; Takegawara Onsen\'s sand bath optional',['Fukuoka','Day trip','Official prices'],['kid','nocar','budget'],'beyond'],
 ['fun','gp','leaf','#e6faf5','Ghibli Park','Five Studio Ghibli areas in the Expo park east of Nagoya; dated tickets bought ahead, none at the gate. Premium or Standard pass',['Nagoya','Book ahead','Official prices'],['kid','nocar'],'central'],
 ['fun','lj','castle','#fff3c4','LEGOLAND Japan','An outdoor LEGO theme park for younger children at Nagoya port, about 24 minutes by the Aonami line',['Kid fav','Nagoya','Official prices'],['kid','nocar'],'central'],
 ['fun','nc','castle2','#ffe3e3','Nagoya Castle','The Hommaru Palace and the grounds; the main keep is closed for a rebuild. Junior high and younger free',['Nagoya','History','Official prices'],['kid','nocar','budget'],'central'],
 ['fun','mg','train','#e6efff','SCMAGLEV and Railway Park','JR Central\'s train museum at Nagoya port: maglev and Shinkansen cars, a huge diorama, simulators',['Kid fav','Nagoya','Official prices'],['kid','nocar','budget'],'central'],
 ['fun','sg','gassho','#fff3c4','Shirakawa-go day trip','The thatched gassho village: the highway bus both ways from Kanazawa or Takayama; the open-air museum optional',['Kanazawa','Takayama','Official prices'],['kid','nocar','budget'],'central'],
 ['fun','kr','leaf','#e6faf5','Kenrokuen Garden, Kanazawa','One of Japan\'s best-known gardens, next to Kanazawa Castle; 15 minutes by bus from the station',['Kanazawa','Garden','Official prices'],['kid','nocar','budget'],'central'],
 ['fun','jy','castle2','#ffe3e3','Takayama Jinya','The old government house, a 10-minute walk from Takayama Station; 18 and under free',['Takayama','History','Official prices'],['kid','nocar','budget'],'central'],
 ['fun','hn','gassho','#e6efff','Hida no Sato (Hida Folk Village)','Over 30 old thatched and shingled houses on a hill; 10 minutes by bus from Takayama',['Takayama','Outdoors','Official prices'],['kid','nocar','budget'],'central'],
 ['fun','xdz','torii','#ffe3ea','Dazaifu day trip','About 30 minutes by train from Tenjin: Dazaifu Tenmangu, the shrine of learning, its approach street and the Kyushu National Museum',['Fukuoka','Day trip','Official prices'],['kid','nocar','budget'],'beyond'],
 ['fun','xkm2','castle2','#ffe3e3','Kumamoto day trip','About 35 to 40 minutes by Shinkansen from Hakata: Kumamoto Castle and the trams, the train both ways included',['Fukuoka','Day trip','Official prices'],['kid','nocar','budget'],'beyond'],
 ['fun','xkc','castle2','#e6efff','Kanazawa Castle Park','Free park grounds next to Kenrokuen; some rebuilt buildings are paid',['Kanazawa','History','Official prices'],['kid','nocar','budget'],'central'],
 ['fun','xhc','lantern','#fff3c4','Higashi Chaya district','Kanazawa\'s largest old geisha district, with lattice-fronted tea houses; free to walk',['Kanazawa','Old town','Official prices'],['kid','nocar','budget'],'central'],
 ['fun','xdn','ticket','#e6faf5','Fukui Dinosaur Museum day trip','From Kanazawa: Shinkansen to Fukui, the Echizen Railway to Katsuyama and the museum bus',['Kanazawa','Kid fav','Day trip','Official prices'],['kid','nocar'],'central'],
 ['fun','xto','lantern','#ffe3e3','Takayama old town and morning markets','The Sanmachi streets and the riverside and Jinya-mae markets, mornings until noon, all year; free',['Takayama','Free'],['kid','nocar','budget'],'central'],
 ['fun','xyk','ticket','#efe9ff','Festival Floats Exhibition Hall','The Takayama Festival\'s decorated floats, shown all year at Sakurayama Hachimangu',['Takayama','Indoors','Official prices'],['kid','nocar','budget'],'central'],
 ['fun','xal','mount','#e6efff','Tateyama Kurobe Alpine Route','From Tateyama Station (Toyama) to Ogizawa (Nagano) on a chain of mountain vehicles, no private cars; opens 15 April 2027',['Kanazawa','Takayama','Hakuba','Seasonal'],['nocar'],'central'],
 ['fun','hb','ticket','#e6efff','Hakuba Valley lift pass','All ten Hakuba resorts on one pass, and the valley shuttle buses on the days you ski. Tap + for more days',['Hakuba','Ski','Lift operators\' price'],[],'central'],
 ['tour','ftk','onigiri','#fff3c4','Tokyo food tour','With a local guide: Tsukiji breakfast, old Yanaka by day, or Shinjuku and Golden Gai by night',['Tokyo','Guided','Food'],['nocar'],'eat'],
 ['tour','fky','sushi','#ffe3e3','Kyoto food tour','With a local guide: Gion and kaiseki or Pontocho in the evening; sake or matcha tours by day',['Kyoto','Guided','Food'],['nocar'],'eat'],
 ['tour','fos','coffee','#e6faf5','Osaka food tour','With a local guide: Dotonbori by day, Shinsekai street food or Umeda bars by night',['Osaka','Guided','Food'],['nocar'],'eat'],
 ['tour','fhi','crane','#e6efff','Hiroshima food tour','With a local guide: an evening food tour, or a day in Saijo\'s sake breweries',['Hiroshima','Guided','Food'],['nocar'],'eat'],
 ['flight','flight','plane','#e6efff','Flights','Economy, return, for everyone',['Round trip'],[]],
 ['food','f:budget','onigiri','#f4faf8','Konbini & casual eats','Convenience stores, bakeries, ramen and gyudon',['Budget pick'],['budget','kid']],
 ['food','f:mid','coffee','#fff3c4','Cafés & family izakaya','A café lunch and an izakaya or family restaurant dinner',['Kid fav'],['kid']],
 ['food','f:treat','sushi','#ffe3e3','Treat yourself','Sit-down sushi, wagyu or kaiseki dinners',['Splurge'],[]],
 ['food','f:own','pen','#f4faf8','My own amount','Type what you expect to spend per person a day',['Your figure'],[]],
 ['move','a:train','train','#e6efff','Airport by train','Both ways; the fastest way into town',['Rail','Both ways'],['rail','nocar','budget']],
 ['move','a:bus','bus','#e6faf5','Airport by bus','Both ways; door to the big hotels and stations',['Both ways'],['nocar','kid']],
 ['move','a:taxi','taxi','#fff3c4','Airport taxi','From the airport taxi rank at a fixed fare, both ways; no booking needed',['Both ways','No booking'],['nocar','kid']],
 ['move','a:private','van','#ffe3e3','Private car with driver','Pre-booked; your driver meets you at arrivals and takes you to your hotel, both ways',['Both ways','Meets you'],['nocar','kid']],
 ['move','sh','train','#e6efff','Shinkansen between cities','The bullet train between Tokyo, Nagoya, Kyoto or Osaka, Hiroshima and Fukuoka; added when your trip has two of them',['Bullet train','Book ahead'],['rail','nocar']],
 ['move','jr','ticket','#e6efff','Japan Rail Pass','7 days of JR trains, for long trips',['Rail','7 days'],['rail','nocar']],
 ['move','ha','ticket','#e6faf5','Hokuriku Arch Pass','7 days: the Hokuriku Shinkansen from Tokyo to Kanazawa, and the trains from Kansai; for foreign visitors',['Rail','7 days','Central Japan'],['rail','nocar']],
 ['move','th','ticket','#fff3c4','Takayama-Hokuriku Area Tourist Pass','5 days: Nagoya to Takayama, the buses to Shirakawa-go and Kanazawa, and the trains back to Kansai; for foreign visitors',['Rail','Bus','5 days'],['rail','nocar']],
 ['move','tx','taxi','#fff3c4','Taxis around town','Short rides in the city, about 7 km each',['City'],['nocar','kid']],
 ['move','lg','bag','#e6faf5','Luggage delivery','Send big bags between the airport and your hotel; travel light on the train',['Hands-free','Airport'],[]],
 ['move','ic','ticket','#e6efff','ICOCA card','Tap-in card for trains, buses and shops in Kansai; pick it up at Kansai Airport',['Kansai','Trains'],[]],
 ['car','v:0','car','#ffe3e3','Compact','5 seats; Toyota Roomy, Nissan Note or similar; easy to park in cities and old towns',['Best value','Couples'],['budget'],'cars'],
 ['car','v:1','car','#e6efff','Estate / large car','5 seats and a big boot for suitcases; Volkswagen Golf estate or similar',['More luggage'],[],'cars'],
 ['car','v:2','suv','#e6faf5','SUV','5 seats; Toyota Corolla Cross, Mitsubishi Eclipse Cross or similar; mountains, snow and Hokkaido in winter',['Popular','Snow'],[],'cars'],
 ['car','v:3','van','#fff3c4','Minivan','6 to 7 seats; Toyota Sienta, Honda Odyssey or similar; one car for the whole family',['Families','Groups'],['kid'],'cars'],
 ['car','v:4','van','#efe9ff','Premium van','7 seats, roomy and quiet; Toyota Alphard, Vellfire or similar',['Treat','Groups'],['kid'],'cars'],
 ['pre','es','phone','#e6efff','eSIM data','Maps and messages from landing; one per adult and teen',['Before you fly','Per phone'],['kid','budget']],
 ['pre','ins','health','#e6faf5','Travel medical insurance','From about US$2 a day under 40; rises with age. code PACKSMART26 adds 8 weeks of theft cover',['Before you fly','Per person'],['kid']],
 ['pre','sm','sim','#ffe9f3','Travel SIM card','Data only, no phone number; pick it up at the airport. Instead of an eSIM',['For one traveller','Airport pickup'],[]],
 ['pre','wf','wifi','#e6efff','Pocket Wi-Fi','One device for every phone in your group; pick it up at the airport',['Families & groups','Airport pickup'],['kid']],
 ['pre','tax','receipt','#f4faf8','Departure tax','Japan\'s international tourist tax, usually added to your flight ticket',['Always included'],['budget']]];
// photos on cards: none (owner, 1 Dec 2026: a photo looked odd among the drawn icons); the format is {key:[src,alt,credit]}
var PH={};
// 3 Dec 2026: each tour's adult 'from' price, read on the tour operator's own pages (tours.arigatojapan.co.jp, the
// schema.org Offer and the 'Adults from' line), and 1 = all ages (0-2 free, 3-12 half price, 13 and up the adult price),
// 0 = everyone 20 and over. A seller's price, labelled as such on the line; re-check with the quarterly fare check.
var FTCK='3 Dec 2026';
var FT={ftk:['Tokyo food tour (with a local guide)',[['Tsukiji breakfast tour','tsukiji-breakfast-tour',28050,1],['Old Town Tokyo, Yanaka (daytime)','yanaka-food-tour',28050,1],['Shinjuku and Golden Gai (evening)','shinjuku-golden-gai-tour',26400,0]]],
 fky:['Kyoto food tour (with a local guide)',[['Gion and kaiseki (evening)','kyoto-gion-night-tour',33550,1],['Pontocho food tour (evening)','kyoto-pontocho-tour',26950,1],['Sake brewery tour','kyoto-sake-brewery',27500,0],['Matcha green tea tour','kyoto-matcha-tour',26950,1]]],
 fos:['Osaka food tour (with a local guide)',[['Dotonbori food tour (daytime)','osaka-dontonbori-day-tour',25300,1],['Shinsekai street food (evening)','osaka-shinsekai-evening',26400,1],['Craft beer in Umeda (evening)','umeda-craft-beer-tour',25000,0]]],
 fhi:['Hiroshima food tour (with a local guide)',[['Hiroshima food tour (evening)','best-of-hiroshima-tour',26950,1],['Saijo sake brewery tour','hiroshima-sake-town-day',25300,0]]]};
var NIGHTS={nt:'Tokyo',nk:'Kyoto',no:'Osaka',nh:'Hokkaido',nf:'Fukuoka',nhr:'Hiroshima',nng:'Nagoya',nkz:'Kanazawa',nty:'Takayama',nhk:'Hakuba'},ADD={nt:3,nk:2,no:2,nh:3,nf:2,nhr:2,nng:2,nkz:2,nty:2,nhk:3,hb:3,dn:1,ds:1,tx:4,cr:2,us:1};
function state(c){var k=c[1],g=ppl0();
 var PPL={ad:['adult',1],ch:['child',0],tn:['teen',0],in:['little one',0]};
 if(PPL[k]){var pn=S[k],w=PPL[k][0];return {n:pn,q:1,ppl:1,unit:w,min:PPL[k][1],label:'Group count',big:pn+' '+(pn===1?w:(w==='child'?'children':w+'s')).replace(/^./,function(c){return c.toUpperCase();})};}
 if(k.indexOf('h:')===0){var hk=k.slice(2),on=$('hstyle').value===hk,Hs=D.hotelStyles[hk],city=CK.filter(function(x){return S[x];})[0]||'nt';
  if(hk==='own')return {n:on?1:0,radio:1,label:'Per night, all rooms',pr:on&&num('hotel')?[num('hotel'),num('hotel')]:null,note:'type it below'};
  return {n:on?1:0,radio:1,label:'Per room a night, '+NIGHTS[city],pr:[Hs.by[city][0],Hs.by[city][1]]};}
 if(k.indexOf('c:')===0){var ck=k.slice(2),cn=S[ck],Hc=hotelBy(),rr=S.rm;return {n:cn?1:0,city:1,label:cn?cn+' night'+(cn>1?'s':'')+' · set in Nights':'Hotel per night, '+rr+' room'+(rr>1?'s':''),pr:Hc&&Hc.by?(cn?[Hc.by[ck][0]*rr*cn,Hc.by[ck][1]*rr*cn]:[Hc.by[ck][0]*rr,Hc.by[ck][1]*rr]):null,note:'your own hotel figure'};}
 if(NIGHTS[k]){var n=S[k],H=hotelBy(),r=S.rm;var pr=H&&H.by?(n?[H.by[k][0]*r*n,H.by[k][1]*r*n]:[H.by[k][0]*r,H.by[k][1]*r]):null;
  return {n:n,q:1,unit:'night',label:n?n+' night'+(n>1?'s':'')+', '+r+' room'+(r>1?'s':''):'Per night, '+r+' room'+(r>1?'s':''),pr:pr,note:H&&H.by?'':'your own hotel figure'};}
 if(k==='dn'||k==='ds'){var d=D.disney,dc=D.disneyChild,kid=dc.c*g.ch+dc.j*g.tn,n2=S[k]||1;return {n:S[k],q:1,unit:'day',label:S[k]?S[k]+' day'+(S[k]>1?'s':'')+', group':'1 day, group',pr:[(d.lo*S.ad+kid)*n2,(d.hi*S.ad+kid)*n2]};}
 if(k==='sanrio'){var r2=D.sanrio,m=g.ad+g.ch;return {n:$('sanrio').value==='1'?1:0,label:'Group tickets',pr:[r2.lo*m,r2.hi*m]};}
 if(k==='us'){var un=S.us||1,uv=D.usj.a*g.ad*un;return {n:S.us,q:1,unit:'day',label:(S.us?S.us+' day'+(S.us>1?'s':''):'1 day')+', adults, from',pr:[uv,uv],note:''};}
 var LGL={narita:'https://klook.tpo.lu/dc2ejBgY',haneda:'https://klook.tpo.lu/jmWXAbkc',kansai:'https://klook.tpo.lu/YhvjP926'};
 if(k==='lg')return {n:S.lg,label:'Airport ⇄ hotel',pr:null,note:'price on the booking site',hide:!LGL[arr.value]};
 if(k==='ic')return {n:S.ic,label:'Per person',pr:null,note:'price on the booking site',hide:arr.value!=='kansai'};
 if(k==='hp'){var hq2=Math.round(D.harrypotter.usd*D.usdJpy/100)*100*g.ad;return {n:S.hp,label:'Adults and teens, from',pr:[hq2,hq2]};}
 if(k==='bl'||k==='kn'||k==='fh'||k==='su'){var tv=usdY(D.tours[k])*(g.ad+g.ch);return {n:S[k],label:(g.ad+g.ch)+' people, from',pr:[tv,tv]};}
 if(k==='pv'){var pcn=g.cars,pvv=usdY(D.tours.pv)*pcn;return {n:S.pv,label:pcn+' car'+(pcn>1?'s':'')+', from',pr:[pvv,pvv]};}
 if(k==='sm'){var smn=D.sim.a*g.ad;return {n:S.sm,label:g.ad+' SIM'+(g.ad>1?'s':'')+', from',pr:[smn,smn]};}
 if(k==='wf'){var wv=D.wifi.day*g.days;return {n:S.wf,label:'1 device, '+g.days+' days, from',pr:[wv,wv]};}
 if(k==='sh'){var SH=shin();if(!SH.on)return {n:0,off:1,label:'Add two cities on the line: Tokyo, Nagoya, Kyoto or Osaka, Hiroshima, Fukuoka',pr:null};if(SH.jr)return {n:1,fixed:1,label:'Covered by your rail pass',pr:null,note:'Nozomi trains cost extra'};return {n:1,fixed:1,label:SH.route.join(' → '),pr:[SH.lo,SH.hi]};}
 if(k==='tl'){var tn2=g.ad+g.ch;return {n:S.tl,label:'Group, rough guide',pr:[D.teamlab.lo*tn2,D.teamlab.hi*tn2]};}
 if(k==='sk')return {n:S.sk,label:'Group, web tickets',pr:[D.shibuyasky.lo*g.ad+D.shibuyasky.c*g.ch,D.shibuyasky.hi*g.ad+D.shibuyasky.c*g.ch]};
 if(k==='tr')return {n:S.tr,label:'Group, one deck or both',pr:[D.skytree.alo*g.ad+D.skytree.clo*g.ch,D.skytree.ahi*g.ad+D.skytree.chi*g.ch]};
 if(k==='pk'){var pq=D.peacepark,pl=S.ad*pq.base[0]+g.tn*pq.base[1]+g.ch*pq.base[2];return {n:S.pk,label:'Group, half a day',pr:[pl,pl+S.ad*pq.extra[0]+g.tn*pq.extra[1]+g.ch*pq.extra[2]]};}
 if(k==='bp'){var bq=D.beppu,bl=S.ad*bq.base[0]+g.tn*bq.base[1]+g.ch*bq.base[2];return {n:S.bp,label:'Group, day trip',pr:[bl,bl+S.ad*bq.extra[0]+g.tn*bq.extra[1]+g.ch*bq.extra[2]]};}
 if(k==='ns'){var nq=D.nagasaki,nl=S.ad*nq.base[0]+g.tn*nq.base[1]+g.ch*nq.base[2];return {n:S.ns,label:'Group, day trip',pr:[nl,nl+S.ad*nq.extra[0]+g.tn*nq.extra[1]+g.ch*nq.extra[2]]};}
 if(k==='mj'){var mq=D.miyajima,ml=S.ad*(2*mq.tram[0]+2*mq.ferry[0]+mq.tax+mq.shrine[0])+g.tn*(2*mq.tram[0]+2*mq.ferry[0]+mq.tax+mq.shrine[1])+g.ch*(2*mq.tram[1]+2*mq.ferry[1]+mq.tax+mq.shrine[2]);return {n:S.mj,label:'Group, day trip',pr:[ml,ml+(S.ad+g.tn)*mq.rope[0]+g.ch*mq.rope[1]]};}
 if(k==='sg'){var sq=sgCost();return {n:S.sg,label:'Group, day trip',pr:[sq[0],sq[1]]};}
 if(D.sights[k]){var sd=D.sights[k];if(sd.free)return {n:S[k],label:'No ticket needed',pr:null,note:'Free'};if(sd.np)return {n:S[k],label:'Entry, paid at the temple',pr:null,note:'not priced yet'};return {n:S[k],label:'Group entry',pr:sgt(k)};}
 if(k==='kr'){var kq=D.kenrokuen.a*S.ad+D.kenrokuen.c*(g.tn+g.ch);return {n:S.kr,label:'Group entry',pr:[kq,kq]};}
 if(k==='jy'){var jq=D.jinya.a*S.ad;return {n:S.jy,label:'Group entry (18 and under free)',pr:[jq,jq]};}
 if(k==='hn'){var hq3=D.hidanosato.a*g.ad+D.hidanosato.c*g.ch;return {n:S.hn,label:'Group entry',pr:[hq3,hq3]};}
 if(k==='gp'){var gq2=gpCost();return {n:S.gp,label:(S.gp===2?'Standard':'Premium')+', weekday to weekend, group',pr:gq2};}
 if(k==='lj')return {n:S.lj,label:'1-day tickets, by date, group',pr:ljCost()};
 if(k==='nc')return {n:S.nc,label:'Group entry',pr:ncCost()};
 if(k==='mg')return {n:S.mg,label:'Group entry',pr:mgCost()};
 if(k==='hb'){var hd2=Math.max(1,S.hb),hl3=liftCost(hd2);return {n:S.hb,q:1,unit:'day',label:(S.hb?S.hb+' day'+(S.hb>1?'s':''):'1 day')+', group',pr:[hl3,hl3]};}
 if(k==='ha'){var hv3=D.archPass.a*g.ad+D.archPass.c*g.ch;return {n:S.ha,label:'7 days, group',pr:[hv3,hv3]};}
 if(k==='th'){var tv3=D.thPass.a*g.ad+D.thPass.c*g.ch;return {n:S.th,label:'5 days, group',pr:[tv3,tv3]};}
 if(k==='gh'){var gg=D.ghibli.a*S.ad+D.ghibli.t*g.tn+D.ghibli.c*g.ch;return {n:S.gh,label:'Group entry',pr:[gg,gg+D.ghibli.i*g.inf]};}
 if(k==='np'||k==='fi')return {n:S[k],label:'Entry',pr:null,note:'Free'};
 if(k==='yt')return {n:S.yt,label:'An evening',pr:null,note:'In your food budget'};
 if(FT[k])return {n:S[k],label:'Group, one tour',pr:ftc(k)};
 if(k==='zoo')return {n:$('zoo').value==='1'?1:0,label:'Group entry',pr:[D.uenozoo.a*g.ad,D.uenozoo.a*g.ad]};
 if(k==='jr'){var j=D.jrpass,v=j.a*g.ad+j.c*g.ch;return {n:$('jr').value==='1'?1:0,label:'7 days, group',pr:[v,v]};}
 if(k==='tx'){var t=Math.max(1,S.tx);return {n:S.tx,q:1,unit:'ride',label:S.tx?S.tx+' ride'+(S.tx>1?'s':''):'Per ride',pr:[D.taxi.lo*g.cars*t,D.taxi.hi*g.cars*t]};}
 if(k==='cr'){var cd=Math.max(1,S.cr),rc=rCars();return {n:S.cr,q:1,unit:'day',label:(S.cr?S.cr+' day'+(S.cr>1?'s':''):'Per day')+(rc>1?', '+rc+' cars':'')+', '+carCls()[1].replace(/ \(.*/,'').toLowerCase(),pr:carCost(cd),hot:1};}
 if(k.indexOf('v:')===0){var vi=+k.slice(2),vc=D.carhire.classes[vi],vd=carDay(vc);var von=S.cr&&S.cv===vi;if(von)return {n:S.cr,q:1,unit:'day',label:S.cr+' day'+(S.cr>1?'s':'')+(rCars()>1?', '+rCars()+' cars':''),pr:carCost(S.cr)};return {n:0,radio:1,label:'Per car a day',pr:vd};}
 if(k==='es'){var ep=D.esim.plans.filter(function(x){return x[0]>=g.days;})[0]||D.esim.plans[D.esim.plans.length-1],en=Math.max(1,Math.ceil(g.days/ep[0])),ev=Math.round(ep[2]*en*g.ad*D.usdJpy/10)*10;return {n:S.es,label:g.ad+' phone'+(g.ad>1?'s':'')+', '+g.days+' days',pr:[ev,ev]};}
 if(k==='ins')return {n:S.ins,label:g.ad+' adult'+(g.ad>1?'s':'')+', '+g.days+' days',pr:[Math.round(D.insurance.lo*g.days*g.ad*D.usdJpy/100)*100,Math.round(D.insurance.hi*g.days*g.ad*D.usdJpy/100)*100]};
 if(k==='tax'){var pp=g.ad+g.ch+g.inf;return {n:1,fixed:1,label:pp+' × ¥'+D.tax.each.toLocaleString('en-US'),pr:[D.tax.each*pp,D.tax.each*pp]};}
 if(k==='flight'){var fr=$('from').value,pp2=g.ad+g.ch+g.inf;if(fr==='own'&&num('fly'))return {n:1,flight:1,label:'Your figure',pr:[num('fly'),num('fly')]};
  if(FARE&&fr&&fr!=='own')return {n:1,flight:1,label:pp2+' × economy return, from '+cityName(fr),pr:[FARE.lo*pp2,FARE.hi*pp2]};return {n:0,flight:1,label:'Choose your city',pr:null,note:'fares from your city'};}
 if(k.indexOf('f:')===0){var fk=k.slice(2),F=D.foodStyles[fk],fw=g.ad+(g.ch+g.inf)/2,on=$('fstyle').value===fk;
  if(fk==='own')return {n:on?1:0,radio:1,label:'Per person a day',pr:on&&num('food')?[num('food')*(g.ad+g.ch+g.inf)*g.days,num('food')*(g.ad+g.ch+g.inf)*g.days]:null,note:'type it below'};
  return {n:on?1:0,radio:1,label:g.days+' days, group',pr:[Math.round(F.lo*fw*g.days),Math.round(F.hi*fw*g.days)]};}
 if(k.indexOf('a:')===0){var ak=k.slice(2),have=kindsOf(arr.value),on2=KIND===ak;if(!have[ak])return {n:0,radio:1,off:1,label:'Not at this airport',pr:null};
  var pr2=ak==='private'?pickCost():airCost(ak);return {n:on2?1:0,radio:1,label:ak==='private'?(pr2?'Both ways, about':'Both ways'):'Both ways, group',pr:pr2,note:ak==='private'&&!pr2?'not priced for this airport yet':''};}
 return {n:0};}
function items(){var cur=TABS.filter(function(t){return t[0]===TAB;})[0]||TABS[0],g=ppl0();if(cur[0]!==TAB)TAB=cur[0];var exs=document.getElementById('examples');if(exs)exs.hidden=TAB!==TABS[0][0];   /* example trips only on the first step (B120) */
if((TAB==='stays'||TAB==='food')&&!INSUI){INSUI=1;try{styleUI();}finally{INSUI=0;}}
 $('mtabs').innerHTML=TABS.map(function(t){var v=tabSum(t[0]);return '<button type="button" role="tab" data-tab="'+t[0]+'" aria-selected="'+(t[0]===TAB)+'">'+ico(TICO[t[0]],'ti')+t[2]+(v?' <i class="tp">'+v+'</i>':'')+'</button>';}).join('');
 stepUI();trayH();
 $('memo').innerHTML=ico(TICO[cur[0]],'hi');$('mtitle').textContent=cur[4]||cur[2];$('msub').textContent=cur[3]+' Prices are for your group.';
 $('fchips').innerHTML='<button type="button" data-fil="" aria-pressed="'+(!FIL)+'" class="all">All options</button>'+FILS.map(function(f){return '<button type="button" data-fil="'+f[0]+'" aria-pressed="'+(FIL===f[0])+'"><span aria-hidden="true">'+f[1]+'</span> '+f[2]+'</button>';}).join('');
 if(typeof trayBtn==='function')trayBtn();if(typeof drUI==='function')drUI();var frx=$('from').value,flyX=OTHER||(frx&&FLYC.indexOf(frx)<0);[].forEach.call(document.querySelectorAll('.extra'),function(x){x.hidden=x.getAttribute('data-tab')!==TAB||(TAB==='flight'&&!flyX);});var isR=TAB==='review',isB=TAB==='book';if(isB)carBox();$('rpanel').hidden=!isR;$('bpanel').hidden=!isB;document.querySelector('.filters').hidden=true;FIL='';var ctb=cityTabs();if(ctb){$('fchips').innerHTML=ctb.map(function(x){return '<button type="button" data-cf="'+x+'" aria-pressed="'+(CF[TAB]===x)+'">'+esc((D.areaNames[x]||'').replace(/ \(.*\)/,''))+'</button>';}).join('');document.querySelector('.filters').hidden=false;}if(isR)rrows();
 var list=(TAB==='review'||TAB==='book')?[]:(cityTabs(),CARDS.filter(function(c){return c[0]===TAB&&!state(c).hide&&(!FIL||c[7].indexOf(FIL)>=0)&&cityOK(c);}));var pp0=g.ad+g.ch+g.inf,nn0=nsum(),fr0=$('from').value,FSN={budget:'Konbini & casual',mid:'Cafés & izakaya',treat:'Treat yourself',own:'Your food figure'};
 var ncity=CK.filter(function(x){return S[x];}).length,hsn0={budget:'Budget',mid:'Mid-range',upscale:'Upscale',luxury:'Luxury',own:'Your rate'}[$('hstyle').value]||'';
 $('mcount').textContent={trav:pp0+' travellers · '+(STYLE?STY[STYLE][0]:'Custom'),cities:ncity+' cit'+(ncity===1?'y':'ies')+' · '+nn0+' nights',stays:hsn0+(S.se?' · '+SEAS[S.se][1]:'')+' · '+S.rm+' room'+(S.rm>1?'s':'')+' · '+nn0+' nights',
  flight:fr0&&fr0!=='own'?cityName(fr0)+' · economy return':'Choose your city',food:(FSN[$('fstyle').value]||'')+' · '+(nn0+1)+' days',fun:'Parks, sights and tickets',tour:'With a guide or a driver',
  car:S.cr?carCls()[1].replace(/ \(.*/,'')+' · '+S.cr+' day'+(S.cr>1?'s':''):'No car yet',move:'Arrival: '+(D.airport[arr.value]||{name:''}).name.replace(/ \(.*\)/,'')+' · '+({train:'Train',bus:'Bus',taxi:'Taxi',private:'Private car'}[KIND]||''),pre:'Before you fly',review:'Estimate: '+$('barfull').textContent.replace(/^About /,'about '),book:'Estimate: '+$('barfull').textContent.replace(/^About /,'about ')}[TAB]||'';
 if($('psel'))$('psel').textContent=fr0&&fr0!=='own'?'Selected: '+cityName(fr0):'';
 var GRPN={big:['castle','Big theme parks','the full-day splurge'],tokyo:['tower','Tokyo favourites','art, views and city days'],tours:['mount','Day trips','with a guide or a driver'],beyond:['torii','Beyond the Golden Route','further west, at your own pace'],osaka:['castle2','Osaka','the castle, the bay and the city lights'],kyoto:['torii','Kyoto','temples, shrines and a castle'],nara:['deer','Nara','a day trip by train'],central:['gassho','Central Japan','Nagoya, Kanazawa, Takayama and the Alps'],eat:['sushi','Food & drink tours','with a local guide; the price is on each tour\'s page'],cars:['car','Pick your car','tap one, then set the days on it; up to 4 people a car, 6 a van']},lastG='';
 var hok=TAB==='cities'&&S.nh&&!S.cr?'<div class="hokcar"><span aria-hidden="true">🚗</span><div><b>Exploring Hokkaido?</b><small>Lakes, ski towns and open country are far from the train lines; most visitors drive.</small></div><button type="button" data-hokcar="1">+ Add a rental car</button></div>':'';
 if(TAB==='flight')list=[];
 $('items').innerHTML=hok+(TAB==='flight'?flyCards():list.length?list.map(function(c){var st=state(c),k=c[1],on=st.n>0,gh='';if(c[8]&&c[8]!==lastG){lastG=c[8];var gn=GRPN[c[8]];gh='<h3 class="cgrp">'+ico(gn[0],'gi')+' '+gn[1]+' <small>'+gn[2]+'</small>'+(c[8]==='cars'&&LK.cars?'<a class="cgl" href="'+esc(LK.cars[1])+'" target="_blank" rel="nofollow noopener sponsored" data-ps-placement="budget-cars-pick" data-go="cars">Compare live prices (partner link) →</a>':'')+'</h3>';}
  var price=st.big?esc(st.big):st.pr?rng(st.pr[0],st.pr[1]):'<em>'+esc(st.note||'')+'</em>';
  var act=st.fixed?'<button type="button" class="add rm" disabled>✓ Included</button>'
   :st.flight?'<button type="button" class="add'+(on?' rm':'')+'" data-act="from">'+(on?'✎ Change city':'Choose city')+'</button>'
   :st.off?'<button type="button" class="add" disabled>Not here</button>'
   :st.radio?(on?'<button type="button" class="add rm" disabled>✓ Selected</button>':'<button type="button" class="add" data-act="pick" data-k="'+k+'">Choose</button>')
   :st.ppl?'<div class="qty"><button type="button" data-act="dec" data-k="'+k+'" aria-label="Fewer"'+(st.n<=st.min?' disabled':'')+'>−</button><b>'+st.n+'</b><button type="button" data-act="inc" data-k="'+k+'" aria-label="More">+</button></div>'
   :st.q&&on?'<div class="qty"><button type="button" data-act="dec" data-k="'+k+'" aria-label="Fewer">−</button><b>'+st.n+' '+st.unit+(st.n>1?'s':'')+'</b><button type="button" data-act="inc" data-k="'+k+'" aria-label="More">+</button></div>'
   :st.city?(on?'<button type="button" class="add rm" data-act="crm" data-k="'+k+'">✓ Added</button>':'<button type="button" class="add" data-act="cadd" data-k="'+k+'">+ Add</button>')
   :on?'<button type="button" class="add rm" data-act="rm" data-k="'+k+'">✓ Added</button>':'<button type="button" class="add" data-act="add" data-k="'+k+'">+ Add to Trip</button>';
  if(k==='gp'&&on)act='<div class="gpv" role="radiogroup" aria-label="Day pass">'+[[1,'Premium'],[2,'Standard']].map(function(x){return '<button type="button" role="radio" data-act="gpv" data-k="gp" data-v="'+x[0]+'" aria-checked="'+(S.gp===x[0])+'">'+x[1]+'</button>';}).join('')+'</div>';
  var tap='',badge='';
  if(st.fixed){badge='<span class="tb on" aria-hidden="true">✓</span>';act='';}
  else if(st.radio&&!st.off){tap=on?'':'pick';badge='<span class="tb'+(on?' on':'')+'" aria-hidden="true">'+(on?'✓':'')+'</span>';act='';}
  else if(!st.ppl&&!st.flight&&!st.off&&!(st.q&&on)){tap=on?'rm':'add';badge='<span class="tb'+(on?' on':'')+'" aria-hidden="true">'+(on?'✓':'+')+'</span>';act=k==='gp'&&on?act:'';}
  return gh+'<div class="it'+(on&&!st.fixed&&(!st.ppl||st.n>0)?' on':'')+(st.off?' off':'')+(tap||st.radio?' tapc':'')+'"'+(tap?' data-tap="'+tap+'" data-k="'+k+'" role="button" tabindex="0" aria-pressed="'+on+'"':'')+'>'+badge+'<div class="tags">'+c[6].map(function(x,i){return '<span class="t'+(x==='Kid fav'?'f':Math.min(i,2))+'">'+esc(x)+'</span>';}).join('')+'</div>'+
   (PH[k]?'<div class="art ph"><img src="'+PH[k][0]+'" alt="'+esc(PH[k][1])+'" width="96" height="96" loading="lazy"></div>':'<div class="art" style="background:'+c[3]+'" aria-hidden="true">'+ICON[c[2]]+'</div>')+'<h3>'+esc(c[4])+'</h3>'+(PH[k]?'<small class="phc">Photo: '+esc(PH[k][2])+'</small>':'')+'<p>'+esc(c[5])+'</p><div class="foot">'+(st.ppl?'':'<div class="pr"><small>'+esc(st.label||'')+'</small>'+price+'</div>')+act+'</div></div>';}).join('')
  :(TAB==='review'||TAB==='book'||TAB==='flight')?'':'<p class="none">Nothing here matches that filter. <button type="button" data-fil="'+FIL+'">Show all</button></p>');
 // the tray
 var cities=CK.filter(function(k){return S[k];}).map(function(k){return NIGHTS[k]+' ('+S[k]+'n)';}),pp=g.ad+g.ch+g.inf,nn=nsum(),cnt=0;
 CARDS.forEach(function(c){var st=state(c);if(st.n&&!st.ppl&&!st.city)cnt++;});
 $('tcount').textContent=cnt;$('tmode').textContent=(STYLE?STY[STYLE][0]:'Custom').toUpperCase();
 var fs=$('fstyle').value,fsn={budget:'Konbini & casual eats',mid:'Cafés & izakaya',treat:'Treat yourself',own:'Your food figure'}[fs]||'';
 var hsn={budget:'Budget stays',mid:'Mid-range stays',upscale:'Upscale stays',luxury:'Luxury stays',own:'Your hotel rate'}[$('hstyle').value]||'',frn=$('from').value&&$('from').value!=='own'?cityName($('from').value)+' flights':'';
 $('tsum').textContent=cities.length?[cities.join(' · '),hsn,frn||fsn].filter(Boolean).join(' · '):'Tap "+ Add" on a city to start!';
 if($('whol'))$('whol').textContent=S.ad+S.tn+' adult'+(S.ad+S.tn>1?'s':'')+(S.ch+S.in?', '+(S.ch+S.in)+' kid'+(S.ch+S.in>1?'s':''):'');
 var fr=$('from').value;if($('froml'))$('froml').textContent=fr&&fr!=='own'?cityName(fr):fr==='own'?'Your own fare':'Flying from';
 var wl=document.querySelector('[data-g="way"]');$('waylab').hidden=!wl||wl.hidden;var wg=$('waylab').closest('.mvg');if(wg)wg.hidden=!wl||wl.hidden;}
function carBox(){}
function openSheet(id){['whosheet','fromsheet'].forEach(function(x){var o=x===id&&$(x).hidden;$(x).hidden=!o;$(x==='whosheet'?'whob':'fromb').setAttribute('aria-expanded',o);});}


[].forEach.call(document.querySelectorAll('[data-close]'),function(b){b.addEventListener('click',function(){openSheet('');});});
document.querySelector('.planner').addEventListener('keydown',function(e){var c=e.target.closest&&e.target.closest('.it[data-tap]');if(c&&e.target===c&&(e.key==='Enter'||e.key===' ')){e.preventDefault();c.click();}});
function goTab(t,how){if(!t||t===TAB)return;TAB=t;FIL='';items();track('tab',TAB);if(how)track('step',how);scrollTo(0,0);var sel=document.querySelector('#mtabs [aria-selected=true]');if(sel&&sel.scrollIntoView)sel.scrollIntoView({inline:'center',block:'nearest'});}
function stepUI(){var i=TABS.map(function(t){return t[0];}).indexOf(TAB),pv=TABS[i-1],nx=TABS[i+1],n=$('stepnav');if(!n)return;
 n.innerHTML=(pv?'<button type="button" class="sp" data-step="'+pv[0]+'" aria-label="Back to '+esc(pv[2])+'">‹ <span>'+esc(pv[2])+'</span></button>':'<span></span>')+'<span class="sdots" aria-hidden="true">'+(i+1)+' / '+TABS.length+'</span>'+(nx?'<button type="button" class="sn" data-step="'+nx[0]+'">Next: '+esc(nx[2])+' ›</button>':'<span></span>');}
(function(){var n=document.getElementById('stepnav'),pl=document.querySelector('.planner');if(n&&pl)pl.appendChild(n);})();
function trayH(){var b=document.getElementById('bar');if(b)document.documentElement.style.setProperty('--trayh',(b.offsetHeight||0)+'px');}
addEventListener('resize',trayH);setTimeout(trayH,300);
$('stepnav').addEventListener('click',function(e){var b=e.target.closest('[data-step]');if(b)goTab(b.getAttribute('data-step'),b.className==='sn'?'next':'back');});
(function(){var pl=document.querySelector('.planner'),x0=null,y0=0;if(!pl)return;
 pl.addEventListener('touchstart',function(e){var t=e.touches[0];x0=e.target.closest('input,select,textarea,.carbox,.qty,.step,.chips')?null:t.clientX;y0=t.clientY;},{passive:true});
 pl.addEventListener('touchend',function(e){if(x0===null)return;var t=e.changedTouches[0],dx=t.clientX-x0,dy=t.clientY-y0;x0=null;if(Math.abs(dx)<70||Math.abs(dy)>Math.abs(dx)*.6)return;var ids=TABS.map(function(z){return z[0];}),i=ids.indexOf(TAB);goTab(ids[dx<0?i+1:i-1],dx<0?'swipe-next':'swipe-back');},{passive:true});
 addEventListener('keydown',function(e){if(e.altKey||e.ctrlKey||e.metaKey||/INPUT|SELECT|TEXTAREA/.test((document.activeElement||{}).tagName||''))return;if(e.key!=='ArrowRight'&&e.key!=='ArrowLeft')return;var ids=TABS.map(function(z){return z[0];}),i=ids.indexOf(TAB);goTab(ids[e.key==='ArrowRight'?i+1:i-1],'key');});})();
$('mtabs').addEventListener('click',function(e){var b=e.target.closest('[data-tab]');if(!b)return;goTab(b.getAttribute('data-tab'));});
document.addEventListener('click',function(e){var b=e.target.closest('[data-cf]');if(!b)return;CF[TAB]=b.getAttribute('data-cf');track('city_tab',TAB+'_'+CF[TAB]);items();});
document.querySelector('.planner').addEventListener('click',function(e){var sb=e.target.closest('[data-se]');if(sb){S.se=+sb.getAttribute('data-se');applySeason();seasonUI();styleUI();calc();track('season',SEAS[S.se][0]);return;}var fc=e.target.closest('[data-fly]');if(fc){var c=fc.getAttribute('data-fly');if(c==='other'){OTHER=true;$('fromrow').hidden=false;items();try{$('fromrow').scrollIntoView({block:'center',behavior:'smooth'});$('from').focus({preventScroll:true});}catch(x){}track('from','other');return;}OTHER=false;$('from').value=c;$('fromrow').hidden=true;track('from',c);fareUI();items();return;}var hb=e.target.closest('[data-hokcar]');if(hb){S.cv=2;setS('cr',ADD.cr||2);TAB='car';FIL='';calc();items();scrollTo(0,0);track('add','cr-hokkaido');return;}if(e.target.closest('#rpanel,#bpanel'))return;var f=e.target.closest('[data-fil]');if(f){var v=f.getAttribute('data-fil');FIL=(!v||FIL===v)?'':v;items();track('filter',FIL);return;}
 var b=e.target.closest('[data-act]')||e.target.closest('.it[data-tap]');if(!b||b.disabled)return;var k=b.getAttribute('data-k'),a=b.getAttribute('data-act')||b.getAttribute('data-tap');if(!a)return;
 if(a==='gpv'){setS('gp',+b.getAttribute('data-v'));calc();track('pick','gp-'+b.getAttribute('data-v'));return;}
 if(a==='from'){var pl=document.querySelector('.panel');if(pl)pl.scrollIntoView({behavior:'smooth',block:'center'});return;}
 if(a==='cadd'||a==='crm'){var ck2=k.slice(2);setS(ck2,a==='cadd'?(ADD[ck2]||2):0);calc();track(a==='cadd'?'add':'remove',k);return;}
 if(a==='pick'){if(k.indexOf('h:')===0){$('hstyle').value=k.slice(2);fire($('hstyle'));}else if(k.indexOf('f:')===0){$('fstyle').value=k.slice(2);fire($('fstyle'));}else if(k.indexOf('v:')===0){S.cv=+k.slice(2);if(!S.cr)S.cr=ADD.cr;calc();}else{KIND=k.slice(2);ways();calc();}track('pick',k);return;}
 if(k&&k.indexOf('v:')===0)k='cr';
 if(['sanrio','zoo','jr'].indexOf(k)>=0){$(k).value=a==='add'?'1':'0';fire($(k));}
 else{var n=S[k];n=a==='add'?(ADD[k]||1):a==='rm'?0:a==='inc'?Math.min(MAX[k],n+1):Math.max(k==='ad'?1:0,n-1);setS(k,n);if(['ad','tn','ch','in'].indexOf(k)>=0)setS('rm',Math.max(1,Math.ceil((S.ad+S.tn+S.ch)/2)));calc();}
 track(a==='add'||a==='inc'?'add':'remove',k);});
function rrows(){var g=ppl0(),out=[],has={};CARDS.forEach(function(c){var st=state(c);if(!st.n||st.off||st.ppl||st.city)return;var k=c[1],per='',ttl=c[4];
  if(k.indexOf('h:')===0){has.stays=1;return;}
  if(k.indexOf('a:')===0){var ak2=k.slice(2),ap=(D.airport[arr.value]||{name:''}).name,aw=ak2==='private'?null:(function(){var ws=(D.airport[arr.value]||{ways:[]}).ways;return ws.filter(function(x){return x.id===way.value&&x.k===ak2;})[0]||ws.filter(function(x){return x.k===ak2;})[0]||null;})();ttl={train:'Airport train',bus:'Airport bus',taxi:'Airport taxi',private:'Private car'}[ak2]+(ap?': '+ap:'');st=Object.assign({},st,{label:(aw&&aw.name?aw.name+', ':ak2==='private'?'your driver meets you at arrivals, ':'')+'both ways, for the group'+(ak2==='private'&&st.pr?', about':'')});}
  if(c[0]==='food')ttl='Food: '+c[4].charAt(0).toLowerCase()+c[4].slice(1);
  if(CK.indexOf(k)>=0){var Hh=hotelBy(),hn={budget:'Budget',mid:'Mid-range',upscale:'Upscale',luxury:'Luxury',own:'your own rate'}[$('hstyle').value]||'';ttl=c[4]+' hotel: '+st.n+' night'+(st.n>1?'s':'');st=Object.assign({},st,{label:S.rm+' room'+(S.rm>1?'s':'')+', '+hn+(Hh&&Hh.by&&Hh.by[k]?' ('+rng(Hh.by[k][0],Hh.by[k][1])+' a room a night)':''),chg:1});}
  else if(st.q&&st.pr&&st.n>1)per='('+rng(st.pr[0]/st.n,st.pr[1]/st.n)+' a '+st.unit+')';
  var right=st.q?'<div class="rq"><button type="button" data-act="'+(st.n>1?'dec':'rm')+'" data-k="'+k+'" aria-label="'+(st.n>1?'Fewer':'Remove')+'">'+(st.n>1?'−':'🗑')+'</button><b>'+st.n+'</b><button type="button" class="p" data-act="inc" data-k="'+k+'" aria-label="More">+</button></div>'
   :(['sanrio','zoo','jr','es','ins','tl','bl','hp','kn','fh','pv','su','sm','wf','lg','ic','sk','tr','gh','np','fi','mj','ns','bp','pk','yt','ftk','fky','fos','fhi','sg','kr','jy','hn','ha','th','gp','lj','nc','mg','xoc','xkv','xum','xdt','xkk','xfu','xnj','xas','xkm','xnr','xdz','xkm2','xkc','xhc','xdn','xto','xyk','xal','xhj','xsk'].indexOf(k)>=0)?'<div class="rq"><button type="button" data-act="rm" data-k="'+k+'" aria-label="Remove">🗑</button><b>1</b></div>'
   :st.fixed?'':'<button type="button" class="rch" data-tabgo="'+c[0]+'">Change</button>';
  has[c[0]]=1;out.push('<div class="rrow"><span class="ri" style="background:'+c[3]+'" aria-hidden="true">'+ICON[c[2]]+'</span><div class="rt"><h3>'+esc(ttl)+'</h3><div class="rp">'+(st.pr?rng(st.pr[0],st.pr[1]):'<small style="margin:0">'+esc(st.note||'not priced yet')+'</small>')+(per?'<small>'+per+'</small>':'')+'</div><div class="rs">'+esc(st.label||'')+(st.chg?' · <a href="#mtabs" class="rchl" data-tabgo="stays">Change</a>':'')+'</div></div>'+right+'</div>');});
 if(SUBW)(function(r){var ai=-1;out.forEach(function(x,i){if(/<h3>Airport |<h3>Private car/.test(x))ai=i;});out.splice(ai>=0?ai+1:out.length,0,r);})('<div class="rrow"><span class="ri" style="background:#e0f2fe" aria-hidden="true">'+(ICON[TICO.move]||'')+'</span><div class="rt"><h3>Tokyo subway passes</h3><div class="rp">'+y(SUBW.v)+'</div><div class="rs">'+esc(SUBW.w)+'</div></div></div>');
 var MS={fun:['#fef3c7','Theme parks, sights and tickets'],tour:['#e0f2fe','Day trips, a private car with a driver, food tours'],car:['#fce7f3','A car you drive yourself']};
 $('rlist').innerHTML=out.join('')+['fun','tour','car'].filter(function(t){return !has[t];}).map(function(t){var x=TABS.filter(function(z){return z[0]===t;})[0];return '<div class="rrow rmiss"><span class="ri" style="background:'+MS[t][0]+'" aria-hidden="true">'+(ICON[TICO[t]]||'')+'</span><div class="rt"><h3>'+esc(x[2])+'</h3><div class="rp"><small style="margin:0">Not in your trip yet</small></div><div class="rs">'+esc(MS[t][1])+'</div></div><button type="button" class="rch radd" data-tabgo="'+t+'">+ Add</button></div>';}).join('');
 var pp=g.ad+g.ch+g.inf,nn=nsum();
 $('rsum').innerHTML='<div><span>👨‍👩‍👧‍👦 Who and how long</span><span>'+pp+' people · '+nn+' nights</span></div>'+
  '<div><span>🧳 In your trip</span><span>'+out.length+' items</span></div><div class="gt"><span>Estimated total</span><span>'+(TOT&&TOT.hi>TOT.lo?'About '+abt((TOT.lo+TOT.hi)/2):esc($('barv').getAttribute('data-full')||$('barv').textContent))+'</span></div>'+(TOT&&TOT.hi>TOT.lo?'<p class="tnote">Likely between <b>'+esc($('barv').getAttribute('data-full')||'')+'</b>. Hotel and some other prices change with the season, so check the final price when you book.</p>':'')+(FLYOK?'':'<p class="tnote nofly">✈️ <b>Flights are not included yet.</b> <a href="#mtabs" data-tabgo="flight">Pick your city</a> to add them.</p>');}
function openReview(){TAB='review';FIL='';items();scrollTo(0,0);var sel=document.querySelector('#mtabs [aria-selected=true]');if(sel&&sel.scrollIntoView)sel.scrollIntoView({inline:'center',block:'nearest'});track('review','open');}
function closeReview(){$('rsheet').hidden=true;document.body.style.overflow='';}
function introShow(on){var o=$('introov');o.hidden=!on;document.documentElement.classList.toggle('ilock',on);if(on)setTimeout(function(){o.querySelector('.igot').focus();},50);}
$('introov').addEventListener('click',function(e){var b=e.target.closest('[data-intro]');if(!b&&e.target!==this)return;track('intro',b&&b.getAttribute('data-intro')==='ok'?'start':'close');introDone();introShow(false);});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!$('introov').hidden){track('intro','close');introDone();introShow(false);}});
document.addEventListener('click',function(e){var b=e.target.closest('[data-dr]');if(!b)return;var v=Math.max(0,Math.min(MAX.cr,S.cr+(+b.getAttribute('data-dr'))));setS('cr',v);calc();track('drive_days',String(v));});
$('help').addEventListener('click',function(){var n=this.classList.contains('hnew');this.classList.remove('hnew');track('intro',n?'first':'reopen');introDone();introShow(true);});
if(introOn())$('help').classList.add('hnew');
function tipMonths(){var d=new Date(),o='<option value="">Not sure yet</option>';for(var i=0;i<15;i++){var m=new Date(d.getFullYear(),d.getMonth()+i,1),v=m.getFullYear()+'-'+('0'+(m.getMonth()+1)).slice(-2);o+='<option value="'+v+'">'+m.toLocaleString('en-GB',{month:'long',year:'numeric'})+'</option>';}return o;}
// ---- the short path for ad visitors (11 Dec 2026, B177): who, how long, style, their total and "Email me my budget" on the first screen.
// Each tap sets the full planner below, so the total, the booking list and the email are the planner's own.
(function(){var box=$('quick');if(!box)return;var on=(ATTR&&ATTR.paid)||/[?&]quick=1/.test(location.search);
 if(!on||/[?&](ad|ch|nt|nk|no|nh|nf|nhr|hs|fs|st)=/.test(location.search)){box.hidden=true;document.documentElement.classList.remove('qkpre');return;}
 var LEN={5:['5 nights','Tokyo, Kyoto',{nt:3,nk:2}],7:['1 week','+ Osaka',{nt:3,nk:2,no:2}],10:['10 nights','Tokyo, Kyoto, Osaka',{nt:4,nk:3,no:3}],13:['2 weeks','+ Hiroshima',{nt:5,nk:4,no:2,nhr:2}]},
  WL={solo:'1 adult',couple:'2 adults',family:'2 + 2 kids',friends:'4 adults'},SL={budget:'Budget',mid:'Mid-range',comfort:'Comfort'},QK={who:'couple',len:'7',sty:'mid'};
 function chips(){[].forEach.call(box.querySelectorAll('[data-qk]'),function(c){var g=c.getAttribute('data-qk'),o=g==='who'?Object.keys(WL).map(function(k){return [k,WHO[k][4],WL[k]];}):g==='len'?Object.keys(LEN).map(function(k){return [k,LEN[k][0],LEN[k][1]];}):Object.keys(SL).map(function(k){return [k,SL[k],''];});
  c.innerHTML=o.map(function(x){return '<button type="button" data-v="'+x[0]+'" aria-pressed="'+(String(QK[g])===x[0])+'">'+esc(x[1])+(x[2]?'<small>'+esc(x[2])+'</small>':'')+'</button>';}).join('');});}
 function apply(g){if(g==='who')GROUPS().who.set(QK.who);
  if(g==='len'){CK.forEach(function(k){setS(k,0);});var n=LEN[QK.len][2];Object.keys(n).forEach(function(k){setS(k,n[k]);});arr.value='narita';fire(arr);dep.value=(S.nk||S.no)?'kansai':'narita';dep.dataset.set='1';fire(dep);}
  if(g==='sty'){var b=document.querySelector('#styles [data-sty="'+QK.sty+'"]');if(b)b.click();}
  try{sync();}catch(e){}calc();}
 window.qkR=function(){if(!TOT)return;$('qkt').textContent='About '+sy(TOT.lo,TOT.hi);
  $('qkw').textContent=WHO[QK.who][4]+' · '+LEN[QK.len][0]+' · '+SL[QK.sty];
  $('qks').textContent='Hotels, food, trains and more in Japan, from official prices.'+(FLYOK?' Flights included.':' Flights not included yet.');};
 window.qkInit=function(){box.hidden=false;apply('who');apply('len');apply('sty');chips();ev('budget_quick',{step:'view'});};
 /* while the card fills the upper screen, the step bar and the budget tray hide (14 Dec 2026, B293): on a 360 px phone they
    covered the email box, and the bright "Next" button pulled ad visitors into the 12-step planner instead of the email */
 if('IntersectionObserver' in window){new IntersectionObserver(function(es){document.body.classList.toggle('qkon',!box.hidden&&es[0].isIntersecting);},{rootMargin:'0px 0px -45% 0px'}).observe(box);}
 box.addEventListener('click',function(e){var b=e.target.closest('[data-qk] button');if(!b)return;var g=b.parentNode.getAttribute('data-qk');QK[g]=b.getAttribute('data-v');apply(g);chips();ev('budget_quick',{step:'pick'});totd('pick');track('quick',g);});
 /* the email is right in the card (13 Dec 2026, B268): it fills the planner's own email form and sends through it, so the email,
    budget_email and the trip-tips offer are the planner's own; the card shows the result. budget_total fires once per visit when the
    reader works out their own total (a pick, the email box or the full planner): the lighter conversion for Google Ads. */
 var TOTD=false;function totd(how){if(TOTD)return;TOTD=true;ev('budget_total',{via:how});}
 try{var qm=localStorage.getItem('packyEmail');if(qm)$('qkaddr').value=qm;}catch(e){}
 $('qkaddr').addEventListener('focus',function(){totd('email');});
 $('qkf').addEventListener('submit',function(e){e.preventDefault();ev('budget_quick',{step:'email'});totd('email');$('qkerr').hidden=true;$('emaddr').value=$('qkaddr').value.trim();var b=$('qkmail');b.disabled=true;b.textContent='Sending…';
  window.qkDone=function(ok,msg){b.disabled=false;b.textContent='Email me';if(!ok){$('qkerr').textContent=msg;$('qkerr').hidden=false;return;}
   $('qkf').hidden=true;var o=$('qkok');o.innerHTML='Sent to '+esc(SENT)+' ✓ Check your inbox (and spam, just in case). <a href="#keep" id="qkrem">Want reminders before your trip? &rarr;</a>';o.hidden=false;
   $('qkrem').addEventListener('click',function(ev2){ev2.preventDefault();track('quick','reminders');$('keep').scrollIntoView({behavior:'smooth',block:'center'});});};
  if(emf.requestSubmit)emf.requestSubmit();else emf.dispatchEvent(new Event('submit',{cancelable:true}));});
 $('qkall').addEventListener('click',function(){track('quick','all');totd('planner');document.querySelector('.planner').scrollIntoView({behavior:'smooth',block:'start'});});})();
(function(){var x=$('exmail');if(!x)return;x.addEventListener('click',function(){track('share','ex_email');closeReview();TAB='book';FIL='';items();setTimeout(function(){$('keep').scrollIntoView({behavior:'smooth',block:'center'});var f=$('emaddr');if(f&&!SENT)f.focus({preventScroll:true});},80);});})();
$('tshare').addEventListener('click',function(){track('share','tray_email');closeReview();if(TAB!=='book')$('rgo').click();setTimeout(function(){$('keep').scrollIntoView({behavior:'smooth',block:'center'});var f=$('emaddr');if(f&&!SENT)f.focus({preventScroll:true});},80);});
$('review').addEventListener('click',function(){if(TAB==='review')$('rgo').click();else openReview();});
function drUI(){var n=$('drn');if(!n)return;n.textContent=S.cr?S.cr+' day'+(S.cr>1?'s':''):'No car';var c=carCls(),rc=rCars(),t=carCost(S.cr);$('drsub').textContent=S.cr?c[1]+(rc>1?' × '+rc+' cars':'')+': '+(t[0]===t[1]?y(t[0]):y(t[0])+'–'+y(t[1]).replace(/^(Rp|[¥$₹₱])/,''))+' for '+S.cr+' day'+(S.cr>1?'s':''):'Add days, then pick a car below';[].forEach.call(document.querySelectorAll('[data-dr="-1"]'),function(b){b.disabled=!S.cr;});}
function trayBtn(){var shw=TAB==='review'||TAB==='book';$('tshare').hidden=!shw;$('bar').classList.toggle('shr',shw);var b=$('review'),h=TAB==='review'?'Book<span class="long"> Now</span> <span aria-hidden="true">👉</span>':TAB==='book'?'<span aria-hidden="true">👈</span> Review<span class="long"> Plan</span>':'Review<span class="long"> Plan</span> <span aria-hidden="true">👉</span>';if(b.innerHTML!==h)b.innerHTML=h;}$('rclose').addEventListener('click',closeReview);
$('rgo').addEventListener('click',function(){track('review','book');TAB='book';FIL='';items();scrollTo(0,0);var sel=document.querySelector('#mtabs [aria-selected=true]');if(sel&&sel.scrollIntoView)sel.scrollIntoView({inline:'center',block:'nearest'});});
(function(){var bp=$('bpanel');bp.insertBefore($('keep'),bp.firstChild);})();
(function(){var rp=$('rpanel');rp.appendChild($('rlist'));rp.appendChild($('rsum'));rp.appendChild($('rgo'));$('bpanel').appendChild($('rmore'));var m=$('rmore');[$('res'),document.querySelector('.plan'),$('srcs'),document.querySelector('main > .note')].forEach(function(x){if(x)m.appendChild(x);});})();
$('bpanel').addEventListener('click',function(e){var t=e.target.closest('[data-tabgo]');if(!t)return;e.preventDefault();TAB=t.getAttribute('data-tabgo');FIL='';items();track('jump',TAB);scrollTo(0,0);var sel=document.querySelector('#mtabs [aria-selected=true]');if(sel&&sel.scrollIntoView)sel.scrollIntoView({inline:'center',block:'nearest'});});
$('rpanel').addEventListener('click',function(e){var t=e.target.closest('[data-tabgo]');if(t){TAB=t.getAttribute('data-tabgo');FIL='';closeReview();items();document.querySelector('.planner').scrollIntoView({behavior:'smooth'});return;}
 var b=e.target.closest('[data-act]');if(!b)return;var k=b.getAttribute('data-k'),a=b.getAttribute('data-act');
 if(k&&k.indexOf('v:')===0)k='cr';
 if(['sanrio','zoo','jr'].indexOf(k)>=0){$(k).value='0';fire($(k));}else{var n=S[k];n=a==='rm'?0:a==='inc'?Math.min(MAX[k],n+1):Math.max(0,n-1);setS(k,n);calc();}
 rrows();track(a==='inc'?'add':'remove',k);});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!$('rsheet').hidden)closeReview();});

function kidsUI(){var on=S.ch+S.in+S.tn>0;$('kidsw').setAttribute('aria-pressed',on);$('kidsl').textContent='With kids: '+(on?'ON':'OFF');}
$('kidsw').addEventListener('click',function(){var on=S.ch+S.in+S.tn>0;if(on){setS('ch',0);setS('in',0);setS('tn',0);}else{setS('ch',2);}setS('rm',Math.max(1,Math.ceil((S.ad+S.tn+S.ch)/2)));track('kids',on?'off':'on');calc();});
var XC='';function curBtns(){$('cur').innerHTML=[['JPY','JPY ¥'],['INR','INR ₹'],['USD','USD $']].concat(XC?[[XC,XC==='PHP'?'PHP ₱':'IDR Rp']]:[]).map(function(c){return '<button type="button" role="radio" data-cur="'+c[0]+'" aria-label="'+c[0]+'" aria-checked="'+(CUR===c[0])+'"><span class="cc">'+c[0]+' </span>'+c[1].slice(4)+'</button>';}).join('');}
$('cur').addEventListener('click',function(e){var b=e.target.closest('[data-cur]');if(!b)return;CUR=b.getAttribute('data-cur');curBtns();track('currency',CUR);styleUI();});
$('reset').addEventListener('click',function(){track('reset');location.href=location.pathname;});
var tt=null;document.addEventListener('click',function(e){if(e.target.closest('.step,select')){clearTimeout(tt);tt=setTimeout(function(){track('change');},1500);}});
applySeason();seasonUI();if(CURS[Q0.cu])CUR=Q0.cu;else if(/_in(-|$)/.test(ATTR.src||''))CUR='INR';else if(/_ph(-|$)/.test(ATTR.src||''))CUR='PHP';else if(/_id(-|$)/.test(ATTR.src||''))CUR='IDR';else{try{var tz=Intl.DateTimeFormat().resolvedOptions().timeZone;if(tz==='Asia/Kolkata'||tz==='Asia/Calcutta')CUR='INR';else if(tz==='Asia/Manila')CUR='PHP';else if(/^Asia\/(Jakarta|Makassar|Jayapura|Pontianak)$/.test(tz))CUR='IDR';}catch(x){}}if(CUR==='PHP'||CUR==='IDR')XC=CUR;if(CUR==='INR')indiaFirst();curBtns();if(Q0.st&&(STY[Q0.st]||Q0.st==='x'))STYLE=Q0.st==='x'?'':Q0.st;styleBtns();styleUI();if(document.getElementById('from').value)fareUI();calc();track('open',Q0.src||'');if(window.qkInit)window.qkInit();document.documentElement.classList.add('qkready');
})();
</script>
</body>
</html>
"""
_api = open(os.path.join(os.getcwd(), "api", "flight-price.js"), encoding="utf-8").read()
_codes = [c for _, cs in FROM for c, _ in cs]
assert len(_codes) == len(set(_codes)), "duplicate city code"
assert set(re.findall(r"'([A-Z]{3})'", re.search(r"ORIGINS = new Set\(\[(.*?)\]\)", _api, re.S).group(1))) == set(_codes), "api/flight-price.js ORIGINS differ from FROM"
_em = open(os.path.join(os.getcwd(), "api", "email-chat.js"), encoding="utf-8").read()
_tpm = os.path.join(os.getcwd(), "tools", "tp_subid_links.json")
_TP = json.load(open(_tpm))["links"] if os.path.isfile(_tpm) else {}
for _slug in re.findall(r"'([a-z-]+)',\d+,[01]\]", re.search(r"var FT=\{(.*?)\};", PAGE, re.S).group(1)):   # the budget email carries the same tour pages
    assert "https://tours.arigatojapan.co.jp/tour/%s?rfsn=9424402.1c37c6" % _slug in _em, "email-chat.js lacks food tour: " + _slug
for _k in ("flights", "jrpass", "transfer", "shinkansen", "parks", "sanrio", "subway", "esim"):   # insurance: the email has its own campaign   # the budget email (api/email-chat.js) uses the same links
    _u = LINKS[_k][1]   # w121 gives the email's short links their own Sub ID (packy-email): accept that version too
    _alt = _TP.get(_u + "|packy-email", _u)
    assert ("'" + _u + "'") in _em or ("'" + _alt + "'") in _em, "email-chat.js link differs: " + _k
# the budget email's server rule (api/email-chat.js sendBudget) must accept every key the planner sends (3 Dec 2026: a key
# with a digit and over 81 keys made "Email me" fail with "Please work out your budget first.")
_rule = re.search(r"if \(!/\^(\[a-z\]\[a-z0-9\]\{0,(\d)\})=.*?\{0,(\d+)\}\$/\.test\(q\)\)", _em)
assert _rule, "email-chat.js: the budget query rule changed"
_keys = [x.split(":")[0] for x in re.search(r"var S=\{([^}]*)\}", PAGE).group(1).split(",")] + re.findall(r"(\w+):'[a-z]+'", re.search(r"SEL=\{([^}]*)\}", PAGE).group(1))
assert all(re.fullmatch(r"[a-z][a-z0-9]{0,%s}" % _rule.group(2), k) for k in _keys), "a planner key the budget email rejects"
assert len(_keys) <= int(_rule.group(3)) + 1, "more planner keys (%d) than the budget email accepts" % len(_keys)
# the budget email shows the reader's currency at the page's own round rates (11 Dec 2026, B183): BUDGET_CUR there must
# match DATA here, and the page must still put cu= in the budget's address
_bc = re.search(r"const BUDGET_CUR = \{ USD: \['US\$', ([\d.]+),.*?INR: \['\\u20b9', ([\d.]+),.*?PHP: \['\\u20b1', ([\d.]+),.*?IDR: \['Rp', 1 / ([\d.]+),", _em)
assert _bc, "email-chat.js: BUDGET_CUR changed"
assert [float(x) for x in _bc.groups()] == [float(DATA[k]) for k in ("usdJpy", "inrJpy", "phpJpy", "idrPerJpy")], "email-chat.js BUDGET_CUR rates differ from DATA: " + str(_bc.groups())
assert "q.push('cu='+CUR)" in PAGE, "the planner no longer puts cu= in the budget address (the email reads it)"
FROM_HTML = "".join('<optgroup label="' + g + '">' + "".join('<option value="' + c + '">' + n + "</option>" for c, n in cs) + "</optgroup>" for g, cs in FROM)
LINKS_OUT = {k: v for k, v in LINKS.items() if TOURS_ON or not k.startswith("tours")}

# ---- Example trips and "How we price this" under the calculator (B120, 7 Dec 2026): the totals come from the calculator
# itself (tools/budget_examples.mjs runs it in a browser and saves tools/budget_examples.json); the hash of DATA and the
# page template says when they are out of date. Then the section is left out and w86 fails, after writing the page, so
# the script can run against it: python3 tools/w86_japan_budget.py; node tools/budget_examples.mjs; python3 tools/w86_japan_budget.py
import hashlib
DATA_HASH = hashlib.sha256((json.dumps(DATA, sort_keys=True, ensure_ascii=False) + PAGE).encode("utf-8")).hexdigest()[:16]
_exf = os.path.join(os.getcwd(), "tools", "budget_examples.json")
EX = json.load(open(_exf, encoding="utf-8")) if os.path.isfile(_exf) else None
EX_STALE = not EX or EX.get("data_hash") != DATA_HASH
def _jp(n): return "{:,}".format(int(round(n / 1000.0)) * 1000)
def _inr(n):
    v = int(round(n / DATA["inrJpy"] / 1000.0)) * 1000; s3 = str(v)
    if len(s3) <= 3: return s3
    head, tail = s3[:-3], s3[-3:]; parts = []
    while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
    return ",".join(([head] if head else []) + parts + [tail])
def _usd(n): return "{:,}".format(int(round(n / DATA["usdJpy"] / 10.0)) * 10)
def _cell(v):
    return ('<a class="exv" href="/japan-budget?%s" data-ex="1">&yen;%s&ndash;%s</a>'
            '<small><span class="exc">&asymp; &#8377;%s&ndash;%s</span> &middot; <span class="exc">US$%s&ndash;%s</span></small>') % (
        v["q"].replace("&", "&amp;"), _jp(v["lo"]), _jp(v["hi"]), _inr(v["lo"]), _inr(v["hi"]), _usd(v["lo"]), _usd(v["hi"]))
FAQ = [
    ("Where do the prices come from?",
     "Trains, buses, city passes, sights and the departure tax come from the operators' and JNTO's own pages, and each line in your result names its source and the date we checked it. "
     "Hotels and food have no official price, so they are a rough guide (November 2026), shown as a range. Tours use the tour operator's own &ldquo;from&rdquo; prices, and flights use recent fares found in flight searches when you pick your city."),
    ("Is this a quote?",
     "No. It is an estimate from rounded prices. Prices change, so check the final price on the official page or the booking page before you buy."),
    ("Does the total include flights?",
     "Only if you add them: pick the city you fly from in the Flight tab, or type your own fare. The example trips on this page leave flights out."),
    ("Why is the total a range?",
     "Hotel prices change with the season and the week, and some tickets cost more on weekends. Set when you are going in Travelers to narrow it."),
    ("Which currencies can I see it in?",
     "Japanese yen, US dollars and Indian rupees, converted at a round rate stated on the page (about %s yen to the dollar and %s yen to the rupee); readers in the Philippines and Indonesia also see pesos (about %s yen to the peso) or rupiah (about %s rupiah to the yen). You pay in yen in Japan." % (DATA["usdJpy"], DATA["inrJpy"], DATA["phpJpy"], DATA["idrPerJpy"])),
    ("Can I keep my budget?",
     "Yes. The address of the page always holds your trip, so Copy link, WhatsApp or &ldquo;Email me&rdquo; opens the same budget later, ready to change."),
    ("What does &ldquo;not priced yet&rdquo; mean?",
     "We have not found an official price for that item yet. The line says how to find it, so the total never contains a made-up number."),
]
# Quotable answers first (B281, 13 Dec 2026): the cost of a week from the worked examples, then the two official prices
# readers ask about most, each in one sentence with its source and date, so search and AI tools can quote them whole.
if not EX_STALE:
    _t = {t["key"]: t for t in EX["trips"]}
    _s, _c, _f = _t["solo7"]["by"]["budget"], _t["two7"]["by"]["mid"], _t["fam7"]["by"]["mid"]
    FAQ.insert(0, ("How much does a week in Japan cost?",
        "For two people on a mid-range week (7 nights in Tokyo, Kyoto and Osaka) about %s&ndash;%s yen on the ground, before flights, worked out with this calculator on %s. "
        "One person on a budget: about %s&ndash;%s yen; two adults and two children (6 to 11), mid-range: about %s&ndash;%s yen. That covers hotels, three meals a day, the airport trains, city transport, "
        "the Shinkansen between the cities and the departure tax; flights, sights and shopping are extra." % (
            _jp(_c["lo"]), _jp(_c["hi"]), EX["computed"], _jp(_s["lo"]), _jp(_s["hi"]), _jp(_f["lo"]), _jp(_f["hi"]))))
_jr, _tx = DATA["jrpass"], DATA["tax"]
FAQ.insert(1, ("How much is the Japan Rail Pass?",
    "The 7-day ordinary Japan Rail Pass costs {:,} yen for adults and {:,} yen for children 6 to 11 when bought online (JAPAN RAIL PASS official site, checked {}). "
    "Turn it on in the calculator to see whether it beats single tickets for your route.".format(_jr["a"], _jr["c"], CHECKED)))
FAQ.insert(2, ("How much is Japan's departure tax?",
    "{:,} yen per person, the International Tourist Tax that visitors pay when they leave Japan (JNTO, checked {}). The calculator adds it for everyone in your group.".format(_tx["each"], CHECKED)))
_faq_html = "".join("<details><summary>%s</summary><p>%s</p></details>" % (q, a) for q, a in FAQ)
def _plain(t): return re.sub(r"&ldquo;|&rdquo;", '"', t).replace("&ndash;", "\u2013").replace("&amp;", "&")
FAQ_LD = '<script type="application/ld+json">\n%s\n</script>\n' % json.dumps({
    "@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": _plain(q), "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}} for q, a in FAQ]}, ensure_ascii=False)
if EX_STALE:
    EX_HTML = ""
else:
    t2 = [t for t in EX["trips"] if t["key"] == "two7"][0]["by"]["mid"]
    rows = "".join(
        '<tr><td><b>%s</b><small>%s &middot; %d nights (%d days) &middot; %d room%s</small></td>%s</tr>' % (
            t["who"], t["route"], t["nights"], t["nights"] + 1, t["rooms"], "s" if t["rooms"] > 1 else "",
            "".join('<td data-l="%s"><span>%s</span></td>' % (lab, _cell(t["by"][k])) for k, lab in (("budget", "Budget"), ("mid", "Mid-range"), ("comfort", "Comfort"))))
        for t in EX["trips"])
    EX_HTML = ('<section class="ex" id="examples"><h2>Example trips, worked out with this calculator</h2>'
        '<p class="exl">Worked out with this calculator on %s, a week in Japan for two (Tokyo, Kyoto and Osaka, 7 nights, mid-range) comes to about <b>&yen;%s&ndash;%s</b> on the ground '
        '(about &#8377;%s&ndash;%s, or US$%s&ndash;%s), before flights.</p>'
        '<p>Each total is for the whole group: hotels (room only), three meals a day, the airport trains in and out (arriving at Narita, flying home from Kansai), '
        'city transport passes, the Shinkansen between the cities and the departure tax. Flights, sights, shopping, eSIM and insurance are not in these. '
        'Tap a total to open that trip in the calculator and change it.</p>'
        '<div class="exw"><table class="ext"><thead><tr><th>Trip</th><th>Budget</th><th>Mid-range</th><th>Comfort</th></tr></thead><tbody>%s</tbody></table></div>'
        '<p class="exn">Budget: business hotels, convenience stores and casual chains. Mid-range: 3-star hotels, a caf&eacute; lunch and an izakaya dinner. '
        'Comfort: 4-star hotels and sit-down sushi, wagyu or kaiseki dinners. Worked out on %s with the prices in the calculator; rupees and dollars at the round rates above.</p>'
        '<div class="exmail"><p><b>Want this for your own trip?</b> Set your nights, cities and style above, then send the budget to yourself: your total, every booking link, and a link that reopens it.</p><button type="button" class="exbtn" id="exmail">Email me my budget</button></div><h3>How we price this</h3><div class="exq">%s</div></section>') % (
        EX["computed"], _jp(t2["lo"]), _jp(t2["hi"]), _inr(t2["lo"]), _inr(t2["hi"]), _usd(t2["lo"]), _usd(t2["hi"]), rows, EX["computed"], _faq_html)
PAGE = PAGE.replace("%%EXAMPLES%%", EX_HTML + "<!-- budget-data-hash:%s -->" % DATA_HASH).replace("%%FAQLD%%", FAQ_LD)
html = (PAGE.replace("%%TOURS%%", "true" if TOURS_ON else "false").replace("%%DATA%%", json.dumps(DATA, ensure_ascii=False))
        .replace("%%LINKS%%", json.dumps(LINKS_OUT, ensure_ascii=False)).replace("%%CHECKED%%", CHECKED).replace("%%FROM%%", FROM_HTML))
assert "%%" not in html
open(os.path.join(PUB, "japan-budget.html"), "w", encoding="utf-8").write(html)
# ---- privacy policy: "Email it to me" on the calculator uses the same email and consent (marker: budget-email-privacy, 28 Nov)
PRIV = os.path.join(PUB, "privacy-policy.html")
pv = open(PRIV, encoding="utf-8").read()
if "budget-email-privacy" not in pv:
    for a, b in [
        ("or ask for the Japanese words from the lucky cat on our Japan page, we use your email address",
         "ask for the Japanese words from the lucky cat on our Japan page, or ask our <span id=\"budget-email-privacy\"></span>Japan budget calculator to email you your budget, we use your email address"),
        ("never your questions themselves) to MailerLite",
         "never your questions themselves; from the budget calculator, tags based on the trip you entered, such as the cities and whether children travel) to MailerLite"),
        ("So you can send an updated chat with one tap, Packy remembers the email address you used in your own browser on that device (not on our servers)",
         "So you can send an updated chat with one tap, Packy (and the budget calculator) remembers the email address you used in your own browser on that device (not on our servers)")]:
        assert pv.count(a) == 1, "privacy policy changed: " + a[:50]
        pv = pv.replace(a, b, 1)
    pv = re.sub(r"<p>Last updated: [A-Za-z]+ \d+, 2026</p>", "<p>Last updated: November 28, 2026</p>", pv, count=1)
    open(PRIV, "w", encoding="utf-8").write(pv)
    print("w86: privacy policy: the budget email")
if EX_STALE:
    print("ABORT: the example trips (tools/budget_examples.json) are out of date or missing, so the page was written without them. Run: node tools/budget_examples.mjs; python3 tools/w86_japan_budget.py")
    sys.exit(1)
print("w86 done. public/japan-budget.html written.")
