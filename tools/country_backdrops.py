"""Wide-screen backdrops for the country guides (9 Dec 2026, owner: "each country should have a look and
personality of its own, just like Japan").

Used by tools/w172_country_look.py. On screens 1024px and wider (iPads in landscape; owner, 9 Dec 2026), the space beside the white text panel shows
the country's own world, the way the Japan guides show washi paper and sakura branches:

  * Portugal: a whitewashed lime wall, a column of hand-painted blue azulejo tiles down each side, and a
    string of paper sardines (the June Santo Antonio festival in Lisbon) across the top of each side, swaying,
    and lilac jacaranda flowers drifting down (Lisbon's squares in late spring).
  * Spain: warm ochre plaster, a Seville orange branch (fruit and white azahar blossom) down each side, a
    tiled skirting (zocalo) at the foot of each margin like an Andalusian courtyard, and blossoms drifting down.

backdrop(code) returns (css, html) for a country, or None if it has none yet (it then keeps w172's plain
pattern; since 9 Dec 2026 every country has one:
  * Italy: terracotta plaster, washing pegged on a line across the top of each side (swaying), a Tuscan grapevine
    trailing down each side, vine leaves drifting down.
  * France: pale Paris limestone in courses, a string of cafe festoon lights across the top, a Paris street lamp
    standing on a wrought-iron balcony rail at the foot of each side, golden plane-tree leaves drifting down). Everything is drawn here as SVG: no photos, nothing to download. Phones do not see the backdrop; phone(code)
gives them the same drawings inside the page instead (see the end of this file).
The side pieces show from 1024px and scale to the margin beside the panel (852px, 1272px from 1500px),
so a 1512px laptop sees them too (owner, 9 Dec 2026: only the flat wall showed there). Motion stops for readers who ask for reduced motion.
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


def _pt_jacaranda(rot=0):
    """A jacaranda flower: a lilac trumpet with a pale throat (viewBox -12 -12 24 24)."""
    return ("<g transform='rotate(%d)'><path d='M-2 -9 Q0 -11 2 -9 L4 2 Q8 4 9 8 Q4 10 0 8 Q-4 10 -9 8 Q-8 4 -4 2Z' "
            "fill='#9b7fd4' stroke='#6f55ad' stroke-width='.9' stroke-linejoin='round'/>"
            "<path d='M-3 5 Q0 3 3 5' fill='none' stroke='#efe6ff' stroke-width='1.6' stroke-linecap='round'/>"
            "<path d='M0 -9 V-3' stroke='#7f66bf' stroke-width='.8'/></g>" % rot)


def _pt_falling(n=12):
    """Jacaranda flowers drifting down the margins (Lisbon's squares turn lilac in late spring)."""
    import random
    rnd = random.Random(21)
    out = []
    for i in range(n):
        side = "l" if i % 2 == 0 else "r"
        out.append('<i class="ps-fb %s" style="--x:%d;animation-duration:%ds;animation-delay:-%ds">'
                   '<svg viewBox="-12 -12 24 24">%s</svg></i>'
                   % (side, rnd.randint(8, 88), rnd.randint(16, 28), rnd.randint(0, 28), _pt_jacaranda(rnd.randint(-60, 60))))
    return "".join(out)


def _portugal():
    tile = _uri(_pt_tile())
    css = (
        # wall
        "@media (min-width:1024px){.ps-c-pt{background-color:#f6f1e6!important;background-image:%s!important;"
        "background-size:400px 400px!important;background-attachment:fixed}}" % _uri(_pt_wall())
        # the backdrop layer and its pieces
        + ".ps-cbg{display:none}"
        "@media (min-width:1024px){"
        ".ps-cbg{display:block;position:fixed;inset:0;pointer-events:none;z-index:-1;overflow:hidden;"
        "--pw:852px;--m:calc((100vw - var(--pw)) / 2);--cw:clamp(48px,calc(var(--m) - 44px),132px)}"
        # softer since 9 Dec 2026 (owner: "the Portugal background is too strong"): half the strength, tiles half the size
        ".ps-cbg-col{position:absolute;top:360px;opacity:.4;bottom:-40px;width:var(--cw);"
        "background:%s;background-size:calc(var(--cw) / 2) calc(var(--cw) / 2);background-position:center top;"
        "box-shadow:0 0 0 3px #fbf8f0,0 0 0 4px %s;"
        "-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 120px);mask-image:linear-gradient(180deg,transparent 0,#000 120px)}"
        ".ps-cbg-col.l{left:calc(var(--m) / 2 - var(--cw) / 2)}.ps-cbg-col.r{right:calc(var(--m) / 2 - var(--cw) / 2)}"
        ".ps-cbg-g{position:absolute;top:196px;width:min(320px,calc(var(--m) - 12px));height:auto}"
        ".ps-cbg-g.l{left:8px}.ps-cbg-g.r{right:8px}"
        ".ps-sw{animation:psSway 4.5s ease-in-out infinite}"
        "@keyframes psSway{0%%,100%%{transform:rotate(-9deg)}50%%{transform:rotate(9deg)}}"
        ".ps-fb{position:absolute;top:-30px;width:24px;height:24px;animation:psFall linear infinite}"
        ".ps-fb svg{width:100%%;height:100%%;display:block}"
        ".ps-fb.l{left:calc(var(--m) * var(--x) / 100)}.ps-fb.r{right:calc(var(--m) * var(--x) / 100)}"
        "@keyframes psFall{0%%{transform:translate(0,0) rotate(0)}50%%{transform:translate(26px,52vh) rotate(160deg)}"
        "100%%{transform:translate(-10px,104vh) rotate(330deg)}}"
        "}"
        "@media (min-width:1500px){.ps-cbg{--pw:1272px}}"
        "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}"
        % (tile, PT_BLUE))
    svg = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    html = ('<div class="ps-cbg" aria-hidden="true"><div class="ps-cbg-col l"></div><div class="ps-cbg-col r"></div>'
            + svg % ("l", _pt_garland()) + svg % ("r", _pt_garland(True)) + _pt_falling() + '</div>')
    return css, html


# ---------- Spain ----------
def _es_wall():
    """Warm ochre lime plaster: a soft uneven wash and a fine grain."""
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.01' numOctaves='3' seed='7'/>"
            "<feColorMatrix values='0 0 0 0 .78  0 0 0 0 .55  0 0 0 0 .25  0 0 0 .9 -.3'/></filter>"
            "<filter id='b'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' seed='3'/>"
            "<feColorMatrix values='0 0 0 0 .5  0 0 0 0 .38  0 0 0 0 .22  0 0 0 .14 0'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.45'/><rect width='420' height='420' filter='url(#b)'/></svg>")


def _es_tile():
    """A 64px Seville courtyard tile (cuerda seca style): a cobalt eight-point star with a saffron heart,
    green corners that join into lozenges, on cream glaze."""
    star = "M32 8 L37 22 L50 14 L42 27 L56 32 L42 37 L50 50 L37 42 L32 56 L27 42 L14 50 L22 37 L8 32 L22 27 L14 14 L27 22Z"
    return (W + " width='64' height='64' viewBox='0 0 64 64'><rect width='64' height='64' fill='#fbf1dc'/>"
            "<path d='M0 0 H14 L0 14Z M64 0 H50 L64 14Z M0 64 H14 L0 50Z M64 64 H50 L64 50Z' fill='#3d8a5a'/>"
            "<path d='M32 0 L38 4 L32 8 L26 4Z M32 64 L38 60 L32 56 L26 60Z M0 32 L4 26 L8 32 L4 38Z M64 32 L60 26 L56 32 L60 38Z' fill='#c0392b'/>"
            "<path d='%s' fill='#1f4e9c' stroke='#173a75' stroke-width='1.4' stroke-linejoin='round'/>" % star
            + "<circle cx='32' cy='32' r='9' fill='#e8a317' stroke='#173a75' stroke-width='1.4'/><circle cx='32' cy='32' r='3.4' fill='#fbf1dc'/>"
            "<rect x='.5' y='.5' width='63' height='63' fill='none' stroke='#d9c7a2'/></svg>")


def _es_blossom(x, y, r, rot=0):
    pet = "".join("<ellipse cx='0' cy='%.1f' rx='%.1f' ry='%.1f' fill='#fffdf6' stroke='#d8cfb8' stroke-width='.8' transform='rotate(%d)'/>"
                  % (-r * .62, r * .42, r * .62, a) for a in range(0, 360, 72))
    return ("<g transform='translate(%.1f %.1f) rotate(%d)'>%s<circle r='%.1f' fill='#f2c14e'/>"
            "<circle r='%.1f' fill='#e09a1a'/></g>" % (x, y, rot, pet, r * .3, r * .13))


def _es_leaf(x, y, ang, L):
    return ("<path d='M0 0 Q%.1f %.1f %.1f 0 Q%.1f %.1f 0 0Z' fill='#2f6b3a' transform='translate(%.1f %.1f) rotate(%d)'/>"
            "<path d='M2 0 H%.1f' stroke='#5d9a5f' stroke-width='1' transform='translate(%.1f %.1f) rotate(%d)'/>"
            % (L * .5, -L * .32, L, L * .5, L * .32, x, y, ang, L * .85, x, y, ang))


def _es_orange(x, y, r):
    return ("<g transform='translate(%.1f %.1f)'><path d='M0 %.1f V%.1f' stroke='#5b4a2a' stroke-width='1.6'/>"
            "<circle r='%.1f' fill='#f08a1c' stroke='#c4620e' stroke-width='1.4'/>"
            "<circle cx='%.1f' cy='%.1f' r='%.1f' fill='#ffc36b' opacity='.75'/>"
            "<path d='M-3 %.1f L0 %.1f L3 %.1f' fill='none' stroke='#3f7a3f' stroke-width='1.6' stroke-linecap='round'/></g>"
            % (x, y, -r - 9, -r, r, -r * .35, -r * .35, r * .32, -r + 1, -r - 3, -r + 1))


def _es_branch():
    """A Seville orange branch reaching in from the edge and hanging down (viewBox 300 x 720)."""
    import random
    rnd = random.Random(11)
    main = [(0, 20), (90, 60), (150, 170), (175, 330), (160, 520), (120, 700)]
    out = ["<path d='M0 20 C90 40 150 120 160 230 C172 360 182 470 150 600 C140 650 128 690 120 710' fill='none' stroke='#6b5232' stroke-width='9' stroke-linecap='round'/>",
           "<path d='M150 170 C200 190 240 230 262 290' fill='none' stroke='#6b5232' stroke-width='5' stroke-linecap='round'/>",
           "<path d='M172 420 C210 440 236 480 244 530' fill='none' stroke='#6b5232' stroke-width='4.5' stroke-linecap='round'/>",
           "<path d='M110 90 C120 130 108 160 92 190' fill='none' stroke='#6b5232' stroke-width='4' stroke-linecap='round'/>"]
    leaves, fruit, flowers = [], [], []
    pts = [(40, 30), (80, 52), (118, 82), (146, 128), (158, 190), (165, 250), (172, 320), (176, 390), (172, 460), (163, 540),
           (150, 610), (132, 680), (190, 196), (225, 228), (250, 270), (205, 448), (232, 496), (114, 128), (100, 170)]
    for i, (x, y) in enumerate(pts):
        for side in (-1, 1):
            leaves.append(_es_leaf(x, y, rnd.randint(30, 80) * side + (90 if side > 0 else 90), rnd.randint(34, 48)))
    for x, y, r in ((186, 260, 17), (140, 300, 15), (262, 318, 16), (198, 486, 17), (244, 556, 15), (136, 560, 16),
                    (92, 214, 14), (166, 660, 15)):
        fruit.append(_es_orange(x, y, r))
    for x, y in ((60, 64), (130, 108), (226, 248), (186, 360), (150, 470), (214, 520), (112, 640)):
        flowers.append(_es_blossom(x, y, 9, rnd.randint(0, 70)))
    return "".join(out + leaves + fruit + flowers)


def _es_falling(n=12):
    """Orange blossoms drifting down in the margins, like the petals on the Japan pages."""
    import random
    rnd = random.Random(5)
    out = []
    for i in range(n):
        side = "l" if i % 2 == 0 else "r"
        pos = rnd.randint(8, 88)
        out.append('<i class="ps-fb %s" style="--x:%d;animation-duration:%ds;animation-delay:-%ds">'
                   '<svg viewBox="-12 -12 24 24">%s</svg></i>'
                   % (side, pos, rnd.randint(16, 28), rnd.randint(0, 28), _es_blossom(0, 0, 9, rnd.randint(0, 70))))
    return "".join(out)


def _spain():
    css = (
        "@media (min-width:1024px){.ps-c-es{background-color:#f3e2c1!important;background-image:%s!important;"
        "background-size:420px 420px!important;background-attachment:fixed}}" % _uri(_es_wall())
        + ".ps-cbg{display:none}"
        "@media (min-width:1024px){"
        ".ps-cbg{display:block;position:fixed;inset:0;pointer-events:none;z-index:-1;overflow:hidden;"
        "--pw:852px;--m:calc((100vw - var(--pw)) / 2)}"
        ".ps-cbg-br{position:absolute;top:150px;width:min(300px,calc(var(--m) - 10px));height:auto;max-height:calc(100vh - 260px)}"
        ".ps-cbg-br.l{left:0}.ps-cbg-br.r{right:0;transform:scaleX(-1)}"
        ".ps-cbg-z{position:absolute;bottom:0;height:96px;width:calc(var(--m) - 28px);background:%s;background-size:48px 48px;"
        "border-top:6px solid #b3262e;box-shadow:0 -3px 0 #fbf1dc,0 -9px 0 #1f4e9c;opacity:.85}"
        ".ps-cbg-z.l{left:0}.ps-cbg-z.r{right:0}"
        ".ps-fb{position:absolute;top:-30px;width:18px;height:18px;animation:psFall linear infinite}"
        ".ps-fb svg{width:100%%;height:100%%;display:block}"
        ".ps-fb.l{left:calc(var(--m) * var(--x) / 100)}.ps-fb.r{right:calc(var(--m) * var(--x) / 100)}"
        "@keyframes psFall{0%%{transform:translate(0,0) rotate(0)}50%%{transform:translate(26px,52vh) rotate(160deg)}"
        "100%%{transform:translate(-10px,104vh) rotate(330deg)}}"
        "}"
        "@media (min-width:1500px){.ps-cbg{--pw:1272px}}"
        "@media (prefers-reduced-motion:reduce){.ps-fb{display:none!important}}"
        % _uri(_es_tile()))
    svg = '<svg class="ps-cbg-br %s" viewBox="0 0 300 720" width="300" height="720" preserveAspectRatio="xMinYMin meet">%s</svg>'
    br = _es_branch()
    html = ('<div class="ps-cbg" aria-hidden="true">' + svg % ("l", br) + svg % ("r", br)
            + '<div class="ps-cbg-z l"></div><div class="ps-cbg-z r"></div>' + _es_falling() + '</div>')
    return css, html


BACKDROPS = {"pt": _portugal, "es": _spain}


def backdrop(code):
    f = BACKDROPS.get(code)
    return f() if f else None

# ---------- phones and narrow screens (owner, 9 Dec 2026: "the fish and orange elements look really nice... not
# sure how you are adjusting on phone"). Below 1024px there are no margins, so the same drawings move into the page:
# a garland or branch in the band under the title, and a small one between the sections. No falling flowers there.

def _pt_string(w, h, sag, ts, flags=True):
    """A string of paper sardines across a w x h box, sagging to y=sag in the middle; fish at the fractions ts."""
    p0, p1, p2 = (0, 8), (w / 2, sag), (w, 8)

    def at(t):
        return tuple((1 - t) ** 2 * a + 2 * (1 - t) * t * b + t * t * c for a, b, c in zip(p0, p1, p2))

    cols = [("#e6493a", "#ffd54a"), ("#1f4e9c", "#9fc4ff"), ("#f2b705", "#e6493a"), ("#2f9e7a", "#ffe9a8"), ("#e46fa4", "#1f4e9c")]
    fl = ["#ffd54a", "#e6493a", "#9fc4ff", "#2f9e7a"]
    out = ["<path d='M%.1f %.1f Q%.1f %.1f %.1f %.1f' fill='none' stroke='#6b6255' stroke-width='1.6'/>" % (p0 + p1 + p2)]
    if flags:
        for j in range(len(ts) - 1):
            x, y = at((ts[j] + ts[j + 1]) / 2)
            out.append("<path d='M%.1f %.1f l-7 0 l7 14 l7 -14z' fill='%s' stroke='#1f2937' stroke-width='1.1' stroke-linejoin='round'/>"
                       % (x, y, fl[j % 4]))
    for i, t in enumerate(ts):
        x, y = at(t)
        col, stripe = cols[i % 5]
        out.append(_sardine(x, y, col, stripe, (-8, 6, -4, 8, -6, 5, -7)[i % 7], i))
    return out


def _pt_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 96' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % "".join(_pt_string(560, 96, 46, (0.07, 0.22, 0.37, 0.52, 0.67, 0.82, 0.95))))
    div = _uri(W + " viewBox='0 0 240 70'>" + "".join(_pt_string(240, 70, 30, (0.2, 0.5, 0.8), flags=False)) + "</svg>")
    css = (".ps-cph-g{display:none}"
           "@media (max-width:1023px){"
           ".ps-cph-g{display:block;width:100%;height:auto;max-height:110px;margin:-2px 0 -26px}"
           ".ps-c-pt .content>h2{margin-top:84px!important}"
           ".ps-c-pt .content>h2::after{content:'';position:absolute;left:50%;top:-74px;width:170px;height:50px;margin-left:-85px;"
           "background:" + div + " center/contain no-repeat;pointer-events:none}"
           ".ps-c-pt .content>h2:first-of-type{margin-top:2rem!important}.ps-c-pt .content>h2:first-of-type::after{display:none}}"
           "@media (max-width:1023px) and (prefers-reduced-motion:reduce){.ps-cph-g .ps-sw{animation:none!important}}"
           "@media (max-width:1023px){.ps-cph-g .ps-sw{animation:psSwayP 4.5s ease-in-out infinite}"
           "@keyframes psSwayP{0%,100%{transform:rotate(-9deg)}50%{transform:rotate(9deg)}}}")
    return css, band


def _es_sprig(w=220):
    """A short Seville orange twig reaching in from the right edge: leaves, three oranges, two blossoms (220 x 130)."""
    import random
    rnd = random.Random(3)
    out = ["<path d='M220 18 C170 24 120 44 70 70 C50 80 34 96 26 112' fill='none' stroke='#6b5232' stroke-width='6' stroke-linecap='round'/>",
           "<path d='M150 32 C140 54 138 74 142 96' fill='none' stroke='#6b5232' stroke-width='3.5' stroke-linecap='round'/>"]
    for x, y in ((206, 20), (184, 24), (160, 30), (134, 42), (108, 54), (84, 64), (60, 80), (40, 96), (146, 60), (142, 84)):
        for side in (-1, 1):
            out.append(_es_leaf(x, y, rnd.randint(30, 80) * side + 90, rnd.randint(26, 36)))
    for x, y, r in ((116, 84, 14), (156, 112, 13), (54, 112, 12)):
        out.append(_es_orange(x, y, r))
    for x, y in ((182, 50), (88, 40)):
        out.append(_es_blossom(x, y, 8, rnd.randint(0, 70)))
    return "".join(out)


def _es_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 220 130' preserveAspectRatio='xMaxYMin meet'><g class='ps-cph-sw'>%s</g></svg>"
            % _es_sprig())
    div = _uri(W + " viewBox='0 0 220 130'>" + _es_sprig() + "</svg>")
    tile = _uri(_es_tile())
    css = (".ps-cph-g{display:none}"
           "@media (max-width:1023px){"
           ".ps-c-es .ps-cband{position:relative;overflow:hidden}"
           ".ps-cph-g{display:block;position:absolute;top:14px;right:-6px;width:150px;height:auto;pointer-events:none}"
           ".ps-cph-sw{transform-origin:220px 18px;animation:psSwayE 6s ease-in-out infinite}"
           "@keyframes psSwayE{0%,100%{transform:rotate(-2deg)}50%{transform:rotate(3deg)}}"
           ".ps-c-es .ps-cband-bc,.ps-c-es .ps-cband-name{padding-right:118px}"
           # the band strip as the Seville tile skirting
           ".ps-c-es .ps-cband-strip{height:26px;background-image:" + tile + ";background-size:26px 26px;border-bottom:3px solid #b3262e}"
           ".ps-c-es .content>h2{margin-top:80px!important}"
           ".ps-c-es .content>h2::after{content:'';position:absolute;left:50%;top:-70px;width:120px;height:62px;margin-left:-60px;"
           "background:" + div + " center/contain no-repeat;transform:scaleX(-1);pointer-events:none}"
           ".ps-c-es .content>h2:first-of-type{margin-top:2rem!important}.ps-c-es .content>h2:first-of-type::after{display:none}}"
           "@media (prefers-reduced-motion:reduce){.ps-cph-sw{animation:none!important}}")
    return css, band


PHONES = {"pt": _pt_phone, "es": _es_phone}


def phone(code):
    """(css, band_html) for the band and section dividers below 1024px, or None."""
    f = PHONES.get(code)
    return f() if f else None


# ---------- shared helpers for Italy and France ----------
def _curve(w, sag, y0=8):
    p0, p1, p2 = (0, y0), (w / 2, sag), (w, y0)

    def at(t):
        return tuple((1 - t) ** 2 * a + 2 * (1 - t) * t * b + t * t * c for a, b, c in zip(p0, p1, p2))
    return "<path d='M%.1f %.1f Q%.1f %.1f %.1f %.1f' fill='none' stroke='#6b6255' stroke-width='1.6'/>" % (p0 + p1 + p2), at


def _wall(seed, rgb, a=.45):
    r, g, b = rgb
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.011' numOctaves='3' seed='%d'/>"
            "<feColorMatrix values='0 0 0 0 %.2f  0 0 0 0 %.2f  0 0 0 0 %.2f  0 0 0 .9 -.3'/></filter>"
            "<filter id='b'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' seed='%d'/>"
            "<feColorMatrix values='0 0 0 0 .45  0 0 0 0 .38  0 0 0 0 .3  0 0 0 .14 0'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='%.2f'/><rect width='420' height='420' filter='url(#b)'/></svg>"
            % (seed, r, g, b, seed + 2, a))


def _frame_css(code, wall_bg, wall_uri):
    return ("@media (min-width:1024px){.ps-c-%s{background-color:%s!important;background-image:%s!important;"
            "background-size:420px 420px!important;background-attachment:fixed}}" % (code, wall_bg, wall_uri)
            + ".ps-cbg{display:none}"
            "@media (min-width:1024px){"
            ".ps-cbg{display:block;position:fixed;inset:0;pointer-events:none;z-index:-1;overflow:hidden;"
            "--pw:852px;--m:calc((100vw - var(--pw)) / 2)}"
            ".ps-cbg-g{position:absolute;top:150px;width:min(320px,calc(var(--m) - 12px));height:auto}"
            ".ps-cbg-g.l{left:8px}.ps-cbg-g.r{right:8px}"
            ".ps-fb{position:absolute;top:-30px;width:22px;height:22px;animation:psFall linear infinite}"
            ".ps-fb svg{width:100%;height:100%;display:block}"
            ".ps-fb.l{left:calc(var(--m) * var(--x) / 100)}.ps-fb.r{right:calc(var(--m) * var(--x) / 100)}"
            "@keyframes psFall{0%{transform:translate(0,0) rotate(0)}50%{transform:translate(26px,52vh) rotate(160deg)}"
            "100%{transform:translate(-10px,104vh) rotate(330deg)}}"
            "}"
            "@media (min-width:1500px){.ps-cbg{--pw:1272px}}")


def _falling(draw, seed, n=10):
    import random
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        out.append('<i class="ps-fb %s" style="--x:%d;animation-duration:%ds;animation-delay:-%ds">'
                   '<svg viewBox="-12 -12 24 24">%s</svg></i>'
                   % ("l" if i % 2 == 0 else "r", rnd.randint(8, 88), rnd.randint(18, 30), rnd.randint(0, 30), draw(rnd.randint(-70, 70))))
    return "".join(out)


