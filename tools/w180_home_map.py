"""
w180: the home page's world map (11 Dec 2026, owner: "an interactive world map, with nodes for the locations we cover
as destinations, and so the user clicks and goes to the relevant page", "the background and look of this page needs
some overhaul"). PROTOTYPE on a preview branch until the owner says otherwise.

What it does to public/index.html (between <!--ps-home-map:start--> and <!--ps-home-map:end-->, idempotent):
- replaces the old hero (the particle mesh, "Plan. Book. Pack.", "200+ destinations", the FREE badge) with a night map:
  every country we cover lit up with a dot; a tap opens a card with the country's drawn scene, its places, two quick
  facts quoted from its guide (w172 COUNTRIES, which checks them against the guide) and its pages;
- Japan, our biggest guide, opens a map of Japan with every place we have a page for (tools/home_map_places.json),
  its articles and Pocket Guides, filters (cities, day trips, airports, Pocket Guides) and a zoom for crowded areas;
- region buttons, a search box, a list of every destination as plain links (for readers without the map and for
  search engines), and a Japan band of its six entry pages;
- removes the particle script (it needed the old hero's canvas), moves the page to DM Sans (CLAUDE.md: the brand font;
  the page had Plus Jakarta Sans and Instrument Serif) and a warm paper background, the top menu dark over the map.
Writes public/images/scenes/<kind>.svg, each drawn scene (tools/hero_scene.py) as a small picture the cards load
only when opened.
Map shapes: tools/home_map_geo.json from tools/home_map_geo.mjs (Natural Earth, public domain, via world-atlas, ISC).
Links carry ?src=home_map (map cards), home_list (the list) or home_jp (the Japan band); GA4 event home_map
(action zoom, open, japan, link, search). Run: python3 tools/w180_home_map.py. Re-run after w172 changes a
country, after a new Japan page (add it to home_map_places.json), and before w137, w175 and w177.
"""
import ast, hashlib, html, json, os, re, sys

ROOT = os.getcwd()
sys.path.insert(0, os.path.join(ROOT, "tools"))
import home_plan_view  # noqa: E402  the trip planner's form and plan view
PV_DESTS = []
sys.path.insert(0, os.path.join(ROOT, "tools"))
import hero_scene  # noqa: E402

INDEX = os.path.join(ROOT, "public", "index.html")
SCENES = os.path.join(ROOT, "public", "images", "scenes")
START, END = "<!--ps-home-map:start-->", "<!--ps-home-map:end-->"


def die(msg):
    sys.exit("w180: " + msg)


def countries_cfg():
    """w172's COUNTRIES without running w172 (it patches pages when run)."""
    p = os.path.join(ROOT, "tools", "w172_country_look.py")
    t = ast.parse(open(p).read())
    n = [x for x in t.body if isinstance(x, ast.Assign) and getattr(x.targets[0], "id", "") == "COUNTRIES"][0]
    g = {"__file__": p}
    exec(compile(ast.Module(body=[x for x in t.body if x.end_lineno <= n.end_lineno], type_ignores=[]), p, "exec"), g)
    return g["COUNTRIES"]


JP_SCENE = {
    "tokyo": "shibuya-scramble", "narita": "passport-arrival", "haneda": "passport-arrival", "kamakura": "kamakura-daibutsu",
    "nikko": "nikko-shinkyo", "hakone": "hakone-ropeway", "fuji": "fuji-lake", "kusatsu": "kusatsu-yubatake",
    "monkeys": "snow-monkeys", "hakuba": "alps-snow", "matsumoto": "matsumoto-night", "kamikochi": "kamikochi-kappabashi",
    "alpine": "snow-wall", "takayama": "old-town-dusk", "shirakawago": "gassho-snow", "kanazawa": "tsuzumi-dusk",
    "fukui": "dino-dome", "nagoya": "nagoya-castle-dusk", "kyoto": "inari-bamboo", "nara": "nara-deer-pagoda",
    "osaka": "shinkansen-night", "kix": "passport-arrival", "arima": "arima-kinsen", "himeji": "himeji-white",
    "kinosaki": "kinosaki-willow", "hiroshima": "dome-dawn", "miyajima": "torii", "fukuoka": "yatai",
    "dazaifu": "plum-shrine", "beppu": "onsen", "kumamoto": "castle-dawn", "nagasaki": "harbour-night",
    "ginzan": "ginzan-night", "hakodate": "hakodate-night", "sapporo": "snowfes-odori", "otaru": "otaru-canal",
    "chitose": "passport-arrival", "okinawa": "okinawa-shisa",
}
# the area a Japan place belongs to, for the Japan filters
DAYTRIP_TYPES = ("cities", "trips", "air", "pocket")
REGION_OF = {"Europe": "europe", "Asia": "asia", "Middle East": "mideast", "Caucasus": "mideast",
             "North America": "americas", "Central America": "americas", "Oceania": "oceania"}
REGIONS = [("world", "World"), ("europe", "Europe"), ("asia", "Asia"), ("mideast", "Middle East"),
           ("americas", "Americas"), ("oceania", "Oceania")]
REGION_TITLE = {"europe": "Europe", "asia": "Asia", "mideast": "Middle East and the Caucasus",
                "americas": "The Americas", "oceania": "Australia and New Zealand"}


def write_scene(kind):
    s = hero_scene.scene(kind)
    i = s.index('<div class="ps-scene" aria-hidden="true">') + len('<div class="ps-scene" aria-hidden="true">')
    s = s[i:]
    assert s.endswith("</svg></div>"), kind
    s = s[: -len("</div>")]
    land_end = s.index("</svg>") + len("</svg>")
    land, fg = s[:land_end], s[land_end:]
    land = land.replace("<svg ", '<svg x="0" y="60" width="1000" height="200" ', 1)
    fg = re.sub(r'^<svg viewBox="0 0 1000 200"', '<svg x="0" y="60" width="1000" height="200" viewBox="0 0 1000 200"', fg)
    assert fg.startswith('<svg x="0" y="60"'), kind
    out = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 260" preserveAspectRatio="xMidYMax slice">'
           '<defs><linearGradient id="hmSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f0f23"/>'
           '<stop offset=".6" stop-color="#1a1a3e"/><stop offset="1" stop-color="#33285a"/></linearGradient></defs>'
           '<rect width="1000" height="260" fill="url(#hmSky)"/>' + land + fg + "</svg>")
    os.makedirs(SCENES, exist_ok=True)
    p = os.path.join(SCENES, kind + ".svg")
    old = open(p).read() if os.path.exists(p) else None
    if old != out:
        open(p, "w").write(out)
    return "/images/scenes/%s.svg" % kind


def text(s):
    """w172 strings carry entities; plain text for JSON."""
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def build():
    places = json.load(open(os.path.join(ROOT, "tools", "home_map_places.json")))
    geo = json.load(open(os.path.join(ROOT, "tools", "home_map_geo.json")))
    C = countries_cfg()
    world, japan = geo["world"], geo["japan"]

    countries = []
    for c in places["countries"]:
        if c.get("japan"):
            continue
        g = C.get(c["guide"]) or die("no w172 entry for " + c["guide"])
        for path, _ in c["pages"]:
            if not os.path.exists(os.path.join(ROOT, "public", path.lstrip("/") + ".html")):
                die("missing page " + path)
        if c.get("hub") and not os.path.exists(os.path.join(ROOT, "public", c["hub"][0].lstrip("/") + ".html")):
            die("missing hub " + c["hub"][0])
        q = g["quick"][:2]
        countries.append({
            "k": c["key"], "iso": str(c["iso"]).zfill(3), "name": g["name"], "region": REGION_OF[g["region"]],
            "places": text(g["places"]), "scene": write_scene(g["scene"]), "c": "#" + g["c2"],
            "facts": [[text(x[1]), text(x[2]), c["guide"] and "/blog/%s#%s" % (c["guide"], x[3])] for x in q],
            "pages": c["pages"], "dot": world["dots"][c["key"]], "hub": c.get("hub"), "lab": c.get("lab"),
        })
    jp_places = []
    pocket = 0
    for p in places["japan"]:
        for path, _ in p["pages"]:
            if not os.path.exists(os.path.join(ROOT, "public", path.lstrip("/") + ".html")):
                die("missing page " + path)
        types = []
        if p.get("air"):
            types.append("air")
        elif p.get("big") or any("station-guide" in x[0] for x in p["pages"]):
            types.append("cities")
        else:
            types.append("trips")
        if any(x[0].endswith("-pocket") for x in p["pages"]):
            types.append("pocket")
            pocket += sum(1 for x in p["pages"] if x[0].endswith("-pocket"))
        jp_places.append({"k": p["key"], "name": p["name"], "jp": p["jp"], "dot": japan["dots"][p["key"]],
                          "big": bool(p.get("big")), "air": bool(p.get("air")), "t": types,
                          "scene": write_scene(JP_SCENE[p["key"]]), "pages": p["pages"]})
    global PV_DESTS
    PV_DESTS = home_plan_view.dest_list(countries, jp_places)
    jp_articles = len([f for f in os.listdir(os.path.join(ROOT, "public", "blog"))
                       if f.endswith(".html") and 'data-country="japan"' in open(os.path.join(ROOT, "public", "blog", f)).read()])
    n_countries = len(countries) + 1
    # the Thailand Pocket Guides (w207, w208) count in the hero line too, not on the Japan map (16 Dec 2026, B309)
    TH_POCKET = sum(1 for k in ("bkk", "dmk", "hkt", "cnx") if os.path.isfile(os.path.join(ROOT, "public", k + "-pocket.html")))
    if pocket != 17:
        die("expected 17 Pocket Guides on the Japan map, found %d" % pocket)

    # ---- the world map ----
    cpaths = "".join('<path class="hm-c" data-k="%s" d="%s"/>' % (c["k"], world["countries"][c["iso"]])
                     for c in countries if c["iso"] in world["countries"])
    jpath = '<path class="hm-c hm-cjp" data-k="jp" d="%s"/>' % world["countries"]["392"]
    # a country with a hub (Thailand) gets a label like Japan's, out in the sea below-left, drawn above the other dots
    # (16 Dec 2026, B326, owner: "how does a user come to Thailand hub from here"); a tap on it opens the country card
    def hublab(c):
        wd = 18 + 7 * len(c["name"])   # the country's name, not "hub" (owner, 17 Dec 2026)
        # "lab": "up" (South Korea, B342) draws the label above-left: below-left would sit on China and its dot
        line, ry = ("M-2 -4L-24 -40", -62) if c.get("lab") == "up" else ("M-2 4L-24 48", 46)
        return ('<g class="hm-hl" data-k="%s" transform="translate(%s %s)"><g class="hm-ds"><g class="hm-jlab hm-hlab">'
                '<path class="hm-hline" d="%s"/><rect x="%d" y="%d" width="%d" height="22" rx="11"/>'
                '<text x="%d" y="%d">%s</text></g></g></g>'
                % (c["k"], c["dot"][0], c["dot"][1], line, -14 - wd, ry, wd, -14 - wd + 9, ry + 15, html.escape(c["name"])))
    hublabs = "".join(hublab(c) for c in countries if c.get("hub"))
    dots = "".join(
        '<g class="hm-dot%s" data-k="%s" transform="translate(%s %s)"><g class="hm-ds"><circle class="hm-hit" r="14"/>'
        '<circle class="hm-pulse" r="5"/><circle class="hm-core" r="3.4"/></g></g>'
        % (" hm-dhub" if c.get("hub") else "", c["k"], c["dot"][0], c["dot"][1])
        for c in countries)
    jx, jy = world["dots"]["jp"]
    jdot = ('<g class="hm-dot hm-djp" data-k="jp" transform="translate(%s %s)"><g class="hm-ds"><circle class="hm-hit" r="22"/>'
            '<circle class="hm-pulse" r="9"/><circle class="hm-core" r="5.5"/>'
            '<g class="hm-jlab"><rect x="-128" y="-38" width="118" height="24" rx="12"/><text x="-118" y="-21">Japan · %d guides</text></g></g></g>'
            % (jx, jy, jp_articles))
    wsvg = ('<svg id="hmWorld" class="hm-svg" viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid meet" role="img" '
            'aria-label="World map: the %d countries with PackSmart guides are lit up">'
            '<path class="hm-rest" d="%s"/>%s%s<g class="hm-dots">%s%s%s</g></svg>'
            % (world["w"], world["h"], n_countries, world["rest"], cpaths, jpath, dots, jdot, hublabs))

    # ---- the Japan map ----
    ib = japan["inset"]
    jdots = "".join(
        '<g class="hm-dot hm-jd%s%s" data-k="%s" data-t="%s" transform="translate(%s %s)"><g class="hm-ds">'
        '<circle class="hm-hit" r="13"/><circle class="hm-core" r="%s"/>%s'
        '<text class="hm-pl" x="9" y="4">%s</text></g></g>'
        % (" hm-big" if p["big"] else "", " hm-air" if p["air"] else "", p["k"], " ".join(p["t"]), p["dot"][0], p["dot"][1],
           "5" if p["big"] else "3.6",
           '<circle class="hm-pulse" r="7"/>' if p["big"] else "", html.escape(p["name"]))
        for p in sorted(jp_places, key=lambda p: p["big"]))
    jsvg = ('<svg id="hmJapan" class="hm-svg" viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid meet" role="img" '
            'aria-label="Map of Japan with the %d places we have guides for" hidden>'
            '<path class="hm-near" d="%s"/><path class="hm-jland" d="%s"/>'
            '<rect class="hm-inset" x="%s" y="%s" width="%s" height="%s" rx="10"/>'
            '<text class="hm-insetl" x="%s" y="%s">Okinawa</text><path class="hm-jland" d="%s"/>'
            '<g class="hm-dots">%s</g></svg>'
            % (japan["w"], japan["h"], len(jp_places), japan["near"], japan["land"], ib[0][0], ib[0][1],
               ib[1][0] - ib[0][0], ib[1][1] - ib[0][1], ib[0][0] + 10, ib[0][1] + 18, japan["oki"], jdots))

    # region boxes from the dots (world units)
    boxes = {"world": [0, 0, world["w"], world["h"]]}
    for r in REGION_TITLE:
        pts = [c["dot"] for c in countries if c["region"] == r]
        x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
        y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
        pad = max(28, 0.18 * max(x1 - x0, y1 - y0))
        boxes[r] = [round(x0 - pad, 1), round(y0 - pad, 1), round(x1 - x0 + 2 * pad, 1), round(y1 - y0 + 2 * pad, 1)]

    data = {"countries": countries, "japan": jp_places, "boxes": boxes, "jbox": world["japanBox"],
            "jsize": [japan["w"], japan["h"]], "wsize": [world["w"], world["h"]]}

    chips = "".join('<button type="button" class="hm-chip%s" data-r="%s">%s</button>' % (" on" if k == "world" else "", k, v)
                    for k, v in REGIONS)
    chips += '<button type="button" class="hm-chip hm-chipjp" data-r="japan"><span aria-hidden="true">●</span> Japan</button>'
    jchips = "".join('<button type="button" class="hm-chip%s" data-f="%s">%s</button>' % (" on" if k == "all" else "", k, v)
                     for k, v in [("all", "All"), ("cities", "Cities"), ("trips", "Day trips"), ("air", "Airports"),
                                  ("pocket", "Pocket Guides")])

    # the plain list
    groups = []
    for r, title in REGION_TITLE.items():
        items = "".join('<li><a href="%s?src=home_list">%s</a></li>' % ((c["hub"] or c["pages"][0])[0], html.escape(c["name"]))
                        for c in sorted((c for c in countries if c["region"] == r), key=lambda c: c["name"]))
        groups.append('<div class="hm-lg"><h3>%s</h3><ul>%s</ul></div>' % (title, items))
    jp_list = ('<div class="hm-lg hm-lgjp"><h3>Japan</h3><ul><li><a href="/japan?src=home_list">The Japan hub</a></li>'
               '<li><a href="/pocket-guides?src=home_list">Pocket Guides</a></li>'
               '<li><a href="/blog/japan-itinerary-10-14-days?src=home_list">10 and 14-day itinerary</a></li>'
               '<li><a href="/blog/japan-7-day-itinerary-budget?src=home_list">7-day itinerary</a></li></ul></div>')
    extra = ('<div class="hm-lg"><h3>Packing lists</h3><ul>'
             '<li><a href="/blog/europe-travel-packing-list?src=home_list">Europe packing list</a></li>'
             '<li><a href="/blog/winter-travel-packing-list?src=home_list">Winter packing list</a></li>'
             '<li><a href="/blog/carry-on-packing-list?src=home_list">Carry-on packing list</a></li>'
             '<li><a href="/blog/international-travel-checklist?src=home_list">Trip checklist</a></li></ul></div>')
    for p in ["blog/winter-travel-packing-list", "blog/carry-on-packing-list", "blog/international-travel-checklist",
              "pocket-guides", "japan", "japan-budget", "blog/japan-cherry-blossoms-2027",
              "blog/do-i-need-a-visa-for-japan", "japan-phrasebook"]:
        if not os.path.exists(os.path.join(ROOT, "public", p + ".html")):
            die("missing page /" + p)

    jp_tiles = [
        ("/japan", "route-stops", "Start here", "The Japan hub", "Every guide, by place and season"),
        ("/pocket-guides", "shibuya-scramble", "Works offline", "Pocket Guides", "17 airports and stations, no app"),
        ("/japan-budget", "shinkansen-night", "In yen", "Trip cost calculator", "Your trip, priced item by item"),
        ("/blog/japan-cherry-blossoms-2027", "sakura-river", "Spring 2027", "Cherry blossoms", "When they bloom, city by city"),
        ("/blog/do-i-need-a-visa-for-japan", "passport-arrival", "Check in a minute", "Do I need a visa?", "Your passport and where you live"),
        ("/japan-phrasebook", "genkan", "Tap to hear", "Japanese with Fuku", "The words you need, one lesson at a time"),
    ]
    tiles = "".join(
        '<a class="hm-jt" href="%s?src=home_jp"><img src="%s" alt="" loading="lazy" width="1000" height="260">'
        '<span class="hm-jtk">%s</span><b>%s</b><span>%s</span></a>' % (h, write_scene(s), k, t, d)
        for h, s, k, t, d in jp_tiles)

    block = (START + '<section class="hm" id="heroSection" aria-labelledby="hmTitle"><div class="hm-sky" aria-hidden="true"><i></i><i></i><b><i></i><i></i></b></div><div class="hm-in">'
             '<div class="hm-top"><div class="hm-head">'
             '<p class="hm-kick">%d countries &middot; %d Japan guides &middot; %d Pocket Guides</p>'
             '<h1 id="hmTitle">Where to next?</h1>'
             '<p class="hm-sub">Tap a country for its packing list, itinerary and what to know before you go.</p></div>'
             '<form class="hm-search" role="search" autocomplete="off"><label for="hmQ">Find a place</label>'
             '<input id="hmQ" type="search" placeholder="A country, or a city in Japan" aria-controls="hmSug" aria-autocomplete="list">'
             '<ul id="hmSug" role="listbox" hidden></ul></form></div>'
             '<div class="hm-chips" id="hmChips" role="group" aria-label="Zoom the map">%s</div>'
             '<div class="hm-stage" id="hmStage"><p class="hm-load" id="hmLoad">Loading the map&hellip;</p>'
             '<div class="hm-jbar" id="hmJbar" hidden><button type="button" class="hm-back" id="hmBack">&larr; World</button>'
             '<div class="hm-jt1"><b>Japan</b> <span lang="ja">日本</span></div>'
             '<div class="hm-chips hm-jf" role="group" aria-label="Show on the map">%s</div>'
             '<a class="hm-hub" href="/japan?src=home_map">Open the Japan hub &rarr;</a></div>'
             '<button type="button" class="hm-out" id="hmOut" hidden>Zoom out</button>'
             '<div class="hm-tip" id="hmTip" hidden></div>'
             '<aside class="hm-card" id="hmCard" hidden aria-live="polite"></aside></div>'
             '<p class="hm-hint" id="hmHint"><span id="hmSpinTip">Drag the map sideways to turn the world.</span></p>'
             '<button type="button" class="ht-btn" id="hmTour">Take the 30-second tour with Packy</button>'
             '<script src="/home-tour.js?v=%s" defer></script>'
             '</div></section>'
             '<section class="hm-jp" id="japan-start" aria-labelledby="hmJpT"><div class="hm-wrap">'
             '<p class="hm-eye">Going to Japan?</p><h2 id="hmJpT">Six places to start</h2><div class="hm-jts">%s</div></div></section>'
             '<section class="hm-list" id="destinations" aria-labelledby="hmListT"><div class="hm-wrap">'
             '<h2 id="hmListT">All destinations</h2><div class="hm-lgs">%s%s%s</div></div></section>'
             % (n_countries, jp_articles, pocket + TH_POCKET, chips, jchips, tour_v(), tiles, jp_list,
                "".join(groups), extra)
             + "<style id=\"hm-css\">" + CSS + LOWER_CSS + TOUR_CSS + "</style><script id=\"hm-js\">" + JS.replace("__MAPURL__", map_url(wsvg, jsvg, data))
             + "</script>" + END)
    return block


