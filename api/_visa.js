// Japan visa rules for Packy (6 Dec 2026, D66: Packy on visas is a front desk, not an agent).
// Every rule here is copied from docs/research/japan-visa-sources.md (MOFA's "Exemption of Visa (Short-Term Stay)",
// dated 1 Sep 2025, and "The JAPAN eVISA system", dated 15 May 2026; the Embassy of Japan in India; VFS Global),
// read 6 Dec 2026 from the owner's screenshots. tools/visa_eval.mjs checks the table against the note and the answers
// for many passports; run it after any change here or to the note.
// visaCheck(text) reads the traveller's passport and country of residence from the question (and the chat before it)
// and returns a note Packy puts first, so the AI only phrases a verdict it cannot change. It never guesses: a passport
// it cannot read means "ask which passport and where you live".

export const CHECKED = '6 December 2026';
export const SRC_EXEMPT = "Ministry of Foreign Affairs of Japan, \"Exemption of Visa (Short-Term Stay)\", dated 1 September 2025";
export const SRC_EVISA = "Ministry of Foreign Affairs of Japan, \"The JAPAN eVISA system\", dated 15 May 2026";

// MOFA's conditions, in its words (Notes 1 to 11 of the exemption page)
const C = {
  reg: 'visas are not required only for those who have registered an ICAO-compliant ePassport with the diplomatic missions of Japan (registration valid three years or until the passport expires, whichever comes first)',
  epass: 'visas are not required only for holders of an ePassport in compliance with ICAO standards; those who do not hold such an ePassport are requested to obtain a visa in advance, otherwise they will be refused entry',
  myepass: 'visas are not required only for holders of an ePassport in compliance with ICAO standards; those who do not hold one are advised to obtain a visa in advance, otherwise they will be strictly examined and may be refused entry',
  mrp: 'visas are not required only for holders of a Machine-Readable Passport (MRP) in compliance with ICAO standards; those who do not hold one are advised to obtain a visa in advance, otherwise they will be strictly examined and may be refused entry',
  tw: 'the visa exemption is limited to passport holders with a personal ID number',
  hk: 'visas are not required only for holders of an HKSAR passport, or a British National Overseas (BNO) passport with the right of residence in Hong Kong',
  mo: 'visas are not required only for holders of a Macao SAR passport',
  six: 'the exemption permits stays of up to 6 months; to stay more than 90 days, apply for an extension to the Ministry of Justice (Regional Immigration Bureau) before the permitted period of stay expires',
  uy: 'the new Uruguayan ordinary passport issued after 16 April 2025 without a place of birth on the data page is not recognised as valid by the Japanese government; the exemption applies only to holders of the old version of the passport',
};

// [key, name, days, condition]: the 74 countries and regions on MOFA's list
export const EXEMPT = [
  ['brunei', 'Brunei', 30, ''], ['indonesia', 'Indonesia', 15, C.reg], ['malaysia', 'Malaysia', 90, C.myepass],
  ['korea', 'Republic of Korea', 90, ''], ['singapore', 'Singapore', 90, ''], ['thailand', 'Thailand', 15, C.epass],
  ['hongkong', 'Hong Kong', 90, C.hk], ['macao', 'Macao', 90, C.mo], ['taiwan', 'Taiwan', 90, C.tw],
  ['canada', 'Canada', 90, ''], ['usa', 'United States', 90, ''],
  ['argentina', 'Argentina', 90, ''], ['bahamas', 'Bahamas', 90, ''], ['barbados', 'Barbados', 90, C.mrp],
  ['brazil', 'Brazil', 90, C.epass], ['chile', 'Chile', 90, ''], ['costarica', 'Costa Rica', 90, ''],
  ['dominicanrep', 'Dominican Republic', 90, ''], ['elsalvador', 'El Salvador', 90, ''], ['guatemala', 'Guatemala', 90, ''],
  ['honduras', 'Honduras', 90, ''], ['panama', 'Panama', 90, C.epass], ['paraguay', 'Paraguay', 90, C.epass],
  ['peru', 'Peru', 90, C.epass], ['mexico', 'Mexico', 90, C.six], ['suriname', 'Suriname', 90, ''], ['uruguay', 'Uruguay', 90, C.uy],
  ['australia', 'Australia', 90, ''], ['newzealand', 'New Zealand', 90, ''],
  ['israel', 'Israel', 90, ''], ['qatar', 'Qatar', 30, C.reg], ['turkiye', 'Turkiye', 90, C.mrp], ['uae', 'United Arab Emirates', 90, C.epass],
  ['lesotho', 'Lesotho', 90, C.mrp], ['mauritius', 'Mauritius', 90, ''], ['tunisia', 'Tunisia', 90, ''],
  ['andorra', 'Andorra', 90, ''], ['austria', 'Austria', 90, C.six], ['belgium', 'Belgium', 90, ''], ['bulgaria', 'Bulgaria', 90, ''],
  ['croatia', 'Croatia', 90, ''], ['cyprus', 'Cyprus', 90, ''], ['czech', 'Czech Republic', 90, ''], ['denmark', 'Denmark', 90, ''],
  ['estonia', 'Estonia', 90, ''], ['finland', 'Finland', 90, ''], ['france', 'France', 90, ''], ['germany', 'Germany', 90, C.six],
  ['greece', 'Greece', 90, ''], ['hungary', 'Hungary', 90, ''], ['iceland', 'Iceland', 90, ''], ['ireland', 'Ireland', 90, C.six],
  ['italy', 'Italy', 90, ''], ['latvia', 'Latvia', 90, ''], ['liechtenstein', 'Liechtenstein', 90, C.six], ['lithuania', 'Lithuania', 90, ''],
  ['luxembourg', 'Luxembourg', 90, ''], ['malta', 'Malta', 90, ''], ['monaco', 'Monaco', 90, ''], ['montenegro', 'Montenegro', 90, C.epass],
  ['netherlands', 'Netherlands', 90, ''], ['northmacedonia', 'North Macedonia', 90, ''], ['norway', 'Norway', 90, ''], ['poland', 'Poland', 90, ''],
  ['portugal', 'Portugal', 90, ''], ['romania', 'Romania', 90, ''], ['sanmarino', 'San Marino', 90, ''], ['serbia', 'Serbia', 90, C.epass],
  ['slovakia', 'Slovakia', 90, ''], ['slovenia', 'Slovenia', 90, ''], ['spain', 'Spain', 90, ''], ['sweden', 'Sweden', 90, ''],
  ['switzerland', 'Switzerland', 90, C.six], ['uk', 'United Kingdom', 90, C.six],
];

