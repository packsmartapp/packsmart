#!/usr/bin/env python3
"""
w90: "Travel Medical Insurance for Japan: SafetyWing Essential Explained" (29 Nov 2026, owner), a dedicated SafetyWing
article for SafetyWing's ambassador Growth bonus (Option 2: a dedicated article, at least 1,200 words, opening with a
real travel moment, the price early and per day, Essential, Essential Annual and Complete compared, a cons section,
an FAQ, a unique campaign link throughout and the reward code with how to claim it; no other brands on the page).

PUBLISHED 2 Dec 2026 (owner): SafetyWing approved it for the Growth bonus, so the noindex tag is gone and this script
also adds its card to public/blog.html (after the Japanese etiquette card) and its URL to public/sitemap.xml (both
idempotent). CAMPAIGN is the article's own campaign from the Ambassador dashboard.

Facts, and only these, with where they come from:
  * SafetyWing's own figures: the ambassador Growth bonus page and its plan cards (owner's screenshots, checked
    29 Nov 2026): Essential from US$62.72 per 4 weeks (ages 18 to 39), cover up to 364 days at a time, buy before or
    during a trip, treatment for new, unexpected issues up to US$250,000, hospital stays, surgeries and medications,
    lost checked luggage, travel delays and emergency evacuation, up to 30 days of medical cover in the home country
    (15 if home is the US), optional add-ons (US coverage, adventure sports, electronics theft), not covered:
    pre-existing conditions, maternity, cancer treatment; billed every 4 weeks, not monthly; free cover for children
    up to 10 listed as a feature. Essential Annual: same cover paid once for 364 days, about 10% less than paying every
    4 weeks, about US$734 for 364 days (ages 18 to 39), a US$150 digital prepaid card for eligible medical expenses,
    90 days per visit home, up to 179 days per 364-day period (US home: 45 and 45 per 180 days). Complete: the
    wording of the site's own SafetyWing card (full health insurance, renewable, up to US$1,500,000, year-round home
    country cover, costs more than Essential, 12-month commitment, no pre-existing conditions). Reward code: as w88.
  * Seeing a doctor in Japan: docs/research/japan-health-sources.md (JNTO, checked 26 Nov 2026) and
    docs/research/japan-basics-sources.md (110, 119, the Japan Visitor Hotline).
  * The opening: the owner's own family travels (a child feverish and queasy, delayed luggage, a lost camera; the
    October 2026 road trip by rental minivan). Nothing else is claimed as personal experience, and nothing says the
    owner has used SafetyWing.
Wording follows SafetyWing's content rules and CLAUDE.md: no "recommend" or "best", no advice of the "if you do X,
this plan is for you" kind, no monthly pricing, no other brands, no scare stories.

Run:  python3 tools/w90_safetywing_japan_article.py   then w64, w88, w89, w66, w69, w75 (Packy, health starters,
SafetyWing-only partner buttons), w76, w72.
"""
import json, os, re, sys

ROOT = os.getcwd()
SRC = os.path.join(ROOT, "public", "blog", "portugal-travel-packing-guide.html")
SLUG = "japan-travel-medical-insurance"
OUT = os.path.join(ROOT, "public", "blog", SLUG + ".html")
URL = "https://www.packsmartapp.com/blog/" + SLUG
CODE = "PACKSMART26"
CAMPAIGN = "ari---blog---japan-travel-medical-insurance---dec-2026"   # the campaign name for this article, once made in the dashboard (e.g. "ari---blog---japan-travel-medical-insurance---dec-2026")
CHECKED = "29 November 2026"

def sw(url_kind="nomad"):
    base = "referenceID=26492686&amp;utm_source=26492686&amp;utm_medium=Ambassador"
    if CAMPAIGN:
        base = "referenceID=26492686&amp;campaign={c}&amp;utm_campaign={c}&amp;utm_source=26492686&amp;utm_medium=Ambassador".format(c=CAMPAIGN)
    if url_kind == "complete":
        return "https://explore.safetywing.com/nomad-insurance-complete?selectedPlan=NOMAD_INSURANCE_COMPLETE&amp;" + base
    return "https://safetywing.com/nomad-insurance?" + base

def btn(text, place):
    return ('<p class="sw-go"><a href="%s" target="_blank" rel="nofollow noopener sponsored" data-ps-placement="swj-%s">%s &rarr;</a></p>'
            % (sw(), place, text))

CODEBOX = ('<div class="sw-code" data-ps-placement="swj-code"><b>🎁 Reward code <span>' + CODE + '</span>: 8 weeks of electronics theft cover, free</b>'
           '<ol><li>Open the Nomad Insurance page (any button here).</li><li>Tap one of the <b>pink cameras</b> on the page.</li>'
           '<li>Enter <b>' + CODE + '</b> and tap Redeem <em>before</em> you create your account.</li></ol>'
           '<small>For people who have never had a SafetyWing account, with a new Essential plan (paid every 28 days or yearly). '
           'After the 8 weeks the add-on renews as a normal paid add-on; on annual plans, the cost of 2 months of it comes off the total.</small></div>')
