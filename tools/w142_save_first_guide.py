#!/usr/bin/env python3
"""
w142: one main button, "Save your first Pocket Guide in 10 seconds" (owner, 4 Dec 2026, from tester feedback:
one primary call to action, repeated, that opens the Narita / Haneda / Kansai picker, not "explore guides").

Where: the Japan hub (/japan, under the hero's lead line) and the four Japan articles a reader opens before choosing a
place (the Japan travel guide, its from-India version, the 7-day itinerary and the 10/14-day itinerary; after the first
share row). The station and airport guides are left out: each already sends readers to its own Pocket Guide.

What it does: a navy button with a yellow edge (the Pocket Guides' own header colours; owner chose navy over yellow,
white and teal). A tap opens three airport tiles with the guides' own icons, linking /<key>-pocket?src=save_hub on the
hub and ?src=save_art on the articles, then the Home Screen steps in the order that works on iPhone (add first, open
from the icon while online, wait for "Ready offline"), and a link to /pocket-guides for every other guide.
GA4: save_cta with step "open" or "pick" and guide (params not registered as dimensions; the event count shows).

Idempotent: the block sits between <!-- ps-save --> markers and its CSS in <style id="ps-save-css">, both replaced on a
re-run. Asserting: stops without writing if an anchor is not found exactly once. Run after w92 (w73 rebuilds the hub):
    python3 tools/w142_save_first_guide.py
"""
import html, json, os, re, sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
START, END = "<!-- ps-save -->", "<!-- /ps-save -->"
AIRPORTS = [("narita", "Narita", "NRT"), ("haneda", "Haneda", "HND"), ("kix", "Kansai", "KIX")]
ARTICLES = ["japan-travel-packing-guide", "japan-travel-packing-guide-from-india", "japan-7-day-itinerary-budget",
            "japan-itinerary-10-14-days"]


def die(msg):
    sys.exit("w142 aborted, nothing written: " + msg)


reg = {g["key"]: g for g in json.load(open(os.path.join(ROOT, "tools", "pocket_guides.json"), encoding="utf-8"))["guides"]}
N = len(reg)
for k, _, _ in AIRPORTS:
    if k not in reg:
        die("no %s guide in tools/pocket_guides.json" % k)

CSS = ('<style id="ps-save-css">'
       '.ps-save{margin:14px 0 12px;font-family:"DM Sans",sans-serif}'
       '.ps-save-b{display:flex;align-items:center;gap:12px;width:100%;box-sizing:border-box;text-align:left;padding:12px 14px;'
       'border:2px solid #0f0f23;border-radius:16px;background:#141a33;box-shadow:0 3px 0 #FACC15;color:#fff;font:inherit;'
       'cursor:pointer;-webkit-tap-highlight-color:transparent}'
       '.ps-save-b:active{transform:translateY(2px);box-shadow:0 1px 0 #FACC15}'
       '.ps-save-b:focus-visible{outline:3px solid #00C9A7;outline-offset:3px}'
       '.ps-save-b .ic{font-size:1.7rem;line-height:1;flex:none}'
       '.ps-save-b .tx{flex:1;min-width:0}'
       '.ps-save-b b{display:block;font-size:1.08rem;line-height:1.25;color:#fff}'
       '.ps-save-b small{display:block;font-size:.86rem;color:#C9D1F0;margin-top:2px}'
       '.ps-save-b .ch{font-size:1.4rem;color:#FACC15;flex:none;transition:transform .15s}'
       '.ps-save-b[aria-expanded="true"] .ch{transform:rotate(90deg)}'
       '.ps-save-p{margin-top:10px}.ps-save-p[hidden]{display:none}'
       '.ps-save-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}'
       '.ps-save-g a{display:flex;flex-direction:column;align-items:center;gap:4px;padding:10px 4px;border:2px solid #0f0f23;'
       'border-radius:14px;background:#fff;box-shadow:0 3px 0 #0f0f23;color:#0f0f23;text-decoration:none;font-weight:700;font-size:.95rem}'
       '.ps-save-g a:active{transform:translateY(2px);box-shadow:0 1px 0 #0f0f23}'
       '.ps-save-g img{width:48px;height:48px;border-radius:12px}'
       '.ps-save-g small{font-weight:600;color:#5a6378;font-size:.75rem}'
       '.ps-save-p p{margin:10px 2px 0;font-size:.88rem;line-height:1.5;color:#3d4659}'
       '.ps-save-p p a{color:#0a8f78;font-weight:700}'
       '</style>\n')


