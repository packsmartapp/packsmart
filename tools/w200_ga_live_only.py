#!/usr/bin/env python3
"""
w200: GA4 counts only the live site (14 Dec 2026, B296).

GA4's host list showed visits from localhost and 127.0.0.1 (headless test runs), Vercel preview addresses
(packsmart-...vercel.app, the owner's checks before a push) and ko-fi.com, all counted as readers. With about 40 people a
month tapping partner offers, that noise changed the picture.

What it adds, on the page's own <head> line (same line, so no line numbers move), on every page in public/ and public/blog/ that loads our GA4 ID
(the Pocket Guides too): one small script, between <!-- ps-ga-live:start --> and <!-- ps-ga-live:end -->, that sets
Google's own opt-out flag window['ga-disable-G-0C4Z7VVGPE'] when the page is not on www.packsmartapp.com or
packsmartapp.com. Google's tag then sends nothing; the page works as before. ko-fi.com is outside the site: remove the
GA4 ID from the Ko-fi page settings there.

Idempotent (marker). Fails if a page with the GA4 ID has no single <head> line at the start of a line, or ends up without
the block. Re-run after any page generator, like w137:  python3 tools/w200_ga_live_only.py
"""
import glob, os, re, sys

PUB = os.path.join(os.getcwd(), "public")
GA = "G-0C4Z7VVGPE"
START, END = "<!-- ps-ga-live:start -->", "<!-- ps-ga-live:end -->"
BLOCK = (START + "<script>if(!/^(www\\.)?packsmartapp\\.com$/.test(location.hostname))window['ga-disable-" + GA
         + "']=true;</script>" + END)

pages = sorted(glob.glob(os.path.join(PUB, "*.html")) + glob.glob(os.path.join(PUB, "blog", "*.html")))
changed = done = 0
for p in pages:
    s = open(p, encoding="utf-8").read()
    if GA not in s:
        continue
    if START in s:
        new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: BLOCK, s, count=1, flags=re.S)
    else:
        heads = list(re.finditer(r"(?m)^[ \t]*<head>(?=[ \t]*$)", s))
        assert len(heads) == 1, "no single <head> line in " + p
        new = s[:heads[0].end()] + BLOCK + s[heads[0].end():]   # same line: generators rely on fixed line numbers
    if new != s:
        open(p, "w", encoding="utf-8").write(new); changed += 1
    assert new.count(START) == 1, p
    assert new.index(START) < new.index(GA), "GA4 ID before the block in " + p
    done += 1
print("w200 done: %d page(s) count only on the live site; %d file(s) changed." % (done, changed))
