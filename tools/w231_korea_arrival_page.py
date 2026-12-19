#!/usr/bin/env python3
"""w231: the page /south-korea-k-eta-arrival-card, "South Korea K-ETA and arrival card: which you need, and how" (19 Dec 2026, B391).

Owner, 18 Dec 2026: "first comes traffic"; after the Thailand TDAC (w229) and Visit Japan Web (w230) pages, the third
arrival-form task page. Readers searching "K-ETA" or "Korea e-arrival card" are about to fly: the point where they also
buy an eSIM, book a first night and buy insurance. One global page in the South Korea look (tools/korea_page.py, as
/south-korea-budget): the quick answer, which form you need (a chooser by passport and age), fake sites, the K-ETA
step by step, the arrival card (paper while the e-Arrival Card site is down to 6 January 2027, then online within 3
days of arrival), families, on arrival (fingerprints, Q-CODE, customs), one labelled "Before you fly" step with
partner links, the visa check on the hub, questions and sources.

Facts ONLY from docs/research/korea/entry-sources.md (read 17 Dec 2026) and docs/research/korea/arrival-forms-sources.md
(read 19 Dec 2026): the Ministry of Justice's K-ETA site, the e-Arrival Card site, the Korea Immigration Service, Korean
embassies, the Korea Tourism Organization, korea.net, the Korea Customs Service and Incheon Airport. Their "Not
verified" lists are obeyed: no list of the 22 exempt countries as current fact beyond "for example the USA, the UK,
Japan and Australia", nothing on Jeju visa-free entry, no passport-validity rule, no "disaster special entry
procedure", no e-liquid figure, no Q-CODE area list. Sources named, never linked (D59); no partner names in our words
(D47); the K-ETA fee is a government fee, said as the K-ETA site says it (like the hub). PackSmart is not linked to the
Ministry of Justice and fills in nothing for anyone.

Run from the repo root:  python3 -I tools/w231_korea_arrival_page.py   (after w218 and w221)
Then: w75 (Packy, country "korea"), w226 (-I), w121, w137, w175, w179, w195, w196, w200, w97, w72, w199,
check_jsonld. It adds itself to the sitemap; links in (idempotent, marker ps-krarrival-link): the hub's entry section
(written into tools/korea_hub_body.html, so a w218 re-run keeps it) and the South Korea guide's entry table.
"""
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import korea_page as kp  # noqa: E402
import tile_icons  # noqa: E402
import hero_scene  # noqa: E402

W = "w231"
SLUG = "south-korea-k-eta-arrival-card"
OUT = os.path.join(PUB, SLUG + ".html")
URL = "https://www.packsmartapp.com/" + SLUG
NOTES = [os.path.join(ROOT, "docs", "research", "korea", n) for n in ("entry-sources.md", "arrival-forms-sources.md")]
GUIDE = os.path.join(PUB, "blog", "south-korea-travel-packing-guide.html")
HUBPART = os.path.join(ROOT, "tools", "korea_hub_body.html")
e = html.escape
TITLE = "South Korea K-ETA and Arrival Card: Step by Step | PackSmart"
DESC = ("Do you need a K-ETA or an arrival card for South Korea? Who is exempt to 2027, the official K-ETA steps, "
        "the arrival card while the online site is down, and fake sites.")

