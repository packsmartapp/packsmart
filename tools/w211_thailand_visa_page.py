#!/usr/bin/env python3
"""w211: the page /thailand-visa, "Do I need a visa for Thailand?" (16 Dec 2026, B316, owner: "Do 1 and 2").

One global page that answers the question in its title, like the Japan visa page (w164), in the Thailand pages' look
(tools/thailand_page.py, as /thailand and /thailand-budget): the visa check with its "Email me my visa check"
(tools/thailand_visa_block.py, B314) at the top, then who can visit without a visa and for how long (the table is
built from api/_visa_th.js, so the page, the check and Packy say the same), the TDAC arrival card, money and onward
travel, the land-border limit, the e-visa, extending and overstaying, cash and vapes at customs, 2027, and a short
section for travellers from India pointing to the Thailand guide's #from-india.

Facts ONLY from docs/research/thailand/entry-sources.md (read 16 Dec 2026). Its "Not verified" list is obeyed: no
entry fee as fact (only "proposed, nothing confirmed"), no passport validity rule for the exemption, no extension fee
or form, no overstay ban lengths, no USD 15,000 cash threshold, no vape penalties. Official fees and amounts appear
with their source (the visa on arrival fee, the funds, the overstay fine, the customs limits), as on /thailand; no
partner names in our words, sources named, never linked (D59). "Check current rules"; PackSmart is not a visa agent.

Partner blocks: only the check's labelled "Next for your trip" step (eSIM, travel medical insurance in TAT's words as
not a visa requirement) and the trip cost calculator banner; no tours, car rental, Klook or Booking.com.

Run from the repo root:  python3 -I tools/w211_thailand_visa_page.py   (after w205, w206)
Then: w75 (Packy, country and topic "thailand"), w137, w175, w177 (no), w195, w196, w200, w97, w72, w199,
check_jsonld. It adds itself to the sitemap; links in: the hub's "Before you fly" (tools/thailand_hub_body.html,
w205) and the Thailand guide's visa section (marker ps-thvisapage-link, this script, idempotent).
Hero: the airport-at-dusk-with-a-passport drawing (hero_scene "passport-arrival", as the Japan visa page).
"""
import html
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import thailand_page as tp  # noqa: E402
import thailand_visa_block  # noqa: E402
import tile_icons  # noqa: E402
import hero_scene  # noqa: E402
import budget_banner_th  # noqa: E402

W = "w211"
OUT = os.path.join(PUB, "thailand-visa.html")
URL = "https://www.packsmartapp.com/thailand-visa"
TITLE = "Thailand Visa Requirements 2027: Do I Need a Visa? | PackSmart"
DESC = ("Who can visit Thailand without a visa from 15 September 2026, for how long, the free TDAC arrival card and the e-visa. Check your passport on official rules.")
NOTE = os.path.join(ROOT, "docs", "research", "thailand", "entry-sources.md")
GUIDE = os.path.join(PUB, "blog", "thailand-travel-packing-guide.html")
e = html.escape


def lists():
    js = ("import('" + ROOT + "/api/_visa_th.js').then(V => console.log(JSON.stringify({e30: V.EXEMPT30, e15: V.EXEMPT15,"
          "bi: V.BILATERAL, voa: V.VOA, land: V.LAND_FREE, checked: V.CHECKED})))")
    return json.loads(subprocess.check_output(["node", "-e", js], text=True))


L = lists()
if L["checked"] != "16 December 2026" or len(L["e30"]) != 60 or len(L["voa"]) != 3 or len(L["e15"]) != 2:
    tp.die(W, "api/_visa_th.js changed (date, 60, 15-day or VoA lists): re-read the note and this page")
