#!/usr/bin/env python3
"""
w136: the winter packing list that fits the trip, on /blog/winter-travel-packing-list (owner, 4 Dec 2026).

Search Console (3 months to 1 Dec 2026): the page is shown at about position 18 (8.2 for "how to pack for a winter
trip") and gets no clicks; its checklist was a static 8-row table like thousands of others. This script replaces that
table with a tool: the reader picks how cold it gets (four bands, °C and °F), how long the trip is and whether there is
snow or ice, and the list shows only what that trip needs, with quantities. Ticks are saved in the browser
(localStorage), a progress bar counts them, "Print my list" prints only the list, and "Email me my list" sends it
(api/email-chat.js kind 'winter', D58 as widened on 3 Dec 2026). Every item is written into the page as plain HTML (so
search engines read all of it); the script only shows, hides and counts.

  The items:   api/_winter.js (ITEMS, SECTIONS, BANDS, NIGHTS, JAPAN), shared with the email. Packing advice from the
               article itself; the three "Going to Japan?" buttons from docs/research, each source named, never linked.
  Partners:    eSIM under "Mobile data", tours under "Snow trousers", travel medical insurance under its own item,
               labelled "(partner link)" (D47). Placement ids winter-list-<key>.
  Page:        between <!-- ps-winter:start --> and <!-- ps-winter:end -->, in place of the static table under the
               "Winter Travel Packing Checklist" heading (its id stays, so the jump tile still works); rebuilt on every
               run (idempotent). Also a sentence in the privacy policy (span id="winter-email-privacy").

Run right after w135, before w64 and the other post-processors (w121 gives the short link its Sub ID):
  python3 tools/w136_winter_list.py
"""
import html
import json
import os
import re
import sys

ROOT = os.getcwd()
PAGE = os.path.join(ROOT, "public", "blog", "winter-travel-packing-list.html")
PRIV = os.path.join(ROOT, "public", "privacy-policy.html")
START, END = "<!-- ps-winter:start -->", "<!-- ps-winter:end -->"
OLD_A = "<p>Print and check off items as you prepare:</p>"   # the static table this replaces (first run only)
OLD_B = "</table>"


def die(m):
    sys.exit("w136 aborted, nothing written: " + m)


def js_json(name):
    src = open(os.path.join(ROOT, "api", "_winter.js"), encoding="utf-8").read()
    m = re.search(r"export const " + name + r" = (\[.*?\]);\s*$", src, re.S | re.M)
    if not m:
        die("api/_winter.js: " + name + " not found")
    return json.loads(m.group(1))


ITEMS, SECTIONS, BANDS, NIGHTS, JAPAN = (js_json(n) for n in ("ITEMS", "SECTIONS", "BANDS", "NIGHTS", "JAPAN"))
if len({i["id"] for i in ITEMS}) != len(ITEMS):
    die("duplicate item id")
for i in ITEMS:
    if i["sec"] not in SECTIONS or not re.fullmatch(r"[a-z]{2}", i["id"]) or not 1 <= i["lo"] <= i["hi"] <= 4:
        die("bad item " + i["id"])
    if i["q"] is not None and len(i["q"]) != len(NIGHTS):
        die("item " + i["id"] + ": one quantity per trip length")
    if re.search(r"https?://", i["d"] + i["t"]):
        die("an outbound link in item " + i["id"] + " (D59)")
for j in JAPAN:
    if re.search(r"https?://", j["note"]):
        die("an outbound link in the Japan note " + j["k"] + " (D59: name the source, do not link it)")

SW = "ari---website---winter-list---dec-2026"
OFFERS = {   # key: [line, button, partner link]
    "esim": ["Data that works when you land:", "See eSIM plans", "https://airalo.tpo.lu/6NtdcKNP"],
    "tours": ["Snow days out:", "Browse snow tours and day trips", "https://www.getyourguide.com/s/?q=snow%20day%20trip&partner_id=D7IXONS&cmp=ps-winter-list"],
    "insurance": ["Before you go:", "Get a travel medical insurance quote", "https://safetywing.com/nomad-insurance?referenceID=26492686&campaign=%s&utm_campaign=%s&utm_source=26492686&utm_medium=Ambassador" % (SW, SW)],
}
for i in ITEMS:
    if i["p"] and i["p"] not in OFFERS:
        die("no partner link for " + i["p"])

e = html.escape


