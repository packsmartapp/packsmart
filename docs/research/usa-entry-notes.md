# United States entry and visitor rules: official sources

Read 10 December 2026.

How these were read: the Department of Homeland Security (dhs.gov), U.S. Customs and Border Protection (cbp.gov), the
Transportation Security Administration (tsa.gov) and USDA APHIS (aphis.usda.gov) refuse plain curl (Akamai "Access
Denied") but loaded in headless Chrome; the text below is from that HTML. The official ESTA site (esta.cbp.dhs.gov) is
an app whose page text, FAQ answers included, sits in its own language file (esta.cbp.dhs.gov/assets/i18n/en.json),
which was read with plain curl; the home page and FAQ also loaded in headless Chrome. USA.gov, the National Park
Service (nps.gov) and NOAA's National Hurricane Center (nhc.noaa.gov) and CDC (wwwnc.cdc.gov) loaded with plain curl.
Presidential proclamations and agency notices were found through the Federal Register's own search API
(federalregister.gov/api) and read in full from govinfo.gov (the Federal Register's HTML pages ask for a CAPTCHA).
CBP's six-month passport bulletin (a PDF) refuses curl; it was fetched inside a headless Chrome page on cbp.gov and
read with pdftotext.

The sandbox could NOT open these hosts at all: travel.state.gov (Cloudflare "Attention Required", also in Chrome),
the U.S. embassy sites (uk.usembassy.gov and in.usembassy.gov: HTTP 405 with curl, "Technical Difficulties" in
Chrome), www.state.gov (HTTP 405), i94.cbp.dhs.gov (Access Denied, also in Chrome), visittheusa.com (Brand USA;
HTTP 403, Cloudflare "Just a moment" in Chrome), 911.gov (HTTP 403). So nothing below is quoted from travel.state.gov
itself. Lines marked "(search summary)" come from a search engine's summary of that page, not from reading the page;
treat them as unconfirmed until read.

Dates: CBP pages show "Last Modified", DHS "Last Updated", NPS "Last updated", USA.gov "LAST UPDATED", CDC "Page last
reviewed". Dates are given below as the page shows them. The ESTA site shows no date.

## 1. Visa Waiver Program (VWP) and ESTA

### 1a. Who is in the VWP (42 countries)

Source: DHS, "U.S. Visa Waiver Program" (dhs.gov/visa-waiver-program; Last Updated: 10/28/2026).

- "The Visa Waiver Program (VWP), administered by the Department of Homeland Security (DHS) in consultation with the
  Department of State, permits citizens of designated countries to travel to the United States for business or tourism
  for stays of up to 90 days without a visa."
- "The following countries are currently designated for participation in the VWP." (Country, "VWP Travel Began"):
  Andorra (Oct. 1, 1991), Australia (July 29, 1996), Austria (Oct. 1, 1991), Belgium (Oct. 1, 1991), Brunei (July 29,
  1993), Chile (Mar. 31, 2014), Croatia (Dec. 1, 2021), Czech Republic (Nov. 17, 2008), Denmark (Oct. 1, 1991), Estonia
  (Nov. 17, 2008), Finland (Oct. 1, 1991), France (July 1, 1989), Germany (July 15, 1989), Greece (Apr. 5, 2010),
  Hungary (Nov. 17, 2008), Iceland (Oct. 1, 1991), Ireland (Apr. 1, 1995), Israel (Sept. 29, 2023), Italy (July 29,
  1989), Japan (Dec. 15, 1988), Korea, Republic of (Nov. 17, 2008), Latvia (Nov. 17, 2008), Liechtenstein (Oct. 1,
  1991), Lithuania (Nov. 17, 2008), Luxembourg (Oct. 1, 1991), Malta (Dec. 30, 2008), Monaco (Oct. 1, 1991),
  Netherlands (July 29, 1989), New Zealand (Oct. 1, 1991), Norway (Oct. 1, 1991), Poland (Nov. 11, 2019), Portugal
  (Aug. 9, 1999), Qatar (Nov. 21, 2024), San Marino (Oct. 1, 1991), Singapore (Aug. 9, 1999), Slovakia (Nov. 17, 2008),
  Slovenia (Sept. 30, 1997), Spain (Oct. 1, 1991), Sweden (July 15, 1989), Switzerland (July 1, 1989), Taiwan (Nov. 1,
  2012), United Kingdom (July 1, 1988). That is 42; CBP's "Visa Waiver Program" page (Last Modified: Nov 12, 2024) says
  "permits citizens of 42 countries". The ESTA home page lists the same 42.
- Changes 2024 to 2026: Qatar joined (travel began Nov. 21, 2024). Romania was added and then taken back: "Romania was
  designated on January 9, 2025 but that designation was not implemented before rescission on May 2, 2025." Romania is
  not in the list. (CBP's December 2025 ESTA paperwork notice also says "Due to the removal of Romania from the approved
  list of countries under the VWP, CBP is updating relevant collections".) No other country was added or removed in
  2026 on the pages read.
- Footnotes: "† Citizens of Curacao, Bonaire, St Eustatius, Saba and St Maarten (the former Netherlands Antilles) are
  not eligible to travel to the United States under the VWP if they are applying for admission with passports from
  these countries." "‡ Taiwan refers only to individuals who have unrestricted right of permanent abode on Taiwan and
  are in possession of an electronic passport bearing a personal identification (household registration) number."
  "§ The United Kingdom refers only to British citizens who have the unrestricted right of permanent abode in the United
  Kingdom (England, Scotland, Wales, Northern Ireland, the Channel Islands, and the Isle of Man); it does not refer to
  British overseas citizens, British dependent territories' citizens, or citizens of British Commonwealth countries."
  "** Brunei's ESTA Eligibility has been reduced from two years to one year."
- Former members: Argentina (terminated Feb. 21, 2002), Uruguay (Apr. 15, 2003).
- Hungary (Federal Register notice 2025-18031, 18 September 2025, abstract read): DHS "is normalizing Hungary's
  Electronic System for Travel Authorization (ESTA) travel authorization validity period ... This announcement reverses
  the 2023 DHS determination to reduce the ESTA travel authorization validity period for travel by citizens or
  nationals of Hungary". (Full text not read.)
- New rule (Federal Register 2026-24768, effective 7 December 2026, abstract read): "notice of any change to ESTA
  validity periods will be posted on the DHS VWP website", no longer in the Federal Register.

### 1b. 90 days

- ESTA home page, "WHO SHOULD APPLY?": "Your travel is for 90 days or less." "You plan to travel to the United States
  for business or pleasure." "You are currently not in possession of a visitor's visa."
- ESTA FAQ: "Receiving ESTA authorization does not mean you may stay in the U.S. for two years. It only allows you to
  travel to the U.S. under the terms of the Visa Waiver Program (VWP), which only allows you to stay in the U.S. for 90
  days or less. If you plan to stay for longer than 90 days, you must obtain a visa at the nearest U.S. Embassy or
  Consulate."
- ESTA FAQ, disadvantages: "If you are admitted to the United States under the Visa Waiver Program, you may not change or
  extend your non-immigrant status. If your admission is denied, you have no right to appeal".
- ESTA FAQ, eligibility includes "Have a return or onward ticket" and "Arrive via a Visa Waiver Program signatory
  carrier".

### 1c. ESTA fee and validity

- ESTA home page: "Fee for application is $40.62 USD." "Valid payment methods include MasterCard, VISA, American Express,
  Discover (JCB or Diners Club only), and PayPal."
- ESTA FAQ: "The fee is comprised of three parts : Processing Fee. All applicants requesting an electronic travel
  authorization are charged US $10.62 for the processing of the application. Authorization Fee. If your application is
  approved ... an additional US $30.00 will be added to your payment method. This is comprised of the $17 travel
  promotion fee and the $13 General Fund fee. If your electronic travel authorization is denied, you are only charged
  for the processing of your application."
- ESTA FAQ, "ESTA Fee Increase": "The fee ... has increased from $40.27 to $40.62." "Congress, through the One Big
  Beautiful Bill Act (PL 119-21), added the Treasury General Fund fee of no less than $13 and increased the operational
  fee portion ... from $10.27 to no less than $10.62." "When will CBP begin to collect the new fee? CBP systems updates
  required to collect the new fee amount are scheduled to be effective on October 16, 2026." "if you already have a
  valid, approved ESTA you do not need to re-apply."
- Federal Register 2026-20185 (1 October 2026, "Certain DHS Immigration-Related Fees Required by HR-1: Fiscal Year 2027
  Adjustments for Inflation", read in full on govinfo): table "ESTA authorization ... 40.27 +$0.35 ... 40.62"; "CBP will
  begin assessing the FY 2027 amounts for the HR-1 I-94, ESTA, and EVUS fees described in this notice on October 16,
  2026." "In the event an ESTA application is denied, the fee is $10.62 for FY [2027]". The fee is adjusted for
  inflation each fiscal year, so it may change again in October 2027.
- History (from the same notices): the FY 2026 fee was $40.27 (HR-1). The older $21 fee is gone. USA.gov's ESTA page
  (LAST UPDATED April 10, 2026) still says "The total cost is $40.27": out of date since 16 October 2026.
- Validity, ESTA FAQ: "Unless revoked, travel authorizations are valid for two years from the date of authorization, or
  until your passport expires, whichever comes first." "Your ESTA authorization is generally valid for multiple trips".
  "Note: Effective July 6, 2023, any new ESTA applications for citizens of Brunei using a Brunei passport will have a
  maximum validity period of one year. If your ESTA expires while in the U.S. it will not affect your departure." "If you
  obtain a new passport or change your name, or country of citizenship, you will be required to apply for a new travel
  authorization." CBP FAQ page (Last Modified: Nov 23, 2026): "An approved ESTA is generally valid for two years, or until
  the passport expires, whichever comes first, and allows multiple visits of up to 90 days each." "Keep your approval
  information for your records; a printed copy is not required upon arrival."
- Children: "Even non-ticketed infants are required to have an approved travel authorization".
- Transit: "You must apply for ESTA even if you are only transiting the U.S."

### 1d. Official site and unofficial sites

- The official site is esta.cbp.dhs.gov (banner "OFFICIAL ESTA APPLICATION"); CBP's ESTA page links "Apply for an ESTA"
  to it.
- CBP FAQ page (Nov 23, 2026): "There are a number of third parties that have established websites that charge a fee
  for submitting your application on your behalf. If you have used one of these third party sites, we strongly suggest
  you use your application number to confirm with the official U.S. government site to ensure that your ESTA is in our
  system. We recommend you do this because we have no way of knowing if the information passed through the third party
  website to us is accurate." "CBP cannot refund the money you paid to a third-party website."
- ESTA FAQ: "CBP is not responsible for any additional fees that may be charged by your credit/debit card company or
  PayPal for the transaction." "An application may be submitted by a third party on behalf of a Visa Waiver Program
  traveler."

### 1e. When to apply (72 hours)

- ESTA FAQ: "The Department of Homeland Security recommends that travel authorization applications be submitted when
  travel plans are made." "CBP recommends that you apply for ESTA at the time you book your travel."
- CBP, "Electronic System for Travel Authorization" (Last Modified: Dec 01, 2026): "Travelers may apply at any time before
  travel but are encouraged to apply as soon as they begin making travel plans, preferably before purchasing airline
  tickets."
- USA.gov, "Visa Waiver Program and ESTA application" (April 10, 2026): "It may take up to 72 hours to find out if you
  are authorized to travel to the U.S. under the VWP."
- So the CBP and ESTA pages read do not say "apply at least 72 hours before"; they say apply when you book. The 72 hours
  is USA.gov's wording for how long a decision can take. (travel.state.gov's VWP page, which may carry a 72-hour line,
  could not be opened.)
- ESTA FAQ: "The estimated average time to complete this application is 23 minutes." Possible answers: "Authorization
  Approved", "Travel Not Authorized", "Authorization Pending".

### 1f. ESTA mobile app and the selfie

- ESTA home page: "Download the ESTA App / ESTA Mobile is available now! Try the mobile app for a better mobile
  experience." "You can also search 'US ESTA' on the App Store" / "on the Google Play Store".
- ESTA home page, "WHAT DO I NEED TO APPLY?": "Valid passport(s) from a Visa Waiver Program country." "Traveler's selfie
  photo." "Traveler's valid email address." "Traveler's home address and phone number." "Traveler's emergency point of
  contact phone and email." ESTA selfie box: "Ensure the selfie is not a copy of the photo in the passport. If you submit
  the same photo, the application will be canceled." "No sunglasses, hats, or masks".
- Background, Federal Register 2025-22461 (10 December 2025, CBP paperwork notice, read in full): "CBP intends to update
  the ESTA application website to require applicants to provide a photograph of their face, or 'selfie', in addition to
  the photo of the passport biographical page" and "the ESTA Mobile application currently requires applicants to take a
  live photograph of their face".

### 1g. Who cannot use the VWP

- CBP, "Visa Waiver Program Improvement and Terrorist Travel Prevention Act Frequently Asked Questions" (Last Modified:
  Nov 19, 2026): ineligible "absent an applicable DHS waiver":
  - "Nationals of VWP-participating countries who have traveled to or been present in Iran, Iraq, Sudan, Syria, Libya,
    Somalia, Yemen, or North Korea on or after March 1, 2011, subject to limited exceptions and applicable waivers;"
  - "Nationals of VWP-participating countries who have traveled to or been present in Cuba on or after January 12,
    2021; and"
  - "Nationals of VWP-participating countries who are also nationals of Iran, Iraq, Sudan, Syria, North Korea, or
    Cuba."
  - Exceptions for military service or official government duties in Iran, Iraq, Sudan, Syria, Libya, Somalia or Yemen
    "do not apply to travelers subject to the dual-nationality restriction and do not apply to travel or presence in
    North Korea or Cuba."
  - "These eligibility requirements do not, by themselves, prohibit an individual from seeking travel to the United
    States. Rather, a traveler who is ineligible for travel under the VWP must apply for and obtain a nonimmigrant
    visa".
- ESTA application, eligibility question 9: "Have you traveled to, or been present in Iran, Iraq, Libya, North Korea,
  Somalia, Sudan, Syria or Yemen on or after March 1, 2011?" Tooltip: "If you have been inside the national borders of
  any of these countries even if in transit to a third country you should answer 'Yes' ... You are not required to
  report travel to South Sudan."
- ESTA FAQ on Cuba: "a traveler who at the time of application for an ESTA holds dual nationality with both a VWP country
  and Cuba is not eligible for travel under the VWP using an ESTA and must apply for a visa".
- ESTA FAQ, dual citizens of two VWP countries: "we strongly recommend you choose which one you want to claim for
  purposes of travel to the U.S., and use that country's passport each time you travel." US citizens "should not be
  applying for ESTA".
- ESTA FAQ, when a visa is needed: arriving "aboard a non-signatory air carrier"; staying "more than 90 days"; if grounds
  of inadmissibility may apply; travel "for a purpose other than short-term tourism or business".

### 1h. e-passport

- CBP ESTA page (Dec 01, 2026): "You must have an e-Passport to use the VWP. An e-Passport is an enhanced secure passport
  with an embedded electronic chip. You can readily identify an e-Passport, because it has a unique international symbol
  on the cover."
- ESTA site: "ATTENTION: An e-passport is required to travel under the Visa Waiver Program. ... You may be denied
  boarding by your airline or denied entry into the United States if you do not travel with an e-passport."
- ESTA FAQ: "The passport must have a machine-readable zone on the biographic page. The passport must be an electronic
  passport with a digital chip containing biometric information". Emergency or temporary passports "must be electronic
  passports". UK: "only passports indicating British Citizenship are eligible".
- DHS VWP page, 2015 enhancements: "Use of e-passports for all VWP travelers, regardless of the passport's date of
  issuance".

### 1i. By land

- DHS VWP page: "Effective October 2022, DHS introduced a new requirement for VWP travelers planning to enter the United
  Stated by land to also obtain pre-travel authorization before appearing at the land border crossing." CBP I-94 page
  (Nov 17, 2026): "For Visa Waiver Program (VWP) travelers, an approved Electronic System for Travel Authorization (ESTA)
  is now required for entry and must be obtained prior to arriving at the U.S. land border."
- Contradiction: an old answer still in the ESTA FAQ text says "If you are a citizen of a country that participates in
  the Visa Waiver Program (VWP), and you enter the U.S. by land from Mexico or Canada, an ESTA is not required." The DHS
  and CBP pages above are newer; follow them.

## 2. B-2 visitor visa

travel.state.gov could not be opened, so the visa pages were not read. What was read:

- USA.gov, "How to apply for or renew a U.S. tourist visa" (LAST UPDATED April 14, 2026): "If your country isn't listed,
  you will need a visitor visa." "B-1 for business travel"; "B-2 for tourism and medical treatment". The State Department
  page covers "How to apply using Form DS-160", "Application fees", "How to prepare for your interview at your U.S.
  embassy or consulate". Embassy pages give "Processing times", "Fees", "Your eligibility for an interview waiver". "You
  may renew your visitor visa before it expires. But you must renew it at a U.S. embassy or consulate in your home
  country."
- ESTA FAQ: "Applicants for a B1/B2 visa must in most cases undergo an interview with a United States Department of State
  consular officer, submit their biometric information in advance of travel".
- CBP VWP Act FAQ: "The visa application process generally includes an in-person interview at a U.S. embassy or
  consulate." "Visa applicants should apply through the U.S. embassy or consulate with jurisdiction over their place of
  residence."
- Expedited appointment fee, Federal Register 2026-11513 (9 June 2026, State Department temporary final rule, abstract
  read): "create a $750 fee for an expedited B1/B2 ... nonimmigrant visa (NIV) interview appointment. This new fee will
  allow B1/B2 visa applicants who pay the fee to secure an interview appointment at selected posts within ten business
  days. This service will be an optional premium addition to the standard NIV application fee and will be offered only
  to applicants at limited posts as published on travel.state.gov". "effective July 1, 2026, through December 31, 2026."
  (Whether it is extended past 31 December 2026: not read.)
- Visa bonds, Federal Register 2026-15726 (3 August 2026, State Department final rule, abstract read): "establishes a
  permanent visa bond program. An alien applying for a visa as a temporary visitor for business or pleasure (B-1/B-2)
  may be required to submit a bond ... Consular officers may require covered nonimmigrant visa applicants to post a bond
  of up to $20,000 as a condition of visa issuance". Effective August 3, 2026. (The 2025 pilot, Federal Register
  2025-14826, applied to nationals of countries "having high visa overstay rates, where screening and vetting
  information is deemed deficient, or offering Citizenship by Investment", bonds up to $15,000, 20 August 2025 to 5
  August 2026.) Which countries are covered is listed on travel.state.gov (not read).
- Interview waiver (search summary of travel.state.gov "Interview Waiver Update September 18, 2025" and embassy
  reposts): from 1 October 2025 the waiver is narrowed to renewals of B-1, B-2, B1/B2 visas (or a Mexican Border Crossing
  Card) within 12 months of the prior visa's expiry, plus some diplomatic categories; "applicants under 14 and over 79
  years of age are no longer exempt from the interview requirement"; waiver applicants must apply in their country of
  nationality or residence. Not read.
- Where to interview (search summary of travel.state.gov "Adjudicating Nonimmigrant Visa (NIV) Applicants in Their
  Country of Residence", embassy repost dated September 6, 2025): applicants should book at the embassy or consulate in
  their country of nationality or residence; applying elsewhere may make qualifying harder and the fee is not refunded.
  Not read.
- Visa integrity fee: the USCIS notice on HR-1 fees (Federal Register 2025-13738, 22 July 2025, read in full) says "The
  VISA INTEGRITY FEE required by section 100007 of HR-1 for any alien issued a nonimmigrant visa at the time of such
  issuance. The VISA INTEGRITY FEE requires cross-agency coordination before implementing; the fee will be implemented
  in a future publication." No State Department or DHS notice implementing it was found in the Federal Register up to 10
  December 2026 (searched "visa integrity fee"; the only other hit is a DHS student rule of July 2026 quoting a
  commenter who lists "visa integrity fee ($250)"). Amount and whether it is collected: not verified.
- MRV (application) fee: amount not read on an official page. (search summary of travel.state.gov: USD 185, since 17 June
  2023.) Wait times: the State Department's appointment wait time tool is on travel.state.gov (not opened).

## 3. Canadians, Bermudians, Mexicans

Source: CBP, "Western Hemisphere Travel Initiative" (Last Modified: Nov 17, 2026), land and sea:
- "Canadian citizens can present a valid passport, Enhanced Driver's License, or Trusted Traveler Program card (NEXUS,
  SENTRI or FAST)."
- "Bermudian citizens are required to present a valid passport."
- "Mexican citizens, including children, are required to present a passport with visa, or a Border Crossing Card."
- ESTA FAQ: "No, citizens of Canada who are traveling with a Canadian passport do not need an ESTA."
- MPC (section 6) is open to "Canadian B1/B2 citizen visitors".
- USA.gov, "Entering the U.S. from Canada, Mexico, the Caribbean, and Bermuda" (April 20, 2026): WHTI "determines the
  travel documents needed".
- A plain sentence that Canadians and Bermudians need no visa for tourism was not found on a page read (the CBP and
  ESTA lines above imply it for Canadians). travel.state.gov's Canada/Bermuda visa page not opened.

## 4. Travel bans (presidential proclamations)

Source: Federal Register search of presidential proclamations since 20 January 2025; full texts read on govinfo.gov.

- Proclamation 10949 (signed 4 June 2025, 90 FR 24497), "Restricting the Entry of Foreign Nationals To Protect the United
  States From Foreign Terrorists and Other National Security and Public Safety Threats": "effective at 12:01 a.m.
  eastern daylight time on June 9, 2025." Full restriction on 12 countries (Afghanistan, Burma, Chad, Republic of the
  Congo, Equatorial Guinea, Eritrea, Haiti, Iran, Libya, Somalia, Sudan, Yemen); partial on 7 (Burundi, Cuba, Laos,
  Sierra Leone, Togo, Turkmenistan, Venezuela).
- Proclamation 10998 (signed 16 December 2025, 90 FR 59717), "Restricting and Limiting the Entry of Foreign Nationals To
  Protect the Security of the United States": "This proclamation is effective at 12:01 a.m. eastern standard time on
  January 1, 2026." It keeps and widens the list:
  - Full suspension, continued: "Afghanistan, Burma, Chad, Republic of the Congo, Equatorial Guinea, Eritrea, Haiti,
    Iran, Libya, Somalia, Sudan, and Yemen."
  - Full suspension, new: "Burkina Faso, Laos, Mali, Niger, Sierra Leone, South Sudan, and Syria", and "the entry of
    individuals using travel documents issued or endorsed by the Palestinian Authority (PA)".
  - Partial, continued: "Burundi, Cuba, Togo, and Venezuela."
  - Partial, new: "Angola, Antigua and Barbuda, Benin, Cote d'Ivoire, Dominica, Gabon, The Gambia, Malawi, Mauritania,
    Nigeria, Senegal, Tanzania, Tonga, Zambia, and Zimbabwe." For each: entry "as immigrants, and as nonimmigrants on
    B-1, B-2, B-1/B-2, F, M, and J visas, is hereby suspended", and "Consular officers shall reduce the validity for any
    other nonimmigrant visa".
  - Turkmenistan: "The suspension of entry ... as nonimmigrants on B-1, B-2, B-1/B-2, F, M, and J visas is lifted";
    immigrants remain suspended.
  - Applies only to nationals who "are outside the United States on the applicable effective date" and "do not have a
    valid visa" on that date; "No immigrant or nonimmigrant visa issued before the applicable effective date of this
    proclamation shall be revoked pursuant to this proclamation."
  - Exceptions include "any dual national of a country designated ... when the individual is traveling on a passport
    issued by a country not so designated", lawful permanent residents, some diplomatic visas, and athletes and teams
    "traveling for the World Cup, Olympics, or other major sporting event"; case-by-case national-interest waivers.
  - A review every 180 days may continue, end or change the restrictions.
- USA.gov tourist visa page (April 14, 2026): "In January 2026, the U.S. Department of State announced changes to entry
  into the U.S. for some foreign nationals. As of January 1, people from 39 countries are fully or partially suspended
  from entering or receiving a visa to enter the United States." (12 + 7 + 4 + 15 + Turkmenistan = 39.)
- No later proclamation changing this list was found in the Federal Register up to 10 December 2026. (Proclamation
  11069 of 18 September 2026, "Restriction on Entry of Certain Nonimmigrant Workers", is about workers, not tourists.)

## 5. Passport validity (six-month rule)

- USA.gov, ESTA page (April 10, 2026): "Bring a passport from your country of citizenship to enter the U.S. Generally, a
  visitor's passport must be valid for six months after the date they plan to exit the U.S. But visitors from some
  countries just need a valid passport for the length of their stay. Learn which countries are exempt from the
  six-month passport rule."
- CBP Carrier Liaison Program bulletin "Countries That Extend Passport Validity for an Additional Six Months After
  Expiration" (December 18, 2025, Publication Number 5303-1225, PDF): "Visitors traveling to the U.S. are required to be
  in possession of passports that are valid for six months beyond the period of their intended stay in the U.S.
  Citizens of the countries listed below are exempt from the six-month rule and need only have a passport valid for
  their intended period of stay. This update supersedes the list found inside the 2022-2023 Carrier Information Guides,
  and any previous Carrier Liaison Program (CLP) bulletins." "For the most up to date list of six-month countries visit:
  Extend Passport Validity 9 FAM 403.9-3(b)(2)(f)".
- The list ("Six-Month Club"): Albania, Andorra, Angola, Antigua and Barbuda, Antilles, Argentina, Armenia, Aruba,
  Australia, Austria, Bahamas, Barbados, Belgium, Belize, Bermuda, Bolivia, Bosnia-Herzegovina, Brazil, Bulgaria, Burma,
  Canada, Chile, Colombia, Costa Rica, Cote d'Ivoire, Croatia, Cyprus, Czech Republic, Denmark, Dominica, Dominican
  Republic, Egypt, El Salvador, Estonia, Ethiopia, Federated States of Micronesia, Fiji, Finland, France, Gabon, Georgia,
  Germany, Greece, Grenada, Guatemala, Guinea, Guyana, Haiti, Hong Kong, Hungary, Iceland, India, Indonesia, Ireland,
  Israel, Italy, Jamaica, Japan, Kosovo, Latvia, Lebanon, Libya, Liechtenstein, Lithuania, Luxembourg, Macau, Madagascar,
  Maldives, Malaysia, Malta, Mauritania, Mauritius, Mexico, Monaco, Mongolia, Montenegro, Mozambique, Nepal,
  Netherlands, New Zealand, Nicaragua, Nigeria, North Macedonia, Norway, Pakistan, Palau, Panama, Papua New Guinea,
  Paraguay, Peru, Philippines, Poland, Portugal, Qatar, Romania, Russia, San Marino, Saudi Arabia, Serbia, Seychelles,
  Singapore, Slovakia, Slovenia, South Africa, South Korea, Spain, Sri Lanka, St. Kitts and Nevis, St. Lucia, St. Vincent
  and The Grenadines, Suriname, Sweden, Switzerland, Taiwan, Thailand, Trinidad and Tobago, Tunisia, Turkey, Tuvalu,
  Ukraine, United Arab Emirates, United Kingdom, Uruguay, Uzbekistan, Vatican City (Holy See), Venezuela, Zimbabwe.
  (Read from a three-column PDF; check a country against the PDF before quoting it.)
- The State Department's own wording (travel.state.gov) not read. (search summary of travel.state.gov VWP page: "a
  passport must be valid for at least 6 months after your planned departure from the United States, unless
  country-specific agreements provide otherwise".)

## 6. Arrival: CBP, I-94, MPC, Global Entry, biometrics

- CBP, "Know Before You Visit" (Last Modified: Sep 27, 2024): "Everyone arriving at a port of entry to the U.S. is subject
  to inspection by Customs and Border Protection officers for compliance with immigration, customs and agriculture
  regulations."
- ESTA FAQ: "A travel authorization does not guarantee admission to the United States as a Customs and Border Protection
  officer at a port of entry will have the final determination." CBP VWP page: "U.S. Customs and Border Protection
  officers determine admissibility upon travelers' arrival."
- I-94, CBP "Arrival/Departure Forms: I-94" (Last Modified: Nov 17, 2026): "Foreign visitors to the U.S. no longer need to
  complete paper Customs and Border Protection Form I-94 Arrival/Departure Record." "CBP now gathers travelers'
  arrival/departure information automatically from their electronic travel records." "Now at the land border, travelers
  will be issued I-94s electronically and will no longer receive a paper I-94 stub. CBP encourages travelers requiring
  an I-94 to use the CBP Link mobile app or the CBP I-94 website to apply for their I-94." "when leaving via air or sea,
  CBP will record the departure electronically via manifest information provided by the carrier". Leaving by land and not
  coming back before the admit-until date: "you may want to travel with evidence of your departure into Canada or
  Mexico." (The app is now "CBP Link"; the I-94 website i94.cbp.dhs.gov could not be opened.)
- I-94 fee at land borders (Federal Register 2026-20185): "$30, consisting of the $6 land border fee and the $24 HR-1
  fee" for FY 2027. (Air and sea arrivals get the I-94 automatically, per CBP above.)
- Mobile Passport Control, CBP "Mobile Passport Control (MPC)" (Last Modified: Oct 26, 2026): "Free, easy-to-use app";
  "Groups up to 12 can be processed together"; "Available at most major U.S. airports"; "Ability to declare items in
  app". "Up to 4 hours before landing ... Take a self-photo and answer a few questions in the app". "MPC does not replace
  your passport or any required travel documents, such as ESTA for Visa Waiver Program travelers." Who: "Available to
  U.S. citizens, U.S. lawful permanent residents, Canadian B1/B2 citizen visitors and returning Visa Waiver Program
  travelers with approved ESTA". So a first-time ESTA visitor cannot use it ("returning"). "MPC is currently available at
  the following 63 sites, including 37 U.S. International Airports, 15 Preclearance locations, 4 land border ports of
  entry, 4 seaports of entry and 3 departure locations". Land border pedestrians since April 20, 2026.
- Global Entry: CBP "Eligibility for Global Entry" (Last Modified: Oct 27, 2026): members must "Be a citizen or lawful
  permanent resident of the United States or be a citizen of one of the following countries": Argentina, Australia,
  Brazil, Bahrain, Colombia, Costa Rica, Croatia, Dominican Republic, El Salvador, Germany, India, Japan, Jordan, Saudi
  Arabia, Mexico, the Netherlands, Panama, Singapore, South Korea, Switzerland, Taiwan, United Arab Emirates, United
  Kingdom; it needs an application, background check and fingerprints. MPC page: Global Entry "$120 for 5-year
  membership". Not for a one-off tourist.
- Biometrics, CBP "Biometrics: Overview" (Last Modified: Sep 19, 2025): "This technology compares your live facial
  features with the photo in your travel documents to verify your identity". "When you arrive at a port of entry to enter
  or exit the United States, you approach a camera connected to the TVS facial biometric comparison technology". Airports:
  "Entry" and "Exit" facial comparison. ESTA FAQ: VWP travellers reaffirm the waiver "through the submission of
  biometric identifiers (including fingerprints and photographs) during processing upon arrival".
- CBP "Verify My Exit" (Last Modified: Oct 13, 2026): "Per legislation and DHS' biometric rule, CBP must biometrically
  verify all foreign visitors who enter and exit the United States". Optional selfie in the CBP Link app "Within 24 hours
  of departing", "at least three miles outside of the United States".

## 7. Social media

- ESTA FAQ (still on the site): DHS added in December 2016 "the following optional question ... 'Please enter
  information associated with your online presence - Provider/Platform- Social media identifier.' The question is marked
  as 'optional' ... If an applicant does not answer the question or simply does not hold a social media account, the
  ESTA application can still be submitted without a negative interpretation or inference."
- Proposal, Federal Register 2025-22461 (10 December 2025, CBP information collection, read in full): "Mandatory Social
  Media: In order to comply with the January 2025 Executive Order 14161 ... CBP is adding social media as a mandatory data
  element for an ESTA application. The data element will require ESTA applicants to provide their social media from the
  last 5 years." It also proposes "high value data fields ... when feasible": phone numbers (last five years), email
  addresses (last ten years), family members' names, dates and places of birth, "Biometrics--face, fingerprint, DNA,
  and iris". Comments closed February 9, 2026.
- Whether it is live: the ESTA site's text file holds both versions ("Social Media (Optional)" and "Please enter
  information associated with your online presence over the past five years", "Answer to Social Media is required.").
  Which one an applicant sees on 10 December 2026 was not confirmed (the form was not filled in). Not verified.
- Visa applicants (DS-160): travel.state.gov not opened. Not verified.

## 8. Customs

### 8a. Cash: more than USD 10,000

- CBP, "Money and Other Monetary Instruments" (Last Modified: Dec 08, 2026): "Federal law mandates that when entering or
  leaving the United States you must report amounts exceeding $10,000 to U.S. Customs and Border Protection (CBP)."
  "Anyone who brings, sends, or receives currency or monetary instruments totaling more than $10,000 at one time, either
  into or out of the United States, must report it." "When families or groups are involved, the $10,000 threshold applies
  to the total amount they are carrying or sending collectively, not per individual." "RECOMMENDED: You can file
  electronically on the FinCEN Form 105 Website." Not filing risks having the money "forfeited and seized" and "civil or
  criminal penalties".
- CBP, "Admission into United States" (Last Modified: Dec 08, 2026): "It is legal to transport any amount of currency or
  other monetary instruments into or out of the United States. However, if you transport ... a combined amount exceeding
  $10,000 (or its foreign equivalent) at one time ... you must file a FinCEN Form 105". "International travelers entering
  the United States must declare if they are carrying currency or monetary instruments in a combined amount over $10,000
  on their Customs Declaration Form (CBP Form 6059B)".
- Note the wording: "exceeding" / "over" USD 10,000, not "10,000 or more".

### 8b. Food and agriculture

- CBP, "Bringing Food into the U.S." (Last Modified: Dec 30, 2025): "All agriculture items must be declared and are
  subject to inspection by a CBP Agriculture Specialist". "Prohibited or restricted items may include meats, fresh fruits
  and vegetables, plants, seeds, soil and products made from animal or plant materials." Declared prohibited items "can be
  abandoned at the port of entry"; "undeclared prohibited agriculture items will be confiscated and can result in the
  issuance of a civil penalty to the traveler for failure to declare the prohibited item."
- CBP, "Admission into United States" (Dec 08, 2026): "All travelers entering the United States are Required to Declare
  meats, fruits, vegetables, plants, seeds, soil, animals, as well as plant and animal products (including soup or soup
  products)". "civil penalties may be assessed for failure to declare prohibited agricultural products and may range up
  to $1,000 per first-time offense for non-commercial quantities." "Most fruits, vegetables, and plants are prohibited for
  entry for personal use in passenger baggage". "Many fresh, dried, and some canned meats and meat byproducts are
  prohibited". "No soil or earth of any kind is allowed into the United States without a permit".
- CBP, "Prohibited and Restricted Items" (Last Modified: Mar 14, 2025): "Note: The civil penalty for failing to declare
  agricultural items at U.S. ports of entry will cost first time offenders $300. The penalty for the second violation
  goes up to $500."
- So two CBP pages give different figures: "$300" first offence and "up to $500" second (March 2025 page) and "up to
  $1,000 per first-time offense" (December 2026 page). The newer page says "up to $1,000".
- USDA APHIS, "Traveling With Food or Agricultural Products" (Last Modified: March 31, 2026): "Travelers entering the
  United States must declare all agricultural or wildlife products". "As long as you declare all the agricultural
  products you are bringing with you, you will not face any penalties—even if an inspector determines that these
  products cannot enter the country." Declare if you "visited a farm or were in contact with animals".

### 8c. Duty-free allowance for visitors

- Not found on a page read. The only "$100 gifts" line read is in CBP "Prohibited and Restricted Items" under merchandise
  from embargoed countries (Cuba, Iran): "Gifts of up to $100 (U.S.) in value." That is not the visitor allowance. The
  visitor (non-resident) exemption is on help.cbp.gov (not opened). Not verified.

### 8d. Medicines and cannabis

- CBP, "Prohibited and Restricted Items" (Mar 14, 2025), "Non-U.S. Citizens Traveling with Medication": "you should have
  with you a valid prescription or doctor's note—written in English—to bring medication to the U.S. The medication should
  be in its original container with the doctor's instructions printed on the bottle. If you don't have the original
  container, bring a copy of your prescription or a letter from your doctor ... Travel with no more than you need for
  your personal use during your stay. A rule of thumb: Bring no more than a 90-day supply of medication." Controlled
  substances also follow DEA rules.
- CBP, "CBP Reminds Travelers from Canada that Marijuana Remains Illegal in the United States" (Last Modified: Aug 23,
  2023): "marijuana is a controlled substance under United States federal law." "crossing the international border or
  arriving at a U.S. port of entry with marijuana may result in seizure, fines, and/or arrest, and may impact
  admissibility." "Although medical and recreational marijuana may be legal in some U.S. states and Canada, it remains
  illegal under United States federal law."

## 9. Health care costs

- CDC, "Travel Insurance" (Page last reviewed: May 27, 2026) is written for U.S. travellers going abroad: "If you need
  medical care in another country, you will likely need to pay out-of-pocket for any services." It is not about visitors
  to the United States.
- No official page read says that visitors pay for care in the U.S. or advises visitors to buy insurance. Not verified.

## 10. Driving

- USA.gov, "Driving in the U.S. if you are not a citizen" (LAST UPDATED April 14, 2026): "Depending on the U.S. states you
  will visit, you may need an International Driving Permit (IDP) as well as a driver's license from your country."
  "Citizens of some countries do not need an IDP to drive legally in the U.S. Check with the motor vehicle agency in your
  country or contact your country's embassy in the U.S. to find out if it is required." "Not every U.S. state requires an
  IDP. Contact the state department of motor vehicles for each state you plan to drive in". "You must get an IDP before
  your trip. The U.S. does not issue IDPs to foreign visitors." "IDPs that are issued for use in the U.S. are valid for 1
  year." "You may need both your license and an IDP to rent a car in the U.S. Check the rental company's policies".

## 11. Plugs and voltage

- No official page read. (search summary of visittheusa.com travel-trade FAQ: "adapter plugs allow you to plug your
  devices into U.S. outlets"; laptops and similar devices "usually have built-in converters".) Type A/B, 120 V, 60 Hz:
  not verified.

## 12. Sales tax and tipping

- visittheusa.com could not be opened. (search summary of visittheusa.com "Taxes": sales taxes are not included in the
  price; state sales tax "ranging from nearly 3 to 7.5 percent", plus county and city taxes; "the U.S. Government does not
  refund sales tax to international visitors".) (search summary of visittheusa.com: tipping "customary and expected";
  sit-down restaurants "18 to 20% of the total bill"; housekeeping and drivers "a few dollars".) Not verified.

## 13. National parks

Source: NPS, "Entrance Passes" (nps.gov/planyourvisit/passes.htm; Last updated: December 8, 2026), "Nonresident Fees"
FAQ (nps.gov/aboutus/nonresident-fees.htm; Last updated: December 8, 2026), "Nonresident Fees on Commercial Tours: FAQ"
(Last updated: December 8, 2026).

- America the Beautiful pass: "Annual Pass / US residents / $80.00"; "Non-Resident Annual Pass / Nonresidents /
  $250.00". "The Departments of the Interior and Agriculture created a new pricing tier for the America the Beautiful
  Annual Pass starting January 1, 2026." "All other America the Beautiful passes are for US citizens and residents only."
  The non-resident pass "covers the entrance fee and any nonresident fees for the pass holder and passengers in a private
  vehicle (up to 15 passengers)", or two motorcycles, or "where per-person rather than per-vehicle fees are charged, the
  pass holder plus three additional people (aged 16 and over)."
- Nonresident fee: "At the following national parks, nonresidents age 16 and older must pay a $100 nonresident fee (in
  addition to the regular entrance fee), unless admitted with an Annual or America the Beautiful Pass: Acadia National
  Park, Bryce Canyon National Park, Everglades National Park, Glacier National Park, Grand Canyon National Park, Grand
  Teton National Park, Rocky Mountain National Park, Sequoia & Kings Canyon National Parks, Yellowstone National Park,
  Yosemite National Park, and Zion National Park." FAQ: "This is a per-person fee." It comes from the Executive Order
  "Making America Beautiful Again by Improving Our National Parks" (Federal Register 2025-12775, July 2025). Start date:
  the FAQ gives 1 January 2026 for the pass tier; the fee itself has no separate start date on the pages read (Yosemite's
  fee page, updated January 9, 2026, already lists "For any nonresident the fee is $100 per person for anyone 16 years or
  older").
- Residency check: "To purchase an America the Beautiful Resident Annual Pass, a visitor will need to show proof of U.S.
  citizenship or residency." Digital passes: "Purchasers will show a photo ID at time of use".
- Free days: "Beginning in 2026, free entrance on these days will be for US citizens and residents only. Nonresidents will
  pay the regular entrance fee and any applicable nonresident fees."
- Tours: "Starting Jan. 1, 2027, tour participants entering parks as a part of a road-based commercial tour cannot use an
  America the Beautiful Pass to waive the per-person nonresident fee."
- Timed entry, NPS news release "National Park Service Expands Access for Summer 2026 While Maintaining Safety at
  High-Visitation Parks" (February 18, 2026): "Arches National Park will not implement a timed entry reservation system in
  2026." "Glacier National Park will not require a park-wide vehicle reservation system in 2026." "Rocky Mountain
  National Park will continue its timed entry reservation system during peak visitation months, from late May through
  mid-October." "Yosemite National Park will not require advance reservations in 2026, including during peak summer
  months and the February–March firefall period."
  - Rocky Mountain, "Timed Entry Permit System" (Last updated: May 14, 2026): "Timed Entry reservations are needed to
    enter Rocky Mountain National Park between the hours of 9 a.m. to 2 p.m. daily beginning on Friday, May 22 through
    Monday, October 12, 2026." Two kinds: "Timed Entry" and "Timed Entry+ Bear Lake Road".
  - Arches (news release February 18, 2026): reservations "continue to be required for Devils Garden Campground and
    self-guided and ranger-led Fiery Furnace hikes."
  - Glacier, "Vehicle Reservations in 2026" (June 22, 2026): "Vehicle reservations will not be required in 2026." Logan
    Pass has time-limited parking.
  - 2027: no announcement for any of the four parks was found on 10 December 2026. Re-check early 2027.

## 14. Domestic flights: REAL ID and foreign passports

- TSA, "Acceptable Identification at the TSA Checkpoint" (no date shown): "Adult passengers 18 and older must show valid
  identification". The list includes "Foreign government-issued passport" and "Canadian provincial driver's license".
  "As of May 7, 2025, state-issued driver's licenses and IDs that are not REAL ID compliant are no longer accepted".
  "Starting February 1, 2026, if you are unable to provide the required acceptable form of ID at a TSA checkpoint, you
  will have the option to pay a $45 fee to use TSA ConfirmID."
- TSA, "REAL ID": "A passport is an acceptable form of identification and may be used in lieu of a REAL ID Drivers
  License or ID to board domestic flights". So a visitor flies domestically on their own passport; REAL ID does not
  concern them.

## 15. Hurricane season

- NOAA National Hurricane Center, "Tropical Cyclone Climatology" (no date shown): "The Atlantic hurricane season runs from
  June 1 to November 30." "The eastern Pacific hurricane season runs from May 15 to November 30." Average Atlantic
  season (1991-2020): "14 named storms, 7 hurricanes, and 3 major hurricanes".

## 16. Emergency number 911

- 911.gov could not be opened (HTTP 403). No official page read for "call 911". Not verified (common knowledge, but not
  read on an official page in this session).

## Not verified

- travel.state.gov (blocked): VWP page wording, the 72-hour line, the six-month wording, the B-2 visa page, DS-160 and
  interview steps, the MRV fee (USD 185 per search summary), the appointment wait time tool.
- Interview waiver changes of 2025 (search summary of travel.state.gov "Interview Waiver Update September 18, 2025":
  from 1 October 2025, renewals within 12 months only; under 14 and over 79 no longer exempt).
- Interview in country of nationality or residence (search summary of travel.state.gov notice and the U.S. Embassy in
  Russia repost dated 6 September 2025).
- Visa integrity fee: amount (a commenter in a DHS rule says USD 250) and whether it is collected; USCIS said in July
  2025 it "will be implemented in a future publication"; no implementing notice found.
- Whether ESTA's social media question is mandatory now (proposed December 2025; the site text holds both versions).
- Whether the USD 750 expedited B-1/B-2 appointment fee continues after 31 December 2026.
- Visitor duty-free allowance (USD 100 in gifts is a common figure; the only USD 100 gifts line read is for embargoed
  countries).
- Health costs for visitors and official insurance advice for visitors.
- Plugs Type A/B, 120 V, 60 Hz (no official page read).
- Sales tax and tipping (search summaries of visittheusa.com: tax added at the register, roughly 3 to 7.5 percent state
  tax plus local tax, no refund to visitors; restaurants 18 to 20 percent).
- 911 (911.gov blocked).
- Explicit statement that Canadians and Bermudians need no visa for tourism (implied by CBP's document lists and the ESTA
  FAQ for Canadians; travel.state.gov not read).
- 2027 timed-entry plans for Rocky Mountain, Arches, Glacier and Yosemite (not announced on pages read).

## Sources

- https://www.dhs.gov/visa-waiver-program (Last Updated 10/28/2026)
- https://www.cbp.gov/travel/international-visitors/visa-waiver-program (Last Modified Nov 12, 2024)
- https://www.cbp.gov/travel/international-visitors/esta (Last Modified Dec 01, 2026)
- https://www.cbp.gov/travel/international-visitors/esta/frequently-asked-questions-about-visa-waiver-program-vwp-and-electronic-system-travel (Last Modified Nov 23, 2026)
- https://www.cbp.gov/travel/international-visitors/visa-waiver-program/visa-waiver-program-improvement-and-terrorist-travel-prevention-act-faq (Last Modified Nov 19, 2026)
- https://esta.cbp.dhs.gov/ and https://esta.cbp.dhs.gov/faq (no date)
- https://esta.cbp.dhs.gov/assets/i18n/en.json (the ESTA site's page and FAQ text)
- https://www.cbp.gov/travel/international-visitors/i-94 (Last Modified Nov 17, 2026)
- https://www.cbp.gov/travel/us-citizens/mobile-passport-control (Last Modified Oct 26, 2026)
- https://www.cbp.gov/travel/trusted-traveler-programs/global-entry/eligibility (Last Modified Oct 27, 2026)
- https://www.cbp.gov/travel/biometrics and /travel/biometrics/overview (Oct 13, 2026; Sep 19, 2025)
- https://www.cbp.gov/travel/biometrics/verify-my-exit
- https://www.cbp.gov/travel/international-visitors/know-before-you-visit (Sep 27, 2024)
- https://www.cbp.gov/travel/international-visitors/applying-admission-united-states (Dec 08, 2026)
- https://www.cbp.gov/travel/international-visitors/money-monetary-instruments (Dec 08, 2026)
- https://www.cbp.gov/travel/international-visitors/agricultural-items (Dec 30, 2025)
- https://www.cbp.gov/travel/us-citizens/know-before-you-go/prohibited-and-restricted-items (Mar 14, 2025)
- https://www.cbp.gov/travel/clearing-cbp/cbp-reminds-travelers-canada-marijuana-remains-illegal-united-states (Aug 23, 2023)
- https://www.cbp.gov/travel/us-citizens/western-hemisphere-travel-initiative (Nov 17, 2026)
- https://www.cbp.gov/sites/default/files/2025-12/Six-Month%20Passport%20Validity%20Update%2020251218.pdf (December 18, 2025)
- https://www.aphis.usda.gov/aphis/resources/travelers-int (March 31, 2026)
- https://www.usa.gov/visa-waiver-esta (April 10, 2026)
- https://www.usa.gov/tourist-visa (April 14, 2026)
- https://www.usa.gov/from-canada-mexico-caribbean (April 20, 2026)
- https://www.usa.gov/non-citizen-driving (April 14, 2026)
- https://www.tsa.gov/travel/security-screening/identification
- https://www.tsa.gov/real-id
- https://www.nps.gov/planyourvisit/passes.htm (December 8, 2026)
- https://www.nps.gov/aboutus/nonresident-fees.htm (December 8, 2026)
- https://www.nps.gov/aboutus/commercial-tours-and-nonresident-fees.htm (December 8, 2026)
- https://www.nps.gov/yose/planyourvisit/fees.htm (January 9, 2026)
- https://www.nps.gov/yose/planyourvisit/reservations.htm (February 18, 2026)
- https://www.nps.gov/romo/planyourvisit/timed-entry-permit-system.htm (May 14, 2026)
- https://www.nps.gov/glac/planyourvisit/vehicle-reservations.htm (June 22, 2026)
- https://www.nps.gov/arch/learn/news/news02182026.htm (February 18, 2026)
- https://www.nps.gov/orgs/1207/national-park-service-expands-access-for-summer-2026-while-maintaining-safety-at-high-visitation-parks.htm (February 18, 2026)
- https://www.nhc.noaa.gov/climo/
- https://wwwnc.cdc.gov/travel/page/insurance (May 27, 2026)
- Federal Register (via federalregister.gov API; full texts on govinfo.gov):
  - Proclamation 10949, 90 FR 24497 (2025-10669): https://www.govinfo.gov/content/pkg/FR-2025-06-10/html/2025-10669.htm
  - Proclamation 10998, 90 FR 59717 (2025-23570): https://www.govinfo.gov/content/pkg/FR-2025-12-19/html/2025-23570.htm
  - CBP ESTA/I-94 information collection, 90 FR 57208 (2025-22461): https://www.govinfo.gov/content/pkg/FR-2025-12-10/html/2025-22461.htm
  - DHS HR-1 fees FY 2027, 91 FR 62534 (2026-20185): https://www.govinfo.gov/content/pkg/FR-2026-10-01/html/2026-20185.htm
  - USCIS HR-1 fees, 2025-13738: https://www.govinfo.gov/content/pkg/FR-2025-07-22/html/2025-13738.htm
  - ESTA validity notices rule, 91 FR 79893 (2026-24768), abstract only
  - Hungary ESTA validity, 2025-18031, abstract only
  - State Department expedited B1/B2 appointment fee, 91 FR 34768 (2026-11513), abstract only
  - State Department visa bond program, 91 FR 48757 (2026-15726) and pilot 90 FR 37378 (2025-14826), abstracts only
- Not opened: https://travel.state.gov/ (all pages), https://uk.usembassy.gov/visas/, https://www.state.gov/,
  https://i94.cbp.dhs.gov/, https://www.visittheusa.com/, https://www.911.gov/, help.cbp.gov
