#!/usr/bin/env python3
"""
w73: the Japan hub page /japan, and a "Welcome to Japan" banner on /blog when the Japan chip is picked (24 Nov 2026).

Why: Japan is the lead topic (D48), but its guides were spread over /blog (country guides, itinerary) and
/travel-essentials (airport and station guides), and nothing showed them together with the Pocket Guides.
The owner's mock-up: pick Japan on /blog and see every Japan guide and Pocket Guide in one place.

What it does (idempotent; every run rebuilds public/japan.html from the current pages):
  1. Builds public/japan.html from public/travel-essentials.html (head, styles, nav, footer, filter script, and its
     Pocket Guide block with ?src=hub_japan), with three filterable sections of cards: Plan your trip (cards copied
     from /blog), Arriving and Stations (cards copied from /travel-essentials, so titles, photos and read times stay in
     step with w59 and w69). Below them, link lists for Hokkaido this winter and for the seasons.
     An empty slot (<!-- ask-japan-slot -->) is kept for the planned "Ask about Japan" assistant.
  2. Adds /japan to public/sitemap.xml (lastmod moves forward only when the page changed).
  3. Adds a banner to public/blog.html that shows while the Japan chip is selected (marker: id="jpHubBanner").

Run after w69 and before w72:  python3 tools/w73_japan_hub.py
Aborts without writing if an expected anchor or card is missing.
"""
import datetime, hashlib, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from budget_banner import html as _bud_html, CSS as _BUD_CSS

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
TE = os.path.join(PUB, "travel-essentials.html")
BLOG = os.path.join(PUB, "blog.html")
OUT = os.path.join(PUB, "japan.html")
SITEMAP = os.path.join(PUB, "sitemap.xml")
URL = "https://www.packsmartapp.com/japan"
TODAY = datetime.date.today().isoformat()

TITLE = "Japan Travel Guides: Airports, Stations, Pocket Guides &amp; Itineraries | PackSmart"
DESC = ("Every PackSmart guide for Japan in one place: trip planning, the Narita, Haneda, Kansai and New Chitose airports, "
        "Tokyo, Kyoto, Osaka, Nagoya, Kanazawa, Takayama, Sapporo, Hiroshima and Hakata stations, and Pocket Guides that work offline.")

PLAN = ["japan-travel-packing-guide", "japan-7-day-itinerary-budget", "kyoto-travel-guide", "osaka-travel-guide"]
ARRIVE = ["narita-airport-guide", "haneda-airport-guide", "kansai-airport-guide", "new-chitose-airport-guide"]
# articles shown as a ticket card right after their station's card (owner, 1 Dec 2026: Golden Gai on the hub)
STATION_EXTRAS = {# Asakusa and Senso-ji (w158, 5 Dec 2026): the Ginza Line from Ueno, so right after the Ueno Station card
                  "ueno-station-guide": [("asakusa", "浅草寺", "From Ueno, on the Ginza Line", "asakusa-senso-ji",
                                          "Asakusa and Senso-ji", "What time does Senso-ji open and close?")],
                  # Sapporo Snow Festival (w154, 5 Dec 2026): in Sapporo itself, after the Sapporo Station card
                  "sapporo-station-guide": [("snowfes", "雪まつり", "In Sapporo, 4 to 11 February 2027", "sapporo-snow-festival",
                                             "Sapporo Snow Festival 2027", "When is the Sapporo Snow Festival 2027?"),
                                            # Otaru day trip (w159, 5 Dec 2026): the Rapid Airport from Sapporo, after the Snow Festival
                                            ("otaru", "小樽", "From Sapporo, about 35 min by train", "otaru-day-trip",
                                             "Otaru day trip", "What time is the last train from Otaru back to Sapporo?"),
                                            # Hakodate (w160, 5 Dec 2026): the Hokuto from Sapporo, after Otaru
                                            ("hakodate", "函館", "From Sapporo, about 3 h 30 min by train", "hakodate-guide",
                                             "Hakodate travel guide", "Can I go up Mt Hakodate in winter?")],
                  # Kamakura (w151, 5 Dec 2026): the Yokosuka Line from Tokyo Station, so right after the Tokyo Station card
                  "tokyo-station-guide": [("kamakura", "鎌倉", "From Tokyo, about 1 h by JR", "kamakura-day-trip",
                                           "Kamakura day trip", "How do I get from Tokyo to Kamakura?"),
                                          # Nikko (w152, 5 Dec 2026): the Shinkansen from Tokyo, after Kamakura
                                          ("nikko", "日光", "From Tokyo, about 2 h", "nikko-day-trip",
                                           "Nikko day trip", "How do I get from Tokyo to Nikko?")],
                  "shinjuku-station-guide": [("goldengai", "ゴールデン街", "In Shinjuku, 2 to 5 min on foot", "golden-gai-omoide-yokocho",
                                              "Golden Gai and Omoide Yokocho", "Is there a cover charge in Golden Gai?"),
                                             # Mt Fuji day trips (w122, 2 Dec 2026): the bus and trains leave from Shinjuku, so after Golden Gai
                                             ("fuji", "富士山", "From Shinjuku, about 1 h 45 by bus", "mt-fuji-day-trip",
                                              "Mt Fuji day trips", "How do I get from Shinjuku to Kawaguchiko by bus?"),
                                             # Hakone day trip (w140, 4 Dec 2026): the Romancecar leaves from Shinjuku, so after Mt Fuji
                                             ("hakone", "箱根", "From Shinjuku, about 80 min by Romancecar", "hakone-day-trip",
                                              "Hakone day trip", "How do I get from Tokyo to Hakone?"),
                                             # Matsumoto Castle (w150, 5 Dec 2026): the Azusa leaves from Shinjuku, so after Hakone
                                             ("matsumoto", "松本城", "From Shinjuku, about 2 h 30 by train", "matsumoto-castle",
                                              "Matsumoto Castle", "How do I get from Tokyo to Matsumoto?"),
                                              # Kamikochi (w153, 5 Dec 2026): on from Matsumoto by train and bus, after Matsumoto
                                              ("kamikochi", "上高地", "From Matsumoto, about 2 h by train and bus", "kamikochi-spring",
                                               "Kamikochi in spring", "How do I get to Kamikochi?")],
                  # Nara day trip (w139, 4 Dec 2026): by Kintetsu or JR from Kyoto Station, so right after the Kyoto card
                  "kyoto-station-guide": [("nara", "奈良", "From Kyoto, about 35 to 50 min by train", "nara-day-trip",
                                           "Nara day trip", "How do I get from Kyoto to Nara?"),
                                          # Fushimi Inari and Arashiyama (w157, 5 Dec 2026): JR from Kyoto Station, after Nara
                                          ("inari", "伏見稲荷・嵐山", "From Kyoto, 5 and 11 min by JR", "fushimi-inari-arashiyama",
                                           "Fushimi Inari and Arashiyama", "How long does the Fushimi Inari hike take?"),
                                          # Kinosaki Onsen (w148, 5 Dec 2026): direct from Kyoto Station, after Nara
                                          ("kinosaki", "城崎温泉", "From Kyoto, about 2 h 20 direct", "kinosaki-onsen",
                                           "Kinosaki Onsen", "Can I go to Kinosaki Onsen with a tattoo?")],
                  # Arima Onsen (w149, 5 Dec 2026): about an hour from Osaka by train or bus, so right after the Osaka card
                  "osaka-station-guide": [("arima", "有馬温泉", "From Osaka, about 1 h by train or bus", "arima-onsen",
                                           "Arima Onsen", "Can I go to Arima Onsen with a tattoo?"),
                                          # Himeji Castle (w155, 5 Dec 2026): by Special Rapid or Shinkansen from Osaka, after Arima
                                          ("himeji", "姫路城", "From Osaka, about 1 h by train", "himeji-castle-day-trip",
                                           "Himeji Castle day trip", "Do I need to book Himeji Castle tickets?")],
                  # Shirakawa-go (w110, 1 Dec 2026): reached by bus from Kanazawa Station, so right after the Kanazawa card
                  "kanazawa-station-guide": [("shirakawago", "白川郷", "From Kanazawa, about 1 h 15 by bus", "shirakawa-go",
                                              "Shirakawa-go", "Do I need to book the bus to Shirakawa-go?"),
                                             # Fukui Dinosaur Museum (w130, 2 Dec 2026): a day trip by Shinkansen from Kanazawa, after Shirakawa-go
                                             ("dinosaur", "恐竜博物館", "From Kanazawa, about 2 h by train and bus", "fukui-dinosaur-museum",
                                              "Fukui Dinosaur Museum", "Do I need to book tickets for the Fukui Dinosaur Museum?")],
                  # Tateyama Kurobe Alpine Route (w131, 3 Dec 2026): from Toyama, which the Hida line links to Takayama, across to
                  # the Nagano side; after the Takayama card and before Hakuba, which is up the Oito Line from the Nagano end
                  # Hakuba (w112, 1 Dec 2026): a ski valley in Central Japan, reached from Tokyo via Nagano; after the Takayama card
                  "takayama-station-guide": [("alpine", "立山黒部", "From Toyama, 6 to 8 h across to Nagano", "tateyama-kurobe-alpine-route",
                                              "Tateyama Kurobe Alpine Route", "When can I see the snow walls on the Alpine Route?"),
                                             ("hakuba", "白馬", "From Tokyo, from 2 h 50 via Nagano", "hakuba",
                                              "Hakuba", "How do I get from Tokyo to Hakuba?"),
                                             # Snow Monkey Park (w144, 5 Dec 2026): from Nagano, like Hakuba, so right after it
                                             ("monkey", "地獄谷", "From Nagano, about 50 min by bus", "jigokudani-snow-monkey-park",
                                              "Snow Monkey Park", "How do I get to the Snow Monkey Park?"),
                                             # Ginzan Onsen (w145, 5 Dec 2026): another snowy day out from Tokyo, after the Snow Monkey Park
                                             ("ginzan", "銀山温泉", "From Tokyo, about 3 h to Oishida", "ginzan-onsen-winter",
                                              "Ginzan Onsen", "How do I get to Ginzan Onsen in winter?"),
                                             # Kusatsu Onsen (w146, 5 Dec 2026): the next snowy onsen town from Tokyo, after Ginzan
                                             ("kusatsu", "草津温泉", "From Ueno, about 2 h 20 min and a bus", "kusatsu-onsen",
                                              "Kusatsu Onsen", "How do I get from Tokyo to Kusatsu Onsen?")]}
STATIONS = ["tokyo-station-guide", "shinjuku-station-guide", "shibuya-station-guide", "ueno-station-guide", "kyoto-station-guide",
            "osaka-station-guide", "kanazawa-station-guide", "takayama-station-guide", "nagoya-station-guide", "sapporo-station-guide", "hiroshima-station-guide", "hakata-station-guide"]   # Kanazawa (w109, 1 Dec 2026): Central Japan, so with the stations, not Beyond


def die(msg):
    sys.exit("w73 aborted, nothing written: " + msg)


def sub1(s, pattern, repl, what, flags=0):
    s2, n = re.subn(pattern, lambda m: repl, s, count=1, flags=flags)
    if n != 1:
        die("anchor not found: " + what)
    return s2


def card(src, slug, where):
    m = re.search(r'\n([ \t]*)<a href="/blog/%s" class="blog-card"[^>]*>.*?</a>' % re.escape(slug), src, re.S)
    if not m:
        die("card for %s not found on %s" % (slug, where))
    c = m.group(0).lstrip("\n")
    c = re.sub(r'(<a href="/blog/%s" class="blog-card")[^>]*>' % re.escape(slug), r"\1>", c, count=1)
    return "        " + c.strip()


te = open(TE, encoding="utf-8").read()
blog = open(BLOG, encoding="utf-8").read()

# ---- head: retitle the Travel Essentials head
head = te[:te.index("</head>")]
head = sub1(head, r"<title>.*?</title>", "<title>%s</title>" % TITLE, "title")
head = sub1(head, r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % DESC, "description")
head = sub1(head, r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % URL, "canonical")
for prop in ("og:title", "twitter:title"):
    attr = "property" if prop.startswith("og") else "name"
    head = sub1(head, r'<meta %s="%s" content="[^"]*">' % (attr, prop), '<meta %s="%s" content="%s">' % (attr, prop, TITLE), prop)
for prop in ("og:description", "twitter:description"):
    attr = "property" if prop.startswith("og") else "name"
    head = sub1(head, r'<meta %s="%s" content="[^"]*">' % (attr, prop), '<meta %s="%s" content="%s">' % (attr, prop, DESC), prop)
head = sub1(head, r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % URL, "og:url")
LD = ('{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Japan travel guides", "url": "%s", '
      '"description": "%s", "publisher": {"@type": "Organization", "name": "PackSmart"}}' % (URL, DESC.replace('"', "'")))
head = re.sub(
    r'<script type="application/ld\+json">\s*\{"@context": "https://schema.org", "@type": "CollectionPage".*?</script>',
    lambda m: '<script type="application/ld+json">\n' + LD + '\n</script>', head, count=1, flags=re.S)
if LD not in head:
    die("JSON-LD not replaced")
HUB_CSS = """<style id="jp-hub-css">
.jp-links{background:#fff;border-radius:20px;padding:1.4rem 1.5rem;margin:0 0 1.6rem;box-shadow:0 2px 10px rgba(15,15,35,.05)}
.jp-links h2{font-size:1.35rem;margin:0 0 .3rem}
.jp-links p{margin:0 0 .8rem;color:#5a6378}
.jp-links ul{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.jp-links li a{display:flex;align-items:center;gap:10px;min-height:44px;padding:8px 12px;border:1.5px solid #E3E8EC;border-radius:12px;color:#0f0f23;text-decoration:none;font-weight:600}
.jp-links li a:hover{border-color:#00C9A7}
.jp-links li small{display:block;font-weight:500;color:#5a6378}
.jp-two{display:grid;grid-template-columns:1fr 1fr;gap:1.2rem}
@media (max-width:760px){.jp-two{grid-template-columns:1fr}.jp-links{padding:1.1rem 1rem}}
/* the maneki-neko (lucky cat) beckons at the Ask Packy box; its paw waves gently (still with reduced motion) */
.jp-cat{position:absolute;right:-26px;top:-86px;width:96px;cursor:pointer;filter:drop-shadow(0 6px 10px rgba(15,15,35,.12))}
.jp-cat svg{position:relative;z-index:2;width:100%;height:auto;display:block}
.jp-cat .paw{transform-box:view-box;transform-origin:146px 112px;animation:jpBeckon 2.4s ease-in-out infinite}
.jp-cat-say{position:absolute;right:58%;top:4%;z-index:1;white-space:nowrap;background:linear-gradient(135deg,#00C9A7,#2D9CDB);color:#fff;font-size:.82rem;font-weight:800;padding:8px 40px 8px 13px;border-radius:18px 6px 18px 18px;box-shadow:0 8px 20px rgba(45,156,219,.3);opacity:0;transform:translateX(6px) scale(.9);transform-origin:top right;transition:opacity .18s,transform .18s;pointer-events:none}
.jp-cat-say span{color:#FFE66D;margin-right:4px}.jp-cat-say small{display:block;font-size:.68rem;font-weight:700;color:#fff;opacity:.92;margin-top:2px}
/* after a couple of Konnichiwas the cat offers a few Japanese words (same wording as the Pocket Guides' phrase list) */
.jp-cat-offer{position:absolute;right:52px;top:auto;bottom:calc(100% + 8px);z-index:2;width:236px;background:linear-gradient(135deg,#00C9A7,#2D9CDB);color:#fff;border-radius:18px 6px 18px 18px;padding:10px 40px 11px 13px;box-shadow:0 8px 20px rgba(45,156,219,.3);font-size:.84rem;font-weight:800;line-height:1.35;animation:jpOfferIn .25s ease-out}
.jp-cat-offer[hidden]{display:none}
.jp-cat.offering .jp-cat-say{opacity:0!important;transform:translateX(6px) scale(.9)!important}
.jp-cat-offer b{color:#FFE66D}
.jp-cat-offer div{display:flex;gap:6px;margin-top:8px}
.jp-cat-offer button{font:inherit;font-size:.78rem;font-weight:800;border:0;border-radius:999px;padding:6px 12px;cursor:pointer}
.jp-cat-offer .y{background:#fff;color:#0a8f78}.jp-cat-offer .n{background:rgba(255,255,255,.2);color:#fff}
@keyframes jpOfferIn{from{opacity:0;transform:translateX(8px) scale(.94)}to{opacity:1;transform:none}}
@media (max-width:600px){.jp-cat-offer{right:34px;top:auto;bottom:calc(100% + 6px);width:212px;font-size:.8rem}}
.jp-words{position:fixed;inset:0;z-index:300;display:flex;align-items:center;justify-content:center;padding:16px;background:rgba(15,15,35,.45)}
.jp-words[hidden]{display:none}
.jp-words-in{position:relative;width:100%;max-width:440px;max-height:calc(100vh - 32px);overflow:auto;background:#fff;border-radius:22px;padding:18px 18px 16px;box-shadow:0 20px 50px rgba(15,15,35,.3);animation:jpOfferIn .25s ease-out}
.jp-words h3{margin:0 34px 2px 0;font-size:1.15rem;color:#0f0f23}.jp-words h3 span{color:#E94560}
.jp-words-sub{margin:0 0 12px;font-size:.82rem;color:#5a6378}
.jp-words-x{position:absolute;right:12px;top:12px;width:32px;height:32px;border:0;border-radius:50%;background:#F1F4F6;color:#0f0f23;font-size:1rem;cursor:pointer}
.jp-words ul{list-style:none;margin:0;padding:0;display:grid;gap:7px}
.jp-words li{display:grid;grid-template-columns:28px minmax(0,1fr) 38px;align-items:center;gap:8px;background:#F2FBF8;border-radius:14px;padding:7px 8px 7px 10px}
.jp-words li i{font-style:normal;font-size:1.2rem;text-align:center}
.jp-words li b{display:block;font-size:.95rem;color:#0f0f23}.jp-words li b span{display:block;font-weight:700;color:#0a8f78;font-size:.84rem;margin-top:1px}
.jp-words li small{display:block;font-size:.76rem;color:#5a6378}
.jp-words li button{width:36px;height:36px;border:0;border-radius:50%;background:#00C9A7;color:#fff;font-size:.95rem;cursor:pointer}
.jp-words li button:hover{background:#00A88C}
.jp-lesson li i{font-size:.85rem;font-weight:700;color:#0a8f78}
.jp-lesson li.hot{background:#FFF1F4;box-shadow:0 0 0 2px #E94560 inset}.jp-lesson li.hot button{background:#E94560;animation:jpPing 1.6s ease-in-out 3}
@keyframes jpPing{50%{box-shadow:0 0 0 7px rgba(233,69,96,.18)}}
@media (prefers-reduced-motion:reduce){.jp-lesson li.hot button{animation:none}}
.jp-wa{display:block;margin:10px 0 0;text-align:center;font-weight:800;font-size:.9rem;color:#fff;background:#25D366;border-radius:999px;padding:10px 14px;text-decoration:none}
""" + _BUD_CSS + """.jp-bud{--bud-hole:var(--bg,#FDF0F2)}
.jp-plan-cta{display:grid;grid-template-columns:auto minmax(0,1fr) auto;column-gap:12px;align-items:center;margin:18px 0 0;padding:14px 18px;border-radius:16px;background:linear-gradient(135deg,#E94560,#ff6b85);color:#fff;text-decoration:none;box-shadow:0 8px 20px rgba(233,69,96,.25)}
.jp-budget-cta{background:linear-gradient(135deg,#0f0f23,#1d2b5a);box-shadow:0 6px 18px rgba(15,15,35,.2)}.jp-plan-2{margin-top:10px}.jp-plan-cta b em{font-style:normal;opacity:.8;font-weight:700}
.jp-plan-cta>span{font-size:1.5rem;grid-row:span 2}.jp-plan-cta b{font-size:1.02rem}.jp-plan-cta small{grid-column:2;font-size:.82rem;opacity:.92}.jp-plan-cta i{font-style:normal;font-size:1.3rem;grid-row:1/3;grid-column:3}
.jp-esim-line{margin:14px 0 2.4rem;text-align:center;font-size:.9rem;color:#5a6378}.jp-esim-line a{color:#0a8f78;font-weight:700}
.jp-more{margin:22px 0 0;background:#fff;border:1px solid #E1F2EE;border-radius:20px;padding:16px;box-shadow:0 6px 18px rgba(15,15,35,.05)}
.jp-more-h{margin:2px 0 12px;text-align:center;font-size:.78rem;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#0a8f78}
.jp-mc-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.jp-mc{min-width:0;display:flex;flex-direction:column;background:#fbfdfc;border:1px solid #E1F2EE;border-radius:16px;overflow:hidden}
.jp-mc-pic{position:relative;display:block;height:118px;flex:none;background:linear-gradient(180deg,#0f0f23 0%,#1a1a3e 60%,#33285a 100%);overflow:hidden}
.jp-mc-pic .ps-scene{position:absolute;inset:0}.jp-mc-pic svg{position:absolute;inset:0;width:100%;height:100%;display:block}
.jp-mc-jp{position:absolute;left:12px;bottom:8px;color:#fff;font-size:1.5rem;font-weight:700;line-height:1;letter-spacing:.04em;text-shadow:0 2px 10px rgba(15,15,35,.85)}
.jp-mc-b{padding:12px 14px 14px;min-width:0}.jp-mc-b h3{margin:0 0 6px;font-size:1.06rem;line-height:1.25;color:#0f0f23}
.jp-mc-b ul{list-style:none;margin:0;padding:0}.jp-mc-b li{border-top:1px solid #EAF3F0}.jp-mc-b li:first-child{border-top:0}
.jp-mc-b li a{display:block;padding:7px 0;font-size:.88rem;line-height:1.35;color:#1f2a3d;font-weight:600;text-decoration:none}
.jp-mc-b li a i{font-style:normal;color:#0a8f78}.jp-mc-b li a:hover{color:#0a8f78}.jp-mc-b li a small{display:block;font-weight:400;color:#6b7488;font-size:.8rem}
.jp-mc-n{margin:6px 0 0;font-size:.76rem;color:#6b7488;line-height:1.4}
@media (max-width:1099px){.jp-mc-g{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:600px){.jp-more{padding:12px;border-radius:16px}.jp-mc-g{grid-template-columns:1fr;gap:10px}.jp-mc{flex-direction:row}.jp-mc-pic{width:96px;height:auto;min-height:100%}.jp-mc-jp{font-size:1.15rem;left:8px}.jp-mc-b{padding:10px 12px 10px;flex:1}}
.jp-words-more{display:block;margin:12px 0 0;text-align:center;font-size:.86rem;font-weight:800;color:#0a8f78;background:#E6FAF5;border-radius:12px;padding:10px;text-decoration:none}
.jp-words-note{margin:8px 0 0;font-size:.7rem;color:#8a93a6;text-align:center}
.jp-words-mail{position:sticky;bottom:-16px;z-index:2;margin:12px 0 0;background:linear-gradient(135deg,#E6FAF5,#E8F4FC);border:1.5px solid #BFEDE3;border-radius:14px;padding:12px;font-size:.88rem;color:#0f0f23;box-shadow:0 -10px 18px rgba(255,255,255,.95)}
.jp-words-mail b{display:block;margin:0 0 6px}.jp-words-mail p{margin:0 0 8px;color:#3f4a5c}
.jp-mail-ic{display:inline-block;vertical-align:-3px;margin-right:7px}.jp-words-mail b .jp-mail-ic{color:#E94560}
.jp-words-mbtn{display:block;width:100%;font:inherit;font-weight:800;font-size:.92rem;border:0;border-radius:999px;padding:11px 14px;background:linear-gradient(135deg,#E94560,#ff6b85);color:#fff;cursor:pointer}
.jp-words-mail .r{display:flex;gap:6px}.jp-words-mail input{flex:1;min-width:0;font:inherit;font-size:16px;border:1.5px solid #BFEDE3;border-radius:999px;padding:9px 14px;background:#fff;color:#0f0f23}
.jp-words-mail .r button{flex:none;font:inherit;font-weight:800;border:0;border-radius:999px;padding:9px 16px;background:linear-gradient(135deg,#E94560,#ff6b85);color:#fff;cursor:pointer}
.jp-words-mail .r button[disabled]{opacity:.6}
.jp-words-mail .f{display:block;margin-top:6px;font-size:.72rem;color:#5a6378}.jp-words-mail .f a{color:#5a6378}
.jp-words-mail .e{display:block;margin-top:6px;font-size:.78rem;color:#c0284a;font-weight:700}
.jp-words-mail .r2{display:flex;flex-wrap:wrap;gap:6px}
.jp-words-mail .r2 button{font:inherit;font-size:.8rem;font-weight:800;border:1.5px solid #BFEDE3;border-radius:999px;padding:7px 12px;background:#fff;color:#0a8f78;cursor:pointer}
.jp-words-mail .r2 .y{background:#00C9A7;border-color:#00C9A7;color:#fff}
@media (max-width:600px){.jp-words{align-items:flex-end;padding:0}.jp-words-in{max-width:none;border-radius:22px 22px 0 0;max-height:88vh;padding-bottom:calc(16px + env(safe-area-inset-bottom))}}
@media (prefers-reduced-motion:reduce){.jp-cat-offer,.jp-words-in{animation:none}}
/* the bubble stays from page load until the first tap, so readers know the cat can be tapped (owner, 26 Nov) */
.jp-cat:hover .jp-cat-say,.jp-cat.on .jp-cat-say,.jp-cat:not(.heard) .jp-cat-say{opacity:1;transform:none}
.jp-cat:hover .paw,.jp-cat.on .paw{animation-duration:.8s}
@keyframes jpBeckon{0%,55%,100%{transform:rotate(0)}65%{transform:rotate(-16deg)}75%{transform:rotate(4deg)}85%{transform:rotate(-12deg)}}
/* a small sound badge so phone users (no hover) know the cat can be tapped; gone once it has been */
.jp-cat:focus-visible{outline:2px solid #00C9A7;outline-offset:4px;border-radius:12px}
@media (prefers-reduced-motion:reduce){.jp-cat .paw{animation:none}}
@media (max-width:600px){.jp-cat{right:6px;top:-62px;width:64px}.jp-ask{margin-top:4.6rem}}
.jp-hero .jp-ask{max-width:none;margin:6.4rem 0 0}
.jp-cat{z-index:3}
@media (max-width:600px){.jp-hero .jp-ask{margin-top:4.6rem}}
.jp-ask{position:relative;max-width:760px;margin:6.2rem auto 1.8rem;background:#fff;border:1.5px solid #BFEDE3;border-radius:18px;padding:14px 16px;box-shadow:0 2px 12px rgba(15,15,35,.05)}
.jp-ask-top{display:flex;align-items:center;gap:10px;margin:0 0 10px;font-size:.95rem;color:#0f0f23}.jp-ask-top>div{display:flex;flex-wrap:wrap;align-items:baseline;column-gap:8px}
.jp-ask-top b{font-weight:800}
.jp-ask-av{flex:none;width:40px;height:40px;border-radius:10px;box-shadow:0 2px 8px rgba(15,15,35,.12)}.jp-ask-av svg{width:100%;height:100%;display:block}
.jp-ask-sub{color:#5a6378;font-size:.85rem}
.jp-ask-kick{font-size:.68rem;font-weight:800;letter-spacing:.03em;background:#E94560;color:#fff;border-radius:999px;padding:2px 8px;align-self:center}
.jp-ask-form{display:flex;gap:8px;align-items:center;background:#F5F7F9;border:1.5px solid #E3E8EC;border-radius:14px;padding:4px 4px 4px 12px}
.jp-ask-form:focus-within{border-color:#00C9A7;background:#fff}
.jp-ask-form input{flex:1;min-width:0;font:inherit;font-size:1rem;border:0;background:transparent;padding:10px 0;color:#0f0f23;outline:none}
.jp-ask-form button{flex:none;font:inherit;font-weight:800;font-size:.95rem;background:linear-gradient(135deg,#E94560,#ff6b85);color:#fff;border:0;border-radius:999px;padding:0 18px;min-height:42px;cursor:pointer;box-shadow:0 4px 12px rgba(233,69,96,.3)}
.jp-ask-form button[disabled]{opacity:.6;cursor:wait}
.jp-ask-try{display:flex;gap:6px;overflow-x:auto;-webkit-overflow-scrolling:touch;margin:8px 0 0;padding:2px 0;scrollbar-width:none}
.jp-ask-try::-webkit-scrollbar{display:none}
@media (min-width:601px){.jp-ask-try{flex-wrap:wrap;overflow:visible}}
.jp-ask-try button{flex:none;font:inherit;font-size:.82rem;font-weight:600;background:#fff;color:#0f0f23;border:1.5px solid #BFEDE3;border-radius:999px;padding:5px 11px;min-height:32px;cursor:pointer;white-space:nowrap}
.jp-ask-try button:hover{border-color:#00C9A7}
.jp-ask-try button{display:inline-flex;align-items:center;gap:6px}.jp-ask-try .ico{display:inline-flex;flex:none;width:24px;height:24px;padding:2px;box-sizing:border-box;border-radius:8px;background:#FFF4DE;margin:-3px 0 -3px -5px}
.jp-ask-hint{font-size:.82rem;color:#5a6378;margin:8px 0 0}.jp-ask-hint b{color:#0a8f78}
.jp-ask-lang{font-size:.82rem;color:#5a6378;margin:6px 0 0}.jp-ask-lang b{color:#0a8f78}
.jp-ask-cont{font:inherit;font-size:.85rem;font-weight:700;color:#0a8f78;background:none;border:0;padding:0;text-decoration:underline;cursor:pointer}
.jp-ask-out{margin-top:10px;background:#F8FBFA;border-radius:12px;padding:10px 12px;line-height:1.55;font-size:.95rem;color:#0f0f23}
.jp-ask-out p{margin:.25rem 0}.jp-ask-out ul{margin:.25rem 0 .25rem 1.1rem;padding:0}.jp-ask-out li{margin:.15rem 0}
.jp-ask-out a{color:#0a8f78;font-weight:700}
.jp-ask-out.busy{color:#5a6378}.jp-ask-out.err{background:#fff3f5}
.jp-ask-q{margin:0 0 .6rem auto!important;max-width:85%;width:fit-content;background:#0f0f23;color:#fff;border-radius:14px 14px 4px 14px;padding:8px 12px;font-size:.9rem}.jp-ask-q span,.jp-ask-by{display:block;font-size:.7rem;font-weight:800;letter-spacing:.05em;text-transform:uppercase;opacity:.7;margin-bottom:2px}.jp-ask-by{color:#0a8f78;opacity:1}
.jp-ask-more{border-top:1px solid #E3E8EC;padding-top:.5rem;margin-top:.5rem!important;font-size:.9rem}
.jp-ask-note{font-size:.76rem;color:#8a93a6;margin:8px 0 0;line-height:1.45}.jp-ask-note a{color:#8a93a6}
.jp-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
@media (max-width:600px){.jp-ask{padding:12px;border-radius:16px}.jp-ask-form button{padding:0 14px}}
</style>
"""
head = head + HUB_CSS

