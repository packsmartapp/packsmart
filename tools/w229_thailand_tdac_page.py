#!/usr/bin/env python3
"""w229: the page /thailand-arrival-card, "Thailand Digital Arrival Card (TDAC): how to fill it in" (18 Dec 2026, B389).

Owner, 18 Dec 2026: ads brought no sales, "first comes traffic". Every foreign visitor to Thailand has to file the
TDAC in the 3 days before arriving, copycat sites charge for it, and people search for it in the week they fly: the
point where they also buy an eSIM, an airport transfer and insurance. One global page in the Thailand look
(tools/thailand_page.py, as /thailand-visa): the quick answer, what to have ready, the 8 official steps, families and
groups, what you get and show at immigration, changing it, land and sea, kiosks and transit, the app, fake sites,
then one labelled "Before you fly" step with partner links, the airport Pocket Guides, questions and sources.

Facts ONLY from docs/research/thailand/entry-sources.md ("What is the TDAC..." read 16 Dec 2026 and "How to fill in
the TDAC, step by step" read 18 Dec 2026: the Immigration Bureau's TDAC user guide and FAQ, Royal Thai Embassies,
TAT). Its "Not verified" list is obeyed: no numbers on fake sites, no entry fee as fact, nothing on whether the
passport number can be edited (the safe wording: submit a new TDAC), no land "Vehicle No." advice, the THIM app only
in TAT's June 2026 words. Sources named, never linked (D59); no partner names in our words (D47); no prices.
PackSmart is not linked to the Immigration Bureau and fills in nothing for anyone.

Run from the repo root:  python3 -I tools/w229_thailand_tdac_page.py   (after w211)
Then: w75 (Packy, country "thailand"), w226 (-I), w121, w137, w175, w179, w195, w196, w200, w97, w72, w199,
check_jsonld. It adds itself to the sitemap; links in (idempotent, marker ps-tdacpage-link): /thailand-visa's TDAC
section (also written into w211's BODY so a re-run keeps it) and the Thailand guide's TDAC tip.
"""
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import thailand_page as tp  # noqa: E402
import tile_icons  # noqa: E402
import hero_scene  # noqa: E402

W = "w229"
OUT = os.path.join(PUB, "thailand-arrival-card.html")
URL = "https://www.packsmartapp.com/thailand-arrival-card"
TITLE = "Thailand Digital Arrival Card (TDAC): Free How-To | PackSmart"
DESC = ("How to fill in the Thailand Digital Arrival Card (TDAC): the 8 official steps, what to have ready, families, "
        "changes and fake paid sites. It is free.")
NOTE = os.path.join(ROOT, "docs", "research", "thailand", "entry-sources.md")
VISA = os.path.join(PUB, "thailand-visa.html")
GUIDE = os.path.join(PUB, "blog", "thailand-travel-packing-guide.html")
e = html.escape

note = open(NOTE, encoding="utf-8").read()
for must in ("within 3 days prior to arrival", "FREE of Charge", "Only travelers passing through the immigration checkpoint",
             "Official Thailand Digital Arrival Card (TDAC) – No Fees Required", "Only about 3-5 minutes per person",
             "Unfortunately, no, we recommend getting your info ready first", "All details must be entered in English",
             'Click "Arrival Card" button.', "You can also scan the MRZ or upload an MRZ image",
             "Enter your trip information and accommodation information details",
             "as required by the Ministry of Public Health", 'click the "Edit" button',
             "Enter your email address to receive the Thailand Digital Arrival Card",
             "Check the box to agree to the Terms and Conditions", "Download the Thailand Digital Arrival Card",
             "Group submission can include up to 10 entries per submission", "Same as Previous Traveler",
             "all travelers, including infants and children, are required to have a TDAC",
             "Parents or guardians accompanying the child must complete the form on their behalf",
             "No, you don't have to print it", "Please contact the Immigration Officer at the entry checkpoint",
             "TDAC does not send reminders", "only valid for one time use",
             "You can update the submitted information anytime before your travel",
             "TH Digital Arrival Card No.; Date of Birth; Nationality/Citizenship",
             "The latest valid submission will be used", "whether by land, air, or sea must submit a TDAC",
             "TDAC is not required for crew", "5 airports: Suvarnabhumi Airport, Don Mueang Airport, Phuket Airport, Chiang Mai Airport, Hat Yai Airport",
             "foreigners can take a photo of the QR Code", "English, Chinese, Japanese, Korean and Russian",
             "does not replace TDAC at this stage", "Do not make a payment if you have been asked to do so",
             "TDAC is compatible with all visa types", "Passengers may be denied entry based on immigration discretion",
             "keeping a screenshot of the error message"):
    if must not in note:
        tp.die(W, "entry-sources.md no longer says %r" % must)

