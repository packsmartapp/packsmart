#!/usr/bin/env python3
"""w239: site-wide consistency fixes from the outside site review (B400, 19 Dec 2026).

What it does, on every page in public/*.html and public/blog/*.html:
1. Footer links match the top menu. The old "Product" column ("How It Works",
   "Features", both only anchors on the home page) and the "Company" column
   become "Plan and book" (Plan my trip, Flights, Hotels, Attractions, Package
   tours) and "Guides" (Japan guides, Destination guides, Pocket Guides, Travel
   Essentials, About, Contact), the same labels and addresses as the menu.
2. Landmarks: the top menu <nav class="nav" id="nav"> is wrapped in
   <header class="ps-site-header">, and everything between it and
   <footer class="footer"> goes in <main id="main" class="ps-main">, on pages
   that do not already have their own <header> or <main>. The wrappers carry
   no styles. They are taken off and put back on every run, so a page
   generator that copies the menu from another page cannot leave half a
   wrapper behind.
3. Old ".html" addresses in our own links and share buttons become the clean
   address (cleanUrls would redirect them anyway).
4. The copyright year: "(c) 2026 PackSmart" in the Pocket Guides' Help line,
   on /go, on the phrasebook and on the trip cost calculator.
5. The stats on /about use the home page's own counts (countries, Japan
   guides, Pocket Guides, read from the home page's hero line that w180
   writes) instead of "195+ countries" and "30+ guides".

Idempotent. Re-run it after any page generator, w76, w180, w195 or w81/w86,
then w97 and w72. The Pocket Guides keep their app shell: no header or main
wrapper there (they already have their own <main>).
"""
import glob
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")
YEAR = "2026"


def die(msg):
    sys.exit("w239: " + msg)


FOOT_RE = re.compile(
    r'<div class="footer-col">\s*<h[2-4][^>]*>Product</h[2-4]>.*?</div>\s*'
    r'<div class="footer-col">\s*<h[2-4][^>]*>Company</h[2-4]>.*?</div>', re.S)
FOOT_NEW = (
    '<div class="footer-col"><h4>Plan and book</h4><a href="/#plan">Plan my trip</a>'
    '<a href="/flights">Flights</a><a href="/hotels">Hotels</a>'
    '<a href="/activities">Attractions</a><a href="/tours">Package tours</a></div>\n'
    '        <div class="footer-col"><h4>Guides</h4><a href="/japan">Japan guides</a>'
    '<a href="/blog">Destination guides</a><a href="/pocket-guides">Pocket Guides</a>'
    '<a href="/travel-essentials">Travel Essentials</a><a href="/about">About</a>'
    '<a href="/contact">Contact</a></div>')

HDR_OPEN = '<header class="ps-site-header">'
HDR_CLOSE = '</header><!--/ps-site-header-->'
MAIN_OPEN = '<main id="main" class="ps-main">'
MAIN_CLOSE = '</main><!--/ps-main-->'


def footer(s, f):
    if not re.search(r'<h[2-4][^>]*>Product</h[2-4]>', s):
        return s
    s2, n = FOOT_RE.subn(FOOT_NEW, s)
    if n != 1:
        die("%s: footer columns not recognised" % f)
    return s2


def landmarks(s, f):
    # strip our own wrappers first, then put them back
    for t in (HDR_OPEN, HDR_CLOSE, MAIN_OPEN, MAIN_CLOSE + '\n', MAIN_CLOSE):
        s = s.replace(t, '')
    nav = '<nav class="nav" id="nav">'
    if s.count(nav) != 1 or s.count('<footer class="footer">') != 1:
        return s
    own_header = re.search(r'<header[\s>]', s) is not None
    own_main = re.search(r'<main[\s>]', s) is not None
    i = s.index(nav)
    j = s.index('</nav>', i) + len('</nav>')
    if not own_header:
        s = s[:i] + HDR_OPEN + s[i:j] + HDR_CLOSE + s[j:]
        j += len(HDR_OPEN) + len(HDR_CLOSE)
    if not own_main:
        k = s.index('<footer class="footer">')
        if k < j:
            die("%s: footer before the menu" % f)
        s = s[:j] + MAIN_OPEN + s[j:k] + MAIN_CLOSE + '\n' + s[k:]
    return s


