#!/usr/bin/env python3
"""
w143: "Email me this guide" on the Pocket Guides (owner, 4 Dec 2026, from tester feedback: capture the email at the moment
of highest intent; D58: a reader may email themselves what they used on the site). Started with Narita and Haneda; all 17
guides since 4 Dec 2026 (a new guide: add the key to GUIDES and its facts, blurb and icon to api/_guide_mail.js).

What it does, for each guide in GUIDES:
  1. Checks api/_guide_mail.js against the guide: every sentence of every fact (split on ". ") and every label must be in
     the guide's own text (tags removed, entities decoded, the JS string joins undone). A guide change that drops or
     rewords a fact stops here, so the email never says something the guide does not.
  2. Puts a card at the end of the Find tab: at load it moves itself after the planner card and any food-tours line, and
     the "Follow PackSmart" row (w128), which also moves itself to the end, then follows it: the key facts, the guide's link and our 7-day route by email, one email and nothing else unless the reader
     ticks the separate trip-tips box. Online only (hidden offline, like the Ko-fi and social rows). Drawn like the
     guide's tiles (w93 skin). It posts kind 'guide' to /api/email-chat; a ticked box then sends the same "Yes please"
     update the other emails use (from guide-<key>). GA4 via pgTrack: pg_email with step open (first tap in the field)
     or sent.

Idempotent: the card sits between <!-- ps-pg-email --> markers and is replaced on a re-run. Asserting: stops without
writing if a fact is not in the guide or an anchor is not found exactly once. Run after w128:
    python3 tools/w143_pocket_email.py
"""
import html, os, re, subprocess, sys, json

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
GUIDES = ["narita", "haneda", "kix", "new-chitose", "tokyo", "shinjuku", "shibuya", "ueno", "kyoto", "osaka", "sapporo",
          "hiroshima", "hakata", "kanazawa", "takayama", "nagoya", "miyajima"]
# (16 Dec 2026, B310) the two Bangkok airport guides (tools/w207, w208): Thailand trip tips, the Thailand 7-day route, the
# card in the guides' own red-and-gold look at the end of the Thai words tab (marker from tools/th_pocket.py). Run after w207 and w208.
THAI = ["bkk", "dmk", "hkt", "cnx"]
ANCHOR_TH = "<!-- ps-pg-email-slot -->"
START, END = "<!-- ps-pg-email -->", "<!-- /ps-pg-email -->"
ANCHOR = "<!-- ps-social-find -->"
DEFAULT_BLURB = "ATMs, trains to Tokyo, last trains, help numbers"   # Narita and Haneda; the others set blurb in api/_guide_mail.js
OUR_LABELS = {"Stations", "Terminal 1", "Terminal 2", "Terminal 3"}   # our own row headings; every other label is the guide's


def die(msg):
    sys.exit("w143 aborted, nothing written: " + msg)


# the facts, read through node so the check sees exactly what the email sends
js = ("import('" + os.path.join(ROOT, "api", "_guide_mail.js").replace("\\", "/") + "').then(m=>"
      "process.stdout.write(JSON.stringify({g:m.GUIDES,s:m.SECTIONS,r:m.ROUTE,rt:m.ROUTE_TH})))")
try:
    data = json.loads(subprocess.run(["node", "--input-type=module", "-e", js], capture_output=True, text=True, check=True).stdout)
except Exception as e:
    die("could not read api/_guide_mail.js: %s" % e)


def plain(s):
    s = re.sub(r"'\s*\+\s*'", "", s)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s).replace("\\'", "'")
    s = re.sub(r"\s+", " ", s)
    return re.sub(r" ([,.;:])", r"\1", s)   # "B1F <b>,</b>" leaves "B1F ," once the tags go


# the 7-day route must be the itinerary's own day headings
itin = plain(open(os.path.join(PUB, "blog", "japan-7-day-itinerary-budget.html"), encoding="utf-8").read())
for d in data["r"]:
    if d not in itin:
        die("7-day route line not in the itinerary: %r" % d)
itin_th = plain(open(os.path.join(PUB, "blog", "thailand-7-day-itinerary-mid-range.html"), encoding="utf-8").read())
for d in data["rt"]:
    if d not in itin_th:
        die("Thailand 7-day route line not in the itinerary: %r" % d)

