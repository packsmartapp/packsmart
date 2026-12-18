#!/usr/bin/env python3
"""
w226: a way back to the Japan hub from every Japan page (B379, 18 Dec 2026).

Owner, 18 Dec 2026: "how does an user come back to hub page easily from any Japan page for that matter." An audit of
all 89 Japan pages at 390px found: the top menu has no Japan item (only Guides > Japan guides; the owner took Japan out
of the top menu on 12 Dec, B255), the articles have a hub link only at the very top and near the end, the 17 Japan
Pocket Guides have no hub link at all, and the trip cost calculator hides its "< Japan" link on phones.

This script:
1. Puts a small "🇯🇵 Japan" pill right after the PackSmart logo in the fixed top bar of every Japan page (articles with
   data-country="japan", the hub itself as the current page, the four hotel and restaurant pages). It is part of the
   logo area, not a menu item, so the menu stays as the owner set it, and it shows on phones without opening the menu.
   Link /japan?src=nav_jp, GA4 `nav_japan` with the page.
2. Adds a "Japan hub" card after the planner card in the Find tab of each Japan Pocket Guide (tools/pocket_guides.json,
   country Japan), shown only online like the hotel card (w223), ?src=pk_<key>, pgTrack `pg_hub`.
3. Shows the trip cost calculator's "< Japan" link on phones too (w86 hides it below 700px).

Run after the page generators, w76, w93, w86, w222, w224 and w223; then w97, w72, w200. Idempotent (markers), asserting.
"""
import glob, json, os, re, sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")


def die(m):
    sys.exit("ABORT w226: " + m)


BRAND = '<a href="/" class="nav-brand">Pack<em>Smart</em></a>'
PILL_CSS = ('<style id="ps-jpsec-css">.ps-jpsec{display:inline-flex;align-items:center;gap:5px;margin:0 auto 0 12px;padding:5px 11px;'
            'border-radius:99px;font:700 .82rem/1 "DM Sans",sans-serif;letter-spacing:.01em;text-decoration:none!important;'
            'color:#E94560!important;background:rgba(233,69,96,.1);border:1px solid rgba(233,69,96,.4);white-space:nowrap;flex:none}'
            'a.ps-jpsec:hover{background:#E94560;color:#fff!important}.ps-jpsec[aria-current]{cursor:default}'
            '@media(max-width:360px){.ps-jpsec{margin-left:8px;padding:4px 9px;font-size:.78rem}}</style>')
RE_PILL = re.compile(r'<!-- ps-jpsec -->.*?<!-- /ps-jpsec -->', re.S)


def pill(page, current):
    if current:
        inner = '<span class="ps-jpsec" aria-current="page">&#127471;&#127477; Japan</span>'
    else:
        inner = ('<a class="ps-jpsec" href="/japan?src=nav_jp" aria-label="Japan hub" onclick="try{if(window.gtag)gtag(\'event\',\'nav_japan\','
                 '{from:\'%s\'})}catch(e){}">&#127471;&#127477; Japan</a>' % page)
    return '<!-- ps-jpsec -->' + inner + '<!-- /ps-jpsec -->'


def japan_pages():
    out = []
    for f in sorted(glob.glob(os.path.join(PUB, "blog", "*.html"))):
        if 'data-country="japan"' in open(f, encoding="utf-8").read():
            out.append(f)
    out += [os.path.join(PUB, n) for n in ("japan.html", "where-to-stay-in-tokyo.html", "where-to-eat-in-tokyo.html",
                                          "where-to-stay-in-hakuba.html", "where-to-eat-in-hakuba.html")]
    return out


n_pill = 0
for f in japan_pages():
    s = open(f, encoding="utf-8").read()
    page = os.path.splitext(os.path.basename(f))[0]
    new = RE_PILL.sub("", s)
    if new.count(BRAND) != 1:
        die("%s: the logo link was not found once" % f)
    new = new.replace(BRAND, BRAND + pill(page, page == "japan"), 1)
    new = re.sub(r'<style id="ps-jpsec-css">.*?</style>', "", new, flags=re.S)
    if "</head>" not in new:
        die("%s: no </head>" % f)
    new = new.replace("</head>", PILL_CSS + "</head>", 1)
    if new != s:
        open(f, "w", encoding="utf-8").write(new)
    n_pill += 1

