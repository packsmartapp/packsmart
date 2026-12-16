#!/usr/bin/env python3
"""
w207: the Suvarnabhumi Airport (BKK) Pocket Guide, /bkk-pocket (16 Dec 2026, B307, owner: "Next big thing is the Pocket
Guides for Thailand ... Start Suvarnabhumi first"). The first Pocket Guide outside Japan.

Writes public/bkk-pocket.html, public/bkk-sw.js (cache bkk-pocket-vN, network-first, like the Japan guides) and
public/bkk-pocket.webmanifest. The icons public/images/bkk-icon-{192,512,maskable-512}.png and bkk-apple-touch-180.png
are drawn once by tools/bkk_icons.mjs (run it only to change the icon).

Facts only from docs/research/thailand/suvarnabhumi-sources.md (inside the terminal), bangkok-airports-sources.md
(into town), entry-sources.md (the Digital Arrival Card) and money-safety-sources.md (emergency numbers); every
source named in plain text with its read date, never linked (D59). No prices in the body except the official fares
and fees the notes quote with their source (D64: taxi surcharge, limousine "from" fares, luggage storage).
Utility first (D51): arrival, into town, cash and SIM, help, leaving and connecting, Thai words; partner offers
(eSIM, luggage storage in the city) only after the facts, labelled "(partner link)".

Not in tools/pocket_guides.json on purpose: a dozen Japan scripts read that registry (the Japan hub, the trip picker,
the Japan articles block, the w93 skin). The guide has its own Thai look (Fredoka and Nunito from /fonts, Thai red
and gold, Chang the elephant). The /thailand hub links it (w205).

Run: python3 tools/w207_bkk_pocket.py, then w200, w137, w97, w72. Bump V below when the page changes shape.
"""
import html
import json
import os
import re
import sys

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
sys.path.insert(0, os.path.join(ROOT, "tools"))
import tile_icons  # noqa: E402

W = "w207"
V = "bkk-pocket-v1"
KEY, PAGE = "bkk", "/bkk-pocket"
CHECKED = "16 December 2026"
NAME = "Suvarnabhumi Airport Pocket Guide"
DESC = ("Suvarnabhumi Airport (BKK) in your pocket, offline: arrival steps, the train, taxi and bus into Bangkok, "
        "ATMs, money exchange and SIM cards, Wi-Fi, help and connecting flights. By PackSmart.")
ESIM = "https://airalo.tpx.li/zN9sG7t2"            # the Thailand eSIM page (same link as the /thailand hub)
BAGS = "https://radicalstorage.tpx.li/Tdcc7HEY"    # luggage storage in Bangkok (the Thailand guide's link)
ICONS = ["bkk-icon-192.png", "bkk-icon-512.png", "bkk-icon-maskable-512.png", "bkk-apple-touch-180.png"]
NOTES = ["suvarnabhumi-sources.md", "bangkok-airports-sources.md", "entry-sources.md", "money-safety-sources.md"]


def die(msg):
    sys.exit("%s: %s" % (W, msg))


for ic in ICONS:
    if not os.path.exists(os.path.join(PUB, "images", ic)):
        die("icon missing: public/images/%s (run node tools/bkk_icons.mjs)" % ic)
NOTE_TEXT = ""
for n in NOTES:
    p = os.path.join(ROOT, "docs", "research", "thailand", n)
    if not os.path.exists(p):
        die("research note missing: " + n)
    NOTE_TEXT += open(p, encoding="utf-8").read()

# every fact the guide states, as it appears in the notes: the build stops if a note no longer says it
MUST = ["Belts 1 to 4 are for domestic flights, 5 to 23 for international", "Level B2 and take the APM",
        "SCB) at Entrances 3, 4, 7 and 8", "\"AOT Airport Free Wi-Fi by NT\"", "use it for 60 minutes",
        "100 baht a piece for 24 hours", "02 132 7777", "behind Row Q, Floor 6", "Level 4, Gate 2, in front of Row C",
        "Level 2, Concourse C", "200 cigarettes", "1 litre of alcohol", "20,000 baht", "1722", "1672",
        "Level B1 of the main terminal, 05:30 to 24:00", "between Gates 4 and 7 (inner curb)", "Level 1, Gate 4 (outer curb)",
        "Level 2, Gate 3 (inner curb)", "Gate 7 (inner curb)", "05:00 to 24:00, every 30 minutes", "within 3 days",
        "tdac.immigration.go.th", "\"Tourist police: 1155\"", "\"Ambulance: 1669\"", "\"Police: 191\"",
        "56 x 40 x 23 cm", "at least 45 minutes", "AIS", "TRUE", "Muslim prayer rooms", "1164", "02-134-0400",
        "THB 50 airport surcharge", "AION eco sedan THB 550", "luxury sedan THB 1,300"]
_flat = re.sub(r"\s+", " ", NOTE_TEXT)
for m in MUST:
    if m not in _flat:
        die("the notes no longer say: " + m)

D = tile_icons.DRAW


def ic(name):
    return '<i class="ic" aria-hidden="true">%s</i>' % D[name]


def card(icon, title, body, cls=""):
    return '<section class="card%s"><h2>%s<span>%s</span></h2>%s</section>' % (cls, ic(icon), title, body)


def src_line(t):
    return '<p class="src">%s</p>' % t


def ul(items):
    return "<ul>" + "".join("<li>%s</li>" % x for x in items) + "</ul>"


def tel(num, label):
    n = re.sub(r"[^\d+]", "", num)
    return '<a class="tel" href="tel:%s"><b>%s</b><span>%s</span></a>' % (n, html.escape(num), label)


