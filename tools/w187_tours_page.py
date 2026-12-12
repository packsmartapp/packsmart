#!/usr/bin/env python3
"""w187: build public/tours.html, "Guided tour packages", our own page of guided multi-day tours (12 Dec 2026, B202).

Owner, 12 Dec 2026: the home page's "Tours and activities" card goes to the day-tours partner's home page; "maybe we can
have a page for [the multi-day tours partner] and sell packages?". This page gathers the guided multi-day tour
destinations already linked from our guides (w168 Japan, w170 beyond Japan; each partner page checked there on 9 and
11 Dec 2026), grouped by region, with a link to our own guide for each place. The home page's Book section (w180)
gets a fourth card, "Tour packages", to this page; the day-tours card stays.

D80: our own cards, not the partner's widget (its photos show faces; checked again 12 Dec 2026). D47: no partner name in
our words; each button says "(partner link)". No prices, tour counts or claims about what tours include (they go
stale and differ by tour): "check what each tour includes". "Visits places like ..." only where the partner's own
page says so (LIKE in w170). Every partner link carries the ambassador tag and utm_campaign ps-tourspage-<key>, so the
partner's report shows this page's bookings apart from the guides' cards. Each card has data-ps-placement
tourspage-<key> and the page carries w179's GA4 placement script.

Like /pocket-guides (w129) and the 404 page (w178), the head, top menu and footer come from public/about.html (w76 menu,
w128 social row, w137 icon already in it). Adds itself to sitemap.xml.
Run after w76 and w128 (and after any change to about.html's menu or footer), then w97, w72, w175:
    python3 tools/w187_tours_page.py
Idempotent: the output depends only on about.html, w179's script and the lists below.
"""
import ast
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
OUT = os.path.join(PUB, "tours.html")
URL = "https://www.packsmartapp.com/tours"
TITLE = "Guided Tour Packages: Japan, Europe, Asia and More | PackSmart"
DESC = ("Rather book one trip than plan every train and hotel? Compare guided multi-day tours for Japan, Europe, Asia, "
        "the Americas and Oceania, with our free guides for each place.")
TR = ("https://www.tourradar.com/%s?utm_source=partner-traveller-1471305&amp;utm_medium=ambassador"
      "&amp;utm_campaign=ps-tourspage-%s")
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&display=swap" '
         'rel="stylesheet">\n')