notes = "\n".join(open(p, encoding="utf-8").read() for p in NOTES)
for must in ("for three years, or until your passport", "17세 이하 또는 65세 이상", "2027년 12월 31일까지", "'K-ETA 면제 대상' 안내창이 표시됩니다",
             "The only official e-Arrival Card website is https://www.e-arrivalcard.go.kr ONLY",
             "Any website requesting payment information is NOT an official service",
             "공식 대행업체를 지정하고 있지 않으니", "한화 1만원", "통상 72시간 이내", "Duty-free Allowance USD 800", "above USD 10,000",
             "Q-Code in advance", "Dec. 14, 2026 (KST)- Jan. 6, 2027 (KST)", "Please complete a paper arrival card during your flight",
             "STEP 01 Terms and Conditions Agreement", "STEP 07 Application Complete",
             "The average time to complete the application is 10 minutes", "you can only enter in English in the application fields",
             "if the saved form is not retrieved within 7 days", "it is not possible to correct when your application is submitted",
             "You need to prepare a valid passport and e-mail address", "Image size not exceeding 20MB",
             "Full face, front view (75% of the image)", "first line of the Machine Readable Zone",
             "enter the address of the place you will mainly stay", "현재 Gmail 사용자에게 메일 수신이 지연되는",
             "Non-member: up to 9, Member: up to 1,000", "VISA, Master, JCB, AMEX, UnionPay, Diners Club, Discover or Alipay+",
             "non-refundable once payment is made", "[K-ETA Application Results]", "not able to inform you the exact reason for denial",
             "6개월 이내 반복신청이 3회", "if they turn 18 years old on the day of arrival",
             "Declaration is available starting from 3 days before entry", "There is no mobile application available",
             "up to 9 individuals via mobile", "flight/ship number for departure information is optional",
             "It is valid for 72 hours after submission", "can only be used once upon entry",
             "as long as it is before the entry inspection", "Those under 14 years old are not eligible to declare individually",
             "Fee: None", "you are not required to carry a print-out", "edit the e-Arrival card until you undergo the entry inspection",
             "holders of a valid Korea Electronic Travel Authorization (K-ETA), and airline crew members are not required",
             "foreign nationals (red line)", "children under 7 years old, seniors aged 70 and above, pregnant women",
             "Passengers without any items to declare do not have to fill out the form as of May 1, 2023",
             "only one form per family", "Allowed to use departure immigration without prior registration",
             "Korea Customs Declaration for Travelers", "Foreign nationals aged 17 or older are required to provide fingerprints"):
    if must not in notes:
        kp.die(W, "the Korea entry notes no longer say %r" % must)

SW = ("https://safetywing.com/nomad-insurance?referenceID=26492686&amp;campaign=ari---website---korea-arrival---dec-2026"
      "&amp;utm_campaign=ari---website---korea-arrival---dec-2026&amp;utm_source=26492686&amp;utm_medium=Ambassador")
NEXT = [  # key, icon, what, why, button, link
    ("esim", "phone", "Mobile data when you land",
     "Your K-ETA result, maps and messages all need data at the airport. A South Korea eSIM is set up on your phone before you fly.",
     "See South Korea eSIMs", "https://airalo.tpx.li/UbtGelIo"),
    ("hotels", "house", "An address for the forms",
     "Both the K-ETA and the arrival card ask where you will stay. Book your first nights before you fill them in.",
     "Compare Seoul hotels", "https://www.trip.com/t/bpTM4unn6U2"),
    ("insurance", "shield", "Travel medical insurance",
     "Not an entry requirement. It covers medical care if you get sick or hurt while you travel.",
     "Get a travel medical insurance quote", SW),
]
DRAW = tile_icons.DRAW
for k, ic, *_ in NEXT:
    if ic not in DRAW:
        kp.die(W, "tile_icons has no %r drawing" % ic)
next_html = "".join(
    '<div class="ka-next-tile" data-ps-placement="kr-arrival-next-%s"><i aria-hidden="true">%s</i><b>%s</b><span>%s</span>'
    '<a href="%s" target="_blank" rel="nofollow noopener sponsored">%s&nbsp;&rarr;</a><em>(partner link)</em></div>' % (
        k, DRAW[ic], e(what), e(why), link, e(btn)) for k, ic, what, why, btn, link in NEXT)