def block(src):
    tiles = "".join(
        '<a href="/%s-pocket?src=%s" data-g="%s"><img src="/images/%s" alt="" width="48" height="48" loading="lazy">%s<small>%s</small></a>'
        % (k, src, k, reg[k]["icon"], html.escape(n), c) for k, n, c in AIRPORTS)
    return (START + '\n<div class="ps-save">'
            '<button type="button" class="ps-save-b" aria-expanded="false" aria-controls="psSaveP">'
            '<span class="ic" aria-hidden="true">&#128242;</span><span class="tx"><b>Save your first Pocket Guide in 10 seconds</b>'
            '<small>Pick your airport. No app, works offline.</small></span><span class="ch" aria-hidden="true">&rsaquo;</span></button>'
            '<div class="ps-save-p" id="psSaveP" hidden><div class="ps-save-g">' + tiles + '</div>'
            '<p>Add it to your Home Screen (on iPhone: Share, then Add to Home Screen), open it once from the new icon while '
            'you have signal, and wait for &ldquo;Ready offline &#10003;&rdquo;. Landing somewhere else? '
            '<a href="/pocket-guides?src=' + src + '">All %d Pocket Guides &rarr;</a></p></div>' % N +
            '<script>(function(){var w=document.currentScript.parentNode,b=w.querySelector(".ps-save-b"),p=w.querySelector(".ps-save-p");'
            'function t(n,o){try{if(typeof gtag==="function")gtag("event","save_cta",o);}catch(e){}}'
            'b.addEventListener("click",function(){var o=b.getAttribute("aria-expanded")!=="true";b.setAttribute("aria-expanded",o?"true":"false");'
            'p.hidden=!o;if(o)t(0,{step:"open",page:location.pathname});});'
            'p.addEventListener("click",function(e){var a=e.target.closest("a[data-g]");if(a)t(0,{step:"pick",guide:a.getAttribute("data-g"),page:location.pathname});});'
            '})();</script></div>\n' + END + '\n')


def put(s, blk, anchor_rx, where):
    s = re.sub(r'<style id="ps-save-css">.*?</style>\n', "", s, flags=re.S)
    if s.count("</head>") != 1:
        die(where + ": </head> not found once")
    s = s.replace("</head>", CSS + "</head>", 1)
    if START in s:
        if s.count(START) != 1 or s.count(END) != 1:
            die(where + ": ps-save markers not found once")
        return re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n", lambda m: blk, s, count=1, flags=re.S)
    m = list(re.finditer(anchor_rx, s, re.S))
    if not m:
        die(where + ": anchor not found")
    i = m[0].end()
    return s[:i] + "\n" + blk + s[i:]


out = {}
p = os.path.join(PUB, "japan.html")
s = open(p, encoding="utf-8").read()
if s.count('<p class="jp-hero-lead">') != 1:
    die("japan.html: the hero lead line not found once")
out[p] = (s, put(s, block("save_hub"), r'<p class="jp-hero-lead">.*?</p>', "japan.html"))
for a in ARTICLES:
    p = os.path.join(PUB, "blog", a + ".html")
    s = open(p, encoding="utf-8").read()
    if START not in s and len(re.findall(r'<div class="share-row">.*?</div>', s, re.S)) < 1:
        die(a + ": no share row")
    out[p] = (s, put(s, block("save_art"), r'<div class="share-row">.*?</div>', a))

n = 0
for p, (old, new) in out.items():
    if new != old:
        open(p, "w", encoding="utf-8").write(new)
        n += 1
print("w142 done. Save button on the hub and %d article(s); %d file(s) changed" % (len(ARTICLES), n))
