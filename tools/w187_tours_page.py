#!/usr/bin/env python3
"""w187: build public/tours.html, "Guided tour packages", our own page of guided multi-day tours (12 Dec 2026, B202).

Owner, 12 Dec 2026: the home page's "Tours and activities" card goes to the day-tours partner's home page; "maybe we can
have a page for [the multi-day tours partner] and sell packages?". This page gathers the guided multi-day tour
destinations already linked from our guides (w168 Japan, w170 beyond Japan; each partner page checked there on 9 and
11 Dec 2026), grouped by region, with a link to our own guide for each place. The home page's Book section (w180)
gets a fourth card, "Tour packages", to this page; the day-tours card stays.

D80: our own cards, not the partner's widget (its photos show faces; checked again 12 Dec 2026). D47: no partner name in
our words; the page says once, under the hero and again at the foot, that the "Compare tours" buttons are partner links
(owner, 12 Dec 2026, B206: a label on every card was a distraction; the same once-per-page exception as /japan-budget). No prices, tour counts or claims about what tours include (they go
stale and differ by tour): "check what each tour includes". "Visits places like ..." only where the partner's own
page says so (LIKE in w170). Every partner link carries the ambassador tag and utm_campaign ps-tourspage-<key>, so the
partner's report shows this page's bookings apart from the guides' cards. Each card has data-ps-placement
tourspage-<key> and the page carries w179's GA4 placement script.

Like /pocket-guides (w129) and the 404 page (w178), the head, top menu and footer come from public/about.html (w76 menu,
w128 social row, w137 icon already in it). Adds itself to sitemap.xml.
Run after w76 and w128 (and after any change to about.html's menu or footer), then w97, w72, w175:
    python3 tools/w187_tours_page.py
Idempotent: the output depends only on about.html, w179's script and the lists below.
"""
import ast
import hashlib
import math
import json
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
OUT = os.path.join(PUB, "tours.html")
URL = "https://www.packsmartapp.com/tours"
TITLE = "Guided Tour Packages: Japan, Europe, Asia and More | PackSmart"
DESC = ("Rather book one trip than plan every train and hotel? Compare guided multi-day tours for Japan, Europe, Asia, "
        "the Americas and Oceania, with our free guides for each place.")
TR = ("https://www.tourradar.com/%s?utm_source=partner-traveller-1471305&amp;utm_medium=ambassador"
      "&amp;utm_campaign=ps-tourspage-%s")
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&display=swap" '
         'rel="stylesheet">\n')

# a drawn scene for each card (12 Dec 2026, B204, owner: "put the drawn scenes on preview"): our own drawings from
# tools/hero_scene.py, the same ones the guides' heroes use, cropped to a 7:3 card picture and written to
# public/images/tours/<key>.svg (an <img>, so the scenes' gradient ids never clash and they load lazily). No faces, no
# partner photos (D80; the partner was asked for a media kit, 12 Dec 2026). Swap a key's file for a photo here later.
SCENES = {"japan": "sakura-river", "fuji": "fuji-lake", "kanto": "kamakura-daibutsu", "kansai": "inari-bamboo",
          "central": "gassho-snow", "hokkaido": "otaru-canal", "kyushu": "yatai", "europe": "europe-rail",
          "italy": "florence-dusk", "spain": "seville-sunset", "france": "paris-evening", "portugal": "lisbon-tram",
          "greece": "santorini-sunset", "switzerland": "alpine-village", "germany": "xmas-market",
          "england": "london-dusk", "thailand": "thai-temple", "vietnam": "hoian-halong", "bali": "bali-terraces",
          "korea": "kr-palace", "china": "cn-wall", "nepal": "np-stupa", "srilanka": "lk-sigiriya",
          "azerbaijan": "baku-flames", "usa": "us-nyc", "canada": "ca-lake", "mexico": "mexico-pyramid",
          "costarica": "cr-arenal", "australia": "au-harbour", "nz": "nz-fiord"}
HERO_FAN = ("greece", "fuji", "thailand")  # Fuji on the front card, its summit never covered   # the hero's three postcards
# the places the walking group passes (B208): a wide crop of the same drawings, public/images/tours/pano-<key>.svg,
# changing every 9 seconds behind the group; the group stops and reacts at each change
BAND = (("fuji", "Mt Fuji, Japan"), ("italy", "Florence, Italy"), ("greece", "Santorini, Greece"),
        ("thailand", "Thailand"), ("usa", "New York, USA"), ("australia", "Sydney, Australia"))
IMG_DIR = os.path.join(PUB, "images", "tours")
# two facts per card from the partner's own destination pages (B207): start cities and top travel styles, saved by
# tools/w188_tour_facts.py in tools/tour_facts.json (re-read every three months); no ratings, prices or counts
FACTS_F = os.path.join(ROOT, "tools", "tour_facts.json")
FACTS = {}
IMG_V = {}


def scene_svg(kind, vb="220 -40 560 240"):
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import hero_scene
    s = hero_scene.scene(kind)
    i = s.find('<svg viewBox="0 0 1200 200"')
    j = s.find('<svg viewBox="0 0 1000 200"')
    if i < 0 or j < i:
        die("hero_scene %s: the two layers were not found" % kind)
    land = s[i:s.index("</svg>", i) + 6].replace(
        '<svg viewBox="0 0 1200 200"', '<svg x="-100" y="0" width="1200" height="200" viewBox="0 0 1200 200"', 1)
    fg = s[s.index(">", j) + 1:s.rindex("</svg>")]
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" preserveAspectRatio="xMidYMax slice">' % vb +
            '<defs><linearGradient id="tsBg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f0f23"/>'
            '<stop offset=".6" stop-color="#1a1a3e"/><stop offset="1" stop-color="#33285a"/></linearGradient></defs>'
            '<rect x="-700" y="-300" width="2400" height="600" fill="url(#tsBg)"/>' + land + fg + '</svg>\n')


# locals at work inside the band's places (owner, 12 Dec 2026: "make them do their regular jobs - riding a scooter,
# or rowing a boat in the lake, or a trekker up a mountain, or someone from the roof drying their clothes").
# Tiny figures in the pano pictures only (not the cards), in the pictures' own units (x -100..1100, y -40..200; the
# promenade hides y > 176). SVG animation; pano-still-<key>.svg is the same picture without them, for reduced motion.
def _tiny(shirt, skin="#c68d65", hat=None, legs=True):
    """A distant figure, feet at 0,0, about 9 units tall."""
    f = ('<line x1="0" y1="0" x2="0" y2="-3.2" stroke="#2b2733" stroke-width="1.6" stroke-linecap="round"/>' if legs else "")
    f += ('<line x1="0" y1="-3.4" x2="0" y2="-6.6" stroke="%s" stroke-width="2.6" stroke-linecap="round"/>'
          '<circle cx="0" cy="-8.4" r="1.5" fill="%s"/>' % (shirt, skin))
    if hat == "cone":
        f += '<path d="M-3.6 -8.6 L0 -11.6 L3.6 -8.6 z" fill="#e3cf94"/>'
    elif hat == "helmet":
        f += '<path d="M-1.7 -8.8 a1.7 1.7 0 0 1 3.4 0 z" fill="#f2c94c"/>'
    return f


def _swing(cx, cy, a, b, dur, begin=0):
    return ('<animateTransform attributeName="transform" type="rotate" values="%s %s %s;%s %s %s;%s %s %s" '
            'dur="%ss" begin="%ss" repeatCount="indefinite"/>' % (a, cx, cy, b, cx, cy, a, cx, cy, dur, begin))


def _drift(pts, dur):
    return ('<animateTransform attributeName="transform" type="translate" values="%s" dur="%ss" '
            'repeatCount="indefinite"/>' % (";".join("%s %s" % p for p in pts), dur))


def _rowboat(shirt, skin, hat=None, cargo=False):
    """A small boat seen side on, the rower's oar sweeping. Origin at the waterline."""
    g = '<path d="M-13 -1.5 h26 l-3.5 4 h-19 z" fill="#6b4a2e"/>'
    if cargo:
        g += "".join('<circle cx="%s" cy="-2.6" r="1.6" fill="%s"/>' % (x, col)
                     for x, col in ((3, "#f2c94c"), (6, "#e94560"), (9, "#7cc36a"), (4.6, "#f28c38")))
    g += '<g transform="translate(-4 -1.5)">%s</g>' % _tiny(shirt, skin, hat, legs=False)
    g += ('<g>%s<line x1="-4" y1="-5.5" x2="-12" y2="2.5" stroke="#d9b77a" stroke-width="1.1" stroke-linecap="round"/>'
          '<path d="M-3.4 -6.8 L-7.2 -6 M-4.4 -6.4 L-6.2 -4.6" stroke="%s" stroke-width="1.3" stroke-linecap="round" fill="none"/>'
          '<path d="M-7.2 -6 L-7.6 -1.9 M-6.2 -4.6 L-6.4 -3.1" stroke="%s" stroke-width="1" stroke-linecap="round" fill="none"/>'
          '<circle cx="-7.6" cy="-1.9" r="1" fill="%s"/><circle cx="-6.4" cy="-3.1" r=".9" fill="%s"/></g>'
          % (_swing(-4, -5.5, -18, 22, 1.8), shirt, skin, skin, skin))
    return '<g transform="scale(1.6)">%s</g>' % g


EXTRAS = {
    # a rower drifting across the lake, a trekker on a zigzag trail up the mountain
    "fuji": ('<g transform="translate(230 168)"><g>%s<g>%s</g></g></g>'
             % (_drift(((0, 0), (300, 0), (0, 0)), 80), _rowboat("#e94560", "#e0b48f", "cone")) +
             '<path d="M250 142 L320 126 L300 120 L362 104 L345 98 L398 84" fill="none" stroke="#e8e4f2" '
             'stroke-opacity=".35" stroke-width="1" stroke-dasharray="2 2"/>'
             '<g><g transform="scale(1.4)">%s</g>%s</g>' % (_tiny("#f28c38", "#c68d65", "helmet") +
                                     '<rect x="-3.2" y="-7" width="2" height="3.4" rx=".6" fill="#3d6fb6"/>'
                                     '<line x1="1.6" y1="-4.5" x2="2.6" y2="0" stroke="#d9b77a" stroke-width=".7"/>',
                                     '<animateMotion dur="48s" repeatCount="indefinite" '
                                     'path="M250 142 L320 126 L300 120 L362 104 L345 98 L398 84"/>')),
    # washing pegged on a line between two windows, a sculler on the Arno
    "italy": ('<line x1="598" y1="131" x2="650" y2="133" stroke="#f3efe6" stroke-width=".6"/>' +
              "".join('<g transform="translate(%s %s)"><path d="M-3 0 h6 v%s h-6 z" fill="%s">%s</path></g>'
                      % (x, 131.4 + (x - 598) * .04, h, col, _swing(0, 0, -6, 6, 2.4, b))
                      for x, h, col, b in ((604, 7, "#e94560", 0), (614, 5, "#f2c94c", .4), (624, 8, "#4a78c2", .8),
                                           (634, 5, "#ffffff", .2), (643, 6, "#7cc36a", .6))) +
              '<g transform="translate(150 166)"><g>%s<g>%s</g></g></g>'
              % (_drift(((0, 0), (640, 0)), 60), '<g transform="scale(1.5)"><path d="M-16 -.5 h32 l-3 2 h-26 z" fill="#f3efe6"/>'
                 '<g transform="translate(0 -.5)">%s</g><line x1="-8" y1="-.5" x2="8" y2="-.5" stroke="#d9b77a" '
                 'stroke-width=".9">%s</line>' % (_tiny("#3d6fb6", "#f0c9a5", legs=False), _swing(0, -.5, -20, 20, 1.4)) + '</g>')),
    # someone on a flat roof hanging out the washing, a fisherman rowing in the bay
    "greece": ('<g transform="translate(452 70) scale(1.5) translate(-552 -68)">' '<line x1="541" y1="60" x2="541" y2="68" stroke="#8a7562" stroke-width=".8"/>'
               '<line x1="566" y1="60" x2="566" y2="68" stroke="#8a7562" stroke-width=".8"/>'
               '<line x1="541" y1="60.5" x2="566" y2="60.5" stroke="#8a7562" stroke-width=".5"/>' +
               "".join('<g transform="translate(%s 60.8)"><path d="M-2.4 0 h4.8 v%s h-4.8 z" fill="%s">%s</path></g>'
                       % (x, h, col, _swing(0, 0, -8, 8, 2.2, b))
                       for x, h, col, b in ((545, 5, "#3d6fb6", 0), (551, 4, "#e94560", .5), (557, 5.5, "#ffffff", .3))) +
               '<g transform="translate(561 68)">%s<line x1="0" y1="-6" x2="-2" y2="-9.5" stroke="#c0504d" '
               'stroke-width="1.2" stroke-linecap="round">%s</line></g>'
               % (_tiny("#c0504d", "#b07a55"), _swing(0, -6, -25, 15, 1.6)) + '</g>' +
               '<g transform="translate(700 158)"><g>%s<g>%s</g></g></g>'
               % (_drift(((0, 0), (150, -4), (0, 0)), 56), _rowboat("#3d6fb6", "#a86e4a"))),
    # a floating-market boat with fruit, paddled along the water
    "thailand": ('<g transform="translate(280 158)"><g>%s<g>%s</g></g></g>'
                 % (_drift(((0, 0), (300, 0), (0, 0)), 64), _rowboat("#2f6f8f", "#a86e4a", "cone", cargo=True))),
    # a kayaker on the river (the window cleaner went, owner 12 Dec 2026: it made no sense)
    "usa": ('<g transform="translate(220 168)"><g>%s<g transform="scale(1.6)"><path d="M-10 -1 h20 l-2 2 h-16 z" fill="#e94560"/><g>%s</g>'
            '<line x1="-7" y1="-6" x2="7" y2="0" stroke="#d9b77a" stroke-width=".9">%s</line></g></g>'
            % (_drift(((0, 0), (360, 0), (0, 0)), 60), _tiny("#f2c94c", "#8d5a3b", legs=False), _swing(0, -3, -30, 30, 1.2)) + '</g>'),
    # a kayaker paddling across the harbour
    "australia": ('<g transform="translate(240 170)"><g>%s<g transform="scale(1.6)"><path d="M-10 -1 h20 l-2 2 h-16 z" fill="#f2c94c"/><g>%s</g>'
                  '<line x1="-7" y1="-6" x2="7" y2="0" stroke="#d9b77a" stroke-width=".9">%s</line></g></g>'
                  % (_drift(((0, 0), (420, 0), (0, 0)), 64), _tiny("#e94560", "#f0c9a5", legs=False),
                     _swing(0, -3, -30, 30, 1.2)) + '</g>'),
}


