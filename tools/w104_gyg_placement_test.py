#!/usr/bin/env python3
"""
w104: a placement test for the tours and tickets links on three Japan pages (owner, 30 Nov 2026: do links and boxes
earn more in the first half of an article, and as links where the text names an activity?).

On each page it (1) moves the existing tours box, with its "Popular" row where there is one, up into the first half of
the article, after the utility sections (D51: utility first), and (2) adds one row of links where the text is about the
activity, each link its own campaign tag, so the partner's report shows whether the extra links earn. The links are
searches for what they name, in our own words with "(partner link)" (D47), rel="nofollow noopener sponsored".

  page                              box moved to before            new row after                    tags
  japan-travel-packing-guide        "Visa and Entry" (~17%)         the Food Guide intro              ps-test-japan-guide-1..3
  japan-7-day-itinerary-budget      "The Itinerary: Day by Day"    the end of the day-by-day plan     ps-test-japan-itinerary-1..3
  hiroshima-to-miyajima             "The Miyajima visitor tax"     the floating torii intro           ps-test-miyajima-1..2

The Shinjuku Station guide was left out: its tours box is about day trips and belongs in that section.
Read the result in the partner report by campaign tag after two to four weeks (owner).

Idempotent: a box already above its target heading is left where it is; the rows carry their own placement ids.
Asserting: aborts without writing if a box, a heading or an anchor is missing. Run after w93 and before w97 and w72
(both check every partner link):  python3 tools/w104_gyg_placement_test.py
"""
import html
import os
import re
import sys
from urllib.parse import quote

ROOT = os.getcwd()
BLOG = os.path.join(ROOT, "public", "blog")
PARTNER = "D7IXONS"


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


def row(pid, title, picks, cmp_base):
    links = " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("https://www.getyourguide.com/s/?q=%s&partner_id=%s&cmp=%s-%d" % (quote(q), PARTNER, cmp_base, n)), lab)
        for n, (lab, q) in enumerate(picks, 1))
    return ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="text-align:left;font-size:.92rem;margin:14px 0 20px;'
            'background:#f0faf7;border-left:3px solid #00C9A7;padding:10px 14px;border-radius:0 8px 8px 0;font-family:\'DM Sans\',sans-serif;">'
            '<strong style="color:#0f0f23;">%s</strong> (partner link): %s</p>') % (pid, title, links)


TESTS = [
    dict(page="japan-travel-packing-guide",
         box="gyg-japan", picks_row=None,
         before='<h2 id="visa-entry">',
         row_after='<h2 id="food-guide">Food Guide: Local Dining Experiences in Japan</h2>\n<p>Japanese food culture is integral to your travel experience. Understanding restaurant types, ordering customs, and local specialties enhances every meal.</p>\n',
         row=("gyg-japan-guide-test", "Eat with a local guide",
              [("Tokyo food tours", "tokyo food tour"), ("Osaka street food tours", "osaka street food tour"),
               ("Kyoto tea ceremonies", "kyoto tea ceremony")], "ps-test-japan-guide")),
    dict(page="japan-7-day-itinerary-budget",
         box="gyg-japan-itinerary", picks_row=None,
         before='<h2 id="itinerary">',
         row_before='<h2 id="full-budget">',
         row=("gyg-japan-itinerary-test", "Book the big days ahead",
              [("Mt Fuji day trips from Tokyo", "mt fuji day trip from tokyo"), ("Nara and Fushimi Inari tours", "nara fushimi inari tour"),
               ("Tokyo food tours", "tokyo food tour")], "ps-test-japan-itinerary")),
    dict(page="hiroshima-to-miyajima",
         box="gyg-hiroshima-to-miyajima", picks_row="gyg-hiroshima-to-miyajima-picks",
         before='<h2 id="visitor-tax">',
         row_after_h2='<h2 id="torii">',
         row=("gyg-miyajima-test", "See the torii with a guide",
              [("Floating torii boat cruises", "miyajima torii boat cruise"), ("Miyajima walking tours", "miyajima walking tour")],
              "ps-test-miyajima")),
]


def box_span(s, pid):
    m = re.search(r'<div class="ps-gyg" data-ps-placement="%s">' % re.escape(pid), s)
    if not m:
        die("tours box not found: " + pid)
    depth, i = 0, m.start()
    for t in re.finditer(r"<div\b|</div>", s[m.start():]):
        depth += 1 if t.group(0) != "</div>" else -1
        if depth == 0:
            return m.start(), m.start() + t.end()
    die("unbalanced tours box: " + pid)


changed = []
out = {}
for t in TESTS:
    path = os.path.join(BLOG, t["page"] + ".html")
    if not os.path.isfile(path):
        die("page missing: " + path)
    s = open(path, encoding="utf-8").read()
    orig = s
    # 1. move the box (and its "Popular" row) above the target heading, unless it already is
    a, b = box_span(s, t["box"])
    if t["picks_row"]:
        m = re.compile(r'\s*<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s".*?</p>' % re.escape(t["picks_row"]), re.S).match(s, b)
        if not m:
            die("picks row not right after the box: " + t["picks_row"])
        b = m.end()
    if s.count(t["before"]) != 1:
        die("target heading not found once on %s: %r" % (t["page"], t["before"]))
    if a > s.index(t["before"]):
        block = s[a:b].strip()
        s = s[:a] + s[b:]
        h = s.index(t["before"])
        s = s[:h] + block + "\n\n" + s[h:]
    # 2. the row of links where the text names the activity
    pid, title, picks, cmp_base = t["row"]
    if ('data-ps-placement="%s"' % pid) not in s:
        r = row(pid, title, picks, cmp_base) + "\n"
        if "row_after" in t:
            if s.count(t["row_after"]) != 1:
                die("row anchor not found once on %s" % t["page"])
            s = s.replace(t["row_after"], t["row_after"] + r, 1)
        elif "row_before" in t:
            if s.count(t["row_before"]) != 1:
                die("row anchor not found once on %s" % t["page"])
            i = s.index(t["row_before"])
            s = s[:i] + r + "\n" + s[i:]
        else:
            # after the first paragraph under the heading
            if s.count(t["row_after_h2"]) != 1:
                die("row heading not found once on %s" % t["page"])
            i = s.index(t["row_after_h2"])
            j = s.index("</p>", i) + 4
            s = s[:j] + "\n" + r + s[j:]
    for p2 in [t["box"], pid] + ([t["picks_row"]] if t["picks_row"] else []):
        if len(re.findall(r'(?<!\[)data-ps-placement="%s"' % re.escape(p2), s)) != 1:
            die("placement %s not on %s exactly once" % (p2, t["page"]))
    if s.index('data-ps-placement="%s"' % t["box"]) > s.index(t["before"]):
        die("box %s still below its target heading" % t["box"])
    if s != orig:
        out[path] = s
        changed.append(t["page"])

for p, s in out.items():
    open(p, "w", encoding="utf-8").write(s)
print("w104 done. %s" % ("changed: " + ", ".join(changed) if changed else "nothing to do (already applied)"))
