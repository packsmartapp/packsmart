#!/usr/bin/env python3
"""
w97: no outbound links except our affiliate partners (owner decision, 30 Nov 2026, D59).

The rule: the site sends readers to another site only through an affiliate partner link. Every other outbound
<a> (official sources such as JR, the airports, JNTO, city halls, museums, and "live information" pages such as
the Miyajima tide times, the museum's WEB tickets or an official timetable) becomes plain text: the source is
still named, with its checked date, but not linked. Sentences are worded so they read well without the link.

KEEP (never touched):
  - our own links: relative URLs, packsmartapp.com, www.packsmartapp.com, book.packsmartapp.com;
  - affiliate partner links: every domain in DOMAIN_TO_PARTNER in tools/w67_disclosure_partners.py (read from that
    file, so the two stay in step), any *.tpx.li / *.tpo.lu short link, tp.media, *.safetywing.com;
  - share buttons: wa.me, api.whatsapp.com, twitter.com/x.com intent, facebook.com/sharer, linkedin.com/sharing,
    pinterest.com/pin/create;
  - our own Ko-fi page, ko-fi.com/packsmartapp (exactly that path, with or without ?src=; D61, 2 Dec 2026, w119);
  - our own social profiles (Instagram, Facebook, X, YouTube, Pinterest), exactly the five URLs in w128 (D62, 2 Dec 2026);
  - photo licence credits the licence requires: commons.wikimedia.org file pages and creativecommons.org licence
    pages (CC BY / CC BY-SA attribution);
  - the legal pages, left as they are: privacy-policy, terms, affiliate-disclosure, about, contact;
  - URLs that are not <a> links: script, link and meta tags, JSON-LD, canonical and og: tags, fetch() endpoints,
    service workers.

What it does, on every public/**/*.html except the legal pages:
  1. REWRITES: exact sentence rewrites for links whose sentence would not read well with the link text alone
     (buttons, "Official page on ..." lines, "(needs internet)" notes). Each is applied once and asserted.
  2. Replaces every other disallowed <a ...>text</a> with its inner text, in plain HTML and inside JS strings
     (href=\\"https://...\\" ... <\\/a>), and tidies what the link left behind: "(PDF)" and ", PDF" markers,
     " ↗" arrows and " (needs internet)" right after the old link.
  3. CHECK: scans every page in scope plus public/*.js (packy.js, packsmart-widgets.js ...) and fails (exit 1), listing each one, if a disallowed
     outbound link is left in any form: <a href="https://...">, escaped href=\\"https:\\/\\/...\\", or a JS-composed
     '<a href="'+VAR+'">' whose VAR holds an external URL in the same file. It also asserts that the planner's
     source list (tools/w86_japan_budget.py), Packy (public/packy.js) and the hub's Ask box (tools/w73_japan_hub.py)
     render non-partner links from data or answers as plain text.

Links built by generator code (the planner's reg()/go(), Packy's fmt(), the hub's fmt(), the Pocket Guides'
tide/timetable/museum buttons) are fixed in their own source: tools/w86_japan_budget.py, public/packy.js,
tools/w73_japan_hub.py, tools/w94_miyajima_page.py and tools/w95_hiroshima_station_page.py.

Run order: after w93 and before w72 (w72 is last). Regenerating a page brings its official links back, so re-run
w97 after any page generator:  python3 tools/w97_no_outbound_links.py   (--list prints every link it would remove)
Idempotent: a second run changes nothing.
"""
import ast, collections, glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
LEGAL = {"privacy-policy.html", "terms.html", "affiliate-disclosure.html", "about.html", "contact.html"}


def die(msg):
    sys.exit("w97 aborted: " + msg)


# ---- the keep-list ------------------------------------------------------------------------------------------
w67 = open(os.path.join(ROOT, "tools", "w67_disclosure_partners.py"), encoding="utf-8").read()
PARTNER_DOMAINS = None
for node in ast.parse(w67).body:
    if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "DOMAIN_TO_PARTNER" for t in node.targets):
        PARTNER_DOMAINS = set(ast.literal_eval(node.value))
if not PARTNER_DOMAINS:
    die("DOMAIN_TO_PARTNER not found in tools/w67_disclosure_partners.py")
