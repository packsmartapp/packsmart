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
const { isVisaQ } = await import(process.cwd() + '/api/_visa.js');
// rebuild search() exactly as ask.js defines it (same words, stemming, aliases and weights)
const stopLine = src.match(/const STOP = new Set\([^\n]*\n/)[0];
const start = src.indexOf('const words = s =>');
const end = src.indexOf('\n}\n', src.indexOf('function search(')) + 3;
const twm = src.match(/const TOPIC_WORDS = \{[^\n]*\n/)[0];
const { search, TOPIC_WORDS, words } = new Function('KB', 'ITINQ', 'BUDGETQ', 'isVisaQ', stopLine + src.slice(start, end) + twm + 'return {search, TOPIC_WORDS, words};')(KB, ITINQ, BUDGETQ, isVisaQ);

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
  // visa (D66, 6 Dec 2026): the passport-first check lives in api/_visa.js (tools/visa_eval.mjs); these find the right official section
  ['Do Americans need a visa for Japan?', '', /Exemption of Visa/i],
  ['Which countries can visit Japan without a visa?', '', /Exemption of Visa/i],
  ['How do I apply for the Japan eVISA from the UK?', '', /eVISA/i],
  ['Can I show a screenshot of my Japan eVISA at immigration?', '', /issuance notice|eVISA/i],
  ['What documents do I need for a Japan tourist visa from India?', '', /Tourism Visa/i],
  ['Which VFS centre handles Kerala for a Japan visa?', '', /jurisdictions/i],
  ['How long does the Japan visa take at VFS?', '', /Tourism Visa|VFS/i],
  // email reply, 6 Dec 2026 (Hinglish, translated first): the processing pieces, not "no checked time"
  ['Thank you, how much time does it take for the visa?', '', /seven to ten|approximately one week|vary significantly/i],
  ['thanks, how long does it take for a visa?', '', /seven to ten|approximately one week|vary significantly/i],
  ['What is the Japan visa fee for Indians?', '', /Embassy of Japan in India|Tourism Visa/i],
  ['I am visiting my sister in Tokyo, which visa documents do I need?', '', /Visiting Relatives/i],
  ['I am a student in India, can I get a Japan tourist visa?', '', /university students/i],
  ['Can Indians get a multiple entry visa for Japan?', '', /Multiple Visa/i],
  ['Do I need travel insurance to enter Japan?', '', /insurance/i],
  ['What size photo for the Japan visa application?', '', /Application Form|Tourism Visa/i],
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
  ['What is the cabin bag limit on AirAsia?', '', /cabin bag/i],
  ['How big can my carry-on be on Cebu Pacific?', '', /cabin bag/i],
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
  ['Can I pay with Visa in Japan?', '', /card|cash|cashless|credit/i],   // a Visa card, not a visa (6 Dec 2026)
  // eating cheaply in Tokyo (6 Dec 2026, tokyo-budget-food-sources.md): a Hinglish tester's "Tokyo mein sasta khana kahan milega?" had found no food note
  ['Where can I find cheap food in Tokyo?', '', /tokyo budget food/i],
  ['Budget meals in Tokyo', '', /tokyo budget food/i],
  ['Cheap breakfast in Tokyo?', '', /Cheap breakfast in Tokyo/],
  ['Is konbini food good?', '', /konbini/i],
  ['How do ticket machines at ramen shops work?', '', /ticket vending machine/i],
  ['What is a depachika?', '', /depa-?chika/i],
  ['Where are cheap izakaya in Tokyo?', '', /Izakaya and yokocho/],
  ['Where can I eat standing soba in Tokyo?', '', /stand-up/i],
  ['Is Tsukiji Outer Market cash only?', '', /cash only/i],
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
  // 2 Dec 2026 (w130): the opening questions on the Fukui Dinosaur Museum article (page topic kanazawa)
  ['Do I need to book tickets for the Fukui Dinosaur Museum?', 'kanazawa', /日時指定|set date and time|60日前/],
  ['How do I get from Kanazawa to the Fukui Dinosaur Museum?', 'kanazawa', /Katsuyama|勝山/],
  ['When is the Fukui Dinosaur Museum closed in January?', 'kanazawa', /25-28 Jan|休館日/],
  // 3 Dec 2026 (w131): the opening questions on the Tateyama Kurobe Alpine Route article (page topic japan, starters alpine; the first is also the hub card's)
  ['When can I see the snow walls on the Alpine Route?', 'japan', /mid-April till late June/],
  ['How do I book the Tateyama Kurobe Alpine Route?', 'japan', /early\s+March 2027|web ticket in advance/],
  ['How do I get from Toyama to Murodo?', 'japan', /Tateyama Cable Car \(Tateyama Station - Bijodaira\)/],
  ['How long does the Tateyama Kurobe Alpine Route take?', '', /usually takes 6-8 hours/],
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
  // 2 Dec 2026: Kumamoto (w114, docs/research/kumamoto-sources.md); the article's opening questions first (topic fukuoka, starters kumamoto)
  ['How long is the Shinkansen from Hakata to Kumamoto?', 'fukuoka', /Mizuho \(fewest stops\): 32 to 36 min|Approx\. 33 min/],
  ['Can I see the Aso crater now?', 'fukuoka', /cannot view the crater|the crater cannot be viewed|within 1km from the crater is off-limits/],
  ['Is Kumamoto Castle open?', 'fukuoka', /9:00 am to 5:00 pm/],
  ['Does the Japan Rail Pass cover the Mizuho to Kumamoto?', '', /2,890 yen/],
  ['What time is the last train from Kumamoto back to Hakata?', '', /Tsubame 340, Kumamoto 22:34/],
  ['Can I use Suica on the Kumamoto Shiromegurin bus?', '', /Suica・nimoca|Suica works on the tram but not/],
  ['How much is the Kumamoto tram day pass?', '', /Adult Ticket 700 yen/],
  ['Who must not go near the Aso crater because of the volcanic gas?', '', /people with asthma/],
  ['How do I get from Kumamoto to Mount Aso by train?', '', /Kyushu Odan Tokkyu|九州横断特急/],
  ['Is it OK to visit Kumamoto after the 2026 earthquake?', '', /all visitors, wherever they live|居住地を問わず/],
  // 2 Dec 2026: Japanese etiquette (w115, docs/research/etiquette-sources.md); the article's opening questions first (topic japan, starters etiquette)
  ['Do I need to tip in Japan?', 'japan', /does not have a tipping culture|not common to tip/],
  ['Can I go to an onsen with a tattoo?', 'japan', /generally not permitted|beginning to change|kashikiriburo/],
  ['Is there a fine for smoking on the street?', 'japan', /1,000 yen|2,000 yen/],
  ['Do I have to take my shoes off in a ryokan?', '', /take off your shoes|removing your shoes|remove your shoes/i],
  ['Can I talk on the phone on the train in Japan?', '', /silent mode|frowned upon/],
  ['Which side of the escalator should I stand on in Tokyo?', '', /stand still/i],
  ['How do I pray at a Japanese shrine?', '', /Clap your hands twice|Bow twice/],
  ['Can I take photos of maiko in Gion?', '', /photos of maiko|take unauthorized photos/],
  ['What is the otoshi charge at an izakaya?', '', /cover charge/],
  ['How does tax-free shopping work in Japan now?', '', /Refund Method/],
  // 2 Dec 2026: local food in Osaka and Kyoto (w116, docs/research/osaka-kyoto-food-sources.md)
  ['What should I eat in Osaka?', 'osaka', /kuidaore|takoyaki|okonomiyaki|kushikatsu/i],
  ['What is obanzai?', 'kyoto', /Obanzai are the everyday dishes|collectively called .Obanzai/],
  ['Can I eat while walking in Nishiki Market?', 'kyoto', /refrain from walking in the market\s+while eating/],
  ['What is kushikatsu?', 'osaka', /double.dipping/],
  // 2 Dec 2026: Mt Fuji day trips (w122, docs/research/fuji-sources.md); the article's opening questions first (topic japan, starters fuji)
  ['How do I get from Shinjuku to Kawaguchiko by bus?', 'japan', /1 hour\s+and 45 minutes|4th floor of "Busta Shinjuku/],
  ['Is Fuji-Q Highland open in January?', 'japan', /13, 14, 20, 21, 27 and 28 January/],
  ['Can I walk into Fuji Safari Park?', 'japan', /徒歩での入園手続きはできません/],
  ['Does the Japan Rail Pass cover the Fuji Excursion?', '', /FUJI EXCURSION \/ Shinjuku - Kawaguchiko/],
  ['Are there unreserved seats on the Fuji Excursion?', '', /自由席の設定はありません/],
  ['How do I get from Gotemba Station to the Premium Outlets?', '', /乙女口|Otome exit/],
  ['How long is the walk from Shimoyoshida Station to the Chureito Pagoda?', '', /徒歩約25分|30分ほどで忠霊塔/],
  ['Can I climb Mt Fuji in December?', '', /currently closed|Outside of the climbing season/],
  ['Do I need face recognition to enter Fuji-Q Highland?', '', /顔認証/],
  // 4 Dec 2026: Shibuya Station (w138, docs/research/shibuya-sources.md); the article's opening questions first (topic shibuya)
  ['Which exit for the Scramble Crossing at Shibuya?', 'shibuya', /A8/],
  ['How do I get from Shibuya to Narita Airport?', 'shibuya', /Narita Express|N'EX|1 hour 40/],
  ['Where is the Shibuya Sky entrance?', 'shibuya', /14F|14階/],
  ['Can I bring a suitcase to Shibuya Sky?', '', /suitcases|46F/],
  ['Where can I leave my luggage at Shibuya Station?', '', /shibuya-san|WANDER COMPASS/],
  ['What time is the last Yamanote Line from Shibuya?', '', /0:33|0:48/],
  ['Is there a Seven Bank ATM at Shibuya Station?', '', /Seven Bank/],
  ['Can I drink on the street in Shibuya at night?', '', /18:00/],
  // 2 Dec 2026: Nagoya Station (w123, docs/research/nagoya-sources.md); the article's opening questions first (topic nagoya)
  ['How do I get Ghibli Park tickets?', 'nagoya', /on the 10th at 2 p\.m\.|Advanced reservation specific to the date/],
  ['How do I get from Centrair Airport to Nagoya Station?', 'nagoya', /29 minutes|approx\. 30 minutes/],
  ['Is there a bus from Centrair airport to Nagoya Station?', 'nagoya', /Late\s+night\/early|All bus\s+services are suspended/],
  ['How tall do you need to be for Flying NINJAGO at LEGOLAND Japan?', 'nagoya', /higher than 125cm/],
  ['Can I bring food into LEGOLAND Japan?', 'nagoya', /prohibited to bring lunch boxes and drinks/],
  ['Can I take my suitcase into LEGOLAND Japan?', 'nagoya', /luggage, including luggage with wheels/],
  ['Is LEGOLAND Japan closed in January?', 'nagoya', /13-14 and 19-21 January 2027/],
  ['Which terminal does Jeju Air use at Centrair?', 'nagoya', /Jeju Air \(7C, Terminal 2/],
  ['How do I get to Terminal 2 at Centrair?', 'nagoya', /FLIGHT\s+OF DREAMS|near P3 & P4/],
  ['How much is a taxi from Centrair to Nagoya Station?', 'nagoya', /16,000\s+yen/],
  ['Where are the ATMs at Centrair airport?', 'nagoya', /AEON Bank \(2F Arrival Lobby\)|Seven Bank \(2F|2F Arrival Lobby \(Seven Bank/],
  ['Is Nagoya Castle open?', 'nagoya', /tower keep and some other structures cannot be entered|閉館中/],
  ['How do I get from Nagoya Station to Ghibli Park?', '', /Ai-Chikyuhaku|Fujigaoka/],
  ['Is Ghibli Park open on Tuesdays?', '', /Ghibli Park Calendar|closed for maintenance from November 30th/],
  ['How do I get to LEGOLAND Japan from Nagoya?', '', /Kinjo-?futo/i],
  // 2 Dec 2026: a follow-up after a suggested question had dropped the park's name; and the price itself
  ['what about ticket price and availability?', 'nagoya', /from 3,700 yen/, null, ['Can I bring food into LEGOLAND Japan?', 'Can I bring snacks for toddlers?']],
  ['How much are LEGOLAND Japan tickets?', 'nagoya', /from 3,700 yen/],
  // 2 Dec 2026: a new place after a Ueno question must not bring back Ueno or Narita notes
  ['what can we visit in Kanazawa?', 'japan', /Kenrokuen/, /ueno|narita|skyliner/i, ['How do I get from Ueno to Narita Airport?']],
  // 2 Dec 2026: the owner's question bank (packy_japan_questions.csv), the gaps filled by the customs, accessibility,
  // safety and family/dietary notes; each looks for a phrase from the official note that answers it
  ["Do I have to use Visit Japan Web?", '', /Visit\ Japan\ Web/i],   // PK056
  // 18 Dec 2026 (w230): the Visit Japan Web page's readers' questions, cold
  ["Is there a Visit Japan Web app?", '', /does not provide any apps/i],
  ["Can I show a screenshot of my Visit Japan Web QR code at immigration?", '', /screenshot/i],
  ["My phone has no internet at the airport, will the Visit Japan Web QR code still work?", '', /stay logged in|offline/i],
  ["Do my kids need their own Visit Japan Web QR code?", '', /family members|one person at a time/i],
  ["How many days should I put for length of stay on the arrival card?", '', /90 or less/i],
  ["Is Visit Japan Web free or do I have to pay a fee?", '', /pay some fees|never request/i],
  ["I changed my hotel after filling in Visit Japan Web, what do I do?", '', /not be automatically updated|create the QR code again|Edit/i],
  ["Which airports have the integrated kiosk for immigration and customs?", '', /Integrated K(IOSK|iosk)/i],
  // 19 Dec 2026 (w232): the tax refund page's readers' questions, cold
  ["I forgot to do the tax refund before checking my bag, can I still get it?", '', /cannot retrieve baggage|not be eligible for a tax refund|before check-in \(baggage drop\)/i],
  ["What is the minimum purchase for tax free in Japan?", '', /5,000 yen/i],
  ["Where is the tax refund kiosk at the airport?", '', /international departure lobby|Tax Refund Kiosk/i],
  ["How do I get my tax refund money back in Japan?", '', /method you\s+registered|refund service\s+provider/i],
  ["Can I get the tax refund in cash at Haneda?", '', /cash \(Japanese yen\)|no Tax refunds service in Terminal 1/i],
  ["I ate some of the snacks I bought tax free, what happens at customs?", '', /declare this to a customs officer|consumed/i],
  ["How many days do I have to claim the Japan tax refund?", '', /90 days/i],
  ["I fly Osaka to Haneda and then home, where do I do the tax refund?", '', /final airport|transferring from a domestic flight/i],
  ["What is the wifi password for the tax refund on Visit Japan Web?", '', /jcustoms/i],
  ["Do I need my receipts for the tax refund at the airport?", '', /not always necessary to have or present receipts/i],
  ["Can I use the customs e-gate?", '', /IC\ passport\ for\ the\ e\-Gate/i],   // PK057
  ["How much alcohol and how many cigarettes can I bring in duty free?", '', /Duty-free allowance|3 bottles/i],   // PK058
  ["Do I need to declare cash? How much is too much?", '', /more\ than\ 1\ million\ yen/i],   // PK059
  ["Can I bring my Sudafed or other pseudoephedrine cold medicine?", '', /pseudoephedrine/i],   // PK060
  ["Can I bring Adderall or Vyvanse for ADHD?", '', /Adderall|ADHD/i],   // PK061
  ["What is a Yakkan Shoumei and do I need one?", '', /Yakkan\ Shoumei/i],   // PK062
  ["Can I bring my insulin pens or an EpiPen?", '', /including\ a\ spare/i],   // PK063
  ["Can I bring CBD oil or gummies?", '', /CBN\ products/i],   // PK065
  ["Can I bring my nicotine vape into Japan?", '', /120\ ml/i],   // PK066
  ["Can I bring dried meats, fruit or snacks from home?", '', /any\ meat\ at\ all/i],   // PK067
  ["Can I open and use things I bought tax-free?", '', /Do\ not\ transfer\ or\ consume\ the\ tax\-free\ goods/i],   // PK094
  ["Can I bring my dog or cat to Japan?", '', /40\ days\ before\ arrival/i],   // PK346
  ["Can I carry a pocket knife in Japan?", '', /longer\ than\ 6\ cm/i],   // PK348
  ["Can I bring back antiques, ceramics or art?", '', /antique\ export/i],   // PK350
  ["Can I bring a service animal?", '', /service animal|assistance dog|guide dogs/i],   // PK351
  ["Can I rent a wheelchair at the airport?", '', /wheelchair rental|wheelchairs can be borrowed|free of charge at any of the information counters/i],   // PK276
  ["Are Japanese stations wheelchair accessible?", '', /95 percent|accessible travel/i],   // PK277
  ["Are toilets accessible and where do I find them?", '', /multipurpose\ toilet/i],   // PK278
  ["Can I bring my guide dog?", '', /Assistance\ Dog/i],   // PK279
  ["How can I get assistance on the train?", '', /station staff|Getting help at stations/i],   // PK280
  ["Is Japan good for older travellers who don\'t want to walk a lot?", '', /priority\ seat/i],   // PK281
  ["Do ryokan have beds for people who can\'t sit on the floor?", '', /futon/i],   // PK282
  ["Are there seats for the elderly on buses and trains?", '', /Priority\ Seating/i],   // PK283
  ["How do I get around if I\'m blind or low vision?", '', /tenji\ burokku/i],   // PK284
  ["I\'m Deaf - how do I communicate?", '', /NET119/i],   // PK285
  ["Is Japan safe for a solo woman traveller?", '', /busy and bright streets|Safety in Japan, in short|followed/i],   // PK264
  ["Which numbers do I call for the police, ambulance or help in English?", '', /9110|110/i],   // PK265
  ["Are the bars in Kabukicho safe?", '', /street\ touts/i],   // PK269
  ["Is it safe to walk alone at night?", '', /while-doing|busy and bright|Safety in Japan, in short/i],   // PK270
  ["What should I do if someone is following me or I feel unsafe?", '', /Digi Police|being followed|call 110/i],   // PK271
  ["Is pickpocketing a problem?", '', /backpack\ in\ front/i],   // PK272
  ["Do police stop foreigners and check ID?", '', /when\ asked\ by\ police\ officers/i],   // PK273
  ["What should I do during a typhoon warning?", '', /Your\ life\ is\ in\ danger/i],   // PK299
  ["What do I do in an earthquake?", '', /durable table|earthquake/i],   // PK301
  ["Is the Safety tips app free and what does it do?", '', /information\ alert\ app/i],   // PK302
  ["Is there any risk of tsunami or a megaquake?", '', /magnitude\ 8/i],   // PK311
  ["What\'s the heatstroke risk and how do I avoid it?", '', /WBGT/i],   // PK312
  ["Will earthquakes stop the Shinkansen and what happens if I\'m on board?", '', /emergency\ stop/i],   // PK314
  ["What do I do if I\'m in a lift or on a train during an earthquake?", '', /all\ floor\ buttons/i],   // PK315
  ["Are there bears near Sapporo and what should I do?", '', /brown\ bear/i],   // PK355
  ["Do the Nara deer bite?", '', /antlers/i],   // PK356
  ["Can I drink water from streams in Hokkaido?", '', /raw\ water\ from\ streams/i],   // PK357
  ["Are there venomous snakes or hornets?", '', /mamushi/i],   // PK359
  ["Do I need to file a hiking plan?", '', /climbing\ plan/i],   // PK362
  ["Can foreigners play pachinko?", '', /cash\ or\ securities\ as\ prizes/i],   // PK370
  ["Are there casinos in Japan?", '', /autumn\ 2030/i],   // PK371
  ["Are host/hostess club offers a scam?", '', /inexplicably\ huge/i],   // PK373
  ["Can I eat vegan in Japan?", '', /vegan/i],   // PK206
  ["How do I say I\'m vegetarian and have them understand?", '', /including\ dashi/i],   // PK207
  ["Is there halal food in Japan and prayer rooms?", '', /halal\ accreditation/i],   // PK209
  ["Are packaged foods labelled for allergens?", '', /cashew/i],   // PK211
  ["I can\'t eat pork - is dashi or ramen broth safe?", '', /bonito flakes|dashi/i],   // PK212
  ["Can I find kosher food?", '', /Kosher/i],   // PK214
  ["Is there a way to avoid fish sauce/dashi in a konbini onigiri?", '', /umeboshi/i],   // PK215
  ["I have a peanut or walnut allergy - are soup curry and ramen sauces safe?", '', /walnut/i],   // PK218
  ["Can I eat raw eggs and fish safely?", '', /anisakis/i],   // PK203
  ["Where are the baby rooms and nursing rooms at the airport?", '', /breastfeeding/i],   // PK252
  ["Can I rent a stroller at the airport?", '', /Strollers\ can\ be\ borrowed/i],   // PK253
  ["Can I take a stroller on the train and subway?", '', /do\ not\ apply\ to\ strollers/i],   // PK254
  ["Do kids need their own train seat and ticket?", '', /under\ 6/i],   // PK255
  ["Can my toddler ride in a taxi without a car seat?", '', /child\ seat/i],   // PK258
  // 3 Dec 2026: bank questions the notes already answered but the search missed
  ["What's the cheapest way to get from Narita to central Tokyo?", '', /Access Express/i],   // PK001
  ["Is it true there's an onsen inside New Chitose Airport?", '', /onsen/i],   // PK022
  ["My flight arrives at Kansai Terminal 2 - how do I reach the trains?", '', /Terminal 2/i],   // PK041
  ["Why is it called the 'sayonara tax'?", '', /International Tourist Tax|departure tax/i],   // PK091
  ["Do I bow back? How low?", '', /bow/i],   // PK166
  ["Do I take my shoes off at the entrance?", '', /shoes/i],   // PK167
  ["Can I take photos in Gion? Is there a fine?", '', /Gion/i],   // PK335
  ["Is the JR Pass still worth it after the price rise?", '', /50,000/i],   // PK106
  ["Why is my JR Pass more expensive than last year?", '', /50,000/i],   // PK108
  ['What can I see in Toyama city?', '', /Glass Art|Fugan|Castle Park/i],   // 3 Dec 2026: Toyama city sights
  // 3 Dec 2026: the everyday note (japan-everyday-sources.md)
  ["What are all these 1-yen and 5-yen coins - what do I do with them?", '', /twenty times their face value/i],   // PK079
  ["Are the prices on menus and shelves tax-included?", '', /total price display/i],   // PK086
  ["Is it true some places now charge foreigners more than locals?", '', /dual pricing/i],   // PK090
  ["Can I do the refund procedure with Visit Japan Web instead of a kiosk?", '', /Customs_WiFi_For_TaxRefund/i],   // PK103
  ["Can I use Uber in Japan?", '', /Uber/i],   // PK131
  ["Can I get fined for cycling on my phone or the wrong way?", '', /highest of the bicycle fines/i],   // PK135
  ["Why do I have to pay for a shopping bag?", '', /shopping bag/i],   // PK320
  ["Can I sleep in an internet cafe or manga kissa overnight?", '', /first train/i],   // PK222
  ["Is there a pharmacy at Narita?", '', /DRUGSTORE/i],   // PK307
  ["What should I do if I feel sick at the airport?", '', /Quarantine Station/i],   // PK310
  ["What winter gear do I need for Hokkaido hiking or skiing?", '', /snow boots|penguin/i],   // PK363
  ["What should I eat in Sapporo?", '', /miso ramen/i],   // PK378
  ["Why do crossings chirp and play birdsong?", '', /piyo piyo/i],   // PK385
  ["Why do all the staff yell 'irasshaimase'?", '', /nod or smile/i],   // PK330
  ["What does 'sumimasen' mean - excuse me, sorry or thank you?", '', /Sumimasen/i],   // PK329
  ["Can I get from Haneda to Narita for a connecting flight and how long should I allow?", '', /Haneda to Narita|Narita/i],   // PK015
  // 2 Dec 2026: sights questions find that place's overview, and never another place's
  ['What can we visit in Takayama?', '', /What to see in Takayama/, /what to see (in|on|around|from) (?!takayama)/i],
  ['Things to do in Nagoya?', '', /What to see in Nagoya/, /what to see (in|on|around|from) (?!nagoya)/i],
  ['What should I see on Miyajima?', '', /What to see on Miyajima/, /what to see in hiroshima/i],
  ['What is there to see in Nagasaki?', '', /What to see in Nagasaki/, /what to see (in|on|around|from) (?!nagasaki)/i],
  ['What can I visit in Tokyo?', '', /What to see in Tokyo/, /what to see (around ueno|on miyajima|in (?!tokyo))/i],
  ['Things to do in Kyoto?', '', /What to see in Kyoto/, /what to see (in|on|around|from) (?!kyoto)/i],
  ['What should I see in Osaka?', '', /What to see in Osaka/, /what to see (in|on|around|from) (?!osaka)/i],
  ['Is Nara worth visiting?', '', /What to see in Nara/, /what to see (in|on|around|from) (?!nara)/i],
  ['What time does Kiyomizu-dera open?', '', /Kiyomizu/i],
  ['Can I feed the deer in Nara?', '', /deer/i],
  // 4 Dec 2026 (w139): the Nara day trip article's questions (nara-sources.md)
  ['How do I get from Kyoto to Nara?', 'nara', /Miyakoji|limited express/i],
  ['How long is the train from Osaka to Nara?', '', /Yamatoji|Osaka Namba/i],
  ['Which station is closer to Nara Park, Kintetsu Nara or JR Nara?', '', /8-minute walk|5 minutes on foot/i],
  ['Does the JR Pass cover the Kintetsu train to Nara?', '', /private railway/i],
  ['Can I leave my suitcase in Nara for the day?', 'nara', /baggage|luggage storage/i],
  ['When is the deer calling in Nara this winter?', '', /2027|December 2026/],
  ['When is Wakakusa Yamayaki 2027?', '', /fourth Saturday/i],
  ['When is Omizutori at Todai-ji?', '', /March 1-14|Shuni-e/i],
  ['What are the rules for feeding the deer in Nara?', 'nara', /crackers|senbei/i],
  ['What time does Todai-ji open?', 'nara', /7:30|8:00/],
  // 4 Dec 2026 (w141): the 10 and 14 day itinerary's questions (japan-itinerary-sources.md)
  ['Is the JR Pass worth it for 10 days in Tokyo, Kyoto and Osaka?', 'japan', /15,870|28,490/],
  ['Is the Japan Rail Pass worth it for 14 days with Hiroshima?', 'japan', /44,280/],
  ['How much is the 7-day Japan Rail Pass?', 'japan', /50,000/],
  ['When does the JR Pass pay off?', 'japan', /52,600/],
  ['How long is the train from Tokyo to Kanazawa?', 'japan', /2 h(ours?)? 27|Kagayaki/i],
  ['Can I use the Nozomi with the JR Pass?', 'japan', /NOZOMI MIZUHO Ticket/i],
  // 5 Dec 2026 (w147): the onsen hub's opening questions
  ['How do I use an onsen?', '', /kakeyu|wash|towel/i],
  ['Do I have to be naked in an onsen?', '', /swimsuit|naked|kashikiri/i],
  ['Are there free footbaths in Japan?', '', /footbath|足湯|ashiyu/i],
  // 10 Dec 2026: Amanohashidate and Ine from Kyoto (amanohashidate-sources.md)
  ['How long does it take to get from Kyoto to Ine?', '', /approx\. 3 hours|about 3 hours/i],
  ['Is Amanohashidate Viewland open in December?', '', /15 to 17 Dec|14 to 18 Dec/i],
  ['How long is the Amanohashidate sandbar?', '', /3\.6 ?km/i],
  // 5 Dec 2026 (w148): the Kinosaki Onsen article's questions (kinosaki-sources.md)
  ['Can I go to Kinosaki Onsen with a tattoo?', '', /tattoos of all sizes|tattoo-friendly/i],
  ['How do I get to Kinosaki Onsen from Kyoto?', '', /Kinosaki 1|7:32|Limited Express Kinosaki/i],
  ['How do I get from Osaka to Kinosaki Onsen?', '', /Kounotori/i],
  ['Which baths are open in Kinosaki?', '', /Kono-yu|Goshono-yu|Ichino-yu/i],
  ['How much is the Yumepa day pass in Kinosaki?', '', /1,500/],
  ['Is Satono-yu open?', '', /renovation|1 Apr(il)? 2024/i],
  ['Can I use the JR Pass to Kinosaki Onsen?', '', /JR Pass|Kansai WIDE/i],
  ['How long is the ropeway to Onsenji in Kinosaki?', '', /7 minutes|about 7/i],
  ['Is there an ATM in Kinosaki Onsen?', '', /FamilyMart|Lawson/i],
  // 5 Dec 2026 (w152): the Nikko article's questions (nikko-sources.md)
  ['How do I get from Tokyo to Nikko?', '', /Asakusa|Tobu/i],
  ['What time does Toshogu in Nikko open in winter?', '', /9:00/],
  ['How much is Toshogu in Nikko?', '', /1,600/],
  ['Does the JR Pass cover Nikko?', '', /Kurihashi|Utsunomiya/i],
  ['What is the NIKKO PASS?', '', /foreign travel/i],
  ['Where does the loop bus stop for Toshogu on weekends?', '', /Yasukawacho/i],
  ['Is the Akechidaira Ropeway open?', '', /suspended|August 31, 2027|31 August 2027/i],
  ['How do I get to Kegon Falls from Nikko Station?', '', /Chuzenji/i],
  ['What is the last train from Nikko to Tokyo?', '', /21:52|18:41/],
  // 5 Dec 2026 (w153): the Kamikochi article's questions (kamikochi-sources.md)
  ['When does Kamikochi open in 2027?', '', /April 17|17 April/i],
  ['How do I get from Matsumoto to Kamikochi?', '', /Shin-Shimashima/i],
  ['Can I drive to Kamikochi?', '', /Sawando|Akandana/i],
  ['Do I need to book the bus to Kamikochi?', '', /reservation/i],
  ['How do I get from Takayama to Kamikochi?', '', /Hirayu/i],
  ['Is there an ATM in Kamikochi?', '', /ATM/i],
  ['What is the last bus from Kamikochi to Matsumoto?', '', /17:55/],
  ['How long is the walk from Kappa-bashi to Taisho-ike?', '', /75|80/],
  ['Are there bears in Kamikochi?', '', /bear/i],
  ['How much is the bus from Shin-Shimashima to Kamikochi?', '', /3,100/],
  // 5 Dec 2026 (w161): the Okinawa article's questions (okinawa-sources.md)
  ['Can I visit Shuri Castle now?', '', /23 November 2026|11 月23 日|12:00（正午）/],
  ['Do I need to book to see inside the Shuri Castle Seiden?', '', /事前予約制|timed, pre-booked|Webket/],
  ['What are Shuri Castle opening hours in winter?', '', /8:30-18:00|8:30/],
  ['Is Churaumi Aquarium open in winter?', '', /8:30-18:30|休館の予定はございません/],
  ['How do I get to Churaumi Aquarium from Naha?', '', /Yanbaru Express|やんばる急行|2時間30分/],
  ['What time is the last bus back from Churaumi Aquarium to Naha?', '', /17:15/],
  ['How do I get from Naha Airport to Kokusai-dori?', '', /Makishi 16|Kenchomae 13/],
  ['What time is the last Yui Rail train to Naha Airport?', '', /23:54|23:50|0:07/],
  ['Can I use Suica in Okinawa?', '', /Suica/],
  ['Can I use Suica on the buses in Okinawa?', '', /OKICA/],
  ['How do I get to the Kerama Islands from Naha?', '', /Tomari|泊/],
  ['When is whale watching in Okinawa?', '', /2027年1月8日|8 January to 28 March/],
  ['Can I swim in Okinawa in winter?', '', /Mid-Apr|swimming season/i],
  ['When do the cherry blossoms bloom in Okinawa?', '', /16 January|hikanzakura/],
  ['Is Sefa-utaki open in December?', '', /御門口|Ujo-guchi/],
  ['How much is Churaumi Aquarium?', '', /2,180/],
  // 5 Dec 2026 (w160): the Hakodate article's questions (hakodate-sources.md)
  ['How long is the train from Sapporo to Hakodate?', '', /3 h 29 min|3時間30分|3 hours/],
  ['What time is the last train from Hakodate to Sapporo?', '', /18:43/],
  ['How do I get from Tokyo to Hakodate by Shinkansen?', '', /Hakodate Liner|はこだてライナー/],
  ['Can I go up Mt Hakodate in winter?', '', /冬期通行止め|ropeway is the only|利用不可/],
  ['What are the Mt Hakodate Ropeway hours in winter?', '', /20:30/],
  ['When is the best time for the Mt Hakodate night view?', '', /16:37|30分後|30 minutes after sunset/],
  ['When is Hakodate Christmas Fantasy 2026?', '', /12月1日|1-25 Dec/],
  ['When are the Hakodate winter fireworks?', '', /8-30 Jan|冬花火/],
  ['What time does the Hakodate Morning Market open?', '', /6:00|5:00/],
  ['How do I get from Hakodate Airport to Hakodate Station?', '', /シャトルバス|shuttle/i],
  ['Can I use Suica on the Hakodate tram?', '', /SAPICA|Suica/],
  ['What are Goryokaku Tower opening hours?', '', /9:00〜18:00|9:00-18:00/],
  ['Where can I see the snow monkeys in a hot spring in Hakodate?', '', /サル山|monkeys/],
  ['How much is the Mt Hakodate ropeway?', '', /1,800/],
  // 5 Dec 2026 (w159): the Otaru day trip article's questions (otaru-sources.md)
  ['How long is the train from Sapporo to Otaru?', '', /32|34|35 min/],
  ['What time is the last train from Otaru to Sapporo?', '', /23:08/],
  ['Is there a bus from Sapporo to Otaru?', '', /高速おたる号|Highway Otaru|約1時間/],
  ['Should I get off at Otaru or Minami-Otaru for Sakaimachi?', '', /南小樽|Minami-Otaru/],
  ['When are the gas lamps on the Otaru Canal lit?', '', /日没〜24時|63/],
  ['Does the Otaru canal cruise run in winter?', '', /シートヒーター|幌/],
  ['When is the Otaru Snow Light Path 2027?', '', /2月6日|6-13 Feb/],
  ['Is the Tenguyama Ropeway open in winter?', '', /2027年3月28日|9:00 ～ 20:00/],
  ['Is Otaru Aquarium open in winter?', '', /12月12日|冬期営業/],
  ['Can I visit the Nikka distillery in Yoichi without a reservation?', '', /Casual Visit|without reservation/i],
  ['Can I walk on the railway tracks in Otaru?', '', /Temiya|手宮|tracks/i],
  ['Where can I leave my luggage in Otaru?', '', /ロッカー|locker/i],
  ['How much is the Otaru canal cruise?', '', /1,800/],
  // 5 Dec 2026 (w158): the Asakusa and Senso-ji article's questions (asakusa-sources.md)
  ['What time does Senso-ji open and close?', '', /6:30|午前6時/],
  ['Is Senso-ji lit up at night?', '', /23:00|午後11時|11 p\.m/i],
  ['Which Asakusa station exit is best for Senso-ji?', '', /Kaminarimon|A4|exit 2|A1/i],
  ['When is the Hagoita Market at Senso-ji?', '', /17-19 Dec|17 Dec|羽子板市/i],
  ['Can I ring the New Year bell at Senso-ji?', '', /百八会|108/],
  ['When is the Sanja Matsuri 2027?', '', /14-16 May|14 May|三社祭/i],
  ['Is the Asakusa tourist center terrace free?', '', /展望テラス|terrace/i],
  ['Can I leave my suitcase at the Asakusa tourist information center?', '', /2026|終了|ended/i],
  ['How do I walk from Senso-ji to Tokyo Skytree?', '', /SUMIDA RIVER WALK|River Walk/i],
  ['What does a bad fortune at Senso-ji mean?', '', /凶|bad luck/i],
  ['Can I eat while walking on Nakamise?', '', /touch products|hands/i],
  ['Is Kappabashi open on Sunday?', '', /30%|Sundays/i],
  ['How much is the Sumida River cruise from Asakusa?', '', /1,000|2,000|1,180/],
  // 5 Dec 2026 (w157): the Fushimi Inari and Arashiyama article's questions (fushimi-arashiyama-sources.md)
  ['How long does the Fushimi Inari hike take?', '', /4\s?km|約2時間|2 hours/i],
  ['Is Fushimi Inari open at night?', '', /閉門なし|day and night|日夜/i],
  ['How do I get from Fushimi Inari to Arashiyama?', '', /Saga-Arashiyama|Sagano/i],
  ['Which station is closest to Fushimi Inari?', '', /Inari Station|Fushimi-Inari|稲荷/i],
  ['Is the Sagano Romantic Train running in winter?', '', /12月29日|2027|冬期運休/i],
  ['Does the Hozugawa river boat run in January?', '', /5 Jan|冬期|10:00/i],
  ['What time is the last train from Arashiyama to Kyoto?', '', /23:22/],
  ['When is the Arashiyama Bamboo Grove least crowded?', '', /early|forecast|予測|congestion/i],
  ['What are the rules at the Iwatayama Monkey Park?', '', /2ｍ|2 m|見つめない|stare/i],
  ['Is Arashiyama Hanatouro on this December?', '', /終了|ended/i],
  ['How much is the Hozugawa river boat?', '', /6,000/],
  ['Does the JR Pass cover the Sagano Romantic Train?', '', /JR PASS|JR Pass/],
  // 5 Dec 2026 (w156): the cherry blossom article's questions (cherry-blossom-sources.md)
  // 8 Dec 2026: the first ad readers' questions (Philippines) and the ones likely next; a follow-up naming Tokyo keeps the blossoms
  ['when is the best time for cherry blossom', 'japan', /When is cherry blossom season/],
  ['Where are the best spots in Tokyo?', 'japan', /Where can I see cherry blossoms in Tokyo/, /^Haneda/, ['when is the best time for cherry blossom']],
  ['Where are the best cherry blossom spots in Tokyo?', 'japan', /Where can I see cherry blossoms in Tokyo/],
  ['best place to see sakura in Osaka', 'japan', /cherry blossoms in Osaka/],
  ['I am going on April 10, will there still be cherry blossoms?', 'japan', /When is cherry blossom season/],
  ['Is early April a good time for cherry blossoms?', 'japan', /When is cherry blossom season/],
  ['How long do cherry blossoms last?', 'japan', /When is cherry blossom season/],
  ['Are there night illuminations for cherry blossoms?', 'japan', /Chidorigafuchi|Meguro River/],
  ['Where can I see sakura at night in Tokyo?', 'japan', /Chidorigafuchi|Meguro River/],
  ['What should I wear in Japan in April?', 'japan', /Weather in late March and early April/],
  ['Can I have a picnic under the cherry trees?', 'japan', /hanami/i],
  ['Is Ueno Park crowded during hanami?', 'japan', /Ueno|Crowds/],
  ['When do cherry blossoms bloom in Sapporo?', 'japan', /When is cherry blossom season|Goryokaku|Hokkaido/],
  // 8 Dec 2026 (owner's screenshot): asked cold on the cherry blossom page (packy.js sends page "sakura"); got Shibuya and Umeda
  ['Where are the best spots in Tokyo?', 'japan', /Where can I see cherry blossoms in Tokyo/, /Osaka Station|^haneda/i, ['sakura-page']],
  ['When is the best time to go to Kyoto?', 'japan', /When is cherry blossom season|cherry blossoms in Kyoto/, null, ['sakura-page']],
  ['Which parks are good in Osaka?', 'japan', /cherry blossoms in Osaka/, null, ['sakura-page']],
  ['Where can I get a SIM card?', 'japan', /sim|esim/i, /cherry/i, ['sakura-page']],
  // 8 Dec 2026: ad readers from the Philippines: a visa question that names the season wants MOFA's processing time, not blossom notes
  ["I'm from the Philippines, how early should I apply for a Japan visa for cherry blossom season?", 'japan', /approximately one week|five \(5\) working days/i, /^cherry blossom/i],
  ['How long does a Japan visa take from Manila?', 'japan', /approximately one week|processing/i],
  // 8 Dec 2026: the cherry gaps Packy had (day trips, night light-ups, hanami picnic, February)
  ['cherry blossom day trips from Tokyo', 'japan', /Kawazu|Odawara|Chureito|day trips from Tokyo/i],
  ['Best day trip from Tokyo to see cherry blossoms?', 'japan', /day trips from Tokyo|Chureito|Kawazu/i],
  ['day trips?', 'japan', /day trips from Tokyo/i, null, ['sakura-page']],
  ['Can I see cherry blossoms in February?', 'japan', /Kawazu/i],
  ['We arrive on 20 February, any sakura?', 'japan', /Kawazu/i],
  ['Where can I see cherry blossoms in Kamakura?', 'japan', /Dankazura|Kamakura/i],
  ['Where can I see cherry blossoms at night in Tokyo?', 'japan', /Night cherry blossoms in Tokyo/i],
  // 13 Dec 2026: before the India cherry blossom ad, the questions an Indian reader would ask on that page (cold and as follow-ups)
  ['what about Hokkaido?', 'japan', /When is cherry blossom season/, null, ['When do cherry blossoms bloom in Tokyo in 2027?', 'sakura-page']],
  ['How long does the Japan visa take from India?', 'japan', /approximately one week|VFS|processing/i],
  ['Is early April good for cherry blossoms in Osaka?', 'japan', /cherry blossoms in Osaka|When is cherry blossom season/, null, ['sakura-page']],
  ['Will I get vegetarian food in Japan?', 'japan', /vegetarian|vegan/i],
  ['Which cherry blossom spots are good for a family with kids in Tokyo?', 'japan', /Where can I see cherry blossoms in Tokyo|Ueno/, null, ['sakura-page']],
  ['How much does a 7 day Japan trip cost from India for two people?', 'japan', /subway|ticket|departure/i],
  ['Are there sakura light-ups in Kyoto?', 'japan', /Night cherry blossoms in Kyoto/i],
  ['night sakura', 'japan', /Night cherry blossoms|yozakura/i, null, ['sakura-page']],
  ['Any light-ups near Kyoto Station?', 'japan', /Toji|KYOTO SAKURA ART/i, null, ['sakura-page']],
  ['Where can I see yozakura in Osaka?', 'japan', /Nishinomaru/i],
  ['What do I need for a hanami picnic?', 'japan', /What is hanami, and what do I bring/i],
  ['What is hanami?', 'japan', /flower-viewing/i],
  ['Where can I buy food for hanami?', 'japan', /hanami bento|boxed lunches/i],
  // 8 Dec 2026, owner's screenshots: a plain Tokyo question gets the overview; a planning follow-up gets the planning steps, not the drinking note
  ['can we see cherry blossom in tokyo?', 'japan', /In short \(8 Dec 2026/],
  ['how do I plan for this?', 'japan', /How do I plan a cherry blossom trip/, /Can I drink beer or alcohol/, ['can we see cherry blossom in tokyo?']],
  ['how do I plan for this?', 'japan', /How do I plan a cherry blossom trip/, /Can I drink beer or alcohol/, ['sakura-page']],
  // 8 Dec 2026, owner's hub test (a reader from Manila): best cities, hotels (no invented lead time), crowds
  ['Which cities are best for cherry blossoms?', 'japan', /Which cities are best for cherry blossoms/],
  ['When should I book my hotels?', 'japan', /no official source gives a time to book hotels/i, null, ['I am planning for cherry blossom in Japan, I am from Manila.']],
  ['How do I beat the crowds?', 'japan', /Crowds and holidays in spring/, null, ['Which cities are best for cherry blossoms?']],
  ['I am planning for cherry blossom in Japan, I am from Manila.', 'japan', /How do I plan a cherry blossom trip/],
  ['When do the cherry blossoms bloom in Tokyo?', '', /3月24日|24 Mar/i],
  ['When is cherry blossom season in Kyoto?', '', /26 Mar|4 Apr/i],
  ['When will the 2027 cherry blossom forecast come out?', '', /2010|Japan Weather Association/i],
  ['Do I need to book Shinjuku Gyoen for the cherry blossoms?', '', /予約|booking/i],
  ['Can I drink alcohol at hanami?', '', /酒類|alcohol/i],
  ['Where can I see cherry blossoms in late April?', '', /Hirosaki|弘前/i],
  ['When is the Hirosaki Sakura Matsuri 2027?', '', /4月16日|16 April/i],
  ['How do I book the Japan Mint cherry blossom walk?', '', /先着順|first come/i],
  ['What are the rules at the Meguro River cherry blossoms?', '', /9つ|一方通行|one way/i],
  ['Is there a cherry blossom festival at the Chureito Pagoda?', '', /2026|overtourism/i],
  ['When is Golden Week 2027?', '', /29|5 May|5月5日/i],
  // 5 Dec 2026 (w155): the Himeji article's questions (himeji-sources.md)
  ['How do I get from Osaka to Himeji Castle?', '', /Special Rapid|新快速/i],
  ['Do I need to book Himeji Castle tickets?', '', /500|90/],
  ['When is Himeji Castle closed?', '', /12月29日|29 and 30 December|29日・30日/],
  ['What time does Himeji Castle open?', '', /9:00|午前9時/],
  ['How much is Himeji Castle?', '', /2,500/],
  ['Is the JR Pass valid to Himeji?', '', /NOZOMI|Hikari/i],
  ['Is the Shosha ropeway open in 2027?', '', /2月5日|5 Feb/i],
  ['Can I bring a stroller into Himeji Castle?', '', /ベビーカー|stroller/i],
  ['How long does it take to see Himeji Castle?', '', /90|約１時間/],
  ['What is the last train from Himeji to Kyoto?', '', /22:56/],
  // 5 Dec 2026 (w154): the Snow Festival article's questions (snow-festival-sources.md)
  ['When is the Sapporo Snow Festival 2027?', '', /2月4日|4 Feb/i],
  ['Is the Sapporo Snow Festival free?', '', /無料|free/i],
  ['How do I get to the Tsudome site of the Snow Festival?', '', /Sakaemachi|栄町/i],
  ['Until what time are the snow sculptures lit up at Odori?', '', /22:00/],
  ['What should I wear to the Sapporo Snow Festival?', '', /coat|コート|down jacket/i],
  ['How cold is Sapporo in February?', '', /-2\.7|−2\.7/],
  ['How many people visit the Sapporo Snow Festival?', '', /1,926,000|2,539,000/],
  ['When are the Otaru Snow Light Path dates in 2027?', '', /6 to 13 Feb|2月6日/i],
  ['How much is the Tsudome shuttle bus?', '', /200/],
  // 5 Dec 2026 (w151): the Kamakura article's questions (kamakura-sources.md)
  ['How do I get from Tokyo to Kamakura?', '', /Yokosuka/i],
  ['What time does the Great Buddha in Kamakura open?', '', /8:00/],
  ['How much is the Great Buddha in Kamakura?', '', /300 yen/],
  ['Is there an Enoden day pass?', '', /Noriorikun|のりおりくん/i],
  ['Can I eat while walking in Kamakura?', '', /does not prohibit|nuisance|manners/i],
  ['How do I get from Kamakura Station to Hasedera?', '', /Hase/i],
  ['What is the last train from Kamakura to Tokyo?', '', /23:07/],
  ['Is Kenchoji cash only?', '', /cash/i],
  ['Can I use my JR Pass on the Enoden?', '', /cannot be used|private railway/i],
  // 5 Dec 2026 (w150): the Matsumoto Castle article's questions (matsumoto-sources.md)
  ['How do I get from Tokyo to Matsumoto?', '', /Azusa/i],
  ['Is Matsumoto Castle open over New Year?', '', /10:00/],
  ['Do I need to book Matsumoto Castle tickets?', '', /e-ticket|time slot|timed/i],
  ['How much is a Matsumoto Castle ticket?', '', /1,200/],
  ['When is the Matsumoto Castle projection mapping?', '', /12 Dec|18:00/i],
  ['Is the Kaichi School open on Tuesdays in winter?', '', /Tuesday/i],
  ['Is Matsumoto Castle called Crow Castle?', '', /Fukashi/i],
  ['Where is the Yayoi Kusama exhibition in Matsumoto?', '', /Museum of Art/i],
  // 5 Dec 2026 (w149): the Arima Onsen article's questions (arima-sources.md)
  ['Can I go to Arima Onsen with a tattoo?', '', /tattoo-friendly/i],
  ['How do I get to Arima Onsen from Osaka?', '', /Umeda|Sannomiya/i],
  ['How do I get from Kyoto to Arima Onsen?', '', /Hachijo|H2/i],
  ['How do I get from Kobe to Arima Onsen?', '', /Tanigami|Shintetsu/i],
  ['When is Kin no Yu closed?', '', /2nd and 4th Tuesday/i],
  ['What time does Gin no Yu open?', '', /9:00/],
  ['How much is Kin no Yu?', '', /800/],
  ['What is the difference between kinsen and ginsen?', '', /carbonated|iron/i],
  ['What are the winter hours of the Rokko-Arima Ropeway?', '', /9:30/],
  // 5 Dec 2026 (w146): the Kusatsu Onsen article's questions (kusatsu-sources.md)
  ['How do I get from Tokyo to Kusatsu Onsen?', '', /Kusatsu-Shima|Naganohara/i],
  ['How much is the bus from Naganohara-Kusatsuguchi to Kusatsu Onsen?', '', /900/],
  ['Can I book the bus to Kusatsu Onsen?', '', /予約できません|queue|並び/i],
  ['Are there free baths in Kusatsu?', '', /無料|free|Shirahata|白旗/i],
  ['When is the yumomi show in Kusatsu in winter?', '', /10:00|10:30|11:00/],
  ['What are the winter hours of Sainokawara open-air bath?', '', /9:00|20:00/],
  ['Is the Yubatake lit up at night in winter?', '', /17時|17:00|24時|24:00|midnight/i],
  ['Is Route 292 from Kusatsu to Shiga Kogen open in winter?', '', /2027年4月21日|21 Apr|April 21|冬期閉鎖/i],
  ['Can I visit the Yugama crater lake?', '', /500/],
  ['How much is the Otaki-no-yu bath in Kusatsu?', '', /1,200/],
  // 5 Dec 2026 (w145): the Ginzan Onsen article's questions (ginzan-sources.md)
  ['Do I need to book to visit Ginzan Onsen in winter?', '', /Taisho Roman-kan|大正ろまん館|shuttle/i],
  ['How much is the Ginzan Onsen shuttle bus?', '', /1,000|700|1,200/],
  ['Can I walk from Taisho Roman-kan to Ginzan Onsen?', '', /徒歩移動をしないでください|do not walk/i],
  ['How do I get from Tokyo to Ginzan Onsen?', '', /Oishida|Tsubasa/i],
  ['Is there a bus tour to Ginzan Onsen from Oishida Station?', '', /14:30|16:10|West Exit/i],
  ['When does the Ginzan Onsen winter car restriction start?', '', /19 Dec|2026年12月19日|December 19/i],
  ['What are the opening hours of the Oyu bath in Ginzan Onsen?', '', /8:00|20:00/],
  ['Can I visit the silver mine at Ginzan Onsen in winter?', '', /Greenery Day|みどりの日|first snow|初雪/i],
  // 5 Dec 2026 (w144): the Snow Monkey Park article's questions (jigokudani-sources.md)
  ['How do I get to the Snow Monkey Park from Nagano?', '', /Ex24|East Exit|Yudanaka/i],
  ['When do the snow monkeys bathe?', '', /December to March/i],
  ['Do I need to book the bus to the Snow Monkey Park?', '', /Snow Monkey Pass for Bus|セットチケット|このチケットがないと/i],
  ['How much is the Snow Monkey Pass?', '', /5,100|6,800/],
  ['What are the opening hours of the Jigokudani Monkey Park?', '', /9:00|16:00/],
  ['Can I use the public baths in Shibu Onsen if I am not staying there?', '', /Oyu|大湯/i],
  ['What time does Zenko-ji open?', '', /O-ASAJI|morning service/i],
  // 4 Dec 2026 (w140): the Hakone day trip article's questions (hakone-sources.md)
  ['How do I get from Tokyo to Hakone?', 'hakone', /Romancecar|80 min/i],
  ['How do I get from Shinjuku to Hakone?', '', /platforms 2 and 3|Romancecar/i],
  ['Is the Hakone Freepass worth it for a day trip?', 'hakone', /no 1-day pass|pays for itself/i],
  ['How much is the Hakone Freepass?', '', /7,100|6,000/],
  ['Does the JR Pass cover Hakone?', '', /only as far as Odawara/i],
  ['Is the Hakone Ropeway open this winter?', 'hakone', /replacement bus/i],
  ['Is Owakudani safe to visit?', '', /level 1|Hakoneyama/i],
  ['Can I take my suitcase on the Hakone Ropeway?', '', /large luggage|Carry Service|Baggage/i],
  ['How long is the Lake Ashi cruise?', '', /25 ~ 35|25-40/],
  ['How do I get to Hakone Shrine?', 'hakone', /Moto-Hakone-ko|10 minutes on foot|徒歩10分/],
  ['Which side of the Romancecar to Hakone has the Mt Fuji view?', '', /seats C and D|right-hand side/i],
  ['How tall is Tokyo Skytree?', '', /634/],
  ['When is Osaka Castle open?', '', /Osaka Castle/i],
  ['Can I bring baby food to LEGOLAND?', 'nagoya', /Baby food/],
  ['What is hitsumabushi?', '', /three different ways|3つの味/],
  ['Which track does the Hida to Takayama leave from at Nagoya?', '', /track 11/],
  ['Are the Toyota factory tours open?', '', /suspended plant tours/],
  ['Is the Port of Nagoya Public Aquarium closed on Mondays?', '', /毎週月曜日/],
  ['Where are the Shinkansen gates at Nagoya Station?', '', /Shinkansen North Ticket Gate/],
  ['How do I get to Inuyama Castle from Nagoya?', '', /犬山駅|Inuyama \(IY15\)/],
  // 1 Dec 2026: Central Japan whole-trip budgets (the planner's Kanazawa, Takayama and Hakuba cities); the budget button prefills them
  ['What would 6 nights in Kanazawa and Takayama cost for 2 adults?', '', /ONE DAY PASS|Two-Day Open Ticket|4,400|Hokuriku Arch Pass|HOKURIKU One-way/],
  ['Budget for a family of 4, 5 nights in Hakuba with 4 days of skiing', '', /11,100|3,500 yen|Line-V/],
  // 8 Dec 2026 (tester): packing questions got train passes or "no checked packing list"
  ['day pass is fine...i was asking about packing list', 'japan', /spring packing list/i, null, ['I am planning a cherry blossom trip to Japan']],
  ['What should I pack for a cherry blossom trip?', 'japan', /spring packing list/i],
  ['packing list for japan in april', 'japan', /spring packing list/i],
  ['what should i pack?', 'japan', /spring packing list/i, null, ['sakura-page']],
  ['What should I pack for Japan?', 'japan', /What should I pack for Japan\? \(any season\)/],
  ['What should I pack for Japan in winter?', 'japan', /Winter in Sapporo: what to wear|any season/],
  ['what to bring to japan in summer', 'japan', /any season/],
  // 8 Dec 2026 (audit, D78): who forecasts the blossoms, and when the 2027 forecasts come out
  ['When will the cherry blossoms bloom in Tokyo in 2027? Is there a forecast?', 'japan', /When will the 2027 forecast come out/],
  ['who forecasts the cherry blossoms?', 'japan', /When will the 2027 forecast come out/],
  ['when does the 2027 sakura forecast come out?', 'japan', /When will the 2027 forecast come out/],
  // 8 Dec 2026: the cherry blossom audit sheet's weak answers and extra questions (asked on the cherry blossom page)
  ['How do I get from Tokyo to Kyoto during sakura season, and do I need to reserve Shinkansen seats?', 'japan', /Kodama 803|one month before/i, null, ['sakura-page']],
  ['How long does the Kodama take from Tokyo to Kyoto?', 'japan', /3 h 39/i, null, ['sakura-page']],
  ['How far ahead should I book hotels for cherry blossom season, and are prices higher?', 'japan', /no official source gives a time to book hotels/i, null, ['sakura-page']],
  ['How do I book a ryokan during sakura season?', 'japan', /accommodation tax|Accommodation tax/i, null, ['sakura-page']],
  ['Is there a hotel tax in Kyoto?', 'japan', /1 March 2026/i, null, ['sakura-page']],
  ['Can I do a cherry blossom river cruise or boat ride in Tokyo or Kyoto?', 'japan', /Okazaki|Hozugawa/i, null, ['sakura-page']],
  ['Can my 2 year old go on the Hozugawa boat?', 'japan', /80 cm/i, null, ['sakura-page']],
  ['What\'s the difference between Somei Yoshino, weeping cherry and double cherries?', 'japan', /Kanzan|shidarezakura/i, null, ['sakura-page']],
  ['Are there any photography tips or rules for photographing cherry blossoms (e.g., drones, touching branches)?', 'japan', /ドローン|drones/i, null, ['sakura-page']],
  ['Can I reserve a hanami spot, and is spot-saving allowed?', 'japan', /無人での場所とり|unattended|No saving spots/i, null, ['sakura-page']],
  ['Are there any etiquette rules around cherry trees, like not shaking branches or picking flowers?', 'japan', /climbing trees|damaging plants/i, null, ['sakura-page']],
  ['What sakura souvenirs can I buy and where?', 'japan', /Tax-free since 1 November 2026/i, null, ['sakura-page']],
  ['How does tax-free shopping work in Japan now?', 'japan', /90 days|refund/i, null, ['sakura-page']],
  ['Is cherry blossom season good for families with young kids? Any kid-friendly sakura spots?', 'japan', /junior-high/i, null, ['sakura-page']],
  ['Are cherry blossom spots wheelchair and stroller friendly?', 'japan', /stroller/i, null, ['sakura-page']],
  ['What if it rains or the blossoms fall early, any backup plans?', 'japan', /Kaiyukan|double cherries/i, null, ['sakura-page']],
  ['What are good rainy-day indoor activities with kids during sakura season?', 'japan', /National Science Museum|Kaiyukan/i, null, ['sakura-page']],
  ['Should I visit Tokyo first and then Kyoto/Osaka, or the reverse, to catch peak sakura?', 'japan', /Tokyo first/i, null, ['sakura-page']],
  ['Best cherry blossom spots in Kyoto and Osaka?', 'japan', /Maruyama|Philosopher/i, null, ['sakura-page']],
  ['If I miss the bloom in Tokyo, where can I chase late blossoms?', 'japan', /Hirosaki|Aomori/i, null, ['sakura-page']],
  ['Should I go to Yoshino for sakura? How does it work?', 'japan', /Kintetsu|Shimo-senbon/i, null, ['sakura-page']],
  ['What vegetarian food can an Indian family eat in Japan during sakura season?', 'japan', /vegetarian|vegan/i, null, ['sakura-page']],
  ['The JR Pass price changed - is it still worth it for sakura?', 'japan', /50,000|53,000/i, null, ['sakura-page']],
  ['Is the Japan Rail Pass worth it for a 10-day cherry blossom trip covering Tokyo, Kyoto and Osaka?', 'japan', /53,000|does not pay off/i, null, ['sakura-page']],
  ['Are there cherry blossom festivals I can attend?', 'japan', /Tatebashi|Hirosaki/i, null, ['sakura-page']],
  // 15 Dec 2026 (owner: a Meta ad for India to the cherry blossom page): what a reader from India asks there
  ['Do I need a visa for Japan from India for cherry blossom season?', 'japan', /Tourism Visa|VFS/i, null, ['sakura-page']],
  ['How early should I apply for the Japan visa from India to see sakura in April?', 'japan', /processing|working days|VFS/i, null, ['sakura-page']],
  ['How much does a cherry blossom trip to Japan cost from India in rupees?', 'japan', /cost|budget|yen|rupee/i, null, ['sakura-page']],
  ['Is it cold in Japan in early April? What should we wear?', 'japan', /spring packing|layers/i, null, ['sakura-page']],
  ['Best week to see cherry blossoms in Tokyo and Kyoto in 2027?', 'japan', /When is cherry blossom season|cherry blossoms in Kyoto|bloom in Tokyo/i, null, ['sakura-page']],
  ['Can I use my Indian debit card or UPI in Japan?', 'japan', /ATM|cash|card/i, null, ['sakura-page']],
  ['Is sakura season crowded? When is Golden Week?', 'japan', /Golden Week|crowd/i, null, ['sakura-page']],
  ['Can we see cherry blossoms in May during Indian summer holidays?', 'japan', /Hirosaki|Hokkaido|Sapporo/i, null, ['sakura-page']],
  ['Is Japan safe for a family from India?', 'japan', /safe|110|police/i, null, ['sakura-page']],
  ['Do I need travel insurance for the Japan visa?', 'japan', /insurance/i, null, ['sakura-page']],
  ['Which airport should we fly into for cherry blossoms, Narita, Haneda or Kansai?', 'japan', /Narita|Haneda|Kansai/i, null, ['sakura-page']],
  ['Can I get Indian food in Tokyo?', 'japan', /vegetarian|Indian|halal/i, null, ['sakura-page']],
];
const verbose = process.argv.includes('-v');
let hit = 0;
for (const [q, topic, rx, notRx, earlier] of CASES) {
  // earlier: the chat's earlier questions, for follow-ups (ask.js adds their words, as it does the previous question's)
  const top = search(q, N, TOPIC_WORDS[topic] || [], (earlier || []).join(' '));
  const rank = top.findIndex(p => rx.test(p.t + ' ' + p.x)) + 1;
  const bad = notRx ? top.find(p => notRx.test(p.t)) : null;   // by the note's title: a shared note (e.g. city transport) may mention both
  if (rank && rank <= 5 && !bad) hit++;
  console.log((bad ? 'BAD ' : rank && rank <= 5 ? 'ok  ' : rank ? 'low ' : 'MISS') + ' #' + (rank || '-') + '  ' + q.slice(0, 110) + (bad ? '   (has: ' + bad.t.slice(0, 60) + ')' : ''));
  if (verbose || !rank || rank > 5) top.slice(0, 5).forEach((p, i) => console.log('        ' + (i + 1) + ' ' + p.t.split(' > ').slice(-2).join(' > ').slice(0, 90)));
}
console.log('\n' + hit + '/' + CASES.length + ' questions have a right note in the top 5');
// the reader's alphabet (6 Dec 2026): Hinglish in Latin letters, and the guard that asks again when another script slips in
const { latinOnly, otherScript } = await import(process.cwd() + '/api/ask.js');
const alpha = [latinOnly('kitna kharcha aayega?'), latinOnly('¿Cuánto cuesta?'), !latinOnly('कितना खर्चा?'), otherScript('bशarte sabhi') === 1, otherScript('Asakusa (浅草), café') === 0];
if (alpha.some(x => !x)) { console.log('FAIL alphabet checks', alpha); process.exit(1); }
console.log('alphabet checks ok');
// booking buttons (9 Dec 2026, cherry blossom audit): the previous question's button carries over to a short follow-up only
const { offerFor } = await import(process.cwd() + '/api/ask.js');
const OFF = [
  ['How far ahead should I book hotels for cherry blossom season, and are prices higher?', 'How long is Tokyo to Kyoto by Shinkansen?', 'japan', null],
  ['how much is it?', 'How long is Tokyo to Kyoto by Shinkansen?', 'japan', 'shinkansen'],
  ['When is cherry blossom season in Japan?', '', 'japan', null],
  ['What are the best night cherry blossom spots in Kyoto and Osaka for families?', 'Should I rent a car for the trip?', 'japan', null],
  ['is it cheaper?', 'How do I get from Narita to Ueno on the Skyliner?', 'narita', 'skyliner'],
  ['Where can I store my luggage at Kyoto Station?', '', 'japan', 'bags'],
  // B360 (17 Dec 2026): hotel questions in Tokyo and Hakuba get our own where-to-stay pages; visa stays do not
  ['Where should I stay in Shinjuku?', '', 'japan', 'hotel'],
  ['Any good hotels near Tokyo Station?', '', 'japan', 'hotel'],
  ['Is Shiodome a good area to stay for Haneda?', '', 'japan', 'hotel'],
  ['Which area of Hakuba should we stay in for skiing?', '', 'japan', 'hakubastay'],
  ['Is there a lodge near Happo-one?', '', 'japan', 'hakubastay'],
  ['How long can I stay in Japan without a visa?', '', 'japan', null],
  // B370 (18 Dec 2026): restaurant questions in Shinjuku and Hakuba get our where-to-eat pages
  ['Where should we eat in Shinjuku tonight?', '', 'japan', 'shinjukueat'],
  ['Best ramen near Golden Gai?', '', 'japan', 'shinjukueat'],
  ['Any good restaurants in Hakuba for dinner?', '', 'japan', 'hakubaeat'],
  ['Is there soba near Happo?', '', 'japan', 'hakubaeat'],
  ['Are there food tours in Shinjuku?', '', 'japan', 'tour'],
  // guided multi-day tours (9 Dec 2026, D80)
  ['Would a guided tour be easier?', 'About a week', 'japan', 'multitour'],
  ['Are there package tours of Japan?', '', 'japan', 'multitour'],
  ["I don't want to plan everything myself, what are my options?", '', 'japan', 'multitour'],
  ['What is the easiest way to see Japan for a first timer?', '', 'japan', 'multitour'],
  ['Tokyo day tours?', '', 'japan', 'tour'],
  ['10 days in Japan for a family of 4 in April', '', 'japan', 'plan'],
  // 15 Dec 2026: the cost question a reader from India asks on the cherry blossom page gets the trip cost calculator
  ['How much does a cherry blossom trip to Japan cost from India in rupees?', '', 'japan', 'budget'],
  ['How much does a day trip to Nara cost?', '', 'japan', 'tour'],
];
const offBad = OFF.filter(([q, p, t, want]) => ((offerFor(q, p, t) || {}).id || null) !== want);
if (offBad.length) { console.log('FAIL booking buttons', offBad.map(x => x[0])); process.exit(1); }
console.log('booking button checks ok (' + OFF.length + ')');
