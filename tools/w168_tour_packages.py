#!/usr/bin/env python3
"""
w168: one guided multi-day tour line on the Japan pages where people plan a whole trip (owner, 9 Dec 2026, D80).

Some readers would rather book one package than every train, hotel and ticket piece by piece. The tour partner pays on
first click with a 90-day cookie, so the line sits where planning starts: the hub's Plan section, the two itineraries,
the cherry blossom page and the two general Japan guides. One line in the green callout style, not a box, no photos
(the partner's widget photos show faces), no partner name in our words (D47), "(partner link)".

  page                                   goes before                               utm_campaign
  japan (hub)                            <p class="jp-seas"> in the Plan section   ps-hub-tours
  japan-7-day-itinerary-budget           <h2 id="full-budget">                     ps-itin7-tours
  japan-itinerary-10-14-days             <h2 id="jr-pass"> (after the routes)      ps-itin14-tours
  japan-cherry-blossoms-2027             <h2 id="forecast">                        ps-sakura-tours
                                         (end of the bloom dates, where readers decide; moved up from Sources, owner, 9 Dec;
                                         the 10/14-day and travel guide lines moved up the same day)
  japan-travel-packing-guide             <h2 id="cultural-etiquette"> (after cities) ps-guide-tours
  japan-travel-packing-guide-from-india  <h2 id="pre-departure">                   ps-india-tours

The link is the partner's Japan tour search with our ambassador tag (the same tag as the budget planner's tours line,
w86). No claim about what a tour includes: "a set route you book once; check what each tour includes".

Idempotent (marker ps-tours-line; a line found away from its anchor is moved there); asserting: aborts without writing if an anchor is missing or not unique.
Run after w120 and before w121, w97 and w72:  python3 tools/w168_tour_packages.py
"""
import os
import sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
URL = ("https://www.tourradar.com/srp/d-japan?utm_source=partner-traveller-1471305"
       "&amp;utm_medium=ambassador&amp;utm_campaign={c}")
LEAD = {
    "default": "Rather not book every train and hotel yourself?",
    "sakura": "Rather not plan a spring trip piece by piece?",
}
PAGES = [
    ("japan.html", '<p class="jp-seas">', "ps-hub-tours", "tours-hub", "default"),
    ("blog/japan-7-day-itinerary-budget.html", '<h2 id="full-budget">', "ps-itin7-tours", "tours-itin7", "default"),
    ("blog/japan-itinerary-10-14-days.html", '<h2 id="jr-pass">', "ps-itin14-tours", "tours-itin14", "default"),
    ("blog/japan-cherry-blossoms-2027.html", '<h2 id="forecast">', "ps-sakura-tours", "tours-sakura", "sakura"),
    ("blog/japan-travel-packing-guide.html", '<h2 id="cultural-etiquette">', "ps-guide-tours", "tours-guide", "default"),
    ("blog/japan-travel-packing-guide-from-india.html", '<h2 id="pre-departure">', "ps-india-tours", "tours-india", "default"),
]


def line(camp, place, lead):
    return ('<p class="ps-tours-line" data-ps-placement="%s" style="background:#f0faf7;border-left:3px solid #00C9A7;'
            'padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;line-height:1.55;margin:20px 0;text-align:left;">'
            '%s <a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#00C9A7;text-decoration:underline;">'
            'Compare guided multi-day Japan tours</a> (partner link): a set route you book once; check what each tour '
            'includes.</p>\n' % (place, LEAD[lead], URL.format(c=camp)))


out, done = {}, []
for rel, anchor, camp, place, lead in PAGES:
    path = os.path.join(PUB, rel)
    s = open(path, encoding="utf-8").read()
    mark = '<p class="ps-tours-line" data-ps-placement="%s"' % place
    if mark in s:
        a = s.index(mark)
        b = s.index("</p>\n", a) + 5
        if s[b:].lstrip(" ").startswith(anchor):
            done.append(rel)
            continue
        s = s[:a] + s[b:]
    n = s.count(anchor)
    if n != 1:
        sys.exit("w168: %s: anchor %r found %d times, nothing written" % (rel, anchor, n))
    i = s.index(anchor)
    j = s.rindex("\n", 0, i) + 1
    indent = s[j:i] if s[j:i].strip() == "" else ""
    out[path] = s[:i] + line(camp, place, lead) + indent + s[i:]

for path, s in out.items():
    open(path, "w", encoding="utf-8").write(s)
print("w168: added %d, already there %d" % (len(out), len(done)))
