// Packy's visa check (6 Dec 2026, D66): api/_visa.js against the official note and against traveller questions.
// 1. The table: 74 visa-exempt countries and regions, each named in the note's MOFA exemption section, the 15 and 30 day
//    stays as MOFA states them, and the eVISA lists as MOFA's eVISA page names them.
// 2. Questions: the passport and residence Packy reads, and the verdict it hands the AI (visa or no visa, how to apply).
// No network, no AI call. Run from the repo root:  node tools/visa_eval.mjs   (-v prints every note)
// Add a question whenever a reader's visa question gets a weak or wrong answer.
import fs from 'fs';
const V = await import(process.cwd() + '/api/_visa.js');
const note = fs.readFileSync('docs/research/japan-visa-sources.md', 'utf8');
let fail = 0;
const bad = m => { fail++; console.log('FAIL ' + m); };

// 1. the table against the note
const flat = t => t.replace(/\s+/g, ' ');
const exSec = flat(note).slice(flat(note).indexOf('## MOFA: Exemption of Visa'), flat(note).indexOf('## MOFA: Visa Application Form'));
if (!exSec.includes('74 countries and regions')) bad('the note no longer says 74 countries and regions');
if (V.EXEMPT.length !== 74) bad('EXEMPT has ' + V.EXEMPT.length + ' entries, MOFA lists 74');
for (const [, name, days] of V.EXEMPT) {
  if (!exSec.includes(name)) bad('not in the note\'s exemption list: ' + name);
  const want = /^(Indonesia|Thailand)$/.test(name) ? 15 : /^(Brunei|Qatar)$/.test(name) ? 30 : 90;
  if (days !== want) bad(name + ' has ' + days + ' days, MOFA says ' + want);
}
if (!/'15 days' for Indonesia and Thailand, '30 days' for Brunei and Qatar/.test(exSec)) bad('the period-of-stay line changed in the note');
const evSec = flat(note).slice(flat(note).indexOf('## MOFA: The JAPAN eVISA system'), flat(note).indexOf('## MOFA: FAQ about JAPAN eVISA'));
if (!/Australia, Brazil, Cambodia, Canada, Saudi Arabia, South Africa, Taiwan, United Kingdom, U\.S\.A\./.test(evSec)) bad('eVISA online list changed in the note');
if (!/Hong Kong, India, Indonesia, Macau, Mongolia, the Republic of Korea, Singapore and United Arab Emirates/.test(evSec)) bad('eVISA agency list changed in the note');
if (V.EVISA_ONLINE.length !== 9 || V.EVISA_AGENCY.length !== 8) bad('eVISA lists are not 9 online and 8 agency');

