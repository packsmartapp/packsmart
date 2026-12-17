#!/usr/bin/env python3
"""
w214: the Phuket Airport (HKT) Pocket Guide, /hkt-pocket (16 Dec 2026, B330, owner: "some airport pocket guides are
left", after the two Bangkok guides went live). The island's airport, for Patong, Kata, Karon and Phuket Town.

Writes public/hkt-pocket.html, public/hkt-sw.js (cache hkt-pocket-vN, network-first) and public/hkt-pocket.webmanifest
through the shared shell tools/th_pocket.py (as w207, w208 and w215). Icons: node tools/bkk_icons.mjs hkt.

Facts only from docs/research/thailand/phuket-sources.md (Airports of Thailand's Phuket pages, and the two bus
operators' own timetables and fares for the buses AOT lists), entry-sources.md (the Digital Arrival Card),
money-safety-sources.md (emergency numbers) and suvarnabhumi-sources.md (the Customs Department's duty-free
allowances). Sources named in plain text with their read date, never linked (D59). Official fares only as the note
quotes them (D64: the two buses, the taxi fee and the fixed counter fares AOT lists). Where the sources disagree
(the 8411 bus's last departure) the guide says to check at the stop instead of picking one. Utility first (D51);
the eSIM partner link comes after the facts, labelled "(partner link)".

Not in tools/pocket_guides.json (the Japan scripts read it). The /thailand hub and the Bangkok guides link it.
Run: python3 tools/w214_hkt_pocket.py, then w143, w210, w200, w137, w97, w72. Bump V below when the page changes shape.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), "tools"))
from th_pocket import D, build, xguide, card, next_card, notes_say, partner, src_line, tel, ul, WORDS  # noqa: E402

W = "w214"
V = "hkt-pocket-v1"
KEY, PAGE = "hkt", "/hkt-pocket"
CHECKED = "16 December 2026"
NAME = "Phuket Airport Pocket Guide"
DESC = ("Phuket Airport (HKT) in your pocket, offline: which terminal, the Smart Bus to Patong and the beaches, the bus "
        "to Phuket Town, taxis, ATMs, SIM cards, Wi-Fi, help and connections. By PackSmart.")
ESIM = "https://airalo.tpo.lu/prwfnFBe"
TRANSFER = "https://tpo.lu/qC7T0DP8"        # private airport transfer (Welcome Pickups home page; w121 gives each page its own Sub ID, B337)            # the Thailand eSIM page (same link as the /thailand hub)
NOTES = ["phuket-sources.md", "entry-sources.md", "money-safety-sources.md", "suvarnabhumi-sources.md"]
AOT = "Airports of Thailand"

# every fact the guide states, as it appears in the notes: the build stops if a note no longer says it
MUST = ["Two terminals: the International Terminal and the Domestic Terminal, joined by a connecting path on Level 2",
        "International departure hall: Level 3", "Domestic departure hall: Level 2", "Arrivals and baggage claim: Level 1 in both",
        "Belts No. 1 – 5 for international; No. 6 – 10 for domestic",
        "AOT Ground Aviation Services (AOTGA) near Reclaim Baggage No. 1",
        "Kasikorn Bank exchange counter (KBANK): International, Floor 1, arrival zone, public area, 24 hours",
        "Krungthai Bank ATM (KTB): Domestic, Floor 2, public area, 24 hours",
        "7-Eleven: International, Floor 1, arrival zone, public area, 24 hours",
        "AIS (\"SIM cards for travelers, both Thai and international\"): International, Floor 1, arrival zone, public area, 24 hours",
        "DTAC (SIM cards, add-on packages, top-ups): International, Floor 1, arrival zone, public area, 24 hours",
        "TRUEMOVE (\"Internet SIM cards\"): International, Floor 1, Baggage claim 4",
        "@ Airport Free Wi-Fi by NT", "immediately for 60 minutes",
        "No left-luggage or luggage storage entry was found",
        "Medical Clinic: 1st floor, International Terminal, open 24 hours",
        "First Aid: 1st floor, Domestic Terminal, open 8.00-17.00 hrs. (Mon-Fri)",
        "Boots: International, Floor 4, departure zone, transit area, 24 hours",
        "International: information counter, Floor 3, departure zone. Domestic: information counter, Floor 2, departure zone.",
        "baggage.services@airportthai.co.th", "Muslim Prayer Room: Floor 3, public area, 24 hours",
        "Complimentary wheelchairs", "phone +66 76-351111 and +66 76-352302", "Phone +66 76 327 100",
        "Line @tacphuket", "Tourist Police: 1155",
        "walk you along the connecting path to the Swing Gate area of the International Terminal (Level 2)",
        "Transfer bags are moved to the next flight by the airline's sorting staff",
        "immigration entry stamp and customs",
        "international at least 120 minutes; international to domestic at least 150 to 180 minutes",
        "not over 56 x 40 x 23 cm", "maximum weight 7 kg (15 lbs)", "at least 45 minutes before boarding",
        "goods worth 20,000 baht or more per person are shown to customs before check-in",
        "Go to the exit 3 and turn left, follow the sign, to the public transport parking area.",
        "Operation Hour 8.00A.M. - 9.00P.M.",
        "Fare: airport to Bus Terminal 1 (Phuket Town), Rang Hill, Surakul Stadium, Central / Big C, By Pass, Koh Kaew or Robinson: 100 baht",
        "\"We do not serve to those areas\"", "approximate travelling time of 1.15 hour",
        "Phone 080 465 5666",
        "Boarding: \"outside the Domestic Terminal at Exit 3\"", "Airport ⇄ Patong ⇄ Rawai \"100 ฿ flat\"",
        "Children under 6 ride free with a paying adult", "contactless Visa, Mastercard or JCB card",
        "From the airport: 08:15, 09:00, then every 30 minutes from 09:30 to 22:00, then 22:40 and 23:30 (last)",
        "08:15 from the airport reaches PEA Patong 09:35", "\"Start 16 January 2026 Onwards\"",
        "Operator: Phuket City Development Co., Ltd., phone 086 306 1257",
        "starting at 150 baht for the first 2 kilometers, with an additional airport taxi fee of 100 baht as stipulated by the Ministry of Transport",
        "Domestic, Floor 1, arrival zone, public area, 24 hours. Phone +66 800687548",
        "\"Enter the city 650 THB, Patong Beach 800 THB, Kata Beach 1000 THB, Rawai Beach 900 THB\"",
        "\"Cost : Town 150 THB Patong 180 THB Kata, Rawai 200 THB\"",
        "Grab: Entrance 1, Main Terminal, Floor 1, arrival zone, public area, open until 12.00 AM",
        "within 3 days", "tdac.immigration.go.th", "\"Tourist police: 1155\"", "\"Ambulance: 1669\"", "\"Police: 191\"",
        "200 cigarettes or 250 g of tobacco", "no more than 1 litre of alcohol", "20,000 baht in total"]
notes_say(W, NOTES, MUST)


def read(page):
    return src_line("%s, %s, read 16 December 2026." % (AOT, page))


# ---------------------------------------------------------------- the tabs
ARRIVE = "".join([
    '<div class="lead"><b>Two terminals, International and Domestic</b>, joined on Level 2. Arrivals are on Level 1 '
    'in both. Everything here works without signal once this page is saved on your phone.</div>',
    card("passport", "Flying in from abroad? The Digital Arrival Card", ul([
        "Every non-Thai visitor fills in the <b>Thailand Digital Arrival Card (TDAC)</b> online, <b>within 3 days before arrival</b>. It is <b>free</b>.",
        "Only on the Immigration Bureau's own site, <b>tdac.immigration.go.th</b>. Be careful of sites that charge a fee.",
        "It is not a visa. Already in Thailand and flying in from Bangkok? You did this when you first arrived."]) +
        src_line("Royal Thai Embassies (Washington, Buenos Aires, Dubai, Manama), read 16 December 2026.")),
    card("list", "Your arrival in 5 steps", '<ol class="steps">'
        "<li><b>Passport control</b> (international flights): priority lane for seniors (over 70), pregnant travellers, infants and passengers with disabilities.</li>"
        "<li><b>Health and quarantine checks</b> (international flights).</li>"
        "<li><b>Baggage claim</b>: belts <b>1 to 5</b> are international, <b>6 to 10</b> domestic. Bag missing or damaged? Baggage service desks by belts 1 and 5 (international) and belt 6 (domestic).</li>"
        "<li><b>Customs</b> (international): Green Line if you have nothing to declare, Red Line if you do (allowances in the Leaving tab).</li>"
        "<li><b>Out to the hall</b>: cash, SIM cards and the buses to the beaches are on the next tabs.</li></ol>" +
        read("\"Arrival Procedure\"")),
    card("wifi", "Free Wi-Fi", "<p>Network <b>@ Airport Free Wi-Fi by NT</b>. Enter your email and accept the terms: <b>60 minutes</b> of internet. "
        "Airports of Thailand advises against banking on public Wi-Fi.</p>" +
        read("\"How to use Airport Free Wi-Fi by NT\"")),
    card("help", "Who to ask", ul([
        "<b>Airport Information</b>: International terminal, Floor 1, arrivals, 24 hours. Phone 076 351 111.",
        "<b>Tourist Assistance Center</b> (Ministry of Tourism and Sports): International terminal, Floor 1, arrivals. Phone 076 327 100, LINE @tacphuket."]) +
        read("\"Airport Information\" and \"Tourist Assistant center\"")),
])

TOWN = "".join([
    '<div class="lead"><b>To the beaches and Phuket Town.</b> Two public buses leave from <b>Exit 3 of the Domestic '
    'terminal</b>: landed at International? Walk over. Fares and times change: check at the stop.</div>',
    card("bus", "Phuket Smart Bus: Patong, Kata, Karon, Rawai", ul([
        "Boards outside the <b>Domestic terminal, Exit 3</b>.",
        "<b>100 baht flat</b>, any stop (Phuket Smart Bus, checked 16 December 2026). Under 6 ride free with an adult.",
        "Pay with a <b>contactless Visa, Mastercard or JCB card</b>, a Thai QR banking app or cash (exact fare helps).",
        "From the airport: <b>08:15</b>, 09:00, then every 30 minutes to 22:00, then 22:40 and <b>23:30</b> (last). The 08:15 reaches Patong at 09:35.",
        "Along the west coast: Surin, Kamala, <b>Patong</b>, <b>Karon</b>, <b>Kata</b> and Rawai.",
        "Phone 086 306 1257."]) +
        src_line("Phuket Smart Bus, its timetable from 16 January 2026, read 16 December 2026; Airports of Thailand, \"Smart Bus\".")),
    card("bus", "Airport Bus 8411: Phuket Town", ul([
        "Orange buses. At <b>Exit 3</b>, turn left and follow the signs to the public transport stop.",
        "<b>100 baht</b> to Central, Surakul Stadium, Rang Hill and Bus Terminal 1 in Phuket Town (Airport Bus Phuket, checked 16 December 2026). About 1 hour 15 minutes.",
        "It does <b>not</b> go to Patong, Kata or Karon: take the Smart Bus for those.",
        "Times: Airports of Thailand lists 08:00 to 21:00; the operator's own timetable runs later. Check the last bus at the stop.",
        "Pay on the bus, by QR code or cash. Phone 080 465 5666."]) +
        src_line("Airport Bus Phuket, its fare table and timetable, read 16 December 2026; Airports of Thailand, \"Airport Bus\".")),
    card("car", "Taxis and limousines", ul([
        "<b>Metered taxi</b> (EVme): Domestic terminal, Floor 1, 24 hours. From <b>150 baht</b> for the first 2 km, plus a <b>100 baht airport fee</b> (a Ministry of Transport rule).",
        "<b>Fixed-price counters</b>, Floor 1 arrivals, until midnight. Airports of Thailand lists: a limousine at 650 baht into Phuket Town, 800 to Patong, 1,000 to Kata, 900 to Rawai; a minibus at 150 to Town, 180 to Patong, 200 to Kata and Rawai.",
        "The pages do not say whether a fare is per person or per car: ask at the counter before you pay."]) +
        read("\"EVme VIP Taxi\", \"Minibus-Taxi\" and \"P.M.K. Taxi Minibus\"") +
        '<p class="alt">Rather be met? A private transfer is booked before you fly, also for the trip back to the airport.</p>' +
        partner(TRANSFER, "Private airport transfer", "A driver meets you in arrivals, fixed price paid ahead", "hkt-pocket-transfer")),
    card("phone", "Grab (ride-hailing)", "<p>Counter at <b>Entrance 1</b>, Floor 1 arrivals, until midnight. Fares as shown in the Grab app.</p>" +
        read("\"Grab\"")),
])

MONEY = "".join([
    '<div class="lead"><b>Cash and a phone line.</b> Listed by Airports of Thailand; "24 hours" is their listing.</div>',
    card("money", "ATMs and money exchange", ul([
        "<b>Kasikorn Bank exchange</b>: International terminal, <b>Floor 1</b> arrivals hall, 24 hours.",
        "Siam Commercial Bank and Bangkok Bank exchange counters in the International terminal, 24 hours.",
        "<b>Krungthai Bank ATM</b>: Domestic terminal, Floor 2, 24 hours.",
        "A 7-Eleven in the international arrivals hall, 24 hours. No rates or fees are listed."]) +
        read("\"Bank/ATM/Exchange Counter\"")),
    card("phone", "Thai SIM cards", ul([
        "<b>AIS</b>, <b>dtac</b> and <b>TRUE</b>: International terminal, <b>Floor 1</b> arrivals, 24 hours (TRUE also by baggage belt 4).",
        "TRUE also in the Domestic terminal, Floor 1, until 22:00.",
        "No prices are listed: ask at the shop."]) +
        read("\"Shop and Dine\" and \"Telecom booth\"") +
        '<p class="alt">Rather skip the queue? An eSIM is set up on your phone before you fly.</p>' +
        partner(ESIM, "Thailand eSIM", "Set it up before you fly, switch on when you land", "hkt-pocket-esim")),
    card("suitcase", "Left luggage", ul([
        "Airports of Thailand lists <b>no left luggage</b> at Phuket. Ask at an Airport Information counter."]) +
        read("\"Airport Services\"")),
])

HELP = "".join([
    '<div class="lead"><b>Need help?</b> Tap a number to call.</div>',
    card("help", "Emergency numbers in Thailand", '<div class="tels">' +
        tel("1155", "Tourist Police, 24 hours, in English and other languages") + tel("1669", "Medical emergency, ambulance") +
        tel("191", "Police") + tel("199", "Fire") + '</div>' +
        src_line("UK Foreign Office and the Tourism Authority of Thailand, read 16 December 2026.")),
    card("phone", "At the airport", '<div class="tels">' +
        tel("076 351 111", "Airport Information, 24 hours") + tel("076 352 302", "Airport Information") +
        tel("076 327 100", "Tourist Assistance Center") + '</div>' +
        read("\"Tourist Information\" and \"Tourist Assistant center\"")),
    card("shield", "Doctor and pharmacy", ul([
        "<b>Medical Clinic</b>: International terminal, <b>Floor 1</b>, 24 hours.",
        "First aid: Domestic terminal, Floor 1, 08:00 to 17:00, Monday to Friday.",
        "<b>Boots</b>: International terminal, Floor 4, after security, 24 hours."]) +
        read("\"Medical Clinic and First Aid Room\" and \"Shop and Dine\"")),
    card("question", "Lost something?", ul([
        "Bag missing or left something on the plane? Go to the <b>baggage service desk</b> by the belts first.",
        "Lost it in the airport? The <b>information counters</b>: International terminal, Floor 3; Domestic terminal, Floor 2 (both in departures).",
        "From home: email baggage.services@airportthai.co.th."]) +
        read("\"Lost &amp; Found Center\"")),
    card("dove", "Prayer room", "<p>Muslim Prayer Room on <b>Floor 3</b>, 24 hours. The page does not say which terminal: ask at an information counter.</p>" +
        read("\"Muslim Prayer Room\"")),
    card("walk", "Wheelchairs and special assistance", ul([
        "Wheelchairs are <b>free</b>, with help from check-in to the gate, boarding and baggage.",
        "Ask at your airline's counter, or at the departure information counters: International Floor 3, Domestic Floor 2, 24 hours."]) +
        read("\"Wheelchair Counter Service\"")),
])

LEAVE = "".join([
    '<div class="lead"><b>Flying out or connecting.</b> International departures are on <b>Level 3</b>, domestic on '
    '<b>Level 2</b>. Be at your gate at least 45 minutes before boarding.</div>',
    card("plane", "Connecting to another flight", ul([
        "Airline staff meet you at the plane and walk you to the <b>Swing Gate</b> area, Level 2 of the International terminal.",
        "International to international: security, then up to the departure lounge on Level 3. Your airline moves your bags.",
        "International to domestic: immigration and customs first, then security and the Domestic lounge on Level 2.",
        "Domestic to international: security and customs, then the international lounge on Level 3.",
        "Airports of Thailand's general advice: allow at least 2 hours for an international connection, 2.5 to 3 hours from international to domestic."]) +
        read("\"Transfer Procedure\" and \"How to Check If Your Connection Time Is Sufficient\"") +
        xguide(KEY, "bkk", "Flying via Suvarnabhumi? Its Pocket Guide") + xguide(KEY, "dmk", "Via Don Mueang? Its Pocket Guide")),
    card("ticket", "Your departure", ul([
        "Check in at a counter, a self check-in machine (80 of them) or on your phone.",
        "Carry-on: up to 56 x 40 x 23 cm and 7 kg (your airline's own rule wins).",
        "Security: your boarding pass and an original ID or passport.",
        "VAT refund: goods worth 20,000 baht or more are shown to customs <b>before check-in</b>."]) +
        read("\"Departure Procedure\" and \"VAT Refund\"")),
    card("drink", "Coming in: what you can bring duty-free", ul([
        "Personal belongings up to 20,000 baht in total.",
        "Up to <b>200 cigarettes</b> (or 250 g of tobacco) and <b>1 litre of alcohol</b>.",
        "More than that: declare it on the Red Line."]) +
        src_line("Airports of Thailand, from the Customs Department, read 16 December 2026.")),
])

TABS = [("arrive", "Arrive", "plane", ARRIVE), ("town", "Into town", "bus", TOWN), ("money", "Cash & SIM", "money", MONEY),
        ("help", "Help", "help", HELP), ("leave", "Leaving", "suitcase", LEAVE), ("words", "Thai words", "manners", WORDS + next_card(KEY))]
for _k, _l, icon, _b in TABS:
    if icon not in D:
        sys.exit("w214: tile_icons has no drawing called " + icon)

build({"W": W, "V": V, "KEY": KEY, "AP": "HKT", "PAGE": PAGE, "CHECKED": CHECKED, "NAME": NAME, "SHORT": "Phuket",
       "DESC": DESC, "OG": "Phuket Airport Pocket Guide: no app, works offline",
       "MAN_DESC": "Phuket Airport (HKT) offline: the terminals, the buses to Patong and Phuket Town, taxis, cash, SIM cards and help.",
       "KICKER": "Pocket Guide &middot; Phuket &middot; HKT", "H1": "Phuket Airport", "THAI": "ภูเก็ต",
       "FOOTSRC": "Airports of Thailand (the airport operator), Phuket Smart Bus, Airport Bus Phuket, Royal Thai Embassies, the UK Foreign Office and the Tourism Authority of Thailand",
       "WA_TEXT": ("Phuket Airport Pocket Guide: the Smart Bus to Patong and the beaches, the bus to Phuket Town, taxis, cash and SIM cards. "
                   "No app, works offline: https://www.packsmartapp.com/hkt-pocket?src=wa"),
       "TABS": TABS})
