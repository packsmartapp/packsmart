#!/usr/bin/env python3
"""
w176: "Email me the bloom table" on the cherry blossom article (11 Dec 2026, B178, owner: "I need leads"; the Meta and
Google ads land on this page, which had no way to keep anything). D58: a reader may email themselves what they used on
the site; the 2027 forecast is a separate yes.

On /blog/japan-cherry-blossoms-2027, between <!-- ps-sakura-mail:start --> and <!-- ps-sakura-mail:end -->, right after
the bloom tracker in "When they bloom: 14 cities" (or, without the tracker, before "The 2027 forecast"):
  - a card with an email box: "Email me the bloom table" (kind 'sakura' in api/email-chat.js: the 14-city table, what
    the dates mean, what to book early, the forecast facts, and the reader's own dates from the tracker above (?sk=));
  - after it is sent, the separate yes: "Yes, send me the forecast" with a travel month (update, from 'sakura'): the
    reader joins the trip-tips list tagged sakura, and the owner sends one email when the first 2027 forecast is out
    (re-check item in tools/recheck_dates.json);
  - a short line at the end of the quick answer that jumps to the card (marker ps-sakura-mail-jump).
GA4 sakura_email (step open, sent, tips). Privacy: a clause with id="sakura-email-privacy" in the sentence listing what
readers can email themselves.

It fails if a row or a line of api/_sakura_mail.js (what the email says) is no longer on the page, or if the tracker's
12 cities and averages there differ from tools/sakura_2027.json. Idempotent: the block is rebuilt on every run.
Removed after 10 May 2027, like the tracker. w69 leaves it out of the read time.
Run after w167 (and again after w156):  python3 tools/w176_sakura_email.py
"""
import datetime
import html
import json
import os
import re
import sys

ROOT = os.getcwd()
PAGE = os.path.join(ROOT, "public", "blog", "japan-cherry-blossoms-2027.html")
PRIV = os.path.join(ROOT, "public", "privacy-policy.html")
MOD = os.path.join(ROOT, "api", "_sakura_mail.js")
DATA = os.path.join(ROOT, "tools", "sakura_2027.json")
START, END = "<!-- ps-sakura-mail:start -->", "<!-- ps-sakura-mail:end -->"
JSTART, JEND = "<!-- ps-sakura-mail-jump:start -->", "<!-- ps-sakura-mail-jump:end -->"
ANCHOR = '<h2 id="forecast">The 2027 forecast</h2>'
UNTIL = "2027-05-10"


def die(msg):
    print("w176 aborted: " + msg)
    sys.exit(1)


s = open(PAGE, encoding="utf-8").read()
js = open(MOD, encoding="utf-8").read()

# ---- the email says only what the page says
def block(name):
    m = re.search(r"export const %s = \[(.*?)\];" % name, js, flags=re.S)
    if not m:
        die("no %s in api/_sakura_mail.js" % name)
    return m.group(1)

rows = re.findall(r"\['([A-Za-z]+)', '(\d+ [A-Z][a-z]+)', '(\d+ [A-Z][a-z]+)', '(\d+ [A-Z][a-z]+)', '(\d+ [A-Z][a-z]+)'\]", block("ROWS"))
if len(rows) != 14:
    die("expected 14 rows in ROWS, found %d" % len(rows))
for r in rows:
    tr = "<tr><td><strong>%s</strong></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % r
    if tr not in re.sub(r"<td [^>]*>", "<td>", s):   # a later step adds data-label to each cell
        die("the page's table has no row " + tr)
plain = html.unescape(re.sub(r"<[^>]+>", "", s))
plain = re.sub(r"[ \t]+", " ", plain)
for name in ("MEANS", "PLAN", "FORECAST"):
    pairs = re.findall(r"\['([^']+)', '([^']+)'\]", block(name))
    if not pairs:
        die("no lines in " + name)
    for lead, text in pairs:
        if (lead + " " + text) not in plain:
            die("the page no longer says: %s %s" % (lead, text[:60]))
if "export const CHECKED = '5 December 2026'" not in js or ("checked 5 dec 2026" not in s.lower() and "checked 5 december 2026" not in s.lower()):
    die("the checked date in api/_sakura_mail.js does not match the page")
tracker = re.findall(r"'([A-Za-z]+)'", block("TRACKER"))
data = json.load(open(DATA, encoding="utf-8"))["cities"]
if [c["name"] for c in data] != tracker:
    die("TRACKER in api/_sakura_mail.js is not the tracker's 12 cities: %s" % [c["name"] for c in data])
MON = {"Mar": 3, "Apr": 4, "May": 5}
byname = {r[0]: r for r in rows}
for c in data:
    r = byname.get(c["name"])
    for k, v in (("normal_first", r[1]), ("normal_full", r[2])):
        d, m = v.split(" ")
        if c[k] != "%02d-%02d" % (MON[m], int(d)):
            die("%s %s differs: tracker %s, table %s" % (c["name"], k, c[k], v))

