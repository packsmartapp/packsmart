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

B363 (18 Dec 2026, owner: "Yes add banners to those five places"): also the Narita guide (the Tokyo page, "Just
landed?"), the Haneda guide (#shiodome, the monorail end), Golden Gai (#shinjuku), the Snow Monkey Park ("Going on to
Hakuba?"), the Japan hub (since B372 the "Where to stay" and "Where to eat" picture cards inside the "More to plan" box, filled into w73's slot, ps-stays2 markers) and the Tokyo,
Shinjuku, Shibuya and Ueno Pocket Guides (a card after the planner card on the Find tab, online only, GA4 pg_stays,
`?src=pk_<key>`).

Idempotent. Re-run after w73 (the hub), w93 (the Pocket Guides' planner card), w222 (new hotels change the counts) and after the generator of any page above
(w36/w38/w42/w58/w68/w112/w138/w141/w158 and the Japan guide's), then w69 (read times).
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
sys.path.insert(0, os.path.join(ROOT, "tools"))
from stays_scenes import skyline, mountains
import hero_scene as _hs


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
       '.ps-stb-ad{position:absolute;top:10px;right:10px;font-size:.7rem;font-weight:700;letter-spacing:.02em;color:#0f0f23;'
       'background:#f5d27a;border-radius:99px;padding:4px 10px;white-space:nowrap}'
       '.ps-stb-n{display:block;font-size:.76rem;color:#a4a6c6;margin-top:11px;line-height:1.45}'
       '@media(min-width:700px){.ps-stb{grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr)}.ps-stb-sky{height:auto;min-height:220px}'
       '.ps-stb-jp{font-size:2.1rem;left:20px;bottom:14px}.ps-stb-b{padding:20px 22px}}</style>')


def banner(src, href, jp, kicker, headline, chip_list, go, scene, gid):
    sc = scene(gid, "ps-stb-svg")
    return ('<!--ps-stays:start-->%s<a class="ps-stb" href="%s" '
            'onclick="try{window.gtag&&gtag(\'event\',\'stays_banner\',{from:\'%s\'});}catch(e){}">'
            '<span class="ps-stb-sky">%s<span class="ps-stb-jp" lang="ja">%s</span><span class="ps-stb-ad">Not an ad &middot; no affiliate links</span></span>'
            '<span class="ps-stb-b"><span class="ps-stb-k">%s</span><span class="ps-stb-h">%s</span>'
            '<span class="ps-stb-c">%s</span><span class="ps-stb-go">%s &rarr;</span>'
            '<span class="ps-stb-n">No hotel paid to be here, and we earn nothing if you book. We read each one&rsquo;s '
            'own website for the walk from the station, check-in and luggage help, and look again every three months.'
            '</span></span></a><!--ps-stays:end-->'
            % (CSS, href, src, sc, jp, kicker, headline, "".join("<i>%s</i>" % c for c in chip_list), go))


def area_banner(slug, key, near, kicker=None):
    a = next((x for x in TK_LIVE if x["key"] == key), None)
    if not a:
        die("no live Tokyo stays area " + key)
    hs = a["hotels"]
    return banner(slug, "/where-to-stay-in-tokyo?src=art_%s#%s" % (slug, key), html.escape(a["jp"]),
                  kicker or "Our picks &middot; %s" % html.escape(a["name"]),
                  "%d hotels we checked ourselves, near %s" % (len(hs), near),
                  chips(hs, "with the airport bus"), "See our %s picks" % html.escape(a["name"]), skyline,
                  "psg" + slug)


def city_banner(slug, kicker="Our picks &middot; where to stay in Tokyo"):
    hs = [h for a in TK_LIVE for h in a["hotels"]]
    n = len(TK_LIVE)
    return banner(slug, "/where-to-stay-in-tokyo?src=art_%s" % slug, "東京", kicker,
                  "%d hotels we checked ourselves, in %s areas from Shinjuku to Asakusa" % (len(hs), WORDS.get(n, str(n))),
                  chips(hs, "with the airport bus"), "Find your area", skyline, "psg" + slug)


def hakuba_banner(slug, kicker="Our picks &middot; where to stay in Hakuba"):
    hs = [h for a in HK_LIVE for h in a["hotels"]]
    names = [a["name"] for a in HK_LIVE]
    where = ", ".join(names[:-1]) + " and " + names[-1] if len(names) > 1 else names[0]
    return banner(slug, "/where-to-stay-in-hakuba?src=art_%s" % slug, "白馬", kicker,
                  "%d hotels and lodges we checked ourselves, in %s" % (len(hs), where), chips(hs, "run their own shuttle"),
                  "See our Hakuba picks", mountains, "psg" + slug)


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
    # B363 (18 Dec 2026, owner: "Yes add banners to those five places"): the airports, Golden Gai, the Snow Monkey Park
    ("narita-airport-guide", '<h2 id="facilities">', city_banner("narita", "Just landed? Where to stay in Tokyo")),
    ("haneda-airport-guide", '<h2 id="facilities">',
     area_banner("haneda", "shiodome", "Hamamatsucho, where the Haneda monorail ends", "Just landed? Stay by the monorail")),
    ("golden-gai-omoide-yokocho", '<h2 id="history">', area_banner("goldengai", "shinjuku", "Shinjuku Station")),
    ("jigokudani-snow-monkey-park", '<h2 id="plan">', hakuba_banner("monkey", "Going on to Hakuba?")),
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

# The Japan hub: since B371 (18 Dec 2026, owner: "the japan hub page is looking too long") one compact "Where to stay
# and eat" block right after the Plan section, in place of B363's two big banners: Tokyo and Hakuba, each with a Hotels
# and a Restaurants button (w224's pages; the live eats areas are counted from their JSON). w73 builds the hub: re-run after w73.
def eats_live(name):
    d = json.load(open(os.path.join(ROOT, "tools", name), encoding="utf-8"))
    return [a for a in d["areas"] if a.get("live") and a.get("places")]


def hub_card(cid, jp, title, scene, links):
    """Same markup as w73's mc_card (B372): a picture card inside the hub's "More to plan" box; CSS from w73."""
    return ('<div class="jp-mc" id="%s"><div class="jp-mc-pic" aria-hidden="true">%s<span class="jp-mc-jp" lang="ja">%s</span></div>'
            '<div class="jp-mc-b"><h3>%s</h3><ul>%s</ul><p class="jp-mc-n">Our own picks, not ads: nobody paid to be here, and we earn nothing if you book.</p></div></div>'
            % (cid, scene, jp, title, links))


def hub_link(href, name, line, event, key):
    return ('<li><a href="%s" onclick="try{window.gtag&&gtag(\'event\',\'%s\',{from:\'hub_%s\'});}catch(e){}">%s&nbsp;<i>&rarr;</i><small>%s</small></a></li>'
            % (href, event, key, name, line))


TK_EATS, HK_EATS = eats_live("tokyo_eats.json"), eats_live("hakuba_eats.json")
if not TK_EATS or not HK_EATS:
    die("no live where-to-eat area for Tokyo or Hakuba")


def eats_line(areas):
    n = sum(len(a["places"]) for a in areas)
    names = [a.get("short") or a["name"] for a in areas]
    where = ", ".join(names[:-1]) + " and " + names[-1] if len(names) > 1 else names[0]
    return "%d we checked in %s, by food" % (n, where)


tk_h = [h for a in TK_LIVE for h in a["hotels"]]
hk_h = [h for a in HK_LIVE for h in a["hotels"]]
hk_names = [a["name"] for a in HK_LIVE]
hk_where = ", ".join(hk_names[:-1]) + " and " + hk_names[-1] if len(hk_names) > 1 else hk_names[0]
hub_block = ('<!--ps-stays2:start-->'
             + hub_card("stay-eat", "宿", "Where to stay", skyline("pse_tokyo", "ps-se-svg"),
                        hub_link("/where-to-stay-in-tokyo?src=hub_stays", "Tokyo hotels",
                                 "%d in %s areas, budget to luxury" % (len(tk_h), WORDS.get(len(TK_LIVE), str(len(TK_LIVE)))), "stays_banner", "tokyo")
                        + hub_link("/where-to-stay-in-hakuba?src=hub_stays", "Hakuba hotels and lodges",
                                   "%d in %s" % (len(hk_h), hk_where), "stays_banner", "hakuba"))
             + hub_card("eat", "食", "Where to eat", _hs.scene("alley-night")[len(_hs.CSS):].replace('preserveAspectRatio="xMidYMax meet"', 'preserveAspectRatio="xMidYMax slice"'),
                        hub_link("/where-to-eat-in-tokyo?src=hub_eats", "Tokyo restaurants", eats_line(TK_EATS), "eats_link", "tokyo")
                        + hub_link("/where-to-eat-in-hakuba?src=hub_eats", "Hakuba restaurants", eats_line(HK_EATS), "eats_link", "hakuba"))
             + '<!--ps-stays2:end-->')
hp = os.path.join(PUB, "japan.html")
s = open(hp, encoding="utf-8").read()
t = re.sub(r'<!--ps-stays2:start-->.*?<!--ps-stays2:end-->', '<!--ps-stays2-slot-->', s, flags=re.S)
if t.count('<!--ps-stays2-slot-->') != 1:
    die("japan.html: the stays slot in More to plan (w73) not found once")
t = t.replace('<!--ps-stays2-slot-->', hub_block)
if t != s:
    open(hp, "w", encoding="utf-8").write(t)
    changed += 1

# The four Tokyo Pocket Guides (B363): a small card after "Plan the rest of your trip" on the Find tab, shown only
# online (the page needs the network), GA4 pg_stays.
PG_CSS = ('<style id="ps-pg-stay-css">#psStay{display:block;margin:12px 0 4px;border-radius:20px;overflow:hidden;background:#0f0f23;'
          'color:#fff;text-decoration:none;border:2px solid #1f2937}#psStay[hidden]{display:none}#psStay .sk{display:block;height:64px}#psStay .sk svg{display:block;width:100%;height:100%}'
          '#psStay .tx{display:flex;align-items:center;gap:10px;padding:10px 14px 12px}#psStay b{display:block;font-family:"Fredoka","Nunito",sans-serif;'
          'font-weight:600;font-size:1.02rem;line-height:1.2}#psStay small{display:block;font-size:.8rem;color:#c9cbe4;margin-top:2px;line-height:1.3}'
          '#psStay i{margin-left:auto;flex:none;font-style:normal;font:800 .8rem "Nunito",sans-serif;background:#E94560;color:#fff;'
          'border-radius:11px;padding:8px 10px;white-space:nowrap}</style>')
PG = [("tokyo", "tokyostation", "Tokyo Station and Ginza"), ("shinjuku", "shinjuku", "Shinjuku"),
      ("shibuya", "shibuya", "Shibuya"), ("ueno", "ueno", "Ueno")]
PGBLOCK = re.compile(r'<!-- ps-pg-stay -->.*?<!-- /ps-pg-stay -->\n', re.S)
for key, area, label in PG:
    a = next((x for x in TK_LIVE if x["key"] == area), None)
    if not a:
        die("no live Tokyo stays area " + area)
    tiers = [t for t in ("budget", "premium", "luxury") if any(h["tier"] == t for h in a["hotels"])]
    span = tiers[0] + " to " + tiers[-1] if len(tiers) > 1 else tiers[0] + " only"
    card = ('<!-- ps-pg-stay -->\n%s<a id="psStay" hidden href="/where-to-stay-in-tokyo?src=pk_%s#%s" '
            'onclick="try{if(window.pgTrack)pgTrack(\'pg_stays\',{from:\'%s\'});}catch(e){}">'
            '<span class="sk" aria-hidden="true">%s</span><span class="tx"><span><b>Our picks near %s</b>'
            '<small>%d hotels we checked, %s. Not an ad.</small></span><i>Hotels &rarr;</i></span></a>'
            '<script>(function(){var e=document.getElementById("psStay");function v(){e.hidden=!navigator.onLine;}v();'
            'addEventListener("online",v);addEventListener("offline",v);})();</script>\n<!-- /ps-pg-stay -->\n'
            % (PG_CSS, key, area, key, skyline("pgs" + key, "ps-pg-sky"), html.escape(label), len(a["hotels"]), span))
    pp = os.path.join(PUB, key + "-pocket.html")
    s = open(pp, encoding="utf-8").read()
    t = PGBLOCK.sub("", s)
    if t.count("<!-- /ps-pg-plan -->\n") != 1:
        die(key + "-pocket.html: the planner card (w93) not found once")
    t = t.replace("<!-- /ps-pg-plan -->\n", "<!-- /ps-pg-plan -->\n" + card)
    if t != s:
        open(pp, "w", encoding="utf-8").write(t)
        changed += 1

CHECKS = [
    ("hotels.html", 'href="/where-to-stay-in-tokyo?src=hotels"', "w191"),
    ("hotels.html", 'href="/where-to-stay-in-hakuba?src=hotels"', "w191"),
]
for f, needle, who in CHECKS:
    if needle not in open(os.path.join(PUB, f), encoding="utf-8").read():
        die("%s has no %s: re-run %s" % (f, needle, who))
print("w223 done: %d page(s) changed; %d articles, the Japan hub and %d Pocket Guides carry one" % (changed, len(PAGES), len(PG)))
