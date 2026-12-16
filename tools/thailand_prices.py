"""thailand_prices: the prices behind the Thailand trip cost calculator (/thailand-budget, w206) and its banner on
/thailand (tools/budget_banner_th.py), 16 Dec 2026, B304.

Every figure is from docs/research/thailand/prices-sources.md or getting-around-sources.md (official pages only, read
16 December 2026). Nothing from "Not verified" is priced: those go in NOT_PRICED with how to find the price. w206
checks each figure against the notes, so a changed note fails the build. EXAMPLE is the calculator's opening state;
example_total() works it out the same way the page's script does (window.__tbTotal on a fresh load must equal it).
Not a page and not run on its own; it lives in tools/, never under public/.
"""
CHECKED = "16 December 2026"

# id, area, name, adult, child, rule, source, note-check text (must appear in the note)
#   rule "u120": children under 120 cm free, taller children pay the adult price (the attraction's own words)
#   rule "half": the DNP child rate (the schedule gives no age)
#   rule "all":  no child rate stated, everyone pays the price
SIGHTS = [
    ("grandpalace", "Bangkok", "Grand Palace and Wat Phra Kaew", 500, 0, "u120",
     "Bureau of the Royal Household", "500 baht for Foreigners"),
    ("watpho", "Bangkok", "Wat Pho (the Reclining Buddha)", 300, 0, "u120",
     "Wat Pho", "Admission fee: 300 Baht"),
    ("ayutthaya", "Day trip from Bangkok", "Ayutthaya Historical Park, 7-site ticket", 300, 300, "all",
     "Fine Arts Department, April 2026 notice", "foreigners **300 baht**"),
    ("sukhothai", "Northern Thailand", "Sukhothai Historical Park, all three zones", 400, 400, "all",
     "Fine Arts Department, the park's published rates", "**400 for flat rate**"),
    ("inthanon", "Chiang Mai", "Doi Inthanon National Park", 300, 150, "half",
     "Department of National Parks (DNP), fee schedule of 2 June 2023", "Doi Inthanon \"ดอยอินทนนท์\""),
    ("suthep", "Chiang Mai", "Doi Suthep–Pui National Park", 100, 50, "half",
     "Department of National Parks (DNP), fee schedule of 2 June 2023", "Doi Suthep–Pui \"ดอยสุเทพ-ปุย\""),
    ("erawan", "Kanchanaburi", "Erawan National Park (the waterfall)", 300, 150, "half",
     "Department of National Parks (DNP), fee schedule of 2 June 2023", "Erawan \"เอราวัณ\""),
    ("khaosok", "Surat Thani", "Khao Sok National Park", 200, 100, "half",
     "Department of National Parks (DNP), fee schedule of 2 June 2023", "Khao Sok \"เขาสก\""),
    ("phiphi", "Krabi and Phuket", "Phi Phi islands: Phi Phi Don, Phi Phi Le, Bamboo Island", 400, 200, "half",
     "Department of National Parks (DNP), fee schedule of 2 June 2023", "Mu Ko Phi Phi"),
    ("phangnga", "Krabi and Phuket", "Ao Phang-nga National Park (Phang Nga Bay)", 300, 150, "half",
     "Department of National Parks (DNP), fee schedule of 2 June 2023", "Ao Phang-nga \"อ่าวพังงา\""),
    ("similan", "Krabi and Phuket", "Similan Islands National Park", 500, 250, "half",
     "Department of National Parks (DNP), fee schedule of 2 June 2023", "Mu Ko Similan"),
    ("angthong", "Koh Samui", "Ang Thong Marine National Park", 200, 100, "half",
     "Department of National Parks (DNP), fee schedule of 2 June 2023", "Mu Ko Ang Thong"),
]

