#!/usr/bin/env python3
"""
w162: the Japan visa check, passport first (6 Dec 2026, B112 step 3, D66). A reader picks their passport and the country
they live in and gets the verdict from the Ministry of Foreign Affairs of Japan's list of 74 visa-exempt countries and
its JAPAN eVISA rules, in the same words Packy uses (api/_visa.js: PASSPORTS, RESIDENCES, EXEMPT, routeYou). Then:
  - "Email me my visa check" (D58, kind 'visa' in api/email-chat.js; trip tips stay a separate "Yes please", from 'visa');
  - a separate, labelled "Next for your trip" step (eSIM, travel medical insurance in JNTO's words and never as a visa
    requirement, airport transfer, Pocket Guides): partner links marked, placement ids visa-next-<key>.
No partner link inside the visa answer itself. PackSmart says it is not a visa agent.

  Pages:  public/blog/japan-travel-packing-guide-from-india.html, after the visa section's first paragraph (India and
          India preset); public/japan.html, folded inside the Plan section since B371 (no preset; ?nat=&res= from the email fills it in and opens it);
          since 7 Dec 2026 public/blog/do-i-need-a-visa-for-japan.html (w164's markers, no preset, article width); the
          other two pages get a line linking the visa page.
          Between <!-- ps-visa:start --> and <!-- ps-visa:end -->, rebuilt on every run (idempotent).
  Privacy: a sentence in the privacy policy (span id="visa-email-privacy").
  GA4:    visa_check with step check (nat, res, verdict), email or sent; partner taps through the placement script.

Run after w73 (which rebuilds /japan) and before w121, w97 and w72:  python3 tools/w162_visa_check.py
"""
import html
import json
import os
import subprocess
import sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
INDIA = os.path.join(PUB, "blog", "japan-travel-packing-guide-from-india.html")
HUB = os.path.join(PUB, "japan.html")
PRIV = os.path.join(PUB, "privacy-policy.html")
START, END = "<!-- ps-visa:start -->", "<!-- ps-visa:end -->"


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


# the data, from api/_visa.js (one source for Packy, the page and the email)
js = ("import('" + ROOT + "/api/_visa.js').then(V => console.log(JSON.stringify({"
      "pass: V.PASSPORTS, res: V.RESIDENCES, ex: Object.fromEntries(V.EXEMPT.map(e => [e[0], [e[2], e[3]]])),"
      "route: Object.fromEntries(V.RESIDENCES.filter(r => r[0] === 'other' || V.hasOwnRoute(r[0])).map(r => [r[0], V.routeYou(r[0])])), rgen: V.routeYou('__x__'), col: V.verdictFor('colombia', 'other').note, idn: V.JAVES_ID,"
      "src: V.verdictFor('usa', '').src })))")
try:
    D = json.loads(subprocess.check_output(["node", "-e", js], text=True))
except Exception as e:
    die("could not read api/_visa.js: %s" % e)
if len(D["ex"]) != 74:
    die("api/_visa.js has %d visa-exempt entries, MOFA lists 74" % len(D["ex"]))

SW = "ari---website---visa-check---dec-2026"
NEXT = [   # key, icon, what, why, button, link, partner
    ("esim", "&#128241;", "Mobile data from the moment you land", "An eSIM is set up on your phone before you fly.",
     "See eSIM plans for Japan", "https://airalo.tpo.lu/u2N5qgJl", True),
    ("insurance", "&#129658;", "Travel medical insurance",
     "JNTO: &ldquo;It is strongly recommended that all travelers to Japan get travel insurance.&rdquo; It is not a visa requirement.",
     "Get a travel medical insurance quote",
     "https://safetywing.com/nomad-insurance?referenceID=26492686&amp;campaign=%s&amp;utm_campaign=%s&amp;utm_source=26492686&amp;utm_medium=Ambassador" % (SW, SW), True),
    ("transfer", "&#128663;", "Airport to your hotel", "A private car that meets you at arrivals.",
     "Book a private airport transfer", "https://tpo.lu/hPV4u7AE", True),
    ("pocket", "&#128205;", "Pocket Guides for Japan&rsquo;s airports and stations",
     "Exits, trains, ATMs and help, saved on your phone. No app, works offline.", "See the Pocket Guides", "/pocket-guides?src=visa_check", False),
]

