#!/usr/bin/env python3
"""
w48: "Pocket guides" journey-line card inside the Japan articles.

One card per article, built from tools/pocket_guides.json (guides of one country, grouped by their "stop" in the
country's "stop_order", for Japan: Tokyo, Kyoto, Osaka). The guides that fit the article carry a "Start here" tag.
Under the route sits a short "what's inside" strip and the three-tap save line.

Links carry ?src=art_<tag>; a tap sends one anonymous GA4 event (pg_article_tap: to, article) when gtag is on the page.
No partner links in this card: it only sends people to the guides, and the offers live inside the guides.

Run from the repo root, after w47:   python3 tools/w48_japan_articles_block.py
Superseded by w49 (trip picker), which replaces this card in place; this script leaves w49 pages alone.
Idempotent (marker data-pga="japan-v2"). Writes nothing at all if any article is missing its insertion point.

Eleven pages. Every card sits near the top: after the visa section (packing guides), before the itinerary (7-day), right
after the "on one page" summary (city guides, and the six airport and station guides, where the page's own guide is left
out and the next stops lead).

To add a guide: add it to tools/pocket_guides.json with "country": "Japan" and a "stop" (a new stop goes into
"stop_order" too), then re-run. To change the colours: edit the BG / ACCENT block below and re-run on a clean checkout
(or replace the block between the <style id="pga-css"> tags by hand).
"""
import json
import os
import sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
BLOG = os.path.join(PUB, "blog")
IMG = os.path.join(PUB, "images")
REG = os.path.join(ROOT, "tools", "pocket_guides.json")
MARK = 'data-pga="japan-v2"'
COUNTRY = "Japan"

# ---- colours (one place to change) -------------------------------------------------------------------------
BG = "linear-gradient(160deg,#2f6fe0 0%,#6a4fd0 55%,#9a46b0 100%)"   # card top. Brand alternative: linear-gradient(160deg,#0f0f23 0%,#0f2f3f 55%,#0b5d57 100%)
LINE = "rgba(255,255,255,.7)"          # route line. Brand alternative: rgba(0,201,167,.75)
DOT = "#fff"                           # route dot and its halo colour
DOT_HALO = "rgba(255,255,255,.3)"
PILL_BG, PILL_FG = "#fff", "#0b5d57"   # "Start here" tag. Brand alternative: #00C9A7 on #0f0f23
RING = "#fff"                          # ring round the "Start here" icons. Brand alternative: #00C9A7
KICK = "background:rgba(255,255,255,.22);border:1px solid rgba(255,255,255,.35);color:#fff"
# -------------------------------------------------------------------------------------------------------------

TITLE = "Landing in Japan? Get the airport and station guides on your phone."
LIST = ("Find the ATMs, trains, buses, toilets, lockers, exits, emergency phone numbers, and easy Japanese words "
        "to talk or show to staff, all in one place. ")
SUB = LIST + "Add it to your Home Screen and it works even offline."
SUB_TRIP = LIST + "Install the guides for your airport and the stations on your route, and they work even offline."
SUB_NEXT = LIST + "Add the guides for your next stops to your Home Screen, and they work even offline."
TICKS = ["<b>Arrival and leaving steps.</b> What to do after landing, and how to get on trains and buses.",
         "<b>Phone numbers that matter.</b> Emergency, lost and found and more, tap to call.",
         "<b>Japanese for staff.</b> Show the phrase on your screen when you need help."]
FOOT = ("<b>Save it in three taps:</b> open a guide, then on Android tap Install, "
        "or on iPhone tap Share and then Add to Home Screen.")