# ---- nav (as on Travel Essentials) and the Pocket Guide block
nav = te[te.index("</head>"):te.index('<div class="page-wrapper">')]
# w193 (13 Dec 2026) gave /travel-essentials the home page's look: a starry header band, flying planes and its own CSS.
# The hub keeps its own Japan look, so those three are left out here (B371, 18 Dec 2026, found on the first w73 run since).
nav, _n = re.subn(r'<section class="ps-ih">.*?</section>\s*', "", nav, count=1, flags=re.S)
nav, _f = re.subn(r'<div class="ps-fly"[^>]*>.*?</div>\s*', "", nav, count=1, flags=re.S)
head, _c = re.subn(r'<style id="ps-inside-css">.*?</style>\s*', "", head, count=1, flags=re.S)
if ("ps-ih" in te) != bool(_n) or "ps-ih" in nav or "ps-fly" in nav or "ps-inside-css" in head:
    die("could not leave out w193's header band, planes or CSS")
foot = te[te.index('<footer class="footer">'):]

plan_cards = "\n".join(card(blog, s, "blog.html") for s in PLAN)
arrive_cards = "\n".join(card(te, s, "travel-essentials.html") for s in ARRIVE)
station_cards = "\n".join(card(te, s, "travel-essentials.html") for s in STATIONS)


def section(sid, title, lead, cards):
    return ('    <section class="te-section" id="%s">\n        <h2 class="te-h">%s</h2>\n        <p class="te-sub">%s</p>\n'
            '        <div class="blog-grid">\n%s\n        </div>\n    </section>\n') % (sid, title, lead, cards)


def links(title, lead, items):
    return ('<div class="jp-links"><h2>%s</h2><p>%s</p><ul>%s</ul></div>' % (
        title, lead, "".join('<li><a href="%s"><span aria-hidden="true">%s</span><span>%s<small>%s</small></span></a></li>' % i for i in items)))


# "Hokkaido this winter" moved into the Hokkaido area of "Day trips and places", "By season" into one line under Plan
# (owner, 7 Dec 2026)
SEASONS = [("/blog/japan-travel-packing-guide#best-time", "Best time to visit Japan"),
           ("/blog/japan-travel-packing-guide#packing-by-season", "What to pack by season"),
]

# ---- "Going somewhere else?" row: every other country on /blog, plus the regions without a country bar
_ctys = re.findall(r'<button type="button" class="cty-btn" data-country="([a-z-]+)" data-reg="([A-Za-z ]+)">([^<]+)</button>', blog)
if len(_ctys) < 10:
    die("country buttons not found on blog.html")

# ---- Packy, "Ask about Japan" (answers from /api/ask, which uses only official-source notes; see api/ask.js and w74)
def packy_face():
    js = open(os.path.join(ROOT, "public", "packy.js"), encoding="utf-8").read()
    m = re.search(r"var FACE = ((?:'[^']*'\s*\+?\s*)+);", js)
    if not m:
        die("Packy's face (var FACE) not found in public/packy.js")
    return "".join(re.findall(r"'([^']*)'", m.group(1)))

ASK = """<!-- ask-japan-slot -->
<section class="jp-ask" id="ask" aria-label="Ask Packy, your Japan travel buddy">
<span class="jp-cat" id="jpCat" role="button" tabindex="0" aria-label="Fuku the lucky cat: tap to hear Konnichiwa"><span class="jp-cat-say" role="status"><span lang="ja">こんにちは!</span> Konnichiwa! 👋<small>🔊 Say hi to Fuku</small></span><svg viewBox="40 20 140 165" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false"><ellipse cx="100" cy="168" rx="52" ry="12" fill="#F2D7DC"/><rect x="52" y="96" width="96" height="74" rx="40" fill="#fff" stroke="#0f0f23" stroke-width="3"/><path d="M60 64l-6-34 30 20M140 64l6-34-30 20" fill="#fff" stroke="#0f0f23" stroke-width="3" stroke-linejoin="round"/><path d="M58 32l18 14M142 32l-18 14" stroke="#F49AB0" stroke-width="6" stroke-linecap="round"/><ellipse cx="100" cy="78" rx="50" ry="40" fill="#fff" stroke="#0f0f23" stroke-width="3"/><path d="M70 76q8-8 16 0M114 76q8-8 16 0" fill="none" stroke="#0f0f23" stroke-width="4" stroke-linecap="round"/><path d="M94 90q6 5 12 0" fill="none" stroke="#0f0f23" stroke-width="3" stroke-linecap="round"/><circle cx="100" cy="87" r="3" fill="#E94560"/><path d="M62 86h-18M62 92h-16M138 86h18M138 92h16" stroke="#0f0f23" stroke-width="2"/><circle cx="124" cy="42" r="10" fill="#E94560"/><circle cx="76" cy="46" r="7" fill="#26335c"/><path d="M60 118c30 10 50 10 80 0" stroke="#E94560" stroke-width="9" fill="none"/><circle cx="100" cy="132" r="9" fill="#F5C542" stroke="#0f0f23" stroke-width="2"/><ellipse cx="100" cy="152" rx="30" ry="12" fill="#F5C542" stroke="#0f0f23" stroke-width="2"/><text x="100" y="157" font-size="12" text-anchor="middle" font-weight="800" fill="#0f0f23">千万両</text><path d="M55 116q2 22 12 32" stroke="#0f0f23" stroke-width="3" fill="none" stroke-linecap="round"/><ellipse cx="69" cy="150" rx="11" ry="9.5" fill="#fff" stroke="#0f0f23" stroke-width="3"/><path d="M64.5 146v5M69 145v6M73.5 146v5" stroke="#F49AB0" stroke-width="2" stroke-linecap="round"/><g class="paw"><path d="M146 112q22-10 18-46" stroke="#0f0f23" stroke-width="3" fill="#fff"/><ellipse cx="162" cy="62" rx="15" ry="17" fill="#fff" stroke="#0f0f23" stroke-width="3"/><path d="M156 56v8M162 54v10M168 56v8" stroke="#F49AB0" stroke-width="2" stroke-linecap="round"/></g></svg></span>
<div class="jp-ask-top"><span class="jp-ask-av" aria-hidden="true">%%FACE%%</span><div><b>Ask Packy</b><span class="jp-ask-sub">your Japan travel buddy</span></div><span class="jp-ask-kick">Beta</span></div>
<form class="jp-ask-form" id="askForm" autocomplete="off">
<label for="askQ" class="jp-sr">Your question about travel in Japan</label>
<input id="askQ" type="text" maxlength="300" placeholder="Ask Packy about Japan…">
<button type="submit" id="askBtn">Ask &#10148;</button>
</form>
<div class="jp-ask-try" role="group" aria-label="Example questions">
<button type="button" data-q="Help me plan a trip to Japan"><span class="ico" aria-hidden="true"><svg viewBox="0 0 64 64" width="100%" height="100%" focusable="false"><path d="M8 14q24 6 48 0v6q-24 5-48 0z" fill="#e9707a" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M14 26h36" fill="none" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M20 20v38M44 20v38" fill="none" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M30 26v-6M34 26v-6" fill="none" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/></svg></span>Help me plan my trip</button>
<button type="button" data-q="Would a guided tour of Japan be easier?"><span class="ico" aria-hidden="true"><svg viewBox="0 0 64 64" width="100%" height="100%" focusable="false"><circle cx="24" cy="22" r="8" fill="#f4c95d" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><circle cx="42" cy="22" r="8" fill="#f4c95d" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M10 50c0-9 6-15 14-15s14 6 14 15z" fill="#7cc4f5" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M28 50c0-9 6-15 14-15s14 6 14 15z" fill="#f28ca0" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/></svg></span>Guided tour or on my own?</button>
<button type="button" data-q="How do I get from Ueno to Narita Airport?"><span class="ico" aria-hidden="true"><svg viewBox="0 0 64 64" width="100%" height="100%" focusable="false"><path d="M8 36l18-4 12-18c2-3 6-2 6 2l-4 14 14 4c3 1 3 5 0 6l-14 4 4 14c0 4-4 5-6 2L26 42 8 38z" fill="#7cc4f5" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/></svg></span>Ueno to Narita Airport</button>
<button type="button" data-q="How long is the Shinkansen from Tokyo to Osaka?"><span class="ico" aria-hidden="true"><svg viewBox="0 0 64 64" width="100%" height="100%" focusable="false"><rect x="14" y="8" width="36" height="40" rx="8" fill="#7cc4f5" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><rect x="20" y="14" width="24" height="12" rx="2" fill="#fff" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><circle cx="22" cy="38" r="3" fill="#1f2937"/><circle cx="42" cy="38" r="3" fill="#1f2937"/><path d="M20 48l-6 8M44 48l6 8" fill="none" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/></svg></span>Tokyo to Osaka by Shinkansen</button>
<button type="button" data-q="How do I top up a Suica card?"><span class="ico" aria-hidden="true"><svg viewBox="0 0 64 64" width="100%" height="100%" focusable="false"><path d="M8 18h48v8a6 6 0 0 0 0 12v8H8v-8a6 6 0 0 0 0-12z" fill="#7cc4f5" fill="none" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M22 20v24" stroke="#1f2937" stroke-width="3" stroke-dasharray="3 4"/><path d="M30 28h16M30 36h10" fill="none" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/></svg></span>Top up a Suica card</button>
<button type="button" data-q="How do I get from New Chitose Airport to Sapporo?"><span class="ico" aria-hidden="true"><svg viewBox="0 0 64 64" width="100%" height="100%" focusable="false"><path d="M8 36l18-4 12-18c2-3 6-2 6 2l-4 14 14 4c3 1 3 5 0 6l-14 4 4 14c0 4-4 5-6 2L26 42 8 38z" fill="#7cc4f5" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/></svg></span>New Chitose to Sapporo</button>
<button type="button" lang="es" data-q="¿Cómo llego del aeropuerto de Narita a Tokio?"><span class="ico" aria-hidden="true"><svg viewBox="0 0 64 64" width="100%" height="100%" focusable="false"><circle cx="32" cy="30" r="18" fill="#7cc4f5" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M14 30h36M32 12c-6 6-6 30 0 36M32 12c6 6 6 30 0 36" fill="none" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><ellipse cx="32" cy="30" rx="27" ry="8" fill="none" stroke="#ffd166" stroke-width="4"/><path d="M22 56h20" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/></svg></span>En español: Narita a Tokio</button>
</div>
<p class="jp-ask-lang">🌐 <b>Ask in your own language</b>: <span lang="hi">हिन्दी</span>, <span lang="es">Español</span>, <span lang="fr">Français</span>, <span lang="de">Deutsch</span>… Packy answers in it.</p>
<p class="jp-ask-hint" id="askHint">💬 <b>Opens a chat with Packy</b>: ask follow-ups, and get the whole chat by email if you like.</p>
<div class="jp-ask-out" id="askOut" aria-live="polite" hidden></div>
<p class="jp-ask-note">Answers come from official sources (JR, airports, bus companies, JNTO). Times change, so check before you travel. Please don't type personal details. <a href="/privacy-policy">Privacy</a></p>
</section>
<script>
(function(){
var f=document.getElementById('askForm'),q=document.getElementById('askQ'),b=document.getElementById('askBtn'),out=document.getElementById('askOut');
function esc(s){return s.replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
// no outbound links except our own pages and affiliate partners (owner, 30 Nov 2026; tools/w97_no_outbound_links.py)
var LINK_PARTNER=/^https:\\/\\/(([a-z0-9-]+\\.)?tpx\\.li|([a-z0-9-]+\\.)?tpo\\.lu|tp\\.media|(www\\.)?getyourguide\\.com|([a-z0-9-]+\\.)?safetywing\\.com|(www\\.)?japan-bullettrain\\.com|p\\.sakuramobile\\.jp|(www\\.)?trip\\.com|(www\\.)?welcomepickups\\.com|(www\\.)?tourradar\\.com|www\\.viator\\.com)(\\/|$)/i;
function linkable(u){return /^\\/(?!\\/)/.test(u)?'own':/^https:\\/\\/((www|book)\\.)?packsmartapp\\.com(\\/|$)/i.test(u)?'own':LINK_PARTNER.test(u)?'partner':'';}
function fmt(t){
  var h=esc(t).replace(/\\*\\*([^*]+)\\*\\*/g,'<b>$1</b>').replace(/\\[([^\\]]+)\\]\\(((?:https?:\\/\\/|\\/)[^\\s)]+)\\)/g,function(m,x,u){var k=linkable(u);if(!k)return x;return '<a href="'+u+'"'+(k==='partner'?' target="_blank" rel="nofollow noopener sponsored"':'')+'>'+x+'</a>';});
  var lines=h.split(/\\n+/),html='',inList=false;
  lines.forEach(function(l){var m=l.match(/^\\s*[-*\\u2022]\\s+(.*)/);if(m){if(!inList){html+='<ul>';inList=true;}html+='<li>'+m[1]+'</li>';}else{if(inList){html+='</ul>';inList=false;}if(l.trim())html+='<p>'+l+'</p>';}});
  return html+(inList?'</ul>':'');
}
function track(s){try{if(window.gtag)gtag('event','ask_japan',{event_category:'engagement',status:s,page_path:location.pathname});}catch(e){}}
function ask(text){
  text=(text||'').trim(); if(text.length<5){q.focus();return;}
  if(window.Packy){window.Packy.ask(text);q.value='';return;}   // the shared Packy chat (packy.js) answers, with follow-up questions
  b.disabled=true; out.hidden=false; out.className='jp-ask-out busy'; out.innerHTML='<p>Checking the official sources&hellip;</p>';
  fetch('/api/ask',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({q:text})})
   .then(function(r){return r.json().then(function(d){return [r.ok,d];});})
   .then(function(x){var ok=x[0],d=x[1];
     if(!ok||!d.ok){out.className='jp-ask-out err';out.innerHTML='<p>'+esc((d&&d.error)||'Sorry, something went wrong.')+'</p>';track('error');return;}
     out.className='jp-ask-out';
     out.innerHTML='<p class="jp-ask-q"><span>You asked</span>'+esc(text)+'</p><div class="jp-ask-a"><span class="jp-ask-by">Packy</span>'+fmt(d.answer)+'</div>';
     track('answered');})
   .catch(function(){out.className='jp-ask-out err';out.innerHTML='<p>No connection. Please try again when you are online.</p>';track('offline');})
   .then(function(){b.disabled=false;});
}
f.addEventListener('submit',function(e){e.preventDefault();ask(q.value);});
[].forEach.call(document.querySelectorAll('.jp-ask-try button'),function(btn){btn.addEventListener('click',function(){var t=btn.getAttribute('data-q');q.value=t;ask(t);});});
// a chat already going in this visit: offer to carry on (packy.js loads after this box, so check once the page is ready)
window.addEventListener('load',function(){var n=window.Packy&&window.Packy.count?window.Packy.count():0,h=document.getElementById('askHint');
  if(n&&h){h.innerHTML='💬 <button type="button" class="jp-ask-cont">Continue your chat with Packy ('+n+(n>1?' questions':' question')+')</button>';h.querySelector('button').addEventListener('click',function(){window.Packy.open();});}});
})();
</script>"""
ASK = ASK.replace("%%FACE%%", packy_face())

# ---- Arrival hero (25 Nov 2026): photo, Packy's hello, a live strip (Japan time, weather, season) and an arrivals board
# whose rows are fastest official journey times (sources in docs/research: Keisei, Keikyu, JNTO, Kyoto City, checked
# 24 Nov 2026). Then "Where are you landing?" boarding passes for the four airports with Pocket Guides.
BOARD_CHECKED = datetime.date(2026, 11, 24)   # when the board and boarding-pass facts were last checked against the sources
if (datetime.date.today() - BOARD_CHECKED).days > 183:
    print("w73 WARNING: the arrivals board and boarding passes were last checked on %s, over 6 months ago. Re-check the "
          "times in docs/research (Keisei, Keikyu, JNTO, Kyoto City), update BOARD and PASSES, then BOARD_CHECKED." % BOARD_CHECKED)
BOARD = [  # from, to, by, time, pocket key, source
    ("NARITA", "UENO", "SKYLINER", "41 MIN", "narita", "Keisei"),
    ("HANEDA", "SHINAGAWA", "KEIKYU", "11 MIN", "haneda", "Keikyu, from Terminal 3"),
    ("NEW CHITOSE", "SAPPORO", "JR RAPID", "~40 MIN", "new-chitose", "JNTO"),
    ("KANSAI", "KYOTO", "HARUKA", "~80 MIN", "kix", "Kyoto City"),
    ("TOKYO", "SHIN-OSAKA", "SHINKANSEN", "~2H30", "tokyo", "JNTO"),
]
PASSES = [  # code, name, serves, line, pocket key, guide slug, Packy question
    ("NRT", "Narita Airport", "Tokyo", "Most international flights to Tokyo. Skyliner to Ueno in 41 minutes.", "narita", "narita-airport-guide", "How do I get from Narita Airport to Tokyo?"),
    ("HND", "Haneda Airport", "Tokyo", "The closest airport to central Tokyo, about 30 minutes by train.", "haneda", "haneda-airport-guide", "How do I get from Haneda Airport to central Tokyo?"),
    ("KIX", "Kansai Airport", "Osaka and Kyoto", "Central Osaka in just over 30 minutes by rapid train.", "kix", "kansai-airport-guide", "How do I get from Kansai Airport to Kyoto?"),
    ("CTS", "New Chitose Airport", "Sapporo and Hokkaido", "JR to Sapporo in under 40 minutes; gateway to the ski areas.", "new-chitose", "new-chitose-airport-guide", "How do I get from New Chitose Airport to Sapporo?"),
]

