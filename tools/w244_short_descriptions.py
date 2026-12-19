#!/usr/bin/env python3
"""w244: shorter meta descriptions (B405, 19 Dec 2026).

The outside site review (19 Dec 2026) found 32 indexable pages whose <meta name="description"> is over 160 characters
(BLOG_STYLE_GUIDE: 160 max); search results cut them at about 155 to 160. This sets the content of that one tag on
each page in DESCS. og:description, twitter:description and the JSON-LD keep their wording.

Rules: the page's own facts only (nothing the page does not cover), no prices, no hype ("ultimate", "proven"),
at most 155 characters.

When to run: last in the chain, with w196 (page generators write the long description back). A new page with a
description over 160 characters gets an entry here. Idempotent. Fails if a page is missing, does not have exactly
one description tag, or an entry is over 155; `--check` also lists any indexable page still over 160.
"""
import glob
import html
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")
MAX, LIMIT = 155, 160

DESCS = {
    "about.html": "PackSmart helps you plan and pack for your trip: packing lists, visa info, destination guides, Pocket Guides for Japan, and Packy, our travel helper.",
    "affiliate-disclosure.html": "How PackSmart earns money: the travel partners we link to, how affiliate links work, and what it means for you. Partners do not influence our guides.",
    "blog/bali-10-day-itinerary-mid-range.html": "A 10-day mid-range Bali itinerary: Ubud, Seminyak, Uluwatu and Nusa Penida, day by day, with costs, transport tips, where to stay and what to eat.",
    "blog/bali-travel-packing-guide.html": "Bali travel guide 2026: visa on arrival and e-VOA, the arrival card and tourist levy, temple dress code, weather by season and what to pack.",
    "blog/budget-travel-destinations-2026.html": "15 budget travel destinations for 2026, from Southeast Asia to Eastern Europe, with daily costs, tips and what to pack for each.",
    "blog/carry-on-packing-list.html": "A carry-on only packing list for 2026: clothes, toiletries and tech in one bag for trips up to 2 weeks, plus an airline cabin-bag check.",
    "blog/europe-travel-packing-list.html": "A Europe packing list for every season: what to pack for Paris, Rome, Barcelona, London and beyond, from clothes and documents to electronics.",
    "blog/family-travel-tips-with-kids.html": "Practical tips for travelling with babies, toddlers and older kids: packing, flights, road trips, family-friendly stays and keeping children entertained.",
    "blog/female-solo-travel-guide.html": "Female solo travel guide 2026: safety tips, destinations like Japan, Portugal, Iceland and New Zealand, packing, where to stay and budget tips.",
    "blog/first-time-flying.html": "Nervous about your first flight? From booking to landing: airport steps, security, what to pack, what to expect on board and how to stay calm.",
    "blog/honeymoon-packing-list.html": "A honeymoon packing list for couples: romantic essentials, outfits, documents and tips by destination, so you pack once and enjoy the trip.",
    "blog/italy-7-day-itinerary-mid-range.html": "A 7-day mid-range Italy itinerary by train: Rome, Florence and Venice, day by day, with costs, where to stay and how to skip the queues.",
    "blog/mexico-7-day-itinerary-mid-range.html": "A 7-day Mexico itinerary for first-timers: Mexico City, Oaxaca and Tulum, day by day, with estimated costs and where to stay.",
    "blog/minimalist-packing-guide.html": "Minimalist packing and one-bag travel: capsule wardrobes, packing cubes, multi-use items and how to travel with just a backpack.",
    "blog/road-trip-packing-checklist.html": "Road trip packing checklist 2026: car essentials, safety gear, comfort items, snacks and tech, with tips for solo trips, couples and families.",
    "blog/schengen-visa-guide-for-indians.html": "Schengen visa guide for Indian passport holders: the steps, document checklist, fees, timelines and the common reasons for refusal.",
    "blog/ship-cruise-travel-tips.html": "First cruise or ferry trip? Booking, packing, seasickness, choosing a cabin, port days and ferry travel, with a packing list you can tick off.",
    "blog/solo-travel-tips-beginners.html": "First solo trip? Safety, budgeting, packing, making friends, choosing where to go and getting past the nerves: a beginner's guide.",
    "blog/spain-10-day-itinerary-mid-range.html": "A 10-day mid-range Spain itinerary: Barcelona, Madrid, Seville and Granada, day by day, with costs, where to stay, what to eat and train tips.",
    "blog/summer-vacation-packing-list.html": "Summer travel checklist: 50 essentials for beach, mountain and city trips, what to skip, and the 8 items most travellers forget.",
    "blog/train-travel-tips-beginners.html": "First train trip? Booking tickets, what to pack, choosing a seat, finding your way in stations, overnight trains and the mistakes to avoid.",
    "blog/travel-insurance-guide.html": "Travel insurance guide 2026: types of cover, how to choose a plan, costs by trip length and region, what is and is not covered, and making a claim.",
    "blog/travel-toiletries-checklist.html": "Travel toiletries checklist: TSA liquid rules, what is allowed, solid alternatives, lists for men and women, and skincare essentials.",
    "blog/uk-travel-packing-guide.html": "UK travel guide 2026: the ETA and visa rules by nationality, best time to visit, what to pack by season, London, Edinburgh and Manchester, and a budget.",
    "blog/vietnam-travel-packing-guide.html": "Vietnam travel guide 2026: the e-visa and 45-day visa-free list, weather by region, what to pack from Hanoi to Ho Chi Minh City, and street food tips.",
    "blog/visa-free-countries-indian-passport.html": "Visa-free and visa-on-arrival countries for Indian passport holders in 2026, with the stay allowed, entry requirements and tips for each.",
    "blog/visit-japan-web-guide.html": "How to use Visit Japan Web, Japan's official arrival site: what to have ready, each step, the QR code at immigration and customs, and no-signal tips.",
    "blog/weekend-trip-packing-list.html": "Weekend packing list for 2 to 3 day trips: what to pack for beach, city, mountain and nature weekends, all in a weekender bag or carry-on.",
    "how-we-check.html": "How PackSmart checks its Japan facts: official sources only (JNTO, the weather agency, the foreign ministry, operators, airports), each dated.",
    "japan-budget.html": "Work out what your Japan trip costs: airport trains, city transport, taxis, rail passes and the departure tax at official prices, plus your own hotel.",
    "south-korea-k-eta-arrival-card.html": "K-ETA or arrival card for South Korea? Who is exempt to 2027, the official K-ETA steps, the arrival card while the online site is down, and fake sites.",
    "tours.html": "Rather book one trip than plan every train and hotel? Compare guided multi-day tours for Japan, Europe, Asia, the Americas and Oceania.",
}

