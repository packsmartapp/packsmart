"""The Thailand visa check block for /thailand (16 Dec 2026, B304), used by w205. Data from api/_visa_th.js (rules from
docs/research/thailand/entry-sources.md; node tools/visa_th_eval.mjs checks them): every passport's verdict is worked
out here at build time and embedded, so the page needs no server call. Japan's check (w162) was the model: passport and
country of residence in, a verdict with its source out, a separate "Next for your trip" step with partner links (never
inside the verdict), "PackSmart is not a visa agent". Since 16 Dec 2026 (B314, D58) "Email me my visa check" under the
answer (api/email-chat.js kind 'visa', country 'thailand', the verdict worked out again from api/_visa_th.js) and, after
it, a separate "Yes please" to Thailand trip tips (door visa, tag tdac). w205 also adds the privacy line (marker
th-visa-email-privacy)."""
import json
import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SW = ("https://safetywing.com/nomad-insurance?referenceID=26492686&amp;campaign=ari---blog---destinations---dec-2026"
      "&amp;utm_campaign=ari---blog---destinations---dec-2026&amp;utm_source=26492686&amp;utm_medium=Ambassador")
NEXT = [  # key, icon name (tile_icons.DRAW), what, why, button, link, partner
    ("esim", "phone", "Mobile data from the moment you land", "A 7-day Thailand eSIM is set up on your phone before you fly.",
     "See the Thailand eSIM", "https://airalo.tpo.lu/prwfnFBe", True),
    ("transfer", "car", "A driver waiting when you land",
     "A private airport transfer, booked before you fly: met in arrivals, at a fixed price paid in advance.",
     "Book an airport transfer", "https://tpo.lu/qC7T0DP8", True),
    ("insurance", "shield", "Travel medical insurance",
     "Not a visa requirement. The Tourism Authority of Thailand: travel insurance is essential for covering medical emergencies.",
     "Get a travel medical insurance quote", SW, True),
    ("guide", "suitcase", "Pack for the heat and the temples", "Our Thailand guide: what to wear, money and the seasons.",
     "Read the Thailand guide", "/blog/thailand-travel-packing-guide?src=visa_check_th", False),
]


def data():
    js = ("import('" + ROOT + "/api/_visa_th.js').then(V => console.log(JSON.stringify({pass: V.PASSPORTS,"
          "v: Object.fromEntries(V.PASSPORTS.map(p => [p[0], V.verdictTh(p[0])])), common: V.COMMON, ev: V.evisaLine('__R__'),"
          "src: V.SRC, checked: V.CHECKED})))")
    return json.loads(subprocess.check_output(["node", "-e", js], text=True))


