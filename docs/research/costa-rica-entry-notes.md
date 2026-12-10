# Costa Rica entry and visitor rules: official sources

Read 10 December 2026.

How these were read: the immigration service's own site (migracion.go.cr) and the Ministry of Foreign Affairs
(rree.go.cr) could NOT be read: both sit behind a Cloudflare bot check (migracion.go.cr: "Performing security
verification"; rree.go.cr: "Sorry, you have been blocked"), in plain curl (HTTP 411 and 403) and in headless Chromium
(Playwright). No attempt was made to get past the bot check. The visa rules below are therefore read from the legal
text itself: the Dirección General de Migración y Extranjería's "Directrices Generales de Visas de Ingreso y
Permanencia para No Residentes" as published in the official legal database SCIJ / SINALEVI of the Procuraduría General
de la República (pgrweb.go.cr, which now redirects to sinalevi.go.cr), loaded in headless Chromium; the database's
"Normativa que la afectó" tab was followed from the 2023 text to the one in force (AJ-484-11-2025, marked "-Usted está
en la última versión de la norma-"). The Costa Rica Tourism Board (ICT) site visitcostarica.com loaded in plain curl and
in Chromium (its pages show no date). The Ministry of Health (ministeriodesalud.go.cr) refuses plain curl (403) but
loaded in Chromium; its yellow fever list is a PDF (a signed ministerial resolution) fetched through the same browser
session and read with pdftotext. The customs service's AduanaFácil site (aduanafacil.hacienda.go.cr, Servicio Nacional
de Aduanas, Ministerio de Hacienda) loaded in Chromium; its FAQ answers were read from the collapsed sections of the
HTML. Guanacaste Aeropuerto (LIR, guanacasteairport.com) loaded in Chromium; its answers sit in accordions that were
opened one by one. SINAC's online ticket system (serviciosenlinea.sinac.go.cr) loaded; its FAQ was read from the HTML
modal. GOV.UK was read through its content API (JSON), travel.gc.ca with plain curl.

The sandbox could NOT open: migracion.go.cr and rree.go.cr (Cloudflare bot check, see above); www.sinac.go.cr (HTTP 502,
the homepage and the Manuel Antonio page); sfe.go.cr (the plant health service, HTTP 502); fly2sanjose.com (proxy tunnel
failure); sjoairport.com's passenger journey page (HTTP 403; its home and departures board loaded but say nothing on
tax or entry); travel.state.gov (HTTP 403, so no US State Department page was read); hacienda.go.cr's own pages beyond
the home page were not searched. SINAC's park availability calendar needs a reCAPTCHA ("Debe marcar el campo 'No soy
un robot'") and was not read. No page from COSEVI (csv.go.cr: its FAQ says nothing on foreign licences), MOPT, the 9-1-1
system beyond its home page, the Central Bank (BCCR, home page only) or the IMN's current season wording (its site
loaded, but its news and seasonal outlooks shown stop in 2024) was found to answer the questions. The traffic law
(Ley 9078) and the immigration law (Ley 8764) were not found in SINALEVI (their record numbers were not known; two
guesses opened unrelated norms).

Dates: SINALEVI shows each norm's number and date ("Resolución: 484 - Fecha: 17/11/2025") and its publication in La
Gaceta; the Ministry of Health resolution carries its signing date; GOV.UK gives "public_updated_at"; travel.gc.ca
"Last updated". The ICT, LIR, SINAC and AduanaFácil pages show no date; that is said.

Money: amounts as the pages write them (US$, USD, $).

Secondary sources (UK FCDO, Global Affairs Canada) are labelled "SECONDARY". They are another government's reading of
Costa Rica's rules, not Costa Rica's own.

## 1. Visa groups and days granted (Migración's directives, in force since 17 November 2025)

Source: Dirección General de Migración y Extranjería, "Directrices generales de visas de ingreso y permanencia para no
residentes", AJ-484-11-2025 (SINALEVI: "Resolución: 484 - Fecha: 17/11/2025", "Versión de la Norma: 1 de 1"; the older
text says it was "publicada en el Alcance Digital N° 148 a La Gaceta N° 216 del 17 de noviembre del 2025"). "RIGE: A
partir de su publicación en el Diario Oficial La Gaceta."

### 1a. The four groups

- Quoting article 7 of the visa regulation (Decreto 36626-G): first group "podrán ingresar sin necesidad de requerir
  visa. El plazo máximo de permanencia legal ... será el que determine el funcionario de la Dirección General competente
  para realizar el control de entrada al país, que en ningún caso podrá ser mayor de ciento ochenta días naturales
  contados a partir de su ingreso". Second group: "no requerirán visa", stay "en ningún caso podrá ser mayor de treinta
  días". Third group: "requerirán visa consular". Fourth group: "requerirán visa restringida, la cual se entenderá como
  aquella que obligatoriamente deba ser autorizada por la Comisión de Visas Restringidas".
