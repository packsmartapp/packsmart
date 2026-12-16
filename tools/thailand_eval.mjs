// Packy for Thailand search check (16 Dec 2026): real traveller questions, each with what the note that should answer
// it says. Loads search() from api/_ask_thailand.js and checks a matching note is in the top N handed to the model.
// No network, no AI call. Run from the repo root:  node tools/thailand_eval.mjs   (-v lists the top notes)
// Add a question whenever a reader's Thailand question gets a weak answer, so the fix stays fixed.
const { search } = await import(process.cwd() + '/api/_ask_thailand.js');
const N = 5;
const V = process.argv.includes('-v');
// [question, regex a right note's title or text matches]
const CASES = [
  ['Do I need a visa for Thailand?', /visa exemption/i],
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
];
let fail = 0;
for (const [q, re] of CASES) {
  const top = search(q, N, '');
  const ok = top.some(p => re.test(p.t + ' ' + p.x));
  if (!ok) fail++;
  if (!ok || V) {
    console.log((ok ? 'ok   ' : 'MISS ') + q);
    top.forEach(p => console.log('       ' + p.t.slice(0, 110)));
  }
}
console.log(`${CASES.length - fail}/${CASES.length} questions find their note in the top ${N}.`);
process.exit(fail ? 1 : 0);
