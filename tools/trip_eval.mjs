// Packy as a front desk for a whole trip (8 Dec 2026, owner): a broad trip question gets one question back with tappable
// answers (INTAKE), short replies in a trip chat carry it on, and once the chat has where and when Packy gets the site
// map of our own pages and the route button. No AI call: a fake model returns a fixed answer.
// Run from the repo root:  node tools/trip_eval.mjs
process.env.GEMINI_API_KEY = process.env.GEMINI_API_KEY || 'test';
let prompt = '';
globalThis.fetch = async (u, o) => { prompt = JSON.parse(o.body).contents[0].parts[0].text; return { ok: true, status: 200, json: async () => ({ candidates: [{ content: { parts: [{ text: 'Welcome!\nSource: JNTO\nNEXT: aaaaa | bbbbb | ccccc' }] } }] }) }; };
const { default: handler } = await import(process.cwd() + '/api/ask.js');
let n = 0, bad = 0; const log0 = console.log;
const ask = async (q, prev = '', ctx = [], qs = []) => { let out; console.log = () => {}; const r = { setHeader() {}, status() { return this; }, json(j) { out = j; return this; }, end() {} };
  await handler({ method: 'POST', headers: { origin: 'https://www.packsmartapp.com', 'x-forwarded-for': '10.2.0.' + (++n) }, body: { q, prev, ctx, qs, country: 'japan' } }, r); console.log = log0; return out; };
const fam = 'how can i visit Japan with a family of 4';
const CASES = [
  // [question, prev, earlier, intake regex or null, next regex or null, offer url regex or null, site map expected]
  [fam, '', [], /has not said where in Japan, when/, /Tokyo, Kyoto and Osaka/, null, true],
  ['Tokyo, Kyoto and Osaka', fam, [], /said where but not when/, /About a week/, null, true],
  ['About a week', 'Tokyo, Kyoto and Osaka', [{ q: fam }], null, /Would a guided tour be easier/, /japan-7-day-itinerary-budget/, true],
  // 9 Dec 2026 (D80): the guided-tour answer gets its brief and the multi-day tours button
  ['Would a guided tour be easier?', 'About a week', [{ q: fam }, { q: 'Tokyo, Kyoto and Osaka' }], null, null, /tourradar\.com/, true],
  ['We want 12 days in Japan in April', '', [], /has not said where in Japan\)/, /The cherry blossoms/, /japan-itinerary-10-14-days/, true],
  ['How do I get from Narita to Shinjuku?', 'Tokyo, Kyoto and Osaka', [{ q: fam }], null, null, null, true],
  ['How do I get from Narita to Shinjuku?', '', [], null, null, null, false],
  ['Do I need a visa for Japan?', fam, [], null, null, null, false],
];
for (const [q, prev, ctx, intake, next, offer, map] of CASES) {
  const o = await ask(q, prev, ctx);
  const errs = [];
  if (intake ? !intake.test(prompt) : /INTAKE \(/.test(prompt) && !/visa/i.test(q)) errs.push('intake');
  if (next && !next.test(JSON.stringify(o.next))) errs.push('next ' + JSON.stringify(o.next));
  if (offer && !(o.offer && offer.test(o.offer.url))) errs.push('offer ' + JSON.stringify(o.offer));
  if (!/visa/i.test(q) && map !== /SITE MAP/.test(prompt)) errs.push('site map');
  if (errs.length) { bad++; log0('FAIL ' + q + ': ' + errs.join(', ')); }
}
// a cost question (8 Dec 2026, owner): never opens with "I can't", and its chips keep costing the trip
{ const realF = globalThis.fetch;
  globalThis.fetch = async (u, o) => { prompt = JSON.parse(o.body).contents[0].parts[0].text; return { ok: true, status: 200, json: async () => ({ candidates: [{ content: { parts: [{ text: "I can't price your flights from Jakarta or your hotels yet, but I can share some checked transport costs: the Keisei Access Express is about 1,290 yen.\nSource: Keisei\nNEXT: What is the cheapest train from the airport? | How much are regional rail passes?" }] } }] }) }; };
  const o = await ask('what will be my cost for 4 people from Jakarta?');
  globalThis.fetch = realF;
  if (!/^Here are the checked transport costs/.test(o.answer) || !/children pay/.test(JSON.stringify(o.next)) || /cheapest train/.test(JSON.stringify(o.next))) { bad++; log0('FAIL cost answer: ' + o.answer.slice(0, 80) + ' ' + JSON.stringify(o.next)); }
  CASES.push(3); }
// the whole chat (8 Dec 2026, owner): something said five questions ago still counts
{ const qs = ['I am from Manila, planning a family trip of 4', 'When do the cherry blossoms bloom in Tokyo?'];
  const ctx = [{ q: 'Where can I see them at night?' }, { q: 'What should I pack?' }, { q: 'How do I get from Narita to Ueno?' }];
  await ask('What documents do I need for the visa?', 'How do I get from Narita to Ueno?', ctx, qs);
  if (!/Passport: the Philippines/.test(prompt) || !/EARLIER QUESTIONS IN THIS CHAT/.test(prompt)) { bad++; log0('FAIL older questions: visa'); }
  await ask('Which area is good to stay in Kyoto?', 'How do I get from Narita to Ueno?', ctx, qs);
  if (!/TRAVELLER SO FAR: from the Philippines, family trip of 4|TRAVELLER SO FAR: from the Philippines/.test(prompt)) { bad++; log0('FAIL older questions: traveller so far ' + (/TRAVELLER SO FAR[^\n]*/.exec(prompt) || [''])[0]); }
  CASES.push(1, 2); }
// Okinawa (11 Dec 2026, owner): a package tour question about Okinawa gets the tours button and the "check whether a
// tour includes Okinawa" line; a package question about Kyoto does not
{ const o = await ask('Are there package tours to Okinawa?');
  if (!/OKINAWA: the traveller is going to Okinawa/.test(prompt) || !(o.offer && /tourradar\.com/.test(o.offer.url))) { bad++; log0('FAIL okinawa tours: ' + JSON.stringify(o.offer)); }
  await ask('Is there a package tour that covers Kyoto?');
  if (/OKINAWA: the traveller/.test(prompt)) { bad++; log0('FAIL okinawa line on a Kyoto question'); }
  CASES.push(4, 5); }
log0(bad ? bad + ' wrong' : CASES.length + '/' + CASES.length + ' trip questions right');
process.exit(bad ? 1 : 0);
