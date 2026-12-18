// Packy: "Email me this chat" (24 Nov 2026, D58), and "Email me these words" from the lucky cat's word card on the Japan
// hub (kind: 'words', 26 Nov 2026): the same form, consent and guards; the words come from api/_japan_words.js, never
// from the request. And (28 Nov 2026) "Email it to me" on the Japan budget calculator (kind: 'budget'): the total, the
// trip, a link that reopens the exact budget and the booking links; only numbers and the calculator's own settings are
// accepted, and the partner links come from this file, never from the request.
// And (4 Dec 2026) "Email me this guide" on the Pocket Guides (kind: 'guide'): the guide's key facts from
// api/_guide_mail.js, its link and the 7-day route; only the guide's key comes from the request.
// Sends the traveller their Packy conversation from hello@packsmartapp.com (the site's Hostinger mailbox, already used by
// subscribe.js; EMAIL_USER / EMAIL_PASSWORD in Vercel), and sends hello@packsmartapp.com a copy of the signup: the email,
// whether they ticked "trip tips" (marketing consent), their trip month and the page. That mailbox is the list until an
// email marketing service (MailerLite or Kit) is chosen and the signups are imported there.
// Guarded like /api/ask: only the site may call it, a few emails per visitor per hour, a daily cap, a non-empty chat only,
// and only Packy's own conversation goes out (so it cannot be used to send arbitrary mail). No email address is written
// to the logs.
import nodemailer from 'nodemailer';
import { deflateRawSync } from 'zlib';
import { knownOffer, SW_REWARD } from './_offers.js';
import PACKY_PNG from './_packy_png.js';
import { WORDS } from './_japan_words.js';
import { ITEMS as CK_ITEMS, DESTS as CK_DESTS, SECTIONS as CK_SECTIONS } from './_checklist.js';
import { GUIDES as GM_GUIDES, SECTIONS as GM_SECTIONS, ROUTE as GM_ROUTE, ROUTE_TH as GM_ROUTE_TH } from './_guide_mail.js';
import { verdictFor, PASSPORTS as VZ_PASS, RESIDENCES as VZ_RES } from './_visa.js';
import { verdictKr, PASSPORTS as KV_PASS, COMMON as KV_COMMON, applyLine as kvApply, SRC as KV_SRC, CHECKED as KV_CHECKED } from './_visa_kr.js';
import { verdictTh, PASSPORTS as TV_PASS, COMMON as TV_COMMON, evisaLine as tvEvisa, SRC as TV_SRC, CHECKED as TV_CHECKED } from './_visa_th.js';
import { parse as kbParse, compute as kbCompute, AREAS as KB_AREAS, D as KB_D, conv as kbConv, rateNote as kbRate } from './_kr_budget.js';
import { parse as tbParse, compute as tbCompute, AREAS as TB_AREAS, D as TB_D, conv as tbConv, rateNote as tbRate } from './_th_budget.js';
const TB_CHECKED = TB_D.checked;
import { replyHeaders, REPLIES_ON, chatTopic } from './_reply.js';
import { ROWS as SK_ROWS, MEANS as SK_MEANS, PLAN as SK_PLAN, FORECAST as SK_FORECAST, CHECKED as SK_CHECKED, onDates as skDates } from './_sakura_mail.js';
import { tripOf as planTrip, planOk } from './_plan_sig.js';
import { findDest as planDest } from './_plan_dests.js';
import { welcomeEmail as planWelcome, SITE as PM_SITE } from './_plan_mail.js';
import { AIRLINES as CO_AIR, SECTIONS as CO_SECTIONS } from './_carryon.js';
import { SECTIONS as RT_SECTIONS } from './_roadtrip.js';
import { SECTIONS as CR_SECTIONS } from './_cruise.js';
import { SECTIONS as FA_SECTIONS } from './_family.js';
import { ITEMS as WL_ITEMS, SECTIONS as WL_SECTIONS, BANDS as WL_BANDS, NIGHTS as WL_NIGHTS, JAPAN as WL_JAPAN } from './_winter.js';

const ORIGIN_OK = /^https:\/\/(www\.)?packsmartapp\.com$|^https:\/\/packsmart-[a-z0-9-]+-packsmartapps-projects\.vercel\.app$|^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/;
// 3 Dec 2026: 10 emails an hour per IP (5 stopped a reader who re-planned and re-sent); the trip-tips "Yes please" has
// its own allowance, so it never fails because emails were sent just before it. The daily cap guards the mail account.
const PER_IP = 10, TIPS_PER_IP = 10, WINDOW_MS = 60 * 60 * 1000, DAILY_CAP = 100;
const COUNTRIES = { japan: 'Japan', thailand: 'Thailand', korea: 'South Korea' };   // Thailand only for its Pocket Guides' email and trip tips (B310); South Korea only for the visa check's trip tips (B346) and the budget email and its tips (B347)
const hits = new Map();
let day = '', dayCount = 0;