# key, name on the card, partner path, "visits places like" (the partner's own line, w170 LIKE) or "", our guide (href, label)
GROUPS = [
    ("japan", "Japan", [
        ("japan", "Japan", "srp/d-japan", "Tokyo and Kyoto", ("/japan", "Our Japan hub")),
        ("fuji", "Mt Fuji", "v/mountain-mount-fuji", "Tokyo and Hakone", ("/blog/mt-fuji-day-trip", "Mt Fuji day trips")),
        ("kanto", "Tokyo and Kanto", "v/region-kanto", "Tokyo and Hakone", ("/blog/kamakura-day-trip", "Kamakura day trip")),
        ("kansai", "Kyoto, Osaka and Kansai", "v/region-kansai", "Kyoto and Osaka", ("/blog/kyoto-travel-guide", "Kyoto travel guide")),
        ("central", "Central Japan", "v/region-central-japan", "Tokyo and Kyoto", ("/blog/tateyama-kurobe-alpine-route", "The Alpine Route")),
        ("hokkaido", "Hokkaido", "v/islands-hokkaido", "Sapporo and Asahikawa", ("/blog/hakodate-guide", "Hakodate guide")),
        ("kyushu", "Kyushu", "v/islands-kyushu", "Fukuoka and Kumamoto", ("/blog/hakata-station-guide", "Hakata Station guide")),
    ]),
    ("europe", "Europe", [
        ("europe", "Europe", "d/europe", "", ("/blog/europe-travel-packing-list", "Europe packing list")),
        ("italy", "Italy", "d/italy", "", ("/blog/italy-travel-packing-guide", "Italy guide")),
        ("spain", "Spain", "d/spain", "", ("/blog/spain-travel-packing-guide", "Spain guide")),
        ("france", "France", "d/france", "", ("/blog/france-travel-packing-guide", "France guide")),
        ("portugal", "Portugal", "d/portugal", "", ("/blog/portugal-travel-packing-guide", "Portugal guide")),
        ("greece", "Greece", "d/greece", "", ("/blog/greece-travel-packing-guide", "Greece guide")),
        ("switzerland", "Switzerland", "d/switzerland", "", ("/blog/switzerland-travel-packing-guide", "Switzerland guide")),
        ("germany", "Germany", "d/germany", "", ("/blog/germany-travel-packing-guide", "Germany guide")),
        ("england", "England", "d/england", "", ("/blog/uk-travel-packing-guide", "UK guide")),
    ]),
    ("asia", "Asia and the Caucasus", [
        ("thailand", "Thailand", "d/thailand", "", ("/blog/thailand-travel-packing-guide", "Thailand guide")),
        ("vietnam", "Vietnam", "d/vietnam", "", ("/blog/vietnam-travel-packing-guide", "Vietnam guide")),
        ("bali", "Bali", "v/islands-bali", "", ("/blog/bali-travel-packing-guide", "Bali guide")),
        ("korea", "South Korea", "d/south-korea", "", ("/blog/south-korea-travel-packing-guide", "South Korea guide")),
        ("china", "China", "d/china", "", ("/blog/china-travel-packing-guide", "China guide")),
        ("nepal", "Nepal", "d/nepal", "", ("/blog/nepal-travel-packing-guide", "Nepal guide")),
        ("srilanka", "Sri Lanka", "d/sri-lanka", "", ("/blog/sri-lanka-travel-packing-guide", "Sri Lanka guide")),
        ("azerbaijan", "Azerbaijan", "d/azerbaijan", "", ("/blog/baku-travel-packing-guide", "Baku guide")),
    ]),
    ("americas", "The Americas", [
        ("usa", "USA", "d/usa", "", ("/blog/usa-travel-packing-guide", "USA guide")),
        ("canada", "Canada", "d/canada", "", ("/blog/canada-travel-packing-guide", "Canada guide")),
        ("mexico", "Mexico", "d/mexico", "", ("/blog/mexico-travel-packing-guide", "Mexico guide")),
        ("costarica", "Costa Rica", "d/costa-rica", "", ("/blog/costa-rica-packing-list", "Costa Rica packing list")),
    ]),
    ("oceania", "Australia and New Zealand", [
        ("australia", "Australia", "d/australia", "", ("/blog/australia-travel-packing-guide", "Australia guide")),
        ("nz", "New Zealand", "d/new-zealand", "", ("/blog/new-zealand-travel-packing-guide", "New Zealand guide")),
    ]),
]
SOLO = ("solo", "Travelling alone?", "s/solo", ("/blog/female-solo-travel-guide", "Our solo travel guide"))

FAQ = [
    ("What is a guided multi-day tour?",
     "A trip with a set route that you book once: the tour runs on fixed dates, usually with a guide, and the operator "
     "arranges much of the transport and where you stay. What is included differs from tour to tour, so check each "
     "tour's own page before you book."),
    ("Is a package better than planning it myself?",
     "It depends on you. A package suits you if you would rather not book every train and hotel, like travelling with a "
     "group or are going somewhere for the first time. Planning it yourself gives you more freedom over the pace and the "
     "places. Our day-by-day itineraries and the free trip planner help with that."),
    ("Does PackSmart run these tours?",
     "No. PackSmart does not run tours or take bookings. The buttons on this page are partner links to a site where you "
     "can compare tours from many operators and book with them. PackSmart may earn a commission at no extra cost to you."),
    ("Do I still need a visa and travel insurance?",
     "A tour does not sort out your visa. Check the entry rules for your passport on the country's official pages. "
     "Whether travel insurance is included differs by tour, so check before you book."),
]

