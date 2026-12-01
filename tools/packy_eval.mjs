// Packy search check (26 Nov 2026): real traveller questions, each with the note that should answer it.
// It loads the search() from api/ask.js and the notes from api/_japan_kb.js, and reports whether a matching note is in
// the top N that Packy hands the model. No network, no AI call.
// Run from the repo root:  node tools/packy_eval.mjs        (add -v to list the top notes for every question)
// Add a question whenever a reader's question gets a weak answer, so the fix stays fixed.
import fs from 'fs';

const src = fs.readFileSync('api/ask.js', 'utf8');
const kbMod = await import(process.cwd() + '/api/_japan_kb.js');
const KB = kbMod.KB || kbMod.default;
const { ITINQ, BUDGETQ } = await import(process.cwd() + '/api/_offers.js');
// rebuild search() exactly as ask.js defines it (same words, stemming, aliases and weights)
const stopLine = src.match(/const STOP = new Set\([^\n]*\n/)[0];
const start = src.indexOf('const words = s =>');
const end = src.indexOf('\n}\n', src.indexOf('function search(')) + 3;
const twm = src.match(/const TOPIC_WORDS = \{[^\n]*\n/)[0];
const { search, TOPIC_WORDS } = new Function('KB', 'ITINQ', 'BUDGETQ', stopLine + src.slice(start, end) + twm + 'return {search, TOPIC_WORDS};')(KB, ITINQ, BUDGETQ);

const N = 9;   // what ask.js passes to the model
// [question, page topic ('' = the hub or a general page), what a right note contains (regex on title + text),
//  optionally a regex on note titles that must NOT be among the notes handed to the model]
const CASES = [
  ['What should I do if I need a doctor in Tokyo?', '', /visitor hotline|119/i],
  // 29 Nov: the hub's "Need data from the moment you land?" button asks Packy this
  ['How do I get mobile data when I land in Japan? SIM, eSIM or pocket Wi-Fi?', '', /sim|wi-fi|pocket/i],
  ['emergency number in Japan', '', /119/],
  // 29 Nov: the opening questions on the Japan articles (data-starters in packy.js)
  ['Plan 7 days in Tokyo and Kyoto for me', '', /kyoto/i],
  ['What should I pack for Japan in winter?', '', /winter|pack|cold|snow/i],
  ['What plug do I need in Japan?', '', /plug|volt/i],
  ['Do Indian passport holders need a visa for Japan?', '', /visa/i],
  ['Can I use my card in Japan?', '', /card/i],
  ['How do I get to Fushimi Inari?', 'kyoto', /fushimi/i],
  ['How do I get around Kyoto by bus?', 'kyoto', /bus/i],
  ['How do I get from Kyoto to Osaka?', 'kyoto', /osaka/i],
  ['Is Nara a good day trip from Osaka?', 'osaka', /nara/i],
  ['Is there a day pass for the Osaka subway?', 'osaka', /day pass|one-day|enjoy eco|osaka metro/i],
  ['Where can I find an English-speaking doctor in Japan?', 'health', /visitor hotline|medical institution|english/i],
  ['Can I buy travel insurance after arriving in Japan?', 'health', /after you enter japan|travel insurance/i],
  ['What number do I call for an ambulance in Japan?', 'health', /119/],
  ['I feel sick, who can I call?', '', /visitor hotline|119/i],
  ['I lost my wallet, what should I do?', '', /\b110\b|police|lost/i],
  ['How do I get from Narita to Shinjuku?', '', /narita express|n'ex/i],
  ['Haneda airport to Shibuya by train', '', /haneda/i],
  ['How do I get from Kansai Airport to Kyoto?', '', /haruka|kyoto/i],
  ['New Chitose Airport to Sapporo', '', /rapid|new chitose/i],
  ['How do I top up a Suica card?', '', /suica/i],
  ['Is tipping expected in Japan?', '', /tip/i],
  ['Do I need a visa for Japan?', '', /visa/i],
  ['Where can I withdraw cash at Shinjuku station?', 'shinjuku', /atm/i],
  ['What plug do I need in Japan?', '', /plug|volt/i],
  ['When is cherry blossom season?', '', /cherry|sakura/i],
  ['How long is the Shinkansen from Tokyo to Kyoto?', '', /kyoto/i],
  ['Is the Japan Rail Pass worth it?', '', /rail pass/i],
  ['Where can I store my luggage at Ueno?', 'ueno', /locker|baggage|luggage/i],
  ['Can I pay by credit card in Japan?', '', /card/i],
  ['How cold is Sapporo in winter?', '', /snow|winter|°c|degrees/i],
  ['Is there a ski bus to Niseko?', '', /niseko/i],
  ['How does tax-free shopping work?', '', /tax-free|tax free/i],
  ['What is the etiquette on trains?', '', /etiquette|quiet|phone/i],
  ['How much is a taxi from Haneda?', '', /taxi/i],
  ['Where can I buy a SIM card at Narita?', '', /sim/i],
  ['Is the tap water safe to drink?', '', /tap water/i],
  ['How do I get from Osaka to Kyoto?', '', /kyoto/i],
  ['Where is the Skyliner at Ueno?', 'ueno', /skyliner/i],
  ['Can I bring medicine into Japan?', '', /medicine/i],
  ['What exit should I use at Shinjuku?', 'shinjuku', /exit/i],
  ['Do I need travel insurance for Japan?', '', /travel insurance/i],
  ['Can I buy travel insurance after I arrive in Japan?', '', /after you enter japan|after entering japan/i],
  ['How expensive is a hospital in Japan for tourists?', '', /million yen|10,000,000/i],
  ['Where can I buy medicine for a cold?', '', /pharmacy|drugstore/i],
  ['How do I call an ambulance?', '', /119/],
  ['Is there a helpline in English?', '', /visitor hotline/i],
  ['How do I find an English-speaking doctor in Osaka?', '', /search medical institutions|medical institutions where consultations/i],
  ['Does travel insurance cover pregnancy care?', '', /perinatal/i],
  ['Where can I buy alcohol in Tokyo?', 'tokyo', /sakaya|convenience stores/i],
  ['Can I drink beer in a park in Japan?', '', /drinking outside/i],
  ['Do I need to carry my passport in Japan?', '', /carry your passport/i],
  ['Can I go to an onsen with tattoos?', '', /tattoo/i],
  ['Can I smoke on the street in Tokyo?', '', /smoking/i],
  ['Is CBD or cannabis legal in Japan?', '', /cannabis/i],
  ['Do we have to be naked in an onsen?', '', /naked/i],
  ['Can I wear a swimsuit in an onsen?', '', /swimsuit|naked/i],
  ['What do I do with my towel at the hot spring?', '', /towel/i],
  ['What is the drinking age in Japan?', '', /under the age of 20|remain at 20/i],
  ['Is there an onsen at New Chitose Airport?', '', /onsen and hotel, both conveniently located within the airport/i],
  ['can you plan an itenerary for 10 days, and for family of 4.', '', /tokyo to kyoto|kyoto/i],
  ['can you make a plan for me for Japan?', '', /kyoto|tokai|kansai/i],
  ['What should we see on a first trip to Japan?', '', /kyoto|tokai|kansai/i],
  ['I am 19, can I drink beer in Japan?', '', /under the age of 20|remain at 20/i],
  ['How much is a ticket to Tokyo Disneyland?', '', /1-Day Passport/],
  ['How much is the Shinkansen from Tokyo to Kyoto for a family?', '', /Smart EX/],
  ['Can I change my Shinkansen booking if I miss the train?', '', /miss your train/],
  ['What is the cancellation fee for a Smart EX Shinkansen ticket?', '', /refund fee is 320 yen/],
  ['What if the Shinkansen is 2 hours late?', '', /more than 2 hours late/],
  ['Is there a day pass for buses in Kyoto?', '', /Kyoto bus and subway day pass/],
  ['How much is a day pass for the Osaka subway?', '', /Osaka subway and bus day pass/],
  ['Is there a pass for a day trip from Osaka to Nara?', '', /Nara day trip pass/],
  ['Ueno Zoo entrance fee for kids', 'ueno', /Ueno Zoo admission/],
  // 27 Nov, a tester: a Tokyo family budget got Asahiyama Zoo and Sapporo fares
  ['Can you give me the total cost, for a family of 4, from Singapore, for 10 days, 4 star hotels, and mostly in Tokyo, theme park, zoos, temple visits, taxi etc all included... what is the likely total cost? Planning in Feb 2027.', '', /tokyo subway ticket|departure tax|taxi in tokyo/i, /^sapporo|new chitose|hokkaido/i],
  ['How much budget do we need for a week in Tokyo?', '', /tokyo subway ticket|departure tax|taxi in tokyo/i, /^sapporo|new chitose|hokkaido/i],
  ['What will our Kyoto and Osaka trip cost?', '', /kyoto|osaka|kansai|departure tax/i, /^sapporo|new chitose|hokkaido/i],
  // 30 Nov 2026: Miyajima (docs/research/miyajima-sources.md, w94); the article's opening questions come first
  ['How do I get from Hiroshima to Miyajima?', '', /miyajimaguchi/i],
  ['Is the Miyajima ferry covered by the JR Pass?', 'miyajima', /rail-pass|only jr west miyajima ferry is valid/i],
  ['When can I walk to the floating torii?', 'miyajima', /walk to torii gate/i],
  ['How much is the Miyajima visitor tax?', '', /> Miyajima Visitor Tax/],
  ['What time is the last ferry from Miyajima?', '', /22:14/],
  ['Can I feed the deer on Miyajima?', 'miyajima', /feeding is prohibited/i],
  ['What time does the Miyajima ropeway close?', 'miyajima', /16:30/],
  ['Can I take the tram from Hiroshima Station to Miyajima?', '', /line 2/i],
  // 30 Nov 2026: Hiroshima Station (docs/research/hiroshima-sources.md, w95); the article's opening questions come first
  ['How do I get from Hiroshima Station to the Atomic Bomb Dome?', '', /genbaku dome-mae/i],
  ['How long is the Shinkansen from Hiroshima to Osaka?', '', /shin-osaka/i],
  ['How do I get from Hiroshima Station to the airport?', '', /limousine|airport bus/i],
  ['Can I use the JR Pass on the Nozomi to Hiroshima?', '', /NOZOMI MIZUHO Ticket/],
  ['What are the opening hours of the Hiroshima Peace Memorial Museum?', '', /7:30/],
  ['Where are the coin lockers at Hiroshima Station?', 'hiroshima', /coin lockers|baggage room|crosta/i],
  ['Where is the tram stop at Hiroshima Station?', 'hiroshima', /2nd floor|2F/],
  ['How much is the tram in Hiroshima?', '', /240 yen/],
  ['Where is the tourist information office at Hiroshima Station?', '', /261-1877/],
  ['What time is the last Shinkansen from Hiroshima to Tokyo?', '', /20:02/],
  // 30 Nov 2026: Osaka to Hiroshima (w96, the "Osaka to Hiroshima by Shinkansen" section of hiroshima-sources.md); the article uses the hiroshima topic
  ['How long is the Shinkansen from Osaka to Hiroshima?', 'hiroshima', /1 hour 30 minutes|1 h 26 min/],
  ['Can I use the JR Pass on the Nozomi to Hiroshima?', 'hiroshima', /NOZOMI MIZUHO Ticket/],
  ['What is the last train from Hiroshima to Osaka?', 'hiroshima', /22:12|21:59/],
  ['Can I do Hiroshima as a day trip from Osaka?', 'hiroshima', /Shin-Osaka/],
  ['How much is the Nozomi ticket from Shin-Osaka to Hiroshima with a JR Pass?', '', /4,170/],
  ['Does the Kansai-Hiroshima Area Pass cover the Shinkansen?', '', /Kansai-Hiroshima Area Pass/],
  ['What is the last train from Hiroshima to Osaka with a JR Pass?', '', /Hikari 682|21:59/],
  // 30 Nov 2026: Fukuoka and Hakata Station (docs/research/fukuoka-sources.md, w98); the article's opening questions first
  ['How do I get from Fukuoka Airport to Hakata Station?', '', /5 minutes|airport line|K11/i],
  ['Do yatai in Fukuoka take cards?', '', /cash/i],
  ['How long is the Shinkansen from Hakata to Hiroshima?', '', /Nozomi 20|1 h 2 min/],
  ['How do I get from the international terminal to Hakata by bus?', '', /Chikushi/],
  ['Can I pay cash on the airport bus to Hakata Station?', 'fukuoka', /cashless/i],
  ['Is there a subway day pass in Fukuoka?', '', /1 Day Pass|640/],
  ['Can I use the JR Pass on the Mizuho from Hakata?', '', /NOZOMI MIZUHO|MIZUHO/],
  ['What are the rules at Fukuoka yatai?', '', /yatai/i],
  ['Where are the coin lockers at Hakata Station?', 'fukuoka', /coin lockers?/i],
  ['How do I get from Hakata to Nagasaki?', '', /Relay Kamome|Takeo-Onsen/],
  ['What time is the last Shinkansen from Hakata to Tokyo?', '', /Nozomi 64|19:00/],
  ['Where is the tourist information at Hakata Station?', '', /General Information Center/],  // 30 Nov 2026: Osaka to Fukuoka (w99, the "Osaka to Fukuoka by Shinkansen" section of fukuoka-sources.md); the article uses the fukuoka topic
  ['How long is the Shinkansen from Osaka to Fukuoka?', 'fukuoka', /2 hours 30 minutes|2 h 28 min|two hours and 20/],
  ['Can I use the JR Pass on the Mizuho to Hakata?', 'fukuoka', /NOZOMI MIZUHO/],
  ['What is the last train from Hakata to Shin-Osaka?', 'fukuoka', /Mizuho 614|21:09/],
  ['Can I stop at Hiroshima on the way from Osaka to Fukuoka?', 'fukuoka', /stop at Hiroshima on the way/i],
  ['What is the last Shinkansen from Shin-Osaka to Hakata?', '', /Nozomi 59, Shin-Osaka 21:23|21:23/],
  ['How long is the flight from Osaka to Fukuoka?', '', /1 hour 20 minutes|one hour and 15 minutes/],
  // 30 Nov 2026: Beppu Hells (w100, docs/research/beppu-sources.md); the article's opening questions first
  ['How much is the ticket for the Beppu hells?', 'fukuoka', /2,400 yen/],
  ['How do I get from Beppu Station to the hells?', 'fukuoka', /west exit|Kannawa/],
  ['How long is the train from Hakata to Beppu?', 'fukuoka', /Sonic|1 h 54/],
  ['What are the opening hours of the Beppu hells?', '', /8:00 to 17:00/],
  ['When does the Tatsumaki geyser erupt?', '', /30 to 40 minutes|longer waiting/],
  ['Is there a bus day pass in Beppu?', '', /My Beppu Free|1,100 yen/],
  ['How do I get from Oita Airport to Beppu?', '', /Airliner|1,600 yen/],
  ['Is there a bus from Fukuoka to Beppu?', '', /Toyonokuni|3,250 yen/],
  ['How much is Takegawara Onsen?', '', /300 yen/],
  // 30 Nov 2026: Nagasaki day trip (w101, docs/research/nagasaki-sources.md); the article's opening questions first
  ['How do I get from Fukuoka to Nagasaki?', 'fukuoka', /Relay Kamome|Takeo-Onsen/],
  ['Is there a day pass for the Nagasaki tram?', 'fukuoka', /600 yen|1-day ticket/],
  ['How do I visit Gunkanjima?', 'fukuoka', /landing tour/i],
  ['How much is the Nagasaki Atomic Bomb Museum?', '', /200 yen/],
  ['Does the JR Pass cover the Kamome to Nagasaki?', '', /Nishi Kyushu Shinkansen|KAMOME/],
  ['What is the last train from Nagasaki to Hakata?', '', /22:10|Kamome 66/],
  ['How much is Glover Garden?', '', /1,300 yen/],
  ['How do I get to the Mt Inasa night view?', '', /Ropeway/],
  ['Is there a bus from Fukuoka to Nagasaki?', '', /Kyushu-go|2,900 yen/],
  ['How do I get from Nagasaki Airport to Nagasaki Station?', '', /1,400 yen|limousine/i],
  // 30 Nov 2026: Hiroshima Peace Memorial Park (w102, docs/research/hiroshima-peace-sources.md); the article's opening questions first
  ['How much is the Hiroshima Peace Memorial Museum?', 'hiroshima', /200 yen|¥200/],
  ['Do I need a WEB ticket for the Peace Memorial Museum?', 'hiroshima', /WEB ticket/],
  ['Can you go inside the Atomic Bomb Dome?', 'hiroshima', /fence|entrance was prohibited/i],
  ['Is there an audio guide at the Hiroshima Peace Memorial Museum?', '', /audio guide|500 per unit/i],
  ['Can I take photos in the Hiroshima Peace Memorial Museum?', '', /without flash/i],
  ['Are there free guided tours of the Hiroshima Peace Park?', '', /Peace Volunteers|10:45/],
  ['How do I offer paper cranes at the Children\'s Peace Monument?', '', /paper cranes/i],
  ['Is the Hiroshima National Peace Memorial Hall free?', '', /Admission Fees Free|Free/],
  // 30 Nov 2026: Fukuoka yatai (w103, docs/research/fukuoka-yatai-sources.md); the article's opening questions first
  ['What time do the yatai in Fukuoka open?', 'fukuoka', /6:30 p\.m\.|18:30|6:00 p\.m\./],
  ['How do I know which yatai are open tonight?', 'fukuoka', /LINE|FUKUOKA GUIDE/],
  ['Do yatai take credit cards?', 'fukuoka', /cash/i],
  ['What should I order at a yatai?', '', /oden|yakiramen|ramen/i],
  ['Where are the yatai in Tenjin?', '', /Watanabe-dori|Showa-dori/],
  ['How do I get to the Nagahama yatai?', '', /Akasaka/],
  ['Can I bring children to a yatai?', '', /children/i],
  ['Is there a toilet at a yatai?', '', /toilet|restroom/i],
  ['How much is the Nozomi ticket from Shin-Osaka to Hakata with a JR Pass?', '', /4,960/],
  // 1 Dec 2026: New Year in Japan 2026/27 (docs/research/new-year-sources.md)
  ['Can I take money out of an ATM on New Year in Japan?', '', /21:00|7:00|18,000/],
  ['Is the Nozomi all reserved over New Year?', '', /25 Dec|2026年１２月２５日|１２月２５日/],
  ['Is Meiji Jingu open on New Year\'s Eve?', '', /all night/i],
  // 1 Dec 2026: Golden Gai and Omoide Yokocho (w107, docs/research/golden-gai-sources.md)
  ['What time does Golden Gai open?', 'shinjuku', /20:00|7 p\.m\.|PM 7/],
  ['Is there a cover charge in Golden Gai?', 'shinjuku', /admission fee|ot[oō]shi/i],
  ['Can I take photos in Omoide Yokocho?', 'shinjuku', /permission/i],
  ['Do Omoide Yokocho bars take cards?', '', /cash/i],
  ['Is Golden Gai safe? What about touts in Kabukicho?', '', /tout/i],
  // 1 Dec 2026: cost of living in Japan (w108, docs/research/japan-cost-of-living-sources.md)
  ['How much is rent in Tokyo?', '', /10,098|60,000 yen would be reasonable/],
  ['Do foreign residents need National Health Insurance in Japan?', '', /must also enroll in the NHI/i],
  ['What is the minimum wage in Tokyo?', '', /1,280/],
  ['How much is the National Pension a month?', '', /17,920/],
  ['How much does it cost to live in Japan per month?', '', /314,001|173,042|105,000/],  // 1 Dec 2026: Kanazawa Station (w109, docs/research/kanazawa-sources.md); the article's opening questions first
  ['What are Kenrokuen\'s opening hours?', 'kanazawa', /8:00～17:00|16:30|最終入園/],
  ['How do I get from Kanazawa Station to Higashi Chaya?', 'kanazawa', /Hashiba-cho/],
  ['Does the Loop Bus take Suica?', 'kanazawa', /Suica, PASMO,ICOCA|Nationwide Transportation IC Cards/],
  ['Can I use Suica on Hokutetsu buses in Kanazawa?', '', /CANNOT\s+be\s+used\s+on\s+Hokutetsu/],
  ['Is Kenrokuen free on New Year?', '', /12月31日～1月3日|１２月３１日～１月３日/],
  ['How long is the Shinkansen from Tokyo to Kanazawa?', '', /2 hours 27 minutes|2 h 27 min|2 h 30 min/],
  ['How do I get from Kyoto to Kanazawa?', '', /Tsuruga/],
  ['Where are the coin lockers at Kanazawa Station?', '', /892 coin lockers/],
  ['How much is the Kanazawa one day bus pass?', '', /800 yen/],
  // 1 Dec 2026: Shirakawa-go (w110, docs/research/shirakawago-sources.md); the article's opening questions first (topic kanazawa), then the hub card's
  ['Do I need to book the bus to Shirakawa-go?', 'kanazawa', /reservation required|reservation only|予約制/i],
  ['Can I go to the Shirakawa-go light-up without a booking?', 'kanazawa', /advance reservation only|will NOT be permitted/],
  ['How long is the bus from Kanazawa to Shirakawa-go?', 'kanazawa', /1 h 15 min to 1 h 25 min|1 hr 15 min|1 hours 20 minutes/],
  ['Do I need to book the bus to Shirakawa-go?', '', /reservation required|reservation only|予約制/i],
  ['How much is the bus from Takayama to Shirakawa-go?', '', /Takayama - Shirakawa-go 2,900 yen/],
  ['Is there an ATM in Shirakawa-go?', '', /JA Hida Shirakawa|exchange machine/],
  ['Can I fly a drone in Shirakawa-go?', '', /drones are prohibited/i],
  ['How do I get to the Shirakawa-go viewpoint?', '', /shuttle/i],
  ['How do I get from Shirakawa-go to Gokayama?', '', /World Heritage Bus|世界遺産バス|Gokayama Suganuma/],  // 1 Dec 2026: Takayama Station (w111, docs/research/takayama-sources.md); the article's opening questions first (topic takayama)
  ['How do I get from Takayama to Shirakawa-go?', 'takayama', /about 50 minutes by bus from Takayama|Takayama Bus Terminal to Shirakawa-go/],
  ['When are the Takayama morning markets?', 'takayama', /7a\.m\. to noon|7:00\s*a\.m\. to 12:00/],
  ['Is the Hida train reserved only at New Year?', 'takayama', /trains will be reserved only/],
  ['How long is the train from Nagoya to Takayama?', '', /about 2 hours 20 minutes/],
  ['Where are the coin lockers at Takayama Station?', '', /Maximum of 3 days|i-CAFE/],
  ['Is there an ATM at Takayama Station?', '', /names an ATM in or at Takayama Station/],
  ['What are the opening hours of Takayama Jinya?', '', /8:45/],
  ['How do I get to Hida no Sato from Takayama Station?', '', /Sarubobo/],
  ['How much is the Takayama festival floats hall?', '', /大人 1,000円/],
  ['What number do I call for an ambulance in Takayama?', '', /\b119\b/],
  // 1 Dec 2026: Hakuba (w112, docs/research/hakuba-sources.md); the article's opening questions first (topic japan, starters hakuba)
  ['How do I get from Tokyo to Hakuba?', 'japan', /Hokuriku Shinkansen Line and express bus|fastest and simplest option/],
  ['Do I need to book the bus from Nagano to Hakuba?', 'japan', /non-reserved|予約制/],
  ['How much is the Hakuba Valley lift pass?', 'japan', /11,100/],
  ['Is the Hakuba shuttle bus free with the lift pass?', '', /free of charge/],
  ['Where does the bus to Hakuba leave from at Nagano Station?', '', /No\. 26|25～26/],
  ['Can I ski the backcountry in Hakuba?', '', /Backcountry gates are set up/],
  ['Is there a bus from Narita Airport to Hakuba?', '', /現在運行はございません|Nagano Snow Shuttle/],
  ['Where can I see a doctor for a ski injury in Hakuba?', '', /しんたに|Shintani/],
  // 1 Dec 2026: Dazaifu (w113, docs/research/dazaifu-sources.md); the article's opening questions first (topic fukuoka, starters dazaifu)
  ['How do I get from Hakata to Dazaifu?', 'fukuoka', /Hakata Bus Terminal 1F, stop 11|direct bus service departing\s+from Hakata Bus Terminal/],
  ['Is the Dazaifu Tenmangu open on New Year\'s Eve?', 'fukuoka', /From 6:30 on 31 December to 21:00 on 4 January/],
  ['Does the Tabito bus take cash?', 'fukuoka', /fully cashless bus|If you only have cash/],
  ['How much is the train from Tenjin to Dazaifu?', '', /480 yen/],
  ['What time is the last train from Dazaifu back to Tenjin?', '', /leave Dazaifu by about 23:00|23:24 \(express\)/],
  ['Does the Fukuoka Tourist City Pass cover the Tabito bus?', '', /not\s+available for Dazaifu Liner Bus/],
  ['Are there coin lockers at Dazaifu Station?', '', /coin-operated lockers at Dazaifu\s+Station/],
  ['What are the opening hours of the Kyushu National Museum?', '', /09:30-17:00/],
  ['What are Komyozenji\'s opening hours?', '', /Komyozenji|Kōmyōzenji/],
  ['How do I get to Kamado Shrine from Dazaifu Station?', '', /Uchiyama \(Kamado Shrine\)|Mahoroba/],
  // 1 Dec 2026: Central Japan whole-trip budgets (the planner's Kanazawa, Takayama and Hakuba cities); the budget button prefills them
  ['What would 6 nights in Kanazawa and Takayama cost for 2 adults?', '', /ONE DAY PASS|Two-Day Open Ticket|4,400|Hokuriku Arch Pass|HOKURIKU One-way/],
  ['Budget for a family of 4, 5 nights in Hakuba with 4 days of skiing', '', /11,100|3,500 yen|Line-V/],
];
const verbose = process.argv.includes('-v');
let hit = 0;
for (const [q, topic, rx, notRx] of CASES) {
  const top = search(q, N, TOPIC_WORDS[topic] || []);
  const rank = top.findIndex(p => rx.test(p.t + ' ' + p.x)) + 1;
  const bad = notRx ? top.find(p => notRx.test(p.t)) : null;   // by the note's title: a shared note (e.g. city transport) may mention both
  if (rank && rank <= 5 && !bad) hit++;
  console.log((bad ? 'BAD ' : rank && rank <= 5 ? 'ok  ' : rank ? 'low ' : 'MISS') + ' #' + (rank || '-') + '  ' + q.slice(0, 110) + (bad ? '   (has: ' + bad.t.slice(0, 60) + ')' : ''));
  if (verbose || !rank || rank > 5) top.slice(0, 5).forEach((p, i) => console.log('        ' + (i + 1) + ' ' + p.t.split(' > ').slice(-2).join(' > ').slice(0, 90)));
}
console.log('\n' + hit + '/' + CASES.length + ' questions have a right note in the top 5');
