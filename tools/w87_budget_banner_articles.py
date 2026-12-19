#!/usr/bin/env python3
"""
w87: the trip cost calculator banner ("What will your Japan trip cost?", the train ticket from the Japan hub) on the
15 Japan pages (the w77 list), 29 Nov 2026, owner: the calculator is a key product and readers must not miss it.

Where it goes, one per page, so it sits where cost is on the reader's mind and never interrupts a section:
  * just before the first section heading that is about the budget ("Quick Budget Overview", "Budget Breakdown ...",
    "Japan Budget Guide"): the three general Japan articles;
  * otherwise just before "Frequently Asked Questions": the airport, station and city guides.

The banner is built by tools/budget_banner.py (shared with w73, so the hub and the articles look the same). It links to
/japan-budget?src=art_budget and sends the GA4 event "budget_banner" (status = the page's slug). It is our own link,
not a partner link, and carries no prices except the labelled example estimate.

The banner sits between <!-- ps-budget-banner --> markers and its CSS is one <style id="ps-bud-css"> block in <head>;
both are replaced as a whole, so re-running is safe. w69 leaves the banner out of the read time.
Run after w79, before w76 and w72:  python3 tools/w87_budget_banner_articles.py
Stops without writing if a page has no anchor heading, or no single </head> line.
"""
import glob, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from budget_banner import html, CSS as BUD_CSS

ROOT = os.getcwd()
BLOG = os.path.join(ROOT, "public", "blog")
JAPAN = {  # the w77 pages
    "tokyo-station-guide", "shinjuku-station-guide", "ueno-station-guide", "kyoto-station-guide", "osaka-station-guide",
    "sapporo-station-guide", "narita-airport-guide", "haneda-airport-guide", "kansai-airport-guide",
    "new-chitose-airport-guide", "kyoto-travel-guide", "osaka-travel-guide", "japan-travel-packing-guide",
    "japan-travel-packing-guide-from-india", "japan-7-day-itinerary-budget",
    "hiroshima-station-guide", "hiroshima-to-miyajima", "osaka-to-hiroshima", "hakata-station-guide", "kanazawa-station-guide", "takayama-station-guide", "nagoya-station-guide", "shibuya-station-guide",
    "osaka-to-fukuoka",
    "beppu-hells",
    "nagasaki-day-trip",
    "hiroshima-peace-park",
    "fukuoka-yatai",
    "golden-gai-omoide-yokocho",
    "shirakawa-go",
    "hakuba",   # 1 Dec 2026 (w112)
    "dazaifu",   # 1 Dec 2026 (w113)
    "kumamoto",   # 2 Dec 2026 (w114)
    "mt-fuji-day-trip",   # 2 Dec 2026 (w122)
    "fukui-dinosaur-museum",   # 2 Dec 2026 (w130)
    "tateyama-kurobe-alpine-route",   # 3 Dec 2026 (w131)
    "nara-day-trip",   # 4 Dec 2026 (w139)
    "hakone-day-trip",   # 4 Dec 2026 (w140)
    "jigokudani-snow-monkey-park",   # 5 Dec 2026 (w144)
    "ginzan-onsen-winter",   # 5 Dec 2026 (w145)
    "kusatsu-onsen",   # 5 Dec 2026 (w146)
    "kinosaki-onsen",   # 5 Dec 2026 (w148)
    "arima-onsen",   # 5 Dec 2026 (w149)
    "matsumoto-castle",   # 5 Dec 2026 (w150)
    "kamakura-day-trip",   # 5 Dec 2026 (w151)
    "nikko-day-trip",   # 5 Dec 2026 (w152)
    "kamikochi-spring",   # 5 Dec 2026 (w153)
    "sapporo-snow-festival",   # 5 Dec 2026 (w154)
    "himeji-castle-day-trip",   # 5 Dec 2026 (w155)
    "japan-cherry-blossoms-2027",   # 5 Dec 2026 (w156)
    "fushimi-inari-arashiyama",   # 5 Dec 2026 (w157)
    "asakusa-senso-ji",   # 5 Dec 2026 (w158)
    "otaru-day-trip",   # 5 Dec 2026 (w159)
    "hakodate-guide",   # 5 Dec 2026 (w160)
    "okinawa-guide",   # 5 Dec 2026 (w161)
    "do-i-need-a-visa-for-japan",   # 7 Dec 2026 (w164)
    "visit-japan-web-guide",   # 18 Dec 2026 (w230)
    "japan-tax-refund-guide",   # 19 Dec 2026 (w232)
    "japan-itinerary-10-14-days",   # 4 Dec 2026 (w141)
}
BLOCK = re.compile(r"<!-- ps-budget-banner -->.*?<!-- /ps-budget-banner -->\n", re.S)
CSSBLOCK = re.compile(r'<style id="ps-bud-css">.*?</style>\n', re.S)
H2 = re.compile(r"(?m)^[ \t]*<h2\b[^>]*>(.*?)</h2>")
CSS = ('<style id="ps-bud-css">\n' + BUD_CSS +
       ".ps-bud-wrap{margin:32px 0}.ps-bud-wrap .jp-bud{margin:0;font-family:inherit}.ps-bud-wrap .jp-bud-h{font-family:inherit}\n"
       "</style>\n")