HERO_CSS = """
.jp-hero{position:relative;margin:0 0 1.8rem;color:#0f0f23}
.jp-hero-in{position:relative;padding:.4rem 0 0}
.jp-hero-top{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,.75fr);gap:1rem;align-items:stretch}
.jp-scene{position:relative;min-height:280px;pointer-events:none}
.jp-hero-top .jp-scene.jp-fix{align-self:start}
/* "Fuji through the seasons": a small switcher on the scene (starts on the current season) */
.jp-seasons{position:absolute;left:50%;top:calc(100% + 10px);transform:translateX(-50%);pointer-events:auto;white-space:nowrap;display:flex;align-items:center;gap:12px}
.jp-seasons small{display:block;font-size:.66rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:#0a8f78;margin:0;text-align:right;line-height:1.35;white-space:normal;width:150px}
.jp-seasons small i{font-style:normal;color:#E94560;display:inline-block;animation:jpNudge 1.8s ease-in-out infinite}
@keyframes jpNudge{0%,60%,100%{transform:none}30%{transform:translateX(4px)}}
@media (prefers-reduced-motion:reduce){.jp-seasons small i{animation:none}}
@media (min-width:901px){.jp-seasons small{font-size:.72rem;width:170px}}
.jp-seasons-row{display:inline-flex;align-items:center;gap:4px;background:rgba(255,255,255,.92);border:1px solid #BFEDE3;border-radius:999px;padding:3px;box-shadow:0 6px 16px rgba(0,168,140,.12)}
.jp-seasons button{width:30px;height:30px;border:0;border-radius:50%;background:#E6FAF5;color:#0a8f78;font-size:1.25rem;line-height:1;font-weight:800;cursor:pointer}
.jp-seasons button:hover{background:#00C9A7;color:#fff}
.jp-s-lbl{min-width:104px;font-size:.88rem;color:#0f0f23}.jp-s-lbl span{color:#E94560;margin-right:5px}
.jp-scene .fuji,.jp-scene .ss{transition:opacity .35s}
.jp-hero-top .jp-scene{margin-bottom:64px}
@media (min-width:601px) and (max-width:900px){.jp-seasons{gap:8px}.jp-seasons small{width:112px;font-size:.62rem}}
.jp-hero-top .jp-scene{margin-bottom:56px}
@media (max-width:600px){.jp-hero-top .jp-scene{margin-bottom:46px}.jp-seasons{top:calc(100% + 6px)}.jp-seasons small{display:none}}
.jp-scene .fuji{position:absolute;inset:0;width:100%;height:100%;display:block;will-change:transform;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 14%,#000 86%,transparent 100%);mask-image:linear-gradient(90deg,transparent 0,#000 14%,#000 86%,transparent 100%)}
.jp-scene .cl{animation:jpDrift 26s ease-in-out infinite alternate}
.jp-scene .ss{display:none}
.jp-scene[data-season=spring] .ss-spring,.jp-scene[data-season=summer] .ss-summer,.jp-scene[data-season=autumn] .ss-autumn,.jp-scene[data-season=winter] .ss-winter{display:inline}
.jp-scene .sky0{stop-color:#8FCBEF}.jp-scene .sky1{stop-color:#BFE2F6}.jp-scene .mt0{stop-color:#4A5F8E}.jp-scene .mt1{stop-color:#7488B3}.jp-scene .mt2{stop-color:#9FB0CF}
.jp-scene .fo1{fill:#3F6E67}.jp-scene .fo2{fill:#5C918A}
.jp-scene[data-season=summer] .sky0{stop-color:#5DB6EE}.jp-scene[data-season=summer] .sky1{stop-color:#A6DAF7}
.jp-scene[data-season=summer] .mt0{stop-color:#3E4F7C}.jp-scene[data-season=summer] .mt1{stop-color:#5C7096}.jp-scene[data-season=summer] .mt2{stop-color:#7F95A8}
.jp-scene[data-season=summer] .fo1{fill:#2F7A4F}.jp-scene[data-season=summer] .fo2{fill:#55A56B}
.jp-scene[data-season=autumn] .sky0{stop-color:#93C6E8}.jp-scene[data-season=autumn] .sky1{stop-color:#F6D9C2}
.jp-scene[data-season=autumn] .fo1{fill:#A83A27}.jp-scene[data-season=autumn] .fo2{fill:#D9762F}
.jp-scene[data-season=winter] .sky0{stop-color:#B6D6EC}.jp-scene[data-season=winter] .sky1{stop-color:#DCEBF5}
.jp-scene[data-season=winter] .mt0{stop-color:#5E7196}.jp-scene[data-season=winter] .mt1{stop-color:#8C9DBE}.jp-scene[data-season=winter] .mt2{stop-color:#C3CEE2}
.jp-scene[data-season=winter] .fo1{fill:#5E7E86}.jp-scene[data-season=winter] .fo2{fill:#A9BFC5}
body[data-season=summer] .jp-petal{top:auto;bottom:-20px;width:7px;height:7px;border-radius:50%;background:#FFF6A0;box-shadow:0 0 10px 4px rgba(240,236,120,.75);animation-name:jpFly}
body[data-season=summer] .jp-petal svg{display:none}
.jp-scene .ff{animation:jpFF 7s ease-in-out infinite;transform-box:fill-box}
@keyframes jpFF{0%,100%{transform:translate(0,0);opacity:.25}30%{opacity:1}50%{transform:translate(10px,-14px);opacity:.5}75%{opacity:1}}
@keyframes jpFly{0%{transform:translate(0,0);opacity:0}15%{opacity:1}35%{opacity:.35}55%{transform:translate(28px,-50vh);opacity:1}75%{opacity:.4}100%{transform:translate(-12px,-100vh);opacity:0}}
body[data-season=autumn] .jp-petal path{fill:#E8743B;stroke:#C2501F}
body[data-season=winter] .jp-petal path{fill:#fff;stroke:#D6E2EC}
body[data-season=winter] .jp-petal svg{transform:scale(.7)}
@keyframes jpDrift{from{transform:translateX(-14px)}to{transform:translateX(18px)}}
.jp-scene .sk{display:none;position:absolute;left:-30px;top:-40px;width:130px;transform:rotate(-8deg)}.jp-scene .sk svg{width:100%;height:auto;display:block}
.jp-hero-kick{display:inline-flex;align-items:center;gap:8px;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;background:#fff;color:#0a8f78;border:1px solid #BFEDE3;border-radius:999px;padding:5px 12px}
.jp-hero h1{font-family:var(--font-display);font-size:3.6rem;line-height:1.02;margin:.6rem 0 .5rem;color:#0f0f23}
.jp-hero h1 em{font-style:italic;color:#E94560}
.jp-hero-lead{font-size:1.08rem;max-width:600px;color:#3f4a5c;margin:0 0 1rem}
.jp-hello{display:flex;align-items:center;gap:10px;background:none;border:0;padding:0;color:#0f0f23;font:inherit;cursor:pointer;text-align:left;margin:0 0 1.1rem}
.jp-hello .av{flex:none;width:48px;height:48px;background:#fff;border-radius:14px;padding:3px;box-shadow:0 6px 18px rgba(233,69,96,.2)}.jp-hello .av svg{width:100%;height:100%;display:block}
.jp-hello .bub{background:#fff;color:#0f0f23;border-radius:16px 16px 16px 4px;padding:9px 14px;font-weight:600;font-size:.95rem;box-shadow:0 6px 18px rgba(233,69,96,.15)}
.jp-hello .bub b{color:#E94560}
.jp-live{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 1.2rem}
.jp-live span{display:inline-flex;align-items:center;gap:6px;font-size:.86rem;font-weight:700;background:#fff;color:#0f0f23;border:1px solid #BFEDE3;border-radius:999px;padding:6px 12px}
.jp-live span[hidden]{display:none}
/* phones: fewer words above the Ask box, so the eye goes to it (owner, 26 Nov). The greeting bubble repeats the Ask
   box right below it, and the season already shows on the Fuji switcher. */
@media (max-width:600px){.jp-hello,#jpSeason{display:none!important}.jp-ask-sub{display:none}.jp-ask-hint{font-size:.74rem}.jp-ask-lang{font-size:.74rem}.jp-ask-note{font-size:.68rem;line-height:1.4}}
@media (max-width:600px){.jp-live{gap:6px}.jp-live span{font-size:.74rem;font-weight:600;padding:4px 10px;gap:4px}}
.jp-board{background:rgba(255,255,255,.9);border:1px solid #BFEDE3;border-radius:18px;padding:12px 12px 8px;box-shadow:0 14px 34px rgba(0,168,140,.12);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)}
.jp-board-h{display:flex;align-items:center;justify-content:space-between;color:#0a8f78;font-weight:800;letter-spacing:.14em;font-size:.78rem;padding:2px 4px 8px}
.jp-board-h i{font-style:normal;color:#8a93a6;letter-spacing:.04em;font-weight:600}
.jp-board ol{list-style:none;margin:0;padding:0;display:grid;gap:6px}
.jp-board a{display:grid;grid-template-columns:1.2fr 1.2fr 1fr .8fr 18px;align-items:center;gap:8px;text-decoration:none;color:#0f0f23;background:#F7FCFB;border:1px solid #E1F2EE;border-radius:12px;padding:9px 12px;transition:background .15s,border-color .15s}
.jp-board a:hover,.jp-board a:focus-visible{background:#fff;border-color:#00C9A7}
.jp-board .f{position:relative;font-weight:800;font-size:.92rem;letter-spacing:.06em;font-variant-numeric:tabular-nums;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.jp-board .f.by{color:#5a6378}
.jp-board .f.t{justify-self:end;color:#C2185B;background:#FFE3E8;border-radius:999px;padding:3px 10px}
.jp-board .go{color:#00A88C;font-weight:800}
.jp-board-note{font-size:.72rem;color:#5a6378;margin:8px 4px 2px;line-height:1.4}
.jp-pass-h{text-align:center;margin:0 0 1rem}.jp-pass-h h2{font-family:var(--font-display);font-size:2.2rem;margin:0}.jp-pass-h p{color:#5a6378;margin:.2rem 0 0}
.jp-passes{display:grid;grid-template-columns:repeat(2,1fr);gap:14px;margin:0 0 2rem}
.jp-pass{position:relative;display:flex;background:#fff;border-radius:18px;box-shadow:0 6px 20px rgba(15,15,35,.08);overflow:hidden;border:1px solid #E6ECEF}
.jp-pass-main{flex:1;min-width:0;padding:14px 16px}
.jp-pass-top{display:flex;align-items:center;justify-content:space-between;font-size:.7rem;font-weight:800;letter-spacing:.12em;color:#8a93a6;text-transform:uppercase}
.jp-pass-code{font-size:2.6rem;font-weight:800;letter-spacing:.02em;line-height:1;color:#0f0f23;margin:.35rem 0 .1rem}
.jp-pass-code small{font-size:.9rem;color:#E94560;margin-left:6px;letter-spacing:.02em;vertical-align:middle}
.jp-pass-name{font-weight:800;color:#0f0f23}.jp-pass-serves{color:#5a6378;font-size:.86rem}
.jp-pass-line{font-size:.86rem;color:#3f4a5c;margin:.45rem 0 .6rem;line-height:1.45}
.jp-pass-ask{font:inherit;font-size:.82rem;font-weight:700;color:#0a8f78;background:#E6FAF5;border:0;border-radius:999px;padding:6px 11px;cursor:pointer}
.jp-pass-stub{flex:none;width:118px;display:flex;flex-direction:column;justify-content:center;gap:8px;padding:12px 12px 12px 16px;background:linear-gradient(135deg,#00C9A7,#00A88C);color:#fff;border-left:2px dashed rgba(255,255,255,.7);position:relative}
.jp-pass-stub:before,.jp-pass-stub:after{content:"";position:absolute;left:-9px;width:16px;height:16px;border-radius:50%;background:var(--bg,#FDF0F2)}
.jp-pass-stub:before{top:-8px}.jp-pass-stub:after{bottom:-8px}
.jp-pass-stub small{font-size:.66rem;font-weight:800;letter-spacing:.12em;opacity:.85}
.jp-pass-stub a{display:block;text-align:center;background:#0f0f23;color:#fff;text-decoration:none;font-weight:800;font-size:.8rem;border-radius:10px;padding:8px 6px;line-height:1.2}
.jp-pass-stub a{font-size:.86rem;padding:12px 6px}
.jp-pass-read{display:block;margin:.55rem 0 0;font-size:.78rem;font-weight:600;color:#5a6378;text-decoration:underline;text-underline-offset:2px}.jp-pass-read:hover{color:#0a8f78}
.jp-stub-note{display:block;text-align:center;font-size:.68rem;font-weight:700;line-height:1.3;opacity:.92}
.jp-steps{list-style:none;display:flex;flex-wrap:wrap;justify-content:center;gap:8px 10px;margin:.7rem auto 0;padding:0;max-width:720px}
.jp-steps li{display:flex;align-items:center;gap:7px;background:#fff;border:1px solid #E1F2EE;border-radius:999px;padding:5px 13px 5px 5px;font-size:.88rem;font-weight:700;color:#0f0f23}
.jp-steps b{display:inline-flex;align-items:center;justify-content:center;width:24px;height:24px;border-radius:50%;background:#E94560;color:#fff;font-size:.78rem}
@media (max-width:600px){.jp-steps{flex-direction:column;align-items:center;gap:6px}.jp-steps li{font-size:.8rem}}
.jp-stamp{position:absolute;right:130px;top:12px;transform:rotate(-12deg);border:2px solid #E94560;color:#E94560;border-radius:8px;padding:2px 6px;font-size:.62rem;font-weight:800;letter-spacing:.08em;opacity:.85;text-align:center;line-height:1.15}
@media (max-width:760px){.jp-passes{grid-template-columns:1fr}}
/* phones: smaller airport cards so more of them show per screen */
@media (max-width:600px){.jp-pass-h h2{font-size:1.6rem}.jp-pass-h p{font-size:.84rem;line-height:1.45}.jp-pass-main{padding:11px 13px}.jp-pass-top{font-size:.62rem}.jp-pass-code{margin:.25rem 0 .05rem}.jp-pass-name{font-size:.95rem}.jp-pass-serves{font-size:.78rem}.jp-pass-line{font-size:.8rem;margin:.3rem 0 .5rem;line-height:1.4}.jp-pass-ask{font-size:.76rem;padding:5px 10px}.jp-pass-stub{padding-top:10px;padding-bottom:10px;gap:6px}.jp-pass-stub a{font-size:.74rem;padding:7px 4px}}
@media (max-width:600px){
 .jp-hero-top{grid-template-columns:1fr}.jp-scene{order:-1;min-height:0;height:170px;margin:0 -4px;overflow:visible}
 .jp-scene .sk{width:86px!important;left:-18px!important;top:-26px!important}
 .jp-scene .sk{display:block}.jp-hero h1{font-size:2.2rem}.jp-hero-lead{font-size:.9rem;line-height:1.5;margin-bottom:.8rem}
 .jp-board a{grid-template-columns:1fr auto;grid-template-areas:"r t" "b t";row-gap:2px}
 .jp-board .f.fr{grid-area:r;white-space:normal}.jp-board .f.fr:after{content:" → " attr(data-to);color:#0f0f23}
 .jp-board .f.to{display:none}.jp-board .f.by{grid-area:b;font-size:.74rem;color:#5a6378}.jp-board .f.t{grid-area:t;font-size:1rem}.jp-board .go{display:none}
 .jp-board-h .wide{display:none}
 .jp-pass-code{font-size:1.9rem}.jp-pass-stub{width:94px;padding-left:13px;padding-right:10px}.jp-stamp{right:104px}
}
@media (prefers-reduced-motion:reduce){.jp-board .f{transition:none}}
"""

# Drawn dawn scene for the hero (25 Nov 2026, owner chose it over photos): sky, rising sun, Mt Fuji, pink hills, torii.
FUJI_SVG = ('<svg class="fuji" viewBox="0 0 600 400" preserveAspectRatio="xMidYMax meet" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false"><defs>'
    '<radialGradient id="fjSky" cx=".5" cy=".5" r=".5"><stop offset="0" class="sky0"/><stop offset=".45" class="sky1" stop-opacity=".8"/><stop offset=".78" class="sky1" stop-opacity=".28"/><stop offset="1" class="sky1" stop-opacity="0"/></radialGradient>'
    '<linearGradient id="fjB" x1="0" y1="0" x2="0" y2="1"><stop offset="0" class="mt0"/><stop offset=".55" class="mt1"/><stop offset="1" class="mt2"/></linearGradient>'
    '<linearGradient id="fjS" x1="0" y1="0" x2="1" y2="0"><stop offset=".3" stop-color="#fff"/><stop offset="1" stop-color="#D3DEEE"/></linearGradient>'
    '<radialGradient id="ffG"><stop offset="0" stop-color="#FFF6A0" stop-opacity=".95"/><stop offset="1" stop-color="#E8F27A" stop-opacity="0"/></radialGradient><linearGradient id="fjL" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A9D8F0"/><stop offset="1" stop-color="#D9EEF8"/></linearGradient>'
    '<linearGradient id="fjM" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FDF0F2" stop-opacity="0"/><stop offset="1" stop-color="#FDF0F2" stop-opacity=".95"/></linearGradient></defs>'
    '<ellipse cx="300" cy="200" rx="300" ry="200" fill="url(#fjSky)"/>'
    '<g class="ss ss-summer"><g transform="translate(70 34)"><path d="M0 0v8" stroke="#3a2a2a" stroke-width="1.5"/><rect x="-8" y="8" width="16" height="4" rx="1" fill="#3a2a2a"/><ellipse cx="0" cy="22" rx="11" ry="12" fill="#E94560"/><path d="M-10 18h20M-10 26h20" stroke="#fff" stroke-width="1" opacity=".5"/><rect x="-8" y="32" width="16" height="4" rx="1" fill="#3a2a2a"/></g><g transform="translate(150 44)"><path d="M0 0v8" stroke="#3a2a2a" stroke-width="1.5"/><rect x="-8" y="8" width="16" height="4" rx="1" fill="#3a2a2a"/><ellipse cx="0" cy="22" rx="11" ry="12" fill="#F2994A"/><path d="M-10 18h20M-10 26h20" stroke="#fff" stroke-width="1" opacity=".5"/><rect x="-8" y="32" width="16" height="4" rx="1" fill="#3a2a2a"/></g><g transform="translate(230 50)"><path d="M0 0v8" stroke="#3a2a2a" stroke-width="1.5"/><rect x="-8" y="8" width="16" height="4" rx="1" fill="#3a2a2a"/><ellipse cx="0" cy="22" rx="11" ry="12" fill="#E94560"/><path d="M-10 18h20M-10 26h20" stroke="#fff" stroke-width="1" opacity=".5"/><rect x="-8" y="32" width="16" height="4" rx="1" fill="#3a2a2a"/></g><g transform="translate(310 52)"><path d="M0 0v8" stroke="#3a2a2a" stroke-width="1.5"/><rect x="-8" y="8" width="16" height="4" rx="1" fill="#3a2a2a"/><ellipse cx="0" cy="22" rx="11" ry="12" fill="#F2994A"/><path d="M-10 18h20M-10 26h20" stroke="#fff" stroke-width="1" opacity=".5"/><rect x="-8" y="32" width="16" height="4" rx="1" fill="#3a2a2a"/></g><g transform="translate(390 50)"><path d="M0 0v8" stroke="#3a2a2a" stroke-width="1.5"/><rect x="-8" y="8" width="16" height="4" rx="1" fill="#3a2a2a"/><ellipse cx="0" cy="22" rx="11" ry="12" fill="#E94560"/><path d="M-10 18h20M-10 26h20" stroke="#fff" stroke-width="1" opacity=".5"/><rect x="-8" y="32" width="16" height="4" rx="1" fill="#3a2a2a"/></g><g transform="translate(470 44)"><path d="M0 0v8" stroke="#3a2a2a" stroke-width="1.5"/><rect x="-8" y="8" width="16" height="4" rx="1" fill="#3a2a2a"/><ellipse cx="0" cy="22" rx="11" ry="12" fill="#F2994A"/><path d="M-10 18h20M-10 26h20" stroke="#fff" stroke-width="1" opacity=".5"/><rect x="-8" y="32" width="16" height="4" rx="1" fill="#3a2a2a"/></g><g transform="translate(540 36)"><path d="M0 0v8" stroke="#3a2a2a" stroke-width="1.5"/><rect x="-8" y="8" width="16" height="4" rx="1" fill="#3a2a2a"/><ellipse cx="0" cy="22" rx="11" ry="12" fill="#E94560"/><path d="M-10 18h20M-10 26h20" stroke="#fff" stroke-width="1" opacity=".5"/><rect x="-8" y="32" width="16" height="4" rx="1" fill="#3a2a2a"/></g><path d="M30 30Q300 70 570 32" fill="none" stroke="#3a2a2a" stroke-width="1.4"/></g>'
    '<g class="ss ss-winter" opacity=".9"><circle cx="60" cy="60" r="2.5" fill="#fff"/><circle cx="140" cy="120" r="2" fill="#fff"/><circle cx="220" cy="40" r="3" fill="#fff"/><circle cx="420" cy="90" r="2.5" fill="#fff"/><circle cx="520" cy="140" r="2" fill="#fff"/><circle cx="560" cy="60" r="3" fill="#fff"/><circle cx="90" cy="250" r="2" fill="#fff"/><circle cx="470" cy="230" r="2.5" fill="#fff"/><circle cx="30" cy="170" r="2" fill="#fff"/><circle cx="380" cy="30" r="2" fill="#fff"/></g>'
    '<g class="mt">'
    '<path d="M20 352C128 300 210 214 260 130Q268 118 282 116L318 116Q332 118 340 130C390 214 472 300 580 352Z" fill="url(#fjB)"/>'
    '<path d="M20 352C128 300 210 214 260 130Q268 118 282 116L292 116C268 190 214 286 150 352Z" fill="#fff" opacity=".1"/>'
    '<path d="M308 116L318 116Q332 118 340 130C390 214 472 300 580 352L340 352C338 268 326 186 308 116Z" fill="#2E3B5A" opacity=".2"/>'
    '<path d="M286 140L238 300M300 150L292 330M316 146L346 320M332 140L410 300M272 150L180 320" stroke="#2E3B5A" stroke-width="1.4" opacity=".14" stroke-linecap="round"/>'
    '<path class="ss ss-winter" d="M260 130Q268 118 282 116L318 116Q332 118 340 130C372 186 404 236 440 282C430 278 424 296 414 286C406 300 398 304 390 290C380 306 370 300 364 286C354 304 342 300 336 282C326 300 312 302 304 284C294 302 282 300 276 282C266 298 254 296 248 278C238 292 226 290 222 272C212 282 200 280 196 266C186 272 176 270 172 262C206 218 236 170 260 130Z" fill="url(#fjS)"/>'
    '<path class="ss ss-spring" d="M260 130Q268 118 282 116L318 116Q332 118 340 130C352 152 364 172 376 194C369 191 365 208 357 201C351 217 345 227 337 209C331 230 323 238 315 216C309 240 301 246 295 219C288 238 280 233 273 212C267 227 260 222 255 202C248 209 241 202 236 192C232 195 229 196 226 196C238 172 250 152 260 130Z" fill="url(#fjS)"/>'
    '<path class="ss ss-autumn" d="M260 130Q268 118 282 116L318 116Q332 118 340 130C346 141 352 151 358 162C352 160 348 172 341 166C336 178 330 182 324 170C318 184 310 186 304 172C297 186 289 184 284 170C278 182 270 180 266 168C259 174 252 168 248 160C252 150 256 140 260 130Z" fill="url(#fjS)"/>'
    '<path class="ss ss-summer" d="M282 120L280 150M300 118L300 160M318 120L322 146M292 122L288 140M310 120L313 136" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".75"/>'
    '<path class="ss ss-spring ss-winter" d="M298 232L296 262M322 228L326 254M280 226L275 248M342 218L349 240M258 216L252 234" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".5"/>'
    '<path d="M286 117l5 4 6-3 6 3 5-4" fill="none" stroke="#C9D3E4" stroke-width="1.4"/>'
    '<path class="fo1" d="M0 360C40 346 70 352 96 340S150 344 178 334 226 342 256 330 304 340 334 330 388 342 418 332 470 344 504 334 560 344 600 338V372H0Z"/>'
    '<path class="ss ss-winter" d="M0 360C40 346 70 352 96 340S150 344 178 334 226 342 256 330 304 340 334 330 388 342 418 332 470 344 504 334 560 344 600 338" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".9"/>'
    '<path class="fo2" d="M0 368C50 356 90 362 128 352S200 360 240 350 320 360 360 352 440 362 480 354 560 362 600 356V376H0Z"/>'
    '<g class="ss ss-spring"><circle cx="40" cy="338" r="16" fill="#F7B6C8"/><circle cx="62" cy="330" r="18" fill="#FFCCD8"/><circle cx="84" cy="338" r="15" fill="#F49AB0"/><circle cx="54" cy="346" r="14" fill="#F7B6C8"/><circle cx="108" cy="334" r="13" fill="#FFCCD8"/><circle cx="124" cy="342" r="12" fill="#F49AB0"/><circle cx="470" cy="336" r="15" fill="#F7B6C8"/><circle cx="492" cy="328" r="17" fill="#FFCCD8"/><circle cx="514" cy="336" r="14" fill="#F49AB0"/><circle cx="536" cy="330" r="13" fill="#F7B6C8"/><circle cx="556" cy="338" r="12" fill="#FFCCD8"/></g>'
    '<g class="ss ss-autumn"><circle cx="40" cy="338" r="16" fill="#D9482B"/><circle cx="62" cy="330" r="18" fill="#F08A3C"/><circle cx="84" cy="338" r="15" fill="#E8613A"/><circle cx="54" cy="346" r="14" fill="#C2361F"/><circle cx="108" cy="334" r="13" fill="#D9482B"/><circle cx="124" cy="342" r="12" fill="#F08A3C"/><circle cx="500" cy="336" r="15" fill="#E8613A"/><circle cx="522" cy="328" r="17" fill="#C2361F"/><circle cx="544" cy="336" r="14" fill="#D9482B"/><circle cx="566" cy="332" r="13" fill="#F08A3C"/></g>'
    '<rect y="372" width="600" height="28" fill="url(#fjL)"/>'
    '<path d="M150 380h70M260 386h90M400 381h60M90 392h50M330 394h70" stroke="#fff" stroke-width="1.5" opacity=".7" stroke-linecap="round"/>'
    '<rect y="330" width="600" height="70" fill="url(#fjM)" opacity=".55"/></g>'
    '<g class="cl" fill="#fff"><g opacity=".95"><ellipse cx="110" cy="200" rx="62" ry="13"/><ellipse cx="138" cy="190" rx="34" ry="15"/><ellipse cx="92" cy="194" rx="24" ry="11"/></g>'
    '<g opacity=".9"><ellipse cx="486" cy="168" rx="54" ry="11"/><ellipse cx="508" cy="160" rx="28" ry="12"/></g></g>'
    '<g class="ss ss-summer"><g class="ff" style="animation-delay:-0s"><circle cx="70" cy="330" r="8" fill="url(#ffG)"/><circle cx="70" cy="330" r="1.8" fill="#FFF7B0"/></g><g class="ff" style="animation-delay:-2.1s"><circle cx="150" cy="300" r="8" fill="url(#ffG)"/><circle cx="150" cy="300" r="1.8" fill="#FFF7B0"/></g><g class="ff" style="animation-delay:-4.3s"><circle cx="210" cy="350" r="8" fill="url(#ffG)"/><circle cx="210" cy="350" r="1.8" fill="#FFF7B0"/></g><g class="ff" style="animation-delay:-1.2s"><circle cx="390" cy="320" r="8" fill="url(#ffG)"/><circle cx="390" cy="320" r="1.8" fill="#FFF7B0"/></g><g class="ff" style="animation-delay:-3.4s"><circle cx="455" cy="352" r="8" fill="url(#ffG)"/><circle cx="455" cy="352" r="1.8" fill="#FFF7B0"/></g><g class="ff" style="animation-delay:-5.6s"><circle cx="540" cy="306" r="8" fill="url(#ffG)"/><circle cx="540" cy="306" r="1.8" fill="#FFF7B0"/></g><g class="ff" style="animation-delay:-2.8s"><circle cx="110" cy="250" r="8" fill="url(#ffG)"/><circle cx="110" cy="250" r="1.8" fill="#FFF7B0"/></g><g class="ff" style="animation-delay:-4.9s"><circle cx="500" cy="250" r="8" fill="url(#ffG)"/><circle cx="500" cy="250" r="1.8" fill="#FFF7B0"/></g><g class="ff" style="animation-delay:-1.7s"><circle cx="300" cy="360" r="8" fill="url(#ffG)"/><circle cx="300" cy="360" r="1.8" fill="#FFF7B0"/></g></g>'
    '<g transform="translate(430 252) scale(.4)">'
    '<path d="M18 40C80 30 220 30 282 40L276 54C220 46 80 46 24 54Z" fill="#D7263D"/><rect x="30" y="54" width="240" height="10" fill="#3a2a2a"/>'
    '<rect x="50" y="80" width="200" height="14" fill="#D7263D"/><rect x="72" y="54" width="20" height="246" fill="#D7263D"/><rect x="208" y="54" width="20" height="246" fill="#D7263D"/>'
    '<rect x="66" y="288" width="32" height="14" fill="#3a2a2a"/><rect x="202" y="288" width="32" height="14" fill="#3a2a2a"/><rect x="138" y="62" width="24" height="32" fill="#3a2a2a"/></g>'
    '</svg>')