def item_html(i):
    q = "" if i["q"] is None else '<span class="pwl-q" data-q="%s">× %s</span>' % (e("|".join(i["q"])), e(i["q"][1]))
    tag = ""
    if i["snow"]:
        tag = '<span class="pwl-tag">snow</span>'
    elif i["lo"] >= 3:
        tag = '<span class="pwl-tag">very cold</span>' if i["lo"] == 4 else '<span class="pwl-tag">below 0°C</span>'
    offer = ""
    if i["p"]:
        line, btn, url = OFFERS[i["p"]]
        offer = ('<span class="pwl-off">%s <a href="%s" target="_blank" rel="nofollow noopener sponsored" data-ps-placement="winter-list-%s">%s → '
                 '<small>(partner link)</small></a></span>' % (e(line), e(url), i["p"], e(btn)))
    return ('<label class="pwl-it" data-id="%s" data-lo="%d" data-hi="%d" data-snow="%d"><input type="checkbox" aria-label="Packed: %s">'
            '<span class="pwl-tx"><b>%s</b>%s%s%s</span></label>%s') % (
        i["id"], i["lo"], i["hi"], 1 if i["snow"] else 0, e(i["t"]), e(i["t"]), q, tag,
        '<span class="pwl-why">%s</span>' % e(i["d"]) if i["d"] else "", offer)


cards = ""
for s in SECTIONS:
    its = [i for i in ITEMS if i["sec"] == s]
    if its:
        cards += '<div class="pwl-sec"><h3>%s<span class="pwl-cnt"></span></h3>%s</div>' % (e(s), "".join(item_html(i) for i in its))

band_btns = "".join('<button type="button" class="pwl-chip" data-k="c" data-v="%d">%s<small>%s</small></button>' % (n + 1, e(b[0]), e(b[1])) for n, b in enumerate(BANDS))
night_btns = "".join('<button type="button" class="pwl-chip" data-k="n" data-v="%d">%s</button>' % (n, e(t)) for n, t in enumerate(NIGHTS))
snow_btns = '<button type="button" class="pwl-chip" data-k="s" data-v="1">Yes</button><button type="button" class="pwl-chip" data-k="s" data-v="0">No</button>'
jp_btns = "".join('<button type="button" class="pwl-jp" data-jp="%s" data-c="%d" data-s="%d">%s</button>' % (j["k"], j["c"], j["s"], e(j["name"])) for j in JAPAN)
jp_notes = "".join('<p class="pwl-jpn" data-jpn="%s" hidden>%s</p>' % (j["k"], e(j["note"])) for j in JAPAN)