# ---- 2. the Pocket Guides ----
TORII = ('<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><path d="M8 14c10 3 38 3 48 0v7H8z" fill="#E94560" '
         'stroke="#1f2937" stroke-width="3" stroke-linejoin="round"/><path d="M12 28h40" stroke="#1f2937" stroke-width="3" stroke-linecap="round"/>'
         '<path d="M18 21v35M46 21v35" stroke="#E94560" stroke-width="6" stroke-linecap="round"/><path d="M18 21v35M46 21v35" fill="none" '
         'stroke="#1f2937" stroke-width="1.5" opacity=".35"/></svg>')
PG_CSS = ('<style id="ps-pg-hub-css">#psHub{display:flex;align-items:center;gap:12px;margin:12px 0 4px;padding:12px 14px;border:2px solid #1f2937;'
          'border-radius:20px;background:#fff;color:#1f2937;text-decoration:none}#psHub[hidden]{display:none}'
          '#psHub .pi{flex:none;width:44px;height:44px;border-radius:12px;background:#E6FAF5;padding:6px}#psHub .pi svg{width:100%;height:100%;display:block}'
          '#psHub b{display:block;font-family:"Fredoka","Nunito",sans-serif;font-weight:600;font-size:1.02rem;line-height:1.15}'
          '#psHub small{display:block;font-size:.8rem;color:#5a6378;margin-top:2px;line-height:1.3}'
          '#psHub i{margin-left:auto;flex:none;font-style:normal;font:800 .8rem "Nunito",sans-serif;background:#00C9A7;color:#0f0f23;'
          'border-radius:11px;padding:8px 10px;white-space:nowrap}</style>')
RE_PG = re.compile(r'<!-- ps-pg-hub -->.*?<!-- /ps-pg-hub -->\n?', re.S)
reg = json.load(open(os.path.join(ROOT, "tools", "pocket_guides.json"), encoding="utf-8"))["guides"]
n_pg = 0
for g in reg:
    if g.get("country") != "Japan":
        continue
    k = g["key"]
    f = os.path.join(PUB, "%s-pocket.html" % k)
    s = open(f, encoding="utf-8").read()
    new = RE_PG.sub("", s)
    end = "<!-- /ps-pg-plan -->\n"
    if new.count(end) != 1:
        die("%s: the planner card's end marker was not found once" % f)
    card = ('<!-- ps-pg-hub -->%s<a id="psHub" hidden href="/japan?src=pk_%s" onclick="try{if(window.pgTrack)pgTrack(\'pg_hub\',{from:\'%s\'});}catch(e){}">'
            '<span class="pi" aria-hidden="true">%s</span><span><b>All of Japan, in one place</b><small>Visa check, costs, where to stay and eat, '
            'day trips and the other Pocket Guides</small></span><i>Japan hub &rarr;</i></a>'
            '<script>(function(){var e=document.getElementById("psHub");function v(){e.hidden=!navigator.onLine;}v();'
            'addEventListener("online",v);addEventListener("offline",v);})();</script><!-- /ps-pg-hub -->\n' % (PG_CSS, k, k, TORII))
    new = new.replace(end, end + card, 1)
    if new != s:
        open(f, "w", encoding="utf-8").write(new)
    n_pg += 1

# ---- 3. the trip cost calculator's back link on phones ----
f = os.path.join(PUB, "japan-budget.html")
s = open(f, encoding="utf-8").read()
if 'class="back" href="/japan?src=budget"' not in s:
    die("japan-budget.html: the back link was not found")
new = re.sub(r'<style id="ps-jpback-css">.*?</style>', "", s, flags=re.S)
new = new.replace("</head>", '<style id="ps-jpback-css">@media(max-width:700px){.top.toy .back{display:inline-block!important;margin:0 0 6px;'
                  'font-size:.8rem;font-weight:700}}</style></head>', 1)
if new != s:
    open(f, "w", encoding="utf-8").write(new)

print("w226 done: Japan pill on %d pages, hub card in %d Pocket Guides, calculator back link on phones." % (n_pill, n_pg))