CSS = """<style id="vz-css">
.vz{max-width:760px;margin:26px auto;font-family:'DM Sans',sans-serif;color:#1b1f33;line-height:1.5;text-align:left}
.vz *{box-sizing:border-box}
.vz-card{background:#fff;border:1px solid #cfe9e1;border-radius:20px;overflow:hidden;box-shadow:0 8px 24px rgba(15,15,35,.08)}
.vz-top{padding:22px 22px 18px;background:linear-gradient(150deg,#0f0f23 0%,#1d2a52 100%);color:#fff}
.vz-kick{display:inline-block;font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#00C9A7;margin-bottom:6px}
.vz h3.vz-h{font-size:1.45rem;line-height:1.15;margin:0 0 6px;color:#fff;letter-spacing:-.01em}
.vz-lead{font-size:.95rem;color:#d6dcec;margin:0 0 14px}
.vz-row{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.vz-row>label{min-width:0;font-size:12px;font-weight:700;color:#aeb8d4}
.vz select{display:block;width:100%;margin-top:4px;font:inherit;font-size:16px;padding:11px 12px;border-radius:12px;border:2px solid #34426e;background:#fff;color:#0f0f23}
.vz-hint{margin:6px 0 0;font-size:12.5px;color:#aeb8d4}
.vz-go{margin-top:12px;width:100%;font:inherit;font-weight:700;font-size:16px;padding:13px;border:0;border-radius:999px;background:#E94560;color:#fff;cursor:pointer}
.vz-go:focus-visible,.vz button:focus-visible{outline:3px solid #00C9A7;outline-offset:2px}
.vz-out{padding:20px 22px 22px}
.vz-verdict{font-size:1.25rem;font-weight:700;margin:0 0 8px;display:flex;gap:8px;align-items:center}
.vz-verdict.ok{color:#0a8f78}.vz-verdict.no{color:#c62f4b}
.vz-out p{margin:0 0 10px;font-size:.97rem}
.vz-how{background:#f0faf7;border-left:3px solid #00C9A7;border-radius:0 10px 10px 0;padding:10px 14px;margin:0 0 10px}
.vz-src{font-size:.8rem;color:#6b7489}
.vz-care{font-size:.86rem;color:#4a5268}
.vz-india{margin:0 0 10px;padding-left:18px}.vz-india li{margin:0 0 6px;font-size:.95rem}
.vz-acts{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}
.vz-btn{font:inherit;font-weight:700;font-size:15px;padding:11px 18px;border-radius:999px;border:2px solid #00C9A7;background:#fff;color:#0a8f78;cursor:pointer}
.vz-mail{margin-top:12px;display:flex;gap:8px;flex-wrap:wrap}
.vz-mail input{flex:1 1 200px;min-width:0;font:inherit;font-size:16px;padding:11px 12px;border-radius:12px;border:2px solid #cfe9e1}
.vz-mail button{font:inherit;font-weight:700;font-size:15px;padding:11px 18px;border-radius:999px;border:0;background:#E94560;color:#fff;cursor:pointer}
.vz-msg{font-size:.9rem;margin-top:8px}
.vz-small{font-size:.8rem;color:#6b7489;margin-top:6px}
.vz-next{margin-top:18px}
.vz-next h4{font-size:1.1rem;margin:0 0 2px;color:#0f0f23}
.vz-next .vz-sep{font-size:.82rem;color:#6b7489;margin:0 0 10px}
.vz-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.vz-tile{min-width:0;background:#fff;border:1px solid #dfe8e5;border-radius:14px;padding:14px}
.vz-tile b{display:block;font-size:.98rem;color:#0f0f23}
.vz-tile span{display:block;font-size:.86rem;color:#4a5268;margin:3px 0 8px}
.vz-tile a{font-weight:700;color:#0a8f78;font-size:.92rem;text-decoration:underline}
.vz-tile em{font-style:normal;font-size:.76rem;color:#6b7489}
.vz-foot{font-size:.78rem;color:#6b7489;margin-top:12px}
.vz-nx{padding:0 22px 22px}.vz-nx .vz-next{margin-top:0}
.vz-wait{display:none}
@media (max-width:560px){.vz-row,.vz-grid{grid-template-columns:1fr}.vz-top,.vz-out,.vz-nx{padding-left:16px;padding-right:16px}}
/* the hub (7 Dec 2026, owner): as wide as the page; from 1000px the form on the left and the answer on the right, and
   "Next for your trip" as one row of four under both, so the check does not push the hub down */
.vz.vz-wide{max-width:none}
@media (min-width:1000px){
 .vz-wide .vz-card{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr)}
 .vz-wide .vz-top{grid-column:1;grid-row:1;padding:26px 26px 24px}
 .vz-wide .vz-wait,.vz-wide .vz-out{grid-column:2;grid-row:1;min-width:0}
 .vz-wide .vz-wait{display:flex;flex-direction:column;justify-content:center;gap:10px;padding:26px 32px;color:#4a5268;font-size:.95rem}
 .vz-wide .vz-wait[hidden]{display:none}
 .vz-wait b{font-size:1.15rem;color:#0f0f23}.vz-wait ul{margin:0;padding-left:18px}.vz-wait li{margin:0 0 4px}
 .vz-wide .vz-out{padding:24px 28px 22px}
 .vz-wide .vz-nx{grid-column:1/-1;border-top:1px solid #e6efec;padding:18px 26px 20px}
 .vz-wide .vz-grid{grid-template-columns:repeat(4,minmax(0,1fr))}
 .vz-wide .vz-tile{display:flex;flex-direction:column}.vz-wide .vz-tile span{flex:1}
}
@media (min-width:1000px) and (max-width:1499px){.vz-wide .vz-row{grid-template-columns:1fr}}
</style>"""


