#!/usr/bin/env python3
"""
w233: accuracy fixes on hand-made pages from the two site reviews of 19 Dec 2026 (B396). Each fix is an exact text
swap that must match once (or is already applied), so a changed page fails loudly instead of half-patching.

  - Thailand 7-day itinerary FAQ: "30-60 days visa-free" -> the 30-day exemption since 15 September 2026 and the
    free arrival card (docs/research/thailand/entry-sources.md), visible answer and FAQPage JSON-LD
  - Australia guide: a 20,000-30,000 mAh power bank -> about 20,000 mAh, with the usual 100 Wh cabin limit
  - South Korea guide: the power bank line gets KTO's on-board rule (docs/research/korea/money-safety-seasons-sources.md)
  - Visa-free countries for Indian passports: Sri Lanka is a free ETA before you fly, not visa-free
    (docs/research/srilanka-entry-notes.md: India is one of the 40 free-ETA countries since 25 May 2026)
  - Bali web story: the visa slide names the arrival card and the tourist levy, as the Bali guide does; no prices
  - Carry-on list and first-time flying: the 100 ml liquids rule hedged (some airports with newer scanners differ)
  - Share tags: og:image and the Twitter card (og-default.png, as on every article) on the 8 articles that had only
    og:title and og:description

Run any time after the page generators (none of these pages is generated):  python3 -I tools/w233_accuracy_fixes.py
"""
import os
import re
import sys

ROOT = os.getcwd()

TH_OLD_VIS = ("Most nationalities (US, UK, EU, Australia) get 30&ndash;60 days visa-free. Rules differ for other "
              "nationalities (some can get a visa on arrival, others need a tourist visa in advance), so check "
              "Thailand&rsquo;s e-visa portal for the latest requirements.")
TH_NEW_VIS = ("Since 15 September 2026, passports from 60 countries and territories, including the US, the UK, Australia "
              "and all 27 EU countries, can visit visa-free for up to 30 days for tourism. Every non-Thai visitor also "
              "fills in the free Thailand Digital Arrival Card online in the 3 days before arrival. Rules differ by "
              "passport: see <a href=\"/thailand-visa\" style=\"color:#00C9A7;text-decoration:underline;\">Do I need a "
              "visa for Thailand?</a> and <a href=\"/thailand-arrival-card\" style=\"color:#00C9A7;text-decoration:"
              "underline;\">how to fill in the arrival card</a>.")
TH_OLD_LD = ("Most nationalities (US, UK, EU, Australia) get 30–60 days visa-free. Rules differ for other nationalities "
             "(some can get a visa on arrival, others need a tourist visa in advance), so check Thailand’s e-visa "
             "portal for the latest requirements.")
TH_NEW_LD = ("Since 15 September 2026, passports from 60 countries and territories, including the US, the UK, Australia "
             "and all 27 EU countries, can visit visa-free for up to 30 days for tourism. Every non-Thai visitor also "
             "fills in the free Thailand Digital Arrival Card online in the 3 days before arrival. Rules differ by "
             "passport, so check the current rules before you fly.")

AU_OLD = ("<strong>Power bank (20,000-30,000 mAh)</strong> — Navigation, apps, photos drain battery fast. Large power "
          "bank essential, especially in Outback or remote areas")
AU_NEW = ("<strong>Power bank (about 20,000 mAh)</strong> — Navigation, apps, photos drain battery fast, especially in "
          "the Outback or remote areas. Keep it in your hand luggage: most airlines allow power banks up to 100 Wh "
          "(about 27,000 mAh) without approval, so check your airline before packing a bigger one")
AU_OLD_LD = ("Power bank (20,000-30,000 mAh) — Navigation, apps, photos drain battery fast. Large power bank essential, "
             "especially in Outback or remote areas")
AU_NEW_LD = ("Power bank (about 20,000 mAh) — Navigation, apps, photos drain battery fast, especially in the Outback or "
             "remote areas. Keep it in your hand luggage: most airlines allow power banks up to 100 Wh (about 27,000 "
             "mAh) without approval, so check your airline before packing a bigger one")

KR_OLD = "<strong>Power bank (20,000mAh)</strong> &mdash; Maps, taxi apps and translation drain your phone fast</li>"
KR_NEW = ("<strong>Power bank (20,000mAh)</strong> &mdash; Maps, taxi apps and translation drain your phone fast. "
          "Carry it in the cabin, not in checked bags. On board, the Korea Tourism Organization says you may take up "
          "to 2 power banks of 160 Wh or less, and may not use, charge or store them in the overhead bin during the "
          "flight (checked 17 December 2026); your airline&rsquo;s own rules apply too</li>")

LK_ROW_OLD = ('<tr><td>Sri Lanka</td><td>South Asia</td><td>30 days</td><td><span class="badge badge-free">'
              'Visa-Free</span></td></tr>')
LK_ROW_NEW = ('<tr><td>Sri Lanka</td><td>South Asia</td><td>30 days</td><td><span class="badge badge-free">'
              'Free ETA</span> apply online before you fly</td></tr>')
LK_H_OLD = ("<h3>Sri Lanka (30 days, Visa-Free)</h3>\n            <p>Temples of Sigiriya, tea estates of Ella, beaches of "
            "Mirissa, and the cultural triangle of Anuradhapura. Easily accessible from South India by flight (under 2 "
            "hours). One of the most affordable international destinations from India.</p>")
