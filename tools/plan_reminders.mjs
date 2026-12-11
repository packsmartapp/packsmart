// Writes the trip planner's five reminder emails (api/_plan_mail.js) to a folder, for pasting into MailerLite
// (one automation each, "Trip planner · reminders · <n> days"), plus three samples of the "You're set" email.
// Facts: docs/research/travel-quiz-sources.md (power banks). Run after editing api/_plan_mail.js:
//   node tools/plan_reminders.mjs <out dir>
import fs from 'fs';
import path from 'path';
import { REMINDERS, reminder, welcomeEmail } from '../api/_plan_mail.js';
import { SW_REWARD } from '../api/_offers.js';

const out = process.argv[2];
if (!out) { console.log('usage: node tools/plan_reminders.mjs <out dir>'); process.exit(1); }
fs.mkdirSync(out, { recursive: true });
const bad = /\b(free|install the app|best|recommended)\b/i;
for (const r of REMINDERS) {
  const m = reminder(r);
  const words = m.html.split(SW_REWARD).join('').replace(/<[^>]+>/g, ' ');   // SafetyWing's own reward wording may say "free" (w88)
  if (bad.test(words)) throw new Error(m.days + ' days: house wording ("free", "best", "recommended")');
  if ((m.html.match(/tpo\.lu|safetywing\.com/g) || []).length !== (m.html.match(/\(partner link\)/g) || []).length) throw new Error(m.days + ' days: a partner link without its label');
  if (m.text.length > 1000) throw new Error(m.days + ' days: plain text over 1000 characters (' + m.text.length + ')');
  fs.writeFileSync(path.join(out, 'r' + m.days + '.html'), m.html);
  fs.writeFileSync(path.join(out, 'r' + m.days + '.json'), JSON.stringify({ subject: m.subject, preheader: m.pre, text: m.text }, null, 1));
}
const g = { url: 'https://www.packsmartapp.com/blog/australia-travel-packing-guide?src=plan_remind', name: 'Australia guide' };
const add = (iso, n) => new Date(Date.parse(iso + 'T00:00:00Z') + n * 864e5).toISOString().slice(0, 10);
const today = new Date().toISOString().slice(0, 10);
for (const [name, s] of [['w-far', add(today, 30)], ['w-10', add(today, 10)], ['w-3', add(today, 3)], ['w-nodates', '']]) {
  const w = welcomeEmail({ d: 'Sydney', s }, g, today, 'mailto:hello@packsmartapp.com?subject=Stop%20my%20trip%20reminders');
  fs.writeFileSync(path.join(out, name + '.html'), w.html);
}
console.log('plan reminders written to ' + out);