# slug: (tag for ?src=, "Start here" guide keys, title, sub, anchor kind, anchor)
#   "before": insert before the anchor string (must occur exactly once)
#   "after_list": insert after the first </ul> that follows the anchor string (anchor must occur exactly once)
ARTICLES = {
    "japan-travel-packing-guide": ("japan-packing", ["narita", "haneda"], TITLE, SUB,
                                   "before", "<!-- narita-airport-guide link -->"),
    "japan-travel-packing-guide-from-india": ("japan-packing-in", ["narita", "haneda"], TITLE, SUB,
                                              "before", '<h2 id="weather">'),
    "japan-7-day-itinerary-budget": ("japan-7day", ["narita", "haneda"],
                                     "Landing in Tokyo, then on to Kyoto? Get the guides on your phone.", SUB_TRIP,
                                     "before", '<h2 id="itinerary">'),
    "kyoto-travel-guide": ("kyoto-city", ["kyoto", "kix"],
                           "Arriving in Kyoto? Get the airport and station guides on your phone.", SUB,
                           "before", '<h2 id="areas">'),
    "osaka-travel-guide": ("osaka-city", ["osaka", "kix"],
                           "Arriving in Osaka? Get the airport and station guides on your phone.", SUB,
                           "before", '<h2 id="areas">'),
    # airport and station guides: card right after the "on one page" box and its QR code; the page's own guide is left out; the next stops lead
    "narita-airport-guide": ("narita-airport", ["tokyo", "shinjuku"], "Heading into Tokyo? Get the next guides on your phone.", SUB_NEXT,
                             "before", '<h2 id="terminals">', ["narita"]),
    "haneda-airport-guide": ("haneda-airport", ["tokyo", "shinjuku"], "Heading into Tokyo? Get the next guides on your phone.", SUB_NEXT,
                             "before", '<h2 id="terminals">', ["haneda"]),
    "kansai-airport-guide": ("kansai-airport", ["osaka", "kyoto"], "Heading into the city? Get the next guides on your phone.", SUB_NEXT,
                             "before", '<h2 id="terminals">', ["kix"]),
    "tokyo-station-guide": ("tokyo-station", ["kyoto", "osaka"], "Heading on by bullet train? Get the next guides on your phone.", SUB_NEXT,
                            "before", '<h2 id="which-side">', ["tokyo"]),
    "kyoto-station-guide": ("kyoto-station", ["osaka", "kix"], "Heading on? Get the next guides on your phone.", SUB_NEXT,
                            "before", '<h2 id="which-side">', ["kyoto"]),
    "osaka-station-guide": ("osaka-station", ["kyoto", "kix"], "Heading on? Get the next guides on your phone.", SUB_NEXT,
                            "before", '<h2 id="which-station">', ["osaka"]),
    "shinjuku-station-guide": ("shinjuku-station", ["narita", "haneda"], "Flying out or heading on? Get the next guides on your phone.", SUB_NEXT,
                               "before", '<h2 id="which-side">', ["shinjuku"]),
    "ueno-station-guide": ("ueno-station", ["narita", "haneda"], "Flying out or heading on? Get the next guides on your phone.", SUB_NEXT,
                           "before", '<h2 id="narita">', ["ueno"]),
    "new-chitose-airport-guide": ("new-chitose-airport", ["sapporo"], "Heading into Sapporo? Get the next guide on your phone.", SUB_NEXT,
                                  "before", '<h2 id="terminals">', ["new-chitose"]),
    "sapporo-station-guide": ("sapporo-station", ["new-chitose"], "Flying out or heading on? Get the next guides on your phone.", SUB_NEXT,
                              "before", '<h2 id="construction">', ["sapporo"]),
    # 30 Nov 2026 (w94): the Miyajima guide; the card sits before "Getting back", where readers plan the next leg
    "hiroshima-to-miyajima": ("miyajima", ["osaka", "kyoto"], "Heading on from Hiroshima? Get the next guides on your phone.", SUB_NEXT,
                              "before", '<h2 id="back">', ["miyajima"]),
    # 30 Nov 2026 (w95): the Hiroshima Station guide; the card sits after the quick answer, before the station layout
    "hiroshima-station-guide": ("hiroshima-station", ["miyajima", "osaka"], "Heading on from Hiroshima? Get the next guides on your phone.", SUB_NEXT,
                                "before", '<h2 id="layout">', ["hiroshima"]),
    # 30 Nov 2026 (w96): Osaka to Hiroshima; the card sits after the quick answer, before the trains
    "osaka-to-hiroshima": ("osaka-hiroshima", ["hiroshima", "miyajima"], "Going to Hiroshima? Get the guides on your phone.", SUB_NEXT,
                           "before", '<h2 id="trains">'),
    # 30 Nov 2026 (w98): the Hakata Station guide; the card sits after the quick answer, before the station layout
    "hakata-station-guide": ("hakata-station", ["hiroshima", "miyajima"], "Heading east from Hakata? Get the next guides on your phone.", SUB_NEXT,
                             "before", '<h2 id="layout">', ["hakata"]),
    # 30 Nov 2026 (w99): Osaka to Fukuoka; the card sits after the quick answer, before the trains
    "osaka-to-fukuoka": ("osaka-fukuoka", ["hakata", "hiroshima"], "Going to Fukuoka? Get the guides on your phone.", SUB_NEXT,
                         "before", '<h2 id="trains">'),
    # 30 Nov 2026 (w100): Beppu Hells; the card sits after the hells, before the tickets (Hakata is where the Sonic starts)
    "beppu-hells": ("beppu-hells", ["hakata", "hiroshima"], "Coming from Fukuoka? Get the guides on your phone.", SUB_NEXT,
                    "before", '<h2 id="tickets">'),
    # 30 Nov 2026 (w101): Nagasaki day trip; the card sits after the train, before the passes
    "nagasaki-day-trip": ("nagasaki-day-trip", ["hakata", "hiroshima"], "Coming from Fukuoka? Get the guides on your phone.", SUB_NEXT,
                          "before", '<h2 id="passes">'),
    # 30 Nov 2026 (w102): Peace Memorial Park; the card sits after the museum, before inside the museum
    "hiroshima-peace-park": ("hiroshima-peace-park", ["hiroshima", "miyajima"], "Visiting Hiroshima? Get the guides on your phone.", SUB_NEXT,
                             "before", '<h2 id="memorials">'),
    # 30 Nov 2026 (w103): Fukuoka yatai; the card sits after the subway, before what to order
    "fukuoka-yatai": ("fukuoka-yatai", ["hakata", "hiroshima"], "In Fukuoka? Get the guides on your phone.", SUB_NEXT,
                      "before", '<h2 id="what-to-eat">'),
    # 1 Dec 2026 (w107): Golden Gai and Omoide Yokocho; the card sits after getting there, before when to go
    "golden-gai-omoide-yokocho": ("golden-gai", ["shinjuku", "tokyo"], "In Shinjuku? Get the guides on your phone.", SUB_NEXT,
                                  "before", '<h2 id="when">'),
    # 1 Dec 2026 (w109): the Kanazawa Station guide; the card sits after the quick answer, before the station layout
    "kanazawa-station-guide": ("kanazawa-station", ["kyoto", "osaka"], "Heading on from Kanazawa? Get the next guides on your phone.", SUB_NEXT,
                               "before", '<h2 id="layout">', ["kanazawa"]),
    # 1 Dec 2026 (w111): the Takayama Station guide; the card sits after the quick answer, before the station layout
    "takayama-station-guide": ("takayama-station", ["kanazawa", "kyoto"], "Heading on from Takayama? Get the next guides on your phone.", SUB_NEXT,
                               "before", '<h2 id="layout">', ["takayama"]),
    # 2 Dec 2026 (w123): the Nagoya Station guide; the card sits after the quick answer and the airport, before the station layout
    "nagoya-station-guide": ("nagoya-station", ["takayama", "kyoto"], "Heading on from Nagoya? Get the next guides on your phone.", SUB_NEXT,
                             "before", '<h2 id="layout">', ["nagoya"]),
    # 4 Dec 2026 (w138): the Shibuya Station guide; the card sits after the quick answer, before the exits
    "shibuya-station-guide": ("shibuya-station", ["narita", "haneda"], "Flying out of Tokyo? Get the airport guides on your phone.", SUB_NEXT,
                              "before", '<h2 id="exits">', ["shibuya"]),
    # 1 Dec 2026 (w110): Shirakawa-go; the card sits after the bus from Kanazawa, before the bus from Takayama
    "shirakawa-go": ("shirakawa-go", ["kanazawa", "kyoto"], "Going to Shirakawa-go? Get the guides on your phone.", SUB_NEXT,
                     "before", '<h2 id="from-takayama">'),
    # 1 Dec 2026 (w112): Hakuba; the card sits after getting there from Tokyo (the trip starts at Tokyo or Shinjuku Station)
    "hakuba": ("hakuba", ["tokyo", "shinjuku"], "Going to Hakuba? Get the guides on your phone.", SUB_NEXT,
               "before", '<h2 id="from-elsewhere">'),
    # 1 Dec 2026 (w113): Dazaifu day trip; the card sits after getting there, before arriving at Dazaifu Station
    "dazaifu": ("dazaifu", ["hakata", "hiroshima"], "Coming from Fukuoka? Get the guides on your phone.", SUB_NEXT,
                "before", '<h2 id="arriving">'),
    # 2 Dec 2026 (w114): Kumamoto day trip; the card sits after the Shinkansen section, before Kumamoto Station
    "kumamoto": ("kumamoto", ["hakata", "hiroshima"], "Coming from Fukuoka? Get the guides on your phone.", SUB_NEXT,
                 "before", '<h2 id="station">'),
    # 2 Dec 2026 (w122): Mt Fuji day trips; the card sits after the bus and the trains from Shinjuku, before Fuji-Q Highland
    "mt-fuji-day-trip": ("mt-fuji", ["shinjuku", "tokyo"], "Going to Mt Fuji? Get the guides on your phone.", SUB_NEXT,
                         "before", '<h2 id="fujiq">'),
    # 2 Dec 2026 (w130): Fukui Dinosaur Museum day trip; the card sits after getting there and the sample day, before winter
    "fukui-dinosaur-museum": ("fukui-dinosaur", ["kanazawa", "kyoto"], "Going to the Dinosaur Museum? Get the guides on your phone.", SUB_NEXT,
                              "before", '<h2 id="winter">'),
    # 3 Dec 2026 (w131): Tateyama Kurobe Alpine Route; the card sits after getting to both ends, before the luggage service
    "tateyama-kurobe-alpine-route": ("alpine-route", ["kanazawa", "takayama"], "Going to the Alpine Route? Get the guides on your phone.", SUB_NEXT,
                                     "before", '<h2 id="luggage">'),
    # 4 Dec 2026 (w139): Nara day trip; the card sits after getting there and getting around, before the deer rules
    "nara-day-trip": ("nara", ["kyoto", "osaka"], "Going to Nara? Get the guides on your phone.", SUB_NEXT,
                      "before", '<h2 id="deer">'),
    # 4 Dec 2026 (w140): Hakone day trip from Shinjuku or Tokyo Station; the card sits after the loop, before Owakudani
    "hakone-day-trip": ("hakone", ["shinjuku", "tokyo"], "Going to Hakone? Get the guides on your phone.", SUB_NEXT,
                        "before", '<h2 id="owakudani">'),
    # 5 Dec 2026 (w144): Snow Monkey Park, reached via Nagano on the Hokuriku Shinkansen from Tokyo or Kanazawa; the card sits
    # after the walk and the rules, before the example day
    "jigokudani-snow-monkey-park": ("monkey", ["tokyo", "kanazawa"], "Going to see the snow monkeys? Get the guides on your phone.", SUB_NEXT,
                                    "before", '<h2 id="example-day">'),
    # 5 Dec 2026 (w145): Ginzan Onsen, reached by the Yamagata Shinkansen from Tokyo or Ueno; the card sits after the trains
    # from Tokyo, before the example day
    "ginzan-onsen-winter": ("ginzan", ["tokyo", "ueno"], "Going to Ginzan Onsen? Get the guides on your phone.", SUB_NEXT,
                            "before", '<h2 id="example-day">'),
    # 5 Dec 2026 (w146): Kusatsu Onsen, the Kusatsu-Shima leaves from Ueno; the card sits after the trains, before the
    # example night
    "kusatsu-onsen": ("kusatsu", ["ueno", "tokyo"], "Going to Kusatsu Onsen? Get the guides on your phone.", SUB_NEXT,
                      "before", '<h2 id="example-day">'),
    # 5 Dec 2026 (w148): Kinosaki Onsen, the trains leave from Kyoto and Shin-Osaka/Osaka; the card sits after the trains,
    # before the example day
    "kinosaki-onsen": ("kinosaki", ["kyoto", "osaka"], "Going to Kinosaki Onsen? Get the guides on your phone.", SUB_NEXT,
                       "before", '<h2 id="example-day">'),
    # 5 Dec 2026 (w155): Himeji Castle, the trains leave from Shin-Osaka, Osaka and Kyoto; the card sits after Mt Shosha,
    # before the example day
    "himeji-castle-day-trip": ("himeji", ["osaka", "kyoto"], "Going to Himeji? Get the guides on your phone.", SUB_NEXT,
                               "before", '<h2 id="example-day">'),
    # 5 Dec 2026 (w154): the Sapporo Snow Festival, most visitors fly into New Chitose and take the train to Sapporo; the
    # card sits after the example day, before the weather
    "sapporo-snow-festival": ("snowfes", ["new-chitose", "sapporo"], "Going to the Snow Festival? Get the guides on your phone.", SUB_NEXT,
                              "before", '<h2 id="weather">'),
    # 5 Dec 2026 (w153): Kamikochi, the Azusa to Matsumoto leaves from Shinjuku and the buses to Hirayu from Takayama; the
    # card sits after the Takayama section, before the direct buses
    "kamikochi-spring": ("kamikochi", ["shinjuku", "takayama"], "Going to Kamikochi? Get the guides on your phone.", SUB_NEXT,
                         "before", '<h2 id="direct">'),
    # 5 Dec 2026 (w152): Nikko, the JR trains leave from Tokyo Station and Ueno, the Spacia Nikko from Shinjuku; the card
    # sits after the passes, before the buses
    "nikko-day-trip": ("nikko", ["tokyo", "ueno", "shinjuku"], "Going to Nikko? Get the guides on your phone.", SUB_NEXT,
                       "before", '<h2 id="buses">'),
    # 5 Dec 2026 (w151): Kamakura, the trains leave from Tokyo Station, Shinjuku and Shibuya; the card sits after the
    # train times, before Kamakura Station
    "kamakura-day-trip": ("kamakura", ["tokyo", "shinjuku", "shibuya"], "Going to Kamakura? Get the guides on your phone.", SUB_NEXT,
                          "before", '<h2 id="station">'),
    # 5 Dec 2026 (w150): Matsumoto Castle, the trains leave from Shinjuku and Nagoya; the card sits after the train times,
    # before the Town Sneaker bus
    "matsumoto-castle": ("matsumoto", ["shinjuku", "nagoya"], "Going to Matsumoto? Get the guides on your phone.", SUB_NEXT,
                         "before", '<h2 id="station">'),
    # 5 Dec 2026 (w149): Arima Onsen, the trains and buses leave from Osaka and Kyoto; the card sits after the bus times,
    # before the example day
    "arima-onsen": ("arima", ["osaka", "kyoto"], "Going to Arima Onsen? Get the guides on your phone.", SUB_NEXT,
                    "before", '<h2 id="example-day">'),
    # 5 Dec 2026 (w161): Okinawa, by air from Tokyo or Osaka; the card sits before the three days
    "okinawa-guide": ("okinawa", ["haneda", "kix"], "Flying to Okinawa? Get the airport guides on your phone.", SUB_NEXT,
                      "before", '<h2 id="three-days">'),
    # 5 Dec 2026 (w160): Hakodate, by the Hokuto from Sapporo or the Shinkansen from Tokyo; the card sits before the two days
    "hakodate-guide": ("hakodate", ["sapporo", "tokyo"], "Going to Hakodate? Get the guides on your phone.", SUB_NEXT,
                       "before", '<h2 id="two-days">'),
    # 5 Dec 2026 (w159): Otaru from Sapporo, or straight from New Chitose Airport; the card sits before the example day
    "otaru-day-trip": ("otaru", ["sapporo", "new-chitose"], "Going to Otaru? Get the guides on your phone.", SUB_NEXT,
                       "before", '<h2 id="example-day">'),
    # 5 Dec 2026 (w158): Asakusa and Senso-ji, by the Ginza Line from Ueno or via Kanda from Tokyo Station; the card sits
    # before the example day
    "asakusa-senso-ji": ("asakusa", ["ueno", "tokyo"], "Going to Asakusa? Get the guides on your phone.", SUB_NEXT,
                         "before", '<h2 id="example-day">'),
    # 5 Dec 2026 (w157): Fushimi Inari and Arashiyama, both from Kyoto Station, many from Osaka; the card sits before the
    # example day
    "fushimi-inari-arashiyama": ("inari", ["kyoto", "osaka"], "Going to Fushimi Inari and Arashiyama? Get the guides on your phone.", SUB_NEXT,
                                 "before", '<h2 id="example-day">'),
    # 5 Dec 2026 (w156): cherry blossoms 2027, most trips land at Narita or Haneda; the card sits after Osaka, before
    # Nara and Yoshino
    "japan-cherry-blossoms-2027": ("sakura", ["narita", "haneda"],
                                   "Landing in Tokyo for the cherry blossoms? Get the guides on your phone.", SUB_TRIP,
                                   "before", '<h2 id="nara">'),
    # 4 Dec 2026 (w141): Japan itinerary for 10 and 14 days; the card sits after the three routes, before the JR Pass sum
    "japan-itinerary-10-14-days": ("japan-itin14", ["narita", "haneda"],
                                   "Landing in Tokyo, then on to Kyoto and beyond? Get the guides on your phone.", SUB_TRIP,
                                   "before", '<h2 id="jr-pass">'),
}