def _phone_css(code, band_h, div_uri, div_w, div_h, sway):
    return (".ps-cph-g{display:none}"
            "@media (max-width:1023px){"
            ".ps-cph-g{display:block;width:100%;height:auto;max-height:" + str(band_h) + "px;margin:-2px 0 -22px}"
            ".ps-c-" + code + " .content>h2{margin-top:84px!important}"
            ".ps-c-" + code + " .content>h2::after{content:'';position:absolute;left:50%;top:-" + str(div_h + 22) + "px;width:" + str(div_w)
            + "px;height:" + str(div_h) + "px;margin-left:-" + str(div_w // 2) + "px;background:" + div_uri + " center/contain no-repeat;pointer-events:none}"
            ".ps-c-" + code + " .content>h2:first-of-type{margin-top:2rem!important}.ps-c-" + code + " .content>h2:first-of-type::after{display:none}"
            + sway + "}"
            "@media (prefers-reduced-motion:reduce){.ps-cph-g *{animation:none!important}}")


# ---------- Italy: washing strung across an alley, a Tuscan vine, terracotta plaster ----------
def _it_garment(x, y, i, sway=True):
    """A piece of washing pegged to the line at (x, y)."""
    k = i % 6
    ink = "stroke='#3a2f28' stroke-width='1.4' stroke-linejoin='round'"
    if k == 0:    # white shirt
        g = ("<path d='M-15 0 L-6 0 Q0 5 6 0 L15 0 L22 8 L16 13 L13 10 L13 32 L-13 32 L-13 10 L-16 13 L-22 8Z' fill='#fffdf8' %s/>"
             "<path d='M0 4 V30' stroke='#d9d2c4' stroke-width='1'/>" % ink)
    elif k == 1:  # striped towel
        g = ("<rect x='-12' y='0' width='24' height='34' fill='#fffaf0' %s/>"
             "<path d='M-12 8 H12 M-12 12 H12 M-12 22 H12 M-12 26 H12' stroke='#b4533a' stroke-width='2.2'/>" % ink)
    elif k == 2:  # yellow sock
        g = "<path d='M-4 0 H5 V18 Q5 25 -2 25 H-10 Q-14 25 -14 21 Q-14 17 -10 17 H-4Z' fill='#e8b730' %s/>" % ink
    elif k == 3:  # blue shirt
        g = ("<path d='M-14 0 L-6 0 Q0 5 6 0 L14 0 L20 9 L15 12 L12 9 L12 30 L-12 30 L-12 9 L-15 12 L-20 9Z' fill='#4a78b8' %s/>"
             "<path d='M-6 0 L0 8 L6 0' fill='none' stroke='#2b4f85' stroke-width='1.2'/>" % ink)
    elif k == 4:  # olive dress
        g = "<path d='M-7 0 H7 L9 10 L17 34 H-17 L-9 10Z' fill='#6f8f4a' %s/><path d='M-9 10 H9' stroke='#4e6a32' stroke-width='1.4'/>" % ink
    else:         # terracotta trousers
        g = "<path d='M-11 0 H11 L13 34 H4 L0 12 L-4 34 H-13Z' fill='#c96a4a' %s/>" % ink
    pegs = "<rect x='-8' y='-3' width='3' height='7' rx='1' fill='#a7805a'/><rect x='5' y='-3' width='3' height='7' rx='1' fill='#a7805a'/>"
    body = "<g transform='translate(%.1f %.1f)'>%s%s</g>" % (x, y, g, pegs)
    if not sway:
        return body
    return ("<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * 1.1, body))


def _it_line(w, sag, ts, sway=True, y0=8):
    path, at = _curve(w, sag, y0)
    out = [path]
    for i, t in enumerate(ts):
        x, y = at(t)
        out.append(_it_garment(x, y, i, sway))
    return "".join(out)


def _it_vine_leaf(x, y, rot, s=1.0):
    return ("<path d='M0 0 C-6 -4 -14 -2 -16 -10 C-10 -10 -8 -16 -10 -22 C-4 -18 0 -22 0 -28 C0 -22 4 -18 10 -22 "
            "C8 -16 10 -10 16 -10 C14 -2 6 -4 0 0Z' fill='#5f7f3f' stroke='#45612c' stroke-width='1' "
            "transform='translate(%.1f %.1f) rotate(%d) scale(%.2f)'/>"
            "<path d='M0 0 V-22 M0 -8 L-10 -14 M0 -8 L10 -14' stroke='#86a65f' stroke-width='1' fill='none' "
            "transform='translate(%.1f %.1f) rotate(%d) scale(%.2f)'/>" % (x, y, rot, s, x, y, rot, s))


def _it_grapes(x, y):
    out = ["<path d='M%.1f %.1f q2 -8 8 -10' fill='none' stroke='#6b5232' stroke-width='1.6'/>" % (x, y)]
    for row, n in enumerate((4, 3, 3, 2, 1)):
        for j in range(n):
            cx = x + (j - (n - 1) / 2) * 7.2
            cy = y + 4 + row * 6.4
            out.append("<circle cx='%.1f' cy='%.1f' r='4.1' fill='#6b3a6e' stroke='#4b2550' stroke-width='.9'/>"
                       "<circle cx='%.1f' cy='%.1f' r='1.2' fill='#c9a3cf'/>" % (cx, cy, cx - 1.3, cy - 1.4))
    return "".join(out)


def _it_vine():
    """A grapevine reaching in from the edge and trailing down (viewBox 300 x 720)."""
    import random
    rnd = random.Random(17)
    out = ["<path d='M0 30 C80 40 140 110 150 220 C160 330 128 420 150 520 C164 590 140 650 118 712' fill='none' stroke='#6b5232' stroke-width='7' stroke-linecap='round'/>",
           "<path d='M150 220 C200 230 236 270 250 330' fill='none' stroke='#6b5232' stroke-width='4' stroke-linecap='round'/>",
           "<path d='M146 470 C196 480 226 520 234 570' fill='none' stroke='#6b5232' stroke-width='3.5' stroke-linecap='round'/>",
           # tendrils
           "<path d='M100 70 q12 -14 2 -24 q-8 -6 -2 -14 M200 236 q14 -6 8 -20 q-4 -8 4 -12 M140 400 q-16 4 -14 -10 q2 -8 -6 -12' "
           "fill='none' stroke='#86a65f' stroke-width='1.4'/>"]
    for x, y in ((40, 34), (92, 52), (130, 112), (150, 180), (154, 260), (146, 330), (136, 400), (146, 470), (154, 540),
                 (142, 610), (126, 680), (196, 236), (232, 280), (246, 326), (192, 480), (222, 520)):
        out.append(_it_vine_leaf(x, y, rnd.choice((-1, 1)) * rnd.randint(40, 120), rnd.uniform(1.0, 1.35)))
    for x, y in ((176, 260), (124, 360), (226, 350), (180, 500), (130, 590), (214, 584)):
        out.append(_it_grapes(x, y))
    return "".join(out)


def _italy():
    css = (_frame_css("it", "#f1dccb", _uri(_wall(12, (.80, .48, .34))))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:300px;width:min(280px,calc(var(--m) - 10px));height:auto;max-height:calc(100vh - 320px)}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-sw{animation:psSwayI 5s ease-in-out infinite}"
           "@keyframes psSwayI{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 300 720" width="300" height="720" preserveAspectRatio="xMinYMin meet">%s</svg>'
    line = _it_line(320, 60, (0.12, 0.3, 0.48, 0.66, 0.86))
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _it_vine()) + v % ("r", _it_vine())
            + _falling(lambda r: _it_vine_leaf(0, 9, r, .62), 13) + '</div>')
    return css, html


def _it_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 100' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _it_line(560, 44, (0.07, 0.21, 0.36, 0.5, 0.64, 0.79, 0.93)))
    div = _uri(W + " viewBox='0 0 240 70'>" + _it_line(240, 26, (0.22, 0.5, 0.78), sway=False) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayIp 5s ease-in-out infinite}"
            "@keyframes psSwayIp{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}")
    return _phone_css("it", 110, div, 170, 50, sway), band


# ---------- France: festoon lights, a Paris street lamp over a wrought-iron balcony rail, limestone ----------
def _fr_bulb(x, y, i):
    return ("<g transform='translate(%.1f %.1f)'><path d='M0 0 V5' stroke='#2b2b2b' stroke-width='1.4'/>"
            "<circle class='ps-tw' cy='14' r='13' fill='#ffd27a' opacity='.32' style='animation-delay:-%.1fs'/>"
            "<rect x='-3' y='4' width='6' height='5' rx='1' fill='#3a3a3a'/>"
            "<path d='M0 9 C-6 10 -7 18 -4 21 Q0 24 4 21 C7 18 6 10 0 9Z' fill='#ffe7a6' stroke='#c99a2e' stroke-width='1.1'/>"
            "<path d='M-1.5 13 q1.5 3 3 0' fill='none' stroke='#e0a73a' stroke-width='.9'/></g>" % (x, y, i * .7))


def _fr_lights(w, sag, n, y0=8):
    path, at = _curve(w, sag, y0)
    out = [path.replace("#6b6255", "#2f2a26")]
    for i in range(n):
        x, y = at((i + .5) / n)
        out.append(_fr_bulb(x, y, i))
    return "".join(out)


def _fr_stone():
    """Pale Paris limestone in courses: a soft wash and faint block joints (420 x 420)."""
    joints = "".join("<path d='M0 %d H420' stroke='#d9cdb5' stroke-width='1.2'/>" % y for y in range(0, 420, 60))
    joints += "".join("<path d='M%d %d V%d' stroke='#d9cdb5' stroke-width='1.2'/>" % ((x + (105 if (y // 60) % 2 else 0)) % 420, y, y + 60)
                      for y in range(0, 420, 60) for x in (0, 210))
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.012' numOctaves='3' seed='5'/>"
            "<feColorMatrix values='0 0 0 0 .62  0 0 0 0 .56  0 0 0 0 .44  0 0 0 .9 -.32'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.4'/>" + joints + "</svg>")


def _fr_rail():
    """A wrought-iron balcony rail, one 60 x 110 repeat: top and bottom rails, bars and a scroll."""
    return (W + " width='60' height='110' viewBox='0 0 60 110'>"
            "<g fill='none' stroke='#1f2a3d' stroke-width='3' stroke-linecap='round'>"
            "<path d='M0 6 H60 M0 104 H60 M0 14 H60' stroke-width='4'/>"
            "<path d='M8 14 V104 M52 14 V104'/>"
            "<path d='M30 14 V40 M30 80 V104'/>"
            "<path d='M30 40 C18 42 16 58 26 60 C34 62 34 52 28 52 M30 80 C42 78 44 62 34 60 C26 58 26 68 32 68'/>"
            "<path d='M8 60 C18 60 20 70 14 74 M52 60 C42 60 40 50 46 46'/></g></svg>")


def _fr_lamp():
    """A Paris street lamp: fluted post, a lantern with a warm glow (viewBox 90 x 420)."""
    return ("<circle class='ps-tw' cx='45' cy='56' r='40' fill='#ffd27a' opacity='.28'/>"
            "<path d='M45 96 V408' stroke='#1f2a3d' stroke-width='7'/>"
            "<path d='M36 408 H54 L58 420 H32Z M38 300 H52 L50 320 H40Z M40 140 H50 L48 150 H42Z' fill='#1f2a3d'/>"
            "<path d='M45 96 C30 96 26 112 34 118 M45 96 C60 96 64 112 56 118' fill='none' stroke='#1f2a3d' stroke-width='3'/>"
            "<path d='M30 34 H60 L66 44 H24Z' fill='#1f2a3d'/><path d='M45 20 V34' stroke='#1f2a3d' stroke-width='3'/><circle cx='45' cy='18' r='4' fill='#1f2a3d'/>"
            "<path d='M28 44 H62 L56 86 H34Z' fill='#ffe7a6' stroke='#1f2a3d' stroke-width='3'/>"
            "<path d='M45 44 V86 M31 64 H59' stroke='#1f2a3d' stroke-width='1.6'/>"
            "<path d='M32 86 H58 L54 96 H36Z' fill='#1f2a3d'/>")


def _fr_leaf(rot):
    """A golden plane-tree leaf (viewBox -12 -12 24 24)."""
    return ("<g transform='rotate(%d)'><path d='M0 10 V4 M0 4 L-9 -1 L-6 -3 L-10 -8 L-4 -6 L0 -11 L4 -6 L10 -8 L6 -3 L9 -1Z' "
            "fill='#d8a23a' stroke='#a8741f' stroke-width='.9' stroke-linejoin='round'/>"
            "<path d='M0 4 V-8 M0 0 L-6 -3 M0 0 L6 -3' stroke='#a8741f' stroke-width='.8' fill='none'/></g>" % rot)


def _france():
    css = (_frame_css("fr", "#efe8da", _uri(_fr_stone()))
           + "@media (min-width:1024px){"
           ".ps-cbg-rail{position:absolute;bottom:0;height:110px;width:calc(var(--m) - 28px);background:" + _uri(_fr_rail())
           + ";background-size:60px 110px;opacity:.9}"
           ".ps-cbg-rail.l{left:0}.ps-cbg-rail.r{right:0}"
           ".ps-cbg-lamp{position:absolute;bottom:104px;width:min(90px,calc(var(--m) / 3));height:auto;max-height:calc(100vh - 360px)}"
           ".ps-cbg-lamp.l{left:calc(var(--m) / 2 - min(45px,calc(var(--m) / 6)))}.ps-cbg-lamp.r{right:calc(var(--m) / 2 - min(45px,calc(var(--m) / 6)))}"
           ".ps-tw{animation:psTw 3.2s ease-in-out infinite}"
           "@keyframes psTw{0%,100%{opacity:.22}50%{opacity:.42}}}"
           "@media (prefers-reduced-motion:reduce){.ps-tw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    lamp = '<svg class="ps-cbg-lamp %s" viewBox="0 0 90 420" width="90" height="420" preserveAspectRatio="xMidYMax meet">%s</svg>'
    lights = _fr_lights(320, 70, 7)
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", lights) + g % ("r", lights)
            + lamp % ("l", _fr_lamp()) + lamp % ("r", _fr_lamp())
            + '<div class="ps-cbg-rail l"></div><div class="ps-cbg-rail r"></div>' + _falling(_fr_leaf, 29) + '</div>')
    return css, html


def _fr_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 70' preserveAspectRatio='xMidYMin meet'>%s</svg>" % _fr_lights(560, 34, 11))
    div = _uri(W + " viewBox='0 0 200 50'>" + _fr_lights(200, 22, 4).replace("class='ps-tw' ", "") + "</svg>")
    sway = (".ps-cph-g .ps-tw{animation:psTwP 3.2s ease-in-out infinite}"
            "@keyframes psTwP{0%,100%{opacity:.22}50%{opacity:.45}}")
    return _phone_css("fr", 80, div, 150, 40, sway), band


BACKDROPS.update({"it": _italy, "fr": _france})
PHONES.update({"it": _it_phone, "fr": _fr_phone})


# ---------- Germany: gingerbread hearts on a garland, fir boughs with baubles and straw stars, a half-timbered wall ----------
def _de_heart(x, y, i, sway=True, s=1.0):
    """A gingerbread heart with white icing and a little sugar flower, hung from the garland at (x, y)."""
    icing = ("#e94560", "#3f8f5a", "#e8b730")[i % 3]
    g = ("<path d='M0 0 V8' stroke='#a8322a' stroke-width='1.6'/>"
         "<path d='M0 14 C-4 6 -20 6 -20 18 C-20 28 -8 34 0 42 C8 34 20 28 20 18 C20 6 4 6 0 14Z' fill='#9a5a2e' stroke='#6e3c1c' stroke-width='1.2'/>"
         "<path d='M0 18 C-3 12 -15 12 -15 19 C-15 26 -6 31 0 37 C6 31 15 26 15 19 C15 12 3 12 0 18Z' fill='none' stroke='#fffaf0' stroke-width='1.6' stroke-dasharray='2.2 2.4' stroke-linecap='round'/>"
         "<circle cx='0' cy='24' r='3.4' fill='%s'/><circle cx='0' cy='24' r='1.3' fill='#fffaf0'/>"
         "<path d='M-8 23 q2 -3 4 0 M4 23 q2 -3 4 0' fill='none' stroke='#fffaf0' stroke-width='1.2'/>" % icing)
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * 1.3, body)


def _de_garland(w, sag, ts, sway=True, y0=8, s=1.0):
    """A fir garland on a curve with red bows, gingerbread hearts hanging at ts."""
    path, at = _curve(w, sag, y0)
    out = [path.replace("#6b6255", "#2f5d3a").replace("stroke-width='1.6'", "stroke-width='5'")]
    for k in range(int(w / 9)):
        x, y = at((k + .5) / int(w / 9))
        out.append("<path d='M%.1f %.1f l-5 -4 M%.1f %.1f l5 -4 M%.1f %.1f l-5 4 M%.1f %.1f l5 4' stroke='%s' stroke-width='1.6'/>"
                   % (x, y, x, y, x, y, x, y, ("#2b5e36", "#3f7a48")[k % 2]))
    for i, t in enumerate(ts):
        x, y = at(t)
        out.append(_de_heart(x, y + 2, i, sway, s))
    for t in [(a + b) / 2 for a, b in zip(ts, ts[1:])]:
        x, y = at(t)
        out.append("<circle cx='%.1f' cy='%.1f' r='4.2' fill='#c0392b' stroke='#8a2a20' stroke-width='.9'/>"
                   "<circle cx='%.1f' cy='%.1f' r='1.3' fill='#ffd0c8'/>" % (x, y + 4, x - 1.3, y + 2.6))
    return "".join(out)


def _de_star(x, y, r, rot=0):
    pts = []
    import math
    for k in range(10):
        a = math.pi / 2 + k * math.pi / 5 + math.radians(rot)
        rr = r if k % 2 == 0 else r * .42
        pts.append("%.1f %.1f" % (x + rr * math.cos(a), y - rr * math.sin(a)))
    return ("<path d='M%.1f %.1f V%.1f' stroke='#c9a35a' stroke-width='.9'/>"
            "<path d='M%s Z' fill='#ecd08a' stroke='#b8913f' stroke-width='1'/>" % (x, y - r - 10, y - r, " L".join(pts)))


def _de_bough():
    """A fir bough reaching in from the edge and hanging down, with baubles and straw stars (viewBox 300 x 600)."""
    import random
    rnd = random.Random(31)
    stem = "M0 24 C70 30 130 90 140 190 C150 290 124 380 142 470 C150 520 140 560 126 596"
    out = ["<path d='%s' fill='none' stroke='#5a3a26' stroke-width='5' stroke-linecap='round'/>" % stem,
           "<path d='M138 180 C186 190 220 226 236 280 M140 380 C180 390 204 420 212 456' fill='none' stroke='#5a3a26' stroke-width='3' stroke-linecap='round'/>"]
    # needles along the stems: short strokes either side
    import math
    for (x0, y0, x1, y1, n) in ((0, 24, 140, 190, 26), (140, 190, 142, 470, 42), (142, 470, 126, 596, 20),
                                (138, 180, 236, 280, 20), (140, 380, 212, 456, 15)):
        for k in range(n):
            t = (k + .5) / n
            x, y = x0 + (x1 - x0) * t + rnd.uniform(-3, 3), y0 + (y1 - y0) * t
            for side in (-1, 1):
                a = math.radians(rnd.randint(25, 60)) * side
                l = rnd.randint(15, 24)
                out.append("<path d='M%.1f %.1f l%.1f %.1f' stroke='%s' stroke-width='2.8' stroke-linecap='round'/>"
                           % (x, y, l * math.sin(a), l * math.cos(a) * .7, rnd.choice(("#24502f", "#2b5e36", "#3f7a48"))))
    for x, y, c in ((96, 92, "#c0392b"), (176, 250, "#c99a2e"), (124, 330, "#c0392b"), (206, 446, "#2f5d8a"), (138, 540, "#c99a2e")):
        out.append("<path d='M%d %d V%d' stroke='#8a7a5a' stroke-width='.9'/><rect x='%d' y='%d' width='6' height='5' fill='#b8913f'/>"
                   "<circle cx='%d' cy='%d' r='11' fill='%s'/><circle cx='%d' cy='%d' r='3.2' fill='#fff' opacity='.55'/>"
                   % (x, y - 22, y - 11, x - 3, y - 14, x, y, c, x - 4, y - 4))
    for x, y, r in ((60, 70, 13), (220, 314, 15), (100, 430, 13), (180, 520, 12)):
        out.append(_de_star(x, y, r, rnd.randint(-15, 15)))
    return "".join(out)


def _de_wall():
    """Cream plaster with a faint half-timbered frame: posts, rails and braces (420 x 420)."""
    beams = "<g stroke='#6e4a32' stroke-width='9' fill='none' opacity='.13'>"
    beams += "<path d='M0 0 H420 M0 210 H420 M0 4 V420 M140 0 V420 M280 0 V420'/>"
    beams += "<path d='M0 210 L70 0 M140 210 L70 0 M280 420 L350 210 M420 420 L350 210 M140 420 L210 210 L280 420'/></g>"
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.012' numOctaves='3' seed='8'/>"
            "<feColorMatrix values='0 0 0 0 .70  0 0 0 0 .60  0 0 0 0 .44  0 0 0 .9 -.32'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.4'/>" + beams + "</svg>")


def _de_flake(rot):
    """A snowflake (viewBox -12 -12 24 24), white with a soft blue edge so it shows on the cream wall."""
    arms = "".join("<g transform='rotate(%d)'><path d='M0 0 V-10 M0 -6 l-3 -3 M0 -6 l3 -3'/></g>" % a for a in range(0, 360, 60))
    return ("<g transform='rotate(%d)' fill='none' stroke-linecap='round'>"
            "<g stroke='#9fb4d6' stroke-width='3.2'>%s</g><g stroke='#ffffff' stroke-width='1.6'>%s</g></g>" % (rot, arms, arms))


def _germany():
    css = (_frame_css("de", "#f2e8d6", _uri(_de_wall()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:290px;width:min(260px,calc(var(--m) - 10px));height:auto;max-height:calc(100vh - 310px)}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-sw{animation:psSwayD 4.6s ease-in-out infinite}"
           "@keyframes psSwayD{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 300 600" width="300" height="600" preserveAspectRatio="xMinYMin meet">%s</svg>'
    line = _de_garland(320, 62, (0.15, 0.38, 0.62, 0.85))
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _de_bough()) + v % ("r", _de_bough())
            + _falling(_de_flake, 41, 14) + '</div>')
    return css, html


def _de_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 100' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _de_garland(560, 40, (0.08, 0.25, 0.42, 0.58, 0.75, 0.92), s=.9))
    div = _uri(W + " viewBox='0 0 220 70'>" + _de_garland(220, 22, (0.22, 0.5, 0.78), sway=False, s=.78) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayDp 4.6s ease-in-out infinite}"
            "@keyframes psSwayDp{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}")
    return _phone_css("de", 110, div, 160, 50, sway), band


BACKDROPS.update({"de": _germany})
PHONES.update({"de": _de_phone})


# ---------- the UK: bunting across the top, pub hanging baskets on iron brackets, a red telephone box, London brick ----------
def _uk_flag(x, y, i, sway=True, s=1.0):
    fill, edge = (("#c8102e", "#9a0c24"), ("#fbf8f0", "#b9b2a3"), ("#1f3a6e", "#142650"))[i % 3]
    g = "<path d='M-11 0 H11 L0 24Z' fill='%s' stroke='%s' stroke-width='1.1' stroke-linejoin='round'/>" % (fill, edge)
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * .9, body)


def _uk_bunting(w, sag, n, sway=True, y0=8, s=1.0):
    path, at = _curve(w, sag, y0)
    out = [path.replace("#6b6255", "#4a4540")]
    for i in range(n):
        x, y = at((i + .5) / n)
        out.append(_uk_flag(x, y, i, sway, s))
    return "".join(out)


