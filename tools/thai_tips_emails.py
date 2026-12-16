#!/usr/bin/env python3
"""
The "Thailand · trip tips" sequence in MailerLite (16 Dec 2026, B310): three emails to readers who ticked "Yes please,
also send me Thailand trip tips" on the Suvarnabhumi or Don Mueang Pocket Guide (api/email-chat.js puts them in the
group). Days 1, 4 and 10 after joining. Facts only from docs/research/thailand/ (it stops if a note no longer says one),
no prices, no partner links. Writes the HTML to the folder given (default: the current folder) as thai_tips_<n>.html;
the HTML is then pasted into the automation's three emails (MailerLite automation "Thailand tips · days 1, 4, 10 (Bangkok
airport Pocket Guide readers)"). Each email's plain-text version is a shorter copy written in MailerLite (its limit is
1,000 characters).
    python3 tools/thai_tips_emails.py <out dir>
"""
import html, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTES = "".join(open(os.path.join(ROOT, "docs", "research", "thailand", n), encoding="utf-8").read()
                for n in ("entry-sources.md", "money-safety-sources.md"))
NOTES = re.sub(r"\s+", " ", NOTES)
for must in ("within 3 days", "tdac.immigration.go.th", "For men, this means a shirt with sleeves and long pants or shorts that cover the knees",
             "For women, it means a skirt that is longer than knee length and a top that has sleeves", "Anyone entering a temple is expected to do so barefoot",
             "Remove hats and sunglasses", "Tourist police: 1155", "False claims that attractions are closed", "Unclear transport fares and routes",
             "Gem and tailor scams", "Check before you pay", "open daily"):
    if must not in NOTES:
        sys.exit("thai_tips_emails: the notes no longer say: " + must)

S = "https://www.packsmartapp.com"
F = "font-family:'DM Sans',Arial,Helvetica,sans-serif;"
RED, GOLD, DEEP = "#b3202e", "#e0a526", "#6e1820"


def btn(text, url):
    return ('<p style="text-align:center;margin:6px 0 10px;"><a href="%s" style="display:inline-block;background:%s;color:#ffffff;'
            'text-decoration:none;font-weight:bold;font-size:16px;padding:13px 24px;border-radius:24px;%s">%s</a></p>' % (html.escape(url), RED, F, text))


def p(t):
    return '<p style="margin:0 0 14px;font-size:16px;line-height:1.55;color:#2b3242;%s">%s</p>' % (F, t)


def box(kicker, title, body):
    return ('<div style="background:#fff6e6;border:2px solid %s;border-radius:18px;padding:16px 14px 10px;margin:18px 0 6px;">'
            '<p style="margin:0 0 2px;font-size:12px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:#9a5b00;%s">%s</p>'
            '<p style="margin:0 0 8px;font-size:19px;font-weight:bold;color:%s;line-height:1.3;%s">%s</p>%s</div>' % (GOLD, F, kicker, DEEP, F, title, body))


def li(items):
    return '<ul style="margin:0 0 10px;padding-left:20px;">' + "".join(
        '<li style="margin:0 0 8px;font-size:15px;line-height:1.5;color:#2b3242;%s">%s</li>' % (F, i) for i in items) + "</ul>"


def page(title, pre, body, src):
    return ('<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet"><title>%s</title></head>'
            '<body style="margin:0;padding:0;background:#fbf4ea;%s"><div style="display:none;max-height:0;overflow:hidden;opacity:0;">%s</div>'
            '<div style="max-width:560px;margin:0 auto;padding:22px 14px 30px;">'
            '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%%"><tr><td width="52" valign="middle">'
            '<img src="%s/images/email/packy-112.png" width="44" height="44" alt="Packy" style="display:block;border:0;"></td>'
            '<td valign="middle" style="%s"><div style="font-weight:bold;font-size:15px;color:#0f0f23;">Packy</div>'
            '<div style="font-size:13px;color:#5a6378;">your Thailand travel buddy at PackSmart</div></td></tr></table>'
            '<div style="background:#ffffff;border-top:5px solid %s;border-radius:22px;padding:22px 20px 18px;margin:14px 0 0;box-shadow:0 2px 12px rgba(15,15,35,.07);">'
            '<h1 style="margin:0 0 10px;font-size:25px;line-height:1.2;color:%s;%s">%s</h1>%s'
            '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%%" style="margin-top:16px;border-top:1px dashed #e8d9c4;"><tr>'
            '<td width="44" valign="middle" style="padding-top:14px;"><img src="%s/images/email/packy-112.png" width="34" height="34" alt="" style="display:block;border:0;"></td>'
            '<td valign="middle" style="padding-top:14px;font-size:14px;line-height:1.5;color:#2b3242;%s">Happy travels! <b>Packy</b></td></tr></table></div>'
            '<div style="font-size:12px;line-height:1.6;color:#8a93a6;padding:18px 6px 0;%s">You&rsquo;re getting this because you asked for Thailand trip tips on packsmartapp.com. '
            'Facts come from official sources such as the Tourism Authority of Thailand and Royal Thai Embassies; rules change, so check before you travel.<br>'
            'Have a question about your trip? <a href="%s/thailand?src=%s_foot#ask" style="color:#0a8f78;font-weight:bold;">Ask Packy</a>, or just reply to this email.<br><br>'
            '<b>PackSmartApp</b><br>Ecoworld, Bangalore<br>India<br><br>'
            '<a href="{$unsubscribe}" style="color:#8a93a6;text-decoration:underline;">Unsubscribe</a> &middot; '
            '<a href="%s/privacy-policy" style="color:#8a93a6;text-decoration:underline;">Privacy</a></div></div></body></html>'
            ) % (html.escape(title), F, html.escape(pre), S, F, GOLD, DEEP, F, html.escape(title), body, S, F, F, S, src, S)


