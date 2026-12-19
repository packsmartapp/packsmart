#!/usr/bin/env python3
"""
w89: SafetyWing's unique campaign links on the articles chosen for SafetyWing's growth bonus (29 Nov 2026, owner).

SafetyWing asks that each featured article use its own campaign link, made in the Ambassador dashboard (Campaigns >
Create new campaign, named "Ambassador name - platform - content topic / URL - date"), so its referrals can be
counted on their own. This script swaps every SafetyWing link on each page in PAGES for that page's campaign link:
links to Nomad Insurance Complete get the Complete link, every other SafetyWing link (the home page or the Nomad
Insurance page) gets the Nomad Insurance link. The price widget keeps its affiliate ID; it carries no URL.

Links inside the trip checklist, visa check and winter list blocks (their ps-*:start/end markers) keep the
campaign their own script gives them (7 Dec 2026). Re-running is safe: a link that already has the page's campaign is left as it is. Run after w64 and w88:
python3 tools/w89_safetywing_campaign_links.py
Stops without writing if a page in PAGES has no SafetyWing link.
"""
import os, re, sys

ROOT = os.getcwd()
BASE = "referenceID=26492686&amp;campaign={c}&amp;utm_campaign={c}&amp;utm_source=26492686&amp;utm_medium=Ambassador"
NOMAD = "https://safetywing.com/nomad-insurance?" + BASE
COMPLETE = "https://explore.safetywing.com/nomad-insurance-complete?selectedPlan=NOMAD_INSURANCE_COMPLETE&amp;" + BASE
PAGES = {   # page -> campaign name, as created in the dashboard
    "france-travel-packing-guide": "ari---blog---france-travel-packing-guide---nov-2026",
    "germany-travel-packing-guide": "ari---blog---germany-travel-packing-guide---nov-2026",
    "japan-travel-packing-guide": "ari---blog---japan-travel-packing-guide---nov-2026",
    "japan-travel-medical-insurance": "ari---blog---japan-travel-medical-insurance---dec-2026",   # the SafetyWing article (w90)   # to see what the Japan guide sells (owner, 29 Nov)
}
# Every other Japan article and station or airport guide shares one campaign (owner created it 1 Dec 2026), so the
# dashboard shows what the Japan guides bring in together. A new Japan page is added here.
JAPAN_GUIDES = ["do-i-need-a-visa-for-japan", "visit-japan-web-guide", "japan-tax-refund-guide", "japan-travel-packing-guide-from-india", "japan-7-day-itinerary-budget", "kyoto-travel-guide", "osaka-travel-guide",
                "tokyo-station-guide", "shinjuku-station-guide", "ueno-station-guide", "kyoto-station-guide", "osaka-station-guide",
                "narita-airport-guide", "haneda-airport-guide", "kansai-airport-guide", "new-chitose-airport-guide", "sapporo-station-guide",
                "hiroshima-station-guide", "hiroshima-peace-park", "hiroshima-to-miyajima", "osaka-to-hiroshima", "hakata-station-guide", "kanazawa-station-guide", "takayama-station-guide", "nagoya-station-guide", "shibuya-station-guide",
                "osaka-to-fukuoka", "fukuoka-yatai", "nagasaki-day-trip", "beppu-hells", "golden-gai-omoide-yokocho", "cost-of-living-japan", "shirakawa-go", "hakuba", "dazaifu", "kumamoto", "japan-etiquette", "mt-fuji-day-trip", "fukui-dinosaur-museum", "tateyama-kurobe-alpine-route", "nara-day-trip", "hakone-day-trip", "jigokudani-snow-monkey-park", "ginzan-onsen-winter", "kusatsu-onsen", "japan-onsen-guide", "kinosaki-onsen", "arima-onsen", "matsumoto-castle", "kamakura-day-trip", "nikko-day-trip", "kamikochi-spring", "sapporo-snow-festival", "himeji-castle-day-trip", "japan-cherry-blossoms-2027", "fushimi-inari-arashiyama", "asakusa-senso-ji", "otaru-day-trip", "hakodate-guide", "okinawa-guide", "japan-itinerary-10-14-days"]
for _slug in JAPAN_GUIDES:
    PAGES.setdefault(_slug, "ari---blog---japan-guides---dec-2026")
# Every other article with a SafetyWing link (the other destinations, the eSIM comparison) shares a second campaign
# (owner created it 1 Dec 2026).
for _f in sorted(os.listdir(os.path.join(ROOT, "public", "blog"))):
    if _f.endswith(".html") and _f[:-5] not in PAGES and "safetywing.com" in open(os.path.join(ROOT, "public", "blog", _f), encoding="utf-8").read():
        PAGES[_f[:-5]] = "ari---blog---destinations---dec-2026"
LINK = re.compile(r'href="(https://(?:www\.|explore\.)?safetywing\.com/[^"]*)"')

plans, problems = {}, []
for slug, camp in PAGES.items():
    path = os.path.join(ROOT, "public", "blog", slug + ".html")
    s = open(path, encoding="utf-8").read()
    hits = LINK.findall(s)
    if not hits:
        problems.append(slug + " (no SafetyWing link)")
        continue
    def swap(m):
        url = m.group(1)
        new = (COMPLETE if "nomad-insurance-complete" in url else NOMAD).format(c=camp)
        return 'href="%s"' % new
    # the tools' own boxes keep their own campaigns (7 Dec 2026, owner): the trip checklist (w135, travel-checklist) and
    # the visa check (w162, visa-check) set theirs; only the links outside those blocks get the page's campaign
    parts = re.split(r'(<!-- ps-(?:checklist|visa|winter):start -->.*?<!-- ps-(?:checklist|visa|winter):end -->)', s, flags=re.S)
    new = "".join(x if x.startswith("<!-- ps-") else LINK.sub(swap, x) for x in parts)
    if new != s:
        plans[path] = new
if problems:
    sys.exit("w89 aborted, nothing written: " + "; ".join(problems))
for path, s in plans.items():
    open(path, "w", encoding="utf-8").write(s)
print("w89 done. Campaign links on %d page(s); %d file(s) changed." % (len(PAGES), len(plans)))
