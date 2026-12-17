"""The South Korea trip cost calculator's prices (w221, 17 Dec 2026, B347).

Every figure here is from docs/research/korea/prices-sources.md, getting-around-sources.md, incheon-gimpo-sources.md or
entry-sources.md, read 17 December 2026; QUOTES lists the text each figure stands on and w221 fails if a note no longer
says it. All prices in won.

Who goes is five bands, because Korea's fee tables are set by age: adults 19 to 64, 65 and over, teens 13 to 18,
children 7 to 12, and under 7. Each price is [adult, 65+, teen, child, under 7]. Where an official table gives no
price for a band (N Seoul Tower and the cable car give no ages; the Jeju tables stop at 7; AREX gives no fare under 6)
we count that band at the nearest price the table does give, never at zero, and the page says so (D78: no made-up
discounts).

The palaces (KHS): adults 19 to 64 pay, foreigners 18 and under and 65 and over go free, and so does anyone in hanbok.
Five or more palace tickets cost more than the Integrated Palace Ticket (6,000 won), so the calculator uses the
ticket when it is cheaper. The Secret Garden needs the Changdeokgung palace ticket too.
"""

CHECKED = "17 December 2026"
BANDS = ["ad", "se", "te", "ch", "u7"]

# id, area, name, [ad, se, te, ch, u7], kind ("palace" | "garden" | "" ), price label on the card, source, note
SIGHTS = [
    ("gbg", "Seoul", "Gyeongbokgung Palace", [3000, 0, 0, 0, 0], "palace",
     "3,000 won &middot; free under 19 and 65+", "Korea Heritage Service", ""),
    ("cdg", "Seoul", "Changdeokgung Palace", [3000, 0, 0, 0, 0], "palace",
     "3,000 won &middot; free under 19 and 65+", "Korea Heritage Service", ""),
    ("huwon", "Seoul", "Changdeokgung Secret Garden tour", [5000, 5000, 2500, 2500, 0], "garden",
     "5,000 won &middot; 7&ndash;18: 2,500 &middot; plus the palace ticket", "Korea Heritage Service", ""),
    ("cgg", "Seoul", "Changgyeonggung Palace", [1000, 0, 0, 0, 0], "palace",
     "1,000 won &middot; free under 19 and 65+", "Korea Heritage Service", ""),
    ("dsg", "Seoul", "Deoksugung Palace", [1000, 0, 0, 0, 0], "palace",
     "1,000 won &middot; free under 19 and 65+", "Korea Heritage Service", ""),
    ("jm", "Seoul", "Jongmyo Shrine", [1000, 0, 0, 0, 0], "palace",
     "1,000 won &middot; free under 19 and 65+", "Korea Heritage Service", ""),
    ("nst", "Seoul", "N Seoul Tower observatory", [29000, 29000, 29000, 23000, 23000], "",
     "29,000 won &middot; child 23,000", "Visit Seoul", "no ages given: 13 and over counted as adults"),
    ("cable", "Seoul", "Namsan Cable Car, round trip", [15000, 15000, 15000, 11500, 11500], "",
     "15,000 won &middot; child 11,500", "Visit Seoul", "no ages given: 13 and over counted as adults"),
    ("sky", "Seoul", "Seoul Sky, Lotte World Tower", [33000, 33000, 33000, 29000, 29000], "",
     "33,000 won (13+) &middot; 3&ndash;12: 29,000", "Visit Seoul", ""),
    ("bulguksa", "Gyeongju", "Bulguksa Temple", [0, 0, 0, 0, 0], "",
     "Free since 4 May 2023", "Bulguksa", ""),
    ("seokguram", "Gyeongju", "Seokguram Grotto", [0, 0, 0, 0, 0], "",
     "Free since 4 May 2023", "Seokguram", ""),
    ("donggung", "Gyeongju", "Donggung Palace and Wolji Pond", [3000, 3000, 2000, 1000, 1000], "",
     "3,000 won &middot; teen 2,000 &middot; child 1,000", "Korea Tourism Organization", "no ages given"),
    ("seongsan", "Jeju", "Seongsan Ilchulbong", [5000, 5000, 2500, 2500, 2500], "",
     "5,000 won &middot; 7&ndash;24: 2,500", "Jeju Province", "ages 19 to 24 pay 2,500"),
    ("manjang", "Jeju", "Manjanggul lava tube", [4000, 4000, 2000, 2000, 2000], "",
     "4,000 won &middot; 7&ndash;24: 2,000", "Jeju Province", "ages 19 to 24 pay 2,000"),
]
PALACE_PASS = 6000          # the Integrated Palace Ticket: the four palaces and Jongmyo, not the Secret Garden

