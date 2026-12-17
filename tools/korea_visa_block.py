"""The South Korea visa check block for /south-korea (17 Dec 2026, B344), used by w218. Data from api/_visa_kr.js (rules
from docs/research/korea/entry-sources.md; node tools/visa_kr_eval.mjs checks them): every passport's verdict is worked
out here at build time and embedded, so the page needs no server call. Thailand's check (tools/thailand_visa_block.py)
was the model, in the hub's blue, red and green: passport and country of residence in, a verdict with its source out
(visa-free and K-ETA exempt to 31 Dec 2027, visa-free with a K-ETA, or a visa), a separate "Next for your trip" step
with partner links (never inside the verdict), "PackSmart is not a visa agent". Since 17 Dec 2026 (B345, D58) "Email me my
visa check" (api/email-chat.js kind 'visa', country 'korea'), then (B346) a separate "Yes please" to South Korea trip
tips (MailerLite group "South Korea · trip tips", door visa, tag keta) with a travel month; w218
adds the privacy line (marker kr-visa-email-privacy)."""
import json
import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SW = ("https://safetywing.com/nomad-insurance?referenceID=26492686&amp;campaign=ari---website---korea-hub---dec-2026"
      "&amp;utm_campaign=ari---website---korea-hub---dec-2026&amp;utm_source=26492686&amp;utm_medium=Ambassador")
NEXT = [  # key, icon name (tile_icons.DRAW), what, why, button, link, partner
    ("esim", "phone", "Mobile data from the moment you land", "A South Korea eSIM is set up on your phone before you fly.",
     "See South Korea eSIMs", "https://airalo.tpx.li/UbtGelIo", True),
    ("hotels", "house", "A place to stay in Seoul", "Compare hotels for your dates before you fly.",
     "Compare Seoul hotels", "https://www.trip.com/t/bpTM4unn6U2", True),
    ("insurance", "shield", "Travel medical insurance",
     "Not a visa requirement. It covers medical care if you get sick or hurt while you travel.",
     "Get a travel medical insurance quote", SW, True),
    ("guide", "suitcase", "Pack for the season", "Our South Korea guide: what to wear, money and the seasons.",
     "Read the South Korea guide", "/blog/south-korea-travel-packing-guide?src=visa_check_kr", False),
]


def data():
    js = ("import('" + ROOT + "/api/_visa_kr.js').then(V => console.log(JSON.stringify({pass: V.PASSPORTS,"
          "v: Object.fromEntries(V.PASSPORTS.map(p => [p[0], V.verdictKr(p[0])]).concat([['other', V.verdictKr('other')]])), common: V.COMMON, ev: V.applyLine('__R__'),"
          "src: V.SRC, checked: V.CHECKED})))")
    return json.loads(subprocess.check_output(["node", "-e", js], text=True))