OWN = {"packsmartapp.com", "www.packsmartapp.com", "book.packsmartapp.com"}
LICENCE = {"commons.wikimedia.org", "creativecommons.org"}
OWN_PAGES = {"ko-fi.com", "www.ko-fi.com"}   # only ko-fi.com/packsmartapp, our own Ko-fi page (D61, 2 Dec 2026)
# our own social profiles, exactly these (D62, 2 Dec 2026, w128): host -> path
OWN_PROFILES = {"www.instagram.com": "/packsmart_app/", "www.facebook.com": "/packsmartapp", "x.com": "/packsmartapp",
                "www.youtube.com": "/@packsmartapp", "www.pinterest.com": "/packsmartapp/"}
# the hotels' own websites on /where-to-stay-in-tokyo, exactly the addresses in tools/tokyo_stays.json (D88, 17 Dec 2026:
# the listing sends readers to the hotel itself; only these exact addresses, any other link to these sites is unwrapped)
# (and since B359 the same on /where-to-stay-in-hakuba, from tools/hakuba_stays.json; since B368 (D93) the restaurants'
# own websites on /where-to-eat-in-tokyo and /where-to-eat-in-hakuba, from tools/tokyo_eats.json and hakuba_eats.json)
HOTEL_SITES = set()
for _f in ("tokyo_stays.json", "hakuba_stays.json", "tokyo_eats.json", "hakuba_eats.json"):
    _p = os.path.join(ROOT, "tools", _f)
    if os.path.isfile(_p):
        _stays = json.load(open(_p, encoding="utf-8"))
        HOTEL_SITES |= {h["url"] for a in _stays["areas"] for h in a.get("hotels", []) + a.get("places", [])}
SHARE = [("wa.me", ""), ("api.whatsapp.com", ""), ("twitter.com", "/intent/"), ("x.com", "/intent/"),
         ("www.facebook.com", "/sharer"), ("facebook.com", "/sharer"), ("www.linkedin.com", "/sharing/"),
         ("linkedin.com", "/sharing/"), ("pinterest.com", "/pin/create"), ("www.pinterest.com", "/pin/create")]


def kind(url):
    """'own', 'partner', 'share', 'licence' or None (= not allowed)."""
    m = re.match(r"https?:(?://|\\/\\/)([^/?#\\]+)(.*)", url)
    if not m:
        return "own"
    host, path = m.group(1).lower(), m.group(2).replace("\\/", "/")
    bare = host[4:] if host.startswith("www.") else host
    if host in OWN:
        return "own"
    if url.replace("\\/", "/").split("?")[0] in HOTEL_SITES:
        return "hotel"   # a listed hotel's own site, on the stays page (D88)
    if (host in PARTNER_DOMAINS or bare in PARTNER_DOMAINS or host.endswith((".tpx.li", ".tpo.lu"))
            or host == "tp.media" or host.endswith("safetywing.com")):
        return "partner"
    for h, p in SHARE:
        if host == h and path.startswith(p):
            return "share"
    if host in LICENCE:
        return "licence"
    if host in OWN_PAGES and re.match(r"/packsmartapp(?:[?#]|$)", path):
        return "own"   # our own Ko-fi page, exactly this path (D61)
    if OWN_PROFILES.get(host) == path:
        return "own"   # our own social profiles (D62)
    return None


# ---- 1. sentence rewrites (old -> new), for links whose text alone would not read well -----------------------
# file glob (relative to public/) -> list of (old, new). Applied before the generic unwrap; each must match once
# (or its new text must already be there).
REWRITES = {
    "haneda-pocket.html": [
        (' <a href="https://tokyo-haneda.com/en/access/travel_between_terminals" target="_blank" rel="noopener noreferrer">Official page on travelling between terminals</a> (needs internet).',
         " Haneda Airport&rsquo;s own page on travelling between terminals has the latest."),
    ],
    "kix-pocket.html": [
        (' <a href="https://www.kansai-airport.or.jp/en/access/t2" target="_blank" rel="noopener noreferrer">Official page on getting to Terminal 2</a> (needs internet).',
         " Kansai Airport&rsquo;s own page on getting to Terminal 2 has the latest."),
    ],
    "narita-pocket.html": [
        (' <a href="https://www.narita-airport.jp/en/access/shuttlebus" target="_blank" rel="noopener noreferrer">Official shuttle bus page</a> (needs internet).',
         " Narita Airport&rsquo;s own shuttle bus page has the latest."),
    ],
    "new-chitose-pocket.html": [
        ('<a href="https://hokkaido-safe-travel.mlit.go.jp/" target="_blank" rel="noopener">Hokkaido travel safety information</a> (needs internet).',
         "the Hokkaido travel safety information site."),
    ],
    "shinjuku-pocket.html": [
        ('Check the live timetable before a late trip: <a href="https://www.limousinebus.co.jp/en/" target="_blank" rel="noopener">limousinebus.co.jp</a> (needs internet).',
         "Check the live timetable on the Airport Limousine bus site before a late trip."),
    ],
}


