#!/usr/bin/env python3
"""
w234: the Diwali article refreshed for 2027 (B397, owner: "Refresh for 2027", 19 Dec 2026). One-off: it turns
public/blog/diwali-2026-international-trips-from-india.html into diwali-2027-international-trips-from-india.html
(the old file is removed; vercel.json gets a 301 from the old address, w236 moves the links).

Facts:
  - Diwali (Deepavali) 2027: Friday 29 October 2027, from the Government of India's list of central government
    holidays for 2027 (DoPT O.M. F. No. 12/2/2023-JCA of 16 July 2026; docs/research/india-holidays-2027-sources.md)
  - each destination's visa line from that guide's "Travelling from India" section (checked 9-10 Dec 2026;
    Malaysia: a visa on MyVISA from 1 January 2027)
  - the rupee budgets and the "fares climb 30-60%" claim are gone (no prices in body copy; not sourced)

Idempotent: does nothing once the new file exists. Run:  python3 -I tools/w234_diwali_2027.py
"""
import os
import sys

ROOT = os.getcwd()
OLD = os.path.join(ROOT, "public/blog/diwali-2026-international-trips-from-india.html")
NEW = os.path.join(ROOT, "public/blog/diwali-2027-international-trips-from-india.html")

TITLE = "Diwali 2027 Trips Abroad: 9 Long-Weekend Escapes from India"
DESC = ("Diwali falls on Friday, 29 October 2027, a ready-made long weekend. 9 trips abroad from India, the visa rule "
        "for each, and when to book.")
P = '<p style="font-size:0.88rem;margin:4px 0;"><strong>Visa:</strong> '

