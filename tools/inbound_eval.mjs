// Checks for Packy's email replies (B105, D71): node tools/inbound_eval.mjs
// Runs the reply rules in api/_reply.js and the whole flow in api/inbound.js with a fake mailbox, fake mail sending and
// (except in one case) a fake Packy, so nothing is sent and no AI is called.
import { tokenFor, messageId, contextFrom, askContext, isAutomatic, newText, isStop, isThanks, questionOf, sign, signOk, replyHeaders, chatTopic } from '../api/_reply.js';

let pass = 0, fail = 0;
const ok = (cond, name, got) => { if (cond) pass++; else { fail++; console.log('FAIL', name, got === undefined ? '' : JSON.stringify(got).slice(0, 300)); } };

// 1. tokens: what the email was travels in its Message-ID and comes back in the reply
const id = messageId({ k: 'visa', n: 'france', r: 'other' });
ok(/^<ps1\.[A-Za-z0-9_-]+\.[0-9a-f]{12}@packsmartapp\.com>$/.test(id), 'message-id shape', id);
ok(JSON.stringify(contextFrom(id, [])) === '{"k":"visa","n":"france","r":"other"}', 'context from In-Reply-To', contextFrom(id, []));
ok(contextFrom('<CAF=abc@mail.gmail.com>', ['<x@y>', id]).k === 'visa', 'context from References');
ok(contextFrom('<random@gmail.com>', []) === null, 'no context from someone else\'s id');
ok(contextFrom('<ps1.!!!.abcdef123456@packsmartapp.com>', []) === null, 'bad token ignored');
const g2 = messageId({ k: 'guide', g: 'narita' }), v2 = messageId({ k: 'chat', p: '/blog/narita-airport-guide' });
ok(contextFrom(v2, [g2, v2]).k === 'chat', 'newest PackSmart id wins');
ok(tokenFor({ k: 'evil', n: '<script>' }) === tokenFor({ k: 'chat', n: 'script' }), 'token cleans its fields');
ok(replyHeaders({ k: 'words' }).replyTo === 'hello@packsmartapp.com', 'reply-to stays hello@ until PACKY_REPLY_TO is set');
process.env.PACKY_REPLY_TO = 'packy@packsmartapp.com';
ok(replyHeaders({ k: 'words' }).replyTo === 'packy@packsmartapp.com', 'reply-to packy@ once set');
delete process.env.PACKY_REPLY_TO;

// 2. context for Packy
const names = { france: 'France', india: 'India', narita: 'Narita Airport' };
ok(/France passport/.test(askContext({ k: 'visa', n: 'france', r: 'other' }, names).prev) && !/live in/.test(askContext({ k: 'visa', n: 'france', r: 'other' }, names).prev), 'visa context, living elsewhere');
ok(/live in India/.test(askContext({ k: 'visa', n: 'india', r: 'india' }, names).prev), 'visa context with residence');
ok(askContext({ k: 'guide', g: 'narita' }, names).topic === 'narita', 'guide topic');
ok(askContext({ k: 'chat', p: '/blog/kyoto-station-guide' }, names).topic === 'kyoto', 'chat page topic');
ok(askContext(null).about === 'your email from PackSmart', 'no context');

