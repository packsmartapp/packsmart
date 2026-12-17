"""w191: build public/hotels.html, "Hotels by city", our own page of hotel searches by place (12 Dec 2026, B229, owner:
"yes, build the hotels page now").

The same look as /tours (w187) and /activities (w189): its hero with the walking group, glass cards with the guides'
drawn scenes, the dark menu, head and footer from public/about.html. Each card is one place with one or two city
buttons; each button is the owner's own Trip.com tracked link for that city's hotels, from tools/hotel_links.json
(the owner made or chose each one and named its city, 12 Dec 2026; some are the older links the country guides
already carry, and the six Japan cities share the budget calculator's links, owner's choice). This sandbox cannot
open trip.com/t/ links (Trip.com shows a "verify" page), so the city of each link is the owner's word.

A search box at the top, "Search hotels anywhere": the hotel search widgets /flights has always had (Trip.com's
S14633845 on wide screens, S14608967 on phones). A plain button to Trip.com's hotel search (trip_sub1=hotelspage-search)
sits under them, hidden; a script shows it only when the browser hides the widgets (content blockers; seen on the
owner's iPad on /flights). Owner, 12 Dec 2026: the button is not wanted when the search box shows.

A city is added by adding its link to tools/hotel_links.json and its button to GROUPS. Our own words only (D47): no
partner names, "partner links" said in the hero and the disclosure line, rel="nofollow noopener sponsored". No prices.

Run after w189 (it imports w189 for the extra scenes and w187 for the look), then w180 (the home page's Hotels card
links here), w97, w72, w175. Idempotent.
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w187_tours_page as T  # noqa: E402  the look, the hero and the scenes
import w189_activities_page as W  # noqa: E402  the extra scenes (Hiroshima, Singapore, Malaysia, Dubai, Maldives)

ROOT, PUB = T.ROOT, T.PUB
OUT = os.path.join(PUB, "hotels.html")
URL = "https://www.packsmartapp.com/hotels"
LINKS = os.path.join(ROOT, "tools", "hotel_links.json")
TITLE = "Hotels by City: Compare Hotel Prices in Japan, Asia, Europe and More | PackSmart"
DESC = ("Compare hotels, hostels and apartments in Tokyo, Kyoto, Bangkok, Singapore, London, Paris, New York and more. "
        "Pick a city and see hotel prices for your dates.")
SEARCH = "https://www.trip.com/hotels/?Allianceid=8011242&amp;SID=303108282&amp;trip_sub1=hotelspage-search"

# key (its scene), name on the card, [(button label, key in hotel_links.json)]
GROUPS = [
    ("japan", "Japan", [
        ("kanto", "Tokyo", [("Tokyo", "tokyo")]),
        ("kansai", "Kyoto and Osaka", [("Kyoto", "kyoto"), ("Osaka", "osaka")]),
        ("hiroshima", "Hiroshima", [("Hiroshima", "hiroshima")]),
        ("hokkaido", "Hokkaido", [("Sapporo", "sapporo")]),
        ("kyushu", "Kyushu", [("Fukuoka", "fukuoka")]),
        ("central", "Central Japan", [("Nagoya", "nagoya"), ("Kanazawa", "kanazawa"), ("Takayama", "takayama")]),
        ("okinawa", "Okinawa", [("Okinawa", "okinawa")]),
    ]),
    ("asia", "Asia", [
        ("thailand", "Thailand", [("Bangkok", "bangkok")]),
        ("vietnam", "Vietnam", [("Hanoi", "hanoi"), ("Ho Chi Minh City", "hochiminh")]),
        ("singapore", "Singapore", [("Singapore", "singapore")]),
        ("malaysia", "Malaysia", [("Kuala Lumpur", "kualalumpur")]),
        ("bali", "Bali", [("Bali", "bali")]),
        ("korea", "South Korea", [("Seoul", "seoul")]),
        ("china", "China", [("Shanghai", "shanghai")]),
        ("nepal", "Nepal", [("Kathmandu", "kathmandu")]),
        ("srilanka", "Sri Lanka", [("Colombo", "colombo")]),
        ("maldives", "Maldives", [("Male", "maldives")]),
    ]),
    ("mideast", "The Middle East and the Caucasus", [
        ("dubai", "United Arab Emirates", [("Dubai", "dubai")]),
        ("azerbaijan", "Azerbaijan", [("Baku", "baku")]),
    ]),
    ("europe", "Europe", [
        ("england", "England", [("London", "london")]),
        ("france", "France", [("Paris", "paris")]),
        ("italy", "Italy", [("Rome", "rome")]),
        ("spain", "Spain", [("Barcelona", "barcelona")]),
        ("greece", "Greece", [("Athens", "athens")]),
        ("portugal", "Portugal", [("Lisbon", "lisbon")]),
        ("switzerland", "Switzerland", [("Zurich", "zurich")]),
        ("germany", "Germany", [("Berlin", "berlin")]),
    ]),
    ("americas", "The Americas", [
        ("usa", "USA", [("New York", "newyork")]),
        ("canada", "Canada", [("Toronto", "toronto")]),
        ("mexico", "Mexico", [("Mexico City", "mexicocity")]),
        ("costarica", "Costa Rica", [("Costa Rica", "costarica")]),
    ]),
    ("oceania", "Australia and New Zealand", [
        ("australia", "Australia", [("Sydney", "sydney")]),
        ("nz", "New Zealand", [("Wellington", "wellington")]),
    ]),
]
HERO_FAN = ("france", "kansai", "bali")

FAQ = [
    ("How do I see prices for my dates?",
     "Tap a city: the hotel list opens on a partner site, where you set your dates and the number of guests to see "
     "prices and availability. Or use the search box at the top of this page to search anywhere."),
    ("Does PackSmart take hotel bookings?",
     "No. PackSmart does not sell rooms or take bookings. The city buttons and the search box are partner links: "
     "PackSmart may earn a commission at no extra cost to you. You book with the provider."),
    ("What should I check before I book?",
     "Check the cancellation terms, whether taxes and fees are in the price shown, the check-in time and how far the "
     "hotel is from a station or the places you want to see. Each hotel's own page has these details."),
    ("My city is not on this page.",
     "Use the search box at the top of this page: it searches hotels anywhere. We add more cities over time."),
]

CSS = """<style id="ho-css">
.ho-go{gap:8px}
.ho-area{display:block;margin-top:6px;color:#0a8f78;font-weight:700;text-decoration:underline}
.ho-city{display:inline-flex;align-items:center;padding:8px 14px;border-radius:999px;background:#E94560;color:#fff;font-weight:700;font-size:.9rem;line-height:1.2;text-decoration:none;border:1.5px solid #E94560}
.ho-city:hover{background:#c9334d;border-color:#c9334d}
.ho-city+.ho-city{background:rgba(255,255,255,.55);color:#c42e4a}
.ho-city+.ho-city:hover{background:#fff;color:#a8243d}
.tp-card p.ho-line{margin:0 0 2px}
.ho-search{padding-top:44px}
.ho-sub{margin:-6px 0 16px;color:var(--muted);font-size:1rem;line-height:1.5}
.ho-box{background:#fff;border:1px solid rgba(255,255,255,.95);border-radius:20px;padding:18px 18px 14px;box-shadow:0 30px 60px -30px rgba(15,15,35,.55),0 10px 24px -16px rgba(15,15,35,.25);display:flex;flex-direction:column;align-items:center;gap:12px}
.ho-box .trip-d{width:100%;overflow:hidden;border-radius:10px}
.ho-box .trip-d iframe{width:100%;height:200px;border:0;display:block}
.ho-box .trip-m{display:none;width:320px;max-width:100%;overflow:hidden;border-radius:10px}
.ho-box .trip-m iframe{width:320px;height:320px;border:0;display:block}
.ho-btn{display:inline-block;background:#E94560;color:#fff;font-weight:700;padding:11px 18px;border-radius:999px;text-decoration:none;font-size:.95rem}
.ho-btn:hover{background:#c9334d}
.ho-btn[hidden]{display:none}
.ho-btn small{font-weight:500;opacity:.9}
.tp-faq a{color:#00866f;font-weight:700}
@media (max-width:760px){.ho-box .trip-d{display:none}.ho-box .trip-m{display:block}.ho-box{padding:14px 12px 12px}}
</style>"""


def die(msg):
    print("w191: " + msg)
    sys.exit(1)


def esc(s):
    return html.escape(s, quote=True)


def load_links():
    d = json.load(open(LINKS, encoding="utf-8"))
    for k, v in d.items():
        if not re.fullmatch(r"https://www\.trip\.com/t/[A-Za-z0-9]{8,16}", v.get("url", "")):
            die("hotel_links.json: %s is not a trip.com/t/ link: %r" % (k, v.get("url")))
    return d


def card(key, name, cities, links):
    if key not in T.IMG_V:
        die("no drawn scene for card " + key)
    btns = ""
    for lab, k in cities:
        if k not in links:
            die("no link for %s in hotel_links.json" % k)
        btns += ('<a class="ho-city" href="%s" target="_blank" rel="nofollow noopener sponsored">%s &rarr;</a>'
                 % (links[k]["url"], esc(lab)))
    line = ("Hotels, hostels and apartments in %s." % cities[0][0] if len(cities) == 1
            else "Hotels, hostels and apartments.")
    # 17 Dec 2026 (B349): our own Tokyo hotels-by-area page, under the Tokyo card's city button
    if key == "kanto":
        line += (' <a class="ho-area" href="/where-to-stay-in-tokyo?src=hotels" '
                 'onclick="if(window.gtag)gtag(\'event\',\'stays_link\',{from:\'hotels\'})">Where to stay in Tokyo, area by area &rarr;</a>')
    # 17 Dec 2026 (B360): our Hakuba hotels page, on the Central Japan card
    if key == "central":
        line += (' <a class="ho-area" href="/where-to-stay-in-hakuba?src=hotels" '
                 'onclick="if(window.gtag)gtag(\'event\',\'stays_link\',{from:\'hotels_hakuba\'})">Skiing? Where to stay in Hakuba, area by area &rarr;</a>')
    return ('<div class="tp-card" data-ps-placement="hotelspage-%s">%s<h3>%s</h3><p class="ho-line">%s</p>'
            '<div class="tp-go ho-go">%s</div></div>' % (key, T.pic(key), esc(name), line, btns))


def build_body(links):
    jump = '<li><a href="#search">Search hotels anywhere</a></li>' + "".join(
        '<li><a href="#%s">%s</a></li>' % (k, esc(n)) for k, n, _ in GROUPS)
    secs = "".join('<section class="tp-sec" id="%s"><div class="tp-wrap"><h2>%s</h2><div class="tp-grid">%s</div></div></section>'
                   % (k, esc(n), "".join(card(*c, links) for c in cards)) for k, n, cards in GROUPS)
    search = ('<section class="tp-sec ho-search" id="search"><div class="tp-wrap"><h2>Search hotels anywhere</h2>'
              '<p class="ho-sub">Type a city, area or hotel, set your dates and compare prices.</p>'
              '<div class="ho-box" data-ps-placement="hotelspage-search">'
              '<div class="trip-d"><iframe src="https://www.trip.com/partners/ad/S14633845?Allianceid=8011242&amp;SID=303108282&amp;trip_sub1=hotelspage-search" '
              'title="Hotel search (partner)" loading="lazy" scrolling="no"></iframe></div>'
              '<div class="trip-m"><iframe src="https://www.trip.com/partners/ad/S14608967?Allianceid=8011242&amp;SID=303108282&amp;trip_sub1=hotelspage-search" '
              'title="Hotel search (partner)" loading="lazy" scrolling="no"></iframe></div>'
              '<a class="ho-btn" id="hoBtn" hidden href="%s" target="_blank" rel="nofollow noopener sponsored">Search hotels &rarr; '
              '<small>(partner link)</small></a></div></div></section>'
              # the button shows only when the browser hides the search box (content blockers, seen on an iPad)
              '<script>setTimeout(function(){var f=document.querySelectorAll(".ho-box iframe"),v=0;'
              'for(var i=0;i<f.length;i++){if(f[i].offsetHeight>0)v=1}'
              'if(!v){var b=document.getElementById("hoBtn");if(b)b.hidden=false}},3000)</script>' % SEARCH)
    faq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in FAQ)
    return ('<main class="tp"><div class="tp-fly" aria-hidden="true"><i></i></div>'
            '<section class="tp-hero">' + T.walkers() + '<div class="tp-wrap"><div><p class="tp-kick">Hotels</p>'
            '<h1>Hotels by city, wherever you are going</h1>'
            '<p class="tp-lead">Pick a city to see its hotels, hostels and apartments, then set your dates for prices. '
            'Going somewhere else? Search hotels anywhere below.</p>'
            '<ul class="tp-jump">%s</ul><p class="tp-note">The city buttons and the search box are partner links: '
            'PackSmart may earn a commission at no extra cost to you.</p></div><div class="tp-fan" aria-hidden="true">%s</div></div></section>'
            '%s%s'
            '<section class="tp-fit"><div class="tp-wrap">'
            '<div class="tp-box"><h2>Before you book</h2><ul><li>check the cancellation terms</li>'
            '<li>check whether taxes and fees are in the price shown</li><li>check how far it is from a station</li></ul></div>'
            '</div></section>'
            '<section class="tp-faq"><div class="tp-wrap"><h2>Good to know</h2>%s'
            '<p class="tp-disc">The city buttons and the search box are partner links: PackSmart may earn a commission at '
            'no extra cost to you. Prices and availability are on the hotel pages. Need a flight too? '
            '<a href="/flights?src=hotels">Search flights</a>. '
            '<a href="/affiliate-disclosure">Affiliate disclosure</a></p></div></section>'
            '</main>\n' % (jump, "".join(T.pic(k, "tp-pc", False) for k in HERO_FAN), search, secs, faq))


def jsonld():
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.packsmartapp.com/"},
        {"@type": "ListItem", "position": 2, "name": "Hotels", "item": URL}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    return "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(o, ensure_ascii=False) for o in (crumbs, faq))


def main():
    links = load_links()
    used = {k for _, _, cards in GROUPS for _, _, cs in cards for _, k in cs}
    left = sorted(set(links) - used)
    if left:
        die("links in hotel_links.json with no button: " + ", ".join(left))
    T.write_scenes()
    W.write_extra_scenes()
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
    page = head + build_body(links) + tail
    if page.count('id="nav"') != 1 or page.count('<footer class="footer">') != 1:
        die("hotels.html: menu or footer not found exactly once")
    if page.count('class="ho-city"') != len(used):
        die("city button count does not match")
    old = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
    if old != page:
        open(OUT, "w", encoding="utf-8").write(page)
        print("w191: wrote public/hotels.html (%d bytes, %d cities)" % (len(page), len(used)))
    else:
        print("w191: public/hotels.html already up to date")
    sm = os.path.join(PUB, "sitemap.xml")
    s = open(sm, encoding="utf-8").read()
    if "<loc>%s</loc>" % URL not in s:
        entry = "  <url>\n    <loc>%s</loc>\n    <lastmod>2026-12-12</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n" % URL
        if s.count("</urlset>") != 1:
            die("sitemap.xml: </urlset> not found once")
        open(sm, "w", encoding="utf-8").write(s.replace("</urlset>", entry + "</urlset>", 1))
        print("w191: added /hotels to sitemap.xml")


if __name__ == "__main__":
    main()
