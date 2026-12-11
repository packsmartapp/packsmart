#!/usr/bin/env python3
"""
w166: SafetyWing campaign tags for visitors from our ads (7 Dec 2026, B125).

Why: the ad test for the cherry blossom page (B124) sends readers from the Philippines and Indonesia with
?src=ads_ph / ?src=ads_id. Without this, a SafetyWing purchase from an ad visitor carries the page's usual campaign
and the partner report cannot tell it from search traffic.

What it does, on the pages in PAGES: adds one small script before </body>. When the URL has src=ads_<code>
([a-z0-9_]{1,20}), it remembers the code for the tab (sessionStorage, so it holds if the reader moves to another
page in PAGES) and, at the moment a SafetyWing link is clicked, appends "---ads-<code>" to the link's campaign and
utm_campaign (a link with no campaign, such as the price widget's, gets "ari---ads-<code>"); since 8 Dec 2026 it
also appends "-ads-<code>" to the subid of the hanami tour links (arigatojapan.co.jp), so the tour partner's report
shows ad bookings apart; since 11 Dec 2026 (B180) "-ads-<code>" on the guided multi-day tour link's
utm_campaign (tourradar.com, e.g. ps-sakura-tours-ads-ph); and since 8 Dec 2026 a link to the trip cost calculator gets src=ads_<code>-<its own src>
(e.g. ads_ph-art_sakura), so the calculator (w86 counts ads_ codes as paid) still knows the reader came from the ad. A changed script replaces the old one on the page. Nothing changes for
anyone else: no ad code, no rewrite. Clicks only; nothing is stored beyond the tab, nothing is sent anywhere. Also adds one paragraph to the privacy policy
(id="adtag-privacy") after the ads paragraph from w133.

Idempotent (marker ps-adtag). Run at the end of the chain, after w137, and after a generator rebuilds a page in
PAGES:  python3 tools/w166_ad_campaign_tags.py
"""
import os, re, sys

PUB = os.path.join(os.getcwd(), "public")
PAGES = [
    "blog/japan-cherry-blossoms-2027.html",
    "blog/do-i-need-a-visa-for-japan.html",
]
MARK = "<!-- ps-adtag -->"
JS = MARK + """<script>(function(){var k='psAdSrc',c=null;try{var m=/[?&]src=ads_([a-z0-9_]{1,20})(?:&|#|$)/.exec(location.search+'&');if(m){c=m[1];sessionStorage.setItem(k,c);}else{c=sessionStorage.getItem(k);}}catch(e){}
if(!c)return;var tag='ads-'+c.replace(/_/g,'-');
function fix(e){var a=e.target&&e.target.closest&&e.target.closest('a[href*="safetywing.com"],a[href*="arigatojapan.co.jp"],a[href*="tourradar.com"],a[href*="/japan-budget"]');if(!a||a.dataset.psAd)return;try{var u=new URL(a.href,location.href);if(u.hostname===location.hostname&&u.pathname==='/japan-budget'){var s0=u.searchParams.get('src')||'';u.searchParams.set('src',('ads_'+c+(s0?'-'+s0:'')).slice(0,40));}else if(/safetywing\\.com$/.test(u.hostname)){['campaign','utm_campaign'].forEach(function(p){var v=u.searchParams.get(p);u.searchParams.set(p,v?v+'---'+tag:'ari---'+tag);});}else if(/tourradar\\.com$/.test(u.hostname)){var w=u.searchParams.get('utm_campaign');u.searchParams.set('utm_campaign',w?w+'-'+tag:tag);}else{var v=u.searchParams.get('subid');u.searchParams.set('subid',v?v+'-'+tag:tag);}a.href=u.toString();a.dataset.psAd='1';}catch(x){}}
document.addEventListener('click',fix,true);document.addEventListener('auxclick',fix,true);document.addEventListener('contextmenu',fix,true);})();</script>
"""

def die(m):
    sys.exit("w166 aborted: " + m)

for rel in PAGES:
    p = os.path.join(PUB, rel)
    if not os.path.exists(p):
        die("missing " + rel)
    s = open(p, encoding="utf-8").read()
    if MARK in s:
        i = s.index(MARK); j = s.index("</script>", i) + len("</script>\n")
        if s[i:j] == JS:
            continue
        s = s[:i] + s[j:]
    if s.count("</body>") != 1:
        die("no single </body> in " + rel)
    s = s.replace("</body>", JS + "</body>")
    open(p, "w", encoding="utf-8").write(s)
    print("w166: tagged", rel)

PRIV = os.path.join(PUB, "privacy-policy.html")
ANCHOR = 'Google handles ad clicks under its own privacy policy.</p>'
PARA = ('\n    <p id="adtag-privacy">If you arrive on our cherry blossom or Japan visa page from one of our ads, the page notes the '
        'ad\'s code (from our own link, such as &ldquo;ads_ph&rdquo;) for as long as that browser tab is open, and adds it to '
        'the travel medical insurance, hanami tour or guided tour link you click, so the partner\'s report shows which ad a booking came from, '
        'and to the link to our trip cost calculator, which then notes the visit as one from an ad as described above. It does '
        'not identify you, is not sent to us, and is gone when you close the tab.</p>')
ps = open(PRIV, encoding="utf-8").read()
ps = re.sub(r'\n\s*<p id="adtag-privacy">.*?</p>', '', ps, flags=re.S)
if PARA not in ps:
    if ps.count(ANCHOR) != 1:
        die("privacy policy anchor not found once")
    open(PRIV, "w", encoding="utf-8").write(ps.replace(ANCHOR, ANCHOR + PARA))
    print("w166: privacy policy paragraph added")

for rel in PAGES:
    if MARK not in open(os.path.join(PUB, rel), encoding="utf-8").read():
        die("marker missing in " + rel)
print("w166 done")
