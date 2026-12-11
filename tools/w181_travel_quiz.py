#!/usr/bin/env python3
"""
w181: /travel-quiz, the answer page for the one-question quiz in the trip planner's reminder emails (B186, 11 Dec 2026,
owner: "nice and light" for the 5-days-before email). Built like w134's /japan-quiz, but for any trip: a button in the
email opens /travel-quiz?q=<question>&a=<answer>&src=<email tag>; the page shows which answer the reader picked,
whether it is right, the explanation in the official source's words (named in plain text with its checked date, D59),
and three next steps: the trip checklist, the winter packing list and the planner. Opened without ?a= it is a playable
quiz. No partner links, no prices. Facts only from docs/research/travel-quiz-sources.md. GA4: quiz_answer
{q, a, right, src, from}. Head, menu and footer from public/about.html; noindex, not in the sitemap
(like /japan-quiz). Idempotent and asserting, like w134. Run after w134:
    python3 tools/w181_travel_quiz.py
"""
import html
import json
import os
import re
import sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
OUT = os.path.join(PUB, "travel-quiz.html")
URL = "https://www.packsmartapp.com/travel-quiz"

# key: {q, note, answers: [(key, text, right, explanation)], source, more: (href, label)}
QUESTIONS = {
    "powerbank": {
        "q": "Where does your power bank go when you fly?",
        "note": "docs/research/travel-quiz-sources.md (section 1)",
        "answers": [
            ("a", "In my carry-on", True,
             "Right. The FAA&rsquo;s rule: &ldquo;Spare (uninstalled) lithium ion and lithium metal batteries, including "
             "power banks and cell phone battery charging cases, must be carried in carry-on baggage only.&rdquo; If your "
             "cabin bag gets checked at the gate, take the power bank out and keep it with you."),
            ("b", "In my checked bag", False,
             "That&rsquo;s the one place it can&rsquo;t go."),
            ("c", "Either is fine", False,
             "Not for power banks."),
        ],
        "source": "Source: FAA (US Federal Aviation Administration), PackSafe page on lithium batteries, checked "
                  "11 December 2026. Many airlines set stricter limits on how many you can carry, so check yours.",
        "more": ("/blog/international-travel-checklist", "Open the full trip checklist"),
        "lead": "Not quite. The right answer: ",
    },
}


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


for k, q in QUESTIONS.items():
    if sum(1 for a in q["answers"] if a[2]) != 1:
        die("question %s needs exactly one right answer" % k)
    if not os.path.isfile(os.path.join(PUB, q["more"][0].lstrip("/") + ".html")):
        die("question %s: its guide %s does not exist" % (k, q["more"][0]))

about = open(os.path.join(PUB, "about.html"), encoding="utf-8").read()
i_hero = about.find("<!-- HERO -->")
i_foot = about.find('<footer class="footer">')
if i_hero < 0 or i_foot < 0 or i_foot < i_hero:
    die("about.html: the HERO comment or the footer was not found")
head, tail = about[:i_hero], about[i_foot:]

TITLE = "Travel Quiz: A Quick One Before You Fly | PackSmart"
DESC = "A quick travel quiz from Packy, with the answer in the official source's own words."


def swap(s, rx, new, what):
    s2, n = re.subn(rx, lambda m: new, s, count=1)
    if n != 1:
        die("about.html head: %s not found" % what)
    return s2


head = swap(head, r"<title>[^<]*</title>", "<title>%s</title>" % html.escape(TITLE, quote=False), "title")
head = swap(head, r'<meta name="description" content="[^"]*">',
            '<meta name="description" content="%s">\n    <meta name="robots" content="noindex">' % html.escape(DESC), "description")
head = swap(head, r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % URL, "canonical")
head = swap(head, r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % html.escape(TITLE), "og:title")
head = swap(head, r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % html.escape(DESC), "og:description")
head = swap(head, r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % URL, "og:url")
head = swap(head, r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % html.escape(TITLE), "twitter:title")
head = swap(head, r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % html.escape(DESC), "twitter:description")
head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", head, flags=re.S)