note = open(NOTE, encoding="utf-8").read()
# every fact this page states, as the note words it; a changed note fails here instead of the page drifting
for must in ('"60 Countries/Territories"', "Fee 2,000 THB", "within 3 days prior to arrival", "FREE of Charge",
             "no more than twice per calendar year", "at least 30 days prior to the departure date",
             "not be submitted more than 90 days in advance", "21 business days", "7-14 working days",
             "can be extended for another period not exceeding 30 days", "solely at the discretion of the immigration officer",
             "The minimum charge is 500 Baht per day but does not exceed 20,000 baht in total",
             "will not be banned for entering Thailand in the following visit", "20,000 Baht per person or 40,000 Baht per family",
             "exceeding USD20,000", "No more than 200 cigarettes", "No more than 1 litre of alcoholic beverage",
             "tourism purposes ONLY", "Only travelers passing through the immigration checkpoint", "Children under 12 are exempt",
             "evidence of onward travel where required", "Electric and electronic cigarettes are illegal in Thailand",
             "No 2027 change to visas or the TDAC was found on an official page"):
    if must not in note:
        tp.die(W, "entry-sources.md no longer says %r" % must)

names = lambda xs: ", ".join(x[1] for x in xs)
non_eu, eu = L["e30"][:-27], L["e30"][-27:]
if eu[0][0] != "austria" or eu[-1][0] != "sweden":
    tp.die(W, "api/_visa_th.js: the EU 27 are no longer the last 27 of the 60")
bi = {d: [x for x in L["bi"] if x[2] == d] for d in (90, 30, 14)}
ROWS = [
    ("30-day visa exemption", "Up to 30 days, tourism", names(sorted(non_eu, key=lambda x: x[1])) + ", and the 27 countries of the European Union (" + names(eu) + ")"),
    ("15-day visa exemption", "Up to 15 days, tourism", names(L["e15"])),
    ("Bilateral agreement", "Up to 90 days", names(bi[90])),
    ("Bilateral agreement", "Up to 30 days", names(bi[30])),
    ("Bilateral agreement", "Up to 14 days, at international airports only", names(bi[14])),
    ("Visa on arrival", "Up to 15 days, tourism; a 2,000 baht fee", names(L["voa"])),
    ("Everyone else", "An e-visa before you travel", "Any passport not listed here"),
]
table = ('<div class="tv-table"><table><thead><tr><th scope="col">Rule</th><th scope="col">Stay</th><th scope="col">Ordinary passports of</th></tr></thead><tbody>'
         + "".join("<tr><th scope=\"row\">%s</th><td>%s</td><td>%s</td></tr>" % (e(a), e(b), e(c)) for a, b, c in ROWS)
         + "</tbody></table></div>")

FAQ = [
    ("Do I need a visa for Thailand?",
     "Not for a tourist trip of up to 30 days if your passport is one of the 60 countries and territories on the visa exemption list, from 15 September 2026. They include the UK, the USA, Australia, Canada, India, the Philippines, Indonesia, Malaysia, Singapore and the 27 EU countries. Check your passport with the visa check on this page."),
    ("Is the 60-day visa exemption still valid?",
     "No. The Tourism Authority of Thailand says the 60-day visa exemption ended on 15 September 2026, when the 30-day and 15-day exemptions took effect."),
    ("Do Indians need a visa for Thailand?",
     "Not for tourism of up to 30 days. The Royal Thai Embassy in New Delhi says the 30-day exemption for Indian ordinary passports is for tourism purposes only and remains effective from 15 September 2026 until further announcement. For a longer stay, apply for an e-visa."),
    ("Is the TDAC a visa?",
     "No. The Thailand Digital Arrival Card is an immigration requirement, not a visa. Every non-Thai visitor fills it in, free, on tdac.immigration.go.th within 3 days before arrival, with or without a visa."),
    ("Can I extend my 30 days in Thailand?",
     "Once, by up to 30 more days, at the discretion of the immigration officer (Royal Thai Embassy, Washington DC). For a longer stay, apply for an e-visa before you travel."),
    ("Can I work or do business on the visa exemption?",
     "No. The exemption is for tourism only. For business, work or study, apply for the right e-visa on thaievisa.go.th."),
]
faq_html = "".join('<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ)
faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}, ensure_ascii=False)

