#!/usr/bin/env python3
"""
w128: PackSmart's own social profiles across the site (owner, 2 Dec 2026: "Here are my social links, applicable
throughout the site"; D62). Our own profiles, like our own Ko-fi page (D61), are not partner links and are kept by w97.

  where                                   what
  every page with <footer class="footer">  a "Follow PackSmart" row of six icon links (LinkedIn since 8 Dec 2026) under the brand text
  the Pocket Guides (tools/pocket_guides)  the same row in the Help tab, under the Ko-fi line (w119); online only,
                                           like the Ko-fi line (the profiles need a connection)
  /japan-budget                            none: a step-by-step tool, the row sat above "Next" on every step
  index.html                               "sameAs" with the six profiles in the Organization JSON-LD

Links: target=_blank, rel="me noopener" (our own profiles: no nofollow or sponsored, no ?src=). GA4: a click sends
social_click {network, page} on the site (not registered as custom dimensions); in a Pocket Guide the
guide's own link listener already sends pg_outbound {host}, so the row adds no event of its own. Icons are simple drawn outlines in currentColor, with an aria-label per link.

Idempotent (the row is a marked block that is replaced on a re-run) and asserting (aborts without writing if an anchor is
not found exactly once). Run after w119, before w97 and w72:
    python3 tools/w128_social_links.py
"""
import glob
import json
import os
import re
import sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")

PROFILES = [
    ("instagram", "Instagram", "https://www.instagram.com/packsmart_app/",
     '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/>'),
    ("facebook", "Facebook", "https://www.facebook.com/packsmartapp",
     '<path d="M15 3h-2.5A3.5 3.5 0 0 0 9 6.5V21M6 10h8"/>'),
    ("x", "X", "https://x.com/packsmartapp",
     '<path d="M4 4l16 16M20 4L4 20"/>'),
    ("youtube", "YouTube", "https://www.youtube.com/@packsmartapp",
     '<rect x="2.5" y="5.5" width="19" height="13" rx="4"/><path d="M10 9.2v5.6l4.8-2.8z" fill="currentColor" stroke="none"/>'),
    ("pinterest", "Pinterest", "https://www.pinterest.com/packsmartapp/",
     '<circle cx="12" cy="12" r="9.5"/><path d="M10.5 20l2-8.5M10 12.2c-.7-2.6 1-5 3.4-5 2.2 0 3.6 1.6 3.4 3.8-.2 2.5-1.8 4.2-3.6 4.2-1 0-1.6-.6-1.6-.6"/>'),
    # 8 Dec 2026 (owner): the company page, by its public numeric URL (LinkedIn refuses automated checks of a vanity URL)
    ("linkedin", "LinkedIn", "https://www.linkedin.com/company/144212620/",
     '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M8 10.5V16M8 7.5v.01M12 16v-5.5M12 13c0-1.7 1-2.5 2.2-2.5s1.8.8 1.8 2.5v3"/>'),
]
SVG = ('<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" '
       'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">%s</svg>')


def links(extra):
    return "".join('<a href="%s" target="_blank" rel="me noopener" aria-label="PackSmart on %s" data-social="%s"%s>%s</a>' % (
        url, name, key, extra, SVG % path) for key, name, url, path in PROFILES)


CSS = ('<style id="ps-social-css">.ps-social{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-top:14px}'
       '.ps-social .ps-social-l{font-size:.8rem;font-weight:700;color:#666;margin-right:2px}'
       '.ps-social a{display:inline-flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:50%;'
       'border:1px solid #dfe6e3;background:#fff;color:#444;transition:color .15s,border-color .15s}'
       '.ps-social a:hover,.ps-social a:focus-visible{color:#00C9A7;border-color:#00C9A7}'
       '.ps-social.ps-social-c{justify-content:center}</style>')
SITE_JS = ('<script>(function(){var r=document.currentScript.parentNode;r.addEventListener("click",function(e){'
           'var a=e.target.closest("a[data-social]");if(a&&typeof gtag==="function"){gtag("event","social_click",'
           '{network:a.getAttribute("data-social"),page:location.pathname});}});})();</script>')
START, END = "<!-- ps-social -->", "<!-- /ps-social -->"


def site_row(center=False):
    return ('%s<div class="ps-social%s"><span class="ps-social-l">Follow PackSmart</span>%s%s</div>%s' % (
        START, " ps-social-c" if center else "", links(""), SITE_JS, END))


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


def put_block(s, block, anchor, where, before=False):
    if START in s:
        if s.count(START) != 1 or s.count(END) != 1:
            die(where + ": social row markers not found once")
        return re.sub(re.escape(START) + ".*?" + re.escape(END), lambda m: block, s, count=1, flags=re.S)
    if s.count(anchor) != 1:
        die("%s: anchor found %d times: %r" % (where, s.count(anchor), anchor[:60]))
    return s.replace(anchor, block + anchor if before else anchor + block, 1)


def put_css(s, css, where):
    s = re.sub(r'<style id="ps-social-css">.*?</style>\n?', "", s, flags=re.S)
    if len(re.findall(r"^</head>", s, re.M)) != 1:   # the tag at the start of a line (a script may quote "</head>")
        die(where + ": </head> not found once")
    return re.sub(r"^</head>", lambda m: css + "\n</head>", s, count=1, flags=re.M)


