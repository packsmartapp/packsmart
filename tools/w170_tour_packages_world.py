#!/usr/bin/env python3
"""
w170: one guided multi-day tour line on the country guides and itineraries outside Japan (owner, 9 Dec 2026, D80, B138).

The same line as w168 (Japan), in the same green callout style: "Rather not book every train and hotel yourself?
Compare guided multi-day <Country> tours (partner link)". Some readers would rather book one package than plan piece by
piece; the tour partner pays on bookings with a 90-day cookie. One line per page, no photos (the partner's widget photos
show faces), no partner name in our words (D47), each page with its own utm_campaign so the partner's report shows which
pages earn. Read the campaigns after three to four weeks and drop the lines on pages that earn nothing.

Where the line goes (the place a reader decides how to travel):
  itineraries          before the h2 that follows "The Route: ..." (right after the route)
  country guides       before the first budget h2
  female solo guide    before the h2 that follows "Best Destinations ..." (solo travel groups page)

Destinations were checked on 9 Dec 2026: each URL returned 200 and the page title named that country's tours. The UK guide
links the partner's England page (no UK or Great Britain page), the Bali pages its Bali page (/v/islands-bali), the solo
guide its solo travel groups page (/s/solo). Not on Dubai, Maldives, Singapore, Malaysia (short or resort stays) or the
minimalist packing guide.

Idempotent (marker ps-tours-line; a line found away from its anchor is moved there); asserting: aborts without writing if
an anchor is missing or not unique.
Run after w168 and before w121, w97 and w72:  python3 tools/w170_tour_packages_world.py
"""
import os
import re
import sys

ROOT = os.getcwd()
BLOG = os.path.join(ROOT, "public", "blog")
TR = "https://www.tourradar.com/%s?utm_source=partner-traveller-1471305&amp;utm_medium=ambassador&amp;utm_campaign=%s"

# slug, tag, partner path, link text, anchor kind (route | budget | after:<h2 text start>)
PAGES = [
    ("italy-7-day-itinerary-mid-range", "italy7", "d/italy", "Compare guided multi-day Italy tours", "route"),
    ("spain-10-day-itinerary-mid-range", "spain10", "d/spain", "Compare guided multi-day Spain tours", "route"),
    ("vietnam-10-day-itinerary-mid-range", "vietnam10", "d/vietnam", "Compare guided multi-day Vietnam tours", "route"),
    ("thailand-7-day-itinerary-mid-range", "thailand7", "d/thailand", "Compare guided multi-day Thailand tours", "route"),
    ("mexico-7-day-itinerary-mid-range", "mexico7", "d/mexico", "Compare guided multi-day Mexico tours", "route"),
    ("bali-10-day-itinerary-mid-range", "bali10", "v/islands-bali", "Compare guided multi-day Bali tours", "route"),
    ("italy-travel-packing-guide", "italy", "d/italy", "Compare guided multi-day Italy tours", "budget"),
    ("spain-travel-packing-guide", "spain", "d/spain", "Compare guided multi-day Spain tours", "budget"),
    ("greece-travel-packing-guide", "greece", "d/greece", "Compare guided multi-day Greece tours", "budget"),
    ("portugal-travel-packing-guide", "portugal", "d/portugal", "Compare guided multi-day Portugal tours", "budget"),
    ("france-travel-packing-guide", "france", "d/france", "Compare guided multi-day France tours", "budget"),
    ("switzerland-travel-packing-guide", "switzerland", "d/switzerland", "Compare guided multi-day Switzerland tours", "budget"),
    ("germany-travel-packing-guide", "germany", "d/germany", "Compare guided multi-day Germany tours", "budget"),
    ("uk-travel-packing-guide", "uk", "d/england", "Compare guided multi-day England tours", "budget"),
    ("mexico-travel-packing-guide", "mexico", "d/mexico", "Compare guided multi-day Mexico tours", "budget"),
    ("usa-travel-packing-guide", "usa", "d/usa", "Compare guided multi-day USA tours", "budget"),
    ("canada-travel-packing-guide", "canada", "d/canada", "Compare guided multi-day Canada tours", "budget"),
    ("australia-travel-packing-guide", "australia", "d/australia", "Compare guided multi-day Australia tours", "budget"),
    ("new-zealand-travel-packing-guide", "nz", "d/new-zealand", "Compare guided multi-day New Zealand tours", "budget"),
    ("china-travel-packing-guide", "china", "d/china", "Compare guided multi-day China tours", "budget"),
    ("south-korea-travel-packing-guide", "korea", "d/south-korea", "Compare guided multi-day South Korea tours", "budget"),
    ("nepal-travel-packing-guide-from-india", "nepal-india", "d/nepal", "Compare guided multi-day Nepal tours", "budget"),
    ("sri-lanka-travel-packing-guide-from-india", "srilanka-india", "d/sri-lanka", "Compare guided multi-day Sri Lanka tours", "budget"),
    ("thailand-travel-packing-guide-from-india", "thailand-india", "d/thailand", "Compare guided multi-day Thailand tours", "budget"),
    ("vietnam-travel-packing-guide-from-india", "vietnam-india", "d/vietnam", "Compare guided multi-day Vietnam tours", "budget"),
    ("bali-travel-packing-guide-from-india", "bali-india", "v/islands-bali", "Compare guided multi-day Bali tours", "budget"),
    ("female-solo-travel-guide", "solo", "s/solo", "Compare small-group tours for solo travellers", "after:Best Destinations"),
]
LEAD = "Rather not book every train and hotel yourself?"
LEAD_SOLO = "Rather travel with a small group?"
TAIL = ": a set route you book once; check what each tour includes."