def partner(href, title, line, place):
    return ('<a class="pl" href="%s" target="_blank" rel="nofollow noopener sponsored" data-ps-placement="%s">'
            '<b>%s</b><span>%s</span><em>(partner link)</em></a>' % (href, place, title, line))


# ---------------------------------------------------------------- the tabs
ARRIVE = "".join([
    '<div class="lead"><b>Landed?</b> Follow the steps in order. Everything here works without signal once this page is saved on your phone.</div>',
    card("passport", "Before immigration: the Digital Arrival Card", ul([
        "Every non-Thai visitor fills in the <b>Thailand Digital Arrival Card (TDAC)</b> online, <b>within 3 days before arrival</b>. It is <b>free</b>.",
        "Only on the Immigration Bureau's own site, <b>tdac.immigration.go.th</b>. Be careful of sites that charge a fee.",
        "It is not a visa. Staying airside on a connection? You do not need one.",
        "Not done yet? It can be completed right up until you reach immigration."]) +
        src_line("Royal Thai Embassies (Washington, Buenos Aires, Dubai, Manama), read 16 December 2026.")),
    card("list", "Your arrival in 5 steps", '<ol class="steps">'
        "<li><b>Passport control</b> on Level 2. Automatic gates are for Thai, Singaporean and Hong Kong passports; a priority lane for seniors (70+), pregnant travellers, infants and passengers with disabilities.</li>"
        "<li><b>Health and quarantine</b> checks, then on to the bags.</li>"
        "<li><b>Baggage claim</b>: belts 5 to 23 are international, 1 to 4 domestic. A bag missing? Thai Airways' desk is near belt 5, Bangkok Flight Services near belt 22.</li>"
        "<li><b>Customs</b>: green line if you have nothing to declare, red line if you do (allowances in the Leaving tab).</li>"
        "<li><b>Out to the arrival hall</b>: SIM cards, cash and the way into town are all on the next tabs.</li></ol>" +
        src_line("Airports of Thailand, \"Arrival Procedure (Main Terminal)\", read 16 December 2026.")),
    card("train", "Landed at a gate starting with S?", "<p>Gates S101 to S128 are in the <b>SAT-1</b> satellite building. "
        "Go down to <b>Level B2</b> and take the <b>APM train</b> to the main terminal, then up to the arrival hall on Level 2 for immigration and your bags.</p>" +
        src_line("Airports of Thailand, SAT-1 arrival and transfer pages, read 16 December 2026.")),
    card("wifi", "Free Wi-Fi", "<p>Network <b>AOT Airport Free Wi-Fi by NT</b>. Enter your email and accept the terms: <b>60 minutes</b> of internet. "
        "Airports of Thailand advises against banking on public Wi-Fi.</p>" +
        src_line("Airports of Thailand, \"Free Wi-Fi Access\", read 16 December 2026.")),
])

TOWN = "".join([
    '<div class="lead"><b>Into Bangkok.</b> The official ways, from Airports of Thailand. Taxis, buses and fares change: check at the counter.</div>',
    card("train", "Airport Rail Link (train)", ul([
        "Station on <b>Level B1</b> of the main terminal, under the arrival hall.",
        "Open <b>05:30 to 24:00</b>.",
        "Fares, frequency and the last train: ask at the station."]) +
        src_line("Airports of Thailand, \"Ways to transport TO - FROM Suvarnabhumi Airport\", read 16 December 2026.")),
    card("car", "Public taxi", ul([
        "<b>Level 1</b>, between <b>Gates 4 and 7</b> (inner curb), 24 hours. Take a queue ticket from the kiosk first.",
        "Metered fare, plus a <b>50 baht airport surcharge</b> you pay the driver.",
        "Short trips (about 20 km around the airport) have their own short-distance taxis.",
        "Taxi service counter: +66 2 132 0360."]) +
        src_line("Airports of Thailand, read 16 December 2026.")),
    card("phone", "Grab (ride-hailing)", "<p>Pick-up on <b>Level 1, Gate 4</b> (outer curb), 24 hours.</p>" +
        src_line("Airports of Thailand, read 16 December 2026.")),
    card("car", "AOT Limousine", ul([
        "Counters on <b>Level 2</b>, in the domestic and international arrival halls, 24 hours. Walk-in only.",
        "Airports of Thailand lists fixed fares <b>from 550 baht</b> (eco sedan) up to 1,300 baht (luxury sedan)."]) +
        src_line("Airports of Thailand, read 16 December 2026.")),
    card("bus", "Buses", ul([
        "<b>S1</b> to Khao San Road (Sanam Luang): <b>Level 1, Gate 7</b> (inner curb), 06:00 to 20:00.",
        "From the Public Transportation Center: 554 to Rangsit (05:30 to 22:00), S6 (555) to Krung Thep Aphiwat, the main train station (05:30 to 24:00), 558 to Central Rama 2 (04:45 to 22:30). Vans to Min Buri, Future Park Rangsit and BTS On Nut.",
        "Coaches to Pattaya, Hua Hin and Koh Chang leave from <b>Level 1, Gate 8</b>.",
        "Bus information: +66 2 132 9509."]) +
        src_line("Airports of Thailand, read 16 December 2026.")),
    card("bus", "Flying on from Don Mueang?", ul([
        "A <b>free shuttle bus</b> runs between the two airports: <b>Level 2, Gate 3</b> (inner curb), <b>05:00 to 24:00, every 30 minutes</b>.",
        "Only for passengers with an onward flight: show your ticket and passport.",
        "Counter: +66 84 718 8800."]) +
        src_line("Airports of Thailand, read 16 December 2026.")),
])