CSS = ('<style id="ps-pg-email-css">'
       '#psEmail{margin:16px 0 6px;padding:14px 16px;background:#fff;border:2px solid #1f2937;border-radius:20px;box-shadow:0 3px 0 #1f2937;color:#1f2937}'
       '#psEmail[hidden],#psEmail [hidden]{display:none!important}'
       '#psEmail h3{margin:0;font-family:"Fredoka","Nunito",sans-serif;font-weight:600;font-size:1.1rem;color:#1f2937}'
       '#psEmail .pe-l{margin:4px 0 10px;font-size:.9rem;line-height:1.45;color:#4b5563}'
       '#psEmail form{display:flex;gap:8px}'
       '#psEmail input[type=email]{flex:1;min-width:0;padding:10px 12px;border:2px solid #1f2937;border-radius:12px;font:inherit;font-size:1rem;background:#fff;color:#1f2937}'
       '#psEmail button{flex:none;padding:0 14px;min-height:44px;border:2px solid #1f2937;border-radius:12px;background:#FACC15;color:#1f2937;'
       'font-family:"Fredoka","Nunito",sans-serif;font-weight:600;font-size:1rem;box-shadow:0 2px 0 #1f2937;cursor:pointer}'
       '#psEmail button:disabled{opacity:.6}'
       '#psEmail label{display:flex;gap:8px;align-items:flex-start;margin-top:10px;font-size:.86rem;line-height:1.4;color:#4b5563}'
       '#psEmail label input{margin-top:2px;width:18px;height:18px;flex:none}'
       '#psEmail .pe-ok{margin:8px 0 0;font-size:.92rem;line-height:1.45;color:#0a6b5a;font-weight:700}'
       '#psEmail .pe-err{margin:8px 0 0;font-size:.9rem;color:#b3261e;font-weight:700}'
       '#psEmail .pe-sm{margin:8px 0 0;font-size:.78rem;color:#6b7280}'
       '#psEmail .pe-sm a{color:#6b7280}'
       '</style>\n')
# the Bangkok guides' look (tools/th_pocket.py: --deep, --red, --line)
CSS_TH = CSS.replace('id="ps-pg-email-css">', 'id="ps-pg-email-css">'
                     '#psEmail{border-color:var(--line)!important;box-shadow:none!important;color:var(--ink)!important}'
                     '#psEmail h3{color:var(--deep)!important}'
                     '#psEmail input[type=email]{border-color:var(--line)!important}'
                     '#psEmail button{background:var(--red)!important;color:#fff!important;border-color:var(--red)!important;box-shadow:none!important}', 1)


def card(key, g):
    name = g["name"]
    th = g.get("country") == "thailand"
    land = "Thailand" if th else "Japan"
    return (START + '\n<section id="psEmail" data-guide="%s" hidden aria-labelledby="psEmailH">'
            '<h3 id="psEmailH"><span aria-hidden="true">&#9993;&#65039;</span> Email me this guide</h3>'
            '<p class="pe-l">%s&rsquo;s key facts (%s), the guide&rsquo;s link, and our '
            '7-day ' + land + ' route%s. One email, nothing else unless you tick below.</p>'
            '<form novalidate><label for="psEmailIn" style="position:absolute;left:-9999px;margin:0">Your email address</label>'
            '<input type="email" id="psEmailIn" autocomplete="email" inputmode="email" placeholder="you@example.com" maxlength="254" required>'
            '<button type="submit">Email me</button></form>'
            '<label><input type="checkbox" id="psEmailTips"> Yes please, also send me ' + land + ' trip tips now and then. Unsubscribe any time.</label>'
            '<div id="psEmailMsg" aria-live="polite"></div>'
            '<p class="pe-sm">We use your email only for what you ask for here. <a href="/privacy-policy#guide-email-privacy">Privacy</a></p>'
            '<script>(function(){var w=document.getElementById("psEmail"),f=w.querySelector("form"),i=document.getElementById("psEmailIn"),'
            'c=document.getElementById("psEmailTips"),m=document.getElementById("psEmailMsg"),b=f.querySelector("button"),k=w.getAttribute("data-guide"),seen=0;'
            'function mv(){if(w.parentNode)w.parentNode.appendChild(w);}if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",mv);else mv();'
            'function v(){w.hidden=!navigator.onLine;}v();addEventListener("online",v);addEventListener("offline",v);'
            'function tr(s){try{if(window.pgTrack)pgTrack("pg_email",{step:s,from:k});}catch(e){}}'
            'function esc(s){return String(s).replace(/[&<>"]/g,function(x){return{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[x];});}'
            'function post(o){return fetch("/api/email-chat",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(o)}).then(function(r){return r.json();});}'
            'i.addEventListener("focus",function(){if(!seen){seen=1;tr("open");}});'
            'f.addEventListener("submit",function(e){e.preventDefault();var a=i.value.trim();'
            'if(!/^[^\\s@]+@[^\\s@]+\\.[a-z]{2,}$/i.test(a)){m.innerHTML=\'<p class="pe-err">Please check your email address.</p>\';i.focus();return;}'
            'b.disabled=true;m.innerHTML=\'<p class="pe-sm">Sending&hellip;</p>\';var tips=c.checked;'
            'post({kind:"guide",guide:k,country:"' + land.lower() + '",email:a}).then(function(r){'
            'if(!r||!r.ok){b.disabled=false;m.innerHTML=\'<p class="pe-err">\'+esc((r&&r.error)||"Sorry, the email could not be sent. Please try again later.")+"</p>";return;}'
            'tr("sent");f.hidden=true;c.parentNode.hidden=true;'
            'm.innerHTML=\'<p class="pe-ok">Sent to \'+esc(a)+" &#10003; Check your inbox (and the spam folder, just in case).</p>";'
            'if(tips)post({update:true,tips:true,from:"guide-"+k,country:"' + land.lower() + '",email:a}).then(function(r){'
            'm.innerHTML+=r&&r.ok?\'<p class="pe-ok">And you are on the trip tips list. Unsubscribe any time.</p>\':\'<p class="pe-err">The trip tips signup did not work. Please try again later.</p>\';},function(){});'
            '},function(){b.disabled=false;m.innerHTML=\'<p class="pe-err">No connection. Please try again when you have signal.</p>\';});});'
            '})();</script></section>\n' + END + '\n') % (key, html.escape(name), html.escape(g.get("blurb", DEFAULT_BLURB)),
                                            " (Tokyo, Kyoto, Osaka)" if g.get("far") else "")