CSS = """
.pwl{font-family:"DM Sans",sans-serif;background:#E7FAF5;border:2px solid #00C9A7;border-radius:14px;padding:18px;margin:20px 0 28px}
.pwl p.pwl-sub{margin:0 0 14px;font-size:.95rem;color:#444}
.pwl-q0{background:#fff;border-radius:12px;padding:14px;margin-bottom:12px}
.pwl-q0 b.pwl-ql{display:block;font-size:.93rem;margin:0 0 8px;color:#0f0f23}
.pwl-q0 .pwl-row+b.pwl-ql,.pwl-q0 .pwl-jprow+b.pwl-ql{margin-top:14px}
.pwl-row{display:flex;flex-wrap:wrap;gap:8px}
.pwl-chip{border:1.5px solid #cdeee5;background:#fff;border-radius:999px;padding:8px 14px;font:inherit;font-size:.92rem;cursor:pointer;color:#0f0f23;line-height:1.25}
.pwl-chip small{display:block;font-size:.72rem;color:#888}
.pwl-chip.on{background:#00C9A7;border-color:#00C9A7;color:#fff;font-weight:700}.pwl-chip.on small{color:#e8fff9}
.pwl-jprow{font-size:.88rem;margin-top:10px;color:#444}
.pwl-jp{background:none;border:0;color:#0a8f78;text-decoration:underline;font:inherit;font-weight:700;cursor:pointer;padding:2px 5px}
.pwl-jp.on{color:#0f0f23;text-decoration:none;background:#E7FAF5;border-radius:6px}
.pwl-jpn{font-size:.8rem;color:#666;margin:6px 0 0;line-height:1.45}
.pwl-prog{background:#fff;border-radius:12px;padding:12px 14px;margin-bottom:8px}
.pwl-prog b{font-size:1rem;color:#0f0f23}
.pwl-bar{height:10px;background:#dff3ee;border-radius:9px;margin-top:8px;overflow:hidden}
.pwl-bar i{display:block;height:100%;width:0;background:#00C9A7;transition:width .3s}
.pwl-hint{font-size:.86rem;color:#0a7a63;font-weight:500;margin:8px 2px 0}
.pwl-sec{margin-top:16px}
.pwl-sec h3{display:flex;justify-content:space-between;align-items:baseline;gap:8px;margin:0 0 6px;font-size:1.02rem;color:#0f0f23}
.pwl-cnt{font-size:.8rem;color:#888;font-weight:500}
.pwl-it{display:flex;gap:12px;align-items:flex-start;background:#fff;border:1px solid #e3ece9;border-radius:10px;padding:11px 12px;margin:6px 0;cursor:pointer}
.pwl-it:hover{border-color:#00C9A7}
.pwl-it input{-webkit-appearance:none;appearance:none;flex:none;width:26px;height:26px;border:2px solid #00C9A7;border-radius:7px;background:#fff;margin:0;cursor:pointer;display:grid;place-content:center}
.pwl-it input::after{content:"";width:7px;height:13px;border:solid #fff;border-width:0 3px 3px 0;transform:rotate(45deg) translate(-1px,-1px);opacity:0}
.pwl-it input:checked{background:#00C9A7}.pwl-it input:checked::after{opacity:1}
.pwl-it input:focus-visible{outline:2px solid #0f0f23;outline-offset:2px}
.pwl-tx{min-width:0}
.pwl-tx b{color:#0f0f23;font-size:.97rem}
.pwl-q{color:#0a8f78;font-weight:700;margin-left:5px;white-space:nowrap}
.pwl-tag{font-size:.7rem;background:#fde8ec;color:#c2304b;border-radius:6px;padding:1px 6px;margin-left:6px;font-weight:700;white-space:nowrap}
.pwl-why{display:block;font-size:.84rem;color:#666;margin-top:2px;line-height:1.45}
.pwl-it.done{background:#f7fbfa}.pwl-it.done b{text-decoration:line-through;color:#999}
.pwl-off{display:block;margin:2px 0 10px 38px;font-size:.86rem;color:#444;background:#fff;border:1px dashed #00C9A7;border-radius:8px;padding:8px 10px}
.pwl-off a{color:#E94560!important;font-weight:700;text-decoration:none!important}
.pwl-off small{font-weight:400;color:#888}
.pwl-it[hidden],.pwl-off[hidden],.pwl-sec[hidden]{display:none}
.pwl-keep{background:#fff;border-radius:12px;padding:14px;margin-top:18px}
.pwl-keep h3{margin:0 0 4px;font-size:1.02rem;color:#0f0f23}
.pwl-keep p{margin:0 0 10px;font-size:.88rem;color:#555}
.pwl-em{display:flex;gap:8px}
.pwl-em input{flex:1;min-width:0;font:inherit;font-size:1rem;padding:10px 12px;border:2px solid #cdeee5;border-radius:10px}
.pwl-em button{border:0;background:#E94560;color:#fff;font:inherit;font-weight:700;border-radius:10px;padding:10px 16px;cursor:pointer;white-space:nowrap}
.pwl-pr{margin-top:10px;background:#fff;color:#0f0f23;border:1.5px solid #0f0f23;border-radius:10px;padding:9px 14px;font:inherit;font-weight:700;cursor:pointer}
.pwl-small{font-size:.8rem;color:#666;margin-top:6px}
.pwl-ok{font-size:.92rem;color:#0f0f23;margin:6px 0 0}
.pwl-err{font-size:.9rem;color:#b4233a;margin:6px 0 0}
@media (max-width:480px){.pwl{padding:14px 12px}.pwl-em{flex-direction:column}.pwl-off{margin-left:0}}
@media print{html.pwl-printing body *{visibility:hidden}html.pwl-printing #winter-list,html.pwl-printing #winter-list *{visibility:visible}
html.pwl-printing #winter-list{position:absolute;left:0;top:0;width:100%;border:0;background:#fff}
.pwl-q0,.pwl-keep,.pwl-off,.pwl-hint,.pwl-bar{display:none!important}.pwl-it{break-inside:avoid}}
"""