def _dolphin(x, y, dur, begin, big=1.0, col="#6f86a6"):
    """A dolphin (or a fish, small) leaping out of the water at x,y and back in, with a splash at each end."""
    span, h = 44 * big, 22 * big
    body = ('<g transform="scale(%s)"><path d="M-8 0 q3 -4.5 10 -3.4 q3.5 .4 5.6 2.4 l-3.2 .6 q-3 2 -10 1.6 z" fill="%s"/>'
            '<path d="M-1.5 -3.4 l1.6 -3 l1.2 3.2 z" fill="%s"/><path d="M-8 0 l-3.4 -2.6 l.8 2.6 l-.8 2.6 z" fill="%s"/></g>'
            % (big, col, col, col))
    t = '0;.55;.75;1'
    out = ('<g transform="translate(%s %s)" opacity="0"><animate attributeName="opacity" values="0;0;1;1;0;0" '
           'keyTimes="0;.549;.55;.75;.751;1" dur="%ss" begin="%ss" repeatCount="indefinite"/><g>%s'
           '<animateMotion path="M0 0 Q%s -%s %s 0" rotate="auto" keyPoints="0;0;1;1" keyTimes="%s" calcMode="linear" '
           'dur="%ss" begin="%ss" repeatCount="indefinite"/></g></g>' % (x, y, dur, begin, body, span / 2, h * 2, span, t, dur, begin))
    for sx, at in ((x, .55), (x + span, .75)):
        out += ('<g opacity="0"><animate attributeName="opacity" values="0;0;.9;0;0" keyTimes="0;%s;%s;%s;1" dur="%ss" '
                'begin="%ss" repeatCount="indefinite"/><path d="M%s %s q-2 -5 -4 -2 M%s %s q0 -6 0 -6 M%s %s q2 -5 4 -2" '
                'stroke="#ffffff" stroke-width=".9" fill="none" stroke-linecap="round"/></g>'
                % (at - .001, at, at + .06, dur, begin, sx, y, sx, y - 1, sx, y))
    return out


def _cow(x, y, flip=False, begin=0, moo=False):
    """A grazing cow on a hill: the head goes down to the grass and up again."""
    c = ('<rect x="-6" y="-7" width="11" height="5" rx="1.8" fill="#f3efe6"/><circle cx="-3" cy="-5.4" r="1.4" fill="#2b2733"/>'
         '<circle cx="1.6" cy="-4" r="1.1" fill="#2b2733"/>' +
         "".join('<line x1="%s" y1="-2.4" x2="%s" y2="0" stroke="#2b2733" stroke-width=".9"/>' % (lx, lx) for lx in (-5, -3.4, 2.6, 4.2)) +
         '<g><animateTransform attributeName="transform" type="rotate" values="0 4.6 -6;40 4.6 -6;40 4.6 -6;0 4.6 -6;0 4.6 -6" '
         'keyTimes="0;.15;.55;.7;1" dur="7s" begin="%ss" repeatCount="indefinite"/><rect x="4" y="-8.4" width="3.8" height="3" rx="1.1" '
         'fill="#f3efe6"/><circle cx="7.4" cy="-6.2" r=".9" fill="#e7b1a8"/><path d="M4.4 -8.4 l-.6 -1.2 M6 -8.4 l.4 -1.2" '
         'stroke="#e8d8b0" stroke-width=".6"/></g>' % begin)
    t = ""
    if moo:  # outside the flip, so the word never reads backwards
        t = ('<text x="0" y="-10" text-anchor="middle" font-family="sans-serif" font-size="5" font-weight="700" fill="#ffffff" opacity="0">moo'
              '<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;.72;.76;.9;1" dur="9s" begin="%ss" '
              'repeatCount="indefinite"/><animate attributeName="y" values="-10;-10;-10;-13;-14" keyTimes="0;.72;.76;.9;1" '
              'dur="9s" begin="%ss" repeatCount="indefinite"/></text>' % (begin, begin))
    return '<g transform="translate(%s %s)"><g transform="scale(%s.8 .8)">%s</g>%s</g>' % (x, y, "-" if flip else "", c, t)


def _monkey(col="#7a5232"):
    return ('<path d="M-3 -2 q-5 -1 -4 -6" fill="none" stroke="%s" stroke-width=".9" stroke-linecap="round"/>'
            '<ellipse cx="0" cy="-3" rx="2.6" ry="2.4" fill="%s"/><circle cx="2" cy="-6" r="1.8" fill="%s"/>'
            '<circle cx="2.6" cy="-5.8" r="1" fill="#d9b48a"/>'
            '<line x1="-1.4" y1="-1" x2="-2" y2="0" stroke="%s" stroke-width=".9"/><line x1="1.4" y1="-1" x2="2" y2="0" '
            'stroke="%s" stroke-width=".9"/>' % (col, col, col, col, col))


# owner, 12 Dec 2026 (B215): dolphins and a fish leaping in the bay, cows grazing (and mooing) on the Florence hills,
# monkeys hopping by the palms in Thailand and one climbing a palm, windows switching on and off in New York
EXTRAS["greece"] += (_dolphin(792, 121, 8, 0, 1.3, "#2c3e5e") + _dolphin(800, 122, 8, .45, 1.1, "#2c3e5e") + _dolphin(786, 121, 10, 4.5, 1.2, "#2c3e5e") +
                     _dolphin(760, 162, 6, 2, .45, "#c8d6e6"))
EXTRAS["italy"] += (_cow(246, 109, moo=True) + _cow(270, 108, True, 2.2) + _cow(582, 109, False, 1.1) +
                    _cow(604, 108, True, 3.4, moo=True))
EXTRAS["thailand"] += (
    '<g transform="translate(186 151) scale(1.4)"><g>%s<animateMotion path="M0 0 q5 -9 10 0 q5 -9 10 0 q5 -9 10 0 '
    'q5 -9 10 0 l0 0 q-5 -9 -10 0 q-5 -9 -10 0 q-5 -9 -10 0 q-5 -9 -10 0" dur="9s" repeatCount="indefinite"/></g></g>'
    % _monkey() +
    '<g transform="translate(262 151) scale(1.3)"><g>%s<animateMotion path="M0 0 q4 -7 8 0 q4 -7 8 0 l0 0 q-4 -7 -8 0 '
    'q-4 -7 -8 0" dur="6s" begin="1.5s" repeatCount="indefinite"/></g></g>' % _monkey("#8a6040") +
    '<g transform="translate(371 155) scale(1.3)"><g>%s<animateMotion path="M0 0 L3 -30 L3 -30 L0 0" '
    'keyTimes="0;.45;.6;1" keyPoints="0;.45;.55;1" calcMode="linear" dur="12s" repeatCount="indefinite"/></g></g>'
    % _monkey("#6b4a2e") +
    '<g transform="translate(563 155) scale(1.3)"><g>%s<animateMotion path="M0 0 L2 -32 L2 -32 L0 0" '
    'keyTimes="0;.45;.6;1" keyPoints="0;.45;.55;1" calcMode="linear" dur="14s" begin="3s" repeatCount="indefinite"/></g></g>'
    % _monkey("#7a5232") +
    '<g transform="translate(530 155) scale(1.2)"><g>%s<animateMotion path="M0 0 q4 -7 8 0 q4 -7 8 0 l0 0 '
    'q-4 -7 -8 0 q-4 -7 -8 0" dur="8s" begin=".8s" repeatCount="indefinite"/></g></g>' % _monkey("#8a6040"))


def _firework(x, y, col, dur, begin):
    """A rocket trail going up, then a burst that opens and fades; once every dur seconds."""
    rays = "".join('<line x1="0" y1="0" x2="%.1f" y2="%.1f"/>' % (14 * math.cos(a / 12 * 2 * math.pi), 14 * math.sin(a / 12 * 2 * math.pi))
                   for a in range(12))
    k = "0;.3;.32;.5;1"
    return ('<g opacity="0"><animate attributeName="opacity" values="0;.8;0;0;0" keyTimes="%s" dur="%ss" begin="%ss" '
            'repeatCount="indefinite"/><line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1" stroke-dasharray="3 3"/></g>'
            '<g transform="translate(%s %s)" opacity="0"><animate attributeName="opacity" values="0;0;1;.9;0" keyTimes="%s" '
            'dur="%ss" begin="%ss" repeatCount="indefinite"/><g stroke="%s" stroke-width="1.2" stroke-linecap="round" '
            'stroke-dasharray="2 2.4">%s<animateTransform attributeName="transform" type="scale" values=".1;.1;.3;1;1.15" '
            'keyTimes="%s" dur="%ss" begin="%ss" repeatCount="indefinite"/></g></g>'
            % (k, dur, begin, x, y + 60, x, y + 8, col, x, y, k, dur, begin, col, rays, k, dur, begin))


# Sydney: a bridge-climb group walking over the arch, now and then fireworks over the harbour
EXTRAS["australia"] += "".join(
    '<g opacity="0"><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.06;.94;1" dur="44s" begin="%ss" '
    'repeatCount="indefinite"/><g><g transform="scale(.9)">%s</g><animateMotion path="M-520 112 Q-130 -26 260 112" '
    'keyPoints=".53;.86" keyTimes="0;1" calcMode="linear" dur="44s" begin="%ss" repeatCount="indefinite"/></g></g>'
    % (b, _tiny("#9fb0d6", sk, legs=True), b) for b, sk in ((0, "#e0b48f"), (1.4, "#c68d65"), (2.8, "#f0c9a5"),
                                                             (4.2, "#8d5a3b"), (5.6, "#e0b48f"))) + (
    _firework(330, -6, "#ffd98f", 11, 2) + _firework(150, 4, "#f7a8c0", 13, 6) + _firework(720, -14, "#9fe6d6", 17, 9.5))
EXTRAS["usa"] += "".join(
    '<rect x="%s" y="%s" width="3.4" height="3.4" fill="#f6d98a" opacity="0"><animate attributeName="opacity" '
    'values="0;0;.95;.95;0" keyTimes="0;%s;%s;%s;1" dur="%ss" begin="%ss" repeatCount="indefinite"/></rect>'
    % (x, y, a, a + .02, b, d, bg)
    for (x, y), a, b, d, bg in zip(((274, 138), (779, 85), (428, 144), (799, 120), (247, 141), (784, 109), (305, 144),
                                    (676, 144), (664, 116), (384, 101), (320, 135), (700, 123), (771, 143), (262, 109),
                                    (897, 127)),
                                   (.1, .3, .5, .2, .6, .4, .15, .35, .55, .25, .45, .05, .65, .3, .5),
                                   (.7, .9, .95, .8, .98, .85, .6, .9, .97, .75, .95, .5, .99, .8, .9),
                                   (7, 9, 11, 8, 10, 13, 9, 12, 7, 10, 8, 11, 9, 12, 10),
                                   (0, 1, 2, 3, 0.5, 1.5, 2.5, 4, 0, 2, 1, 3, 5, 0.7, 1.7)))


