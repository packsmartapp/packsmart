// The trip planner's reminder emails (B186, 11 Dec 2026, owner: "reduce the gaps", "promote other stuff", "character
// like the Japan emails"). One look for all of them, Packy's, like the Japan tips emails:
//   - welcomeEmail(): "You're set", sent by api/email-chat.js the moment a reader says "Yes please" to reminders
//     (so a yes less than a week before the trip still gets the must-dos);
//   - REMINDERS: the five MailerLite emails, 14, 7, 5, 3 and 1 days before trip_start, one automation each (a late
//     yes still gets the ones ahead). Built by `node tools/plan_reminders.mjs <dir>` and pasted into MailerLite;
//     {$plan_dest}, {$plan_guide} and {$plan_guide_name} are the subscriber's fields (set by planTips).
// Partner links carry the Sub ID "plan-remind" (made through the partner links API, 11 Dec 2026), labelled
// "(partner link)"; our own words never name a partner except SafetyWing (D47). No prices.
import { SW_REWARD } from './_offers.js';

export const SITE = 'https://www.packsmartapp.com';
const F = "font-family:'DM Sans',Arial,Helvetica,sans-serif;";
const PACKY = SITE + '/images/email/packy-112.png';
const SW = 'ari---plan-reminders---dec-2026';
export const LINKS = {
  esim: 'https://airalo.tpo.lu/g7gqK8DJ',
  transfer: 'https://tpo.lu/pr5okXUz',
  insurance: 'https://safetywing.com/nomad-insurance?referenceID=26492686&campaign=' + SW + '&utm_campaign=' + SW + '&utm_source=26492686&utm_medium=Ambassador'
};
export const STOPS = [14, 7, 5, 3, 1];

const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const P = t => '<p style="margin:0 0 12px;font-size:16px;line-height:1.55;color:#2b3242;' + F + '">' + t + '</p>';
const kick = (t, c) => '<p style="margin:16px 0 6px;font-size:12px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:' + (c || '#b45309') + ';' + F + '">' + t + '</p>';

// the countdown: one dot per stop, filled up to `cur`; `dates` (optional) puts a date under each stop
export function strip(cur, dates) {
  const cells = STOPS.map((d, i) => {
    const here = d === cur, done = cur != null && d > cur, past = dates && dates[i] === null;
    const col = here ? '#E94560' : done ? '#00C9A7' : '#ffffff', edge = here ? '#E94560' : done ? '#00C9A7' : '#c9d3dc';
    const lab = here ? '#E94560' : done ? '#0a8f78' : '#7a8496';
    // the line is drawn as two half-segments beside each dot (no positioning, so it never runs through a dot)
    const seg = show => '<td width="50%" valign="middle" style="padding:0;"><div style="height:0;font-size:0;line-height:0;border-top:2px solid ' + (show ? '#d3dce4' : 'transparent') + ';"></div></td>';
    return '<td align="center" valign="top" width="20%" style="padding:0;">' +
      '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>' + seg(i > 0) +
      '<td width="20" valign="middle" style="padding:0 3px;"><div style="width:16px;height:16px;border-radius:9px;margin:0 auto;background:' + col + ';border:2px solid ' + edge + ';"></div></td>' +
      seg(i < STOPS.length - 1) + '</tr></table>' +
      '<div style="margin-top:6px;font-size:12px;font-weight:bold;color:' + lab + ';' + F + '">' + (d === 1 ? '1 day' : d + ' days') + '</div>' +
      (dates ? '<div style="font-size:11px;color:#7a8496;' + F + (past ? 'text-decoration:line-through;' : '') + '">' + (dates[i] || 'passed') + '</div>' : '') + '</td>';
  }).join('');
  return '<div style="margin:2px 0 16px;">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>' + cells + '</tr></table></div>';
}

const items = rows => '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' + rows.map(r =>
  '<tr><td width="40" valign="top" style="padding:8px 0;font-size:22px;">' + r[0] + '</td><td style="padding:8px 0;font-size:15px;line-height:1.5;color:#2b3242;' + F + '"><b style="color:#0f0f23;">' + r[1] + '</b> ' + r[2] + '</td></tr>').join('') + '</table>';

