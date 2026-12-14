#!/usr/bin/env python3
"""
w201: the airline cabin-bag check and a tick-off list on /blog/carry-on-packing-list (14 Dec 2026, B299, owner: "yes").

Search Console (14 Dec 2026): Google crawled the page but left it out of its index ("Crawled - currently not indexed"),
like other generic packing lists that say what thousands of pages say. This script gives it something of its own:

  1. "Cabin bag limits by airline": the old seven-line list (unsourced numbers) becomes a picker of airlines, each with
     its cabin bag and personal item limits as written on the airline's own baggage page, the page named (not linked,
     D59) and the date we read it; a "Does my bag fit?" check (size in cm and weight against the picked airline); and
     a plain table of every airline in the HTML, so search engines read all of it.
  2. The article's five checklists (clothing, toiletries, tech, documents, extras) become tick-off lists: ticks are
     saved in the browser (localStorage), each list counts "x of y packed", and a "Keep your list" box sends the list
     and the picked airline's limits by email ("Email me my list", api/email-chat.js kind 'carryon', D58) or prints it.
  3. A jump line near the top: "Flying soon? Check your airline's cabin bag limit".

  The data:  api/_carryon.js (AIRLINES, SECTIONS), shared with the email. Every airline fact comes from
             docs/research/cabin-bag-sources.md (the airline's own page, read 14 Dec 2026); the list items are the
             article's own words (this script fails if an item is not in the page). No prices, no partner names.
  Page:      between <!-- ps-carryon:start --> and <!-- ps-carryon:end --> in place of the airline list, and
             data-co ids on the checklist items; rebuilt on every run (idempotent). Also a sentence in the privacy
             policy (span id="carryon-email-privacy").

Run after the page generators, before w64 and the other post-processors; then w69 (read times), w174 (the table swipes
on phones) and the usual chain:
  python3 tools/w201_carry_on_tool.py
"""
import html
import json
import os
import re
import sys

ROOT = os.getcwd()
PAGE = os.path.join(ROOT, "public", "blog", "carry-on-packing-list.html")
PRIV = os.path.join(ROOT, "public", "privacy-policy.html")
START, END = "<!-- ps-carryon:start -->", "<!-- ps-carryon:end -->"
JSTART, JEND = "<!-- ps-carryon-jump:start -->", "<!-- ps-carryon-jump:end -->"


def die(m):
    sys.exit("w201 aborted, nothing written: " + m)


def js_json(name):
    src = open(os.path.join(ROOT, "api", "_carryon.js"), encoding="utf-8").read()
    m = re.search(r"export const " + name + r" = (\[.*?\]);\s*$", src, re.S | re.M)
    if not m:
        die("api/_carryon.js: " + name + " not found")
    return json.loads(m.group(1))


AIRLINES, SECTIONS = js_json("AIRLINES"), js_json("SECTIONS")
e = html.escape
REGIONS = []
for a in AIRLINES:
    if not re.fullmatch(r"[a-z0-9]{2,12}", a["k"]):
        die("bad airline key " + a["k"])
    for f in ("name", "reg", "bag", "item", "src", "checked"):
        if not a.get(f):
            die("airline %s: no %s" % (a["k"], f))
    if re.search(r"https?://", json.dumps(a)):
        die("an outbound link in airline " + a["k"] + " (D59: name the page, do not link it)")
    if a["reg"] not in REGIONS:
        REGIONS.append(a["reg"])
if len({a["k"] for a in AIRLINES}) != len(AIRLINES):
    die("duplicate airline key")

s = open(PAGE, encoding="utf-8").read()

