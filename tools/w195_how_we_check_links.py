#!/usr/bin/env python3
"""w195: links to "How we check facts" (/how-we-check) in the site footer and on About.

13 Dec 2026 (B274, owner: "yes add it to About and the footer").

1. Every page in public/*.html and public/blog/*.html with the site footer (a Legal column
   with the Terms of Service link) gets, at the end of that column, "Affiliate Disclosure"
   if it is missing (About and the pages copied from it had none) and "How we check facts".
   The contact page's Legal links pointed at "#"; they are fixed to the real pages.
   Pocket Guides and /go have no site footer and are left alone.
2. About gets one line at the end of "Why we built this", Japan only (D86).

Idempotent: the footer link and About's line are markers. Run after the page generators and
w128 (footer social row); re-run after w178, w129, w187, w189 or w194, which copy About's footer
(or simply after any page generator). Fails if a site footer's Legal column is not recognised.
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")

HWC = '<a href="/how-we-check">How we check facts</a>'
AFF = '<a href="/affiliate-disclosure">Affiliate Disclosure</a>'
ABOUT_LINE = ('<p class="ps-hwc-about">For Japan, our guides, Pocket Guides and Packy use official sources only '
              '(the national tourism board, the weather agency, the rail and bus operators, the airports and '
              'stations), and every fact shows the date we checked it. '
              '<a href="/how-we-check?src=about" style="color:#00C9A7;text-decoration:underline;">How we check facts</a></p>')
ABOUT_ANCHOR = 'so you can go from planning to booking in one seamless flow.</p>\n</section>'

LEGAL = re.compile(r'(<h[2-4](?: data-hl="\d+")?>Legal</h[2-4]>)(.*?)(</div>)', re.S)  # w240 may have moved the level


def die(msg):
    print("w195: " + msg)
    sys.exit(1)


def fix_footer(path, s):
    m = re.search(r'<footer class="footer">.*?</footer>', s, re.S)
    if not m:
        return s, False
    foot = m.group(0)
    if HWC in foot:
        return s, False
    lm = LEGAL.search(foot)
    if not lm or 'Terms of Service</a>' not in lm.group(2):
        die("%s: footer Legal column not recognised" % path)
    col = lm.group(2)
    col = col.replace('<a href="#">Privacy Policy</a>', '<a href="/privacy-policy">Privacy Policy</a>')
    col = col.replace('<a href="#">Terms of Service</a>', '<a href="/terms">Terms of Service</a>')
    if 'href="#"' in col:
        die("%s: a Legal link still points at #" % path)
    tail = re.search(r'\s*$', col).group(0)
    body = col[:len(col) - len(tail)] if tail else col
    if AFF not in body:
        body += AFF
    body += HWC
    foot2 = foot[:lm.start(2)] + body + tail + foot[lm.end(2):]
    return s[:m.start()] + foot2 + s[m.end():], True


def main():
    changed = []
    for path in sorted(glob.glob(os.path.join(PUB, "*.html")) + glob.glob(os.path.join(PUB, "blog", "*.html"))):
        s = open(path, encoding="utf-8").read()
        s2, ch = fix_footer(path, s)
        if os.path.basename(path) == "about.html" and 'class="ps-hwc-about"' not in s2:
            if s2.count(ABOUT_ANCHOR) != 1:
                die("about.html: the end of 'Why we built this' was not found once")
            s2 = s2.replace(ABOUT_ANCHOR, ABOUT_ANCHOR[:-len('</section>')] + '    ' + ABOUT_LINE + '\n</section>')
            ch = True
        if ch:
            open(path, "w", encoding="utf-8").write(s2)
            changed.append(os.path.relpath(path, ROOT))
    # check: every site footer has the link once
    for path in sorted(glob.glob(os.path.join(PUB, "*.html")) + glob.glob(os.path.join(PUB, "blog", "*.html"))):
        s = open(path, encoding="utf-8").read()
        m = re.search(r'<footer class="footer">.*?</footer>', s, re.S)
        if m and m.group(0).count(HWC) != 1:
            die("%s: footer has the How we check link %d times" % (path, m.group(0).count(HWC)))
    if 'class="ps-hwc-about"' not in open(os.path.join(PUB, "about.html"), encoding="utf-8").read():
        die("about.html: line missing")
    print("w195: %d pages changed" % len(changed) if changed else "w195: already up to date")


if __name__ == "__main__":
    main()