# from the airport: value, label, [ad, se, te, ch, u7], source, note on the line
ARRIVE = [
    ("none", "Not counting this", [0, 0, 0, 0, 0], "", ""),
    ("arexx", "AREX Express train, Incheon to Seoul Station", [13000, 13000, 13000, 9500, 9500],
     "AREX, read 17 December 2026", "child fare 6 to 12; no fare is given under 6, so they are counted at it"),
    ("arex1", "AREX All-stop train, Terminal 1 to Seoul Station", [4750, 4750, 4750, 0, 0],
     "AREX, read 17 December 2026", "by transport card; children 6 to 13 pay less (not added), under 6 free"),
    ("arex2", "AREX All-stop train, Terminal 2 to Seoul Station", [5350, 5350, 5350, 0, 0],
     "AREX, read 17 December 2026", "by transport card; children 6 to 13 pay less (not added), under 6 free"),
    ("bus", "Airport limousine bus 6001, 6002 or 6015", [17000, 17000, 17000, 17000, 17000],
     "Incheon Airport, read 17 December 2026", "one fare is given; everyone counted at it"),
]

# the Climate Card Short-Term Pass (Seoul subways and city buses): days, price; plus the card itself
CLIMATE = [(1, 5000), (2, 8000), (3, 10000), (5, 15000), (7, 20000)]
CLIMATE_CARD = 3000
# KORAIL PASS Select: days, adult (13+), child (6 to 12); one child under 6 free per adult
KORAIL = [(2, 131000, 66000), (3, 186000, 93000), (4, 234000, 117000), (5, 275000, 138000)]
KETA = 10000

QUOTES = {
    "prices-sources.md": [
        "경복궁 | 대인 | 3,000원 | 3,000원", '"전각관람" / "대인" / "3,000원"', "창경궁 | 대인 | 1,000원 | 1,000원",
        "덕수궁 | 대인 | 1,000원 | 1,000원", "종묘 | 대인 | 1,000원 | 1,000원", "외국인 만19세~만64세",
        "만 18세 이하 및 만 65세 이상 외국인", "한복을 착용한 자", '"대인 | 5,000원 | 5,000원 | 5,000원 | 5,000원 | 만19세~만64세"',
        '"소인 | 2,500원 | 2,500원 | 2,500원 | 2,500원 | 만7세~만18세"', "후원관람 무료관람 대상자 : 만6세 이하",
        "후원관람 시 전각관람권도 필수로 구매요망", 'Price: "6,000원"', "4대궁 및 종묘(창덕궁 후원 제외)",
        "Adults - KRW 29,000", "Children - KRW 23,000", "Adults (13+): 33,000 KRW", "Children (3-12): 29,000 KRW",
        "Adults: 15,000 KRW (round trip)", "Children: 11,500 KRW (round trip)", "2023년 5월 4일부터 관람료는 무료입니다",
        "Adults 3,000 won / Teenagers 2,000 / Children 1,000 won", '"어른" "5,000원" "4,000원" "25세이상 ~ 64세까지"',
        '"어린이" "2,500원" "2,000원" "7세이상 ~ 12세까지"', '"어른" "4,000원" "3,000원" "25세이상 ~ 65세까지"',
        '"어린이" "2,000원" "1,500원" "7세이상 ~ 12세까지"', "매주 수요일",
    ],
    "incheon-gimpo-sources.md": [
        "Adult:KRW 13,000", "Child:KRW 9,500", '(child = "Age 6-12")', "Terminal 1 to Seoul KRW 4,750",
        "Terminal 2 to Seoul KRW 5,350", "6001 (Dongdaemun, via Seoul Station and Myeong-dong): KRW 17,000",
        "6002 (Cheongnyangni, via Hongik Univ., Gwanghwamun and Jongno): KRW 17,000",
        "6015 (Myeong-dong, via Mapo and Gongdeok): KRW 17,000", 'Infants under 6: "Free',
    ],
    "getting-around-sources.md": [
        "1-Day Pass KRW 5,000", "2-Day Pass KRW 8,000", "3-Day Pass KRW 10,000", "5-Day Pass KRW 15,000",
        "7-Day Pass KRW 20,000", "purchased separately for KRW 3,000", "2-Day Select Pass KRW 131,000 / KRW 66,000",
        "3-Day Select Pass KRW 186,000 / KRW 93,000", "4-Day Select Pass KRW 234,000 / KRW 117,000",
        "5-Day Select Pass KRW 275,000 / KRW 138,000", "Adult: Age 13 and over / Child: Age 6 to 12",
        "Up to one child under 6 can travel free of charge per adult", '"[basic fare] Within 10km : 1,550KRW"',
    ],
    "entry-sources.md": ["한화 1만원", "unless under 18 or 65+", "2027년 12월 31일까지"],
}

