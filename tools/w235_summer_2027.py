#!/usr/bin/env python3
"""
w235: the summer-destinations article refreshed for 2027 (B397, owner: "Refresh for 2027", 19 Dec 2026). One-off:
it turns public/blog/best-summer-travel-destinations-india-2026.html into best-summer-travel-destinations-india-2027.html
(the old file is removed; vercel.json gets a 301 from the old address, w236 moves the links).

What changes:
  - 2027 in the title, headline and breadcrumb; dates 19 December 2026
  - the rupee flight fares, the euro budget line and the "Flight Cost (INR)" column go (no prices in body copy)
  - visa lines: Bali as the Bali guide's "Travelling from India" section says (VOA or e-VOA, 30 days, extendable once,
    All Indonesia card and the tourist levy, checked 9 Dec 2026); the table's wrong "Visa-free Schengen",
    "Visa-free UK" and "Visa on arrival (free)" fixed; no processing-time promises ("10-15 days", "6-8 weeks")
  - the garbled "Ladakh to Europe flights take 8-12 hours" sentence goes; the flight-cost FAQ becomes flight times
  - the named fare-alert sites go (our own /flights page instead)

Idempotent: does nothing once the new file exists. Run:  python3 -I tools/w235_summer_2027.py
"""
import os
import re
import sys

ROOT = os.getcwd()
OLD = os.path.join(ROOT, "public/blog/best-summer-travel-destinations-india-2026.html")
NEW = os.path.join(ROOT, "public/blog/best-summer-travel-destinations-india-2027.html")

H = "10 Best Summer Travel Destinations from India 2027: Beat the Heat"
DESC = ("Escape the 2027 Indian summer: Ladakh, Manali, Switzerland, Iceland, Scotland, Bali, New Zealand, the "
        "Canadian Rockies and more, with visas and what to pack.")
assert len(DESC) <= 160, len(DESC)
BALI = ("Indian passport holders can get the Visa on Arrival at Bali airport or apply ahead for the e-VOA; it is valid "
        "for 30 days and can be extended once. Fill in the All Indonesia arrival card and pay the Bali tourist levy "
        "before you land (checked 9 December 2026).")