SW = ("https://safetywing.com/nomad-insurance?referenceID=26492686&amp;campaign=ari---website---thailand-tdac---dec-2026"
      "&amp;utm_campaign=ari---website---thailand-tdac---dec-2026&amp;utm_source=26492686&amp;utm_medium=Ambassador")
NEXT = [  # key, icon, what, why, button, link
    ("esim", "phone", "Mobile data when you land",
     "Your TDAC QR code, maps and ride apps all need data at the airport. A Thailand eSIM is set up on your phone before you fly.",
     "See the Thailand eSIM", "https://airalo.tpo.lu/prwfnFBe"),
    ("transfer", "car", "A driver waiting in arrivals",
     "A private airport transfer booked before you fly, at a fixed price paid in advance.",
     "Book an airport transfer", "https://tpo.lu/qC7T0DP8"),
    ("insurance", "shield", "Travel medical insurance",
     "Not an entry requirement. The Tourism Authority of Thailand says travel insurance is essential for covering medical emergencies.",
     "Get a travel medical insurance quote", SW),
]
DRAW = tile_icons.DRAW
for k, ic, *_ in NEXT:
    if ic not in DRAW:
        tp.die(W, "tile_icons has no %r drawing" % ic)
next_html = "".join(
    '<div class="td-next-tile" data-ps-placement="tdac-next-%s"><i aria-hidden="true">%s</i><b>%s</b><span>%s</span>'
    '<a href="%s" target="_blank" rel="nofollow noopener sponsored">%s&nbsp;&rarr;</a><em>(partner link)</em></div>' % (
        k, DRAW[ic], e(what), e(why), link, e(btn)) for k, ic, what, why, btn, link in NEXT)

STEPS = [
    ("Open the official site", "Go to tdac.immigration.go.th and tap <b>Arrival Card</b>. It is free there; no other site is official."),
    ("Your passport and personal details", "Type them in English, or scan or upload the machine-readable lines of your passport to fill them in. Recheck everything after a scan, then tap <b>Continue</b>."),
    ("Your trip and where you stay", "Flight number (or vehicle number), where you boarded, why you are visiting, and your first address in Thailand: type of place, province, district and address. Tap <b>Continue</b>."),
    ("Health declaration", "The countries you stayed in during the two weeks before you arrive. Only if one of them, your boarding country, nationality or flight is on the Ministry of Public Health&rsquo;s list does it ask for more. Tap <b>Preview</b>."),
    ("Check it", "Read the preview. Anything wrong? Tap <b>Edit</b> and fix it now."),
    ("Your email", "Enter the email address where the card should go. You can&rsquo;t save and finish later, so have it ready."),
    ("Agree and submit", "Tick the terms and conditions and tap <b>Submit</b>."),
    ("Download your card", "Download the TDAC with its QR code. A copy also arrives by email for the rest of your stay."),
]
steps_html = "<ol class=\"td-steps\">" + "".join(
    "<li><b>%s</b><span>%s</span></li>" % (e(h), t) for h, t in STEPS) + "</ol>"