MONEY = "".join([
    '<div class="lead"><b>Cash and a phone line</b> before you leave the airport. All listed by Airports of Thailand as open 24 hours.</div>',
    card("money", "ATMs", ul([
        "In the public area of <b>Level 1</b> (the floor below arrivals): Siam Commercial Bank at <b>Entrances 3, 4, 7 and 8</b>, Kasikorn Bank at 3 and 7, Krungthai Bank at 4, 7 and 8, Bangkok Bank at 4 and 7.",
        "A Kasikorn Bank branch is on Level 1 too (Entrances 3, 4, 7 and 8)."]) +
        src_line("Airports of Thailand, \"Bank/ATM/Exchange\", read 16 December 2026.")),
    card("card", "Money exchange", ul([
        "Kasikorn Bank exchange counters <b>inside the baggage hall</b> (by belts 4, 9, 10, 11, 14, 15, 17, 18, 20 and 21) and in the public arrival hall (Level 2, Entrances 5, 6, 8 and 9).",
        "Exchange machines on Levels 3 and 4 (departures)."]) +
        src_line("Airports of Thailand, read 16 December 2026.")),
    card("phone", "Thai SIM cards", ul([
        "<b>AIS</b> and <b>TRUE</b> counters inside the international <b>baggage hall</b> (AIS by belts 8, 10, 11, 12, 16, 17, 19 and 20; TRUE by belts 7, 11, 17 and 19).",
        "More in the public arrival hall on Level 2 (AIS at Entrances 7 and 9; TRUE at 4, 5, 6 and 10), and on Level B1 by the train (Entrance 3).",
        "DTAC also has a shop in the terminal."]) +
        src_line("Airports of Thailand, \"Shop and Dine\", read 16 December 2026.") +
        '<p class="alt">Rather skip the queue? An eSIM is set up on your phone before you fly.</p>' +
        partner(ESIM, "Thailand eSIM", "Install before you fly, switch on when you land", "bkk-pocket-esim")),
    card("suitcase", "Left luggage", ul([
        "<b>Bellugg</b> counters on <b>Levels 2 and 4</b>. Airports of Thailand's listing: 100 baht a piece for 24 hours (small bags), 120 (medium), 150 (large); book at least an hour ahead. The listing is from 2021: check the price at the counter."]) +
        src_line("Airports of Thailand, \"Bellugg (Luggage storage)\", read 16 December 2026.") +
        '<p class="alt">Bags in the way in the city later? Store them near your hotel or the station.</p>' +
        partner(BAGS, "Luggage storage in Bangkok", "Drop your bags in the city by the hour", "bkk-pocket-bags")),
])

HELP = "".join([
    '<div class="lead"><b>Need help?</b> Tap a number to call.</div>',
    card("help", "Emergency numbers in Thailand", '<div class="tels">' +
        tel("1155", "Tourist Police, 24 hours, in English and other languages") + tel("1669", "Medical emergency, ambulance") +
        tel("191", "Police") + tel("199", "Fire") + '</div>' +
        src_line("UK Foreign Office and the Tourism Authority of Thailand, read 16 December 2026.")),
    card("phone", "At the airport", '<div class="tels">' +
        tel("1722", "Airports of Thailand call center") + tel("1672", "Tourism Authority of Thailand") +
        tel("02 132 7777", "Airport medical clinic (Samitivej)") + tel("1164", "Customs call centre") + '</div>' +
        src_line("Airports of Thailand, read 16 December 2026.")),
    card("shield", "Doctor and clinic", ul([
        "<b>AOT Medical Service by Samitivej Hospital</b>: <b>Level 3, Door 3</b> of the main terminal, and in SAT-1 by Gate 117.",
        "A medical clinic on Level 1 (public area)."]) +
        src_line("Airports of Thailand, \"Special Assistance\", read 16 December 2026.")),
    card("search" if "search" in D else "question", "Lost something?", ul([
        "Left it on the plane, or your bag did not arrive? Go to your <b>airline</b> first (Thai Airways' desk is behind belt 6).",
        "Airports of Thailand Lost and Found: behind <b>Row Q, Floor 6</b>, main terminal. Email baggage.services@airportthai.co.th."]) +
        src_line("Airports of Thailand, \"Lost & Found\", read 16 December 2026.")),
    card("dove", "Prayer rooms", "<p>Muslim prayer rooms on <b>Level 3</b> (Entrance 7, public area), Level 2 at Gate C (arrivals) and Level 3 at Gate E (departures), 24 hours.</p>" +
        src_line("Airports of Thailand, read 16 December 2026.")),
    card("walk", "Wheelchairs and special assistance", ul([
        "Free wheelchairs before check-in: <b>Level 4, Gate 2</b>, in front of Row C. Show an ID or passport; up to 3 hours, not into the restricted area.",
        "After check-in, ask your airline. A wheelchair user and one companion can use the Fast Track lane."]) +
        src_line("Airports of Thailand, \"Wheelchair Service\", read 16 December 2026.")),
])