def banner(slug):
    track = (" onclick=\"try{if(window.gtag)gtag('event','budget_banner',{event_category:'navigation',status:'%s',"
             "page_path:location.pathname});}catch(e){}\"" % slug)
    return '<!-- ps-budget-banner -->\n<div class="ps-bud-wrap">' + html("art_budget", track) + '</div>\n<!-- /ps-budget-banner -->\n'


def anchor(s):
    heads = [(m.start(), re.sub(r"<[^>]+>|&[^;]+;", "", m.group(1)).strip()) for m in H2.finditer(s)]
    for at, t in heads:
        if re.search(r"\bbudget\b", t, re.I):
            return at
    for at, t in heads:
        if t.lower().startswith("frequently asked"):
            return at
    return -1


plans, problems, n = {}, [], 0
for path in sorted(glob.glob(os.path.join(BLOG, "*.html"))):
    slug = os.path.basename(path)[:-5]
    s = open(path, encoding="utf-8").read()
    # keep the old CSS block's place (a placeholder), so a re-run does not move it past later scripts' head styles
    new = CSSBLOCK.sub("", CSSBLOCK.sub("\x00PS-BUD-CSS\x00", BLOCK.sub("", BLOCK.sub("\x00PS-BUD\x00", s, count=1)), count=1))
    if slug in JAPAN:
        if "\x00PS-BUD\x00" in new:   # a re-run keeps the banner where it is (later scripts such as w125 add boxes around it)
            new = new.replace("\x00PS-BUD\x00", banner(slug), 1)
        else:
            at = anchor(new)
            if at < 0:
                problems.append(slug + " (no budget or FAQ heading)")
                continue
            new = new[:at] + banner(slug) + new[at:]
        heads = list(re.finditer(r"</head>", new))   # anywhere on its line: w226 puts its CSS just before it (18 Dec 2026)
        if len(heads) != 1:
            problems.append(slug + " (</head>)")
            continue
        if "\x00PS-BUD-CSS\x00" in new:
            new = new.replace("\x00PS-BUD-CSS\x00", CSS, 1)
        else:
            _h = new.rfind("\n", 0, heads[0].start()) + 1   # the start of the </head> line, before any CSS w226 put there
            new = new[:_h] + CSS + new[_h:]
        n += 1
    new = new.replace("\x00PS-BUD-CSS\x00", "").replace("\x00PS-BUD\x00", "")   # a page that no longer gets the banner
    if new != s:
        plans[path] = new
missing = JAPAN - {os.path.basename(p)[:-5] for p in glob.glob(os.path.join(BLOG, "*.html"))}
if missing:
    problems.append("Japan page missing: " + ", ".join(sorted(missing)))
if problems:
    sys.exit("w87 aborted, nothing written: " + "; ".join(problems))
for path, s in plans.items():
    open(path, "w", encoding="utf-8").write(s)
print("w87 done. Budget banner on %d Japan page(s); %d file(s) changed." % (n, len(plans)))
