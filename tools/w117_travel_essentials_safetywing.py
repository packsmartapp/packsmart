#!/usr/bin/env python3
"""
w117: a SafetyWing card on Travel Essentials (owner, 2 Dec 2026). SafetyWing's ambassador manager suggested a resources
page with the partners on it, linked from the menu; Travel Essentials is that page (in the top menu on every page) and
had no SafetyWing card. One card in "Before you fly", right after our Travel Insurance Guide card, in the page's own
card style: our Japan travel medical insurance guide first, the quote links second.

Wording follows the Ambassador Agreement (clauses 2.9, 3.3, 3.5): only what SafetyWing and JNTO themselves state, the
same sentences as w106's line and w90's article ("travel medical insurance"; SafetyWing says you can buy it after you've
left home; Essential for trips, Complete as full health insurance for people living abroad), no advice, no comparison,
no "best" or "recommended". Links use the owner's campaign ari---website---travel-essentials---dec-2026 (Essential and
Complete), rel="nofollow noopener sponsored", labelled "(partner link)", placement sw-travel-essentials.

The page had no placement view script, so w117 also adds the same affiliate_view / affiliate_interact script the
articles carry, once, before </body> (marker ps-placement-js).

Idempotent (markers sw-travel-essentials and ps-placement-js); asserting: aborts without writing if an anchor is missing.
Run after w59 (the page's cards):  python3 tools/w117_travel_essentials_safetywing.py
"""
import os
import sys

ROOT = os.getcwd()
PAGE = os.path.join(ROOT, "public", "travel-essentials.html")
PID = "sw-travel-essentials"
CAMP = "ari---website---travel-essentials---dec-2026"
ESSENTIAL = ("https://safetywing.com/nomad-insurance?referenceID=26492686&amp;campaign=%s&amp;utm_campaign=%s"
             "&amp;utm_source=26492686&amp;utm_medium=Ambassador") % (CAMP, CAMP)
COMPLETE = ("https://explore.safetywing.com/nomad-insurance-complete?selectedPlan=NOMAD_INSURANCE_COMPLETE&amp;referenceID=26492686"
            "&amp;campaign=%s&amp;utm_campaign=%s&amp;utm_source=26492686&amp;utm_medium=Ambassador") % (CAMP, CAMP)
REL = 'target="_blank" rel="nofollow noopener sponsored"'

CARD = ('''        <div class="blog-card sw-te" data-ps-placement="%s">
            <div class="sw-te-top" aria-hidden="true"><span>&#128737;&#65039;</span><b>Travel medical insurance</b></div>
            <div class="blog-card-body">
                <span class="tag">Insurance</span>
                <h2>SafetyWing travel medical insurance</h2>
                <p>As a visitor to Japan you pay for medical treatment yourself (JNTO). SafetyWing describes Essential as its plan for trips, and says you can buy it after you&rsquo;ve left home. Complete is its full health insurance for people living abroad.</p>
                <p class="sw-te-links"><a href="/blog/japan-travel-medical-insurance?src=travel_essentials">Read our guide first &rarr;</a></p>
                <p class="sw-te-links"><a href="%s" %s>Get a quote: Essential</a> &middot; <a href="%s" %s>Complete</a> (partner links)</p>
            </div>
        </div>
''') % (PID, ESSENTIAL, REL, COMPLETE, REL)
CSS = ('<style id="sw-te-css">.sw-te-top{height:120px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;'
       'background:linear-gradient(135deg,#F0FAF7 0%,#E8F8F5 100%);border-bottom:1px solid #C8E6DC;color:#0f0f23}'
       '.sw-te-top span{font-size:2.2rem;line-height:1}.sw-te-top b{font-size:1rem}'
       '.sw-te-links{margin:8px 0 0}.sw-te-links a{color:#0a8f78;font-weight:700;text-decoration:underline}</style>\n')
PLACEMENT_JS = """<!-- ps-placement-js -->
<script>
(function(){
  if(!('IntersectionObserver' in window)||typeof gtag!=='function')return;
  document.querySelectorAll('[data-ps-placement]').forEach(function(el){
    var io=new IntersectionObserver(function(entries){
      entries.forEach(function(en){
        if(en.isIntersecting){
          gtag('event','affiliate_view',{event_category:'monetization',placement:el.getAttribute('data-ps-placement'),page_path:window.location.pathname});
          io.disconnect();
        }
      });
    },{threshold:0.5});
    io.observe(el);
  });
  var seen={};
  function eng(el){var id=el&&el.getAttribute('data-ps-placement');if(!id||seen[id])return;seen[id]=1;gtag('event','affiliate_interact',{event_category:'monetization',placement:id,page_path:window.location.pathname});}
  document.addEventListener('pointerdown',function(e){eng(e.target.closest&&e.target.closest('[data-ps-placement]'));},true);
})();
</script>
"""
ANCHOR = '<a href="/blog/travel-insurance-guide" class="blog-card">'


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


s = open(PAGE, encoding="utf-8").read()
orig = s
if ('data-ps-placement="%s"' % PID) not in s:
    if s.count(ANCHOR) != 1:
        die("the Travel Insurance Guide card was not found once")
    i = s.index(ANCHOR)
    j = s.index("</a>", i) + len("</a>\n")
    s = s[:j] + CARD + s[j:]
if 'id="sw-te-css"' not in s:
    if s.count("</head>") != 1:
        die("</head> not found once")
    s = s.replace("</head>", CSS + "</head>", 1)
if "<!-- ps-placement-js -->" not in s:
    if s.count("</body>") != 1:
        die("</body> not found once")
    s = s.replace("</body>", PLACEMENT_JS + "</body>", 1)
if s != orig:
    open(PAGE, "w", encoding="utf-8").write(s)
    print("w117 done. travel-essentials.html: SafetyWing card added.")
else:
    print("w117 done. nothing to do (already applied)")