# Packy's tour button (B200): the tour itself is the hand-written public/home-tour.js, loaded with ?v=<hash>
TOUR_CSS = (".ht-btn{display:inline-flex;align-items:center;gap:8px;margin-top:12px;min-height:42px;padding:6px 16px 6px 6px;border-radius:999px;"
            "border:1px solid rgba(255,255,255,.28);background:rgba(255,255,255,.08);color:#fff;font:700 .92rem/1 'DM Sans',sans-serif;cursor:pointer;transition:background .2s}"
            ".ht-btn:hover,.ht-btn:focus-visible{background:rgba(255,255,255,.16)}"
            ".ht-btn svg{width:30px;height:30px;flex:0 0 30px;background:#fff;border-radius:9px}"
            ".ht-btn:not(:has(svg)){padding-left:16px}")


def tour_v():
    p = os.path.join(ROOT, "public", "home-tour.js")
    if not os.path.exists(p):
        die("public/home-tour.js missing")
    return hashlib.sha1(open(p, "rb").read()).hexdigest()[:10]


def map_url(wsvg, jsvg, data):
    """The map shapes and place data, loaded after the page's text (owner, 11 Dec 2026)."""
    body = json.dumps({"world": wsvg, "japan": jsvg, "data": data}, ensure_ascii=False, separators=(",", ":"))
    p = os.path.join(ROOT, "public", "home-map.json")
    if not os.path.exists(p) or open(p).read() != body:
        open(p, "w").write(body)
    return "/home-map.json?v=" + hashlib.sha1(body.encode()).hexdigest()[:10]


