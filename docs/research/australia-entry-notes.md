# Australia entry and visitor rules: official sources

Read 10 December 2026.

How these were read: the Department of Home Affairs (immi.homeaffairs.gov.au) and Australian Border Force (abf.gov.au)
pages refuse WebFetch and headless Chromium (HTTP 403, Akamai) but load with plain curl; the text below is from that
HTML. Tourism Australia (australia.com), Parks Australia (uluru.gov.au), the Bureau of Meteorology, Transport for NSW,
Translink, Queensland Government, NSW Government, Spirit of Tasmania and the DFAT mission sites loaded directly.
Surf Life Saving's Beachsafe loaded only in headless Chromium.

The sandbox could NOT open these hosts at all (proxy 502/503 or Cloudflare): agriculture.gov.au (DAFF), tga.gov.au,
austrac.gov.au, servicesaustralia.gov.au, smartraveller.gov.au, health.gov.au, transport.vic.gov.au (PTV, myki),
vicroads.vic.gov.au, rottnestisland.com, legislation.gov.au. Lines marked "(search summary)" come from a search
engine's summary of that official page, not from reading the page; treat them as unconfirmed until read.

Dates: Home Affairs and ABF pages show "Last updated" at the foot; quoted below as shown (day/month/year).

## 1. Electronic Travel Authority (subclass 601)

Source: Department of Home Affairs, "Electronic Travel Authority (subclass 601)", Last updated 28/11/2026 12:00 PM.

