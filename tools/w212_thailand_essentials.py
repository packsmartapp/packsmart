"""
w212: a Thailand card on Travel Essentials (16 Dec 2026, B326, owner: "Do both", the Thailand audit: Travel Essentials
did not link /thailand). One card at the top of the Airports section, before the Japan airport cards: the Thailand hub
(visa check, trip costs, Ask Packy) and the two Bangkok airport Pocket Guides (Suvarnabhumi, Don Mueang). Our own links
only, no partner links. ?src=essentials; GA4 hub_card with from=essentials_th.
Idempotent: the block sits between <!--ps-th-essentials:start--> and <!--ps-th-essentials:end--> and is replaced on
each run. Run: python3 -I tools/w212_thailand_essentials.py (after any script that rebuilds travel-essentials.html,
then w69 is not needed: the page has no read time of its own).
"""
import os, re, sys

ROOT = os.getcwd()
PAGE = os.path.join(ROOT, "public", "travel-essentials.html")
START, END = "<!--ps-th-essentials:start-->", "<!--ps-th-essentials:end-->"

for k in ("thailand", "bkk-pocket", "dmk-pocket", "hkt-pocket", "cnx-pocket"):
    if not os.path.isfile(os.path.join(ROOT, "public", k + ".html")):
        sys.exit("w212: missing /%s" % k)

LOTUS = ('<svg class="te-th-ic" viewBox="0 0 64 64" aria-hidden="true" focusable="false">'
         '<circle cx="32" cy="32" r="31" fill="#fff4dc"/>'
         '<path d="M32 14c6 7 7 15 0 24-7-9-6-17 0-24z" fill="#E94560"/>'
         '<path d="M14 26c9 1 15 6 18 12-8 3-15 0-18-12zM50 26c-9 1-15 6-18 12 8 3 15 0 18-12z" fill="#f07a8f"/>'
         '<path d="M12 42c6-3 13-3 20-1 7-2 14-2 20 1-6 6-14 8-20 6-6 2-14 0-20-6z" fill="#00C9A7"/></svg>')

BLOCK = START + (
    '<style>.te-th{display:flex;gap:16px;align-items:center;margin:0 0 22px;padding:18px 20px;border-radius:16px;'
    'background:linear-gradient(135deg,#fff8ec,#fdeef1);border:1.5px solid #f3c9a0}'
    '.te-th-ic{width:56px;height:56px;flex:none}.te-th-b{min-width:0;flex:1}'
    '.te-th-k{display:block;font-size:.78rem;font-weight:700;color:#b5651d;letter-spacing:.02em}'
    '.te-th h3{margin:2px 0 4px;font-size:1.2rem;color:#0f0f23}.te-th p{margin:0 0 10px;font-size:.95rem;color:#444;line-height:1.5}'
    '.te-th-l{display:flex;flex-wrap:wrap;gap:8px}'
    '.te-th-l a{display:inline-flex;align-items:center;padding:8px 14px;border-radius:999px;font-weight:700;font-size:.9rem;'
    'text-decoration:none;border:1.5px solid #E94560;color:#E94560;background:#fff}'
    '.te-th-l a.te-th-main{background:#E94560;color:#fff}.te-th-l a:hover{background:#c9304a;border-color:#c9304a;color:#fff}'
    '@media (max-width:600px){.te-th{align-items:flex-start;padding:16px}.te-th-ic{width:44px;height:44px}}</style>'
    '<div class="te-th" data-ps-hub="thailand">' + LOTUS + '<div class="te-th-b"><span class="te-th-k">Thailand</span>'
    '<h3>Going to Thailand?</h3>'
    '<p>The visa check, a trip cost calculator and Ask Packy in one place, plus Pocket Guides for the Bangkok, Phuket and Chiang Mai airports. '
    'No app, works offline.</p>'
    '<div class="te-th-l"><a class="te-th-main" href="/thailand?src=essentials">Open the Thailand hub &rarr;</a>'
    '<a href="/bkk-pocket?src=essentials">Suvarnabhumi (BKK)</a><a href="/dmk-pocket?src=essentials">Don Mueang (DMK)</a><a href="/hkt-pocket?src=essentials">Phuket (HKT)</a><a href="/cnx-pocket?src=essentials">Chiang Mai (CNX)</a></div>'
    '</div></div>'
    '<script>(function(){var b=document.querySelector(\'.te-th\');if(b)b.addEventListener(\'click\',function(e){'
    'var a=e.target.closest(\'a\');if(a&&window.gtag)gtag(\'event\',\'hub_card\',{from:\'essentials_th\',link:a.getAttribute(\'href\')})})})();</script>'
) + END

s = open(PAGE).read()
if START in s:
    s = re.sub(re.escape(START) + ".*?" + re.escape(END), lambda m: BLOCK, s, count=1, flags=re.S)
else:
    anchor = '<p class="te-sub">Plain-English guides to getting through big airports, step by step.</p>'
    if s.count(anchor) != 1:
        sys.exit("w212: Airports intro not found once")
    s = s.replace(anchor, anchor + "\n        " + BLOCK, 1)
open(PAGE, "w").write(s)
print("w212 done")