LEAVE = "".join([
    '<div class="lead"><b>Flying out or connecting.</b> Be at your gate at least 45 minutes before boarding.</div>',
    card("plane", "Connecting to another flight", ul([
        "<b>International to international</b>: follow \"Transfer Counter\" and the Connecting Flights signs (Gates A, B, C or D, E, F, G). No boarding pass yet? Your airline's counter on Level 2. Then security and your gate on Level 3.",
        "<b>International to domestic</b> (Chiang Mai, Phuket, Krabi, Samui and more): follow \"Domestic Connecting Flights\" to immigration on <b>Level 2, Concourse C</b>, then customs and security.",
        "<b>Domestic to international</b>: follow \"International Connecting Flights (C.I.Q.)\", security on Level 2, Concourse B.",
        "Gates S101 to S128: the APM train from Level B2 to SAT-1.",
        "Airports of Thailand suggests at least 120 minutes for an international connection and 150 to 180 minutes for international to domestic."]) +
        src_line("Airports of Thailand, transfer pages posted 17 November 2026, read 16 December 2026.")),
    card("ticket", "Leaving Thailand", ul([
        "Check in at a counter, a self-service kiosk or online.",
        "Airports of Thailand's carry-on guide: up to 56 x 40 x 23 cm and 7 kg (your airline's own rule wins).",
        "Automatic passport gates are open to all nationalities on departure.",
        "Tourist VAT refund: ask the Customs office at the airport, 02-134-0400."]) +
        src_line("Airports of Thailand, \"Departure Procedure\", read 16 December 2026.")),
    card("drink", "Coming in: what you can bring duty-free", ul([
        "Personal belongings up to 20,000 baht in total.",
        "Up to <b>200 cigarettes</b> (or 250 g of tobacco) and <b>1 litre of alcohol</b>.",
        "More than that: declare it on the red channel or leave it in the Customs box."]) +
        src_line("Airports of Thailand, from the Customs Department, read 16 December 2026.")),
])

WORDS_LIST = [
    ("สวัสดี", "Sa-wat-dee (khrap / kha)", "Hello"),
    ("ขอบคุณ", "Khop khun (khrap / kha)", "Thank you"),
    ("ขอโทษ", "Kho thot", "Sorry, excuse me"),
    ("เท่าไหร่", "Tao rai?", "How much?"),
    ("ห้องน้ำอยู่ที่ไหน", "Hong nam yoo tee nai?", "Where is the toilet?"),
    ("เปิดมิเตอร์ได้ไหม", "Perd meter dai mai?", "Can you use the meter?"),
    ("ไม่เผ็ด", "Mai phet", "Not spicy"),
    ("ไม่เป็นไร", "Mai pen rai", "No problem, never mind"),
    ("ช่วยด้วย", "Chuay duay!", "Help!"),
]
WORDS = ('<div class="lead"><b>Tap to hear it.</b> Men end polite phrases with <b>khrap</b>, women with <b>kha</b>.</div>'
         '<div class="words">' + "".join(
             '<button type="button" class="word" data-say="%s"><span class="th" lang="th">%s</span><b>%s</b><span>%s</span><i aria-hidden="true">🔊</i></button>'
             % (html.escape(th), th, html.escape(rom), html.escape(en)) for th, rom, en in WORDS_LIST) + '</div>'
         '<p class="src">Your phone reads the Thai aloud with its own Thai voice, if it has one.</p>')

NEXT = ('<section class="card next"><h2>%s<span>Plan the rest of your trip</span></h2>'
        '<a class="nx" href="/thailand?src=pk_bkk"><b>Thailand hub</b><span>Visa check, trip costs and Ask Packy</span></a>'
        '<a class="nx" href="/thailand-budget?src=pk_bkk"><b>Trip cost calculator</b><span>Temples, parks, boats and trains at official prices</span></a>'
        '<a class="nx" href="/blog/thailand-7-day-itinerary-mid-range?src=pk_bkk"><b>Thailand in 7 days</b><span>Bangkok, Chiang Mai and the islands</span></a>'
        '</section>') % ic("map")

TABS = [("arrive", "Arrive", "plane", ARRIVE), ("town", "Into town", "train", TOWN), ("money", "Cash & SIM", "money", MONEY),
        ("help", "Help", "help", HELP), ("leave", "Leaving", "suitcase", LEAVE), ("words", "Thai words", "manners", WORDS + NEXT)]

panels = "".join('<div class="panel" id="p-%s" role="tabpanel" aria-labelledby="t-%s"%s>%s</div>'
                 % (k, k, "" if i == 0 else " hidden", body) for i, (k, _, _, body) in enumerate(TABS))
tabs = "".join('<button type="button" class="tab%s" id="t-%s" role="tab" aria-controls="p-%s" aria-selected="%s" data-t="%s">%s<span>%s</span></button>'
               % (" on" if i == 0 else "", k, k, "true" if i == 0 else "false", k, ic(icon), label)
               for i, (k, label, icon, _) in enumerate(TABS))

if re.search(r"https?://(?!(?:airalo|radicalstorage)\.tpx\.li)", panels):
    die("an outbound link other than a partner link in the panels (D59)")

# Chang the elephant, from the /thailand hub
_hero = open(os.path.join(ROOT, "tools", "thailand_hero.py"), encoding="utf-8").read()
_m = re.search(r'(<svg viewBox="0 0 150 130".*?</svg>)', _hero, re.S)
if not _m:
    die("Chang's drawing was not found in tools/thailand_hero.py")
CHANG = _m.group(1)