KETA = [
    ("Open the official site or app", "Go to k-eta.go.kr, or the K-ETA app from Google Play or the App Store, and tap <b>Apply for K-ETA</b>. Not sure if your passport is exempt? Start anyway: when you scan your passport, exempt passports get a &ldquo;K-ETA exempt&rdquo; message."),
    ("Agree to the terms", "Step 1 on the site&rsquo;s own list. You can apply with an account, or without one using your email address."),
    ("Your passport", "Type your names as in the first line of the machine-readable zone at the bottom of the photo page, in English, without hyphens. Use the passport you will travel on."),
    ("Your trip", "Your photo, purpose of visit, dates, flight, contact details, your occupation now, and the address where you will mainly stay: the 5-digit postcode with the English road-name address."),
    ("Check it", "Read everything again. Once you submit, nothing can be corrected: a wrong passport detail means applying again."),
    ("Pay", "By an international credit or debit card (Visa, Master, JCB, AMEX, UnionPay, Diners Club, Discover) or Alipay+. The fee is not refunded, whatever the result."),
    ("Wait for the result", "Usually within 72 hours, sometimes longer, with no express service. Check it on the site or app under <b>K-ETA Application Results</b>."),
]
EAC = [
    ("Open the official site", "Go to e-arrivalcard.go.kr in your phone&rsquo;s browser (there is no app), from 3 days before you arrive, Korean time. Under individual, tap <b>Submit</b>."),
    ("Agree and add your email", "Tap <b>Agree to all</b>, type your email address twice and tap <b>Confirm</b>."),
    ("Your passport", "Tap <b>Upload file</b> and add a photo of your passport&rsquo;s photo page, with the machine-readable lines at the bottom in the picture. Check what it reads and correct anything wrong."),
    ("Your trip", "How and when you arrive and your flight number, then <b>Search travel information</b>. Your departure date (the return flight number is optional) and why you are visiting."),
    ("Where you stay", "The address and phone number of where you mainly stay in Korea (or your first stay), and your occupation."),
    ("Submit", "Tap <b>Submit</b>. An email brings your issuance number and the card&rsquo;s expiry time. You don&rsquo;t need a printout at immigration."),
]
ol = lambda steps: '<ol class="ka-steps">' + "".join("<li><b>%s</b><span>%s</span></li>" % (e(h), t) for h, t in steps) + "</ol>"

FAQ = [
    ("Do I need a K-ETA for South Korea?",
     "If your passport can visit South Korea without a visa, you need a K-ETA before you board, unless your passport is in the temporary exemption (for example the USA, the UK, Japan and Australia, until 31 December 2027) or you are 17 or under, or 65 or over, on the day you arrive."),
    ("Is the K-ETA exemption extended into 2027?",
     "Yes. The Ministry of Justice extended it to 31 December 2027 (Korean time) for the countries and regions already exempt. If you are not sure, scan your passport in the K-ETA application: exempt passports get a K-ETA exempt message."),
    ("Do I need an arrival card if I have a K-ETA?",
     "No. A valid K-ETA means no arrival card. Without one (an exempt passport, a visa, or under 18 or over 64), you fill in an arrival card."),
    ("Is the e-Arrival Card site working?",
     "Not until 6 January 2027. The site is down for maintenance from 14 December 2026, Korean time, and says the dates may change. Until then, fill in a paper arrival card on the plane or at the airport."),
    ("How long does a K-ETA take?",
     "Usually within 72 hours, sometimes longer. There is no express service: apply well before you fly, and use an email address other than Gmail, which the K-ETA site says gets its emails late."),
    ("Is the arrival card free?",
     "Yes. Incheon Airport says there is no fee, and the Korea Immigration Service says any site asking for payment is not the official service. The only official site is e-arrivalcard.go.kr."),
    ("Can I fill in the arrival card for my family?",
     "Yes. Add each person as a declarant, up to 9 on one form if you share the arrival date and flight. Children under 14 are declared with someone aged 14 or over."),
    ("What if my K-ETA is refused?",
     "The K-ETA centre does not give the reason. Apply for a visa at the nearest Korean embassy or consulate instead; three K-ETA applications within 6 months block a new one for 6 months."),
]
faq_html = "".join('<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ)
faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}, ensure_ascii=False)
howto_ld = json.dumps({"@context": "https://schema.org", "@type": "HowTo", "name": "How to apply for a K-ETA for South Korea",
                       "totalTime": "PT10M",
                       "step": [{"@type": "HowToStep", "position": i + 1, "name": h, "text": re.sub(r"<[^>]+>", "", html.unescape(t))}
                                for i, (h, t) in enumerate(KETA)]}, ensure_ascii=False)

