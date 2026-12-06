// Packy answers email replies (B105, D71, 6 Dec 2026), like a help desk that writes back.
//
// A reader replies to any email we sent (chat, words, budget, checklist, winter list, Pocket Guide, visa check). Those
// emails say Reply-To: packy@packsmartapp.com (PACKY_REPLY_TO). packy@ is an alias of the hello@ mailbox (the Hostinger
// plan has one mailbox; owner, 6 Dec 2026), so replies land in hello@'s inbox. A scheduled GitHub Action
// (.github/workflows/packy-inbox.yml) calls this function every 15 minutes with INBOUND_SECRET; it logs in to hello@ over
// IMAP with the same login the site already sends with (EMAIL_USER / EMAIL_PASSWORD), looks ONLY at mail addressed to
// packy@ (everything else in hello@ is never opened, flagged or moved), and, for each reply:
//   - skips automatic mail (out of office, bounces, lists), with no answer;
//   - sends "stop" / "unsubscribe" replies, replies after the third from one address in 24 hours, and anything Packy
//     cannot read to the owner (hello@) untouched;
//   - otherwise asks Packy (api/ask.js, the same notes, visa check and languages as the site) with the reply's context
//     from the Message-ID token (api/_reply.js), and writes the answer as a reply in the reader's thread.
// Drafts first (owner, 6 Dec 2026): the answer is saved in hello@'s "Packy Drafts" folder and the owner gets it by email
// with one link to review it; the review page has "Send it" and "I'll reply myself" (POST buttons, so a mail scanner that
// opens links cannot send anything). PACKY_REPLY_MODE=send later lets Packy send by itself, with a copy to the owner.
// Each handled reply moves out of the inbox into a "Packy ..." folder of hello@ (the owner gets the draft email instead).
// Nothing is stored outside the mailbox; no email address is written to the logs.
import { ImapFlow } from 'imapflow';
import { simpleParser } from 'mailparser';
import nodemailer from 'nodemailer';
import MailComposer from 'nodemailer/lib/mail-composer/index.js';
import { createHash } from 'crypto';
import ask from './ask.js';
import { md, srcSplit } from './email-chat.js';
import { REPLY_TO, chatTopic, messageId, contextFrom, askContext, isAutomatic, newText, isStop, isThanks, questionOf, sign, signOk, THREAD_HEADER, threadHeader, threadFrom, quotedQuestions } from './_reply.js';
import { PASSPORTS, RESIDENCES } from './_visa.js';
import { GUIDES } from './_guide_mail.js';

export const config = { maxDuration: 60 };

const OWNER = 'hello@packsmartapp.com';
const LIVE = 'https://www.packsmartapp.com';
const PER_RUN = 3, PER_SENDER_DAY = 3;
const F = { drafts: 'Packy Drafts', sent: 'Packy Sent', replies: 'Packy Replies', skipped: 'Packy Skipped', problems: 'Packy Problems' };
const PACKY = () => REPLY_TO().toLowerCase();
// Only mail sent to packy@ is Packy's: To, Cc or Delivered-To must name it exactly
export function forPacky(p) {
  const addrs = [];
  for (const k of ['to', 'cc']) for (const a of [].concat(p && p[k] ? p[k] : [])) for (const v of (a.value || [])) addrs.push(String(v.address || '').toLowerCase());
  const dt = p && p.headers && p.headers.get ? [].concat(p.headers.get('delivered-to') || []).map(x => String(x && x.text || x).toLowerCase()) : [];
  return /^packy@/.test(PACKY()) && (addrs.includes(PACKY()) || dt.some(x => x.includes(PACKY())));
}
const NAMES = Object.fromEntries([...PASSPORTS, ...RESIDENCES, ...Object.entries(GUIDES).map(([k, g]) => [k, g.name])]);
const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const hash = s => createHash('sha256').update(String(s)).digest('hex').slice(0, 10);
const log = o => console.log(JSON.stringify({ ev: 'inbound', ...o }));

const realSmtp = () => nodemailer.createTransport({ host: 'smtp.hostinger.com', port: 465, secure: true, auth: { user: process.env.EMAIL_USER, pass: process.env.EMAIL_PASSWORD } });
function imap() {
  return new ImapFlow({ host: 'imap.hostinger.com', port: 993, secure: true, logger: false,
    auth: { user: process.env.PACKY_IMAP_USER || process.env.EMAIL_USER, pass: process.env.PACKY_IMAP_PASSWORD || process.env.EMAIL_PASSWORD } });
}
const box = (c, name) => ((c.namespace && c.namespace.prefix) || '') + name;
async function ensureFolders(c) {
  for (const f of Object.values(F)) { try { await c.mailboxCreate(box(c, f)); } catch (e) { /* exists */ } }
}

