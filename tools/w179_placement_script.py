#!/usr/bin/env python3
"""w179: the GA4 placement script on every article with partner blocks (11 Dec 2026, B185, owner: "add the script").

CLAUDE.md: partner blocks carry data-ps-placement="<slug>" and need the GA4 placement script before </body>. About 24
articles had blocks but not the script, so GA4 never saw their affiliate_view (a block half on screen) or
affiliate_interact (first tap on a block, or focus moving into its widget's iframe). This adds the same script the
country guides carry, unchanged, just before </body> (before w174's table script when it is there).

Only public/blog/*.html: the Pocket Guides track with pgTrack, and the budget planner and the phrasebook have their own
events. Idempotent (marker: affiliate_view); fails if an article with blocks still lacks it, or has no GA4.
Run after any generator that adds a partner block, before w174:  python3 tools/w179_placement_script.py
"""
import glob
import os
import sys

ROOT = os.getcwd()
SCRIPT = """<script>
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
  window.addEventListener('blur',function(){setTimeout(function(){var a=document.activeElement;if(a&&a.tagName==='IFRAME')eng(a.closest('[data-ps-placement]'));},0);});
})();
</script>
"""

changed, bad = [], []
for fp in sorted(glob.glob(os.path.join(ROOT, "public", "blog", "*.html"))):
    s = open(fp, encoding="utf-8").read()
    if 'data-ps-placement="' not in s or "affiliate_view" in s:
        continue
    if "G-0C4Z7VVGPE" not in s:
        bad.append(os.path.basename(fp) + " (no GA4)")
        continue
    if s.count("</body>") != 1:
        bad.append(os.path.basename(fp) + " (</body> not found once)")
        continue
    at = s.find('<script id="ps-tscroll-js">')
    at = at if at >= 0 else s.index("</body>")
    s = s[:at] + SCRIPT + s[at:]
    open(fp, "w", encoding="utf-8").write(s)
    changed.append(os.path.basename(fp))

if bad:
    sys.exit("w179: not done: " + ", ".join(bad))
missing = [os.path.basename(f) for f in glob.glob(os.path.join(ROOT, "public", "blog", "*.html"))
           if 'data-ps-placement="' in open(f, encoding="utf-8").read()
           and "affiliate_view" not in open(f, encoding="utf-8").read()]
if missing:
    sys.exit("w179: still missing on " + ", ".join(missing))
print("w179 done. %d article(s) changed%s" % (len(changed), (": " + ", ".join(changed)) if changed else ""))
