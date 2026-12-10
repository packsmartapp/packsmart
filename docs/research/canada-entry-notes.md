# Canada entry and visitor rules: official sources

Read 10 December 2026.

How these were read: canada.ca (Immigration, Refugees and Citizenship Canada (IRCC), Health Canada, the Canada Revenue
Agency (CRA), the Public Health Agency) and ircc.canada.ca refuse plain curl (the connection opens, then the server
resets the HTTP/2 stream; HTTP/1.1 times out) but loaded in headless Chromium (Playwright); the text below is from that
HTML. Collapsed sections (the country lists, the fee tables) were read from the HTML, not the visible text. IRCC's
processing times come from the data file its tool reads (canada.ca/content/dam/ircc/documents/json/data-ptime-en.json
and data-ptime-non-country-en.json, "lastupdated: December 9, 2026"), fetched in the same browser. The Canada Border
Services Agency (cbsa-asfc.gc.ca), Parks Canada (parks.canada.ca), travel.gc.ca, the governments of British Columbia
(www2.gov.bc.ca), Ontario (ontario.ca) and Quebec (quebec.ca), and ICBC (icbc.com) loaded with plain curl.

The sandbox could NOT open: canada.ca's site search (HTTP 403 "Access Denied", also in Chromium), and the SAAQ site
(saaq.gouv.qc.ca, a Radware bot CAPTCHA). Several CBSA addresses guessed from older links returned 404 and were found
again from the CBSA menu pages. No page on plugs and voltage, tipping, Canada's seasons or Alberta driving licences was
read. Lines marked "(search summary)" come from a search engine's summary of a page, not from reading it; treat them as
unconfirmed until read.

Dates: canada.ca and CBSA pages show "Date modified" (taken from the page's dateModified / dcterms.modified, as
YYYY-MM-DD); B.C. pages "Last updated on"; Ontario's page carries only a metadata date. Dates are given as the page
shows them. Some pages show no date; that is said.

Money: all amounts are Canadian dollars (CAN$) as the pages write them.

## 1. eTA (electronic travel authorization)

### 1a. What it is, who needs it, validity

Source: IRCC, "Find out about electronic travel authorization (eTA)" (canada.ca/.../visit-canada/eta/facts.html;
Date modified 2024-04-23).

- "An Electronic Travel Authorization (eTA) is an entry requirement for visa-exempt foreign nationals travelling to
  Canada by air. An eTA is electronically linked to a traveller's passport. It is valid for up to five years or until
  the passport expires, whichever comes first. If you get a new passport, you need to get a new eTA."
- "With a valid eTA, you can travel to Canada as often as you want for short stays (normally for up to six months at a
  time). You do not need an eTA for travel within Canada."
- "An eTA doesn't guarantee entry to Canada."
- "Visa-exempt foreign nationals need an eTA to fly to or transit through a Canadian airport. These travellers do not
  need an eTA when arriving by car, bus, train or boat (including a cruise ship)."
- "U.S. citizens are exempt from the eTA requirement and must carry proper identification such as a valid U.S.
  passport." "Lawful permanent residents of the United States who hold valid status in the U.S. are exempt from the eTA
  requirement."
- Canadian citizens, dual citizens included, "need a valid Canadian passport" and cannot apply for an eTA.
- Help Centre, "Do I have to apply for an eTA each time I travel to Canada?" (Date modified 2026-11-30): "No. Once
  approved, your eTA is valid for five years or until your passport expires – whichever comes first."
- Help Centre, "Are there any age exemptions for eTA?" (2026-11-30): "No. All eTA-required travellers, regardless of
  their age, will need an eTA when they fly to Canada."

### 1b. Fee

- eTA page (canada.ca/.../visit-canada/eta.html; Date modified 2026-06-05): "This is the Government of Canada's official
  web page to apply for an electronic travel authorization (eTA) ... It only costs CAN$7."
- eTA facts page: "An eTA costs CAD $7. You can only apply and pay for one person at a time."
- "How to apply" (eta/apply.html; Date modified 2026-12-07): "the $7 CAD fee (non-refundable)", paid by Visa,
  Mastercard, American Express (also prepaid), Visa Debit, Debit Mastercard, UnionPay or JCB. "You will need a valid
  passport from a visa-exempt country or territory ... a valid email address".
- IRCC fee list (ircc.canada.ca/english/information/fees/fees.asp; Date modified 2026-12-01): "Electronic Travel
  Authorization 7.00". Not changed in the 1 December 2026 fee changes (which raised IEC, restoration and
  inadmissibility fees only).

### 1c. Official site only; unofficial sites

- eTA facts page: "Only apply for an eTA on this official Government of Canada website."
- Help Centre (2026-11-30), "I see other websites advertising that I can apply for an eTA with them...": "No. The
  Government of Canada website is the official place to apply for an eTA. Even authorized third parties that apply on
  behalf of someone else have to use this website to apply for an eTA." "Travellers who apply for an eTA are advised to
  be cautious in all dealings with companies that claim to offer help in getting an eTA. Although many of these
  companies have created websites that charge a fee to provide information and submit eTA applications through
  Immigration, Refugees and Citizenship Canada (IRCC), these companies are NOT operating on behalf of the Government of
  Canada."
- Help Centre (2026-11-30), "I have been charged more than CAN$7 my eTA on another website...": "The Government of
  Canada does not issue refunds for extra fees charged by third party websites." Check with the eTA Check Status tool;
  if no eTA exists, outside Canada "contact your local police", in Canada "Canada's Anti-Fraud Centre or call
  1-888-495-8501".

### 1d. Processing time

- eTA facts page: "Most applicants get their eTA approval (via an email) within minutes. However, some requests can take
  several days to process if you're asked to submit supporting documents. It is best to get an eTA before you book your
  flight to Canada."
- "After you apply" (eta/after-apply-next-steps.html; Date modified 2026-08-28): "In most cases, you will receive an
  email from us within minutes. However, some requests may need several days to process. If this is the case for your
  application, you can expect an email from us within 72 hours of applying."