CSS = """<style id="pga-css">
.pga{max-width:800px;margin:28px auto;border-radius:26px;overflow:hidden;background:#fff;border:1px solid #dfe8e5;box-shadow:0 12px 30px rgba(15,15,35,.14);font-family:"DM Sans",sans-serif;color:#1b1f33;line-height:1.45}
.pga *{box-sizing:border-box}
.pga-top{padding:26px 28px 22px;background:@BG@;color:#fff}
.pga .pga-kick{display:inline-block;font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;border-radius:20px;padding:4px 12px;margin:0 0 10px;line-height:1.4;@KICK@}
.pga .pga-title{text-wrap:balance;margin:0 0 6px;font-size:25px;line-height:1.2;font-weight:800;color:#fff}
.pga .pga-sub{margin:0 0 20px;font-size:15px;line-height:1.5;color:#fff;max-width:560px}
.pga-route{display:flex;align-items:flex-start;padding-top:6px}
.pga-stop{display:grid;grid-template-columns:16px auto 1fr;grid-template-rows:auto auto;align-items:center;min-width:0;flex-shrink:1}
.pga-dot{width:16px;height:16px;border-radius:50%;background:@DOT@;box-shadow:0 0 0 4px @HALO@}
.pga .pga-city{margin-left:10px;font-size:12px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#fff;line-height:16px}
.pga-ln{height:2px;background:@LINE@;margin:0 14px 0 12px}
.pga-icons{grid-column:1/-1;margin-top:22px;display:flex;flex-wrap:wrap;gap:6px;align-self:start}
.pga a.pga-t{display:flex;flex-direction:column;align-items:center;gap:6px;position:relative;padding-top:24px;width:86px;text-decoration:none!important;color:#fff!important}
.pga a.pga-t img{width:64px;height:64px;border-radius:23%;display:block;box-shadow:0 6px 14px rgba(0,0,0,.35);transition:transform .15s}
.pga a.pga-t.lead img{box-shadow:0 0 0 3px @RING@,0 6px 14px rgba(0,0,0,.35)}
.pga a.pga-t:hover img,.pga a.pga-t:focus-visible img{transform:scale(1.07)}
.pga a.pga-t b{font-size:13px;font-weight:700;line-height:1.1;text-align:center}
.pga a.pga-t em{position:absolute;top:0;left:50%;transform:translateX(-50%);font-style:normal;font-size:10px;font-weight:800;letter-spacing:.05em;text-transform:uppercase;background:@PILL_BG@;color:@PILL_FG@;border-radius:10px;padding:2px 8px;white-space:nowrap;line-height:1.4}
.pga-ticks{padding:16px 28px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px 18px}
.pga-tick{display:flex;gap:9px;align-items:flex-start;font-size:14px;line-height:1.35;color:#1b1f33}
.pga-tick::before{content:"\\2713";flex:none;width:22px;height:22px;border-radius:50%;background:#D9F7EF;color:#0b5d57;font-weight:800;font-size:12px;display:flex;align-items:center;justify-content:center}
.pga .pga-foot{margin:0;padding:12px 28px 14px;border-top:1px solid #edf1f0;font-size:13.5px;line-height:1.5;color:#4a5268}
.pga .pga-foot b{color:#0f0f23}
@media (max-width:700px){
.pga{margin:22px 0;border-radius:20px}
.pga-top{padding:20px 16px 18px}
.pga .pga-title{font-size:21px}
.pga .pga-sub{font-size:14.5px;margin-bottom:18px}
.pga-route{display:block;padding-top:0}
.pga-stop{display:grid;grid-template-columns:16px 1fr;grid-template-rows:auto auto;column-gap:12px;align-items:start;padding-bottom:20px}
.pga-stop:last-child{padding-bottom:0}
.pga-dot{grid-column:1;grid-row:1}
.pga .pga-city{grid-column:2;grid-row:1;margin-left:0}
.pga-ln{grid-column:1;grid-row:2;width:2px;height:auto;margin:4px 0 0;justify-self:center;align-self:stretch}
.pga-icons{grid-column:2;grid-row:2;margin-top:12px;gap:4px}
.pga a.pga-t{width:78px}
.pga-icons:not(.hl) a.pga-t{padding-top:0}
.pga a.pga-t img{width:56px;height:56px}
.pga-ticks{grid-template-columns:1fr;padding:16px}
.pga .pga-foot{padding:12px 16px 14px}
}
@media print{.pga{display:none!important}}
</style>
"""