CSS = """<style id="ka-css">
/* the K-ETA and arrival card page (w231) */
.kr .ka-quick{background:#fff;border:1.5px solid #e3dccb;border-left:6px solid var(--kr-a);border-radius:16px;padding:16px 18px;margin:22px 0 6px}
.kr .ka-quick p{margin:0 0 8px;font-size:1.02rem;line-height:1.55}.kr .ka-quick p:last-child{margin:0}
.kr .ka-which{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));margin:8px 0 6px}
.kr .ka-which>div{background:#fff;border:1px solid #e3dccb;border-radius:14px;padding:14px 16px;min-width:0}
.kr .ka-which small{display:block;font-size:.74rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:#6b7280;margin-bottom:4px}
.kr .ka-which b{display:block;color:var(--kr-adk);font-size:1.05rem;line-height:1.3;margin-bottom:6px}
.kr .ka-which p{margin:0;font-size:.93rem;line-height:1.5}
.kr .ka-steps{list-style:none;counter-reset:ka;margin:8px 0 18px;padding:0;display:grid;gap:10px}
.kr .ka-steps li{counter-increment:ka;position:relative;background:#fff;border:1px solid #e3dccb;border-radius:14px;padding:12px 14px 12px 58px;line-height:1.5;min-width:0}
.kr .ka-steps li::before{content:counter(ka);position:absolute;left:14px;top:12px;width:32px;height:32px;border-radius:50%;background:var(--kr-a);color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center}
.kr .ka-steps li>b{display:block;color:var(--kr-adk);margin-bottom:2px}.kr .ka-steps li span{font-size:.95rem}
@media (min-width:900px){.kr .ka-steps{grid-template-columns:1fr 1fr}}
.kr .ka-ready{columns:2;column-gap:24px;padding-left:20px;margin:6px 0 10px;line-height:1.6}
@media (max-width:600px){.kr .ka-ready{columns:1}}
.kr .ka-next{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));margin:8px 0 6px}
.kr .ka-next-tile{background:#fff;border:1px solid #e3dccb;border-radius:14px;padding:14px;display:flex;flex-direction:column;gap:6px;min-width:0}
.kr .ka-next-tile i{width:40px;height:40px;display:block}.kr .ka-next-tile i svg{width:40px;height:40px}
.kr .ka-next-tile b{color:var(--kr-adk)}.kr .ka-next-tile span{font-size:.92rem;line-height:1.5;flex:1}
.kr .ka-next-tile a{color:var(--kr-a);font-weight:700;text-decoration:underline}.kr .ka-next-tile em{font-size:.78rem;color:#777;font-style:normal}
.kr .ka-faq details{background:#fff;border:1px solid #e3dccb;border-radius:12px;padding:12px 16px;margin:0 0 10px}
.kr .ka-faq summary{font-weight:700;cursor:pointer;color:var(--kr-adk)}.kr .ka-faq details p{margin:10px 0 0;line-height:1.55}
.kr .ka-srcs{font-size:.86rem;color:#555;line-height:1.55;padding-left:18px}.kr .ka-srcs li{margin:0 0 6px}
.kr p.ka-src{font-size:.8rem;color:#777;margin:6px 0 0}
</style>
"""

card = lambda h, body, src="", cls="": ('<div class="kr-card%s"><h3>%s</h3>%s%s</div>' % (
    " " + cls if cls else "", h, body, '<p class="kr-src">%s</p>' % src if src else ""))