CSS = """<style id="tv-css">
/* the Thailand visa page (w211) */
.th .tv-quick{background:#fff;border:1.5px solid #eadfcb;border-left:6px solid var(--th-red);border-radius:16px;padding:16px 18px;margin:22px 0 6px}
.th .tv-quick p{margin:0 0 8px;font-size:1.02rem;line-height:1.55}.th .tv-quick p:last-child{margin:0}
.th .tv-table{overflow-x:auto;margin:6px 0 14px;border:1px solid #eadfcb;border-radius:14px;background:#fff}
.th .tv-table table{border-collapse:collapse;width:100%;min-width:560px;font-size:.92rem}
.th .tv-table th,.th .tv-table td{text-align:left;vertical-align:top;padding:10px 12px;border-top:1px solid #f0e6d6;line-height:1.45}
.th .tv-table thead th{background:var(--th-red);color:#fff;border-top:0;font-size:.82rem;letter-spacing:.02em}
.th .tv-table tbody th{color:var(--th-reddk);white-space:nowrap}
.th .tv-table tbody tr:nth-child(even){background:#fffaf2}
.th .th-card p.tv-src,.th p.tv-src{font-size:.8rem;color:#777;margin:6px 0 0}
.th .tv-faq details{background:#fff;border:1px solid #eadfcb;border-radius:12px;padding:12px 16px;margin:0 0 10px}
.th .tv-faq summary{font-weight:700;cursor:pointer;color:var(--th-ink)}.th .tv-faq details p{margin:10px 0 0;line-height:1.55}
.th .tv-srcs{font-size:.86rem;color:#555;line-height:1.55;padding-left:18px}.th .tv-srcs li{margin:0 0 6px}
@media (max-width:600px){.th .tv-table tbody th{white-space:normal}}
</style>
"""

card = lambda h, body, src="", cls="": ('<div class="th-card%s"><h3>%s</h3>%s%s</div>' % (
    " " + cls if cls else "", h, body, '<p class="tv-src">%s</p>' % src if src else ""))

