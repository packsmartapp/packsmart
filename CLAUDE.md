# PackSmart (packsmartapp.com)

Travel-prep site for a **global** audience (since 10 Nov 2026; India-specific guides are one segment, not the brand). It earns from affiliate links, not from users: free packing guides, visa and cost info, itineraries, plus offline "Pocket Guides" for airports and stations in Japan. No sign-up and no accounts. Email capture only through Packy's email (D58): "Email me this chat", since 26 Nov 2026 "Email me these words" on the lucky cat's word card on `/japan`, and since 28 Nov "Email it to me" on the budget calculator `/japan-budget`.

Owner: Ari (solo; reviews and pushes everything). Site email: `hello@packsmartapp.com` (contact, privacy, terms, affiliate disclosure; also the sender for the planned "Ask about Japan" emails). The repo is **public**: never commit secrets, earnings, partner negotiations or strategy notes.

## Start of every session
1. Read `PROJECT_CONTEXT.md` (private, gitignored, on Ari's Mac): account IDs, history, open to-dos. If missing, ask.
2. Dated decision and fix notes (`AFFILIATE_CURRENT_STATE_15NOV2026.md`, `POCKET_REVIEW_FIXES_21NOV2026.md`, etc.) live in the Claude Project "Packsmart", not in the repo.
3. `BLOG_STYLE_GUIDE.md` is the article template (head order, CSS, nav, footer, blocks). Its Localrent, Yesim-broken and newsletter sections are OUTDATED; where it conflicts with this file, this file wins.
4. Unexplained scripts at the root (`add-ga4*.sh`, `add-schema.sh`): ask Ari before running.

## Tech stack
- Static HTML, CSS and vanilla JS. **No framework, no build step.** Edit the file, push, done.
- Hosting: Vercel (team packsmartapps-projects, project `packsmart`), auto-deploys from `main`. `vercel.json`: `cleanUrls`, no trailing slash, 301 redirects.
- `api/*.js`: Vercel serverless (Node, ESM). `ask` (Packy, the travel helper: one Packy scoped by country (D56), pop-up from `public/packy.js` on the pages `w75` lists, inline box on `/japan`; Gemini; answers only from `api/_japan_kb.js`, locked to the site, rate-limited), `email-chat` (Packy's "Email me this chat", and `kind: 'words'` for the cat's "Email me these words" from `api/_japan_words.js`: sends from hello@ through Hostinger SMTP and a signup copy to hello@; on "Yes please" to trip tips it also adds the reader to the MailerLite group "Japan · trip tips" with `destination`, `trip_month`, `door` and `topics` (tags from the questions, never the questions), key `MAILERLITE_API_KEY`; D58), `generate-plan` (Gemini), `weather` (OpenWeather), `share-plan`, `subscribe` (unused since newsletter removal). Keys are Vercel env vars.
- `tools/`: Python 3 scripts that generate and patch pages (see "Generator scripts").
- Analytics: GA4 `G-0C4Z7VVGPE`. Affiliates via Travelpayouts (marker `711400`, TRS `508747`; its verification script sits in every `<head>`).
- Fonts and colours: DM Sans; `--primary #00C9A7`, `--accent #E94560`, `--dark #0f0f23`. Never the purple `#667eea` or system font stacks. Exception (owner, 28 Nov 2026): the budget calculator `/japan-budget` uses Fredoka (headings) and Nunito (text), after the owner's design file; since 29 Nov the Pocket Guides do too (w93, fonts self-hosted in `public/fonts/` so they work offline).

## Folder structure
- `public/`: everything deployed. Top-level pages (index, blog, flights, about, pricing, legal), `<key>-pocket.html` + `<key>-sw.js` + `<key>-pocket.webmanifest` per Pocket Guide, `images/`, `web-stories/`, `sitemap.xml`.
- `public/blog/`: ~68 articles: `<country>-travel-packing-guide`, `...-from-india` variants, itineraries, lists, and the Japan airport and station guides.
- `tools/`: numbered scripts `wNN_*.py` and `pocket_guides.json` (guide registry). **Never put scripts or registries under `public/`** (they would be served).
- `api/`: serverless functions. Gitignored and private: `PROJECT_CONTEXT.md`, `backlink-outreach/`, `pinterest-pins/`.

## Pocket Guides (Tokyo, Shinjuku, Ueno, Narita, Haneda, Kansai/KIX, Kyoto, Osaka, New Chitose, Sapporo, Miyajima, Hiroshima, Hakata, Kanazawa)
Call them "Pocket Guides", never "app". Never sell them as "free" (readers suspect a catch; owner, 26 Nov): say what they do and "no app, works offline" or "no app, no sign-up"; for installing, "Add it to your Home Screen", never "Install". **Utility first, partner offers second (D51):** a guide answers what a traveller needs on the spot (ATMs and cash, exits, platforms, lockers, help, first and last trains) before any partner block; fill those gaps before calling a guide done. Each is one self-contained HTML file: flex-column shell, `.panels` scroll area, bottom `.tabs`, `.sheet` info sheets via `openInfo(icon,title,html,btn)`.
- **Offline:** per-guide service worker, cache `<key>-pocket-vN` (w93 moved each guide on by one when it added the fonts: Haneda and Narita v8, the others v5), network-first with cache fallback. Facts refresh when online; saved copy still works in a tunnel or at immigration.
- **Install wording matters:** on iPhone the home-screen icon keeps its own copy. Tell people to add to Home Screen first, open from the icon while online, and wait for "Ready offline ✓".
- Header shows "Saved on this phone: date" (localStorage `pgSavedOn`, per home-screen copy) next to "checked <date>". The two dates mean different things.
- Facts come from official sources (airport and operator sites), written as "checked 21 November 2026" with the source named in plain text, no outbound link (owner, 30 Nov 2026, D59: outbound links only for affiliate partners). Narita and Haneda have an "I'm connecting" sheet that follows the airports' own transit pages.
- Floating bottom-right "Share this" WhatsApp pill (`id="waShare"`).
- **GA4 events** via `pgTrack(name, params)`: `pg_open`, `pg_share` (`via`), `pg_connect` (`from`), `pg_xguide_tap`, `pg_partner`, `pg_install_view`. `via` and `from` are not registered as custom dimensions.
- **`?src=` codes** (sanitised to `[a-z0-9_-]`, 40 chars): `bar box share wa hub hub_japan packy packy_email qr card pk_<guide>`. Future channels: `yt-<creator>`, `agent-<name>`, `wa-<name>`.
- Test on a phone-width viewport (390px and 360px). Ari tests on iPads (no iPhone), so say what was and was not tested on a real device.

## Generator scripts (`tools/wNN_*.py`)
Most Japan pages, the Pocket Guides and affiliate blocks are produced by scripts, not hand-edited. **Regenerating a page wipes edits made by later post-processors**, so a fix goes into the script that owns it, then re-run the chain.
- Order: page generators (w36, w38, w39, w41, w42, w58, w68, w70, w71, w94 (Hiroshima to Miyajima article and the Miyajima Pocket Guide, 30 Nov 2026, the first guide beyond the Golden Route; facts only from `docs/research/miyajima-sources.md`), w95 (Hiroshima Station article and Pocket Guide, 30 Nov 2026, from `docs/research/hiroshima-sources.md`; title-card hero, no photo), w96 (Osaka to Hiroshima route article, 30 Nov 2026, run right after w95; same notes, title card), w98 (Hakata Station article and Pocket Guide, 30 Nov 2026, from `docs/research/fukuoka-sources.md`; drawn yatai hero, run after w95), w99 (Osaka to Fukuoka route article, 30 Nov 2026, run right after w98; same notes plus its "Osaka to Fukuoka by Shinkansen" section, drawn Shinkansen-at-night hero), w100 (Beppu Hells article, 30 Nov 2026, run right after w99; facts only from `docs/research/beppu-sources.md`; drawn onsen-steam hero), w101 (Nagasaki day trip article, 30 Nov 2026, run right after w100; facts only from `docs/research/nagasaki-sources.md`; drawn harbour-at-night hero), w102 (Hiroshima Peace Memorial Park article, 30 Nov 2026, run right after w101; facts only from `docs/research/hiroshima-peace-sources.md` and the museum and tram sections of `hiroshima-sources.md`; drawn Dome-at-dawn hero), w103 (Fukuoka yatai article, 30 Nov 2026, run right after w102; facts only from `docs/research/fukuoka-yatai-sources.md` and the yatai and subway sections of `fukuoka-sources.md`; the Hakata guide's drawn yatai hero), w107 (Golden Gai and Omoide Yokocho article, 1 Dec 2026, run right after w103; facts only from `docs/research/golden-gai-sources.md`; drawn lantern-alley hero; adds a link from the Shinjuku Station guide), w108 (Cost of living in Japan article, 1 Dec 2026, run right after w107; facts only from `docs/research/japan-cost-of-living-sources.md`; the one article whose body carries yen figures (D60: official statistics and tariffs only, each with its period and source); drawn evening-street hero; a line under the hub's Plan cards), w109 (Kanazawa Station article and Pocket Guide, 1 Dec 2026, run right after w108; facts only from `docs/research/kanazawa-sources.md`; drawn Tsuzumi-gate hero; a link sentence in the Japan guide after the Hakata one), w110 (Shirakawa-go article, 1 Dec 2026, run right after w109; facts only from `docs/research/shirakawago-sources.md`; drawn gassho-in-snow hero; the Kanazawa guide and Pocket Guide link to it from w109), w35, w25, w31, w32) → `w53` (city pickups and cars) → `w54` (airport review fixes) → pocket chain `w44`–`w49` → `w55` (WhatsApp) → `w56` (reviewer fixes) → `w57` (Osaka rename) → `w59` (Shinjuku, Ueno, New Chitose and Sapporo cards on Travel Essentials) → `w64` (SafetyWing block on every article, and a check that fails if any article lacks it) → `w88` (SafetyWing's reward code PACKSMART26 inside that box, with how to claim it and the auto-renewal after 8 weeks, in SafetyWing's own words) → `w89` (SafetyWing campaign links on the France and Germany guides) → `w65` (no partner names in our own words on the Japan pages; fails if one is left outside the D47 exceptions) → `w69` (read times from the real word count, on articles and their cards) → `w74` (knowledge for "Ask about Japan": `api/_japan_kb.js` from `docs/research/*-sources.md`, official sources only) → `w73` (the `/japan` hub page, rebuilt from the current cards, and the Japan banner on `/blog`; until 5 Jan 2027 also a "New Year in Japan 2026/27" section from `docs/research/new-year-sources.md`) → `w81` (Fuku's Phrasebook `/japan-phrasebook`: the starter words and every emailed lesson from `api/_japan_words.js` and `api/_japan_lessons.js`, tap to hear, one lesson at a time like an app, with a bottom bar: ❤️ send to a travel buddy (no numbers collected), ‹ the lesson ›, Packy; one partner offer per lesson, its own service worker so it works offline) → `w75` (Packy pop-up: adds `/packy.js?v=<hash of the file>` with the page's country and topic to the pages in its list; `.js` is cached 30 days as immutable, so re-run w75 after every edit to `packy.js`) → `w76` (the focused top menu on every page: Japan, Destinations ▾ with Germany and France, Packing Lists, Travel Essentials, Plan My Trip; fails if a page's menu is not recognised) → `w77` (a light Japan band under the hero of the 12 Japan station, airport and city guides and the 3 general Japan articles (travel guide, from-India version, 7-day itinerary; no stamp where the page has no checked date): breadcrumb to the hub, the name in Japanese, a 確認 stamp with the page's own checked date, the washi print; a lighter photo tint; and an "Ask Packy about <place>" box after the section tiles on the guides that load Packy; on wide screens the hub's washi background, sakura and seasonal petals around a white text panel; run after w73) → `w78` (the transfer box's Continue button in our own outline button style on every page with the box) → `w79` (a "Japan hub" card near the end of the 15 Japan pages, before Related posts, `?src=jp_card`, GA4 `hub_card`; it removes the card from any other article, since a card on every article was dropped) → `w87` (the trip cost calculator banner, the train ticket from the hub, on the same 15 Japan pages: before the first budget heading, else before the FAQ; `?src=art_budget`, GA4 `budget_banner`; built by `tools/budget_banner.py`, which w73 also uses) → `w92` (a floating "My Japan trip planner" ticket bar, bottom-left beside Packy, on the Japan hub and the same 15 pages; shows after a little scrolling, hides while the banner is on screen, lifts above a guide's Pocket Guide bar; `?src=float_budget`, GA4 `budget_float`) → `w82` (a "Not sure which eSIM? Compare travel eSIMs →" line at the end of every eSIM block, linking the eSIM comparison) → `w83` (share tags, og: and Twitter, on every Pocket Guide, with the guide's own icon) → `w84` (the departure tax and cherry blossoms 2027 on the three general Japan articles, from official notes) → `w85` (a "Share this" row on the Japan hub and Travel Essentials: the phone's share sheet where there is one, plus WhatsApp, X, Facebook, LinkedIn, Pinterest and copy link, `?src=share_<page>`, GA4 `share_row`) → `w86` (the Japan trip cost calculator `/japan-budget`: travellers, nights in Tokyo, Kyoto, Osaka, Hiroshima, Hokkaido and Fukuoka, airports, taxis, Disney, Sanrio, Ueno Zoo, the Japan Rail Pass, and food and drink tours in Tokyo, Kyoto, Osaka and Hiroshima (not priced, linking the tour pages w105 uses); itemised from the official prices in `docs/research/japan-prices-sources.md` with checked dates, ticket-seller prices labelled as such, the reader's own hotel, food and flight figures, and "not priced yet" lines with a way to find each; Packy's budget button opens it prefilled) → `w93` (the Pocket Guides in the planner's look: Fredoka and Nunito from `public/fonts/`, washi background, outlined cards, drawn icons instead of emoji (not in the phrase tiles), a "Plan the rest of your trip" card at the end of the Find tab with `?src=pk_<key>` and GA4 `pg_planner`, fonts added to the guide's service worker and its cache moved on by one; all guides in `tools/pocket_guides.json`) → `w104` (a placement test, 30 Nov 2026: on the Japan packing guide, the 7-day itinerary and Hiroshima to Miyajima the tours box moves up into the first half and one row of tours links goes where the text names the activity, campaign tags `ps-test-*`; read them in the partner report after two to four weeks) → `w105` (food and drink tours from `tools/arigato_row.py`: a text row on the Shinjuku, Ueno and Tokyo Station guides, the Shin-Osaka and Osaka Station guide and the Kansai Airport guide; a photo box (two cards, photos from the partner's kit, no faces, credited) on the Kyoto Station guide and the Kyoto and Osaka travel guides; a "Food tours" line before the planner card in the Kyoto, Osaka and Miyajima Pocket Guides; the Hiroshima generators w95, w96, w99 and w102 use the same helpers) → `w106` (one quiet travel medical insurance line high up on the Japan 7-day itinerary, in the green callout style, leading to our insurance guide first and a SafetyWing quote second; not on the packing guide, which already has a SafetyWing box in its Visa section; wording only from JNTO and SafetyWing, no advice or comparison, per the Ambassador Agreement) → `w97` (no outbound links except partner links, D59: every other outbound `<a>` becomes its text, also inside the Pocket Guides' JS strings, with a "Source: X." for a bare source link at the end of a block; fails if any non-partner outbound link is left; `--list` shows what it would remove) → `w72` (partner links send the referrer: removes `noreferrer`, makes sure of `nofollow noopener sponsored`; fails if one is left). The generators only move the Japan guide's sitemap date forward, and reuse an existing `-1600` hero (no `sips` on Linux), so a full rebuild in a cloud session reproduces the live pages.
- Post-processors must be **idempotent** (check a marker string) and use asserting substitution helpers, so a changed page fails loudly instead of silently half-patching.
- Each script's docstring says what it does and when to run it. Read it before re-running. New guide = add it to `tools/pocket_guides.json`, then re-run w46–w48.

## Conventions
- New article: copy the structure of `public/blog/portugal-travel-packing-guide.html`; add a card to `public/blog.html` and a URL to `sitemap.xml`. Then run `python3 tools/w64_safetywing_everywhere.py`: it fails if the page has no SafetyWing block. Also run `python3 tools/w66_no_partner_names_articles.py`: it fails if a partner name shows in our own words. Then `python3 tools/w69_read_times.py` sets its read time (and its cards') from the word count; never type a read time by hand. Before calling a new page done, compare its partner blocks with a sibling page and flag anything missing. Titles `{Country} Travel & Packing Guide 2026: Complete Checklist | PackSmart Blog`.
- **Neutral by default:** no India framing outside pages designed for India. Use "from India" titles only on the India-segment guides.
- Only bump "Last updated" after a real fact check of that page. Date bumps without content changes are not allowed.
- **Look at every photo before it goes in** (download it and view it): it must show what its alt text and caption say, sit under a heading it belongs to (a Rome photo under Rome), have no identifiable faces in close-up, and not be reused elsewhere with a different caption. On 23 Nov 2026 about 90 of 162 stock photos failed this and were removed (`tools/w62_fix_article_photos.py`, list in `tools/w62_photo_fixes.json`). A link to another country's guide ("Also visiting Greece?") goes in the cross-link line before the FAQ, not inside a city, weather or etiquette section.
- Verify every Unsplash ID returns HTTP 200 before committing. Photos on Japan pages are Ari's own or licensed, with a credit line and no identifiable people. Never scrape Klook photos; never download photos of public figures.
- Body copy carries no prices and no partner names (they go stale; the blocks carry them). **Exception, cost of living (D60):** `/blog/cost-of-living-japan` gives official statistics and tariffs in yen, each with its period and source; refresh it when the Statistics Bureau publishes new data. Claim only what the provider itself states. **Exception, Packy (D57):** Packy may give an approximate price or range from `docs/research/*-sources.md` (official sources, with the checked date and the official page for the current price named in plain text; Packy and the hub Ask box show any link that is not ours or a partner's as plain text); its booking button is chosen by `api/ask.js` from `api/_offers.js` (`OFFERS`, also used for the same buttons in the emailed chat), labelled "partner link", never by the AI.
- **Our own words never name a partner** (D47): headings, captions, buttons, aria-labels and body text say what it is ("airport transfer", "tours and tickets", "eSIM"), plus "(partner link)". Exceptions: SafetyWing (its box, card and text keep the name), photo credits a partner asks for ("Photos: Arigato Travel" or "Photo: Arigato Travel", 1 Dec 2026), the Affiliate Disclosure page, the eSIM comparison article, and names a traveller needs to find something (a pick-up counter). Code (click maps, comments) may name them.
- Hedge visa and entry rules ("check current rules") and name the official page for fees in plain text, with its checked date (no link).
- **No outbound links except affiliate partner links** (owner, 30 Nov 2026, D59): an official source or a "live information" page (tide times, timetables, museum tickets) is named in plain text, worded so the sentence reads well without a link. Kept: our own links, partner links (domains in `tools/w67_disclosure_partners.py`), share buttons, CC licence credits on photos (Wikimedia Commons file page and licence link), and the legal pages as they are. `w97` unwraps and checks; links built by code are fixed in their generator.
- **Packy changes:** after editing `api/ask.js` or any `docs/research/*-sources.md` (then `w74`), run `node tools/packy_eval.mjs`: every question must find its note in the top 5. When a reader's question gets a weak answer, add it to the check before fixing it.
- Mobile first: check pages at 390px for overflow before calling a change done.

## Article template quick reference
Full CSS, nav, footer, share row, FAQ and closing script are in `BLOG_STYLE_GUIDE.md`; match them exactly.

```css
:root { --primary:#00C9A7; --accent:#E94560; --dark:#0f0f23; --light-gray:#f5f5f5; --text:#333; }
font-family: 'DM Sans', sans-serif;   /* NEVER #667eea purple or -apple-system stacks */
```
Table header bg is `--primary`, not `--dark`. CTA box is a green gradient with a red button, not navy.

`<head>` order: charset, viewport, title, description (160 max), keywords, canonical, OG tags, Twitter tags, `article:author` + `article:section` (Pinterest), Google Fonts (DM Sans 400/500/700), GA4 script, Travelpayouts verification script, Article JSON-LD (`"@name"` for author/publisher), BreadcrumbList JSON-LD, `<style>`, FAQPage JSON-LD last before `</head>`. `og:image` and `twitter:image` are always `https://www.packsmartapp.com/og-default.png`, never an Unsplash URL.

Body order: `.content` opens, affiliate disclosure, share row, sections (visa, best time, packing, cities, budget, apps), inline images, internal link callouts, share row again, FAQ (`<details>/<summary>`), CTA box, `.content` closes, car rental block, related posts, Travel Essentials grid, SafetyWing widget, footer, nav JS, GA4 placement script. No newsletter CTA.

Hero (update the date on every new article; Last updated only after a fact check):
```html
<div class="hero-blog" style="background: linear-gradient(rgba(15,15,35,0.7), rgba(26,26,62,0.7)), url('{HERO_IMAGE_URL}'); background-size: cover; background-position: center;">
    <h1>{Article Title}</h1>
    <div class="meta">{Date} · {Read Time}</div>
    <div class="meta">Destination Guide</div>
    <div class="meta">Last updated: {Month Year}</div>
</div>
```
Internal link callout:
```html
<p style="background:#f0faf7;border-left:3px solid #00C9A7;padding:12px 16px;border-radius:0 8px 8px 0;font-size:0.92rem;margin:20px 0;"><a href="/flights.html" style="color:#00C9A7;text-decoration:underline;">Compare flight prices</a> to {Country}.</p>
```
Inline image (verify the Unsplash ID returns HTTP 200 first):
```html
<figure style="margin:28px 0;text-align:center;">
    <img src="https://images.unsplash.com/{PHOTO_ID}?w=800&h=450&fit=crop&auto=format&q=75" alt="{descriptive alt}" style="width:100%;border-radius:12px;object-fit:cover;" loading="lazy">
    <figcaption style="font-size:0.82rem;color:#999;margin-top:8px;font-style:italic;">{Caption text}</figcaption>
</figure>
```
Card for `public/blog.html` (`&amp;` and `&mdash;` as entities):
```html
<a href="/blog/{filename}.html" class="blog-card">
    <img class="blog-card-img" src="https://images.unsplash.com/{PHOTO_ID}?w=800&h=400&fit=crop&auto=format&q=75" alt="{Title}" loading="lazy">
    <div class="blog-card-body">
        <span class="tag">Destination Guide</span>
        <h2>{Title}</h2>
        <p>{Short description}</p>
        <span class="meta">{Date} &middot; {Read Time}</span>
        <br><span class="read-more">Read more &rarr;</span>
    </div>
</a>
```

## Affiliate rules (details: `AFFILIATE_CURRENT_STATE_15NOV2026.md` in the Project)
- Outbound links are partner links only (D59); everything else that points away is plain text.
- Every partner link is a Travelpayouts tracked link with a Sub ID, labelled "(partner link)" (exception, owner 28 Nov: the budget calculator `/japan-budget` and its email say it once, "Booking links are partner links", instead of on every line) with `rel="nofollow noopener sponsored"`, never `noreferrer` (partners must see the click came from packsmartapp.com; `w72` enforces it). Blocks carry `data-ps-placement="<slug>"` and need the GA4 placement script before `</body>`.
- Placement order: GetYourGuide, Airalo, SafetyWing, Welcome Pickups, car rental, Radical Storage, Klook. Prefer DiscoverCars and Welcome Pickups; **avoid adding Klook placements; skip Booking.com.**
- Car rental: DiscoverCars (campaign 117, promo 3873) where it serves the country, EconomyBookings (campaign 10, promo 4480) where it does not. One per page. Always `powered_by=false`.
- eSIM: Airalo plan tiles (`esim-<country>-<size>`). Yesim only as the promo link `yesim.tpx.li/Bc6pLC09` (20% first order, ends 28 Feb 2027; remove the copy after).
- SafetyWing widget on destination articles; "travel medical insurance" wording, price per day, no "best" or "recommended". Never write "no hidden fees" or "free cancellation" as our own promise.
- **New partner links go through Travelpayouts** (pays by PayPal). Klook's direct account (`aid=116473`) still tracks clicks but has no payout set up, and Trip.com's direct programme pays only by bank transfer: add no new links through either (D46).
- GetYourGuide links: a search for what the link names (`getyourguide.com/s/?q=...&partner_id=D7IXONS&cmp=ps-<page>[-n]`), never the bare homepage on a destination page (w60, 23 Nov). New articles follow the same pattern.
- Other IDs: GetYourGuide `D7IXONS`, SafetyWing ref `26492686`, 12Go agent `15357692`, Trip.com widget `S14633845` (index and flights only).
- **New partner = disclosure first:** add it to `PARTNERS` and `DOMAIN_TO_PARTNER` in `tools/w67_disclosure_partners.py` and run it; it fails if any partner domain linked on the site is missing from `/affiliate-disclosure`.
- **No self-referral** (Ari's own purchases). **No new partner applications, outreach, or contact with SafetyWing without Ari's go-ahead.** Never store payout email, phone or address.

## Key decisions and why
- **Static site, no build:** one owner, Claude edits files directly; nothing to break between edit and deploy.
- **Pocket Guides as web pages, not a native app:** no store, no install friction, shareable by link, works offline once saved. Airports have weak signal and roaming costs.
- **Network-first service worker:** facts (gates, buses, hours) go stale; the cache is a fallback, not the source.
- **Scripts over hand edits:** 60+ pages must stay consistent across waves; each wave was verified live at 390px before the next.
- **Official sources only for transit facts,** with a visible "checked" date, because wrong gate or bus info costs the traveller real time. The source is named, not linked (D59): readers leave the site only through partner links.
- **Global positioning:** from-India guides stay as a segment. Japan is the lead growth topic.
- **Distribution over more articles:** Ari prefers shares, hubs and cross-links to new content that cannibalises existing pages.
- **`?src=` on every shared link** so each channel can be measured per 100 opens before investing more.

## Tried and rejected (do not re-propose without asking)
- Newsletter and sign-up boxes: removed site-wide 10 Nov 2026 (some forms were broken or fake). Ari brought email capture back on 24 Nov 2026 only inside Packy (D58: "Email me this chat", opt-in box for trip tips), on 26 Nov extended the same Packy email to the lucky cat's word card ("Email me these words"), and on 28 Nov to the budget calculator ("Email it to me", `kind: 'budget'`); no other sign-up boxes.
- Localrent widget: retired (not in USA or Canada, unreliable). Yesim old program: broken, redirected to Airalo.
- Klook city deep links (`klook.com/en-US/city/...`): redirect to the homepage. Klook's own `aid=116473`: no payout set up (see D46). Old `affiliate.klook.com/redirect` format: deprecated.
- All FIFA 2026 content: removed with 301s. Long-weekends-2027 article: cancelled. Japan kids section, Reddit re-enable, site redesign, Pinterest: skipped or parked.
- WhatsApp icon in the Pocket Guide header: replaced by the labelled bottom-right pill. "Open it, then add to home screen" wording: wrong on iPhone.
- Hand-editing generated pages: lost on the next regeneration.

## How changes reach the live site (since 21 Nov 2026)
- **Ari's Mac:** the working clone is `~/packsmart` (a real git clone, not the Project mount). Its remote is `git@github.com-packsmart:packsmartapp/packsmart.git` (SSH alias with its own key, pushes as `packsmartapp`). Run `git pull` before editing there, because Claude may have pushed from elsewhere.
- **Claude Code cloud session:** clones `packsmartapp/packsmart` with push access, edits, checks pages at 390px and 360px in a headless browser, shows the diff, and pushes only after Ari's OK. It can also push a side branch for a Vercel preview URL first. The sandbox cannot open packsmartapp.com or Unsplash, so the final look at the live page is Ari's; Vercel deploy status is checked through the Vercel connector.
- **Claude chat with the Project:** the GitHub and Vercel connectors act as `packsmartapp` and the `packsmartapps-projects` team. Otherwise the chat prepares the change and gives Ari the commit and push commands.
- **Project-mounted folder (legacy):** git there is flaky. It leaves `tmp_obj_*` warnings and `.git/HEAD.lock` (after a commit run `mv .git/HEAD.lock .git/stale-head-lock-$(date +%s)`); `git checkout <file>` fails (restore with `git show <commit>:path > path`); `device_commit_files` copies can lag, so check the byte size on the Mac. Prefer `~/packsmart` or a cloud session.
- Other projects (CareerTalks, TPG, AITT) have their own SSH aliases and accounts. Never point a PackSmart remote at them or theirs at PackSmart.

## Search Console notes
- Indexed about 56 pages; ranking, not indexing, is the main problem.
- **Ignore "Blocked by robots.txt"** URLs on `book.packsmartapp.com` (the 12Go booking subdomain; its own robots.txt blocks crawlers, which is what we want). The main site's robots.txt blocks nothing. Do not validate those rows.
- Ignore old `.html` duplicates (`cleanUrls` 301s them; canonicals are clean), FIFA redirect URLs and `favicon.ico` in "Crawled, not indexed". "Page with redirect" is expected.
- For real "Crawled, not indexed" pages: request indexing only after a real refresh (quota about 10 a day), and add internal links from indexed pages. Generic evergreen topics need something distinctive (original checklist, real trip data).
- After adding URLs to `sitemap.xml`, resubmit it in Search Console. `share.html` (noindex) and `book.html` are left out of the sitemap on purpose.

## Docs upkeep
- `docs/PRD.md`, `docs/DECISIONS.md` and `docs/BACKLOG.md` do not update themselves. When a session changes a feature, makes or reverses a decision, or finishes or finds an open item, it updates the matching doc **in the same commit**. Regenerate `docs/INVENTORY.md` with `python3 -I tools/make_inventory.py` when files are added or removed.
- The repo is public: earnings, traffic numbers, partner talks and outreach stay in the private Project notes, never in these docs.

## Known constraints
- Commit as `git -c user.name="Ari" -c user.email="263628963+packsmartapp@users.noreply.github.com"` (the packsmartapp account's private GitHub address, since 25 Nov 2026; the repo is public, so never a personal email. GitHub blocks pushes whose latest commit exposes the private email). Older commits keep the old address; do not rewrite published history. Always show a preview (diff summary, what goes live) and wait for Ari's OK before anything is pushed to `main`, because `main` deploys to the live site.
- The sandbox cannot reach most sites (proxy allowlist); some pages cannot be fetched at all. Say so instead of guessing.
- Vercel Web Analytics returns nothing; traffic numbers come from Ari (GA4, Search Console, Travelpayouts).
- GA4 has 13 custom dimensions registered; adding new params needs registration to appear in reports.
- Large files (index.html ~106 KB) are impractical to push through the GitHub connector; use git (Terminal or a cloud session).
- Facts that expire: Malaysia visa-free rule (31 Dec 2026), Yesim promo (28 Feb 2027), Klook boost (31 Dec 2026), Radical Storage rate (30 Nov 2026).