// Packy's answer, from the same handler the site uses
async function realPacky(q, ctx) {
  let out = null, code = 200;
  const req = { method: 'POST', headers: { origin: LIVE, 'x-forwarded-for': 'email-' + hash(ctx.from) }, body: { country: 'japan', topic: ctx.topic, q, prev: ctx.prev, ctx: ctx.thread || [] } };
  const res = { setHeader() {}, status(c) { code = c; return this; }, json(o) { out = o; return this; }, end() { return this; } };
  await ask(req, res);
  return code === 200 && out && out.ok ? out : { ok: false, error: (out && out.error) || 'no answer' };
}

// The reply the reader gets: Packy's answer in the email style, in the same thread
// What Packy's own answer carries for the next reply: the same context, plus the topic of the question it just answered,
// so "French" after "Which passport do you hold?" is read as a visa follow-up (first live test, 6 Dec 2026)
export function nextCtx(c, q) {
  const base = c ? { ...c } : { k: 'reply' };
  if (base.k === 'visa' || base.k === 'guide') return base;
  const t = chatTopic([{ q }]);
  if (t) { base.k = base.k === 'reply' ? 'reply' : 'chat'; base.t = t; }
  return base;
}
// The reader's first name for "Hi Aritra," (owner, 6 Dec 2026: a warmer voice, like a letter): the first word of the
// display name, letters only; "Sen, Aritra" gives Aritra; a role or an address gives nothing, and then "Hi there,"
export function firstName(n) {
  let s = String(n || '').replace(/["'()]/g, ' ').trim();
  if (/,/.test(s)) s = s.split(',')[1] || '';
  const t = s.trim().split(/\s+/)[0] || '';
  if (!/^\p{L}[\p{L}-]{1,19}$/u.test(t) || /^(info|hello|hi|admin|support|contact|team|mail|office|noreply|no-reply|the|mr|mrs|ms|miss|dr|sir|madam)$/i.test(t)) return '';
  return t === t.toUpperCase() || t === t.toLowerCase() ? t.charAt(0).toUpperCase() + t.slice(1).toLowerCase() : t;
}

// The reply the reader gets: a plain letter from Packy in the reader's thread (owner, 6 Dec 2026: "Hi <name>,", no card,
// signed by Packy), with the hidden X-Packy-Thread header so the next reply has the conversation
export function replyMail(m, a, c, about, SITE, thread) {
  const [body, src] = srcSplit(a.answer);
  const visa = c && c.k === 'visa';
  const name = firstName(m.fromName);
  const hi = 'Hi ' + (name || 'there') + ',';
  const P = 'margin:0 0 14px;';
  const html = '<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>' +
    '<body style="margin:0;padding:0;background:#ffffff;font-family:Arial,Helvetica,sans-serif;"><div style="max-width:600px;margin:0 auto;padding:20px 16px;color:#0f0f23;font-size:15px;line-height:1.6;">' +
    '<p style="' + P + '">' + esc(hi) + '</p>' + md(body, SITE) +
    (a.guide && a.guide.url ? '<p style="' + P + '">There is more in our <a href="' + SITE + esc(a.guide.url) + '" style="color:#0a8f78;font-weight:bold;">' + esc(a.guide.title) + '</a>.</p>' : '') +
    (a.offer && a.offer.url ? '<p style="' + P + '"><a href="' + esc(a.offer.url.startsWith('/') ? SITE + a.offer.url : a.offer.url) + '"' + (a.offer.partner ? ' rel="nofollow noopener sponsored"' : '') +
      ' style="color:#0a8f78;font-weight:bold;">' + esc(a.offer.label) + '</a>' + (a.offer.partner ? ' <span style="font-size:13px;color:#8a5563;">(partner link)</span>' : '') + '</p>' : '') +
    (src ? '<p style="margin:0 0 14px;font-size:12px;color:#8a93a6;">Source: ' + md(src, SITE).replace(/^<p[^>]*>|<\/p>$/g, '').replace(/font-weight:bold;/g, '') + '</p>' : '') +
    '<p style="' + P + '">Anything else? Just reply to this email, or <a href="' + SITE + '/japan?src=packy_reply#ask" style="color:#0a8f78;">ask me on the site</a>.</p>' +
    '<p style="margin:0 0 22px;">Packy<br><span style="font-size:13px;color:#5a6378;">PackSmart\'s travel helper</span></p>' +
    '<p style="font-size:13px;color:#5a6378;border-left:3px solid #d9f0ea;padding:2px 10px;margin:0 0 18px;">You wrote: ' + esc(m.q) + '</p>' +
    '<p style="font-size:12px;color:#8a93a6;line-height:1.5;margin:0;border-top:1px solid #eef1f3;padding-top:12px;">Packy\'s answers come from official sources, and times and rules change, so check before you travel.' +
    (visa ? ' PackSmart is not a visa agent and is not linked to any embassy or visa centre.' : '') +
    (a.offer && a.offer.partner ? ' Partner links are marked; we may earn a commission at no cost to you.' : '') +
    ' <a href="' + SITE + '/privacy-policy" style="color:#8a93a6;">Privacy</a></p></div></body></html>';
  const text = hi + '\n\n' + body.replace(/\*\*/g, '').replace(/\[([^\]]+)\]\(([^)]+)\)/g, (x, t, u) => /packsmartapp\.com|^\//.test(u) ? t + ' (' + (u.startsWith('/') ? SITE + u : u) + ')' : t) +
    (a.guide && a.guide.url ? '\n\nThere is more in our ' + a.guide.title + ': ' + SITE + a.guide.url : '') +
    (a.offer && a.offer.url ? '\n\n' + a.offer.label + (a.offer.partner ? ' (partner link)' : '') + ': ' + (a.offer.url.startsWith('/') ? SITE + a.offer.url : a.offer.url) : '') +
    (src ? '\n\nSource: ' + src.replace(/\[([^\]]+)\]\([^)]+\)/g, '$1') : '') +
    '\n\nAnything else? Just reply to this email.\n\nPacky\nPackSmart\'s travel helper\n\nYou wrote: ' + m.q +
    '\n\nPacky\'s answers come from official sources; check before you travel.' + (visa ? ' PackSmart is not a visa agent.' : '');
  const subject = /^re:/i.test(m.subject || '') ? m.subject : 'Re: ' + (m.subject || 'your email from PackSmart');
  const refs = [].concat(m.references || [], m.messageId ? [m.messageId] : []).slice(-10);
  return { from: '"Packy from PackSmart" <' + OWNER + '>', replyTo: REPLY_TO(), to: m.from, subject, html, text,
    inReplyTo: m.messageId || undefined, references: refs.length ? refs : undefined,
    messageId: messageId(nextCtx(c, m.q)),
    headers: { [THREAD_HEADER]: threadHeader([].concat(thread || [], [{ q: m.q, a: body }])) } };
}
// tools/inbound_eval.mjs swaps these for fakes, so the whole flow runs with no real mail or AI
// The owner's notices go straight into hello@'s inbox over IMAP (first live test, 6 Dec 2026: notices sent by SMTP from
// hello@ to hello@ were accepted but never delivered, most likely filtered). Without a mailbox connection, SMTP as before.
async function realNotify(c, mail) {
  if (c) await c.append('INBOX', await raw({ ...mail, date: new Date() }), []);
  else await SMTP().sendMail(mail);
}
export const deps = { smtp: realSmtp, packy: realPacky, notify: realNotify };
const SMTP = () => deps.smtp();
const packy = (q, ctx) => deps.packy(q, ctx);
const raw = mail => new Promise((ok, no) => new MailComposer(mail).compile().build((e, b) => e ? no(e) : ok(b)));