- IRCC processing-time data (December 9, 2026): "eta: 5 minutes".
- Help Centre (2026-11-30) on urgent travel: "indicate in detail on the application the urgent and/or compelling reason
  for your travel ... However, most applicants will receive a confirmation within minutes."
- At the airport: "You need to present this passport when you check-in ... You don't need to print out any special
  document. The airline staff will scan your passport ... If you don't have one, you won't be able to board your
  flight." Check that the passport number in the approval email matches; "If it's not the same, you need to apply again
  with the correct passport number."

### 1e. Who needs an eTA: the list

Source: IRCC, "What you need to enter Canada" (canada.ca/.../visit-canada/entry-requirements-country.html; Date modified
2026-12-07).

- "If you're travelling by air: You need an eTA and a valid passport to board your flight to Canada if you're a citizen
  of any of the countries or territories listed below. You don't need a visitor visa."
- "eTA-required countries or territories": Andorra, Australia, Austria, Bahamas, Barbados, Belgium, British citizen,
  British national overseas, British overseas citizen (re-admissible to the United Kingdom), British overseas territory
  citizen (Anguilla, Bermuda, British Virgin Islands, Cayman Islands, Falkland Islands (Malvinas), Gibraltar,
  Montserrat, Pitcairn Island, Saint Helena, Turks and Caicos Islands), British subject with a right of abode in the
  United Kingdom, Brunei Darussalam, Bulgaria, Chile, Croatia, Cyprus, Czech Republic, Denmark, Estonia, Finland,
  France, Germany, Greece, Hong Kong SAR ("must have a passport issued by Hong Kong SAR"), Hungary, Iceland, Ireland,
  Israel ("must have a national Israeli passport"), Italy, Japan, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta,
  Monaco, Netherlands, New Zealand, Norway, Papua New Guinea, Poland, Portugal, Qatar, Republic of Korea, Romania
  ("electronic passport holders only"), Samoa, San Marino, Singapore, Slovakia, Slovenia, Solomon Islands, Spain,
  Sweden, Switzerland, Taiwan ("must have an ordinary passport issued by the Ministry of Foreign Affairs in Taiwan that
  includes the personal identification number"), United Arab Emirates, Vatican City State.
- "If you're travelling by land or sea: If you're a citizen of an eTA-required country or territory listed above and
  arriving by car, bus, train or boat (including a cruise ship), you don't need an eTA to enter Canada. You still need
  a valid passport." Exception: "If you're travelling by sea from Saint-Pierre-et-Miquelon (excluding cruise ships) You
  need an eTA to board your boat."
- Visa-required list (same page) includes, among others, India, China, Mexico (with the eTA note below), Brazil,
  Philippines, Thailand, Indonesia, Malaysia, Vietnam, South Africa, Türkiye, Ukraine, Russia, Saudi Arabia, Kuwait,
  Bahrain, Oman, Colombia, Peru, Ecuador, Pakistan, Bangladesh, Sri Lanka, Nepal, Egypt, Morocco, Nigeria, Kenya.
  "Stateless individuals and those with a refugee travel document also need a visa".

### 1f. Transit

- Help Centre (2026-11-30), "I will transit by air through Canada. Do I need an eTA?": "Passengers transiting Canada will
  need an eTA or a visa, regardless of the length of time in Canada. Travellers whose planes refuel in Canada going to
  and from the United States, as well as participants in the China Transit Program and Transit Without Visa Program, do
  not need to have an eTA or a visa to transit Canada."
- "Transit through Canada" (Date modified 2025-06-02): a visa-required traveller needs a transit visa if the flight stops
  in Canada or connects between two international flights, "your transit through Canada will last 48 hours or less",
  "you don't have a valid visitor visa", "you're not eligible for an eTA". "You need an eTA to transit through Canada
  by air if you're from an eTA-required country." Biometrics page: "There is no fee to give biometrics for a transit
  visa."
- Transit Without Visa Program (transit/without-visa/eligibility.html; no date shown): passports of Indonesia,
  Philippines, Thailand, Taiwan (without personal ID number), with "a valid US visa", a confirmed onward ticket leaving
  Canada "within 24 hours", a participating airline, and only certain airports (from the US: "Toronto Pearson
  International Airport, Terminal 1 only", Vancouver, Calgary, Winnipeg). "If your flight is cancelled or delayed and
  your layover is more than 24 hours, you no longer qualify". The transit page also lists China for visa-free transit
  (China Transit Program).

## 2. The expanded eTA for some visa-required nationals

Source: IRCC, "Electronic travel authorization: Citizens from some visa-required countries"
(canada.ca/.../visit-canada/eta/eligibility/eta-x.html; Date modified 2026-12-02).

- "You're eligible to apply for an eTA if you meet all 3 requirements listed below. If you don't meet all of the
  requirements, you need a visitor visa":
  - "You're flying to or transiting through a Canadian airport using a valid passport from one of the eligible
    visa-required countries."
  - "You're coming to Canada for a temporary stay (normally for up to 6 months)."
  - "You've held a Canadian visitor visa (temporary resident visa) in the past 10 years or you currently hold a valid
    United States (US) nonimmigrant visa (NIV)." "Your US NIV must be valid on the day you apply for your eTA, but it
    doesn't need to be valid when you travel to Canada."
- "Eligible visa-required countries" (17): Antigua and Barbuda, Argentina, Brazil, Costa Rica, Indonesia, Malaysia,
  Mexico, Morocco, Panama, Philippines, St. Kitts and Nevis, St. Lucia, St. Vincent and the Grenadines, Seychelles,
  Thailand, Trinidad and Tobago, Uruguay. The entry requirements page (2026-12-07) gives the same 17.
- New in 2026: "As of May 26, 2026, citizens of Indonesia and Malaysia who meet certain requirements may be eligible to
  apply for an eTA instead of a visitor visa, to travel to Canada by air." (eTA apply page 2026-12-07 and visitor visa
  page 2026-05-26.)
- By land or sea a visa is needed: "Travellers with a passport from one of the eligible countries still need a valid
  visitor visa ... if driving to Canada from the U.S. by car or arriving by bus, train or boat, including a cruise ship
  (even if they are not leaving the ship)." For trips mixing Canada and the US by different modes: "Your best option is
  to apply for a visa, as it provides the most flexibility."
- "If you already have a valid Canadian visa, you don't need an eTA to fly to Canada and should continue to travel with
  your visitor visa".

## 3. US citizens and US green card holders

Sources: "What you need to enter Canada" (2026-12-07); Help Centre answer on green card holders (2026-11-30); CBSA
border checklist (2026-03-11).

- US citizens: "It's recommended that you always travel with a valid passport as it's the only reliable and universally
  accepted travel and ID document. If you don't have a valid passport and aren't travelling by air, you can also present
  identity documents that show your full name, date of birth, citizenship". No visa and no eTA ("You don't need a visa
  or an eTA to travel to Canada if you are ... a US national or permanent resident").
- US lawful permanent residents, by air: "a valid passport from your country of nationality (or an equivalent
  acceptable travel document)" and "a valid permanent resident (green) card (or equivalent valid proof of status in the
  US)". By land or water "directly from the US or Saint-Pierre-et-Miquelon": the green card or equivalent proof of status
  only; "You don't need to provide your passport." eTA exemption "As of April 26, 2022" (eTA apply page).