// Not on the list but named by MOFA (Note 10), or common passports we must recognise to say "a visa is needed"
const OTHER = { colombia: 'Colombia', india: 'India', china: 'China', philippines: 'the Philippines', vietnam: 'Viet Nam',
  pakistan: 'Pakistan', bangladesh: 'Bangladesh', srilanka: 'Sri Lanka', nepal: 'Nepal', russia: 'Russia', ukraine: 'Ukraine',
  southafrica: 'South Africa', saudi: 'Saudi Arabia', egypt: 'Egypt', nigeria: 'Nigeria', kenya: 'Kenya', ghana: 'Ghana',
  cambodia: 'Cambodia', myanmar: 'Myanmar', mongolia: 'Mongolia', kazakhstan: 'Kazakhstan', uzbekistan: 'Uzbekistan',
  iran: 'Iran', iraq: 'Iraq', jordan: 'Jordan', lebanon: 'Lebanon', morocco: 'Morocco', ethiopia: 'Ethiopia',
  oman: 'Oman', kuwait: 'Kuwait', bahrain: 'Bahrain', laos: 'Laos', bhutan: 'Bhutan', maldives: 'the Maldives',
  venezuela: 'Venezuela', ecuador: 'Ecuador', bolivia: 'Bolivia', cuba: 'Cuba', jamaica: 'Jamaica', fiji: 'Fiji', georgia: 'Georgia',
  armenia: 'Armenia', azerbaijan: 'Azerbaijan', belarus: 'Belarus', albania: 'Albania', bosnia: 'Bosnia and Herzegovina', moldova: 'Moldova',
  // the rest of the world (6 Dec 2026): not on MOFA's list of 74, so a visa is needed
  afghanistan: 'Afghanistan', algeria: 'Algeria', angola: 'Angola', antigua: 'Antigua and Barbuda', belize: 'Belize', benin: 'Benin', botswana: 'Botswana', burkinafaso: 'Burkina Faso', burundi: 'Burundi', caboverde: 'Cabo Verde', cameroon: 'Cameroon', car: 'the Central African Republic', chad: 'Chad', comoros: 'Comoros', drc: 'the Democratic Republic of the Congo', congo: 'the Republic of the Congo', djibouti: 'Djibouti', dominica: 'Dominica', eqguinea: 'Equatorial Guinea', eritrea: 'Eritrea', eswatini: 'Eswatini', gabon: 'Gabon', gambia: 'the Gambia', grenada: 'Grenada', guinea: 'Guinea', guineabissau: 'Guinea-Bissau', guyana: 'Guyana', haiti: 'Haiti', ivorycoast: 'Côte d\'Ivoire', kiribati: 'Kiribati', kosovo: 'Kosovo', kyrgyzstan: 'Kyrgyzstan', liberia: 'Liberia', libya: 'Libya', madagascar: 'Madagascar', malawi: 'Malawi', mali: 'Mali', marshallislands: 'the Marshall Islands', mauritania: 'Mauritania', micronesia: 'Micronesia', mozambique: 'Mozambique', namibia: 'Namibia', nauru: 'Nauru', nicaragua: 'Nicaragua', niger: 'Niger', northkorea: 'North Korea', palau: 'Palau', palestine: 'Palestine', png: 'Papua New Guinea', rwanda: 'Rwanda', stkitts: 'Saint Kitts and Nevis', stlucia: 'Saint Lucia', stvincent: 'Saint Vincent and the Grenadines', samoa: 'Samoa', saotome: 'Sao Tome and Principe', senegal: 'Senegal', seychelles: 'Seychelles', sierraleone: 'Sierra Leone', solomonislands: 'the Solomon Islands', somalia: 'Somalia', southsudan: 'South Sudan', sudan: 'Sudan', syria: 'Syria', tajikistan: 'Tajikistan', tanzania: 'Tanzania', timorleste: 'Timor-Leste', togo: 'Togo', tonga: 'Tonga', trinidad: 'Trinidad and Tobago', turkmenistan: 'Turkmenistan', tuvalu: 'Tuvalu', uganda: 'Uganda', vanuatu: 'Vanuatu', yemen: 'Yemen', zambia: 'Zambia', zimbabwe: 'Zimbabwe' };
// Indonesia's online registration (owner, 7 Dec 2026, from the Consulate-General of Japan in Medan's "Informasi Visa" page,
// dated 4 November 2026; docs/research/japan-visa-sources.md): shown with the Indonesia verdict, after MOFA's condition
// the Embassy of Japan in the Philippines (owner's screenshot of its visa page, read 8 Dec 2026; docs/research/japan-visa-sources.md)
export const PH_EMB = 'For applicants living in the Philippines (Embassy of Japan in the Philippines, visa page, read 8 December 2026): tourists apply through the JVAC (Japan Visa Application Centre), weekdays from 8:40 AM, and get a receipt with an 8-digit application number; processing takes at least one week (five working days) from the Embassy\'s acceptance, and can take longer if more documents or an interview are needed, so apply early (no early release for a departure date). The temporary visitor visa for Philippine nationals is free of charge (gratis), but the JVAC charges its own handling fee (ask the JVAC for the rate). A group or family travelling together for the same purpose should, as a rule, apply together. Documents are not returned; the reason for a refusal is not given, and you can re-apply for the same purpose only after six months. The Embassy\'s document list is not in PackSmart\'s notes: say the JVAC or the Embassy\'s visa page lists the documents.';
export const JAVES_ID = 'In Indonesia you can register your ePassport online on the JAVES site and receive a Visa Exemption Registration Notice; then you do not need to go to the visa centre for the sticker. Registering at the visa centre instead carries the centre\'s administrative fee (Consulate-General of Japan in Medan, page dated 4 November 2026).';
const COLOMBIA = 'Nationals of Colombia are advised to obtain a visa in advance, otherwise they will be strictly examined and may be refused entry (MOFA, Note 10).';