TALL_VB = "-100 -250 1200 450"


def _stars():
    import random
    r = random.Random(7)  # fixed, so the file only changes when this code does
    out = []
    for k in range(90):
        x, y = r.uniform(-100, 1100), r.uniform(-246, -50)
        rad = r.choice((.9, 1.1, 1.3, 1.6, 1.9))
        lo, hi, d, b = 0, 1, r.uniform(1.2, 2.6), r.uniform(0, 3)
        out.append('<circle cx="%.0f" cy="%.0f" r="%s" fill="#fff6e0" opacity="%.2f"><animate attributeName="opacity" '
                   'values="%.2f;%.2f;%.2f" dur="%.1fs" begin="%.1fs" repeatCount="indefinite"/></circle>'
                   % (x, y, rad, lo, lo, hi, lo, d, b))
    for k in range(18):  # bright stars that sparkle
        x, y, d, b = r.uniform(-60, 1060), r.uniform(-236, -80), r.uniform(1.6, 3), r.uniform(0, 3)
        out.append('<g transform="translate(%.0f %.0f)"><g><path d="M0 -7 L1.2 -1.2 L7 0 L1.2 1.2 L0 7 L-1.2 1.2 L-7 0 L-1.2 -1.2 Z" '
                   'fill="#fff6e0"/><animateTransform attributeName="transform" type="scale" values="0;1;0" dur="%.1fs" '
                   'begin="%.1fs" repeatCount="indefinite"/></g></g>' % (x, y, d, b))
    return '<g>%s</g>' % "".join(out)


STARS = _stars()
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import selfie_cards as SC  # noqa: E402

SUN_GLOW = ('<defs><radialGradient id="psSunGlow"><stop offset="0" stop-color="#ffd59a" stop-opacity=".75"/>'
            '<stop offset=".45" stop-color="#ffb37a" stop-opacity=".28"/><stop offset="1" stop-color="#ffb37a" stop-opacity="0"/>'
            '</radialGradient></defs>')


def _sky_life(svg, key):
    """The sun rises and sinks a little, and its glow brightens the sky around it as it climbs; clouds drift."""
    m = re.search(r'<circle cx="([\d.-]+)" cy="([\d.-]+)" r="60" fill="url\(#ps\w+Sun\)"/><circle [^>]*r="11" fill="#fff6e0"/>', svg)
    if not m and key == "fuji":
        m = re.search(r'<circle cx="(300)" cy="(104)" r="34" fill="#fbe3c4" opacity="\.25"/><circle [^>]*r="15"[^>]*/>', svg)
    if not m:
        die("pano-%s: the sun was not found" % key)
    cx, cy = m.group(1), m.group(2)
    mv = ('<animateTransform attributeName="transform" type="translate" values="0 12;0 -10;0 12" dur="20s" '
          'calcMode="spline" keySplines=".45 0 .55 1;.45 0 .55 1" repeatCount="indefinite"/>')
    sun = (SUN_GLOW + '<g opacity=".5"><animate attributeName="opacity" values=".45;1;.45" dur="20s" calcMode="spline" '
           'keySplines=".45 0 .55 1;.45 0 .55 1" repeatCount="indefinite"/><g>%s<circle cx="%s" cy="%s" r="230" '
           'fill="url(#psSunGlow)"/></g></g><g>%s%s</g>' % (mv, cx, cy, mv, m.group(0)))
    clouds = ""
    if key != "fuji":
        clouds = ('<g fill="#fbe3d0" opacity=".5"><animateTransform attributeName="transform" type="translate" '
                  'values="-120 0;140 0;-120 0" dur="36s" repeatCount="indefinite"/><ellipse cx="120" cy="40" rx="66" ry="4.5"/>'
                  '<ellipse cx="170" cy="48" rx="40" ry="3.5"/><ellipse cx="560" cy="22" rx="74" ry="5"/>'
                  '<ellipse cx="610" cy="31" rx="44" ry="3.5"/><ellipse cx="930" cy="44" rx="60" ry="4"/></g>')
    svg = svg[:m.start()] + sun + clouds + svg[m.end():]
    if key == "fuji":
        c = '<g fill="#fbe9e4" opacity=".45">'
        if svg.count(c) != 1:
            die("pano-fuji: the clouds were not found")
        svg = svg.replace(c, c + '<animateTransform attributeName="transform" type="translate" values="-120 0;140 0;-120 0" '
                          'dur="36s" repeatCount="indefinite"/>')
    return svg


def write_scenes():
    os.makedirs(IMG_DIR, exist_ok=True)
    n = 0
    for key, kind in SCENES.items():
        svg = scene_svg(kind)
        IMG_V[key] = hashlib.sha1(svg.encode("utf-8")).hexdigest()[:8]
        f = os.path.join(IMG_DIR, key + ".svg")
        if not os.path.exists(f) or open(f, encoding="utf-8").read() != svg:
            open(f, "w", encoding="utf-8").write(svg)
            n += 1
    for key, _ in BAND:
        still = scene_svg(SCENES[key], "-100 -40 1200 240")
        if key == "italy":  # the scene's parked scooter sits under the promenade; only its handlebar would show
            v0 = still.find('<g transform="translate(560 196)">')
            if v0 < 0:
                die("pano-italy: the parked scooter was not found")
            still = still[:v0] + still[still.index("</g>", still.index('fill="#fff4c8"', v0)) + 4:]
        if key not in EXTRAS:
            die("no locals at work for the band place %s (EXTRAS)" % key)
        if key == "australia":  # the harbour ferry sails across to the Opera House and back (still picture unchanged)
            f0 = still.find('<path d="M820 176 H900')
            f1 = still.find('<rect x="874" y="169"', f0)
            if f0 < 0 or f1 < 0:
                die("pano-australia: the ferry was not found")
            f1 = still.index("/>", f1) + 2
            still_anim = still[:f0] + '<g>%s%s</g>' % (_drift(((0, 0), (-470, 0), (-470, 0), (0, 0)), 100), still[f0:f1]) + still[f1:]
        else:
            still_anim = still
        if key == "australia":  # the sun sat just off the right edge; bring it (and its path on the water) into view
            for o, n2 in (('cx="1180" cy="92"', 'cx="1030" cy="96"'), ('<rect x="1120" y="158"', '<rect x="970" y="158"')):
                if o not in still_anim:
                    die("pano-australia: %s not found" % o)
                still_anim = still_anim.replace(o, n2)
        still_anim = _sky_life(still_anim, key)
        svg = still_anim[:still_anim.rindex("</svg>")] + EXTRAS[key] + "</svg>\n"
        IMG_V["pano-still-" + key] = hashlib.sha1(still.encode("utf-8")).hexdigest()[:8]
        f = os.path.join(IMG_DIR, "pano-still-%s.svg" % key)
        if key != BAND[0][0]:  # only the first place is shown with reduced motion
            pass
        elif not os.path.exists(f) or open(f, encoding="utf-8").read() != still:
            open(f, "w", encoding="utf-8").write(still)
            n += 1
        # wide screens (B218, owner: "this part can be used for extension of the sky"): the same picture with the sky
        # carried up behind the headline, twinkling stars in its dark top, so tall landmarks are never cut off
        tall = svg.replace('viewBox="-100 -40 1200 240"', 'viewBox="%s"' % TALL_VB, 1)
        if tall == svg:
            die("pano-%s: the band viewBox was not found" % key)
        # planes crossing and fireworks now and then in the sky (owner, 12 Dec 2026; tools/selfie_cards.py)
        tall = tall[:tall.rindex("</svg>")] + STARS + SC.SKY + "</svg>\n"
        for name, body in (("pano-tall-" + key, tall),) + ((("pano-tall-still-" + key,
                           still.replace('viewBox="-100 -40 1200 240"', 'viewBox="%s"' % TALL_VB, 1)),) if key == BAND[0][0] else ()):
            IMG_V[name] = hashlib.sha1(body.encode("utf-8")).hexdigest()[:8]
            f = os.path.join(IMG_DIR, name + ".svg")
            if not os.path.exists(f) or open(f, encoding="utf-8").read() != body:
                open(f, "w", encoding="utf-8").write(body)
                n += 1
        IMG_V["pano-" + key] = hashlib.sha1(svg.encode("utf-8")).hexdigest()[:8]
        f = os.path.join(IMG_DIR, "pano-%s.svg" % key)
        if not os.path.exists(f) or open(f, encoding="utf-8").read() != svg:
            open(f, "w", encoding="utf-8").write(svg)
            n += 1
    # selfie postcards for the hero fans (owner, 12 Dec 2026): our own drawings, faceless figures
    for key in SC.KEYS:
        svg = SC.card(key)
        IMG_V[key] = hashlib.sha1(svg.encode("utf-8")).hexdigest()[:8]
        f = os.path.join(IMG_DIR, key + ".svg")
        if not os.path.exists(f) or open(f, encoding="utf-8").read() != svg:
            open(f, "w", encoding="utf-8").write(svg)
            n += 1
    if n:
        print("w187: wrote %d scene pictures in public/images/tours/" % n)


def pic(key, cls="tp-pic", lazy=True):
    return ('<img class="%s" src="/images/tours/%s.svg?v=%s" alt="" width="560" height="240"%s decoding="async">'
            % (cls, key, IMG_V[key], ' loading="lazy"' if lazy else ""))


# key, name on the card, partner path, "visits places like" (the partner's own line, w170 LIKE) or "", our guide (href, label)
# (our guide is no longer shown on the cards, owner 12 Dec 2026, B206; kept so main() still checks the pages exist)
GROUPS = [
    ("japan", "Japan", [
        ("japan", "Japan", "srp/d-japan", "Tokyo and Kyoto", ("/japan", "Japan hub")),
        ("fuji", "Mt Fuji", "v/mountain-mount-fuji", "Tokyo and Hakone", ("/blog/mt-fuji-day-trip", "Mt Fuji day trip guide")),
        ("kanto", "Tokyo and Kanto", "v/region-kanto", "Tokyo and Hakone", ("/blog/kamakura-day-trip", "Kamakura day trip")),
        ("kansai", "Kyoto, Osaka and Kansai", "v/region-kansai", "Kyoto and Osaka", ("/blog/kyoto-travel-guide", "Kyoto travel guide")),
        ("central", "Central Japan", "v/region-central-japan", "Tokyo and Kyoto", ("/blog/tateyama-kurobe-alpine-route", "Alpine Route guide")),
        ("hokkaido", "Hokkaido", "v/islands-hokkaido", "Sapporo and Asahikawa", ("/blog/hakodate-guide", "Hakodate guide")),
        ("kyushu", "Kyushu", "v/islands-kyushu", "Fukuoka and Kumamoto", ("/blog/hakata-station-guide", "Hakata Station guide")),
    ]),
    ("europe", "Europe", [
        ("europe", "Europe", "d/europe", "", ("/blog/europe-travel-packing-list", "Europe packing list")),
        ("italy", "Italy", "d/italy", "", ("/blog/italy-travel-packing-guide", "Italy guide")),
        ("spain", "Spain", "d/spain", "", ("/blog/spain-travel-packing-guide", "Spain guide")),
        ("france", "France", "d/france", "", ("/blog/france-travel-packing-guide", "France guide")),
        ("portugal", "Portugal", "d/portugal", "", ("/blog/portugal-travel-packing-guide", "Portugal guide")),
        ("greece", "Greece", "d/greece", "", ("/blog/greece-travel-packing-guide", "Greece guide")),
        ("switzerland", "Switzerland", "d/switzerland", "", ("/blog/switzerland-travel-packing-guide", "Switzerland guide")),
        ("germany", "Germany", "d/germany", "", ("/blog/germany-travel-packing-guide", "Germany guide")),
        ("england", "England", "d/england", "", ("/blog/uk-travel-packing-guide", "UK guide")),
    ]),
    ("asia", "Asia and the Caucasus", [
        ("thailand", "Thailand", "d/thailand", "", ("/blog/thailand-travel-packing-guide", "Thailand guide")),
        ("vietnam", "Vietnam", "d/vietnam", "", ("/blog/vietnam-travel-packing-guide", "Vietnam guide")),
        ("bali", "Bali", "v/islands-bali", "", ("/blog/bali-travel-packing-guide", "Bali guide")),
        ("korea", "South Korea", "d/south-korea", "", ("/blog/south-korea-travel-packing-guide", "South Korea guide")),
        ("china", "China", "d/china", "", ("/blog/china-travel-packing-guide", "China guide")),
        ("nepal", "Nepal", "d/nepal", "", ("/blog/nepal-travel-packing-guide", "Nepal guide")),
        ("srilanka", "Sri Lanka", "d/sri-lanka", "", ("/blog/sri-lanka-travel-packing-guide", "Sri Lanka guide")),
        ("azerbaijan", "Azerbaijan", "d/azerbaijan", "", ("/blog/baku-travel-packing-guide", "Baku guide")),
    ]),
    ("americas", "The Americas", [
        ("usa", "USA", "d/usa", "", ("/blog/usa-travel-packing-guide", "USA guide")),
        ("canada", "Canada", "d/canada", "", ("/blog/canada-travel-packing-guide", "Canada guide")),
        ("mexico", "Mexico", "d/mexico", "", ("/blog/mexico-travel-packing-guide", "Mexico guide")),
        ("costarica", "Costa Rica", "d/costa-rica", "", ("/blog/costa-rica-packing-list", "Costa Rica packing list")),
    ]),
    ("oceania", "Australia and New Zealand", [
        ("australia", "Australia", "d/australia", "", ("/blog/australia-travel-packing-guide", "Australia guide")),
        ("nz", "New Zealand", "d/new-zealand", "", ("/blog/new-zealand-travel-packing-guide", "New Zealand guide")),
    ]),
]
SOLO = ("solo", "Travelling alone?", "s/solo", ("/blog/female-solo-travel-guide", "solo travel guide"))