BODY = """<!-- th-body -->
<main class="th">
<section class="hero-blog has-scene">
<h1>Do I need a visa for Thailand?</h1>
<p class="th-lead">Since 15 September 2026, passport holders of 60 countries and territories can visit Thailand for tourism for up to 30 days without a visa. Check your passport, then read what every visitor needs at the border.</p>
<!--SCENE-->
</section>
<div class="th-band"><div class="th-strip" aria-hidden="true"></div><!--GARLAND--><div class="th-band-in">
<p class="th-bc"><a href="/">Home</a><span>&rsaquo;</span><a href="/thailand?src=visa_th">Thailand</a><span>&rsaquo;</span>Visa</p>
<p class="th-name"><b>Visa</b><em lang="th">วีซ่า</em></p>
<p class="th-places">Rules for ordinary passports, from Thailand&rsquo;s official pages</p>
<div class="th-stamp" role="img" aria-label="Checked 16 December 2026"><b lang="th">ตรวจแล้ว</b><small>Checked<br>16 Dec 2026</small></div>
<nav class="th-facts" aria-label="The rules in short">
<a class="th-fact" href="#who"><small>No visa</small><span>30 days for 60 countries and territories</span></a>
<a class="th-fact" href="#tdac"><small>Everyone</small><span>Free TDAC arrival card, within 3 days</span></a>
<a class="th-fact" href="#money"><small>Funds</small><span>20,000 baht a person on the exemption</span></a>
<a class="th-fact" href="#evisa"><small>e-visa</small><span>Apply 30 to 90 days ahead</span></a>
</nav>
</div></div>

<div class="content">
<div class="tv-quick">
<p><b>Quick answer.</b> If your passport is on the 30-day list (the UK, the USA, Canada, Australia, India, the Philippines, Indonesia, Malaysia, Singapore, the EU and more), you need no visa for a tourist trip of up to 30 days. Some passports get 15, 14 or 90 days, three get a visa on arrival, and everyone else applies for an e-visa before travelling.</p>
<p>Whatever your passport, fill in the free Thailand Digital Arrival Card online within 3 days before you arrive. Rules change: check current rules on the Ministry of Foreign Affairs&rsquo; and the Royal Thai Embassy&rsquo;s pages before you book. PackSmart is not a visa agent.</p>
</div>

<h2 id="check">Check your passport</h2>
<p class="th-sub">Pick your passport and where you live. You can email yourself the answer.</p>
<!--VISA-->

<h2 id="who">Who can visit without a visa, and for how long</h2>
<p class="th-sub">From 15 September 2026, four Ministry of Interior announcements replaced the 60-day visa exemption with these rules (Tourism Authority of Thailand, 1 September 2026). The table follows the Ministry of Foreign Affairs&rsquo; Visa Division summary.</p>
""" + table + """
<div class="th-grid">
""" + card("Tourism only", "<p>The 30-day and 15-day exemptions are for tourism. Business, work, study and long stays need a visa: apply for the right e-visa before you travel.</p><p>The Ministry&rsquo;s summary adds that immigration forms or arrival information may be required.</p>", "Tourism Authority of Thailand, 1 September 2026; Ministry of Foreign Affairs, Visa Division summary") + """
""" + card("Visa on arrival: three countries", "<p>From 15 September 2026 only passport holders of Azerbaijan, Belarus and Serbia can get a visa on arrival, at designated immigration checkpoints, for a fee of 2,000 baht. India and the other countries that used to be on the list are not on it any more.</p><p>A Thai embassy lists the conditions as a stay of up to 15 days, the fee in cash in Thai baht, a completed form, one photo, a fully paid onward ticket used within 15 days, and 10,000 baht per person or 20,000 per family. Its page dates from 2024, so check before you go.</p>", "Ministry of Foreign Affairs, Visa Division summary; Royal Thai Embassy, Copenhagen") + """
</div>

<h2 id="tdac">The TDAC arrival card: every visitor</h2>
<p class="th-sub">The Thailand Digital Arrival Card is not a visa, and it does not replace one. You need it with or without a visa.</p>
<p data-ps="ps-tdacpage-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">The 8 official steps, families, changes and the fake paid sites: <a href="/thailand-arrival-card?src=visa_th" style="color:#00C9A7;text-decoration:underline;">How to fill in the TDAC</a></p>
<div class="th-grid">
""" + card("Who and when", "<p>Every non-Thai visitor entering by air, land or sea fills it in online within 3 days before arrival, the day of arrival included. You can still complete it right up until you go through immigration.</p>", "Royal Thai Embassies in Washington DC (24 November 2026), Kuala Lumpur and Buenos Aires") + """
""" + card("Free, on one official site", "<p>It is free. Use the Immigration Bureau&rsquo;s site, tdac.immigration.go.th, and be careful of any website that charges a fee for it. An acknowledgement email arrives after you submit.</p>", "Royal Thai Embassies in Manama, Buenos Aires and Dubai") + """
""" + card("Changing planes in Bangkok?", "<p>If you stay airside and do not pass through immigration, you do not need a TDAC. Only travellers who pass the immigration checkpoint and leave the airport fill it in.</p>", "Royal Thai Embassy, Buenos Aires") + """
</div>

<h2 id="money">Money, onward ticket and where you stay</h2>
<div class="th-grid">
""" + card("Show you can pay for your stay", "<p>Officers may ask. For the visa exemption, Thai embassies give 20,000 baht per person or 40,000 baht per family, in cash or the same amount in another currency. Children under 12 are exempt.</p><p>The Tourism Authority of Thailand calls this a travel-preparation reminder, not a new measure: funds should be readily accessible, and entry decisions rest with the Immigration Bureau&rsquo;s officers.</p>", "Royal Thai Embassy, Washington DC (24 November 2026); Tourism Authority of Thailand (6 July 2026)") + """
""" + card("Onward ticket and hotel", "<p>The Tourism Authority of Thailand says the rules that stay the same include evidence of onward travel where required, and accommodation details. Have your return or onward booking and your first hotel to hand.</p>", "Tourism Authority of Thailand (6 July 2026)") + """
</div>

<h2 id="land">Arriving by land</h2>
<div class="th-grid">
""" + card("Twice a calendar year", "<p>On the 30-day or 15-day exemption, entries by land can generally be used no more than twice per calendar year. Nationals of Malaysia, Brunei, Indonesia and Singapore are not limited.</p>", "Tourism Authority of Thailand, 1 September 2026") + """
</div>

<h2 id="evisa">When you need an e-visa</h2>
<div class="th-grid">
""" + card("Who applies", "<p>Anyone whose passport is not on an exemption or visa on arrival list, anyone travelling for something other than tourism, and anyone who wants to stay longer than the exemption allows.</p>", "Ministry of Foreign Affairs, Visa Division summary; Royal Thai Embassy, New Delhi (27 July 2026)") + """
""" + card("Where and when", "<p>Apply on the official e-visa site, thaievisa.go.th. Applications are handled by the Thai embassy or consulate for the country you are in, and one made from elsewhere is rejected, with no refund.</p><p>Apply at least 30 days before you travel and no more than 90 days before. Processing time depends on the embassy: Washington DC says 21 business days, Kuala Lumpur about 7 to 14 working days.</p>", "Royal Thai Embassies in Washington DC (24 November 2026) and Kuala Lumpur (29 October 2026)") + """
</div>

<h2 id="longer">Staying longer, and overstaying</h2>
<div class="th-grid">
""" + card("Extending the 30 days", "<p>The exemption can be extended once, by up to 30 more days, solely at the discretion of the immigration officer. A visa on arrival cannot be extended, except for illness.</p>", "Royal Thai Embassies in Washington DC (24 November 2026) and Copenhagen") + """
""" + card("Overstaying", "<p>An overstay of less than 90 days is fined 500 baht a day, up to 20,000 baht in total. If you pay before you leave, you will not be banned from your next visit; otherwise you can be deported and banned for a time that depends on how long you overstayed.</p>", "Royal Thai Embassy, Canberra", "th-warn") + """
</div>

<h2 id="customs">Cash and vapes at customs</h2>
<div class="th-grid">
""" + card("Cash", "<p>Declare foreign currency over USD 20,000, or the same in another currency, when you bring it in or take it out.</p>", "Royal Thai Embassy, London (2 November 2026)") + """
""" + card("Duty-free", "<p>Up to 200 cigarettes or 250 g of tobacco, 1 litre of alcohol, and personal belongings worth no more than 20,000 baht in total. Excess goes in the Customs box, or you can be prosecuted.</p>", "Airports of Thailand, Suvarnabhumi Airport") + """
""" + card("Vapes", "<p>Thailand&rsquo;s government says electric and electronic cigarettes are illegal in Thailand and tourists may not bring them in. Leave vapes and refills at home.</p>", "Royal Thai Government portal, thailand.go.th", "th-warn") + """
</div>

<h2 id="y2027">Anything changing in 2027?</h2>
<p class="th-sub">When we checked on 16 December 2026, no change to visas or the TDAC for 2027 was on an official page. You may read about an entry fee for foreign visitors: it has been proposed, nothing is confirmed on an official page, so check before you travel.</p>

<h2 id="from-india">Travelling from India</h2>
<p class="th-sub">India is on the 30-day list. The Royal Thai Embassy in New Delhi says the 30-day exemption for Indian ordinary passports is for tourism purposes only and remains effective from 15 September 2026 until further announcement (4 December 2026). To stay longer, apply for an e-visa on thaievisa.go.th. Flights, money and packing from India: <a href="/blog/thailand-travel-packing-guide?src=visa_th#from-india" style="color:#a3242c;">our Thailand guide&rsquo;s section for travellers from India</a>.</p>

<!--BUDGET-->

<h2 id="land-bkk">Landing in Thailand?</h2>
<p class="th-sub">Arrival steps, trains into town, ATMs, SIM and help numbers. No app, works offline: add it to your Home Screen and open it once while online.</p>
<p><a class="th-pg" href="/bkk-pocket?src=visa_th">Suvarnabhumi Airport &rarr;</a><a class="th-pg" href="/dmk-pocket?src=visa_th">Don Mueang Airport &rarr;</a><a class="th-pg" href="/hkt-pocket?src=visa_th">Phuket Airport &rarr;</a><a class="th-pg" href="/cnx-pocket?src=visa_th">Chiang Mai Airport &rarr;</a></p>

<h2 id="faq">Questions</h2>
<div class="tv-faq">""" + faq_html + """</div>

<h2 id="sources">Sources</h2>
<ul class="tv-srcs">
<li>Ministry of Foreign Affairs of Thailand, Visa Division: &ldquo;The revision of Thailand&rsquo;s visa exemption and VoA schemes, 2026&rdquo; (status as of 31 August 2026, effective 15 September 2026).</li>
<li>Tourism Authority of Thailand newsroom: the new 30-day and 15-day visa exemption rules (1 September 2026); the reminder on proof of funds (6 July 2026, modified 15 August 2026).</li>
<li>Royal Thai Embassies: Washington DC (visa information, 24 November 2026), New Delhi (visa page, 4 December 2026; notice of 27 July 2026), Kuala Lumpur (e-visa FAQ, 29 October 2026), Copenhagen (visa on arrival), Canberra (overstay), London (currency, 2 November 2026), Buenos Aires, Dubai and Manama (TDAC).</li>
<li>Airports of Thailand, Suvarnabhumi Airport: guidelines for airport passengers. Royal Thai Government portal: e-cigarettes.</li>
</ul>
<p class="th-how">All read on 16 December 2026. Where those pages say nothing, we leave it out. <a href="/how-we-check">How we check facts</a>. PackSmart is not a visa agent and is not linked to any embassy. Questions? <a href="/thailand?src=visa_th#ask">Ask Packy on the Thailand hub</a>, or tap Packy below.</p>
</div>
</main>
"""

