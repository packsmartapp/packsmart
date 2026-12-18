#!/usr/bin/env python3
"""w224: /where-to-eat-in-tokyo and /where-to-eat-in-hakuba, "Where to eat, area by area" (18 Dec 2026, B368, D93,
owner: "Yes Tabelog by food type"). The restaurant twin of w222's stays pages, in the same look.

Data: tools/tokyo_eats.json or tools/hakuba_eats.json (areas, then places). Every fact about a place comes from its
own website (or its official social page when it has no site, said in the research note), as read in
docs/research/<place>-eats/<area>-eats-sources.md. No prices anywhere: each place carries a price band in our own
words (cheap, mid, special) worked out from its own menu, never the figures. Picks pass D93: a Tabelog score of 3.5 or
more (kept in the note, never shown; Hakuba with a lower review count, as its hotels), a readable own site, and no
customer-data notice in 2026. Within an area the places are grouped by food type (owner): an "All" tab first, then one
tab per type present; a tab is kept in the address (#shinjuku-ramen).

Each card: food type, name (and Japanese name), the walk in the place's own words, price band, bookings, English menu,
payment, diet notes, closed days, two or three facts, who it suits (our words), and one button "Restaurant's own
website" (D93 extends D88 to restaurants: w97 allows exactly the addresses in these JSON files; utm_source tag and the
referrer sent). Each card carries data-ps-placement="eats-<area>-<id>" for GA4's affiliate_view and affiliate_interact.

Head, top menu and footer from public/about.html (like w222). Adds the URL to sitemap.xml once. Idempotent, asserting.
Run after w76 and w128, then w137, w97, w72, w175, w200, w195, w196, w199 and python3 -I tools/check_jsonld.py.
Run without -I (it imports tools/stays_scenes.py):
    python3 tools/w224_where_to_eat.py --place tokyo
    python3 tools/w224_where_to_eat.py --place hakuba
"""
import stay_eat_tabs   # B373: the Stay and Eat tabs above the title
import html
import json
import os
import re
import sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
sys.path.insert(0, os.path.join(ROOT, "tools"))
from stays_scenes import skyline, mountains   # noqa: E402  (the drawings the stays pages use)

PLACES = {
    "tokyo": {"slug": "where-to-eat-in-tokyo", "data": "tokyo_eats.json", "name": "Tokyo", "stays": "where-to-stay-in-tokyo",
              "title": "Where to Eat in Tokyo: Restaurants by Area and Food Type | PackSmart",
              "desc": ("Where to eat in Tokyo, area by area, starting with %s: ramen, sushi, izakaya and more, each with the "
                       "walk from the station, bookings and payment, from each restaurant's own site."),
              "near": "station"},
    "hakuba": {"slug": "where-to-eat-in-hakuba", "data": "hakuba_eats.json", "name": "Hakuba", "stays": "where-to-stay-in-hakuba",
               "title": "Where to Eat in Hakuba: Restaurants by Area and Food Type | PackSmart",
               "desc": ("Where to eat in Hakuba, area by area, starting with %s: soba, ramen, izakaya and more, each with the "
                        "walk or shuttle, bookings and payment, from each restaurant's own site."),
               "near": "lifts or the bus stop"},
}
# food types: key -> label (tab order)
TYPES = [("ramen", "Ramen and tsukemen"), ("soba", "Soba and udon"), ("sushi", "Sushi"), ("izakaya", "Izakaya"),
         ("yakitori", "Yakitori"), ("tonkatsu", "Tonkatsu"), ("tempura", "Tempura"), ("yakiniku", "Yakiniku and beef"),
         ("kaiseki", "Kaiseki and Japanese dinners"), ("french", "French and European"), ("western", "Pizza and Western"), ("curry", "Curry"), ("cafe", "Cafes and sweets"),
         ("vegetarian", "Vegetarian and vegan")]
TYPE_LABEL = dict(TYPES)
BANDS = {"cheap": ("Cheap eats", 1), "mid": ("Mid-range", 2), "special": ("Special night out", 3)}

PLACE = sys.argv[sys.argv.index("--place") + 1] if "--place" in sys.argv else "tokyo"
if PLACE not in PLACES:
    print("ABORT w224: unknown place %s" % PLACE)
    sys.exit(1)
P = PLACES[PLACE]
OUT = os.path.join(PUB, P["slug"] + ".html")
URL = "https://www.packsmartapp.com/" + P["slug"]
DATA = os.path.join(ROOT, "tools", P["data"])
UTM = "utm_source=packsmartapp.com&amp;utm_medium=referral&amp;utm_campaign=" + P["slug"]


