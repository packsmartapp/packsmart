#!/usr/bin/env python3
"""
w202: the road trip packing list as a list you tick, print and email, on /blog/road-trip-packing-checklist
(15 Dec 2026, B300, owner: "Do road trip list").

Search Console (14 Dec 2026) left the page "Crawled - currently not indexed", like other generic packing lists. Like
w201 on the carry-on list, this gives it a tool of its own, built only from the article's own words:

  1. The article's eleven checklists become tick-off lists: tap an item when it is in the car; ticks are saved in the
     browser (localStorage psRoadTrip), each list shows "x of y packed".
  2. "Road Tripping with Kids" and "Winter Road Trip Add-Ons" are add-ons: a switch above each ("Add to my list");
     off, the list is faded and left out of the count and the email; ticking an item there switches it on.
  3. A "Keep your list" box after the winter list: the total, "Email me my list" (api/email-chat.js kind 'roadtrip',
     D58, 3 an hour per address, no partner links, no trip-tips question) and Print.
  4. A jump line before section 1.

  The data:  api/_roadtrip.js (SECTIONS), shared with the email; the items are the page's own words (this script fails
             if an item changed on the page). No prices, no partner names, no new facts.
  Page:      data-rt ids on the items, data-rtsec on each list, the keep box and the jump line between markers
             (ps-roadtrip-keep, ps-roadtrip-jump), the CSS and script inside the keep box; rebuilt on every run
             (idempotent). Also a sentence in the privacy policy (span id="roadtrip-email-privacy", p id="roadtrip-ticks").

Run after the page generators, before w64 and the other post-processors; then w69 (read times):
  python3 tools/w202_road_trip_list.py
"""
import html
import json
import os
import re
import sys

ROOT = os.getcwd()
PAGE = os.path.join(ROOT, "public", "blog", "road-trip-packing-checklist.html")
PRIV = os.path.join(ROOT, "public", "privacy-policy.html")
KS, KE = "<!-- ps-roadtrip-keep:start -->", "<!-- ps-roadtrip-keep:end -->"
JS_, JE = "<!-- ps-roadtrip-jump:start -->", "<!-- ps-roadtrip-jump:end -->"


def die(m):
    sys.exit("w202 aborted, nothing written: " + m)


src = open(os.path.join(ROOT, "api", "_roadtrip.js"), encoding="utf-8").read()
m = re.search(r"export const SECTIONS = (\[.*?\]);\s*$", src, re.S | re.M)
if not m:
    die("api/_roadtrip.js: SECTIONS not found")
SECTIONS = json.loads(m.group(1))
ids = [k for sec in SECTIONS for k, _ in sec["items"]]
if len(set(ids)) != len(ids) or not all(re.fullmatch(r"[a-z]{2}", k) for k in ids):
    die("item ids must be unique two-letter ids")
if len({x["k"] for x in SECTIONS}) != len(SECTIONS):
    die("duplicate section key")

s = open(PAGE, encoding="utf-8").read()

# --- 1. ids on the lists (the page's own words must match api/_roadtrip.js) ---
uls = list(re.finditer(r'<ul class="checklist"(?: data-rtsec="[a-z]+")?>(.*?)</ul>', s, re.S))
if len(uls) != len(SECTIONS):
    die("the page has %d checklists, api/_roadtrip.js has %d" % (len(uls), len(SECTIONS)))
out, pos = [], 0
for sec, um in zip(SECTIONS, uls):
    body = um.group(1)
    lis = re.findall(r"<li(?: data-rt=\"[a-z]{2}\")?>(.*?)</li>", body, re.S)
    if len(lis) != len(sec["items"]):
        die("list '%s' has %d items on the page, %d in api/_roadtrip.js" % (sec["h"], len(lis), len(sec["items"])))
    for (k, t), li in zip(sec["items"], lis):
        if html.unescape(re.sub(r"\s+", " ", li).strip()) != t:
            die("item %s changed on the page: %r" % (k, li))
    it = iter(sec["items"])
    body = re.sub(r"<li(?: data-rt=\"[a-z]{2}\")?>", lambda _: '<li data-rt="%s">' % next(it)[0], body)
    out.append(s[pos:um.start()] + '<ul class="checklist" data-rtsec="%s">' % sec["k"] + body + "</ul>")
    pos = um.end()
s = "".join(out) + s[pos:]

OPT = {x["k"]: x["h"] for x in SECTIONS if x.get("opt")}

from tick_list import keep

KEEP = keep(KS, KE, "psRoadTrip", "roadtrip", "roadtrip_", "Tap an item when it is in the car ✓ Your ticks stay on this phone.",
            "The whole list in your inbox, with your ticks and a link that opens it again. Add the kids and winter lists if you need them.",
            "roadtrip-email-privacy", OPT)

JUMP = (JS_ + '<p style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">'
        'Packing the car? Tap each item below as it goes in: your ticks stay on this phone, and you can '
        '<a href="#keep" style="color:#00C9A7;text-decoration:underline;">email or print your list</a> at the end.</p>' + JE)

s = re.sub(re.escape(KS) + ".*?" + re.escape(KE) + r"\n[ ]*", "", s, flags=re.S)
s = re.sub(re.escape(JS_) + ".*?" + re.escape(JE) + r"\n[ ]*", "", s, flags=re.S)
A = "<!-- SECTION 10: MISTAKES -->"
B = "<!-- SECTION 1: CAR ESSENTIALS -->"
if s.count(A) != 1 or s.count(B) != 1:
    die("the section markers changed")
s = s.replace(A, KEEP + "\n        " + A, 1).replace(B, JUMP + "\n        " + B, 1)
open(PAGE, "w", encoding="utf-8").write(s)

p = open(PRIV, encoding="utf-8").read()
MARK = '<span id="roadtrip-email-privacy"></span>'
if MARK not in p:
    a = 'or our <span id="carryon-email-privacy"></span>carry-on packing list to email you your list,'
    if p.count(a) != 1:
        die("privacy policy: the carry-on list email sentence changed")
    p = p.replace(a, a + ' or our ' + MARK + 'road trip packing list to email you your list,')
    r = '<p id="carryon-ticks">'
    if p.count(r) != 1:
        die("privacy policy: the carry-on ticks paragraph changed")
    p = p.replace(r, '<p id="roadtrip-ticks">The road trip packing list keeps your ticks and the add-on lists you chose in your own browser on that device, not on our servers; the email is made from them only when you ask for one.</p>\n    ' + r, 1)
    open(PRIV, "w", encoding="utf-8").write(p)
print("w202: %d lists, %d items on /blog/road-trip-packing-checklist" % (len(SECTIONS), len(ids)))