def opts(items, sel):
    return "".join('<option value="%s"%s>%s</option>' % (k, " selected" if k == sel else "", html.escape(n)) for k, n in items)


def block(where):
    india = where == "india"
    nat0, res0 = ("india", "india") if india else ("", "")
    tiles = "".join(
        '<div class="vz-tile"%s><b>%s %s</b><span>%s</span><a href="%s"%s>%s</a>%s</div>' % (
            ' data-ps-placement="visa-next-%s"' % k if p else "", icon, what, why, link,
            ' target="_blank" rel="nofollow noopener sponsored"' if p else "", btn, " <em>(partner link)</em>" if p else "")
        for k, icon, what, why, btn, link, p in NEXT)
    data = json.dumps({"ex": D["ex"], "names": dict(D["pass"]), "resn": dict(D["res"]), "route": D["route"], "rgen": D["rgen"], "col": D["col"], "idn": D["idn"],
                       "src": D["src"], "india": india}, ensure_ascii=False).replace("</", "<\\/")
    guide = "#visa" if india else "/blog/japan-travel-packing-guide-from-india?src=visa_check#visa"
    out = START + "\n" + CSS + """
<div class="vz""" + (" vz-wide" if where == "hub" else "") + """" id="visa-check">
 <div class="vz-card">
  <div class="vz-top">
   <span class="vz-kick">Visa check &middot; official list</span>
   <h3 class="vz-h">Do you need a visa for Japan?</h3>
   <p class="vz-lead">Pick your passport and the country you live in. We check them against the Ministry of Foreign Affairs of Japan&rsquo;s list of 74 visa-free countries and regions and its eVISA rules.</p>
   <form class="vz-form" onsubmit="return false">
    <div class="vz-row">
     <label for="vzNat">Your passport<select id="vzNat"><option value="">Choose&hellip;</option>""" + opts(D["pass"], nat0) + """</select></label>
     <label for="vzRes">You live in<select id="vzRes"><option value="">Choose&hellip;</option>""" + opts(D["res"], res0) + """</select></label>
    </div>
    <button type="button" class="vz-go" id="vzGo">Check my visa</button>
   </form>
  </div>
  <div class="vz-wait" id="vzWait"><b>Your answer appears here</b><ul><li>Whether you need a visa for a short stay, and for how many days</li><li>If you do, how to apply from the country you live in</li><li>The official source and the date we checked it</li></ul></div>
  <div class="vz-out" id="vzOut" hidden>
   <p class="vz-verdict" id="vzVerdict"></p>
   <div id="vzBody"></div>
   <div id="vzIndia" hidden>
    <p><strong>Applying in India</strong> (VFS Global&rsquo;s Japan site and the Embassy of Japan in India, checked 6 December 2026):</p>
    <ul class="vz-india">
     <li><strong>When:</strong> from 3 months before you travel; VFS asks for a gap of at least seven to ten working days before your travel date.</li>
     <li><strong>Cost:</strong> &#x20B9;500 visa fee for Indian nationals, plus VFS&rsquo;s &#x20B9;800 service charge and an optional courier charge; the embassy says these are the only payments.</li>
     <li><strong>Where:</strong> the VFS Global Japan visa centre for your state; no prior appointment needed, says the embassy.</li>
     <li><strong>Scams:</strong> the embassy never asks for payment by phone or email. Its hotline: +91-11-71816614 (24 hours, English only).</li>
    </ul>
    <p><a href=\"""" + guide + """\" style="color:#0a8f78;font-weight:700;text-decoration:underline;">The documents list, family visits and students &rarr;</a></p>
   </div>
   <p class="vz-care">Rules can change, so check the Ministry of Foreign Affairs of Japan&rsquo;s visa page or the Japanese embassy or consulate before you book. A visa does not guarantee entry: the immigration officer on arrival decides.""" + ("" if where == "article" else ' All the rules, with the 74 visa-free countries and the eVISA: <a href="/blog/do-i-need-a-visa-for-japan?src=visa_check" style="color:#0a8f78;font-weight:700;text-decoration:underline;">Do I need a visa for Japan?</a>') + """</p>
   <p class="vz-src" id="vzSrc"></p>
   <div class="vz-acts"><button type="button" class="vz-btn" id="vzMailBtn">&#9993;&#65039; Email me my visa check</button></div>
   <div id="vzMail" hidden>
    <div class="vz-mail"><input type="email" id="vzEmail" autocomplete="email" placeholder="you@example.com" aria-label="Your email address"><button type="button" id="vzSend">Send</button></div>
    <p class="vz-small">One email with your visa check, from hello@packsmartapp.com. Nothing else unless you ask. <a href="/privacy-policy" style="color:#6b7489;">Privacy</a></p>
   </div>
   <p class="vz-msg" id="vzMsg" aria-live="polite"></p>
   <div id="vzTips" hidden><p class="vz-small" style="color:#1b1f33;font-size:.9rem;">Want occasional Japan trip tips by email too? <button type="button" class="vz-btn" id="vzTipsYes" style="padding:6px 14px;font-size:14px;">Yes please</button></p></div>
  </div>
  <div class="vz-nx" id="vzNx" hidden>
   <div class="vz-next">
    <h4>Next for your trip</h4>
    <p class="vz-sep">Separate from your visa. Partner links are marked; we may earn a commission at no cost to you.</p>
    <div class="vz-grid">""" + tiles + """</div>
   </div>
   <p class="vz-foot">PackSmart is not a visa agent and is not linked to any embassy or visa centre. Questions? <a href="/japan#ask" style="color:#0a8f78;">Ask Packy</a>.</p>
  </div>
 </div>
</div>
<script id="vz-js">
(function(){
var D=""" + data + """;
var $=function(i){return document.getElementById(i)},nat=$('vzNat'),res=$('vzRes'),out=$('vzOut');
function ga(step,x){try{if(window.gtag)gtag('event','visa_check',Object.assign({event_category:'engagement',step:step,page_path:location.pathname},x||{}));}catch(e){}}
function esc(t){return String(t).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function the(n){return /^(United|Netherlands|Bahamas|Dominican|Czech|Republic|Philippines|Maldives)/.test(n)?'the '+n:n;}
function show(fromUser){
  var n=nat.value,r=res.value;if(!n){nat.focus();return;}if(!r){res.focus();return;}
  var name=D.names[n],e=D.ex[n],body='',v=$('vzVerdict');
  if(e){
    v.className='vz-verdict ok';v.textContent='\\u2705 No visa needed for a short stay';
    body='<p>'+esc(the(name).replace(/^t/,'T'))+' is on Japan\\u2019s list of 74 visa-exempt countries and regions, so with a passport from '+esc(the(name))+' you can visit for <strong>up to '+e[0]+' days</strong> (tourism, business meetings, visiting friends or relatives; no paid work).</p>';
    if(e[1])body+='<p><strong>One condition from the Ministry:</strong> '+esc(e[1])+'.</p>';
    if(n==='indonesia')body+='<p>'+esc(D.idn)+'</p>';
    body+='<p>To work, study or stay longer, you need a visa from the Japanese embassy or consulate.</p>';
  }else{
    v.className='vz-verdict no';v.textContent='\\u26A0\\uFE0F You need a visa before you travel';
    body='<p>'+esc(the(name).replace(/^t/,'T'))+' is not on Japan\\u2019s list of 74 visa-exempt countries and regions, so with a passport from '+esc(the(name))+' you need a visa even for tourism. It can\\u2019t be obtained on arrival.</p>';
    if(n==='colombia')body+='<p>'+esc(D.col)+'</p>';
    body+='<div class="vz-how"><strong>How to apply'+(r==='other'?'':', living in '+esc(the(D.resn[r])))+':</strong> '+esc(D.route[r]||D.rgen.replace('__x__',the(D.resn[r])).replace(/^t/,'T'))+'</div>';
  }
  $('vzBody').innerHTML=body;$('vzIndia').hidden=!(!e&&r==='india');$('vzSrc').textContent='Source: '+D.src+'.';
  out.hidden=false;$('vzNx').hidden=false;$('vzWait').hidden=true;$('vzMsg').textContent='';
  if(fromUser){ga('check',{nat:n,res:r,verdict:e?'exempt':'visa'});try{out.scrollIntoView({behavior:'smooth',block:'nearest'});}catch(x){}}
}
$('vzGo').addEventListener('click',function(){show(true);});
$('vzMailBtn').addEventListener('click',function(){$('vzMail').hidden=false;try{$('vzEmail').value=localStorage.getItem('packyEmail')||'';}catch(e){}$('vzEmail').focus();ga('email');});
var sent='';
$('vzSend').addEventListener('click',function(){
  var em=$('vzEmail').value.trim(),m=$('vzMsg'),b=this;if(!/^\\S+@\\S+\\.\\S+$/.test(em)){m.textContent='Please check your email address.';return;}
  b.disabled=true;m.textContent='Sending\\u2026';
  fetch('/api/email-chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({kind:'visa',email:em,nat:nat.value,res:res.value,country:'japan'})})
  .then(function(x){return x.json();}).then(function(j){b.disabled=false;
    if(j.ok){m.textContent='Sent \\u2713 Check your inbox (and the spam folder).';sent=em;$('vzMail').hidden=true;$('vzTips').hidden=false;try{localStorage.setItem('packyEmail',em);}catch(e){}ga('sent',{nat:nat.value,res:res.value});}
    else m.textContent=j.error||'Sorry, that did not work. Please try again.';})
  .catch(function(){b.disabled=false;m.textContent='Sorry, that did not work. Please try again.';});
});
$('vzTipsYes').addEventListener('click',function(){var b=this;b.disabled=true;
  fetch('/api/email-chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({update:true,tips:true,email:sent,from:'visa',country:'japan'})})
  .then(function(x){return x.json();}).then(function(j){$('vzTips').innerHTML='<p class="vz-small">'+(j.ok?'Thanks! You will get occasional Japan trip tips. Unsubscribe any time.':'Sorry, that did not work.')+'</p>';})
  .catch(function(){b.disabled=false;});
});
try{var q=new URLSearchParams(location.search),qn=q.get('nat'),qr=q.get('res');
  if(qn&&D.names[qn]){nat.value=qn;if(qr&&D.resn[qr])res.value=qr;if(res.value)show(false);}}catch(e){}
})();
</script>
""" + END
    return fold(out) if where == "hub" else out



