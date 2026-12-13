"""
Drawn icons for the "What do you need first?" tiles (9 Dec 2026, owner: "these icons look dated"), in the same hand as
the tours card (tools/tours_card.py) and the Pocket Guides (w93): a 64x64 drawing, dark outline, soft flat fills.

swap(html) turns each tile's phone emoji (<span class="em">&#...;</span> inside a .psn-tile) into the matching drawing,
keyed by the emoji, and leaves any emoji it has no drawing for. Idempotent: a drawn tile has no emoji left to swap.
Used by w172 on the country guides.
"""
import re

S = 'stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'


def _svg(body):
    return '<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true" focusable="false">' + body + '</svg>'


ICONS = {
    # passport (visa and entry)
    "128706": _svg('<rect x="15" y="8" width="34" height="48" rx="5" fill="#3f6fb8" %s/>'
                   '<circle cx="32" cy="27" r="9" fill="#f2c94c" %s/><path d="M23 27h18M32 18c-4 5-4 13 0 18M32 18c4 5 4 13 0 18" fill="none" %s/>'
                   '<path d="M24 45h16" fill="none" %s/>' % (S, S, S, S)),
    # sun (best time)
    "9728": _svg('<circle cx="32" cy="32" r="11" fill="#f2c94c" %s/>' % S
                 + "".join('<path d="M%.1f %.1fL%.1f %.1f" fill="none" %s/>' % (32 + 17 * c, 32 + 17 * s, 32 + 25 * c, 32 + 25 * s, S)
                           for c, s in ((1, 0), (.707, .707), (0, 1), (-.707, .707), (-1, 0), (-.707, -.707), (0, -1), (.707, -.707)))),
    # blossom (best time, spring)
    "127800": _svg("".join('<circle cx="%.1f" cy="%.1f" r="9" fill="#f7b6c8" %s/>' % (32 + 11 * c, 32 + 11 * s, S)
                           for c, s in ((0, -1), (.95, -.31), (.59, .81), (-.59, .81), (-.95, -.31)))
                   + '<circle cx="32" cy="32" r="6" fill="#f2c94c" %s/>' % S),
    # suitcase (what to pack)
    "129523": _svg('<path d="M24 18v-5a3 3 0 0 1 3-3h10a3 3 0 0 1 3 3v5" fill="none" %s/>'
                   '<rect x="10" y="18" width="44" height="34" rx="6" fill="#e9a77a" %s/>'
                   '<path d="M22 18v34M42 18v34" fill="none" %s/><circle cx="20" cy="56" r="2.5" fill="#1f2937"/><circle cx="44" cy="56" r="2.5" fill="#1f2937"/>' % (S, S, S)),
    # city (city tips)
    "127961": _svg('<rect x="8" y="26" width="16" height="28" fill="#9fc0e0" %s/><rect x="24" y="12" width="18" height="42" fill="#7ad3b8" %s/>'
                   '<rect x="42" y="22" width="14" height="32" fill="#f7e1b5" %s/>'
                   '<path d="M30 20h6M30 28h6M30 36h6M13 33h6M13 41h6M47 30h4M47 38h4" fill="none" %s/><path d="M4 54h56" fill="none" %s/>' % (S, S, S, S, S)),
    # train (getting around)
    "128646": _svg('<rect x="14" y="8" width="36" height="40" rx="9" fill="#7ad3b8" %s/>'
                   '<rect x="20" y="15" width="24" height="13" rx="2" fill="#fff" %s/>'
                   '<circle cx="23" cy="38" r="3" fill="#f2c94c" %s/><circle cx="41" cy="38" r="3" fill="#f2c94c" %s/>'
                   '<path d="M20 48l-6 9M44 48l6 9M17 54h30" fill="none" %s/>' % (S, S, S, S, S)),
    # coins (budget)
    "128176": _svg('<ellipse cx="26" cy="46" rx="16" ry="6" fill="#f2c94c" %s/><path d="M10 38v8M42 38v8" fill="none" %s/>'
                   '<ellipse cx="26" cy="38" rx="16" ry="6" fill="#f7d878" %s/>'
                   '<circle cx="44" cy="22" r="13" fill="#f2c94c" %s/><path d="M44 15v14M40 18h6a3 3 0 0 1 0 6h-4a3 3 0 0 0 0 6" fill="none" %s/>' % (S, S, S, S, S)),
    # car (rent a car)
    "128663": _svg('<path d="M8 40v-6l6-12a4 4 0 0 1 4-2h28a4 4 0 0 1 4 2l6 12v6a4 4 0 0 1-4 4H12a4 4 0 0 1-4-4z" fill="#e94560" %s/>'
                   '<path d="M17 32l4-8h22l4 8z" fill="#fff" %s/>'
                   '<circle cx="20" cy="45" r="6" fill="#374151" %s/><circle cx="44" cy="45" r="6" fill="#374151" %s/>' % (S, S, S, S)),
}