JS = r"""
(function(){var R=document.getElementById('winter-list');if(!R)return;
var K='psWinter',S={c:2,n:1,s:0,jp:'',done:{}};try{var o=JSON.parse(localStorage.getItem(K)||'{}');if(o&&typeof o==='object'){['c','n','s'].forEach(function(k){if(typeof o[k]==='number')S[k]=o[k];});S.jp=o.jp||'';S.done=o.done||{};}}catch(x){}
var q=new URLSearchParams(location.search);if(/^[1-4]$/.test(q.get('c')||''))S.c=+q.get('c');if(/^[0-2]$/.test(q.get('n')||''))S.n=+q.get('n');if(/^[01]$/.test(q.get('s')||''))S.s=+q.get('s');
if(q.get('done')){S.done={};q.get('done').split('.').forEach(function(k){if(/^[a-z]{2}$/.test(k))S.done[k]=1;});}
function save(){try{localStorage.setItem(K,JSON.stringify(S));}catch(x){}}
function ev(a,p){try{if(window.gtag)gtag('event','winter_'+a,p||{});}catch(x){}}
var its=[].slice.call(R.querySelectorAll('.pwl-it'));
function shown(el){var lo=+el.dataset.lo,hi=+el.dataset.hi;return S.c>=lo&&S.c<=hi&&(el.dataset.snow!=='1'||S.s===1);}
function render(){[].forEach.call(R.querySelectorAll('.pwl-chip'),function(b){var on=S[b.dataset.k]===+b.dataset.v;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on);});
 [].forEach.call(R.querySelectorAll('.pwl-jp'),function(b){b.classList.toggle('on',b.dataset.jp===S.jp);});
 [].forEach.call(R.querySelectorAll('.pwl-jpn'),function(p){p.hidden=p.dataset.jpn!==S.jp;});
 var n=0,dn=0;its.forEach(function(el){var show=shown(el),off=el.nextElementSibling;el.hidden=!show;if(off&&off.classList.contains('pwl-off'))off.hidden=!show;if(!show)return;
  var on=!!S.done[el.dataset.id];el.querySelector('input').checked=on;el.classList.toggle('done',on);n++;if(on)dn++;
  var qq=el.querySelector('.pwl-q');if(qq)qq.textContent='× '+qq.dataset.q.split('|')[S.n];});
 [].forEach.call(R.querySelectorAll('.pwl-sec'),function(c){var a=[].filter.call(c.querySelectorAll('.pwl-it'),function(x){return !x.hidden;});c.hidden=!a.length;c.querySelector('.pwl-cnt').textContent=a.filter(function(x){return x.classList.contains('done');}).length+' of '+a.length;});
 R.querySelector('#pwl-pt').textContent=dn+' of '+n+' packed'+(n&&dn===n?' 🎉':'');R.querySelector('#pwl-pb').style.width=(n?dn/n*100:0)+'%';}
its.forEach(function(el){el.querySelector('input').addEventListener('change',function(){var id=el.dataset.id;if(this.checked)S.done[id]=1;else delete S.done[id];save();render();if(this.checked)ev('tick',{item:id});});});
[].forEach.call(R.querySelectorAll('.pwl-chip'),function(b){b.addEventListener('click',function(){S[b.dataset.k]=+b.dataset.v;if(b.dataset.k!=='n')S.jp='';save();render();ev('answer',{q:b.dataset.k,v:b.dataset.v});});});
[].forEach.call(R.querySelectorAll('.pwl-jp'),function(b){b.addEventListener('click',function(){S.c=+b.dataset.c;S.s=+b.dataset.s;S.jp=b.dataset.jp;save();render();ev('japan',{place:S.jp});});});
R.querySelector('#pwl-print').addEventListener('click',function(){var h=document.documentElement;h.classList.add('pwl-printing');ev('print');try{window.print();}catch(x){}setTimeout(function(){h.classList.remove('pwl-printing');},800);});
window.addEventListener('afterprint',function(){document.documentElement.classList.remove('pwl-printing');});
var em=R.querySelector('#pwl-emf'),addr=R.querySelector('#pwl-addr'),err=R.querySelector('#pwl-emerr'),box=R.querySelector('#pwl-embox');
try{var pm=localStorage.getItem('packyEmail');if(pm)addr.value=pm;}catch(x){}
var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});};
em.addEventListener('submit',function(e){e.preventDefault();var a=addr.value.trim(),btn=em.querySelector('button');err.hidden=true;btn.disabled=true;btn.textContent='Sending…';
 fetch('/api/email-chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({kind:'winter',country:'japan',email:a,c:S.c,n:S.n,s:S.s,jp:S.jp,done:Object.keys(S.done)})}).then(function(r){return r.json();}).then(function(j){
  btn.disabled=false;btn.textContent='Email me my list';
  if(!j||!j.ok){err.textContent=(j&&j.error)||'Sorry, that did not work. Please try again.';err.hidden=false;ev('email',{ok:'failed'});return;}
  try{localStorage.setItem('packyEmail',a);}catch(x){}ev('email',{c:String(S.c)});
  box.innerHTML='<p class="pwl-ok">Sent to <b>'+esc(a)+'</b> ✓ Check your inbox (and the spam folder, just in case).</p>';
 },function(){btn.disabled=false;btn.textContent='Email me my list';err.textContent='Sorry, that did not work. Please try again.';err.hidden=false;});});
render();})();
"""

