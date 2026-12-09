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
pattern). Everything is drawn here as SVG: no photos, nothing to download. Phones do not see the backdrop; phone(code)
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
