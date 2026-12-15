#!/usr/bin/env python3
"""
w202: the road trip packing list as a list you tick, print and email, on /blog/road-trip-packing-checklist
(15 Dec 2026, B300, owner: "Do road trip list").

Search Console (14 Dec 2026) left the page "Crawled - currently not indexed", like other generic packing lists. Like
w201 on the carry-on list, this gives it a tool of its own, built only from the article's own words:

  1. The article's eleven checklists become tick-off lists: tap an item when it is in the car; ticks are saved in the
     browser (localStorage psRoadTrip), each list shows "x of y packed".
  2. "Road Tripping with Kids" and "Winter Road Trip Add-Ons" are add-ons: a switch above each ("Add to my list");
     off, the list is faded and left out of the count and the email; ticking an item there switches it on.
  3. A "Keep your list" box after the winter list: the total, "Email me my list" (api/email-chat.js kind 'roadtrip',
     D58, 3 an hour per address, no partner links, no trip-tips question) and Print.
  4. A jump line before section 1.

  The data:  api/_roadtrip.js (SECTIONS), shared with the email; the items are the page's own words (this script fails
             if an item changed on the page). No prices, no partner names, no new facts.
  Page:      data-rt ids on the items, data-rtsec on each list, the keep box and the jump line between markers
             (ps-roadtrip-keep, ps-roadtrip-jump), the CSS and script inside the keep box; rebuilt on every run
             (idempotent). Also a sentence in the privacy policy (span id="roadtrip-email-privacy", p id="roadtrip-ticks").

Run after the page generators, before w64 and the other post-processors; then w69 (read times):
  python3 tools/w202_road_trip_list.py
"""
import html
import json
import os
import re
import sys

ROOT = os.getcwd()
PAGE = os.path.join(ROOT, "public", "blog", "road-trip-packing-checklist.html")
PRIV = os.path.join(ROOT, "public", "privacy-policy.html")
KS, KE = "<!-- ps-roadtrip-keep:start -->", "<!-- ps-roadtrip-keep:end -->"
JS_, JE = "<!-- ps-roadtrip-jump:start -->", "<!-- ps-roadtrip-jump:end -->"


def die(m):
    sys.exit("w202 aborted, nothing written: " + m)


src = open(os.path.join(ROOT, "api", "_roadtrip.js"), encoding="utf-8").read()
m = re.search(r"export const SECTIONS = (\[.*?\]);\s*$", src, re.S | re.M)
if not m:
    die("api/_roadtrip.js: SECTIONS not found")
SECTIONS = json.loads(m.group(1))
ids = [k for sec in SECTIONS for k, _ in sec["items"]]
if len(set(ids)) != len(ids) or not all(re.fullmatch(r"[a-z]{2}", k) for k in ids):
    die("item ids must be unique two-letter ids")
if len({x["k"] for x in SECTIONS}) != len(SECTIONS):
    die("duplicate section key")

s = open(PAGE, encoding="utf-8").read()

# --- 1. ids on the lists (the page's own words must match api/_roadtrip.js) ---
uls = list(re.finditer(r'<ul class="checklist"(?: data-rtsec="[a-z]+")?>(.*?)</ul>', s, re.S))
if len(uls) != len(SECTIONS):
    die("the page has %d checklists, api/_roadtrip.js has %d" % (len(uls), len(SECTIONS)))
out, pos = [], 0
for sec, um in zip(SECTIONS, uls):
    body = um.group(1)
    lis = re.findall(r"<li(?: data-rt=\"[a-z]{2}\")?>(.*?)</li>", body, re.S)
    if len(lis) != len(sec["items"]):
        die("list '%s' has %d items on the page, %d in api/_roadtrip.js" % (sec["h"], len(lis), len(sec["items"])))
    for (k, t), li in zip(sec["items"], lis):
        if html.unescape(re.sub(r"\s+", " ", li).strip()) != t:
            die("item %s changed on the page: %r" % (k, li))
    it = iter(sec["items"])
    body = re.sub(r"<li(?: data-rt=\"[a-z]{2}\")?>", lambda _: '<li data-rt="%s">' % next(it)[0], body)
    out.append(s[pos:um.start()] + '<ul class="checklist" data-rtsec="%s">' % sec["k"] + body + "</ul>")
    pos = um.end()