LK_H_NEW = ("<h3>Sri Lanka (30 days, free ETA before you fly)</h3>\n            <p>Temples of Sigiriya, tea estates of "
            "Ella, beaches of Mirissa, and the cultural triangle of Anuradhapura. Easily accessible from South India by "
            "flight (under 2 hours). One of the most affordable international destinations from India.</p>\n"
            "            <p>Since 25 May 2026, Indian passport holders are among the 40 nationalities whose 30-day tourist "
            "ETA is free (Sri Lanka&rsquo;s Department of Immigration and Emigration). You still apply for it on the "
            "official ETA site, eta.gov.lk, before you travel. Our <a href=\"/blog/sri-lanka-travel-packing-guide"
            "#from-india\" style=\"color:#00C9A7;text-decoration:underline;\">Sri Lanka guide</a> has a section for "
            "Indian travellers.</p>")

BALI_OLD = ("Many nationalities get their visa at the airport for <span class=\"highlight\">IDR 500,000 (about US$30)"
            "</span>. Single entry, <span class=\"highlight\">30 days extendable to 60</span>. Some countries must "
            "apply in advance, so check yours.")
BALI_NEW = ("Many nationalities get a visa on arrival, at the airport or online first as an e-VOA. <span class="
            "\"highlight\">30 days, extendable for another 30</span>. Before you land, fill in the <span class="
            "\"highlight\">All Indonesia arrival card</span> (within 3 days) and pay the one-time <span class="
            "\"highlight\">Bali tourist levy</span>. Some countries must apply in advance, so check yours.")

CO_OLD = ("<p>The liquids rule (100ml containers in a 1-litre clear bag) is the biggest carry-on constraint. Here's how "
          "to handle it smartly:</p>")
CO_NEW = ("<p>The liquids rule (100ml containers in a 1-litre clear bag) is the biggest carry-on constraint. Some "
          "airports with newer security scanners now allow larger containers, but rules differ by airport and your "
          "flight home may still use the 100ml rule, so check both airports before you pack. Here's how to handle it "
          "smartly:</p>")
FT_OLD = ("<li><strong>Liquids rule:</strong> All liquids must be in containers of 100ml or less, packed in a single "
          "clear zip-lock bag (approximately 1 litre)</li>")
FT_NEW = ("<li><strong>Liquids rule:</strong> At most airports, all liquids must be in containers of 100ml or less, "
          "packed in a single clear zip-lock bag (approximately 1 litre). A few airports with newer scanners allow "
          "more; check your departure and return airports</li>")

FIXES = [
    ("public/blog/thailand-7-day-itinerary-mid-range.html", TH_OLD_VIS, TH_NEW_VIS),
    ("public/blog/thailand-7-day-itinerary-mid-range.html", TH_OLD_LD, TH_NEW_LD),
    ("public/blog/australia-travel-packing-guide.html", AU_OLD, AU_NEW),
    ("public/blog/australia-travel-packing-guide.html", AU_OLD_LD, AU_NEW_LD),
    ("public/blog/south-korea-travel-packing-guide.html", KR_OLD, KR_NEW),
    ("public/blog/visa-free-countries-indian-passport.html", LK_ROW_OLD, LK_ROW_NEW),
    ("public/blog/visa-free-countries-indian-passport.html", LK_H_OLD, LK_H_NEW),
    ("public/web-stories/bali-travel-guide.html", BALI_OLD, BALI_NEW),
    ("public/blog/carry-on-packing-list.html", CO_OLD, CO_NEW),
    ("public/blog/first-time-flying.html", FT_OLD, FT_NEW),
]


OG_PAGES = ["budget-travel-destinations-2026", "carry-on-packing-list", "first-time-flying",
            "road-trip-packing-checklist", "ship-cruise-travel-tips", "solo-travel-tips-beginners",
            "train-travel-tips-beginners", "visa-free-countries-indian-passport"]
OG_IMG = "https://www.packsmartapp.com/og-default.png"


def share_tags(rel):
    path = os.path.join(ROOT, rel)
    t = open(path, encoding="utf-8").read()
    if 'property="og:image"' in t:
        return 0
    title = re.search(r'\n([ \t]*)<meta property="og:title" content="([^"]*)">', t)
    desc = re.search(r'\n[ \t]*<meta property="og:description" content="([^"]*)">\n', t)
    assert title and desc and t.count('property="og:description"') == 1, "w233: no og tags to extend on " + rel
    assert "twitter:card" not in t, "w233: a Twitter card without og:image on " + rel
    ind = title.group(1)
    add = "".join(ind + s + "\n" for s in (
        '<meta property="og:image" content="%s">' % OG_IMG,
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="twitter:title" content="%s">' % title.group(2),
        '<meta name="twitter:description" content="%s">' % desc.group(1),
        '<meta name="twitter:image" content="%s">' % OG_IMG))
    t = t[:desc.end()] + add + t[desc.end():]
    open(path, "w", encoding="utf-8").write(t)
    return 1


def main():
    tags = sum(share_tags("public/blog/%s.html" % p) for p in OG_PAGES)
    print("w233: share tags added to %d pages" % tags)
    done = 0
    for rel, old, new in FIXES:
        path = os.path.join(ROOT, rel)
        t = open(path, encoding="utf-8").read()
        if old not in t:
            assert new in t, "w233: neither the old nor the new text is on " + rel + ": " + old[:60]
            continue
        assert t.count(old) == 1, "w233: the old text is on " + rel + " more than once: " + old[:60]
        open(path, "w", encoding="utf-8").write(t.replace(old, new))
        done += 1
    print("w233: %d fixes applied, %d already in place" % (done, len(FIXES) - done))


if __name__ == "__main__":
    sys.exit(main())
