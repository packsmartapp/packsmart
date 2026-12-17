// Packy for Thailand search check (16 Dec 2026): real traveller questions, each with what the note that should answer
// it says. Loads search() from api/_ask_thailand.js and checks a matching note is in the top N handed to the model.
// No network, no AI call. Run from the repo root:  node tools/thailand_eval.mjs   (-v lists the top notes)
// Add a question whenever a reader's Thailand question gets a weak answer, so the fix stays fixed.
const { search, offerTh } = await import(process.cwd() + '/api/_ask_thailand.js');
const N = 5;
const V = process.argv.includes('-v');
// [question, regex a right note's title or text matches]
const CASES = [
  ['Do I need a visa for Thailand?', /visa exemption/i],
  // 16 Dec 2026 (B318): questions a reader of /thailand-visa asks
  ['Who can get visa on arrival in Thailand?', /visa on arrival/i],
  ['How do I apply for a Thai e-visa?', /e-visa/i],
  ['Do I need TDAC if I come by land from Malaysia?', /tdac/i],
  ['How many times can I enter Thailand by land visa free?', /by land/i],
  ['Do I need an onward ticket to enter Thailand?', /onward/i],
  ['Do I need a hotel booking for Thai immigration?', /onward|accommodation/i],
  ['How long must my passport be valid for Thailand?', /passport be valid/i],
  ['How much cash can I bring into Thailand?', /cash can I bring/i],
  ['Can I bring my vape to Thailand?', /e-cigarette/i],
  ['Is there a tourist entry fee for Thailand in 2027?', /2027/i],
  ['What is the overstay fine in Thailand?', /overstay/i],
  ['Are there fake TDAC websites?', /tdac/i],
  // 16 Dec 2026: the Ask box chips on /thailand
  ['Is it rainy on Koh Samui in December?', /best time to visit/i],
  // 16 Dec 2026: the Suvarnabhumi Pocket Guide (suvarnabhumi-sources.md)
  ['Where are the ATMs at Suvarnabhumi airport?', /atms and money exchange/i],
  ['Where can I change money at BKK airport?', /money exchange/i],
  ['Where do I buy a SIM card at Suvarnabhumi?', /sim card/i],
  ['Is there free wifi at Bangkok airport?', /wi-fi/i],
  ['Left luggage at Suvarnabhumi', /luggage storage|left luggage/i],
  ['I lost my phone at Suvarnabhumi airport', /lost and found/i],
  ['Is there a doctor at Suvarnabhumi?', /medical/i],
  ['Prayer room at Suvarnabhumi', /prayer room/i],
  ['I land at SAT-1, how do I get to the main terminal?', /sat-1/i],
  ['How do I make a connecting flight at Suvarnabhumi?', /connecting flight/i],
  ['How many cigarettes can I bring into Thailand?', /cigarettes/i],
  ['Wheelchair at Bangkok airport', /wheelchair/i],
  // 16 Dec 2026: the Don Mueang Pocket Guide (donmueang-sources.md)
  ['Where are the ATMs at Don Mueang airport?', /ATMs.*Don Mueang/i],
  ['Where can I change money at DMK?', /exchange.*Don Mueang/i],
  ['Where do I buy a SIM card at Don Mueang?', /SIM card at Don Mueang/i],
  ['Is there free wifi at Don Mueang?', /Wi-Fi at Don Mueang/i],
  ['Left luggage at Don Mueang airport', /left luggage at Don Mueang/i],
  ['I lost my bag at Don Mueang', /lost and found|lost property/i],
  ['Is there a pharmacy or doctor at Don Mueang?', /clinic.*Don Mueang/i],
  ['Prayer room at Don Mueang', /prayer room at Don Mueang/i],
  ['Which terminal is international at Don Mueang?', /terminal is which/i],
  ['Connecting flight at Don Mueang, domestic to international', /connecting flight at Don Mueang/i],
  ['Where is Grab pick up at Don Mueang?', /transport directory|Grab/i],
  ['Bus from Don Mueang to Khao San', /Khao ?San/i],
  ['Wheelchair at Don Mueang', /wheelchair at Don Mueang/i],
  ['Which belt is my bag on at Don Mueang?', /land at Don Mueang/i],
  ['How do I get from Bangkok to Chiang Mai by train?', /night train|long-distance/i],
  ['¿Cómo voy del aeropuerto Suvarnabhumi a Bangkok?', /suvarnabhumi/i],
  ['¿Necesito visa para Tailandia?', /visa/i],
  ['How long can I stay in Thailand without a visa?', /30-day|30 days/i],
  ['Indian passport visa Thailand', /visa exemption/i],
  ['What is the TDAC?', /tdac/i],
  ['When do I fill in the arrival card?', /tdac/i],
  ['Do I need to show money at immigration?', /20,000|proof of money/i],
  ['What happens if I overstay?', /overstay/i],
  ['Can I extend my stay in Thailand?', /extend/i],
  ['How do I get from Suvarnabhumi to the city?', /suvarnabhumi/i],
  ['Train from BKK airport to Bangkok', /airport rail link/i],
  ['How much is a taxi from Suvarnabhumi?', /taxi/i],
  ['Bus from the airport to Khao San Road', /khao san|s1/i],
  ['How do I get from Don Mueang to the city?', /don mueang/i],
  ['Is there a shuttle between Suvarnabhumi and Don Mueang?', /free bus|shuttle/i],
  ['How do I get from Phuket airport to Patong?', /phuket/i],
  ['Chiang Mai airport to the old city', /chiang mai airport/i],
  ['What are the BTS skytrain hours?', /bts/i],
  ['How much is the skytrain?', /bts/i],
  ['Where do I buy a Rabbit card?', /rabbit/i],
  ['Can I use my credit card on the MRT?', /contactless/i],
  ['Will Bangkok train fares change in 2027?', /2027/i],
  ['Where do I change from BTS to MRT?', /change between/i],
  ['Which station do trains to Chiang Mai leave from?', /krung thep aphiwat/i],
  ['How do I book a train ticket in Thailand?', /d-ticket/i],
  ['Is there a night train to Chiang Mai?', /night train/i],
  ['How do I take the boat to Wat Pho?', /chao phraya|tha tien/i],
  ['How much is the Chao Phraya express boat?', /chao phraya/i],
  ['Can I pay by card or QR in Thailand?', /qr|card/i],
  ['How much cash can I bring into Thailand?', /cash/i],
  ['What is the Tourist Police number?', /1155/],
  ['I need a doctor, what number do I call?', /1669/],
  ['What scams should I watch out for in Bangkok?', /scam/i],
  ['Can I bring my vape to Thailand?', /vape|e-cigarette/i],
  ['Is weed legal in Thailand?', /cannabis/i],
  ['What time can I buy alcohol?', /alcohol/i],
  ['What should I wear to the Grand Palace?', /grand palace/i],
  ['Grand Palace ticket price and hours', /grand palace/i],
  ['Wat Pho opening hours', /wat pho/i],
  ['Temple dress code in Thailand', /temple/i],
  ['What plug does Thailand use?', /plug|voltage/i],
  ['What vaccines do I need for Thailand?', /vaccin/i],
  ['When is the best time to visit Thailand?', /season/i],
  ['When is Songkran 2027?', /songkran/i],
  ['Can I fly my drone in Thailand?', /drone/i],
  ['Can I take a Buddha statue home?', /buddha/i],
  ['Do I need to carry my passport?', /passport/i],
  ['How long do I need to connect between flights in Bangkok?', /connection|transfer/i],
  ['Is it rainy season on Koh Samui in December?', /monsoon|season|gulf/i],
  // B329, B330: the Chiang Mai and Phuket airport notes
  ['How do I get from Phuket airport to Patong?', /smart bus/i],
  ['Is there a bus from Phuket airport to Phuket Town?', /8411|phuket town/i],
  ['Where can I buy a SIM card at Phuket airport?', /sim card at phuket/i],
  ['How much is a taxi from Phuket airport?', /phuket airport into town|EVme/i],
  ['Which baggage belt at Phuket airport?', /baggage belt|belts no/i],
  ['How do I get from Chiang Mai airport to the old city?', /chiang mai airport into the old city|city bus/i],
  ['Is Chiang Mai airport open 24 hours?', /06:00 – 24:00|open all night/i],
  ['Is there an ATM at Chiang Mai airport?', /atms and money exchange counters at chiang mai/i],
  ['Can I leave luggage at Chiang Mai airport?', /left luggage at chiang mai/i],
  ['Is there a doctor at Chiang Mai airport?', /medical center/i],
];
let fail = 0;
// 16 Dec 2026 (B318): a visa question that names a passport gets the verdict note from api/_visa_th.js first;
// residence and destination words never count as the passport, and food or sights questions get no verdict
const { visaNote } = await import(process.cwd() + '/api/_ask_thailand.js');
const VCASES = [
  ['Can Chinese tourists visit Thailand without a visa?', 'China'], ['Korean passport how many days Thailand', 'Republic of Korea'],
  ['I have a US passport, how long can I stay in Thailand?', 'United States'], ['Do UK citizens need a visa for Thailand?', 'United Kingdom'],
  ['I am Indian, living in Dubai, do I need a visa for Thailand?', 'India'], ['Do Serbians need a visa?', 'Serbia'],
  ['Filipinos how many days in Thailand', 'Philippines'], ['Pakistani passport Thailand visa', 'Pakistan'],
  ['Can Americans get an extension?', 'United States'], ['Do I need a visa for Thailand as a Brit?', 'United Kingdom'],
  ['I am going to Vietnam after Thailand, I have an Indian passport, how long can I stay?', 'India'],
  ['Where can I eat Indian food in Bangkok?', null], ['How long can I stay in Laos?', null], ['Is the TDAC free?', null],
];
for (const [q, want] of VCASES) {
  const v = visaNote(q, '');
  const got = v ? v.t.match(/Visa check: (.*?) passport/)[1] : null;
  if (got !== want) { fail++; console.log(`MISS visa verdict for "${q}": got ${got}, want ${want}`); }
}
if (!/\/thailand-visa/.test((visaNote('Do Serbians need a visa?', '') || {}).x)) { fail++; console.log('MISS the verdict note must link /thailand-visa'); }
for (const [q, re] of CASES) {
  const top = search(q, N, '');
  const ok = top.some(p => re.test(p.t + ' ' + p.x));
  if (!ok) fail++;
  if (!ok || V) {
    console.log((ok ? 'ok   ' : 'MISS ') + q);
    top.forEach(p => console.log('       ' + p.t.slice(0, 110)));
  }
}
// B325: the booking button each question gets (null: none)
const OCASES = [
  ['Do I need a SIM card in Bangkok?', 'esim'], ['Is there wifi on Thai trains?', 'esim'],
  ['Where can I store luggage in Bangkok?', 'bags'], ['Do I need travel insurance for Thailand?', 'insurance'],
  ['How much will a week in Thailand cost?', 'budget'], ['Are there package tours of Thailand?', 'multitour'],
  ['Do I need a visa for Thailand?', null], ['Does Thailand need insurance for a visa?', null],
  ['Best beaches in Phuket?', null], ['How much does a taxi cost from the airport?', 'transfer'],
  ['How do I get from Suvarnabhumi to Sukhumvit?', 'transfer'], ['Can I book an airport pickup in Phuket?', 'transfer'],
  ['How do I get from Bangkok to Chiang Mai?', 'trains'], ['Is there a ferry from Phuket to Phi Phi?', 'trains'], ['Night train to Chiang Mai, how long?', 'trains'],
  ['Where should I stay in Bangkok?', 'hotels'], ['Best hotels near Siam?', 'hotels'], ['Where to stay in Phuket?', null],
  ['Best day trips from Bangkok?', 'tours'], ['How do I visit the floating market?', 'tours'], ['Things to do in Chiang Mai?', 'tours-cnx'],
  ['Phi Phi island tour from Phuket?', 'tours-phuket'], ['Island hopping in Krabi?', 'tours-krabi'],
];
for (const [q, want] of OCASES) {
  const o = offerTh(q, ''); const got = o ? o.id : null;
  if (got !== want) { fail++; console.log(`MISS offer for "${q}": got ${got}, want ${want}`); }
}
console.log(`${CASES.length - fail}/${CASES.length} questions find their note in the top ${N}; ${VCASES.length} visa verdict checks; ${OCASES.length} offer checks.`);
process.exit(fail ? 1 : 0);