PAT = re.compile(r'(<meta name="description" content=")([^"]*)(")')


def esc(s):
    return html.escape(s, quote=True).replace("&#x27;", "'")


def main():
    bad = [k for k, v in DESCS.items() if len(v) > MAX]
    assert not bad, f"over {MAX}: {bad}"
    changed = 0
    for rel, desc in DESCS.items():
        p = os.path.join(ROOT, rel)
        assert os.path.exists(p), rel
        s = open(p, encoding="utf-8").read()
        assert len(PAT.findall(s)) == 1, f"{rel}: not one description tag"
        new = PAT.sub(lambda m: m.group(1) + esc(desc) + m.group(3), s)
        if new != s:
            open(p, "w", encoding="utf-8").write(new)
            changed += 1
    print(f"w244: {changed} description(s) changed, {len(DESCS)} in the list")
    if "--check" in sys.argv:
        left = []
        for f in sorted(glob.glob(os.path.join(ROOT, "*.html")) + glob.glob(os.path.join(ROOT, "blog", "*.html"))):
            s = open(f, encoding="utf-8").read()
            if re.search(r"<meta[^>]+noindex", s):
                continue
            m = PAT.search(s)
            if m and len(html.unescape(m.group(2))) > LIMIT:
                left.append(os.path.relpath(f, ROOT))
        assert not left, f"still over {LIMIT}: {left}"
        print(f"w244 check: no indexable page has a description over {LIMIT}")


if __name__ == "__main__":
    main()
