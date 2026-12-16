// Thailand visa rules for the visa check on /thailand (16 Dec 2026, B304). Like api/_visa.js for Japan: a front desk,
// not a visa agent (D66). Every rule is copied from docs/research/thailand/entry-sources.md, read 16 Dec 2026: the
// Ministry of Foreign Affairs' Visa Division summary "The revision of Thailand's visa exemption and VoA schemes, 2026"
// (status as of 31 August 2026, effective 15 September 2026), TAT's newsroom (1 Sep 2026) and the Royal Thai Embassies
// (Washington DC 24 Nov 2026, New Delhi 4 Dec 2026, Copenhagen, Kuala Lumpur 29 Oct 2026).
// tools/visa_th_eval.mjs checks the lists against the note; run it after any change here or to the note.

export const CHECKED = '16 December 2026';
export const SRC = 'Ministry of Foreign Affairs of Thailand, Visa Division, "The revision of Thailand’s visa exemption and VoA schemes, 2026" (effective 15 September 2026); Tourism Authority of Thailand (1 September 2026); Royal Thai Embassies in Washington DC and New Delhi';

// the 60 countries and territories of the 30-day visa exemption (tourism), in the MFA summary's order, then the EU 27
const EU = [['austria', 'Austria'], ['belgium', 'Belgium'], ['bulgaria', 'Bulgaria'], ['croatia', 'Croatia'], ['cyprus', 'Cyprus'],
  ['czechia', 'Czechia'], ['denmark', 'Denmark'], ['estonia', 'Estonia'], ['finland', 'Finland'], ['france', 'France'],
  ['germany', 'Germany'], ['greece', 'Greece'], ['hungary', 'Hungary'], ['ireland', 'Ireland'], ['italy', 'Italy'],
  ['latvia', 'Latvia'], ['lithuania', 'Lithuania'], ['luxembourg', 'Luxembourg'], ['malta', 'Malta'], ['netherlands', 'Netherlands'],
  ['poland', 'Poland'], ['portugal', 'Portugal'], ['romania', 'Romania'], ['slovakia', 'Slovakia'], ['slovenia', 'Slovenia'],
  ['spain', 'Spain'], ['sweden', 'Sweden']];
export const EXEMPT30 = [['australia', 'Australia'], ['bahrain', 'Bahrain'], ['bhutan', 'Bhutan'], ['brunei', 'Brunei'],
  ['canada', 'Canada'], ['ukraine', 'Ukraine'], ['georgia', 'Georgia'], ['iceland', 'Iceland'], ['indonesia', 'Indonesia'],
  ['israel', 'Israel'], ['qatar', 'Qatar'], ['singapore', 'Singapore'], ['saudi', 'Saudi Arabia'], ['southafrica', 'South Africa'],
  ['usa', 'United States'], ['switzerland', 'Switzerland'], ['japan', 'Japan'], ['jordan', 'Jordan'], ['kuwait', 'Kuwait'],
  ['kyrgyzstan', 'Kyrgyzstan'], ['liechtenstein', 'Liechtenstein'], ['malaysia', 'Malaysia'], ['newzealand', 'New Zealand'],
  ['norway', 'Norway'], ['oman', 'Oman'], ['philippines', 'Philippines'], ['uae', 'United Arab Emirates'], ['uk', 'United Kingdom'],
  ['taiwan', 'Taiwan'], ['turkiye', 'Türkiye'], ['fiji', 'Fiji'], ['maldives', 'Maldives'], ['india', 'India'], ...EU];
// land borders: the 30-day exemption "no more than twice per calendar year", except these (TAT, 1 Sep 2026)
export const LAND_FREE = ['malaysia', 'brunei', 'indonesia', 'singapore'];
// 15-day visa exemption (MFA summary, TAT)
export const EXEMPT15 = [['seychelles', 'Seychelles'], ['mauritius', 'Mauritius']];
// bilateral agreements for ordinary passports (MFA summary): [key, name, days, note]
export const BILATERAL = [
  ['cambodia', 'Cambodia', 14, 'at international airports only'], ['myanmar', 'Myanmar', 14, 'at international airports only'],
  ['china', 'China', 30, ''], ['hongkong', 'Hong Kong', 30, ''], ['kazakhstan', 'Kazakhstan', 30, ''], ['laos', 'Laos', 30, ''],
  ['macao', 'Macao', 30, ''], ['mongolia', 'Mongolia', 30, ''], ['russia', 'Russia', 30, ''], ['timorleste', 'Timor-Leste', 30, ''],
  ['vietnam', 'Vietnam', 30, ''],
  ['argentina', 'Argentina', 90, ''], ['brazil', 'Brazil', 90, ''], ['chile', 'Chile', 90, ''], ['peru', 'Peru', 90, ''],
  ['korea', 'Republic of Korea', 90, ''],
];
// visa on arrival from 15 Sep 2026: three countries only, 2,000 baht (MFA summary)
export const VOA = [['azerbaijan', 'Azerbaijan'], ['belarus', 'Belarus'], ['serbia', 'Serbia']];
// passports on none of the lists that readers are likely to pick: the check says "plan on an e-visa", hedged
export const OTHER = [['pakistan', 'Pakistan'], ['bangladesh', 'Bangladesh'], ['srilanka', 'Sri Lanka'], ['nepal', 'Nepal'],
  ['nigeria', 'Nigeria'], ['ghana', 'Ghana'], ['kenya', 'Kenya'], ['egypt', 'Egypt'], ['morocco', 'Morocco'], ['ethiopia', 'Ethiopia'],
  ['iran', 'Iran'], ['iraq', 'Iraq'], ['lebanon', 'Lebanon'], ['uzbekistan', 'Uzbekistan'], ['tajikistan', 'Tajikistan'],
  ['armenia', 'Armenia'], ['mexico', 'Mexico'], ['colombia', 'Colombia'], ['ecuador', 'Ecuador'], ['venezuela', 'Venezuela'],
  ['albania', 'Albania'], ['northmacedonia', 'North Macedonia'], ['montenegro', 'Montenegro'], ['moldova', 'Moldova'],
  ['monaco', 'Monaco'], ['andorra', 'Andorra'], ['sanmarino', 'San Marino'], ['uruguay', 'Uruguay'], ['paraguay', 'Paraguay'],
  ['panama', 'Panama'], ['costarica', 'Costa Rica'], ['jamaica', 'Jamaica'], ['tunisia', 'Tunisia'], ['afghanistan', 'Afghanistan']];

