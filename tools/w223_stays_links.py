"""w223: banners into our where-to-stay pages (17 Dec 2026; B360 lines, B361 banners, owner: "most readers will definitely
miss it ... think of a proper small banner/image to attract people to click").

A small navy banner between ps-stays:start/end markers, before a fixed heading, on ten Japan articles: our own
drawing (the Tokyo skyline or the Alps over Hakuba, from tools/stays_scenes.py) with the area's name in Japanese,
a headline with the real hotel count, chips counted from the JSON (hotels per tier, how many say they hold bags,
how many have the airport bus at the door or their own shuttle) and one button. No prices, no partner.
- the Shinjuku, Shibuya, Tokyo Station and Ueno Station guides and the Asakusa article open their own area of
  /where-to-stay-in-tokyo (#shinjuku, #shibuya, #tokyostation, #ueno, #asakusa);
- the Japan travel guide (after its accommodation section), its from-India version, the 7-day itinerary (after
  "Where to Stay on a Budget") and the 10/14-day itinerary (end of "Plan the trip") open the Tokyo page;
- the Hakuba article (after "Arriving") opens /where-to-stay-in-hakuba.
It replaces the B360 text lines (ps-stays-link, ps-hkstays-link) and rewrites its own block when the JSON changes.
GA4 `stays_banner` with `from`. It also checks the other ways in: the hub's Tokyo tile (w73 MORE), /hotels (w191).

Idempotent. Re-run after w222 (new hotels change the counts) and after the generator of any page above
(w36/w38/w42/w58/w68/w112/w138/w141/w158 and the Japan guide's), then w69 (read times).
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
sys.path.insert(0, os.path.join(ROOT, "tools"))
from stays_scenes import skyline, mountains


def die(msg):
    print("ABORT w223: " + msg)
    sys.exit(1)


def load(name):
    d = json.load(open(os.path.join(ROOT, "tools", name), encoding="utf-8"))
    return d, [a for a in d["areas"] if a.get("live")]


TK, TK_LIVE = load("tokyo_stays.json")
HK, HK_LIVE = load("hakuba_stays.json")
WORDS = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}
NOBAGS = re.compile(r"(not stated|no\b|none)", re.I)


def chips(hs, bus_label):
    out = []
    for t, label in (("budget", "Budget"), ("premium", "Premium"), ("luxury", "Luxury")):
        n = sum(1 for h in hs if h["tier"] == t)
        if n:
            out.append("<b>%d</b> %s" % (n, label))
    bags = sum(1 for h in hs if not NOBAGS.match(h["luggage"]))
    if bags:
        out.append("<b>%d</b> hold your bags" % bags)
    bus = sum(1 for h in hs if h.get("limo"))
    if bus:
        out.append("<b>%d</b> %s" % (bus, bus_label))
    return out


CSS = ('<style>.ps-stb{display:grid;grid-template-columns:minmax(0,1fr);background:#0f0f23;color:#fff!important;'
       'border-radius:18px;overflow:hidden;text-decoration:none!important;margin:30px 0;box-shadow:0 10px 28px rgba(15,15,35,.18);'
       'transition:transform .15s,box-shadow .15s;font-family:"DM Sans",sans-serif}'
       '.ps-stb:hover{transform:translateY(-2px);box-shadow:0 14px 34px rgba(15,15,35,.26)}'
       '.ps-stb-sky{display:block;height:104px;position:relative;min-width:0}.ps-stb-sky svg{display:block;width:100%;height:100%}'
       '.ps-stb-jp{position:absolute;left:16px;bottom:8px;font-size:1.7rem;font-weight:700;line-height:1;color:#fff;'
       'text-shadow:0 2px 10px rgba(15,15,35,.8);letter-spacing:.04em}'
       '.ps-stb-b{display:block;padding:16px 18px 18px;min-width:0}'
       '.ps-stb-k{display:block;font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;color:#7ee8d3;font-weight:700}'
       '.ps-stb-h{display:block;font-size:1.18rem;line-height:1.25;margin:5px 0 11px;color:#fff;font-weight:700;text-wrap:balance}'
       '.ps-stb-c{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 14px}'
       '.ps-stb-c i{font-style:normal;font-size:.8rem;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);'
       'border-radius:99px;padding:4px 10px;color:#e6e6f4;white-space:nowrap}.ps-stb-c i b{color:#f5d27a}'
       '.ps-stb-go{display:inline-block;background:#E94560;color:#fff;font-weight:700;border-radius:99px;padding:10px 18px;font-size:.95rem}'
       '.ps-stb:hover .ps-stb-go{background:#d63a54}'
       '.ps-stb-n{display:block;font-size:.76rem;color:#a4a6c6;margin-top:11px;line-height:1.45}'
       '@media(min-width:700px){.ps-stb{grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr)}.ps-stb-sky{height:auto;min-height:220px}'
       '.ps-stb-jp{font-size:2.1rem;left:20px;bottom:14px}.ps-stb-b{padding:20px 22px}}</style>')


def banner(src, href, jp, kicker, headline, chip_list, go, scene, gid):
    sc = scene(gid, "ps-stb-svg")
    return ('<!--ps-stays:start-->%s<a class="ps-stb" href="%s" '
            'onclick="try{window.gtag&&gtag(\'event\',\'stays_banner\',{from:\'%s\'});}catch(e){}">'
            '<span class="ps-stb-sky">%s<span class="ps-stb-jp" lang="ja">%s</span></span>'
            '<span class="ps-stb-b"><span class="ps-stb-k">%s</span><span class="ps-stb-h">%s</span>'
            '<span class="ps-stb-c">%s</span><span class="ps-stb-go">%s &rarr;</span>'
            '<span class="ps-stb-n">Each hotel&rsquo;s walk, check-in and luggage help, read on its own website. '
            'No prices, no booking site. Reviewed every three months.</span></span></a><!--ps-stays:end-->'
            % (CSS, href, src, sc, jp, kicker, headline, "".join("<i>%s</i>" % c for c in chip_list), go))


def area_banner(slug, key, near):
    a = next((x for x in TK_LIVE if x["key"] == key), None)
    if not a:
        die("no live Tokyo stays area " + key)
    hs = a["hotels"]
    return banner(slug, "/where-to-stay-in-tokyo?src=art_%s#%s" % (slug, key), html.escape(a["jp"]),
                  "Where to stay &middot; %s" % html.escape(a["name"]),
                  "%d hotels near %s, budget to luxury" % (len(hs), near) if len({h["tier"] for h in hs}) == 3
                  else "%d hotels near %s" % (len(hs), near),
                  chips(hs, "with the airport bus"), "See the hotels in " + html.escape(a["name"]), skyline,
                  "psg" + slug)


def city_banner(slug):
    hs = [h for a in TK_LIVE for h in a["hotels"]]
    n = len(TK_LIVE)
    return banner(slug, "/where-to-stay-in-tokyo?src=art_%s" % slug, "東京", "Where to stay in Tokyo",
                  "%d hotels in %s areas, from Shinjuku to Asakusa" % (len(hs), WORDS.get(n, str(n))),
                  chips(hs, "with the airport bus"), "Pick your area", skyline, "psg" + slug)


def hakuba_banner(slug):
    hs = [h for a in HK_LIVE for h in a["hotels"]]
    names = [a["name"] for a in HK_LIVE]
    where = ", ".join(names[:-1]) + " and " + names[-1] if len(names) > 1 else names[0]
    return banner(slug, "/where-to-stay-in-hakuba?src=art_%s" % slug, "白馬", "Where to stay in Hakuba",
                  "%d hotels and lodges in %s" % (len(hs), where), chips(hs, "run their own shuttle"),
                  "See where to stay", mountains, "psg" + slug)


PAGES = [   # article, heading the banner goes before, banner
    ("shinjuku-station-guide", '<h2 id="daytrips">', area_banner("shinjuku", "shinjuku", "Shinjuku Station")),
    ("shibuya-station-guide", '<h2 id="getting-around">', area_banner("shibuya", "shibuya", "Shibuya Station")),
    ("tokyo-station-guide", '<h2 id="leaving">', area_banner("tokyostation", "tokyostation", "Tokyo Station and Ginza")),
    ("ueno-station-guide", '<h2 id="leaving">', area_banner("ueno", "ueno", "Ueno Station")),
    ("asakusa-senso-ji", '<h2 id="plan">', area_banner("asakusa", "asakusa", "Senso-ji")),
    ("japan-travel-packing-guide", '<h2 id="useful-apps">', city_banner("japan")),
    ("japan-travel-packing-guide-from-india", '<h2 id="apps">', city_banner("japan_india")),
    ("japan-7-day-itinerary-budget", '<h2 id="saving-tips">', city_banner("itin7")),
    ("japan-itinerary-10-14-days", '<h2 id="sources">', city_banner("itin14")),
    ("hakuba", '<h2 id="around">', hakuba_banner("hakuba")),
]

OLD = re.compile(r'<p class="ps-(?:hk)?stays-link"[^>]*>.*?</p>\n\n', re.S)
BLOCK = re.compile(r'<!--ps-stays:start-->.*?<!--ps-stays:end-->\n\n', re.S)
changed = 0
for slug, anchor, ban in PAGES:
    p = os.path.join(PUB, "blog", slug + ".html")
    s = open(p, encoding="utf-8").read()
    t = BLOCK.sub("", OLD.sub("", s))
    if t.count(anchor) != 1:
        die("%s: %s not found once" % (slug, anchor))
    t = t.replace(anchor, ban + "\n\n" + anchor)
    if t != s:
        open(p, "w", encoding="utf-8").write(t)
        changed += 1

CHECKS = [
    ("japan.html", 'href="/where-to-stay-in-tokyo?src=hub_plan"', "w73 (MORE)"),
    ("hotels.html", 'href="/where-to-stay-in-tokyo?src=hotels"', "w191"),
    ("hotels.html", 'href="/where-to-stay-in-hakuba?src=hotels"', "w191"),
]
for f, needle, who in CHECKS:
    if needle not in open(os.path.join(PUB, f), encoding="utf-8").read():
        die("%s has no %s: re-run %s" % (f, needle, who))
print("w223 done: %d page(s) changed, %d carry a banner" % (changed, len(PAGES)))
