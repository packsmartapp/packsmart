#!/usr/bin/env python3
"""w241: a share image for each page (B401, 19 Dec 2026, from the outside site review).

The review found 126 pages sharing the same generic og-default.png, so a link
posted in WhatsApp, Facebook or X looks the same for every page. This draws one
1200 x 630 card per page into public/images/og/<page>.jpg: the page's own drawn
hero scene (or its hero photo; a fitting drawn scene from images/scenes for the
hubs and tools that have neither), its title from og:title, a country label for
the Japan, Thailand and South Korea pages, and the PackSmart wordmark. Then it
points og:image and twitter:image at it and adds og:image:width and height.

Left on og-default.png on purpose: the home page, the legal pages, 404, share,
book and gyg-preview.

A card is drawn again only when its title or label changes (tools/share_images.json
keeps a key per page) or with --force. Re-run it after a new page or a title
change, then w97 (nothing outbound is added). Needs node with playwright; it
loads DM Sans from Google Fonts and hero photos from Unsplash while drawing.
"""
import glob
import hashlib
import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "public"))
MANIFEST = os.path.join(HERE, "share_images.json")
OUTDIR = os.path.join(ROOT, "images", "og")
SITE = "https://www.packsmartapp.com"
DEFAULT = SITE + "/og-default.png"
LEAVE = {"index.html", "privacy-policy.html", "terms.html", "affiliate-disclosure.html", "404.html",
         "share.html", "book.html", "gyg-preview.html"}
FALLBACK = {
    "activities.html": "inari-bamboo", "flights.html": "passport-arrival", "hotels.html": "harbour-night",
    "go.html": "sakura-river", "japan-budget.html": "shinkansen-night", "japan-phrasebook.html": "genkan",
    "japan-quiz.html": "genkan", "japan.html": "route-stops", "south-korea.html": "kr-palace",
    "thailand.html": "thai-temple", "tours.html": "route-stops", "travel-quiz.html": "passport-arrival",
    "where-to-eat-in-hakuba.html": "alps-snow", "where-to-eat-in-tokyo.html": "shibuya-scramble",
    "where-to-stay-in-hakuba.html": "alps-snow", "where-to-stay-in-tokyo.html": "shibuya-scramble",
    "blog/new-chitose-airport-guide.html": "snowfes-odori",
}
DEFAULT_SCENE = "route-stops"


def die(msg):
    sys.exit("w241: " + msg)


def unesc(s):
    return (s.replace("&amp;", "&").replace("&quot;", '"').replace("&#39;", "'")
            .replace("&lt;", "<").replace("&gt;", ">"))


def title_of(s):
    m = re.search(r'<meta property="og:title" content="([^"]*)"', s)
    if not m:
        return None
    t = unesc(m.group(1))
    t = re.sub(r'\s*[|\u2013\u2014-]\s*PackSmart.*$', '', t).strip()
    return t


def kicker_of(rel, s):
    low = rel.lower()
    if 'data-country="japan"' in s or re.search(r'japan|tokyo|kyoto|osaka|hakuba|narita|haneda|kansai|sapporo|hokkaido', low):
        return "Japan"
    if 'thailand' in low or 'data-country="thailand"' in s:
        return "Thailand"
    if 'korea' in low:
        return "South Korea"
    return ""


def serve():
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    sock.close()

    class Quiet(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    srv = ThreadingHTTPServer(("127.0.0.1", port), partial(Quiet, directory=ROOT))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, port


def set_meta(s, url):
    n = 0
    s, k = re.subn(r'(<meta property="og:image" content=")[^"]*(")', lambda m: m.group(1) + url + m.group(2), s)
    n += k
    s, k = re.subn(r'(<meta name="twitter:image" content=")[^"]*(")', lambda m: m.group(1) + url + m.group(2), s)
    if k == 0:
        s = re.sub(r'(<meta property="og:image" content="[^"]*">)', r'\1\n<meta name="twitter:image" content="%s">' % url, s, count=1)
    if 'name="twitter:card"' not in s:
        s = re.sub(r'(<meta property="og:image" content="[^"]*">)', r'\1\n<meta name="twitter:card" content="summary_large_image">', s, count=1)
    else:
        s = re.sub(r'(<meta name="twitter:card" content=")summary(")', r'\1summary_large_image\2', s)
    s = re.sub(r'\n?<meta property="og:image:(?:width|height)" content="[^"]*">', '', s)
    s = re.sub(r'(<meta property="og:image" content="[^"]*">)',
               r'\1\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">', s, count=1)
    if n != 1:
        die("og:image not found once")
    return s


def main():
    force = "--force" in sys.argv
    os.makedirs(OUTDIR, exist_ok=True)
    man = json.load(open(MANIFEST)) if os.path.exists(MANIFEST) else {}
    files = sorted(glob.glob(os.path.join(ROOT, "*.html")) + glob.glob(os.path.join(ROOT, "blog", "*.html")))
    jobs, pages = [], {}
    for f in files:
        rel = os.path.relpath(f, ROOT)
        if rel in LEAVE or f.endswith("-pocket.html"):
            continue
        s = open(f, encoding="utf-8").read()
        if '<meta property="og:image"' not in s:
            continue
        cur = re.search(r'<meta property="og:image" content="([^"]*)"', s).group(1)
        if cur != DEFAULT and not cur.startswith(SITE + "/images/og/"):
            continue  # a page with its own picture already (the Pocket Guides' icons, the Thai guides' photos)
        title = title_of(s)
        if not title:
            die(rel + ": no og:title")
        kicker = kicker_of(rel, s)
        name = rel.replace("blog/", "blog-").replace(".html", "") + ".jpg"
        out = os.path.join(OUTDIR, name)
        key = hashlib.sha1((title + "|" + kicker + "|v1").encode()).hexdigest()[:12]
        pages[rel] = (f, name)
        if force or man.get(rel) != key or not os.path.exists(out):
            jobs.append({"page": rel, "out": out, "title": title, "kicker": kicker,
                         "fallback": "/images/scenes/%s.svg" % FALLBACK.get(rel, DEFAULT_SCENE)})
            man[rel] = key
    if jobs:
        srv, port = serve()
        try:
            tmp = tempfile.mktemp(suffix=".json")
            json.dump(jobs, open(tmp, "w"))
            r = subprocess.run(["node", os.path.join(HERE, "w241_cards.cjs"), str(port), tmp], capture_output=True, text=True)
            if r.returncode != 0:
                die("drawing failed: " + r.stderr[-2000:])
            kinds = json.load(open(tmp + ".out"))
        finally:
            srv.shutdown()
        for k, v in sorted(kinds.items()):
            if v == "none" and k not in FALLBACK:
                print("w241: %s has no hero picture, drew the default scene (add it to FALLBACK)" % k)
    changed = 0
    for rel, (f, name) in pages.items():
        s = open(f, encoding="utf-8").read()
        s2 = set_meta(s, SITE + "/images/og/" + name)
        if s2 != s:
            open(f, "w", encoding="utf-8").write(s2)
            changed += 1
    json.dump(man, open(MANIFEST, "w"), indent=1, sort_keys=True)
    print("w241: %d card(s) drawn, %d page(s) pointed at their own share image (%d in all)" % (len(jobs), changed, len(pages)))


if __name__ == "__main__":
    main()
