"""
w219: links into the /south-korea hub (17 Dec 2026, B342, owner: "Add Korea hub links"), like w213 for Thailand.
1. The South Korea travel guide gets
   - one green callout line before its first section heading: the hub's K-ETA, Incheon-to-Seoul and Ask Packy,
     ?src=kr_line, and
   - a "South Korea hub" card just before Related posts, in the hub's colours (a drawn window-lattice mark);
     ?src=kr_card. GA4 hub_card with status kr_line / kr_card.
   - (B348) a green callout line at the end of the "Money and Costs" section, before "Must-Have Apps", to the trip
     cost calculator /south-korea-budget; ?src=kr_budget_line, GA4 hub_card status kr_budget_line.
2. /blog: a banner shown while the South Korea chip is picked, like Japan's and Thailand's: ?src=blog_kr.
(The home map's Korea label and card come from w180 and tools/home_map_places.json.)
Our own links only, no partner links, no prices. Each piece sits between ps-kr-hub markers and is replaced whole, so
re-running is safe. Run after the guide's generators (w172 for its look) and after w73 and w213 (the /blog banners):
python3 -I tools/w219_korea_hub_links.py
"""
import os, re, sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
GA = "try{if(window.gtag)gtag('event','hub_card',{event_category:'navigation',status:'%s',page_path:location.pathname});}catch(e){}"


def die(m):
    sys.exit("w219: " + m)


def put(s, start, end, block, anchor_re, where="before"):
    if start in s:
        return re.sub(re.escape(start) + ".*?" + re.escape(end), lambda m: block, s, count=1, flags=re.S)
    m = list(re.finditer(anchor_re, s, flags=re.S))
    if not m:
        die("anchor not found: " + anchor_re)
    i = m[0].start() if where == "before" else m[0].end()
    return s[:i] + block + "\n" + s[i:]


MARK = ('<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><circle cx="32" cy="32" r="31" fill="#eef2f8"/>'
        '<rect x="14" y="14" width="36" height="36" rx="3" fill="none" stroke="#1f4e8c" stroke-width="3.5"/>'
        '<path d="M32 14v36M14 32h36M14 23h9M41 23h9M14 41h9M41 41h9M23 14v9M23 41v9M41 14v9M41 41v9" stroke="#1f4e8c" stroke-width="2.5"/>'
        '<circle cx="32" cy="32" r="6" fill="#c8312f"/></svg>')

LS, LE = "<!--ps-kr-hub-line:start-->", "<!--ps-kr-hub-line:end-->"
LINE = (LS + '<p class="ps-kr-line" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;'
        'border-radius:0 8px 8px 0;font-size:0.95rem;margin:20px 0;">Planning South Korea? Our '
        '<a href="/south-korea?src=kr_line" style="color:#0a8f78;font-weight:700;text-decoration:underline;" '
        'onclick="' + GA % "kr_line" + '">South Korea hub</a> has the K-ETA rules, Incheon to Seoul and Ask Packy.</p>' + LE)

