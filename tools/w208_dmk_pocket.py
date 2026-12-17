#!/usr/bin/env python3
"""
w208: the Don Mueang Airport (DMK) Pocket Guide, /dmk-pocket (16 Dec 2026, B308, owner: "Let's do", after the
Suvarnabhumi guide went live). Bangkok's second airport, where most low-cost flights land.

Writes public/dmk-pocket.html, public/dmk-sw.js (cache dmk-pocket-vN, network-first) and public/dmk-pocket.webmanifest
through the shared shell tools/th_pocket.py (the same as w207, Suvarnabhumi). Icons: node tools/bkk_icons.mjs dmk.

Facts only from docs/research/thailand/donmueang-sources.md (inside the terminals and the airport's transport
directory), bangkok-airports-sources.md (the taxi rules and the SRT Red Line), entry-sources.md (the Digital Arrival
Card), money-safety-sources.md (emergency numbers) and suvarnabhumi-sources.md (the Customs Department's duty-free
allowances, the same for all of Thailand). Sources named in plain text with their read date, never linked (D59).
Official fares only where the notes quote them (D64: bus and Limo Bus fares, the taxi fee, the Red Line fare).
Where AOT's own pages disagree (the DMK-BKK shuttle stop, the Terminal 2 bus stop) the guide says to ask at an
information counter instead of picking one. Utility first (D51); the eSIM and luggage storage partner links come
after the facts, labelled "(partner link)".

Not in tools/pocket_guides.json (the Japan scripts read it). The /thailand hub (w205) and the Suvarnabhumi guide link it.
Run: python3 tools/w208_dmk_pocket.py, then w200, w137, w97, w72. Bump V below when the page changes shape.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), "tools"))
from th_pocket import D, build, xguide, card, next_card, notes_say, partner, src_line, tel, ul, WORDS  # noqa: E402

W = "w208"
V = "dmk-pocket-v1"
KEY, PAGE = "dmk", "/dmk-pocket"
CHECKED = "16 December 2026"
NAME = "Don Mueang Airport Pocket Guide"
DESC = ("Don Mueang Airport (DMK) in your pocket, offline: which terminal, arrival steps, the train, bus and taxi into "
        "Bangkok, ATMs, money exchange and SIM cards, Wi-Fi, help and connecting flights. By PackSmart.")
ESIM = "https://airalo.tpo.lu/prwfnFBe"
TRANSFER = "https://tpo.lu/qC7T0DP8"        # private airport transfer (Welcome Pickups home page; w121 gives each page its own Sub ID, B337)            # the Thailand eSIM page (same link as the /thailand hub)
BAGS = "https://radicalstorage.tpx.li/Tdcc7HEY"    # luggage storage in Bangkok (the Thailand guide's link)
NOTES = ["donmueang-sources.md", "bangkok-airports-sources.md", "entry-sources.md", "money-safety-sources.md",
         "suvarnabhumi-sources.md"]
AOT = "Airports of Thailand"

# every fact the guide states, as it appears in the notes: the build stops if a note no longer says it
MUST = ["Terminal 1 is the International Passenger Terminal; Terminal 2 is the Domestic Passenger Terminal",
        "Baggage Carousels 9–15 for domestic passengers; Baggage Carousels 1–6 for international passengers",
        "on Level 1, Terminal 1", "\"Airport Free Wi-Fi by NT\"", "immediately for 60 minutes",
        "SCB ATMs: Terminal 1, Floor 3, public area, 24 hours; Terminal 2, Floor 1",
        "Krungsri (BAY) ATM: Terminal 1, Floor 3", "Krungthai (KTB) ATM: Terminal 2, Floor 3",
        "Kasikorn Bank (KBANK): Terminal 2, Floors 3 and 4", "Krungthai Exchange (KTB) counters: Terminal 1, Floors 1 and 2",
        "Bangkok Bank Exchange (BBL): Terminal 1, Floor 3", "AIS (AIS Buddy", "Terminal 1, Floors 1 and 2, 24 hours",
        "TRUE (\"travel SIM cards and roaming SIM cards\"): Terminal 1, Floors 1 and 2",
        "Tele Asset (dtac): Terminal 1, Floor 1", "Left Baggage Service: Terminal 2, Floor 2",
        "Airport Luggage Storage (AIRPORTELs", "Terminal 2, Floor 1, arrival zone, public area, 24 hours",
        "Samitivej Don Mueang Clinic: Terminal 2, Floor 3", "Boots pharmacy: Terminal 1, Floor 1",
        "Lost Property Collection Point (domestic and international): Terminal 1, Floor 3",
        "Muslim Prayer Room: Terminal 2, Floor 3", "Terminal 1, Floor 3, Entrance 6 (phone 0 2535 1280)",
        "Terminal 2, Floor 3, Entrance 11 (phone 0 2535 2022)", "originals only", "+66 02-535-1192",
        "+66 2-535-3431 and +66 2-535-3433", "hotline 1155", "AOT Call Center: 1722",
        "\"C.I.Q Passengers\"", "\"Departure Gates 1-6, 12-15, 21-26\"", "Thai Lion Air passengers must exit the terminal",
        "56 x 40 x 23 cm", "7 kg (15 lbs)", "at least 45 minutes", "Customs call centre 1164",
        "Terminal 1, Level 1, Door 8 and Terminal 2, Level 1, next to Gate 15", "a 50 baht fee for the driver",
        "over 26 inches, no more than 21 baht", "Building 2, 1st floor, Gate 14", "stop at Terminal 1, Level 1, Door 6",
        "A1 Mo Chit 2 Bus Terminal (THB 30 flat fare)", "A2 Victory Monument (THB 30 flat fare)",
        "A3 Lumphini Park (THB 50 flat fare)", "A4 Sanam Luang (THB 50 flat fare)",
        "routes Don Mueang Airport - Silom and Don Mueang Airport - Khaosan; fare 150 baht",
        "International Terminal, Gate 7 (24 hours)", "Exit 6 has the walkway to the airport's domestic passenger terminal",
        "Station open 05:30 to 24:00", "Fare Don Mueang to Krung Thep Aphiwat: 33 baht adult", "RED Line call centre 1690",
        "06:00 to 22:00, every 20 minutes", "05:00 to 24:00, every 30 minutes, for passengers with connecting flights only",
        "within 3 days", "tdac.immigration.go.th", "\"Tourist police: 1155\"", "\"Ambulance: 1669\"", "\"Police: 191\"",
        "200 cigarettes or 250 g of tobacco", "no more than 1 litre of alcohol", "20,000 baht in total"]
notes_say(W, NOTES, MUST)


def read(page):
    return src_line("%s, %s, read 16 December 2026." % (AOT, page))


# ---------------------------------------------------------------- the tabs
ARRIVE = "".join([
    '<div class="lead"><b>Two terminals.</b> <b>Terminal 1</b> is international, <b>Terminal 2</b> is domestic. '
    'Everything here works without signal once this page is saved on your phone.</div>',
    card("passport", "Before immigration: the Digital Arrival Card", ul([
        "Every non-Thai visitor fills in the <b>Thailand Digital Arrival Card (TDAC)</b> online, <b>within 3 days before arrival</b>. It is <b>free</b>.",
        "Only on the Immigration Bureau's own site, <b>tdac.immigration.go.th</b>. Be careful of sites that charge a fee.",
        "It is not a visa. Staying airside on a connection? You do not need one.",
        "Not done yet? It can be completed right up until you reach immigration."]) +
        src_line("Royal Thai Embassies (Washington, Buenos Aires, Dubai, Manama), read 16 December 2026.")),
    card("list", "Your arrival in 5 steps", '<ol class="steps">'
        "<li><b>Health checks</b> (international flights): disease control and yellow fever screening.</li>"
        "<li><b>Passport control</b>. Special lanes for seniors (over 70), pregnant travellers, families with infants and children, and passengers with disabilities.</li>"
        "<li><b>Baggage claim</b>: carousels <b>1 to 6</b> are international, <b>9 to 15</b> domestic. Bag missing or damaged? The airline counters are in the baggage claim hall, Level 1, Terminal 1.</li>"
        "<li><b>Customs</b>: Green Channel if you have nothing to declare, Red Channel if you do (allowances in the Leaving tab).</li>"
        "<li><b>Out to the hall</b>: cash, SIM cards and the way into town are on the next tabs.</li></ol>" +
        read("\"Arrival Procedure\"")),
    card("wifi", "Free Wi-Fi", "<p>Network <b>Airport Free Wi-Fi by NT</b>. Enter your email and accept the terms: <b>60 minutes</b> of internet. "
        "Airports of Thailand advises against banking on public Wi-Fi.</p>" +
        read("\"Donmueang Airport Free Wi-Fi Access\"")),
    card("help", "Information counters", ul([
        "Open 24 hours. Terminal 1: 1st floor at door 6, 3rd floor at door 4. Terminal 2: the Information Center in the 3rd-floor departure hall, and 1st and 3rd floors at Gate 11.",
        "Phone +66 2 535 1192."]) +
        read("\"Airport Information\"")),
])

TOWN = "".join([
    '<div class="lead"><b>Into Bangkok.</b> The official ways, from Airports of Thailand and the State Railway. Fares and stops change: check on the spot.</div>',
    card("train", "SRT Red Line (train)", ul([
        "The station is <b>in front of the airport</b>. Its <b>Exit 6</b> is the walkway to the domestic terminal (Terminal 2).",
        "Station open <b>05:30 to 24:00</b>.",
        "To Krung Thep Aphiwat, Bangkok's main station, <b>33 baht</b>, then the MRT Blue Line into the city.",
        "Red Line call centre: 1690."]) +
        src_line("SRT Electric Train, station and fare pages, checked 16 December 2026.")),
    card("car", "Public taxi", ul([
        "<b>Terminal 1, Level 1, Door 8</b> and <b>Terminal 2, Level 1, next to Gate 15</b>, 24 hours.",
        "The meter, plus a <b>50 baht fee</b> for the driver, plus any expressway tolls.",
        "Big bags: no more than 21 baht for a bag over 26 inches."]) +
        read("\"Taxi-Meter\"") +
        '<p class="alt">Rather be met? A private transfer is booked before you fly, also for the trip back to the airport.</p>' +
        partner(TRANSFER, "Private airport transfer", "A driver meets you in arrivals, fixed price paid ahead", "dmk-pocket-transfer")),
    card("phone", "Grab (ride-hailing)", "<p>Service counter at <b>Terminal 2, 1st floor, Gate 14</b>. Fares as shown in the Grab app.</p>" +
        read("\"Grab\"")),
    card("bus", "Airport buses A1 to A4", ul([
        "Stop at <b>Terminal 1, Level 1, Door 6</b>.",
        "<b>A1</b> Mo Chit 2 Bus Terminal and <b>A2</b> Victory Monument: 30 baht for the whole route.",
        "<b>A3</b> Lumphini Park and <b>A4</b> Sanam Luang (Khao San): 50 baht for the whole route.",
        "Coming from Terminal 2? Ask at an information counter: Airports of Thailand's pages give two different stops."]) +
        read("\"Special Assistance Facilities and Services\"")),
    card("bus", "Limo Bus", "<p>Counter at <b>Terminal 1, Gate 7</b>, 24 hours. Two routes: <b>Silom</b> and <b>Khao San</b>, 150 baht.</p>" +
        read("\"Limo Bus\"")),
    card("bus", "Free shuttles", ul([
        "<b>Between the two terminals</b>: 06:00 to 22:00, every 20 minutes. Terminal 1, Floor 1, Gate 3 and Terminal 2, Floor 1, Gate 14.",
        "<b>To Suvarnabhumi</b>: <b>05:00 to 24:00, every 30 minutes</b>, only for passengers with a connecting flight. Ask at an information counter where it boards today: Airports of Thailand's pages give more than one stop."]) +
        read("\"Airport Shuttle Bus\"") + xguide(KEY, "bkk", "Suvarnabhumi Pocket Guide")),
])

MONEY = "".join([
    '<div class="lead"><b>Cash and a phone line.</b> Listed by Airports of Thailand; "24 hours" is their listing.</div>',
    card("money", "ATMs", ul([
        "<b>Terminal 1</b> (international): Siam Commercial Bank and Krungsri ATMs on <b>Floor 3</b>, 24 hours.",
        "<b>Terminal 2</b> (domestic): Siam Commercial Bank on <b>Floor 1</b>; Krungthai Bank on Floor 3; Kasikorn Bank on Floors 3 and 4. All 24 hours."]) +
        read("\"Bank/ATM/Exchange\"")),
    card("card", "Money exchange", ul([
        "Krungthai Bank exchange counters in <b>Terminal 1, Floors 1, 2 and 3</b>, 24 hours.",
        "Bangkok Bank exchange in Terminal 1, Floor 3 (departures), and Krungthai in Terminal 2, Floor 3, 24 hours."]) +
        read("\"Bank/ATM/Exchange\"")),
    card("phone", "Thai SIM cards", ul([
        "<b>AIS</b> and <b>TRUE</b> in <b>Terminal 1, Floors 1 and 2</b>.",
        "dtac in Terminal 1, Floor 1 (arrivals)."]) +
        read("\"Shop and Dine\"") +
        '<p class="alt">Rather skip the queue? An eSIM is set up on your phone before you fly.</p>' +
        partner(ESIM, "Thailand eSIM", "Set it up before you fly, switch on when you land", "dmk-pocket-esim")),
    card("suitcase", "Left luggage", ul([
        "<b>Left Baggage Service</b>: Terminal 2, <b>Floor 2</b>, 24 hours.",
        "<b>Airport Luggage Storage</b> (also delivers bags to hotels): Terminal 2, Floor 1 (arrivals), 24 hours.",
        "No prices are listed: ask at the counter."]) +
        read("\"Left Baggage Service\" and \"Airport Luggage Storage\"") +
        '<p class="alt">Bags in the way in the city later? Store them near your hotel or the station.</p>' +
        partner(BAGS, "Luggage storage in Bangkok", "Drop your bags in the city by the hour", "dmk-pocket-bags")),
])

HELP = "".join([
    '<div class="lead"><b>Need help?</b> Tap a number to call.</div>',
    card("help", "Emergency numbers in Thailand", '<div class="tels">' +
        tel("1155", "Tourist Police, 24 hours, in English and other languages") + tel("1669", "Medical emergency, ambulance") +
        tel("191", "Police") + tel("199", "Fire") + '</div>' +
        src_line("UK Foreign Office and the Tourism Authority of Thailand, read 16 December 2026.")),
    card("phone", "At the airport", '<div class="tels">' +
        tel("02 535 1192", "Airport information, 24 hours") + tel("1722", "Airports of Thailand call center") +
        tel("02 535 3431", "Tourist Assistance Center, 24 hours") + tel("1164", "Customs call centre") + '</div>' +
        read("\"Airport Information\" and \"Tourist Assistance Center\"")),
    card("shield", "Doctor and pharmacy", ul([
        "<b>Samitivej Clinic</b>: Terminal 2, <b>Floor 3</b> (departures, public area).",
        "<b>Boots</b> pharmacy: Terminal 1, Floor 1 (arrivals)."]) +
        read("\"Samitivej Clinic\" and \"Shop and Dine\"")),
    card("question", "Lost something?", ul([
        "Bag missing or left something on the plane? Go to your <b>airline</b> first: their counters are in the baggage claim hall, Level 1, Terminal 1.",
        "Airports of Thailand's <b>Lost Property Collection Point</b>: Terminal 1, <b>Floor 3</b>, 24 hours.",
        "The Tourist Police station is on Floor 1, 24 hours."]) +
        read("\"Lost Property Collection Point\"")),
    card("dove", "Prayer room", "<p>Muslim Prayer Room in <b>Terminal 2, Floor 3</b>.</p>" +
        read("\"Muslim Prayer Room\"")),
    card("walk", "Wheelchairs and special assistance", ul([
        "Free wheelchairs at <b>Terminal 1, Floor 3, Entrance 6</b> (02 535 1280) and <b>Terminal 2, Floor 3, Entrance 11</b> (02 535 2022), 24 hours.",
        "Show an original ID card, driving licence or passport, and bring the wheelchair back to the counter.",
        "Help from check-in to the gate: ask your airline, ideally when you book."]) +
        read("\"Wheelchair Counter Service\"")),
])

LEAVE = "".join([
    '<div class="lead"><b>Flying out or connecting.</b> Be at your gate at least 45 minutes before departure.</div>',
    card("plane", "Connecting to another flight", ul([
        "You land on the <b>2nd floor</b>. Follow the signs: <b>\"Transfer to International\"</b>, <b>\"Transfer to Domestic\"</b>, or from a domestic flight to an international one, <b>\"C.I.Q Passengers\"</b>.",
        "Show your documents at your airline's counter and put your bags through the X-ray.",
        "Then follow <b>\"All Gates\"</b> up the escalator to the 3rd floor. Domestic to international: follow \"Departure Gates 1-6, 12-15, 21-26\" and keep right.",
        "Flying Thai Lion Air domestic to domestic? You must leave the terminal and check in again (no airline staff at the transfer point).",
        "Flying on from Suvarnabhumi? See the free shuttle in the Into town tab."]) +
        read("\"Transfer Procedure\"") +
        xguide(KEY, "hkt", "Flying on to Phuket? Its Pocket Guide") + xguide(KEY, "cnx", "Flying on to Chiang Mai? Its Pocket Guide")),
    card("ticket", "Leaving Thailand", ul([
        "Check in at a counter, a self-service kiosk or online.",
        "Airports of Thailand's carry-on guide: up to 56 x 40 x 23 cm and 7 kg (your airline's own rule wins).",
        "Carry an original, valid ID or passport through security.",
        "Luggage scales: Floor 3 of both terminals."]) +
        read("\"Departure Procedure\"")),
    card("drink", "Coming in: what you can bring duty-free", ul([
        "Personal belongings up to 20,000 baht in total.",
        "Up to <b>200 cigarettes</b> (or 250 g of tobacco) and <b>1 litre of alcohol</b>.",
        "More than that: declare it on the Red Channel."]) +
        src_line("Airports of Thailand, from the Customs Department, read 16 December 2026.")),
])

TABS = [("arrive", "Arrive", "plane", ARRIVE), ("town", "Into town", "train", TOWN), ("money", "Cash & SIM", "money", MONEY),
        ("help", "Help", "help", HELP), ("leave", "Leaving", "suitcase", LEAVE), ("words", "Thai words", "manners", WORDS + next_card(KEY))]
for _k, _l, icon, _b in TABS:
    if icon not in D:
        sys.exit("w208: tile_icons has no drawing called " + icon)

build({"W": W, "V": V, "KEY": KEY, "AP": "DMK", "PAGE": PAGE, "CHECKED": CHECKED, "NAME": NAME, "SHORT": "Don Mueang",
       "DESC": DESC, "OG": "Don Mueang Airport Pocket Guide: no app, works offline",
       "MAN_DESC": "Don Mueang Airport (DMK) offline: the terminals, the way into Bangkok, cash, SIM cards, help and connections.",
       "KICKER": "Pocket Guide &middot; Bangkok &middot; DMK", "H1": "Don Mueang Airport", "THAI": "ดอนเมือง",
       "FOOTSRC": "Airports of Thailand (the airport operator), SRT Electric Train, Royal Thai Embassies, the UK Foreign Office and the Tourism Authority of Thailand",
       "WA_TEXT": ("Don Mueang Airport (Bangkok) Pocket Guide: which terminal, cash, SIM cards, the train, buses and taxis into town. "
                   "No app, works offline: https://www.packsmartapp.com/dmk-pocket?src=wa"),
       "TABS": TABS})