# --- 1. the checklists: a data-co id on each item (the page's own words must match api/_carryon.js) ---
ids = []
for sec in SECTIONS:
    hm = re.search(r'(<div class="checklist"[^>]*>\s*<h3>[^<]*?' + re.escape(sec["h"]) + r'[^<]*</h3>\s*<ul>)(.*?)(</ul>)', s, re.S)
    if not hm:
        die("checklist '%s' not found" % sec["h"])
    body = hm.group(2)
    lis = re.findall(r"<li(?: data-co=\"[a-z]{2}\")?>(.*?)</li>", body, re.S)
    if len(lis) != len(sec["items"]):
        die("checklist '%s' has %d items, api/_carryon.js has %d" % (sec["h"], len(lis), len(sec["items"])))
    new = body
    for (k, t), li in zip(sec["items"], lis):
        if html.unescape(re.sub(r"\s+", " ", li).strip()) != t:
            die("checklist item %s changed on the page: %r" % (k, li))
        ids.append(k)
    n = iter(sec["items"])
    new = re.sub(r"<li(?: data-co=\"[a-z]{2}\")?>", lambda m: '<li data-co="%s">' % next(n)[0], body)
    head = hm.group(1)
    if 'data-cosec' not in head:
        head = head.replace('<div class="checklist"', '<div class="checklist" data-cosec="%s"' % sec["k"], 1)
    else:
        head = re.sub(r'data-cosec="[a-z]+"', 'data-cosec="%s"' % sec["k"], head)
    s = s[:hm.start()] + head + new + hm.group(3) + s[hm.end():]
if len(set(ids)) != len(ids):
    die("duplicate item id")


# --- 2. the airline block ---
def dims(d):
    return " × ".join(str(x) for x in d) + " cm"


def bag_txt(b):
    if not b:
        return ""
    p = []
    if b.get("cm"):
        p.append(dims(b["cm"]))
    if b.get("lin"):
        p.append("up to %s cm in total (length + width + height)" % b["lin"])
    if b.get("kg"):
        p.append("%s kg" % b["kg"])
    elif b.get("kg") == 0:
        p.append("no weight limit stated")
    return ", ".join(p)


opts = ""
for r in REGIONS:
    opts += '<optgroup label="%s">' % e(r) + "".join(
        '<option value="%s">%s</option>' % (a["k"], e(a["name"])) for a in AIRLINES if a["reg"] == r) + "</optgroup>"

cards = ""
for a in AIRLINES:
    b, it = a["bag"], a["item"]
    rows = '<div class="pco-l"><span>Cabin bag</span><b>%s</b>%s</div>' % (e(bag_txt(b)), '<small>%s</small>' % e(b["note"]) if b.get("note") else "")
    if it.get("none"):
        rows += '<div class="pco-l"><span>Personal item</span><b>%s</b></div>' % e(it["none"])
    else:
        rows += '<div class="pco-l"><span>Personal item</span><b>%s</b>%s</div>' % (e(bag_txt(it) or "allowed"), '<small>%s</small>' % e(it["note"]) if it.get("note") else "")
    if a.get("fare"):
        rows += '<p class="pco-fare">%s</p>' % e(a["fare"])
    cards += ('<div class="pco-card" data-air="%s" data-cm="%s" data-lin="%s" data-kg="%s" hidden><h3>%s</h3>%s'
              '<p class="pco-src">From %s, read %s. Airlines change these rules: check your booking before you fly.</p></div>') % (
        a["k"], ",".join(str(x) for x in (b.get("cm") or [])), b.get("lin") or "", b.get("kg") or "", e(a["name"]), rows, e(a["src"]), e(a["checked"]))

def short(b):
    p = []
    if b.get("cm"):
        p.append("×".join(str(x) for x in b["cm"]) + " cm")
    if b.get("lin"):
        p.append("%s cm total" % b["lin"])
    if b.get("kg"):
        p.append("%s kg" % b["kg"])
    elif b.get("kg") == 0:
        p.append("no kg limit")
    return " · ".join(p)


DATES = sorted({a["checked"] for a in AIRLINES})
table = ('<table class="pco-t"><thead><tr><th>Airline</th><th>Cabin bag</th><th>Personal item</th></tr></thead><tbody>' +
         "".join('<tr><td><b>%s</b>%s</td><td>%s</td><td>%s</td></tr>' % (
             e(re.sub(r" \(.*\)$", "", a["name"])), '<small>%s</small>' % e(re.search(r"\((.*)\)$", a["name"]).group(1)) if "(" in a["name"] else "",
             e(short(a["bag"])), e("under-seat bag only" if a["item"].get("none") else (short(a["item"]) or "small item, no size given"))) for a in AIRLINES) +
         "</tbody></table>")

