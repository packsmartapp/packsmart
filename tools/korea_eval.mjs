// Packy for South Korea search check (17 Dec 2026, B341): real traveller questions, each with what the note that
// should answer it says. Loads search() from api/_ask_korea.js and checks a matching note is in the top N handed to
// the model. No network, no AI call. Run from the repo root:  node tools/korea_eval.mjs   (-v lists the top notes)
// Add a question whenever a reader's Korea question gets a weak answer, so the fix stays fixed.
const { search } = await import(process.cwd() + '/api/_ask_korea.js');
const N = 5;
const V = process.argv.includes('-v');
// [question, regex a right note's title or text matches]
const CASES = [
  // (B347) prices, from docs/research/korea/prices-sources.md
  ['How much is the ticket for Gyeongbokgung Palace?', /palaces and jongmyo cost|3,000원/i],
  ['Is it free to enter the palaces if I wear hanbok?', /hanbok/i],
  ['What does the integrated palace ticket cost?', /integrated palace ticket/i],
  ['How much is the N Seoul Tower observatory?', /n seoul tower/i],
  ['How much does the Secret Garden tour cost?', /secret garden/i],
  ['What is the entrance fee for Seongsan Ilchulbong?', /seongsan/i],
  ['Is Bulguksa free?', /bulguksa/i],
  ['How much is the KTX from Seoul to Busan?', /ktx/i],
  ['Do I need a visa for South Korea?', /without a visa|needs a visa/i],
  ['Do Indians need a visa for Korea?', /needs a visa/i],
  ['Do I need a K-ETA?', /k-eta/i],
  ['Is the K-ETA exemption extended in 2027?', /2027/i],
  ['How much does the K-ETA cost?', /KRW 10,000/i],
  ['Is this K-ETA website real?', /fake|scam|official/i],
  ['Do I need an arrival card for Korea?', /arrival card/i],
  ['Do I need to give fingerprints at Korean immigration?', /fingerprint|biometric/i],
  // 19 Dec 2026 (B391, w231): the K-ETA and arrival card page
  ['Is the e-Arrival Card website down?', /maintenance|paper arrival card/i],
  ['How do I apply for K-ETA step by step?', /STEP 0|step by step/i],
  ['What photo do I need for the K-ETA?', /photo|JPG/i],
  ['Can I apply for K-ETA for my whole family?', /up to 9|family/i],
  ['My K-ETA was refused, what now?', /refus|denial|embassy/i],
  ['When can I submit the e-Arrival Card?', /3 days|72 hours|e-arrival/i],
  ['Do I need a customs declaration form at Incheon?', /customs/i],
  ['Can I use the automated gates at Incheon?', /smart entry|automated/i],
  ['How many bottles of alcohol can I bring into Korea?', /alcohol|bottle/i],
  ['How much cash can I bring into Korea?', /cash/i],
  ['Can I bring my medicine into Korea?', /medicine/i],
  ['How do I get a tax refund in Korea?', /tax refund/i],
  ['How much is the Seoul subway fare?', /fare/i],
  ['How do transfers work between bus and subway in Seoul?', /transfer/i],
  ['Where do I buy a T-money card?', /t-money/i],
  ['Can tourists use the Climate Card?', /climate card/i],
  ['When does the Seoul subway stop running?', /hours/i],
  ['How do I book the KTX to Busan?', /ktx|korail/i],
  ['Which station does the train to Busan leave from?', /seoul station/i],
  ['Is the KORAIL PASS worth it?', /korail pass/i],
  ['What happened to the SRT?', /sancheon|srt/i],
  ['How do I get around Busan?', /busan/i],
  ['How do I get from Gimhae airport to Busan?', /gimhae/i],
  ['How do I get around Jeju?', /jeju/i],
  ['Do taxis in Korea take cards?', /taxi/i],
  ['Does Google Maps work in Korea?', /naver|kakao|map/i],
  ['What is the emergency number in Korea?', /112|119/i],
  ['Is there an English tourist helpline in Korea?', /1330/i],
  ['Can I pay by card in Korea?', /card/i],
  ['Where can I change money in Seoul?', /exchange|bank/i],
  ['What plug does Korea use?', /220|plug/i],
  ['Seoul weather in January', /january|month by month|weather/i],
  ['When is the rainy season in Korea?', /rainy season|jangma/i],
  ['Is there yellow dust in spring?', /yellow dust|fine dust/i],
  ['When is Chuseok 2027?', /chuseok|holidays/i],
  ['When do cherry blossoms bloom in Seoul?', /cherry blossom/i],
  ['Can I wear hanbok to the palace for free?', /hanbok|etiquette/i],
  ['¿Necesito K-ETA para Corea?', /k-eta/i],
  // the airports note (incheon-gimpo-sources.md)
  ['How do I get from Incheon to Seoul Station?', /arex/i],
  ['How long is the AREX express?', /43Minutes|43 minutes/i],
  ['What time is the last train from Incheon airport?', /last/i],
  ['Which terminal is Korean Air at Incheon?', /terminal 2/i],
  ['Limousine bus to Myeongdong from Incheon', /limousine/i],
  ['How do I get from T1 to T2 at Incheon?', /shuttle/i],
  ['Taxi from Incheon airport to Seoul', /taxi/i],
  ['Can I sleep at Gimpo airport?', /11 p\.m\.|23:00/i],
  ['How do I get from Gimpo to Seoul?', /gimpo/i],
  ['Where can I buy a SIM card at Incheon?', /sim/i],
  ['I lost my bag at Incheon airport', /lost and found/i],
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
// (B345) a visa question naming a passport gets the verdict note from api/_visa_kr.js first; residence is not the passport
const { visaNote } = await import(process.cwd() + '/api/_ask_korea.js');
const VCASES = [['Do Indians need a visa for Korea?', 'India', 'You need a visa'], ['I am American, do I need a K-ETA?', 'United States', 'no K-ETA needed'],
  ['Can Thai citizens visit Korea without a visa?', 'Thailand', 'get a K-ETA'], ['Malaysian passport, how long can I stay?', 'Malaysia', 'get a K-ETA'],
  ['I have a Filipino passport but live in Dubai, do I need a visa?', 'Philippines', 'You need a visa'], ['Do I need a K-ETA with a Canadian passport?', 'Canada', 'no K-ETA needed'],
  ['Chinese passport, can I enter Korea visa-free?', 'China', 'You need a visa'], ['What is the K-ETA fee?', null, null], ['Is the subway open late?', null, null]];
let vfail = 0;
for (const [q, nat, want] of VCASES) {
  const v = visaNote(q, '');
  const ok = nat ? !!v && v.t.includes(': ' + nat + ' passport') && v.x.includes(want) && v.x.includes('/south-korea?src=packy#visa-check') : !v;
  if (!ok) { vfail++; console.log('MISS visa note: ' + q + ' => ' + (v ? v.t : 'none')); }
}
console.log(`${CASES.length - fail}/${CASES.length} questions find their note in the top ${N}; ${VCASES.length - vfail}/${VCASES.length} visa verdict checks.`);
process.exit(fail || vfail ? 1 : 0);