s = "".join(out) + s[pos:]

OPT = {x["k"]: x["h"] for x in SECTIONS if x.get("opt")}

CSS = """
ul.checklist[data-rtsec] li{cursor:pointer;user-select:none}
ul.checklist[data-rtsec] li.done{color:#999;text-decoration:line-through}
ul.checklist[data-rtsec] li.done::before{background:#00C9A7 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M3 8.5l3 3 7-7' fill='none' stroke='%23fff' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/14px no-repeat}
.rt-cnt{display:flex;justify-content:space-between;align-items:center;gap:10px;font-family:"DM Sans",sans-serif;font-size:.84rem;color:#666;margin:6px 0 -4px}
.rt-cnt b{color:#0a7a63;font-weight:700}
.rt-opt{display:inline-flex;align-items:center;gap:8px;background:#fff;border:1.5px solid #00C9A7;color:#0f0f23;border-radius:20px;padding:6px 12px;font:inherit;font-size:.86rem;font-weight:700;cursor:pointer}
.rt-opt[aria-pressed="true"]{background:#00C9A7;color:#fff}
ul.checklist.rt-off{opacity:.45}
.rt-hint{font-size:.86rem;color:#0a7a63;font-weight:500;margin:4px 0 6px}
.rt-keep{font-family:"DM Sans",sans-serif;background:#E7FAF5;border:2px solid #00C9A7;border-radius:14px;padding:16px;margin:20px 0 28px;scroll-margin-top:80px}
.rt-keep h3{margin:0 0 4px;font-size:1.1rem;color:#0f0f23}.rt-keep p{margin:0 0 10px;font-size:.9rem;color:#555}
.rt-bar{height:10px;background:#d3efe8;border-radius:9px;margin:4px 0 12px;overflow:hidden}.rt-bar i{display:block;height:100%;width:0;background:#00C9A7;transition:width .3s}
.rt-adds{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 12px}
.rt-em{display:flex;gap:8px}
.rt-em input{flex:1;min-width:0;font:inherit;font-size:1rem;padding:10px 12px;border:2px solid #cdeee5;border-radius:10px}
.rt-em button{border:0;background:#E94560;color:#fff;font:inherit;font-weight:700;border-radius:10px;padding:10px 16px;cursor:pointer;white-space:nowrap}
.rt-pr{margin-top:10px;background:#fff;color:#0f0f23;border:1.5px solid #0f0f23;border-radius:10px;padding:9px 14px;font:inherit;font-weight:700;cursor:pointer}
.rt-small{font-size:.8rem!important;color:#666;margin:6px 0 0!important}.rt-ok{font-size:.92rem;color:#0f0f23;margin:6px 0 0}.rt-err{font-size:.9rem;color:#b4233a!important;margin:6px 0 0!important}
@media (max-width:480px){.rt-em{flex-direction:column}}
@media print{html.rt-printing body *{visibility:hidden}html.rt-printing ul.checklist[data-rtsec]:not(.rt-off),html.rt-printing ul.checklist[data-rtsec]:not(.rt-off) *,html.rt-printing .rt-cnt:not(.rt-cnt-off),html.rt-printing .rt-cnt:not(.rt-cnt-off) *{visibility:visible}
.rt-keep,.rt-hint,.rt-opt{display:none!important}}
"""