- "PRIMER GRUPO: . INGRESO SIN VISA. . PERMANENCIA MÁXIMA: HASTA 180 DÍAS NATURALES NO PRORROGABLES. (Únicamente se
  prorrogará a quienes se le otorguen menos de 90 días y hasta por un máximo de 90 días). . VIGENCIA MÍNIMA DE PASAPORTE:
  HASTA UN DÍA (el plazo de permanencia otorgado por el oficial de control migratorio, no será mayor al de la vigencia
  del pasaporte)."
- First group, as listed: Alemania, Andorra, Argentina*, Australia*, Austria, Bahamas, Barbados, Bélgica, Brasil,
  Bulgaria, Canadá, Croacia, Chile, Chipre, Dinamarca*, Emiratos Árabes Unidos, Eslovaquia, Eslovenia, España, Estado de
  Catar, Estados Unidos de América*, Estonia, Finlandia, Francia*, Hungría, Irlanda, Islandia, Israel, Italia, Japón,
  Letonia, Liechtenstein, Lituania, Luxemburgo, Malta, México, Montenegro, Noruega*, Nueva Zelanda*, Países Bajos
  (Holanda)*, Panamá, Paraguay, Polonia, Portugal, Principado de Mónaco, San Marino, Perú, Puerto Rico, Serbia,
  Sudáfrica, Reino Unido de Gran Bretaña** e Irlanda del Norte, República Checa, República de Corea (Corea del Sur),
  República Helénica (Grecia), Rumania, Santa Sede Vaticano, Singapur, Suecia, Suiza, Trinidad y Tobago, Ucrania,
  Uruguay. "*Sus dependencias reciben igual tratamiento." "**Incluye Inglaterra, Gales y Escocia."
- "SEGUNDO GRUPO: . INGRESO SIN VISA . PERMANENCIA MÁXIMA: HASTA LOS TREINTA DÍAS NATURALES (prorrogables hasta un total
  de noventa días naturales, conforme a la legislación aplicable) . VIGENCIA MÍNIMA DE PASAPORTE: 90 DÍAS NATURALES".
  Listed: Antigua y Barbuda, Belice, Bolivia, Dominica, El Salvador*, Estado de Brunei, Federación de Rusia*, Filipinas,
  Fiyi, Granada, Guatemala, Guyana, Honduras*, Islas Marianas del Norte, Islas Marshall, Islas Salomón, Kiribati,
  Malasia, Maldivas, Mauricio, Micronesia, Nauru, Palaos, Reino de Tonga, Samoa, San Cristóbal y Nieves, San Vicente y
  las Granadinas, Santa Lucía, Santo Tomé y Príncipe, Seychelles, Surinam, Taiwán (región), Tuvalu, Turquía, Vanuatu.
- "TERCER GRUPO: GRUPO INGRESO CON VISA CONSULAR . VIGENCIA DE LA VISA: UN ÚNICO INGRESO. . PLAZO PARA ESTAMPAR LA VISA
  EN EL PASAPORTE: TRES MESES UNA VEZ AUTORIZADA. . PLAZO PARA INGRESAR A COSTA RICA: UNA VEZ ESTAMPADA EN EL PASAPORTE,
  LA VISA DEBERÁ SER UTILIZADA EN UN PLAZO MÁXIMO DE SESENTA DÍAS HÁBILES. . VIGENCIA MÍNIMA DE PASAPORTE: 180 DÍAS
  NATURALES. . PERMANENCIA MÁXIMA: HASTA 30 DÍAS NATURALES, PRORROGABLES HASTA LOS NOVENTA DÍAS NATURALES." Among those
  listed: India, Indonesia, Tailandia, Vietnam, República Popular China*, Colombia*, Ecuador, Egipto, Marruecos, Nepal,
  República Dominicana, Venezuela*, Nicaragua*, Arabia Saudí, Kuwait, Omán, Jordania, Líbano, Camboya, Mongolia, Kenia,
  Ghana, Nigeria, Albania, Armenia, Georgia, Bielorrusia, Bosnia y Herzegovina, Kosovo, Moldova, Macedonia del Norte (the
  full list is in the norm).