# (B403) the section box leaves out the small print: the top box already says it, and the paragraph above names new members
CODEBOX_SECTION = re.sub(r'<small>.*?</small>', '', CODEBOX)

src = open(SRC, encoding="utf-8").read()
def grab(rx, what):
    m = re.search(rx, src, re.S)
    if not m:
        sys.exit("w90 aborted: %s not found in the Portugal template" % what)
    return m.group(0)
MAIN_CSS = grab(r"\n    <style>\n.*?\n</style>", "main CSS")
MENU_CSS = grab(r'<style id="ps-menu-css">.*?</style>', "menu CSS")
NAV = grab(r'<nav class="nav" id="nav">.*?</nav>', "nav")
SWBOX = grab(r"<!-- SAFETYWING INSURANCE WIDGET -->.*?(?=<footer class=\"footer\">)", "SafetyWing box")
TAIL = grab(r'<footer class="footer">.*</html>', "footer and closing scripts")

TITLE = "Travel Medical Insurance for Japan: SafetyWing Essential Explained for Visitors (2026)"
DESC = "Visiting Japan? How travel medical insurance works there, what SafetyWing's plans cover and don't, and what to do if you need a doctor."

FAQ = [
    ("Can I buy travel medical insurance after I've arrived in Japan?",
     "Yes. SafetyWing says Essential can be bought before or during a trip, and JNTO, Japan's national tourism organisation, notes that there is travel insurance you can buy even after you enter Japan."),
    ("How much does SafetyWing Essential cost?",
     "From around $2 a day: SafetyWing lists Essential from US$62.72 per 4 weeks for ages 18 to 39 (checked " + CHECKED + "). The price rises with age, so check your own quote."),
    ("Can I pay monthly?",
     "Essential is billed every 4 weeks (28 days), not by calendar month. Essential Annual is paid once for 364 days and, according to SafetyWing, costs about 10% less than paying every 4 weeks over the same period."),
    ("Are children covered?",
     "SafetyWing lists free cover for children up to 10 as an Essential feature. Check how it applies to your family on SafetyWing's site before you buy."),
    ("Does it cover a lost or stolen phone or camera?",
     "Electronics theft is an optional add-on, not part of the base plan, and it covers theft. With the reward code " + CODE + ", new members get 8 weeks of it free with a new Essential plan; after that it renews as a normal paid add-on."),
    ("Are pre-existing conditions covered?",
     "No. SafetyWing lists pre-existing conditions, maternity and cancer treatment as not covered by Essential."),
    ("What number do I call in an emergency in Japan?",
     "119 for an ambulance or fire, 110 for the police. The Japan Visitor Hotline (050-3816-2787) helps in English 24 hours a day, including finding a medical institution where you can be seen in English."),
]

FAQ_HTML = "".join('<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in FAQ)
FAQ_LD = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}, ensure_ascii=False)

PHRASES = [
    ("I don't feel well.", "気分が悪いです。", "Kibun ga warui desu."),
    ("My child has a fever.", "子どもが熱を出しました。", "Kodomo ga netsu o dashimashita."),
    ("I feel sick (nauseous).", "吐き気がします。", "Hakike ga shimasu."),
    ("Is there a doctor who speaks English?", "英語を話せる医者はいますか？", "Eigo o hanaseru isha wa imasu ka?"),
    ("I have travel insurance.", "旅行保険に入っています。", "Ryokō hoken ni haitte imasu."),
    ("About how much will it cost?", "だいたいいくらかかりますか？", "Daitai ikura kakarimasu ka?"),
    ("A receipt, please.", "領収書をお願いします。", "Ryōshūsho o onegai shimasu."),
    ("A medical certificate, please.", "診断書をお願いします。", "Shindansho o onegai shimasu."),
]
PHRASE_ROWS = "".join('<tr><td>%s</td><td lang="ja"><b>%s</b><br><small>%s</small></td><td><button type="button" class="sw-say" data-say="%s" aria-label="Hear it in Japanese">🔊</button></td></tr>' % (p[0], p[1], p[2], p[1]) for p in PHRASES)