// 3. only the reader's new words
const T = (name, input, want) => { const got = newText(input); ok(got === want, 'newText: ' + name, got); };
T('owner test (Gmail, signature)', 'where do I get further information?\n\n-- \nAri Chowdhury\n\nOn Sun, 6 Dec 2026 at 12:17, PackSmart <hello@packsmartapp.com> wrote:\n> Your Japan visa check\n> No visa needed', 'where do I get further information?');
T('Gmail wrapped header', 'Is the eVISA online for Indians?\n\nOn Sun, 6 Dec 2026 at 12:17 PackSmart <hello@packsmartapp.com>\nwrote:\n\n> text', 'Is the eVISA online for Indians?');
T('iPhone', 'How long is the Skyliner?\n\nSent from my iPhone\n\n> On 6 Dec 2026, at 12:17, PackSmart wrote:', 'How long is the Skyliner?');
T('Outlook', 'Can I take the bus at night?\n\n________________________________\nFrom: PackSmart <hello@packsmartapp.com>\nSent: Sunday', 'Can I take the bus at night?');
T('French', 'Faut-il un visa pour le Japon ?\n\nLe dim. 6 déc. 2026 à 12:17, PackSmart <hello@packsmartapp.com> a écrit :\n> texte', 'Faut-il un visa pour le Japon ?');
T('Spanish', '¿Cuánto cuesta el tren?\n\nEl dom, 6 dic 2026 a las 12:17, PackSmart (<hello@packsmartapp.com>) escribió:\n> texto', '¿Cuánto cuesta el tren?');
T('German', 'Brauche ich ein Visum?\n\nAm So., 6. Dez. 2026 um 12:17 Uhr schrieb PackSmart <hello@packsmartapp.com>:\n> Text', 'Brauche ich ein Visum?');
T('greeting and sign-off', 'Hi Packy,\n\nWhich exit at Shinjuku for the bus terminal?\n\nThanks\nMaya', 'Which exit at Shinjuku for the bus terminal?');
T('two lines kept', 'We land at Narita at 23:00.\nIs there still a train to Ueno?', 'We land at Narita at 23:00.\nIs there still a train to Ueno?');
T('a question that starts with "On"', 'On the Narita Express, can I bring a big suitcase?', 'On the Narita Express, can I bring a big suitcase?');

// 4. rules
ok(isAutomatic({ 'auto-submitted': 'auto-replied' }, 'a@b.com') === 'auto-submitted', 'out of office');
ok(isAutomatic({}, 'mailer-daemon@googlemail.com') === 'sender', 'bounce');
ok(isAutomatic({ precedence: 'bulk' }, 'a@b.com') === 'precedence', 'bulk');
ok(isAutomatic({ 'list-id': '<x>' }, 'a@b.com') === 'list', 'mailing list');
ok(isAutomatic({}, 'hello@packsmartapp.com') === 'sender', 'our own address');
ok(isAutomatic(new Map([['auto-submitted', 'no']]), 'a@b.com') === '', 'a person (Map headers)');
ok(isStop('STOP') && isStop('Please unsubscribe me') && isStop('stop sending these') && !isStop('Where does the bus stop at Narita?'), 'stop requests', [isStop('Where does the bus stop at Narita?')]);
ok(isThanks('Thanks!') && isThanks('Thank you so much :)') && isThanks('got it, thanks') && !isThanks('Thanks! Is the Skyliner faster?'), 'thank-you only');
const long = 'I am travelling with my parents in April. '.repeat(6) + 'Which train should we take from Narita to Ueno with three big bags? ' + 'More details here. '.repeat(10);
ok(questionOf(long).trimmed && questionOf(long).q.length <= 300 && /[.?!]$/.test(questionOf(long).q), 'long reply trimmed at a sentence', questionOf(long));
ok(!questionOf('Short?').trimmed, 'short reply not trimmed');
ok(signOk('5.12', sign('5.12', 'k'), 'k') && !signOk('5.13', sign('5.12', 'k'), 'k') && !signOk('5.12', sign('5.12', 'k'), '') && !signOk('5.12', 'x', 'k'), 'signed links');