JS = ("<script>(function(){var b=document.getElementById('pocket-guides-japan');if(!b)return;"
      "b.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-pga-to]');if(!a)return;"
      "try{if(window.gtag)gtag('event','pg_article_tap',{event_category:'engagement',to:a.getAttribute('data-pga-to'),"
      "article:b.getAttribute('data-pga-article'),page_path:location.pathname});}catch(x){}});})();</script>\n")


def die(msg):
    sys.exit("w48 aborted, nothing written: " + msg)


if not os.path.isfile(REG):
    die("run from the repo root (cannot find tools/pocket_guides.json)")
reg = json.load(open(REG, encoding="utf-8"))
guides = [g for g in reg["guides"] if g["country"] == COUNTRY]
by_key = {g["key"]: g for g in guides}
stop_order = (reg.get("stop_order") or {}).get(COUNTRY) or []
if not stop_order:
    die('registry has no "stop_order" for ' + COUNTRY)
for g in guides:
    if g.get("stop") not in stop_order:
        die("guide %s has no valid \"stop\" (got %r; stops are %s)" % (g["key"], g.get("stop"), stop_order))
    if not os.path.isfile(os.path.join(IMG, g["icon"])):
        die("missing icon public/images/" + g["icon"])
    if not os.path.isfile(os.path.join(PUB, g["key"] + "-pocket.html")):
        die("no pocket page for " + g["key"])


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def tile(g, tag, lead):
    pill = "<em>Start here</em>" if lead else ""
    return ('<a class="pga-t%s" href="/%s-pocket?src=art_%s" data-pga-to="%s">%s<img src="/images/%s" alt="" width="64" height="64" loading="lazy"><b>%s</b></a>'
            % (" lead" if lead else "", g["key"], tag, g["key"], pill, g["icon"], esc(g.get("label") or g["name"])))


