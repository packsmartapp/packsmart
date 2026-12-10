#!/usr/bin/env python3
"""w174: tables swipe sideways on phones (10 Dec 2026, owner: "some places the tables is not swipe-able").

Most article pages set `html,body{overflow-x:hidden}`, so a table wider than a phone screen was simply
cut off on the right, with no way to see the rest. This post-processor puts every <table> in the site's
pages (public/*.html and public/blog/*.html; not the Pocket Guides, not tables built by JavaScript) inside
`<div class="ps-tscroll">`, a box that scrolls sideways. A small script adds the class `ps-tscroll-more`
when a table is wider than its box, which shows the line "Swipe the table to see more" under it and a soft
shadow on the right edge; tables that fit look exactly as before.

Idempotent: a table already inside a ps-tscroll box is left alone; the CSS (<style id="ps-tscroll-css">)
and the script (<script id="ps-tscroll-js">) are added once per page. Page generators that rebuild a block
with a table (w135 checklist, w136 winter list, w162 visa check, w86 budget planner and others) drop the
box; re-run this script after them. It fails if any table is left without the box.

Run after the page generators and post-processors that write tables, before w97 and w72:
    python3 tools/w174_table_scroll.py
"""
import glob
import re
import sys

CSS = ('<style id="ps-tscroll-css">.ps-tscroll{overflow-x:auto;-webkit-overflow-scrolling:touch;max-width:100%;'
       'position:relative;margin:1.5rem 0}.ps-tscroll>table{margin:0!important}'
       '.ps-tscroll-hint{display:none;margin:-1rem 0 1.4rem;font-size:.8rem;color:#6c757d}'
       '.ps-tscroll.ps-tscroll-more+.ps-tscroll-hint{display:block}</style>\n')
JS = ('<script id="ps-tscroll-js">(function(){function f(){document.querySelectorAll(".ps-tscroll").forEach('
      'function(b){b.classList.toggle("ps-tscroll-more",b.scrollWidth>b.clientWidth+2&&'
      'b.scrollLeft+b.clientWidth<b.scrollWidth-2)})}document.addEventListener("scroll",function(e){'
      'if(e.target&&e.target.classList&&e.target.classList.contains("ps-tscroll"))f()},true);'
      'addEventListener("resize",f);if(document.readyState!=="loading")f();'
      'else document.addEventListener("DOMContentLoaded",f);addEventListener("load",f)})();</script>\n')
OPEN = '<div class="ps-tscroll">'
HINT = '<p class="ps-tscroll-hint" aria-hidden="true">Swipe the table to see more &rarr;</p>'

def files():
    out = []
    for f in sorted(glob.glob('public/*.html') + glob.glob('public/blog/*.html')):
        if f.endswith('-pocket.html'):
            continue
        out.append(f)
    return out

def wrap(s):
    # protect <script> and <style> contents: tables built in JS strings are left alone
    keep = []
    def stash(m):
        keep.append(m.group(0))
        return '\x00%d\x00' % (len(keep) - 1)
    t = re.sub(r'<(script|style)\b[\s\S]*?</\1>', stash, s)
    n = 0
    pos = 0
    out = []
    for m in re.finditer(r'<table\b[\s\S]*?</table>', t):
        before = t[max(0, m.start() - len(OPEN) - 40):m.start()]
        out.append(t[pos:m.start()])
        if OPEN in before:
            out.append(m.group(0))
        else:
            out.append(OPEN + m.group(0) + '</div>' + HINT)
            n += 1
        pos = m.end()
    out.append(t[pos:])
    t = ''.join(out)
    t = re.sub(r'\x00(\d+)\x00', lambda m: keep[int(m.group(1))], t)
    return t, n

def main():
    changed = 0
    tables = 0
    problems = []
    for f in files():
        s = open(f, encoding='utf-8').read()
        if '<table' not in re.sub(r'<(script|style)\b[\s\S]*?</\1>', '', s):
            continue
        t, n = wrap(s)
        t = re.sub(r'<style id="ps-tscroll-css">[\s\S]*?</style>\n', lambda m: m.group(0) if m.group(0) == CSS else '', t)
        if 'id="ps-tscroll-css"' not in t:
            assert t.count('</head>') == 1, f
            t = t.replace('</head>', CSS + '</head>')
        if 'id="ps-tscroll-js"' not in t:
            assert t.count('</body>') == 1, f
            t = t.replace('</body>', JS + '</body>')
        # check: every table outside scripts sits in a box
        body = re.sub(r'<(script|style)\b[\s\S]*?</\1>', '', t)
        for m in re.finditer(r'<table\b', body):
            if OPEN not in body[max(0, m.start() - len(OPEN) - 40):m.start()]:
                problems.append(f)
                break
        tables += len(re.findall(r'<table\b', body))
        if t != s:
            open(f, 'w', encoding='utf-8').write(t)
            changed += 1
    if problems:
        print('w174 FAILED: tables without the scroll box in', ', '.join(problems))
        sys.exit(1)
    print('w174 done. %d table(s) in scroll boxes; %d file(s) changed.' % (tables, changed))

if __name__ == '__main__':
    main()