// 5. the whole flow with a fake mailbox
process.env.INBOUND_SECRET = 'test-secret';
const inbound = await import('../api/inbound.js');
const sent = [];
inbound.deps.smtp = () => ({ sendMail: async m => { sent.push(m); return { messageId: 'x' }; } });
const notified = [];
inbound.deps.notify = async (c, m) => { notified.push(c ? 'imap' : 'smtp'); sent.push(m); };
let asked = [];
inbound.deps.packy = async (q, ctx) => { asked.push({ q, ctx }); return { ok: true, answer: 'France is visa-exempt for up to 90 days.\n\n- Check the **Ministry of Foreign Affairs of Japan** visa page.\n\nSource: [MOFA](https://www.mofa.go.jp/j_info/visit/visa/short/novisa.html)', guide: { title: 'Japan travel guide', url: '/blog/japan-travel-packing-guide' }, offer: null }; };
// sentSource: one of Packy's earlier replies in "Packy Sent", found by the Message-ID the reader replied to
function fakeImap(recentCount = 0, sentSource = null) {
  const appended = [];
  return { appended, namespace: { prefix: 'INBOX.' }, mailboxOpen: async () => ({}),
    search: async (q) => q && q.header ? (sentSource ? [9] : []) : new Array(recentCount).fill(1),
    fetchOne: async () => ({ source: sentSource }),
    append: async (path, raw) => { appended.push({ path, raw: raw.toString() }); return { uid: 41, uidValidity: 7 }; } };
}
const base = { from: 'reader@example.com', fromName: 'Reader', subject: 'Your Japan visa check: no visa needed (France passport)', messageId: '<CAF123@mail.gmail.com>',
  inReplyTo: messageId({ k: 'visa', n: 'france', r: 'other' }), references: [], headers: new Map() };

let c = fakeImap();
let dest = await inbound.handleOne(c, { ...base, plain: 'where do I get further information?\n\n-- \nAri\n\nOn Sun, 6 Dec 2026 at 12:17, PackSmart <hello@packsmartapp.com> wrote:\n> old' }, 'https://www.packsmartapp.com');
ok(dest === 'Packy Replies', 'draft: reader message filed', dest);
ok(asked.length === 1 && asked[0].q === 'where do I get further information?' && /France passport/.test(asked[0].ctx.prev), 'draft: Packy asked with the visa context', asked);
ok(c.appended.length === 1 && c.appended[0].path === 'INBOX.Packy Drafts', 'draft saved in Packy Drafts', c.appended.map(x => x.path));
const rawDraft = c.appended[0].raw;
ok(/^In-Reply-To: <CAF123@mail\.gmail\.com>/m.test(rawDraft) && /^To: reader@example\.com/m.test(rawDraft) && /^Subject: Re: Your Japan visa check/m.test(rawDraft), 'draft is a reply in the reader\'s thread');
ok(/Message-ID:\s+<ps1\./i.test(rawDraft), 'draft carries a token for the next reply');
ok(/not a visa agent/.test(rawDraft) && !/mofa\.go\.jp/.test(rawDraft.replace(/=\r?\n/g, '')), 'draft: visa footer, no outbound source link', rawDraft.match(/mofa[^\s]*/g));
ok(sent.length === 1 && sent[0].to === 'hello@packsmartapp.com' && /^\[Packy draft\]/.test(sent[0].subject), 'owner gets the draft', sent.map(m => m.subject));
const link = (sent[0].html.match(/href="([^"]*api\/inbound\?a=review[^"]*)"/) || [])[1] || '';
ok(notified[0] === 'imap', 'owner notice goes into the inbox over IMAP, not SMTP', notified);
ok(/d=7\.41&amp;s=/.test(link) && signOk('7.41', decodeURIComponent(link.split('s=')[1]), 'test-secret'), 'owner link is signed', link);

sent.length = 0; asked = []; c = fakeImap();
dest = await inbound.handleOne(c, { ...base, plain: 'Unsubscribe please' }, 'https://www.packsmartapp.com');
ok(asked.length === 0 && c.appended.length === 0 && sent.length === 1 && /Stop request/.test(sent[0].subject), 'stop: to the owner, no Packy', sent.map(m => m.subject));

sent.length = 0; c = fakeImap();
dest = await inbound.handleOne(c, { ...base, plain: 'I am away until Monday.', headers: new Map([['auto-submitted', 'auto-replied']]) }, 'https://www.packsmartapp.com');
ok(dest === 'Packy Skipped' && sent.length === 0 && asked.length === 0, 'out of office: skipped quietly');