FAQ = [
    ("Is the Thailand Digital Arrival Card free?",
     "Yes. Thailand's embassies say the TDAC is free of charge, and the only official website is tdac.immigration.go.th. Do not pay a site that asks for a fee."),
    ("When should I fill in the TDAC?",
     "Within 3 days before you arrive in Thailand, the day of arrival included. You can still complete it right up until you go through immigration, but doing it before you fly is easier."),
    ("Do I need a TDAC if I have a visa or am visa exempt?",
     "Yes. Every non-Thai visitor needs one, with or without a visa. The TDAC is not a visa and does not replace one."),
    ("Do children and babies need a TDAC?",
     "Yes. Every traveller, infants and children included, needs a TDAC. A parent or guardian fills it in for them, and one submission can cover up to 10 travellers."),
    ("Do I need to print the TDAC?",
     "No. Show the QR code on your phone at immigration. If you won't have a phone with you, print a copy."),
    ("Can I change my TDAC after submitting?",
     "Yes, any time before you travel, with Update Arrival Card and your TDAC number, date of birth and nationality. If your name, passport number, nationality or date of birth is wrong, submit a new TDAC: the latest one counts."),
    ("Do I need a TDAC for a transit in Bangkok?",
     "Not if you stay airside and don't pass through immigration. Only travellers who pass the immigration checkpoint and leave the airport fill it in."),
    ("Is the TDAC valid for more than one trip?",
     "No. A TDAC is for one entry on the arrival date you gave. Fill in a new one every time you enter Thailand."),
]
faq_html = "".join('<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ)
faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}, ensure_ascii=False)
howto_ld = json.dumps({"@context": "https://schema.org", "@type": "HowTo", "name": "How to fill in the Thailand Digital Arrival Card (TDAC)",
                       "totalTime": "PT5M", "estimatedCost": {"@type": "MonetaryAmount", "currency": "THB", "value": "0"},
                       "step": [{"@type": "HowToStep", "position": i + 1, "name": h, "text": re.sub(r"<[^>]+>", "", html.unescape(t))}
                                for i, (h, t) in enumerate(STEPS)]}, ensure_ascii=False)

CSS = """<style id="td-css">
/* the TDAC page (w229) */
.th .tv-quick{background:#fff;border:1.5px solid #eadfcb;border-left:6px solid var(--th-red);border-radius:16px;padding:16px 18px;margin:22px 0 6px}
.th .tv-quick p{margin:0 0 8px;font-size:1.02rem;line-height:1.55}.th .tv-quick p:last-child{margin:0}
.th p.tv-src,.th .th-card p.tv-src{font-size:.8rem;color:#777;margin:6px 0 0}
.th .td-steps{list-style:none;counter-reset:td;margin:8px 0 18px;padding:0;display:grid;gap:10px}
.th .td-steps li{counter-increment:td;position:relative;background:#fff;border:1px solid #eadfcb;border-radius:14px;padding:12px 14px 12px 58px;line-height:1.5}
.th .td-steps li::before{content:counter(td);position:absolute;left:14px;top:12px;width:32px;height:32px;border-radius:50%;background:var(--th-red);color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center}
.th .td-steps li>b{display:block;color:var(--th-ink);margin-bottom:2px}.th .td-steps li span{font-size:.95rem}
@media (min-width:900px){.th .td-steps{grid-template-columns:1fr 1fr}}
.th .td-ready{columns:2;column-gap:24px;padding-left:20px;margin:6px 0 10px;line-height:1.6}
@media (max-width:600px){.th .td-ready{columns:1}}
.th .td-next{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));margin:8px 0 6px}
.th .td-next-tile{background:#fff;border:1px solid #eadfcb;border-radius:14px;padding:14px;display:flex;flex-direction:column;gap:6px}
.th .td-next-tile i{width:40px;height:40px;display:block}.th .td-next-tile i svg{width:40px;height:40px}
.th .td-next-tile b{color:var(--th-ink)}.th .td-next-tile span{font-size:.92rem;line-height:1.5;flex:1}
.th .td-next-tile a{color:#a3242c;font-weight:700;text-decoration:underline}.th .td-next-tile em{font-size:.78rem;color:#777;font-style:normal}
.th .tv-faq details{background:#fff;border:1px solid #eadfcb;border-radius:12px;padding:12px 16px;margin:0 0 10px}
.th .tv-faq summary{font-weight:700;cursor:pointer;color:var(--th-ink)}.th .tv-faq details p{margin:10px 0 0;line-height:1.55}
.th .tv-srcs{font-size:.86rem;color:#555;line-height:1.55;padding-left:18px}.th .tv-srcs li{margin:0 0 6px}
</style>
"""

