#!/usr/bin/env python3
"""w245: stock phrases out of the older guides (B406, 19 Dec 2026).

The outside site review (19 Dec 2026) counted about 97 cliché hits in the older destination and packing guides
("vibrant", "whether you're", "must-visit", "paradise", "unforgettable"). Readers and search engines read them as
template copy. This rewrites each one in plain words that say what the place or item is, keeping every fact.

Left alone on purpose: names (Surfers Paradise, Matterhorn Glacier Paradise), quoted official words (Fukuoka City's
"Sparkling and vibrant", JR West's "breathtaking view"), a partner's tour name ("Hidden gem food tour"), "whether
you're on board or not" (plain meaning), and section ids such as `must-visit-cities-regions` (links and w172 use them).

Every pair replaces all its copies in the page (body, FAQ JSON-LD, the text copies in scripts). Idempotent: a pair
whose old text is gone and new text is present is skipped; it fails if neither is there. `--check` fails if a page
in `public/` or `public/blog/` still has one of the phrases outside the allowed uses. Run it last, with w196 and
w244 (a page generator that writes the old text back is caught by the check).
"""
import glob
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public", "blog")

FIX = {
    "australia-travel-packing-guide.html": [
        ("Must-visit:", "Top sights:"),
        ("Watch the red rock glow. Unforgettable at dawn or dusk", "Watch the red rock change colour at dawn or dusk"),
        ("vibrant cities like Sydney and Melbourne", "big cities like Sydney and Melbourne"),
        ("everything you need for an unforgettable Australian adventure.", "everything else you need before you fly."),
    ],
    "bali-10-day-itinerary-mid-range.html": [
        ("Bali is a vegetarian paradise.", "Bali is easy for vegetarians."),
        ("the golden light over the palm trees is breathtaking.", "the golden light falls over the palm trees."),
        ("Canggu has a vibrant bar scene.", "Canggu has a lively bar scene."),
        ("snorkeling spots with vibrant coral and tropical fish.", "snorkeling spots, with coral and tropical fish."),
    ],
    "bali-travel-packing-guide.html": [
        ("Whether you're planning a honeymoon in Ubud, a surf trip to Canggu, or a family holiday in Nusa Dua, this guide covers",
         "For a honeymoon in Ubud, a surf trip to Canggu or a family holiday in Nusa Dua, this guide covers"),
        ("Ubud is practically a vegan paradise", "Ubud has many vegan cafes"),
    ],
    "beach-vacation-packing-list.html": [
        ("can turn paradise into frustration.", "can spoil the trip."),
        ("Whether you're heading to the Caribbean, Southeast Asia, Mediterranean, or any coastal destination, you'll find",
         "For the Caribbean, Southeast Asia, the Mediterranean or any other coast, you'll find"),
    ],
    "best-summer-travel-destinations-india-2027.html": [
        ("Switzerland (Alpine Paradise)", "Switzerland (Alpine lakes and peaks)"),
        ("Canadian Rockies (Mountain Paradise)", "Canadian Rockies (National parks and lakes)"),
    ],
    "budget-travel-destinations-2026.html": [
        ("Kathmandu and Pokhara are vibrant, affordable cities", "Kathmandu and Pokhara are busy, affordable cities"),
        ("Tbilisi is a vibrant capital with", "Tbilisi is a lively capital with"),
        ("make for an unforgettable trip.", "fill a trip easily."),
        ("and vibrant indigenous markets", "and indigenous markets"),
    ],
    "costa-rica-packing-list.html": [
        ("Whether you're exploring Arenal's volcanic landscapes,", "Exploring Arenal's volcanic landscapes,"),
    ],
    "dubai-travel-packing-guide.html": [
        ("Pack smart, dress smart, and get ready for an unforgettable trip! &#x2728;", "Pack smart, dress smart, and enjoy the trip."),
    ],
    "family-travel-tips-with-kids.html": [
        ("Nature paradise for active families.", "Lots of nature for active families."),
    ],
    "female-solo-travel-guide.html": [
        ("Slovenia: Hidden Gem Europe", "Slovenia: Quieter Europe"),
    ],
    "first-time-flying.html": [
        ("Whether you're heading to your first vacation, a study abroad program, or a business trip, this guide walks you",
         "For a first holiday, a study abroad programme or a business trip, this guide walks you"),
    ],
    "france-travel-packing-guide.html": [
        ("Markets vibrant with fresh produce", "Markets full of fresh produce"),
        ("(walkable, vibrant, good dining)", "(walkable, lively, good dining)"),
        ("Coastal paradise:", "On the coast:"),
        ("Vibrant port city:", "Busy port city:"),
    ],
    "germany-travel-packing-guide.html": [
        ("Berlin's vibrant street art scene reflects its creative culture", "Street art in Berlin"),
        ("(Sunday mornings) vibrant but crowded.", "(Sunday mornings) lively but crowded."),
    ],
    "greece-travel-packing-guide.html": [
        ("Hot and crowded, but vibrant! Temperatures", "Hot and crowded, but lively. Temperatures"),
    ],
    "honeymoon-packing-list.html": [
        ("Whether you're heading to the turquoise waters of the Maldives, the lush temples of Bali, the romantic streets of Europe, or any dream destination, this guide covers",
         "For the Maldives, Bali, a city break in Europe or anywhere else, this guide covers"),
    ],
    "international-travel-checklist.html": [
        ("nothing slips through the cracks, whether you're heading to Europe, Asia, or anywhere else on the globe.",
         "nothing slips through the cracks, for Europe, Asia or anywhere else."),
    ],
    "italy-7-day-itinerary-mid-range.html": [
        ("Rome, Hidden Gems &amp; Neighbourhood Walks", "Rome, Quieter Corners &amp; Neighbourhood Walks"),
        ("Rome &mdash; Hidden Gems &amp; Neighbourhood Walks", "Rome &mdash; Quieter Corners &amp; Neighbourhood Walks"),
        ("2,000 years old and still breathtaking", "2,000 years old"),
        ("Brunelleschi&rsquo;s dome is unforgettable &mdash; you walk", "Brunelleschi&rsquo;s dome is worth it &mdash; you walk"),
    ],
    "japan-7-day-itinerary-budget.html": [
        ("Japan's street food paradise and neon wonderland", "street food stalls under the neon signs"),
    ],
    "japan-travel-packing-guide.html": [
        ("Osaka (Food Lover's Paradise, Casual Vibes)", "Osaka (Street Food, Casual Dress)"),
        ("Casual, vibrant clothing fits the vibe perfectly.", "Casual, colourful clothes fit in."),
        ("brings festivals and vibrant energy but", "brings festivals but"),
    ],
    "maldives-travel-packing-guide.html": [
        ("the crystal-clear water, vibrant marine life, and absolute tranquility will make it the best trip of your life.",
         "the clear water, the reef fish and the quiet are what people come for."),
    ],
    "mexico-7-day-itinerary-mid-range.html": [
        ("Add ancient pyramids, vibrant colonial cities,", "Add ancient pyramids, colonial cities,"),
        ("surrounded by jungle, is unforgettable.", "surrounded by jungle, is a highlight."),
    ],
    "mexico-travel-packing-guide.html": [
        ("lowest prices, vibrant Mexican culture", "lowest prices, local festivals and daily life"),
        ('alt="Vibrant hand-painted Mexican sugar skulls"', 'alt="Hand-painted Mexican sugar skulls"'),
        ("Mexico's vibrant culture rewards those who engage respectfully", "Mexican sugar skulls, made for Day of the Dead"),
    ],
    "minimalist-packing-guide.html": [
        ("Whether you're backpacking Southeast Asia for months or taking a two-week European city tour, you'll learn",
         "From months backpacking Southeast Asia to a two-week European city tour, you'll learn"),
    ],
    "new-zealand-travel-packing-guide.html": [
        ("Must-Visit Cities &amp; Regions", "Cities &amp; Regions"),
        ("Must-Visit Cities & Regions", "Cities & Regions"),
    ],
    "portugal-travel-packing-guide.html": [
        ("Belém (walkable, vibrant)", "Belém (walkable, lively)"),
    ],
    "road-trip-packing-checklist.html": [
        ("Whether you're planning a weekend getaway, a cross-country adventure, or a scenic coastal drive, this is the only road trip packing checklist you'll ever need.",
         "For a weekend getaway, a cross-country drive or a coastal road, this checklist covers what to bring."),
    ],
    "ship-cruise-travel-tips.html": [
        ("Whether you're on a massive ocean liner, a cosy river boat, or a simple island ferry, travelling by water",
         "On a big ocean liner, a small river boat or an island ferry, travelling by water"),
    ],
    "singapore-travel-packing-guide.html": [
        ("Singapore's vibrant Chinatown &mdash;", "Singapore's Chinatown &mdash;"),
    ],
    "solo-travel-tips-beginners.html": [
        ("A solo traveller's paradise.", "Easy for solo travellers."),
    ],
    "south-korea-travel-packing-guide.html": [
        ("Autumn offers vibrant foliage and crisp weather.", "Autumn brings red and gold leaves and crisp weather."),
        ("Whether you're following K-drama filming locations, eating Korean BBQ until 3 AM, exploring ancient temples, or catching snow in winter, South Korea delivers unforgettable memories.",
         "K-drama filming locations, Korean BBQ until 3 AM, old temples and winter snow: South Korea has all of them."),
    ],
    "spain-10-day-itinerary-mid-range.html": [
        ("Barcelona, Hidden Gems &amp; Food Tour", "Barcelona, Quieter Corners &amp; Food Tour"),
        ("Barcelona &mdash; Hidden Gems &amp; Food Tour", "Barcelona &mdash; Quieter Corners &amp; Food Tour"),
        ("is one of Spain&rsquo;s most unforgettable experiences.", "is one of the best evenings in Spain."),
    ],
    "summer-vacation-packing-list.html": [
        ("Summer vacations conjure images of sunlit beaches, vibrant cities, and outdoor adventures.",
         "Summer trips mean beaches, cities and time outdoors."),
        ("Whether you're traveling to Mediterranean coasts, tropical islands, or desert destinations, you'll find",
         "For the Mediterranean, tropical islands or the desert, you'll find"),
    ],
    "switzerland-travel-packing-guide.html": [
        ("Interlaken is hiking paradise.", "Interlaken is a base for many hikes."),
        ("No cars allowed, hiking paradise, skiing in winter", "No cars allowed, hiking in summer, skiing in winter"),
    ],
    "thailand-7-day-itinerary-mid-range.html": [
        ("is a bucket-list experience (book", "is a classic trip in itself (book"),
        ("is a bucket-list experience (about", "is a classic trip in itself (about"),
        ("Songkran water festival in April is unforgettable.", "The Songkran water festival is in April."),
    ],
    "thailand-travel-packing-guide.html": [
        ("Whether you're doing the classic Bangkok-Phuket-Krabi triangle or heading north to Chiang Mai's mountains, this guide has everything you need.",
         "For the classic Bangkok-Phuket-Krabi triangle or the mountains around Chiang Mai, this guide covers what you need."),
    ],
    "train-travel-tips-beginners.html": [
        ("Whether you're planning a scenic rail journey across Europe, a cross-country trip in India, or just your first long-distance train ride, this guide has everything you need.",
         "For a rail journey across Europe, a long trip in India or your first long-distance train ride, this guide covers what you need."),
    ],
    "travel-toiletries-checklist.html": [
        ("Whether you're a minimalist traveler packing one bag or taking a two-week vacation, you'll learn",
         "For one small bag or a two-week holiday, you'll learn"),
    ],
    "uk-travel-packing-guide.html": [
        ("Liverpool is vibrant, cultural, and waterfront-focused.", "Liverpool has museums, live music and a long waterfront."),
    ],
    "usa-travel-packing-guide.html": [
        ("Must-Visit:", "Top sights:"),
        ("Whether you're exploring iconic landmarks, road-tripping the national parks, or visiting family in America's tech hubs, this comprehensive guide covers",
         "For landmarks, a national parks road trip or a visit to family, this guide covers"),
        ("The USA is a diverse destination with vibrant communities from around the world.",
         "The USA is home to communities from all over the world."),
    ],
    "visa-free-countries-indian-passport.html": [
        ("surf beaches, and vibrant nightlife.", "surf beaches, and lively nightlife."),
    ],
    "weekend-trip-packing-list.html": [
        ("Whether you're headed to a beach getaway, city exploration, mountain hike, or nature retreat, this guide ensures you're packed",
         "For a beach weekend, a city break, a mountain hike or a nature retreat, this guide gets you packed"),
    ],
    "winter-travel-packing-list.html": [
        ("Whether you're heading to the Swiss Alps, Scandinavia, Canada, or any destination where temperatures drop significantly, you'll find",
         "For the Swiss Alps, Scandinavia, Canada or anywhere cold, you'll find"),
    ],
}

