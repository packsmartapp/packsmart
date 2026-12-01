#!/usr/bin/env python3
"""
w106: one quiet travel medical insurance line, high up on the Japan 7-day itinerary (owner, 1 Dec 2026).

SafetyWing's own guide for blogs says links in the first half of an article are clicked far more than links near the
end, where the SafetyWing box sits. The owner asked for this to stay gentle ("we build so gently"), so it is one line in
the site's green callout style, not a box or a banner, and it leads to our own guide first, with the quote link second:

  page                             goes before                                   campaign (SafetyWing dashboard)
  japan-7-day-itinerary-budget     the tours box before <h2 id="itinerary">       ari---blog---japan-guides---dec-2026
                                   (end of "Before You Go")

Not on the Japan packing guide: it already has a SafetyWing box in its Visa and Entry section (about a third of the
way down), so a line there doubled it (seen in the preview, 1 Dec 2026); REMOVE takes it off pages it was added to.

Wording follows the Ambassador Agreement (clauses 2.9, 3.3, 3.5): only what JNTO and SafetyWing themselves state, no
advice on which cover to choose, no comparison. Facts: JNTO (visitors pay for treatment themselves); SafetyWing (cover
can be bought after you have left home). Partner link labelled, rel="nofollow noopener sponsored".

Idempotent (placement ids sw-line-<page>); asserting: aborts without writing if an anchor is missing.
Run after w105 and before w97 and w72:  python3 tools/w106_insurance_line.py
"""
import os
import re
import sys

ROOT = os.getcwd()
BLOG = os.path.join(ROOT, "public", "blog")
CAMP = ("https://safetywing.com/nomad-insurance?referenceID=26492686&amp;campaign={c}&amp;utm_campaign={c}"
        "&amp;utm_source=26492686&amp;utm_medium=Ambassador")
PAGES = [
    ("japan-7-day-itinerary-budget", '<div class="ps-gyg" data-ps-placement="gyg-japan-itinerary">', "ari---blog---japan-guides---dec-2026"),
]


def line(pid, camp):
    return ('<p data-ps-placement="%s" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;'
            'border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">Travel medical insurance: as a visitor to Japan '
            'you pay for treatment yourself (JNTO). <a href="/blog/japan-travel-medical-insurance?src=%s" '
            'style="color:#00C9A7;text-decoration:underline;">Our guide</a> explains what SafetyWing&rsquo;s Essential '
            'plan covers, and SafetyWing says you can buy it after you&rsquo;ve left home. '
            '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#00C9A7;text-decoration:underline;">'
            'Get a quote</a> (partner link)</p>\n') % (pid, pid.replace("sw-line-", "swl_").replace("-", "_")[:40], CAMP.format(c=camp))


REMOVE = ["japan-travel-packing-guide"]
out, changed = {}, []
for page in REMOVE:
    path = os.path.join(BLOG, page + ".html")
    s = open(path, encoding="utf-8").read()
    n = re.sub(r'<p data-ps-placement="sw-line-%s"[^>]*>.*?</p>\n\n?' % re.escape(page), "", s, flags=re.S)
    if n != s:
        out[path] = n
        changed.append(page + " (removed)")
for page, anchor, camp in PAGES:
    path = os.path.join(BLOG, page + ".html")
    s = open(path, encoding="utf-8").read()
    pid = "sw-line-" + page
    if ('data-ps-placement="%s"' % pid) in s:
        continue
    if s.count(anchor) != 1:
        print("ABORT: anchor not found once on %s: %r" % (page, anchor))
        sys.exit(1)
    s = s.replace(anchor, line(pid, camp) + "\n" + anchor, 1)
    out[path] = s
    changed.append(page)
for p, s in out.items():
    open(p, "w", encoding="utf-8").write(s)
print("w106 done. %s" % ("added to: " + ", ".join(changed) if changed else "nothing to do (already applied)"))
