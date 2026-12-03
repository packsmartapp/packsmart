#!/usr/bin/env python3
"""
w135: the travel checklist with dates, on /blog/international-travel-checklist (owner, 3 Dec 2026; Japan first).

Google read this page once (4 Jul 2026) and left it "Crawled, currently not indexed": a generic list like thousands of
others. This script puts a tool at the top of the article: the reader picks a destination (Japan, or somewhere else)
and the flight date, and every task gets its own date ("Do it by 14 Jan"); ticks are saved in the browser
(localStorage), a progress line shows what is next, and the dates go to the phone's calendar (api/checklist-ics.js) or
to the reader's inbox ("Email me my checklist", api/email-chat.js kind 'checklist', D58 as widened on 3 Dec 2026).
Every item is written into the page as plain HTML (so search engines read it); the script only adds dates and ticks.

  The items:   api/_checklist.js (ITEMS, SECTIONS), shared with the email and the calendar file. Japan facts only from
               docs/research (JNTO, MHLW, Japan Customs, the quarantine services, the Japan Tourism Agency), each with
               its source named, never linked (D59).
  Partners:    each task a partner solves carries its offer, labelled "(partner link)" (D47: no partner names in our
               words): travel medical insurance, eSIM, airport transfer, tours and tickets. Placement ids checklist-<key>.
  Page:        between <!-- ps-checklist:start --> and <!-- ps-checklist:end -->, right after the intro paragraph;
               rebuilt on every run (idempotent). Also a sentence in the privacy policy (span id="checklist-email-privacy").

Run with the page generators, before w64 and the other post-processors (w121 gives the short links their Sub ID):
  python3 tools/w135_travel_checklist.py
"""
import html
import json
import os
import re
import sys

ROOT = os.getcwd()
PAGE = os.path.join(ROOT, "public", "blog", "international-travel-checklist.html")
PRIV = os.path.join(ROOT, "public", "privacy-policy.html")
START, END = "<!-- ps-checklist:start -->", "<!-- ps-checklist:end -->"
INTRO = "<p>Flying abroad for the first time"   # the article's intro paragraph: the tool goes right after it


def die(m):
    sys.exit("w135 aborted, nothing written: " + m)


def js_json(name):
    src = open(os.path.join(ROOT, "api", "_checklist.js"), encoding="utf-8").read()
    m = re.search(r"export const " + name + r" = (\[.*?\]|\{.*?\});\s*$", src, re.S | re.M)
    if not m:
        die("api/_checklist.js: " + name + " not found")
    return json.loads(m.group(1))


ITEMS, SECTIONS, DESTS = js_json("ITEMS"), js_json("SECTIONS"), js_json("DESTS")
if len({i["id"] for i in ITEMS}) != len(ITEMS):
    die("duplicate item id")
for i in ITEMS:
    if i["sec"] not in SECTIONS or any(k not in DESTS for k in i["dest"].split()) or not re.fullmatch(r"[a-z]{2}", i["id"]):
        die("bad item " + i["id"])
    if re.search(r"https?://", i["d"] + i["src"]):
        die("an outbound link in item " + i["id"] + " (D59: name the source, do not link it)")

SW = "ari---website---travel-checklist---dec-2026"
TITLES = {}   # a task every list has, in a country's own words (insurance), gets no "only for" tag
for _i in ITEMS:
    TITLES[_i["t"]] = TITLES.get(_i["t"], 0) + 1
ONLY = {"japan": "Japan", "uk": "the UK", "usa": "the USA"}   # the "only for ..." tag on a task for one country
FLAG = {"japan": "🇯🇵 ", "uk": "🇬🇧 ", "usa": "🇺🇸 "}
OFFERS = {   # key: [button, partner link]; the same destinations as the trip planner's (w86 LINKS)
    "insurance": ["Get a travel medical insurance quote", "https://safetywing.com/nomad-insurance?referenceID=26492686&campaign=%s&utm_campaign=%s&utm_source=26492686&utm_medium=Ambassador" % (SW, SW)],
    "esim": ["See eSIM plans for Japan", "https://airalo.tpo.lu/u2N5qgJl"],
    "transfer": ["Book a private airport transfer", "https://tpo.lu/hPV4u7AE"],
    "tours": ["See tours and tickets in Japan", "https://www.getyourguide.com/s/?q=japan&partner_id=D7IXONS&cmp=ps-international-travel-checklist"],
}
for i in ITEMS:
    if i["p"] and i["p"] not in OFFERS:
        die("no partner link for " + i["p"])

e = html.escape


