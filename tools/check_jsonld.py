#!/usr/bin/env python3
"""
check_jsonld: every JSON-LD block on the site parses and has no field twice in one object (14 Dec 2026, B297).

Google Search Console flags a repeated field ("Duplicate unique property") as a critical structured data issue, which keeps
the page out of rich results; on 14 Dec 2026 the trip checklist had "dateModified" twice. Fails with the page and the field.
Run after any change to a page's JSON-LD:  python3 -I tools/check_jsonld.py
"""
import glob, json, os, re, sys

PUB = os.path.join(os.getcwd(), "public")
bad = []
for f in sorted(glob.glob(os.path.join(PUB, "*.html")) + glob.glob(os.path.join(PUB, "blog", "*.html"))
                + glob.glob(os.path.join(PUB, "web-stories", "*.html"))):
    s = open(f, encoding="utf-8").read()
    for n, m in enumerate(re.finditer(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', s, re.S)):
        dups = []
        def hook(pairs):
            keys = [k for k, _ in pairs]
            dups.extend(sorted({k for k in keys if keys.count(k) > 1}))
            return dict(pairs)
        try:
            json.loads(m.group(1), object_pairs_hook=hook)
        except ValueError as e:
            bad.append("%s block %d: does not parse (%s)" % (os.path.relpath(f, PUB), n, str(e)[:60]))
            continue
        if dups:
            bad.append("%s block %d: repeated %s" % (os.path.relpath(f, PUB), n, ", ".join(dups)))
if bad:
    sys.exit("check_jsonld FAILED:\n  " + "\n  ".join(bad))
print("check_jsonld: every JSON-LD block parses, no repeated fields.")