- Help Centre (green card holders): "No, you don't need an eTA to travel to Canada." Show the proof documents to
  "airline staff when you check in for a flight to Canada" and "a border services officer when you arrive in Canada".
- Biometrics: "temporary residence (except US nationals)" (Biometrics page, Date modified 2026-11-19).

## 4. Visitor visa (temporary resident visa)

### 4a. What it is, validity, length of stay

Source: IRCC, "Visitor visa: About the document" (about-visitor-visa.html; Date modified 2026-05-26).

- "A visitor visa (also called a temporary resident visa) is an official document that we put in your passport."
- "A visa officer has discretion to issue you a single-entry visa or multiple entry visa, and decide how long it will be
  valid for. Generally, a visitor visa may be valid for up to a maximum of 10 years, or until the expiry of either your
  passport or biometrics, whichever comes first."
- "Most visitors can stay for up to 6 months in Canada. At the port of entry, the border services officer may allow you
  to stay for less or more than 6 months. If that's the case, they'll put the date you need to leave by in your
  passport. They might also give you a document, called a visitor record". "If you do not get a stamp in your passport,
  you can stay for 6 months from the day you entered Canada or until the expiry of your biometrics or your passport
  expires, whichever comes first."
- Help Centre "How long can I stay in Canada as a visitor?" (2026-11-30): same, plus "If you want to stay longer than
  your authorized stay, you should apply for an extension at least 30 days before the authorized end of your stay."
  Extension (visitor record): "From $100", processing "248 days" (extend-stay page, Date modified 2026-03-05; data file
  December 9, 2026 also says 248 days).

### 4b. Fees

- "How to apply for a visitor visa" (apply-visitor-visa.html; Date modified 2026-11-16): "Visitor visa processing fee:
  Individual: $100; Family (5 or more people): $500". "Biometrics fee: Individual: $85; Family: up to $170".
- IRCC fee list (Date modified 2026-12-01): Visitor visa per person 100.00 (same fee for single- or multiple-entry);
  per family of 5 or more 500.00; extend your stay 100.00; restore status as a visitor 250.50 ("increased December 1,
  2026", from 246.25). Biometrics per individual 85.00; per family of 2 or more 170.00.
- Apply online ("You must apply online" unless unable or travelling on a refugee, stateless or non-citizen document).

### 4c. Biometrics

Sources: "Biometrics" (biometrics.html; 2026-11-19); "When to give your biometrics" (2026-03-30); "How to give"
(2026-11-27).

- Needed for "temporary residence (except US nationals)". Not needed by, among others, "a visa-exempt visitor applying
  for an electronic travel authorization", "a child aged 13 or under", anyone "aged 80 or over" (unless an asylum
  claimant), "a valid US visa holder transiting through Canada to or from the US".
- Fee: "Individual applicant: CAN$85"; "Families applying at the same time: maximum total fee of CAN$170". "There is no
  fee to give biometrics for a transit visa."
- "Temporary residence applicants need to give their biometrics only once every 10 years. However, we can't issue a visa
  or permit for more than 10 years from the date you gave your biometrics."
- Where: "You must give your biometrics in person." At a visa application centre (VAC), or in the US at a US
  Application Support Center ("an appointment is required"). "Booking an appointment is free." "To avoid fraud, use our
  official website to find your local visa application centre". Bring the biometric instruction letter and the passport.

### 4d. Documents and passport

- Apply page: "Your passport or travel document should be valid for at least 6 months from the date you plan to travel.
  If you need to renew your passport, do it before you apply for your visa." Recommended documents: travel history,
  itinerary, "At least 6 months of account details" (bank statements), employer letter, invitation letter.
- Not accepted: "any passport issued by Somalia", "non-machine-readable passports issued by the Czech Republic",
  "temporary passports issued by the Republic of South Africa", "provisional passports issued by Venezuela".

### 4e. Processing times

Source: IRCC processing-time data file (lastupdated December 9, 2026), "Visitor visa (from outside Canada)", by country
applied from. The tool page (check-processing-times.html; Date modified 2026-12-07) says: "Your application may take
longer than the times shown here. They're not a maximum or a guarantee."

- India 36 days; United Kingdom 22 days; United States 21 days; China 36 days; Philippines 17 days; Mexico 16 days;
  Brazil 20 days; Nigeria 92 days; Pakistan 45 days; Indonesia 19 days; Malaysia 20 days; Vietnam 23 days; Thailand 39
  days; South Africa 102 days; United Arab Emirates 44 days. These change weekly.

