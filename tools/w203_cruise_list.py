#!/usr/bin/env python3
"""
w203: the cruise packing list as a list you tick, print and email, on /blog/ship-cruise-travel-tips
(15 Dec 2026, B301, owner: "Do cruise list").

Search Console (14 Dec 2026) left the page "Crawled - currently not indexed". Like w202 on the road trip list, this
gives it a tool built only from the article's own words:

  1. Section 4's two checklists become tick-off lists ("Cruise Packing Essentials"; "Ferry Packing Tips" as an add-on
     the reader switches on), and two short lists follow them, made from items the article already names in prose:
     "Embarkation Day Bag" (section 6, "What to Carry On") and "Port Day Daypack" (section 8, "Port Day Packing");
     this script fails if the article no longer names one of their items.
  2. Ticks and add-ons are saved in the browser (localStorage psCruise); each list shows "x of y packed".
  3. A "Keep your list" box before section 5: the total, "Email me my list" (api/email-chat.js kind 'cruise', D58,
     3 an hour per address, no partner links, no trip-tips question) and Print.
  4. A jump line before section 1.

  The data:  api/_cruise.js (SECTIONS), shared with the email. The CSS, script and keep box come from tools/tick_list.py
             (shared with w202). No prices, no partner names, no new facts.
  Page:      the two added lists between <!-- ps-cruise-lists:start/end -->, data-rt ids on every item, the keep box
             and the jump line between markers (ps-cruise-keep, ps-cruise-jump); rebuilt on every run (idempotent).
             Also a sentence in the privacy policy (span id="cruise-email-privacy", p id="cruise-ticks").

Run after the page generators, before w64 and the other post-processors; then w69 (read times):
  python3 tools/w203_cruise_list.py
"""
import html
import json
import os
import re
import sys

from tick_list import keep

ROOT = os.getcwd()
PAGE = os.path.join(ROOT, "public", "blog", "ship-cruise-travel-tips.html")
PRIV = os.path.join(ROOT, "public", "privacy-policy.html")
LS, LE = "<!-- ps-cruise-lists:start -->", "<!-- ps-cruise-lists:end -->"
KS, KE = "<!-- ps-cruise-keep:start -->", "<!-- ps-cruise-keep:end -->"
JS_, JE = "<!-- ps-cruise-jump:start -->", "<!-- ps-cruise-jump:end -->"


def die(m):
    sys.exit("w203 aborted, nothing written: " + m)


src = open(os.path.join(ROOT, "api", "_cruise.js"), encoding="utf-8").read()
m = re.search(r"export const SECTIONS = (\[.*?\]);\s*$", src, re.S | re.M)
if not m:
    die("api/_cruise.js: SECTIONS not found")
SECTIONS = json.loads(m.group(1))
ids = [k for sec in SECTIONS for k, _ in sec["items"]]
if len(set(ids)) != len(ids) or not all(re.fullmatch(r"[a-z]{2}", k) for k in ids):
    die("item ids must be unique two-letter ids")

s = open(PAGE, encoding="utf-8").read()
s = re.sub(re.escape(LS) + ".*?" + re.escape(LE) + r"\n[ ]*", "", s, flags=re.S)
s = re.sub(re.escape(KS) + ".*?" + re.escape(KE) + r"\n[ ]*", "", s, flags=re.S)
s = re.sub(re.escape(JS_) + ".*?" + re.escape(JE) + r"\n[ ]*", "", s, flags=re.S)

# --- 1. the two lists made from the article's prose (each item must still be named there) ---
added = ""
for sec in SECTIONS:
    if not sec.get("src"):
        continue
    cm = re.search(r"<h3>" + re.escape(sec["src"]) + r"</h3>\s*<p>(.*?)</p>", s, re.S)
    if not cm:
        die("the article's '%s' card not found" % sec["src"])
    prose = html.unescape(re.sub(r"<[^>]+>", "", cm.group(1))).lower().replace("’", "'")
    for k, t in sec["items"]:
        if t.lower().replace("’", "'") not in prose:
            die("'%s' no longer names %r" % (sec["src"], t))
    added += ('<h3>%s</h3>\n        <p class="rt-from">From &ldquo;%s&rdquo; below.</p>\n        <ul class="checklist">\n%s        </ul>\n        ' % (
        html.escape(sec["h"]), html.escape(sec["src"]),
        "".join("            <li>%s</li>\n" % html.escape(t, quote=False) for _, t in sec["items"])))