// 2. questions: [question, passport key, residence key, regex the note must match, regex it must not match]
const CASES = [
  ['Do Indian passport holders need a visa for Japan?', 'india', '', /not on MOFA's list.*a visa is needed.*VFS Global/s],
  ['Do Indians need a visa for Japan?', 'india', '', /a visa is needed/],
  ['I live in Dubai with an Indian passport, do I need a visa for Japan?', 'india', 'uae', /a visa is needed.*Residents of United Arab Emirates can get the JAPAN eVISA, but apply through an accredited agency/s, /VFS Global's Japan visa centres/],
  ['Indian living in Singapore, how to get Japan visa', 'india', 'singapore', /accredited agency/],
  ['I am Indian but live in London, do I need a visa for Japan?', 'india', 'uk', /apply for the JAPAN eVISA online/],
  ['do i need a visa for japan if i have a german passport but live in india', 'germany', 'india', /no visa is needed.*up to 90 days.*6 months/s],
  ['Do US passport holders need a visa for Japan?', 'usa', '', /no visa is needed.*90 days/s],
  ['Do Americans need a visa for Japan?', 'usa', '', /no visa is needed/],
  ['I am British, do I need a visa for Japan?', 'uk', '', /no visa is needed.*6 months/s],
  ['Do Australians need a visa to visit Japan?', 'australia', '', /no visa is needed/],
  ['Do Thai people need a visa for Japan?', 'thailand', '', /up to 15 days.*ePassport/s],
  ['Indonesian passport, visa for Japan?', 'indonesia', '', /up to 15 days.*registered an ICAO-compliant ePassport.*JAVES site.*Visa Exemption Registration Notice/s],
  ['Do Brazilians need a visa for Japan?', 'brazil', '', /no visa is needed.*ePassport/s],
  ['Does a Qatari need a visa for Japan?', 'qatar', '', /up to 30 days/],
  ['Uruguayan passport issued in 2025, can I visit Japan without a visa?', 'uruguay', '', /16 April 2025/],
  ['Do Filipinos need a visa for Japan?', 'philippines', '', /a visa is needed.*packaged tour/s],
  ['Chinese citizen, do I need a visa for Japan?', 'china', '', /a visa is needed/],
  ['Do Vietnamese need a visa for Japan?', 'vietnam', '', /a visa is needed/],
  ['Do Pakistanis need a visa for Japan?', 'pakistan', '', /a visa is needed.*embassy or consulate/s, /eVISA online/],
  ['Nigerian passport, do I need a Japan visa?', 'nigeria', '', /a visa is needed/],
  ['Do Colombians need a visa for Japan?', 'colombia', '', /strictly examined/],
  ['Do Malaysians need a visa for Japan?', 'malaysia', '', /no visa is needed.*ePassport/s],
  ['Do South Africans need a visa for Japan?', 'southafrica', '', /a visa is needed.*eVISA online/s],
  ['Brazilian living in Canada, visa for Japan?', 'brazil', 'canada', /no visa is needed/],
  // the rest of the world (6 Dec 2026) and names that hide inside other names
  ['Do Cameroonians need a visa for Japan?', 'cameroon', '', /a visa is needed.*embassy or consulate/s],
  ['Papua New Guinea passport, visa for Japan?', 'png', '', /a visa is needed/],
  ['DR Congo passport, visa for Japan?', 'drc', '', /a visa is needed/],
  ['South Sudanese, visa for Japan?', 'southsudan', '', /a visa is needed/],
  ['North Korean passport, do I need a visa for Japan?', 'northkorea', '', /a visa is needed/],
  ['Do South Koreans need a visa for Japan?', 'korea', '', /no visa is needed/],
  ['Guinea-Bissau passport, visa for Japan?', 'guineabissau', '', /a visa is needed/],
  ['Ivorian, do I need a visa for Japan?', 'ivorycoast', '', /a visa is needed/],
  ['Do Dominicans need a visa for Japan?', 'dominicanrep', '', /no visa is needed/],
  ['Trinidadian living in Canada, Japan visa?', 'trinidad', 'canada', /a visa is needed.*eVISA online/s],
  ['Do I need a visa for Japan?', '', '', /PASSPORT NOT GIVEN/],
  ['visa for Japan?', '', '', /PASSPORT NOT GIVEN/],
  ['I am from Bangalore, how do I apply for Japan visa?', '', 'india', /PASSPORT NOT GIVEN.*VFS Global/s],
  ['How long does a Japan visa take from Mumbai?', '', 'india', /VFS Global/],
  ['Can I show a screenshot of my eVISA at the airport?', '', '', /PASSPORT NOT GIVEN|VISA CHECK/],
];
const NOTVISA = ['Can I pay with Visa in Japan?', 'Is Visa accepted at ATMs in Japan?', 'Do shops take Visa cards?', 'Can I use my Visa debit card at 7-Eleven?'];
const verbose = process.argv.includes('-v');
let ok = 0;
for (const [q, nat, res, rx, notRx] of CASES) {
  const p = V.parse(q), n = V.visaCheck(q);
  const good = p.nat === nat && p.res === res && rx.test(n) && !(notRx && notRx.test(n));
  if (good) ok++; else bad(q + '  read ' + JSON.stringify(p) + ' want ' + JSON.stringify({ nat, res }));
  if (verbose || !good) console.log('     ' + n.split('\n').slice(1, -1).join(' ').slice(0, 400));
}
// 3. the fixed-words answer (no AI): [question, regex it must match, or null when the question must go to the AI]
const DIRECT = [
  ['Do I need a visa for Japan?', /Which passport do you hold/],
  ['Do Indians need a visa for Japan?', /\*\*You need a visa\.\*\*.*VFS Global/s],
  ['Indian passport, I live in Dubai. Do I need a visa for Japan?', /You need a visa.*the United Arab Emirates.*accredited agency/s],
  ['Do Americans need a visa for Japan?', /No visa needed.*The United States.*up to 90 days/s],
  ['Do Thai people need a visa for Japan?', /up to 15 days.*ePassport/s],
  ['Do Pakistanis need a visa for Japan?', /You need a visa.*tell me which/s],
  ['What documents do I need for a Japan visa?', null],
  ['How long does the Japan visa take at VFS?', null],
  ['Can I show a screenshot of my eVISA?', null],
  ['I am visiting my sister, do I need a visa for Japan?', null],
];
for (const [q, rx] of DIRECT) {
  const a = V.visaAnswer(q);
  const good = rx ? !!a && rx.test(a.text) && /Source: Ministry of Foreign Affairs of Japan/.test(a.text) && !/\b(?:they|their|themselves)\b/.test(a.text.split("One condition")[0]) : a === null;
  if (good) ok++; else bad('fixed answer: ' + q + '\n     ' + (a ? a.text.slice(0, 300) : 'null'));
}
// 4. the page's and the email's verdict: every passport in the list, every residence
for (const [k] of V.PASSPORTS) for (const [r] of V.RESIDENCES) {
  const v = V.verdictFor(k, r);
  if (!v || (!v.exempt && !/[a-z]\.$/.test(v.route)) || /\(Ministry|\.\.|\bthey\b|\btheir\b/.test(v.route)) { bad('verdictFor ' + k + ' / ' + r + ': ' + JSON.stringify(v && v.route)); break; }
}
if (V.PASSPORTS.length < 195 || V.RESIDENCES.length < V.PASSPORTS.length) bad('PASSPORTS or RESIDENCES changed size');
for (const q of NOTVISA) { if (V.isVisaQ(q)) bad('card question read as a visa question: ' + q); else ok++; }
// 5. other languages (6 Dec 2026, B114): which messages Packy translates first, then Packy's flow with the AI stubbed
//    (the stub returns the translation a person would give; the verdict must come from api/_visa.js, the language passed on)
const LANG = [
  ['necesito visa para japon con pasaporte mexicano', true], ['Preciso de visto para o Japão com passaporte brasileiro?', true],
  ["Est-ce que j'ai besoin d'un visa pour le Japon ?", true], ['Brauche ich ein Visum für Japan?', true], ['Apakah saya perlu visa ke Jepang?', true],
  ['kya mujhe japan ke liye visa chahiye', true], ['क्या मुझे जापान के लिए वीज़ा चाहिए?', true], ['日本のビザは必要ですか', true],
  ['去日本需要签证吗？', true], ['일본 비자가 필요한가요?', true], ['Нужна ли виза в Японию?', true], ['هل أحتاج تأشيرة لليابان؟', true],
  ['Do I need a visa for Japan?', false], ['visa for Japan?', false], ['Indian passport', false], ['Can I pay with Visa in Japan?', false],
];
for (const [q, want] of LANG) { if (V.isForeignVisaQ(q) === want) ok++; else bad('language check: ' + q + ' read as ' + (want ? 'English' : 'another language')); }
process.env.GEMINI_API_KEY = 'test';
const { default: handler } = await import(process.cwd() + '/api/ask.js');
const TR = {
  'necesito visa para japon con pasaporte mexicano': ['Spanish', 'Do I need a visa for Japan with a Mexican passport?', true],
  '¿Necesito visa para Japón? Soy camerunés y vivo en España': ['Spanish', 'Do I need a visa for Japan? I am Cameroonian and I live in Spain', true],
  'Brauche ich ein Visum für Japan als Inder, wohnhaft in Dubai?': ['German', 'Do I need a visa for Japan as an Indian living in Dubai?', true],
  'soy mexicano': ['Spanish', 'I am Mexican', true],
  '¿Puedo pagar con Visa en Japón?': ['Spanish', 'Can I pay with Visa in Japan?', false],
  'नरीता एयरपोर्ट से टोक्यो कैसे जाएँ?': ['Hindi', 'How do I get from Narita Airport to Tokyo?', false],
  '¿Necesito visa para Tailandia con pasaporte indio?': ['Spanish', 'Do I need a visa for Thailand with an Indian passport?', true],
};
let prompt = '', aiDown = false;
const realFetch = globalThis.fetch;
globalThis.fetch = async (url, o) => {
  const t = JSON.parse(o.body).contents[0].parts[0].text;
  if (t.startsWith('Translate')) { const [language, english, entry_visa] = TR[t.split('MESSAGE: ')[1]]; return { ok: true, status: 200, json: async () => ({ candidates: [{ content: { parts: [{ text: JSON.stringify({ language, english, entry_visa }) }] } }] }) }; }
  prompt = t;
  return aiDown ? { ok: false, status: 402, json: async () => ({ error: { status: 'PAYMENT' } }) } : { ok: true, status: 200, json: async () => ({ candidates: [{ content: { parts: [{ text: 'ok' }] } }] }) };
};
const log0 = console.log; let n = 0;
const ask = async (q, prev = '') => { let out; prompt = ''; console.log = () => {}; const r = { setHeader() {}, status() { return this; }, json(j) { out = j; return this; }, end() {} };
  await handler({ method: 'POST', headers: { origin: 'https://www.packsmartapp.com', 'x-forwarded-for': '10.0.0.' + (++n) }, body: { q, prev, country: 'japan' } }, r); console.log = log0; return out; };
const FLOW = [
  ['necesito visa para japon con pasaporte mexicano', '', /Passport: Mexico\. Mexico is on MOFA's list/, 'Spanish'],
  ['¿Necesito visa para Japón? Soy camerunés y vivo en España', '', /Passport: Cameroon\. .*a visa is needed/, 'Spanish'],
  ['Brauche ich ein Visum für Japan als Inder, wohnhaft in Dubai?', '', /Passport: India\..*United Arab Emirates/, 'German'],
  ['soy mexicano', '¿Necesito visa para Japón?', /Passport: Mexico\./, 'Spanish'],
  ['¿Puedo pagar con Visa en Japón?', '', null, 'Spanish'],
];
for (const [q, prev, rx, lang] of FLOW) {
  const o = await ask(q, prev);
  const good = o && o.ok && (!rx || !o.offer) && (rx ? rx.test(prompt) : !/VISA CHECK/.test(prompt)) && prompt.includes('ANSWER LANGUAGE: ' + lang);
  if (good) ok++; else bad('other language: ' + q + '\n     ' + prompt.slice(0, 300));
}
// a passport named on its own, no visa word (live email reply, 6 Dec 2026): the fixed visa answer; other passport talk is not a visa question
aiDown = false;
for (const [q, rx] of [['I have french passport.', /No visa needed\.\*\* France/], ['French passport holder here', /No visa needed\.\*\* France/], ['I have an Indian passport', /You need a visa\.\*\* India/],
  ['I lost my passport at Narita, what do I do?', null], ['Can I use my passport to buy a Suica?', null]]) {
  const o = await ask(q);
  const good = rx ? (o && rx.test(o.answer || '')) : !/VISA CHECK/.test(prompt);
  if (good) ok++; else bad('lone passport: ' + q + '\n     ' + String(o && o.answer).slice(0, 200));
}
aiDown = true;
const down = await ask('necesito visa para japon con pasaporte mexicano');
if (down && /^Sorry, I can only answer in English right now\.[\s\S]*No visa needed\.\*\* Mexico/.test(down.answer)) ok++; else bad('AI down, Spanish: ' + (down && down.answer));
// every question in another language (6 Dec 2026), not only visa questions: searched in English, answered in the reader's language;
// an English question makes no translation call
{ let calls = 0; const f0 = globalThis.fetch; globalThis.fetch = async (u, o) => { calls++; return f0(u, o); };
  aiDown = false;
  const titles = () => (prompt.match(/NOTE \d+ \([^)]*\)/g) || []).join(' | ');
  await ask('नरीता एयरपोर्ट से टोक्यो कैसे जाएँ?'); const hiCalls = calls, hi = titles(), hiPrompt = prompt;
  calls = 0; await ask('How do I get from Narita Airport to Tokyo?'); const en = titles();
  if (hiCalls === 2 && calls === 1 && hi && hi === en && /ANSWER LANGUAGE: Hindi/.test(hiPrompt) && !/VISA CHECK/.test(hiPrompt) && !/ANSWER LANGUAGE/.test(prompt)) ok += 2;
  else bad('Hindi vs English: ' + hiCalls + '/' + calls + ' calls, same notes ' + (hi === en));
  globalThis.fetch = f0; }
// where the traveller is from, said earlier in the chat (8 Dec 2026, owner's test: "I am from Manila", then "What
// documents do I need?" got India's VFS list): the verdict is the Philippines' and India's lists stay out
for (const [q, prev, rx] of [['What documents do I need for the visa?', 'I am planning for cherry blossom in Japan, I am from Manila.', /Passport: the Philippines[\s\S]*JVAC[\s\S]*gratis/],
  ['What are the visa fees?', 'I am planning for cherry blossom in Japan, I am from Manila.', /Passport: the Philippines/],
  ['What documents do I need for a Japan visa?', 'We live in Hanoi and want to see the cherry blossoms', /Passport: Viet Nam/]]) {
  const o = await ask(q, prev);
  if (o && o.ok && rx.test(prompt) && /never give India's lists/.test(prompt) && !/Japan in India|Embassy of Japan in India/.test(prompt)) ok++; else bad('chat origin: ' + q + '\n     ' + prompt.slice(0, 400));
}
{ const o = await ask('What documents do I need for the visa?', 'I live in Mumbai and hold an Indian passport');
  if (o && o.ok && /Passport: India/.test(prompt) && !/never give India's lists/.test(prompt)) ok++; else bad('India keeps its lists: ' + prompt.slice(0, 300)); }
// a trip question that says where the traveller is from (8 Dec 2026, owner's test): the visa sentence is fixed words after
// the answer, never the AI's (it once said Indonesia needs a visa); the AI gets no visa notes for it
for (const [q, rx] of [['what will be the cost for 4 people, from Indonesia?', /don't need a visa for a stay of up to 15 days once you register your ePassport/],
  ['I am planning for cherry blossom in Japan, I am from Manila.', /Philippine passport, you need a visa/],
  ['We are a family from Jakarta, what should we pack for April?', /Indonesian passport, you don't need a visa/]]) {
  const o = await ask(q);
  if (o && o.ok && rx.test(o.answer) && /do not mention visas/.test(prompt) && !/\(japan visa >|\(Japan visa/i.test(prompt)) ok++; else bad('visa line: ' + q + '\n     ' + (o && o.answer) + '\n     ' + prompt.slice(0, 200));
}
globalThis.fetch = realFetch;

// 6. a visa for another country (6 Dec 2026): Packy checks Japan only, never Japan's verdict for another country
const DEST = [
  ['Do US citizens need a visa for Vietnam?', 'Vietnam'], ['Do Indians need a visa for Thailand?', 'Thailand'], ['Do I need a visa for Korea?', 'the Republic of Korea'],
  ['Thailand visa for Indians', 'Thailand'], ['Do I need a UK visa?', 'the United Kingdom'], ['Schengen visa for Indians', 'the Schengen area'],
  ['Do I need a transit visa in China on the way to Japan?', 'China'], ['Indian passport, do I need a visa for South Korea after Japan?', 'the Republic of Korea'],
  ['Do Indians need a visa for Japan?', ''], ['Japan visa for Indians', ''], ['Can I apply for the Japan visa in Dubai?', ''], ['Canadian visa for Japan?', ''],
  ['UK passport visa Japan', ''], ['I live in Singapore, Indian passport, visa for Japan', ''], ['Do Thai people need a visa for Japan?', ''],
  ['Do I need a visa for Japan if I transit through Korea?', ''], ['Do Indians with a US visa need a Japan visa?', ''],
  ['Japan tourist visa for Pakistani', ''], ['Is Japan visa free for Indians with a UK visa?', ''], ['I have a Canadian PR, do I need a visa for Japan?', ''],
  ['Do I need a visa for Saudi Arabia?', 'Saudi Arabia'], ['I am flying to Japan via Singapore, do I need a visa?', ''], ['Do I need a transit visa in Japan on my way to the USA?', ''],
];
for (const [q, want] of DEST) { const got = V.otherDest(q); if (got === want) ok++; else bad('other country: ' + q + ' read ' + JSON.stringify(got) + ' want ' + JSON.stringify(want)); }
globalThis.fetch = async (url, o) => {
  const t = JSON.parse(o.body).contents[0].parts[0].text;
  if (t.startsWith('Translate')) { const [language, english, entry_visa] = TR[t.split('MESSAGE: ')[1]]; return { ok: true, status: 200, json: async () => ({ candidates: [{ content: { parts: [{ text: JSON.stringify({ language, english, entry_visa }) }] } }] }) }; }
  prompt = t; return { ok: true, status: 200, json: async () => ({ candidates: [{ content: { parts: [{ text: 'ok' }] } }] }) };
};
aiDown = false;
const d1 = await ask('Do US citizens need a visa for Vietnam?');
if (d1 && /only check \*\*Japan's\*\*.*Vietnam/s.test(d1.answer) && !/No visa needed/.test(d1.answer) && !prompt) ok++; else bad('other country, English: ' + (d1 && d1.answer));
const d2 = await ask('Indian passport, do I need a visa for South Korea after Japan?');
if (d2 && /You need a visa\.[\s\S]*For the Republic of Korea, I can only check Japan/.test(d2.answer)) ok++; else bad('Japan and another country: ' + (d2 && d2.answer));
const d3 = await ask('¿Necesito visa para Tailandia con pasaporte indio?');
if (d3 && /OTHER COUNTRY: .*Thailand/.test(prompt) && !/NOTE 1|Passport: India/.test(prompt) && /ANSWER LANGUAGE: Spanish/.test(prompt)) ok++; else bad('other country, Spanish: ' + prompt.slice(0, 300));
globalThis.fetch = realFetch;

console.log('\n' + ok + '/' + (CASES.length + NOTVISA.length + DIRECT.length + LANG.length + FLOW.length + 1 + DEST.length + 3 + 2 + 5 + 3 + 4) + ' visa questions right' + (fail ? ', ' + fail + ' failure(s)' : ''));
if (fail) process.exit(1);
