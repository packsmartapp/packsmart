#!/usr/bin/env python3
"""
w121: a Travelpayouts Sub ID on every short link, one per page (owner, 2 Dec 2026). Travelpayouts writes a Sub ID into
a short link when the link is created (it cannot be appended later), and the site's 58 *.tpo.lu links had none, so a
booking could not be traced to its page. This post-processor swaps each short link for one with the same destination
and the page's Sub ID, made through the partner links API (POST https://api.travelpayouts.com/links/v1/create, marker
711400, trs 508747; the token is a network secret of the cloud environment, never in the repo).

  Sub ID       public/blog/<slug>.html -> <slug>; public/<name>.html -> <name> (e.g. tokyo-pocket, japan-budget);
               api/_offers.js -> packy; api/email-chat.js -> packy-email

The generators keep their old links; this script maps them at the end of every chain run from
tools/tp_subid_links.json ({"dest": {old link: destination}, "links": {"<old link>|<sub id>": new link}}), so a
rebuild needs no network. Only a link or page it has not seen before calls the API; without the token it aborts
(asserting, writes nothing). Idempotent: a link already in the "links" values is left alone.
Run after w106 and before w97 and w72:  python3 tools/w121_tp_subids.py   (--dry-run: list the pairs it would create)
"""
import json
import os
import re
import sys
import urllib.parse
import urllib.request

ROOT = os.getcwd()
MAP = os.path.join(ROOT, "tools", "tp_subid_links.json")
LINK = re.compile(r"https://[a-z0-9]+\.tpo\.lu/[A-Za-z0-9]+|https://tpo\.lu/qC7T0DP8")
# (B337, 17 Dec 2026) plus one bare tpo.lu link, the Thailand pages' airport transfer (Welcome Pickups); the other bare
# tpo.lu links were made with their Sub IDs and are left alone
API = "https://api.travelpayouts.com/links/v1/create"
DRY = "--dry-run" in sys.argv


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


def files():
    out = []
    for d, _, fs in os.walk(os.path.join(ROOT, "public")):
        out += [os.path.join(d, f) for f in fs if f.endswith((".html", ".js"))]
    out += [os.path.join(ROOT, "api", f) for f in ("_offers.js", "email-chat.js")]
    return sorted(out)


def sub_id(path):
    rel = os.path.relpath(path, ROOT)
    if rel == "api/_offers.js":
        return "packy"
    if rel == "api/email-chat.js":
        return "packy-email"
    return re.sub(r"[^a-z0-9-]", "-", os.path.splitext(os.path.basename(path))[0].lower())[:60]


def destination(link):
    """The page the short link leads to, from its redirect (each partner puts it in a different place)."""
    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None
    try:
        urllib.request.build_opener(NoRedirect).open(link, timeout=20)
        die("no redirect from " + link)
    except urllib.error.HTTPError as e:
        loc = e.headers.get("Location") or die("no redirect from " + link)
    q = urllib.parse.parse_qs(urllib.parse.urlsplit(loc).query)
    for key in ("k_site", "u"):          # Klook, and the Impact-run programs (Airalo, Yesim)
        if key in q:
            return q[key][0]
    if "go.saily.site" in loc:
        return "https://saily.com/"
    u = urllib.parse.urlsplit(loc)       # the others land on the partner's own page: drop the tracking parameters
    keep = [(k, v) for k, v in urllib.parse.parse_qsl(u.query)
            if k not in ("marker", "code", "tpsub_id", "track_id", "utm_term") and not k.startswith("wp")]
    return urllib.parse.urlunsplit((u.scheme, u.netloc, u.path, urllib.parse.urlencode(keep), ""))


def create(pairs):
    """pairs: [(dest, sub)] -> [new link], 10 per request."""
    out = []
    for i in range(0, len(pairs), 10):
        body = {"trs": 508747, "marker": 711400, "shorten": True,
                "links": [{"url": d, "sub_id": s} for d, s in pairs[i:i + 10]]}
        req = urllib.request.Request(API, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=60))
        except Exception as e:  # noqa: BLE001
            die("the links API refused (%s); is the network secret for api.travelpayouts.com set?" % e)
        got = r.get("result", {}).get("links", [])
        if len(got) != len(pairs[i:i + 10]) or any(g.get("code") != "success" for g in got):
            die("the links API did not create every link: %s" % json.dumps(r)[:400])
        out += [g["partner_url"] for g in got]
    return out


m = json.load(open(MAP)) if os.path.isfile(MAP) else {"dest": {}, "links": {}}
new_links = set(m["links"].values())
texts, todo = {}, []
for p in files():
    s = open(p, encoding="utf-8").read()
    found = [l for l in sorted(set(LINK.findall(s))) if l not in new_links]
    if not found:
        continue
    texts[p] = s
    sub = sub_id(p)
    for l in found:
        if l + "|" + sub not in m["links"] and (l, sub) not in todo:
            todo.append((l, sub))

if todo:
    for l, _ in todo:
        if l not in m["dest"]:
            m["dest"][l] = destination(l)
    if DRY:
        for l, s in todo:
            print("%-40s %-34s %s" % (s, l, m["dest"][l]))
        print("w121 dry run: %d links to create" % len(todo))
        sys.exit(0)
    made = create([(m["dest"][l], s) for l, s in todo])
    for (l, s), n in zip(todo, made):
        m["links"][l + "|" + s] = n
    json.dump(m, open(MAP, "w"), indent=1, sort_keys=True)
    new_links = set(m["links"].values())

changed = []
for p, s in texts.items():
    sub = sub_id(p)
    n = LINK.sub(lambda x: x.group(0) if x.group(0) in new_links else m["links"][x.group(0) + "|" + sub], s)
    if n != s:
        open(p, "w", encoding="utf-8").write(n)
        changed.append(os.path.relpath(p, ROOT))
print("w121 done. %s" % (("%d files, %d new links: " % (len(changed), len(todo))) + ", ".join(changed) if changed
                         else "nothing to do (already applied)"))