CSS = r"""
:root{--font-display:'DM Sans',sans-serif;--font-body:'DM Sans',sans-serif;--bg:#f7f2ea;--hm-ink:#0f0f23;--hm-sea:#13142e;--hm-land:#2c2f5e;--hm-lit:#e9d8a6}
html,body{background:#f7f2ea}
.mesh-bg{display:none}
.hm,.hm-jp,.hm-list{position:relative;z-index:1}
body{font-family:'DM Sans',sans-serif}
.nav,.nav.scrolled{background:rgba(15,15,35,.94);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border-bottom:1px solid rgba(255,255,255,.08)}
.hm [hidden],.hm-card[hidden]{display:none!important}
.nav .nav-brand,.nav .nav-links>a:not(.nav-cta-btn),.nav .nav-links .nav-dd-top{color:#fff}
.nav-links>a:not(.nav-cta-btn):hover,.nav-dd-top:hover{color:#5ee6cc}
.mobile-menu-btn span{background:#fff}
/* the phone menu on the dark bar (owner, 12 Dec 2026, screen video: the page showed through it and its links were dark grey on navy): solid navy, no nested blur, white links */
@media (max-width:1024px){.nav-links.open{background:#0f0f23!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important;border-bottom-color:rgba(255,255,255,.08)}.nav-links.open a:not(.nav-cta-btn),.nav-links.open .nav-dd-top{color:#fff!important}.nav-links.open .nav-dd-menu a.nav-dd-all{color:#5ee6cc!important}}
.hm{background:radial-gradient(120% 90% at 70% 10%,#24275a 0%,#13142e 55%,#0b0b1d 100%);color:#fff;padding:96px max(4vw,16px) 28px;position:relative;overflow:hidden}
.hm-in{max-width:1240px;margin:0 auto;position:relative}
.hm-top{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;flex-wrap:wrap}
.hm-head{min-width:0;max-width:640px}
.hm-kick{margin:0 0 10px;font-size:.85rem;font-weight:700;letter-spacing:.02em;color:#5ee6cc}
.hm h1{font-family:'DM Sans',sans-serif;font-size:clamp(2.3rem,5.4vw,3.6rem);line-height:1.02;letter-spacing:-.03em;margin:0;font-weight:700;color:#fff}
.hm-sub{margin:12px 0 0;font-size:1.08rem;line-height:1.5;color:#c9cbe6;max-width:34em}
.hm-search{position:relative;flex:0 1 340px;min-width:0}
.hm-search label{display:block;font-size:.8rem;font-weight:700;color:#c9cbe6;margin-bottom:6px}
.hm-search input{width:100%;box-sizing:border-box;font:inherit;font-size:1rem;padding:12px 16px;border-radius:999px;border:1px solid rgba(255,255,255,.18);background:rgba(255,255,255,.08);color:#fff;outline:none}
.hm-search input::placeholder{color:#9ea1c8}
.hm-search input:focus{border-color:#00C9A7;background:rgba(255,255,255,.12)}
#hmSug{position:absolute;left:0;right:0;top:100%;margin:6px 0 0;padding:6px;list-style:none;background:#fff;border-radius:14px;box-shadow:0 18px 40px rgba(0,0,0,.35);z-index:30;max-height:300px;overflow:auto}
#hmSug li{padding:9px 12px;border-radius:9px;color:#0f0f23;cursor:pointer;font-size:.95rem;display:flex;justify-content:space-between;gap:10px}
#hmSug li small{color:#6c757d}
#hmSug li[aria-selected=true],#hmSug li:hover{background:#e9faf5}
.hm-chips{display:flex;gap:8px;flex-wrap:wrap;margin:22px 0 12px}
.hm-chip{font:inherit;font-size:.88rem;font-weight:600;padding:7px 14px;border-radius:999px;border:1px solid rgba(255,255,255,.2);background:transparent;color:#dfe1f5;cursor:pointer}
.hm-chip:hover{border-color:#5ee6cc;color:#fff}
.hm-chip.on{background:#00C9A7;border-color:#00C9A7;color:#0f0f23}
.hm-chipjp{border-color:rgba(233,69,96,.7);color:#fff}.hm-chipjp span{color:#E94560}
.hm-chipjp.on{background:#E94560;border-color:#E94560;color:#fff}.hm-chipjp.on span{color:#fff}
.hm-stage{position:relative;isolation:isolate;width:100%;aspect-ratio:1000/496;max-height:calc(100vh - 300px);min-height:340px;border-radius:22px;background:radial-gradient(80% 70% at 50% 45%,#16305a 0%,#0f1f3f 60%,#0c1733 100%);box-shadow:inset 0 0 0 1px rgba(255,255,255,.06);overflow:hidden;touch-action:manipulation}
.hm-stage.is-jp{aspect-ratio:auto;height:min(78vh,720px)}
.hm-load{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;margin:0;color:#9ea1c8;font-size:.95rem;padding:16px;text-align:center}
.hm-svg{position:absolute;inset:0;width:100%;height:100%;display:block}
/* the ocean: a deeper sea blue than the page and a soft light that moves slowly across (no wave marks: three kinds tried and dropped by the owner, 12 Dec 2026) (owner, 12 Dec 2026: "the oceans can have a slightly different color and animated - subtle") */
.hm-stage::after{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;background:radial-gradient(38% 55% at 50% 50%,rgba(70,170,230,.16),transparent 70%);animation:hmLight 18s ease-in-out infinite alternate;will-change:transform}
/* planes flying over the map's sea, behind the land (owner, 12 Dec 2026: "I want these planes, and the other pink color to float in the background of the map"); the same planes as the page background, each layer moved by one tile so the loop has no seam */
.hm-sky{position:absolute;inset:0;overflow:hidden;pointer-events:none;z-index:0;opacity:.45}
.hm-sky i{position:absolute;will-change:transform}
.hm-sky>i:nth-child(1),.hm-sky b i:nth-child(1){left:-600px;top:0;width:calc(100% + 600px);height:calc(100% + 500px);background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='600' height='500' viewBox='0 0 600 500'%3E%3Cg fill='%235ee6cc'%3E%3Ccircle cx='317.7' cy='150.2' r='1.3' fill-opacity='0.60'/%3E%3Ccircle cx='310.8' cy='156.0' r='1.3' fill-opacity='0.53'/%3E%3Ccircle cx='303.9' cy='161.8' r='1.3' fill-opacity='0.46'/%3E%3Ccircle cx='297.0' cy='167.5' r='1.3' fill-opacity='0.39'/%3E%3Ccircle cx='290.1' cy='173.3' r='1.3' fill-opacity='0.32'/%3E%3Ccircle cx='283.1' cy='179.1' r='1.3' fill-opacity='0.25'/%3E%3Ccircle cx='276.2' cy='184.8' r='1.3' fill-opacity='0.18'/%3E%3C/g%3E%3Cg transform='translate(330 140) rotate(-39.8) scale(1.15)' fill='%235ee6cc' fill-opacity='.75'%3E%3Cpath d='M-9 0 L6 -1.6 L9 0 L6 1.6 Z'/%3E%3Cpath d='M-1 0 L-5 -7 L-2 -7 L4 0 L-2 7 L-5 7 Z'/%3E%3Cpath d='M-8 0 L-10 -3.5 L-8.5 -3.5 L-6 0 L-8.5 3.5 L-10 3.5 Z'/%3E%3C/g%3E%3C/svg%3E") 120px 60px/600px 500px;animation:hmFlyA 60s linear infinite}
.hm-sky>i:nth-child(2),.hm-sky b i:nth-child(2){left:0;top:-390px;width:calc(100% + 1050px);height:calc(100% + 390px);background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='1050' height='390' viewBox='0 0 1050 390'%3E%3Cg fill='%23ff7a93'%3E%3Ccircle cx='535.0' cy='224.4' r='1.3' fill-opacity='0.60'/%3E%3Ccircle cx='543.4' cy='221.3' r='1.3' fill-opacity='0.53'/%3E%3Ccircle cx='551.9' cy='218.2' r='1.3' fill-opacity='0.46'/%3E%3Ccircle cx='560.3' cy='215.0' r='1.3' fill-opacity='0.39'/%3E%3Ccircle cx='568.7' cy='211.9' r='1.3' fill-opacity='0.32'/%3E%3Ccircle cx='577.2' cy='208.8' r='1.3' fill-opacity='0.25'/%3E%3Ccircle cx='585.6' cy='205.6' r='1.3' fill-opacity='0.18'/%3E%3C/g%3E%3Cg transform='translate(520 230) rotate(159.6) scale(1.15)' fill='%23ff7a93' fill-opacity='.7'%3E%3Cpath d='M-9 0 L6 -1.6 L9 0 L6 1.6 Z'/%3E%3Cpath d='M-1 0 L-5 -7 L-2 -7 L4 0 L-2 7 L-5 7 Z'/%3E%3Cpath d='M-8 0 L-10 -3.5 L-8.5 -3.5 L-6 0 L-8.5 3.5 L-10 3.5 Z'/%3E%3C/g%3E%3C/svg%3E") 300px 0/1050px 390px;animation:hmFlyB 80s linear infinite}
/* more planes in the left margin of wide screens (owner, 12 Dec 2026: "bring some on this side as well"), the same tiles shifted half a tile */
.hm-sky b{display:none;position:absolute;left:0;top:0;bottom:0;width:calc((100% - 1240px)/2 + 40px);overflow:hidden;-webkit-mask-image:linear-gradient(90deg,#000 65%,transparent);mask-image:linear-gradient(90deg,#000 65%,transparent)}
.hm-sky b i:nth-child(1){background-position:420px 310px}.hm-sky b i:nth-child(2){background-position:825px 195px}
@media (min-width:1400px){.hm-sky b{display:block}}
@media (prefers-reduced-motion:reduce){.hm-sky i{animation:none}}
@keyframes hmLight{from{transform:translate(-28%,-8%)}to{transform:translate(28%,10%)}}
@media (prefers-reduced-motion:reduce){.hm-stage::after{animation:none}}
.hm-svg[hidden]{display:none}
.hm-stage:not(.is-jp){touch-action:pan-y}
.hm-stage:not(.is-jp) #hmWorld{cursor:grab}
.hm-stage.hm-drag,.hm-stage.hm-drag *{cursor:grabbing!important}
.hm-stage.hm-drag .hm-c{transition:none}
#hmJapan:not([hidden]){animation:hmFade .4s ease-out}@keyframes hmFade{from{opacity:0;transform:scale(.96)}to{opacity:1;transform:none}}
.hm-rest{fill:#2c2f5e;stroke:#3a3e74;stroke-width:.4}
.hm-c{fill:#e9d8a6;opacity:.9;stroke:#13142e;stroke-width:.5;cursor:pointer;transition:fill .2s,opacity .2s}
.hm-c:hover,.hm-c.sel{fill:#ffe9a8;opacity:1}
.hm-cjp{fill:#E94560;opacity:1}.hm-cjp:hover{fill:#ff6b84}
.hm-dot{cursor:pointer}
.hm-hit{fill:transparent}
.hm-core{fill:#00C9A7;stroke:#0f0f23;stroke-width:1.2}
.hm-pulse{fill:#00C9A7;opacity:.5;transform-box:fill-box;transform-origin:center;animation:hmP 2.6s ease-out infinite}
.hm-dot:nth-child(3n) .hm-pulse{animation-delay:.9s}.hm-dot:nth-child(3n+1) .hm-pulse{animation-delay:1.7s}
@keyframes hmP{0%{transform:scale(1);opacity:.55}80%,100%{transform:scale(3.2);opacity:0}}
.hm-dot:hover .hm-core,.hm-dot.sel .hm-core{fill:#fff}
.hm-djp .hm-core{fill:#E94560;stroke:#fff;stroke-width:1.6}.hm-djp .hm-pulse{fill:#E94560}
.hm-jlab rect{fill:#E94560}.hm-jlab text{fill:#fff;font:700 12px 'DM Sans',sans-serif}
.hm-hlab text{font-size:11.5px}.hm-hline{stroke:#E94560;stroke-width:1.6;fill:none}.hm-hl{cursor:pointer}.hm-hl:hover rect{fill:#c9304a}.hm-dhub .hm-core{fill:#E94560;stroke:#fff;stroke-width:1.4}
.hm-near{fill:#23254f;stroke:#30336a;stroke-width:.6}
.hm-jland{fill:#e9d8a6;stroke:#13142e;stroke-width:.6}
.hm-inset{fill:none;stroke:rgba(255,255,255,.25);stroke-dasharray:4 4}
.hm-insetl{fill:#9ea1c8;font:600 11px 'DM Sans',sans-serif}
.hm-jd .hm-core{fill:#00C9A7;stroke:#13142e;stroke-width:1.2}
.hm-jd.hm-big .hm-core{fill:#E94560;stroke:#fff;stroke-width:1.4}.hm-jd.hm-big .hm-pulse{fill:#E94560}
.hm-jd.hm-air .hm-core{fill:#fff;stroke:#00C9A7;stroke-width:2}
.hm-pl{font:600 11px 'DM Sans',sans-serif;fill:#fff;paint-order:stroke;stroke:#13142e;stroke-width:3px;stroke-linejoin:round;opacity:0;pointer-events:none;transition:opacity .15s}
.hm-jd.hm-big .hm-pl{opacity:1;font-weight:700;font-size:12.5px}
.hm-jd:hover .hm-pl,.hm-jd.sel .hm-pl,.hm-zoomed .hm-pl{opacity:1}
.hm-jd.off{display:none}
.hm-jd.sel .hm-core{fill:#fff}
.hm-jbar{position:absolute;left:14px;top:14px;right:14px;display:flex;align-items:center;gap:10px;flex-wrap:wrap;z-index:5;pointer-events:none}
.hm-jbar>*{pointer-events:auto}
.hm-back,.hm-out{font:inherit;font-size:.88rem;font-weight:700;padding:8px 14px;border-radius:999px;border:0;background:#fff;color:#0f0f23;cursor:pointer;box-shadow:0 4px 14px rgba(0,0,0,.25)}
.hm-out{position:absolute;right:14px;bottom:14px;z-index:5}
.hm-jt1{font-size:1.1rem;color:#fff}.hm-jt1 span{color:#E94560;margin-left:4px}
.hm-jf{margin:0}
.hm-jf .hm-chip{background:rgba(19,20,46,.75);padding:6px 12px;font-size:.82rem}
.hm-jf .hm-chip.on{background:#00C9A7}
.hm-hub{margin-left:auto;color:#0f0f23;font-weight:800;font-size:.95rem;text-decoration:none;background:#00C9A7;padding:9px 16px;border-radius:999px;box-shadow:0 0 0 3px rgba(255,255,255,.85),0 8px 22px rgba(0,0,0,.35);animation:hmPulse 2.4s ease-in-out 3}
.hm-hub:hover{background:#fff}
@keyframes hmPulse{50%{box-shadow:0 0 0 7px rgba(0,201,167,.35),0 8px 22px rgba(0,0,0,.35)}}
@media (prefers-reduced-motion:reduce){.hm-hub{animation:none}}
.hm-hubcard{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:0 0 10px;padding:11px 14px;border-radius:12px;background:#E94560;color:#fff;text-decoration:none;font-weight:700;box-shadow:0 6px 16px rgba(233,69,96,.3)}
.hm-hubcard b{display:block;font-size:1rem}.hm-hubcard small{display:block;font-weight:500;font-size:.8rem;opacity:.92}
.hm-hubcard:hover{background:#c9304a}
.hm-links+.hm-hubcard{margin:8px 0 0}
.hm-tip{position:absolute;z-index:6;pointer-events:none;background:#fff;color:#0f0f23;font-size:.82rem;font-weight:700;padding:5px 10px;border-radius:8px;box-shadow:0 6px 18px rgba(0,0,0,.3);white-space:nowrap;transform:translate(-50%,-130%)}
.hm-card{position:absolute;right:14px;bottom:14px;width:340px;max-height:calc(100% - 28px);overflow:auto;background:#fff;color:#212529;border-radius:18px;box-shadow:0 24px 60px rgba(0,0,0,.45);z-index:8;animation:hmIn .22s ease-out}
.hm-stage.is-jp .hm-card{top:64px;bottom:auto;max-height:calc(100% - 78px)}
@keyframes hmIn{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.hm-card img{display:block;width:100%;height:112px;object-fit:cover;background:#1a1a3e}
.hm-cb{padding:14px 18px 18px}
.hm-x{position:absolute;top:8px;right:8px;width:34px;height:34px;border-radius:50%;border:0;background:rgba(15,15,35,.6);color:#fff;font-size:20px;line-height:1;cursor:pointer}
.hm-ck{font-size:.75rem;font-weight:700;color:#00a68a;margin:0}
.hm-card h3{font-size:1.45rem;line-height:1.1;letter-spacing:-.02em;margin:2px 0 4px;color:#0f0f23}
.hm-card h3 span{color:#E94560;font-weight:600;font-size:1rem;margin-left:6px}
.hm-cp{font-size:.9rem;color:#6c757d;margin:0 0 10px;line-height:1.4}
.hm-facts{margin:0 0 12px;padding:0;list-style:none;display:grid;gap:6px}
.hm-facts li{font-size:.88rem;line-height:1.4;background:#f7f2ea;border-radius:10px;padding:8px 10px}
.hm-facts b{display:block;font-size:.74rem;color:#6c757d;font-weight:700}
.hm-facts a{color:#212529;text-decoration:none}
.hm-links{display:grid;gap:6px}
.hm-links a{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:10px 12px;border-radius:12px;background:#0f0f23;color:#fff;font-weight:700;font-size:.92rem;text-decoration:none}
.hm-links a:hover{background:#00C9A7;color:#0f0f23}
.hm-links a.pg{background:#e9faf5;color:#0f0f23}
.hm-links a.pg small{font-weight:600;color:#00a68a}
.hm-links a.pg:hover{background:#00C9A7}
.hm-hint{margin:12px 0 0;font-size:.92rem;color:#c9cbe6}
.hm-wrap{max-width:1240px;margin:0 auto}
.hm-jp{background:#f7f2ea;padding:56px max(4vw,16px) 24px}
.hm-eye{color:#E94560;font-weight:700;font-size:.85rem;margin:0 0 4px}
.hm-jp h2,.hm-list h2{font-family:'DM Sans',sans-serif;font-size:clamp(1.8rem,3.4vw,2.4rem);letter-spacing:-.025em;line-height:1.1;margin:0 0 20px;color:#0f0f23}
.hm-jts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.hm-jt{display:flex;flex-direction:column;background:#fff;border-radius:16px;overflow:hidden;text-decoration:none;color:#212529;box-shadow:0 1px 0 rgba(15,15,35,.06),0 8px 24px rgba(15,15,35,.06);transition:transform .15s}
.hm-jt:hover{transform:translateY(-2px)}
.hm-jt img{width:100%;height:96px;object-fit:cover;display:block;background:#1a1a3e}
.hm-jtk{font-size:.74rem;font-weight:700;color:#00a68a;padding:12px 16px 0}
.hm-jt b{font-size:1.12rem;color:#0f0f23;padding:2px 16px 0;letter-spacing:-.01em}
.hm-jt>span:last-child{font-size:.9rem;color:#6c757d;padding:2px 16px 14px}
.hm-list{background:#f7f2ea;padding:36px max(4vw,16px) 56px}
.hm-lgs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px 28px}
.hm-lg h3{font-size:.95rem;font-weight:700;color:#0f0f23;margin:0 0 8px;padding-bottom:6px;border-bottom:2px solid #0f0f23}
.hm-lgjp h3{border-color:#E94560}
.hm-lg ul{list-style:none;margin:0;padding:0;columns:2;column-gap:14px}
.hm-lg li{margin:0 0 6px;break-inside:avoid}
.hm-lg a{color:#212529;text-decoration:none;font-size:.95rem}
.hm-lg a:hover{color:#00a68a;text-decoration:underline}
.section,.blog-feature,.form-section,.section-cloud,.section-teal{background-color:transparent}
@media (max-width:900px){.hm-jts{grid-template-columns:repeat(2,minmax(0,1fr))}.hm-lgs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:700px){
.hm{padding:86px 16px 22px}
.hm-search{flex:1 1 100%}
.hm-chips{flex-wrap:nowrap;overflow-x:auto;margin:16px -16px 10px;padding:0 16px;scrollbar-width:none}
.hm-chips::-webkit-scrollbar{display:none}
.hm-chip{flex:0 0 auto}
.hm-stage{aspect-ratio:auto;height:62vw;min-height:230px;border-radius:16px}
.hm-stage.is-jp{height:min(116vw,640px)}
.hm-jbar{left:10px;right:10px;top:10px;gap:8px}
.hm-jt1{display:none}
.hm-jf{order:3;flex:1 1 100%;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none}
.hm-hub{font-size:.85rem;padding:8px 13px}
.hm-card{position:fixed;left:8px;right:8px;bottom:8px;top:auto!important;width:auto;max-height:72vh;border-radius:20px;z-index:200}
.hm-card img{height:96px}
.hm-jts{grid-template-columns:1fr 1fr;gap:10px}
.hm-jt img{height:70px}
.hm-jt b{font-size:1rem;padding:2px 12px 0}.hm-jtk{padding:10px 12px 0}.hm-jt>span:last-child{font-size:.84rem;padding:2px 12px 12px}
.hm-lgs{grid-template-columns:1fr 1fr;gap:18px}
.hm-lg ul{columns:1}
}
@media (prefers-reduced-motion:reduce){.hm-pulse{animation:none;opacity:0}.hm-card{animation:none}}
"""