FAQ = [
    ("What is a guided multi-day tour?",
     "A trip with a set route that you book once: the tour runs on fixed dates, usually with a guide, and the operator "
     "arranges much of the transport and where you stay. What is included differs from tour to tour, so check each "
     "tour's own page before you book."),
    ("Is a package better than planning it myself?",
     "It depends on you. A package suits you if you would rather not book every train and hotel, like travelling with a "
     "group or are going somewhere for the first time. Planning it yourself gives you more freedom over the pace and the "
     "places. Our day-by-day itineraries and the free trip planner help with that."),
    ("Are flights included?",
     "Usually not. The tour site we link to says international flights are not included in the tour price, since "
     "travellers join from many countries, so you book your own flights to the start city and home from the end city. "
     "Some tours include flights within the trip, and a few include flights from home: check what is included on "
     "each tour's page."),
    ("Does PackSmart run these tours?",
     "No. PackSmart does not run tours or take bookings. The buttons on this page are partner links to a site where you "
     "can compare tours from many operators and book with them. PackSmart may earn a commission at no extra cost to you."),
    ("Do I still need a visa and travel insurance?",
     "A tour does not sort out your visa. Check the entry rules for your passport on the country's official pages. "
     "Whether travel insurance is included differs by tour, so check before you book."),
]