PAT = re.compile(r"vibrant|whether you're|must-visit|paradise|unforgettable|breathtaking|hidden gems?|bucket-list", re.I)
ALLOWED = re.compile(r"must-visit-cities-regions|Surfers Paradise|Glacier Paradise|Sparkling and vibrant|"
                     r"breathtaking view on the right|Hidden gem food tour|whether you're on board", re.I)


def main():
    changed = 0
    for name, pairs in FIX.items():
        p = os.path.join(ROOT, name)
        s = open(p, encoding="utf-8").read()
        orig = s
        for old, new in pairs:
            if old in s:
                s = s.replace(old, new)
            else:
                assert new in s, f"{name}: neither old nor new text found: {old[:60]}"
        if s != orig:
            open(p, "w", encoding="utf-8").write(s)
            changed += 1
    print(f"w245: {changed} page(s) changed, {len(FIX)} in the list")
    if "--check" in sys.argv:
        left = []
        base = os.path.dirname(ROOT)
        for f in sorted(glob.glob(os.path.join(base, "*.html")) + glob.glob(os.path.join(base, "blog", "*.html"))):
            s = open(f, encoding="utf-8").read()
            for m in PAT.finditer(s):
                if not ALLOWED.search(s[max(0, m.start() - 30):m.end() + 30]):
                    left.append(f"{os.path.relpath(f, base)}: {s[max(0, m.start() - 40):m.end() + 20]!r}")
        assert not left, "stock phrases left:\n" + "\n".join(left)
        print("w245 check: no stock phrases left outside the allowed uses")


if __name__ == "__main__":
    main()