BODY = """<!-- kr-body -->
<main class="kr">
<section class="hero-blog has-scene">
<h1>South Korea K-ETA and arrival card: which you need, and how</h1>
<p class="kr-lead">Most visitors need one of two forms before they land in South Korea: a K-ETA before they board, or an arrival card. Here is which one is yours, the official steps, and how to avoid the sites that charge for them.</p>
<!--SCENE-->
</section>
<div class="kr-band"><div class="kr-strip" aria-hidden="true"></div><!--GARLAND--><div class="kr-band-in">
<p class="kr-bc"><a href="/">Home</a><span>&rsaquo;</span><a href="/south-korea?src=arrival_kr">South Korea</a><span>&rsaquo;</span>K-ETA and arrival card</p>
<p class="kr-name"><b>Entry forms</b><em lang="ko">입국 절차</em></p>
<p class="kr-places">From the Ministry of Justice&rsquo;s K-ETA site, Korea Immigration and Incheon Airport</p>
<div class="kr-stamp" role="img" aria-label="Checked 19 December 2026"><b lang="ko">확인</b><small>Checked<br>19 Dec 2026</small></div>
<nav class="kr-facts" aria-label="The forms in short">
<a class="kr-fact" href="#which"><small>K-ETA</small><span>Before you board, if your passport needs one</span></a>
<a class="kr-fact" href="#which"><small>Exempt to 2027</small><span>e.g. the USA, UK, Japan, Australia</span></a>
<a class="kr-fact" href="#arrival"><small>Arrival card</small><span>Paper until 6 January 2027</span></a>
<a class="kr-fact" href="#which"><small>Under 18 or 65+</small><span>No K-ETA needed</span></a>
</nav>
</div></div>

<div class="content">
<div class="ka-quick">
<p><b>Quick answer.</b> If your passport can visit South Korea without a visa, get a K-ETA at k-eta.go.kr before you board, and you then skip the arrival card. If your passport is in the temporary exemption (until 31 December 2027), or you are 17 or under, or 65 or over, you need no K-ETA, but you fill in an arrival card. Visa holders fill in an arrival card too.</p>
<p>The online arrival card site is down for maintenance until 6 January 2027: until then, use the paper card on the plane or at the airport. Rules change: check the official sites before you fly. PackSmart is not linked to the Korean government and does not fill in forms for anyone.</p>
</div>

<h2 id="which">Which form do you need?</h2>
<p class="kr-sub">It depends on your passport and your age on the day you arrive. Not sure about your passport? <a href="/south-korea?src=arrival_kr#visa-check" style="color:var(--kr-a);font-weight:700;">Check it on our South Korea page</a>.</p>
<div class="ka-which">
<div><small>Visa-free passport, aged 18 to 64</small><b>A K-ETA, before you board</b><p>For example Malaysia, Thailand, Ireland or Portugal. With a valid K-ETA you don&rsquo;t fill in an arrival card.</p></div>
<div><small>Exempt passport, or under 18 or 65+</small><b>No K-ETA; an arrival card</b><p>The exemption runs to 31 December 2027, for passports such as the USA, the UK, Japan and Australia. You may still apply for a K-ETA, and pay its fee, to skip the arrival card. Someone who turns 18 on the day they arrive needs a K-ETA.</p></div>
<div><small>Passport that needs a visa</small><b>A visa, then an arrival card</b><p>For example India, the Philippines, Indonesia, Vietnam and China. A K-ETA isn&rsquo;t possible: apply for the visa first.</p></div>
</div>
<p class="ka-src">Ministry of Justice, K-ETA site: application guide, FAQ and notice of 23 November 2026 (read 17 and 19 December 2026); Korea Tourism Organization, Immigration (28 September 2026)</p>

<h2 id="fake">Official, and only two sites</h2>
<div class="kr-grid">
""" + card("Fake sites charge more", "<p>Apply for a K-ETA only at k-eta.go.kr or the K-ETA app. The government has appointed no agents and warns about look-alike sites that charge large fees for &ldquo;agency&rdquo; or &ldquo;express&rdquo; service. There is no express service.</p><p>The only official arrival card site is e-arrivalcard.go.kr, and the arrival card is free: any site asking for payment is not the official service.</p>", "Ministry of Justice, K-ETA site; Korea Immigration Service (9 March 2026); Incheon Airport", "kr-warn") + """
""" + card("What the K-ETA costs", "<p>10,000 won plus a 3% card payment fee (the site says about USD 7 to 8). It pays for the review and is not refunded if you are refused. A K-ETA lasts 3 years, or until your passport expires if sooner, for several trips.</p>", "Ministry of Justice, K-ETA application guide and FAQ") + """
</div>

<h2 id="ready">What to have ready for the K-ETA</h2>
<p class="kr-sub">It takes about 10 minutes, and everything is typed in English. A form you save but don&rsquo;t finish is deleted after 7 days.</p>
<ul class="ka-ready">
<li>Your passport (the one you will travel on)</li>
<li>An email address: the site says Gmail gets its emails late, so use another</li>
<li>A credit or debit card</li>
<li>A colour JPG photo of your face, under 20 MB: full face, eyes open, no hat, scarf or sunglasses (a head covering worn for religious reasons is fine). The app adjusts the size for you</li>
<li>The address where you will mainly stay, with its 5-digit postcode</li>
<li>Your dates, flight and occupation</li>
</ul>
<p class="ka-src">Ministry of Justice, K-ETA FAQ and notices (read 19 December 2026)</p>

<h2 id="keta">The K-ETA, step by step</h2>
<p class="kr-sub">In the order of the K-ETA site&rsquo;s own application procedure. Apply well before you fly: you need the approval before you board.</p>
""" + ol(KETA) + """
<div class="kr-grid">
""" + card("Families and groups", "<p>Add the others to your application and pay once: up to 9 people without an account, up to 1,000 with one. The results go to the email address you gave, and each person can check theirs with the application or passport number and date of birth.</p>", "Ministry of Justice, K-ETA FAQ") + """
""" + card("Refused?", "<p>The K-ETA centre does not give the reason. To visit, apply for a visa at the nearest Korean embassy or consulate. Don&rsquo;t keep reapplying: three applications within 6 months block a new one for 6 months.</p>", "Ministry of Justice, K-ETA FAQ and notices") + """
</div>

<h2 id="arrival">The arrival card</h2>
<div class="kr-grid">
""" + card("Paper until 6 January 2027", "<p>The online e-Arrival Card site is down for maintenance from 14 December 2026 to 6 January 2027, Korean time, and says the dates may change. Until then, fill in a paper arrival card on the plane or when you arrive at the airport or port.</p>", "e-Arrival Card site notice (read 19 December 2026)", "kr-warn") + """
""" + card("Who fills one in", "<p>As a rule, every foreign visitor. Not needed if you hold a valid K-ETA, are a registered resident in Korea, or are airline crew.</p>", "Incheon Airport, Manned Immigration; Korea Tourism Organization, Immigration (28 September 2026)") + """
""" + card("Online, from 3 days before", "<p>Once the site is back, you can submit the e-Arrival Card from 3 days before you arrive, Korean time, until you reach immigration. It is valid for 72 hours and for one entry only, and you can edit it until immigration. No fee.</p>", "Ministry of Justice, e-Arrival Card user guide and press release (February 2025); Incheon Airport") + """
</div>
<p class="kr-sub">The e-Arrival Card steps, from the Ministry of Justice&rsquo;s user guide (February 2025). The site may change after its maintenance.</p>
""" + ol(EAC) + """
<div class="kr-grid">
""" + card("Families", "<p>Tap <b>Add Declarant</b> for each person, up to 9 on one form (also on a phone) when you share the arrival date and flight; <b>Same as the representative applicant</b> copies the trip details. Children under 14 are declared with someone aged 14 or over. Groups of 10 or more: use the group form on a computer.</p>", "Ministry of Justice, e-Arrival Card user guide and press release") + """
""" + card("What to have ready", "<p>Your passport, an email address, your address and phone number in Korea, your arrival date and flight, your departure date, and your occupation.</p>", "Ministry of Justice, e-Arrival Card press release (February 2025)") + """
</div>

<h2 id="land">On arrival</h2>
<div class="kr-grid">
""" + card("Immigration", "<p>Join the foreign nationals&rsquo; line (the red one) and hand over your passport, with the paper arrival card if you have one. Visitors aged 17 or over give fingerprints and a face photo. Fast lanes include children under 7, people 70 and over and pregnant women.</p>", "Incheon Airport, Arrival Procedures and Manned Immigration") + """
""" + card("Quarantine and the Q-CODE", "<p>Everyone passes quarantine. A Q-CODE, or the health questionnaire, is needed only if you arrive from an area the Korea Disease Control and Prevention Agency lists: check its notices before you fly.</p>", "Incheon Airport, Passenger Quarantine; Korea Tourism Organization") + """
""" + card("Customs", "<p>Nothing to declare? No customs form. With goods to declare, one form per family: the paper form from the plane, or the Korea Customs Declaration for Travelers app or website, which gives you a QR code. The duty-free allowance is USD 800 a person; cash over USD 10,000 must be declared.</p>", "Korea Tourism Organization, Immigration; Incheon Airport, Customs Declaration; Korea Customs Service") + """
""" + card("Automated gates", "<p>On your first arrival you go to a staffed counter. Short-term visitors aged 17 or over can use the automated gates when they leave, without registering.</p>", "Incheon Airport, Smart Entry Service") + """
</div>

<h2 id="before">Before you fly</h2>
<p class="kr-sub">Three things travellers sort out in the same week. Optional, and none of them is an entry requirement.</p>
<div class="ka-next">""" + next_html + """</div>

<h2 id="faq">Questions</h2>
<div class="ka-faq">""" + faq_html + """</div>

<h2 id="sources">Sources</h2>
<ul class="ka-srcs">
<li>Ministry of Justice, K-ETA site: home page, application guide, FAQ and notices, including the temporary exemption notice of 23 November 2026 and the Gmail notice.</li>
<li>e-Arrival Card site: the maintenance notice (14 December 2026 to 6 January 2027). Ministry of Justice: e-Arrival Card user guide, version 1.0 (February 2025), and press release (24 February 2025).</li>
<li>Korea Immigration Service: &ldquo;Beware of Fake e-Arrival Card Websites&rdquo; (9 March 2026).</li>
<li>Incheon International Airport: Arrival Procedures, Manned Immigration, Smart Entry Service, Passenger Quarantine and Customs Declaration.</li>
<li>Korea Tourism Organization: Immigration (28 September 2026). Korea Customs Service: customs and currency pages. korea.net (25 November 2026).</li>
</ul>
<p class="kr-how">Read on 17 and 19 December 2026. Where those pages say nothing, we leave it out. <a href="/how-we-check">How we check facts</a>. Questions? <a href="/south-korea?src=arrival_kr#ask">Ask Packy on the South Korea page</a>, or tap Packy below.</p>
</div>
</main>
"""

