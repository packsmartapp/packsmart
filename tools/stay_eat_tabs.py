"""Stay and Eat tabs at the top of a place's two pages (B373, 18 Dec 2026, owner: "Build the tabs"):
/where-to-stay-in-<place> (w222) and /where-to-eat-in-<place> (w224) stay two pages, one for each search, joined by a
small bar above the title: "白馬 Hakuba | Where to stay 11 | Where to eat 5" ("Stay" and "Eat" on phones). The page you
are on is the red tab; the other is a link with ?src=tabs. A page with no live area yet shows as "soon", not a link.
Counts come from tools/<place>_stays.json (hotels in live areas) and tools/<place>_eats.json (places in live areas),
so both generators show the same numbers. Imported by w222 and w224; nothing to run on its own."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KANJI = {"tokyo": "東京", "hakuba": "白馬"}
NAME = {"tokyo": "Tokyo", "hakuba": "Hakuba"}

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
    out = ['<nav class="ps-se-tabs" aria-label="%s: hotels and restaurants"><span><span lang="ja">%s</span> %s</span>'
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