def _uk_brick():
    """London stock brick, a soft wash with faint courses (420 x 420)."""
    courses = "".join("<path d='M0 %d H420' stroke='#cdbfa6' stroke-width='1.4'/>" % y for y in range(0, 420, 21))
    courses += "".join("<path d='M%d %d V%d' stroke='#cdbfa6' stroke-width='1.2'/>" % ((x + (30 if (y // 21) % 2 else 0)) % 420, y, y + 21)
                       for y in range(0, 420, 21) for x in range(0, 420, 60))
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.02' numOctaves='3' seed='4'/>"
            "<feColorMatrix values='0 0 0 0 .74  0 0 0 0 .62  0 0 0 0 .44  0 0 0 .9 -.3'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.42'/>" + courses + "</svg>")


def _uk_basket():
    """A pub hanging basket on a wrought-iron wall bracket, trailing flowers (viewBox 260 x 300). The basket sways."""
    import random
    rnd = random.Random(7)
    br = ("<g fill='none' stroke='#1f2a3d' stroke-width='5' stroke-linecap='round'>"
          "<path d='M4 20 H190 M4 20 V70 M4 70 C60 60 120 36 170 22'/>"
          "<path d='M40 50 c10 -16 30 -16 34 0 c2 10 -10 14 -14 6' stroke-width='3'/>"
          "<path d='M96 34 c8 -12 24 -12 26 0' stroke-width='3'/></g>"
          "<circle cx='190' cy='20' r='5' fill='#1f2a3d'/>")
    flowers = ""
    for _ in range(46):
        fx, fy = rnd.uniform(140, 240), rnd.uniform(86, 134)
        c = rnd.choice(("#e94560", "#c8102e", "#f3a6c8", "#8e5cc8", "#fbf8f0", "#f2c14e"))
        flowers += "<circle cx='%.1f' cy='%.1f' r='%.1f' fill='%s'/>" % (fx, fy, rnd.uniform(3.4, 5.6), c)
    trail = ""
    for tx in (148, 168, 190, 212, 232):
        ln = rnd.randint(40, 90)
        trail += "<path d='M%d 128 q%d %d %d %d' fill='none' stroke='#3f7a48' stroke-width='2'/>" % (tx, rnd.randint(-10, 10), ln / 2, rnd.randint(-6, 6), ln)
        trail += "".join("<circle cx='%d' cy='%d' r='3.4' fill='%s'/>" % (tx + rnd.randint(-5, 5), 128 + k, rnd.choice(("#e94560", "#8e5cc8", "#fbf8f0"))) for k in range(18, ln, 16))
    leaves = "".join("<ellipse cx='%.1f' cy='%.1f' rx='7' ry='4' fill='%s' transform='rotate(%d %.1f %.1f)'/>"
                     % (lx, ly, rnd.choice(("#3f7a48", "#2b5e36", "#5d8f4f")), rnd.randint(0, 180), lx, ly)
                     for lx, ly in [(rnd.uniform(136, 244), rnd.uniform(90, 136)) for _ in range(30)])
    basket = ("<path d='M190 20 L150 100 M190 20 L230 100 M190 20 L190 100' stroke='#3a3a3a' stroke-width='1.4'/>"
              "<path d='M142 104 H238 Q236 140 190 144 Q144 140 142 104Z' fill='#5a4632' stroke='#3a2c1e' stroke-width='1.5'/>"
              "<path d='M146 114 H234 M150 126 H230' stroke='#3a2c1e' stroke-width='1'/>")
    return br + "<g class='ps-sw' style='transform-origin:190px 20px'>" + basket + leaves + flowers + trail + "</g>"


def _uk_box():
    """A red telephone box (viewBox 90 x 220): domed roof, panes, no lettering."""
    panes = "".join("<rect x='%d' y='%d' width='12' height='12' fill='#fff2c8' opacity='.85'/>" % (x, y)
                    for x in (22, 39, 56) for y in range(62, 176, 16))
    return ("<path d='M8 30 Q45 2 82 30Z' fill='#c8102e' stroke='#8a0a1e' stroke-width='2'/>"
            "<rect x='6' y='28' width='78' height='14' fill='#c8102e' stroke='#8a0a1e' stroke-width='2'/>"
            "<rect x='14' y='31' width='62' height='8' fill='#2b2b2b'/>"
            "<rect x='10' y='42' width='70' height='168' fill='#c8102e' stroke='#8a0a1e' stroke-width='2'/>"
            "<rect x='18' y='56' width='54' height='136' fill='#a50d26'/>" + panes
            + "<rect x='4' y='208' width='82' height='12' fill='#8a0a1e'/>"
            "<circle cx='45' cy='16' r='5' fill='#c99a2e'/>")


def _uk_petal(rot):
    c = ("#e94560", "#f3a6c8", "#8e5cc8")[abs(rot) % 3]
    return "<g transform='rotate(%d)'><path d='M0 -8 C6 -6 7 4 0 8 C-7 4 -6 -6 0 -8Z' fill='%s' opacity='.9'/></g>" % (rot, c)


def _uk():
    css = (_frame_css("uk", "#ece2d2", _uri(_uk_brick()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:290px;width:min(250px,calc(var(--m) - 10px));height:auto}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-cbg-box{position:absolute;bottom:0;width:min(90px,calc(var(--m) / 3));height:auto;max-height:calc(100vh - 620px)}"
           ".ps-cbg-box.l{left:calc(var(--m) / 2 - min(45px,calc(var(--m) / 6)))}.ps-cbg-box.r{right:calc(var(--m) / 2 - min(45px,calc(var(--m) / 6)))}"
           ".ps-sw{animation:psSwayU 5s ease-in-out infinite}"
           "@keyframes psSwayU{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 260 300" width="260" height="300">%s</svg>'
    b = '<svg class="ps-cbg-box %s" viewBox="0 0 90 220" width="90" height="220" preserveAspectRatio="xMidYMax meet">%s</svg>'
    line = _uk_bunting(320, 66, 9)
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _uk_basket()) + v % ("r", _uk_basket())
            + b % ("l", _uk_box()) + b % ("r", _uk_box()) + _falling(_uk_petal, 53, 12) + '</div>')
    return css, html


def _uk_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 70' preserveAspectRatio='xMidYMin meet'>%s</svg>" % _uk_bunting(560, 30, 15, s=.9))
    div = _uri(W + " viewBox='0 0 200 50'>" + _uk_bunting(200, 18, 5, sway=False, s=.8) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayUp 5s ease-in-out infinite}"
            "@keyframes psSwayUp{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}")
    return _phone_css("uk", 80, div, 150, 40, sway), band


BACKDROPS.update({"uk": _uk})
PHONES.update({"uk": _uk_phone})


# ---------- Greece: bougainvillea across the top, olive branches, a Greek key band, whitewash ----------
def _gr_bract(x, y, rot, c):
    return ("<path d='M0 0 C-5 -3 -6 -9 0 -11 C6 -9 5 -3 0 0Z' fill='%s' transform='translate(%.1f %.1f) rotate(%d)'/>" % (c, x, y, rot))


def _gr_cluster(x, y, i, sway=True, s=1.0, n=9):
    import random
    rnd = random.Random(i * 7 + 3)
    g = "<path d='M0 0 Q2 10 0 16' stroke='#6b5a3a' stroke-width='1.2' fill='none'/>"
    for _ in range(3):
        g += "<ellipse cx='%.1f' cy='%.1f' rx='6' ry='3.2' fill='#4f8a4a' transform='rotate(%d %.1f %.1f)'/>" % (
            rnd.uniform(-10, 10), rnd.uniform(4, 14), rnd.randint(0, 180), 0, 8)
    for k in range(n):
        g += _gr_bract(rnd.uniform(-11, 11), rnd.uniform(10, 30), rnd.randint(0, 359), rnd.choice(("#c2185b", "#d81b60", "#e04f8a", "#ad1457")))
    g += "<circle cx='0' cy='20' r='1.6' fill='#fff3c4'/>"
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * 1.2, body)


def _gr_vine(w, sag, ts, sway=True, y0=8, s=1.0):
    path, at = _curve(w, sag, y0)
    out = [path.replace("#6b6255", "#6b5a3a").replace("stroke-width='1.6'", "stroke-width='3'")]
    for k in range(int(w / 14)):
        x, y = at((k + .5) / int(w / 14))
        out.append(_gr_bract(x, y + 2, (k * 67) % 360, ("#c2185b", "#d81b60", "#e04f8a")[k % 3]))
        if k % 2:
            out.append("<ellipse cx='%.1f' cy='%.1f' rx='5' ry='2.6' fill='#4f8a4a' transform='rotate(%d %.1f %.1f)'/>" % (x + 3, y - 3, (k * 41) % 180, x + 3, y - 3))
    for i, t in enumerate(ts):
        x, y = at(t)
        out.append(_gr_cluster(x, y, i, sway, s))
    return "".join(out)


def _gr_olive():
    """An olive branch reaching in from the edge and trailing down, silvery leaves and dark olives (viewBox 260 x 560)."""
    import random, math
    rnd = random.Random(23)
    stem = [(0, 26), (70, 40), (120, 100), (130, 190), (118, 290), (132, 380), (120, 470), (106, 552)]
    d = "M" + " L".join("%d %d" % p for p in stem)
    out = ["<path d='%s' fill='none' stroke='#6b5a3a' stroke-width='4' stroke-linecap='round' stroke-linejoin='round'/>" % d,
           "<path d='M126 160 C170 170 196 200 206 240 M124 340 C164 350 186 376 192 410' fill='none' stroke='#6b5a3a' stroke-width='2.4' stroke-linecap='round'/>"]
    segs = list(zip(stem, stem[1:])) + [((126, 160), (206, 240)), ((124, 340), (192, 410))]
    for (x0, y0), (x1, y1) in segs:
        for k in range(5):
            t = (k + .5) / 5
            x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            for side in (-1, 1):
                a = rnd.randint(20, 70) * side
                out.append("<ellipse cx='%.1f' cy='%.1f' rx='13' ry='3.6' fill='%s' transform='rotate(%d %.1f %.1f) translate(10 0)'/>"
                           % (x, y, rnd.choice(("#7d9a6a", "#93ab7f", "#6a8a5a")), 90 + a, x, y))
    for x, y in ((96, 70), (140, 230), (186, 214), (112, 320), (170, 390), (124, 450)):
        out.append("<ellipse cx='%d' cy='%d' rx='5' ry='6.6' fill='#3d3a4a'/><circle cx='%d' cy='%d' r='1.4' fill='#8a86a0'/>" % (x, y, x - 1.5, y - 2))
    return "".join(out)


def _gr_key():
    """A Greek key (meander) band, one 48 x 40 repeat, Aegean blue on white."""
    return (W + " width='48' height='40' viewBox='0 0 48 40'>"
            "<rect width='48' height='40' fill='#fbf9f4'/>"
            "<path d='M0 4 H48 M0 36 H48' stroke='#1d5fa8' stroke-width='3'/>"
            "<path d='M0 30 H10 V10 H34 V26 H18 V18 H26 M34 30 H48' fill='none' stroke='#1d5fa8' stroke-width='3.4' stroke-linecap='square'/></svg>")


def _gr_wall():
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.014' numOctaves='3' seed='9'/>"
            "<feColorMatrix values='0 0 0 0 .62  0 0 0 0 .60  0 0 0 0 .56  0 0 0 .9 -.36'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.36'/></svg>")


def _gr_petal(rot):
    c = ("#c2185b", "#d81b60", "#e04f8a")[abs(rot) % 3]
    return "<g transform='rotate(%d)'><path d='M0 7 C-7 3 -8 -6 0 -9 C8 -6 7 3 0 7Z' fill='%s' opacity='.9'/><path d='M0 6 V-6' stroke='#fff' stroke-width='.6' opacity='.5'/></g>" % (rot, c)


def _greece():
    css = (_frame_css("gr", "#f6f3ec", _uri(_gr_wall()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:290px;width:min(250px,calc(var(--m) - 10px));height:auto;max-height:calc(100vh - 380px)}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-cbg-key{position:absolute;bottom:0;height:40px;width:calc(var(--m) - 28px);background:" + _uri(_gr_key()) + ";background-size:48px 40px}"
           ".ps-cbg-key.l{left:0}.ps-cbg-key.r{right:0}"
           ".ps-sw{animation:psSwayG 5s ease-in-out infinite}"
           "@keyframes psSwayG{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 260 560" width="260" height="560" preserveAspectRatio="xMinYMin meet">%s</svg>'
    line = _gr_vine(320, 60, (0.14, 0.38, 0.62, 0.86))
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _gr_olive()) + v % ("r", _gr_olive())
            + '<div class="ps-cbg-key l"></div><div class="ps-cbg-key r"></div>' + _falling(_gr_petal, 61, 13) + '</div>')
    return css, html


def _gr_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 90' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _gr_vine(560, 36, (0.08, 0.25, 0.42, 0.58, 0.75, 0.92), s=.9))
    div = _uri(W + " viewBox='0 0 220 64'>" + _gr_vine(220, 20, (0.22, 0.5, 0.78), sway=False, s=.8) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayGp 5s ease-in-out infinite}"
            "@keyframes psSwayGp{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}")
    return _phone_css("gr", 100, div, 160, 46, sway), band


BACKDROPS.update({"gr": _greece})
PHONES.update({"gr": _gr_phone})


# ---------- Switzerland: cowbells on an embroidered strap, geranium window boxes, a line of snowy peaks, pine planks ----------
def _ch_bell(x, y, i, sway=True, s=1.0):
    big = i % 2 == 0
    k = 1.0 if big else .8
    g = ("<path d='M0 0 V6' stroke='#5a3a26' stroke-width='2'/>"
         "<path d='M-5 6 H5 V9 H-5Z' fill='#7a5a3a'/>"
         "<path d='M-9 9 H9 Q12 22 15 32 H-15 Q-12 22 -9 9Z' fill='#c99a2e' stroke='#8a6a22' stroke-width='1.2' transform='scale(%.2f)'/>"
         "<path d='M-6 13 Q-8 22 -10 28' stroke='#f2d68a' stroke-width='1.6' fill='none' transform='scale(%.2f)'/>"
         "<circle cx='0' cy='%.1f' r='3' fill='#5a4a2a'/>" % (k, k, 34 * k))
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * 1.1, body)


def _ch_strap(w, sag, ts, sway=True, y0=8, s=1.0):
    """A red leather strap with white edelweiss stitched on it, cowbells hanging at ts."""
    path, at = _curve(w, sag, y0)
    out = [path.replace("#6b6255", "#a8172b").replace("stroke-width='1.6'", "stroke-width='7'"),
           path.replace("#6b6255", "#fbe9d8").replace("stroke-width='1.6'", "stroke-width='1' stroke-dasharray='3 3'")]
    n = int(w / 26)
    for k in range(n):
        x, y = at((k + .5) / n)
        out.append("<circle cx='%.1f' cy='%.1f' r='2.2' fill='#fff'/>" % (x, y))
    for i, t in enumerate(ts):
        x, y = at(t)
        out.append(_ch_bell(x, y + 2, i, sway, s))
    return "".join(out)


def _ch_planks():
    """Pale pine planks with faint grain (420 x 420)."""
    lines = "".join("<path d='M0 %d H420' stroke='#d6bf98' stroke-width='1.6'/>" % y for y in range(0, 420, 35))
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.004 .09' numOctaves='2' seed='3'/>"
            "<feColorMatrix values='0 0 0 0 .66  0 0 0 0 .50  0 0 0 0 .30  0 0 0 .8 -.32'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.38'/>" + lines + "</svg>")


def _ch_box():
    """A geranium window box on two carved brackets (viewBox 240 x 200)."""
    import random
    rnd = random.Random(5)
    out = ["<path d='M30 120 V96 Q30 86 42 86 M210 120 V96 Q210 86 198 86' fill='none' stroke='#6b4428' stroke-width='6'/>"]
    leaves = "".join("<circle cx='%.1f' cy='%.1f' r='%.1f' fill='%s'/>" % (rnd.uniform(26, 214), rnd.uniform(44, 84), rnd.uniform(6, 10), rnd.choice(("#3f7a48", "#2f6a3a", "#4f8a4a")))
                     for _ in range(26))
    flowers = ""
    for _ in range(22):
        fx, fy = rnd.uniform(30, 210), rnd.uniform(28, 70)
        flowers += "".join("<circle cx='%.1f' cy='%.1f' r='3.2' fill='%s'/>" % (fx + dx, fy + dy, rnd.choice(("#d0202e", "#e8303c", "#b5172e")))
                           for dx, dy in ((0, 0), (4, 2), (-4, 2), (2, -3), (-2, -3)))
    trail = ""
    for tx in (36, 70, 120, 170, 204):
        ln = rnd.randint(36, 70)
        trail += "<path d='M%d 100 q%d %d %d %d' fill='none' stroke='#3f7a48' stroke-width='2'/>" % (tx, rnd.randint(-8, 8), ln // 2, rnd.randint(-4, 4), ln)
        trail += "".join("<circle cx='%d' cy='%d' r='4' fill='#3f7a48'/>" % (tx + rnd.randint(-3, 3), 100 + k) for k in range(12, ln, 12))
    box = ("<rect x='18' y='76' width='204' height='34' rx='3' fill='#8a5a36' stroke='#5a3a26' stroke-width='2'/>"
           "<path d='M18 86 H222' stroke='#6b4428' stroke-width='1.4'/>"
           + "".join("<path d='M%d 94 l6 6 l6 -6 l-6 -6z' fill='#f1e6d4' opacity='.7'/>" % x for x in range(34, 214, 30)))
    return out[0] + leaves + flowers + box + trail


def _ch_peaks():
    """A line of snowy peaks, one 200 x 70 repeat."""
    return (W + " width='200' height='70' viewBox='0 0 200 70'>"
            "<path d='M0 70 L0 52 L30 20 L52 40 L84 6 L120 44 L150 24 L200 58 V70Z' fill='#8f98c0'/>"
            "<path d='M30 20 L40 30 L34 32 L26 26Z M84 6 L98 22 L90 24 L84 18 L76 22 L74 18Z M150 24 L162 32 L154 34 L146 30Z' fill='#fff'/>"
            "<path d='M0 70 L0 60 Q50 46 100 56 T200 52 V70Z' fill='#5f7f5a'/></svg>")


def _ch_edel(rot):
    pet = "".join("<path d='M0 -1 Q2.4 -6 0 -10 Q-2.4 -6 0 -1Z' transform='rotate(%d)'/>" % a for a in range(0, 360, 45))
    return ("<g transform='rotate(%d)'><g fill='#ffffff' stroke='#b9c0b0' stroke-width='.7'>%s</g>"
            "<circle r='2.4' fill='#e8d77a'/></g>" % (rot, pet))


def _switzerland():
    css = (_frame_css("ch", "#f3e8d4", _uri(_ch_planks()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:300px;width:min(240px,calc(var(--m) - 14px));height:auto}"
           ".ps-cbg-v.l{left:4px}.ps-cbg-v.r{right:4px}"
           ".ps-cbg-peaks{position:absolute;bottom:0;height:70px;width:calc(var(--m) - 24px);background:" + _uri(_ch_peaks()) + ";background-size:200px 70px}"
           ".ps-cbg-peaks.l{left:0}.ps-cbg-peaks.r{right:0}"
           ".ps-sw{animation:psSwayC 3.6s ease-in-out infinite}"
           "@keyframes psSwayC{0%,100%{transform:rotate(-8deg)}50%{transform:rotate(8deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 240 200" width="240" height="200">%s</svg>'
    line = _ch_strap(320, 56, (0.14, 0.32, 0.5, 0.68, 0.86))
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _ch_box()) + v % ("r", _ch_box())
            + '<div class="ps-cbg-peaks l"></div><div class="ps-cbg-peaks r"></div>' + _falling(_ch_edel, 71, 12) + '</div>')
    return css, html


def _ch_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 90' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _ch_strap(560, 32, (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92), s=.85))
    div = _uri(W + " viewBox='0 0 200 64'>" + _ch_strap(200, 18, (0.25, 0.5, 0.75), sway=False, s=.75) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayCp 3.6s ease-in-out infinite}"
            "@keyframes psSwayCp{0%,100%{transform:rotate(-8deg)}50%{transform:rotate(8deg)}}")
    return _phone_css("ch", 100, div, 150, 46, sway), band


BACKDROPS.update({"ch": _switzerland})
PHONES.update({"ch": _ch_phone})


# ---------- Thailand: jasmine-and-marigold garlands, frangipani branches, a lotus band, a warm teak-gold wall ----------
def _th_malai(x, y, i, sway=True, s=1.0):
    """A hanging flower garland (malai): a strand of jasmine buds, a marigold ball, a red rose and a tassel."""
    g = "<path d='M0 0 V30' stroke='#d8cdb5' stroke-width='1'/>"
    g += "".join("<ellipse cx='%.1f' cy='%d' rx='2.6' ry='3.2' fill='#fffdf4' stroke='#d8cdb5' stroke-width='.6'/>" % ((k % 2) * 1.6 - .8, 4 + k * 5) for k in range(6))
    g += "<circle cx='0' cy='38' r='7' fill='#f39c12'/><circle cx='0' cy='38' r='4.4' fill='#f5b041'/>"
    g += "".join("<circle cx='%.1f' cy='%.1f' r='1.3' fill='#d68910'/>" % (dx, 38 + dy) for dx, dy in ((-4, -3), (3, -4), (4, 2), (-3, 4), (0, 0)))
    g += ("<circle cx='0' cy='49' r='4.2' fill='%s'/><path d='M-3 53 L-4 64 M0 53 V66 M3 53 L4 64' stroke='#d4a017' stroke-width='1.2'/>"
          % ("#c0392b", "#8e44ad", "#c0392b")[i % 3])
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * 1.2, body)


def _th_string(w, sag, ts, sway=True, y0=8, s=1.0):
    path, at = _curve(w, sag, y0)
    out = [path.replace("#6b6255", "#b8913f").replace("stroke-width='1.6'", "stroke-width='2.2'")]
    n = int(w / 12)
    for k in range(n):
        x, y = at((k + .5) / n)
        out.append("<circle cx='%.1f' cy='%.1f' r='2.6' fill='%s'/>" % (x, y, ("#f39c12", "#fffdf4", "#f5b041")[k % 3]))
    for i, t in enumerate(ts):
        x, y = at(t)
        out.append(_th_malai(x, y + 2, i, sway, s))
    return "".join(out)


def _th_flower(x, y, s=1.0, rot=0):
    """A frangipani flower: five white petals with a yellow heart."""
    pet = "".join("<path d='M0 0 C-3 -5 -1 -12 4 -13 C8 -10 6 -4 0 0Z' transform='rotate(%d)'/>" % a for a in range(0, 360, 72))
    return ("<g transform='translate(%.1f %.1f) rotate(%d) scale(%.2f)'><g fill='#fffaf0' stroke='#e8dcc0' stroke-width='.7'>%s</g>"
            "<circle r='3.6' fill='#f5c542'/></g>" % (x, y, rot, s, pet))


def _th_branch():
    """A frangipani branch reaching in and down: thick grey stems, long leaves, flower clusters (viewBox 260 x 520)."""
    import random
    rnd = random.Random(29)
    out = ["<path d='M0 30 C60 34 110 70 120 140 C128 200 110 260 126 330 C136 380 128 440 116 510' fill='none' stroke='#8a7a6a' stroke-width='8' stroke-linecap='round'/>",
           "<path d='M120 140 C160 150 190 180 200 220 M124 300 C164 310 190 340 196 380' fill='none' stroke='#8a7a6a' stroke-width='5' stroke-linecap='round'/>"]
    for x, y, a in ((70, 46, 30), (60, 40, -40), (130, 120, 10), (114, 160, 150), (196, 212, 40), (210, 230, 110), (122, 260, 160),
                    (136, 320, 20), (190, 370, 50), (200, 386, 120), (120, 420, 170), (128, 470, 20), (112, 500, 150)):
        out.append("<path d='M0 0 C10 -6 40 -6 56 0 C40 6 10 6 0 0Z' fill='%s' transform='translate(%d %d) rotate(%d)'/>"
                   "<path d='M0 0 H54' stroke='#4f7a3a' stroke-width='.8' transform='translate(%d %d) rotate(%d)'/>"
                   % (rnd.choice(("#3f7a48", "#4f8a4a", "#2f6a3a")), x, y, a, x, y, a))
    for cx, cy in ((96, 60), (190, 200), (140, 300), (196, 360), (120, 452)):
        for k in range(5):
            out.append(_th_flower(cx + rnd.randint(-16, 16), cy + rnd.randint(-12, 12), rnd.uniform(.8, 1.05), rnd.randint(0, 72)))
    return "".join(out)


def _th_lotus():
    """A row of lotus flowers on water, one 96 x 60 repeat."""
    return (W + " width='96' height='60' viewBox='0 0 96 60'>"
            "<rect y='44' width='96' height='16' fill='#2f7f8a' opacity='.55'/>"
            "<ellipse cx='20' cy='46' rx='16' ry='4' fill='#3f7a48'/><ellipse cx='74' cy='48' rx='14' ry='3.6' fill='#4f8a4a'/>"
            "<g transform='translate(48 44)'><path d='M0 0 C-4 -10 -2 -24 0 -30 C2 -24 4 -10 0 0Z' fill='#f3a6c8'/>"
            "<path d='M0 0 C-10 -6 -14 -18 -12 -24 C-6 -18 -2 -10 0 0Z M0 0 C10 -6 14 -18 12 -24 C6 -18 2 -10 0 0Z' fill='#e88ab4'/>"
            "<path d='M0 0 C-14 -2 -20 -10 -22 -14 C-14 -12 -6 -8 0 0Z M0 0 C14 -2 20 -10 22 -14 C14 -12 6 -8 0 0Z' fill='#f7bfd8'/></g></svg>")


def _th_wall():
    dots = "".join("<path d='M%d %d l10 -10 l10 10 l-10 10z' fill='none' stroke='#d9b86a' stroke-width='1' opacity='.35'/>" % (x, y)
                   for x in range(0, 420, 60) for y in range(30, 420, 60))
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.012' numOctaves='3' seed='11'/>"
            "<feColorMatrix values='0 0 0 0 .78  0 0 0 0 .58  0 0 0 0 .34  0 0 0 .9 -.32'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.36'/>" + dots + "</svg>")


def _th_petal(rot):
    return _th_flower(0, 0, .72, rot)


def _thailand():
    css = (_frame_css("th", "#f7ead6", _uri(_th_wall()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:300px;width:min(250px,calc(var(--m) - 10px));height:auto;max-height:calc(100vh - 380px)}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-cbg-lotus{position:absolute;bottom:0;height:60px;width:calc(var(--m) - 24px);background:" + _uri(_th_lotus()) + ";background-size:96px 60px}"
           ".ps-cbg-lotus.l{left:0}.ps-cbg-lotus.r{right:0}"
           ".ps-sw{animation:psSwayT 4.8s ease-in-out infinite}"
           "@keyframes psSwayT{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 260 520" width="260" height="520" preserveAspectRatio="xMinYMin meet">%s</svg>'
    line = _th_string(320, 56, (0.12, 0.31, 0.5, 0.69, 0.88))
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _th_branch()) + v % ("r", _th_branch())
            + '<div class="ps-cbg-lotus l"></div><div class="ps-cbg-lotus r"></div>' + _falling(_th_petal, 83, 12) + '</div>')
    return css, html


def _th_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 100' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _th_string(560, 28, (0.07, 0.21, 0.36, 0.5, 0.64, 0.79, 0.93), s=.85))
    div = _uri(W + " viewBox='0 0 200 70'>" + _th_string(200, 16, (0.25, 0.5, 0.75), sway=False, s=.72) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayTp 4.8s ease-in-out infinite}"
            "@keyframes psSwayTp{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}")
    return _phone_css("th", 110, div, 150, 52, sway), band


BACKDROPS.update({"th": _thailand})
PHONES.update({"th": _th_phone})



# Vietnam (9 Dec 2026): a Hoi An yellow wall, silk lanterns swaying on a string across the top, bamboo down each side,
# a river of floating candle lanterns at the foot, bamboo leaves drifting.
VN_COLS = ("#d9302a", "#f0aa2a", "#2f78b0", "#3f9a5a", "#c2306a")


