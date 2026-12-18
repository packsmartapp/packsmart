#!/usr/bin/env python3
"""
w227: the family packing list as a list you tick, print and email, on /blog/family-summer-vacation-packing-list
(18 Dec 2026, B387).

Why: Search Console (18 Sep to 17 Dec 2026) shows family packing searches ("family holiday packing list", "family
vacation checklist", "holiday checklist with kids", "week-long family vacation packing list") as the largest group of
searches outside Japan, the page itself around position 30. Like w202 (road trip) and w203 (cruise), this gives it a
tool built only from the article's own words:

  1. The article's lists by age (babies 0-2, kids 3-8, tweens and teens 9-17) become tick-off lists; each age group is
     an add-on the reader switches on (one "+ Add to my list" button on the group's first list; ticking an item adds
     its group). Each item keeps its bold name and its tip; the email lists the bold names.
  2. "Everyone in the family": the "Universal Family Packing" table's items as a list right after the table (this
     script fails if the table no longer names one), always in the list.
  3. Ticks and age groups are saved in the browser (localStorage psFamily); each list shows "x of y packed".
  4. A "Keep your list" box after that list: the total, the age groups, "Email me my list" (api/email-chat.js kind
     'family', D58, 3 an hour per address, no partner links, no trip-tips question) and Print.
  5. A jump line before "Packing Strategy for Family Trips".

  The data:  api/_family.js (SECTIONS), shared with the email; the age lists' bold names must match it, in order.
             The CSS, script and keep box come from tools/tick_list.py (shared with w202 and w203).
             No prices, no partner names, no new facts.
  Page:      the added list between <!-- ps-family-lists:start/end -->, data-rt ids on every item, the keep box and the
             jump line between markers (ps-family-keep, ps-family-jump); rebuilt on every run (idempotent).
             Also a sentence in the privacy policy (span id="family-email-privacy", p id="family-ticks").

Run after the page generators, before w64 and the other post-processors; then w69 (read times):
  python3 tools/w227_family_list.py
"""
import html
import json
import os
import re
import sys

from tick_list import keep

ROOT = os.getcwd()
PAGE = os.path.join(ROOT, "public", "blog", "family-summer-vacation-packing-list.html")
PRIV = os.path.join(ROOT, "public", "privacy-policy.html")
LS, LE = "<!-- ps-family-lists:start -->", "<!-- ps-family-lists:end -->"
KS, KE = "<!-- ps-family-keep:start -->", "<!-- ps-family-keep:end -->"
JS_, JE = "<!-- ps-family-jump:start -->", "<!-- ps-family-jump:end -->"
GROUPS = [("baby", "babies-toddlers-0-2", "young-children-3-8"),
          ("kids", "young-children-3-8", "tweens-teens-9-17"),
          ("teens", "tweens-teens-9-17", "universal-family-packing-what")]
OPT = {"baby": "Babies (0-2)", "kids": "Kids (3-8)", "teens": "Tweens and teens (9-17)"}


def die(m):
    sys.exit("w227 aborted, nothing written: " + m)


def norm(t):
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("’", "'").strip()


src = open(os.path.join(ROOT, "api", "_family.js"), encoding="utf-8").read()
m = re.search(r"export const SECTIONS = (\[.*?\]);\s*$", src, re.S | re.M)
if not m:
    die("api/_family.js: SECTIONS not found")
SECTIONS = json.loads(m.group(1))
ids = [k for sec in SECTIONS for k, _ in sec["items"]]
if len(set(ids)) != len(ids) or not all(re.fullmatch(r"[a-z]{2}", k) for k in ids):
    die("item ids must be unique two-letter ids")
if {x["k"] for x in SECTIONS if x.get("opt")} != set(OPT):
    die("the add-on sections in api/_family.js are not baby, kids and teens")

s = open(PAGE, encoding="utf-8").read()
for a, b in ((LS, LE), (KS, KE), (JS_, JE)):
    s = re.sub(re.escape(a) + ".*?" + re.escape(b) + r"\n[ ]*", "", s, flags=re.S)


def h2(i):
    tag = '<h2 id="%s"' % i
    if s.count(tag) != 1:
        die("heading %s not found once" % i)
    return s.index(tag)