# Balanced tile rows (9 Dec 2026, owner: "Crowds" alone on a row). The grid fits
# k columns of 138px (gap 10px) from 148k-10px of width. For each tile count we
# pick a column count that leaves no lone tile, and only ever fewer columns than
# would fit, so a tile never gets narrower than 138px.
_PLAN = {5: [(5, 5), (3, 3)], 6: [(6, 6), (3, 3)], 7: [(7, 7), (4, 4)],
         8: [(8, 8), (4, 4)], 9: [(9, 9), (5, 5), (3, 3)]}


def _balance():
    out = ".psn-now{container-type:inline-size}"
    for n, steps in _PLAN.items():
        has = ".psn-tiles:has(>.psn-tile:nth-child(%d):last-child)" % n
        for fit, cols in reversed(steps):      # smallest first, wider ones override
            out += "@container (min-width:%dpx){%s{grid-template-columns:repeat(%d,1fr)}}" % (148 * fit - 10, has, cols)
    return out


BALANCE = _balance()


CSS = ('<style id="ps-tile-icons">.psn-tile .em.ps-ic{display:block;width:44px;height:44px;font-size:0;line-height:0;margin-bottom:6px}'
       '@media (max-width:600px){.psn-tile .em.ps-ic{width:38px;height:38px}}' + BALANCE + '</style>\n')

_STYLE = re.compile(r'<style id="ps-tile-icons">.*?</style>', re.S)
_EM = re.compile(r'(<a class="psn-tile"[^>]*>)<span class="em">&#(\d+);(?:&#65039;)?</span>')


def swap(html):
    """Return (html, number of tiles drawn). Adds the CSS once."""
    n = 0

    def rep(m):
        nonlocal n
        icon = ICONS.get(m.group(2))
        if not icon:
            return m.group(0)
        n += 1
        return m.group(1) + '<span class="em ps-ic" aria-hidden="true">' + icon + '</span>'
    html = _EM.sub(rep, html)
    html = _STYLE.sub(CSS.rstrip('\n'), html)
    if 'class="em ps-ic"' in html and 'id="ps-tile-icons"' not in html:
        assert html.count("</head>") == 1
        html = html.replace("</head>", CSS + "</head>")
    return html, n


# More drawings for the Japan pages' tiles (9 Dec 2026, owner: "yes do Japan too"). The Japan articles use about 150
# different emoji on their tiles, so each emoji maps to one of these drawn categories (EMOJI below); one not listed gets
# the map pin, so a page never mixes drawings and emoji.
def _rays(cx, cy, r1, r2):
    return "".join('<path d="M%.1f %.1fL%.1f %.1f" fill="none" %s/>' % (cx + r1 * c, cy + r1 * s, cx + r2 * c, cy + r2 * s, S)
                   for c, s in ((1, 0), (.707, .707), (0, 1), (-.707, .707), (-1, 0), (-.707, -.707), (0, -1), (.707, -.707)))


