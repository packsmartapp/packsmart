#!/usr/bin/env python3
"""w210: the Ko-fi line and "Follow PackSmart" on the two Bangkok airport Pocket Guides (16 Dec 2026, B313).

The Japan guides get these from w119 (Ko-fi, end of the Help tab) and w128 (social icons under it and at the end of
the Find tab), which read tools/pocket_guides.json; the Thai guides (w207, w208, built by tools/th_pocket.py) are not
in that registry and have their own layout. So this script adds the same pieces in their layout:

  * Help tab: a last card "Found this useful?" with "Buy Packy a coffee" (our own Ko-fi page, ?src=pk_<key>, D61) and
    the social row, online only (hidden offline, like the Japan guides).
  * Thai words tab (the guides' last tab, where the planner and "Email me this guide" cards are): the social row at
    the very end, online only.
  * GA4 through the guide's pgTrack: pg_kofi {guide, where} and social_click {network, from: help|find}.

The profile links and their icons are copied from the Narita guide's row (w128 owns them), so a change there reaches
these guides on the next run. Idempotent: everything between ps-th-support and ps-social-find markers is replaced.
Run after w207, w208 and w143. Then w97 and w72 (their checks).
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
KEYS = ["bkk", "dmk", "hkt", "cnx"]
KOFI = "https://ko-fi.com/packsmartapp"
W = "w210"


def die(msg):
    sys.exit("%s: %s" % (W, msg))


nar = open(os.path.join(PUB, "narita-pocket.html"), encoding="utf-8").read()
m = re.search(r'<!-- ps-social -->\s*<div class="ps-social[^"]*"[^>]*>(.*?)<script>', nar, re.S)
if not m:
    die("narita-pocket.html: the w128 social row was not found")
LINKS = re.sub(r'^<span class="ps-social-l">Follow PackSmart</span>', "", m.group(1).strip())
if LINKS.count("data-social=") != 5:
    die("expected 5 social profiles in the Narita row, found %d" % LINKS.count("data-social="))
for host in ("instagram.com", "facebook.com", "youtube.com", "pinterest.com"):
    if host not in LINKS:
        die("the Narita social row has no %s link" % host)

CSS = ('<style id="ps-th-support-css">.ps-social{display:flex;align-items:center;justify-content:center;gap:8px;flex-wrap:wrap}'
       '.ps-social[hidden],.ps-support[hidden]{display:none}.ps-social .ps-social-l{flex-basis:100%;text-align:center;font-size:.8rem;'
       'font-weight:700;color:#6b5a4a;margin:0 0 2px}.ps-social a{display:inline-flex;align-items:center;justify-content:center;width:40px;'
       'height:40px;border-radius:50%;border:1.5px solid #e6d3b3;background:#fff;color:#6e1820}.ps-social a:focus-visible{outline:3px solid #d4a017}'
       '.ps-support{text-align:center}.ps-support .kofi{margin:0 0 12px;font-size:.95rem}.ps-support .kofi a{color:#a3242c;font-weight:800;'
       'text-decoration:underline;text-underline-offset:2px}.ps-social-find{margin:16px 0 6px}</style>\n')
JS = ('<script id="ps-th-support-js">(function(){function mv(){var e=document.getElementById("psEmail"),f=document.querySelector(".ps-social-find");if(e&&f&&e.parentNode===f.parentNode)e.parentNode.insertBefore(f,e.nextSibling);}if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",mv);else mv();var q=document.querySelectorAll(".ps-support,.ps-social-find");'
      'function v(){for(var i=0;i<q.length;i++)q[i].hidden=!navigator.onLine;}v();addEventListener("online",v);addEventListener("offline",v);'
      'document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[data-kofi],a[data-social]");if(!a||!window.pgTrack)return;'
      'try{if(a.hasAttribute("data-kofi"))pgTrack("pg_kofi",{guide:a.getAttribute("data-kofi"),where:"help"});'
      'else pgTrack("social_click",{network:a.getAttribute("data-social"),from:a.closest(".ps-social-find")?"find":"help"});}catch(x){}});})();</script>\n')


def help_card(key):
    return ('<!-- ps-th-support --><section class="card ps-support" hidden><p class="kofi">Found this useful? '
            '<a href="%s?src=pk_%s" target="_blank" rel="noopener" data-kofi="%s">&#9749; Buy Packy a coffee</a></p>'
            '<div class="ps-social"><span class="ps-social-l">Follow PackSmart</span>%s</div></section><!-- /ps-th-support -->') % (
        KOFI, key, key, LINKS)


FIND = ('<!-- ps-social-find --><div class="ps-social ps-social-find" hidden><span class="ps-social-l">Follow PackSmart</span>%s</div>'
        '<!-- /ps-social-find -->') % LINKS


def put(s, rx, new, anchor_fn, what, key):
    n = len(re.findall(rx, s, re.S))
    if n > 1:
        die("%s-pocket.html: %s found %d times" % (key, what, n))
    if n == 1:
        return re.sub(rx, lambda _m: new, s, count=1, flags=re.S)
    return anchor_fn(s)


changed = 0
for key in KEYS:
    path = os.path.join(PUB, key + "-pocket.html")
    s = o = open(path, encoding="utf-8").read()
    if s.count('id="p-help"') != 1:
        die("%s-pocket.html: no single Help tab" % key)

    def add_help(t, key=key):
        i = t.index('id="p-help"')
        j = t.find('<div class="panel"', i)
        if j < 0:
            die("%s-pocket.html: no tab after Help" % key)
        k = t.rfind("</div>", i, j)
        return t[:k] + help_card(key) + t[k:]
    s = put(s, r"<!-- ps-th-support -->.*?<!-- /ps-th-support -->", help_card(key), add_help, "the Help card", key)

    def add_find(t, key=key):
        slot = "<!-- ps-pg-email-slot -->"
        if t.count(slot) != 1:
            die("%s-pocket.html: the email slot (th_pocket.py) found %d times" % (key, t.count(slot)))
        return t.replace(slot, slot + FIND, 1)
    s = put(s, r"<!-- ps-social-find -->.*?<!-- /ps-social-find -->", FIND, add_find, "the Find row", key)
    s = put(s, r'<style id="ps-th-support-css">.*?</style>\n', CSS, lambda t: t.replace("</head>", CSS + "</head>", 1), "the CSS", key)
    s = put(s, r'<script id="ps-th-support-js">.*?</script>\n', JS, lambda t: t.replace("</body>", JS + "</body>", 1), "the script", key)
    if s != o:
        open(path, "w", encoding="utf-8").write(s)
        changed += 1
print("w210 done. Ko-fi and Follow PackSmart on %d Bangkok guide(s); %d file(s) written" % (len(KEYS), changed))