// JAPAN eVISA by country of residence (MOFA's eVISA page, 15 May 2026)
export const EVISA_ONLINE = ['australia', 'brazil', 'cambodia', 'canada', 'saudi', 'southafrica', 'taiwan', 'uk', 'usa'];
export const EVISA_AGENCY = ['hongkong', 'india', 'indonesia', 'macao', 'mongolia', 'korea', 'singapore', 'uae'];
const EVISA_OWN = { china: 'nationals of China who reside in China', philippines: 'nationals of the Philippines who reside in the Philippines and join a packaged tour organized by designated travel agencies', vietnam: 'nationals of Viet Nam who reside in Viet Nam and join a packaged tour organized by designated travel agencies' };

// How travellers write each country: names, short forms and demonyms (lowercase; matched on word boundaries)
const NAMES = {
  brunei: 'brunei|bruneian', indonesia: 'indonesia|indonesian', malaysia: 'malaysia|malaysian', korea: "south korea|(?<!north |people's republic of )korea|(?<!north )korean|republic of korea",
  singapore: 'singapore|singaporean', thailand: 'thailand|thai', hongkong: 'hong kong|hongkong|hong konger|hkSAR|bno', macao: 'macao|macau|macanese',
  taiwan: 'taiwan|taiwanese', canada: 'canada|canadian', usa: 'usa|u\\.s\\.a\\.?|u\\.s\\.|united states|america|american', argentina: 'argentina|argentine|argentinian',
  bahamas: 'bahamas|bahamian', barbados: 'barbados|barbadian|bajan', brazil: 'brazil|brazilian', chile: 'chile|chilean', costarica: 'costa rica|costa rican',
  dominicanrep: 'dominican republic|dominican', elsalvador: 'el salvador|salvadoran|salvadorean', guatemala: 'guatemala|guatemalan', honduras: 'honduras|honduran',
  panama: 'panama|panamanian', paraguay: 'paraguay|paraguayan', peru: 'peru|peruvian', mexico: 'mexico|mexican', suriname: 'suriname|surinamese', uruguay: 'uruguay|uruguayan',
  australia: 'australia|australian|aussie', newzealand: 'new zealand|new zealander|nz', israel: 'israel|israeli', qatar: 'qatar|qatari',
  turkiye: 'turkiye|türkiye|turkey|turkish', uae: 'uae|u\\.a\\.e\\.?|united arab emirates|emirati|emirates|dubai|abu dhabi|sharjah', lesotho: 'lesotho|basotho|mosotho', mauritius: 'mauritius|mauritian',
  tunisia: 'tunisia|tunisian', andorra: 'andorra|andorran', austria: 'austria|austrian', belgium: 'belgium|belgian', bulgaria: 'bulgaria|bulgarian', croatia: 'croatia|croatian',
  cyprus: 'cyprus|cypriot', czech: 'czech republic|czechia|czech', denmark: 'denmark|danish|dane', estonia: 'estonia|estonian', finland: 'finland|finnish|finn',
  france: 'france|french', germany: 'germany|german', greece: 'greece|greek', hungary: 'hungary|hungarian', iceland: 'iceland|icelandic|icelander',
  ireland: '(?<!northern )ireland|irish', italy: 'italy|italian', latvia: 'latvia|latvian', liechtenstein: 'liechtenstein', lithuania: 'lithuania|lithuanian',
  luxembourg: 'luxembourg|luxembourgish', malta: 'malta|maltese', monaco: 'monaco|monegasque', montenegro: 'montenegro|montenegrin', netherlands: 'netherlands|holland|dutch',
  northmacedonia: 'north macedonia|macedonia|macedonian', norway: 'norway|norwegian', poland: 'poland|polish', portugal: 'portugal|portuguese', romania: 'romania|romanian',
  sanmarino: 'san marino|sammarinese', serbia: 'serbia|serbian', slovakia: 'slovakia|slovak', slovenia: 'slovenia|slovenian|slovene', spain: 'spain|spanish',
  sweden: 'sweden|swedish|swede', switzerland: 'switzerland|swiss', uk: 'uk|u\\.k\\.|united kingdom|britain|great britain|british|england|scotland|scottish|wales|welsh|northern ireland',
  colombia: 'colombia|colombian', india: 'india|indian', china: 'china|chinese|prc', philippines: 'philippines|filipino|filipina|philippine', vietnam: 'vietnam|viet nam|vietnamese',
  pakistan: 'pakistan|pakistani', bangladesh: 'bangladesh|bangladeshi', srilanka: 'sri lanka|sri lankan|srilankan', nepal: 'nepal|nepali|nepalese', russia: 'russia|russian',
  ukraine: 'ukraine|ukrainian', southafrica: 'south africa|south african', saudi: 'saudi arabia|saudi', egypt: 'egypt|egyptian', nigeria: 'nigeria|nigerian', kenya: 'kenya|kenyan',
  ghana: 'ghana|ghanaian', cambodia: 'cambodia|cambodian', myanmar: 'myanmar|burmese|burma', mongolia: 'mongolia|mongolian', kazakhstan: 'kazakhstan|kazakh',
  uzbekistan: 'uzbekistan|uzbek', iran: 'iran|iranian', iraq: 'iraq|iraqi', jordan: 'jordan|jordanian', lebanon: 'lebanon|lebanese', morocco: 'morocco|moroccan',
  ethiopia: 'ethiopia|ethiopian', oman: 'oman|omani', kuwait: 'kuwait|kuwaiti', bahrain: 'bahrain|bahraini', laos: 'laos|lao|laotian', bhutan: 'bhutan|bhutanese',
  maldives: 'maldives|maldivian', venezuela: 'venezuela|venezuelan', ecuador: 'ecuador|ecuadorian', bolivia: 'bolivia|bolivian', cuba: 'cuba|cuban', jamaica: 'jamaica|jamaican',
  fiji: 'fiji|fijian', georgia: 'georgia|georgian', armenia: 'armenia|armenian', azerbaijan: 'azerbaijan|azerbaijani|azeri', belarus: 'belarus|belarusian',
  albania: 'albania|albanian', bosnia: 'bosnia and herzegovina|bosnia|bosnian', moldova: 'moldova|moldovan',
  afghanistan: 'afghanistan|afghan',
  algeria: 'algeria|algerian',
  angola: 'angola|angolan',
  antigua: 'antigua and barbuda|antigua|antiguan|barbudan',
  belize: 'belize|belizean',
  benin: 'benin|beninese',
  botswana: 'botswana|motswana|batswana',
  burkinafaso: 'burkina faso|burkinabe|burkinabè',
  burundi: 'burundi|burundian',
  caboverde: 'cabo verde|cape verde|cape verdean|cabo verdean',
  cameroon: 'cameroon|cameroonian',
  car: 'central african republic|central african',
  chad: '(?<!(?:i\'m|i am|im|name is|this is) )chad|chadian',
  comoros: 'comoros|comorian',
  drc: 'democratic republic of (?:the )?congo|dr congo|d\\.r\\. congo|drc|congo-kinshasa',
  congo: '(?<!dr |d\\.r\\. |democratic republic of |democratic republic of the )(?:republic of (?:the )?)?congo(?!-kinshasa)|congo-brazzaville|congolese',
  djibouti: 'djibouti|djiboutian',
  dominica: 'dominica',
  eqguinea: 'equatorial guinea|equatoguinean',
  eritrea: 'eritrea|eritrean',
  eswatini: 'eswatini|swaziland|swazi',
  gabon: 'gabon|gabonese',
  gambia: 'gambia|gambian',
  grenada: 'grenada|grenadian',
  guinea: '(?<!new |equatorial |papua new )guinea(?!-bissau| bissau)|guinean',
  guineabissau: 'guinea-bissau|guinea bissau|bissau-guinean',
  guyana: 'guyana|guyanese',
  haiti: 'haiti|haitian',
  ivorycoast: 'cote d\'ivoire|côte d\'ivoire|ivory coast|ivorian',
  kiribati: 'kiribati|i-kiribati',
  kosovo: 'kosovo|kosovar|kosovan',
  kyrgyzstan: 'kyrgyzstan|kyrgyz|kirghiz',
  liberia: 'liberia|liberian',
  libya: 'libya|libyan',
  madagascar: 'madagascar|malagasy',
  malawi: 'malawi|malawian',
  mali: 'mali|malian',
  marshallislands: 'marshall islands|marshallese',
  mauritania: 'mauritania|mauritanian',
  micronesia: 'micronesia|micronesian',
  mozambique: 'mozambique|mozambican',
  namibia: 'namibia|namibian',
  nauru: 'nauru|nauruan',
  nicaragua: 'nicaragua|nicaraguan',
  niger: 'niger|nigerien',
  northkorea: 'north korean|north korea|dprk|democratic people\'s republic of korea',
  palau: 'palau|palauan',
  palestine: 'palestine|palestinian',
  png: 'papua new guinea|png|papua new guinean',
  rwanda: 'rwanda|rwandan',
  stkitts: 'saint kitts and nevis|st\\.? kitts|kittitian',
  stlucia: 'saint lucia|st\\.? lucia|saint lucian|st\\.? lucian',
  stvincent: 'saint vincent and the grenadines|saint vincent|st\\.? vincent|vincentian',
  samoa: '(?<!american )samoa|samoan',
  saotome: 'sao tome and principe|são tomé and príncipe|sao tome|são tomé',
  senegal: 'senegal|senegalese',
  seychelles: 'seychelles|seychellois',
  sierraleone: 'sierra leone|sierra leonean',
  solomonislands: 'solomon islands|solomon islander',
  somalia: 'somalia|somali',
  southsudan: 'south sudan|south sudanese',
  sudan: '(?<!south )sudan|(?<!south )sudanese',
  syria: 'syria|syrian',
  tajikistan: 'tajikistan|tajik',
  tanzania: 'tanzania|tanzanian',
  timorleste: 'timor-leste|timor leste|east timor|timorese',
  togo: 'togo|togolese',
  tonga: 'tonga|tongan',
  trinidad: 'trinidad and tobago|trinidad|trinidadian|tobagonian',
  turkmenistan: 'turkmenistan|turkmen',
  tuvalu: 'tuvalu|tuvaluan',
  uganda: 'uganda|ugandan',
  vanuatu: 'vanuatu|ni-vanuatu',
  yemen: 'yemen|yemeni',
  zambia: 'zambia|zambian',
  zimbabwe: 'zimbabwe|zimbabwean',
};
// cities people name for where they live
const CITY = { india: 'mumbai|delhi|new delhi|bangalore|bengaluru|chennai|kolkata|hyderabad|pune|ahmedabad|kochi|gurugram|gurgaon|noida|lucknow|chandigarh|jaipur|goa|kerala|karnataka|maharashtra|tamil nadu|gujarat|punjab',
  uk: 'london|manchester|edinburgh|birmingham|glasgow', usa: 'new york|california|texas|chicago|san francisco|los angeles|seattle|boston',
  canada: 'toronto|vancouver|montreal', australia: 'sydney|melbourne|brisbane|perth', singapore: '', uae: '', hongkong: '', korea: 'seoul|busan',
  saudi: 'riyadh|jeddah', southafrica: 'johannesburg|cape town', brazil: 'sao paulo|são paulo|rio de janeiro' };

