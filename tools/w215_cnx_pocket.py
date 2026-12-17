#!/usr/bin/env python3
"""
w215: the Chiang Mai Airport (CNX) Pocket Guide, /cnx-pocket (16 Dec 2026, B329, owner: "some airport pocket guides
are left", after the two Bangkok guides went live). Northern Thailand's airport, for the old city and Nimman.

Writes public/cnx-pocket.html, public/cnx-sw.js (cache cnx-pocket-vN, network-first) and public/cnx-pocket.webmanifest
through the shared shell tools/th_pocket.py (as w207 and w208). Icons: node tools/bkk_icons.mjs cnx.

Facts only from docs/research/thailand/chiangmai-sources.md (inside the terminals and the airport's transport
directory), entry-sources.md (the Digital Arrival Card), money-safety-sources.md (emergency numbers) and
suvarnabhumi-sources.md (the Customs Department's duty-free allowances, the same for all of Thailand). Sources named
in plain text with their read date, never linked (D59). Official fares only where the note quotes them (D64: the
City Bus and shuttle van fares, the taxi fee). What the airport's pages do not give (first buses, flat taxi fares,
a connection page, left luggage) is said as "not listed" or "ask", never guessed. Utility first (D51); the eSIM
partner link comes after the facts, labelled "(partner link)".

Not in tools/pocket_guides.json (the Japan scripts read it). The /thailand hub and the Bangkok guides link it.
Run: python3 tools/w215_cnx_pocket.py, then w143, w210, w200, w137, w97, w72. Bump V below when the page changes shape.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.getcwd(), "tools"))
from th_pocket import D, build, xguide, card, next_card, notes_say, partner, src_line, tel, ul, WORDS  # noqa: E402

W = "w215"
V = "cnx-pocket-v1"
KEY, PAGE = "cnx", "/cnx-pocket"
CHECKED = "16 December 2026"
NAME = "Chiang Mai Airport Pocket Guide"
DESC = ("Chiang Mai Airport (CNX) in your pocket, offline: arrival steps, the City Bus, vans, taxis and Grab into the "
        "old city and Nimman, ATMs, SIM cards, Wi-Fi, help and your flight out. By PackSmart.")
ESIM = "https://airalo.tpo.lu/prwfnFBe"
TRANSFER = "https://tpo.lu/qC7T0DP8"        # private airport transfer (Welcome Pickups home page; w121 gives each page its own Sub ID, B337)            # the Thailand eSIM page (same link as the /thailand hub)
NOTES = ["chiangmai-sources.md", "entry-sources.md", "money-safety-sources.md", "suvarnabhumi-sources.md"]
AOT = "Airports of Thailand"

# every fact the guide states, as it appears in the notes: the build stops if a note no longer says it
MUST = ["Service Hour: 06:00 – 24:00", "Airport phone: +665-392-2000", "AOT Call Center 1722",
        "Baggage Claim No. 1 – 3 for Domestic Flights; Baggage Claim No. 4 - 5 for International Flights",
        "the Baggage Service Counter is in the Domestic and International Arrival Lounge",
        "Biometric System, 18 counters",
        "ATMs, all International, Floor 1, arrival zone, public area, 24 hours: Bangkok Bank (BBL), Krungsri (BAY), Siam Commercial Bank (SCB)",
        "No ATM listed in the domestic terminal",
        "Bangkok Bank (BBL) currency exchange counter: International, Floor 1, arrival zone, public area; listed closing 10.00 PM",
        "AIS (AIS Traveller SIM", "Floor 1, Entrance 3 and 6, International, arrival zone, public area; listed closing 10.00 PM",
        "TRUE (TrueMove H SIM cards and internet packages): Floor 1, Entrance 2, Domestic",
        "Dtac (\"Tourist SIM\" packages): International, Floor 1, arrival zone, public area; listed closing 09.00 PM",
        "AOT Airport Free Wi-Fi by NT", "immediately for 60 minutes",
        "No left-luggage or luggage storage service is listed",
        "Medical Center: Domestic, Floor 1, arrival zone, public area, 24 hours",
        "Boots: Domestic, Floor 2, landside (before the X-ray security checkpoint)",
        "Lost & Found Center: International, Floor 1, arrival zone, public area; listed closing 09.00 PM",
        "stored for one year", "baggage.services@airportthai.co.th",
        "Muslim Prayer Room: Domestic, Floor 2, arrival zone, public area, 24 hours",
        "Wheelchair Counter Service: Domestic, Floor 1, arrival zone, public area; listed closing 12.00 AM; phone 065 502 6867",
        "Tourist Assistance Center (Ministry of Tourism): International, Floor 1, arrival zone, public area; listed closing 12.00 AM",
        "Thai Tourist Police office: Domestic, Floor 1, arrival zone, public area; listed closing 10.00 PM",
        "No transfer procedure page exists on the Chiang Mai site",
        "should not exceed 56 x 40 x 23 cm", "maximum weight 7 kg (15 lbs)", "at least 45 minutes before boarding",
        "30 CUSS machines at 5 places", "minimum 2,000 baht per store per form on the same day",
        "Taxi Meter: Entrance 1, Main Terminal, Floor 1, public area; listed closing 11.00 PM; phone +66 53-271-371",
        "An additional charge of 50 Baht will be collected as a gratuity for taxi drivers",
        "Airport Taxi (flat-rate", "listed closing 12.00 AM; phone 053-201-307",
        "RTC Chiang Mai City Bus: \"DOOR NO.1\"", "phone 094-843-3035",
        "The fare is only 50 baht per trip, whether for short or long distances.",
        "Chiang Mai Gate, Pantip Plaza (Night Bazaar)", "Tha Pae Gate, Chang Phuak Gate, Kad Suan Kaew, Nimmanhaemin",
        "Please verify the fare and travel routes once again before your journey.",
        "Airport Shuttle Bus (a van to hotels on the main roads): Gate 10, International, Floor 1",
        "A1: 40 Baht. Chiang Mai Airport - Nimmanhaemin Road – Huay Kaew Road – City Moat",
        "A2: 40 Baht. Chiang Mai Airport – Mahidol Road – Night Bazaar", "A3: 60 Baht",
        "Car park, Domestic, Floor 1, public area, 24 hours; phone 02-0212530",
        "No airport rail line serves Chiang Mai",
        "within 3 days", "tdac.immigration.go.th", "\"Tourist police: 1155\"", "\"Ambulance: 1669\"", "\"Police: 191\"",
        "200 cigarettes or 250 g of tobacco", "no more than 1 litre of alcohol", "20,000 baht in total"]
notes_say(W, NOTES, MUST)


def read(page):
    return src_line("%s, %s, read 16 December 2026." % (AOT, page))


# ---------------------------------------------------------------- the tabs
ARRIVE = "".join([
    '<div class="lead"><b>Two terminals, International and Domestic.</b> The airport is open <b>06:00 to 24:00</b>, '
    'not all night. Everything here works without signal once this page is saved on your phone.</div>',
    card("passport", "Flying in from abroad? The Digital Arrival Card", ul([
        "Every non-Thai visitor fills in the <b>Thailand Digital Arrival Card (TDAC)</b> online, <b>within 3 days before arrival</b>. It is <b>free</b>.",
        "Only on the Immigration Bureau's own site, <b>tdac.immigration.go.th</b>. Be careful of sites that charge a fee.",
        "It is not a visa. Already in Thailand and flying in from Bangkok or Phuket? You did this when you first arrived."]) +
        src_line("Royal Thai Embassies (Washington, Buenos Aires, Dubai, Manama), read 16 December 2026.")),
    card("list", "Your arrival, step by step", '<ol class="steps">'
        "<li><b>Health control</b> (international flights only).</li>"
        "<li><b>Passport control</b> (international flights only): 18 counters, and priority lanes for passengers with special needs.</li>"
        "<li><b>Baggage claim</b>: belts <b>1 to 3</b> are domestic, <b>4 and 5</b> international. Bag missing or damaged? The Baggage Service Counter is in both arrival halls.</li>"
        "<li><b>Quarantine and customs</b> (international): Green channel if you have nothing to declare, Red if you do (allowances in the Leaving tab).</li>"
        "<li><b>Out to the hall</b>: cash, SIM cards and the way into town are on the next tabs.</li></ol>" +
        read("\"Arrival Procedure (Main Terminal)\"")),
    card("wifi", "Free Wi-Fi", "<p>Network <b>AOT Airport Free Wi-Fi by NT</b>. Enter your email and accept the terms: <b>60 minutes</b> of internet. "
        "Airports of Thailand advises against banking on public Wi-Fi.</p>" +
        read("\"Chiang Mai Airport Free Wi-Fi Access\"")),
    card("help", "Who to ask", ul([
        "<b>Tourist Assistance Center</b> (Ministry of Tourism): International terminal, Floor 1, arrivals, until midnight. Directions, transport and help in an emergency.",
        "Airport phone <b>053 922 000</b>; Airports of Thailand call center <b>1722</b>."]) +
        read("\"Tourist Assistance Center\" and \"Contact Us\"")),
])

TOWN = "".join([
    '<div class="lead"><b>Into the old city and Nimman.</b> There is no train: the official ways are a bus, vans, '
    'taxis and Grab, from Airports of Thailand\'s transport directory. Fares and stops change: check on the spot.</div>',
    card("bus", "RTC City Bus, line 24", ul([
        "Boards at <b>Door No. 1</b>, outside the International terminal, Floor 1.",
        "<b>50 baht a trip</b>, short or long.",
        "One loop line, both ways. It stops at <b>Tha Pae Gate</b>, <b>Chang Phuak Gate</b>, <b>Nimmanhaemin</b> and Kad Suan Kaew; the left loop also passes <b>Chiang Mai Gate</b> and the <b>Night Bazaar</b>.",
        "Airports of Thailand lists it until midnight and gives no first bus. Its own advice: check the fare and the route before you ride.",
        "Phone 094 843 3035."]) +
        read("\"RTC Chiang Mai City Bus\"")),
    card("bus", "Airport shuttle vans A1 to A3", ul([
        "Counter at <b>Gate 10</b>, International terminal, Floor 1. Vans to hotels along the main roads.",
        "<b>A1</b>, 40 baht: Nimmanhaemin Road, Huay Kaew Road and the <b>moat around the old city</b>.",
        "<b>A2</b>, 40 baht: Mahidol Road, the <b>Night Bazaar</b> and hotels on Chang Klan Road.",
        "<b>A3</b>, 60 baht: the Second Ring Road to the 700th Anniversary Stadium.",
        "Fares are for the whole route. Listed until midnight."]) +
        read("\"Airport Shuttle Bus\"")),
    card("car", "Taxis", ul([
        "Both counters are at <b>Entrance 1</b>, Main Terminal, Floor 1.",
        "<b>Taxi Meter</b>: the meter plus a <b>50 baht fee</b> for the driver (a Ministry of Transport rule). Listed until 23:00. Phone 053 271 371.",
        "<b>Airport Taxi</b>: a fixed price set at the airport, paid at the counter; Airports of Thailand lists no fares. Listed until midnight. Phone 053 201 307.",
        "Landing late? Airports of Thailand gives closing times only, so ask at the counter which one is still running."]) +
        read("\"Taxi Meter\" and \"Airport Taxi\"") +
        '<p class="alt">Rather be met? A private transfer is booked before you fly, also for the trip back to the airport.</p>' +
        partner(TRANSFER, "Private airport transfer", "A driver meets you in arrivals, fixed price paid ahead", "cnx-pocket-transfer")),
    card("phone", "Grab (ride-hailing)", "<p>Pick-up at the marked points in the <b>car park by the Domestic terminal</b>, Floor 1, 24 hours. Fares as shown in the Grab app.</p>" +
        read("\"Grab Taxi pick-up and drop-off points\"")),
])

MONEY = "".join([
    '<div class="lead"><b>Cash and a phone line.</b> Listed by Airports of Thailand, with the closing times they give.</div>',
    card("money", "ATMs", ul([
        "<b>International terminal, Floor 1</b> (arrivals): Bangkok Bank, Krungsri and Siam Commercial Bank ATMs, 24 hours.",
        "Landed on a domestic flight? Airports of Thailand lists <b>no ATM in the Domestic terminal</b>: walk over to the International one."]) +
        read("\"Bank/ATM/Exchange\"")),
    card("card", "Money exchange", ul([
        "<b>Bangkok Bank</b>: International terminal, Floor 1, arrivals hall, until 22:00.",
        "Kasikorn Bank, in the international arrivals area before you go out, and Krungthai, in the hall, are listed until 17:00.",
        "No rates or fees are listed."]) +
        read("\"Bank/ATM/Exchange\"")),
    card("phone", "Thai SIM cards", ul([
        "<b>AIS</b>: International terminal, Floor 1, Entrances 3 and 6, until 22:00.",
        "<b>dtac</b>: International terminal, Floor 1, until 21:00.",
        "<b>TRUE</b>: Domestic terminal, Floor 1, Entrance 2 (arrivals), until midnight.",
        "No prices are listed: ask at the shop."]) +
        read("\"Shop and Dine\"") +
        '<p class="alt">Landing late or rather skip the queue? An eSIM is set up on your phone before you fly.</p>' +
        partner(ESIM, "Thailand eSIM", "Set it up before you fly, switch on when you land", "cnx-pocket-esim")),
    card("suitcase", "Left luggage", ul([
        "Airports of Thailand lists <b>no left luggage</b> at Chiang Mai. Ask at the Tourist Assistance Center (Arrive tab)."]) +
        read("\"Airport Services\"")),
])

HELP = "".join([
    '<div class="lead"><b>Need help?</b> Tap a number to call.</div>',
    card("help", "Emergency numbers in Thailand", '<div class="tels">' +
        tel("1155", "Tourist Police, 24 hours, in English and other languages") + tel("1669", "Medical emergency, ambulance") +
        tel("191", "Police") + tel("199", "Fire") + '</div>' +
        src_line("UK Foreign Office and the Tourism Authority of Thailand, read 16 December 2026.")),
    card("phone", "At the airport", '<div class="tels">' +
        tel("053 922 000", "Chiang Mai Airport") + tel("1722", "Airports of Thailand call center") +
        tel("065 502 6867", "Wheelchair counter") + '</div>' +
        read("\"Contact Us\" and \"Wheelchair Counter Service\"")),
    card("shield", "Doctor and pharmacy", ul([
        "<b>Medical Center</b>: Domestic terminal, <b>Floor 1</b>, arrivals hall, 24 hours. First aid, common illnesses and medicines.",
        "<b>Boots</b> pharmacy: Domestic terminal, Floor 2, before security, until 22:00."]) +
        read("\"Medical Center\" and \"Shop and Dine\"")),
    card("question", "Lost something?", ul([
        "Bag missing or left something on the plane? Go to your <b>airline</b> first, at the Baggage Service Counter in the arrival hall.",
        "<b>Lost &amp; Found Center</b>: International terminal, Floor 1, until 21:00. Found items are kept for a year.",
        "From home: email baggage.services@airportthai.co.th.",
        "The Tourist Police office is in the Domestic terminal, Floor 1, until 22:00."]) +
        read("\"Lost &amp; Found\" and \"Thai Tourist Police\"")),
    card("dove", "Prayer room", "<p>Muslim Prayer Room in the <b>Domestic terminal, Floor 2</b>, 24 hours, with an area for wudu.</p>" +
        read("\"Muslim Prayer Room\"")),
    card("walk", "Wheelchairs and special assistance", ul([
        "Wheelchair counter: <b>Domestic terminal, Floor 1</b>, arrivals, until midnight. Phone 065 502 6867.",
        "Staff help from check-in to the gate, with boarding and with baggage claim. Ask your airline, ideally when you book."]) +
        read("\"Wheelchair Counter Service\"")),
])

LEAVE = "".join([
    '<div class="lead"><b>Flying out.</b> Be at your gate at least 45 minutes before boarding.</div>',
    card("ticket", "Your departure", ul([
        "Check in at a counter, a self check-in machine or on your phone. There are 30 self check-in machines, in the Domestic terminal and near Gates 8 and 9 in the International one.",
        "Carry-on: up to 56 x 40 x 23 cm and 7 kg (your airline's own rule wins).",
        "Security: your boarding pass and an original ID or passport. International flights: passport control after security.",
        "The airport is open 06:00 to 24:00: a very early flight means arriving from 06:00."]) +
        read("\"Departure Procedure (Main Terminal)\" and \"Self Check-in and Bag Drop\"")),
    card("money", "VAT refund for tourists", ul([
        "<b>Before check-in</b>, show your goods at the Customs office in front of the International arrival hall, Floor 1.",
        "Then claim at the VAT Refund office in the departure hall. At least 2,000 baht per shop, per form, on the same day."]) +
        read("\"VAT Refund\"")),
    card("plane", "Connecting to another flight", ul([
        "Airports of Thailand has <b>no connection page</b> for Chiang Mai. On one ticket, your airline tells you whether your bag goes through; ask at its counter.",
        "Flying on via Bangkok? Save the guide for the airport you land at."]) +
        read("\"Passenger Guide\"") + xguide(KEY, "bkk", "Suvarnabhumi Pocket Guide") + xguide(KEY, "dmk", "Don Mueang Pocket Guide")),
    card("drink", "Coming in: what you can bring duty-free", ul([
        "Personal belongings up to 20,000 baht in total.",
        "Up to <b>200 cigarettes</b> (or 250 g of tobacco) and <b>1 litre of alcohol</b>.",
        "More than that: declare it on the Red Channel."]) +
        src_line("Airports of Thailand, from the Customs Department, read 16 December 2026.")),
])

TABS = [("arrive", "Arrive", "plane", ARRIVE), ("town", "Into town", "bus", TOWN), ("money", "Cash & SIM", "money", MONEY),
        ("help", "Help", "help", HELP), ("leave", "Leaving", "suitcase", LEAVE), ("words", "Thai words", "manners", WORDS + next_card(KEY))]
for _k, _l, icon, _b in TABS:
    if icon not in D:
        sys.exit("w215: tile_icons has no drawing called " + icon)

build({"W": W, "V": V, "KEY": KEY, "AP": "CNX", "PAGE": PAGE, "CHECKED": CHECKED, "NAME": NAME, "SHORT": "Chiang Mai",
       "DESC": DESC, "OG": "Chiang Mai Airport Pocket Guide: no app, works offline",
       "MAN_DESC": "Chiang Mai Airport (CNX) offline: arrival, the bus, vans and taxis into the old city, cash, SIM cards and help.",
       "KICKER": "Pocket Guide &middot; Chiang Mai &middot; CNX", "H1": "Chiang Mai Airport", "THAI": "เชียงใหม่",
       "FOOTSRC": "Airports of Thailand (the airport operator), Royal Thai Embassies, the UK Foreign Office and the Tourism Authority of Thailand",
       "WA_TEXT": ("Chiang Mai Airport Pocket Guide: the City Bus, vans and taxis into the old city, cash, SIM cards and help. "
                   "No app, works offline: https://www.packsmartapp.com/cnx-pocket?src=wa"),
       "TABS": TABS})
