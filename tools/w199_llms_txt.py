#!/usr/bin/env python3
"""w199: /llms.txt, a plain map of the site for AI tools (B280, 13 Dec 2026).

llms.txt (llmstxt.org) is a Markdown file at the site root: the site's name, a short summary, then sections of links
with one line each. AI search tools (ChatGPT, Perplexity, Claude, Copilot) may read it to find the right page; its
value is unproven, but it costs nothing and says plainly what each page is for.

Built from public/sitemap.xml, so every page in the sitemap is listed once: each page's own <title> (without
" | PackSmart") and meta description. Sections: the tools first (with our own one-line description, below), then the
Japan pages (any page with data-country="japan", split into airports and stations, planning, places), destination
guides and itineraries, packing lists and travel tips, booking pages, and About. Legal pages (privacy, terms, contact)
and web stories are left out. Only our own links (D59).

When to run: after any page is added to or removed from the sitemap, or a title or description changes; with
w195 to w198 at the end of the chain. Fails if a sitemap page is missing on disk or has no title or description.
"""
import html
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")
SITE = "https://www.packsmartapp.com"

TOOLS = [
    ("/japan-budget", "Japan trip cost calculator",
     "Add up a Japan trip from official prices with their checked dates: airport trains, city transport, rail passes, "
     "sights and the departure tax, plus your own hotel and flight figures."),
    ("/blog/do-i-need-a-visa-for-japan", "Japan visa check",
     "Pick a passport and a country of residence and get the answer from Japan's Ministry of Foreign Affairs list "
     "(74 visa-exempt countries and regions), with how many days and the conditions."),
    ("/blog/japan-cherry-blossoms-2027", "Cherry blossom tracker, 2027",
     "Bloom dates for 12 cities from the Japan Meteorological Agency's own pages, with the 14-city table of averages "
     "and the 2026 dates."),
    ("/pocket-guides", "Pocket Guides for Japan's stations and airports and Thailand's airports",
     "21 one-page guides (Narita, Haneda, Kansai, Tokyo, Shinjuku, Kyoto, Osaka and more, plus Thailand's Suvarnabhumi, "
     "Don Mueang, Phuket and Chiang Mai airports): exits, platforms, lockers, cash and help. No app; they work offline once added to the Home Screen."),
    ("/blog/international-travel-checklist", "Trip checklist with dates",
     "Enter your travel dates and get the tasks in order, for Japan, the United Kingdom, the USA or somewhere else."),
    ("/blog/winter-travel-packing-list", "Winter packing list builder",
     "Answer three questions (how cold, how many nights, snow or not) and get a packing list for a winter trip."),
]

ABOUT = ["/", "/japan", "/blog", "/about", "/how-we-check", "/affiliate-disclosure"]
SKIP = {"/contact", "/privacy-policy", "/terms"}
BOOKING = {"/flights", "/hotels", "/tours", "/activities", "/travel-essentials"}
JP_PLAN = ("japan-itinerary", "japan-7-day", "japan-travel-packing-guide", "cost-of-living", "japan-etiquette",
           "japan-onsen-guide", "japan-travel-medical-insurance", "do-i-need-a-visa", "japan-cherry-blossoms",
           "visit-japan-web", "japan-tax-refund")


def page_file(path):
    if path == "/":
        return os.path.join(ROOT, "index.html")
    return os.path.join(ROOT, path.lstrip("/") + ".html")


def info(path):
    f = page_file(path)
    assert os.path.exists(f), "sitemap page missing on disk: " + path
    s = open(f, encoding="utf-8").read()
    head = s.partition("</head>")[0]
    t = re.search(r"<title>(.*?)</title>", head, re.S)
    d = re.search(r'<meta name="description" content="([^"]*)"', head)
    assert t and d and d.group(1).strip(), "no title or description: " + path
    title = html.unescape(t.group(1)).strip()
    title = re.sub(r"\s*\|\s*PackSmart( Blog)?\s*$", "", title)
    return title, html.unescape(d.group(1)).strip(), 'data-country="japan"' in s


def line(path, title, desc):
    return "- [%s](%s%s): %s" % (title, SITE, path, desc)


def main():
    sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    paths = [u.replace(SITE, "") or "/" for u in re.findall(r"<loc>([^<]+)</loc>", sm)]
    tool_paths = {p for p, _, _ in TOOLS}
    sec = {k: [] for k in ("air", "plan", "place", "dest", "tips", "book", "about")}
    for p in paths:
        if p in SKIP or p.startswith("/web-stories/") or p in tool_paths:
            continue
        title, desc, jp = info(p)
        slug = p.rsplit("/", 1)[-1]
        if p in ABOUT:
            sec["about"].append((ABOUT.index(p), line(p, title, desc)))
            continue
        if p in BOOKING:
            key = "book"
        elif jp and ("-airport-guide" in slug or "-station-guide" in slug):
            key = "air"
        elif jp and slug.startswith(JP_PLAN):
            key = "plan"
        elif jp:
            key = "place"
        elif slug.endswith("-travel-packing-guide") or "-itinerary-" in slug or slug == "costa-rica-packing-list":
            key = "dest"
        else:
            key = "tips"
        sec[key].append((title.lower(), line(p, title, desc)))
    for p in tool_paths:
        info(p)  # the tool pages must exist too

    out = ["# PackSmart", "",
           "> Travel preparation for a global audience: packing lists, country guides with visa and entry rules, "
           "itineraries, and Japan in depth (airports, stations, day trips, a trip cost calculator, a visa check and "
           "offline Pocket Guides). No sign-up. PackSmart earns from partner links, which are labelled.", "",
           "For Japan, transit and entry facts come from official sources only (operators, airports, the Japan "
           "Meteorological Agency, Japan's Ministry of Foreign Affairs), each named with the date it was checked; see "
           "How we check facts. Any fare in a Japan article is an official one, with its operator and date.", "",
           "## Tools", ""]
    out += [line(p, t, d) for p, t, d in TOOLS]
    for key, head in (("air", "Japan: airports and stations"), ("plan", "Japan: planning"),
                      ("place", "Japan: places and day trips"), ("dest", "Destination guides and itineraries"),
                      ("tips", "Packing lists and travel tips"), ("book", "Booking (partner links)"),
                      ("about", "About PackSmart")):
        out += ["", "## " + head, ""] + [l for _, l in sorted(sec[key])]
    text = "\n".join(out) + "\n"
    dest = os.path.join(ROOT, "llms.txt")
    old = open(dest, encoding="utf-8").read() if os.path.exists(dest) else ""
    if old != text:
        open(dest, "w", encoding="utf-8").write(text)
    n = sum(len(v) for v in sec.values()) + len(TOOLS)
    print("w199: llms.txt %s, %d pages" % ("written" if old != text else "unchanged", n))


if __name__ == "__main__":
    main()
