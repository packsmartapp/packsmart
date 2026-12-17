// Checks api/_visa_kr.js against docs/research/korea/entry-sources.md (17 Dec 2026, B344). Run from the repo root:
//   node tools/visa_kr_eval.mjs
import fs from 'fs';
const V = await import(process.cwd() + '/api/_visa_kr.js');
const note = fs.readFileSync('docs/research/korea/entry-sources.md', 'utf8');
let fail = 0;
const ok = (c, m) => { if (!c) { fail++; console.log('FAIL ' + m); } };
const N = { 'United States': 'USA', 'United Kingdom': 'UK', 'United Arab Emirates': 'UAE' };
const nm = n => N[n] || n;
// every stay we quote is in the eligible-countries section with the same figure
const elig = note.split('## Who can visit South Korea without a visa')[1].split('\n## ')[0];
for (const [, n, num, unit, words] of V.STAY) {
  ok(elig.includes(nm(n)), `${n}: not in the note's eligible-countries section`);
  const line = elig.split('\n').find(l => l.includes(nm(n)) && /Days|Months|days/.test(l)) || '';
  const fig = words.startsWith(String(num)) ? String(num) : '';
  ok(fig && (line.includes(num + ' Days') || line.includes('0' + num + ' Months') || line.includes(num + ' Months') || line.includes(num + ' days')),
    `${n}: ${words} not found on its line in the note`);
}
// the 22: exactly the Singapore embassy's list
const list22 = (note.match(/as of 01 April 2023\)" \(29 Mar 2023\): "([^"]+)"/) || [])[1] || '';
ok(V.KETA_EXEMPT.length === 22, `K-ETA exempt has ${V.KETA_EXEMPT.length}, want 22`);
const NAME = new Map(V.PASSPORTS);
const N22 = { 'United States': 'US (including Guam)', 'United Kingdom': 'UK' };
for (const k of V.KETA_EXEMPT) { const n = NAME.get(k); ok(n && list22.includes(N22[n] || n), `${k}: not in the note's list of 22`); }
for (const [, n] of V.VISA) ok(note.includes('India, the Philippines, Indonesia, Vietnam and China') && note.includes(n), `${n}: not a visa passport in the note`);
for (const s of ['2027년 12월 31일', 'KRW 10,000', '통상 72시간 이내', '3년', 'Dec. 14, 2026 (KST)- Jan. 6, 2027 (KST)', 'USD 10,000', 'age 17 or older'])
  ok(note.includes(s), `the note no longer says "${s}"`);
const keys = new Set();
for (const [k] of V.PASSPORTS) { ok(!keys.has(k), `duplicate passport ${k}`); keys.add(k); }
const cases = [['usa', 'exempt', 90], ['uk', 'exempt', 90], ['canada', 'exempt', 6], ['austria', 'exempt', 0], ['malaysia', 'keta', 3],
  ['thailand', 'keta', 90], ['ireland', 'keta', 90], ['portugal', 'keta', 90], ['india', 'visa', 0], ['philippines', 'visa', 0],
  ['china', 'visa', 0], ['other', 'check', 0]];
for (const [k, kind, n] of cases) { const v = V.verdictKr(k); ok(v && v.kind === kind && v.n === n, `${k}: got ${v && v.kind}/${v && v.n}, want ${kind}/${n}`); }
ok(V.verdictKr('nowhere') === null, 'an unknown passport must give no verdict');
console.log(fail ? `${fail} problem(s).` : `ok: ${V.PASSPORTS.length} passports, 22 K-ETA exempt, every stay matches the note.`);
process.exit(fail ? 1 : 0);
