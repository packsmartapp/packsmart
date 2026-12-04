#!/usr/bin/env python3
"""
w93: the Pocket Guides in the trip planner's look (owner, 29 Nov 2026: "the planner design has gone to another level;
the Pocket Guides have to go up several notches to match, and connect back to the planner").

What it adds to each guide in ROLLOUT (public/<key>-pocket.html), all between markers so a re-run replaces it:
  * <style id="ps-pg-skin">: the planner's fonts (Fredoka headings, Nunito text, self-hosted in /fonts so they work
    offline), cream washi background, navy header with the yellow line, bold outlined cards and tiles in the planner's
    pastels, ticket-like terminal buttons, numbered steps in the planner's yellow, a white tab bar whose current tab
    sits on a yellow square.
  * <script id="ps-pg-icons">: swaps the emoji in tiles, the tab bar, the connecting button and a few labels for drawn
    icons in the planner's filled-outline style (the same family as the planner, Packy and Fuku). It watches the page,
    so tiles drawn later by the guide's own script are swapped too. An emoji with no drawing stays as it is.
  * A "Plan the rest of your trip" card at the end of the Find tab, after the on-the-spot help and any partner offer
    (D51: utility first): /japan-budget?src=pk_<key>, GA4 pg_planner (from = the guide key).
  * The two fonts in the guide's service worker shell, and its cache name moved on by one (once, when the fonts are
    first added) so phones that saved the guide pick up the new look and keep the fonts offline.

Run after the whole pocket chain (w44-w49, w55, w56, w57, w83):  python3 tools/w93_pocket_skin.py
Stops without writing if a guide is missing or a marker it needs is not found exactly once.
Fonts: public/fonts/fredoka-latin.woff2 and nunito-latin.woff2 (SIL Open Font License; OFL-*.txt beside them).
"""
import os, re, sys, json

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
ROLLOUT = [g["key"] for g in __import__("json").load(open(os.path.join(ROOT, "tools", "pocket_guides.json"), encoding="utf-8"))["guides"]]  # all guides (owner, 30 Nov, after Narita)
FONTS = ["/fonts/fredoka-latin.woff2", "/fonts/nunito-latin.woff2"]

O = 'stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'
def svg(body):
    return '<svg viewBox="0 0 64 64" aria-hidden="true">' + body + '</svg>'

# drawn icons in the planner's style, keyed by the emoji they replace
_w86 = open(os.path.join(ROOT, "tools", "w86_japan_budget.py"), encoding="utf-8").read()
_PI = json.loads(re.search(r"var ICON=window\.__ICON=(\{.*?\});\n", _w86).group(1))
CAR, RECEIPT_ICON = _PI["car"], _PI["receipt"]