async function toOwner(c, subject, html, text) {
  await deps.notify(c, { from: '"Packy replies" <' + OWNER + '>', to: OWNER, subject, html, text });
}
function ownerBox(m, extra) {
  return '<p style="font-family:Arial,sans-serif;font-size:14px;color:#0f0f23;">From: <b>' + esc(m.fromName ? m.fromName + ' <' + m.from + '>' : m.from) + '</b><br>Subject: ' + esc(m.subject) +
    '<br>About: ' + esc(m.about) + '</p><p style="font-family:Arial,sans-serif;font-size:14px;background:#f4faf8;border-left:3px solid #00C9A7;padding:8px 12px;white-space:pre-wrap;">' + esc(m.text || '(no text)') + '</p>' + (extra || '');
}

// One reply: what to do with it
// The conversation so far: from Packy's own earlier reply (found in "Packy Sent" by the Message-ID the reader replied to),
// else the questions the reader's mail app quoted from our email
async function earlier(c, m) {
  if (m.inReplyTo) {
    try {
      await c.mailboxOpen(box(c, F.sent));
      const uids = (await c.search({ header: { 'message-id': m.inReplyTo } }, { uid: true })) || [];
      if (uids.length) {
        const f = await c.fetchOne(uids[uids.length - 1], { source: true }, { uid: true });
        const t = f && f.source ? threadFrom((await simpleParser(f.source)).headers) : [];
        if (t.length) return t;
      }
    } catch (e) { log({ step: 'thread_error', err: String(e && e.message).slice(0, 120) }); }
  }
  return quotedQuestions(m.plain);
}