ARTICLE_CSS = """<style id="swj-css">
.sw-quick{background:#f0faf7;border:1px solid #C8E6DC;border-radius:14px;padding:18px 20px;margin:24px 0}
.sw-quick h3{margin:0 0 8px;font-size:1.05rem;color:#0f0f23}.sw-quick ul{margin:0;padding-left:1.1rem}.sw-quick li{margin:4px 0}
.sw-worry{border:2px solid #0f0f23;border-radius:14px;padding:16px 20px;margin:24px 0;background:#fff}
.sw-worry p{margin:0 0 6px;font-weight:700}.sw-worry ul{margin:0;padding-left:1.1rem}.sw-worry li{margin:5px 0;color:#444}
.sw-go{text-align:center;margin:22px 0}.sw-go a{display:inline-block;background:#E94560;color:#fff!important;font-weight:700;text-decoration:none;border-radius:10px;padding:13px 26px;box-shadow:0 4px 0 #b8304a}
.sw-code{background:#fff;border:2px dashed #F49AB0;border-radius:14px;padding:14px 18px;margin:8px auto 26px;max-width:620px;font-size:.92rem;color:#444}
.sw-code b span{font-family:monospace;color:#E94560;letter-spacing:.04em}.sw-code ol{margin:8px 0;padding-left:1.2rem}.sw-code small{color:#777;line-height:1.5;display:block}
.sw-plans{width:100%;border-collapse:collapse;margin:18px 0;font-size:.92rem}.sw-plans th{background:#00C9A7;color:#fff;text-align:left;padding:10px}
.sw-plans td{border-bottom:1px solid #e5e7eb;padding:10px;vertical-align:top}.sw-plans td:first-child{font-weight:700;width:28%}
.sw-src{font-size:.8rem;color:#888;margin:-8px 0 18px}
.sw-steps{counter-reset:s;list-style:none;padding:0;margin:16px 0}.sw-steps li{counter-increment:s;position:relative;padding:0 0 12px 44px}
.sw-steps li:before{content:counter(s);position:absolute;left:0;top:0;width:30px;height:30px;border-radius:50%;background:#00C9A7;color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center}
.sw-phr{width:100%;border-collapse:collapse;margin:14px 0;font-size:.95rem}.sw-phr td{border-bottom:1px solid #eee;padding:9px 8px;vertical-align:top}.sw-phr td small{color:#888}
.sw-cons{background:#fff7f8;border-left:4px solid #E94560;border-radius:0 12px 12px 0;padding:14px 18px;margin:18px 0}.sw-cons li{margin:6px 0}
.sw-toc{background:#fff;border:1px solid #e5e7eb;border-radius:14px;padding:14px 18px;margin:20px 0}.sw-toc b{display:block;margin-bottom:6px}.sw-toc ol{margin:0;padding-left:1.2rem;columns:2;column-gap:28px;font-size:.92rem}.sw-toc li{margin:3px 0;break-inside:avoid}.sw-toc a{color:#0a8f78}
.sw-cards{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:18px 0}.sw-card{border:2px solid #C8E6DC;border-radius:16px;padding:16px 18px;background:#fff;display:flex;flex-direction:column}.sw-card h3{margin:0;font-size:1.15rem}.sw-price{margin:4px 0 8px;color:#0a8f78;font-weight:700}.sw-card ul{margin:0 0 14px;padding-left:1.1rem;flex:1}.sw-card li{margin:4px 0;font-size:.92rem}.sw-card a{align-self:flex-start;background:#00C9A7;color:#fff!important;text-decoration:none;font-weight:700;border-radius:9px;padding:9px 16px}
.sw-two{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:16px 0}.sw-like,.sw-dislike{border-radius:14px;padding:14px 18px}.sw-like{background:#f0faf7;border:1px solid #C8E6DC}.sw-dislike{background:#fff7f8;border:1px solid #f6c9d2}.sw-two ul{margin:8px 0 0;padding-left:1.1rem}.sw-two li{margin:6px 0;font-size:.92rem}
.sw-decide{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:18px 0}.sw-decide div{background:#fff;border:2px solid #e5e7eb;border-radius:14px;padding:12px;text-align:center}.sw-decide span{display:block;font-size:1.6rem}.sw-decide b{display:block;font-size:.92rem;margin:4px 0}.sw-decide small{display:block;color:#666;font-size:.8rem;line-height:1.35}
.sw-say{border:0;background:#f0faf7;border-radius:999px;width:38px;height:38px;font-size:1.05rem;cursor:pointer}.sw-phr td:last-child{width:46px;text-align:right}
.sw-staffbtn{display:block;margin:10px auto 22px;font:inherit;font-weight:700;background:#0f0f23;color:#fff;border:0;border-radius:10px;padding:12px 20px;cursor:pointer}
.sw-staff{position:fixed;inset:0;z-index:100;background:rgba(15,15,35,.6);display:flex;align-items:center;justify-content:center;padding:16px}.sw-staff[hidden]{display:none}.sw-staff-in{background:#fff;border-radius:18px;padding:22px;max-width:520px;width:100%}.sw-staff-ja{font-size:1.45rem;line-height:1.6;font-weight:700;margin:0 0 12px;color:#0f0f23}.sw-staff-en{color:#666;font-size:.9rem;margin:0 0 14px}.sw-staff-in button{font:inherit;font-weight:700;border:0;background:#E94560;color:#fff;border-radius:10px;padding:10px 18px;cursor:pointer}
.sw-check{list-style:none;padding:0;margin:10px 0}.sw-check li{padding:6px 0;border-bottom:1px solid #f0f0f0}.sw-check input{margin-right:8px;transform:scale(1.15)}
@media(max-width:700px){.sw-cards,.sw-two{grid-template-columns:1fr}.sw-decide{grid-template-columns:1fr 1fr}.sw-toc ol{columns:1}}
.faq-section details{border-bottom:1px solid #eee;padding:12px 0}.faq-section summary{font-weight:700;cursor:pointer}.faq-section details p{margin:8px 0 0;color:#444}
@media(max-width:600px){.sw-plans{font-size:.85rem}.sw-plans td:first-child{width:auto}}
</style>"""

