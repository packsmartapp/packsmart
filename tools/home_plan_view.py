"""The home page's trip planner in the new look (11 Dec 2026, owner: "looking dated, and pushing the bottom content
down"). Used by tools/w180_home_map.py, which calls apply() after lower(); not run on its own.

1. The form in three short steps (where and when, who's going, your kind of trip). Same field ids and classes, so the
   page's own handleSubmit, pills and kids field work as before.
2. The plan: a new mdToHtml (the AI writes ### sections and #### groups, which the old one showed as "####" and "---",
   and it ticked every line). It keeps the old card markup (.result-card, h3.result-card-title), so Share link,
   Download, Print, Copy, WhatsApp, Save trip and My Trips work as before, and adds:
   - a trip header (place, dates, who, a countdown, the weather now, a money converter, a link to our guide for the
     place when we have one, with its drawn scene);
   - tabs: one part of the plan at a time (packing, day by day, briefing ...), the day-by-day as swipeable day cards;
   - ticks only on the packing list and the reminders, kept with the plan;
   - one action bar.
   While a plan is on screen the form step is hidden, so the plan takes its place instead of pushing the page down;
   "Change details" and "Plan another trip" bring the form back.
3. packsmart-phase1.js and packsmart-widgets.js: their old buttons and widgets stand down when window.PS_PLAN_V2 is
   set (the plan view does countdown, weather, converter and actions itself); phase1 exposes save, share and calendar
   as window.psTrip. Both script tags get ?v=<hash> because .js files are cached.
4. The itinerary and tips cards: drawn scenes and icons instead of stock photos.
The plan view's script is written to public/home-plan.js (deferred, before the two old scripts, ?v=<hash>).
"""
import hashlib
import json
import os
import re

ROOT = os.getcwd()
PUB = os.path.join(ROOT, "public")
PV_START, PV_END = "<!--pv:start-->", "<!--pv:end-->"


def die(msg):
    raise SystemExit("home_plan_view: " + msg)


# ------------------------------------------------------------------ the form in three steps
QUICK = ["Tokyo, Japan", "Bali, Indonesia", "Lisbon, Portugal", "Bangkok, Thailand", "Sydney, Australia"]


def form(old):
    """New form markup from the old one, keeping every control (ids, classes, options) as it was."""
    def grab(pat, what):
        m = re.search(pat, old, re.S)
        if not m:
            die("form: %s not found" % what)
        return m.group(0)
    dest = grab(r'<input type="text" id="destination"[^>]*>', "destination")
    modes = grab(r'<div class="pill-group">\s*<button type="button" class="pill-btn mode-btn.*?</div>', "travel mode")
    route = grab(r'<div class="field form-full" id="routeField".*?</div>', "route")
    start = grab(r'<input type="date" id="startDate"[^>]*>', "start date")
    end = grab(r'<input type="date" id="endDate"[^>]*>', "end date")
    dep = grab(r'<input type="time" id="departureTime"[^>]*>', "departure time")
    budget = grab(r'<select id="budget">.*?</select>', "budget")
    cur = grab(r'<select id="currency">.*?</select>', "currency")
    adults = grab(r'<input type="number" id="adults"[^>]*>', "adults")
    kids = grab(r'<input type="number" id="kids"[^>]*>', "kids")
    ages = grab(r'<input type="text" id="kidsAges"[^>]*>', "kids ages")
    trips = grab(r'<div class="pill-group">\s*<button type="button" class="pill-btn trip-btn.*?</div>', "trip types")
    reqs = grab(r'<textarea id="specialReqs"[^>]*></textarea>', "special requirements")
    submit = grab(r'<button type="submit" class="submit-btn" id="submitBtn">.*?</button>', "submit")
    err = grab(r'<div class="form-error" id="formError"></div>', "error line")
    route = route.replace('<label>', '<label for="route">', 1)
    submit = submit.replace("Generate My Travel Plan ✨", "Make my trip plan")
    quick = "".join('<button type="button" class="pv-q" data-q="%s">%s</button>' % (q, q.split(",")[0]) for q in QUICK)
    return (
        '<form id="travelForm" class="pv-form" data-pv-steps onsubmit="return handleSubmit(event)">'
        '<ol class="pv-steps" aria-label="Three steps"><li class="on" data-go="1"><span>1</span>Where and when</li>'
        '<li data-go="2"><span>2</span>Who&rsquo;s going</li><li data-go="3"><span>3</span>Your kind of trip</li></ol>'
        '<fieldset class="pv-step on" data-step="1"><legend class="pv-sr">Where and when</legend>'
        '<div class="field"><label for="destination">Where are you going?</label>' + dest +
        '<div class="pv-qs" aria-label="Examples">' + quick + '</div></div>'
        '<div class="pv-row"><div class="field"><label for="startDate">Leaving</label>' + start + '</div>'
        '<div class="field"><label for="endDate">Coming back</label>' + end + '</div></div>'
        '<p class="pv-nights" id="pvNights" aria-live="polite"></p>'
        '<div class="pv-nav"><button type="button" class="pv-next" data-go="2">Next: who&rsquo;s going &rarr;</button></div>'
        '</fieldset>'
        '<fieldset class="pv-step" data-step="2"><legend class="pv-sr">Who&rsquo;s going</legend>'
        '<div class="pv-row"><div class="field"><label for="adults">Adults</label>' + adults + '</div>'
        '<div class="field"><label for="kids">Kids</label>' + kids + '</div></div>'
        '<div class="field" id="kidsAgesField" style="display:none;"><label for="kidsAges">Kids&rsquo; ages</label>' + ages + '</div>'
        '<div class="field"><label>Getting there</label>' + modes + '</div>' + route +
        '<div class="pv-row"><div class="field" id="depTimeField"><label for="departureTime">Flight leaves at</label>' + dep + '</div>'
        '<div class="field"><label for="budget">Budget</label>' + budget + '</div></div>'
        '<div class="field"><label for="currency">Show prices in</label>' + cur + '</div>'
        '<div class="pv-nav"><button type="button" class="pv-back" data-go="1">&larr; Back</button>'
        '<button type="button" class="pv-next" data-go="3">Next: your kind of trip &rarr;</button></div>'
        '</fieldset>'
        '<fieldset class="pv-step" data-step="3"><legend class="pv-sr">Your kind of trip</legend>'
        '<div class="field"><label>What do you enjoy? <span class="optional">(pick any)</span></label>' + trips + '</div>'
        '<div class="field"><label for="specialReqs">Anything we should know? <span class="optional">(optional)</span></label>' + reqs + '</div>'
        + submit + err +
        '<div class="pv-nav pv-nav3"><button type="button" class="pv-back" data-go="2">&larr; Back</button></div>'
        '</fieldset></form>')


# ------------------------------------------------------------------ tab icons and destination scenes
ICON_OF = {"pack": "suitcase", "days": "calendar", "brief": "passport", "custom": "manners", "do": "landmark",
           "stay": "house", "travel": "plane", "remind": "clock", "safe": "help", "money": "money", "book": "ticket",
           "other": "pin", "sun": "sun", "umbrella": "umbrella", "snow": "snow"}
ALIASES = {"USA": ["united states", "usa", "america"], "United Kingdom": ["uk", "england", "scotland", "britain"],
           "Dubai": ["uae", "united arab emirates", "abu dhabi"], "Azerbaijan": ["baku"],
           "South Korea": ["korea", "seoul", "busan"], "Bali": ["indonesia"]}


def dest_list(countries, jp_places):
    """[[keywords], scene, label, url] for the plan header: Japanese places first (more specific), then countries."""
    out = []
    for p in jp_places:
        if not p["pages"]:
            continue
        out.append([[p["name"].lower()], p["scene"], p["pages"][0][1], p["pages"][0][0]])
    out.append([["japan"], "/images/scenes/sakura-river.svg", "Japan hub", "/japan"])
    for c in countries:
        name = c["name"]
        kw = [name.lower()] + [x.strip().lower() for x in re.split(r"[·,]", c["places"]) if len(x.strip()) > 2]
        kw += ALIASES.get(name, [])
        # a country with a hub (Thailand) links its hub, which has the visa check and trip costs (16 Dec 2026, B328)
        out.append([kw, c["scene"], c["hub"][1], c["hub"][0]] if c.get("hub") else [kw, c["scene"], name + " guide", c["pages"][0][0]])
    return out


# ------------------------------------------------------------------ guide cards: drawn pictures, not stock photos
CARD_SCENE = {"vietnam-10-day": "hoian-halong", "spain-10-day": "seville-sunset", "italy-7-day": "florence-dusk",
              "mexico-7-day": "mexico-pyramid", "bali-10-day": "bali-terraces", "thailand-7-day": "thai-temple",
              "japan-7-day": "sakura-river", "europe-travel-packing-list": "europe-rail",
              "beach-vacation-packing-list": "maldives-lagoon"}
CARD_ICON = {"best-esim-international": ("phone", "#e8f6f2"), "female-solo-travel": ("walk", "#fdeef1"),
             "travel-insurance-guide": ("help", "#eef2fb")}


def cards(s, write_scene, icons):
    def rep(m):
        href = m.group(1)
        for k, kind in CARD_SCENE.items():
            if k in href:
                return m.group(0).replace(m.group(2), '<img class="pv-gimg" src="%s" alt="" loading="lazy" width="1000" height="260">' % write_scene(kind))
        for k, (ic, bg) in CARD_ICON.items():
            if k in href:
                return m.group(0).replace(m.group(2), '<div class="pv-gimg pv-gic" style="background:%s" aria-hidden="true">%s</div>' % (bg, icons[ic]))
        return m.group(0)
    return re.sub(r'<a href="([^"]+)" class="guide-card">\s*(<img src="https://images\.unsplash\.com/[^>]*>)', rep, s)