function offer(ic, title, line, btn, url, extra) {
  return '<tr><td style="padding:6px 0;"><div style="border:2px solid #1e2433;border-radius:16px;padding:12px 14px;box-shadow:0 3px 0 #1e2433;background:#ffffff;">' +
    '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td width="38" valign="top" style="font-size:24px;">' + ic + '</td><td style="' + F + '">' +
    '<div style="font-weight:bold;font-size:15px;color:#0f0f23;">' + title + '</div><div style="font-size:14px;line-height:1.45;color:#5a6378;margin:2px 0 8px;">' + line + '</div>' +
    '<a href="' + esc(url) + '" style="display:inline-block;background:#0f0f23;color:#ffffff;text-decoration:none;font-weight:bold;font-size:14px;padding:9px 14px;border-radius:20px;">' + btn + ' &rarr;</a> ' +
    '<span style="font-size:12px;color:#8a93a6;">(partner link)</span>' + (extra ? '<div style="font-size:12px;line-height:1.45;color:#5a6378;margin-top:6px;">&#127873; ' + esc(extra) + '</div>' : '') +
    '</td></tr></table></div></td></tr>';
}
export const OFFER = {
  esim: () => offer('&#128246;', 'Data from the moment you land', 'An eSIM goes on your phone before you fly, set up at home over Wi-Fi.', 'See eSIM plans', LINKS.esim),
  transfer: () => offer('&#128663;', 'Airport to your stay', 'A private car that meets you at arrivals, booked before you go.', 'Book an airport transfer', LINKS.transfer),
  insurance: () => offer('&#129658;', 'SafetyWing travel medical insurance', 'Buy before you leave; many policies cannot be bought once you are abroad.', 'Get a quote', LINKS.insurance, SW_REWARD)
};
const offers = keys => kick('Sort it in two minutes') + '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' + keys.map(k => OFFER[k]()).join('') + '</table>';

export function guideCard(url, name) {
  return '<a href="' + url + '" style="display:block;text-decoration:none;background:#0f0f23;border-radius:18px;padding:16px 18px;margin:16px 0 0;">' +
    '<div style="font-size:12px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:#7ff0db;' + F + '">Our guide for your trip</div>' +
    '<div style="font-size:19px;font-weight:bold;color:#ffffff;margin-top:4px;' + F + '">' + name + ' &rarr;</div>' +
    '<div style="font-size:13px;color:#c9cbe0;margin-top:4px;' + F + '">Seasons, what to pack, getting around</div></a>';
}
const red = (url, t) => '<p style="text-align:center;margin:16px 0 0;"><a href="' + esc(url) + '" style="display:inline-block;background:#E94560;color:#ffffff;text-decoration:none;font-weight:bold;font-size:16px;padding:13px 24px;border-radius:24px;' + F + '">' + t + '</a></p>';

export function shell(o) {
  return '<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">' +
    '<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet"><title>' + o.title + '</title></head>' +
    '<body style="margin:0;padding:0;background:#f4faf8;' + F + '">' + (o.pre ? '<div style="display:none;max-height:0;overflow:hidden;opacity:0;">' + o.pre + '</div>' : '') +
    '<div style="max-width:560px;margin:0 auto;padding:22px 14px 30px;">' +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr><td width="52" valign="middle"><img src="' + PACKY + '" width="44" height="44" alt="Packy" style="display:block;border:0;"></td>' +
    '<td valign="middle" style="' + F + '"><div style="font-weight:bold;font-size:15px;color:#0f0f23;">Packy</div><div style="font-size:13px;color:#5a6378;">your travel buddy at PackSmart</div></td></tr></table>' +
    '<div style="background:#ffffff;border-radius:22px;padding:22px 20px 20px;margin:14px 0 0;box-shadow:0 2px 12px rgba(15,15,35,.07);">' +
    '<p style="margin:0 0 4px;font-size:12px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:#0a8f78;' + F + '">' + o.kicker + '</p>' +
    '<h1 style="margin:0 0 14px;font-size:26px;line-height:1.2;color:#0f0f23;' + F + '">' + o.h1 + '</h1>' + o.body +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="margin-top:18px;border-top:1px dashed #d9e2e8;"><tr><td width="44" valign="middle" style="padding-top:14px;"><img src="' + PACKY + '" width="34" height="34" alt="" style="display:block;border:0;"></td>' +
    '<td valign="middle" style="padding-top:14px;font-size:14px;line-height:1.5;color:#2b3242;' + F + '">' + o.sign + ' <b>Packy</b></td></tr></table></div>' +
    '<div style="font-size:12px;line-height:1.6;color:#8a93a6;padding:18px 6px 0;' + F + '">You&rsquo;re getting this because you asked for reminders for your trip on the PackSmart trip planner. ' +
    'Rules change, so check official sites before you travel. Questions? Just reply to this email.<br><br><b>PackSmartApp</b> &middot; Ecoworld, Bangalore, India<br>' +
    '<a href="' + o.unsub + '" style="color:#8a93a6;text-decoration:underline;">' + (o.unsubLabel || 'Unsubscribe') + '</a> &middot; <a href="' + SITE + '/privacy-policy#plan-reminders-privacy" style="color:#8a93a6;text-decoration:underline;">Privacy</a></div>' +
    '</div></body></html>';
}