# ---------------------------------------------------------------- the page
TRACK = r"""<script>(function(){
  var ID='G-0C4Z7VVGPE', G='bkk', AP='BKK', W=window;
  var dbg=/[?&]pgdebug\b/.test(location.search||'');
  function ls(k,v){ try{ if(v===undefined) return localStorage.getItem(k); localStorage.setItem(k,v); }catch(e){} return null; }
  var dnt=(navigator.doNotTrack==='1'||W.doNotTrack==='1'||navigator.globalPrivacyControl===true);
  W.pgDnt=dnt;
  function off(){ return dnt||ls('pgOff')==='1'; }
  var MODE=(navigator.standalone||(W.matchMedia&&W.matchMedia('(display-mode: standalone)').matches))?'app':'web';
  W.dataLayer=W.dataLayer||[]; function gt(){ W.dataLayer.push(arguments); }
  var loaded=false;
  function loadGA(){
    if(loaded||off()||!navigator.onLine) return; loaded=true;
    var cfg={transport_type:'beacon',allow_google_signals:false,allow_ad_personalization_signals:false,page_title:'Pocket Guide: '+G};
    if(dbg) cfg.debug_mode=true;
    gt('js',new Date()); gt('config',ID,cfg);
    var s=document.createElement('script'); s.async=true; s.src='https://www.googletagmanager.com/gtag/js?id='+ID; document.head.appendChild(s);
  }
  function qread(){ try{ return JSON.parse(ls('pgQ')||'[]'); }catch(e){ return []; } }
  function flush(){
    if(off()||!navigator.onLine) return; var a=qread(); if(!a.length) return; ls('pgQ','[]'); loadGA();
    var now=Date.now(); a.forEach(function(x){ if(!x||now-x.t>7*864e5) return; var p=x.p||{}; p.queued=1; p.age_min=Math.round((now-x.t)/6e4); gt('event',x.n,p); });
  }
  W.pgTrack=function(n,p){
    if(off()) return;
    p=p||{}; p.guide=G; p.airport=AP; p.mode=MODE;
    for(var k in p){ if(typeof p[k]==='string') p[k]=p[k].replace(/\s+/g,' ').trim().slice(0,100); }
    if(dbg||W.__pgTest){ (W.__pgLog=W.__pgLog||[]).push({n:n,p:p,online:navigator.onLine}); if(dbg&&W.console) console.log('[pg]',n,p); }
    if(!navigator.onLine){ var a=qread(); a.push({n:n,p:p,t:Date.now()}); ls('pgQ',JSON.stringify(a.slice(-60))); return; }
    loadGA(); flush(); gt('event',n,p);
  };
  W.addEventListener('online',flush);
  var errs=0; W.addEventListener('error',function(e){ if(errs++<3) W.pgTrack('pg_error',{msg:String(e&&e.message||'error')}); });
})();</script>"""

