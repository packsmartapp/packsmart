// Packy answers email replies (B105, D71, 6 Dec 2026): the small pieces both api/email-chat.js (sending) and api/inbound.js
// (reading replies) use. No network here, so tools/inbound_eval.mjs can test every rule.
//
// How a reply finds its context without us storing anything: every email we send gets a Message-ID that carries a short
// token (what the email was: a visa check for a French passport, the Narita Pocket Guide, a Packy chat on a page). A
// reader's mail app quotes that Message-ID back in In-Reply-To and References, so Packy knows what the reply is about.
// The token holds only what the email itself showed the reader (never their questions or address).
import { randomBytes, createHmac, timingSafeEqual } from 'crypto';

// Replies go to packy@ once the owner has made that mailbox and set PACKY_REPLY_TO in Vercel; until then, to hello@ as before.
export const REPLY_TO = () => process.env.PACKY_REPLY_TO || 'hello@packsmartapp.com';
export const REPLIES_ON = () => /^packy@/i.test(process.env.PACKY_REPLY_TO || '');

const KINDS = ['chat', 'words', 'budget', 'checklist', 'winter', 'carryon', 'roadtrip', 'cruise', 'guide', 'visa', 'sakura', 'plan', 'reply'];
const clean = (v, n = 40) => String(v == null ? '' : v).toLowerCase().replace(/[^a-z0-9\/-]/g, '').slice(0, n);

export function tokenFor(ctx) {
  const c = { k: KINDS.includes(ctx && ctx.k) ? ctx.k : 'chat' };
  for (const f of ['c', 'p', 'g', 'n', 'r', 'd', 't']) if (ctx && ctx[f]) c[f] = clean(ctx[f], f === 'p' ? 80 : 40);
  return Buffer.from(JSON.stringify(c), 'utf8').toString('base64url');
}
export function messageId(ctx) {
  return '<ps1.' + tokenFor(ctx) + '.' + randomBytes(6).toString('hex') + '@packsmartapp.com>';
}
// headers for every email we send to a reader
export function replyHeaders(ctx) { return { replyTo: REPLY_TO(), messageId: messageId(ctx) }; }

// the context of a reply: the newest PackSmart Message-ID in In-Reply-To or References
export function contextFrom(inReplyTo, references) {
  const ids = [].concat(inReplyTo || [], references || []).join(' ');
  const all = [...ids.matchAll(/<?ps1\.([A-Za-z0-9_-]+)\.[0-9a-f]+@packsmartapp\.com>?/g)];
  for (const m of all.reverse()) {
    try {
      const c = JSON.parse(Buffer.from(m[1], 'base64url').toString('utf8'));
      if (c && KINDS.includes(c.k)) return c;
    } catch (e) { /* not ours */ }
  }
  return null;
}

// What the reply is about, as a "previous question" for Packy (follow-ups like "where do I get further information?")
const PAGE_TOPIC = [[/narita/, 'narita'], [/haneda/, 'haneda'], [/kansai-airport|kix/, 'kix'], [/new-chitose/, 'new-chitose'], [/sapporo|otaru|hakodate|snow-festival/, 'sapporo'],
  [/shinjuku/, 'shinjuku'], [/shibuya/, 'shibuya'], [/ueno|asakusa/, 'ueno'], [/tokyo/, 'tokyo'], [/kyoto|nara|inari/, 'kyoto'], [/osaka/, 'osaka']];