const NAME_OF = Object.fromEntries([...EXEMPT.map(e => [e[0], e[1]]), ...Object.entries(OTHER)]);
const RX = Object.fromEntries(Object.entries(NAMES).map(([k, v]) => [k, new RegExp('(?:^|[^a-z])(?:' + v + ')s?(?![a-z])', 'i')]));
const CRX = Object.fromEntries(Object.entries(CITY).filter(([, v]) => v).map(([k, v]) => [k, new RegExp('(?:^|[^a-z])(?:' + v + ')(?![a-z])', 'i')]));

// a visa question (not a Visa card)
export const VISAQ = /\bvisas?\b(?! (?:card|debit|credit|contactless|payment|logo))|e-?visa|visa[- ]free|visa exemption|\bvfs\b|issuance notice|landing permission|entry requirements?|do i need .{0,20}(?:permit|visa)|can i (?:enter|visit|travel to) japan (?:with|on) (?:a|an|my) .{0,25}passport|passport holders?\b/i;
const NOT_VISA = /(?:use|pay|paying|accept(?:ed|s)?|take|takes|my) (?:a |my )?visa(?! (?:for|to|on|application|fee))|visa (?:or|and) (?:mastercard|master card|amex|jcb)|visa card|visa debit|visa credit/i;
const MONEYQ = /\b(?:pay|paying|payment|card|cards|atm|atms|cash|withdraw\w*|accept\w*|contactless)\b/i;
const ENTRYQ = /\b(?:need|apply|applying|application|passport|embassy|consulate|vfs|e-?visa|entry|enter|exempt\w*|holders?)\b/i;
export function isVisaQ(text) { return VISAQ.test(text) && !NOT_VISA.test(text) && !(MONEYQ.test(text) && !ENTRYQ.test(text)); }