CSS = """<style id="kvz-css">
.kvz{margin:8px 0 26px}
.kvz-card{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);border-radius:20px;overflow:hidden;border:1px solid #dfe5ee;box-shadow:0 6px 24px rgba(23,58,106,.08);background:#fff}
.kvz-top{background:linear-gradient(160deg,#173a6a,#1f4e8c 70%,#2f6aa8);color:#fff;padding:26px 24px}
.kvz-kick{display:block;font-size:.74rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#ffd3cc;margin-bottom:6px}
.kvz-h{font-size:1.55rem;line-height:1.15;margin:0 0 8px;color:#fff}
.kvz-lead{font-size:.95rem;line-height:1.5;margin:0 0 16px;color:#e6edf7}
.kvz-row{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:12px}
.kvz label{display:block;font-size:.82rem;font-weight:700;color:#e6edf7}
.kvz select{display:block;width:100%;margin-top:5px;font:inherit;font-size:1rem;font-weight:700;padding:11px 12px;border-radius:12px;border:2px solid #ffd3cc;background:#fff;color:#0f0f23}
.kvz-go{width:100%;font:inherit;font-weight:700;font-size:1.02rem;background:#c8312f;color:#fff;border:0;border-radius:999px;padding:13px;cursor:pointer}
.kvz-go:hover{background:#d9443f}
.kvz-right{padding:24px;min-width:0}
.kvz-wait b{display:block;font-size:1.15rem;color:#0f0f23;margin:8px 0 8px}
.kvz-wait ul{margin:0;padding-left:18px;color:#555;font-size:.94rem;line-height:1.6}
.kvz-verdict{font-size:1.15rem;font-weight:700;line-height:1.3;margin:0 0 10px;padding:10px 12px;border-radius:12px}
.kvz-verdict.ok{background:#e6f4ef;color:#145c4f}.kvz-verdict.voa{background:#fff3d6;color:#6b4d00}.kvz-verdict.no{background:#fbe9e8;color:#8f2220}
.kvz-out p,.kvz-out li{font-size:.94rem;line-height:1.55;margin:0 0 8px}
.kvz-out ul{padding-left:18px;margin:0 0 8px}
.kvz-care{background:#f3f6fb;border-radius:10px;padding:10px 12px;font-size:.86rem!important;color:#555}
.kvz-src{font-size:.8rem!important;color:#777}
.kvz-nx{grid-column:1/-1;border-top:1px dashed #d6deea;padding:18px 24px 20px;background:#f6f8fc}
.kvz-nx h4{margin:0 0 2px;font-size:1.05rem;color:#0f0f23}
.kvz-sep{margin:0 0 12px;font-size:.84rem;color:#666}
.kvz-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(165px,1fr));gap:12px}
.kvz-tile{background:#fff;border:1px solid #dfe5ee;border-radius:14px;padding:12px 14px;display:flex;flex-direction:column;gap:4px;min-width:0}
.kvz-tile i{display:block;width:36px;height:36px}
.kvz-tile b{font-size:.95rem;line-height:1.3;color:#0f0f23}.kvz-tile span{font-size:.86rem;color:#555;line-height:1.45}
.kvz-tile a{margin-top:auto;font-weight:700;font-size:.88rem;color:#1f4e8c}
.kvz-tile em{font-style:normal;font-size:.75rem;color:#888}
.kvz-foot{margin:12px 0 0;font-size:.82rem;color:#666}
@media (max-width:760px){.kvz-card{grid-template-columns:1fr}.kvz-row{grid-template-columns:1fr}.kvz-top,.kvz-right{padding:20px 18px}.kvz-nx{padding:16px 18px}}
/* once there is an answer the card stacks: the form becomes one slim row on top, the answer runs full width in two
   columns (verdict and details | everyone's rules and how to apply), so no tall empty panel (as Thailand's, owner, 16 Dec 2026) */
.kvz-again{display:block;margin:10px auto 0;font:inherit;font-size:.88rem;font-weight:700;background:none;border:0;color:#ffd3cc;text-decoration:underline;cursor:pointer}
.kvz-done{grid-template-columns:1fr}
.kvz-done .kvz-lead{display:none}.kvz-done .kvz-h{font-size:1.25rem;margin-bottom:12px}
.kvz-done .kvz-top{padding:18px 24px}
.kvz-done .kvz-form{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:10px;align-items:end}
.kvz-done .kvz-row{margin:0}.kvz-done .kvz-go{padding:12px}.kvz-done .kvz-again{display:none}
.kvz-ans{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:20px;align-items:start}
.kvz-done .kvz-right{padding:22px 24px}
.kvz-days{display:flex;align-items:center;gap:12px;margin:0 0 12px!important}
.kvz-days b{font-size:3rem;line-height:1;letter-spacing:-.03em;color:#1f4e8c}
.kvz-days span{font-size:.9rem!important;line-height:1.3;color:#555;font-weight:600}
.kvz-lines{list-style:none;padding:0!important;margin:0!important}
.kvz-lines li{position:relative;padding-left:22px;margin:0 0 9px!important}
.kvz-lines li::before{content:"";position:absolute;left:3px;top:.55em;width:8px;height:8px;border-radius:50%;background:#c8312f}
.kvz-box{background:#f6f8fc;border:1px solid #dfe5ee;border-radius:14px;padding:14px 16px;margin:0 0 12px}
.kvz-box b{display:block;font-size:.95rem;color:#173a6a;margin-bottom:6px}
.kvz-box p,.kvz-box li{font-size:.9rem!important;margin:0 0 6px!important}
.kvz-all{background:#e9f5f1;border-color:#bfe0d6}.kvz-all b{color:#145c4f}
.kvz-em{margin:4px 0 12px;padding:14px 16px;border:1.5px solid #dfe5ee;border-radius:14px;background:#fff}
.kvz-em-t{display:flex;align-items:center;gap:10px;flex-wrap:wrap;justify-content:space-between}
.kvz-em-t p{margin:0!important;font-size:.92rem!important;color:#333;min-width:0;flex:1 1 220px}
.kvz-mail{font:inherit;font-weight:700;font-size:.92rem;border-radius:999px;padding:10px 16px;cursor:pointer;border:0;background:#1f4e8c;color:#fff}
.kvz-em form{margin-top:12px}.kvz-em label{display:block;font-weight:700;font-size:.86rem;color:#0f0f23;margin:0 0 6px}
.kvz-em-r{display:flex;gap:8px}.kvz-em-r input{flex:1 1 auto;min-width:0;font:inherit;font-size:16px;padding:10px 12px;border:1.5px solid #c9d6ea;border-radius:12px}
.kvz-em-r button{flex:none;font:inherit;font-weight:700;font-size:.9rem;border-radius:12px;padding:10px 16px;cursor:pointer;border:1.5px solid #1f4e8c;background:#1f4e8c;color:#fff}
.kvz-em-r button[disabled]{opacity:.6;cursor:wait}
.kvz-em-s{margin:8px 0 0!important;font-size:.78rem!important;color:#666;line-height:1.45}.kvz-em-s a{color:#1f7a6a}
.kvz-em-e{margin:8px 0 0!important;font-size:.85rem!important;color:#1f4e8c;font-weight:700}
.kvz-em-ok{margin:0!important;font-size:.9rem!important;color:#1f5f52;line-height:1.5}.kvz-em-ok b{word-break:break-all}
.kvz-tips{margin-top:12px;padding:12px;border:1.5px dashed #c9d6ea;border-radius:12px;background:#f6f8fc}
.kvz-tips p{margin:0 0 8px!important;font-size:.88rem!important;line-height:1.45;color:#333}.kvz-tips label{font-size:.82rem}
.kvz-tips select{width:100%;margin:0 0 10px;font-size:16px;font-weight:400;padding:8px 10px;border:1.5px solid #c9d6ea}
.kvz-tips-b{display:flex;gap:8px;flex-wrap:wrap}.kvz-tips-b button{flex:1 1 auto;font:inherit;font-weight:700;font-size:.9rem;border-radius:12px;padding:10px 12px;cursor:pointer;border:1.5px solid #1f4e8c;background:#fff;color:#1f4e8c}
.kvz-tips-b button.kvz-pri{background:#1f4e8c;color:#fff}
@media (max-width:760px){.kvz-ans,.kvz-done .kvz-form{grid-template-columns:1fr}.kvz-done .kvz-top{padding:16px 18px}}
</style>"""