def season_of(m):
    return "spring" if m in (3, 4, 5) else "summer" if m in (6, 7, 8) else "autumn" if m in (9, 10, 11) else "winter"
TODAY_M = datetime.date.today().month

def _face_av():
    return packy_face()

def hero_html():
    rows = "".join(
        '<li><a href="/%s-pocket?src=hub_japan" data-board="%s" aria-label="%s to %s by %s, %s. Open the Pocket Guide">'
        '<span class="f fr" data-to="%s" data-v="%s">%s</span><span class="f to" data-v="%s">%s</span><span class="f by" data-v="%s">%s</span>'
        '<span class="f t" data-v="%s">%s</span><span class="go" aria-hidden="true">›</span></a></li>'
        % (pk, pk, fr.title(), to.title(), by.title(), t.replace("~", "about ").replace("MIN", "minutes").replace("2H30", "2 hours 30"),
           to, fr, fr, to, to, by, by, t, t)
        for fr, to, by, t, pk, src in BOARD)
    return ("""<section class="jp-hero" aria-labelledby="jpHeroT">
<div class="jp-hero-in">
<div class="jp-hero-top"><div class="jp-hero-text">
<span class="jp-hero-kick">🇯🇵 ようこそ · Yōkoso</span>
<h1 id="jpHeroT">Welcome to <em>Japan</em></h1>
<p class="jp-hero-lead">Every PackSmart guide for Japan in one place, from the arrivals gate to the platform. Facts come from official sources, with the date we checked them.</p>
<button type="button" class="jp-hello" id="jpHello"><span class="av" aria-hidden="true">""" + _face_av() + """</span><span class="bub"><b>Konnichiwa!</b> I'm Packy 👋 Where are you landing? Ask me anything.</span></button>
<div class="jp-live" aria-label="Japan right now"><span id="jpClock">🕗 Japan time</span><span id="jpWx" hidden></span><span id="jpSeason"></span></div>
</div><div class="jp-scene" data-season="%%SEASON%%">""" + FUJI_SVG + '<div class="sk" aria-hidden="true">' + SAKURA_SVG + """</div>
<div class="jp-seasons" role="group" aria-label="See Mt Fuji in each season"><small>See Mt Fuji through the seasons <i aria-hidden="true">→</i></small><span class="jp-seasons-row"><button type="button" class="jp-s-prev" aria-label="Previous season">&#8249;</button><b class="jp-s-lbl" aria-live="polite"></b><button type="button" class="jp-s-next" aria-label="Next season">&#8250;</button></span></div></div></div>
""" + ASK + """
</div>
</section>
<div class="jp-mini" id="jpMini" aria-label="Ask Packy about Japan"><div class="jp-mini-in">
<p class="jp-mini-t"><span lang="ja">ようこそ</span> Welcome to <em>Japan</em></p>
<form class="jp-mini-f" id="jpMiniF" autocomplete="off"><span class="av" aria-hidden="true">""" + _face_av() + """</span><label class="jp-sr" for="jpMiniQ">Ask Packy about Japan</label><input id="jpMiniQ" type="text" maxlength="300" placeholder="Ask Packy about Japan…"><button type="submit">Ask &#10148;</button></form>
<div class="jp-scene jp-mini-scene" aria-hidden="true" data-season="%%SEASON%%">""" + FUJI_SVG + """</div>
</div></div>""").replace("%%SEASON%%", season_of(TODAY_M))

def _steps(a):
    return ('<ol class="jp-steps"><li><b>1</b>%s</li><li><b>2</b>Save its guide to your phone</li><li><b>3</b>Open it offline when you get there</li></ol>' % a)
STEPS_AIR = _steps("Pick where you land")
STEPS_ST = _steps("Pick your station")

def passes_html():
    cards = "".join(
        '<article class="jp-pass"><div class="jp-pass-main"><div class="jp-pass-top"><span>Arriving at</span></div>'
        '<div class="jp-pass-code">%s<small>✈</small></div><div class="jp-pass-name">%s</div><div class="jp-pass-serves">For %s</div>'
        '<p class="jp-pass-line">%s</p><button type="button" class="jp-pass-ask" data-q="%s">💬 Ask Packy about %s</button>'
        '<a class="jp-pass-read" href="/blog/%s">Full %s guide&nbsp;&rarr;</a></div>'
        '<span class="jp-stamp" title="Facts checked against official sources">確認<br>%s</span>'
        '<div class="jp-pass-stub"><small>GATE</small><a href="/%s-pocket?src=hub_japan" data-pass="%s" aria-label="Save the %s Pocket Guide to my phone">📲 Save to my phone</a><span class="jp-stub-note">Works offline<br>No app</span></div></article>'
        % (code, name, serves, line, q, name.replace(" Airport", ""), slug, name.replace(" Airport", ""), stamp_of(pk), pk, pk, name)
        for code, name, serves, line, pk, slug, q in PASSES)
    return ("""<section id="arriving" aria-labelledby="jpPassT"><div class="jp-pass-h"><span class="jp-kick"><span lang="ja">空港</span> · Airports</span><h2 id="jpPassT">Where are you landing?</h2>%s</div>
<div class="jp-passes">""" % STEPS_AIR + cards + """</div><p class="jp-esim-line">📶 Need data from the moment you land? <button type="button" class="jp-pass-ask" data-q="How do I get mobile data when I land in Japan? SIM, eSIM or pocket Wi-Fi?">💬 Ask Packy: SIM, eSIM or Wi-Fi?</button></p></section>""")

def _words():   # the cat's starter words, shared with the "Email me these words" email (api/_japan_words.js)
    src = open(os.path.join(ROOT, "api", "_japan_words.js"), encoding="utf-8").read()
    m = re.search(r"export const WORDS = (\[.*?\]);", src, re.S)
    if not m:
        die("api/_japan_words.js: WORDS list not found")
    w = json.loads(m.group(1))
    if len(w) < 4 or any(len(x) != 4 for x in w):
        die("api/_japan_words.js: each word needs [emoji, meaning, Japanese, romaji]")
    return json.dumps(w, ensure_ascii=False).replace("</", "<\\/")


def _lessons():   # Fuku's emailed lessons, for the "Hear Fuku say it" card (api/_japan_lessons.js)
    src = open(os.path.join(ROOT, "api", "_japan_lessons.js"), encoding="utf-8").read()
    m = re.search(r"export const LESSONS = (\{.*?\});\s*$", src, re.S)
    if not m:
        die("api/_japan_lessons.js: LESSONS object not found")
    ls = json.loads(m.group(1))
    if not ls or any(not x.get("title") or not x.get("phrases") or any(len(p) != 3 for p in x["phrases"]) for x in ls.values()):
        die("api/_japan_lessons.js: each lesson needs a title and phrases of [romaji, Japanese, meaning]")
    return json.dumps(ls, ensure_ascii=False).replace("</", "<\\/")


HERO_JS = """<script>
(function(){
function track(s,x){try{if(window.gtag)gtag('event','hub_japan',{event_category:'engagement',status:s,item:x||'',page_path:location.pathname});}catch(e){}}
var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
// Japan time, every 30 seconds
var ck=document.getElementById('jpClock');
function tick(){try{ck.textContent='🕗 '+new Date().toLocaleTimeString('en-GB',{timeZone:'Asia/Tokyo',hour:'2-digit',minute:'2-digit'})+' in Japan';}catch(e){}}
tick();setInterval(tick,30000);
// the season, from JNTO's weather and season pages (docs/research/japan-basics-sources.md, checked 24 Nov 2026)
var S=['❄️ Winter: powder snow in Hokkaido','❄️ Winter: powder snow in Hokkaido','🌸 Cherry blossoms move north, March to May','🌸 Cherry blossom season, moving north','🌸 Late blossoms up north; rainy season from May to June','☔ Rainy season in much of Japan','☀️ Hot and humid summer; peak travel to August','☀️ Hot summer; typhoons possible in August and September','🌀 Typhoons possible: check the forecast','🍁 Autumn leaves, from Hokkaido south','🍁 Autumn leaves, from Hokkaido south','❄️ Snow season up north; New Year closures late Dec'];
var m=+new Date().toLocaleString('en-US',{timeZone:'Asia/Tokyo',month:'numeric'});document.getElementById('jpSeason').textContent=S[(m||1)-1];
// the drawn scene follows the season too (?season=spring|summer|autumn|winter previews one)
var q=(location.search.match(/[?&]season=(spring|summer|autumn|winter)/)||[])[1];
var sn=q||(m>=3&&m<=5?'spring':m>=6&&m<=8?'summer':m>=9&&m<=11?'autumn':'winter');
[].forEach.call(document.querySelectorAll('.jp-scene'),function(sc){sc.setAttribute('data-season',sn);});document.body.setAttribute('data-season',sn);
// weather in Tokyo and Sapporo (/api/weather), kept for 30 minutes in this visit
var wx=document.getElementById('jpWx');
function showWx(d){if(d&&d.t!=null&&d.s!=null){wx.textContent='🌡️ Tokyo '+d.t+'° · Sapporo '+d.s+'°';wx.hidden=false;}}
var c=null;try{c=JSON.parse(sessionStorage.getItem('jp_wx')||'null');}catch(e){}
if(c&&Date.now()-c.at<1800000)showWx(c);else{
 var g=function(city){return fetch('/api/weather?city='+city).then(function(r){return r.json();}).then(function(j){return j&&j.success?Math.round(j.weather.temp):null;}).catch(function(){return null;});};
 Promise.all([g('Tokyo,JP'),g('Sapporo,JP')]).then(function(v){var d={t:v[0],s:v[1],at:Date.now()};showWx(d);try{sessionStorage.setItem('jp_wx',JSON.stringify(d));}catch(e){}});
}
// the board flips into place, letter by letter (not with reduced motion)
if(!still){var A='ABCDEFGHIJKLMNOPRSTUVWXYZ0123456789';[].forEach.call(document.querySelectorAll('.jp-board .f'),function(el,i){
  var v=el.getAttribute('data-v'),n=0,steps=8+(i%5)*2;
  var id=setInterval(function(){n++;if(n>=steps){el.textContent=v;clearInterval(id);return;}
    el.textContent=v.split('').map(function(ch,k){return /[A-Z0-9]/.test(ch)&&k>=n-3?A[(Math.random()*A.length)|0]:ch;}).join('');},55);});}
// Fuji keeps its place when the Pocket Guide tiles open under the hero text (owner, 18 Dec 2026): from 601px the scene's
// height is held at its size with the tiles closed, so the taller text column no longer stretches it down
(function(){var sc=document.querySelector('.jp-hero-top .jp-scene');if(!sc)return;
  function fix(){if(window.innerWidth<=600){sc.style.height='';sc.classList.remove('jp-fix');return;}
    var sp=document.getElementById('psSaveP');if(sp&&!sp.hidden)return;
    sc.classList.remove('jp-fix');sc.style.height='';sc.style.height=Math.round(sc.getBoundingClientRect().height)+'px';sc.classList.add('jp-fix');}
  fix();window.addEventListener('resize',fix);window.addEventListener('load',fix);})();
// Fuji drifts as the page scrolls, like a far-away mountain (not with reduced motion)
var fj=document.querySelector('.jp-scene .fuji');
if(fj&&!still){var tk=false;window.addEventListener('scroll',function(){if(tk)return;tk=true;requestAnimationFrame(function(){var y=Math.min(window.scrollY,700);fj.style.transform='translateY('+(y*0.08).toFixed(1)+'px) scale('+(1+y*0.00008).toFixed(4)+')';tk=false;});},{passive:true});}
// the lucky cat says Konnichiwa on hover (CSS) or tap
var cat=document.getElementById('jpCat');
// a tap or click also says it out loud with the phone's or computer's own voice (Japanese if the device has one).
// Only on a tap, never on hover: browsers block sound that starts without one, and surprise audio annoys people.
// a young, bright voice to match the cat: a female Japanese voice where the device has one (Apple Kyoko / O-Ren, Google
// 日本語, Microsoft Nanami / Haruka / Ayumi), pitched up; else a female English voice saying "Kon-nichi-wa"
var jaVoice=null,enVoice=null,FEM=/kyoko|o-?ren|nanami|haruka|ayumi|mayu|google 日本語|female|samantha|karen|moira|tessa|zira|aria|jenny|google uk english female/i,MALE=/otoya|hattori|ichiro|keita|daniel|alex|fred|david|guy|(^|[^e])male/i;
function best(list){var f=list.filter(function(x){return FEM.test(x.name)&&!MALE.test(x.name);});return f[0]||list.filter(function(x){return !MALE.test(x.name);})[0]||list[0]||null;}
function pickVoice(){try{var v=speechSynthesis.getVoices();jaVoice=best(v.filter(function(x){return /^ja(-|_|$)/i.test(x.lang);}));enVoice=best(v.filter(function(x){return /^en(-|_|$)/i.test(x.lang);}));}catch(e){}}
if('speechSynthesis' in window){pickVoice();try{speechSynthesis.addEventListener('voiceschanged',pickVoice);}catch(e){}}
var catU=null,catAt=0;
function sayHello(){try{if(!('speechSynthesis' in window))return;var now=Date.now();
  if(speechSynthesis.speaking&&now-catAt<3000)return;if(speechSynthesis.speaking||speechSynthesis.pending)speechSynthesis.cancel();
  try{speechSynthesis.resume();}catch(e){}if(!jaVoice&&!enVoice)pickVoice();
  var vo=jaVoice||enVoice;catU=new SpeechSynthesisUtterance(jaVoice||!vo?'こんにちは！':'Kon-nichi-wa!');if(vo){catU.voice=vo;catU.lang=vo.lang;}else catU.lang='ja-JP';
  catU.rate=1.05;catU.pitch=1.8;catU.volume=1;catAt=now;speechSynthesis.speak(catU);track('cat_voice');}catch(e){}}
// after the second Konnichiwa the cat offers a few Japanese words: a small card with 8 starter phrases (the same wording
// as the Pocket Guides' "Say it in Japanese" list), each with a play button, and a link to the Tokyo Pocket Guide for more.
// Offered once per visit; "Not now" is remembered for the visit too.
var WORDS=%%WORDS%%,LESSONS=%%LESSONS%%;
function sayJa(ja,ro){try{if(!('speechSynthesis' in window))return;if(speechSynthesis.speaking||speechSynthesis.pending)speechSynthesis.cancel();
  try{speechSynthesis.resume();}catch(e){}if(!jaVoice&&!enVoice)pickVoice();var vo=jaVoice||enVoice,u=new SpeechSynthesisUtterance(jaVoice||!vo?ja:ro);
  if(vo){u.voice=vo;u.lang=vo.lang;}else u.lang='ja-JP';u.rate=.9;u.pitch=1.3;speechSynthesis.speak(u);}catch(e){}}
var taps=0,offered=false,offer=null,words=null,lastFocus=null;try{offered=sessionStorage.getItem('jpWordsOffer')==='1';}catch(e){}
function esc(t){return String(t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
function closeWords(){if(!words)return;words.hidden=true;document.removeEventListener('keydown',wordsKey);if(lastFocus)try{lastFocus.focus();}catch(e){}}
function wordsKey(e){if(e.key==='Escape')closeWords();}
function openWords(){if(!words){words=document.createElement('div');words.className='jp-words';words.hidden=true;
  words.setAttribute('role','dialog');words.setAttribute('aria-modal','true');words.setAttribute('aria-labelledby','jpWordsT');
  words.innerHTML='<div class="jp-words-in"><button type="button" class="jp-words-x" aria-label="Close">✕</button>'+
   '<h3 id="jpWordsT">Fuku’s first Japanese words for you <span lang="ja">🇯🇵</span></h3><p class="jp-words-sub">Tap 🔊 to hear each one. A smile and a small bow go a long way.</p><ul>'+
   WORDS.map(function(w,i){return '<li><i aria-hidden="true">'+w[0]+'</i><div><b>'+esc(w[3])+'<span lang="ja">'+esc(w[2])+'</span></b><small>'+esc(w[1])+'</small></div><button type="button" data-w="'+i+'" aria-label="Play: '+esc(w[1])+'">🔊</button></li>';}).join('')+
   '</ul><div class="jp-words-mail"><button type="button" class="jp-words-mbtn"><svg class="jp-mail-ic" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><rect x="3" y="5.5" width="18" height="13" rx="2.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M4 7.5l8 6 8-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>Email me these words</button></div>'+
      '<p class="jp-words-note">The voice is your phone’s or computer’s own.</p></div>';
  document.body.appendChild(words);
  words.addEventListener('click',function(e){if(e.target===words||e.target.closest('.jp-words-x')){closeWords();return;}
   var b=e.target.closest('[data-w]');if(b){var w=WORDS[+b.getAttribute('data-w')];sayJa(w[2],w[3]);track('cat_word_play',w[3]);return;}
   if(e.target.closest('.jp-words-more'))track('cat_words_more');
   if(e.target.closest('.jp-words-mbtn'))mailForm();});}
 lastFocus=document.activeElement;words.hidden=false;document.addEventListener('keydown',wordsKey);try{words.querySelector('.jp-words-x').focus();}catch(e){}}
// "Email me these words": Packy's email (D58, extended to this card on 26 Nov): the address, then a separate yes for
// trip tips, then the trip month, exactly like "Email me this chat". The words themselves come from the server's own list.
function okMail(v){return /^[^@ ]+@[^@ ]+[.][^@ ]{2,}$/.test(v);}
function mailPost(b){return fetch('/api/email-chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)}).then(function(x){return x.json().then(function(d){return [x.ok,d];});});}
function mailForm(){var box=words.querySelector('.jp-words-mail'),known='';try{known=localStorage.getItem('packy_email')||'';}catch(e){}if(!okMail(known))known='';
 box.innerHTML='<form novalidate><b><svg class="jp-mail-ic" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><rect x="3" y="5.5" width="18" height="13" rx="2.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M4 7.5l8 6 8-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>Get these words by email</b><div class="r"><input type="email" autocomplete="email" inputmode="email" placeholder="Your email" aria-label="Your email" value="'+esc(known)+'"><button type="submit">Send</button></div>'+
  '<span class="f">Just these words, with a link to hear them again. <a href="/privacy-policy">Privacy</a></span></form>';
 track('cat_words_mail');var f=box.querySelector('form'),inp=f.querySelector('input'),btn=f.querySelector('button');try{inp.focus();}catch(e){}
 f.addEventListener('submit',function(e){e.preventDefault();var em=inp.value.trim();if(!okMail(em)){inp.focus();inp.style.borderColor='#E94560';return;}
  btn.disabled=true;btn.textContent='…';
  mailPost({kind:'words',email:em,tips:false,country:'japan'}).then(function(x){
   if(!x[0]||!x[1].ok){btn.disabled=false;btn.textContent='Send';var er=f.querySelector('.e')||f.appendChild(document.createElement('span'));er.className='e';er.textContent=(x[1]&&x[1].error)||'Sorry, that did not work.';track('cat_words_mail_error');return;}
   try{localStorage.setItem('packy_email',em);}catch(e){}track('cat_words_mail_sent');
   box.innerHTML='<b>✅ Sent to '+esc(em)+'</b><p>Want trip tips for Japan before you go?</p><div class="r2"><button type="button" class="y">Yes please</button><button type="button" class="n">No thanks</button></div>';
   box.querySelector('.n').addEventListener('click',function(){box.innerHTML='<b>✅ Sent to '+esc(em)+'</b><p>Check your inbox (and spam, just in case). Safe travels! 🇯🇵</p>'+waBtn();track('cat_words_tips_no');});
   box.querySelector('.y').addEventListener('click',function(){var d=new Date();d.setDate(1);var ch='';
    for(var i=0;i<8;i++){var v=d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2);ch+='<button type="button" data-m="'+v+'">'+d.toLocaleString('en',{month:'short'})+(d.getMonth()===0||i===0?' '+d.getFullYear():'')+'</button>';d.setMonth(d.getMonth()+1);}
    box.innerHTML='<b>Great! When is your trip?</b><div class="r2">'+ch+'<button type="button" data-m="">Not sure</button></div><span class="f">You can unsubscribe any time.</span>';
    [].forEach.call(box.querySelectorAll('[data-m]'),function(m){m.addEventListener('click',function(){[].forEach.call(box.querySelectorAll('[data-m]'),function(z){z.disabled=true;});
     mailPost({update:true,from:'words',email:em,tips:true,trip:m.getAttribute('data-m'),country:'japan'}).then(function(x){
      box.innerHTML=(x[0]&&x[1].ok?'<b>🎉 You’re on the list</b><p>We’ll send a few useful tips before your trip. Your words are in your inbox now.</p>':'<b>Your words are on their way</b><p>'+esc((x[1]&&x[1].error)||'We could not save the trip tips, sorry.')+'</p>')+waBtn();
      track(x[0]&&x[1].ok?'cat_words_tips_yes':'cat_words_tips_error');}).catch(function(){box.innerHTML='<b>Your words are on their way</b><p>We could not save the trip tips without a connection.</p>';});});});});
  }).catch(function(){btn.disabled=false;btn.textContent='Send';track('cat_words_mail_error');});});}
var lesson=null,sayM=/^([1-9])-([1-9])$/.exec((function(){try{return new URLSearchParams(location.search).get('say')||'';}catch(e){return '';}})());
function lessonKey(e){if(e.key==='Escape')closeLesson();}
function closeLesson(){if(!lesson)return;lesson.hidden=true;document.removeEventListener('keydown',lessonKey);}
function openLesson(n,hot){var L=LESSONS[n];if(!L)return;if(lesson)lesson.remove();
  lesson=document.createElement('div');lesson.className='jp-words jp-lesson';lesson.setAttribute('role','dialog');lesson.setAttribute('aria-modal','true');lesson.setAttribute('aria-labelledby','jpLessonT');
  lesson.innerHTML='<div class="jp-words-in"><button type="button" class="jp-words-x" aria-label="Close">✕</button>'+
   '<h3 id="jpLessonT">Fuku’s lesson '+n+': '+esc(L.title)+'</h3><p class="jp-words-sub">Tap 🔊 to hear each phrase, then say it back. Slowly is fine!</p><ul>'+
   L.phrases.map(function(p,i){return '<li'+(i===hot?' class="hot"':'')+'><i aria-hidden="true">'+(i+1)+'</i><div><b>'+esc(p[0])+'<span lang="ja">'+esc(p[1])+'</span></b><small>'+esc(p[2])+'</small></div><button type="button" data-p="'+i+'" aria-label="Play: '+esc(p[2])+'">🔊</button></li>';}).join('')+
   '</ul><div class="jp-words-mail"><button type="button" class="jp-words-mbtn jp-lesson-words">👋 Fuku’s 8 starter words</button></div>'+
   '<a class="jp-words-more" href="/japan-phrasebook?l='+n+'&amp;src=hub_lesson">📖 All of Fuku’s lessons in the Phrasebook · works offline</a>'+
   '<p class="jp-words-note">The voice is your phone’s or computer’s own.</p></div>';
  document.body.appendChild(lesson);
  lesson.addEventListener('click',function(e){if(e.target===lesson||e.target.closest('.jp-words-x')){closeLesson();return;}
   var b=e.target.closest('[data-p]');if(b){var p=L.phrases[+b.getAttribute('data-p')];var li=b.closest('li');[].forEach.call(lesson.querySelectorAll('li.hot'),function(x){if(x!==li)x.classList.remove('hot');});sayJa(p[1],p[0]);track('lesson_play',n+':'+p[0]);return;}
   if(e.target.closest('.jp-lesson-words')){closeLesson();openWords();track('lesson_words');return;}
   if(e.target.closest('.jp-words-more'))track('lesson_more');});
  document.addEventListener('keydown',lessonKey);
  var h=lesson.querySelector('li.hot');if(h)try{h.scrollIntoView({block:'nearest'});}catch(e){}
  try{lesson.querySelector('li.hot button, .jp-words-x').focus({preventScroll:true});}catch(e){}
  track('lesson_open',n+(hot>=0?'-'+(hot+1):''));}
function waBtn(){var t='🇯🇵 *Fuku’s first Japanese words for my trip*\\n\\n'+WORDS.slice(0,4).map(function(w){return '*'+w[3].replace(/[.。]$/,'')+'* · '+w[1];}).join('\\n')+'\\n\\n🔊 Hear them all, works offline:\\nhttps://www.packsmartapp.com/japan-phrasebook?l=0&src=wa_self';
 return '<a class="jp-wa" href="https://wa.me/?text='+encodeURIComponent(t)+'" target="_blank" rel="noopener">📲 Also send to my WhatsApp</a>';}
document.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('.jp-wa'))track('cat_words_wa');});
function hideOffer(){if(offer)offer.hidden=true;cat.classList.remove('offering');}
function showOffer(){if(offered)return;offered=true;try{sessionStorage.setItem('jpWordsOffer','1');}catch(e){}
 offer=document.createElement('div');offer.className='jp-cat-offer';offer.setAttribute('role','status');
 offer.innerHTML='Want a few <b>Japanese words</b> for your trip?<div><button type="button" class="y">Yes! 🎌</button><button type="button" class="n">Not now</button></div>';
 cat.parentNode.insertBefore(offer,cat.nextSibling);cat.classList.add('offering');track('cat_words_offer');
 offer.querySelector('.y').addEventListener('click',function(){hideOffer();track('cat_words_yes');openWords();});
 offer.querySelector('.n').addEventListener('click',function(){hideOffer();track('cat_words_no');});}
if(cat){var ct;cat.addEventListener('click',function(){cat.classList.add('on','heard');track('cat_hello');sayHello();clearTimeout(ct);
  taps++;if(taps>=2&&!offered){ct=setTimeout(function(){cat.classList.remove('on');showOffer();},1600);return;}
  ct=setTimeout(function(){cat.classList.remove('on');},2500);});
 if(location.hash==='#words'){offered=true;setTimeout(function(){openWords();track('cat_words_link');},400);}
 else if(sayM){offered=true;setTimeout(function(){openLesson(sayM[1],+sayM[2]-1);},400);}
 cat.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();cat.click();}});
 cat.addEventListener('mouseenter',function(){track('cat_hello');});
}
// the compact welcome band: slides in under the menu once the hero's Ask box has scrolled away, and the page scrolls
// underneath it (the full hero is taller than most screens, so it cannot stay at full size)
var mini=document.getElementById('jpMini'),askBox=document.getElementById('ask');
if(mini&&askBox){var mt=false;function syncMini(){mt=false;var on=askBox.getBoundingClientRect().bottom<80;if(on!==mini.classList.contains('on')){mini.classList.toggle('on',on);mini.setAttribute('aria-hidden',on?'false':'true');}}
 syncMini();window.addEventListener('scroll',function(){if(!mt){mt=true;requestAnimationFrame(syncMini);}},{passive:true});window.addEventListener('resize',syncMini);}
var mf=document.getElementById('jpMiniF');
if(mf)mf.addEventListener('submit',function(e){e.preventDefault();var i=document.getElementById('jpMiniQ'),t=(i.value||'').trim();if(t.length<5){i.focus();return;}track('mini_ask',t.slice(0,60));if(window.Packy){window.Packy.ask(t);i.value='';}});
// Fuji through the seasons: ‹ › cycle the drawn scene (hero, small band and falling petals); starts on the real season
var SEAS=[['spring','春','Spring'],['summer','夏','Summer'],['autumn','秋','Autumn'],['winter','冬','Winter']],sIx=0;
for(var si=0;si<4;si++)if(SEAS[si][0]===sn)sIx=si;
var sLbl=document.querySelector('.jp-s-lbl');
function showSeason(i,user){sIx=(i+4)%4;var k=SEAS[sIx][0];[].forEach.call(document.querySelectorAll('.jp-scene'),function(x){x.setAttribute('data-season',k);});document.body.setAttribute('data-season',k);
 if(sLbl)sLbl.innerHTML='<span lang="ja">'+SEAS[sIx][1]+'</span>'+SEAS[sIx][2]+(k===sn?' · now':'');if(user)track('season_view',k);}
if(sLbl){showSeason(sIx,false);document.querySelector('.jp-s-prev').addEventListener('click',function(){showSeason(sIx-1,true);});document.querySelector('.jp-s-next').addEventListener('click',function(){showSeason(sIx+1,true);});}
// Packy: the hello bubble and "Ask Packy about ..." on each boarding pass
function packy(q){if(window.Packy){if(q)window.Packy.ask(q);else window.Packy.open();}else{var a=document.getElementById('ask');if(a)a.scrollIntoView({behavior:'smooth'});}}
var hl=document.getElementById('jpHello');if(hl)hl.addEventListener('click',function(){track('hero_packy');var i=document.getElementById('askQ');if(i){i.scrollIntoView({behavior:still?'auto':'smooth',block:'center'});i.focus({preventScroll:true});}else packy('');});
// one listener for the whole page, so the station tickets further down (built after this script) work too
document.addEventListener('click',function(e){var t=e.target.closest&&e.target.closest('.jp-pass-ask,[data-pass]');if(!t)return;if(t.classList.contains('jp-pass-ask')){var q=t.getAttribute('data-q');track(t.closest('.jp-tk')?'ticket_packy':'pass_packy',q);packy(q);}else track(t.closest('.jp-tk')?'ticket_tap':'pass_tap',t.getAttribute('data-pass'));});
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-board]');if(a)track('board_tap',a.getAttribute('data-board'));});
})();
</script>"""
HERO_JS = HERO_JS.replace("%%WORDS%%", _words()).replace("%%LESSONS%%", _lessons())