- "CUARTO GRUPO: GRUPO INGRESO CON VISA RESTRINGIDA" (same validity and stay as the third group, "VIGENCIA OBLIGATORIA DE
  PASAPORTE: 180 DIAS NATURALES"): Afganistán, Azerbaiyán, Bangladés, Cuba, Eritrea, Etiopía, Haití, Kazajistán,
  Kirguistán, Irán, Irak, Jamaica, Mauritania, Myanmar (Birmania), Pakistán, Palestina, República Árabe Siria, República
  Popular Democrática de Corea, Somalia, Sri Lanka, Tayikistán, Turkmenistán, Uzbekistán.
- "Los nacionales de países no señalados en los grupos anteriores, se encuentran incluidos en el grupo de ingreso con
  visa restringida."

### 1b. Country-specific rules (TERCERO)

- El Salvador: entry "con su pasaporte vigente hasta el día de la fecha de su vencimiento".
- Russia: "la permanencia de los nacionales de la Federación de Rusia será hasta de 90 días naturales".
- Nicaragua: passport validity "90 días naturales", stay "máximo de hasta de 90 días naturales" (transit visas for
  workers set out in detail).
- Hong Kong and Macao: holders of valid British or Portuguese passports get first-group treatment, "su permanencia será
  hasta por ciento ochenta días"; otherwise "sí requerirán visa consular".
- China: holders of Beijing- or Shanghai-issued passports may enter under the "Protocolo Temporal para la promoción de
  Turismo de China", stay "corresponderá al del tour adquirido y no excederá de treinta días".
- Colombia: "La vigencia mínima que deberá tener el pasaporte para personas colombianas será de 90 días naturales y
  plazo de permanencia legal para las personas colombianas será hasta de 90 días naturales."
- Venezuela: "deberán solicitar la visa consular por razones de turismo ante un tercer consulado de Costa Rica".
- Honduras (second group): must show "el certificado de antecedentes policiales, sin apostillar", from age 18.

### 1c. Airport transit visa (CUARTO)

- Nationals of the fourth group and of "Angola, Benín, Burkina Faso, Cabo Verde, Camerún, Gambia, Georgia, Ghana,
  Guinea, Guinea-Bisáu (Guinea Bissau), Guinea Ecuatorial, India, Kenia, Mali, Marruecos, Mozambique, Nicaragua, Nigeria,
  República del Congo, Senegal, Togo, Yibuti, Yemen y Venezuela" changing planes "deberá presentar obligatoriamente los
  requisitos" of the airport transit visa, unless an exception in QUINTO applies ("Aplican las excepciones del siguiente
  apartado para prescindir de la visa de tránsito").

### 1d. Entering without the visa on a US, Canadian, UK, EU or Schengen document (QUINTO)

The exceptions apply to third- and fourth-group nationals "cuyo pasaporte cuente con la vigencia mínima establecida por
nacionalidad":

- US and Canada: "visas o residencias que permitan múltiples ingresos en cualquier categoría, inclusive la categoría de
  persona refugiada y/o asilo y la visa tipo D y C1/D exclusivamente, con una vigencia mínima de 1 día natural en Estados
  Unidos de América y Canadá podrán prescindir de visa para ingresar a Costa Rica." "el plazo e permanencia otorgado por
  el oficial de control migratorio, no será mayor al de la vigencia de la visa o residencia presentada como excepción."
  "Las visas de los Estados Unidos de América tipo C1, C2 y C3, corresponden a visas de tránsito y no serán aceptadas."
- UK, Iceland, Norway, Switzerland and EU: "una residencia en cualquier categoría que permita múltiples ingresos o con
  una vigencia mínima de 90 días naturales, -excluida la categoría de persona refugiada y/o asilo- en Escocia, Gales,
  Inglaterra, Irlanda del Norte, Islandia, Noruega, Suiza y los países de la Unión Europea". This exception names a
  RESIDENCE, not a visa: no UK visitor visa is listed.
- Schengen: "una visa del Espacio Schengen categoría 'C' exclusivamente de entradas múltiples y válida hasta por 90 días
  o de la categoría 'D' también exclusivamente de entradas múltiples", with "vigencia mínima de la visa ... 01 día
  natural"; stay "no será mayor al de la vigencia de la visa". "En ningún caso se aceptarán visas en las categorías 'C'
  y 'D' cuya fecha de entrada en vigencia sea posterior a la que se pretende ingresar a Costa Rica."
- Documents must carry ICAO security features: "No se aceptarán: sellos, documentos escritos a mano, hojas, documentos
  que indican residencias en trámite, prórrogas de residencias, residencias estampadas en el pasaporte, residencias
  indefinidas o documentos con alteraciones." They must be in Spanish or English or translated into one of them.

### 1e. Tourists may not work

- "subcategoría Turismo, podrán realizar únicamente actividades de descanso, esparcimiento, recreación o cualquiera otra
  con fines de ocio, negocios o profesionales, siempre y cuando no sean actividades que impliquen remuneración o lucro
  dentro del territorio nacional".

### 1f. The 2023 change from 90 to 180 days

- The March 2023 directives (DG-55-03-2023, SINALEVI "Directriz: 55 - Fecha: 28/03/2023") gave the first group "HASTA
  90 DÍAS NATURALES NO PRORROGABLES". They were repealed by DG-30-10-2023-AJ, "publicada en el Alcance Digital N° 195 a
  La Gaceta N° 184 de 6 de octubre del 2023", whose first group reads "HASTA 180 DÍAS NATURALES NO PRORROGABLES". That
  in turn was repealed by AJ-484-11-2025 (17 November 2025), which keeps 180 days.

### 1g. ICT's and the airport's summaries (no date shown)

- ICT, "Entry requirements" (visitcostarica.com): "Countries in the first group: up to 180 calendar days,
  non-extendable / Countries in the second group: up to 30 calendar days / Countries in the third group: up to 30
  calendar days, extendable / Countries in the fourth group: up to 30 calendar days, extendable". "The maximum legal stay
  for foreign nationals will be determined by the immigration agent upon their entry into the country." "The immigration
  official may indicate in your passport that your permitted stay will be for a different amount of time."
- ICT, FAQs: "Citizens of the USA, Canada and most European countries enjoy this privilege." (The same FAQ page also
  says the digital nomad programme "extends a 90-day tourist visa to a full year", which does not match the 180 days of
  the directives.)
- LIR, "Requisitos migratorios de ingreso": "Primer y segundo grupo: no requieren visa para ingresar a Costa Rica /
  Tercer grupo: nacionalidades que requieren visa consular. / Cuarto grupo: países cuyos nacionales requerirán visa
  restringida". Its country list link points to the SCIJ legal database.
- SECONDARY, GOV.UK (updated 19 May 2026): "You can visit Costa Rica without a visa for up to 180 days under a tourist
  visa waiver. The exact period is at the discretion of the immigration officer on arrival." "If you overstay, the
  immigration authorities can fine you 100 US dollars for each month and refuse future applications to enter Costa
  Rica."
- SECONDARY, travel.gc.ca (Last updated 16 November 2026): "Tourist visa: not required for stays up to 180 days".
  "You may face deportation if you overstay the authorized 180-day period. Persons deported from Costa Rica will not be
  allowed to re-enter the country for 5 to 10 years."

## 2. Passport validity

- Directives AJ-484-11-2025: first group "VIGENCIA MÍNIMA DE PASAPORTE: HASTA UN DÍA"; second group "90 DÍAS
  NATURALES"; third group "180 DÍAS NATURALES"; fourth group "VIGENCIA OBLIGATORIA DE PASAPORTE: 180 DIAS NATURALES".
  Passport must be "válido, vigente y en buen estado. Únicamente serán aceptados los pasaportes o documentos de viaje de
  lectura mecánica o biométrica, de acuerdo con los lineamientos establecidos por la Organización de Aviación Civil
  Internacional (OACI)".
- LIR (no date): "Primer grupo: hasta 1 día / Segundo grupo: 3 meses / Tercer y cuarto grupo: 6 meses".
- SECONDARY, GOV.UK: "Your passport must have an 'expiry date' at least 1 day after the day you plan to leave Costa
  Rica." SECONDARY, travel.gc.ca: "Your passport must be valid for the duration of your stay."

## 3. Onward ticket, funds, address

- Directives AJ-484-11-2025, entry requirements: "3) Comprobación de solvencia económica, con un mínimo de USD$ 100.00
  (cien dólares americanos) por mes o fracción de mes de permanencia legal en el país. 4) Tiquete, boleto o pasaje de
  regreso al país de origen o de continuación de viaje, o bien el plan de navegación en el que conste el puerto de
  destino. 5) No tener impedimento de ingreso al territorio nacional."
