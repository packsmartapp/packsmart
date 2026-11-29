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
price calculator (inside its wrapper, so on wide Japan pages it sits under the calculator in the right column), it inserts one reward line with the code and a Copy button (GA4 event "sw_code_copy").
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
WID = re.compile(r'(<div class="safetywing-price-widget"[^>]*></div>)')
BTN = re.compile(r'(<a href="https://(?:www\.)?safetywing\.com/nomad-insurance\?[^"]*"[^>]*>Get a Quote from SafetyWing (?:&rarr;|→)</a>)')

LINE = (
    '<!-- ps-sw-code -->'
    # phones: the price calculator is hidden (it scaled badly and left a gap; the quote button above goes to the same page)
    '<style>@media (max-width:600px){.safetywing-price-widget{position:absolute!important;left:-9999px!important;top:0!important;visibility:hidden!important}div:has(>.safetywing-price-widget){margin-top:0!important}}</style>'
    '<div class="ps-sw-code" style="margin:16px auto 0;max-width:450px;box-sizing:border-box;background:#fff;border:2px dashed #F49AB0;border-radius:14px;'
    'padding:10px 12px;text-align:left;display:flex;gap:10px;align-items:center;flex-wrap:wrap;">'
    '<div style="flex:1 1 220px;font-size:0.78rem;line-height:1.45;color:#6C757D;">'
    '<b style="display:block;font-size:0.9rem;color:#212529;">🎁 8 weeks of electronics theft cover, free</b>'
    'With a new Essential plan: tap a pink camera on the Nomad Insurance page and enter the code before signing up. '
    'New members only; it then renews as a paid add-on.</div>'
    '<button type="button" aria-label="Copy the code ' + CODE + '" style="flex:0 0 auto;font:inherit;font-weight:700;font-size:0.85rem;background:#212529;color:#fff;border:0;'
    'border-radius:8px;padding:8px 12px;cursor:pointer;" '
    "onclick=\"var b=this,t=b.innerHTML;try{navigator.clipboard.writeText('" + CODE + "').then(function(){b.textContent='Copied ✓';"
    "setTimeout(function(){b.innerHTML=t;},2000);});}catch(e){prompt('Copy this code:','" + CODE + "');}"
    "try{if(window.gtag)gtag('event','sw_code_copy',{event_category:'monetization',page_path:location.pathname});}catch(e){}\">"
    '<span style="font-family:monospace;letter-spacing:0.04em;color:#FFB3C1;">' + CODE + '</span> · Copy</button></div>'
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
    m = WID.search(new, start)   # under the price calculator (right column on wide Japan pages; hidden on phones)
    if not m or m.start() - start > 6000:
        problems.append(os.path.relpath(path, ROOT) + " (price calculator not found in the SafetyWing box)")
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
