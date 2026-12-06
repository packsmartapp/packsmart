#!/usr/bin/env python3
"""w163: the privacy policy paragraph for Packy's answers to email replies (B105, D71, 6 Dec 2026).

When a reader replies to an email we sent (a Packy chat, the cat's words, the budget, the checklist, the
winter list, a Pocket Guide, the visa check), api/inbound.js reads the reply from the packy@ mailbox and
asks Packy (Gemini) to draft an answer. Drafts first: the owner reviews each draft before it is sent.

Adds one paragraph after the "packy-email-remember" paragraph, marker id="packy-replies-privacy", and
moves the policy's "Last updated" to 6 December 2026. Idempotent; fails loudly if the anchor changed.
Run any time after w162 (it does not touch other pages).
"""
import sys

PRIV = "public/privacy-policy.html"
MARK = 'id="packy-replies-privacy"'
PARA = ('    <p ' + MARK + '>If you reply to an email we sent you, your reply arrives in our mailbox '
        '(packy@packsmartapp.com) and Packy drafts an answer: only the new words of your reply (not the email you quoted), '
        'with what the earlier email was about (for example "visa check, French passport", never your address), '
        'are sent to Google\'s Gemini service, in the same way as a question typed into Packy. '
        'A person at PackSmart reads every draft before it is sent, and answers some replies personally. '
        'If you reply "stop" or ask us to remove your details, Packy does not answer: a person does, and acts on it. '
        'Out-of-office and other automatic replies are not answered. Your reply and our answer are kept in our mailbox '
        'like any other email to us; you can ask us to delete them by writing to hello@packsmartapp.com.</p>\n')


def die(m):
    sys.exit("w163: " + m)


p = open(PRIV, encoding="utf-8").read()
if MARK not in p:
    a = '<p id="packy-email-remember">'
    if p.count(a) != 1:
        die("privacy policy: the packy-email-remember paragraph changed")
    k = p.index(a)
    end = p.index("</p>", k) + len("</p>\n")
    p = p[:end] + PARA + p[end:]
    old = "<p>Last updated: December 3, 2026</p>"
    if old in p:
        p = p.replace(old, "<p>Last updated: December 6, 2026</p>")
    elif "<p>Last updated: December 6, 2026</p>" not in p:
        die("privacy policy: the Last updated line changed")
    open(PRIV, "w", encoding="utf-8").write(p)
    print("w163: privacy paragraph added")
else:
    print("w163: privacy paragraph already there")