- ICT, "Entry requirements": "Proof of economic means, with a minimum of US$100.00 (one hundred US dollars) per month or
  partial month of legal stay in the country." "In order to enter Costa Rica, you will need a ticket for a return
  flight, which the immigration official will ask to see when you arrive." "By law, a return or onward travel ticket may
  be on one of the following means of approved commercial transportation: A pre-purchased bus ticket out of the country.
  A pre-purchased flight out of the country. Proof of passage on a cruise ship." "It is recommended that you make a
  photocopy of your passport with the entry stamp, which you should carry with you at all times during your stay."
- LIR: "Todo visitante debe cumplir con los siguientes requisitos: Tiquete de continuidad de viaje o retorno al país de
  procedencia. Pasaporte en buen estado y con vigencia según grupo de nacionalidad. Dirección de hospedaje."

## 4. Health entry rules: yellow fever (and no health form)

### 4a. The Ministry of Health

- Resolution DM-RC-2214-2024 (Ministerio de Salud, "San José, veintisiete de setiembre del año dos mil veinticuatro",
  digitally signed 2024.09.29), PDF linked from the Ministry's yellow fever pages. It recalls Decreto 39997-S-G-SP-RE
  (3 November 2016), which "declaró obligatoria la vacunación contra la fiebre amarilla al menos 10 días antes del
  ingreso al país, para toda persona que provenga de países donde existe transmisión de fiebre amarilla."