function limited(ip, max = PER_IP) {
  const now = Date.now(), today = new Date().toISOString().slice(0, 10);
  if (today !== day) { day = today; dayCount = 0; }
  if (dayCount >= DAILY_CAP) return true;
  const list = (hits.get(ip) || []).filter(t => now - t < WINDOW_MS);
  if (list.length >= max) { hits.set(ip, list); return true; }
  list.push(now); hits.set(ip, list); dayCount++;
  return false;
}
// 3 Dec 2026 (owner): the budget email is limited per reader, by email address, not by connection: many readers in India
// share one IP on mobile networks, so the per-IP allowance for the budget email is wide (60 an hour) and each address
// gets 3 an hour, with an honest message saying when to try again.
const BUDGET_PER_EMAIL = 3, BUDGET_PER_IP = 60;
function waitFor(key, max) {   // minutes until this key may send again, or 0 (and the send is counted)
  const now = Date.now(), list = (hits.get(key) || []).filter(t => now - t < WINDOW_MS);
  if (list.length >= max) { hits.set(key, list); return Math.max(1, Math.ceil((list[0] + WINDOW_MS - now) / 60000)); }
  list.push(now); hits.set(key, list); return 0;
}
// 3 Dec 2026: Hostinger sometimes closes the connection before taking an email (ECONNECTION, seen after a burst of
// sends); the reader's own email is tried once more on a fresh connection after a short pause before we give up.
const SMTP = () => nodemailer.createTransport({ host: 'smtp.hostinger.com', port: 465, secure: true, auth: { user: process.env.EMAIL_USER, pass: process.env.EMAIL_PASSWORD } });
async function sendOnce(t, mail) {
  try { return { t, info: await t.sendMail(mail) }; } catch (e) {
    if (!/^(ECONNECTION|ETIMEDOUT|ESOCKET|EDNS)$/.test(String(e && e.code)) && !(e && e.responseCode >= 400 && e.responseCode < 500)) throw e;
    console.log(JSON.stringify({ ev: 'smtp_retry', code: e && e.code, smtp: e && e.responseCode }));
    await new Promise(r => setTimeout(r, 2000));
    const t2 = SMTP(); return { t: t2, info: await t2.sendMail(mail) };
  }
}
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const LIVE = 'https://www.packsmartapp.com';
// Links in the email go to the live site, except for an email sent from a Vercel preview of this project: those link back
// to that preview, so a change can be tested end to end (the "Continue" link, Pocket Guide, guides) before it goes live.
const PREVIEW = /^https:\/\/packsmart-[a-z0-9-]+-packsmartapps-projects\.vercel\.app$/;
// D59 (owner, 30 Nov 2026): no outbound links except our own pages and affiliate partners, in the email too; any other
// link in an answer (an official "Source:") is shown as its plain name. Same partner list as public/packy.js.
const LINK_PARTNER = /^https:\/\/(([a-z0-9-]+\.)?tpx\.li|([a-z0-9-]+\.)?tpo\.lu|tp\.media|(www\.)?getyourguide\.com|([a-z0-9-]+\.)?safetywing\.com|(www\.)?japan-bullettrain\.com|p\.sakuramobile\.jp|(www\.)?trip\.com|(www\.)?welcomepickups\.com|(www\.)?tourradar\.com|www\.viator\.com)(\/|$)/i;
const OWN = /^https:\/\/((www|book)\.)?packsmartapp\.com(\/|$)/i;
export function md(t, SITE) {   // the same small Markdown Packy uses: **bold**, [links](url), "- " lists
  let h = esc(t).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/\[([^\]]+)\]\(((?:https?:\/\/|\/)[^\s)]+)\)/g, (m, x, u) => {
    if (!(u.startsWith('/') || OWN.test(u) || LINK_PARTNER.test(u))) return x;
    if (u.startsWith('/')) u = u.replace(/([?&]src=)packy(?=$|[&#])/, '$1packy_email');   // our links in an emailed answer count as email
    return '<a href="' + (u.startsWith('/') ? SITE + u : u) + '"' + (LINK_PARTNER.test(u) ? ' rel="nofollow noopener sponsored"' : '') + ' style="color:#0a8f78;font-weight:bold;">' + x + '</a>';
  });
  let out = '', list = false;
  for (const l of h.split(/\n+/)) {
    const m = l.match(/^\s*[-*•]\s+(.*)/);
    if (m) { if (!list) { out += '<ul style="margin:6px 0 6px 18px;padding:0;">'; list = true; } out += '<li style="margin:3px 0;">' + m[1] + '</li>'; }
    else { if (list) { out += '</ul>'; list = false; } if (l.trim()) out += '<p style="margin:6px 0;">' + l + '</p>'; }
  }
  return out + (list ? '</ul>' : '');
}
// Packy ends an answer with "Source: [title](url) | ...": shown small and last, under our guide link and the booking button
export function srcSplit(a) { const m = String(a).match(/\n?[ \t]*\**Sources?:\**[ \t]*(.+)\s*$/i); return m ? [a.slice(0, m.index).trim(), m[1]] : [a, '']; }
// "Continue this chat with Packy": the chat travels in the link itself (after the #, so it never reaches a server and is
// not stored anywhere). packy.js reads #packy=..., restores the conversation and opens Packy. The oldest questions are
// dropped if the link would be very long, so it works in every mail app.
// The Pocket Guides Packy may point to (the same list as packy.js), and the guide links it may carry: site paths only.
const POCKETS = { sapporo: 'Sapporo Station', 'new-chitose': 'New Chitose Airport', ueno: 'Ueno Station', shinjuku: 'Shinjuku Station',
  tokyo: 'Tokyo Station', kyoto: 'Kyoto Station', osaka: 'Shin-Osaka and Umeda', narita: 'Narita Airport', haneda: 'Haneda Airport', kix: 'Kansai Airport' };
function guideOk(g) {   // our own article, or (B311) the Thailand hub or a Pocket Guide, which Thailand Packy can point to
  if (!g || typeof g.url !== 'string' || !/^\/(blog\/[a-z0-9-]+|thailand|[a-z-]+-pocket)(#[a-z0-9-]+)?$/.test(g.url)) return null;
  const title = String(g.title || '').replace(/[^\w .,'&()-]/g, '').slice(0, 80).trim();
  return title ? { title, url: g.url } : null;
}
function continueLink(items, next, page, country, SITE) {
  const hub = country === 'thailand' ? '/thailand' : '/japan';
  const base = SITE + (/^\/[a-z0-9-]+(\/[a-z0-9-]+)*$/i.test(page) ? page : hub) + '?src=packy_email#packy=';
  let list = items.slice();
  while (list.length) {
    const data = deflateRawSync(Buffer.from(JSON.stringify({ v: 1, c: country, i: list.map(x => [x.q, x.a, x.o ? [x.o.label, x.o.url] : 0, x.g ? [x.g.title, x.g.url] : 0]), n: next }), 'utf8')).toString('base64url');
    if (data.length <= 8000 || list.length === 1) return base + data;
    list = list.slice(1);
  }
  return SITE + hub + '?src=packy_email';
}

// One line in every email we send: a question about the trip goes to Packy (owner, 3 Dec 2026).
function askLine(SITE, tag, hub) {
  return '<p style="font-size:14px;color:#0f0f23;line-height:1.5;margin:18px 0 10px;">&#128172; Have a question about your travel? ' +
    '<a href="' + SITE + '/' + (hub || 'japan') + '?src=' + tag + '#ask" style="color:#0a8f78;font-weight:bold;">Ask Packy</a>, any time' +
    (REPLIES_ON() ? ', or just reply to this email.' : '.') + '</p>';   // B105: replies reach Packy once packy@ is set up
}

export default async function handler(req, res) {
  const origin = req.headers.origin || '';
  if (ORIGIN_OK.test(origin)) { res.setHeader('Access-Control-Allow-Origin', origin); res.setHeader('Vary', 'Origin'); }
  res.setHeader('Access-Control-Allow-Methods', 'POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type');
  res.setHeader('Cache-Control', 'no-store');
  if (req.method === 'OPTIONS') return res.status(204).end();
  if (req.method !== 'POST') return res.status(405).json({ ok: false, error: 'Method not allowed' });
  if (!ORIGIN_OK.test(origin)) return res.status(403).json({ ok: false, error: 'Not allowed' });

  const b = req.body || {};
  const email = String(b.email || '').trim().toLowerCase();
  if (!/^[^\s@<>"]{1,64}@[^\s@<>"]{1,190}\.[a-z]{2,}$/i.test(email)) return res.status(400).json({ ok: false, error: 'Please check your email address.' });
  if (b.kind === 'plan') return b.update === true ? planTips(req, res, b, email) : sendPlan(req, res, b, email, origin);   // any destination, so before the Packy country check
  // (B345) the South Korea visa check's "Email me my visa check"; (B346) its trip-tips yes goes on to the tips code below
  if (b.kind === 'visa' && String(b.country || '').toLowerCase() === 'korea' && b.update !== true) return sendVisaKr(req, res, b, email, origin);
  let country = COUNTRIES[String(b.country || 'japan').toLowerCase()] ? String(b.country || 'japan').toLowerCase() : null;
  if (!country) return res.status(400).json({ ok: false, error: 'Not available.' });
  // (B346) South Korea: the visa check's trip-tips yes; (B347) the trip cost calculator's "Email me my budget" and its tips yes
  if (country === 'korea' && !(b.update === true ? ['visa', 'budget'].includes(b.from) : b.kind === 'budget')) return res.status(400).json({ ok: false, error: 'Not available.' });
  // a Pocket Guide's email and its trip tips belong to the guide's own country (B310: the Bangkok guides are Thailand's);
  // everything else here is Japan's only for now
  const gfrom = /^guide-([a-z-]+)$/.exec(String(b.from || '')), gkey = b.kind === 'guide' ? String(b.guide || '') : gfrom ? gfrom[1] : '';
  if (gkey && Object.prototype.hasOwnProperty.call(GM_GUIDES, gkey)) country = GM_GUIDES[gkey].country || 'japan';
  // (B311) Packy's "Email me this chat" and its trip tips also work for Thailand, and (B312) the Thailand trip cost
  // calculator's "Email me my budget" and its trip tips, and (B314) the Thailand visa check's "Email me my visa check";
  // the other emails stay Japan's
  else if (country !== 'japan' && !(!b.kind && (b.update !== true || !b.from || b.from === 'packy')) &&
    !(country === 'thailand' && ['budget', 'visa'].includes(b.update === true ? b.from : b.kind)) && country !== 'korea') return res.status(400).json({ ok: false, error: 'Not available.' });
  // step 2 in the chat: the traveller said "yes" to trip tips (and maybe picked a trip month) after the chat was sent.
  // Only hello@ gets a note; nothing is sent to the traveller.
  if (b.update === true) {
    const trip2 = /^\d{4}-\d{2}$/.test(String(b.trip || '')) ? String(b.trip) : '';
    if (b.tips !== true) return res.status(400).json({ ok: false, error: 'Nothing to update.' });
    const ip2 = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
    if (limited('tips:' + ip2, TIPS_PER_IP)) return res.status(429).json({ ok: false, error: 'Too many requests for now. Please try again later.' });
    const gk = /^guide-([a-z-]+)$/.exec(String(b.from || '')), guide = gk && GM_GUIDES[gk[1]] ? gk[1] : '';
    const door = guide ? 'guide-' + guide : b.from === 'words' ? 'fuku' : b.from === 'budget' ? 'budget' : b.from === 'checklist' ? 'checklist' : b.from === 'visa' ? 'visa' : b.from === 'sakura' ? 'sakura' : 'packy';
    const known = TOPIC_TAGS.map(t => t[0]);
    const topics = guide ? [guide] : door === 'fuku' ? ['words'] : door === 'checklist' ? ['checklist'] : door === 'visa' ? [country === 'thailand' ? 'tdac' : country === 'korea' ? 'keta' : 'visa'] : door === 'sakura' ? ['sakura'] : door === 'budget' ? [...new Set((Array.isArray(b.topics) ? b.topics : []).map(String).filter(t => known.includes(t)))] : topicsOf(b.qs);
    // a reader who made a budget is tagged "planner", so the nudge that sends them to the planner skips them
    // even when they first joined through Packy (MailerLite keeps the first door)
    if (b.from === 'budget' && !topics.includes('planner')) topics.push('planner');
    // (B312) a Thailand reader only ever gets Thailand's tags
    if (country === 'thailand') for (let i = topics.length - 1; i >= 0; i--) if (!['bangkok', 'chiang_mai', 'islands', 'tdac', 'planner'].includes(topics[i]) && !/^(bkk|dmk)$/.test(topics[i])) topics.splice(i, 1);
    if (country === 'korea') for (let i = topics.length - 1; i >= 0; i--) if (!['keta', 'planner'].includes(topics[i])) topics.splice(i, 1);
    // the trip-tips list itself: MailerLite (26 Nov, D58). Only this explicit "Yes please" adds anyone to it.
    const ml = await mlAdd({ email, country, door, trip: trip2, topics });
    // the hello@ note stays as a backup while MailerLite is new
    let noted = false;
    if (process.env.EMAIL_USER && process.env.EMAIL_PASSWORD) {
      try {
        const t = nodemailer.createTransport({ host: 'smtp.hostinger.com', port: 465, secure: true, auth: { user: process.env.EMAIL_USER, pass: process.env.EMAIL_PASSWORD } });
        await t.sendMail({ from: '"Packy signups" <hello@packsmartapp.com>', to: 'hello@packsmartapp.com',
          subject: '[Packy signup] TRIP TIPS: YES | ' + COUNTRIES[country] + (trip2 ? ' | trip ' + trip2 : '') + (b.from === 'words' ? ' | from the cat\'s word card' : b.from === 'budget' ? ' | from the budget calculator' : b.from === 'checklist' ? ' | from the travel checklist' : b.from === 'visa' ? ' | from the visa check' : b.from === 'sakura' ? ' | from the cherry blossom page (wants the 2027 forecast)' : guide ? ' | from the ' + GM_GUIDES[guide].title : ''),
          text: 'Email: ' + email + '\nTrip tips (marketing consent): YES (' + (guide ? 'ticked "Yes please" when emailing themselves the ' + GM_GUIDES[guide].title : 'tapped "Yes please" after the ' + (b.from === 'words' ? 'cat\'s words were' : b.from === 'budget' ? 'budget was' : b.from === 'checklist' ? 'checklist was' : b.from === 'visa' ? 'visa check was' : b.from === 'sakura' ? 'bloom table was' : 'chat was') + ' emailed') + ')\nTrip month: ' + (trip2 || 'not sure') +
            '\nCountry: ' + COUNTRIES[country] + '\nTopics: ' + (topics.join(', ') || '-') + '\nMailerLite: ' + ml + '\nTime (UTC): ' + new Date().toISOString() +
            (ml === 'added' ? '' : '\n\nNot in MailerLite yet: add this subscriber by hand or ask Claude to import it.') });
        noted = true;
      } catch (e) { /* logged below */ }
    }
    console.log(JSON.stringify({ ev: 'email_tips', country, door, trip: !!trip2, topics: topics.length, ml, noted }));
    if (ml === 'added' || noted) return res.status(200).json({ ok: true });
    return res.status(502).json({ ok: false, error: 'Sorry, that did not work. Please try again.' });
  }
  if (b.kind === 'words') return sendWords(req, res, b, email, country, origin);
  if (b.kind === 'budget') return country === 'thailand' ? sendBudgetTh(req, res, b, email, origin) : country === 'korea' ? sendBudgetKr(req, res, b, email, origin) : sendBudget(req, res, b, email, country, origin);
  if (b.kind === 'checklist') return sendChecklist(req, res, b, email, origin);
  if (b.kind === 'winter') return sendWinter(req, res, b, email, origin);
  if (b.kind === 'carryon') return sendCarryOn(req, res, b, email, origin);
  if (b.kind === 'roadtrip') return sendTickList(req, res, b, email, origin, TICK_LISTS.roadtrip);
  if (b.kind === 'cruise') return sendTickList(req, res, b, email, origin, TICK_LISTS.cruise);
  if (b.kind === 'family') return sendTickList(req, res, b, email, origin, TICK_LISTS.family);
  if (b.kind === 'guide') return sendGuide(req, res, b, email, origin);
  if (b.kind === 'visa') return country === 'thailand' ? sendVisaTh(req, res, b, email, origin) : sendVisa(req, res, b, email, origin);
  if (b.kind === 'sakura') return sendSakura(req, res, b, email, origin);
  const items = (Array.isArray(b.items) ? b.items : []).slice(-10)
    .map(x => ({ q: String((x && x.q) || '').slice(0, 300), a: String((x && x.a) || '').slice(0, 4000), o: knownOffer(x && x.offer), g: guideOk(x && x.guide) }))
    .filter(x => x.q && x.a);
  if (!items.length) return res.status(400).json({ ok: false, error: 'Ask Packy a question first.' });
  const tips = b.tips === true;
  const trip = /^\d{4}-\d{2}$/.test(String(b.trip || '')) ? String(b.trip) : '';
  const page = String(b.page || '').replace(/[^a-z0-9\-\/]/gi, '').slice(0, 80);
  const next = (Array.isArray(b.next) ? b.next : []).slice(0, 3).map(x => String(x || '').slice(0, 120)).filter(Boolean);
  const again = b.again === true;
  const pocket = POCKETS[String(b.pocket || '')] ? String(b.pocket) : '';   // the traveller sent an updated chat to the address Packy remembered

  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
  if (limited(ip)) return res.status(429).json({ ok: false, error: 'Too many emails for now. Please try again later.' });
  if (!process.env.EMAIL_USER || !process.env.EMAIL_PASSWORD) return res.status(500).json({ ok: false, error: 'Email is not set up yet.' });

  const name = COUNTRIES[country], th = country === 'thailand';
  const SITE = PREVIEW.test(origin) ? origin : LIVE;
  const chat = items.map(x =>
    '<div style="margin:0 0 18px;">' +
    '<p style="margin:0 0 6px;"><span style="display:inline-block;background:#00C9A7;color:#fff;border-radius:12px;padding:6px 12px;font-weight:bold;">' + esc(x.q) + '</span></p>' +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr><td width="36" valign="top" style="padding:4px 8px 0 0;"><img src="cid:packy" width="28" height="28" alt="Packy" style="display:block;border-radius:8px;"></td><td valign="top">' +
    '<div style="background:#ffffff;border:1px solid #e3e8ec;border-radius:12px;padding:10px 14px;color:#0f0f23;font-size:15px;line-height:1.55;">' + md(srcSplit(x.a)[0], SITE) +
    // the same booking button and guide link Packy showed in the chat
    (x.g ? '<p style="margin:10px 0 0;font-size:14px;border-top:1px dashed #D5DCE0;padding-top:8px;">&#128214; More in our <a href="' + SITE + esc(x.g.url) + '" style="color:#0a8f78;font-weight:bold;">' + esc(x.g.title) + '</a></p>' : '') +
    (x.o ? '<p style="margin:10px 0 4px;"><a href="' + esc(x.o.url.startsWith('/') ? SITE + x.o.url : x.o.url) + '"' + (x.o.partner ? ' rel="nofollow noopener sponsored"' : '') +
      ' style="display:block;background:#FFF1F4;border:1.5px solid #F7B9C6;border-radius:12px;padding:10px 12px;color:#0f0f23;text-decoration:none;font-weight:bold;">' +
      (x.o.partner ? '&#127903;&#65039; ' : '&#128073; ') + esc(x.o.label) + (x.o.partner ? ' <span style="font-weight:normal;font-size:12px;color:#8a5563;">(partner link)</span>' : '') + '</a></p>' +
      (/safetywing\.com/.test(x.o.url) ? '<p style="margin:2px 0 8px;font-size:13px;color:#495057;">&#127873; ' + esc(SW_REWARD) + '</p>' : '') : '') +
    (srcSplit(x.a)[1] ? '<p style="margin:8px 0 0;font-size:11px;color:#8a93a6;">Source: ' + md(srcSplit(x.a)[1], SITE).replace(/^<p[^>]*>|<\/p>$/g, '').replace(/font-weight:bold;/g, '') + '</p>' : '') +
    '</div></td></tr></table></div>').join('');
  const html = '<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>' +
    '<body style="margin:0;padding:0;background:#f4faf8;font-family:Arial,Helvetica,sans-serif;"><div style="max-width:600px;margin:0 auto;padding:28px 16px;">' +
    '<p style="font-size:22px;font-weight:800;color:#0f0f23;margin:0 0 4px;">Pack<span style="color:#00C9A7;">Smart</span></p>' +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:14px 0 6px;"><tr><td valign="middle" style="padding-right:12px;"><img src="cid:packy" width="56" height="56" alt="Packy" style="display:block;border-radius:16px;box-shadow:0 2px 8px rgba(15,15,35,.12);"></td>' +
    '<td valign="middle"><h1 style="font-size:20px;color:#0f0f23;margin:0;">Your Packy chat about ' + name + '</h1><p style="margin:2px 0 0;color:#5a6378;font-size:13px;">From Packy, your ' + name + ' travel buddy</p></td></tr></table>' +
    '<p style="color:#5a6378;font-size:14px;margin:0 0 18px;">Here is what you asked Packy, with the official sources. Prices and times change, so check the source before you travel.</p>' +
    chat +
    '<p style="text-align:center;margin:22px 0;"><a href="' + esc(continueLink(items, next, page, country, SITE)) + '" style="display:inline-block;background:#E94560;color:#ffffff;text-decoration:none;font-weight:bold;font-size:16px;padding:13px 22px;border-radius:24px;">\uD83D\uDCAC Continue this chat with Packy</a></p>' +
    '<div style="background:#e6faf5;border-radius:12px;padding:14px 16px;margin:20px 0;font-size:14px;color:#0f0f23;">' +
    (th
      ? '<b>&#128241; Landing in Bangkok? Save the airport Pocket Guide</b><br>Arrival steps, ATMs and SIM cards, the way into town and help numbers. No app, works offline.<br>' +
        '<a href="' + SITE + '/bkk-pocket?src=packy_email" style="display:inline-block;margin:10px 8px 0 0;background:#0f0f23;color:#ffffff;text-decoration:none;font-weight:bold;border-radius:20px;padding:9px 16px;">Suvarnabhumi (BKK)</a>' +
        '<a href="' + SITE + '/dmk-pocket?src=packy_email" style="display:inline-block;margin-top:10px;background:#0f0f23;color:#ffffff;text-decoration:none;font-weight:bold;border-radius:20px;padding:9px 16px;">Don Mueang (DMK)</a></div>'
      : pocket
      ? '<b>&#128241; Save the ' + POCKETS[pocket] + ' Pocket Guide</b><br>Exits, platforms, lockers and ATMs a tap away, and it works offline at the station.<br>' +
        '<a href="' + SITE + '/' + pocket + '-pocket?src=packy_email" style="display:inline-block;margin-top:10px;background:#0f0f23;color:#ffffff;text-decoration:none;font-weight:bold;border-radius:20px;padding:9px 16px;">Open the Pocket Guide</a>' +
        '<br><a href="' + SITE + '/japan?src=packy_email#pocket-hub" style="display:inline-block;margin-top:8px;color:#0a8f78;font-weight:bold;">All our Japan Pocket Guides</a></div>'
      : '<b>&#128241; Save the Pocket Guides</b> for the airports and stations you will use: no app to install, and they work offline. ' +
        '<a href="' + SITE + '/japan?src=packy_email#pocket-hub" style="color:#0a8f78;font-weight:bold;">All our Japan Pocket Guides</a></div>') +
    askLine(SITE, 'packy_email', th ? 'thailand' : 'japan') +
    '<p style="font-size:12px;color:#8a93a6;line-height:1.5;">You received this because you asked Packy to email this chat on packsmartapp.com.' +
    (tips ? ' You also asked for trip tips for ' + name + '; reply "stop" at any time and we will not email you again.' : ' We will not email you again unless you ask.') +
    ' <a href="' + SITE + '/privacy-policy" style="color:#8a93a6;">Privacy</a></p></div></body></html>';
  const text = 'Your Packy chat about ' + name + '\n\n' + items.map(x => 'Q: ' + x.q + '\n' + x.a + (x.o ? '\n' + x.o.label + (x.o.partner ? ' (partner link)' : '') + ': ' + (x.o.url.startsWith('/') ? SITE + x.o.url : x.o.url) + (/safetywing\.com/.test(x.o.url) ? '\n' + SW_REWARD : '') : '') +
      (x.g ? '\nMore in our ' + x.g.title + ': ' + SITE + x.g.url : '')).join('\n\n') + (th ? '\n\nLanding in Bangkok? Save the airport Pocket Guide: ' + SITE + '/bkk-pocket?src=packy_email (Suvarnabhumi) or ' + SITE + '/dmk-pocket?src=packy_email (Don Mueang)' : '') + (!th && pocket ? '\n\nSave the ' + POCKETS[pocket] + ' Pocket Guide: ' + SITE + '/' + pocket + '-pocket?src=packy_email' : '') +
    '\n\nPrices and times change, so check the source before you travel.\nContinue this chat with Packy: ' + continueLink(items, next, page, country, SITE) +
    '\n\nHave a question about your travel? Ask Packy: ' + SITE + (th ? '/thailand' : '/japan') + '?src=packy_email#ask';

  let step = 'connect';
  try {
    const t = nodemailer.createTransport({ host: 'smtp.hostinger.com', port: 465, secure: true, auth: { user: process.env.EMAIL_USER, pass: process.env.EMAIL_PASSWORD } });
    step = 'traveller';
    await t.sendMail({ from: '"Packy from PackSmart" <hello@packsmartapp.com>', ...replyHeaders({ k: 'chat', c: country, p: page, t: chatTopic(items) }), to: email, subject: (again ? 'Your updated Packy chat about ' : 'Your Packy chat about ') + name, html, text,
      attachments: [{ filename: 'packy.png', content: Buffer.from(PACKY_PNG, 'base64'), contentType: 'image/png', cid: 'packy', contentDisposition: 'inline' }] });
    step = 'copy';
    await t.sendMail({
      from: '"Packy signups" <hello@packsmartapp.com>', to: 'hello@packsmartapp.com',
      subject: '[Packy signup] ' + (tips ? 'TRIP TIPS: YES' : again ? 'updated chat re-sent' : 'chat only') + ' | ' + name + (trip ? ' | trip ' + trip : ''),
      text: 'Email: ' + email + '\nTrip tips (marketing consent): ' + (tips ? 'YES (ticked the box)' : 'no') + '\nTrip month: ' + (trip || 'not given') +
        '\nCountry: ' + name + '\nPage: ' + (page || '-') + '\nTime (UTC): ' + new Date().toISOString() + '\nQuestions asked: ' + items.length +
        '\n\nImport to the email marketing service later. Only "YES" signups may get trip tips.',
    });
    console.log(JSON.stringify({ ev: 'email_chat', country, tips, again, trip: !!trip, items: items.length, ok: true }));
    return res.status(200).json({ ok: true });
  } catch (e) {
    // the mail server's reason, without any email address, so a failed send can be fixed
    const why = String((e && (e.response || e.message)) || '').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '[email]').slice(0, 200);
    console.log(JSON.stringify({ ev: 'email_chat', country, ok: false, step, code: e && e.code, smtp: e && e.responseCode, why }));
    return res.status(502).json({ ok: false, error: 'Sorry, the email could not be sent. Please try again later.' });
  }
}

// "Email me these words": the cat's 8 starter phrases, a link back to hear them, the Tokyo Pocket Guide for more, and Packy.
async function sendWords(req, res, b, email, country, origin) {
  const tips = b.tips === true;
  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
  if (limited(ip)) return res.status(429).json({ ok: false, error: 'Too many emails for now. Please try again later.' });
  if (!process.env.EMAIL_USER || !process.env.EMAIL_PASSWORD) return res.status(500).json({ ok: false, error: 'Email is not set up yet.' });
  const name = COUNTRIES[country];
  const SITE = PREVIEW.test(origin) ? origin : LIVE;
  const hear = SITE + '/japan?src=packy_email#words', ask = SITE + '/japan?src=packy_email#ask';
  const rows = WORDS.map(w =>
    '<tr><td width="40" valign="top" style="padding:10px 0 10px 12px;font-size:22px;">' + w[0] + '</td>' +
    '<td style="padding:10px 12px 10px 6px;"><div style="font-weight:bold;font-size:16px;color:#0f0f23;">' + esc(w[3]) + '</div>' +
    '<div lang="ja" style="font-size:15px;color:#0a8f78;font-weight:bold;margin-top:2px;">' + esc(w[2]) + '</div>' +
    '<div style="font-size:13px;color:#5a6378;margin-top:2px;">' + esc(w[1]) + '</div></td></tr>').join(
    '<tr><td colspan="2" style="border-top:1px solid #d9f0ea;font-size:0;line-height:0;">&nbsp;</td></tr>');
  const html = '<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>' +
    '<body style="margin:0;padding:0;background:#f4faf8;font-family:Arial,Helvetica,sans-serif;"><div style="max-width:600px;margin:0 auto;padding:28px 16px;">' +
    '<p style="font-size:22px;font-weight:800;color:#0f0f23;margin:0 0 4px;">Pack<span style="color:#00C9A7;">Smart</span></p>' +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:14px 0 6px;"><tr><td valign="middle" style="padding-right:12px;"><img src="cid:packy" width="56" height="56" alt="Packy" style="display:block;border-radius:16px;"></td>' +
    '<td valign="middle"><h1 style="font-size:20px;color:#0f0f23;margin:0;">Your first Japanese words &#127471;&#127477;</h1><p style="margin:2px 0 0;color:#5a6378;font-size:13px;">From Packy, your ' + name + ' travel buddy</p></td></tr></table>' +
    '<img src="' + SITE + '/images/fuku/words-arrival.jpg" width="600" alt="Fuku the lucky cat, with Packy as a blue backpack, waving hello in an airport arrivals hall" style="display:block;width:100%;max-width:600px;height:auto;border:0;border-radius:14px;margin:12px 0 12px;">' +
    '<p style="color:#0f0f23;font-size:15px;margin:0 0 6px;">Say hello to <b>Fuku</b>, our lucky cat. Fuku has just landed in Japan and will help you with your Japanese.</p>' +
    '<p style="color:#5a6378;font-size:14px;margin:0 0 14px;">Eight words that go a long way. A smile and a small bow help too.</p>' +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#ffffff;border:1px solid #d9f0ea;border-radius:14px;">' + rows + '</table>' +
    '<p style="text-align:center;margin:22px 0 10px;"><a href="' + esc(hear) + '" style="display:inline-block;background:#E94560;color:#ffffff;text-decoration:none;font-weight:bold;font-size:16px;padding:13px 22px;border-radius:24px;">&#128266; Hear them again</a></p>' +
    '<div style="background:#e6faf5;border-radius:12px;padding:16px 12px 10px;margin:20px 0;font-size:14px;color:#0f0f23;">' +
    '<p style="margin:0 4px 4px;"><b>&#128241; 80+ more phrases in every Pocket Guide</b></p>' +
    '<p style="margin:0 4px 12px;color:#3f4a5c;">No app to install, and they work without a signal: phrases, plus exits, platforms, lockers and ATMs. Tap the airport or station you will use.</p>' +
    iconRow('Airports', POCKET_ICONS.slice(0, 4), SITE) + iconRow('Stations', POCKET_ICONS.slice(4), SITE) + '</div>' +
    '<div style="background:#ffffff;border:1px solid #e3e8ec;border-radius:12px;padding:14px 16px;margin:0 0 20px;font-size:14px;color:#0f0f23;">' +
    '<b>&#128172; Got a question about your trip?</b><br>Ask Packy about trains, airports, money and luggage in ' + name + '. Answers come from official sources.<br>' +
    '<a href="' + esc(ask) + '" style="display:inline-block;margin-top:8px;color:#0a8f78;font-weight:bold;">Ask Packy</a></div>' +
    '<p style="font-size:12px;color:#8a93a6;line-height:1.5;">You received this because you asked for these words on packsmartapp.com.' +
    (tips ? ' You also asked for trip tips for ' + name + '; reply "stop" at any time and we will not email you again.' : ' We will not email you again unless you ask.') +
    ' The picture of Fuku is made with AI. <a href="' + SITE + '/privacy-policy" style="color:#8a93a6;">Privacy</a></p></div></body></html>';
  const text = 'Your first Japanese words, from Packy\n\nSay hello to Fuku, our lucky cat. Fuku has just landed in Japan and will help you with your Japanese.\n\n' + WORDS.map(w => w[3] + '  ' + w[2] + '  (' + w[1] + ')').join('\n') +
    '\n\nHear them again: ' + hear + '\n\n80+ more phrases in every Pocket Guide (no app, works offline):\n' + POCKET_ICONS.map(g => g[1] + ': ' + SITE + '/' + g[0] + '-pocket?src=packy_email').join('\n') + '\n\nAsk Packy about your trip: ' + ask;
  let step = 'connect';
  try {
    const t = nodemailer.createTransport({ host: 'smtp.hostinger.com', port: 465, secure: true, auth: { user: process.env.EMAIL_USER, pass: process.env.EMAIL_PASSWORD } });
    step = 'traveller';
    await t.sendMail({ from: '"Packy from PackSmart" <hello@packsmartapp.com>', ...replyHeaders({ k: 'words' }), to: email, subject: 'Your first Japanese words, from Packy', html, text,
      attachments: [{ filename: 'packy.png', content: Buffer.from(PACKY_PNG, 'base64'), contentType: 'image/png', cid: 'packy', contentDisposition: 'inline' }] });
    step = 'copy';
    await t.sendMail({
      from: '"Packy signups" <hello@packsmartapp.com>', to: 'hello@packsmartapp.com',
      subject: '[Packy signup] ' + (tips ? 'TRIP TIPS: YES' : 'words only') + ' | ' + name + ' | from the cat\'s word card',
      text: 'Email: ' + email + '\nTrip tips (marketing consent): ' + (tips ? 'YES (ticked the box)' : 'no') + '\nFrom: the lucky cat\'s word card on /japan ("Email me these words")' +
        '\nCountry: ' + name + '\nTime (UTC): ' + new Date().toISOString() + '\n\nImport to the email marketing service later. Only "YES" signups may get trip tips.',
    });
    console.log(JSON.stringify({ ev: 'email_words', country, tips, ok: true }));
    return res.status(200).json({ ok: true });
  } catch (e) {
    const why = String((e && (e.response || e.message)) || '').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '[email]').slice(0, 200);
    console.log(JSON.stringify({ ev: 'email_words', country, ok: false, step, code: e && e.code, smtp: e && e.responseCode, why }));
    return res.status(502).json({ ok: false, error: 'Sorry, the email could not be sent. Please try again later.' });
  }
}

// "Email it to me" on the budget calculator: the estimate, the trip, a link back to the exact budget, the booking links.
// The calculator's settings come in as its own short query string (letters, numbers, = and &) and are checked here; the
// partner links are fixed below (the same Sub IDs as the page; w86 checks they match).
const BUDGET_LINKS = [
  ['flights', 'Flights', 'Search flights', 'https://tp.media/r?campaign_id=111&marker=711400&p=4136&trs=508747&sub_id=budget-flights&u=https%3A%2F%2Fwww.kiwi.com%2Fen%2F'],
  ['hotels_nt', 'Hotels in Tokyo (book early)', 'Compare hotel prices in Tokyo', 'https://www.trip.com/t/e4IyfbKsLX2'],
  ['hotels_nk', 'Hotels in Kyoto (book early)', 'Compare hotel prices in Kyoto', 'https://www.trip.com/t/4JsycAMsLX2'],
  ['hotels_no', 'Hotels in Osaka (book early)', 'Compare hotel prices in Osaka', 'https://www.trip.com/t/1OsGXPLsLX2'],
  ['hotels_nh', 'Hotels in Sapporo (book early)', 'Compare hotel prices in Sapporo', 'https://www.trip.com/t/Fs5qalMsLX2'],
  ['hotels_nf', 'Hotels in Fukuoka (book early)', 'Compare hotel prices in Fukuoka', 'https://www.trip.com/t/3hasj7GSNX2'],
  ['hotels_nhr', 'Hotels in Hiroshima (book early)', 'Compare hotel prices in Hiroshima', 'https://www.trip.com/t/fTed7Og2OX2'],
  ['hotels', 'Hotels (book early)', 'Compare hotel prices', 'https://www.trip.com/t/EcsTc1Ml6U2'],
  ['jrpass', 'Japan Rail Pass', 'Check today\'s price and book', 'https://www.getyourguide.com/s/?q=japan%20rail%20pass&partner_id=D7IXONS&cmp=ps-budget-jrpass'],
  ['shinkansen', 'Shinkansen tickets', 'Book Shinkansen tickets online', 'https://www.japan-bullettrain.com/?via=packsmart'],
  ['subway', 'Tokyo Subway Ticket', 'Check today\'s price and book', 'https://www.getyourguide.com/s/?q=tokyo%20subway%20ticket&partner_id=D7IXONS&cmp=ps-budget-subway'],
  ['parks', 'Tokyo Disney tickets', 'Compare Tokyo Disney and theme park tickets', 'https://www.getyourguide.com/s/?q=tokyo%20disney%20tickets&partner_id=D7IXONS&cmp=ps-budget-disney'],
  ['sanrio', 'Sanrio Puroland tickets', 'Check today\'s price and book', 'https://www.getyourguide.com/s/?q=sanrio%20puroland&partner_id=D7IXONS&cmp=ps-budget-sanrio'],
  // the planner's food tours (w86 FT): one row per tour page, under the tour's heading
  ['ftk-0', 'Tokyo food tour (with a local guide)', 'Tsukiji breakfast tour', 'https://tours.arigatojapan.co.jp/tour/tsukiji-breakfast-tour?rfsn=9424402.1c37c6&subid=budget-email'],
  ['ftk-1', 'Tokyo food tour (with a local guide)', 'Old Town Tokyo, Yanaka (daytime)', 'https://tours.arigatojapan.co.jp/tour/yanaka-food-tour?rfsn=9424402.1c37c6&subid=budget-email'],
  ['ftk-2', 'Tokyo food tour (with a local guide)', 'Shinjuku and Golden Gai (evening)', 'https://tours.arigatojapan.co.jp/tour/shinjuku-golden-gai-tour?rfsn=9424402.1c37c6&subid=budget-email'],
  ['fky-0', 'Kyoto food tour (with a local guide)', 'Gion and kaiseki (evening)', 'https://tours.arigatojapan.co.jp/tour/kyoto-gion-night-tour?rfsn=9424402.1c37c6&subid=budget-email'],
  ['fky-1', 'Kyoto food tour (with a local guide)', 'Pontocho food tour (evening)', 'https://tours.arigatojapan.co.jp/tour/kyoto-pontocho-tour?rfsn=9424402.1c37c6&subid=budget-email'],
  ['fky-2', 'Kyoto food tour (with a local guide)', 'Sake brewery tour', 'https://tours.arigatojapan.co.jp/tour/kyoto-sake-brewery?rfsn=9424402.1c37c6&subid=budget-email'],
  ['fky-3', 'Kyoto food tour (with a local guide)', 'Matcha green tea tour', 'https://tours.arigatojapan.co.jp/tour/kyoto-matcha-tour?rfsn=9424402.1c37c6&subid=budget-email'],
  ['fos-0', 'Osaka food tour (with a local guide)', 'Dotonbori food tour (daytime)', 'https://tours.arigatojapan.co.jp/tour/osaka-dontonbori-day-tour?rfsn=9424402.1c37c6&subid=budget-email'],
  ['fos-1', 'Osaka food tour (with a local guide)', 'Shinsekai street food (evening)', 'https://tours.arigatojapan.co.jp/tour/osaka-shinsekai-evening?rfsn=9424402.1c37c6&subid=budget-email'],
  ['fos-2', 'Osaka food tour (with a local guide)', 'Craft beer in Umeda (evening)', 'https://tours.arigatojapan.co.jp/tour/umeda-craft-beer-tour?rfsn=9424402.1c37c6&subid=budget-email'],
  ['fhi-0', 'Hiroshima food tour (with a local guide)', 'Hiroshima food tour (evening)', 'https://tours.arigatojapan.co.jp/tour/best-of-hiroshima-tour?rfsn=9424402.1c37c6&subid=budget-email'],
  ['fhi-1', 'Hiroshima food tour (with a local guide)', 'Saijo sake brewery tour', 'https://tours.arigatojapan.co.jp/tour/hiroshima-sake-town-day?rfsn=9424402.1c37c6&subid=budget-email'],
  ['esim', 'eSIM data', 'See eSIM data plans for Japan', 'https://airalo.tpo.lu/Clb3c83S'],
  ['insurance', 'Travel medical insurance', 'Get a travel medical insurance quote', 'https://safetywing.com/nomad-insurance?referenceID=26492686&campaign=ari---newsletter---budget-email---dec-2026&utm_campaign=ari---newsletter---budget-email---dec-2026&utm_source=26492686&utm_medium=Ambassador'],
  ['transfer', 'Airport to town (a private car; trains are sold at the airport)', 'Book a private airport transfer', 'https://tpo.lu/hPV4u7AE']];
// The Pocket Guides for the trip in the budget email (4 Dec 2026, owner): the arrival and departure airports, then one
// guide per city with nights, in the planner's order. Icons are the guides' own (tools/pocket_guides.json); w143 checks
// that each key here is a guide in GM_GUIDES and that its icon file exists.
export const BUDGET_PG_AIR = { narita: 'narita', haneda: 'haneda', kansai: 'kix', chitose: 'new-chitose', fukuoka: 'hakata' };
export const BUDGET_PG_CITY = [['nt', 'tokyo'], ['nk', 'kyoto'], ['no', 'osaka'], ['nhr', 'hiroshima'], ['nf', 'hakata'], ['nh', 'sapporo'],
  ['nng', 'nagoya'], ['nkz', 'kanazawa'], ['nty', 'takayama']];
export const BUDGET_PG_ICON = { narita: 'narita-icon-v2-192.png', haneda: 'haneda-icon-v2-192.png', kix: 'kix-icon-192.png',
  'new-chitose': 'new-chitose-icon-192.png', tokyo: 'tokyo-icon-192.png', kyoto: 'kyoto-icon-192.png', osaka: 'osaka-icon-192.png',
  hiroshima: 'hiroshima-icon-v2-192.png', hakata: 'hakata-icon-v2-192.png', sapporo: 'sapporo-icon-192.png', nagoya: 'nagoya-icon-v2-192.png',
  kanazawa: 'kanazawa-icon-v2-192.png', takayama: 'takayama-icon-v2-192.png' };
export function budgetGuides(P, n) {
  const ap = P.a || (n('nt') ? 'narita' : n('nk') || n('no') ? 'kansai' : n('nh') ? 'chitose' : n('nf') ? 'fukuoka' : n('nhr') ? 'kansai' : 'narita');
  const keys = [BUDGET_PG_AIR[ap], BUDGET_PG_AIR[P.d || ap]].concat(BUDGET_PG_CITY.filter(c => n(c[0])).map(c => c[1]));
  return [...new Set(keys.filter(k => k && GM_GUIDES[k]))].slice(0, 6);
}
function budgetGuidesHtml(SITE, keys) {
  // no table inside a link: some mail clients split it into an empty bar above the tile (4 Dec 2026)
  const cell = k => { const u = SITE + '/' + k + '-pocket?src=budget_email';
    return '<td width="50%" valign="top" style="padding:5px;"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="border-collapse:separate;background:#ffffff;border:2px solid #1e2433;border-radius:14px;box-shadow:0 3px 0 #1e2433;"><tr>' +
    '<td width="48" valign="middle" style="padding:10px 0 10px 10px;"><a href="' + u + '" style="text-decoration:none;"><img src="' + SITE + '/images/' + BUDGET_PG_ICON[k] + '" width="38" height="38" alt="" style="display:block;border:0;border-radius:9px;"></a></td>' +
    '<td valign="middle" style="padding:10px 10px 10px 2px;"><a href="' + u + '" style="display:block;text-decoration:none;font-weight:bold;font-size:14px;line-height:1.25;color:#0f0f23;">' + esc(GM_GUIDES[k].name) + '</a></td></tr></table></td>'; };
  let rows = '';
  for (let i = 0; i < keys.length; i += 2) rows += '<tr>' + cell(keys[i]) + (keys[i + 1] ? cell(keys[i + 1]) : '<td width="50%"></td>') + '</tr>';
  return '<h2 style="font-size:16px;color:#0f0f23;margin:24px 0 4px;">Your Pocket Guides &#128241;</h2>' +
    '<p style="color:#3b4256;font-size:14px;line-height:1.5;margin:0 0 6px;">For the airports and cities on your trip: ATMs, exits, trains, lockers and help numbers. No app, works offline.</p>' +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="margin:0 -5px;">' + rows + '</table>' +
    '<p style="color:#5a6378;font-size:13px;line-height:1.5;margin:8px 0 0;">Add each one to your Home Screen (on iPhone: Share, then Add to Home Screen), open it once from the new icon while you have signal, and wait for &ldquo;Ready offline &#10003;&rdquo;. ' +
    '<a href="' + SITE + '/pocket-guides?src=budget_email" style="color:#0a8f78;font-weight:bold;">All ' + Object.keys(GM_GUIDES).length + ' Pocket Guides &rarr;</a></p>';
}

// The reader's currency in the budget email (11 Dec 2026, B183): the planner puts cu=INR, PHP, IDR or USD in the budget's
// address when the reader sees that currency (an ad's src or the time zone); the email shows it under the yen, at the
// same round rates the page states. w86 fails if these differ from its DATA. [symbol, yen per unit, rounding step, label]
const BUDGET_CUR = { USD: ['US$', 155, 100, '\u00a5155 = US$1'], INR: ['\u20b9', 1.8, 1000, '\u00a51.8 = \u20b91'], PHP: ['\u20b1', 2.7, 1000, '\u00a52.7 = \u20b11'], IDR: ['Rp', 1 / 106, 100000, '\u00a51 = Rp106'] };
export function budgetLocal(cu, lo, hi) {
  const c = BUDGET_CUR[cu];
  if (!c) return null;
  const r = v => Math.max(c[2], Math.round(v / c[1] / c[2]) * c[2]);
  const f = v => v.toLocaleString(cu === 'INR' ? 'en-IN' : 'en-US');
  const a = r(lo), z = r(hi);
  return { total: 'About ' + c[0] + f(a) + (z > a ? '\u2013' + f(z) : ''), rate: 'at about ' + c[3] };
}

async function sendBudget(req, res, b, email, country, origin) {
  const q = String(b.q || '');
  // the planner's keys and up to 200 of them; w86 asserts its own keys fit this rule
  if (!/^[a-z][a-z0-9]{0,3}=[A-Za-z0-9_-]{1,12}(&[a-z][a-z0-9]{0,3}=[A-Za-z0-9_-]{1,12}){0,199}$/.test(q)) return res.status(400).json({ ok: false, error: 'Please work out your budget first.' });
  const P = Object.fromEntries(q.split('&').map(x => x.split('=')));
  const n = k => Math.max(0, Math.min(40, parseInt(P[k], 10) || 0));
  const lo = Math.round(Number(b.lo)), hi = Math.round(Number(b.hi));
  if (!(lo > 0 && hi >= lo && hi < 1e8)) return res.status(400).json({ ok: false, error: 'Please work out your budget first.' });
  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
  const wait = waitFor('budget-to:' + email, BUDGET_PER_EMAIL);
  if (wait) { console.log(JSON.stringify({ ev: 'email_budget_wait', wait })); return res.status(429).json({ ok: false, error: 'You have emailed this budget to this address ' + BUDGET_PER_EMAIL + ' times in the last hour. To keep our emails out of spam folders, please try again in about ' + wait + ' minute' + (wait > 1 ? 's' : '') + '.' }); }
  if (limited('budget-ip:' + ip, BUDGET_PER_IP)) return res.status(429).json({ ok: false, error: 'Too many emails for now. Please try again later.' });
  if (!process.env.EMAIL_USER || !process.env.EMAIL_PASSWORD) return res.status(500).json({ ok: false, error: 'Email is not set up yet.' });
  const SITE = PREVIEW.test(origin) ? origin : LIVE;
  const open = SITE + '/japan-budget?' + q + '&src=budget_email';
  const yen = v => '¥' + v.toLocaleString('en-US');
  const total = yen(lo) + (hi > lo ? '–' + yen(hi).slice(1) : '');
  const loc = budgetLocal(P.cu, lo, hi);   // null for yen readers: the email stays as it was
  const ad = n('ad') + n('tn'), ch = n('ch'), inf = n('in'), ppl = ad + ch + inf;
  const CITIES = [['nt', 'Tokyo'], ['nk', 'Kyoto'], ['no', 'Osaka'], ['nhr', 'Hiroshima'], ['nf', 'Fukuoka'], ['nh', 'Hokkaido'], ['nng', 'Nagoya'], ['nkz', 'Kanazawa'], ['nty', 'Takayama'], ['nhk', 'Hakuba']];   // the planner's cities (w86 CK)
  const areas = CITIES.filter(a => n(a[0])).map(a => n(a[0]) + ' in ' + a[1]);
  const nights = CITIES.reduce((t, a) => t + n(a[0]), 0);
  const who = [ad + ' adult' + (ad > 1 ? 's' : ''), ch ? ch + ' child' + (ch > 1 ? 'ren' : '') : '', inf ? inf + ' under 6' : ''].filter(Boolean).join(', ');
  const trip = who + ' · ' + nights + ' night' + (nights > 1 ? 's' : '') + (areas.length ? ' (' + areas.join(', ') + ')' : '');
  const kan = n('nk') + n('no'), jr = P.jr === '1';
  const hk = [...new Set(CITIES.map(a => a[0]).filter(k => n(k)).map(k => BUDGET_LINKS.some(l => l[0] === 'hotels_' + k) ? 'hotels_' + k : 'hotels'))];
  const want = ['flights'].concat(hk.length ? hk : ['hotels'], jr ? ['jrpass'] : [], (n('nt') && kan || n('nng') || (n('nf') || n('nhr')) && (n('nt') || kan || n('nf'))) && !jr ? ['shinkansen'] : [], n('nt') ? ['subway'] : [], n('dn') || n('ds') ? ['parks'] : [], P.sa === '1' ? ['sanrio'] : [], BUDGET_LINKS.map(l => l[0]).filter(k => /^f[a-z]{2}-\d$/.test(k) && n(k.slice(0, 3))), ['esim', 'insurance', 'transfer']);
  const rows = BUDGET_LINKS.filter(l => want.includes(l[0])).map((l, i, a) => (i && a[i - 1][1] === l[1]) ?
    '<tr><td style="padding:0 14px 12px;"><a href="' + esc(l[3]) + '" style="color:#0a8f78;font-weight:bold;font-size:14px;">' + esc(l[2]) + '</a></td></tr>' :
    '<tr><td style="padding:12px 14px;border-top:1px solid #e3e8ec;"><div style="font-weight:bold;color:#0f0f23;">&#9744; ' + esc(l[1]) + '</div>' +
    '<a href="' + esc(l[3]) + '" style="color:#0a8f78;font-weight:bold;font-size:14px;">' + esc(l[2]) + '</a>' +
    (l[0] === 'insurance' ? '<div style="margin-top:6px;font-size:13px;color:#495057;">&#127873; ' + esc(SW_REWARD) + '</div>' : '') + '</td></tr>').join('');
  const plain = [];
  const tips = false;
  const pg = budgetGuides(P, n);
  const html = '<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>' +
    '<body style="margin:0;padding:0;background:#f4faf8;font-family:Arial,Helvetica,sans-serif;"><div style="max-width:600px;margin:0 auto;padding:28px 16px;">' +
    '<p style="font-size:22px;font-weight:800;color:#0f0f23;margin:0 0 4px;">Pack<span style="color:#00C9A7;">Smart</span></p>' +
    '<h1 style="font-size:20px;color:#0f0f23;margin:14px 0 4px;">Your Japan trip budget &#127471;&#127477;</h1>' +
    '<p style="color:#5a6378;font-size:14px;margin:0 0 14px;">' + esc(trip) + '</p>' +
    '<div style="background:#0f0f23;border-radius:14px;padding:18px 16px;color:#ffffff;">' +
    '<div style="font-size:13px;color:#bfc6d6;">Your estimated budget</div><div style="font-size:28px;font-weight:bold;color:#00C9A7;margin:4px 0;">' + total + '</div>' +
    (loc ? '<div style="font-size:18px;font-weight:bold;color:#ffffff;margin:0 0 6px;">' + esc(loc.total) + ' <span style="font-size:13px;font-weight:normal;color:#bfc6d6;">(' + esc(loc.rate) + '; you pay in yen in Japan)</span></div>' : '') +
    '<div style="font-size:13px;color:#bfc6d6;">About ' + yen(Math.round(lo / Math.max(1, ppl))) + ' per person, for the costs priced on the page. Prices from official pages where we have them, rounded.</div></div>' +
    '<p style="text-align:center;margin:22px 0 10px;"><a href="' + esc(open) + '" style="display:inline-block;background:#E94560;color:#ffffff;text-decoration:none;font-weight:bold;font-size:16px;padding:13px 22px;border-radius:24px;">Open your budget</a></p>' +
    '<p style="text-align:center;color:#5a6378;font-size:13px;margin:0 0 22px;">The full breakdown, and you can change anything. Fares and prices may have moved since.</p>' +
    '<h2 style="font-size:16px;color:#0f0f23;margin:0 0 8px;">To book</h2>' +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#ffffff;border:1px solid #d9f0ea;border-radius:14px;">' +
    plain.map(t => '<tr><td style="padding:12px 14px;border-top:1px solid #e3e8ec;color:#0f0f23;">&#9744; <b>' + esc(t.split(':')[0]) + '</b>:' + esc(t.slice(t.indexOf(':') + 1)) + '</td></tr>').join('') + rows + '</table>' +
    (pg.length ? budgetGuidesHtml(SITE, pg) : '') +
    askLine(SITE, 'budget_email') +
    '<p style="font-size:12px;color:#8a93a6;line-height:1.5;margin-top:20px;">Partner links are marked; we may earn a commission at no cost to you. You received this because you asked for your budget on packsmartapp.com. We will not email you again unless you ask. ' +
    '<a href="' + SITE + '/privacy-policy" style="color:#8a93a6;">Privacy</a></p></div></body></html>';
  const text = 'Your Japan trip budget\n' + trip + '\n\nYour estimated budget: ' + total + (loc ? '\n' + loc.total + ' (' + loc.rate + '; you pay in yen in Japan)' : '') + '\n\nOpen your budget: ' + open + '\n\nTo book:\n' +
    (plain.length ? plain.map(t => '- ' + t).join('\n') + '\n' : '') + BUDGET_LINKS.filter(l => want.includes(l[0])).map(l => '- ' + (l[0].includes('-') ? l[2] : l[1]) + ': ' + l[3]).join('\n') +
    (pg.length ? '\n\nYour Pocket Guides (no app, works offline; add each to your Home Screen, open it once while online, wait for "Ready offline"):\n' + pg.map(k => '- ' + GM_GUIDES[k].name + ': ' + SITE + '/' + k + '-pocket?src=budget_email').join('\n') + '\n- All Pocket Guides: ' + SITE + '/pocket-guides?src=budget_email' : '') +
    '\n\nHave a question about your travel? Ask Packy: ' + SITE + '/japan?src=budget_email#ask';
  let step = 'connect';
  try {
    step = 'traveller';
    const { t } = await sendOnce(SMTP(), { from: '"PackSmart" <hello@packsmartapp.com>', ...replyHeaders({ k: 'budget' }), to: email, subject: 'Your Japan trip budget: ' + (loc ? loc.total.replace('About', 'about') : total), html, text });
    step = 'copy';   // the reader's email is out: a failed copy to hello@ is logged, never shown to the reader as a failure
    await t.sendMail({
      from: '"Packy signups" <hello@packsmartapp.com>', to: 'hello@packsmartapp.com',
      subject: '[Packy signup] budget only | Japan | from the budget calculator',
      text: 'Email: ' + email + '\nTrip tips (marketing consent): no (they can say yes after the email is sent)\nFrom: the budget calculator ("Email it to me")' +
        '\nTrip: ' + trip + '\nEstimate: ' + total + (loc ? ' (' + loc.total + ')' : '') + '\nTime (UTC): ' + new Date().toISOString() + '\n\nOnly "YES" signups may get trip tips.',
    }).catch(e => console.log(JSON.stringify({ ev: 'email_budget_copy', ok: false, code: e && e.code })));
    console.log(JSON.stringify({ ev: 'email_budget', country, cur: loc ? P.cu : 'JPY', tips, ok: true }));
    return res.status(200).json({ ok: true });
  } catch (e) {
    const why = String((e && (e.response || e.message)) || '').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '[email]').slice(0, 200);
    console.log(JSON.stringify({ ev: 'email_budget', country, cur: loc ? P.cu : 'JPY', ok: false, step, code: e && e.code, smtp: e && e.responseCode, why }));
    return res.status(502).json({ ok: false, error: 'Sorry, the email could not be sent. Please try again later.' });
  }
}

// "Email me my budget" on the Thailand trip cost calculator /thailand-budget (kind: 'budget', country: 'thailand',
// 16 Dec 2026, B312, D58). Only the calculator's state comes from the request (the address the page keeps); every price
// and the total are worked out again here from api/_th_budget.js (written by tools/w206 from the same prices). The
// reader's own hotel, food and flight figures are theirs and say so. Partner links only in "Next for your trip",
// labelled. 3 an hour per address, like the Japan budget email.
const TB_SW = 'ari---newsletter---budget-th-email---dec-2026';
const TB_NEXT = [   // [what, button, link, partner]
  ['Mobile data from the moment you land', 'See the Thailand eSIM', 'https://airalo.tpo.lu/eTyPfj8p', true],
  ['Travel medical insurance (not a visa requirement)', 'Get a travel medical insurance quote', 'https://safetywing.com/nomad-insurance?referenceID=26492686&campaign=' + TB_SW + '&utm_campaign=' + TB_SW + '&utm_source=26492686&utm_medium=Ambassador', true],
  ['Rather pay once for the whole trip?', 'Compare guided multi-day Thailand tours', 'https://www.tourradar.com/d/thailand?utm_source=partner-traveller-1471305&utm_medium=ambassador&utm_campaign=ps-thailandbudget-email-tours', true],
  ['Flights to Thailand', 'Compare flights', '/flights?src=budget_email', false]];
async function sendBudgetTh(req, res, b, email, origin) {
  const q = String(b.q || ''), st = tbParse(q);
  if (!st) return res.status(400).json({ ok: false, error: 'Please work out your budget first.' });
  const R = tbCompute(st);
  if (!(R.total > 0)) return res.status(400).json({ ok: false, error: 'Please add something to your trip first.' });
  // (B320) the reader's "Show my total in" currency from the address, under the baht, at the page's round rates
  const cvT = tbConv(st.cu, R.total), cvNote = tbRate(st.cu);
  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
  const wait = waitFor('budget-to:' + email, BUDGET_PER_EMAIL);
  if (wait) return res.status(429).json({ ok: false, error: 'You have emailed this budget to this address ' + BUDGET_PER_EMAIL + ' times in the last hour. To keep our emails out of spam folders, please try again in about ' + wait + ' minute' + (wait > 1 ? 's' : '') + '.' });
  if (limited('budget-ip:' + ip, BUDGET_PER_IP)) return res.status(429).json({ ok: false, error: 'Too many emails for now. Please try again later.' });
  if (!process.env.EMAIL_USER || !process.env.EMAIL_PASSWORD) return res.status(500).json({ ok: false, error: 'Email is not set up yet.' });
  const SITE = PREVIEW.test(origin) ? origin : LIVE;
  const open = SITE + '/thailand-budget?' + q + '&src=budget_email';
  const baht = v => '฿' + Math.round(v).toLocaleString('en-US');
  const ppl = R.ppl;
  const who = [st.ad + ' adult' + (st.ad > 1 ? 's' : ''), st.kt ? st.kt + ' child' + (st.kt > 1 ? 'ren' : '') + ' 120 cm or taller' : '', st.ks ? st.ks + ' under 120 cm' : ''].filter(Boolean).join(', ');
  const areas = TB_AREAS.filter(a => st[a[0]]).map(a => st[a[0]] + ' in ' + a[1]);
  const trip = who + ' · ' + R.n + ' night' + (R.n === 1 ? '' : 's') + (areas.length ? ' (' + areas.join(', ') + ')' : '');
  let g = '';
  const rows = R.lines.map(l => { const head = l[0] !== g ? (g = l[0], '<tr><td colspan="2" style="padding:12px 14px 4px;font-size:12px;font-weight:bold;color:#a3242c;text-transform:uppercase;letter-spacing:.04em;">' + esc(l[0]) + '</td></tr>') : '';
    return head + '<tr><td style="padding:6px 14px;color:#0f0f23;font-size:14px;border-top:1px solid #f0e6d6;">' + esc(l[1]) + (l[3] ? '<div style="font-size:12px;color:#8a93a6;">' + esc(l[3]) + '</div>' : '') + '</td>' +
      '<td style="padding:6px 14px;text-align:right;font-weight:bold;color:#0f0f23;font-size:14px;white-space:nowrap;border-top:1px solid #f0e6d6;vertical-align:top;">' + baht(l[2]) + '</td></tr>'; }).join('');
  const pgs = st.ar === 'red' ? [['dmk', 'Don Mueang Airport']] : st.ar === 'arl' || st.ar === 'taxi' ? [['bkk', 'Suvarnabhumi Airport']] : [['bkk', 'Suvarnabhumi Airport'], ['dmk', 'Don Mueang Airport']];
  const link = u => u.startsWith('/') ? SITE + u : u;
  const next = TB_NEXT.map(x => '<tr><td style="padding:12px 14px;border-top:1px solid #e3e8ec;"><div style="font-weight:bold;color:#0f0f23;">&#9744; ' + esc(x[0]) + '</div>' +
    '<a href="' + esc(link(x[2])) + '" style="color:#0a8f78;font-weight:bold;font-size:14px;">' + esc(x[1]) + '</a>' + (x[3] ? ' <span style="font-size:12px;color:#8a93a6;">(partner link)</span>' : '') +
    (/safetywing\.com/.test(x[2]) ? '<div style="margin-top:6px;font-size:13px;color:#495057;">&#127873; ' + esc(SW_REWARD) + '</div>' : '') + '</td></tr>').join('');
  const html = '<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>' +
    '<body style="margin:0;padding:0;background:#fbf6ee;font-family:Arial,Helvetica,sans-serif;"><div style="max-width:600px;margin:0 auto;padding:28px 16px;">' +
    '<p style="font-size:22px;font-weight:800;color:#0f0f23;margin:0 0 4px;">Pack<span style="color:#00C9A7;">Smart</span></p>' +
    '<h1 style="font-size:20px;color:#0f0f23;margin:14px 0 4px;">Your Thailand trip budget &#127481;&#127469;</h1>' +
    '<p style="color:#5a6378;font-size:14px;margin:0 0 14px;">' + esc(trip) + '</p>' +
    '<div style="background:#6e1820;border-radius:14px;padding:18px 16px;color:#ffffff;border-bottom:5px solid #f6d57a;">' +
    '<div style="font-size:13px;color:#f3d9c9;">Your total</div><div style="font-size:28px;font-weight:bold;color:#f6d57a;margin:4px 0;">' + baht(R.total) + '</div>' +
    (cvT ? '<div style="font-size:16px;font-weight:bold;color:#ffffff;margin:0 0 6px;">About ' + esc(cvT) + (ppl > 1 ? ', or ' + esc(tbConv(st.cu, R.total / ppl)) + ' a person' : '') + '</div><div style="font-size:12px;color:#f3d9c9;margin:0 0 8px;">At ' + esc(cvNote) + '.</div>' : '') +
    '<div style="font-size:13px;color:#f3d9c9;">' + (ppl > 1 ? 'About ' + baht(R.total / ppl) + ' a person. ' : '') + 'Official fees and fares: ' + baht(R.official) + '. Your own hotel, food and flight figures are as you typed them.</div></div>' +
    '<p style="text-align:center;margin:22px 0 10px;"><a href="' + esc(open) + '" style="display:inline-block;background:#E94560;color:#ffffff;text-decoration:none;font-weight:bold;font-size:16px;padding:13px 22px;border-radius:24px;">Open your budget</a></p>' +
    '<p style="text-align:center;color:#5a6378;font-size:13px;margin:0 0 22px;">Change anything there. Prices change, so check at the gate or the pier.</p>' +
    '<h2 style="font-size:16px;color:#0f0f23;margin:0 0 8px;">What it adds up to</h2>' +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#ffffff;border:1px solid #eadfcb;border-radius:14px;">' + rows +
    '<tr><td style="padding:12px 14px;font-weight:bold;color:#0f0f23;border-top:2px solid #0f0f23;">Total</td><td style="padding:12px 14px;text-align:right;font-weight:bold;color:#0f0f23;border-top:2px solid #0f0f23;">' + baht(R.total) + '</td></tr></table>' +
    '<p style="font-size:12px;color:#8a93a6;line-height:1.5;margin:8px 0 22px;">Official prices as read on ' + esc(String(TB_CHECKED)) + ', each with its source. Wat Arun, trains to Chiang Mai, long-distance buses, Phi Phi ferries and taxi meters are not priced: the page says where to find each.</p>' +
    '<h2 style="font-size:16px;color:#0f0f23;margin:0 0 8px;">Next for your trip</h2>' +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#ffffff;border:1px solid #d9f0ea;border-radius:14px;">' + next + '</table>' +
    '<div style="background:#fff3dc;border:1px solid #f6d57a;border-radius:14px;padding:14px 16px;margin:20px 0 0;">' +
    '<div style="font-weight:bold;color:#0f0f23;margin:0 0 6px;">&#9992;&#65039; Landing in Bangkok? Save the airport Pocket Guide</div>' +
    '<div style="font-size:13px;color:#495057;margin:0 0 8px;">Arrival steps, trains into town, cash, SIM and help numbers. No app, works offline: add it to your Home Screen and open it once while online.</div>' +
    pgs.map(p => '<a href="' + SITE + '/' + p[0] + '-pocket?src=budget_email" style="display:inline-block;margin:0 8px 6px 0;color:#0a8f78;font-weight:bold;font-size:14px;">' + p[1] + ' &rarr;</a>').join('') + '</div>' +
    askLine(SITE, 'budget_email', 'thailand') +
    '<p style="font-size:12px;color:#8a93a6;line-height:1.5;margin-top:20px;">Partner links are marked; we may earn a commission at no cost to you. You received this because you asked for your budget on packsmartapp.com. We will not email you again unless you ask. ' +
    '<a href="' + SITE + '/privacy-policy" style="color:#8a93a6;">Privacy</a></p></div></body></html>';
  const text = 'Your Thailand trip budget\n' + trip + '\n\nYour total: ' + baht(R.total) + (ppl > 1 ? ' (about ' + baht(R.total / ppl) + ' a person)' : '') + (cvT ? '\nAbout ' + cvT + ', at ' + cvNote + '.' : '') + '\nOfficial fees and fares: ' + baht(R.official) + '\n\nOpen your budget: ' + open + '\n\n' +
    R.lines.map(l => '- ' + l[1] + ': ' + baht(l[2]) + (l[3] ? ' (' + l[3] + ')' : '')).join('\n') +
    '\n\nNext for your trip:\n' + TB_NEXT.map(x => '- ' + x[0] + ': ' + link(x[2]) + (x[3] ? ' (partner link)' : '')).join('\n') +
    '\n\nLanding in Bangkok? Save the airport Pocket Guide (no app, works offline):\n' + pgs.map(p => '- ' + p[1] + ': ' + SITE + '/' + p[0] + '-pocket?src=budget_email').join('\n') +
    '\n\nHave a question about your travel? Ask Packy: ' + SITE + '/thailand?src=budget_email#ask';
  let step = 'connect';
  try {
    step = 'traveller';
    const { t } = await sendOnce(SMTP(), { from: '"PackSmart" <hello@packsmartapp.com>', ...replyHeaders({ k: 'budget', c: 'thailand' }), to: email, subject: 'Your Thailand trip budget: ' + baht(R.total) + (cvT ? ' (about ' + cvT + ')' : ''), html, text });
    step = 'copy';
    await t.sendMail({
      from: '"Packy signups" <hello@packsmartapp.com>', to: 'hello@packsmartapp.com',
      subject: '[Packy signup] budget only | Thailand | from the budget calculator',
      text: 'Email: ' + email + '\nTrip tips (marketing consent): no (they can say yes after the email is sent)\nFrom: the Thailand trip cost calculator ("Email me my budget")' +
        '\nTrip: ' + trip + '\nTotal: ' + baht(R.total) + '\nTime (UTC): ' + new Date().toISOString() + '\n\nOnly "YES" signups may get trip tips.',
    }).catch(e => console.log(JSON.stringify({ ev: 'email_budget_copy', ok: false, code: e && e.code })));
    console.log(JSON.stringify({ ev: 'email_budget', country: 'thailand', ok: true }));
    return res.status(200).json({ ok: true });
  } catch (e) {
    const why = String((e && (e.response || e.message)) || '').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '[email]').slice(0, 200);
    console.log(JSON.stringify({ ev: 'email_budget', country: 'thailand', ok: false, step, code: e && e.code, smtp: e && e.responseCode, why }));
    return res.status(502).json({ ok: false, error: 'Sorry, the email could not be sent. Please try again later.' });
  }
}

// "Email me my budget" on the South Korea trip cost calculator /south-korea-budget (kind: 'budget', country: 'korea',
// 17 Dec 2026, B347, D58), made from the Thailand one. Only the calculator's state comes from the request (the address the page keeps); every price
// and the total are worked out again here from api/_kr_budget.js (written by tools/w221 from the same prices). The
// reader's own hotel, food and flight figures are theirs and say so. Partner links only in "Next for your trip",
// labelled. 3 an hour per address, like the Japan budget email.
const KB_SW = 'ari---newsletter---budget-kr-email---dec-2026';
const KB_NEXT = [   // [what, button, link, partner]
  ['Mobile data from the moment you land', 'See South Korea eSIMs', 'https://airalo.tpx.li/UbtGelIo', true],
  ['A place to stay in Seoul', 'Compare Seoul hotels', 'https://www.trip.com/t/bpTM4unn6U2', true],
  ['Travel medical insurance (not a visa requirement)', 'Get a travel medical insurance quote', 'https://safetywing.com/nomad-insurance?referenceID=26492686&campaign=' + KB_SW + '&utm_campaign=' + KB_SW + '&utm_source=26492686&utm_medium=Ambassador', true],
  ['Rather pay once for the whole trip?', 'Compare guided multi-day South Korea tours', 'https://www.tourradar.com/d/south-korea?utm_source=partner-traveller-1471305&utm_medium=ambassador&utm_campaign=ps-southkoreabudget-email-tours', true],
  ['Flights to South Korea', 'Compare flights', '/flights?src=budget_email', false]];
const KB_CHECKED = KB_D.checked;
async function sendBudgetKr(req, res, b, email, origin) {
  const q = String(b.q || ''), st = kbParse(q);
  if (!st) return res.status(400).json({ ok: false, error: 'Please work out your budget first.' });
  const R = kbCompute(st);
  if (!(R.total > 0)) return res.status(400).json({ ok: false, error: 'Please add something to your trip first.' });
  // the reader's "Show my total in" currency from the address, under the won, at the page's round rates
  const cvT = kbConv(st.cu, R.total), cvNote = kbRate(st.cu);
  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
  const wait = waitFor('budget-to:' + email, BUDGET_PER_EMAIL);
  if (wait) return res.status(429).json({ ok: false, error: 'You have emailed this budget to this address ' + BUDGET_PER_EMAIL + ' times in the last hour. To keep our emails out of spam folders, please try again in about ' + wait + ' minute' + (wait > 1 ? 's' : '') + '.' });
  if (limited('budget-ip:' + ip, BUDGET_PER_IP)) return res.status(429).json({ ok: false, error: 'Too many emails for now. Please try again later.' });
  if (!process.env.EMAIL_USER || !process.env.EMAIL_PASSWORD) return res.status(500).json({ ok: false, error: 'Email is not set up yet.' });
  const SITE = PREVIEW.test(origin) ? origin : LIVE;
  const open = SITE + '/south-korea-budget?' + q + '&src=budget_email';
  const baht = v => '\u20A9' + Math.round(v).toLocaleString('en-US');
  const ppl = R.ppl;
  const who = [[st.ad, 'adult', 'adults'], [st.se, 'aged 65 or over', 'aged 65 or over'], [st.te, 'teen', 'teens'], [st.ch, 'child 7 to 12', 'children 7 to 12'], [st.u, 'child under 7', 'children under 7']].filter(x => x[0]).map(x => x[0] + ' ' + (x[0] > 1 ? x[2] : x[1])).join(', ');
  const areas = KB_AREAS.filter(a => st[a[0]]).map(a => st[a[0]] + ' in ' + a[1]);
  const trip = who + ' · ' + R.n + ' night' + (R.n === 1 ? '' : 's') + (areas.length ? ' (' + areas.join(', ') + ')' : '');
  let g = '';
  const rows = R.lines.map(l => { const head = l[0] !== g ? (g = l[0], '<tr><td colspan="2" style="padding:12px 14px 4px;font-size:12px;font-weight:bold;color:#1f4e8c;text-transform:uppercase;letter-spacing:.04em;">' + esc(l[0]) + '</td></tr>') : '';
    return head + '<tr><td style="padding:6px 14px;color:#0f0f23;font-size:14px;border-top:1px solid #e3e8f0;">' + esc(l[1]) + (l[3] ? '<div style="font-size:12px;color:#8a93a6;">' + esc(l[3]) + '</div>' : '') + '</td>' +
      '<td style="padding:6px 14px;text-align:right;font-weight:bold;color:#0f0f23;font-size:14px;white-space:nowrap;border-top:1px solid #e3e8f0;vertical-align:top;">' + baht(l[2]) + '</td></tr>'; }).join('');
  const link = u => u.startsWith('/') ? SITE + u : u;
  const next = KB_NEXT.map(x => '<tr><td style="padding:12px 14px;border-top:1px solid #e3e8ec;"><div style="font-weight:bold;color:#0f0f23;">&#9744; ' + esc(x[0]) + '</div>' +
    '<a href="' + esc(link(x[2])) + '" style="color:#0a8f78;font-weight:bold;font-size:14px;">' + esc(x[1]) + '</a>' + (x[3] ? ' <span style="font-size:12px;color:#8a93a6;">(partner link)</span>' : '') +
    (/safetywing\.com/.test(x[2]) ? '<div style="margin-top:6px;font-size:13px;color:#495057;">&#127873; ' + esc(SW_REWARD) + '</div>' : '') + '</td></tr>').join('');
  const html = '<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>' +
    '<body style="margin:0;padding:0;background:#f4f1ea;font-family:Arial,Helvetica,sans-serif;"><div style="max-width:600px;margin:0 auto;padding:28px 16px;">' +
    '<p style="font-size:22px;font-weight:800;color:#0f0f23;margin:0 0 4px;">Pack<span style="color:#00C9A7;">Smart</span></p>' +
    '<h1 style="font-size:20px;color:#0f0f23;margin:14px 0 4px;">Your South Korea trip budget &#127472;&#127479;</h1>' +
    '<p style="color:#5a6378;font-size:14px;margin:0 0 14px;">' + esc(trip) + '</p>' +
    '<div style="background:#173a6a;border-radius:14px;padding:18px 16px;color:#ffffff;border-bottom:5px solid #cfe0f5;">' +
    '<div style="font-size:13px;color:#dbe6f4;">Your total</div><div style="font-size:28px;font-weight:bold;color:#cfe0f5;margin:4px 0;">' + baht(R.total) + '</div>' +
    (cvT ? '<div style="font-size:16px;font-weight:bold;color:#ffffff;margin:0 0 6px;">About ' + esc(cvT) + (ppl > 1 ? ', or ' + esc(kbConv(st.cu, R.total / ppl)) + ' a person' : '') + '</div><div style="font-size:12px;color:#dbe6f4;margin:0 0 8px;">At ' + esc(cvNote) + '.</div>' : '') +
    '<div style="font-size:13px;color:#dbe6f4;">' + (ppl > 1 ? 'About ' + baht(R.total / ppl) + ' a person. ' : '') + 'Official fees and fares: ' + baht(R.official) + '. Your own hotel, food and flight figures are as you typed them.</div></div>' +
    '<p style="text-align:center;margin:22px 0 10px;"><a href="' + esc(open) + '" style="display:inline-block;background:#E94560;color:#ffffff;text-decoration:none;font-weight:bold;font-size:16px;padding:13px 22px;border-radius:24px;">Open your budget</a></p>' +
    '<p style="text-align:center;color:#5a6378;font-size:13px;margin:0 0 22px;">Change anything there. Prices change, so check at the gate or the station.</p>' +
    '<h2 style="font-size:16px;color:#0f0f23;margin:0 0 8px;">What it adds up to</h2>' +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#ffffff;border:1px solid #dfe5ee;border-radius:14px;">' + rows +
    '<tr><td style="padding:12px 14px;font-weight:bold;color:#0f0f23;border-top:2px solid #0f0f23;">Total</td><td style="padding:12px 14px;text-align:right;font-weight:bold;color:#0f0f23;border-top:2px solid #0f0f23;">' + baht(R.total) + '</td></tr></table>' +
    '<p style="font-size:12px;color:#8a93a6;line-height:1.5;margin:8px 0 22px;">Official prices as read on ' + esc(String(KB_CHECKED)) + ', each with its source. KTX tickets, Hallasan, Busan sights and taxi meters are not priced: see the calculator&rsquo;s "Not priced yet" list.</p>' +
    '<h2 style="font-size:16px;color:#0f0f23;margin:0 0 8px;">Next for your trip</h2>' +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#ffffff;border:1px solid #d9f0ea;border-radius:14px;">' + next + '</table>' +
    askLine(SITE, 'budget_email', 'south-korea') +
    '<p style="font-size:12px;color:#8a93a6;line-height:1.5;margin-top:20px;">Partner links are marked; we may earn a commission at no cost to you. You received this because you asked for your budget on packsmartapp.com. We will not email you again unless you ask. ' +
    '<a href="' + SITE + '/privacy-policy" style="color:#8a93a6;">Privacy</a></p></div></body></html>';
  const text = 'Your South Korea trip budget\n' + trip + '\n\nYour total: ' + baht(R.total) + (ppl > 1 ? ' (about ' + baht(R.total / ppl) + ' a person)' : '') + (cvT ? '\nAbout ' + cvT + ', at ' + cvNote + '.' : '') + '\nOfficial fees and fares: ' + baht(R.official) + '\n\nOpen your budget: ' + open + '\n\n' +
    R.lines.map(l => '- ' + l[1] + ': ' + baht(l[2]) + (l[3] ? ' (' + l[3] + ')' : '')).join('\n') +
    '\n\nNext for your trip:\n' + KB_NEXT.map(x => '- ' + x[0] + ': ' + link(x[2]) + (x[3] ? ' (partner link)' : '')).join('\n') +
    '\n\nHave a question about your travel? Ask Packy: ' + SITE + '/south-korea?src=budget_email#ask';
  let step = 'connect';
  try {
    step = 'traveller';
    const { t } = await sendOnce(SMTP(), { from: '"PackSmart" <hello@packsmartapp.com>', ...replyHeaders({ k: 'budget', c: 'korea' }), to: email, subject: 'Your South Korea trip budget: ' + baht(R.total) + (cvT ? ' (about ' + cvT + ')' : ''), html, text });
    step = 'copy';
    await t.sendMail({
      from: '"Packy signups" <hello@packsmartapp.com>', to: 'hello@packsmartapp.com',
      subject: '[Packy signup] budget only | South Korea | from the budget calculator',
      text: 'Email: ' + email + '\nTrip tips (marketing consent): no (they can say yes after the email is sent)\nFrom: the South Korea trip cost calculator ("Email me my budget")' +
        '\nTrip: ' + trip + '\nTotal: ' + baht(R.total) + '\nTime (UTC): ' + new Date().toISOString() + '\n\nOnly "YES" signups may get trip tips.',
    }).catch(e => console.log(JSON.stringify({ ev: 'email_budget_copy', ok: false, code: e && e.code })));
    console.log(JSON.stringify({ ev: 'email_budget', country: 'korea', ok: true }));
    return res.status(200).json({ ok: true });
  } catch (e) {
    const why = String((e && (e.response || e.message)) || '').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '[email]').slice(0, 200);
    console.log(JSON.stringify({ ev: 'email_budget', country: 'korea', ok: false, step, code: e && e.code, smtp: e && e.responseCode, why }));
    return res.status(502).json({ ok: false, error: 'Sorry, the email could not be sent. Please try again later.' });
  }
}