BUS = ('<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true" focusable="false"><rect x="10" y="12" '
       'width="44" height="36" rx="6" fill="#7ad3b8" stroke="#1f2937" stroke-width="3" stroke-linejoin="round"/>'
       '<path d="M10 30h44" fill="none" stroke="#1f2937" stroke-width="3"/><rect x="16" y="18" width="14" height="8" '
       'fill="#fff" stroke="#1f2937" stroke-width="2.4" stroke-linejoin="round"/><rect x="34" y="18" width="14" height="8" '
       'fill="#fff" stroke="#1f2937" stroke-width="2.4" stroke-linejoin="round"/><path d="M16 40h6M42 40h6" fill="none" '
       'stroke="#1f2937" stroke-width="3" stroke-linecap="round"/><circle cx="20" cy="50" r="5" fill="#f2c94c" '
       'stroke="#1f2937" stroke-width="3"/><circle cx="44" cy="50" r="5" fill="#f2c94c" stroke="#1f2937" stroke-width="3"/>'
       '</svg>')

CSS = """<style id="tp-css">
.tp{--ink:#0f0f23;--muted:#5b6170;--line:#e6e1d6;--paper:#f7f2ea;background:var(--paper);color:var(--ink);font-family:'DM Sans',sans-serif}
.tp-wrap{max-width:1180px;margin:0 auto;padding-left:max(4vw,16px);padding-right:max(4vw,16px)}
.tp-hero{background:radial-gradient(45% 60% at 92% 0%,rgba(0,201,167,.22),transparent 70%),radial-gradient(40% 55% at 0% 100%,rgba(233,69,96,.2),transparent 70%),radial-gradient(120% 90% at 70% 10%,#24275a 0%,#13142e 55%,#0b0b1d 100%);color:#fff;padding:120px 0 48px}
.tp-hero .tp-wrap{display:grid;grid-template-columns:minmax(0,1fr) 200px;gap:32px;align-items:center}
.tp-kick{color:#5ee6cc;font-weight:700;font-size:.92rem;margin:0 0 10px}
.tp-hero h1{font-size:clamp(2.1rem,4.6vw,3.3rem);line-height:1.05;letter-spacing:-.025em;margin:0 0 14px}
.tp-hero p.tp-lead{font-size:1.1rem;line-height:1.55;color:#d9dcef;max-width:640px;margin:0}
.tp-bus{width:180px;height:180px;padding:28px;box-sizing:border-box;border-radius:50%;background:#fff;box-shadow:0 20px 50px -20px rgba(0,0,0,.5);justify-self:end}
.tp-jump{display:flex;flex-wrap:wrap;gap:8px;margin:22px 0 0;padding:0;list-style:none}
.tp-jump a{display:inline-block;padding:8px 14px;border-radius:999px;border:1px solid rgba(255,255,255,.28);color:#fff;text-decoration:none;font-weight:700;font-size:.9rem}
.tp-jump a:hover{background:rgba(255,255,255,.12)}
.tp-fit{padding:44px 0 8px}
.tp-fit .tp-wrap{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.tp-box{background:#fff;border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px}
.tp-box h2{font-size:1.2rem;margin:0 0 10px;letter-spacing:-.01em}
.tp-box ul{margin:0;padding-left:20px;line-height:1.6;color:#333}
.tp-box a{color:#00866f;font-weight:700}
.tp-sec{padding:36px 0 8px;scroll-margin-top:80px}
.tp-sec h2{font-size:clamp(1.6rem,3vw,2.1rem);letter-spacing:-.02em;line-height:1.1;margin:0 0 16px}
.tp-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px}
.tp-card{background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px 18px 16px;display:flex;flex-direction:column;gap:6px;min-width:0}
.tp-card h3{font-size:1.15rem;margin:0;letter-spacing:-.01em}
.tp-card p{margin:0;color:var(--muted);font-size:.93rem;line-height:1.45}
.tp-card .tp-go{margin-top:auto;padding-top:10px;display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px}
.tp-btn{display:inline-block;background:#E94560;color:#fff;font-weight:700;padding:10px 16px;border-radius:999px;text-decoration:none;font-size:.92rem;line-height:1.2}
.tp-btn:hover{background:#c9334d}
.tp-card small{color:#777;font-size:.78rem}
.tp-card .tp-own{font-size:.88rem;color:#00866f;font-weight:700;text-decoration:none}
.tp-card .tp-own:hover{text-decoration:underline}
.tp-solo{margin:36px 0 0}
.tp-solo .tp-card{flex-direction:row;flex-wrap:wrap;align-items:center;gap:12px 20px;background:linear-gradient(135deg,#f0faf7,#fff8ec);border-color:#bfeee2}
.tp-solo .tp-card>div{flex:1 1 320px;min-width:0}
.tp-faq{padding:44px 0 56px}
.tp-faq h2{font-size:clamp(1.6rem,3vw,2.1rem);letter-spacing:-.02em;margin:0 0 14px}
.tp-faq details{background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 18px;margin:0 0 10px}
.tp-faq summary{font-weight:700;cursor:pointer;font-size:1.02rem}
.tp-faq details p{margin:10px 0 0;line-height:1.6;color:#333}
.tp-disc{font-size:.85rem;color:var(--muted);margin:18px 0 0}
.tp-disc a{color:inherit}
.nav,.nav.scrolled{background:rgba(15,15,35,.94);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border-bottom:1px solid rgba(255,255,255,.08)}
.nav .nav-brand,.nav .nav-links>a:not(.nav-cta-btn),.nav .nav-links .nav-dd-top{color:#fff}
.nav-links>a:not(.nav-cta-btn):hover,.nav-dd-top:hover{color:#5ee6cc}
.nav-links.open{background:rgba(15,15,35,.98);border-bottom-color:rgba(255,255,255,.08)}
.mobile-menu-btn span{background:#fff}
@media (max-width:760px){.tp-hero{padding:96px 0 36px}.tp-hero .tp-wrap{grid-template-columns:1fr}.tp-bus{display:none}.tp-fit .tp-wrap{grid-template-columns:1fr}}
</style>
"""