out = {}
# ---- pages with the site footer: under the brand text
FOOT_RX = re.compile(r'(<div class="footer-brand-col">\s*<div class="footer-logo">.*?</div>\s*<p>.*?</p>)', re.S)
pages = sorted(glob.glob(os.path.join(PUB, "*.html")) + glob.glob(os.path.join(PUB, "blog", "*.html")))
nfoot = 0
for path in pages:
    s = open(path, encoding="utf-8").read()
    if '<footer class="footer">' not in s:
        continue
    o = s
    name = os.path.relpath(path, PUB)
    if START in s:
        s = put_block(s, site_row(), "", name)
    else:
        m = FOOT_RX.findall(s)
        if len(m) != 1:
            die("%s: footer brand column found %d times" % (name, len(m)))
        s = s.replace(m[0], m[0] + site_row(), 1)
    s = put_css(s, CSS, name)
    nfoot += 1
    if s != o:
        out[path] = s

# ---- the trip planner: none (owner's step-by-step tool; the row sat above "Next" on every step). Removes an older row.
path = os.path.join(PUB, "japan-budget.html")
s = open(path, encoding="utf-8").read()
o = s
s = re.sub(re.escape(START) + ".*?" + re.escape(END), "", s, flags=re.S)
s = re.sub(r'<style id="ps-social-css">.*?</style>\n?', "", s, flags=re.S)
if s != o:
    out[path] = s

# ---- the Pocket Guides: under the Ko-fi line in the Help tab, online only (like the Ko-fi line)
PG_JS = ('<script>(function(){var b=document.currentScript.parentNode;function v(){b.hidden=!navigator.onLine;}v();'
         'window.addEventListener("online",v);window.addEventListener("offline",v);})();</script>')
reg = json.load(open(os.path.join(ROOT, "tools", "pocket_guides.json"), encoding="utf-8"))
keys = [g["key"] for g in (reg if isinstance(reg, list) else reg.get("guides", []))]
if not keys:
    die("no guides in tools/pocket_guides.json")
for key in keys:
    path = os.path.join(PUB, key + "-pocket.html")
    if not os.path.isfile(path):
        die("missing " + path)
    s = open(path, encoding="utf-8").read()
    o = s
    m = re.findall(r'<p class="small" id="kofi" hidden>.*?</p>\n', s, re.S)
    if len(m) != 1:
        die("%s-pocket.html: the Ko-fi line (w119) found %d times" % (key, len(m)))
    row = ('%s<div class="ps-social ps-social-c" data-guide="%s" hidden><span class="ps-social-l">Follow PackSmart</span>%s%s</div>\n%s' % (
        START, key, links(""), PG_JS, END))
    s = put_block(s, row, m[0], key + "-pocket.html")
    # 4 Dec 2026 (owner, tester feedback: people land on one guide and never see our socials): the same row at the end
    # of the Find tab, after the planner card (w93), so it shows without opening Help. Online only; a tap is pg social_click.
    # Its script moves it to the very end of the tab, after any later line (food tours, the Snow Festival, Golden Gai).
    FS, FE = "<!-- ps-social-find -->", "<!-- /ps-social-find -->"
    frow = ('%s<div class="ps-social ps-social-c ps-social-find" data-guide="%s" hidden><span class="ps-social-l">Follow PackSmart</span>%s'
            '<script>(function(){var b=document.currentScript.parentNode;function m(){if(b.parentNode)b.parentNode.appendChild(b);}if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",m);else m();function v(){b.hidden=!navigator.onLine;}v();'
            'window.addEventListener("online",v);window.addEventListener("offline",v);b.addEventListener("click",function(e){'
            'var a=e.target.closest("a[data-social]");if(a&&window.pgTrack)pgTrack("social_click",{network:a.getAttribute("data-social"),from:"find"});});'
            '})();</script></div>\n%s\n' % (FS, key, links(""), FE))
    if FS in s:
        s = re.sub(re.escape(FS) + ".*?" + re.escape(FE) + "\n", lambda _m: frow, s, count=1, flags=re.S)
    else:
        pe = "<!-- /ps-pg-plan -->\n"
        if s.count(pe) != 1:
            die("%s-pocket.html: the planner card's end marker (w93) found %d times" % (key, s.count(pe)))
        s = s.replace(pe, pe + frow, 1)
    s = put_css(s, CSS.replace("</style>", ".ps-social[hidden]{display:none}.ps-social-find{margin:18px 0 6px}.ps-social-find .ps-social-l{flex-basis:100%;text-align:center;margin:0 0 2px}</style>"), key + "-pocket.html")
    if s != o:
        out[path] = s

# ---- the Organization in the home page's JSON-LD: sameAs
path = os.path.join(PUB, "index.html")
s = out.get(path) or open(path, encoding="utf-8").read()
o = s
same = ',\n    "sameAs": [%s]' % ", ".join('"%s"' % u for _, _, u, _ in PROFILES)
s = re.sub(r',\n    "sameAs": \[[^\]]*\]', "", s)
anchor = '    "logo": "https://www.packsmartapp.com/favicon.ico"'
if s.count(anchor) != 1:
    die("index.html: the Organization logo line found %d times" % s.count(anchor))
s = s.replace(anchor, anchor + same, 1)
if s != o:
    out[path] = s

for p, s in out.items():
    open(p, "w", encoding="utf-8").write(s)
print("w128 done. %d footer page(s), %d Pocket Guide(s), home JSON-LD; %d file(s) written" % (nfoot, len(keys), len(out)))