CSS = """<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet">
<style id="quiz-css">
.qz{max-width:620px;margin:0 auto;padding:7.5rem 1rem 3rem;font-family:'DM Sans',sans-serif;color:#2b3242}
.qz-k{display:flex;align-items:center;gap:10px;margin:0 0 12px}.qz-k img{width:44px;height:44px;border-radius:12px}
.qz-k b{display:block;color:#0f0f23}.qz-k small{color:#5a6378}
.qz-card{background:#fff;border:2px solid #1e2433;border-radius:22px;padding:22px 18px;box-shadow:0 4px 0 #1e2433}
.qz h1{font-size:clamp(1.4rem,5vw,1.9rem);line-height:1.25;color:#0f0f23;margin:0 0 16px}
.qz-a{display:block;width:100%;text-align:left;font:inherit;font-size:1.05rem;font-weight:700;color:#0f0f23;background:#f4faf8;
 border:2px solid #d9e2e8;border-radius:16px;padding:14px 16px;margin:0 0 10px;cursor:pointer}
.qz-a:hover,.qz-a:focus-visible{border-color:#00C9A7}
.qz-a.ok{background:#e6faf5;border-color:#00C9A7}.qz-a.no{background:#fff1f4;border-color:#E94560}
.qz-a .m{float:right;font-weight:700}.qz-a[disabled]{cursor:default;opacity:1}
.qz-x{display:none;margin:14px 0 0;padding:14px 16px;border-radius:14px;background:#fff8e6;border:2px solid #facc15;line-height:1.6}
.qz-x.on{display:block}.qz-x .v{font-weight:700;font-size:1.1rem;color:#0f0f23;margin:0 0 4px}
.qz-x .s{font-size:.82rem;color:#5a6378;margin:8px 0 0}
.qz-n{margin:22px 0 0}.qz-n h2{font-size:1.05rem;color:#0f0f23;margin:0 0 10px}
.qz-n a{display:block;text-decoration:none;font-weight:700;color:#0f0f23;background:#fff;border:2px solid #e3e8ec;border-radius:14px;
 padding:13px 16px;margin:0 0 8px}.qz-n a:hover,.qz-n a:focus-visible{border-color:#00C9A7}
.qz-n a.p{background:#E94560;border-color:#E94560;color:#fff;text-align:center}
</style>
"""
if head.count("</head>") != 1:
    die("about.html head: </head> not found once")
head = head.replace("</head>", CSS + "</head>", 1)

data = {k: {"q": q["q"], "a": [[a[0], a[1], a[2], a[3]] for a in q["answers"]], "s": q["source"], "m": list(q["more"]), "l": q["lead"]}
        for k, q in QUESTIONS.items()}
first = next(iter(QUESTIONS))
body = """<main class="qz">
<div class="qz-k"><img src="/images/email/packy-112.png" alt="" width="44" height="44"><div><b>Packy&rsquo;s travel quiz</b><small>your travel buddy at PackSmart</small></div></div>
<div class="qz-card"><h1 id="qzq"></h1><div id="qza"></div><div class="qz-x" id="qzx" aria-live="polite"><p class="v" id="qzv"></p><p id="qzt"></p><p class="s" id="qzs"></p></div></div>
<section class="qz-n"><h2>Keep going</h2>
<a id="qzm" href="#"></a>
<a href="/blog/winter-travel-packing-list?src=quiz">Build your winter packing list</a>
<a class="p" href="/?src=quiz#plan">&#9992;&#65039; Plan another trip</a></section>
</main>
<script>
(function(){var Q=%s,P=new URLSearchParams(location.search),k=Q[P.get('q')]?P.get('q'):%s,q=Q[k],src=(P.get('src')||'site').replace(/[^a-z0-9_-]/gi,'').slice(0,40);
function $(i){return document.getElementById(i);}
$('qzq').innerHTML=q.q;$('qzm').innerHTML=q.m[1];$('qzm').href=q.m[0]+'?src=quiz';
var box=$('qza');q.a.forEach(function(a){var b=document.createElement('button');b.type='button';b.className='qz-a';b.setAttribute('data-a',a[0]);b.innerHTML=a[1];box.appendChild(b);});
function pick(key,fromEmail){var hit=null;[].forEach.call(box.children,function(b){var a=q.a.filter(function(x){return x[0]===b.getAttribute('data-a');})[0];b.disabled=true;
  if(a[2]){b.classList.add('ok');b.insertAdjacentHTML('beforeend','<span class="m">&#10003;</span>');}
  if(a[0]===key){hit=a;if(!a[2]){b.classList.add('no');b.insertAdjacentHTML('beforeend','<span class="m">&#10007;</span>');}}});
 if(!hit)return;var right=q.a.filter(function(x){return x[2];})[0];
 $('qzv').innerHTML=hit[2]?'You got it! &#127881;':q.l+right[1].charAt(0).toLowerCase()+right[1].slice(1)+'.';
 $('qzt').innerHTML=hit[2]?hit[3]:hit[3]+' '+right[3].replace(/^Right\\. /,'');$('qzs').innerHTML=q.s;$('qzx').classList.add('on');
 try{if(typeof gtag==='function')gtag('event','quiz_answer',{q:k,a:key,right:hit[2]?'yes':'no',src:src,from:fromEmail?'email':'page'});}catch(e){}}
box.addEventListener('click',function(e){var b=e.target.closest('.qz-a');if(b&&!b.disabled)pick(b.getAttribute('data-a'),false);});
var a=P.get('a');if(a&&q.a.some(function(x){return x[0]===a;}))pick(a,true);})();
</script>

""" % (json.dumps(data), json.dumps(first))

page = head + body + tail
txt = re.sub(r"<[^>]+>", " ", body)
if re.search(r"\b(free|install)\b", txt, re.I):
    die("house wording: 'free' or 'install' in the page text")
old = open(OUT, encoding="utf-8").read() if os.path.isfile(OUT) else ""
if page != old:
    open(OUT, "w", encoding="utf-8").write(page)
print("w181 done. /travel-quiz with %d question(s)%s" % (len(QUESTIONS), "" if page == old else " (written)"))