CSS = """<style id="tp-css">
.tp{--ink:#0f0f23;--muted:#5b6170;--line:#e6e1d6;--paper:#f7f2ea;background:var(--paper);color:var(--ink);font-family:'DM Sans',sans-serif}
/* the home page's faint travel drawings and its two flying planes behind the content below the hero (owner, 12 Dec 2026: "bring some elements - travel related in the background.. like the similar way we did for home page"); same tiles as w180 (B190, B193) */
.tp{position:relative;isolation:isolate;background-color:var(--paper);background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='420' height='420' viewBox='0 0 420 420'%3E%3Cg fill='none' stroke-linecap='round'%3E%3Cpath d='M20 330 C 110 230, 230 250, 330 120' stroke='%2300C9A7' stroke-opacity='.32' stroke-width='1.6' stroke-dasharray='2 7'/%3E%3Ccircle cx='92' cy='92' r='17' stroke='%23E94560' stroke-opacity='.22' stroke-width='1.4'/%3E%3Cpath d='M92 70 L92 114 M70 92 L114 92' stroke='%23E94560' stroke-opacity='.22' stroke-width='1.2'/%3E%3Cpath d='M92 76 L96 92 L92 108 L88 92 Z' stroke='%23E94560' stroke-opacity='.3' stroke-width='1'/%3E%3Crect x='300' y='300' width='58' height='42' rx='4' stroke='%230f0f23' stroke-opacity='.12' stroke-width='1.3' stroke-dasharray='3 3'/%3E%3Ccircle cx='329' cy='321' r='11' stroke='%230f0f23' stroke-opacity='.12' stroke-width='1.2'/%3E%3C/g%3E%3Cg fill='%23f2b134' fill-opacity='.35'%3E%3Ccircle cx='200' cy='40' r='2.2'/%3E%3Ccircle cx='380' cy='220' r='1.8'/%3E%3Ccircle cx='40' cy='200' r='1.6'/%3E%3C/g%3E%3C/svg%3E"),url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='560' height='560' viewBox='0 0 560 560'%3E%3Cg fill='none' stroke-linecap='round'%3E%3Cpath d='M520 80 C 430 170, 400 300, 250 330' stroke='%23E94560' stroke-opacity='.22' stroke-width='1.5' stroke-dasharray='2 7'/%3E%3Ccircle cx='120' cy='440' r='30' stroke='%2300a68a' stroke-opacity='.16' stroke-width='1.4'/%3E%3Ccircle cx='120' cy='440' r='24' stroke='%2300a68a' stroke-opacity='.12' stroke-width='1' stroke-dasharray='2 3'/%3E%3Cpath d='M104 440 L136 440' stroke='%2300a68a' stroke-opacity='.18' stroke-width='1.2'/%3E%3Cpath d='M430 470 q14 -18 28 0 t28 0 t28 0' stroke='%230f0f23' stroke-opacity='.1' stroke-width='1.3'/%3E%3C/g%3E%3C/svg%3E");background-size:420px 420px,560px 560px;background-position:0 0,210px 140px}
.tp>.tp-fly{position:absolute;inset:0;z-index:-1;overflow:hidden;pointer-events:none;clip-path:inset(0)}
.tp>.tp-fly::before,.tp>.tp-fly::after{content:"";position:fixed;pointer-events:none;will-change:transform}
.tp>.tp-fly::before{left:-600px;top:0;width:calc(100vw + 600px);height:calc(100vh + 500px);background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='600' height='500' viewBox='0 0 600 500'%3E%3Cg fill='%2300C9A7'%3E%3Ccircle cx='317.7' cy='150.2' r='1.3' fill-opacity='0.50'/%3E%3Ccircle cx='310.8' cy='156.0' r='1.3' fill-opacity='0.44'/%3E%3Ccircle cx='303.9' cy='161.8' r='1.3' fill-opacity='0.38'/%3E%3Ccircle cx='297.0' cy='167.5' r='1.3' fill-opacity='0.32'/%3E%3Ccircle cx='290.1' cy='173.3' r='1.3' fill-opacity='0.26'/%3E%3Ccircle cx='283.1' cy='179.1' r='1.3' fill-opacity='0.20'/%3E%3Ccircle cx='276.2' cy='184.8' r='1.3' fill-opacity='0.14'/%3E%3C/g%3E%3Cg transform='translate(330 140) rotate(-39.8) scale(1.15)' fill='%2300C9A7' fill-opacity='.5'%3E%3Cpath d='M-9 0 L6 -1.6 L9 0 L6 1.6 Z'/%3E%3Cpath d='M-1 0 L-5 -7 L-2 -7 L4 0 L-2 7 L-5 7 Z'/%3E%3Cpath d='M-8 0 L-10 -3.5 L-8.5 -3.5 L-6 0 L-8.5 3.5 L-10 3.5 Z'/%3E%3C/g%3E%3C/svg%3E") 0 0/600px 500px;animation:tpFlyA 70s linear infinite}
.tp>.tp-fly::after{left:0;top:-390px;width:calc(100vw + 1050px);height:calc(100vh + 390px);background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='1050' height='390' viewBox='0 0 1050 390'%3E%3Cg fill='%23E94560'%3E%3Ccircle cx='535.0' cy='224.4' r='1.3' fill-opacity='0.50'/%3E%3Ccircle cx='543.4' cy='221.3' r='1.3' fill-opacity='0.44'/%3E%3Ccircle cx='551.9' cy='218.2' r='1.3' fill-opacity='0.38'/%3E%3Ccircle cx='560.3' cy='215.0' r='1.3' fill-opacity='0.32'/%3E%3Ccircle cx='568.7' cy='211.9' r='1.3' fill-opacity='0.26'/%3E%3Ccircle cx='577.2' cy='208.8' r='1.3' fill-opacity='0.20'/%3E%3Ccircle cx='585.6' cy='205.6' r='1.3' fill-opacity='0.14'/%3E%3C/g%3E%3Cg transform='translate(520 230) rotate(159.6) scale(1.15)' fill='%23E94560' fill-opacity='.4'%3E%3Cpath d='M-9 0 L6 -1.6 L9 0 L6 1.6 Z'/%3E%3Cpath d='M-1 0 L-5 -7 L-2 -7 L4 0 L-2 7 L-5 7 Z'/%3E%3Cpath d='M-8 0 L-10 -3.5 L-8.5 -3.5 L-6 0 L-8.5 3.5 L-10 3.5 Z'/%3E%3C/g%3E%3C/svg%3E") 0 0/1050px 390px;animation:tpFlyB 95s linear infinite}
@keyframes tpFlyA{to{transform:translate(600px,-500px)}}
@keyframes tpFlyB{to{transform:translate(-1050px,390px)}}
@media (prefers-reduced-motion:reduce){.tp>.tp-fly::before,.tp>.tp-fly::after{animation:none}}
@@WHITE_PLANES@@
.tp-wrap{max-width:1180px;margin:0 auto;padding-left:max(4vw,16px);padding-right:max(4vw,16px)}
.tp-hero{position:relative;overflow:hidden;background:radial-gradient(45% 60% at 92% 0%,rgba(0,201,167,.22),transparent 70%),radial-gradient(40% 55% at 0% 100%,rgba(233,69,96,.2),transparent 70%),radial-gradient(120% 90% at 70% 10%,#24275a 0%,#13142e 55%,#0b0b1d 100%);color:#fff;padding:120px 0 250px}
.tp-hero>.tp-wrap{position:relative;z-index:1}
.tp-band{position:absolute;left:0;right:0;bottom:0;height:250px;z-index:0;pointer-events:none;-webkit-mask-image:linear-gradient(to bottom,transparent,#000 42%);mask-image:linear-gradient(to bottom,transparent,#000 42%)}
.tp-scn{position:absolute;inset:0;background-size:cover;background-position:center bottom;opacity:0;transition:opacity 1.4s ease;background-image:var(--s)}
@media (min-width:761px){.tp-hero{padding-bottom:max(250px,calc(16vw + 40px))}.tp-band{top:0;height:auto;-webkit-mask-image:none;mask-image:none}.tp-scn{background-image:var(--t);background-size:100% auto;-webkit-mask-image:linear-gradient(transparent,#000 24%);mask-image:linear-gradient(transparent,#000 24%);-webkit-mask-size:100% 37.5vw;mask-size:100% 37.5vw;-webkit-mask-position:center bottom;mask-position:center bottom;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat}}
.tp-scn.on{opacity:.9}
.tp-path{position:absolute;left:0;right:0;bottom:0;height:26px;background:repeating-linear-gradient(90deg,rgba(255,255,255,.07) 0 2px,transparent 2px 46px),linear-gradient(#8a7562,#5f5044);box-shadow:inset 0 2px 0 rgba(255,255,255,.18)}
.tp-cast{position:absolute;inset:0;opacity:0;transition:opacity 1.4s}.tp-cast.on{opacity:1}
.tp-local{position:absolute;bottom:12px;height:118px;transform-origin:50% 100%}
.tp-scoot{left:calc(71% + 30px);width:80px;height:92px;margin-left:0;bottom:8px}
.tp-cast.on .tp-scoot{animation:tpRide 3.5s cubic-bezier(.15,.55,.3,1) both}.tp-cast .tp-scoot.parked{animation:none}
@keyframes tpRide{from{transform:translateX(calc(29vw + 60px))}to{transform:none}}
.tp-local svg,.tp-walk svg{display:block;width:100%;height:100%;overflow:visible}
.tp-gw{opacity:0}
.greet .tp-afg{opacity:0}
.greet .tp-gw{opacity:1;transform-box:fill-box;transform-origin:0 100%;animation:tpGw .32s ease-in-out infinite alternate}
@keyframes tpGw{from{transform:rotate(-12deg)}to{transform:rotate(14deg)}}
.tp-place{position:absolute;right:max(4vw,16px);bottom:38px;font-size:.78rem;font-weight:700;letter-spacing:.02em;color:rgba(255,255,255,.78);background:rgba(15,15,35,.45);padding:4px 10px;border-radius:999px;transition:opacity .5s}
.tp-place.out{opacity:0}
.tp-flash,.tp-pt{opacity:0}
.react .tp-flash{animation:tpFlash 1.2s ease-out .3s 1}
.react .tp-pt{opacity:1;transition:opacity .2s}
.react .tp-afp{opacity:0}
.react .tp-hop{animation:tpHop .32s ease-in-out .2s 4 alternate}
.tp-wave{transform-box:fill-box;transform-origin:0 100%}
.react .tp-wave{animation:tpWave .3s ease-in-out 6 alternate}
.tp-walk.stop{animation-play-state:paused}
@keyframes tpFlash{0%{opacity:0}8%{opacity:.95}40%{opacity:0}100%{opacity:0}}
@keyframes tpHop{from{transform:translateY(0)}to{transform:translateY(-6px)}}
@keyframes tpWave{from{transform:rotate(-6deg)}to{transform:rotate(8deg)}}
.tp-walk{position:absolute;left:0;bottom:6px;width:370px;height:118px;z-index:0;animation:tpWalk 70s linear infinite;pointer-events:none}
.tp-walk svg{overflow:visible}.tp-kr{transition:transform 1.1s cubic-bezier(.3,.6,.4,1)}.tp-walk.run .tp-kr{transform:translateX(300px)}
.tp-walk svg{display:block;width:100%;height:100%;overflow:visible}
@keyframes tpWalk{from{transform:translateX(-390px)}to{transform:translateX(calc(100vw + 20px))}}
@media (prefers-reduced-motion:reduce){.tp-walk{animation:none;left:24%}.tp-scn,.tp-cast{transition:none}.tp-cast .tp-scoot{animation:none}}
.tp-hero .tp-wrap{display:grid;grid-template-columns:minmax(0,1fr) 400px;gap:32px;align-items:center}
.tp-kick{color:#5ee6cc;font-weight:700;font-size:.92rem;margin:0 0 10px}
.tp-hero h1{font-size:clamp(2.1rem,4.6vw,3.3rem);line-height:1.05;letter-spacing:-.025em;margin:0 0 14px}
.tp-hero p.tp-lead{font-size:1.1rem;line-height:1.55;color:#d9dcef;max-width:640px;margin:0}
.tp-fan{position:relative;height:300px}
.tp-pc{position:absolute;box-sizing:content-box;width:250px;height:auto;aspect-ratio:7/3;border:7px solid #fff;border-bottom-width:22px;border-radius:6px;box-shadow:0 18px 40px -14px rgba(0,0,0,.6);background:#1a1a3e}
.tp-pc:nth-child(1){left:0;top:24px;transform:rotate(-7deg)}
.tp-pc:nth-child(2){right:0;top:0;transform:rotate(5deg)}
.tp-pc:nth-child(3){left:70px;top:150px;transform:rotate(-1deg);z-index:1}
.tp-jump{display:flex;flex-wrap:wrap;gap:8px;margin:22px 0 0;padding:0;list-style:none}
.tp-jump a{display:inline-block;padding:8px 14px;border-radius:999px;border:1px solid rgba(255,255,255,.28);color:#fff;text-decoration:none;font-weight:700;font-size:.9rem}
.tp-jump a:hover{background:rgba(255,255,255,.12)}
.tp-fit{padding:44px 0 8px}
.tp-fit .tp-wrap{display:grid;grid-template-columns:1fr;gap:16px}
@media(min-width:761px){.tp-fit .tp-box ul{display:grid;grid-template-columns:repeat(3,auto);justify-content:start;column-gap:44px}}
.tp-box{background:#fff;border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px}
.tp-box h2{font-size:1.2rem;margin:0 0 10px;letter-spacing:-.01em}
.tp-box ul{margin:0;padding-left:20px;line-height:1.6;color:#333}
.tp-box a{color:#00866f;font-weight:700}
.tp-sec{padding:36px 0 8px;scroll-margin-top:80px}
.tp-fit{background:linear-gradient(rgba(240,160,120,.26),transparent)}
.tp-sec{background:radial-gradient(55% 50% at 96% 50%,rgba(240,150,110,.24),transparent),radial-gradient(35% 50% at 2% 50%,rgba(140,120,220,.10),transparent)}
.tp-sec:nth-of-type(even){background:radial-gradient(55% 50% at 4% 50%,rgba(0,201,167,.18),transparent),radial-gradient(35% 50% at 98% 50%,rgba(233,69,96,.08),transparent)}
.tp-sec .tp-card{box-shadow:0 10px 26px -20px rgba(15,15,35,.28)}
.tp-sec h2{font-size:clamp(1.6rem,3vw,2.1rem);letter-spacing:-.02em;line-height:1.1;margin:0 0 16px}
.tp-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px}
.tp-card{background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px 18px 16px;display:flex;flex-direction:column;gap:6px;min-width:0;overflow:hidden}
.tp-pic{display:block;width:calc(100% + 36px);max-width:none;height:auto;aspect-ratio:7/3;margin:-18px -18px 8px;background:#1a1a3e;transition:transform .4s ease}
.tp-card:hover .tp-pic{transform:scale(1.03)}
.tp-card h3{font-size:1.15rem;margin:0;letter-spacing:-.01em}
.tp-card p{margin:0;color:var(--muted);font-size:.93rem;line-height:1.45}
.tp-card .tp-go{margin-top:auto;padding-top:10px;display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px}
.tp-btn{display:inline-block;background:#E94560;color:#fff;font-weight:700;padding:10px 16px;border-radius:999px;text-decoration:none;font-size:.92rem;line-height:1.2}
.tp-btn:hover{background:#c9334d}
.tp-card small{color:#777;font-size:.78rem}
.tp-tags{list-style:none;margin:4px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:6px}
.tp-tags li{font-size:.76rem;font-weight:700;color:#0b6b5a;background:#e8f8f3;border:1px solid #c4ede1;border-radius:999px;padding:3px 9px;line-height:1.3}
.tp-note{font-size:.84rem;color:#aeb3d1;margin:14px 0 0}
.tp-solo{margin:36px 0 0}
.tp-solo .tp-card{flex-direction:row;flex-wrap:wrap;align-items:center;gap:12px 20px;background:linear-gradient(135deg,#f0faf7,#fff8ec);border-color:#bfeee2}
.tp-solo .tp-card>div{flex:1 1 320px;min-width:0}
/* tp-glass: the cards as frosted glass with a shine (owner, 12 Dec 2026: "can you make the boxes translucent and shiny?"), like the home planner's glass (B191): see-through white, a bright top edge, a soft highlight at the top left and a light that sweeps across on hover; the blur only from 761 px, so phones do not redraw 31 blurred cards while the planes fly behind */
.tp-sec .tp-card,.tp-solo .tp-card{position:relative;isolation:isolate;background:linear-gradient(160deg,rgba(255,255,255,.46),rgba(255,255,255,.12) 50%,rgba(255,255,255,.28));border:1px solid rgba(255,255,255,.95);box-shadow:inset 0 2px 1px rgba(255,255,255,.95),inset 0 -1px 0 rgba(255,255,255,.7),inset 0 -18px 34px rgba(255,255,255,.4),inset 12px 0 26px rgba(255,255,255,.18),0 26px 46px -26px rgba(15,15,35,.42),0 8px 18px -12px rgba(15,15,35,.18)}
.tp-sec .tp-card::after,.tp-solo .tp-card::after{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;z-index:1;background:linear-gradient(128deg,rgba(255,255,255,.34) 0,rgba(255,255,255,.12) 34%,rgba(255,255,255,0) 34.4%),radial-gradient(70% 45% at 15% 0%,rgba(255,255,255,.6),transparent 70%),linear-gradient(118deg,transparent 30%,rgba(255,255,255,.75) 47%,rgba(255,255,255,.2) 53%,transparent 62%) no-repeat -160% 0/55% 100%;background-repeat:no-repeat;animation:tpShine 18s ease-in-out infinite}
.tp-grid .tp-card:nth-child(4n+2)::after{animation-delay:4.5s}.tp-grid .tp-card:nth-child(4n+3)::after{animation-delay:9s}.tp-grid .tp-card:nth-child(4n)::after{animation-delay:13.5s}
@keyframes tpShine{0%,72%{background-position:0 0,0 0,-160% 0}94%,100%{background-position:0 0,0 0,260% 0}}
.tp-sec .tp-card::before,.tp-solo .tp-card::before{content:"";position:absolute;inset:-1px;border-radius:inherit;padding:1px;pointer-events:none;z-index:2;background:linear-gradient(135deg,rgba(0,201,167,.75),rgba(255,255,255,.6) 30%,rgba(255,255,255,.2) 70%,rgba(233,69,96,.6));-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude}
.tp-solo .tp-card{background:linear-gradient(135deg,rgba(232,250,245,.45),rgba(255,248,236,.25))}
.tp-card .tp-tags li{background:rgba(232,248,243,.5);border-color:rgba(160,225,206,.8)}
@media (min-width:761px){.tp-sec .tp-card,.tp-solo .tp-card{-webkit-backdrop-filter:blur(6px) saturate(1.4);backdrop-filter:blur(3px) saturate(1.5)}}
@media (prefers-reduced-motion:reduce){.tp-sec .tp-card::after,.tp-solo .tp-card::after{animation:none}}
.tp-faq{padding:44px 0 56px}
.tp-faq h2{font-size:clamp(1.6rem,3vw,2.1rem);letter-spacing:-.02em;margin:0 0 14px}
.tp-faq details{background:#fff;border:1px solid var(--line);border-radius:14px;padding:14px 18px;margin:0 0 10px}
.tp-faq summary{font-weight:700;cursor:pointer;font-size:1.02rem}
.tp-faq details p{margin:10px 0 0;line-height:1.6;color:#333}
.tp-disc{font-size:.85rem;color:var(--muted);margin:18px 0 0}
.tp-disc a{color:inherit}
.nav,.nav.scrolled{background:rgba(15,15,35,.94);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border-bottom:1px solid rgba(255,255,255,.08)}
.nav .nav-brand,.nav .nav-links>a:not(.nav-cta-btn),.nav .nav-links .nav-dd-top{color:#fff}
.nav-links>a:not(.nav-cta-btn):hover,.nav-dd-top:hover{color:#5ee6cc}
/* the phone menu on the dark bar (owner, 12 Dec 2026, screen video: the page showed through it and its links were dark grey on navy): solid navy, no nested blur, white links */
@media (max-width:1024px){.nav-links.open{background:#0f0f23!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important;border-bottom-color:rgba(255,255,255,.08)}.nav-links.open a:not(.nav-cta-btn),.nav-links.open .nav-dd-top{color:#fff!important}.nav-links.open .nav-dd-menu a.nav-dd-all{color:#5ee6cc!important}}
.mobile-menu-btn span{background:#fff}
@media (max-width:760px){.tp-hero{padding:96px 0 170px}.tp-band{height:170px;-webkit-mask-image:linear-gradient(to bottom,transparent,#000 18%);mask-image:linear-gradient(to bottom,transparent,#000 18%)}.tp-path{height:18px}.tp-walk{width:259px;height:83px;bottom:3px;animation-duration:45s}.tp-local{transform:scale(.7);bottom:5px}.tp-scoot{left:calc(71% + 16px)}.tp-cast.on .tp-scoot{animation-name:tpRideP}@keyframes tpRideP{from{transform:translateX(calc(29vw + 50px)) scale(.7)}to{transform:scale(.7)}}.tp-place{bottom:auto;top:20px}.tp-hero .tp-wrap{grid-template-columns:1fr}.tp-fan{height:150px;max-width:340px;width:100%}.tp-pc{width:150px;border-width:5px;border-bottom-width:14px}.tp-pc:nth-child(1){top:14px}.tp-pc:nth-child(3){left:auto;right:70px;top:70px}.tp-fit .tp-wrap{grid-template-columns:1fr}}
</style>
"""

import white_planes  # noqa: E402  the white planes (B263), as on the home page and /blog
CSS = CSS.replace("@@WHITE_PLANES@@", white_planes.css(".tp>.tp-fly>i"))


# a tour group walking along the foot of the hero (12 Dec 2026, B208, owner: "some character of this page, maybe some
# guide like people and the travellers, all in the background"): a guide with a raised flag in front, travellers
# behind (rolling suitcase, backpack, camera, a child). Human figures with real proportions (owner: the first,
# round-headed ones "look like alien"), then in colour with varied skin tones and no faces (owner: "add some colors").
# They cross the hero in front of a band of our drawn places that changes every 9 s; at each change they stop and
# react (a camera flash, the flag waves, a traveller points, the child hops), then walk on (owner: "the background of
# the hero changes, and people react"). Legs and arms swing (SVG animation); all still for prefers-reduced-motion.
SHOE = "#2b2733"


