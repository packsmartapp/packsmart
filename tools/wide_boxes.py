"""Wide-screen layouts for the partner boxes (airport transfer, eSIM, car hire, travel insurance, travel SIM, day tours).

From 1200 px the boxes span the white text panel and put their photo beside the text and form, so they are not
tall 800 px posters with empty space on both sides (owner, 25 Nov 2026 on the Japan pages; 9 Dec 2026 on the country
guides: "lot of white space, and making the vertical page longer"). Used by w77 (Japan articles) and w172 (country
guides); not run on its own. The SafetyWing box reads --gw, the panel width each page sets.
"""

CSS = """/* the partner's city search overlay is positioned from the box edge, so it must not be a grid item */
.ps-pickups>.ps-dest{grid-column:auto!important;grid-row:auto!important}
/* wide screens: the airport-transfer box as photo | benefits and booking form (owner's pick, option C, 25 Nov). The
   partner's form keeps its own field layout; its city search re-positions itself every 0.4 s, so it follows */
@media (min-width:1200px) and (max-width:1499px){.ps-pickups{display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:28px;align-items:center}
 .ps-pickups>:where(:not(.ps-dest)){grid-column:1/-1}.ps-pickups>h3{grid-row:1}
 .ps-pickups>picture{grid-column:1;grid-row:2/4;margin-bottom:16px}.ps-pickups>picture img{margin:0!important}
 .ps-pickups>picture+strong{grid-column:2;grid-row:2;align-self:end}
 .ps-pickups>picture+strong+div{grid-column:2;grid-row:3;align-self:start;max-width:none!important}}
/* laptops (1200-1499 px) keep the form full width below; it needs about 800 px for its fields */
@media (min-width:1500px){.ps-pickups{display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:24px;align-items:start}
 .ps-pickups>:where(:not(.ps-dest)){grid-column:1/-1}
 .ps-pickups>h3{grid-row:1}
 .ps-pickups>picture{grid-column:1;grid-row:2/5}.ps-pickups>picture img{margin:0!important}
 .ps-pickups>picture+strong{grid-column:2;grid-row:2}
 .ps-pickups>picture+strong+div{grid-column:2;grid-row:3;max-width:none!important}
 .ps-pickups>picture+strong+div+*{grid-column:2;grid-row:4}
 /* half width: the city search on its own row, From and To side by side under it (they overlapped) */
 .content .ps-pickups.ps-pickups form>div:nth-child(1){grid-column:1/-1!important}
 .content .ps-pickups.ps-pickups form>div:nth-child(2)>div:nth-child(1),.content .ps-pickups.ps-pickups form>div:nth-child(2)>div:nth-child(3){grid-column:span 12!important}}
/* wide screens: the eSIM box as photo | heading, plans and note (the photo was a full-width poster) */
@media (min-width:1200px){[data-ps-placement^="airalo-"]{display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:28px;align-items:center}
 [data-ps-placement^="airalo-"]>:where(*){grid-column:2}
 [data-ps-placement^="airalo-"]>picture{grid-column:1;grid-row:1/6;display:block}[data-ps-placement^="airalo-"]>picture img{margin:0!important}
 [data-ps-placement^="airalo-"]>style{display:none}}
/* (the photo spans the chips' row and the next, so the search form starts right under the chips, not under the photo)
   the driving-permit tip runs the full width under both columns (owner, 25 Nov)
   wide screens: the car-hire box as photo, note and text on the left | pick-up choices and the partner's search form on
   the right (owner's layout, 25 Nov); the form is responsive (it already works at phone width);
   the quote button sits right under the text, the Complete card under it (owner, 9 Dec 2026: compact) */
@media (min-width:1200px){[data-ps-placement^="discovercars-"]{display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1fr);grid-template-rows:auto auto auto auto auto auto auto 1fr;column-gap:28px;align-items:start;padding-bottom:20px!important}
 [data-ps-placement^="discovercars-"]>:where(*){grid-column:1/-1}
 [data-ps-placement^="discovercars-"]>style,[data-ps-placement^="discovercars-"]>script{display:none}
 [data-ps-placement^="discovercars-"]>picture{grid-column:1;grid-row:2/4;display:block}
 [data-ps-placement^="discovercars-"]>p:nth-of-type(1){grid-column:1;grid-row:4;margin:6px 0 10px!important}
 [data-ps-placement^="discovercars-"]>p:nth-of-type(2){grid-column:1;grid-row:5}
 [data-ps-placement^="discovercars-"]>p:nth-of-type(3){grid-column:1;grid-row:6}
 [data-ps-placement^="discovercars-"]>p:nth-of-type(4){grid-column:1/-1;grid-row:9;margin:14px 0 0!important}
 [data-ps-placement^="discovercars-"]>.ps-dc-chips{grid-column:2;grid-row:2}
 [data-ps-placement^="discovercars-"]>.ps-dc-mount{grid-column:2;grid-row:3/9;margin-top:6px}
 [data-ps-placement^="discovercars-"]:not(:has(>.ps-dc-chips))>.ps-dc-mount{grid-row:2/9;margin-top:0}}
/* wide screens: the travel-insurance box in two columns (owner, 25 Nov): heading, text, button and the Complete card on the
   left, the price calculator on the right, so the box is much shorter, and as wide as the text panel above it (it ran
   edge to edge); browsers without :has() keep the stacked box */
@media (min-width:1200px){div:has(>div>.safetywing-price-widget){display:grid;grid-template-columns:minmax(0,1fr) auto;grid-template-rows:auto auto auto auto auto auto 1fr;column-gap:36px;align-items:start;text-align:left!important;padding:28px 32px!important;max-width:var(--gw);box-sizing:border-box;margin:30px auto!important}
 div:has(>div>.safetywing-price-widget)>*{grid-column:1}
 div:has(>div>.safetywing-price-widget)>a{justify-self:start;grid-row:5}
 div:has(>div>.safetywing-price-widget)>div:has(>.safetywing-price-widget){grid-column:2;grid-row:1/8;margin-top:0!important}
 div:has(>div>.safetywing-price-widget)>[data-ps-placement="safetywing-complete"]{grid-row:6;margin:20px 0 0!important;max-width:none!important}}
/* the transfer box without its own heading (the three general Japan articles): everything moves up a row, the fares line
   on 1500px+ the partner's form (its loader script is replaced by a div#powered_by_<promo>_<n>) joins the right column as
   on the guides and the fares line runs full width under the photo and form (owner preferred the guides' look);
   the slack goes under them (the form had jumped to the top) */
@media (min-width:1200px) and (max-width:1499px){.ps-pickups:not(:has(>h3))>picture{grid-row:1/3}.ps-pickups:not(:has(>h3))>picture+strong{grid-row:1}.ps-pickups:not(:has(>h3))>picture+strong+div{grid-row:2}}
@media (min-width:1500px){.ps-pickups:not(:has(>h3)){grid-template-rows:auto auto auto 1fr}
 .ps-pickups:not(:has(>h3))>picture{grid-row:1/5}.ps-pickups:not(:has(>h3))>picture+strong{grid-row:1}.ps-pickups:not(:has(>h3))>picture+strong+div{grid-row:2}
 .ps-pickups:not(:has(>h3))>[id^="powered_by_"]{grid-column:2;grid-row:3}
 .ps-pickups:not(:has(>h3))>picture+strong+div+p{grid-column:1/-1;grid-row:5;margin:14px auto 0!important}.ps-pickups:not(:has(>h3))>p:last-of-type{grid-row:6}}
/* wide screens: the fares line and the "Best when…" line run the full box width, one line each where they fit (owner, 25 Nov) */
@media (min-width:1200px){.ps-pickups>p{max-width:none!important}.ps-pickups>picture+strong+div+p{margin:12px auto 0!important}.ps-pickups>p:last-of-type{margin-top:8px!important}}
/* (the partner's Continue button style moved to w78, which covers every page with the transfer box) */
/* wide screens: the "No eSIM?" travel SIM and pocket Wi-Fi box spreads to the panel, and each card puts its picture beside
   its text on 1500px+, so the wider box does not get taller (owner, 25 Nov; at 1280px the cards were too narrow) */
@media (min-width:1200px){div:has(>div>.ps-sk-tile){max-width:none!important}}
@media (min-width:1500px){div:has(>div>.ps-sk-tile) .ps-sk-tile{display:grid!important;grid-template-columns:minmax(150px,40%) minmax(0,1fr);column-gap:18px;align-items:center;text-align:left!important;padding:22px 18px 16px!important}
 div:has(>div>.ps-sk-tile) .ps-sk-tile>span:nth-child(2){grid-column:1;grid-row:1/9;margin:0!important}
 div:has(>div>.ps-sk-tile) .ps-sk-tile>span:not(:nth-child(-n+2)){grid-column:2}
 div:has(>div>.ps-sk-tile) .ps-sk-tile>span[style*="flex:1"]{display:none!important}}
/* wide screens: the day-tour and experience boxes (.ps-exp, Kyoto and Osaka city guides) put the photo on the left and the
   text on the right (owner, 25 Nov; the full-width banner looked stretched). The photo fills its column (a plain photo,
   so cropping is fine); the credit stays under it. A box without a photo (the park ticket) stays as it is */
@media (min-width:1200px){.ps-exp:has(>figure){display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);grid-template-rows:auto auto auto auto 1fr;column-gap:28px;align-items:start}
 .ps-exp:has(>figure)>*{grid-column:2}
 .ps-exp>figure{grid-column:1;grid-row:1/7;align-self:stretch;display:flex;flex-direction:column;margin:0!important}
 .ps-exp>figure>a{flex:1;display:block;min-height:200px}
 .ps-exp>figure img{height:100%!important;max-height:none!important;aspect-ratio:auto!important;object-fit:cover}
 .ps-exp:has(>figure)>a.go{justify-self:start}}
/* car-hire box, second pass (owner, 25 Nov): one text colour for the three paragraphs (they were #444, #666, #666 and
   looked uneven); on 1500px+ the pick-up buttons get their own row under the heading, the photo and the search form sit
   side by side at the same height (columns 3:2), and the two paragraphs and the tip run full width under them, so the box is shorter and the text lines longer */
@media (min-width:1200px){[data-ps-placement^="discovercars-"]>p:nth-of-type(n+2){color:#444!important}}
@media (min-width:1500px){[data-ps-placement^="discovercars-"]{grid-template-columns:minmax(0,3fr) minmax(0,2fr);grid-template-rows:auto auto auto auto auto auto auto}
 [data-ps-placement^="discovercars-"]>h3{grid-column:1/-1;grid-row:1}
 [data-ps-placement^="discovercars-"]>.ps-dc-chips{grid-column:1/-1;grid-row:2;margin:0 0 16px!important}
 [data-ps-placement^="discovercars-"]>picture{grid-column:1;grid-row:3}
 [data-ps-placement^="discovercars-"]>.ps-dc-mount{grid-column:2;grid-row:3;margin-top:0}
 [data-ps-placement^="discovercars-"]>p:nth-of-type(1){grid-column:1;grid-row:4;margin:6px 0 10px!important}
 [data-ps-placement^="discovercars-"]>p:nth-of-type(2){grid-column:1/-1;grid-row:5}
 [data-ps-placement^="discovercars-"]>p:nth-of-type(3){grid-column:1/-1;grid-row:6}
 [data-ps-placement^="discovercars-"]>p:nth-of-type(4){grid-column:1/-1;grid-row:7;margin:6px 0 0!important}}
"""
