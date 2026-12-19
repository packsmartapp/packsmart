#!/usr/bin/env python3
"""w240: no skipped heading levels (B401, 19 Dec 2026, from the outside site review).

The review found 153 of 175 pages jump a heading level (an <h1> followed by an
<h3>, an <h2> by an <h4>): the "What do you need first?" box, the footer column
titles, the Pocket Guides' email card and the season and weather cards of the
older articles. A screen reader user moving by headings then misses a level.

What it does, on public/*.html and public/blog/*.html:
1. Finds every heading whose level is more than one below the heading before
   it (in page order, outside scripts and styles) and gives it the right level
   (an <h3> after an <h1> becomes an <h2>, the headings after it follow).
2. Keeps the look: it opens each page in headless Chromium (playwright, local
   server it starts itself) at 390, 900 and 1280 px, reads the computed style of
   every heading it changes before and after the change, and writes the
   differences back as one <style id="ps-hl-css"> rule per heading
   ([data-hl="n"]), with !important, per width band where they differ.
   A ::before or ::after that the new level would add is switched off.
3. Checks every page again and fails if a heading still skips a level.

Idempotent: a page with no skips is left alone, and the style block is
rebuilt from scratch each run. Run it LAST, after w239 (and re-run it after
any page generator, w239 or w195): a generator writes its old headings again.
Needs node with playwright (preinstalled in the cloud session).
"""
import glob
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
SKIP = {"gyg-preview.html"}
HEAD_RE = re.compile(r'<h([1-6])(?=[\s>])([^>]*)>', re.I)
CSS_START = '<style id="ps-hl-css">'
CSS_END = '</style><!--/ps-hl-css-->'
WIDTHS = [390, 900, 1280]
BANDS = {390: "(max-width:760px)", 900: "(min-width:761px) and (max-width:1099px)", 1280: "(min-width:1100px)"}


def die(msg):
    sys.exit("w240: " + msg)


def masked(s):
    """the page with script, style and template contents blanked (same length)"""
    return re.sub(r'(<(script|style|template|noscript)\b[^>]*>)(.*?)(</\2>)',
                  lambda m: m.group(1) + ' ' * len(m.group(3)) + m.group(4), s, flags=re.S | re.I)


def plan(s):
    """[(start, end, old_level, new_level, close_start, close_end)] for headings to change"""
    m = masked(s)
    out = []
    prev = 0
    for h in HEAD_RE.finditer(m):
        lv = int(h.group(1))
        new = lv
        if prev and lv > prev + 1:
            new = prev + 1
        if new != lv:
            c = re.compile(r'</h%d\s*>' % lv, re.I).search(m, h.end())
            if not c:
                die("unclosed <h%d>" % lv)
            out.append((h.start(), h.end(), lv, new, c.start(), c.end()))
        prev = new
    return out


def skips(s):
    prev = 0
    bad = []
    for h in HEAD_RE.finditer(masked(s)):
        lv = int(h.group(1))
        if prev and lv > prev + 1:
            bad.append((prev, lv))
        prev = lv
    return bad


def mark(s, items, base):
    """add data-hl to the headings (without changing them yet)"""
    for i, (a, b, lv, new, ca, cb) in sorted(enumerate(items), key=lambda x: -x[1][0]):
        tag = s[a:b]
        if 'data-hl=' in tag:
            tag = re.sub(r'\sdata-hl="[^"]*"', '', tag)
        tag = tag[:-1] + ' data-hl="%d">' % (base + i)
        s = s[:a] + tag + s[b:]
    return s


def retag(s):
    """change every heading carrying data-hl to its planned level"""
    items = plan(s)
    for (a, b, lv, new, ca, cb) in sorted(items, key=lambda x: -x[0]):
        s = s[:ca] + '</h%d>' % new + s[cb:]
        s = s[:a] + '<h%d' % new + s[a + 3:]
    return s