def _person(x, s, c, kind="", hair="short", delay=0.0, walk=True):
    """One figure, side view facing right, feet on y=88. c: skin, shirt, pants, hair (colours). No face.
    walk=False: standing (the locals). Kinds "", "pack" and the locals have a hidden raised arm (tp-gw) that waves
    when the group passes a local (class greet), in place of the hanging arm (tp-afg)."""
    def P(v): return v * s
    g = 88
    hip = g - P(38); sh = g - P(62); hc = g - P(70)

    def swing(rev, deg):
        if not walk:
            return ""
        a, b = (deg, -deg) if rev else (-deg, deg)
        return ('<animateTransform attributeName="transform" type="rotate" values="%d;%d;%d" keyTimes="0;.5;1" '
                'calcMode="spline" keySplines=".45 0 .55 1;.45 0 .55 1" dur="1s" begin="-%.2fs" repeatCount="indefinite"/>'
                % (a, b, a, delay))

    def leg(rev, shade):
        return ('<g transform="translate(0 %.1f)"><g>%s<path d="M%.1f 0 L%.1f 0 L%.1f %.1f L%.1f %.1f Z" fill="%s"/>'
                '<path d="M%.1f %.1f q%.1f -%.1f %.1f 0 z" fill="%s"/></g></g>'
                % (hip, swing(rev, 18), -P(3.8), P(3.8), P(2.5), P(36), -P(2.5), P(36), shade,
                   -P(2.8), P(38.2), P(5.2), P(4.6), P(9.4), SHOE))

    def arm(rev, shade, cls=""):
        return ('<g class="%s" transform="translate(0 %.1f)"><g>%s<line x1="0" y1="0" x2="0" y2="%.1f" stroke="%s" '
                'stroke-width="%.1f" stroke-linecap="round"/><circle cx="0" cy="%.1f" r="%.1f" fill="%s"/></g></g>'
                % (cls, sh + P(2), swing(rev, 16), P(20), shade, P(4.2), P(22.5), P(2.2), c["skin"]))
    dark = lambda col: col  # same colour; depth comes from drawing order
    torso = ('<path d="M%.1f %.1f Q0 %.1f %.1f %.1f L%.1f %.1f Q0 %.1f %.1f %.1f Z" fill="%s"/>' %
             (-P(7), sh + P(1), sh - P(2), P(7), sh + P(1), P(5.6), hip + P(3), hip + P(5), -P(5.6), hip + P(3), c["shirt"]))
    neck = '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"/>' % (-P(1.8), hc + P(4), P(3.6), P(5), c["skin"])
    hairback = '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (-P(.6), hc - P(.8), P(6.3), c["hair"])
    face = '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (P(1.1), hc + P(.6), P(5.5), c["skin"])
    extra = {"bun": '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (-P(5.2), hc - P(4.5), P(3.2), c["hair"]),
             "pony": '<path d="M%.1f %.1f q-%.1f %.1f -%.1f %.1f q%.1f -%.1f %.1f -%.1f z" fill="%s"/>'
                     % (-P(4), hc - P(2), P(6), P(3), P(5), P(10), P(4), P(2), P(6), P(9), c["hair"]),
             "cap": '<path d="M%.1f %.1f a%.1f %.1f 0 0 1 %.1f 0 l%.1f 0 l0 %.1f l-%.1f 0z" fill="%s"/>'
                    % (-P(6), hc - P(1), P(6.4), P(6.4), P(12.8), P(4.2), P(1.7), P(17), c.get("acc", "#c0392b"))}.get(hair, "")
    back_arm, front_arm, behind, front = arm(True, c["shirt"]), arm(False, c["shirt"], "tp-af"), "", ""
    top = sh + P(2)
    if kind == "guide":
        front_arm = ('<g class="tp-wave"><line x1="0" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>'
                     '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>'
                     '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#d8d9e6" stroke-width="%.1f" stroke-linecap="round"/>'
                     '<path class="tp-flag" d="M%.1f %.1f l%.1f %.1f l-%.1f %.1f z" fill="#00C9A7"/></g>') % (
            top, P(9), top - P(15), c["shirt"], P(4.2), P(9.5), top - P(16), P(2.3), c["skin"],
            P(10), top - P(6), P(10), top - P(48), P(1.8), P(10), top - P(48), P(18), P(5.5), P(18), P(5.5))
        extra = ('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#c9a35f"/><path d="M%.1f %.1f q%.1f -%.1f %.1f 0 z" fill="#c9a35f"/>'
                 % (P(.5), hc - P(3.4), P(10), P(2), -P(5), hc - P(3.4), P(5.5), P(8), P(11)))
    if kind == "pack":
        behind = '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s"/>' % (-P(15), sh + P(2), P(9), P(21), P(3), c.get("acc", "#e0a030"))
    if kind == "case":
        back_arm = ('<line x1="0" y1="%.1f" x2="-%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>'
                    '<line x1="-%.1f" y1="%.1f" x2="-%.1f" y2="%.1f" stroke="#9aa0b8" stroke-width="%.1f"/>'
                    '<rect x="-%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s"/>'
                    '<circle cx="-%.1f" cy="%.1f" r="%.1f" fill="#2b2733"/><circle cx="-%.1f" cy="%.1f" r="%.1f" fill="#2b2733"/>') % (
            sh + P(2), P(9), sh + P(20), c["shirt"], P(4.2), P(10), sh + P(21), P(16), g - P(26), P(1.6),
            P(30), g - P(27), P(17), P(24), P(3), c.get("acc", "#e94560"), P(26), g - P(2), P(2), P(17), g - P(2), P(2))
    if kind == "camera":
        front_arm = ('<line x1="0" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>'
                     '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="#2b2733"/>'
                     '<circle class="tp-flash" cx="%.1f" cy="%.1f" r="%.1f" fill="#fff"/>') % (
            sh + P(2), P(8), sh + P(14), c["shirt"], P(4.2), P(6), sh + P(10), P(8), P(6), P(1.5),
            P(15), sh + P(13), P(9))
    if kind in ("", "pack", "kid", "local-balloons"):
        front_arm = front_arm.replace('class="tp-af"', 'class="tp-af tp-afg"')
        front_arm += ('<g class="tp-gw"><line x1="0" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" '
                      'stroke-linecap="round"/><circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/></g>'
                      % (top, P(6), top - P(19), c["shirt"], P(4.2), P(6.6), top - P(21.5), P(2.3), c["skin"]))
    if kind == "local-balloons":  # a balloon seller: the back arm holds up a bunch of balloons that bob in the breeze
        hx, hy = P(4), sh - P(8)
        back_arm = ('<line x1="0" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>'
                    '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>'
                    % (sh + P(2), hx, hy, c["shirt"], P(4.2), hx, hy, P(2.2), c["skin"]))
        for k, (dx, dy, col) in enumerate(((-8, -40, "#e94560"), (3, -46, "#f2c94c"), (12, -38, "#3fa7d6"),
                                           (-1, -33, "#7cc36a"), (8, -52, "#c06cc8"))):
            bx, by = hx + P(dx), hy + P(dy)
            back_arm += ('<g><animateTransform attributeName="transform" type="rotate" values="-5 %.1f %.1f;5 %.1f %.1f;-5 %.1f %.1f" '
                         'dur="%.1fs" repeatCount="indefinite"/><line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#e8e4f2" '
                         'stroke-width="%.1f"/><ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>'
                         '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#ffffff" opacity=".35"/></g>'
                         % (hx, hy, hx, hy, hx, hy, 2.4 + k * .3, hx, hy, bx, by + P(6), P(.6), bx, by, P(5), P(6), col,
                            bx - P(1.6), by - P(2), P(1.3), P(2)))
    if kind == "local-flowers":  # a flower stall: two buckets of flowers, holding a bunch out to passers-by
        tt = g - P(22)  # a wooden crate, buckets of flowers on it
        front += ('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#a0703f"/>'
                  '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#7d5530" stroke-width="%.1f"/>'
                  % (P(10), tt, P(30), P(22), P(10), tt + P(11), P(40), tt + P(11), P(1)))
        for bx, bh, col in ((P(11), P(14), "#5b7fa8"), (P(26), P(11), "#e8b14a")):
            front += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s"/>' % (bx, tt - bh, P(13), bh, P(1.5), col)
            for k, fc in enumerate(("#e94560", "#f2c94c", "#ffffff", "#f28c38", "#c06cc8", "#e94560")):
                fx = bx + P(1.2 + k * 2.1)
                fy = tt - bh - P(5 + (k % 3) * 3.5)
                front += ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#5f8a4a" stroke-width="%.1f"/>'
                          '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>'
                          % (fx, tt - bh, fx, fy, P(.8), fx, fy, P(2.6), fc))
        front_arm = ('<g class="tp-af tp-afg" transform="translate(0 %.1f)"><g><animateTransform attributeName="transform" '
                     'type="rotate" values="-62;-50;-62" dur="2.2s" repeatCount="indefinite"/>'
                     '<line x1="0" y1="0" x2="0" y2="%.1f" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>'
                     '<path d="M0 %.1f l-%.1f %.1f h%.1f z" fill="#f3efe6"/>'
                     '<circle cx="-%.1f" cy="%.1f" r="%.1f" fill="#e94560"/><circle cx="%.1f" cy="%.1f" r="%.1f" fill="#f2c94c"/>'
                     '<circle cx="0" cy="%.1f" r="%.1f" fill="#c06cc8"/>'
                     '<circle cx="0" cy="%.1f" r="%.1f" fill="%s"/></g></g>'
                     % (sh + P(2), P(20), c["shirt"], P(4.2), P(22), P(4), P(8), P(8),
                        P(2.4), P(31), P(2.6), P(2.4), P(31), P(2.6), P(33.5), P(2.6), P(22.5), P(2.2), c["skin"]))
        front_arm += ('<g class="tp-gw"><line x1="0" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" '
                      'stroke-linecap="round"/><circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/></g>'
                      % (top, P(6), top - P(19), c["shirt"], P(4.2), P(6.6), top - P(21.5), P(2.3), c["skin"]))
    if kind == "local-cart":  # a snack cart: stirring the pot, steam rising, a striped umbrella
        cx0, cx1, ct = P(12), P(50), g - P(40)
        behind = ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#8a7562" stroke-width="%.1f"/>'
                  '<path d="M%.1f %.1f q%.1f -%.1f %.1f 0 z" fill="#e94560"/>'
                  '<path d="M%.1f %.1f q%.1f -%.1f %.1f 0 z" fill="#ffffff" opacity=".85"/>'
                  % ((cx0 + cx1) / 2, ct, (cx0 + cx1) / 2, ct - P(46), P(1.4),
                     cx0 - P(8), ct - P(44), (cx1 - cx0 + P(16)) / 2, P(16), cx1 - cx0 + P(16),
                     (cx0 + cx1) / 2 - P(5), ct - P(44), P(5), P(15.5), P(10)))
        front += ('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="#c8813a"/>'
                  '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#f2c94c"/>'
                  '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="#4a4038"/>'
                  '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#2b2733"/><circle cx="%.1f" cy="%.1f" r="%.1f" fill="#2b2733"/>'
                  % (cx0, ct, cx1 - cx0, P(26), P(2), cx0, ct + P(8), cx1 - cx0, P(3),
                     cx0 + P(8), ct - P(7), P(14), P(7), P(2), cx0 + P(7), g - P(6), P(6), cx1 - P(7), g - P(6), P(6)))
        front += "".join('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#fff" opacity="0">'
                         '<animate attributeName="cy" values="%.1f;%.1f" dur="2.4s" begin="%.1fs" repeatCount="indefinite"/>'
                         '<animate attributeName="opacity" values="0;.7;0" dur="2.4s" begin="%.1fs" repeatCount="indefinite"/>'
                         '</circle>' % (cx0 + P(12 + k * 4), ct - P(8), P(2.6), ct - P(8), ct - P(30), k * .8, k * .8)
                         for k in range(3))
        front_arm = ('<g class="tp-af tp-afg" transform="translate(0 %.1f)"><g><animateTransform attributeName="transform" '
                     'type="rotate" values="-70;-50;-70" dur="1.2s" repeatCount="indefinite"/>'
                     '<line x1="0" y1="0" x2="0" y2="%.1f" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>'
                     '<circle cx="0" cy="%.1f" r="%.1f" fill="%s"/>'
                     '<line x1="0" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#b08850" stroke-width="%.1f"/></g></g>'
                     % (sh + P(2), P(20), c["shirt"], P(4.2), P(22.5), P(2.2), c["skin"], P(22), P(6), P(30), P(1.4)))
        front_arm += ('<g class="tp-gw"><line x1="0" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" '
                      'stroke-linecap="round"/><circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/></g>'
                      % (top, P(6), top - P(19), c["shirt"], P(4.2), P(6.6), top - P(21.5), P(2.3), c["skin"]))
    if kind == "local-juggler":  # a street juggler: three balls looping over both hands, a hat on the ground for coins
        def jarm(dx, dy, rot, begin):
            return ('<g transform="translate(0 %.1f)"><g><animateTransform attributeName="transform" type="rotate" '
                    'values="0;%d;0" dur=".6s" begin="%.1fs" repeatCount="indefinite"/><line x1="0" y1="0" x2="%.1f" y2="%.1f" '
                    'stroke="%s" stroke-width="%.1f" stroke-linecap="round"/><circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/></g></g>'
                    % (sh + P(2), rot, begin, P(dx), P(dy), c["shirt"], P(4.2), P(dx), P(dy), P(2.2), c["skin"]))
        back_arm, front_arm = jarm(9, 12, -10, 0), jarm(13, 10, -10, .3)
        jx, jy, rx, ry = P(11), sh - P(6), P(5), P(20)  # loops from the hands to above the head
        loop = "M%.1f %.1f a%.1f %.1f 0 1 1 %.1f 0 a%.1f %.1f 0 1 1 -%.1f 0" % (jx - rx, jy, rx, ry, 2 * rx, rx, ry, 2 * rx)
        front += "".join('<circle r="%.1f" fill="%s"><animateMotion path="%s" dur="1.2s" begin="-%.1fs" repeatCount="indefinite"/>'
                         '</circle>' % (P(2.6), col, loop, k * .4) for k, col in enumerate(("#e94560", "#f2c94c", "#3fa7d6")))
        front += ('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#2b2733"/><ellipse cx="%.1f" cy="%.1f" rx="%.1f" '
                  'ry="%.1f" fill="#4a4038"/>' % (P(24), g - P(1.5), P(8), P(2), P(24), g - P(3), P(5), P(3.5)))
    if kind == "local-busker":  # a busker playing guitar, notes drifting up, the open guitar case in front
        gx, gy = P(5), hip - P(3)
        back_arm = ('<line x1="0" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>'
                    '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>'
                    % (sh + P(2), P(12), sh + P(14), c["shirt"], P(4.2), P(12), sh + P(14), P(21), sh + P(8), c["skin"], P(2.4)))
        front += ('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#5a3f2e" stroke-width="%.1f" stroke-linecap="round"/>'
                  '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#c8813a" transform="rotate(-25 %.1f %.1f)"/>'
                  '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#4a3020"/>'
                  % (gx, gy, P(26), sh + P(6), P(2.2), gx, gy, P(9), P(7), gx, gy, gx + P(1), gy - P(1), P(2.2)))
        front_arm = ('<g transform="translate(0 %.1f)"><g><animateTransform attributeName="transform" type="rotate" '
                     'values="-38;-24;-38" dur=".45s" repeatCount="indefinite"/><line x1="0" y1="0" x2="0" y2="%.1f" stroke="%s" '
                     'stroke-width="%.1f" stroke-linecap="round"/><circle cx="0" cy="%.1f" r="%.1f" fill="%s"/></g></g>'
                     % (sh + P(2), P(18), c["shirt"], P(4.2), P(20.5), P(2.2), c["skin"]))
        front += "".join('<text x="%.1f" y="%.1f" font-family="sans-serif" font-size="%.1f" fill="#ffffff" opacity="0">%s'
                         '<animate attributeName="opacity" values="0;.9;0" dur="3s" begin="%.1fs" repeatCount="indefinite"/>'
                         '<animate attributeName="y" values="%.1f;%.1f" dur="3s" begin="%.1fs" repeatCount="indefinite"/></text>'
                         % (P(14 + k * 6), sh, P(9), n, k, sh, sh - P(26), k) for k, n in enumerate(("\u266a", "\u266b", "\u266a")))
        front += ('<path d="M%.1f %.1f h%.1f l-%.1f %.1f h-%.1f z" fill="#2b2733"/><path d="M%.1f %.1f h%.1f l-%.1f %.1f h-%.1f z" '
                  'fill="#a33a4a"/>' % (P(14), g - P(5), P(24), P(1.5), P(5), P(21), P(16), g - P(4.2), P(20), P(1), P(3.4), P(18)))
    if kind == "point":
        front_arm = front_arm.replace('class="tp-af"', 'class="tp-afp"')
        front_arm += ('<line class="tp-pt" x1="0" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>'
                      % (top, P(14), top - P(14), c["shirt"], P(4.2)))
    shadow = ('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#0b0b1d" opacity=".32"/>'
              % (-P(4) if walk else P(2), g + P(1), P(15), P(2.6)))
    body = (shadow + back_arm + behind + leg(True, c["pants"]) + leg(False, c["pants"]) + torso + front + neck + hairback + face + extra
            + front_arm)
    if kind == "kid":
        return '<g transform="translate(%d 0)"><g class="tp-kr"><g class="tp-hop">%s</g></g></g>' % (x, body)
    return '<g transform="translate(%d 0)"><g>%s</g></g>' % (x, body)