def die(msg):
    print("ABORT w224: " + msg)
    sys.exit(1)


def e(s):
    return html.escape(s, quote=False)


if not os.path.isfile(DATA):
    die("tools/%s not found" % P["data"])
data = json.load(open(DATA, encoding="utf-8"))
areas = data["areas"]
live = [a for a in areas if a.get("live")]
if not live:
    die("no live area in tools/%s" % P["data"])


def names(xs):
    xs = [x.get("short", x["name"]) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


TITLE = P["title"]
DESC = P["desc"] % names(live)
for k in ("checked", "reviewed", "next_review"):
    if not data.get(k):
        die("tools/%s: missing %s" % (P["data"], k))
seen = set()
for a in live:
    if len(a.get("places", [])) < 3:
        die("%s: fewer than 3 places" % a["key"])
    for h in a["places"]:
        for k in ("id", "name", "type", "band", "walk", "booking", "payment", "facts", "suits", "url"):
            if not h.get(k):
                die("%s/%s: missing %s" % (a["key"], h.get("id"), k))
        if (a["key"], h["id"]) in seen:
            die("%s/%s: id twice" % (a["key"], h["id"]))
        seen.add((a["key"], h["id"]))
        if h["type"] not in TYPE_LABEL:
            die("%s/%s: unknown type %s" % (a["key"], h["id"], h["type"]))
        if h["band"] not in BANDS:
            die("%s/%s: unknown band %s" % (a["key"], h["id"], h["band"]))
        if not re.fullmatch(r"https?://[a-z0-9.-]+\.[a-z]{2,}/[^\s\"'<>&]*", h["url"]):
            die("%s/%s: url is not a plain web address" % (a["key"], h["id"]))
        if "utm_" in h["url"]:
            die("%s/%s: the generator adds the utm tags itself" % (a["key"], h["id"]))
        if h.get("url_kind", "site") not in ("site", "booking"):
            die("%s/%s: url_kind is site or booking" % (a["key"], h["id"]))
        if h.get("confirmed") and not re.fullmatch(r"\d{1,2} [A-Z][a-z]+ 20\d\d", h["confirmed"]):
            die("%s/%s: confirmed must be a date like 20 December 2026" % (a["key"], h["id"]))
        # no prices (they change); the band is our own word
        if re.search(r"[¥$€]|\byen\b|\bJPY\b|円", json.dumps(h, ensure_ascii=False), re.I):
            die("%s/%s: a price in the place's words" % (a["key"], h["id"]))

# ---- head, menu and footer from About (as w222) ----
about = open(os.path.join(PUB, "about.html"), encoding="utf-8").read()
i_hero, i_foot = about.find("<!-- HERO -->"), about.find('<footer class="footer">')
if i_hero < 0 or i_foot < 0 or i_foot < i_hero:
    die("about.html: the HERO comment or the footer was not found")
head, tail = about[:i_hero], about[i_foot:]


def swap(s, rx, new, what):
    s2, n = re.subn(rx, lambda m: new, s, count=1)
    if n != 1:
        die("about.html head: %s not found" % what)
    return s2


head = swap(head, r"<title>[^<]*</title>", "<title>%s</title>" % e(TITLE), "title")
head = swap(head, r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % html.escape(DESC), "description")
head = swap(head, r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % URL, "canonical")
head = swap(head, r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % html.escape(TITLE), "og:title")
head = swap(head, r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % html.escape(DESC), "og:description")
head = swap(head, r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % URL, "og:url")
head = swap(head, r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % html.escape(TITLE), "twitter:title")
head = swap(head, r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % html.escape(DESC), "twitter:description")
head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", head, flags=re.S)

# the stays page's look (w222's CSS), read from w222 so the two stay one family; plus the bits only this page needs
w222 = open(os.path.join(ROOT, "tools", "w222_tokyo_stays.py"), encoding="utf-8").read()
m = re.search(r'CSS = """<style id="ts-css">(.*?)</style>\n"""', w222, re.S)
if not m:
    die("w222's CSS not found")
FONT = '<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet" id="ts-font">\n'
CSS = ('<style id="ts-css">' + m.group(1) + """
.ts-card[hidden]{display:none!important}
.te-types{display:flex;gap:6px;overflow-x:auto;padding:4px 0 10px;margin:0 0 6px;scrollbar-width:none;-webkit-overflow-scrolling:touch}
.te-types::-webkit-scrollbar{display:none}
.te-type{flex:none;font:700 .88rem 'DM Sans',sans-serif;border:1.5px solid var(--ts-line);background:#fff;color:var(--ts-ink);border-radius:10px;padding:7px 12px;cursor:pointer;white-space:nowrap}
.te-type[aria-pressed="true"]{background:var(--ts-red);border-color:var(--ts-red);color:#fff}
.te-type small{font-weight:500;margin-left:4px;opacity:.8}
.te-band{display:inline-flex;gap:6px;align-items:center;font-size:.84rem;font-weight:700;color:#4a4860;margin:0 0 8px}
.te-band i{font-style:normal;letter-spacing:1px;color:var(--ts-red)}.te-band i b{color:#d9d4cb;font-weight:700}
.te-jp{font-size:.86rem;color:#77758a;margin:0}
.te-diet{display:flex;gap:8px;align-items:flex-start;background:#eef6f4;border-radius:10px;padding:8px 10px;margin:0 0 8px;font-size:.86rem;line-height:1.4;color:#24414a}
</style>
""")

LD = {"@context": "https://schema.org", "@type": "ItemList", "name": "Where to eat in %s: restaurants by area" % P["name"],
      "itemListElement": []}
pos = 0
for a in live:
    for h in a["places"]:
        pos += 1
        it = {"@type": "Restaurant", "name": h["name"], "url": h["url"], "servesCuisine": TYPE_LABEL[h["type"]],
              "address": h.get("address") or "%s, Japan" % P["name"]}
        LD["itemListElement"].append({"@type": "ListItem", "position": pos, "item": it})
LDS = '<script type="application/ld+json">\n%s\n</script>\n' % json.dumps(LD, ensure_ascii=False).replace("</", "<\\/")
if head.count("</head>") != 1:
    die("about.html head: </head> not found once")
head = head.replace("</head>", FONT + CSS + stay_eat_tabs.CSS + stay_eat_tabs.JP_HEAD + LDS + "</head>", 1)

TICK = ('<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="#0a8f78"/>'
        '<path d="M7 12.5l3.2 3.2L17 9" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
PIN = ('<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7z" '
       'fill="#E94560"/><circle cx="12" cy="9" r="2.6" fill="#fff"/></svg>')
LEAF = ('<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19c0-8 6-14 15-14-1 9-6 15-14 15" fill="#0a8f78"/>'
        '<path d="M5 19c3-4 6-7 10-9" stroke="#fff" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg>')
SCENE = mountains if PLACE == "hakuba" else skyline


def band(b):
    label, n = BANDS[b]
    dots = "&#9679;" * n + "<b>%s</b>" % ("&#9679;" * (3 - n))
    return '<p class="te-band"><i aria-hidden="true">%s</i>%s</p>' % (dots, label)


def summary():
    hs = [h for a in live for h in a["places"]]
    rows = "".join("<li><i>%d</i> %s</li>" % (sum(1 for h in hs if h["band"] == k), v[0].lower()) for k, v in BANDS.items())
    types = len({h["type"] for h in hs})
    return ('<aside class="ts-sum" aria-label="On this page"><b>%d</b><span>places to eat in %s so far</span><ul>%s'
            '<li><i>%d</i> kinds of food</li></ul></aside>' % (len(hs), e(names(live)), rows, types))


def card(a, h):
    sub = "eats-%s-%s" % (a["key"], h["id"])
    url = e(h["url"]) + ("&amp;" if "?" in h["url"] else "?") + UTM
    host = re.sub(r"^www\.", "", h["url"].split("/")[2])
    ok = ('<p class="ts-ok">%s<span>Facts confirmed by the restaurant, %s</span></p>' % (TICK, e(h["confirmed"]))) if h.get("confirmed") else ""
    badges = "".join('<span class="ts-badge">%s</span>' % e(b) for b in h.get("badges", []))
    rows = [("Bookings", h["booking"]), ("Menu", h.get("menu_en")), ("Payment", h["payment"]), ("Closed", h.get("closed"))]
    dl = "".join("<dt>%s</dt><dd>%s</dd>" % (k, e(v)) for k, v in rows if v)
    diet = ('<p class="te-diet">%s<span>%s</span></p>' % (LEAF, e(h["diet"]))) if h.get("diet") else ""
    facts = "".join("<li>%s</li>" % e(f) for f in h["facts"])
    jp = ('<p class="te-jp" lang="ja">%s</p>' % e(h["jp"])) if h.get("jp") else ""
    return ('<article class="ts-card" data-type="%s" data-ps-placement="%s">'
            '<span class="ts-kind">%s</span><h3>%s</h3>%s%s'
            '<p class="ts-walk">%s<span>%s</span></p>%s'
            '%s%s<dl>%s</dl><ul>%s</ul>'
            '<p class="ts-suits"><b>Suits:</b> %s</p>'
            '<a class="ts-btn" href="%s" target="_blank" rel="noopener" '
            'onclick="if(window.gtag)gtag(\'event\',\'eat_click\',{area:\'%s\',place:\'%s\',type:\'%s\'})">'
            '%s<small>%s</small></a></article>') % (
        h["type"], sub, e(TYPE_LABEL[h["type"]]), e(h["name"]), jp, ok, PIN, e(h["walk"]), band(h["band"]),
        ('<div class="ts-badges">%s</div>' % badges) if badges else "", diet, dl, facts, e(h["suits"]),
        url, a["key"], h["id"], h["type"],
        "Restaurant&rsquo;s booking page" if h.get("url_kind") == "booking" else "Restaurant&rsquo;s own website", e(host))


SUM, PPIC = stay_eat_tabs.jp_hero(summary(), SCENE)   # B382: the Japan look
body = ['<main class="ts">',
        '<section class="ts-hero"><div class="ts-hero-in"><div>' + stay_eat_tabs.html(PLACE, "eat") + stay_eat_tabs.kicker("Our picks &middot; not ads", data["checked"]),
        stay_eat_tabs.h1(PLACE, "Where to eat in"),
        '<p>Pick the area, then the food. For each place: the walk from the %s in its own words, whether you can book, '
        'and how to pay.</p>' % P["near"],
        '<p>Facts from each restaurant&rsquo;s own website or booking page, checked %s. No prices: each card shows a price band '
        'instead. No restaurant paid to be here, and we earn nothing if you eat there.</p>%s<p class="ts-rv">Reviewed every three '
        'months, last on %s. <a href="#how-we-pick">How we pick</a></p></div>%s</div></section>'
        % (e(data["checked"]), PPIC, e(data["reviewed"]), SUM),
        '<div class="ts-wrap">',
        '<div class="ts-areas" role="tablist" aria-label="%s areas">' % P["name"]]
for a in areas:
    if a.get("live"):
        body.append('<button class="ts-area" role="tab" id="tab-%s" aria-controls="area-%s" aria-selected="%s" data-area="%s">%s</button>'
                    % (a["key"], a["key"], "true" if a is live[0] else "false", a["key"], e(a["name"])))
    else:
        body.append('<button class="ts-area" role="tab" aria-selected="false" disabled>%s<small>soon</small></button>' % e(a["name"]))
body.append('</div>')

for a in live:
    body.append('<section class="ts-panel" id="area-%s" role="tabpanel" aria-labelledby="tab-%s"%s>'
                % (a["key"], a["key"], "" if a is live[0] else " hidden"))
    body.append('<div class="ts-intro"><div><h2>%s<span lang="ja">%s</span></h2>' % (e(a["name"]), e(a.get("jp", ""))))
    for p in a.get("intro", []):
        body.append("<p>%s</p>" % e(p))
    body.append('<div class="ts-pg"><span>Staying here too? See <a href="/%s?src=eats#%s">where to stay in %s</a>: '
                'hotels we checked, by area.</span></div>' % (P["stays"], a.get("stays_key", a["key"]), e(a["name"])))
    body.append('</div><aside class="ts-facts"><h3>Good to know about eating in %s</h3><ul>' % e(a["name"]))
    for f in a.get("facts", []):
        body.append("<li>%s</li>" % e(f))
    body.append('</ul><p class="ts-src">%s</p></aside></div>' % e(a.get("facts_source", "")))
    present = [t for t, _ in TYPES if any(h["type"] == t for h in a["places"])]
    body.append('<div class="te-types" role="group" aria-label="%s by food">' % e(a["name"]))
    body.append('<button class="te-type" aria-pressed="true" data-type="all">All<small>%d</small></button>' % len(a["places"]))
    for t in present:
        body.append('<button class="te-type" aria-pressed="false" data-type="%s">%s<small>%d</small></button>'
                    % (t, e(TYPE_LABEL[t]), sum(1 for h in a["places"] if h["type"] == t)))
    body.append('</div><div class="ts-grid">')
    for t in present:
        for h in sorted([h for h in a["places"] if h["type"] == t], key=lambda h: BANDS[h["band"]][1]):
            body.append(card(a, h))
    body.append('</div></section>')

body.append('<p class="ts-note">Each button goes to the restaurant&rsquo;s own website, or its own page on a booking site where it has no website. We earn nothing from these links, '
            'and no restaurant paid to be on this page. Opening days change, above all in holidays and the ski season: '
            'check with the restaurant before you go.</p>')
body.append('<section class="ts-how" id="how-we-pick"><h2>How we pick</h2>'
            '<p class="ts-howlead">Four things decide which places are here, and the list changes as they change.</p><ol>'
            '<li><b>Close to where you are.</b> A short walk from the %s, in the restaurant&rsquo;s own words.</li>'
            '<li><b>Facts from the restaurant itself.</b> Bookings, payment and diet notes, read on its own website (or its own '
            'booking page where it has no website), with the date we read them.</li>'
            '<li><b>Rated well by people in Japan.</b> We read each place&rsquo;s public score on Japan&rsquo;s largest restaurant '
            'review site, and a place needs a good score to be listed.</li>'
            '<li><b>Reviewed every three months.</b> Places whose scores slip drop off, and new ones come in.</li></ol>'
            '<p class="ts-review"><span>Last reviewed: <b>%s</b></span><span>Next review: <b>%s</b></span></p>'
            '<p>No restaurant can pay to be listed. A restaurant can confirm its facts with us, which adds &ldquo;Facts '
            'confirmed by the restaurant&rdquo; to its card, but that does not decide whether it is listed. Price bands are '
            'ours, from each menu: cheap eats, mid-range, or a special night out.</p></section>'
            % (P["near"], e(data["reviewed"]), e(data["next_review"])))
body.append('</div>')
body.append(r"""<script>(function(){
function show(area,type){
 var A=document.querySelectorAll('.ts-area[data-area]'),ok=false;
 A.forEach(function(b){var on=b.getAttribute('data-area')===area;if(on)ok=true;b.setAttribute('aria-selected',on);
  document.getElementById('area-'+b.getAttribute('data-area')).hidden=!on;});
 if(!ok)return;
 var P=document.getElementById('area-'+area),has=P.querySelector('.te-type[data-type="'+type+'"]');if(!has)type='all';
 P.querySelectorAll('.te-type').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-type')===type);});
 P.querySelectorAll('.ts-card').forEach(function(c){c.hidden=!(type==='all'||c.getAttribute('data-type')===type);});
}
function cur(area){var b=document.querySelector('#area-'+area+' .te-type[aria-pressed="true"]');return b?b.getAttribute('data-type'):'all';}
document.querySelectorAll('.ts-area[data-area]').forEach(function(b){b.addEventListener('click',function(){var a=b.getAttribute('data-area');
 show(a,cur(a));try{history.replaceState(null,'','#'+a)}catch(e){}});});
document.querySelectorAll('.te-type').forEach(function(b){b.addEventListener('click',function(){var a=b.closest('.ts-panel').id.slice(5),t=b.getAttribute('data-type');
 show(a,t);try{history.replaceState(null,'','#'+a+(t==='all'?'':'-'+t))}catch(e){}if(window.gtag)gtag('event','eat_type',{area:a,type:t});});});
function fromHash(go){var m=/^#([a-z]+)(?:-([a-z]+))?$/.exec(location.hash);if(!m)return;show(m[1],m[2]||'all');
 if(go){var t=document.querySelector('.ts-areas');if(t)t.scrollIntoView({block:'start'});}}
fromHash(false);window.addEventListener('hashchange',function(){fromHash(true);});
})();</script>""")
w179 = open(os.path.join(ROOT, "tools", "w179_placement_script.py"), encoding="utf-8").read()
m = re.search(r'SCRIPT = """(.*?)"""', w179, re.S)
if not m:
    die("w179's SCRIPT not found")
body.append(m.group(1))
body.append(stay_eat_tabs.foot(PLACE, "eat"))   # B378: the way back to the hub and on
body.append("</main>\n\n")

page = head + "\n".join(body) + tail
old = open(OUT, encoding="utf-8").read() if os.path.isfile(OUT) else ""
if page != old:
    open(OUT, "w", encoding="utf-8").write(page)

sm_path = os.path.join(PUB, "sitemap.xml")
sm = open(sm_path, encoding="utf-8").read()
if "<loc>%s</loc>" % URL not in sm:
    if sm.count("</urlset>") != 1:
        die("sitemap.xml: </urlset> not found once")
    sm = sm.replace("</urlset>", "  <url>\n    <loc>%s</loc>\n    <lastmod>2026-12-18</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n</urlset>" % URL, 1)
    open(sm_path, "w", encoding="utf-8").write(sm)
print("w224 done. /%s, %d live area(s), %d places%s" % (P["slug"], len(live), pos, "" if page == old else " (written)"))