def when(days):
    if days is None:
        return "During your trip"
    if days == 0:
        return "Before you fly"
    if days == 1:
        return "The day before you fly"
    if days < 14:
        return "The week before you fly"
    return "About %d weeks before you fly" % round(days / 7)


def item_html(i):
    extra = ""
    if i["p"]:
        lab, url = OFFERS[i["p"]]
        extra += ('<a class="pck-pl" href="%s" target="_blank" rel="nofollow noopener sponsored" data-ps-placement="checklist-%s">%s → '
                  '<small>(partner link)</small></a>' % (e(url), i["p"], e(lab)))
    if i["g"]:
        extra += '<a class="pck-own" href="%s">%s →</a>' % (e(i["g"][1]), e(i["g"][0]))
    days = "" if i["days"] is None else str(i["days"])
    return ('<div class="pck-it" data-id="%s" data-days="%s" data-dest="%s"><input type="checkbox" id="pck-%s" aria-label="Done: %s">'
            '<div class="pck-tx"><label for="pck-%s" class="pck-t">%s</label>%s<div class="pck-d">%s</div>'
            '<div class="pck-due">%s</div>%s%s</div></div>') % (
        i["id"], days, i["dest"], i["id"], e(i["t"]), i["id"], e(i["t"]),
        '<span class="pck-only">only for %s</span>' % ONLY[i["dest"]] if i["dest"] in ONLY and TITLES[i["t"]] == 1 else "", e(i["d"]), when(i["days"]),
        '<div class="pck-src">%s</div>' % e(i["src"]) if i["src"] else "", extra)


cards = ""
for s in SECTIONS:
    its = [i for i in ITEMS if i["sec"] == s]
    if its:
        cards += '<div class="pck-card" data-sec="%s"><h3>%s<span class="pck-cnt"></span></h3>%s</div>' % (e(s), e(s), "".join(item_html(i) for i in its))

CSS = """
.pck{font-family:"DM Sans",sans-serif;background:#E7FAF5;border:1px solid #cdeee5;border-left:4px solid #00C9A7;border-radius:14px;padding:20px;margin:24px 0}
.pck h2{margin:0 0 6px;font-size:1.35rem;color:#0f0f23}
.pck p.pck-sub{margin:0 0 14px;font-size:.95rem;color:#444}
.pck-q{background:#fff;border-radius:12px;padding:14px;margin-bottom:12px}
.pck-q b{display:block;font-size:.9rem;margin:0 0 8px;color:#0f0f23}
.pck-q .pck-row+b{margin-top:14px}
.pck-row{display:flex;flex-wrap:wrap;gap:8px}
.pck-dest{border:2px solid #cdeee5;background:#fff;border-radius:999px;padding:8px 14px;font:inherit;font-size:.95rem;cursor:pointer;color:#0f0f23}
.pck-dest.on{border-color:#00C9A7;background:#E7FAF5;font-weight:700}
.pck input[type=date]{font:inherit;font-size:1rem;padding:10px 12px;border:2px solid #cdeee5;border-radius:10px;width:100%;max-width:260px;background:#fff;color:#0f0f23}
.pck-more{font-size:.8rem;color:#666;margin:8px 0 0}
.pck-prog{background:#fff;border-radius:12px;padding:12px 14px;margin-bottom:12px}
.pck-prog b{font-size:1rem;color:#0f0f23}
.pck-bar{height:10px;background:#e3efec;border-radius:9px;margin-top:8px;overflow:hidden}
.pck-bar i{display:block;height:100%;width:0;background:#00C9A7;transition:width .3s}
.pck-next{display:block;font-size:.88rem;color:#555;margin-top:6px}
.pck-card{background:#fff;border-radius:12px;padding:12px 14px;margin-bottom:10px}
.pck-card h3{display:flex;justify-content:space-between;align-items:baseline;gap:8px;margin:2px 0 4px;font-size:1.02rem;color:#0f0f23}
.pck-cnt{font-size:.78rem;color:#888;font-weight:500}
.pck-it{display:flex;gap:12px;padding:12px 0;border-top:1px solid #eef3f1}
.pck-card h3+.pck-it{border-top:0}
.pck-it input{flex:none;width:22px;height:22px;margin:2px 0 0;accent-color:#00C9A7;cursor:pointer}
.pck-tx{min-width:0}
.pck-t{font-weight:700;font-size:.97rem;color:#0f0f23;cursor:pointer}
.pck-it.done .pck-t{text-decoration:line-through;color:#999}
.pck-only{font-size:.7rem;font-weight:700;color:#0a8f78;background:#E7FAF5;border-radius:6px;padding:1px 6px;margin-left:6px;white-space:nowrap}
.pck-d{font-size:.88rem;color:#555;margin-top:3px;line-height:1.45}
.pck-due{display:inline-block;font-size:.76rem;font-weight:700;padding:2px 8px;border-radius:999px;background:#fff3c4;color:#7a5a00;margin-top:6px}
.pck-due.late{background:#ffe3e6;color:#b4233a}
.pck-src{font-size:.76rem;color:#888;margin-top:4px}
.pck-pl{display:inline-block;margin:8px 8px 0 0;background:#E94560;color:#fff!important;text-decoration:none!important;font-weight:700;font-size:.85rem;padding:7px 12px;border-radius:9px}
.pck-pl small{font-weight:400;opacity:.9}
.pck-own{display:inline-block;margin:8px 8px 0 0;color:#0a8f78!important;font-weight:700;font-size:.88rem}
.pck-it.done .pck-pl{display:none}
.pck-it[hidden]{display:none}
.pck-keep{background:#fff;border-radius:12px;padding:14px}
.pck-keep h3{margin:0 0 4px;font-size:1.02rem;color:#0f0f23}
.pck-keep p{margin:0 0 10px;font-size:.88rem;color:#555}
.pck-cal{display:block;text-align:center;border:2px solid #00C9A7;color:#0a8f78!important;font-weight:700;text-decoration:none!important;border-radius:10px;padding:11px;font-size:.95rem;margin-bottom:12px}
.pck-cal.off{opacity:.5;pointer-events:none}
.pck-em{display:flex;gap:8px}
.pck-em input{flex:1;min-width:0;font:inherit;font-size:1rem;padding:10px 12px;border:2px solid #cdeee5;border-radius:10px}
.pck-em button,.pck-tips{border:0;background:#E94560;color:#fff;font:inherit;font-weight:700;border-radius:10px;padding:10px 16px;cursor:pointer;white-space:nowrap}
.pck-small{font-size:.8rem;color:#666;margin-top:6px}
.pck-ok{font-size:.92rem;color:#0f0f23;margin:6px 0 0}
.pck-err{font-size:.9rem;color:#b4233a;margin:6px 0 0}
@media (max-width:480px){.pck{padding:16px 14px}.pck-em{flex-direction:column}}
@media print{.pck-q,.pck-keep,.pck-pl{display:none!important}}
"""