BODY = """
<p style="font-size:0.82rem;color:#999;margin-bottom:0.5rem;padding-bottom:0.8rem;border-bottom:1px solid #eee;">This article contains partner links to SafetyWing. If you buy through them, we may earn a commission, at no extra cost to you. Prices and plan details are SafetyWing's own, checked """ + CHECKED + """; check the current terms before you buy.</p>

<p>It started with a warm forehead at bedtime. By morning one of our kids was pale, a little feverish and queasy, and we were in a hotel room far from home, quietly asking each other the same questions. Do we find a doctor? Where? How do we explain it? And what will it cost? It passed with a day of rest, but the feeling stayed with me.</p>

<p>We did have travel insurance on our trips, from another provider. But in moments like that, having a policy and knowing what to actually do with it felt like two very different things.</p>

<p>It wasn't the only small thing that has gone wrong on our family trips. Our checked luggage once arrived long after we did, and another time we lost a digital camera. None of these were disasters. They were the ordinary hiccups of travelling with children, and each time I realised how much calmer I would have felt knowing exactly what we were covered for, and what to do next.</p>

<figure style="margin:28px 0;text-align:center;"><img src="/images/minivan-beach-japan.webp" alt="A white rental minivan parked on a sandy beach by the sea, with people far off at the water's edge" width="1200" height="700" style="width:100%;height:auto;border-radius:12px;" loading="lazy"><figcaption style="font-size:0.82rem;color:#999;margin-top:8px;font-style:italic;">Our rental minivan on Chirihama Nagisa Driveway in Ishikawa, a beach you can drive on along the Sea of Japan coast. A long way from home, with the whole family on board. Photo: our own, October 2026.</figcaption></figure>

<p>So when we planned our October trip around Japan, with a rental minivan, mountain towns and a lot of driving, I wanted to understand travel medical insurance properly. This guide is what I found: how it works for a visitor to Japan, what SafetyWing's plans cover and what they don't, and what to do if you do need a doctor.</p>

<div class="sw-quick"><h3>The short version</h3><ul>
<li><b>SafetyWing Essential</b> is travel medical insurance from around <b>$2 a day</b> (US$62.72 per 4 weeks for ages 18 to 39).</li>
<li>You can buy it <b>before or during a trip</b>, so it still works if you're already in Japan.</li>
<li>It covers new, unexpected medical issues, hospital stays, lost checked luggage and travel delays. It doesn't cover pre-existing conditions.</li>
<li>Our reward code <b>""" + CODE + """</b> adds 8 weeks of electronics theft cover, free, for new members.</li></ul></div>

""" + btn("See current pricing", "top") + CODEBOX + """

<nav class="sw-toc" aria-label="In this guide"><b>In this guide</b><ol>
<li><a href="#why">Why medical cover matters in Japan</a></li><li><a href="#plans">Essential, Essential Annual and Complete</a></li>
<li><a href="#covers">What Essential covers</a></li><li><a href="#already">Already in Japan? What a new policy can cover</a></li>
<li><a href="#electronics">Electronics theft and our reward code</a></li><li><a href="#doctor">If you need a doctor in Japan</a></li>
<li><a href="#likes">What I like, and what I'd change</a></li><li><a href="#cons">What it doesn't cover</a></li>
<li><a href="#how">How to get covered</a></li><li><a href="#faq">FAQ</a></li></ol></nav>

<div class="sw-worry"><p>Sound familiar?</p><ul>
<li>"What happens if one of the kids gets sick halfway up a mountain?"</li>
<li>"I'm already in Japan. Is it too late to get insured?"</li>
<li>"How would I even explain my symptoms at a Japanese clinic?"</li>
<li>"What if the camera or phone gets stolen?"</li></ul></div>

<h2 id="why">Why medical cover matters in Japan</h2>
<p>Japan's hospitals are excellent, but as a visitor you are outside the national health insurance system, so you pay for treatment yourself. JNTO, Japan's national tourism organisation, says plainly that "there are cases in which medical expenses during a trip to Japan can add up to a high amount", and gives examples: a collision with a bicycle that led to surgery and a 19-day hospital stay came to 7.5 million yen, and a heart attack with a 45-day stay to 10 million yen. JNTO's own advice ends with: "Don't forget to buy travel insurance!"</p>
<figure style="margin:28px 0;text-align:center;"><img src="/images/kanazawa-higashi-chaya.webp" alt="Old wooden teahouses along a stone street in Kanazawa's Higashi Chaya district" width="1200" height="849" style="width:100%;height:auto;border-radius:12px;" loading="lazy"><figcaption style="font-size:0.82rem;color:#999;margin-top:8px;font-style:italic;">Kanazawa's Higashi Chaya district on a grey October afternoon. Photo: our own, October 2026.</figcaption></figure>
<p>Most trips will never need any of that. What a family is far more likely to meet is the small stuff: a fever, a stomach bug, a twisted ankle on a temple staircase. Those are exactly the moments when knowing you're covered lets you simply go and see someone, instead of debating it in a hotel room. JNTO also points out that "there is travel insurance that you can purchase even after you enter Japan", which matters if you've arrived without cover.</p>

<h2 id="plans">SafetyWing's plans: Essential, Essential Annual and Complete</h2>
<p>SafetyWing's Nomad Insurance comes in three ways to pay and two levels of cover. SafetyWing describes Essential as its plan for trips, and Complete as full health insurance for people living abroad.</p>
<div class="sw-cards">
<div class="sw-card"><h3>Essential</h3><p class="sw-price">From around $2 a day</p><ul><li>Travel medical insurance for trips</li><li>Up to 364 days at a time</li><li>Buy before or during a trip</li><li>Paid every 4 weeks, or once a year (Essential Annual)</li></ul><a href="{{SW}}" target="_blank" rel="nofollow noopener sponsored" data-ps-placement="swj-card-essential">See Essential &rarr;</a></div>
<div class="sw-card"><h3>Complete</h3><p class="sw-price">Costs more, 12-month commitment</p><ul><li>Full health insurance for living abroad</li><li>Renewable, cover up to US$1,500,000</li><li>Year-round home country cover</li><li>Built for expats and nomads, not one holiday</li></ul><a href="{{SWC}}" target="_blank" rel="nofollow noopener sponsored" data-ps-placement="swj-card-complete">See Complete &rarr;</a></div>
</div>
<table class="sw-plans"><thead><tr><th></th><th>What it is</th><th>Price (SafetyWing's figures)</th></tr></thead><tbody>
<tr><td>Essential</td><td>Travel medical insurance for up to 364 days at a time. Buy before or during a trip. Paid every 4 weeks.</td><td>From US$62.72 per 4 weeks, ages 18 to 39 (around $2 a day). Rises with age.</td></tr>
<tr><td>Essential Annual</td><td>The same cover as Essential, paid once for 364 days. Includes a US$150 digital prepaid card for eligible medical expenses (the limit restores once documents are approved).</td><td>About US$734 for 364 days, ages 18 to 39; about 10% less than paying every 4 weeks for the same period.</td></tr>
<tr><td>Complete</td><td>Full health insurance for nomads, expats and families living abroad. Renewable, with cover up to US$1,500,000 and year-round home country cover.</td><td>Costs more than Essential, with a 12-month commitment.</td></tr>
</tbody></table>
<p class="sw-src">Source: SafetyWing's own plan pages and ambassador information, checked """ + CHECKED + """. Check the current price for your age and dates before you buy.</p>
<p>In my opinion, for a single trip to Japan the choice is mostly between Essential and Essential Annual. If you travel several times a year, the annual plan's single payment and lower total are worth a look; for one holiday, Essential paid for the weeks you're away keeps things simple.</p>

<h2 id="covers">What Essential covers</h2>
<p>According to SafetyWing, Essential includes:</p>
<ul>
<li>Treatment for new, unexpected illnesses and injuries while travelling, up to US$250,000.</li>
<li>Hospital stays, surgeries and medications.</li>
<li>Lost checked luggage, travel delays and emergency evacuation.</li>
<li>Up to 30 days of medical cover in your home country (15 days if home is the US).</li>
<li>Optional add-ons: US coverage, adventure sports and electronics theft.</li>
</ul>
<p>For families, SafetyWing lists free cover for children up to 10 as part of Essential, which makes a real difference to the total for a family trip. Check how it applies to your own family when you get a quote.</p>
<p>Thinking back to our own small mishaps, the delayed luggage and a child who suddenly felt unwell are precisely the kinds of things on that list, which is what made Essential a great option to look at for a family like ours.</p>

""" + btn("See exactly what's included", "mid") + """

<h2 id="already">Already in Japan? What a new policy can and can't cover</h2>
<p>JNTO notes that you can buy travel insurance after you enter Japan, and SafetyWing sells Essential to people who are already travelling. The catch is the same for every insurer: a policy covers <b>new, unexpected</b> events after it starts, not things that have already happened.</p>
<table class="sw-plans sw-sit"><thead><tr><th>What happened</th><th>Under a policy you buy now</th></tr></thead><tbody>
<tr><td>Your luggage was delayed on arrival, before you bought it</td><td>Generally not covered: it happened first</td></tr>
<tr><td>A child already had a fever when you bought it</td><td>Generally not covered as a new illness</td></tr>
<tr><td>A child falls ill after your cover has started</td><td>May be covered, as a new, unexpected illness</td></tr>
<tr><td>A fall or accident after your cover has started</td><td>May be covered</td></tr>
<tr><td>A flight home delayed after your cover has started</td><td>May be covered, under travel delays</td></tr>
</tbody></table>
<figure style="margin:28px 0;text-align:center;"><img src="/images/gotemba-road.webp" alt="A town street near Gotemba with road signs to Lake Yamanaka and Gotemba station, mountains behind" width="1174" height="790" style="width:100%;height:auto;border-radius:12px;" loading="lazy"><figcaption style="font-size:0.82rem;color:#999;margin-top:8px;font-style:italic;">Driving through Gotemba, near Mt Fuji, with signs to Lake Yamanaka. Photo: our own, October 2026.</figcaption></figure>
<p class="sw-src">A general guide, not a promise: what is covered depends on the policy wording. Check SafetyWing's terms before you buy.</p>

<h2 id="electronics">The electronics theft add-on, and our reward code</h2>
<p>Phones, cameras and laptops do a lot of work on a trip to Japan: maps, train apps, translation and every photo. SafetyWing offers electronics theft cover as an optional add-on to Essential. Note that it covers theft; losing something, as we did with our camera, is a different matter, so read what the add-on covers before you rely on it.</p>
<p>With our reward code <b>""" + CODE + """</b>, new SafetyWing members get <b>8 weeks of the electronics theft add-on free</b> with a new Essential plan, paid every 28 days or yearly. There is no box for the code at checkout, so the order matters:</p>
""" + CODEBOX_SECTION + """

<h2 id="doctor">If you need a doctor in Japan: what to do</h2>
<figure style="margin:28px 0;text-align:center;"><img src="/images/hakuba-river.webp" alt="A rocky river in Hakuba with the Northern Alps behind, under a blue sky" width="1200" height="794" style="width:100%;height:auto;border-radius:12px;" loading="lazy"><figcaption style="font-size:0.82rem;color:#999;margin-top:8px;font-style:italic;">Hakuba, in the Japanese Alps: the chilliest stop of our road trip, and a long way from a big city hospital. Photo: our own, October 2026.</figcaption></figure>
<p>This is the part I wish I'd known before that feverish night. It comes from JNTO's guide for visitors, checked 26 November 2026.</p>
<div class="sw-decide" aria-label="Where to go">
<div><span>💊</span><b>Mild symptoms</b><small>Pharmacy or drugstore</small></div>
<div><span>🏥</span><b>Need a doctor</b><small>Clinic or general hospital, in opening hours</small></div>
<div><span>🚑</span><b>Emergency</b><small>Call 119, or an emergency hospital (24 h)</small></div>
<div><span>☎️</span><b>Unsure, need English</b><small>Japan Visitor Hotline 050-3816-2787 (24 h)</small></div></div>
<ol class="sw-steps">
<li><b>Not serious? Start at a pharmacy.</b> For mild symptoms, a pharmacy or drugstore can help. JNTO notes that some medicines can only be sold when the pharmacist is there.</li>
<li><b>Need a doctor? A clinic or general hospital</b> during regular hours. Outside those hours, or in an emergency, an emergency hospital is open 24 hours.</li>
<li><b>Find one that speaks English.</b> JNTO has a search for medical institutions by area, language and department, and the <b>Japan Visitor Hotline (050-3816-2787)</b> helps in English 24 hours a day, including introductions to medical institutions.</li>
<li><b>Emergency? Call 119</b> for an ambulance (110 for the police). JNTO says to show a short note to someone nearby so they can call for you, and that you cannot choose which hospital you're taken to.</li>
<li><b>At reception,</b> ask for a general estimate of the cost, and fill in the medical information sheet (JNTO has one in English to print or save).</li>
<li><b>Keep the paperwork</b> for your insurance claim: the receipt and, if your insurer asks for it, a medical certificate. Check SafetyWing's claim page for exactly what it needs.</li>
</ol>
<h3>Phrases to show or say</h3>
<p>Save this page on your phone; you can show the Japanese to staff.</p>
<table class="sw-phr"><tbody>""" + PHRASE_ROWS + """</tbody></table>
<p class="sw-src">🔊 plays the Japanese with your phone's own voice, where it has a Japanese voice.</p>
<button type="button" class="sw-staffbtn" id="swStaffBtn">Show a note to staff &rarr;</button>
<div class="sw-staff" id="swStaff" hidden role="dialog" aria-modal="true" aria-label="Note for staff"><div class="sw-staff-in">
<p lang="ja" class="sw-staff-ja">体調が悪いので、医者に診てもらいたいです。<br>英語を話せる医者はいますか？<br>旅行保険に入っています。<br>領収書と診断書をお願いします。</p>
<p class="sw-staff-en">I'm unwell and would like to see a doctor. Is there a doctor who speaks English? I have travel insurance. A receipt and a medical certificate, please.</p>
<button type="button" id="swStaffX">Close</button></div></div>
<h3>What to keep for your claim</h3>
<ul class="sw-check">
<li><label><input type="checkbox"> The receipt: <span lang="ja">領収書</span> (ryōshūsho)</label></li>
<li><label><input type="checkbox"> A medical certificate if asked: <span lang="ja">診断書</span> (shindansho)</label></li>
<li><label><input type="checkbox"> Any prescription or pharmacy receipt</label></li>
<li><label><input type="checkbox"> Your passport details and the dates of your trip</label></li>
<li><label><input type="checkbox"> Your policy number, saved on your phone</label></li></ul>
<p class="sw-src">Check SafetyWing's claim page for exactly which documents it needs.</p>

<h2 id="likes">What I like about SafetyWing, and what I'd change</h2>
<p>Having read through SafetyWing's plans with our own trips in mind, here is my honest take, based on what SafetyWing itself states.</p>
<div class="sw-two"><div class="sw-like"><b>What I like</b><ul>
<li><b>You can buy it once you've left.</b> Useful if you only think about it after landing, or a trip runs longer.</li>
<li><b>A clear daily price</b> for the 18 to 39 age group, from around $2 a day.</li>
<li><b>Children are part of the plan,</b> with free cover for children up to 10 listed as a feature.</li>
<li><b>Annual option:</b> one payment for 364 days, about 10% less, plus a prepaid card for eligible medical costs.</li>
<li><b>Lost checked luggage and travel delays</b> are part of Essential, not an extra.</li></ul></div>
<div class="sw-dislike"><b>What I'd change</b><ul>
<li><b>The price rises with age,</b> so the headline figure isn't what every parent will pay.</li>
<li><b>There's no box for a reward code at checkout;</b> you have to find the pink camera first.</li>
<li><b>Electronics cover is an add-on, and it's for theft,</b> not for losing something.</li>
<li><b>Billing is every 4 weeks,</b> not by calendar month, which takes a moment to get used to.</li></ul></div></div>

<h2 id="cons">What SafetyWing doesn't cover, and when it may not suit you</h2>
<div class="sw-cons"><ul>
<li><b>Pre-existing conditions, maternity and cancer treatment</b> are not covered by Essential. JNTO also notes that travel insurance does not cover perinatal care.</li>
<li><b>The price rises with age.</b> The headline price is for ages 18 to 39; older travellers pay more, so get your own quote.</li>
<li><b>Some activities need the adventure sports add-on,</b> and some are not covered at all. Check SafetyWing's coverage list before a ski or hiking trip.</li>
<li><b>Electronics cover is an add-on, for theft.</b> It is not part of the base plan.</li>
<li><b>Complete is a 12-month commitment</b> and costs more than Essential; it's built for living abroad, not for one holiday.</li>
</ul></div>

<h2 id="how">How to get covered, step by step</h2>
<ol class="sw-steps">
<li>Open the Nomad Insurance page with the button below.</li>
<li>Before anything else, tap a pink camera and enter <b>""" + CODE + """</b> (new members only).</li>
<li>Choose Essential or Essential Annual, your dates and your travellers, and check the price.</li>
<li>Read what's covered and what isn't, then buy. You can do this before you fly or once you're in Japan.</li>
</ol>
""" + btn("Get a SafetyWing quote", "end") + """

<p style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;">Planning the rest of the trip? See our <a href="/japan?src=swj" style="color:#00C9A7;text-decoration:underline;">Japan hub</a>, with airport and station guides, or work out what the whole trip will cost with the <a href="/japan-budget?src=swj" style="color:#00C9A7;text-decoration:underline;">Japan budget planner</a>.</p>

<div class="faq-section" id="faq" style="margin:50px 0 30px;padding:30px 0;border-top:2px solid #f0f0f0;">
<h2 style="font-size:1.6rem;color:#0f0f23;margin-bottom:20px;padding-bottom:8px;border-bottom:3px solid #00C9A7;display:inline-block;">Frequently Asked Questions</h2>
""" + FAQ_HTML + """
</div>
<script>(function(){var V=null;function pick(){var v=speechSynthesis.getVoices();V=v.filter(function(x){return /^ja/i.test(x.lang);})[0]||null;}
if('speechSynthesis' in window){pick();speechSynthesis.addEventListener('voiceschanged',pick);}
document.addEventListener('click',function(e){var b=e.target.closest('.sw-say');if(!b)return;if(!('speechSynthesis' in window))return;speechSynthesis.cancel();var u=new SpeechSynthesisUtterance(b.getAttribute('data-say'));u.lang='ja-JP';if(V)u.voice=V;u.rate=.9;speechSynthesis.speak(u);try{gtag('event','swj_say',{event_category:'engagement'});}catch(x){}});
var s=document.getElementById('swStaff');document.getElementById('swStaffBtn').addEventListener('click',function(){s.hidden=false;try{gtag('event','swj_staff_card',{event_category:'engagement'});}catch(x){}});
document.getElementById('swStaffX').addEventListener('click',function(){s.hidden=true;});s.addEventListener('click',function(e){if(e.target===s)s.hidden=true;});})();</script>
"""