// "Email me my checklist" on /blog/international-travel-checklist (kind: 'checklist', 3 Dec 2026, owner: readers may email
// themselves what they made, D58). Only the destination, the flight date and the ids of ticked items come from the
// request; every task, source and partner link comes from api/_checklist.js and this file. Limited per address like the
// budget email (3 an hour), with a wide per-IP allowance.
const CK_SW = 'ari---newsletter---checklist-email---dec-2026';
const CK_OFFERS = {   // the page's partner offers (w135 OFFERS), with the email's own campaign tags
  insurance: ['Get a travel medical insurance quote', 'https://safetywing.com/nomad-insurance?referenceID=26492686&campaign=' + CK_SW + '&utm_campaign=' + CK_SW + '&utm_source=26492686&utm_medium=Ambassador'],
  esim: ['See eSIM plans for Japan', 'https://airalo.tpo.lu/Clb3c83S'],
  transfer: ['Book a private airport transfer', 'https://tpo.lu/hPV4u7AE'],
  tours: ['See tours and tickets in Japan', 'https://www.getyourguide.com/s/?q=japan&partner_id=D7IXONS&cmp=ps-checklist-email']};
const CK_PER_EMAIL = 3, CK_PER_IP = 60;
async function sendChecklist(req, res, b, email, origin) {
  const d = String(b.d || ''), f = String(b.f || '');
  if (!CK_DESTS[d]) return res.status(400).json({ ok: false, error: 'Please pick where you are going first.' });
  const fly = /^\d{4}-\d{2}-\d{2}$/.test(f) ? new Date(f + 'T00:00:00Z') : null;
  if (f && (!fly || isNaN(fly) || fly.getUTCFullYear() < 2025 || fly.getUTCFullYear() > 2035)) return res.status(400).json({ ok: false, error: 'Please check the flight date.' });
  const ids = new Set(CK_ITEMS.map(i => i.id));
  const done = new Set((Array.isArray(b.done) ? b.done : []).slice(0, 40).map(String).filter(k => ids.has(k)));
  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
  const wait = waitFor('checklist-to:' + email, CK_PER_EMAIL);
  if (wait) { console.log(JSON.stringify({ ev: 'email_checklist_wait', wait })); return res.status(429).json({ ok: false, error: 'You have emailed this checklist to this address ' + CK_PER_EMAIL + ' times in the last hour. To keep our emails out of spam folders, please try again in about ' + wait + ' minute' + (wait > 1 ? 's' : '') + '.' }); }
  if (limited('checklist-ip:' + ip, CK_PER_IP)) return res.status(429).json({ ok: false, error: 'Too many emails for now. Please try again later.' });
  if (!process.env.EMAIL_USER || !process.env.EMAIL_PASSWORD) return res.status(500).json({ ok: false, error: 'Email is not set up yet.' });
  const SITE = PREVIEW.test(origin) ? origin : LIVE;
  const qs = '?d=' + d + (f ? '&f=' + f : '') + (done.size ? '&done=' + [...done].sort().join('.') : '');
  const open = SITE + '/blog/international-travel-checklist' + qs + '&src=checklist_email#checklist';
  const cal = f ? SITE + '/api/checklist-ics' + qs : '';
  const MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  const day = x => x.getUTCDate() + ' ' + MON[x.getUTCMonth()] + ' ' + x.getUTCFullYear();
  const when = i => {
    if (i.days === null) return 'During the trip';
    if (fly) { const x = new Date(fly); x.setUTCDate(x.getUTCDate() - i.days); return i.days ? 'By ' + day(x) : 'Before you fly'; }
    return i.days === 0 ? 'Before you fly' : i.days >= 14 ? Math.round(i.days / 7) + ' weeks before' : i.days + ' day' + (i.days > 1 ? 's' : '') + ' before';
  };
  const list = CK_ITEMS.filter(i => !i.dest || i.dest.split(' ').includes(d));
  const left = list.filter(i => !done.has(i.id)).length;
  const head = 'Your trip checklist' + ({ japan: ' for Japan', uk: ' for the UK', usa: ' for the USA' }[d] || '');
  const sub = (fly ? 'Flight on ' + day(fly) + ' · ' : '') + left + ' of ' + list.length + ' still to do';
  const link = (u, t) => '<a href="' + esc(u) + '" style="color:#0a8f78;font-weight:bold;font-size:14px;">' + esc(t) + '</a>';
  const rows = CK_SECTIONS.map(sec => {
    const its = list.filter(i => i.sec === sec); if (!its.length) return '';
    return '<tr><td style="padding:14px 14px 4px;font-size:11px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:#5a6378;">' + esc(sec) + '</td></tr>' +
      its.map(i => { const ok = done.has(i.id), o = i.p && CK_OFFERS[i.p];
        return '<tr><td style="padding:10px 14px;border-top:1px solid #e3e8ec;' + (ok ? 'color:#8a93a6;' : 'color:#0f0f23;') + '">' +
          '<div style="font-weight:bold;">' + (ok ? '&#9745; <s>' + esc(i.t) + '</s>' : '&#9744; ' + esc(i.t)) + '</div>' +
          '<div style="font-size:12px;font-weight:bold;color:' + (ok ? '#8a93a6' : '#E94560') + ';margin:2px 0 4px;">' + (ok ? 'Done' : esc(when(i))) + '</div>' +
          (ok ? '' : '<div style="font-size:14px;color:#3b4256;line-height:1.45;">' + esc(i.d) + '</div>' +
            (i.src ? '<div style="font-size:12px;color:#8a93a6;margin-top:4px;">' + esc(i.src) + '</div>' : '') +
            (o ? '<div style="margin-top:6px;">' + link(o[1], o[0]) + ' <span style="font-size:12px;color:#8a93a6;">(partner link)</span></div>' +
              (i.p === 'insurance' ? '<div style="margin-top:6px;font-size:13px;color:#495057;">&#127873; ' + esc(SW_REWARD) + '</div>' : '') : '') +
            (i.g ? '<div style="margin-top:6px;">' + link(SITE + i.g[1].replace('src=checklist', 'src=checklist_email'), i.g[0] + ' →') + '</div>' : '')) +
          '</td></tr>'; }).join('');
  }).join('');
  const html = '<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>' +
    '<body style="margin:0;padding:0;background:#f4faf8;font-family:Arial,Helvetica,sans-serif;"><div style="max-width:600px;margin:0 auto;padding:28px 16px;">' +
    '<p style="font-size:22px;font-weight:800;color:#0f0f23;margin:0 0 4px;">Pack<span style="color:#00C9A7;">Smart</span></p>' +
    '<h1 style="font-size:20px;color:#0f0f23;margin:14px 0 4px;">' + esc(head) + ' &#9989;</h1>' +
    '<p style="color:#5a6378;font-size:14px;margin:0 0 14px;">' + esc(sub) + '</p>' +
    '<p style="text-align:center;margin:18px 0 8px;"><a href="' + esc(open) + '" style="display:inline-block;background:#E94560;color:#ffffff;text-decoration:none;font-weight:bold;font-size:16px;padding:13px 22px;border-radius:24px;">Open my checklist</a></p>' +
    '<p style="text-align:center;color:#5a6378;font-size:13px;margin:0 0 ' + (cal ? '8' : '22') + 'px;">Tick things off as you go; your ticks are kept on that phone or computer.</p>' +
    (cal ? '<p style="text-align:center;margin:0 0 22px;">' + link(cal, '📅 Add the dates to my calendar') + '</p>' : '') +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#ffffff;border:1px solid #d9f0ea;border-radius:14px;">' + rows + '</table>' +
    (d === 'japan' ? askLine(SITE, 'checklist_email') : '') +
    '<p style="font-size:12px;color:#8a93a6;line-height:1.5;margin-top:20px;">Rules change: check the official pages named above before you go. Partner links are marked; we may earn a commission at no cost to you. You received this because you asked for your checklist on packsmartapp.com. We will not email you again unless you ask. ' +
    '<a href="' + SITE + '/privacy-policy" style="color:#8a93a6;">Privacy</a></p></div></body></html>';
  const text = head + '\n' + sub + '\n\nOpen my checklist: ' + open + (cal ? '\nAdd the dates to my calendar: ' + cal : '') + '\n\n' +
    CK_SECTIONS.map(sec => { const its = list.filter(i => i.sec === sec); return its.length ? sec.toUpperCase() + '\n' + its.map(i => (done.has(i.id) ? '[x] ' : '[ ] ') + i.t + ' (' + (done.has(i.id) ? 'done' : when(i)) + ')' +
      (done.has(i.id) ? '' : '\n    ' + i.d + (i.src ? '\n    ' + i.src : '') + (i.p && CK_OFFERS[i.p] ? '\n    ' + CK_OFFERS[i.p][0] + ' (partner link): ' + CK_OFFERS[i.p][1] : '') + (i.g ? '\n    ' + i.g[0] + ': ' + SITE + i.g[1].replace('src=checklist', 'src=checklist_email') : ''))).join('\n') + '\n' : ''; }).filter(Boolean).join('\n') +
    '\nRules change: check the official pages named above before you go.';
  let step = 'connect';
  try {
    step = 'traveller';
    const { t } = await sendOnce(SMTP(), { from: '"PackSmart" <hello@packsmartapp.com>', ...replyHeaders({ k: 'checklist', d }), to: email, subject: head + (fly ? ' (flight ' + day(fly) + ')' : ''), html, text });
    step = 'copy';
    await t.sendMail({
      from: '"Packy signups" <hello@packsmartapp.com>', to: 'hello@packsmartapp.com',
      subject: '[Packy signup] checklist only | ' + CK_DESTS[d] + ' | from the travel checklist',
      text: 'Email: ' + email + '\nTrip tips (marketing consent): no (they can say yes after the email is sent)\nFrom: the travel checklist ("Email me my checklist")' +
        '\nDestination: ' + CK_DESTS[d] + '\nFlight: ' + (f || 'not given') + '\nDone: ' + done.size + ' of ' + list.length + '\nTime (UTC): ' + new Date().toISOString() + '\n\nOnly "YES" signups may get trip tips.',
    }).catch(e => console.log(JSON.stringify({ ev: 'email_checklist_copy', ok: false, code: e && e.code })));
    console.log(JSON.stringify({ ev: 'email_checklist', d, date: !!f, done: done.size, ok: true }));
    return res.status(200).json({ ok: true });
  } catch (e) {
    const why = String((e && (e.response || e.message)) || '').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '[email]').slice(0, 200);
    console.log(JSON.stringify({ ev: 'email_checklist', d, ok: false, step, code: e && e.code, smtp: e && e.responseCode, why }));
    return res.status(502).json({ ok: false, error: 'Sorry, the email could not be sent. Please try again later.' });
  }
}