// the must-dos, by stop (also the "You're set" email's list when the trip is less than a week away)
const PASSPORT = ['&#128706;', 'Passport and entry rules.', "Check your passport's expiry date and the entry rules for your passport on the destination's official government site. Rules change, so check now, not from memory."];
const INSURE = ['&#129658;', 'Travel medical insurance.', 'If you plan to buy it, do it before you leave; many policies cannot be bought once you are abroad.'];
const DATA = ['&#128241;', 'Mobile data.', 'Roaming, a local SIM, or an eSIM you set up at home over Wi-Fi.'];
const MONEY = ['&#128179;', 'Money.', 'Tell your bank you are travelling, and carry two cards that work abroad.'];
const AIRPORT = ['&#128663;', 'From the airport.', "Know how you'll reach your first night's stay before you land, late at night especially."];
const OFFLINE = ['&#128506;&#65039;', 'Offline.', "Save your bookings and your first stay's address on your phone, and download an offline map."];
const POWER = ['&#128267;', 'Power bank in your carry-on.', 'Spare batteries and power banks go in the cabin, never the checked bag (FAA rule; airlines may be stricter).'];

const ML = { dest: "{$plan_dest|default('your trip')}", guide: "{$plan_guide|default('" + SITE + "/blog?src=plan_remind')}", guideName: "{$plan_guide_name|default('Our travel guides')}", unsub: '{$unsubscribe}' };
const quiz = () => '<div style="background:#fff8e6;border:2px solid #facc15;border-radius:18px;padding:16px 14px 12px;margin:6px 0 0;">' +
  '<p style="margin:0 0 2px;font-size:12px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:#b45309;' + F + '">Pack it or not?</p>' +
  '<p style="margin:0 0 8px;font-size:19px;font-weight:bold;color:#0f0f23;line-height:1.3;' + F + '">Where does your power bank go when you fly?</p>' +
  '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' + [['a', 'In my carry-on'], ['b', 'In my checked bag'], ['c', 'Either is fine']].map(x =>
    '<tr><td style="padding:5px 0;"><a href="' + SITE + '/travel-quiz?q=powerbank&amp;a=' + x[0] + '&amp;src=plan_remind_5" style="display:block;text-decoration:none;background:#ffffff;border:2px solid #1e2433;border-radius:14px;padding:13px 14px;box-shadow:0 3px 0 #1e2433;font-weight:bold;font-size:16px;color:#0f0f23;' + F + '">' +
    '<span style="display:inline-block;width:26px;height:26px;border-radius:13px;background:#facc15;color:#0f0f23;text-align:center;line-height:26px;font-size:13px;margin-right:10px;">' + x[0].toUpperCase() + '</span>' + x[1] + '</a></td></tr>').join('') +
  '</table><p style="margin:8px 2px 0;font-size:13px;color:#5a6378;' + F + '">Tap your answer to see if you&rsquo;re right.</p></div>';

