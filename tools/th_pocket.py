#!/usr/bin/env python3
"""
th_pocket: the shared shell of the Thailand Pocket Guides (16 Dec 2026, B308): the header with Chang the elephant, the
Add to Home Screen strip, the tabs, the GA4 tracker with its offline queue, tap-to-hear Thai words, "Ready offline",
the service worker and the manifest. Taken out of w207 (Suvarnabhumi, /bkk-pocket) when w208 (Don Mueang,
/dmk-pocket) was added; the Suvarnabhumi page came out byte for byte the same.

A guide script builds its tab panels with the helpers here (card, ul, tel, partner, src_line) and calls build(c) with:
W, V (cache name), KEY, AP (IATA code), PAGE, CHECKED, NAME, SHORT (home-screen name), DESC, OG, MAN_DESC, KICKER,
H1, THAI, FOOTSRC, WA_TEXT and TABS [(key, label, icon, html)]. Icons public/images/<key>-icon-{192,512,maskable-512}.png
and <key>-apple-touch-180.png must exist (tools/bkk_icons.mjs draws them).
"""
import html
import json
import os
import re
import sys
import urllib.parse

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import tile_icons  # noqa: E402

D = tile_icons.DRAW


def die(w, msg):
    sys.exit("%s: %s" % (w, msg))


def ic(name):
    return '<i class="ic" aria-hidden="true">%s</i>' % D[name]


def card(icon, title, body, cls=""):
    return '<section class="card%s"><h2>%s<span>%s</span></h2>%s</section>' % (cls, ic(icon), title, body)


def src_line(t):
    return '<p class="src">%s</p>' % t


def ul(items):
    return "<ul>" + "".join("<li>%s</li>" % x for x in items) + "</ul>"


def tel(num, label):
    n = re.sub(r"[^\d+]", "", num)
    return '<a class="tel" href="tel:%s"><b>%s</b><span>%s</span></a>' % (n, html.escape(num), label)


def partner(href, title, line, place):
    return ('<a class="pl" href="%s" target="_blank" rel="nofollow noopener sponsored" data-ps-placement="%s">'
            '<b>%s</b><span>%s</span><em>(partner link)</em></a>' % (href, place, title, line))


WORDS_LIST = [
    ("สวัสดี", "Sa-wat-dee (khrap / kha)", "Hello"),
    ("ขอบคุณ", "Khop khun (khrap / kha)", "Thank you"),
    ("ขอโทษ", "Kho thot", "Sorry, excuse me"),
    ("เท่าไหร่", "Tao rai?", "How much?"),
    ("ห้องน้ำอยู่ที่ไหน", "Hong nam yoo tee nai?", "Where is the toilet?"),
    ("เปิดมิเตอร์ได้ไหม", "Perd meter dai mai?", "Can you use the meter?"),
    ("ไม่เผ็ด", "Mai phet", "Not spicy"),
    ("ไม่เป็นไร", "Mai pen rai", "No problem, never mind"),
    ("ช่วยด้วย", "Chuay duay!", "Help!"),
]
WORDS = ('<div class="lead"><b>Tap to hear it.</b> Men end polite phrases with <b>khrap</b>, women with <b>kha</b>.</div>'
         '<div class="words">' + "".join(
             '<button type="button" class="word" data-say="%s"><span class="th" lang="th">%s</span><b>%s</b><span>%s</span><i aria-hidden="true">🔊</i></button>'
             % (html.escape(th), th, html.escape(rom), html.escape(en)) for th, rom, en in WORDS_LIST) + '</div>'
         '<p class="src">Your phone reads the Thai aloud with its own Thai voice, if it has one.</p>')


def next_card(key):
    return ('<section class="card next"><h2>%s<span>Plan the rest of your trip</span></h2>'
            '<a class="nx" href="/thailand?src=pk_%s"><b>Thailand hub</b><span>Visa check, trip costs and Ask Packy</span></a>'
            '<a class="nx" href="/thailand-budget?src=pk_%s"><b>Trip cost calculator</b><span>Temples, parks, boats and trains at official prices</span></a>'
            '<a class="nx" href="/blog/thailand-7-day-itinerary-mid-range?src=pk_%s"><b>Thailand in 7 days</b><span>Bangkok, Chiang Mai and the islands</span></a>'
            '</section>\n<!-- ps-pg-email-slot -->') % (ic("map"), key, key, key)   # w143 puts "Email me this guide" here (B310)