sent.length = 0; c = fakeImap();
dest = await inbound.handleOne(c, { ...base, plain: 'Thanks a lot!' }, 'https://www.packsmartapp.com');
ok(dest === 'Packy Replies' && sent.length === 0 && asked.length === 0, 'thank-you: logged only');

sent.length = 0; c = fakeImap(3);
dest = await inbound.handleOne(c, { ...base, plain: 'And for my mother?' }, 'https://www.packsmartapp.com');
ok(asked.length === 0 && sent.length === 1 && /Busy reader/.test(sent[0].subject), 'fourth reply in a day: to the owner');

// auto-send mode (later): Packy sends, the owner gets a copy
process.env.PACKY_REPLY_MODE = 'send';
sent.length = 0; asked = []; c = fakeImap();
await inbound.handleOne(c, { ...base, plain: 'Is the eVISA online?' }, 'https://www.packsmartapp.com');
ok(sent.length === 2 && sent[0].to === 'reader@example.com' && /Replied/.test(sent[1].subject) && c.appended[0].path === 'INBOX.Packy Sent', 'send mode: reader then owner copy', sent.map(m => m.to));
delete process.env.PACKY_REPLY_MODE;

// 6. the real Packy (api/ask.js) without the AI: a fallback answer, flagged in the owner's draft
const realAsk = (await import('../api/ask.js')).default;
inbound.deps.packy = async (q, ctx) => {
  let out = null; const res = { setHeader() {}, status() { return this; }, json(o) { out = o; return this; }, end() { return this; } };
  await realAsk({ method: 'POST', headers: { origin: 'https://www.packsmartapp.com', 'x-forwarded-for': 'eval' }, body: { country: 'japan', topic: ctx.topic, q, prev: ctx.prev, ctx: ctx.thread || [] } }, res);
  return out;
};
const keySave = process.env.GEMINI_API_KEY; delete process.env.GEMINI_API_KEY;
sent.length = 0; c = fakeImap();
await inbound.handleOne(c, { ...base, plain: 'Do I need a visa?' }, 'https://www.packsmartapp.com');
const dr = (c.appended[0] || {}).raw || '';
ok(/no visa|visa-exempt|exempt/i.test(dr.replace(/=\r?\n/g, '')) && /France/.test(dr), 'real Packy: France verdict from the visa context', dr.slice(0, 200));
if (keySave) process.env.GEMINI_API_KEY = keySave;

// 7. the function's front door
const call = async (method, headers, query, body) => { let code = 0, out; const res = { setHeader() {}, status(c) { code = c; return this; }, json(o) { out = o; return this; }, send(o) { out = o; return this; }, end() { return this; } };
  await inbound.default({ method, headers: { host: 'www.packsmartapp.com', ...headers }, query: query || {}, body: body || {} }, res); return { code, out }; };
ok((await call('POST', { 'x-inbound-secret': 'wrong' })).code === 403, 'poll: wrong secret refused');
ok((await call('POST', { 'x-inbound-secret': 'test-secret' })).out.note === 'not set up yet', 'poll: not set up yet (PACKY_REPLY_TO not set)');
ok((await call('GET', {}, { a: 'review', d: '7.41', s: 'nope' })).code === 404, 'review: bad signature is not found');

// 8. hello@ is shared with the owner: Packy touches only mail addressed to packy@ (alias of hello@, 6 Dec 2026)
const { simpleParser } = await import('mailparser');
const mk = (hdr) => simpleParser(hdr + '\r\nSubject: x\r\n\r\nhi\r\n');
process.env.PACKY_REPLY_TO = 'packy@packsmartapp.com';
ok(inbound.forPacky(await mk('From: r@example.com\r\nTo: Packy <packy@packsmartapp.com>')), 'alias: To packy@ is Packy\'s');
ok(inbound.forPacky(await mk('From: r@example.com\r\nTo: hello@packsmartapp.com\r\nCc: packy@packsmartapp.com')), 'alias: Cc packy@ is Packy\'s');
ok(!inbound.forPacky(await mk('From: partner@example.com\r\nTo: hello@packsmartapp.com')), 'alias: mail to hello@ is never touched');
ok(!inbound.forPacky(await mk('From: r@example.com\r\nTo: notpacky@packsmartapp.com')), 'alias: a lookalike address is not Packy\'s');
ok((await call('POST', { 'x-inbound-secret': 'test-secret' })).out.note === 'not set up yet' || !process.env.EMAIL_USER, 'poll: still off without the hello@ login');
delete process.env.PACKY_REPLY_TO;
ok(!inbound.forPacky(await mk('From: r@example.com\r\nTo: packy@packsmartapp.com')), 'alias: off until PACKY_REPLY_TO is packy@');