- Its list, "Lista de países donde existe transmisión activa de fiebre amarilla", every one "Todo el país":
  Africa: Angola, Benín, Burkina Faso, Burundi, Camerún, República de África Central, Chad, República del Congo,
  República Democrática del Congo, Costa de Marfil, Guinea Ecuatorial, Etiopía, Gabón, Gambia, Gana, Guinea, Guinea
  Bissau, Kenia, Liberia, Mali, Mauritania, Níger, Nigeria, Senegal, Sierra Leona, República de Sur Sudán, Ruanda,
  Sudán, Sudán del Sur, Tanzania, Togo, Uganda, Zambia. Americas: Bolivia, Brasil, Colombia, Ecuador, Guyana, Guayana
  Francesa, Paraguay, Perú, Surinam, Venezuela, Trinidad y Tobago. "Transitorio: ... entrará en vigencia tres meses
  después de su publicación."
- Ministry page "Zonas Geográficas en Riesgo de Transmisión de Fiebre Amarilla" (no date): "para los extranjeros que
  ingresen a Costa Rica que hayan estado en los últimos seis días en esas zonas de riesgo, también deben presentar el
  Certificado ya mencionado al ingresar a territorio nacional." Residents and nationals visiting those zones are
  vaccinated "10 días antes de salir del país".

### 4b. Other official pages give shorter, different lists

- ICT, "Travel and safety tips" (no date): "As of July 20, 2018, Costa Rican authorities require all travelers from the
  following countries to have a certificate of vaccination against yellow fever" (the same 33 African and 11 American
  countries as the Ministry's list). "The vaccine must be administered at least 10 days before the start date of your
  trip." Non-resident foreigners with a contraindication "must present, prior to entering national territory, a medical
  certificate endorsed by the national health authority of their country of origin. If not in Spanish, please present a
  translation". "Costa Rican government policy does not distinguish between regions in the countries concerned and
  applies to the entire country, regardless of advice appearing on different websites".