FOLD_CSS = """<style id="vz-fold-css">
.vz-fold{margin:16px 0 4px;background:#fff;border:1px solid #E1F2EE;border-radius:16px;box-shadow:0 4px 14px rgba(15,15,35,.04)}
.vz-fold>summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:12px;padding:13px 16px}
.vz-fold>summary::-webkit-details-marker{display:none}
.vz-fold-i{flex:none;display:inline-flex;align-items:center;justify-content:center;width:36px;height:36px;border-radius:10px;background:#E6FAF5;color:#0a8f78}
.vz-fold-t{flex:1;min-width:0}.vz-fold-t b{display:block;color:#0f0f23;font-size:1rem}.vz-fold-t small{display:block;color:#5a6378;font-size:.84rem;line-height:1.35}
.vz-fold-go{flex:none;font-size:.86rem;font-weight:800;color:#0f0f23;background:#00C9A7;border-radius:999px;padding:7px 13px;white-space:nowrap}
.vz-fold[open] .vz-fold-go{background:#E6FAF5}.vz-fold[open] .vz-fold-go:after{content:" \\2715"}
.vz-fold>.vz{margin:0;padding:0 10px 10px}
@media (max-width:560px){.vz-fold>summary{padding:12px}.vz-fold-go{padding:7px 10px}.vz-fold>.vz{padding:0 4px 4px}}
</style>"""
FOLD_JS = """<script>(function(){var d=document.getElementById('visa');if(!d)return;
function o(){try{var q=new URLSearchParams(location.search);if(q.get('nat')||location.hash==='#visa'||location.hash==='#visa-check'){d.open=true;}}catch(e){}}
o();window.addEventListener('hashchange',o);
d.addEventListener('toggle',function(){if(d.open)try{if(window.gtag)gtag('event','visa_check',{step:'open',page_path:location.pathname});}catch(e){}});})();</script>"""


