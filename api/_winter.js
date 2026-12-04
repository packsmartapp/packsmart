// The winter packing list (4 Dec 2026, owner): one list, shared by the page (tools/w136_winter_list.py builds the block
// on /blog/winter-travel-packing-list from it) and the "Email me my list" email (api/email-chat.js, kind 'winter').
// The reader answers three questions: how cold it gets (BANDS 1-4), how many nights (NIGHTS 0-2) and snow or ice (0/1).
// Each item: id (two letters, stable: ticks are saved under it), sec (section), t (the item), q (null, or the quantity
// for each NIGHTS choice), lo / hi (the coldest band it starts at / stops after: 1 = above 5°C ... 4 = below -10°C),
// snow (true: only when there is snow or ice), d (one line on why, from the article's own advice), p (a partner offer
// key: the page and the email map it to the partner link). Packing advice only: no prices, no partner names (D47).
// JAPAN: the three "Going to Japan?" buttons, each from docs/research with its source named, never linked (D59):
// Tokyo japan-basics-sources.md (JNTO FAQ, checked 24 Nov 2026), Sapporo japan-everyday-sources.md (Sapporo Tourist
// Association, read 3 Dec 2026) and japan-basics-sources.md (JNTO: heavy snow in Hokkaido), Hakuba hakuba-sources.md
// (Japan Meteorological Agency climate normals 1991-2020, read 1 Dec 2026).
export const BANDS = [["Above 5°C","above 41°F"],["0 to 5°C","32 to 41°F"],["-10 to 0°C","14 to 32°F"],["Below -10°C","below 14°F"]];
export const NIGHTS = ["Up to 4 nights","5 to 9 nights","10 nights or more"];
export const SECTIONS = ["Wear on the plane","Clothing","Footwear","Accessories","Skincare","Tech","Medical"];
export const ITEMS = [
{"id":"pc","sec":"Wear on the plane","t":"Your warmest coat","q":null,"lo":1,"hi":4,"snow":false,"d":"Wear it, don't pack it: it is the item that saves the most space.","p":""},
{"id":"pm","sec":"Wear on the plane","t":"A mid layer (fleece or jumper)","q":null,"lo":1,"hi":4,"snow":false,"d":"Planes and airports are warm, so take it off on board.","p":""},
{"id":"pb","sec":"Wear on the plane","t":"Insulated, waterproof winter boots","q":null,"lo":3,"hi":4,"snow":false,"d":"Choose a sole with good grip for ice. Wear them on travel day: they are the bulkiest thing you own.","p":""},
{"id":"pw","sec":"Wear on the plane","t":"Warm, waterproof shoes","q":null,"lo":1,"hi":2,"snow":false,"d":"Comfortable for long walking days; break them in at home.","p":""},
{"id":"cb","sec":"Clothing","t":"Thermal base layer sets","q":["2","3","3, wash and rewear"],"lo":2,"hi":4,"snow":false,"d":"Moisture-wicking; merino wool stays warm and does not hold smells.","p":""},
{"id":"cm","sec":"Clothing","t":"Fleece or wool jumpers","q":["1","2","2 to 3"],"lo":1,"hi":4,"snow":false,"d":"The layer you add or take off as you go between cold streets and heated trains, shops and hotels.","p":""},
{"id":"cj","sec":"Clothing","t":"A waterproof, windproof outer layer","q":null,"lo":1,"hi":4,"snow":false,"d":"Only if your coat is not already waterproof: wind and wet snow are what make you cold.","p":""},
{"id":"ct","sec":"Clothing","t":"Trousers","q":["1","2","3"],"lo":1,"hi":4,"snow":false,"d":"Below 0°C, wear thermal leggings under them.","p":""},
{"id":"cs","sec":"Clothing","t":"Snow trousers","q":null,"lo":1,"hi":4,"snow":true,"d":"For snow, ice or a day on the slopes.","p":"tours"},
{"id":"fs","sec":"Footwear","t":"Warm socks (pairs)","q":["3","6","7, wash and rewear"],"lo":1,"hi":4,"snow":false,"d":"Wool or thermal. Cold feet come from damp socks, so pack spares.","p":""},
{"id":"fg","sec":"Footwear","t":"Ice grips for your boots","q":null,"lo":1,"hi":4,"snow":true,"d":"Pavements, steps and station entrances get icy.","p":""},
{"id":"fi","sec":"Footwear","t":"Light indoor shoes or slippers","q":null,"lo":1,"hi":4,"snow":false,"d":"Some homes, inns and temples ask you to take your shoes off.","p":""},
{"id":"ah","sec":"Accessories","t":"A hat that covers your ears","q":null,"lo":2,"hi":4,"snow":false,"d":"","p":""},
{"id":"ag","sec":"Accessories","t":"Gloves","q":null,"lo":2,"hi":4,"snow":false,"d":"Touchscreen fingertips let you use your phone outside.","p":""},
{"id":"al","sec":"Accessories","t":"Glove liners","q":null,"lo":3,"hi":4,"snow":false,"d":"A thin second layer for the coldest days.","p":""},
{"id":"an","sec":"Accessories","t":"A neck gaiter or scarf","q":null,"lo":1,"hi":4,"snow":false,"d":"","p":""},
{"id":"aw","sec":"Accessories","t":"Hand warmers (pairs)","q":["4","8","12"],"lo":3,"hi":4,"snow":false,"d":"Small and light; slip them into gloves or pockets.","p":""},
{"id":"ab","sec":"Accessories","t":"A balaclava or face cover","q":null,"lo":4,"hi":4,"snow":false,"d":"Wind on your face is the hardest part below -10°C.","p":""},
{"id":"as","sec":"Accessories","t":"Sunglasses","q":null,"lo":1,"hi":4,"snow":true,"d":"Sun on snow is bright.","p":""},
{"id":"sm","sec":"Skincare","t":"A rich moisturiser","q":null,"lo":1,"hi":4,"snow":false,"d":"Cold air outside and heating inside both dry your skin.","p":""},
{"id":"sl","sec":"Skincare","t":"Lip balm with SPF","q":null,"lo":1,"hi":4,"snow":false,"d":"","p":""},
{"id":"ss","sec":"Skincare","t":"Sunscreen","q":null,"lo":1,"hi":4,"snow":true,"d":"Snow reflects the sun.","p":""},
{"id":"tp","sec":"Tech","t":"A power bank","q":null,"lo":1,"hi":4,"snow":false,"d":"Cold drains phone batteries faster: keep your phone in an inside pocket.","p":""},
{"id":"te","sec":"Tech","t":"Mobile data for your trip","q":null,"lo":1,"hi":4,"snow":false,"d":"Maps and translation work from the moment you land, without hunting for Wi-Fi.","p":"esim"},
{"id":"tc","sec":"Tech","t":"Chargers and a plug adapter","q":null,"lo":1,"hi":4,"snow":false,"d":"","p":""},
{"id":"mc","sec":"Medical","t":"Cold and flu remedies","q":null,"lo":1,"hi":4,"snow":false,"d":"Some countries restrict common cold medicines: check your destination's rules before you pack them.","p":""},
{"id":"mf","sec":"Medical","t":"A small first-aid kit with blister plasters","q":null,"lo":1,"hi":4,"snow":false,"d":"New boots rub.","p":""},
{"id":"mi","sec":"Medical","t":"Travel medical insurance","q":null,"lo":1,"hi":4,"snow":false,"d":"A slip on ice or a fall on the slopes can mean a doctor abroad: check what your cover includes.","p":"insurance"}
];
export const JAPAN = [
{"k":"tokyo","name":"Tokyo","c":2,"s":0,"note":"Tokyo in winter (December to February) is about 0 to 10°C (Japan National Tourism Organization, checked 24 November 2026)."},
{"k":"sapporo","name":"Sapporo","c":3,"s":1,"note":"Sapporo in January averages -0.6°C by day and -7°C at night (Sapporo Tourist Association, read 3 December 2026), and Hokkaido has heavy snow in winter (Japan National Tourism Organization)."},
{"k":"hakuba","name":"Hakuba","c":3,"s":1,"note":"Hakuba in January averages 1.4°C by day and -7.2°C at night, with 216 cm of snowfall in the month (Japan Meteorological Agency, 1991 to 2020 averages, read 1 December 2026)."}
];
