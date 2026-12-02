#!/usr/bin/env python3
"""
w127: tours at the end of three sights sections of the Nagoya Station guide (owner, 2 Dec 2026: "don't we have
affiliate links?", then "we dont have GYG widgets here?"). Each is a small GetYourGuide widget (the page's own tours-box
script and CSS, from w123) for what the section names, with a "See more" search link under it; our own words,
"(partner link)" (D47), partner_id D7IXONS, cmp ps-nagoya-station-guide-<section>, rel="nofollow noopener sponsored".
The owner checked the searches on 2 Dec 2026: Ghibli Park has one matching result (the second is Shirakawa-go), so its
widget shows one item; LEGOLAND and the Toyota museum show two (one on phones); the aquarium search found only an
unrelated private tour, so the aquarium has no tours-partner row (an older one is removed); it has a row to the second
tours partner instead (viator-nagoya-aquarium, D63).

  section (ends before)          placement                  search                       items (wide/phone)
  ghibli   (<h2 id="legoland">)  gyg-nagoya-ghibli          ghibli park                  1/1
  legoland (<h2 id="aquarium">)  gyg-nagoya-legoland        legoland japan               2/1
  toyota   (<h2 id="castle">)    gyg-nagoya-toyota          toyota museum nagoya         2/1

Idempotent (exact block present: nothing to do; an older row or widget with the same placement is replaced) and
asserting (aborts without writing if an anchor is not found exactly once). Run after w126, before w97 and w72:
    python3 tools/w127_nagoya_section_rows.py
"""
import html
import os
import re
import sys
from urllib.parse import quote

PATH = os.path.join(os.getcwd(), "public", "blog", "nagoya-station-guide.html")
# key, anchor, heading, blurb, search, "see more" text, items wide, items on phones
ROWS = [
    ("ghibli", '<h2 id="legoland">', "Going to Ghibli Park?",
     "A visit with entry help, as listed by our partner. Check what is included before you book.",
     "ghibli park", "See Ghibli Park tours", 1, 1),
    ("legoland", '<h2 id="aquarium">', "Going to LEGOLAND Japan?",
     "Tickets and visits, as listed by our partner. Check what is included before you book.",
     "legoland japan", "See more LEGOLAND Japan tickets", 2, 1),
    ("toyota", '<h2 id="castle">', "Into cars?",
     "Toyota museum tours, as listed by our partner. Check what is included, and the meeting point, before you book.",
     "toyota museum nagoya", "See more Toyota museum tours", 2, 1),
]
DROP = ["gyg-nagoya-aquarium"]   # the aquarium search found nothing that matches (owner, 2 Dec 2026)
# the aquarium: a row to the second tours partner instead (owner, 2 Dec 2026: "add viator to the nagoya aquarium
# section"; D63): a search for the aquarium, 4.5 stars and up, campaign tag = page and section
VIATOR_AQ = ("viator-nagoya-aquarium", '<h2 id="toyota">', "Going to the aquarium?", "Nagoya aquarium tickets and tours",
             "https://www.viator.com/searchResults/all?text=nagoya%20aquarium&rating=4.5&pid=P00334585&mcid=42383&medium=link"
             "&campaign=nagoya-station-guide-aquarium")


def viator_row():
    pid, anchor, title, label, url = VIATOR_AQ
    return pid, anchor, ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
                         '<strong style="color:#0f0f23;">%s</strong> (partner link): <a href="%s" target="_blank" '
                         'rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a></p>') % (
        pid, html.escape(title), html.escape(url), html.escape(label))