// What a Packy chat was about, as one word for the chat email's Message-ID (never the question itself): its last question
export function chatTopic(items) {
  const q = String((items && items.length && items[items.length - 1].q) || '').toLowerCase();
  if (/\bvisa|passport|evisa|immigration|visa-free|entry (rules|requirements)/.test(q)) return 'visa';
  for (const [re, t] of PAGE_TOPIC) if (re.test(q)) return t;
  return '';
}
export function askContext(c, names) {
  const out = { topic: '', prev: '', about: 'your email from PackSmart', country: 'japan' };
  if (!c) return out;
  // (B311) a Thailand chat or a Bangkok airport guide's email: Thailand's Packy answers the reply
  if (c.c === 'thailand' || (c.k === 'guide' && /^(bkk|dmk|hkt|cnx)$/.test(c.g || ''))) {
    out.country = 'thailand';
    if (c.k === 'guide') { out.prev = 'About the ' + ((names && names[c.g]) || c.g) + ' Pocket Guide.'; out.about = 'the ' + ((names && names[c.g]) || c.g) + ' Pocket Guide'; }
    else if (c.k === 'budget') { out.prev = 'About my Thailand trip budget.'; out.about = 'your Thailand trip budget'; }   // B312
    else if (c.k === 'visa') { out.prev = 'Do I need a visa for Thailand?' + (c.n && names && names[c.n] ? ' I have a ' + names[c.n] + ' passport.' : ''); out.about = 'your Thailand visa check'; }   // B314
    else if (c.t === 'visa') { out.prev = 'Do I need a visa for Thailand?'; out.about = 'your Packy chat about a Thailand visa'; }
    else out.about = 'your Packy chat about Thailand';
    return out;
  }
  // (B345) the South Korea visa check's email: South Korea's Packy answers the reply
  if (c.c === 'korea') {
    out.country = 'korea';
    if (c.k === 'visa') { out.prev = 'Do I need a visa or a K-ETA for South Korea?' + (c.n && names && names[c.n] ? ' I have ' + (/^[AEIOU]/.test(names[c.n]) ? 'an ' : 'a ') + names[c.n] + ' passport.' : ''); out.about = 'your South Korea visa check'; }
    else if (c.k === 'budget') { out.prev = 'About my South Korea trip budget.'; out.about = 'your South Korea trip budget'; }   // B347
    else out.about = 'your Packy chat about South Korea';
    return out;
  }
  const nm = (k) => (names && names[k]) || k;
  if (c.k === 'visa' && c.n) {
    out.prev = 'Do I need a visa for Japan? I have a ' + nm(c.n) + ' passport' + (c.r && c.r !== 'other' ? ' and I live in ' + nm(c.r) : '') + '.';
    out.about = 'your Japan visa check (' + nm(c.n) + ' passport)';
  } else if (c.k === 'guide' && c.g) {
    out.topic = c.g; out.prev = 'About the ' + nm(c.g) + ' Pocket Guide.'; out.about = 'the ' + nm(c.g) + ' Pocket Guide';
  } else if (c.k === 'budget') { out.prev = 'About my Japan trip budget.'; out.about = 'your Japan trip budget';
  } else if (c.k === 'checklist') { out.prev = 'About my trip checklist' + (c.d ? ' for ' + c.d : '') + '.'; out.about = 'your trip checklist';
  } else if (c.k === 'winter') { out.prev = 'About my winter packing list for Japan.'; out.about = 'your winter packing list';
  } else if (c.k === 'cruise') { out.prev = 'About my cruise packing list.'; out.about = 'your cruise packing list';
  } else if (c.k === 'roadtrip') { out.prev = 'About my road trip packing list.'; out.about = 'your road trip packing list';
  } else if (c.k === 'carryon') { out.prev = 'About my carry-on packing list.'; out.about = 'your carry-on packing list';
  } else if (c.k === 'sakura') { out.prev = 'About the cherry blossoms in Japan in spring 2027.'; out.about = 'your cherry blossom bloom table';
  } else if (c.k === 'plan') { out.prev = 'About my trip plan' + (c.d ? ' for ' + c.d : '') + '.'; out.about = 'your trip plan';   // the home page planner (B186)
  } else if (c.k === 'words') { out.prev = 'About Japanese words for travellers.'; out.about = 'your Japanese words';
  } else if (c.k === 'chat' || c.k === 'reply') {
    if (c.t === 'visa') {
      out.prev = 'Do I need a visa for Japan?'; out.about = 'your Packy chat about a Japan visa';
    } else {
      for (const [re, t] of PAGE_TOPIC) if (re.test(c.p || '') || re.test(c.t || '')) { out.topic = t; break; }
      if (c.t) out.topic = c.t;
      out.about = 'your Packy chat';
    }
  }
  return out;
}

// Automatic mail never gets an answer (no loops with out-of-office replies, bounces or lists)
export function isAutomatic(headers, from) {
  const h = k => String((headers && (headers.get ? headers.get(k) : headers[k])) || '').toLowerCase();
  const addr = String(from || '').toLowerCase();
  if (/^(mailer-daemon|postmaster|no-?reply|do-?not-?reply|bounce[s]?)[@+]/.test(addr) || /@packsmartapp\.com$/.test(addr)) return 'sender';
  const auto = h('auto-submitted');
  if (auto && auto !== 'no') return 'auto-submitted';
  if (/bulk|junk|list|auto_reply/.test(h('precedence'))) return 'precedence';
  if (h('x-autoreply') || h('x-autorespond') || h('x-auto-response-suppress') === 'all') return 'autoreply';
  if (h('list-id') || h('list-unsubscribe')) return 'list';
  if (/^multipart\/report/.test(h('content-type'))) return 'report';
  return '';
}