BODY = BODY.replace("{{SW}}", sw()).replace("{{SWC}}", sw("complete"))

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>""" + TITLE.replace("&", "&amp;") + """ | PackSmart</title>
    <meta name="description" content=\"""" + DESC + """">
    <meta name="keywords" content="Japan travel insurance, travel medical insurance Japan, SafetyWing Japan, SafetyWing Essential, doctor in Japan tourist, buy travel insurance in Japan">
    <link rel="canonical" href=\"""" + URL + """">
    <meta property="og:title" content=\"""" + TITLE + """">
    <meta property="og:description" content=\"""" + DESC + """">
    <meta property="og:url" content=\"""" + URL + """">
    <meta property="og:type" content="article">
    <meta property="og:site_name" content="PackSmart">
    <meta property="og:image" content="https://www.packsmartapp.com/og-default.png">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content=\"""" + TITLE + """">
    <meta name="twitter:description" content=\"""" + DESC + """">
    <meta name="twitter:image" content="https://www.packsmartapp.com/og-default.png">
    <meta property="article:author" content="PackSmart">
    <meta property="article:section" content="Travel">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet">
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-0C4Z7VVGPE"></script>
    <script>
        window.dataLayer = window.dataLayer || [];
        function gtag(){dataLayer.push(arguments);}
        gtag('js', new Date());
        gtag('config', 'G-0C4Z7VVGPE');
    </script>
