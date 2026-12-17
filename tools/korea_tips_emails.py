#!/usr/bin/env python3
"""
The "South Korea · trip tips" sequence in MailerLite (17 Dec 2026, B346): three emails to readers who said "Yes please" to
South Korea trip tips after emailing themselves the visa check on /south-korea (api/email-chat.js puts them in the group).
Days 1, 4 and 10 after joining, made like tools/thai_tips_emails.py. Facts only from docs/research/korea/ (it stops if a
note no longer says one), no prices, no partner links. Writes korea_tips_<n>.html to the folder given; the HTML is pasted
into the automation's three emails (MailerLite automation "South Korea tips · days 1, 4, 10 (all South Korea sign-ups)").
Each email's plain-text version is a shorter copy written in MailerLite (its limit is 1,000 characters).
    python3 tools/korea_tips_emails.py <out dir>
"""
import html, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTES = "".join(open(os.path.join(ROOT, "docs", "research", "korea", n), encoding="utf-8").read()
                for n in ("entry-sources.md", "incheon-gimpo-sources.md", "getting-around-sources.md", "money-safety-seasons-sources.md"))
NOTES = re.sub(r"\s+", " ", NOTES)
for must in ("within three days of your arrival in Korea", "The only official e-Arrival Card website is https://www.e-arrivalcard.go.kr ONLY",
             "Any website requesting payment information is NOT an official service", "Please complete a paper arrival card during your flight or upon arrival",
             "Dec. 14, 2026 (KST)- Jan. 6, 2027 (KST)", "to 31 December 2027", "Incheon Int'l Airport Terminal 1 ~ Seoul Station : 43Minutes",
             "You can use T-money card to take all-stop train but not for express train", "GS25, CU, 7-ELEVEN",
             "work on virtually all public transportation in Korea including subways, city buses, express buses, intercity buses, taxis, and trains",
             "most places accept credit cards, even for small purchases", "220 volts at 60 Hertz, and the outlet has two round holes",
             "Upon check out, present your passport to the cashier", "Korea Travel Hotline (24/7) Domestic 1330 International +82-2-1330",
             "Online Voice Call (Wi-Fi required for free call)", "Police Department: +82-112", "Medical Emergencies: +82-119",
             "exceeding $10,000 USD", "Seoul Subway"):
    if must not in NOTES:
        sys.exit("korea_tips_emails: the notes no longer say: " + must)

S = "https://www.packsmartapp.com"
F = "font-family:'DM Sans',Arial,Helvetica,sans-serif;"
RED, GOLD, DEEP = "#1f4e8c", "#c8312f", "#173a6a"


def btn(text, url):
    return ('<p style="text-align:center;margin:6px 0 10px;"><a href="%s" style="display:inline-block;background:%s;color:#ffffff;'
            'text-decoration:none;font-weight:bold;font-size:16px;padding:13px 24px;border-radius:24px;%s">%s</a></p>' % (html.escape(url), RED, F, text))


def p(t):
    return '<p style="margin:0 0 14px;font-size:16px;line-height:1.55;color:#2b3242;%s">%s</p>' % (F, t)


def box(kicker, title, body):
    return ('<div style="background:#f3f6fb;border:2px solid %s;border-radius:18px;padding:16px 14px 10px;margin:18px 0 6px;">'
            '<p style="margin:0 0 2px;font-size:12px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:#c8312f;%s">%s</p>'
            '<p style="margin:0 0 8px;font-size:19px;font-weight:bold;color:%s;line-height:1.3;%s">%s</p>%s</div>' % (GOLD, F, kicker, DEEP, F, title, body))


def li(items):
    return '<ul style="margin:0 0 10px;padding-left:20px;">' + "".join(
        '<li style="margin:0 0 8px;font-size:15px;line-height:1.5;color:#2b3242;%s">%s</li>' % (F, i) for i in items) + "</ul>"


def page(title, pre, body, src):
    return ('<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet"><title>%s</title></head>'
            '<body style="margin:0;padding:0;background:#f4f1ea;%s"><div style="display:none;max-height:0;overflow:hidden;opacity:0;">%s</div>'
            '<div style="max-width:560px;margin:0 auto;padding:22px 14px 30px;">'
            '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%%"><tr><td width="52" valign="middle">'
            '<img src="%s/images/email/packy-112.png" width="44" height="44" alt="Packy" style="display:block;border:0;"></td>'
            '<td valign="middle" style="%s"><div style="font-weight:bold;font-size:15px;color:#0f0f23;">Packy</div>'
            '<div style="font-size:13px;color:#5a6378;">your South Korea travel buddy at PackSmart</div></td></tr></table>'
            '<div style="background:#ffffff;border-top:5px solid %s;border-radius:22px;padding:22px 20px 18px;margin:14px 0 0;box-shadow:0 2px 12px rgba(15,15,35,.07);">'
            '<h1 style="margin:0 0 10px;font-size:25px;line-height:1.2;color:%s;%s">%s</h1>%s'
            '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%%" style="margin-top:16px;border-top:1px dashed #dfe5ee;"><tr>'
            '<td width="44" valign="middle" style="padding-top:14px;"><img src="%s/images/email/packy-112.png" width="34" height="34" alt="" style="display:block;border:0;"></td>'
            '<td valign="middle" style="padding-top:14px;font-size:14px;line-height:1.5;color:#2b3242;%s">Happy travels! <b>Packy</b></td></tr></table></div>'
            '<div style="font-size:12px;line-height:1.6;color:#8a93a6;padding:18px 6px 0;%s">You&rsquo;re getting this because you asked for South Korea trip tips on packsmartapp.com. '
            'Facts come from official sources such as the Korea Tourism Organization and the Ministry of Justice; rules change, so check before you travel.<br>'
            'Have a question about your trip? <a href="%s/south-korea?src=%s_foot#ask" style="color:#0a8f78;font-weight:bold;">Ask Packy</a>, or just reply to this email.<br><br>'
            '<b>PackSmartApp</b><br>Ecoworld, Bangalore<br>India<br><br>'
            '<a href="{$unsubscribe}" style="color:#8a93a6;text-decoration:underline;">Unsubscribe</a> &middot; '
            '<a href="%s/privacy-policy" style="color:#8a93a6;text-decoration:underline;">Privacy</a></div></div></body></html>'
            ) % (html.escape(title), F, html.escape(pre), S, F, GOLD, DEEP, F, html.escape(title), body, S, F, F, S, src, S)


