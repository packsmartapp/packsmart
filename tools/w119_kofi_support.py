#!/usr/bin/env python3
"""
w119: a quiet "Buy Packy a coffee" line, our own Ko-fi page (owner, 2 Dec 2026, D61).

Thanks only: it never says or hints that a guide is "free" or that there is a catch, and there is no guilt wording.
Only these places (owner): not on articles, not in Packy, not in emails, not in the planner.
  * Every Pocket Guide in tools/pocket_guides.json: one small line at the end of the Help tab (after the sources
    note): "Found this useful? ☕ Buy Packy a coffee". It shows only while the phone is online (Ko-fi needs a
    connection), the same way as the guides' sponsor slot: navigator.onLine plus the 'online' and 'offline' events.
    Link: https://ko-fi.com/packsmartapp?src=pk_<key>. The guide's delegated link listener (linkEv) logs the click
    as GA4 pg_kofi {guide: <key>, where} (a data-kofi branch ahead of the outbound branch, so it is not counted as
    pg_outbound).
  * The Japan hub /japan (rebuilt by w73, share row from w85): one line between the share row and the footer,
    "Find PackSmart useful? ☕ Buy Packy a coffee", ?src=hub_japan, GA4 kofi_click {src: 'hub_japan'}.
  * The About page: the same line after the "Ready to plan your next trip?" box, before the footer, ?src=about,
    GA4 kofi_click {src: 'about'}.
  * The privacy policy: one sentence under "Payment Information" (Ko-fi handles the payment; we never see card
    details), and its "Last updated" moves to December 2, 2026 (once, when the sentence is first added).
The link opens in a new tab with rel="noopener" only: it is our own page, not a partner (no sponsored/nofollow,
no "(partner link)"). w97 keeps exactly ko-fi.com/packsmartapp (D61); w67 and w72 do not treat it as a partner.

Service workers: no cache name moves. The guides' workers are network-first, so the first online open fetches the
page with the line and refreshes the saved copy; offline the line is hidden anyway.

Run after w93 (the Pocket Guide restyle) and after w73/w85 (the hub), before w97 and w72:
    python3 tools/w119_kofi_support.py
Idempotent: each piece sits between markers (id="kofi", ps-kofi-css, ps-kofi-js, data-kofi) and a re-run replaces
it in place. Stops without writing anything if a page or an anchor it needs is not found exactly once.
"""
import json, os, re, sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
KOFI = "https://ko-fi.com/packsmartapp"
GUIDES = [g["key"] for g in json.load(open(os.path.join(ROOT, "tools", "pocket_guides.json"), encoding="utf-8"))["guides"]]


def die(msg):
    sys.exit("w119 aborted, nothing written: " + msg)


def once(s, needle, where):
    if s.count(needle) != 1:
        die("%s: anchor found %d times (need 1): %r" % (where, s.count(needle), needle[:80]))


def put(s, rx, block, anchor, before, where):
    """Replace the block matched by rx (a re-run), else insert it right before/after the anchor (asserted once)."""
    found = re.findall(rx, s, re.S)
    if len(found) > 1:
        die("%s: marker %r found %d times" % (where, rx[:40], len(found)))
    if found:
        return re.sub(rx, lambda m: block, s, count=1, flags=re.S)
    once(s, anchor, where)
    return s.replace(anchor, block + anchor if before else anchor + block, 1)


# ---- Pocket Guides --------------------------------------------------------------------------------------------
PG_CSS = ('<style id="ps-kofi-css">#kofi{margin-top:10px;text-align:center}#kofi[hidden]{display:none}'
          '#kofi a{color:#0a8f78;font-weight:800;text-decoration:underline;text-underline-offset:2px}</style>\n')
PG_JS = ('<script id="ps-kofi-js">(function(){var b=document.getElementById(\'kofi\');if(!b)return;'
         'function v(){b.hidden=!navigator.onLine;}v();window.addEventListener(\'online\',v);'
         'window.addEventListener(\'offline\',v);})();</script>\n')
LINKEV_ANCHOR = "    if(a.hasAttribute('data-xg')){"


def pg_line(key):
    return ('<p class="small" id="kofi" hidden>Found this useful? <a href="%s?src=pk_%s" target="_blank" rel="noopener" '
            'data-kofi="%s">&#9749; Buy Packy a coffee</a></p>\n' % (KOFI, key, key))


