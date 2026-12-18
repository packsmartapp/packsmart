# Visit Japan Web, step by step: official sources (for the "How to use Visit Japan Web" page and Packy)

How this note was made: written 18 Dec 2026. Every fact below was read on 18 Dec 2026 with curl from an official
Japanese government page: the Digital Agency's Visit Japan Web pages (services.digital.go.jp, www.digital.go.jp), the
Visit Japan Web Instruction Manual (www.vjw.digital.go.jp, Version 3.17, 1 November 2026), the Visit Japan Web site's
own FAQ and English screen wording (read from the site's published files, see "Sources"), Japan Customs
(www.customs.go.jp), the Immigration Services Agency of Japan (ISA, www.moj.go.jp/isa, Japanese only; quotes from it
are translated faithfully and marked "(translated)") and JNTO (www.japan.travel). Nothing comes from a blog, an agent
or a look-alike site. Rules and screens change: the page and Packy should say "check the current rules" and name the
official page in plain text (no link, D59). Related notes: `japan-basics-sources.md` section 5 (entry basics),
`japan-customs-medicines-sources.md` ("Declaring at customs"), `japan-everyday-sources.md` ("Tax refund at the airport
with Visit Japan Web") and `etiquette-sources.md` section 11 (the 1 Nov 2026 refund method).

## Sources (all read 18 Dec 2026)
- Digital Agency, "Visit Japan Web" (services site, the official info page): https://services.digital.go.jp/en/visit-japan-web
- Digital Agency, "How to use | Visit Japan Web": https://services.digital.go.jp/en/visit-japan-web/guide
- Digital Agency, Visit Japan Web announcements: https://services.digital.go.jp/en/visit-japan-web/news (items read:
  20231214-01, 20240125-01, 20240307-01, 20250605-01, 20261102-01, 20261111-01, 20261202-01; the 2 Jun 2025 item
  "The substitute entry function was discontinued" is listed but its page returned 404)
- Digital Agency, "Visit Japan Web" policy page (last updated 16 Jul 2024): https://www.digital.go.jp/en/policies/visit_japan_web
- Visit Japan Web Instruction Manual, Version 3.17, November 1, 2026 (English, HTML):
  https://www.vjw.digital.go.jp/manual/main/visitjapanweb_manual_en.html . The manual itself warns: "This document is
  based on information current as of the date it was created and may contain information for features and windows
  that differ from the actual Visit Japan Web."
- Visit Japan Web FAQ (the "About using Visit Japan Web" link on the info page, https://www.vjw.digital.go.jp/main/#/vjwpco011-en).
  The page is an app that builds itself in the browser; its 25 English questions and answers were read from the
  site's own published script (main.a7baa500d49a05e2.js), not from a rendered page.
- Visit Japan Web English screen wording, https://www.vjw.digital.go.jp/main/assets/i18n/en.json (the site's own text
  file for its screens). Facts taken only from here are marked "(VJW screen text)": the words are official, but where
  on which screen they appear was not seen.
- Japan Customs, "Procedures of Passenger Clearance": https://www.customs.go.jp/english/summary/passenger.htm
- Japan Customs, "Declaration of Accompanied Articles and Unaccompanied Articles":
  https://www.customs.go.jp/english/passenger/declaration/declaration_app.html
- Japan Customs, "The Electronic Customs Declaration Gates (e-Gates) are available at 7 International Airports":
  https://www.customs.go.jp/english/passenger/egate.htm
- Japan Customs, "Immigration and Customs procedures in one! (Integrated KIOSKs)":
  https://www.customs.go.jp/english/passenger/Pilot_kiosk.htm , with its PDFs kiosk_1.pdf (overview), kiosk_2.pdf
  (start dates) and kiosk_3.pdf (operating hours), both dated 11 Dec 2026 in the file data, same folder.
- Japan Customs, "Online Procedure Details (Tax Exemption (Refund) Program for Foreign Visitors)":
  https://www.customs.go.jp/kaigairyoko/taxrefund/vjw.html
- ISA, 入国審査時には「外国人入国記録」をご提出ください (Please submit the "Disembarkation Card for Foreigner" at
  immigration): https://www.moj.go.jp/isa/immigration/procedures/translation.html
- ISA, 共同キオスクの運用について（お知らせ） (Operation of the Integrated Kiosks): https://www.moj.go.jp/isa/06_00024.html
- ISA, English translation sheet of the paper ED card (外国人入国記録用紙（英語）): https://www.moj.go.jp/isa/content/930002134.pdf
- ISA, 外国人の上陸手続 (Landing procedure for foreign nationals, Immigration Act art. 6, 7, 10, 11):
  https://www.moj.go.jp/isa/immigration/procedures/zyouriku_00001.html
- JNTO, "Customs and Duty": https://www.japan.travel/en/plan/customs-and-duty/
- JNTO, "Visa Information": https://www.japan.travel/en/plan/visa-info/

## 1. What Visit Japan Web is, who runs it, required or not, cost, languages
- What it is: "This is a service that allows you to perform arrival procedures(immigration, customs) and "Tax-free
  shopping service" online." "It can be used not only by those entering the country from overseas but also by those
  returning to Japan." "By registering the information necessary for immigration procedures in advance and presenting
  the 2D code at the time of immigration procedures, you can go through the immigration procedures smoothly."
  "Foreigners can also use it for tax-free purchases during their stay in Japan." (Digital Agency, VJW info page)
- Who runs it: the Digital Agency, Government of Japan ("© Digital Agency, Government of Japan"; the policy page sits
  on digital.go.jp). ISA: "Visit Japan Web is a web service provided by the Digital Agency" (translated; ISA, Integrated
  Kiosks page).
- It is a website, not an app: "This service does not provide any apps." The Digital Agency warned on 14 Dec 2023:
  "Suspicious apps such as "Visit Japan Web Info" were found ... If you have downloaded any suspicious application,
  please uninstall it immediately." (Digital Agency announcement, 14 Dec 2023) The manual explains how to add the site
  to the Home Screen for offline use (section 5 below).
- The official addresses: the info page moved to https://services.digital.go.jp/en/visit-japan-web/ on 7 Mar 2024
  (announcement); the service itself (login) is https://www.vjw.digital.go.jp/ (linked as "Start using the service
  now" on the info page and by Japan Customs). Emails come from the domain "@vjw.digital.go.jp" (manual 2-1).
- Fees / fake sites: "We have found the site that requires Visit Japan Web users to pay some kinds of application fee.
  It should be noted that the Digital Agency Japan never request Visit Japan Web users to pay some fees."
  (Digital Agency announcement, 5 Jun 2025). The terms of use say only that "The cost of acquiring or renewing the
  passport required to use this Service and all other costs related to the use of this Service shall be borne by the
  user" (VJW screen text, Terms of Use); no page states a fee for the service.
- Required or optional:
  - JNTO: "Is advance registration through the Visit Japan Website required? Registration is not required, but advance
    registration makes procedures like tax-free shopping more convenient" (JNTO, Visa Information).
  - Customs: "Japan Customs recommends submitting declarations electronically via the "Visit Japan Web"." "The
    existing paper version of the Customs Declaration Form can still be used, and can also be printed out (on A4 sized
    paper) in advance." (Japan Customs, Declaration page)
  - Immigration (translated): ISA "recommends" submitting the ED card electronically with Visit Japan Web "for smooth
    entry procedures"; "※You still need to be examined by an immigration inspector." Even people who could use it
    should "submit the paper Disembarkation Card for Foreigner if, for example, you are not used to operating a
    smartphone." (ISA, ED card page)
  - In plain words: recommended, not required; the paper ED card and paper customs form are still accepted.
- Languages: "Japanese, English, Simplified Chinese, Traditional Chinese, Korean, Vietnamese, Thai, German, French"
  (VJW FAQ, "What languages are supported by the Service."; the manual 1-1 lists the same nine). The info pages on
  services.digital.go.jp are in Japanese, English, Korean and both Chinese scripts.
- Browsers: "Use the most recent versions of the following browsers ... iOS: Safari, Google Chrome; Android: Google
  Chrome; PC: Google Chrome" (VJW FAQ).
- Phone needed at the airport: "Although you can register the information necessary for immigration procedures from a
  PC, you will need to present your 2D code at the time of immigration procedures using your smartphone or tablet."
  (Digital Agency, VJW info page)
- Help: "Please use the chatbot for inquiries." (VJW info page; chatbot at chatbot.vjw.digital.go.jp). In the app, the
  "?" icon in each screen's header opens "FAQ/Inquiries" ("Check FAQ" or "Start a chat session now") (manual 1-2).
- Data kept: "Your account and registration data will be deleted from the system one and a half years after your last
  login. The data submitted to each administrative agency will be saved according to the rules of each organization."
  (VJW FAQ). Deleting the account does not delete "information submitted to each administrative agency" (manual 2-5).

## 2. What it covers, and where the codes work
- On the "Japan Entry/Return Procedure" screen (for foreign visitors): "Quarantine (Confirmation of Health
  Condition)", "Immigration clearance and Customs declaration", "Link VISA (Optional)", "Display QR Code" (manual
  chapters 4 to 7). Separately on the Home screen: "Procedure for Tax-Free Shopping and Tax Refund" (chapter 9) and
  three information links, "Travel insurance (strongly recommended)", "Natural disaster information notice" and
  "Official guide for traveling Japan", which open JNTO sites (chapter 10).
