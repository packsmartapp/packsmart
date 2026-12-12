"""w189: build public/activities.html, "Tours and activities", our own page of day trips, tours and tickets by place
(12 Dec 2026, B226, owner: "tours and activities maybe we build a dedicated page like tour packages - and list all by
country?", then "can we not build it like Package tours?").

The same look as /tours (w187): its hero with the walking group and the changing places, its CSS (glass cards, glows,
drawings and flying planes), the dark menu, head and footer from public/about.html. Each card is one place with a drawn
scene (tools/hero_scene.py, the same drawings as the guides) and two or three city buttons; each button is a search for
that city on the tours and tickets partner (getyourguide.com/s/?q=..., partner_id D7IXONS, cmp=ps-activitiespage-<key>-<n>),
never the bare homepage. Every search was loaded through the partner's widget (activities.frame?q=...) on 12 Dec 2026 and
its first results were for that place; searches that were not are not used ("fukuoka" showed Phu Quoc, so the Kyushu card
uses "hakata"; "bali" and "ubud" showed Java volcano trips first, so the Bali card names Uluwatu, Mount Batur and Nusa
Penida). Before adding a city, load
widget.getyourguide.com/default/activities.frame?locale_code=en-US&widget=activities&partner_id=D7IXONS&q=<search>
and check that the tours are for that place.

Japan also gets the food and drink tours box (tools/arigato_row.py), four of the partner's tours with photos from its kit,
credited. No other partners: the second tours partner's searches must be checked by the owner first (D63 note in
api/_offers.js), and no new placements of the partner D46 says to avoid.

Our own words only (D47): no partner names, "partner links" said once in the hero and once in the disclosure line,
rel="nofollow noopener sponsored". No prices.

Run after w187 (it imports w187 for the look), then w97, w72, w175, w177. Idempotent.
"""
import html
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w187_tours_page as T  # noqa: E402  the look, the hero and the scenes
import arigato_row as A  # noqa: E402  the Japan food and drink tours box

ROOT, PUB = T.ROOT, T.PUB
OUT = os.path.join(PUB, "activities.html")
URL = "https://www.packsmartapp.com/activities"
TITLE = "Tours and Activities: Day Trips, Tours and Tickets by Place | PackSmart"
DESC = ("Day trips, guided tours and tickets for Japan, Europe, Asia, the Americas, Australia and New Zealand. "
        "Pick a place and compare tours from local operators.")
GYG = "https://www.getyourguide.com/s/?q=%s&amp;partner_id=D7IXONS&amp;cmp=ps-activitiespage-%s-%d"

# drawn scenes for places that have no card on /tours (kinds from tools/hero_scene.py, the guides' own heroes)
EXTRA_SCENES = {"hiroshima": "dome-dawn", "okinawa": "okinawa-shisa", "singapore": "sg-marina",
                "malaysia": "kl-skyline", "dubai": "dubai-creek", "maldives": "maldives-lagoon"}