def _vn_lantern(x, y, i, sway=True, s=1.0):
    """A Hoi An silk lantern: a ribbed round body, gold caps and a tassel."""
    c = VN_COLS[i % 5]
    g = ("<path d='M0 0 V8' stroke='#6a4a30' stroke-width='1'/>"
         "<rect x='-5' y='8' width='10' height='3' fill='#c99a2e'/>"
         "<ellipse cx='0' cy='22' rx='11' ry='12' fill='%s'/>"
         "<path d='M0 10 C-7 14 -7 30 0 34 M0 10 C7 14 7 30 0 34' fill='none' stroke='#fff4d0' stroke-width='.9' opacity='.6'/>"
         "<ellipse cx='-3' cy='19' rx='3' ry='6' fill='#fff4d0' opacity='.3'/>"
         "<rect x='-5' y='33' width='10' height='3' fill='#c99a2e'/>"
         "<path d='M0 36 V48 M-2 36 L-3 47 M2 36 L3 47' stroke='%s' stroke-width='1.2'/>" % (c, c))
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * 1.1, body)


def _vn_string(w, sag, ts, sway=True, y0=8, s=1.0):
    path, at = _curve(w, sag, y0)
    out = [path.replace("#6b6255", "#6a4a30").replace("stroke-width='1.6'", "stroke-width='1.6'")]
    for i, t in enumerate(ts):
        x, y = at(t)
        out.append(_vn_lantern(x, y, i, sway, s))
    return "".join(out)


def _vn_bamboo():
    """Bamboo canes rising from the foot with long leaves (viewBox 260 x 520)."""
    import random
    rnd = random.Random(41)
    out = []
    for x, top, wd, col in ((40, 20, 12, "#7a9a4a"), (92, 70, 10, "#6a8a3e"), (140, 0, 13, "#88a855")):
        out.append("<rect x='%d' y='%d' width='%d' height='%d' rx='%d' fill='%s'/>" % (x, top, wd, 520 - top, wd // 2, col))
        out += ["<rect x='%d' y='%d' width='%d' height='3' rx='1.5' fill='#55702e'/>" % (x - 1, y, wd + 2) for y in range(top + 40, 520, 64)]
    for k in range(16):
        bx = rnd.choice((52, 102, 153)); by = rnd.randint(30, 480); a = rnd.choice((-1, 1)) * rnd.randint(20, 60)
        out.append("<path d='M0 0 C12 -5 40 -5 64 0 C40 5 12 5 0 0Z' fill='%s' transform='translate(%d %d) rotate(%d)'/>"
                   % (rnd.choice(("#4f7a34", "#5f8a3a", "#3f6a2c")), bx, by, a))
    return "".join(out)


def _vn_river():
    """Water with floating candle lanterns, one 110 x 60 repeat."""
    return (W + " width='110' height='60' viewBox='0 0 110 60'>"
            "<rect y='34' width='110' height='26' fill='#2f5a70' opacity='.7'/>"
            "<rect x='10' y='44' width='26' height='1.4' fill='#ffc06a' opacity='.6'/><rect x='64' y='52' width='30' height='1.4' fill='#ffc06a' opacity='.5'/>"
            "<g transform='translate(28 40)'><path d='M-8 0 h16 l-3 -9 h-10z' fill='#d9302a'/><circle cy='-12' r='3' fill='#ffe08a'/></g>"
            "<g transform='translate(82 46)'><path d='M-8 0 h16 l-3 -9 h-10z' fill='#f0aa2a'/><circle cy='-12' r='3' fill='#ffe08a'/></g></svg>")


def _vn_wall():
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.011' numOctaves='3' seed='17'/>"
            "<feColorMatrix values='0 0 0 0 .80  0 0 0 0 .58  0 0 0 0 .20  0 0 0 .9 -.30'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.42'/></svg>")


def _vn_leaf(rot):
    return ("<g transform='rotate(%d)'><path d='M-14 0 C-6 -4 6 -4 14 0 C6 4 -6 4 -14 0Z' fill='#5f8a3a'/>"
            "<path d='M-13 0 H13' stroke='#3f6a2c' stroke-width='.6'/></g>" % rot)


def _vietnam():
    css = (_frame_css("vn", "#f4d886", _uri(_vn_wall()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:290px;width:min(200px,calc(var(--m) - 10px));height:auto;max-height:calc(100vh - 370px)}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-cbg-river{position:absolute;bottom:0;height:60px;width:calc(var(--m) - 24px);background:" + _uri(_vn_river()) + ";background-size:110px 60px}"
           ".ps-cbg-river.l{left:0}.ps-cbg-river.r{right:0}"
           ".ps-sw{animation:psSwayV 4.4s ease-in-out infinite}"
           "@keyframes psSwayV{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 200 520" width="200" height="520" preserveAspectRatio="xMinYMin meet">%s</svg>'
    line = _vn_string(320, 50, (0.1, 0.28, 0.46, 0.64, 0.82))
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _vn_bamboo()) + v % ("r", _vn_bamboo())
            + '<div class="ps-cbg-river l"></div><div class="ps-cbg-river r"></div>' + _falling(_vn_leaf, 91, 10) + '</div>')
    return css, html


def _vn_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 90' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _vn_string(560, 24, (0.07, 0.21, 0.36, 0.5, 0.64, 0.79, 0.93), s=.8))
    div = _uri(W + " viewBox='0 0 200 64'>" + _vn_string(200, 14, (0.25, 0.5, 0.75), sway=False, s=.7) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayVp 4.4s ease-in-out infinite}"
            "@keyframes psSwayVp{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}")
    return _phone_css("vn", 100, div, 150, 48, sway), band


BACKDROPS.update({"vn": _vietnam})
PHONES.update({"vn": _vn_phone})



# Bali (9 Dec 2026): a woven bamboo wall, palm-leaf offerings (sampian) swaying from a curved penjor pole across the
# top, a split temple gate half down each side, rice terraces at the foot, frangipani drifting.
def _ba_sampian(x, y, i, sway=True, s=1.0):
    """A hanging palm-leaf ornament: a pale-green woven star, a fringe of leaf strips and a red and gold flower."""
    g = ("<path d='M0 0 V8' stroke='#8a7a4a' stroke-width='1'/>"
         "<path d='M0 8 L9 20 L0 32 L-9 20Z' fill='#d8d68a' stroke='#a8a650' stroke-width='.8'/>"
         "<path d='M0 12 L5 20 L0 28 L-5 20Z' fill='#eae8a6'/>"
         + "".join("<path d='M%d 30 C%d 40 %d 48 %d 56' stroke='#c4c27a' stroke-width='1.6' fill='none'/>" % (dx, dx, dx * 1.4, dx * 1.6) for dx in (-6, -3, 0, 3, 6))
         + "<circle cx='0' cy='20' r='3' fill='%s'/><circle cx='0' cy='20' r='1.2' fill='#f5c542'/>" % ("#d9452a", "#e07a2a", "#c2306a")[i % 3])
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * 1.3, body)


def _ba_penjor(w, sag, ts, sway=True, y0=8, s=1.0):
    path, at = _curve(w, sag, y0)
    out = [path.replace("#6b6255", "#a8925a").replace("stroke-width='1.6'", "stroke-width='3.2'")]
    n = int(w / 18)
    for k in range(n):
        x, y = at((k + .5) / n)
        out.append("<path d='M%.1f %.1f l-3 7 M%.1f %.1f l3 7' stroke='#c4c27a' stroke-width='1.2'/>" % (x, y, x, y))
    for i, t in enumerate(ts):
        x, y = at(t)
        out.append(_ba_sampian(x, y + 1, i, sway, s))
    return "".join(out)


def _ba_gate():
    """One half of a split temple gate in grey stone, stepped and carved (viewBox 200 x 520)."""
    out = []
    steps = ((150, 0), (136, 70), (120, 140), (104, 205), (88, 265), (72, 320), (56, 370), (40, 410))
    for w, h in steps:
        y = 520 - h - 110
        out.append("<rect x='0' y='%d' width='%d' height='112' fill='#a8553a'/>" % (y, w))
        out.append("".join("<path d='M0 %d H%d' stroke='#8e4430' stroke-width='1'/>" % (yy, w) for yy in range(y + 14, y + 112, 12)))
        out.append("<rect x='0' y='%d' width='%d' height='8' fill='#8a887c'/>" % (y, w + 6))
        out.append("<rect x='%d' y='%d' width='8' height='112' fill='#6a3424'/>" % (w - 8, y))
        out.append("<g fill='#8a887c'>" + "".join("<rect x='%d' y='%d' width='10' height='14' rx='2'/>" % (x, y + 40) for x in range(12, w - 18, 22)) + "</g>")
    out.append("<path d='M8 94 l12 -20 l12 20z' fill='#8a887c'/>")
    out.append("<g fill='#3f7a34'>" + "".join("<path d='M%d %d c6 -8 14 -8 18 0 c-6 4 -12 4 -18 0z'/>" % (x, y) for x, y in ((20, 200), (60, 330), (100, 430), (16, 470), (130, 490))) + "</g>")
    return "".join(out)


def _ba_terrace():
    """Rice terraces stepping down, one 120 x 60 repeat."""
    return (W + " width='120' height='60' viewBox='0 0 120 60'>"
            "<path d='M0 18 Q30 12 60 18 T120 18 V60 H0Z' fill='#7ab84a'/>"
            "<path d='M0 32 Q30 26 60 32 T120 32 V60 H0Z' fill='#5f9a3a'/>"
            "<path d='M0 46 Q30 40 60 46 T120 46 V60 H0Z' fill='#4f8a34'/>"
            "<path d='M0 18 Q30 12 60 18 T120 18 M0 32 Q30 26 60 32 T120 32 M0 46 Q30 40 60 46 T120 46' fill='none' stroke='#3f6a2a' stroke-width='1.2'/>"
            + "".join("<path d='M%d %d v-4' stroke='#3f7a2a' stroke-width='1'/>" % (x, y) for x, y in ((10, 26), (34, 24), (58, 26), (86, 25), (104, 40), (22, 40), (70, 41), (44, 54), (96, 55)))
            + "</svg>")


def _ba_wall():
    weave = "".join("<path d='M%d %d h20 M%d %d v20' stroke='#c2a878' stroke-width='4' opacity='.1'/>" % (x, y, x + 30, y - 10)
                    for x in range(0, 420, 40) for y in range(10, 420, 40))
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.014' numOctaves='3' seed='23'/>"
            "<feColorMatrix values='0 0 0 0 .70  0 0 0 0 .58  0 0 0 0 .40  0 0 0 .9 -.32'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.36'/>" + weave + "</svg>")


def _ba_petal(rot):
    return _th_flower(0, 0, .7, rot)


def _bali():
    css = (_frame_css("ba", "#efe2c8", _uri(_ba_wall()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;bottom:52px;width:min(170px,calc(var(--m) - 30px));height:auto;max-height:calc(100vh - 340px)}"
           ".ps-cbg-v.l{left:0;transform:scaleX(-1)}.ps-cbg-v.r{right:0}"
           ".ps-cbg-terr{position:absolute;bottom:0;height:60px;width:calc(var(--m) - 24px);background:" + _uri(_ba_terrace()) + ";background-size:120px 60px}"
           ".ps-cbg-terr.l{left:0}.ps-cbg-terr.r{right:0}"
           ".ps-sw{animation:psSwayB 5s ease-in-out infinite}"
           "@keyframes psSwayB{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 200 520" width="200" height="520" preserveAspectRatio="xMinYMax meet">%s</svg>'
    line = _ba_penjor(320, 50, (0.1, 0.28, 0.46, 0.64, 0.82))
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _ba_gate()) + v % ("r", _ba_gate())
            + '<div class="ps-cbg-terr l"></div><div class="ps-cbg-terr r"></div>' + _falling(_ba_petal, 97, 10) + '</div>')
    return css, html


def _ba_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 90' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _ba_penjor(560, 24, (0.07, 0.21, 0.36, 0.5, 0.64, 0.79, 0.93), s=.8))
    div = _uri(W + " viewBox='0 0 200 64'>" + _ba_penjor(200, 14, (0.25, 0.5, 0.75), sway=False, s=.7) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayBp 5s ease-in-out infinite}"
            "@keyframes psSwayBp{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}")
    return _phone_css("ba", 100, div, 150, 48, sway), band


BACKDROPS.update({"ba": _bali})
PHONES.update({"ba": _ba_phone})


# Mexico (9 Dec 2026): a pink plaster wall, papel picado swaying on a string across the top, a Talavera-tiled pillar
# with a potted agave down each side, marigolds (cempasuchil) at the foot, marigold petals drifting.
MX_COLS = ("#e4337a", "#f2a516", "#2fa0b0", "#7ab83a", "#7a4ab0", "#e85a3a")


def _mx_flag(x, y, i, sway=True, s=1.0):
    """A cut-paper banner: a coloured sheet with a scalloped foot and cut-out flowers and diamonds."""
    c = MX_COLS[i % 6]
    g = ("<path d='M-14 0 H14 V26 l-3.5 4 l-3.5 -4 l-3.5 4 l-3.5 -4 l-3.5 4 l-3.5 -4 l-3.5 4 l-3.5 -4Z' fill='%s'/>"
         "<g fill='#fff6ea' opacity='.85'><circle cx='0' cy='11' r='4'/><circle cx='0' cy='11' r='1.6' fill='%s'/>"
         "<path d='M-9 5 l2 3 l-2 3 l-2 -3z M9 5 l2 3 l-2 3 l-2 -3z M-9 19 l2 3 l-2 3 l-2 -3z M9 19 l2 3 l-2 3 l-2 -3z'/>"
         "<path d='M-5 21 h10 v2 h-10z'/></g>" % (c, c))
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * .9, body)


def _mx_string(w, sag, n, sway=True, y0=8, s=1.0):
    path, at = _curve(w, sag, y0)
    out = [path.replace("#6b6255", "#5a3a3a")]
    for i in range(n):
        x, y = at((i + .5) / n)
        out.append(_mx_flag(x, y, i, sway, s))
    return "".join(out)


def _mx_pillar():
    """A Talavera-tiled pillar with a clay pot of agave on top and marigolds at its foot (viewBox 200 x 520)."""
    t = ""
    for row in range(10):
        for col in range(3):
            x, y = 20 + col * 40, 200 + row * 32
            t += ("<rect x='%d' y='%d' width='40' height='32' fill='#fbf6ec' stroke='#d8cbb0' stroke-width='.8'/>"
                  "<circle cx='%d' cy='%d' r='5' fill='#1f5fa0'/><circle cx='%d' cy='%d' r='2' fill='#f2a516'/>"
                  "<path d='M%d %d q5 -6 10 0 M%d %d q5 6 10 0' stroke='#1f5fa0' stroke-width='1.6' fill='none'/>"
                  % (x, y, x + 20, y + 16, x + 20, y + 16, x + 2, y + 6, x + 28, y + 26))
    out = [t, "<rect x='14' y='188' width='132' height='14' fill='#c86a3a'/>",
           "<path d='M40 188 L48 140 H112 L120 188Z' fill='#b85a2e'/><rect x='44' y='136' width='72' height='8' rx='3' fill='#c86a3a'/>"]
    for a in (-46, -30, -14, 0, 14, 30, 46):
        out.append("<path d='M80 138 C%d %d %d %d %d %d C%d %d %d %d 80 138Z' fill='%s'/>"
                   % (80 + a * .3 - 5, 110, 80 + a * .9, 70, 80 + a * 1.3, 40 + abs(a) * .6, 80 + a * 1.1, 76, 80 + a * .3 + 5, 110,
                      ("#5a8a6a", "#6a9a7a")[abs(a) // 14 % 2]))
    return "".join(out)


def _mx_marigold(x, y, s=1.0):
    return ("<g transform='translate(%.1f %.1f) scale(%.2f)'><circle r='8' fill='#f29a16'/><circle r='5.4' fill='#f5b42a'/>"
            "<circle r='2.6' fill='#d97a0e'/></g>" % (x, y, s))


def _mx_foot():
    """A row of marigolds with leaves, one 96 x 50 repeat."""
    return (W + " width='96' height='50' viewBox='0 0 96 50'>"
            "<path d='M0 40 Q24 30 48 40 T96 40 V50 H0Z' fill='#4f7a3a'/>"
            + _mx_marigold(16, 30) + _mx_marigold(40, 36, .8) + _mx_marigold(64, 28, 1.1) + _mx_marigold(86, 36, .8) + "</svg>")


def _mx_wall():
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.012' numOctaves='3' seed='31'/>"
            "<feColorMatrix values='0 0 0 0 .82  0 0 0 0 .46  0 0 0 0 .52  0 0 0 .9 -.32'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.34'/></svg>")


def _mx_petal(rot):
    return ("<g transform='rotate(%d)'><path d='M0 -6 C4 -4 4 4 0 6 C-4 4 -4 -4 0 -6Z' fill='#f5a51e'/></g>" % rot)


def _mexico():
    css = (_frame_css("mx", "#f6d3cf", _uri(_mx_wall()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;bottom:40px;width:min(170px,calc(var(--m) - 30px));height:auto;max-height:calc(100vh - 340px)}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-cbg-mari{position:absolute;bottom:0;height:50px;width:calc(var(--m) - 24px);background:" + _uri(_mx_foot()) + ";background-size:96px 50px}"
           ".ps-cbg-mari.l{left:0}.ps-cbg-mari.r{right:0}"
           ".ps-sw{animation:psSwayM 3.6s ease-in-out infinite}"
           "@keyframes psSwayM{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 200 520" width="200" height="520" preserveAspectRatio="xMinYMax meet">%s</svg>'
    line = _mx_string(320, 40, 9)
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _mx_pillar()) + v % ("r", _mx_pillar())
            + '<div class="ps-cbg-mari l"></div><div class="ps-cbg-mari r"></div>' + _falling(_mx_petal, 103, 12) + '</div>')
    return css, html


def _mx_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 70' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _mx_string(560, 18, 15, s=.9))
    div = _uri(W + " viewBox='0 0 200 54'>" + _mx_string(200, 10, 5, sway=False, s=.75) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayMp 3.6s ease-in-out infinite}"
            "@keyframes psSwayMp{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}")
    return _phone_css("mx", 80, div, 150, 40, sway), band


BACKDROPS.update({"mx": _mexico})
PHONES.update({"mx": _mx_phone})


# ---------- Europe: luggage tags on a string, a stack of old suitcases, cobblestones, drifting tickets ----------
EU_COLS = ("#b8483a", "#2a5a8a", "#e9b13a", "#3a7a6a", "#c8703a", "#6a4a8a")


def _eu_tag(x, y, i, sway=True, s=1.0):
    """A paper luggage tag hanging by its string: a card with clipped top corners, a ringed eyelet and blank lines."""
    c = EU_COLS[i % 6]
    g = ("<path d='M0 0 V8' stroke='#6b6255' stroke-width='1.2'/>"
         "<path d='M-8 8 H8 L12 13 V40 H-12 V13Z' fill='%s'/>"
         "<circle cx='0' cy='14' r='2.8' fill='#fbf6ea'/><circle cx='0' cy='14' r='1.4' fill='%s'/>"
         "<g fill='#fbf6ea' opacity='.75'><rect x='-8' y='22' width='16' height='1.6'/><rect x='-8' y='27' width='12' height='1.6'/>"
         "<rect x='-8' y='32' width='14' height='1.6'/></g>" % (c, c))
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * .8, body)


def _eu_string(w, sag, n, sway=True, y0=8, s=1.0):
    path, at = _curve(w, sag, y0)
    out = [path]
    for i in range(n):
        x, y = at((i + .5) / n)
        out.append(_eu_tag(x, y, i, sway, s))
    return "".join(out)