- Immigration: you register the "Disembarkation Card For Foreigner" (the ED card). Customs: the "Declaration of
  Accompanied Articles and Unaccompanied Articles". Since 25 Jan 2024 one code does both: "both procedures were made
  available with one unified 2D code"; "The 2D code before the change cannot be used." (Digital Agency announcement,
  25 Jan 2024). Japan Customs: "2D codes created by the Customs Declaration App can no longer be effective since that
  date." (Customs, e-Gate page)
- Quarantine: answering the health questions shows "a message from the Ministry of Health, Labour and Welfare
  (quarantine station) ... Answers will not be registered in this service." (VJW FAQ). Since 29 April 2023 no vaccination
  or pre-departure test certificate is needed and the "Quarantine Procedures (Fast Track)" button was removed (Digital
  Agency announcement, 28 Apr 2023).
- Visa: VJW does not apply for a visa. "Check whether or not you need a VISA to enter Japan using the following
  website" (MOFA's visa page); "If you have applied for a VISA online, you can check your grant notification after
  registering planned entry/return." (VJW FAQ). Linking a visa is "Optional" (manual chapter 5).
- Tax-free shopping and refund: see section 6.
- Where the immigration and customs code is shown: "The 2D Code for immigration clearance and customs declaration can
  be used at the immigration counter, and at the electronic declaration terminal or inspection table for customs
  declaration. After completing the declaration at the electronic declaration terminal, you can use the electronic
  declaration gate." (Digital Agency, How to use, STEP 4)