DRAW = {
    "passport": ICONS["128706"], "sun": ICONS["9728"], "blossom": ICONS["127800"], "suitcase": ICONS["129523"],
    "city": ICONS["127961"], "train": ICONS["128646"], "money": ICONS["128176"], "car": ICONS["128663"],
    "bolt": _svg('<circle cx="32" cy="32" r="24" fill="#fff3c4" %s/><path d="M35 12L21 35h11l-3 17 14-23H32z" fill="#f2c94c" %s/>' % (S, S)),
    "bus": _svg('<rect x="10" y="12" width="44" height="36" rx="6" fill="#7ad3b8" %s/><path d="M10 30h44" fill="none" %s/>'
                '<rect x="16" y="18" width="14" height="8" fill="#fff" %s/><rect x="34" y="18" width="14" height="8" fill="#fff" %s/>'
                '<circle cx="20" cy="50" r="4" fill="#374151" %s/><circle cx="44" cy="50" r="4" fill="#374151" %s/>' % (S, S, S, S, S, S)),
    "bullet": _svg('<path d="M6 44V30c0-8 10-14 26-14h10c10 0 16 8 16 16v12z" fill="#f4f6fa" %s/>'
                   '<path d="M40 22h6c5 0 9 4 9 9H40z" fill="#3f6fb8" %s/><path d="M6 38h52" fill="none" stroke="#3f6fb8" stroke-width="4"/>'
                   '<rect x="14" y="24" width="8" height="6" rx="1" fill="#3f6fb8"/><rect x="26" y="24" width="8" height="6" rx="1" fill="#3f6fb8"/>'
                   '<path d="M4 52h56" fill="none" %s/>' % (S, S, S)),
    "snow": _svg('<circle cx="32" cy="32" r="24" fill="#e6f0fb" %s/>' % S
                 + "".join('<path d="M%.1f %.1fL%.1f %.1f" fill="none" %s/>' % (32 - 16 * c, 32 - 16 * s, 32 + 16 * c, 32 + 16 * s, S) for c, s in ((1, 0), (.5, .866), (-.5, .866)))
                 + '<circle cx="32" cy="32" r="3" fill="#3f6fb8"/>'),
    "torii": _svg('<path d="M6 14q26 6 52 0v6q-26 5 -52 0z" fill="#e94560" %s/><path d="M12 28h40" fill="none" %s/>'
                  '<path d="M17 18v38M47 18v38" fill="none" stroke="#1f2937" stroke-width="7" stroke-linecap="round"/>'
                  '<path d="M17 18v38M47 18v38" fill="none" stroke="#e94560" stroke-width="3.6" stroke-linecap="round"/>' % (S, S)),
    "castle": _svg('<path d="M14 56V40h36v16z" fill="#f4f6fa" %s/><path d="M10 40l8-8h28l8 8z" fill="#5f6f8e" %s/>'
                   '<path d="M20 32V24h24v8z" fill="#f4f6fa" %s/><path d="M16 24l6-8h20l6 8z" fill="#5f6f8e" %s/>'
                   '<path d="M26 56V46h12v10" fill="#e9a77a" %s/><path d="M28 16l4-6 4 6" fill="#f2c94c" %s/>' % (S, S, S, S, S, S)),
    "lantern": _svg('<path d="M32 6v6M24 12h16M24 52h16M32 52v6" fill="none" %s/>'
                    '<ellipse cx="32" cy="32" rx="16" ry="20" fill="#e94560" %s/><path d="M18 26h28M18 38h28" fill="none" %s/>' % (S, S, S)),
    "ticket": _svg('<path d="M8 20h48v8a4 4 0 0 0 0 8v8H8v-8a4 4 0 0 0 0-8z" fill="#f2c94c" %s/>'
                   '<path d="M40 20v24" fill="none" stroke="#1f2937" stroke-width="3" stroke-dasharray="3 4"/><path d="M16 30h16M16 36h10" fill="none" %s/>' % (S, S)),
    "card": _svg('<rect x="8" y="16" width="48" height="32" rx="5" fill="#7ad3b8" %s/><path d="M8 26h48" fill="none" stroke="#1f2937" stroke-width="5"/>'
                 '<path d="M16 38h14" fill="none" %s/>' % (S, S)),
    "plane": _svg('<path d="M30 8c3 0 4 3 4 6v12l20 12v5l-20-6v12l6 5v4l-10-3-10 3v-4l6-5V37l-20 6v-5l20-12V14c0-3 1-6 4-6z" fill="#9fc0e0" %s/>' % S),
    "clock": _svg('<circle cx="32" cy="32" r="23" fill="#fff" %s/><path d="M32 18v14l10 6" fill="none" %s/><circle cx="32" cy="32" r="2.5" fill="#1f2937"/>' % (S, S)),
    "calendar": _svg('<rect x="10" y="14" width="44" height="40" rx="5" fill="#fff" %s/><path d="M10 26h44" fill="none" stroke="#1f2937" stroke-width="3"/>'
                     '<path d="M10 14h44v12H10z" fill="#e94560" %s/><path d="M22 8v10M42 8v10" fill="none" %s/>'
                     '<path d="M20 36h6M30 36h6M40 36h4M20 45h6M30 45h6" fill="none" %s/>' % (S, S, S, S)),
    "onsen": _svg('<path d="M8 40c0 10 11 16 24 16s24-6 24-16z" fill="#7ad3b8" %s/>'
                  '<path d="M22 32c-4-6 4-8 0-14M32 32c-4-6 4-8 0-14M42 32c-4-6 4-8 0-14" fill="none" %s/>' % (S, S)),
    "map": _svg('<path d="M8 16l14-6 20 6 14-6v38l-14 6-20-6-14 6z" fill="#f7e1b5" %s/><path d="M22 10v38M42 16v38" fill="none" %s/>'
                '<path d="M28 36l6-6 4 4 6-8" fill="none" stroke="#e94560" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>' % (S, S)),
    "help": _svg('<circle cx="32" cy="32" r="22" fill="#fff" %s/><circle cx="32" cy="32" r="22" fill="none" stroke="#e94560" stroke-width="9" stroke-dasharray="11.5 11.5"/>'
                 '<circle cx="32" cy="32" r="22" fill="none" %s/><circle cx="32" cy="32" r="10" fill="#fff" %s/>' % (S, S, S)),
    "exit": _svg('<rect x="8" y="12" width="48" height="40" rx="5" fill="#7ad3b8" %s/><path d="M30 20v24h-12V20z" fill="#fff" %s/>'
                 '<path d="M36 32h12M43 26l6 6-6 6" fill="none" %s/>' % (S, S, S)),
    "phone": _svg('<rect x="18" y="6" width="28" height="52" rx="6" fill="#9fc0e0" %s/><rect x="22" y="13" width="20" height="32" rx="2" fill="#fff" %s/>'
                  '<circle cx="32" cy="51" r="2.5" fill="#1f2937"/>' % (S, S)),
    "walk": _svg('<path d="M14 42c0-12 4-26 14-26 8 0 9 8 7 14-2 7-1 9 4 11 6 2 9 4 9 8 0 4-3 5-8 5H20c-4 0-6-4-6-12z" fill="#e9a77a" %s/>'
                 '<path d="M14 48h34" fill="none" %s/>' % (S, S)),
    "night": _svg('<path d="M40 10a22 22 0 1 0 14 34 18 18 0 0 1-14-34z" fill="#f2c94c" %s/>'
                  '<path d="M48 14l2 4 4 2-4 2-2 4-2-4-4-2 4-2z" fill="#fff3c4" %s/>' % (S, S)),
    "ropeway": _svg('<path d="M4 12l56 10" fill="none" %s/><path d="M30 17v9" fill="none" %s/>'
                    '<rect x="16" y="26" width="30" height="26" rx="5" fill="#e94560" %s/><rect x="21" y="31" width="20" height="9" rx="1" fill="#fff" %s/>' % (S, S, S, S)),
    "warning": _svg('<path d="M32 8l26 46H6z" fill="#f2c94c" %s/><path d="M32 24v14" fill="none" %s/><circle cx="32" cy="45" r="2.6" fill="#1f2937"/>' % (S, S)),
    "camera": _svg('<rect x="8" y="18" width="48" height="34" rx="6" fill="#9fc0e0" %s/><path d="M22 18l4-7h12l4 7" fill="#9fc0e0" %s/>'
                   '<circle cx="32" cy="35" r="10" fill="#fff" %s/>' % (S, S, S)),
    "check": _svg('<circle cx="32" cy="32" r="23" fill="#7ad3b8" %s/><path d="M21 33l8 8 15-17" fill="none" stroke="#1f2937" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' % S),
    "tree": _svg('<path d="M32 40v16" fill="none" %s/><circle cx="32" cy="26" r="17" fill="#7ad3b8" %s/>'
                 '<circle cx="24" cy="24" r="2.5" fill="#f7b6c8"/><circle cx="38" cy="20" r="2.5" fill="#f7b6c8"/><circle cx="36" cy="32" r="2.5" fill="#f7b6c8"/>' % (S, S)),
    "mountain": _svg('<path d="M4 54l20-34 10 14 6-8 20 28z" fill="#9fc0e0" %s/><path d="M18 30l6-10 6 9-4 3-3-3-3 3z" fill="#fff" %s/>' % (S, S)),
    "food": _svg('<path d="M8 30h48c0 14-10 22-24 22S8 44 8 30z" fill="#e94560" %s/><path d="M14 30c4-6 8-6 12 0 4-6 8-6 12 0 4-6 8-6 12 0" fill="#f7e1b5" %s/>'
                 '<path d="M38 8L28 30M48 10L36 30" fill="none" %s/>' % (S, S, S)),
    "drink": _svg('<path d="M18 14h28l-4 40H22z" fill="#f7e1b5" %s/><path d="M20 26h24" fill="none" %s/><path d="M14 14h36" fill="none" %s/>' % (S, S, S)),
    "boat": _svg('<path d="M6 38h52l-8 14H14z" fill="#3f6fb8" %s/><path d="M18 38V24h22l8 14" fill="#fff" %s/><path d="M24 30h6M34 30h6" fill="none" %s/>'
                 '<path d="M4 58q7-4 14 0t14 0 14 0 14 0" fill="none" stroke="#3f6fb8" stroke-width="3" stroke-linecap="round"/>' % (S, S, S)),
    "animal": _svg('<ellipse cx="32" cy="42" rx="13" ry="11" fill="#e9a77a" %s/>' % S
                   + "".join('<ellipse cx="%d" cy="%d" rx="5" ry="6.5" fill="#e9a77a" %s/>' % (x, y, S) for x, y in ((16, 26), (26, 16), (38, 16), (48, 26)))),
    "umbrella": _svg('<path d="M6 32a26 22 0 0 1 52 0z" fill="#9fc0e0" %s/><path d="M32 32v18a5 5 0 0 1-10 0" fill="none" %s/><path d="M32 6v4" fill="none" %s/>' % (S, S, S)),
    "house": _svg('<path d="M10 30L32 12l22 18" fill="#e94560" %s/><path d="M14 28v26h36V28" fill="#f7e1b5" %s/><path d="M27 54V40h10v14" fill="#9fc0e0" %s/>' % (S, S, S)),
    "coat": _svg('<path d="M22 8h20l10 8 4 38H8l4-38z" fill="#9fc0e0" %s/><path d="M32 12v42M22 8l10 10 10-10" fill="none" %s/>' % (S, S)),
    "fun": _svg('<path d="M32 6l7 15 16 2-12 11 3 16-14-8-14 8 3-16L9 23l16-2z" fill="#f2c94c" %s/>' % S),
    "manners": _svg('<path d="M8 14h48v28H30l-12 10v-10H8z" fill="#fff" %s/><path d="M18 24h28M18 32h18" fill="none" %s/>' % (S, S)),
    "landmark": _svg('<path d="M8 22L32 8l24 14z" fill="#e9a77a" %s/><path d="M12 22h40M10 54h44M12 48h40" fill="none" %s/>'
                     '<path d="M18 26v20M28 26v20M36 26v20M46 26v20" fill="none" %s/>' % (S, S, S)),
    "list": _svg('<rect x="12" y="8" width="40" height="48" rx="5" fill="#fff" %s/><path d="M24 22h20M24 32h20M24 42h14" fill="none" %s/>'
                 '<path d="M17 22h1M17 32h1M17 42h1" fill="none" stroke="#1f2937" stroke-width="4" stroke-linecap="round"/>' % (S, S)),
    "crane": _svg('<path d="M26 37L44 7l-2 31z" fill="#fbd3df" %s/><path d="M12 41l20-11 18 11-18 8z" fill="#f7b6c8" %s/>'
                  '<path d="M20 39L7 21l-5 4 4-5 3 0 15 17" fill="#f7b6c8" %s/><path d="M46 40l14-15-3 16z" fill="#f7b6c8" %s/>' % (S, S, S, S)),
    "dove": _svg('<path d="M8 36c8 0 14-4 18-10 4-6 10-10 18-10l8-4-2 8c2 10-4 20-16 24-6 2-14 2-20 0z" fill="#e6f0fb" %s/>'
                 '<path d="M24 30c4 4 10 6 18 4" fill="none" %s/><path d="M48 14l6 2" fill="none" %s/><circle cx="44" cy="17" r="1.6" fill="#1f2937"/>'
                 '<path d="M30 42c-2 6-6 10-12 12" fill="none" stroke="#7ad3b8" stroke-width="3" stroke-linecap="round"/>' % (S, S, S)),
    "shopping": _svg('<path d="M12 22h40l-3 32H15z" fill="#e94560" %s/><path d="M24 26v-8a8 8 0 0 1 16 0v8" fill="none" %s/>' % (S, S)),
    "question": _svg('<circle cx="32" cy="32" r="23" fill="#fff3c4" %s/><path d="M25 25a7 7 0 1 1 10 6c-2 1-3 3-3 5v2" fill="none" %s/><circle cx="32" cy="45" r="2.6" fill="#1f2937"/>' % (S, S)),
    # for About and Contact (13 Dec 2026, B265, owner: "icons are dated")
    "shield": _svg('<path d="M32 6l22 8v16c0 14-10 24-22 28C20 54 10 44 10 30V14z" fill="#7ad3b8" %s/>'
                   '<path d="M23 32l7 7 12-14" fill="none" stroke="#1f2937" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>' % S),
    "mail": _svg('<rect x="8" y="14" width="48" height="36" rx="5" fill="#fff" %s/><path d="M10 17l22 17 22-17" fill="none" %s/>'
                 '<circle cx="50" cy="16" r="7" fill="#e94560" %s/>' % (S, S, S)),
    "bug": _svg('<ellipse cx="32" cy="38" rx="14" ry="17" fill="#e94560" %s/><circle cx="32" cy="18" r="8" fill="#374151" %s/>'
                '<path d="M32 22v33M18 32H8M18 42H8M46 32h10M46 42h10M27 12l-4-6M37 12l4-6" fill="none" %s/>'
                '<circle cx="25" cy="33" r="2.6" fill="#1f2937"/><circle cx="39" cy="44" r="2.6" fill="#1f2937"/>' % (S, S, S)),
    "bulb": _svg('<path d="M32 6a17 17 0 0 0-10 31c2 2 3 4 3 7h14c0-3 1-5 3-7A17 17 0 0 0 32 6z" fill="#f2c94c" %s/>'
                 '<path d="M25 50h14M27 56h10" fill="none" %s/><path d="M28 30l4 4 4-4" fill="none" %s/>' % (S, S, S)),
    "wifi": _svg('<circle cx="32" cy="32" r="24" fill="#e6f0fb" %s/><path d="M18 30a20 20 0 0 1 28 0M23 36a12 12 0 0 1 18 0" fill="none" %s/>'
                 '<circle cx="32" cy="43" r="3.4" fill="#1f2937"/>' % (S, S)),
    "pin": _svg('<path d="M32 58S12 36 12 24a20 20 0 0 1 40 0c0 12-20 34-20 34z" fill="#e94560" %s/><circle cx="32" cy="24" r="7" fill="#fff" %s/>' % (S, S)),
}

