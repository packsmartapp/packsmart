#!/usr/bin/env python3
"""w242: one text font. Plus Jakarta Sans leaves the site; DM Sans takes its place.

Step 1 of the type system (B402, 19 Dec 2026, owner: "Build steps 1 and 2").
32 pages loaded Plus Jakarta Sans from Google Fonts, but only the /japan hub's
text (and the home page's downloadable plan) still used it; every other page
set its text back to DM Sans further down, so the download was wasted.

What it does, on public/*.html and public/blog/*.html (not the Pocket Guides,
which use their own self-hosted fonts):
- takes the Plus+Jakarta+Sans family out of every Google Fonts address; where
  the page has no DM Sans of its own, DM Sans goes in its place;
- writes DM Sans wherever a font-family or --font-body named Plus Jakarta Sans.

Idempotent: a second run changes nothing. Fails if Plus Jakarta Sans is left.
Re-run it after any page generator that still writes the old font (w180, w193,
korea_page, thailand_page, stay_eat_tabs, w178, w129, w194, w222, w224), before w240.
"""
import glob
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public')
DM = 'family=DM+Sans:wght@400;500;700'
FAM = re.compile(r'family=Plus\+Jakarta\+Sans:[^&"\']*')


def fix(s):
    has_dm = 'family=DM+Sans' in s

    def link(m):
        url = m.group(0)
        if has_dm:
            url = FAM.sub('', url).replace('?&', '?').replace('&&', '&')
        else:
            url = FAM.sub(DM, url)
        return url

    s = re.sub(r'https://fonts\.googleapis\.com/css2\?[^"\']*', link, s)
    # a link left with no family at all is dropped
    s = re.sub(r'\s*<link[^>]*href="https://fonts\.googleapis\.com/css2\?display=swap"[^>]*>', '', s)
    # the home page's downloadable plan is a page of its own, written from a script
    # string: it needs its own DM Sans
    s = s.replace("'<link href=\"https://fonts.googleapis.com/css2?family=Instrument+Serif",
                  "'<link href=\"https://fonts.googleapis.com/css2?" + DM + "&family=Instrument+Serif")
    s = s.replace('"DM Sans","Plus Jakarta Sans"', '"DM Sans"')
    s = s.replace('"Plus Jakarta Sans"', '"DM Sans"').replace("'Plus Jakarta Sans'", "'DM Sans'")
    return s


def main():
    files = sorted(glob.glob(os.path.join(ROOT, '*.html')) + glob.glob(os.path.join(ROOT, 'blog', '*.html')))
    changed = 0
    left = []
    for f in files:
        if f.endswith('-pocket.html'):
            continue
        s = open(f, encoding='utf-8').read()
        n = fix(s)
        if n != s:
            open(f, 'w', encoding='utf-8').write(n)
            changed += 1
        if 'Plus Jakarta' in n or 'Plus+Jakarta' in n:
            left.append(os.path.relpath(f, ROOT))
    print(f'w242: {changed} file(s) changed')
    if left:
        sys.exit('w242: Plus Jakarta Sans still on ' + ', '.join(left))
    print('w242 check: no page loads or names Plus Jakarta Sans')


if __name__ == '__main__':
    main()