H2 = re.compile(r"<h2[^>]*>(.*?)</h2>", re.S)


def line(tag, path, text, lead):
    return ('<p class="ps-tours-line" data-ps-placement="tours-%s" style="background:#f0faf7;border-left:3px solid #00C9A7;'
            'padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;line-height:1.55;margin:20px 0;text-align:left;">'
            '%s <a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#00C9A7;text-decoration:underline;">'
            '%s</a> (partner link)%s</p>\n' % (tag, lead, TR % (path, "ps-%s-tours" % tag), text, TAIL))


def anchor_pos(s, kind, rel):
    heads = [(m.start(), re.sub(r"<[^>]+>", "", m.group(1)).strip()) for m in H2.finditer(s)]
    if kind == "route":
        hits = [i for i, (_, t) in enumerate(heads) if t.startswith("The Route")]
    elif kind == "budget":
        hits = [i for i, (_, t) in enumerate(heads) if "budget" in t.lower()][:1]
        if hits:
            return heads[hits[0]][0]
        sys.exit("w170: %s: no budget heading, nothing written" % rel)
    else:
        start = kind.split(":", 1)[1]
        hits = [i for i, (_, t) in enumerate(heads) if t.startswith(start)]
    if len(hits) != 1 or hits[0] + 1 >= len(heads):
        sys.exit("w170: %s: anchor for %r found %d times, nothing written" % (rel, kind, len(hits)))
    return heads[hits[0] + 1][0]


out, done = {}, []
for slug, tag, path, text, kind in PAGES:
    rel = slug + ".html"
    fp = os.path.join(BLOG, rel)
    s = open(fp, encoding="utf-8").read()
    mark = '<p class="ps-tours-line" data-ps-placement="tours-%s"' % tag
    new = line(tag, path, text, LEAD_SOLO if tag == "solo" else LEAD)
    orig = s
    if mark in s:
        a = s.index(mark)
        b = s.index("</p>\n", a) + 5
        j = s.rindex("\n", 0, a) + 1
        a = j if s[j:a].strip() == "" else a   # take the line's own indent with it
        s = s[:a] + s[b:]
    i = anchor_pos(s, kind, rel)
    j = s.rindex("\n", 0, i) + 1
    while j > 1:   # a comment line that labels the next section stays with it ("<!-- eSIM callout -->")
        k = s.rindex("\n", 0, j - 1) + 1
        prev = s[k:j].strip()
        if not (prev.startswith("<!--") and prev.endswith("-->")):
            break
        j = k
    if j <= s.rindex("\n", 0, i):
        i = j + len(s[j:i]) - len(s[j:i].lstrip(" "))
    indent = s[j:i] if s[j:i].strip() == "" else ""
    s = s[:j] + indent + new + s[j:] if indent else s[:i] + new + s[i:]
    if s == orig:
        done.append(rel)
        continue
    out[fp] = s

for fp, s in out.items():
    open(fp, "w", encoding="utf-8").write(s)
print("w170: added or moved %d, already there %d" % (len(out), len(done)))