// "Email me my list" on /blog/winter-travel-packing-list (kind: 'winter', 4 Dec 2026, owner: readers may email themselves
// what they made, D58). Only the three answers and the ids of ticked items come from the request; every item and partner
// link comes from api/_winter.js and this file. Limited per address like the checklist email (3 an hour). No trip-tips
// question: the list is not about one destination.
const WL_SW = 'ari---newsletter---winter-list-email---dec-2026';
const WL_OFFERS = {   // the page's partner offers (w136 OFFERS), with the email's own campaign tags
  esim: ['See eSIM plans', 'https://airalo.tpo.lu/LOclxKpq'],
  tours: ['Browse snow tours and day trips', 'https://www.getyourguide.com/s/?q=snow%20day%20trip&partner_id=D7IXONS&cmp=ps-winter-list-email'],
  insurance: ['Get a travel medical insurance quote', 'https://safetywing.com/nomad-insurance?referenceID=26492686&campaign=' + WL_SW + '&utm_campaign=' + WL_SW + '&utm_source=26492686&utm_medium=Ambassador']};
async function sendWinter(req, res, b, email, origin) {
  const c = Number(b.c), n = Number(b.n), sn = Number(b.s);
  if (![1, 2, 3, 4].includes(c) || ![0, 1, 2].includes(n) || ![0, 1].includes(sn)) return res.status(400).json({ ok: false, error: 'Please answer the three questions first.' });
  const jp = WL_JAPAN.find(j => j.k === String(b.jp || '')) || null;
  const ids = new Set(WL_ITEMS.map(i => i.id));
  const done = new Set((Array.isArray(b.done) ? b.done : []).slice(0, 40).map(String).filter(k => ids.has(k)));
  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
  const wait = waitFor('winter-to:' + email, CK_PER_EMAIL);
  if (wait) { console.log(JSON.stringify({ ev: 'email_winter_wait', wait })); return res.status(429).json({ ok: false, error: 'You have emailed this list to this address ' + CK_PER_EMAIL + ' times in the last hour. To keep our emails out of spam folders, please try again in about ' + wait + ' minute' + (wait > 1 ? 's' : '') + '.' }); }
  if (limited('winter-ip:' + ip, CK_PER_IP)) return res.status(429).json({ ok: false, error: 'Too many emails for now. Please try again later.' });
  if (!process.env.EMAIL_USER || !process.env.EMAIL_PASSWORD) return res.status(500).json({ ok: false, error: 'Email is not set up yet.' });
  const SITE = PREVIEW.test(origin) ? origin : LIVE;
  const open = SITE + '/blog/winter-travel-packing-list?c=' + c + '&n=' + n + '&s=' + sn + (done.size ? '&done=' + [...done].sort().join('.') : '') + '&src=winter_email#winter-travel-packing-checklist';
  const list = WL_ITEMS.filter(i => c >= i.lo && c <= i.hi && (!i.snow || sn === 1));
  const qty = i => i.q ? ' × ' + i.q[n] : '';
  const left = list.filter(i => !done.has(i.id)).length;
  const head = 'Your winter packing list' + (jp ? ' for ' + jp.name : '');
  const sub = WL_BANDS[c - 1][0] + ' (' + WL_BANDS[c - 1][1] + ') · ' + WL_NIGHTS[n].toLowerCase() + ' · ' + (sn ? 'snow or ice' : 'no snow') + ' · ' + left + ' of ' + list.length + ' still to pack';
  const link = (u, t) => '<a href="' + esc(u) + '" style="color:#0a8f78;font-weight:bold;font-size:14px;">' + esc(t) + '</a>';
  const rows = WL_SECTIONS.map(sec => {
    const its = list.filter(i => i.sec === sec); if (!its.length) return '';
    return '<tr><td style="padding:14px 14px 4px;font-size:11px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:#5a6378;">' + esc(sec) + '</td></tr>' +
      its.map(i => { const ok = done.has(i.id), o = i.p && WL_OFFERS[i.p];
        return '<tr><td style="padding:10px 14px;border-top:1px solid #e3e8ec;' + (ok ? 'color:#8a93a6;' : 'color:#0f0f23;') + '">' +
          '<div style="font-weight:bold;">' + (ok ? '&#9745; <s>' + esc(i.t + qty(i)) + '</s>' : '&#9744; ' + esc(i.t) + (i.q ? ' <span style="color:#0a8f78;">' + esc(qty(i)) + '</span>' : '')) + '</div>' +
          (ok || !i.d ? '' : '<div style="font-size:14px;color:#3b4256;line-height:1.45;margin-top:2px;">' + esc(i.d) + '</div>') +
          (!ok && o ? '<div style="margin-top:6px;">' + link(o[1], o[0]) + ' <span style="font-size:12px;color:#8a93a6;">(partner link)</span></div>' +
            (i.p === 'insurance' ? '<div style="margin-top:6px;font-size:13px;color:#495057;">&#127873; ' + esc(SW_REWARD) + '</div>' : '') : '') +
          '</td></tr>'; }).join('');
  }).join('');
  const html = '<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>' +
    '<body style="margin:0;padding:0;background:#f4faf8;font-family:Arial,Helvetica,sans-serif;"><div style="max-width:600px;margin:0 auto;padding:28px 16px;">' +
    '<p style="font-size:22px;font-weight:800;color:#0f0f23;margin:0 0 4px;">Pack<span style="color:#00C9A7;">Smart</span></p>' +
    '<h1 style="font-size:20px;color:#0f0f23;margin:14px 0 4px;">' + esc(head) + ' &#10052;&#65039;</h1>' +
    '<p style="color:#5a6378;font-size:14px;margin:0 0 6px;">' + esc(sub) + '</p>' +
    (jp ? '<p style="color:#8a93a6;font-size:12px;margin:0 0 14px;">' + esc(jp.note) + '</p>' : '') +
    '<p style="text-align:center;margin:18px 0 8px;"><a href="' + esc(open) + '" style="display:inline-block;background:#E94560;color:#ffffff;text-decoration:none;font-weight:bold;font-size:16px;padding:13px 22px;border-radius:24px;">Open my list</a></p>' +
    '<p style="text-align:center;color:#5a6378;font-size:13px;margin:0 0 22px;">Tick things off as you pack; your ticks are kept on that phone or computer.</p>' +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#ffffff;border:1px solid #d9f0ea;border-radius:14px;">' + rows + '</table>' +
    '<p style="font-size:12px;color:#8a93a6;line-height:1.5;margin-top:20px;">Partner links are marked; we may earn a commission at no cost to you. You received this because you asked for your winter packing list on packsmartapp.com. We will not email you again unless you ask. ' +
    '<a href="' + SITE + '/privacy-policy" style="color:#8a93a6;">Privacy</a></p></div></body></html>';
  const text = head + '\n' + sub + (jp ? '\n' + jp.note : '') + '\n\nOpen my list: ' + open + '\n\n' +
    WL_SECTIONS.map(sec => { const its = list.filter(i => i.sec === sec); return its.length ? sec.toUpperCase() + '\n' + its.map(i => (done.has(i.id) ? '[x] ' : '[ ] ') + i.t + qty(i) +
      (done.has(i.id) ? '' : (i.d ? '\n    ' + i.d : '') + (i.p && WL_OFFERS[i.p] ? '\n    ' + WL_OFFERS[i.p][0] + ' (partner link): ' + WL_OFFERS[i.p][1] : ''))).join('\n') + '\n' : ''; }).filter(Boolean).join('\n');
  let step = 'connect';
  try {
    step = 'traveller';
    const { t } = await sendOnce(SMTP(), { from: '"PackSmart" <hello@packsmartapp.com>', ...replyHeaders({ k: 'winter' }), to: email, subject: head, html, text });
    step = 'copy';
    await t.sendMail({
      from: '"Packy signups" <hello@packsmartapp.com>', to: 'hello@packsmartapp.com',
      subject: '[Packy signup] winter list only | from the winter packing list',
      text: 'Email: ' + email + '\nTrip tips (marketing consent): no (the winter list does not ask)\nFrom: the winter packing list ("Email me my list")' +
        '\nAnswers: ' + sub + (jp ? '\nJapan button: ' + jp.name : '') + '\nTime (UTC): ' + new Date().toISOString() + '\n\nOnly "YES" signups may get trip tips.',
    }).catch(e => console.log(JSON.stringify({ ev: 'email_winter_copy', ok: false, code: e && e.code })));
    console.log(JSON.stringify({ ev: 'email_winter', c, n, s: sn, jp: jp ? jp.k : '', done: done.size, ok: true }));
    return res.status(200).json({ ok: true });
  } catch (e) {
    const why = String((e && (e.response || e.message)) || '').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '[email]').slice(0, 200);
    console.log(JSON.stringify({ ev: 'email_winter', ok: false, step, code: e && e.code, smtp: e && e.responseCode, why }));
    return res.status(502).json({ ok: false, error: 'Sorry, the email could not be sent. Please try again later.' });
  }
}

