#!/usr/bin/env python3
"""
w134: /japan-quiz, the answer page for the one-question quizzes in our emails (owner, 3 Dec 2026: "push the engagement
envelope"; option 3 of the email ideas). An email asks one question with three answer buttons; each button opens
/japan-quiz?q=<question>&a=<answer>&src=<email tag>, and the page shows the question, which answer the reader picked,
whether it is right, the explanation in the official source's words (named in plain text with its checked date, D59),
and three next steps: the guide the fact comes from, Fuku's Phrasebook and Ask Packy. Opened without ?a= the page is a
playable quiz (tap an answer). No partner links, no prices.

Facts only from docs/research/*-sources.md; each QUESTIONS entry names its note. GA4: quiz_answer {q, a, right, src}.
The head, top menu and footer come from public/about.html (already post-processed: w76 menu, w128 social row), with
this page's own title, description and canonical, and noindex (a thin page: it is for email readers, not search; not in
the sitemap). Idempotent (rebuilt whole) and asserting (aborts without writing if an About anchor is missing, or a
question has no right answer). Run after w129, before w55:
    python3 tools/w134_japan_quiz.py
"""
import html
import json
import os
import re
import sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
OUT = os.path.join(PUB, "japan-quiz.html")
URL = "https://www.packsmartapp.com/japan-quiz"

# key: {q, note, answers: [(key, text, right, explanation)], source, more: (href, label)}
QUESTIONS = {
    "nono": {
        "q": "Which one is a no-no at a Japanese meal?",
        "note": "docs/research/etiquette-sources.md (sections 3 and 4)",
        "answers": [
            ("a", "Slurping your noodles", False,
             "That one is fine. Japan&rsquo;s tourism organization says that at most shops people slurp their noodles: "
             "&ldquo;This is, in general, an accepted practice&rdquo;, but you don&rsquo;t have to slurp yourself."),
            ("b", "Eating a bento on the Shinkansen", False,
             "That one is fine. &ldquo;You can eat on long-distance trains such as the Shinkansen and limited express "
             "services&rdquo;. On local and subway trains, eating is generally considered impolite."),
            ("c", "Standing your chopsticks upright in your rice", True,
             "Right. Japan&rsquo;s tourism organization calls it one of &ldquo;the two biggest no-no&rsquo;s of chopstick "
             "use&rdquo;, together with passing food from chopsticks to chopsticks. When you put them down, use the "
             "chopstick rest."),
        ],
        "source": "Source: JNTO (Japan National Tourism Organization), food etiquette, manners and rail travel pages, "
                  "checked 2 December 2026.",
        "more": ("/blog/japan-etiquette", "Read our Japanese etiquette guide"),
        "lead": "Not quite. The no-no is: ",
    },
    "sumimasen": {
        "q": "&ldquo;Sumimasen&rdquo; is a handy Japanese word. What can it mean?",
        "note": "docs/research/etiquette-sources.md (section 1, Words)",
        "answers": [
            ("a", "Sorry", False, "That&rsquo;s one meaning, but not the only one."),
            ("b", "Excuse me", False, "That&rsquo;s one meaning, but not the only one."),
            ("c", "Thank you", False, "That&rsquo;s one meaning, but not the only one."),
            ("d", "All three", True,
             "Right. Japan&rsquo;s tourism organization says &ldquo;sumimasen&rdquo;, which usually means "
             "&lsquo;sorry&rsquo;, &ldquo;can also be used as &lsquo;excuse me&rsquo; and even &lsquo;thank you&rsquo; "
             "depending on the context&rdquo;. For a more direct thanks, use &ldquo;arigato gozaimasu&rdquo;."),
        ],
        "source": "Source: JNTO (Japan National Tourism Organization), manners pages, checked 2 December 2026.",
        "more": ("/blog/japan-etiquette", "Read our Japanese etiquette guide"),
        "lead": "Not quite. The answer is: ",
    },
    "pour": {
        "q": "Dinner with Japanese friends, and your glass is empty. What&rsquo;s the polite move?",
        "note": "docs/research/etiquette-sources.md (section 4, Pouring)",
        "answers": [
            ("a", "Top up your own glass", False,
             "That&rsquo;s not the done thing at a Japanese table."),
            ("b", "Pour for the others, and let them pour for you", True,
             "Right. &ldquo;Pour for others but don&rsquo;t pour for yourself&mdash;let someone else do it for you.&rdquo; "
             "When someone fills your glass, &ldquo;hold and slightly tilt your glass&rdquo;."),
            ("c", "Leave it empty so nobody fills it", False,
             "It works the other way round: &ldquo;An empty glass is a glass that needs refilling, so if you&rsquo;re "
             "not looking for refills, just leave your glass full.&rdquo;"),
        ],
        "source": "Source: JNTO (Japan National Tourism Organization), food etiquette page, checked 2 December 2026.",
        "more": ("/blog/japan-etiquette", "Read our Japanese etiquette guide"),
        "lead": "Not quite. The polite move: ",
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

TITLE = "Japan Quiz: How Well Do You Know Japan? | PackSmart"
DESC = "A quick Japan travel quiz from Packy and Fuku, with the answer in the official source's own words."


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
<div class="qz-k"><img src="/images/email/packy-112.png" alt="" width="44" height="44"><div><b>Packy&rsquo;s Japan quiz</b><small>with Fuku, from PackSmart</small></div></div>
<div class="qz-card"><h1 id="qzq"></h1><div id="qza"></div><div class="qz-x" id="qzx" aria-live="polite"><p class="v" id="qzv"></p><p id="qzt"></p><p class="s" id="qzs"></p></div></div>
<section class="qz-n"><h2>Keep going</h2>
<a id="qzm" href="#"></a>
<a href="/japan-phrasebook?src=quiz">Learn a few words with Fuku&rsquo;s Phrasebook</a>
<a class="p" href="/japan?src=quiz#ask">&#128172; Have a question about your travel? Ask Packy</a></section>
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
print("w134 done. /japan-quiz with %d question(s)%s" % (len(QUESTIONS), "" if page == old else " (written)"))