ferry_end = re.search(r'<h3>Ferry Packing Tips</h3>\s*<ul class="checklist"[^>]*>.*?</ul>\n[ ]*', s, re.S)
if not ferry_end:
    die("the ferry list not found")
s = s[:ferry_end.end()] + LS + "\n        " + added + LE + "\n        " + s[ferry_end.end():]

# --- 2. ids on every list (in page order, which must be the module's order) ---
uls = list(re.finditer(r'<ul class="checklist"(?: data-rtsec="[a-z]+")?>(.*?)</ul>', s, re.S))
if len(uls) != len(SECTIONS):
    die("the page has %d checklists, api/_cruise.js has %d" % (len(uls), len(SECTIONS)))
out, pos = [], 0
for sec, um in zip(SECTIONS, uls):
    body = um.group(1)
    lis = re.findall(r"<li(?: data-rt=\"[a-z]{2}\")?>(.*?)</li>", body, re.S)
    if len(lis) != len(sec["items"]):
        die("list '%s' has %d items on the page, %d in api/_cruise.js" % (sec["h"], len(lis), len(sec["items"])))
    for (k, t), li in zip(sec["items"], lis):
        if html.unescape(re.sub(r"\s+", " ", li).strip()) != t:
            die("item %s changed on the page: %r" % (k, li))
    it = iter(sec["items"])
    body = re.sub(r"<li(?: data-rt=\"[a-z]{2}\")?>", lambda _: '<li data-rt="%s">' % next(it)[0], body)
    out.append(s[pos:um.start()] + '<ul class="checklist" data-rtsec="%s">' % sec["k"] + body + "</ul>")
    pos = um.end()
s = "".join(out) + s[pos:]

OPT = {x["k"]: x["h"] for x in SECTIONS if x.get("opt")}
KEEP = keep(KS, KE, "psCruise", "cruise", "cruise_", "Tap an item when it is packed ✓ Your ticks stay on this phone.",
            "The whole list in your inbox, with your ticks and a link that opens it again. Taking a ferry too? Add its list.",
            "cruise-email-privacy", OPT)
KEEP = KEEP.replace("<style>", "<style>.rt-from{font-size:.86rem;color:#777;margin:-6px 0 4px}", 1)
JUMP = (JS_ + '<p style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">'
        'Packing for a cruise? <a href="#packing" style="color:#00C9A7;text-decoration:underline;">Tick off the packing list</a> '
        'in section 4: your ticks stay on this phone, and you can email or print it.</p>' + JE)
A, B = '<h2 id="seasickness">', '<h2 id="types">'
if s.count(A) != 1 or s.count(B) != 1:
    die("the section headings changed")
s = s.replace(A, KEEP + "\n        " + A, 1).replace(B, JUMP + "\n        " + B, 1)
open(PAGE, "w", encoding="utf-8").write(s)

p = open(PRIV, encoding="utf-8").read()
MARK = '<span id="cruise-email-privacy"></span>'
if MARK not in p:
    a = 'or our <span id="roadtrip-email-privacy"></span>road trip packing list to email you your list,'
    if p.count(a) != 1:
        die("privacy policy: the road trip list email sentence changed")
    p = p.replace(a, a + ' or our ' + MARK + 'cruise packing list to email you your list,')
    r = '<p id="roadtrip-ticks">'
    if p.count(r) != 1:
        die("privacy policy: the road trip ticks paragraph changed")
    p = p.replace(r, '<p id="cruise-ticks">The cruise packing list keeps your ticks and the add-on list you chose in your own browser on that device, not on our servers; the email is made from them only when you ask for one.</p>\n    ' + r, 1)
    open(PRIV, "w", encoding="utf-8").write(p)
print("w203: %d lists, %d items on /blog/ship-cruise-travel-tips" % (len(SECTIONS), len(ids)))