CS, CE = "<!--ps-kr-hub-card:start-->", "<!--ps-kr-hub-card:end-->"
CARD = (CS + '<style>.krc{max-width:860px;margin:2.4rem auto 0;padding:0 1.25rem;box-sizing:border-box}'
        '.krc a{display:flex;gap:18px;align-items:center;padding:20px 22px;border-radius:20px;text-decoration:none!important;color:#0f0f23;'
        'background:linear-gradient(135deg,#f4f7fc,#fbeeee);border:1.5px solid #c9d6ea;box-shadow:0 10px 28px rgba(31,78,140,.10);transition:transform .15s,box-shadow .15s}'
        '.krc a:hover,.krc a:focus-visible{transform:translateY(-2px);box-shadow:0 16px 36px rgba(31,78,140,.16)}'
        '.krc svg{width:76px;height:76px;flex:none}.krc-b{min-width:0}'
        '.krc small{display:block;font-size:.8rem;font-weight:700;color:#1f4e8c}'
        '.krc b{display:block;font-size:1.25rem;line-height:1.25;margin:2px 0 6px}'
        '.krc p{margin:0 0 10px;font-size:.95rem;color:#444;line-height:1.5}'
        '.krc-c{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 12px}.krc-c i{font-style:normal;font-size:.8rem;font-weight:600;'
        'padding:4px 10px;border-radius:999px;background:#fff;border:1px solid #c9d6ea;color:#173a6a}'
        '.krc-btn{display:inline-block;padding:9px 16px;border-radius:999px;background:#E94560;color:#fff;font-weight:700;font-size:.92rem}'
        '@media (max-width:600px){.krc a{flex-direction:column;align-items:flex-start;padding:18px}.krc svg{width:56px;height:56px}}</style>'
        '<aside class="krc" aria-label="The PackSmart South Korea hub"><a href="/south-korea?src=kr_card" onclick="' + GA % "kr_card" + '">'
        + MARK + '<span class="krc-b"><small>The South Korea hub</small><b>Everything for your Korea trip, in one place</b>'
        '<p>Who needs a K-ETA or a visa, getting from Incheon to Seoul, T-money and the KTX, and Packy, our travel helper. '
        'Facts checked against official sources.</p>'
        '<span class="krc-c"><i>K-ETA and visas</i><i>Incheon to Seoul</i><i>Subway and KTX</i><i>Ask Packy</i></span>'
        '<span class="krc-btn">Open the South Korea hub &rarr;</span></span></a></aside>' + CE)

BS2, BE2 = "<!--ps-kr-budget-line:start-->", "<!--ps-kr-budget-line:end-->"
BLINE = (BS2 + '<p class="ps-kr-line" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;'
         'border-radius:0 8px 8px 0;font-size:0.95rem;margin:20px 0;">&#128176; What will your trip cost? Our '
         '<a href="/south-korea-budget?src=kr_budget_line" style="color:#0a8f78;font-weight:700;text-decoration:underline;" '
         'onclick="' + GA % "kr_budget_line" + '">South Korea trip cost calculator</a> adds up the palaces, N Seoul Tower, '
         'the airport train and the rail and subway passes at their official prices, plus your own hotel and food.</p>' + BE2)

p = os.path.join(PUB, "blog", "south-korea-travel-packing-guide.html")
s = open(p, encoding="utf-8").read()
s = put(s, LS, LE, LINE, r'<h2 id="')
s = put(s, CS, CE, CARD, r'[ \t]*<div class="related-posts">')
s = put(s, BS2, BE2, BLINE, r'<h2 id="must-have-apps">')
open(p, "w", encoding="utf-8").write(s)

p = os.path.join(PUB, "blog.html")
s = open(p, encoding="utf-8").read()
BS, BE = "<!--ps-kr-hub-banner:start-->", "<!--ps-kr-hub-banner:end-->"
BANNER = (BS + '<div class="jp-hub-banner" id="krHubBanner" hidden><b>Going to South Korea?</b> The K-ETA rules, Incheon to '
          'Seoul, the subway and KTX, and Ask Packy, all together. '
          '<a href="/south-korea?src=blog_kr">Open the South Korea hub &rarr;</a></div>'
          '<script>(function(){var bar=document.getElementById(\'countryBar\'),b=document.getElementById(\'krHubBanner\');'
          'if(!bar||!b)return;function sync(){b.hidden=!(!bar.hidden&&bar.querySelector(\'.cty-btn.active[data-country="south-korea"]\'));}'
          'new MutationObserver(sync).observe(bar,{attributes:true,subtree:true,attributeFilter:[\'class\',\'hidden\']});sync();})();</script>' + BE)
if "<!--ps-th-hub-banner:end-->" not in s:
    die("the Thailand banner was not found on blog.html (run w213 first)")
s = put(s, BS, BE, BANNER, re.escape("<!--ps-th-hub-banner:end-->"), where="after")
open(p, "w", encoding="utf-8").write(s)
print("w219 done")