## 5. Passport validity

- No six-month rule for eTA travellers was found. The eTA is valid "up to five years or until the passport expires,
  whichever comes first" (eTA facts page), and a stay without a stamp ends at "the expiry date of your passport" at the
  latest (Visitor visa: Prepare for your arrival; Help Centre).
- Visa applicants: "Your passport or travel document should be valid for at least 6 months from the date you plan to
  travel" (apply page, 2026-11-16). This is advice for the visa application, not a stated entry rule.
- New passport: a new eTA is needed ("If you get a new passport, you need to get a new eTA"). Expanded-eTA travellers
  should "also bring your old passport" if it holds the old Canadian visa or the valid US NIV (eta-x page).
- Dual Canadian citizens need a valid Canadian passport (eTA facts page; dual citizens page, 2021-03-18).

## 6. Arrival: CBSA, Advance Declaration (ArriveCAN), kiosks and eGates, questions

### 6a. Advance Declaration (ArriveCAN)

Source: CBSA, "Use Advance Declaration to save time at the border" (canada.ca/en/border-services-agency/services/
arrivecan.html; Date modified 2024-09-07).

- "You can make your customs and immigration declaration using Advance Declaration in the ArriveCAN app before you fly
  into one of Canada's participating airports." Optional ("can"); benefits: "up to 72 hours before a flight", "Advance
  Declaration express lanes", and at a kiosk or eGate "it's up to 50% faster". "At this time, travellers cannot use the
  Advance Declaration with NEXUS kiosks."
- Participating airports: Vancouver (YVR), Toronto Pearson (YYZ, Terminals 1 and 3), Montréal-Trudeau (YUL), Winnipeg
  (YWG), Halifax (YHZ), Québec City (YQB), Calgary (YYC), Ottawa (YOW), Edmonton (YEG), Billy Bishop Toronto City (YTZ).

### 6b. Primary inspection kiosks and eGates

Source: CBSA, "Declare your travel information at an airport kiosk or eGate" (cbsa-asfc.gc.ca/services/border-tech-
frontiere/pik-bip-eng.html; Date modified 2026-02-03).

- "When you arrive at one of Canada's international airports, you will need to verify your identity and make an
  on-screen declaration at a primary inspection kiosk or eGate."
- Kiosks: Vancouver, Calgary, Edmonton, Winnipeg, Toronto Pearson (Terminals 1 and 3), Billy Bishop Toronto City,
  Ottawa, Montreal-Trudeau, Québec City, Halifax, John C Munro Hamilton (11). "eGates are currently available at ...
  Toronto Pearson International Airport (YYZ) (Terminal 1)".
- "If you arrive at an airport without a kiosk or eGate, you will be provided with a declaration card onboard your
  flight to Canada or one will be available when you arrive at the airport."
- IRCC's pages disagree on the count: the eTA "After you apply" page says fingerprints are checked at a kiosk "If you
  enter Canada at one of 10 major Canadian airports"; the visitor visa "Prepare for your arrival" page says "one of 4
  major Canadian airports". CBSA's own list above names 11 kiosk airports.
- Stamp: "If you arrive at an airport that uses primary inspection kiosks, you may ask the border services officer for a
  stamp after you finish at the kiosk." (Help Centre, 2026-11-30.)

### 6c. What the officer checks and may ask

- eTA "After you apply" (2026-08-28): "A valid eTA and travel document don't guarantee that you can enter Canada." "a
  border services officer will ask to see your passport and other travel documents." "You won't be allowed into Canada
  if you give false or incomplete information. You must convince the officer that: you're eligible for entry into
  Canada; you'll leave Canada at the end of your approved stay". Bring a letter of invitation if you have one ("A border
  services officer may ask to see it"); minors may need a parental authorisation letter.
- "Visitor Visa: Prepare for your arrival" (no visible date): basic requirements include "be in good health", "have no
  criminal or immigration-related convictions", ties "that will take you back to your home country", "have enough money
  for your stay".
- CBSA, "What visitors can bring into Canada" (2025-04-02): "The border services officer will ask you why you are
  visiting Canada and how long you plan to stay."
- CBSA, "Canadian customs: Secondary inspections" (2025-01-28): "Secondary inspections are a normal part of the process
  when anyone crosses the border". An officer may "ask you to provide detailed information about your plans while
  visiting Canada", "inspect your luggage, purse or wallet, personal digital devices", "ask you to produce evidence of
  the money you have available to fund your visit to Canada". "Officers do not refer travellers for secondary
  inspections on the basis of race, nationality, religion, age or gender."
- Criminal records: IRCC lists "driving while under the influence of drugs or alcohol" among convictions that can make a
  person inadmissible ("Overcome criminal convictions", 2026-07-23).

### 6d. Ebola measures (2026)

Source: IRCC, "Ebola disease: Temporary immigration measures" (Date modified 2026-11-27).

- "These measures are in place as of 23:59:59 ET on May 27, 2026, and will end at 23:59:59 ET on February 25, 2027."
  Visas and eTAs of foreign nationals who listed the Democratic Republic of the Congo, South Sudan or Uganda as country
  of residence are suspended: "you can't use these documents to travel to Canada right now".

## 7. Customs (CBSA)

### 7a. Food, plants and animals

- CBSA, "What visitors can bring into Canada" (2025-04-02): "You must declare all food, plant and animal products when you
  arrive. This includes any pets you may be travelling with. If you do not declare your pets or food, plant and animals
  products, border services officers may seize (take away) them, and you may have to pay a penalty of up to $1,300."
- CBSA, "Penalties and fines" (food, plant and animal; Date modified 2021-03-09): "Minor violation: $500 per violation;
  Serious violation: $800 per violation; Very serious violation: $1,300 per violation". "multiple violations can result
  in a total amount that exceeds these limits." "If you pay within 15 calendar days, the penalty is reduced by 50%".
