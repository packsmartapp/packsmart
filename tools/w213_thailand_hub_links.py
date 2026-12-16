"""
w213: links into the /thailand hub (16 Dec 2026, B328, owner: "Do all four", the Thailand audit).
1. The Thailand travel guide and the Thailand 7-day itinerary (the two Thailand pages search sends people to) get
   - one green callout line before their first section heading: the hub's visa check, trip costs and Ask Packy,
     ?src=th_line, and
   - a "Thailand hub" card just before Related posts, like Japan's hub card (w79) in the Thai look: a drawn lotus,
     what the hub holds, one button; ?src=th_card. GA4 hub_card with status th_line / th_card.
2. /blog: a banner shown while the Thailand chip is picked, like Japan's (w73 jpHubBanner): ?src=blog_th.
Our own links only, no partner links, no prices. Each piece sits between ps-th-hub markers and is replaced whole, so
re-running is safe. w69 leaves the card and the line out of read times (the markers). Run after the page generators
that own the two articles (w172 for their look) and after w73 (it rebuilds the Japan banner on /blog):
python3 -I tools/w213_thailand_hub_links.py
"""
import os, re, sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
ARTICLES = ["thailand-travel-packing-guide", "thailand-7-day-itinerary-mid-range"]
GA = "try{if(window.gtag)gtag('event','hub_card',{event_category:'navigation',status:'%s',page_path:location.pathname});}catch(e){}"


def die(m):
    sys.exit("w213: " + m)


def put(s, start, end, block, anchor_re, where="before"):
    """Replace the marked block, or insert it at the anchor (exactly one match)."""
    if start in s:
        return re.sub(re.escape(start) + ".*?" + re.escape(end), lambda m: block, s, count=1, flags=re.S)
    m = list(re.finditer(anchor_re, s))
    if not m:
        die("anchor not found: " + anchor_re)
    i = m[0].start() if where == "before" else m[0].end()
    return s[:i] + block + "\n" + s[i:]


LOTUS = ('<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><circle cx="32" cy="32" r="31" fill="#fff4dc"/>'
         '<path d="M32 14c6 7 7 15 0 24-7-9-6-17 0-24z" fill="#E94560"/>'
         '<path d="M14 26c9 1 15 6 18 12-8 3-15 0-18-12zM50 26c-9 1-15 6-18 12 8 3 15 0 18-12z" fill="#f07a8f"/>'
         '<path d="M12 42c6-3 13-3 20-1 7-2 14-2 20 1-6 6-14 8-20 6-6 2-14 0-20-6z" fill="#00C9A7"/></svg>')

LS, LE = "<!--ps-th-hub-line:start-->", "<!--ps-th-hub-line:end-->"
LINE = (LS + '<p class="ps-th-line" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;'
        'border-radius:0 8px 8px 0;font-size:0.95rem;margin:20px 0;">Planning Thailand? Our '
        '<a href="/thailand?src=th_line" style="color:#0a8f78;font-weight:700;text-decoration:underline;" '
        'onclick="' + GA % "th_line" + '">Thailand hub</a> has the visa check, a trip cost calculator and Ask Packy.</p>' + LE)

CS, CE = "<!--ps-th-hub-card:start-->", "<!--ps-th-hub-card:end-->"
CARD = (CS + '<style>.thc{max-width:860px;margin:2.4rem auto 0;padding:0 1.25rem;box-sizing:border-box}'
        '.thc a{display:flex;gap:18px;align-items:center;padding:20px 22px;border-radius:20px;text-decoration:none!important;color:#0f0f23;'
        'background:linear-gradient(135deg,#fff8ec,#fdeef1);border:1.5px solid #f3c9a0;box-shadow:0 10px 28px rgba(233,69,96,.10);transition:transform .15s,box-shadow .15s}'
        '.thc a:hover,.thc a:focus-visible{transform:translateY(-2px);box-shadow:0 16px 36px rgba(233,69,96,.16)}'
        '.thc svg{width:76px;height:76px;flex:none}.thc-b{min-width:0}'
        '.thc small{display:block;font-size:.8rem;font-weight:700;color:#b5651d}'
        '.thc b{display:block;font-size:1.25rem;line-height:1.25;margin:2px 0 6px}'
        '.thc p{margin:0 0 10px;font-size:.95rem;color:#444;line-height:1.5}'
        '.thc-c{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 12px}.thc-c i{font-style:normal;font-size:.8rem;font-weight:600;'
        'padding:4px 10px;border-radius:999px;background:#fff;border:1px solid #f3c9a0;color:#7a4a1d}'
        '.thc-btn{display:inline-block;padding:9px 16px;border-radius:999px;background:#E94560;color:#fff;font-weight:700;font-size:.92rem}'
        '@media (max-width:600px){.thc a{flex-direction:column;align-items:flex-start;padding:18px}.thc svg{width:56px;height:56px}}</style>'
        '<aside class="thc" aria-label="The PackSmart Thailand hub"><a href="/thailand?src=th_card" onclick="' + GA % "th_card" + '">'
        + LOTUS + '<span class="thc-b"><small>The Thailand hub</small><b>Everything for your Thailand trip, in one place</b>'
        '<p>Check whether you need a visa, work out your trip costs, and ask Packy, our travel helper. '
        'Facts checked against official sources.</p>'
        '<span class="thc-c"><i>Visa check</i><i>Trip cost calculator</i><i>Bangkok airport Pocket Guides</i><i>Ask Packy</i></span>'
        '<span class="thc-btn">Open the Thailand hub &rarr;</span></span></a></aside>' + CE)

for slug in ARTICLES:
    p = os.path.join(PUB, "blog", slug + ".html")
    s = open(p, encoding="utf-8").read()
    s = put(s, LS, LE, LINE, r'<h2 id="')
    s = put(s, CS, CE, CARD, r'[ \t]*<div class="related-posts">')
    open(p, "w", encoding="utf-8").write(s)

# /blog: the Thailand banner beside Japan's
p = os.path.join(PUB, "blog.html")
s = open(p, encoding="utf-8").read()
BS, BE = "<!--ps-th-hub-banner:start-->", "<!--ps-th-hub-banner:end-->"
BANNER = (BS + '<div class="jp-hub-banner" id="thHubBanner" hidden><b>Going to Thailand?</b> The visa check, a trip cost '
          'calculator, Ask Packy and Pocket Guides for both Bangkok airports, all together. '
          '<a href="/thailand?src=blog_th">Open the Thailand hub &rarr;</a></div>'
          '<script>(function(){var bar=document.getElementById(\'countryBar\'),b=document.getElementById(\'thHubBanner\');'
          'if(!bar||!b)return;function sync(){b.hidden=!(!bar.hidden&&bar.querySelector(\'.cty-btn.active[data-country="thailand"]\'));}'
          'new MutationObserver(sync).observe(bar,{attributes:true,subtree:true,attributeFilter:[\'class\',\'hidden\']});sync();})();</script>' + BE)
if 'id="jpHubBanner"' not in s:
    die("Japan banner not found on blog.html (run w73 first)")
s = put(s, BS, BE, BANNER, r'<div class="jp-hub-banner" id="jpHubBanner"[^>]*>.*?</div>', where="after")
open(p, "w", encoding="utf-8").write(s)
print("w213 done")