export const PASSPORTS = [...EXEMPT30, ...EXEMPT15, ...BILATERAL.map(b => [b[0], b[1]]), ...VOA, ...OTHER]
  .sort((a, b) => a[1].localeCompare(b[1]));

const E30 = new Map(EXEMPT30), E15 = new Map(EXEMPT15), BI = new Map(BILATERAL.map(b => [b[0], b])), VA = new Map(VOA);
const NAME = new Map(PASSPORTS);

// a verdict for one passport: {kind, title, lines[]} in plain text; the page adds the common lines (TDAC, funds, care)
export function verdictTh(nat) {
  const name = NAME.get(nat);
  if (!name) return null;
  if (E30.has(nat)) {
    const lines = [`${name} is on the list of 60 countries and territories whose passport holders can visit Thailand for tourism for up to 30 days without a visa (from 15 September 2026).`,
      'An immigration officer may extend the stay once, by up to 30 more days, at their discretion (Royal Thai Embassy, Washington DC).',
      LAND_FREE.includes(nat) ? 'Arriving by land: the twice-a-year limit on land-border entries does not apply to your passport (TAT).'
        : 'Arriving by land: the visa exemption can generally be used no more than twice per calendar year at land borders (TAT).'];
    if (nat === 'india') lines.push('The Royal Thai Embassy in New Delhi: the 30-day exemption for Indian ordinary passports is "for tourism purposes ONLY" (4 December 2026).');
    return { kind: 'exempt', days: 30, title: 'No visa needed for a tourist trip of up to 30 days', lines };
  }
  if (E15.has(nat)) return { kind: 'exempt', days: 15, title: 'No visa needed for a tourist trip of up to 15 days',
    lines: [`${name} is one of two countries with a 15-day visa exemption for tourism (from 15 September 2026).`,
      'Arriving by land: it can generally be used no more than twice per calendar year at land borders (TAT).'] };
  if (BI.has(nat)) {
    const [, , d, note] = BI.get(nat);
    return { kind: 'exempt', days: d, title: `No visa needed for up to ${d} days`,
      lines: [`Thailand has a bilateral agreement with ${name}: ordinary passport holders can stay up to ${d} days without a visa${note ? ', ' + note : ''} (Ministry of Foreign Affairs summary).`] };
  }
  if (VA.has(nat)) return { kind: 'voa', days: 15, title: 'Visa on arrival, or an e-visa before you go',
    lines: [`From 15 September 2026, ${name} is one of three countries that can get a visa on arrival at designated immigration checkpoints. The fee is 2,000 baht (Ministry of Foreign Affairs summary).`,
      'A Thai embassy lists the conditions as: a stay of up to 15 days for tourism, the fee in cash in Thai baht, a completed form, one photo, a fully paid onward ticket used within 15 days, and 10,000 baht per person or 20,000 per family (Royal Thai Embassy, Copenhagen; its page dates from 2024, so check before you go).',
      'For a longer stay, apply for an e-visa before you travel.'] };
  return { kind: 'visa', days: 0, title: 'Plan on an e-visa before you travel',
    lines: [`${name} is not on the visa exemption, visa on arrival or bilateral lists in the Ministry of Foreign Affairs' summary of 1 September 2026, so plan on applying for a Thai e-visa before you travel. If you think your passport has a separate agreement, check with the Royal Thai Embassy.`] };
}

// the e-visa route: thaievisa.go.th, handled by the embassy for the country you are in (Kuala Lumpur FAQ)
export function evisaLine(resName) {
  return 'Apply on the official e-visa site, thaievisa.go.th. Applications are handled by the Thai embassy or consulate for the country you are in'
    + (resName ? ` (for you, ${resName})` : '') + '. Thai embassies advise applying at least 30 days before you travel and no more than 90 days before; processing time depends on the embassy.';
}

export const COMMON = [
  'Fill in the free Thailand Digital Arrival Card (TDAC) on tdac.immigration.go.th within 3 days before you arrive. It is not a visa, and you need it with or without one.',
  'Be ready to show money for your stay: for the visa exemption, Thai embassies give 20,000 baht per person or 40,000 baht per family (children under 12 exempt). Officers decide at the border.',
];