- Customs e-Gates (electronic declaration terminals and gates), seven airports: "New Chitose Airport, Narita
  International Airport, Haneda Airport, Chubu Centrair International Airport, Kansai International Airport, Fukuoka
  Airport, Naha Airport." (Japan Customs, e-Gate page, read 18 Dec 2026). "Electronic declaration can also be carried
  out at some customs inspection desk equipped with electronic declaration terminal for inspection desk." (Customs,
  Declaration page)
- Integrated Kiosks (immigration and customs in one), from the ISA table (translated; dates in the Japanese era
  converted) and the Customs PDFs, read 18 Dec 2026:
  - Kansai Terminal 1: from 1 Apr 2025, arrival route and inside the immigration hall, 08:00 to 22:00.
  - Kansai Terminal 2: from 1 Apr 2025, inside the immigration hall, 09:00 to 21:00.
  - Haneda Terminal 2: from 1 Apr 2025, arrival route and inside the immigration hall, 04:30 to 23:30.
  - Haneda Terminal 3: from 11 Apr 2025, arrival route and inside the immigration hall, 24 hours.
  - Narita Terminals 1 and 2: from 24 Sep 2026 (令和8年9月24日), arrival route and inside the immigration hall,
    07:00 to 21:30.
  - Narita Terminal 3: from 7 Apr 2025, arrival route, 07:00 to 21:30.
  - Fukuoka: from 1 Dec 2025, arrival route and inside the immigration hall, 07:00 to 21:00.
  - "Operating hours may change depending on passenger flight schedules" (translated; ISA). Customs adds: for kiosks
    "inside the Immigration Inspection Area, please contact the Immigration Services Agency of Japan."
- Which airports and seaports accept the code at the immigration counter: no official page read today gives a list
  (see "Not verified"). The How to use page and the FAQ speak of "the immigration counter" / "Immigration clearance
  counters ... in airports" without naming airports.