JS = r"""
(function(){var R=document.getElementById('checklist');if(!R)return;
var K='psChecklist',S={d:'',f:'',done:{}};try{var o=JSON.parse(localStorage.getItem(K)||'{}');if(o&&typeof o==='object'){S.d=o.d||'';S.f=o.f||'';S.done=o.done||{};}}catch(x){}
var q=new URLSearchParams(location.search);if(/^(__DESTS__)$/.test(q.get('d')||''))S.d=q.get('d');if(/^\d{4}-\d{2}-\d{2}$/.test(q.get('f')||''))S.f=q.get('f');
if(q.get('done')){S.done={};q.get('done').split('.').forEach(function(k){if(/^[a-z]{2}$/.test(k))S.done[k]=1;});}
if(!S.d)S.d='japan';
function save(){try{localStorage.setItem(K,JSON.stringify(S));}catch(x){}}
function ev(a,p){try{if(window.gtag)gtag('event','checklist_'+a,p||{});}catch(x){}}
var M=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],fd=function(d){return d.getDate()+' '+M[d.getMonth()];};
var its=[].slice.call(R.querySelectorAll('.pck-it')),fly=R.querySelector('#pck-fly');
function doneList(){return Object.keys(S.done).filter(function(k){return R.querySelector('.pck-it[data-id="'+k+'"]');}).sort().join('.');}
function render(){[].forEach.call(R.querySelectorAll('.pck-dest'),function(b){b.classList.toggle('on',b.dataset.d===S.d);b.setAttribute('aria-pressed',b.dataset.d===S.d);});
 fly.value=S.f;var F=S.f?new Date(S.f+'T00:00:00'):null,T=new Date();T.setHours(0,0,0,0);var n=0,dn=0,next=null;
 its.forEach(function(el){var dest=el.dataset.dest,show=!dest||(' '+dest+' ').indexOf(' '+S.d+' ')>=0;el.hidden=!show;if(!show)return;var id=el.dataset.id,on=!!S.done[id],cb=el.querySelector('input');cb.checked=on;el.classList.toggle('done',on);n++;if(on)dn++;
  var due=el.querySelector('.pck-due'),dd=el.dataset.days;if(F&&dd!==''){var d=new Date(F);d.setDate(d.getDate()-(+dd));var late=d<T&&!on;due.classList.toggle('late',late);due.textContent=(+dd===0?'Before you fly, '+fd(d):(late?'Overdue: was due ':'Do it by ')+fd(d));if(!on&&(!next||d<next.d))next={d:d,t:el.querySelector('.pck-t').textContent};}
  else{due.classList.remove('late');due.textContent=due.dataset.txt;}});
 [].forEach.call(R.querySelectorAll('.pck-card'),function(c){var a=[].filter.call(c.querySelectorAll('.pck-it'),function(x){return !x.hidden;});c.hidden=!a.length;c.querySelector('.pck-cnt').textContent=a.filter(function(x){return x.classList.contains('done');}).length+' of '+a.length;});
 R.querySelector('#pck-pt').textContent=dn+' of '+n+' done'+(n&&dn===n?' 🎉':'');R.querySelector('#pck-pb').style.width=(n?dn/n*100:0)+'%';
 R.querySelector('#pck-nx').textContent=!F?'Add your flight date to see a date on every task.':next?'Next: '+next.t+', by '+fd(next.d)+'.':'All done. Have a great trip!';
 var cal=R.querySelector('#pck-cal');cal.classList.toggle('off',!F);cal.href=F?'/api/checklist-ics?d='+S.d+'&f='+S.f+(doneList()?'&done='+doneList():''):'#';
 cal.textContent=F?'📅 Add the dates to my calendar':'📅 Add your flight date first';}
its.forEach(function(el){if(!el.querySelector('.pck-due').dataset.txt)el.querySelector('.pck-due').dataset.txt=el.querySelector('.pck-due').textContent;
 el.querySelector('input').addEventListener('change',function(){var id=el.dataset.id;if(this.checked)S.done[id]=1;else delete S.done[id];save();render();if(this.checked)ev('tick',{item:id});});});
[].forEach.call(R.querySelectorAll('.pck-dest'),function(b){b.addEventListener('click',function(){S.d=b.dataset.d;save();render();ev('dest',{dest:S.d});});});
fly.addEventListener('change',function(){S.f=/^\d{4}-\d{2}-\d{2}$/.test(fly.value)?fly.value:'';save();render();if(S.f)ev('date');});
R.querySelector('#pck-cal').addEventListener('click',function(){if(S.f)ev('calendar',{dest:S.d});});
var em=R.querySelector('#pck-emf'),box=R.querySelector('#pck-embox'),addr=R.querySelector('#pck-addr'),err=R.querySelector('#pck-emerr');
try{var pm=localStorage.getItem('packyEmail');if(pm)addr.value=pm;}catch(x){}
function post(b){return fetch('/api/email-chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)}).then(function(r){return r.json();});}
var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});};
em.addEventListener('submit',function(e){e.preventDefault();var a=addr.value.trim(),btn=em.querySelector('button');err.hidden=true;if(!S.f){err.textContent='Add your flight date first, so the email has your dates.';err.hidden=false;fly.focus();return;}
 btn.disabled=true;btn.textContent='Sending…';
 post({kind:'checklist',country:'japan',email:a,d:S.d,f:S.f,done:Object.keys(S.done)}).then(function(j){btn.disabled=false;btn.textContent='Email me my checklist';
  if(!j||!j.ok){err.textContent=(j&&j.error)||'Sorry, that did not work. Please try again.';err.hidden=false;ev('email',{ok:'failed'});return;}
  try{localStorage.setItem('packyEmail',a);}catch(x){}ev('email',{dest:S.d});
  var TY=[];try{TY=JSON.parse(localStorage.getItem('pkTipsYes')||'[]');}catch(x){}var said=TY.indexOf(a.toLowerCase())>=0||S.d!=='japan';
  box.innerHTML='<p class="pck-ok">Sent to <b>'+esc(a)+'</b> ✓ Check your inbox (and the spam folder, just in case).</p>'+(said?'':'<p class="pck-ok" id="pck-tq">Would you like a few Japan trip tips before you go? Only for your trip, stop any time.</p><button type="button" class="pck-tips" id="pck-ty">Yes please</button>');
  var ty=document.getElementById('pck-ty');if(ty)ty.addEventListener('click',function(){ty.disabled=true;post({update:true,tips:true,from:'checklist',country:'japan',email:a,trip:S.f.slice(0,7)}).then(function(r){
   if(r&&r.ok){try{TY.push(a.toLowerCase());localStorage.setItem('pkTipsYes',JSON.stringify(TY.slice(-5)));}catch(x){}var tq=document.getElementById('pck-tq');if(tq)tq.remove();}
   ty.outerHTML=r&&r.ok?'<p class="pck-ok">Done. Your first Japan trip tip arrives tomorrow ✓</p>':'<p class="pck-err">'+esc((r&&r.error)||'Sorry, that did not work. Please try again later.')+'</p>';ev('tips',{ok:r&&r.ok?'yes':'failed'});},function(){ty.disabled=false;});});
 },function(){btn.disabled=false;btn.textContent='Email me my checklist';err.textContent='Sorry, that did not work. Please try again.';err.hidden=false;});});
render();})();
"""