LD = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"Article","headline":"Do I need a visa for Thailand?",'
      '"description":%s,"url":"%s","datePublished":"2026-12-16","dateModified":"2026-12-16","inLanguage":"en",'
      '"author":{"@type":"Organization","name":"PackSmart"},"publisher":{"@type":"Organization","name":"PackSmart","url":"https://www.packsmartapp.com/"}}</script>\n'
      '<script type="application/ld+json">{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
      '{"@type":"ListItem","position":1,"name":"Home","item":"https://www.packsmartapp.com/"},'
      '{"@type":"ListItem","position":2,"name":"Thailand","item":"https://www.packsmartapp.com/thailand"},'
      '{"@type":"ListItem","position":3,"name":"Visa","item":"%s"}]}</script>\n'
      '<script type="application/ld+json">%s</script>\n') % (json.dumps(DESC), URL, URL, faq_ld)

SCRIPT = "<!-- th-script -->\n" + budget_banner_th.FLOAT

css = tp.hub_css(W).replace("</style>", budget_banner_th.CSS + "</style>", 1) + CSS
body = tp.garland(W, BODY)
for ph in ("<!--SCENE-->", "<!--VISA-->", "<!--BUDGET-->"):
    if body.count(ph) != 1:
        tp.die(W, "the %s placeholder was not found once" % ph)
