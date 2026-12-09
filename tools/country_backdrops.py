"""Wide-screen backdrops for the country guides (9 Dec 2026, owner: "each country should have a look and
personality of its own, just like Japan").

Used by tools/w172_country_look.py. On screens 1200px and wider, the space beside the white text panel shows
the country's own world, the way the Japan guides show washi paper and sakura branches:

  * Portugal: a whitewashed lime wall, a column of hand-painted blue azulejo tiles down each side, and a
    string of paper sardines (the June Santo Antonio festival in Lisbon) across the top of each side.

backdrop(code) returns (css, html) for a country, or None if it has none yet (it then keeps w172's plain
pattern). Everything is drawn here as SVG: no photos, nothing to download. Phones never see it.
The side pieces only show where the margin is wide enough (1200-1499px and from 1640px; between, the
1320px panel leaves too little room). Motion stops for readers who ask for reduced motion.
"""
import math

W = "<svg xmlns='http://www.w3.org/2000/svg'"


def _uri(svg):
    return "url(\"data:image/svg+xml," + svg.replace("#", "%23").replace('"', "'") + "\")"


# ---------- Portugal ----------
PT_BLUE, PT_BLUE2, PT_PALE, PT_OCHRE, PT_GLAZE = "#1f4e9c", "#3f6fb8", "#9fb9e0", "#d99a2b", "#fbf8f0"


def _pt_tile():
    """One 120px hand-painted azulejo: a flower in the middle, quarter rosettes in the corners that join into
    rosettes where four tiles meet, half diamonds on the edges that join into diamonds."""
    b, b2, pale, o, g = PT_BLUE, PT_BLUE2, PT_PALE, PT_OCHRE, PT_GLAZE
    petals = "".join(
        "<ellipse cx='60' cy='38' rx='9' ry='17' fill='%s' transform='rotate(%d 60 60)'/>" % (b, a) for a in (0, 90, 180, 270))
    leaves = "".join(
        "<path d='M60 60 Q71 49 80 40 Q69 51 60 60Z' fill='%s' transform='rotate(%d 60 60)'/>" % (b2, a) for a in (0, 90, 180, 270))
    corners = "".join(
        "<circle cx='%d' cy='%d' r='26' fill='%s'/><circle cx='%d' cy='%d' r='17' fill='%s'/>"
        "<circle cx='%d' cy='%d' r='9' fill='%s'/>" % (x, y, b, x, y, g, x, y, o) for x, y in ((0, 0), (120, 0), (0, 120), (120, 120)))
    edges = ("<path d='M48 0 L60 13 L72 0Z M48 120 L60 107 L72 120Z M0 48 L13 60 L0 72Z M120 48 L107 60 L120 72Z' fill='%s'/>" % pale)
    ring = "<circle cx='60' cy='60' r='33' fill='none' stroke='%s' stroke-width='2' stroke-dasharray='3 5'/>" % b2
    return (W + " width='120' height='120' viewBox='0 0 120 120'>"
            "<rect width='120' height='120' fill='%s'/>" % g + corners + edges + ring + leaves + petals
            + "<circle cx='60' cy='60' r='8' fill='%s'/><circle cx='60' cy='60' r='3.5' fill='%s'/>" % (o, g)
            + "<rect x='.5' y='.5' width='119' height='119' fill='none' stroke='#d9d2c2'/></svg>")


def _pt_wall():
    """Whitewashed lime: a soft blotchy wash and a fine grain, both very faint."""
    return (W + " width='400' height='400'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.012' numOctaves='3' seed='4'/>"
            "<feColorMatrix values='0 0 0 0 .55  0 0 0 0 .48  0 0 0 0 .36  0 0 0 .9 -.32'/></filter>"
            "<filter id='b'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' seed='9'/>"
            "<feColorMatrix values='0 0 0 0 .4  0 0 0 0 .36  0 0 0 0 .3  0 0 0 .16 0'/></filter>"
            "<rect width='400' height='400' filter='url(#a)' opacity='.5'/><rect width='400' height='400' filter='url(#b)'/></svg>")


def _sardine(x, y, col, stripe, ang, i):
    """A paper sardine hanging from the string at (x, y) by a short thread."""
    t = 14 + (i % 3) * 5            # thread length
    fy = y + t
    body = ("<path d='M-24 0 Q-8 -11 14 -5 Q20 -3 24 0 Q20 3 14 5 Q-8 11 -24 0Z' fill='%s' stroke='#1f2937' stroke-width='1.6'/>"
            "<path d='M-24 0 L-34 -9 L-31 0 L-34 9Z' fill='%s' stroke='#1f2937' stroke-width='1.6' stroke-linejoin='round'/>"
            "<path d='M-14 -6 Q-11 0 -14 6 M-6 -7 Q-3 0 -6 7 M2 -7 Q5 0 2 7' fill='none' stroke='%s' stroke-width='2.2' stroke-linecap='round'/>"
            "<path d='M12 -5 Q9 0 12 5' fill='none' stroke='#1f2937' stroke-width='1.3'/>"
            "<circle cx='17' cy='-1.5' r='2.2' fill='#fff' stroke='#1f2937' stroke-width='1.2'/><circle cx='17.5' cy='-1.5' r='.9' fill='#1f2937'/>"
            % (col, col, stripe))
    return ("<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>"
            "<path d='M%.1f %.1f V%.1f' stroke='#6b6255' stroke-width='1.2'/>"
            "<g transform='translate(%.1f %.1f) rotate(%d)'>%s</g></g>"
            % (x, y, i * 1.3, x, y, fy - 2, x, fy + 7, ang, body))