CSS = """
.pco{font-family:"DM Sans",sans-serif;background:#E7FAF5;border:2px solid #00C9A7;border-radius:14px;padding:18px;margin:20px 0 28px}
.pco>p.pco-sub{margin:0 0 12px;font-size:.95rem;color:#444}
.pco label.pco-ql{display:block;font-weight:700;font-size:.93rem;margin:0 0 6px;color:#0f0f23}
.pco select{width:100%;font:inherit;font-size:1rem;padding:11px 12px;border:2px solid #cdeee5;border-radius:10px;background:#fff;color:#0f0f23}
.pco-card{background:#fff;border-radius:12px;padding:14px;margin-top:12px}
.pco-card h3{margin:0 0 8px;font-size:1.1rem;color:#0f0f23}
.pco-l{padding:8px 0;border-top:1px solid #eef3f1}.pco-l:first-of-type{border-top:0}
.pco-l span{display:block;font-size:.78rem;text-transform:uppercase;letter-spacing:.04em;color:#0a8f78;font-weight:700}
.pco-l b{display:block;color:#0f0f23;font-size:1rem}
.pco-l small{display:block;color:#666;font-size:.84rem;line-height:1.45;margin-top:2px}
.pco-fare{font-size:.86rem;color:#444;margin:8px 0 0;background:#fff8e6;border-radius:8px;padding:8px 10px}
.pco-src{font-size:.8rem;color:#777;margin:10px 0 0;line-height:1.45}
.pco-fit{background:#fff;border-radius:12px;padding:14px;margin-top:12px}
.pco-fit h3{margin:0 0 4px;font-size:1.02rem;color:#0f0f23}.pco-fit p{margin:0 0 10px;font-size:.86rem;color:#555}
.pco-in{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}
.pco-in label{font-size:.76rem;color:#555;font-weight:700}
.pco-in input{width:100%;box-sizing:border-box;font:inherit;font-size:1rem;padding:9px 8px;border:2px solid #cdeee5;border-radius:10px;margin-top:3px}
.pco-res{margin:10px 0 0;font-weight:700;font-size:.95rem;border-radius:10px;padding:10px 12px}
.pco-res.ok{background:#e3f8ef;color:#0a6b55}.pco-res.no{background:#fde8ec;color:#b4233a}
.pco-tw{margin-top:16px}.pco-tw h3{font-size:1.02rem;margin:0 0 6px;color:#0f0f23}
.pco-t{width:100%;border-collapse:collapse;background:#fff;font-size:.86rem}
.pco-t th{background:#00C9A7;color:#fff;text-align:left;padding:8px}.pco-t td{padding:8px;border-top:1px solid #e3ece9;vertical-align:top}
.pco-t td small{display:block;color:#777;font-size:.76rem}.pco-tw>p{font-size:.8rem;color:#666;margin:6px 0 0}
.checklist[data-cosec] li{cursor:pointer;user-select:none}
.checklist[data-cosec] li.done{color:#999;text-decoration:line-through}
.co-cnt{float:right;font-size:.8rem;color:#888;font-weight:500}
.co-hint{font-size:.86rem;color:#0a7a63;font-weight:500;margin:-4px 0 10px}
.co-keep{font-family:"DM Sans",sans-serif;background:#E7FAF5;border:2px solid #00C9A7;border-radius:14px;padding:16px;margin:16px 0 28px}
.co-keep h3{margin:0 0 4px;font-size:1.05rem;color:#0f0f23}.co-keep p{margin:0 0 10px;font-size:.88rem;color:#555}
.co-bar{height:10px;background:#d3efe8;border-radius:9px;margin:4px 0 12px;overflow:hidden}.co-bar i{display:block;height:100%;width:0;background:#00C9A7;transition:width .3s}
.co-em{display:flex;gap:8px}
.co-em input{flex:1;min-width:0;font:inherit;font-size:1rem;padding:10px 12px;border:2px solid #cdeee5;border-radius:10px}
.co-em button{border:0;background:#E94560;color:#fff;font:inherit;font-weight:700;border-radius:10px;padding:10px 16px;cursor:pointer;white-space:nowrap}
.co-pr{margin-top:10px;background:#fff;color:#0f0f23;border:1.5px solid #0f0f23;border-radius:10px;padding:9px 14px;font:inherit;font-weight:700;cursor:pointer}
.co-small{font-size:.8rem;color:#666;margin-top:6px}.co-ok{font-size:.92rem;color:#0f0f23;margin:6px 0 0}.co-err{font-size:.9rem;color:#b4233a;margin:6px 0 0}
@media (max-width:480px){.pco{padding:14px 12px}.pco-in{grid-template-columns:repeat(2,minmax(0,1fr))}.co-em{flex-direction:column}}
@media print{html.co-printing body *{visibility:hidden}html.co-printing .checklist[data-cosec],html.co-printing .checklist[data-cosec] *,html.co-printing #co-airprint,html.co-printing #co-airprint *{visibility:visible}
.co-keep,.co-hint{display:none!important}}
"""