def die(msg):
    print("w187: " + msg)
    sys.exit(1)


def esc(s):
    return html.escape(s, quote=True)


def card(key, name, path, like, guide):
    sent = ("Guided tours that visit places like %s." % like) if like else ("Guided multi-day tours in %s." % name)
    if key == "europe":
        sent = "Guided multi-day tours across several European countries."
    return ('<div class="tp-card" data-ps-placement="tourspage-%s"><h3>%s</h3><p>%s</p><div class="tp-go">'
            '<a class="tp-btn" href="%s" target="_blank" rel="nofollow noopener sponsored">Compare tours &rarr;</a>'
            '<small>(partner link)</small></div><a class="tp-own" href="%s?src=tours">%s &rarr;</a></div>'
            % (key, esc(name), esc(sent), TR % (path, key), guide[0], esc(guide[1])))


def build_body():
    jump = "".join('<li><a href="#%s">%s</a></li>' % (k, esc(n)) for k, n, _ in GROUPS)
    secs = "".join('<section class="tp-sec" id="%s"><div class="tp-wrap"><h2>%s</h2><div class="tp-grid">%s</div></div></section>'
                   % (k, esc(n), "".join(card(*c) for c in cards)) for k, n, cards in GROUPS)
    sk, st, sp, sg = SOLO
    solo = ('<section class="tp-solo"><div class="tp-wrap"><div class="tp-card" data-ps-placement="tourspage-%s">'
            '<div><h3>%s</h3><p>Small-group tours for solo travellers, so you have company on the road.</p></div>'
            '<div class="tp-go"><a class="tp-btn" href="%s" target="_blank" rel="nofollow noopener sponsored">Compare solo tours &rarr;</a>'
            '<small>(partner link)</small><a class="tp-own" href="%s?src=tours">%s &rarr;</a></div></div></div></section>'
            % (sk, esc(st), TR % (sp, sk), sg[0], esc(sg[1])))
    faq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in FAQ)
    return ('<main class="tp">'
            '<section class="tp-hero"><div class="tp-wrap"><div><p class="tp-kick">Guided tour packages</p>'
            '<h1>Rather book one trip than plan every train and hotel?</h1>'
            '<p class="tp-lead">Compare guided multi-day tours: a set route you book once, with a guide and much of the '
            'transport and stays arranged. Pick a place below, and read our free guide for it before you go.</p>'
            '<ul class="tp-jump">%s</ul></div><div class="tp-bus" aria-hidden="true">%s</div></div></section>'
            '<section class="tp-fit"><div class="tp-wrap">'
            '<div class="tp-box"><h2>A package suits you if</h2><ul><li>you would rather not book every train and hotel</li>'
            '<li>you like travelling with a group and a guide</li><li>it is your first time in that country</li></ul></div>'
            '<div class="tp-box"><h2>Rather plan it yourself?</h2><ul><li><a href="/?src=tours#plan">Draft a trip plan</a> for your dates</li>'
            '<li><a href="/blog/japan-7-day-itinerary-budget?src=tours">Our 7-day Japan itinerary</a></li>'
            '<li><a href="/blog?src=tours">All our itineraries and guides</a></li></ul></div>'
            '</div></section>%s%s'
            '<section class="tp-faq"><div class="tp-wrap"><h2>Good to know</h2>%s'
            '<p class="tp-disc">The &ldquo;Compare tours&rdquo; buttons are partner links: PackSmart may earn a commission at '
            'no extra cost to you. Prices, dates and what each tour includes are on the tour pages. '
            '<a href="/affiliate-disclosure">Affiliate disclosure</a></p></div></section>'
            '</main>\n' % (jump, BUS, secs, solo, faq))