def _eu_case(x, y, w, h, col, dark, handle=True):
    r = ("<rect x='%d' y='%d' width='%d' height='%d' rx='5' fill='%s'/>" % (x, y, w, h, col)
         + "<rect x='%d' y='%d' width='%d' height='%d' rx='4' fill='none' stroke='%s' stroke-width='1.6'/>" % (x + 4, y + 4, w - 8, h - 8, dark)
         + "".join("<rect x='%d' y='%d' width='7' height='%d' fill='%s'/>" % (xx, y, h, dark) for xx in (x + w // 4, x + 3 * w // 4 - 7))
         + "".join("<rect x='%d' y='%d' width='7' height='5' fill='#e9c84a'/>" % (xx, y + 6) for xx in (x + w // 4, x + 3 * w // 4 - 7))
         + "<path d='M%d %d h%d M%d %d h%d M%d %d h%d M%d %d h%d' stroke='#e9c84a' stroke-width='3'/>"
         % (x, y + 2, 6, x + w - 6, y + 2, 6, x, y + h - 2, 6, x + w - 6, y + h - 2, 6))
    if handle:
        r += "<path d='M%d %d v-9 h%d v9' stroke='%s' stroke-width='4' fill='none'/>" % (x + w // 2 - 14, y, 28, dark)
    return r


def _eu_stack():
    """Old leather suitcases stacked on a cobbled floor, a hatbox on top and a tag hanging off the middle one
    (viewBox 200 x 520)."""
    return (_eu_case(10, 430, 180, 84, "#8a4a2e", "#5a2e1c", False) + _eu_case(24, 352, 150, 76, "#2a5a8a", "#1c3e62")
            + _eu_case(34, 286, 128, 64, "#b8483a", "#7a2e26") + _eu_case(48, 232, 98, 52, "#3a7a6a", "#285a4e")
            + "<ellipse cx='98' cy='214' rx='38' ry='8' fill='#c8a06a'/><rect x='60' y='190' width='76' height='24' fill='#e2c48a'/>"
            "<ellipse cx='98' cy='190' rx='38' ry='8' fill='#ecd4a0'/><rect x='60' y='200' width='76' height='3' fill='#b8483a'/>"
            + _eu_tag(150, 362, 2, False, 1.1))


def _eu_cobbles():
    """A row of cobblestone fans, one 88 x 50 repeat."""
    out = [W + " width='88' height='50' viewBox='0 0 88 50'><rect width='88' height='50' fill='#9a9488'/>"]
    for cx in (0, 44, 88):
        for r in (14, 26, 38, 50):
            n = r // 4
            for k in range(n):
                import math
                a = math.pi * (k + .5) / n
                x, y = cx - r * math.cos(a) * .92, 50 - r * math.sin(a) * .92
                out.append("<rect x='%.1f' y='%.1f' width='7' height='6' rx='1.6' fill='%s' transform='rotate(%d %.1f %.1f)'/>"
                           % (x - 3.5, y - 3, ("#b8b0a2", "#aca496", "#c2baac")[k % 3], 90 - math.degrees(a), x, y))
    return "".join(out) + "</svg>"


def _eu_ticket(rot):
    return ("<g transform='rotate(%d)'><rect x='-9' y='-5' width='18' height='10' rx='1.5' fill='#f2e2b8'/>"
            "<path d='M3 -5 V5' stroke='#b8483a' stroke-width='1' stroke-dasharray='1.4 1.4'/>"
            "<rect x='-7' y='-2' width='7' height='1.2' fill='#2a5a8a'/><rect x='-7' y='1' width='5' height='1.2' fill='#2a5a8a'/></g>" % rot)


def _europe():
    css = (_frame_css("eu", "#ece6da", _uri(_wall(61, (.66, .6, .52), .4)))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;bottom:44px;width:min(170px,calc(var(--m) - 30px));height:auto;max-height:calc(100vh - 340px)}"
           ".ps-cbg-v.l{left:6px}.ps-cbg-v.r{right:6px;transform:scaleX(-1)}"
           ".ps-cbg-cob{position:absolute;bottom:0;height:50px;width:calc(var(--m) - 24px);background:" + _uri(_eu_cobbles()) + ";background-size:88px 50px}"
           ".ps-cbg-cob.l{left:0}.ps-cbg-cob.r{right:0}"
           ".ps-sw{animation:psSwayE 3.8s ease-in-out infinite}"
           "@keyframes psSwayE{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 200 520" width="200" height="520" preserveAspectRatio="xMinYMax meet">%s</svg>'
    line = _eu_string(320, 40, 8)
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _eu_stack()) + v % ("r", _eu_stack())
            + '<div class="ps-cbg-cob l"></div><div class="ps-cbg-cob r"></div>' + _falling(_eu_ticket, 67, 10) + '</div>')
    return css, html


def _eu_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 70' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _eu_string(560, 18, 13, s=.9))
    div = _uri(W + " viewBox='0 0 200 54'>" + _eu_string(200, 10, 4, sway=False, s=.8) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayEp 3.8s ease-in-out infinite}"
            "@keyframes psSwayEp{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}")
    return _phone_css("eu", 80, div, 140, 40, sway), band


BACKDROPS.update({"eu": _europe})
PHONES.update({"eu": _eu_phone})


# ---------- Malaysia (10 Dec 2026): woven ketupat on a string, hibiscus branches, a Peranakan tile skirting, a cream wall
# with faint songket diamonds; hibiscus (bunga raya) petals drifting ----------
def _my_ketupat(x, y, i, sway=True, s=1.0):
    """A woven palm-leaf ketupat: a green diamond with a criss-cross weave and two leaf tails, on a short cord."""
    g = "<path d='M0 0 V12' stroke='#b89a5a' stroke-width='1'/>"
    g += "<path d='M0 12 L14 28 L0 44 L-14 28Z' fill='%s' stroke='#4f7a2a' stroke-width='1'/>" % ("#9cc44a", "#b5d35a", "#8ab43e")[i % 3]
    g += "<g stroke='#5f8a2e' stroke-width='.9' opacity='.8'>%s</g>" % "".join(
        "<path d='M%.1f %.1f l14 16'/><path d='M%.1f %.1f l-14 16'/>" % (-14 + k * 7 / 2, 28 - k * 8 / 2, 14 - k * 7 / 2, 28 - k * 8 / 2) for k in (1, 2, 3))
    g += "<path d='M0 44 Q-4 54 -10 60 M0 44 Q4 56 8 64' stroke='#7aa83a' stroke-width='2.4' fill='none' stroke-linecap='round'/>"
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * 1.1, body)


def _my_string(w, sag, ts, sway=True, y0=8, s=1.0):
    path, at = _curve(w, sag, y0)
    out = [path.replace("#6b6255", "#b89a5a").replace("stroke-width='1.6'", "stroke-width='2'")]
    n = int(w / 14)
    for k in range(n):
        x, y = at((k + .5) / n)
        out.append("<circle cx='%.1f' cy='%.1f' r='2.2' fill='%s'/>" % (x, y, ("#d8352a", "#f2c94c", "#2f8a7a")[k % 3]))
    for i, t in enumerate(ts):
        x, y = at(t)
        out.append(_my_ketupat(x, y + 2, i, sway, s))
    return "".join(out)


def _my_hibiscus(x, y, s=1.0, rot=0):
    """A red hibiscus: five broad petals, a darker heart and a long stamen column with a yellow tip."""
    pet = "".join("<path d='M0 0 C-9 -6 -9 -18 0 -20 C9 -18 9 -6 0 0Z' transform='rotate(%d)'/>" % a for a in range(0, 360, 72))
    return ("<g transform='translate(%.1f %.1f) rotate(%d) scale(%.2f)'><g fill='#e0303a' stroke='#b8242c' stroke-width='.8'>%s</g>"
            "<circle r='4' fill='#8a1420'/><path d='M0 0 L10 -14' stroke='#f3d0a0' stroke-width='1.6'/>"
            "<circle cx='10.5' cy='-14.5' r='2' fill='#f2c94c'/></g>" % (x, y, rot, s, pet))


def _my_branch():
    """A hibiscus branch reaching in and down: a woody stem, toothed glossy leaves and red flowers (viewBox 260 x 520)."""
    import random
    rnd = random.Random(31)
    out = ["<path d='M0 24 C70 30 120 80 118 150 C116 220 98 280 118 350 C130 400 122 450 108 512' fill='none' stroke='#6a5a3a' stroke-width='6' stroke-linecap='round'/>",
           "<path d='M118 150 C160 160 192 196 198 240 M114 320 C158 326 186 360 190 400' fill='none' stroke='#6a5a3a' stroke-width='4' stroke-linecap='round'/>"]
    for x, y, a in ((60, 36, 25), (84, 50, -30), (126, 126, 15), (112, 176, 160), (190, 226, 50), (200, 250, 120), (118, 270, 165),
                    (126, 334, 20), (180, 384, 55), (194, 398, 125), (112, 430, 170), (120, 480, 25), (104, 500, 150)):
        out.append("<path d='M0 0 C8 -10 30 -12 42 0 C30 12 8 10 0 0Z' fill='%s' transform='translate(%d %d) rotate(%d)'/>"
                   "<path d='M0 0 H40' stroke='#2f5a2a' stroke-width='.8' transform='translate(%d %d) rotate(%d)'/>"
                   % (rnd.choice(("#2f6a2f", "#3f7a38", "#2a5e2c")), x, y, a, x, y, a))
    for cx, cy in ((98, 58), (196, 212), (150, 300), (190, 372), (118, 452)):
        out.append(_my_hibiscus(cx + rnd.randint(-8, 8), cy + rnd.randint(-8, 8), rnd.uniform(.95, 1.2), rnd.randint(0, 72)))
    return "".join(out)


def _my_tiles():
    """Peranakan floor tiles, one 60 x 60 repeat: a pink four-petal flower on cream with teal corners."""
    return (W + " width='60' height='60' viewBox='0 0 60 60'>"
            "<rect width='60' height='60' fill='#f6ecd8'/><rect x='.5' y='.5' width='59' height='59' fill='none' stroke='#2f8a7a' stroke-width='1'/>"
            "<g fill='#2f8a7a'><path d='M0 0 H14 Q8 8 0 14Z'/><path d='M60 0 H46 Q52 8 60 14Z'/><path d='M0 60 H14 Q8 52 0 46Z'/><path d='M60 60 H46 Q52 52 60 46Z'/></g>"
            "<g fill='#e27a9a'>" + "".join("<path d='M30 30 C24 22 26 14 30 12 C34 14 36 22 30 30Z' transform='rotate(%d 30 30)'/>" % a for a in (0, 90, 180, 270)) + "</g>"
            "<g fill='#f2c94c'>" + "".join("<circle cx='%d' cy='%d' r='2.4'/>" % p for p in ((30, 8), (52, 30), (30, 52), (8, 30))) + "</g>"
            "<circle cx='30' cy='30' r='4' fill='#d8352a'/></svg>")


def _my_wall():
    dia = "".join("<path d='M%d %d l12 -14 l12 14 l-12 14z M%d %d l5 -6 l5 6 l-5 6z' fill='none' stroke='#c9a24a' stroke-width='1' opacity='.32'/>"
                  % (x, y, x + 7, y) for x in range(0, 420, 70) for y in range(35, 420, 70))
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.013' numOctaves='3' seed='17'/>"
            "<feColorMatrix values='0 0 0 0 .80  0 0 0 0 .62  0 0 0 0 .38  0 0 0 .9 -.32'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.34'/>" + dia + "</svg>")


def _my_petal(rot):
    return ("<g transform='rotate(%d)'><path d='M0 7 C-7 2 -7 -8 0 -10 C7 -8 7 2 0 7Z' fill='#e0303a' stroke='#b8242c' stroke-width='.7'/></g>" % rot)


def _malaysia():
    css = (_frame_css("my", "#f8ecd6", _uri(_my_wall()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:300px;width:min(250px,calc(var(--m) - 10px));height:auto;max-height:calc(100vh - 380px)}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-cbg-tiles{position:absolute;bottom:0;height:60px;width:calc(var(--m) - 24px);background:" + _uri(_my_tiles()) + ";background-size:60px 60px}"
           ".ps-cbg-tiles.l{left:0}.ps-cbg-tiles.r{right:0}"
           ".ps-sw{animation:psSwayM 4.6s ease-in-out infinite}"
           "@keyframes psSwayM{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 260 520" width="260" height="520" preserveAspectRatio="xMinYMin meet">%s</svg>'
    line = _my_string(320, 56, (0.12, 0.31, 0.5, 0.69, 0.88))
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _my_branch()) + v % ("r", _my_branch())
            + '<div class="ps-cbg-tiles l"></div><div class="ps-cbg-tiles r"></div>' + _falling(_my_petal, 89, 12) + '</div>')
    return css, html


def _my_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 100' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _my_string(560, 28, (0.07, 0.21, 0.36, 0.5, 0.64, 0.79, 0.93), s=.85))
    div = _uri(W + " viewBox='0 0 200 70'>" + _my_string(200, 16, (0.25, 0.5, 0.75), sway=False, s=.72) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayMp 4.6s ease-in-out infinite}"
            "@keyframes psSwayMp{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}")
    return _phone_css("my", 110, div, 150, 52, sway), band


BACKDROPS.update({"my": _malaysia})
PHONES.update({"my": _my_phone})


# ---------- Maldives (10 Dec 2026): cowrie shells and turquoise glass floats on a fishing line, a palm frond down each side,
# a turquoise wave band at the foot, sun-bleached sand with faint ripples; small reef fish drifting ----------
def _mv_shell(x, y, i, sway=True, s=1.0):
    """A cowrie shell or a glass float hanging on a short cord, by turn."""
    g = "<path d='M0 0 V10' stroke='#a88a5a' stroke-width='1'/>"
    if i % 2 == 0:
        g += ("<ellipse cx='0' cy='22' rx='9' ry='13' fill='#f6ead2' stroke='#c9a87a' stroke-width='1'/>"
              "<path d='M0 12 V32' stroke='#8a6a4a' stroke-width='1.4'/>"
              + "".join("<path d='M-2.5 %d h5' stroke='#8a6a4a' stroke-width='.9'/>" % yy for yy in range(15, 31, 3))
              + "<ellipse cx='-4' cy='18' rx='2.5' ry='4' fill='#fff' opacity='.6'/>")
    else:
        g += ("<circle cx='0' cy='22' r='11' fill='%s' opacity='.9' stroke='#1f7f86' stroke-width='1'/>"
              "<path d='M-11 22 h22 M0 11 v22' stroke='#c9a87a' stroke-width='1.2'/>"
              "<circle cx='-4' cy='17' r='3' fill='#fff' opacity='.55'/>" % ("#3fc9c0", "#5ab8e0")[(i // 2) % 2])
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * 1.1, body)


def _mv_string(w, sag, ts, sway=True, y0=8, s=1.0):
    path, at = _curve(w, sag, y0)
    out = [path.replace("#6b6255", "#a88a5a").replace("stroke-width='1.6'", "stroke-width='2'")]
    for i, t in enumerate(ts):
        x, y = at(t)
        out.append(_mv_shell(x, y + 2, i, sway, s))
    return "".join(out)


def _mv_frond():
    """A coconut palm frond reaching in and down: a curved rib with long leaflets (viewBox 260 x 520)."""
    import random
    rnd = random.Random(47)
    out = ["<path d='M0 20 C90 40 150 120 160 230 C168 320 150 420 120 512' fill='none' stroke='#7a6a3a' stroke-width='5' stroke-linecap='round'/>"]
    for k in range(34):
        t = k / 33.0
        # point on the rib (rough cubic)
        x = (1 - t) ** 3 * 0 + 3 * (1 - t) ** 2 * t * 90 + 3 * (1 - t) * t * t * 150 + t ** 3 * 160 if t < .5 else 160 - (t - .5) * 80
        y = 20 + t * 480
        for side in (-1, 1):
            ln = 70 + rnd.randint(-12, 14) - abs(t - .4) * 50
            a = 40 + side * 50 + rnd.randint(-8, 8)
            out.append("<path d='M0 0 Q%.1f -6 %.1f 0 Q%.1f 4 0 0Z' fill='%s' transform='translate(%.1f %.1f) rotate(%d)'/>"
                       % (ln / 2, ln, ln / 2, rnd.choice(("#3f8a3a", "#4f9a42", "#357a34")), x, y, a))
    return "".join(out)


def _mv_waves():
    """A turquoise wave band, one 80 x 60 repeat."""
    return (W + " width='80' height='60' viewBox='0 0 80 60'>"
            "<rect width='80' height='60' fill='#3fc9c0'/>"
            "<path d='M0 18 Q20 6 40 18 T80 18 V60 H0Z' fill='#1fa3b0'/>"
            "<path d='M0 36 Q20 24 40 36 T80 36 V60 H0Z' fill='#16808f'/>"
            "<path d='M0 18 Q20 6 40 18 T80 18' fill='none' stroke='#e8fbf6' stroke-width='2.2'/>"
            "<path d='M0 36 Q20 24 40 36 T80 36' fill='none' stroke='#bff3ea' stroke-width='1.6' opacity='.8'/></svg>")


def _mv_wall():
    rip = "".join("<path d='M%d %d q15 -6 30 0 t30 0' fill='none' stroke='#c9a87a' stroke-width='1' opacity='.28'/>"
                  % (x, y) for x in range(-20, 420, 84) for y in range(30, 420, 42))
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.02' numOctaves='3' seed='23'/>"
            "<feColorMatrix values='0 0 0 0 .82  0 0 0 0 .72  0 0 0 0 .55  0 0 0 .9 -.34'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.3'/>" + rip + "</svg>")


def _mv_fish(rot):
    return ("<g transform='rotate(%d)'><path d='M-8 0 Q-2 -6 6 0 Q-2 6 -8 0Z M6 0 L11 -4 L11 4Z' fill='#2fb0b8' stroke='#1f7f86' stroke-width='.6'/>"
            "<circle cx='-4' cy='-1' r='.9' fill='#0f3f46'/></g>" % rot)


def _maldives():
    css = (_frame_css("mv", "#f6efe0", _uri(_mv_wall()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:300px;width:min(250px,calc(var(--m) - 10px));height:auto;max-height:calc(100vh - 380px)}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-cbg-tiles{position:absolute;bottom:0;height:60px;width:calc(var(--m) - 24px);background:" + _uri(_mv_waves()) + ";background-size:80px 60px}"
           ".ps-cbg-tiles.l{left:0}.ps-cbg-tiles.r{right:0}"
           ".ps-sw{animation:psSwayMv 4.8s ease-in-out infinite}"
           "@keyframes psSwayMv{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 260 520" width="260" height="520" preserveAspectRatio="xMinYMin meet">%s</svg>'
    line = _mv_string(320, 56, (0.12, 0.31, 0.5, 0.69, 0.88))
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _mv_frond()) + v % ("r", _mv_frond())
            + '<div class="ps-cbg-tiles l"></div><div class="ps-cbg-tiles r"></div>' + _falling(_mv_fish, 97, 10) + '</div>')
    return css, html


def _mv_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 100' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _mv_string(560, 28, (0.07, 0.21, 0.36, 0.5, 0.64, 0.79, 0.93), s=.85))
    div = _uri(W + " viewBox='0 0 200 70'>" + _mv_string(200, 16, (0.25, 0.5, 0.75), sway=False, s=.72) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayMvp 4.8s ease-in-out infinite}"
            "@keyframes psSwayMvp{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}")
    return _phone_css("mv", 110, div, 150, 52, sway), band


BACKDROPS.update({"mv": _maldives})
PHONES.update({"mv": _mv_phone})


# ---------- Singapore (10 Dec 2026): orchids on a string, an orchid spray down each side, a shophouse five-foot-way tile
# band at the foot, a pastel wall with faint fretwork; orchid petals drifting ----------
def _sg_orchid(x, y, i, sway=True, s=1.0):
    """A purple orchid hanging on a short stem: two side petals, a top sepal, a lip and a yellow throat."""
    c1, c2 = (("#a04ab8", "#d79ae0"), ("#c0569a", "#ef9ac8"), ("#8a4ac8", "#c8a0f0"))[i % 3]
    g = "<path d='M0 0 V12' stroke='#5a7a3a' stroke-width='1.2'/>"
    g += "<g transform='translate(0 24)'>"
    g += "<ellipse cx='-9' cy='-2' rx='9' ry='6' fill='%s' transform='rotate(-20 -9 -2)'/><ellipse cx='9' cy='-2' rx='9' ry='6' fill='%s' transform='rotate(20 9 -2)'/>" % (c2, c2)
    g += "<ellipse cx='0' cy='-10' rx='5' ry='8' fill='%s'/>" % c2
    g += "<path d='M-7 2 Q0 16 7 2 Q0 6 -7 2Z' fill='%s'/><circle cx='0' cy='2' r='2.4' fill='#f2c94c'/></g>" % c1
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * 1.1, body)


def _sg_string(w, sag, ts, sway=True, y0=8, s=1.0):
    path, at = _curve(w, sag, y0)
    out = [path.replace("#6b6255", "#5a7a3a").replace("stroke-width='1.6'", "stroke-width='2'")]
    n = int(w / 16)
    for k in range(n):
        x, y = at((k + .5) / n)
        out.append("<ellipse cx='%.1f' cy='%.1f' rx='3' ry='1.6' fill='#4f8a3a' transform='rotate(%d %.1f %.1f)'/>" % (x, y, (-30, 30)[k % 2], x, y))
    for i, t in enumerate(ts):
        x, y = at(t)
        out.append(_sg_orchid(x, y + 2, i, sway, s))
    return "".join(out)


def _sg_spray():
    """An orchid spray reaching in and down: a bending stem with flowers and long strap leaves (viewBox 260 x 520)."""
    import random
    rnd = random.Random(53)
    out = ["<path d='M0 30 C80 36 140 90 150 170 C160 260 130 340 140 420 C146 470 132 500 120 512' fill='none' stroke='#5a7a3a' stroke-width='4' stroke-linecap='round'/>"]
    for x, y, a in ((20, 40, 10), (40, 46, -20), (8, 70, 40), (30, 90, 60), (60, 60, 30)):
        out.append("<path d='M0 0 C20 -8 80 -8 110 6 C80 2 20 6 0 0Z' fill='%s' transform='translate(%d %d) rotate(%d)'/>" % (rnd.choice(("#2f6a2f", "#3f7a38")), x, y, a))
    for k, (cx, cy) in enumerate(((96, 80), (132, 130), (150, 190), (148, 250), (138, 310), (136, 370), (140, 430), (128, 490))):
        out.append(_sg_orchid(cx + rnd.randint(-6, 6), cy - 24, k, False, rnd.uniform(1.4, 1.8)))
    return "".join(out)


def _sg_tiles():
    """Five-foot-way tiles, one 60 x 60 repeat: green and cream with a white star and red dots."""
    return (W + " width='60' height='60' viewBox='0 0 60 60'>"
            "<rect width='60' height='60' fill='#f6ecd8'/>"
            "<g fill='#3f8a6a'><path d='M0 0 H30 L0 30Z'/><path d='M60 60 H30 L60 30Z'/><path d='M60 0 V30 L30 0Z'/><path d='M0 60 V30 L30 60Z'/></g>"
            "<path d='M30 14 L34 26 L46 30 L34 34 L30 46 L26 34 L14 30 L26 26Z' fill='#fff'/>"
            "<circle cx='30' cy='30' r='3.4' fill='#d8352a'/></svg>")


def _sg_wall():
    fret = "".join("<path d='M%d %d h20 v20 h-14 v-8 h8' fill='none' stroke='#c99a7a' stroke-width='1.2' opacity='.3'/>"
                   % (x, y) for x in range(10, 420, 60) for y in range(10, 420, 60))
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.015' numOctaves='3' seed='29'/>"
            "<feColorMatrix values='0 0 0 0 .86  0 0 0 0 .66  0 0 0 0 .62  0 0 0 .9 -.34'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.3'/>" + fret + "</svg>")


def _sg_petal(rot):
    return ("<g transform='rotate(%d)'><ellipse cx='0' cy='0' rx='5' ry='8' fill='#c06ad0' stroke='#9a4ab0' stroke-width='.6'/>"
            "<ellipse cx='-1' cy='-2' rx='1.6' ry='3' fill='#fff' opacity='.4'/></g>" % rot)


def _singapore():
    css = (_frame_css("sg", "#f8ece6", _uri(_sg_wall()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:300px;width:min(250px,calc(var(--m) - 10px));height:auto;max-height:calc(100vh - 380px)}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-cbg-tiles{position:absolute;bottom:0;height:60px;width:calc(var(--m) - 24px);background:" + _uri(_sg_tiles()) + ";background-size:60px 60px}"
           ".ps-cbg-tiles.l{left:0}.ps-cbg-tiles.r{right:0}"
           ".ps-sw{animation:psSwaySg 4.4s ease-in-out infinite}"
           "@keyframes psSwaySg{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 260 520" width="260" height="520" preserveAspectRatio="xMinYMin meet">%s</svg>'
    line = _sg_string(320, 56, (0.12, 0.31, 0.5, 0.69, 0.88))
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _sg_spray()) + v % ("r", _sg_spray())
            + '<div class="ps-cbg-tiles l"></div><div class="ps-cbg-tiles r"></div>' + _falling(_sg_petal, 71, 11) + '</div>')
    return css, html


def _sg_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 100' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _sg_string(560, 28, (0.07, 0.21, 0.36, 0.5, 0.64, 0.79, 0.93), s=.95))
    div = _uri(W + " viewBox='0 0 200 70'>" + _sg_string(200, 16, (0.25, 0.5, 0.75), sway=False, s=.85) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwaySgp 4.4s ease-in-out infinite}"
            "@keyframes psSwaySgp{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}")
    return _phone_css("sg", 110, div, 150, 52, sway), band


BACKDROPS.update({"sg": _singapore})
PHONES.update({"sg": _sg_phone})


def _ae_lantern(x, y, i, sway=True, s=1.0):
    """A brass lantern (fanoos) on a short chain: a domed cap, a pierced body with a warm glow, a finial below."""
    c = ("#c9963a", "#b8862e", "#d6a64a")[i % 3]
    g = "<path d='M0 0 V10' stroke='#7a6a4a' stroke-width='1.2'/>"
    g += "<g transform='translate(0 10)'>"
    g += "<path d='M-6 4 Q0 -4 6 4Z' fill='%s'/><circle cx='0' cy='-1' r='1.6' fill='%s'/>" % (c, c)
    g += "<path d='M-8 4 H8 L10 22 L0 30 L-10 22Z' fill='#ffcf7a' opacity='.9'/>"
    g += "<path d='M-8 4 H8 L10 22 L0 30 L-10 22Z' fill='none' stroke='%s' stroke-width='2'/>" % c
    g += "<path d='M0 4 V30 M-9 13 H9' stroke='%s' stroke-width='1.2'/>" % c
    g += "<circle cx='-4.5' cy='9' r='1.2' fill='%s'/><circle cx='4.5' cy='9' r='1.2' fill='%s'/>" % (c, c)
    g += "<path d='M0 30 V36' stroke='%s' stroke-width='1.6'/><circle cx='0' cy='37' r='1.6' fill='%s'/></g>" % (c, c)
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * 1.1, body)


def _ae_string(w, sag, ts, sway=True, y0=8, s=1.0):
    path, at = _curve(w, sag, y0)
    out = [path.replace("#6b6255", "#8a6a3a")]
    for i, t in enumerate(ts):
        x, y = at(t)
        out.append(_ae_lantern(x, y, i, sway, s))
    return "".join(out)


def _ae_palm():
    """A date palm frond reaching in and down, with hanging date clusters (viewBox 260 x 520)."""
    out = ["<path d='M0 20 C90 40 150 120 160 230 C168 320 150 420 130 510' fill='none' stroke='#7a5a2a' stroke-width='5' stroke-linecap='round'/>"]
    for k in range(26):
        t = k / 25.0
        x = 8 + t * 150 - (t ** 2) * 10
        y = 22 + t * 480
        ln = 70 - abs(t - .35) * 60
        for side in (-1, 1):
            out.append("<path d='M%.1f %.1f q%.1f %.1f %.1f %.1f' stroke='%s' stroke-width='3' fill='none' stroke-linecap='round'/>"
                       % (x, y, side * ln * .5, -ln * .1, side * ln, ln * .45, ("#3f6a32", "#4f7a3a")[k % 2]))
    for cx, cy in ((70, 120), (120, 260)):
        out.append("<path d='M%d %d q-4 20 0 40' stroke='#a8742a' stroke-width='2' fill='none'/>" % (cx, cy))
        out.append("".join("<ellipse cx='%d' cy='%d' rx='3.6' ry='5' fill='%s'/>" % (cx + dx, cy + dy, ("#a8541e", "#c0682a", "#8a3e16")[(dx + dy) % 3])
                           for dx in (-8, -3, 2, 7) for dy in range(12, 48, 8) if abs(dx) * 2 < 60 - dy))
    return "".join(out)


def _ae_tiles():
    """A band of eight-point star tiles, one 60 x 60 repeat: turquoise stars on sand with blue crosses between."""
    return (W + " width='60' height='60' viewBox='0 0 60 60'>"
            "<rect width='60' height='60' fill='#efe0c2'/>"
            "<path d='M30 8 L36 24 L52 30 L36 36 L30 52 L24 36 L8 30 L24 24Z' fill='#2f8a8a'/>"
            "<rect x='21' y='21' width='18' height='18' fill='#2f8a8a' transform='rotate(45 30 30)'/>"
            "<circle cx='30' cy='30' r='5' fill='#efe0c2'/><circle cx='30' cy='30' r='2.4' fill='#c9963a'/>"
            "<g fill='#1f4f7a'><path d='M0 0 h6 v6 h-6Z' transform='rotate(45 0 0)'/><path d='M60 0 h6 v6 h-6Z' transform='rotate(45 60 0)'/>"
            "<path d='M0 60 h6 v6 h-6Z' transform='rotate(45 0 60)'/><path d='M60 60 h6 v6 h-6Z' transform='rotate(45 60 60)'/></g></svg>")


def _ae_wall():
    lat = "".join("<path d='M%d %d l14 14 l-14 14 l-14 -14Z' fill='none' stroke='#b8955a' stroke-width='1.1' opacity='.28'/>"
                  % (x, y) for x in range(0, 440, 40) for y in range(-10, 440, 40))
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.014' numOctaves='3' seed='37'/>"
            "<feColorMatrix values='0 0 0 0 .84  0 0 0 0 .70  0 0 0 0 .5  0 0 0 .9 -.34'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.32'/>" + lat + "</svg>")


def _ae_star(rot):
    return ("<g transform='rotate(%d)'><path d='M0 -7 L2 -2 L7 0 L2 2 L0 7 L-2 2 L-7 0 L-2 -2Z' fill='#d6a64a' stroke='#a8782a' stroke-width='.5'/>"
            "<circle r='1.4' fill='#fff3c8'/></g>" % rot)


