#!/usr/bin/env python3
"""w246: no lone card stuck at the left of a card grid's last row (B407, 19 Dec 2026).

The outside site review (19 Dec 2026) noted card grids whose last row holds one card on the left with an empty gap
beside it (/blog, Related posts, Travel Essentials, tours, the hubs, the country guides' city and packing cards).
The number of columns changes with the screen width, so plain CSS cannot know when a row is left with one card.

What it does: puts one small script (id="ps-grid-bal") before </body> on every page that has one of the card grids
in SEL. When a grid shows more than one column and its last row would hold a single card, that card spans the row,
sits in the middle and keeps the width of one column. It runs again when the grid's width changes or a filter hides
cards (a click), and undoes itself where the last row is full. Phones (one column) are untouched. Words, links and
partner blocks are not changed.

When to run: after any page generator, last in the chain with w196, w244 and w245. Idempotent (the script is
replaced in place, before the page's last </body>). Fails if a page with a grid in SEL ends up without the script.
"""
import glob
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")
SEL = [".blog-grid", ".related-grid", ".tp-grid", ".ts-grid", ".kr-grid", ".th-grid", ".jp-pls", ".hm-lgs",
       ".weather-grid", ".ps-kd-g", ".ps-acc-pack", ".kb-grid", ".tb-grid", ".kr-season", ".ka-steps", ".pgp-grid"]
CLASSES = [s[1:] for s in SEL]

JS = ("<script id=\"ps-grid-bal\">(function(){var S='" + ",".join(SEL) + "';"
      "function bal(g){var cs=getComputedStyle(g);if(cs.display!=='grid')return;"
      "var k=[].filter.call(g.children,function(c){if(c.dataset.psBal){c.style.gridColumn='';c.style.justifySelf='';c.style.width='';delete c.dataset.psBal}"
      "return c.offsetParent!==null&&getComputedStyle(c).position!=='absolute'});"
      "var n=cs.gridTemplateColumns.split(' ').filter(Boolean).length;if(n<2||k.length<2||k.length%n!==1)return;"
      "var gap=parseFloat(cs.columnGap)||0,w=(g.clientWidth-parseFloat(cs.paddingLeft)-parseFloat(cs.paddingRight)-gap*(n-1))/n,c=k[k.length-1];"
      "c.dataset.psBal='1';c.style.gridColumn='1/-1';c.style.justifySelf='center';c.style.width=w+'px'}"
      "function all(){[].forEach.call(document.querySelectorAll(S),bal)}"
      "var t;function later(){clearTimeout(t);t=setTimeout(all,60)}"
      "all();addEventListener('load',all);addEventListener('resize',later);document.addEventListener('click',later);"
      "document.addEventListener('toggle',later,true)})();</script>")

PAT = re.compile(r'<script id="ps-grid-bal">.*?</script>\n?', re.S)
HAS = re.compile(r'class="[^"]*\b(' + "|".join(map(re.escape, CLASSES)) + r')\b')


def main():
    files = sorted(glob.glob(os.path.join(ROOT, "*.html")) + glob.glob(os.path.join(ROOT, "blog", "*.html")))
    changed = with_grid = 0
    for f in files:
        if f.endswith("-pocket.html"):
            continue
        s = open(f, encoding="utf-8").read()
        if not HAS.search(s):
            continue
        with_grid += 1
        new = PAT.sub("", s)
        i = new.rfind("</body>")
        assert i > 0, f"{f}: no </body>"
        new = new[:i] + JS + "\n" + new[i:]
        if new != s:
            open(f, "w", encoding="utf-8").write(new)
            changed += 1
        assert JS in new
    print(f"w246: {changed} page(s) changed, {with_grid} page(s) with a card grid")


if __name__ == "__main__":
    main()
