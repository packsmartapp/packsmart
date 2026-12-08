#!/usr/bin/env python3
"""
sakura_reports.py: the 2027 cherry blossom reports for the hub's tracker (owner, 7 Dec 2026). Reads JMA's two live
pages (data.jma.go.jp/sakura/data/sakura_kaika.html for first bloom, sakura_mankai.html for full bloom; updated three
times a day from December to June) and writes each city's 2027 date into tools/sakura_2027.json, with today's date as
"checked". Only JMA's observed dates: no forecast (JMA has not forecast since 2010; D59: named, not linked).

Safety: for every city it also reads JMA's normal ("平年日") and checks it against ours; a mismatch or a missing city
aborts without writing (a changed page fails loudly). A date already recorded is never removed.

Then rebuild the hub (w73 and the chain after it; w167 puts the same tracker on the cherry blossom article) and push
after the owner's OK.
Run:  python3 -I tools/sakura_reports.py            (add --dry to print without writing)
"""
import datetime
import json
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "sakura_2027.json")
PAGES = {"first": "https://www.data.jma.go.jp/sakura/data/sakura_kaika.html",
         "full": "https://www.data.jma.go.jp/sakura/data/sakura_mankai.html"}


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


def md(cell):
    """' 3月24日' -> '03-24'; '' -> None."""
    m = re.search(r"(\d{1,2})月\s*(\d{1,2})日", cell)
    return "%02d-%02d" % (int(m.group(1)), int(m.group(2))) if m else None


def rows(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; site-update-script)"})
    s = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    if "2027年" not in s:
        die("%s does not show the 2027 season" % url)
    out = {}
    for tr in re.findall(r"<tr class='mtx'>(.*?)</tr>", s, flags=re.S):
        th = re.search(r"<th[^>]*>(.*?)</th>", tr, flags=re.S)
        tds = [re.sub(r"<[^>]+>", "", t).strip() for t in re.findall(r"<td[^>]*>(.*?)</td>", tr, flags=re.S)]
        if th and len(tds) >= 5:
            out[re.sub(r"\s+", "", th.group(1))] = {"obs": md(tds[0]), "normal": md(tds[2]), "last": md(tds[4])}
    return out


def main():
    dry = "--dry" in sys.argv
    d = json.load(open(DATA, encoding="utf-8"))
    changed = []
    for kind, url in PAGES.items():
        r = rows(url)
        for c in d["cities"]:
            row = r.get(c["jma"])
            if not row:
                die("%s missing on %s" % (c["jma"], url))
            if row["normal"] != c["normal_" + kind]:
                die("%s %s normal is %s on JMA, %s in our data" % (c["name"], kind, row["normal"], c["normal_" + kind]))
            key = kind + "_2027"
            if row["obs"] and row["obs"] != c[key]:
                if c[key]:
                    print("note: %s %s changed on JMA from %s to %s" % (c["name"], kind, c[key], row["obs"]))
                c[key] = row["obs"]
                changed.append("%s %s %s" % (c["name"], kind, row["obs"]))
    d["checked"] = datetime.date.today().isoformat()
    print("JMA read; new 2027 reports: %s" % (", ".join(changed) or "none"))
    if not dry:
        with open(DATA, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.write("\n")


if __name__ == "__main__":
    main()
