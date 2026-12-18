#!/usr/bin/env python3
"""
w168: one guided multi-day tour line on the Japan pages where people plan a whole trip (owner, 9 Dec 2026, D80).

Some readers would rather book one package than every train, hotel and ticket piece by piece. The tour partner pays on
first click with a 90-day cookie, so the line sits where planning starts: the hub's Plan section, the two itineraries,
the cherry blossom page and the two general Japan guides. Since 9 Dec 2026 (B139) a card from tools/tours_card.py (drawn bus icon, kicker, question, red button), not a line, no photos
(the partner's widget photos show faces), no partner name in our words (D47), "(partner link)".

  page                                   goes before                               utm_campaign
  japan (hub)                            <p class="jp-seas"> in the Plan section   ps-hub-tours  (one slim line since B371)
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

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tours_card  # noqa: E402

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
URL = ("https://www.tourradar.com/srp/d-japan?utm_source=partner-traveller-1471305"
       "&amp;utm_medium=ambassador&amp;utm_campaign={c}")
LEAD = {
    "default": "Rather not book every train and hotel yourself?",
    "sakura": "Rather not plan a spring trip piece by piece?",
}
KICKER = {"tours-itin7": "Tokyo &rarr; Kyoto &rarr; Osaka", "tours-sakura": "Cherry blossom season"}
PAGES = [
    ("japan.html", '<p class="jp-seas">', "ps-hub-tours", "tours-hub", "default"),
    ("blog/japan-7-day-itinerary-budget.html", '<h2 id="full-budget">', "ps-itin7-tours", "tours-itin7", "default"),
    ("blog/japan-itinerary-10-14-days.html", '<h2 id="jr-pass">', "ps-itin14-tours", "tours-itin14", "default"),
    ("blog/japan-cherry-blossoms-2027.html", '<h2 id="forecast">', "ps-sakura-tours", "tours-sakura", "sakura"),
    ("blog/japan-travel-packing-guide.html", '<h2 id="cultural-etiquette">', "ps-guide-tours", "tours-guide", "default"),
    ("blog/japan-travel-packing-guide-from-india.html", '<h2 id="pre-departure">', "ps-india-tours", "tours-india", "default"),
]


def slim(camp, place):
    """The hub's version (B371, 18 Dec 2026, owner: the hub is too long): one quiet line inside the Plan section,
    same link, campaign and placement; tours_card.span() finds it as the one-line <p> version."""
    return ('<p class="ps-tours-line" data-ps-placement="%s" style="text-align:center;font-size:.9rem;color:#5a6378;margin:14px auto 0;line-height:1.6;">'
            '&#x1F68C; Rather not book every train and hotel yourself? <a href="%s" target="_blank" rel="nofollow noopener sponsored" '
            'style="color:#0a8f78;font-weight:700;text-decoration:underline;">Compare guided multi-day Japan tours&nbsp;&rarr;</a> '
            '<small style="color:#777;">(partner link)</small> &middot; <a href="/tours?src=card_%s" style="color:#0a8f78;font-weight:700;">Other places</a></p>\n'
            % (place, URL.format(c=camp), place))


def line(camp, place, lead):
    if place == "tours-hub":
        return slim(camp, place)
    return tours_card.card(place, URL.format(c=camp), KICKER.get(place, "Japan"), LEAD[lead],
                           "Compare guided multi-day Japan tours: a set route you book once. Check what each tour includes.",
                           "Compare Japan tours")


out, done = {}, []
for rel, anchor, camp, place, lead in PAGES:
    path = os.path.join(PUB, rel)
    s = open(path, encoding="utf-8").read()
    new = line(camp, place, lead)
    sp = tours_card.span(s, place)   # the card, or the one-line version it replaces (B139)
    if sp:
        if s[sp[0]:sp[1]].strip() == new.strip() and anchor in s[sp[1]:].split("\n", 1)[0]:
            done.append(rel)
            continue
        s = s[:sp[0]] + s[sp[1]:]
    n = s.count(anchor)
    if n != 1:
        sys.exit("w168: %s: anchor %r found %d times, nothing written" % (rel, anchor, n))
    i = s.index(anchor)
    j = s.rindex("\n", 0, i) + 1
    indent = s[j:i] if s[j:i].strip() == "" else ""
    out[path] = s[:j] + indent + new + s[j:]

for path, s in out.items():
    open(path, "w", encoding="utf-8").write(s)
print("w168: added %d, already there %d" % (len(out), len(done)))