// "Email me my list" on the tick-off packing lists (tools/tick_list.py, D58): the road trip list (kind 'roadtrip',
// 15 Dec 2026, B300), the cruise list (kind 'cruise', 15 Dec 2026, B301) and the family list (kind 'family', 18 Dec 2026,
// B387; several sections share one add-on key, one per age group). Only the ids of ticked items and the
// add-on keys come from the request; every item comes from the list's module. 3 an hour per address, no partner links,
// no trip-tips question.
const TICK_LISTS = {
  roadtrip: { kind: 'roadtrip', sections: RT_SECTIONS, path: '/blog/road-trip-packing-checklist', name: 'road trip packing list', emoji: '&#128663;', add: { kids: 'the kids list', winter: 'the winter add-ons' } },
  cruise: { kind: 'cruise', sections: CR_SECTIONS, path: '/blog/ship-cruise-travel-tips', name: 'cruise packing list', emoji: '&#128674;', add: { ferry: 'the ferry list' } },
  family: { kind: 'family', sections: FA_SECTIONS, path: '/blog/family-summer-vacation-packing-list', name: 'family packing list', emoji: '&#128106;', add: { baby: 'babies', kids: 'kids 3-8', teens: 'tweens and teens' } },
};
async function sendTickList(req, res, b, email, origin, L) {
  const SECS = L.sections, K = L.kind;
  const optKeys = new Set(SECS.filter(x => x.opt).map(x => x.k));
  const opt = new Set((Array.isArray(b.opt) ? b.opt : []).slice(0, 5).map(String).filter(k => optKeys.has(k)));
  const secs = SECS.filter(x => !x.opt || opt.has(x.k));
  const ids = new Set(secs.flatMap(x => x.items.map(i => i[0])));
  const done = new Set((Array.isArray(b.done) ? b.done : []).slice(0, 150).map(String).filter(k => ids.has(k)));
  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
  const wait = waitFor(K + '-to:' + email, CK_PER_EMAIL);
  if (wait) { console.log(JSON.stringify({ ev: 'email_' + K + '_wait', wait })); return res.status(429).json({ ok: false, error: 'You have emailed this list to this address ' + CK_PER_EMAIL + ' times in the last hour. To keep our emails out of spam folders, please try again in about ' + wait + ' minute' + (wait > 1 ? 's' : '') + '.' }); }
  if (limited(K + '-ip:' + ip, CK_PER_IP)) return res.status(429).json({ ok: false, error: 'Too many emails for now. Please try again later.' });
  if (!process.env.EMAIL_USER || !process.env.EMAIL_PASSWORD) return res.status(500).json({ ok: false, error: 'Email is not set up yet.' });
  const SITE = PREVIEW.test(origin) ? origin : LIVE;
  const open = SITE + L.path + '?' + (done.size ? 'done=' + [...done].sort().join('.') + '&' : '') + 'opt=' + [...opt].sort().join('.') + '&src=' + K + '_email#keep';
  const total = ids.size, left = total - done.size;
  const head = 'Your ' + L.name;
  const sub = left + ' of ' + total + ' still to pack' + (opt.size ? ' (with ' + [...new Set(secs.filter(x => x.opt).map(x => x.k))].map(k => L.add[k] || k).join(' and ') + ')' : '');
  const rows = secs.map(sec => '<tr><td style="padding:14px 14px 4px;font-size:11px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:#5a6378;">' + esc(sec.h) + '</td></tr>' +
    sec.items.map(([k, t]) => { const ok = done.has(k); return '<tr><td style="padding:9px 14px;border-top:1px solid #e3e8ec;' + (ok ? 'color:#8a93a6;' : 'color:#0f0f23;') + '">' + (ok ? '&#9745; <s>' + esc(t) + '</s>' : '&#9744; ' + esc(t)) + '</td></tr>'; }).join('')).join('');
  const html = '<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>' +
    '<body style="margin:0;padding:0;background:#f4faf8;font-family:Arial,Helvetica,sans-serif;"><div style="max-width:600px;margin:0 auto;padding:28px 16px;">' +
    '<p style="font-size:22px;font-weight:800;color:#0f0f23;margin:0 0 4px;">Pack<span style="color:#00C9A7;">Smart</span></p>' +
    '<h1 style="font-size:20px;color:#0f0f23;margin:14px 0 4px;">' + esc(head) + ' ' + L.emoji + '</h1>' +
    '<p style="color:#5a6378;font-size:14px;margin:0 0 6px;">' + esc(sub) + '</p>' +
    '<p style="text-align:center;margin:18px 0 8px;"><a href="' + esc(open) + '" style="display:inline-block;background:#E94560;color:#ffffff;text-decoration:none;font-weight:bold;font-size:16px;padding:13px 22px;border-radius:24px;">Open my list</a></p>' +
    '<p style="text-align:center;color:#5a6378;font-size:13px;margin:0 0 22px;">Tick things off as you pack; your ticks are kept on that phone or computer.</p>' +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#ffffff;border:1px solid #d9f0ea;border-radius:14px;">' + rows + '</table>' +
    '<p style="font-size:12px;color:#8a93a6;line-height:1.5;margin-top:20px;">You received this because you asked for your ' + L.name + ' on packsmartapp.com. We will not email you again unless you ask. ' +
    '<a href="' + SITE + '/privacy-policy" style="color:#8a93a6;">Privacy</a></p></div></body></html>';
  const text = head + '\n' + sub + '\n\nOpen my list: ' + open + '\n\n' +
    secs.map(sec => sec.h.toUpperCase() + '\n' + sec.items.map(([k, t]) => (done.has(k) ? '[x] ' : '[ ] ') + t).join('\n')).join('\n\n');
  let step = 'connect';
  try {
    step = 'traveller';
    const { t } = await sendOnce(SMTP(), { from: '"PackSmart" <hello@packsmartapp.com>', ...replyHeaders({ k: K }), to: email, subject: head, html, text });
    step = 'copy';
    await t.sendMail({
      from: '"Packy signups" <hello@packsmartapp.com>', to: 'hello@packsmartapp.com',
      subject: '[Packy signup] ' + L.name + ' only | from the ' + L.name,
      text: 'Email: ' + email + '\nTrip tips (marketing consent): no (the ' + L.name + ' does not ask)\nFrom: the ' + L.name + ' ("Email me my list")' +
        '\nAdd-ons: ' + ([...opt].join(', ') || '-') + '\n' + sub + '\nTime (UTC): ' + new Date().toISOString() + '\n\nOnly "YES" signups may get trip tips.',
    }).catch(e => console.log(JSON.stringify({ ev: 'email_' + K + '_copy', ok: false, code: e && e.code })));
    console.log(JSON.stringify({ ev: 'email_' + K, opt: [...opt].join('.'), done: done.size, ok: true }));
    return res.status(200).json({ ok: true });
  } catch (e) {
    const why = String((e && (e.response || e.message)) || '').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '[email]').slice(0, 200);
    console.log(JSON.stringify({ ev: 'email_' + K, ok: false, step, code: e && e.code, smtp: e && e.responseCode, why }));
    return res.status(502).json({ ok: false, error: 'Sorry, the email could not be sent. Please try again later.' });
  }
}

// "Email me my list" on /blog/carry-on-packing-list (kind: 'carryon', 14 Dec 2026, B299, D58). Only the airline key and the
// ids of ticked items come from the request; every item and airline fact comes from api/_carryon.js. Limited per address
// like the checklist and winter emails (3 an hour). No partner links, no trip-tips question.
const coDims = d => d.join(' × ') + ' cm';
const coBag = b => [b.cm ? coDims(b.cm) : '', b.lin ? 'up to ' + b.lin + ' cm in total (length + width + height)' : '', b.kg ? b.kg + ' kg' : (b.kg === 0 ? 'no weight limit stated' : '')].filter(Boolean).join(', ');
async function sendCarryOn(req, res, b, email, origin) {
  const air = CO_AIR.find(a => a.k === String(b.air || '')) || null;
  const ids = new Set(CO_SECTIONS.flatMap(x => x.items.map(i => i[0])));
  const done = new Set((Array.isArray(b.done) ? b.done : []).slice(0, 60).map(String).filter(k => ids.has(k)));
  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
  const wait = waitFor('carryon-to:' + email, CK_PER_EMAIL);
  if (wait) { console.log(JSON.stringify({ ev: 'email_carryon_wait', wait })); return res.status(429).json({ ok: false, error: 'You have emailed this list to this address ' + CK_PER_EMAIL + ' times in the last hour. To keep our emails out of spam folders, please try again in about ' + wait + ' minute' + (wait > 1 ? 's' : '') + '.' }); }
  if (limited('carryon-ip:' + ip, CK_PER_IP)) return res.status(429).json({ ok: false, error: 'Too many emails for now. Please try again later.' });
  if (!process.env.EMAIL_USER || !process.env.EMAIL_PASSWORD) return res.status(500).json({ ok: false, error: 'Email is not set up yet.' });
  const SITE = PREVIEW.test(origin) ? origin : LIVE;
  const open = SITE + '/blog/carry-on-packing-list?' + (air ? 'air=' + air.k + '&' : '') + (done.size ? 'done=' + [...done].sort().join('.') + '&' : '') + 'src=carryon_email#airline';
  const total = ids.size, left = total - done.size;
  const head = 'Your carry-on packing list' + (air ? ' for ' + air.name.replace(/ \(.*\)$/, '') : '');
  const sub = left + ' of ' + total + ' still to pack';
  const airHtml = air ? '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#ffffff;border:1px solid #d9f0ea;border-radius:14px;margin:0 0 18px;"><tr><td style="padding:14px;">' +
    '<div style="font-weight:bold;color:#0f0f23;font-size:16px;margin-bottom:6px;">' + esc(air.name) + '</div>' +
    '<div style="font-size:14px;color:#0f0f23;"><b>Cabin bag:</b> ' + esc(coBag(air.bag)) + '</div>' + (air.bag.note ? '<div style="font-size:13px;color:#5a6378;margin:2px 0 6px;">' + esc(air.bag.note) + '</div>' : '') +
    '<div style="font-size:14px;color:#0f0f23;"><b>Personal item:</b> ' + esc(air.item.none || coBag(air.item) || 'allowed') + '</div>' + (air.item.note ? '<div style="font-size:13px;color:#5a6378;margin-top:2px;">' + esc(air.item.note) + '</div>' : '') +
    (air.fare ? '<div style="font-size:13px;color:#3b4256;margin-top:8px;">' + esc(air.fare) + '</div>' : '') +
    '<div style="font-size:12px;color:#8a93a6;margin-top:8px;">From ' + esc(air.src) + ', read ' + esc(air.checked) + '. Airlines change these rules: check your booking before you fly.</div></td></tr></table>' : '';
  const rows = CO_SECTIONS.map(sec => '<tr><td style="padding:14px 14px 4px;font-size:11px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:#5a6378;">' + esc(sec.h) + '</td></tr>' +
    sec.items.map(([k, t]) => { const ok = done.has(k); return '<tr><td style="padding:9px 14px;border-top:1px solid #e3e8ec;' + (ok ? 'color:#8a93a6;' : 'color:#0f0f23;') + '">' + (ok ? '&#9745; <s>' + esc(t) + '</s>' : '&#9744; ' + esc(t)) + '</td></tr>'; }).join('')).join('');
  const html = '<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>' +
    '<body style="margin:0;padding:0;background:#f4faf8;font-family:Arial,Helvetica,sans-serif;"><div style="max-width:600px;margin:0 auto;padding:28px 16px;">' +
    '<p style="font-size:22px;font-weight:800;color:#0f0f23;margin:0 0 4px;">Pack<span style="color:#00C9A7;">Smart</span></p>' +
    '<h1 style="font-size:20px;color:#0f0f23;margin:14px 0 4px;">' + esc(head) + ' &#129523;</h1>' +
    '<p style="color:#5a6378;font-size:14px;margin:0 0 6px;">' + esc(sub) + '</p>' +
    '<p style="text-align:center;margin:18px 0 8px;"><a href="' + esc(open) + '" style="display:inline-block;background:#E94560;color:#ffffff;text-decoration:none;font-weight:bold;font-size:16px;padding:13px 22px;border-radius:24px;">Open my list</a></p>' +
    '<p style="text-align:center;color:#5a6378;font-size:13px;margin:0 0 22px;">Tick things off as you pack; your ticks are kept on that phone or computer.</p>' + airHtml +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#ffffff;border:1px solid #d9f0ea;border-radius:14px;">' + rows + '</table>' +
    '<p style="font-size:12px;color:#8a93a6;line-height:1.5;margin-top:20px;">You received this because you asked for your carry-on packing list on packsmartapp.com. We will not email you again unless you ask. ' +
    '<a href="' + SITE + '/privacy-policy" style="color:#8a93a6;">Privacy</a></p></div></body></html>';
  const text = head + '\n' + sub + '\n\nOpen my list: ' + open + '\n' +
    (air ? '\n' + air.name + '\nCabin bag: ' + coBag(air.bag) + (air.bag.note ? '\n  ' + air.bag.note : '') + '\nPersonal item: ' + (air.item.none || coBag(air.item) || 'allowed') + (air.item.note ? '\n  ' + air.item.note : '') + (air.fare ? '\n' + air.fare : '') + '\nFrom ' + air.src + ', read ' + air.checked + '. Check your booking before you fly.\n' : '') +
    '\n' + CO_SECTIONS.map(sec => sec.h.toUpperCase() + '\n' + sec.items.map(([k, t]) => (done.has(k) ? '[x] ' : '[ ] ') + t).join('\n')).join('\n\n');
  let step = 'connect';
  try {
    step = 'traveller';
    const { t } = await sendOnce(SMTP(), { from: '"PackSmart" <hello@packsmartapp.com>', ...replyHeaders({ k: 'carryon' }), to: email, subject: head, html, text });
    step = 'copy';
    await t.sendMail({
      from: '"Packy signups" <hello@packsmartapp.com>', to: 'hello@packsmartapp.com',
      subject: '[Packy signup] carry-on list only | from the carry-on packing list',
      text: 'Email: ' + email + '\nTrip tips (marketing consent): no (the carry-on list does not ask)\nFrom: the carry-on packing list ("Email me my list")' +
        '\nAirline: ' + (air ? air.name : '-') + '\n' + sub + '\nTime (UTC): ' + new Date().toISOString() + '\n\nOnly "YES" signups may get trip tips.',
    }).catch(e => console.log(JSON.stringify({ ev: 'email_carryon_copy', ok: false, code: e && e.code })));
    console.log(JSON.stringify({ ev: 'email_carryon', air: air ? air.k : '', done: done.size, ok: true }));
    return res.status(200).json({ ok: true });
  } catch (e) {
    const why = String((e && (e.response || e.message)) || '').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '[email]').slice(0, 200);
    console.log(JSON.stringify({ ev: 'email_carryon', ok: false, step, code: e && e.code, smtp: e && e.responseCode, why }));
    return res.status(502).json({ ok: false, error: 'Sorry, the email could not be sent. Please try again later.' });
  }
}

// "Email me the bloom table" on the cherry blossom article (kind: 'sakura', 11 Dec 2026, B178, D58). Only the reader's
// tracker dates (?sk=) come from the request, checked against a fixed pattern; every fact comes from api/_sakura_mail.js,
// which w176 checks against the page. The partner step is separate and labelled. 3 an hour per address.
// The 2027 forecast is a separate yes (update, from 'sakura'): it adds the reader to the trip-tips list, tagged sakura.
const SK_SW = 'ari---newsletter---sakura-email---dec-2026';
const SK_AR = slug => 'https://tours.arigatojapan.co.jp/tour/' + slug + '?rfsn=9424402.1c37c6&subid=sakura-email';
const SK_NEXT = [   // [what, why, button, link]
  ['Cherry blossom tours with a local guide', 'Spring 2027 hanami walks in Tokyo (Yanaka by day, Nakameguro in the evening), Kyoto and Osaka.', 'See the cherry blossom tours', SK_AR('yanaka-hanami'),
    [['Nakameguro evening, Tokyo', SK_AR('nakameguro-evening-hanami')], ['Demachiyanagi, Kyoto', SK_AR('kyoto-evening-hanami')], ['Daytime, Osaka', SK_AR('osaka-cherry-blossom-daytime')]]],
  ['Mobile data from the moment you land', 'An eSIM is set up on your phone before you fly.', 'See eSIM plans for Japan', 'https://airalo.tpo.lu/Clb3c83S'],
  ['Travel medical insurance', 'JNTO: "It is strongly recommended that all travelers to Japan get travel insurance."', 'Get a travel medical insurance quote', 'https://safetywing.com/nomad-insurance?referenceID=26492686&campaign=' + SK_SW + '&utm_campaign=' + SK_SW + '&utm_source=26492686&utm_medium=Ambassador']];
