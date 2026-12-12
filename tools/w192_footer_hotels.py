"""w192: the footer's "Flights & Hotels" link becomes two links, "Flights" (/flights) and "Hotels" (/hotels), on every
page (12 Dec 2026, B232, owner: "yes, split the footer link"). Hotels have their own page since B229 (w191), and
/flights has no hotel box since B231.

Pages copy their footer from each other (about.html, the generators' templates), so this runs over every
public/*.html and public/blog/*.html. Idempotent; fails if a "Flights & Hotels" footer link is left.
Run after any generator that writes a footer from an older page.
"""
import glob
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SWAPS = [
    ('<a href="/flights">Flights & Hotels</a>', '<a href="/flights">Flights</a><a href="/hotels">Hotels</a>'),
    ('<a href="/flights">Flights &amp; Hotels</a>', '<a href="/flights">Flights</a><a href="/hotels">Hotels</a>'),
    ('<a href="flights.html">Flights & Hotels</a>', '<a href="/flights">Flights</a><a href="/hotels">Hotels</a>'),
]


def main():
    files = glob.glob(os.path.join(ROOT, "public", "*.html")) + glob.glob(os.path.join(ROOT, "public", "blog", "*.html"))
    changed, left = 0, []
    for f in sorted(files):
        s = open(f, encoding="utf-8").read()
        t = s
        for a, b in SWAPS:
            t = t.replace(a, b)
        if t != s:
            open(f, "w", encoding="utf-8").write(t)
            changed += 1
        if "Flights & Hotels</a>" in t or "Flights &amp; Hotels</a>" in t:
            left.append(os.path.relpath(f, ROOT))
    print("w192 done. %d page(s) changed." % changed)
    if left:
        print("w192: a Flights & Hotels link is left on: " + ", ".join(left))
        sys.exit(1)


if __name__ == "__main__":
    main()