# key (its scene), name on the card, [(button label, search)]; every search checked on 12 Dec 2026 (see the docstring)
GROUPS = [
    ("japan", "Japan", [
        ("kanto", "Tokyo and around", [("Tokyo", "tokyo"), ("Kamakura", "kamakura"), ("Nikko", "nikko")]),
        ("fuji", "Mt Fuji and Hakone", [("Mt Fuji", "mount fuji"), ("Hakone", "hakone")]),
        ("kansai", "Kyoto, Osaka and Nara", [("Kyoto", "kyoto"), ("Osaka", "osaka"), ("Nara", "nara")]),
        ("hiroshima", "Hiroshima and Miyajima", [("Hiroshima", "hiroshima"), ("Miyajima", "miyajima")]),
        ("central", "Central Japan", [("Kanazawa", "kanazawa"), ("Takayama", "takayama"), ("Nagoya", "nagoya")]),
        ("hokkaido", "Hokkaido", [("Sapporo", "sapporo"), ("Otaru", "otaru"), ("Hakodate", "hakodate")]),
        ("kyushu", "Kyushu", [("Fukuoka", "hakata"), ("Nagasaki", "nagasaki"), ("Beppu", "beppu")]),
        ("okinawa", "Okinawa", [("Okinawa", "okinawa")]),
    ]),
    ("europe", "Europe", [
        ("italy", "Italy", [("Rome", "rome"), ("Florence", "florence"), ("Venice", "venice")]),
        ("spain", "Spain", [("Barcelona", "barcelona"), ("Madrid", "madrid"), ("Seville", "seville")]),
        ("france", "France", [("Paris", "paris"), ("Nice", "nice")]),
        ("portugal", "Portugal", [("Lisbon", "lisbon"), ("Porto", "porto"), ("Algarve", "algarve")]),
        ("greece", "Greece", [("Athens", "athens"), ("Santorini", "santorini"), ("Crete", "crete")]),
        ("switzerland", "Switzerland", [("Zurich", "zurich"), ("Lucerne", "lucerne"), ("Interlaken", "interlaken")]),
        ("germany", "Germany", [("Berlin", "berlin"), ("Munich", "munich")]),
        ("england", "England", [("London", "london"), ("Bath", "bath"), ("Oxford", "oxford")]),
    ]),
    ("asia", "Asia", [
        ("thailand", "Thailand", [("Bangkok", "bangkok"), ("Chiang Mai", "chiang mai"), ("Phuket", "phuket")]),
        ("vietnam", "Vietnam", [("Hanoi", "hanoi"), ("Ha Long Bay", "ha long bay"), ("Ho Chi Minh City", "ho chi minh city")]),
        ("bali", "Bali", [("Uluwatu", "uluwatu"), ("Mount Batur", "mount batur"), ("Nusa Penida", "nusa penida")]),
        ("singapore", "Singapore", [("Singapore", "singapore")]),
        ("malaysia", "Malaysia", [("Kuala Lumpur", "kuala lumpur"), ("Malacca", "malacca")]),
        ("korea", "South Korea", [("Seoul", "seoul"), ("Busan", "busan"), ("Jeju", "jeju")]),
        ("china", "China", [("Beijing", "beijing"), ("Shanghai", "shanghai")]),
        ("nepal", "Nepal", [("Kathmandu", "kathmandu"), ("Pokhara", "pokhara")]),
        ("srilanka", "Sri Lanka", [("Colombo", "colombo"), ("Kandy", "kandy"), ("Ella", "ella")]),
        ("maldives", "Maldives", [("Maldives", "maldives")]),
    ]),
    ("mideast", "The Middle East and the Caucasus", [
        ("dubai", "United Arab Emirates", [("Dubai", "dubai"), ("Abu Dhabi", "abu dhabi")]),
        ("azerbaijan", "Azerbaijan", [("Baku", "baku")]),
    ]),
    ("americas", "The Americas", [
        ("usa", "USA", [("New York", "new york"), ("Las Vegas", "las vegas"), ("San Francisco", "san francisco")]),
        ("canada", "Canada", [("Toronto", "toronto"), ("Vancouver", "vancouver"), ("Banff", "banff")]),
        ("mexico", "Mexico", [("Mexico City", "mexico city"), ("Cancun", "cancun"), ("Tulum", "tulum")]),
        ("costarica", "Costa Rica", [("La Fortuna", "la fortuna"), ("Manuel Antonio", "manuel antonio")]),
    ]),
    ("oceania", "Australia and New Zealand", [
        ("australia", "Australia", [("Sydney", "sydney"), ("Melbourne", "melbourne"), ("Cairns", "cairns")]),
        ("nz", "New Zealand", [("Queenstown", "queenstown"), ("Auckland", "auckland"), ("Rotorua", "rotorua")]),
    ]),
]
HERO_FAN = ("italy", "kansai", "thailand")  # the hero's three postcards, the Kyoto shrine gates on the front card
# four food and drink tours, one per city, from the boxes the guides already carry (photos from the partner's kit, no faces)
FOOD = [A.TOKYO_ST_CARDS[0], A.KYOTO_CARDS[0], A.OSAKA_CARDS[0], A.CARDS[0]]

FAQ = [
    ("What can I book here?",
     "Day trips, guided tours, and tickets for sights and experiences, run by local operators. Each button opens a "
     "search for that place on a partner site, where you can compare tours and book with the operator."),
    ("Does PackSmart run these tours?",
     "No. PackSmart does not run tours or take bookings. The buttons on this page are partner links: PackSmart may earn "
     "a commission at no extra cost to you."),
    ("Should I book ahead?",
     "Popular day trips and timed tickets can fill up in busy seasons, so booking ahead helps there. Check the meeting "
     "point, what is included and the cancellation terms on each tour's own page before you book."),
    ("Would a package tour suit me better?",
     "If you would rather book the whole trip once, with a guide and much of the transport and stays arranged, compare "
     "guided multi-day tours on our tour packages page."),
]

CSS = """<style id="ta-css">
.ta-go{gap:8px}
.ta-city{display:inline-flex;align-items:center;padding:8px 14px;border-radius:999px;background:#E94560;color:#fff;font-weight:700;font-size:.9rem;line-height:1.2;text-decoration:none;border:1.5px solid #E94560}
.ta-city:hover{background:#c9334d;border-color:#c9334d}
.ta-city+.ta-city{background:rgba(255,255,255,.55);color:#c42e4a}
.ta-city+.ta-city:hover{background:#fff;color:#a8243d}
.tp-card p.ta-line{margin:0 0 2px}
.ta-food{margin:26px 0 0}
.ta-food .ar-box{margin:0}
.ta-food .ar-c{background:rgba(255,255,255,.7);border-color:rgba(255,255,255,.95);box-shadow:0 18px 36px -24px rgba(15,15,35,.35)}
.tp-faq a{color:#00866f;font-weight:700}
</style>"""


def die(msg):
    print("w189: " + msg)
    sys.exit(1)


def esc(s):
    return html.escape(s, quote=True)