# ---- remove after the season
if s.count(START) > 1 or s.count(START) != s.count(END) or s.count(JSTART) != s.count(JEND):
    die("broken markers on the page")
s = re.sub(r"\n?" + re.escape(START) + r".*?" + re.escape(END), "", s, flags=re.S)
s = re.sub(r"\n?" + re.escape(JSTART) + r".*?" + re.escape(JEND), "", s, flags=re.S)
if datetime.date.today().isoformat() > UNTIL:
    open(PAGE, "w", encoding="utf-8").write(s)
    print("w176: after %s, the bloom table email is removed." % UNTIL)
    sys.exit(0)

CSS = """<style>
.ps-skm{background:#fff7f9;border:1.5px solid #F3D3DA;border-radius:16px;padding:16px 18px;margin:22px 0 26px}
.ps-skm .ps-skm-h{font-weight:700;font-size:1.08rem;color:#0f0f23;margin:0 0 4px}
.ps-skm p{margin:0 0 10px;font-size:.95rem;line-height:1.55}
.ps-skm label{display:block;font-weight:700;font-size:.85rem;margin:0 0 4px;color:#0f0f23}
.ps-skm-row{display:flex;gap:8px;flex-wrap:wrap}
.ps-skm input[type=email]{flex:1 1 200px;min-width:0;font:inherit;font-size:1rem;padding:10px 12px;border:1.5px solid #e3c4cc;border-radius:10px;background:#fff;min-height:44px}
.ps-skm button{border:0;background:#E94560;color:#fff;font:inherit;font-weight:700;border-radius:10px;padding:10px 16px;cursor:pointer;min-height:44px}
.ps-skm button.ps-skm-yes{background:#fff;color:#0a8f78;border:1.5px solid #00C9A7}
.ps-skm select{font:inherit;min-height:44px;padding:6px 10px;border:1.5px solid #e3c4cc;border-radius:10px;background:#fff;max-width:100%;margin:0 0 10px}
.ps-skm .ps-skm-small{font-size:.8rem;color:#666;margin:8px 0 0}
.ps-skm .ps-skm-ok{color:#0f0f23}.ps-skm .ps-skm-err{color:#b4233a;margin:8px 0 0}
.ps-skm .ps-skm-tips{border-top:1px dashed #F3D3DA;margin-top:12px;padding-top:12px}
@media (max-width:480px){.ps-skm{padding:14px 12px}.ps-skm-row button{width:100%}}
</style>"""

JS = r"""<script>(function(){var R=document.getElementById('sakura-email');if(!R)return;
var f=R.querySelector('#skm-f'),addr=R.querySelector('#skm-addr'),err=R.querySelector('#skm-err'),box=R.querySelector('#skm-box');
function ev(st){try{if(window.gtag)gtag('event','sakura_email',{event_category:'engagement',step:st,page_path:location.pathname});}catch(x){}}
function esc(t){return String(t).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function sk(){var m=/[?&]sk=(2027-\d\d-\d\d_2027-\d\d-\d\d)/.exec(location.search);return m?m[1]:'';}
function post(b){return fetch('/api/email-chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)}).then(function(r){return r.json();});}
function months(pick){var d=new Date(),o='<option value="">Not sure yet</option>';for(var i=0;i<15;i++){var m=new Date(d.getFullYear(),d.getMonth()+i,1),v=m.getFullYear()+'-'+('0'+(m.getMonth()+1)).slice(-2);o+='<option value="'+v+'"'+(v===pick?' selected':'')+'>'+m.toLocaleString('en-GB',{month:'long',year:'numeric'})+'</option>';}return o;}
try{var pm=localStorage.getItem('packyEmail');if(pm)addr.value=pm;}catch(x){}
var seen=false;addr.addEventListener('focus',function(){if(!seen){seen=true;ev('open');}});
var J=document.querySelector('.ps-skm-jump a');if(J)J.addEventListener('click',function(e){e.preventDefault();if(!seen){seen=true;ev('open');}var t=box.querySelector('#skm-addr')?addr:R;t.scrollIntoView({behavior:'smooth',block:'center'});setTimeout(function(){try{if(t===addr)addr.focus({preventScroll:true});}catch(x){}},500);});
f.addEventListener('submit',function(e){e.preventDefault();var a=addr.value.trim(),btn=f.querySelector('button');err.hidden=true;btn.disabled=true;btn.textContent='Sending…';
 post({kind:'sakura',country:'japan',email:a,sk:sk()}).then(function(j){btn.disabled=false;btn.textContent='Email me the bloom table';
  if(!j||!j.ok){err.textContent=(j&&j.error)||'Sorry, that did not work. Please try again.';err.hidden=false;return;}
  try{localStorage.setItem('packyEmail',a);}catch(x){}ev('sent');
  var TY=[];try{TY=JSON.parse(localStorage.getItem('pkTipsYes')||'[]');}catch(x){}var said=TY.indexOf(a.toLowerCase())>=0,s0=sk();
  box.innerHTML='<p class="ps-skm-ok">Sent to <b>'+esc(a)+'</b> ✓ Check your inbox (and the spam folder, just in case).</p>'+(said?'<p class="ps-skm-ok">You already get our Japan trip tips at this address ✓</p>':
   '<div class="ps-skm-tips" id="skm-tq"><p><b>Want the 2027 forecast?</b> The first forecasts for 2027 are expected from about mid-December to February (for 2026, the first came on 18 December 2025). Say yes and we email you when the first one is out, plus a few Japan trip tips and reminders before your travel month. Only for this trip; stop any time.</p>'+
   '<label for="skm-mo">When do you fly?</label><select id="skm-mo">'+months(s0?s0.slice(0,7):'')+'</select><br><button type="button" class="ps-skm-yes" id="skm-yes">Yes, send me the forecast</button></div>');
  if(said)return;
  R.querySelector('#skm-yes').addEventListener('click',function(){var t=this,mo=R.querySelector('#skm-mo'),tm=mo.value;t.disabled=true;
   post({update:true,tips:true,from:'sakura',country:'japan',email:a,trip:tm}).then(function(r){
    if(r&&r.ok){try{TY.push(a.toLowerCase());localStorage.setItem('pkTipsYes',JSON.stringify(TY.slice(-5)));}catch(x){}ev('tips');
     R.querySelector('#skm-tq').outerHTML='<p class="ps-skm-ok" style="margin-top:10px">Done. We will email you when the first 2027 forecast is out ✓</p>';}
    else{t.disabled=false;t.insertAdjacentHTML('afterend','<p class="ps-skm-err">'+esc((r&&r.error)||'Sorry, that did not work. Please try again later.')+'</p>');}},
   function(){t.disabled=false;});});
 },function(){btn.disabled=false;btn.textContent='Email me the bloom table';err.textContent='Sorry, that did not work. Please try again.';err.hidden=false;});});
})();</script>"""