# boat legs: id, name, options [(value, label, price per person, source)]
FERRIES = [
    ("samui", "Surat Thani (Donsak Pier) to Koh Samui", [
        ("cat", "Catamaran, 450 baht", 450, "Lomprayah 2026 timetable"),
        ("car", "Car ferry, 200 baht", 200, "Raja Ferry Port, fares announced by Surat Thani Province"),
    ]),
    ("phangan", "Koh Samui to Koh Phangan", [
        ("std", "Catamaran or speed boat, 350 baht", 350, "Lomprayah 2026 timetable"),
        ("exp", "Express boat, 250 baht", 250, "Lomprayah 2026 timetable"),
    ]),
    ("tao", "Koh Phangan to Koh Tao", [
        ("std", "Catamaran, 600 baht", 600, "Lomprayah 2026 timetable"),
        ("exp", "Express boat (12:00), 450 baht", 450, "Lomprayah 2026 timetable"),
    ]),
    ("bkktao", "Bangkok to Koh Tao, bus and boat overnight", [
        ("exp", "Bus and Express boat, 850 baht", 850, "Lomprayah 2026 timetable"),
        ("cat", "Bus and catamaran, 1,250 baht", 1250, "Lomprayah 2026 timetable"),
    ]),
]

ARRIVE = [  # value, label, price per person, flat per trip, source
    ("arl", "Suvarnabhumi: Airport Rail Link into the city", 45, 0, "Government Public Relations Department, 15 to 45 baht (2023); we count the top fare"),
    ("red", "Don Mueang: SRT Red Line to Krung Thep Aphiwat", 33, 0, "SRT Electrified Train fare table, 16 December 2026"),
    ("taxi", "Suvarnabhumi: public taxi (meter plus 50 baht)", 0, 50, "Airports of Thailand: the meter, a 50-baht airport charge, tolls paid by passengers"),
    ("none", "Not needed (a hotel car, or I'll decide later)", 0, 0, ""),
]
BTS_PASS = 150      # BTS One-Day Pass, per person (getting-around-sources.md)
BOAT_ORANGE = 18    # Chao Phraya Express Boat, Orange Line flat fare, per ride (prices-sources.md)

NOT_PRICED = [
    ("Wat Arun", "The temple's own site could not be read. Pay at the gate."),
    ("Bangkok to Chiang Mai by train", "The State Railway of Thailand's D-Ticket shows fares when you book."),
    ("Long-distance buses", "Transport Co. (Bor Kor Sor) shows route fares when you book; we only read its per-kilometre rate."),
    ("Ferries to Koh Phi Phi", "No ferry operator's own fare page could be read. Ask at the pier or your hotel."),
    ("Flights inside Thailand", "Compare fares on our flights page."),
    ("Taxi meter, Grab and tuk-tuks", "The airport taxi runs on the meter; agree a tuk-tuk fare before you get in."),
]

EXAMPLE = {"ad": 2, "kt": 0, "ks": 0, "n": {"bkk": 3, "cnx": 2, "and": 0, "gulf": 2},
           "s": ["grandpalace", "watpho", "ayutthaya", "inthanon"], "arr": "arl", "bts": 1, "boat": 2,
           "f": {"samui": "cat"}}


def sight_cost(sid, ad, kt, ks):
    """ad adults, kt children 120 cm and taller, ks children under 120 cm."""
    s = next(x for x in SIGHTS if x[0] == sid)
    a, c, rule = s[3], s[4], s[5]
    if rule == "u120":
        return a * (ad + kt)
    if rule == "half":
        return a * ad + c * (kt + ks)
    return a * (ad + kt + ks)


def example_total(e=EXAMPLE):
    ad, kt, ks = e["ad"], e["kt"], e["ks"]
    ppl = ad + kt + ks
    t = sum(sight_cost(s, ad, kt, ks) for s in e["s"])
    arr = next(x for x in ARRIVE if x[0] == e["arr"])
    t += arr[2] * ppl + arr[3]
    t += BTS_PASS * ppl * e["bts"] + BOAT_ORANGE * ppl * e["boat"]
    for fid, opt in e["f"].items():
        t += next(o for o in next(f for f in FERRIES if f[0] == fid)[2] if o[0] == opt)[2] * ppl
    return t
