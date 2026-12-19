#!/usr/bin/env python3
"""
w177: the "landed" signal on our ad landing pages (11 Dec 2026, B179, owner: "yes, build the landed signal").

Why: Google Ads counted 98 clicks to /japan-budget and the 7-day itinerary (3-10 Dec 2026) but GA4 saw about 13 visits
with src=gads_in in the address, under any source. Either the clicks leave before GA4 loads, or they never arrive.

What it adds, on the same line as <title> and just before it (before any stylesheet or other script, so it runs first and
adds no line, keeping the page generators' fixed line numbers), on each page in PAGES, between
<!-- ps-landed:start --> and <!-- ps-landed:end -->:
  - when the address has ?src=<code>: one beacon to /api/landed (e=in) as the page starts, and one when the page is first
    hidden or closed (e=out) with the milliseconds since the visitor's tap and whether Google Analytics had loaded (ga=1);
  - nothing at all without a src code. No cookie, no storage, nothing that identifies the visitor.
And a paragraph in the privacy policy (id="landed-privacy") after the ad paragraph (id="ads-privacy", w133).
Read the counts with Vercel's runtime logs, query "ps-landed" (api/landed.js writes one line per beacon).

Idempotent: a page with the block gets it replaced with the current one. Fails if a page has no single <title>, or if a
stylesheet or a script without async/defer comes before it. Re-run after the page generators (w86, w73, w156, w164, the
7-day itinerary's) and at the end of the chain:  python3 tools/w177_landed_signal.py
"""
import os, re, sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
PAGES = {  # file -> page key (must be in PAGES in api/landed.js)
    "japan-budget.html": "japan-budget",
    "japan.html": "japan",
    "blog/japan-7-day-itinerary-budget.html": "japan-7-day-itinerary-budget",
    "blog/japan-cherry-blossoms-2027.html": "japan-cherry-blossoms-2027",
    "blog/do-i-need-a-visa-for-japan.html": "do-i-need-a-visa-for-japan",
    "go.html": "go",   # 11 Dec 2026 (B182): the /go link menu, the social profiles' link
}
api = open(os.path.join(ROOT, "api", "landed.js"), encoding="utf-8").read()
for key in PAGES.values():
    assert "'" + key + "'" in api, "page key not allowed in api/landed.js: " + key

START, END = "<!-- ps-landed:start -->", "<!-- ps-landed:end -->"
JS = ("(function(){try{var m=/[?&]src=([^&#]*)/.exec(location.search);if(!m)return;"
      "var s=decodeURIComponent(m[1]).toLowerCase().replace(/[^a-z0-9_-]/g,'').slice(0,40);if(!s)return;"
      "var t0=Date.now(),d=0,u='/api/landed?p=%s&s='+s+'&e=';"
      "var v0=(document.prerendering||document.visibilityState!=='visible')?0:1,sn=v0;"
      "function b(x){try{if(navigator.sendBeacon&&navigator.sendBeacon(x))return;}catch(_){}try{new Image().src=x;}catch(_){}}"
      "b(u+'in&v='+v0);"
      "function o(){if(d)return;d=1;var ms;try{ms=Math.round(performance.now());}catch(_){ms=Date.now()-t0;}"
      "b(u+'out&ms='+ms+'&ga='+(window.google_tag_manager?1:0)+'&v='+v0+'&sn='+sn);}"
      "addEventListener('pagehide',o);"
      "document.addEventListener('visibilitychange',function(){if(document.visibilityState==='visible'&&!document.prerendering){sn=1;return;}if(document.visibilityState==='hidden'&&sn)o();});"
      "addEventListener('pageshow',function(){if(document.visibilityState==='visible')sn=1;});"
      "}catch(_){}})();")

changed = 0
for rel, key in PAGES.items():
    path = os.path.join(PUB, rel)
    s = open(path, encoding="utf-8").read()
    block = START + "<script>" + (JS % key) + "</script>" + END
    s0 = s
    s = re.sub(re.escape(START) + r".*?" + re.escape(END), "", s, flags=re.S)
    assert s.count("<title>") == 1, "no single <title> in " + rel
    t = s.index("<title>")
    head = s[:t]
    assert not re.search(r"<link[^>]*stylesheet", head), "a stylesheet comes before <title> in " + rel
    for tag in re.findall(r"<script[^>]*\bsrc=[^>]*>", head):
        assert re.search(r"\b(async|defer)\b", tag), "a blocking script comes before <title> in " + rel
    s = s[:t] + block + s[t:]
    if s != s0:
        open(path, "w", encoding="utf-8").write(s)
        changed += 1

PRIV = os.path.join(PUB, "privacy-policy.html")
pv = open(PRIV, encoding="utf-8").read()
para = ('<p id="landed-privacy">When you open our trip cost calculator or one of our main Japan pages (or our link page, /go) from a link that '
        'carries a source code (such as an ad or a link someone shared), the page tells our server that code, the page&rsquo;s '
        'name, how long the page was open, whether it was on screen and whether our analytics had loaded. Nothing is stored in your browser and nothing '
        'identifies you; we use it only to check that visitors from our ads and shared links reach the page.</p>')
pv0 = pv
if 'id="landed-privacy"' in pv:
    pv = re.sub(r'<p id="landed-privacy">.*?</p>', lambda m: para, pv, count=1, flags=re.S)
else:
    m = re.search(r'(<p id="ads-privacy">.*?</p>)', pv, flags=re.S)
    assert m, "ads-privacy paragraph (w133) not found in the privacy policy"
    pv = pv[:m.end()] + "\n    " + para + pv[m.end():]
if pv != pv0:
    open(PRIV, "w", encoding="utf-8").write(pv)
    changed += 1

print("w177: %d file(s) changed" % changed)