# ------------------------------------------------------------------ apply
def patch_js(name, pairs):
    p = os.path.join(PUB, name)
    s = open(p).read()
    if "PS_PLAN_V2" not in s:
        for old, new in pairs:
            if s.count(old) != 1:
                die("%s: %r not found once" % (name, old[:40]))
            s = s.replace(old, new)
        open(p, "w").write(s)
    return hashlib.sha1(s.encode()).hexdigest()[:10]


def privacy():
    """A clause in the privacy policy for "Email me this plan" (id plan-email-privacy), in the sentence that lists the
    other emails a reader can send themselves."""
    p = os.path.join(PUB, "privacy-policy.html")
    t = open(p).read()
    if 'id="plan-email-privacy"' in t:
        return
    a = 'or our <span id="winter-email-privacy"></span>winter packing list to email you your list,'
    if t.count(a) != 1:
        die("privacy policy: the winter list sentence changed")
    t = t.replace(a, a + ' or our <span id="plan-email-privacy"></span>trip planner to email you your trip plan,')
    open(p, "w").write(t)


def privacy_reminders():
    """The trip planner's "Yes please" to reminders: what goes to MailerLite (id plan-reminders-privacy)."""
    p = os.path.join(PUB, "privacy-policy.html")
    t = open(p).read()
    if 'id="plan-reminders-privacy"' in t:
        return
    a = "whether children travel) to MailerLite"
    if t.count(a) != 1:
        die("privacy policy: the MailerLite sentence changed")
    t = t.replace(a, 'whether children travel; <span id="plan-reminders-privacy"></span>from the trip planner, when you say yes to reminders for your trip, the place and dates you entered and which of our guides fits that place, so the reminders arrive before you leave) to MailerLite')
    open(p, "w").write(t)


def apply(s, write_scene, dests):
    import tile_icons
    icons = {k: tile_icons.DRAW[v] for k, v in ICON_OF.items()}
    icons.update({k: tile_icons.DRAW[k] for k in ("phone", "walk", "help")})
    # 1. the form
    if "data-pv-steps" not in s:
        m = re.search(r'<form id="travelForm" onsubmit="return handleSubmit\(event\)">.*?</form>', s, re.S)
        if not m or s.count('id="travelForm"') != 1:
            die("travel form not found once")
        s = s[:m.start()] + form(m.group(0)) + s[m.end():]
    # 1b. "No sign-up. Ready in about a minute." moved to the section's heading (w180, owner, 12 Dec 2026)
    s = s.replace('<span class="pv-free">No sign-up. Ready in about a minute.</span>', '')
    # 2. the guide cards
    s = cards(s, write_scene, icons)
    if "images.unsplash.com" in re.sub(r"<!--.*?-->", "", s.split('id="guides"')[1].split("</section>")[0], flags=re.S):
        die("a guide card still has a stock photo")
    # 3. the two old scripts stand down; cache-busted tags
    v1 = patch_js("packsmart-phase1.js", [
        ("  function injectButtons() {\n", "  function injectButtons() {\n    if (window.PS_PLAN_V2) return; // the plan view's own bar (home_plan_view.py)\n"),
        ("  // ── Init on DOM ready ──\n", "  window.psTrip = { save: saveTrip, share: shareLink, cal: exportCalendar };\n\n  // ── Init on DOM ready ──\n"),
    ])
    v2 = patch_js("packsmart-widgets.js", [
        ("  function startWidgetPolling() {\n", "  function startWidgetPolling() {\n    if (window.PS_PLAN_V2) return; // the plan view does these (home_plan_view.py)\n"),
    ])
    s = re.sub(r'<script src="packsmart-phase1\.js(\?v=[0-9a-f]+)?" defer></script>',
               '<script src="packsmart-phase1.js?v=%s" defer></script>' % v1, s)
    s = re.sub(r'<script src="packsmart-widgets\.js(\?v=[0-9a-f]+)?" defer></script>',
               '<script src="packsmart-widgets.js?v=%s" defer></script>' % v2, s)
    # 3b. the planner keeps the plan's signature for "Email me this plan" (api/_plan_sig.js)
    if "window.PV_SIG" not in s:
        a = "document.getElementById('resBody').innerHTML = mdToHtml(json.plan);"
        if s.count(a) != 1:
            die("handleSubmit: the plan line changed")
        s = s.replace(a, "window.PV_SIG = json.sig ? { sig: json.sig, trip: json.trip } : null;   // Email me this plan (home_plan_view.py)\n            " + a)
    privacy()
    privacy_reminders()
    # 4. the plan view: style and script, just before the two old scripts
    js = (JS.replace("__ICONS__", json.dumps(icons)).replace("__DESTS__", json.dumps(dests, ensure_ascii=False)))
    open(os.path.join(PUB, "home-plan.js"), "w").write(js)
    # 4b. the same places for the server: the reminder emails link our guide for the reader's place (api/_plan_dests.js)
    api = ("// Built by tools/home_plan_view.py (w180) from the home page's places. Do not edit by hand.\n"
           "// [keywords, label, path]: the plan header's guide, also linked in the trip reminder emails.\n"
           "export const DESTS = " + json.dumps([[d[0], d[2], d[3]] for d in dests], ensure_ascii=False) + ";\n\n"
           "export function findDest(t) {\n  t = String(t || '').toLowerCase();\n"
           "  for (const d of DESTS) for (const k of d[0]) {\n"
           "    if (new RegExp('(^|[^a-z])' + k.replace(/[.*+?^${}()|[\\]\\\\]/g, '\\\\$&') + '([^a-z]|$)').test(t)) return { label: d[1], path: d[2] };\n"
           "  }\n  return null;\n}\n")
    open(os.path.join(ROOT, "api", "_plan_dests.js"), "w").write(api)
    v = hashlib.sha1(js.encode()).hexdigest()[:10]
    block = (PV_START + "<style id=\"pv-css\">" + CSS + "</style>"
             '<script src="/home-plan.js?v=%s" defer></script>' % v + PV_END)
    if PV_START in s:
        i, j = s.index(PV_START), s.index(PV_END) + len(PV_END)
        s = s[:i] + block + s[j:]
    else:
        tag = '<script src="packsmart-phase1.js'
        if s.count(tag) != 1:
            die("phase1 script tag not found once")
        i = s.index(tag)
        s = s[:i] + block + "\n" + s[i:]
    return s