ICONS = {
    "\U0001F4B4": svg('<circle cx="32" cy="32" r="22" fill="#ffd166" %s/><path d="M24 20l8 12 8-12M32 32v14M25 34h14M25 40h14" fill="none" %s/>' % (O, O)),  # yen
    "\U0001F35C": svg('<path d="M32 9c-5 0-8 3-11 9L10 40c-3 7 1 14 9 14h26c8 0 12-7 9-14L43 18c-3-6-6-9-11-9z" fill="#fff" %s/><rect x="22" y="37" width="20" height="15" rx="2" fill="#2b3242" %s/>' % (O, O)),  # food: onigiri
    "\U0001F6BB": svg('<rect x="9" y="9" width="46" height="46" rx="10" fill="#7cc4f5" %s/><circle cx="21" cy="20" r="3.6" fill="#fff" %s/><circle cx="43" cy="20" r="3.6" fill="#fff" %s/><path d="M21 26v20M43 26v8" fill="none" %s/><path d="M37 44l6-14 6 14z" fill="#fff" %s/><path d="M32 15v34" fill="none" %s/>' % (O, O, O, O, O, O)),  # toilets
    "♿": svg('<circle cx="33" cy="12" r="5" fill="#ffd166" %s/><path d="M33 19v16h12l5 12" fill="none" %s/><path d="M26 27a14 14 0 1 0 17 17" fill="none" %s/><path d="M33 27h9" fill="none" %s/>' % (O, O, O, O)),  # wheelchair
    "\U0001F9F3": svg('<rect x="12" y="18" width="40" height="38" rx="7" fill="#7cc4f5" %s/><path d="M24 18v-6a4 4 0 0 1 4-4h8a4 4 0 0 1 4 4v6M22 18v38M42 18v38" fill="none" %s/><circle cx="32" cy="34" r="5" fill="#ffd166" %s/>' % (O, O, O)),  # luggage
    "\U0001F37C": svg('<rect x="22" y="22" width="20" height="32" rx="6" fill="#fff" %s/><path d="M25 22v-5h14v5M29 17l1-7h4l1 7" fill="#ffd1dc" %s/><path d="M22 34h8M22 42h8" fill="none" %s/>' % (O, O, O)),  # baby bottle
    "\U0001F4F6": svg('<path d="M10 26a32 32 0 0 1 44 0M17 34a22 22 0 0 1 30 0M24 42a12 12 0 0 1 16 0" fill="none" %s/><circle cx="32" cy="50" r="4" fill="#00C9A7" %s/>' % (O, O)),  # wi-fi
    "ℹ️": svg('<circle cx="32" cy="32" r="22" fill="#7cc4f5" %s/><path d="M32 29v15" fill="none" %s/><circle cx="32" cy="21" r="2.6" fill="#1f2937"/>' % (O, O)),  # information
    "\U0001F3E5": svg('<path d="M32 54S10 41 10 25a11 11 0 0 1 22-5 11 11 0 0 1 22 5c0 16-22 29-22 29z" fill="#ff8fa3" %s/><path d="M32 26v14M25 33h14" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>' % O),  # feeling unwell
    "\U0001F48A": svg('<rect x="9" y="22" width="46" height="20" rx="10" fill="#fff" transform="rotate(-35 32 32)" %s/><path d="M32 32l-9 13a10 10 0 0 1-16-11l8-12z" fill="#ff8fa3" %s/>' % (O, O)),  # pharmacy
    "\U0001F50B": svg('<rect x="10" y="20" width="40" height="24" rx="6" fill="#fff" %s/><path d="M50 28h4v8h-4" fill="none" %s/><rect x="15" y="25" width="20" height="14" rx="2" fill="#00C9A7"/><path d="M30 25l-4 8h6l-4 7" fill="none" stroke="#1f2937" stroke-width="2.4" stroke-linejoin="round"/>' % (O, O)),  # charging
    "\U0001F64F": svg('<rect x="14" y="10" width="36" height="44" rx="5" fill="#b8e8d6" %s/><path d="M22 54V28a10 10 0 0 1 20 0v26" fill="#fff" %s/><path d="M14 46h36" fill="none" %s/>' % (O, O, O)),  # prayer room (mat)
    "\U0001F92B": svg('<path d="M12 26h9l12-10v32L21 38h-9z" fill="#e3dcf7" %s/><path d="M42 26l12 12M54 26L42 38" fill="none" %s/>' % (O, O)),  # quiet room
    "\U0001F6BF": svg('<path d="M14 14h18a10 10 0 0 1 10 10v2" fill="none" %s/><path d="M32 26h20a2 2 0 0 1 2 2v2H30v-2a2 2 0 0 1 2-2z" fill="#7cc4f5" %s/><path d="M35 38v4M42 38v6M49 38v4M38 48v4M46 48v4" fill="none" %s/>' % (O, O, O)),  # shower
    "\U0001F6AC": svg('<rect x="8" y="34" width="40" height="10" rx="3" fill="#fff" %s/><path d="M40 34v10" fill="none" %s/><path d="M54 32v12M48 28c0-6 6-6 6-12" fill="none" %s/>' % (O, O, O)),  # smoking area
    "\U0001F9F8": svg('<circle cx="32" cy="36" r="17" fill="#ffd166" %s/><circle cx="18" cy="19" r="6" fill="#ffd166" %s/><circle cx="46" cy="19" r="6" fill="#ffd166" %s/><circle cx="26" cy="33" r="2" fill="#1f2937"/><circle cx="38" cy="33" r="2" fill="#1f2937"/><path d="M28 41q4 3 8 0" fill="none" %s/>' % (O, O, O, O)),  # play area
    "\U0001F686": svg('<rect x="14" y="8" width="36" height="38" rx="9" fill="#7cc4f5" %s/><rect x="20" y="15" width="24" height="12" rx="3" fill="#fff" %s/><circle cx="24" cy="36" r="3" fill="#ffd166" %s/><circle cx="40" cy="36" r="3" fill="#ffd166" %s/><path d="M22 46l-6 10M42 46l6 10" fill="none" %s/>' % (O, O, O, O, O)),  # train
    "\U0001F4BB": svg('<rect x="13" y="14" width="38" height="26" rx="4" fill="#7cc4f5" %s/><path d="M8 48h48l-4-8H12z" fill="#fff" %s/>' % (O, O)),  # internet
    "➕": svg('<circle cx="32" cy="32" r="22" fill="#00C9A7" %s/><path d="M32 22v20M22 32h20" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>' % O),  # more
    "\U0001F501": svg('<path d="M14 28a14 14 0 0 1 14-14h18M40 8l6 6-6 6" fill="none" %s/><path d="M50 36a14 14 0 0 1-14 14H18M24 56l-6-6 6-6" fill="none" %s/>' % (O, O)),  # connecting
    "\U0001F4F2": svg('<rect x="18" y="6" width="28" height="52" rx="7" fill="#fff" %s/><path d="M26 13h12" fill="none" %s/><path d="M25 32l6 6 10-12" fill="none" stroke="#00C9A7" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' % (O, O)),  # save on phone
    "\U0001F4DE": svg('<path d="M18 10l8 2 4 10-6 5a30 30 0 0 0 13 13l5-6 10 4 2 8c-2 6-8 9-14 7A44 44 0 0 1 11 24c-2-6 1-12 7-14z" fill="#fff" %s/>' % O),  # call
    "\U0001F68C": svg('<rect x="10" y="12" width="44" height="34" rx="8" fill="#ffd166" %s/><rect x="16" y="18" width="32" height="12" rx="3" fill="#fff" %s/><circle cx="20" cy="50" r="4" fill="#fff" %s/><circle cx="44" cy="50" r="4" fill="#fff" %s/>' % (O, O, O, O)),  # bus
    "\U0001F4F1": svg('<rect x="18" y="6" width="28" height="52" rx="7" fill="#fff" %s/><path d="M26 13h12" fill="none" %s/><rect x="23" y="20" width="18" height="24" rx="3" fill="#7cc4f5"/>' % (O, O)),  # phone / SIM
    "\U0001F4E6": svg('<path d="M10 22l22-10 22 10v24L32 56 10 46z" fill="#f4d7a6" %s/><path d="M10 22l22 10 22-10M32 32v24" fill="none" %s/>' % (O, O)),  # parcel: luggage delivery
    "\U0001F697": CAR,  # car
    "\U0001F9FE": RECEIPT_ICON,  # receipt
    "\u23F0": svg('<circle cx="32" cy="35" r="20" fill="#fff" %s/><path d="M32 24v12l8 5" fill="none" %s/><path d="M14 16l7-5M50 16l-7-5" fill="none" %s/>' % (O, O, O)),  # clock
    "\U0001F6AA": svg('<rect x="16" y="8" width="32" height="48" rx="3" fill="#b8e8d6" %s/><circle cx="40" cy="33" r="2.6" fill="#1f2937"/><path d="M10 56h44" fill="none" %s/>' % (O, O)),  # exit / door
    "\U0001F3AB": _PI["ticket"],  # ticket
    "\U0001F689": svg('<rect x="16" y="6" width="32" height="34" rx="8" fill="#7cc4f5" %s/><rect x="21" y="12" width="22" height="10" rx="2" fill="#fff" %s/><circle cx="24" cy="31" r="2.6" fill="#ffd166" %s/><circle cx="40" cy="31" r="2.6" fill="#ffd166" %s/><path d="M8 50h48M8 57h48M22 40l-6 10M42 40l6 10" fill="none" %s/>' % (O, O, O, O, O)),  # station
    "\U0001F9ED": svg('<circle cx="32" cy="32" r="22" fill="#fff" %s/><path d="M32 14l6 18-6 18-6-18z" fill="#ff8fa3" %s/><path d="M32 32l6 0" fill="none"/><circle cx="32" cy="32" r="2.4" fill="#1f2937"/>' % (O, O)),  # compass: which side
    "\U0001F685": svg('<path d="M6 40c0-10 10-18 26-18h10c10 0 16 6 16 12v6z" fill="#fff" %s/><path d="M6 40h52v4a4 4 0 0 1-4 4H10a4 4 0 0 1-4-4z" fill="#7cc4f5" %s/><path d="M30 28h14" fill="none" %s/><path d="M8 56h48" fill="none" %s/>' % (O, O, O, O)),  # bullet train
    "\u2708\uFE0F": _PI["plane"],
    "\U0001F684": None,  # set below to the bullet train
    "\u23F1\uFE0F": svg('<circle cx="32" cy="36" r="20" fill="#fff" %s/><path d="M32 26v10l7 5M26 8h12M32 8v8" fill="none" %s/>' % (O, O)),  # times
    "\U0001F552": svg('<circle cx="32" cy="32" r="22" fill="#fff" %s/><path d="M32 20v12h10" fill="none" %s/>' % (O, O)),  # hours
    "\U0001F687": svg('<rect x="14" y="8" width="36" height="38" rx="9" fill="#ffd1dc" %s/><rect x="20" y="15" width="24" height="12" rx="3" fill="#fff" %s/><path d="M24 40V32l8 6 8-6v8" fill="none" %s/><path d="M22 46l-6 10M42 46l6 10" fill="none" %s/>' % (O, O, O, O)),  # metro
    "\U0001F6B6": svg('<circle cx="34" cy="11" r="5" fill="#ffd166" %s/><path d="M32 20l-6 16 8 6v14M32 20l10 12 8 2M28 30l-10 6M26 40l-6 16" fill="none" %s/>' % (O, O)),  # walk
    "\U0001F6C4": _PI["bag"],  # baggage claim
    "\u2668\uFE0F": svg('<path d="M10 44c0 6 10 10 22 10s22-4 22-10" fill="#7cc4f5" %s/><path d="M22 36c-4-5 4-9 0-15M32 36c-4-5 4-9 0-15M42 36c-4-5 4-9 0-15" fill="none" stroke="#ff8fa3" stroke-width="3.4" stroke-linecap="round"/>' % O),  # hot spring
    "\u2744\uFE0F": svg('<path d="M32 8v48M11 20l42 24M11 44l42-24M26 12l6 6 6-6M26 52l6-6 6 6" fill="none" stroke="#3f8fd1" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>'),  # snow
    "\U0001F338": svg('<g fill="#ffd1dc" %s><circle cx="32" cy="16" r="9"/><circle cx="47" cy="27" r="9"/><circle cx="41" cy="45" r="9"/><circle cx="23" cy="45" r="9"/><circle cx="17" cy="27" r="9"/></g><circle cx="32" cy="32" r="5" fill="#ffd166" %s/>' % (O, O)),  # cherry blossom
    "\u26A0\uFE0F": svg('<path d="M32 8l25 44H7z" fill="#ffd166" %s/><path d="M32 24v14" fill="none" %s/><circle cx="32" cy="45" r="2.6" fill="#1f2937"/>' % (O, O)),  # warning
    "\U0001F4B3": svg('<rect x="8" y="16" width="48" height="32" rx="6" fill="#7cc4f5" %s/><path d="M8 26h48" fill="none" %s stroke-width="5"/><path d="M16 38h12" fill="none" %s/>' % (O, O.replace('stroke-width="3" ', ''), O)),  # card
    "\U0001F695": _PI["taxi"],
    "\U0001F3D4\uFE0F": _PI["mount"],
    "\U0001F3E8": _PI["hotel"],
    "\u26F7\uFE0F": svg('<path d="M8 50l44-24M14 56l44-24" fill="none" %s/><circle cx="40" cy="14" r="5" fill="#ffd166" %s/><path d="M38 20l-8 12 8 6M30 32l-6 6" fill="none" %s/>' % (O, O, O)),  # ski
    # Miyajima (w94, 30 Nov 2026): ferry, torii, night, deer, tide, ropeway, high-speed boat
    "\u26F4\uFE0F": svg('<path d="M8 38h48l-6 12H14z" fill="#7cc4f5" %s/><rect x="18" y="24" width="26" height="14" rx="3" fill="#fff" %s/><path d="M25 24v-8h12v8" fill="#ffd166" %s/><path d="M24 31h4M34 31h4" fill="none" %s/><path d="M6 57q6-4 12 0t12 0 12 0 12 0" fill="none" %s/>' % (O, O, O, O, O)),  # ferry
    "\u26E9\uFE0F": svg('<path d="M5 11q27 9 54 0l-2 8q-25 7-50 0z" fill="#ff7a59" %s/><rect x="12" y="25" width="40" height="6" rx="2" fill="#ff7a59" %s/><rect x="17" y="19" width="8" height="38" rx="2" fill="#ff7a59" %s/><rect x="39" y="19" width="8" height="38" rx="2" fill="#ff7a59" %s/>' % (O, O, O, O)),  # torii
    "\U0001F319": svg('<path d="M38 8a24 24 0 1 0 18 38A20 20 0 0 1 38 8z" fill="#ffd166" %s/><circle cx="50" cy="14" r="2.4" fill="#1f2937"/>' % O),  # night: last boats, light-up
    "\U0001F98C": svg('<path d="M24 20l-4-10M22 14l-7-1M40 20l4-10M42 14l7-1" fill="none" %s/><path d="M20 28c0-6 6-8 12-8s12 2 12 8c0 10-6 26-12 26s-12-16-12-26z" fill="#f4d7a6" %s/><path d="M20 27l-9-3 5 8M44 27l9-3-5 8" fill="#f4d7a6" %s/><circle cx="27" cy="33" r="2.4" fill="#1f2937"/><circle cx="37" cy="33" r="2.4" fill="#1f2937"/><ellipse cx="32" cy="48" rx="3.6" ry="2.6" fill="#1f2937"/>' % (O, O, O)),  # deer
    "\U0001F30A": svg('<path d="M6 42c8-16 20-22 32-19-8 4-10 12-4 16 6 4 14 0 18-6 4 8 2 15-4 21H6z" fill="#7cc4f5" %s/><path d="M6 56h52" fill="none" %s/>' % (O, O)),  # tide
    "\U0001F6A1": svg('<path d="M4 10l56 10" fill="none" %s/><path d="M32 15v10" fill="none" %s/><rect x="16" y="25" width="32" height="29" rx="7" fill="#ffd1dc" %s/><rect x="21" y="31" width="22" height="11" rx="2" fill="#fff" %s/>' % (O, O, O, O)),  # ropeway
    "\U0001F6A4": svg('<path d="M6 38h52l-8 12H16z" fill="#fff" %s/><path d="M20 38l7-11h14l5 11" fill="#7cc4f5" %s/><path d="M6 57q6-4 12 0t12 0 12 0 12 0" fill="none" %s/>' % (O, O, O)),  # high-speed boat
    # Hiroshima Station (w95, 30 Nov 2026): tram, dove (Peace Park), museum
    "\U0001F68A": svg('<path d="M24 10l8-5 8 5" fill="none" %s/><rect x="16" y="10" width="32" height="38" rx="8" fill="#7ddca8" %s/><rect x="21" y="16" width="22" height="6" rx="2" fill="#ffd166" %s/><rect x="20" y="26" width="24" height="10" rx="3" fill="#fff" %s/><path d="M16 40h32" fill="none" %s/><circle cx="23" cy="44" r="2" fill="#1f2937"/><circle cx="41" cy="44" r="2" fill="#1f2937"/><path d="M22 48l-5 8M42 48l5 8M8 57h48" fill="none" %s/>' % (O, O, O, O, O, O)),  # tram
    "\U0001F54A\uFE0F": svg('<path d="M8 34c10 0 16-4 22-12 2 8 8 12 16 12l10-6-2 10c-4 8-12 12-22 12H20z" fill="#fff" %s/><path d="M30 22c-2-8 2-14 10-16-1 6 0 12 6 18" fill="#dff7f0" %s/><circle cx="50" cy="30" r="1.8" fill="#1f2937"/><path d="M20 50l-6 6M28 50l-2 7" fill="none" %s/>' % (O, O, O)),  # dove: Peace Park
    "\U0001F3DB\uFE0F": svg('<path d="M8 22L32 8l24 14z" fill="#ffd1dc" %s/><rect x="10" y="22" width="44" height="5" rx="1" fill="#fff" %s/><path d="M15 27v20M25 27v20M39 27v20M49 27v20" fill="none" %s/><rect x="8" y="47" width="48" height="7" rx="2" fill="#fff" %s/>' % (O, O, O, O)),  # museum
    # Hakata Station (w98, 30 Nov 2026): a red paper lantern (yatai), a police car (police box)
    "\U0001F3EE": svg('<path d="M32 4v6" fill="none" %s/><rect x="24" y="10" width="16" height="5" rx="1" fill="#1f2937"/><ellipse cx="32" cy="34" rx="17" ry="20" fill="#ff6b6b" %s/><path d="M16 28h32M15 36h34M18 44h28" fill="none" %s/><rect x="24" y="53" width="16" height="5" rx="1" fill="#1f2937"/><path d="M32 58v4" fill="none" %s/>' % (O, O, O, O)),  # lantern
    "\U0001F693": svg('<path d="M8 40l6-14h36l6 14v10H8z" fill="#fff" %s/><path d="M18 26l4-8h20l4 8" fill="#7cc4f5" %s/><rect x="27" y="10" width="10" height="6" rx="2" fill="#ff6b6b" %s/><circle cx="19" cy="50" r="5" fill="#1f2937"/><circle cx="45" cy="50" r="5" fill="#1f2937"/><path d="M8 38h48" fill="none" %s/>' % (O, O, O, O)),  # police
    # Kanazawa Station (w109, 1 Dec 2026): a pine with yukitsuri ropes (Kenrokuen, the Sights tab), a castle, gold leaf
    "\U0001F333": svg('<path d="M32 6v10" fill="none" %s/><path d="M32 6L10 30M32 6L54 30M32 6L20 34M32 6L44 34" fill="none" stroke="#c8922a" stroke-width="2" stroke-linecap="round"/><path d="M32 14l-18 16h10l-12 12h40L40 30h10z" fill="#7ddca8" %s/><rect x="28" y="42" width="8" height="14" rx="2" fill="#c8922a" %s/><path d="M14 57h36" fill="none" %s/>' % (O, O, O, O)),  # pine with yukitsuri
    "\U0001F3EF": svg('<path d="M14 24l18-12 18 12z" fill="#7cc4f5" %s/><rect x="18" y="24" width="28" height="10" fill="#fff" %s/><path d="M10 38l22-8 22 8z" fill="#7cc4f5" %s/><rect x="16" y="38" width="32" height="12" fill="#fff" %s/><rect x="10" y="50" width="44" height="7" rx="1" fill="#d9d2c3" %s/><rect x="29" y="42" width="6" height="8" fill="#1f2937"/>' % (O, O, O, O, O)),  # castle
    "\u2728": svg('<path d="M28 8l5 15 15 5-15 5-5 15-5-15-15-5 15-5z" fill="#ffd166" %s/><path d="M48 38l2.5 7 7 2.5-7 2.5-2.5 7-2.5-7-7-2.5 7-2.5z" fill="#ffd166" %s/>' % (O, O)),  # gold leaf
    # Takayama Station (w111, 1 Dec 2026): a thatched gassho house (Hida no Sato), a plate (Hida beef), a bow (the old town's rules)
    "\U0001F3E0": svg('<path d="M32 6L6 40h52z" fill="#f4d7a6" %s/><path d="M20 24h24M14 32h36" fill="none" %s/><rect x="14" y="40" width="36" height="16" fill="#fff" %s/><rect x="28" y="44" width="8" height="12" fill="#c8922a" %s/>' % (O, O, O, O)),  # thatched house
    "\U0001F37D\uFE0F": svg('<ellipse cx="32" cy="36" rx="20" ry="18" fill="#fff" %s/><ellipse cx="32" cy="36" rx="11" ry="9" fill="#ffd1dc" %s/><path d="M6 14v14M3 14v8a3 3 0 0 0 6 0v-8M58 14c-4 2-5 8-5 14h5v22" fill="none" %s/>' % (O, O, O)),  # plate
    "\U0001F647": svg('<circle cx="22" cy="24" r="8" fill="#ffd166" %s/><path d="M28 28c8-2 16 0 22 6v22H26c0-10 0-18 2-28z" fill="#7cc4f5" %s/><path d="M14 56h44" fill="none" %s/>' % (O, O, O)),  # bow: manners
    # tab bar
    "\U0001F50D": svg('<circle cx="27" cy="27" r="15" fill="#dff7f0" %s/><path d="M38 38l14 14" fill="none" %s stroke-width="5"/>' % (O, O.replace('stroke-width="3" ', ''))),
    "\U0001F5FA️": svg('<path d="M8 16l15-6 18 6 15-6v38l-15 6-18-6-15 6z" fill="#b8e8d6" %s/><path d="M23 10v38M41 16v38" fill="none" %s/>' % (O, O)),
    "\U0001F6EC": svg('<path d="M8 22l10 2 8 8 18-2c5-.5 8 1.5 8 4s-3 4-8 4H22l-8-10z" fill="#7cc4f5" %s/><path d="M8 54h48" fill="none" %s/><path d="M32 42v8M28 46l4 4 4-4" fill="none" %s/>' % (O, O, O)),
    "\U0001F6EB": svg('<path d="M8 40l9-3 9 3 17-9c4-2 8-2 9 0s-1 5-5 7L22 50l-9-2z" fill="#7cc4f5" %s/><path d="M8 56h48" fill="none" %s/><path d="M46 14v10M42 18l4-4 4 4" fill="none" %s/>' % (O, O, O)),
    "\U0001F64B": svg('<circle cx="32" cy="32" r="22" fill="#ffd1dc" %s/><path d="M26 26a6 6 0 1 1 9 5c-2 1.2-3 2.5-3 5" fill="none" %s/><circle cx="32" cy="44" r="2.4" fill="#1f2937"/>' % (O, O)),
}