_GROUPS = {
    "bolt": "9889", "suitcase": "129523 128188", "bus": "128652 128650 128653",
    "train": "128646 128647 128643 128651 128649 128642 128669 128648 128670", "bullet": "128645 128644",
    "snow": "10052 9731 127784 127935 129482 127777", "torii": "9961", "castle": "127983 127984 9962", "lantern": "127982 127862",
    "ticket": "127915 127891", "card": "128179 128180", "plane": "9992 128747 128759", "clock": "128339 128338 128336 9200 128337 128340",
    "calendar": "128197 128198", "onsen": "9832 128704 129462 128273", "map": "129517 128506 128205 128269 127758",
    "help": "129309 8505 127973 128332 128167", "question": "10067", "exit": "128682", "phone": "128242 128241 128246 128187",
    "walk": "128694 129406 128095 129510", "night": "127769 127747 10024 128367 11088", "ropeway": "128673 128672",
    "warning": "9888 128679 128683 9878", "camera": "128247", "check": "9989 10004", "tree": "127807 127795 127966",
    "mountain": "127956 128507 127755 127748 127957", "food": "127836 127834 129424 129530 127859 127857 127869",
    "drink": "127863 127861 129347", "boat": "9973 9972 128674 128675 128741 127774", "animal": "129420 128018 128059 128051 128011 129409", "crane": "128038", "dove": "128330",
    "umbrella": "9748 127958", "house": "127968 128716 127976", "coat": "129509 128088 128085", "manners": "128591 128588 128118 128101",
    "fun": "127885 127876 127926 127906 129351 129521", "shopping": "128717", "landmark": "127963 127979 129704 128508", "list": "128221 129534 128202 128196 128203",
    "money": "128176 128181 128182 128183 128184 128161", "sun": "9728 128225", "blossom": "127800 127801", "city": "127961",
    "passport": "128706", "car": "128663 128661 128664",
}
EMOJI = {code: name for name, codes in _GROUPS.items() for code in codes.split()}

_ANY = re.compile(r'(<a class="psn-tile"[^>]*>)<span class="em">(?:&#(\d+);|(✅))(?:&#65039;)?</span>')


def swap_all(html):
    """Like swap(), for every tile: an emoji without a drawing of its own gets the map pin. Returns (html, n, unmapped codes)."""
    n, missing = 0, []

    def rep(m):
        nonlocal n
        code = m.group(2) or "9989"
        name = EMOJI.get(code)
        if not name:
            missing.append(code)
            name = "pin"
        n += 1
        return m.group(1) + '<span class="em ps-ic" aria-hidden="true">' + DRAW[name] + '</span>'
    html = _ANY.sub(rep, html)
    html = _STYLE.sub(CSS.rstrip('\n'), html)
    if 'class="em ps-ic"' in html and 'id="ps-tile-icons"' not in html:
        assert html.count("</head>") == 1
        html = html.replace("</head>", CSS + "</head>")
    return html, n, missing
