// Packy's booking buttons (D57), shared by /api/ask (which picks one per answer, in offerFor) and /api/email-chat
// (which puts the same buttons in the emailed chat). The AI never picks or writes these; only this list does.
// The leading underscore keeps this file from becoming an API route.
// Itinerary and "plan my trip" questions (owner, 26 Nov): Packy gives a starting route, then this button opens the
// trip planner on the home page with Japan filled in (it builds the day-by-day plan for the reader's dates and group).
export const ITINQ = /itin[ea]r|iten[ae]r|itenar|\b(?:make|build|create|give|suggest|draw up|help me with)\b.{0,25}\b(?:plan|route|schedule)\b(?!.{0,15}\b(?:data|esim|sim|insurance)\b)|\bplan\b.{0,25}\b(?:for japan|in japan|my japan|japan trip|trip|holiday|vacation|visit)\b|plan (?:my|our|a|the) (?:\w+ )?(?:trip|holiday|vacation|route|visit)|\b\d{1,2}[ -]?(?:days?|nights?|weeks?)\b|where (?:should|to|can) (?:i|we) go|what (?:should|to) (?:i|we) (?:see|visit)|things to do in japan|first (?:trip|time|visit) (?:to|in) japan/;
// Whole-trip budget questions (27 Nov, a tester: "total cost for a family of 4 ... 10 days ... all included"): Packy gives
// the checked costs it has, asks a few questions, and this button opens the trip planner, which estimates a budget.
export const BUDGETQ = /total (?:cost|budget|price|spend)|\bbudget\b|how much (?:will|would|does|do|should) (?:it|the trip|a trip|our trip|my trip|we|i) (?:cost|need|spend|budget)|how much (?:money|cash) (?:will|would|should|do) (?:i|we) (?:need|bring|budget)|(?:trip|holiday|vacation) (?:cost|costs|budget)|cost (?:of|for) (?:the|a|our|my) (?:trip|holiday|vacation)|likely (?:total|cost)|overall cost|all included|all-inclusive|estimate (?:the |our |my )?(?:cost|budget)|^(?!.*\b(?:taxis?|trains?|bus|buses|ferry|ferries|tickets?|fares?|ropeway|shinkansen|pass)\b).*\bcosts?\b.{0,20}\b(?:for|of) (?:\d+|two|three|four|five|six) (?:people|persons|of us|travell?ers)|what (?:will|would) (?:be )?(?:it|my|our|the trip|the total) cost|how much (?:does|do|will|would) (?:a|an|the|our|my) (?!day )(?:[a-z-]+ ){0,3}(?:trip|holiday|vacation)\b.{0,30}\bcost|\b(?:my|our) (?:total |trip )?costs?\b(?! of (?:the|a) (?:train|bus|taxi|ticket|ropeway|ferry))/;   // 8 Dec 2026: "what will be my cost for 4 people from Jakarta?"
// 27 Nov 2026: the airport transfer, eSIM and bag storage buttons use Packy's own Travelpayouts links (Sub IDs
// packy-transfer, packy-esim, packy-bags-tokyo/-osaka/-kyoto), so Packy's sales show up separately from the site's.
// SafetyWing's reward code (tools/w88_safetywing_reward_code.py sets the same code on the articles), shown under
// every SafetyWing button in Packy and the emails, in SafetyWing's own words (dashboard note, 29 Nov 2026).
export const SW_REWARD = 'Code PACKSMART26: 8 weeks of electronics theft cover free with a new Essential plan. Enter it via a pink camera on the Nomad Insurance page before signing up. New members only; it then renews as a paid add-on.';
// Guided multi-day tour questions (9 Dec 2026, D80): a package, a group or escorted tour, or a reader who would rather not
// plan or book it all themselves. Also the tappable "Would a guided tour be easier?" that ask.js offers in a trip chat.
export const TOURQ = /package (?:tour|holiday|trip)|tour package|holiday package|multi-?day (?:guided )?tours?|guided (?:trip|holiday|tour of japan|tours? of japan|multi-?day)|guided tours? (?:be |is |are )?(?:easier|simpler|better)|group tours?|organi[sz]ed tours?|escorted tours?|tour (?:company|operator)|travel agen(?:t|cy)|all[- ]inclusive|someone (?:else )?(?:to )?(?:handle|organi[sz]e|arrange|plan|book) (?:it|everything|the (?:whole )?trip)|(?:easier|simpler|better) (?:with|to (?:take|book|join|do)) a (?:guided )?tour|join a (?:guided )?tour|(?:don'?t|do not|rather not) (?:want to )?(?:plan|book|organi[sz]e) (?:it|everything|all|each|every|the (?:whole )?trip|piece by piece)|piece by piece|(?:book|pay for) (?:it all|everything) (?:at once|together|in one)|one booking|hassle[- ]free|stress[- ]free|easiest way to (?:see|do|visit|travel|tour) japan/;
export const OFFERS = [
  // the budget calculator; ask.js adds what the reader said (people, nights, Disney days) to the link
  { id: 'budget', rx: BUDGETQ, label: 'Japan budget planner', url: '/japan-budget?src=packy', partner: false },
  // guided multi-day tours (on since 28 Nov 2026; D80, 9 Dec 2026: package tours are a focus, 90-day first-click cookie)
  { id: 'multitour', rx: TOURQ, label: 'Compare guided multi-day Japan tours', url: 'https://www.tourradar.com/d/japan?utm_source=partner-traveller-1471305&utm_medium=ambassador&utm_campaign=packy-tours', partner: true },
  { id: 'plan', rx: ITINQ, not: /\bpass\b|ticket|valid|visa|stay (?:up to|for)|lockers?|bus\b/, label: 'Our 7-day Japan route, day by day', url: '/blog/japan-7-day-itinerary-budget?src=packy', partner: false },   // 8 Dec 2026 (owner): our own route article, not the home page planner
  { id: 'skyliner', rx: /skyliner|keisei|ueno.{0,40}narita|narita.{0,40}ueno|nippori/, regions: ['tokyo', ''], label: 'Book Skyliner tickets online', url: 'https://klook.tpx.li/gIYih1CY', partner: true },
  { id: 'nex', rx: /narita express|\bn'?ex\b/, regions: ['tokyo', ''], label: 'Book Narita Express tickets online', url: 'https://klook.tpx.li/tX4jclRv', partner: true },
  { id: 'limousine', rx: /limousine/, regions: ['tokyo', ''], label: 'Book an airport limousine bus online', url: 'https://klook.tpx.li/SISnlOYP', partner: true },
  // the nationwide pass only: not for the Hokkaido or area passes (no partner sells those through us)
  { id: 'jrpass', rx: /japan rail pass|\bjr pass\b/, not: /hokkaido rail pass|area pass|hokkaido pass/, regions: ['tokyo', 'kansai', ''], label: 'Book a Japan Rail Pass online', url: 'https://klook.tpx.li/vRbZKSsT', partner: true },
  { id: 'shinkansen', rx: /shinkansen|bullet train|nozomi|hikari|kodama/, regions: ['tokyo', 'kansai', ''], label: 'Book Shinkansen tickets online', url: 'https://www.japan-bullettrain.com/?via=packsmart', partner: true },
  { id: 'transfer', rx: /\btransfer\b|private car|pick ?up|taxi from|door.to.door/, regions: ['tokyo', 'kansai', 'hokkaido', ''], label: 'Book a private airport transfer', url: 'https://tpo.lu/5TSGg9Tf', partner: true },
  { id: 'car', rx: /rent(al)?[ -]?a?[ -]?car|car (hire|rental)|\bdrive\b|driving/, regions: ['hokkaido', 'tokyo', 'kansai', ''], by: {
      hokkaido: ['Compare car hire in our guide', '/blog/new-chitose-airport-guide#transfer-car', false],
      tokyo: ['Compare car hire in our guide', '/blog/ueno-station-guide#car-rental', false] }, label: 'Compare car hire in our guide', url: '/blog/new-chitose-airport-guide#transfer-car', partner: false },
  { id: 'esim', rx: /\besim\b|\bsim\b|mobile data|internet|wi-?fi|phone data|roaming/, regions: ['tokyo', 'kansai', 'hokkaido', ''], label: 'See eSIM data plans for Japan', url: 'https://airalo.tpo.lu/93gc4ZPS', partner: true },
  { id: 'insurance', rx: /insurance|hospital|doctor|medical/, regions: ['tokyo', 'kansai', 'hokkaido', ''], label: 'Get a SafetyWing travel medical insurance quote', url: 'https://safetywing.com/nomad-insurance?referenceID=26492686&campaign=ari---website---packy---dec-2026&utm_campaign=ari---website---packy---dec-2026&utm_source=26492686&utm_medium=Ambassador', partner: true },
  // bag storage partner covers Tokyo, Kyoto and Osaka only; in Hokkaido point to our locker sections instead
  { id: 'bags', rx: /luggage|\bbags?\b|suitcase|locker/, regions: ['tokyo', 'kansai', 'hokkaido'], by: {
      tokyo: ['Store your bags in Tokyo', 'https://radicalstorage.tpo.lu/mvvDFd3m', true],
      kansai: ['Store your bags in Osaka', 'https://radicalstorage.tpo.lu/TtoXOdDH', true],
      kyoto: ['Store your bags in Kyoto', 'https://radicalstorage.tpo.lu/j6nOcBTc', true],
      hokkaido: ['Lockers and luggage at Sapporo Station', '/blog/sapporo-station-guide#luggage', false],
      'hokkaido-airport': ['Lockers and bag delivery at New Chitose', '/blog/new-chitose-airport-guide#luggage', false] } },
  // B360 (17 Dec 2026, owner: "there is no where these 2 pages can be accessed from"): our own hotels-by-area pages, no partner.
  // Hakuba first (it is not a region); ask.js adds the Tokyo area named in the question as the page's #area.
  // B370 (18 Dec 2026, owner: "Add the links"): our own where-to-eat pages (D93), no partner; Shinjuku only in Tokyo for now.
  { id: 'hakubaeat', rx: /^(?=.*(?:hakuba|happo|goryu|tsugaike|echoland|wadano)).*(?:where (?:to|should|can|do) (?:i |we )?eat|restaurants?\b|places? to eat|good food|\bdinner\b|\blunch\b|\bbreakfast\b|ramen|sushi|\budon\b|\bsoba\b|yakiniku|wagyu|\bcurry\b|izakaya|\bcafes?\b|coffee)/, not: /food tours?|cooking class|hotels? with/, label: 'Where to eat in Hakuba, by food', url: '/where-to-eat-in-hakuba?src=packy', partner: false },
  { id: 'shinjukueat', rx: /^(?=.*(?:shinjuku|golden gai|kabukicho|omoide yokocho)).*(?:where (?:to|should|can|do) (?:i |we )?eat|restaurants?\b|places? to eat|good food|\bdinner\b|\blunch\b|\bbreakfast\b|ramen|sushi|\budon\b|\bsoba\b|yakiniku|wagyu|\bcurry\b|izakaya|\bcafes?\b|coffee)/, not: /food tours?|cooking class|hotels? with/, label: 'Where to eat in Shinjuku, by food', url: '/where-to-eat-in-tokyo?src=packy#shinjuku', partner: false },
  { id: 'hakubastay', rx: /^(?=.*(?:hakuba|happo|goryu|tsugaike|echoland|wadano)).*(?:hotels?\b|\bstay\b|staying|accommodation|where to sleep|lodges?\b|pensions?\b|hostels?\b|ryokan|chalets?\b)/, not: /visa|how long (?:can|may)|stay (?:up to|for) \d/, label: 'Where to stay in Hakuba, area by area', url: '/where-to-stay-in-hakuba?src=packy', partner: false },
  { id: 'hotel', rx: /hotel|\bstay\b|accommodation|where to sleep/, not: /visa|how long (?:can|may)|stay (?:up to|for) \d|overstay/, regions: ['hokkaido', 'tokyo'], by: {
      hokkaido: ['Hotels by Sapporo Station', '/blog/sapporo-station-guide#hotels', false],
      tokyo: ['Where to stay in Tokyo, area by area', '/where-to-stay-in-tokyo?src=packy', false] } },
  { id: 'tour', rx: /\btours?\b|day trip|guided|excursion|ski (lesson|tour|pass)|lift ticket/, regions: ['tokyo', 'kansai', 'hokkaido', ''], partner: true, gyg: true },
  // flights (owner, 3 Dec 2026; Kiwi.com through Travelpayouts since 17 Dec 2026, B334, D87): a flight search on the flights partner for questions about booking or comparing
  // flights, not about arriving, connecting or getting from an airport
  { id: 'flights', rx: /\bflights?\b|\bfly(?:ing)? (?:from|to|between)|airfare|plane tickets?|low.?cost (?:carrier|airline)|\blcc\b|domestic (?:airline|flight)/, not: /arriv|land(?:s|ed|ing)?\b|connect|transit|terminal|airport to|from the airport|to the airport|baggage claim|immigration|customs|duty.?free|jet ?lag|sick|bag|luggage|stopover/, label: 'Compare flight prices', url: 'https://tp.media/r?campaign_id=111&marker=711400&p=4136&trs=508747&sub_id=packy-flights&u=https%3A%2F%2Fwww.kiwi.com%2Fen%2F', partner: true },
  // a ticketed attraction named in the question (owner, 2 Dec 2026: "why not provide a link of the ticket if available"):
  // a search for that attraction's tickets on the tours partner; the list (ATTRACTIONS, below) is only attractions that
  // sell entry tickets; not Ghibli Park (official sales only) and not train or bus tickets
  { id: 'attraction', rx: null, not: /train|shinkansen|\bbus|ferry|subway|metro|\brail|\bjr\b|flight|plane|skyliner|express|\bpass\b|ghibli|how (do|can) (i|we) get|get (there|to)|walk/, regions: ['tokyo', 'kansai', 'hokkaido', ''], partner: true, gyg: true },
  // sightseeing and sight tickets (owner, 2 Dec 2026: "can readers buy tickets from Packy?"): a search for tours and
  // tickets in the place asked about; not for train, bus or ferry tickets (their own buttons above, or none)
  { id: 'sights', rx: /what (can|to|should|is there to) (we |i |you )?(see|visit)\b|what (is there )?to do (in|around|near)\b|things to (see|do)|\bsights?\b|sightseeing|worth (seeing|visiting)|places to (see|visit)|\btickets?\b|admission|entry fee/, not: /train|shinkansen|\bbus|ferry|subway|metro|\brail|\bjr\b|flight|plane|skyliner|express|\bpass\b|ghibli/, regions: ['tokyo', 'kansai', 'hokkaido', ''], partner: true, gyg: true },
];
// [what the question says, the search on the tours partner, the name on the button, the campaign tag (letters only),
//  viator: true only once the owner has checked that Viator's 4.5-star search for it shows the real ticket or a fitting
//  tour with plenty of reviews (2 Dec 2026: Kaiyukan's filtered search showed one unrelated private car tour); without
//  it the button goes to GetYourGuide only]
export const ATTRACTIONS = [
  [/sky ?tree/, 'tokyo skytree', 'Tokyo Skytree', 'skytree'],
  [/tokyo tower/, 'tokyo tower', 'Tokyo Tower', 'tokyotower'],
  [/shibuya sky/, 'shibuya sky', 'Shibuya Sky', 'shibuyasky'],
  [/teamlab/, 'teamlab tokyo', 'teamLab', 'teamlab'],
  [/universal studios|\busj\b/, 'universal studios japan', 'Universal Studios Japan', 'usj'],
  [/kaiyukan/, 'osaka aquarium kaiyukan', 'Osaka Aquarium Kaiyukan', 'kaiyukan'],
  [/umeda sky/, 'umeda sky building', 'Umeda Sky Building', 'umedasky'],
  [/harukas/, 'abeno harukas', 'Abeno Harukas', 'harukas'],
  [/osaka castle/, 'osaka castle', 'Osaka Castle', 'osakacastle'],
  [/tsutenkaku/, 'tsutenkaku tower', 'Tsutenkaku Tower', 'tsutenkaku'],
  [/legoland/, 'legoland japan', 'LEGOLAND Japan', 'legoland'],
  [/fuji-?q/, 'fuji q highland', 'Fuji Q Highland', 'fujiq'],
  [/disney ?(land|sea)|tokyo disney/, 'tokyo disney resort', 'Tokyo Disney Resort', 'disney'],
  [/puroland|sanrio/, 'sanrio puroland', 'Sanrio Puroland', 'puroland'],
];
export const TOUR_PLACES = ['hakuba', 'niseko', 'otaru', 'noboribetsu', 'furano', 'biei', 'asahikawa', 'sapporo', 'hakodate', 'kyoto', 'osaka', 'nara', 'tokyo', 'hakone', 'fuji', 'nikko', 'miyajima', 'hiroshima', 'fukuoka', 'kanazawa', 'takayama', 'nagoya', 'nagasaki', 'beppu', 'kumamoto', 'shirakawa', 'dazaifu'];

// The emailed chat may show only buttons from this list (the email form is public, so it must not carry other links).
const GYG = /^https:\/\/www\.getyourguide\.com\/s\/\?q=[a-z0-9%]+&partner_id=D7IXONS&cmp=ps-packy-[a-z]+$/;
const VIATOR = /^https:\/\/www\.viator\.com\/searchResults\/all\?text=[a-z0-9%]+&rating=4\.5&pid=P00334585&mcid=42383&medium=link&campaign=packy-[a-z]+$/;   // the second tours partner (D63)
// Packy for Thailand (16 Dec 2026, B325): its own buttons, picked by api/_ask_thailand.js from the question, never by
// the AI; none on visa answers. Sub IDs packy-th-esim and packy-th-bags (made through the partner links API).
export const TH_OFFERS = [
  { id: 'multitour', rx: new RegExp(TOURQ.source + '|guided tours? of thailand|tours? of thailand'), label: 'Compare guided multi-day Thailand tours', url: 'https://www.tourradar.com/d/thailand?utm_source=partner-traveller-1471305&utm_medium=ambassador&utm_campaign=packy-th-tours', partner: true },
  { id: 'budget', rx: new RegExp(BUDGETQ.source + '|how much .{0,30}\\b(?:week|days?|nights?|trip|holiday|vacation)\\b.{0,30}\\bcost|cost (?:of|for) (?:a |our |my )?(?:trip|week|holiday|vacation)'), label: 'Thailand budget planner', url: '/thailand-budget?src=packy', partner: false },
  { id: 'esim', rx: /\besim\b|\bsim\b|sim card|mobile data|internet|wi-?fi|phone data|roaming/, label: 'See eSIM data plans for Thailand', url: 'https://airalo.tpo.lu/6weIIFKK', partner: true },
  { id: 'insurance', rx: /insurance|hospital|doctor|medical/, label: 'Get a SafetyWing travel medical insurance quote', url: 'https://safetywing.com/nomad-insurance?referenceID=26492686&campaign=ari---website---packy---dec-2026&utm_campaign=ari---website---packy---dec-2026&utm_source=26492686&utm_medium=Ambassador', partner: true },
  { id: 'bags', rx: /luggage|\bbags?\b|suitcase|locker|left.?luggage/, label: 'Find luggage storage in Bangkok', url: 'https://radicalstorage.tpo.lu/vkLrN8lj', partner: true },
  // B339 (17 Dec 2026, owner: "Add both"): airport transfer, trains/buses/ferries, Bangkok hotels, tours and day trips
  { id: 'transfer', rx: /airport.{0,40}\b(?:to|into)\b.{0,30}\b(?:city|hotel|town|sukhumvit|silom|khao ?san|siam|patong|kata|karon|old city|nimman|centre|center)\b|\b(?:from|leave|leaving|get out of)\b.{0,12}\b(?:suvarnabhumi|don mueang|bkk|dmk|the airport)\b|\btransfers?\b|pick ?-?up|taxi.{0,30}airport|airport.{0,30}taxi/, label: 'Book an airport transfer', url: 'https://tpo.lu/0t8YcDGG', partner: true },
  { id: 'trains', rx: /\b(?:trains?|buses|bus|ferry|ferries|boat|minivan|sleeper)\b.{0,40}\b(?:to|from|between)\b|\b(?:bangkok|chiang mai|phuket|krabi|pattaya|hua hin|ayutthaya)\b.{0,6}\bto\b.{0,6}\b(?:bangkok|chiang mai|chiang rai|phuket|krabi|pattaya|hua hin|koh \w+|pai|ayutthaya|phi phi)\b/, label: 'Book trains, buses and ferries', url: 'https://book.packsmartapp.com/', partner: true },
  { id: 'hotels', rx: /^(?!.*\b(?:phuket|chiang|krabi|samui|pattaya|pai|phi phi|hua hin|koh \w+)\b).*(?:\bhotels?\b|where (?:should|to|do) (?:i |we )?stay|area to stay|stay in bangkok|accommodation|hostels?\b)/, label: 'See hotels in Bangkok', url: 'https://www.trip.com/hotels/list?city=359&Allianceid=8011242&SID=303108282&trip_sub1=packy-th-hotels', partner: true },
  { id: 'tours-phuket', rx: /^(?=.*\b(?:phuket|phi phi|phang nga|james bond)\b).*(?:day trips?|\btours?\b|things to do|what to do|island hopping|snorkel|excursion|boat trip)/, label: 'Compare Phuket tours and day trips', url: 'https://www.getyourguide.com/s/?q=phuket&partner_id=D7IXONS&cmp=ps-packy-thailand', partner: true },
  { id: 'tours-krabi', rx: /^(?=.*\b(?:krabi|ao nang|railay)\b).*(?:day trips?|\btours?\b|things to do|what to do|island hopping|snorkel|excursion|boat trip)/, label: 'Compare Krabi tours and day trips', url: 'https://www.getyourguide.com/s/?q=krabi&partner_id=D7IXONS&cmp=ps-packy-thailand', partner: true },
  { id: 'tours-cnx', rx: /^(?=.*\bchiang mai\b).*(?:day trips?|\btours?\b|things to do|what to do|elephant|cooking class|excursion|zipline)/, label: 'Compare Chiang Mai tours and day trips', url: 'https://www.getyourguide.com/s/?q=chiang%20mai&partner_id=D7IXONS&cmp=ps-packy-thailand', partner: true },
  { id: 'tours', rx: /day trips?|\btours?\b|things to do|what to do|floating market|ayutthaya|elephant|cooking class|excursion|tuk.?tuk tour/, label: 'Compare Bangkok tours and day trips', url: 'https://www.getyourguide.com/s/?q=bangkok&partner_id=D7IXONS&cmp=ps-packy-thailand', partner: true },
];
export function thOfferFor(q) {
  const t = String(q || '').toLowerCase();
  for (const x of TH_OFFERS) if (x.rx.test(t)) return { id: x.id, label: x.label, url: x.url, partner: x.partner };
  return null;
}
export function knownOffer(o) {
  if (!o || typeof o.url !== 'string') return null;
  if (/^\/japan-budget\?src=packy(?:&(?:ad|tn|ch|in|nt|nk|no|nh|nf|nhr|nng|nkz|nty|nhk|dn|ds|ns|bp|pk|yt|sg|kr|jy|hn|hb|gp|lj|nc|mg)=\d{1,2})*$/.test(o.url)) return { label: 'Japan budget planner', url: o.url, partner: false };
  if (/^\/where-to-stay-in-tokyo\?src=packy#(?:shinjuku|shibuya|tokyostation|asakusa|ueno|roppongi|ikebukuro|shinagawa|shiodome)$/.test(o.url)) return { label: 'Where to stay in Tokyo, area by area', url: o.url, partner: false };   // B360: ask.js adds the area
  if (GYG.test(o.url) || VIATOR.test(o.url)) {
    const label = String(o.label || '');
    return /^Compare [a-z ]{3,60}$/i.test(label) ? { label, url: o.url, partner: true } : null;
  }
  for (const x of OFFERS.concat(TH_OFFERS)) {
    if (x.off) continue;
    if (x.url === o.url && x.label) return { label: x.label, url: x.url, partner: !!x.partner };
    for (const k in (x.by || {})) { const b = x.by[k]; if (b[1] === o.url) return { label: b[0], url: b[1], partner: b[2] }; }
  }
  return null;
}
