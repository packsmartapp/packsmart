"""w190: build public/flights.html, "Flights", in the look of /tours and /activities (12 Dec 2026, B227, owner: "flights
and hotels are not done", then "yes, build flights").

What is on it:
- the flight search the page always had: the partner's white-label search (tpwdg.com/wl_web/main.js?wl_id=15248, marker
  711400), its results under it (#tpwl-tickets); when the address carries ?flightSearch= the page shows only the search
  and its results, as before;
- "Popular routes": pick where you fly from (Delhi, Mumbai, Bengaluru, Manila, Jakarta, Singapore, Kuala Lumpur, London,
  New York; the visitor's time zone or ?from=<code> picks one first), then a card per place we write about. Each card is a
  tracked short link (Travelpayouts links API, sub ID "flights") to the flight partner's route page
  aviasales.com/?origin=<IATA>&destination=<IATA>, which shows the cheapest dates for that route with no dates to type.
  The links are in tools/flight_routes.json (made once; also listed in tools/tp_subid_links.json so w121 leaves them).
  Every route was opened in a browser on 12 Dec 2026 and showed fares; routes that did not (Mumbai-Seoul, Kuala Lumpur-
  Bangkok, Manila-Sapporo, Jakarta-Osaka) are not used. To add a route: open the route page, check it shows "Cheapest
  tickets" with fares, make the link through the API with sub ID "flights", add it to both json files.
- a price calendar under the route cards (#calendar, owner 12 Dec 2026: "yes, add the price calendar"): the flight
  partner's calendar widget (tp.media, promo 4041, Sub ID "flightscal" after the marker) for one route, the place picked
  above and a destination from its cards; it loads only when it comes near the screen, and redraws on a new choice
  (GA4 flights_calendar). A day opens the partner's search for those dates, tracked.
- "Hotels" (#hotels, the home page's Hotels card lands here): the hotel search widgets the page always had (Trip.com's
  own programme, D46), until hotel pages by city exist.

Our own words only (D47): no partner names, "partner links" said in the hero note and the disclosure line,
rel="nofollow noopener sponsored". No prices.

Head, menu and footer from public/about.html, the look from w187. Run after w187, then w97, w72, w121 (nothing to do),
w137, w175. Idempotent.
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w187_tours_page as T  # noqa: E402  the look, the hero and the scenes
import w189_activities_page as W  # noqa: E402  the extra scenes (Singapore, Malaysia, Dubai, Maldives, Okinawa)

ROOT, PUB = T.ROOT, T.PUB
OUT = os.path.join(PUB, "flights.html")
URL = "https://www.packsmartapp.com/flights"
ROUTES = os.path.join(ROOT, "tools", "flight_routes.json")
TITLE = "Flights: Search Fares and Popular Routes | PackSmart"
DESC = ("Search flights, or start from a popular route from India, the Philippines, Indonesia, Singapore, Malaysia, "
        "London or New York and see the cheapest dates. Hotel search too.")
WL = '<script type="module" src="https://tpwdg.com/wl_web/main.js?wl_id=15248"></script>\n'

# where you fly from: code, name, the time zones that pick it first
FROM = [
    ("DEL", "Delhi", ["Asia/Kolkata", "Asia/Calcutta"]),
    ("BOM", "Mumbai", []),
    ("BLR", "Bengaluru", []),
    ("MNL", "Manila", ["Asia/Manila"]),
    ("CGK", "Jakarta", ["Asia/Jakarta", "Asia/Pontianak", "Asia/Makassar", "Asia/Jayapura"]),
    ("SIN", "Singapore", ["Asia/Singapore"]),
    ("KUL", "Kuala Lumpur", ["Asia/Kuala_Lumpur", "Asia/Kuching"]),
    ("LON", "London", ["Europe/London", "Europe/Dublin"]),
    ("NYC", "New York", ["America/New_York", "America/Toronto"]),
]
# destination code: name on the card, its drawn scene, a line under it
TO = {
    "TYO": ("Tokyo", "kanto", "Japan"), "OSA": ("Osaka", "kansai", "Japan"), "SPK": ("Sapporo", "hokkaido", "Japan"),
    "FUK": ("Fukuoka", "kyushu", "Japan"), "OKA": ("Okinawa", "okinawa", "Japan"),
    "BKK": ("Bangkok", "thailand", "Thailand"), "DPS": ("Bali", "bali", "Indonesia"),
    "SIN": ("Singapore", "singapore", "Singapore"), "KUL": ("Kuala Lumpur", "malaysia", "Malaysia"),
    "SGN": ("Ho Chi Minh City", "vietnam", "Vietnam"), "HAN": ("Hanoi", "vietnam", "Vietnam"),
    "SEL": ("Seoul", "korea", "South Korea"), "DXB": ("Dubai", "dubai", "United Arab Emirates"),
    "CMB": ("Colombo", "srilanka", "Sri Lanka"), "KTM": ("Kathmandu", "nepal", "Nepal"),
    "MLE": ("Male", "maldives", "Maldives"), "GYD": ("Baku", "azerbaijan", "Azerbaijan"),
    "LON": ("London", "england", "England"), "PAR": ("Paris", "france", "France"), "ROM": ("Rome", "italy", "Italy"),
    "BCN": ("Barcelona", "spain", "Spain"), "LIS": ("Lisbon", "portugal", "Portugal"),
    "ATH": ("Athens", "greece", "Greece"), "ZRH": ("Zurich", "switzerland", "Switzerland"),
    "NYC": ("New York", "usa", "USA"), "YTO": ("Toronto", "canada", "Canada"), "CUN": ("Cancun", "mexico", "Mexico"),
    "MEX": ("Mexico City", "mexico", "Mexico"), "SJO": ("San Jose", "costarica", "Costa Rica"),
    "SYD": ("Sydney", "australia", "Australia"),
}
# the order of the cards for each place you fly from (only routes in flight_routes.json)
ORDER = {
    "DEL": "TYO OSA BKK DPS SIN DXB GYD KTM MLE SEL LON PAR",
    "BOM": "TYO BKK DPS SIN KUL DXB MLE CMB LON PAR ZRH",
    "BLR": "TYO BKK SIN DPS KUL SGN MLE CMB DXB LON",
    "MNL": "TYO OSA FUK OKA SEL SIN BKK HAN DPS",
    "CGK": "TYO SPK SEL SIN BKK KUL DXB",
    "SIN": "TYO OSA SPK SEL BKK DPS HAN SYD LON",
    "KUL": "TYO OSA SPK SEL DPS SGN MLE LON",
    "LON": "TYO BKK DXB ROM BCN LIS ATH ZRH NYC YTO",
    "NYC": "TYO LON PAR ROM BCN LIS CUN SJO MEX YTO",
}
HERO_FAN = ("england", "bali", "kanto")
# the flight partner's price calendar widget (Travelpayouts widgets, promo 4041), Sub ID "flightscal" after the marker,
# our colours, round trip 7 to 14 days; __O__ and __D__ are filled in by the page's script
CAL = ("https://tp.media/content?currency=usd&trs=508747&shmarker=711400.flightscal&searchUrl=www.aviasales.com%2Fsearch"
       "&locale=en&powered_by=false&origin=__O__&destination=__D__&one_way=false&only_direct=false&period=year"
       "&range=7%2C14&primary=%2300C9A7&color_background=%23ffffff&dark=%230f0f23&light=%23FFFFFF&achieve=%23E94560"
       "&promo_id=4041&campaign_id=100")

FAQ = [
    ("What does this page do?",
     "It searches flights for your route and dates through a partner's flight search, which compares fares from airlines "
     "and booking sites. The popular routes open the cheapest dates the search has found for that route, so you can see "
     "when it is cheaper to fly before you choose dates."),
    ("Does PackSmart sell tickets?",
     "No. PackSmart does not sell tickets or take payments. You compare fares on the partner's search and book with the "
     "airline or booking site you choose. The search and the route cards are partner links: PackSmart may earn a "
     "commission at no extra cost to you."),
    ("Why did the fare change when I opened it?",
     "Fares change often, and the cheapest dates come from recent searches, so the fare can differ when you pick your "
     "dates. Check the total with bags and seats on the booking page before you pay."),
    ("Do I need a visa?",
     "It depends on your passport, where you live and every country on the way, including transit stops. Check the "
     "official rules for each country before you book. For Japan, our visa check tells you from your passport."),
]

CSS = """<style id="fl-css">
.fl-search{padding:0 0 10px;margin-top:-150px;position:relative;z-index:2}
.fl-box{background:#fff;border:1px solid rgba(255,255,255,.95);border-radius:20px;padding:18px 18px 14px;box-shadow:0 30px 60px -30px rgba(15,15,35,.55),0 10px 24px -16px rgba(15,15,35,.25)}
.fl-box h2{font-size:1.25rem;margin:0 0 4px;letter-spacing:-.01em}
.fl-box>p{margin:0 0 12px;color:var(--muted);font-size:.9rem}
#tpwl-search{min-height:120px}
#tpwl-tickets{min-height:0}
.fl-disc{font-size:.8rem;color:#6b7080;margin:12px 0 0;line-height:1.5}
.fl-disc a,.tp-faq a{color:#00866f;font-weight:700}
.fl-from{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px;padding:0;list-style:none}
.fl-from button{font:inherit;font-weight:700;font-size:.92rem;padding:9px 15px;border-radius:999px;border:1.5px solid #E94560;background:rgba(255,255,255,.6);color:#c42e4a;cursor:pointer;line-height:1.2}
.fl-from button:hover{background:#fff}
.fl-from button[aria-pressed="true"]{background:#E94560;color:#fff}
.fl-lab{font-weight:700;margin:0 0 10px;color:var(--ink)}
.fl-panel h3.fl-ph{font-size:1.05rem;margin:0 0 12px;color:var(--muted);font-weight:700}
a.tp-card.fl-rt{color:inherit;text-decoration:none}
a.tp-card.fl-rt h3{display:flex;align-items:baseline;gap:6px}
.fl-rt .fl-arr{color:#E94560}
.fl-rt .fl-go{margin-top:auto;padding-top:8px;color:#c42e4a;font-weight:700;font-size:.92rem}
.fl-rt:hover .fl-go{text-decoration:underline}
.fl-hot .fl-box{display:flex;flex-direction:column;align-items:center;gap:10px}
.fl-hot .trip-d{width:100%;overflow:hidden;border-radius:10px}
.fl-hot .trip-d iframe{width:100%;height:200px;border:0;display:block}
.fl-hot .trip-m{display:none;width:320px;max-width:100%;overflow:hidden;border-radius:10px}
.fl-hot .trip-m iframe{width:320px;height:320px;border:0;display:block}
@media (max-width:760px){.fl-search{margin-top:-170px}.fl-hot .trip-d{display:none}.fl-hot .trip-m{display:block}.fl-box{padding:14px 12px 12px}}
.fl-cal{margin:30px 0 0;background:#fff;border:1px solid var(--line);border-radius:20px;padding:20px 20px 14px;box-shadow:0 18px 40px -28px rgba(15,15,35,.4)}
.fl-cal h3{font-size:1.25rem;margin:0 0 4px;letter-spacing:-.01em}
.fl-cal>p{margin:0 0 12px;color:var(--muted);font-size:.92rem;line-height:1.45}
.fl-cal label{display:inline-flex;align-items:center;gap:8px;font-weight:700;margin:0 0 6px}
.fl-cal select{font:inherit;font-weight:700;padding:8px 34px 8px 12px;border-radius:999px;border:1.5px solid #00C9A7;background:#fff;color:var(--ink);max-width:100%}
#flCal{min-height:420px;margin:0 -8px}
.fl-cal small{display:block;color:#777;font-size:.78rem;margin-top:6px}
@media (max-width:760px){.fl-cal{padding:16px 12px 12px}#flCal{min-height:380px;margin:0 -6px}}
body.showing-results .tp-hero,body.showing-results .fl-hide{display:none}
body.showing-results .fl-search{margin-top:0;padding-top:90px}
</style>"""

JS = """<script>
(function(){
  if (location.search.indexOf('flightSearch') > -1) document.body.classList.add('showing-results');
  var tz = __TZ__, CAL = __CAL__, bar = document.getElementById('flFrom');
  if (!bar) return;
  var btns = bar.querySelectorAll('button'), panels = document.querySelectorAll('.fl-panel');
  function pick(code, track) {
    var ok = false;
    btns.forEach(function (b) { var on = b.getAttribute('data-o') === code; b.setAttribute('aria-pressed', on ? 'true' : 'false'); ok = ok || on; });
    if (!ok) return false;
    panels.forEach(function (p) { p.hidden = p.getAttribute('data-o') !== code; });
    if (track && typeof gtag === 'function') gtag('event', 'flights_from', { from: code });
    return true;
  }
  btns.forEach(function (b) { b.addEventListener('click', function () { pick(b.getAttribute('data-o'), true); }); });
  // the price calendar: one route at a time, the destinations of the place picked above; loads when it comes near the screen
  var sel = document.getElementById('flTo'), box = document.getElementById('flCal'), from = '', seen = false;
  function draw() {
    if (!seen || !from || !sel.value) return;
    box.innerHTML = '';
    var sc = document.createElement('script');
    sc.async = true; sc.charset = 'utf-8';
    sc.src = CAL.replace('__O__', from).replace('__D__', sel.value);
    box.appendChild(sc);
  }
  function fill(code) {
    from = code; var keep = sel.value; sel.innerHTML = '';
    document.querySelectorAll('.fl-panel[data-o="' + code + '"] .fl-rt').forEach(function (a) {
      var o = document.createElement('option'); o.value = a.getAttribute('data-d'); o.textContent = a.querySelector('h3').textContent; sel.appendChild(o);
    });
    if (keep && sel.querySelector('option[value="' + keep + '"]')) sel.value = keep;
    draw();
  }
  if (sel && box) {
    var p0 = pick; pick = function (code, track) { var ok = p0(code, track); if (ok) fill(code); return ok; };
    sel.addEventListener('change', function () { draw(); if (typeof gtag === 'function') gtag('event', 'flights_calendar', { from: from, to: sel.value }); });
    var go = function () { if (!seen) { seen = true; draw(); } };
    if ('IntersectionObserver' in window) { var io = new IntersectionObserver(function (e) { if (e[0].isIntersecting) { io.disconnect(); go(); } }, { rootMargin: '400px' }); io.observe(box); } else go();
  }
  var q = (new URLSearchParams(location.search).get('from') || '').toUpperCase(), z = '';
  try { z = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
  if (!(q && pick(q)) && !(tz[z] && pick(tz[z]))) pick(btns[0].getAttribute('data-o'));
})();
</script>
"""


def die(msg):
    print("w190: " + msg)
    sys.exit(1)


def esc(s):
    return html.escape(s, quote=True)


def routes():
    r = json.load(open(ROUTES, encoding="utf-8"))
    for k, link in r.items():
        if not re.fullmatch(r"[A-Z]{3}-[A-Z]{3}", k) or not re.fullmatch(r"https://aviasales\.tpo\.lu/[A-Za-z0-9]+", link):
            die("flight_routes.json: bad entry %s %s" % (k, link))
    return r


def route_card(o, oname, d, link):
    name, scene, country = TO[d]
    if scene not in T.IMG_V:
        die("no drawn scene for " + scene)
    return ('<a class="tp-card fl-rt" data-d="%s" href="%s" target="_blank" rel="nofollow noopener sponsored">%s'
            '<h3>%s</h3><p>%s, from %s</p><span class="fl-go">See the cheapest dates &rarr;</span></a>'
            % (d, link, T.pic(scene), esc(name), esc(country), esc(oname)))


def build_body(r):
    used = set()
    chips, panels = "", ""
    for o, oname, _ in FROM:
        ds = ORDER[o].split()
        cards = ""
        for d in ds:
            k = o + "-" + d
            if k not in r:
                die("no link for route " + k)
            used.add(k)
            cards += route_card(o, oname, d, r[k])
        chips += '<li><button type="button" data-o="%s" aria-pressed="false">%s</button></li>' % (o, esc(oname))
        panels += ('<div class="fl-panel" data-o="%s" data-ps-placement="flightspage-%s"><h3 class="fl-ph">From %s</h3>'
                   '<div class="tp-grid">%s</div></div>' % (o, o.lower(), esc(oname), cards))
    if used != set(r):
        die("routes in flight_routes.json not on the page: " + ", ".join(sorted(set(r) - used)))
    faq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in FAQ)
    faq = faq.replace("our visa check tells you", '<a href="/blog/do-i-need-a-visa-for-japan?src=flights">our visa check</a> tells you', 1)
    return ('<main class="tp"><div class="tp-fly" aria-hidden="true"></div>'
            '<section class="tp-hero">' + T.walkers() + '<div class="tp-wrap"><div><p class="tp-kick">Flights</p>'
            '<h1>Find your flight, then the cheapest dates to fly</h1>'
            '<p class="tp-lead">Search your route and dates below, or start from a popular route: each one shows the '
            'cheapest dates found for it, before you choose yours.</p>'
            '<ul class="tp-jump"><li><a href="#routes">Popular routes</a></li><li><a href="#hotels">Hotels</a></li>'
            '<li><a href="/activities?src=flights">Tours and activities</a></li></ul>'
            '<p class="tp-note">The search, the route cards and the hotel search are partner links: PackSmart may earn a '
            'commission at no extra cost to you.</p></div><div class="tp-fan" aria-hidden="true">%s</div></div></section>'
            '<section class="fl-search"><div class="tp-wrap"><div class="fl-box" data-ps-placement="flightspage-search">'
            '<h2>Search flights</h2><p>Change the language and currency inside the search.</p>'
            '<div id="tpwl-search"></div><div id="tpwl-tickets"></div>'
            '<p class="fl-disc">PackSmart is not a travel agency. The flight search is run by a partner: when you pick a '
            'result, you book on the airline&rsquo;s or booking site&rsquo;s own page, under its terms. Fares change '
            'often. <a href="/terms">Full terms</a></p></div></div></section>'
            '<section class="tp-sec fl-hide" id="routes"><div class="tp-wrap"><h2>Popular routes</h2>'
            '<p class="fl-lab">Where do you fly from?</p><ul class="fl-from" id="flFrom">%s</ul>%s'
            '<div class="fl-cal" id="calendar" data-ps-placement="flightspage-calendar"><h3>Price calendar</h3>'
            '<p>Fares found for each month and day, for a round trip of 7 to 14 days. Tap a month to see its days, '
            'then a day to search it (partner search).</p>'
            '<label for="flTo">To</label> <select id="flTo" aria-label="Destination"></select>'
            '<div id="flCal"></div><small>Fares come from recent searches and change often.</small></div></div></section>'
            '<section class="tp-sec fl-hot fl-hide" id="hotels"><div class="tp-wrap"><h2>Hotels</h2>'
            '<div class="fl-box" data-ps-placement="flightspage-hotels"><p>Search and compare hotel prices for your dates.</p>'
            '<div class="trip-d"><iframe src="https://www.trip.com/partners/ad/S14633845?Allianceid=8011242&amp;SID=303108282&amp;trip_sub1=searchbox-hotels" '
            'id="S14633845" title="Hotel search (partner)" loading="lazy" scrolling="no"></iframe></div>'
            '<div class="trip-m"><iframe src="https://www.trip.com/partners/ad/S14608967?Allianceid=8011242&amp;SID=303108282&amp;trip_sub1=searchbox-hotels" '
            'title="Hotel search (partner)" loading="lazy" scrolling="no"></iframe></div></div></div></section>'
            '<section class="tp-fit fl-hide"><div class="tp-wrap"><div class="tp-box"><h2>Before you book</h2><ul>'
            '<li>check the total with bags and seats</li><li>check the entry and transit rules for every stop</li>'
            '<li>leave time between flights on separate tickets</li></ul></div></div></section>'
            '<section class="tp-faq fl-hide"><div class="tp-wrap"><h2>Good to know</h2>%s'
            '<p class="tp-disc">The flight search, the route cards and the hotel search are partner links: PackSmart may '
            'earn a commission at no extra cost to you. <a href="/affiliate-disclosure">Affiliate disclosure</a></p>'
            '</div></section></main>\n'
            % ("".join(T.pic(k, "tp-pc", False) for k in HERO_FAN), chips, panels, faq))


def jsonld():
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.packsmartapp.com/"},
        {"@type": "ListItem", "position": 2, "name": "Flights", "item": URL}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    return "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(o, ensure_ascii=False) for o in (crumbs, faq))


def main():
    T.write_scenes()
    W.write_extra_scenes()
    r = routes()
    about = open(os.path.join(PUB, "about.html"), encoding="utf-8").read()
    i_hero, i_foot = about.find("<!-- HERO -->"), about.find('<footer class="footer">')
    if i_hero < 0 or i_foot < i_hero:
        die("about.html: the HERO comment or the footer was not found")
    head, tail = about[:i_hero], about[i_foot:]

    def swap(s, rx, new, what):
        s2, n = re.subn(rx, lambda m: new, s, count=1)
        if n != 1:
            die("about.html head: %s not found" % what)
        return s2
    head = swap(head, r"<title>[^<]*</title>", "<title>%s</title>" % html.escape(TITLE, quote=False), "title")
    head = swap(head, r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(DESC), "description")
    head = swap(head, r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % URL, "canonical")
    head = swap(head, r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % URL, "og:url")
    head = swap(head, r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % esc(TITLE), "og:title")
    head = swap(head, r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % esc(DESC), "og:description")
    head = swap(head, r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % esc(TITLE), "twitter:title")
    head = swap(head, r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % esc(DESC), "twitter:description")
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", head, flags=re.S)
    if head.count("</head>") != 1 or tail.count("</body>") != 1:
        die("about.html: </head> or </body> not found once")
    head = head.replace("</head>", WL + T.FONTS + T.CSS + CSS + jsonld() + "</head>", 1)
    tz = {z: o for o, _, zs in FROM for z in zs}
    tail = tail.replace("</body>", JS.replace("__TZ__", json.dumps(tz)).replace("__CAL__", json.dumps(CAL)) + T.placement_script().rstrip() + "\n</body>", 1)
    page = head + build_body(r) + tail
    if page.count('id="nav"') != 1 or page.count('<footer class="footer">') != 1:
        die("flights.html: menu or footer not found exactly once")
    for need in ('id="tpwl-search"', 'id="tpwl-tickets"', 'id="hotels"', "wl_id=15248", "S14633845", "S14608967"):
        if page.count(need) != (2 if need == "S14633845" else 1):
            die("flights.html: %s not found the expected number of times" % need)
    old = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
    if old != page:
        open(OUT, "w", encoding="utf-8").write(page)
        print("w190: wrote public/flights.html (%d bytes, %d routes)" % (len(page), len(r)))
    else:
        print("w190: public/flights.html already up to date")


if __name__ == "__main__":
    main()