def xguide(key, to, label):
    """A link to the other Bangkok airport's Pocket Guide."""
    return '<p><a class="xg" href="/%s-pocket?src=pk_%s">%s &rarr;</a></p>' % (to, key, label)


def notes_say(w, notes, must):
    """Stops the build when a note no longer says a fact the guide states."""
    text = ""
    for n in notes:
        p = os.path.join(ROOT, "docs", "research", "thailand", n)
        if not os.path.exists(p):
            die(w, "research note missing: " + n)
        text += open(p, encoding="utf-8").read()
    flat = re.sub(r"\s+", " ", text)
    for m in must:
        if m not in flat:
            die(w, "the notes no longer say: " + m)


# Chang the elephant, from the /thailand hub
_hero = open(os.path.join(ROOT, "tools", "thailand_hero.py"), encoding="utf-8").read()
_m = re.search(r'(<svg viewBox="0 0 150 130".*?</svg>)', _hero, re.S)
if not _m:
    sys.exit("th_pocket: Chang's drawing was not found in tools/thailand_hero.py")
CHANG = _m.group(1)

TRACK = r"""<script>(function(){
  var ID='G-0C4Z7VVGPE', G='@K@', AP='@AP@', W=window;
  var dbg=/[?&]pgdebug\b/.test(location.search||'');
  function ls(k,v){ try{ if(v===undefined) return localStorage.getItem(k); localStorage.setItem(k,v); }catch(e){} return null; }
  var dnt=(navigator.doNotTrack==='1'||W.doNotTrack==='1'||navigator.globalPrivacyControl===true);
  W.pgDnt=dnt;
  function off(){ return dnt||ls('pgOff')==='1'; }
  var MODE=(navigator.standalone||(W.matchMedia&&W.matchMedia('(display-mode: standalone)').matches))?'app':'web';
  W.dataLayer=W.dataLayer||[]; function gt(){ W.dataLayer.push(arguments); }
  var loaded=false;
  function loadGA(){
    if(loaded||off()||!navigator.onLine) return; loaded=true;
    var cfg={transport_type:'beacon',allow_google_signals:false,allow_ad_personalization_signals:false,page_title:'Pocket Guide: '+G};
    if(dbg) cfg.debug_mode=true;
    gt('js',new Date()); gt('config',ID,cfg);
    var s=document.createElement('script'); s.async=true; s.src='https://www.googletagmanager.com/gtag/js?id='+ID; document.head.appendChild(s);
  }
  function qread(){ try{ return JSON.parse(ls('pgQ')||'[]'); }catch(e){ return []; } }
  function flush(){
    if(off()||!navigator.onLine) return; var a=qread(); if(!a.length) return; ls('pgQ','[]'); loadGA();
    var now=Date.now(); a.forEach(function(x){ if(!x||now-x.t>7*864e5) return; var p=x.p||{}; p.queued=1; p.age_min=Math.round((now-x.t)/6e4); gt('event',x.n,p); });
  }
  W.pgTrack=function(n,p){
    if(off()) return;
    p=p||{}; p.guide=G; p.airport=AP; p.mode=MODE;
    for(var k in p){ if(typeof p[k]==='string') p[k]=p[k].replace(/\s+/g,' ').trim().slice(0,100); }
    if(dbg||W.__pgTest){ (W.__pgLog=W.__pgLog||[]).push({n:n,p:p,online:navigator.onLine}); if(dbg&&W.console) console.log('[pg]',n,p); }
    if(!navigator.onLine){ var a=qread(); a.push({n:n,p:p,t:Date.now()}); ls('pgQ',JSON.stringify(a.slice(-60))); return; }
    loadGA(); flush(); gt('event',n,p);
  };
  W.addEventListener('online',flush);
  var errs=0; W.addEventListener('error',function(e){ if(errs++<3) W.pgTrack('pg_error',{msg:String(e&&e.message||'error')}); });
})();</script>"""

