#!/usr/bin/env python3
"""
w175: the Meta pixel on the site's pages, for measuring and retargeting our Facebook and Instagram ads (11 Dec 2026, owner:
"pixels let me re-target, this is basic").

What it adds, before </head> of every page in public/*.html and public/blog/*.html (not the Pocket Guides, which must work
offline, and not share.html), between <!-- ps-meta-pixel:start --> and <!-- ps-meta-pixel:end -->:
  - Meta's standard pixel code with the ID from tools/meta_pixel.json, PageView on every page;
  - "Lead" when a reader says yes to our trip tips (a successful POST to /api/email-chat with update and tips: the
    "Yes please" or "Yes, remind me" after an email), the real lead, since only that adds them to the list. Only where it came
    from (budget, words, guide-narita, ...) goes with it;
  - a custom "EmailSent" when a reader sends themselves something by email (a successful POST that is not that follow-up:
    Packy's chat, the cat's words, the budget, the checklist, the winter list, the visa check, a guide), a step before the
    lead. Only the kind (budget, checklist, ...) goes with it. Never the address or what was written, for either;
  - a custom "PartnerClick" when a reader taps a partner link (rel sponsored), with only the block's placement slug and the
    link's domain (14 Dec 2026, B295), so a Meta audience of partner-link clickers can be built;
  - nothing on any other address than the live site (previews, local test runs; 14 Dec 2026, B296);
  - nothing at all for a browser set to a European time zone (Europe/...), where the law asks for consent first.
And a paragraph in the privacy policy (id="meta-pixel-privacy") after the ad-tag paragraph.

Until tools/meta_pixel.json has a pixel ID it changes nothing and says so. Idempotent: a page that has the block gets it
replaced with the current one (so a new ID or wording is one re-run). Fails if a page has no single </head> line.
Run after w166:  python3 tools/w175_meta_pixel.py
"""
import glob, json, os, re, sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
CFG = os.path.join(ROOT, "tools", "meta_pixel.json")
pid = (json.load(open(CFG, encoding="utf-8")).get("pixel_id") or "").strip()
if not pid:
    print("!" * 70 + "\nw175 WARNING: NO META PIXEL ON THE SITE. tools/meta_pixel.json has no pixel_id, so Meta ads\n"
          "cannot measure or optimise. Ask the owner for the ID (Events Manager > Data sources).\n" + "!" * 70)
    sys.exit(0)
assert re.fullmatch(r"\d{10,20}", pid), "pixel_id must be the number from Meta Events Manager"

START, END = "<!-- ps-meta-pixel:start -->", "<!-- ps-meta-pixel:end -->"
BLOCK = START + """<script>(function(){var tz='';try{tz=Intl.DateTimeFormat().resolvedOptions().timeZone||'';}catch(e){}if(/^Europe\\//.test(tz))return;if(!/^(www\\.)?packsmartapp\\.com$/.test(location.hostname))return;
!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init','%s');fbq('track','PageView');
var of=window.fetch;if(!of)return;window.fetch=function(u,o){var p=of.apply(this,arguments);try{if(String(u).indexOf('/api/email-chat')>=0&&o&&o.method==='POST'){var bd=JSON.parse(o.body||'{}');var tip=bd.update===true&&bd.tips===true;if(bd.email&&(tip||!bd.update)){var k=String(tip?(bd.from||'chat'):(bd.kind||'chat')).replace(/[^a-z_-]/g,'').slice(0,30);p.then(function(r){return r.clone().json();}).then(function(j){if(j&&j.ok){if(tip)fbq('track','Lead',{content_name:k});else fbq('trackCustom','EmailSent',{content_name:k});}}).catch(function(){});}}}catch(e){}return p;};})();
document.addEventListener('click',function(e){try{var a=e.target.closest&&e.target.closest('a[rel~="sponsored"]');if(!a||!window.fbq)return;var pl=a.closest('[data-ps-placement]'),h='';try{h=new URL(a.href,location.href).hostname.replace(/^www\\./,'');}catch(x){}fbq('trackCustom','PartnerClick',{content_name:String(pl?pl.getAttribute('data-ps-placement'):'link').slice(0,60),content_category:h.slice(0,60)});}catch(x){}},true);</script>""" % pid + END

pages = [p for p in sorted(glob.glob(os.path.join(PUB, "*.html")) + glob.glob(os.path.join(PUB, "blog", "*.html")))
         if not p.endswith("-pocket.html") and os.path.basename(p) != "share.html"]
changed = 0
for p in pages:
    s = open(p, encoding="utf-8").read()
    if START in s:
        new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: BLOCK, s, count=1, flags=re.S)
    else:
        heads = list(re.finditer(r"(?m)^[ \t]*</head>", s))   # the real one, not '</head>' inside a script string
        if not heads:   # w226 may have put its CSS on the same line, just before </head> (18 Dec 2026): use that line's start
            heads = [h for h in re.finditer(r"(?m)^<style id=\"ps-jpsec-css\">[^\n]*</head>", s)]
        assert len(heads) == 1, "no single </head> line in " + p
        new = s[:heads[0].start()] + BLOCK + "\n" + s[heads[0].start():]
    if new != s:
        open(p, "w", encoding="utf-8").write(new); changed += 1

PRIV = os.path.join(PUB, "privacy-policy.html")
pv = open(PRIV, encoding="utf-8").read()
para = ('<p id="meta-pixel-privacy">Our pages load Meta&rsquo;s pixel, a small script from Meta (Facebook and Instagram), '
            'except in browsers set to a European time zone. It tells Meta that a browser visited our pages and, when you send '
            'yourself something from our site by email, say yes to our trip tips or tap a partner link, that this happened and what kind of thing it '
            'was (such as a budget, a checklist or an eSIM link), never your email address, what you wrote or what you buy. We use it to measure our Facebook and Instagram ads and to '
            'show our ads again to people who visited. Meta&rsquo;s own privacy policy and cookies apply; you can control the ads '
            'you see in your Facebook or Instagram ad settings.</p>')
m = re.search(r'<p id="meta-pixel-privacy">.*?</p>', pv, flags=re.S)
if m:
    new = pv[:m.start()] + para + pv[m.end():]
else:
    anchor = '<p id="adtag-privacy">'
    assert pv.count(anchor) == 1
    i = pv.index("</p>", pv.index(anchor)) + 4
    new = pv[:i] + "\n    " + para + pv[i:]
if new != pv:
    open(PRIV, "w", encoding="utf-8").write(new); changed += 1
for p in pages:
    assert open(p, encoding="utf-8").read().count(START) == 1, p
print("w175 done: %d files changed, pixel on %d pages." % (changed, len(pages)))