JS = r"""
(function(){
var st0=document.getElementById('hmStage'),ld=document.getElementById('hmLoad');
function go(){fetch('__MAPURL__').then(function(r){if(!r.ok)throw 0;return r.json()}).then(start).catch(function(){ld.textContent='The map did not load. Every destination is listed below.'})}
if(document.readyState=='loading')document.addEventListener('DOMContentLoaded',go);else go();
function start(M){
st0.insertAdjacentHTML('afterbegin',M.world+M.japan);ld.parentNode.removeChild(ld);
var D=M.data;
var stage=document.getElementById('hmStage'),W=document.getElementById('hmWorld'),J=document.getElementById('hmJapan');
var card=document.getElementById('hmCard'),tip=document.getElementById('hmTip'),jbar=document.getElementById('hmJbar');
var outB=document.getElementById('hmOut'),chips=document.getElementById('hmChips'),hint=document.getElementById('hmHint');
var C={},P={};D.countries.forEach(function(c){C[c.k]=c});D.japan.forEach(function(p){P[p.k]=p});
function ga(a,p){try{if(window.gtag)gtag('event','home_map',{action:a,place:p||''})}catch(e){}}
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function src(h){return h+(h.indexOf('?')<0?'?':'&')+'src=home_map'}
var mode='world',vb={},base={world:[0,0,D.wsize[0],D.wsize[1]],japan:[0,0,D.jsize[0],D.jsize[1]]};
function svg(){return mode=='japan'?J:W}
// the world slides sideways and wraps round (owner, 12 Dec 2026: the turning globe bent the continents; flat shapes only)
var SP={l:0,co:0,cl:[],ready:true};
(function(){var NS='http://www.w3.org/2000/svg',pan=document.createElementNS(NS,'g'),wg=document.createElementNS(NS,'g');wg.id='hmWorldG';
 while(W.firstChild)wg.appendChild(W.firstChild);pan.appendChild(wg);
 [-D.wsize[0],D.wsize[0]].forEach(function(x){var u=document.createElementNS(NS,'use');u.setAttribute('href','#hmWorldG');u.setAttribute('x',x);u.setAttribute('aria-hidden','true');u.style.display='none';pan.appendChild(u);SP.cl.push(u)});
 W.appendChild(pan);SP.pan=pan})();
var jl=W.querySelector('.hm-djp .hm-jlab');
SP.draw=function(o){SP.l=o;SP.pan.setAttribute('transform',o?'translate('+o.toFixed(1)+' 0)':'');
 for(var i=0;i<SP.cl.length;i++)SP.cl[i].style.display=o?'':'none';
 if(jl&&W.__vb){var b=W.__vb,Ww=D.wsize[0],x=jdot()[0]+o;x-=Ww*Math.floor((x-b[0])/Ww);jl.setAttribute('transform',px(W,[x,0])[0]<150?'translate(138 0)':'')}};
function fitBox(b){var r=stage.clientWidth/Math.max(1,stage.clientHeight),x=b[0],y=b[1],w=b[2],h=b[3];
 if(w/h<r){var nw=h*r;x-=(nw-w)/2;w=nw}else{var nh=w/r;y-=(nh-h)/2;h=nh}return [x,y,w,h]}
function apply(s,b){s.setAttribute('viewBox',b.map(function(v){return v.toFixed(1)}).join(' '));
 var k=b[2]/Math.max(1,stage.clientWidth);var ds=s.querySelectorAll('.hm-ds');for(var i=0;i<ds.length;i++)ds[i].setAttribute('transform','scale('+k.toFixed(3)+')');
 s.__vb=b}
var anim;
function zoomTo(b,s,ms,done){s=s||svg();var to=fitBox(b),from=s.__vb||to;cancelAnimationFrame(anim);
 var l0=(s==W&&SP.ready)?SP.l:0;cancelAnimationFrame(SP.co);
 if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)ms=0;
 var t0=performance.now();ms=ms==null?650:ms;
 (function step(t){var u=ms?Math.min(1,(t-t0)/ms):1;u=u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2;
  apply(s,from.map(function(v,i){return v+(to[i]-v)*u}));if(l0)SP.draw(l0*(1-u));if(u<1)anim=requestAnimationFrame(step);else if(done)done()})(t0)}
function zoomed(){var s=svg(),b=s.__vb,bb=base[mode];return b&&b[2]<bb[2]*0.8}
function setOut(){outB.hidden=!zoomed();J.classList.toggle('hm-zoomed',mode=='japan'&&zoomed())}
function chip(r){var b=chips.querySelectorAll('.hm-chip');for(var i=0;i<b.length;i++)b[i].classList.toggle('on',b[i].getAttribute('data-r')==r)}
function region(r){closeCard();if(r=='japan'){toJapan();return}
 if(mode=='japan')toWorld(true);chip(r);zoomTo(D.boxes[r],W,null,setOut);ga('zoom',r)}
function sel(k){var a=stage.querySelectorAll('.sel');for(var i=0;i<a.length;i++)a[i].classList.remove('sel');
 if(!k)return;var q=stage.querySelectorAll('[data-k="'+k+'"]');for(i=0;i<q.length;i++)q[i].classList.add('sel')}
function closeCard(){card.hidden=true;card.innerHTML='';sel(null)}
function links(pages){return '<div class="hm-links">'+pages.map(function(p){var pg=/-pocket$/.test(p[0]);
 return '<a href="'+esc(src(p[0]))+'" class="'+(pg?'pg':'')+'" data-p="'+esc(p[0])+'"><span>'+esc(p[1])+'</span>'+(pg?'<small>works offline</small>':'<span aria-hidden="true">&rarr;</span>')+'</a>'}).join('')+'</div>'}
function hubA(h,t,s){return '<a class="hm-hubcard" href="'+esc(src(h))+'" data-p="'+esc(h)+'"><span><b>'+esc(t)+'</b><small>'+esc(s)+'</small></span><span aria-hidden="true">&rarr;</span></a>'}
function show(htmlStr,k){card.innerHTML='<button type="button" class="hm-x" aria-label="Close">&times;</button>'+htmlStr;card.hidden=false;sel(k);
 card.querySelector('.hm-x').onclick=closeCard;card.scrollTop=0}
function openCountry(k){var c=C[k];if(!c)return;
 show('<img src="'+c.scene+'" alt="" width="1000" height="260"><div class="hm-cb"><p class="hm-ck">'+esc(({europe:'Europe',asia:'Asia',mideast:'Middle East',americas:'The Americas',oceania:'Oceania'})[c.region])+'</p>'
 +'<h3>'+esc(c.name)+'</h3><p class="hm-cp">'+esc(c.places)+'</p>'+(c.hub?hubA(c.hub[0],c.hub[1],c.hub[2]):'')+'<ul class="hm-facts">'
 +c.facts.map(function(f){return '<li><a href="'+esc(src(f[2]))+'"><b>'+esc(f[0])+'</b>'+esc(f[1])+'</a></li>'}).join('')+'</ul>'+links(c.pages)+'</div>',k);ga('open',k)}
function openPlace(k){var p=P[k];if(!p)return;
 show('<img src="'+p.scene+'" alt="" width="1000" height="260"><div class="hm-cb"><p class="hm-ck">Japan</p><h3>'+esc(p.name)+'<span lang="ja">'+esc(p.jp)+'</span></h3>'
 +'<p class="hm-cp">'+(p.pages.length==1?'Our guide':p.pages.length+' guides')+' for '+esc(p.name)+'.</p>'+links(p.pages)+hubA('/japan','The Japan hub','Every guide, visa check and trip costs')+'</div>',k);ga('open','jp-'+k)}
function toJapan(){closeCard();chip('japan');hint.hidden=true;var jb=D.jbox,b=[jb[0][0]-20,jb[0][1]-20,jb[1][0]-jb[0][0]+40,jb[1][1]-jb[0][1]+40];
 mode='world';zoomTo(b,W,550,function(){mode='japan';W.setAttribute('hidden','');J.removeAttribute('hidden');stage.classList.add('is-jp');jbar.hidden=false;
  requestAnimationFrame(function(){apply(J,fitBox(base.japan));setOut()})});ga('japan','')}
function toWorld(quiet){closeCard();mode='world';J.setAttribute('hidden','');W.removeAttribute('hidden');stage.classList.remove('is-jp');jbar.hidden=true;hint.hidden=false;
 requestAnimationFrame(function(){if(!quiet){chip('world');zoomTo(base.world,W,500,setOut)}else apply(W,W.__vb||fitBox(base.world))})}
document.getElementById('hmBack').onclick=function(){toWorld()};
outB.onclick=function(){closeCard();if(mode=='japan')zoomTo(base.japan,J,450,setOut);else{chip('world');zoomTo(base.world,W,450,setOut)}};
chips.addEventListener('click',function(e){var b=e.target.closest('.hm-chip');if(b)region(b.getAttribute('data-r'))});
jbar.addEventListener('click',function(e){var b=e.target.closest('.hm-chip');if(!b)return;var f=b.getAttribute('data-f');
 var all=jbar.querySelectorAll('.hm-chip');for(var i=0;i<all.length;i++)all[i].classList.toggle('on',all[i]==b);
 var d=J.querySelectorAll('.hm-jd');for(i=0;i<d.length;i++){var t=d[i].getAttribute('data-t').split(' ');d[i].classList.toggle('off',f!='all'&&t.indexOf(f)<0)}
 closeCard();ga('filter',f)});
// a tap: one dot opens its card; several dots close together zoom in first
function px(s,pt){var b=s.__vb,k=stage.clientWidth/b[2];return [(pt[0]-b[0])*k,(pt[1]-b[1])*k]}
function near(s,e){var r=stage.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top,list=mode=='japan'?D.japan.filter(function(p){var g=J.querySelector('[data-k="'+p.k+'"]');return !g.classList.contains('off')}):D.countries.concat([{k:'jp',dot:jdot()}]);
 return list.map(function(p){var dt=p.dot;if(mode!='japan'&&SP.l){var b=s.__vb,Ww=D.wsize[0],pw=b[0]+x*b[2]/stage.clientWidth,dx=dt[0]+SP.l;dx+=Ww*Math.round((pw-dx)/Ww);dt=[dx,dt[1]]}
  var q=px(s,dt);return {k:p.k,d:Math.hypot(q[0]-x,q[1]-y),dot:p.dot}}).filter(function(o){return o.d<24}).sort(function(a,b){return a.d-b.d})}
function jdot(){var g=W.querySelector('.hm-djp').getAttribute('transform').match(/[\d.]+/g);return [+g[0],+g[1]]}
stage.addEventListener('click',function(e){if(moved){moved=false;return}if(e.target.closest('.hm-card,.hm-jbar,.hm-out'))return;var s=svg(),n=near(s,e);
 var el=e.target.closest('[data-k]'),k=el&&el.getAttribute('data-k');
 if(n.length>1&&n[1].d-n[0].d<10){var xs=n.map(function(o){return o.dot[0]}),ys=n.map(function(o){return o.dot[1]});
  var cx=(Math.min.apply(0,xs)+Math.max.apply(0,xs))/2,cy=(Math.min.apply(0,ys)+Math.max.apply(0,ys))/2,sp=Math.max(Math.max.apply(0,xs)-Math.min.apply(0,xs),Math.max.apply(0,ys)-Math.min.apply(0,ys),mode=='japan'?40:30)*2.4;
  closeCard();zoomTo([cx-sp/2,cy-sp/2,sp,sp],s,null,setOut);ga('zoom','tap');return}
 if(n.length)k=n[0].k;if(!k){closeCard();return}
 if(k=='jp'){toJapan();return}if(mode=='japan')openPlace(k);else openCountry(k)});
// hover label on wide screens
var fine=window.matchMedia&&matchMedia('(hover: hover)').matches;
// drag the world map sideways: it slides and wraps round (owner, 11 and 12 Dec 2026)
if(!fine){var stip=document.getElementById('hmSpinTip');if(stip)stip.textContent='Swipe the map sideways to turn the world.'}
var dr=null,moved=false,spun=false,calm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function deg(){return (W.__vb?W.__vb[2]:D.wsize[0])/Math.max(1,stage.clientWidth)}
stage.addEventListener('pointerdown',function(e){moved=false;if(mode!='world'||(e.button&&e.button>0)||e.target.closest('.hm-card,.hm-jbar,.hm-out'))return;
 cancelAnimationFrame(SP.co);dr={x:e.clientX,y:e.clientY,lx:e.clientX,t:performance.now(),v:0,id:e.pointerId,go:false}});
stage.addEventListener('pointermove',function(e){if(!dr||e.pointerId!=dr.id)return;var dx=e.clientX-dr.x,dy=e.clientY-dr.y;
 if(!dr.go){if(Math.abs(dx)<7)return;if(Math.abs(dy)>Math.abs(dx)){dr=null;return}
  dr.go=true;moved=true;tip.hidden=true;stage.classList.add('hm-drag');try{stage.setPointerCapture(e.pointerId)}catch(x){}}
 var now=performance.now(),d=(e.clientX-dr.lx)*deg();dr.lx=e.clientX;dr.v=d/Math.max(8,now-dr.t);dr.t=now;if(SP.ready)spinBy(d)});
function endDrag(e){if(!dr||e.pointerId!=dr.id)return;var d=dr;dr=null;if(!d.go)return;stage.classList.remove('hm-drag');
 if(performance.now()-d.t<90&&!calm)coast(d.v);if(!spun){spun=true;ga('spin','')}}
stage.addEventListener('pointerup',endDrag);stage.addEventListener('pointercancel',endDrag);
var pend=0,raf=0;
function spinBy(d){pend+=d;if(!raf)raf=requestAnimationFrame(function(){raf=0;var l=SP.l+pend;pend=0;var h=D.wsize[0]/2;l=((l+h)%(2*h)+2*h)%(2*h)-h;SP.draw(l)})}
function coast(v){var t0=performance.now();(function f(t){var dt=Math.min(40,t-t0);t0=t;v*=Math.pow(.993,dt);if(Math.abs(v)<.01||mode!='world')return;spinBy(v*dt);SP.co=requestAnimationFrame(f)})(t0)}
stage.addEventListener('mousemove',function(e){if(!fine||dr&&dr.go)return;var el=e.target.closest('[data-k]');if(mode=='japan'){tip.hidden=true;return}
 var n=near(W,e),k=n.length?n[0].k:el&&el.getAttribute('data-k');if(!k){tip.hidden=true;return}if(k=='jp'||!C[k]){tip.hidden=true;return}var r=stage.getBoundingClientRect();
 tip.textContent=C[k].name;tip.style.left=(e.clientX-r.left)+'px';tip.style.top=(e.clientY-r.top)+'px';tip.hidden=false});
stage.addEventListener('mouseleave',function(){tip.hidden=true});
card.addEventListener('click',function(e){var a=e.target.closest('a');if(a)ga('link',a.getAttribute('data-p')||a.getAttribute('href'))});
document.addEventListener('keydown',function(e){if(e.key=='Escape'&&!card.hidden)closeCard()});
// search
var q=document.getElementById('hmQ'),sug=document.getElementById('hmSug'),items=[],cur=-1;
var all=D.countries.map(function(c){return {n:c.name,s:c.places,go:function(){region(c.region);setTimeout(function(){openCountry(c.k)},700)}}})
 .concat([{n:'Japan',s:'Our biggest guide',go:toJapan}])
 .concat(D.japan.map(function(p){return {n:p.name,s:'Japan',go:function(){if(mode!='japan'){toJapan();setTimeout(function(){openPlace(p.k)},900)}else openPlace(p.k)}}}));
function norm(s){return s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'')}
function render(){var v=norm(q.value.trim());cur=-1;if(!v){sug.hidden=true;return}
 function rank(o){var n=norm(o.n);return n.indexOf(v)==0?0:n.indexOf(' '+v)>=0?1:n.indexOf(v)>=0?2:3}
 items=all.filter(function(o){return rank(o)<3||norm(o.s).indexOf(v)>=0}).sort(function(a,b){return rank(a)-rank(b)}).slice(0,7);
 if(!items.length){sug.innerHTML='<li aria-disabled="true">No guide yet for that place</li>';sug.hidden=false;return}
 sug.innerHTML=items.map(function(o,i){return '<li role="option" data-i="'+i+'">'+esc(o.n)+'<small>'+esc(o.s.split(' · ').slice(0,2).join(', '))+'</small></li>'}).join('');sug.hidden=false}
function pick(i){var o=items[i];if(!o)return;sug.hidden=true;q.value=o.n;q.blur();stage.scrollIntoView({behavior:'smooth',block:'center'});o.go();ga('search',o.n)}
q.addEventListener('input',render);
q.addEventListener('keydown',function(e){var li=sug.querySelectorAll('li[role=option]');if(e.key=='ArrowDown'||e.key=='ArrowUp'){e.preventDefault();if(!li.length)return;cur=(cur+(e.key=='ArrowDown'?1:-1)+li.length)%li.length;for(var i=0;i<li.length;i++)li[i].setAttribute('aria-selected',i==cur)}else if(e.key=='Enter'){e.preventDefault();pick(cur<0?0:cur)}else if(e.key=='Escape')sug.hidden=true});
sug.addEventListener('mousedown',function(e){var li=e.target.closest('li[data-i]');if(li){e.preventDefault();pick(+li.getAttribute('data-i'))}});
q.closest('form').addEventListener('submit',function(e){e.preventDefault();pick(0)});
q.addEventListener('blur',function(){setTimeout(function(){sug.hidden=true},150)});
function init(){apply(W,fitBox(base.world));apply(J,fitBox(base.japan))}
init();var rt;window.addEventListener('resize',function(){clearTimeout(rt);rt=setTimeout(function(){var s=svg();apply(s,fitBox(s.__vb&&zoomed()?s.__vb:base[mode]));setOut()},120)});
}
})();
"""


# ---- the lower sections in the new look (owner, 11 Dec 2026: "now redo the lower sections in the new look") ----
LOWER = "<!--ps-home-lower-->"
OLD_LEAD = ('<p class="hp-lead">Tell us where, when and who is going. You get one plan with all of this, '
            'and you can email it to yourself to keep. No sign-up.</p>')
# the planner's promise at the top, so the heading and the form are the focus (owner, 12 Dec 2026: "the input boxes need
# more focus, and not the benefits", "ready in about a minute ... combined at the top")
PROMISE = ('<p class="hp-lead">Tell us where, when and who is going. You get one plan for the whole trip.</p>'
           '<ul class="hp-promise" aria-label="About the planner"><li>Ready in about a minute</li><li>No sign-up</li>'
           '<li>Email it to yourself</li></ul>')


def promise(s):
    """Pages built before 12 Dec 2026 have the older lead: swap it (idempotent)."""
    if 'class="hp-promise"' in s:
        return s
    if s.count(OLD_LEAD) != 1:
        die("promise: the planner's lead not found once")
    return s.replace(OLD_LEAD, PROMISE)

INCLUDES = [
    ("suitcase", "Packing checklist", "By the weather, with what your destination needs"),
    ("sun", "Weather", "The forecast for your dates"),
    ("passport", "Destination briefing", "Visa, money, plugs, time zone, emergency numbers"),
    ("manners", "Local customs", "Tipping, dress codes, common scams"),
    ("landmark", "Things to do", "Well-known sights and quieter places"),
    ("calendar", "Reminders", "Short emails before you leave, if you want them"),
    ("help", "Safety and health", "Water, vaccinations, travel insurance"),
    ("money", "Budget tips", "Daily costs and ways to save"),
]


def sub1(s, pat, rep, what, flags=re.S):
    n = len(re.findall(pat, s, flags))
    if n != 1:
        die("lower: %s found %d times" % (what, n))
    return re.sub(pat, lambda m: rep, s, count=1, flags=flags)