export async function handleOne(c, m, SITE) {
  const why = isAutomatic(m.headers, m.from);
  if (why) { log({ step: 'skip', why }); return F.skipped; }
  const ctxTok = contextFrom(m.inReplyTo, m.references);
  const ctx = { ...askContext(ctxTok, NAMES), from: m.from };
  m.about = ctx.about;
  m.text = newText(m.plain);
  const toMe = async (reason, label) => {
    await toOwner(c, '[Packy] ' + label + ': ' + (m.subject || '(no subject)'), ownerBox(m, '<p style="font-family:Arial,sans-serif;font-size:13px;color:#5a6378;">Packy did not answer this one (' + esc(reason) + '). Reply to the reader from hello@ if it needs an answer.</p>'),
      'From: ' + m.from + '\nSubject: ' + m.subject + '\nAbout: ' + m.about + '\n\n' + m.text + '\n\nPacky did not answer this one (' + reason + ').');
    log({ step: 'owner', why: reason, k: ctxTok && ctxTok.k }); return F.replies;
  };
  if (isThanks(m.text)) { log({ step: 'thanks' }); return F.replies; }
  if (isStop(m.text)) return toMe('asks to stop emails: remove them from trip tips in MailerLite', 'Stop request');
  if (!m.text || m.text.length < 3) return toMe('no new words in the reply', 'Empty reply');
  // a fourth reply in 24 hours from one address goes to the owner
  await c.mailboxOpen(box(c, F.replies));
  const recent = await c.search({ from: m.from, since: new Date(Date.now() - 86400000) }, { uid: true });
  if ((recent || []).length >= PER_SENDER_DAY) return toMe('more than ' + PER_SENDER_DAY + ' replies from this address today', 'Busy reader');

  const { q, trimmed } = questionOf(m.text);
  m.q = q;
  ctx.thread = await earlier(c, m);
  const a = await packy(q, ctx);
  if (!a.ok) return toMe('Packy gave no answer: ' + a.error, 'No answer');
  const flags = [trimmed && 'long reply: Packy read the first 300 characters', a.fallback && 'the AI was not available: this is the matching note as it stands'].filter(Boolean);
  const mail = replyMail(m, a, ctxTok, ctx.about, SITE, ctx.thread);
  const auto = process.env.PACKY_REPLY_MODE === 'send' && !flags.length;
  if (auto) {
    await SMTP().sendMail(mail);
    await c.append(box(c, F.sent), await raw(mail), ['\\Seen']);
    await toOwner(c, '[Packy] Replied: ' + q.slice(0, 60), ownerBox(m, '<p style="font-family:Arial,sans-serif;font-size:13px;">Packy replied:</p>' + mail.html), 'Packy replied to ' + m.from + '.\n\n' + mail.text);
    log({ step: 'sent', k: ctxTok && ctxTok.k, lang: !!a.lang });
    return F.replies;
  }
  // drafts first: save the reply in "Packy Drafts" and send the owner a link to review it
  const ap = await c.append(box(c, F.drafts), await raw(mail), ['\\Seen']);
  if (!ap || !ap.uid) return toMe('the draft could not be saved', 'Draft failed');
  const id = (ap.uidValidity || 0) + '.' + ap.uid;
  const link = SITE + '/api/inbound?a=review&d=' + id + '&s=' + sign(id, process.env.INBOUND_SECRET);
  await toOwner(c, '[Packy draft] ' + q.slice(0, 70), ownerBox(m,
    (flags.length ? '<p style="font-family:Arial,sans-serif;font-size:13px;color:#b23a48;"><b>Check:</b> ' + esc(flags.join('; ')) + '.</p>' : '') +
    '<p style="font-family:Arial,sans-serif;margin:16px 0;"><a href="' + esc(link) + '" style="display:inline-block;background:#E94560;color:#fff;text-decoration:none;font-weight:bold;padding:12px 22px;border-radius:999px;">Review and send</a></p>' +
    '<p style="font-family:Arial,sans-serif;font-size:13px;color:#5a6378;">Packy\'s draft, as the reader would get it:</p>' + mail.html),
    'Packy drafted a reply to ' + m.from + '.\n\nReview and send: ' + link + '\n\n' + mail.text);
  log({ step: 'draft', k: ctxTok && ctxTok.k, flags: flags.length, lang: !!a.lang });
  return F.replies;
}

