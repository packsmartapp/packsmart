#!/usr/bin/env python3
"""Re-check calendar for facts that expire (owner, 6 Dec 2026).

Builds docs/RECHECK.md, one dated list of what to re-check and when, from three sources:
  1. docs/research/**/*.md (since 16 Dec 2026 also the subfolders, e.g. docs/research/thailand/): each note's latest "read/checked/written <date>" + 91 days (D64's three months);
  2. public pages: the oldest "checked <date>" on each page + 91 days (fares (D64), JAPAN RAIL PASS prices (D65),
     Pocket Guide facts, dated table rows);
  3. tools/recheck_dates.json: facts with a fixed end or announcement date (promos, winter closures, 2027 dates),
     kept by hand; recurring items ("every_days") repeat from their "from" date.

Run any time; it only writes docs/RECHECK.md. A re-check moves a date only when the note or page is really re-read
and its date changed there, so the calendar follows the facts and never the other way round.

  python3 tools/recheck_calendar.py            rebuild docs/RECHECK.md
  python3 tools/recheck_calendar.py --due 14   also print what is overdue or due in the next 14 days (for the
                                               weekly reminder); prints nothing else
  python3 tools/recheck_calendar.py --today 2027-03-01   pretend today is that date (for checks)
"""
import glob
import json
import os
import re
import sys
from datetime import date, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "RECHECK.md")
EVERY = 91
MONTHS = {m: i + 1 for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"])}
DATE = r"(\d{1,2}) (Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?) (20\d\d)"
NOTE_RE = re.compile(r"\b(?:read|checked|written|started|re-checked|re-read|updated)(?: on)? " + DATE, re.I)
PAGE_RE = re.compile(r"\bchecked " + DATE, re.I)


def d_of(m):
    try:
        return date(int(m[2]), MONTHS[m[1][:3].lower()], int(m[0]))
    except (ValueError, KeyError):
        return None


def args():
    a = sys.argv[1:]
    due = int(a[a.index("--due") + 1]) if "--due" in a else None
    today = date.fromisoformat(a[a.index("--today") + 1]) if "--today" in a else date.today()
    return due, today


def entries(today):
    out = []
    # 1. research notes: the latest date the note says it was read
    for f in sorted(glob.glob(os.path.join(ROOT, "docs", "research", "**", "*.md"), recursive=True)):
        ds = [d for d in (d_of(m) for m in NOTE_RE.findall(open(f, encoding="utf-8").read())) if d and d <= today]
        if not ds:
            continue
        last = max(ds)
        rel = os.path.relpath(f, ROOT)
        out.append({"due": last + timedelta(days=EVERY), "kind": "note", "what": "Re-read the official sources in " + rel,
                    "where": rel, "how": "Last read " + last.strftime("%-d %b %Y") + ". Update facts and dates, then re-run the page's generator and " + ("w204 (Thailand's Packy notes)" if "/thailand/" in rel else "w74") + "."})
    # 2. pages: the oldest "checked" date on each page
    for f in sorted(glob.glob(os.path.join(ROOT, "public", "**", "*.html"), recursive=True)):
        ds = [d for d in (d_of(m) for m in PAGE_RE.findall(open(f, encoding="utf-8", errors="ignore").read())) if d and d <= today]
        if not ds:
            continue
        old = min(ds)
        rel = "/" + os.path.relpath(f, os.path.join(ROOT, "public")).replace(".html", "")
        out.append({"due": old + timedelta(days=EVERY), "kind": "page", "what": "Dated facts on " + rel,
                    "where": rel, "how": "Oldest 'checked' date " + old.strftime("%-d %b %Y") + " (" + str(len(ds)) + " dated facts). Fix in the generator that owns the page."})
    # 3. fixed and recurring dates kept by hand
    for it in json.load(open(os.path.join(ROOT, "tools", "recheck_dates.json"), encoding="utf-8"))["items"]:
        if "every_days" in it:
            d = date.fromisoformat(it["from"])
            while d + timedelta(days=it["every_days"]) <= today:
                d += timedelta(days=it["every_days"])
            due = d + timedelta(days=it["every_days"])
        else:
            due = date.fromisoformat(it["due"])
        out.append({"due": due, "kind": "date", "what": it["what"], "where": it["where"], "how": it["how"]})
    return sorted(out, key=lambda e: (e["due"], e["kind"], e["what"]))


def line(e):
    return "- **" + e["due"].strftime("%-d %b %Y") + "**, " + e["what"] + " (" + e["where"] + "). " + e["how"]


def main():
    due, today = args()
    es = entries(today)
    if due is not None:
        soon = [e for e in es if e["due"] <= today + timedelta(days=due)]
        for e in soon:
            print(("OVERDUE " if e["due"] < today else "") + line(e)[2:])
        if not soon:
            print("Nothing to re-check in the next " + str(due) + " days.")
        return
    groups = [("Overdue", lambda e: e["due"] < today),
              ("Next 30 days", lambda e: today <= e["due"] <= today + timedelta(days=30)),
              ("Later", lambda e: e["due"] > today + timedelta(days=30))]
    md = ["# Re-check calendar",
          "",
          "Built by `tools/recheck_calendar.py` on " + today.strftime("%-d %B %Y") + ". Do not edit by hand: re-run the script.",
          "",
          "What expires and when. Research notes and pages come due " + str(EVERY) + " days after their last read or oldest",
          "\"checked\" date (D64); fixed dates (promos, closures, 2027 announcements) come from `tools/recheck_dates.json`.",
          "A date moves only after a real re-check of that note or page. A weekly reminder lists what is due in the next 14 days.",
          ""]
    for title, test in groups:
        g = [e for e in es if test(e)]
        md.append("## " + title + " (" + str(len(g)) + ")")
        md.append("")
        md.extend(line(e) for e in g) if g else md.append("Nothing.")
        md.append("")
    open(OUT, "w", encoding="utf-8").write("\n".join(md))
    print("recheck: " + str(len(es)) + " entries, " + str(sum(1 for e in es if e["due"] < today)) + " overdue -> docs/RECHECK.md")


main()