- ICT, FAQs (no date): a shorter, older list of 19 countries ("Angola, Benin, Burkina Faso, Cameroon, Democratic Republic
  of the Congo, Gabon, The Gambia, Guinea, Liberia, Nigeria, Sierra Leone, Sudan, Bolivia, Venezuela, Brazil, Peru,
  Colombia, Ecuador and the Republic of Guyana").
- ICT, "Entry requirements" (no date): "As of August 31, 2026, Costa Rican citizens and residents traveling to countries
  or regions considered at risk for yellow fever transmission must: Receive the yellow fever vaccine at least 10 days
  before travel. Hold a valid International Certificate of Yellow Fever Vaccination." "This requirement applies
  specifically to Costa Rican citizens and residents departing from Costa Rica to at-risk destinations. International
  visitors traveling to Costa Rica should verify applicable health requirements based on their country of origin,
  recent travel history, and transit stops."
- LIR, "Vacunas" (no date): a third list: "África: Angola, Benín, Burkina Faso, Camerún, República Democrática del
  Congo, Gabón, Gambia, Guinea, Liberia, Nigeria, Sierra Leona, Sudán. Suramérica: Bolivia, Brasil, Colombia, Ecuador,
  Perú, Venezuela. Con excepción del archipiélago de San Andrés, Providencia y Santa Catalina / Caribe: Guyana Francesa."
- Take the Ministry's resolution as the rule; the ICT FAQ and LIR lists are out of date or shorter.

### 4c. No health or entry form found

- ICT "Entry requirements" says only: "During your visit in Costa Rica, you are required to comply with the health
  protocols put in place by private companies when participating in any tourism activities in the country." No page read
  mentions a health pass, a digital entry form or insurance as an entry requirement (Migración's own site could not be
  opened, see "Not verified").
- Customs: "El viajero que pretenda ingresar al país solo con su equipaje no tiene necesidad de presentar una
  declaración de viajero" (section 6).

## 5. Exit (departure) tax

- LIR, "Impuesto a la salida" (no date): "El monto es $29 USD por persona. Verifica si está incluido en el precio de tu
  boleto." "La mayoría de las aerolíneas ya tiene incluido este monto en la tarifa del boleto. Si no es así, debes pagar
  los $29 USD por persona." "Puedes pagarlo directamente en el Banco de Costa Rica ubicado en el lobby del aeropuerto
  antes de realizar el check-in."
- ICT, tips (no date): "The departure tax should be included in most of the airline tickets. For those flights where it
  is duly stipulated that they do not include the departure tax, you must pay $29 per person, either in dollars or
  colones (local currency), or by credit or debit card." ICT FAQ: "Departure tax is US$29.00, which can be paid in U.S.
  dollars, colones or with a credit card."
- Land exit: the visa directives, on Nicaraguan transit visas, mention "pagos de impuestos de salida terrestre" charged
  "a partir de un tránsito de 12 horas" (no amount given).
- SECONDARY, GOV.UK: "you may need to pay a departure tax of 29 US dollars. Most airlines include this in ticket prices."

## 6. Customs

Source: Servicio Nacional de Aduanas, AduanaFácil "Centro de ayuda al usuario", section "Viajando con Equipaje" (no
date shown; page footer "© 2026").

- What baggage is (Ley General de Aduanas, article 114 and the list in article 365, "siempre y cuando se presenten en
  cantidades no comerciales"): clothes, personal items, medicines "en cantidades acordes con las circunstancias y
  necesidades del viajero", sports gear, one camera and other portable devices, "Una computadora personal", and
  "Quinientos gramos de tabaco elaborado, cinco litros de vino, aguardiente o licor, por cada viajero mayor de edad y
  hasta dos kilogramos de golosinas."
- Goods that are not baggage, the "bonificación": "beneficio de exoneración de tributos sobre mercancías que traiga
  consigo el viajero que no constituyen equipaje, no consideradas de carácter comercial y cuyo valor en aduana se
  encuentra entre $1 y $500." It is "un sello aplicado en las últimas páginas del pasaporte". Conditions: "a. Que ha
  permanecido un mínimo de setenta y dos horas fuera del país. b. Que han transcurrido seis meses de haber disfrutado del
  beneficio por última vez", goods declared, not commercial, not prohibited.
- Declaration: "El viajero deberá declarar todas aquellas mercancías distintas al equipaje ... Además, se deben declarar
  las mercancías restringidas, precursores, muestras sin carácter comercial, dinero en efectivo equivalente a $10.000 (o
  más), títulos valores con un valor igual o superior a los $50.000." Undeclared items "serán retenidos por la autoridad
  aduanera". "El viajero que pretenda ingresar al país solo con su equipaje no tiene necesidad de presentar una
  declaración de viajero". Failing to declare non-baggage goods "implica una multa de $100."
- LIR, "Aduanas" (no date): "Declaración de bienes, artículos o efectivo con valor igual o superior a USD $10.000 en
  efectivo o su equivalente en otra moneda. Consecuencia: Decomiso de pertenencias no declaradas según artículo #35 de la
  ley 8204." Prohibited or restricted: "Drogas, armas, municiones, explosivos. Plantas, semillas, alimentos frescos o
  productos agrícolas sin certificado fitosanitario. Productos químicos, pesticidas, cosméticos o suplementos sin permiso
  del Ministerio de Salud".
- SECONDARY, GOV.UK (19 May 2026, "Updated information on customs rules"): "Declare cash, travellers cheques or goods if
  the value is 10,000 US dollars or more." "If you try to remove wildlife from the country, including seashells, you
  could be fined."
- Pets, ICT FAQ (no date): "Dogs and cats entering Costa Rica must have a health certificate issued by a licensed
  veterinarian, endorsed by a veterinarian service. The examination for the certificate must be conducted within the
  two weeks prior to traveling to Costa Rica. The required vaccinations are: distemper, hepatitis, leptospirosis,
  parvovirus and rabies (for animals 4 months or older)." (SENASA's own pages were not found; SFE did not load.)

## 7. Minors

- LIR, "Menores de edad" (no date): "Permiso de salida: Es obligatorio para los menores costarricenses y residentes
  legales".
- SECONDARY, travel.gc.ca (16 November 2026): "The Canadian passport of a dual citizen child must have a Costa Rican
  departure approval delivered by the immigration authorities. ... The approval must be requested jointly by both
  parents, prior to departure". "Minors with dual citizenship who are travelling unaccompanied must also have legally
  certified written consent from both parents."
- Directives: Chinese minors' visa requests go "exclusivamente por la Comisión de Visas Restringidas".

## 8. National parks (SINAC)

Source: SINAC online booking system (serviciosenlinea.sinac.go.cr, "SICORE - Versión 2.7.5.1"), "Preguntas
Frecuentes" (no date).

- Parks sold online: "PN Volcán Poás, PN Manuel Antonio, PN Volcán Irazú: sector cráter y sector Prusia, PN Braulio
  Carrillo: sector Volcán Barva, PN Tapantí Macizo de la Muerte, PN Tortuguero, PN Isla San Lucas, PN Chirripó, PN Volcán
  Tenorio, PN Rincón de la Vieja, PN Carara". (The availability drop-down also lists PN Los Quetzales.)
- Timed entry: "¿Debo llegar a la hora seleccionada en mi compra? Sí, las franjas de horarios son para mejorar el flujo
  de visitantes".
- No refunds: "Compré entradas, pero no podré ir ... ¿Puedo recuperar el dinero? No." Bad weather: "No, las condiciones
  ambientales son inestables en Costa Rica". Tickets are personal: "la entrada es personal".
- Manuel Antonio: "por motivos de seguridad y control actualmente, solo podrá realizar una transacción por usuario por
  día"; "PN Manuel Antonio: son 6 entradas, una sola transacción por día." Chirripó 4, other parks 10 per transaction.
- Parks not in the system: tickets "en las boleterías directamente en las áreas pagando con tarjeta de crédito o
  débito"; Corcovado and Isla del Caño by bank transfer after a reservation by email; Santa Rosa through its own system.
- "Las mascotas no pueden ingresar a las Áreas Silvestres Protegidas." Prepared food allowed, no gas stoves, grills or
  fires; "Toda la basura que se produzca, deberá ser llevada fuera del área protegida".
- Free days: "los días 24 de agosto ... la admisión para todas las personas visitantes es gratuita"; third Wednesdays
  free "solamente para residentes y nacionales".
- ICT, national parks page (no date): "We recommend you check this website to verify which of the national parks have
  available the online ticket purchase system available."
- SECONDARY, GOV.UK: "There are fines for unauthorised entry into restricted conservation areas."

## 9. Driving on a foreign licence

- ICT, FAQs (no date): "Do I need an international driver's license to drive in Costa Rica? No, with a legal driver's
  license you can drive for three months in Costa Rica."
- SECONDARY, GOV.UK (19 May 2026): "You can use a UK photocard driving licence to drive in Costa Rica for up to 180
  days, depending on the length of stay you have been granted as a Tourist." Also: "Private cars are only allowed to
  enter the capital of San José on certain weekdays, allocated using the last digit of the licence plate number." Traffic
  police "('transito' – telephone: 2222 9330 or 2222 9245)" and insurer INS "800 800 8000".
- SECONDARY, travel.gc.ca (16 November 2026): "You can drive with your valid Canadian driver's licence in Costa Rica for
  up to 180 days, or the length of the stay granted on your entry stamp. You must also carry your passport when driving
  in the country. Photocopies are not acceptable."
- The ICT's "three months" and the UK and Canadian "up to 180 days" do not agree; the traffic law itself was not read.
- ICT, tips: check the hire car has "warning triangles, reflective vests, lug nut wrench, spare tire and a fire
  extinguisher".

## 10. Money, tax, tipping, plugs, water

- ICT, tips (no date): "The colón is the currency of Costa Rica. U.S. dollars and major credit cards are widely
  accepted. Exchange money only at banks and approved change offices." "Bank transactions require an original valid
  passport (not a copy or picture)." "Some of them [ATMs] remain closed from 11 p.m. to 5 a.m."
- ICT, tips: "Sales tax or Value Added Tax (VAT) is 13%. It is included in the final price of every service or product
  purchase." "In restaurants and hotels, 13% Value Added Tax and a 10% tip are included in the final price".
- ICT, FAQs and tips: "Outlets are 110 V, with standard U.S. two prong plugs."
- ICT, tips: "Tap water in Costa Rica is completely drinkable. We would only recommend bottled water for a few rural
  areas."
- SECONDARY, travel.gc.ca: "It's extremely difficult to exchange Canadian dollars in Costa Rica. U.S. dollars are more
  easily exchanged."

## 11. Emergency number

- Sistema de Emergencias 9-1-1 (911.go.cr, no date): "tiene cobertura en todo el territorio Nacional y está adscrito al
  Instituto Costarricense de Electricidad (ICE)."
- ICT, tips: "In case of emergency or suspicious behavior, dial 9-1-1." "A local line is not required to dial 9-1-1 in
  the case of an emergency."
- SECONDARY, GOV.UK: "Call 911 and ask for an ambulance." "Only initial emergency medical treatment is available without
  charge for visitors."

## 12. Seasons (ICT; the IMN's own wording was not found)

- ICT, "Weather in Costa Rica" (no date): Pacific: "The dry season lasts from December to March. April is a transition
  month. The driest and hottest month is March." "The rainy season goes from May to October, with November being a month
  of transition. There is a relative decrease in the amount of rain during the months of July and August, which are
  termed veranillo, or 'little summer.'" "The rainiest month are September and October". "The rains mainly occur during
  the afternoon and early evening."
- Caribbean: "does not have a well-defined dry season". "Two relatively dry periods exist in the coastal zones. The
  first dry period is between February and March and the second between September and October." "The rainiest month is
  December". "Rain falls mostly during the night and morning."
- The same page groups activities as "dry season (December to April) and green season (May to November)".

## 13. Changes in 2025 and 2026

- 17 November 2025: new visa directives AJ-484-11-2025 replace DG-30-10-2023-AJ (and its 2023 amendments). First group
  stays at 180 days; the exceptions for US, Canadian, EU/UK residence and Schengen documents are set out as in section
  1d.
- Yellow fever: the Ministry's list was reformed by DM-RC-2214-2024 (27 September 2024, in force three months after
  publication). The ICT says a rule for Costa Rican citizens and residents travelling to risk areas applies "As of
  August 31, 2026".
- GOV.UK's 19 May 2026 update notes "Updated information on customs rules; gang-related violence; fines for
  unauthorised entry into restricted conservation areas".

## Not verified

- Anything on migracion.go.cr itself (the directives were read from the legal database instead): its own visa pages,
  any current notices, the overstay fine, extensions (prórroga) and how to get one, and whether any digital entry form or
  arrival app exists.
- That the old "Health Pass" is gone (no official page read mentions it either way) and whether insurance is required
  for tourists (not on any page read; the directives' entry list does not include it).
- The minors' exit permit rule for foreign (non-resident) children and how long a foreign child may stay before needing
  one; PANI's rules.
- How long a tourist may drive on a foreign licence under the traffic law (ICT says three months; UK and Canada say up
  to 180 days or the stay granted); whether an International Driving Permit is ever needed.
- Manuel Antonio's weekly closing day and daily visitor cap (SINAC's site and calendar did not load or needed a
  reCAPTCHA), and each park's ticket prices.
- SENASA's and SFE's rules on food, plant and animal products for travellers (beyond LIR's short list).
- Exit tax at land borders (amount) and whether SJO's site says the same as LIR's ($29).
- The IMN's own definition of the dry and rainy seasons; BCCR's wording on the colón and US dollars.
- Any US State Department wording (travel.state.gov blocked).
- Rabies and other pet rules beyond ICT's FAQ.

## Sources

- https://sinalevi.go.cr/ResultadosNormativa/Informacion?param1=105721&param2=148472&param3=1 (Resolución 484 / AJ-484-11-2025, 17/11/2025, in force)
- https://sinalevi.go.cr/ResultadosNormativa/Informacion?param1=100410&param2=148473&param3=1 (Directriz 30 / DG-30-10-2023-AJ, 06/10/2023, repealed)
- https://sinalevi.go.cr/ResultadosNormativa/Informacion?param1=99145&param2=137888&param3=1 (Directriz 55 / DG-55-03-2023, 28/03/2023, repealed)
- https://pgrweb.go.cr/scij/Busqueda/Normativa/Normas/nrm_texto_completo.aspx?param1=NRTC&nValor1=1&nValor2=99145&nValor3=136089&strTipM=TC (the link LIR gives; redirects to SINALEVI)
- https://www.ministeriodesalud.go.cr/index.php/temas-de-interes/2470-zonas-geograficas-en-riesgo-de-transmision-de-fiebre-amarilla-26 (no date)
- https://www.ministeriodesalud.go.cr/index.php/tramites/ciudadanos?view=article&id=82:certificacion-de-vacunacion-de-fiebre-amarilla&catid=32 (no date)
- https://www.ministeriodesalud.go.cr/index.php/biblioteca-de-archivos-left/documentos-ministerio-de-salud/tramites/autorizaciones-y-certificaciones/carne-s/certificacion-de-fiebre-amarilla/1439-zonas-geografias-en-riesgo-de-transmision-de-fiebre-amarilla (PDF, DM-RC-2214-2024, 27 September 2024)
- https://www.ministeriodesalud.go.cr/index.php/biblioteca-de-archivos-left/documentos-ministerio-de-salud/tramites/autorizaciones-y-certificaciones/carne-s/certificacion-de-fiebre-amarilla/11198-como-obtener-certificado-fiebre-amarilla (PDF, no date)
- https://www.visitcostarica.com/planning-your-trip/entry-requirements (no date)
- https://www.visitcostarica.com/faqs (no date)
- https://www.visitcostarica.com/planning-your-trip/tips (no date)
- https://www.visitcostarica.com/planning-your-trip/climate (no date)
- https://www.visitcostarica.com/things-to-do/ecoturism/national-parks (no date)
- https://aduanafacil.hacienda.go.cr/AduanaFacil/Faq (no date)
- https://www.guanacasteairport.com/es/impuesto-a-la-salida (no date)
- https://www.guanacasteairport.com/es/requisitos-migratorios-de-ingreso (no date)
- https://www.guanacasteairport.com/es/aduanas (no date)
- https://serviciosenlinea.sinac.go.cr/ (FAQ and recommendations modals, no date)
- https://www.911.go.cr/ (no date)
- SECONDARY: https://www.gov.uk/foreign-travel-advice/costa-rica (read via https://www.gov.uk/api/content/foreign-travel-advice/costa-rica; updated 2026-05-19)
- SECONDARY: https://travel.gc.ca/destinations/costa-rica (Last updated 16 November 2026)
- Not opened: https://www.migracion.go.cr/ and https://www.rree.go.cr/ (Cloudflare bot check), https://www.sinac.go.cr/
  (502), https://www.sfe.go.cr/ (502), https://www.fly2sanjose.com/ (tunnel failure),
  https://www.sjoairport.com/recorrido-del-pasajero/ (403), https://travel.state.gov/ (403). Loaded but no answer found:
  https://www.csv.go.cr/preguntas-frecuentes, https://www.imn.ac.cr/web/imn/noticias,
  https://www.imn.ac.cr/web/imn/pronostico-climatico, https://www.bccr.fi.cr/, https://www.senasa.go.cr/,
  https://www.sjoairport.com/salidas/.