JS = r"""
(function(){var K='psRoadTrip',OPT=%s,S={done:{},opt:{}};
try{var o=JSON.parse(localStorage.getItem(K)||'{}');if(o&&typeof o==='object'){S.done=o.done||{};S.opt=o.opt||{};}}catch(x){}
var q=new URLSearchParams(location.search);
if(q.get('done')){S.done={};q.get('done').split('.').forEach(function(k){if(/^[a-z]{2}$/.test(k))S.done[k]=1;});}
if(q.get('opt')!==null){S.opt={};(q.get('opt')||'').split('.').forEach(function(k){if(OPT[k])S.opt[k]=1;});}
function save(){try{localStorage.setItem(K,JSON.stringify(S));}catch(x){}}
function ev(a,p){try{if(window.gtag)gtag('event','roadtrip_'+a,p||{});}catch(x){}}
var lists=[].slice.call(document.querySelectorAll('ul.checklist[data-rtsec]')),cnt={},btns=[];
function on(k){return !OPT[k]||!!S.opt[k];}
function optBtn(k){var b=document.createElement('button');b.type='button';b.className='rt-opt';b.dataset.opt=k;b.addEventListener('click',function(){if(S.opt[k])delete S.opt[k];else S.opt[k]=1;save();render();ev('addon',{sec:k,on:S.opt[k]?'yes':'no'});});btns.push(b);return b;}
lists.forEach(function(ul){var k=ul.dataset.rtsec,c=document.createElement('div');c.className='rt-cnt';c.innerHTML='<b></b>';if(OPT[k])c.appendChild(optBtn(k));ul.parentNode.insertBefore(c,ul);cnt[k]=c;});
if(lists[0]){var h=document.createElement('p');h.className='rt-hint';h.textContent='Tap an item when it is in the car ✓ Your ticks stay on this phone.';lists[0].parentNode.insertBefore(h,cnt[lists[0].dataset.rtsec]);}
var adds=document.getElementById('rt-adds');if(adds)Object.keys(OPT).forEach(function(k){adds.appendChild(optBtn(k));});
function render(){var n=0,dn=0;lists.forEach(function(ul){var k=ul.dataset.rtsec,a=ul.querySelectorAll('li[data-rt]'),d=0,u=on(k);
  [].forEach.call(a,function(li){var x=!!S.done[li.dataset.rt];li.classList.toggle('done',x);li.setAttribute('aria-checked',x);if(x)d++;});
  ul.classList.toggle('rt-off',!u);cnt[k].classList.toggle('rt-cnt-off',!u);cnt[k].querySelector('b').textContent=u?d+' of '+a.length+' packed':'Not in your list';if(u){n+=a.length;dn+=d;}});
 btns.forEach(function(b){var x=!!S.opt[b.dataset.opt];b.setAttribute('aria-pressed',x);b.textContent=(x?'✓ ':'+ ')+(b.closest('.rt-keep')?OPT[b.dataset.opt]:(x?'In my list':'Add to my list'));});
 var t=document.getElementById('rt-pt');if(t)t.textContent=dn+' of '+n+' packed'+(n&&dn===n?' 🎉':'');var b=document.getElementById('rt-pb');if(b)b.style.width=(n?dn/n*100:0)+'%%';}
lists.forEach(function(ul){[].forEach.call(ul.querySelectorAll('li[data-rt]'),function(li){li.setAttribute('role','checkbox');li.tabIndex=0;
 function t(){var id=li.dataset.rt,k=ul.dataset.rtsec;if(S.done[id])delete S.done[id];else{S.done[id]=1;if(OPT[k])S.opt[k]=1;ev('tick',{item:id});}save();render();}
 li.addEventListener('click',t);li.addEventListener('keydown',function(e){if(e.key===' '||e.key==='Enter'){e.preventDefault();t();}});});});
var pr=document.getElementById('rt-print');if(pr)pr.addEventListener('click',function(){var h=document.documentElement;h.classList.add('rt-printing');ev('print');try{window.print();}catch(x){}setTimeout(function(){h.classList.remove('rt-printing');},800);});
var em=document.getElementById('rt-emf');if(em){var addr=document.getElementById('rt-addr'),err=document.getElementById('rt-emerr'),box=document.getElementById('rt-embox');
 try{var pm=localStorage.getItem('packyEmail');if(pm)addr.value=pm;}catch(x){}
 var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});};
 em.addEventListener('submit',function(e){e.preventDefault();var a=addr.value.trim(),btn=em.querySelector('button');err.hidden=true;btn.disabled=true;btn.textContent='Sending…';
  fetch('/api/email-chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({kind:'roadtrip',country:'japan',email:a,done:Object.keys(S.done),opt:Object.keys(S.opt)})}).then(function(r){return r.json();}).then(function(j){
   btn.disabled=false;btn.textContent='Email me my list';
   if(!j||!j.ok){err.textContent=(j&&j.error)||'Sorry, that did not work. Please try again.';err.hidden=false;ev('email',{ok:'failed'});return;}
   try{localStorage.setItem('packyEmail',a);}catch(x){}ev('email',{addons:Object.keys(S.opt).join('.')||'none'});
   box.innerHTML='<p class="rt-ok">Sent to <b>'+esc(a)+'</b> ✓ Check your inbox (and the spam folder, just in case).</p>';
  },function(){btn.disabled=false;btn.textContent='Email me my list';err.textContent='Sorry, that did not work. Please try again.';err.hidden=false;});});}
render();})();
""" % json.dumps(OPT)

