#!/usr/bin/env python3
"""w175: replacement photos from Wikimedia Commons (B35, step 2 of the 23 Nov 2026 photo fix).

w62 removed about 90 stock photos that showed the wrong place or thing. This script puts correct photos back,
one entry per photo in tools/w175_photos.json:

  {"page": "blog/spain-10-day-itinerary-mid-range.html",   # under public/
   "slug": "spain-park-guell",                              # image file public/images/photos/<slug>.webp, and the marker
   "before": "<h3 id=\"day-3-barcelona-hidden\">",           # exact text the figure goes in front of (once on the page)
   "file": "File:....jpg",                                   # the Commons file
   "alt": "...", "cap": "...",                               # our alt text and caption (what the photo shows)
   "crop": [x0, y0, x1, y1] (optional, fractions of the image; default a centred 16:9 crop),
   "author": "...", "licence": "CC BY-SA 4.0", "licence_url": "https://creativecommons.org/licenses/by-sa/4.0/"}

The author and licence are read once from the Commons API (`--fetch`) and saved in the JSON, so a normal run needs
no network: it only writes the figures. With `--fetch` it also downloads the 1600 px thumbnail, crops it to 16:9 and
saves a 1200 x 675 webp. Every photo must be looked at before it goes in (CLAUDE.md photo rule): the right place
under the right heading, no identifiable faces in close-up, not reused with another caption.

The credit links the Commons file page and the licence (the D59 exception for licence credits; w97 keeps them).
Only free licences: CC0, public domain, CC BY, CC BY-SA. Idempotent: each figure carries data-ps-photo="<slug>"
and is replaced in place on a re-run. Run after the page generators and w172; then w69 (read times are not
affected: figures carry no body text), w97 and w174 checks.

Run from the repo root:  python3 tools/w175_commons_photos.py [--fetch]
"""
import html
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, "tools", "w175_photos.json")
IMGDIR = os.path.join(ROOT, "public", "images", "photos")
UA = {"User-Agent": "PackSmartPhotoCredits/1.0 (static travel site; one request per file)"}
FREE = re.compile(r"^(CC0|Public domain|PD|CC BY(-SA)? [0-9.]+)", re.I)


def get(url):
    for k in range(6):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            time.sleep(15 * (k + 1))
    raise SystemExit("Commons kept answering 429; try again later")


def fetch(e):
    q = urllib.parse.urlencode(dict(action="query", titles=e["file"], prop="imageinfo", format="json",
                                    iiprop="url|extmetadata", iiurlwidth=1600))
    d = json.loads(get("https://commons.wikimedia.org/w/api.php?" + q))
    p = next(iter(d["query"]["pages"].values()))
    ii = p["imageinfo"][0]
    m = ii["extmetadata"]
    lic = m.get("LicenseShortName", {}).get("value", "")
    assert FREE.match(lic), (e["file"], "licence not allowed:", lic)
    e["licence"] = lic
    e["licence_url"] = m.get("LicenseUrl", {}).get("value", "")
    art = html.unescape(re.sub(r"<[^>]+>", "", m.get("Artist", {}).get("value", ""))).strip()
    e.setdefault("author", re.sub(r"\s+", " ", art) or "Unknown author")
    from PIL import Image
    im = Image.open(io.BytesIO(get(ii["thumburl"]))).convert("RGB")
    w, h = im.size
    if e.get("crop"):
        x0, y0, x1, y1 = e["crop"]
        im = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
        w, h = im.size
    if w / h > 16 / 9:
        nw = int(h * 16 / 9)
        im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = int(w * 9 / 16)
        im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    im = im.resize((1200, 675), Image.LANCZOS)
    os.makedirs(IMGDIR, exist_ok=True)
    im.save(os.path.join(IMGDIR, e["slug"] + ".webp"), "WEBP", quality=80, method=6)


def figure(e):
    page = "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(e["file"].replace(" ", "_"))
    lic = html.escape(e["licence"])
    lic_html = ('<a href="%s" target="_blank" rel="noopener">%s</a>' % (html.escape(e["licence_url"]), lic)
                if e.get("licence_url") else lic)
    return ('<figure data-ps-photo="%s" style="margin:28px 0;text-align:center;">\n'
            '<img src="/images/photos/%s.webp" width="1200" height="675" alt="%s" '
            'style="width:100%%;height:auto;border-radius:12px;display:block;" loading="lazy">\n'
            '<figcaption style="font-size:0.82rem;color:#777;margin-top:8px;font-style:italic;">%s '
            '<span style="font-style:normal;">Photo: <a href="%s" target="_blank" rel="noopener">%s</a>, %s, '
            'via Wikimedia Commons.</span></figcaption>\n</figure>\n') % (
        e["slug"], e["slug"], html.escape(e["alt"]), e["cap"], page, html.escape(e["author"]), lic_html)


def main():
    reg = json.load(open(REG))
    if "--fetch" in sys.argv:
        for e in reg:
            if not os.path.exists(os.path.join(IMGDIR, e["slug"] + ".webp")) or "licence" not in e:
                fetch(e)
                print("fetched", e["slug"], e["licence"], e["author"])
                time.sleep(3)
        json.dump(reg, open(REG, "w"), indent=2, ensure_ascii=False)
        open(REG, "a").write("\n")
    slugs = [e["slug"] for e in reg]
    assert len(slugs) == len(set(slugs)), "duplicate slug"
    changed = 0
    for page in sorted({e["page"] for e in reg}):
        path = os.path.join(ROOT, "public", page)
        s = old = open(path).read()
        for e in [x for x in reg if x["page"] == page]:
            assert os.path.exists(os.path.join(IMGDIR, e["slug"] + ".webp")), "run with --fetch: " + e["slug"]
            s = re.sub(r'<figure data-ps-photo="%s".*?</figure>\n' % re.escape(e["slug"]), "", s, flags=re.S)
            assert s.count(e["before"]) == 1, (page, "anchor not found once:", e["before"])
            s = s.replace(e["before"], figure(e) + e["before"], 1)
        if s != old:
            open(path, "w").write(s)
            changed += 1
    print("w175 done. %d photo(s) on %d page(s); %d file(s) changed." % (len(reg), len({e['page'] for e in reg}), changed))


if __name__ == "__main__":
    main()