def fold(b):
    """The hub's check, folded behind one line (B371)."""
    k = b.index('<div class="vz vz-wide" id="visa-check">')
    e = b.rindex(END)
    return (b[:k] + FOLD_CSS + '<details class="vz-fold" id="visa"><summary>'
            '<span class="vz-fold-i" aria-hidden="true"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="3" width="14" height="18" rx="2"/><circle cx="12" cy="10" r="3"/><path d="M9 16h6"/></svg></span>'
            '<span class="vz-fold-t"><b>Do you need a visa for Japan?</b><small>Check your passport against Japan&rsquo;s official list</small></span>'
            '<span class="vz-fold-go">Check</span></summary>' + b[k:e] + '</details>' + FOLD_JS + b[e:])

def put(path, where, anchor, before):
    s = open(path, encoding="utf-8").read()
    if START in s:
        i, j = s.index(START), s.index(END) + len(END)
        s = s[:i] + block(where) + s[j:]
    else:
        if s.count(anchor) != 1:
            die("%s: anchor not found once: %s" % (path, anchor[:60]))
        k = s.index(anchor)
        if not before:
            k += len(anchor)
        s = s[:k] + ("\n" if not before else "") + block(where) + ("\n" if before else "") + s[k:]
    open(path, "w", encoding="utf-8").write(s)


