// Checks api/_visa_th.js against docs/research/thailand/entry-sources.md (16 Dec 2026). Run from the repo root:
//   node tools/visa_th_eval.mjs
import fs from 'fs';
const V = await import(process.cwd() + '/api/_visa_th.js');
const note = fs.readFileSync('docs/research/thailand/entry-sources.md', 'utf8');
let fail = 0;
const ok = (c, m) => { if (!c) { fail++; console.log('FAIL ' + m); } };
ok(V.EXEMPT30.length === 60, `30-day list has ${V.EXEMPT30.length}, the MFA summary lists 60`);
const listLine = note.split('\n').find(l => l.includes('The MFA summary lists them as'));
const norm = s => s.replace('United States', 'USA').replace('United Kingdom', 'UK').replace('United Arab Emirates', 'UAE').replace('Saudi Arabia', 'Saudi Arabia');
for (const [, n] of V.EXEMPT30) ok(listLine.includes(norm(n)), `${n} is not in the note's 30-day list`);
const biLine = note.split('\n').find(l => l.startsWith('- Bilateral agreements'));
for (const [, n, d] of V.BILATERAL) ok(biLine.includes(n === 'Republic of Korea' ? 'Korea (ROK)' : n), `${n} is not in the note's bilateral line`);
for (const [, n] of V.VOA) ok(note.includes(n), `${n} (visa on arrival) is not in the note`);
const keys = new Set();
for (const [k] of V.PASSPORTS) { ok(!keys.has(k), `duplicate passport ${k}`); keys.add(k); }
const cases = [['india', 'exempt', 30], ['philippines', 'exempt', 30], ['uk', 'exempt', 30], ['mauritius', 'exempt', 15],
  ['china', 'exempt', 30], ['cambodia', 'exempt', 14], ['korea', 'exempt', 90], ['serbia', 'voa', 15], ['pakistan', 'visa', 0], ['mexico', 'visa', 0]];
for (const [k, kind, d] of cases) { const v = V.verdictTh(k); ok(v && v.kind === kind && v.days === d, `${k}: got ${v && v.kind}/${v && v.days}, want ${kind}/${d}`); }
ok(V.verdictTh('nowhere') === null, 'an unknown passport must give no verdict');
console.log(fail ? `${fail} problem(s).` : `ok: ${V.PASSPORTS.length} passports, 60 on the 30-day list, every list matches the note.`);
process.exit(fail ? 1 : 0);