def apply_rewrites(rel, s):
    for old, new in REWRITES.get(rel, []):
        n = s.count(old)
        if n == 1:
            s = s.replace(old, new)
            removed[page_type(rel)] += 1
            removed_by_file[rel] += 1
            listing.append("%s: (reworded)  <-  %s" % (rel, re.search(r'href="([^"]+)"', old).group(1)))
        elif n == 0 and new in s:
            pass
        else:
            die("%s: rewrite matched %d times: %s" % (rel, n, old[:90]))
    return s


# ---- 2. generic unwrap ------------------------------------------------------------------------------------------
# plain:   <a ... href="https://..." ...>inner</a>
# escaped: <a ... href=\"https://...\" ...>inner<\/a> or </a>   (inside JS strings)
A_PLAIN = re.compile(r'<a\b(?:[^>"]|"[^"]*")*?\bhref=(["\'])(https?://[^"\']+)\1(?:[^>"]|"[^"]*")*>(.*?)</a>', re.S | re.I)
A_ESC = re.compile(r'<a\b[^>]*?\bhref=\\(["\'])(https?:(?://|\\/\\/)[^"\'\\]+)\\\1[^>]*>(.*?)<\\?/a>', re.S | re.I)
# what a removed link leaves behind, right after it
AFTER = re.compile(r'^(?:\s*(?:&nearr;|↗|&#8599;))?(?:\s*\(PDF\))?(?:\s*\(needs? internet\))?')
# a link standing alone after a finished sentence, at the end of its block ("... converter. <a>JNTO</a></div>"),
# was a source credit: it becomes "Source: JNTO." so the name does not dangle
SENT_END = re.compile(r'[.!?](?:</strong>|</b>)?\s+$')
BLOCK_END = re.compile(r'^\.?(?=\s*(?:</(?:li|div|p|td)>|<div\b))')


def tidy_inner(t):
    t = re.sub(r"\s*(?:&nearr;|↗|&#8599;)\s*$", "", t)
    t = re.sub(r"\s*\(PDF\)", "", t)
    t = re.sub(r"\(PDF,\s*", "(", t)
    t = re.sub(r",\s*PDF\)", ")", t)
    t = re.sub(r",\s*PDF(?=[,)]|$)", "", t)
    t = re.sub(r"\s+PDF$", "", t)
    return t


removed = collections.Counter()   # page type -> links removed
removed_by_file = collections.Counter()
listing = []


def page_type(rel):
    if rel.endswith("-pocket.html"):
        return "Pocket Guides"
    if rel.startswith("blog/"):
        return "blog articles"
    if rel.startswith("web-stories/"):
        return "web stories"
    return "top-level pages"


def strip_outbound(html):
    """The same unwrap for a snippet: used by older post-processors (w54 ...) to recognise their own text
    once w97 has run on it, so they still count it as already applied."""
    return unwrap("", html, track=False)[0]


def unwrap(rel, s, track=True):
    out, n = [], 0
    for rx in (A_ESC, A_PLAIN):
        pos, buf = 0, []
        for m in rx.finditer(s):
            if kind(m.group(2)) is not None:
                continue
            if re.search(r"<a\b", m.group(3), re.I):
                die("%s: a link's text runs into another link (unclosed <a>?): %s" % (rel, m.group(0)[:120]))
            buf.append(s[pos:m.start()])
            inner = tidy_inner(m.group(3))
            pos = m.end()
            a = AFTER.match(s[pos:])
            pos += a.end()
            e = BLOCK_END.match(s[pos:])
            if e and SENT_END.search(s[max(0, m.start() - 16):m.start()]):
                inner = "Source: %s." % inner
                pos += e.end()
            buf.append(inner)
            n += 1
            if track:
                listing.append("%s: %s  <-  %s" % (rel, re.sub(r"<[^>]+>", "", inner)[:70], m.group(2)[:90]))
        buf.append(s[pos:])
        s = "".join(buf)
    return s, n