CSS = r"""
@font-face{font-family:"Fredoka";font-style:normal;font-weight:300 700;font-display:swap;src:url(/fonts/fredoka-latin.woff2) format("woff2")}
@font-face{font-family:"Nunito";font-style:normal;font-weight:200 1000;font-display:swap;src:url(/fonts/nunito-latin.woff2) format("woff2")}
:root{--red:#a3242c;--deep:#6e1820;--gold:#d4a017;--teal:#1f7a6a;--ink:#2a1a1c;--paper:#fbf4ea;--line:#ecd9c4}
*{box-sizing:border-box}
html,body{height:100%;margin:0}
body{display:flex;flex-direction:column;font:16px/1.5 "Nunito",sans-serif;color:var(--ink);background:var(--paper)
 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='48' height='48'%3E%3Cpath d='M24 8l6 6-6 6-6-6z' fill='none' stroke='%23e3c79a' stroke-width='1' opacity='.55'/%3E%3C/svg%3E")}
h1,h2,.tab span,.word b{font-family:"Fredoka",sans-serif}
.top{flex:0 0 auto;background:linear-gradient(135deg,var(--deep),var(--red));color:#fff;padding:calc(10px + env(safe-area-inset-top,0px)) 16px 12px;position:relative;overflow:hidden}
.top:after{content:"";position:absolute;left:0;right:0;bottom:0;height:5px;background:repeating-linear-gradient(90deg,var(--gold) 0 14px,#f6d57a 14px 20px)}
.top-in{max-width:760px;margin:0 auto;display:flex;gap:12px;align-items:center}
.chang{flex:0 0 auto;width:58px;height:58px;border-radius:16px;background:#fff6e6;display:flex;align-items:flex-end;justify-content:center;overflow:hidden;border:2px solid #f6d57a}
.chang svg{width:62px;height:auto;margin-bottom:-6px}
.tt{min-width:0}
.top h1{font-size:1.25rem;line-height:1.15;margin:0;font-weight:600}
.top h1 small{display:block;font:600 .8rem "Nunito",sans-serif;color:#f6d57a;letter-spacing:.02em}
.meta{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}
.meta span{font-size:.72rem;font-weight:800;background:rgba(255,255,255,.14);border-radius:999px;padding:2px 9px}
.meta .ok{background:#f6d57a;color:var(--deep)}
.inst{max-width:760px;margin:10px auto 0;padding:0 16px;width:100%}
.inst-b{display:flex;gap:10px;align-items:center;background:#fff;border:2px solid var(--deep);border-radius:16px;padding:10px 12px}
.inst-b b{font-family:"Fredoka",sans-serif;font-weight:600}
.inst-b p{margin:0;font-size:.88rem;flex:1;min-width:0}
.inst-b button{font:800 .85rem "Nunito",sans-serif;border:0;border-radius:999px;padding:8px 12px;background:var(--red);color:#fff;cursor:pointer;flex:0 0 auto}
.inst-b .x{background:none;color:#8a6d6f;padding:4px 6px;font-size:1.1rem}
.how{display:none;margin-top:8px;background:#fff;border:1px dashed var(--line);border-radius:12px;padding:10px 12px;font-size:.88rem}
.how.on{display:block}.how ol{margin:4px 0 0 18px;padding:0}
.panels{flex:1 1 auto;overflow-y:auto;-webkit-overflow-scrolling:touch;padding:12px 16px 120px}
.panel{max-width:760px;margin:0 auto}
.lead{background:#fff6e6;border-left:4px solid var(--gold);border-radius:0 12px 12px 0;padding:10px 12px;margin:4px 0 12px;font-size:.95rem}
.card{background:#fff;border:2px solid var(--line);border-radius:18px;padding:12px 14px 10px;margin:0 0 12px}
.card h2{display:flex;align-items:center;gap:10px;font-size:1.08rem;font-weight:600;line-height:1.2;margin:0 0 6px;color:var(--deep)}
.ic{flex:0 0 auto;width:36px;height:36px;border-radius:10px;background:#fbe3dc;padding:5px;display:inline-flex}
.ic svg{width:100%;height:100%}
.card ul,.card ol{margin:4px 0 6px;padding-left:20px}.card li{margin:4px 0}
.steps li::marker{font-family:"Fredoka",sans-serif;font-weight:700;color:var(--red)}
.card p{margin:4px 0 6px}
.src{font-size:.76rem!important;color:#8a6d6f;margin-top:6px!important}
.alt{font-size:.9rem;color:#5b4446;margin-top:10px!important}
.pl{display:grid;grid-template-columns:1fr auto;gap:0 8px;text-decoration:none;color:#fff;background:var(--teal);border-radius:14px;padding:10px 14px;margin:6px 0 4px}
.pl b{font-family:"Fredoka",sans-serif;font-weight:600}.pl span{grid-column:1;font-size:.84rem;opacity:.92}
.pl em{grid-column:2;grid-row:1 / span 2;align-self:center;font-style:normal;font-size:.72rem;opacity:.85}
.tels{display:grid;gap:8px;grid-template-columns:1fr 1fr}
.tel{display:flex;flex-direction:column;text-decoration:none;color:var(--ink);background:#fff6e6;border:2px solid #f0d9a8;border-radius:14px;padding:8px 10px;min-width:0}
.tel b{font-family:"Fredoka",sans-serif;font-size:1.35rem;color:var(--red);line-height:1.1}
.tel span{font-size:.78rem;line-height:1.3}
.words{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.word{position:relative;text-align:left;font:inherit;background:#fff;border:2px solid var(--line);border-radius:16px;padding:10px 12px 10px;cursor:pointer;display:flex;flex-direction:column;gap:2px;min-width:0;color:var(--ink)}
.word .th{font-size:1.15rem;font-weight:700;color:var(--red)}.word b{font-size:.98rem;font-weight:600}.word span:last-of-type{font-size:.82rem;color:#5b4446}
.word i{position:absolute;right:8px;top:8px;font-style:normal;font-size:.9rem;opacity:.6}
.word.say{border-color:var(--gold);background:#fff6e6}
.xg{display:inline-block;margin:4px 0 2px;font-weight:800;color:var(--deep);text-decoration:underline;text-underline-offset:3px}
.next .nx{display:block;text-decoration:none;color:var(--ink);border:2px solid var(--line);border-radius:14px;padding:9px 12px;margin:6px 0}
.next .nx b{display:block;font-family:"Fredoka",sans-serif;color:var(--deep)}.next .nx span{font-size:.85rem}
.foot{font-size:.78rem;color:#8a6d6f;text-align:center;margin:18px 0 0}
.foot a{color:var(--deep)}
.tabs{flex:0 0 auto;display:flex;background:#fff;border-top:2px solid var(--line);padding:4px 4px calc(4px + env(safe-area-inset-bottom,0px));overflow-x:auto;scrollbar-width:none}
.tabs::-webkit-scrollbar{display:none}
.tab{flex:1 0 64px;display:flex;flex-direction:column;align-items:center;gap:1px;border:0;background:none;font:600 .72rem "Nunito",sans-serif;color:#7b6264;padding:5px 2px;border-radius:12px;cursor:pointer}
.tab .ic{width:30px;height:30px;padding:4px;background:transparent}
.tab.on{color:var(--deep);background:#fbe3dc}.tab.on .ic{background:#fff}
.tab span{font-family:"Nunito",sans-serif;font-weight:800;white-space:nowrap}
.wa{position:fixed;right:14px;bottom:calc(78px + env(safe-area-inset-bottom,0px));z-index:5;display:flex;align-items:center;gap:6px;text-decoration:none;background:#25D366;color:#fff;font:800 .85rem "Nunito",sans-serif;border-radius:999px;padding:9px 14px;box-shadow:0 6px 16px rgba(0,0,0,.2)}
@media (min-width:700px){.top h1{font-size:1.5rem}.tels{grid-template-columns:repeat(4,1fr)}.words{grid-template-columns:repeat(3,1fr)}}
@media print{.tabs,.wa,.inst{display:none}.panels{overflow:visible}.panel[hidden]{display:block!important}}
"""