def jsonld():
    import json
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.packsmartapp.com/"},
        {"@type": "ListItem", "position": 2, "name": "Guided tour packages", "item": URL}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    return "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(o, ensure_ascii=False) for o in (crumbs, faq))


def placement_script():
    src = open(os.path.join(ROOT, "tools", "w179_placement_script.py"), encoding="utf-8").read()
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "SCRIPT":
            return ast.literal_eval(node.value)
    die("w179's SCRIPT not found")


def main():
    for k, _, cards in GROUPS:
        for c in cards:
            href = c[4][0]
            if href.startswith("/blog/") and not os.path.exists(os.path.join(PUB, href[1:] + ".html")):
                die("guide link to a missing page: " + href)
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
    head = head.replace("</head>", FONTS + CSS + jsonld() + "</head>", 1)
    tail = tail.replace("</body>", placement_script().rstrip() + "\n</body>", 1)
    page = head + build_body() + tail
    if page.count('id="nav"') != 1 or page.count('<footer class="footer">') != 1:
        die("tours.html: menu or footer not found exactly once")
    old = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
    if old != page:
        open(OUT, "w", encoding="utf-8").write(page)
        print("w187: wrote public/tours.html (%d bytes)" % len(page))
    else:
        print("w187: public/tours.html already up to date")
    sm = os.path.join(PUB, "sitemap.xml")
    s = open(sm, encoding="utf-8").read()
    if "<loc>%s</loc>" % URL not in s:
        entry = "  <url>\n    <loc>%s</loc>\n    <lastmod>2026-12-12</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n" % URL
        if s.count("</urlset>") != 1:
            die("sitemap.xml: </urlset> not found once")
        open(sm, "w", encoding="utf-8").write(s.replace("</urlset>", entry + "</urlset>", 1))
        print("w187: added /tours to sitemap.xml")


if __name__ == "__main__":
    main()