# what we could not price from an official page, and where to find it
NOT_PRICED = [
    ("KTX tickets", "KORAIL's fare search could not be read, so no single fare is shown. See the fare for your train "
     "and date when you book on KORAIL's own site or at the station; the KORAIL PASS above is the one KORAIL price we read."),
    ("Hallasan", "The two summit trails need a booking. The park's fee table on its own site shows no amounts, so we "
     "add nothing: check the Hallasan National Park booking site."),
    ("Busan sights", "Busan X the Sky and Haeundae Blueline Park did not load from their own sites. See the price on "
     "each operator's site."),
    ("Subway and bus rides without a pass", "Seoul Metro's basic adult fare by transport card is 1,550 won for up to "
     "10 km, more for longer trips; a T-money card costs 4,000 won at convenience stores."),
    ("Flights to Jeju", "Put them in with your own flights, or add them to your food and hotel figures."),
    ("Taxis", "Fares run by the meter; Seoul's regular taxis start at 4,800 won."),
]

# the opening state, shown in the hub banner and on a fresh load: two adults, 4 nights in Seoul and 2 in Busan,
# Gyeongbokgung, Changdeokgung, N Seoul Tower, the AREX Express, a 3-day Climate Card
EXAMPLE = {"ad": 2, "se": 0, "te": 0, "ch": 0, "u7": 0, "n": {"sel": 4, "bus": 2, "jeju": 0, "gj": 0},
           "s": ["gbg", "cdg", "nst"], "arr": "arexx", "cc": 3, "kp": 0, "keta": 0, "hb": 0}


def _people(st):
    return [st[b] for b in BANDS]


def palace_lines(st):
    """[(name, amount)] for the palaces in st['s'], with the integrated ticket when it is cheaper."""
    sel = [s for s in SIGHTS if s[0] in st["s"]]
    if any(s[0] == "huwon" for s in sel) and not any(s[0] == "cdg" for s in sel):
        sel.append([s for s in SIGHTS if s[0] == "cdg"][0])
    pal = [s for s in sel if s[4] == "palace"]
    out = []
    if pal and not st.get("hb"):
        one = sum(s[3][0] for s in pal)
        if one > PALACE_PASS:
            out.append(("Integrated Palace Ticket", PALACE_PASS * st["ad"]))
        else:
            out += [(s[2], s[3][0] * st["ad"]) for s in pal]
    elif pal:
        out += [(s[2] + " (in hanbok, free)", 0) for s in pal]
    return out


def example_total():
    """The banner's figure: the opening state's official fees and fares (no own figures)."""
    st = EXAMPLE
    ppl = _people(st)
    t = sum(a for _, a in palace_lines(st))
    for s in SIGHTS:
        if s[0] in st["s"] and s[4] == "":
            t += sum(p * n for p, n in zip(s[3], ppl))
    ar = [a for a in ARRIVE if a[0] == st["arr"]][0]
    t += sum(p * n for p, n in zip(ar[2], ppl))
    if st["cc"]:
        cc = dict(CLIMATE)[st["cc"]]
        t += (cc + CLIMATE_CARD) * (st["ad"] + st["se"] + st["te"] + st["ch"])
    return t