EDITS = [
    ('<h4>Thailand from India 2026</h4><p>Visa, budget in INR, itinerary ideas and what to pack for Thailand.</p>',
     '<h4>Thailand Travel Guide</h4><p>Visa, arrival card and what to pack, with a Travelling from India section.</p>'),
    # head
    ('<title>Diwali 2026 Trips Abroad: 9 Long-Weekend Escapes from India</title>', '<title>%s</title>' % TITLE),
    ('content="Diwali falls on Sunday, Nov 8, 2026 — perfect for a long-weekend trip abroad. 9 best international '
     'destinations from India with visa status, budgets in INR, and booking timeline."', 'content="%s"' % DESC, 3),
    ('content="diwali 2026 trips, diwali long weekend trips abroad, diwali 2026 date,',
     'content="diwali 2027 trips, diwali long weekend trips abroad, diwali 2027 date,'),
    ('"Diwali 2026 Trips Abroad: 9 Long-Weekend Escapes from India"', '"%s"' % TITLE, 3),
    ('"description":"Nine international destinations from India for the Diwali 2026 long weekend — visa status for '
     'Indians, budgets in INR, and booking timeline.","datePublished":"2026-08-01","dateModified": "2026-11-15"',
     '"description":"Nine international destinations from India for the Diwali 2027 long weekend, with the visa rule '
     'for Indian passport holders and when to book.","datePublished":"2026-12-19","dateModified": "2026-12-19"'),
    ('"name": "Diwali 2026: 8 Long-Weekend Trips Abroad from India"',
     '"name": "Diwali 2027: 9 Long-Weekend Trips Abroad from India"'),
    ('Diwali%202026%20Trips%20Abroad%3A%208%20Long-Weekend', 'Diwali%202027%20Trips%20Abroad%3A%209%20Long-Weekend', 6),
    # hero
    ('<h1>Diwali 2026: 9 Long-Weekend Trips Abroad from India</h1>',
     '<h1>Diwali 2027: 9 Long-Weekend Trips Abroad from India</h1>'),
    ('<p class="meta">August 1, 2026 &middot; 5 min read</p>', '<p class="meta">December 19, 2026 &middot; 5 min read</p>'),
    ('<div class="meta">Last updated: November 2026</div>', '<div class="meta">Last updated: December 2026</div>'),
    # intro and leave maths
    ('<p>Diwali falls on <strong>Sunday, November 8, 2026</strong> — and with smart leave planning, that&rsquo;s a 4-6 '
     'day international escape. Add 2-3 days of leave around the weekend and you have enough time for Southeast Asia, '
     'the Gulf, or the islands. Flights around Diwali sell out early and prices climb from September, so this is the '
     'month to book. Here are the best-fit destinations for a Diwali long weekend from India — with visa status and '
     'realistic budgets.</p>',
     '<p>Diwali falls on <strong>Friday, 29 October 2027</strong> (Government of India, central government holidays '
     'for 2027), so the festival comes with its own long weekend. Add a few days of leave and you have time for '
     'Southeast Asia, the Gulf or the islands. Diwali week is one of the busiest of the year for flights out of India, '
     'so book early. Here are the best-fit destinations for a Diwali long weekend from India, with the visa rule for '
     'each.</p>'),
    ('<div class="tip-box"><strong>Leave math:</strong> Nov 7 (Sat) &rarr; Nov 8 (Diwali, Sun) &rarr; many offices '
     'also close for Govardhan Puja / Bhai Dooj early that week. Take Nov 9-13 off and you get a 9-day window for 4-5 '
     'leave days.</div>',
     '<div class="tip-box"><strong>Leave math:</strong> Fri 29 Oct (Diwali) &rarr; Sat 30 &rarr; Sun 31 is three days '
     'with no leave. Take Wed 27 and Thu 28 Oct off for five days, or Mon 1 to Fri 5 Nov off for ten days (29 Oct to '
     '7 Nov). Some states mark the festival a day earlier, on Naraka Chaturdashi (28 October), so check your '
     'employer&rsquo;s holiday list.</div>'),
    # Dubai
    ('Indian restaurants in full Diwali mode. November weather is finally perfect (28-32&deg;C). Great for families.',
     'Indian restaurants in full Diwali mode. Late October is the start of the cooler months. Great for families.'),
    (P + 'Pre-arranged e-visa via airlines, licensed agents or hotels, usually processed in two to four working days</p>',
     P + 'needed before you fly for most Indian passport holders: a tourist e-visa through a UAE airline, a licensed '
     'agent, a hotel or the official online services, usually processed in two to four working days (Visit Dubai, '
     'checked 10 December 2026)</p>'),
    # Thailand
    ('November opens the dry season. Bangkok + one island (or Krabi) fits a 5-day window well. Loy Krathong, the Thai '
     'lantern festival, lands in late November 2026 — just after Diwali.',
     'Bangkok plus one island (or Krabi) fits a 5-day window well, and the drier months are starting.'),
    (P + 'Check current entry rules — Thailand has run visa-free entry for Indians recently; confirm before booking</p>',
     P + 'not needed for up to 30 days of tourism (Royal Thai Embassy, New Delhi, checked 10 December 2026). File the '
     'free Thailand Digital Arrival Card online in the 3 days before you land</p>'),
    # Sri Lanka
    (P + 'a free 30-day tourist ETA for Indian nationals since 25 May 2026; apply online before you travel</p>',
     P + 'a free 30-day tourist ETA for Indian nationals since 25 May 2026; apply on eta.gov.lk before you travel '
     '(checked 10 December 2026)</p>'),
    # Nepal
    ('Indians can enter with just a voter ID or passport — no visa at all. Tihar, Nepal&rsquo;s own Diwali, is '
     'celebrated the same week: Kathmandu glows. November trekking weather is superb.',
     'Indians need no visa: a passport or an election card is enough (Aadhaar is not accepted). Tihar, Nepal&rsquo;s '
     'own Diwali, is celebrated the same week: Kathmandu glows. Autumn is the main trekking season.'),
    (P + 'No visa needed for Indian citizens</p>',
     P + 'not needed for Indian citizens; carry a passport or election card (Nepal Tourism Board, checked 10 December '
     '2026)</p>'),
    # Bali
    (P + 'Visa on arrival for Indians</p>',
     P + 'visa on arrival at Bali airport, or the e-VOA online before you fly; 30 days, extendable once. Fill in the '
     'All Indonesia arrival card and pay the Bali tourist levy before you land (checked 9 December 2026)</p>'),
    # Singapore
    (P + 'e-Visa via authorized agents, apply 2-4 weeks ahead</p>',
     P + 'needed, with no visa on arrival: apply through an agent authorised by the Singapore High Commission. ICA '
     'advises applying within 30 days before you arrive (checked 10 December 2026)</p>'),
    # Malaysia
    (P + 'Visa-free for Indians only until 31 December 2026. From 1 January 2027 the Immigration Department of Malaysia '
     'requires a visa before arrival, applied for on its MyVISA portal (checked 6 December 2026)</p>',
     P + 'needed: from 1 January 2027 the Immigration Department of Malaysia requires Indian nationals to get a visa '
     'before arrival, on its MyVISA portal; the visa-free entry ended on 31 December 2026. Everyone also files the '
     'free MDAC arrival card (checked 6 December 2026)</p>'),
    ('Kuala Lumpur&rsquo;s Brickfields (Little India) goes all out. Strong rupee value on food and hotels.',
     'Kuala Lumpur&rsquo;s Brickfields (Little India) goes all out. Good value on food and hotels.'),
    # Baku
    ('~4 hours direct from Delhi/Mumbai. November is chilly (pack a jacket) but crowd-free.',
     'about 4 hours from Delhi or Mumbai on a direct flight. Late October is cool (pack a jacket) and quiet.'),
    (P + 'e-Visa via official ASAN portal, ~3 working days</p>',
     P + 'the ASAN e-visa on evisa.gov.az before you fly, standard processing within three working days (checked 10 '
     'December 2026)</p>'),
    # Maldives
    ('November starts the dry season. Direct flights from Kochi/Bengaluru/Mumbai make a 4-day luxury escape possible.',
     'The drier months are about to start. Direct flights from several Indian cities make a 4-day escape possible.'),
    (P + 'Free visa on arrival for Indians</p>',
     P + 'the tourist visa is given on arrival, no application in India; fill in the free Traveller Declaration on '
     'IMUGA within 96 hours before you land (checked 10 December 2026)</p>'),
    # timeline
    ('<strong>August:</strong> lock flights — Diwali fares only go up from here. Book refundable hotels.<br>',
     '<strong>July or August:</strong> book flights; Diwali week is one of the busiest of the year. Book refundable '
     'hotels.<br>'),
    ('<strong>September:</strong> apply for visas that need lead time (Singapore, Dubai).',
     '<strong>September:</strong> apply for the visas you need (Dubai, Malaysia, Baku; Singapore within 30 days of '
     'arrival).'),
    ('<strong>October:</strong> book tours and activities before peak-week sellouts; download offline maps; sort '
     'forex.<br>\n<strong>Early November:</strong> pack',
     '<strong>Early October:</strong> book tours and activities before the festival week; download offline maps; sort '
     'forex; file any arrival card (Thailand, Bali, Malaysia, the Maldives) in the days before you fly.<br>\n'
     '<strong>Late October:</strong> pack'),
    # FAQ (visible)
    ('<details><summary>When is Diwali in 2026?</summary><p style="padding:12px 0;">Diwali (Lakshmi Puja) falls on '
     'Sunday, November 8, 2026. With the weekend and 2-3 days of leave, most travelers can build a 5-9 day trip window '
     'around it.</p></details>',
     '<details><summary>When is Diwali in 2027?</summary><p style="padding:12px 0;">Diwali (Deepavali) falls on Friday, '
     '29 October 2027, in the Government of India&rsquo;s list of central government holidays for 2027. Some states '
     'mark it a day earlier, on 28 October. With the weekend and 2 to 5 days of leave, you can build a 5 to 10 day '
     'trip around it.</p></details>'),
    ('fares typically climb 30-60% by mid-October.</p></details>',
     'fares usually rise as the festival gets closer.</p></details>'),
    ('Beyond India: Nepal (as Tihar), Sri Lanka, Malaysia, Singapore, Mauritius and Fiji all mark Deepavali as a '
     'public holiday,',
     'Beyond India: Nepal (as Tihar), Sri Lanka, Malaysia, Singapore, Mauritius and Fiji usually mark Deepavali as a '
     "public holiday (check each country's list for the year),", 2),
    ('<details><summary>What&#x27;s the cheapest international Diwali trip from India?</summary>', None),
]
# the FAQ answers with rupee figures, visible and JSON-LD
CHEAP_OLD = ("Nepal (₹25,000-45,000 for 4-5 days, no visa needed) and Sri Lanka (₹40,000-60,000 with quick ETA) are "
             "consistently the most affordable — both with genuine festive atmosphere during Diwali week.")