E = []
# 1, a day after joining: before you land
E.append(("Before you land in South Korea: 3 quick things", "The arrival card, your visa check and the airport train.", "kr_n1", "".join([
    p("Packy here. You asked for South Korea trip tips, so here are the three things worth sorting before you fly."),
    box("1. The arrival card", "Online within 3 days before you land, or on paper", li([
        "The e-Arrival Card can be sent &ldquo;within three days of your arrival in Korea&rdquo; (Korea time). Once sent online, you do not show it at immigration.",
        "Only on <b>www.e-arrivalcard.go.kr</b>. Korea Immigration Service: &ldquo;Any website requesting payment information is NOT an official service.&rdquo;",
        "If the site is down (it was closed for maintenance from 14 December 2026 to 6 January 2027), fill in a paper arrival card on the plane or at the airport.",
        "With a K-ETA you do not need an arrival card at all.",
        "Korea Tourism Organization and Korea Immigration Service, read 17 December 2026."])),
    box("2. Your visa", "Visa, K-ETA or neither? Check your passport", p("Many passports need no K-ETA until 31 December 2027; some need one, and some need a visa. Our check follows the Ministry of Justice&rsquo;s K-ETA lists.") +
        btn("Check your passport", S + "/south-korea?src=kr_n1#visa-check")),
    box("3. Into Seoul", "Incheon to Seoul Station by train", li([
        "The AREX Express runs nonstop from Incheon Airport to Seoul Station: 43 minutes from Terminal 1, 51 from Terminal 2, reserved seats.",
        "The All-stop train stops on the way (Hongik Univ., Gongdeok and more). AREX: &ldquo;You can use T-money card to take all-stop train but not for express train.&rdquo;",
        "AREX, read 17 December 2026."])),
])))
# 2, day 4: getting around and paying
E.append(("Getting around South Korea: the one card to buy", "T-money for the subway, buses and taxis, and how to pay and plug in.", "kr_n2", "".join([
    p("Two things people ask me most while planning Korea: how to get around, and how to pay."),
    box("Transport", "Buy a T-money card when you land", li([
        "Sold at convenience stores (GS25, CU, 7-ELEVEN) and Seoul subway information centres; top it up at station machines in several languages.",
        "Korea Tourism Organization: it works &ldquo;on virtually all public transportation in Korea including subways, city buses, express buses, intercity buses, taxis, and trains.&rdquo;",
        "On a bus, get on at the front and tap; to get off, tap again on the reader at the back door (Seoul city).",
        "Seoul city&rsquo;s &ldquo;Seoul Subway&rdquo; app, made for visitors, shows routes and directions inside stations.",
        "T-money, Seoul city and KTO, read 17 December 2026."])),
    box("Money", "Cards almost everywhere, and the tax refund", li([
        "KTO: &ldquo;most places accept credit cards, even for small purchases.&rdquo; Change money at a bank or an authorised exchange office.",
        "Shops with a &ldquo;Tax Refund&rdquo; or &ldquo;Tax Free&rdquo; sign: &ldquo;Upon check out, present your passport to the cashier&rdquo; and check the receipt says Tax Refund.",
        "Plugs: &ldquo;220 volts at 60 Hertz, and the outlet has two round holes.&rdquo; Hotels and convenience stores sell adapters.",
        "Korea Tourism Organization, read 17 December 2026."])),
    p('Packing for the season? <a href="%s/blog/south-korea-travel-packing-guide?src=kr_n2" style="color:%s;font-weight:bold;">Our South Korea travel and packing guide &rarr;</a>' % (S, RED)),
])))
# 3, day 10: help
E.append(("Save this number before you go: 1330", "The Korea Travel Hotline, and the emergency numbers.", "kr_n3", "".join([
    p("One last tip from me, and it is the one to keep."),
    box("Help", "1330: the Korea Travel Hotline", li([
        "Call <b>1330</b> in Korea, or <b>+82-2-1330</b> from abroad, for travel information, interpreting and complaints, in English and other languages. Seoul city lists it as 24/7.",
        "No signal? KTO: you can call it online over Wi-Fi, chat with it, or message it on WhatsApp, KakaoTalk or Line.",
        "Korea Tourism Organization and Seoul city, read 17 December 2026."])),
    box("Emergencies", "112 and 119", li([
        "Police <b>112</b>. Fire and ambulance <b>119</b>.",
        "Carrying more than USD 10,000 in cash (any currency)? Declare it at customs.",
        "Korea Tourism Organization, read 17 December 2026."])),
    p("Anything else on your mind before the trip? Ask me, or just reply to this email.") +
    btn("&#128172; Ask Packy about South Korea", S + "/south-korea?src=kr_n3#ask"),
])))

out = sys.argv[1] if len(sys.argv) > 1 else "."
for i, (subj, pre, src, body) in enumerate(E, 1):
    open(os.path.join(out, "korea_tips_%d.html" % i), "w", encoding="utf-8").write(page(subj, pre, body, src))