async function sendSakura(req, res, b, email, origin) {
  const you = skDates(b.sk);
  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
  const wait = waitFor('sakura-to:' + email, CK_PER_EMAIL);
  if (wait) { console.log(JSON.stringify({ ev: 'email_sakura_wait', wait })); return res.status(429).json({ ok: false, error: 'You have emailed the bloom table to this address ' + CK_PER_EMAIL + ' times in the last hour. To keep our emails out of spam folders, please try again in about ' + wait + ' minute' + (wait > 1 ? 's' : '') + '.' }); }
  if (limited('sakura-ip:' + ip, CK_PER_IP)) return res.status(429).json({ ok: false, error: 'Too many emails for now. Please try again later.' });
  if (!process.env.EMAIL_USER || !process.env.EMAIL_PASSWORD) return res.status(500).json({ ok: false, error: 'Email is not set up yet.' });
  const SITE = PREVIEW.test(origin) ? origin : LIVE;
  const open = SITE + '/blog/japan-cherry-blossoms-2027?src=sakura_email' + (you ? '&sk=' + you.a + '_' + you.b : '') + '#when';
  const head = 'Your cherry blossom dates for Japan, spring 2027';
  const youLine = !you ? '' : you.hit.length ? 'On ' + you.when + ', the blossoms usually bloom in ' + (you.hit.length < 2 ? you.hit[0] : you.hit.slice(0, -1).join(', ') + ' and ' + you.hit[you.hit.length - 1]) + '.'
    : 'On ' + you.when + ', none of the 12 cities in our tracker is usually in bloom: see the table for the nearest dates.';
  const th = 'padding:8px 6px;font-size:11px;color:#ffffff;background:#00C9A7;text-align:left;', td = 'padding:7px 6px;border-top:1px solid #e3e8ec;font-size:14px;color:#0f0f23;';
  const table = '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#ffffff;border:1px solid #d9f0ea;border-radius:10px;border-collapse:separate;overflow:hidden;">' +
    '<tr><td style="' + th + '">City</td><td style="' + th + '">First bloom<br>(average)</td><td style="' + th + '">Full bloom<br>(average)</td><td style="' + th + '">First bloom 2026</td><td style="' + th + '">Full bloom 2026</td></tr>' +
    SK_ROWS.map(r => '<tr><td style="' + td + 'font-weight:bold;">' + esc(r[0]) + '</td>' + r.slice(1).map((c, i) => '<td style="' + td + (i > 1 ? 'color:#5a6378;' : '') + '">' + esc(c) + '</td>').join('') + '</tr>').join('') + '</table>';
  const bullets = list => '<ul style="padding-left:18px;margin:8px 0 0;">' + list.map(x => '<li style="margin:0 0 8px;font-size:14px;line-height:1.5;color:#3b4256;"><b style="color:#0f0f23;">' + esc(x[0]) + '</b> ' + esc(x[1]) + '</li>').join('') + '</ul>';
  const h2 = t => '<h2 style="font-size:17px;color:#0f0f23;margin:26px 0 4px;">' + esc(t) + '</h2>';
  const NX = SK_NEXT.filter(x => !(/arigatojapan/.test(x[3]) && new Date() > new Date('2027-04-20T00:00:00Z')));   // the hanami tours stop selling (w120)
  const next = NX.map(x => '<tr><td style="padding:12px 14px;border-top:1px solid #e3e8ec;"><div style="font-weight:bold;color:#0f0f23;">' + esc(x[0]) + '</div>' +
    '<div style="font-size:14px;color:#3b4256;line-height:1.45;margin:2px 0 6px;">' + esc(x[1]) + '</div>' +
    '<a href="' + esc(x[3]) + '" style="color:#0a8f78;font-weight:bold;font-size:14px;">' + esc(x[2]) + '</a> <span style="font-size:12px;color:#8a93a6;">(partner link)</span>' +
    (x[4] ? '<div style="font-size:13px;margin-top:6px;">' + x[4].map(t => '<a href="' + esc(t[1]) + '" style="color:#0a8f78;">' + esc(t[0]) + '</a>').join(' · ') + '</div>' : '') +
    (/safetywing\.com/.test(x[3]) ? '<div style="margin-top:6px;font-size:13px;color:#495057;">&#127873; ' + esc(SW_REWARD) + '</div>' : '') + '</td></tr>').join('');
  const html = '<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>' +
    '<body style="margin:0;padding:0;background:#fdf5f7;font-family:Arial,Helvetica,sans-serif;"><div style="max-width:600px;margin:0 auto;padding:28px 16px;">' +
    '<p style="font-size:22px;font-weight:800;color:#0f0f23;margin:0 0 4px;">Pack<span style="color:#00C9A7;">Smart</span></p>' +
    '<h1 style="font-size:20px;color:#0f0f23;margin:14px 0 4px;">' + esc(head) + ' &#127800;</h1>' +
    '<p style="color:#5a6378;font-size:14px;margin:0 0 6px;">The usual bloom dates in 14 cities, last year&rsquo;s, and what to book early. From the Japan Meteorological Agency (JMA) and JNTO, checked ' + esc(SK_CHECKED) + '.</p>' +
    (youLine ? '<p style="background:#ffffff;border-left:4px solid #E94560;padding:10px 12px;font-size:15px;color:#0f0f23;margin:14px 0 0;"><b>' + esc(youLine) + '</b> Usual dates: every year moves.</p>' : '') +
    '<p style="text-align:center;margin:18px 0 8px;"><a href="' + esc(open) + '" style="display:inline-block;background:#E94560;color:#ffffff;text-decoration:none;font-weight:bold;font-size:16px;padding:13px 22px;border-radius:24px;">Open the bloom tracker</a></p>' +
    '<p style="text-align:center;color:#5a6378;font-size:13px;margin:0 0 18px;">Pick your dates there to see where they usually bloom; JMA&rsquo;s 2027 dates appear as it reports them.</p>' +
    h2('When they bloom: 14 cities') + '<p style="font-size:13px;color:#5a6378;margin:0 0 8px;">JMA&rsquo;s averages for 1991 to 2020, and the dates it recorded in 2026.</p>' + table + bullets(SK_MEANS) +
    h2('Plan for it') + bullets(SK_PLAN) +
    h2('The 2027 forecast') + bullets(SK_FORECAST) +
    h2('Before you book') + '<p style="font-size:14px;line-height:1.5;color:#3b4256;margin:6px 0 0;"><b style="color:#0f0f23;">Do you need a visa?</b> It depends on your passport. <a href="' + SITE + '/blog/do-i-need-a-visa-for-japan?src=sakura_email" style="color:#0a8f78;font-weight:bold;">Check yours in 10 seconds</a>.</p>' +
    '<p style="font-size:14px;line-height:1.5;color:#3b4256;margin:8px 0 0;"><b style="color:#0f0f23;">Airports and stations, offline:</b> our Pocket Guides keep exits, trains, ATMs and help on your phone. No app, works offline. <a href="' + SITE + '/pocket-guides?src=sakura_email" style="color:#0a8f78;font-weight:bold;">See the Pocket Guides</a>.</p>' +
    h2('Next for your trip') + '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#ffffff;border:1px solid #d9f0ea;border-radius:14px;">' + next + '</table>' +
    '<p style="font-size:12px;color:#8a93a6;line-height:1.5;margin-top:20px;">Partner links are marked; we may earn a commission at no cost to you. You received this because you asked for the bloom table on packsmartapp.com. We will not email you again unless you ask. ' +
    '<a href="' + SITE + '/privacy-policy" style="color:#8a93a6;">Privacy</a></p></div></body></html>';
  const tl = list => list.map(x => '- ' + x[0] + ' ' + x[1]).join('\n');
  const text = head + '\nFrom the Japan Meteorological Agency (JMA) and JNTO, checked ' + SK_CHECKED + '.\n' + (youLine ? '\n' + youLine + ' Usual dates: every year moves.\n' : '') +
    '\nOpen the bloom tracker: ' + open + '\n\nWHEN THEY BLOOM (JMA averages 1991-2020 / 2026)\n' +
    SK_ROWS.map(r => r[0] + ': first ' + r[1] + ', full ' + r[2] + ' (2026: ' + r[3] + ', ' + r[4] + ')').join('\n') + '\n' + tl(SK_MEANS) +
    '\n\nPLAN FOR IT\n' + tl(SK_PLAN) + '\n\nTHE 2027 FORECAST\n' + tl(SK_FORECAST) +
    '\n\nDo you need a visa? ' + SITE + '/blog/do-i-need-a-visa-for-japan?src=sakura_email\nPocket Guides: ' + SITE + '/pocket-guides?src=sakura_email\n\nNEXT FOR YOUR TRIP (partner links)\n' +
    NX.map(x => x[0] + ': ' + x[3] + (x[4] ? '\n' + x[4].map(t => '  ' + t[0] + ': ' + t[1]).join('\n') : '') + (/safetywing\.com/.test(x[3]) ? '\n' + SW_REWARD : '')).join('\n');
  let step = 'connect';
  try {
    step = 'traveller';
    const { t } = await sendOnce(SMTP(), { from: '"PackSmart" <hello@packsmartapp.com>', ...replyHeaders({ k: 'sakura' }), to: email, subject: head, html, text });
    step = 'copy';
    await t.sendMail({
      from: '"Packy signups" <hello@packsmartapp.com>', to: 'hello@packsmartapp.com',
      subject: '[Packy signup] bloom table only | from the cherry blossom page',
      text: 'Email: ' + email + '\nTrip tips (marketing consent): not yet (the 2027 forecast is a separate yes after this email)\nFrom: the cherry blossom page ("Email me the bloom table")' +
        '\nDates: ' + (you ? you.when : 'none picked') + '\nTime (UTC): ' + new Date().toISOString() + '\n\nOnly "YES" signups may get trip tips.',
    }).catch(e => console.log(JSON.stringify({ ev: 'email_sakura_copy', ok: false, code: e && e.code })));
    console.log(JSON.stringify({ ev: 'email_sakura', dates: !!you, ok: true }));
    return res.status(200).json({ ok: true });
  } catch (e) {
    const why = String((e && (e.response || e.message)) || '').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '[email]').slice(0, 200);
    console.log(JSON.stringify({ ev: 'email_sakura', ok: false, step, code: e && e.code, smtp: e && e.responseCode, why }));
    return res.status(502).json({ ok: false, error: 'Sorry, the email could not be sent. Please try again later.' });
  }
}

// "Email me this guide" on the Pocket Guides (kind: 'guide', 4 Dec 2026, owner, from tester feedback; D58: a reader may
// email themselves what they used on the site). Only the guide's key comes from the request: every fact, the 7-day route
// and every link come from api/_guide_mail.js and this file. No prices and no partner links (the guide carries both).
// Limited per address like the checklist email (3 an hour). Trip tips are a separate "Yes please" (update, from guide-<key>).
// label and text: "Skyliner: about 40 min", "Welcome Suica is a ...", "Terminal 1 — ATMs: 1F"
const gmSep = t => /^is /.test(t) ? ' ' : /^[A-Z][^:]{0,40}:/.test(t) ? ' — ' : ': ';
async function sendGuide(req, res, b, email, origin) {
  const key = String(b.guide || ''), g = Object.prototype.hasOwnProperty.call(GM_GUIDES, key) ? GM_GUIDES[key] : null;
  if (!g) return res.status(400).json({ ok: false, error: 'Not available for this guide yet.' });
  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
  const wait = waitFor('guide-to:' + email, CK_PER_EMAIL);
  if (wait) { console.log(JSON.stringify({ ev: 'email_guide_wait', wait })); return res.status(429).json({ ok: false, error: 'You have emailed this guide to this address ' + CK_PER_EMAIL + ' times in the last hour. To keep our emails out of spam folders, please try again in about ' + wait + ' minute' + (wait > 1 ? 's' : '') + '.' }); }
  if (limited('guide-ip:' + ip, CK_PER_IP)) return res.status(429).json({ ok: false, error: 'Too many emails for now. Please try again later.' });
  if (!process.env.EMAIL_USER || !process.env.EMAIL_PASSWORD) return res.status(500).json({ ok: false, error: 'Email is not set up yet.' });
  const SITE = PREVIEW.test(origin) ? origin : LIVE;
  const th = g.country === 'thailand', RT = th ? GM_ROUTE_TH : GM_ROUTE, land = th ? 'Thailand' : 'Japan';
  const open = SITE + '/' + key + '-pocket?src=pg_email', route = SITE + (th ? '/blog/thailand-7-day-itinerary-mid-range' : '/blog/japan-7-day-itinerary-budget') + '?src=pg_email';
  const head = 'Your ' + g.title;
  const rows = GM_SECTIONS.map(sec => {
    const fs = g.facts.filter(f => f[0] === sec); if (!fs.length) return '';
    return '<tr><td style="padding:14px 14px 4px;font-size:11px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:#5a6378;">' + esc(sec) + '</td></tr>' +
      fs.map(f => '<tr><td style="padding:8px 14px;border-top:1px solid #e3e8ec;font-size:15px;color:#0f0f23;line-height:1.45;">' +
        (f[1] ? '<b>' + esc(f[1]) + '</b>' + gmSep(f[2]) : '') + esc(f[2]) + '</td></tr>').join('');
  }).join('');
  const html = '<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>' +
    '<body style="margin:0;padding:0;background:#f4faf8;font-family:Arial,Helvetica,sans-serif;"><div style="max-width:600px;margin:0 auto;padding:28px 16px;">' +
    '<p style="font-size:22px;font-weight:800;color:#0f0f23;margin:0 0 4px;">Pack<span style="color:#00C9A7;">Smart</span></p>' +
    '<h1 style="font-size:20px;color:#0f0f23;margin:14px 0 4px;">' + esc(head) + ' ' + (g.icon ? esc(g.icon) : '&#9992;&#65039;') + '</h1>' +
    '<p style="color:#5a6378;font-size:14px;margin:0 0 6px;">' + esc(g.name) + '&rsquo;s key facts, from the guide (checked ' + esc(g.checked) + ').</p>' +
    '<p style="text-align:center;margin:18px 0 8px;"><a href="' + esc(open) + '" style="display:inline-block;background:#E94560;color:#ffffff;text-decoration:none;font-weight:bold;font-size:16px;padding:13px 22px;border-radius:24px;">Open the ' + esc(g.title) + '</a></p>' +
    '<p style="color:#3b4256;font-size:14px;line-height:1.5;margin:8px 0 22px;"><b>Keep it on your phone:</b> add it to your Home Screen first (on iPhone: Share, then Add to Home Screen), open it once from the new icon while you have signal, and wait for &ldquo;Ready offline &#10003;&rdquo;. Then it works with no signal.</p>' +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#ffffff;border:1px solid #d9f0ea;border-radius:14px;">' + rows + '</table>' +
    '<p style="font-size:13px;color:#5a6378;margin:8px 4px 0;">Times change: check the operator before you travel. The guide has the floors, the maps and the rest.</p>' +
    '<h2 style="font-size:17px;color:#0f0f23;margin:26px 0 8px;">Our 7-day ' + land + ' route' + (g.far ? ' (Tokyo, Kyoto, Osaka)' : '') + '</h2>' +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#ffffff;border:1px solid #d9f0ea;border-radius:14px;">' +
    RT.map((d, i) => '<tr><td style="padding:9px 14px;' + (i ? 'border-top:1px solid #e3e8ec;' : '') + 'font-size:14px;color:#0f0f23;">' + esc(d) + '</td></tr>').join('') + '</table>' +
    '<p style="margin:10px 4px 0;"><a href="' + esc(route) + '" style="color:#0a8f78;font-weight:bold;font-size:14px;">The full 7-day route, day by day &rarr;</a></p>' +
    askLine(SITE, 'pg_email', th ? 'thailand' : 'japan') +
    '<p style="font-size:12px;color:#8a93a6;line-height:1.5;margin-top:20px;">You received this because you asked for the ' + esc(g.title) + ' on packsmartapp.com. We will not email you again unless you ask. ' +
    '<a href="' + SITE + '/privacy-policy" style="color:#8a93a6;">Privacy</a></p></div></body></html>';
  const text = head + '\n' + g.name + '\'s key facts, from the guide (checked ' + g.checked + ').\n\nOpen the guide: ' + open +
    '\nKeep it on your phone: add it to your Home Screen first (on iPhone: Share, then Add to Home Screen), open it once from the new icon while you have signal, and wait for "Ready offline". Then it works with no signal.\n\n' +
    GM_SECTIONS.map(sec => { const fs = g.facts.filter(f => f[0] === sec); return fs.length ? sec.toUpperCase() + '\n' + fs.map(f => '- ' + (f[1] ? f[1] + gmSep(f[2]) : '') + f[2]).join('\n') + '\n' : ''; }).filter(Boolean).join('\n') +
    '\nTimes change: check the operator before you travel.\n\nOUR 7-DAY ' + land.toUpperCase() + ' ROUTE' + (g.far ? ' (TOKYO, KYOTO, OSAKA)' : '') + '\n' + RT.join('\n') + '\nThe full route: ' + route;
  let step = 'connect';
  try {
    step = 'traveller';
    const { t } = await sendOnce(SMTP(), { from: '"PackSmart" <hello@packsmartapp.com>', ...replyHeaders({ k: 'guide', g: key }), to: email, subject: head + ': the key facts', html, text });
    step = 'copy';
    await t.sendMail({
      from: '"Packy signups" <hello@packsmartapp.com>', to: 'hello@packsmartapp.com',
      subject: '[Packy signup] guide only | ' + land + ' | from the ' + g.title,
      text: 'Email: ' + email + '\nTrip tips (marketing consent): no (a separate "Yes please" follows if they ticked it)\nFrom: the ' + g.title + ' ("Email me this guide")' +
        '\nTime (UTC): ' + new Date().toISOString() + '\n\nOnly "YES" signups may get trip tips.',
    }).catch(e => console.log(JSON.stringify({ ev: 'email_guide_copy', ok: false, code: e && e.code })));
    console.log(JSON.stringify({ ev: 'email_guide', guide: key, ok: true }));
    return res.status(200).json({ ok: true });
  } catch (e) {
    const why = String((e && (e.response || e.message)) || '').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '[email]').slice(0, 200);
    console.log(JSON.stringify({ ev: 'email_guide', guide: key, ok: false, step, code: e && e.code, smtp: e && e.responseCode, why }));
    return res.status(502).json({ ok: false, error: 'Sorry, the email could not be sent. Please try again later.' });
  }
}

// The Pocket Guides' own home-screen icons (the ones their web manifests use), airports first, then stations.
// [key, name, icon file, short label]
const POCKET_ICONS = [
  ['haneda', 'Haneda Airport', 'haneda-icon-v2-192.png', 'Haneda'], ['narita', 'Narita Airport', 'narita-icon-v2-192.png', 'Narita'],
  ['kix', 'Kansai Airport', 'kix-icon-192.png', 'Kansai'], ['new-chitose', 'New Chitose Airport', 'new-chitose-icon-192.png', 'New Chitose'],
  ['tokyo', 'Tokyo Station', 'tokyo-icon-192.png', 'Tokyo'], ['shinjuku', 'Shinjuku Station', 'shinjuku-icon-192.png', 'Shinjuku'],
  ['shibuya', 'Shibuya Station', 'shibuya-icon-v2-192.png', 'Shibuya'], ['ueno', 'Ueno Station', 'ueno-icon-192.png', 'Ueno'],
  ['nagoya', 'Nagoya Station', 'nagoya-icon-v2-192.png', 'Nagoya'],
  ['kyoto', 'Kyoto Station', 'kyoto-icon-192.png', 'Kyoto'], ['osaka', 'Shin-Osaka and Umeda', 'osaka-icon-192.png', 'Osaka'],
  ['hiroshima', 'Hiroshima Station', 'hiroshima-icon-v2-192.png', 'Hiroshima'], ['miyajima', 'Miyajima', 'miyajima-icon-v2-192.png', 'Miyajima'],
  ['hakata', 'Hakata Station', 'hakata-icon-v2-192.png', 'Hakata'],
  ['kanazawa', 'Kanazawa Station', 'kanazawa-icon-v2-192.png', 'Kanazawa'], ['takayama', 'Takayama Station', 'takayama-icon-v2-192.png', 'Takayama'],
  ['sapporo', 'Sapporo Station', 'sapporo-icon-192.png', 'Sapporo']];
// Every guide in tools/pocket_guides.json must be listed here: tools/w129_pocket_guides_page.py fails if one is missing.
const POCKET_COLS = 5;
// one row of tappable icons in an email-safe table (images load from the site; the name shows if images are blocked)
function iconRow(title, all, SITE) {
  let out = '';
  for (let i = 0; i < all.length; i += POCKET_COLS) out += iconRow1(i ? '' : title, all.slice(i, i + POCKET_COLS), SITE);
  return out;
}
function iconRow1(title, list, SITE) {
  const w = Math.floor(100 / POCKET_COLS);
  return (title ? '<p style="margin:4px 4px 6px;font-size:11px;font-weight:bold;letter-spacing:1px;text-transform:uppercase;color:#5a6378;">' + title + '</p>' : '') +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="margin:0 0 10px;"><tr>' +
    list.map(g => '<td width="' + w + '%" align="center" valign="top" style="padding:0 1px 6px;">' +
      '<a href="' + SITE + '/' + g[0] + '-pocket?src=packy_email" style="text-decoration:none;color:#0f0f23;">' +
      '<img src="' + SITE + '/images/' + g[2] + '" width="46" height="46" alt="' + esc(g[1]) + ' Pocket Guide" style="display:block;margin:0 auto;border-radius:12px;border:0;">' +
      '<span style="display:block;margin-top:5px;font-size:11px;font-weight:bold;color:#0f0f23;line-height:1.2;">' + esc(g[3]) + '</span></a></td>').join('') +
    (list.length < POCKET_COLS ? '<td width="' + (100 - w * list.length) + '%">&nbsp;</td>' : '') + '</tr></table>';
}

// ---- MailerLite: the trip-tips list (26 Nov 2026). Group ids are not secret; the key is MAILERLITE_API_KEY (a Vercel Secret).
const ML = 'https://connect.mailerlite.com/api';
const ML_GROUPS = { japan: '205198435303818809', thailand: '206992204284036791', korea: '207088337491593181' };   // "Japan · trip tips", "Thailand · trip tips" (B310), "South Korea · trip tips" (B346): joining one starts that country's sequence
// Packy's questions become a few topic tags here; the questions themselves are never stored or sent anywhere.
const TOPIC_TAGS = [
  ['shinkansen', /shinkansen|bullet train|nozomi|hikari/i], ['rail_pass', /jr pass|rail pass|japan rail pass/i],
  ['narita', /narita/i], ['haneda', /haneda/i], ['kansai', /kansai|\bkix\b/i], ['hokkaido', /new chitose|sapporo|hokkaido|niseko/i], ['fukuoka', /fukuoka|hakata|kyushu/i], ['hiroshima', /hiroshima|miyajima|peace park|peace memorial|itsukushima/i], ['nagasaki', /nagasaki|gunkanjima|hashima/i], ['dazaifu', /dazaifu|tenmangu|tabito|futsukaichi/i], ['kumamoto', /kumamoto|\baso\b|kusasenri|suizenji|kumamon/i], ['beppu', /beppu|jigoku|yufuin/i], ['kanazawa', /kanazawa|kenrokuen|higashi chaya|omicho|hokuriku|shirakawa/i], ['takayama', /takayama|\bhida\b|\bgero\b|sanmachi|jinya/i], ['nagoya', /nagoya|ghibli|centrair|inuyama|atsuta|legoland|hitsumabushi/i], ['hakuba', /hakuba|happo|goryu|tsugaike|all-mountain pass/i], ['fuji', /\bfuji\b|mt\.? fuji|kawaguchi|fuji-?q|chureito|gotemba|fujiyoshida/i],
  ['bangkok', /bangkok|suvarnabhumi|don mueang|\bbkk\b|\bdmk\b|grand palace|\bbts\b|\bmrt\b/i], ['chiang_mai', /chiang mai|doi suthep/i], ['islands', /phuket|krabi|koh |phi phi|samui|railay/i], ['tdac', /\btdac\b|arrival card/i],
  ['tokyo', /tokyo|shinjuku|ueno|shibuya/i], ['kyoto', /kyoto/i], ['osaka', /osaka|umeda|namba/i],
  ['kids', /\bkids?\b|child|children|family|disney|stroller|baby/i], ['ic_card', /suica|pasmo|icoca|ic card/i],
  ['luggage', /luggage|locker|baggage|suitcase/i], ['connectivity', /esim|\bsim\b|wi-?fi|data plan/i], ['money', /\batm\b|cash|yen|money|card payment/i], ['food_tours', /food tour|sake (brewery|tour)|tour with a (local )?guide|kaiseki|izakaya/i]];
function topicsOf(qs) {
  const text = (Array.isArray(qs) ? qs : []).slice(-10).map(q => String(q || '').slice(0, 300)).join(' \n ');
  return TOPIC_TAGS.filter(([, rx]) => rx.test(text)).map(([tag]) => tag);
}
// MailerLite's own reason for a refusal, for the log and the hello@ note (never the address: anything with an @ is cut)
async function mlWhy(r) {
  let m = '';
  try { const j = await r.json(); m = String(j.message || '') + (j.errors ? ' ' + JSON.stringify(j.errors) : ''); } catch (e) { /* no body */ }
  m = m.replace(/\S*@\S*/g, '[address]').replace(/\s+/g, ' ').trim().slice(0, 160);
  return 'failed ' + r.status + (m ? ': ' + m : '');
}
async function mlAdd({ email, country, door, trip, topics }) {
  const key = process.env.MAILERLITE_API_KEY, group = ML_GROUPS[country];
  if (!key || !group) return 'off';
  const H = { Authorization: 'Bearer ' + key, 'Content-Type': 'application/json', Accept: 'application/json' };
  try {
    // one person, one record: keep their first door, merge topic tags, keep a known trip month when they pick "Not sure"
    let old = {};
    const g = await fetch(ML + '/subscribers/' + encodeURIComponent(email), { headers: H });
    if (g.ok) old = ((await g.json()).data || {}).fields || {};
    const tags = [...new Set(String(old.topics || '').split(',').map(x => x.trim()).filter(Boolean).concat(topics))].join(',');
    const fields = { destination: COUNTRIES[country], door: old.door || door, topics: tags || null };
    if (trip) fields.trip_month = trip + '-01';
    const r = await fetch(ML + '/subscribers', { method: 'POST', headers: H, body: JSON.stringify({ email, fields, groups: [group], resubscribe: true }) });
    return r.ok ? 'added' : await mlWhy(r);
  } catch (e) {
    return 'failed';
  }
}

