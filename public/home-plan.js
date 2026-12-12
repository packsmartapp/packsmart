
(function(){
'use strict';
window.PS_PLAN_V2=true;
var IC={"pack": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\" focusable=\"false\"><path d=\"M24 18v-5a3 3 0 0 1 3-3h10a3 3 0 0 1 3 3v5\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"10\" y=\"18\" width=\"44\" height=\"34\" rx=\"6\" fill=\"#e9a77a\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M22 18v34M42 18v34\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"20\" cy=\"56\" r=\"2.5\" fill=\"#1f2937\"/><circle cx=\"44\" cy=\"56\" r=\"2.5\" fill=\"#1f2937\"/></svg>", "days": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\" focusable=\"false\"><rect x=\"10\" y=\"14\" width=\"44\" height=\"40\" rx=\"5\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M10 26h44\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\"/><path d=\"M10 14h44v12H10z\" fill=\"#e94560\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M22 8v10M42 8v10\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M20 36h6M30 36h6M40 36h4M20 45h6M30 45h6\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "brief": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\" focusable=\"false\"><rect x=\"15\" y=\"8\" width=\"34\" height=\"48\" rx=\"5\" fill=\"#3f6fb8\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"32\" cy=\"27\" r=\"9\" fill=\"#f2c94c\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M23 27h18M32 18c-4 5-4 13 0 18M32 18c4 5 4 13 0 18\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M24 45h16\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "custom": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\" focusable=\"false\"><path d=\"M8 14h48v28H30l-12 10v-10H8z\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M18 24h28M18 32h18\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "do": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\" focusable=\"false\"><path d=\"M8 22L32 8l24 14z\" fill=\"#e9a77a\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M12 22h40M10 54h44M12 48h40\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M18 26v20M28 26v20M36 26v20M46 26v20\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "stay": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\" focusable=\"false\"><path d=\"M10 30L32 12l22 18\" fill=\"#e94560\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M14 28v26h36V28\" fill=\"#f7e1b5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M27 54V40h10v14\" fill=\"#9fc0e0\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "travel": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\" focusable=\"false\"><path d=\"M30 8c3 0 4 3 4 6v12l20 12v5l-20-6v12l6 5v4l-10-3-10 3v-4l6-5V37l-20 6v-5l20-12V14c0-3 1-6 4-6z\" fill=\"#9fc0e0\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "remind": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\" focusable=\"false\"><circle cx=\"32\" cy=\"32\" r=\"23\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M32 18v14l10 6\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"32\" cy=\"32\" r=\"2.5\" fill=\"#1f2937\"/></svg>", "safe": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\" focusable=\"false\"><circle cx=\"32\" cy=\"32\" r=\"22\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"32\" cy=\"32\" r=\"22\" fill=\"none\" stroke=\"#e94560\" stroke-width=\"9\" stroke-dasharray=\"11.5 11.5\"/><circle cx=\"32\" cy=\"32\" r=\"22\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"32\" cy=\"32\" r=\"10\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "money": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\" focusable=\"false\"><ellipse cx=\"26\" cy=\"46\" rx=\"16\" ry=\"6\" fill=\"#f2c94c\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M10 38v8M42 38v8\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><ellipse cx=\"26\" cy=\"38\" rx=\"16\" ry=\"6\" fill=\"#f7d878\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"44\" cy=\"22\" r=\"13\" fill=\"#f2c94c\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M44 15v14M40 18h6a3 3 0 0 1 0 6h-4a3 3 0 0 0 0 6\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "book": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\" focusable=\"false\"><path d=\"M8 20h48v8a4 4 0 0 0 0 8v8H8v-8a4 4 0 0 0 0-8z\" fill=\"#f2c94c\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M40 20v24\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-dasharray=\"3 4\"/><path d=\"M16 30h16M16 36h10\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "other": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\" focusable=\"false\"><path d=\"M32 58S12 36 12 24a20 20 0 0 1 40 0c0 12-20 34-20 34z\" fill=\"#e94560\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"32\" cy=\"24\" r=\"7\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "sun": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\" focusable=\"false\"><circle cx=\"32\" cy=\"32\" r=\"11\" fill=\"#f2c94c\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M49.0 32.0L57.0 32.0\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M44.0 44.0L49.7 49.7\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M32.0 49.0L32.0 57.0\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M20.0 44.0L14.3 49.7\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M15.0 32.0L7.0 32.0\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M20.0 20.0L14.3 14.3\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M32.0 15.0L32.0 7.0\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M44.0 20.0L49.7 14.3\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "umbrella": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\" focusable=\"false\"><path d=\"M6 32a26 22 0 0 1 52 0z\" fill=\"#9fc0e0\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M32 32v18a5 5 0 0 1-10 0\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M32 6v4\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "snow": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\" focusable=\"false\"><circle cx=\"32\" cy=\"32\" r=\"24\" fill=\"#e6f0fb\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M16.0 32.0L48.0 32.0\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M24.0 18.1L40.0 45.9\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M40.0 18.1L24.0 45.9\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"32\" cy=\"32\" r=\"3\" fill=\"#3f6fb8\"/></svg>", "phone": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\" focusable=\"false\"><rect x=\"18\" y=\"6\" width=\"28\" height=\"52\" rx=\"6\" fill=\"#9fc0e0\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"22\" y=\"13\" width=\"20\" height=\"32\" rx=\"2\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"32\" cy=\"51\" r=\"2.5\" fill=\"#1f2937\"/></svg>", "walk": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\" focusable=\"false\"><path d=\"M14 42c0-12 4-26 14-26 8 0 9 8 7 14-2 7-1 9 4 11 6 2 9 4 9 8 0 4-3 5-8 5H20c-4 0-6-4-6-12z\" fill=\"#e9a77a\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M14 48h34\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>", "help": "<svg viewBox=\"0 0 64 64\" width=\"100%\" height=\"100%\" aria-hidden=\"true\" focusable=\"false\"><circle cx=\"32\" cy=\"32\" r=\"22\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"32\" cy=\"32\" r=\"22\" fill=\"none\" stroke=\"#e94560\" stroke-width=\"9\" stroke-dasharray=\"11.5 11.5\"/><circle cx=\"32\" cy=\"32\" r=\"22\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"32\" cy=\"32\" r=\"10\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/></svg>"},DESTS=[[["tokyo"], "/images/scenes/shibuya-scramble.svg", "Tokyo Station guide", "/blog/tokyo-station-guide"], [["narita airport"], "/images/scenes/passport-arrival.svg", "Narita Airport guide", "/blog/narita-airport-guide"], [["haneda airport"], "/images/scenes/passport-arrival.svg", "Haneda Airport guide", "/blog/haneda-airport-guide"], [["kamakura"], "/images/scenes/kamakura-daibutsu.svg", "Kamakura day trip", "/blog/kamakura-day-trip"], [["nikko"], "/images/scenes/nikko-shinkyo.svg", "Nikko day trip", "/blog/nikko-day-trip"], [["hakone"], "/images/scenes/hakone-ropeway.svg", "Hakone day trip", "/blog/hakone-day-trip"], [["mt fuji"], "/images/scenes/fuji-lake.svg", "Mt Fuji day trips", "/blog/mt-fuji-day-trip"], [["kusatsu onsen"], "/images/scenes/kusatsu-yubatake.svg", "Kusatsu Onsen in winter", "/blog/kusatsu-onsen"], [["snow monkey park"], "/images/scenes/snow-monkeys.svg", "Jigokudani Snow Monkey Park", "/blog/jigokudani-snow-monkey-park"], [["hakuba"], "/images/scenes/alps-snow.svg", "Hakuba in winter", "/blog/hakuba"], [["matsumoto"], "/images/scenes/matsumoto-night.svg", "Matsumoto Castle", "/blog/matsumoto-castle"], [["kamikochi"], "/images/scenes/kamikochi-kappabashi.svg", "Kamikochi in spring", "/blog/kamikochi-spring"], [["alpine route"], "/images/scenes/snow-wall.svg", "Tateyama Kurobe Alpine Route", "/blog/tateyama-kurobe-alpine-route"], [["takayama"], "/images/scenes/old-town-dusk.svg", "Takayama Station guide", "/blog/takayama-station-guide"], [["shirakawa-go"], "/images/scenes/gassho-snow.svg", "Shirakawa-go", "/blog/shirakawa-go"], [["kanazawa"], "/images/scenes/tsuzumi-dusk.svg", "Kanazawa Station guide", "/blog/kanazawa-station-guide"], [["fukui dinosaur museum"], "/images/scenes/dino-dome.svg", "Fukui Dinosaur Museum day trip", "/blog/fukui-dinosaur-museum"], [["nagoya"], "/images/scenes/nagoya-castle-dusk.svg", "Nagoya Station guide", "/blog/nagoya-station-guide"], [["kyoto"], "/images/scenes/inari-bamboo.svg", "Kyoto travel guide", "/blog/kyoto-travel-guide"], [["nara"], "/images/scenes/nara-deer-pagoda.svg", "Nara day trip", "/blog/nara-day-trip"], [["osaka"], "/images/scenes/shinkansen-night.svg", "Osaka travel guide", "/blog/osaka-travel-guide"], [["kansai airport"], "/images/scenes/passport-arrival.svg", "Kansai Airport guide", "/blog/kansai-airport-guide"], [["arima onsen"], "/images/scenes/arima-kinsen.svg", "Arima Onsen", "/blog/arima-onsen"], [["himeji"], "/images/scenes/himeji-white.svg", "Himeji Castle day trip", "/blog/himeji-castle-day-trip"], [["kinosaki onsen"], "/images/scenes/kinosaki-willow.svg", "Kinosaki Onsen", "/blog/kinosaki-onsen"], [["hiroshima"], "/images/scenes/dome-dawn.svg", "Hiroshima Station guide", "/blog/hiroshima-station-guide"], [["miyajima"], "/images/scenes/torii.svg", "Hiroshima to Miyajima", "/blog/hiroshima-to-miyajima"], [["fukuoka (hakata)"], "/images/scenes/yatai.svg", "Hakata Station guide", "/blog/hakata-station-guide"], [["dazaifu"], "/images/scenes/plum-shrine.svg", "Dazaifu day trip", "/blog/dazaifu"], [["beppu"], "/images/scenes/onsen.svg", "Beppu Hells", "/blog/beppu-hells"], [["kumamoto"], "/images/scenes/castle-dawn.svg", "Kumamoto day trip", "/blog/kumamoto"], [["nagasaki"], "/images/scenes/harbour-night.svg", "Nagasaki day trip", "/blog/nagasaki-day-trip"], [["ginzan onsen"], "/images/scenes/ginzan-night.svg", "Ginzan Onsen in winter", "/blog/ginzan-onsen-winter"], [["hakodate"], "/images/scenes/hakodate-night.svg", "Hakodate travel guide", "/blog/hakodate-guide"], [["sapporo"], "/images/scenes/snowfes-odori.svg", "Sapporo Station guide", "/blog/sapporo-station-guide"], [["otaru"], "/images/scenes/otaru-canal.svg", "Otaru day trip", "/blog/otaru-day-trip"], [["new chitose airport"], "/images/scenes/passport-arrival.svg", "New Chitose Airport guide", "/blog/new-chitose-airport-guide"], [["okinawa"], "/images/scenes/okinawa-shisa.svg", "Okinawa travel guide", "/blog/okinawa-guide"], [["japan"], "/images/scenes/sakura-river.svg", "Japan hub", "/japan"], [["portugal", "lisbon", "porto", "sintra", "the algarve", "madeira"], "/images/scenes/lisbon-tram.svg", "Portugal guide", "/blog/portugal-travel-packing-guide"], [["spain", "barcelona", "madrid", "seville", "san sebastián", "mallorca"], "/images/scenes/seville-sunset.svg", "Spain guide", "/blog/spain-travel-packing-guide"], [["france", "paris", "nice", "provence", "lyon", "marseille", "alsace", "the loire"], "/images/scenes/paris-evening.svg", "France guide", "/blog/france-travel-packing-guide"], [["germany", "berlin", "munich", "hamburg", "cologne", "bavaria", "the black forest"], "/images/scenes/xmas-market.svg", "Germany guide", "/blog/germany-travel-packing-guide"], [["italy", "rome", "venice", "florence", "milan", "the amalfi coast"], "/images/scenes/florence-dusk.svg", "Italy guide", "/blog/italy-travel-packing-guide"], [["switzerland", "zurich", "lucerne", "interlaken", "zermatt", "geneva", "bern"], "/images/scenes/alpine-village.svg", "Switzerland guide", "/blog/switzerland-travel-packing-guide"], [["united kingdom", "london", "edinburgh", "manchester", "liverpool", "oxford", "cambridge", "the cotswolds", "uk", "england", "scotland", "britain"], "/images/scenes/london-dusk.svg", "United Kingdom guide", "/blog/uk-travel-packing-guide"], [["greece", "athens", "santorini", "mykonos", "crete", "rhodes", "corfu"], "/images/scenes/santorini-sunset.svg", "Greece guide", "/blog/greece-travel-packing-guide"], [["thailand", "bangkok", "phuket", "krabi", "chiang mai", "koh samui"], "/images/scenes/thai-temple.svg", "Thailand guide", "/blog/thailand-travel-packing-guide"], [["vietnam", "hanoi", "ha long bay", "hoi an", "ho chi minh city", "sapa"], "/images/scenes/hoian-halong.svg", "Vietnam guide", "/blog/vietnam-travel-packing-guide"], [["bali", "ubud", "seminyak", "uluwatu", "nusa penida", "indonesia"], "/images/scenes/bali-terraces.svg", "Bali guide", "/blog/bali-travel-packing-guide"], [["malaysia", "kuala lumpur", "penang", "langkawi", "melaka", "borneo"], "/images/scenes/kl-skyline.svg", "Malaysia guide", "/blog/malaysia-travel-packing-guide"], [["maldives", "malé", "north and south malé atolls", "baa atoll", "local islands"], "/images/scenes/maldives-lagoon.svg", "Maldives guide", "/blog/maldives-travel-packing-guide"], [["singapore", "marina bay", "chinatown", "little india", "kampong glam", "sentosa"], "/images/scenes/sg-marina.svg", "Singapore guide", "/blog/singapore-travel-packing-guide"], [["dubai", "downtown", "deira", "al fahidi", "dubai marina", "the desert", "uae", "united arab emirates", "abu dhabi"], "/images/scenes/dubai-creek.svg", "Dubai guide", "/blog/dubai-travel-packing-guide"], [["sri lanka", "colombo", "kandy", "sigiriya", "ella", "galle", "the south coast"], "/images/scenes/lk-sigiriya.svg", "Sri Lanka guide", "/blog/sri-lanka-travel-packing-guide"], [["azerbaijan", "old city", "flame towers", "the boulevard", "gobustan", "shahdag", "baku"], "/images/scenes/baku-flames.svg", "Azerbaijan guide", "/blog/baku-travel-packing-guide"], [["nepal", "kathmandu", "pokhara", "chitwan", "lumbini", "everest", "annapurna"], "/images/scenes/np-stupa.svg", "Nepal guide", "/blog/nepal-travel-packing-guide"], [["south korea", "seoul", "busan", "jeju", "gyeongju", "the dmz", "korea", "seoul", "busan"], "/images/scenes/kr-palace.svg", "South Korea guide", "/blog/south-korea-travel-packing-guide"], [["china", "beijing", "shanghai", "xi'an", "chengdu", "guilin", "hong kong"], "/images/scenes/cn-wall.svg", "China guide", "/blog/china-travel-packing-guide"], [["australia", "sydney", "melbourne", "the great barrier reef", "uluru", "perth", "tasmania"], "/images/scenes/au-harbour.svg", "Australia guide", "/blog/australia-travel-packing-guide"], [["new zealand", "auckland", "rotorua", "wellington", "queenstown", "milford sound"], "/images/scenes/nz-fiord.svg", "New Zealand guide", "/blog/new-zealand-travel-packing-guide"], [["usa", "new york", "washington dc", "miami", "las vegas", "grand canyon", "los angeles", "san francisco", "united states", "usa", "america"], "/images/scenes/us-nyc.svg", "USA guide", "/blog/usa-travel-packing-guide"], [["canada", "toronto", "niagara falls", "montreal", "quebec city", "vancouver", "banff", "lake louise"], "/images/scenes/ca-lake.svg", "Canada guide", "/blog/canada-travel-packing-guide"], [["mexico", "mexico city", "oaxaca", "cancún and the riviera maya", "puerto vallarta", "san miguel de allende"], "/images/scenes/mexico-pyramid.svg", "Mexico guide", "/blog/mexico-travel-packing-guide"], [["costa rica", "san josé", "arenal", "monteverde", "manuel antonio", "guanacaste", "caribbean coast"], "/images/scenes/cr-arenal.svg", "Costa Rica guide", "/blog/costa-rica-packing-list"]];
var SV={mail:'<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M4 7l8 6 8-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>',plus:'<svg viewBox="0 0 32 32" width="30" height="30" aria-hidden="true"><circle cx="16" cy="16" r="14" fill="#00C9A7"/><path d="M16 9v14M9 16h14" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>',send:'<svg viewBox="0 0 32 32" width="30" height="30" aria-hidden="true"><circle cx="16" cy="16" r="14" fill="#FFD166"/><path d="M8 15.5l15-6.5-4.5 15-3.5-5.5z" fill="#fff" stroke="#0f0f23" stroke-width="1.8" stroke-linejoin="round"/><path d="M15 18.5l8-9.5" stroke="#0f0f23" stroke-width="1.8"/></svg>'};
var KINDS=[['start',/starter plan/i,'Start here'],['pack',/packing/i,'Packing'],['days',/day[- ]by[- ]day|itinerary/i,'Day by day'],['brief',/briefing/i,'Briefing'],
['custom',/custom|etiquette/i,'Customs'],['do',/activit|things to do/i,'Things to do'],['stay',/hotel|accommodation|where to stay/i,'Stays'],
['travel',/travel day/i,'Travel day'],['remind',/reminder|timeline|week before/i,'Reminders'],['safe',/safety|health/i,'Safety'],
['money',/budget/i,'Budget'],['book',/essential/i,'Book']];
function kindOf(t){for(var i=0;i<KINDS.length;i++)if(KINDS[i][1].test(t))return KINDS[i];return ['other',null,t.length>22?t.slice(0,20)+'…':t];}
function esc(t){return String(t).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
var EMO=/^(?:[←-⯿☀-➿️‍⃣]|\uD83C[\uDC00-\uDFFF]|\uD83D[\uDC00-\uDFFF]|\uD83E[\uDD00-\uDFFF]|\s)+/;
function clean(t){return t.replace(EMO,'');}
function inl(t){
  t=t.replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>').replace(/(^|[\s(])\*([^*\s][^*]*?)\*(?=[\s).,:;!?]|$)/g,'$1<em>$2</em>');
  return t.replace(/\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)/g,function(m,a,u){
    if(/^https:\/\/(www\.)?packsmartapp\.com\//.test(u))return '<a href="'+u.replace(/^https:\/\/(www\.)?packsmartapp\.com/,'')+'">'+a+'</a>';
    return '<a href="'+u+'" target="_blank" rel="nofollow noopener sponsored">'+a+'</a> <small class="pv-pl">(partner link)</small>';});
}
var BOX=/^(☐|☑|✅|\[[ xX]?\])\s*/;
/* tabs come only from the plan's main headings: the shallowest heading level (1 to 3) used at least twice;
   deeper headings stay inside their tab; then parts of one kind merge into one tab and every "Day N" part goes
   into Day by day (owner, 12 Dec 2026: a 22-day plan had six Customs tabs and its days at the end of the row) */
function parse(md){
  var secs=[],cur=null,intro=[],L=String(md||'').replace(/\r/g,'').split('\n'),cnt={},top=0;
  L.forEach(function(r){var h=r.trim().match(/^(#{1,3})\s+\S/);if(h)cnt[h[1].length]=(cnt[h[1].length]||0)+1;});
  [1,2,3].some(function(v){if(cnt[v]>=2){top=v;return true;}});
  if(!top)[1,2,3].some(function(v){if(cnt[v]){top=v;return true;}});
  L.forEach(function(raw){
    var line=raw.trim();if(!line||/^([-*_])\1{2,}$/.test(line))return;
    var ind=raw.match(/^[ \t]*/)[0].replace(/\t/g,'    ').length,h=line.match(/^(#{1,6})\s+(.*)$/),row;
    if(h&&h[1].length===top){cur={title:clean(h[2].replace(/\*\*/g,'').trim()),rows:[]};secs.push(cur);return;}
    if(h&&h[1].length<top&&!cur)return;
    if(h)row={h:1,x:clean(h[2].replace(/\*\*/g,'').replace(/:\s*$/,''))};
    else if(/^\*\*[^*]+\*\*:?$/.test(line))row={h:1,x:clean(line.replace(/\*\*/g,'').replace(/:\s*$/,''))};
    else{var m=line.match(/^(?:[-*+•]|\d+[.)])\s+(.*)$/),x=m?m[1]:line,box=BOX.test(x);row={li:!!(m||box),x:x.replace(BOX,''),ind:ind};}
    (cur?cur.rows:intro).push(row);
  });
  var out=[],by={};
  secs.forEach(function(x){var k=kindOf(x.title)[0],to=null;
    if(k!=='days'&&DAY.test(x.title.replace(/\*\*/g,''))){to=by.days;if(!to){to={title:'Day-by-day itinerary',rows:[]};by.days=to;out.push(to);}}
    else if(k!=='other'&&by[k])to=by[k];
    if(to){to.rows.push({h:1,x:x.title});to.rows=to.rows.concat(x.rows);}else{out.push(x);by[k]=by[k]||x;}});
  return {intro:intro,secs:out};
}
function tree(rows){
  var out=[],st=null;
  rows.forEach(function(r){
    if(r.h){out.push(r);st=null;return;}
    if(!r.li){out.push({p:r.x});st=null;return;}
    var n={x:r.x,ind:r.ind,kids:[]};
    if(!st){var u={ul:[]};out.push(u);st=[{ind:-1,kids:u.ul}];}
    while(st.length>1&&st[st.length-1].ind>=r.ind)st.pop();
    st[st.length-1].kids.push(n);st.push(n);
  });
  return out;
}
function ul(ns,chk){return '<ul class="pv-ul'+(chk?' pv-chk':'')+'">'+ns.map(function(n){var t=inl(n.x);
  return '<li>'+(chk&&!n.kids.length?'<label><input type="checkbox"><span>'+t+'</span></label>':'<span>'+t+'</span>')+(n.kids.length?ul(n.kids,chk):'')+'</li>';}).join('')+'</ul>';}
function blocks(bs,chk){return bs.map(function(b){if(b.h)return '<h4>'+inl(b.x)+'</h4>';if(b.p!=null)return '<p>'+inl(b.p)+'</p>';return ul(b.ul,chk);}).join('');}
function expand(bs){var o=[];bs.forEach(function(b){
  if(b.ul&&b.ul.some(function(n){return n.kids.length;})){var loose=[];b.ul.forEach(function(n){
    if(n.kids.length){if(loose.length){o.push({ul:loose});loose=[];}o.push({h:1,x:clean(n.x.replace(/\*\*/g,'').replace(/:\s*$/,''))});o.push({ul:n.kids});}else loose.push(n);});
    if(loose.length)o.push({ul:loose});}else o.push(b);});return o;}
function groups(bs,chk){var g=[],c=null;bs.forEach(function(b){if(b.h){c={t:b.x,b:[]};g.push(c);}else{if(!c){c={t:'',b:[]};g.push(c);}c.b.push(b);}});
  if(g.length<2)return blocks(bs,chk);
  return '<div class="pv-grps">'+g.map(function(c){return '<div class="pv-grp">'+(c.t?'<h4>'+inl(c.t)+'</h4>':'')+blocks(c.b,chk)+'</div>';}).join('')+'</div>';}
var LAB=/^\*\*([^*]+?)\*\*\s*:?\s*([\s\S]*)$/;
function facts(bs){return bs.map(function(b){
  if(!b.ul)return blocks([b]);
  var ok=b.ul.length>1&&b.ul.every(function(n){return LAB.test(clean(n.x));});
  if(!ok)return ul(b.ul);
  return '<div class="pv-facts">'+b.ul.map(function(n){var m=clean(n.x).match(LAB);
    return '<div class="pv-fact"><b>'+inl(m[1].replace(/:\s*$/,''))+'</b><span>'+inl(m[2].replace(/^:\s*/,''))+'</span>'+(n.kids.length?ul(n.kids):'')+'</div>';}).join('')+'</div>';}).join('');}
var DAY=/^(Days?\s+\d+(?:\s*[-–&]\s*\d+)?)\s*(?:\(([^)]*)\))?\s*[:\-–—]?\s*([\s\S]*)$/i;
function days(bs){
  var flat=[];bs.forEach(function(b){if(b.h)flat.push(b.x);else if(b.p!=null)flat.push(b.p);else b.ul.forEach(function w(n){flat.push(n.x);n.kids.forEach(w);});});
  var pre=[],ds=[],d=null;
  flat.forEach(function(t){var m=clean(t).replace(/\*\*/g,'').match(DAY);
    if(m){d={n:m[1],date:m[2]||'',title:m[3]||'',s:[]};ds.push(d);return;}
    (d?d.s:pre).push(t);});
  if(ds.length<2)return blocks(bs);
  return pre.map(function(p){return '<p>'+inl(p)+'</p>';}).join('')+'<div class="pv-days">'+ds.map(function(d,i){
    return '<div class="pv-day" data-day="'+i+'"><h4 class="pv-dh"><span class="pv-dn">'+esc(d.n)+(d.date?' · '+esc(d.date):'')+'</span>'+inl(d.title.replace(/:\s*$/,''))+'</h4><ul class="pv-slots">'+
      d.s.map(function(s){var c=clean(s),m=c.match(LAB),k=m?m[1].replace(/:\s*$/,''):'',
        key=/morning|breakfast/i.test(k)?'m':/afternoon|lunch/i.test(k)?'a':/evening|night|dinner/i.test(k)?'e':/tip/i.test(k)?'t':'o';
        return '<li class="pv-s pv-s'+key+'">'+(k?'<b>'+inl(k)+'</b>':'')+'<span>'+inl(m?m[2]:c)+'</span></li>';}).join('')+'</ul></div>';}).join('')+'</div>';
}
var CHEV='<svg class="result-card-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>';
function card(sec){
  var k=kindOf(sec.title)[0],bs=tree(sec.rows),body;
  if(k==='pack'||k==='remind')body=groups(expand(bs),1);
  else if(k==='days')body=days(bs);
  else if(k==='brief'||k==='custom'||k==='safe'||k==='travel'||k==='money')body=facts(bs);
  else if(k==='do'||k==='stay'||k==='book')body=groups(expand(bs));
  else body=blocks(bs);
  return '<div class="result-card open pv-sec" data-pv="'+k+'"><div class="result-card-header" onclick="this.parentElement.classList.toggle(\'open\')"><h3 class="result-card-title">'+inl(sec.title)+'</h3>'+CHEV+'</div><div class="result-card-body">'+body+'</div></div>';
}
function val(id){var e=document.getElementById(id);return e?e.value:'';}
window.mdToHtml=function(md){
  var p=parse(md),mode=(document.querySelector('.mode-btn.active')||{dataset:{}}).dataset.v||'';
  var meta='<div class="pv-meta" hidden data-dest="'+esc(val('destination'))+'" data-start="'+esc(val('startDate'))+'" data-end="'+esc(val('endDate'))+'" data-ad="'+esc(val('adults'))+'" data-kid="'+esc(val('kids'))+'" data-mode="'+esc(mode)+'"></div>';
  document.body.classList.add('pv-has-plan');
  var sg=window.PV_SIG;window.PV_SIG=null;try{if(sg&&sg.sig)localStorage.setItem('pv_md',JSON.stringify({md:md,sig:sg.sig,trip:sg.trip,ts:Date.now()}));else localStorage.removeItem('pv_md');}catch(e){}
  return meta+(p.intro.length?'<div class="pv-intro">'+blocks(tree(p.intro))+'</div>':'')+p.secs.map(card).join('');
};

/* ---------- the view around the plan ---------- */
var R=document.getElementById('results'),B=document.getElementById('resBody');
if(!R||!B)return;
var top,tabs,foot,fx,toast,cur=0,list=[],wxFor='';
function el(tag,cls,html){var e=document.createElement(tag);if(cls)e.className=cls;if(html!=null)e.innerHTML=html;return e;}
function say(m){if(!toast){toast=el('div','pv-toast');toast.setAttribute('role','status');document.body.appendChild(toast);}toast.textContent=m;toast.classList.add('on');clearTimeout(say.t);say.t=setTimeout(function(){toast.classList.remove('on');},2400);}
function pd(s){var m=/^(\d{4})-(\d\d)-(\d\d)$/.exec(s||'');return m?new Date(+m[1],m[2]-1,+m[3]):null;}
function fmt(d,y){return d.toLocaleDateString('en-GB',y?{day:'numeric',month:'short',year:'numeric'}:{day:'numeric',month:'short'});}
function findDest(t){t=(t||'').toLowerCase();for(var i=0;i<DESTS.length;i++)for(var j=0;j<DESTS[i][0].length;j++){var k=DESTS[i][0][j];
  if(new RegExp('(^|[^a-z])'+k.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'([^a-z]|$)').test(t))return DESTS[i];}return null;}
function save(){try{var s=JSON.parse(localStorage.getItem('ps_plan')||'null');if(s){s.html=B.innerHTML;localStorage.setItem('ps_plan',JSON.stringify(s));}}catch(e){}}
/* a place typed in lower case shows capitalised ("london" -> "London"); anything else as typed */
function capName(t){return t===t.toLowerCase()?t.replace(/(^|[\s,(\/-])([a-z])/g,function(m,x,y){return x+y.toUpperCase();}):t;}
function header(){
  var m=B.querySelector('.pv-meta'),d=m?m.dataset:{},dest=(document.getElementById('resDest').textContent||d.dest||'').trim();
  var s=pd(d.start),e=pd(d.end),bits=[];
  if(s&&e){var n=Math.round((e-s)/864e5)+1;bits.push(fmt(s)+' – '+fmt(e,1),n+(n===1?' day':' days'));}
  if(d.ad){var a=+d.ad||0,k=+d.kid||0;bits.push(a+(a===1?' adult':' adults')+(k?', '+k+(k===1?' kid':' kids'):''));}
  if(d.mode)bits.push({flight:'Flying',car:'Road trip',bus:'By bus',train:'By train',boat:'By boat'}[d.mode]||'');
  var hit=findDest(dest),chips='';
  if(s){var today=new Date();today.setHours(0,0,0,0);var g=Math.round((s-today)/864e5);
    if(g>1)chips+='<span class="pv-chip pv-hot">'+IC.days+'Leaves in '+g+' days</span>';else if(g===1)chips+='<span class="pv-chip pv-hot">'+IC.days+'Leaves tomorrow</span>';else if(g===0)chips+='<span class="pv-chip pv-hot">'+IC.days+'Leaves today</span>';}
  chips+='<button type="button" class="pv-chip pv-mailc">'+SV.mail+'Email me this plan</button>';
  chips+='<span class="pv-chip pv-wx" hidden></span><button type="button" class="pv-chip pv-fxb">'+IC.money+'Money converter</button>';
  if(hit)chips+='<a class="pv-chip" href="'+hit[3]+'?src=plan">'+IC.book+'Our '+esc(hit[2])+' →</a>';
  top.innerHTML='<div class="pv-top-t"><p class="pv-eye">Your trip plan</p><h2>'+esc(capName(dest))+'</h2><p class="pv-meta-l">'+esc(bits.filter(Boolean).join(' · '))+'</p><div class="pv-chips">'+chips+'</div></div>'+
    '<div class="pv-top-p'+(hit?'':' pv-none')+'">'+(hit?'<img src="'+hit[1]+'" alt="">':'')+'</div>';
  top.querySelector('.pv-mailc').addEventListener('click',function(){try{gtag('event','plan_action',{action:'mailchip'});}catch(x){}
    var c=foot.querySelector('.pv-nx-l');c.scrollIntoView({behavior:'smooth',block:'center'});setTimeout(function(){var i=document.getElementById('pvMail');if(i)i.focus({preventScroll:true});},450);});
  top.querySelector('.pv-fxb').addEventListener('click',function(){fx.classList.toggle('on');if(fx.classList.contains('on'))fx.querySelector('input').focus();});
  if(dest&&wxFor!==dest){wxFor=dest;fetch('/api/weather?city='+encodeURIComponent(dest.split(',')[0])).then(function(r){return r.json();}).then(function(j){
    if(!j||!j.success||!j.weather)return;var w=j.weather,t=(w.description||'').toLowerCase(),ic=/rain|drizzle|storm|shower/.test(t)?IC.umbrella:/snow|sleet/.test(t)?IC.snow:IC.sun;
    var c=top.querySelector('.pv-wx');if(!c)return;c.innerHTML=ic+Math.round(w.temp)+'°C now · '+esc(w.description||'');c.hidden=false;}).catch(function(){});}
  var hc=top.querySelector('.pv-wx');if(hc&&hc.innerHTML)hc.hidden=false;
}
function fxBox(){
  fx=el('div','pv-fx');var opts=document.getElementById('currency').innerHTML.replace(/ selected/g,'');
  fx.innerHTML='<div><label for="pvFxA">Amount</label><input id="pvFxA" type="number" min="0" step="any" value="100"></div>'+
    '<div><label for="pvFxF">From</label><select id="pvFxF">'+opts+'</select></div><div><label for="pvFxT">To</label><select id="pvFxT">'+opts+'</select></div>'+
    '<output id="pvFxO" aria-live="polite"></output><small>Rates from a public exchange rate feed, for a rough idea only.</small>';
  var A=fx.querySelector('#pvFxA'),F=fx.querySelector('#pvFxF'),T=fx.querySelector('#pvFxT'),O=fx.querySelector('#pvFxO'),cache={};
  F.value=val('currency')||'USD';T.value=F.value==='EUR'?'USD':'EUR';
  function run(){var f=F.value,t=T.value,a=parseFloat(A.value);if(!(a>=0)){O.textContent='';return;}
    function show(r){O.textContent='= '+(a*r[t]).toLocaleString('en-GB',{maximumFractionDigits:2})+' '+t;}
    if(cache[f]){show(cache[f]);return;}O.textContent='…';
    fetch('https://api.exchangerate-api.com/v4/latest/'+f).then(function(r){return r.json();}).then(function(j){if(j&&j.rates){cache[f]=j.rates;show(j.rates);}else O.textContent='No rate right now';}).catch(function(){O.textContent='No rate right now';});}
  [A,F,T].forEach(function(x){x.addEventListener('input',run);x.addEventListener('change',run);});
  fx.run=run;return fx;
}
function act(i,user){
  if(!list.length)return;cur=Math.max(0,Math.min(list.length-1,i));
  list.forEach(function(c,j){c.el.classList.toggle('pv-cur',j===cur);c.tab.setAttribute('aria-selected',j===cur?'true':'false');c.tab.tabIndex=j===cur?0:-1;});
  var intro=B.querySelector('.pv-intro');if(intro)intro.classList.toggle('pv-show',cur===0);
  var c=list[cur],row=c.tab.parentNode;row.scrollTo({left:Math.max(0,c.tab.offsetLeft-row.offsetLeft-40),behavior:user?'smooth':'auto'});
  dayNav(c.el);
  var p=foot.querySelector('.pv-prev'),n=foot.querySelector('.pv-next2');
  p.hidden=cur===0;n.hidden=cur===list.length-1;
  if(cur>0)p.textContent='← '+list[cur-1].label;if(cur<list.length-1)n.textContent='Next: '+list[cur+1].label+' →';
  if(user){var y=fx.getBoundingClientRect().bottom+window.scrollY-60;if(window.scrollY>y+4)window.scrollTo({top:y,behavior:'smooth'});}
  try{gtag('event','plan_tab',{tab:c.kind});}catch(e){}
}
function dayNav(card){
  var dn=tabs.querySelector('.pv-dnav'),box=card.querySelector('.pv-days');
  if(!box){dn.classList.remove('on');return;}
  var ds=[].slice.call(box.querySelectorAll('.pv-day')),row=dn.querySelector('.pv-drow');
  row.innerHTML=ds.map(function(d,i){var n=d.querySelector('.pv-dn'),t=(n?n.textContent:'Day '+(i+1)).split(' · ');
    return '<button type="button" class="pv-dc" data-i="'+i+'">'+esc(t[0])+(t[1]?'<small>'+esc(t[1])+'</small>':'')+'</button>';}).join('');
  dn.classList.add('on');
  function mark(){var w=ds[0].offsetWidth+14,i=Math.round(box.scrollLeft/w);[].forEach.call(row.children,function(b,j){b.classList.toggle('on',j===i);});
    var on=row.children[i];if(on)row.scrollLeft=Math.max(0,on.offsetLeft-row.offsetLeft-40);}
  function go(i){i=Math.max(0,Math.min(ds.length-1,i));box.scrollTo({left:ds[i].offsetLeft-box.offsetLeft,behavior:'smooth'});}
  row.onclick=function(e){var b=e.target.closest('.pv-dc');if(b)go(+b.dataset.i);};
  dn.querySelector('.pv-dl').onclick=function(){go(Math.round(box.scrollLeft/(ds[0].offsetWidth+14))-1);};
  dn.querySelector('.pv-dr').onclick=function(){go(Math.round(box.scrollLeft/(ds[0].offsetWidth+14))+1);};
  box.onscroll=function(){clearTimeout(box._t);box._t=setTimeout(mark,60);};
  setTimeout(mark,30);
}
function counts(){
  list.forEach(function(c){var all=c.el.querySelectorAll('.pv-chk input'),i=c.tab.querySelector('i');
    if(!all.length){if(i)i.remove();return;}var n=c.el.querySelectorAll('.pv-chk input:checked').length;
    if(!i){i=el('i');c.tab.appendChild(i);}i.textContent=n+'/'+all.length;});
}
/* "Email me this plan" (api/email-chat.js kind 'plan'): only a plan this browser got from the planner, with its signature */
function kept(){try{var k=JSON.parse(localStorage.getItem('pv_md')||'null');return k&&k.sig&&Date.now()-k.ts<864e5?k:null;}catch(e){return null;}}
function mail(e){
  e.preventDefault();var f=e.target,inp=f.querySelector('input'),btn=f.querySelector('button'),st=foot.querySelector('.pv-mail-s'),k=kept();
  st.className='pv-mail-s';
  if(!inp.checkValidity()||!inp.value.trim()){st.textContent='Please check your email address.';st.classList.add('pv-bad');inp.focus();return;}
  if(!k){st.textContent='Please make this plan again, then you can email it to yourself.';st.classList.add('pv-bad');return;}
  btn.disabled=true;st.textContent='Sending…';
  fetch('/api/email-chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({kind:'plan',email:inp.value.trim(),plan:k.md,sig:k.sig,trip:k.trip})})
    .then(function(r){return r.json().catch(function(){return {ok:false};});})
    .then(function(j){if(j&&j.ok){st.textContent='Sent to '+inp.value.trim()+'. If it is not there in a few minutes, look in spam or promotions.';st.classList.add('pv-good');
        var y=foot.querySelector('.pv-yes');if(y.dataset.to!==inp.value.trim()){y.dataset.to=inp.value.trim();y.classList.remove('pv-done');y.querySelector('.pv-yes-s').textContent='';y.querySelector('.pv-yesb').disabled=false;}y.hidden=false;
        try{gtag('event','plan_email',{step:'sent'});}catch(x){}try{if(window.fbq)fbq('trackCustom','EmailSent',{kind:'plan'});}catch(x){}}
      else{st.textContent=(j&&j.error)||'Sorry, the email could not be sent. Please try again later.';st.classList.add('pv-bad');}})
    .catch(function(){st.textContent='Sorry, the email could not be sent. Please try again later.';st.classList.add('pv-bad');})
    .then(function(){btn.disabled=false;});
}
/* "Want reminders for this trip? Yes please": a separate yes after the plan email (D58); MailerLite "Trip planner · reminders" */
function yes(){
  var y=foot.querySelector('.pv-yes'),btn=y.querySelector('.pv-yesb'),st=y.querySelector('.pv-yes-s'),k=kept();if(!k||!y.dataset.to)return;
  btn.disabled=true;st.className='pv-yes-s';st.textContent='One moment…';
  fetch('/api/email-chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({kind:'plan',update:true,tips:true,email:y.dataset.to,plan:k.md,sig:k.sig,trip:k.trip})})
    .then(function(r){return r.json().catch(function(){return {ok:false};});})
    .then(function(j){if(j&&j.ok){y.classList.add('pv-done');st.textContent='Done. We will email you before you leave'+(k.trip&&k.trip.d?' for '+k.trip.d.split(',')[0]:'')+'.';
        try{gtag('event','plan_tips_yes');}catch(x){}try{if(window.fbq)fbq('track','Lead',{content_name:'plan'});}catch(x){}}
      else{btn.disabled=false;st.textContent=(j&&j.error)||'Sorry, that did not work. Please try again.';st.classList.add('pv-bad');}})
    .catch(function(){btn.disabled=false;st.textContent='Sorry, that did not work. Please try again.';st.classList.add('pv-bad');});
}
/* "Send the planner to a friend": the empty planner, never this plan */
function FRIEND_URL(){var o=location.origin;return (/^https:\/\/(www\.packsmartapp\.com|packsmart-[a-z0-9-]+-packsmartapps-projects\.vercel\.app)$/.test(o)?o:'https://www.packsmartapp.com')+'/?src=planner_friend#plan';}
var FRIEND_TXT='I planned my trip on PackSmart. Tell it where you are going and it makes a day-by-day plan in about a minute. No sign-up.';
function copyTxt(t,ok){if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(function(){say(ok);},function(){say('Copy this: '+t);});else say('Copy this: '+t);}
function friend(){
  var u=FRIEND_URL(),box=foot.querySelector('.pv-fr');
  if(navigator.share){navigator.share({title:'PackSmart trip planner',text:FRIEND_TXT,url:u}).then(function(){try{gtag('event','plan_friend',{via:'sheet'});}catch(x){}},function(){});return;}
  var wa=box.querySelector('.pv-wa');wa.href='https://wa.me/?text='+encodeURIComponent(FRIEND_TXT+' '+u);
  wa.onclick=function(){try{gtag('event','plan_friend',{via:'wa'});}catch(x){}};
  box.hidden=!box.hidden;
}
function build(){
  if(!top){
    top=el('div','pv-top');fxBox();tabs=el('div','pv-tabs');
    tabs.innerHTML='<div class="pv-tabrow" role="tablist" aria-label="Parts of your plan"></div><div class="pv-dnav"><button type="button" class="pv-da pv-dl" aria-label="Previous day">‹</button><div class="pv-drow"></div><button type="button" class="pv-da pv-dr" aria-label="Next day">›</button></div>';
    foot=el('div','pv-foot');
    foot.innerHTML='<div class="pv-pn"><button type="button" class="pv-prev"></button><span></span><button type="button" class="pv-next2"></button></div>'+
      '<div class="pv-nx">'+
      '<div class="pv-nx-l"><div class="pv-hi"><img src="/favicon-v2-192.png" alt="" width="48" height="48"><p><b class="pv-hi-t">Your plan is ready.</b> Want it in your inbox, so it is with you on the trip?</p></div>'+
      '<form class="pv-mail" novalidate><label class="pv-sr" for="pvMail">Your email address</label><input id="pvMail" type="email" autocomplete="email" inputmode="email" placeholder="Your email address" required>'+
      '<button type="submit" class="pv-mailb">'+SV.mail+'<span>Email me this plan</span></button></form>'+
      '<p class="pv-mail-s" role="status" aria-live="polite"></p>'+
      '<div class="pv-yes" hidden><p><b>Want reminders for this trip?</b> A few short emails before you leave, timed to your dates. Stop them any time.</p>'+
      '<button type="button" class="pv-yesb">Yes please</button><p class="pv-yes-s" role="status" aria-live="polite"></p></div>'+
      '<p class="pv-small">One email with this plan. We don\'t add you to anything. <a href="/privacy-policy#plan-email-privacy">Privacy</a></p>'+
      '<button type="button" class="pv-edit" data-a="edit">Change details</button></div>'+
      '<div class="pv-nx-r">'+
      '<button type="button" class="pv-big pv-again" data-a="new"><span class="pv-bi">'+SV.plus+'</span><span class="pv-bt"><b>Plan another trip</b><small>A new plan for you, in about a minute</small></span></button>'+
      '<button type="button" class="pv-big pv-friend" data-a="friend"><span class="pv-bi">'+SV.send+'</span><span class="pv-bt"><b>Send the planner to a friend</b><small>An empty planner for their own trip. No sign-up.</small></span></button>'+
      '<div class="pv-fr" hidden><a class="pv-act pv-wa" target="_blank" rel="noopener">WhatsApp</a><button type="button" class="pv-act" data-a="frcopy">Copy link</button></div>'+
      '</div></div>';
    B.parentNode.insertBefore(top,B);B.parentNode.insertBefore(fx,B);B.parentNode.insertBefore(tabs,B);B.parentNode.insertBefore(foot,B.nextSibling);
    foot.querySelector('.pv-prev').onclick=function(){act(cur-1,1);};foot.querySelector('.pv-next2').onclick=function(){act(cur+1,1);};
    foot.querySelector('.pv-mail').addEventListener('submit',mail);foot.querySelector('.pv-yesb').addEventListener('click',yes);
    foot.querySelector('.pv-nx').addEventListener('click',function(e){var b=e.target.closest('[data-a]');if(!b)return;var a=b.dataset.a;
      try{gtag('event','plan_action',{action:a});}catch(x){}
      if(a==='friend')friend();
      else if(a==='frcopy')copyTxt(FRIEND_URL(),'Link copied');
      else if(a==='edit')back(false);else if(a==='new')back(true);});
    tabs.querySelector('.pv-tabrow').addEventListener('keydown',function(e){if(e.key==='ArrowRight'){act(cur+1,1);list[cur].tab.focus();}else if(e.key==='ArrowLeft'){act(cur-1,1);list[cur].tab.focus();}});
    B.addEventListener('change',function(e){var x=e.target;if(!x.matches||!x.matches('.pv-chk input'))return;x.toggleAttribute('checked',x.checked);counts();save();});
  }
  var cards=[].slice.call(B.children).filter(function(c){return c.classList.contains('result-card');});
  if(!cards.length){R.classList.remove('pv-on');B.classList.remove('pv-tabbed');return;}
  R.classList.add('pv-on');B.classList.add('pv-tabbed');header();
  var dn=(document.getElementById('resDest').textContent||'').trim().split(',')[0];foot.querySelector('.pv-hi-t').textContent=dn?'Your '+capName(dn)+' plan is ready.':'Your plan is ready.';
  var row=tabs.querySelector('.pv-tabrow');row.innerHTML='';
  list=cards.map(function(c,i){var t=(c.querySelector('.result-card-title')||{}).textContent||'',k=c.dataset.pv||kindOf(t)[0],label=kindOf(t)[2];
    KINDS.forEach(function(x){if(x[0]===k)label=x[2];});c.classList.add('open');
    var b=el('button','pv-tab',(IC[k]||IC.other)+'<span>'+esc(label)+'</span>');b.type='button';b.setAttribute('role','tab');b.onclick=function(){act(i,1);};row.appendChild(b);
    return {el:c,tab:b,kind:k,label:label};});
  var ORD=['start','days','pack','brief','do','stay','custom','travel','remind','safe','money','book','other'];
  list.forEach(function(c,i){c.o=(i===0&&c.kind==='other')?-1:ORD.indexOf(c.kind)*100+i;});list.sort(function(a,b){return a.o-b.o;});list.forEach(function(c){row.appendChild(c.tab);});
  list.forEach(function(c,i){c.tab.onclick=function(){act(i,1);};});
  counts();act(0);
}
function back(reset){
  R.style.display='none';document.body.classList.remove('pv-has-plan');
  if(reset){try{localStorage.removeItem('ps_plan');localStorage.removeItem('pv_md');}catch(e){}['destination','startDate','endDate'].forEach(function(id){var e=document.getElementById(id);if(e)e.value='';});}
  if(!reset){var m=B.querySelector('.pv-meta');if(m){var d=m.dataset,f={destination:d.dest,startDate:d.start,endDate:d.end,adults:d.ad,kids:d.kid};
    Object.keys(f).forEach(function(id){var e=document.getElementById(id);if(e&&!e.value&&f[id])e.value=f[id];});}}
  if(window.pvStep)window.pvStep(1,reset);
  var p=document.getElementById('plan');if(p)p.scrollIntoView({behavior:'smooth'});
}
window.newPlan=function(){back(true);};
function sync(){var on=R.style.display==='block';document.body.classList.toggle('pv-has-plan',on);if(on)build();}
new MutationObserver(sync).observe(R,{attributes:true,attributeFilter:['style']});
new MutationObserver(function(){if(R.style.display==='block')build();}).observe(B,{childList:true});
sync();

/* ---------- the form in three steps ---------- */
var F=document.getElementById('travelForm');
if(F&&F.hasAttribute('data-pv-steps')){
  var steps=[].slice.call(F.querySelectorAll('.pv-step')),dots=[].slice.call(F.querySelectorAll('.pv-steps li')),at=1;
  var S=document.getElementById('startDate'),E=document.getElementById('endDate'),D=document.getElementById('destination'),N=document.getElementById('pvNights');
  function ok1(){E.setCustomValidity(S.value&&E.value&&E.value<S.value?'Pick a date after you leave':'');
    return D.reportValidity()&&S.reportValidity()&&E.reportValidity();}
  window.pvStep=function(n,focus){
    if(n>1&&at===1&&!ok1())return;
    at=n;steps.forEach(function(s){s.classList.toggle('on',+s.dataset.step===n);});
    dots.forEach(function(d,i){d.classList.toggle('on',i+1===n);d.classList.toggle('done',i+1<n);});
    var card=F.closest('.form-card')||F;if(card.getBoundingClientRect().top<0)card.scrollIntoView({behavior:'smooth',block:'start'});
    if(focus!==false){var f=steps[n-1].querySelector('input:not([type=hidden]),select,textarea,button');if(f&&n>1)f.focus({preventScroll:true});else if(n===1&&focus)D.focus({preventScroll:true});}
    try{gtag('event','plan_step',{step:n});}catch(e){}
  };
  F.addEventListener('click',function(e){var b=e.target.closest('[data-go]');if(b&&F.contains(b)){e.preventDefault();window.pvStep(+b.dataset.go);}
    var q=e.target.closest('.pv-q');if(q){D.value=q.dataset.q;D.dispatchEvent(new Event('input',{bubbles:true}));if(!S.value)S.focus();}});
  F.addEventListener('keydown',function(e){if(e.key==='Enter'&&at<3&&e.target.tagName!=='TEXTAREA'&&e.target.tagName!=='BUTTON'){e.preventDefault();window.pvStep(at+1);}});
  function nights(){var s=pd(S.value),e=pd(E.value);if(s&&e&&e>=s){var n=Math.round((e-s)/864e5);N.textContent=n?n+(n===1?' night':' nights')+', '+(n+1)+' days':'A day trip';}else N.textContent='';}
  S.addEventListener('change',nights);E.addEventListener('change',nights);E.addEventListener('input',function(){E.setCustomValidity('');});
  /* a failed request shows its message on step 3, where the button is */
  var err=document.getElementById('formError');if(err)new MutationObserver(function(){if(err.style.display==='block'&&at!==3)window.pvStep(3,false);}).observe(err,{attributes:true,attributeFilter:['style']});
}
})();