def main():
    LIST = "--list" in sys.argv
    pages = []
    for f in sorted(glob.glob(os.path.join(PUB, "**", "*.html"), recursive=True)):
        rel = os.path.relpath(f, PUB).replace(os.sep, "/")
        if rel in LEGAL:
            continue
        pages.append((f, rel))
    for rel in REWRITES:
        if not os.path.exists(os.path.join(PUB, rel)):
            die("rewrite target missing: " + rel)

    changed = {}
    for f, rel in pages:
        s = open(f, encoding="utf-8").read()
        new = apply_rewrites(rel, s)
        new, n = unwrap(rel, new)
        if n:
            removed[page_type(rel)] += n
            removed_by_file[rel] += n
        if new != s:
            changed[f] = new

    if LIST:
        print("\n".join(listing))
        print("would remove %d link(s) on %d page(s); %s" % (sum(removed.values()), len(removed_by_file), dict(removed)))
        sys.exit(0)

    for f, s in changed.items():
        open(f, "w", encoding="utf-8").write(s)

    # ---- 3. CHECK ---------------------------------------------------------------------------------------------------
    HREF_ANY = re.compile(r'<a\b[^>]*?\bhref=\\?["\'](https?:(?://|\\/\\/)[^"\'\\ >]+)', re.I)
    HREF_VAR = re.compile(r'<a\b[^>]*?\bhref=\\?"\'\s*\+\s*([A-Za-z_$][\w$]*)\s*[+\[]?', re.I)
    bad, kept = [], collections.Counter()
    # the pages, plus the site's own scripts that build HTML (packy.js, packsmart-widgets.js ...)
    scan = pages + [(f, os.path.basename(f)) for f in sorted(glob.glob(os.path.join(PUB, "*.js")))]
    for f, rel in scan:
        s = open(f, encoding="utf-8").read()
        for m in HREF_ANY.finditer(s):
            k = kind(m.group(1))
            if k is None:
                bad.append("%s: %s" % (rel, m.group(1)[:100]))
            else:
                kept[k] += 1
        for m in HREF_VAR.finditer(s):
            var = m.group(1)
            for v in re.finditer(r"\b%s\s*=\s*['\"](https?://[^'\"]+)['\"]" % re.escape(var), s):
                if kind(v.group(1)) is None:
                    bad.append("%s: JS-built link %s = %s" % (rel, var, v.group(1)[:90]))

    # data-driven links: the planner's source list and the 'official' buttons, Packy's and the hub's answer links
    def must(rel, needle, why, absent=False):
        s = open(os.path.join(PUB, rel), encoding="utf-8").read()
        if (needle in s) == absent:
            bad.append("%s: %s" % (rel, why))

    must("japan-budget.html", "'<li><a href=", "the source list renders links (fix reg()/srclist in tools/w86_japan_budget.py)", absent=True)
    must("japan-budget.html", "official site ↗", "the 'official site ↗' button is still built (fix go() in tools/w86_japan_budget.py)", absent=True)
    must("japan-budget.html", "if(off)return", "bk()/go() must render an 'official' link as plain text (tools/w86_japan_budget.py)")
    must("packy.js", "function linkable(", "Packy's fmt() must keep only our own and partner links (public/packy.js)")
    must("japan.html", "function linkable(", "the hub's Ask box fmt() must keep only our own and partner links (tools/w73_japan_hub.py)")

    if bad:
        print("w97 check FAILED: outbound links that are not ours, not a partner, not a share button and not a licence credit:")
        print("  " + "\n  ".join(bad))
        sys.exit(1)
    print("w97 done. %d link(s) removed on %d page(s) (%s); %d file(s) changed." % (
        sum(removed.values()), len(removed_by_file), ", ".join("%s %d" % kv for kv in sorted(removed.items())) or "none", len(changed)))
    print("w97 check: no outbound links except own %d, partner %d, share %d, licence credit %d." % (
        kept["own"], kept["partner"], kept["share"], kept["licence"]) + (" Hotels' own sites (D88) %d." % kept["hotel"]))


if __name__ == "__main__":
    main()
