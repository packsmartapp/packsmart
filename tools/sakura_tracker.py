#!/usr/bin/env python3
"""
sakura_tracker.py: the cherry blossom bloom tracker, once shared by the Japan hub (w73; off the hub since B371, 18 Dec 2026) and the cherry
blossom article (w167, section #when) since 8 Dec 2026 (owner: the ads land on the article). One copy of the markup,
CSS and script, so the two never drift.

The data is tools/sakura_2027.json: JMA's normals (1991-2020) and 2026 dates, and each city's 2027 first and full
bloom as JMA reports them (tools/sakura_reports.py fills those). "Where will they be blooming on my dates?" compares
the reader's dates with JMA's averages in the browser only; the dates go into the address (?sk=YYYY-MM-DD_YYYY-MM-DD,
other parameters kept) so the link can be shared; GA4 event sakura_dates.

Not a script: import it.  html(hash) -> the tracker block; CSS -> its styles; SCRIPT(hash) -> its script.
"""
import datetime
import json
import os

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sakura_2027.json")

CSS = """
.jp-sk{max-width:980px;margin:0 auto 14px;background:#fff;border:1px solid #F3D3DA;border-radius:18px;padding:16px 18px 14px;box-shadow:0 4px 14px rgba(15,15,35,.04)}
.jp-sk-head{display:flex;flex-wrap:wrap;justify-content:space-between;gap:6px 14px;font-weight:700;font-size:.92rem;color:#0f0f23;margin-bottom:10px}.jp-sk-head small{font-weight:500;color:#8a93a6}
.jp-sk-key{font-weight:500;font-size:.78rem;color:#5a6378;display:inline-flex;align-items:center;gap:6px}.jp-sk-key .jp-sk-bar{position:static;display:inline-block;width:22px}.jp-sk-key .jp-sk-26{position:static;display:inline-block;transform:none;margin-left:6px}
.jp-sk-ticks,.jp-sk-list li{display:grid;grid-template-columns:92px minmax(0,1fr) 118px;gap:10px;align-items:center}
.jp-sk-ticks{position:relative;display:block;height:16px;margin:0 128px 2px 102px;font-size:.7rem;color:#8a93a6}.jp-sk-ticks span{position:absolute;transform:translateX(-50%);white-space:nowrap}
.jp-sk-list{list-style:none;margin:0;padding:0}.jp-sk-list li{padding:5px 0;border-top:1px dashed #F3E3E7}
.jp-sk-list b{font-size:.9rem;color:#0f0f23}
.jp-sk-track{position:relative;height:14px;border-radius:7px;background:linear-gradient(90deg,#fbf3f5,#fbf3f5) padding-box}
.jp-sk-bar{position:absolute;top:2px;height:10px;border-radius:5px;background:linear-gradient(90deg,#F7A8BC,#E94560)}
.jp-sk-26{position:absolute;top:1px;width:10px;height:10px;border-radius:50%;border:2px solid #0f0f23;background:#fff;transform:translateX(-50%)}
.jp-sk-now{position:absolute;top:-3px;width:14px;height:20px;transform:translateX(-50%);background:#0a8f78;border-radius:4px}
.jp-sk-st{font-size:.8rem;font-weight:700;color:#8a93a6;text-align:right}.jp-sk-st.open{color:#E94560}.jp-sk-st.full{color:#0a8f78}
.jp-sk-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.jp-sk-src{margin:10px 0 0;font-size:.76rem;color:#8a93a6}
.jp-sk-pick{background:#FFF5F7;border:1px solid #F7D6DE;border-radius:14px;padding:12px 14px;margin:0 0 14px}
@media (min-width:761px){.jp-sk-pick{display:grid;grid-template-columns:minmax(0,1fr) auto;column-gap:16px;grid-template-areas:"q d" "p d" "r r"}.jp-sk-q{grid-area:q}.jp-sk-pre{grid-area:p;margin-bottom:0}.jp-sk-dates{grid-area:d;align-self:end;flex-wrap:nowrap}.jp-sk-res{grid-area:r}.jp-sk-dates input{width:150px}}
.jp-sk-q{display:block;font-size:1rem;color:#0f0f23;margin-bottom:8px}
.jp-sk-pre{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px}.jp-sk-pre button{font:inherit;font-size:.84rem;font-weight:700;border:1.5px solid #F49AB0;background:#fff;color:#c62f4b;border-radius:999px;padding:6px 12px;cursor:pointer}
.jp-sk-pre button:hover{background:#FFE4EA}
.jp-sk-dates{display:flex;flex-wrap:wrap;gap:8px;align-items:flex-end}.jp-sk-dates label{display:flex;flex-direction:column;font-size:.75rem;font-weight:700;color:#5a6378;gap:2px}
.jp-sk-dates input{font:inherit;font-size:16px;padding:7px 10px;border:1.5px solid #E1E5EC;border-radius:10px;background:#fff;color:#0f0f23;min-width:0}
.jp-sk-clear{font:inherit;font-size:.82rem;font-weight:700;border:0;background:none;color:#0a8f78;text-decoration:underline;cursor:pointer;padding:8px 4px}
.jp-sk-res{margin:10px 0 0;font-size:.9rem;color:#3d4659;line-height:1.5}.jp-sk-res strong{color:#0f0f23}.jp-sk-res span{display:block;font-size:.78rem;color:#8a93a6;margin-top:3px}
.jp-sk-you{position:absolute;top:-4px;bottom:-4px;background:rgba(10,143,120,.16);border-left:2px solid #0a8f78;border-right:2px solid #0a8f78;border-radius:3px}
.jp-sk.picked .jp-sk-list li.miss{opacity:.38}.jp-sk.picked .jp-sk-list li.hit b{color:#c62f4b}.jp-sk.picked .jp-sk-list li.hit b:before{content:"🌸 ";font-size:.8em}
@media (max-width:640px){.jp-sk{padding:12px 12px 10px}.jp-sk-list li{grid-template-columns:70px minmax(0,1fr) 62px;gap:8px}.jp-sk-ticks{margin:0 70px 2px 78px;font-size:.62rem}.jp-sk-st{font-size:.7rem}.jp-sk-list b{font-size:.82rem}.jp-sk.picked .jp-sk-list li.hit b:before{content:none}.jp-sk-pick{padding:10px 10px}.jp-sk-dates label{flex:1 1 120px}.jp-sk-dates input{width:100%;box-sizing:border-box;padding:7px 6px}}
"""