def lower(s):
    import tile_icons
    if LOWER in s:
        return s
    ic = lambda k: '<span class="hp-ic" aria-hidden="true">' + tile_icons.DRAW[k] + "</span>"
    # 1. the trip plan: heading, what it includes (from How it works and What you get), the form beside it
    inc = "".join("<li>%s<b>%s</b><span>%s</span></li>" % (ic(k), t, d) for k, t, d in INCLUDES)
    head = (LOWER + '<span id="how"></span><span id="features"></span>'
            '<p class="hp-eye">Trip plan</p><h2 class="hp-title">Or let us draft your whole trip</h2>'
            '%s<ul class="hp-inc">%s</ul>' % (PROMISE, inc))
    m = re.search(r'(<section class="form-section" id="plan">\s*<div class="container")( style="text-align:center;")?>(.*?)'
                  r'<p class="reveal"[^>]*>Free · No signup · Ready in seconds</p>', s, re.S)
    if not m or "Where are you" not in m.group(3):
        die("lower: plan header not found")
    s = s[:m.start()] + m.group(1) + ' class="hp-head">' + head + s[m.end():]
    # travel things (boarding pass, passport, luggage tag) behind the glass panel, so it reads as see-through (owner, 12 Dec 2026: "doesnt look translucent")
    s = sub1(s, r'<section class="form-section" id="plan">',
             '<div class="hp-drops" aria-hidden="true"><i></i><i></i><i></i></div>\n<section class="form-section" id="plan">', "plan drops")
    s = s.replace('<div class="container" class="hp-head">', '<div class="container hp-head">', 1)
    # 2. the guides: the map and the list now cover destinations, so this keeps itineraries and travel tips
    esim = re.search(r'\s*<a href="/blog/best-esim-international-travel-comparison" class="guide-card">.*?</a>', s, re.S)
    if not esim:
        die("lower: eSIM card not found")
    esim = esim.group(0)
    s = sub1(s, r'\s*<!-- DESTINATIONS -->.*?(?=\s*<!-- ITINERARIES -->)', "", "destinations panel")
    s = sub1(s, r'<button class="guides-tab-btn active" data-guidetab="destinations">Destinations</button>\s*'
                r'<button class="guides-tab-btn" data-guidetab="itineraries">',
             '<button class="guides-tab-btn active" data-guidetab="itineraries">', "tab buttons")
    s = sub1(s, r'<div class="guides-tab-panel" id="guidetab-itineraries">',
             '<div class="guides-tab-panel active" id="guidetab-itineraries">', "itineraries panel")
    m = re.search(r'<div class="guides-tab-panel" id="guidetab-tips">\s*<div class="guides-card-row">', s)
    if not m:
        die("lower: tips row not found")
    s = s[:m.end()] + esim + s[m.end():]
    m = re.search(r'(<section class="blog-feature reveal" id="guides")[^>]*>\s*<div[^>]*>\s*<div[^>]*>\s*'
                  r'<div class="section-label"[^>]*>[^<]*</div>\s*<h2[^>]*>.*?</h2>\s*<p[^>]*>.*?</p>\s*</div>', s, re.S)
    if not m:
        die("lower: guides header not found")
    s = (s[:m.start()] + '<section class="blog-feature hp-guides" id="guides"><div class="hm-wrap">'
         '<div class="hp-ghead"><p class="hp-eye">Ready-made</p><h2 class="hp-title">Routes and packing lists</h2>'
         '<p class="hp-lead">Day-by-day itineraries, packing lists and travel tips.</p></div>' + s[m.end():])
    s = sub1(s, r'Browse All 50\+ Guides &rarr;', "Browse every guide &rarr;", "browse button")
    # 3. booking: drawn icons, no LIVE badges, no numbers we cannot check, the tours card marked as a partner link
    m = re.search(r'<!-- BOOK YOUR TRIP -->\s*<section[^>]*id="book">.*?</section>', s, re.S)
    if not m:
        die("lower: booking section not found")
    old = m.group(0)
    disc = re.search(r'<p[^>]*>PackSmart may earn a commission.*?</p>', old, re.S)
    if not disc:
        die("lower: disclosure line not found")
    book = ('<!-- BOOK YOUR TRIP --><section class="hp-book" id="book"><div class="hm-wrap">'
            '<p class="hp-eye">Book</p><h2 class="hp-title">Flights, stays and tours</h2>'
            '<p class="hp-lead">Search on PackSmart, then book with the provider you choose.</p><div class="hp-bk">'
            '<a href="/flights" class="hp-bc">%s<b>Flights</b><span>Search fares for your dates.</span><i>Search flights &rarr;</i></a>'
            '<a href="/flights#hotels" class="hp-bc">%s<b>Hotels</b><span>Hotels, hostels and apartments for your dates.</span><i>Search hotels &rarr;</i></a>'
            # tours, day trips and tickets: our own page, /activities (w189, B226, owner 12 Dec 2026), instead of the
            # partner's bare homepage
            '<a href="/activities?src=home_book" class="hp-bc">%s<b>Attractions</b>'
            '<span>Tours, day trips and tickets.</span><i>Explore attractions &rarr;</i></a>'
            # guided multi-day tour packages: our own page, /tours (w187, B202, owner 12 Dec 2026)
            '<a href="/tours?src=home_book" class="hp-bc">%s<b>Package tours</b>'
            '<span>Guided multi-day tours you book as one trip. Flights there are usually extra.</span><i>Compare package tours &rarr;</i></a>'
            '</div><p class="hp-disc">%s</p></div></section>'
            % (ic("plane"), ic("house"), ic("ticket"), ic("bus"),
               re.sub(r"^<p[^>]*>|</p>$", "", disc.group(0)).replace(' style="color:var(--action);text-decoration:underline;"', "")))
    s = s[:m.start()] + book + s[m.end():]
    # 4. How it works and What you get now live in the trip plan's list
    s = sub1(s, r'\s*<!-- HOW IT WORKS -->\s*<section class="section section-cloud" id="how">.*?</section>', "", "how it works")
    s = sub1(s, r'\s*<!-- FEATURES -->\s*<section class="section section-teal" id="features">.*?</section>', "", "features")
    return s