SKIN = """<!-- ps-pg-skin -->
<style id="ps-pg-skin">
@font-face{font-family:"Fredoka";font-style:normal;font-weight:300 700;font-display:swap;src:url(/fonts/fredoka-latin.woff2) format("woff2")}
@font-face{font-family:"Nunito";font-style:normal;font-weight:200 1000;font-display:swap;src:url(/fonts/nunito-latin.woff2) format("woff2")}
body{font-family:"Nunito",-apple-system,"Segoe UI",Roboto,sans-serif!important;color:#1f2937;background:#FBF7EF url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='28' height='14'%3E%3Cpath d='M0 14a14 14 0 0 1 28 0M7 14a7 7 0 0 1 14 0' fill='none' stroke='%23ebe1cd' stroke-width='1'/%3E%3C/svg%3E")!important}
.top strong,.card h2,.tcard h3,.sheet h2,.seg-h,.sec-h,.tile .tx,.tile .tx b,.stp b,.conn b,.inst-strip b,#psPlan b,.seg button b,.badge,.heroline .big2{font-family:"Fredoka","Nunito",sans-serif!important;font-weight:600!important;letter-spacing:.005em}
.top{background:#141a33!important;border-bottom:4px solid #FACC15!important}
.top strong{font-size:1.25rem!important}
.top .by{color:#C9D1F0!important}.top .by.sv{color:#FDE68A!important}
.status{background:rgba(255,255,255,.12)!important;color:#fff!important}
.status.saved{background:#00C9A7!important;color:#0f2f26!important}
.status.off{background:#FACC15!important;color:#3a2a00!important}
.inst-strip{margin:12px 14px 0!important;width:calc(100% - 28px)!important;background:#fff!important;border:2px solid #1f2937!important;border-radius:18px!important;box-shadow:0 3px 0 #1f2937!important;color:#1f2937!important}
.inst-strip .go{background:#FACC15!important;color:#1f2937!important;border:2px solid #1f2937!important;border-radius:12px!important}
.inst-strip .ico svg{width:34px;height:34px}
.seg-h{font-size:1.08rem!important;color:#1f2937!important}
.seg button,.seg2 button{border:2px solid #1f2937!important;border-radius:16px!important;background:#fff!important;color:#1f2937!important;box-shadow:0 3px 0 #1f2937!important}
.seg button small{text-transform:uppercase;letter-spacing:.06em;color:#5a6378!important}
.seg button[aria-pressed="true"],.seg2 button[aria-pressed="true"]{background:#141a33!important;color:#fff!important;box-shadow:0 3px 0 #FACC15!important}
.seg button[aria-pressed="true"] small{color:#C9D1F0!important}
.conn{background:#fff!important;border:2px solid #1f2937!important;border-radius:18px!important;box-shadow:0 3px 0 #1f2937!important}
.conn .ic svg{width:34px;height:34px}
/* 4 Dec 2026 (owner): room between the terminal buttons' shadow and the connecting button below them (Narita, Haneda) */
.seg+.conn{margin-top:14px!important}
/* 4 Dec 2026 (owner, option B): the WhatsApp pill drawn like the tiles, white with the dark outline, only the icon in green */
.wa{background:#fff!important;color:#1f2937!important;border:2px solid #1f2937;box-shadow:0 3px 0 #1f2937!important;height:48px!important;font-family:"Fredoka","Nunito",sans-serif!important;font-weight:600!important;font-size:1.02rem!important}
.wa svg path:first-child{stroke:#128C7E}.wa svg path+path{fill:#128C7E}
.wa:active{transform:translateY(2px);box-shadow:0 1px 0 #1f2937!important}
.tiles .tile:not(.more){border:2px solid #1f2937!important;border-radius:20px!important;box-shadow:0 3px 0 #1f2937!important;background:#fff!important}
.tiles.pane .tile:not(.more){flex-direction:column!important;align-items:flex-start!important;gap:8px!important;padding:12px!important;min-height:96px!important}
.tiles.pane .tile:not(.more).c0,.tiles .tile.c0{background:#DFF7F0!important}
.tiles.pane .tile:not(.more).c1,.tiles .tile.c1{background:#FFE4EA!important}
.tiles.pane .tile:not(.more).c2,.tiles .tile.c2{background:#E3F1FC!important}
.tile .ic{background:#fff!important;border:2px solid #1f2937!important;border-radius:13px!important;width:46px!important;height:46px!important;padding:4px;display:flex!important;align-items:center;justify-content:center}
.tile .ic svg,.cats .ci svg{width:100%;height:100%;display:block}
.tiles.pane .tile:not(.more) .tx{font-size:1.06rem!important;line-height:1.15!important}
.tiles .tile.more{border:2px dashed #1f2937!important;background:#fff!important;color:#1f2937!important}
.tiles .tile.more .ic{background:none!important;border:0!important}
.card{border:2px solid #1f2937!important;border-radius:20px!important;box-shadow:0 3px 0 #1f2937}
.quiet .card.slim{box-shadow:none;border-color:#e7dfcf!important;background:#fff!important}
.tcard{border:2px solid #1f2937!important;box-shadow:0 3px 0 #1f2937!important}
.badge{border:2px solid #1f2937;box-shadow:none!important}
.stp{border:2px solid #1f2937!important;border-radius:18px!important;box-shadow:0 3px 0 #1f2937!important}
.stp .n{background:#FFF3C4!important;color:#7a4b00!important;border:2px solid #1f2937;font-family:"Fredoka",sans-serif}
.stp[aria-pressed="true"]{background:#DFF7F0!important}
.stp[aria-pressed="true"] .n{background:#00C9A7!important;color:#fff!important}
.heroline{background:#141a33!important;border-bottom:3px solid #FACC15}
.heroline .big2{color:#FACC15!important}
.cats button{border:2px solid #1f2937!important;background:#fff!important;color:#1f2937!important}
.cats button[aria-pressed=true]{background:#141a33!important;color:#fff!important}
.cats .ci{width:26px;height:26px;display:block}
.sheet{font-family:"Nunito",sans-serif}
.stn>span,.tlink>span:first-child{display:inline-flex;vertical-align:-6px}.stn>span svg,.tlink>span:first-child svg{width:24px;height:24px}
a.num .ni svg{width:34px;height:34px;display:block}
.tabs{border-top:2px solid #1f2937!important;box-shadow:none!important}
.tabs button{color:#5a6378!important;font-weight:800!important}
.tabs button span{display:flex;align-items:center;justify-content:center;width:36px;height:32px;border-radius:11px;padding:2px}
.tabs button span svg{width:28px;height:28px}
.tabs button[aria-selected="true"]{color:#1f2937!important}
.tabs button[aria-selected="true"] span{background:#FACC15}
.tabs button[aria-selected="true"]::before{display:none}
#psPlan{display:flex;align-items:center;gap:12px;margin:16px 0 4px;padding:12px 14px;border:2px dashed #1f2937;border-radius:20px;background:#fff;color:#1f2937;text-decoration:none}
#psPlan .pi{flex:none;width:44px;height:44px;border-radius:12px;background:#FFE4EA;padding:6px}
#psPlan .pi svg{width:100%;height:100%;display:block}
#psPlan b{display:block;font-size:1.02rem;line-height:1.15}
#psPlan small{display:block;font-size:.8rem;color:#5a6378;margin-top:2px;line-height:1.3}
#psPlan i{margin-left:auto;flex:none;font-style:normal;font:800 .8rem "Nunito",sans-serif;background:#141a33;color:#fff;border-radius:11px;padding:8px 10px;white-space:nowrap}
</style>
<!-- /ps-pg-skin -->
"""