CARD = (START + "\n" + CSS + '\n<div class="ps-skm" id="sakura-email">'
        '<p class="ps-skm-h">&#127800; Keep these dates with you</p>'
        '<p>Email yourself the bloom table: the usual first and full bloom in 14 cities, last year&rsquo;s dates, what to book early, '
        'and where they usually bloom on your dates if you picked them in the tracker above.</p>'
        '<div id="skm-box"><form id="skm-f"><label for="skm-addr">Your email</label><div class="ps-skm-row">'
        '<input type="email" id="skm-addr" required autocomplete="email" placeholder="you@example.com">'
        '<button type="submit">Email me the bloom table</button></div><p class="ps-skm-err" id="skm-err" hidden></p></form>'
        '<p class="ps-skm-small">One email with what you asked for; trip tips only if you say yes after it. '
        '<a href="/privacy-policy#sakura-email-privacy">Privacy</a></p></div></div>\n' + JS + "\n" + END + "\n")
TRK = "<!-- ps-sakura-tracker:end -->"   # right after the tracker, where readers pick their dates (the ads land on #visa, just above)
if s.count(TRK) == 1:
    i = s.index(TRK) + len(TRK)
elif s.count(ANCHOR) == 1:
    i = s.index(ANCHOR) - (1 if s[s.index(ANCHOR) - 1] == "\n" else 0)
else:
    die("neither the tracker nor the forecast heading is on the page exactly once")
s = s[:i] + "\n" + CARD.rstrip("\n") + s[i:]

# the jump line at the end of the quick answer's list
QA = re.search(r'<div class="ps-card" id="quick">.*?</ul>', s, flags=re.S)
if not QA:
    die("no quick answer list")
JUMP = (JSTART + '<p class="ps-skm-jump" style="margin:0 0 10px;font-size:.95rem;">&#127800; <a href="#sakura-email" '
        'style="color:#E94560;font-weight:700;">Email yourself the bloom table</a>: the dates for 14 cities, to keep.</p>' + JEND)
s = s[:QA.end()] + "\n" + JUMP + s[QA.end():]
# ---- privacy: one clause in the sentence that lists what readers can email themselves
pv = open(PRIV, encoding="utf-8").read()
if 'id="sakura-email-privacy"' not in pv:
    a = 'or our <span id="visa-email-privacy"></span>Japan visa check to email you your visa check'
    if pv.count(a) != 1:
        die("privacy anchor not found once")
    pv = pv.replace(a, '<span id="sakura-email-privacy"></span>or our cherry blossom page to email you its bloom table (and the dates you picked in its tracker), ' + a)
    open(PRIV, "w", encoding="utf-8").write(pv)
open(PAGE, "w", encoding="utf-8").write(s)
print("w176 done: bloom table email on the cherry blossom article.")
