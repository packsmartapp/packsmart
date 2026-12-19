# PackSmart: file inventory

Generated 19 Dec 2026 by `tools/make_inventory.py` (re-run it after adding scripts, pages or docs).
Every file below is already saved in git (`packsmartapp/packsmart`, branch `main`); `git clone` is the full backup.
This page says what exists and where. It does not repeat file contents, because git always has the latest version.

## Where things live

| Place | What is there |
|---|---|
| This repo, `public/` | everything deployed to packsmartapp.com |
| This repo, `tools/` | Python generators and post-processors, plus `pocket_guides.json` |
| This repo, `api/` | Vercel serverless functions |
| This repo, `docs/` | product spec, decisions, backlog, this inventory |
| This repo, root | `CLAUDE.md` (loaded every Claude Code session), `BLOG_STYLE_GUIDE.md`, `vercel.json`, `package.json` |
| Claude Project "Packsmart" | about 170 dated build notes, fact sheets and link requests (`AFFILIATE_*`, `POCKET_*`, `*_BUILD_NOTES`, `*_FACTS`, `KLOOK_*`); not in the repo |
| Gitignored, not in this folder | `PROJECT_CONTEXT.md` (private context; only the Claude Project copy was found on 21 Nov, last written 10 Nov), `backlink-outreach/`, `pinterest-pins/` |

## Root files

- `BLOG_STYLE_GUIDE.md`
- `CLAUDE.md`
- `add-ga4-fix.sh`
- `add-ga4.sh`
- `add-schema.sh`
- `as_390.png`
- `dd.png`
- `package-lock.json`
- `package.json`
- `ph-blog_germany_travel_packing_guide_html.png`
- `ph-index_html.png`
- `sb_390.png`
- `ts_390.png`
- `vercel.json`
- `.gitignore`

## api/ (Vercel functions)

- `api/_about.js`
- `api/_ask_korea.js`
- `api/_ask_thailand.js`
- `api/_carryon.js`
- `api/_checklist.js`
- `api/_cruise.js`
- `api/_family.js`
- `api/_flight_routes.js`
- `api/_guide_mail.js`
- `api/_japan_kb.js`
- `api/_japan_lessons.js`
- `api/_japan_words.js`
- `api/_korea_kb.js`
- `api/_kr_budget.js`
- `api/_offers.js`
- `api/_packy_png.js`
- `api/_plan_dests.js`
- `api/_plan_mail.js`
- `api/_plan_sig.js`
- `api/_reply.js`
- `api/_roadtrip.js`
- `api/_sakura_mail.js`
- `api/_th_budget.js`
- `api/_thailand_kb.js`
- `api/_visa.js`
- `api/_visa_kr.js`
- `api/_visa_th.js`
- `api/_winter.js`
- `api/ask.js`
- `api/checklist-ics.js`
- `api/email-chat.js`
- `api/flight-price.js`
- `api/generate-plan.js`
- `api/inbound.js`
- `api/landed.js`
- `api/route-fares.js`
- `api/share-plan.js`
- `api/subscribe.js`
- `api/weather.js`

## docs/

- `docs/BACKLOG.md`
- `docs/DECISIONS.md`
- `docs/INVENTORY.md`
- `docs/PRD.md`
- `docs/RECHECK.md`

## tools/

Run order for a full rebuild of the Japan pages is in `CLAUDE.md` ("Generator scripts"). Regenerating a page wipes edits made by later post-processors.