card = lambda h, body, src="", cls="": ('<div class="th-card%s"><h3>%s</h3>%s%s</div>' % (
    " " + cls if cls else "", h, body, '<p class="tv-src">%s</p>' % src if src else ""))

BODY = """<!-- th-body -->
<main class="th">
<section class="hero-blog has-scene">
<h1>Thailand Digital Arrival Card (TDAC): how to fill it in</h1>
<p class="th-lead">Every visitor to Thailand files the TDAC online in the 3 days before arriving. It is free on one official site and takes about 3 to 5 minutes a person. Here are the official steps, and how to avoid the sites that charge for it.</p>
<!--SCENE-->
</section>
<div class="th-band"><div class="th-strip" aria-hidden="true"></div><!--GARLAND--><div class="th-band-in">
<p class="th-bc"><a href="/">Home</a><span>&rsaquo;</span><a href="/thailand?src=tdac_th">Thailand</a><span>&rsaquo;</span>Arrival card</p>
<p class="th-name"><b>TDAC</b><em lang="th">บัตรขาเข้า</em></p>
<p class="th-places">From the Immigration Bureau&rsquo;s own TDAC guide and Thailand&rsquo;s embassies</p>
<div class="th-stamp" role="img" aria-label="Checked 18 December 2026"><b lang="th">ตรวจแล้ว</b><small>Checked<br>18 Dec 2026</small></div>
<nav class="th-facts" aria-label="The TDAC in short">
<a class="th-fact" href="#when"><small>When</small><span>Within 3 days before you arrive</span></a>
<a class="th-fact" href="#fake"><small>Cost</small><span>Free on tdac.immigration.go.th</span></a>
<a class="th-fact" href="#steps"><small>Time</small><span>About 3 to 5 minutes a person</span></a>
<a class="th-fact" href="#family"><small>Families</small><span>Up to 10 travellers in one go</span></a>
</nav>
</div></div>

<div class="content">
<div class="tv-quick">
<p><b>Quick answer.</b> Every non-Thai visitor, by air, land or sea, with or without a visa, babies included, needs a Thailand Digital Arrival Card. Fill it in at tdac.immigration.go.th within 3 days before you arrive. It is free, it is not a visa, and you show the QR code on your phone at immigration.</p>
<p>Staying airside on a transit? You don&rsquo;t need one. Rules change: check the Immigration Bureau&rsquo;s TDAC site before you fly. PackSmart is not linked to the Immigration Bureau and does not fill in the form for anyone.</p>
</div>

<h2 id="fake">Free, on one official site</h2>
<div class="th-grid">
""" + card("Don&rsquo;t pay for the TDAC", "<p>The only official site is tdac.immigration.go.th, and the TDAC is free of charge. Thailand&rsquo;s embassies warn about fraudulent sites: do not make a payment if you are asked to. The Immigration Bureau&rsquo;s own guide is titled &ldquo;No Fees Required&rdquo;.</p><p>Check the address in your browser before you type your passport number.</p>", "Royal Thai Embassies in Canberra (24 November 2025), London (18 November 2026), Abuja and Buenos Aires; Immigration Bureau TDAC guide", "th-warn") + """
""" + card("Help", "<p>The TDAC site&rsquo;s own help address is contact@tdac.immigration.go.th. On arrival, ask airport or immigration staff. If the site is down, keep a screenshot of the error and show it to staff.</p>", "Immigration Bureau, TDAC guide and FAQ (18 December 2026)") + """
</div>

<h2 id="when">Who needs it, and when</h2>
<div class="th-grid">
""" + card("Everyone who isn&rsquo;t Thai", "<p>All non-Thai visitors entering by air, land or sea, whatever their visa: visa exempt, visa on arrival or e-visa. The TDAC is an immigration requirement, not a visa.</p><p>Not needed for crew, technical landings, or a transit where you stay airside and don&rsquo;t pass immigration.</p>", "Royal Thai Embassies in Washington DC and Dubai; Immigration Bureau TDAC FAQ; Royal Thai Embassy, Buenos Aires") + """
""" + card("Within 3 days before you land", "<p>File it within 3 days before arrival, the day of arrival included. You can still do it up until you reach immigration, but the help points at the checkpoint are for exceptional cases: do it online before you fly.</p><p>The TDAC site sends no reminders, and each card is for one entry only.</p>", "Royal Thai Embassies in Washington DC and Kuala Lumpur; Immigration Bureau TDAC FAQ; Tourism Authority of Thailand (4 April 2025)") + """
</div>

<h2 id="ready">What to have ready</h2>
<p class="th-sub">You can&rsquo;t save and finish later, so gather these first. Everything is typed in English.</p>
<ul class="td-ready">
<li>Your passport</li>
<li>Your flight number and arrival date (and your departure flight, if you have it)</li>
<li>The country where you board</li>
<li>Why you are visiting</li>
<li>Your first address in Thailand: hotel or other place, province, district</li>
<li>The countries you stayed in during the last two weeks</li>
<li>An email address to receive the card</li>
</ul>
<p class="tv-src">Immigration Bureau, TDAC guide and FAQ (read 18 December 2026); Royal Thai Embassy, Buenos Aires</p>

<h2 id="steps">The 8 steps, one traveller</h2>
<p class="th-sub">In the order of the Immigration Bureau&rsquo;s TDAC user guide (version for the form of 19 November 2026). In the drop-down lists, type three letters and the matching options appear.</p>
""" + steps_html + """
<p class="tv-src">Immigration Bureau, TDAC user guide; Royal Thai Embassy, Buenos Aires (26 February 2026)</p>

<h2 id="family">Families and groups</h2>
<div class="th-grid">
""" + card("Up to 10 travellers in one go", "<p>After the first traveller&rsquo;s details, tap <b>Add Other Travelers</b>. If the trip and hotel are the same, pick <b>Same as Previous Traveler</b> instead of typing them again. One submission takes up to 10 travellers.</p>", "Immigration Bureau, TDAC user guide and FAQ") + """
""" + card("Children and babies", "<p>Every traveller needs a TDAC, infants and children included. A parent or guardian travelling with the child fills it in for them.</p>", "Immigration Bureau, TDAC FAQ; Royal Thai Embassy, Buenos Aires") + """
</div>

<h2 id="immigration">What you get, and what to show</h2>
<div class="th-grid">
""" + card("A QR code by email", "<p>After you submit, a confirmation email brings your TDAC as a PDF with a QR code. Show it on your phone at the immigration checkpoint. You don&rsquo;t have to print it, but print a copy if you won&rsquo;t have a phone with you.</p>", "Royal Thai Embassy, Buenos Aires; Immigration Bureau, TDAC FAQ") + """
""" + card("No QR code arrived?", "<p>Tell the immigration officer at the checkpoint. Wrong details can mean being refused entry, at the officer&rsquo;s discretion, so check before you submit.</p>", "Immigration Bureau, TDAC FAQ") + """
</div>

<h2 id="before">Before you fly</h2>
<p class="th-sub">Three things travellers sort out in the same week. Optional, and none of them is an entry requirement.</p>
<div class="td-next">""" + next_html + """</div>

<h2 id="change">Changed plans, or a mistake</h2>
<div class="th-grid">
""" + card("Update it before you travel", "<p>Tap <b>Update Arrival Card</b> and search with your TDAC number, date of birth and nationality, then correct the details and submit again. New flight or hotel? Update it, or submit a new form.</p>", "Immigration Bureau, TDAC user guide and FAQ") + """
""" + card("Wrong name or date of birth?", "<p>Your name, nationality and date of birth can&rsquo;t be changed in an update. If one of them, or your passport number, is wrong, submit a new TDAC with the right details: the latest submission is the one that counts.</p>", "Immigration Bureau, TDAC user guide and FAQ") + """
</div>

<h2 id="more">Land and sea, kiosks, languages and the app</h2>
<div class="th-grid">
""" + card("By land or sea", "<p>Same TDAC, same site. The trip field takes a flight or vehicle number.</p>", "Immigration Bureau, TDAC FAQ") + """
""" + card("No phone or no data", "<p>TDAC kiosks stand at 5 airports: Suvarnabhumi, Don Mueang, Phuket, Chiang Mai and Hat Yai. The QR code goes only to your email, so photograph it on the kiosk screen.</p>", "Immigration Bureau, TDAC FAQ") + """
""" + card("Languages", "<p>The TDAC site works in English, Chinese, Japanese, Korean and Russian, but what you type goes in English.</p>", "Immigration Bureau, TDAC guide and FAQ") + """
""" + card("The THIM app", "<p>In June 2026 the Tourism Authority of Thailand said the Immigration Bureau&rsquo;s THIM app was in a pilot, optional, and does not replace the TDAC. The TDAC website is the official way to file it.</p>", "Tourism Authority of Thailand (11 June 2026)") + """
</div>

<h2 id="visa">Do you need a visa as well?</h2>
<p class="th-sub">The TDAC is separate from the visa. Since 15 September 2026, 60 countries and territories can visit for up to 30 days without a visa. Check your passport, and email yourself the answer: <a href="/thailand-visa?src=tdac_th#check" style="color:#a3242c;font-weight:700;">Do I need a visa for Thailand?</a></p>

<h2 id="land-bkk">Landing in Thailand?</h2>
<p class="th-sub">Arrival steps, trains into town, ATMs, SIM and help numbers. No app, works offline: add it to your Home Screen and open it once while online.</p>
<p><a class="th-pg" href="/bkk-pocket?src=tdac_th">Suvarnabhumi Airport &rarr;</a><a class="th-pg" href="/dmk-pocket?src=tdac_th">Don Mueang Airport &rarr;</a><a class="th-pg" href="/hkt-pocket?src=tdac_th">Phuket Airport &rarr;</a><a class="th-pg" href="/cnx-pocket?src=tdac_th">Chiang Mai Airport &rarr;</a></p>

<h2 id="faq">Questions</h2>
<div class="tv-faq">""" + faq_html + """</div>

<h2 id="sources">Sources</h2>
<ul class="tv-srcs">
<li>Immigration Bureau of Thailand: &ldquo;Official Thailand Digital Arrival Card (TDAC) &ndash; No Fees Required&rdquo;, the TDAC user guide and the TDAC FAQ (user guide version 1.20, for the form version of 19 November 2026).</li>
<li>Royal Thai Embassies: Washington DC (visa information, 24 November 2026), Kuala Lumpur (e-visa FAQ, 29 October 2026), Buenos Aires (&ldquo;How to Submit the Thailand Digital Arrival Card&rdquo;, 26 February 2026), London (18 November 2026), Canberra (24 November 2025), Abuja (14 July 2026), Dubai and Manama.</li>
<li>Tourism Authority of Thailand newsroom: the TDAC launch (4 April 2025) and the THIM application (11 June 2026).</li>
</ul>
<p class="th-how">Read on 16 and 18 December 2026. Where those pages say nothing, we leave it out. <a href="/how-we-check">How we check facts</a>. Questions? <a href="/thailand?src=tdac_th#ask">Ask Packy on the Thailand hub</a>, or tap Packy below.</p>
</div>
</main>
"""