async function poll(SITE) {
  const c = imap();
  await c.connect();
  const done = [];
  try {
    await ensureFolders(c);
    let lock = await c.getMailboxLock('INBOX');
    const msgs = [];
    try {
      // read or unread: the owner may have opened it in webmail first; handled replies leave the inbox, so what is here is new
      const uids = ((await c.search({ to: PACKY() }, { uid: true })) || []).slice(0, PER_RUN);
      for (const uid of uids) {
        const f = await c.fetchOne(uid, { source: true }, { uid: true });
        msgs.push({ uid, source: f.source });
      }
    } finally { lock.release(); }
    for (const x of msgs) {
      let dest = F.replies;
      try {
        const p = await simpleParser(x.source);
        if (!forPacky(p)) { done.push([x.uid, 'INBOX']); continue; }   // not Packy's: left exactly as it was
        const from = p.from && p.from.value && p.from.value[0] ? p.from.value[0] : {};
        const m = { from: String(from.address || '').toLowerCase(), fromName: from.name || '', subject: p.subject || '', plain: p.text || '',
          messageId: p.messageId || '', inReplyTo: p.inReplyTo || '', references: [].concat(p.references || []), headers: p.headers };
        dest = m.from ? await handleOne(c, m, SITE) : F.skipped;
      } catch (e) {
        log({ step: 'error', err: String(e && e.message).slice(0, 160) });
        dest = F.problems;
        try { await toOwner(c, '[Packy] Could not read a reply', '<p style="font-family:Arial,sans-serif;font-size:14px;">Packy could not read a reply sent to packy@. It is in the "' + F.problems + '" folder of hello@; please answer it yourself.</p>', 'Packy could not read a reply sent to packy@. It is in the "' + F.problems + '" folder of hello@.'); } catch (e2) { /* logged above */ }
      }
      done.push([x.uid, dest]);
    }
    lock = await c.getMailboxLock('INBOX');
    try { for (const [uid, dest] of done) if (dest !== 'INBOX') await c.messageMove(uid, box(c, dest), { uid: true }); } finally { lock.release(); }
  } finally { await c.logout().catch(() => {}); }
  return done.length;
}

// The owner's review page and its two buttons
const page = (title, body) => '<!DOCTYPE html><html><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">' +
  '<title>' + esc(title) + '</title><style>body{font-family:Arial,sans-serif;background:#f4faf8;color:#0f0f23;margin:0;padding:20px 16px}main{max-width:640px;margin:0 auto}' +
  'iframe{width:100%;height:60vh;border:1px solid #d9f0ea;border-radius:12px;background:#fff}button{font:inherit;font-weight:bold;border:0;border-radius:999px;padding:12px 22px;cursor:pointer;margin:6px 6px 0 0}' +
  '.go{background:#E94560;color:#fff}.me{background:#fff;color:#0f0f23;border:1.5px solid #c9d3da}.meta{color:#5a6378;font-size:14px}</style></head><body><main>' + body + '</main></body></html>';
async function withDraft(id, fn) {
  const [validity, uid] = String(id).split('.').map(Number);
  const c = imap(); await c.connect();
  try {
    const lock = await c.getMailboxLock(box(c, F.drafts));
    try {
      if (validity && c.mailbox && Number(c.mailbox.uidValidity) !== validity) return fn(c, null);
      const f = await c.fetchOne(uid, { source: true }, { uid: true }).catch(() => null);
      return await fn(c, f && f.source ? f.source : null, uid);
    } finally { lock.release(); }
  } finally { await c.logout().catch(() => {}); }
}

