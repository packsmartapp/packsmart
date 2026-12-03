#!/usr/bin/env python3
"""
w132: SafetyWing's own product wording, from its ambassador kit, in our SafetyWing boxes (owner, 3 Dec 2026, after the
partner said monthly renewals count as conversions). Wording only from the kit document "SafetyWing product
descriptions" (Ebonie's "SafetyWing Visuals" folder), quoted as written, per the Ambassador Agreement (no advice, no
comparison of our own):

  - the travel medical insurance box (w64), after "Trusted by 1M+ travelers. Coverage from around $2 per day.":
    the Essential short caption's last line, "Flexible plans: buy anytime, cancel anytime, and auto-extend every 4 weeks."
  - the "Staying abroad longer?" Complete card (w50), after its description: the Complete long caption's sentence
    "You can use it as your primary health insurance wherever you live, work, or travel in 175+ countries."

Every page under public/ that has either text. Idempotent (marker class ps-sw-kit / the sentence already present) and
asserting (aborts without writing if a page has the anchor more than once). Run after w89, before w65:
    python3 tools/w132_safetywing_kit_wording.py
"""
import glob
import os
import sys

ROOT = os.getcwd()
ESS_ANCHOR = "Trusted by 1M+ travelers. Coverage from around $2 per day.</p>"
ESS_ADD = ('<p class="ps-sw-kit" style="color:#6C757D;font-size:0.85rem;margin:0 0 6px;">'
           "Flexible plans: buy anytime, cancel anytime, and auto-extend every 4 weeks.</p>")
COMP_ANCHOR = "and does not cover pre-existing conditions."
COMP_ADD = " You can use it as your primary health insurance wherever you live, work, or travel in 175+ countries."


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


out = {}
n_ess = n_comp = 0
for path in sorted(glob.glob(os.path.join(ROOT, "public", "**", "*.html"), recursive=True)):
    s = open(path, encoding="utf-8").read()
    o = s
    if ESS_ANCHOR in s:
        if s.count(ESS_ANCHOR) != 1:
            die("%s: the insurance box line found %d times" % (path, s.count(ESS_ANCHOR)))
        if ESS_ADD not in s:
            s = s.replace(ESS_ANCHOR, ESS_ANCHOR + ESS_ADD, 1)
        n_ess += 1
    if COMP_ANCHOR in s:
        if s.count(COMP_ANCHOR) != 1:
            die("%s: the Complete card line found %d times" % (path, s.count(COMP_ANCHOR)))
        if COMP_ANCHOR + COMP_ADD not in s:
            s = s.replace(COMP_ANCHOR, COMP_ANCHOR + COMP_ADD, 1)
        n_comp += 1
    if s != o:
        out[path] = s
if not n_ess or not n_comp:
    die("no SafetyWing boxes found (insurance boxes %d, Complete cards %d)" % (n_ess, n_comp))
for p, s in out.items():
    open(p, "w", encoding="utf-8").write(s)
print("w132 done. %d insurance boxes, %d Complete cards; %d file(s) written" % (n_ess, n_comp, len(out)))
