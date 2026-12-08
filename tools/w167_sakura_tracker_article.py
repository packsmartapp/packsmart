#!/usr/bin/env python3
"""
w167: the bloom tracker on the cherry blossom article (owner, 8 Dec 2026). The Japan hub's "Cherry blossoms 2027"
tracker (12 cities, JMA's usual first-to-full-bloom bars, the 2026 first bloom, 2027 reports as JMA posts them, and
"Where will they be blooming on my dates?") also goes on /blog/japan-cherry-blossoms-2027, where the ads land, right
under the "When they bloom: 14 cities" heading and above the table (the table stays: it has Kochi and Nara, and the
numbers). Markup, CSS and script come from tools/sakura_tracker.py, the same module w73 uses, and the data from
tools/sakura_2027.json; the address keeps the reader's other parameters (?src=ads_.., nat, res) and adds ?sk=..#when.

Between <!-- ps-sakura-tracker:start --> and <!-- ps-sakura-tracker:end -->, rebuilt on every run (idempotent). Shown
until 10 May 2027 like the hub's section; a run after that removes it. w69 leaves it out of the read time.

Run after w156 (which writes the article) and after tools/sakura_reports.py updates the data, then the rest of the
chain from w69:  python3 tools/w167_sakura_tracker_article.py
"""
import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sakura_tracker

PAGE = os.path.join(os.getcwd(), "public", "blog", "japan-cherry-blossoms-2027.html")
START, END = "<!-- ps-sakura-tracker:start -->", "<!-- ps-sakura-tracker:end -->"
ANCHOR = '<h2 id="when">When they bloom: 14 cities</h2>\n'
UNTIL = "2027-05-10"

# the article's own list and paragraph styles must not reach into the tracker's rows
EXTRA_CSS = (".ps-skt .jp-sk{margin:18px 0 22px}.ps-skt .jp-sk-list li{margin:0}.ps-skt .jp-sk-list li:before{content:none}"
             ".ps-skt .jp-sk p{margin:10px 0 0}.ps-skt .jp-sk-pick .jp-sk-res{margin:10px 0 0;font-size:.9rem;line-height:1.5}"
             ".ps-skt .jp-sk p.jp-sk-src{font-size:.76rem;line-height:1.5;color:#8a93a6}")


def die(msg):
    print("w167 aborted: " + msg)
    sys.exit(1)


s = open(PAGE, encoding="utf-8").read()
if s.count(START) > 1 or s.count(START) != s.count(END):
    die("markers are broken")
if START in s:
    i, j = s.index(START), s.index(END) + len(END) + 1
    s = s[:i] + s[j:]

if datetime.date.today().isoformat() <= UNTIL:
    if s.count(ANCHOR) != 1:
        die("the 'When they bloom' heading was not found once")
    block = (START + '\n<div class="ps-skt"><style>' + sakura_tracker.CSS.strip().replace("\n", "") + EXTRA_CSS + '</style>'
             + sakura_tracker.html("when") + '</div>' + sakura_tracker.SCRIPT("when") + '\n' + END + '\n')
    s = s.replace(ANCHOR, ANCHOR + block, 1)
    msg = "tracker added"
else:
    msg = "season over: tracker removed"

old = open(PAGE, encoding="utf-8").read()
if s != old:
    open(PAGE, "w", encoding="utf-8").write(s)
    print("w167: " + msg)
else:
    print("w167: unchanged")