// "Email me my visa check" on the Japan from India guide and the Japan hub (kind: 'visa', 6 Dec 2026, B112 step 3, D58,
// D66). Only the passport and residence keys come from the request; the verdict and every word come from api/_visa.js
// and this file. The partner step is separate and labelled, after the visa answer, never part of it. 3 an hour per address.
const VZ_SW = 'ari---newsletter---visa-email---dec-2026';
const VZ_NEXT = [   // [icon, what, why, button, link, partner]
  ['&#128241;', 'Mobile data from the moment you land', 'An eSIM is set up on your phone before you fly.', 'See eSIM plans for Japan', 'https://airalo.tpo.lu/Clb3c83S', true],
  ['&#129658;', 'Travel medical insurance', 'JNTO: "It is strongly recommended that all travelers to Japan get travel insurance." It is not a visa requirement.', 'Get a travel medical insurance quote', 'https://safetywing.com/nomad-insurance?referenceID=26492686&campaign=' + VZ_SW + '&utm_campaign=' + VZ_SW + '&utm_source=26492686&utm_medium=Ambassador', true],
  ['&#128663;', 'Airport to your hotel', 'A private car that meets you at arrivals.', 'Book a private airport transfer', 'https://tpo.lu/hPV4u7AE', true],
  ['&#128205;', 'Pocket Guides for Japan\'s airports and stations', 'Exits, trains, ATMs and help, saved on your phone. No app, works offline.', 'See the Pocket Guides', '/pocket-guides?src=visa_email', false]];
const VZ_INDIA = [   // the from-India guide's visa section, in its words (VFS Global's Japan site and the Embassy of Japan in India, checked 6 December 2026)
  ['When to apply', 'From 3 months (90 days) before you travel. VFS asks for a gap of at least seven to ten working days between applying and your travel date, and the embassy says processing times can vary and cannot be expedited.'],
  ['Cost', '₹500 visa fee for Indian nationals (from 1 July 2026), plus VFS\'s service charge of ₹800 per application and an optional courier charge. The embassy says these are the only payments for a visa.'],
  ['Where', 'A VFS Global Japan visa centre for your state (Mumbai, New Delhi, Kolkata, Chennai or Bengaluru consular district); no prior appointment needed, says the embassy.'],
  ['Beware of scams', 'The embassy "will never ask for a payment over a telephone call or an e-mail". Its Japan Visa Information Hotline: +91-11-71816614 (24 hours, English only).']];
const VZ_PER_EMAIL = 3, VZ_PER_IP = 60;
async function sendVisa(req, res, b, email, origin) {
  const nat = String(b.nat || ''), rs = String(b.res || '');
  if (!VZ_PASS.some(p => p[0] === nat)) return res.status(400).json({ ok: false, error: 'Please pick your passport first.' });
  if (!VZ_RES.some(r => r[0] === rs)) return res.status(400).json({ ok: false, error: 'Please pick the country you live in.' });
  const v = verdictFor(nat, rs);
  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
  const wait = waitFor('visa-to:' + email, VZ_PER_EMAIL);
  if (wait) return res.status(429).json({ ok: false, error: 'You have emailed this visa check to this address ' + VZ_PER_EMAIL + ' times in the last hour. To keep our emails out of spam folders, please try again in about ' + wait + ' minute' + (wait > 1 ? 's' : '') + '.' });
  if (limited('visa-ip:' + ip, VZ_PER_IP)) return res.status(429).json({ ok: false, error: 'Too many emails for now. Please try again later.' });
  if (!process.env.EMAIL_USER || !process.env.EMAIL_PASSWORD) return res.status(500).json({ ok: false, error: 'Email is not set up yet.' });
  const SITE = PREVIEW.test(origin) ? origin : LIVE;
  const resName = VZ_RES.find(r => r[0] === rs)[1];
  const india = !v.exempt && rs === 'india';
  const head = 'Your Japan visa check';
  const sub = 'Passport: ' + v.name + ' · Living in: ' + resName;
  const verdict = v.exempt ? 'No visa needed for a short stay of up to ' + v.days + ' days' : 'You need a visa before you travel';
  const lines = v.exempt
    ? [v.name + ' is on Japan\'s list of 74 visa-exempt countries and regions: tourism, business meetings, visiting friends or relatives; no paid work.', ...(v.cond ? ['Condition from the Ministry: ' + v.cond + '.'] : []), ...(v.note ? [v.note] : []), 'To work, study or stay longer, you need a visa from the Japanese embassy or consulate.']
    : [v.name + ' is not on Japan\'s list of 74 visa-exempt countries and regions, so you need a visa even for tourism. It can\'t be obtained on arrival.', ...(v.note ? [v.note] : []), 'How to apply: ' + v.route];
  const care = 'Rules can change, so check the Ministry of Foreign Affairs of Japan\'s visa page or the Japanese embassy or consulate before you book. A visa does not guarantee entry: the immigration officer on arrival decides.';
  const guide = SITE + '/blog/japan-travel-packing-guide-from-india?src=visa_email#visa';
  const open = SITE + '/japan?src=visa_email&nat=' + nat + '&res=' + rs + '#visa-check';
  const btn = (u, t) => '<a href="' + esc(u) + '" style="color:#0a8f78;font-weight:bold;font-size:14px;">' + esc(t) + '</a>';
  const html = '<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>' +
    '<body style="margin:0;padding:0;background:#f4faf8;font-family:Arial,Helvetica,sans-serif;"><div style="max-width:600px;margin:0 auto;padding:28px 16px;">' +
    '<p style="font-size:22px;font-weight:800;color:#0f0f23;margin:0 0 4px;">Pack<span style="color:#00C9A7;">Smart</span></p>' +
    '<h1 style="font-size:20px;color:#0f0f23;margin:14px 0 4px;">' + esc(head) + ' &#128706;</h1>' +
    '<p style="color:#5a6378;font-size:14px;margin:0 0 14px;">' + esc(sub) + '</p>' +
    '<div style="background:#ffffff;border:1px solid #d9f0ea;border-left:5px solid ' + (v.exempt ? '#00C9A7' : '#E94560') + ';border-radius:14px;padding:16px 18px;">' +
    '<p style="font-size:18px;font-weight:bold;color:' + (v.exempt ? '#0a8f78' : '#c62f4b') + ';margin:0 0 8px;">' + esc(verdict) + '</p>' +
    lines.map(l => '<p style="font-size:14px;color:#3b4256;line-height:1.5;margin:0 0 8px;">' + esc(l) + '</p>').join('') +
    '<p style="font-size:12px;color:#8a93a6;margin:8px 0 0;">Source: ' + esc(v.src) + '.</p></div>' +
    (india ? '<h2 style="font-size:16px;color:#0f0f23;margin:22px 0 8px;">Applying in India</h2><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#ffffff;border:1px solid #d9f0ea;border-radius:14px;">' +
      VZ_INDIA.map((x, i) => '<tr><td style="padding:10px 14px;' + (i ? 'border-top:1px solid #e3e8ec;' : '') + '"><div style="font-weight:bold;color:#0f0f23;font-size:14px;">' + esc(x[0]) + '</div><div style="font-size:14px;color:#3b4256;line-height:1.45;">' + esc(x[1]) + '</div></td></tr>').join('') +
      '</table><p style="font-size:12px;color:#8a93a6;margin:6px 0 0;">VFS Global\'s Japan site and the Embassy of Japan in India, checked 6 December 2026.</p>' +
      '<p style="margin:10px 0 0;">' + btn(guide, 'The documents list, family visits and students →') + '</p>' : '') +
    '<p style="font-size:13px;color:#5a6378;line-height:1.5;margin:16px 0 0;">' + esc(care) + '</p>' +
    '<p style="text-align:center;margin:18px 0 6px;"><a href="' + esc(open) + '" style="display:inline-block;background:#E94560;color:#ffffff;text-decoration:none;font-weight:bold;font-size:15px;padding:12px 20px;border-radius:24px;">Open my visa check</a></p>' +
    '<h2 style="font-size:16px;color:#0f0f23;margin:28px 0 4px;">Next for your trip</h2>' +
    '<p style="font-size:12px;color:#8a93a6;margin:0 0 8px;">Separate from your visa. Partner links are marked; we may earn a commission at no cost to you.</p>' +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#ffffff;border:1px solid #d9f0ea;border-radius:14px;">' +
    VZ_NEXT.map((x, i) => '<tr><td style="padding:12px 14px;' + (i ? 'border-top:1px solid #e3e8ec;' : '') + '"><div style="font-weight:bold;color:#0f0f23;font-size:14px;">' + x[0] + ' ' + esc(x[1]) + '</div>' +
      '<div style="font-size:13px;color:#3b4256;line-height:1.45;margin:2px 0 6px;">' + esc(x[2]) + '</div>' + btn(x[5] ? x[4] : SITE + x[4], x[3]) + (x[5] ? ' <span style="font-size:12px;color:#8a93a6;">(partner link)</span>' : '') +
      (/safetywing/.test(x[4]) ? '<div style="margin-top:6px;font-size:12px;color:#495057;">&#127873; ' + esc(SW_REWARD) + '</div>' : '') + '</td></tr>').join('') +
    '</table>' + askLine(SITE, 'visa_email') +
    '<p style="font-size:12px;color:#8a93a6;line-height:1.5;margin-top:20px;">PackSmart is not a visa agent and is not linked to any embassy or visa centre. You received this because you asked for your visa check on packsmartapp.com. We will not email you again unless you ask. ' +
    '<a href="' + SITE + '/privacy-policy" style="color:#8a93a6;">Privacy</a></p></div></body></html>';
  const text = head + '\n' + sub + '\n\n' + verdict.toUpperCase() + '\n' + lines.join('\n') + '\nSource: ' + v.src + '.\n' +
    (india ? '\nAPPLYING IN INDIA\n' + VZ_INDIA.map(x => x[0] + ': ' + x[1]).join('\n') + '\n(VFS Global\'s Japan site and the Embassy of Japan in India, checked 6 December 2026)\nThe documents list: ' + guide + '\n' : '') +
    '\n' + care + '\n\nOpen my visa check: ' + open + '\n\nNEXT FOR YOUR TRIP (separate from your visa; partner links are marked)\n' +
    VZ_NEXT.map(x => '- ' + x[1] + ': ' + x[2] + '\n  ' + x[3] + (x[5] ? ' (partner link): ' + x[4] : ': ' + SITE + x[4])).join('\n') +
    '\n\nPackSmart is not a visa agent and is not linked to any embassy or visa centre.';
  let step = 'connect';
  try {
    step = 'traveller';
    const { t } = await sendOnce(SMTP(), { from: '"PackSmart" <hello@packsmartapp.com>', ...replyHeaders({ k: 'visa', n: nat, r: rs }), to: email, subject: head + ': ' + (v.exempt ? 'no visa needed' : 'visa needed') + ' (' + v.name + ' passport)', html, text });
    step = 'copy';
    await t.sendMail({
      from: '"Packy signups" <hello@packsmartapp.com>', to: 'hello@packsmartapp.com',
      subject: '[Packy signup] visa check only | ' + v.name + ' passport, living in ' + resName,
      text: 'Email: ' + email + '\nTrip tips (marketing consent): no (they can say yes after the email is sent)\nFrom: the visa check ("Email me my visa check")' +
        '\nPassport: ' + v.name + '\nLives in: ' + resName + '\nVerdict: ' + verdict + '\nTime (UTC): ' + new Date().toISOString() + '\n\nOnly "YES" signups may get trip tips.',
    }).catch(e => console.log(JSON.stringify({ ev: 'email_visa_copy', ok: false, code: e && e.code })));
    console.log(JSON.stringify({ ev: 'email_visa', nat, res: rs, exempt: v.exempt, ok: true }));
    return res.status(200).json({ ok: true });
  } catch (e) {
    const why = String((e && (e.response || e.message)) || '').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '[email]').slice(0, 200);
    console.log(JSON.stringify({ ev: 'email_visa', ok: false, step, code: e && e.code, smtp: e && e.responseCode, why }));
    return res.status(502).json({ ok: false, error: 'Sorry, the email could not be sent. Please try again later.' });
  }
}

// "Email me my visa check" on the Thailand visa check on /thailand (kind: 'visa', country: 'thailand', 16 Dec 2026, B314,
// D58). Only the passport and residence keys come from the request; the verdict, lines and source are worked out again
// from api/_visa_th.js, the same module the page's check is built from. Partner links only in "Next for your trip",
// labelled, never in the verdict. 3 an hour per address, like the Japan visa email.
const TV_SW = 'ari---newsletter---visa-th-email---dec-2026';
const TV_NEXT = [   // [what, why, button, link, partner]
  ['Mobile data from the moment you land', 'A 7-day Thailand eSIM is set up on your phone before you fly.', 'See the Thailand eSIM', 'https://airalo.tpo.lu/eTyPfj8p', true],
  ['Travel medical insurance', 'Not a visa requirement. The Tourism Authority of Thailand: travel insurance is essential for covering medical emergencies.', 'Get a travel medical insurance quote', 'https://safetywing.com/nomad-insurance?referenceID=26492686&campaign=' + TV_SW + '&utm_campaign=' + TV_SW + '&utm_source=26492686&utm_medium=Ambassador', true],
  ['What your trip will cost', 'Temples, parks, boats and trains at official prices, with your own hotel and food figures.', 'Open the Thailand trip cost calculator', '/thailand-budget?src=visa_email_th', false],
  ['Pack for the heat and the temples', 'Our Thailand guide: what to wear, money and the seasons.', 'Read the Thailand guide', '/blog/thailand-travel-packing-guide?src=visa_email_th', false]];
async function sendVisaTh(req, res, b, email, origin) {
  const nat = String(b.nat || ''), rs = String(b.res || '');
  const v = verdictTh(nat);
  if (!v) return res.status(400).json({ ok: false, error: 'Please pick your passport first.' });
  if (rs !== 'other' && !TV_PASS.some(p => p[0] === rs)) return res.status(400).json({ ok: false, error: 'Please pick the country you live in.' });
  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
  const wait = waitFor('visa-to:' + email, VZ_PER_EMAIL);
  if (wait) return res.status(429).json({ ok: false, error: 'You have emailed this visa check to this address ' + VZ_PER_EMAIL + ' times in the last hour. To keep our emails out of spam folders, please try again in about ' + wait + ' minute' + (wait > 1 ? 's' : '') + '.' });
  if (limited('visa-ip:' + ip, VZ_PER_IP)) return res.status(429).json({ ok: false, error: 'Too many emails for now. Please try again later.' });
  if (!process.env.EMAIL_USER || !process.env.EMAIL_PASSWORD) return res.status(500).json({ ok: false, error: 'Email is not set up yet.' });
  const SITE = PREVIEW.test(origin) ? origin : LIVE;
  const pname = TV_PASS.find(p => p[0] === nat)[1];
  const rname = rs === 'other' ? '' : TV_PASS.find(p => p[0] === rs)[1];
  const the = n => /^(United|Netherlands|Philippines|Maldives|Republic)/.test(n) ? 'the ' + n : n;
  const head = 'Your Thailand visa check';
  const sub = 'Passport: ' + pname + ' · Living in: ' + (rname || 'somewhere else');
  const col = v.kind === 'exempt' ? ['#145c4f', '#e6f4ef'] : v.kind === 'voa' ? ['#6b4d00', '#fff3d6'] : ['#6e1820', '#fbe9e4'];
  const apply = [v.kind === 'exempt' ? 'To stay longer, work or study' : 'How to apply', tvEvisa(rname ? the(rname) : '')];
  const care = 'Rules can change, so check the Ministry of Foreign Affairs of Thailand or the Royal Thai Embassy before you book. Immigration officers on arrival decide on entry.';
  const open = SITE + '/thailand?src=visa_email_th&nat=' + nat + '&res=' + rs + '#visa-check';
  const link = u => u.startsWith('/') ? SITE + u : u;
  const li = l => '<p style="font-size:14px;color:#3b4256;line-height:1.5;margin:0 0 8px;">' + esc(l) + '</p>';
  const html = '<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>' +
    '<body style="margin:0;padding:0;background:#fbf6ee;font-family:Arial,Helvetica,sans-serif;"><div style="max-width:600px;margin:0 auto;padding:28px 16px;">' +
    '<p style="font-size:22px;font-weight:800;color:#0f0f23;margin:0 0 4px;">Pack<span style="color:#00C9A7;">Smart</span></p>' +
    '<h1 style="font-size:20px;color:#0f0f23;margin:14px 0 4px;">' + esc(head) + ' &#127481;&#127469;</h1>' +
    '<p style="color:#5a6378;font-size:14px;margin:0 0 14px;">' + esc(sub) + '</p>' +
    '<div style="background:#ffffff;border:1px solid #eadfcb;border-left:5px solid ' + col[0] + ';border-radius:14px;padding:16px 18px;">' +
    '<p style="font-size:18px;font-weight:bold;color:' + col[0] + ';background:' + col[1] + ';border-radius:10px;padding:8px 10px;margin:0 0 10px;">' + esc(v.title) + '</p>' +
    v.lines.map(li).join('') + '</div>' +
    '<h2 style="font-size:16px;color:#0f0f23;margin:22px 0 8px;">Everyone, visa or not</h2>' +
    '<div style="background:#e9f5f1;border:1px solid #bfe0d6;border-radius:14px;padding:14px 16px;">' + TV_COMMON.map(li).join('') + '</div>' +
    '<h2 style="font-size:16px;color:#0f0f23;margin:22px 0 8px;">' + esc(apply[0]) + '</h2>' +
    '<div style="background:#fffaf2;border:1px solid #eadfcb;border-radius:14px;padding:14px 16px;">' + li(apply[1]) + '</div>' +
    '<p style="font-size:12px;color:#8a93a6;line-height:1.5;margin:10px 0 0;">Source: ' + esc(TV_SRC) + '. Checked ' + esc(TV_CHECKED) + '.</p>' +
    '<p style="font-size:13px;color:#5a6378;line-height:1.5;margin:14px 0 0;">' + esc(care) + '</p>' +
    '<p style="text-align:center;margin:18px 0 6px;"><a href="' + esc(open) + '" style="display:inline-block;background:#E94560;color:#ffffff;text-decoration:none;font-weight:bold;font-size:15px;padding:12px 20px;border-radius:24px;">Open my visa check</a></p>' +
    '<h2 style="font-size:16px;color:#0f0f23;margin:28px 0 4px;">Next for your trip</h2>' +
    '<p style="font-size:12px;color:#8a93a6;margin:0 0 8px;">Separate from your visa. Partner links are marked; we may earn a commission at no cost to you.</p>' +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#ffffff;border:1px solid #eadfcb;border-radius:14px;">' +
    TV_NEXT.map((x, i) => '<tr><td style="padding:12px 14px;' + (i ? 'border-top:1px solid #f0e6d6;' : '') + '"><div style="font-weight:bold;color:#0f0f23;font-size:14px;">' + esc(x[0]) + '</div>' +
      '<div style="font-size:13px;color:#3b4256;line-height:1.45;margin:2px 0 6px;">' + esc(x[1]) + '</div><a href="' + esc(link(x[3])) + '" style="color:#0a8f78;font-weight:bold;font-size:14px;">' + esc(x[2]) + '</a>' +
      (x[4] ? ' <span style="font-size:12px;color:#8a93a6;">(partner link)</span>' : '') +
      (/safetywing\.com/.test(x[3]) ? '<div style="margin-top:6px;font-size:12px;color:#495057;">&#127873; ' + esc(SW_REWARD) + '</div>' : '') + '</td></tr>').join('') + '</table>' +
    '<div style="background:#fff3dc;border:1px solid #f6d57a;border-radius:14px;padding:14px 16px;margin:20px 0 0;">' +
    '<div style="font-weight:bold;color:#0f0f23;margin:0 0 6px;">&#9992;&#65039; Landing in Bangkok? Save the airport Pocket Guide</div>' +
    '<div style="font-size:13px;color:#495057;margin:0 0 8px;">Arrival steps, trains into town, cash, SIM and help numbers. No app, works offline: add it to your Home Screen and open it once while online.</div>' +
    [['bkk', 'Suvarnabhumi Airport'], ['dmk', 'Don Mueang Airport']].map(p => '<a href="' + SITE + '/' + p[0] + '-pocket?src=visa_email_th" style="display:inline-block;margin:0 8px 6px 0;color:#0a8f78;font-weight:bold;font-size:14px;">' + p[1] + ' &rarr;</a>').join('') + '</div>' +
    askLine(SITE, 'visa_email_th', 'thailand') +
    '<p style="font-size:12px;color:#8a93a6;line-height:1.5;margin-top:20px;">PackSmart is not a visa agent and is not linked to any embassy. You received this because you asked for your visa check on packsmartapp.com. We will not email you again unless you ask. ' +
    '<a href="' + SITE + '/privacy-policy" style="color:#8a93a6;">Privacy</a></p></div></body></html>';
  const text = head + '\n' + sub + '\n\n' + v.title.toUpperCase() + '\n' + v.lines.join('\n') +
    '\n\nEVERYONE, VISA OR NOT\n' + TV_COMMON.join('\n') + '\n\n' + apply[0].toUpperCase() + '\n' + apply[1] +
    '\n\nSource: ' + TV_SRC + '. Checked ' + TV_CHECKED + '.\n' + care + '\n\nOpen my visa check: ' + open +
    '\n\nNEXT FOR YOUR TRIP (separate from your visa; partner links are marked)\n' + TV_NEXT.map(x => '- ' + x[0] + ': ' + x[2] + (x[4] ? ' (partner link)' : '') + ': ' + link(x[3])).join('\n') +
    '\n\nLanding in Bangkok? Save the airport Pocket Guide (no app, works offline):\n- Suvarnabhumi Airport: ' + SITE + '/bkk-pocket?src=visa_email_th\n- Don Mueang Airport: ' + SITE + '/dmk-pocket?src=visa_email_th' +
    '\n\nHave a question about your travel? Ask Packy: ' + SITE + '/thailand?src=visa_email_th#ask\n\nPackSmart is not a visa agent and is not linked to any embassy.';
  let step = 'connect';
  try {
    step = 'traveller';
    const { t } = await sendOnce(SMTP(), { from: '"PackSmart" <hello@packsmartapp.com>', ...replyHeaders({ k: 'visa', c: 'thailand', n: nat, r: rs }), to: email,
      subject: head + ': ' + (v.kind === 'exempt' ? 'no visa needed for up to ' + v.days + ' days' : v.kind === 'voa' ? 'visa on arrival or e-visa' : 'plan on an e-visa') + ' (' + pname + ' passport)', html, text });
    step = 'copy';
    await t.sendMail({
      from: '"Packy signups" <hello@packsmartapp.com>', to: 'hello@packsmartapp.com',
      subject: '[Packy signup] visa check only | Thailand | ' + pname + ' passport, living in ' + (rname || 'somewhere else'),
      text: 'Email: ' + email + '\nTrip tips (marketing consent): no (they can say yes after the email is sent)\nFrom: the Thailand visa check ("Email me my visa check")' +
        '\nPassport: ' + pname + '\nLives in: ' + (rname || 'somewhere else') + '\nVerdict: ' + v.title + '\nTime (UTC): ' + new Date().toISOString() + '\n\nOnly "YES" signups may get trip tips.',
    }).catch(e => console.log(JSON.stringify({ ev: 'email_visa_copy', ok: false, code: e && e.code })));
    console.log(JSON.stringify({ ev: 'email_visa', country: 'thailand', nat, res: rs, kind: v.kind, ok: true }));
    return res.status(200).json({ ok: true });
  } catch (e) {
    const why = String((e && (e.response || e.message)) || '').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '[email]').slice(0, 200);
    console.log(JSON.stringify({ ev: 'email_visa', country: 'thailand', ok: false, step, code: e && e.code, smtp: e && e.responseCode, why }));
    return res.status(502).json({ ok: false, error: 'Sorry, the email could not be sent. Please try again later.' });
  }
}