// A visa for another country (6 Dec 2026): Packy checks Japan only. "Do US citizens need a visa for Vietnam?" had got
// Japan's verdict for Americans. Returns the other country's name, or '' when the question is about Japan.
const DEST_EXTRA = { schengen: [/schengen/i, 'the Schengen area'], europe: [/(?:^|[^a-z])(?:europe|european union|\beu\b)(?![a-z])/i, 'Europe'] };
const DEST_CUE = /(?:transit(?:ing)?(?: visa)?|visas?|e-?visas?|visa[- ]free|enter|entry|visit|visiting|travel(?:l?ing)? to|go(?:ing)? to|fly(?:ing)? to|trip to)\s+(for|to|into|through|via|in|at)\s+(?:the\s+)?([a-z .'-]{2,40})/gi;
const dcut = x => ' ' + x.split(/\b(?:after|before|then|from|while|on|with|for|and|or|but|if|as|when|by|during|next|this|in)\b|[,.?!;]/)[0] + ' ';
const DEMONYM = /(?:ians?|ans|ese|ish|ers|is|[a-z]{3}i)$/;   // "Indians", "Pakistani", "Thai"   // "visa for Indians" is about the traveller, not where they go
function countryIn(head) {
  const k = findIn(head, RX)[0];
  if (!k) return '';
  const tok = head.match(RX[k])[0].replace(/[^a-z .'-]/g, '').trim();
  return DEMONYM.test(tok) && !/^(?:maldives|bahamas|philippines|comoros|seychelles)$/.test(tok) ? '' : k;
}
const theName = m => { const n = m === 'Viet Nam' ? 'Vietnam' : m; return /^(?:the |The )/.test(n) || !/^(?:United|Republic|Netherlands|Bahamas|Dominican Republic|Czech)/.test(n) ? n : 'the ' + n; };   // the reader's spelling here; MOFA's "Viet Nam" stays in Japan's verdict
export function otherDest(text) {
  const s = ' ' + String(text || '').toLowerCase().replace(/[’']/g, "'") + ' ';
  for (const [, [rx, name]] of Object.entries(DEST_EXTRA)) if (rx.test(s)) return name;
  for (const m of s.matchAll(DEST_CUE)) {
    if (/^(?:in|at)$/.test(m[1]) && !/^transit/.test(m[0])) continue;   // "visa in Dubai" is where they apply
    const head = dcut(m[2]);
    if (/japan/.test(head)) continue;
    const k = countryIn(head);
    if (k) return theName(NAME_OF[k] || k);
  }
  // "Thailand visa", "a UK visa": a country noun right before "visa"
  for (const m of s.matchAll(/([a-z]+(?: [a-z]+){0,2})\s+(?:tourist |transit |e-?)?visas?(?![a-z])/g)) {
    if (/(?:with|have|has|holding|hold|got|valid|my|own)\s+(?:an?\s+|the\s+)?[a-z]+$/.test(m[1])) continue;   // "with a UK visa": a visa they hold
    if (/japan|passport|citizen|national|resident|holder|living|live/.test(m[1])) continue;
    const k = countryIn(' ' + m[1].split(/\b(?:a|an|the|need|my|get|for)\b/).pop() + ' ');
    if (k) return theName(NAME_OF[k] || k);
  }
  return '';
}
export function otherDestAnswer(name, alsoJapan) {
  const t = `I can only check **Japan's** visa rules, so I can't tell you about ${name}. For ${name}, please check its official immigration or government visa website, or its embassy or consulate where you live, before you book.`;
  return alsoJapan ? t : t + '\n\nIf Japan is on your trip too, tell me your passport and where you live, and I\'ll check Japan for you.';
}

// Visa questions in other languages (6 Dec 2026, B114). Packy has the AI translate such a question into English first
// (api/ask.js), then the English check above decides the verdict, and the AI writes it in the reader's language.
// These words only decide whether to translate; the verdict never comes from them.
const VISA_WORDS = /visa|visado|visto|visum|vízum|vize|wiz[ay]|vīza|viisa|виз|віз|تأشير|فيزا|ویزا|वीज़ा|वीजा|विज़ा|विजा|ভিসা|விசா|వీసా|ವೀಸಾ|വിസ|ビザ|査証|签证|簽證|비자|วีซ่า|thị thực|pasaporte|passaporte|passeport|reisepass|paspor|паспорт/i;
const EN_WORDS = /(?:^|[^a-z'])(?:i|i'm|im|do|does|did|need|for|the|an?|my|to|is|are|was|can|could|what|how|with|from|am|have|has|live|living|which|should|will|get|it|its|in|on|at|of|by|and|or|when|where|there|open|closed|best|worth|near|any|from|this|that|these|about|much|many|cost|price|fee|free|take|cards?|number|time|times|way|go|going|visit|visiting|day|days|night|you|your|me|we|our|us|be|if|after|before|than|then|still|why|who|kids?|plan|trip|cheap|cheapest|how|tell|show|which|vs|or|not|no|yes|there|here|walk|train|bus|airport|station|ticket|tickets|open|lit|up|season|expected|legal|cover|entrance|close)(?![a-z'])/gi;
// common words of other languages written in Latin letters (Spanish, Portuguese, French, German, Italian, Dutch, Indonesian/Malay, Tagalog, Hindi/Urdu in English letters, Turkish, Vietnamese without marks)
const FO_WORDS = /(?:^|[^a-z'])(?:de|da|do|llego|ir|için|icin|mi|mı|gerekli|var|nasıl|para|por|como|que|el|la|los|las|del|en|es|una|un|y|necesito|puedo|hay|donde|cuanto|cuanta|soy|vivo|tengo|quiero|se|con|com|não|nao|uma|você|voce|eu|preciso|sou|moro|onde|quanto|je|le|les|des|est|pour|avec|une|du|au|j'ai|suis|ai|besoin|ich|und|der|die|das|ist|nicht|für|fur|mit|wie|wo|kann|brauche|bin|ein|eine|il|di|che|per|sono|posso|dove|ho|bisogno|het|een|van|voor|ik|heb|apakah|saya|ke|yang|dan|untuk|bisa|berapa|dari|ada|perlu|tidak|ang|ng|sa|po|mga|ba|kya|hai|hain|mujhe|liye|chahiye|kaise|kahan|kitna|mein|ka|ki|ko|hoon|hu|aap|nahi|bhi|ye|yeh|kaun|ben|bir|mi|nasil|nerede|toi|ban|khong|co|di|bao|nhieu)(?![a-z'])/gi;
export function looksEnglish(text) {
  const t = String(text || '');
  if (/[^\u0000-ɏ‘-‟¿¡]/.test(t)) return false;   // another script: Devanagari, Arabic, CJK, Cyrillic...
  if (/[¿¡]/.test(t)) return false;
  const en = (t.match(EN_WORDS) || []).length, fo = (t.match(FO_WORDS) || []).length;
  if (en || fo) return en > fo;
  if (/[ñãõçàâêîôûèìòùäöüß¿¡]/i.test(t)) return false;
  // no common word either way ("Narita Shinjuku", "mexicano"): English unless it is one or two unknown words
  const words = t.toLowerCase().replace(/[?!.,;:()"]/g, ' ').split(/\s+/).filter(Boolean);
  return words.length > 2 || words.every(w => EN_SHORT.test(w) || Object.values(RX).some(rx => rx.test(' ' + w + ' ')));
}
const EN_SHORT = /^(?:visas?|e-?visas?|japan|japanese|need|needed|required|for|to|a|an|the|i|i'm|im|am|my|do|passport|passports|holder|holders|citizen|national|living|live|in|from|and|resident|yes|no|ok|okay|thanks|thank|please|tourist|tourism|entry|how|what|which|hi|hello|tokyo|kyoto|osaka)$/;
export function isForeignVisaQ(text) { return !looksEnglish(text) && VISA_WORDS.test(String(text || '')); }

// where a phrase sits: "I live in Dubai" (residence) or "Indian passport" (passport)
const RES_CUE = /(?:live|living|lives|reside|residing|resident|based|settled)\s+(?:in|at|of)\s+(?:the\s+)?([a-z .'-]{2,40})/gi;
const cut = x => ' ' + x.split(/\b(?:with|for|on|and|but|as|holding|hold|have|having|do|does|can|need|needs|travel\w*|visit\w*|going)\b|[,.?!]/)[0] + ' ';
function findIn(s, rx) { const hits = []; for (const k in rx) { const m = s.match(rx[k]); if (m) hits.push([m.index, k]); } return hits.sort((a, b) => a[0] - b[0]).map(h => h[1]); }
export function parse(text) {
  const s = ' ' + String(text || '').toLowerCase().replace(/[’']/g, "'") + ' ';
  let res = '';
  for (const m of s.matchAll(RES_CUE)) { const k = findIn(cut(m[1]), RX)[0] || findIn(cut(m[1]), CRX)[0]; if (k) { res = k; break; } }
  // passport: "<x> passport", "<x> national/citizen", "I'm <demonym>", "from <x>"; else the first country named that is not the residence
  const strip = res ? s.replace(RES_CUE, (all, g) => all.slice(0, all.length - g.length).replace(/\S+/g, ' ') + g.slice(cut(g).trim().length)) : s;
  let nat = '';
  const pm = strip.match(/([a-z .'-]{2,40})\s+(?:passport|passports|national|nationals|citizen|citizens|citizenship|nationality)/);
  if (pm) nat = findIn(' ' + pm[1].split(/\b(?:an?|the|my|with|on|hold|have|holding)\b/).pop() + ' ', RX).pop() || '';
  if (!nat && /\bus (?:passport|citizen|national)/.test(strip)) nat = 'usa';
  if (!nat) { const m2 = strip.match(/(?:passport|citizen|national)\s+(?:of|from)\s+(?:the\s+)?([a-z .'-]{2,40})/); if (m2) nat = findIn(' ' + m2[1] + ' ', RX)[0] || ''; }
  if (!nat) nat = findIn(strip.replace(/\bjapan(?:ese)?\b/g, ' '), RX).filter(k => k !== res)[0] || '';
  if (nat === 'uae' && /dubai|abu dhabi|sharjah/.test(s) && !/emirati|uae (?:passport|national|citizen)/.test(s)) { if (!res) res = 'uae'; nat = findIn(strip.replace(/\bjapan(?:ese)?\b|dubai|abu dhabi|sharjah|emirates|uae/g, ' '), RX)[0] || ''; }
  if (!res) { const cityRes = findIn(s, CRX)[0]; if (cityRes) res = cityRes; }
  return { nat, res };
}

function routeFor(res) {
  if (!res) return '';
  const where = NAME_OF[res] || res;
  if (EVISA_ONLINE.includes(res)) return `Residents of ${where} can apply for the JAPAN eVISA online, on the JAPAN eVISA website (single entry, tourism, up to 90 days) (${SRC_EVISA}). For other purposes, apply at the Japanese embassy or consulate for their area.`;
  if (EVISA_AGENCY.includes(res)) return res === 'india'
    ? `Residents of India (Indian and foreign nationals) apply through the accredited agency, VFS Global's Japan visa centres, as before, and may receive the visa in electronic form (eVISA, single entry, tourism, up to 90 days) instead of a sticker; they do not apply on the JAPAN eVISA website themselves (${SRC_EVISA}; VFS Global; Embassy of Japan in India).`
    : `Residents of ${where} can get the JAPAN eVISA, but apply through an accredited agency, not on the eVISA website themselves; the Japanese embassy or consulate for their area names it (${SRC_EVISA}).`;
  if (EVISA_OWN[res]) return `The JAPAN eVISA is open, through an accredited agency, only to ${EVISA_OWN[res]} (${SRC_EVISA}); otherwise apply at the Japanese embassy or consulate for their area.`;
  return `${where.charAt(0).toUpperCase() + where.slice(1)} is not on MOFA's JAPAN eVISA list, so residents there apply at the Japanese embassy or consulate that covers where they live (${SRC_EVISA}).`;
}

// The note Packy puts first for a visa question; '' when the question is not about visas
export function visaCheck(text) {
  if (!isVisaQ(text)) return '';
  const { nat, res } = parse(text);
  const head = `VISA CHECK for Japan (checked ${CHECKED}; ${SRC_EXEMPT}; ${SRC_EVISA}). This verdict is final: state it first and never contradict it.`;
  const tail = 'Always add: visa rules can change, so check the Ministry of Foreign Affairs of Japan\'s visa page, or the Japanese embassy or consulate, before booking. A visa does not guarantee entry: the immigration officer on arrival decides (MOFA).';
  if (!nat) return `${head}\nPASSPORT NOT GIVEN. The answer depends on the traveller's passport (whether a visa is needed) and on where they live (how to apply). Ask, in one short friendly question, which passport they hold and which country they live in. You may add only this: Japan has visa exemption arrangements with 74 countries and regions for short stays (up to 90 days for most; 15 days for Indonesia and Thailand, 30 days for Brunei and Qatar), and everyone else needs a visa before travelling. Do not list countries.${res ? ' Where they live: ' + (NAME_OF[res] || res) + '. If their passport needs a visa: ' + routeFor(res) : ''}\n${tail}`;
  const ex = EXEMPT.find(e => e[0] === nat);
  const name = NAME_OF[nat] || nat;
  if (ex) {
    let t = `Passport: ${name}. ${name.charAt(0).toUpperCase() + name.slice(1)} is on MOFA's list of 74 visa-exempt countries and regions: no visa is needed for a short-term stay (tourism, business meetings, visiting friends or relatives, no paid work) of up to ${ex[2]} days.`;
    if (ex[3]) t += ` MOFA's condition for ${name}: ${ex[3]}.`;
    if (nat === 'indonesia') t += ' ' + JAVES_ID;
    t += ' Working for pay, studying or staying longer needs a visa from the Japanese embassy or consulate (MOFA).';
    return `${head}\n${t}\n${tail}`;
  }
  let t = `Passport: ${name}. ${name.charAt(0).toUpperCase() + name.slice(1)} is not on MOFA's list of 74 visa-exempt countries and regions: a visa is needed before travelling to Japan, even for tourism; it cannot be obtained on arrival.`;
  if (nat === 'colombia') t += ' ' + COLOMBIA;
  const r = res || (EVISA_ONLINE.includes(nat) || EVISA_AGENCY.includes(nat) || EVISA_OWN[nat] ? nat : '');
  if (r) t += (res ? '' : ` If they live in ${name}: `) + ' ' + routeFor(r);
  if (!res) t += ' Where they live decides how to apply: if it is not clear, ask which country they live in.';
  const live = res || r || nat;
  if (live === 'philippines') t += ' ' + PH_EMB;
  if (live !== 'india') t += ` DOCUMENTS, FEES AND VISA CENTRES: PackSmart has document lists, fees and visa-centre details only for applicants who live in India. For someone living in ${NAME_OF[live] || live}, never give India's lists, VFS Global India or Indian fees: ${live === 'philippines' ? 'use the Embassy of Japan in the Philippines line above for where, how long and the fee, and for documents ' : ''}say the Embassy or Consulate-General of Japan that covers ${NAME_OF[live] || live} publishes the documents and fees for applicants there (MOFA: "Requirements for visa application may vary depending on the local situation"), then give MOFA's general steps (prepare the documents; apply at that mission, an accredited agency or a visa application centre, as the mission says; about one week to process once everything is in) and MOFA's downloadable forms (application form, letter of guarantee, invitation letter, itinerary in Japan).`;
  if (r === 'india') t += ' For India the notes give the documents, fees, consular districts, processing time and the eVISA notice: use them.';
  return `${head}\n${t.replace(/\s+/g, ' ').trim()}\n${tail}`;
}

// The reader-facing answer (6 Dec 2026): Packy says the verdict in these fixed words, with no AI in between, for a plain
// "do I need a visa?" question or the answer to "which passport?". Returns { text, next } or null for anything more
// specific (documents, fees, times, the eVISA notice), which goes to the AI with the notes; force: the verdict anyway
// (when the AI is down).
const SPECIFIC = /document|paper|fee|cost|price|how (?:long|much|many)|processing|photo|picture|form|appointment|\bvfs\b|cent(?:re|er)|e-?visa|notice|screenshot|qr|multiple|student|relative|famil|sister|brother|parent|friend|invit|insurance|extend|extension|\bwork|study|transit|apply|application|where|bank statement|itr|covering letter|district|jurisdiction|reject|refus|status/i;
export function visaAnswer(text, force) {
  if (!isVisaQ(text) || (!force && SPECIFIC.test(text))) return null;
  const { nat, res } = parse(text);
  const src = `Source: Ministry of Foreign Affairs of Japan, "Exemption of Visa (Short-Term Stay)" (dated 1 September 2025) and "The JAPAN eVISA system" (dated 15 May 2026), checked ${CHECKED}.`;
  const care = 'Rules can change, so check the Ministry of Foreign Affairs of Japan\'s visa page or the Japanese embassy or consulate before you book. A visa does not guarantee entry: the immigration officer on arrival decides.';
  const more = '\n\nAll the rules, with the 74 visa-free countries and the eVISA, on one page: [Do I need a visa for Japan?](/blog/do-i-need-a-visa-for-japan?src=packy)';   // 7 Dec 2026, B122
  const the = n => /^(United|Netherlands|Bahamas|Dominican|Czech|Republic)/.test(n) ? 'the ' + n : n;
  const you = r => routeYou(r);
  if (!nat) {
    let t = 'It depends on your passport. Japan lets citizens of **74 countries and regions** visit for a short stay without a visa (up to 90 days for most; 15 days for Indonesia and Thailand, 30 days for Brunei and Qatar). Everyone else needs a visa before travelling.';
    if (res) t += ` If your passport needs a visa, here is how it works where you live: ${you(res)}`;
    t += '\n\n**Which passport do you hold, and which country do you live in?** Tell me and I\'ll check it against the official list.';
    return { text: t + more + '\n\n' + care + '\n' + src, next: ['I have an Indian passport', 'I have a US passport', 'I have a UK passport'] };
  }
  const name = the(NAME_OF[nat] || nat), Name = name[0].toUpperCase() + name.slice(1);
  const ex = EXEMPT.find(e => e[0] === nat);
  let t;
  if (ex) {
    t = `**No visa needed.** ${Name} is on Japan's list of 74 visa-exempt countries and regions, so with a passport from ${name} you can visit for a short stay of **up to ${ex[2]} days** (tourism, business meetings, visiting friends or relatives; no paid work).`;
    if (ex[3]) t += `\n\nOne condition from the Ministry: ${ex[3]}.`;
    if (nat === 'indonesia') t += '\n\n' + JAVES_ID;
    t += '\n\nTo work, study or stay longer, you need a visa from the Japanese embassy or consulate.';
    return { text: t + more + '\n\n' + care + '\n' + src, next: ['What should I pack for Japan?', 'Do I need travel insurance for Japan?', 'How do I get from the airport to Tokyo?'] };
  }
  t = `**You need a visa.** ${Name} is not on Japan's list of 74 visa-exempt countries and regions, so with a passport from ${name} you need a visa before you travel, even for tourism. It can't be obtained on arrival.`;
  if (nat === 'colombia') t += ' ' + COLOMBIA;
  const r = res || (EVISA_ONLINE.includes(nat) || EVISA_AGENCY.includes(nat) || EVISA_OWN[nat] ? nat : '');
  if (r) t += `\n\n**How to apply${res ? '' : ' if you live in ' + name}:** ${you(r)}`;
  if (!res) t += r ? '\n\nLive somewhere else? Tell me the country and I\'ll point you to the right place.' : '\n\nHow you apply depends on the country you live in: tell me which, and I\'ll point you to the right place.';
  const next = r === 'india' ? ['What documents do I need from India?', 'How long does the Japan visa take at VFS?', 'Which VFS centre covers my state?'] : ['What documents do I need for a Japan visa?', 'Do I need travel insurance for Japan?'];
  return { text: t + more + '\n\n' + care + '\n' + src, next };
}

// The visa check on the page and its email (6 Dec 2026, B112 step 3). One verdict for a passport and a country of
// residence, in the same words as visaAnswer; the page gets this data from tools/w162_visa_check.py, the email calls it.
export const PASSPORTS = [...EXEMPT.map(e => [e[0], e[1]]), ...Object.entries(OTHER).map(([k, v]) => [k, v.replace(/^the /, '')])]
  .sort((a, b) => a[1].localeCompare(b[1]));
// 9 Dec 2026 (owner: "if I live in Bangladesh, I have nothing to select"): every country, like the passport list; the
// eVISA countries get their own route, the rest the embassy route; 'other' stays last for old links and emails
const EVISA_RES = new Set(['india', ...EVISA_ONLINE, ...EVISA_AGENCY, ...Object.keys(EVISA_OWN)]);
export const RESIDENCES = [...[...new Set([...PASSPORTS.map(p => p[0]), ...EVISA_RES])]
  .map(k => [k, (PASSPORTS.find(p => p[0] === k) || [k, (NAME_OF[k] || k)])[1].replace(/^the /, '')]).sort((a, b) => a[1].localeCompare(b[1])), ['other', 'Another country']];
export const hasOwnRoute = k => EVISA_RES.has(k);
export function routeYou(res) {
  if (res === 'other') return 'Apply at the Japanese embassy or consulate that covers the country you live in.';
  return routeFor(res).replace(/\bthey do not\b/g, 'you do not').replace(/\bthemselves\b/g, 'yourself').replace(/\btheir\b/g, 'your')
    .replace(/\bthey live\b/g, 'you live').replace(/Residents of (United|Republic)/, 'Residents of the $1')
    .replace(/\s*\((?:Ministry of Foreign Affairs|\$\{?SRC)[^()]*(?:\([^()]*\)[^()]*)*\)/g, '').replace(/\s*\([^()]*VFS Global; Embassy[^()]*\)/g, '')
    .replace(/[;,.\s]+$/, '').replace(/\.\./g, '.').trim() + '.';
}
export function verdictFor(nat, res) {
  const ex = EXEMPT.find(e => e[0] === nat);
  if (!ex && !OTHER[nat]) return null;
  const name = (NAME_OF[nat] || nat).replace(/^the /, '');
  const v = { nat, res, name, exempt: !!ex, days: ex ? ex[2] : 0, cond: ex ? ex[3] : '', note: nat === 'colombia' ? COLOMBIA : nat === 'indonesia' ? JAVES_ID : '', route: '', checked: CHECKED,
    src: `Ministry of Foreign Affairs of Japan, "Exemption of Visa (Short-Term Stay)" (dated 1 September 2025) and "The JAPAN eVISA system" (dated 15 May 2026), checked ${CHECKED}` };
  if (!ex) v.route = routeYou(res || 'other');
  return v;
}

// 8 Dec 2026 (owner's test: "what will be the cost for 4 people, from Indonesia?" got "a visa is required", wrong:
// Indonesia is visa-exempt for 15 days with a registered ePassport). When a trip question says where the traveller is
// from, the one visa sentence is these fixed words, added after the AI's answer; the AI no longer writes it.
export function visaLine(nat) {
  const v = verdictFor(nat, nat);
  if (!v) return '';
  const who = nat === 'indonesia' ? 'an Indonesian passport' : nat === 'philippines' ? 'a Philippine passport' : nat === 'india' ? 'an Indian passport' : nat === 'usa' ? 'a US passport' : nat === 'uk' ? 'a UK passport' : 'a passport from ' + (NAME_OF[nat] || v.name);
  let t;
  if (nat === 'indonesia') t = `If you hold ${who}, you don't need a visa for a stay of up to 15 days once you register your ePassport (you can do it online on the JAVES site).`;
  else if (v.exempt && !v.cond) t = `If you hold ${who}, you don't need a visa for a short tourist stay of up to ${v.days} days.`;
  else if (v.exempt) t = `If you hold ${who}, you may not need a visa for a stay of up to ${v.days} days, but there is a condition for your passport.`;
  else t = `If you hold ${who}, you need a visa before you travel to Japan, even for tourism.`;
  return t + ' [Check your passport with our visa check](/blog/do-i-need-a-visa-for-japan?src=packy).';
}