def block(slug, tag, lead, title, sub, exclude=()):
    for k in lead:
        if k not in by_key:
            die("%s: Start-here guide %s is not in the registry" % (slug, k))
    stops = []
    pool = [g for g in guides if g["key"] not in exclude]
    shown = [s for s in stop_order if any(g["stop"] == s for g in pool)]
    for i, s in enumerate(shown):
        mine = [g for g in pool if g["stop"] == s]
        mine.sort(key=lambda g: (0, lead.index(g["key"])) if g["key"] in lead else (1, 0))
        last = i == len(shown) - 1
        stops.append('<div class="pga-stop" style="flex:%s 1 0"><span class="pga-dot"></span><span class="pga-city">%s</span>%s<div class="pga-icons%s">%s</div></div>'
                     % (len(mine) + 0.7, esc(s), "" if last else '<span class="pga-ln"></span>',
                        " hl" if any(g["key"] in lead for g in mine) else "",
                        "".join(tile(g, tag, g["key"] in lead) for g in mine)))
    ticks = "".join('<div class="pga-tick"><span>%s</span></div>' % t for t in TICKS)
    return ('<aside class="pga" id="pocket-guides-japan" %s data-pga-article="%s" role="complementary" aria-label="Offline pocket guides for Japan">'
            '<div class="pga-top"><span class="pga-kick">Pocket guides that work offline</span>'
            '<p class="pga-title">%s</p><p class="pga-sub">%s</p><div class="pga-route">%s</div></div>'
            '<div class="pga-ticks">%s</div><p class="pga-foot">%s</p></aside>\n' % (MARK, tag, title, sub, "".join(stops), ticks, FOOT))