BLOCK = (START + '\n<section class="pwl" id="winter-list"><style>' + CSS + '</style>'
         '<p class="pwl-sub">Answer three questions and the list fits your trip: only what you need, with how many of each. Tick items as you pack; your ticks stay on this phone.</p>'
         '<div class="pwl-q0"><b class="pwl-ql">How cold will it get?</b><div class="pwl-row">' + band_btns + '</div>'
         '<div class="pwl-jprow">Going to Japan? ' + jp_btns + jp_notes + '</div>'
         '<b class="pwl-ql">How long is your trip?</b><div class="pwl-row">' + night_btns + '</div>'
         '<b class="pwl-ql">Snow or ice?</b><div class="pwl-row">' + snow_btns + '</div></div>'
         '<div class="pwl-prog" aria-live="polite"><b id="pwl-pt">0 packed</b><div class="pwl-bar"><i id="pwl-pb"></i></div></div>'
         '<p class="pwl-hint">Tap an item when it is in your bag ✓</p>'
         + cards +
         '<div class="pwl-keep"><h3>Keep your list</h3><p>The whole list in your inbox, with a link that opens it again with your answers and ticks.</p>'
         '<div id="pwl-embox"><form class="pwl-em" id="pwl-emf"><input type="email" id="pwl-addr" required autocomplete="email" placeholder="you@example.com" aria-label="Your email">'
         '<button type="submit">Email me my list</button></form>'
         '<p class="pwl-small">One email with this list. We don\'t add you to anything. <a href="/privacy-policy#packy-email-privacy">Privacy</a></p>'
         '<p class="pwl-err" id="pwl-emerr" hidden></p></div>'
         '<button type="button" class="pwl-pr" id="pwl-print">🖨 Print my list</button></div>'
         '<script>' + JS + '</script></section>\n' + END)

s = open(PAGE, encoding="utf-8").read()
if START in s:
    a, b = s.index(START), s.index(END) + len(END)
    s = s[:a] + BLOCK + s[b:]
else:
    if s.count(OLD_A) != 1:
        die("the static checklist's intro line not found once")
    a = s.index(OLD_A)
    b = s.index(OLD_B, a) + len(OLD_B)
    old = s[a:b]
    if 'class="checklist-table"' not in old or old.count("<table") != 1:
        die("the static checklist table is not where expected")
    keep = re.findall(r'<p style="background:#f0faf7[^\n]*?</p>', old)   # the flights callout between them stays, after the list
    s = s[:a] + BLOCK + ("\n" + "\n".join(keep) if keep else "") + s[b:]
open(PAGE, "w", encoding="utf-8").write(s)

p = open(PRIV, encoding="utf-8").read()
MARK = '<span id="winter-email-privacy"></span>'
if MARK not in p:
    a = 'or our <span id="checklist-email-privacy"></span>travel checklist to email you your checklist,'
    if p.count(a) != 1:
        die("privacy policy: the checklist email sentence changed")
    p = p.replace(a, a + ' or our ' + MARK + 'winter packing list to email you your list,')
    r = '<p id="checklist-ticks">'
    if p.count(r) != 1:
        die("privacy policy: the checklist ticks paragraph changed")
    p = p.replace(r, '<p id="winter-ticks">The winter packing list keeps your answers and ticks in your own browser on that device, not on our servers; the email is made from them only when you ask for one.</p>\n    ' + r, 1)
    open(PRIV, "w", encoding="utf-8").write(p)
print("w136: winter list with %d items on /blog/winter-travel-packing-list" % len(ITEMS))