<script type="application/ld+json">""" + json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": TITLE, "description": DESC,
    "image": "https://www.packsmartapp.com/og-default.png", "datePublished": "2026-11-29", "dateModified": "2026-11-29",
    "author": {"@type": "Organization", "name": "PackSmart"}, "publisher": {"@type": "Organization", "name": "PackSmart",
    "logo": {"@type": "ImageObject", "url": "https://www.packsmartapp.com/logo.png"}}}) + """</script>
<script type="application/ld+json">""" + json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.packsmartapp.com"},
    {"@type": "ListItem", "position": 2, "name": "Blog", "item": "https://www.packsmartapp.com/blog"},
    {"@type": "ListItem", "position": 3, "name": "Travel Medical Insurance for Japan", "item": URL}]}) + """</script>""" + MAIN_CSS + """
<style>html,body{overflow-x:hidden;max-width:100vw;} .safetywing-price-widget{max-width:100%;}</style>
""" + MENU_CSS + "\n" + ARTICLE_CSS + """
<script type="application/ld+json">""" + FAQ_LD + """</script>
</head>
<body>
    """ + NAV + """

    <div class="hero-blog" style="background: linear-gradient(rgba(15,15,35,0.3), rgba(15,15,35,0.5)), url('/images/hakuba-valley-road.webp'); background-size: cover; background-position: center 60%;">
        <h1>""" + TITLE.replace("&", "&amp;") + """</h1>
        <div class="meta">November 29, 2026 · 12 min read</div>
        <div class="meta">Travel Insurance</div>
    </div>

    <div class="content">