LD = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"Article","headline":"South Korea K-ETA and arrival card: which you need, and how",'
      '"description":%s,"url":"%s","datePublished":"2026-12-19","dateModified":"2026-12-19","inLanguage":"en",'
      '"author":{"@type":"Organization","name":"PackSmart"},"publisher":{"@type":"Organization","name":"PackSmart","url":"https://www.packsmartapp.com/"}}</script>\n'
      '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
      '{"@type":"ListItem","position":1,"name":"Home","item":"https://www.packsmartapp.com/"},'
      '{"@type":"ListItem","position":2,"name":"South Korea","item":"https://www.packsmartapp.com/south-korea"},'
      '{"@type":"ListItem","position":3,"name":"K-ETA and arrival card","item":"%s"}]}</script>\n'
      '<script type="application/ld+json">%s</script>\n'
      '<script type="application/ld+json">%s</script>\n') % (json.dumps(DESC), URL, URL, howto_ld, faq_ld)

GA = """<script>
document.querySelectorAll('.ka-next [data-ps-placement] a').forEach(function(a){a.addEventListener('click',function(){try{if(window.gtag)gtag('event','kr_arrival_next',{placement:a.closest('[data-ps-placement]').getAttribute('data-ps-placement')});}catch(x){}});});
</script>"""
SCRIPT = "<!-- kr-script -->\n" + GA