## 3. Before you start: when, what to have ready, account, passport, family
- When: ISA (translated): "For smooth immigration examination, please enter it before you arrive at the immigration
  inspection area." (ISA, ED card page). Plans: "You can register plans up to December 31 the following year" and "up
  to 100 schedules for planned entry/return" (manual 4-1). No official page read gives a minimum or maximum number of
  hours or days before arrival.
- What you need (from the manual's fields):
  - An email address and a password: "An email address and password are required to create an account." Password "10
    characters or more and must be a combination of uppercase Latin alphabet + lowercase Latin alphabet + numerical
    values + symbols" (manual 2-1).
  - Your passport: "The passport, etc. used for input must be valid, not expired, and legitimate." (VJW screen text).
    Fields: passport number, surname, given name, nationality, date of birth, date of expiry (manual 3-1 (6)). A warning
    shows if the passport has less than 6 months left ("Check remaining length of passport") (manual 3-1).
  - Occupation and home address (country and city) (manual 3-1 (7)).
  - Your flight: "Airline company name" and "Flight number (numbers only)", or "Boarded flight number" for "ZZ: OTHER
    AIRLINE"; "Point of embarkation"; "Planned arrival date in Japan" (manual 4-1 (6)). On the ED card screen the field
    is "Last flight No." and "For codeshare flights, please enter the main operating flight." (manual 7-1 (4))
  - Your address in Japan (accommodation): postal code, prefecture, city, address, "Hotel name, place of stay", and a
    phone number ("TEL: Enter your telephone number in Japan") (manual 4-1 (7), 7-1 (5)).
  - Purpose of visit and intended length of stay (years, months, days) (manual 7-1 (6), (7)).
  - For customs: quantities of alcohol, cigarettes, heat-not-burn, cigars, other tobacco and perfume, and any other
    goods over 10,000 yen per item (manual 7-1 (12), (13)).
- Create an account (manual 2-1): "Create an account" on the Login Screen, tick "I agree to the Terms of Use" and "I
  agree to the Privacy Policy", "Next", enter email and password, pass the hCaptcha check, then enter the confirmation
  code sent by email and click "Create an account". "Keep this screen open until the account creation prosess is
  complete. If you close this screen, the confirmation code will be invalidated". If no email arrives: check spam, do
  not block "@vjw.digital.go.jp", check the address; "Reissue confirmation code". Since 11 Nov 2026 there is "guidance
  for users who choose email address verification during account creation" (announcement), i.e. hCaptcha's email
  option instead of the picture check ("hCaptcha Accessibility Access", manual 2-1).
- Multi-factor authentication: "Multi-factor authentication is optional. Visit Japan Web can be used normally without
  setting." (manual 2-2-1). If set, the code comes from an authenticator app (Google Authenticator, Microsoft
  Authenticator), not by email (VJW FAQ). If you lose the phone without turning it off: "please delete your account and
  create an account." (VJW FAQ)
- Register yourself ("Your Details", manual 3-1): first the "Entry/return procedure category" (Japanese passport? re-entry
  permit? A visitor answers "No" to both), then the passport: "Scan with camera" (recommended, reads the passport by
  OCR) or "Enter information yourself". Scan tip: "Align your passport with the white guide frame ... The scan might
  not complete successfully due to reflected light ... If the scan fails, click "Start camera" and try scanning your
  passport again." "Check that the automatically entered details are correct." Names: "Enter this within 39
  characters", Latin letters, numbers, comma, hyphen, period and spaces. Then basic information, then "Register";
  "Registration complete." A visitor then gets "Check whether or not you need to apply for a visa".
- Family and children (manual 3-3, FAQ):
  - "You can register up to 10 family members traveling with you." "When a family member undergoes immigration
    procedures at the same time can be registered as family members traveling with you." (manual 3-3)
  - "In order to use Visit Japan Web, one account is required for each person, so in principle, please create an
    account with a different email address for each person. However, When a family member undergoes immigration
    procedures at the same time, they can register as accompanying family members in the account of the
    representative and create QR Codes for the accompanying family members in one account." (VJW FAQ)
  - "You cannot create multiple accounts at the same time with a single email address." (VJW FAQ)
  - "Entry and return procedures will be processed one person at a time. Please register the information required for
    the procedure, also for accompanying family members, one person at a time." (manual 3-3, 4-1)
  - ISA (translated): "Please also enter accompanying family members' information in Visit Japan Web one person at a
    time and create and show a 2D code for each." (ISA, ED card page)
  - No page read gives a minimum age; children are registered as family members. At the gates: "a child less than 100
    cm tall is able to pass through the gate with a family member" (Customs e-Gate page); the Integrated Kiosks: "persons
    under 135 cm in height are not eligible to use the system" (Customs kiosk page).

