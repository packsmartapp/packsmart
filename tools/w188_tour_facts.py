#!/usr/bin/env python3
"""w188: read the multi-day tour partner's destination pages for /tours and save two facts per card (12 Dec 2026, B207).

Owner, 12 Dec 2026: "any other information can be pulled from [the partner]?", then "yes build the two facts per card
on preview". For each card in w187 (GROUPS) this script reads the partner page the card links to and saves, in
tools/tour_facts.json, only what that page itself lists and what changes slowly:
  starts  - the cities under the page's "Best places to start" / "Where to start" / "Starting Points" section
            (the "Start from" entries, in the page's own order; airports are dropped), up to three
  styles  - the travel styles in its "Tailor Your Trip" / "Travel ... your way" / "See ... your way" section, the three
            with the most tours (ways of travelling such as "Fully Guided", "Small Group", "Coach / Bus" and "Custom"
            left out)
No ratings, prices, discounts, tour counts, operators or single tours: they belong to one tour and change daily
(D80, B206). A page without one of the sections gets nothing for it, and w187 falls back to its own sentence.

Network: run in a session that can reach www.tourradar.com (the cloud sandbox can). Re-run every three months
(tools/recheck_dates.json, "Tour facts on /tours"), look at what changed (it prints the differences), then run w187:
    python3 tools/w188_tour_facts.py && python3 tools/w187_tours_page.py
Stops without writing if a page cannot be read, so a half-read run never replaces the saved facts.
"""
import ast
import datetime
import html
import json
import os
import re
import sys
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "tools", "tour_facts.json")
BASE = "https://www.tourradar.com/"
NOT_STYLES = {"Fully Guided", "Partially Guided", "Self-Guided", "Coach / Bus", "Private / Personalized", "Small Group",
              "Group", "Custom"}
START_HEAD = re.compile(r"(Best places to start|Where to start|Planning Your .* Starting Points)")
STYLE_HEAD = re.compile(r"(Tailor Your Trip|Travel .* your way|See .* your way)")
STOP = re.compile(r"(Top Tour Operators|Best tour companies|.* tour companies|Popular .* Cruise|Where to start|"
                  r"Best places to start|Planning Your|Discover .* tours for every budget|Tours for Every Budget)")


def die(msg):
    print("w188: " + msg)
    sys.exit(1)


def cards():
    """(key, partner path) for every card, read from w187's GROUPS and SOLO without importing it."""
    src = open(os.path.join(ROOT, "tools", "w187_tours_page.py"), encoding="utf-8").read()
    groups = solo = None
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "GROUPS":
            groups = ast.literal_eval(node.value)
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "SOLO":
            solo = ast.literal_eval(node.value)
    if not groups or not solo:
        die("GROUPS or SOLO not found in w187")
    return [(c[0], c[2]) for _, _, cs in groups for c in cs] + [(solo[0], solo[2])]


def lines(page):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", page, flags=re.S)
    t = html.unescape(re.sub(r"<[^>]+>", "\n", t))
    return [x.strip() for x in t.split("\n") if x.strip()]


def facts(page):
    L = lines(page)
    starts = []
    heads = [i for i, x in enumerate(L) if START_HEAD.match(x)]
    if heads:
        i = heads[-1]
        for j in range(i + 1, min(i + 80, len(L) - 1)):
            if j > i + 1 and STOP.match(L[j]):
                break
            if L[j] == "Start from":
                c = L[j + 1]
                if "Airport" not in c and "International" not in c and c not in starts:
                    starts.append(c)
    styles = []
    heads = [i for i, x in enumerate(L) if STYLE_HEAD.match(x)]
    if heads:
        seg = L[heads[-1] + 1:heads[-1] + 80]
        for k in range(len(seg) - 1):
            if STOP.match(seg[k]):
                break
            m = re.fullmatch(r"([\d,]+) tours", seg[k + 1])
            m2 = re.fullmatch(r"(.+?) \(([\d,]+)\)", seg[k])
            if m:
                styles.append((seg[k], int(m.group(1).replace(",", ""))))
            elif m2:
                styles.append((m2.group(1), int(m2.group(2).replace(",", ""))))
    seen, top = set(), []
    for name, _ in sorted(styles, key=lambda x: -x[1]):
        if name not in NOT_STYLES and name not in seen:
            seen.add(name)
            top.append(name)
    return starts[:3], top[:3]


def fetch(path):
    req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0 (compatible; site-check)"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode("utf-8", "ignore")
        except Exception as e:  # noqa: BLE001
            if attempt == 2:
                die("could not read %s (%s); nothing written" % (path, e))
            time.sleep(2 + attempt * 3)


def main():
    old = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {}
    new = {"_about": "Written by tools/w188_tour_facts.py from the partner's own destination pages; read by w187. "
                     "Only the start cities and the top travel styles each page lists.",
           "checked": datetime.date.today().isoformat(), "cards": {}}
    for key, path in cards():
        starts, styles = facts(fetch(path))
        new["cards"][key] = {"path": path, "starts": starts, "styles": styles}
        print("w188: %-12s starts %s | styles %s" % (key, ", ".join(starts) or "-", ", ".join(styles) or "-"))
        time.sleep(1)
    for key, v in new["cards"].items():
        o = old.get("cards", {}).get(key)
        if o and (o["starts"] != v["starts"] or o["styles"] != v["styles"]):
            print("w188: changed %s: %s / %s -> %s / %s" % (key, o["starts"], o["styles"], v["starts"], v["styles"]))
    json.dump(new, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(OUT, "a", encoding="utf-8").write("\n")
    print("w188: wrote tools/tour_facts.json (checked %s)" % new["checked"])


if __name__ == "__main__":
    main()