// Only the reader's new words: drop the quoted email, the signature and the greeting
const QUOTE_HEAD = [
  /^on\b[\s\S]{0,200}?\bwrote:?\s*$/i, /^le\b[\s\S]{0,200}?a écrit\s*:?\s*$/i, /^am\b[\s\S]{0,200}?schrieb\b[\s\S]{0,80}:?\s*$/i,
  /^el\b[\s\S]{0,200}?escribió:?\s*$/i, /^em\b[\s\S]{0,200}?escreveu:?\s*$/i, /^il\b[\s\S]{0,200}?ha scritto:?\s*$/i,
  /^op\b[\s\S]{0,200}?schreef\b[\s\S]{0,80}:?\s*$/i, /^-{2,}\s*(original message|forwarded message)/i, /^_{5,}\s*$/,
  /^from:\s.+/i, /^sent from my\b/i, /^get outlook for\b/i, /^-- ?$/,
];
export function newText(text) {
  const lines = String(text || '').replace(/\r/g, '').split('\n');
  let end = lines.length;
  for (let i = 0; i < lines.length; i++) {
    const l = lines[i].trim(), two = (l + ' ' + (lines[i + 1] || '').trim()).trim();
    if (/^>/.test(l)) { end = i; break; }
    if (QUOTE_HEAD.some(re => re.test(l)) || (/^(on|le|am|el|em|il|op)\b/i.test(l) && QUOTE_HEAD.slice(0, 7).some(re => re.test(two)))) { end = i; break; }
  }
  let keep = lines.slice(0, end).map(l => l.trim());
  // greeting first line ("Hi Packy," / "Hello,") and sign-off at the end ("Thanks", "Regards", a name)
  while (keep.length && !keep[0]) keep.shift();
  if (keep.length > 1 && /^(hi|hello|hey|dear|namaste|hola|bonjour|hallo|ciao|olá|ola)\b[^.?!]{0,30}[,!]?$/i.test(keep[0])) keep.shift();
  while (keep.length && !keep[keep.length - 1]) keep.pop();
  const OFF = /\s*\b(thanks?( a lot| so much)?( and| &)?( (best|kind|warm))? regards|best regards|kind regards|warm regards|regards|many thanks|thanks? (you|u)( so much)?|thanks|thx|cheers)[,.! ]*$/i;
  if (keep.length && /[?.!]\s/.test(keep[keep.length - 1]) && OFF.test(keep[keep.length - 1])) keep[keep.length - 1] = keep[keep.length - 1].replace(OFF, '').trim();
  for (let n = 0; n < 3 && keep.length > 1; n++) {
    const last = keep[keep.length - 1];
    if (/^(thanks?( you)?|thank you( so much)?|thanks?( and| &) (best |kind |warm )?regards|cheers|regards|best( regards)?|kind regards|warm regards|many thanks|thx|ty|br|dhanyavaad|gracias|merci|danke)[,.! ]*$/i.test(last)
      || (/^[A-Z][\w.'-]*( [A-Z][\w.'-]*){0,2}$/.test(last) && keep.length > 1 && /^(thanks?|thank you|cheers|regards|best|kind regards|warm regards|many thanks)\b/i.test(keep[keep.length - 2] || ''))) keep.pop();
    else if (/^[A-Z][\w.'-]*( [A-Z][\w.'-]*){0,2}$/.test(last) && keep.length > 1 && !/[?.!]$/.test(last) && keep[keep.length - 2] === '') keep.pop();
    else break;
    while (keep.length && !keep[keep.length - 1]) keep.pop();
  }
  if (keep.length && /[?.!]\s/.test(keep[keep.length - 1]) && OFF.test(keep[keep.length - 1])) keep[keep.length - 1] = keep[keep.length - 1].replace(OFF, '').trim();
  return keep.join('\n').replace(/\n{3,}/g, '\n\n').trim();
}

