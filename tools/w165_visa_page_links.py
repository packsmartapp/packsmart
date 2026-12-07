#!/usr/bin/env python3
"""
w165: links into /blog/do-i-need-a-visa-for-japan from the pages that mention the visa (7 Dec 2026, B122 follow-up,
owner: "what next" after the visa page went live). Own links only (D59), marker "ps-visapage-link" (idempotent).

  - Narita and Haneda airport guides: one sentence after the layover line "leaving the airport means entering Japan"
    (that line is w54's), ?src=art_narita / art_haneda.
  - Japan 7-day itinerary: its FAQ "Do I need a visa for Japan?" said "70+ countries"; now MOFA's 74 countries and
    regions and their day limits (from api/_visa.js and docs/research/japan-visa-sources.md), with a link in the visible
    answer, ?src=art_japan. Its "Last updated" date is not moved (a fix of one answer, not a check of the page).
  - Japan itinerary for 10 and 14 days: a "Visa" item in "Before you go" (w141 writes the same item, so a regeneration
    keeps it), ?src=art_itin14.
The trip checklist's Japan visa task links the page from api/_checklist.js ("g"), and Packy's fixed visa answers from
api/_visa.js (visaAnswer).

Run after w164 and w54/w141, before w97 and w72:  python3 tools/w165_visa_page_links.py
"""
import os, sys

BLOG = os.path.join(os.getcwd(), "public", "blog")
MARK = "ps-visapage-link"
PAGE = "/blog/do-i-need-a-visa-for-japan"
A = '<a href="%s?src=%%s" style="color:#00C9A7;text-decoration:underline;">%%s</a>' % PAGE


def line(src):
    return ('<p class="%s" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
            'font-size:0.92rem;margin:16px 0;">Not sure about your passport? %s checks it against the official list of '
            '74 visa-free countries and regions.</p>' % (MARK, A % (src, "Do I need a visa for Japan?")))


OLD_FAQ = ("Citizens of 70+ countries (US, UK, Canada, Australia, most EU nations) can enter visa-free for up to 90 days. "
           "Other nationalities need a tourist visa in advance &mdash; apply through the Japanese embassy or consulate.")
OLD_LD = ("Citizens of 70+ countries (including the US, UK, Canada, Australia, and most EU nations) can enter Japan visa-free "
          "for up to 90 days for tourism. Other nationalities need a visa in advance — apply through the Japanese embassy or consulate.")
NEW_LD = ("It depends on your passport. Japan's Ministry of Foreign Affairs lists 74 countries and regions, including the US, "
          "UK, Canada and Australia, whose citizens can visit for a short stay without a visa: up to 90 days for most, 30 days "
          "for Brunei and Qatar and 15 days for Indonesia and Thailand. Everyone else needs a visa from a Japanese embassy or "
          "consulate before travelling. Rules can change, so check before you book.")
NEW_FAQ = (NEW_LD + ' <span class="%s">Check your passport in our %s.</span>'
           % (MARK, A % ("art_japan", "Do I need a visa for Japan? guide")))
ITIN14 = ('<li class="%s"><strong>Visa:</strong> check your passport in our %s: 74 countries and regions need no visa '
          'for a short stay, everyone else applies before travelling.</li>\n'
          % (MARK, A % ("art_itin14", "Do I need a visa for Japan?")))

JOBS = [
    ("narita-airport-guide.html",
     "Check with your airline or the Japanese embassy before you book, and leave plenty of time to get back.",
     None, True),
    ("haneda-airport-guide.html",
     "(check with your airline or the Japanese embassy), and you should leave plenty of time to get back.",
     None, True),
    ("japan-7-day-itinerary-budget.html", OLD_FAQ, lambda a: NEW_FAQ, False),
    ("japan-itinerary-10-14-days.html", "<li><strong>Two big stations:</strong>", lambda a: ITIN14 + a, False),
]


def main():
    out = {}
    for fn, anchor, fix, after_p in JOBS:
        p = os.path.join(BLOG, fn)
        s = open(p, encoding="utf-8").read()
        if MARK in s:
            print("already linked: " + fn)
            continue
        if s.count(anchor) != 1:
            print("ABORT: anchor not found once in " + fn)
            sys.exit(1)
        if after_p:
            # a line box after the paragraph that holds the anchor
            i = s.index(anchor)
            j = s.index("</p>", i) + 4
            s = s[:j] + "\n" + line("art_" + fn.split("-")[0]) + s[j:]
        else:
            s = s.replace(anchor, fix(anchor))
            if fn.startswith("japan-7-day"):
                if s.count(OLD_LD) != 1:
                    print("ABORT: FAQ JSON-LD answer not found once in " + fn)
                    sys.exit(1)
                s = s.replace(OLD_LD, NEW_LD)
        out[p] = s
    for p, s in out.items():
        open(p, "w", encoding="utf-8").write(s)
        print("linked: " + os.path.basename(p))


if __name__ == "__main__":
    main()
