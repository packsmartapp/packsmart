# Where to eat in Shinjuku: sources (B369, D93)

**Owner decisions, 18 Dec 2026:** the owner read the Tabelog scores in a browser (Tabelog blocks automated reading). At 3.5 or more and listed on /where-to-eat-in-tokyo (tools/tokyo_eats.json): Sugoi Niboshi Ramen Nagi (Golden Gai), Udon Shin, Yakiniku Ushigoro (Shinjuku 3-chome), Ginza Kyubey (Keio Plaza Hotel), Tajimaya Coffee Shop and Shinjuku Nakamuraya Manna. Below 3.5, not listed: Menya Musashi, Funabashiya, Suzuya, Kakiden, Daini Horaiya, Takano Fruit Parlour, AIN SOPH. Journey. KATSU Puripo: not listed (its own site gives no walking time). Kyubey stays although Keio Plaza Hotel was dropped from the stays page under D91 (owner: "Keep Kyubey"): Kyubey's own pages show no notice, and its bookings go to Kyubey, not the hotel. Key facts of all six re-read by Claude on 18 Dec 2026 (Nagi's walk, 24 hours and counter; Udon Shin's exit, hours and every-day opening; Ushigoro's walk, cards and hours; Kyubey's walk and hours; Tajimaya's walk, smoking and no bookings; Manna's walk, no bookings and closing day). Bands: Udon Shin cheap (plain bowls), Ushigoro special (dinner courses; lunch is mid).


Read 18 Dec 2026. Draft for `/where-to-eat-in-tokyo`, pilot area Shinjuku. Not yet in the repo.

Rules followed: facts only from each restaurant's own website (or its group's or chain's official site, said where it applies). No prices in any fact line; the price band is our own word, with its basis on a separate "Band basis" line and no figures. Walking times are in the restaurant's own words, Japanese quoted with our translation. "Who it suits" is our own judgement. tabelog.com was **not fetched**. The Tabelog URLs come from ordinary search results. The "search hint" next to some of them is the number that the search tool's summary quoted from cached Tabelog snippets. It is **unverified**, may be out of date, and is there only to show the owner which ones to check first. Every score is "to check".

Bands (ours): **cheap** = a meal under about 2,000 yen; **mid** = about 2,000 to 6,000; **special** = above.

HTTP status: every own-site page below returned 200 with `curl -sL -A 'Mozilla/5.0'` on 18 Dec 2026, unless a note says otherwise.

## Picks at a glance

| # | Name | Food type | Band | Walk (own words) | Booking (own site) | Tabelog URL (score: to check) | Search hint |
|---|---|---|---|---|---|---|---|
| 1 | Sugoi Niboshi Ramen Nagi, Shinjuku Golden Gai Honkan | Ramen (niboshi) | cheap | JR Shinjuku East Exit 8 min; Shinjuku-sanchome 3 min | not stated (phone listed) | https://tabelog.com/tokyo/A1304/A130401/13054766/ | ~3.64 |
| 2 | Soshi Menya Musashi (Shinjuku) | Ramen / tsukemen | cheap | JR Shinjuku West Exit 4 min | not stated (phone listed) | https://tabelog.com/tokyo/A1304/A130401/13001013/ | ~3.47–3.50 |
| 3 | Udon Shin | Udon | cheap–mid | Shinjuku Stn Exit 6 (Toei/Keio New Line) 2 min; JR New South Exit 6 min | TableCheck | https://tabelog.com/tokyo/A1304/A130401/13125862/ | ~3.67 |
| 4 | Tempura Funabashiya, Shinjuku Honten | Tempura | mid (to confirm) | JR Shinjuku East Exit 2 min | phone only | https://tabelog.com/tokyo/A1304/A130401/13012090/ | ~3.49 |
| 5 | Suzuya, Shinjuku Honten | Tonkatsu (tonkatsu chazuke) | cheap–mid (to confirm) | JR Shinjuku East Exit 3 min | not stated (phone listed) | https://tabelog.com/tokyo/A1304/A130401/13193593/ | ~3.46 |
| 6 | KATSU Puripo (in PRETTY PORK FACTORY), Shinjuku Honten | Tonkatsu (premium pork) | mid | **not stated on own site** | TableCheck or phone | https://tabelog.com/tokyo/A1304/A130401/13264309/ | ~3.85 |
| 7 | Yakiniku USHIGORO, Shinjuku 3-chome | Yakiniku (wagyu) | mid (lunch) / special (dinner) | JR Shinjuku East Exit 4 min | group online booking | https://tabelog.com/tokyo/A1304/A130401/13258565/ | ~3.65 |
| 8 | Ginza Kyubey, Keio Plaza Hotel | Sushi | special | JR Shinjuku West Exit 5 min | phone, Ikyu, online | https://tabelog.com/tokyo/A1304/A130401/13000776/ | ~3.51–3.53 |
| 9 | Shinjuku Kyo-kaiseki Kakiden | Kaiseki | special (lunch bento at the top of mid) | JR Shinjuku (Central East Exit) 1 min | TableCheck or phone | https://tabelog.com/tokyo/A1304/A130401/13000874/ | ~3.41–3.42 |
| 10 | Daini Horaiya (Omoide Yokocho) | Izakaya (motsuyaki, yakitori) | cheap | directions only, no minutes | own form (3 days ahead) or phone | https://tabelog.com/tokyo/A1304/A130401/13023539/ | ~3.38–3.41 |
| 11 | Shinjuku Nakamuraya Manna | Curry (Indian-style, since 1927) | mid | Shinjuku Stn East Exit 2 min; Marunouchi Line A6 direct | no bookings | https://tabelog.com/tokyo/A1304/A130401/13174647/ | ~3.5 |
| 12 | Takano Fruit Parlour, Shinjuku Main Store | Sweets (fruit parfaits) | cheap–mid | JR Shinjuku East Exit 1 min | online (ebica) | https://tabelog.com/tokyo/A1304/A130401/13004309/ | ~3.48 |
| 13 | Tajimaya Coffee Shop, Main Store (Omoide Yokocho) | Kissaten / coffee | cheap | Shinjuku Stn West Exit 3 min | no bookings | https://tabelog.com/tokyo/A1304/A130401/13000747/ | ~3.53 |
| 14 | AIN SOPH. Journey Shinjuku | Vegan (pancakes, meals) | mid | JR Shinjuku 7 min; Shinjuku-sanchome C5 exit, right outside | online only (TableCheck) | https://tabelog.com/tokyo/A1304/A130401/13150005/ | ~3.45–3.47 |