// "stop", "unsubscribe", "remove me": never answered by Packy; the owner handles it (privacy policy: "or by replying stop")
export function isStop(text) {
  return /^\W*(stop|unsubscribe|remove me|opt ?out|no more emails?|cancel)\b/i.test(String(text || '').trim())
    || /\b(unsubscribe|stop (sending|emailing)|remove me from|don'?t email me|delete my (email|data))\b/i.test(String(text || ''));
}

// What Packy is asked: the new words, one line, at most 300 characters (the same limit as the chat box)
export function questionOf(text) {
  const t = String(text || '').replace(/\s+/g, ' ').trim();
  if (t.length <= 300) return { q: t, trimmed: false };
  const cut = t.slice(0, 300), stop = Math.max(cut.lastIndexOf('? '), cut.lastIndexOf('. '), cut.lastIndexOf('! '));
  return { q: (stop > 120 ? cut.slice(0, stop + 1) : cut).trim(), trimmed: true };
}

// Signed links in the owner's draft email ("Send it" / "I'll reply myself"): only someone with the link can act on a draft
export function sign(id, secret) { return createHmac('sha256', String(secret || '')).update('draft:' + id).digest('base64url').slice(0, 32); }
export function signOk(id, sig, secret) {
  if (!secret || !sig) return false;
  const a = Buffer.from(sign(id, secret)), b = Buffer.from(String(sig));
  return a.length === b.length && timingSafeEqual(a, b);
}

// A reply that only says thank you: no answer and no email to the owner (it is logged)
export function isThanks(text) {
  return /^\W*(thanks?|thank you|thank u|thx|ty|cheers|great|perfect|awesome|got it|ok(ay)?|noted|dhanyavaad|shukriya|gracias|merci|danke|arigato|arigatou)\b[\w\s,.!'\u2019:)(-]{0,40}$/i.test(String(text || '').trim())
    && !/\?/.test(String(text || ''));
}
// Hinglish closings (owner, 6 Dec 2026, after "thik hai main check kar lunga, aur koi jankari ho to batana." got a full
// answer): a short reply with no question that opens with "thik hai", "achha", "dhanyabad"... or says "I'll check" is filed
// quietly like a thank-you. Anything with a question word (kya, kaise, kitna, kab, kahan...) is still answered.
const HG_OPEN = /^\W*(th?ee?k hai|thik h|achh?a|acha|accha|ok(ay)?|haan|ha ji|ji|dhanya?[bv]aa?d|shukriya|bahut (badhiya|accha|achha)|badhiya|samajh (gaya|gayi|gaye)|koi baat nahi|perfect|great)\b/i;
const HG_LATER = /\b(check kar (lunga|lungi|lenge|loonga|loongi)|dekh (lunga|lungi|lenge|loonga)|baad mein (dekh|check|bata)|main dekhta|main dekhti)\b/i;
const HG_ASK = /\?|\b(kya|kaise|kaisa|kaisi|kitn[aei]|kab|kahan?|kaun|kyun|kyon|kis|kidhar|what|how|where|when|which|why|can i|is there|do i)\b/i;
export function isClosing(text) {
  const t = String(text || '').trim();
  return t.length > 0 && t.length <= 140 && !HG_ASK.test(t) && (HG_OPEN.test(t) || HG_LATER.test(t));
}

// Thread memory (owner, 6 Dec 2026, "do 2 and 3"): Packy remembers the conversation it is answering, so "and how long can
// I stay?" after a visa answer makes sense. Packy's own replies carry the last three exchanges (the reader's questions and
// Packy's answers, both already in the email's body) in a hidden header, X-Packy-Thread, in 600-character pieces so no
// header line gets too long; the next reply finds that email in "Packy Sent" by its Message-ID and reads them back.
// Context only: ask.js never takes facts from it.
export const THREAD_HEADER = 'X-Packy-Thread';
export function threadHeader(items) {
  const keep = (items || []).filter(x => x && x.q).slice(-3)
    .map(x => ({ q: String(x.q).slice(0, 300), a: String(x.a || '').replace(/\n?\s*Source:[\s\S]*$/i, '').trim().slice(0, 500) }));
  const s = Buffer.from(JSON.stringify(keep), 'utf8').toString('base64url');
  const out = [];
  for (let i = 0; i < s.length; i += 600) out.push(s.slice(i, i + 600));
  return out;
}
export function threadFrom(headers) {
  try {
    const v = headers && headers.get ? headers.get(THREAD_HEADER.toLowerCase()) : null;
    if (!v) return [];
    const s = [].concat(v).map(x => String(x && x.text || x).replace(/\s+/g, '')).join('');
    const j = JSON.parse(Buffer.from(s, 'base64url').toString('utf8'));
    return Array.isArray(j) ? j.filter(x => x && typeof x.q === 'string' && x.q).slice(-3).map(x => ({ q: x.q.slice(0, 300), a: String(x.a || '').slice(0, 500) })) : [];
  } catch (e) { return []; }
}
// A first reply to an email from the site: the questions the reader quoted, where the mail app quotes the text version
// ("> Q: ..." in a Packy chat email, "> You wrote: ..." in one of Packy's replies). Best effort; the last two.
export function quotedQuestions(text) {
  const out = [];
  for (const l of String(text || '').replace(/\r/g, '').split('\n')) {
    if (!/^\s*>/.test(l)) continue;
    const m = l.replace(/^[\s>]+/, '').match(/^(?:Q|You wrote):\s*(.{5,300})$/);
    if (m) out.push({ q: m[1].trim() });
  }
  return out.slice(-2);
}