CSS = r"""
@font-face{font-family:"Fredoka";font-style:normal;font-weight:300 700;font-display:swap;src:url(/fonts/fredoka-latin.woff2) format("woff2")}
@font-face{font-family:"Nunito";font-style:normal;font-weight:200 1000;font-display:swap;src:url(/fonts/nunito-latin.woff2) format("woff2")}
:root{--red:#a3242c;--deep:#6e1820;--gold:#d4a017;--teal:#1f7a6a;--ink:#2a1a1c;--paper:#fbf4ea;--line:#ecd9c4}
*{box-sizing:border-box}
html,body{height:100%;margin:0}
body{display:flex;flex-direction:column;font:16px/1.5 "Nunito",sans-serif;color:var(--ink);background:var(--paper)
 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='48' height='48'%3E%3Cpath d='M24 8l6 6-6 6-6-6z' fill='none' stroke='%23e3c79a' stroke-width='1' opacity='.55'/%3E%3C/svg%3E")}
h1,h2,.tab span,.word b{font-family:"Fredoka",sans-serif}
.top{flex:0 0 auto;background:linear-gradient(135deg,var(--deep),var(--red));color:#fff;padding:calc(10px + env(safe-area-inset-top,0px)) 16px 12px;position:relative;overflow:hidden}
.top:after{content:"";position:absolute;left:0;right:0;bottom:0;height:5px;background:repeating-linear-gradient(90deg,var(--gold) 0 14px,#f6d57a 14px 20px)}
.top-in{max-width:760px;margin:0 auto;display:flex;gap:12px;align-items:center}
.chang{flex:0 0 auto;width:58px;height:58px;border-radius:16px;background:#fff6e6;display:flex;align-items:flex-end;justify-content:center;overflow:hidden;border:2px solid #f6d57a}
.chang svg{width:62px;height:auto;margin-bottom:-6px}
.tt{min-width:0}
.top h1{font-size:1.25rem;line-height:1.15;margin:0;font-weight:600}
.top h1 small{display:block;font:600 .8rem "Nunito",sans-serif;color:#f6d57a;letter-spacing:.02em}
.meta{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}
.meta span{font-size:.72rem;font-weight:800;background:rgba(255,255,255,.14);border-radius:999px;padding:2px 9px}
.meta .ok{background:#f6d57a;color:var(--deep)}
.inst{max-width:760px;margin:10px auto 0;padding:0 16px;width:100%}
.inst-b{display:flex;gap:10px;align-items:center;background:#fff;border:2px solid var(--deep);border-radius:16px;padding:10px 12px}
.inst-b b{font-family:"Fredoka",sans-serif;font-weight:600}
.inst-b p{margin:0;font-size:.88rem;flex:1;min-width:0}
.inst-b button{font:800 .85rem "Nunito",sans-serif;border:0;border-radius:999px;padding:8px 12px;background:var(--red);color:#fff;cursor:pointer;flex:0 0 auto}
.inst-b .x{background:none;color:#8a6d6f;padding:4px 6px;font-size:1.1rem}
.how{display:none;margin-top:8px;background:#fff;border:1px dashed var(--line);border-radius:12px;padding:10px 12px;font-size:.88rem}
.how.on{display:block}.how ol{margin:4px 0 0 18px;padding:0}
.panels{flex:1 1 auto;overflow-y:auto;-webkit-overflow-scrolling:touch;padding:12px 16px 120px}
.panel{max-width:760px;margin:0 auto}
.lead{background:#fff6e6;border-left:4px solid var(--gold);border-radius:0 12px 12px 0;padding:10px 12px;margin:4px 0 12px;font-size:.95rem}
.card{background:#fff;border:2px solid var(--line);border-radius:18px;padding:12px 14px 10px;margin:0 0 12px}
.card h2{display:flex;align-items:center;gap:10px;font-size:1.08rem;font-weight:600;line-height:1.2;margin:0 0 6px;color:var(--deep)}
.ic{flex:0 0 auto;width:36px;height:36px;border-radius:10px;background:#fbe3dc;padding:5px;display:inline-flex}
.ic svg{width:100%;height:100%}
.card ul,.card ol{margin:4px 0 6px;padding-left:20px}.card li{margin:4px 0}
.steps li::marker{font-family:"Fredoka",sans-serif;font-weight:700;color:var(--red)}
.card p{margin:4px 0 6px}
.src{font-size:.76rem!important;color:#8a6d6f;margin-top:6px!important}
.alt{font-size:.9rem;color:#5b4446;margin-top:10px!important}
.pl{display:grid;grid-template-columns:1fr auto;gap:0 8px;text-decoration:none;color:#fff;background:var(--teal);border-radius:14px;padding:10px 14px;margin:6px 0 4px}
.pl b{font-family:"Fredoka",sans-serif;font-weight:600}.pl span{grid-column:1;font-size:.84rem;opacity:.92}
.pl em{grid-column:2;grid-row:1 / span 2;align-self:center;font-style:normal;font-size:.72rem;opacity:.85}
.tels{display:grid;gap:8px;grid-template-columns:1fr 1fr}
.tel{display:flex;flex-direction:column;text-decoration:none;color:var(--ink);background:#fff6e6;border:2px solid #f0d9a8;border-radius:14px;padding:8px 10px;min-width:0}
.tel b{font-family:"Fredoka",sans-serif;font-size:1.35rem;color:var(--red);line-height:1.1}
.tel span{font-size:.78rem;line-height:1.3}
.words{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.word{position:relative;text-align:left;font:inherit;background:#fff;border:2px solid var(--line);border-radius:16px;padding:10px 12px 10px;cursor:pointer;display:flex;flex-direction:column;gap:2px;min-width:0;color:var(--ink)}
.word .th{font-size:1.15rem;font-weight:700;color:var(--red)}.word b{font-size:.98rem;font-weight:600}.word span:last-of-type{font-size:.82rem;color:#5b4446}
.word i{position:absolute;right:8px;top:8px;font-style:normal;font-size:.9rem;opacity:.6}
.word.say{border-color:var(--gold);background:#fff6e6}
.next .nx{display:block;text-decoration:none;color:var(--ink);border:2px solid var(--line);border-radius:14px;padding:9px 12px;margin:6px 0}
.next .nx b{display:block;font-family:"Fredoka",sans-serif;color:var(--deep)}.next .nx span{font-size:.85rem}
.foot{font-size:.78rem;color:#8a6d6f;text-align:center;margin:18px 0 0}
.foot a{color:var(--deep)}
.tabs{flex:0 0 auto;display:flex;background:#fff;border-top:2px solid var(--line);padding:4px 4px calc(4px + env(safe-area-inset-bottom,0px));overflow-x:auto;scrollbar-width:none}
.tabs::-webkit-scrollbar{display:none}
.tab{flex:1 0 64px;display:flex;flex-direction:column;align-items:center;gap:1px;border:0;background:none;font:600 .72rem "Nunito",sans-serif;color:#7b6264;padding:5px 2px;border-radius:12px;cursor:pointer}
.tab .ic{width:30px;height:30px;padding:4px;background:transparent}
.tab.on{color:var(--deep);background:#fbe3dc}.tab.on .ic{background:#fff}
.tab span{font-family:"Nunito",sans-serif;font-weight:800;white-space:nowrap}
.wa{position:fixed;right:14px;bottom:calc(78px + env(safe-area-inset-bottom,0px));z-index:5;display:flex;align-items:center;gap:6px;text-decoration:none;background:#25D366;color:#fff;font:800 .85rem "Nunito",sans-serif;border-radius:999px;padding:9px 14px;box-shadow:0 6px 16px rgba(0,0,0,.2)}
@media (min-width:700px){.top h1{font-size:1.5rem}.tels{grid-template-columns:repeat(4,1fr)}.words{grid-template-columns:repeat(3,1fr)}}
@media print{.tabs,.wa,.inst{display:none}.panels{overflow:visible}.panel[hidden]{display:block!important}}
"""