| Script | What it does (first docstring line) |
|---|---|
| `w5_china_portugal_costa_rica.py` | Wave 2c: Airalo eSIM tiles on China, Portugal, Costa Rica; Radical Storage lines on Portugal and Costa Rica; |
| `w6_baku_mexico_sri_lanka.py` | Wave 2d: Airalo eSIM tiles on Baku, Mexico (guide + 7-day itinerary), Sri Lanka; Radical Storage lines on all of them; |
| `w7_sri_lanka_discovercars.py` | Sri Lanka: replace the Localrent car widget with the DiscoverCars search form (Colombo airport, CMB). |
| `w8_klook_browse.py` | w8: replace untracked generic Klook search links (aid=116473) with tracked |
| `w9_click_label_disclosure.py` | w9: (1) rename the click-tracker label 'tpwdg.com': 'Localrent' to 'Car_Rental_Widget' |
| `w10_about_partners.py` | w10: update the 'Trusted partners' pills on the About page. |
| `w11_car_image_usa.py` | w11: add the road-trip image to the USA DiscoverCars block (same layout as Germany/France/Italy/Japan/Spain). |
| `w12_usa_move_car_block.py` | w12: USA guide: move the DiscoverCars block up so it no longer sits directly in front of the Klook block. |
| `w13_car_images_australia_portugal.py` | w13: add the road-trip image to the Australia and Portugal DiscoverCars blocks (same layout as Germany/France/Italy/Japan/Spain). |
| `w14_car_images_nz_canada.py` | w14: add the road-trip image to the New Zealand and Canada EconomyBookings blocks (same layout as Germany/France/Italy/Japan/Spain). |
| `w15_car_images_greece_costa_rica.py` | w15: add the road-trip image to the Greece and Costa Rica DiscoverCars blocks (same layout as Germany/France/Italy/Japan/Spain). |
| `w16_car_images_uk_dubai.py` | w16: add the road-trip image to the UK and Dubai DiscoverCars blocks (same layout as Germany/France/Italy/Japan/Spain). |
| `w17_car_images_thailand.py` | w17: add the road-trip image to the Thailand guide and 7-day itinerary DiscoverCars blocks (same layout as Germany/France/Italy/Japan/Spain) |
| `w18_car_images_malaysia.py` | w18: add the road-trip image to the Malaysia DiscoverCars block (same layout as Germany/France/Italy/Japan/Spain). |
| `w19_car_images_south_korea_mexico.py` | w19: add the road-trip image to the South Korea guide, Mexico guide and Mexico 7-day itinerary DiscoverCars blocks (same layout as Germany/F |
| `w20_move_car_blocks.py` | w20: move the car-rental block so it never sits directly after another widget. |
| `w21_neutral_articles.py` | w21: make the non-India articles neutral (no 'from India' framing). |
| `w22_neutral_country_guides.py` | w22: make six country guides neutral (no 'from India' framing) and move them to neutral URLs. |
| `w23_neutral_stories_home_pricing.py` | w23: neutral web stories (Vietnam, Thailand, Sri Lanka, Malaysia, Bali), homepage guide cards, and Pricing. |
| `w24_mobile_safetywing_footer.py` | w24: mobile layout fixes found by measuring every page at 390px wide. |
| `w25_narita_airport_page.py` | w25: new page /blog/narita-airport-guide (neutral, plain-English airport guide, pilot page #1). |
| `w26_narita_links.py` | w26: more internal links to /blog/narita-airport-guide from the Japan articles. |
| `w27_travel_essentials_nav.py` | w27: new top menu + Travel Essentials hub page. |
| `w28_narita_card_image.py` | w28: Travel Essentials hub, Narita card: use a real Narita photo instead of the stand-in transfer image. |
| `w29_narita_card_badge.py` | w29: Travel Essentials hub, Narita card: a small "Download to your phone / Narita Pocket Guide / Works offline" |
| `w30_narita_card_strip.py` | w30 (v3): Travel Essentials hub, Narita card. A one-block mint strip, no icon: |
| `w31_haneda_airport_page.py` | w31: new page /blog/haneda-airport-guide + offline /haneda-pocket (neutral, plain-English airport guide, pilot page #2). |
| `w32_japan_sakura_block.py` | w32: add the Sakura Mobile travel SIM + pocket Wi-Fi block to the 3 Japan articles. |
| `w33_itinerary_klook_transport.py` | w33: add the Klook Narita train/bus ticket cards to the Japan 7-day itinerary (Day 1 arrival). |
| `w34_japan_shinkansen_box.py` | w34: add the Shinkansen box (picture, route, partner button) to the three Japan articles. |
| `w35_kansai_airport_page.py` | w35: new page /blog/kansai-airport-guide + offline /kix-pocket (neutral, plain-English airport guide, pilot page #3). |
| `w36_osaka_station_page.py` | w36: new page /blog/osaka-station-guide + offline /osaka-pocket (neutral, plain-English station guide for Shin-Osaka and Osaka/Umeda, pilot  |
| `w37_travel_essentials_cards.py` | w37: Travel Essentials hub: add the Kansai Airport (KIX) card to Airports and a new Stations section with the Osaka station card. |
| `w38_osaka_city_page.py` | w38: Osaka city guide (article only, no pocket guide). |
| `w39_kyoto_station_page.py` | w39: new page /blog/kyoto-station-guide + offline /kyoto-pocket (neutral, plain-English station guide for Kyoto Station, pilot page #6). |
| `w40_kyoto_station_card.py` | w40: Travel Essentials hub: add the Kyoto Station card to the Stations section (after the Osaka station card). |
| `w41_kyoto_city_page.py` | w41: Kyoto city guide (article only, no pocket guide). |
| `w42_tokyo_station_page.py` | w42: new page /blog/tokyo-station-guide + offline /tokyo-pocket (neutral, plain-English station guide for Tokyo Station, station pilot page  |
| `w43_tokyo_station_card.py` | w43: Travel Essentials hub: add the Tokyo Station card to the Stations section (after the Kyoto Station card). |
| `w44_pocket_install.py` | w44: easier install for every offline pocket guide (Haneda, Narita, KIX, Osaka, Kyoto, Tokyo). |
| `w45_pocket_crosslinks.py` | w45: cross-links between the offline pocket guides (Haneda, Narita, KIX, Osaka, Kyoto, Tokyo). |
| `w46_hub_and_desktop.py` | w46: (1) livelier "Offline pocket guides" block on the Travel Essentials hub, built from tools/pocket_guides.json; |
| `w47_hub_phone.py` | w47: "Your pocket guides" block on the Travel Essentials hub, version 3: white card, plain-English explanation of what a |
| `w48_japan_articles_block.py` | w48: "Pocket guides" journey-line card inside the Japan articles. |
| `w49_trip_picker.py` | w49: trip picker ("which guides do you need?") in the Japan articles. Replaces the w48 journey-line card. |
| `w50_safetywing_complete_box.py` | w50: add a short 'Nomad Insurance Complete' box INSIDE the SafetyWing Essential card, under the price widget (v2). |
| `w51_internal_links.py` | w51: internal links to four guides Google crawled but did not index (GSC "Crawled - currently not indexed", 20 Nov 2026): |
| `w52_internal_links_mexico_cruise.py` | w52: internal links to two more guides Google crawled but did not index (GSC "Crawled - currently not indexed", |
| `w53_city_pickups_cars.py` | w53: Welcome Pickups and DiscoverCars blocks for the Osaka and Kyoto city guides. |
| `w54_airport_review_fixes.py` | w54: fixes from the 20 Nov 2026 reviewer feedback on the airport guides. |
| `w55_pocket_whatsapp.py` | w55: a WhatsApp share button, always visible at the bottom right of every Pocket Guide. |
| `w56_pocket_review_fixes.py` | w56: fixes from the reviewer's Pocket Guide feedback (21 Nov 2026). |
| `w57_osaka_guide_rename.py` | w57: rename the "Osaka Station" Pocket Guide to "Shin-Osaka and Umeda" on pages that earlier scripts |
| `w58_shinjuku_station_page.py` | w58: new page /blog/shinjuku-station-guide + offline /shinjuku-pocket (neutral, plain-English station guide for Shinjuku Station). |
| `w59_shinjuku_station_card.py` | w59: Travel Essentials hub: add the airport- and station-guide cards that are not built by an earlier script, each |
| `w60_gyg_deep_links.py` | w60: GetYourGuide deep links (backlog B29, 23 Nov 2026). |
| `w61_b28_city_tours_pilot.py` | w61: backlog B28 pilot (23 Nov 2026): contextual offers instead of the generic grid, on the Italy, Spain and |
| `w62_fix_article_photos.py` | w62: fix article photos that do not show what they say, and move out-of-place cross-links (23 Nov 2026). |
| `w63_partner_link_labels.py` | w63: partner-link compliance on the articles (23 Nov 2026). |
| `w64_safetywing_everywhere.py` | w64: the SafetyWing travel medical insurance block on every article, and a check that keeps it there (23 Nov 2026). |
| `w65_no_partner_names_japan.py` | w65: no partner names in our own words on the Japan pages (D47, stage 2; 23 Nov 2026). |
| `w66_no_partner_names_articles.py` | w66: no partner names in our own words on the other articles and top-level pages (D47, stage 3; 23 Nov 2026). |
| `w67_disclosure_partners.py` | w67: keep the Affiliate Disclosure page and the About page's partner pills in step with the partners we link to |
| `w68_ueno_station_page.py` | w68: new page /blog/ueno-station-guide + offline /ueno-pocket (neutral, plain-English station guide for Ueno Station). |
| `w69_read_times.py` | w69: honest read times (24 Nov 2026, owner's request). |
| `w70_new_chitose_airport_page.py` | w70: new page /blog/new-chitose-airport-guide + offline /new-chitose-pocket (neutral, plain-English airport guide for |
| `w71_sapporo_station_page.py` | w71: new page /blog/sapporo-station-guide + offline /sapporo-pocket (neutral, plain-English station guide for JR Sapporo |
| `w72_partner_link_rel.py` | w72: partner links tell the partner where the click came from (24 Nov 2026, D54). |
| `w73_japan_hub.py` | w73: the Japan hub page /japan, and a "Welcome to Japan" banner on /blog when the Japan chip is picked (24 Nov 2026). |
| `w74_japan_ask_kb.py` | w74: the knowledge for "Ask about Japan" (/api/ask), built from the official-source research notes (24 Nov 2026). |
| `w75_packy_rollout.py` | w75: Packy, the pop-up travel helper, on the pages where its knowledge is solid (24 Nov 2026, D56). |
| `w76_focused_menu.py` | w76: the focused top menu on every page (25 Nov 2026, B57). |
| `w77_japan_guide_band.py` | w77: a light Japan band at the top of the Japan station, airport and city guides, and the three general Japan articles |
| `w78_pickups_button.py` | w78: the airport-transfer box's Continue button in our own button style, on every page that has the box (25 Nov 2026). |
| `w79_hub_card.py` | w79: a "Japan hub" card near the end of the 15 Japan pages, so readers find the /japan hub (25 Nov 2026). |
| `w81_fuku_phrasebook.py` | w81: Fuku's Phrasebook (27 Nov 2026), the one interactive home for Fuku's Japanese: /japan-phrasebook. |
| `w82_esim_compare_links.py` | w82: a "Compare travel eSIMs" line in every eSIM block (27 Nov 2026, owner: readers could not find the eSIM comparison). |
| `w83_pocket_share_tags.py` | w83: share tags (Open Graph and Twitter) on every Pocket Guide (27 Nov 2026, a tester: /sapporo-pocket had none). |
| `w84_japan_2027_facts.py` | w84: the departure tax and cherry blossoms 2027 on the three general Japan articles (27 Nov 2026, a tester). |
| `w85_share_rows.py` | w85: a "Share this" row on the Japan hub and Travel Essentials (the Phrasebook has its own ❤️ button since 27 Nov) (27 Nov 2026, a tester: n |
| `w86_japan_budget.py` | w86: Japan trip budget calculator, /japan-budget (27 Nov 2026; launched the same day). |
| `w87_budget_banner_articles.py` | w87: the trip cost calculator banner ("What will your Japan trip cost?", the train ticket from the Japan hub) on the |
| `w88_safetywing_reward_code.py` | w88: SafetyWing's Audience Reward Code in the SafetyWing box on every page that has it (29 Nov 2026, owner). |
| `w89_safetywing_campaign_links.py` | w89: SafetyWing's unique campaign links on the articles chosen for SafetyWing's growth bonus (29 Nov 2026, owner). |
| `w90_safetywing_japan_article.py` | w90: "Travel Medical Insurance for Japan: SafetyWing Essential Explained" (29 Nov 2026, owner), a dedicated SafetyWing |
| `w91_attraction_photos.py` | w91: the owner's own October 2026 photos on the Japan attraction tiles (29 Nov 2026, owner: the ticket seller has not |
| `w92_budget_float.py` | w92: a floating "My Japan trip planner" bar, styled as the banner's ticket, for the trip cost calculator (29 Nov 2026, owner: the calculator |
| `w93_pocket_skin.py` | w93: the Pocket Guides in the trip planner's look (owner, 29 Nov 2026: "the planner design has gone to another level; |
| `w94_miyajima_page.py` | w94: new page /blog/hiroshima-to-miyajima + offline /miyajima-pocket (30 Nov 2026). The first guide beyond the Golden |
| `w95_hiroshima_station_page.py` | Changed 1 Dec 2026 (owner): the tours and tickets box, its "Popular" row and its widget script are gone from this page; |
| `w96_osaka_to_hiroshima_page.py` | Changed 1 Dec 2026 (owner): the tours and tickets box, its "Popular" row and its widget script are gone from this page; |
| `w97_no_outbound_links.py` | w97: no outbound links except our affiliate partners (owner decision, 30 Nov 2026, D59). |
| `w98_hakata_station_page.py` | w98: new page /blog/hakata-station-guide + offline /hakata-pocket (30 Nov 2026). The third guide beyond the Golden |
| `w99_osaka_to_fukuoka_page.py` | Changed 1 Dec 2026 (owner): a "Starting in Osaka? Food tours" photo box after the tours box (tools/arigato_row.py box(), placement arigato-o |
| `w100_beppu_hells_page.py` | w100: new page /blog/beppu-hells (30 Nov 2026). An article for the searches "beppu hells" and "fukuoka to beppu" |
| `w101_nagasaki_day_trip_page.py` | w101: new page /blog/nagasaki-day-trip (30 Nov 2026). An article for the searches "nagasaki day trip", "fukuoka to |
| `w102_hiroshima_peace_park_page.py` | Changed 1 Dec 2026 (owner): the tours and tickets box, its "Popular" row and its widget script are gone from this page; |
| `w103_fukuoka_yatai_page.py` | w103: new page /blog/fukuoka-yatai (30 Nov 2026). An article for the search "fukuoka yatai" (owner's Keyword Planner |
| `w104_gyg_placement_test.py` | w104: a placement test for the tours and tickets links on three Japan pages (owner, 30 Nov 2026: do links and boxes |
| `w105_arigato_food_tours.py` | w105: food and drink tour links on seven Golden Route pages (owner, 30 Nov 2026: the Arigato tours, which tools/ |
| `w106_insurance_line.py` | w106: one quiet travel medical insurance line, high up on the Japan 7-day itinerary (owner, 1 Dec 2026). |
| `w107_golden_gai_page.py` | w107: new page /blog/golden-gai-omoide-yokocho (1 Dec 2026). An article for the searches "golden gai" and "omoide |
| `w108_cost_of_living_page.py` | w108: new page /blog/cost-of-living-japan (1 Dec 2026). An article for the search "cost of living in Japan" (owner's |
| `w109_kanazawa_station_page.py` | w109: new page /blog/kanazawa-station-guide + offline /kanazawa-pocket (1 Dec 2026). Kanazawa Station, on the Hokuriku |
| `w110_shirakawago_page.py` | w110: new page /blog/shirakawa-go (1 Dec 2026). Visiting Shirakawa-go (Ogimachi, Shirakawa Village, Gifu), the |
| `w111_takayama_station_page.py` | w111: new page /blog/takayama-station-guide + offline /takayama-pocket (1 Dec 2026). Takayama Station (JR Central, the |
| `w112_hakuba_page.py` | w112: new page /blog/hakuba (1 Dec 2026). Hakuba in winter 2026/27, for a ski or snow trip: getting there from Tokyo |
| `w113_dazaifu_page.py` | w113: new page /blog/dazaifu (1 Dec 2026). A day trip to Dazaifu from Fukuoka, for winter 2026/27: the Nishitetsu |
| `w114_kumamoto_page.py` | w114: new page /blog/kumamoto (2 Dec 2026). A day trip to Kumamoto from Fukuoka: the Kyushu Shinkansen from Hakata (the |
| `w115_etiquette_page.py` | w115: new page /blog/japan-etiquette (2 Dec 2026). Japanese etiquette for visitors: the manners that matter on a first |
| `w116_food_sections.py` | w116: "What to eat in Osaka" and "What to eat in Kyoto" (2 Dec 2026). Rewrites the short "What to eat" section that |
| `w117_travel_essentials_safetywing.py` | w117: a SafetyWing card on Travel Essentials (owner, 2 Dec 2026). SafetyWing's ambassador manager suggested a resources |
| `w118_tour_rows.py` | w118: one quiet row of tour searches on the Osaka and Kyoto travel guides (2 Dec 2026, owner: from GetYourGuide's |
| `w119_kofi_support.py` | w119: a quiet "Buy Packy a coffee" line, our own Ko-fi page (owner, 2 Dec 2026, D61). |
| `w120_hanami_tours.py` | w120: cherry blossom (hanami) tours for spring 2027 (owner, 2 Dec 2026). A seasonal row of the food tour partner's |
| `w121_tp_subids.py` | w121: a Travelpayouts Sub ID on every short link, one per page (owner, 2 Dec 2026). Travelpayouts writes a Sub ID into |
| `w122_mt_fuji_page.py` | w122: new page /blog/mt-fuji-day-trip (2 Dec 2026). Mt Fuji day trips from Tokyo: Fuji-Q Highland, Lake Kawaguchi, |
| `w123_nagoya_station_page.py` | w123: new page /blog/nagoya-station-guide + offline /nagoya-pocket (2 Dec 2026). Nagoya Station (JR Central, the Tokaido |
| `w124_winter_tour_rows.py` | w124: winter tour searches (owner, 2 Dec 2026, after the tours partner's advice that the Sapporo Snow Festival and |
| `w125_car_rental_boxes.py` | w125: the car rental box on 11 newer Japan pages that had none (owner, 2 Dec 2026, after an audit: only Mt Fuji and |
| `w126_more_transfer_boxes.py` | w126: airport transfer boxes on six more Japan pages (owner, 2 Dec 2026, after the audit: "also taxi wherever missing"; |
| `w127_nagoya_section_rows.py` | w127: tours at the end of three sights sections of the Nagoya Station guide (owner, 2 Dec 2026: "don't we have |
| `w128_social_links.py` | w128: PackSmart's own social profiles across the site (owner, 2 Dec 2026: "Here are my social links, applicable |
| `w129_pocket_guides_page.py` | w129: the /pocket-guides page, every Pocket Guide in one list (owner, 2 Dec 2026: the hub's "See all 16 pocket guides" |
| `w130_fukui_dinosaur_page.py` | w130: new page /blog/fukui-dinosaur-museum (2 Dec 2026). The Fukui Prefectural Dinosaur Museum as a day trip from |
| `w131_alpine_route_page.py` | w131: new page /blog/tateyama-kurobe-alpine-route (3 Dec 2026). The Tateyama Kurobe Alpine Route for the 2027 season: |
| `w132_safetywing_kit_wording.py` | w132: SafetyWing's own product wording, from its ambassador kit, in our SafetyWing boxes (owner, 3 Dec 2026, after the |
| `w133_privacy_ads_line.py` | w133: one paragraph in the privacy policy about visits from Google ads (owner, 3 Dec 2026, before the Google Search ad |
| `w134_japan_quiz.py` | w134: /japan-quiz, the answer page for the one-question quizzes in our emails (owner, 3 Dec 2026: "push the engagement |
| `w135_travel_checklist.py` | w135: the travel checklist with dates, on /blog/international-travel-checklist (owner, 3 Dec 2026; Japan first). |
| `w136_winter_list.py` | w136: the winter packing list that fits the trip, on /blog/winter-travel-packing-list (owner, 4 Dec 2026). |
| `w137_favicon_v2.py` | w137: the site icon (Packy) under new file names on every page (4 Dec 2026). |
| `w138_shibuya_station_page.py` | w138: new page /blog/shibuya-station-guide + offline /shibuya-pocket (4 Dec 2026, backlog B110). Shibuya Station: JR (the |
| `w139_nara_day_trip_page.py` | w139: new page /blog/nara-day-trip (4 Dec 2026, backlog B110 step 2). Nara as a day trip from Kyoto or Osaka, for the |
| `w140_hakone_day_trip_page.py` | w140: new page /blog/hakone-day-trip (4 Dec 2026, backlog B110 step 3). Hakone as a day trip from Tokyo, for the search |
| `w141_japan_10_14_day_itinerary_page.py` | w141: new page /blog/japan-itinerary-10-14-days (4 Dec 2026, backlog B110 step 4). A Japan itinerary for 10 days and for |
| `w142_save_first_guide.py` | w142: one main button, "Save your first Pocket Guide in 10 seconds" (owner, 4 Dec 2026, from tester feedback: |
| `w143_pocket_email.py` | w143: "Email me this guide" on the Pocket Guides (owner, 4 Dec 2026, from tester feedback: capture the email at the moment |
| `w144_jigokudani_page.py` | w144: new page /blog/jigokudani-snow-monkey-park (5 Dec 2026, owner's go-ahead after the Keyword Planner data: "jigokudani |
| `w145_ginzan_page.py` | w145: new page /blog/ginzan-onsen-winter (5 Dec 2026, owner's go-ahead: "start with Ginzan", the next snowy onsen after |
| `w146_kusatsu_page.py` | w146: new page /blog/kusatsu-onsen (5 Dec 2026, owner's go-ahead: "start with Kusatsu", the next snowy onsen after Ginzan). |
| `w147_onsen_hub_page.py` | w147: new page /blog/japan-onsen-guide (5 Dec 2026, owner's go-ahead: "start with the onsen hub"). A hub for onsen in Japan |
| `w148_kinosaki_page.py` | w148: new page /blog/kinosaki-onsen (5 Dec 2026, owner's go-ahead: "start with Kinosaki", the next onsen town after the onsen |
| `w149_arima_page.py` | w149: new page /blog/arima-onsen (5 Dec 2026, owner's go-ahead: "start with Arima", the next onsen town after Kinosaki). |
| `w150_matsumoto_page.py` | w150: new page /blog/matsumoto-castle (5 Dec 2026, owner's go-ahead: "yes, start with Matsumoto", the next place after the |
| `w151_kamakura_page.py` | w151: new page /blog/kamakura-day-trip (5 Dec 2026, owner's go-ahead: "yes, start with Kamakura", the next place after |
| `w152_nikko_page.py` | w152: new page /blog/nikko-day-trip (5 Dec 2026, owner's go-ahead: "yes, start with Nikko", the next place after |
| `w153_kamikochi_page.py` | w153: new page /blog/kamikochi-spring (5 Dec 2026, owner's go-ahead: "yes, start with Kamikochi", the next place after |
| `w154_snow_festival_page.py` | w154: new page /blog/sapporo-snow-festival (5 Dec 2026, owner's go-ahead: "yes, start with the Snow Festival", the next |
| `w155_himeji_page.py` | w155: new page /blog/himeji-castle-day-trip (5 Dec 2026, owner's go-ahead: "yes, start with Himeji", the next page |
| `w156_cherry_blossoms_page.py` | w156: new page /blog/japan-cherry-blossoms-2027 (5 Dec 2026, owner's go-ahead: "yes, start with the cherry blossoms |
| `w157_fushimi_arashiyama_page.py` | w157: new page /blog/fushimi-inari-arashiyama (5 Dec 2026, owner's go-ahead: "yes, start with Fushimi Inari and |
| `w158_asakusa_page.py` | w158: new page /blog/asakusa-senso-ji (5 Dec 2026, owner's go-ahead: "yes, start with Asakusa and Senso-ji"). Tokyo's |
| `w159_otaru_page.py` | w159: new page /blog/otaru-day-trip (5 Dec 2026, owner's go-ahead: "yes, start with Otaru from Sapporo"). The port |
| `w160_hakodate_page.py` | w160: new page /blog/hakodate-guide (5 Dec 2026, owner's go-ahead: "yes, start with Hakodate"). Hakodate this winter |
| `w161_okinawa_page.py` | w161: new page /blog/okinawa-guide (5 Dec 2026, owner's go-ahead: "yes, start with Okinawa"). Okinawa's main island this |
| `w162_visa_check.py` | w162: the Japan visa check, passport first (6 Dec 2026, B112 step 3, D66). A reader picks their passport and the country |
| `w163_packy_replies.py` | w163: the privacy policy paragraph for Packy's answers to email replies (B105, D71, 6 Dec 2026). |
| `w164_japan_visa_page.py` | w164: new page /blog/do-i-need-a-visa-for-japan (7 Dec 2026, B122, owner: "If you think it makes sense, do it", after |
| `w165_visa_page_links.py` | w165: links into /blog/do-i-need-a-visa-for-japan from the pages that mention the visa (7 Dec 2026, B122 follow-up, |
| `w166_ad_campaign_tags.py` | w166: SafetyWing campaign tags for visitors from our ads (7 Dec 2026, B125). |
| `w167_sakura_tracker_article.py` | w167: the bloom tracker on the cherry blossom article (owner, 8 Dec 2026). The Japan hub's "Cherry blossoms 2027" |
| `w168_tour_packages.py` | w168: one guided multi-day tour line on the Japan pages where people plan a whole trip (owner, 9 Dec 2026, D80). |
| `w169_gyg_compact.py` | w169: the tours widget boxes, compact on wide screens and with one links row (owner, 9 Dec 2026: "this part looks loose, |
| `w170_tour_packages_world.py` | w170: one guided multi-day tour line on the country guides and itineraries outside Japan (owner, 9 Dec 2026, D80, B138). |
| `w171_country_tile_images.py` | w171: images on the day-trip tiles of the country guides (9 Dec 2026, owner: "this is looking so bad", B140). |
| `w172_country_look.py` | w172: a fresher look for the country guides, piloted on Portugal (9 Dec 2026, owner: "with Japan mostly done ... amp up |
| `w173_japan_tile_icons.py` | w173: drawn icons on the "What do you need first?" tiles of the Japan articles (9 Dec 2026, owner: "these icons look |
| `w174_table_scroll.py` | w174: tables swipe sideways on phones (10 Dec 2026, owner: "some places the tables is not swipe-able"). |
| `w175_commons_photos.py` | w175: replacement photos from Wikimedia Commons (B35, step 2 of the 23 Nov 2026 photo fix). |
| `w175_meta_pixel.py` | w175: the Meta pixel on the site's pages, for measuring and retargeting our Facebook and Instagram ads (11 Dec 2026, owner: |
| `w176_sakura_email.py` | w176: "Email me the bloom table" on the cherry blossom article (11 Dec 2026, B178, owner: "I need leads"; the Meta and |
| `w177_landed_signal.py` | w177: the "landed" signal on our ad landing pages (11 Dec 2026, B179, owner: "yes, build the landed signal"). |
| `w178_404_page.py` | w178: build public/404.html, our "page not found" page, with the site's own top menu and footer (11 Dec 2026, B184). |
| `w179_placement_script.py` | w179: the GA4 placement script on every article with partner blocks (11 Dec 2026, B185, owner: "add the script"). |
| `w180_home_map.py` | w180: the home page's world map (11 Dec 2026, owner: "an interactive world map, with nodes for the locations we cover |
| `w181_travel_quiz.py` | w181: /travel-quiz, the answer page for the one-question quiz in the trip planner's reminder emails (B186, 11 Dec 2026, |
| `w187_tours_page.py` | w187: build public/tours.html, "Guided tour packages", our own page of guided multi-day tours (12 Dec 2026, B202). |
| `w188_tour_facts.py` | w188: read the multi-day tour partner's destination pages for /tours and save two facts per card (12 Dec 2026, B207). |
| `w189_activities_page.py` | w189: build public/activities.html, "Tours and activities", our own page of day trips, tours and tickets by place |
| `w190_flights_page.py` | w190: build public/flights.html, "Flights", in the look of /tours and /activities (12 Dec 2026, B227, owner: "flights |
| `w191_hotels_page.py` | w191: build public/hotels.html, "Hotels by city", our own page of hotel searches by place (12 Dec 2026, B229, owner: |
| `w192_footer_hotels.py` | w192: the footer's "Flights & Hotels" link becomes two links, "Flights" (/flights) and "Hotels" (/hotels), on every |
| `w193_inside_look.py` | w193: the home page's look on /blog and /travel-essentials (13 Dec 2026, B260, owner: "inside pages ... look has to |
| `w194_how_we_check.py` | w194: "How we check facts" (/how-we-check) and a trust strip on the home page and the Japan hub (13 Dec 2026, B273). |
| `w195_how_we_check_links.py` | w195: links to "How we check facts" (/how-we-check) in the site footer and on About. |
| `w196_short_titles.py` | w196: shorter <title> tags (B279, 13 Dec 2026). |
| `w197_pocket_h1.py` | w197: an H1 for each Pocket Guide (B279, 13 Dec 2026). |
| `w198_picture_alts.py` | w198: real alt text for our drawn pictures (B279, 13 Dec 2026). |
| `w199_llms_txt.py` | w199: /llms.txt, a plain map of the site for AI tools (B280, 13 Dec 2026). |
| `w200_ga_live_only.py` | w200: GA4 counts only the live site (14 Dec 2026, B296). |
| `w201_carry_on_tool.py` | w201: the airline cabin-bag check and a tick-off list on /blog/carry-on-packing-list (14 Dec 2026, B299, owner: "yes"). |
| `w202_road_trip_list.py` | w202: the road trip packing list as a list you tick, print and email, on /blog/road-trip-packing-checklist |
| `w203_cruise_list.py` | w203: the cruise packing list as a list you tick, print and email, on /blog/ship-cruise-travel-tips |
| `w204_thailand_ask_kb.py` | w204: the knowledge for Packy in Thailand (/api/ask with country "thailand"), built from the official-source research |
| `w205_thailand_hub.py` | w205: build public/thailand.html, the Thailand travel hub (16 Dec 2026, B304). |
| `w206_thailand_budget.py` | w206: build public/thailand-budget.html, the Thailand trip cost calculator (16 Dec 2026, B304). |
| `w207_bkk_pocket.py` | w207: the Suvarnabhumi Airport (BKK) Pocket Guide, /bkk-pocket (16 Dec 2026, B307, owner: "Next big thing is the Pocket |
| `w208_dmk_pocket.py` | w208: the Don Mueang Airport (DMK) Pocket Guide, /dmk-pocket (16 Dec 2026, B308, owner: "Let's do", after the |
| `w209_thai_pocket_links.py` | w209: the Bangkok airport Pocket Guides and the Thailand trip planner ticket on the two Thailand articles |
| `w210_thai_pocket_support.py` | w210: the Ko-fi line and "Follow PackSmart" on the two Bangkok airport Pocket Guides (16 Dec 2026, B313). |
| `w211_thailand_visa_page.py` | w211: the page /thailand-visa, "Do I need a visa for Thailand?" (16 Dec 2026, B316, owner: "Do 1 and 2"). |
| `w212_thailand_essentials.py` | w212: a Thailand card on Travel Essentials (16 Dec 2026, B326, owner: "Do both", the Thailand audit: Travel Essentials |
| `w213_thailand_hub_links.py` | w213: links into the /thailand hub (16 Dec 2026, B328, owner: "Do all four", the Thailand audit). |
| `w214_hkt_pocket.py` | w214: the Phuket Airport (HKT) Pocket Guide, /hkt-pocket (16 Dec 2026, B330, owner: "some airport pocket guides are |
| `w215_cnx_pocket.py` | w215: the Chiang Mai Airport (CNX) Pocket Guide, /cnx-pocket (16 Dec 2026, B329, owner: "some airport pocket guides |
| `w216_thailand_safetywing.py` | w216: the SafetyWing travel medical insurance box, with the PACKSMART26 reward code, on the three Thailand pages |
| `w217_korea_ask_kb.py` | w217: the knowledge for Packy in South Korea (/api/ask with country "korea"), built from the official-source research |
| `w218_korea_hub.py` | w218: build public/south-korea.html, the South Korea travel hub (17 Dec 2026, B341). |
| `w219_korea_hub_links.py` | w219: links into the /south-korea hub (17 Dec 2026, B342, owner: "Add Korea hub links"), like w213 for Thailand. |
| `w220_korea_safetywing.py` | w220: the SafetyWing travel medical insurance box, with the PACKSMART26 reward code, on the South Korea hub |
| `w221_korea_budget.py` | w221: build public/south-korea-budget.html, the South Korea trip cost calculator (17 Dec 2026, B347). |
| `w222_tokyo_stays.py` | w222: /where-to-stay-in-tokyo, "Where to stay in Tokyo, area by area" (17 Dec 2026, B349, owner: "start the Shinjuku |
| `w223_stays_links.py` | w223: banners into our where-to-stay pages (17 Dec 2026; B360 lines, B361 banners, owner: "most readers will definitely |
| `w224_where_to_eat.py` | w224: /where-to-eat-in-tokyo and /where-to-eat-in-hakuba, "Where to eat, area by area" (18 Dec 2026, B368, D93, |
| `w225_eats_links.py` | w225: a "where to eat" line under the stays banner on three Japan articles (18 Dec 2026, B370, owner: "Add the links"). |
| `w226_japan_way_back.py` | w226: a way back to the Japan hub from every Japan page (B379, 18 Dec 2026). |
| `w227_family_list.py` | w227: the family packing list as a list you tick, print and email, on /blog/family-summer-vacation-packing-list |
| `w228_list_partner_lines.py` | w228: partner offers we can measure on the evergreen packing lists (B388, 18 Dec 2026, from the GA4 review). |
| `w229_thailand_tdac_page.py` | w229: the page /thailand-arrival-card, "Thailand Digital Arrival Card (TDAC): how to fill it in" (18 Dec 2026, B389). |
| `w230_visit_japan_web_page.py` | w230: new page /blog/visit-japan-web-guide, "Visit Japan Web: How to Use It, Step by Step" (18 Dec 2026, B390, |
| `w231_korea_arrival_page.py` | w231: the page /south-korea-k-eta-arrival-card, "South Korea K-ETA and arrival card: which you need, and how" (19 Dec 2026, B391). |
| `w232_japan_tax_refund_page.py` | w232: new page /blog/japan-tax-refund-guide, "Japan Tax Refund at the Airport: The 2026 System, Step by Step" |
| `w233_accuracy_fixes.py` | w233: accuracy fixes on hand-made pages from the two site reviews of 19 Dec 2026 (B396). Each fix is an exact text |
| `w234_diwali_2027.py` | w234: the Diwali article refreshed for 2027 (B397, owner: "Refresh for 2027", 19 Dec 2026). One-off: it turns |
| `w235_summer_2027.py` | w235: the summer-destinations article refreshed for 2027 (B397, owner: "Refresh for 2027", 19 Dec 2026). One-off: |
| `w236_move_2027_slugs.py` | w236: moves the links to the two refreshed 2027 articles (B397, 19 Dec 2026), after w234 and w235: |
| `w237_pocket_desktop_qr.py` | w237: a "Take it to your phone" QR card beside every Pocket Guide on a computer (B398, 19 Dec 2026, from the outside |
| `w238_essentials_compact.py` | w238: Travel Essentials as compact rows (B399, 19 Dec 2026, from the outside site review: "a long, repetitive list |
| `w239_site_consistency.py` | w239: site-wide consistency fixes from the outside site review (B400, 19 Dec 2026). |
| `w240_heading_levels.py` | w240: no skipped heading levels (B401, 19 Dec 2026, from the outside site review). |
| `w241_share_images.py` | w241: a share image for each page (B401, 19 Dec 2026, from the outside site review). |
| `w242_one_text_font.py` | w242: one text font. Plus Jakarta Sans leaves the site; DM Sans takes its place. |
| `w243_privacy_email_list.py` | w243: the privacy policy's "Emails from Packy" paragraph as a short list (B403, 19 Dec 2026). |
| `arigato_row.py` | The Hiroshima food and sake tours row (owner, 30 Nov 2026): a direct partner the owner joined (Arigato Travel, tracked |
| `budget_banner.py` | budget_banner: the "What will your Japan trip cost?" banner for the trip cost calculator (/japan-budget), shaped like a |
| `budget_banner_kr.py` | budget_banner_kr: the "What will your South Korea trip cost?" banner for /south-korea (w218), linking the trip cost |
| `budget_banner_th.py` | budget_banner_th: the "What will your Thailand trip cost?" banner for /thailand (w205), linking the trip cost |
| `check_jsonld.py` | check_jsonld: every JSON-LD block on the site parses and has no field twice in one object (14 Dec 2026, B297). |
| `country_backdrops.py` | Wide-screen backdrops for the country guides (9 Dec 2026, owner: "each country should have a look and |
| `hero_scene.py` | Drawn Japan hero scene for articles without a photo (owner, 30 Nov 2026: the plain navy title-card heroes looked bare |
| `home_plan_view.py` | The home page's trip planner in the new look (11 Dec 2026, owner: "looking dated, and pushing the bottom content |
| `indexnow.py` | Tell Bing (and the other IndexNow search engines) which pages changed, 13 Dec 2026 (B271). |
| `korea_hero.py` | korea_hero: the "Welcome to South Korea" hero of /south-korea (w218), 17 Dec 2026. |
| `korea_page.py` | korea_page: the shared frame of the South Korea hub (/south-korea from w218), 17 Dec 2026; a copy of thailand_page. |
| `korea_prices.py` | The South Korea trip cost calculator's prices (w221, 17 Dec 2026, B347). |
| `korea_tips_emails.py` | The "South Korea · trip tips" sequence in MailerLite (17 Dec 2026, B346): three emails to readers who said "Yes please" to |
| `korea_visa_block.py` | The South Korea visa check block for /south-korea (17 Dec 2026, B344), used by w218. Data from api/_visa_kr.js (rules |
| `make_inventory.py` | make_inventory: regenerate docs/INVENTORY.md from the repo (what exists, where, and what each script does). |
| `recheck_calendar.py` | Re-check calendar for facts that expire (owner, 6 Dec 2026). |
| `sakura_reports.py` | sakura_reports.py: the 2027 cherry blossom reports for the hub's tracker (owner, 7 Dec 2026). Reads JMA's two live |
| `sakura_tracker.py` | sakura_tracker.py: the cherry blossom bloom tracker, once shared by the Japan hub (w73; off the hub since B371, 18 Dec 2026) and the cherry |
| `selfie_cards.py` | Selfie postcards and hero-sky life for the /tours look (12 Dec 2026, owner: "in these 3 photos, maybe you can have |
| `stay_eat_tabs.py` | Stay and Eat tabs at the top of a place's two pages (B373, 18 Dec 2026, owner: "Build the tabs"): |
| `stays_scenes.py` | The drawn scenes for the where-to-stay pages (w222) and their banners (w223): the Tokyo skyline at dusk and the |
| `th_pocket.py` | th_pocket: the shared shell of the Thailand Pocket Guides (16 Dec 2026, B308): the header with Chang the elephant, the |
| `thai_tips_emails.py` | The "Thailand · trip tips" sequence in MailerLite (16 Dec 2026, B310): three emails to readers who ticked "Yes please, |
| `thailand_hero.py` | thailand_hero: the "Welcome to Thailand" hero of /thailand (w205), 16 Dec 2026, B304. |
| `thailand_page.py` | thailand_page: the shared frame of the Thailand pages (/thailand from w205, /thailand-budget from w206), 16 Dec 2026. |
| `thailand_prices.py` | thailand_prices: the prices behind the Thailand trip cost calculator (/thailand-budget, w206) and its banner on |
| `thailand_visa_block.py` | The Thailand visa check block for /thailand (16 Dec 2026, B304), used by w205. Data from api/_visa_th.js (rules from |
| `tick_list.py` | tick_list: the shared parts of the tick-off packing lists (B300 road trip by w202, B301 cruise by w203, B387 family by w227): the CSS, the |
| `tile_icons.py` | Drawn icons for the "What do you need first?" tiles (9 Dec 2026, owner: "these icons look dated"), in the same hand as |
| `tours_card.py` | The guided multi-day tours card (owner, 9 Dec 2026, D80, B139), shared by w168 (Japan) and w170 (beyond Japan). |
| `transfer_box.py` | The private airport transfer box for airports the first transfer partner does not serve (owner, 2 Dec 2026: its own |
| `white_planes.py` | White planes flying behind the paper pages (13 Dec 2026, B262, B263; owner: "can you add a white plane also? in the |
| `wide_boxes.py` | Wide-screen layouts for the partner boxes (airport transfer, eSIM, car hire, travel insurance, travel SIM, day tours). |
| `404_body.html` | data file read by the scripts above |
| `about_eval.mjs` | data file read by the scripts above |
| `bkk_icons.mjs` | data file read by the scripts above |
| `budget_examples.json` | data file read by the scripts above |
| `budget_examples.mjs` | data file read by the scripts above |
| `flight_routes.json` | data file read by the scripts above |
| `hakuba_eats.json` | data file read by the scripts above |
| `hakuba_stays.json` | data file read by the scripts above |
| `home_map_geo.json` | data file read by the scripts above |
| `home_map_geo.mjs` | data file read by the scripts above |
| `home_map_places.json` | data file read by the scripts above |
| `hotel_links.json` | data file read by the scripts above |
| `inbound_eval.mjs` | data file read by the scripts above |
| `korea_budget.css` | data file read by the scripts above |
| `korea_eval.mjs` | data file read by the scripts above |
| `korea_hub_body.html` | data file read by the scripts above |
| `meta_pixel.json` | data file read by the scripts above |
| `packy_eval.mjs` | data file read by the scripts above |
| `plan_reminders.mjs` | data file read by the scripts above |
| `pocket_guides.json` | data file read by the scripts above |
| `recheck_dates.json` | data file read by the scripts above |
| `sakura_2027.json` | data file read by the scripts above |
| `share_images.json` | data file read by the scripts above |
| `thailand_eval.mjs` | data file read by the scripts above |
| `thailand_hub_body.html` | data file read by the scripts above |
| `tokyo_eats.json` | data file read by the scripts above |
| `tokyo_stays.json` | data file read by the scripts above |
| `tour_facts.json` | data file read by the scripts above |
| `tp_subid_links.json` | data file read by the scripts above |
| `trip_eval.mjs` | data file read by the scripts above |
| `visa_eval.mjs` | data file read by the scripts above |
| `visa_kr_eval.mjs` | data file read by the scripts above |
| `visa_th_eval.mjs` | data file read by the scripts above |
| `w175_photos.json` | data file read by the scripts above |
| `w240_measure.cjs` | data file read by the scripts above |
| `w241_cards.cjs` | data file read by the scripts above |
| `w62_photo_fixes.json` | data file read by the scripts above |

## public/ pages

**Top-level pages (35):** `404.html`, `about.html`, `activities.html`, `affiliate-disclosure.html`, `blog.html`, `book.html`, `contact.html`, `flights.html`, `go.html`, `gyg-preview.html`, `hotels.html`, `how-we-check.html`, `index.html`, `japan-budget.html`, `japan-phrasebook.html`, `japan-quiz.html`, `japan.html`, `pocket-guides.html`, `privacy-policy.html`, `share.html`, `south-korea-budget.html`, `south-korea-k-eta-arrival-card.html`, `south-korea.html`, `terms.html`, `thailand-arrival-card.html`, `thailand-budget.html`, `thailand-visa.html`, `thailand.html`, `tours.html`, `travel-essentials.html`, `travel-quiz.html`, `where-to-eat-in-hakuba.html`, `where-to-eat-in-tokyo.html`, `where-to-stay-in-hakuba.html`, `where-to-stay-in-tokyo.html`

**Pocket Guides (21):** `bkk-pocket.html`, `cnx-pocket.html`, `dmk-pocket.html`, `hakata-pocket.html`, `haneda-pocket.html`, `hiroshima-pocket.html`, `hkt-pocket.html`, `kanazawa-pocket.html`, `kix-pocket.html`, `kyoto-pocket.html`, `miyajima-pocket.html`, `nagoya-pocket.html`, `narita-pocket.html`, `new-chitose-pocket.html`, `osaka-pocket.html`, `sapporo-pocket.html`, `shibuya-pocket.html`, `shinjuku-pocket.html`, `takayama-pocket.html`, `tokyo-pocket.html`, `ueno-pocket.html`
Each also has `<key>-sw.js` (service worker) and `<key>-pocket.webmanifest`.

**Blog and guides (`public/blog/`, 120 pages).** Japan-related (22): `cost-of-living-japan.html`, `do-i-need-a-visa-for-japan.html`, `haneda-airport-guide.html`, `japan-7-day-itinerary-budget.html`, `japan-cherry-blossoms-2027.html`, `japan-etiquette.html`, `japan-itinerary-10-14-days.html`, `japan-onsen-guide.html`, `japan-tax-refund-guide.html`, `japan-travel-medical-insurance.html`, `japan-travel-packing-guide-from-india.html`, `japan-travel-packing-guide.html`, `kansai-airport-guide.html`, `kyoto-station-guide.html`, `kyoto-travel-guide.html`, `narita-airport-guide.html`, `osaka-station-guide.html`, `osaka-to-fukuoka.html`, `osaka-to-hiroshima.html`, `osaka-travel-guide.html`, `tokyo-station-guide.html`, `visit-japan-web-guide.html`

**Web stories (5):** `bali-travel-guide.html`, `malaysia-travel-guide.html`, `sri-lanka-travel-guide.html`, `thailand-travel-guide.html`, `vietnam-travel-guide.html`

**Images:** 351 files in `public/images/`; site icons and logos in `public/`.

**Other public files:** `29fb25435f5d3e8a6f16020a2cf06fd0.txt`, `favicon-v2.ico`, `favicon.ico`, `home-map.json`, `home-plan.js`, `home-tour.js`, `llms.txt`, `packsmart-icon.svg`, `packsmart-logo-white.svg`, `packsmart-logo.svg`, `packsmart-phase1.js`, `packsmart-widgets.js`, `packy.js`, `robots.txt`, `sitemap.xml`

## How to save everything to disk

```
git clone git@github.com-packsmart:packsmartapp/packsmart.git   # or your usual remote alias
```
The Project notes are not in git: open the Claude Project "Packsmart" and download or copy the ones you want.
