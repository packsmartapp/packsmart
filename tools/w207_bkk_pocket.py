#!/usr/bin/env python3
"""
w207: the Suvarnabhumi Airport (BKK) Pocket Guide, /bkk-pocket (16 Dec 2026, B307, owner: "Next big thing is the Pocket
Guides for Thailand ... Start Suvarnabhumi first"). The first Pocket Guide outside Japan.

Writes public/bkk-pocket.html, public/bkk-sw.js (cache bkk-pocket-vN, network-first, like the Japan guides) and
public/bkk-pocket.webmanifest. The icons public/images/bkk-icon-{192,512,maskable-512}.png and bkk-apple-touch-180.png
are drawn once by tools/bkk_icons.mjs (run it only to change the icon).

Facts only from docs/research/thailand/suvarnabhumi-sources.md (inside the terminal), bangkok-airports-sources.md
(into town), entry-sources.md (the Digital Arrival Card) and money-safety-sources.md (emergency numbers); every
source named in plain text with its read date, never linked (D59). No prices in the body except the official fares
and fees the notes quote with their source (D64: taxi surcharge, limousine "from" fares, luggage storage).
Utility first (D51): arrival, into town, cash and SIM, help, leaving and connecting, Thai words; partner offers
(eSIM, luggage storage in the city) only after the facts, labelled "(partner link)".

Not in tools/pocket_guides.json on purpose: a dozen Japan scripts read that registry (the Japan hub, the trip picker,
the Japan articles block, the w93 skin). The guide has its own Thai look (Fredoka and Nunito from /fonts, Thai red
and gold, Chang the elephant). The /thailand hub links it (w205).

The shell (header, tabs, tracker, service worker, manifest) is tools/th_pocket.py, shared with w208 (Don Mueang).
Run: python3 tools/w207_bkk_pocket.py, then w200, w137, w97, w72. Bump V below when the page changes shape.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), "tools"))
from th_pocket import D, build, xguide, card, next_card, notes_say, partner, src_line, tel, ul, WORDS  # noqa: E402

W = "w207"
V = "bkk-pocket-v1"
KEY, PAGE = "bkk", "/bkk-pocket"
CHECKED = "16 December 2026"
NAME = "Suvarnabhumi Airport Pocket Guide"
DESC = ("Suvarnabhumi Airport (BKK) in your pocket, offline: arrival steps, the train, taxi and bus into Bangkok, "
        "ATMs, money exchange and SIM cards, Wi-Fi, help and connecting flights. By PackSmart.")
ESIM = "https://airalo.tpo.lu/prwfnFBe"
TRANSFER = "https://tpo.lu/qC7T0DP8"        # private airport transfer (Welcome Pickups home page; w121 gives each page its own Sub ID, B337)            # the Thailand eSIM page (same link as the /thailand hub)
BAGS = "https://radicalstorage.tpx.li/Tdcc7HEY"    # luggage storage in Bangkok (the Thailand guide's link)
NOTES = ["suvarnabhumi-sources.md", "bangkok-airports-sources.md", "entry-sources.md", "money-safety-sources.md"]

# every fact the guide states, as it appears in the notes: the build stops if a note no longer says it
MUST = ["Belts 1 to 4 are for domestic flights, 5 to 23 for international", "Level B2 and take the APM",
        "SCB) at Entrances 3, 4, 7 and 8", "\"AOT Airport Free Wi-Fi by NT\"", "use it for 60 minutes",
        "100 baht a piece for 24 hours", "02 132 7777", "behind Row Q, Floor 6", "Level 4, Gate 2, in front of Row C",
        "Level 2, Concourse C", "200 cigarettes", "1 litre of alcohol", "20,000 baht", "1722", "1672",
        "Level B1 of the main terminal, 05:30 to 24:00", "between Gates 4 and 7 (inner curb)", "Level 1, Gate 4 (outer curb)",
        "Level 2, Gate 3 (inner curb)", "Gate 7 (inner curb)", "05:00 to 24:00, every 30 minutes", "within 3 days",
        "tdac.immigration.go.th", "\"Tourist police: 1155\"", "\"Ambulance: 1669\"", "\"Police: 191\"",
        "56 x 40 x 23 cm", "at least 45 minutes", "AIS", "TRUE", "Muslim prayer rooms", "1164", "02-134-0400",
        "THB 50 airport surcharge", "AION eco sedan THB 550", "luxury sedan THB 1,300"]
notes_say(W, NOTES, MUST)

# ---------------------------------------------------------------- the tabs
ARRIVE = "".join([
    '<div class="lead"><b>Landed?</b> Follow the steps in order. Everything here works without signal once this page is saved on your phone.</div>',
    card("passport", "Before immigration: the Digital Arrival Card", ul([
        "Every non-Thai visitor fills in the <b>Thailand Digital Arrival Card (TDAC)</b> online, <b>within 3 days before arrival</b>. It is <b>free</b>.",
        "Only on the Immigration Bureau's own site, <b>tdac.immigration.go.th</b>. Be careful of sites that charge a fee.",
        "It is not a visa. Staying airside on a connection? You do not need one.",
        "Not done yet? It can be completed right up until you reach immigration."]) +
        src_line("Royal Thai Embassies (Washington, Buenos Aires, Dubai, Manama), read 16 December 2026.")),
    card("list", "Your arrival in 5 steps", '<ol class="steps">'
        "<li><b>Passport control</b> on Level 2. Automatic gates are for Thai, Singaporean and Hong Kong passports; a priority lane for seniors (70+), pregnant travellers, infants and passengers with disabilities.</li>"
        "<li><b>Health and quarantine</b> checks, then on to the bags.</li>"
        "<li><b>Baggage claim</b>: belts 5 to 23 are international, 1 to 4 domestic. A bag missing? Thai Airways' desk is near belt 5, Bangkok Flight Services near belt 22.</li>"
        "<li><b>Customs</b>: green line if you have nothing to declare, red line if you do (allowances in the Leaving tab).</li>"
        "<li><b>Out to the arrival hall</b>: SIM cards, cash and the way into town are all on the next tabs.</li></ol>" +
        src_line("Airports of Thailand, \"Arrival Procedure (Main Terminal)\", read 16 December 2026.")),
    card("train", "Landed at a gate starting with S?", "<p>Gates S101 to S128 are in the <b>SAT-1</b> satellite building. "
        "Go down to <b>Level B2</b> and take the <b>APM train</b> to the main terminal, then up to the arrival hall on Level 2 for immigration and your bags.</p>" +
        src_line("Airports of Thailand, SAT-1 arrival and transfer pages, read 16 December 2026.")),
    card("wifi", "Free Wi-Fi", "<p>Network <b>AOT Airport Free Wi-Fi by NT</b>. Enter your email and accept the terms: <b>60 minutes</b> of internet. "
        "Airports of Thailand advises against banking on public Wi-Fi.</p>" +
        src_line("Airports of Thailand, \"Free Wi-Fi Access\", read 16 December 2026.")),
])

TOWN = "".join([
    '<div class="lead"><b>Into Bangkok.</b> The official ways, from Airports of Thailand. Taxis, buses and fares change: check at the counter.</div>',
    card("train", "Airport Rail Link (train)", ul([
        "Station on <b>Level B1</b> of the main terminal, under the arrival hall.",
        "Open <b>05:30 to 24:00</b>.",
        "Fares, frequency and the last train: ask at the station."]) +
        src_line("Airports of Thailand, \"Ways to transport TO - FROM Suvarnabhumi Airport\", read 16 December 2026.")),
    card("car", "Public taxi", ul([
        "<b>Level 1</b>, between <b>Gates 4 and 7</b> (inner curb), 24 hours. Take a queue ticket from the kiosk first.",
        "Metered fare, plus a <b>50 baht airport surcharge</b> you pay the driver.",
        "Short trips (about 20 km around the airport) have their own short-distance taxis.",
        "Taxi service counter: +66 2 132 0360."]) +
        src_line("Airports of Thailand, read 16 December 2026.")),
    card("phone", "Grab (ride-hailing)", "<p>Pick-up on <b>Level 1, Gate 4</b> (outer curb), 24 hours.</p>" +
        src_line("Airports of Thailand, read 16 December 2026.")),
    card("car", "AOT Limousine", ul([
        "Counters on <b>Level 2</b>, in the domestic and international arrival halls, 24 hours. Walk-in only.",
        "Airports of Thailand lists fixed fares <b>from 550 baht</b> (eco sedan) up to 1,300 baht (luxury sedan)."]) +
        src_line("Airports of Thailand, read 16 December 2026.") +
        '<p class="alt">Rather be met? A private transfer is booked before you fly, also for the trip back to the airport.</p>' +
        partner(TRANSFER, "Private airport transfer", "A driver meets you in arrivals, fixed price paid ahead", "bkk-pocket-transfer")),
    card("bus", "Buses", ul([
        "<b>S1</b> to Khao San Road (Sanam Luang): <b>Level 1, Gate 7</b> (inner curb), 06:00 to 20:00.",
        "From the Public Transportation Center: 554 to Rangsit (05:30 to 22:00), S6 (555) to Krung Thep Aphiwat, the main train station (05:30 to 24:00), 558 to Central Rama 2 (04:45 to 22:30). Vans to Min Buri, Future Park Rangsit and BTS On Nut.",
        "Coaches to Pattaya, Hua Hin and Koh Chang leave from <b>Level 1, Gate 8</b>.",
        "Bus information: +66 2 132 9509."]) +
        src_line("Airports of Thailand, read 16 December 2026.")),
    card("bus", "Flying on from Don Mueang?", ul([
        "A <b>free shuttle bus</b> runs between the two airports: <b>Level 2, Gate 3</b> (inner curb), <b>05:00 to 24:00, every 30 minutes</b>.",
        "Only for passengers with an onward flight: show your ticket and passport.",
        "Counter: +66 84 718 8800."]) +
        xguide(KEY, "dmk", "Don Mueang Pocket Guide") +
        xguide(KEY, "hkt", "Flying on to Phuket? Its Pocket Guide") +
        xguide(KEY, "cnx", "Flying on to Chiang Mai? Its Pocket Guide") +
        src_line("Airports of Thailand, read 16 December 2026.")),
])

MONEY = "".join([
    '<div class="lead"><b>Cash and a phone line</b> before you leave the airport. All listed by Airports of Thailand as open 24 hours.</div>',
    card("money", "ATMs", ul([
        "In the public area of <b>Level 1</b> (the floor below arrivals): Siam Commercial Bank at <b>Entrances 3, 4, 7 and 8</b>, Kasikorn Bank at 3 and 7, Krungthai Bank at 4, 7 and 8, Bangkok Bank at 4 and 7.",
        "A Kasikorn Bank branch is on Level 1 too (Entrances 3, 4, 7 and 8)."]) +
        src_line("Airports of Thailand, \"Bank/ATM/Exchange\", read 16 December 2026.")),
    card("card", "Money exchange", ul([
        "Kasikorn Bank exchange counters <b>inside the baggage hall</b> (by belts 4, 9, 10, 11, 14, 15, 17, 18, 20 and 21) and in the public arrival hall (Level 2, Entrances 5, 6, 8 and 9).",
        "Exchange machines on Levels 3 and 4 (departures)."]) +
        src_line("Airports of Thailand, read 16 December 2026.")),
    card("phone", "Thai SIM cards", ul([
        "<b>AIS</b> and <b>TRUE</b> counters inside the international <b>baggage hall</b> (AIS by belts 8, 10, 11, 12, 16, 17, 19 and 20; TRUE by belts 7, 11, 17 and 19).",
        "More in the public arrival hall on Level 2 (AIS at Entrances 7 and 9; TRUE at 4, 5, 6 and 10), and on Level B1 by the train (Entrance 3).",
        "DTAC also has a shop in the terminal."]) +
        src_line("Airports of Thailand, \"Shop and Dine\", read 16 December 2026.") +
        '<p class="alt">Rather skip the queue? An eSIM is set up on your phone before you fly.</p>' +
        partner(ESIM, "Thailand eSIM", "Install before you fly, switch on when you land", "bkk-pocket-esim")),
    card("suitcase", "Left luggage", ul([
        "<b>Bellugg</b> counters on <b>Levels 2 and 4</b>. Airports of Thailand's listing: 100 baht a piece for 24 hours (small bags), 120 (medium), 150 (large); book at least an hour ahead. The listing is from 2021: check the price at the counter."]) +
        src_line("Airports of Thailand, \"Bellugg (Luggage storage)\", read 16 December 2026.") +
        '<p class="alt">Bags in the way in the city later? Store them near your hotel or the station.</p>' +
        partner(BAGS, "Luggage storage in Bangkok", "Drop your bags in the city by the hour", "bkk-pocket-bags")),
])

HELP = "".join([
    '<div class="lead"><b>Need help?</b> Tap a number to call.</div>',
    card("help", "Emergency numbers in Thailand", '<div class="tels">' +
        tel("1155", "Tourist Police, 24 hours, in English and other languages") + tel("1669", "Medical emergency, ambulance") +
        tel("191", "Police") + tel("199", "Fire") + '</div>' +
        src_line("UK Foreign Office and the Tourism Authority of Thailand, read 16 December 2026.")),
    card("phone", "At the airport", '<div class="tels">' +
        tel("1722", "Airports of Thailand call center") + tel("1672", "Tourism Authority of Thailand") +
        tel("02 132 7777", "Airport medical clinic (Samitivej)") + tel("1164", "Customs call centre") + '</div>' +
        src_line("Airports of Thailand, read 16 December 2026.")),
    card("shield", "Doctor and clinic", ul([
        "<b>AOT Medical Service by Samitivej Hospital</b>: <b>Level 3, Door 3</b> of the main terminal, and in SAT-1 by Gate 117.",
        "A medical clinic on Level 1 (public area)."]) +
        src_line("Airports of Thailand, \"Special Assistance\", read 16 December 2026.")),
    card("search" if "search" in D else "question", "Lost something?", ul([
        "Left it on the plane, or your bag did not arrive? Go to your <b>airline</b> first (Thai Airways' desk is behind belt 6).",
        "Airports of Thailand Lost and Found: behind <b>Row Q, Floor 6</b>, main terminal. Email baggage.services@airportthai.co.th."]) +
        src_line("Airports of Thailand, \"Lost & Found\", read 16 December 2026.")),
    card("dove", "Prayer rooms", "<p>Muslim prayer rooms on <b>Level 3</b> (Entrance 7, public area), Level 2 at Gate C (arrivals) and Level 3 at Gate E (departures), 24 hours.</p>" +
        src_line("Airports of Thailand, read 16 December 2026.")),
    card("walk", "Wheelchairs and special assistance", ul([
        "Free wheelchairs before check-in: <b>Level 4, Gate 2</b>, in front of Row C. Show an ID or passport; up to 3 hours, not into the restricted area.",
        "After check-in, ask your airline. A wheelchair user and one companion can use the Fast Track lane."]) +
        src_line("Airports of Thailand, \"Wheelchair Service\", read 16 December 2026.")),
])

LEAVE = "".join([
    '<div class="lead"><b>Flying out or connecting.</b> Be at your gate at least 45 minutes before boarding.</div>',
    card("plane", "Connecting to another flight", ul([
        "<b>International to international</b>: follow \"Transfer Counter\" and the Connecting Flights signs (Gates A, B, C or D, E, F, G). No boarding pass yet? Your airline's counter on Level 2. Then security and your gate on Level 3.",
        "<b>International to domestic</b> (Chiang Mai, Phuket, Krabi, Samui and more): follow \"Domestic Connecting Flights\" to immigration on <b>Level 2, Concourse C</b>, then customs and security.",
        "<b>Domestic to international</b>: follow \"International Connecting Flights (C.I.Q.)\", security on Level 2, Concourse B.",
        "Gates S101 to S128: the APM train from Level B2 to SAT-1.",
        "Airports of Thailand suggests at least 120 minutes for an international connection and 150 to 180 minutes for international to domestic."]) +
        src_line("Airports of Thailand, transfer pages posted 17 November 2026, read 16 December 2026.")),
    card("ticket", "Leaving Thailand", ul([
        "Check in at a counter, a self-service kiosk or online.",
        "Airports of Thailand's carry-on guide: up to 56 x 40 x 23 cm and 7 kg (your airline's own rule wins).",
        "Automatic passport gates are open to all nationalities on departure.",
        "Tourist VAT refund: ask the Customs office at the airport, 02-134-0400."]) +
        src_line("Airports of Thailand, \"Departure Procedure\", read 16 December 2026.")),
    card("drink", "Coming in: what you can bring duty-free", ul([
        "Personal belongings up to 20,000 baht in total.",
        "Up to <b>200 cigarettes</b> (or 250 g of tobacco) and <b>1 litre of alcohol</b>.",
        "More than that: declare it on the red channel or leave it in the Customs box."]) +
        src_line("Airports of Thailand, from the Customs Department, read 16 December 2026.")),
])

TABS = [("arrive", "Arrive", "plane", ARRIVE), ("town", "Into town", "train", TOWN), ("money", "Cash & SIM", "money", MONEY),
        ("help", "Help", "help", HELP), ("leave", "Leaving", "suitcase", LEAVE), ("words", "Thai words", "manners", WORDS + next_card(KEY))]

build({"W": W, "V": V, "KEY": KEY, "AP": "BKK", "PAGE": PAGE, "CHECKED": CHECKED, "NAME": NAME, "SHORT": "Suvarnabhumi",
       "DESC": DESC, "OG": "Suvarnabhumi Airport Pocket Guide: no app, works offline",
       "MAN_DESC": "Suvarnabhumi Airport (BKK) offline: arrival, the way into Bangkok, cash, SIM cards, help and connections.",
       "KICKER": "Pocket Guide &middot; Bangkok &middot; BKK", "H1": "Suvarnabhumi Airport", "THAI": "สุวรรณภูมิ",
       "FOOTSRC": "Airports of Thailand (the airport operator), Royal Thai Embassies, the UK Foreign Office and the Tourism Authority of Thailand",
       "WA_TEXT": ("Suvarnabhumi Airport (Bangkok) Pocket Guide: arrival steps, cash, SIM cards, the train and taxis into town. "
                   "No app, works offline: https://www.packsmartapp.com/bkk-pocket?src=wa"),
       "TABS": TABS})