def write_extra_scenes():
    n = 0
    for key, kind in EXTRA_SCENES.items():
        if key in T.SCENES:
            die("%s already has a /tours scene" % key)
        svg = T.scene_svg(kind)
        T.IMG_V[key] = __import__("hashlib").sha1(svg.encode("utf-8")).hexdigest()[:8]
        f = os.path.join(T.IMG_DIR, key + ".svg")
        if not os.path.exists(f) or open(f, encoding="utf-8").read() != svg:
            open(f, "w", encoding="utf-8").write(svg)
            n += 1
    if n:
        print("w189: wrote %d scene pictures in public/images/tours/" % n)


def card(key, name, cities):
    if key not in T.IMG_V:
        die("no drawn scene for card " + key)
    btns = "".join('<a class="ta-city" href="%s" target="_blank" rel="nofollow noopener sponsored">%s &rarr;</a>'
                   % (GYG % (q.replace(" ", "%20"), key, i + 1), esc(lab)) for i, (lab, q) in enumerate(cities))
    for lab, q in cities:
        if not re.fullmatch(r"[a-z ]{3,40}", q):
            die("search for %s is not plain lowercase words: %r" % (lab, q))
    line = "Day trips, tours and tickets." if len(cities) > 1 else "Day trips, tours and tickets in %s." % cities[0][0]
    return ('<div class="tp-card" data-ps-placement="activitiespage-%s">%s<h3>%s</h3><p class="ta-line">%s</p>'
            '<div class="tp-go ta-go">%s</div></div>' % (key, T.pic(key), esc(name), line, btns))


def build_body():
    jump = "".join('<li><a href="#%s">%s</a></li>' % (k, esc(n)) for k, n, _ in GROUPS)
    secs = ""
    for k, n, cards in GROUPS:
        food = ""
        if k == "japan":
            food = ('<div class="ta-food">%s</div>'
                    % A.box("arigato-activitiespage", "Food and drink tours in Japan", cards=FOOD))
        secs += ('<section class="tp-sec" id="%s"><div class="tp-wrap"><h2>%s</h2><div class="tp-grid">%s</div>%s</div></section>'
                 % (k, esc(n), "".join(card(*c) for c in cards), food))
    faq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in FAQ)
    faq = faq.replace("our tour packages page.", 'our <a href="/tours?src=activities">tour packages page</a>.', 1)
    return ('<main class="tp"><div class="tp-fly" aria-hidden="true"></div>'
            '<section class="tp-hero">' + T.walkers() + '<div class="tp-wrap"><div><p class="tp-kick">Tours and activities</p>'
            '<h1>Day trips, tours and tickets, wherever you are going</h1>'
            '<p class="tp-lead">Pick a place, then a city: each button opens tours, day trips and tickets for it, run by '
            'local operators.</p>'
            '<ul class="tp-jump">%s</ul><p class="tp-note">The city buttons are partner links: PackSmart may earn a '
            'commission at no extra cost to you.</p></div><div class="tp-fan" aria-hidden="true">%s</div></div></section>'
            '<section class="tp-fit"><div class="tp-wrap">'
            '<div class="tp-box"><h2>Before you book</h2><ul><li>check where the tour starts and what is included</li>'
            '<li>read the cancellation terms on the tour page</li><li>compare a few: the same trip is often run by several operators</li></ul></div>'
            '</div></section>%s'
            '<section class="tp-faq"><div class="tp-wrap"><h2>Good to know</h2>%s'
            '<p class="tp-disc">The city buttons and the food tour cards are partner links: PackSmart may earn a commission '
            'at no extra cost to you. Prices, times and what each tour includes are on the tour pages. '
            '<a href="/affiliate-disclosure">Affiliate disclosure</a></p></div></section>'
            '</main>\n' % (jump, "".join(T.pic(k, "tp-pc", False) for k in HERO_FAN), secs, faq))


def jsonld():
    import json
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.packsmartapp.com/"},
        {"@type": "ListItem", "position": 2, "name": "Tours and activities", "item": URL}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    return "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(o, ensure_ascii=False) for o in (crumbs, faq))


def main():
    T.write_scenes()
    write_extra_scenes()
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
    tail = tail.replace("</body>", T.placement_script().rstrip() + "\n</body>", 1)
    page = head + build_body() + tail
    if page.count('id="nav"') != 1 or page.count('<footer class="footer">') != 1:
        die("activities.html: menu or footer not found exactly once")
    if "getyourguide.com/?" in page or "getyourguide.com\"" in page:
        die("a bare partner homepage link")
    old = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
    if old != page:
        open(OUT, "w", encoding="utf-8").write(page)
        print("w189: wrote public/activities.html (%d bytes)" % len(page))
    else:
        print("w189: public/activities.html already up to date")
    sm = os.path.join(PUB, "sitemap.xml")
    s = open(sm, encoding="utf-8").read()
    if "<loc>%s</loc>" % URL not in s:
        entry = "  <url>\n    <loc>%s</loc>\n    <lastmod>2026-12-12</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n" % URL
        if s.count("</urlset>") != 1:
            die("sitemap.xml: </urlset> not found once")
        open(sm, "w", encoding="utf-8").write(s.replace("</urlset>", entry + "</urlset>", 1))
        print("w189: added /activities to sitemap.xml")


if __name__ == "__main__":
    main()
