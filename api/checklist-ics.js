// The travel checklist's calendar file (3 Dec 2026, owner): GET /api/checklist-ics?d=japan&f=2027-03-01&done=pp.in
// returns an .ics file with one all-day event per task still open, on its due date, with an alert at 9:00 that day.
// Nothing is stored: everything comes from the link. Items: api/_checklist.js (the page, w135, builds the link).
import { ITEMS, DESTS } from './_checklist.js';

const LIVE = 'https://www.packsmartapp.com';
const PAGE = '/blog/international-travel-checklist';
// iCalendar text: escape \ ; , and newlines, fold lines at 74 octets (RFC 5545)
const txt = s => String(s).replace(/\\/g, '\\\\').replace(/;/g, '\\;').replace(/,/g, '\\,').replace(/\r?\n/g, '\\n');
function fold(line) {
  const out = []; let cur = '', len = 0;
  for (const ch of line) {
    const n = Buffer.byteLength(ch);
    if (len + n > 74) { out.push(cur); cur = ' '; len = 1; }
    cur += ch; len += n;
  }
  out.push(cur); return out.join('\r\n');
}
const ymd = d => d.toISOString().slice(0, 10).replace(/-/g, '');

export default function handler(req, res) {
  const q = req.query || {};
  const d = String(q.d || ''), f = String(q.f || '');
  if (!DESTS[d] || !/^\d{4}-\d{2}-\d{2}$/.test(f)) return res.status(400).send('Pick a destination and a flight date on the checklist first.');
  const fly = new Date(f + 'T00:00:00Z');
  if (isNaN(fly) || fly.getUTCFullYear() < 2025 || fly.getUTCFullYear() > 2035) return res.status(400).send('Please check the flight date.');
  const done = new Set(String(q.done || '').split('.').filter(k => /^[a-z]{2}$/.test(k)));
  const open = SITE => SITE + PAGE + '?d=' + d + '&f=' + f + (done.size ? '&done=' + [...done].sort().join('.') : '') + '&src=checklist_cal#checklist';
  const stamp = new Date().toISOString().replace(/[-:]/g, '').replace(/\.\d+Z$/, 'Z');
  const lines = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//PackSmart//Travel checklist//EN', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH',
    'X-WR-CALNAME:' + txt('Trip checklist (' + DESTS[d] + ')')];
  const today = new Date(); today.setUTCHours(0, 0, 0, 0);
  ITEMS.filter(i => (!i.dest || i.dest.split(' ').includes(d)) && i.days !== null && !done.has(i.id)).forEach(i => {
    const due = new Date(fly); due.setUTCDate(due.getUTCDate() - i.days);
    if (due < today) return;   // a reminder for a date already gone helps no one
    const next = new Date(due); next.setUTCDate(next.getUTCDate() + 1);
    lines.push('BEGIN:VEVENT', 'UID:' + i.id + '-' + d + '-' + f + '@packsmartapp.com', 'DTSTAMP:' + stamp,
      'DTSTART;VALUE=DATE:' + ymd(due), 'DTEND;VALUE=DATE:' + ymd(next),
      'SUMMARY:' + txt('✅ ' + i.t), 'DESCRIPTION:' + txt(i.d + (i.src ? '\n' + i.src : '') + '\n\nYour checklist: ' + open(LIVE)),
      'URL:' + open(LIVE), 'TRANSP:TRANSPARENT',
      'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:' + txt(i.t), 'TRIGGER:PT9H', 'END:VALARM', 'END:VEVENT');
  });
  lines.push('END:VCALENDAR');
  console.log(JSON.stringify({ ev: 'checklist_ics', d, open: lines.filter(l => l === 'BEGIN:VEVENT').length }));
  res.setHeader('Content-Type', 'text/calendar; charset=utf-8');
  res.setHeader('Content-Disposition', 'inline; filename="trip-checklist.ics"');
  res.setHeader('Cache-Control', 'no-store');
  return res.status(200).send(lines.map(fold).join('\r\n') + '\r\n');
}