CSS = r"""
/* the form in three steps */
.pv-form{margin:0}
.pv-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.pv-steps{list-style:none;display:flex;gap:6px;margin:0 0 22px;padding:0;counter-reset:s}
.pv-steps li{flex:1;display:flex;align-items:center;gap:8px;font-size:.82rem;font-weight:600;color:#8a8f99;padding:0 0 10px;border-bottom:3px solid #e6e0d6;cursor:pointer;min-width:0;line-height:1.25}
.pv-steps li span{width:24px;height:24px;border-radius:50%;background:#efe8dc;color:#5f6470;display:grid;place-items:center;font-size:.78rem;flex:0 0 auto}
.pv-steps li.on{color:#0f0f23;border-color:#00C9A7}.pv-steps li.on span{background:#0f0f23;color:#fff}
.pv-steps li.done{color:#0f0f23;border-color:#9fe6d8}.pv-steps li.done span{background:#00C9A7;color:#fff}
.pv-step{border:0;margin:0;padding:0;min-width:0;display:none}.pv-step.on{display:block;animation:pvIn .25s ease}
@keyframes pvIn{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.pv-form .field{margin:0 0 16px}
.pv-form label{display:block;font-weight:700;font-size:.9rem;color:#0f0f23;margin-bottom:7px}
.pv-form #destination{font-size:1.1rem;padding:14px 16px}
.pv-row{display:grid;grid-template-columns:1fr 1fr;gap:14px}.pv-row>*{min-width:0}
.pv-qs{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.pv-q{border:1px solid #e3dccf;background:#fff;color:#3b3f48;border-radius:999px;padding:5px 12px;font:600 .8rem 'DM Sans',sans-serif;cursor:pointer}
.pv-q:hover{border-color:#00C9A7;color:#00806b}
.pv-nights{margin:-4px 0 14px;font-size:.88rem;color:#00806b;font-weight:600;min-height:1.2em}
.pv-nav{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;margin-top:6px}
.pv-next{background:#0f0f23;color:#fff;border:0;border-radius:999px;padding:13px 22px;font:700 .95rem 'DM Sans',sans-serif;cursor:pointer}
.pv-next:hover{background:#23234a}
.pv-back{background:none;border:0;color:#5f6470;font:600 .9rem 'DM Sans',sans-serif;cursor:pointer;padding:10px 4px}
.pv-free{display:inline-flex;align-items:center;gap:7px;background:#e2f8f2;color:#05624f;border:1px solid #b3eadc;font-weight:700;font-size:.86rem;line-height:1.25;padding:7px 13px 7px 8px;border-radius:999px}.pv-free::before{content:"";flex:0 0 18px;height:18px;border-radius:50%;background:#00C9A7 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 18 18'%3E%3Cpath d='M5 9.4l2.6 2.5L13 6.4' fill='none' stroke='%23fff' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/18px no-repeat}
.pv-form .submit-btn{margin-top:4px}
/* the plan */
#results{scroll-margin-top:64px}
.results-section.pv-on{padding:88px max(16px,4vw) 72px;background:#f7f2ea}
.pv-on .results-wrap{max-width:1100px}
.pv-on .results-head,.pv-on .results-save-nudge,.pv-on .results-actions{display:none}
.pv-has-plan #plan{display:none}
.pv-top{position:relative;border-radius:22px;overflow:hidden;background:#0f0f23;color:#fff;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);min-height:240px}
.pv-top-t{padding:28px 30px;display:flex;flex-direction:column;gap:10px;position:relative;z-index:1;min-width:0}
.pv-eye{font-size:.78rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#5ee6cc;margin:0}
.pv-top h2{font:700 clamp(2rem,4.4vw,3.2rem)/1.02 'DM Sans',sans-serif;letter-spacing:-.025em;margin:0;color:#fff;overflow-wrap:anywhere}
.pv-meta-l{margin:0;color:#c9cbe0;font-size:.98rem;line-height:1.5}
.pv-chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:4px}
.pv-chip{display:inline-flex;align-items:center;gap:7px;background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.16);color:#fff;border-radius:999px;padding:6px 12px 6px 8px;font:600 .85rem 'DM Sans',sans-serif;text-decoration:none;cursor:default}
.pv-chip svg{width:22px;height:22px;flex:0 0 auto}
button.pv-chip,a.pv-chip{cursor:pointer}button.pv-chip:hover,a.pv-chip:hover{background:rgba(255,255,255,.18)}
.pv-chip.pv-hot{background:#E94560;border-color:#E94560}
.pv-top-p{position:relative;min-height:200px}
.pv-top-p img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.pv-top-p::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#0f0f23 0,rgba(15,15,35,0) 45%);z-index:1}
.pv-top-p.pv-none{background:radial-gradient(circle at 70% 40%,#26265a 0,#0f0f23 70%)}
.pv-top-p.pv-none::after{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(94,230,204,.35) 1.2px,transparent 1.4px);background-size:18px 18px;mask-image:linear-gradient(90deg,transparent,#000 60%)}
.pv-fx{display:none;background:#fff;border-radius:16px;margin:12px 0 0;padding:16px 18px;border:1px solid #e6e0d6}
.pv-fx.on{display:flex;flex-wrap:wrap;gap:10px;align-items:flex-end}
.pv-fx label{font-size:.78rem;font-weight:700;color:#3b3f48;display:block;margin-bottom:4px}
.pv-fx input,.pv-fx select{font:600 .95rem 'DM Sans',sans-serif;padding:9px 10px;border:1px solid #ddd5c8;border-radius:10px;background:#fbf8f3;max-width:100%}
.pv-fx input{width:110px}
.pv-fx output{font:700 1.1rem 'DM Sans',sans-serif;color:#0f0f23;padding:8px 0;min-width:0}
.pv-fx small{flex-basis:100%;color:#6b7080;font-size:.78rem}
.pv-tabs{position:sticky;top:60px;z-index:5;background:#f7f2ea;margin:18px 0 0;padding:10px 0 8px}
.pv-tabrow{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;padding:2px 2px 4px;scroll-snap-type:x proximity}
.pv-tabrow::-webkit-scrollbar{display:none}
.pv-tab{flex:0 0 auto;display:inline-flex;align-items:center;gap:8px;border:1px solid #e3dccf;background:#fff;color:#2b2f38;border-radius:14px;padding:8px 14px 8px 9px;font:700 .9rem 'DM Sans',sans-serif;cursor:pointer;scroll-snap-align:start;white-space:nowrap}
.pv-tab svg{width:26px;height:26px}
.pv-tab[aria-selected="true"]{background:#0f0f23;color:#fff;border-color:#0f0f23}
.pv-tab i{font-style:normal;font-size:.74rem;font-weight:700;background:#e8f6f2;color:#00806b;border-radius:999px;padding:2px 7px}
.pv-tab[aria-selected="true"] i{background:#00C9A7;color:#fff}
.pv-dnav{display:none;align-items:center;gap:6px;margin-top:8px}
.pv-dnav.on{display:flex}
.pv-drow{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;flex:1;min-width:0}
.pv-drow::-webkit-scrollbar{display:none}
.pv-dc{flex:0 0 auto;border:1px solid #e3dccf;background:#fbf8f3;border-radius:10px;padding:5px 10px;font:600 .82rem/1.2 'DM Sans',sans-serif;color:#3b3f48;cursor:pointer;text-align:left}
.pv-dc small{display:block;font-weight:500;color:#7a7f8a;font-size:.72rem}
.pv-dc.on{background:#00C9A7;border-color:#00C9A7;color:#fff}.pv-dc.on small{color:#e6fffa}
.pv-da{flex:0 0 auto;width:34px;height:34px;border-radius:50%;border:1px solid #e3dccf;background:#fff;font-size:1rem;cursor:pointer;color:#0f0f23}
.pv-on .results-body{gap:0;font-size:1rem;display:flex;flex-direction:column}
.pv-on .pv-intro{background:#fff;border-radius:18px;padding:18px 22px;margin:0 0 14px;border:1px solid #ece5d9}
.pv-on .pv-intro p{margin:0 0 6px;color:#3b3f48;line-height:1.6;font-size:.98rem}.pv-on .pv-intro p:last-child{margin:0}
.pv-tabbed .pv-intro{display:none;order:2;margin:14px 0 0}.pv-tabbed .pv-intro.pv-show{display:block}
.pv-on .result-card{border:0;border-radius:20px;box-shadow:0 1px 0 #e6e0d6,0 10px 30px rgba(15,15,35,.06);background:#fff}
.pv-tabbed .result-card{display:none}.pv-tabbed .result-card.pv-cur{display:block;animation:pvIn .2s ease}
.pv-tabbed .result-card-header{cursor:default;background:#fff;padding:22px 26px 6px;border:0!important}
.pv-tabbed .result-card-header:hover{background:#fff}
.pv-tabbed .result-card-chevron{display:none}
.pv-on .result-card-title{font:700 1.5rem/1.15 'DM Sans',sans-serif;letter-spacing:-.015em;color:#0f0f23}
.pv-tabbed .result-card-body,.pv-tabbed .result-card.open .result-card-body{max-height:none;overflow:visible;padding:10px 26px 26px}
.pv-on .result-card-body p{font-size:.98rem;color:#3b3f48;line-height:1.6;margin:0 0 8px}
.pv-on .result-card-body h4{font:700 .8rem 'DM Sans',sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#00806b;margin:14px 0 8px}
.pv-on .result-card-body h4:first-child{margin-top:0}
.pv-ul>li{position:relative;padding:7px 0 7px 18px;border-bottom:1px solid #f1ece4;font-size:.97rem;line-height:1.55;color:#2b2f38}
.pv-ul>li:last-child{border-bottom:0}
.pv-ul>li::before{content:"";position:absolute;left:2px;top:15px;width:7px;height:7px;border-radius:50%;background:#00C9A7}
.pv-ul .pv-ul{margin:4px 0 0}.pv-ul .pv-ul>li{border:0;padding:3px 0 3px 16px;font-size:.93rem;color:#4a4f5a}
.pv-ul .pv-ul>li::before{width:5px;height:5px;background:#c9c2b5;top:12px}
.pv-chk>li{padding-left:0}.pv-chk>li::before{display:none}
.pv-chk label{display:flex;gap:11px;align-items:flex-start;cursor:pointer;font-weight:400;font-size:.97rem;margin:0;color:#2b2f38}
.pv-chk input{appearance:none;-webkit-appearance:none;flex:0 0 22px;width:22px;height:22px;border:2px solid #cfc7b9;border-radius:7px;margin:1px 0 0;background:#fff;cursor:pointer;display:grid;place-items:center;transition:background .15s,border-color .15s}
.pv-chk input:checked{background:#00C9A7;border-color:#00C9A7}
.pv-chk input:checked::after{content:"";width:6px;height:11px;border:solid #fff;border-width:0 2.5px 2.5px 0;transform:rotate(45deg) translate(-1px,-1px)}
.pv-chk input:checked+span{color:#9a9ea8;text-decoration:line-through}
.pv-grps{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}
.pv-grp{background:#fbf8f3;border:1px solid #efe8dc;border-radius:16px;padding:16px 18px;min-width:0}
.pv-grp .pv-ul>li{border-color:#efe8dc}
.pv-facts{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px;margin:4px 0 10px}
.pv-fact{background:#fbf8f3;border:1px solid #efe8dc;border-radius:14px;padding:14px 16px;min-width:0}
.pv-fact>b{display:block;font-size:.78rem;letter-spacing:.06em;text-transform:uppercase;color:#00806b;margin-bottom:4px}
.pv-fact>span{font-size:.96rem;line-height:1.55;color:#2b2f38}
.pv-days{display:grid;grid-auto-flow:column;grid-auto-columns:calc(50% - 7px);gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;padding:2px 0 6px}
.pv-days::-webkit-scrollbar{display:none}
.pv-day{scroll-snap-align:start;background:#fbf8f3;border:1px solid #efe8dc;border-radius:18px;padding:18px 20px;min-width:0}
.pv-on .result-card-body .pv-dh{text-transform:none;letter-spacing:-.01em;font-size:1.15rem;color:#0f0f23;margin:0 0 12px;line-height:1.25}
.pv-dn{display:block;font-size:.76rem;letter-spacing:.06em;text-transform:uppercase;color:#E94560;margin-bottom:4px}
.pv-slots{list-style:none;margin:0;padding:0;position:relative}
.pv-slots::before{content:"";position:absolute;left:13px;top:10px;bottom:10px;width:2px;background:#e6dfd3}
.pv-slots .pv-s{position:relative;padding:0 0 14px 40px;font-size:.95rem;line-height:1.5;color:#2b2f38}
.pv-slots .pv-s::before{content:"";position:absolute;left:4px;top:1px;width:20px;height:20px;border-radius:50%;background:#fff;border:2px solid #c9c2b5}
.pv-slots .pv-sm::before{background:#ffe3a3;border-color:#f0b429}.pv-slots .pv-sa::before{background:#ffd0a1;border-color:#f08a24}
.pv-slots .pv-se::before{background:#c9cbe8;border-color:#5b5fa8}.pv-slots .pv-st::before{background:#bff2e6;border-color:#00C9A7}
.pv-slots .pv-s b{display:block;margin-bottom:2px;font-size:.76rem;letter-spacing:.06em;text-transform:uppercase;color:#7a7f8a}
.pv-slots .pv-st span{color:#00806b}
.pv-pl{color:#7a7f8a;font-weight:500}
.pv-foot{display:flex;flex-direction:column;gap:14px;margin-top:16px}
.pv-pn{display:flex;justify-content:space-between;gap:10px}
.pv-pn button{border:1px solid #e3dccf;background:#fff;border-radius:999px;padding:10px 16px;font:700 .9rem 'DM Sans',sans-serif;color:#0f0f23;cursor:pointer;max-width:48%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.pv-pn button[hidden]{display:none}
.pv-nx{display:grid;grid-template-columns:minmax(0,1fr);gap:12px;align-items:stretch}
/* the email card leads (owner, 12 Dec 2026: "the email me this plan is getting less priority") */
.pv-nx-l{position:relative;overflow:hidden;background:radial-gradient(60% 120% at 100% 0%,rgba(0,201,167,.22),transparent 60%),radial-gradient(50% 110% at 0% 100%,rgba(233,69,96,.2),transparent 60%),#13142e;color:#fff;border:1px solid #13142e;border-radius:24px;padding:28px 32px;min-width:0;box-shadow:0 22px 44px -22px rgba(15,15,35,.55)}
.pv-nx-l .pv-hi p{color:#c9cbe6}.pv-nx-l .pv-hi b{color:#fff;font-size:1.45rem}
.pv-nx-l .pv-mail{max-width:680px}.pv-nx-l .pv-mail input{background:#fff;border-color:#fff;padding:15px 20px;font-size:1.05rem}
.pv-nx-l .pv-mailb{padding:15px 24px;font-size:1.05rem;box-shadow:0 8px 22px rgba(233,69,96,.45)}
.pv-nx-l .pv-small,.pv-nx-l .pv-small a{color:#9ea1c8}.pv-nx-l .pv-edit{color:#c9cbe6}.pv-nx-l .pv-edit:hover{color:#fff}
.pv-nx-l .pv-mail-s{color:#e4e5f5}.pv-nx-l .pv-mail-s.pv-good{color:#5ee6cc}.pv-nx-l .pv-mail-s.pv-bad{color:#ff9fb0}
.pv-chip.pv-mailc{background:#fff;border-color:#fff;color:#13142e}.pv-chip.pv-mailc:hover{background:#f1eee8}.pv-chip.pv-mailc svg{color:#E94560}
.pv-hi{display:flex;gap:14px;align-items:center;margin:0 0 16px}
.pv-hi img{width:48px;height:48px;border-radius:14px;flex:0 0 auto;box-shadow:0 4px 12px rgba(15,15,35,.12)}
.pv-hi p{margin:0;font-size:1rem;line-height:1.45;color:#3b4050}.pv-hi b{display:block;font-size:1.2rem;color:#0f0f23;letter-spacing:-.01em}
.pv-mail{display:flex;gap:8px}
.pv-mail input{flex:1;min-width:0;border:1.5px solid #ddd5c7;border-radius:999px;padding:12px 18px;font:500 1rem 'DM Sans',sans-serif;background:#fbf8f3;color:#0f0f23}
.pv-mail input:focus{outline:none;border-color:#00C9A7;background:#fff;box-shadow:0 0 0 3px rgba(0,201,167,.18)}
.pv-mailb{display:inline-flex;align-items:center;gap:8px;border:0;border-radius:999px;background:#E94560;color:#fff;padding:12px 20px;font:700 .98rem 'DM Sans',sans-serif;cursor:pointer;white-space:nowrap;box-shadow:0 6px 16px rgba(233,69,96,.28)}
.pv-mailb:hover{background:#d63a54}.pv-mailb:disabled{opacity:.7;cursor:wait}
.pv-mail-s{margin:10px 0 0;font-size:.9rem;color:#3b4050;min-height:0}.pv-mail-s:empty{display:none}
.pv-mail-s.pv-good{color:#00806b;font-weight:600}.pv-mail-s.pv-bad{color:#c0283f}
.pv-yes{margin:14px 0 0;background:#eafaf6;border:1px solid #bfeee3;border-radius:16px;padding:14px 16px;display:flex;flex-wrap:wrap;align-items:center;gap:10px 14px}
.pv-yes[hidden]{display:none}.pv-yes>p:first-child{margin:0;flex:1 1 260px;font-size:.93rem;line-height:1.45;color:#2b2f38}.pv-yes b{color:#0f0f23}
.pv-yesb{border:0;border-radius:999px;background:#0f0f23;color:#fff;padding:10px 20px;font:700 .92rem 'DM Sans',sans-serif;cursor:pointer}.pv-yesb:disabled{opacity:.6;cursor:default}
.pv-yes-s{margin:0;flex-basis:100%;font-size:.88rem;color:#3b4050}.pv-yes-s:empty{display:none}.pv-yes-s.pv-bad{color:#c0283f}
.pv-yes.pv-done .pv-yesb{display:none}.pv-yes.pv-done .pv-yes-s{color:#00806b;font-weight:700}
.pv-small{margin:10px 0 0;font-size:.8rem;color:#6b7080}.pv-small a{color:#6b7080}
.pv-edit{margin-top:14px;border:0;background:none;padding:0;font:700 .88rem 'DM Sans',sans-serif;color:#5f6470;text-decoration:underline;text-underline-offset:3px;cursor:pointer}.pv-edit:hover{color:#0f0f23}
.pv-acts{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:12px}
.pv-nx-r{display:flex;flex-wrap:wrap;gap:12px;min-width:0}
.pv-big{flex:1 1 280px;display:flex;align-items:center;gap:12px;text-align:left;border-radius:18px;padding:12px 16px;cursor:pointer;font-family:'DM Sans',sans-serif;transition:transform .15s,box-shadow .15s;min-width:0}
.pv-big:hover{transform:translateY(-2px);box-shadow:0 10px 24px rgba(15,15,35,.14)}
.pv-again,.pv-friend{background:#fff;color:#0f0f23;border:1px solid #e3dccf;box-shadow:0 4px 12px -8px rgba(15,15,35,.2)}
.pv-friend:hover,.pv-again:hover{border-color:#00C9A7}
.pv-bi{width:40px;height:40px;border-radius:12px;display:grid;place-items:center;flex:0 0 auto;background:#13142e}
.pv-friend .pv-bi{background:#00a68a}
.pv-bi svg{width:24px;height:24px}
.pv-bt{min-width:0}.pv-bt b{display:block;font-size:1.05rem;line-height:1.25}.pv-bt small{display:block;font-size:.84rem;margin-top:3px;opacity:.78;line-height:1.35}
.pv-fr{display:flex;gap:8px;flex-wrap:wrap}.pv-fr[hidden]{display:none}.pv-fr a{text-decoration:none}
.pv-act{display:inline-flex;align-items:center;gap:6px;border:1px solid #e3dccf;background:#fbf8f3;border-radius:999px;padding:9px 14px;font:700 .86rem 'DM Sans',sans-serif;color:#0f0f23;cursor:pointer}
.pv-act:hover{border-color:#00C9A7}
.pv-act.pv-pri{background:#00C9A7;border-color:#00C9A7;color:#fff}
.pv-act.pv-wa{background:#25D366;border-color:#25D366;color:#fff}
.pv-acts .pv-sp{flex:1}
.pv-act.pv-ghost{background:none;border-color:transparent;color:#5f6470}
.pv-note{margin:0;font-size:.82rem;color:#6b7080;text-align:center}
.pv-toast{position:fixed;left:50%;bottom:calc(24px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);background:#0f0f23;color:#fff;padding:10px 18px;border-radius:999px;font:600 .9rem 'DM Sans',sans-serif;z-index:100000;opacity:0;transition:opacity .2s;pointer-events:none}
.pv-toast.on{opacity:1}
#ps-history{max-width:1100px!important;padding:0 max(16px,4vw)!important;margin:48px auto!important;position:relative;z-index:1}
#ps-history h2{font:700 1.8rem 'DM Sans',sans-serif!important;letter-spacing:-.02em}
#ps-history h2 span{display:none}
.ps-trip-card{border:1px solid #ece5d9!important;box-shadow:none!important;border-radius:18px!important}
@media (max-width:860px){.pv-top{grid-template-columns:1fr}.pv-top-p{min-height:150px;order:-1}.pv-top-p::before{background:linear-gradient(0deg,#0f0f23 0,rgba(15,15,35,0) 55%)}
.pv-days{grid-auto-columns:88%}}
@media (max-width:600px){.results-section.pv-on{padding:68px 16px 56px}.pv-chips{gap:6px}.pv-chip{font-size:.8rem;padding:5px 10px 5px 7px}.pv-chip svg{width:18px;height:18px}.pv-top-t{gap:8px}.pv-top{border-radius:18px}.pv-top-t{padding:4px 20px 22px}
.pv-tabbed .result-card-header{padding:18px 18px 4px}.pv-tabbed .result-card-body,.pv-tabbed .result-card.open .result-card-body{padding:8px 18px 20px}
.pv-on .result-card-title{font-size:1.3rem}.pv-grps,.pv-facts{grid-template-columns:1fr}.pv-row{gap:10px}
.pv-steps li{font-size:0;gap:0;justify-content:center}.pv-steps li span{font-size:.78rem}.pv-steps li.on{font-size:.8rem;gap:7px;flex:2.2;justify-content:flex-start}
.pv-mail{flex-direction:column}.pv-mailb{justify-content:center;padding:14px 20px}.pv-nx-l{padding:20px 18px}
.pv-big{padding:12px 14px}.pv-nx-l{padding:22px 18px}.pv-tabs{top:56px}}
@media (max-width:860px){.pv-nx{grid-template-columns:1fr}}
@media print{.pv-tabs,.pv-foot,.pv-fx,.pv-chips{display:none!important}.pv-top{display:block;background:#fff;color:#000;min-height:0}.pv-top-p{display:none}
.pv-top h2,.pv-meta-l{color:#000}.pv-tabbed .result-card,.pv-tabbed .pv-intro{display:block!important}
.pv-days{display:block}.pv-day{margin-bottom:10px;break-inside:avoid}.pv-grps,.pv-facts{display:block}.pv-grp,.pv-fact{margin-bottom:8px;break-inside:avoid}}
"""