def pocket(key, s):
    w = key + "-pocket.html"
    s = put(s, r'<style id="ps-kofi-css">.*?</style>\n', PG_CSS, "</head>", True, w)
    s = put(s, r'<script id="ps-kofi-js">.*?</script>\n', PG_JS, "</body>", True, w)
    # the line: end of the Help tab (inside its last wrapper, after the sources note)
    line = pg_line(key)
    if 'id="kofi"' in s:
        n = len(re.findall(r'<p class="small" id="kofi"[^>]*>.*?</p>\n', s, re.S))
        if n != 1:
            die("%s: kofi line found %d times" % (w, n))
        s = re.sub(r'<p class="small" id="kofi"[^>]*>.*?</p>\n', lambda m: line, s, count=1, flags=re.S)
    else:
        once(s, 'id="p-help"', w)
        i = s.index('id="p-help"')
        j = s.find("</section>", i)
        if j < 0 or not s[:j].endswith("</div>\n"):
            die("%s: the Help tab does not end with </div> before </section>" % w)
        k = j - len("</div>\n")
        s = s[:k] + line + s[k:]
    # GA4: a Ko-fi click is pg_kofi, not pg_outbound
    ev = ("    if(a.hasAttribute('data-kofi')){ pgTrack('pg_kofi',{guide:a.getAttribute('data-kofi'),where:whereNow()}); return; }\n")
    s = put(s, r"    if\(a\.hasAttribute\('data-kofi'\)\)\{[^\n]*\n", ev, LINKEV_ANCHOR, True, w)
    return s


# ---- hub and About ------------------------------------------------------------------------------------------
def site_line(src, color):
    css = ('<style id="ps-kofi-css">.ps-kofi{max-width:760px;margin:0 auto 28px;padding:0 16px;text-align:center;'
           'font-size:.92rem;line-height:1.5;color:%s}.ps-kofi a{color:#0a8f78;font-weight:700;text-decoration:underline;'
           'text-underline-offset:2px}</style>\n' % color)
    p = ('<p class="ps-kofi" id="ps-kofi">Find PackSmart useful? <a href="%s?src=%s" target="_blank" rel="noopener" '
         'onclick="try{if(window.gtag)gtag(\'event\',\'kofi_click\',{src:\'%s\'});}catch(e){}">&#9749; Buy Packy a coffee</a></p>\n'
         % (KOFI, src, src))
    return css, p


def site(name, s, src, anchor, color):
    css, p = site_line(src, color)
    s = put(s, r'<style id="ps-kofi-css">.*?</style>\n', css, "</head>", True, name)
    s = put(s, r'<p class="ps-kofi" id="ps-kofi">.*?</p>\n', p, anchor, True, name)
    return s


# ---- privacy policy -----------------------------------------------------------------------------------------
def privacy(s):
    if 'id="kofi-privacy"' in s:
        return s
    a = ("When you book through a partner link, you pay the partner directly under their own privacy policy.</p>")
    once(s, a, "privacy-policy.html")
    s = s.replace(a, a[:-4] + ' <span id="kofi-privacy"></span>If you choose to buy Packy a coffee, Ko-fi handles the '
                  'payment on its own site and we never see your card details.</p>', 1)
    lu = re.findall(r"<p>Last updated: [A-Za-z]+ \d+, 20\d\d</p>", s)
    if len(lu) != 1:
        die("privacy-policy.html: Last updated line not found once")
    return s.replace(lu[0], "<p>Last updated: December 2, 2026</p>", 1)


def main():
    out = {}
    for key in GUIDES:
        f = os.path.join(PUB, key + "-pocket.html")
        if not os.path.exists(f):
            die("guide missing: " + f)
        out[f] = pocket(key, open(f, encoding="utf-8").read())
    f = os.path.join(PUB, "japan.html")
    out[f] = site("japan.html", open(f, encoding="utf-8").read(), "hub_japan", '<footer class="footer">', "#5a6378")
    f = os.path.join(PUB, "about.html")
    out[f] = site("about.html", open(f, encoding="utf-8").read(), "about", "<!-- FOOTER -->", "#6C757D")
    f = os.path.join(PUB, "privacy-policy.html")
    out[f] = privacy(open(f, encoding="utf-8").read())
    n = 0
    for f, s in out.items():
        if open(f, encoding="utf-8").read() != s:
            open(f, "w", encoding="utf-8").write(s)
            n += 1
    print("w119: Ko-fi line on %d guides, the hub and About; %d file(s) changed" % (len(GUIDES), n))


if __name__ == "__main__":
    main()