TPL = """<div class="ps-gyg ps-gyg-sec" data-ps-placement="__PID__">
<strong class="ps-gyg-h">__HEAD__</strong>
<p class="ps-gyg-s">__BLURB__</p>
<div class="ps-gyg-w"><div class="ps-gyg-slot" data-gyg-href="https://widget.getyourguide.com/default/activities.frame" data-gyg-locale-code="en-US" data-gyg-number-of-items="__WIDE__" data-gyg-partner-id="D7IXONS"></div></div>
<p class="ps-gyg-s" style="margin:8px 0 0;"><a href="__SEARCH__" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">__MORE__</a> (partner link)</p>
<script>
(function(){
var root=document.currentScript.parentNode;
var q='__Q__',cmp='__CMP__';
var slot=root.querySelector('.ps-gyg-slot'),phone=window.matchMedia('(max-width:600px)'),started=false;
function render(){
slot.setAttribute('data-gyg-widget','activities');
slot.setAttribute('data-gyg-number-of-items',phone.matches?'__PHONE__':'__WIDE__');
slot.setAttribute('data-gyg-q',q);
slot.setAttribute('data-gyg-cmp',cmp);
var t=0;(function go(){if(window.GYG&&window.GYG.refresh){window.GYG.refresh()}else if(t++<50){setTimeout(go,200)}})();}
function start(){if(started)return;started=true;render();var n=0;(function watch(){if(slot.querySelector('iframe'))return;if(++n>15){root.style.display='none';return}setTimeout(watch,1000)})()}
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(e){if(e[0].isIntersecting){io.disconnect();start()}},{rootMargin:'400px 0px'});io.observe(root)}else{start()}
if(phone.addEventListener){phone.addEventListener('change',function(){if(started)render()})}
})();
</script>
</div>"""
# one item on a phone is about half the two-item height the page's own box reserves
SEC_CSS = '<style id="ps-gyg-sec-css">@media(max-width:600px){.ps-gyg-sec .ps-gyg-w{min-height:400px}}</style>'


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


def block(key, head, blurb, q, more, wide, ph):
    pid = "gyg-nagoya-" + key
    cmp = "ps-nagoya-station-guide-" + key
    search = "https://www.getyourguide.com/s/?q=%s&partner_id=D7IXONS&cmp=%s" % (quote(q), cmp)
    return pid, (TPL.replace("__PID__", pid).replace("__HEAD__", html.escape(head)).replace("__BLURB__", html.escape(blurb))
                 .replace("__SEARCH__", html.escape(search)).replace("__MORE__", html.escape(more))
                 .replace("__Q__", q).replace("__CMP__", cmp).replace("__WIDE__", str(wide)).replace("__PHONE__", str(ph)))


def remove(s, pid):
    s = re.sub(r'<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s"[^>]*>.*?</p>\n*' % re.escape(pid), "", s, flags=re.S)
    m = re.search(r'<div class="ps-gyg ps-gyg-sec" data-ps-placement="%s">' % re.escape(pid), s)
    if m:
        e = s.index("</script>\n</div>", m.end()) + len("</script>\n</div>")
        s = s[:m.start()] + s[e:].lstrip("\n")
    return s


s = open(PATH, encoding="utf-8").read()
orig = s
if "closest('[data-ps-placement]')" not in s:
    die("GA4 placement script missing")
if "pa.umd.production.min.js" not in s or ".ps-gyg-w{" not in s:
    die("the page's tours widget script or CSS is missing (w123)")
for pid in DROP:
    s = remove(s, pid)
for key, anchor, head, blurb, q, more, wide, ph in ROWS:
    pid, b = block(key, head, blurb, q, more, wide, ph)
    if b in s:
        continue
    s = remove(s, pid)
    if s.count(anchor) != 1:
        die("anchor %r found %d times" % (anchor, s.count(anchor)))
    s = s.replace(anchor, b + "\n\n" + anchor, 1)
pid, anchor, vrow = viator_row()
if vrow not in s:
    s = re.sub(r'<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s"[^>]*>.*?</p>\n*' % re.escape(pid), "", s, flags=re.S)
    if s.count(anchor) != 1:
        die("anchor %r found %d times" % (anchor, s.count(anchor)))
    s = s.replace(anchor, vrow + "\n\n" + anchor, 1)
if SEC_CSS not in s:
    s = re.sub(r'<style id="ps-gyg-sec-css">.*?</style>\n?', "", s)
    if s.count("</head>") != 1:
        die("</head> not found once")
    s = s.replace("</head>", SEC_CSS + "\n</head>", 1)
for pid in DROP:
    if pid in s:
        die(pid + " still on the page")
if s != orig:
    open(PATH, "w", encoding="utf-8").write(s)
    print("w127 done. widgets written")
else:
    print("w127 done. nothing to do (already applied)")