// "Email me my visa check" on the South Korea visa check on /south-korea (kind: 'visa', country: 'korea', 17 Dec 2026,
// B345, D58), made from the Thailand one. The verdict is worked out again from api/_visa_kr.js, the module the page's check
// is built from. Partner links only in "Next for your trip", labelled. 3 an hour per address. The trip-tips yes (B346) comes after, separately.
const KV_SW = 'ari---newsletter---visa-kr-email---dec-2026';
const KV_NEXT = [   // [what, why, button, link, partner]
  ['Mobile data from the moment you land', 'A South Korea eSIM is set up on your phone before you fly.', 'See South Korea eSIMs', 'https://airalo.tpx.li/UbtGelIo', true],
  ['A place to stay in Seoul', 'Compare hotels for your dates before you fly.', 'Compare Seoul hotels', 'https://www.trip.com/t/bpTM4unn6U2', true],
  ['Travel medical insurance', 'Not a visa requirement. It covers medical care if you get sick or hurt while you travel.', 'Get a travel medical insurance quote', 'https://safetywing.com/nomad-insurance?referenceID=26492686&campaign=' + KV_SW + '&utm_campaign=' + KV_SW + '&utm_source=26492686&utm_medium=Ambassador', true],
  ['Pack for the season', 'Our South Korea guide: what to wear, money and the seasons.', 'Read the South Korea guide', '/blog/south-korea-travel-packing-guide?src=visa_email_kr', false]];
async function sendVisaKr(req, res, b, email, origin) {
  const nat = String(b.nat || ''), rs = String(b.res || '');
  const v = verdictKr(nat);
  if (!v) return res.status(400).json({ ok: false, error: 'Please pick your passport first.' });
  if (rs !== 'other' && !KV_PASS.some(p => p[0] === rs)) return res.status(400).json({ ok: false, error: 'Please pick the country you live in.' });
  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
  const wait = waitFor('visa-to:' + email, VZ_PER_EMAIL);
  if (wait) return res.status(429).json({ ok: false, error: 'You have emailed this visa check to this address ' + VZ_PER_EMAIL + ' times in the last hour. To keep our emails out of spam folders, please try again in about ' + wait + ' minute' + (wait > 1 ? 's' : '') + '.' });
  if (limited('visa-ip:' + ip, VZ_PER_IP)) return res.status(429).json({ ok: false, error: 'Too many emails for now. Please try again later.' });
  if (!process.env.EMAIL_USER || !process.env.EMAIL_PASSWORD) return res.status(500).json({ ok: false, error: 'Email is not set up yet.' });
  const SITE = PREVIEW.test(origin) ? origin : LIVE;
  const pname = nat === 'other' ? 'another country' : KV_PASS.find(p => p[0] === nat)[1];
  const rname = rs === 'other' ? '' : KV_PASS.find(p => p[0] === rs)[1];
  const the = n => /^(United|Netherlands|Philippines)/.test(n) ? 'the ' + n : n;
  const head = 'Your South Korea visa check';
  const sub = 'Passport: ' + pname + ' · Living in: ' + (rname || 'somewhere else');
  const col = v.kind === 'exempt' ? ['#145c4f', '#e6f4ef'] : v.kind === 'visa' ? ['#8f2220', '#fbe9e8'] : ['#6b4d00', '#fff3d6'];
  const apply = [v.kind === 'visa' || v.kind === 'check' ? 'How to apply for a visa' : 'To stay longer, work or study', kvApply(rname)];
  const care = 'Rules can change, so check the K-ETA site (k-eta.go.kr) or the Korean embassy before you book. Immigration officers on arrival decide on entry.';
  const open = SITE + '/south-korea?src=visa_email_kr&nat=' + nat + '&res=' + rs + '#visa-check';
  const link = u => u.startsWith('/') ? SITE + u : u;
  const li = l => '<p style="font-size:14px;color:#3b4256;line-height:1.5;margin:0 0 8px;">' + esc(l) + '</p>';
  const html = '<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>' +
    '<body style="margin:0;padding:0;background:#fbf6ee;font-family:Arial,Helvetica,sans-serif;"><div style="max-width:600px;margin:0 auto;padding:28px 16px;">' +
    '<p style="font-size:22px;font-weight:800;color:#0f0f23;margin:0 0 4px;">Pack<span style="color:#00C9A7;">Smart</span></p>' +
    '<h1 style="font-size:20px;color:#0f0f23;margin:14px 0 4px;">' + esc(head) + ' &#127472;&#127479;</h1>' +
    '<p style="color:#5a6378;font-size:14px;margin:0 0 14px;">' + esc(sub) + '</p>' +
    '<div style="background:#ffffff;border:1px solid #eadfcb;border-left:5px solid ' + col[0] + ';border-radius:14px;padding:16px 18px;">' +
    '<p style="font-size:18px;font-weight:bold;color:' + col[0] + ';background:' + col[1] + ';border-radius:10px;padding:8px 10px;margin:0 0 10px;">' + esc(v.title) + '</p>' +
    v.lines.map(li).join('') + '</div>' +
    '<h2 style="font-size:16px;color:#0f0f23;margin:22px 0 8px;">Everyone, visa or not</h2>' +
    '<div style="background:#e9f5f1;border:1px solid #bfe0d6;border-radius:14px;padding:14px 16px;">' + KV_COMMON.map(li).join('') + '</div>' +
    '<h2 style="font-size:16px;color:#0f0f23;margin:22px 0 8px;">' + esc(apply[0]) + '</h2>' +
    '<div style="background:#fffaf2;border:1px solid #eadfcb;border-radius:14px;padding:14px 16px;">' + li(apply[1]) + '</div>' +
    '<p style="font-size:12px;color:#8a93a6;line-height:1.5;margin:10px 0 0;">Source: ' + esc(KV_SRC) + '. Checked ' + esc(KV_CHECKED) + '.</p>' +
    '<p style="font-size:13px;color:#5a6378;line-height:1.5;margin:14px 0 0;">' + esc(care) + '</p>' +
    '<p style="text-align:center;margin:18px 0 6px;"><a href="' + esc(open) + '" style="display:inline-block;background:#E94560;color:#ffffff;text-decoration:none;font-weight:bold;font-size:15px;padding:12px 20px;border-radius:24px;">Open my visa check</a></p>' +
    '<h2 style="font-size:16px;color:#0f0f23;margin:28px 0 4px;">Next for your trip</h2>' +
    '<p style="font-size:12px;color:#8a93a6;margin:0 0 8px;">Separate from your visa. Partner links are marked; we may earn a commission at no cost to you.</p>' +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="background:#ffffff;border:1px solid #eadfcb;border-radius:14px;">' +
    KV_NEXT.map((x, i) => '<tr><td style="padding:12px 14px;' + (i ? 'border-top:1px solid #f0e6d6;' : '') + '"><div style="font-weight:bold;color:#0f0f23;font-size:14px;">' + esc(x[0]) + '</div>' +
      '<div style="font-size:13px;color:#3b4256;line-height:1.45;margin:2px 0 6px;">' + esc(x[1]) + '</div><a href="' + esc(link(x[3])) + '" style="color:#0a8f78;font-weight:bold;font-size:14px;">' + esc(x[2]) + '</a>' +
      (x[4] ? ' <span style="font-size:12px;color:#8a93a6;">(partner link)</span>' : '') +
      (/safetywing\.com/.test(x[3]) ? '<div style="margin-top:6px;font-size:12px;color:#495057;">&#127873; ' + esc(SW_REWARD) + '</div>' : '') + '</td></tr>').join('') + '</table>' +
    askLine(SITE, 'visa_email_kr', 'south-korea') +
    '<p style="font-size:12px;color:#8a93a6;line-height:1.5;margin-top:20px;">PackSmart is not a visa agent and is not linked to any embassy. You received this because you asked for your visa check on packsmartapp.com. We will not email you again unless you ask. ' +
    '<a href="' + SITE + '/privacy-policy" style="color:#8a93a6;">Privacy</a></p></div></body></html>';
  const text = head + '\n' + sub + '\n\n' + v.title.toUpperCase() + '\n' + v.lines.join('\n') +
    '\n\nEVERYONE, VISA OR NOT\n' + KV_COMMON.join('\n') + '\n\n' + apply[0].toUpperCase() + '\n' + apply[1] +
    '\n\nSource: ' + KV_SRC + '. Checked ' + KV_CHECKED + '.\n' + care + '\n\nOpen my visa check: ' + open +
    '\n\nNEXT FOR YOUR TRIP (separate from your visa; partner links are marked)\n' + KV_NEXT.map(x => '- ' + x[0] + ': ' + x[2] + (x[4] ? ' (partner link)' : '') + ': ' + link(x[3])).join('\n') +
    '\n\nHave a question about your travel? Ask Packy: ' + SITE + '/south-korea?src=visa_email_kr#ask\n\nPackSmart is not a visa agent and is not linked to any embassy.';
  let step = 'connect';
  try {
    step = 'traveller';
    const { t } = await sendOnce(SMTP(), { from: '"PackSmart" <hello@packsmartapp.com>', ...replyHeaders({ k: 'visa', c: 'korea', n: nat, r: rs }), to: email,
      subject: head + ': ' + (v.kind === 'exempt' ? 'no visa and no K-ETA needed' : v.kind === 'keta' ? 'no visa, but a K-ETA' : v.kind === 'visa' ? 'a visa needed' : 'check the K-ETA list') + (nat === 'other' ? '' : ' (' + pname + ' passport)'), html, text });
    step = 'copy';
    await t.sendMail({
      from: '"Packy signups" <hello@packsmartapp.com>', to: 'hello@packsmartapp.com',
      subject: '[Packy signup] visa check only | South Korea | ' + pname + ' passport, living in ' + (rname || 'somewhere else'),
      text: 'Email: ' + email + '\nTrip tips (marketing consent): no (they can say yes after the email is sent)\nFrom: the South Korea visa check ("Email me my visa check")' +
        '\nPassport: ' + pname + '\nLives in: ' + (rname || 'somewhere else') + '\nVerdict: ' + v.title + '\nTime (UTC): ' + new Date().toISOString() + '\n\nOnly "YES" signups may get trip tips.',
    }).catch(e => console.log(JSON.stringify({ ev: 'email_visa_copy', ok: false, code: e && e.code })));
    console.log(JSON.stringify({ ev: 'email_visa', country: 'korea', nat, res: rs, kind: v.kind, ok: true }));
    return res.status(200).json({ ok: true });
  } catch (e) {
    const why = String((e && (e.response || e.message)) || '').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '[email]').slice(0, 200);
    console.log(JSON.stringify({ ev: 'email_visa', country: 'korea', ok: false, step, code: e && e.code, smtp: e && e.responseCode, why }));
    return res.status(502).json({ ok: false, error: 'Sorry, the email could not be sent. Please try again later.' });
  }
}

// "Email me this plan" on the home page trip planner (kind: 'plan', 11 Dec 2026, B186, D58: a reader may email themselves
// what they made). The plan is the planner's AI text as it came back from api/generate-plan.js; it is sent only when its
// signature matches (api/_plan_sig.js), so the text and the trip details are ours, not the request's. Our own and partner
// links are kept, any other link is shown as its text (D59). 3 an hour per address. No trip-tips question: the tips list
// is about Japan, and a plan can be for anywhere.
const PL_MODE = { flight: 'Flying', car: 'Road trip', bus: 'By bus', train: 'By train', boat: 'By boat' };
function planInline(t, SITE) {
  return md(t, SITE).replace(/^<p style="margin:6px 0;">([\s\S]*)<\/p>$/, '$1')
    .replace(/(rel="nofollow noopener sponsored"[^>]*>[^<]*<\/a>)/g, '$1 <span style="font-size:12px;color:#8a93a6;">(partner link)</span>')
    .replace(/(^|[\s(])\*([^*\s][^*]*?)\*(?=[\s).,;:!?]|$)/g, '$1<i>$2</i>').replace(/(^|[\s(])_([^_\s][^_]*?)_(?=[\s).,;:!?]|$)/g, '$1<i>$2</i>');
}
export function planHtml(plan, SITE) {
  let out = '', list = false;
  const close = () => { if (list) { out += '</ul>'; list = false; } };
  for (const raw of String(plan).split('\n')) {
    const l = raw.replace(/\s+$/, '');
    if (!l.trim() || /^\s*(-{3,}|\*{3,}|_{3,})\s*$/.test(l)) { close(); continue; }
    const h = l.match(/^\s*#{1,6}\s+(.*)/);
    if (h) { close(); out += '<h2 style="font-size:18px;color:#0f0f23;margin:26px 0 8px;padding-top:14px;border-top:1px solid #e9e2d6;">' + planInline(h[1].replace(/\*\*/g, ''), SITE) + '</h2>'; continue; }
    const li = l.match(/^(\s*)(?:[-*•]|\d+[.)])\s+(.*)/) || l.match(/^(\s*)(☐|☑|✅)\s*(.*)/);
    if (li) {
      const text = li[3] !== undefined ? li[2] + ' ' + li[3] : li[2], deep = li[1].length >= 2;
      if (!list) { out += '<ul style="margin:6px 0 10px 18px;padding:0;">'; list = true; }
      out += '<li style="margin:4px 0;line-height:1.5;' + (deep ? 'margin-left:18px;list-style:circle;' : '') + '">' + planInline(text, SITE) + '</li>'; continue;
    }
    close(); out += '<p style="margin:8px 0;line-height:1.55;">' + planInline(l.trim(), SITE) + '</p>';
  }
  close(); return out;
}
async function sendPlan(req, res, b, email, origin) {
  const plan = String(b.plan || ''), trip = planTrip({ destination: b.trip && b.trip.d, startDate: b.trip && b.trip.s, endDate: b.trip && b.trip.e, adults: b.trip && b.trip.a, kids: b.trip && b.trip.k, travelMode: b.trip && b.trip.m });
  if (!plan || plan.length > 60000 || !trip.d || !planOk(trip, plan, b.sig)) {
    console.log(JSON.stringify({ ev: 'email_plan', ok: false, step: 'sig', len: plan.length }));
    return res.status(400).json({ ok: false, error: 'Sorry, this plan cannot be emailed. Please make it again and try once more.' });
  }
  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
  const wait = waitFor('plan-to:' + email, CK_PER_EMAIL);
  if (wait) { console.log(JSON.stringify({ ev: 'email_plan_wait', wait })); return res.status(429).json({ ok: false, error: 'You have emailed a plan to this address ' + CK_PER_EMAIL + ' times in the last hour. To keep our emails out of spam folders, please try again in about ' + wait + ' minute' + (wait > 1 ? 's' : '') + '.' }); }
  if (limited('plan-ip:' + ip, CK_PER_IP)) return res.status(429).json({ ok: false, error: 'Too many emails for now. Please try again later.' });
  if (!process.env.EMAIL_USER || !process.env.EMAIL_PASSWORD) return res.status(500).json({ ok: false, error: 'Email is not set up yet.' });
  const SITE = PREVIEW.test(origin) ? origin : LIVE;
  const day = x => { const [y, m, d] = x.split('-').map(Number); return new Date(Date.UTC(y, m - 1, d)); };
  const fmt = (x, y) => day(x).toLocaleDateString('en-GB', { day: 'numeric', month: 'short', ...(y ? { year: 'numeric' } : {}), timeZone: 'UTC' });
  const bits = [];
  if (trip.s && trip.e && trip.e >= trip.s) { const n = Math.round((day(trip.e) - day(trip.s)) / 864e5) + 1; bits.push(fmt(trip.s) + ' – ' + fmt(trip.e, 1), n + (n === 1 ? ' day' : ' days')); }
  const a = +trip.a || 0, k = +trip.k || 0;
  if (a) bits.push(a + (a === 1 ? ' adult' : ' adults') + (k ? ', ' + k + (k === 1 ? ' kid' : ' kids') : ''));
  if (PL_MODE[trip.m]) bits.push(PL_MODE[trip.m]);
  const head = 'Your trip plan: ' + trip.d, sub = bits.join(' · ');
  const again = SITE + '/?src=plan_email#plan', friend = SITE + '/?src=plan_email_fwd#plan';
  const html = '<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>' +
    '<body style="margin:0;padding:0;background:#f7f2ea;font-family:Arial,Helvetica,sans-serif;color:#2b2f38;"><div style="max-width:620px;margin:0 auto;padding:28px 16px;">' +
    '<p style="font-size:22px;font-weight:800;color:#0f0f23;margin:0 0 14px;">Pack<span style="color:#00C9A7;">Smart</span></p>' +
    '<div style="background:#0f0f23;border-radius:18px;padding:22px 22px 20px;color:#ffffff;">' +
    '<p style="margin:0 0 6px;font-size:12px;font-weight:bold;letter-spacing:1.5px;text-transform:uppercase;color:#7ff0db;">Your trip plan</p>' +
    '<h1 style="margin:0 0 6px;font-size:28px;line-height:1.15;color:#ffffff;">' + esc(trip.d) + '</h1>' +
    (sub ? '<p style="margin:0;font-size:15px;color:#c9cbe0;">' + esc(sub) + '</p>' : '') + '</div>' +
    '<div style="background:#ffffff;border:1px solid #ece5d9;border-radius:18px;padding:6px 22px 20px;margin-top:14px;font-size:15px;">' + planHtml(plan, SITE) + '</div>' +
    '<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" style="margin-top:18px;"><tr>' +
    '<td width="50%" style="padding-right:6px;"><a href="' + esc(again) + '" style="display:block;background:#0f0f23;color:#ffffff;text-decoration:none;font-weight:bold;font-size:15px;padding:14px 12px;border-radius:14px;text-align:center;">&#10133; Plan another trip</a></td>' +
    '<td width="50%" style="padding-left:6px;"><a href="' + esc(friend) + '" style="display:block;background:#00C9A7;color:#ffffff;text-decoration:none;font-weight:bold;font-size:15px;padding:14px 12px;border-radius:14px;text-align:center;">&#9992;&#65039; Send the planner to a friend</a></td></tr></table>' +
    '<p style="text-align:center;color:#5a6378;font-size:13px;margin:8px 0 0;">Know someone planning a trip? Forward them the second link. No sign-up.</p>' +
    '<p style="font-size:12px;color:#8a93a6;line-height:1.5;margin-top:22px;">This plan was written by AI from the details you entered, so check opening times, prices and entry rules before you book. Partner links are marked; we may earn a commission at no cost to you. You received this because you asked for your trip plan on packsmartapp.com. We will not email you again unless you ask. ' +
    '<a href="' + SITE + '/privacy-policy#plan-email-privacy" style="color:#8a93a6;">Privacy</a></p></div></body></html>';
  const text = head + (sub ? '\n' + sub : '') + '\n\n' + plan.replace(/\n{3,}/g, '\n\n') + '\n\nPlan another trip: ' + again + '\nSend the planner to a friend: ' + friend +
    '\n\nThis plan was written by AI from the details you entered, so check opening times, prices and entry rules before you book. You received this because you asked for your trip plan on packsmartapp.com.';
  let step = 'connect';
  try {
    step = 'traveller';
    const { t } = await sendOnce(SMTP(), { from: '"PackSmart" <hello@packsmartapp.com>', ...replyHeaders({ k: 'plan', d: trip.d }), to: email, subject: head, html, text });
    step = 'copy';
    await t.sendMail({
      from: '"Packy signups" <hello@packsmartapp.com>', to: 'hello@packsmartapp.com',
      subject: '[Packy signup] trip plan only | from the home page planner',
      text: 'Email: ' + email + '\nTrip tips (marketing consent): no (the planner does not ask)\nFrom: the home page trip planner ("Email me this plan")' +
        '\nTrip: ' + trip.d + (sub ? ' | ' + sub : '') + '\nTime (UTC): ' + new Date().toISOString() + '\n\nOnly "YES" signups may get trip tips.',
    }).catch(e => console.log(JSON.stringify({ ev: 'email_plan_copy', ok: false, code: e && e.code })));
    console.log(JSON.stringify({ ev: 'email_plan', ok: true, len: plan.length }));
    return res.status(200).json({ ok: true });
  } catch (e) {
    const why = String((e && (e.response || e.message)) || '').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g, '[email]').slice(0, 200);
    console.log(JSON.stringify({ ev: 'email_plan', ok: false, step, code: e && e.code, smtp: e && e.responseCode, why }));
    return res.status(502).json({ ok: false, error: 'Sorry, the email could not be sent. Please try again later.' });
  }
}

// "Want reminders for this trip? Yes please" after the plan email (11 Dec 2026, owner, D58: only this separate yes adds
// anyone to a list). The place and dates come from the signed plan, never from the request alone. The reader joins
// MailerLite's "Trip planner · reminders" group with plan_dest, trip_start and trip_end (their own fields, so a Japan
// trip-tips reader's destination is not overwritten), plus plan_guide and plan_guide_name (our guide for the place,
// from api/_plan_dests.js, else the guides page); five automations time the reminders from trip_start (14, 7, 5, 3
// and 1 days before; api/_plan_mail.js). The reader also gets "You're set" at once from us (B186, owner: "reduce the
// gaps"), with the dates of the reminders still ahead and, under a week before the trip, the must-dos.
const PLAN_GROUP = '206569226918429727';
async function planTips(req, res, b, email) {
  const plan = String(b.plan || ''), trip = planTrip({ destination: b.trip && b.trip.d, startDate: b.trip && b.trip.s, endDate: b.trip && b.trip.e, adults: b.trip && b.trip.a, kids: b.trip && b.trip.k, travelMode: b.trip && b.trip.m });
  if (b.tips !== true || !trip.d || !planOk(trip, plan, b.sig)) return res.status(400).json({ ok: false, error: 'Sorry, that did not work. Please make the plan again.' });
  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
  if (limited('tips:' + ip, TIPS_PER_IP)) return res.status(429).json({ ok: false, error: 'Too many requests for now. Please try again later.' });
  const g0 = planDest(trip.d);
  const guide = g0 ? { url: PM_SITE + g0.path + '?src=plan_remind', name: g0.label } : { url: PM_SITE + '/blog?src=plan_remind', name: 'Our travel guides' };
  let ml = 'off';
  const key = process.env.MAILERLITE_API_KEY;
  if (key) {
    const H = { Authorization: 'Bearer ' + key, 'Content-Type': 'application/json', Accept: 'application/json' };
    try {
      let old = {};
      const g = await fetch(ML + '/subscribers/' + encodeURIComponent(email), { headers: H });
      if (g.ok) old = ((await g.json()).data || {}).fields || {};
      const fields = { plan_dest: trip.d, trip_start: trip.s || null, trip_end: trip.e || null, plan_guide: guide.url, plan_guide_name: guide.name, door: old.door || 'plan' };
      const r = await fetch(ML + '/subscribers', { method: 'POST', headers: H, body: JSON.stringify({ email, fields, groups: [PLAN_GROUP], resubscribe: true }) });
      ml = r.ok ? 'added' : await mlWhy(r);
    } catch (e) { ml = 'failed'; }
  }
  let noted = false, welcomed = false;
  if (process.env.EMAIL_USER && process.env.EMAIL_PASSWORD) {
    if (ml === 'added') {
      try {
        const w = planWelcome(trip, guide, new Date().toISOString().slice(0, 10), 'mailto:hello@packsmartapp.com?subject=' + encodeURIComponent('Stop my trip reminders'));
        await SMTP().sendMail({ from: '"Packy from PackSmart" <hello@packsmartapp.com>', ...replyHeaders({ k: 'plan', d: trip.d }), to: email, subject: w.subject, html: w.html, text: w.text });
        welcomed = true;
      } catch (e) { /* logged below */ }
    }
    try {
      await SMTP().sendMail({ from: '"Packy signups" <hello@packsmartapp.com>', to: 'hello@packsmartapp.com',
        subject: '[Packy signup] TRIP REMINDERS: YES | ' + trip.d + (trip.s ? ' | leaves ' + trip.s : '') + ' | from the trip planner',
        text: 'Email: ' + email + '\nTrip reminders (marketing consent): YES (tapped "Yes please" after the trip plan was emailed)\nTrip: ' + trip.d + '\nDates: ' + (trip.s || '?') + ' to ' + (trip.e || '?') +
          '\nMailerLite: ' + ml + '\nYou\'re set email: ' + (welcomed ? 'sent' : 'not sent') + '\nGuide: ' + guide.name + '\nTime (UTC): ' + new Date().toISOString() + (ml === 'added' ? '' : '\n\nNot in MailerLite yet: add this subscriber by hand or ask Claude to import it.') });
      noted = true;
    } catch (e) { /* logged below */ }
  }
  console.log(JSON.stringify({ ev: 'email_tips', door: 'plan', ml, noted, welcomed }));
  if (ml === 'added' || noted) return res.status(200).json({ ok: true });
  return res.status(502).json({ ok: false, error: 'Sorry, that did not work. Please try again.' });
}