LOWER_CSS = r"""
.hp-eye{color:#E94560;font-weight:700;font-size:.85rem;margin:0 0 4px;letter-spacing:0;text-transform:none}
.hp-title{font-family:'DM Sans',sans-serif;font-size:clamp(1.8rem,3.4vw,2.4rem);letter-spacing:-.025em;line-height:1.1;margin:0 0 10px;color:#0f0f23;font-weight:700}
.hp-lead{color:#4a4f5c;font-size:1.02rem;line-height:1.55;margin:0 0 20px;max-width:36em}
.hp-ic{display:inline-block;width:40px;height:40px;flex:0 0 40px}
.hp-ic svg{display:block;width:100%;height:100%}
#plan.form-section{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,600px);gap:56px;align-items:start;max-width:1240px;margin:0 auto;padding:72px max(4vw,16px);background:transparent}
#plan>.hp-head{max-width:none;margin:0;padding:0;text-align:left;position:sticky;top:96px}
#plan .form-wrapper{max-width:none;margin:0;opacity:1;transform:none}
.form-card{border-radius:22px;border:1px solid #e7dfd2;box-shadow:0 1px 0 rgba(15,15,35,.04),0 18px 44px rgba(15,15,35,.08);padding:2.2rem}
.form-card::before{display:none}
.field label{font-weight:700;letter-spacing:0;color:#0f0f23}
.field input,.field select,.field textarea{background:#fbf8f3;border-color:#e7dfd2}
.pill-btn{background:#fbf8f3;border-color:#e7dfd2}
.pill-btn.active,.pill-btn.active:hover{background:#0f0f23;border-color:#0f0f23;color:#fff}
.hp-inc{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:10px}
.hp-inc li{display:grid;grid-template-columns:40px minmax(0,1fr);grid-template-rows:auto auto;align-content:center;row-gap:2px;column-gap:12px;align-items:center;background:#fff;border:1px solid #ece4d8;border-radius:14px;padding:10px 12px}
.hp-inc .hp-ic{grid-row:span 2}
.hp-inc b{font-size:.95rem;color:#0f0f23;line-height:1.2}
.hp-inc li>span:last-child{font-size:.84rem;color:#6c757d;line-height:1.35}
.hp-guides{background:transparent!important;padding:56px max(4vw,16px)!important;opacity:1!important;transform:none!important}
.hp-ghead{margin-bottom:18px}
.hp-guides .guides-tab-row{justify-content:flex-start}
.hp-guides .guides-tab-btn{background:#fff;border-color:#e7dfd2;color:#4a4f5c}
.hp-guides .guides-tab-btn.active{background:#0f0f23;border-color:#0f0f23;color:#fff}
.hp-guides .guide-card{border:0;border-radius:16px;box-shadow:0 1px 0 rgba(15,15,35,.06),0 8px 24px rgba(15,15,35,.06)}
.hp-guides .guide-card .gc-tag{background:transparent;color:#00a68a;padding:0;font-size:.72rem;text-transform:none;letter-spacing:0}
.hp-guides .guide-card h3{font-weight:700;color:#0f0f23}
.hp-guides .guide-card .gc-link,.hp-guides .guides-view-all a{color:#0f0f23}
.hp-guides .guides-view-all{text-align:left}
.hp-guides a[href="/blog"][style]{border-color:#0f0f23!important;color:#0f0f23!important}
.hp-book{position:relative;z-index:1;background:radial-gradient(120% 90% at 30% 0%,#24275a 0%,#13142e 60%,#0b0b1d 100%);color:#fff;padding:64px max(4vw,16px)}
.hp-book .hp-title{color:#fff}.hp-book .hp-lead{color:#c9cbe6}.hp-book .hp-eye{color:#5ee6cc}
.hp-bk{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}@media (max-width:1100px){.hp-bk{grid-template-columns:repeat(2,minmax(0,1fr))}}
.hp-bc{display:flex;flex-direction:column;gap:6px;background:#fff;color:#212529;border-radius:18px;padding:20px;text-decoration:none;transition:transform .15s}
.hp-bc:hover{transform:translateY(-2px)}
.hp-bc .hp-ic{width:52px;height:52px;margin-bottom:4px}
.hp-bc b{font-size:1.2rem;color:#0f0f23}
.hp-bc span{font-size:.92rem;color:#6c757d;line-height:1.45;flex:1}
.hp-bc i{font-style:normal;font-weight:700;color:#00a68a;font-size:.92rem}
.hp-bc i small{font-weight:500;color:#6c757d}
.hp-disc{font-size:.8rem;color:#9ea1c8;margin:16px 0 0}
.hp-disc a{color:#5ee6cc}
.footer{background:#efe8dc;position:relative;z-index:1}
.footer .footer-col a,.footer .footer-brand p{color:#4a4f5a}.footer .footer-col h4{color:#2b2f38}.footer .footer-bottom span{color:#5f6470}.footer .footer-col a:hover{color:#00a68a}
#plan>*{min-width:0}
/* wide screens (owner, 11 Dec 2026: "alignment issues of the 2 boxes"): the heading spans the section, then the list and the form start on one line and end on one line */
@media (min-width:901px){#plan.form-section{grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:40px;row-gap:0;align-items:start}
#plan>.hp-head{display:contents}
#plan>.hp-head>span[id]{position:absolute}
#plan .hp-eye{grid-column:1/-1;grid-row:1}#plan .hp-title{grid-column:1/-1;grid-row:2}#plan .hp-lead{grid-column:1/-1;grid-row:3;max-width:44em;margin-bottom:26px}
#plan .hp-inc{grid-column:1;grid-row:4;grid-auto-rows:1fr;align-self:stretch}
#plan>.form-wrapper{grid-column:2;grid-row:4;align-self:stretch;display:flex;flex-direction:column}
#plan>.form-wrapper>.form-card{flex:1;display:flex;flex-direction:column}
#plan .form-card>.pv-form{flex:1;display:flex;flex-direction:column}
#plan .pv-form>.pv-step.on{flex:1;display:flex;flex-direction:column}
#plan .pv-form>.pv-step.on>.pv-nav{margin-top:auto;padding-top:14px}}
@media (min-width:1200px){#plan.form-section{grid-template-columns:minmax(0,1fr) minmax(0,600px);column-gap:56px}}
@media (max-width:900px){#plan.form-section{grid-template-columns:minmax(0,1fr);gap:28px}#plan>.hp-head{position:static}.hp-bk{grid-template-columns:1fr}}
/* colour and small travel drawings behind the page (owner, 12 Dec 2026: "add some color and elements to the page background") */
html,body{background-color:#f7f2ea}
html{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='420' height='420' viewBox='0 0 420 420'%3E%3Cg fill='none' stroke-linecap='round'%3E%3Cpath d='M20 330 C 110 230, 230 250, 330 120' stroke='%2300C9A7' stroke-opacity='.32' stroke-width='1.6' stroke-dasharray='2 7'/%3E%3Ccircle cx='92' cy='92' r='17' stroke='%23E94560' stroke-opacity='.22' stroke-width='1.4'/%3E%3Cpath d='M92 70 L92 114 M70 92 L114 92' stroke='%23E94560' stroke-opacity='.22' stroke-width='1.2'/%3E%3Cpath d='M92 76 L96 92 L92 108 L88 92 Z' stroke='%23E94560' stroke-opacity='.3' stroke-width='1'/%3E%3Crect x='300' y='300' width='58' height='42' rx='4' stroke='%230f0f23' stroke-opacity='.12' stroke-width='1.3' stroke-dasharray='3 3'/%3E%3Ccircle cx='329' cy='321' r='11' stroke='%230f0f23' stroke-opacity='.12' stroke-width='1.2'/%3E%3C/g%3E%3Cg fill='%23f2b134' fill-opacity='.35'%3E%3Ccircle cx='200' cy='40' r='2.2'/%3E%3Ccircle cx='380' cy='220' r='1.8'/%3E%3Ccircle cx='40' cy='200' r='1.6'/%3E%3C/g%3E%3C/svg%3E"),url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='560' height='560' viewBox='0 0 560 560'%3E%3Cg fill='none' stroke-linecap='round'%3E%3Cpath d='M520 80 C 430 170, 400 300, 250 330' stroke='%23E94560' stroke-opacity='.22' stroke-width='1.5' stroke-dasharray='2 7'/%3E%3Ccircle cx='120' cy='440' r='30' stroke='%2300a68a' stroke-opacity='.16' stroke-width='1.4'/%3E%3Ccircle cx='120' cy='440' r='24' stroke='%2300a68a' stroke-opacity='.12' stroke-width='1' stroke-dasharray='2 3'/%3E%3Cpath d='M104 440 L136 440' stroke='%2300a68a' stroke-opacity='.18' stroke-width='1.2'/%3E%3Cpath d='M430 470 q14 -18 28 0 t28 0 t28 0' stroke='%230f0f23' stroke-opacity='.1' stroke-width='1.3'/%3E%3C/g%3E%3C/svg%3E");background-size:420px 420px,560px 560px;background-position:0 0,210px 140px}
body{background:transparent!important}
/* the small planes fly (owner, 12 Dec 2026: "is it possible to animate this, subtly in the background, gives a feeling of a lively page"): two fixed layers behind everything, each moved along its planes' heading by one tile, so the loop has no seam; the cream sections are see-through, the navy ones cover them */
body::before,body::after{content:"";position:fixed;z-index:-1;pointer-events:none;will-change:transform}
body::before{left:-600px;top:0;width:calc(100vw + 600px);height:calc(100vh + 500px);background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='600' height='500' viewBox='0 0 600 500'%3E%3Cg fill='%2300C9A7'%3E%3Ccircle cx='317.7' cy='150.2' r='1.3' fill-opacity='0.50'/%3E%3Ccircle cx='310.8' cy='156.0' r='1.3' fill-opacity='0.44'/%3E%3Ccircle cx='303.9' cy='161.8' r='1.3' fill-opacity='0.38'/%3E%3Ccircle cx='297.0' cy='167.5' r='1.3' fill-opacity='0.32'/%3E%3Ccircle cx='290.1' cy='173.3' r='1.3' fill-opacity='0.26'/%3E%3Ccircle cx='283.1' cy='179.1' r='1.3' fill-opacity='0.20'/%3E%3Ccircle cx='276.2' cy='184.8' r='1.3' fill-opacity='0.14'/%3E%3C/g%3E%3Cg transform='translate(330 140) rotate(-39.8) scale(1.15)' fill='%2300C9A7' fill-opacity='.5'%3E%3Cpath d='M-9 0 L6 -1.6 L9 0 L6 1.6 Z'/%3E%3Cpath d='M-1 0 L-5 -7 L-2 -7 L4 0 L-2 7 L-5 7 Z'/%3E%3Cpath d='M-8 0 L-10 -3.5 L-8.5 -3.5 L-6 0 L-8.5 3.5 L-10 3.5 Z'/%3E%3C/g%3E%3C/svg%3E") 0 0/600px 500px;animation:hmFlyA 70s linear infinite}
body::after{left:0;top:-390px;width:calc(100vw + 1050px);height:calc(100vh + 390px);background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='1050' height='390' viewBox='0 0 1050 390'%3E%3Cg fill='%23F2902F'%3E%3Ccircle cx='535.0' cy='224.4' r='1.3' fill-opacity='0.50'/%3E%3Ccircle cx='543.4' cy='221.3' r='1.3' fill-opacity='0.44'/%3E%3Ccircle cx='551.9' cy='218.2' r='1.3' fill-opacity='0.38'/%3E%3Ccircle cx='560.3' cy='215.0' r='1.3' fill-opacity='0.32'/%3E%3Ccircle cx='568.7' cy='211.9' r='1.3' fill-opacity='0.26'/%3E%3Ccircle cx='577.2' cy='208.8' r='1.3' fill-opacity='0.20'/%3E%3Ccircle cx='585.6' cy='205.6' r='1.3' fill-opacity='0.14'/%3E%3C/g%3E%3Cg transform='translate(520 230) rotate(159.6) scale(1.15)' fill='%23F2902F' fill-opacity='.4'%3E%3Cpath d='M-9 0 L6 -1.6 L9 0 L6 1.6 Z'/%3E%3Cpath d='M-1 0 L-5 -7 L-2 -7 L4 0 L-2 7 L-5 7 Z'/%3E%3Cpath d='M-8 0 L-10 -3.5 L-8.5 -3.5 L-6 0 L-8.5 3.5 L-10 3.5 Z'/%3E%3C/g%3E%3C/svg%3E") 0 0/1050px 390px;animation:hmFlyB 95s linear infinite}
@keyframes hmFlyA{to{transform:translate(600px,-500px)}}
@keyframes hmFlyB{to{transform:translate(-1050px,390px)}}
@media (prefers-reduced-motion:reduce){body::before,body::after{animation:none}}

.hm{background:radial-gradient(45% 60% at 92% 0%,rgba(0,201,167,.22),transparent 70%),radial-gradient(40% 55% at 0% 100%,rgba(233,69,96,.2),transparent 70%),radial-gradient(30% 40% at 55% 105%,rgba(242,177,52,.12),transparent 70%),radial-gradient(120% 90% at 70% 10%,#24275a 0%,#13142e 55%,#0b0b1d 100%)}
.hm::before{content:"";position:absolute;left:0;right:0;top:56px;height:260px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='1400' height='260' viewBox='0 0 1400 260' preserveAspectRatio='xMaxYMin slice'%3E%3Cg fill='%23fff'%3E%3Ccircle cx='120' cy='40' r='1.2' fill-opacity='.6'/%3E%3Ccircle cx='330' cy='120' r='1' fill-opacity='.45'/%3E%3Ccircle cx='470' cy='30' r='1.4' fill-opacity='.6'/%3E%3Ccircle cx='700' cy='160' r='1' fill-opacity='.4'/%3E%3Ccircle cx='880' cy='60' r='1.3' fill-opacity='.55'/%3E%3Ccircle cx='1010' cy='150' r='1' fill-opacity='.45'/%3E%3Ccircle cx='1180' cy='30' r='1.5' fill-opacity='.6'/%3E%3Ccircle cx='1260' cy='200' r='1' fill-opacity='.4'/%3E%3Ccircle cx='60' cy='190' r='1' fill-opacity='.4'/%3E%3C/g%3E%3Cg fill='%23f2b134'%3E%3Cpath d='M240 70 l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2z' fill-opacity='.7'/%3E%3Cpath d='M1100 110 l1.6 4 4 1.6 -4 1.6 -1.6 4 -1.6 -4 -4 -1.6 4 -1.6z' fill-opacity='.6'/%3E%3C/g%3E%3C/svg%3E") right top/auto 100% no-repeat;pointer-events:none;opacity:.9}
.hm-in{z-index:1}
.hm-jp{background:radial-gradient(420px 230px at 96% 48%,rgba(0,201,167,.16),transparent),radial-gradient(360px 200px at 2% 60%,rgba(242,177,52,.18),transparent)}
.hm-list{background:radial-gradient(380px 200px at 3% 45%,rgba(233,69,96,.1),transparent),radial-gradient(420px 210px at 97% 55%,rgba(0,201,167,.12),transparent)}
/* the planner in a frosted glass panel (owner, 12 Dec 2026: "translucent curved box"; the lead form) */
section#plan.form-section{position:relative;isolation:isolate;box-sizing:border-box;width:calc(100% - 2*max(4vw,16px));margin:48px auto;padding:56px 48px 52px;border-radius:32px;
z-index:1;background:radial-gradient(70% 46% at 22% -10%,rgba(255,255,255,.55) 0,rgba(255,255,255,.22) 58%,rgba(255,255,255,0) 60%),linear-gradient(165deg,rgba(255,255,255,.16),rgba(255,255,255,.03) 60%,rgba(255,255,255,.1));
-webkit-backdrop-filter:blur(2px) saturate(1.3);backdrop-filter:blur(2px) saturate(1.3);border:1px solid rgba(255,255,255,.9);
box-shadow:inset 0 2px 1px rgba(255,255,255,.95),inset 0 -14px 36px rgba(255,255,255,.4),inset 14px 0 30px rgba(255,255,255,.22),inset -14px 0 30px rgba(255,255,255,.22),0 34px 70px -28px rgba(15,15,35,.28),0 10px 22px -12px rgba(15,15,35,.14)}
section#plan.form-section::after{content:"";position:absolute;inset:0;border-radius:inherit;z-index:-1;pointer-events:none;
background:radial-gradient(40% 50% at 0% 100%,rgba(0,201,167,.1),transparent 70%),radial-gradient(30% 40% at 100% 100%,rgba(242,177,52,.1),transparent 70%)}
.hp-drops{position:relative;height:0;width:calc(100% - 2*max(4vw,16px));max-width:1240px;margin:0 auto;z-index:0;pointer-events:none}
.hp-drops i{position:absolute;background:center/contain no-repeat;filter:drop-shadow(0 10px 14px rgba(15,15,35,.16))}
.hp-drops i:nth-child(1){width:280px;height:120px;left:-70px;top:6px;transform:rotate(-11deg);background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='280' height='120' viewBox='0 0 280 120'%3E%3Crect x='1' y='1' width='278' height='118' rx='12' fill='%23fff' stroke='%23e2ddd2'/%3E%3Cpath d='M13 1 h64 v118 h-64 a12 12 0 0 1 -12 -12 v-94 a12 12 0 0 1 12 -12z' fill='%236aa99c'/%3E%3Cg transform='translate(39 60) rotate(-30) scale(2.1)' fill='%23fff'%3E%3Cpath d='M-9 0 L6 -1.6 L9 0 L6 1.6 Z'/%3E%3Cpath d='M-1 0 L-5 -7 L-2 -7 L4 0 L-2 7 L-5 7 Z'/%3E%3Cpath d='M-8 0 L-10 -3.5 L-8.5 -3.5 L-6 0 L-8.5 3.5 L-10 3.5 Z'/%3E%3C/g%3E%3Cpath d='M77 8 v104' stroke='%23e2ddd2' stroke-width='2' stroke-dasharray='4 5'/%3E%3Crect x='96' y='20' width='70' height='8' rx='4' fill='%236aa99c' opacity='.7'/%3E%3Crect x='96' y='42' width='52' height='16' rx='4' fill='%230f0f23'/%3E%3Cpath d='M160 50 h22 m-6 -5 l6 5 -6 5' stroke='%23E94560' stroke-width='3' fill='none' stroke-linecap='round'/%3E%3Crect x='196' y='42' width='52' height='16' rx='4' fill='%230f0f23'/%3E%3Crect x='96' y='76' width='40' height='7' rx='3.5' fill='%23cfc9bc'/%3E%3Crect x='146' y='76' width='30' height='7' rx='3.5' fill='%23cfc9bc'/%3E%3Crect x='186' y='76' width='36' height='7' rx='3.5' fill='%23cfc9bc'/%3E%3Cg fill='%230f0f23'%3E%3Crect x='96' y='94' width='3' height='14'/%3E%3Crect x='102' y='94' width='1.5' height='14'/%3E%3Crect x='106' y='94' width='4' height='14'/%3E%3Crect x='113' y='94' width='2' height='14'/%3E%3Crect x='118' y='94' width='3' height='14'/%3E%3Crect x='124' y='94' width='1.5' height='14'/%3E%3Crect x='128' y='94' width='4' height='14'/%3E%3Crect x='135' y='94' width='2' height='14'/%3E%3Crect x='140' y='94' width='3' height='14'/%3E%3Crect x='146' y='94' width='1.5' height='14'/%3E%3C/g%3E%3C/svg%3E")}
.hp-drops i:nth-child(2){width:140px;height:190px;right:2.5%;top:-6px;transform:rotate(9deg);background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='140' height='190' viewBox='0 0 140 190'%3E%3Crect x='1' y='1' width='138' height='188' rx='12' fill='%231f2a5c'/%3E%3Crect x='1' y='1' width='14' height='188' rx='7' fill='%2318204a'/%3E%3Cg fill='none' stroke='%23f2b134' stroke-width='2.4'%3E%3Ccircle cx='77' cy='88' r='30'/%3E%3Cellipse cx='77' cy='88' rx='13' ry='30'/%3E%3Cpath d='M47 88 h60 M52 72 h50 M52 104 h50'/%3E%3C/g%3E%3Crect x='47' y='34' width='60' height='8' rx='4' fill='%23f2b134'/%3E%3Crect x='55' y='140' width='44' height='6' rx='3' fill='%23f2b134' opacity='.8'/%3E%3Crect x='60' y='158' width='34' height='12' rx='3' fill='none' stroke='%23f2b134' stroke-width='2'/%3E%3C/svg%3E")}
.hp-drops i:nth-child(3){width:120px;height:210px;right:calc(28px - max(4vw,16px));top:250px;transform:rotate(-8deg);background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='210' viewBox='0 0 120 210'%3E%3Cpath d='M60 6 C 40 -6, 20 18, 44 40' fill='none' stroke='%235a5446' stroke-width='3' stroke-linecap='round'/%3E%3Cpath d='M30 30 L90 30 L110 54 L110 200 a8 8 0 0 1 -8 8 H18 a8 8 0 0 1 -8 -8 V54 Z' fill='%23E94560'/%3E%3Ccircle cx='60' cy='52' r='8' fill='%23f5f1ea' stroke='%23c62f4b' stroke-width='3'/%3E%3Crect x='24' y='78' width='72' height='104' rx='6' fill='%23fff'/%3E%3Crect x='34' y='92' width='42' height='8' rx='4' fill='%23E94560' opacity='.8'/%3E%3Crect x='34' y='112' width='52' height='6' rx='3' fill='%23cfc9bc'/%3E%3Crect x='34' y='126' width='38' height='6' rx='3' fill='%23cfc9bc'/%3E%3Crect x='34' y='140' width='48' height='6' rx='3' fill='%23cfc9bc'/%3E%3Crect x='34' y='160' width='30' height='10' rx='3' fill='%230f0f23'/%3E%3C/svg%3E")}
#plan .hp-inc li{background:rgba(255,255,255,.5);border-color:rgba(255,255,255,.9);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);box-shadow:inset 0 1px 0 rgba(255,255,255,.9),0 6px 16px -10px rgba(15,15,35,.18)}
#plan .form-card{background:rgba(255,255,255,.86);border-color:rgba(255,255,255,.95);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);box-shadow:inset 0 1px 0 #fff,0 18px 40px -18px rgba(15,15,35,.25)}
section#plan.form-section::before{content:"";position:absolute;inset:-1px;border-radius:inherit;padding:1px;pointer-events:none;
background:linear-gradient(135deg,rgba(0,201,167,.55),rgba(255,255,255,0) 35%,rgba(255,255,255,0) 65%,rgba(233,69,96,.45));
-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude}
@media (min-width:701px) and (max-width:1199px){section#plan.form-section{padding:44px 28px 40px}}
@media (max-width:700px){section#plan.form-section{width:calc(100% - 20px);margin:28px auto;padding:32px 16px 28px;border-radius:24px}}
@media (max-width:700px){.hp-drops{width:calc(100% - 20px)}.hp-drops i:nth-child(1){width:170px;height:73px;left:-14px;top:12px}.hp-drops i:nth-child(2){display:none}.hp-drops i:nth-child(3){display:none}}
/* the finished plan in the same glass panel, the boarding pass, passport and tag still tucked behind it (owner, 12 Dec 2026: "the box translucent thing we did earlier has disappeared here"); the planner hides when a plan shows, so the drops line up with this panel instead. No blur on phones: the flying planes behind would make a tall blurred panel redraw every frame */
section#results.results-section.pv-on{box-sizing:border-box;width:calc(100% - 2*max(4vw,16px));margin:48px auto;padding:48px 40px 44px;border-radius:32px;position:relative;isolation:isolate;z-index:1;
background:radial-gradient(70% 30% at 22% -6%,rgba(255,255,255,.6) 0,rgba(255,255,255,.3) 58%,rgba(255,255,255,0) 60%),linear-gradient(165deg,rgba(255,255,255,.5),rgba(255,255,255,.3) 60%,rgba(255,255,255,.42));border:1px solid rgba(255,255,255,.9);
box-shadow:inset 0 2px 1px rgba(255,255,255,.95),inset 0 -14px 36px rgba(255,255,255,.35),0 34px 70px -28px rgba(15,15,35,.28),0 10px 22px -12px rgba(15,15,35,.14)}
section#results.results-section.pv-on::before{content:"";position:absolute;inset:-1px;border-radius:inherit;padding:1px;pointer-events:none;
background:linear-gradient(135deg,rgba(0,201,167,.55),rgba(255,255,255,0) 35%,rgba(255,255,255,0) 65%,rgba(233,69,96,.45));
-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude}
.pv-has-plan .pv-tabs{background:rgba(250,247,241,.94);border-radius:16px;padding-left:6px;padding-right:6px}
@media (min-width:701px){section#results.results-section.pv-on{-webkit-backdrop-filter:blur(4px) saturate(1.4);backdrop-filter:blur(4px) saturate(1.4)}}
@media (min-width:701px) and (max-width:1199px){section#results.results-section.pv-on{padding:40px 24px 36px}}
@media (max-width:700px){section#results.results-section.pv-on{width:calc(100% - 20px);margin:28px auto;padding:26px 12px 26px;border-radius:24px;background:rgba(255,255,255,.62)}}
.hp-guides{background:radial-gradient(420px 230px at 97% 40%,rgba(242,177,52,.18),transparent),radial-gradient(380px 220px at 2% 60%,rgba(233,69,96,.1),transparent)!important}
.hp-book{background:radial-gradient(40% 70% at 100% 0%,rgba(0,201,167,.2),transparent 70%),radial-gradient(36% 70% at 0% 100%,rgba(233,69,96,.18),transparent 70%),radial-gradient(120% 90% at 30% 0%,#24275a 0%,#13142e 60%,#0b0b1d 100%)}
.hm-jt,.hp-inc li,.form-card,.hp-guides .guide-card{position:relative}
@media (max-width:700px){html{background-size:300px 300px,400px 400px}.hm::before{display:none}}
@media (max-width:700px){#plan.form-section{padding:48px 16px}.form-card{padding:1.4rem 1.1rem;border-radius:18px}.hp-inc{display:flex;overflow-x:auto;gap:8px;scrollbar-width:none;margin-right:-16px;padding-right:16px}.hp-inc::-webkit-scrollbar{display:none}.hp-inc li{flex:0 0 auto;padding:8px 12px 8px 9px;column-gap:8px;grid-template-columns:30px auto}.hp-inc .hp-ic{width:30px;height:30px;grid-row:auto}.hp-inc b{font-size:.86rem}.hp-inc li>span:last-child{display:none}.hp-guides{padding:40px 16px!important}.hp-book{padding:48px 16px}.hp-bc{display:grid;grid-template-columns:44px minmax(0,1fr);column-gap:14px;padding:16px}.hp-bc .hp-ic{grid-row:span 3;width:44px;height:44px;margin:0}}
/* the planner leads (owner, 12 Dec 2026: "the input boxes need more focus, and not the benefits on the left side", "ready in
   about a minute ... combined at the top"): the promise under the heading, the form first and wider, what the plan includes
   beside it as a quiet list */
#plan>.hp-head>span[id]{position:absolute}
#plan .hp-lead{margin-bottom:14px}
.hp-promise{list-style:none;margin:0 0 28px;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.hp-promise li{display:inline-flex;align-items:center;gap:8px;background:#e2f8f2;color:#05624f;border:1px solid #b3eadc;font-weight:700;font-size:.95rem;line-height:1.2;padding:8px 15px 8px 9px;border-radius:999px}
.hp-promise li::before{content:"";flex:0 0 20px;height:20px;border-radius:50%;background:#00C9A7 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 18 18'%3E%3Cpath d='M5 9.4l2.6 2.5L13 6.4' fill='none' stroke='%23fff' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/20px no-repeat}
#plan .form-card{background:#fff;border:2px solid #00C9A7;box-shadow:0 0 0 6px rgba(0,201,167,.12),0 26px 50px -22px rgba(15,15,35,.38)}
#plan .pv-form input:not([type=checkbox]):not([type=radio]),#plan .pv-form select{min-height:52px;font-size:1.02rem}
#plan .pv-form #destination{min-height:58px;font-size:1.15rem}
#plan .hp-inc::before{content:"What your plan includes";grid-column:1/-1;font-weight:700;font-size:.85rem;color:#5f6470;margin:0 0 4px}
#plan .hp-inc li{background:transparent!important;border-color:transparent!important;box-shadow:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}
#plan .hp-inc .hp-ic{width:34px;height:34px;flex-basis:34px}
#plan .hp-inc b{font-size:.92rem}#plan .hp-inc li>span:last-child{font-size:.8rem}
@media (min-width:901px){#plan.form-section{grid-template-columns:minmax(0,1.3fr) minmax(0,1fr)}
#plan .hp-promise{grid-column:1/-1;grid-row:4}
#plan>.form-wrapper{grid-column:1;grid-row:5}
#plan .hp-inc{grid-column:2;grid-row:5;grid-template-columns:1fr 1fr;grid-auto-rows:auto;align-self:start;align-content:start;gap:6px 10px}
#plan .hp-inc li{padding:8px 4px;grid-template-columns:34px minmax(0,1fr)}}
@media (min-width:1200px){#plan.form-section{grid-template-columns:minmax(0,660px) minmax(0,1fr)}}
@media (max-width:900px){#plan.form-section{row-gap:0}#plan>.hp-head{display:contents}
#plan .hp-eye{order:1}#plan .hp-title{order:2}#plan .hp-lead{order:3}#plan .hp-promise{order:4;margin-bottom:20px}
#plan>.form-wrapper{order:5}#plan .hp-inc{order:6;margin-top:20px}#plan .hp-inc::before{display:none}}
@media (max-width:700px){.hp-promise{gap:6px}.hp-promise li{font-size:.84rem;padding:6px 11px 6px 7px}.hp-promise li::before{flex-basis:16px;height:16px;background-size:16px}}
/* Book section lift (owner, 12 Dec 2026: "needs a little lift in design... may be glass effect, some elements in the
   background"): frosted glass cards on the night band, a drawn flight route, a faint globe and stars behind them */
.hp-book{overflow:hidden;isolation:isolate}
.hp-book>.hm-wrap{position:relative;z-index:1}
.hp-bk-deco{position:absolute;inset:0;z-index:0;pointer-events:none;width:100%;height:100%}
.hp-bk-deco .tw{animation:hpTw 3.6s ease-in-out infinite}.hp-bk-deco .tw:nth-of-type(2n){animation-delay:1.4s}.hp-bk-deco .tw:nth-of-type(3n){animation-delay:2.3s}
@keyframes hpTw{0%,100%{opacity:.25}50%{opacity:.9}}
.hp-bk-deco .hp-route{stroke-dasharray:2 11;animation:hpFly 30s linear infinite}
@keyframes hpFly{to{stroke-dashoffset:-260}}
.hp-doodle>g{animation:hpFloat 7s ease-in-out infinite}.hp-doodle.fl2>g{animation-duration:9s;animation-delay:-3s}
@keyframes hpFloat{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}
.hp-walkers{position:absolute;left:0;right:0;bottom:0;width:100%;height:60px;z-index:0;pointer-events:none}
/* the travellers stand still (owner, 12 Dec 2026: "the walk of the people is strange... keep them in one place"); every 24 s the
   child lets go of the balloon: it leaves the hand at 40% and rises from the same spot behind the glass cards, and a new one
   appears in the hand. The hand balloon sits at strip x 701.4, y 16.4 (family at 660); --s is the strip's scale (a 1440-wide
   slice, never smaller than 1:1) */
.hp-book{--s:max(calc(100vw / 1440),1px)}
.hp-hand-bal{animation:hpHand 24s linear infinite}
@keyframes hpHand{0%{opacity:0}8%,39.9%{opacity:1}40%,100%{opacity:0}}
.hp-arm-up{animation:hpHand 24s linear infinite}
/* everyone looks up at the balloon while it rises: eyes turn up and toward it, heads tip back a little */
.hp-look-r{--lx:1.2px}.hp-look-l{--lx:-1.2px}
.hp-eyes{animation:hpLook 24s ease-in-out infinite}.hp-head{animation:hpTip 24s ease-in-out infinite}
@keyframes hpLook{0%,39%{transform:translate(0,0)}43%,80%{transform:translate(var(--lx),-2.1px)}84%,100%{transform:translate(0,0)}}
@keyframes hpTip{0%,39%{transform:translate(0,0)}43%,80%{transform:translate(0,-1px)}84%,100%{transform:translate(0,0)}}.hp-arm-dn{animation:hpArmDn 24s linear infinite}
@keyframes hpArmDn{0%{opacity:1}8%,39.9%{opacity:0}40.5%,100%{opacity:1}}
.hp-fbal{position:absolute;z-index:0;pointer-events:none;width:calc(12.6 * var(--s));height:calc(25.2 * var(--s));
  left:calc(50% - 24.9 * var(--s));bottom:calc(26.5 * var(--s));opacity:0;transform-origin:50% 30%;animation:hpBal 24s linear infinite}
@keyframes hpBal{0%,39.9%{opacity:0;transform:translate(0,0) rotate(0)}40%{opacity:1;transform:translate(0,0) rotate(0)}
  50%{transform:translate(12px,-120px) rotate(7deg) scale(1.15)}60%{transform:translate(-8px,-250px) rotate(-6deg) scale(1.3)}
  70%{transform:translate(14px,-380px) rotate(6deg) scale(1.45)}78%{opacity:.9;transform:translate(-4px,-480px) rotate(-4deg) scale(1.55)}
  86%{opacity:0;transform:translate(10px,-580px) rotate(3deg) scale(1.6)}100%{opacity:0;transform:translate(10px,-580px)}}
@media (max-width:700px){.hp-fbal{display:none}}
@media (min-width:701px){.hp-book{padding-bottom:96px}}@media (max-width:700px){.hp-walkers{display:none}}
@media (prefers-reduced-motion:reduce){.hp-bk-deco .tw,.hp-bk-deco .hp-route,.hp-doodle>g,.hp-hand-bal,.hp-arm-up,.hp-arm-dn,.hp-eyes,.hp-head{animation:none}.hp-flyer,.hp-fbal{display:none}}
.hp-bc{position:relative;overflow:hidden;isolation:isolate;background:linear-gradient(155deg,rgba(255,255,255,.1),rgba(255,255,255,.025));
  -webkit-backdrop-filter:blur(2px) saturate(1.15);backdrop-filter:blur(2px) saturate(1.15);border:1px solid rgba(255,255,255,.2);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.22),0 24px 48px -26px rgba(0,0,0,.7);color:#fff;transition:transform .18s,border-color .18s,box-shadow .18s}
.hp-bc::before{content:"";position:absolute;width:190px;height:190px;right:-70px;top:-80px;border-radius:50%;background:var(--bc-glow,rgba(0,201,167,.35));filter:blur(40px);opacity:.45;z-index:-1;transition:opacity .18s}
.hp-bc:nth-child(1){--bc-glow:rgba(125,183,255,.42)}.hp-bc:nth-child(2){--bc-glow:rgba(233,69,96,.38)}
.hp-bc:nth-child(3){--bc-glow:rgba(242,190,60,.38)}.hp-bc:nth-child(4){--bc-glow:rgba(0,201,167,.4)}
.hp-bc:hover,.hp-bc:focus-visible{transform:translateY(-3px);border-color:rgba(94,230,204,.6);box-shadow:inset 0 1px 0 rgba(255,255,255,.25),0 0 0 4px rgba(0,201,167,.14),0 28px 52px -24px rgba(0,0,0,.75)}
.hp-bc:hover::before{opacity:1}
.hp-bc .hp-ic{background:#fff;border-radius:14px;padding:8px;box-sizing:border-box;box-shadow:0 8px 18px -10px rgba(0,0,0,.6)}
.hp-bc b{color:#fff}.hp-bc span{color:#cfd1ea}.hp-bc i{color:#5ee6cc}
@media (max-width:700px){.hp-bc .hp-ic{padding:6px;border-radius:12px}.hp-bk-deco{display:none}}
.hp-book .hp-bc .hp-ic.hp-ic2{width:62px;height:62px;padding:12px;border-radius:19px;margin-bottom:10px;background:linear-gradient(145deg,var(--t1),var(--t2));
  box-shadow:0 14px 30px -10px var(--t3),inset 0 1px 0 rgba(255,255,255,.5),inset 0 -3px 0 rgba(0,0,0,.14);transition:transform .2s;flex:0 0 auto}
.hp-book .hp-bc .hp-ic.hp-ic2 svg{display:block;filter:drop-shadow(0 1px 1px rgba(0,0,0,.18))}
.hp-ic-flights{--t1:#6aa8ff;--t2:#2f63e0;--t3:rgba(64,120,255,.75)}.hp-ic-hotels{--t1:#ff8fa0;--t2:#e23d5c;--t3:rgba(233,69,96,.7)}
.hp-ic-activities{--t1:#ffd45e;--t2:#f0901a;--t3:rgba(242,160,40,.7)}.hp-ic-tours{--t1:#3ff0cd;--t2:#00a68a;--t3:rgba(0,201,167,.7)}
.hp-bc:hover .hp-ic.hp-ic2,.hp-bc:focus-visible .hp-ic.hp-ic2{transform:rotate(-6deg) scale(1.07)}
@media (prefers-reduced-motion:reduce){.hp-bc:hover .hp-ic.hp-ic2{transform:none}}
@media (max-width:700px){.hp-book .hp-bc .hp-ic.hp-ic2{width:48px;height:48px;padding:9px;border-radius:15px;margin:0}.hp-bc{grid-template-columns:48px minmax(0,1fr)}}
"""