GROUP = [  # x, scale, colours, kind, hair, delay
    (330, 1.0, dict(skin="#c68d65", shirt="#00a98c", pants="#3d4a5c", hair="#2b2026"), "guide", "short", 0),
    (280, .96, dict(skin="#f0c9a5", shirt="#e8b14a", pants="#3a4f7a", hair="#6b4226"), "camera", "pony", .25),
    (235, .93, dict(skin="#8d5a3b", shirt="#e94560", pants="#2f3550", hair="#1d1719"), "point", "bun", .5),
    (190, 1.0, dict(skin="#e0b48f", shirt="#4a78c2", pants="#5b5048", hair="#2b2026", acc="#e07a2c"), "pack", "cap", .15),
    (140, .97, dict(skin="#a86e4a", shirt="#8e6bbf", pants="#2f3550", hair="#1d1719", acc="#f2c94c"), "", "short", .4),
    (94, .66, dict(skin="#f0c9a5", shirt="#f28c38", pants="#3a4f7a", hair="#a8642a"), "kid", "pony", .1),
    # the small boy (owner, 12 Dec 2026)
    (70, .58, dict(skin="#a86e4a", shirt="#3fa7d6", pants="#c9a35f", hair="#1d1719"), "kid", "short", .3),
    (34, .98, dict(skin="#c68d65", shirt="#5fb07a", pants="#4a4038", hair="#2b2026"), "", "short", .35),
]
# locals at work on the promenade (owner, 12 Dec 2026: "make them do their regular jobs"), facing the group (mirrored);
# each waves once, for 3 s, as the group's guide reaches them, and the travellers wave back (B211). Each place has its
# own cast, which fades in and out with the place (owner: "the same locals cannot be in every scene"; B212).
LOCAL_VB = {"local-balloons": "-34 -60 68 152", "local-juggler": "-34 -30 72 122", "local-busker": "-34 -26 76 118", "local-flowers": "-42 -26 80 118", "local-cart": "-56 -26 80 118"}
CASTS = (  # one per BAND place: (left, kind, scale, colours, hair) or ("scooter", body, shirt, skin, helmet)
    # no cleaning jobs (owner, 12 Dec 2026: "remove any lady mopping, such a mood disaster for tourists"; B213)
    (("13%", "local-balloons", .92, dict(skin="#f0c9a5", shirt="#4a78c2", pants="#4a3f55", hair="#b9b4b0"), "bun"),
     ("71%", "local-cart", .97, dict(skin="#e0b48f", shirt="#6f8f4e", pants="#3d4a5c", hair="#3a2a22"), "short"),
     ("scooter", "#3fa7d6", "#e8b14a", "#8d5a3b", "#e94560")),
    # street performers instead of a third and fourth balloon seller (owner, 12 Dec 2026; B217)
    (("13%", "local-juggler", .98, dict(skin="#c68d65", shirt="#e94560", pants="#3d4a5c", hair="#2b2026"), "short"),
     ("71%", "local-flowers", .93, dict(skin="#e0b48f", shirt="#c0504d", pants="#4a3f55", hair="#6b4226"), "pony"),
     ("scooter", "#e94560", "#f3efe6", "#f0c9a5", "#f2c94c")),
    (("13%", "local-cart", .95, dict(skin="#b07a55", shirt="#f3efe6", pants="#2f3550", hair="#3a2a22"), "short"),
     ("71%", "local-flowers", .97, dict(skin="#c68d65", shirt="#3fa7d6", pants="#f3efe6", hair="#2b2026"), "short")),
    (("13%", "local-cart", .95, dict(skin="#a86e4a", shirt="#f28c38", pants="#3d4a5c", hair="#1d1719"), "short"),
     ("71%", "local-flowers", .9, dict(skin="#8d5a3b", shirt="#8e6bbf", pants="#2f3550", hair="#1d1719"), "bun"),
     ("scooter", "#f2c94c", "#3fa7d6", "#a86e4a", "#2b2733")),
    (("13%", "local-cart", .98, dict(skin="#5e3a26", shirt="#e94560", pants="#2f3550", hair="#1d1719", acc="#2b2733"), "cap"),
     ("71%", "local-busker", .95, dict(skin="#f0c9a5", shirt="#5fb07a", pants="#3a4f7a", hair="#a8642a"), "pony")),
    (("13%", "local-balloons", .93, dict(skin="#e0b48f", shirt="#f2c94c", pants="#3a4f7a", hair="#6b4226"), "pony"),
     ("71%", "local-cart", .97, dict(skin="#8d5a3b", shirt="#00a98c", pants="#4a4038", hair="#1d1719"), "short"),
     ("scooter", "#7cc36a", "#e94560", "#f0c9a5", "#3fa7d6")),
)


def scooter_svg(body, shirt, skin, helmet):
    """A local on a scooter, facing left. It rides in from the right edge and stops at the stall on the right to buy
    something (owner, 12 Dec 2026: "he may crash into the tourists... he may stop at the first local buying flowers/
    food items"; B214); it never rides towards the group, and is already parked if the group is near the right."""
    wheel = ('<g transform="translate(%d 81)"><circle r="7" fill="#2b2733"/><circle r="2.4" fill="#cfd6e4"/>'
             '<line x1="-5" y1="0" x2="5" y2="0" stroke="#cfd6e4" stroke-width="1"><animateTransform attributeName="transform" '
             'type="rotate" values="0;-360" dur=".5s" repeatCount="indefinite"/></line></g>')
    return ('<svg viewBox="-40 0 80 92" focusable="false">' + wheel % -24 + wheel % 22 +
            '<path d="M6 80 Q8 61 26 63 Q35 66 32 80 Z" fill="{B}"/><path d="M-18 80 h28 v-4 h-28z" fill="#2f6f8f"/>'
            '<path d="M-20 80 L-27 53 L-21 51 L-13 78 Z" fill="{B}"/><line x1="-24" y1="53" x2="-23" y2="43" '
            'stroke="#4a4038" stroke-width="2"/><line x1="-27" y1="43" x2="-18" y2="43" stroke="#2b2733" stroke-width="2.2" '
            'stroke-linecap="round"/><circle cx="-25.5" cy="49" r="2.2" fill="#fff4b8"/><path d="M4 62 h22 q2 -5 -2 -6 h-18 z" '
            'fill="#2b2733"/>'
            '<g class="tp-gw"><line x1="9" y1="37" x2="15" y2="19" stroke="{S}" stroke-width="4" stroke-linecap="round"/>'
            '<circle cx="15.5" cy="16.5" r="2.3" fill="{K}"/></g>'
            '<line x1="14" y1="58" x2="-3" y2="59" stroke="#3a4f7a" stroke-width="6" stroke-linecap="round"/>'
            '<line x1="-3" y1="59" x2="-8" y2="75" stroke="#3a4f7a" stroke-width="5" stroke-linecap="round"/>'
            '<path d="M-12 78 q0 -4 5 -4 h3 v4 z" fill="#2b2733"/>'
            '<line x1="14" y1="57" x2="8" y2="38" stroke="{S}" stroke-width="11" stroke-linecap="round"/>'
            '<rect x="3.6" y="30" width="3.6" height="5" fill="{K}"/><circle cx="5" cy="27" r="6" fill="{K}"/>'
            '<path d="M-1.6 27.5 a6.6 6.6 0 0 1 13.2 0 z" fill="{H}"/>'
            '<line x1="7" y1="39" x2="-19" y2="43" stroke="{S}" stroke-width="4" stroke-linecap="round"/>'
            '<circle cx="-20" cy="43" r="2.2" fill="{K}"/></svg>').replace("{B}", body).replace(
                "{S}", shirt).replace("{K}", skin).replace("{H}", helmet)