- Eligible passports (page's list, verbatim order): Andorra, Austria, Belgium, Brunei, Canada, Denmark, Finland, France,
  Germany, Greece, Hong Kong (SAR of China), Iceland, Ireland, Italy, Japan, Liechtenstein, Luxembourg, Malaysia,
  Malta, Monaco, Norway, Portugal, Republic of San Marino, Singapore, South Korea, Spain, Sweden, Switzerland, Taiwan
  ("excluding official or diplomatic passports"), The Netherlands, United Kingdom – British Citizen, United Kingdom –
  British National (Overseas), United States of America, Vatican City. (34 entries.)
- "You cannot apply for an ETA with a non-citizen passport, certificate of identity or other travel document, such as
  a Titre de Voyage."
- How to apply: "use the Australian ETA app"; "Download the Australian ETA app for free from the Apple Store (Apple) or
  Google Play Store (Android)". Needs a phone camera, NFC on, location services on, an email address and a payment
  method. Steps: "scan your passport ... take a photo of yourself ... answer some questions ... pay the service fee ...
  submit the application." Each family member applies separately (can be paid together on one device). "You must be
  outside Australia when you apply for the ETA and outside Australia when the visa is granted."
- Cost: "There is a service charge of AUD20 to use the Australian ETA app. There is no other charge payable for an
  ETA." Also: "There is no Visa Application Charge (VAC) however there is an application service fee of AUD20".
- Validity and stay: "It is valid for travel to Australia for either 12 months, or for the period your passport is
  valid, whichever is shorter." "The visa is granted with multiple entry ... You can remain in Australia for 3 months
  after each entry." Summary box: "Up to 3 months at a time". Cannot be extended (condition 8503 "No Further Stay").
- Tied to the passport: "If your current passport expires or you get a new passport: your ETA will cease; you must
  apply for a new ETA."
- Processing: "In most cases, you will be notified of the result of your ETA application immediately." "We suggest you
  do not make travel arrangements until your ETA has been granted."
- With a criminal conviction: apply for a Visitor visa (subclass 600) instead.
- Allowed: tourism, cruise, visiting family or friends, business visitor activities; study or train up to 3 months in
  total. Not a work visa.
- Health insurance: "We recommend you take out health insurance ... You are personally liable for all your healthcare
  costs while you are in Australia."

## 2. eVisitor (subclass 651)

Source: Department of Home Affairs, "eVisitor (subclass 651)", Last updated 28/11/2026 12:00 PM.

- Eligible passports ("You must be a citizen of and hold a valid passport from one of these countries"): Andorra,
  Austria, Belgium, Bulgaria, Croatia, Cyprus, Czech Republic, Denmark, Estonia, Finland, France, Germany, Greece,
  Hungary, Iceland, Ireland, Italy, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Monaco, The Netherlands,
  Norway, Poland, Portugal, Romania, Republic of San Marino, Slovakia, Slovenia, Spain, Sweden, Switzerland, United
  Kingdom – British Citizen, Vatican City. (36 entries: the 27 EU states, plus Andorra, Iceland, Liechtenstein, Monaco,
  Norway, San Marino, Switzerland, UK British Citizen, Vatican City.)
- Not accepted: non-citizen passports, Titre de Voyage, "British National Overseas, British Dependent Territories
  Citizen, British Overseas Citizen, British Protected Person or British Subject passport".
- Note: 24 passports are on both lists (e.g. France, Germany, Italy, Spain, UK British Citizen); their holders can
  use either the free eVisitor or the ETA app (AUD20). ETA only: Brunei, Canada, Hong Kong, Japan, Malaysia, Singapore,
  South Korea, Taiwan, UK British National (Overseas), USA. eVisitor only: Bulgaria, Croatia, Cyprus, Czech Republic,
  Estonia, Hungary, Latvia, Lithuania, Poland, Romania, Slovakia, Slovenia.
- Cost: "The eVisitor is free." (Summary box: "Free".)
- Validity and stay: "valid for travel to Australia for 12 months, starting from the date it is granted." "multiple
  entry ... You can stay in Australia for 3 months after each entry."
- How to apply: online ("Create your application"); "If you don't receive an email from us within 12 hours of applying,
  check your application status in ImmiAccount." Must be outside Australia when applying and when decided. "Do not
  arrange to travel to Australia until we let you know, in writing, that we have granted you the subclass 651 visa."
- Criteria include "Have enough money ... to support yourself while you are in Australia; leave Australia at the end of
  your stay" (no amount given), genuine visitor, health and character.
- Processing: points to the "visa processing time guide tool" (figures load dynamically; not read).

## 3. Visitor visa (subclass 600), Tourist stream (apply outside Australia)

Source: Department of Home Affairs, "Visitor visa (subclass 600) Tourist stream (overseas)", Last updated 28/11/2026
12:01 PM.

- For: "visit family and/or friends; be here as a tourist, for a cruise or for any purpose except business or medical
  treatment." No work. Study or train up to 3 months.
- Stay: summary "Up to 12 months". "Generally, we grant a stay period of 3 months. We might grant a stay of up to 12
  months in certain circumstances." Single or multiple entry, decided case by case.
- Apply: "Log in or create an ImmiAccount. Attach documents. Submit family applications together. Pay the application
  fee. We will not process your application until you pay the fee." Must be outside Australia when applying and when
  decided.
- Cost: "This visa costs from [amount] for each applicant" – the amount is filled in by a script (Visa Pricing
  Estimator) and did not render in the fetched HTML. Not read. Also possible costs for health checks, police
  certificates, biometrics. From 1 July 2026 a lower cost for eligible Pacific Island and Timor-Leste passports.
- Money: criterion "Have enough money – You must have, or have access to, enough money to support yourself while you
  are in Australia." Documents suggested: "proof you have enough money for your stay and to leave Australia, such as:
  itemised personal bank statements for a 3 month period; pay slips; audited accounts; tax records; term deposits;
  credit card statements". **No fixed amount is stated anywhere on the page.** Our "AUD 15,000-20,000 bank balance"
  claim has no source on this page.
- Genuine visitor documents: invitation letter from a relative or friend (relationship, purpose, length of stay,
  whether staying with them; proof of their funds if paying), "your plans while in Australia", proof of reasons to
  return home (employer letter, study, immediate family, ability to return, house or major assets).
- Identity: passport pages with photo, personal details, issue and expiry dates; national ID card if you have one.
- Processing: "use the visa processing time guide tool ... It is a guide only" (figures load dynamically; not read).
- Health insurance: "we strongly recommended you take out adequate health insurance"; condition 8501 may be imposed.

## 4. Passport validity

- Home Affairs (ETA page): the ETA is valid "for either 12 months, or for the period your passport is valid, whichever
  is shorter"; subclass 600 page: "You need a valid passport or other travel document for this visa." Neither page
  states a six-month rule.
- Australian High Commission, New Zealand (DFAT), "Passport Validity": "Australia requires that your passport must be
  valid only for the period of your intended travel in and out of Australia. There is no requirement for your passport
  to be valid for six months after your travel." (No date shown.)
- Australian High Commission, Singapore (DFAT), "Visas FAQ": "Unlike some countries, Australia does not insist on six
  months passport validity. However, it is recommended that it should not expire when you are in Australia. You will
  need a valid passport to leave Australia as well as enter. Some airlines may decline to carry passengers with less
  than six months validity — you should check with your airline". (No date shown.)
- Answer: no six-month rule for Australia; valid for the whole stay (and to leave). Airlines and transit countries may
  ask more.

## 5. Arrival: Incoming Passenger Card, Australia Travel Declaration, SmartGates

Sources: ABF, "Incoming Passenger Card" (Last updated 23/09/2026 16:29); ABF, "Australia Travel Declaration" web form
page (Last updated 20/11/2026 16:09); ABF, "Web form Australia Travel Declaration FAQs" (Last updated 30/11/2026
14:20); ABF newsroom, "Australia Travel Declaration to be rolled out nationwide" (13/07/2026); ABF, "SmartGates" >
"Arrivals" and "Who can use SmartGates" (Last updated 1/10/2026 10:09).

- Paper card still the default: "Passengers arriving in Australia are required under Australian law to identify
  themselves and provide certain information through the completion of a passenger card." "IPCs will be provided to
  travellers on board their flight or ship before arrival or by the Australian Border Force in the arrival terminal."
  "An IPC must be completed in English" (sample translations offered). FAQ (30/11/2026): "Currently passengers arriving
  in Australia must complete a paper IPC."
- Digital alternative, the Australia Travel Declaration (ATD), limited:
  - Qantas app pilot: "Passengers on Qantas flights into Brisbane, and select flights into Sydney and Melbourne, can
    complete the declaration through the Qantas app. Anyone not invited to apply will continue using the IPC as
    normal." (IPC page, 23/09/2026.) Newsroom (13/07/2026): the pilot "will be rolled out across inbound international
    Qantas flights at remaining capital cities – including Perth and Adelaide – before the end of 2026."
  - Web form: "This web form is only available for flights arriving at Western Sydney International Airport. Do not
    complete this declaration if you are arriving at another Australian airport." "All travellers flying into Western
    Sydney International Airport are eligible." "You can submit up to 72 hours prior to your arrival". "The ATD is free
    to submit." (20/11/2026.)
  - National plan: "The Australia Travel Declaration (ATD) will be introduced at all international airports and
    seaports before the end of 2027 ... phasing out the paper-based incoming passenger card." (13/07/2026.)
- SmartGates (arrivals): "a 2 Step Process" – a kiosk (passport, questions, printed ticket) then a SmartGate (facial
  recognition). "To enter Australia, you need a valid passport, completed Incoming Passenger Card and may need to
  answer questions for Border officials." "Hand your SmartGate ticket and Incoming Passenger Card to an Australian
  Border official" at the exit.
- Who can use them: "Australian and Non-citizens ... travelling on a valid passport; are at least 1.1m tall; are at
  least seven years of age and travelling with a parent or legal guardian." Not for unaccompanied children under 16.
  Trial: "Previously you needed the below ePassport symbol on your passport. Now, anyone travelling on a valid Passport
  can try arrival SmartGates." Screens in English plus 22 languages (including Hindi, Japanese, Korean, Chinese).

## 6. Biosecurity: declare food, plant material and animal products

Source read: ABF, "Declaring items when travelling to Australia" (Can you bring it in? > Declare it), Last updated
22/09/2024 19:57. DAFF's own pages (agriculture.gov.au) could not be opened.

- "You must declare if you are carrying certain food, plant material or animal items. You can take these declared goods
  with you to the clearance point where they will be assessed by a biosecurity officer and may be inspected.
  Alternatively, you can voluntarily dispose of food, plant material or animal items in bins located in the terminal
  before undergoing biosecurity screening."
- "A biosecurity officer may inspect your baggage, even if you do not declare any goods. They may use X-ray or a
  detector dog."
- If you give false or misleading information or fail to declare, "you may be: issued with an infringement notice;
  subject to civil penalty proceedings, and/or prosecuted for a criminal offence. Your visa may also be cancelled and,
  if so, you will be refused entry into Australia."
- "You will not be penalised under the Biosecurity Act 2015 if you declare all goods, even if they are not allowed into
  Australia."
- DAFF phone given there: 1800 900 090 (+61 3 8318 6700 from outside Australia).
- Infringement notice amounts (search summary of DAFF, "Infringement notices at the airport"; page NOT read): one
  penalty unit $364 from 1 July 2026; a minimum notice of 2 penalty units ($728); failing to declare high-risk goods 6
  penalty units ($2,184) or 12 penalty units ($4,368) depending on the risk; concealing goods 20 penalty units
  ($7,280). The $364 penalty unit is consistent with search summaries of the Crimes (Amount of a Penalty Unit)
  Instrument 2026 (legislation.gov.au F2026N00424, from 1 July 2026; previously $330) – also not read. So our page's
  "AUD 728 up to AUD 7,280 from 1 July 2026" matches the summary, but is unconfirmed until the DAFF page is read.

## 7. Cash: AUD 10,000 or more

Source read: ABF, "Importing precious metals, coins, jewellery and currency", Last updated 20/10/2026 8:52 (written
for importers): "Under the AML/CTF Act, you must report all movements of monetary instruments in Australian and
foreign currency with a combined value of AUD10,000 or more." Monetary instruments include "physical currency/cash" and
bearer negotiable instruments (traveller's cheques, cheques, money orders etc.). "Passengers or crew ... need to
accurately complete their Incoming Passenger Card."
- The traveller-specific AUSTRAC page ("Moving money across international borders") could not be opened. Search
  summary: declare AUD 10,000 or more (or foreign equivalent) when entering or leaving, by AUSTRAC's online form or to
  the ABF; splitting cash to avoid the threshold is illegal.

## 8. Prescription medicines

TGA pages could not be opened; the ABF "Medicines and substances" page (Last updated 9/10/2026) loads its text by
script and was empty in the fetched HTML. Search summary of TGA, "Entering Australia" (Travelling with medicines and
medical devices), NOT read:
- Under the traveller's exemption you may bring up to a 3-month supply of a medicine for yourself or an immediate family
  member travelling with you.
- Carry the prescription or a letter from your doctor saying what you take and how much.
- Keep medicines in their original packaging (with dispensing labels where possible).
- Controlled and prohibited substances are not covered; more than 3 months needs other approval.
- Declare medicines on the Incoming Passenger Card (the card asks about medicines; not confirmed on a read page).

## 9. Medicare reciprocal health care agreements

Services Australia could not be opened. Home Affairs (ETA, eVisitor, 600 pages): "Some countries have a reciprocal
healthcare agreement with Australia. Find out more from Services Australia" and "You are personally liable for all your
healthcare costs while you are in Australia."
- Search summary of Services Australia, "When Reciprocal Health Care Agreements apply and you visit Australia", NOT
  read: 11 countries – Belgium, Finland, Ireland, Italy, Malta, the Netherlands, New Zealand, Norway, Slovenia, Sweden,
  United Kingdom. Eligibility and cover differ by country (e.g. Italy limited to 6
  months; UK visitors enrol with documents such as a GHIC or UK-marked EHIC, cover from arrival to visa expiry). Visitors from other countries are not
  covered.

## 10. Plugs and voltage

Source: Tourism Australia, "Discover Key Facts About Australia" (australia.com; no date shown): "the adapter required
for Australia is Type 1 Australia plug. The plugs in Australia have two flat metal pins, forming an inverted 'V' shape,
and occasionally a third pin in the centre. The electrical current in Australia is 220-240 volts, AC 50Hz."
(Tourism Australia says "Type 1"; the standard name is Type I. It gives 220-240 V, not a single 230 V figure.)

## 11. Uluru: climb closed, park pass

Source: Parks Australia, "Uluṟu climb closure" (uluru.gov.au; no date shown): "The Uluṟu climb closed permanently from
26 October 2019." "climbing Uluṟu is a breach of the Environment Protection and Biodiversity Conservation (EPBC) Act,
and penalties will be issued to visitors attempting to do so." The date is the 34th anniversary of Handback (1985).

Source: Parks Australia, "Buy your pass" (uluru.gov.au; no date shown): "You need a park pass to experience
Uluṟu-Kata Tjuṯa National Park". Buy online (print or save to phone, scan the QR code at the entry station) or at the
entry station. "Children and teenagers under 18 years go free." The pass is for Uluṟu-Kata Tjuṯa only, not Kakadu or
NT parks. (Fees are on the page; not needed.)

## 12. Driving on a foreign licence

- Tourism Australia, "Driving in Australia" (australia.com; no date): "we drive on the left"; roundabouts clockwise,
  give way to the right. "You can drive using your foreign drivers licence for up to three months, as long as it is in
  English. If it doesn't have a photo you should always carry your passport ... If your licence is not in English
  you'll need an International Driving Permit (IDP), which you can get from your local automobile association before
  you leave home." (General wording; states differ – see below.)
- NSW Government, "Driving with an overseas or interstate licence in NSW" (nsw.gov.au; no date found): "If you're a
  tourist or temporary overseas visitor, you can drive in NSW using your overseas licence for up to six months as long
  as you: remain a temporary overseas visitor; have a current overseas licence. If your licence is not written in
  English, you must also carry an English translation, or an International Driving Permit. This is issued by the
  motoring association or embassy of the country that you are licensed to drive in."
- Queensland Government, "Driving in Queensland on an interstate or overseas licence" (qld.gov.au, Last updated 19
  February 2024): "If you're visiting Queensland, you can drive if you have a valid interstate or overseas licence."
  Drive only the class on the licence; show it to police when asked; overseas car licence covers Queensland class C.
  "If your licence isn't in English, you should carry a recognised English translation of it when you're driving."
  (No IDP wording found on the read text.)
- Victoria (VicRoads): could not be opened.

## 13. Spirit of Tasmania

Source: Spirit of Tasmania (spiritoftasmania.com.au), home page, sailing schedule page and FAQs (no dates shown).
- Route: "ferry service to Devonport, Tasmania, and Geelong, Victoria"; routes listed "Geelong - Devonport" and
  "Devonport - Geelong". Geelong Terminal: 136 Corio Quay Rd, North Geelong VIC 3215. Devonport Terminal: 112 Wright
  St, East Devonport TAS 7310. Ships: Spirit of Tasmania IV and V.
- Crossing time (FAQ): "The trip on board Spirit of Tasmania takes approximately 9-11 hours. On days of single sailings,
  the voyage takes 11 hours. On days of double sailings, the voyage takes 9 hours."
- Night and day sailings (schedule page): "Night sailings"; "We operate day sailings on multiple dates between September
  and April"; "Departure/arrival times are indicative and may be subject to change." Check-in opens 1.5 to 2.5 hours
  before and "closes strictly 45 minutes before the scheduled departure time."
- Our "2-hour ferry from Melbourne" is wrong: the ferry leaves from Geelong (not Melbourne) and takes about 9 to 11
  hours. (The FAQ still has some old lines, e.g. "sail between Melbourne and Devonport" and "our schedule will only
  include night sailings"; the terminal addresses and schedule page say Geelong and list day sailings.)

## 14. Swim between the red and yellow flags

- Surf Life Saving Australia, Beachsafe, "Flags & Signs" (beachsafe.org.au; no date): "The most important flags on the
  beach are the RED and YELLOW flags. These show the supervised area of the beach and that a lifesaving service is
  operating. If there are no red and yellow flags, check with the lifeguards and if unsure don't go in the water."
- Tourism Australia, "Water safety" (australia.com, written with a Bondi lifeguard): "Always swim between the red and
  yellow flags on beaches with lifeguards and surf lifesavers." "The safest place is always between the red and yellow
  flags."

## 15. Public transport: contactless bank cards

- Sydney and NSW: Transport for NSW, "Best ways for visitors to pay" (transportnsw.info; no date): "Within Sydney, the
  Blue Mountains, Central Coast, the Hunter and the Illawarra you can use an Opal card or use your credit, debit or
  mobile device to pay for travel." "an American Express, Mastercard or Visa debit or credit card." "If you use a credit
  card that was issued overseas, your card issuer may charge you a foreign transaction fee. This will be one charge per
  day". Yes, contactless works.
- Brisbane and South East Queensland: Translink, "Smart Ticketing" (translink.com.au; © 2026): "Contactless payments are
  available on all South East Queensland (SEQ) trains, trams, ferries and buses. Customers can pay for their journey
  with a contactless Visa or Mastercard credit or debit card, including those in a digital wallet." Yes for Visa and
  Mastercard. (Search summary of a Translink news item: American Express no longer accepted from 15 December 2025 –
  not read; the page read lists Visa and Mastercard only.) The go card still works.
- Melbourne: Transport Victoria (transport.vic.gov.au, myki) could not be opened (Cloudflare). Search summaries of
  Victorian Premier releases (NOT read): bank card, phone and watch "tap and go" rolled out on metropolitan trains
  around June 2026 and was rolling out to buses from July 2026, with trams to follow; full fare only. Current status for
  trams and buses not verified.

## 16. Seasons

- Tourism Australia, "Australia's seasons" (australia.com; no date): "Summer: December - February", "Autumn: March -
  May", "Winter: June - August", "Spring: September - November"; the Top End, Broome, the Kimberley and Tropical North
  Queensland "experience a 'wet season' (November to April) and a 'dry season' (May to October)". Summer is also
  "stinger season on the Great Barrier Reef".
- Bureau of Meteorology, "Australian tropical cyclone season" (bom.gov.au; "Last updated: October 2025"): "The official
  tropical cyclone season in the Australian region runs from 1 November to 30 April"; BOM's outlook is "Updated weekly
  during the northern wet season (October to April)". (BOM itself calls the northern wet season October to April;
  Tourism Australia says November to April.)

## 17. Optional: Rottnest Island, Tasmania flights

- Rottnest Island Authority (rottnestisland.com) blocked the sandbox (Cloudflare). Not verified.
- Tasmania flights: not researched.

## Not verified

- DAFF pages (agriculture.gov.au): the traveller biosecurity page and "Infringement notices at the airport". The $364
  penalty unit and the $728 / $2,184 / $4,368 / $7,280 amounts are from a search summary only.
- TGA traveller's exemption wording (3-month supply, prescription or doctor's letter, original packaging): search
  summary only.
- AUSTRAC traveller page on declaring AUD 10,000 or more when arriving or leaving (ABF importer page read; AUSTRAC not).
- Services Australia list of the 11 reciprocal health care countries and each country's cover: search summary only.
- Subclass 600 fee amount and the processing-time figures (rendered by script; not in the fetched HTML).
- Victoria: myki / contactless status on trams and buses; VicRoads overseas licence rules.
- Rottnest Island ferry operators and departure points (Perth, Fremantle, Hillarys).
- Whether the Incoming Passenger Card asks about medicines (likely; not read on an official page).
- Home Affairs "Last updated 28/11/2026" on all three visa pages may be a site-wide republish date, not a content
  change.

## Sources

- https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/electronic-travel-authority-601
- https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/evisitor-651
- https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/visitor-600/tourist-stream-overseas
- https://newzealand.embassy.gov.au/wltn/passportvalidity.html
- https://singapore.embassy.gov.au/sing/visas-faq.html
- https://www.abf.gov.au/entering-and-leaving-australia/crossing-the-border/at-the-border/incoming-passenger-card-(ipc)
- https://www.abf.gov.au/entering-and-leaving-australia/australia-travel-declaration
- https://www.abf.gov.au/entering-and-leaving-australia/australia-travel-declaration-faqs/web-form-atd-faqs
- https://www.abf.gov.au/newsroom-subsite/Pages/Australia-Travel-Declaration-to-be-rolled-out-nationwide.aspx
- https://www.abf.gov.au/entering-and-leaving-australia/smartgate/arrivals
- https://www.abf.gov.au/entering-and-leaving-australia/smartgate/arrivals/who-can-use-smartgates
- https://www.abf.gov.au/entering-and-leaving-australia/can-you-bring-it-in/declare-it
- https://www.abf.gov.au/entering-and-leaving-australia/can-you-bring-it-in/categories/medicines-and-substances (empty)
- https://www.abf.gov.au/importing-exporting-and-manufacturing/importing/how-to-import/types-of-imports/importing-precious-metals-coins-jewellery-currency
- https://www.agriculture.gov.au/biosecurity-trade/travelling/to-australia (not opened)
- https://www.agriculture.gov.au/biosecurity-trade/policy/legislation/compliance/infringement-notice-scheme/infringement-notices-at-the-airport (not opened)
- https://www.legislation.gov.au/F2026N00424 (not opened)
- https://www.tga.gov.au/resources/consumer-information-and-resources/travelling-medicines-and-medical-devices/entering-australia (not opened)
- https://www.austrac.gov.au/individuals/moving-money-across-international-borders (not opened)
- https://www.servicesaustralia.gov.au/when-reciprocal-health-care-agreements-apply-and-you-visit-australia (not opened)
- https://www.australia.com/en/facts-and-planning/about-australia/key-facts-about-australia.html
- https://www.australia.com/en/facts-and-planning/getting-around/driving-in-australia.html
- https://www.australia.com/en/facts-and-planning/health-and-safety/water-safety.html
- https://www.australia.com/en/facts-and-planning/when-to-go/australias-seasons.html
- https://uluru.gov.au/discover/history/uluru-climb-closure/
- https://uluru.gov.au/plan/buy-your-pass/
- https://www.nsw.gov.au/driving-boating-and-transport/driving-nsw/driver-and-rider-licences/visiting-or-moving-to-nsw/visiting-from-overseas-or-interstate
- https://www.qld.gov.au/transport/licensing/driver-licensing/overseas/driving
- https://www.spiritoftasmania.com.au/
- https://www.spiritoftasmania.com.au/sailing-information/sailing-schedule/
- https://www.spiritoftasmania.com.au/contact-support/faqs/
- https://beachsafe.org.au/surf-safety/flags-and-signs
- https://transportnsw.info/tickets-fares/fares/best-ways-for-visitors-to-pay
- https://translink.com.au/about-translink/projects-and-initiatives/smart-ticketing
- https://transport.vic.gov.au/tickets-and-myki/contactless-payments (not opened)
- https://www.bom.gov.au/climate/cyclones/australia/