css = (CSS.replace("@BG@", BG).replace("@KICK@", KICK).replace("@DOT@", DOT).replace("@HALO@", DOT_HALO)
       .replace("@LINE@", LINE).replace("@RING@", RING).replace("@PILL_BG@", PILL_BG).replace("@PILL_FG@", PILL_FG))

plans = []
for slug, spec in ARTICLES.items():
    tag, lead, title, sub, kind, anchor = spec[:6]
    exclude = spec[6] if len(spec) > 6 else []
    path = os.path.join(BLOG, slug + ".html")
    if not os.path.isfile(path):
        die("missing article " + os.path.relpath(path, ROOT))
    s = open(path, encoding="utf-8").read()
    if MARK in s or 'data-pga="japan-v3"' in s or 'data-pga="japan-v4"' in s:
        # wording kept in step on blocks built earlier (26 Nov): no "free", and no "install" next to "no app"
        fixed = s
        for a_, b_ in (('<span class="pga-kick">Free offline pocket guides</span>', '<span class="pga-kick">Pocket guides that work offline</span>'),
                       ('Install and it works even offline.', 'Add it to your Home Screen and it works even offline.')):
            fixed = fixed.replace(a_, b_)
        plans.append((path, fixed if fixed != s else None, slug))
        continue
    if s.count(anchor) != 1:
        die("%s: insertion point %r found %d times (need exactly 1)" % (slug, anchor, s.count(anchor)))
    i = s.index(anchor)
    if kind == "after_list":
        j = s.find("</ul>", i)
        if j < 0:
            die("%s: no </ul> after %r" % (slug, anchor))
        i = j + len("</ul>")
        i = i + 1 if s[i:i + 1] == "\n" else i
    new = s[:i] + ("" if "pga-css" in s else css) + block(slug, tag, lead, title, sub, exclude) + JS + s[i:]
    plans.append((path, new, slug))

for path, new, slug in plans:
    if new is None:
        print("unchanged (already done):", slug)
        continue
    open(path, "w", encoding="utf-8").write(new)
    print("updated:", slug)