body = tp.backdrop_html() + body
body = body.replace("<!--SCENE-->", hero_scene.scene("passport-arrival"), 1)
body = body.replace("<!--VISA-->", thailand_visa_block.block(
    tile_icons.DRAW, '<a href="/thailand?src=visa_th#ask" style="color:#a3242c;">Ask Packy on the Thailand hub</a>'), 1)
body = body.replace("<!--BUDGET-->", budget_banner_th.html("visa_th"), 1)
tp.no_outbound(W, body, ("airalo.tpx.li", "airalo.tpo.lu", "tpo.lu", "safetywing.com"))
page = tp.assemble(W, TITLE, DESC, URL, LD, css, body, SCRIPT)
changed = tp.write(OUT, page)
tp.sitemap(W, URL)

# a link in from the Thailand guide's visa section (idempotent, marker ps-thvisapage-link)
g = open(GUIDE, encoding="utf-8").read()
if "ps-thvisapage-link" not in g:
    import re
    m = re.search(r'<h2 id="visa">.*?</h2>\s*<p>.*?</p>', g, re.S)   # after the visa section's first paragraph
    if not m:
        tp.die(W, "the Thailand guide: the visa heading and its first paragraph were not found")
    line = ('\n<p data-ps="ps-thvisapage-link" style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;'
            'font-size:0.92rem;margin:20px 0;">Every rule by passport, the TDAC arrival card and a visa check you can email yourself: '
            '<a href="/thailand-visa?src=guide_th" style="color:#00C9A7;text-decoration:underline;">Do I need a visa for Thailand?</a></p>')
    g = g[:m.end()] + line + g[m.end():]
    open(GUIDE, "w", encoding="utf-8").write(g)
    print("w211: link added to the Thailand guide's visa section")
print("w211 done. /thailand-visa%s" % (" (written)" if changed else ""))