# ---- Japan backdrop for wide screens (25 Nov 2026): washi-paper colour with a faint seigaiha (wave) pattern, sakura
# branches reaching in from both sides and a few drifting petals. Drawn here as vectors (no photos, no downloads); shown
# only where the page has empty sides (1200px and wider), and the petals stay still for people who prefer less motion.
_FLOWER = ('<g id="sk-f"><g fill="#FFC9D6" stroke="#F49AB0" stroke-width=".8">'
           + "".join('<path transform="rotate(%d)" d="M0 0C-5-4-6-12-2-15L0-13 2-15C6-12 5-4 0 0Z"/>' % a for a in (0, 72, 144, 216, 288))
           + '</g><circle r="2.6" fill="#E94560"/><g fill="#C2185B">'
           + "".join('<circle cx="%.1f" cy="%.1f" r=".9"/>' % (4.2 * __import__("math").cos(__import__("math").radians(a)), 4.2 * __import__("math").sin(__import__("math").radians(a))) for a in range(0, 360, 60))
           + '</g></g><g id="sk-b"><ellipse rx="3.4" ry="5" fill="#F7A8BC"/><path d="M0 4v4" stroke="#7a4b3a" stroke-width="1.2"/></g>')
_BLOOMS = [(150, 92, 1.5, 10), (118, 150, 1.2, 40), (205, 150, 1.4, 70), (92, 214, 1.1, 15), (178, 236, 1.6, 50), (232, 268, 1.1, 5),
           (60, 300, 1.3, 30), (140, 330, 1.2, 80), (210, 360, 1.5, 20), (96, 420, 1.0, 60), (168, 462, 1.3, 35), (62, 520, 1.2, 0),
           (122, 560, 1.4, 45), (40, 612, 1.0, 25), (100, 660, 1.2, 65), (250, 210, 1.0, 12), (30, 400, 1.1, 55)]
_BUDS = [(176, 112, 20), (230, 190, -30), (70, 250, 40), (190, 300, -10), (40, 470, 30), (150, 520, -25), (78, 600, 15)]
SAKURA_SVG = ('<svg viewBox="0 0 300 720" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" focusable="false"><defs>' + _FLOWER + '</defs>'
    '<g fill="none" stroke="#6B4235" stroke-linecap="round">'
    '<path d="M-20 700C30 610 20 540 60 470S150 360 140 300 190 190 160 90" stroke-width="13"/>'
    '<path d="M60 470C100 450 150 470 175 462" stroke-width="6"/><path d="M95 380C60 350 40 320 60 300" stroke-width="6"/>'
    '<path d="M150 330C185 320 205 340 210 360" stroke-width="5"/><path d="M145 250C180 240 220 250 232 268" stroke-width="6"/>'
    '<path d="M150 190C140 160 120 150 118 150" stroke-width="5"/><path d="M155 150C180 140 200 145 205 150" stroke-width="5"/>'
    '<path d="M40 560C70 560 110 555 122 560" stroke-width="6"/><path d="M30 640C55 650 85 655 100 660" stroke-width="5"/>'
    '<path d="M70 250C80 230 88 220 92 214" stroke-width="4"/><path d="M178 236C190 230 230 210 250 210" stroke-width="3"/></g>'
    + "".join('<use href="#sk-f" transform="translate(%d %d) scale(%.1f) rotate(%d)"/>' % b for b in _BLOOMS)
    + "".join('<use href="#sk-b" transform="translate(%d %d) rotate(%d)"/>' % b for b in _BUDS)
    + '</svg>')
_PETAL = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 2C4 6 3 13 10 18 17 13 16 6 10 2Z" fill="#FFC1D1" stroke="#F49AB0" stroke-width=".8"/></svg>'
SAKURA_BG = ('<div class="jp-bg" aria-hidden="true"><div class="jp-bg-l">' + SAKURA_SVG + '</div><div class="jp-bg-r">' + SAKURA_SVG + '</div>'
             + "".join('<i class="jp-petal" style="left:%s;animation-delay:%ss;animation-duration:%ss">%s</i>' % (l, d, t, _PETAL)
                       for l, d, t in (("4%", 0, 16), ("9%", 6, 19), ("14%", 11, 15), ("85%", 3, 18), ("90%", 9, 16), ("95%", 14, 20), ("2%", 17, 21), ("97%", 7, 17)))
             + '</div>')
SEIGAIHA = ("url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='80' height='40' viewBox='0 0 80 40'%3E"
            "%3Cg fill='none' stroke='%2300C9A7' stroke-width='1.1' opacity='.16'%3E"
            "%3Cpath d='M0 40a20 20 0 0 1 40 0M8 40a12 12 0 0 1 24 0M16 40a4 4 0 0 1 8 0'/%3E"
            "%3Cpath d='M40 40a20 20 0 0 1 40 0M48 40a12 12 0 0 1 24 0M56 40a4 4 0 0 1 8 0'/%3E"
            "%3Cpath d='M-20 20a20 20 0 0 1 40 0M-12 20a12 12 0 0 1 24 0M-4 20a4 4 0 0 1 8 0'/%3E"
            "%3Cpath d='M20 20a20 20 0 0 1 40 0M28 20a12 12 0 0 1 24 0M36 20a4 4 0 0 1 8 0'/%3E"
            "%3Cpath d='M60 20a20 20 0 0 1 40 0M68 20a12 12 0 0 1 24 0M76 20a4 4 0 0 1 8 0'/%3E%3C/g%3E%3C/svg%3E\")")
HERO_CSS += """
:root{--bg:#FDF0F2;--pw:900px}
html,body{overflow-x:clip}
.jp-bg{display:none}
/* big screens: the hero photo runs edge to edge, and from 1500px the page itself is wider (4 boarding passes in a row,
   guide cards 3 across), so the space is used for content first and decoration second */
@media (min-width:1000px){
 .jp-hero h1{font-size:4.2rem}
}
@media (min-width:1500px){
 :root{--pw:1320px}
 .page-wrapper{max-width:1320px}
 .jp-passes{grid-template-columns:repeat(4,1fr)}
 .jp-pass{flex-direction:column}
 .jp-pass-stub{width:auto;flex-direction:row;align-items:center;padding:10px 12px;border-left:0;border-top:2px dashed rgba(255,255,255,.7)}
 .jp-pass-stub small{display:none}.jp-pass-stub a{flex:1}
 .jp-pass-stub:before,.jp-pass-stub:after{display:none}
 .jp-stamp{right:14px}
 .blog-grid{grid-template-columns:repeat(3,1fr)}
 .jp-ask{max-width:1000px}
}
@media (min-width:1200px){
 body{background:#FDF0F2 """ + SEIGAIHA + """ fixed}
 .jp-bg{display:block;position:fixed;inset:0;pointer-events:none;z-index:0;overflow:hidden}
 .page-wrapper{position:relative;z-index:1}
 .jp-bg-l,.jp-bg-r{position:absolute;opacity:.95}
 .jp-bg-l{left:-10px;top:60px;width:min(520px,calc((100vw - var(--pw))/2 + 40px))}
 .jp-bg-r{right:-10px;top:auto;bottom:-60px;transform:scaleX(-1);width:min(420px,calc((100vw - var(--pw))/2 + 20px))}
 .jp-bg svg{width:100%;height:auto;display:block}
 .jp-petal{position:absolute;top:-30px;width:16px;height:16px;animation:jpFall linear infinite;opacity:.85}
 .jp-petal svg{width:100%;height:100%;display:block}
}
@keyframes jpFall{0%{transform:translate(0,0) rotate(0)}25%{transform:translate(30px,25vh) rotate(90deg)}50%{transform:translate(-10px,50vh) rotate(200deg)}75%{transform:translate(25px,75vh) rotate(290deg)}100%{transform:translate(0,110vh) rotate(380deg)}}
@media (prefers-reduced-motion:reduce){.jp-petal{display:none!important}.jp-scene .cl,.jp-scene .ff{animation:none}}
"""

# ---- lower half (25 Nov 2026): compact "Plan your trip" cards and station-sign cards. The airport cards are gone:
# the boarding passes at the top (id="arriving") link each airport guide and Pocket Guide.
def card_data(src, slug, where):
    m = re.search(r'<a href="/blog/%s" class="blog-card"[^>]*>(.*?)</a>' % re.escape(slug), src, re.S)
    if not m:
        die("card for %s not found on %s" % (slug, where))
    c = m.group(1)
    img = re.search(r'<img class="blog-card-img" src="([^"]+)" alt="([^"]*)"', c)
    meta = re.search(r'<span class="meta">([^<]*)</span>', c)
    return {"url": "/blog/" + slug, "title": re.search(r"<h2>(.*?)</h2>", c, re.S).group(1).strip(),
            "desc": re.search(r"<p>(.*?)</p>", c, re.S).group(1).strip(), "img": img.group(1) if img else "",
            "alt": img.group(2) if img else "", "read": meta.group(1).split("&middot;")[-1].strip() if meta else ""}

def short_title(t):   # "Kyoto Travel Guide 2026: Private Guide, ..." -> ("Kyoto Travel Guide", "Private Guide, ...")
    a, _, b = t.partition(":")
    return re.sub(r"\s*20\d\d\b", "", a).strip(), b.strip()

def stamp_of(key):  # '19 NOV<br>2026' for the 確認 stamp
    d = checked_on(key).split()
    return '%s %s<br>%s' % (d[0], d[1][:3].upper(), d[2])

def checked_on(key):  # the date the Pocket Guide's facts were last checked, read from the guide itself
    pg = open(os.path.join(ROOT, "public", key + "-pocket.html"), encoding="utf-8").read()
    ds = re.findall(r"[Cc]hecked (?:on )?(\d{1,2} [A-Z][a-z]+ 20\d\d)", pg)
    if not ds:
        die("no checked date in %s-pocket.html" % key)
    return max(set(ds), key=ds.count)

# The trip cost calculator, our own key tool, as the first thing under "Plan your trip" (owner, 29 Nov 2026: it must
# stand out; the old Step 2 to Plan My Trip is dropped from the hub). The sample figure is labelled as an example.
BUDGET_CTA = _bud_html("hub_budget", ' data-board="budget_calc"')

MORE = [   # icon, question, link text, url, data-board
    ("🗓️", "Ten days or two weeks?", "Japan itinerary for 10 and 14 days, and the JR Pass sum", "/blog/japan-itinerary-10-14-days?src=hub_plan", "itin14"),
    # B360's Tokyo stays tile moved to the "Where to stay and eat" block after Plan (w223, B371, 18 Dec 2026)
    ("🏠", "Moving to Japan or staying a few months?", "Cost of living in Japan, from official figures", "/blog/cost-of-living-japan?src=hub_plan", "living"),
    ("🙇", "First time in Japan?", "Japanese etiquette, and the rules that carry fines", "/blog/japan-etiquette?src=hub_plan", "etiquette"),
    ("♨️", "First time in an onsen?", "How to bathe, tattoos, and the onsen towns we cover", "/blog/japan-onsen-guide?src=hub_plan", "onsen"),
    ("🌸", "Coming for the cherry blossoms?", "When they bloom in 14 cities, and where to go in 2027", "/blog/japan-cherry-blossoms-2027?src=hub_plan", "sakura"),
]
MORE_U = {b: u for _i, _q, _t, u, b in MORE}


_P = '<path d="M12 12C9.6 9.4 9.6 6.2 12 3.6 14.4 6.2 14.4 9.4 12 12Z"/>'
MORE_ICONS = {   # line icons (owner, 7 Dec 2026: the emoji looked dated), drawn in the tile's green
    "itin14": '<circle cx="6" cy="18" r="2.2"/><circle cx="18" cy="6" r="2.2"/><path d="M8.2 18H15a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h6.8"/>',
    "stays_tokyo": '<path d="M4 20V8l6-3v15"/><path d="M10 20V4h10v16"/><path d="M13 8h1M17 8h0.01M13 12h1M17 12h0.01M13 16h1M17 16h0.01"/><path d="M3 20h18"/>',
    "stays_hakuba": '<path d="M2 19 9 7l4 6 3-4 6 10z"/><path d="M7.2 10.1 9 11.5l1.6-1.8M14.4 11.3l1.6 1.2 1.2-1.1"/>',
    "living": '<path d="M4 11.5 12 5l8 6.5"/><path d="M6 10v9.5h12V10"/><path d="M10 19.5V14h4v5.5"/>',
    "etiquette": '<path d="M3 5.5c4 1.4 14 1.4 18 0"/><path d="M5 9.5h14"/><path d="M7 7v13M17 7v13M12 7v2.5"/>',
    "onsen": '<path d="M3 15h18"/><path d="M4.5 15c.6 3 3.6 5 7.5 5s6.9-2 7.5-5"/><path d="M8 11.5c-1.2-1.6 1.2-2.6 0-4.5M12 11.5c-1.2-1.6 1.2-2.6 0-4.5M16 11.5c-1.2-1.6 1.2-2.6 0-4.5"/>',
    "sakura": "".join('<g transform="rotate(%d 12 12)">%s</g>' % (a, _P) for a in (0, 72, 144, 216, 288)) + '<circle cx="12" cy="12" r="1.2"/>',
}


import hero_scene as _hs


def mc_scene(kind):
    """A hero_scene drawing cut to fill a card's picture box (slice, not meet; the shared CSS left out)."""
    out = _hs.scene(kind)
    if not out.startswith(_hs.CSS):
        die("hero_scene.scene(%s) no longer starts with its CSS" % kind)
    out = out[len(_hs.CSS):]
    if out.count('preserveAspectRatio="xMidYMax meet"') != 1:
        die("hero_scene %s: foreground svg not found once" % kind)
    return out.replace('preserveAspectRatio="xMidYMax meet"', 'preserveAspectRatio="xMidYMax slice"')


def mc_card(cid, jp, title, pic, links, note=""):
    """One of the four picture cards in "More to plan" (B372); w223 builds the stay and eat cards with the same markup."""
    return ('<div class="jp-mc" id="%s"><div class="jp-mc-pic" aria-hidden="true">%s<span class="jp-mc-jp" lang="ja">%s</span></div>'
            '<div class="jp-mc-b"><h3>%s</h3><ul>%s</ul>%s</div></div>' % (cid, pic, jp, title, links, note))


def mc_link(href, text, board=""):
    return '<li><a href="%s"%s>%s&nbsp;<i>&rarr;</i></a></li>' % (href, ' data-board="%s"' % board if board else "", text)


def more_html():
    # B372 (18 Dec 2026, owner: "put all these together in a box, and all 4 images"): the five "More to plan" tiles, the
    # "By season" line and w223's stay and eat cards as one box of four picture cards: more about Japan, where to stay,
    # where to eat, when to visit and what to pack. Same links, src and data-board as before; w223 fills its slot.
    know = mc_card("know", "文化", "More about Japan", mc_scene("genkan"),
                   mc_link(MORE_U["etiquette"], "Japanese etiquette, and the rules that carry fines", "etiquette")
                   + mc_link(MORE_U["onsen"], "How to bathe in an onsen, and tattoos", "onsen")
                   + mc_link(MORE_U["living"], "Cost of living in Japan, from official figures", "living"))
    when = mc_card("when", "季節", "When to visit and what to pack", mc_scene("sakura-river"),
                   "".join(mc_link(u, t) for u, t in SEASONS)
                   + mc_link(MORE_U["sakura"], "Cherry blossoms 2027: when they bloom in 14 cities", "sakura")
                   + mc_link(MORE_U["itin14"], "10 or 14 days, and is a JR Pass worth it?", "itin14"))
    return ('<div class="jp-more"><p class="jp-more-h">More to plan</p><div class="jp-mc-g">' + know
            + '<!--ps-stays2-slot-->' + when + '</div></div>\n<!--jp-more:end-->')


def plan_html():
    out = []
    for slug in PLAN:
        d = card_data(blog, slug, "blog.html")
        t, sub = short_title(d["title"])
        out.append('<a class="jp-plan" href="%s"><img src="%s" alt="%s" loading="lazy" width="680" height="340">'
                   '<span class="jp-plan-b"><b>%s</b><small>%s</small><i>%s &rarr;</i></span></a>' % (d["url"], d["img"], d["alt"], t, sub, d["read"]))
    return ('<section class="jp-sec" id="plan" aria-labelledby="jpPlanT"><div class="jp-sec-h"><span class="jp-kick"><span lang="ja">旅の計画</span> · Plan</span><h2 id="jpPlanT">Plan your trip</h2>'
            '<p>Visas, seasons, budget, packing and a 7-day route.</p></div>' + BUDGET_CTA + '<div class="jp-plans">' + "".join(out) + '</div>'
            # "More to plan" (owner, 7 Dec 2026): the five quiet lines that grew under the Plan cards (w141, w108, w115, w147,
            # w156) as one strip of small tiles, same links, src and data-board; a new one is a new MORE entry
            + more_html() + "\n"
            '</section>')

KANJI = {"tokyo": "東京", "shinjuku": "新宿", "ueno": "上野", "kyoto": "京都", "osaka": "新大阪・大阪", "sapporo": "札幌", "hiroshima": "広島", "hakata": "博多", "kanazawa": "金沢", "takayama": "高山", "nagoya": "名古屋", "shibuya": "渋谷"}
def stations_html():
    """The 12 station Pocket Guides as compact tiles (owner, 7 Dec 2026: the hub had grown long; the day trips that
    sat under each station card moved to the "Day trips and places" browser). Hiroshima and Hakata are here too.
    Same links, ?src=hub_japan and data-pass as the old tickets, so GA4 ticket_tap and ticket_packy are unchanged."""
    pk = {g["key"]: g for g in json.load(open(os.path.join(ROOT, "tools", "pocket_guides.json"), encoding="utf-8"))["guides"]}
    out = []
    for slug in STATIONS:
        key = slug.replace("-station-guide", "")
        g = pk[key]
        short = g["name"].replace(" Station", "").replace(" and Umeda", "")
        out.append('<article class="jp-st jp-tk"><span class="jp-st-k" lang="ja">%s</span>'
                   '<a class="jp-st-n" href="/blog/%s">%s</a><div class="jp-st-mid"><small class="jp-st-in">In %s</small>'
                   '<span class="jp-st-chk" title="Facts checked against official sources"><span lang="ja">確認</span> %s</span></div><p class="jp-st-l">%s</p>'
                   '<div class="jp-st-a"><a class="jp-st-save" href="/%s-pocket?src=hub_japan" data-pass="%s" aria-label="Save the %s Pocket Guide to my phone">📲 Save<span class="jp-st-sv"> to my phone</span></a>'
                   '<button type="button" class="jp-pass-ask" data-q="What should I know about %s?" aria-label="Ask Packy about %s">💬 Ask</button></div></article>'
                   % (KANJI[key], slug, g["name"], g["stop"], stamp_of(key).replace("<br>", " "), g["blurb"], key, key, g["name"], g["name"], short))
    return ('<section class="jp-sec" id="stations" aria-labelledby="jpStT"><div class="jp-sec-h"><span class="jp-kick"><span lang="ja">駅</span> · Stations</span>'
            '<h2 id="jpStT">Find your way in the big stations</h2>'
            + STEPS_ST + '</div>'
            '<div class="jp-sts">' + "".join(out) + '</div>'
            '<p class="jp-st-note">Each one is a Pocket Guide: exits, lockers, ATMs, platforms and first and last trains. Works offline, no app. Tap a name for the full guide.</p></section>')

