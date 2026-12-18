"""
tick_list: the shared parts of the tick-off packing lists (B300 road trip by w202, B301 cruise by w203, B387 family by w227): the CSS, the
script (ticks and add-ons saved in the browser, "x of y packed", Print, "Email me my list" to api/email-chat.js) and the
"Keep your list" box. Each list is a <ul class="checklist" data-rtsec="<section>"> with <li data-rt="<id>"> items;
sections listed in `opt` are add-ons the reader switches on; several lists may share one section key
(the family list's age groups), each with its own count and one add-on button on the first. Imported by the page scripts, never run on its own.
"""
import json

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

JS_TPL = r"""
(function(){var K='__KEY__',OPT=__OPT__,S={done:{},opt:{}};
try{var o=JSON.parse(localStorage.getItem(K)||'{}');if(o&&typeof o==='object'){S.done=o.done||{};S.opt=o.opt||{};}}catch(x){}
var q=new URLSearchParams(location.search);
if(q.get('done')){S.done={};q.get('done').split('.').forEach(function(k){if(/^[a-z]{2}$/.test(k))S.done[k]=1;});}
if(q.get('opt')!==null){S.opt={};(q.get('opt')||'').split('.').forEach(function(k){if(OPT[k])S.opt[k]=1;});}
function save(){try{localStorage.setItem(K,JSON.stringify(S));}catch(x){}}
function ev(a,p){try{if(window.gtag)gtag('event','__EV__'+a,p||{});}catch(x){}}
var lists=[].slice.call(document.querySelectorAll('ul.checklist[data-rtsec]')),seen={},btns=[];
function on(k){return !OPT[k]||!!S.opt[k];}
function optBtn(k){var b=document.createElement('button');b.type='button';b.className='rt-opt';b.dataset.opt=k;b.addEventListener('click',function(){if(S.opt[k])delete S.opt[k];else S.opt[k]=1;save();render();ev('addon',{sec:k,on:S.opt[k]?'yes':'no'});});btns.push(b);return b;}
lists.forEach(function(ul){var k=ul.dataset.rtsec,c=document.createElement('div');c.className='rt-cnt';c.innerHTML='<b></b>';if(OPT[k]&&!seen[k]){seen[k]=1;c.appendChild(optBtn(k));}ul.parentNode.insertBefore(c,ul);ul._c=c;});
if(lists[0]){var h=document.createElement('p');h.className='rt-hint';h.textContent='__HINT__';lists[0].parentNode.insertBefore(h,lists[0]._c);}
var adds=document.getElementById('rt-adds');if(adds)Object.keys(OPT).forEach(function(k){adds.appendChild(optBtn(k));});
function render(){var n=0,dn=0;lists.forEach(function(ul){var k=ul.dataset.rtsec,a=ul.querySelectorAll('li[data-rt]'),d=0,u=on(k);
  [].forEach.call(a,function(li){var x=!!S.done[li.dataset.rt];li.classList.toggle('done',x);li.setAttribute('aria-checked',x);if(x)d++;});
  ul.classList.toggle('rt-off',!u);ul._c.classList.toggle('rt-cnt-off',!u);ul._c.querySelector('b').textContent=u?d+' of '+a.length+' packed':'Not in your list';if(u){n+=a.length;dn+=d;}});
 btns.forEach(function(b){var x=!!S.opt[b.dataset.opt];b.setAttribute('aria-pressed',x);b.textContent=(x?'✓ ':'+ ')+(b.closest('.rt-keep')?OPT[b.dataset.opt]:(x?'In my list':'Add to my list'));});
 var t=document.getElementById('rt-pt');if(t)t.textContent=dn+' of '+n+' packed'+(n&&dn===n?' 🎉':'');var b=document.getElementById('rt-pb');if(b)b.style.width=(n?dn/n*100:0)+'%';}
lists.forEach(function(ul){[].forEach.call(ul.querySelectorAll('li[data-rt]'),function(li){li.setAttribute('role','checkbox');li.tabIndex=0;
 function t(){var id=li.dataset.rt,k=ul.dataset.rtsec;if(S.done[id])delete S.done[id];else{S.done[id]=1;if(OPT[k])S.opt[k]=1;ev('tick',{item:id});}save();render();}
 li.addEventListener('click',t);li.addEventListener('keydown',function(e){if(e.key===' '||e.key==='Enter'){e.preventDefault();t();}});});});
var pr=document.getElementById('rt-print');if(pr)pr.addEventListener('click',function(){var h=document.documentElement;h.classList.add('rt-printing');ev('print');try{window.print();}catch(x){}setTimeout(function(){h.classList.remove('rt-printing');},800);});
var em=document.getElementById('rt-emf');if(em){var addr=document.getElementById('rt-addr'),err=document.getElementById('rt-emerr'),box=document.getElementById('rt-embox');
 try{var pm=localStorage.getItem('packyEmail');if(pm)addr.value=pm;}catch(x){}
 var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});};
 em.addEventListener('submit',function(e){e.preventDefault();var a=addr.value.trim(),btn=em.querySelector('button');err.hidden=true;btn.disabled=true;btn.textContent='Sending…';
  fetch('/api/email-chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({kind:'__KIND__',country:'japan',email:a,done:Object.keys(S.done),opt:Object.keys(S.opt)})}).then(function(r){return r.json();}).then(function(j){
   btn.disabled=false;btn.textContent='Email me my list';
   if(!j||!j.ok){err.textContent=(j&&j.error)||'Sorry, that did not work. Please try again.';err.hidden=false;ev('email',{ok:'failed'});return;}
   try{localStorage.setItem('packyEmail',a);}catch(x){}ev('email',{addons:Object.keys(S.opt).join('.')||'none'});
   box.innerHTML='<p class="rt-ok">Sent to <b>'+esc(a)+'</b> ✓ Check your inbox (and the spam folder, just in case).</p>';
  },function(){btn.disabled=false;btn.textContent='Email me my list';err.textContent='Sorry, that did not work. Please try again.';err.hidden=false;});});}
render();})();
"""


def keep(start, end, key, kind, ev, hint, intro, privacy, opt):
    """The keep box between start and end markers, with the CSS and the script for the whole page."""
    js = (JS_TPL.replace("__KEY__", key).replace("__EV__", ev).replace("__HINT__", hint)
          .replace("__KIND__", kind).replace("__OPT__", json.dumps(opt)))
    return (start + '<div class="rt-keep" id="keep"><style>' + CSS + '</style><h3>Keep your list</h3>'
            '<p>' + intro + '</p>'
            '<div class="rt-adds" id="rt-adds"></div>'
            '<b id="rt-pt">0 packed</b><div class="rt-bar"><i id="rt-pb"></i></div>'
            '<div id="rt-embox"><form class="rt-em" id="rt-emf"><input type="email" id="rt-addr" required autocomplete="email" placeholder="you@example.com" aria-label="Your email">'
            '<button type="submit">Email me my list</button></form>'
            '<p class="rt-small">One email with this list. We don\'t add you to anything. <a href="/privacy-policy#' + privacy + '">Privacy</a></p>'
            '<p class="rt-err" id="rt-emerr" hidden></p></div>'
            '<button type="button" class="rt-pr" id="rt-print">🖨 Print my list</button>'
            '<script>' + js + '</script></div>' + end)