PICK = ('<div class="jp-sk-pick"><b class="jp-sk-q">Where will they be blooming on my dates?</b>'
               '<div class="jp-sk-pre" role="group" aria-label="Quick picks">'
               '<button type="button" data-d="2027-03-24_2027-03-31">Late March</button>'
               '<button type="button" data-d="2027-04-01_2027-04-10">Early April</button>'
               '<button type="button" data-d="2027-04-11_2027-04-20">Mid-April</button>'
               '<button type="button" data-d="2027-04-29_2027-05-05">Golden Week</button></div>'
               '<div class="jp-sk-dates"><label>From<input type="date" id="skFrom" min="2027-03-01" max="2027-05-31"></label>'
               '<label>To<input type="date" id="skTo" min="2027-03-01" max="2027-05-31"></label>'
               '<button type="button" class="jp-sk-clear" id="skClear" hidden>Clear</button></div>'
               '<p class="jp-sk-res" id="skRes" aria-live="polite">Pick your dates to see which cities usually bloom while you are there.</p></div>')
JS = r"""<script>(function(){
var box=document.querySelector('.jp-sk');if(!box)return;
var t0=new Date(box.getAttribute('data-t0')+'T00:00:00'),span=+box.getAttribute('data-span'),F=document.getElementById('skFrom'),T=document.getElementById('skTo'),R=document.getElementById('skRes'),C=document.getElementById('skClear');
var rows=[].slice.call(box.querySelectorAll('.jp-sk-list li')),M=['January','February','March','April','May','June'];
function d(s){return new Date(s+'T00:00:00');}
function nice(s){var x=d(s);return x.getDate()+' '+M[x.getMonth()];}
function pos(x){return Math.max(0,Math.min(100,100*(x-t0)/864e5/span));}
function list(a){return a.length<2?a.join(''):a.slice(0,-1).join(', ')+' and '+a[a.length-1];}
function esc(t){return String(t).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
var sent='';
function url(v){try{var q=new URLSearchParams(location.search);if(v)q.set('sk',v);else q.delete('sk');var s=q.toString();history.replaceState(null,'',location.pathname+(s?'?'+s:'')+'#__HASH__');}catch(e){}}
function run(user){
  var a=F.value,b=T.value;
  rows.forEach(function(li){li.classList.remove('hit','miss');var y=li.querySelector('.jp-sk-you');if(y)y.remove();});
  box.classList.remove('picked');C.hidden=!(a||b);
  if(!a||!b){R.textContent='Pick your dates to see which cities usually bloom while you are there.';return;}
  if(b<a){var t=a;a=b;b=t;F.value=a;T.value=b;}
  var A=d(a),B=d(b),hit=[],near=[];
  rows.forEach(function(li){var f=d(li.getAttribute('data-f')),u=d(li.getAttribute('data-u')),ok=f<=B&&u>=A;
    li.classList.add(ok?'hit':'miss');if(ok)hit.push(li.getAttribute('data-n'));else if(u<A&&(A-u)<=7*864e5)near.push([li.getAttribute('data-n'),li.getAttribute('data-u')]);
    var y=document.createElement('i');y.className='jp-sk-you';var l=pos(A),r=pos(new Date(+B+864e5));y.style.left=l+'%';y.style.width=Math.max(r-l,1)+'%';li.querySelector('.jp-sk-track').appendChild(y);});
  box.classList.add('picked');
  var when=nice(a)+' to '+nice(b),msg;
  if(hit.length)msg='<strong>On '+esc(when)+', the blossoms usually bloom in '+esc(list(hit))+'.</strong>';
  else if(B<d(rows[0].getAttribute('data-f')))msg='<strong>'+esc(when)+' is usually before the blossoms open, even in Fukuoka (around 22 March).</strong> Okinawa&rsquo;s blossoms come in January.';
  else msg='<strong>'+esc(when)+' is usually after full bloom in all 12 cities, even Sapporo (around 6 May).</strong>';
  if(near.length)msg+=' Full bloom usually comes just before your dates in '+esc(list(near.map(function(x){return x[0]+' (around '+nice(x[1])+')';})))+'.';
  R.innerHTML=msg+' <span>Usual dates (JMA&rsquo;s averages for 1991 to 2020): every year moves, and in 2026 they came up to 13 days early. JMA records first and full bloom only, not when the petals fall.</span>';
  url(a+'_'+b);
  if(user&&sent!==a+b){sent=a+b;try{if(window.gtag)gtag('event','sakura_dates',{event_category:'engagement',status:hit.length?'hit':'none',item:a+'_'+b,page_path:location.pathname});}catch(e){}}
}
F.addEventListener('change',function(){if(F.value&&!T.value)T.value=F.value;run(true);});T.addEventListener('change',function(){if(T.value&&!F.value)F.value=T.value;run(true);});
[].forEach.call(box.querySelectorAll('.jp-sk-pre button'),function(x){x.addEventListener('click',function(){var v=x.getAttribute('data-d').split('_');F.value=v[0];T.value=v[1];run(true);});});
C.addEventListener('click',function(){F.value='';T.value='';run(false);url('');});
try{var m=/[?&]sk=(2027-\d\d-\d\d)_(2027-\d\d-\d\d)/.exec(location.search);if(m){F.value=m[1];T.value=m[2];run(false);}}catch(e){}
})();</script>"""


