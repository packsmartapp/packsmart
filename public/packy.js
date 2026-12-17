/* Packy: PackSmart's travel buddy, as a pop-up on any page (24 Nov 2026, D56).
   One Packy, scoped by country: each page loads this file with the country it belongs to, e.g.
     <script src="/packy.js" data-country="japan" data-topic="sapporo" defer></script>
   data-topic picks the starter questions and the guide Packy points to; data-hide-when="#ask" hides the
   floating button while that element (the inline Packy box on /japan) is on screen.
   After each answer Packy offers 2-3 follow-up questions (from /api/ask, which only uses checked official sources).
   window.Packy.open() and window.Packy.ask(question) let a page's own box hand questions to the pop-up.
   Added to pages by tools/w75_packy_rollout.py; edit here, not in the pages. */
(function () {
  var me = document.currentScript;
  if (!me || window.Packy) return;
  var country = (me.getAttribute('data-country') || 'japan').toLowerCase();
  var MAIL_OK = country === 'japan' || country === 'thailand';   // "Email me this chat" (B311: Thailand too)
  var topic = (me.getAttribute('data-topic') || '').toLowerCase();
  var hideWhen = me.getAttribute('data-hide-when');
  // data-offers="safetywing": on the SafetyWing article, show only SafetyWing among partner buttons (its bonus rules
  // allow no other brand on the page); Packy still answers everything, and our own buttons still show (owner, 29 Nov)
  var onlyOffers = (me.getAttribute('data-offers') || '').toLowerCase();

  var COUNTRIES = {
    japan: {
      name: 'Japan', flag: '🇯🇵', planner: ['Japan budget planner', '/japan-budget'],
      hello: 'Konnichiwa! 👋 I’m Packy, your Japan travel buddy. Ask me about getting around: trains, airports, money, luggage and more. My answers come from official sources like JR, the airports and JNTO. You can ask in your own language too: हिन्दी, Español, Français…',
      hellos: { sakura: 'Konnichiwa! 👋 I’m Packy, your Japan travel buddy. Ask me about the cherry blossoms: when they bloom, the best spots in Tokyo, Kyoto and Osaka, night light-ups, day trips and hanami manners. My answers come from official sources like the Japan Meteorological Agency, JNTO and the parks themselves. You can ask in your own language too: Filipino, Bahasa Indonesia, Español…' },
      starters: {
        '': ['Help me plan a trip to Japan', 'How long is the Shinkansen from Tokyo to Osaka?', 'How do I top up a Suica card?'],
        sapporo: ['How do I get from Sapporo Station to New Chitose Airport?', 'Where are the ATMs at Sapporo Station?', 'How do I get to Otaru from Sapporo?'],
        'new-chitose': ['How do I get from New Chitose Airport to Sapporo?', 'Is there a ski bus from the airport to Niseko?', 'What time is the last train to Sapporo?'],
        ueno: ['How do I get from Ueno to Narita Airport?', 'Where are the ATMs at Ueno Station?', 'How do I get to Ueno Park from the station?'],
        shinjuku: ['How do I get from Shinjuku to Narita Airport?', 'Where is the Shinjuku bus terminal?', 'Which exit for the West side of Shinjuku?'],
        tokyo: ['Where are the ATMs at Tokyo Station?', 'Which exit for Ginza from Tokyo Station?', 'How long is the Shinkansen from Tokyo to Kyoto?'],
        kyoto: ['Where are the ATMs at Kyoto Station?', 'How do I get from Kyoto to Osaka?', 'Where do the airport buses leave from at Kyoto Station?'],
        osaka: ['Where are the ATMs at Shin-Osaka Station?', 'How do I get from Osaka to Kyoto?', 'How long is the Shinkansen from Shin-Osaka to Hakata?'],
        narita: ['How do I get from Narita Airport to Tokyo Station?', 'Skyliner or Narita Express: which is faster?', 'Is the Skyliner covered by the JR Pass?'],
        haneda: ['How do I get from Haneda to Shinjuku?', 'Monorail or Keikyu from Haneda: which should I take?', 'How do I get from Haneda to Tokyo Station?'],
        kansai: ['How do I get from Kansai Airport to Kyoto?', 'Haruka or Nankai to Osaka: which should I take?', 'Do I need cash in Japan?'],
        // 9 Dec 2026 (owner): the general pages open a conversation (the trip intake, and guided tours, D80), then one utility question
        japan: ['Help me plan a trip to Japan', 'Would a guided tour of Japan be easier?', 'Do I need cash in Japan?'],
        itinerary: ['Plan 7 days in Tokyo and Kyoto for me', 'Would a guided tour be easier than planning it myself?', 'Is the Japan Rail Pass worth it?'],
        guide: ['Help me plan a trip to Japan', 'What should I pack for Japan in winter?', 'Do I need a visa for Japan?'],
        india: ['Do Indian passport holders need a visa for Japan?', 'Can I use my card in Japan?', 'नरीता एयरपोर्ट से टोक्यो कैसे जाएँ?'],   // a Hindi starter shows readers they can ask in Hindi (6 Dec 2026)
        'kyoto-city': ['How do I get to Fushimi Inari?', 'How do I get around Kyoto by bus?', 'How do I get from Kyoto to Osaka?'],
        miyajima: ['How do I get from Hiroshima to Miyajima?', 'Is the Miyajima ferry covered by the JR Pass?', 'When can I walk to the floating torii?'],
        hiroshima: ['How do I get from Hiroshima Station to the Atomic Bomb Dome?', 'How long is the Shinkansen from Hiroshima to Osaka?', 'How do I get from Hiroshima Station to the airport?'],
        kanazawa: ['What are Kenrokuen\'s opening hours?', 'How do I get from Kanazawa Station to Higashi Chaya?', 'Does the Loop Bus take Suica?'],
        takayama: ['How do I get from Takayama to Shirakawa-go?', 'When are the Takayama morning markets?', 'Is the Hida train reserved only at New Year?'],
        nagoya: ['How do I get Ghibli Park tickets?', 'How do I get from Centrair Airport to Nagoya Station?', 'Is Nagoya Castle open?'],
        shibuya: ['Which exit for the Scramble Crossing at Shibuya?', 'How do I get from Shibuya to Narita Airport?', 'Where is the Shibuya Sky entrance?'],
        fukuoka: ['How do I get from Fukuoka Airport to Hakata Station?', 'Do yatai in Fukuoka take cards?', 'How long is the Shinkansen from Hakata to Hiroshima?'],
        beppu: ['How much is the ticket for the Beppu hells?', 'How do I get from Beppu Station to the hells?', 'How long is the train from Hakata to Beppu?'],
        nagasaki: ['How do I get from Fukuoka to Nagasaki?', 'Is there a day pass for the Nagasaki tram?', 'How do I visit Gunkanjima?'],
        peacepark: ['How much is the Hiroshima Peace Memorial Museum?', 'Do I need a WEB ticket for the Peace Memorial Museum?', 'Can you go inside the Atomic Bomb Dome?'],
        yatai: ['What time do the yatai in Fukuoka open?', 'How do I know which yatai are open tonight?', 'Do yatai take credit cards?'],
        living: ['How much is rent in Tokyo?', 'Do foreign residents need National Health Insurance?', 'What is the minimum wage in Tokyo?'],
        goldengai: ['What time does Golden Gai open?', 'Is there a cover charge in Golden Gai?', 'Can I take photos in Omoide Yokocho?'],
        shirakawago: ['Do I need to book the bus to Shirakawa-go?', 'Can I go to the Shirakawa-go light-up without a booking?', 'How long is the bus from Kanazawa to Shirakawa-go?'],
        hakuba: ['How do I get from Tokyo to Hakuba?', 'Do I need to book the bus from Nagano to Hakuba?', 'How much is the Hakuba Valley lift pass?'],
        dazaifu: ['How do I get from Hakata to Dazaifu?', 'Is the Dazaifu Tenmangu open on New Year\'s Eve?', 'Does the Tabito bus take cash?'],
        kumamoto: ['How long is the Shinkansen from Hakata to Kumamoto?', 'Can I see the Aso crater now?', 'Is Kumamoto Castle open?'],
        fuji: ['How do I get from Shinjuku to Kawaguchiko by bus?', 'Is Fuji-Q Highland open in January?', 'Can I walk into Fuji Safari Park?'],
        alpine: ['When can I see the snow walls on the Alpine Route?', 'How do I book the Tateyama Kurobe Alpine Route?', 'How do I get from Toyama to Murodo?'],
        dinosaur: ['Do I need to book tickets for the Fukui Dinosaur Museum?', 'How do I get from Kanazawa to the Fukui Dinosaur Museum?', 'When is the Fukui Dinosaur Museum closed in January?'],
        etiquette: ['Do I need to tip in Japan?', 'Can I go to an onsen with a tattoo?', 'Is there a fine for smoking on the street?'],
        hakone: ['How do I get from Tokyo to Hakone?', 'Is the Hakone Freepass worth it for a day trip?', 'Is the Hakone Ropeway open this winter?'],
        onsen: ['How do I use an onsen?', 'Can I go to an onsen with a tattoo?', 'Which onsen town is easiest from Tokyo?'],
        kinosaki: ['How do I get to Kinosaki Onsen from Kyoto?', 'Can I go to Kinosaki Onsen with a tattoo?', 'Which baths are open in Kinosaki?'],
        arima: ['How do I get to Arima Onsen from Osaka?', 'Can I go to Arima Onsen with a tattoo?', 'When is Kin no Yu closed?'],
        himeji: ['How do I get to Himeji Castle from Osaka?', 'Do I need to book Himeji Castle tickets?', 'When is Himeji Castle closed?'],
        otaru: ['What time is the last train from Otaru to Sapporo?', 'Does the Otaru canal cruise run in winter?', 'When is the Otaru Snow Light Path 2027?'],
        okinawa: ['Can I visit Shuri Castle now?', 'How do I get to Churaumi Aquarium from Naha?', 'Can I use Suica in Okinawa?'],
        hakodate: ['Can I go up Mt Hakodate in winter?', 'What time is the last train from Hakodate to Sapporo?', 'When is Hakodate Christmas Fantasy 2026?'],
        asakusa: ['What time does Senso-ji open and close?', 'Which Asakusa station exit is best for Senso-ji?', 'When is the Hagoita Market at Senso-ji?'],
        inari: ['How long does the Fushimi Inari hike take?', 'How do I get from Fushimi Inari to Arashiyama?', 'Is the Sagano Romantic Train running in winter?'],
        sakura: ['When do the cherry blossoms bloom in Tokyo?', 'Do I need to book Shinjuku Gyoen for the cherry blossoms?', 'Where can I see cherry blossoms in late April?'],
        snowfes: ['When is the Sapporo Snow Festival 2027?', 'How do I get to the Tsudome site?', 'What should I wear to the Snow Festival?'],
        kamikochi: ['When does Kamikochi open in 2027?', 'How do I get from Matsumoto to Kamikochi?', 'Can I drive to Kamikochi?'],
        nikko: ['How do I get from Tokyo to Nikko?', 'What time does Toshogu in Nikko open in winter?', 'Does the JR Pass cover Nikko?'],
        kamakura: ['How do I get from Tokyo to Kamakura?', 'What time does the Great Buddha in Kamakura open?', 'Is there an Enoden day pass?'],
        matsumoto: ['How do I get from Tokyo to Matsumoto?', 'Is Matsumoto Castle open over New Year?', 'Do I need to book Matsumoto Castle tickets?'],
        kusatsu: ['How do I get from Tokyo to Kusatsu Onsen?', 'Are there free baths in Kusatsu?', 'When is the yumomi show in winter?'],
        ginzan: ['Do I need to book to visit Ginzan Onsen in winter?', 'How do I get from Tokyo to Ginzan Onsen?', 'Can I walk to Ginzan Onsen from Taisho Roman-kan?'],
        monkey: ['How do I get to the Snow Monkey Park from Nagano?', 'When do the snow monkeys bathe?', 'Do I need to book the bus to the Snow Monkey Park?'],
        nara: ['How do I get from Kyoto to Nara?', 'What are the rules for feeding the deer in Nara?', 'What time does Todai-ji open?'],
        'osaka-city': ['Is Nara a good day trip from Osaka?', 'Is there a day pass for the Osaka subway?', 'How do I get from Osaka to Kyoto?'],
        health: ['Where can I find an English-speaking doctor in Japan?', 'Can I buy travel insurance after arriving in Japan?', 'What number do I call for an ambulance in Japan?']
      }
    },
    // 16 Dec 2026 (the Thailand hub): answers from docs/research/thailand/ through api/_ask_thailand.js. No Pocket Guide
    // cards or budget planner for Thailand yet (they are Japan's; those parts check country === 'japan'); "Email me this
    // chat" and its trip tips work for Thailand too (B311, MAIL_OK)
    thailand: {
      name: 'Thailand', flag: '🇹🇭', planner: ['Thailand budget planner', '/thailand-budget'],
      hello: 'Sawasdee! 👋 I’m Packy, your Thailand travel buddy. Ask me about entry rules, Bangkok’s airports, getting around, money, temples and more. My answers come from official sources like Thailand’s Immigration Bureau, Airports of Thailand and the Tourism Authority of Thailand.',
      starters: {
        '': ['Do I need a visa for Thailand?', 'How do I get from Suvarnabhumi Airport to the city?', 'What should I wear to the Grand Palace?'],
        guide: ['Do I need a visa for Thailand?', 'What is the TDAC arrival card?', 'When is the best time to visit Thailand?'],
        itinerary: ['How do I get from Bangkok to Chiang Mai?', 'How do I get from Suvarnabhumi Airport to the city?', 'Can I pay for the BTS with my card?']
      }
    },
    // 17 Dec 2026 (the South Korea hub): answers from docs/research/korea/ through api/_ask_korea.js, like Thailand's;
    // no Pocket Guides or chat email for Korea yet; since B347 (17 Dec 2026) its trip cost calculator as the planner chip
    korea: {
      name: 'South Korea', flag: '🇰🇷', planner: ['South Korea budget planner', '/south-korea-budget'],
      hello: 'Annyeonghaseyo! 👋 I’m Packy, your South Korea travel buddy. Ask me about entry rules and the K-ETA, Incheon Airport, the subway and trains, money, seasons and more. My answers come from official sources like the Korea Immigration Service, Incheon Airport and the Korea Tourism Organization.',
      starters: {
        '': ['Do I need a K-ETA for South Korea?', 'How do I get from Incheon Airport to Seoul?', 'How do I pay for the Seoul subway?'],
        guide: ['Do I need a K-ETA for South Korea?', 'What is the weather like in Seoul in winter?', 'How do I get from Incheon Airport to Seoul?']
      }
    }
  };
  var C = COUNTRIES[country];
  if (!C) return;
  // data-starters picks the opening questions for a page without changing its topic (owner, 29 Nov: the first three
  // questions should be about the page the reader is on)
  var startKey = (me.getAttribute('data-starters') || '').toLowerCase();
  var STARTERS = (startKey && C.starters[startKey]) || C.starters[topic] || C.starters[''];
  var KEY = 'packy_' + country, HINT = 'packy_hint';
  var still = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Packy: a little teal backpack with a face
  var FACE = '<svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="16" fill="#fff"/><g transform="translate(1.6 1.6) scale(.95)">' +
    '<rect x="12" y="18" width="40" height="38" rx="7" fill="#7cc4f5" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M24 18v-6a4 4 0 0 1 4-4h8a4 4 0 0 1 4 4v6" fill="none" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>' +
    '<circle cx="25" cy="34" r="2.6" fill="#1f2937"/><circle cx="39" cy="34" r="2.6" fill="#1f2937"/><path d="M27.5 41q4.5 3.5 9 0" fill="none" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>' +
    '<circle cx="20" cy="40" r="2.4" fill="#ff8fa3"/><circle cx="44" cy="40" r="2.4" fill="#ff8fa3"/></g></svg>';

  var css = '' +
    '.pk-fab{position:fixed;right:16px;bottom:calc(16px + env(safe-area-inset-bottom));z-index:100;display:flex;align-items:center;gap:8px;background:#fff;color:#1f2937;border:2px solid #1f2937;border-radius:16px;padding:5px 16px 5px 5px;min-height:54px;font:800 15px/1 "DM Sans","Plus Jakarta Sans",sans-serif;box-shadow:0 8px 16px rgba(15,15,35,.22);cursor:pointer;transition:bottom .2s,transform .15s}' +
    '.pk-fab:after{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;animation:pkHalo 2.8s ease-out infinite}' +
    '@keyframes pkHalo{0%{box-shadow:0 0 0 1px rgba(0,201,167,.6)}70%,100%{box-shadow:0 0 0 16px rgba(0,201,167,0)}}' +
    '@media (hover:hover){.pk-fab:hover{transform:translateY(-2px)}}.pk-fab:active{transform:scale(.97)}' +
    '.pk-fab .pk-face{width:40px;height:40px}.pk-fab:hover{background:#F4FAF8}' +
    '.pk-fab.pk-hello{animation:pkBounce 1s ease 1}' +
    '.pk-tip{position:fixed;right:16px;z-index:100;max-width:230px;background:#0f0f23;color:#fff;font:600 14px/1.35 "DM Sans",sans-serif;padding:10px 32px 10px 12px;border-radius:14px 14px 4px 14px;box-shadow:0 8px 22px rgba(15,15,35,.3);animation:pkPop .3s ease}' +
    '.pk-tip button{position:absolute;top:4px;right:4px;background:none;border:0;color:#C9D1F0;font-size:18px;width:26px;height:26px;cursor:pointer}' +
    '.pk-fab[hidden],.pk-panel[hidden],.pk-tip[hidden]{display:none!important}' +
    '.pk-face{display:inline-block;flex:none;width:34px;height:34px}.pk-face svg{width:100%;height:100%;display:block}' +
    '.pk-panel{position:fixed;right:20px;bottom:20px;z-index:101;width:390px;max-width:calc(100vw - 24px);height:600px;max-height:calc(100vh - 40px);display:flex;flex-direction:column;background:#F4FAF8;border-radius:24px;box-shadow:0 24px 60px rgba(15,15,35,.35);font-family:"DM Sans","Plus Jakarta Sans",sans-serif;color:#0f0f23;overflow:hidden;transform-origin:bottom right;animation:pkOpen .22s cubic-bezier(.2,.9,.3,1.2)}' +
    '.pk-head{position:relative;display:flex;align-items:center;gap:10px;padding:14px 10px 16px 14px;background:linear-gradient(135deg,#0f0f23 0%,#1d2b5a 100%);color:#fff}' +
    '.pk-head:after{content:"";position:absolute;left:0;right:0;bottom:0;height:4px;background:linear-gradient(90deg,#00C9A7,#7FE3D0,#E94560)}' +
    '.pk-head .pk-face{width:44px;height:44px}' +
    '.pk-head b{font-size:18px;letter-spacing:-.01em}.pk-head small{display:block;font-size:12.5px;color:#C9D1F0;font-weight:500;margin-top:2px}' +
    '.pk-tag{display:inline-block;font-size:11px;font-weight:800;background:rgba(255,255,255,.12);border-radius:999px;padding:3px 8px;margin-left:6px;vertical-align:2px}' +
    '.pk-beta{background:#E94560}' +
    '.pk-hb{margin-left:auto;display:flex;gap:2px}' +
    '.pk-hb button{width:38px;height:38px;border:0;background:none;color:#C9D1F0;cursor:pointer;border-radius:10px;display:inline-flex;align-items:center;justify-content:center;padding:0}.pk-hb button:hover{background:rgba(255,255,255,.12);color:#fff}' +
    // bigger panel (owner, 2 Dec 2026: "a small icon to expand the discussion, for desktop and iPad"): wider and taller,
    // still anchored bottom right; the choice is remembered on this device
    '.pk-big .pk-dn,.pk-panel.pk-wide .pk-big .pk-up{display:none}.pk-panel.pk-wide .pk-big .pk-dn{display:inline}' +
    '.pk-panel.pk-wide{width:min(820px,calc(100vw - 48px));height:min(900px,calc(100vh - 40px))}.pk-panel.pk-wide .pk-msg{max-width:78%}' +
    '.pk-body{position:relative;flex:1;overflow-y:auto;padding:14px 12px;display:flex;flex-direction:column;gap:10px}' +
    '.pk-row{display:flex;gap:8px;align-items:flex-end;animation:pkIn .25s ease}' +
    '.pk-row .pk-face{width:28px;height:28px}' +
    '.pk-msg{max-width:86%;padding:10px 13px;font-size:15px;line-height:1.5}' +
    '.pk-msg p{margin:.2rem 0}.pk-msg ul{margin:.2rem 0 .2rem 1.1rem;padding:0}.pk-msg li{margin:.15rem 0}.pk-msg a{color:#0a8f78;font-weight:700}' +
    '.pk-bot{background:#fff;border-radius:18px 18px 18px 6px;box-shadow:0 2px 8px rgba(15,15,35,.07)}' +
    '.pk-me{margin-left:auto;background:linear-gradient(135deg,#00C9A7,#00A88C);color:#fff;border-radius:18px 18px 6px 18px;box-shadow:0 4px 12px rgba(0,168,140,.3);animation:pkIn .2s ease}' +
    '.pk-card{background:linear-gradient(135deg,#E6FAF5,#F4FFFC);border:1.5px solid #BFEDE3;border-radius:16px;padding:12px 14px;font-size:14.5px;line-height:1.45}' +
    '.pk-card b{display:block;font-size:15.5px;margin-bottom:3px}.pk-card p{margin:0 0 8px;color:#3f4a5c}' +
    '.pk-card .pk-go{display:inline-block;background:#0f0f23;color:#fff!important;text-decoration:none;font-weight:800;border-radius:999px;padding:9px 16px}' +
    '.pk-mail{background:linear-gradient(135deg,#FFF1F4,#FFF8FA);border-color:#F7B9C6}' +
    '.pk-quick{display:flex;gap:6px;margin-top:6px}.pk-quick input{flex:1;min-width:0;font:inherit;font-size:16px;border:1.5px solid #F2C4CF;border-radius:999px;padding:9px 14px;background:#fff;outline:none}.pk-quick input:focus{border-color:#E94560}' +
    '.pk-quick button,.pk-yes{flex:none;font:inherit;font-weight:800;font-size:14.5px;border:0;border-radius:999px;padding:9px 16px;background:linear-gradient(135deg,#E94560,#ff6b85);color:#fff;cursor:pointer}.pk-quick button[disabled]{opacity:.6}' +
    '.pk-row2{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.pk-no,.pk-mo{font:inherit;font-size:13.5px;font-weight:700;border:1.5px solid #E3E8EC;background:#fff;color:#3f4a5c;border-radius:999px;padding:7px 12px;cursor:pointer}.pk-mo:hover,.pk-no:hover{border-color:#E94560}' +
    '.pk-fine{display:block;font-size:11px;color:#8a93a6;margin-top:6px}.pk-fine a{color:#8a93a6}' +
    '.pk-offer{display:flex;align-items:center;gap:7px;margin:10px 0 0;padding:7px 10px;border-radius:10px;background:#FFFAFB;border:1px solid #F3D3DB;color:#3f4a5c!important;text-decoration:none!important;font-size:12.5px;line-height:1.35;transition:border-color .15s}' +
    '.pk-offer:hover{border-color:#E94560}.pk-swcode .pk-ico{width:22px;height:22px;margin:-3px 6px 0 0;vertical-align:middle;background:#fff}.pk-card b .pk-ico{width:26px;height:26px;margin:-3px 8px 0 0;vertical-align:middle;background:#fff}.pk-offer .pk-ico{width:28px;height:28px;margin:-2px 0;background:#fff}' +
    '.pk-offer b{flex:1;font-weight:600;color:#0f0f23}.pk-offer small{font-size:10.5px;color:#8a93a6;white-space:nowrap}.pk-offer em{font-style:normal;color:#E94560;font-weight:700}' +
    '.pk-fact{margin:6px 0 8px;padding:9px 12px 10px;border-radius:12px;background:#fff;border:1px solid #D7EFE8;border-left:3px solid #00C9A7;color:#3f4a5c;font-size:13.5px;line-height:1.45;animation:pkIn .3s ease both}' +
    '.pk-fact b{display:block;margin:0 0 2px;font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#0a8f78}.pk-chips .pk-fact button{display:inline!important;margin:0 0 0 4px!important;white-space:nowrap;font:inherit!important;font-size:12.5px!important;font-weight:700!important;color:#0a8f78!important;background:none!important;border:0!important;box-shadow:none!important;padding:0!important;min-height:0!important;cursor:pointer;animation:none!important}.pk-chips .pk-fact button:hover{text-decoration:underline}' +
    '.pk-pocket{margin:8px 0 0;padding-top:7px;border-top:1px dashed #D5DCE0;font-size:12.5px;line-height:1.45}.pk-hint{color:#5a6378}' +
    '.pk-soft{display:inline;margin:0;font-size:12.5px;font-weight:600;color:#0a8f78!important;text-decoration:none!important}.pk-soft:hover{text-decoration:underline!important}' +
    '.pk-more{font-size:14px;border-top:1px dashed #D5DCE0;margin-top:10px!important;padding-top:8px}' +
    '.pk-src{font-size:11.5px;color:#8a93a6;margin-top:8px!important;line-height:1.4}.pk-msg .pk-src a{color:#6b7a8f;font-weight:500}' +
    '.pk-err{background:#FFF1F4}' +
    '.pk-cdl{margin:6px 0 0}.pk-cdl button{font:inherit;font-size:13.5px;font-weight:700;background:#fff;color:#0f0f23;border:1.5px solid #00C9A7;border-radius:999px;padding:6px 12px;cursor:pointer}' +
    '.pk-dots{display:inline-flex;gap:4px;padding:4px 2px}.pk-dots i{width:8px;height:8px;border-radius:50%;background:#00C9A7;animation:pkDot 1s infinite ease-in-out}.pk-dots i:nth-child(2){animation-delay:.15s;background:#7FE3D0}.pk-dots i:nth-child(3){animation-delay:.3s;background:#E94560}' +
    '.pk-chips{display:flex;flex-wrap:wrap;gap:6px;margin-left:36px}' +
    '.pk-chips .pk-lbl{width:100%;font-size:11.5px;font-weight:800;letter-spacing:.05em;text-transform:uppercase;color:#5a6378;margin:2px 0 0}' +
    '.pk-chips button{display:inline-flex;align-items:center;gap:6px;font:inherit;font-size:13.5px;font-weight:600;text-align:left;background:#fff;color:#0f0f23;border:1.5px solid #BFEDE3;border-radius:999px;padding:7px 12px;cursor:pointer;animation:pkIn .3s ease both;transition:border-color .15s,transform .15s}' +
    '.pk-swcode{margin:6px 0 8px;padding:7px 10px;border:1.5px dashed #F49AB0;border-radius:10px;background:#fff;font-size:11.5px;line-height:1.4;color:#495057}.pk-swcode b{color:#E94560;font-family:monospace;letter-spacing:.03em}' +
    '.pk-chips .pk-mailchip{border-color:#F7B9C6;background:#FFF5F7}' +
    '.pk-ico{display:inline-flex;flex:none;width:24px;height:24px;padding:2px;box-sizing:border-box;border-radius:8px;background:#FFF4DE;margin:-3px 0 -3px -4px}.pk-planchip .pk-ico{background:#fff}.pk-planchip{display:inline-flex;align-items:center;gap:6px;font-size:13.5px;font-weight:700;text-decoration:none;color:#0f0f23;background:#FFF8DB;border:1.5px solid #F5CF5B;border-radius:14px;padding:8px 12px;animation:pkIn .35s both}.pk-chips .pk-planchip:hover{border-color:#E0A800}' +
    '.pk-sent b{overflow-wrap:anywhere}.pk-other{background:none;border:0;padding:0;color:#0a8f78;font:inherit;font-weight:700;text-decoration:underline;cursor:pointer}' +
    '.pk-chips button:hover{border-color:#00C9A7;transform:translateY(-1px)}' +
    '.pk-form{display:flex;gap:8px;align-items:center;padding:10px 12px 8px;background:#fff;border-top:1px solid #E6EEF0}' +
    '.pk-form input{flex:1;min-width:0;font:inherit;font-size:16px;border:1.5px solid #E3E8EC;background:#F7F9FA;border-radius:999px;padding:11px 16px;outline:none}.pk-form input:focus{border-color:#00C9A7;background:#fff}' +
    '.pk-send{flex:none;width:46px;height:46px;border:0;border-radius:50%;background:linear-gradient(135deg,#E94560,#ff6b85);color:#fff;font-size:19px;cursor:pointer;box-shadow:0 4px 12px rgba(233,69,96,.35)}.pk-send[disabled]{opacity:.55;cursor:wait}' +
    '.pk-note{font-size:11.5px;color:#8a93a6;padding:0 14px 10px;background:#fff;line-height:1.4}.pk-note a{color:#8a93a6}' +
    '.pk-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}' +
    '@keyframes pkOpen{from{opacity:0;transform:scale(.85) translateY(20px)}to{opacity:1;transform:none}}' +
    '@keyframes pkIn{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}' +
    '@keyframes pkPop{from{opacity:0;transform:scale(.9)}to{opacity:1;transform:none}}' +
    '@keyframes pkDot{0%,80%,100%{transform:translateY(0);opacity:.6}40%{transform:translateY(-5px);opacity:1}}' +
    '@keyframes pkBounce{0%,100%{transform:none}30%{transform:translateY(-8px)}60%{transform:translateY(0)}80%{transform:translateY(-3px)}}' +
    '@media (prefers-reduced-motion:reduce){.pk-panel,.pk-row,.pk-me,.pk-chips button,.pk-tip,.pk-fab.pk-hello,.pk-fab:after{animation:none!important}.pk-dots i{animation:none}}' +
    '@media (max-width:600px){.pk-big{display:none!important}.pk-panel.pk-wide{width:auto;height:88vh}.pk-panel{right:0;left:0;bottom:0;width:auto;max-width:none;height:88vh;max-height:none;border-radius:24px 24px 0 0;transform-origin:bottom center}.pk-fab{right:12px}.pk-tip{right:12px}}' +
    '@media print{.pk-fab,.pk-panel,.pk-tip{display:none!important}}';
  var st = document.createElement('style'); st.id = 'packy-css'; st.textContent = css; document.head.appendChild(st);

  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  // no outbound links except our own pages and affiliate partners (owner, 30 Nov 2026; tools/w97_no_outbound_links.py):
  // an answer's link to an official source shows as its name, in plain text
  var LINK_PARTNER = /^https:\/\/(([a-z0-9-]+\.)?tpx\.li|([a-z0-9-]+\.)?tpo\.lu|tp\.media|(www\.)?getyourguide\.com|([a-z0-9-]+\.)?safetywing\.com|(www\.)?japan-bullettrain\.com|p\.sakuramobile\.jp|(www\.)?trip\.com|(www\.)?welcomepickups\.com|(www\.)?tourradar\.com|www\.viator\.com)(\/|$)/i;
  function linkable(u) { return /^\/(?!\/)/.test(u) ? 'own' : /^https:\/\/((www|book)\.)?packsmartapp\.com(\/|$)/i.test(u) ? 'own' : LINK_PARTNER.test(u) ? 'partner' : ''; }
  function fmt(t) {
    var h = esc(t).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/\[([^\]]+)\]\(((?:https?:\/\/|\/)[^\s)]+)\)/g, function (m, x, u) {
      var k = linkable(u);
      if (!k) return x;
      return '<a href="' + u + '"' + (k === 'partner' ? ' target="_blank" rel="nofollow noopener sponsored"' : '') + '>' + x + '</a>';
    });
    var out = '', list = false;
    h.split(/\n+/).forEach(function (l) {
      var m = l.match(/^\s*[-*•]\s+(.*)/);
      if (m) { if (!list) { out += '<ul>'; list = true; } out += '<li>' + m[1] + '</li>'; }
      else { if (list) { out += '</ul>'; list = false; } if (l.trim()) out += '<p>' + l + '</p>'; }
    });
    return out + (list ? '</ul>' : '');
  }
  // drawn line icons instead of emoji (owner, 9 Dec 2026: "the icons look very dated"); the same set as the hub's Ask box
  var ICO = {"map": "<path d=\"M8 14q24 6 48 0v6q-24 5-48 0z\" fill=\"#e9707a\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M14 26h36\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M20 20v38M44 20v38\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M30 26v-6M34 26v-6\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "flag": "<circle cx=\"24\" cy=\"22\" r=\"8\" fill=\"#f4c95d\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"42\" cy=\"22\" r=\"8\" fill=\"#f4c95d\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M10 50c0-9 6-15 14-15s14 6 14 15z\" fill=\"#7cc4f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M28 50c0-9 6-15 14-15s14 6 14 15z\" fill=\"#f28ca0\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "plane": "<path d=\"M8 36l18-4 12-18c2-3 6-2 6 2l-4 14 14 4c3 1 3 5 0 6l-14 4 4 14c0 4-4 5-6 2L26 42 8 38z\" fill=\"#7cc4f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "train": "<rect x=\"14\" y=\"8\" width=\"36\" height=\"40\" rx=\"8\" fill=\"#7cc4f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"20\" y=\"14\" width=\"24\" height=\"12\" rx=\"2\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"22\" cy=\"38\" r=\"3\" fill=\"#1f2937\"/><circle cx=\"42\" cy=\"38\" r=\"3\" fill=\"#1f2937\"/><path d=\"M20 48l-6 8M44 48l6 8\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "card": "<path d=\"M8 18h48v8a6 6 0 0 0 0 12v8H8v-8a6 6 0 0 0 0-12z\" fill=\"#7cc4f5\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M22 20v24\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-dasharray=\"3 4\"/><path d=\"M30 28h16M30 36h10\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "globe": "<circle cx=\"32\" cy=\"30\" r=\"18\" fill=\"#7cc4f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M14 30h36M32 12c-6 6-6 30 0 36M32 12c6 6 6 30 0 36\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><ellipse cx=\"32\" cy=\"30\" rx=\"27\" ry=\"8\" fill=\"none\" stroke=\"#ffd166\" stroke-width=\"4\"/><path d=\"M22 56h20\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "cash": "<path d=\"M16 6h32v52l-6-4-5 4-5-4-5 4-5-4-6 4z\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M22 18h20M22 26h20M22 34h12\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><text x=\"32\" y=\"50\" text-anchor=\"middle\" font-size=\"12\" font-weight=\"800\" fill=\"#1f2937\">¥</text>", "bag": "<rect x=\"12\" y=\"18\" width=\"40\" height=\"38\" rx=\"7\" fill=\"#7cc4f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M24 18v-6a4 4 0 0 1 4-4h8a4 4 0 0 1 4 4v6\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M22 18v38M42 18v38\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"32\" cy=\"34\" r=\"5\" fill=\"#ffd166\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "bus": "<rect x=\"10\" y=\"12\" width=\"44\" height=\"36\" rx=\"6\" fill=\"#7ad3b8\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M10 30h44\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"16\" y=\"18\" width=\"14\" height=\"8\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"34\" y=\"18\" width=\"14\" height=\"8\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"20\" cy=\"50\" r=\"4\" fill=\"#374151\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"44\" cy=\"50\" r=\"4\" fill=\"#374151\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "compass": "<rect x=\"8\" y=\"10\" width=\"48\" height=\"44\" rx=\"8\" fill=\"#1e2433\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M14 44q10-16 20-6t16-14\" fill=\"none\" stroke=\"#7cc4f5\" stroke-width=\"4\" stroke-linecap=\"round\"/><circle cx=\"22\" cy=\"22\" r=\"5\" fill=\"#f28ca0\"/><circle cx=\"42\" cy=\"40\" r=\"4\" fill=\"#ffd166\"/><circle cx=\"44\" cy=\"20\" r=\"3\" fill=\"#7ad3b8\"/><circle cx=\"20\" cy=\"44\" r=\"2.5\" fill=\"#b9a7f5\"/>", "passport": "<circle cx=\"32\" cy=\"30\" r=\"18\" fill=\"#7cc4f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M14 30h36M32 12c-6 6-6 30 0 36M32 12c6 6 6 30 0 36\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><ellipse cx=\"32\" cy=\"30\" rx=\"27\" ry=\"8\" fill=\"none\" stroke=\"#ffd166\" stroke-width=\"4\"/><path d=\"M22 56h20\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "blossom": "<path d=\"M14 50C14 26 30 12 52 12c0 22-14 38-38 38z\" fill=\"#7ad3b8\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M14 50L40 24\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "snow": "<path d=\"M6 54l18-30 10 14 6-8 18 24z\" fill=\"#7cc4f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M18 34l6-10 6 9-4 3-3-3-3 3z\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"48\" cy=\"14\" r=\"5\" fill=\"#ffd166\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "spark": "<path d=\"M32 4v6\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"24\" y=\"10\" width=\"16\" height=\"5\" rx=\"1\" fill=\"#1f2937\"/><ellipse cx=\"32\" cy=\"34\" rx=\"17\" ry=\"20\" fill=\"#ff6b6b\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M16 28h32M15 36h34M18 44h28\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"24\" y=\"53\" width=\"16\" height=\"5\" rx=\"1\" fill=\"#1f2937\"/><path d=\"M32 58v4\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "calc": "<path d=\"M16 6h32v52l-6-4-5 4-5-4-5 4-5-4-6 4z\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M22 18h20M22 26h20M22 34h12\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><text x=\"32\" y=\"50\" text-anchor=\"middle\" font-size=\"12\" font-weight=\"800\" fill=\"#1f2937\">¥</text>", "health": "<path d=\"M32 56S8 42 8 24a12 12 0 0 1 24-4 12 12 0 0 1 24 4c0 18-24 32-24 32z\" fill=\"#7ad3b8\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M32 24v16M24 32h16\" stroke=\"#fff\" stroke-width=\"5\" stroke-linecap=\"round\"/>", "sim": "<path d=\"M16 8h24l10 10v38H16z\" fill=\"#f28ca0\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"22\" y=\"28\" width=\"20\" height=\"18\" rx=\"3\" fill=\"#ffd166\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M32 28v18M22 37h20\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "van": "<path d=\"M8 44V22h30l12 10h6v12z\" fill=\"#f4c95d\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M38 22v10h12\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"14\" y=\"26\" width=\"18\" height=\"8\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"18\" cy=\"46\" r=\"5\" fill=\"#374151\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"46\" cy=\"46\" r=\"5\" fill=\"#374151\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "car": "<path d=\"M8 42l6-14h36l6 14v8H8z\" fill=\"#e9707a\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M18 28l4-8h20l4 8\" fill=\"#cfe9fb\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"20\" cy=\"50\" r=\"5\" fill=\"#374151\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"44\" cy=\"50\" r=\"5\" fill=\"#374151\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M30 20v8\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "hotel": "<rect x=\"16\" y=\"10\" width=\"32\" height=\"46\" rx=\"3\" fill=\"#ffd166\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"22\" y=\"18\" width=\"7\" height=\"7\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"35\" y=\"18\" width=\"7\" height=\"7\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"22\" y=\"31\" width=\"7\" height=\"7\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><rect x=\"35\" y=\"31\" width=\"7\" height=\"7\" fill=\"#fff\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M28 56V46h8v10\" fill=\"#e9707a\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "gift": "<path d=\"M32 30 12 18c-4-2-8 2-6 8l4 12c2 6 10 4 22-8z\" fill=\"#f28ca0\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M32 30l20-12c4-2 8 2 6 8l-4 12c-2 6-10 4-22-8z\" fill=\"#f28ca0\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"32\" cy=\"30\" r=\"6\" fill=\"#e9707a\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><path d=\"M28 36l-6 18 8-4 2 6 2-20\" fill=\"#f28ca0\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/>", "mail": "<rect x=\"8\" y=\"16\" width=\"48\" height=\"34\" rx=\"6\" fill=\"#7cc4f5\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\"/><path d=\"M10 19l22 17 22-17\" fill=\"none\" stroke=\"#1f2937\" stroke-width=\"3\" stroke-linejoin=\"round\" stroke-linecap=\"round\"/><circle cx=\"50\" cy=\"18\" r=\"7\" fill=\"#E94560\" stroke=\"#1f2937\" stroke-width=\"3\"/>"};
  // the receipt icon carries the country's currency sign (16 Dec 2026, B319: Thailand's showed a yen sign)
  function svgIcon(k) { var g = ICO[k]; if (country === 'thailand') g = g.replace('>\u00a5<', '>\u0e3f<'); return '<span class="pk-ico" aria-hidden="true"><svg viewBox="0 0 64 64" width="100%" height="100%" focusable="false">' + g + '</svg></span>'; }
  function icon(q) {
    var s = q.toLowerCase();
    if (/guided tour|package tour/.test(s)) return svgIcon('flag');
    if (/plan|itinerar|route/.test(s)) return svgIcon('map');
    if (/ski|snow|niseko/.test(s)) return svgIcon('snow');
    if (/atm|cash|money|yen|card|pay/.test(s) && !/suica|pasmo|ic card/.test(s)) return svgIcon('cash');
    if (/suica|pasmo|icoca|ic card|top up/.test(s)) return svgIcon('card');
    if (/locker|luggage|bag|suitcase|pack/.test(s)) return svgIcon('bag');
    if (/airport|flight|narita|haneda|chitose|kix/.test(s)) return svgIcon('plane');
    if (/bus/.test(s)) return svgIcon('bus');
    if (/shinkansen|train|jr|rail|nozomi|line/.test(s)) return svgIcon('train');
    if (/exit|gate|where|which/.test(s)) return svgIcon('compass');
    if (/visa|customs|passport|bring/.test(s)) return svgIcon('passport');
    if (/blossom|weather|season|rain|zoo|park|festival/.test(s)) return svgIcon('blossom');
    if (/[^\x00-\x7f]/.test(s) && !/[a-z]{3}/.test(s)) return svgIcon('globe');
    return svgIcon('spark');
  }

  function track(status) { try { if (window.gtag) gtag('event', 'ask_' + country, { event_category: 'engagement', status: status, page_path: location.pathname }); } catch (e) {} }
  function load() { try { return JSON.parse(sessionStorage.getItem(KEY) || '[]'); } catch (e) { return []; } }
  function save(h) { try { sessionStorage.setItem(KEY, JSON.stringify(h.slice(-10))); } catch (e) {} }

  var fab = el('button', 'pk-fab', '<span class="pk-face">' + FACE + '</span>Ask Packy');
  fab.type = 'button'; fab.setAttribute('aria-label', 'Ask Packy, your ' + C.name + ' travel buddy'); fab.setAttribute('aria-expanded', 'false');
  var panel = el('div', 'pk-panel');
  panel.hidden = true; panel.setAttribute('role', 'dialog'); panel.setAttribute('aria-labelledby', 'pkT');
  panel.innerHTML = '<div class="pk-head"><span class="pk-face">' + FACE + '</span><div><b id="pkT">Packy</b><span class="pk-tag">' + C.flag + ' ' + esc(C.name) + '</span><span class="pk-tag pk-beta">Beta</span><small>Your ' + esc(C.name) + ' travel buddy</small></div>' +
    '<div class="pk-hb"><button type="button" class="pk-big" aria-pressed="false" aria-label="Make Packy bigger" title="Bigger"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path class="pk-up" d="M14 4h6v6M10 20H4v-6M20 4l-7 7M4 20l7-7"/><path class="pk-dn" d="M19 11h-6V5M5 13h6v6M13 11l7-7M11 13l-7 7"/></svg></button><button type="button" class="pk-new" aria-label="Start a new chat" title="New chat"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 12a8 8 0 1 1-2.34-5.66"/><path d="M20 4v5h-5"/></svg></button><button type="button" class="pk-x" aria-label="Close Packy" title="Close"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div></div>' +
    '<div class="pk-body" aria-live="polite"></div>' +
    '<form class="pk-form" autocomplete="off"><label class="pk-sr" for="pkQ">Your question</label><input id="pkQ" type="text" maxlength="300" placeholder="Ask Packy about ' + esc(C.name) + '…"><button type="submit" class="pk-send" aria-label="Send">&#10148;</button></form>' +
    '<div class="pk-note">Answers come from official sources. Prices and times change, so check before you travel. Booking buttons may be partner links (<a href="/affiliate-disclosure">disclosure</a>). Please don’t type personal details. <a href="/privacy-policy">Privacy</a></div>';
  document.body.appendChild(fab); document.body.appendChild(panel);
  var body = panel.querySelector('.pk-body'), form = panel.querySelector('.pk-form'), input = panel.querySelector('#pkQ'), send = form.querySelector('.pk-send');
  var history = load(), started = false, busy = false;

  function botRow(html, cls) { var r = el('div', 'pk-row'); r.innerHTML = '<span class="pk-face">' + FACE + '</span>'; var m = el('div', 'pk-msg pk-bot' + (cls ? ' ' + cls : ''), html); r.appendChild(m); body.appendChild(r); return r; }
  function meRow(q) { var m = el('div', 'pk-msg pk-me', esc(q)); body.appendChild(m); return m; }
  // one icon per kind of offer (the ticket only for tours and tickets)
  var OFFER_ICON = { insurance: 'health', esim: 'sim', bags: 'bag', transfer: 'van', limousine: 'bus', car: 'car', hotel: 'hotel', tour: 'card', multitour: 'flag', plan: 'map', budget: 'calc', jrpass: 'train', shinkansen: 'train', nex: 'train', skyliner: 'train' };
  function offerHtml(o) {
    if (!o || !o.url || !/^(https:\/\/|\/)/.test(o.url)) return '';
    if (onlyOffers === 'safetywing' && o.partner && !/safetywing\.com/.test(o.url)) return '';
    var ext = /^https:/.test(o.url);
    return '<a class="pk-offer" data-offer="' + esc(o.id || '') + '" href="' + esc(o.url) + '"' + (ext ? ' target="_blank" rel="nofollow noopener sponsored"' : '') + '>' +
      svgIcon(OFFER_ICON[o.id] || (o.partner ? 'card' : 'map')) + '<b>' + esc(o.label) + '</b>' + (o.partner ? '<small>partner link</small>' : '') +
      '<em aria-hidden="true">' + (ext ? '↗' : '→') + '</em></a>' +
      // SafetyWing's reward code under its button (tools/w88_safetywing_reward_code.py, api/_offers.js SW_REWARD)
      (/safetywing\.com/.test(o.url) ? '<p class="pk-swcode">' + svgIcon('gift') + 'Code <b>PACKSMART26</b>: 8 weeks of electronics theft cover free with a new Essential plan. Enter it via a pink camera on the Nomad Insurance page before signing up. New members only; it then renews as a paid add-on.</p>' : '');
  }
  // order under an answer: the booking button, then the official sources, small and last (named, not linked)
  function splitSrc(a) { var m = String(a || '').match(/\n?[ \t]*\**Sources?:\**[ \t]*(.+)\s*$/i); return m ? [a.slice(0, m.index).trim(), m[1]] : [a, '']; }
  function answerHtml(a, guide, offer) {
    var p = splitSrc(a);
    // no "More in our <article>" link on the page (owner, 29 Nov): the reader is already here; Packy should lead to a
    // decision (the booking button), not send them back to read. The emailed chat still lists the guide.
    return fmt(p[0]) + offerHtml(offer) +
      // a trip-planning answer also offers the budget calculator (owner, 29 Nov)
      (offer && offer.id === 'plan' && country === 'japan' ? offerHtml({ id: 'budget', label: 'Japan budget planner', url: '/japan-budget?src=packy_plan' }) : '') +
      (p[1] ? '<p class="pk-src">Source: ' + fmt(p[1]).replace(/^<p>|<\/p>$/g, '') + '</p>' : '');
  }
  function chips(list, label, fact) {
    var old = body.querySelector('.pk-chips'); if (old) old.remove();
    if (!list || !list.length) return;
    var box = el('div', 'pk-chips');
    // "Did you know?" (owner, 26 Nov): a fact that inspires and leads on, in place of one of the three questions
    var fc = null;
    if (fact && fact.t) {
      fc = el('div', 'pk-fact', '<b>Did you know?</b>' + esc(fact.t) + ' <button type="button">Tell me more&nbsp;→</button>');
      var fb = fc.querySelector('button'); if (fb) fb.addEventListener('click', function () { track('fact_more'); ask(fact.q || ('Tell me more: ' + fact.t).slice(0, 220)); });
      track('fact_shown');
    }
    box.appendChild(el('p', 'pk-lbl', label));
    // the chip shows unless the email card sits right above it (6 Dec 2026: an unsent card further up the chat used to hide
    // the chip for good; a tap now scrolls back to that card)
    var lastRow = body.lastElementChild;
    var mailChip = MAIL_OK && history.length >= 2 && history.length > sentN() && !(lastRow && lastRow.querySelector && lastRow.querySelector('form.pk-mail'));
    var known = savedEmail();
    list.forEach(function (q, i) {
      var b = el('button', '', '<span aria-hidden="true">' + icon(q) + '</span>' + esc(q)); b.type = 'button'; b.style.animationDelay = (i * 0.07) + 's';
      b.addEventListener('click', function () { track('chip'); ask(q); }); box.appendChild(b);
    });
    if (fc) box.appendChild(fc);   // the follow-up questions come first; the fact is a bonus below them (owner, 26 Nov)
    // the first questions also offer the trip budget calculator (owner, 29 Nov); not on the calculator itself. Since
    // 16 Dec 2026 (B319, owner: "isn't Packy supposed to have the trip planner in one of these Ask Next?") also Thailand's,
    // and under Ask next after the first answer and every third answer after it, so it is offered without crowding each reply
    var startRow = list === STARTERS && !history.length;
    var nextRow = !startRow && history.length % 3 === 1;
    if (C.planner && (startRow || nextRow) && location.pathname.indexOf(C.planner[1]) !== 0) {
      var pb = el('a', 'pk-planchip', '<span aria-hidden="true">' + svgIcon('calc') + '</span>' + esc(C.planner[0]) + '&nbsp;→');
      pb.href = C.planner[1] + '?src=' + (startRow ? 'packy_start' : 'packy_next'); pb.style.animationDelay = (list.length * 0.07) + 's';
      pb.addEventListener('click', function () { track(startRow ? 'planner_chip' : 'planner_chip_next'); });
      box.appendChild(pb);
    }
    if (mailChip) {
      var m = el('button', 'pk-mailchip', '<span aria-hidden="true">\uD83D\uDCE9</span>' + (known ? (sentN() ? 'Email the updated chat to ' : 'Email this chat to ') + esc(mask(known)) : 'Email me this chat')); m.type = 'button'; m.style.animationDelay = (list.length * 0.07) + 's';
      m.addEventListener('click', function () {
        track(known ? 'email_chip_resend' : 'email_chip'); m.remove();
        if (known) return resend(known);
        var c = emailCard(); if (c) setTimeout(function () { c.scrollIntoView({ block: 'center' }); var i = c.querySelector('input'); if (i) i.focus({ preventScroll: true }); }, 60);
      });
      box.appendChild(m);
    }
    body.appendChild(box);
  }
  function start() {
    if (started) return; started = true;
    botRow(fmt((startKey && C.hellos && C.hellos[startKey]) || C.hello));
    history.forEach(function (h) { meRow(h.q); botRow(answerHtml(h.a, h.guide, h.offer)); });
    var last = history[history.length - 1];
    chips(last && last.next && last.next.length ? last.next : STARTERS, last ? 'Ask next' : 'Try one of these');
  }

  // the Pocket Guide that matches the conversation (from the guide Packy linked last, else the page's topic)
  var POCKET = { 'sapporo-station-guide': ['sapporo', 'Sapporo Station'], 'new-chitose-airport-guide': ['new-chitose', 'New Chitose Airport'],
    'ueno-station-guide': ['ueno', 'Ueno Station'], 'shinjuku-station-guide': ['shinjuku', 'Shinjuku Station'], 'tokyo-station-guide': ['tokyo', 'Tokyo Station'],
    'kyoto-station-guide': ['kyoto', 'Kyoto Station'], 'osaka-station-guide': ['osaka', 'Shin-Osaka and Umeda'], 'narita-airport-guide': ['narita', 'Narita Airport'],
    'haneda-airport-guide': ['haneda', 'Haneda Airport'], 'kansai-airport-guide': ['kix', 'Kansai Airport'], 'hiroshima-to-miyajima': ['miyajima', 'Miyajima'],
    'hiroshima-station-guide': ['hiroshima', 'Hiroshima Station'], 'hakata-station-guide': ['hakata', 'Hakata Station'],
    'kanazawa-station-guide': ['kanazawa', 'Kanazawa Station'], 'shirakawa-go': ['kanazawa', 'Kanazawa Station'], 'hakuba': ['tokyo', 'Tokyo Station'], 'okinawa-guide': ['haneda', 'Haneda Airport'], 'jigokudani-snow-monkey-park': ['tokyo', 'Tokyo Station'], 'ginzan-onsen-winter': ['tokyo', 'Tokyo Station'], 'kusatsu-onsen': ['ueno', 'Ueno Station'], 'nikko-day-trip': ['ueno', 'Ueno Station'], 'kamikochi-spring': ['shinjuku', 'Shinjuku Station'], 'sapporo-snow-festival': ['sapporo', 'Sapporo Station'], 'himeji-castle-day-trip': ['osaka', 'Shin-Osaka and Umeda'], 'japan-cherry-blossoms-2027': ['tokyo', 'Tokyo Station'], 'fushimi-inari-arashiyama': ['kyoto', 'Kyoto Station'], 'asakusa-senso-ji': ['ueno', 'Ueno Station'], 'otaru-day-trip': ['sapporo', 'Sapporo Station'], 'hakodate-guide': ['sapporo', 'Sapporo Station'], 'dazaifu': ['hakata', 'Hakata Station'], 'kumamoto': ['hakata', 'Hakata Station'], 'mt-fuji-day-trip': ['shinjuku', 'Shinjuku Station'], 'nara-day-trip': ['kyoto', 'Kyoto Station'], 'kinosaki-onsen': ['kyoto', 'Kyoto Station'], 'arima-onsen': ['osaka', 'Shin-Osaka and Umeda'], 'matsumoto-castle': ['shinjuku', 'Shinjuku Station'], 'kamakura-day-trip': ['tokyo', 'Tokyo Station'], 'hakone-day-trip': ['shinjuku', 'Shinjuku Station'], 'fukui-dinosaur-museum': ['kanazawa', 'Kanazawa Station'], 'tateyama-kurobe-alpine-route': ['kanazawa', 'Kanazawa Station'],
    'takayama-station-guide': ['takayama', 'Takayama Station'], 'nagoya-station-guide': ['nagoya', 'Nagoya Station'], 'shibuya-station-guide': ['shibuya', 'Shibuya Station'] };
  var TOPIC_POCKET = { sapporo: 'sapporo-station-guide', 'new-chitose': 'new-chitose-airport-guide', ueno: 'ueno-station-guide', shinjuku: 'shinjuku-station-guide',
    tokyo: 'tokyo-station-guide', kyoto: 'kyoto-station-guide', nara: 'kyoto-station-guide', hakone: 'shinjuku-station-guide', osaka: 'osaka-station-guide', miyajima: 'hiroshima-to-miyajima', hiroshima: 'hiroshima-station-guide', fukuoka: 'hakata-station-guide', kanazawa: 'kanazawa-station-guide', takayama: 'takayama-station-guide', nagoya: 'nagoya-station-guide', shibuya: 'shibuya-station-guide' };
  // email and chat stay in step: how many answers the last email held (this visit), and the address, remembered on this
  // device only (localStorage), so an updated chat is one tap away. "Use another email" forgets it.
  // how long the chat was when it was last emailed; a new chat (the ↻ button) starts again from 0 (6 Dec 2026: after a
  // new chat the "Email the updated chat" chip waited until the new chat outgrew the old one)
  // the count is kept with the chat's first question, so a count left by an earlier chat never counts for this one
  function chatId() { return history.length ? String(history[0].q || '').slice(0, 80) : ''; }
  function sentN() { try { var v = String(sessionStorage.getItem('packy_sent_n') || ''), i = v.indexOf('|'); if (i < 0) return 0;
    var n = +v.slice(0, i) || 0; return v.slice(i + 1) === chatId() && n <= history.length ? n : 0; } catch (e) { return 0; } }
  function markSent() { try { sessionStorage.setItem('packy_sent_n', history.length + '|' + chatId()); } catch (e) {} }
  function savedEmail() { try { var v = localStorage.getItem('packy_email') || ''; return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v) ? v : ''; } catch (e) { return ''; } }
  function keepEmail(v) { try { if (v) localStorage.setItem('packy_email', v); else localStorage.removeItem('packy_email'); } catch (e) {} }
  function mask(v) { var p = v.split('@'); return p[0].charAt(0) + '…@' + p[1]; }
  function postMail(body2) {
    return fetch('/api/email-chat', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body2) })
      .then(function (x) { return x.json().then(function (d) { return [x.ok, d]; }); });
  }
  function mailBody(em, again) {
    var last = history[history.length - 1];
    var g = null; history.forEach(function (h) { if (h.guide) g = h.guide; });
    return { email: em, tips: false, again: !!again, country: country, page: location.pathname, next: (last && last.next) || [], pocket: pocketFor(g),
      items: history.map(function (h) { return { q: h.q, a: h.a, offer: h.offer ? { label: h.offer.label, url: h.offer.url } : null, guide: h.guide || null }; }) };
  }
  function resend(em) {
    var r = botRow('<div class="pk-card pk-sent"><b>' + svgIcon('mail') + 'Sending the updated chat to ' + esc(mask(em)) + '…</b></div>'); r.querySelector('.pk-msg').style.background = 'transparent';
    var ch = body.querySelector('.pk-chips'); if (ch) body.insertBefore(r, ch); scrollToQ(r);
    var c = r.querySelector('.pk-sent');
    postMail(mailBody(em, true)).then(function (x) {
      if (!x[0] || !x[1].ok) { c.innerHTML = '<b>Sorry, that did not send</b><p>' + esc((x[1] && x[1].error) || 'Please try again.') + '</p>'; track('email_error'); chips(lastNext(), 'Ask next'); return; }
      markSent(); track('email_resent');
      c.innerHTML = '<b>✅ Updated chat sent to ' + esc(mask(em)) + '</b><p>It has every question so far, and a button to carry on here. <button type="button" class="pk-other">Use another email</button></p>';
      c.querySelector('.pk-other').addEventListener('click', function () { keepEmail(''); track('email_other'); c.querySelector('p').remove(); var k = emailCard(true); if (k) { var i = k.querySelector('input'); if (i) i.focus(); } });
    }).catch(function () { c.innerHTML = '<b>Packy needs an internet connection to send the email.</b>'; chips(lastNext(), 'Ask next'); });
  }
  function lastNext() { var l = history[history.length - 1]; return l && l.next && l.next.length ? l.next : STARTERS; }
  function once(k) { try { if (sessionStorage.getItem('packy_' + k)) return false; sessionStorage.setItem('packy_' + k, '1'); } catch (e) {} return true; }
  function pocketFor(guide) {   // the Pocket Guide's key (e.g. 'narita'), or '' for none
    var slug = guide && guide.url ? guide.url.split('/').pop().split('#')[0] : '';
    var p = POCKET[slug] || POCKET[TOPIC_POCKET[topic]]; return p ? p[0] : '';
  }
  // 9 Dec 2026 (owner, cherry blossom audit: the Tokyo Station Pocket Guide under "when is cherry blossom season?"): a
  // Pocket Guide only when it fits, that is the answer is about a station or airport guide's place, or the question is
  // about getting around (trains, stations, luggage, cash, exits)
  var GETTING = /station|airport|terminal|train|shinkansen|subway|metro|\bbus|taxi|locker|luggage|\bbags?\b|suitcase|\bexits?\b|platform|arriv|landing|transfer|connect|get (to|from|there|back|around)|getting (to|from|around)|how far|\batm\b|cash|ic card|suica|pasmo|icoca|offline|wi-?fi|toilet|lost (my|a|an|our)/i;
  function pocketFits(q, guide) {
    var slug = guide && guide.url ? guide.url.split('/').pop().split('#')[0] : '';
    return /-(station|airport)-guide$|^hiroshima-to-miyajima$/.test(slug) || GETTING.test(q);
  }
  // 9 Dec 2026 (owner): past the question limit, a friendly pause with a countdown; the question goes back in the box
  // and an "Ask it again" button appears when the time is up
  function pause(q, d) {
    input.value = q;
    var secs = Math.max(1, +d.retry || 60), daily = d.limit === 'daily';
    var r = botRow('<p>' + esc(d.error) + '</p><p class="pk-cdl"></p>', 'pk-err'), line = r.querySelector('.pk-cdl');
    var mmss = function (n) { return Math.floor(n / 60) + ':' + ('0' + n % 60).slice(-2); };
    if (daily) {
      line.innerHTML = 'Back in about ' + Math.max(1, Math.round(secs / 3600)) + ' hour' + (secs >= 5400 ? 's' : '') + '.' +
        (country === 'japan' ? ' <a href="/japan?src=packy_limit">Browse our Japan guides&nbsp;→</a>' : '');
      track('limit_daily'); return;
    }
    var tick = function () {
      if (secs <= 0) {
        clearInterval(iv); line.innerHTML = '<b>Ready when you are.</b> ';
        var b = el('button', 'pk-chip', 'Ask it again'); b.type = 'button';
        b.onclick = function () { b.disabled = true; ask(input.value || q); };
        line.appendChild(b); return;
      }
      line.innerHTML = 'You can ask again in <b>' + mmss(secs) + '</b>'; secs--;
    };
    var iv = setInterval(tick, 1000); tick();
    track('limit_visitor');
  }
  function pocketCard(guide) {
    var slug = guide && guide.url ? guide.url.split('/').pop().split('#')[0] : '';
    var p = POCKET[slug] || POCKET[TOPIC_POCKET[topic]];
    var html = p
      ? '<a class="pk-soft" href="/' + p[0] + '-pocket?src=packy">📱 ' + esc(p[1]) + ' Pocket Guide · no app, works offline&nbsp;→</a></div>'
      : '<a class="pk-soft" href="/japan?src=packy#pocket-hub">📱 Pocket Guides for ' + esc(C.name) + '\'s airports and stations · no app, work offline&nbsp;→</a>';
    // a quiet footnote at the end of Packy's last answer, not a card of its own (owner, 26 Nov)
    var bots = body.querySelectorAll('.pk-msg.pk-bot'), last = bots[bots.length - 1];
    html = '<span class="pk-hint">You may find this helpful:</span> ' + html;   // a friend's suggestion, not a promotion (owner, 26 Nov)
    if (last) { var d = el('div', 'pk-pocket', html); last.appendChild(d); } else botRow(html);
    track('pocket_card');
  }
  function emailCard(force) {
    if (!history.length) { botRow('Ask me something first, then I can email you the whole chat.'); scrollDown(); return; }
    var old = body.querySelector('form.pk-mail'); if (old) { var i0 = old.querySelector('input'); if (i0) i0.focus(); old.scrollIntoView({ block: 'center' }); return; }
    var r = botRow('<form class="pk-card pk-mail" novalidate><b>' + svgIcon('mail') + 'Get this chat by email</b>' +
      '<div class="pk-quick"><input type="email" name="email" autocomplete="email" inputmode="email" required placeholder="Your email" aria-label="Your email"><button type="submit">Send</button></div>' +
      '<span class="pk-fine">Just this chat, with the official links. <a href="/privacy-policy">Privacy</a></span></form>');
    r.querySelector('.pk-msg').style.background = 'transparent';
    var card = r.querySelector('form'), btn = card.querySelector('button'), inp = card.querySelector('input');
    var post = postMail;
    card.addEventListener('submit', function (e) {
      e.preventDefault();
      var em = inp.value.trim(); if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em)) { inp.focus(); inp.style.borderColor = '#E94560'; return; }
      btn.disabled = true; btn.textContent = '…';
      post(mailBody(em, !!force))
        .then(function (x) {
          if (!x[0] || !x[1].ok) { btn.disabled = false; btn.textContent = 'Send'; botRow(esc((x[1] && x[1].error) || 'Sorry, that did not work.'), 'pk-err'); track('email_error'); return; }
          track('email_sent'); markSent(); keepEmail(em);
          var mc = body.querySelector('.pk-mailchip'); if (mc) mc.remove();
          // step 2: trip tips, a clear separate yes
          card.outerHTML = '<div class="pk-card pk-mail"><b>✅ Sent to ' + esc(em) + '</b><p>Want trip tips for ' + esc(C.name) + ' before you go?</p>' +
            '<div class="pk-row2"><button type="button" class="pk-yes">Yes please</button><button type="button" class="pk-no">No thanks</button></div></div>';
          var c2 = r.querySelector('.pk-mail');
          c2.querySelector('.pk-no').addEventListener('click', function () { c2.innerHTML = '<b>✅ Sent to ' + esc(em) + '</b><p>Check your inbox (and spam, just in case). Safe travels! ' + C.flag + '</p>'; track('tips_no'); });
          c2.querySelector('.pk-yes').addEventListener('click', function () {
            // step 3: the trip month, one tap
            var d = new Date(); d.setDate(1); var chips = '';
            for (var i = 0; i < 8; i++) { var v = d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2); chips += '<button type="button" class="pk-mo" data-m="' + v + '">' + d.toLocaleString('en', { month: 'short' }) + (d.getMonth() === 0 || i === 0 ? ' ' + d.getFullYear() : '') + '</button>'; d.setMonth(d.getMonth() + 1); }
            c2.innerHTML = '<b>Great! When is your trip?</b><div class="pk-row2">' + chips + '<button type="button" class="pk-mo" data-m="">Not sure</button></div><span class="pk-fine">You can unsubscribe any time.</span>';
            [].forEach.call(c2.querySelectorAll('.pk-mo'), function (m) {
              m.addEventListener('click', function () {
                var trip = m.getAttribute('data-m'); [].forEach.call(c2.querySelectorAll('.pk-mo'), function (z) { z.disabled = true; });
                post({ update: true, email: em, tips: true, trip: trip, country: country, qs: history.map(function (h) { return h.q; }).slice(-10) }).then(function (x) {
                  c2.innerHTML = x[0] && x[1].ok ? '<b>🎉 You’re on the list</b><p>We’ll send a few useful tips before your trip. Check your inbox for your chat now.</p>'
                    : '<b>Your chat is on its way</b><p>' + esc((x[1] && x[1].error) || 'We could not save the trip tips, sorry.') + '</p>';
                  track(x[0] && x[1].ok ? 'tips_yes' : 'tips_error');
                }).catch(function () { c2.innerHTML = '<b>Your chat is on its way</b><p>We could not save the trip tips without a connection.</p>'; });
              });
            });
          });
        })
        .catch(function () { btn.disabled = false; btn.textContent = 'Send'; botRow('Packy needs an internet connection to send the email.', 'pk-err'); });
    });
    track('email_card'); return r;
  }
  function scrollDown() { body.scrollTop = body.scrollHeight; }
  // show a new answer from its start: the traveller's question at the top, the answer below it, the next questions last
  function scrollToQ(m) { if (!m) return scrollDown(); var top = m.offsetTop - 10; if (still) body.scrollTop = top; else try { body.scrollTo({ top: top, behavior: 'smooth' }); } catch (e) { body.scrollTop = top; } }
  var lastFact = -9;   // the answer number the last "Did you know?" was shown on
  function ask(q) {
    q = (q || '').trim(); if (q.length < 5 || busy) { input.focus(); return; }
    open(true); busy = true;
    var c = body.querySelector('.pk-chips'); if (c) c.remove();
    var mine = meRow(q); var wait = botRow('<span class="pk-dots" aria-label="Packy is checking the official sources"><i></i><i></i><i></i></span>'); scrollDown();
    send.disabled = true; input.value = '';
    fetch('/api/ask', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ q: q, prev: history.length ? history[history.length - 1].q : '', ctx: history.slice(-3).map(function (h) { return { q: h.q, a: String(h.a || '').slice(0, 600) }; }), qs: history.slice(0, -3).map(function (h) { return String(h.q || '').slice(0, 200); }), country: country, topic: topic, page: startKey }) })
      .then(function (r) { return r.json().then(function (d) { return [r.ok, d]; }); })
      .then(function (x) {
        var ok = x[0], d = x[1]; wait.remove();
        if (d && d.limit) { pause(q, d); return; }
        if (!ok || !d.ok) { botRow(esc((d && d.error) || 'Sorry, something went wrong. Please try again.'), 'pk-err'); chips(STARTERS, 'Or try one of these'); track('error'); return; }
        botRow(answerHtml(d.answer, d.guide, d.offer));
        // never offer again a question already asked or already suggested in this chat (6 Dec 2026: "Osaka se Kyoto kaise
        // jayein?" kept coming back after it was asked)
        var key = function (s) { return String(s || '').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ' ').trim(); };
        var seen = {}; history.concat([{ q: q }]).forEach(function (h) { seen[key(h.q)] = 1; (h.next || []).forEach(function (x) { seen[key(x)] = 1; }); });
        var fresh = (d.next || []).filter(function (x) { return !seen[key(x)]; });
        var next = fresh.length ? fresh : STARTERS.filter(function (s) { return !seen[key(s)]; });
        history.push({ q: q, a: d.answer, guide: d.guide, offer: d.offer || null, next: fresh }); save(history); track('answered');
        var n = history.length;
        // the Pocket Guide footnote (owner, 26 Nov): once per place per visit, the first time an answer is about a place
        // that has a guide (Narita, Tokyo Station...); otherwise the general link once, from the second answer on.
        // Never next to a partner offer: then it waits for the next answer, so each answer carries at most one extra.
        var pk = pocketFor(d.guide);
        if (country === 'japan' && !(d.offer && d.offer.partner) && (pk || n >= 2) && pocketFits(q, d.guide) && once('pocket_' + (pk || 'hub'))) pocketCard(d.guide);
        if (MAIL_OK && n === 3 && !savedEmail() && once('email')) emailCard();
        // facts are a treat: from the second answer, then at most every third answer, never next to a partner offer
        var fact = (d.fact && n >= 2 && n - lastFact >= 3 && !(d.offer && d.offer.partner)) ? d.fact : null;
        if (fact) lastFact = n;
        chips(next, 'Ask next', fact);
      })
      .catch(function () { wait.remove(); botRow('Packy needs an internet connection 📶 Please try again when you are online.', 'pk-err'); track('offline'); })
      .then(function () { busy = false; send.disabled = false; scrollToQ(mine); });
  }
  function open(fromAsk) {
    hideTip(); start();
    if (panel.hidden) { panel.hidden = false; fab.hidden = true; fab.setAttribute('aria-expanded', 'true'); track('open'); }
    if (!fromAsk) { var qs = body.querySelectorAll('.pk-me'); scrollToQ(qs[qs.length - 1]); setTimeout(function () { input.focus({ preventScroll: true }); }, 60); }
  }
  function close() { panel.hidden = true; fab.setAttribute('aria-expanded', 'false'); syncFab(); fab.focus(); }
  function reset() { history = []; save(history); try { sessionStorage.removeItem('packy_sent_n'); } catch (e) {} body.innerHTML = ''; started = false; start(); input.focus(); track('new_chat'); }
  fab.addEventListener('click', function () { open(false); });
  panel.querySelector('.pk-x').addEventListener('click', close);
  panel.querySelector('.pk-new').addEventListener('click', reset);
  // bigger or smaller panel, remembered on this device (owner, 2 Dec 2026)
  var big = panel.querySelector('.pk-big');
  function setBig(on, user) {
    panel.classList.toggle('pk-wide', on);
    big.setAttribute('aria-pressed', on ? 'true' : 'false');
    big.setAttribute('aria-label', on ? 'Make Packy smaller' : 'Make Packy bigger');
    big.title = on ? 'Smaller' : 'Bigger';
    if (user) { try { localStorage.setItem('packy_big', on ? '1' : '0'); } catch (e) {} track(on ? 'expand' : 'shrink'); }
  }
  try { if (localStorage.getItem('packy_big') === '1') setBig(true); } catch (e) {}
  big.addEventListener('click', function () { setBig(!panel.classList.contains('pk-wide'), true); input.focus(); });
  panel.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
  body.addEventListener('click', function (e) { var a = e.target.closest && e.target.closest('.pk-offer'); if (a) { try { if (window.gtag) gtag('event', 'ask_' + country, { event_category: 'engagement', status: 'offer_click', offer: a.getAttribute('data-offer'), page_path: location.pathname }); } catch (x) {} } });
  form.addEventListener('submit', function (e) { e.preventDefault(); ask(input.value); });

  // a one-time hello bubble next to the button, once per visit
  var tip = el('div', 'pk-tip', 'Questions about ' + esc(C.name) + '? Ask me! 👋<button type="button" aria-label="Dismiss">&times;</button>');
  tip.hidden = true; document.body.appendChild(tip);
  function hideTip() { tip.hidden = true; }
  tip.querySelector('button').addEventListener('click', hideTip);
  tip.addEventListener('click', function (e) { if (e.target === tip) open(false); });

  // keep the button clear of the guides' bottom "Pocket Guide" bar, and hidden while an inline Packy box is on screen
  var inlineOn = false, bar = document.getElementById('psPocketBar');
  function syncFab() {
    if (!panel.hidden) return;
    fab.hidden = inlineOn;
    var lift = (bar && bar.classList.contains('on')) ? bar.getBoundingClientRect().height : 0;
    var b = lift ? (lift + 12) : 16;
    fab.style.bottom = lift ? b + 'px' : '';
    tip.style.bottom = (b + 62) + 'px';
    if (fab.hidden) hideTip();
  }
  if (bar && 'MutationObserver' in window) new MutationObserver(syncFab).observe(bar, { attributes: true, attributeFilter: ['class', 'hidden', 'style'] });
  window.addEventListener('resize', syncFab);
  var target = hideWhen && document.querySelector(hideWhen);
  if (target && 'IntersectionObserver' in window) new IntersectionObserver(function (e) { inlineOn = e[0].isIntersecting; syncFab(); }).observe(target);
  syncFab();
  var seen = false; try { seen = sessionStorage.getItem(HINT) === '1'; } catch (e) {}
  if (!seen && !history.length) setTimeout(function () {
    if (!panel.hidden || fab.hidden) return;
    tip.hidden = false; if (!still) { fab.classList.add('pk-hello'); }
    try { sessionStorage.setItem(HINT, '1'); } catch (e) {}
    setTimeout(hideTip, 7000);
  }, 5000);

  // "Continue this chat with Packy" from the email: the chat is in the link after #packy= (compressed), never on a server
  // a booking button or guide link from the email link: our own pages, or the partner hosts Packy uses (never any other site)
  var PARTNER_HOST = /^https:\/\/([a-z0-9]+\.tpx\.li|tpx\.li|[a-z0-9]+\.tpo\.lu|www\.getyourguide\.com|www\.viator\.com|www\.japan-bullettrain\.com|www\.safetywing\.com)\//;   // 2 Dec 2026: + tpo.lu (Sub ID links) and Viator
  function linkOk(x, offer) {
    if (!Array.isArray(x) || typeof x[0] !== 'string' || typeof x[1] !== 'string') return null;
    var site = /^\/[a-z0-9\/#-]*$/i.test(x[1]), ext = offer && PARTNER_HOST.test(x[1]);
    if (!site && !ext) return null;
    return offer ? { id: 'email', label: x[0].slice(0, 80), url: x[1], partner: ext } : { title: x[0].slice(0, 80), url: x[1] };
  }
  function restore() {
    var m = /[#&]packy=([A-Za-z0-9_-]{8,12000})/.exec(location.hash); if (!m) return;
    try { window.history.replaceState(null, '', location.pathname + location.search); } catch (e) {}
    function welcome(t) { open(false); var ch = body.querySelector('.pk-chips'); var r = botRow(t); if (ch) body.insertBefore(r, ch); setTimeout(function () { body.scrollTop = r.offsetTop - 10; }, 150); track('email_return'); }
    if (!window.DecompressionStream || !window.Response) return welcome('👋 Welcome back! Your chat is in your email. Ask me your next question here.');
    var b64 = m[1].replace(/-/g, '+').replace(/_/g, '/'); while (b64.length % 4) b64 += '=';
    var bin = atob(b64), bytes = new Uint8Array(bin.length); for (var i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).text().then(function (t) {
      var d = JSON.parse(t);
      if (!d || d.c !== country || !Array.isArray(d.i)) throw 0;
      var h = d.i.slice(-10).filter(function (x) { return Array.isArray(x) && typeof x[0] === 'string' && typeof x[1] === 'string'; })
        .map(function (x) { return { q: x[0].slice(0, 300), a: x[1].slice(0, 4000), offer: linkOk(x[2], true), guide: linkOk(x[3], false), next: [] }; });
      if (!h.length) throw 0;
      h[h.length - 1].next = (Array.isArray(d.n) ? d.n : []).filter(function (x) { return typeof x === 'string'; }).slice(0, 3).map(function (x) { return x.slice(0, 120); });
      history = h; save(history); markSent(); once('pocket'); once('email');
      body.innerHTML = ''; started = false;
      welcome('👋 Welcome back! Here is your chat from the email. Ask your next question below, and I can send you the updated chat.');
    }).catch(function () { welcome('👋 Welcome back! I could not open the chat from that link, but it is all in your email. Ask me your next question here.'); });
  }
  restore();

  window.Packy = { open: function () { open(false); }, ask: ask, count: function () { return history.length; } };
})();