## 4. The steps, in the official order
The Digital Agency's "How to use" page (read 18 Dec 2026):
- "STEP 0 : Create an Account/Login. You need an email address to create an account."
- "STEP 1 : Register User Information. Register your personal information, such as passport information."
- "STEP 2 : Register Entry/Return Plan. Register your entry/return plan."
- "STEP 3 : Enter Entry/Return Procedures Information. Click your registered plan, and enter the information required
  for entry/return procedures." Quarantine: "Answer the questions in "Quarantine (Confirmation of Health Condition)" on
  the procedure page". "Immigration Clearance and Customs Declaration: Register your information in "Immigration
  clearance and Customs declaration" on the procedure page."
- "STEP 4 : Display the 2D Code During Entry/Return Procedures. Display the 2D Code from the procedure page."

The manual's screens and buttons for a foreign visitor (Version 3.17):
1. Login Screen: "Create an account" (2-1); then "Login" with email and password (2-2); optional multi-factor set-up
   ("Yes"/"No", "Next").
2. Home Screen, "Your Details": category, passport (scan or type), basic information, "Register" (3-1). Optional:
   "Details of family members traveling with you", "Add" (3-3).
3. Home Screen, "Register new planned entry/return" (4-1): choose "Copy registered entry/return details", "Copy details
   from VISA application" or "Proceed to registration without copying details"; then "Trip name" (optional; blank uses
   the arrival date), "Planned arrival date in Japan", "Airline company name", "Flight number", "Point of
   embarkation" (a link "If you are connecting multiple flights" opens help); then "Address in Japan (Accommodation)";
   then tick the family members with you; "Confirm entered details", "Register plan". "Registered planned
   entry/return". Click "To entry/return procedure".