JS = r"""<script>(function(){
var src=(new URLSearchParams(location.search).get('src')||'').toLowerCase().replace(/[^a-z0-9_-]/g,'').slice(0,40);
try{pgTrack('pg_open',{src:src||'direct'})}catch(e){}
var tabs=document.querySelectorAll('.tab'),panels=document.getElementById('panels');
function show(k,push){for(var i=0;i<tabs.length;i++){var t=tabs[i],on=t.getAttribute('data-t')==k;t.classList.toggle('on',on);t.setAttribute('aria-selected',on?'true':'false');
 document.getElementById('p-'+t.getAttribute('data-t')).hidden=!on}
 panels.scrollTop=0;if(push){try{history.replaceState(null,'','#'+k)}catch(e){}try{pgTrack('pg_tab',{tab:k})}catch(e){}}}
for(var i=0;i<tabs.length;i++)tabs[i].addEventListener('click',function(){show(this.getAttribute('data-t'),true)});
var h=(location.hash||'').slice(1);if(h&&document.getElementById('p-'+h))show(h,false);
/* tap to hear */
var voice=null;function pick(){try{var v=speechSynthesis.getVoices();for(var i=0;i<v.length;i++)if(/^th/i.test(v[i].lang)){voice=v[i];break}}catch(e){}}
if('speechSynthesis' in window){pick();speechSynthesis.onvoiceschanged=pick}
document.addEventListener('click',function(e){var w=e.target.closest('.word');if(!w)return;
 var all=document.querySelectorAll('.word.say');for(var i=0;i<all.length;i++)all[i].classList.remove('say');w.classList.add('say');
 try{speechSynthesis.cancel();var u=new SpeechSynthesisUtterance(w.getAttribute('data-say'));u.lang='th-TH';if(voice)u.voice=voice;u.rate=.85;speechSynthesis.speak(u)}catch(err){}
 try{pgTrack('pg_word',{word:w.querySelector('b').textContent})}catch(err){}});
/* partner taps */
document.addEventListener('click',function(e){var a=e.target.closest('a.pl');if(a)try{pgTrack('pg_partner',{partner:a.getAttribute('data-ps-placement'),host:a.hostname})}catch(err){}
 var n=e.target.closest('a.nx');if(n)try{pgTrack('pg_planner',{to:n.getAttribute('href').split('?')[0]})}catch(err){}
 var x=e.target.closest('a.xg');if(x)try{pgTrack('pg_xguide_tap',{to:x.getAttribute('href').split('?')[0]})}catch(err){}});
/* share */
var wa=document.getElementById('waShare');if(wa)wa.addEventListener('click',function(){try{pgTrack('pg_share',{via:'wa'})}catch(e){}});
/* saved on this phone, ready offline */
function ls(k,v){try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch(e){}return null}
var sv=document.getElementById('savedOn'),rd=document.getElementById('ready');
function paint(ok){if(ok){if(!ls('pgSavedOn'))ls('pgSavedOn',new Date().toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'}));
 sv.textContent='Saved on this phone: '+ls('pgSavedOn');sv.hidden=false;rd.hidden=false}}
paint(!!ls('pgSavedOn'));
if('serviceWorker' in navigator){navigator.serviceWorker.register('/@K@-sw.js',{scope:'@PAGE@',updateViaCache:'none'}).then(function(){return navigator.serviceWorker.ready})
 .then(function(){return caches.has('%%V%%')}).then(function(ok){if(ok)paint(true);else setTimeout(function(){caches.has('%%V%%').then(paint)},2500)}).catch(function(){})}
/* Add to Home Screen */
var app=(navigator.standalone||(window.matchMedia&&matchMedia('(display-mode: standalone)').matches)),inst=document.getElementById('inst'),bip=null;
if(app||ls('@K@InstHide')==='1')inst.hidden=true;else try{pgTrack('pg_install_view',{})}catch(e){}
addEventListener('beforeinstallprompt',function(e){e.preventDefault();bip=e});
document.getElementById('instGo').onclick=function(){if(bip){bip.prompt();bip=null;return}document.getElementById('instHow').classList.toggle('on')};
document.getElementById('instX').onclick=function(){inst.hidden=true;ls('@K@InstHide','1')};
})();</script>"""