JS = r"""
(function(){var R=document.getElementById('carryon-air');if(!R)return;
var K='psCarryOn',S={air:'',done:{}};try{var o=JSON.parse(localStorage.getItem(K)||'{}');if(o&&typeof o==='object'){S.air=o.air||'';S.done=o.done||{};}}catch(x){}
var q=new URLSearchParams(location.search);if(/^[a-z0-9]{2,12}$/.test(q.get('air')||''))S.air=q.get('air');
if(q.get('done')){S.done={};q.get('done').split('.').forEach(function(k){if(/^[a-z]{2}$/.test(k))S.done[k]=1;});}
function save(){try{localStorage.setItem(K,JSON.stringify(S));}catch(x){}}
function ev(a,p){try{if(window.gtag)gtag('event','carryon_'+a,p||{});}catch(x){}}
var sel=R.querySelector('#pco-air'),cards=[].slice.call(R.querySelectorAll('.pco-card')),fit=R.querySelector('#pco-fit'),res=R.querySelector('#pco-res');
function card(){return cards.filter(function(c){return c.dataset.air===S.air;})[0];}
function check(){var c=card(),v=['l','w','d','kg'].map(function(k){return parseFloat(R.querySelector('#pco-'+k).value);});res.hidden=true;if(!c)return;
 var cm=c.dataset.cm?c.dataset.cm.split(',').map(Number):[],lin=+c.dataset.lin||0,kg=+c.dataset.kg||0,d=v.slice(0,3),have=d.every(function(x){return x>0;}),why=[];
 if(!have&&!(v[3]>0))return;
 if(have&&cm.length===3){var a=d.slice().sort(function(x,y){return y-x;}),b=cm.slice().sort(function(x,y){return y-x;});a.forEach(function(x,i){if(x>b[i])why.push((Math.round((x-b[i])*10)/10)+' cm too '+['long','wide','deep'][i]);});}
 if(have&&lin){var t=d[0]+d[1]+d[2];if(t>lin)why.push(Math.round(t-lin)+' cm over the '+lin+' cm total');}
 if(v[3]>0&&kg&&v[3]>kg)why.push((Math.round((v[3]-kg)*10)/10)+' kg too heavy');
 res.hidden=false;res.className='pco-res '+(why.length?'no':'ok');
 res.textContent=why.length?'Over the limit: '+why.join(', ')+'.':'Within this airline\'s cabin bag limit'+(have?'':' for weight')+(kg||!(v[3]>0)?'':' (no weight limit stated)')+'. Wheels and handles count in the size.';
 ev('fit',{air:S.air,ok:why.length?'no':'yes'});}
function show(){sel.value=S.air;cards.forEach(function(c){c.hidden=c.dataset.air!==S.air;});fit.hidden=!S.air;check();}
sel.addEventListener('change',function(){S.air=sel.value;save();show();ev('airline',{air:S.air});});
['l','w','d','kg'].forEach(function(k){R.querySelector('#pco-'+k).addEventListener('input',check);});
var lis=[].slice.call(document.querySelectorAll('.checklist[data-cosec] li[data-co]'));
function render(){var n=0,dn=0;[].forEach.call(document.querySelectorAll('.checklist[data-cosec]'),function(box){var a=box.querySelectorAll('li[data-co]'),d=0;
  [].forEach.call(a,function(li){var on=!!S.done[li.dataset.co];li.classList.toggle('done',on);li.setAttribute('aria-checked',on);if(on)d++;});
  n+=a.length;dn+=d;box.querySelector('.co-cnt').textContent=d+' of '+a.length;});
 var t=document.getElementById('co-pt');if(t)t.textContent=dn+' of '+n+' packed'+(n&&dn===n?' 🎉':'');var b=document.getElementById('co-pb');if(b)b.style.width=(n?dn/n*100:0)+'%';}
lis.forEach(function(li){li.setAttribute('role','checkbox');li.tabIndex=0;function t(){var id=li.dataset.co;if(S.done[id])delete S.done[id];else{S.done[id]=1;ev('tick',{item:id});}save();render();}
 li.addEventListener('click',t);li.addEventListener('keydown',function(e){if(e.key===' '||e.key==='Enter'){e.preventDefault();t();}});});
[].forEach.call(document.querySelectorAll('.checklist[data-cosec] h3'),function(h){var c=document.createElement('span');c.className='co-cnt';h.appendChild(c);});
var first=document.querySelector('.checklist[data-cosec]');if(first){var hint=document.createElement('p');hint.className='co-hint';hint.textContent='Tap an item when it is in your bag ✓ Your ticks stay on this phone.';first.parentNode.insertBefore(hint,first);}
var pr=document.getElementById('co-print');if(pr)pr.addEventListener('click',function(){var h=document.documentElement;h.classList.add('co-printing');ev('print');try{window.print();}catch(x){}setTimeout(function(){h.classList.remove('co-printing');},800);});
var em=document.getElementById('co-emf');if(em){var addr=document.getElementById('co-addr'),err=document.getElementById('co-emerr'),box=document.getElementById('co-embox');
 try{var pm=localStorage.getItem('packyEmail');if(pm)addr.value=pm;}catch(x){}
 var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});};
 em.addEventListener('submit',function(e){e.preventDefault();var a=addr.value.trim(),btn=em.querySelector('button');err.hidden=true;btn.disabled=true;btn.textContent='Sending…';
  fetch('/api/email-chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({kind:'carryon',country:'japan',email:a,air:S.air,done:Object.keys(S.done)})}).then(function(r){return r.json();}).then(function(j){
   btn.disabled=false;btn.textContent='Email me my list';
   if(!j||!j.ok){err.textContent=(j&&j.error)||'Sorry, that did not work. Please try again.';err.hidden=false;ev('email',{ok:'failed'});return;}
   try{localStorage.setItem('packyEmail',a);}catch(x){}ev('email',{air:S.air||'none'});
   box.innerHTML='<p class="co-ok">Sent to <b>'+esc(a)+'</b> ✓ Check your inbox (and the spam folder, just in case).</p>';
  },function(){btn.disabled=false;btn.textContent='Email me my list';err.textContent='Sorry, that did not work. Please try again.';err.hidden=false;});});}
show();render();})();
"""

