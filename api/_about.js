// Packy about itself (7 Dec 2026, owner's OK on "what next"): "who are you?", "what can you do?", "which languages do
// you speak?", "are you a bot?" get these fixed words, with no AI call, so Packy never promises what it cannot do.
// Only for a short question that is about Packy alone; "who are you, and what's the best way to Kyoto?" still goes to the
// AI (the SYSTEM prompt says who Packy is in one sentence). In another language the AI answers (it is told to say the
// same), since these words are English. Checked by: node tools/about_eval.mjs
const ABOUT_Q = /\b(who|what) (are|r) (you|u)\b|\bare (you|u) (a |an )?(bot|robot|ai|human|real|person|chat ?gpt|gemini)\b|\bwhat can (you|u) do\b|\bwhat do (you|u) (do|know)\b|\b(what|which) languages? (do|can) (you|u)\b|\bdo (you|u) (speak|understand)\b|\bcan (you|u) (speak|answer|reply|talk|understand)\b|\b(your|ur) name\b|\bwho (made|built|created|runs) (you|u)\b|\bhow do (you|u) work\b|\bwhere do (your|ur) answers come from\b|\bintroduce yourself\b|\btell me about yourself\b/i;
// a question about a trip as well goes to the AI
const TRIP = /japan(?!ese)|tokyo|kyoto|osaka|narita|haneda|kansai|sapporo|hiroshima|lost|luggage|bag|phone|sim|money|visa|train|airport|station|hotel|pack|budget|weather|eat|food|yen|cash|ticket|pass\b|onsen|day trip|itinerar/i;

// 8 Dec 2026 (owner): "how can you help me with a trip?" got a generic AI line with no planner or budget calculator.
// A "how can you help" question counts as a question about Packy even when it names a trip to Japan.
const HELP_Q = /\b(how|what) (can|could|will|do) (you|u) help\b|\bwhat can (you|u) help (me |us )?with\b|\bhow (do|can|should) (i|we) use (you|u|packy|this)\b|\bwhat (are|r) (you|u) (good )?for\b|\bhow (are|can) (you|u) (be )?useful\b|\b(can|could) (you|u) help (me|us)\??$/i;
const TRIP_WORDS = /\b(a |my |our |the )?(japan |japanese )?(trip|holiday|vacation|visit|travel|journey)( to japan| in japan)?\b|\b(in|for|to|about|with) japan\b|\bplan(ning)?\b/ig;

export function isAboutQ(q) {
  const s = String(q || '').trim();
  if (s.length > 90) return false;
  if (HELP_Q.test(s)) return !TRIP.test(s.replace(TRIP_WORDS, ' ').replace(/\bjapanese\b|\bpacky\b/ig, ''));
  return ABOUT_Q.test(s) && !TRIP.test(s.replace(/\bjapanese\b/ig, ''));
}

export const ABOUT_TEXT = [
  "I'm **Packy**, PackSmart's Japan travel buddy. I answer from PackSmart's notes, which come from official sources such as JR, the airports, JNTO and Japan's Ministry of Foreign Affairs, each with the date it was checked.",
  "**What I can help with:**",
  "- Trains, airports and stations: getting from the airport to your hotel, passes, IC cards, lockers",
  "- Planning your trip with PackSmart's own tools: [our 7-day Japan route](/blog/japan-7-day-itinerary-budget?src=packy) and [10 and 14-day route](/blog/japan-itinerary-10-14-days?src=packy), the [Japan trip cost calculator](/japan-budget?src=packy) (official prices, your own hotel and food figures), the [Japan visa check](/blog/do-i-need-a-visa-for-japan?src=packy) and the [trip checklist with dates](/blog/international-travel-checklist?src=packy)",
  "- What to pack for the season, cherry blossom times and where to see them",
  "- Offline [Pocket Guides](/pocket-guides?src=packy) for Japan's airports and stations: exits, lockers, ATMs, first and last trains",
  "- Japan's visa rules for your passport, against the official list",
  "- Money, phones and data, etiquette, onsen, and what to do if something goes wrong",
  "**Languages:** ask in your own language and I'll answer in it. For a station you need to find, I add its English sign name.",
  "**What I can't do:** I'm not a visa agent, I can't book anything for you, and I can't see live delays or your bookings. When I show a booking button, it's a partner link. Tap \"Email me this chat\" to keep my answers."
].join('\n');

export const ABOUT_NEXT = ['Can you help me plan a 7-day trip?', 'How much will my trip cost?', 'Do I need a visa for Japan?'];