PAGE_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta property="og:type" content="website">
<meta property="og:site_name" content="PackSmart">
<meta property="og:title" content="%(og)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="https://www.packsmartapp.com@PAGE@">
<meta property="og:image" content="https://www.packsmartapp.com/images/@K@-icon-512.png">
<meta property="og:image:width" content="512">
<meta property="og:image:height" content="512">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="%(og)s">
<meta name="twitter:description" content="%(desc)s">
<meta name="twitter:image" content="https://www.packsmartapp.com/images/@K@-icon-512.png">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="https://www.packsmartapp.com/thailand">
<meta name="theme-color" content="#6e1820">
<link rel="manifest" href="@PAGE@.webmanifest">
<link rel="apple-touch-icon" href="/images/@K@-apple-touch-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="@SHORT@">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<link rel="preload" href="/fonts/fredoka-latin.woff2" as="font" type="font/woff2" crossorigin>
%(track)s
<style>%(css)s</style>
</head>
<body>
<header class="top"><div class="top-in"><div class="chang" aria-hidden="true">%(chang)s</div><div class="tt">
<h1><small>@KICKER@</small>@H1@ <span lang="th">@THAI@</span></h1>
<div class="meta"><span>Checked %(checked)s</span><span id="savedOn" hidden></span><span class="ok" id="ready" hidden>Ready offline &check;</span></div>
</div></div></header>
<div class="inst" id="inst"><div class="inst-b"><p><b>Keep it for the airport.</b> Add it to your Home Screen, open it once online, and it works with no signal.</p>
<button type="button" id="instGo">Add to Home Screen</button><button type="button" class="x" id="instX" aria-label="Hide">&times;</button></div>
<div class="how" id="instHow"><b>iPhone and iPad (Safari):</b> tap Share, then <b>Add to Home Screen</b>. <b>Android (Chrome):</b> tap the &#8942; menu, then <b>Add to Home screen</b>.
<ol><li>Open it once from the new icon while you are online.</li><li>Wait for <b>Ready offline &check;</b> at the top.</li></ol></div></div>
<main class="panels" id="panels">%(panels)s
<p class="foot">Facts from @FOOTSRC@, read %(checked)s. Rules, fares and hours change: check on the spot. <a href="/how-we-check?src=pk_@K@">How we check facts</a> &middot; <a href="/privacy-policy">Privacy</a><br>No app, no sign-up. By <a href="/?src=pk_@K@">PackSmart</a>.</p>
</main>
<nav class="tabs" role="tablist" aria-label="Sections">%(tabs)s</nav>
<a class="wa" id="waShare" href="https://wa.me/?text=%(wa)s" target="_blank" rel="noopener">Send to a buddy</a>
%(js)s
</body>
</html>
"""

SW = """/* @NAME@ service worker (@W@). Bump V when the page changes shape. */
var V='%s';
var PAGE='%s';
var SHELL=[PAGE,'@PAGE@.webmanifest','/favicon-32.png','/images/@K@-icon-192.png','/images/@K@-icon-512.png','/images/@K@-icon-maskable-512.png','/images/@K@-apple-touch-180.png','/fonts/fredoka-latin.woff2','/fonts/nunito-latin.woff2'];
self.addEventListener('install',function(e){
  e.waitUntil(caches.open(V).then(function(c){return c.addAll(SHELL);}).then(function(){return self.skipWaiting();}));
});
self.addEventListener('activate',function(e){
  e.waitUntil(caches.keys().then(function(ks){
    return Promise.all(ks.filter(function(k){return k.indexOf('@K@-pocket-')===0&&k!==V;}).map(function(k){return caches.delete(k);}));
  }).then(function(){return self.clients.claim();}));
});
function pageFirst(req){
  return new Promise(function(resolve){
    var done=false;
    function fromCache(){ return caches.match(PAGE).then(function(m){ if(m&&!done){done=true;resolve(m);} return m; }); }
    var t=setTimeout(fromCache,3000);
    fetch(req).then(function(res){
      clearTimeout(t);
      var cp=(res&&res.ok)?res.clone():null;
      if(!done){done=true;resolve(res);}
      if(cp){ caches.open(V).then(function(c){c.put(PAGE,cp);}); }
    }).catch(function(){
      clearTimeout(t);
      fromCache().then(function(m){ if(!m&&!done){done=true;resolve(Response.error());} });
    });
  });
}
self.addEventListener('fetch',function(e){
  var r=e.request;
  if(r.method!=='GET') return;
  var u=new URL(r.url);
  if(u.origin!==location.origin) return;
  if(r.mode==='navigate'){
    if(u.pathname!==PAGE) return;
    e.respondWith(pageFirst(r));
    return;
  }
  e.respondWith(caches.match(r).then(function(m){return m||fetch(r);}));
});
"""


def build(c):
    w, k = c["W"], c["KEY"]
    for ic_ in ("icon-192", "icon-512", "icon-maskable-512", "apple-touch-180"):
        if not os.path.exists(os.path.join(PUB, "images", "%s-%s.png" % (k, ic_))):
            die(w, "icon missing: public/images/%s-%s.png (run node tools/bkk_icons.mjs)" % (k, ic_))
    tabs_ = c["TABS"]
    panels = "".join('<div class="panel" id="p-%s" role="tabpanel" aria-labelledby="t-%s"%s>%s</div>'
                     % (t, t, "" if i == 0 else " hidden", body) for i, (t, _, _, body) in enumerate(tabs_))
    tabs = "".join('<button type="button" class="tab%s" id="t-%s" role="tab" aria-controls="p-%s" aria-selected="%s" data-t="%s">%s<span>%s</span></button>'
                   % (" on" if i == 0 else "", t, t, "true" if i == 0 else "false", t, ic(icon), label)
                   for i, (t, label, icon, _) in enumerate(tabs_))
    if re.search(r"https?://(?!(?:airalo|radicalstorage)\.tpx\.li|(?:airalo\.)?tpo\.lu)", panels):
        die(w, "an outbound link other than a partner link in the panels (D59)")

    def sub(s):
        for a, b in (("@K@", k), ("@AP@", c["AP"]), ("@PAGE@", c["PAGE"]), ("@NAME@", c["NAME"]), ("@W@", w),
                     ("@SHORT@", c["SHORT"]), ("@KICKER@", c["KICKER"]), ("@H1@", c["H1"]), ("@THAI@", c["THAI"]),
                     ("@FOOTSRC@", c["FOOTSRC"])):
            s = s.replace(a, b)
        return s
    page = sub(PAGE_HTML) % {
        "title": html.escape(c["NAME"] + " | PackSmart"), "desc": html.escape(c["DESC"]), "og": html.escape(c["OG"]),
        "track": sub(TRACK), "css": CSS, "chang": CHANG, "checked": c["CHECKED"], "panels": panels, "tabs": tabs,
        "js": sub(JS).replace("%%V%%", c["V"]), "wa": urllib.parse.quote(c["WA_TEXT"])}
    sw = sub(SW) % (c["V"], c["PAGE"])
    man = json.dumps({
    "name": c["NAME"], "short_name": c["SHORT"],
    "description": c["MAN_DESC"],
    "start_url": c["PAGE"], "scope": c["PAGE"], "display": "standalone", "background_color": "#6e1820", "theme_color": "#6e1820",
    "lang": "en", "icons": [
        {"src": "/images/%s-icon-192.png" % k, "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "/images/%s-icon-512.png" % k, "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "/images/%s-icon-maskable-512.png" % k, "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]},
    indent=2, ensure_ascii=False) + "\n"
    # never sell the guide as "free" (owner, 26 Nov 2026); facts about free Wi-Fi, a free shuttle and free wheelchairs are fine
    for bad in ("free pocket guide", "free app", "install the app", ">install<"):
        if bad in page.lower():
            die(w, "wording rule: " + bad)
    changed = []
    base = c["PAGE"].lstrip("/")
    for name, content in ((base + ".html", page), (k + "-sw.js", sw), (base + ".webmanifest", man)):
        p = os.path.join(PUB, name)
        old = open(p, encoding="utf-8").read() if os.path.exists(p) else None
        # post-processors (w200, w137) add to the html head; compare without their blocks
        if old is not None and name.endswith(".html"):
            strip = r"<!-- ps-ga-live:start -->.*?<!-- ps-ga-live:end -->|<link rel=\"icon\"[^>]*>"
            if re.sub(strip, "", old, flags=re.S) == re.sub(strip, "", content, flags=re.S):
                continue
        elif old == content:
            continue
        open(p, "w", encoding="utf-8").write(content)
        changed.append(name)
    print("%s done: %s (%s)" % (w, c["PAGE"], ", ".join(changed) or "unchanged"))
    return page, sw, man
