#!/usr/bin/env python3
"""
w126: airport transfer boxes on six more Japan pages (owner, 2 Dec 2026, after the audit: "also taxi wherever missing";
the owner confirmed the routes).

  page                     box                                   where (before the heading)
  nagoya-station-guide     second transfer partner: Centrair     <h2 id="layout"> (end of "Arriving from Chubu Centrair")
                           airport to Nagoya
  kanazawa-station-guide   second transfer partner: Komatsu      <h2 id="winter"> (end of "Komatsu Airport to Kanazawa")
                           airport to Kanazawa
  hakuba                   second transfer partner: Nagano to    <h2 id="arriving"> (end of the getting-there sections)
                           Hakuba
  takayama-station-guide   second transfer partner: Toyama       <h2 id="shirakawa-go"> (end of "Getting to Takayama";
                           airport to Takayama                   added 2 Dec 2026, the owner's pick of airport)
  kyoto-station-guide      first transfer partner (Kansai        <h2 id="money"> (after "Into the city")
                           Airport to a Kyoto hotel)
  kyoto-travel-guide       the same                              <h2 id="faq">

The second partner's boxes use tools/transfer_box.py (as w95 and w98) with a widget URL built like the owner's codes
(Sub ID = the page). The Kyoto boxes copy the Osaka travel guide's pickups box (w53) with the city list ['Kyoto'].
Idempotent (placement ids; an older box with the same id is replaced) and asserting (aborts without writing if an
anchor or the Osaka box is not found exactly once). Run after w125, before w97 and w72:
    python3 tools/w126_more_transfer_boxes.py
"""
import os
import re
import sys
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from transfer_box import transfer_box  # noqa: E402

BLOG = os.path.join(os.getcwd(), "public", "blog")


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


def widget(sub, frm, to):
    return ("https://tpwdg.com/content?currency=USD&amp;trs=508747&amp;shmarker=711400.%s&amp;language=en&amp;from=%s&amp;to=%s"
            "&amp;theme=4&amp;powered_by=false&amp;campaign_id=1&amp;promo_id=1486") % (sub, quote(frm), quote(to))


def balanced_div(s, start):
    depth = 0
    for m in re.finditer(r"<div\b|</div>", s[start:]):
        depth += 1 if m.group(0) != "</div>" else -1
        if depth == 0:
            return start + m.end()
    die("box not balanced")


# the Kyoto box: the Osaka travel guide's pickups box, Kyoto first in the city list
_os = open(os.path.join(BLOG, "osaka-travel-guide.html"), encoding="utf-8").read()
_i = _os.index('<div data-ps-placement="pickups-osaka-city"')
OSAKA_BOX = _os[_i:balanced_div(_os, _i)]
_tail = _os[balanced_div(_os, _i):]
_m = re.match(r"\s*<script>\s*\(function\(\)\{\s*var box=document\.querySelector\('\[data-ps-placement=\"pickups-osaka-city\"\]'\).*?</script>", _tail, re.S)
if _m:   # the box's own script sits right after it
    OSAKA_BOX += _tail[:_m.end()]
if "var LOCAL=['Tokyo','Osaka','Sapporo']" not in OSAKA_BOX or "Your Driver at Kansai Airport, to Your Osaka Hotel" not in OSAKA_BOX:
    die("the Osaka pickups box changed")


def kyoto_box(pid):
    return (OSAKA_BOX.replace("pickups-osaka-city", pid)
            .replace("var LOCAL=['Tokyo','Osaka','Sapporo']", "var LOCAL=['Kyoto','Osaka','Tokyo']")
            .replace("Your Driver at Kansai Airport, to Your Osaka Hotel", "Your Driver at Kansai Airport, to Your Kyoto Hotel"))


JOBS = [
    ("nagoya-station-guide", "kiwitaxi-nagoya-station", '<h2 id="layout">',
     transfer_box("kiwitaxi-nagoya-station", "Your Driver at Centrair Airport, to Your Nagoya Hotel",
                  widget("nagoya-station-guide", "Chubu Centrair airport", "Nagoya"))),
    ("kanazawa-station-guide", "kiwitaxi-kanazawa-station", '<h2 id="winter">',
     transfer_box("kiwitaxi-kanazawa-station", "Your Driver at Komatsu Airport, to Your Kanazawa Hotel",
                  widget("kanazawa-station-guide", "Komatsu airport", "Kanazawa"))),
    ("hakuba", "kiwitaxi-hakuba", '<h2 id="arriving">',
     transfer_box("kiwitaxi-hakuba", "Your Driver from Nagano to Your Hakuba Hotel",
                  widget("hakuba", "Nagano", "Hakuba"))),
    # (owner, 2 Dec 2026: "Toyama is a decent size airport", with the partner's Toyama airport page) Takayama has no
    # airport; Toyama airport is the nearest, about 1 hour 30 minutes from Takayama by train (JNTO)
    ("takayama-station-guide", "kiwitaxi-takayama-station", '<h2 id="shirakawa-go">',
     transfer_box("kiwitaxi-takayama-station", "Your Driver at Toyama Airport, to Your Takayama Hotel",
                  widget("takayama-station-guide", "Toyama airport", "Takayama"))),
    ("kyoto-station-guide", "pickups-kyoto-station", '<h2 id="money">', kyoto_box("pickups-kyoto-station")),
    ("kyoto-travel-guide", "pickups-kyoto-city", '<h2 id="faq">', kyoto_box("pickups-kyoto-city")),
]

out, changed = {}, []
for page, pid, anchor, block in JOBS:
    path = os.path.join(BLOG, page + ".html")
    s = open(path, encoding="utf-8").read()
    orig = s
    if block not in s:
        m = re.search(r'<div data-ps-placement="%s"' % re.escape(pid), s)
        if m:   # an older version: remove the box (and a script right after it)
            end = balanced_div(s, m.start())
            t = re.match(r"\s*<script>\s*\(function\(\)\{\s*var box=document\.querySelector\('\[data-ps-placement=\"%s\"\]'\).*?</script>" % re.escape(pid), s[end:], re.S)
            if t:
                end += t.end()
            s = s[:m.start()] + s[end:].lstrip("\n")
        if s.count(anchor) != 1:
            die("anchor %r found %d times on %s" % (anchor, s.count(anchor), page))
        s = s.replace(anchor, block + "\n\n" + anchor, 1)
    if len(re.findall(r'(?<!\[)data-ps-placement="%s"' % re.escape(pid), s)) != 1:
        die("%s not on %s exactly once" % (pid, page))
    if "closest('[data-ps-placement]')" not in s:
        die("GA4 placement script missing on " + page)
    if s != orig:
        out[path] = s
        changed.append(page)

for p, s in out.items():
    open(p, "w", encoding="utf-8").write(s)
print("w126 done. %s" % ("added to: " + ", ".join(changed) if changed else "nothing to do (already applied)"))