def _dubai():
    css = (_frame_css("ae", "#f6ebd6", _uri(_ae_wall()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:300px;width:min(250px,calc(var(--m) - 10px));height:auto;max-height:calc(100vh - 380px)}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-cbg-tiles{position:absolute;bottom:0;height:60px;width:calc(var(--m) - 24px);background:" + _uri(_ae_tiles()) + ";background-size:60px 60px}"
           ".ps-cbg-tiles.l{left:0}.ps-cbg-tiles.r{right:0}"
           ".ps-sw{animation:psSwayAe 4.8s ease-in-out infinite}"
           "@keyframes psSwayAe{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 260 520" width="260" height="520" preserveAspectRatio="xMinYMin meet">%s</svg>'
    line = _ae_string(320, 56, (0.14, 0.38, 0.62, 0.86))
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _ae_palm()) + v % ("r", _ae_palm())
            + '<div class="ps-cbg-tiles l"></div><div class="ps-cbg-tiles r"></div>' + _falling(_ae_star, 83, 9) + '</div>')
    return css, html


def _ae_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 100' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _ae_string(560, 28, (0.08, 0.25, 0.42, 0.58, 0.75, 0.92), s=.95))
    div = _uri(W + " viewBox='0 0 200 70'>" + _ae_string(200, 16, (0.25, 0.5, 0.75), sway=False, s=.85) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayAep 4.8s ease-in-out infinite}"
            "@keyframes psSwayAep{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}")
    return _phone_css("ae", 110, div, 150, 52, sway), band


BACKDROPS.update({"ae": _dubai})
PHONES.update({"ae": _ae_phone})


# ---- Sri Lanka (w172, 10 Dec 2026, D83): a whitewashed wall with faint lotus marks, paper Vesak lanterns swaying on a
# string across the top, a tea branch with white flowers down each side, a band of Kandyan lotus tiles at the foot and
# tea leaves drifting. Drawn, no lettering.

def _lk_lantern(x, y, i, sway=True, s=1.0):
    """A paper Vesak lantern: a six-sided body in bright paper on a white frame, a glow inside, paper tails below."""
    c, d = (("#e2463a", "#f4877a"), ("#f2b134", "#ffd77a"), ("#2f7fd0", "#7ab6ee"), ("#2fa36b", "#7fd4a6"))[i % 4]
    g = "<path d='M0 0 V8' stroke='#7a6a4a' stroke-width='1.2'/>"
    g += "<path d='M0 8 L10 15 V27 L0 34 L-10 27 V15Z' fill='%s'/>" % c
    g += "<path d='M0 12 L5 16 V26 L0 30 L-5 26 V16Z' fill='%s' opacity='.9'/>" % d
    g += "<path d='M0 8 L10 15 V27 L0 34 L-10 27 V15Z M-10 15 H10 M-10 27 H10 M0 8 V34' fill='none' stroke='#fff8e8' stroke-width='1.3'/>"
    g += "".join("<path d='M%d 30 q%d 8 0 14 q%d 6 0 12' stroke='%s' stroke-width='1.6' fill='none' stroke-linecap='round'/>" % (dx, w, -w, col)
                 for dx, w, col in ((-6, 3, c), (0, -3, d), (6, 3, c)))
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * 1.1, body)


def _lk_string(w, sag, ts, sway=True, y0=8, s=1.0):
    path, at = _curve(w, sag, y0)
    out = [path]
    for i, t in enumerate(ts):
        x, y = at(t)
        out.append(_lk_lantern(x, y, i, sway, s))
    return "".join(out)


def _lk_tea():
    """A tea branch reaching in and down: glossy alternate leaves with serrated edges and small white flowers (260 x 520)."""
    out = ["<path d='M0 16 C80 40 140 120 150 230 C158 330 140 420 118 512' fill='none' stroke='#6a4a2a' stroke-width='4.5' stroke-linecap='round'/>"]
    for k in range(18):
        t = k / 17.0
        x = 6 + t * 144 - (t ** 2) * 14
        y = 20 + t * 480
        side = 1 if k % 2 else -1
        ang = 38 + 10 * (k % 3) if side > 0 else 142 - 10 * (k % 3)
        col = ("#2f6a2e", "#3f7f36", "#4f8f3e")[k % 3]
        out.append("<g transform='translate(%.1f %.1f) rotate(%d)'>"
                   "<path d='M0 0 C10 -12 34 -12 46 0 C34 12 10 12 0 0Z' fill='%s'/>"
                   "<path d='M2 0 H42' stroke='#bfe0a8' stroke-width='1' opacity='.7'/></g>" % (x, y, ang, col))
        if k % 4 == 1:
            fx, fy = x + side * 20, y + 18
            out.append("".join("<circle cx='%.1f' cy='%.1f' r='4.2' fill='#fffaf0' stroke='#e9dcc2' stroke-width='.6'/>" % (fx + 4.5 * math.cos(a), fy + 4.5 * math.sin(a))
                               for a in (0, 1.26, 2.51, 3.77, 5.03)))
            out.append("<circle cx='%.1f' cy='%.1f' r='2.6' fill='#f2c23a'/>" % (fx, fy))
    return "".join(out)


def _lk_tiles():
    """A band of Kandyan lotus tiles, one 60 x 60 repeat: a red lotus on sandstone with leaf corners."""
    petals = "".join("<path d='M30 30 Q%.1f %.1f %.1f %.1f Q%.1f %.1f 30 30Z' fill='%s'/>"
                     % (30 + 6 * math.cos(a - .5), 30 + 6 * math.sin(a - .5), 30 + 20 * math.cos(a), 30 + 20 * math.sin(a),
                        30 + 6 * math.cos(a + .5), 30 + 6 * math.sin(a + .5), ("#b8402e", "#d0603e")[k % 2])
                     for k, a in enumerate(i * math.pi / 4 for i in range(8)))
    return (W + " width='60' height='60' viewBox='0 0 60 60'>"
            "<rect width='60' height='60' fill='#ecd9b4'/>" + petals +
            "<circle cx='30' cy='30' r='5' fill='#f2c23a'/>"
            "<g fill='#3f7f36'><path d='M0 0 Q10 0 10 10 Q0 10 0 0Z'/><path d='M60 0 Q50 0 50 10 Q60 10 60 0Z'/>"
            "<path d='M0 60 Q10 60 10 50 Q0 50 0 60Z'/><path d='M60 60 Q50 60 50 50 Q60 50 60 60Z'/></g></svg>")