EDITS = [
    ("<title>Best Summer Destinations from India 2026: Beat the Heat | PackSmart</title>",
     "<title>Best Summer Destinations from India 2027: Beat the Heat | PackSmart</title>"),
    ('content="Best summer travel destinations from India to escape the heat. Discover Ladakh, Manali, Switzerland, '
     'Santorini, Iceland, Bali, New Zealand, Scotland, Canadian Rockies. Flight costs, visas, weather, and what to pack."',
     'content="%s"' % DESC),
    ('content="Best summer travel destinations from India to escape the heat. Discover top destinations with flight '
     'costs, visa requirements, weather, and packing tips."', 'content="%s"' % DESC),
    ('content="Best summer travel destinations from India to escape the heat. Discover top cool-weather destinations '
     'with packing guides."', 'content="%s"' % DESC),
    ('"description": "Best summer travel destinations from India to escape the heat. Discover top destinations with '
     'flight costs, visa requirements, weather, and packing tips."', '"description": "%s"' % DESC),
    ("10 Best Summer Travel Destinations from India 2026: Beat the Heat", H, 4),
    ("10%20Best%20Summer%20Travel%20Destinations%20from%20India%202026%3A",
     "10%20Best%20Summer%20Travel%20Destinations%20from%20India%202027%3A", 6),
    ('"datePublished": "2026-03-13",\n        "dateModified": "2026-11-15"',
     '"datePublished": "2026-12-19",\n        "dateModified": "2026-12-19"'),
    ('"name": "Best Summer Destinations from India 2026"', '"name": "Best Summer Destinations from India 2027"'),
    ('<div class="meta">March 13, 2026 ·', '<div class="meta">December 19, 2026 ·'),
    ('<div class="meta">Last updated: November 2026</div>', '<div class="meta">Last updated: December 2026</div>'),
    # getting there, no fares
    ("<strong>Flight Cost from Delhi:</strong> ₹3,500-6,000 (Indigo, SpiceJet, Air India)",
     "<strong>Getting there:</strong> Fly from Delhi to Leh (about 1.5 hours), or go by road in summer"),
    ("<strong>Flight Cost from Delhi:</strong> ₹3,000-5,500 (1.5-hour flight) or 14-hour drive",
     "<strong>Getting there from Delhi:</strong> About a 1.5-hour flight to Kullu, or a 14-hour drive"),
    ("<strong>Flight Cost from Delhi:</strong> ₹2,500-4,500 or 5-hour drive",
     "<strong>Getting there from Delhi:</strong> About a 5-hour drive, or the toy train from Kalka"),
    ("<strong>Flight Cost from Kolkata:</strong> ₹2,500-4,500 or 6-hour drive",
     "<strong>Getting there:</strong> Fly to Bagdogra, then about 3 hours by road"),
    ("<strong>Flight Cost from Delhi:</strong> ₹20,000-35,000 (8-10 hours with 1 stop)",
     "<strong>Flight time from Delhi:</strong> 8-10 hours with 1 stop"),
    ("<strong>Flight Cost from Delhi:</strong> ₹25,000-40,000 (8-12 hours with 1-2 stops)",
     "<strong>Flight time from Delhi:</strong> 8-12 hours with 1-2 stops"),
    ("<strong>Flight Cost from Delhi:</strong> ₹20,000-32,000 (9-11 hours with 1 stop)",
     "<strong>Flight time from Delhi:</strong> 9-11 hours with 1 stop"),
    ("<strong>Flight Cost from Delhi:</strong> ₹8,000-15,000 (5-6 hours flight)",
     "<strong>Flight time from Delhi:</strong> Usually with one connection, via Kuala Lumpur, Singapore or Bangkok"),
    ("<strong>Flight Cost from Delhi:</strong> ₹30,000-45,000 (18-22 hours with 1-2 stops)",
     "<strong>Flight time from Delhi:</strong> 18-22 hours with 1-2 stops"),
    ("<strong>Flight Cost from Delhi:</strong> ₹25,000-40,000 (16-20 hours with 1 stop)",
     "<strong>Flight time from Delhi:</strong> 16-20 hours with 1 stop"),
    # visas
    ("Schengen visa required (apply 4-6 weeks prior, processing time 10-15 days)",
     "Indian passport holders need a Schengen visa (Switzerland is in the Schengen Area). Apply well ahead and check "
     "current rules."),
    ("<strong>Visa:</strong> Free 30-day visa on arrival for Indian passport holders",
     "<strong>Visa:</strong> " + BALI + ' See our <a href="/blog/bali-travel-packing-guide#from-india" '
     'style="color:#00C9A7;text-decoration:underline;">Bali guide</a>.'),
    ("<strong>Visa:</strong> Visitor visa required (apply 6-8 weeks prior)",
     "<strong>Visa:</strong> Indian passport holders need a New Zealand visitor visa. Apply well ahead and check "
     "current processing times on Immigration New Zealand's site."),
    ("Indian passport holders require Canadian visitor visa (apply 6-8 weeks prior)",
     "Indian passport holders need a Canadian visitor visa. Apply well ahead and check current processing times on "
     "the Government of Canada's site."),
    ("Switzerland is expensive. Budget €50-80 per meal, €100-150 per night for budget accommodations. Swiss rail passes "
     "offer good value for exploring multiple regions.",
     "Switzerland is one of Europe's most expensive countries, so set your budget before you book. A Swiss rail pass "
     "can help if you move between several regions."),
    # table
    ("Comparison Table: Flight Costs & Visa Requirements", "Comparison Table: Flight Times & Visa Requirements"),
    ("<td>Schengen (10-15 days)</td>", "<td>Schengen visa</td>"),
    ("<td>Visa-free Schengen</td>", "<td>Schengen visa</td>"),
    ("<td>Visa-free UK</td>", "<td>UK Standard Visitor visa</td>"),
    ("<td>Visa on arrival (free)</td>", "<td>Visa on arrival or e-VOA (paid)</td>"),
    ("<td>5-6 hours</td>", "<td>1 connection</td>"),
    ("<td>2-3 hours</td>", "<td>1.5 hours</td>"),
    ("<td>Direct/Drive</td>", "<td>Drive</td>", 2),
    # planning
    ("If traveling to Europe, apply for visas in February/March for May/June travel. Processing takes 10-15 days "
     "typically.",
     "If you are travelling to Europe in May or June, apply as early as the rules allow, as summer is the busy "
     "season for appointments. Check current processing times on the official visa site."),
    ("Sign up for flight alerts on Skyscanner or Google Flights 3-4 months before your desired travel dates. You'll "
     "catch price drops and can book when prices dip significantly.",
     'Start <a href="/flights" style="color:#00C9A7;text-decoration:underline;">comparing flights</a> 3-4 months '
     "before your travel dates, so you can book when fares dip."),
    # FAQ (visible and JSON-LD)
    (" For international travel, Ladakh to Europe flights take 8-12 hours.", "", 2),
    ("How much does it cost to fly from India to these summer destinations?",
     "How long are the flights from India to these summer destinations?", 2),
    ("Flight costs from India vary: Ladakh/Manali domestic flights ₹4,000-8,000; Southeast Asia (Bali) ₹8,000-15,000; "
     "Europe (Switzerland, Scotland) ₹20,000-35,000; Iceland ₹25,000-40,000; New Zealand ₹30,000-45,000; Canadian "
     "Rockies ₹25,000-40,000. Prices are lowest 6-8 weeks before travel. Book early May flights in March for best "
     "rates.",
     "From Delhi, Leh and Kullu are about 1.5 hours away. Bali usually takes one connection, via Kuala Lumpur, "
     "Singapore or Bangkok. Switzerland and Scotland take 8-11 hours with one stop, Iceland 8-12 hours with one or two, "
     "the Canadian Rockies 16-20 hours and New Zealand 18-22 hours. May and June are the busiest months, so compare "
     "fares a few months ahead.", 2),
    ("Bali (Indonesia) has a paid 30-day visa on arrival (check the current fee);",
     "Bali (Indonesia) has a paid 30-day visa on arrival or e-VOA, extendable once (check the current fee);", 2),
    ("Canada requires a visitor visa (apply 4-6 weeks prior); New Zealand requires a visitor visa (apply 6-8 weeks "
     "prior).", "Canada and New Zealand require a visitor visa (check current processing times).", 2),
]


def sub(t, old, new, n=1):
    c = t.count(old)
    assert c == n, ("w235", c, n, old[:90])
    return t.replace(old, new)


def main():
    if os.path.exists(NEW):
        print("w235: already done")
        return
    t = open(OLD, encoding="utf-8").read()
    for e in EDITS:
        t = sub(t, e[0], e[1], e[2] if len(e) > 2 else 1)
    t = sub(t, "                    <th>Flight Cost (INR)</th>\n", "")
    t, n = re.subn(r"\n\s*<td>₹[\d,\-]+</td>", "", t)
    assert n == 10, n
    assert "₹" not in t and "€" not in t and "&#8377;" not in t, "w235: a price is left"
    t = t.replace("best-summer-travel-destinations-india-2026", "best-summer-travel-destinations-india-2027")
    left = [w for w in ("India 2026", "10-15 days", "weeks prior", "Skyscanner", "Visa-free") if w in t]
    assert not left, left
    open(NEW, "w", encoding="utf-8").write(t)
    os.remove(OLD)
    print("w235: wrote " + os.path.relpath(NEW, ROOT))


if __name__ == "__main__":
    sys.exit(main())