// [days, subject, preheader, kicker, h1, body, sign-off, plain text]. Subjects use the plain {$plan_dest}: MailerLite
// refuses |default() there (11 Dec 2026); planTips never adds a reader without a place.
export const REMINDERS = [
  [14, 'Two weeks to {$plan_dest}: the big two', 'Passport rules and insurance: the two to sort first.', 'Your trip reminder', 'Two weeks to ' + ML.dest,
    strip(14) + P('Packy here. Two weeks to go, which is the right time for the two things that take the longest to sort.') + items([PASSPORT, INSURE]) +
    offers(['insurance']) + guideCard(ML.guide, ML.guideName), 'Talk soon!',
    'Two weeks to go. The two to sort first:\n1. Passport and entry rules: check the expiry date and the entry rules on the destination\'s official government site.\n2. Travel medical insurance: buy it before you leave; many policies cannot be bought abroad.\n\nTravel medical insurance quote (partner link): ' + LINKS.insurance + '\nOur guide for your trip: ' + ML.guide],
  [7, 'One week to {$plan_dest}: data, money, airport', 'Three things that are easier now than at the airport.', 'Your trip reminder', 'One week to ' + ML.dest,
    strip(7) + P('One week to go, so this is the week to sort the things that are easy from home and hard at the airport.') + items([DATA, MONEY, AIRPORT]) +
    offers(['esim', 'transfer']) + guideCard(ML.guide, ML.guideName), 'Happy travels!',
    'One week to go:\n1. Mobile data: roaming, a local SIM, or an eSIM set up at home over Wi-Fi.\n2. Money: tell your bank, carry two cards that work abroad.\n3. From the airport: know how you will reach your first night\'s stay.\n\neSIM plans (partner link): ' + LINKS.esim + '\nAirport transfer (partner link): ' + LINKS.transfer + '\nOur guide for your trip: ' + ML.guide],
  [5, '5 days to {$plan_dest}. Quick one!', 'No list today, just a 10-second game.', 'A little one', '5 days to ' + ML.dest + '. Quick one!',
    strip(5) + P('No list today, just a 10-second game before you pack.') + quiz() +
    P('<br>Know someone dreaming about a trip? The planner makes them a day-by-day plan in about a minute, no sign-up.') + red(SITE + '/?src=plan_remind_5#plan', '&#9992;&#65039; Send the planner to a friend'), 'See you in 2 days!',
    'No list today, just a 10-second game. Where does your power bank go when you fly?\nA. In my carry-on: ' + SITE + '/travel-quiz?q=powerbank&a=a&src=plan_remind_5\nB. In my checked bag: ' + SITE + '/travel-quiz?q=powerbank&a=b&src=plan_remind_5\nC. Either is fine: ' + SITE + '/travel-quiz?q=powerbank&a=c&src=plan_remind_5\n\nKnow someone planning a trip? Send them the planner: ' + SITE + '/?src=plan_remind_5#plan'],
  [3, 'Packing for {$plan_dest}? Three days to go', 'Pack by the forecast, and save it all offline.', 'Your trip reminder', 'Packing for ' + ML.dest,
    strip(3) + P('Three days to go: packing time. Check the forecast for your dates, then pack for it, not for the brochure.') +
    items([['&#127783;&#65039;', 'Pack by the forecast.', 'Layers for cold, a light rain jacket for wet, and one outfit less than you think.'], OFFLINE, POWER]) +
    kick('Our lists', '#0a8f78') + '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">' +
    [[SITE + '/blog/international-travel-checklist?src=plan_remind_3', '&#9989; The full trip checklist', 'Every task, with the dates for your trip'],
     [SITE + '/blog/winter-travel-packing-list?src=plan_remind_3', '&#10052;&#65039; Going somewhere cold?', 'Build your winter packing list in three taps']].map(x =>
      '<tr><td style="padding:5px 0;"><a href="' + x[0] + '" style="display:block;text-decoration:none;background:#f4faf8;border:2px solid #d9e2e8;border-radius:14px;padding:12px 14px;' + F + '"><span style="font-weight:bold;font-size:15px;color:#0f0f23;">' + x[1] + ' &rarr;</span><br><span style="font-size:13px;color:#5a6378;">' + x[2] + '</span></a></td></tr>').join('') +
    '</table>' + guideCard(ML.guide, ML.guideName), 'Happy packing!',
    'Three days to go: packing time.\n1. Pack by the forecast for your dates.\n2. Save your bookings and an offline map on your phone.\n3. Power bank in your carry-on (FAA rule; airlines may be stricter).\n\nThe full trip checklist: ' + SITE + '/blog/international-travel-checklist?src=plan_remind_3\nWinter packing list: ' + SITE + '/blog/winter-travel-packing-list?src=plan_remind_3\nOur guide for your trip: ' + ML.guide],
  [1, 'Tomorrow: {$plan_dest}. Your last checks', 'Five minutes tonight saves an hour tomorrow.', 'Your trip reminder', 'Tomorrow you leave for ' + ML.dest,
    strip(1) + P('A short list for tonight:') + items([
      ['&#128706;', 'Documents.', 'Passport, tickets and any visa or entry documents in your hand luggage, not your checked bag.'],
      ['&#9989;', 'Check in.', 'Online if your airline allows it, and check your departure time again.'],
      ['&#128241;', 'eSIM.', 'If you bought one, install it tonight on Wi-Fi, and follow its own instructions for when to switch it on.'],
      POWER, ['&#128248;', 'Screenshot.', "Your first night's address and booking, in case you land without signal."]]) +
    P('<br>Have a wonderful trip. If someone you know is planning one too, the planner is here for them: no sign-up, a day-by-day plan in about a minute.') +
    red(SITE + '/?src=plan_remind_1#plan', '&#9992;&#65039; Send the planner to a friend'), 'Bon voyage!',
    'A short list for tonight:\n1. Passport, tickets and entry documents in your hand luggage.\n2. Check in online if you can, and check your departure time again.\n3. Install your eSIM tonight on Wi-Fi; follow its own instructions for when to switch it on.\n4. Power bank in your carry-on.\n5. Screenshot your first night\'s address and booking.\n\nHave a wonderful trip. Send the planner to a friend: ' + SITE + '/?src=plan_remind_1#plan']
];