# our own words: no prices beyond the government's K-ETA fee and customs limits, no hype, no unverified claims
_text = re.sub(r"<[^>]+>", " ", html.unescape(BODY)).replace("\xa0", " ")
for bad in ("6 months validity", "six months", "Jeju", "disaster", "mandatory since", "e-liquid", "!", "best ", "guaranteed",
            "42 countries", "all airports"):
    if bad in _text:
        kp.die(W, "the page says %r, which the notes do not support" % bad)

css = kp.hub_css(W) + CSS
body = kp.garland(W, BODY)
if body.count("<!--SCENE-->") != 1:
    kp.die(W, "the scene placeholder was not found once")
body = kp.backdrop_html() + body
body = body.replace("<!--SCENE-->", hero_scene.scene("passport-arrival"), 1)
kp.no_outbound(W, body, ("airalo.tpx.li", "www.trip.com", "safetywing.com"))
page = kp.assemble(W, TITLE, DESC, URL, LD, css, body, SCRIPT)
changed = kp.write(OUT, page)
kp.sitemap(W, URL)

# links in (idempotent, marker ps-krarrival-link)
HUBLINE = ('<p data-ps="ps-krarrival-link"><a href="/south-korea-k-eta-arrival-card?src=hub_kr" style="color:var(--kr-a);font-weight:700;">'
           'Which form you need, and the official steps &rarr;</a></p>\n')