# Beyond the Golden Route (owner, 30 Nov 2026): places past Tokyo, Kyoto and Osaka, going west. Miyajima first (the first
# guide built from the Keyword Planner research); later the same day (owner) Hiroshima and Hakata moved here from the
# stations section, and Beppu (w100, an article without a Pocket Guide) was added. Same ticket card as the stations; a
# line under it adds Miyajima or Fukuoka nights to the trip cost calculator.
BEYOND_ST = {"hiroshima", "hakata"}
# (kind, key, kanji, serves, article slug, article label, Packy question)
BEYOND = [("station", "hiroshima", "広島", "", "hiroshima-station-guide", "Hiroshima Station", "How do I get from Hiroshima Station to the Atomic Bomb Dome?"),
          ("article", "peace", "平和記念公園", "In Hiroshima, by tram from the station", "hiroshima-peace-park", "Peace Memorial Park", "How much is the Hiroshima Peace Memorial Museum?"),
          ("ferry", "miyajima", "宮島", "Near Hiroshima", "hiroshima-to-miyajima", "Hiroshima to Miyajima", "How do I get from Hiroshima to Miyajima?"),
          ("station", "hakata", "博多", "", "hakata-station-guide", "Hakata Station", "How do I get from Fukuoka Airport to Hakata Station?"),
          ("article", "yatai", "屋台", "In Fukuoka, by subway from Hakata", "fukuoka-yatai", "Fukuoka yatai", "How do I know which yatai are open tonight?"),
          ("article", "dazaifu", "太宰府", "From Hakata, about 40 min by bus", "dazaifu", "Dazaifu Day Trip", "How do I get from Hakata to Dazaifu?"),
          ("article", "kumamoto", "熊本", "From Hakata, about 33 min by Shinkansen", "kumamoto", "Kumamoto Day Trip", "Is Kumamoto Castle open?"),   # 2 Dec 2026 (w114)
          ("article", "nagasaki", "長崎", "From Hakata, about 1 h 25 by train", "nagasaki-day-trip", "Nagasaki Day Trip", "How do I get from Fukuoka to Nagasaki?"),
          ("onsen", "beppu", "別府", "From Hakata, about 2 hours by train", "beppu-hells", "Beppu Hells", "How do I get from Beppu Station to the hells?"),
          ("article", "okinawa", "沖縄", "By air, to Naha", "okinawa-guide", "Okinawa travel guide", "Can I visit Shuri Castle now?")]   # 5 Dec 2026 (w161)
# articles without a Pocket Guide: no checked date to read from a guide, so the article's own check date
ARTICLE_CARDS = {"peace": {"name": "Peace Memorial Park", "blurb": "The museum and its WEB-ticket hours, the Atomic Bomb Dome, the memorials and the free guided walks.",
                           "checked": "30 NOV<br>2026", "top": "入場券</span> · Museum ticket", "stub": "平和</span> · PEACE", "note": "Museum, Dome<br>Memorials, walks", "ask": "the park"},
                 "yatai": {"name": "Fukuoka yatai", "blurb": "The food stalls: where they are, when they open, what to order and how to sit, order and pay.",
                           "checked": "30 NOV<br>2026", "top": "食券</span> · Meal ticket", "stub": "屋台</span> · STALLS", "note": "Areas, hours<br>Order, pay", "ask": "yatai"},
                 "beppu": {"name": "Beppu Hells", "blurb": "Seven hot springs too hot to bathe in, one ticket for all of them, and the buses from Beppu Station.",
                           "checked": "30 NOV<br>2026", "top": "入場券</span> · Entry ticket", "stub": "温泉</span> · ONSEN", "note": "Tickets, buses<br>Train from Hakata", "ask": "Beppu"},
                 "goldengai": {"name": "Golden Gai and Omoide Yokocho", "blurb": "Shinjuku's tiny bar alleys and the yakitori lane by the West Exit: when they open, cover charges, cash, photos and touts.",
                              "checked": "1 DEC<br>2026", "top": "夜</span> · Night out", "stub": "横丁</span> · ALLEYS", "note": "Bars, skewers<br>Rules, cash", "ask": "Golden Gai"},
                 "shirakawago": {"name": "Shirakawa-go", "blurb": "The thatched gassho village: the buses from Kanazawa and Takayama (book ahead), the village's rules, what to see and the 2027 light-up.",
                                 "checked": "1 DEC<br>2026", "top": "乗車券</span> · Bus ticket", "stub": "合掌造り</span> · GASSHO", "note": "Buses, rules<br>Light-up", "ask": "Shirakawa-go"},
                 "hakone": {"name": "Hakone day trip", "blurb": "The Romancecar or Shinkansen from Tokyo, the Freepass in plain words, the loop step by step, this winter's ropeway closures and luggage.",
                            "checked": "4 DEC<br>2026", "top": "乗車券</span> · Day-trip ticket", "stub": "箱根</span> · HAKONE", "note": "Trains, loop<br>Ropeway", "ask": "Hakone"},
                 "nara": {"name": "Nara day trip", "blurb": "Kintetsu or JR from Kyoto and Osaka, the official deer rules, Todai-ji, Kasuga Taisha, Naramachi, luggage and the winter deer calling.",
                          "checked": "4 DEC<br>2026", "top": "乗車券</span> · Day-trip ticket", "stub": "鹿</span> · DEER", "note": "Trains, deer<br>Temples", "ask": "Nara"},
                 # Fushimi Inari and Arashiyama (w157, 5 Dec 2026)
                 "inari": {"name": "Fushimi Inari and Arashiyama", "blurb": "Both in one day from Kyoto Station: the torii walk up Mt Inari, the Bamboo Grove and Tenryu-ji, the trains between them, the last trains back and what runs this winter.",
                           "checked": "5 DEC<br>2026", "top": "乗車券</span> · Day-trip ticket", "stub": "鳥居</span> · TORII", "note": "Trains, torii<br>Bamboo", "ask": "Fushimi Inari"},
                 # Asakusa and Senso-ji (w158, 5 Dec 2026)
                 "asakusa": {"name": "Asakusa and Senso-ji", "blurb": "Tokyo's oldest temple: the hours and evening lights, which of the four stations and exits, the Hagoita Market and New Year, the free terrace and the river walk to TOKYO SKYTREE.",
                             "checked": "5 DEC<br>2026", "top": "参拝券</span> · Temple visit", "stub": "雷門</span> · GATE", "note": "Hours, exits<br>Winter events", "ask": "Senso-ji"},
                 # Kinosaki Onsen (w148, 5 Dec 2026)
                 "kinosaki": {"name": "Kinosaki Onsen", "blurb": "The onsen town in northern Hyogo: the direct trains from Kyoto and Osaka, the six public baths that allow tattoos, their hours, yukata and winter.",
                              "checked": "5 DEC<br>2026", "top": "乗車券</span> · Train ticket", "stub": "外湯</span> · SOTOYU", "note": "Trains, baths<br>Tattoos OK", "ask": "Kinosaki Onsen"},
                 # Arima Onsen (w149, 5 Dec 2026)
                 "arima": {"name": "Arima Onsen", "blurb": "Kobe's hot spring town: trains and buses from Osaka, Kyoto and Kobe, Kin no Yu and Gin no Yu (tattoo-friendly), their hours, the ropeway and winter.",
                           "checked": "5 DEC<br>2026", "top": "乗車券</span> · Bus ticket", "stub": "金泉</span> · KINSEN", "note": "Buses, baths<br>Tattoos OK", "ask": "Arima Onsen"},
                 # Matsumoto Castle (w150, 5 Dec 2026)
                 "matsumoto": {"name": "Matsumoto Castle", "blurb": "The black castle under the Alps: the Azusa from Shinjuku and the Shinano from Nagoya, the timed tickets, the climb inside, the old town and the winter light show.",
                               "checked": "5 DEC<br>2026", "top": "乗車券</span> · Train ticket", "stub": "松本城</span> · CASTLE", "note": "Trains, tickets<br>Light show", "ask": "Matsumoto Castle"},
                 # Kamakura (w151, 5 Dec 2026)
                 "kamakura": {"name": "Kamakura day trip", "blurb": "The Great Buddha, Hasedera and the Zen temples an hour from Tokyo: the JR times there and back, the Enoden, the manners rules and New Year.",
                              "checked": "5 DEC<br>2026", "top": "乗車券</span> · Train ticket", "stub": "大仏</span> · DAIBUTSU", "note": "Trains, Enoden<br>Hours, manners", "ask": "Kamakura"},
                 # Nikko (w152, 5 Dec 2026)
                 "nikko": {"name": "Nikko day trip", "blurb": "Toshogu, Rinnoji and the Shinkyo bridge about two hours from Tokyo: the Tobu and JR times there and back, the passes, the loop bus and the winter hours.",
                           "checked": "5 DEC<br>2026", "top": "乗車券</span> · Train ticket", "stub": "東照宮</span> · TOSHOGU", "note": "Trains, passes<br>Winter hours", "ask": "Nikko"},
                 # Sapporo Snow Festival (w154, 5 Dec 2026)
                 # Okinawa (w161, 5 Dec 2026): at the end of Beyond the Golden Route
                 "okinawa": {"name": "Okinawa travel guide", "blurb": "Okinawa this winter and spring: Yui Rail from Naha Airport and which IC cards work, the buses to Churaumi, Shuri Castle's rebuilt Seiden, the Kerama ferries and the whales.",
                             "checked": "5 DEC<br>2026", "top": "航空券</span> · Air ticket", "stub": "沖縄</span> · OKINAWA", "note": "Monorail, buses<br>Ferries", "ask": "Okinawa"},
                 # Hakodate (w160, 5 Dec 2026)
                 "hakodate": {"name": "Hakodate travel guide", "blurb": "Hakodate this winter and spring: the trains from Sapporo and Tokyo and the last ones out, Mt Hakodate by ropeway, Christmas Fantasy, Winter Lights, Goryokaku and the Morning Market.",
                              "checked": "5 DEC<br>2026", "top": "乗車券</span> · Train ticket", "stub": "函館</span> · HAKODATE", "note": "Trains, ropeway<br>Winter", "ask": "Hakodate"},
                 # Otaru day trip (w159, 5 Dec 2026)
                 "otaru": {"name": "Otaru day trip", "blurb": "The port town 35 minutes from Sapporo: the trains and the last train back, the canal's gas lamps, the cruise in winter, the Snow Light Path 2027, Tenguyama and Yoichi.",
                           "checked": "5 DEC<br>2026", "top": "乗車券</span> · Day-trip ticket", "stub": "運河</span> · CANAL", "note": "Trains, canal<br>Winter", "ask": "Otaru"},
                 "snowfes": {"name": "Sapporo Snow Festival 2027", "blurb": "Odori, Susukino and Tsudome, 4 to 11 February 2027: the lighting hours, the subway and the shuttle, what to wear and how to walk on ice.",
                             "checked": "5 DEC<br>2026", "top": "雪まつり</span> · Festival", "stub": "札幌</span> · SAPPORO", "note": "Free entry<br>Hours, shuttle", "ask": "the festival"},
                 # Himeji Castle (w155, 5 Dec 2026)
                 "himeji": {"name": "Himeji Castle day trip", "blurb": "The white castle west of Kobe: trains from Osaka, Kyoto and Kobe, the timed tickets, opening hours, shoes off and the stairs, Koko-en and Mt Shosha.",
                            "checked": "5 DEC<br>2026", "top": "乗車券</span> · Train ticket", "stub": "姫路城</span> · CASTLE", "note": "Trains, tickets<br>Hours", "ask": "Himeji Castle"},
                 # Kamikochi (w153, 5 Dec 2026)
                 "kamikochi": {"name": "Kamikochi in spring", "blurb": "The Alps valley that opens each April: the usual opening dates, no cars, the booked bus from Matsumoto, the shuttle from Takayama, the walks and the bears.",
                               "checked": "5 DEC<br>2026", "top": "乗車券</span> · Bus ticket", "stub": "上高地</span> · KAMIKOCHI", "note": "Buses, walks<br>Opening dates", "ask": "Kamikochi"},
                 "dinosaur": {"name": "Fukui Dinosaur Museum", "blurb": "The museum's timed tickets, the Shinkansen to Fukui, Echizen Railway and the bus from Katsuyama, the winter closed days, and Eiheiji and Tojinbo.",
                              "checked": "2 DEC<br>2026", "top": "入館券</span> · Timed ticket", "stub": "恐竜</span> · DINOSAURS", "note": "Tickets, trains<br>Winter days", "ask": "the museum"},
                 "alpine": {"name": "Tateyama Kurobe Alpine Route", "blurb": "Across the North Japan Alps from Toyama to Nagano by train, cable car, bus and ropeway: the 2027 season, the snow walls at Murodo, timed boarding and luggage forwarding.",
                            "checked": "2 DEC<br>2026", "top": "乗車券</span> · Route ticket", "stub": "雪の大谷</span> · SNOW WALLS", "note": "Season, booking<br>Both ends", "ask": "the Alpine Route"},
                 "hakuba": {"name": "Hakuba", "blurb": "The ski valley in the Northern Alps: the Shinkansen and bus from Tokyo, the shuttle buses, the All-Mountain Pass and the official snow safety rules.",
                            "checked": "1 DEC<br>2026", "top": "リフト券</span> · Lift ticket", "stub": "雪山</span> · SNOW", "note": "Buses, passes<br>Snow safety", "ask": "Hakuba"},
                 # Snow Monkey Park (w144, 5 Dec 2026)
                 "monkey": {"name": "Snow Monkey Park", "blurb": "Jigokudani's bathing snow monkeys from Nagano: this winter's new bus ticket, the train and local bus, the snowy walk, the rules, Zenko-ji and Shibu Onsen.",
                            "checked": "5 DEC<br>2026", "top": "乗車券</span> · Bus ticket", "stub": "野猿</span> · MONKEYS", "note": "Bus, train<br>Walk, rules", "ask": "the Snow Monkey Park"},
                 # Ginzan Onsen (w145, 5 Dec 2026)
                 "ginzan": {"name": "Ginzan Onsen", "blurb": "The snowy onsen town in Yamagata this winter: the booked shuttle from Taisho Roman-kan, the bus tour from Oishida, the Tsubasa from Tokyo and the rules in town.",
                            "checked": "5 DEC<br>2026", "top": "乗車券</span> · Shuttle ticket", "stub": "温泉</span> · ONSEN", "note": "Shuttle, train<br>Winter rules", "ask": "Ginzan Onsen"},
                 # Kusatsu Onsen (w146, 5 Dec 2026)
                 "kusatsu": {"name": "Kusatsu Onsen", "blurb": "The onsen town in Gunma this winter: the Kusatsu-Shima from Ueno and the bus, the Yubatake lights, the free baths, the three big baths and the yumomi show.",
                             "checked": "5 DEC<br>2026", "top": "乗車券</span> · Train ticket", "stub": "湯畑</span> · YUBATAKE", "note": "Train, bus<br>Baths, yumomi", "ask": "Kusatsu Onsen"},
                 "fuji": {"name": "Mt Fuji day trips", "blurb": "The bus and trains from Shinjuku, Fuji-Q Highland's winter closed days, Lake Kawaguchi, the Chureito Pagoda, Gotemba and Fuji Safari Park.",
                          "checked": "2 DEC<br>2026", "top": "乗車券</span> · Day-trip ticket", "stub": "富士山</span> · FUJI", "note": "Bus, train<br>Fuji-Q, Gotemba", "ask": "Mt Fuji"},
                 "dazaifu": {"name": "Dazaifu", "blurb": "Dazaifu Tenmangu by train from Tenjin or the Tabito bus from Hakata: fares, last trains back, the museums and New Year 2026/27.",
                             "checked": "1 DEC<br>2026", "top": "乗車券</span> · Train ticket", "stub": "天満宮</span> · SHRINE", "note": "Train, bus<br>Shrine, New Year", "ask": "Dazaifu"},
                 "kumamoto": {"name": "Kumamoto", "blurb": "The Shinkansen from Hakata, the trams and loop bus, Kumamoto Castle, Suizenji and Mount Aso, with what reopened after the July 2026 earthquake.",
                              "checked": "1 DEC<br>2026", "top": "乗車券</span> · Train ticket", "stub": "城</span> · CASTLE", "note": "Shinkansen, tram<br>Castle, Aso", "ask": "Kumamoto"},
                 "nagasaki": {"name": "Nagasaki", "blurb": "The Peace Park and museum, Glover Garden, Gunkanjima tours and the night view, by tram.",
                              "checked": "30 NOV<br>2026", "top": "乗車券</span> · Day-trip ticket", "stub": "路面電車</span> · TRAM", "note": "Train, tram<br>Sights, Gunkanjima", "ask": "Nagasaki"}}
# New Year in Japan 2026/27 (owner, 1 Dec 2026): facts only from docs/research/new-year-sources.md (official sources,
# read 1 Dec 2026), sources named in plain text (D59). Shown on rebuilds until 5 January 2027, then it drops off by itself.
NEWYEAR_UNTIL = "2027-01-05"
NEWYEAR = [
    ("🏦", "Banks and offices close",
     "Bank counters close 31 December to 3 January, government offices 29 December to 3 January, and many businesses close for several days.",
     "Japanese law (Banking Act Enforcement Order; Act on Holidays of Administrative Organs); JNTO"),
    ("💴", "Get cash before 31 December",
     "Japan Post Bank's ATMs work on 1 to 3 January, but not from 21:00 on 31 December to 7:00 on 1 January; with a card from abroad, 7:00 to 21:00 on those days, and holiday hours may differ. 7-Eleven ATMs say they work 365 days a year.",
     "Japan Post Bank (24 November 2026 notice); Seven Bank"),
    ("🚄", "Nozomi: reserved seats only, 25 Dec to 5 Jan",
     "Every seat on Nozomi trains between Tokyo and Hakata is reserved from 25 December 2026 to 5 January 2027; Hikari, Kodama, Sakura and Mizuho keep non-reserved cars. Reserved seats go on sale at 10:00 one month before the day. Book early.",
     "JR Central and JR West",
     '<a class="jp-ny-go" href="https://www.japan-bullettrain.com/?via=packsmart" target="_blank" rel="nofollow noopener sponsored" data-ps-placement="hub-newyear-shinkansen">Book Shinkansen seats online</a> (partner link)'),
    ("🌙", "New Year's Eve trains",
     "Tokyo: JR East runs extra trains on several lines after the last train. Osaka: no all-night service; JR West runs the Osaka Loop and Yumesaki lines until about 3:00, and Osaka Metro does not run through the night.",
     "JR East; JR West; Osaka Metro"),
    ("⛩️", "The first shrine visit (hatsumode)",
     "Meiji Jingu is open all night on 31 December. JR West adds trains to Inari, for Fushimi Inari, on 1 to 3 January. Near Fukuoka, Dazaifu Tenmangu's gates stay open from 6:30 on 31 December to 21:00 on 4 January, and the police ask visitors to come by train. Expect big crowds at the famous shrines.",
     "GO TOKYO (Tokyo's official guide); JR West; Dazaifu Tenmangu"),   # the Dazaifu line: docs/research/dazaifu-sources.md (New Year 2026/27, w113)
    ("🏛️", "Closed days to plan around",
     "Hiroshima Peace Memorial Museum: closed 30 and 31 December. Tokyo National Museum: closed 26 to 31 December, open 1 January 12:00 to 20:00. Ghibli Museum: closed 27 December to 2 January (January tickets go on sale 10 December). teamLab Planets: open 8:00 to 20:30 from 31 December to 2 January.",
     "each museum's own site"),
    ("🛍️", "Open as usual, or busier",
     "Convenience stores run 24 hours, even on holidays. Department stores reopen on 1 or 2 January with New Year sales and fukubukuro lucky bags.",
     "JNTO"),
    ("🎆", "Countdown at Universal Studios Japan",
     "The countdown runs from 19:00 on 31 December to 21:00 on 1 January and needs its own Party Pass; the park closes from 17:00 to 19:00 on 31 December.",
     "Universal Studios Japan"),
]


# Cherry blossoms 2027 (owner, 7 Dec 2026): a seasonal section after New Year (owner: show it now), from SAKURA_FROM to
# SAKURA_UNTIL (rebuild the hub on those days). Facts only from docs/research/cherry-blossom-sources.md (JMA, the Cabinet
# Office, Hirosaki's tourism association, the Ministry of the Environment, the Japan Mint), named not linked (D59). The
# tracker reads tools/sakura_2027.json, which tools/sakura_reports.py fills from JMA's live pages as 2027 dates come in.
# PS_SAKURA_FROM=2000-01-01 shows it early (previews only).
SAKURA_FROM = os.environ.get("PS_SAKURA_FROM", "2026-12-07")
SAKURA_UNTIL = "2027-05-10"
HANAMI_UNTIL = "2027-04-20"   # the hanami tours stop selling (w120)
# The bloom tracker (tools/sakura_tracker.py) left the hub on 18 Dec 2026 (B371): the cherry blossom article keeps it (w167).

# Line icons for the New Year and cherry blossom cards (owner, 7 Dec 2026: the emoji looked dated), keyed by the emoji in
# the data, drawn like the "More to plan" icons
LINE_ICONS = {
    "🏦": '<path d="M3 9.5 12 4l9 5.5"/><path d="M4 9.5h16M5.5 10v7M10 10v7M14 10v7M18.5 10v7M3.5 19.5h17"/>',
    "💴": '<rect x="3" y="6.5" width="18" height="11" rx="2"/><path d="M9.5 9.5 12 12.5l2.5-3M12 12.5V15M10 12.8h4"/>',
    "🚄": '<path d="M3 15.5h13.5c2.5 0 4.5-1.6 4.5-3.5S18.5 8.5 16 8.5H6.5A3.5 3.5 0 0 0 3 12z"/><path d="M14 8.5c.4 1.4 1.8 2.4 4 2.6M3 19h18M6 12h5"/>',
    "🌙": '<path d="M19.5 14.5A7.5 7.5 0 1 1 10 4.5a6 6 0 0 0 9.5 10z"/><path d="M17.5 4v3M16 5.5h3"/>',
    "⛩️": '<path d="M3 5.5c4 1.4 14 1.4 18 0"/><path d="M5 9.5h14"/><path d="M7 7v13M17 7v13M12 7v2.5"/>',
    "🏛️": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 9.5h16M8 3.5v3M16 3.5v3M9.5 13l5 4.5M14.5 13l-5 4.5"/>',
    "🛍️": '<path d="M5 8h14l-1 12H6z"/><path d="M9 10V7a3 3 0 0 1 6 0v3"/>',
    "🎆": '<path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M5.6 18.4l2.8-2.8M15.6 8.4l2.8-2.8"/><circle cx="12" cy="12" r="1.5"/>',
    "🗓️": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 9.5h16M8 3.5v3M16 3.5v3M8 13h2M11 13h2M14 13h2M8 16.5h2"/>',
    "🧭": '<circle cx="12" cy="12" r="8.5"/><path d="m15 9-1.8 4.2L9 15l1.8-4.2z"/>',
    "🎟️": '<path d="M4 7.5h16v3a1.8 1.8 0 0 0 0 3.6v3H4v-3a1.8 1.8 0 0 0 0-3.6z"/><path d="M14.5 8v1.5M14.5 11.2v1.6M14.5 14.5V16"/>',
    "🚆": '<rect x="6" y="3.5" width="12" height="13" rx="3"/><path d="M6 10.5h12M9.5 13.8h.01M14.5 13.8h.01M8.5 16.5 6.5 20M15.5 16.5l2 3.5"/>',
}


def line_icon(e):
    if e not in LINE_ICONS:
        die("no line icon for " + e)
    return ('<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.7" '
            'stroke-linecap="round" stroke-linejoin="round">%s</svg>' % LINE_ICONS[e])



# "This season" (B371, 18 Dec 2026, owner: "the japan hub page is looking too long ... de-prioritize based on
# importance"): New Year and the cherry blossoms as two cards after "Day trips and places". New Year folds shut (its
# facts live only here; #newyear opens it); the blossoms card points to the cherry blossom article, which keeps the
# full tracker (w167), so the hub no longer carries the tracker, its tips or its script.
SSN_CSS = """
.jp-ssn-g{display:grid;grid-template-columns:minmax(0,1fr);gap:14px;align-items:start}   /* B376: one box each, stacked */
.jp-ssn-g>:only-child{grid-column:1/-1}
.jp-ssn-c{min-width:0;background:#fff;border:1px solid #E1F2EE;border-radius:18px;box-shadow:0 6px 18px rgba(15,15,35,.05);scroll-margin-top:200px}
.jp-ssn-c>summary{list-style:none;cursor:pointer}.jp-ssn-c>summary::-webkit-details-marker{display:none}
.jp-ssn-top,.jp-ssn-c>summary{display:flex;gap:12px;align-items:flex-start;padding:16px 18px}
.jp-ssn-i{flex:none;display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;border-radius:12px;background:#E6FAF5;color:#0a8f78}
.jp-ssn-i.pink{background:#FFE4EA;color:#c62f4b}.jp-ssn-i svg{display:block}
.jp-ssn-t{flex:1;min-width:0}.jp-ssn-k{display:block;font-size:.76rem;font-weight:800;letter-spacing:.12em;color:#E94560}
.jp-ssn-t b{display:block;font-size:1.12rem;line-height:1.25;color:#0f0f23;margin:1px 0 3px}.jp-ssn-t small{display:block;font-size:.88rem;line-height:1.45;color:#3d4659}
.jp-ssn-go{flex:none;align-self:center;font-size:.84rem;font-weight:800;color:#0f0f23;background:#00C9A7;border-radius:999px;padding:7px 13px;white-space:nowrap}
.jp-ssn-c[open] .jp-ssn-go{background:#E6FAF5}.jp-ssn-c[open] .jp-ssn-go:after{content:" \\2715"}
.jp-ssn-in{padding:0 14px 14px}.jp-ssn-note{font-size:.82rem;color:#5a6378;margin:0 4px 10px}
.jp-ssn .jp-ny.jp-ny-c{grid-template-columns:1fr;gap:8px;max-width:none}@media (min-width:761px){.jp-ssn .jp-ny.jp-ny-c{grid-template-columns:repeat(2,minmax(0,1fr))}}.jp-ssn .jp-ny li{box-shadow:none;background:#F7FCFA}
.jp-ssn .jp-esim-line{text-align:left;margin:12px 4px 0;font-size:.88rem}
.jp-ssn-a{display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding:0 18px 14px;margin:0}
.jp-ssn-btn{font-size:.9rem;font-weight:800;color:#fff;background:#E94560;border-radius:999px;padding:9px 16px;text-decoration:none}.jp-ssn-btn:hover{background:#d63a55}
.jp-ssn-tr{padding:0 18px 4px;font-size:.88rem}.jp-ssn-tr .ps-gyg-s{margin:2px 0 12px!important;text-align:left;font-size:.88rem;line-height:1.7}
@media (max-width:760px){.jp-ssn-g{grid-template-columns:1fr;gap:10px}.jp-ssn-top,.jp-ssn-c>summary{padding:13px 14px}.jp-ssn-a{padding:0 14px 12px}.jp-ssn-tr{padding:0 14px 2px}.jp-ssn-in{padding:0 8px 10px}}
"""
SSN_JS = """<script>(function(){var d=document.getElementById('newyear');if(!d)return;
function o(){if(location.hash==='#newyear'){d.open=true;}}o();window.addEventListener('hashchange',o);
d.addEventListener('toggle',function(){if(d.open)try{if(window.gtag)gtag('event','hub_japan',{event_category:'engagement',status:'newyear_open',page_path:location.pathname});}catch(e){}});})();</script>"""