ICON_JS = """<!-- ps-pg-icons -->
<script id="ps-pg-icons">(function(){var M=%%MAP%%;
function swap(el){if(!el||el.getAttribute('data-ic')||el.closest('#askTiles,.cats'))return;var t=(el.textContent||'').trim();if(M[t]){el.innerHTML=M[t];el.setAttribute('data-ic','1');}}
function run(root){[].forEach.call((root||document).querySelectorAll('.tile .ic,.conn .ic,.tabs button>span,.inst-strip .ico,a.num .ni,.tlink>span:first-child,.stn>span'),swap);}
run();if('MutationObserver' in window)new MutationObserver(function(){run();}).observe(document.body,{childList:true,subtree:true});})();</script>
<!-- /ps-pg-icons -->
"""

def plan_card(key):
    return ('<!-- ps-pg-plan -->\n<a id="psPlan" href="/japan-budget?src=pk_%s" onclick="try{if(window.pgTrack)pgTrack(\'pg_planner\',{from:\'%s\'});}catch(e){}">'
            '<span class="pi" aria-hidden="true">%%RECEIPT%%</span><span><b>Plan the rest of your trip</b><small>What Japan will cost: rail pass, hotels, theme parks</small></span><i>Trip planner &rarr;</i></a>\n<!-- /ps-pg-plan -->\n' % (key, key))

