#!/usr/bin/env python3
"""
w137: the site icon (Packy) under new file names on every page (4 Dec 2026).

Why: on 3 Dec the site icon became Packy, but under the old names /favicon.ico and /favicon-32.png. vercel.json caches
images for a year as immutable, so a browser that had the old picture under one of those names keeps it, and the tab
showed Packy on some pages and the old icon on others (owner, 4 Dec). New names make every browser fetch the new
picture, and a tag on every page means no page falls back to the old /favicon.ico.

What it does, on every .html under public/ (web stories included):
- removes any <link rel="icon"> or <link rel="shortcut icon"> tag,
- adds ICON_TAGS right after the viewport meta (or after <meta charset>, or at the start of <head>), ON THE SAME LINE:
  the page generators (w123 and others) check the Japan guide's head by line number, so a new line broke them (fixed
  4 Dec 2026, when the Shibuya generator w138 first ran after w137),
- fails if any page is left without ICON_TAGS or with an old favicon tag.
/favicon.ico and /favicon-32.png stay (crawlers ask for /favicon.ico; old service workers list /favicon-32.png).
Next time the icon changes: new file names (favicon-v3-*), never the same names.

Idempotent (a page that already has ICON_TAGS is left alone). Run at the end of the chain, after w72, and after
adding a new page:  python3 tools/w137_favicon_v2.py
"""
import os, re, shutil, sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
COPIES = {"favicon.ico": "favicon-v2.ico", "favicon-32.png": "favicon-v2-32.png", "favicon-192.png": "favicon-v2-192.png"}
ICON_TAGS = ('<link rel="icon" href="/favicon-v2.ico" sizes="48x48">'
             '<link rel="icon" type="image/png" sizes="32x32" href="/favicon-v2-32.png">'
             '<link rel="icon" type="image/png" sizes="192x192" href="/favicon-v2-192.png">')
OLD = re.compile(r'[ \t]*<link\s+rel="(?:shortcut )?icon"[^>]*>[ \t]*\n?', re.I)

def die(m):
    sys.exit("w137 aborted: " + m)

for src, dst in COPIES.items():
    s, d = os.path.join(PUB, src), os.path.join(PUB, dst)
    if not os.path.exists(s):
        die("missing " + src)
    if not os.path.exists(d):
        shutil.copyfile(s, d)

changed, pages = 0, []
for dp, dn, fn in os.walk(PUB):
    for f in fn:
        if f.endswith(".html"):
            pages.append(os.path.join(dp, f))
for p in sorted(pages):
    s = open(p, encoding="utf-8").read()
    if s.count(ICON_TAGS) == 1 and ("\n" + ICON_TAGS) not in s and not OLD.search(s.replace(ICON_TAGS, "")):
        continue
    t = OLD.sub("", s.replace("\n" + ICON_TAGS, "").replace(ICON_TAGS, ""))
    m = (re.search(r'<meta\s+name="viewport"[^>]*>', t, re.I) or re.search(r'<meta\s+charset[^>]*>', t, re.I)
         or re.search(r'<head[^>]*>', t, re.I))
    if not m:
        die("no <head> in " + os.path.relpath(p, ROOT))
    t = t[:m.end()] + ICON_TAGS + t[m.end():]   # on the same line: no new line, so the generators' fixed template lines (w123 and others) hold
    if t != s:
        open(p, "w", encoding="utf-8").write(t)
        changed += 1

bad = []
for p in pages:
    s = open(p, encoding="utf-8").read()
    if s.count(ICON_TAGS) != 1 or ("\n" + ICON_TAGS) in s or OLD.search(s.replace(ICON_TAGS, "")):
        bad.append(os.path.relpath(p, PUB))
if bad:
    die("icon tags wrong on: " + ", ".join(bad))
print("w137 done. %d page(s) changed; all %d pages use the favicon-v2 icons." % (changed, len(pages)))