out = {}
for key in GUIDES + THAI:
    g = data["g"].get(key)
    th = key in THAI
    if th != ((g or {}).get("country") == "thailand"):
        die("%s: country in api/_guide_mail.js does not match THAI" % key)
    if not g:
        die("api/_guide_mail.js has no %s guide" % key)
    p = os.path.join(PUB, key + "-pocket.html")
    s = open(p, encoding="utf-8").read()
    t = plain(s)
    m = re.search(r"Checked (\d+) (\w+) (\d{4})", t)
    if not m or not g["checked"].startswith(m.group(1) + " " + m.group(2)[:3]) or not g["checked"].endswith(m.group(3)):
        die("%s: the checked date %r does not match the guide's %r" % (key, g["checked"], m.group(0) if m else None))
    for sec, label, text in g["facts"]:
        if sec not in data["s"]:
            die("%s: unknown section %r" % (key, sec))
        if label and label not in OUR_LABELS and label not in t:
            die("%s: label not in the guide: %r" % (key, label))
        for part in re.split(r"(?<=\.) ", text):
            part = part.rstrip(".")
            if part and part not in t:
                die("%s: fact not in the guide: %r" % (key, part))
    blk = card(key, g)
    css = CSS_TH if th else CSS
    if '<style id="ps-pg-email-css">' in s:   # replace it where it is (later scripts add styles after it)
        s2 = re.sub(r'<style id="ps-pg-email-css">.*?</style>\n', lambda _m: css, s, count=1, flags=re.S)
    else:
        if s.count("</head>") != 1:
            die(key + ": </head> not found once")
        s2 = s.replace("</head>", css + "</head>", 1)
    if START in s2:
        if s2.count(START) != 1 or s2.count(END) != 1:
            die(key + ": card markers not found once")
        s2 = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n", lambda _m: blk, s2, count=1, flags=re.S)
    else:
        anc = ANCHOR_TH if th else ANCHOR
        if s2.count(anc) != 1:
            die("%s: the anchor %s found %d times" % (key, anc, s2.count(anc)))
        s2 = s2.replace(anc, blk + anc, 1)
    out[p] = (s, s2)

# the privacy policy: one clause in the sentence about the emails we send on request
# the planner's budget email lists the trip's Pocket Guides (4 Dec 2026): each key there must be a guide here, with its icon
EC = open(os.path.join(ROOT, "api", "email-chat.js"), encoding="utf-8").read()
m = re.search(r"export const BUDGET_PG_ICON = \{(.*?)\};", EC, re.S)
if not m:
    die("api/email-chat.js: BUDGET_PG_ICON not found")
for k, f in re.findall(r"'?([a-z-]+)'?: '([^']+)'", m.group(1)):
    if k not in GUIDES:
        die("budget email: %s is not a guide in api/_guide_mail.js" % k)
    if not os.path.exists(os.path.join(PUB, "images", f)):
        die("budget email: icon %s not found" % f)
for k in re.findall(r"'([a-z-]+)'\]", re.search(r"BUDGET_PG_CITY = \[(.*?)\];", EC, re.S).group(1)) + \
        re.findall(r": '([a-z-]+)'", re.search(r"BUDGET_PG_AIR = \{(.*?)\};", EC, re.S).group(1)):
    if k not in m.group(1):
        die("budget email: no icon for %s" % k)

PRIV = os.path.join(PUB, "privacy-policy.html")
pv = open(PRIV, encoding="utf-8").read()
MARK = '<span id="guide-email-privacy"></span>'
if MARK not in pv:
    a = 'or our <span id="winter-email-privacy"></span>winter packing list to email you your list,'
    if pv.count(a) != 1:
        die("privacy policy: the winter list email sentence changed")
    out[PRIV] = (pv, pv.replace(a, a + ' or one of our ' + MARK + 'Pocket Guides to email you its key facts,', 1))

n = 0
for p, (old, new) in out.items():
    if new != old:
        open(p, "w", encoding="utf-8").write(new)
        n += 1
print("w143 done. Facts checked and the email card on %d guide(s): %s; %d file(s) changed" % (len(GUIDES + THAI), ", ".join(GUIDES + THAI), n))