CSS = """<style id="tvz-css">
.tvz{margin:8px 0 26px}
.tvz-card{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);border-radius:20px;overflow:hidden;border:1px solid #eadfcb;box-shadow:0 6px 24px rgba(110,24,32,.08);background:#fff}
.tvz-top{background:linear-gradient(160deg,#6e1820,#a3242c 70%,#b8452c);color:#fff;padding:26px 24px}
.tvz-kick{display:block;font-size:.74rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#f6d77a;margin-bottom:6px}
.tvz-h{font-size:1.55rem;line-height:1.15;margin:0 0 8px;color:#fff}
.tvz-lead{font-size:.95rem;line-height:1.5;margin:0 0 16px;color:#fbe9e4}
.tvz-row{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:12px}
.tvz label{display:block;font-size:.82rem;font-weight:700;color:#fbe9e4}
.tvz select{display:block;width:100%;margin-top:5px;font:inherit;font-size:1rem;font-weight:700;padding:11px 12px;border-radius:12px;border:2px solid #f6d77a;background:#fff;color:#0f0f23}
.tvz-go{width:100%;font:inherit;font-weight:700;font-size:1.02rem;background:#d4a017;color:#2a1a05;border:0;border-radius:999px;padding:13px;cursor:pointer}
.tvz-go:hover{background:#e0b02a}
.tvz-right{padding:24px;min-width:0}
.tvz-wait b{display:block;font-size:1.15rem;color:#0f0f23;margin:8px 0 8px}
.tvz-wait ul{margin:0;padding-left:18px;color:#555;font-size:.94rem;line-height:1.6}
.tvz-verdict{font-size:1.15rem;font-weight:700;line-height:1.3;margin:0 0 10px;padding:10px 12px;border-radius:12px}
.tvz-verdict.ok{background:#e6f4ef;color:#145c4f}.tvz-verdict.voa{background:#fff3d6;color:#6b4d00}.tvz-verdict.no{background:#fbe9e4;color:#6e1820}
.tvz-out p,.tvz-out li{font-size:.94rem;line-height:1.55;margin:0 0 8px}
.tvz-out ul{padding-left:18px;margin:0 0 8px}
.tvz-care{background:#fbf6ec;border-radius:10px;padding:10px 12px;font-size:.86rem!important;color:#555}
.tvz-src{font-size:.8rem!important;color:#777}
.tvz-nx{grid-column:1/-1;border-top:1px dashed #e6dcc8;padding:18px 24px 20px;background:#fffaf2}
.tvz-nx h4{margin:0 0 2px;font-size:1.05rem;color:#0f0f23}
.tvz-sep{margin:0 0 12px;font-size:.84rem;color:#666}
.tvz-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px}
.tvz-tile{background:#fff;border:1px solid #eadfcb;border-radius:14px;padding:12px 14px;display:flex;flex-direction:column;gap:4px;min-width:0}
.tvz-tile i{display:block;width:36px;height:36px}
.tvz-tile b{font-size:.95rem;line-height:1.3;color:#0f0f23}.tvz-tile span{font-size:.86rem;color:#555;line-height:1.45}
.tvz-tile a{margin-top:auto;font-weight:700;font-size:.88rem;color:#a3242c}
.tvz-tile em{font-style:normal;font-size:.75rem;color:#888}
.tvz-foot{margin:12px 0 0;font-size:.82rem;color:#666}
@media (max-width:760px){.tvz-card{grid-template-columns:1fr}.tvz-row{grid-template-columns:1fr}.tvz-top,.tvz-right{padding:20px 18px}.tvz-nx{padding:16px 18px}}
/* once there is an answer the card stacks: the form becomes one slim row on top, the answer runs full width in two
   columns (verdict and details | everyone's rules and how to apply), so no tall empty red panel (owner, 16 Dec 2026) */
.tvz-again{display:block;margin:10px auto 0;font:inherit;font-size:.88rem;font-weight:700;background:none;border:0;color:#f6d77a;text-decoration:underline;cursor:pointer}
.tvz-done{grid-template-columns:1fr}
.tvz-done .tvz-lead{display:none}.tvz-done .tvz-h{font-size:1.25rem;margin-bottom:12px}
.tvz-done .tvz-top{padding:18px 24px}
.tvz-done .tvz-form{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:10px;align-items:end}
.tvz-done .tvz-row{margin:0}.tvz-done .tvz-go{padding:12px}.tvz-done .tvz-again{display:none}
.tvz-ans{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:20px;align-items:start}
.tvz-done .tvz-right{padding:22px 24px}
.tvz-days{display:flex;align-items:center;gap:12px;margin:0 0 12px!important}
.tvz-days b{font-size:3rem;line-height:1;letter-spacing:-.03em;color:#a3242c}
.tvz-days span{font-size:.9rem!important;line-height:1.3;color:#555;font-weight:600}
.tvz-lines{list-style:none;padding:0!important;margin:0!important}
.tvz-lines li{position:relative;padding-left:22px;margin:0 0 9px!important}
.tvz-lines li::before{content:"";position:absolute;left:3px;top:.55em;width:8px;height:8px;border-radius:50%;background:#d4a017}
.tvz-box{background:#fffaf2;border:1px solid #eadfcb;border-radius:14px;padding:14px 16px;margin:0 0 12px}
.tvz-box b{display:block;font-size:.95rem;color:#6e1820;margin-bottom:6px}
.tvz-box p,.tvz-box li{font-size:.9rem!important;margin:0 0 6px!important}
.tvz-all{background:#e9f5f1;border-color:#bfe0d6}.tvz-all b{color:#145c4f}
.tvz-em{margin:4px 0 12px;padding:14px 16px;border:1.5px solid #eadfcb;border-radius:14px;background:#fff}
.tvz-em-t{display:flex;align-items:center;gap:10px;flex-wrap:wrap;justify-content:space-between}
.tvz-em-t p{margin:0!important;font-size:.92rem!important;color:#333;min-width:0;flex:1 1 220px}
.tvz-mail{font:inherit;font-weight:700;font-size:.92rem;border-radius:999px;padding:10px 16px;cursor:pointer;border:0;background:#a3242c;color:#fff}
.tvz-em form{margin-top:12px}.tvz-em label{display:block;font-weight:700;font-size:.86rem;color:#0f0f23;margin:0 0 6px}
.tvz-em-r{display:flex;gap:8px}.tvz-em-r input{flex:1 1 auto;min-width:0;font:inherit;font-size:16px;padding:10px 12px;border:1.5px solid #d9c9ad;border-radius:12px}
.tvz-em-r button{flex:none;font:inherit;font-weight:700;font-size:.9rem;border-radius:12px;padding:10px 16px;cursor:pointer;border:1.5px solid #a3242c;background:#a3242c;color:#fff}
.tvz-em-r button[disabled]{opacity:.6;cursor:wait}
.tvz-em-s{margin:8px 0 0!important;font-size:.78rem!important;color:#666;line-height:1.45}.tvz-em-s a{color:#1f7a6a}
.tvz-em-e{margin:8px 0 0!important;font-size:.85rem!important;color:#a3242c;font-weight:700}
.tvz-em-ok{margin:0!important;font-size:.9rem!important;color:#1f5f52;line-height:1.5}.tvz-em-ok b{word-break:break-all}
.tvz-tips{margin-top:12px;padding:12px;border:1.5px dashed #d9c9ad;border-radius:12px;background:#fffaf0}
.tvz-tips p{margin:0 0 8px!important;font-size:.88rem!important;line-height:1.45;color:#333}.tvz-tips label{font-size:.82rem}
.tvz-tips select{width:100%;margin:0 0 10px;font-size:16px;font-weight:400;padding:8px 10px;border:1.5px solid #d9c9ad}
.tvz-tips-b{display:flex;gap:8px;flex-wrap:wrap}.tvz-tips-b button{flex:1 1 auto;font:inherit;font-weight:700;font-size:.9rem;border-radius:12px;padding:10px 12px;cursor:pointer;border:1.5px solid #6e1820;background:#fff;color:#6e1820}
.tvz-tips-b button.tvz-pri{background:#a3242c;color:#fff;border-color:#a3242c}
@media (max-width:760px){.tvz-ans,.tvz-done .tvz-form{grid-template-columns:1fr}.tvz-done .tvz-top{padding:16px 18px}}
</style>"""


