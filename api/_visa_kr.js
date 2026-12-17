// South Korea visa rules for the visa check on /south-korea (17 Dec 2026, B344). Like api/_visa_th.js: a front desk,
// not a visa agent (D66). Every rule is copied from docs/research/korea/entry-sources.md, read 17 Dec 2026: the
// Ministry of Justice's K-ETA site (eligible countries and stay per entry, application guide, FAQ, the notice of
// 23 Nov 2026 extending the temporary K-ETA exemption to 31 Dec 2027), the list of 22 exempt countries and regions as
// last printed by the Korean Embassy in Singapore (2023; korea.net still counts 22 on 25 Nov 2026), the Korea Tourism
// Organization (2 Dec 2026), the e-Arrival Card site's maintenance notice and Korea Customs.
// Only passports whose stay the note quotes get a number; the six exempt ones the note gives no stay for say "set by
// country" and point to the K-ETA site. tools/visa_kr_eval.mjs checks the lists against the note.

export const CHECKED = '17 December 2026';
export const SRC = 'Ministry of Justice, K-ETA site (eligible countries, application guide, FAQ and notice of 23 November 2026); Korean Embassy in Singapore (list of 22, 2023); Korea Tourism Organization, Visa & Travel Requirements (2 December 2026); e-Arrival Card site';

// stay per entry on the K-ETA site's eligible-countries page: [key, name, number, unit, the page's wording]
export const STAY = [
  ['usa', 'United States', 90, 'days', '90 days'], ['uk', 'United Kingdom', 90, 'days', '90 days'],
  ['australia', 'Australia', 90, 'days', '90 days'], ['japan', 'Japan', 90, 'days', '90 days'],
  ['singapore', 'Singapore', 90, 'days', '90 days'], ['thailand', 'Thailand', 90, 'days', '90 days'],
  ['germany', 'Germany', 90, 'days', '90 days'], ['france', 'France', 90, 'days', '90 days'], ['italy', 'Italy', 90, 'days', '90 days'],
  ['spain', 'Spain', 90, 'days', '90 days'], ['ireland', 'Ireland', 90, 'days', '90 days'],
  ['hongkong', 'Hong Kong', 90, 'days', '90 days'], ['macao', 'Macao', 90, 'days', '90 days'], ['taiwan', 'Taiwan', 90, 'days', '90 days'],
  ['uae', 'United Arab Emirates', 90, 'days', '90 days'], ['israel', 'Israel', 90, 'days', '90 days'],
  ['turkiye', 'Türkiye', 90, 'days', '90 days'], ['brazil', 'Brazil', 90, 'days', '90 days'],
  ['argentina', 'Argentina', 90, 'days', '90 days'], ['chile', 'Chile', 90, 'days', '90 days'],
  ['malaysia', 'Malaysia', 3, 'months', '3 months'], ['netherlands', 'Netherlands', 3, 'months', '3 months'],
  ['greece', 'Greece', 3, 'months', '3 months'], ['newzealand', 'New Zealand', 3, 'months', '3 months'],
  ['switzerland', 'Switzerland', 3, 'months', '3 months'], ['belgium', 'Belgium', 3, 'months', '3 months'],
  ['luxembourg', 'Luxembourg', 3, 'months', '3 months'], ['mexico', 'Mexico', 3, 'months', '3 months'],
  ['canada', 'Canada', 6, 'months', '6 months'],
  ['portugal', 'Portugal', 90, 'days', '90 days in a row, and no more than 90 days within 180 days'],
  ['russia', 'Russia', 60, 'days', '60 days in a row, and no more than 90 days within 180 days'],
  ['kazakhstan', 'Kazakhstan', 30, 'days', '30 days in a row, and no more than 60 days within 180 days'],
  ['southafrica', 'South Africa', 30, 'days', '30 days'], ['saudi', 'Saudi Arabia', 30, 'days', '30 days'],
  ['oman', 'Oman', 30, 'days', '30 days'], ['bahrain', 'Bahrain', 30, 'days', '30 days'], ['brunei', 'Brunei', 30, 'days', '30 days'],
  ['fiji', 'Fiji', 30, 'days', '30 days'], ['monaco', 'Monaco', 30, 'days', '30 days'], ['cyprus', 'Cyprus', 30, 'days', '30 days'],
  ['lesotho', 'Lesotho', 60, 'days', '60 days'],
];
// on the list of 22 temporarily exempt from the K-ETA, but the note quotes no stay for them
export const STAY_UNREAD = [['austria', 'Austria'], ['denmark', 'Denmark'], ['finland', 'Finland'], ['norway', 'Norway'],
  ['poland', 'Poland'], ['sweden', 'Sweden']];
// the 22 countries and regions temporarily exempt from the K-ETA (to 31 Dec 2027), the Singapore embassy's order
export const KETA_EXEMPT = ['australia', 'austria', 'belgium', 'canada', 'denmark', 'finland', 'france', 'germany', 'hongkong',
  'italy', 'japan', 'macao', 'netherlands', 'newzealand', 'norway', 'poland', 'singapore', 'spain', 'sweden', 'taiwan', 'uk', 'usa'];
