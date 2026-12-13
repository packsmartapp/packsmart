#!/usr/bin/env python3
"""Tell Bing (and the other IndexNow search engines) which pages changed, 13 Dec 2026 (B271).

IndexNow is a free ping: we send a list of our own addresses and the engines re-read them soon,
instead of waiting for their crawler. Google does not use it; Search Console stays for Google.

The key is not a secret: IndexNow checks it by fetching public/<KEY>.txt from our site.

Run it right after a push to main is live (Vercel READY):
    python3 -I tools/indexnow.py                 # pages changed in the last commit pushed (HEAD~1..HEAD)
    python3 -I tools/indexnow.py <git range>     # e.g. e9464af..HEAD, pages changed in that range
    python3 -I tools/indexnow.py --all           # every address in public/sitemap.xml
    add --dry to print the list without sending.
Only addresses that are in public/sitemap.xml are sent (no noindex pages, Pocket Guides or scripts).
"""
import json, re, subprocess, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://www.packsmartapp.com"
KEY = "29fb25435f5d3e8a6f16020a2cf06fd0"
KEYFILE = ROOT / "public" / f"{KEY}.txt"
assert KEYFILE.read_text().strip() == KEY, "public/<KEY>.txt must hold the key"


def sitemap():
    return set(re.findall(r"<loc>([^<]+)</loc>", (ROOT / "public" / "sitemap.xml").read_text()))


def url_for(path):
    p = path[len("public/"):]
    if not p.endswith(".html"):
        return None
    p = p[:-5]
    if p == "index":
        return SITE + "/"
    if p.endswith("/index"):
        p = p[:-6]
    return f"{SITE}/{p}"


def main(argv):
    dry = "--dry" in argv
    args = [a for a in argv if a != "--dry"]
    known = sitemap()
    if args and args[0] == "--all":
        urls = sorted(known)
    else:
        rng = args[0] if args else "HEAD~1..HEAD"
        out = subprocess.run(["git", "-C", str(ROOT), "diff", "--name-only", rng, "--", "public"],
                             check=True, capture_output=True, text=True).stdout.split()
        urls = sorted({u for u in map(url_for, out) if u and u in known})
    print(f"{len(urls)} address(es)")
    for u in urls:
        print(" ", u)
    if not urls or dry:
        return
    body = json.dumps({"host": "www.packsmartapp.com", "key": KEY,
                       "keyLocation": f"{SITE}/{KEY}.txt", "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/IndexNow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print("IndexNow:", r.status, "(200 or 202 = accepted)")
    except urllib.error.HTTPError as e:
        sys.exit(f"IndexNow refused: {e.code} {e.read()[:300]!r}")


if __name__ == "__main__":
    main(sys.argv[1:])
