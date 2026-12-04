// "Email me this guide" on the Pocket Guides (kind: 'guide' in api/email-chat.js, 4 Dec 2026, owner, from tester
// feedback; D58: a reader may email themselves what they used on the site). Started with Narita and Haneda.
//
// Every fact below is copied from the guide itself (public/<key>-pocket.html), as the guide words it, without prices
// (they go stale; the guide carries them). tools/w143_pocket_email.py fails if any sentence here is not in the guide,
// so a guide change that drops or rewords a fact stops the build until this file is updated to match.
// Each entry: [section, label, text]. Sections run in the order of SECTIONS.

export const SECTIONS = ['Money and ATMs', 'Trains and buses into Tokyo', 'Last trains', 'Train card', 'Help'];

export const GUIDES = {
  narita: {
    name: 'Narita Airport', title: 'Narita Pocket Guide', checked: '16 November 2026',
    facts: [
      ['Money and ATMs', 'Terminal 1', 'ATMs: 1F, 3F and 4F. Currency exchange: B1F, 1F, 3F and 4F.'],
      ['Money and ATMs', 'Terminal 2', 'ATMs: B1F, 1F, 2F and 3F (Main Building). Currency exchange: B1F, 1F and 3F (Main Building).'],
      ['Money and ATMs', 'Terminal 3', 'ATMs: 1F and 2F (Main Building). Currency exchange: 2F (Main Building), and a self-service currency machine on 3F after passport control.'],
      ['Money and ATMs', '', 'Exchange rates differ from shop to shop, so check the rate before you exchange.'],
      ['Trains and buses into Tokyo', 'Stations', 'Terminal 1: Narita Airport Station. Terminal 2: Airport Terminal 2·3 Station. Terminal 3: Airport Terminal 2·3 Station. Walk about 15 minutes, or take the shuttle bus (about 3 minutes).'],
      ['Trains and buses into Tokyo', 'Skyliner', 'about 40 to 45 min to Nippori or Ueno. Reserved seats.'],
      ['Trains and buses into Tokyo', 'Narita Express', 'about 1 hour to Tokyo Station. Reserved seats.'],
      ['Trains and buses into Tokyo', 'Access Express', '60 to 75 min to the Asakusa and Ueno area. No seat booking.'],
      ['Trains and buses into Tokyo', 'Bus to Tokyo Station', '65 to 90 min.'],
      ['Trains and buses into Tokyo', '', 'The Skyliner and Access Express can leave from the same platform. Check the train name and time.'],
      ['Last trains', '', 'The last Narita Express leaves Terminal 1 at 21:44 on weekdays. Keisei trains and some buses run later, so check the timetable.'],
      ['Train card', 'Welcome Suica', 'is a tourist train card. No deposit, valid 28 days, and money left on it cannot be refunded.'],
      ['Help', 'Ambulance or fire', '119'],
      ['Help', 'Police', '110'],
      ['Help', 'Narita Airport Information', '+81 476-34-8000. Open 24 hours.'],
      ['Help', 'Japan Visitor Hotline', '050-3816-2787. 24 hours. English, Chinese, Korean.'],
      ['Help', '', 'Every terminal has information counters. Look for the ? sign.'],
    ],
  },
  haneda: {
    name: 'Haneda Airport', title: 'Haneda Pocket Guide', checked: '18 November 2026',
    facts: [
      ['Money and ATMs', 'Terminal 1', 'ATMs: B1F, 1F, 2F and 3F (Seven Bank, Japan Post Bank, Mizuho, MUFG and others).'],
      ['Money and ATMs', 'Terminal 2', 'ATMs: B1F, 1F and 2F.'],
      ['Money and ATMs', 'Terminal 3', 'ATMs: 1F, 2F (Japan Post Bank, Seven Bank) and 3F.'],
      ['Money and ATMs', '', 'Exchange rates differ from shop to shop, so check the rate before you exchange.'],
      ['Trains and buses into Tokyo', 'Stations', 'Terminal 3: its own Keikyu and Monorail stations. Ticket gates are on 2F, the arrival lobby. Terminal 1: Keikyu Terminal 1·2 or Monorail Terminal 1 station (basement floor). Terminal 2: Keikyu Terminal 1·2 or Monorail Terminal 2 station (basement floor).'],
      ['Trains and buses into Tokyo', 'Keikyu Line', 'about 15 min to Shinagawa, 30 to Yokohama, 40 to Asakusa.'],
      ['Trains and buses into Tokyo', 'Tokyo Monorail', 'about 20 min to Hamamatsucho, about 30 min to Tokyo Station with a change.'],
      ['Trains and buses into Tokyo', 'Limousine bus', 'about 45 to 80 min to Shinjuku, Tokyo Station and large hotels.'],
      ['Last trains', '', 'Trains run from about 5 am until around midnight. After that, late-night buses and taxis run. Check the last train for your route.'],
      ['Help', 'Ambulance or fire', '119'],
      ['Help', 'Police', '110'],
      ['Help', 'Haneda Airport Information', '+81 3-5757-8111. 5 am to midnight.'],
      ['Help', 'Japan Visitor Hotline', '050-3816-2787. 24 hours. English, Chinese, Korean.'],
      ['Help', '', 'Every terminal has information counters. Staff will help, so just ask.'],
    ],
  },
};

// The 7-day route: the day headings of /blog/japan-7-day-itinerary-budget, as that article words them.
export const ROUTE = [
  'Day 1: Arrive in Tokyo — Asakusa & East Tokyo',
  'Day 2: Tokyo — Shibuya, Harajuku & Shinjuku',
  'Day 3: Tokyo — Tsukiji, Ginza & Odaiba',
  'Day 4: Tokyo → Kyoto — Fushimi Inari & Gion',
  'Day 5: Kyoto — Arashiyama, Kinkaku-ji & Nishiki Market',
  'Day 6: Day Trip to Nara — Deer, Temples & Mochi',
  'Day 7: Osaka — Street Food Capital & Departure',
];