def block(draw, ask='<a href="#ask" style="color:#a3242c;">Ask Packy</a>'):
    """The check. ask: the Ask Packy link in its last line (the hub's own box by default; w211's visa page points
    to the hub's)."""
    D = data()
    opts = "".join('<option value="%s">%s</option>' % (k, n) for k, n in D["pass"])
    tiles = "".join(
        '<div class="tvz-tile"%s><i aria-hidden="true">%s</i><b>%s</b><span>%s</span><a href="%s"%s>%s&nbsp;&rarr;</a>%s</div>' % (
            ' data-ps-placement="visa-th-next-%s"' % k if p else "", draw[ic], what, why, link,
            ' target="_blank" rel="nofollow noopener sponsored"' if p else "", btn, "<em>(partner link)</em>" if p else "")
        for k, ic, what, why, btn, link, p in NEXT)
    js_data = json.dumps({"v": D["v"], "names": dict(D["pass"]), "common": D["common"], "ev": D["ev"], "src": D["src"]},
                         ensure_ascii=False).replace("</", "<\\/")
    return CSS + """
<div class="tvz" id="visa-check">
 <div class="tvz-card" id="tvzCard">
  <div class="tvz-top">
   <span class="tvz-kick">Visa check &middot; official lists</span>
   <h3 class="tvz-h">Do you need a visa for Thailand?</h3>
   <p class="tvz-lead">Pick your passport and where you live. We check them against the Ministry of Foreign Affairs of Thailand&rsquo;s lists from 15 September 2026: the 30-day visa exemption, visa on arrival and bilateral agreements.</p>
   <form class="tvz-form" onsubmit="return false">
    <div class="tvz-row">
     <label for="tvzNat">Your passport<select id="tvzNat"><option value="">Choose&hellip;</option>""" + opts + """</select></label>
     <label for="tvzRes">You live in<select id="tvzRes"><option value="">Choose&hellip;</option>""" + opts + """<option value="other">Somewhere else</option></select></label>
    </div>
    <button type="button" class="tvz-go" id="tvzGo">Check my visa</button>
    <button type="button" class="tvz-again" id="tvzAgain" hidden>Check another passport</button>
   </form>
  </div>
  <div class="tvz-right">
   <div class="tvz-wait" id="tvzWait"><b>Your answer appears here</b><ul><li>Whether you need a visa for a tourist trip, and for how many days</li><li>If you do, how to apply from where you live</li><li>The arrival card and money rules everyone needs</li><li>The official source and the date we checked it</li></ul></div>
   <div class="tvz-out" id="tvzOut" hidden>
    <div class="tvz-ans"><div class="tvz-main">
    <p class="tvz-verdict" id="tvzVerdict"></p>
    <div id="tvzBody"></div>
    </div><aside class="tvz-side" id="tvzSide"></aside></div>
    <p class="tvz-care">Rules can change, so check the Ministry of Foreign Affairs of Thailand or the Royal Thai Embassy before you book. Immigration officers on arrival decide on entry. PackSmart is not a visa agent.</p>
    <p class="tvz-src" id="tvzSrc"></p>
    <div class="tvz-em" id="tvzEm"><div class="tvz-em-t"><p><b>Keep this for your trip.</b> One email with your answer and a link that opens it again.</p><button type="button" class="tvz-mail" id="tvzMail" aria-expanded="false" aria-controls="tvzEmF">&#128233; Email me my visa check</button></div>
     <form id="tvzEmF" novalidate hidden><label for="tvzEmA">Your email</label><div class="tvz-em-r"><input id="tvzEmA" type="email" autocomplete="email" inputmode="email" placeholder="you@example.com" required><button type="submit" id="tvzEmB">Send</button></div><p class="tvz-em-s">No sign-up. <a href="/privacy-policy#th-visa-email-privacy">Privacy</a></p><p class="tvz-em-e" id="tvzEmE" role="alert" hidden></p></form>
     <div id="tvzEmOk" hidden></div></div>
   </div>
  </div>
  <div class="tvz-nx" id="tvzNx" hidden>
   <h4>Next for your trip</h4>
   <p class="tvz-sep">Separate from your visa. Partner links are marked; we may earn a commission at no cost to you.</p>
   <div class="tvz-grid">""" + tiles + """</div>
   <p class="tvz-foot">Questions? """ + ask + """, who answers from the same official notes.</p>
  </div>
 </div>
</div>
<script id="tvz-js">
(function(){
var D=""" + js_data + """;
var $=function(i){return document.getElementById(i)},nat=$('tvzNat'),res=$('tvzRes');
function ga(step,x){try{if(window.gtag)gtag('event','visa_check',Object.assign({event_category:'engagement',step:step,country:'thailand',page_path:location.pathname},x||{}));}catch(e){}}
function esc(t){return String(t).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function the(n){return /^(United|Netherlands|Philippines|Maldives|Republic)/.test(n)?'the '+n:n;}
function show(fromUser){
  var n=nat.value,r=res.value;if(!n){nat.focus();return;}if(!r){res.focus();return;}
  var v=D.v[n],el=$('tvzVerdict'),b='';
  el.className='tvz-verdict '+(v.kind==='exempt'?'ok':v.kind==='voa'?'voa':'no');
  el.textContent=(v.kind==='exempt'?'\\u2705 ':v.kind==='voa'?'\\u2139\\uFE0F ':'\\u26A0\\uFE0F ')+v.title;
  if(v.days){b+='<p class="tvz-days"><b>'+v.days+'</b><span>days for tourism<br>without a visa</span></p>';}
  b+='<ul class="tvz-lines">'+v.lines.map(function(l){return '<li>'+esc(l)+'</li>';}).join('')+'</ul>';
  var sd='<div class="tvz-box tvz-all"><b>Everyone, visa or not</b><ul>'+D.common.map(function(c){return '<li>'+esc(c)+'</li>';}).join('')+'</ul></div>';
  sd+='<div class="tvz-box"><b>'+(v.kind==='exempt'?'To stay longer, work or study':'How to apply')+'</b><p>'+esc(D.ev.replace('__R__',r==='other'?'':the(D.names[r])).replace(' (for you, )',''))+'</p></div>';
  $('tvzSide').innerHTML=sd;
$('tvzBody').innerHTML=b;$('tvzSrc').textContent='Source: '+D.src+'. Checked 16 December 2026.';
  if(window.__tvzEm)window.__tvzEm();
  $('tvzOut').hidden=false;$('tvzNx').hidden=false;$('tvzWait').hidden=true;$('tvzCard').classList.add('tvz-done');$('tvzAgain').hidden=false;
  if(fromUser){ga('check',{nat:n,res:r,verdict:v.kind});try{$('tvzOut').scrollIntoView({behavior:'smooth',block:'nearest'});}catch(x){}}
}
$('tvzGo').addEventListener('click',function(){show(true);});
// (B314) "Email me my visa check", then a separate "Yes please" to Thailand trip tips (D58)
var emf=$('tvzEmF'),emerr=$('tvzEmE'),SENT='';window.__tvzEm=function(){emReset();};
function post(b){return fetch('/api/email-chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)}).then(function(r){return r.json();});}
function months(){var o='<option value="">Not sure yet</option>',d=new Date(),M=['January','February','March','April','May','June','July','August','September','October','November','December'];
  for(var i=0;i<12;i++){var y=d.getFullYear(),m=d.getMonth();o+='<option value="'+y+'-'+('0'+(m+1)).slice(-2)+'">'+M[m]+' '+y+'</option>';d.setMonth(m+1,1);}return o;}
function emReset(){emf.hidden=true;$('tvzEmOk').hidden=true;$('tvzEmOk').innerHTML='';$('tvzMail').hidden=false;$('tvzMail').setAttribute('aria-expanded','false');emerr.hidden=true;}
$('tvzMail').addEventListener('click',function(){emf.hidden=!emf.hidden;this.setAttribute('aria-expanded',String(!emf.hidden));if(!emf.hidden){ga('email');var a=$('tvzEmA');try{var m=localStorage.getItem('packy_email')||localStorage.getItem('packyEmail');if(m&&!a.value)a.value=m;}catch(x){}a.focus();}});
emf.addEventListener('submit',function(e){e.preventDefault();var addr=$('tvzEmA').value.trim(),b=$('tvzEmB');emerr.hidden=true;
  if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(addr)){emerr.textContent='Please check your email address.';emerr.hidden=false;return;}
  b.disabled=true;b.textContent='Sending\\u2026';
  post({kind:'visa',country:'thailand',email:addr,nat:nat.value,res:res.value}).then(function(j){b.disabled=false;b.textContent='Send';
    if(!j||!j.ok){emerr.textContent=(j&&j.error)||'Sorry, that did not work. Please try again.';emerr.hidden=false;return;}
    try{localStorage.setItem('packy_email',addr);}catch(x){}SENT=addr;ga('sent',{nat:nat.value,res:res.value});
    var TY=[];try{TY=JSON.parse(localStorage.getItem('pkTipsYes')||'[]');}catch(x){}var said=TY.indexOf('th:'+addr.toLowerCase())>=0,ok=$('tvzEmOk');
    emf.hidden=true;$('tvzMail').hidden=true;ok.hidden=false;
    ok.innerHTML='<p class="tvz-em-ok">&#9989; Sent to <b>'+esc(addr)+'</b>. Check your inbox (and the spam folder, just in case).</p>'+(said?'':
      '<div class="tvz-tips" id="tvzTips"><p><b>Want a few Thailand tips before you go?</b> Three short emails from Packy: the arrival card and your visa check, what to wear at temples, and the number to save. Stop any time.</p>'+
      '<label for="tvzMo">When do you fly?</label><select id="tvzMo">'+months()+'</select>'+
      '<div class="tvz-tips-b"><button type="button" class="tvz-pri" id="tvzYes">Yes please</button><button type="button" id="tvzNo">No thanks</button></div></div>');
    if(said)return;
    $('tvzNo').addEventListener('click',function(){ga('tips_no');$('tvzTips').outerHTML='<p class="tvz-em-ok" style="margin-top:10px!important">No problem. Have a great trip &#127481;&#127469;</p>';});
    $('tvzYes').addEventListener('click',function(){var t=this;t.disabled=true;
      post({update:true,tips:true,from:'visa',country:'thailand',email:SENT,trip:$('tvzMo').value}).then(function(r){
        var box=$('tvzTips');if(r&&r.ok){ga('tips_yes');try{TY.push('th:'+SENT.toLowerCase());localStorage.setItem('pkTipsYes',JSON.stringify(TY.slice(-5)));}catch(x){}
          box.outerHTML='<p class="tvz-em-ok" style="margin-top:10px!important">Done. Your first Thailand tip arrives soon &#10003;</p>';}
        else{t.disabled=false;var p=document.createElement('p');p.className='tvz-em-e';p.textContent=(r&&r.error)||'Sorry, that did not work. Please try again later.';box.appendChild(p);}},function(){t.disabled=false;});});
  },function(){b.disabled=false;b.textContent='Send';emerr.textContent='Sorry, that did not work. Please try again.';emerr.hidden=false;});});
$('tvzAgain').addEventListener('click',function(){$('tvzCard').classList.remove('tvz-done');$('tvzOut').hidden=true;$('tvzNx').hidden=true;$('tvzWait').hidden=false;this.hidden=true;nat.value='';nat.focus();ga('again');});
[nat,res].forEach(function(el){el.addEventListener('change',function(){if($('tvzCard').classList.contains('tvz-done')&&nat.value&&res.value)show(true);});});
document.querySelectorAll('#visa-check [data-ps-placement] a').forEach(function(a){a.addEventListener('click',function(){ga('next',{placement:a.closest('[data-ps-placement]').getAttribute('data-ps-placement')});});});
try{var q=new URLSearchParams(location.search),qn=q.get('nat'),qr=q.get('res');
  if(qn&&D.v[qn]){nat.value=qn;if(qr&&(D.names[qr]||qr==='other'))res.value=qr;if(res.value)show(false);}}catch(e){}
})();
</script>
"""