JS = r"""<script>(function(){
var src=(new URLSearchParams(location.search).get('src')||'').toLowerCase().replace(/[^a-z0-9_-]/g,'').slice(0,40);
try{pgTrack('pg_open',{src:src||'direct'})}catch(e){}
var tabs=document.querySelectorAll('.tab'),panels=document.getElementById('panels');
function show(k,push){for(var i=0;i<tabs.length;i++){var t=tabs[i],on=t.getAttribute('data-t')==k;t.classList.toggle('on',on);t.setAttribute('aria-selected',on?'true':'false');
 document.getElementById('p-'+t.getAttribute('data-t')).hidden=!on}
 panels.scrollTop=0;if(push){try{history.replaceState(null,'','#'+k)}catch(e){}try{pgTrack('pg_tab',{tab:k})}catch(e){}}}
for(var i=0;i<tabs.length;i++)tabs[i].addEventListener('click',function(){show(this.getAttribute('data-t'),true)});
var h=(location.hash||'').slice(1);if(h&&document.getElementById('p-'+h))show(h,false);
/* tap to hear */
var voice=null;function pick(){try{var v=speechSynthesis.getVoices();for(var i=0;i<v.length;i++)if(/^th/i.test(v[i].lang)){voice=v[i];break}}catch(e){}}
if('speechSynthesis' in window){pick();speechSynthesis.onvoiceschanged=pick}
document.addEventListener('click',function(e){var w=e.target.closest('.word');if(!w)return;
 var all=document.querySelectorAll('.word.say');for(var i=0;i<all.length;i++)all[i].classList.remove('say');w.classList.add('say');
 try{speechSynthesis.cancel();var u=new SpeechSynthesisUtterance(w.getAttribute('data-say'));u.lang='th-TH';if(voice)u.voice=voice;u.rate=.85;speechSynthesis.speak(u)}catch(err){}
 try{pgTrack('pg_word',{word:w.querySelector('b').textContent})}catch(err){}});
/* partner taps */
document.addEventListener('click',function(e){var a=e.target.closest('a.pl');if(a)try{pgTrack('pg_partner',{partner:a.getAttribute('data-ps-placement'),host:a.hostname})}catch(err){}
 var n=e.target.closest('a.nx');if(n)try{pgTrack('pg_planner',{to:n.getAttribute('href').split('?')[0]})}catch(err){}});
/* share */
var wa=document.getElementById('waShare');if(wa)wa.addEventListener('click',function(){try{pgTrack('pg_share',{via:'wa'})}catch(e){}});
/* saved on this phone, ready offline */
function ls(k,v){try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch(e){}return null}
var sv=document.getElementById('savedOn'),rd=document.getElementById('ready');
function paint(ok){if(ok){if(!ls('pgSavedOn'))ls('pgSavedOn',new Date().toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'}));
 sv.textContent='Saved on this phone: '+ls('pgSavedOn');sv.hidden=false;rd.hidden=false}}
paint(!!ls('pgSavedOn'));
if('serviceWorker' in navigator){navigator.serviceWorker.register('/bkk-sw.js',{scope:'/bkk-pocket',updateViaCache:'none'}).then(function(){return navigator.serviceWorker.ready})
 .then(function(){return caches.has('%%V%%')}).then(function(ok){if(ok)paint(true);else setTimeout(function(){caches.has('%%V%%').then(paint)},2500)}).catch(function(){})}
/* Add to Home Screen */
var app=(navigator.standalone||(window.matchMedia&&matchMedia('(display-mode: standalone)').matches)),inst=document.getElementById('inst'),bip=null;
if(app||ls('bkkInstHide')==='1')inst.hidden=true;else try{pgTrack('pg_install_view',{})}catch(e){}
addEventListener('beforeinstallprompt',function(e){e.preventDefault();bip=e});
document.getElementById('instGo').onclick=function(){if(bip){bip.prompt();bip=null;return}document.getElementById('instHow').classList.toggle('on')};
document.getElementById('instX').onclick=function(){inst.hidden=true;ls('bkkInstHide','1')};
})();</script>""".replace("%%V%%", V)

TITLE = NAME + " | PackSmart"
OG = "Suvarnabhumi Airport Pocket Guide: no app, works offline"
WA_TEXT = ("Suvarnabhumi Airport (Bangkok) Pocket Guide: arrival steps, cash, SIM cards, the train and taxis into town. "
           "No app, works offline: https://www.packsmartapp.com/bkk-pocket?src=wa")