def newyear_card():
    if datetime.date.today().isoformat() > NEWYEAR_UNTIL:
        return ""
    items = "".join('<li><span class="jp-ny-i" aria-hidden="true">%s</span><details><summary><b>%s</b></summary><p>%s%s <small>Source: %s.</small></p></details></li>'
                    % (line_icon(n[0]), html.escape(n[1]), html.escape(n[2]), (" " + n[4]) if len(n) > 4 else "", html.escape(n[3])) for n in NEWYEAR)
    return ('<details class="jp-ssn-c" id="newyear"><summary><span class="jp-ssn-i" aria-hidden="true">%s</span>'
            '<span class="jp-ssn-t"><span class="jp-ssn-k"><span lang="ja">正月</span> · New Year</span><b id="jpNyT">New Year in Japan 2026/27</b>'
            '<small>Travelling between 29 December and 4 January? What closes, cash, trains and shrine visits.</small></span>'
            '<span class="jp-ssn-go">%d things</span></summary><div class="jp-ssn-in">'
            '<p class="jp-ssn-note">Checked 1 December 2026 against official sources; times can change, so check each operator&rsquo;s own page.</p>'
            '<ul class="jp-ny jp-ny-c">%s</ul>\n'
            '<p class="jp-esim-line">📞 Booking dinners or a ryokan by phone over New Year? <a href="/japan-budget?src=hub_newyear" data-board="budget_newyear">The trip cost calculator has a tip on eSIMs with a Japanese phone number &rarr;</a></p></div></details>'
            % (line_icon("⛩️"), len(NEWYEAR), items))


def sakura_card():
    today = datetime.date.today().isoformat()
    if not (SAKURA_FROM <= today <= SAKURA_UNTIL):
        return ""
    from arigato_row import row as _hanami_row
    tours = ""
    if today < HANAMI_UNTIL:
        tours = _hanami_row("arigato-hanami-japan", "Cherry blossom tours, spring 2027",
                            [("Yanaka daytime hanami, Tokyo", "yanaka-hanami"), ("Nakameguro evening hanami, Tokyo", "nakameguro-evening-hanami"),
                             ("Hanami in Demachiyanagi, Kyoto", "kyoto-evening-hanami"), ("Daytime hanami, Osaka", "osaka-cherry-blossom-daytime")])
    return ('<div class="jp-ssn-c jp-ssn-sk" id="sakura"><div class="jp-ssn-top"><span class="jp-ssn-i pink" aria-hidden="true">'
            '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">%s</svg></span>'
            '<span class="jp-ssn-t"><span class="jp-ssn-k"><span lang="ja">桜</span> · Cherry blossoms</span><b id="jpSkT">Cherry blossoms 2027</b>'
            '<small>In Tokyo they usually open around 24 March and reach full bloom around 31 March (JMA averages). '
            '2026 came early almost everywhere, so don&rsquo;t plan on last year&rsquo;s dates.</small></span></div>'
            '<p class="jp-ssn-a"><a class="jp-ssn-btn" href="/blog/japan-cherry-blossoms-2027?src=hub_sakura#when" data-board="sakura_hub">Bloom dates for 14 cities &rarr;</a>'
            '<button type="button" class="jp-pass-ask" data-q="When is cherry blossom season in Japan in 2027, and where should I go?">💬 Ask Packy</button></p>%s</div>'
            % (MORE_ICONS["sakura"], ('<div class="jp-ssn-tr">' + tours + '</div>') if tours else ""))


def season_html():
    cards = newyear_card() + sakura_card()
    if not cards:
        return ""
    return ('<section class="jp-sec jp-ssn" id="season" aria-labelledby="jpSsT"><div class="jp-sec-h"><span class="jp-kick"><span lang="ja">季節</span> · This season</span>'
            '<h2 id="jpSsT">This season in Japan</h2></div><div class="jp-ssn-g">' + cards + '</div></section>' + SSN_JS)


# "Day trips and places" (owner, 7 Dec 2026): the article cards that sat under the station tickets and the "Beyond the
# Golden Route" cards, as small tiles in one browser with an area chip row. The chosen area is kept in the address
# (?g=kansai#places), so the browser's Back button from an article returns to the same area, and w77 points each
# article's breadcrumb to its own area. Every link keeps its old ?src= (hub_stations or hub_beyond) and data-pass.
PLACE_GROUPS = [("tokyo", "Around Tokyo"), ("kansai", "Kyoto, Osaka &amp; Kansai"), ("central", "Alps &amp; snow country"),
                ("hokkaido", "Hokkaido"), ("west", "Hiroshima, Kyushu &amp; Okinawa"), ("onsen", "♨️ Onsen towns")]
PLACES = [("asakusa", "tokyo"), ("goldengai", "tokyo"), ("kamakura", "tokyo"), ("nikko", "tokyo"), ("fuji", "tokyo"),
          ("hakone", "tokyo"), ("kusatsu", "tokyo onsen"),
          ("nara", "kansai"), ("inari", "kansai"), ("himeji", "kansai"), ("kinosaki", "kansai onsen"), ("arima", "kansai onsen"),
          ("shirakawago", "central"), ("matsumoto", "central"), ("kamikochi", "central"), ("alpine", "central"), ("hakuba", "central"),
          ("monkey", "central"), ("ginzan", "central onsen"), ("dinosaur", "central"),
          ("snowfes", "hokkaido"), ("otaru", "hokkaido"), ("hakodate", "hokkaido"),
          ("peace", "west"), ("miyajima", "west"), ("yatai", "west"), ("dazaifu", "west"), ("kumamoto", "west"),
          ("nagasaki", "west"), ("beppu", "west onsen"), ("okinawa", "west")]
PLACE_DEFAULT = "tokyo"
PLACE_MORE = {   # one line of links under an area (no tile of their own)
    "hokkaido": '🏔️ Also: <a href="/blog/new-chitose-airport-guide#ski">Ski buses from the airport</a> · <a href="/blog/sapporo-station-guide#day-trips">Day trips from Sapporo by train</a> · <a href="/blog/sapporo-station-guide#hotels">Staying by Sapporo Station</a>',
    "west": '🧾 Heading southwest? <a href="/japan-budget?src=hub_beyond" data-board="budget_beyond">Add Fukuoka nights or a Miyajima, Nagasaki or Beppu day trip to your trip cost &rarr;</a>',
    "onsen": '♨️ New to onsen? <a href="/blog/japan-onsen-guide?src=hub_places" data-board="onsen_places">How to bathe, tattoos, and every onsen town we cover &rarr;</a>',
}
PLACES_JS = r"""<script>(function(){var sec=document.getElementById('places');if(!sec)return;
var chips=sec.querySelectorAll('.jp-pl-chip'),items=sec.querySelectorAll('.jp-pl-it');
function show(g,user){var ok=false;[].forEach.call(chips,function(c){var on=c.getAttribute('data-g')===g;c.setAttribute('aria-pressed',on?'true':'false');if(on)ok=true;});
 if(!ok)return false;
 [].forEach.call(items,function(t){t.hidden=g!=='all'&&(' '+t.getAttribute('data-g')+' ').indexOf(' '+g+' ')<0;});
 if(user){try{var u=new URL(location.href);u.searchParams.set('g',g);u.hash='places';history.replaceState(history.state,'',u.toString());}catch(e){}
  try{if(window.gtag)gtag('event','hub_japan',{event_category:'engagement',status:'places_area',item:g,page_path:location.pathname});}catch(e){}}
 return true;}
[].forEach.call(chips,function(c){c.addEventListener('click',function(){show(c.getAttribute('data-g'),true);});});
var g=null;try{g=new URLSearchParams(location.search).get('g');}catch(e){}
if(location.hash==='#beyond')g='west';
if(!g||!show(g,false))show('%%DEF%%',false);
})();</script>"""


def places_html():
    pk = {g["key"]: g for g in json.load(open(os.path.join(ROOT, "tools", "pocket_guides.json"), encoding="utf-8"))["guides"]}
    src = {}
    for lst in STATION_EXTRAS.values():
        for ex in lst:
            src[ex[0]] = ("hub_stations",) + ex
    for b in BEYOND:
        if b[0] != "station":
            src[b[1]] = ("hub_beyond",) + b[1:]
    if set(src) != {k for k, _ in PLACES} or len(PLACES) != len(src):
        die("Places: PLACES and the cards differ: %s" % sorted(set(src) ^ {k for k, _ in PLACES}))
    gkeys = {k for k, _ in PLACE_GROUPS}
    out = []
    for key, groups in PLACES:
        if not set(groups.split()) <= gkeys:
            die("Places: unknown area for " + key)
        sc, _, kanji, near, slug, guide, q = src[key]
        if not os.path.isfile(os.path.join(ROOT, "public", "blog", slug + ".html")):
            die("Places: article missing: " + slug)
        if key == "miyajima":   # the ferry guide: the article, and its own Pocket Guide
            g = pk[key]
            name, blurb, chk = g["name"], g["blurb"], stamp_of(key).replace("<br>", " ")
            link = '<a class="jp-pl-n" href="/blog/%s">%s</a>' % (slug, name)
            save = ('<a class="jp-pl-save" href="/%s-pocket?src=hub_japan" data-pass="%s" aria-label="Save the %s Pocket Guide to my phone">📲 Save</a>'
                    % (key, key, name))
            ask = "Miyajima"
        else:
            a = ARTICLE_CARDS[key]
            name, blurb, chk, ask = a["name"], a["blurb"], a["checked"].replace("<br>", " "), a["ask"]
            link = '<a class="jp-pl-n" href="/blog/%s?src=%s" data-pass="%s">%s</a>' % (slug, sc, key, name)
            save = ""
        out.append('<article class="jp-pl jp-tk jp-pl-it" data-g="%s" data-slug="%s"><span class="jp-pl-k" lang="ja">%s</span>%s'
                   '<small class="jp-pl-near">%s</small><p class="jp-pl-b">%s</p>'
                   '<div class="jp-pl-a"><span class="jp-pl-chk" title="Facts checked against official sources"><span lang="ja">確認</span> %s</span>%s'
                   '<button type="button" class="jp-pass-ask" data-q="%s" aria-label="Ask Packy about %s">💬 Ask</button></div></article>'
                   % (groups, slug, kanji, link, near, blurb, chk, save, q, ask))
    more = "".join('<p class="jp-pl-more jp-pl-it" data-g="%s">%s</p>' % (g, PLACE_MORE[g]) for g, _ in PLACE_GROUPS if g in PLACE_MORE)
    count = {g: sum(1 for _, gs in PLACES if g in gs.split()) for g, _ in PLACE_GROUPS}
    chips = "".join('<button type="button" class="jp-pl-chip" data-g="%s" aria-pressed="false">%s <small>%d</small></button>' % (g, l, count[g])
                    for g, l in PLACE_GROUPS)
    chips += '<button type="button" class="jp-pl-chip" data-g="all" aria-pressed="false">All <small>%d</small></button>' % len(PLACES)
    return ('<section class="jp-sec" id="places" aria-labelledby="jpPlT"><div class="jp-sec-h"><span class="jp-kick"><span lang="ja">行き先</span> · Places</span>'
            '<h2 id="jpPlT">Day trips and places</h2>'
            '<p>Day trips, onsen towns, festivals, and Japan beyond Tokyo, Kyoto and Osaka. Pick an area.</p></div>'
            '<span id="beyond" class="jp-pl-anchor"></span>'
            '<div class="jp-pl-chips" role="group" aria-label="Areas">' + chips + '</div>'
            '<div class="jp-pls">' + "".join(out) + '</div>' + more +
            '<p class="jp-pl-foot"><a class="jp-pl-top" href="#jpHeroT">&uarr; Back to the top of the Japan hub</a></p></section>'
            + PLACES_JS.replace("%%DEF%%", PLACE_DEFAULT))


# One "Save a Pocket Guide" section (B375, 18 Dec 2026, owner: "This also is taking up a lot of space... The main purpose
# of the hub is to host everything and not show everything"): in place of the airport tickets, the 12 station tiles and the
# Pocket Guides band, the 4 airports and 4 main stations as compact tiles, the other stations as one line of links and
# "All 17 Pocket Guides". Keeps the anchors #pocket-hub (emails, Packy), #arriving and #stations, the ?src=hub_japan
# links and data-pass (GA4 pass_tap for airports, ticket_tap for stations, by the jp-tk class), and each tile's name
# links the full article.
MAIN_ST = ["tokyo", "shinjuku", "kyoto", "osaka"]
MORE_ST = ["shibuya", "ueno", "sapporo", "nagoya", "hiroshima", "hakata", "kanazawa", "takayama", "miyajima"]
MORE_SLUG = {"miyajima": "hiroshima-to-miyajima"}
PG_CSS = """
.jp-pgs-h{text-align:center;margin:0 0 1rem}.jp-pgs-h p{margin:.35rem auto 0;color:#5a6378;font-size:.92rem;max-width:640px}
.jp-pgs-box{background:#fff;border:1px solid #E1F2EE;border-radius:20px;padding:16px;box-shadow:0 6px 18px rgba(15,15,35,.05)}
.jp-pgs-sub{display:flex;align-items:center;gap:10px;margin:2px 0 10px;font-size:.78rem;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#0a8f78;scroll-margin-top:90px}
.jp-pgs-sub:after{content:"";flex:1;height:1px;background:#E1F2EE}.jp-pgs-sub span{color:#E94560}
.jp-pgs-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin:0 0 16px}
.jp-pg{min-width:0;display:flex;flex-direction:column;gap:8px;background:#fbfdfc;border:1px solid #E1F2EE;border-radius:14px;padding:11px 12px}
.jp-pg-t{display:flex;align-items:center;gap:10px;min-width:0}.jp-pg-t img{flex:none;width:42px;height:42px;border-radius:11px;box-shadow:0 3px 8px rgba(15,15,35,.15)}
.jp-pg-t div{min-width:0;line-height:1.3}.jp-pg-n{display:block;font-weight:800;font-size:.98rem;line-height:1.2;color:#0f0f23;text-decoration:underline;text-decoration-color:#BFEDE3;text-underline-offset:3px}
.jp-pg-n:hover{color:#0a8f78}.jp-pg-t small{display:block;font-size:.78rem;color:#5a6378;line-height:1.3;margin-top:2px}
.jp-pg-c{font-size:.72rem;color:#c62f4b;font-weight:700}.jp-pg-c span{margin-right:3px}
.jp-pg-s{display:block;text-align:center;background:#00C9A7;color:#fff!important;font-weight:800;font-size:.88rem;border-radius:99px;padding:8px 10px;text-decoration:none!important;margin-top:auto}
.jp-pg-s:hover{background:#00a98c}
.jp-pgs-more{margin:0;font-size:.9rem;line-height:2;color:#3d4659}.jp-pgs-more b{color:#0f0f23;margin-right:4px}
.jp-pgs-more a{color:#0a8f78;font-weight:700;white-space:nowrap}
.jp-pgs-foot{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px 16px;margin:12px 0 0;padding-top:12px;border-top:1px solid #EAF3F0}
.jp-pgs-all{font-weight:800;color:#0f0f23;background:#fff;border:2px solid #0f0f23;border-radius:99px;padding:7px 16px;text-decoration:none;white-space:nowrap}
.jp-pgs-foot .jp-pass-ask{font-size:.86rem}
@media (max-width:900px){.jp-pgs-g{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:600px){.jp-pgs-box{padding:10px;border-radius:16px}.jp-pgs-g{grid-template-columns:1fr;gap:6px;margin-bottom:12px}.jp-pg{flex-direction:row;align-items:center;gap:8px;padding:8px 10px}.jp-pg-t{flex:1;gap:10px}.jp-pg-t img{width:36px;height:36px;border-radius:9px}.jp-pg-n{font-size:.94rem}.jp-pg-t div{line-height:1.25}.jp-pg-t small{font-size:.74rem;line-height:1.3;margin-top:1px}.jp-pg-s{flex:none;margin:0;padding:8px 14px;font-size:.84rem}.jp-pg-sv{display:none}.jp-pgs-foot{justify-content:center;text-align:center}}
"""


def pocket_section():
    gs = {g["key"]: g for g in json.load(open(os.path.join(ROOT, "tools", "pocket_guides.json"), encoding="utf-8"))["guides"]}
    def chk(key):
        d = checked_on(key).split()
        return '<small class="jp-pg-c"><span lang="ja">確認</span>%s %s %s</small>' % (d[0], d[1][:3], d[2])
    def tile(key, href, name, sub, cls=""):
        g = gs[key]
        return ('<div class="jp-pg%s"><div class="jp-pg-t"><img src="/images/%s" alt="" width="42" height="42" loading="lazy"><div>'
                '<a class="jp-pg-n" href="%s">%s</a><small>%s</small>%s</div></div>'
                '<a class="jp-pg-s" href="/%s-pocket?src=hub_japan" data-pass="%s" aria-label="Save the %s Pocket Guide to my phone"><svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M12 8v6m-2.6-2.6L12 14l2.6-2.6M10.5 18.5h3"/></svg><span>Save<span class="jp-pg-sv"> to my phone</span></span></a></div>'
                % (cls, g["icon"], href, name, sub, chk(key), key, key, g["name"]))
    air = "".join(tile(pk, "/blog/" + slug, name.replace(" Airport", ""), "%s &middot; for %s" % (code, serves))
                  for code, name, serves, line, pk, slug, q in PASSES)
    st = "".join(tile(k, "/blog/%s-station-guide" % k, gs[k]["name"].replace(" Station", "").replace("Shin-Osaka and Umeda", "Shin-Osaka &amp; Umeda"),
                      "In %s" % gs[k]["stop"], " jp-tk") for k in MAIN_ST)
    for k in MAIN_ST + MORE_ST:
        if k not in gs:
            die("pocket guide %s not in pocket_guides.json" % k)
    listed = {pk for _c, _n, _s, _l, pk, _sl, _q in PASSES} | set(MAIN_ST) | set(MORE_ST)
    if set(gs) - listed:
        die("Pocket Guides not on the hub: %s (add them to MAIN_ST or MORE_ST)" % ", ".join(sorted(set(gs) - listed)))
    more = " &middot; ".join('<a href="/blog/%s">%s</a>' % (MORE_SLUG.get(k, k + "-station-guide"), gs[k]["name"].replace(" Station", "")) for k in MORE_ST)
    return ('<section class="jp-sec jp-pgs" id="pocket-hub" aria-labelledby="jpPgT"><div class="jp-pgs-h jp-sec-h">'
            '<span class="jp-kick"><span lang="ja">ポケット</span> · Pocket Guides</span><h2 id="jpPgT">Save a Pocket Guide</h2>'
            '<p>Pick your airport or station, save its guide to your phone, and open it offline when you get there: exits, lockers, ATMs, platforms, first and last trains. No app.</p></div>'
            '<div class="jp-pgs-box"><h3 class="jp-pgs-sub" id="arriving"><span lang="ja">空港</span> Landing at</h3><div class="jp-pgs-g">' + air + '</div>'
            '<h3 class="jp-pgs-sub" id="stations"><span lang="ja">駅</span> Main stations</h3><div class="jp-pgs-g">' + st + '</div>'
            '<p class="jp-pgs-more"><b>More stations:</b> ' + more + '</p>'
            '<div class="jp-pgs-foot"><a class="jp-pgs-all" href="/pocket-guides">All %d Pocket Guides &rarr;</a>'
            '<button type="button" class="jp-pass-ask" data-q="How do I get mobile data when I land in Japan? SIM, eSIM or pocket Wi-Fi?">&#128246; Need data when you land? Ask Packy</button></div></div></section>' % len(gs))


def pocket_band():
    """The Pocket Guides as one slim band (owner, 7 Dec 2026), in place of the large block copied from Travel
    Essentials. Keeps id="pocket-hub" (emails and other pages link to /japan#pocket-hub) and the ?src=hub_japan links."""
    gs = json.load(open(os.path.join(ROOT, "tools", "pocket_guides.json"), encoding="utf-8"))["guides"]
    icons = "".join('<a class="jp-pk-i" href="/%s-pocket?src=hub_japan"><img src="/images/%s" alt="" width="44" height="44" loading="lazy"><span>%s</span></a>'
                    % (g["key"], g["icon"], {"new-chitose": "Chitose", "osaka": "Osaka"}.get(g["key"], g["name"].replace(" Airport", "").replace(" Station", ""))) for g in gs)
    return ('<section class="jp-pk" id="pocket-hub" aria-labelledby="jpPkT"><div class="jp-pk-t"><span class="jp-kick"><span lang="ja">ポケット</span> · Pocket Guides</span>'
            '<h2 id="jpPkT">%d Pocket Guides for Japan</h2><p>One airport, station or ferry each, in big print. Add one to your Home Screen and it works offline, with no app and no sign-up.</p>'
            '<a class="jp-pk-all" href="/pocket-guides">How to save one, and all %d &rarr;</a></div><div class="jp-pk-row">%s</div></section>' % (len(gs), len(gs), icons))