import json
_src = open(os.path.join(ROOT, "tools", "w86_japan_budget.py"), encoding="utf-8").read()
RECEIPT = json.loads(re.search(r"var ICON=window\.__ICON=(\{.*?\});\n", _src).group(1))["receipt"]
ICONS["\U0001F684"] = ICONS["\U0001F685"]
MAPJS = json.dumps(ICONS, ensure_ascii=False).replace("</", "<\\/")

BLOCKS = [re.compile(r"<!-- ps-pg-skin -->.*?<!-- /ps-pg-skin -->\n", re.S),
          re.compile(r"<!-- ps-pg-icons -->.*?<!-- /ps-pg-icons -->\n", re.S),
          re.compile(r"<!-- ps-pg-plan -->.*?<!-- /ps-pg-plan -->\n", re.S)]

plans, problems = {}, []
for key in ROLLOUT:
    page = os.path.join(PUB, key + "-pocket.html")
    sw = os.path.join(PUB, key + "-sw.js")
    if not (os.path.exists(page) and os.path.exists(sw)):
        problems.append(key + " (missing page or service worker)"); continue
    s0 = s = open(page, encoding="utf-8").read()
    for b in BLOCKS:
        s = b.sub("", s)
    anchor = '<div id="sponsor" hidden></div>\n'
    if s.count(anchor) != 1 or s.count("</head>") != 1 or s.count("</body>") != 1:
        problems.append(key + " (anchor)"); continue
    s = s.replace("</head>", SKIN + "</head>", 1)
    s = s.replace(anchor, anchor + plan_card(key).replace("%RECEIPT%", RECEIPT), 1)
    s = s.replace("</body>", ICON_JS.replace("%%MAP%%", MAPJS) + "</body>", 1)
    w0 = w = open(sw, encoding="utf-8").read()
    m = re.search(r"var SHELL=\[(.*?)\];", w)
    v = re.search(r"var V='" + re.escape(key) + r"-pocket-v(\d+)';", w)
    if not m or not v:
        problems.append(key + " (service worker shell or version)"); continue
    if FONTS[0] not in m.group(1):   # first run on this guide: add the fonts and move the cache on by one
        w = w.replace(m.group(0), "var SHELL=[" + m.group(1) + "," + ",".join("'%s'" % f for f in FONTS) + "];", 1)
        w = w.replace(v.group(0), "var V='%s-pocket-v%d';" % (key, int(v.group(1)) + 1), 1)
    # the page asks the cache for the same name as the service worker, or the pill never says "Ready offline" (fixed 30 Nov 2026:
    # the first runs moved only the service worker on, so every guide checked for an older cache name)
    vnow = re.search(r"var V='" + re.escape(key) + r"-pocket-v(\d+)';", w).group(1)
    s, nfix = re.subn(r"caches\.has\('" + re.escape(key) + r"-pocket-v\d+'\)", "caches.has('%s-pocket-v%s')" % (key, vnow), s)
    if not nfix:
        problems.append(key + " (cache check in the page)"); continue
    if s != s0: plans[page] = s
    if w != w0: plans[sw] = w
if problems:
    sys.exit("w93 aborted, nothing written: " + "; ".join(problems))
for path, s in plans.items():
    open(path, "w", encoding="utf-8").write(s)
print("w93 done. Planner look on %d Pocket Guide(s): %s; %d file(s) changed." % (len(ROLLOUT), ", ".join(ROLLOUT), len(plans)))