def block(draw, ask='<a href="#ask" style="color:#1f4e8c;">Ask Packy</a>'):
    """The check. ask: the Ask Packy link in its last line (the hub's own box by default)."""
    D = data()
    opts = "".join('<option value="%s">%s</option>' % (k, n) for k, n in D["pass"])
    tiles = "".join(
        '<div class="kvz-tile"%s><i aria-hidden="true">%s</i><b>%s</b><span>%s</span><a href="%s"%s>%s&nbsp;&rarr;</a>%s</div>' % (
            ' data-ps-placement="visa-kr-next-%s"' % k if p else "", draw[ic], what, why, link,
            ' target="_blank" rel="nofollow noopener sponsored"' if p else "", btn, "<em>(partner link)</em>" if p else "")
        for k, ic, what, why, btn, link, p in NEXT)
    js_data = json.dumps({"v": D["v"], "names": dict(D["pass"]), "common": D["common"], "ev": D["ev"], "src": D["src"]},
                         ensure_ascii=False).replace("</", "<\\/")
    return CSS + """
<div class="kvz" id="visa-check">
 <div class="kvz-card" id="kvzCard">
  <div class="kvz-top">
   <span class="kvz-kick">Visa check &middot; official lists</span>
   <h3 class="kvz-h">Do you need a visa or a K-ETA for South Korea?</h3>
   <p class="kvz-lead">Pick your passport and where you live. We check them against the Ministry of Justice&rsquo;s K-ETA lists, including the K-ETA exemption extended to 31 December 2027.</p>
   <form class="kvz-form" onsubmit="return false">
    <div class="kvz-row">
     <label for="kvzNat">Your passport<select id="kvzNat"><option value="">Choose&hellip;</option>""" + opts + """<option value="other">Another passport</option></select></label>
     <label for="kvzRes">You live in<select id="kvzRes"><option value="">Choose&hellip;</option>""" + opts + """<option value="other">Somewhere else</option></select></label>
    </div>
    <button type="button" class="kvz-go" id="kvzGo">Check my visa</button>
    <button type="button" class="kvz-again" id="kvzAgain" hidden>Check another passport</button>
   </form>
  </div>
  <div class="kvz-right">
   <div class="kvz-wait" id="kvzWait"><b>Your answer appears here</b><ul><li>Whether you need a visa, a K-ETA or neither, and how long you can stay</li><li>If you need a visa, where to apply from where you live</li><li>The arrival card and the rules everyone needs</li><li>The official source and the date we checked it</li></ul></div>
   <div class="kvz-out" id="kvzOut" hidden>
    <div class="kvz-ans"><div class="kvz-main">
    <p class="kvz-verdict" id="kvzVerdict"></p>
    <div id="kvzBody"></div>
    </div><aside class="kvz-side" id="kvzSide"></aside></div>
    <p class="kvz-care">Rules can change, so check the K-ETA site (k-eta.go.kr) or the Korean embassy before you book. Immigration officers on arrival decide on entry. PackSmart is not a visa agent.</p>
    <p class="kvz-src" id="kvzSrc"></p>
    <div class="kvz-em" id="kvzEm"><div class="kvz-em-t"><p><b>Keep this for your trip.</b> One email with your answer and a link that opens it again.</p><button type="button" class="kvz-mail" id="kvzMail" aria-expanded="false" aria-controls="kvzEmF">&#128233; Email me my visa check</button></div>
     <form id="kvzEmF" novalidate hidden><label for="kvzEmA">Your email</label><div class="kvz-em-r"><input id="kvzEmA" type="email" autocomplete="email" inputmode="email" placeholder="you@example.com" required><button type="submit" id="kvzEmB">Send</button></div><p class="kvz-em-s">No sign-up. <a href="/privacy-policy#kr-visa-email-privacy">Privacy</a></p><p class="kvz-em-e" id="kvzEmE" role="alert" hidden></p></form>
     <div id="kvzEmOk" hidden></div></div>
   </div>
  </div>
  <div class="kvz-nx" id="kvzNx" hidden>
   <h4>Next for your trip</h4>
   <p class="kvz-sep">Separate from your visa. Partner links are marked; we may earn a commission at no cost to you.</p>
   <div class="kvz-grid">""" + tiles + """</div>
   <p class="kvz-foot">Questions? """ + ask + """, who answers from the same official notes.</p>
  </div>
 </div>
</div>
<script id="kvz-js">
(function(){
var D=""" + js_data + """;
var $=function(i){return document.getElementById(i)},nat=$('kvzNat'),res=$('kvzRes');
function ga(step,x){try{if(window.gtag)gtag('event','visa_check',Object.assign({event_category:'engagement',step:step,country:'korea',page_path:location.pathname},x||{}));}catch(e){}}
function esc(t){return String(t).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function the(n){return /^(United|Netherlands|Philippines)/.test(n)?'the '+n:n;}
function show(fromUser){
  var n=nat.value,r=res.value;if(!n){nat.focus();return;}if(!r){res.focus();return;}
  var v=D.v[n],el=$('kvzVerdict'),b='';
  el.className='kvz-verdict '+(v.kind==='exempt'?'ok':v.kind==='visa'?'no':'voa');
  el.textContent=(v.kind==='exempt'?'\\u2705 ':v.kind==='visa'?'\\u26A0\\uFE0F ':'\\u2139\\uFE0F ')+v.title;
  if(v.n){b+='<p class="kvz-days"><b>'+v.n+'</b><span>'+v.unit+' per entry<br>without a visa</span></p>';}
  b+='<ul class="kvz-lines">'+v.lines.map(function(l){return '<li>'+esc(l)+'</li>';}).join('')+'</ul>';
  var sd='<div class="kvz-box kvz-all"><b>Everyone, visa or not</b><ul>'+D.common.map(function(c){return '<li>'+esc(c)+'</li>';}).join('')+'</ul></div>';
  sd+='<div class="kvz-box"><b>'+(v.kind==='visa'||v.kind==='check'?'How to apply for a visa':'To stay longer, work or study')+'</b><p>'+esc(D.ev.replace('__R__',r==='other'?'':the(D.names[r])).replace(' (for you, )',''))+'</p></div>';
  $('kvzSide').innerHTML=sd;
if(window.__kvzEm)window.__kvzEm();
$('kvzBody').innerHTML=b;$('kvzSrc').textContent='Source: '+D.src+'. Checked 17 December 2026.';
  $('kvzOut').hidden=false;$('kvzNx').hidden=false;$('kvzWait').hidden=true;$('kvzCard').classList.add('kvz-done');$('kvzAgain').hidden=false;
  if(fromUser){ga('check',{nat:n,res:r,verdict:v.kind});try{$('kvzOut').scrollIntoView({behavior:'smooth',block:'nearest'});}catch(x){}}
}
$('kvzGo').addEventListener('click',function(){show(true);});
// (B345) "Email me my visa check" (D58), then (B346) a separate "Yes please" to South Korea trip tips
var emf=$('kvzEmF'),emerr=$('kvzEmE'),SENT='';
function post(b){return fetch('/api/email-chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(b)}).then(function(r){return r.json();});}
function months(){var o='<option value="">Not sure yet</option>',d=new Date(),M=['January','February','March','April','May','June','July','August','September','October','November','December'];
  for(var i=0;i<12;i++){var y=d.getFullYear(),m=d.getMonth();o+='<option value="'+y+'-'+('0'+(m+1)).slice(-2)+'">'+M[m]+' '+y+'</option>';d.setMonth(m+1,1);}return o;}
window.__kvzEm=function(){emf.hidden=true;$('kvzEmOk').hidden=true;$('kvzEmOk').innerHTML='';$('kvzMail').hidden=false;$('kvzMail').setAttribute('aria-expanded','false');emerr.hidden=true;};
$('kvzMail').addEventListener('click',function(){emf.hidden=!emf.hidden;this.setAttribute('aria-expanded',String(!emf.hidden));if(!emf.hidden){ga('email');var a=$('kvzEmA');try{var m=localStorage.getItem('packy_email')||localStorage.getItem('packyEmail');if(m&&!a.value)a.value=m;}catch(x){}a.focus();}});
emf.addEventListener('submit',function(e){e.preventDefault();var addr=$('kvzEmA').value.trim(),b=$('kvzEmB');emerr.hidden=true;
  if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(addr)){emerr.textContent='Please check your email address.';emerr.hidden=false;return;}
  b.disabled=true;b.textContent='Sending\\u2026';
  post({kind:'visa',country:'korea',email:addr,nat:nat.value,res:res.value}).then(function(j){b.disabled=false;b.textContent='Send';
    if(!j||!j.ok){emerr.textContent=(j&&j.error)||'Sorry, that did not work. Please try again.';emerr.hidden=false;return;}
    try{localStorage.setItem('packy_email',addr);}catch(x){}SENT=addr;ga('sent',{nat:nat.value,res:res.value});
    var TY=[];try{TY=JSON.parse(localStorage.getItem('pkTipsYes')||'[]');}catch(x){}var said=TY.indexOf('kr:'+addr.toLowerCase())>=0;
    emf.hidden=true;$('kvzMail').hidden=true;var ok=$('kvzEmOk');ok.hidden=false;
    ok.innerHTML='<p class="kvz-em-ok">&#9989; Sent to <b>'+esc(addr)+'</b>. Check your inbox (and the spam folder, just in case).</p>'+(said?'':
      '<div class="kvz-tips" id="kvzTips"><p><b>Want a few South Korea tips before you go?</b> Three short emails from Packy: the arrival card and your visa check, getting around and paying, and the number to save. Stop any time.</p>'+
      '<label for="kvzMo">When do you fly?</label><select id="kvzMo">'+months()+'</select>'+
      '<div class="kvz-tips-b"><button type="button" class="kvz-pri" id="kvzYes">Yes please</button><button type="button" id="kvzNo">No thanks</button></div></div>');
    if(said)return;
    $('kvzNo').addEventListener('click',function(){ga('tips_no');$('kvzTips').outerHTML='<p class="kvz-em-ok" style="margin-top:10px!important">No problem. Have a great trip &#127472;&#127479;</p>';});
    $('kvzYes').addEventListener('click',function(){var t=this;t.disabled=true;
      post({update:true,tips:true,from:'visa',country:'korea',email:SENT,trip:$('kvzMo').value}).then(function(r){
        var box=$('kvzTips');if(r&&r.ok){ga('tips_yes');try{TY.push('kr:'+SENT.toLowerCase());localStorage.setItem('pkTipsYes',JSON.stringify(TY.slice(-5)));}catch(x){}
          box.outerHTML='<p class="kvz-em-ok" style="margin-top:10px!important">Done. Your first South Korea tip arrives soon &#10003;</p>';}
        else{t.disabled=false;var p=document.createElement('p');p.className='kvz-em-e';p.textContent=(r&&r.error)||'Sorry, that did not work. Please try again later.';box.appendChild(p);}},function(){t.disabled=false;});});
  },function(){b.disabled=false;b.textContent='Send';emerr.textContent='Sorry, that did not work. Please try again.';emerr.hidden=false;});});
$('kvzAgain').addEventListener('click',function(){$('kvzCard').classList.remove('kvz-done');$('kvzOut').hidden=true;$('kvzNx').hidden=true;$('kvzWait').hidden=false;this.hidden=true;nat.value='';nat.focus();ga('again');});
[nat,res].forEach(function(el){el.addEventListener('change',function(){if($('kvzCard').classList.contains('kvz-done')&&nat.value&&res.value)show(true);});});
document.querySelectorAll('#visa-check [data-ps-placement] a').forEach(function(a){a.addEventListener('click',function(){ga('next',{placement:a.closest('[data-ps-placement]').getAttribute('data-ps-placement')});});});
try{var q=new URLSearchParams(location.search),qn=q.get('nat'),qr=q.get('res');
  if(qn&&D.v[qn]){nat.value=qn;if(qr&&(D.names[qr]||qr==='other'))res.value=qr;if(res.value)show(false);}}catch(e){}
})();
</script>
"""
