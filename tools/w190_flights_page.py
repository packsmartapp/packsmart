"""w190: build public/flights.html, "Flights", in the look of /tours and /activities (12 Dec 2026, B227, owner: "flights
and hotels are not done", then "yes, build flights").

Since 17 Dec 2026 (B334, D87, owner: "Start the switch") every flight link goes to Trip.com, our direct partner
(Allianceid 8011242, SID 303108282, the same account as /hotels), not Aviasales: in the owner's price check on 17 Dec
2026 Trip.com was about 10% cheaper on every matching flight (Delhi-Tokyo, Mumbai-Bangkok), and Aviasales, a
metasearch, paid nothing on low-cost airlines such as IndiGo.

What is on it:
- a flight search of our own (from, to, dates, travellers): it opens Trip.com's flight results for those dates
  (/flights/showfarefirst, trip_sub1 "flightspage-search"); a city we do not list, or typed as a 3-letter code that is
  not ours, opens Trip.com's flight search page to finish there. The white-label search (wl_id=15248) and the price
  calendar widget are gone with Aviasales;
- "Popular routes": pick where you fly from (London, Paris, New York, Toronto, Dubai, Singapore, Sydney, Kuala Lumpur,
  Manila, Jakarta, Delhi, Mumbai, Bengaluru; Paris, Toronto, Dubai and Sydney added 12 Dec 2026, B239, their routes checked
  in a browser that day (Sydney-Osaka and Toronto-San Jose showed no fares, not used); ?from=<code> or the visitor's time zone picks one first, a zone with no exact match by its region (REGION),
  anything else London), then a card per place we write about. Each card is a
  tracked short link (Travelpayouts links API, sub ID "flights") to the flight partner's route page
  aviasales.com/?origin=<IATA>&destination=<IATA>, which shows the cheapest dates for that route with no dates to type.
  The links are in tools/flight_routes.json (made once; also listed in tools/tp_subid_links.json so w121 leaves them).
  Every route was opened in a browser on 12 Dec 2026 and showed fares; routes that did not (Mumbai-Seoul, Kuala Lumpur-
  Bangkok, Manila-Sapporo, Jakarta-Osaka) are not used. Since 17 Dec 2026 each card links Trip.com's route page
  /flights/<from>-to-<to>/airfares-<o>-<d>/ (CITY below gives Trip.com's city code and the name in the address),
  trip_sub1 "flights-<o>-<d>"; tools/flight_routes.json is now just the list of routes. To add a route: add it there
  and to ORDER, and open its Trip.com page in a browser to see it shows fares.
- the "from" fares on the cards (api/route-fares.js) still come from Travelpayouts' flight price data (recent searches
  across booking sites), said as such on the page.
- No hotel box since 12 Dec 2026 (owner: "not required now in flights page, as we have a dedicated hotels page"):
  hotels live on /hotels (w191); the disclosure line links there.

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
DESC = ("Search flights, or start from a popular route from London, Paris, New York, Toronto, Dubai, Singapore, "
        "Sydney, Asia or India and see the cheapest dates.")
TRIP = "Allianceid=8011242&SID=303108282"   # our Trip.com affiliate account (the same as /hotels)

# where you fly from: code, name, the time zones that pick it first
FROM = [
    ("LON", "London", ["Europe/London", "Europe/Dublin"]),
    ("PAR", "Paris", ["Europe/Paris", "Europe/Brussels", "Europe/Luxembourg", "Europe/Monaco"]),
    ("NYC", "New York", ["America/New_York"]),
    ("YTO", "Toronto", ["America/Toronto", "America/Montreal", "America/Vancouver", "America/Edmonton", "America/Winnipeg",
                        "America/Halifax", "America/St_Johns", "America/Regina"]),
    ("DXB", "Dubai", ["Asia/Dubai", "Asia/Muscat", "Asia/Qatar", "Asia/Bahrain", "Asia/Kuwait", "Asia/Riyadh"]),
    ("SIN", "Singapore", ["Asia/Singapore"]),
    ("SYD", "Sydney", ["Australia/Sydney", "Australia/Melbourne", "Australia/Brisbane", "Australia/Adelaide",
                       "Australia/Perth", "Australia/Hobart", "Australia/Darwin", "Pacific/Auckland"]),
    ("KUL", "Kuala Lumpur", ["Asia/Kuala_Lumpur", "Asia/Kuching"]),
    ("MNL", "Manila", ["Asia/Manila"]),
    ("CGK", "Jakarta", ["Asia/Jakarta", "Asia/Pontianak", "Asia/Makassar", "Asia/Jayapura"]),
    ("DEL", "Delhi", ["Asia/Kolkata", "Asia/Calcutta"]),
    ("BOM", "Mumbai", []),
    ("BLR", "Bengaluru", []),
]
# a time zone with no exact match: its region picks the nearest place we have; anything else gets the first (London)
# (owner, 12 Dec 2026: "why is this mostly India focussed" -- every unmatched visitor used to land on Delhi)
REGION = [("Europe/", "LON"), ("Africa/", "LON"), ("Atlantic/", "LON"), ("America/", "NYC"),
          ("Australia/", "SYD"), ("Pacific/", "SYD"), ("Asia/", "SIN")]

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
    "PAR": "TYO OSA NYC BKK ROM LIS ATH BCN ZRH DXB MLE YTO",
    "YTO": "TYO LON PAR ROM BCN LIS ATH CUN NYC SEL MEX",
    "DXB": "TYO OSA LON PAR BKK DPS MLE GYD KTM CMB SIN SEL",
    "SYD": "TYO BKK DPS SIN SEL HAN KUL SGN LON",
}
HERO_FAN = ("selfie-pisa", "selfie-wall", "selfie-london")  # selfies at Pisa, the Great Wall and Tower Bridge (owner, 12 Dec 2026)
# Trip.com's city code and the name in its route addresses, for every code on the page (Jakarta and Baku by city code)
CITY = {
    "LON": ("lon", "london"), "PAR": ("par", "paris"), "NYC": ("nyc", "new-york"), "YTO": ("yto", "toronto"),
    "DXB": ("dxb", "dubai"), "SIN": ("sin", "singapore"), "SYD": ("syd", "sydney"), "KUL": ("kul", "kuala-lumpur"),
    "MNL": ("mnl", "manila"), "CGK": ("jkt", "jakarta"), "DEL": ("del", "delhi"), "BOM": ("bom", "mumbai"),
    "BLR": ("blr", "bangalore"), "TYO": ("tyo", "tokyo"), "OSA": ("osa", "osaka"), "SPK": ("spk", "sapporo"),
    "FUK": ("fuk", "fukuoka"), "OKA": ("oka", "okinawa"), "BKK": ("bkk", "bangkok"), "DPS": ("dps", "bali"),
    "SGN": ("sgn", "ho-chi-minh-city"), "HAN": ("han", "hanoi"), "SEL": ("sel", "seoul"), "CMB": ("cmb", "colombo"),
    "KTM": ("ktm", "kathmandu"), "MLE": ("mle", "male"), "GYD": ("bak", "baku"), "ROM": ("rom", "rome"),
    "BCN": ("bcn", "barcelona"), "LIS": ("lis", "lisbon"), "ATH": ("ath", "athens"), "ZRH": ("zrh", "zurich"),
    "CUN": ("cun", "cancun"), "MEX": ("mex", "mexico-city"), "SJO": ("sjo", "san-jose"),
}


def trip_route(o, d):
    (oc, on), (dc, dn) = CITY[o], CITY[d]
    return "https://www.trip.com/flights/%s-to-%s/airfares-%s-%s/?%s&trip_sub1=flights-%s-%s" % (on, dn, oc, dc, TRIP, oc, dc)


FAQ = [
    ("What does this page do?",
     "It opens a partner's flight booking site with the flights for your route and dates. The popular routes open the "
     "partner's page for that route, with its fares by month, so you can see when it is cheaper to fly before you "
     "choose dates."),
    ("Does PackSmart sell tickets?",
     "No. PackSmart does not sell tickets or take payments. You compare fares and book on the partner's site, under "
     "its terms. The search and the route cards are partner links: PackSmart may earn a "
     "commission at no extra cost to you."),
    ("Why did the fare change when I opened it?",
     "Fares change often, and the \u201cfrom\u201d fares on the cards come from recent searches, so the fare can differ "
     "when you pick your dates. Check the total with bags and seats on the booking page before you pay."),
    ("Do I need a visa?",
     "It depends on your passport, where you live and every country on the way, including transit stops. Check the "
     "official rules for each country before you book. For Japan, our visa check tells you from your passport."),
]

CSS = """<style id="fl-css">
.fl-search{padding:44px 0 10px;position:relative;z-index:2}
.fl-box{background:#fff;border:1px solid rgba(255,255,255,.95);border-radius:20px;padding:18px 18px 14px;box-shadow:0 30px 60px -30px rgba(15,15,35,.55),0 10px 24px -16px rgba(15,15,35,.25)}
.fl-box>p{margin:0 0 12px;color:var(--muted);font-size:.9rem}
/* the search as a boarding pass (owner, 12 Dec 2026: "make it look cooler"): a navy stub with the title and a barcode, a perforated tear line, the search below */
.fl-pass-box{padding:0;overflow:visible}
.fl-stub{display:flex;align-items:center;gap:14px;padding:16px 20px;border-radius:20px 20px 0 0;color:#fff;background:radial-gradient(60% 140% at 100% 0%,rgba(0,201,167,.35),transparent 60%),linear-gradient(120deg,#13142e,#24275a)}
.fl-stub .fl-ic{flex:none;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.25)}
.fl-stub .fl-ic svg{width:24px;height:18px;fill:#5ee6cc;transform:rotate(-20deg)}
.fl-stub h2{margin:0;font-size:1.3rem;letter-spacing:-.01em;color:#fff}
.fl-stub small{display:block;color:#aeb3d1;font-size:.8rem;font-weight:500;margin-top:2px}
.fl-bar{margin-left:auto;flex:none;width:150px;height:38px;opacity:.8;background:repeating-linear-gradient(90deg,#fff 0 2px,transparent 2px 4px,#fff 4px 5px,transparent 5px 8px,#fff 8px 11px,transparent 11px 13px)}
.fl-tear{position:relative;height:0;border-top:2px dashed #d9d4ea;margin:0 22px}
.fl-tear::before,.fl-tear::after{content:"";position:absolute;top:-12px;width:22px;height:22px;border-radius:50%;background:var(--paper);box-shadow:inset 0 0 0 1px rgba(15,15,35,.06)}
.fl-tear::before{left:-34px}.fl-tear::after{right:-34px}
.fl-in{padding:12px 20px 16px}
.fl-in>p.fl-tip{margin:0 0 6px;color:var(--muted);font-size:.85rem}
/* our own search form (17 Dec 2026, B334) */
.fl-form{display:grid;grid-template-columns:1fr 1fr 1fr 1fr 110px auto;gap:10px;align-items:end;margin:0}
.fl-form label{display:block;font-size:.8rem;font-weight:700;color:var(--muted);min-width:0}
.fl-form input,.fl-form select{display:block;width:100%;box-sizing:border-box;margin-top:4px;font:inherit;font-size:1rem;color:var(--ink);height:48px;padding:0 12px;border:1.5px solid #d9d4ea;border-radius:12px;background:#fff;min-width:0}
.fl-form input:focus,.fl-form select:focus{outline:none;border-color:#00C9A7;box-shadow:0 0 0 3px rgba(0,201,167,.18)}
.fl-form button{font:inherit;font-weight:700;font-size:1rem;height:48px;padding:0 20px;border:0;border-radius:12px;background:#E94560;color:#fff;cursor:pointer;white-space:nowrap}
.fl-form button:hover{background:#c42e4a}
.fl-err{color:#c42e4a;font-size:.85rem;margin:8px 0 0;font-weight:700}
@media (max-width:980px){.fl-form{grid-template-columns:1fr 1fr}.fl-form button{grid-column:1/-1}}
@media (max-width:420px){.fl-form{gap:8px}}
.fl-disc{font-size:.8rem;color:#6b7080;margin:12px 0 0;line-height:1.5}
.fl-disc a,.tp-faq a{color:#00866f;font-weight:700}
.fl-from{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 10px;padding:0;list-style:none}
.fl-from button{font:inherit;font-weight:700;font-size:.92rem;padding:9px 15px;border-radius:999px;border:1.5px solid #E94560;background:rgba(255,255,255,.6);color:#c42e4a;cursor:pointer;line-height:1.2}
.fl-from button:hover{background:#fff}
.fl-from button[aria-pressed="true"]{background:#E94560;color:#fff}
.fl-lab{font-weight:700;margin:0 0 10px;color:var(--ink)}
.fl-note{margin:0 0 18px;color:var(--muted);font-size:.85rem}
.fl-panel h3.fl-ph{font-size:1.05rem;margin:0 0 12px;color:var(--muted);font-weight:700}
/* the route cards as boarding passes (owner: "can you make look cooler?"): the drawing, a live fare tag, then the airport codes with a flight path, a tear line and the call */
a.tp-card.fl-rt{color:inherit;text-decoration:none;gap:0;padding-bottom:14px}
.fl-rt .tp-pic{margin-bottom:0}
.fl-fare{position:absolute;top:12px;right:12px;z-index:2;background:#fff;color:var(--ink);font-weight:700;font-size:.82rem;line-height:1.15;padding:6px 10px;border-radius:12px;box-shadow:0 8px 18px -8px rgba(15,15,35,.55);text-align:right}
.fl-fare b{display:block;font-size:1.05rem;color:#c42e4a;letter-spacing:-.01em}
.fl-fare[hidden]{display:none}
.fl-pass{display:flex;align-items:center;gap:10px;padding:14px 0 10px}
.fl-pass>div{min-width:0}
.fl-pass b{display:block;font-size:1.55rem;letter-spacing:.04em;line-height:1;font-variant-numeric:tabular-nums}
.fl-pass small{display:block;color:var(--muted);font-size:.8rem;margin-top:4px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.fl-pass .fl-r{text-align:right}
.fl-path{flex:1;position:relative;height:16px;min-width:40px}
.fl-path::before{content:"";position:absolute;left:0;right:0;top:50%;border-top:2px dotted rgba(233,69,96,.55)}
.fl-path svg{position:absolute;left:50%;top:0;width:22px;height:16px;margin-left:-11px;fill:#E94560;transition:transform .5s ease}
.fl-rt:hover .fl-path svg{transform:translateX(18px)}
.fl-rt h3{font-size:1.05rem;margin:0}
.fl-rt p.fl-c{margin:2px 0 0;font-size:.86rem}
.fl-rt .fl-go{margin-top:auto;padding-top:10px;border-top:2px dashed rgba(15,15,35,.12);color:#c42e4a;font-weight:700;font-size:.92rem}
.fl-rt .fl-sp{flex:1;min-height:10px}
.fl-rt:hover .fl-go{text-decoration:underline}
@media (max-width:760px){.fl-box{padding:14px 12px 12px}.fl-pass-box{padding:0}.fl-stub{padding:14px}.fl-bar{display:none}.fl-in{padding:10px 12px 14px}.fl-tear{margin:0 14px}.fl-tear::before{left:-26px}.fl-tear::after{right:-26px}}
</style>"""

JS = """<script>
(function(){
  // our own flight search: opens the partner's results for the route and dates (17 Dec 2026, B334)
  var f = document.getElementById('flForm'), C0 = __CODES__, TRIP = __TRIP__, CODES = {};
  for (var n in C0) CODES[n.toLowerCase()] = C0[n];
  if (f) {
    var dd = document.getElementById('flDd'), rd = document.getElementById('flRd');
    var pad = function (n) { return (n < 10 ? '0' : '') + n; };
    var day = function (x) { return x.getFullYear() + '-' + pad(x.getMonth() + 1) + '-' + pad(x.getDate()); };
    var t0 = new Date(); dd.min = rd.min = day(t0);
    dd.addEventListener('change', function () { rd.min = dd.value || day(t0); if (rd.value && rd.value < dd.value) rd.value = ''; });
    var code = function (v) {
      v = (v || '').trim(); var k = v.toLowerCase();
      if (CODES[k]) return CODES[k];
      if (/^[a-z]{3}$/i.test(v)) return k;
      return '';
    };
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var o = code(f.elements.from.value), d = code(f.elements.to.value), err = document.getElementById('flErr'), u;
      err.hidden = true;
      if (o && d && o === d) { err.textContent = 'Pick two different cities.'; err.hidden = false; return; }
      if (o && d && dd.value) {
        u = 'https://www.trip.com/flights/showfarefirst?dcity=' + o + '&acity=' + d + '&ddate=' + dd.value +
            (rd.value ? '&rdate=' + rd.value + '&triptype=rt' : '&triptype=ow') + '&class=y&quantity=' + f.elements.pax.value +
            '&searchboxarg=t&' + TRIP + '&trip_sub1=flightspage-search';
      } else {
        u = 'https://www.trip.com/flights/?' + TRIP + '&trip_sub1=flightspage-search';
      }
      if (typeof gtag === 'function') gtag('event', 'flights_search', { from: o || 'other', to: d || 'other', placement: 'flightspage-search' });
      var w = window.open(u, '_blank', 'noopener');
      if (!w) location.href = u;
    });
  }
  var tz = __TZ__, rg = __RG__, bar = document.getElementById('flFrom');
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
  // live "from" fares on the route cards (api/route-fares.js), once per departure city; the cards work without them
  var fares = {};
  function money(n) { return '$' + Number(n).toLocaleString('en-US'); }
  function showFares(code, f) {
    document.querySelectorAll('.fl-panel[data-o="' + code + '"] .fl-fare').forEach(function (el) {
      var v = f[el.getAttribute('data-d')];
      if (v) { el.innerHTML = 'from<b></b>'; el.querySelector('b').textContent = money(v); el.hidden = false; }
    });
  }
  function loadFares(code) {
    if (fares[code]) return;
    fares[code] = 1;
    fetch('/api/route-fares?from=' + code).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
      if (j && j.ok && j.fares) { showFares(code, j.fares); var n = document.getElementById('flNote'); if (n) n.hidden = false; }
    }).catch(function () {});
  }
  var p0 = pick;
  pick = function (code, track) { var ok = p0(code, track); if (ok) loadFares(code); return ok; };
  var q = (new URLSearchParams(location.search).get('from') || '').toUpperCase(), z = '';
  try { z = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
  var r = tz[z] || '';
  if (!r) for (var i = 0; i < rg.length; i++) if (z.indexOf(rg[i][0]) === 0) { r = rg[i][1]; break; }
  if (!(q && pick(q)) && !(r && pick(r))) pick(btns[0].getAttribute('data-o'));
})();
</script>
"""


def die(msg):
    print("w190: " + msg)
    sys.exit(1)


def esc(s):
    return html.escape(s, quote=True)


def routes():
    r = {}
    for k in json.load(open(ROUTES, encoding="utf-8")):
        if not re.fullmatch(r"[A-Z]{3}-[A-Z]{3}", k) or k in r:
            die("flight_routes.json: bad or repeated route %s" % k)
        o, d = k.split("-")
        if o not in CITY or d not in CITY:
            die("no Trip.com city code for " + k)
        r[k] = trip_route(o, d)
    return r


PLANE = ('<svg viewBox="-11 -8 22 16"><path d="M-9 0 L6 -1.6 L9 0 L6 1.6 Z"/><path d="M-1 0 L-5 -7 L-2 -7 L4 0 L-2 7 L-5 7 Z"/>'
         '<path d="M-8 0 L-10 -3.5 L-8.5 -3.5 L-6 0 L-8.5 3.5 L-10 3.5 Z"/></svg>')


def route_card(o, oname, d, link):
    name, scene, country = TO[d]
    if scene not in T.IMG_V:
        die("no drawn scene for " + scene)
    return ('<a class="tp-card fl-rt" data-d="%s" href="%s" target="_blank" rel="nofollow noopener sponsored">%s'
            '<span class="fl-fare" data-d="%s" hidden></span>'
            '<div class="fl-pass"><div><b>%s</b><small>%s</small></div><span class="fl-path" aria-hidden="true">%s</span>'
            '<div class="fl-r"><b>%s</b><small>%s</small></div></div>'
            '<h3>%s</h3><p class="fl-c">%s</p><span class="fl-sp"></span><span class="fl-go">See fares by month &rarr;</span></a>'
            % (d, link, T.pic(scene), d, o, esc(oname), PLANE, d, esc(name), esc(name) + ", " + esc(country),
               "Return flights from " + esc(oname)))


def codes():
    """City name (lower case, as typed) to Trip.com's city code, for the search form: our cities and their codes."""
    out = {}
    names = dict((o, n) for o, n, _ in FROM)
    names.update((d, v[0]) for d, v in TO.items())
    for k, (c, _) in CITY.items():
        out[names[k]] = c
        out[k.lower()] = c
    return out


def write_api_routes(r):
    by = {}
    for k in sorted(r):
        o, d = k.split("-")
        by.setdefault(o, []).append(d)
    js = ("// Written by tools/w190_flights_page.py from tools/flight_routes.json: the routes on /flights, the only ones\n"
          "// api/route-fares.js answers for. Do not edit by hand.\n"
          "export const ROUTES = " + json.dumps(by, sort_keys=True) + ";\n")
    f = os.path.join(ROOT, "api", "_flight_routes.js")
    if not os.path.exists(f) or open(f, encoding="utf-8").read() != js:
        open(f, "w", encoding="utf-8").write(js)
        print("w190: wrote api/_flight_routes.js")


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
    return ('<main class="tp"><div class="tp-fly" aria-hidden="true"><i></i></div>'
            '<section class="tp-hero">' + T.walkers() + '<div class="tp-wrap"><div><p class="tp-kick">Flights</p>'
            '<h1>Find your flight, then the cheapest dates to fly</h1>'
            '<p class="tp-lead">Search your route and dates below, or start from a popular route: each one opens its '
            'fares by month, so you can see when it is cheaper to fly before you choose dates.</p>'
            '<ul class="tp-jump"><li><a href="#routes">Popular routes</a></li>'
            '<li><a href="/hotels?src=flights">Hotels</a></li><li><a href="/activities?src=flights">Attractions</a></li></ul>'
            '<p class="tp-note">The search and the route cards are partner links: PackSmart may earn a '
            'commission at no extra cost to you.</p></div><div class="tp-fan" aria-hidden="true">%s</div></div></section>'
            '<section class="fl-search"><div class="tp-wrap"><div class="fl-box fl-pass-box" data-ps-placement="flightspage-search">'
            '<div class="fl-stub"><span class="fl-ic" aria-hidden="true">__PLANE__</span><div><h2>Search flights</h2>'
            '<small>Any route, any dates</small></div><span class="fl-bar" aria-hidden="true"></span></div>'
            '<div class="fl-tear" aria-hidden="true"></div><div class="fl-in">'
            '<form class="fl-form" id="flForm" novalidate>'
            '<label for="flO">From<input id="flO" name="from" list="flCities" autocomplete="off" placeholder="City" required></label>'
            '<label for="flD">To<input id="flD" name="to" list="flCities" autocomplete="off" placeholder="City" required></label>'
            '<label for="flDd">Depart<input id="flDd" name="ddate" type="date" required></label>'
            '<label for="flRd">Return (optional)<input id="flRd" name="rdate" type="date"></label>'
            '<label for="flPax">Travellers<select id="flPax" name="pax">__PAX__</select></label>'
            '<button type="submit">Search flights</button></form>'
            '<datalist id="flCities">__CITIES__</datalist>'
            '<p class="fl-err" id="flErr" role="alert" hidden></p>'
            '<p class="fl-disc">Opens the partner&rsquo;s flight search in a new tab (partner link). PackSmart is not a '
            'travel agency: you book on the partner&rsquo;s site, under its terms. Fares change often. '
            '<a href="/terms">Full terms</a></p></div></div></div></section>'
            '<section class="tp-sec fl-hide" id="routes"><div class="tp-wrap"><h2>Popular routes</h2>'
            '<p class="fl-lab">Where do you fly from?</p><ul class="fl-from" id="flFrom">%s</ul>'
            '<p class="fl-note" id="flNote" hidden>&ldquo;From&rdquo; fares are the lowest return fares found in recent '
            'flight searches across booking sites, in US dollars. They change often; the dates and the final fare are on '
            'the partner&rsquo;s page.</p>%s</div></section>'
            '<section class="tp-fit fl-hide"><div class="tp-wrap"><div class="tp-box"><h2>Before you book</h2><ul>'
            '<li>check the total with bags and seats</li><li>check the entry and transit rules for every stop</li>'
            '<li>leave time between flights on separate tickets</li></ul></div></div></section>'
            '<section class="tp-faq fl-hide"><div class="tp-wrap"><h2>Good to know</h2>%s'
            '<p class="tp-disc">The flight search and the route cards are partner links: PackSmart may earn a commission at '
            'no extra cost to you. Need a hotel too? <a href="/hotels?src=flights">Hotels by city</a>. '
            '<a href="/affiliate-disclosure">Affiliate disclosure</a></p>'
            '</div></section></main>\n'
            % ("".join(T.pic(k, "tp-pc", False) for k in HERO_FAN), chips, panels, faq)).replace("__PLANE__", PLANE)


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
    write_api_routes(r)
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
    head = head.replace("</head>", T.FONTS + T.CSS + CSS + jsonld() + "</head>", 1)
    tz = {z: o for o, _, zs in FROM for z in zs}
    tail = tail.replace("</body>", JS.replace("__TZ__", json.dumps(tz)).replace("__RG__", json.dumps(REGION)).replace("__CODES__", json.dumps(codes())).replace("__TRIP__", json.dumps(TRIP)) + T.placement_script().rstrip() + "\n</body>", 1)
    cities = "".join('<option value="%s"></option>' % esc(n) for n in sorted(codes()) if len(n) > 3)
    pax = "".join('<option%s>%d</option>' % (" selected" if i == 1 else "", i) for i in range(1, 10))
    page = head + build_body(r).replace("__CITIES__", cities).replace("__PAX__", pax) + tail
    if "aviasales" in page or "tp.media" in page:
        die("flights.html: an Aviasales link or widget is left")
    if page.count('id="nav"') != 1 or page.count('<footer class="footer">') != 1:
        die("flights.html: menu or footer not found exactly once")
    for need in ('id="flForm"', 'id="flCities"'):
        if page.count(need) != 1:
            die("flights.html: %s not found the expected number of times" % need)
    old = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
    if old != page:
        open(OUT, "w", encoding="utf-8").write(page)
        print("w190: wrote public/flights.html (%d bytes, %d routes)" % (len(page), len(r)))
    else:
        print("w190: public/flights.html already up to date")


if __name__ == "__main__":
    main()