# --- 1. the age lists: ids on every item, in the module's order ---
for k, a, b in GROUPS:
    secs = [x for x in SECTIONS if x["k"] == k]
    lo, hi = h2(a), h2(b)
    blk = s[lo:hi]
    uls = list(re.finditer(r'(<h3>(.*?)</h3>\s*)<ul(?: class="checklist" data-rtsec="[a-z]+")?>(.*?)</ul>', blk, re.S))
    if len(uls) != len(secs):
        die("%s: %d lists on the page, %d in api/_family.js" % (k, len(uls), len(secs)))
    out, pos = [], 0
    for sec, um in zip(secs, uls):
        if not sec["h"].endswith(": " + norm(um.group(2))):
            die("list heading %r is not %r" % (um.group(2), sec["h"]))
        lis = re.findall(r'<li(?: data-rt="[a-z]{2}")?><strong>(.*?)</strong>', um.group(3), re.S)
        if len(lis) != len(sec["items"]):
            die("'%s' has %d items on the page, %d in api/_family.js" % (sec["h"], len(lis), len(sec["items"])))
        for (_, t), li in zip(sec["items"], lis):
            if norm(li).rstrip(":").strip() != t:
                die("item changed on the page: %r (module: %r)" % (li, t))
        it = iter(sec["items"])
        body = re.sub(r'<li(?: data-rt="[a-z]{2}")?>', lambda _: '<li data-rt="%s">' % next(it)[0], um.group(3))
        out.append(blk[pos:um.start()] + um.group(1) + '<ul class="checklist" data-rtsec="%s">' % k + body + "</ul>")
        pos = um.end()
    s = s[:lo] + "".join(out) + blk[pos:] + s[hi:]

# --- 2. "Everyone in the family" from the table (each item must still be in it) ---
lo, hi = h2("universal-family-packing-what"), h2("summer-safety-tips-for")
table = s[lo:hi]
cells = [norm(c) for c in re.findall(r"<tr>\s*<td><strong>.*?</strong></td>\s*<td>(.*?)</td>", table, re.S)]
named = {t.strip() for c in cells for t in c.split(", ")}
allsec = [x for x in SECTIONS if x["k"] == "all"]
if len(allsec) != 1:
    die("api/_family.js needs one 'all' section")
for _, t in allsec[0]["items"]:
    if t not in named:
        die("the table no longer names %r" % t)
end = re.search(r'</table></div>(?:<p class="ps-tscroll-hint"[^>]*>.*?</p>)?\n[ ]*', table, re.S)
if not end:
    die("the table's end not found")
LIST = (LS + '\n        <h3>' + html.escape(allsec[0]["h"]) + '</h3>\n        <p class="rt-from">From the table above.</p>\n'
        '        <ul class="checklist" data-rtsec="all">\n'
        + "".join('            <li data-rt="%s">%s</li>\n' % (k, html.escape(t, quote=False)) for k, t in allsec[0]["items"])
        + '        </ul>\n        ' + LE + "\n        ")

# --- 3. the keep box (after that list) and the jump line ---
CSS = ('<style>.rt-from{font-size:.86rem;color:#777;margin:-6px 0 4px}'
       'ul.checklist[data-rtsec]{list-style:none;padding-left:0;margin-left:0;margin-bottom:1.5rem}'
       'ul.checklist[data-rtsec] li{position:relative;padding:.6rem 0 .6rem 2.2rem;border-bottom:1px solid #f0f0f0;margin:0}'
       'ul.checklist[data-rtsec] li::before{content:"";position:absolute;left:0;top:.72rem;width:18px;height:18px;border:2px solid #00C9A7;border-radius:4px;background:#fff;box-sizing:border-box}'
       'ul.checklist[data-rtsec] li.done strong{color:#999}')
KEEP = keep(KS, KE, "psFamily", "family", "family_",
            "Tap an item when it is packed ✓ Add the ages you are packing for; your ticks stay on this phone.",
            "Your family's list in your inbox, with your ticks and a link that opens it again. Who are you packing for?",
            "family-email-privacy", OPT)
KEEP = KEEP.replace("<style>", CSS, 1)
JUMP = (JS_ + '<p style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">'
        'Packing for the family? <a href="#babies-toddlers-0-2" style="color:#00C9A7;text-decoration:underline;">Tick off the lists by age</a>: '
        'add the ages you are packing for, and your ticks stay on this phone. You can <a href="#keep" style="color:#00C9A7;text-decoration:underline;">email or print</a> your list.</p>' + JE)
s = s[:lo] + table[:end.end()] + LIST + KEEP + "\n        " + table[end.end():] + s[hi:]
A = '<h2 id="packing-strategy-for-family">'
if s.count(A) != 1:
    die("the 'Packing Strategy' heading changed")
s = s.replace(A, JUMP + "\n        " + A, 1)
open(PAGE, "w", encoding="utf-8").write(s)

# --- 4. the privacy policy ---
p = open(PRIV, encoding="utf-8").read()
MARK = '<span id="family-email-privacy"></span>'
if MARK not in p:
    a = 'or our <span id="cruise-email-privacy"></span>cruise packing list to email you your list,'
    if p.count(a) != 1:
        die("privacy policy: the cruise list email sentence changed")
    p = p.replace(a, a + ' or our ' + MARK + 'family packing list to email you your list,')
    r = '<p id="cruise-ticks">'
    if p.count(r) != 1:
        die("privacy policy: the cruise ticks paragraph changed")
    p = p.replace(r, '<p id="family-ticks">The family packing list keeps your ticks and the age groups you chose in your own browser on that device, not on our servers; the email is made from them only when you ask for one.</p>\n    ' + r, 1)
    open(PRIV, "w", encoding="utf-8").write(p)
print("w227: %d lists, %d items on /blog/family-summer-vacation-packing-list" % (len(SECTIONS), len(ids)))
