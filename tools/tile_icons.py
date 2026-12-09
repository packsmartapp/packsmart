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

CSS = ('<style id="ps-tile-icons">.psn-tile .em.ps-ic{display:block;width:44px;height:44px;font-size:0;line-height:0;margin-bottom:6px}'
       '@media (max-width:600px){.psn-tile .em.ps-ic{width:38px;height:38px}}</style>\n')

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
    if 'class="em ps-ic"' in html and 'id="ps-tile-icons"' not in html:
        assert html.count("</head>") == 1
        html = html.replace("</head>", CSS + "</head>")
    return html, n
