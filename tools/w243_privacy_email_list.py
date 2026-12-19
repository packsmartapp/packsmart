#!/usr/bin/env python3
"""w243: the privacy policy's "Emails from Packy" paragraph as a short list (B403, 19 Dec 2026).

The outside site review (19 Dec 2026) found it one run-on sentence naming about 15 tools.
It becomes: one line, a list of what each tool emails, then what we do with the address,
then the trip tips paragraph. Every <span id="..."> anchor the tool generators look for
stays, so they still find their marker and leave the policy alone.

Idempotent (marker ps-email-kinds). Fails if the old paragraph changed or an anchor is lost.
A new "email it to me" tool adds its own <li> inside <ul class="ps-email-kinds"> by hand
or in its generator. Run:  python3 -I tools/w243_privacy_email_list.py
"""
import os
import re
import sys

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public', 'privacy-policy.html')
MARK = 'ps-email-kinds'

NEW = ('<p><span id="packy-email-words"></span>Several parts of our site can email you what you made there, when you ask:</p>\n'
 '    <ul class="ps-email-kinds">\n'
 '      <li>Packy: your chat</li>\n'
 '      <li>the lucky cat on our Japan page: its Japanese words</li>\n'
 '      <li>our <span id="budget-email-privacy"></span>Japan, <span id="th-budget-email-privacy"></span>Thailand and <span id="kr-budget-email-privacy"></span>South Korea trip cost calculators: your budget</li>\n'
 '      <li>our <span id="checklist-email-privacy"></span>travel checklist: your checklist</li>\n'
 '      <li>our <span id="winter-email-privacy"></span>winter, <span id="carryon-email-privacy"></span>carry-on, <span id="roadtrip-email-privacy"></span>road trip, <span id="cruise-email-privacy"></span>cruise and <span id="family-email-privacy"></span>family packing lists: your list</li>\n'
 '      <li>our <span id="plan-email-privacy"></span>trip planner: your trip plan</li>\n'
 '      <li>our <span id="guide-email-privacy"></span>Pocket Guides: the guide\'s key facts</li>\n'
 '      <li><span id="sakura-email-privacy"></span>our cherry blossom page: its bloom table and the dates you picked in its tracker</li>\n'
 '      <li>our <span id="visa-email-privacy"></span>Japan, <span id="th-visa-email-privacy"></span>Thailand and <span id="kr-visa-email-privacy"></span>South Korea visa checks: your visa check (your passport and the country you live in, as you chose them)</li>\n'
 '    </ul>\n'
 '    <p>We use your email address to send that one email from hello@packsmartapp.com, and we keep a record of the request (your email address, the trip month if you chose one, and whether you said yes to trip tips) in our mailbox.</p>\n'
 '    <p><span id="packy-email-mailerlite"></span>We send trip tips only if you said yes to them.')

def main():
    s = open(P, encoding='utf-8').read()
    if MARK in s:
        print('w243: already a list')
        return
    m = re.search(r'<p><span id="packy-email-words"></span>If you ask Packy.*?<span id="packy-email-mailerlite"></span>We send trip tips only if you said yes to them\.', s, re.S)
    if not m:
        sys.exit('w243: the "Emails from Packy" paragraph changed')
    old_ids = set(re.findall(r'<span id="([^"]+)"></span>', m.group(0)))
    new_ids = set(re.findall(r'<span id="([^"]+)"></span>', NEW))
    if old_ids != new_ids:
        sys.exit('w243: anchors differ: %s' % sorted(old_ids ^ new_ids))
    s = s[:m.start()] + NEW + s[m.end():]
    css = '.ps-email-kinds{margin:.4rem 0 1rem 1.2rem;padding:0}.ps-email-kinds li{margin:.25rem 0}'
    if '</style>' in s and css not in s:
        i = s.rfind('</style>', 0, s.find('</head>'))
        s = s[:i] + css + s[i:]
    open(P, 'w', encoding='utf-8').write(s)
    print('w243: "Emails from Packy" is now a list')

if __name__ == '__main__':
    main()