KEEP = (KS + '<div class="rt-keep" id="keep"><style>' + CSS + '</style><h3>Keep your list</h3>'
        '<p>The whole list in your inbox, with your ticks and a link that opens it again. Add the kids and winter lists if you need them.</p>'
        '<div class="rt-adds" id="rt-adds"></div>'
        '<b id="rt-pt">0 packed</b><div class="rt-bar"><i id="rt-pb"></i></div>'
        '<div id="rt-embox"><form class="rt-em" id="rt-emf"><input type="email" id="rt-addr" required autocomplete="email" placeholder="you@example.com" aria-label="Your email">'
        '<button type="submit">Email me my list</button></form>'
        '<p class="rt-small">One email with this list. We don\'t add you to anything. <a href="/privacy-policy#roadtrip-email-privacy">Privacy</a></p>'
        '<p class="rt-err" id="rt-emerr" hidden></p></div>'
        '<button type="button" class="rt-pr" id="rt-print">🖨 Print my list</button>'
        '<script>' + JS + '</script></div>' + KE)

JUMP = (JS_ + '<p style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">'
        'Packing the car? Tap each item below as it goes in: your ticks stay on this phone, and you can '
        '<a href="#keep" style="color:#00C9A7;text-decoration:underline;">email or print your list</a> at the end.</p>' + JE)

s = re.sub(re.escape(KS) + ".*?" + re.escape(KE) + r"\n[ ]*", "", s, flags=re.S)
s = re.sub(re.escape(JS_) + ".*?" + re.escape(JE) + r"\n[ ]*", "", s, flags=re.S)
A = "<!-- SECTION 10: MISTAKES -->"
B = "<!-- SECTION 1: CAR ESSENTIALS -->"
if s.count(A) != 1 or s.count(B) != 1:
    die("the section markers changed")
s = s.replace(A, KEEP + "\n        " + A, 1).replace(B, JUMP + "\n        " + B, 1)
open(PAGE, "w", encoding="utf-8").write(s)

p = open(PRIV, encoding="utf-8").read()
MARK = '<span id="roadtrip-email-privacy"></span>'
if MARK not in p:
    a = 'or our <span id="carryon-email-privacy"></span>carry-on packing list to email you your list,'
    if p.count(a) != 1:
        die("privacy policy: the carry-on list email sentence changed")
    p = p.replace(a, a + ' or our ' + MARK + 'road trip packing list to email you your list,')
    r = '<p id="carryon-ticks">'
    if p.count(r) != 1:
        die("privacy policy: the carry-on ticks paragraph changed")
    p = p.replace(r, '<p id="roadtrip-ticks">The road trip packing list keeps your ticks and the add-on lists you chose in your own browser on that device, not on our servers; the email is made from them only when you ask for one.</p>\n    ' + r, 1)
    open(PRIV, "w", encoding="utf-8").write(p)
print("w202: %d lists, %d items on /blog/road-trip-packing-checklist" % (len(SECTIONS), len(ids)))