def serve():
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    sock.close()
    class Quiet(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = partial(Quiet, directory=ROOT)
    srv = ThreadingHTTPServer(("127.0.0.1", port), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, port


def measure(port, pages):
    out = tempfile.mktemp(suffix=".json")
    r = subprocess.run(["node", os.path.join(HERE, "w240_measure.cjs"), str(port), out] + pages,
                       capture_output=True, text=True)
    if r.returncode != 0:
        die("measure failed: " + r.stderr[-2000:])
    with open(out) as f:
        return json.load(f)


def main():
    files = sorted(glob.glob(os.path.join(ROOT, "*.html")) + glob.glob(os.path.join(ROOT, "blog", "*.html")))
    work = {}
    for f in files:
        if os.path.basename(f) in SKIP:
            continue
        s = open(f, encoding="utf-8").read()
        items = plan(s)
        if not items:
            continue
        base = max([int(x) for x in re.findall(r'data-hl="(\d+)"', s)] + [-1]) + 1
        work[f] = (s, mark(s, items, base), base)
    if not work:
        print("w240: no skipped heading levels")
        return
    rel = [os.path.relpath(f, ROOT) for f in work]
    srv, port = serve()
    try:
        # before: the old levels, marked
        for f, (_, marked, _b) in work.items():
            open(f, "w", encoding="utf-8").write(marked)
        before = measure(port, rel)
        # after: the new levels
        for f, (_, marked, _b) in work.items():
            open(f, "w", encoding="utf-8").write(retag(marked))
        after = measure(port, rel)
    except BaseException:
        for f, (orig, _m, _b) in work.items():
            open(f, "w", encoding="utf-8").write(orig)
        raise
    finally:
        srv.shutdown()
    n_rules = 0
    for f in work:
        r = os.path.relpath(f, ROOT)
        s = open(f, encoding="utf-8").read()
        rules = {}
        for w in WIDTHS:
            b = before[r][str(w)]
            a = after[r][str(w)]
            for k, props in b.items():
                if int(k) < work[f][2] or k not in a:
                    continue  # not in the page at this width (hidden or removed by script)
                for p, v in props.items():
                    if a[k].get(p) != v:
                        rules.setdefault(k, {}).setdefault(p, {})[w] = v
        css = []
        for k in sorted(rules, key=int):
            plain = {}
            banded = {w: {} for w in WIDTHS}
            for p, byw in rules[k].items():
                vals = set(byw.values())
                if len(byw) == len(WIDTHS) and len(vals) == 1:
                    plain[p] = vals.pop()
                else:
                    for w, v in byw.items():
                        banded[w][p] = v
            sel = '[data-hl="%s"]' % k
            def decl(d):
                out = []
                for p, v in sorted(d.items()):
                    if p.startswith("::"):
                        continue
                    out.append("%s:%s !important" % (p, v))
                return ";".join(out)
            if plain:
                css.append("%s{%s}" % (sel, decl(plain)))
                for pe in ("::before", "::after"):
                    if pe in plain:
                        css.append("%s%s{content:none !important;display:none !important}" % (sel, pe))
            for w in WIDTHS:
                if banded[w]:
                    d = decl(banded[w])
                    pes = [pe for pe in ("::before", "::after") if pe in banded[w]]
                    inner = ("%s{%s}" % (sel, d) if d else "") + "".join(
                        "%s%s{content:none !important;display:none !important}" % (sel, pe) for pe in pes)
                    css.append("@media %s{%s}" % (BANDS[w], inner))
            n_rules += 1
        if css and CSS_END in s:
            i = s.index(CSS_END)
            s = s[:i] + "\n".join(css) + "\n" + s[i:]
            open(f, "w", encoding="utf-8").write(s)
        elif css:
            block = CSS_START + "\n/* w240: headings moved to the right level keep their old look */\n" + "\n".join(css) + "\n" + CSS_END
            i = s.rfind("</head>")
            if i < 0:
                die(r + ": no </head>")
            s = s[:i] + block + "\n" + s[i:]
            open(f, "w", encoding="utf-8").write(s)
    bad = []
    for f in files:
        if os.path.basename(f) in SKIP:
            continue
        if skips(open(f, encoding="utf-8").read()):
            bad.append(os.path.relpath(f, ROOT))
    if bad:
        die("still skipping a level: " + ", ".join(bad))
    print("w240: %d page(s) fixed, %d heading(s) given their old look back" % (len(work), n_rules))


if __name__ == "__main__":
    main()
