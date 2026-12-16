#!/usr/bin/env python3
"""w197: an H1 for each Pocket Guide (B279, 13 Dec 2026).

Bing's Site Scan flagged "H1 tag missing" on the Pocket Guides (every ?src= address of all 17). The guide's name sat in
a <strong> in the header. This wraps that <strong> in <h1 class="pg-h1" style="margin:0;font:inherit;display:contents">,
so the page has its one H1 and looks exactly as before (display:contents keeps the header's layout and the
`.top strong` styles). The guides stay noindex; this is tidiness, not ranking.

When to run: after the pocket chain (w44-w49, w93), with w195 and w196 at the end. Idempotent (marker class pg-h1).
Fails if a guide's header is not the expected <header class="top"> then <div><strong>... Pocket Guide</strong>.
"""
import glob
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")
H1 = '<h1 class="pg-h1" style="margin:0;font:inherit;display:contents">'
PAT = re.compile(r'(<header class="top">\n<div>)(<strong>[^<]*Pocket Guide</strong>)(<span class="by">)')

changed = 0
pages = sorted(glob.glob(os.path.join(ROOT, "*-pocket.html")))
assert len(pages) >= 17, "expected 17 Pocket Guides"
for p in pages:
    s = open(p, encoding="utf-8").read()
    if 'class="pg-h1"' in s:
        assert s.count("<h1") == 1, "more than one H1 in " + p
        continue
    # the Thailand guides (w207, w208, tools/th_pocket.py) write their own single H1 in the header
    if os.path.basename(p) in ("bkk-pocket.html", "dmk-pocket.html", "hkt-pocket.html", "cnx-pocket.html"):
        assert s.count("<h1") == 1, "expected one H1 in " + p
        continue
    assert "<h1" not in s, "already has an H1: " + p
    assert len(PAT.findall(s)) == 1, "header not recognised in " + p
    s = PAT.sub(lambda m: m.group(1) + H1 + m.group(2) + "</h1>" + m.group(3), s, count=1)
    open(p, "w", encoding="utf-8").write(s)
    changed += 1
print("w197: %d Pocket Guide(s) changed, %d checked" % (changed, len(pages)))