CHEAP_NEW = ("Nepal and Sri Lanka are usually the most affordable: short flights, no visa for Nepal and a free ETA for "
             "Sri Lanka, and both celebrate during Diwali week.")
LD = [
    ('"name": "When is Diwali in 2026?", "acceptedAnswer": {"@type": "Answer", "text": "Diwali (Lakshmi Puja) falls on '
     'Sunday, November 8, 2026. With the weekend and 2-3 days of leave, most travelers can build a 5-9 day trip window '
     'around it."}',
     '"name": "When is Diwali in 2027?", "acceptedAnswer": {"@type": "Answer", "text": "Diwali (Deepavali) falls on '
     'Friday, 29 October 2027, in the Government of India\'s list of central government holidays for 2027. Some states '
     'mark it a day earlier, on 28 October. With the weekend and 2 to 5 days of leave, you can build a 5 to 10 day '
     'trip around it."}'),
    ('fares typically climb 30-60% by mid-October."}', 'fares usually rise as the festival gets closer."}'),
]


def sub(t, old, new, n=1):
    c = t.count(old)
    assert c == n, ("w234", c, n, old[:80])
    return t.replace(old, new)


def main():
    if os.path.exists(NEW):
        print("w234: already done")
        return
    t = open(OLD, encoding="utf-8").read()
    for e in EDITS:
        if e[1] is None:
            continue
        t = sub(t, e[0], e[1], e[2] if len(e) > 2 else 1)
    t = sub(t, CHEAP_OLD, CHEAP_NEW, 2)
    for old, new in LD:
        t = sub(t, old, new)
    # the budget lines go
    import re
    t, n = re.subn(r'<p style="font-size:0\.88rem;margin:4px 0;"><strong>Budget for 4-5 days:</strong>[^<]*</p>\n', "", t)
    assert n == 9, n
    assert "₹" not in t and "&#8377;" not in t, "w234: a rupee figure is left"
    t = t.replace("diwali-2026-international-trips-from-india", "diwali-2027-international-trips-from-india")
    assert "2026-international" not in t
    left = [w for w in ("Diwali 2026", "November 8", "Nov 8") if w in t]
    assert not left, left
    open(NEW, "w", encoding="utf-8").write(t)
    os.remove(OLD)
    print("w234: wrote " + os.path.relpath(NEW, ROOT))


if __name__ == "__main__":
    sys.exit(main())
