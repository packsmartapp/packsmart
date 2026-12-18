#!/usr/bin/env python3
"""
w228: partner offers we can measure on the evergreen packing lists (B388, 18 Dec 2026, from the GA4 review).

GA4 (90 days, live host) showed the most-read general packing lists (weekend trip, carry-on, minimalist, summer,
family, toiletries) with engaged readers and not one partner view or click. Each of them had only a SafetyWing box
at the foot plus the old "Travel Essentials for Your Trip" grid, and that grid had no data-ps-placement, so the GA4
placement script never saw it. This script:

  1. tags every untagged "TRAVEL ESSENTIALS - AFFILIATE LINKS" grid on the site with
     data-ps-placement="essentials-<page>" (46 pages), so views and clicks show per page;
  2. puts one or two short lines in the text of five lists, where the text is about that need (an eSIM where it
     talks about phones, luggage storage after the carry-on section, an airport transfer for families), in the
     green callout style, "(partner link)", no partner name, no price (D47). The eSIM link is the generic one w121
     knows, so w121 gives it the page's Sub ID; the luggage and transfer links are the ones each page's grid
     already uses.

Idempotent (markers ps-list-<key>). Asserting: a missing anchor stops the run.
Run after the page generators (w201, w227) and before w121, w179, w97 and w72:  python3 -I tools/w228_list_partner_lines.py
"""
import glob
import os
import re
import sys

ROOT = os.getcwd()
P = 'style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;"'
A = 'target="_blank" rel="nofollow noopener sponsored" style="color:#00C9A7;text-decoration:underline;"'
ESIM = "https://airalo.tpo.lu/6NtdcKNP"
BAGS = "https://radicalstorage.tpx.li/w3878VAY"
RIDE = "https://tpx.li/qYFLwgZ8"

TEXT = {
    "esim": ("&#128241; Your phone does the maps, tickets and translating, so data matters more than one more gadget. "
             "A travel eSIM is set up before you fly and works when you land: "
             f'<a href="{ESIM}" {A}>compare travel eSIM plans</a> (partner link).'),
    "bags": ("&#129523; Checking out in the morning but leaving in the evening? "
             f'<a href="{BAGS}" {A}>Find luggage storage nearby</a> (partner link) and spend the last afternoon without your bag.'),
    "ride": ("&#128656; Landing with children and a week of bags? "
             f'<a href="{RIDE}" {A}>Book an airport transfer</a> (partner link) so your driver is waiting in arrivals.'),
}

# page -> [(key, id of the h2 the line goes before)]
LINES = {
    "weekend-trip-packing-list": [("esim", "packing-tips-to-avoid"), ("bags", "the-perfect-weekend-packing")],
    "carry-on-packing-list": [("esim", "documents"), ("bags", "mistakes")],
    "minimalist-packing-guide": [("esim", "strategic-packing-techniques")],
    "summer-vacation-packing-list": [("esim", "travel-size-toiletries")],
    "family-summer-vacation-packing-list": [("ride", "summer-safety-tips-for")],
}


def die(m):
    print("ABORT: " + m)
    sys.exit(1)


def slug(path):
    return os.path.splitext(os.path.basename(path))[0]


changed = 0
# 1. tag the grids
GRID = re.compile(r'(<!-- TRAVEL ESSENTIALS - AFFILIATE LINKS -->\s*<div) (style=)')
for f in sorted(glob.glob(os.path.join(ROOT, "public", "*.html")) + glob.glob(os.path.join(ROOT, "public", "blog", "*.html"))):
    s = open(f, encoding="utf-8").read()
    if "TRAVEL ESSENTIALS - AFFILIATE LINKS" not in s:
        continue
    if 'data-ps-placement="essentials-' in s:
        continue
    n = len(GRID.findall(s))
    if n != 1:
        die(f"{slug(f)}: {n} grids matched")
    s = GRID.sub(lambda m: f'{m.group(1)} data-ps-placement="essentials-{slug(f)}" {m.group(2)}', s)
    open(f, "w", encoding="utf-8").write(s)
    changed += 1
print(f"grids tagged: {changed}")

# 2. lines in the text
added = 0
for page, items in LINES.items():
    f = os.path.join(ROOT, "public", "blog", page + ".html")
    s = open(f, encoding="utf-8").read()
    for key, h2 in items:
        mark = f"<!--ps-list-{key}-->"
        if mark in s:
            continue
        m = list(re.finditer(rf'(\s*)<h2 id="{re.escape(h2)}"', s))
        if len(m) != 1:
            die(f"{page}: h2 #{h2} found {len(m)} times")
        place = f"{key}-{page}"
        block = f'\n{mark}<p data-ps-placement="{place}" {P}>{TEXT[key]}</p>\n'
        s = s[:m[0].start()] + block + s[m[0].start():]
        added += 1
    open(f, "w", encoding="utf-8").write(s)
print(f"lines added: {added}")