ANCHOR = "<p>With a K-ETA you don't fill in an arrival card at all."
for path in (HUBPART, os.path.join(PUB, "south-korea.html")):
    s = open(path, encoding="utf-8").read()
    if "ps-krarrival-link" not in s:
        if s.count(ANCHOR) != 1:
            kp.die(W, "%s: the arrival card line was not found once" % os.path.basename(path))
        s = s.replace(ANCHOR, HUBLINE + ANCHOR, 1)
        open(path, "w", encoding="utf-8").write(s)
        print("w231: link added to " + os.path.relpath(path, ROOT))
g = open(GUIDE, encoding="utf-8").read()
if "ps-krarrival-link" not in g:
    a = '</table></div><p class="ps-tscroll-hint" aria-hidden="true">Swipe the table to see more &rarr;</p>\n\n<div class="warning-box">\n    <strong>&#x26A0;&#xFE0F; Important:</strong>'
    if g.count(a) != 1:
        kp.die(W, "the South Korea guide: the end of the entry table was not found once")
    line = ('<p data-ps="ps-krarrival-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
            'font-size:0.92rem;margin:20px 0;">K-ETA or arrival card? Which one you need, the official steps, and the paper card while the online site is down: '
            '<a href="/south-korea-k-eta-arrival-card?src=guide_kr" style="color:#00C9A7;text-decoration:underline;">South Korea K-ETA and arrival card</a></p>\n')
    k = a.index("\n\n") + 1
    g = g.replace(a, a[:k] + line + a[k:], 1)
    open(GUIDE, "w", encoding="utf-8").write(g)
    print("w231: link added to the South Korea guide")
print("w231 done. /%s%s" % (SLUG, " (written)" if changed else ""))