LD = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"Article","headline":"Thailand Digital Arrival Card (TDAC): how to fill it in",'
      '"description":%s,"url":"%s","datePublished":"2026-12-18","dateModified":"2026-12-18","inLanguage":"en",'
      '"author":{"@type":"Organization","name":"PackSmart"},"publisher":{"@type":"Organization","name":"PackSmart","url":"https://www.packsmartapp.com/"}}</script>\n'
      '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
      '{"@type":"ListItem","position":1,"name":"Home","item":"https://www.packsmartapp.com/"},'
      '{"@type":"ListItem","position":2,"name":"Thailand","item":"https://www.packsmartapp.com/thailand"},'
      '{"@type":"ListItem","position":3,"name":"Arrival card","item":"%s"}]}</script>\n'
      '<script type="application/ld+json">%s</script>\n'
      '<script type="application/ld+json">%s</script>\n') % (json.dumps(DESC), URL, URL, howto_ld, faq_ld)

GA = """<script>
document.querySelectorAll('.td-next [data-ps-placement] a').forEach(function(a){a.addEventListener('click',function(){try{if(window.gtag)gtag('event','tdac_next',{placement:a.closest('[data-ps-placement]').getAttribute('data-ps-placement')});}catch(x){}});});
</script>"""
SCRIPT = "<!-- th-script -->\n" + GA