// not on the K-ETA list: a visa for a normal visit (the note names these five)
export const VISA = [['india', 'India'], ['philippines', 'Philippines'], ['indonesia', 'Indonesia'], ['vietnam', 'Vietnam'],
  ['china', 'China']];

export const PASSPORTS = [...STAY.map(s => [s[0], s[1]]), ...STAY_UNREAD, ...VISA].sort((a, b) => a[1].localeCompare(b[1]));

const NAME = new Map(PASSPORTS), ST = new Map(STAY.map(s => [s[0], s])), EX = new Set(KETA_EXEMPT), VI = new Map(VISA);
const the = n => /^(United|Netherlands|Philippines)/.test(n) ? 'the ' + n : n;
const THE = n => { const t = the(n); return t[0].toUpperCase() + t.slice(1); };

// a verdict for one passport: {kind, n, unit, title, lines[]} in plain text; the page adds the common lines.
// 'other' (a passport not in our list) gets the rule in general words.
export function verdictKr(nat) {
  if (nat === 'other') return { kind: 'check', n: 0, unit: '', title: 'Check your passport on the K-ETA list',
    lines: ['Passports on the eligible countries list on the K-ETA site (k-eta.go.kr) can visit South Korea without a visa, for a stay set by country, and need a K-ETA before they board unless their country is temporarily exempt.',
      'Passports not on that list need a visa from a Korean embassy or consulate, or as an e-visa on the Korea Visa Portal (visa.go.kr) where one is offered.'] };
  const name = NAME.get(nat);
  if (!name) return null;
  if (VI.has(nat)) return { kind: 'visa', n: 0, unit: '', title: 'You need a visa before you travel',
    lines: [`${THE(name)} is not on the K-ETA site's list of passports that can enter without a visa, so you need a visa for a normal visit (Ministry of Justice, K-ETA site; Korea Tourism Organization, 2 December 2026).`,
      'Apply before you book anything you can’t cancel. Visa types, fees, documents and processing times are set by the embassy: check its own page.'] };
  const s = ST.get(nat);
  const stay = s ? `${THE(name)}: ${s[4]} per entry (Ministry of Justice, K-ETA site, eligible countries).`
    : `${THE(name)} is on the K-ETA site's eligible countries list; the stay per entry is set by country and shown on that page.`;
  if (EX.has(nat)) return { kind: 'exempt', n: s ? s[2] : 0, unit: s ? s[3] : '', title: 'No visa, and no K-ETA needed until 31 December 2027',
    lines: ['Visa-free visit. ' + stay,
      `${THE(name)} is among the 22 countries and regions temporarily exempt from the K-ETA. The Ministry of Justice extended the exemption to 31 December 2027, Korean time (notice of 23 November 2026).`,
      'To confirm, start a K-ETA application at k-eta.go.kr and scan your passport: a "K-ETA exempt" message appears. The list of 22 was last printed in full by the Korean Embassy in Singapore in 2023; the 2026 notice says "currently exempt" countries.',
      'You may still apply and pay for a K-ETA, for example to skip the arrival card.'] };
  return { kind: 'keta', n: s ? s[2] : 0, unit: s ? s[3] : '', title: 'No visa needed, but get a K-ETA before you fly',
    lines: ['Visa-free visit. ' + stay,
      'Your passport is not in the temporary exemption, so you need an approved K-ETA before you board your plane or ship, unless you are 17 or under, or 65 or over, on the day you enter.',
      'The fee is KRW 10,000 plus a 3% online payment fee, not refunded if refused. It usually takes up to 72 hours (there is no express service) and lasts 3 years, or until your passport expires.',
      'Apply only at k-eta.go.kr or the K-ETA app: the government has appointed no agents. A K-ETA is not a visa and does not guarantee entry.'] };
}

// where to apply for a visa: the embassy for where you live, or the Korea Visa Portal (KTO, 2 Dec 2026)
export function applyLine(resName) {
  return 'Apply through the Korean embassy or consulate (or its visa application centre) for where you live'
    + (resName ? ` (for you, ${the(resName)})` : '') + ', or as an e-visa on the Korea Visa Portal, visa.go.kr, where one is offered. Help: the Immigration Contact Center, 1345 in Korea.';
}

export const COMMON = [
  'Arrival card: with a K-ETA you skip it; everyone else fills one in. The e-Arrival Card site (e-arrivalcard.go.kr, the only official one) is down for maintenance from 14 December 2026 to 6 January 2027, so until then use the paper card on the plane or at the airport.',
  'At immigration, visitors aged 17 or over give fingerprints and a face photo.',
  'Carrying more than USD 10,000 in cash or cheques? Declare it to customs when you arrive.',
];