- CBSA, "Bringing food, plant and animal products into Canada" (2023-09-13): check the CFIA's Automated Import Reference
  System (AIRS) before travelling; "Always declare your food, plant and animal items to the CBSA when entering Canada,
  whether they are regulated or not." Poultry from restricted zones in the US may be refused (avian influenza).

### 7b. Cash CAN$10,000 or more

Source: CBSA, "Travelling with CAN$10,000 or more?..." (ttd-vdd-eng.html; Date modified 2026-05-29).

- "There are no restrictions on the amount of money you can bring into or take out of Canada and it is not illegal to do
  so; you just need to declare it." Declare "currency (cash) or monetary instruments ... valued at CAN$10,000 or more"
  when entering or leaving, "Canadian or foreign currency or a combination of both".
- Declare at a kiosk, on the declaration card, in Advance Declaration, or verbally. Leaving by air: report at the CBSA
  office "before entering the security screening area".
- "Penalties range from 5% to 50% of the seized funds."

### 7c. Cannabis

- CBSA, "Crossing the Canadian border with cannabis" (Date modified 2026-11-12): "It is illegal to bring any amount of
  cannabis, including products containing cannabis, across the Canadian border. This applies whether you are entering
  or leaving the country." Includes "edibles, extracts, topicals, products containing cannabidiol (CBD)". "Although
  cannabis is legal in Canada, the illicit cross-border movement of cannabis is a serious criminal offence, punishable
  with imprisonment of up to 5 years under the Customs Act and up to 14 years under the Cannabis Act." A medical document
  "is not valid for crossing the border".
- CBSA, "Penalties for cannabis-related offences" (2025-08-27): "If you have cannabis or cannabis products with you, no
  matter the quantity, you must properly declare them". "Avoid penalties of up to $2,000 CAD". Monetary penalties since
  "March 29, 2021".

### 7d. Firearms, pepper spray, bear spray

- CBSA border checklist (Date modified 2026-03-11): "Declare all firearms or weapons. Failure to do so means border
  services officers may seize the weapons and file criminal charges." "Most weapons are prohibited from entering Canada,
  including tasers, pepper spray and certain knives".
- CBSA Memorandum D19-13-2 (Date modified 2026-06-25): prohibited are devices for incapacitating a person with tear
  gas, Mace or "Any other spray designed to be used against humans (e.g., "pepper spray")". "Exception: Aerosol or
  similar dispensers that contain substances capable of repelling or subduing animals (e.g., dog or bear repellent) are
  not considered prohibited weapons if: (i) The label of the container indicates specifically that it is for use
  against animals only (ii) The provisions of the Pest Control Products Act are met". "there is no minimum quantity or
  capacity requirements". Automatic (switchblade), butterfly and gravity knives are prohibited.
- CBSA, "Firearms and weapons: Canadian border requirements" (2025-07-24): declare all firearms; visitors without a
  Canadian licence complete form RCMP 5589 (Non-Resident Firearm Declaration) and "pay a CAN$25.00 fee"; it works as a
  temporary licence "for up to 60 days". Restricted firearms also need an authorization to transport. "Visitors to
  Canada cannot, under any circumstances, import prohibited firearms, prohibited devices or prohibited weapons."
  Importers "must be at least 18 years of age".

### 7e. Medicines

- Health Canada, "Bringing health products into Canada for personal use (GUI-0116)" (Date modified 2026-07-13):
  personal use is "no more than a 90-day supply or a single course of treatment, whichever is less". "Visitors entering
  Canada may bring a personal quantity of a prescription drug for their own use or for the use of a person or animal
  under their care and with whom they are travelling." "Visitors to Canada must be ready to provide evidence of their
  visitor status".
- Health Canada, "Travelling into and out of Canada with prescription medications that contain controlled substances"
  (2026-10-01): "You can bring up to a 90-day supply of a controlled substance, based on the usual daily dose." It must
  be prescribed, "in a container obtained from a health care provider, and it must carry a label" with the patient's
  name, the prescriber, the medication, daily dose, form, quantity and strength. Longer stays: contact the Exemptions
  Section.
- Medicines containing cannabis (Epidiolex, Sativex) need Health Canada's requirements met (CBSA cannabis page).

### 7f. Duty-free for visitors: gifts, alcohol, tobacco

Source: CBSA, "What visitors can bring into Canada" (Date modified 2025-04-02).

- Personal goods (clothing, camping and sports gear, cameras, computers) duty- and tax-free if declared and taken back
  out.
- Gifts: "If each gift is under $60, you will not have to pay duties or taxes (the gifts cannot be tobacco products,
  vaping products, alcoholic beverages or advertising matter). If the gift is worth more than $60, you will have to pay
  any applicable duty and/or taxes on any amount over $60." "Do not wrap your gifts".
- Alcohol, tobacco, vaping: "Non-residents and temporary residents must declare all alcohol, tobacco and vaping
  products". Ages: alcohol "18 years of age if you enter Canada in Alberta, Manitoba or Quebec; 19 years of age if you
  enter Canada in any other province or territory"; tobacco and vaping 18. Limits: "1.5 litres of wine or 1.14 litres of
  spirits or 1.14 litres of wine and spirits or 8.5 litres of beer or ale"; "200 cigarettes, 50 cigars, 200 grams (7
  ounces) of manufactured tobacco, 200 tobacco sticks, 12 vaping containers or fewer". Note the page's wording: "Be
  prepared to pay duties and taxes on any quantity of alcohol, tobacco and vaping products you declare." (It does not
  say these quantities are duty-free for visitors.)
- Goods from the United States: CBSA visitor page (2026-08-18) notes "Starting September 8, 2026: Surtaxes (counter
  tariffs) on certain U.S. goods".

## 8. Health care and insurance