def clean_urls(s):
    # our own links: /x.html, /blog/x.html, about.html (home page footer)
    s = re.sub(r'href="/((?:blog/)?(?![a-z0-9-]*-pocket\.html)[a-z0-9-]+)\.html([#?"])',
               lambda m: 'href="/%s%s' % (m.group(1) if m.group(1) != 'index' else '', m.group(2)), s)
    s = re.sub(r'href="(about|blog|contact|travel-essentials|flights|hotels|privacy-policy|terms|affiliate-disclosure)\.html"',
               r'href="/\1"', s)
    # share buttons and copy-link values
    s = re.sub(r'(packsmartapp\.com/blog/[a-z0-9-]+)\.html', r'\1', s)
    return s


def copyright_line(s, f):
    base = os.path.basename(f)
    if base.endswith('-pocket.html'):
        mark = '<span class="ps-copy">&copy; %s PackSmart.</span>' % YEAR
        if mark in s:
            return s
        i = s.find('<a href="/privacy-policy">Privacy</a>')
        if i < 0:
            die("%s: no Privacy link in the Help line" % f)
        j = s.find('</p>', i)
        return s[:j] + ' ' + mark + s[j:]
    if base == 'go.html':
        return s.replace('© PackSmart ·', '© %s PackSmart ·' % YEAR)
    if base in ('japan-phrasebook.html', 'japan-budget.html'):
        mark = '<!--ps-copy-->'
        if mark in s:
            return s
        line = (mark + '<p class="ps-copy-line" style="margin:18px auto 96px;padding:0 16px;text-align:center;'
                'font:400 .8rem/1.5 inherit;color:#6b7280">&copy; %s PackSmart &middot; '
                '<a href="/privacy-policy" style="color:inherit">Privacy</a> &middot; '
                '<a href="/terms" style="color:inherit">Terms</a></p>' % YEAR)
        k = s.rfind('</main>')
        if k < 0:
            die("%s: no </main>" % f)
        return s[:k] + line + s[k:]
    return s


def about_stats(s):
    home = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    m = re.search(r'<p class="hm-kick">(\d+) countries &middot; (\d+) Japan guides &middot; (\d+) Pocket Guides</p>', home)
    if not m:
        die("home page hero line not found (run w180 first)")
    c, jg, pg = m.groups()
    new = ('<div class="stats-row"><!--ps-about-stats-->\n'
           '        <div class="stat"><span class="number">%s</span><span class="label">Countries with a guide</span></div>\n'
           '        <div class="stat"><span class="number">%s</span><span class="label">Japan guides</span></div>\n'
           '        <div class="stat"><span class="number">%s</span><span class="label">Pocket Guides</span></div>\n'
           '        <div class="stat"><span class="number">1 min</span><span class="label">To draft a trip plan</span></div>\n'
           '        <div class="stat"><span class="number">No</span><span class="label">Sign-up needed</span></div>\n'
           '    </div>' % (c, jg, pg))
    s2, n = re.subn(r'<div class="stats-row">.*?</div>\s*</div>\s*</section>',
                    lambda _: new + '\n</section>', s, count=1, flags=re.S)
    if n != 1:
        die("about: stats row not found")
    return s2


def main():
    files = sorted(glob.glob(os.path.join(ROOT, '*.html')) + glob.glob(os.path.join(ROOT, 'blog', '*.html')))
    changed = 0
    for f in files:
        if os.path.basename(f) == 'gyg-preview.html':
            continue
        s0 = open(f, encoding='utf-8').read()
        s = footer(s0, f)
        if not f.endswith('-pocket.html'):
            s = landmarks(s, f)
        s = clean_urls(s)
        s = copyright_line(s, f)
        if os.path.basename(f) == 'about.html':
            s = about_stats(s)
        if s != s0:
            open(f, 'w', encoding='utf-8').write(s)
            changed += 1
    # checks
    bad = []
    for f in files:
        s = open(f, encoding='utf-8').read()
        if 'How It Works</a>' in s or 'href="/#features"' in s:
            bad.append(f + ' old footer')
        if s.count(HDR_OPEN) != s.count(HDR_CLOSE) or s.count(MAIN_OPEN) != s.count(MAIN_CLOSE):
            bad.append(f + ' wrapper not closed')
    if bad:
        die("; ".join(bad))
    print("w239: %d file(s) changed" % changed)


if __name__ == '__main__':
    main()