export function reminder(r) {
  const [days, subject, pre, kicker, h1, body, sign, text] = r;
  return { days, subject, pre, html: shell({ title: subject, pre, kicker, h1, body, sign, unsub: ML.unsub }),
    text: h1 + '\n\n' + text + '\n\nHappy travels! Packy\n\nUnsubscribe: {$unsubscribe}\nPackSmartApp, Ecoworld, Bangalore, India' };
}

// "You're set": sent at once on "Yes please". trip = {d, s}; guide = {url, name}; today = 'YYYY-MM-DD' (UTC)
export function welcomeEmail(trip, guide, today, unsub) {
  const day = x => { const [y, m, d] = x.split('-').map(Number); return Date.UTC(y, m - 1, d); };
  const left = trip.s ? Math.round((day(trip.s) - day(today)) / 864e5) : null;
  const dates = trip.s ? STOPS.map(n => { const t = day(trip.s) - n * 864e5; return t > day(today) ? new Date(t).toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric', month: 'short', timeZone: 'UTC' }) : null; }) : null;
  const coming = dates ? dates.filter(Boolean).length : 0;
  const place = esc(trip.d);
  let body, text;
  if (left === null) {
    body = P('Your plan has no dates, so we cannot time reminders to your trip. Here is the whole list now instead.') + items([PASSPORT, INSURE, DATA, MONEY, AIRPORT, OFFLINE, POWER]) + offers(['insurance', 'esim', 'transfer']);
    text = 'Your plan has no dates, so here is the whole list now.';
  } else {
    body = strip(null, dates) + P(coming ? 'You&rsquo;ll get ' + (coming === 1 ? 'one short email' : coming + ' short emails') + ' from me before you leave for ' + place + ', on the dates above, around 9 in the morning your time. Each one is quick: the few things that matter at that point.'
      : 'You leave very soon, so there is no time for the countdown emails. Here is what matters now.');
    text = coming ? 'You will get ' + coming + ' short email' + (coming > 1 ? 's' : '') + ' before you leave, around 9 in the morning your time.' : 'You leave very soon, so here is what matters now.';
    if (left < 7) {
      body += kick('Do these now', '#E94560') + items([PASSPORT, INSURE, DATA, AIRPORT, POWER]) + offers(['insurance', 'esim', 'transfer']);
      text += '\n\nDo these now: passport and entry rules; travel medical insurance; mobile data; getting from the airport; power bank in your carry-on.';
    }
  }
  body += guideCard(guide.url, esc(guide.name));
  text += '\n\nOur guide for your trip: ' + guide.url;
  const subject = 'You’re set: reminders for ' + trip.d;
  return { subject, html: shell({ title: esc(subject), kicker: 'Trip reminders: on', h1: 'You&rsquo;re set for ' + place + '!', body, sign: 'Talk soon!', unsub, unsubLabel: 'Stop these reminders' }),
    text: 'You’re set for ' + trip.d + '!\n\n' + text + '\n\nTo stop the reminders: ' + unsub + '\n\nPacky, PackSmart\nPackSmartApp, Ecoworld, Bangalore, India' };
}