- Health Canada, "Canada Health Act Annual Report 2024-2025" (Date modified 2026-06-18): "Insured persons refers to
  residents of a province or territory. This does not include tourists, transients or visitors to the province." The
  Prince Edward Island chapter: "Foreign students, tourists, transients, or visitors to PEI do not qualify as residents
  of the province and are, therefore, not eligible for hospital and medical insurance benefits."
- Super visa applicants must show private medical insurance (entry requirements page: "the supporting documents you
  used in your super visa application (such as proof of your medical insurance)").
- No federal page read that advises ordinary visitors to buy travel health insurance. (travel.gc.ca's insurance page,
  2026-09-02, is written for Canadians going abroad.)

## 9. Driving

- Ontario, "Drive in Ontario: visitors" (ontario.ca/page/drive-ontario-visitors; metadata date 2021-05-14): "If you are
  visiting Ontario for less than 3 months and want to drive while you're here, you can use a valid driver's licence from
  your own province, state or country." "If you will be visiting from another country for more than 3 months, you will
  need an International Driver's Permit (IDP) from your own country." "You need to have this permit with you when you
  arrive in Ontario. You cannot apply for one once you are here." Rules include "keep to the right of the road" and "do
  not use handheld devices while driving".
- British Columbia: ICBC, "Insurance for students, military personnel and tourists" (no date shown): "If you're driving
  in B.C. as a tourist, you can drive with your existing insurance for up to six months – as long as you have a valid
  out-of-province driver's licence and your vehicle is properly licensed in your home jurisdiction." The B.C. rule that
  "visitors can drive for up to 6 months if they hold a valid foreign or out-of-province licence" is (search summary).
- Quebec winter tires: Gouvernement du Québec, "Requirements for winter tires" (no date shown): "Your vehicle must be
  winter-ready from December 1 to March 15." "The requirement applies to all motor vehicles registered in Québec,
  including rental vehicles. However, this requirement does not apply to trailers and vehicles registered outside of
  Québec. Drivers who do not comply are liable to a fine of $200 to $300." Tyres must carry the mountain-snowflake
  pictogram or be studded.
- British Columbia winter tires: "Designated winter tire and chain routes" (Last updated on November 24, 2026): "Winter
  tires or chains are required on most routes in British Columbia from October 1 to April 30. For select highways not
  located through mountain passes and/or high snowfall areas, tire and chain requirements end March 31." Routes "are
  marked with regulatory signs"; "Motorists who are not compliant may be turned away and fined." The Lower Mainland and
  southeastern Vancouver Island mostly do not require them. "Passenger vehicle - tire and chain requirements" (same
  date): a legal winter tire "MUST have at least 3.5 mm of tread depth" and carry "M" and "S" or the 3-peaked
  mountain/snowflake symbol. "Out-of-province visitors and rental vehicles" (same date): "All passenger vehicles and
  commercial vehicles travelling B.C. highways from out-of-province must abide by B.C.'s winter tire and chain
  requirements." "Most rental vehicles will be equipped with M+S tires, which meet the minimum winter tire requirement."
- National parks (see 12): Icefields Parkway and Banff-Windermere Highway snow tires or chains 1 November to 31 March;
  Kootenay (Hwy 93S) and Yoho (Hwy 1) 1 October to 30 April. Banff speed limits "90 km/hr max (56 mph) on major routes
  and 60 km/hr max (37 mph) on secondary roads unless otherwise posted".
- Alberta and other provinces' rules for visitors' licences: not read.

## 10. Plugs and voltage

- No official Government of Canada page found or read. Not verified.

## 11. Sales tax and tipping

- CRA, "GST/HST calculator (and rates)" (Date modified 2025-04-01): "As of April 1, 2025, the HST rate has decreased to 14%
  in Nova Scotia." GST/HST and PST: Alberta 5% / 0%; British Columbia 5% / 7%; Manitoba 5% / 7%; New Brunswick 15%;
  Newfoundland and Labrador 15%; Northwest Territories 5% / 0%; Nova Scotia 14%; Nunavut 5% / 0%; Ontario 13%; Quebec
  5% / 9.975%; Prince Edward Island 15%; Saskatchewan 5% / 6%; Yukon 5% / 0%.
- That taxes are added at the till (not in shelf prices): no official page read. Not verified.
- Visitor refund: CRA states a non-resident visitor "cannot claim a rebate of the GST/HST that you paid for purchases
  made in Canada", and the rebate on the accommodation part of tour packages was repealed for supplies after March 22,
  2017 (search summary; the CRA pages opened did not contain the sentence). Not verified.
- Tipping: no official page read. Not verified.

## 12. Parks Canada

### 12a. Admission and the Discovery Pass

- Parks Canada, "Passes, permits and fees" (Date modified 2026-12-07): "An annual Parks Canada Discovery Pass covers
  admission to more than 80 destinations for 12 months."
- Banff National Park, "Fees" (Date modified 2026-02-12; 2026 prices): daily admission Adult $12.25, Senior $10.75, Youth
  free, Family/Group $24.50 ("Up to seven people arriving in a single vehicle"); Discovery Pass Adult $83.50, Senior
  $71.50, Family/Group $167.50. "Free admission for youth 17 and under" (since January 1, 2018). The page also showed
  "The Parks Canada passes and permits sales page is experiencing technical difficulties. Pass orders are not available
  at this time."
- Summer 2027, "Free admission with Parks Canada" (Date modified 2026-12-07): "From June 18 to September 6, 2027, Canadian
  citizens and permanent residents can enjoy free admission ... with the Canada Strong Pass." "Planning a visit to
  Canada from abroad? Regular admission fees apply to international visitors." "International visitors must pay
  applicable admission fees, including daily admission and Discovery Passes." Fees still apply to everyone for camping,
  reservations, shuttles, the hot springs, parking and permits.

### 12b. Lake Louise and Moraine Lake

Source: Banff National Park, "Visiting Lake Louise and Moraine Lake" (Date modified 2026-10-06; 2026 season).

- "Moraine Lake Road is closed to personal vehicles year-round. Access is only permitted for: Parks Canada shuttles;
  Licensed commercial operators with a Moraine Lake Road Licence of Occupation; Registered guests of Moraine Lake Lodge".
- "A reservation is required for all Parks Canada shuttles." 2026 season: Lake Louise Lakeshore May 15 to October 12;
  Moraine Lake June 1 to October 12 ("weather permitting"). Reservations opened "Wednesday, April 15, 2026 at 8 am MDT";
  "40% of seats are released on launch day. The remaining 60% of seats are released at 8 am MDT, two days before each
  departure day." Free parking at the Lake Louise Park and Ride for reservation holders. "Your shuttle ticket does not
  include a national park entry fee. Both are required."
- Shuttle fares (Banff fees page, 2026): Adult $12.75, Senior $6.00, Youth $4.00; reservation fee "$3.50 if booking
  online, and $5.50 if booking by telephone".
- Personal vehicles, Lake Louise: "Attempting to take your personal vehicle to the Lake Louise Lakeshore is not
  recommended. Last summer approximately 75% of vehicles attempting to access the Lake Louise Lakeshore parking lot were
  turned away". "The parking lot at the Lake Louise Lakeshore often fills before sunrise". Paid parking during the
  shuttle season: "Lake Louise Lakeshore - General Parking, per vehicle $ 42.00", May 15 to October 12, 2026 (fees
  page). RVs cannot park at the Lakeshore. Roam Public Transit runs year-round from Banff.
- 2027 shuttle dates and reservation launch: not announced on the pages read.

### 12c. Icefields Parkway in winter

- Jasper National Park, "Icefields Parkway in winter" (Date modified 2026-08-10): "Your vehicle must have snow tires or
  chains when you are driving on the Icefields Parkway from November 1 to March 31, or any other period during which the
  Icefields Parkway is covered with snow and ice. Snow tires have a snowflake or "M+S" symbol." "Fill your gas tank and
  bring extra windshield washer fluid. There are no services along the Icefields Parkway in winter." Cell service
  "available on each end of the Parkway but not en route". A "parks pass is required to drive the Icefields Parkway".
  "Hotels, restaurants and gift shops are CLOSED for the majority of the winter." 232 km Jasper to Lake Louise.
- Banff National Park, "Driving" (Date modified 2025-02-05): "Snow tires or chains are required by law for travel on Hwy
  #93N / Icefields Parkway (Banff National Park) and Hwy #93S / Banff-Windermere Highway (Banff National Park) between
  November 1 and March 31 or any other period during which the highways are covered with snow or ice."
- No winter road maintenance from 3:30 pm to 7 am, October to May (search summary). Not verified.

## 13. Seasons, weather and wildfire

- Health Canada / Canada.ca, "Wildfire smoke, air quality and your health" (Date modified 2026-07-20), "Travelling during
  wildfire season": "If you're travelling in an area impacted by wildfires or wildfire smoke, be aware of local
  conditions. As conditions can vary considerably from hour to hour, it's important to be prepared for changing
  situations and cancel travel, if necessary. Check the AQHI or InfoSmog (for Quebec) regularly and monitor local media
  for information, including warnings, alerts or evacuation orders from authorities. If you're in an area threatened by
  an approaching wildfire, you should be prepared to evacuate at any time. If told to evacuate, do so immediately."
- B.C. pages list wildfire danger ratings and "1-888-3-FOREST (1-888-336-7378)".
- No Environment and Climate Change Canada page on seasons or the months of wildfire season was read. Not verified.

## 14. Emergency number

- Parks Canada, "Emergency contacts" (Date modified 2026-11-10): "Call 911 for police, fire or ambulance. Cell coverage is
  not always reliable in the backcountry or in remote areas." Its park tables list "Police, fire, ambulance, search and
  rescue, wildland fire: 911".
- No national canada.ca page on 911 was read.

## 15. Changes in 2025 and 2026

- 26 May 2026: Indonesia and Malaysia added to the expanded eTA (visa-required citizens who held a Canadian visa in the
  last 10 years or hold a valid US non-immigrant visa, by air only).
- 27 May 2026 to 25 February 2027: Ebola measures suspend visas and eTAs of residents of the DR Congo, South Sudan and
  Uganda.
- 1 December 2026: IRCC fee rises (restoration of visitor status 246.25 to 250.50; temporary resident permit to 250.50;
  IEC 184.75 to 187.75). eTA (CAN$7), visitor visa (CAN$100) and biometrics (CAN$85) unchanged.
- 8 September 2026: Canadian surtaxes on certain US goods apply at the border (CBSA).
- 1 April 2025: Nova Scotia HST 15% to 14%.
- Summer 2025 and 2026: Canada Strong Pass free park admission for Canadians; renewed for 18 June to 6 September 2027
  (not for international visitors). Discovery Passes valid during those periods "was automatically extended".
- Cannabis border page updated 12 November 2026 (no rule change seen).

## Not verified

- Visitors' GST/HST rebate: no refund for visitors, and the tour-package accommodation rebate repealed after 22 March 2017
  (search summary of CRA pages).
- That sales tax is added at the till; tipping customs.
- Plugs and voltage.
- B.C. general rule "visitors can drive for up to 6 months" on a foreign licence (search summary); Alberta, Quebec
  (SAAQ blocked) and other provinces' visitor licence and IDP rules.
- Icefields Parkway: no maintenance 3:30 pm to 7 am October to May (search summary).
- Seasons and weather; the usual months of wildfire season.
- A national 911 page (only Parks Canada's read).
- Any official advice that visitors should buy travel health insurance.
- 2027 Lake Louise / Moraine Lake shuttle dates, prices and reservation launch.
- Pending change to the controlled-substances rules for travellers (Canada Gazette Part II, December 2025; search
  summary only). The Health Canada page read (2026-10-01) already says 90 days.

## Sources

- https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/eta.html (2026-06-05)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/eta/facts.html (2024-04-23)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/eta/apply.html (2026-12-07)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/eta/after-apply-next-steps.html (2026-08-28)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/eta/eligibility/eta-x.html (2026-12-02)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/entry-requirements-country.html (2026-12-07)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/check-visa-eta.html (2026-07-30)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/transit.html (2025-06-02)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/transit/without-visa/eligibility.html (no date shown)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/about-visitor-visa.html (2026-05-26)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/apply-visitor-visa.html (2026-11-16)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/prepare-arrival.html (no date shown)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/extend-stay.html (2026-03-05)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/visit-canada/dual-canadian-citizens-visit-canada.html (2021-03-18)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/biometrics.html (2026-11-19)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/biometrics/need-biometrics.html (2026-11-19)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/biometrics/when-to-give.html (2026-03-30)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/biometrics/how-to-give.html (2026-11-27)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/application/check-processing-times.html (2026-12-07)
- https://www.canada.ca/content/dam/ircc/documents/json/data-ptime-en.json and data-ptime-non-country-en.json (December 9, 2026)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/special-measures/ebola-2026.html (2026-11-27)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/admissibility-enforcement/overcome-criminal-convictions.html (2026-07-23)
- https://www.canada.ca/en/immigration-refugees-citizenship/services/protect-fraud.html (2026-02-23)
- https://ircc.canada.ca/english/information/fees/fees.asp (2026-12-01)
- https://ircc.canada.ca/english/information/fees/fee-changes.asp (2026-12-01)
- https://ircc.canada.ca/english/helpcentre/answer.asp?qnum=1016, 1043, 1053, 1058, 1049, 1092, 1232, 1233, 1234 (&top=16) (all 2026-11-30)
- https://www.canada.ca/en/border-services-agency/services/arrivecan.html (2024-09-07)
- https://www.cbsa-asfc.gc.ca/travel-voyage/ivc-rnc-eng.html (2026-08-18)
- https://www.cbsa-asfc.gc.ca/services/border-tech-frontiere/pik-bip-eng.html (2026-02-03)
- https://www.cbsa-asfc.gc.ca/travel-voyage/bring-apporter-eng.html (2025-04-02)
- https://www.cbsa-asfc.gc.ca/travel-voyage/checklist-aidememoire-eng.html (2026-03-11)
- https://www.cbsa-asfc.gc.ca/travel-voyage/inspections-eng.html (2025-01-28)
- https://www.cbsa-asfc.gc.ca/travel-voyage/ttd-vdd-eng.html (2026-05-29)
- https://www.cbsa-asfc.gc.ca/travel-voyage/cannabis-eng.html (2026-11-12)
- https://www.cbsa-asfc.gc.ca/travel-voyage/penalties-sanctions-eng.html (2025-08-27)
- https://www.cbsa-asfc.gc.ca/import/iefw-iefa-eng.html (2025-07-24)
- https://www.cbsa-asfc.gc.ca/publications/dm-md/d19/d19-13-2-eng.html (2026-06-25)
- https://www.cbsa-asfc.gc.ca/services/fpa-apa/penalties-sanctions-eng.html (2021-03-09)
- https://www.cbsa-asfc.gc.ca/services/fpa-apa/bringing-apporter-fpa-eng.html (2023-09-13)
- https://www.canada.ca/en/health-canada/services/drugs-health-products/compliance-enforcement/importation-exportation/personal-use-health-products-guidance/document.html (2026-07-13)
- https://www.canada.ca/en/health-canada/services/health-concerns/controlled-substances-precursor-chemicals/controlled-substances/compliance-monitoring/travelling-into-and-out-of-canada-with-prescription-medication-containing-controlled-substances.html (2026-10-01)
- https://www.canada.ca/en/health-canada/services/publications/health-system-services/canada-health-act-annual-report-2024-2025.html (2026-06-18)
- https://www.canada.ca/en/services/health/healthy-living/environment/air-quality/wildfire-smoke/protecting-your-physical-mental-health.html (2026-07-20)
- https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-which-rate/calculator.html (2025-04-01)
- https://www.ontario.ca/page/drive-ontario-visitors (metadata 2021-05-14)
- https://icbc.com/insurance/moving-travelling/insurance-students-military-tourists (no date shown)
- https://www.quebec.ca/en/transports/traffic-road-safety/winter-road-safety/requirements-for-winter-tires (no date shown)
- https://www2.gov.bc.ca/gov/content/transportation/driving-and-cycling/traveller-information/seasonal/winter-driving/winter-tire-and-chain-up-routes (November 24, 2026)
- https://www2.gov.bc.ca/gov/content/transportation/driving-and-cycling/traveller-information/seasonal/winter-driving/about-winter-tires (November 24, 2026)
- https://www2.gov.bc.ca/gov/content/transportation/driving-and-cycling/traveller-information/seasonal/winter-driving/visitors (November 24, 2026)
- https://parks.canada.ca/voyage-travel/admission (2026-12-07)
- https://parks.canada.ca/voyage-travel/conseils-tips/choisis-canada-choose/admission (2026-12-07)
- https://parks.canada.ca/pn-np/ab/banff/visit/tarifs-fees (2026-02-12)
- https://parks.canada.ca/pn-np/ab/banff/visit/parkbus/louise (2026-10-06)
- https://parks.canada.ca/pn-np/ab/banff/securite-safety/conduite-driving (2025-02-05)
- https://parks.canada.ca/pn-np/ab/jasper/activ/experience/hiver-winter/pcghiver-ipwinter (2026-08-10)
- https://parks.canada.ca/voyage-travel/securite-safety/urgence-emergency (2026-11-10)
- Not opened: https://www.canada.ca/en/sr/srb.html (site search, 403), https://saaq.gouv.qc.ca/ (bot CAPTCHA). CRA rebate
  pages opened (rc4027, travel and convention industry, "Claim a GST/HST rebate") did not contain the visitor-rebate
  sentence.