PARTICLE_START = "<script>\n// ===== INTERACTIVE PARTICLE MESH ====="
PARTICLE_END = "    init(); animate();\n})();\n"
FONTS_OLD = "family=Plus+Jakarta+Sans:ital,wght@0,400;0,500;0,600;0,700;0,800;1,400&family=Instrument+Serif:ital@0;1&display=swap"
FONTS_NEW = "family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;1,9..40,400&display=swap"



def book_activities(s):
    """B226: the Book section's Tours and activities card goes to /activities, our own page,
    instead of a partner homepage. Runs on every build, since lower() runs once."""
    if 'href="/activities?src=home_book"' in s:
        # B255 (owner, 12 Dec 2026: "here also you need to make it Attractions"): the card's name follows the menu.
        old = '<b>Tours and activities</b><span>Tours, day trips and tickets.</span><i>Explore activities &rarr;</i>'
        if old in s:
            assert s.count(old) == 1, "book: old activities card text not found once"
            s = s.replace(old, '<b>Attractions</b><span>Tours, day trips and tickets.</span><i>Explore attractions &rarr;</i>')
        return s
    pat = (r'<a href="https://www\.getyourguide\.com/\?partner_id=D7IXONS&cmp=ps-home" [^>]*class="hp-bc">'
           r'(<span class="hp-ic".*?</span>)<b>Tours and activities</b>.*?</a>')
    if len(re.findall(pat, s, re.S)) != 1:
        die("book: Tours and activities card not found once")
    return re.sub(pat, lambda m: '<a href="/activities?src=home_book" class="hp-bc">' + m.group(1)
                  + '<b>Attractions</b><span>Tours, day trips and tickets.</span>'
                  '<i>Explore attractions &rarr;</i></a>', s, count=1, flags=re.S)

HP_BK_DECO = '<svg class="hp-bk-deco" viewBox="0 0 1200 420" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false"><g class="hp-globe" fill="none" stroke="rgba(255,255,255,.06)" stroke-width="1.2"><circle cx="1060" cy="70" r="190"/><ellipse cx="1060" cy="70" rx="80" ry="190"/><ellipse cx="1060" cy="70" rx="150" ry="190"/><path d="M870 70h380M890 -20h340M890 160h340M930 230h260"/></g><path id="hpRoute" class="hp-route" d="M20 250C260 240 420 110 700 110S1010 200 1160 60" fill="none" stroke="rgba(94,230,204,.45)" stroke-width="2.2" stroke-linecap="round"/><circle cx="20" cy="250" r="4" fill="rgba(94,230,204,.8)"/><g class="hp-doodle fl" transform="translate(590 46)"><g fill="none" stroke="rgba(255,255,255,.38)" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M-12 4A6 6 0 0 1-8-7 8 8 0 0 1 7-6 6 6 0 0 1 12 4Z"/></g></g><g class="hp-doodle fl2" transform="translate(940 52)"><g fill="none" stroke="rgba(255,150,165,.5)" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M0-14C-8-14-11-8-11-4-11 2-4 6-3 9H3C4 6 11 2 11-4 11-8 8-14 0-14Z"/><path d="M-3 9L-2 14H2L3 9M-2 14H2"/><path d="M0-14V9M-6-12C-4-6-4 2-3 9M6-12C4-6 4 2 3 9"/></g></g><g class="hp-doodle fl2" transform="translate(1165 300)"><g fill="none" stroke="rgba(94,230,204,.55)" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M0 14V-4"/><path d="M0-4C-3-9-9-10-12-7M0-4C3-9 9-10 12-7M0-4C-6-6-10-2-10 2M0-4C6-6 10-2 10 2M0-4C0-9-3-12-5-13"/><path d="M-9 14H9"/></g></g><g class="hp-doodle fl2" transform="translate(42 330)"><g fill="none" stroke="rgba(255,150,165,.5)" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M0 11C-6 4-8 0-8-4A8 8 0 0 1 8-4C8 0 6 4 0 11Z"/><circle cx="0" cy="-4" r="2.8"/></g></g><g class="hp-doodle fl2" transform="translate(1110 175)"><g fill="none" stroke="rgba(255,210,110,.5)" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle r="5"/><path d="M0-10V-8M0 8V10M-10 0H-8M8 0H10M-7-7L-5.6-5.6M5.6 5.6L7 7M-7 7L-5.6 5.6M5.6-5.6L7-7"/></g></g><g fill="#fff"><circle class="tw" cx="120" cy="60" r="1.6"/><circle class="tw" cx="330" cy="40" r="1.2"/><circle class="tw" cx="540" cy="18" r="1.6"/><circle class="tw" cx="760" cy="30" r="1.2"/><circle class="tw" cx="860" cy="95" r="1.5"/><circle class="tw" cx="250" cy="200" r="1.1"/><circle class="tw" cx="960" cy="300" r="1.4"/><circle class="tw" cx="1130" cy="380" r="1.6"/><circle class="tw" cx="420" cy="385" r="1.2"/><circle class="tw" cx="720" cy="360" r="1.3"/><circle class="tw" cx="60" cy="320" r="1.3"/><circle class="tw" cx="600" cy="250" r="1.2"/><circle class="tw" cx="330" cy="300" r="1.1"/></g><g class="hp-flyer" opacity="0"><path transform="scale(.62)" d="M14 0C14-1.6 12-2.4 10-2.4H3L-5-13H-9L-4-2.4H-11L-14-6.5H-17L-15 0L-17 6.5H-14L-11 2.4H-4L-9 13H-5L3 2.4H10C12 2.4 14 1.6 14 0Z" fill="#9ff3e0"/><animateMotion dur="40s" repeatCount="indefinite" rotate="auto" keyPoints="0;1;1" keyTimes="0;.85;1" calcMode="linear"><mpath href="#hpRoute"/></animateMotion><animate attributeName="opacity" values="0;.8;.8;0;0" keyTimes="0;.05;.78;.85;1" dur="40s" repeatCount="indefinite"/></g></svg>'
HP_BK_WALK = '<svg class="hp-walkers" viewBox="0 0 1440 60" preserveAspectRatio="xMidYMax slice" aria-hidden="true" focusable="false"><g class="hp-walk hp-bp" transform="translate(360 56) scale(.9)"><path d="M-2.5 -12L-3.5 -1" stroke="#cfd3f5" stroke-width="2.6" stroke-linecap="round"/><path d="M2.5 -12L3.5 -1" stroke="#cfd3f5" stroke-width="2.6" stroke-linecap="round"/><rect x="-13" y="-29" width="8" height="15" rx="3" fill="#ff9e5e"/><path d="M-12-29V-31H-6V-29" fill="none" stroke="#ff9e5e" stroke-width="1.5"/><rect x="-6" y="-27" width="12" height="16" rx="5" fill="#9b8cff"/><g class="hp-head"><circle cx="0" cy="-32" r="5" fill="#e9b894"/><path d="M-5-36.5H5.5L4-34H-5Z" fill="#5ee6cc"/><path d="M4.5-36H8" stroke="#5ee6cc" stroke-width="1.6" stroke-linecap="round"/><g class="hp-eyes hp-look-r"><circle cx="-1.8" cy="-31.7" r="0.75" fill="#23264a"/><circle cx="1.8" cy="-31.7" r="0.75" fill="#23264a"/></g></g><path d="M13.5 -12L12.5 -1" stroke="#cfd3f5" stroke-width="2.6" stroke-linecap="round"/><path d="M18.5 -12L19.5 -1" stroke="#cfd3f5" stroke-width="2.6" stroke-linecap="round"/><rect x="10" y="-27" width="12" height="16" rx="5" fill="#5ee6cc"/><path d="M11-26L20-14" stroke="#f2be3c" stroke-width="1.2"/><rect x="18" y="-16" width="5" height="4" rx="1" fill="#f2be3c"/><g class="hp-head"><path d="M10.5-33C10-39 21.5-39 21.5-33V-25.5H19V-31H13V-25.5H10.5Z" fill="#4a3226"/><circle cx="16" cy="-32" r="5" fill="#e9b894"/><path d="M11.2-34C12-37.5 20-37.5 20.8-34C18-35.5 14-35.5 11.2-34Z" fill="#4a3226"/><g class="hp-eyes hp-look-r"><circle cx="14.2" cy="-31.7" r="0.75" fill="#23264a"/><circle cx="17.8" cy="-31.7" r="0.75" fill="#23264a"/></g></g><path d="M5-19L8-15.5 11-19" fill="none" stroke="#e9b894" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></g><g class="hp-walk hp-fam" transform="translate(660 56) scale(.9)"><rect x="-24" y="-15" width="11" height="14" rx="2.5" fill="#f2be3c"/><path d="M-21-15V-18H-16V-15" fill="none" stroke="#f2be3c" stroke-width="1.6"/><circle cx="-21.5" cy="0" r="1.3" fill="#cfd3f5"/><circle cx="-15.5" cy="0" r="1.3" fill="#cfd3f5"/><path d="M-5-21L-14-13" stroke="#5ec9b8" stroke-width="3" stroke-linecap="round"/><path d="M-2.5 -12L-3.5 -1" stroke="#cfd3f5" stroke-width="2.6" stroke-linecap="round"/><path d="M2.5 -12L3.5 -1" stroke="#cfd3f5" stroke-width="2.6" stroke-linecap="round"/><rect x="-6" y="-27" width="12" height="16" rx="5" fill="#5ec9b8"/><g class="hp-head"><circle cx="0" cy="-32" r="5" fill="#e9b894"/><g class="hp-eyes hp-look-r"><circle cx="-1.8" cy="-31.7" r="0.75" fill="#23264a"/><circle cx="1.8" cy="-31.7" r="0.75" fill="#23264a"/></g></g><g transform="translate(22 0)"><path d="M-2.5 -11L-3.5 -1" stroke="#cfd3f5" stroke-width="2.6" stroke-linecap="round"/><path d="M2.5 -11L3.5 -1" stroke="#cfd3f5" stroke-width="2.6" stroke-linecap="round"/><rect x="-10" y="-24" width="6" height="10" rx="2" fill="#7db7ff"/><path d="M-6-25H6L8-10H-8Z" fill="#f06e82" stroke="#f06e82" stroke-width="2" stroke-linejoin="round"/><g class="hp-head"><circle cx="-4" cy="-33" r="2.6" fill="#6b4a3a"/><circle cx="0" cy="-30.5" r="4.8" fill="#e9b894"/><g class="hp-eyes hp-look-r"><circle cx="-1.728" cy="-30.2" r="0.72" fill="#23264a"/><circle cx="1.728" cy="-30.2" r="0.72" fill="#23264a"/></g></g><path d="M5-19L11-14" stroke="#f06e82" stroke-width="2.6" stroke-linecap="round"/></g><g transform="translate(36 0)"><path d="M-1.8 -8L-2.6 -1" stroke="#cfd3f5" stroke-width="2.2" stroke-linecap="round"/><path d="M1.8 -8L2.6 -1" stroke="#cfd3f5" stroke-width="2.2" stroke-linecap="round"/><rect x="-4.5" y="-18" width="9" height="11" rx="4" fill="#ffd45e"/><g class="hp-head"><circle cx="0" cy="-22" r="3.8" fill="#e9b894"/><g class="hp-eyes hp-look-r"><circle cx="-1.368" cy="-21.7" r="0.57" fill="#23264a"/><circle cx="1.368" cy="-21.7" r="0.57" fill="#23264a"/></g></g><path d="M-3-14L-6-12" stroke="#ffd45e" stroke-width="2.2" stroke-linecap="round"/><path class="hp-arm-up" d="M3-15L8-24" stroke="#ffd45e" stroke-width="2.2" stroke-linecap="round"/><path class="hp-arm-dn" d="M3-14L6-8" stroke="#ffd45e" stroke-width="2.2" stroke-linecap="round" opacity="0"/><g class="hp-hand-bal"><path d="M8-24C9-30 7-34 10-38" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="1"/><ellipse cx="10" cy="-44" rx="5.6" ry="6.6" fill="#ff8fa0"/></g></g><g transform="translate(55 0)"><path d="M0-11L-5-20M-6.8-20H-3.2" stroke="#cfd3f5" stroke-width="1.6" stroke-linecap="round"/><path d="M3-3.5L1.5-1.5M13-3.5L14.5-1.5" stroke="#cfd3f5" stroke-width="1.2" stroke-linecap="round"/><g class="hp-head"><circle cx="5" cy="-13.6" r="3.1" fill="#e9b894"/><circle cx="4" cy="-17" r="1.1" fill="#ff8fa0"/><circle cx="6" cy="-17" r="1.1" fill="#ff8fa0"/><g class="hp-eyes hp-look-l"><circle cx="3.9" cy="-13.4" r=".48" fill="#23264a"/><circle cx="6.1" cy="-13.4" r=".48" fill="#23264a"/></g></g><path d="M-1-12H17V-8.5C17-5 13-3.5 8-3.5S-1-5-1-8.5Z" fill="#c7b5ff"/><path d="M9.5-12C9.5-18 12.5-21 17-21V-12Z" fill="#9b8cff"/><path d="M11.5-12C11.5-16 13.5-18.6 17-19" fill="none" stroke="rgba(255,255,255,.35)" stroke-width=".8"/><circle cx="1.5" cy="-1.6" r="2" fill="#2b2f55" stroke="#cfd3f5" stroke-width="1"/><circle cx="14.5" cy="-1.6" r="2" fill="#2b2f55" stroke="#cfd3f5" stroke-width="1"/></g></g><g class="hp-walk hp-cpl" transform="translate(1090 56) scale(.9)"><rect x="-31" y="-17" width="10" height="16" rx="2.5" fill="#5ee6cc"/><path d="M-28-17V-20H-24V-17" fill="none" stroke="#5ee6cc" stroke-width="1.6"/><circle cx="-29" cy="0" r="1.3" fill="#cfd3f5"/><circle cx="-23" cy="0" r="1.3" fill="#cfd3f5"/><path d="M-21-19L-14-21" stroke="#ffb35e" stroke-width="3" stroke-linecap="round"/><path d="M-14.5 -12L-15.5 -1" stroke="#cfd3f5" stroke-width="2.6" stroke-linecap="round"/><path d="M-9.5 -12L-8.5 -1" stroke="#cfd3f5" stroke-width="2.6" stroke-linecap="round"/><rect x="-18" y="-27" width="12" height="16" rx="5" fill="#ffb35e"/><g class="hp-head"><circle cx="-12" cy="-32" r="5" fill="#e9b894"/><ellipse cx="-12" cy="-35.5" rx="8" ry="1.8" fill="#f2be3c"/><path d="M-16-35.5C-16-40-8-40-8-35.5Z" fill="#f2be3c"/><g class="hp-eyes hp-look-l"><circle cx="-13.8" cy="-31.7" r="0.75" fill="#23264a"/><circle cx="-10.2" cy="-31.7" r="0.75" fill="#23264a"/></g></g><path d="M6 -12L5 -1" stroke="#cfd3f5" stroke-width="2.6" stroke-linecap="round"/><path d="M12 -12L13 -1" stroke="#cfd3f5" stroke-width="2.6" stroke-linecap="round"/><rect x="3" y="-27" width="12" height="16" rx="5" fill="#7db7ff"/><g class="hp-head"><circle cx="9" cy="-32" r="5" fill="#e9b894"/><path d="M4-37C4-40 14-40 14-36L13-34C10-36 7-36 4-34Z" fill="#2b2f55"/><g class="hp-eyes hp-look-l"><circle cx="7.2" cy="-31.7" r="0.75" fill="#23264a"/><circle cx="10.8" cy="-31.7" r="0.75" fill="#23264a"/></g></g><path d="M-4-26L4-29 11-26 19-29V-18L11-15 4-18-4-15Z" fill="#f5efe0" stroke="#f5efe0" stroke-width="1" stroke-linejoin="round"/><path d="M4-29V-18M11-26V-15" stroke="#c9bfa5" stroke-width=".8"/><path d="M-1-21L7-23 15-20" fill="none" stroke="#e9455f" stroke-width=".9" stroke-dasharray="1.5 1.2"/></g></svg>'

