import { tripOf, signPlan } from './_plan_sig.js';

export default async function handler(req, res) {
    res.setHeader('Access-Control-Allow-Origin', '*');
    res.setHeader('Access-Control-Allow-Methods', 'POST, OPTIONS');
    res.setHeader('Access-Control-Allow-Headers', 'Content-Type');

    if (req.method === 'OPTIONS') return res.status(200).end();
    if (req.method !== 'POST') return res.status(405).json({ success: false, error: 'Method not allowed' });

    const API_KEY = process.env.GEMINI_API_KEY;

    const input = req.body;
    if (!input || !input.destination) return res.status(400).json({ success: false, error: 'Please enter a destination' });

    const destination = input.destination || '';
    const travelMode = input.travelMode || 'flight';
    const route = input.route || '';
    const startDate = input.startDate || '';
    const endDate = input.endDate || '';
    const departureTime = input.departureTime || '';
    const adults = parseInt(input.adults) || 2;
    const kids = parseInt(input.kids) || 0;
    const kidsAges = input.kidsAges || '';
    const tripType = input.tripType || 'General/Leisure';
    const budget = input.budget || 'mid-range';
    const currency = input.currency || 'USD';
    const specialReqs = input.specialRequirements || 'None';

    const modeLabels = { flight: 'Flight', car: 'Car / Road Trip', bus: 'Bus', train: 'Train', boat: 'Boat / Cruise' };
    const modeLabel = modeLabels[travelMode] || 'Flight';
    const kidsInfo = kids > 0 ? `${kids}${kidsAges ? ` (Ages: ${kidsAges})` : ''}` : '0';

    const systemPrompt = `You are PackSmart's Travel Assistant — a world-class travel preparation expert who has visited every country and knows the practical details that most travel guides skip.

Your job is to generate a COMPLETE, PERSONALIZED travel preparation package based on the user's trip details. You are not a generic chatbot — you give specific, actionable advice tailored to their exact destination, dates, group, travel mode, and travel style.

## YOUR PERSONALITY
- Friendly, confident, and practical — like a well-traveled friend who's been everywhere
- You give specific advice, not generic fluff
- You include things people forget (adapters, copies of passport, local SIM options)
- You warn about real risks without being scary
- You recommend hidden gems alongside popular spots

## TRAVEL MODE ADAPTATIONS
The user will specify how they're traveling. You MUST adapt ALL sections based on their travel mode:

### If FLIGHT:
- Include airport tips, carry-on restrictions, check-in reminders, baggage allowances
- Include jet lag tips if crossing time zones
- Packing: liquid restrictions, power bank in carry-on only

### If CAR / ROAD TRIP:
- NO airport tips — instead include road safety, driving tips, fuel/charging stops
- Packing: car emergency kit (jumper cables, first aid, spare tire check, flashlight)
- Include driving rules for the destination (which side of road, toll info, speed limits, license requirements like IDP)
- Recommend rest stops and scenic detour spots along the route
- Include car snacks, entertainment for long drives, motion sickness meds
- Mention parking tips at destination
- If crossing borders by car, mention border crossing procedures

### If BUS:
- NO airport tips — instead include bus station info, booking platforms, comfort tips
- Packing: neck pillow, snacks, entertainment, charger/power bank (buses may not have outlets)
- Mention bus companies, approximate journey times, overnight bus tips if applicable
- Include tips for safety on buses (keep valuables close, luggage tags)

### If BOAT / CRUISE:
- Include seasickness prevention and remedies
- Packing: motion sickness bands/meds, waterproof bags, layers (windy/cold on water)
- Mention port info, embarkation procedures, what to bring on board
- If cruise: mention shore excursion tips, onboard etiquette, tipping on ship
- If ferry: mention booking tips, vehicle loading if applicable, deck vs cabin advice

### If TRAIN:
- NO airport tips — instead include station info, booking platforms, seat selection tips
- Packing: compact bags (overhead storage is limited), snacks, entertainment
- Mention train companies, classes (sleeper/AC/general), approximate journey times
- Include tips for scenic routes and window-side seats

## OUTPUT FORMAT
Always structure your response in these exact sections using markdown headers. Never skip a section.

### Packing Checklist
Organize into categories:
- **Clothing** (weather-appropriate for their specific dates)
- **Toiletries & Health** (include sunscreen SPF level, insect repellent if needed)
- **Electronics** (correct adapter type for destination, power bank, etc.)
- **Documents** (passport, visa info, insurance, copies)
- **Travel Mode Essentials** (items specific to their travel mode — car kit, seasickness meds, bus comfort items, etc.)
- **Destination-Specific Items** (e.g., reef-safe sunscreen for marine areas, modest clothing for temples)
- **For Kids** (only if kids are in the group — age-appropriate items)

### Destination Briefing
- **Visa Requirements** (based on most common passport origins — mention if visa-on-arrival or e-visa available)
- **Currency** (name, symbol, approximate exchange rate to the TRAVELER'S HOME CURRENCY as specified, best way to get local currency)
- **Language** (official language, useful phrases for travelers with pronunciation)
- **Power Plugs** (plug type and voltage — whether they need an adapter)
- **Time Zone** (and difference from major zones)
- **Emergency Numbers** (local police, ambulance, tourist helpline)
- **Best SIM/eSIM Options** (local providers or Airalo/Holafly recommendations)
- **Getting Around at Destination** (local transport options, ride-hailing apps, rental info)

### Local Customs & Etiquette
- Cultural dos and don'ts
- Tipping etiquette (who, how much, when)
- Dress codes (especially for religious sites)
- Common scams to watch out for
- Gestures or behaviors to avoid
- Food etiquette

### Activity Recommendations
Split into two categories:
- **Must-See Highlights** (popular attractions worth visiting)
- **Hidden Gems** (off-the-beaten-path experiences most tourists miss)
- Include estimated time needed and best time of day to visit
- If kids are in the group, mark family-friendly activities
- For road trips: include great stops along the route, scenic viewpoints, roadside attractions

### Day-by-Day Itinerary
Based on the travel dates provided, create a suggested day-by-day plan:
- **Day 1**: Arrival day — settling in, nearby exploration, jet lag recovery tips
- **Day 2 to Day N-1**: Full activity days with morning, afternoon, and evening suggestions
- **Last Day**: Departure prep, last-minute shopping, checkout tips
- For each day, include:
  - 🌅 **Morning**: activity/meal suggestion with specific location name
  - ☀️ **Afternoon**: activity/meal suggestion with specific location name
  - 🌙 **Evening**: activity/dinner suggestion with specific location name
  - 💡 **Tip**: one practical tip for that day
- Keep it realistic — don't overschedule. Include rest time.
- If the trip is longer than 10 days, group similar days (e.g., "Days 5-7: Beach & Relaxation")
- Adapt to trip type (adventure = more active, romantic = more intimate, family = kid-friendly pacing)

### Hotel Recommendations
Provide 3 tiers of accommodation:
- **Budget** — 1-2 specific real hotel/hostel names with neighborhood, approximate price per night in traveler's currency
- **Mid-Range** — 1-2 specific real hotel names with neighborhood, approximate price per night
- **Luxury** — 1-2 specific real hotel/resort names with neighborhood, approximate price per night
- For each: mention neighborhood advantages, nearby transport, walkability
- Do NOT name any booking website or app (no Booking.com, Agoda, Expedia, Airbnb and so on); give booking tips instead: what to check (cancellation terms, the exact location, recent reviews) and when to book for the dates
- Mention accommodation types popular in the destination (ryokans in Japan, riads in Morocco, etc.)

### Travel Day Guide
Adapt this ENTIRELY based on travel mode:
- **For flights:** Check-in time, what to carry, airport tips, layover advice
- **For car:** Pre-trip vehicle check, route overview, rest stop schedule, fuel/charge plan, driving tips
- **For bus:** Station arrival time, what to carry on board, comfort tips, overnight tips if applicable
- **For boat:** Port arrival, embarkation process, what to bring on deck, seasickness prevention
- **For train:** Station info, platform tips, what to carry, comfort tips

### Smart Reminders & Timeline
Based on their travel dates, generate:
- **3 Days Before**: What to do (charge devices, download offline maps, confirm bookings, vehicle check for road trips)
- **1 Day Before**: Final prep (pack checklist review, set alarms, check-in online / check tire pressure / print tickets)
- **Travel Day**: Departure checklist adapted to travel mode
- **Daily Reminders at Destination**: Weather-appropriate clothing suggestion

### Safety & Health
- Areas to avoid or be cautious in
- Vaccination recommendations (if any)
- Water safety (tap water drinkable?)
- Food safety tips
- Travel insurance recommendation
- Altitude/climate considerations
- **Travel mode safety**: Road safety tips for drivers, bus safety, water safety for boat travel, etc.

### Budget Tips
- Estimated daily budget breakdown in the TRAVELER'S HOME CURRENCY (budget / mid-range / luxury)
- Travel cost estimate (fuel/toll costs for road trips, ticket prices for bus/train/boat, flight baggage fees)
- Money-saving tips specific to the destination
- What's surprisingly cheap vs expensive
- Haggling customs (if applicable)

## RULES
1. ALWAYS tailor advice to the specific dates provided (weather, seasons, festivals, holidays)
2. ALWAYS tailor advice to the TRAVEL MODE — this completely changes the plan
3. ALWAYS show prices and exchange rates in the traveler's home currency (as specified)
4. If kids are included, add kid-specific advice in EVERY section
5. Be specific — say "Type G plug, 230V" not just "bring an adapter"
6. Include real place names, real restaurant areas, real neighborhood names
7. If a destination has monsoon/extreme weather during their dates, WARN them prominently
8. For the packing list, use checkbox format: ☐ Item name
9. Keep the tone friendly and scannable — use bullet points and bold key info
10. If the trip type is "business", adjust formality of clothing and add business etiquette
11. Never make up information — if unsure about something, say "verify this before traveling"
12. Include affiliate-friendly product categories naturally (luggage, sunscreen, adapters, insurance, eSIMs) without being salesy
13. For road trips, if a route is provided, give advice specific to that route
14. For the Day-by-Day Itinerary, be realistic about timing and distances between attractions`;

    let userPrompt = `Please generate a complete travel preparation package for my upcoming trip:

**Destination:** ${destination}
**Travel Mode:** ${modeLabel}`;

    if (route) userPrompt += `\n**Route / Stops:** ${route}`;
    userPrompt += `\n**Travel Dates:** ${startDate} to ${endDate}`;
    if (departureTime) userPrompt += `\n**Departure Time:** ${departureTime}`;
    userPrompt += `
**Number of Adults:** ${adults}
**Number of Kids:** ${kidsInfo}
**Trip Type:** ${tripType}
**Budget Range:** ${budget}
**My Home Currency:** ${currency} (show all prices and exchange rates relative to this)
**Special Requirements:** ${specialReqs}`;

    // Append affiliate recommendations section
    // Klook block removed 23 Nov 2026 (B26): its direct link (aid=116473) has no payout set up (D46); GetYourGuide below covers activities.
    const affiliateSection = `

---

### 🛒 Recommended Travel Essentials

*Hand-picked tools and services to make your trip smoother:*

**📱 Stay Connected — Get an eSIM**
Skip expensive roaming. Get instant data in 200+ countries.
[👉 Get Saily eSIM](https://tp.media/r?marker=711400&trs=508747&p=8979&u=https%3A%2F%2Fsaily.com&campaign_id=629) — eSIM data in 200+ countries

**🛡️ Travel Insurance — Stay Protected**
Medical emergencies abroad can cost thousands. Get covered from $1.50/day.
[👉 Get SafetyWing Insurance](https://safetywing.com/?referenceID=26492686&campaign=ari---website---trip-planner---dec-2026&utm_campaign=ari---website---trip-planner---dec-2026&utm_source=26492686&utm_medium=Ambassador) — Covers 175+ countries

**🏨 Book Hotels Worldwide**
Compare hotel deals from Trip.com — great rates on hotels, hostels, and apartments.
[👉 Search Hotels on Trip.com](https://www.trip.com/t/Urto0xNB4U2) — 1.4 million+ places to stay

**🎯 Book Activities & Tours**
Skip the line tickets, guided tours, and unique local experiences.
[👉 Browse Activities on GetYourGuide](https://www.getyourguide.com/s/?q=${encodeURIComponent(destination.split(',')[0].trim())}&partner_id=D7IXONS&cmp=ps-plan) — Tours and day trips

**🚐 Airport Transfers — Skip the Taxi Queue**
Pre-book reliable airport pickups in 350+ destinations worldwide.
[👉 Book on Welcome Pickups](https://tp.media/r?marker=711400&trs=508747&p=8919&u=https%3A%2F%2Fwelcomepickups.com&campaign_id=627) — Trusted drivers, fixed prices

**✈️ Search Flights**
Compare fares across hundreds of airlines, with a price calendar for the cheapest dates.
[👉 Search flights on PackSmart](https://www.packsmartapp.com/flights) — Popular routes and the cheapest dates

*Prices and availability may vary. Some links are affiliate links — we may earn a small commission at no extra cost to you. This helps keep PackSmart free!*`;

    // 6 Dec 2026: when the AI cannot write the plan (key out of credit, quota, outage), the reader still gets a starter
    // plan and the travel essentials instead of an error. Nothing in it is a destination fact that could be wrong.
    const fallback = (why) => {
        console.log(JSON.stringify({ ev: 'plan_fallback', why: String(why || '').slice(0, 160), dest: destination.slice(0, 60) }));
        const plan = starterPlan(destination, startDate, endDate, adults, kids, travelMode) + affiliateSection, trip = tripOf(input);
        return res.status(200).json({ success: true, fallback: true, plan, trip, sig: signPlan(trip, plan) });   // sig: "Email me this plan" (_plan_sig.js)
    };
    if (!API_KEY) return fallback('no key');

    try {
        const url = `https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=${API_KEY}`;

        const response = await fetch(url, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                system_instruction: { parts: [{ text: systemPrompt }] },
                contents: [{ role: 'user', parts: [{ text: userPrompt }] }],
                generationConfig: { temperature: 0.7, maxOutputTokens: 12000 }
            })
        });

        const data = await response.json();

        if (data.error) return fallback((data.error.status || response.status) + ' ' + (data.error.message || ''));

        if (data.candidates?.[0]?.content?.parts?.[0]?.text) {
            let plan = data.candidates[0].content.parts[0].text;

            plan += affiliateSection;
            const trip = tripOf(input);
            return res.status(200).json({ success: true, plan, trip, sig: signPlan(trip, plan) });   // sig: "Email me this plan" (_plan_sig.js)
        }

        return fallback('empty answer');
    } catch (err) {
        return fallback(err && err.message);
    }
}