PAGE_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta property="og:type" content="website">
<meta property="og:site_name" content="PackSmart">
<meta property="og:title" content="%(og)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="https://www.packsmartapp.com/bkk-pocket">
<meta property="og:image" content="https://www.packsmartapp.com/images/bkk-icon-512.png">
<meta property="og:image:width" content="512">
<meta property="og:image:height" content="512">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="%(og)s">
<meta name="twitter:description" content="%(desc)s">
<meta name="twitter:image" content="https://www.packsmartapp.com/images/bkk-icon-512.png">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="https://www.packsmartapp.com/thailand">
<meta name="theme-color" content="#6e1820">
<link rel="manifest" href="/bkk-pocket.webmanifest">
<link rel="apple-touch-icon" href="/images/bkk-apple-touch-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Suvarnabhumi">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<link rel="preload" href="/fonts/fredoka-latin.woff2" as="font" type="font/woff2" crossorigin>
%(track)s
<style>%(css)s</style>
</head>
<body>
<header class="top"><div class="top-in"><div class="chang" aria-hidden="true">%(chang)s</div><div class="tt">
<h1><small>Pocket Guide &middot; Bangkok &middot; BKK</small>Suvarnabhumi Airport <span lang="th">สุวรรณภูมิ</span></h1>
<div class="meta"><span>Checked %(checked)s</span><span id="savedOn" hidden></span><span class="ok" id="ready" hidden>Ready offline &check;</span></div>
</div></div></header>
<div class="inst" id="inst"><div class="inst-b"><p><b>Keep it for the airport.</b> Add it to your Home Screen, open it once online, and it works with no signal.</p>
<button type="button" id="instGo">Add to Home Screen</button><button type="button" class="x" id="instX" aria-label="Hide">&times;</button></div>
<div class="how" id="instHow"><b>iPhone and iPad (Safari):</b> tap Share, then <b>Add to Home Screen</b>. <b>Android (Chrome):</b> tap the &#8942; menu, then <b>Add to Home screen</b>.
<ol><li>Open it once from the new icon while you are online.</li><li>Wait for <b>Ready offline &check;</b> at the top.</li></ol></div></div>
<main class="panels" id="panels">%(panels)s
<p class="foot">Facts from Airports of Thailand (the airport operator), Royal Thai Embassies, the UK Foreign Office and the Tourism Authority of Thailand, read %(checked)s. Rules, fares and hours change: check on the spot. <a href="/how-we-check?src=pk_bkk">How we check facts</a> &middot; <a href="/privacy">Privacy</a><br>No app, no sign-up. By <a href="/?src=pk_bkk">PackSmart</a>.</p>
</main>
<nav class="tabs" role="tablist" aria-label="Sections">%(tabs)s</nav>
<a class="wa" id="waShare" href="https://wa.me/?text=%(wa)s" target="_blank" rel="noopener">Send to a buddy</a>
%(js)s
</body>
</html>
""" % {"title": html.escape(TITLE), "desc": html.escape(DESC), "og": html.escape(OG), "track": TRACK, "css": CSS,
       "chang": CHANG, "checked": CHECKED, "panels": panels, "tabs": tabs, "js": JS,
       "wa": __import__("urllib.parse").parse.quote(WA_TEXT)}

SW = """/* Suvarnabhumi Airport Pocket Guide service worker (w207). Bump V when the page changes shape. */
var V='%s';
var PAGE='%s';
var SHELL=[PAGE,'/bkk-pocket.webmanifest','/favicon-32.png','/images/bkk-icon-192.png','/images/bkk-icon-512.png','/images/bkk-icon-maskable-512.png','/images/bkk-apple-touch-180.png','/fonts/fredoka-latin.woff2','/fonts/nunito-latin.woff2'];
self.addEventListener('install',function(e){
  e.waitUntil(caches.open(V).then(function(c){return c.addAll(SHELL);}).then(function(){return self.skipWaiting();}));
});
self.addEventListener('activate',function(e){
  e.waitUntil(caches.keys().then(function(ks){
    return Promise.all(ks.filter(function(k){return k.indexOf('bkk-pocket-')===0&&k!==V;}).map(function(k){return caches.delete(k);}));
  }).then(function(){return self.clients.claim();}));
});
function pageFirst(req){
  return new Promise(function(resolve){
    var done=false;
    function fromCache(){ return caches.match(PAGE).then(function(m){ if(m&&!done){done=true;resolve(m);} return m; }); }
    var t=setTimeout(fromCache,3000);
    fetch(req).then(function(res){
      clearTimeout(t);
      var cp=(res&&res.ok)?res.clone():null;
      if(!done){done=true;resolve(res);}
      if(cp){ caches.open(V).then(function(c){c.put(PAGE,cp);}); }
    }).catch(function(){
      clearTimeout(t);
      fromCache().then(function(m){ if(!m&&!done){done=true;resolve(Response.error());} });
    });
  });
}
self.addEventListener('fetch',function(e){
  var r=e.request;
  if(r.method!=='GET') return;
  var u=new URL(r.url);
  if(u.origin!==location.origin) return;
  if(r.mode==='navigate'){
    if(u.pathname!==PAGE) return;
    e.respondWith(pageFirst(r));
    return;
  }
  e.respondWith(caches.match(r).then(function(m){return m||fetch(r);}));
});
""" % (V, PAGE)

MANIFEST = json.dumps({
    "name": NAME, "short_name": "Suvarnabhumi",
    "description": "Suvarnabhumi Airport (BKK) offline: arrival, the way into Bangkok, cash, SIM cards, help and connections.",
    "start_url": PAGE, "scope": PAGE, "display": "standalone", "background_color": "#6e1820", "theme_color": "#6e1820",
    "lang": "en", "icons": [
        {"src": "/images/bkk-icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "/images/bkk-icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "/images/bkk-icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]},
    indent=2, ensure_ascii=False) + "\n"

# never sell the guide as "free" (owner, 26 Nov 2026); facts about free Wi-Fi, a free shuttle and free wheelchairs are fine
for bad in ("free pocket guide", "free app", "install the app", ">install<"):
    if bad in PAGE_HTML.lower():
        die("wording rule: " + bad)

changed = []
for name, content in (("bkk-pocket.html", PAGE_HTML), ("bkk-sw.js", SW), ("bkk-pocket.webmanifest", MANIFEST)):
    p = os.path.join(PUB, name)
    old = open(p, encoding="utf-8").read() if os.path.exists(p) else None
    # post-processors (w200, w137) add to the html head; compare without their blocks
    if old is not None and name.endswith(".html"):
        if re.sub(r"<!-- ps-ga-live:start -->.*?<!-- ps-ga-live:end -->|<link rel=\"icon\"[^>]*>", "", old) == \
           re.sub(r"<!-- ps-ga-live:start -->.*?<!-- ps-ga-live:end -->|<link rel=\"icon\"[^>]*>", "", content):
            continue
    elif old == content:
        continue
    open(p, "w", encoding="utf-8").write(content)
    changed.append(name)
print("%s done: %s (%s)" % (W, PAGE, ", ".join(changed) or "unchanged"))