def _lk_wall():
    marks = "".join("<g transform='translate(%d %d)'><path d='M0 6 Q-8 -2 0 -10 Q8 -2 0 6Z M0 6 Q-12 2 -12 -6 M0 6 Q12 2 12 -6' fill='none' stroke='#c9a87a' stroke-width='1.1' opacity='.26'/></g>"
                    % (x + (20 if (y // 70) % 2 else 0), y) for x in range(20, 440, 70) for y in range(20, 440, 70))
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.012' numOctaves='3' seed='41'/>"
            "<feColorMatrix values='0 0 0 0 .86  0 0 0 0 .78  0 0 0 0 .64  0 0 0 .9 -.36'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.3'/>" + marks + "</svg>")


def _lk_leaf(rot):
    return ("<g transform='rotate(%d)'><path d='M-7 0 C-3 -5 3 -5 7 0 C3 5 -3 5 -7 0Z' fill='#4f8f3e'/>"
            "<path d='M-6 0 H6' stroke='#bfe0a8' stroke-width='.7'/></g>" % rot)


def _srilanka():
    css = (_frame_css("lk", "#f7eedd", _uri(_lk_wall()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:300px;width:min(250px,calc(var(--m) - 10px));height:auto;max-height:calc(100vh - 380px)}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-cbg-tiles{position:absolute;bottom:0;height:60px;width:calc(var(--m) - 24px);background:" + _uri(_lk_tiles()) + ";background-size:60px 60px}"
           ".ps-cbg-tiles.l{left:0}.ps-cbg-tiles.r{right:0}"
           ".ps-sw{animation:psSwayLk 4.6s ease-in-out infinite}"
           "@keyframes psSwayLk{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 260 520" width="260" height="520" preserveAspectRatio="xMinYMin meet">%s</svg>'
    line = _lk_string(320, 56, (0.14, 0.38, 0.62, 0.86))
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _lk_tea()) + v % ("r", _lk_tea())
            + '<div class="ps-cbg-tiles l"></div><div class="ps-cbg-tiles r"></div>' + _falling(_lk_leaf, 89, 9) + '</div>')
    return css, html


def _lk_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 100' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _lk_string(560, 28, (0.08, 0.25, 0.42, 0.58, 0.75, 0.92), s=.95))
    div = _uri(W + " viewBox='0 0 200 70'>" + _lk_string(200, 16, (0.25, 0.5, 0.75), sway=False, s=.85) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayLkp 4.6s ease-in-out infinite}"
            "@keyframes psSwayLkp{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}")
    return _phone_css("lk", 110, div, 150, 52, sway), band


BACKDROPS.update({"lk": _srilanka})
PHONES.update({"lk": _lk_phone})


# Baku (w172, 10 Dec 2026, D83): a sandstone wall with faint buta (paisley) marks, pomegranates swaying on a string across
# the top, a pomegranate branch down each side, a carpet-border band at the foot and small buta shapes drifting.
def _az_pom(x, y, i, sway=True, s=1.0):
    """A pomegranate hanging from a short stalk: a round red fruit with a crown and a highlight."""
    c, d = (("#b3202e", "#d8434a"), ("#c2303a", "#e05a58"), ("#a3182a", "#cc3a44"))[i % 3]
    g = "<path d='M0 0 V8' stroke='#6a4a2a' stroke-width='1.3'/>"
    g += "<path d='M-3 8 Q0 4 3 8' fill='#5a7a2e'/>"
    g += "<circle cx='0' cy='22' r='13' fill='%s'/>" % c
    g += "<ellipse cx='-4.5' cy='17' rx='4' ry='5.5' fill='%s' opacity='.75'/>" % d
    g += "<path d='M-5 10 L-3 6 L-1 9 L1 5 L3 9 L5 6 L5 11Z' fill='%s'/>" % c
    g += "<circle cx='-5' cy='16' r='1.6' fill='#fff' opacity='.55'/>"
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * 1.1, body)


def _az_string(w, sag, ts, sway=True, y0=8, s=1.0):
    path, at = _curve(w, sag, y0)
    out = [path]
    for i, t in enumerate(ts):
        x, y = at(t)
        out.append(_az_pom(x, y, i, sway, s))
    return "".join(out)


def _az_branch():
    """A pomegranate branch reaching in and down: narrow leaves, orange-red flowers and two fruits (260 x 520)."""
    out = ["<path d='M0 16 C80 40 140 120 150 230 C158 330 140 420 118 512' fill='none' stroke='#6a4a2a' stroke-width='4.5' stroke-linecap='round'/>"]
    for k in range(20):
        t = k / 19.0
        x = 6 + t * 144 - (t ** 2) * 14
        y = 20 + t * 480
        side = 1 if k % 2 else -1
        ang = 34 + 12 * (k % 3) if side > 0 else 146 - 12 * (k % 3)
        col = ("#3f6a2a", "#4f7f32", "#5f8f3a")[k % 3]
        out.append("<g transform='translate(%.1f %.1f) rotate(%d)'>"
                   "<path d='M0 0 C10 -7 30 -7 42 0 C30 7 10 7 0 0Z' fill='%s'/>"
                   "<path d='M2 0 H38' stroke='#c8e0a8' stroke-width='.9' opacity='.6'/></g>" % (x, y, ang, col))
        if k in (4, 13):
            out.append(_az_pom(x + side * 18, y + 4, k, sway=False, s=1.3))
        elif k % 5 == 2:
            fx, fy = x + side * 16, y + 14
            out.append("<path d='M%.1f %.1f l-5 -10 l5 4 l5 -4Z' fill='#e2502e'/><path d='M%.1f %.1f l-3 6 h6Z' fill='#c23a22'/>" % (fx, fy, fx, fy))
    return "".join(out)


def _az_tiles():
    """A carpet-border band, one 60 x 60 repeat: a stepped diamond (a gul) on madder red with indigo and cream."""
    return (W + " width='60' height='60' viewBox='0 0 60 60'>"
            "<rect width='60' height='60' fill='#8e1f2a'/>"
            "<rect y='0' width='60' height='5' fill='#1f2a5a'/><rect y='55' width='60' height='5' fill='#1f2a5a'/>"
            "<path d='M30 9 L36 15 H40 V20 L45 25 V35 L40 40 V45 H36 L30 51 L24 45 H20 V40 L15 35 V25 L20 20 V15 H24Z' fill='#efe0c0'/>"
            "<path d='M30 17 L38 30 L30 43 L22 30Z' fill='#1f2a5a'/>"
            "<path d='M30 24 L34 30 L30 36 L26 30Z' fill='#d8a03a'/>"
            "<path d='M0 30 L6 24 L12 30 L6 36Z M48 30 L54 24 L60 30 L54 36Z' fill='#d8a03a'/></svg>")


def _az_buta_path(stroke, op, width=1.1):
    return ("<path d='M0 10 C-9 10 -11 -2 -4 -8 C1 -12 8 -10 6 -4 C4 1 -1 0 0 -4' fill='none' stroke='%s' stroke-width='%.1f' opacity='%.2f'/>"
            % (stroke, width, op))


def _az_wall():
    marks = "".join("<g transform='translate(%d %d)'>%s</g>" % (x + (25 if (y // 70) % 2 else 0), y, _az_buta_path("#b0804a", .26))
                    for x in range(20, 440, 70) for y in range(20, 440, 70))
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.012' numOctaves='3' seed='43'/>"
            "<feColorMatrix values='0 0 0 0 .84  0 0 0 0 .72  0 0 0 0 .54  0 0 0 .9 -.36'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.3'/>" + marks + "</svg>")


def _az_buta(rot):
    return ("<g transform='rotate(%d)'><path d='M0 8 C-8 8 -9 -2 -3 -7 C1 -10 7 -8 5 -3 C3 1 0 4 0 8Z' fill='#b3202e' opacity='.85'/>"
            "<circle cx='-1' cy='1' r='1.6' fill='#efe0c0'/></g>" % rot)


def _baku():
    css = (_frame_css("az", "#f4e8d2", _uri(_az_wall()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:300px;width:min(250px,calc(var(--m) - 10px));height:auto;max-height:calc(100vh - 380px)}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-cbg-tiles{position:absolute;bottom:0;height:60px;width:calc(var(--m) - 24px);background:" + _uri(_az_tiles()) + ";background-size:60px 60px}"
           ".ps-cbg-tiles.l{left:0}.ps-cbg-tiles.r{right:0}"
           ".ps-sw{animation:psSwayAz 4.6s ease-in-out infinite}"
           "@keyframes psSwayAz{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 260 520" width="260" height="520" preserveAspectRatio="xMinYMin meet">%s</svg>'
    line = _az_string(320, 56, (0.14, 0.38, 0.62, 0.86))
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _az_branch()) + v % ("r", _az_branch())
            + '<div class="ps-cbg-tiles l"></div><div class="ps-cbg-tiles r"></div>' + _falling(_az_buta, 97, 9) + '</div>')
    return css, html


def _az_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 100' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _az_string(560, 28, (0.08, 0.25, 0.42, 0.58, 0.75, 0.92), s=.95))
    div = _uri(W + " viewBox='0 0 200 70'>" + _az_string(200, 16, (0.25, 0.5, 0.75), sway=False, s=.85) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayAzp 4.6s ease-in-out infinite}"
            "@keyframes psSwayAzp{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}")
    return _phone_css("az", 110, div, 150, 52, sway), band


BACKDROPS.update({"az": _baku})
PHONES.update({"az": _az_phone})


# Nepal (w172, 10 Dec 2026, D83): a warm brick-and-plaster wall with faint lattice marks, prayer flags swaying on a line
# across the top, a rhododendron branch down each side, a band of carved Newari window lattice at the foot and
# rhododendron petals drifting.
_NP_COLS = ("#2f6fd0", "#f7f4ec", "#d8343a", "#2fa04a", "#f2c23a")


def _np_flag(x, y, i, sway=True, s=1.0):
    """One prayer flag hanging from the line: a small cloth square in the five colours, with a faint printed block."""
    c = _NP_COLS[i % 5]
    g = "<path d='M-9 0 H9 V20 Q4 22 0 20 Q-4 22 -9 20Z' fill='%s' stroke='#bdb39a' stroke-width='.6'/>" % c
    g += "<rect x='-5' y='5' width='10' height='9' fill='none' stroke='%s' stroke-width='.9' opacity='.45'/>" % ("#1d2a4a" if i % 5 != 0 else "#e8eefc")
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * .7, body)


def _np_string(w, sag, n, sway=True, y0=8, s=1.0, pad=.04):
    path, at = _curve(w, sag, y0)
    out = [path]
    for i in range(n):
        t = pad + (1 - 2 * pad) * i / (n - 1)
        x, y = at(t)
        out.append(_np_flag(x, y, i, sway, s))
    return "".join(out)


def _np_rhodo(x, y, s=1.0):
    """A rhododendron truss: a round cluster of red flowers."""
    out = []
    for k in range(7):
        a = k * 2 * math.pi / 7
        fx, fy = x + 9 * s * math.cos(a), y + 9 * s * math.sin(a)
        out.append("<circle cx='%.1f' cy='%.1f' r='%.1f' fill='%s'/>" % (fx, fy, 7 * s, ("#c8202e", "#e0404a")[k % 2]))
    out.append("<circle cx='%.1f' cy='%.1f' r='%.1f' fill='#d8303c'/>" % (x, y, 7 * s))
    out.append("".join("<circle cx='%.1f' cy='%.1f' r='1.2' fill='#f2c23a'/>" % (x + 4 * s * math.cos(a), y + 4 * s * math.sin(a)) for a in (0, 2.1, 4.2)))
    return "".join(out)


def _np_branch():
    """A rhododendron branch reaching in and down: long leathery leaves in whorls and red flower clusters (260 x 520)."""
    out = ["<path d='M0 16 C80 40 140 120 150 230 C158 330 140 420 118 512' fill='none' stroke='#5a3a2a' stroke-width='5' stroke-linecap='round'/>"]
    for k in range(6):
        t = (k + .5) / 6.0
        x = 6 + t * 144 - (t ** 2) * 14
        y = 20 + t * 480
        for ang in (20, 60, 120, 160, 200):
            out.append("<g transform='translate(%.1f %.1f) rotate(%d)'>"
                       "<path d='M0 0 C12 -8 40 -8 54 0 C40 8 12 8 0 0Z' fill='%s'/>"
                       "<path d='M2 0 H50' stroke='#a8c890' stroke-width='1' opacity='.6'/></g>" % (x, y, ang, ("#2f5a2a", "#3f6a32")[ang % 2]))
        out.append(_np_rhodo(x + 4, y - 4, 1.15))
    return "".join(out)


def _np_tiles():
    """A band of carved Newari window lattice, one 60 x 60 repeat: dark wood with a diagonal lattice and a peacock-eye centre."""
    return (W + " width='60' height='60' viewBox='0 0 60 60'>"
            "<rect width='60' height='60' fill='#5a2e1e'/>"
            "<rect x='3' y='3' width='54' height='54' fill='#3a1c12'/>"
            "<path d='M3 3 L57 57 M57 3 L3 57 M30 3 L57 30 L30 57 L3 30Z' stroke='#b0703a' stroke-width='3' fill='none'/>"
            "<circle cx='30' cy='30' r='6' fill='#c8862e'/><circle cx='30' cy='30' r='2.6' fill='#2f6fd0'/></svg>")


def _np_wall():
    marks = "".join("<g transform='translate(%d %d)'><path d='M0 -8 L8 0 L0 8 L-8 0Z M-8 0 H8 M0 -8 V8' fill='none' stroke='#b07a52' stroke-width='1' opacity='.22'/></g>"
                    % (x + (35 if (y // 70) % 2 else 0), y) for x in range(20, 440, 70) for y in range(20, 440, 70))
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.012' numOctaves='3' seed='47'/>"
            "<feColorMatrix values='0 0 0 0 .80  0 0 0 0 .62  0 0 0 0 .48  0 0 0 .9 -.36'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.3'/>" + marks + "</svg>")


def _np_petal(rot):
    return "<g transform='rotate(%d)'><path d='M0 -7 C6 -4 6 4 0 7 C-6 4 -6 -4 0 -7Z' fill='#d8303c' opacity='.85'/></g>" % rot


def _nepal():
    css = (_frame_css("np", "#f3e6d6", _uri(_np_wall()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:300px;width:min(250px,calc(var(--m) - 10px));height:auto;max-height:calc(100vh - 380px)}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-cbg-tiles{position:absolute;bottom:0;height:60px;width:calc(var(--m) - 24px);background:" + _uri(_np_tiles()) + ";background-size:60px 60px}"
           ".ps-cbg-tiles.l{left:0}.ps-cbg-tiles.r{right:0}"
           ".ps-sw{animation:psSwayNp 3.8s ease-in-out infinite}"
           "@keyframes psSwayNp{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 260 520" width="260" height="520" preserveAspectRatio="xMinYMin meet">%s</svg>'
    line = _np_string(320, 56, 12)
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _np_branch()) + v % ("r", _np_branch())
            + '<div class="ps-cbg-tiles l"></div><div class="ps-cbg-tiles r"></div>' + _falling(_np_petal, 101, 9) + '</div>')
    return css, html


def _np_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 100' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _np_string(560, 28, 20, s=.95))
    div = _uri(W + " viewBox='0 0 200 70'>" + _np_string(200, 16, 5, sway=False, s=.9, pad=.2) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayNpp 3.8s ease-in-out infinite}"
            "@keyframes psSwayNpp{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}")
    return _phone_css("np", 110, div, 150, 52, sway), band


BACKDROPS.update({"np": _nepal})
PHONES.update({"np": _np_phone})


# South Korea (w172, 10 Dec 2026, B141): pale hanji paper with a faint window-lattice pattern, blue-and-red silk
# lanterns (cheongsachorong) swaying on a string across the top, a pine branch with cones down each side, a band of
# painted palace-eave pattern (dancheong) at the foot and ginkgo leaves drifting. Drawn, no lettering.

def _kr_lantern(x, y, i, sway=True, s=1.0):
    """A silk lantern: a blue top band, a red body, a gold cap and a red tassel."""
    g = "<path d='M0 0 V7' stroke='#6a5a44' stroke-width='1.2'/>"
    g += "<rect x='-6' y='6' width='12' height='3' rx='1' fill='#c8962e'/>"
    g += "<path d='M-10 9 H10 V15 H-10Z' fill='#2a4ea0'/>"
    g += "<path d='M-10 15 H10 L9 33 Q0 36 -9 33Z' fill='%s'/>" % ("#c8302c", "#d8423a")[i % 2]
    g += "<path d='M-6 17 V31 M0 17 V33 M6 17 V31' stroke='#f4c6a0' stroke-width='.7' opacity='.6'/>"
    g += "<rect x='-6' y='33' width='12' height='3' rx='1' fill='#c8962e'/>"
    g += "<path d='M0 36 V48 M-2 38 V47 M2 38 V47' stroke='#c8302c' stroke-width='1.2' stroke-linecap='round'/>"
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * 1.1, body)


def _kr_string(w, sag, ts, sway=True, y0=8, s=1.0):
    path, at = _curve(w, sag, y0)
    out = [path]
    for i, t in enumerate(ts):
        x, y = at(t)
        out.append(_kr_lantern(x, y, i, sway, s))
    return "".join(out)


def _kr_pine():
    """A pine branch reaching in and down: tufts of needles in fans and a few brown cones (260 x 520)."""
    out = ["<path d='M0 16 C80 40 140 120 150 230 C158 330 140 420 118 512' fill='none' stroke='#5a3e2a' stroke-width='5' stroke-linecap='round'/>"]
    for k in range(9):
        t = (k + .4) / 9.0
        x = 6 + t * 144 - (t ** 2) * 14
        y = 20 + t * 480
        side = 1 if k % 2 else -1
        tx, ty = x + side * 26, y + 6
        out.append("<path d='M%.1f %.1f L%.1f %.1f' stroke='#5a3e2a' stroke-width='3' stroke-linecap='round'/>" % (x, y, tx, ty))
        for a in range(-80, 81, 14):
            dx, dy = 30 * math.cos(math.radians(a)) * side, -30 * math.sin(math.radians(a)) * .6 - 6
            out.append("<path d='M%.1f %.1f l%.1f %.1f' stroke='%s' stroke-width='1.8' stroke-linecap='round'/>"
                       % (tx, ty, dx, dy, ("#2f5a3a", "#3f6e46")[(a // 14) % 2]))
        if k % 3 == 1:
            cx, cy = tx + side * 4, ty + 14
            out.append("<ellipse cx='%.1f' cy='%.1f' rx='6' ry='9' fill='#8a5a32'/>" % (cx, cy))
            out.append("<path d='M%.1f %.1f h12 M%.1f %.1f h10 M%.1f %.1f h8' stroke='#5a3a1e' stroke-width='1' transform='translate(-6 0)'/>"
                       % (cx, cy - 4, cx + 1, cy, cx + 2, cy + 4))
    return "".join(out)


def _kr_tiles():
    """A band of dancheong, one 60 x 60 repeat: green ground, a red and white flower medallion, blue and gold bands."""
    petals = "".join("<circle cx='%.1f' cy='%.1f' r='6' fill='%s'/>" % (30 + 10 * math.cos(a), 30 + 10 * math.sin(a), ("#c8302c", "#e0605a")[k % 2])
                     for k, a in enumerate(i * math.pi / 4 for i in range(8)))
    return (W + " width='60' height='60' viewBox='0 0 60 60'>"
            "<rect width='60' height='60' fill='#2f7a5e'/>"
            "<rect y='0' width='60' height='6' fill='#2a4ea0'/><rect y='54' width='60' height='6' fill='#2a4ea0'/>"
            "<rect y='6' width='60' height='2' fill='#e8b830'/><rect y='52' width='60' height='2' fill='#e8b830'/>"
            + petals + "<circle cx='30' cy='30' r='6' fill='#fdf6e8'/><circle cx='30' cy='30' r='2.6' fill='#e8b830'/>"
            "<path d='M0 30 L6 24 L6 36Z M60 30 L54 24 L54 36Z' fill='#fdf6e8' opacity='.8'/></svg>")


def _kr_wall():
    marks = "".join("<g transform='translate(%d %d)'><path d='M-10 -10 H10 V10 H-10Z M-10 0 H10 M0 -10 V10 M-5 -10 V-5 H-10 M5 10 V5 H10' fill='none' stroke='#b8a684' stroke-width='1' opacity='.24'/></g>"
                    % (x + (35 if (y // 70) % 2 else 0), y) for x in range(20, 440, 70) for y in range(20, 440, 70))
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.02' numOctaves='3' seed='53'/>"
            "<feColorMatrix values='0 0 0 0 .84  0 0 0 0 .78  0 0 0 0 .66  0 0 0 .9 -.4'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.28'/>" + marks + "</svg>")


def _kr_leaf(rot):
    """A ginkgo leaf in autumn gold: a fan on a short stem."""
    return ("<g transform='rotate(%d)'><path d='M0 6 L0 1' stroke='#b88a1e' stroke-width='1.2'/>"
            "<path d='M0 1 L-8 -5 Q0 -10 8 -5Z' fill='#e8b830'/><path d='M0 1 L0 -7' stroke='#c8962e' stroke-width='.7'/></g>" % rot)


def _korea():
    css = (_frame_css("kr", "#f6f0e2", _uri(_kr_wall()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:300px;width:min(250px,calc(var(--m) - 10px));height:auto;max-height:calc(100vh - 380px)}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-cbg-tiles{position:absolute;bottom:0;height:60px;width:calc(var(--m) - 24px);background:" + _uri(_kr_tiles()) + ";background-size:60px 60px}"
           ".ps-cbg-tiles.l{left:0}.ps-cbg-tiles.r{right:0}"
           ".ps-sw{animation:psSwayKr 4.4s ease-in-out infinite}"
           "@keyframes psSwayKr{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 260 520" width="260" height="520" preserveAspectRatio="xMinYMin meet">%s</svg>'
    line = _kr_string(320, 56, (0.14, 0.38, 0.62, 0.86))
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _kr_pine()) + v % ("r", _kr_pine())
            + '<div class="ps-cbg-tiles l"></div><div class="ps-cbg-tiles r"></div>' + _falling(_kr_leaf, 113, 9) + '</div>')
    return css, html


def _kr_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 100' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _kr_string(560, 28, (0.08, 0.25, 0.42, 0.58, 0.75, 0.92), s=.95))
    div = _uri(W + " viewBox='0 0 200 70'>" + _kr_string(200, 16, (0.25, 0.5, 0.75), sway=False, s=.85) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayKrp 4.4s ease-in-out infinite}"
            "@keyframes psSwayKrp{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}")
    return _phone_css("kr", 110, div, 150, 52, sway), band


BACKDROPS.update({"kr": _korea})
PHONES.update({"kr": _kr_phone})


# Australia (w172, 10 Dec 2026, B145): warm Sydney sandstone, red-and-yellow surf patrol flags swaying on a line across
# the top, a gum (eucalyptus) branch with red blossom and gum nuts down each side, a band of surf at the foot and gum
# leaves drifting. Drawn, no lettering.

def _au_flag(x, y, i, sway=True, s=1.0):
    """A surf patrol flag: red over yellow, split on the diagonal, hanging from the line on a short tab."""
    g = "<path d='M0 0 V4' stroke='#6a5a44' stroke-width='1.2'/>"
    g += "<path d='M-9 4 H9 L-9 26Z' fill='#d8342a'/><path d='M9 4 V26 H-9Z' fill='#f2c42e'/>"
    g += "<path d='M-9 4 H9 V26 H-9Z' fill='none' stroke='#b8a888' stroke-width='.6'/>"
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * .8, body)


def _au_string(w, sag, n, sway=True, y0=8, s=1.0, pad=.06):
    path, at = _curve(w, sag, y0)
    out = [path]
    for i in range(n):
        t = pad + (1 - 2 * pad) * i / (n - 1)
        x, y = at(t)
        out.append(_au_flag(x, y, i, sway, s))
    return "".join(out)


def _au_blossom(x, y, s=1.0):
    """A red gum blossom: a fan of stamens around a small cap."""
    out = []
    for k in range(13):
        a = math.radians(-160 + k * 140 / 12)
        out.append("<path d='M%.1f %.1f l%.1f %.1f' stroke='%s' stroke-width='1.4' stroke-linecap='round'/>"
                   % (x, y, 13 * s * math.cos(a), 13 * s * math.sin(a), ("#d8342a", "#e8604a")[k % 2]))
    out.append("<circle cx='%.1f' cy='%.1f' r='%.1f' fill='#8a6a3a'/>" % (x, y + 2, 3.4 * s))
    return "".join(out)


def _au_gum():
    """A gum branch reaching in and down: long hanging blue-green leaves, red blossom and gum nuts (260 x 520)."""
    out = ["<path d='M0 16 C80 40 140 120 150 230 C158 330 140 420 118 512' fill='none' stroke='#b8aa98' stroke-width='5' stroke-linecap='round'/>"]
    for k in range(16):
        t = k / 15.0
        x = 6 + t * 144 - (t ** 2) * 14
        y = 20 + t * 480
        side = 1 if k % 2 else -1
        ang = 70 + side * 18
        col = ("#5a7a6a", "#6e8e78", "#4e6a5c")[k % 3]
        out.append("<g transform='translate(%.1f %.1f) rotate(%d)'>"
                   "<path d='M0 0 C10 -5 44 -3 62 2 C44 7 10 6 0 0Z' fill='%s'/>"
                   "<path d='M2 0 H58' stroke='#c8d8c0' stroke-width='.8' opacity='.6'/></g>" % (x, y, ang, col))
        if k % 4 == 2:
            out.append(_au_blossom(x + side * 22, y + 8, 1.1))
        if k % 5 == 3:
            out.append("".join("<path d='M%.1f %.1f q-4 0 -4 5 q0 5 4 5 q4 0 4 -5 q0 -5 -4 -5Z' fill='#8a6a3a'/>" % (x - side * 16 + dx, y + 10 + dy)
                               for dx, dy in ((0, 0), (8, 3), (3, 9))))
    return "".join(out)


def _au_tiles():
    """A band of surf, one 60 x 60 repeat: deep blue, a curling wave and white foam."""
    return (W + " width='60' height='60' viewBox='0 0 60 60'>"
            "<rect width='60' height='60' fill='#1f6a9a'/><rect y='38' width='60' height='22' fill='#e8d2a0'/>"
            "<path d='M0 38 Q15 30 30 38 T60 38 V44 Q45 40 30 44 T0 44Z' fill='#fdfaf2'/>"
            "<path d='M0 20 C10 10 22 8 30 16 C24 14 18 16 18 22 C24 22 26 26 22 28 C12 30 4 26 0 20Z' fill='#3a8ab8'/>"
            "<path d='M30 22 C40 12 52 10 60 18' stroke='#9ad0e8' stroke-width='2' fill='none'/></svg>")


def _au_wall():
    marks = "".join("<g transform='translate(%d %d)'><path d='M-12 0 Q0 -5 12 0' fill='none' stroke='#b88a5a' stroke-width='1' opacity='.22'/></g>"
                    % (x + (35 if (y // 70) % 2 else 0), y) for x in range(20, 440, 70) for y in range(20, 440, 35))
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.013' numOctaves='3' seed='61'/>"
            "<feColorMatrix values='0 0 0 0 .86  0 0 0 0 .70  0 0 0 0 .50  0 0 0 .9 -.36'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.3'/>" + marks + "</svg>")


def _au_leaf(rot):
    return ("<g transform='rotate(%d)'><path d='M-9 0 C-4 -4 5 -3 9 1 C4 4 -4 3 -9 0Z' fill='#6e8e78'/>"
            "<path d='M-8 0 H8' stroke='#c8d8c0' stroke-width='.6'/></g>" % rot)


def _australia():
    css = (_frame_css("au", "#f5e8d2", _uri(_au_wall()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:300px;width:min(250px,calc(var(--m) - 10px));height:auto;max-height:calc(100vh - 380px)}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-cbg-tiles{position:absolute;bottom:0;height:60px;width:calc(var(--m) - 24px);background:" + _uri(_au_tiles()) + ";background-size:60px 60px}"
           ".ps-cbg-tiles.l{left:0}.ps-cbg-tiles.r{right:0}"
           ".ps-sw{animation:psSwayAu 3.6s ease-in-out infinite}"
           "@keyframes psSwayAu{0%,100%{transform:rotate(-8deg)}50%{transform:rotate(8deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 260 520" width="260" height="520" preserveAspectRatio="xMinYMin meet">%s</svg>'
    line = _au_string(320, 56, 7)
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _au_gum()) + v % ("r", _au_gum())
            + '<div class="ps-cbg-tiles l"></div><div class="ps-cbg-tiles r"></div>' + _falling(_au_leaf, 127, 9) + '</div>')
    return css, html


def _au_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 100' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _au_string(560, 28, 11, s=.95))
    div = _uri(W + " viewBox='0 0 200 70'>" + _au_string(200, 16, 5, sway=False, s=.9, pad=.2) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayAup 3.6s ease-in-out infinite}"
            "@keyframes psSwayAup{0%,100%{transform:rotate(-8deg)}50%{transform:rotate(8deg)}}")
    return _phone_css("au", 110, div, 150, 52, sway), band


BACKDROPS.update({"au": _australia})
PHONES.update({"au": _au_phone})


# New Zealand (w172, 10 Dec 2026, B146): a pale fern-green wall with faint koru marks, paua shells swaying on a line
# across the top, a silver fern frond down each side, green hills dotted with sheep at the foot, pohutukawa blossoms
# drifting.
def _nz_paua(x, y, i, sway=True, s=1.0):
    """A paua shell hanging from the line: an oval of blue, green and violet with its row of holes."""
    g = "<path d='M0 0 V5' stroke='#6a6a6a' stroke-width='1.1'/>"
    g += "<ellipse cx='0' cy='17' rx='10' ry='13' fill='#2f7a8a'/>"
    g += "<ellipse cx='-2' cy='15' rx='7' ry='9' fill='#4aa0a0'/><ellipse cx='2' cy='19' rx='5' ry='6' fill='#6a5aa8' opacity='.7'/>"
    g += "<ellipse cx='-1' cy='14' rx='3' ry='4' fill='#9ad8c8' opacity='.8'/>"
    g += "".join("<circle cx='%.1f' cy='%.1f' r='.9' fill='#1e3a44'/>" % (7.5 - k * .3, 9 + k * 3.2) for k in range(5))
    g += "<ellipse cx='0' cy='17' rx='10' ry='13' fill='none' stroke='#d8d0c0' stroke-width='1'/>"
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * .8, body)


def _nz_string(w, sag, n, sway=True, y0=8, s=1.0, pad=.06):
    path, at = _curve(w, sag, y0)
    out = [path]
    for i in range(n):
        t = pad + (1 - 2 * pad) * i / (n - 1)
        x, y = at(t)
        out.append(_nz_paua(x, y, i, sway, s))
    return "".join(out)


def _nz_fern():
    """A silver fern frond hanging down and curling at the tip: green above, silver below (260 x 520)."""
    out = ["<path d='M20 10 C90 60 150 160 160 280 C168 380 150 450 120 490 C110 504 96 506 92 494 C90 484 104 480 108 490' "
           "fill='none' stroke='#5a6e52' stroke-width='5' stroke-linecap='round'/>"]
    for k in range(1, 24):
        t = k / 24.0
        x = 20 + 140 * math.sin(t * 1.7) * (1 - t * .3)
        y = 10 + 480 * t
        L = 70 * (1 - t) ** .8 + 10
        out.append("<path d='M%.1f %.1f q%.1f %.1f %.1f %.1f' stroke='#4e7a52' stroke-width='6' fill='none' stroke-linecap='round'/>"
                   % (x, y, -L * .5, L * .05, -L, L * .35))
        out.append("<path d='M%.1f %.1f q%.1f %.1f %.1f %.1f' stroke='#dfe8e0' stroke-width='5' fill='none' stroke-linecap='round'/>"
                   % (x, y, L * .5, L * .05, L, L * .35))
    return "".join(out)


def _nz_tiles():
    """A band of green hills dotted with sheep, one 60 x 60 repeat."""
    sheep = "".join("<g transform='translate(%d %d)'><ellipse rx='4' ry='2.8' fill='#fbfaf4'/><circle cx='4' cy='-1' r='1.5' fill='#3a3a3a'/></g>" % xy
                    for xy in ((14, 40), (40, 47), (50, 36)))
    return (W + " width='60' height='60' viewBox='0 0 60 60'>"
            "<rect width='60' height='60' fill='#cfe4e8'/>"
            "<path d='M0 30 Q15 18 30 28 T60 30 V60 H0Z' fill='#7aa860'/>"
            "<path d='M0 44 Q20 34 40 42 T60 44 V60 H0Z' fill='#5e9450'/>" + sheep + "</svg>")


def _nz_wall():
    marks = "".join("<g transform='translate(%d %d)'><path d='M0 6 C-8 6 -8 -6 0 -6 C6 -6 6 2 1 2' fill='none' stroke='#5e8a5a' stroke-width='1.1' opacity='.2'/></g>"
                    % (x + (35 if (y // 70) % 2 else 0), y) for x in range(20, 440, 70) for y in range(20, 440, 70))
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.012' numOctaves='3' seed='67'/>"
            "<feColorMatrix values='0 0 0 0 .70  0 0 0 0 .80  0 0 0 0 .70  0 0 0 .9 -.38'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.3'/>" + marks + "</svg>")


def _nz_bloom(rot):
    """A pohutukawa blossom: a red puff of stamens."""
    return ("<g transform='rotate(%d)'>" % rot
            + "".join("<path d='M0 0 l%.1f %.1f' stroke='#c8302c' stroke-width='1.3' stroke-linecap='round'/>"
                      % (8 * math.cos(math.radians(a)), 8 * math.sin(math.radians(a))) for a in range(0, 360, 30))
            + "<circle r='2' fill='#e0b040'/></g>")


def _new_zealand():
    css = (_frame_css("nz", "#eef3ea", _uri(_nz_wall()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:300px;width:min(250px,calc(var(--m) - 10px));height:auto;max-height:calc(100vh - 380px)}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-cbg-tiles{position:absolute;bottom:0;height:60px;width:calc(var(--m) - 24px);background:" + _uri(_nz_tiles()) + ";background-size:60px 60px}"
           ".ps-cbg-tiles.l{left:0}.ps-cbg-tiles.r{right:0}"
           ".ps-sw{animation:psSwayNz 3.8s ease-in-out infinite}"
           "@keyframes psSwayNz{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 260 520" width="260" height="520" preserveAspectRatio="xMinYMin meet">%s</svg>'
    line = _nz_string(320, 56, 7)
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _nz_fern()) + v % ("r", _nz_fern())
            + '<div class="ps-cbg-tiles l"></div><div class="ps-cbg-tiles r"></div>' + _falling(_nz_bloom, 131, 9) + '</div>')
    return css, html


def _nz_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 100' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _nz_string(560, 28, 11, s=.95))
    div = _uri(W + " viewBox='0 0 200 70'>" + _nz_string(200, 16, 5, sway=False, s=.9, pad=.2) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayNzp 3.8s ease-in-out infinite}"
            "@keyframes psSwayNzp{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}")
    return _phone_css("nz", 110, div, 150, 52, sway), band


BACKDROPS.update({"nz": _new_zealand})
PHONES.update({"nz": _nz_phone})


# USA (w172, 10 Dec 2026, B147): white clapboard siding, red, white and blue paper stars swaying on a string across the
# top, a flowering saguaro cactus down each side, a patchwork quilt band at the foot, small stars drifting.
def _star_path(r, r2):
    pts = []
    for k in range(10):
        a = math.radians(-90 + k * 36)
        rr = r if k % 2 == 0 else r2
        pts.append("%.1f %.1f" % (rr * math.cos(a), rr * math.sin(a)))
    return "M" + " L".join(pts) + "Z"


def _us_star(x, y, i, sway=True, s=1.0):
    """A folded paper star hanging from the string: red, cream or blue, with a fold line down its middle."""
    col = ("#c0392f", "#f4efe2", "#2c4a86")[i % 3]
    g = "<path d='M0 0 V5' stroke='#6a6a6a' stroke-width='1.1'/>"
    g += "<g transform='translate(0 17)'><path d='%s' fill='%s' stroke='#8a7e6a' stroke-width='.8'/>" % (_star_path(12, 5), col)
    g += "<path d='M0 -12 V5' stroke='#000' stroke-width='.7' opacity='.15'/></g>"
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * .8, body)


def _us_string(w, sag, n, sway=True, y0=8, s=1.0, pad=.06):
    path, at = _curve(w, sag, y0)
    out = [path]
    for i in range(n):
        t = pad + (1 - 2 * pad) * i / (n - 1)
        x, y = at(t)
        out.append(_us_star(x, y, i, sway, s))
    return "".join(out)


def _us_gate():
    """A Golden Gate-style suspension tower in international orange, its cables sweeping down toward the page, the
    deck across it and fog rolling in at its foot (260 x 520; owner, 10 Dec 2026: the saguaro was "not so touristy")."""
    o, d = "#c4502e", "#9e3c22"
    out = []
    # main cables: the long span toward the page (right), the side span toward the edge
    out.append("<path d='M150 40 Q205 330 260 352' stroke='%s' stroke-width='5' fill='none'/>" % d)
    out.append("<path d='M98 40 Q60 250 0 300' stroke='%s' stroke-width='5' fill='none'/>" % d)
    for k in range(1, 12):
        t = k / 12.0
        x = (1 - t) ** 2 * 150 + 2 * (1 - t) * t * 205 + t * t * 260
        y = (1 - t) ** 2 * 40 + 2 * (1 - t) * t * 330 + t * t * 352
        if y < 378:
            out.append("<path d='M%.1f %.1f V380' stroke='%s' stroke-width='1.4'/>" % (x, y, d))
    for k in range(1, 8):
        t = k / 8.0
        x = (1 - t) ** 2 * 98 + 2 * (1 - t) * t * 60 + t * t * 0
        y = (1 - t) ** 2 * 40 + 2 * (1 - t) * t * 250 + t * t * 300
        if y < 378:
            out.append("<path d='M%.1f %.1f V380' stroke='%s' stroke-width='1.4'/>" % (x, y, d))
    # the tower: two legs that step in, joined by Art Deco portals
    for x in (92, 146):
        out.append("<path d='M%d 520 V150 H%d V34 H%d V150 H%d V520Z' fill='%s'/>" % (x - 4, x - 2, x + 18, x + 20, o))
        out.append("<path d='M%d 60 V500' stroke='%s' stroke-width='2' opacity='.6'/>" % (x + 8, d))
    for y, h in ((44, 22), (118, 20), (206, 20), (300, 18)):
        out.append("<rect x='100' y='%d' width='52' height='%d' fill='%s'/>" % (y, h, o))
        out.append("".join("<rect x='%d' y='%d' width='8' height='%d' fill='%s'/>" % (x, y + 4, h - 8, d) for x in (106, 118, 130, 142)))
    out.append("<rect x='86' y='28' width='86' height='8' fill='%s'/>" % d)
    # the deck with its truss
    out.append("<rect x='0' y='380' width='260' height='14' fill='%s'/>" % o)
    out.append("<path d='%s' stroke='%s' stroke-width='1.6' fill='none'/>" % (" ".join("M%d 380 L%d 394 L%d 380" % (x, x + 7, x + 14) for x in range(0, 260, 14)), d))
    out.append("<rect x='0' y='376' width='260' height='4' fill='%s'/>" % d)
    # the bay, with piers under the legs
    out.append("<path d='M0 486 Q65 480 130 486 T260 486 V520 H0Z' fill='#4f7fae' opacity='.85'/>")
    out.append("".join("<path d='M%d %d q8 -3 16 0' stroke='#cfe2f2' stroke-width='1.4' fill='none'/>" % (x, y) for x, y in ((20, 500), (70, 508), (180, 498), (226, 510))))
    out.append("<rect x='80' y='480' width='100' height='10' fill='%s'/>" % d)
    # fog
    for cx, cy, rx, ry in ((64, 470, 60, 20), (150, 458, 78, 22), (206, 482, 50, 18), (112, 494, 84, 16), (30, 490, 30, 12)):
        out.append("<ellipse cx='%d' cy='%d' rx='%d' ry='%d' fill='#ffffff' opacity='.6'/>" % (cx, cy, rx, ry))
    return "".join(out)


def _us_tiles():
    """A patchwork quilt band, one 60 x 60 repeat: a pieced eight-point star square."""
    return (W + " width='60' height='60' viewBox='0 0 60 60'>"
            "<rect width='60' height='60' fill='#f4efe2'/>"
            "<path d='M30 6 L36 24 L54 30 L36 36 L30 54 L24 36 L6 30 L24 24Z' fill='#2c4a86'/>"
            "<path d='M30 6 L36 24 L30 30Z M54 30 L36 36 L30 30Z M30 54 L24 36 L30 30Z M6 30 L24 24 L30 30Z' fill='#c0392f'/>"
            "<rect x='.5' y='.5' width='59' height='59' fill='none' stroke='#b8ac94' stroke-dasharray='3 2'/></svg>")


def _us_wall():
    boards = "".join("<path d='M0 %d H420' stroke='#a8a090' stroke-width='1.2' opacity='.32'/><path d='M0 %d H420' stroke='#fff' stroke-width='1' opacity='.5'/>"
                     % (y, y + 2) for y in range(0, 420, 28))
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.02 .3' numOctaves='2' seed='76'/>"
            "<feColorMatrix values='0 0 0 0 .78  0 0 0 0 .76  0 0 0 0 .70  0 0 0 .8 -.38'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.28'/>" + boards + "</svg>")


def _us_fall(rot):
    """A small drifting star."""
    return "<path d='%s' fill='%s' transform='rotate(%d)'/>" % (_star_path(8, 3.4), ("#c0392f", "#2c4a86", "#e0b040")[rot % 3], rot)


def _usa():
    css = (_frame_css("us", "#f6f3ec", _uri(_us_wall()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:300px;width:min(250px,calc(var(--m) - 10px));height:auto;max-height:calc(100vh - 380px)}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-cbg-tiles{position:absolute;bottom:0;height:60px;width:calc(var(--m) - 24px);background:" + _uri(_us_tiles()) + ";background-size:60px 60px}"
           ".ps-cbg-tiles.l{left:0}.ps-cbg-tiles.r{right:0}"
           ".ps-sw{animation:psSwayUs 3.6s ease-in-out infinite}"
           "@keyframes psSwayUs{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 260 520" width="260" height="520" preserveAspectRatio="xMinYMin meet">%s</svg>'
    line = _us_string(320, 56, 7)
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _us_gate()) + v % ("r", _us_gate())
            + '<div class="ps-cbg-tiles l"></div><div class="ps-cbg-tiles r"></div>' + _falling(_us_fall, 1776, 9) + '</div>')
    return css, html


def _us_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 100' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _us_string(560, 28, 11, s=.95))
    div = _uri(W + " viewBox='0 0 200 70'>" + _us_string(200, 16, 5, sway=False, s=.9, pad=.2) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayUsp 3.6s ease-in-out infinite}"
            "@keyframes psSwayUsp{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}")
    return _phone_css("us", 110, div, 150, 52, sway), band


BACKDROPS.update({"us": _usa})
PHONES.update({"us": _us_phone})


# Canada (w172, 10 Dec 2026, B148): a cream wall with a faint red buffalo check, knitted mittens swaying on a line across
# the top, a red maple branch down each side, spruces in snow at the foot, maple leaves drifting.
MAPLE = ("M0 -18 L3 -11 L7 -13 L6 -5 L12 -9 L11 -6 L16 -6 L13 -1 L15 1 L8 5 L9 8 L1 7 L1 15 L-1 15 L-1 7 L-9 8 L-8 5 "
         "L-15 1 L-13 -1 L-16 -6 L-11 -6 L-12 -9 L-6 -5 L-7 -13 L-3 -11Z")


def _ca_mitten(x, y, i, sway=True, s=1.0):
    """A knitted mitten pegged to the line: red with a white cuff and a band of white stitches, or the reverse."""
    body, trim = (("#c8302c", "#f6f2ea"), ("#f6f2ea", "#c8302c"), ("#2c5a8a", "#f6f2ea"))[i % 3]
    g = "<rect x='-2.5' y='-2' width='5' height='7' rx='1' fill='#b08a5a'/>"
    g += ("<path d='M-8 6 H8 V22 Q8 32 0 32 Q-9 32 -9 22 V18 Q-14 18 -14 12 Q-14 8 -9 9 Z' fill='%s' stroke='#7a6a5a' stroke-width='.7'/>" % body)
    g += "<rect x='-8' y='5' width='16' height='5' fill='%s'/>" % trim
    g += "".join("<path d='M%d 16 l2 2 l2 -2' stroke='%s' stroke-width='1.1' fill='none'/>" % (x0, trim) for x0 in (-7, -3, 1, 5))
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * .8, body)


def _ca_string(w, sag, n, sway=True, y0=8, s=1.0, pad=.06):
    path, at = _curve(w, sag, y0)
    out = [path]
    for i in range(n):
        t = pad + (1 - 2 * pad) * i / (n - 1)
        x, y = at(t)
        out.append(_ca_mitten(x, y, i, sway, s))
    return "".join(out)


def _ca_branch():
    """A maple branch hanging down, red and orange leaves on short stems (260 x 520)."""
    out = ["<path d='M30 0 C70 80 110 170 120 260 C128 340 118 420 96 510' fill='none' stroke='#6a4a32' stroke-width='7' stroke-linecap='round'/>",
           "<path d='M84 120 C120 140 160 150 200 146 M112 300 C80 330 50 350 20 352 M122 220 C160 240 200 270 220 300' fill='none' stroke='#6a4a32' stroke-width='4' stroke-linecap='round'/>"]
    leaves = ((62, 70, -20, 1.6, "#c8302c"), (200, 146, 30, 1.8, "#d8502c"), (160, 150, -10, 1.3, "#e07a2c"),
              (130, 260, 10, 1.7, "#c8302c"), (20, 352, -30, 1.6, "#e07a2c"), (60, 340, 20, 1.3, "#c8302c"),
              (220, 300, 40, 1.7, "#b8282a"), (110, 420, -15, 1.6, "#d8502c"), (96, 500, 10, 1.5, "#c8302c"))
    for x, y, r, sc, c in leaves:
        out.append("<g transform='translate(%d %d) rotate(%d) scale(%.2f)'><path d='%s' fill='%s'/>"
                   "<path d='M0 -12 V14 M0 2 L-10 -3 M0 2 L10 -3' stroke='#7a1e1a' stroke-width='.7' opacity='.5'/></g>" % (x, y, r, sc, MAPLE, c))
    return "".join(out)


def _ca_tiles():
    """Spruces in snow, one 60 x 60 repeat."""
    tree = lambda x, h: ("<path d='M%d %d L%d %d L%d %d Z M%d %d L%d %d L%d %d Z' fill='#2a5a44'/>"
                         % (x - 9, 50, x, 50 - h, x + 9, 50, x - 7, 50 - h * .45, x, 50 - h * 1.05, x + 7, 50 - h * .45))
    return (W + " width='60' height='60' viewBox='0 0 60 60'>"
            "<rect width='60' height='60' fill='#dfe9f2'/>" + tree(14, 30) + tree(40, 38) +
            "<path d='M0 48 Q15 44 30 48 T60 48 V60 H0Z' fill='#fbfdff'/></svg>")


def _ca_wall():
    check = "".join("<rect x='%d' y='0' width='35' height='420' fill='#c8302c' opacity='.05'/>" % x for x in range(0, 420, 70))
    check += "".join("<rect x='0' y='%d' width='420' height='35' fill='#c8302c' opacity='.05'/>" % y for y in range(0, 420, 70))
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.03' numOctaves='2' seed='18'/>"
            "<feColorMatrix values='0 0 0 0 .78  0 0 0 0 .72  0 0 0 0 .66  0 0 0 .7 -.35'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.25'/>" + check + "</svg>")


def _ca_leaf(rot):
    """A drifting maple leaf."""
    return "<path d='%s' fill='%s' transform='rotate(%d) scale(.6)'/>" % (MAPLE, ("#c8302c", "#e07a2c", "#d8502c")[rot % 3], rot)


def _canada():
    css = (_frame_css("ca", "#f7f2ea", _uri(_ca_wall()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:300px;width:min(250px,calc(var(--m) - 10px));height:auto;max-height:calc(100vh - 380px)}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-cbg-tiles{position:absolute;bottom:0;height:60px;width:calc(var(--m) - 24px);background:" + _uri(_ca_tiles()) + ";background-size:60px 60px}"
           ".ps-cbg-tiles.l{left:0}.ps-cbg-tiles.r{right:0}"
           ".ps-sw{animation:psSwayCa 3.8s ease-in-out infinite}"
           "@keyframes psSwayCa{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 260 520" width="260" height="520" preserveAspectRatio="xMinYMin meet">%s</svg>'
    line = _ca_string(320, 56, 6)
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _ca_branch()) + v % ("r", _ca_branch())
            + '<div class="ps-cbg-tiles l"></div><div class="ps-cbg-tiles r"></div>' + _falling(_ca_leaf, 1867, 10) + '</div>')
    return css, html


def _ca_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 100' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _ca_string(560, 28, 9, s=.95))
    div = _uri(W + " viewBox='0 0 200 70'>" + _ca_string(200, 16, 3, sway=False, s=.9, pad=.25) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayCap 3.8s ease-in-out infinite}"
            "@keyframes psSwayCap{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}")
    return _phone_css("ca", 110, div, 150, 52, sway), band


BACKDROPS.update({"ca": _canada})
PHONES.update({"ca": _ca_phone})


# China (w172, 10 Dec 2026, B149): pale rice paper with faint cloud scrolls, round red lanterns with gold tassels
# swaying on a string across the top, a plum-blossom branch down each side, blue-and-white porcelain tiles at the foot,
# plum petals drifting.
def _cn_lantern(x, y, i, sway=True, s=1.0):
    """A round red paper lantern with gold caps and a tassel, hanging from the string."""
    g = "<path d='M0 -2 V5' stroke='#7a5a2a' stroke-width='1.2'/>"
    g += "<rect x='-6' y='4' width='12' height='4' rx='1' fill='#d8a83a'/>"
    g += "<ellipse cx='0' cy='19' rx='15' ry='12' fill='#c8282a'/>"
    g += "".join("<path d='M%d 8 Q%d 19 %d 30' stroke='#9a1a1c' stroke-width='.9' fill='none'/>" % (dx, dx * 1.6, dx) for dx in (-8, -3, 3, 8))
    g += "<ellipse cx='-5' cy='15' rx='3' ry='5' fill='#ff6a5a' opacity='.35'/>"
    g += "<rect x='-6' y='30' width='12' height='4' rx='1' fill='#d8a83a'/>"
    g += "<path d='M-2 34 V44 M0 34 V46 M2 34 V44' stroke='#d8a83a' stroke-width='1.1'/>"
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * .7, body)


def _cn_string(w, sag, n, sway=True, y0=8, s=1.0, pad=.06):
    path, at = _curve(w, sag, y0)
    out = [path]
    for i in range(n):
        t = pad + (1 - 2 * pad) * i / (n - 1)
        x, y = at(t)
        out.append(_cn_lantern(x, y, i, sway, s))
    return "".join(out)


def _cn_plum():
    """A plum branch hanging down, dark twigs with pink and white five-petal blossoms (260 x 520)."""
    out = ["<path d='M40 0 C60 90 120 150 110 250 C104 330 140 410 120 510' fill='none' stroke='#3a2a2a' stroke-width='7' stroke-linecap='round'/>",
           "<path d='M70 110 L150 140 L200 120 M110 250 L40 300 L20 360 M118 380 L190 420 L220 470 M60 60 L10 90' fill='none' stroke='#3a2a2a' stroke-width='3.5' stroke-linecap='round'/>"]
    def flower(x, y, r, c):
        f = "".join("<circle cx='%.1f' cy='%.1f' r='%.1f' fill='%s'/>" % (x + r * .9 * math.cos(a), y + r * .9 * math.sin(a), r * .62, c)
                    for a in [k * 2 * math.pi / 5 - math.pi / 2 for k in range(5)])
        return f + "<circle cx='%.1f' cy='%.1f' r='%.1f' fill='#f2c94c'/>" % (x, y, r * .32)
    pts = ((150, 140, 9, "#e88aa0"), (200, 120, 8, "#f7c6d0"), (96, 120, 7, "#e88aa0"), (40, 300, 9, "#f7c6d0"),
           (20, 360, 8, "#e88aa0"), (70, 280, 6, "#e88aa0"), (190, 420, 9, "#e88aa0"), (220, 470, 8, "#f7c6d0"),
           (112, 220, 7, "#f7c6d0"), (10, 90, 8, "#e88aa0"), (130, 330, 6, "#e88aa0"), (122, 480, 7, "#f7c6d0"))
    for x, y, r, c in pts:
        out.append(flower(x, y, r, c))
    out += ["<circle cx='%d' cy='%d' r='3' fill='#c8506a'/>" % (x, y) for x, y in ((176, 132), (58, 292), (160, 400), (104, 180))]
    return "".join(out)


def _cn_spiral(cx, cy, k):
    """A cloud curl: a spiral of growing half-turns, k = size of the first turn."""
    d = "M%.1f %.1f" % (cx, cy)
    r, sgn = k / 2, 1
    for _ in range(3):
        d += " a%.1f %.1f 0 0 1 %.1f 0" % (r, r, sgn * 2 * r)
        r, sgn = r * 1.6, -sgn
    return d


def _cn_cloud(col, bg, sw=1.6):
    """An auspicious cloud (xiangyun) in line: three round lobes, each holding an open curl, on a flat base;
    about 50 x 26, origin bottom left. The outline is the union of the lobes (stroked shapes under filled ones)."""
    lobes = ((13, 16, 7, 3.2, 1), (27, 12, 9.5, 4.2, -1), (40, 16, 7, 3.2, 1))
    shapes = "".join("<circle cx='%s' cy='%s' r='%s'/>" % (x, y, r) for x, y, r, _, _ in lobes) + "<rect x='6' y='13' width='41' height='10.5' rx='4'/>"
    under = "<g fill='%s' stroke='%s' stroke-width='%s'>%s</g>" % (col, col, sw * 2, shapes)
    over = "<g fill='%s'>%s</g>" % (bg, shapes)
    st = "fill='none' stroke='%s' stroke-width='%s' stroke-linecap='round'" % (col, sw)
    curls = ""
    for x, y, r, k, d in lobes:
        p = _cn_spiral(x, y, k)
        curls += "<path d='%s' %s transform='%s'/>" % (p, st, "" if d > 0 else "translate(%s 0) scale(-1 1)" % (2 * x))
    return under + over + curls


def _cn_tiles():
    """Red lacquer with a gold key fret (hui wen) between gold rules, one 40 x 56 repeat (owner, 10 Dec 2026: the boxed
    cloud tiles looked like stickers; of the bands offered, B)."""
    r, g = "#b3242a", "#d8a83a"
    return (W + " width='40' height='56' viewBox='0 0 40 56'>"
            "<rect width='40' height='56' fill='" + r + "'/>"
            "<rect y='4' width='40' height='2' fill='" + g + "'/><rect y='50' width='40' height='2' fill='" + g + "'/>"
            "<path d='M2 44 V14 H32 V38 H10 V22 H24 V30 H17' fill='none' stroke='" + g + "' stroke-width='3' stroke-linecap='square'/>"
            "<path d='M36 14 V44' stroke='" + g + "' stroke-width='3'/></svg>")


def _cn_wall():
    cloud = _cn_cloud("#c8282a", "#f8f3ea")
    marks = "".join("<g transform='translate(%d %d) scale(1.3)' opacity='.06'>%s</g>" % (x, y, cloud)
                    for x, y in ((40, 50), (250, 20), (140, 190), (320, 240), (60, 340), (260, 370)))
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.04' numOctaves='2' seed='22'/>"
            "<feColorMatrix values='0 0 0 0 .82  0 0 0 0 .74  0 0 0 0 .62  0 0 0 .7 -.35'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.25'/>" + marks + "</svg>")


def _cn_petal(rot):
    return ("<ellipse rx='5' ry='3.4' fill='%s' transform='rotate(%d)'/>" % (("#e88aa0", "#f7c6d0", "#f2a6b8")[rot % 3], rot))


def _china():
    css = (_frame_css("cn", "#f8f3ea", _uri(_cn_wall()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:300px;width:min(250px,calc(var(--m) - 10px));height:auto;max-height:calc(100vh - 380px)}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-cbg-tiles{position:absolute;bottom:0;height:56px;width:calc(var(--m) - 24px);background:" + _uri(_cn_tiles()) + ";background-size:40px 56px}"
           ".ps-cbg-tiles.l{left:0;background-position:right 0 top 0}.ps-cbg-tiles.r{right:0;background-position:left 0 top 0}"
           ".ps-sw{animation:psSwayCn 4s ease-in-out infinite}"
           "@keyframes psSwayCn{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 260 520" width="260" height="520" preserveAspectRatio="xMinYMin meet">%s</svg>'
    line = _cn_string(320, 50, 5)
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _cn_plum()) + v % ("r", _cn_plum())
            + '<div class="ps-cbg-tiles l"></div><div class="ps-cbg-tiles r"></div>' + _falling(_cn_petal, 1949, 12) + '</div>')
    return css, html


def _cn_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 100' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _cn_string(560, 26, 8, s=.9))
    div = _uri(W + " viewBox='0 0 200 70'>" + _cn_string(200, 14, 3, sway=False, s=.85, pad=.25) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayCnp 4s ease-in-out infinite}"
            "@keyframes psSwayCnp{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}")
    return _phone_css("cn", 110, div, 150, 52, sway), band


BACKDROPS.update({"cn": _china})
PHONES.update({"cn": _cn_phone})


# --- Costa Rica (B150, 10 Dec 2026, owner: "do costa rica") ---------------------------------------------------------

def _cr_rosette(r, cols):
    """The painted oxcart wheel's star rosette (centred on 0 0): a rim, a ring of triangles, an eight-point star, a hub."""
    rim, ring, star, hub = cols
    g = "<circle r='%.1f' fill='%s' stroke='#5a3a22' stroke-width='%.1f'/>" % (r, rim, r * .08)
    g += "".join("<path d='M%.1f %.1f L%.1f %.1f L%.1f %.1f Z' fill='%s'/>"
                 % (r * .86 * math.cos(math.radians(a - 11)), r * .86 * math.sin(math.radians(a - 11)),
                    r * .62 * math.cos(math.radians(a)), r * .62 * math.sin(math.radians(a)),
                    r * .86 * math.cos(math.radians(a + 11)), r * .86 * math.sin(math.radians(a + 11)), ring) for a in range(0, 360, 30))
    pts = []
    for k in range(16):
        rr = r * (.58 if k % 2 == 0 else .26)
        a = math.radians(k * 22.5 - 90)
        pts.append("%.1f %.1f" % (rr * math.cos(a), rr * math.sin(a)))
    g += "<path d='M%s Z' fill='%s'/>" % (" L".join(pts), star)
    g += "<circle r='%.1f' fill='%s' stroke='#5a3a22' stroke-width='%.1f'/>" % (r * .16, hub, r * .05)
    return g


CR_COLS = (("#c8302c", "#f4c430", "#2a62a8", "#f4c430"), ("#2a62a8", "#f6f0e2", "#c8302c", "#f4c430"), ("#f4c430", "#c8302c", "#2a8a5a", "#c8302c"))


def _cr_wheel(x, y, i, sway=True, s=1.0):
    """A small painted oxcart wheel hanging from the line."""
    g = "<path d='M0 0 V5' stroke='#7a5a3a' stroke-width='1'/><g transform='translate(0 18)'>%s</g>" % _cr_rosette(13, CR_COLS[i % 3])
    body = "<g transform='translate(%.1f %.1f) scale(%.2f)'>%s</g>" % (x, y, s, g)
    if not sway:
        return body
    return "<g class='ps-sw' style='transform-origin:%.1fpx %.1fpx;animation-delay:-%.1fs'>%s</g>" % (x, y, i * .7, body)


def _cr_string(w, sag, n, sway=True, y0=8, s=1.0, pad=.06):
    path, at = _curve(w, sag, y0)
    out = [path]
    for i in range(n):
        t = pad + (1 - 2 * pad) * i / (n - 1)
        x, y = at(t)
        out.append(_cr_wheel(x, y, i, sway, s))
    return "".join(out)


def _cr_monstera(x, y, rot, sc, c):
    """A monstera leaf, stem at its base (0 0), tip up before rotation: a broad heart with deep cuts from the edge
    toward the midrib and two small holes."""
    bg = "#f4f1e6"
    g = "<path d='M0 -6 C-8 0 -46 -6 -50 -40 C-54 -80 -24 -104 0 -110 C24 -104 54 -80 50 -40 C46 -6 8 0 0 -6Z' fill='%s'/>" % c
    for yy in (-24, -44, -64, -84):
        w = 50 - abs(yy + 50) * .35
        g += "<path d='M%.1f %.1f L-9 %.1f L%.1f %.1fZ' fill='%s'/>" % (-w - 4, yy + 3, yy - 9, -w - 4, yy - 4, bg)
        g += "<path d='M%.1f %.1f L9 %.1f L%.1f %.1fZ' fill='%s'/>" % (w + 4, yy - 1, yy - 13, w + 4, yy - 8, bg)
    g += "<ellipse cx='-18' cy='-34' rx='3' ry='5' fill='%s'/><ellipse cx='17' cy='-58' rx='3' ry='5' fill='%s'/>" % (bg, bg)
    g += "<path d='M0 0 V-106' stroke='#1f5a34' stroke-width='1.8'/>"
    return "<g transform='translate(%d %d) rotate(%d) scale(%.2f)'>%s</g>" % (x, y, rot, sc, g)


def _cr_side():
    """A rainforest stem with split monstera leaves and a keel-billed toucan perched on a branch, facing the page (260 x 520)."""
    out = ["<path d='M40 0 C70 90 60 200 90 300 C110 380 100 450 84 520' fill='none' stroke='#5a4a2a' stroke-width='7' stroke-linecap='round'/>",
           "<path d='M84 262 C130 262 180 256 236 246' fill='none' stroke='#5a4a2a' stroke-width='6' stroke-linecap='round'/>"]
    for x, y, r, sc, c in ((56, 96, 50, .95, "#2f7a44"), (66, 176, -60, .8, "#3a8a4e"), (100, 380, 70, 1.05, "#2a6a3c"), (90, 480, -45, .9, "#3a8a4e")):
        out.append(_cr_monstera(x, y, r, sc, c))
    # the toucan, perched at x 170 on the branch (y about 254), facing right
    t = ("<g transform='translate(150 254) scale(1.6)'>"
         "<path d='M-14 0 C-22 -16 -18 -44 0 -50 C14 -54 22 -40 20 -24 C18 -8 8 2 -14 0Z' fill='#1a1a1a'/>"     # body
         "<path d='M-12 -2 L-24 30 L-14 30 L-4 2Z' fill='#1a1a1a'/>"                                             # tail
         "<path d='M6 -46 C18 -48 22 -36 18 -24 C12 -20 6 -26 4 -34Z' fill='#f4d23a'/>"                          # yellow bib
         "<path d='M10 -22 C14 -18 14 -14 10 -12' stroke='#c8302c' stroke-width='2.4' fill='none'/>"            # red band
         "<path d='M16 -48 C40 -56 62 -48 74 -36 C58 -36 36 -34 18 -36Z' fill='#7ac04a'/>"                     # bill, green base
         "<path d='M36 -52 C52 -52 66 -44 74 -36 C60 -38 46 -40 34 -40Z' fill='#f08a2a'/>"
         "<path d='M54 -48 C64 -46 70 -40 74 -36 C66 -38 58 -40 52 -41Z' fill='#c8302c'/>"
         "<path d='M18 -38 C40 -38 58 -37 74 -36' stroke='#2a62a8' stroke-width='1.4' fill='none'/>"
         "<circle cx='8' cy='-42' r='4.2' fill='#7ac04a'/><circle cx='8' cy='-42' r='2' fill='#111'/>"
         "<path d='M-4 0 L-6 8 M4 0 L6 8' stroke='#4a6a9a' stroke-width='2.4' stroke-linecap='round'/></g>")
    out.append(t)
    return "".join(out)


def _cr_tiles():
    """Oxcart painting: a star rosette on white with red corner triangles, one 60 x 60 repeat."""
    return (W + " width='60' height='60' viewBox='0 0 60 60'>"
            "<rect width='60' height='60' fill='#f6f0e2'/>"
            "<path d='M0 0 H14 L0 14Z M60 0 V14 L46 0Z M0 60 V46 L14 60Z M60 60 H46 L60 46Z' fill='#c8302c'/>"
            "<path d='M30 2 L33 6 L27 6Z M30 58 L33 54 L27 54Z M2 30 L6 27 L6 33Z M58 30 L54 27 L54 33Z' fill='#2a62a8'/>"
            "<g transform='translate(30 30)'>" + _cr_rosette(21, ("#2a62a8", "#f4c430", "#c8302c", "#f4c430")) + "</g></svg>")


def _cr_wall():
    frond = ("<path d='M0 0 C10 -30 30 -50 60 -60' stroke='#2f7a44' stroke-width='2' fill='none'/>"
             + "".join("<path d='M%.1f %.1f l%.1f %.1f' stroke='#2f7a44' stroke-width='2'/>" % (6 * k, -6 * k - k * k * .25, -8 + k * .2, -10 + k * .3) for k in range(1, 10))
             + "".join("<path d='M%.1f %.1f l%.1f %.1f' stroke='#2f7a44' stroke-width='2'/>" % (6 * k, -6 * k - k * k * .25, 10 - k * .3, 6 - k * .2) for k in range(1, 10)))
    marks = "".join("<g transform='translate(%d %d) rotate(%d)' opacity='.045'>%s</g>" % (x, y, r, frond) for x, y, r in ((40, 110, 0), (260, 70, 30), (150, 250, -20), (330, 300, 10), (60, 380, 20), (240, 400, -10)))
    return (W + " width='420' height='420'>"
            "<filter id='a'><feTurbulence type='fractalNoise' baseFrequency='.035' numOctaves='2' seed='29'/>"
            "<feColorMatrix values='0 0 0 0 .74  0 0 0 0 .78  0 0 0 0 .66  0 0 0 .7 -.35'/></filter>"
            "<rect width='420' height='420' filter='url(#a)' opacity='.25'/>" + marks + "</svg>")


def _cr_morpho(rot):
    """A drifting blue morpho butterfly."""
    return ("<g transform='rotate(%d) scale(.8)'>"
            "<path d='M0 0 C-4 -14 -18 -16 -16 -4 C-15 2 -6 2 0 0Z M0 0 C4 -14 18 -16 16 -4 C15 2 6 2 0 0Z' fill='#2a7ad8' stroke='#14284a' stroke-width='1.2'/>"
            "<path d='M0 0 C-3 8 -12 10 -11 3 Z M0 0 C3 8 12 10 11 3 Z' fill='#3a8ae8' stroke='#14284a' stroke-width='1.2'/>"
            "<path d='M0 -4 V5' stroke='#14284a' stroke-width='1.6'/></g>" % rot)


def _costa_rica():
    css = (_frame_css("cr", "#f4f1e6", _uri(_cr_wall()))
           + "@media (min-width:1024px){"
           ".ps-cbg-v{position:absolute;top:300px;width:min(250px,calc(var(--m) - 10px));height:auto;max-height:calc(100vh - 380px)}"
           ".ps-cbg-v.l{left:0}.ps-cbg-v.r{right:0;transform:scaleX(-1)}"
           ".ps-cbg-tiles{position:absolute;bottom:0;height:60px;width:calc(var(--m) - 24px);background:" + _uri(_cr_tiles()) + ";background-size:60px 60px}"
           ".ps-cbg-tiles.l{left:0;background-position:right 0 top 0}.ps-cbg-tiles.r{right:0;background-position:left 0 top 0}"
           ".ps-sw{animation:psSwayCr 3.6s ease-in-out infinite}"
           "@keyframes psSwayCr{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}}"
           "@media (prefers-reduced-motion:reduce){.ps-sw{animation:none!important}.ps-fb{display:none!important}}")
    g = '<svg class="ps-cbg-g %s" viewBox="0 0 320 150" width="320" height="150">%s</svg>'
    v = '<svg class="ps-cbg-v %s" viewBox="0 0 260 520" width="260" height="520" preserveAspectRatio="xMinYMin meet">%s</svg>'
    line = _cr_string(320, 56, 6)
    html = ('<div class="ps-cbg" aria-hidden="true">' + g % ("l", line) + g % ("r", line) + v % ("l", _cr_side()) + v % ("r", _cr_side())
            + '<div class="ps-cbg-tiles l"></div><div class="ps-cbg-tiles r"></div>' + _falling(_cr_morpho, 1821, 9) + '</div>')
    return css, html


def _cr_phone():
    band = ("<svg class='ps-cph-g' viewBox='0 0 560 100' preserveAspectRatio='xMidYMin meet'>%s</svg>"
            % _cr_string(560, 28, 9, s=.95))
    div = _uri(W + " viewBox='0 0 200 70'>" + _cr_string(200, 16, 3, sway=False, s=.9, pad=.25) + "</svg>")
    sway = (".ps-cph-g .ps-sw{animation:psSwayCrp 3.6s ease-in-out infinite}"
            "@keyframes psSwayCrp{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}")
    return _phone_css("cr", 110, div, 150, 52, sway), band


BACKDROPS.update({"cr": _costa_rica})
PHONES.update({"cr": _cr_phone})