E = []
# 1, a day after joining: before you land
E.append(("Before you land in Thailand: 3 quick things", "The arrival card, your visa check and the airport guide.", "th_n1", "".join([
    p("Packy here. You saved one of our Bangkok airport Pocket Guides, so here are the three things worth doing before you fly."),
    box("1. The arrival card", "Fill in the TDAC within 3 days before you land", li([
        "Every non-Thai visitor fills in the <b>Thailand Digital Arrival Card (TDAC)</b> online, within 3 days before arrival. It is free.",
        "Only on the Immigration Bureau&rsquo;s own site, <b>tdac.immigration.go.th</b>. Be careful of sites that charge a fee.",
        "Royal Thai Embassies, read 16 December 2026."])),
    box("2. Your visa", "Do you need one? Check your passport", p("Who can visit without a visa, and for how long, depends on your passport. Our visa check follows the Thai Ministry of Foreign Affairs&rsquo; lists.") +
        btn("Check your passport", S + "/thailand?src=th_n1#visa-check")),
    box("3. The airport guide", "Open it once while you have signal", p("Add your airport&rsquo;s Pocket Guide to your Home Screen, open it once while online and wait for &ldquo;Ready offline&rdquo;. "
        "Then it works with no signal at immigration.") +
        '<p style="margin:0 0 10px;font-size:15px;%s"><a href="%s/bkk-pocket?src=th_n1" style="color:%s;font-weight:bold;">Suvarnabhumi (BKK) &rarr;</a> &nbsp; '
        '<a href="%s/dmk-pocket?src=th_n1" style="color:%s;font-weight:bold;">Don Mueang (DMK) &rarr;</a></p>' % (F, S, RED, S, RED)),
])))
# 2, day 4: costs and temples
E.append(("What will Thailand cost? And what to wear at temples", "A trip cost calculator, and the temple dress code in TAT's words.", "th_n2", "".join([
    p("Two things people ask me most while planning Thailand."),
    box("Your budget", "Add up your trip at official prices", p("Temples, parks, boats and trains, priced from the operators&rsquo; own pages, plus your own hotel and food figures.") +
        btn("Open the trip cost calculator", S + "/thailand-budget?src=th_n2")),
    box("Temples", "The dress code, in the Tourism Authority of Thailand&rsquo;s words", li([
        "Men: &ldquo;a shirt with sleeves and long pants or shorts that cover the knees.&rdquo;",
        "Women: &ldquo;a skirt that is longer than knee length and a top that has sleeves, not spaghetti string straps.&rdquo;",
        "&ldquo;Anyone entering a temple is expected to do so barefoot.&rdquo; &ldquo;Remove hats and sunglasses.&rdquo;",
        "TAT Newsroom, read 16 December 2026."])),
    p('Planning the route? <a href="%s/blog/thailand-7-day-itinerary-mid-range?src=th_n2" style="color:%s;font-weight:bold;">Our 7 days in Thailand: Bangkok, Chiang Mai and Krabi &rarr;</a>' % (S, RED)),
])))
# 3, day 10: safety
E.append(("Save this number before you go: 1155", "The Tourist Police, and the tricks they warn about.", "th_n3", "".join([
    p("One last tip from me, and it is the one to keep."),
    box("Help", "1155: the Tourist Police", li([
        "Call <b>1155</b> for the Tourist Police, 24 hours, in English and other languages. Ambulance <b>1669</b>, police <b>191</b>.",
        "UK Foreign Office and the Tourism Authority of Thailand, read 16 December 2026."])),
    box("Watch out", "What the Tourist Police warn about", li([
        "Unclear transport fares and routes.",
        "False claims that attractions are closed. The Grand Palace&rsquo;s own site says it is open daily.",
        "Gem and tailor scams.",
        "Their advice: &ldquo;Check before you pay.&rdquo;",
        "Tourist Police Bureau, read 16 December 2026."])),
    p("Anything else on your mind before the trip? Ask me, or just reply to this email.") +
    btn("&#128172; Ask Packy about Thailand", S + "/thailand?src=th_n3#ask"),
])))

out = sys.argv[1] if len(sys.argv) > 1 else "."
for i, (subj, pre, src, body) in enumerate(E, 1):
    open(os.path.join(out, "thai_tips_%d.html" % i), "w", encoding="utf-8").write(page(subj, pre, body, src))
