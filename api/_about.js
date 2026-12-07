// Packy about itself (7 Dec 2026, owner's OK on "what next"): "who are you?", "what can you do?", "which languages do
// you speak?", "are you a bot?" get these fixed words, with no AI call, so Packy never promises what it cannot do.
// Only for a short question that is about Packy alone; "who are you, and what's the best way to Kyoto?" still goes to the
// AI (the SYSTEM prompt says who Packy is in one sentence). In another language the AI answers (it is told to say the
// same), since these words are English. Checked by: node tools/about_eval.mjs
const ABOUT_Q = /\b(who|what) (are|r) (you|u)\b|\bare (you|u) (a |an )?(bot|robot|ai|human|real|person|chat ?gpt|gemini)\b|\bwhat can (you|u) do\b|\bwhat do (you|u) (do|know)\b|\b(what|which) languages? (do|can) (you|u)\b|\bdo (you|u) (speak|understand)\b|\bcan (you|u) (speak|answer|reply|talk|understand)\b|\b(your|ur) name\b|\bwho (made|built|created|runs) (you|u)\b|\bhow do (you|u) work\b|\bwhere do (your|ur) answers come from\b|\bintroduce yourself\b|\btell me about yourself\b/i;
// a question about a trip as well goes to the AI
const TRIP = /japan(?!ese)|tokyo|kyoto|osaka|narita|haneda|kansai|sapporo|hiroshima|lost|luggage|bag|phone|sim|money|visa|train|airport|station|hotel|pack|budget|weather|eat|food|yen|cash|ticket|pass\b|onsen|day trip|itinerar/i;

export function isAboutQ(q) {
  const s = String(q || '').trim();
  return s.length <= 90 && ABOUT_Q.test(s) && !TRIP.test(s.replace(/\bjapanese\b/ig, ''));
}

export const ABOUT_TEXT = [
  "I'm **Packy**, PackSmart's Japan travel buddy. I answer from PackSmart's notes, which come from official sources such as JR, the airports, JNTO and Japan's Ministry of Foreign Affairs, each with the date it was checked.",
  "**What I can help with:**",
  "- Trains, airports and stations: getting from the airport to your hotel, passes, IC cards, lockers",
  "- Planning: a day-by-day plan, a budget, what to pack for the season",
  "- Japan's visa rules for your passport, against the official list",
  "- Money, phones and data, etiquette, onsen, and what to do if something goes wrong",
  "**Languages:** ask in your own language and I'll answer in it. For a station you need to find, I add its English sign name.",
  "**What I can't do:** I'm not a visa agent, I can't book anything for you, and I can't see live delays or your bookings. When I show a booking button, it's a partner link. Tap \"Email me this chat\" to keep my answers."
].join('\n');

export const ABOUT_NEXT = ['How do I get from the airport to Tokyo?', 'Do I need a visa for Japan?', 'What should I pack for Japan?'];