HP_BK_ICONS = {'flights': '<svg viewBox="-20 -20 40 40" width="100%" height="100%" aria-hidden="true" focusable="false"><g transform="rotate(-45) scale(1.2)"><path d="M14 0C14-1.6 12-2.4 10-2.4H3L-5-13H-9L-4-2.4H-11L-14-6.5H-17L-15 0L-17 6.5H-14L-11 2.4H-4L-9 13H-5L3 2.4H10C12 2.4 14 1.6 14 0Z" fill="#fff"/></g></svg>', 'hotels': '<svg viewBox="0 0 40 40" width="100%" height="100%" aria-hidden="true" focusable="false"><rect x="14" y="2.5" width="12" height="4.5" rx="1.2" fill="#fff"/><path d="M10 34V8.5H30V34" fill="rgba(255,255,255,.2)" stroke="#fff" stroke-width="2.6" stroke-linejoin="round"/><rect x="13.2" y="12" width="3.6" height="3.4" rx=".7" fill="#fff"/><rect x="18.2" y="12" width="3.6" height="3.4" rx=".7" fill="#fff"/><rect x="23.2" y="12" width="3.6" height="3.4" rx=".7" fill="#fff"/><rect x="13.2" y="18" width="3.6" height="3.4" rx=".7" fill="#fff"/><rect x="18.2" y="18" width="3.6" height="3.4" rx=".7" fill="#fff"/><rect x="23.2" y="18" width="3.6" height="3.4" rx=".7" fill="#fff"/><path d="M6.5 24.5H33.5L30.5 28.8H9.5Z" fill="#fff"/><path d="M17.3 34V30.6H22.7V34" fill="none" stroke="#fff" stroke-width="2.4" stroke-linejoin="round"/><path d="M4 34.5H36" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg>', 'activities': '<svg viewBox="0 0 40 40" width="100%" height="100%" aria-hidden="true" focusable="false"><g transform="rotate(-12 20 20)"><path d="M5 11H35V16.5A3.5 3.5 0 0 0 35 23.5V29H5V23.5A3.5 3.5 0 0 0 5 16.5Z" fill="rgba(255,255,255,.2)" stroke="#fff" stroke-width="2.6" stroke-linejoin="round"/><path d="M26.5 12.5V27.5" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="2.2 3.2"/><path d="M15.5 14.6L17.1 18 20.8 18.4 18 20.9 18.8 24.5 15.5 22.7 12.2 24.5 13 20.9 10.2 18.4 13.9 18Z" fill="#fff"/></g></svg>', 'tours': '<svg viewBox="0 0 40 40" width="100%" height="100%" aria-hidden="true" focusable="false"><rect x="5" y="8" width="30" height="21" rx="5" fill="rgba(255,255,255,.2)" stroke="#fff" stroke-width="2.6"/><rect x="9" y="12" width="6" height="6" rx="1.3" fill="#fff"/><rect x="17" y="12" width="6" height="6" rx="1.3" fill="#fff"/><rect x="25" y="12" width="6" height="6" rx="1.3" fill="#fff"/><path d="M5 22.5H35" stroke="#fff" stroke-width="2.2"/><circle cx="12.5" cy="30.5" r="3.6" fill="#fff"/><circle cx="27.5" cy="30.5" r="3.6" fill="#fff"/><path d="M14 5.5H26" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg>'}

def book_icons(s):
    """Book section icons with more impact (owner, 12 Dec 2026: "i mean these icons... can you give me more impact?"):
    each card's icon becomes a white drawing on a tile in the card's own colour. Runs on every build; rewrites only the
    four icon spans inside the Book section, matched by each card's link."""
    i = s.index('<section class="hp-book" id="book">'); j = s.index('</section>', i)
    sec = s[i:j]
    for key, href in (("flights", "/flights"), ("hotels", "/hotels?src=home_book"),
                      ("activities", "/activities?src=home_book"), ("tours", "/tours?src=home_book")):
        pat = r'(<a href="%s" class="hp-bc">)<span class="hp-ic[^"]*" aria-hidden="true">.*?</svg></span>' % re.escape(href)
        if len(re.findall(pat, sec, re.S)) != 1:
            die("book: icon for %s not found once" % key)
        sec = re.sub(pat, lambda m: m.group(1) + '<span class="hp-ic hp-ic2 hp-ic-%s" aria-hidden="true">%s</span>'
                     % (key, HP_BK_ICONS[key]), sec, count=1, flags=re.S)
    return s[:i] + sec + s[j:]

def fly_white(s):
    """the white planes behind the page (13 Dec 2026, B263, owner: "the white planes should come in home, package tours,
    flights, hotels, and activities too"): tools/white_planes.py, one fixed layer next to body::before and ::after, rewritten
    on every run"""
    import white_planes
    s = re.sub(r'<style id="hm-flyw-css">.*?</style>\n', "", s, flags=re.S)
    s = s.replace('<i class="hm-flyw" aria-hidden="true"></i>\n', "")
    if s.count("\n</head>\n<body>\n") != 1:
        die("index.html: the end of the head and the body tag were not found once")
    css = '<style id="hm-flyw-css">.hm-flyw{z-index:-1}\n%s</style>\n' % white_planes.css(".hm-flyw")
    return s.replace("\n</head>\n<body>\n", "\n" + css + "</head>\n<body>\n" + '<i class="hm-flyw" aria-hidden="true"></i>\n', 1)


def book_deco(s):
    """Book section lift (owner, 12 Dec 2026): a drawn flight route, a faint globe and stars behind the glass cards.
    Runs on every build (the markup is built once by lower()); replaces its own SVG so edits here take effect."""
    s = re.sub(r'<svg class="hp-bk-deco".*?</svg>', '', s, flags=re.S)
    s = re.sub(r'<svg class="hp-walkers".*?</svg>', '', s, flags=re.S)
    tag = '<section class="hp-book" id="book">'
    if s.count(tag) != 1:
        die("book: section tag not found once")
    # the walkers have their own strip along the bottom edge, at a fixed size, below the disclosure line
    # the child lets go of the balloon: it rises from the child's hand behind the glass cards (same 70 s timeline)
    bal = ('<div class="hp-fbal" aria-hidden="true"><svg viewBox="-7 -9 14 28" width="100%" height="100%" focusable="false">'
           '<path d="M0 7C1 11-2 14 0 18.5" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="1"/>'
           '<ellipse cx="0" cy="0" rx="5.6" ry="6.6" fill="#ff8fa0"/><ellipse cx="-2" cy="-2.6" rx="1.3" ry="2" fill="rgba(255,255,255,.55)"/>'
           '<path d="M-.9 6.4H.9L0 7.8Z" fill="#ff8fa0"/></svg></div>')
    s = re.sub(r'<div class="hp-fbal".*?</div>', '', s, flags=re.S)
    return s.replace(tag, tag + HP_BK_DECO + HP_BK_WALK + bal)

def book_packages(s):
    """B256 (owner, 12 Dec 2026: "This can be Package tours also - just like the top navigation"): the Book section's
    packages card is named like the menu, and says flights are usually extra (the tour site's own help page:
    international flights are not included in the tour price). Runs on every build, since lower() runs once."""
    old = '<b>Tour packages</b><span>Guided multi-day tours you book as one trip.</span><i>Compare packages &rarr;</i>'
    new = ('<b>Package tours</b><span>Guided multi-day tours you book as one trip. Flights there are usually extra.</span>'
           '<i>Compare package tours &rarr;</i>')
    if new in s:
        return s
    if s.count(old) != 1:
        die("book: packages card not found once")
    return s.replace(old, new)

def book_hotels(s):
    """B229: the Book section's Hotels card goes to /hotels, our own page of hotels by city (w191),
    instead of the hotel box on /flights. Runs on every build, since lower() runs once."""
    if 'href="/hotels?src=home_book"' in s:
        return s
    pat = r'<a href="/flights#hotels" class="hp-bc">(<span class="hp-ic".*?</span>)<b>Hotels</b>.*?</a>'
    if len(re.findall(pat, s, re.S)) != 1:
        die("book: Hotels card not found once")
    return re.sub(pat, lambda m: '<a href="/hotels?src=home_book" class="hp-bc">' + m.group(1)
                  + '<b>Hotels</b><span>Hotels, hostels and apartments by city.</span>'
                  '<i>Find hotels &rarr;</i></a>', s, count=1, flags=re.S)

def main():
    s = open(INDEX).read()
    block = build()
    if START in s:
        i, j = s.index(START), s.index(END) + len(END)
        s = s[:i] + block + s[j:]
    else:
        m = re.search(r'<section class="hero" id="heroSection">.*?</section>', s, re.S)
        if not m or s.count('<section class="hero" id="heroSection">') != 1:
            die("old hero not found exactly once")
        s = s[:m.start()] + block + s[m.end():]
        # the particle mesh drew on the old hero's canvas. Only its function goes: the same <script> holds the
        # trip planner (nav, menu, form, handleSubmit), which stays.
        if s.count(PARTICLE_START) != 1 or s.count(PARTICLE_END) != 1:
            die("particle script not found exactly once")
        i = s.index(PARTICLE_START) + len("<script>\n")
        j = s.index(PARTICLE_END) + len(PARTICLE_END)
        if "handleSubmit" in s[i:j] or "</script>" in s[i:j]:
            die("particle cut would remove more than the particle mesh")
        s = s[:i] + s[j:]
        if s.count(FONTS_OLD) != 2:
            die("font links not found")
        s = s.replace(FONTS_OLD, FONTS_NEW)
    s = lower(s)
    s = promise(s)
    s = book_activities(s)
    s = book_hotels(s)
    s = book_packages(s)
    s = book_deco(s)
    s = book_icons(s)
    s = fly_white(s)
    s = home_plan_view.apply(s, write_scene, PV_DESTS)
    if "heroCanvas" in s:
        die("heroCanvas still referenced")
    open(INDEX, "w").write(s)
    print("w180 done: %d bytes in the map block" % len(block))


if __name__ == "__main__":
    main()