def _pt_garland(flip=False):
    """A string of paper sardines and little paper flags, drooping across the margin (viewBox 320 x 150)."""
    p0, p1, p2 = (0, 10), (170, 92), (320, 18)
    if flip:
        p0, p2 = (320 - p2[0], p2[1]), (320 - p0[0], p0[1])
        p1 = (320 - p1[0], p1[1])

    def at(t):
        return tuple((1 - t) ** 2 * a + 2 * (1 - t) * t * b + t * t * c for a, b, c in zip(p0, p1, p2))

    cols = [("#e6493a", "#ffd54a"), ("#1f4e9c", "#9fc4ff"), ("#f2b705", "#e6493a"), ("#2f9e7a", "#ffe9a8"), ("#e46fa4", "#1f4e9c")]
    flags = ["#ffd54a", "#e6493a", "#9fc4ff", "#2f9e7a"]
    out = ["<path d='M%d %d Q%d %d %d %d' fill='none' stroke='#6b6255' stroke-width='1.6'/>" % (p0 + p1 + p2)]
    for j, t in enumerate((0.21, 0.41, 0.61, 0.81)):          # flags between the fish
        x, y = at(t)
        out.append("<path d='M%.1f %.1f l-7 0 l7 14 l7 -14z' fill='%s' stroke='#1f2937' stroke-width='1.1' stroke-linejoin='round'/>"
                   % (x, y, flags[j % 4]))
    for i, t in enumerate((0.11, 0.31, 0.51, 0.71, 0.91)):
        x, y = at(t)
        col, stripe = cols[i]
        out.append(_sardine(x, y, col, stripe, (-8, 6, -4, 8, -6)[i] * (-1 if flip else 1), i))
    return "".join(out)


def _portugal():
    tile = _uri(_pt_tile())
    css = (
        # wall
        "@media (min-width:1200px){.ps-c-pt{background-color:#f6f1e6!important;background-image:%s!important;"
        "background-size:400px 400px!important;background-attachment:fixed}}" % _uri(_pt_wall())
        # the backdrop layer and its pieces
        + ".ps-cbg{display:none}"
        "@media (min-width:1200px) and (max-width:1499px),(min-width:1640px){"
        ".ps-cbg{display:block;position:fixed;inset:0;pointer-events:none;z-index:-1;overflow:hidden;"
        "--pw:900px;--m:calc((100vw - var(--pw)) / 2);--cw:clamp(0px,calc(var(--m) - 70px),132px)}"
        ".ps-cbg-col{position:absolute;top:360px;opacity:.78;bottom:-40px;width:var(--cw);"
        "background:%s;background-size:var(--cw) var(--cw);background-position:center top;"
        "box-shadow:0 0 0 3px #fbf8f0,0 0 0 6px %s,0 6px 24px rgba(31,78,156,.14);"
        "-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 120px);mask-image:linear-gradient(180deg,transparent 0,#000 120px)}"
        ".ps-cbg-col.l{left:calc(var(--m) / 2 - var(--cw) / 2)}.ps-cbg-col.r{right:calc(var(--m) / 2 - var(--cw) / 2)}"
        ".ps-cbg-g{position:absolute;top:196px;width:min(320px,calc(var(--m) - 24px));height:auto}"
        ".ps-cbg-g.l{left:8px}.ps-cbg-g.r{right:8px}"
        ".ps-sw{animation:psSway 7s ease-in-out infinite}"
        "@keyframes psSway{0%%,100%%{transform:rotate(-4deg)}50%%{transform:rotate(4deg)}}"
        "}"
        "@media (min-width:1640px){.ps-cbg{--pw:1320px}}"
        "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}}"
        % (tile, PT_BLUE))
    svg = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    html = ('<div class="ps-cbg" aria-hidden="true"><div class="ps-cbg-col l"></div><div class="ps-cbg-col r"></div>'
            + svg % ("l", _pt_garland()) + svg % ("r", _pt_garland(True)) + '</div>')
    return css, html


BACKDROPS = {"pt": _portugal}


def backdrop(code):
    f = BACKDROPS.get(code)
    return f() if f else None