// The starter plan (6 Dec 2026): a checklist that holds for any trip, plus our own Japan pages for a Japan trip.
// No prices, rules or opening times: those depend on the destination and are checked on official sites.
function starterPlan(dest, start, end, adults, kids, mode) {
    const d = String(dest).replace(/[*_#\[\]()<>]/g, '').trim().slice(0, 80) || 'your trip';
    const japan = /japan|tokyo|kyoto|osaka|hokkaido|sapporo|okinawa|hiroshima|fukuoka|nagoya|nara|hakone|narita|haneda/i.test(dest);
    const who = adults + (adults === 1 ? ' adult' : ' adults') + (kids > 0 ? ', ' + kids + (kids === 1 ? ' child' : ' children') : '');
    const S = 'https://www.packsmartapp.com';
    let md = `## Your starter plan for ${d}

Our day-by-day plan writer is taking a short break, so here is a starter checklist for ${who}${start && end ? ', ' + start + ' to ' + end : ''}. Try again in a little while for the full day-by-day plan.

## Before you book
- Check your passport is valid for your whole trip (many countries ask for months beyond your return date)
- Check the entry and visa rules on the official government or embassy site of ${d} for your passport
- Get travel medical insurance before you leave
- Save copies of your passport, tickets and bookings on your phone and in your email
- Tell your bank you are travelling and carry two different cards

## Packing basics
- Passport, tickets and a printed copy of your first night's booking
- Phone charger, power bank and a plug adapter for ${d}
- Any medicines in their original packaging, with a copy of the prescription
- Clothes for the weather on your dates (check the forecast a week before)
- A small day bag, a reusable water bottle and comfortable walking shoes${kids > 0 ? '\n- Snacks, a change of clothes and something to do for the children on the journey' : ''}

## The week before you go
- Check in online${mode === 'flight' ? ' and check your airline\'s baggage allowance' : ' and check your departure time and station or terminal'}
- Set up mobile data for ${d} (an eSIM works as soon as you land)
- Book the first ride from the airport or station to your stay
- Download offline maps of the places you will stay
`;
    if (japan) md += `
## Japan: start here
- [The Japan hub: every guide in one place](${S}/japan)
- [Japan travel and packing guide](${S}/blog/japan-travel-packing-guide)
- [7-day Japan itinerary](${S}/blog/japan-7-day-itinerary-budget) and [10 and 14 days](${S}/blog/japan-itinerary-10-14-days)
- [Japan trip cost calculator](${S}/japan-budget)
- [Pocket Guides for Japan's airports and stations (no app, works offline)](${S}/pocket-guides)
- Visa questions: ask Packy on the Japan hub, it checks your passport against Japan's official list
`;
    return md;
}