css = tp.hub_css(W) + CSS
body = tp.garland(W, BODY)
if body.count("<!--SCENE-->") != 1:
    tp.die(W, "the scene placeholder was not found once")
body = tp.backdrop_html() + body
body = body.replace("<!--SCENE-->", hero_scene.scene("passport-arrival"), 1)
tp.no_outbound(W, body, ("airalo.tpo.lu", "tpo.lu", "safetywing.com"))
page = tp.assemble(W, TITLE, DESC, URL, LD, css, body, SCRIPT)
changed = tp.write(OUT, page)
tp.sitemap(W, URL)

# links in (idempotent, marker ps-tdacpage-link)
LINE = ('<p data-ps="ps-tdacpage-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
        'font-size:0.92rem;margin:20px 0;">The 8 official steps, families, changes and the fake paid sites: '
        '<a href="/thailand-arrival-card?src=%s" style="color:#00C9A7;text-decoration:underline;">How to fill in the TDAC</a></p>')
v = open(VISA, encoding="utf-8").read()
if "ps-tdacpage-link" not in v:
    a = '<p class="th-sub">The Thailand Digital Arrival Card is not a visa, and it does not replace one. You need it with or without a visa.</p>'
    if v.count(a) != 1:
        tp.die(W, "/thailand-visa: the TDAC section's first line was not found once")
    v = v.replace(a, a + "\n" + LINE % "visa_th", 1)
    open(VISA, "w", encoding="utf-8").write(v)
    print("w229: link added to /thailand-visa")
g = open(GUIDE, encoding="utf-8").read()
if "ps-tdacpage-link" not in g:
    m = re.search(r'<strong>&#x1F4A1; Tip:</strong> The <strong>Thailand Digital Arrival Card \(TDAC\)</strong>.*?</p>', g, re.S)
    if not m:
        tp.die(W, "the Thailand guide: the TDAC tip was not found")
    g = g[:m.end()] + "\n" + (LINE % "guide_th") + g[m.end():]
    open(GUIDE, "w", encoding="utf-8").write(g)
    print("w229: link added to the Thailand guide")
print("w229 done. /thailand-arrival-card%s" % (" (written)" if changed else ""))
