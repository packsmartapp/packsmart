"""Stay and Eat tabs at the top of a place's two pages (B373, 18 Dec 2026, owner: "Build the tabs"):
/where-to-stay-in-<place> (w222) and /where-to-eat-in-<place> (w224) stay two pages, one for each search, joined by a
small bar above the title: "白馬 Hakuba | Where to stay 11 | Where to eat 5" ("Stay" and "Eat" on phones). The page you
are on is the red tab; the other is a link with ?src=tabs. A page with no live area yet shows as "soon", not a link.
Counts come from tools/<place>_stays.json (hotels in live areas) and tools/<place>_eats.json (places in live areas),
so both generators show the same numbers. Imported by w222 and w224; nothing to run on its own.

B378 (18 Dec 2026, owner: "How does an user return to the hub page from here ... You have to think more around the
navigation of the site"): a breadcrumb above the tabs (Japan hub > the place > this page; the hub link lands on its
"Where to stay" card, the place links its guide where there is one, PLACE_GUIDE) with BreadcrumbList JSON-LD, and
foot(): a "Keep planning your Japan trip" strip at the end of the page (the hub, the other tab, the place's guide or
Pocket Guides, the trip cost calculator), every link with ?src=se_crumb or se_foot."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KANJI = {"tokyo": "東京", "hakuba": "白馬"}
NAME = {"tokyo": "Tokyo", "hakuba": "Hakuba"}
# the place's own page on our site, if any (the breadcrumb's middle step and a card in the foot strip)
PLACE_GUIDE = {"hakuba": ("/blog/hakuba", "Hakuba ski trip guide", "Getting there, lifts and passes")}
PAGE = {"stay": "Where to stay", "eat": "Where to eat"}

CSS = ('<style id="ps-se-tabs-css">.ps-se-tabs{display:inline-flex;align-items:center;gap:4px;margin:0 0 14px;padding:4px;'
       'background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.25);border-radius:99px;max-width:100%}'
       '.ps-se-tabs>span{font-size:.8rem;font-weight:700;letter-spacing:.04em;padding:0 8px 0 10px;color:#d4d6ea;white-space:nowrap}'
       '.ps-se-tabs a,.ps-se-tabs em{display:inline-flex;align-items:center;gap:6px;padding:8px 14px;border-radius:99px;font-weight:700;'
       'font-size:.92rem;font-style:normal;text-decoration:none;color:#fff;white-space:nowrap}'
       '.ps-se-tabs b{font-size:.76rem;background:rgba(255,255,255,.18);border-radius:99px;padding:1px 7px}'
       '.ps-se-tabs [aria-current]{background:#E94560}.ps-se-tabs [aria-current] b{background:rgba(255,255,255,.25)}'
       '.ps-se-tabs a:not([aria-current]):hover{background:rgba(255,255,255,.14)}'
       '.ps-se-tabs em{color:#8f93b3;font-weight:600}.ps-se-tabs em small{font-size:.74rem}'
       '.ps-se-tabs .sh{display:none}'
       '.ps-se-crumb{margin:0 0 12px;font-size:.84rem;color:#b9bcd6;display:flex;flex-wrap:wrap;align-items:center;gap:4px 8px}'
       '.ps-se-crumb a{color:#fff;font-weight:700;text-decoration:underline;text-decoration-color:rgba(255,255,255,.35);text-underline-offset:3px}'
       '.ps-se-crumb a:hover{text-decoration-color:#00C9A7}.ps-se-crumb span{color:#7d81a6}'
       '.ps-se-foot{max-width:1080px;margin:0 auto;padding:0 max(5vw,16px) 3rem}'
       '.ps-se-foot h2{font-size:1.25rem;margin:0 0 12px;color:#0f0f23}'
       '.ps-se-fg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}'
       '.ps-se-fg a{display:block;min-width:0;background:#fff;border:1px solid #e6e1d6;border-radius:14px;padding:12px 14px;text-decoration:none;color:#0f0f23;transition:border-color .15s,transform .15s}'
       '.ps-se-fg a:hover{border-color:#00C9A7;transform:translateY(-1px)}'
       '.ps-se-fg b{display:block;font-size:.98rem;line-height:1.25}.ps-se-fg b i{font-style:normal;color:#0a8f78}'
       '.ps-se-fg small{display:block;margin-top:3px;font-size:.8rem;line-height:1.35;color:#5a6378}'
       '.ps-se-fg .hub{background:#0f0f23;border-color:#0f0f23;color:#fff}.ps-se-fg .hub small{color:#c9cbe0}.ps-se-fg .hub b i{color:#5ee6cc}'
       '@media(max-width:900px){.ps-se-fg{grid-template-columns:repeat(2,minmax(0,1fr))}}'
       '@media(max-width:420px){.ps-se-fg{grid-template-columns:1fr}}'
       '@media(max-width:600px){.ps-se-tabs .lg{display:none}.ps-se-tabs .sh{display:inline}.ps-se-tabs a,.ps-se-tabs em{padding:8px 15px}}</style>\n')


def _count(place, kind):
    p = os.path.join(ROOT, "tools", "%s_%s.json" % (place, kind))
    if not os.path.isfile(p):
        return 0
    areas = json.load(open(p, encoding="utf-8"))["areas"]
    key = "hotels" if kind == "stays" else "places"
    return sum(len(a.get(key) or []) for a in areas if a.get("live"))


def html(place, cur):
    """The tab bar for `place` ("tokyo", "hakuba") on the page `cur` ("stay" or "eat")."""
    if place not in NAME or cur not in ("stay", "eat"):
        raise SystemExit("ABORT stay_eat_tabs: unknown place or page %s %s" % (place, cur))
    out = [crumb(place, cur)]
    out += ['<nav class="ps-se-tabs" aria-label="%s: hotels and restaurants"><span><span lang="ja">%s</span> %s</span>'
           % (NAME[place], KANJI[place], NAME[place])]
    for k, kind, slug, lg, sh in (("stay", "stays", "where-to-stay-in-", "Where to stay", "Stay"),
                                  ("eat", "eats", "where-to-eat-in-", "Where to eat", "Eat")):
        n = _count(place, kind)
        label = '<span class="lg">%s</span><span class="sh">%s</span>' % (lg, sh)
        if k == cur:
            out.append('<a href="/%s%s" aria-current="page">%s <b>%d</b></a>' % (slug, place, label, n))
        elif n:
            out.append('<a href="/%s%s?src=tabs">%s <b>%d</b></a>' % (slug, place, label, n))
        else:
            out.append('<em>%s <small>soon</small></em>' % label)
    return "".join(out) + "</nav><br>"


def _place_crumb(place):
    g = PLACE_GUIDE.get(place)
    return ('<a href="%s?src=se_crumb">%s</a>' % (g[0], NAME[place])) if g else NAME[place]


def crumb(place, cur):
    """The breadcrumb above the tabs, with its BreadcrumbList JSON-LD."""
    slug = ("where-to-stay-in-" if cur == "stay" else "where-to-eat-in-") + place
    items = [("Japan", "https://www.packsmartapp.com/japan")]
    g = PLACE_GUIDE.get(place)
    if g:
        items.append((NAME[place], "https://www.packsmartapp.com" + g[0]))
    items.append(("%s in %s" % (PAGE[cur], NAME[place]), "https://www.packsmartapp.com/" + slug))
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}
    return ('<nav class="ps-se-crumb" aria-label="Breadcrumb"><a href="/japan?src=se_crumb#stay-eat">&#127471;&#127477; Japan hub</a>'
            '<span aria-hidden="true">&rsaquo;</span>%s<span aria-hidden="true">&rsaquo;</span>%s</nav>'
            '<script type="application/ld+json">%s</script>' % (_place_crumb(place), PAGE[cur], json.dumps(ld, ensure_ascii=False)))


def foot(place, cur):
    """The "Keep planning your Japan trip" strip at the end of the page, before the footer."""
    other = "eat" if cur == "stay" else "stay"
    n = _count(place, "eats" if other == "eat" else "stays")
    cards = ['<a class="hub" href="/japan?src=se_foot#stay-eat"><b>&larr; Back to the Japan hub</b>'
             '<small>Visa, costs, Pocket Guides, places and seasons</small></a>']
    if n:
        slug = ("where-to-eat-in-" if other == "eat" else "where-to-stay-in-") + place
        what = "%d places we checked, by food" % n if other == "eat" else "%d hotels we checked, by area" % n
        cards.append('<a href="/%s?src=se_foot"><b>%s in %s <i>&rarr;</i></b><small>%s</small></a>' % (slug, PAGE[other], NAME[place], what))
    g = PLACE_GUIDE.get(place)
    if g:
        cards.append('<a href="%s?src=se_foot"><b>%s <i>&rarr;</i></b><small>%s</small></a>' % (g[0], g[1], g[2]))
    else:
        cards.append('<a href="/pocket-guides?src=se_foot"><b>Pocket Guides <i>&rarr;</i></b><small>Stations and airports on your phone. No app, works offline</small></a>')
    cards.append('<a href="/japan-budget?src=se_foot"><b>What will the trip cost? <i>&rarr;</i></b><small>The Japan trip cost calculator</small></a>')
    return ('<section class="ps-se-foot" aria-labelledby="psSeFoot"><h2 id="psSeFoot">Keep planning your Japan trip</h2>'
            '<div class="ps-se-fg">' + "".join(cards) + '</div></section>')