The hints put about half of these under 3.5 (Musashi, Funabashiya, Suzuya, Kakiden, Horaiya, Takano and Ain Soph are at or below the line). The owner's browser check decides. Likely 3.5 or more on the hints: Nagi, Udon Shin, KATSU Puripo, Ushigoro, Kyubey, Tajimaya, Manna.

Spread: west (Musashi, Kyubey, Horaiya, Tajimaya), east and Kabukicho (Nagi, Suzuya, KATSU Puripo), Shinjuku-sanchome (Funabashiya, Ushigoro, Kakiden, Manna, Takano, Ain Soph), south (Udon Shin).

## Flags

- **Kyubey sits inside Keio Plaza Hotel Tokyo**, which was dropped from the stays page on 18 Dec 2026 under D91 (the hotel's own page shows a 2026 guest-data leak notice). Kyubey's own pages show no such notice, and its bookings go through Kyubey (phone, Ikyu, its own online link), not the hotel. The owner should decide whether D91 also covers a restaurant inside that hotel.
- **KATSU Puripo:** its own site gives the address but **no walking time and no opening hours**. Rule 4 (the walk in its own words) is not met. Keep it only if the owner accepts the address alone, or swap it out.
- **Daini Horaiya:** its own site gives step-by-step directions from the JR West Exit ("3rd shop from the station end of Omoide Yokocho") but no minutes. The alley is next to the West Exit, but the minutes are not in its own words.
- **Data-leak screen:** no notice of 不正アクセス, 個人情報漏えい/漏洩, 流出, TEMAIRAZU, ransomware or a cyberattack on any page read (home, shop, news and FAQ pages of all 14 picks). A general search found 2026 restaurant-booking incidents (Fines' booking system, Sep 2026; Anrakutei, Dec 2026; Zetton). None is one of our picks, and none named TableCheck, TEMAIRAZU or ebica. Pages not screened: the corporate and IR pages of Nakamuraya, Takano and Sangue (Ushigoro's group).
- **Stale own-site notices:** Funabashiya's hours notice is dated 2022/2023 and its New Year closure is 2024/25. Manna's page still carries old COVID-hours notices under the current hours. Suzuya's news page has 2020–2022 COVID notices, while its shop page gives current hours. Re-check hours in a browser before publishing.
- **Smoking:** Tajimaya's main store says "全席喫煙" (smoking at all seats). Readers should know before they go.

---

## 1. Sugoi Niboshi Ramen Nagi, Shinjuku Golden Gai Honkan (すごい煮干ラーメン凪 新宿ゴールデン街店本館)
- Official site: `https://n-nagi.com/` (group: Nagi Spirits). Shop page: `https://n-nagi.com/shop/%e6%96%b0%e5%ae%bf%e3%82%b4%e3%83%bc%e3%83%ab%e3%83%87%e3%83%b3%e8%a1%97-%e6%9c%ac%e9%a4%a8-3-2-2/`. English: `https://n-nagi.com/english/`. All 200.
- Address: "東京都新宿区歌舞伎町1-1-10-2F 新宿ゴールデン街内"; English page: "Shinjuku Golden-gai (G2 street) 2F, 1-1-10, Kabukicho, Shinjuku-ku, Tokyo".
- Access: "東京メトロ丸の内線・副都心線・都営新宿線「新宿三丁目駅」 徒歩3分 JR「新宿駅東口」 徒歩8分" = 3 minutes' walk from Shinjuku-sanchome Station (Marunouchi, Fukutoshin and Toei Shinjuku lines), 8 minutes from JR Shinjuku Station East Exit.
- Food type: ramen. The niboshi (dried sardine) ramen and tsukemen; the menu also lists BUTAO tonkotsu bowls.
- Band: **cheap**. Band basis: a ramen counter. The own menu page shows the "￥" sign with no figures, so confirm on site.
- Bookings: not stated. The phone number is listed.
- English menu: not stated. The site has an English page with the shop list.
- Payment: not stated.
- Diet notes: not stated. The soup is built on dried fish (our note, from "日本全国から厳選した20種類以上の煮干を独自ブレンドした超濃厚スープ" = an extra-rich soup blended from more than 20 kinds of niboshi chosen from all over Japan).
- Hours as stated: "24時間営業" (open 24 hours). The New Year notice (dated 2025/12/18) said "通常営業" for this shop.
- Distinctive facts:
  - "新宿ゴールデン街からはじまった、"ラーメン凪"の創業店です。" = the first Ramen Nagi shop, where the chain began, in Golden Gai.
  - "10席（Ｌ字型カウンター10席）" = 10 seats at an L-shaped counter.
  - "【食べログ ラーメン 百名店2017受賞店】" (the shop's own claim. Not for our page, since we never show Tabelog.)
  - "ラーメン凪が仕入れる煮干は毎月5トン以上" = Nagi buys more than 5 tonnes of niboshi a month.
- Badge ideas: "Open 24 hours"; "In Golden Gai".
- Who it suits (ours): late arrivals and night owls, and solo travellers happy at a small counter up a narrow stair; fans of strong fishy broth.
- Tabelog: https://tabelog.com/tokyo/A1304/A130401/13054766/ (score: to check)

## 2. Soshi Menya Musashi (創始 麺屋武蔵), Shinjuku
- Official site: `https://menya634.co.jp/` (group site). Shop: `https://menya634.co.jp/storelist/shinjuku/`. Both 200.
- Address: "東京都新宿区西新宿7-2-6K-1（ケイワン）ビル1階".
- Access: "JR新宿駅西口より 徒歩4分" = 4 minutes' walk from JR Shinjuku Station West Exit.
- Food type: ramen and tsukemen.
- Band: **cheap**. Band basis: a ramen and tsukemen shop. The own shop page lists dishes with no figures, so confirm on site.
- Bookings: not stated. Phone listed.
- English menu: not stated (the site has an English language switch).
- Payment: not stated. Diet notes: not stated.
- Hours as stated: "11：00～22：00", closed days "無" (none). 19 seats.
- Distinctive facts:
  - "1998年6月オープン" "武蔵グループの総本店となります。" = opened June 1998; the head shop of the Musashi group (onlyone page).
  - "スープは鶏ガラと豚骨を主体とした「動物系スープ」と、かつお節、煮干しでとる「魚介系スープ」のダブルスープ" = a double soup of a chicken-and-pork-bone stock and a bonito-and-niboshi stock.
  - The menu offers tsukemen in plain, rich (濃厚), tantan and garlic styles.
- Badge ideas: "The group's first shop"; "Double soup".
- Who it suits (ours): a quick hot lunch near the west side's hotels; tsukemen first-timers.
- Tabelog: https://tabelog.com/tokyo/A1304/A130401/13001013/ (score: to check)

## 3. Udon Shin (うどん慎)
- Official site: `https://udonshin.com/` (pages `/index.php/menu/`, `/index.php/about/`, `/index.php/access/`). All 200. Official Instagram linked: `https://www.instagram.com/udon_shin.official/`.
- Address: "東京都 渋谷区 代々木2丁目 20番地 16号 相馬ビル1階" (it is in Shibuya-ku, just south of Shinjuku Station).
- Access: "都営新宿線・京王新線・大江戸線 【新宿駅】 ６番出口徒歩２分 / JR各線【新宿駅】 新南口 徒歩6分 / 小田急小田原線【南新宿駅】 徒歩5分" = 2 minutes from Exit 6 of Shinjuku Station (Toei Shinjuku, Keio New Line and Oedo lines), 6 minutes from the JR New South Exit, 5 minutes from Minami-Shinjuku Station.
- Food type: udon (with tempura).
- Band: **cheap–mid**. Band basis: on its own menu the plain bowls fall in our cheap band and the tempura and beef bowls in mid.
- Bookings: the "ご予約" link goes to TableCheck (`https://www.tablecheck.com/ja/shops/udonshin/reserve/...`).
- English menu: the online menu gives an English line (and a Korean line) under each dish. The site does not say whether there is a printed English menu in the shop.
- Payment: not stated. Diet notes: not stated. The broth is "削り節と昆布から取った関西風のダシ" (a Kansai-style dashi from shaved dried fish and kelp), so it is not vegetarian (our note).
- Hours as stated: "11:00～L.O.22:00 無休（年末年始は除く）" = last order 22:00, open every day except over New Year.
- Distinctive facts:
  - "切りおきや茹でおきは一切しておりません" and each bowl is "「打ちたて」「切りたて」「茹でたて」" = nothing is cut or boiled in advance; every bowl is freshly kneaded, cut and boiled.
  - "ご注文を受けてから 10～15分程の待ち時間をいただく場合" = there may be a 10 to 15 minute wait after ordering.
  - It uses ultra-soft "RO純水" (RO purified water) for the dashi.
- Badge ideas: "Cut to order"; "Near the South Exit".
- Who it suits (ours): travellers who want a light, fresh meal near Shinjuku's south side and the Busta bus terminal, and anyone not in a hurry.
- Tabelog: https://tabelog.com/tokyo/A1304/A130401/13125862/ (score: to check)

## 4. Tempura Funabashiya, Shinjuku Honten (天ぷら船橋屋 新宿本店)
- Official site: `https://www.tempura-funabashiya.com/` (pages 本店, ご予約, メニュー, 船橋屋130年のあゆみ). All 200. Not to be confused with funabashiya.co.jp, a different firm (kuzumochi sweets).
- Address: "〒160-0022 東京都新宿区新宿3-28-14".
- Access: "JR「新宿」駅 東口徒歩２分 / 東京メトロ丸の内線「新宿三丁目」駅 Ａ５出口を地上に出て目の前" = 2 minutes from JR Shinjuku East Exit; right in front of you as you come up Exit A5 of Shinjuku-sanchome Station.
- Food type: tempura.
- Band: **mid (to confirm)**. Band basis: its own site shows no figures (its menu page points to Gurunavi, which we do not use as a source), so confirm on its menu in the shop or by phone.
- Bookings: "ご予約はお電話にて承っております。" = reservations by phone. Booked tables are for a set course or à la carte, as stated.
- English menu: not stated. Payment: not stated. Diet notes: not stated.
- Closed days: "なし（不定休日あり）" = none (occasional irregular closures). Hours notice "当面の間 11:30～21:00 (L.O. 20:30)", but the notice is dated 2022/2023, so it is stale.
- Distinctive facts:
  - "角筈一丁目（現：新宿三丁目）の現在地に『焼き芋 船橋屋』として店を構えたのは明治１９年、１８８６年のことです。" = it opened on this spot in 1886, first as a roast sweet-potato shop.
  - "総席数 126席", "座席個室あり（4名～12名様）", "掘りごたつ個室（2名～4名様）", "終日全席禁煙" = 126 seats, private tatami rooms for 4 to 12, sunken-table rooms for 2 to 4, no smoking all day.
  - Counter and zashiki seating ("カウンター お座敷 宴会").
- Badge ideas: "Since 1886"; "Private rooms".
- Who it suits (ours): a classic sit-down tempura meal for families and small groups; travellers who want a private room.
- Tabelog: https://tabelog.com/tokyo/A1304/A130401/13012090/ (score: to check)

## 5. Suzuya, Shinjuku Honten (すずや 新宿本店), tonkatsu chazuke
- Official site: `https://www.toncya-suzuya.co.jp/` (shop `.../shop/shop_shinjuku.html`, story `.../toncya.html`). All 200.
- Address: "東京都新宿区歌舞伎町1-23-15 SUZUYAビル5階".
- Access: "歌舞伎町一番街入り口 看板横 / JR新宿駅東口 徒歩3分 / 西武新宿駅 徒歩1分" = beside the Kabukicho Ichibangai entrance sign; 3 minutes from JR Shinjuku East Exit; 1 minute from Seibu-Shinjuku Station.
- Food type: tonkatsu (its own dish: tonkatsu chazuke, tonkatsu finished in tea over rice).
- Band: **cheap–mid (to confirm)**. Band basis: set meals, but the menu prices are in images, not text, so confirm.
- Bookings: not stated. Phone listed.
- English menu: not stated. Payment: not stated. Diet notes: not stated.
- Hours as stated: "11:00-23:00 (L.O.22:30)", "無休" (open every day). 48 seats.
- Distinctive facts:
  - "1954年の創業" = founded in 1954.
  - The chazuke began as the cooks' staff meal: "冷えてしまったとんかつをなんとか暖かくして食べようとお茶をかけたのが始まり" = they poured tea over cold tonkatsu to warm it up.
  - "全ての定食・ランチのご飯、お味噌汁、キャベツ、お漬け物はお替りしていただけます。" = free refills of rice, miso soup, cabbage and pickles with every set meal.
  - The Shinjuku Honten reopened on 1 April 2016 after the building was rebuilt.
- Badge ideas: "Since 1954"; "Free refills".
- Who it suits (ours): a hearty, good-value meal on the Kabukicho side; curious eaters who want a dish found nowhere else.
- Tabelog: https://tabelog.com/tokyo/A1304/A130401/13193593/ (score: to check). The older page `.../13000117/` is marked as moved.

## 6. KATSU Puripo, inside PRETTY PORK FACTORY Shinjuku Honten (KATSUプリポー)
- Official site: `https://prettyporkfactory.com/` (pages `/shinjuku/`, `/access/`, `/faq/`). All 200.
- Address: "〒160-0021 東京都新宿区歌舞伎町1丁目10-3 G3ビル2階".
- Access: **not stated on its own site** (address and map only). See Flags.
- Food type: tonkatsu (premium-breed pork). The same shop also serves pork shabu and Japanese-style samgyeopsal as PRETTY PORK FACTORY.
- Band: **mid** (some cuts special). Band basis: on its own Shinjuku menu most tonkatsu sets fall in our mid band, and the rarest cuts go above it.
- Bookings: "新宿本店WEB予約" via TableCheck (`https://www.tablecheck.com/shops/shinjuku-pretty-pork-factory/reserve`) or "お電話でのご予約" by phone. FAQ: "予約サイトで予約できない日程に関しては各店舗に、お電話でお問い合わせください。" = for dates the booking site cannot take, phone the shop. A booking is cancelled after 20 minutes without contact.
- English menu: not stated. Payment: not stated. Diet notes: not stated.
- Distinctive facts:
  - "全国の銘柄豚を 150 種以上試食し、 12 ～ 13 種しか使わない" = they tasted over 150 named pork breeds from across Japan and use only 12 or 13.
  - "丁寧に 2 度揚げしたとんかつ" = tonkatsu fried twice.
  - The katsudon is "ランチのみ提供" (served at lunch only).
- Badge ideas: "Rare pork breeds"; "Book ahead".
- Who it suits (ours): tonkatsu lovers who want a special version and will book.
- Tabelog: https://tabelog.com/tokyo/A1304/A130401/13264309/ (score: to check)

## 7. Yakiniku USHIGORO, Shinjuku 3-chome (焼肉うしごろ 新宿三丁目店)
- Official site: `https://ushigoro.com/shop/shinjuku-3chome/` (group: Sangue, Inc.). 200. Menus as PDFs on the same site (food, lunch, drink, seasonal), 200.
- Address: "東京都新宿区新宿3-17-10 HULIC & New SHINJUKU 12階"; English: "12F HULIC & New SHINJUKU 3-17-10 Shinjuku Shinjuku-ku Tokyo".
- Access (its English): "4minutes' walk from JR Shinjuku Sta. East exit"; "1minutes' walk from Shinjuku-sanchome Sta. B7 exit"; Odakyu, Keio and Seibu-Shinjuku stations 6 minutes.
- Food type: yakiniku (wagyu).
- Band: **mid at lunch, special at dinner**. Band basis: its lunch set PDF is in our mid band, and its dinner courses are above it.
- Bookings: "オンライン予約" → `https://sangue.co.jp/reservation?brand=YU`; phone listed.
- English menu: its menu PDFs give English names beside the Japanese (e.g. "Thick-cut Beef Tongue").
- Payment: "VISA、Master、JCB、AMEX、Diners".
- Diet notes: not stated.
- Hours as stated: "年中無休"; Mon–Fri 17:00–23:30 (L.O. 22:30); Sat, Sun and holidays 11:30–23:30 (L.O. 22:30). So lunch is at weekends and on holidays only, as stated.
- Distinctive facts:
  - "73席（完全個室 2部屋 最大8名様）" = 73 seats, two fully private rooms for up to 8.
  - On the 12th floor (its address).
  - Lunch set names on its PDF: たべごろ TABEGORO, うしごろ USHIGORO, 厳選 GENSEN.
- Badge ideas: "Wagyu yakiniku"; "Cards accepted".
- Who it suits (ours): a celebration dinner or a weekend wagyu lunch; couples and small groups (private rooms).
- Tabelog: https://tabelog.com/tokyo/A1304/A130401/13258565/ (score: to check)

## 8. Ginza Kyubey, Keio Plaza Hotel branch (銀座 久兵衛 京王プラザホテル店)
- Official site: `https://www.kyubey.jp/shoplist/keiou/` (chain site; English `https://www.kyubey.jp/en/`). 200.
- Address: "〒160-8330 東京都新宿区西新宿2-2-1 本館7F" (Keio Plaza Hotel, main building, 7th floor).
- Access: "JR線「新宿駅」西口より徒歩5分 / 都営地下鉄大江戸線「都庁前駅」B1出口直ぐ" = 5 minutes from JR Shinjuku West Exit; right by Exit B1 of Tochomae Station.
- Food type: sushi (nigiri; sushi kaiseki).
- Band: **special**. Band basis: every lunch and dinner set on its own price list is above our mid line. The page says its prices include a 15% service charge and tax.
- Bookings: phone ("お電話で予約をする"), "一休レストランで予約をする" (Ikyu, `https://restaurant.ikyu.com/107957/`) and "オンライン予約".
- English menu: not stated (the site has an English version).
- Payment: not stated. Diet notes: not stated.
- Hours as stated: 11:30–14:30, 17:00–22:00; "年中無休".
- Distinctive facts:
  - Seating: "掘り炬燵カウンター 12席", "椅子席カウンター 7席", tables for 4 (2) and for 2 (2) = a 12-seat sunken counter, a 7-seat chair counter and four tables.
  - The chain marks "創業90周年" (90 years since founding) on its home page.
  - Lunch and dinner sets are named after pottery styles (織部, 唐津, 信楽, 備前, 魯山人 and others).
- Badge ideas: "Counter sushi"; "Famous Ginza name".
- Who it suits (ours): a once-in-a-trip sushi counter, near the west-side hotels.
- **Flag:** inside Keio Plaza Hotel (D91). See Flags.
- Tabelog: https://tabelog.com/tokyo/A1304/A130401/13000776/ (score: to check)

## 9. Shinjuku Kyo-kaiseki Kakiden (新宿 京懐石 柿傳)
- Official site: `https://www.kakiden.com/` (pages `access.html`, `about.html`, `menu.html`; English `english/index.html`, last updated 2008). All 200.
- Address: "東京都新宿区新宿 3-37-11 安与ビル6～9階" (floors 6 to 9).
- Access: "ＪＲ新宿駅 徒歩１分(中央東口)" = 1 minute from JR Shinjuku Station (Central East Exit).
- Food type: kaiseki (Kyoto-style tea kaiseki).
- Band: **special** (the lunch bento is at the top of our mid band). Band basis: its own menu page.
- Bookings: phone 03-3352-5121, or online via TableCheck (`https://www.tablecheck.com/shops/kakiden/reserve`). "個室は4日前までの事前予約にて承ります。" = private rooms need booking 4 days ahead. "当日のご予約も承っております。" = same-day bookings taken (the top course needs booking ahead). A cancellation fee policy is stated.
- English menu: not stated (the English site is from 2008).
- Payment: "VISA、MASTER、JCB、UC、DC、DinersClub、AMEX、J-DEBIT、ISETAN ICARD、Suica、PayPay、d払い".
- Diet notes: not stated.
- Hours as stated: lunch 11:00–16:00 (L.O. 14:00; 14:30 on weekends and holidays), dinner 17:00–22:00 (last entry 19:30, L.O. 20:00); Sunday evenings private rooms only, by booking. Closed "年末年始/夏期旧盆" (New Year and Obon). This winter: closed 27 Dec to 4 Jan; from 1/5 17:00 bookings only; normal from 1/6.
- Distinctive facts:
  - "店名の"柿傳"の文字は、ノーベル文学賞受賞作家・川端康成氏の直筆です。" = the name on the sign is in the hand of Nobel laureate Yasunari Kawabata.
  - "谷口吉郎博士の設計" = interiors designed by Yoshiro Taniguchi (who also designed for the Togu Palace and the State Guest House's Japanese rooms).
  - It began as a school for real tea-ceremony kaiseki under the guidance of the Omotesenke iemoto. It runs tea-ceremony and kaiseki manners classes, with a tea room on the 9th floor.
- Badge ideas: "1 min from the station"; "Tea-ceremony kaiseki".
- Who it suits (ours): a formal Japanese meal with history; a special lunch for travellers who will not do a long dinner; cards and Suica accepted.
- Tabelog: https://tabelog.com/tokyo/A1304/A130401/13000874/ (score: to check)

## 10. Daini Horaiya (第二宝来家), Omoide Yokocho
- Official site: `http://horaiya.com/2/` (pages `menu/`, `shopinfo/`, `inquiry/`). All 200. Also an entry on the alley's own site (Shinjuku Nishiguchi Shotengai Shinko Kumiai): `https://shinjuku-omoide.com/shop/horaiya2` (200; the entry says it is "2024年11月時点の情報").
- Address: "〒160-0023 東京都新宿区西新宿1-2-5".
- Access (own site, no minutes): from JR Shinjuku West Exit, with the west rotary in front of you, go right, turn right at the Palette Building (UNIQLO), turn left at the end into Omoide Yokocho, "駅方面から3件目" = the 3rd shop from the station end. From Seibu-Shinjuku (PePe exit): go under the big railway bridge and cross toward Shinjuku Station; "思い出横丁に入り、駅寄より3件目".
- Food type: izakaya: motsuyaki (grilled offal skewers), yakitori, stew.
- Band: **cheap**. Band basis: skewer and side-dish izakaya. The alley site's recommended dishes are each in our cheap band.
- Bookings: own form "ご予約は3日前までにお願いします。2日以内またお急ぎの場合はお電話にてご連絡下さい。" = book through the form at least 3 days ahead, or by phone if sooner. The booking is confirmed only by the shop's reply email.
- English menu: not stated (its site has an English language switch).
- Payment (alley site, not its own): "現金 / PayPay".
- Diet notes: not stated.
- Hours as stated: weekdays 15:30–24:00 (L.O. 23:30), Sat 14:30–23:00 (L.O. 22:30), Sun and holidays 13:00–22:00 (L.O. 21:00). Closed: "不定休 * 休日はホームページで確認" = irregular; see the calendar on the site.
- Distinctive facts:
  - "昭和22年から長年にわたって熟成された秘伝のタレ" = a secret sauce aged since 1947.
  - "東京芝浦にある食肉市場から、当日潰した肉を直送" = meat sent the same day from the Shibaura meat market, grilled over binchotan charcoal.
  - Alley site: "横丁最初のもつ焼屋" = the first motsuyaki shop in the alley.
- Badge ideas: "Omoide Yokocho"; "Since 1947".
- Who it suits (ours): travellers who want the old smoky-alley experience with a proper seat (the alley site says up to 50 people); adventurous eaters (offal sashimi).
- Tabelog: https://tabelog.com/tokyo/A1304/A130401/13023539/ (score: to check)

## 11. Shinjuku Nakamuraya Manna (新宿中村屋 Manna)
- Official site: `https://www.nakamuraya.co.jp/manna/` (company site). 200.
- Address: "東京都新宿区新宿三丁目26番13号 新宿中村屋ビル 地下2階" (B2F).
- Access: "[JR線をご利用の方] 新宿駅東口から 徒歩2分 / [東京メトロ丸ノ内線をご利用の方] 新宿駅 A6出入口直結" = 2 minutes from JR Shinjuku East Exit; directly linked to Exit A6 of the Marunouchi Line's Shinjuku Station.
- Food type: curry (Indian-style curry, Japanese-Western dishes).
- Band: **mid**. Band basis: its signature curries on its own menu sit just above our cheap line.
- Bookings: "ご予約はお受けしておりません。また、店頭では列にお並び頂いております。" = no reservations; queue at the door.
- English menu: not stated. Payment: not stated. Diet notes: not stated.
- Hours as stated: Mon–Sat 11:00–22:00 (L.O. 21:30), Sun and holidays 11:00–21:00 (L.O. 20:30); closed 1 January. 118 seats, "全席禁煙" (no smoking). Its page still carries older notices too, so check.
- Distinctive facts:
  - "中村屋純印度式カリー" described as "昭和2年発売のベストセラー" = its pure Indian-style curry, a bestseller since 1927.
  - Celebrates "6月12日 恋と革命のインドカリーの日" (12 June, "the day of Indian curry of love and revolution").
  - The same building has the Granna restaurant, the Bonna sweets shop and the Nakamuraya Salon Art Museum.
- Badge ideas: "Since 1927"; "No booking, short walk".
- Who it suits (ours): a reliable sit-down meal right by the East Exit for families and solo travellers; curry fans with a taste for history.
- Tabelog: https://tabelog.com/tokyo/A1304/A130401/13174647/ (score: to check)

## 12. Takano Fruit Parlour, Shinjuku Main Store (タカノフルーツパーラー 新宿本店)
- Official site: `https://takano.jp/parlour/shop/fruitsparlour/` (chain site; menu `https://takano.jp/parlour/menucat/parfait_dessert/`). 200.
- Address: "東京都新宿区新宿3-26-11 5F".
- Access: "JR新宿駅東口より徒歩1分" = 1 minute from JR Shinjuku East Exit.
- Food type: sweets (fruit parfaits, desserts; lunch and night menus too).
- Band: **cheap–mid**. Band basis: on its own parfait and dessert menu most items sit either side of our cheap line, and fruit courses go higher.
- Bookings: online through ebica (the top page's "本店フルーツパーラーご予約"). Its shop page says: "フルーツコースは…ご予約方法をwebのみ" = fruit courses are booked on the web only. It also says the phone is often hard to get through to.
- English menu: not stated (the site has an English language switch).
- Payment: not stated. Diet notes: not stated.
- Hours as stated: "当面の間" (for now) 11:00–20:00 (L.O. 19:30); "終日禁煙です" (no smoking all day).
- Distinctive facts:
  - "2026年、タカノフルーツパーラーは設立100周年" = 100 years of the parlour in 2026; Shinjuku Takano was founded in 1885.
  - Its dessert makers are called "クチュリエ" (couturiers), not pâtissiers.
  - The seasonal pear menu runs at the Shinjuku store only until 14 January 2027.
- Badge ideas: "100 years of parfaits"; "1 min from East Exit".
- Who it suits (ours): a dessert stop for families, couples and anyone who wants Japan's famous fruit.
- Tabelog: https://tabelog.com/tokyo/A1304/A130401/13004309/ (score: to check)

## 13. Tajimaya Coffee Shop, Main Store (但馬屋珈琲店 本店)
- Official site: `https://tajimaya-coffeeten.com/` (pages `/locations`, `/specialty`, `/history`). All 200.
- Address: "〒160-0023 東京都新宿区西新宿1-2-6".
- Access: "新宿駅西口より徒歩3分" = 3 minutes from Shinjuku Station West Exit.
- Food type: kissaten (traditional coffee house); light food and sweets.
- Band: **cheap**. Band basis: a coffee house. Its own menu page gives no figures, so confirm.
- Bookings: "予約不可" (no reservations).
- English menu: not stated; its menu page names each item in English as well.
- Payment: not stated. Diet notes: not stated (it offers decaf: "デカフェ・コロンビア").
- Smoking: "全席喫煙" = smoking allowed at all seats. See Flags.
- Hours as stated: 10:00–23:00 (L.O. 22:30); closed "元旦" (New Year's Day). "焙煎機設置" = it has its own roaster.
- Distinctive facts:
  - "昭和20年に東京 新宿で創業。…昭和39年に新宿西口『思い出横丁』にて純喫茶を開店。" = founded in Shinjuku in 1945; opened its coffee house in Omoide Yokocho in 1964.
  - "生豆を自家焙煎" and "ネルドリップ" = beans roasted in house, coffee made by flannel drip.
  - "世界各国から集められた高級カップの数々" = a collection of fine cups from around the world.
- Badge ideas: "Since 1964 in the alley"; "Flannel-drip coffee".
- Who it suits (ours): coffee lovers and fans of Showa-era interiors; not for anyone who minds smoke.
- Tabelog: https://tabelog.com/tokyo/A1304/A130401/13000747/ (score: to check)

## 14. AIN SOPH. Journey Shinjuku (アインソフ ジャーニー 新宿)
- Official site: `https://www.ain-soph.jp/journey-shinjuku` (chain site). 200.
- Address: "〒160-0022 東京都新宿区新宿 3丁目8-9 新宿QビルB1, 1F, 2F".
- Access: "東京メトロ新宿三丁目駅C5出口のすぐ前です。JR新宿駅からは徒歩7分です。" = right in front of Exit C5 of Shinjuku-sanchome Station; 7 minutes' walk from JR Shinjuku Station. For suitcases, buggies or limited mobility it suggests Exit C6 (with a lift): "C6出口のエレベーターを出て新宿御苑方向へ約30m" = about 30 m toward Shinjuku Gyoen from the C6 lift.
- Food type: vegan (cafe-restaurant: pancakes, gluten-free pasta, curry, burgers).
- Band: **mid**. Band basis: on its own menu the mains and pancakes sit just above our cheap line and the courses within mid.
- Bookings: "お席のご予約は下記のオンラインサイトでのみ承っております。" = seat bookings online only (TableCheck `https://www.tablecheck.com/shops/ain-soph-journey/reserve`); "ランチの当日予約は承っておりません" = no same-day lunch bookings. Parties of 8 or more book a party course online.
- English menu: not stated.
- Payment: "クレジットカードや電子マネーは使えますか？ はい、ご利用いただけます。" = credit cards and e-money accepted.
- Diet notes (its words): "全品100%植物性です。肉・魚・乳製品・卵は使用していません。" = everything is 100% plant-based; no meat, fish, dairy or eggs. Many dishes are gluten-free, marked 【GF】. Dishes marked 【素食】 can be made without garlic, onion or leeks (oriental vegan); ask when ordering. Allergies: "メニューにアレルギー表示をしておりますので、ご確認のうえ、ご自身でご判断ください。厨房ではコンタミネーション(混入)の可能性があり、アレルギー対応食品ではございません。" = allergens are marked on the menu, but there is a risk of cross-contamination and the food is not allergy-safe.
- Hours as stated: weekdays lunch 11:30–16:00 (L.O. 15:30), dinner 18:00–21:30 (L.O. 21:00); weekends and holidays lunch 11:30–17:00 (L.O. 16:00), dinner 18:00–21:30. Lunch is limited to 90 minutes.
- Distinctive facts:
  - "天上のヴィーガンパンケーキが生まれたお店" = birthplace of its "heavenly vegan pancake" (rice flour from Kyushu and coconut oil, fermented overnight; gluten-free).
  - Children welcome; a few steps at the entrance, and staff will help.
  - Tableware brought in from Morocco.
- Badge ideas: "100% vegan"; "Gluten-free options".
- Who it suits (ours): vegans, vegetarians and gluten-free travellers, families with buggies (lift exit given), anyone who wants a plant-based meal near Shinjuku Gyoen.
- Tabelog: https://tabelog.com/tokyo/A1304/A130401/13150005/ (score: to check)

---

## Dropped or held (own site read, but not a pick)

- **Tempura Shinjuku Tsunahachi**: `https://www.tunahachi.co.jp/store/1.html` (200). The main store (総本店, 3-31-8 Shinjuku, since 1924, "大正13年") closed on 31 May 2026 for rebuilding; "総本店 新装オープン：2028年秋（予定）" (reopening planned for autumn 2028). It moved to "総本店 別館" (annex) at 3-28-4 TRES SHINJUKU 6F/B1F from 23 June 2026 ("JR新宿駅東口改札 徒歩5分", "無休（年末年始を除く）", its own page links Tabelog for web booking). Held: the annex's own Tabelog page `https://tabelog.com/tokyo/A1304/A130401/13320520/` had a search hint of ~3.05 (new page, few reviews). Its English site still lists the old main-shop address. Revisit when the main store reopens.
- **Tonkatsu Katsukura, Shinjuku Takashimaya**: `https://www.katsukura.jp/shop/` (200) says "2026年9月1日(火) 〜 2027年3月中旬まで 店舗リニューアルに伴い…休業" = closed for renovation until mid-March 2027. Revisit then.
- **Oiwake Dango Honpo** (追分だんご本舗, wagashi; `https://oiwakedango.co.jp/`, 200): "JR新宿駅東口より徒歩約6分", tea room seats cannot be booked. A spare for sweets. The page is unclear whether the tea room is open (a COVID suspension line appears, apparently commented out), so confirm before use.
- **Ginza Torishige**: torishige.jp is the Ginza yakitori shop, not Shinjuku's Torishige (鳥茂, Yoyogi). Not used.
- **Konjiki Hototogisu**: konjikihototogisu.com redirects to konjikiramen.com, a Canadian ramen site that lists a Japan address. Not the Tokyo shop's own site. Not used.
- **menya-sho.com** is a Hakodate ramen shop, not Menya Sho in Nishi-Shinjuku. Not used.

## Could not read (exact errors, 18 Dec 2026)

- **SUSHI TOKYO TEN, Shinjuku NEWoMan** (`https://sushitokyo-ten.com/`, `https://www.sushitokyo-ten.com/`): curl `(35) Recv failure: Connection reset by peer`; WebFetch "HTTP 503 Service Unavailable". It would have been a mid-band sushi pick (its own site is named on its Ikyu listing). Retry from another network.
- **BERG** (Lumine EST B1 cafe, `https://www.berg.jp/`): HTTP 200, but the page is only a maintenance notice: "ただいまメンテナンス中です。" Retry later.
- **Shinjuku Saboten** (`https://www.saboten.co.jp/`): HTTP 403.
- **Donzoko** (`https://www.donzoko.co.jp/`, `https://donzoko.co.jp/`), **Menya Kaijin** (`https://www.kaijin.jp/`, a guessed domain), **Fuunji** (`https://www.fuunji.com/`, a guessed domain): no connection (curl 000). For Fuunji, curl's error said it could not "establish a secure connection".

## Strong names with no own website found (cannot be picks under the rules; for the owner)

Search results suggest these are well rated, but no restaurant-owned website turned up (only listings). Under rule 1 they could come in through an official Instagram, which we did not read.
- Fuunji (風雲児, tsukemen, Yoyogi 2-chome): Tabelog https://tabelog.com/tokyo/A1304/A130401/13044091/
- Tonkatsu Ohroji (王ろじ, since 1921, Shinjuku 3): Tabelog https://tabelog.com/tokyo/A1304/A130401/13000860/
- Kanae (鼎, izakaya, Shinjuku 3): Tabelog https://tabelog.com/tokyo/A1304/A130401/13000879/
- Sushi Kosuke (鮨 こう介, Nishi-Shinjuku 1): Tabelog https://tabelog.com/tokyo/A1304/A130401/13268697/
- Torihana (鳥はな, yakitori, Shinjuku 3), Torishige (鳥茂, Yoyogi, MICHELIN Bib Gourmand per search), Shinjuku Kappo Nakajima (割烹 中嶋, iwashi lunch): no Tabelog URL recorded.

## Gaps

- No halal pick. Halal ramen shops near Shinjuku-sanchome appeared only on listing sites; no own site was read.
- No soba pick (udon covers noodles). The MICHELIN Guide's Shinjuku-ku entries were all in Kagurazaka, Yotsuya or Takadanobaba, more than 10 minutes from Shinjuku Station, except Takumi Tatsuhiro (Shinjuku 1-chome, near Shinjuku-gyoemmae) and Girandole (Park Hyatt).
- Payment and English-menu lines are mostly "not stated": the own sites rarely say. Do not fill them from listing sites.

## Discovery sources (not fact sources)

MICHELIN Guide listing and detail pages (guide.michelin.com, Shinjuku-ku entries read for addresses); ordinary web search results (titles and URLs only; Tabelog URLs and the search tool's summary hints); the Omoide Yokocho association's site for its shop list.