JS = JS.replace("__DESTS__", "|".join(DESTS))
dest_btns = "".join('<button type="button" class="pck-dest" data-d="%s">%s</button>' % (k, FLAG.get(k, "🌍 ") + e(v)) for k, v in DESTS.items())
BLOCK = (START + '\n<section class="pck" id="checklist"><style>' + CSS + '</style>'
         '<h2 id="your-checklist">✅ Your trip checklist, with dates</h2>'
         '<p class="pck-sub">Pick where you are going and when you fly: every task gets its own date. Tick as you go (your ticks stay on this phone), then put the dates in your calendar or email the list to yourself.</p>'
         '<div class="pck-q"><b>Where are you going?</b><div class="pck-row">' + dest_btns + '</div>'
         '<p class="pck-more">Japan, the UK and the USA have their own steps from official sources.</p>'
         '<b><label for="pck-fly">When do you fly?</label></b><input type="date" id="pck-fly"></div>'
         '<div class="pck-prog" aria-live="polite"><b id="pck-pt">0 done</b><div class="pck-bar"><i id="pck-pb"></i></div><span class="pck-next" id="pck-nx"></span></div>'
         + cards +
         '<div class="pck-keep"><h3>Keep it with you</h3><p>Your phone reminds you on each date, or the whole list waits in your inbox, with a link that opens it again with your ticks.</p>'
         '<a class="pck-cal off" id="pck-cal" href="#">📅 Add your flight date first</a>'
         '<div id="pck-embox"><form class="pck-em" id="pck-emf"><input type="email" id="pck-addr" required autocomplete="email" placeholder="you@example.com" aria-label="Your email">'
         '<button type="submit">Email me my checklist</button></form>'
         '<p class="pck-small">One email with your dates, easy to forward to whoever you travel with. <a href="/privacy-policy#packy-email-privacy">Privacy</a></p>'
         '<p class="pck-err" id="pck-emerr" hidden></p></div></div>'
         '<script>' + JS + '</script></section>\n' + END)