put(INDIA, "india", 'A short-term tourist visa covers a stay of up to 90 days, and there is no visa on arrival. Here\'s how it works:</p>', False)
# the hub (B371, 18 Dec 2026, owner: "the japan hub page is looking too long"): the check sits folded inside the Plan
# section, before "More to plan"; it opens by itself for ?nat= (the visa email's link) or #visa / #visa-check
put(HUB, "hub", '<div class="jp-more">', True)
# the visa page (w164, 7 Dec 2026): its generator writes empty markers under "Check your passport"; no preset, article width
put(os.path.join(PUB, "blog", "do-i-need-a-visa-for-japan.html"), "article", '<h2 id="check">Check your passport</h2>', False)
# the cherry blossom page (w156, 7 Dec 2026, owner): empty markers under "Do you need a visa?"; article width, no preset,
# with the line to the visa page ("sakura" is not "article", which is the visa page itself)
put(os.path.join(PUB, "blog", "japan-cherry-blossoms-2027.html"), "sakura", '<!-- ps-visa:start --><!-- ps-visa:end -->', True)

p = open(PRIV, encoding="utf-8").read()
MARK = '<span id="visa-email-privacy"></span>'
if MARK not in p:
    a = 'or one of our <span id="guide-email-privacy"></span>Pocket Guides to email you its key facts,'
    if p.count(a) != 1:
        die("privacy policy: the Pocket Guide email sentence changed")
    p = p.replace(a, a + ' or our ' + MARK + 'Japan visa check to email you your visa check (your passport and the country you live in, as you chose them),')
    open(PRIV, "w", encoding="utf-8").write(p)
print("w162: visa check (%d passports, %d residences) on the Japan from India guide, /japan and the visa page" % (len(D["pass"]), len(D["res"])))
