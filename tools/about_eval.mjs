// Packy's fixed "about me" answer (7 Dec 2026): which questions get it, and which still go to the AI.
// Run from the repo root:  node tools/about_eval.mjs
const { isAboutQ, ABOUT_TEXT } = await import(process.cwd() + '/api/_about.js');
const YES = ['Who are you?', 'who r u', 'What can you do?', 'Which languages do you speak?', 'Do you speak Hindi?',
  'Can you answer in Spanish?', 'Are you a bot?', 'are you a real person', 'Are you ChatGPT?', "What's your name?",
  'Who made you?', 'How do you work?', 'Where do your answers come from?', 'Tell me about yourself', 'Do you understand Japanese?',
  'how can you help me with a trip?', 'How can you help me plan my Japan trip?', 'What can you help me with?', 'Can you help me?', 'How do I use Packy?'];
const NO = ['Who are you and how do I get to Kyoto?', 'What can you do about my lost luggage at Narita?',
  'Do you speak Japanese at the airport?', 'What can you tell me about the JR Pass?', 'Can you answer how much cash I need?',
  'Do I need a visa for Japan?', 'What are you doing in Tokyo for New Year?', 'Can you speak to the hotel for me?',
  'How can you help me with my lost luggage?', 'Can you help me get from Narita to Shinjuku?'];
let bad = 0;
for (const q of YES) if (!isAboutQ(q)) { bad++; console.log('should be the fixed answer: ' + q); }
for (const q of NO) if (isAboutQ(q)) { bad++; console.log('should go to the AI: ' + q); }
for (const w of [/planner|\/japan-budget/].map(r => [r])) if (!w[0].test(ABOUT_TEXT)) { bad++; console.log('the answer must offer ' + w[0]); }
for (const w of [/\bfree\b/i, /\bapp\b/i, /\bbest\b/i, /https?:/i]) if (w.test(ABOUT_TEXT)) { bad++; console.log('the answer must not say ' + w); }
console.log(bad ? bad + ' wrong' : (YES.length + NO.length) + '/' + (YES.length + NO.length) + ' about questions right');
process.exit(bad ? 1 : 0);