def group_svg():
    return "".join(_person(x, sc, c, k, h, d) for x, sc, c, k, h, d in GROUP)


def locals_html():
    if len(CASTS) != len(BAND):
        die("CASTS needs one cast per BAND place")
    out = ""
    for n, cast in enumerate(CASTS):
        out += '<div class="tp-cast%s">' % (" on" if n == 0 else "")
        for e in cast:
            if e[0] == "scooter":
                out += '<div class="tp-local tp-scoot">%s</div>' % scooter_svg(*e[1:])
                continue
            left, k, sc, c, h = e
            vb = LOCAL_VB[k]
            out += ('<div class="tp-local%s" style="left:%s;width:%spx;height:%spx;margin-left:-%spx"><svg viewBox="%s" '
                    'focusable="false"><g transform="scale(-1 1)">%s</g></svg></div>'
                    % (" tp-pull" if k in ("local-flowers", "local-busker") else "", left, vb.split()[2], vb.split()[3],
                       int(vb.split()[2]) // 2, vb,
                       _person(0, sc, c, k, h, 0, walk=False)))
        out += "</div>"
    return out


def walkers():
    band = [("/images/tours/pano-%s.svg?v=%s" % (k, IMG_V["pano-" + k]), label,
             "/images/tours/pano-tall-%s.svg?v=%s" % (k, IMG_V["pano-tall-" + k])) for k, label in BAND]
    return ('<div class="tp-band" aria-hidden="true"><div class="tp-scn on" style="--s:url(%s);--t:url(%s)"></div>'
            '<div class="tp-scn"></div><div class="tp-path"></div>%s<span class="tp-place">%s</span></div>'
            '<div class="tp-walk" aria-hidden="true"><svg viewBox="0 -26 370 118" focusable="false">%s</svg></div>'
            '<script>(function(){try{var h=document.currentScript.parentNode,w=h.querySelector(".tp-walk"),'
            'v=w.querySelector("svg"),L=[].slice.call(h.querySelectorAll(".tp-scn")),c=h.querySelector(".tp-place"),C=h.querySelectorAll(".tp-cast"),'
            'S=%s,i=0;function ride(e){var s=e.querySelector(".tp-scoot");if(!s)return;var q=s.querySelector("svg"),'
            'r=v.getBoundingClientRect();if(r.right>innerWidth*.6){s.classList.add("parked");q.pauseAnimations();return}'
            's.classList.remove("parked");q.unpauseAnimations();setTimeout(function(){q.pauseAnimations()},3500)}'
            'if(matchMedia("(prefers-reduced-motion: reduce)").matches){[].forEach.call(h.querySelectorAll("svg"),function(s){s.pauseAnimations()});L[0].style.setProperty("--s","url(%s)");L[0].style.setProperty("--t","url(%s)");return}ride(C[0]);'
            'function go(){var a=L[0],b=L[1];b.style.setProperty("--s","url("+S[i][0]+")");b.style.setProperty("--t","url("+S[i][2]+")");b.classList.add("on");'
            'a.classList.remove("on");L.reverse();[].forEach.call(C,function(e,k){if(k==i)ride(e);e.classList.toggle("on",k==i)});c.classList.add("out");setTimeout(function(){c.textContent=S[i][1];'
            'c.classList.remove("out")},500);w.classList.add("stop");v.pauseAnimations();h.classList.add("react");'
            'setTimeout(function(){h.classList.remove("react");w.classList.remove("stop");v.unpauseAnimations()},2400)}'
            'setInterval(function(){if(document.hidden)return;i=(i+1)%%S.length;var m=new Image();m.onload=go;'
            'm.src=S[i][matchMedia("(min-width: 761px)").matches?2:0]},9000);var n=0;'
            'function hi(p){if(p.classList.contains("tp-pull")&&!w.classList.contains("run")){w.classList.add("run");setTimeout(function(){w.classList.remove("run")},3800)}p.classList.add("greet");n++;setTimeout(function(){w.classList.add("greet")},500);'
            'setTimeout(function(){p.classList.remove("greet")},3000);setTimeout(function(){if(!--n)w.classList.remove("greet")},3400)}'
            'setInterval(function(){if(document.hidden)return;var r=v.getBoundingClientRect();[].forEach.call(h.querySelectorAll(".tp-cast.on .tp-local"),function(p){'
            'var q=p.getBoundingClientRect(),x=q.left+q.width/2;'
            'if(!p.d&&r.right>x-50&&r.right<x+20){p.d=1;hi(p)}if(r.left>x+30||r.right<x-120)p.d=0})},150)}catch(e){}})();</script>'
            % (band[0][0], band[0][2], locals_html(), esc(band[0][1]), group_svg(), json.dumps(band),
               "/images/tours/pano-still-%s.svg?v=%s" % (BAND[0][0], IMG_V["pano-still-" + BAND[0][0]]),
               "/images/tours/pano-tall-still-%s.svg?v=%s" % (BAND[0][0], IMG_V["pano-tall-still-" + BAND[0][0]])))


def die(msg):
    print("w187: " + msg)
    sys.exit(1)


def esc(s):
    return html.escape(s, quote=True)


def card(key, name, path, like, guide):
    sent = ("Guided tours that visit places like %s." % like) if like else ("Guided multi-day tours in %s." % name)
    if key == "europe":
        sent = "Guided multi-day tours across several European countries."
    f = FACTS["cards"].get(key)
    if f is None or f.get("path") != path:
        die("tour_facts.json has no facts for %s (%s): run w188" % (key, path))
    if f["starts"] and not like:
        st = f["starts"]
        sent = "Tours often start in %s." % (st[0] if len(st) == 1 else ", ".join(st[:-1]) + " or " + st[-1])
    # a lone style tells a reader nothing ("City & Culture" on two Japan pages), so two or more, else none
    tags = "".join("<li>%s</li>" % esc(t) for t in f["styles"]) if len(f["styles"]) > 1 else ""
    sent_html = "<p>%s</p>" % esc(sent) + ('<ul class="tp-tags" aria-label="Popular travel styles">%s</ul>' % tags if tags else "")
    if key not in SCENES:
        die("no drawn scene for card " + key)
    return ('<div class="tp-card" data-ps-placement="tourspage-%s">%s<h3>%s</h3>%s<div class="tp-go">'
            '<a class="tp-btn" href="%s" target="_blank" rel="nofollow noopener sponsored">Compare tours &rarr;</a>'
            '</div></div>'
            % (key, pic(key), esc(name), sent_html, TR % (path, key)))


def nice_date(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return "%d %s %d" % (d, ("January February March April May June July August September October November "
                             "December").split()[m - 1], y)


def build_body():
    jump = "".join('<li><a href="#%s">%s</a></li>' % (k, esc(n)) for k, n, _ in GROUPS)
    secs = "".join('<section class="tp-sec" id="%s"><div class="tp-wrap"><h2>%s</h2><div class="tp-grid">%s</div></div></section>'
                   % (k, esc(n), "".join(card(*c) for c in cards)) for k, n, cards in GROUPS)
    sk, st, sp, sg = SOLO
    solo = ('<section class="tp-solo"><div class="tp-wrap"><div class="tp-card" data-ps-placement="tourspage-%s">'
            '<div><h3>%s</h3><p>Small-group tours for solo travellers, so you have company on the road.</p></div>'
            '<div class="tp-go"><a class="tp-btn" href="%s" target="_blank" rel="nofollow noopener sponsored">Compare solo tours &rarr;</a>'
            '</div></div></div></section>'
            % (sk, esc(st), TR % (sp, sk)))
    faq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in FAQ)
    return ('<main class="tp"><div class="tp-fly" aria-hidden="true"><i></i></div>'
            '<section class="tp-hero">' + walkers() + '<div class="tp-wrap"><div><p class="tp-kick">Guided tour packages</p>'
            '<h1>Rather book one trip than plan every train and hotel?</h1>'
            '<p class="tp-lead">Compare guided multi-day tours: a set route you book once, with a guide and much of the '
            'transport and stays arranged. Pick a place below to compare tours.</p>'
            '<ul class="tp-jump">%s</ul><p class="tp-note">The &ldquo;Compare tours&rdquo; buttons are partner links: '
            'PackSmart may earn a commission at no extra cost to you.</p></div><div class="tp-fan" aria-hidden="true">%s</div></div></section>'
            '<section class="tp-fit"><div class="tp-wrap">'
            '<div class="tp-box"><h2>A package suits you if</h2><ul><li>you would rather not book every train and hotel</li>'
            '<li>you like travelling with a group and a guide</li><li>it is your first time in that country</li></ul></div>'
                        '</div></section>%s%s'
            '<section class="tp-faq"><div class="tp-wrap"><h2>Good to know</h2>%s'
            '<p class="tp-disc">The &ldquo;Compare tours&rdquo; buttons are partner links: PackSmart may earn a commission at '
            'no extra cost to you. Prices, dates and what each tour includes are on the tour pages. Start cities and '
            'travel styles are from the partner\u2019s own destination pages, checked %s. '
            '<a href="/affiliate-disclosure">Affiliate disclosure</a></p></div></section>'
            '</main>\n' % (jump, "".join(pic(k, "tp-pc", False) for k in HERO_FAN), secs, solo, faq, nice_date(FACTS["checked"])))


def jsonld():
    import json
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.packsmartapp.com/"},
        {"@type": "ListItem", "position": 2, "name": "Guided tour packages", "item": URL}]}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    return "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(o, ensure_ascii=False) for o in (crumbs, faq))


def placement_script():
    src = open(os.path.join(ROOT, "tools", "w179_placement_script.py"), encoding="utf-8").read()
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "SCRIPT":
            return ast.literal_eval(node.value)
    die("w179's SCRIPT not found")


def main():
    for k, _, cards in GROUPS:
        for c in cards:
            href = c[4][0]
            if href.startswith("/blog/") and not os.path.exists(os.path.join(PUB, href[1:] + ".html")):
                die("guide link to a missing page: " + href)
    write_scenes()
    if not os.path.exists(FACTS_F):
        die("tools/tour_facts.json is missing: run w188")
    FACTS.update(json.load(open(FACTS_F, encoding="utf-8")))
    about = open(os.path.join(PUB, "about.html"), encoding="utf-8").read()
    i_hero, i_foot = about.find("<!-- HERO -->"), about.find('<footer class="footer">')
    if i_hero < 0 or i_foot < i_hero:
        die("about.html: the HERO comment or the footer was not found")
    head, tail = about[:i_hero], about[i_foot:]

    def swap(s, rx, new, what):
        s2, n = re.subn(rx, lambda m: new, s, count=1)
        if n != 1:
            die("about.html head: %s not found" % what)
        return s2
    head = swap(head, r"<title>[^<]*</title>", "<title>%s</title>" % html.escape(TITLE, quote=False), "title")
    head = swap(head, r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(DESC), "description")
    head = swap(head, r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % URL, "canonical")
    head = swap(head, r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % URL, "og:url")
    head = swap(head, r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % esc(TITLE), "og:title")
    head = swap(head, r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % esc(DESC), "og:description")
    head = swap(head, r'<meta name="twitter:title" content="[^"]*">', '<meta name="twitter:title" content="%s">' % esc(TITLE), "twitter:title")
    head = swap(head, r'<meta name="twitter:description" content="[^"]*">', '<meta name="twitter:description" content="%s">' % esc(DESC), "twitter:description")
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\s*', "", head, flags=re.S)
    if head.count("</head>") != 1 or tail.count("</body>") != 1:
        die("about.html: </head> or </body> not found once")
    head = head.replace("</head>", FONTS + CSS + jsonld() + "</head>", 1)
    tail = tail.replace("</body>", placement_script().rstrip() + "\n</body>", 1)
    page = head + build_body() + tail
    if page.count('id="nav"') != 1 or page.count('<footer class="footer">') != 1:
        die("tours.html: menu or footer not found exactly once")
    old = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
    if old != page:
        open(OUT, "w", encoding="utf-8").write(page)
        print("w187: wrote public/tours.html (%d bytes)" % len(page))
    else:
        print("w187: public/tours.html already up to date")
    sm = os.path.join(PUB, "sitemap.xml")
    s = open(sm, encoding="utf-8").read()
    if "<loc>%s</loc>" % URL not in s:
        entry = "  <url>\n    <loc>%s</loc>\n    <lastmod>2026-12-12</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.7</priority>\n  </url>\n" % URL
        if s.count("</urlset>") != 1:
            die("sitemap.xml: </urlset> not found once")
        open(sm, "w", encoding="utf-8").write(s.replace("</urlset>", entry + "</urlset>", 1))
        print("w187: added /tours to sitemap.xml")


if __name__ == "__main__":
    main()