LOWER_CSS = """
.jp-ny{list-style:none;margin:0 auto;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;max-width:980px}
@media (min-width:1500px){.jp-ny{grid-template-columns:repeat(4,minmax(0,1fr));max-width:none}}
@media (min-width:641px){.jp-ny summary{pointer-events:none}}
.jp-sk-tips{margin-bottom:6px}.jp-sk-tips li>div{min-width:0}
@media (min-width:1500px){.jp-sk{max-width:none}}
.jp-ny details{min-width:0;flex:1}.jp-ny summary{list-style:none;cursor:default;display:block}.jp-ny summary::-webkit-details-marker{display:none}
.jp-ny li{display:flex;gap:12px;background:#fff;border:1px solid #E1F2EE;border-radius:16px;padding:14px 16px;box-shadow:0 4px 14px rgba(15,15,35,.04)}
.jp-ny-i{flex:none;display:inline-flex;align-items:center;justify-content:center;width:34px;height:34px;border-radius:10px;background:#E6FAF5;color:#0a8f78}.jp-ny-i svg{display:block}.jp-sk-tips .jp-ny-i{background:#FFE4EA;color:#c62f4b}.jp-ny b{display:block;color:#0f0f23;margin-bottom:3px}.jp-ny p{margin:0;font-size:.92rem;line-height:1.5;color:#3d4659}
.jp-ny-go{color:#0a8f78;font-weight:700;text-decoration:underline}.jp-ny small{color:#8a93a6;font-size:.76rem}
@media (max-width:640px){.jp-ny{grid-template-columns:1fr;gap:8px}.jp-ny li{padding:11px 14px}.jp-ny b{margin:0}.jp-ny summary{cursor:pointer;display:flex;justify-content:space-between;gap:8px}.jp-ny summary:after{content:"";flex:none;width:7px;height:7px;margin:6px 2px 0 0;border-right:2px solid #0a8f78;border-bottom:2px solid #0a8f78;transform:rotate(45deg)}.jp-ny details[open] summary:after{transform:rotate(-135deg);margin-top:9px}.jp-sk-tips summary:after{border-color:#c62f4b}.jp-ny details[open] summary{margin-bottom:3px}}
.jp-sec{margin:0 0 2.4rem}.jp-sec-h{text-align:center;margin:0 0 1.1rem}
.jp-sec-h h2{font-family:var(--font-display);font-size:2.2rem;margin:0;line-height:1.1}.jp-sec-h p{color:#5a6378;margin:.35rem auto 0;max-width:620px}
.jp-plans{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.jp-plan{display:flex;gap:12px;align-items:stretch;background:#fff;border:1px solid #E1F2EE;border-radius:18px;overflow:hidden;text-decoration:none;color:#0f0f23;box-shadow:0 6px 18px rgba(15,15,35,.05);transition:transform .15s,border-color .15s}
.jp-plan:hover{transform:translateY(-2px);border-color:#00C9A7}
.jp-plan img{flex:none;width:132px;height:auto;min-height:118px;object-fit:cover;background:#E6FAF5}
.jp-plan-b{display:flex;flex-direction:column;justify-content:center;padding:12px 14px 12px 0;min-width:0}
.jp-plan-b b{font-size:1.02rem;line-height:1.25}.jp-plan-b small{color:#5a6378;font-size:.84rem;line-height:1.4;margin:.25rem 0 .35rem;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.jp-plan-b i{font-style:normal;font-size:.8rem;font-weight:700;color:#0a8f78}
@media (max-width:640px){.jp-plans{grid-template-columns:1fr}.jp-plan img{width:104px}.jp-sec-h h2{font-size:1.8rem}}
@media (min-width:1500px){.jp-plans{grid-template-columns:repeat(4,minmax(0,1fr))}.jp-plan{flex-direction:column;gap:0}.jp-plan img{width:100%;height:150px}.jp-plan-b{padding:12px 14px}}
"""
LOWER_CSS += """
.jp-kick{display:inline-block;font-size:.74rem;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#E94560;margin-bottom:.35rem}
.jp-kick span{letter-spacing:.2em}
/* station tickets: the boarding pass, in the pale green of a Japanese paper train ticket with a fine wave print */
.jp-tk .jp-pass-main{background:#F2FBF8 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='8'%3E%3Cpath d='M0 8a8 8 0 0 1 16 0' fill='none' stroke='%2300C9A7' stroke-opacity='.12'/%3E%3C/svg%3E")}
.jp-tk .jp-pass-code{font-size:2.3rem;letter-spacing:.12em;font-weight:800}
@media (max-width:600px){.jp-tk .jp-pass-code{font-size:1.6rem;letter-spacing:.04em;white-space:nowrap;margin-top:.6rem}.jp-tk .jp-pass-ask{font-size:.78rem;white-space:nowrap}}
.jp-tk .jp-stamp{font-size:.56rem;padding:3px 5px}
.jp-tk .jp-pass-stub{background:linear-gradient(135deg,#0f0f23,#26335c)}
.jp-tk .jp-pass-stub a{background:#00C9A7;color:#0f0f23}
@media (min-width:1500px){.jp-tks{grid-template-columns:repeat(3,1fr)}}
.jp-tk.jp-long .jp-pass-code{font-size:1.8rem;letter-spacing:.04em;padding-right:64px}
@media (max-width:600px){.jp-tk.jp-long .jp-pass-code{font-size:1.25rem;letter-spacing:0;padding-right:60px}}
/* stations as compact tiles (7 Dec 2026) */
.jp-sts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.jp-st{display:flex;flex-direction:column;min-width:0;border:1px solid #CDEFE6;border-radius:16px;padding:12px 14px;background:#F2FBF8 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='8'%3E%3Cpath d='M0 8a8 8 0 0 1 16 0' fill='none' stroke='%2300C9A7' stroke-opacity='.12'/%3E%3C/svg%3E")}
.jp-st-mid{display:flex;justify-content:space-between;align-items:center;gap:6px}
.jp-st-k{font-size:1.55rem;font-weight:800;letter-spacing:.08em;color:#0f0f23;line-height:1.1;white-space:nowrap}
.jp-st-chk,.jp-pl-chk{flex:none;font-size:.6rem;font-weight:800;letter-spacing:.04em;color:#c62f4b;border:1.5px solid #E94560;border-radius:5px;padding:1px 5px;transform:rotate(-3deg);background:#fff;white-space:nowrap}
.jp-st-n{margin-top:.2rem;font-weight:800;font-size:1rem;color:#0f0f23;text-decoration:underline;text-decoration-color:#9fe3d4;text-underline-offset:3px;line-height:1.25}.jp-st-n:hover{color:#0a8f78}
.jp-st-in{font-size:.78rem;color:#5a6378;font-weight:600}
.jp-st-l{margin:.4rem 0 .6rem;font-size:.84rem;line-height:1.42;color:#3d4659;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.jp-st-a{margin-top:auto;display:flex;gap:6px;align-items:center}
.jp-st-save{flex:1;min-width:0;text-align:center;font-size:.84rem;font-weight:800;color:#0f0f23;background:#00C9A7;border-radius:999px;padding:7px 10px;text-decoration:none;white-space:nowrap}.jp-st-save:hover{background:#00b394}
.jp-st .jp-pass-ask,.jp-pl .jp-pass-ask{flex:none;font-size:.8rem;padding:7px 11px}
@media (max-width:1499px){.jp-st-sv{display:none}}
.jp-st-note{text-align:center;font-size:.88rem;color:#5a6378;margin:12px auto 0;max-width:640px}
/* day trips and places (7 Dec 2026) */
.jp-pl-anchor{display:block;position:relative;top:-200px}
.jp-pl-it[hidden]{display:none!important}
.jp-pl-chips{display:flex;flex-wrap:wrap;justify-content:center;gap:6px;min-width:0;margin:0 0 14px}
.jp-pl-foot{text-align:center;margin:12px 0 0}
.jp-pl-chip{font:inherit;font-size:.88rem;font-weight:700;border:1.5px solid #BFEDE3;background:#fff;color:#0f0f23;border-radius:999px;padding:7px 13px;cursor:pointer;white-space:nowrap}
.jp-pl-chip small{font-size:.72rem;color:#8a93a6;font-weight:700;margin-left:2px}
.jp-pl-chip:hover{border-color:#00C9A7}.jp-pl-chip[aria-pressed=true]{background:#0f0f23;border-color:#0f0f23;color:#fff}.jp-pl-chip[aria-pressed=true] small{color:#9fe3d4}
.jp-pl-top{font-size:.88rem;font-weight:700;color:#0a8f78}
.jp-pls{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.jp-pl{display:flex;flex-direction:column;min-width:0;background:#fff;border:1px solid #E1F2EE;border-radius:16px;padding:12px 14px;box-shadow:0 4px 14px rgba(15,15,35,.04)}
.jp-pl-k{font-size:.82rem;font-weight:700;letter-spacing:.1em;color:#E94560}
.jp-pl-n{font-weight:800;font-size:1rem;color:#0f0f23;line-height:1.25;text-decoration:underline;text-decoration-color:#9fe3d4;text-underline-offset:3px}.jp-pl-n:hover{color:#0a8f78}
.jp-pl-near{font-size:.78rem;color:#5a6378;font-weight:600;margin-top:2px}
.jp-pl-b{margin:.35rem 0 .6rem;font-size:.84rem;line-height:1.42;color:#3d4659;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.jp-pl-a{margin-top:auto;display:flex;gap:6px;align-items:center;justify-content:flex-end}.jp-pl-a .jp-pl-chk{margin-right:auto}
.jp-pl-save{font-size:.8rem;font-weight:800;color:#0f0f23;background:#00C9A7;border-radius:999px;padding:7px 11px;text-decoration:none;white-space:nowrap}
.jp-pl-more{text-align:center;font-size:.9rem;color:#5a6378;margin:14px 0 0}.jp-pl-more a{color:#0a8f78;font-weight:700}

/* Pocket Guides band (7 Dec 2026) */
.jp-pk{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:18px;align-items:center;background:#E7FAF5;border:1px solid #bfeee2;border-radius:18px;padding:16px 18px;margin:0 0 2.4rem}
.jp-pk h2{font-family:var(--font-display);font-size:1.6rem;margin:0;line-height:1.15;color:#0f0f23}.jp-pk p{margin:.3rem 0 .5rem;font-size:.9rem;color:#3d4659;line-height:1.45}
.jp-pk-all{font-size:.9rem;font-weight:800;color:#0a8f78}
.jp-pk-row{display:flex;gap:6px;overflow-x:auto;padding:4px 2px 8px;scroll-snap-type:x proximity;min-width:0}
.jp-pk-i{flex:none;width:66px;display:flex;flex-direction:column;align-items:center;gap:4px;text-decoration:none;color:#0f0f23;font-size:.7rem;font-weight:700;text-align:center;line-height:1.15;scroll-snap-align:start}
.jp-pk-i img{width:44px;height:44px;border-radius:11px;box-shadow:0 3px 8px rgba(15,15,35,.12)}
.jp-pk-i span{max-width:64px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
/* New Year as headlines on every screen (7 Dec 2026): tap one to open it */
.jp-ny.jp-ny-c{align-items:start}.jp-ny.jp-ny-c summary{pointer-events:auto;cursor:pointer;display:flex;justify-content:space-between;gap:8px}
.jp-ny.jp-ny-c summary:after{content:"";flex:none;width:7px;height:7px;margin:6px 2px 0 0;border-right:2px solid #0a8f78;border-bottom:2px solid #0a8f78;transform:rotate(45deg);transition:transform .15s}.jp-ny.jp-ny-c details[open] summary:after{transform:rotate(-135deg);margin-top:9px}.jp-ny.jp-ny-c summary b{font-weight:600;font-size:.95rem;line-height:1.35}
.jp-ny.jp-ny-c b{margin:0}.jp-ny.jp-ny-c details[open] summary{margin-bottom:3px}.jp-ny.jp-ny-c li{padding:11px 14px;align-items:flex-start}
@media (min-width:1000px){.jp-ny.jp-ny-c{grid-template-columns:repeat(4,minmax(0,1fr));max-width:none}}
@media (max-width:1099px){.jp-sts{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:999px){.jp-pls{grid-template-columns:repeat(2,minmax(0,1fr))}.jp-pk{grid-template-columns:1fr}}
@media (min-width:1500px){.jp-pls{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media (max-width:760px){.jp-sts{grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}.jp-st{padding:10px 11px}.jp-st-l{display:none}.jp-st-n{font-size:.92rem}.jp-st-k{font-size:1.25rem;letter-spacing:.02em}.jp-st-a{margin-top:.55rem}
.jp-st-save{font-size:.82rem;padding:7px 6px}.jp-st-sv,.jp-st-chk,.jp-pl-chk,.jp-pl-b{display:none}.jp-st .jp-pass-ask{padding:7px 9px;font-size:.76rem}
.jp-pl-chips{flex-wrap:nowrap;justify-content:flex-start;overflow-x:auto;padding-bottom:6px;margin:0 -2px 10px}
.jp-pls{grid-template-columns:1fr;gap:8px}.jp-pl{display:grid;grid-template-columns:minmax(0,1fr) auto;column-gap:10px;padding:10px 12px}.jp-pl>*{grid-column:1}.jp-pl-a{grid-column:2;grid-row:1/span 3;align-self:center;flex-direction:column;margin:0}
.jp-pk{padding:14px}.jp-pk h2{font-size:1.35rem}}
"""

# B377 (18 Dec 2026, owner: "make this look a little better ... the translucent background"): the More to plan box and
# the Save a Pocket Guide box as glass, like About, Contact and /pocket-guides (w193): mostly clear white over the washi,
# a bright top edge, a teal-to-red rim; the cards inside a lighter frosted white with a soft lift on hover.
GLASS_CSS = """
.jp-more,.jp-pgs-box{position:relative;isolation:isolate;background:radial-gradient(70% 40% at 15% 0%,rgba(255,255,255,.55),transparent 70%),linear-gradient(160deg,rgba(255,255,255,.5),rgba(255,255,255,.16) 50%,rgba(255,255,255,.32));border:1px solid rgba(255,255,255,.95);box-shadow:inset 0 2px 1px rgba(255,255,255,.95),inset 0 -1px 0 rgba(255,255,255,.7),inset 0 -18px 34px rgba(255,255,255,.35),0 26px 46px -26px rgba(15,15,35,.42),0 8px 18px -12px rgba(15,15,35,.18)}
.jp-more::before,.jp-pgs-box::before{content:"";position:absolute;inset:-1px;border-radius:inherit;padding:1px;pointer-events:none;z-index:2;background:linear-gradient(135deg,rgba(0,201,167,.75),rgba(255,255,255,.6) 30%,rgba(255,255,255,.2) 70%,rgba(233,69,96,.6));-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude}
.jp-mc,.jp-pg{background:rgba(255,255,255,.72);border:1px solid rgba(255,255,255,.95);box-shadow:inset 0 1px 0 #fff,0 10px 22px -14px rgba(15,15,35,.32);transition:transform .2s ease,box-shadow .2s ease}
.jp-mc:hover,.jp-pg:hover{transform:translateY(-2px);box-shadow:inset 0 1px 0 #fff,0 16px 28px -14px rgba(15,15,35,.38)}
.jp-mc-b li{border-top-color:rgba(15,15,35,.07)}.jp-pgs-sub:after{background:linear-gradient(90deg,rgba(0,201,167,.35),rgba(255,255,255,0))}
.jp-pgs-foot{border-top-color:rgba(15,15,35,.07)}.jp-pgs-all{background:rgba(255,255,255,.7)}
.jp-pg-s{display:inline-flex;align-items:center;justify-content:center;gap:6px;align-self:flex-start;white-space:nowrap;background:rgba(255,255,255,.85);color:#0a8f78!important;border:1.5px solid #00C9A7;font-size:.84rem;padding:6px 14px;box-shadow:none;transition:background .15s,color .15s}
.jp-pg-s svg{flex:none}.jp-pg-s:hover{background:#00C9A7;color:#fff!important}
@media (max-width:600px){.jp-pg-s{align-self:center;padding:6px 12px}}
@media (min-width:761px){.jp-more,.jp-pgs-box{-webkit-backdrop-filter:blur(3px) saturate(1.5);backdrop-filter:blur(3px) saturate(1.5)}}
@media (prefers-reduced-motion:reduce){.jp-mc,.jp-pg{transition:none}.jp-mc:hover,.jp-pg:hover{transform:none}}
"""
HERO_CSS += LOWER_CSS + SSN_CSS + PG_CSS + GLASS_CSS

HERO_CSS += (".jp-mini{position:fixed;left:0;right:0;top:72px;z-index:90;background:#FDF0F2 " + SEIGAIHA + ";border-bottom:1px solid #F3D3DA;"
 "box-shadow:0 10px 26px rgba(15,15,35,.10);transform:translateY(-130%);visibility:hidden;transition:transform .28s ease,visibility .28s}"
 ".jp-mini.on{transform:none;visibility:visible}"
 ".jp-mini-in{max-width:1320px;margin:0 auto;padding:8px 24px;display:grid;grid-template-columns:auto minmax(0,1fr) 150px;gap:18px;align-items:center}"
 ".jp-mini-t{margin:0;font-family:var(--font-display);font-size:1.7rem;line-height:1;color:#0f0f23;white-space:nowrap}"
 ".jp-mini-t span{font-family:'DM Sans',sans-serif;font-size:.78rem;font-weight:800;letter-spacing:.12em;color:#0a8f78;display:block;margin-bottom:4px}"
 ".jp-mini-t em{font-style:italic;color:#E94560}"
 ".jp-mini-f{display:flex;align-items:center;gap:8px;background:#fff;border:1.5px solid #BFEDE3;border-radius:999px;padding:4px 4px 4px 6px;box-shadow:0 4px 14px rgba(0,168,140,.08)}"
 ".jp-mini-f .av{flex:none;width:34px;height:34px;border-radius:50%;background:#E6FAF5;padding:3px}.jp-mini-f .av svg{width:100%;height:100%;display:block}"
 ".jp-mini-f input{flex:1;min-width:0;border:0;outline:0;font:inherit;font-size:16px;background:transparent;padding:8px 4px;color:#0f0f23}"
 ".jp-mini-f button{flex:none;font:inherit;font-weight:800;font-size:.92rem;border:0;border-radius:999px;padding:9px 16px;background:linear-gradient(135deg,#E94560,#ff6b85);color:#fff;cursor:pointer}"
 ".jp-mini-scene{position:relative;min-height:0;height:74px}"
 "@media (max-width:760px){.jp-mini-in{grid-template-columns:minmax(0,1fr) 96px;gap:4px 10px;padding:6px 24px 8px}"
 ".jp-mini-t{font-size:1.25rem}.jp-mini-t span{font-size:.66rem;margin-bottom:2px}.jp-mini-f{grid-column:1/-1;grid-row:2}.jp-mini-scene{height:52px;grid-row:1;grid-column:2}}"
 "@media (prefers-reduced-motion:reduce){.jp-mini{transition:none}}"
 "#plan,#arriving,#stations,#places,#pocket-hub{scroll-margin-top:200px}")
body = """<div class="page-wrapper">
    """ + hero_html() + """
    """ + HERO_JS + """
    """ + plan_html() + """
    """ + pocket_section() + """
    """ + places_html() + """
    """ + season_html() + """
</div>

"""
page = head + '<style id="jp-hero-css">' + HERO_CSS + '</style>\n' + nav + SAKURA_BG + '\n' + body + foot
for need in ('id="plan"', 'id="arriving"', 'id="stations"', "hub_japan", "</html>"):
    if need not in page:
        die("built page lacks " + need)

old = open(OUT, encoding="utf-8").read() if os.path.isfile(OUT) else ""
# w75 adds the Packy pop-up line after this script runs; ignore it when deciding whether the page changed
old = re.sub(r'<script src="/packy\.js(?:\?v=[0-9a-f]+)?"[^>]*></script>\n', "", old)
changed = old != page

# ---- sitemap
sm = open(SITEMAP, encoding="utf-8").read()
loc = "<loc>%s</loc>" % URL
if loc not in sm:
    entry = "  <url>\n    %s\n    <lastmod>%s</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>0.8</priority>\n  </url>\n" % (loc, TODAY)
    if sm.count("</urlset>") != 1:
        die("sitemap end not found")
    sm = sm.replace("</urlset>", entry + "</urlset>")
elif changed:
    sm = re.sub(r"(%s\s*<lastmod>)([0-9-]+)(</lastmod>)" % re.escape(loc),
                lambda m: m.group(1) + max(m.group(2), TODAY) + m.group(3), sm, count=1)

# ---- blog banner (shows while the Japan chip is selected)
BANNER = ('<div class="jp-hub-banner" id="jpHubBanner" hidden><b>Welcome to Japan.</b> Airports, stations, itineraries and Pocket Guides that work offline, all together. '
          '<a href="/japan">See every Japan guide &rarr;</a></div>\n'
          '<style>.jp-hub-banner{max-width:860px;margin:10px auto 6px;padding:12px 16px;background:#f0faf7;border-left:3px solid #00C9A7;border-radius:0 12px 12px 0;font-size:.98rem;line-height:1.5}'
          '.jp-hub-banner a{color:#0a8f78;font-weight:700;white-space:nowrap}</style>\n'
          "<script>(function(){var bar=document.getElementById('countryBar'),b=document.getElementById('jpHubBanner');if(!bar||!b)return;"
          "function sync(){var on=!bar.hidden&&!!bar.querySelector('.cty-btn.active[data-country=\"japan\"]');b.hidden=!on;}"
          "new MutationObserver(sync).observe(bar,{attributes:true,subtree:true,attributeFilter:['class','hidden']});sync();"
          # /blog?region=Asia&country=vietnam opens that region and country (links from the Japan hub's "somewhere else" row)
          "document.addEventListener('DOMContentLoaded',function(){var p=new URLSearchParams(location.search),r=p.get('region'),c=p.get('country');"
          "if(!r)return;var rb=document.querySelector('.filter-btn[data-region=\"'+r.replace(/[^A-Za-z ]/g,'')+'\"]');if(!rb)return;rb.click();"
          "if(c){var cb=document.querySelector('.cty-btn[data-country=\"'+c.replace(/[^a-z-]/g,'')+'\"]');if(cb)cb.click();}"
          "var f=document.querySelector('.filter-wrap')||rb;f.scrollIntoView({block:'start'});});"
          "})();</script>\n")
BANNER = "<!-- jp-hub-banner -->\n" + BANNER + "<!-- /jp-hub-banner -->\n"
_b = re.sub(r"<!-- jp-hub-banner -->\n.*?<!-- /jp-hub-banner -->\n", "", blog, flags=re.S)
_b = re.sub(r'<div class="jp-hub-banner" id="jpHubBanner".*?</script>\n', "", _b, flags=re.S)   # first version, no markers
m = re.search(r'<div class="country-bar" id="countryBar".*?</div>\n', _b, re.S)
if not m:
    die("country bar not found on blog.html")
_b = _b[:m.end()] + BANNER + _b[m.end():]
if _b != blog:
    blog = _b
    open(BLOG, "w", encoding="utf-8").write(blog)
    print("w73: banner updated on blog.html")

# ---- privacy policy: say what "Ask about Japan" does with a question (marker: id="ask-japan-privacy")
PRIV = os.path.join(PUB, "privacy-policy.html")
pv = open(PRIV, encoding="utf-8").read()
if 'id="ask-japan-privacy"' not in pv:
    a = '    <h3>Payment Information</h3>'
    if pv.count(a) != 1 or pv.count("<p>Last updated: November 22, 2026</p>") != 1:
        die("privacy policy anchors not found")
    pv = pv.replace(a, '    <h3 id="ask-japan-privacy">Questions to Packy</h3>\n'
                    '    <p>When you type a question into Packy, our Japan travel helper on our Japan page, the question is sent to Google\'s Gemini service, together with '
                    'the official-source notes it may answer from, to write the answer. We keep a log of the questions without your IP address, and with any '
                    'email address or phone number in the question removed, so we can see what travellers ask and improve our guides. Please do not type '
                    'personal details into it. We do not store the answers.</p>\n\n' + a, 1)
    pv = pv.replace("<p>Last updated: November 22, 2026</p>", "<p>Last updated: November 24, 2026</p>", 1)
    open(PRIV, "w", encoding="utf-8").write(pv)
    print("w73: privacy policy updated")

# ---- privacy policy: emails from Packy (marker: id="packy-email-privacy")
pv = open(PRIV, encoding="utf-8").read()
if 'id="packy-email-privacy"' not in pv:
    a = '    <h3>Payment Information</h3>'
    if pv.count(a) != 1:
        die("privacy policy anchor for Packy emails not found")
    pv = pv.replace(a, '    <h3 id="packy-email-privacy">Emails from Packy</h3>\n'
                    '    <p>If you ask Packy to email you your chat, we use your email address to send that one email from hello@packsmartapp.com, '
                    'and we keep a record of the request (your email address, the trip month if you chose one, and whether you said yes to trip tips) in our mailbox. '
                    'We send trip tips only if you said yes to them, and you can stop them at any time by replying "stop". '
                    'We do not sell or share your email address. If we move this list to an email service, it will be used for the same purpose only.</p>\n\n' + a, 1)
    open(PRIV, "w", encoding="utf-8").write(pv)
    print("w73: privacy policy: Packy emails")

# ---- privacy policy: the lucky cat's "Email me these words" uses the same Packy email (marker: packy-email-words, 26 Nov)
pv = open(PRIV, encoding="utf-8").read()
if "packy-email-words" not in pv and 'id="packy-email-privacy"' in pv:
    a = '<p>If you ask Packy to email you your chat, we use your email address to send that one email from hello@packsmartapp.com, '
    b = '<p><span id="packy-email-words"></span>If you ask Packy to email you your chat, or ask for the Japanese words from the lucky cat on our Japan page, we use your email address to send that one email from hello@packsmartapp.com, '
    if pv.count(a) != 1:
        die("privacy policy: Packy email sentence not found")
    pv = pv.replace(a, b, 1)
    pv = re.sub(r"<p>Last updated: [A-Za-z]+ \d+, 2026</p>", "<p>Last updated: November 26, 2026</p>", pv, count=1)
    open(PRIV, "w", encoding="utf-8").write(pv)
    print("w73: privacy policy: the cat's words email")

# ---- privacy policy: the trip-tips list is kept at MailerLite (marker: packy-email-mailerlite, 26 Nov)
pv = open(PRIV, encoding="utf-8").read()
if "packy-email-mailerlite" not in pv:
    a = ('We send trip tips only if you said yes to them, and you can stop them at any time by replying "stop". '
         'We do not sell or share your email address. If we move this list to an email service, it will be used for the same purpose only.')
    b = ('<span id="packy-email-mailerlite"></span>We send trip tips only if you said yes to them. When you say yes, we add your email address, '
         'your trip month (if you chose one), the destination, and a few topic tags based on what you asked Packy (for example "Shinkansen" or '
         '"Narita"; never your questions themselves) to MailerLite, the email service that sends our trip tips. You can stop them at any time '
         'with the unsubscribe link in every email, or by replying "stop". We do not sell your email address or share it with anyone else, and '
         'MailerLite uses it only to send our emails.')
    if pv.count(a) != 1:
        die("privacy policy: trip tips sentence not found")
    pv = pv.replace(a, b, 1)
    pv = re.sub(r"<p>Last updated: [A-Za-z]+ \d+, 2026</p>", "<p>Last updated: November 26, 2026</p>", pv, count=1)
    open(PRIV, "w", encoding="utf-8").write(pv)
    print("w73: privacy policy: MailerLite")

# ---- privacy policy: the remembered address and the "continue" link (marker: id="packy-email-remember", 25 Nov 2026)
if 'id="packy-email-remember"' not in pv:
    a = 'it will be used for the same purpose only.</p>\n'
    if pv.count(a) != 1:
        die("privacy policy anchor for the remembered Packy email not found")
    pv = pv.replace(a, a + '    <p id="packy-email-remember">So you can send an updated chat with one tap, Packy remembers the email address you used '
                    'in your own browser on that device (not on our servers); tap "Use another email" to make it forget it. '
                    'The "Continue this chat with Packy" button in the email carries your chat inside the link itself, '
                    'so the conversation is not stored on our servers.</p>\n', 1)
    open(PRIV, "w", encoding="utf-8").write(pv)
    print("w73: privacy policy: remembered Packy email")

if changed:
    open(OUT, "w", encoding="utf-8").write(page)
open(SITEMAP, "w", encoding="utf-8").write(sm)
print("w73 done. japan.html %s (%d plan, %d airport, %d station cards)." % (
    "written" if changed else "unchanged", len(PLAN), len(ARRIVE), len(STATIONS)))