JS = r"""
(function(){
'use strict';
window.PS_PLAN_V2=true;
var IC=__ICONS__,DESTS=__DESTS__;
var SV={mail:'<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3" fill="none" stroke="currentColor" stroke-width="2"/><path d="M4 7l8 6 8-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>',plus:'<svg viewBox="0 0 32 32" width="30" height="30" aria-hidden="true"><circle cx="16" cy="16" r="14" fill="#00C9A7"/><path d="M16 9v14M9 16h14" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>',send:'<svg viewBox="0 0 32 32" width="30" height="30" aria-hidden="true"><circle cx="16" cy="16" r="14" fill="#FFD166"/><path d="M8 15.5l15-6.5-4.5 15-3.5-5.5z" fill="#fff" stroke="#0f0f23" stroke-width="1.8" stroke-linejoin="round"/><path d="M15 18.5l8-9.5" stroke="#0f0f23" stroke-width="1.8"/></svg>'};
var KINDS=[['start',/starter plan/i,'Start here'],['pack',/packing/i,'Packing'],['days',/day[- ]by[- ]day|itinerary/i,'Day by day'],['brief',/briefing/i,'Briefing'],
['custom',/custom|etiquette/i,'Customs'],['do',/activit|things to do/i,'Things to do'],['stay',/hotel|accommodation|where to stay/i,'Stays'],
['travel',/travel day/i,'Travel day'],['remind',/reminder|timeline|week before/i,'Reminders'],['safe',/safety|health/i,'Safety'],
['money',/budget/i,'Budget'],['book',/essential/i,'Book']];
function kindOf(t){for(var i=0;i<KINDS.length;i++)if(KINDS[i][1].test(t))return KINDS[i];return ['other',null,t.length>22?t.slice(0,20)+'…':t];}
function esc(t){return String(t).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
var EMO=/^(?:[←-⯿☀-➿️‍⃣]|\uD83C[\uDC00-\uDFFF]|\uD83D[\uDC00-\uDFFF]|\uD83E[\uDD00-\uDFFF]|\s)+/;
function clean(t){return t.replace(EMO,'');}
function inl(t){
  t=t.replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>').replace(/(^|[\s(])\*([^*\s][^*]*?)\*(?=[\s).,:;!?]|$)/g,'$1<em>$2</em>');
  return t.replace(/\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)/g,function(m,a,u){
    if(/^https:\/\/(www\.)?packsmartapp\.com\//.test(u))return '<a href="'+u.replace(/^https:\/\/(www\.)?packsmartapp\.com/,'')+'">'+a+'</a>';
    return '<a href="'+u+'" target="_blank" rel="nofollow noopener sponsored">'+a+'</a> <small class="pv-pl">(partner link)</small>';});
}
var BOX=/^(☐|☑|✅|\[[ xX]?\])\s*/;
/* tabs come only from the plan's main headings: the shallowest heading level (1 to 3) used at least twice;
   deeper headings stay inside their tab; then parts of one kind merge into one tab and every "Day N" part goes
   into Day by day (owner, 12 Dec 2026: a 22-day plan had six Customs tabs and its days at the end of the row) */
function parse(md){
  var secs=[],cur=null,intro=[],L=String(md||'').replace(/\r/g,'').split('\n'),cnt={},top=0;
  L.forEach(function(r){var h=r.trim().match(/^(#{1,3})\s+\S/);if(h)cnt[h[1].length]=(cnt[h[1].length]||0)+1;});
  [1,2,3].some(function(v){if(cnt[v]>=2){top=v;return true;}});
  if(!top)[1,2,3].some(function(v){if(cnt[v]){top=v;return true;}});
  L.forEach(function(raw){
    var line=raw.trim();if(!line||/^([-*_])\1{2,}$/.test(line))return;
    var ind=raw.match(/^[ \t]*/)[0].replace(/\t/g,'    ').length,h=line.match(/^(#{1,6})\s+(.*)$/),row;
    if(h&&h[1].length===top){cur={title:clean(h[2].replace(/\*\*/g,'').trim()),rows:[]};secs.push(cur);return;}
    if(h&&h[1].length<top&&!cur)return;
    if(h)row={h:1,x:clean(h[2].replace(/\*\*/g,'').replace(/:\s*$/,''))};
    else if(/^\*\*[^*]+\*\*:?$/.test(line))row={h:1,x:clean(line.replace(/\*\*/g,'').replace(/:\s*$/,''))};
    else{var m=line.match(/^(?:[-*+•]|\d+[.)])\s+(.*)$/),x=m?m[1]:line,box=BOX.test(x);row={li:!!(m||box),x:x.replace(BOX,''),ind:ind};}
    (cur?cur.rows:intro).push(row);
  });
  var out=[],by={};
  secs.forEach(function(x){var k=kindOf(x.title)[0],to=null;
    if(k!=='days'&&DAY.test(x.title.replace(/\*\*/g,''))){to=by.days;if(!to){to={title:'Day-by-day itinerary',rows:[]};by.days=to;out.push(to);}}
    else if(k!=='other'&&by[k])to=by[k];
    if(to){to.rows.push({h:1,x:x.title});to.rows=to.rows.concat(x.rows);}else{out.push(x);by[k]=by[k]||x;}});
  return {intro:intro,secs:out};
}
function tree(rows){
  var out=[],st=null;
  rows.forEach(function(r){
    if(r.h){out.push(r);st=null;return;}
    if(!r.li){out.push({p:r.x});st=null;return;}
    var n={x:r.x,ind:r.ind,kids:[]};
    if(!st){var u={ul:[]};out.push(u);st=[{ind:-1,kids:u.ul}];}
    while(st.length>1&&st[st.length-1].ind>=r.ind)st.pop();
    st[st.length-1].kids.push(n);st.push(n);
  });
  return out;
}
function ul(ns,chk){return '<ul class="pv-ul'+(chk?' pv-chk':'')+'">'+ns.map(function(n){var t=inl(n.x);
  return '<li>'+(chk&&!n.kids.length?'<label><input type="checkbox"><span>'+t+'</span></label>':'<span>'+t+'</span>')+(n.kids.length?ul(n.kids,chk):'')+'</li>';}).join('')+'</ul>';}
function blocks(bs,chk){return bs.map(function(b){if(b.h)return '<h4>'+inl(b.x)+'</h4>';if(b.p!=null)return '<p>'+inl(b.p)+'</p>';return ul(b.ul,chk);}).join('');}
function expand(bs){var o=[];bs.forEach(function(b){
  if(b.ul&&b.ul.some(function(n){return n.kids.length;})){var loose=[];b.ul.forEach(function(n){
    if(n.kids.length){if(loose.length){o.push({ul:loose});loose=[];}o.push({h:1,x:clean(n.x.replace(/\*\*/g,'').replace(/:\s*$/,''))});o.push({ul:n.kids});}else loose.push(n);});
    if(loose.length)o.push({ul:loose});}else o.push(b);});return o;}
function groups(bs,chk){var g=[],c=null;bs.forEach(function(b){if(b.h){c={t:b.x,b:[]};g.push(c);}else{if(!c){c={t:'',b:[]};g.push(c);}c.b.push(b);}});
  if(g.length<2)return blocks(bs,chk);
  return '<div class="pv-grps">'+g.map(function(c){return '<div class="pv-grp">'+(c.t?'<h4>'+inl(c.t)+'</h4>':'')+blocks(c.b,chk)+'</div>';}).join('')+'</div>';}
var LAB=/^\*\*([^*]+?)\*\*\s*:?\s*([\s\S]*)$/;
function facts(bs){return bs.map(function(b){
  if(!b.ul)return blocks([b]);
  var ok=b.ul.length>1&&b.ul.every(function(n){return LAB.test(clean(n.x));});
  if(!ok)return ul(b.ul);
  return '<div class="pv-facts">'+b.ul.map(function(n){var m=clean(n.x).match(LAB);
    return '<div class="pv-fact"><b>'+inl(m[1].replace(/:\s*$/,''))+'</b><span>'+inl(m[2].replace(/^:\s*/,''))+'</span>'+(n.kids.length?ul(n.kids):'')+'</div>';}).join('')+'</div>';}).join('');}
var DAY=/^(Days?\s+\d+(?:\s*[-–&]\s*\d+)?)\s*(?:\(([^)]*)\))?\s*[:\-–—]?\s*([\s\S]*)$/i;
function days(bs){
  var flat=[];bs.forEach(function(b){if(b.h)flat.push(b.x);else if(b.p!=null)flat.push(b.p);else b.ul.forEach(function w(n){flat.push(n.x);n.kids.forEach(w);});});
  var pre=[],ds=[],d=null;
  flat.forEach(function(t){var m=clean(t).replace(/\*\*/g,'').match(DAY);
    if(m){d={n:m[1],date:m[2]||'',title:m[3]||'',s:[]};ds.push(d);return;}
    (d?d.s:pre).push(t);});
  if(ds.length<2)return blocks(bs);
  return pre.map(function(p){return '<p>'+inl(p)+'</p>';}).join('')+'<div class="pv-days">'+ds.map(function(d,i){
    return '<div class="pv-day" data-day="'+i+'"><h4 class="pv-dh"><span class="pv-dn">'+esc(d.n)+(d.date?' · '+esc(d.date):'')+'</span>'+inl(d.title.replace(/:\s*$/,''))+'</h4><ul class="pv-slots">'+
      d.s.map(function(s){var c=clean(s),m=c.match(LAB),k=m?m[1].replace(/:\s*$/,''):'',
        key=/morning|breakfast/i.test(k)?'m':/afternoon|lunch/i.test(k)?'a':/evening|night|dinner/i.test(k)?'e':/tip/i.test(k)?'t':'o';
        return '<li class="pv-s pv-s'+key+'">'+(k?'<b>'+inl(k)+'</b>':'')+'<span>'+inl(m?m[2]:c)+'</span></li>';}).join('')+'</ul></div>';}).join('')+'</div>';
}
var CHEV='<svg class="result-card-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"></polyline></svg>';
function card(sec){
  var k=kindOf(sec.title)[0],bs=tree(sec.rows),body;
  if(k==='pack'||k==='remind')body=groups(expand(bs),1);
  else if(k==='days')body=days(bs);
  else if(k==='brief'||k==='custom'||k==='safe'||k==='travel'||k==='money')body=facts(bs);
  else if(k==='do'||k==='stay'||k==='book')body=groups(expand(bs));
  else body=blocks(bs);
  return '<div class="result-card open pv-sec" data-pv="'+k+'"><div class="result-card-header" onclick="this.parentElement.classList.toggle(\'open\')"><h3 class="result-card-title">'+inl(sec.title)+'</h3>'+CHEV+'</div><div class="result-card-body">'+body+'</div></div>';
}
function val(id){var e=document.getElementById(id);return e?e.value:'';}
window.mdToHtml=function(md){
  var p=parse(md),mode=(document.querySelector('.mode-btn.active')||{dataset:{}}).dataset.v||'';
  var meta='<div class="pv-meta" hidden data-dest="'+esc(val('destination'))+'" data-start="'+esc(val('startDate'))+'" data-end="'+esc(val('endDate'))+'" data-ad="'+esc(val('adults'))+'" data-kid="'+esc(val('kids'))+'" data-mode="'+esc(mode)+'"></div>';
  document.body.classList.add('pv-has-plan');
  var sg=window.PV_SIG;window.PV_SIG=null;try{if(sg&&sg.sig)localStorage.setItem('pv_md',JSON.stringify({md:md,sig:sg.sig,trip:sg.trip,ts:Date.now()}));else localStorage.removeItem('pv_md');}catch(e){}
  return meta+(p.intro.length?'<div class="pv-intro">'+blocks(tree(p.intro))+'</div>':'')+p.secs.map(card).join('');
};

/* ---------- the view around the plan ---------- */
var R=document.getElementById('results'),B=document.getElementById('resBody');
if(!R||!B)return;
var top,tabs,foot,fx,toast,cur=0,list=[],wxFor='';
function el(tag,cls,html){var e=document.createElement(tag);if(cls)e.className=cls;if(html!=null)e.innerHTML=html;return e;}
function say(m){if(!toast){toast=el('div','pv-toast');toast.setAttribute('role','status');document.body.appendChild(toast);}toast.textContent=m;toast.classList.add('on');clearTimeout(say.t);say.t=setTimeout(function(){toast.classList.remove('on');},2400);}
function pd(s){var m=/^(\d{4})-(\d\d)-(\d\d)$/.exec(s||'');return m?new Date(+m[1],m[2]-1,+m[3]):null;}
function fmt(d,y){return d.toLocaleDateString('en-GB',y?{day:'numeric',month:'short',year:'numeric'}:{day:'numeric',month:'short'});}
function findDest(t){t=(t||'').toLowerCase();for(var i=0;i<DESTS.length;i++)for(var j=0;j<DESTS[i][0].length;j++){var k=DESTS[i][0][j];
  if(new RegExp('(^|[^a-z])'+k.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'([^a-z]|$)').test(t))return DESTS[i];}return null;}
function save(){try{var s=JSON.parse(localStorage.getItem('ps_plan')||'null');if(s){s.html=B.innerHTML;localStorage.setItem('ps_plan',JSON.stringify(s));}}catch(e){}}
/* a place typed in lower case shows capitalised ("london" -> "London"); anything else as typed */
function capName(t){return t===t.toLowerCase()?t.replace(/(^|[\s,(\/-])([a-z])/g,function(m,x,y){return x+y.toUpperCase();}):t;}
function header(){
  var m=B.querySelector('.pv-meta'),d=m?m.dataset:{},dest=(document.getElementById('resDest').textContent||d.dest||'').trim();
  var s=pd(d.start),e=pd(d.end),bits=[];
  if(s&&e){var n=Math.round((e-s)/864e5)+1;bits.push(fmt(s)+' – '+fmt(e,1),n+(n===1?' day':' days'));}
  if(d.ad){var a=+d.ad||0,k=+d.kid||0;bits.push(a+(a===1?' adult':' adults')+(k?', '+k+(k===1?' kid':' kids'):''));}
  if(d.mode)bits.push({flight:'Flying',car:'Road trip',bus:'By bus',train:'By train',boat:'By boat'}[d.mode]||'');
  var hit=findDest(dest),chips='';
  if(s){var today=new Date();today.setHours(0,0,0,0);var g=Math.round((s-today)/864e5);
    if(g>1)chips+='<span class="pv-chip pv-hot">'+IC.days+'Leaves in '+g+' days</span>';else if(g===1)chips+='<span class="pv-chip pv-hot">'+IC.days+'Leaves tomorrow</span>';else if(g===0)chips+='<span class="pv-chip pv-hot">'+IC.days+'Leaves today</span>';}
  chips+='<button type="button" class="pv-chip pv-mailc">'+SV.mail+'Email me this plan</button>';
  chips+='<span class="pv-chip pv-wx" hidden></span><button type="button" class="pv-chip pv-fxb">'+IC.money+'Money converter</button>';
  if(hit)chips+='<a class="pv-chip" href="'+hit[3]+'?src=plan">'+IC.book+'Our '+esc(hit[2])+' →</a>';
  top.innerHTML='<div class="pv-top-t"><p class="pv-eye">Your trip plan</p><h2>'+esc(capName(dest))+'</h2><p class="pv-meta-l">'+esc(bits.filter(Boolean).join(' · '))+'</p><div class="pv-chips">'+chips+'</div></div>'+
    '<div class="pv-top-p'+(hit?'':' pv-none')+'">'+(hit?'<img src="'+hit[1]+'" alt="">':'')+'</div>';
  top.querySelector('.pv-mailc').addEventListener('click',function(){try{gtag('event','plan_action',{action:'mailchip'});}catch(x){}
    var c=foot.querySelector('.pv-nx-l');c.scrollIntoView({behavior:'smooth',block:'center'});setTimeout(function(){var i=document.getElementById('pvMail');if(i)i.focus({preventScroll:true});},450);});
  top.querySelector('.pv-fxb').addEventListener('click',function(){fx.classList.toggle('on');if(fx.classList.contains('on'))fx.querySelector('input').focus();});
  if(dest&&wxFor!==dest){wxFor=dest;fetch('/api/weather?city='+encodeURIComponent(dest.split(',')[0])).then(function(r){return r.json();}).then(function(j){
    if(!j||!j.success||!j.weather)return;var w=j.weather,t=(w.description||'').toLowerCase(),ic=/rain|drizzle|storm|shower/.test(t)?IC.umbrella:/snow|sleet/.test(t)?IC.snow:IC.sun;
    var c=top.querySelector('.pv-wx');if(!c)return;c.innerHTML=ic+Math.round(w.temp)+'°C now · '+esc(w.description||'');c.hidden=false;}).catch(function(){});}
  var hc=top.querySelector('.pv-wx');if(hc&&hc.innerHTML)hc.hidden=false;
}
function fxBox(){
  fx=el('div','pv-fx');var opts=document.getElementById('currency').innerHTML.replace(/ selected/g,'');
  fx.innerHTML='<div><label for="pvFxA">Amount</label><input id="pvFxA" type="number" min="0" step="any" value="100"></div>'+
    '<div><label for="pvFxF">From</label><select id="pvFxF">'+opts+'</select></div><div><label for="pvFxT">To</label><select id="pvFxT">'+opts+'</select></div>'+
    '<output id="pvFxO" aria-live="polite"></output><small>Rates from a public exchange rate feed, for a rough idea only.</small>';
  var A=fx.querySelector('#pvFxA'),F=fx.querySelector('#pvFxF'),T=fx.querySelector('#pvFxT'),O=fx.querySelector('#pvFxO'),cache={};
  F.value=val('currency')||'USD';T.value=F.value==='EUR'?'USD':'EUR';
  function run(){var f=F.value,t=T.value,a=parseFloat(A.value);if(!(a>=0)){O.textContent='';return;}
    function show(r){O.textContent='= '+(a*r[t]).toLocaleString('en-GB',{maximumFractionDigits:2})+' '+t;}
    if(cache[f]){show(cache[f]);return;}O.textContent='…';
    fetch('https://api.exchangerate-api.com/v4/latest/'+f).then(function(r){return r.json();}).then(function(j){if(j&&j.rates){cache[f]=j.rates;show(j.rates);}else O.textContent='No rate right now';}).catch(function(){O.textContent='No rate right now';});}
  [A,F,T].forEach(function(x){x.addEventListener('input',run);x.addEventListener('change',run);});
  fx.run=run;return fx;
}
function act(i,user){
  if(!list.length)return;cur=Math.max(0,Math.min(list.length-1,i));
  list.forEach(function(c,j){c.el.classList.toggle('pv-cur',j===cur);c.tab.setAttribute('aria-selected',j===cur?'true':'false');c.tab.tabIndex=j===cur?0:-1;});
  var intro=B.querySelector('.pv-intro');if(intro)intro.classList.toggle('pv-show',cur===0);
  var c=list[cur],row=c.tab.parentNode;row.scrollTo({left:Math.max(0,c.tab.offsetLeft-row.offsetLeft-40),behavior:user?'smooth':'auto'});
  dayNav(c.el);
  var p=foot.querySelector('.pv-prev'),n=foot.querySelector('.pv-next2');
  p.hidden=cur===0;n.hidden=cur===list.length-1;
  if(cur>0)p.textContent='← '+list[cur-1].label;if(cur<list.length-1)n.textContent='Next: '+list[cur+1].label+' →';
  if(user){var y=fx.getBoundingClientRect().bottom+window.scrollY-60;if(window.scrollY>y+4)window.scrollTo({top:y,behavior:'smooth'});}
  try{gtag('event','plan_tab',{tab:c.kind});}catch(e){}
}
function dayNav(card){
  var dn=tabs.querySelector('.pv-dnav'),box=card.querySelector('.pv-days');
  if(!box){dn.classList.remove('on');return;}
  var ds=[].slice.call(box.querySelectorAll('.pv-day')),row=dn.querySelector('.pv-drow');
  row.innerHTML=ds.map(function(d,i){var n=d.querySelector('.pv-dn'),t=(n?n.textContent:'Day '+(i+1)).split(' · ');
    return '<button type="button" class="pv-dc" data-i="'+i+'">'+esc(t[0])+(t[1]?'<small>'+esc(t[1])+'</small>':'')+'</button>';}).join('');
  dn.classList.add('on');
  function mark(){var w=ds[0].offsetWidth+14,i=Math.round(box.scrollLeft/w);[].forEach.call(row.children,function(b,j){b.classList.toggle('on',j===i);});
    var on=row.children[i];if(on)row.scrollLeft=Math.max(0,on.offsetLeft-row.offsetLeft-40);}
  function go(i){i=Math.max(0,Math.min(ds.length-1,i));box.scrollTo({left:ds[i].offsetLeft-box.offsetLeft,behavior:'smooth'});}
  row.onclick=function(e){var b=e.target.closest('.pv-dc');if(b)go(+b.dataset.i);};
  dn.querySelector('.pv-dl').onclick=function(){go(Math.round(box.scrollLeft/(ds[0].offsetWidth+14))-1);};
  dn.querySelector('.pv-dr').onclick=function(){go(Math.round(box.scrollLeft/(ds[0].offsetWidth+14))+1);};
  box.onscroll=function(){clearTimeout(box._t);box._t=setTimeout(mark,60);};
  setTimeout(mark,30);
}
function counts(){
  list.forEach(function(c){var all=c.el.querySelectorAll('.pv-chk input'),i=c.tab.querySelector('i');
    if(!all.length){if(i)i.remove();return;}var n=c.el.querySelectorAll('.pv-chk input:checked').length;
    if(!i){i=el('i');c.tab.appendChild(i);}i.textContent=n+'/'+all.length;});
}
/* "Email me this plan" (api/email-chat.js kind 'plan'): only a plan this browser got from the planner, with its signature */
function kept(){try{var k=JSON.parse(localStorage.getItem('pv_md')||'null');return k&&k.sig&&Date.now()-k.ts<864e5?k:null;}catch(e){return null;}}
function mail(e){
  e.preventDefault();var f=e.target,inp=f.querySelector('input'),btn=f.querySelector('button'),st=foot.querySelector('.pv-mail-s'),k=kept();
  st.className='pv-mail-s';
  if(!inp.checkValidity()||!inp.value.trim()){st.textContent='Please check your email address.';st.classList.add('pv-bad');inp.focus();return;}
  if(!k){st.textContent='Please make this plan again, then you can email it to yourself.';st.classList.add('pv-bad');return;}
  btn.disabled=true;st.textContent='Sending…';
  fetch('/api/email-chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({kind:'plan',email:inp.value.trim(),plan:k.md,sig:k.sig,trip:k.trip})})
    .then(function(r){return r.json().catch(function(){return {ok:false};});})
    .then(function(j){if(j&&j.ok){st.textContent='Sent to '+inp.value.trim()+'. If it is not there in a few minutes, look in spam or promotions.';st.classList.add('pv-good');
        var y=foot.querySelector('.pv-yes');if(y.dataset.to!==inp.value.trim()){y.dataset.to=inp.value.trim();y.classList.remove('pv-done');y.querySelector('.pv-yes-s').textContent='';y.querySelector('.pv-yesb').disabled=false;}y.hidden=false;
        try{gtag('event','plan_email',{step:'sent'});}catch(x){}try{if(window.fbq)fbq('trackCustom','EmailSent',{kind:'plan'});}catch(x){}}
      else{st.textContent=(j&&j.error)||'Sorry, the email could not be sent. Please try again later.';st.classList.add('pv-bad');}})
    .catch(function(){st.textContent='Sorry, the email could not be sent. Please try again later.';st.classList.add('pv-bad');})
    .then(function(){btn.disabled=false;});
}
/* "Want reminders for this trip? Yes please": a separate yes after the plan email (D58); MailerLite "Trip planner · reminders" */
function yes(){
  var y=foot.querySelector('.pv-yes'),btn=y.querySelector('.pv-yesb'),st=y.querySelector('.pv-yes-s'),k=kept();if(!k||!y.dataset.to)return;
  btn.disabled=true;st.className='pv-yes-s';st.textContent='One moment…';
  fetch('/api/email-chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({kind:'plan',update:true,tips:true,email:y.dataset.to,plan:k.md,sig:k.sig,trip:k.trip})})
    .then(function(r){return r.json().catch(function(){return {ok:false};});})
    .then(function(j){if(j&&j.ok){y.classList.add('pv-done');st.textContent='Done. We will email you before you leave'+(k.trip&&k.trip.d?' for '+k.trip.d.split(',')[0]:'')+'.';
        try{gtag('event','plan_tips_yes');}catch(x){}try{if(window.fbq)fbq('track','Lead',{content_name:'plan'});}catch(x){}}
      else{btn.disabled=false;st.textContent=(j&&j.error)||'Sorry, that did not work. Please try again.';st.classList.add('pv-bad');}})
    .catch(function(){btn.disabled=false;st.textContent='Sorry, that did not work. Please try again.';st.classList.add('pv-bad');});
}
/* "Send the planner to a friend": the empty planner, never this plan */
function FRIEND_URL(){var o=location.origin;return (/^https:\/\/(www\.packsmartapp\.com|packsmart-[a-z0-9-]+-packsmartapps-projects\.vercel\.app)$/.test(o)?o:'https://www.packsmartapp.com')+'/?src=planner_friend#plan';}
var FRIEND_TXT='I planned my trip on PackSmart. Tell it where you are going and it makes a day-by-day plan in about a minute. No sign-up.';
function copyTxt(t,ok){if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(function(){say(ok);},function(){say('Copy this: '+t);});else say('Copy this: '+t);}
function friend(){
  var u=FRIEND_URL(),box=foot.querySelector('.pv-fr');
  if(navigator.share){navigator.share({title:'PackSmart trip planner',text:FRIEND_TXT,url:u}).then(function(){try{gtag('event','plan_friend',{via:'sheet'});}catch(x){}},function(){});return;}
  var wa=box.querySelector('.pv-wa');wa.href='https://wa.me/?text='+encodeURIComponent(FRIEND_TXT+' '+u);
  wa.onclick=function(){try{gtag('event','plan_friend',{via:'wa'});}catch(x){}};
  box.hidden=!box.hidden;
}
function build(){
  if(!top){
    top=el('div','pv-top');fxBox();tabs=el('div','pv-tabs');
    tabs.innerHTML='<div class="pv-tabrow" role="tablist" aria-label="Parts of your plan"></div><div class="pv-dnav"><button type="button" class="pv-da pv-dl" aria-label="Previous day">‹</button><div class="pv-drow"></div><button type="button" class="pv-da pv-dr" aria-label="Next day">›</button></div>';
    foot=el('div','pv-foot');
    foot.innerHTML='<div class="pv-pn"><button type="button" class="pv-prev"></button><span></span><button type="button" class="pv-next2"></button></div>'+
      '<div class="pv-nx">'+
      '<div class="pv-nx-l"><div class="pv-hi"><img src="/favicon-v2-192.png" alt="" width="48" height="48"><p><b class="pv-hi-t">Your plan is ready.</b> Want it in your inbox, so it is with you on the trip?</p></div>'+
      '<form class="pv-mail" novalidate><label class="pv-sr" for="pvMail">Your email address</label><input id="pvMail" type="email" autocomplete="email" inputmode="email" placeholder="Your email address" required>'+
      '<button type="submit" class="pv-mailb">'+SV.mail+'<span>Email me this plan</span></button></form>'+
      '<p class="pv-mail-s" role="status" aria-live="polite"></p>'+
      '<div class="pv-yes" hidden><p><b>Want reminders for this trip?</b> A few short emails before you leave, timed to your dates. Stop them any time.</p>'+
      '<button type="button" class="pv-yesb">Yes please</button><p class="pv-yes-s" role="status" aria-live="polite"></p></div>'+
      '<p class="pv-small">One email with this plan. We don\'t add you to anything. <a href="/privacy-policy#plan-email-privacy">Privacy</a></p>'+
      '<button type="button" class="pv-edit" data-a="edit">Change details</button></div>'+
      '<div class="pv-nx-r">'+
      '<button type="button" class="pv-big pv-again" data-a="new"><span class="pv-bi">'+SV.plus+'</span><span class="pv-bt"><b>Plan another trip</b><small>A new plan for you, in about a minute</small></span></button>'+
      '<button type="button" class="pv-big pv-friend" data-a="friend"><span class="pv-bi">'+SV.send+'</span><span class="pv-bt"><b>Send the planner to a friend</b><small>An empty planner for their own trip. No sign-up.</small></span></button>'+
      '<div class="pv-fr" hidden><a class="pv-act pv-wa" target="_blank" rel="noopener">WhatsApp</a><button type="button" class="pv-act" data-a="frcopy">Copy link</button></div>'+
      '</div></div>';
    B.parentNode.insertBefore(top,B);B.parentNode.insertBefore(fx,B);B.parentNode.insertBefore(tabs,B);B.parentNode.insertBefore(foot,B.nextSibling);
    foot.querySelector('.pv-prev').onclick=function(){act(cur-1,1);};foot.querySelector('.pv-next2').onclick=function(){act(cur+1,1);};
    foot.querySelector('.pv-mail').addEventListener('submit',mail);foot.querySelector('.pv-yesb').addEventListener('click',yes);
    foot.querySelector('.pv-nx').addEventListener('click',function(e){var b=e.target.closest('[data-a]');if(!b)return;var a=b.dataset.a;
      try{gtag('event','plan_action',{action:a});}catch(x){}
      if(a==='friend')friend();
      else if(a==='frcopy')copyTxt(FRIEND_URL(),'Link copied');
      else if(a==='edit')back(false);else if(a==='new')back(true);});
    tabs.querySelector('.pv-tabrow').addEventListener('keydown',function(e){if(e.key==='ArrowRight'){act(cur+1,1);list[cur].tab.focus();}else if(e.key==='ArrowLeft'){act(cur-1,1);list[cur].tab.focus();}});
    B.addEventListener('change',function(e){var x=e.target;if(!x.matches||!x.matches('.pv-chk input'))return;x.toggleAttribute('checked',x.checked);counts();save();});
  }
  var cards=[].slice.call(B.children).filter(function(c){return c.classList.contains('result-card');});
  if(!cards.length){R.classList.remove('pv-on');B.classList.remove('pv-tabbed');return;}
  R.classList.add('pv-on');B.classList.add('pv-tabbed');header();
  var dn=(document.getElementById('resDest').textContent||'').trim().split(',')[0];foot.querySelector('.pv-hi-t').textContent=dn?'Your '+capName(dn)+' plan is ready.':'Your plan is ready.';
  var row=tabs.querySelector('.pv-tabrow');row.innerHTML='';
  list=cards.map(function(c,i){var t=(c.querySelector('.result-card-title')||{}).textContent||'',k=c.dataset.pv||kindOf(t)[0],label=kindOf(t)[2];
    KINDS.forEach(function(x){if(x[0]===k)label=x[2];});c.classList.add('open');
    var b=el('button','pv-tab',(IC[k]||IC.other)+'<span>'+esc(label)+'</span>');b.type='button';b.setAttribute('role','tab');b.onclick=function(){act(i,1);};row.appendChild(b);
    return {el:c,tab:b,kind:k,label:label};});
  var ORD=['start','days','pack','brief','do','stay','custom','travel','remind','safe','money','book','other'];
  list.forEach(function(c,i){c.o=(i===0&&c.kind==='other')?-1:ORD.indexOf(c.kind)*100+i;});list.sort(function(a,b){return a.o-b.o;});list.forEach(function(c){row.appendChild(c.tab);});
  list.forEach(function(c,i){c.tab.onclick=function(){act(i,1);};});
  counts();act(0);
}
function back(reset){
  R.style.display='none';document.body.classList.remove('pv-has-plan');
  if(reset){try{localStorage.removeItem('ps_plan');localStorage.removeItem('pv_md');}catch(e){}['destination','startDate','endDate'].forEach(function(id){var e=document.getElementById(id);if(e)e.value='';});}
  if(!reset){var m=B.querySelector('.pv-meta');if(m){var d=m.dataset,f={destination:d.dest,startDate:d.start,endDate:d.end,adults:d.ad,kids:d.kid};
    Object.keys(f).forEach(function(id){var e=document.getElementById(id);if(e&&!e.value&&f[id])e.value=f[id];});}}
  if(window.pvStep)window.pvStep(1,reset);
  var p=document.getElementById('plan');if(p)p.scrollIntoView({behavior:'smooth'});
}
window.newPlan=function(){back(true);};
function sync(){var on=R.style.display==='block';document.body.classList.toggle('pv-has-plan',on);if(on)build();}
new MutationObserver(sync).observe(R,{attributes:true,attributeFilter:['style']});
new MutationObserver(function(){if(R.style.display==='block')build();}).observe(B,{childList:true});
sync();

/* ---------- the form in three steps ---------- */
var F=document.getElementById('travelForm');
if(F&&F.hasAttribute('data-pv-steps')){
  var steps=[].slice.call(F.querySelectorAll('.pv-step')),dots=[].slice.call(F.querySelectorAll('.pv-steps li')),at=1;
  var S=document.getElementById('startDate'),E=document.getElementById('endDate'),D=document.getElementById('destination'),N=document.getElementById('pvNights');
  function ok1(){E.setCustomValidity(S.value&&E.value&&E.value<S.value?'Pick a date after you leave':'');
    return D.reportValidity()&&S.reportValidity()&&E.reportValidity();}
  window.pvStep=function(n,focus){
    if(n>1&&at===1&&!ok1())return;
    at=n;steps.forEach(function(s){s.classList.toggle('on',+s.dataset.step===n);});
    dots.forEach(function(d,i){d.classList.toggle('on',i+1===n);d.classList.toggle('done',i+1<n);});
    var card=F.closest('.form-card')||F;if(card.getBoundingClientRect().top<0)card.scrollIntoView({behavior:'smooth',block:'start'});
    if(focus!==false){var f=steps[n-1].querySelector('input:not([type=hidden]),select,textarea,button');if(f&&n>1)f.focus({preventScroll:true});else if(n===1&&focus)D.focus({preventScroll:true});}
    try{gtag('event','plan_step',{step:n});}catch(e){}
  };
  F.addEventListener('click',function(e){var b=e.target.closest('[data-go]');if(b&&F.contains(b)){e.preventDefault();window.pvStep(+b.dataset.go);}
    var q=e.target.closest('.pv-q');if(q){D.value=q.dataset.q;D.dispatchEvent(new Event('input',{bubbles:true}));if(!S.value)S.focus();}});
  F.addEventListener('keydown',function(e){if(e.key==='Enter'&&at<3&&e.target.tagName!=='TEXTAREA'&&e.target.tagName!=='BUTTON'){e.preventDefault();window.pvStep(at+1);}});
  function nights(){var s=pd(S.value),e=pd(E.value);if(s&&e&&e>=s){var n=Math.round((e-s)/864e5);N.textContent=n?n+(n===1?' night':' nights')+', '+(n+1)+' days':'A day trip';}else N.textContent='';}
  S.addEventListener('change',nights);E.addEventListener('change',nights);E.addEventListener('input',function(){E.setCustomValidity('');});
  /* a failed request shows its message on step 3, where the button is */
  var err=document.getElementById('formError');if(err)new MutationObserver(function(){if(err.style.display==='block'&&at!==3)window.pvStep(3,false);}).observe(err,{attributes:true,attributeFilter:['style']});
}
})();
"""