export default async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('X-Robots-Tag', 'noindex');
  const SECRET = process.env.INBOUND_SECRET;
  const SITE = /^packsmart-[a-z0-9-]+-packsmartapps-projects\.vercel\.app$/.test(String(req.headers.host || '')) ? 'https://' + req.headers.host : LIVE;
  const configured = SECRET && /^packy@/i.test(process.env.PACKY_REPLY_TO || '') && process.env.EMAIL_USER && process.env.EMAIL_PASSWORD;
  const b = req.body && typeof req.body === 'object' ? req.body : {};
  const qs = req.query || {};

  // 1. the scheduled check (GitHub Action)
  if (req.method === 'POST' && req.headers['x-inbound-secret'] !== undefined) {
    if (!SECRET || req.headers['x-inbound-secret'] !== SECRET) return res.status(403).json({ ok: false });
    if (!configured) return res.status(200).json({ ok: true, handled: 0, note: 'not set up yet' });
    try { const n = await poll(SITE); return res.status(200).json({ ok: true, handled: n }); }
    catch (e) { log({ step: 'poll_error', err: String(e && e.message).slice(0, 160) }); return res.status(500).json({ ok: false }); }
  }
  const id = String(qs.d || b.d || ''), sig = String(qs.s || b.s || '');
  if (!/^\d+\.\d+$/.test(id) || !signOk(id, sig, SECRET) || !configured) return res.status(404).send('Not found');

  // 2. the review page (a GET only shows; mail scanners that open the link cannot send)
  if (req.method === 'GET') {
    return withDraft(id, async (c, source) => {
      if (!source) return res.status(200).send(page('Already handled', '<h1>Already handled</h1><p class="meta">This draft was sent or set aside already.</p>'));
      const p = await simpleParser(source);
      const to = p.to && p.to.value && p.to.value[0] ? p.to.value[0].address : '';
      const form = a => '<form method="post" action="/api/inbound" style="display:inline"><input type="hidden" name="a" value="' + a + '"><input type="hidden" name="d" value="' + esc(id) + '"><input type="hidden" name="s" value="' + esc(sig) + '">';
      return res.status(200).send(page('Packy draft', '<h1 style="font-size:22px">Packy\'s draft reply</h1><p class="meta">To: <b>' + esc(to) + '</b><br>Subject: ' + esc(p.subject) + '</p>' +
        '<iframe sandbox="" srcdoc="' + esc(p.html || '<pre>' + esc(p.text) + '</pre>') + '"></iframe><p>' +
        form('send') + '<button class="go" type="submit">Send it</button></form>' + form('self') + '<button class="me" type="submit">I\'ll reply myself</button></form></p>' +
        '<p class="meta">"I\'ll reply myself" sets the draft aside; write to the reader from hello@.</p>'));
    });
  }
  // 3. the buttons
  if (req.method === 'POST' && (b.a === 'send' || b.a === 'self')) {
    return withDraft(id, async (c, source, uid) => {
      if (!source) return res.status(200).send(page('Already handled', '<h1>Already handled</h1><p class="meta">This draft was sent or set aside already.</p>'));
      const p = await simpleParser(source);
      const to = p.to && p.to.value && p.to.value[0] ? p.to.value[0].address : '';
      if (b.a === 'send') {
        if (!to) return res.status(200).send(page('No address', '<h1>No address on this draft</h1>'));
        await SMTP().sendMail({ envelope: { from: OWNER, to }, raw: source });
        await c.messageMove(uid, box(c, F.sent), { uid: true });
        log({ step: 'owner_sent' });
        return res.status(200).send(page('Sent', '<h1>Sent &#10003;</h1><p class="meta">Packy\'s reply went to ' + esc(to) + ' in their thread.</p>'));
      }
      await c.messageMove(uid, box(c, F.skipped), { uid: true });
      log({ step: 'owner_self' });
      return res.status(200).send(page('Set aside', '<h1>Set aside</h1><p class="meta">Reply to ' + esc(to) + ' from hello@packsmartapp.com. The draft is in hello@\'s "' + F.skipped + '" folder.</p>'));
    });
  }
  return res.status(405).send('Method not allowed');
}