def SCRIPT(hash_id):
    return JS.replace("__HASH__", hash_id)


def dm(mmdd):
    m, d = (int(x) for x in mmdd.split("-"))
    return "%d %s" % (d, ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun"][m])


def html(hash_id):
    """The tracker (date picker, 12 city rows, source line) and its script; the caller adds CSS and the heading."""
    d = json.load(open(DATA, encoding="utf-8"))
    t0 = datetime.date(2027, 3, 12)
    span = (datetime.date(2027, 5, 10) - t0).days

    def pos(mmdd):
        m, dd = (int(x) for x in mmdd.split("-"))
        return round(100.0 * (datetime.date(2027, m, dd) - t0).days / span, 2)
    rows = []
    for c in d["cities"]:
        a, b = pos(c["normal_first"]), pos(c["normal_full"])
        mark = ""
        if c["first_2027"]:
            mark += '<i class="jp-sk-now" style="left:%s%%" title="2027 first bloom"></i>' % pos(c["first_2027"])
        if c["full_2027"]:
            status = "Full bloom " + dm(c["full_2027"])
            cls = " full"
        elif c["first_2027"]:
            status = "Open " + dm(c["first_2027"])
            cls = " open"
        else:
            status, cls = "Not yet", ""
        rows.append('<li data-f="2027-%s" data-u="2027-%s" data-n="%s"><b>%s</b><span class="jp-sk-track" aria-hidden="true"><i class="jp-sk-bar" style="left:%s%%;width:%s%%"></i>'
                    '<i class="jp-sk-26" style="left:%s%%"></i>%s</span><span class="jp-sk-st%s">%s</span>'
                    '<span class="jp-sk-sr">Usually opens %s, full bloom %s; in 2026 it opened %s.</span></li>'
                    % (c["normal_first"], c["normal_full"], c["name"], c["name"], a, max(b - a, 1.2), pos(c["first_2026"]), mark, cls, status,
                       dm(c["normal_first"]), dm(c["normal_full"]), dm(c["first_2026"])))
    ticks = "".join('<span style="left:%s%%">%s</span>' % (pos(m), lab) for m, lab in
                    (("03-15", "15 Mar"), ("04-01", "1 Apr"), ("04-15", "15 Apr"), ("05-01", "1 May")))
    reported = sum(1 for c in d["cities"] if c["first_2027"])
    chk = datetime.date.fromisoformat(d["checked"])
    chk = "%d %s %d" % (chk.day, chk.strftime("%B"), chk.year)
    now = ("No city has reported its 2027 bloom yet" if not reported else
           "%d of %d cities have reported their 2027 bloom" % (reported, len(d["cities"])))
    return ('<div class="jp-sk" data-t0="2027-03-12" data-span="%d">' % span + PICK + '<div class="jp-sk-head"><span>' + now + ' <small>(JMA, checked ' + chk + ')</small></span>'
            '<span class="jp-sk-key"><i class="jp-sk-bar"></i> usual first to full bloom <i class="jp-sk-26"></i> 2026 first bloom</span></div>'
            '<div class="jp-sk-ticks" aria-hidden="true">' + ticks + '</div><ul class="jp-sk-list">' + "".join(rows) + '</ul>'
            '<p class="jp-sk-src">Source: Japan Meteorological Agency (averages for 1991 to 2020, 2026 dates, and 2027 reports). First bloom: five or six flowers open on the sample tree; full bloom: about 80% of the buds open. South to north; Okinawa&rsquo;s blossoms come in January.</p></div>')
