#!/usr/bin/env python3
"""
w220: the SafetyWing travel medical insurance box, with the PACKSMART26 reward code, on the South Korea hub
(17 Dec 2026, B343, owner: "Add the SafetyWing box to the Korea hub"). A copy of w216 (Thailand) with Korea's settings.

/south-korea had no insurance box. This copies the box exactly as it stands on the South Korea guide
(public/blog/south-korea-travel-packing-guide.html: headline, quote button, price widget, the w88 reward code line,
the w132 kit wording and the Nomad Insurance Complete card), gives the hub its own SafetyWing campaign
(ari---website---korea-hub---dec-2026, so sign-ups can be read per page), and puts it just before
<footer class="footer">, where it sits on every article. It also adds the widget's centring script and the GA4
placement script (affiliate_view / affiliate_interact) from the Japan guide where the page lacks them.

Run after w218 (the hub), which rebuilds the page; then w88 and w132 (both idempotent), then w97 and w72.
Idempotent: the box is replaced as a whole between <!-- ps-kr-sw --> markers. Fails loudly if an anchor is missing.
"""
import os, re, sys

ROOT = os.getcwd()
SRC = os.path.join(ROOT, "public", "blog", "south-korea-travel-packing-guide.html")
JP = os.path.join(ROOT, "public", "blog", "japan-travel-packing-guide.html")
MARK = "<!-- SAFETYWING INSURANCE WIDGET -->"
OLD_CAMP = "ari---blog---destinations---dec-2026"
PAGES = {"south-korea": "hub", "south-korea-budget": "budget",  # (B347) and the trip cost calculator
         "south-korea-k-eta-arrival-card": "arrival"}  # (B391) and the K-ETA and arrival card page
START, END = "<!-- ps-kr-sw -->", "<!-- /ps-kr-sw -->"
FOOT = '<footer class="footer">'


def die(msg):
    sys.exit("w220 aborted, nothing written: " + msg)


def block(s):
    c = s.find(MARK)
    if c < 0:
        return None
    d = s.find("<div", c)
    depth = 0
    for t in re.finditer(r"<(/?)div\b[^>]*>", s[d:]):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            return s[c:d + t.end()]
    die("unbalanced SafetyWing block")


SW = block(open(SRC, encoding="utf-8").read())
if not SW or "safetywing-price-widget" not in SW or "ps-sw-code" not in SW or SW.count(OLD_CAMP) < 2:
    die("SafetyWing box not found as expected on the South Korea guide")

jp = open(JP, encoding="utf-8").read()
m = re.search(r"<script>\s*\(function\(\)\{\s*if\(!\('IntersectionObserver' in window\)\|\|typeof gtag!=='function'\)return;.*?</script>", jp, re.S)
m2 = re.search(r"if\(document\.querySelector\('\.safetywing-price-widget'\)\)\{const swObs=.*?\n", jp)
if not m or "affiliate_view" not in m.group(0) or not m2:
    die("placement or centring script not found on the Japan guide")
PLACE_JS = m.group(0)
FIT_JS = "<script>\n" + m2.group(0) + "</script>"
# only the widget's own width rule: the pages' sticky bars need body without overflow-x:hidden
FIT_CSS = "<style>.safetywing-price-widget{max-width:100%;}</style>"

out = {}
for slug, tag in PAGES.items():
    path = os.path.join(ROOT, "public", slug + ".html")
    s = open(path, encoding="utf-8").read()
    o = s
    camp = "ari---website---korea-%s---dec-2026" % tag
    box = (START + "\n<div data-ps-placement=\"korea-%s-safetywing\" style=\"max-width:900px;margin:0 auto;padding:0 16px;box-sizing:border-box;\">\n" % tag
           + SW.replace(OLD_CAMP, camp) + "\n</div>\n" + END + "\n")
    s = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n\n", "", s, flags=re.S)
    if s.count(FOOT) != 1:
        die(slug + ": footer anchor not found exactly once")
    s = s.replace(FOOT, box + "\n" + FOOT, 1)
    if FIT_CSS not in s:
        if s.count("</head>") != 1:
            die(slug + ": </head> not found exactly once")
        s = s.replace("</head>", FIT_CSS + "\n</head>", 1)
    if "const swObs=" not in s:
        s = s.replace("</body>", FIT_JS + "\n</body>", 1)
    if "affiliate_view" not in s:
        if s.count("</body>") != 1:
            die(slug + ": </body> not found exactly once")
        s = s.replace("</body>", PLACE_JS + "\n</body>", 1)
    if s.count(camp) < 2 or s.count("safetywing-price-widget\" data-safetywingaffiliateid") != 1:
        die(slug + ": box check failed")
    if s != o:
        out[path] = s

for path, s in out.items():
    open(path, "w", encoding="utf-8").write(s)
print("w220 done. SafetyWing box on %d South Korea page(s), %d changed." % (len(PAGES), len(out)))