s = open(PAGE, encoding="utf-8").read()
if START in s:
    a, b = s.index(START), s.index(END) + len(END)
    s = s[:a] + BLOCK + s[b:]
else:
    if s.count(INTRO) != 1:
        die("intro paragraph not found once")
    i = s.index(INTRO)
    j = s.index("</p>", i) + len("</p>")
    s = s[:j] + "\n" + BLOCK + s[j:]
# the jump cards at the top get a first tile for the checklist
TILE = '<a class="psn-tile" href="#checklist"><span class="em">✅</span><b>My checklist</b><small>With your dates</small></a>'
if TILE not in s:
    t0 = '<div class="psn-tiles">'
    if s.count(t0) != 1:
        die("jump cards not found once")
    s = s.replace(t0, t0 + TILE)
open(PAGE, "w", encoding="utf-8").write(s)

# privacy policy: the checklist email next to the other "send it to yourself" emails
p = open(PRIV, encoding="utf-8").read()
MARK = '<span id="checklist-email-privacy"></span>'
if MARK not in p:
    a = 'ask our <span id="budget-email-privacy"></span>Japan budget calculator to email you your budget,'
    if p.count(a) != 1:
        die("privacy policy: the budget email sentence changed")
    p = p.replace(a, a + ' or our ' + MARK + 'travel checklist to email you your checklist,')
    r = 'Packy (and the budget calculator) remembers the email address'
    if p.count(r) != 1:
        die("privacy policy: the remember sentence changed")
    p = p.replace(r, 'Packy (and the budget calculator and the travel checklist) remembers the email address')
    r2 = '<p id="packy-email-remember">'
    p = p.replace(r2, '<p id="checklist-ticks">The travel checklist keeps your destination, flight date and ticks in your own browser on that device, not on our servers; the calendar file and the email are made from them only when you ask for one.</p>\n    ' + r2, 1)
    open(PRIV, "w", encoding="utf-8").write(p)
print("w135: checklist with %d items (%d for Japan) on /blog/international-travel-checklist" % (len(ITEMS), sum(1 for i in ITEMS if i["dest"] == "japan")))