BLOCK = (START + '\n<section class="pco" id="carryon-air"><style>' + CSS + '</style>'
         '<p class="pco-sub">Pick your airline to see its cabin bag limit as the airline itself writes it, with the date we read it. Then check whether your bag fits.</p>'
         '<label class="pco-ql" for="pco-air">Your airline</label><select id="pco-air"><option value="">Choose an airline</option>' + opts + '</select>'
         + cards +
         '<div class="pco-fit" id="pco-fit" hidden><h3>Does my bag fit?</h3><p>Measure with wheels and handles. Leave weight empty if you have no scale.</p>'
         '<div class="pco-in"><label>Height cm<input type="number" inputmode="decimal" min="0" id="pco-l"></label><label>Width cm<input type="number" inputmode="decimal" min="0" id="pco-w"></label>'
         '<label>Depth cm<input type="number" inputmode="decimal" min="0" id="pco-d"></label><label>Weight kg<input type="number" inputmode="decimal" min="0" step="0.1" id="pco-kg"></label></div>'
         '<p class="pco-res" id="pco-res" aria-live="polite" hidden></p></div>'
         '<div class="pco-tw" id="co-airprint"><h3>All %d airlines at a glance</h3>' % len(AIRLINES) + table + '<p>Economy, lowest standard fare. Each airline\'s own baggage page, read %s; pick the airline above for its notes and fare differences.</p></div>' % " and ".join(DATES) + ''
         '<script>' + JS + '</script></section>\n' + END)

