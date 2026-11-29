#!/usr/bin/env python3
"""
w88: SafetyWing's Audience Reward Code in the SafetyWing box on every page that has it (29 Nov 2026, owner).

SafetyWing asks ambassadors to use their Audience Reward Code as the call to action. What it gives, in SafetyWing's
own words (dashboard note, 29 Nov 2026): 8 weeks of free Electronics Theft coverage, only on subscription-based
28-day or annual Nomad Essential plans; only for people who have never had a SafetyWing account; the reader clicks
the pink camera on the Nomad Insurance page and enters the code before creating an account. After 8 weeks the
add-on auto-renews as a normal paid add-on; on annual plans the cost of 2 months of it is deducted from the total.
The renewal is stated on the page so nobody is surprised by the charge. A referral that uses the code is
credited to us even when the reader did not click our link. The code is meant to be shared, so it is not a secret.

What it does: inside the w64 SafetyWing box (marker "<!-- SAFETYWING INSURANCE WIDGET -->"), just after the
"Get a Quote" button, it inserts one reward line with the code and a Copy button (GA4 event "sw_code_copy").
The line sits between <!-- ps-sw-code --> markers and is replaced as a whole, so re-running is safe.
CODE below is the one place the code is set; tools/w86_japan_budget.py and api/_offers.js carry the same code.

Run after w64:  python3 tools/w88_safetywing_reward_code.py
Stops without writing if a page has the SafetyWing box but not its quote button.
"""
import glob, os, re, sys

CODE = "PACKSMART26"
ROOT = os.getcwd()
MARK = "<!-- SAFETYWING INSURANCE WIDGET -->"
BLOCK = re.compile(r"\n<!-- ps-sw-code -->.*?<!-- /ps-sw-code -->", re.S)
BTN = re.compile(r'(<a href="https://(?:www\.)?safetywing\.com/nomad-insurance\?[^"]*"[^>]*>Get a Quote from SafetyWing (?:&rarr;|→)</a>)')

LINE = (
    '<!-- ps-sw-code -->'
    '<div class="ps-sw-code" style="margin:16px auto 0;max-width:560px;background:#fff;border:2px dashed #F49AB0;border-radius:14px;'
    'padding:12px 16px;text-align:left;display:flex;gap:12px;align-items:center;flex-wrap:wrap;">'
    '<div style="flex:1 1 260px;font-size:0.88rem;line-height:1.5;color:#495057;">'
    '<b style="color:#212529;">🎁 8 weeks of electronics theft cover, free.</b> Use reward code '
    '<b style="font-family:monospace;font-size:0.98rem;letter-spacing:0.04em;color:#E94560;">' + CODE + '</b> with a new Nomad Insurance '
    'Essential plan (paid every 28 days or yearly): on the Nomad Insurance page, tap a pink camera and enter the code before you create your account. '
    'Only for people who have never had a SafetyWing account. After the 8 weeks the add-on renews as a normal paid add-on '
    '(on annual plans, 2 months of it come off the total).</div>'
    '<button type="button" style="flex:0 0 auto;font:inherit;font-weight:700;font-size:0.85rem;background:#212529;color:#fff;border:0;'
    'border-radius:8px;padding:9px 14px;cursor:pointer;" '
    "onclick=\"var b=this;try{navigator.clipboard.writeText('" + CODE + "').then(function(){b.textContent='Copied ✓';"
    "setTimeout(function(){b.textContent='Copy code';},2000);});}catch(e){prompt('Copy this code:','" + CODE + "');}"
    "try{if(window.gtag)gtag('event','sw_code_copy',{event_category:'monetization',page_path:location.pathname});}catch(e){}\">"
    'Copy code</button></div>'
    '<!-- /ps-sw-code -->'
)

plans, problems, n = {}, [], 0
pages = sorted(glob.glob(os.path.join(ROOT, "public", "blog", "*.html")) + glob.glob(os.path.join(ROOT, "public", "*.html")))
for path in pages:
    s = open(path, encoding="utf-8").read()
    if MARK not in s:
        continue
    new = BLOCK.sub("", s)
    start = new.find(MARK)
    m = BTN.search(new, start)
    if not m or m.start() - start > 4000:
        problems.append(os.path.relpath(path, ROOT) + " (quote button not found in the SafetyWing box)")
        continue
    new = new[:m.end()] + "\n" + LINE + new[m.end():]
    n += 1
    if new != s:
        plans[path] = new
if problems:
    sys.exit("w88 aborted, nothing written: " + "; ".join(problems))
for path, s in plans.items():
    open(path, "w", encoding="utf-8").write(s)
print("w88 done. Reward code on %d page(s); %d file(s) changed." % (n, len(plans)))