4. "Japan Entry/Return Procedure Screen" (4-1 (11)): optional "Link VISA" (enter the visa issue number, "Obtain VISA
   details") (5-1); "Quarantine (Confirmation of Health Condition)" questions (6-1).
5. "Immigration clearance and Customs declaration" (7-1): a dialog explains the process (link "Examples of electronic
   declaration at Immigration clearance and Customs declaration"), "Next"; then:
   - Basic information: occupation, home country and city, "Date of Arrival in Japan", "Last flight No.", "Point of
     embarkation" (filled in from the plan; edits here do not change the plan).
   - Address in Japan (Accommodation), "TEL".
   - "Disembarkation Card For Foreigner - Immigration information to Japan": "Purpose of visit"; "Intended length of
     stay in Japan" (years 0 to 5, months 0 to 12, days 0 to 180).
   - "Disembarkation Card For Foreigner - Questions": "Yes"/"No" to each. The paper card's three questions are: "Have
     you ever been deported from Japan, have you ever departed from Japan under a departure order, or have you ever been
     denied entry to Japan?"; "Have you ever been found guilty in a criminal case in Japan or in another country?"; "Do
     you presently have in your possession narcotics, marijuana, opium, stimulants, or other controlled substances,
     firearms, crossbow, swords, explosives or other such items?" (ISA, English ED card sheet). That the VJW screen asks
     the same three in the same words was not seen (screen images only).
   - If family members are on the plan: "Input for accompanying family members at the same time" ("Yes" lets their
     customs answers copy yours; it overwrites any already registered).
   - Customs "Questions 1/5 to 4/5" and "Question 5/5" (unaccompanied articles, with quantity; "If you are unsure of the
     quantity, enter "0""), "Personal Effects" (alcohol bottles, cigarettes, heat-not-burn boxes, cigars, other tobacco
     in g, perfume in oz), "Other article names" ("Items purchased for personal use do not need to be entered if they have
     a market value of 10,000 yen or less per item"; up to 8 items, with currency).
   - "Entered Details Confirmation": tick "The above entry is true and correct", "Register". "Registration complete."
6. Show the code (7-3): "Display QR Code" opens the "Procedure Guide Dialog"; "After reviewing the precautions, click
   "Agree and display the QR Code"". By showing it, "the person is deemed to have consented to the following: The
   contents of the declaration is true and correct; If the declaration is false, the status of residence may be revoked"
   (VJW screen text). For a family, pick each person from the drop-down "Persons subject to Immigration clearance and
   Customs declaration".
- ISA's own two-step version (translated): "1. Enter the Disembarkation Card for Foreigner. 2. Display the 2D code and
  show it to the immigration inspector." (ISA, ED card page)

## 5. On arrival
- Order on arrival, as Customs and ISA describe it: immigration first (show passport and the code at the counter, or
  use an Integrated Kiosk where there is one), then baggage claim, then customs (the electronic declaration terminal,
  then the e-Gate or the inspection desk).
- Immigration counter: "The following information is scanned at the immigration clearance counter. Passport; QR Code
  for the Visit Japan Web service" (VJW screen text). The law still applies: a foreign national must be examined by an
  immigration inspector and give fingerprints and a face photo unless exempt (translated; ISA, landing procedure page).
- Integrated Kiosk (Narita, Haneda, Kansai, Fukuoka): "By scanning the 2D code and IC passport at Integrated KIOSKs and
  following the instructions, the necessary information for customs and immigration procedures can be provided
  electronically all at once." "When the procedure is completed at Integrated KIOSKs, the alphabet (a, b, c, d) is
  displayed. Please follow the alphabetical marks". "Integrated KIOSKs users can promptly complete immigration
  procedures at a dedicated booth." Non-IC passports can use the kiosk but then "cannot use the electronic declaration
  gate". Every person, family included, "one by one". (Customs, Integrated KIOSKs page) The kiosk takes fingerprints
  from foreign nationals as well as photos (translated; ISA kiosk page).
- Customs e-Gate: "Passengers must hold their IC passport and the 2D code over the terminal scanner, and follow its
  guidance"; "make customs declarations electronically by using an electronic declaration terminal during the waiting
  times for checked baggage". "It is necessary to have an IC passport for the e-Gate." Remove "masks, sunglasses, or any
  item covering face". "Even when passengers declare electrically, their baggage may be inspected by Customs officers."
  Carts and wheelchairs can go through. Face photos are "deleted immediately after passengers pass through the gate".
  (Customs, e-Gate page)
- Screenshots: ISA (translated): "※The QR code can also be used as a screenshot. However, please note: if there is any
  correction to the registered information, you must correct the registered information and create the QR code
  again." (ISA, ED card page; the Integrated Kiosk page says the same of the 2D code). VJW screen text: "A screenshot
  of the QR Code can also be accepted"; "If there are any corrections to the registered information, a new QR Code
  should be created". Not for tax-free: "Display the Tax-Free 2D Code when tax-free shopping ... Screenshots cannot be
  used." (Digital Agency, How to use)
- No data or no signal:
  - "To use this service offline, you must have connected to the Internet and logged in to Visit Japan Web, and stay
    logged in. If you stay logged in, QR code for Entry/return can be used offline." "Please use the free Wi-Fi at the
    airport and connect to the internet." (VJW FAQ)
  - "If you register from an airplane or other location and planning to use the app offline, stay logged in"; "If you
    logout while you are offline, the data you are inputting may be lost"; "a network connection is required to login
    again" (VJW screen text).
  - Offline set-up (manual, Appendix): iPhone/Safari "Add to Home Screen"; Android/Chrome "Add Visit Japan Web to the
    Home Screen" / "Install"; PC/Chrome "Install Visit Japan Web". Offline you can see registered plans, register or edit
    the immigration and customs details, and show the code, but not create an account, register your details, add a new
    plan, link a visa or edit family members; "For Chapters 4, 6, 7, 8 and 9, you need to login online in advance to
    operate offline."
  - Editing family members on the immigration and customs form needs a connection (VJW FAQ).
- No phone, or it does not work: the paper forms are still accepted. Customs: "Customs declaration forms are available
  on the plane, the ship, or at Customs." (Customs, Procedures of Passenger Clearance); "The existing paper version ...
  can still be used, and can also be printed out (on A4 sized paper) in advance" (Customs, Declaration page). ISA
  (translated): submit "the paper Disembarkation Card for Foreigner" if you are not used to a smartphone; the paper card
  comes in Japanese-English-Chinese (traditional), Japanese-English-Chinese (simplified) and Japanese-English-Korean
  versions, with explanation sheets in nine languages, and must be filled in "in English or Japanese" (ISA, ED card page).
- Who cannot use the electronic ED card (translated, ISA ED card page): it is for "foreign nationals entering Japan
  newly"; "re-entry (including special re-entry), special landing (特例上陸), persons under the Japan-US SOFA, the UN
  Forces SOFA and the RAA are not eligible." The page does not say which travellers count as "special landing"; do not
  explain it beyond the quoted words (see "Not verified"). Crew: the customs
  duty-free allowance on the VJW form is "for each person, other than crew members" (VJW screen text).
- Residents and Japanese nationals: the "Entry/return procedure category" splits them off. Those with a Japanese
  passport or a re-entry permit get only the customs declaration ("Declaration of Accompanied Articles and Unaccompanied
  Articles", manual chapter 8), not the ED card, and do not see the tax-free menu (manual 9-1).
- Transit / connecting flights: the plan screen has a help link "If you are connecting multiple flights" (manual 4-1).
  Its exact instruction could not be read as one text (see "Not verified"). No official page read covers airside
  transit passengers who do not enter Japan.
- Repeat visitors, priority lane (VJW screen text, not described in the manual or on any ISA page read): "If you have
  entered Japan at least once within the past year from your current date of arrival in Japan, you can use the priority
  lane for immigration clearance"; you "need to scan the QR Code on the landing permission seal on your passport from
  your previous entry into Japan within the last year"; "you need to be connected to the network in order to scan the
  QR Code"; "If your passport has been replaced, the landing permission seal on the previous passport will not be
  applicable"; "Your spouse, children, and parents (family members within one degree of kinship) can also use the
  priority lane with you"; you present "the QR Code for the priority lane at the entrance to the immigration clearance
  area". Which airports have the lane was not found.

## 6. Tax-free shopping and the tax refund (briefly; details in `japan-everyday-sources.md`)
- Who: "Eligible users are foreign nationals whose status of residence is Temporary Visitor, Diplomat, or Official."
  "To create a Tax-Free 2D Code for tax-free shopping, you must register your passport facial image and landing
  permission seal details. In addition, to use Visit Japan Web for online customs confirmation on departure, you must
  register your landing permission seal details." (Digital Agency, How to use)
- When: after you land. "If you were unable to use Visit Japan Web when entering Japan, it can be used after you
  enter." The landing permission seal is the sticker immigration puts in your passport; you scan its QR code with the
  phone camera ("Landing permission seal details" button); it fails if the passport number or nationality does not
  match your registered details, if the status is not eligible, or if the period of stay has expired. (manual 9-1)
- In the shop: show the "Tax-Free QR Code" only "at shops that support the Tax-Free 2D Code"; "Screenshots cannot be
  used." (How to use). "Note that this is not a replacement for the user's passport, residence card or proof of
  immigration. Please make sure to have the required documentation." (VJW FAQ). Creating or updating the code needs a
  connection; once shown online it "can be displayed offline until expiration" (manual, Appendix; VJW FAQ).
- Leaving Japan: "Upon departure, use Visit Japan Web to complete online customs confirmation for goods purchased
  tax-free. Click the "Tax Refund procedure" button to open a separate page." (How to use). Seven airports: "New
  Chitose, Narita, Haneda, Chubu, Kansai, Fukuoka, and Naha" (Digital Agency announcement, 2 Nov 2026). Japan Customs,
  read 18 Dec 2026: "The Visit Japan Web procedure must be completed before check-in (baggage drop) by connecting to the
  dedicated Wi-Fi network in the international departure lobby (before entering the security checkpoint). SSID:
  Customs_WiFi_For_TaxRefund PW: jcustoms" (Customs, Online Procedure Details). Note: the "before check-in (baggage
  drop)" wording is new since the 3 Dec 2026 reading in `japan-everyday-sources.md`.

## 7. Common mistakes and FAQ items (official wording)
- Length of stay (translated, ISA ED card page): "Mistakes in entering the number of days of stay are frequent, so
  please be careful. (If you wish to land for a short stay (sightseeing, business, visiting relatives, etc.), enter a
  number of days of 90 or less in the days field.)"
- Editing your details does not update the form: "Even if Basic Information is revised, the registered information on
  Immigration clearance and Customs declaration will not be automatically updated. Therefore, revise Immigration
  clearance and Customs declaration in the same way." (manual 3-1 (9))
- Editing after you register: open "Immigration clearance and Customs declaration" again, click "Edit" on the section,
  tick "The above entry is true and correct", "Update" (manual 7-2); or "Confirm the contents of the declaration" in the
  Procedure Guide before the code shows (manual 7-3). After a change, a screenshot of the old code is out of date:
  create the code again (ISA).
- Names: the passport scan fills the fields; "Check that the automatically entered details are correct. If there is an
  error, scan your passport again, or correct the details manually." (manual 3-1 (6)). For tax-free, the landing seal
  must match the registered passport number and nationality (manual 9-1). No official page read covers a mismatch
  between VJW and the airline booking.
- Code shows no QR / wrong person: on the QR Code screen, pick the person from the drop-down (manual 7-3). The FAQ
  suggests clearing the browser cache (steps for Safari and Chrome) for display problems (VJW FAQ, "How to clear the
  browser cache?").
- Cannot log in: check spelling; "When you forgot your password" resets it; check spam and do not block
  "@vjw.digital.go.jp" (VJW FAQ).
- Several trips: each trip is a "planned entry/return" (up to 100); a new one can copy an earlier one ("Copy
  registered entry/return details") (manual 4-1). Your account stays; it is deleted 1.5 years after the last login (FAQ).
- Family on one account: only for people who go through immigration at the same time (FAQ, manual 3-3).
- An old customs-app code: "2D codes created by the Customs Declaration App can no longer be effective" (Customs).
- Expired passport: "Passport expired" shows and "Your passport has expired. Please register a new passport." (manual
  3-1; VJW screen text). After a new passport, the tax-free landing seal details must be updated (manual 9-1).
- Fake sites and apps: there is no VJW app and no fee (Digital Agency, 14 Dec 2023 and 5 Jun 2025).

## Not verified (could not be confirmed from an official page on 18 Dec 2026)
- The list of airports and seaports where the Visit Japan Web code is accepted at the immigration counter. ISA's ED
  card page and the Digital Agency's pages read today name no airports; the only official lists found are for customs
  e-Gates (7 airports), the Integrated Kiosks (Narita, Haneda, Kansai, Fukuoka) and the online tax refund (7 airports).
  Do not say "all airports" or name seaports.
- Any deadline or recommended number of hours before arrival (ISA says only "before you arrive at the immigration
  inspection area"; plans can be registered up to 31 December of the following year). Never write "6 hours" or "72
  hours".
- Whether the VJW Questions screen uses exactly the paper ED card's three questions (manual shows screen images only).
- The exact instruction in the "If you are connecting multiple flights" dialog: its text is split into fragments in
  the site's screen file ("Enter Boarded flight number", "Enter the", "first", "Point of embarkation that you can be
  confirmed by your flight ticket, etc."), and the manual's ED card field is "Last flight No.". Not stated here.
- The immigration "priority lane" for repeat visitors: found only in the site's screen text, not in the manual (3.17)
  or on ISA's pages; which airports have it and since when was not found.
- Airside transit passengers and crew: no official page read says they use or skip VJW (the ISA exclusion of
  "special landing" is stated; how it applies to each traveller was not spelled out).
- Minimum age or a parent registering a baby: no rule found beyond family registration and the gate height limits.
- The Digital Agency announcement of 2 Jun 2025 ("The substitute entry function was discontinued"): listed, page
  returned 404; what the function was is not stated.
- ISA's face recognition gates for foreign visitors and the ISA pages in English: ISA's site is Japanese only (with a
  machine translation panel); no ISA page on face recognition gates for foreign short-term visitors was found today.
- The Customs Integrated Kiosk PDF's merged table cell for Narita: read together with ISA's table, which gives
  Terminals 1 and 2 the same start date, 24 Sep 2026.
- The look of each screen and button labels may differ from the manual ("may contain information for features and
  windows that differ from the actual Visit Japan Web", manual note). No account was created to test it.