KEEP = ('<!-- ps-carryon-keep:start --><div class="co-keep" id="co-keep"><h3>Keep your list</h3>'
        '<p>The whole list in your inbox, with your ticks and your airline\'s cabin bag limit, and a link that opens it again.</p>'
        '<b id="co-pt">0 packed</b><div class="co-bar"><i id="co-pb"></i></div>'
        '<div id="co-embox"><form class="co-em" id="co-emf"><input type="email" id="co-addr" required autocomplete="email" placeholder="you@example.com" aria-label="Your email">'
        '<button type="submit">Email me my list</button></form>'
        '<p class="co-small">One email with this list. We don\'t add you to anything. <a href="/privacy-policy#packy-email-privacy">Privacy</a></p>'
        '<p class="co-err" id="co-emerr" hidden></p></div>'
        '<button type="button" class="co-pr" id="co-print">🖨 Print my list</button></div><!-- ps-carryon-keep:end -->')

JUMP = (JSTART + '<p style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">'
        'Flying soon? <a href="#airline" style="color:#00C9A7;text-decoration:underline;">Check your airline\'s cabin bag limit</a> '
        '(%d airlines, from their own baggage pages) and tick off this list as you pack.</p>' % len(AIRLINES) + JEND)

# the airline list -> the block
if START in s:
    a, b = s.index(START), s.index(END) + len(END)
    s = s[:a] + BLOCK + s[b:]
else:
    m = re.search(r'<div class="checklist">\s*<h3>[^<]*Size &amp; Weight Limits by Airline</h3>.*?</div>|<div class="checklist">\s*<h3>[^<]*Size & Weight Limits by Airline</h3>.*?</div>', s, re.S)
    if not m:
        die("the old airline list not found")
    s = s[:m.start()] + BLOCK + s[m.end():]
H2_OLD, H2_NEW = '<h2 id="airline">Common Airline Carry-On Limits</h2>', '<h2 id="airline">Cabin Bag Limits by Airline</h2>'
if H2_OLD in s:
    s = s.replace(H2_OLD, H2_NEW, 1)
if s.count(H2_NEW) != 1:
    die("the airline heading not found once")
s = s.replace('data-psn="list-airline">Common Airline Carry-On Limits</a>', 'data-psn="list-airline">Cabin Bag Limits by Airline</a>')

# the keep box after the last checklist
s = re.sub(r"\n?<!-- ps-carryon-keep:start -->.*?<!-- ps-carryon-keep:end -->", "", s, flags=re.S)
last = SECTIONS[-1]
m = re.search(r'<div class="checklist" data-cosec="%s">.*?</div>' % last["k"], s, re.S)
if not m:
    die("the last checklist not found")
s = s[:m.end()] + "\n" + KEEP + s[m.end():]

# the jump line before the first section
s = re.sub(re.escape(JSTART) + ".*?" + re.escape(JEND) + r"\n?", "", s, flags=re.S)
if s.count('<h2 id="why">') != 1:
    die("the first section heading not found")
s = s.replace('<h2 id="why">', JUMP + '\n<h2 id="why">', 1)
open(PAGE, "w", encoding="utf-8").write(s)

p = open(PRIV, encoding="utf-8").read()
MARK = '<span id="carryon-email-privacy"></span>'
if MARK not in p:
    a = 'or our <span id="winter-email-privacy"></span>winter packing list to email you your list,'
    if p.count(a) != 1:
        die("privacy policy: the winter list email sentence changed")
    p = p.replace(a, a + ' or our ' + MARK + 'carry-on packing list to email you your list,')
    r = '<p id="winter-ticks">'
    if p.count(r) != 1:
        die("privacy policy: the winter ticks paragraph changed")
    p = p.replace(r, '<p id="carryon-ticks">The carry-on packing list keeps your airline and your ticks in your own browser on that device, not on our servers; the email is made from them only when you ask for one.</p>\n    ' + r, 1)
    open(PRIV, "w", encoding="utf-8").write(p)
print("w201: %d airlines and %d list items on /blog/carry-on-packing-list" % (len(AIRLINES), len(ids)))