""" + BODY + """
    </div>

""" + SWBOX

page = HEAD + TAIL
open(OUT, "w", encoding="utf-8").write(page)

# ---- published (2 Dec 2026): a card on /blog after the Japanese etiquette card, and the sitemap URL (idempotent)
BL = os.path.join(ROOT, "public", "blog.html")
bl = open(BL, encoding="utf-8").read()
if ('href="/blog/%s"' % SLUG) not in bl:
    m = re.search(r'(        <a href="/blog/japan-etiquette" class="blog-card".*?        </a>\n)', bl, re.S)
    if not m:
        sys.exit("w90: the Japanese etiquette card (anchor for the new card) was not found on blog.html")
    card = ('\n        <a href="/blog/%s" class="blog-card" data-region="Asia" data-country="japan">\n'
            '            <img class="blog-card-img" src="/images/hakuba-valley-road.webp" alt="A quiet road through farmland in Hakuba with the Japanese Alps behind" loading="lazy">\n'
            '            <div class="blog-card-body">\n'
            '                <span class="tag">Travel Insurance</span>\n'
            '                <h2>Travel Medical Insurance for Japan: SafetyWing Essential Explained for Visitors (2026)</h2>\n'
            '                <p>How travel medical insurance works for visitors to Japan, what SafetyWing&rsquo;s plans cover and don&rsquo;t, and what to do if you need a doctor.</p>\n'
            '                <span class="meta">November 29, 2026 &middot; 12 min read</span>\n'
            '                <br><span class="read-more">Read more &rarr;</span>\n'
            '            </div>\n'
            '        </a>\n') % SLUG
    open(BL, "w", encoding="utf-8").write(bl.replace(m.group(1), m.group(1) + card, 1))
SM = os.path.join(ROOT, "public", "sitemap.xml")
sm = open(SM, encoding="utf-8").read()
if ("/blog/%s</loc>" % SLUG) not in sm:
    entry = "  <url>\n    <loc>%s</loc>\n    <lastmod>2026-12-02</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n" % URL
    if "</urlset>" not in sm:
        sys.exit("w90: sitemap has no </urlset>")
    open(SM, "w", encoding="utf-8").write(sm.replace("</urlset>", entry + "</urlset>", 1))
words = len(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)\b.*?</\1>", " ", BODY, flags=re.S)).split())
print("w90 done. Written: %s (%d words of article text; campaign link %s)." % (os.path.relpath(OUT, ROOT), words, "set" if CAMPAIGN else "NOT set yet"))