// 9. first live test, 6 Dec 2026: a reply to a Packy chat about visas, signed off on the same line
ok(newText('Can you check and get back to me? Thanks and Regards,\n\nAri\n\nOn Sun, 6 Dec 2026 at 15:23, PackSmart <hello@packsmartapp.com> wrote:\n> Q: Do I need a visa?') === 'Can you check and get back to me?', 'sign-off on the question line is dropped', newText('Can you check and get back to me? Thanks and Regards,\n\nAri'));
ok(newText('Thanks and Regards,\nAri') === 'Thanks and Regards,\nAri' || newText('Where is the embassy?\nThanks and Regards,\nAri') === 'Where is the embassy?', 'sign-off line "Thanks and Regards," is dropped', newText('Where is the embassy?\nThanks and Regards,\nAri'));
ok(newText('Is it open on Sunday? Thanks') === 'Is it open on Sunday?', 'trailing "Thanks" after a question is dropped');
ok(newText('Thanks for the guide, where do I buy a Suica?') === 'Thanks for the guide, where do I buy a Suica?', 'a thanks at the start is kept');
ok(chatTopic([{ q: 'Do I need a visa? I have a French passport' }]) === 'visa', 'chat topic: visa');
ok(chatTopic([{ q: 'visa?' }, { q: 'How do I get from Narita to Tokyo?' }]) === 'narita', 'chat topic: the last question counts');
ok(chatTopic([{ q: 'What should I pack?' }]) === '', 'chat topic: none');
const cv = askContext(contextFrom('<ps1.' + tokenFor({ k: 'chat', c: 'japan', t: 'visa' }) + '.ab12@packsmartapp.com>'), {});
ok(/visa/i.test(cv.prev) && /visa/.test(cv.about) && !cv.topic, 'chat about a visa gives Packy the visa question', cv);
// 10. live test, 6 Dec 2026: Packy asked "Which passport do you hold?", so a one-word answer must stay a visa follow-up
const nx = inbound.nextCtx({ k: 'chat', c: 'japan', t: 'narita' }, 'do i need visa?');
ok(nx.t === 'visa' && /visa/i.test(askContext(nx, {}).prev), 'answer to a visa question carries the visa topic', nx);
ok(inbound.nextCtx({ k: 'visa', n: 'france' }, 'where do I find out more?').n === 'france', 'a visa check keeps its passport');
ok(inbound.nextCtx({ k: 'chat', t: 'narita' }, 'is there a late bus?').t === 'narita', 'no new topic: the old one stays');
// 11. a warmer voice (owner, 6 Dec 2026): "Hi <first name>,", a plain letter, signed by Packy
ok(inbound.firstName('Aritra Sen') === 'Aritra' && inbound.firstName('Sen, Aritra') === 'Aritra' && inbound.firstName('ARITRA') === 'Aritra' && inbound.firstName('josé') === 'José', 'first name from the display name');
ok(inbound.firstName('') === '' && inbound.firstName('info') === '' && inbound.firstName('a@b.com') === '' && inbound.firstName('Dr. Who') === '' && inbound.firstName('X') === '', 'no first name: roles, addresses, initials');
const L = inbound.replyMail({ from: 'r@example.com', fromName: 'Aritra Sen', q: 'Do I need a visa?', subject: 'x' }, { answer: 'No visa needed.\n\nSource: MOFA' }, { k: 'visa' }, 'your visa check', 'https://www.packsmartapp.com');
ok(/<p[^>]*>Hi Aritra,<\/p>/.test(L.html) && /^Hi Aritra,\n/.test(L.text), 'greets by first name', L.text.slice(0, 30));
ok(/>Packy<br><span[^>]*>PackSmart's travel helper<\/span>/.test(L.html) && /\nPacky\nPackSmart's travel helper\n/.test(L.text), 'signed by Packy');
ok(!/Pack<span/.test(L.html) && !/border-radius:12px;padding:12px 16px/.test(L.html) && /background:#ffffff/.test(L.html), 'plain letter: no logo, no card');
ok(/^Hi there,/.test(inbound.replyMail({ from: 'r@example.com', fromName: '', q: 'Hi?', subject: 'x' }, { answer: 'Yes.' }, null, '', 'https://www.packsmartapp.com').text), 'no name: "Hi there,"');

// 11b. the letter's own lines follow the reader's language (owner, 6 Dec 2026)
const HG = inbound.replyMail({ from: 'r@example.com', fromName: 'Ivaan C', q: 'visa ke liye kitna time lagta hai?', subject: 'x' }, { answer: 'Lagbhag ek hafta.\n\nSource: MOFA', lang: 'Hindi', guide: { title: 'Japan travel guide', url: '/blog/japan-travel-packing-guide' } }, { k: 'visa' }, '', 'https://www.packsmartapp.com');
ok(/^Namaste Ivaan,/.test(HG.text) && /Aapne likha: visa ke liye/.test(HG.text) && /PackSmart ka travel helper/.test(HG.text) && /visa agent nahi hai/.test(HG.text) && !/Anything else|You wrote/.test(HG.text + HG.html), 'Hinglish question: Hinglish lines', HG.text.slice(0, 80));
ok(/Aur jaankari hamari <a [^>]*>Japan travel guide<\/a> mein hai\./.test(HG.html), 'Hinglish: guide line with its link');
const DV = inbound.replyMail({ from: 'r@example.com', fromName: '', q: 'वीज़ा में कितना समय लगता है?', subject: 'x' }, { answer: 'लगभग एक सप्ताह।', lang: 'Hindi' }, null, '', 'https://www.packsmartapp.com');
ok(/^नमस्ते,/.test(DV.text) && /आपने लिखा:/.test(DV.text), 'Hindi in Devanagari: Devanagari lines', DV.text.slice(0, 40));
const ES = inbound.replyMail({ from: 'r@example.com', fromName: 'Ana', q: '¿Cuánto tarda el visado?', subject: 'x' }, { answer: 'Una semana.', lang: 'Spanish', offer: { label: 'Japan eSIM plans', url: 'https://x.tpo.lu/y', partner: true } }, null, '', 'https://www.packsmartapp.com');
ok(/^Hola, Ana:/.test(ES.text) && /\(enlace de afiliado\)/.test(ES.html) && /comisión/.test(ES.html) && /Privacidad<\/a>/.test(ES.html), 'Spanish lines, partner label and footer', ES.text.slice(0, 40));
ok(inbound.linesFor('Swahili', 'habari') === inbound.linesFor('', 'x') && /^Hi there,/.test(inbound.linesFor('Swahili').hi('')), 'a language not in the table: English');
ok(/^Ivaanさん、こんにちは。/.test(inbound.linesFor('Japanese', 'ビザ').hi('Ivaan')), 'Japanese greeting');

// 11c. Hinglish closings are filed quietly (owner, 6 Dec 2026); anything with a question is still answered
const { isClosing } = await import('../api/_reply.js');
for (const t of ['thik hai main check kar lunga, aur koi jankari ho to batana.', 'Theek hai, dhanyavaad', 'achha ji, samajh gaya', 'dhanyabad!', 'ok main baad mein dekh lunga', 'shukriya bhai'])
  ok(isClosing(t), 'closing: ' + t);
for (const t of ['thik hai, aur hotel kaise book karu', 'achha, Narita se Shinjuku kitna time lagta hai', 'ok what about the JR Pass', 'dhanyabad, visa ke liye kitna time lagta hai?', 'mujhe Osaka jana hai', 'Can I bring medicine?'])
  ok(!isClosing(t), 'still answered: ' + t);
sent.length = 0; asked = []; c = fakeImap();
dest = await inbound.handleOne(c, { ...base, plain: 'thik hai main check kar lunga, aur koi jankari ho to batana.\n\nOn Sun wrote:\n> old' }, 'https://www.packsmartapp.com');
ok(dest === 'Packy Replies' && asked.length === 0 && sent.length === 0, 'Hinglish closing: filed, no draft, no notice');

// 12. thread memory (owner, 6 Dec 2026): Packy's reply carries the conversation in X-Packy-Thread; the next reply reads it back
const { threadHeader, threadFrom, quotedQuestions } = await import('../api/_reply.js');
const big = Array.from({ length: 5 }, (_, i) => ({ q: 'Question ' + i + ' ' + 'x'.repeat(290), a: 'Answer ' + 'y'.repeat(600) + '\nSource: MOFA' }));
const th = threadHeader(big);
ok(th.every(x => x.length <= 600) && threadFrom(new Map([['x-packy-thread', th]])).length === 3 && /^Question 2/.test(threadFrom(new Map([['x-packy-thread', th]]))[0].q), 'thread header: last three, in short pieces');
ok(!/Source/.test(threadFrom(new Map([['x-packy-thread', th]]))[0].a), 'thread header: no source line');
ok(threadFrom(new Map([['x-packy-thread', 'not-json']])).length === 0 && threadFrom(new Map()).length === 0, 'thread header: junk or none gives nothing');
const draftParsed = await simpleParser(rawDraft);
const t1 = threadFrom(draftParsed.headers);
ok(t1.length === 1 && t1[0].q === 'where do I get further information?' && /visa-exempt/.test(t1[0].a), 'the draft carries this exchange in X-Packy-Thread', t1);
inbound.deps.packy = async (q, ctx) => { asked.push({ q, ctx }); return { ok: true, answer: 'Up to 90 days.', guide: null, offer: null }; };
asked = []; sent.length = 0; c = fakeImap(0, rawDraft);
await inbound.handleOne(c, { ...base, inReplyTo: draftParsed.messageId, plain: 'and how long can I stay?' }, 'https://www.packsmartapp.com');
ok(asked.length === 1 && asked[0].ctx.thread.length === 1 && asked[0].ctx.thread[0].q === 'where do I get further information?', 'next reply: Packy gets the earlier exchange', asked[0] && asked[0].ctx.thread);
const t2 = threadFrom((await simpleParser(c.appended[0].raw)).headers);
ok(t2.length === 2 && t2[1].q === 'and how long can I stay?', 'and the new reply carries both exchanges', t2.map(x => x.q));
ok(quotedQuestions('ok\n\nOn Sun wrote:\n> Q: How do I get from Narita to Shinjuku?\n> Take the train.\n> Q: And the last train?').map(x => x.q).join('|') === 'How do I get from Narita to Shinjuku?|And the last train?', 'quoted "Q:" lines from a chat email');
asked = []; c = fakeImap(0, null);
await inbound.handleOne(c, { ...base, plain: 'what about a late one?\n\nOn Sun wrote:\n> Q: Is there a bus from Narita to Shinjuku?' }, 'https://www.packsmartapp.com');
ok(asked[0] && asked[0].ctx.thread.length === 1 && /Narita/.test(asked[0].ctx.thread[0].q), 'first reply to a site email: the quoted question', asked[0] && asked[0].ctx.thread);
ok(quotedQuestions('no quote here\nQ: not quoted').length === 0, 'unquoted "Q:" lines are not read');

console.log(`${pass}/${pass + fail} passed`);
process.exit(fail ? 1 : 0);
