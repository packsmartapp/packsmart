"""Selfie postcards and hero-sky life for the /tours look (12 Dec 2026, owner: "in these 3 photos, maybe you can have
some selfie kind of photos of people/characters - in front of pisa, or china wall, or london bridge", and "please have
the subtle planes going through, some more firecrackers").

card(key) returns a 560 x 240 SVG (the 7:3 postcard size of the /tours hero fan): our own drawings of travellers at a
landmark at dusk, seen over the shoulder (owner, 12 Dec 2026, after close-up faces looked "like zombies"): their backs
and heads close to us, a phone held up with its screen toward us showing the landmark and their small smiling selfie. Keys: "selfie-pisa",
"selfie-wall", "selfie-london".

SKY is extra SVG for the tall hero picture (w187 TALL_VB, sky y -246..-50): three of the page background's small teal
and pink planes, faint, with their dotted trails, on parallel lanes so they never cross, and a few fireworks that open now and then, kept to the top and right so
they open at the sides of the sky, clear of the headline and the postcards. Used by w187 for the hero of /tours, /activities, /hotels and
/flights.
"""
import math

W, H = 560, 240


def _sky(top="#23265e", mid="#7a5a9e", low="#f2a36b", gid="sg"):
    return ('<defs><linearGradient id="%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="%s"/>'
            '<stop offset=".55" stop-color="%s"/><stop offset="1" stop-color="%s"/></linearGradient></defs>'
            '<rect width="%d" height="%d" fill="url(#%s)"/>' % (gid, top, mid, low, W, H, gid))


def _sun(x, y, r=26):
    return ('<circle cx="%s" cy="%s" r="%s" fill="#ffd59a" opacity=".35"/><circle cx="%s" cy="%s" r="%s" fill="#ffe2b0"/>'
            % (x, y, r * 1.9, x, y, r))


def _cloud(x, y, w, op=".45"):
    return ('<g fill="#fbe3d0" opacity="%s"><ellipse cx="%s" cy="%s" rx="%s" ry="5"/><ellipse cx="%s" cy="%s" rx="%s" ry="3.5"/></g>'
            % (op, x, y, w, x + w * .6, y + 7, w * .6))


def _shade(hexc, f=.82):
    h = hexc.lstrip("#")
    return "#%02x%02x%02x" % tuple(int(int(h[i:i + 2], 16) * f) for i in (0, 2, 4))


def _phone(px, py, s, skin, screen, flash=0):
    """A phone held up in portrait, its screen toward us showing `screen` (SVG drawn in a 60 x 100 box), a hand
    round its lower half (seen from behind: the back of the hand, fingertips on the far edge)."""
    w, h = 30 * s, 52 * s
    x, y = px - w / 2, py - h / 2
    g = ('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="#1d1d2e"/>'
         '<svg x="%.1f" y="%.1f" width="%.1f" height="%.1f" viewBox="0 0 60 100" preserveAspectRatio="none">%s'
         '<circle cx="30" cy="92" r="4" fill="none" stroke="#fff" stroke-width="1.6" opacity=".9"/></svg>'
         % (x, y, w, h, 4.5 * s, x + 2 * s, y + 2.4 * s, w - 4 * s, h - 4.8 * s, screen))
    if flash:  # the screen blinks white now and then, as the photo is taken
        g += ('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="#fff" opacity="0"><animate attributeName="opacity" '
              'values="0;0;.75;0;0" keyTimes="0;.9;.92;.97;1" dur="%ss" repeatCount="indefinite"/></rect>'
              % (x + 2 * s, y + 2.4 * s, w - 4 * s, h - 4.8 * s, 3 * s, flash))
    # the hand holds the phone from below: a fist under its bottom edge, fingertips curled on its near side
    dk = _shade(skin, .85)
    g += ('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (px + 2 * s, y + h + 4 * s, w * .38, 8 * s, skin))
    for k in range(3):
        g += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s" stroke="%s" stroke-width="%.1f"/>' % (
            x + 1 * s, y + h - (3 + k * 6) * s, 3.4 * s, 3 * s, skin, dk, .8 * s)
    return g


def _raised(hx, hy, s, shirt, skin, px, py, side=1):
    """An arm raised to (px, py) on one side (1 our right, -1 our left), seen from behind (owner, 12 Dec 2026: "focus
    on the shoulder"): the sleeve is one shape that grows out of the whole shoulder, from the top of the shoulder near
    the neck to the armpit, and tapers to the elbow; the forearm goes on from under it to the hand. Drawn over the
    torso in the same colour, so the shoulder rises into the arm with no seam."""
    def P(v): return v * s
    sx, sy = hx + side * P(46), hy + P(62)
    dx, dy = px - sx, py - sy
    ln = math.hypot(dx, dy)
    ux, uy = dx / ln, dy / ln
    nx, ny = -uy, ux
    if nx * side < 0:
        nx, ny = -nx, -ny                       # n points away from the head
    mx, my = sx + ux * ln * .46, sy + uy * ln * .46   # the sleeve ends a little before the elbow
    ax, ay = hx + side * P(26), hy + P(46)        # the top of the shoulder, beside the neck
    bx, by = hx + side * P(64), hy + P(96)        # the armpit, on the outside of the back
    w = P(8.5)
    o1x, o1y, i1x, i1y = mx + nx * w, my + ny * w, mx - nx * w, my - ny * w
    g = ('<path d="M%.1f %.1f L%.1f %.1f" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>'
         % (mx - ux * P(4), my - uy * P(4), px, py, _shade(skin, .95), P(10.5)))
    g += ('<path d="M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f L%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f Z" fill="%s"/>'
          % (bx, by, bx + nx * P(4), by - P(30), o1x - ux * P(30), o1y - uy * P(30), o1x, o1y, i1x, i1y,
             i1x - ux * P(26), i1y - uy * P(26), ax + side * P(8), ay - P(6), ax, ay, shirt))
    g += ('<path d="M%.1f %.1f L%.1f %.1f" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>'
          % (o1x, o1y, i1x, i1y, _shade(shirt, .85), P(2.2)))  # the cuff
    return g


def back(hx, hy, s, skin, shirt, hair, hairdo="short", arm=None, hug=None, pack=None):
    """A traveller seen from behind (owner, 12 Dec 2026: the close-up faces and hands looked "like zombies", then chose
    "over-the-shoulder"): shoulders, the back of the head and its hair, ears. arm: (px, py) the hand holding the phone
    up there (the phone itself is drawn by _phone, after); hug: x of the friend's far shoulder for an arm round them;
    pack: colour of backpack straps."""
    def P(v): return v * s
    g = '<g>'
    sx, sy = hx + P(46), hy + P(62)
    if hairdo == "long":
        g += ('<path d="M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f L%.1f %.1f Q%.1f %.1f %.1f %.1f Z" fill="%s"/>'
              % (hx - P(29), hy, hx - P(34), hy - P(48), hx + P(34), hy - P(48), hx + P(29), hy, hx + P(30), hy + P(64),
                 hx, hy + P(70), hx - P(30), hy + P(64), _shade(hair, .9)))
    g += ('<path d="M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f Q%.1f %.1f %.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f Z" fill="%s"/>'
          % (hx - P(70), hy + P(150), hx - P(70), hy + P(80), hx - P(58), hy + P(50), hx - P(18), hy + P(44),
             hx, hy + P(42), hx + P(18), hy + P(44), hx + P(58), hy + P(50), hx + P(70), hy + P(80), hx + P(70), hy + P(150), shirt))
    g += ('<path d="M%.1f %.1f Q%.1f %.1f %.1f %.1f" stroke="%s" stroke-width="%.1f" fill="none" opacity=".45"/>'
          % (hx, hy + P(58), hx + P(3), hy + P(110), hx - P(2), hy + P(150), _shade(shirt, .8), P(2)))  # the back seam
    if arm:
        g += _raised(hx, hy, s, shirt, skin, arm[0], arm[1], 1)
    if pack:
        for side in (-1, 1):
            g += ('<path d="M%.1f %.1f Q%.1f %.1f %.1f %.1f" stroke="%s" stroke-width="%.1f" fill="none" stroke-linecap="round"/>'
                  % (hx + side * P(22), hy + P(46), hx + side * P(30), hy + P(70), hx + side * P(26), hy + P(150), pack, P(8)))
        g += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s"/>' % (hx - P(34), hy + P(96), P(68), P(70), P(12), pack)
    if hug:  # an arm across the friend's shoulders
        g += ('<path d="M%.1f %.1f Q%.1f %.1f %.1f %.1f" stroke="%s" stroke-width="%.1f" fill="none" stroke-linecap="round"/>'
              % (hx - P(40), hy + P(58), (hx + hug) / 2, hy + P(44), hug, hy + P(58), shirt, P(15)))
    # neck, ears and the back of the head
    g += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s"/>' % (hx - P(10), hy + P(14), P(20), P(32), P(6), _shade(skin, .9))
    for side in (-1, 1):
        g += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (hx + side * P(26), hy + P(3), P(5), P(7.5), skin)
    g += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>' % (hx, hy, P(27), P(31), skin)
    if hairdo == "long":
        g += ('<path d="M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f L%.1f %.1f Q%.1f %.1f %.1f %.1f Z" fill="%s"/>'
              % (hx - P(28), hy + P(4), hx - P(32), hy - P(44), hx + P(32), hy - P(44), hx + P(28), hy + P(4),
                 hx + P(27), hy + P(52), hx, hy + P(58), hx - P(27), hy + P(52), hair))
    else:  # short hair covers the back of the head down to the nape
        g += ('<path d="M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f Q%.1f %.1f %.1f %.1f Q%.1f %.1f %.1f %.1f Z" fill="%s"/>'
              % (hx - P(27.5), hy + P(6), hx - P(32), hy - P(44), hx + P(32), hy - P(44), hx + P(27.5), hy + P(6),
                 hx + P(16), hy + P(26), hx, hy + P(25), hx - P(16), hy + P(26), hx - P(27.5), hy + P(6), hair))
        g += ('<path d="M%.1f %.1f q%.1f %.1f %.1f %.1f" stroke="%s" stroke-width="%.1f" fill="none" opacity=".5"/>'
              % (hx - P(6), hy - P(24), P(4), P(14), P(2), P(36), _shade(hair, .7), P(1.6)))
    if hairdo == "bun":
        g += '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/><path d="M%.1f %.1f h%.1f" stroke="%s" stroke-width="%.1f"/>' % (
            hx, hy - P(26), P(12), hair, hx - P(8), hy - P(16), P(16), _shade(hair, .7), P(2.4))
    if hairdo == "cap":  # a cap from behind: the band and the opening over the nape
        cap = "#1d1d2e"
        g += ('<path d="M%.1f %.1f C%.1f %.1f %.1f %.1f %.1f %.1f Z" fill="%s"/>'
              '<path d="M%.1f %.1f q%.1f %.1f %.1f 0" fill="%s"/>'
              '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="#e94560"/>'
              % (hx - P(30), hy - P(4), hx - P(30), hy - P(50), hx + P(30), hy - P(50), hx + P(30), hy - P(4), cap,
                 hx - P(9), hy - P(4), P(9), P(-10), P(18), hair, hx - P(7), hy - P(7), P(14), P(3), P(1.5)))
    return g + '</g>'


def _mini(sky, land, people):
    """The picture on a phone screen (60 x 100): a sky, the landmark, and the travellers as small smiling heads."""
    g = '<rect width="60" height="100" fill="%s"/><rect y="55" width="60" height="45" fill="%s" opacity=".9"/>%s' % (sky, _shade(sky, 1.25), land)
    for hx, col, skin in people:
        g += ('<path d="M%s 100 q0 -14 9 -14 q9 0 9 14 z" fill="%s"/><circle cx="%s" cy="78" r="7" fill="%s"/>'
              '<path d="M%s 79 q3 3 6 0" stroke="#5a2a2a" stroke-width="1.2" fill="none" stroke-linecap="round"/>'
              '<circle cx="%s" cy="76" r=".9" fill="#2a1d17"/><circle cx="%s" cy="76" r=".9" fill="#2a1d17"/>'
              % (hx - 9, col, hx, skin, hx - 3, hx - 2.5, hx + 2.5))
    return g


def pisa():
    s = _sky(gid="sgP") + _sun(470, 70) + _cloud(90, 40, 50) + _cloud(380, 28, 40, ".35")
    # the cathedral, low behind on the left, and a line of trees
    s += ('<rect x="0" y="168" width="140" height="34" fill="#e8dcc0"/><path d="M0 168 L70 150 L140 168 z" fill="#d9caa6"/>'
          '<ellipse cx="96" cy="150" rx="26" ry="20" fill="#d9caa6"/><rect x="0" y="176" width="140" height="3" fill="#c9b48a"/>')
    s += "".join('<rect x="%d" y="182" width="7" height="14" rx="3.5" fill="#b9a479"/>' % (12 + k * 16) for k in range(8))
    s += '<rect x="0" y="198" width="%d" height="42" fill="#5e9a4c"/><rect x="0" y="198" width="%d" height="4" fill="#79b261"/>' % (W, W)
    # the leaning tower: eight tiers, leaning to the right
    t = '<g transform="rotate(5 220 200)">'
    x0, wt = 190, 60
    t += '<rect x="%d" y="40" width="%d" height="160" fill="#f1e6cf"/>' % (x0, wt)
    t += '<rect x="%d" y="40" width="14" height="160" fill="#ddcfaf"/>' % (x0 + wt - 14)
    for k in range(7):
        y = 50 + k * 21
        t += '<rect x="%d" y="%d" width="%d" height="2.4" fill="#c9b48a"/>' % (x0 - 3, y + 17, wt + 6)
        t += "".join('<rect x="%.1f" y="%d" width="5" height="11" rx="2.5" fill="#bfa97c"/>' % (x0 + 5 + a * 9.6, y + 4) for a in range(6))
    t += ('<rect x="%d" y="22" width="40" height="20" fill="#f1e6cf"/><rect x="%d" y="22" width="9" height="20" fill="#ddcfaf"/>'
          '<rect x="%d" y="40" width="%d" height="3" fill="#c9b48a"/>' % (x0 + 10, x0 + 41, x0 - 3, wt + 6))
    t += "".join('<rect x="%d" y="27" width="4.5" height="10" rx="2.2" fill="#bfa97c"/>' % (x0 + 15 + a * 8) for a in range(4))
    t += '<rect x="%d" y="190" width="%d" height="10" fill="#e4d6b6"/></g>' % (x0 - 6, wt + 12)
    s += t
    # a close-up selfie: one friend "holds up" the tower with a raised palm, the other takes the photo
    # seen from behind: one friend "holds up" the tower, the other takes the picture, the tower on the phone's screen
    tower = ('<g transform="rotate(6 30 60)"><rect x="22" y="14" width="16" height="50" fill="#f1e6cf"/>'
             + "".join('<rect x="21" y="%d" width="18" height="1.4" fill="#c9b48a"/>' % (20 + k * 7) for k in range(6)) + '</g>')
    scr = _mini("#6f5aa0", tower, ((17, "#e94560", "#e0b48f"), (40, "#00C9A7", "#8d5a3b")))
    s += back(352, 150, .95, "#e0b48f", "#e94560", "#3a2a22", hairdo="bun")
    s += _raised(352, 150, .95, "#e94560", "#e0b48f", 282, 112, -1)
    s += '<ellipse cx="281" cy="106" rx="7" ry="9.5" fill="#e0b48f"/>'  # a palm under the tower
    s += back(454, 146, 1.02, "#8d5a3b", "#00C9A7", "#1d1a20", hairdo="cap", arm=(524, 104))
    s += _phone(522, 64, 1.3, "#8d5a3b", scr, flash=7)
    return s


def wall():
    s = _sky("#1f2a5c", "#6e6aa8", "#f4b07a", gid="sgW") + _sun(120, 92, 22)
    s += ('<path d="M0 150 Q90 96 170 128 T340 108 T560 118 V240 H0z" fill="#4e7c84" opacity=".55"/>'
          '<path d="M0 172 Q110 120 220 150 T420 132 T560 150 V240 H0z" fill="#3f6b55"/>'
          '<path d="M0 206 Q140 168 300 196 T560 184 V240 H0z" fill="#2f5643"/>')
    # the wall snaking over the ridges, with watchtowers
    path = "M-10 186 Q60 150 120 160 T230 140 Q290 126 340 138 T470 120 Q520 112 570 124"
    s += ('<path d="%s" stroke="#a88f66" stroke-width="15" fill="none" stroke-linecap="round"/>'
          '<path d="%s" stroke="#c9b38a" stroke-width="10" fill="none" stroke-linecap="round"/>'
          '<path d="%s" stroke="#c9b38a" stroke-width="4" fill="none" stroke-dasharray="4 4" transform="translate(0 -7)"/>'
          % (path, path, path))
    for tx, ty in ((120, 160), (340, 138), (500, 116)):
        s += ('<rect x="%d" y="%d" width="22" height="24" fill="#bda57a"/><rect x="%d" y="%d" width="22" height="4" fill="#a88f66"/>'
              '<rect x="%d" y="%d" width="6" height="8" rx="3" fill="#5a4630"/>' % (tx - 11, ty - 26, tx - 11, ty - 26, tx - 3, ty - 18))
        s += "".join('<rect x="%d" y="%d" width="4" height="4" fill="#bda57a"/>' % (tx - 11 + k * 6, ty - 30) for k in range(4))
    # mist
    s += '<rect x="0" y="176" width="%d" height="10" fill="#e9e2f2" opacity=".18"/>' % W
    # a hiker's selfie on the wall: close up, a peace sign, the phone out of the picture
    # a hiker seen from behind, backpack on, the wall and a smiling selfie on the phone's screen
    wallm = '<path d="M0 62 Q15 48 30 56 T60 48" stroke="#c9b38a" stroke-width="5" fill="none"/><rect x="38" y="40" width="8" height="10" fill="#bda57a"/>'
    scr = _mini("#5d5d9c", wallm, ((30, "#f2c94c", "#f0c9a5"),))
    s += back(430, 136, 1.06, "#f0c9a5", "#f2c94c", "#2a1d17", hairdo="long", arm=(510, 98), pack="#3f6b55")
    s += _phone(508, 58, 1.3, "#f0c9a5", scr, flash=8)
    return s


def london():
    s = _sky("#1c2457", "#6a5aa0", "#f29a72", gid="sgL") + _sun(470, 104, 20) + _cloud(470, 40, 48, ".35")
    s += '<rect x="0" y="176" width="%d" height="64" fill="#3a4a7e"/>' % W
    s += "".join('<rect x="%d" y="%d" width="%d" height="2" fill="#9fb3e0" opacity=".45"/>' % (x, y, w)
                 for x, y, w in ((40, 190, 40), (150, 200, 60), (300, 186, 30), (420, 206, 50), (90, 214, 30), (250, 222, 44)))
    blue, stone, dark = "#5b84c4", "#ddd1b6", "#c4b593"
    b = ''
    # chains from the tower tops to the banks
    for d in ("M-10 120 Q60 168 118 100", "M442 100 Q500 168 570 120"):
        b += '<path d="%s" stroke="%s" stroke-width="5" fill="none"/>' % (d, blue)
    # the road deck and the high walkways
    b += '<rect x="0" y="160" width="%d" height="10" fill="%s"/><rect x="0" y="170" width="%d" height="3" fill="#2e3a66"/>' % (W, blue, W)
    b += '<rect x="140" y="74" width="280" height="9" fill="%s"/><rect x="140" y="88" width="280" height="9" fill="%s"/>' % (blue, blue)
    b += "".join('<line x1="%d" y1="74" x2="%d" y2="97" stroke="#3f6aa8" stroke-width="2"/>' % (150 + k * 22, 160 + k * 22) for k in range(12))
    for tx in (110, 410):
        b += ('<rect x="%d" y="58" width="40" height="122" fill="%s"/><rect x="%d" y="58" width="9" height="122" fill="%s"/>'
              % (tx, stone, tx + 31, dark))
        b += '<path d="M%d 58 L%d 30 L%d 58 z" fill="#4a5a8a"/>' % (tx + 4, tx + 20, tx + 36)
        for cx in (tx + 2, tx + 38):
            b += ('<rect x="%d" y="46" width="6" height="14" fill="%s"/><path d="M%d 46 L%d 34 L%d 46 z" fill="#4a5a8a"/>'
                  % (cx - 3, stone, cx - 3, cx, cx + 3))
        b += '<rect x="%d" y="100" width="12" height="30" rx="6" fill="#8a7b5c"/><rect x="%d" y="140" width="22" height="20" rx="3" fill="#a3916a"/>' % (tx + 14, tx + 9)
        b += '<rect x="%d" y="72" width="8" height="12" rx="4" fill="#ffd98f" opacity=".85"/>' % (tx + 16)
    s += '<g transform="translate(-86 0)">%s</g>' % b + '<rect x="470" y="160" width="90" height="10" fill="%s"/>' % blue
    # two friends cheek to cheek, the bridge behind them
    bridge = ('<rect x="8" y="26" width="9" height="34" fill="#ddd1b6"/><rect x="43" y="26" width="9" height="34" fill="#ddd1b6"/>'
              '<rect x="17" y="30" width="26" height="3" fill="#5b84c4"/><rect x="0" y="50" width="60" height="3" fill="#5b84c4"/>'
              '<path d="M8 26 l4.5 -7 l4.5 7 z M43 26 l4.5 -7 l4.5 7 z" fill="#4a5a8a"/>')
    scr = _mini("#5a5296", bridge, ((19, "#3fa7d6", "#c68d65"), (40, "#e94560", "#f0c9a5")))
    s += back(392, 152, .96, "#c68d65", "#3fa7d6", "#2a1d17", hairdo="short")
    s += back(462, 146, 1.0, "#f0c9a5", "#e94560", "#8a4a2a", hairdo="long", arm=(530, 102), hug=352)
    s += _phone(528, 62, 1.3, "#f0c9a5", scr, flash=6)
    return s


def card(key):
    body = {"selfie-pisa": pisa, "selfie-wall": wall, "selfie-london": london}[key]()
    if key == "selfie-pisa":  # the back-left card of the fan: its right side sits under the next card, so the people go left
        body = '<g transform="translate(%d 0) scale(-1 1)">%s</g>' % (W, body)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid slice">%s</svg>\n'
            % (W, H, body))


KEYS = ("selfie-pisa", "selfie-wall", "selfie-london")


# ---- the hero sky: planes and fireworks (tall picture units: x -100..1100, sky y -246..-50) ----
# the page background's planes (w187 .tp-fly: the teal and the pink one, each with a dotted trail), brighter for the night sky
PLANE_D = ('<path d="M-9 0 L6 -1.6 L9 0 L6 1.6 Z"/><path d="M-1 0 L-5 -7 L-2 -7 L4 0 L-2 7 L-5 7 Z"/>'
           '<path d="M-8 0 L-10 -3.5 L-8.5 -3.5 L-6 0 L-8.5 3.5 L-10 3.5 Z"/>')
SLOPE = -0.04  # every lane climbs the same gentle slope, so no two paths ever meet (owner: two of them were "colliding")


def _plane(y, col, dur, begin, rev=False, scale=.9):
    """A small plane on its own lane y = y0 + SLOPE * (x - 550), y0 its height mid-sky: teal ones fly left to right, pink ones right to left; the lanes
    are parallel, so whichever way and however fast they go, they never cross."""
    trail = "".join('<circle cx="%.1f" cy="0" r="1.25" fill-opacity="%.2f"/>' % (-12 - k * 7, .5 - k * .06) for k in range(8))
    ang = math.degrees(math.atan(SLOPE)) + (180 if rev else 0)
    a, b = (1250, -150) if rev else (-150, 1250)
    return ('<g fill="%s" opacity=".45"><g><animateTransform attributeName="transform" type="translate" values="%s %.1f;%s %.1f" '
            'dur="%ss" begin="%ss" repeatCount="indefinite"/><g transform="rotate(%.2f) scale(%s)">%s<g fill-opacity=".95">%s</g></g></g></g>'
            % (col, a, y + SLOPE * (a - 550), b, y + SLOPE * (b - 550), dur, begin, ang, scale, trail, PLANE_D))


def _burst(x, y, col, dur, begin, r=26):
    rays = "".join('<line x1="0" y1="0" x2="%.1f" y2="%.1f"/>' % (r * math.cos(k / 14 * 2 * math.pi), r * math.sin(k / 14 * 2 * math.pi))
                   for k in range(14))
    sparks = "".join('<circle cx="%.1f" cy="%.1f" r="1.6"/>' % (r * 1.15 * math.cos((k + .5) / 14 * 2 * math.pi),
                                                                  r * 1.15 * math.sin((k + .5) / 14 * 2 * math.pi)) for k in range(14))
    kt = "0;.28;.3;.5;.75;1"
    return ('<g opacity="0"><animate attributeName="opacity" values="0;.7;0;0;0;0" keyTimes="%s" dur="%ss" begin="%ss" '
            'repeatCount="indefinite"/><line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1.4" stroke-dasharray="3 4"/></g>'
            '<g transform="translate(%s %s)" opacity="0"><animate attributeName="opacity" values="0;0;1;.95;0;0" keyTimes="%s" '
            'dur="%ss" begin="%ss" repeatCount="indefinite"/><g stroke="%s" fill="%s" stroke-width="1.6" stroke-linecap="round" '
            'stroke-dasharray="3 3">%s%s<animateTransform attributeName="transform" type="scale" values=".1;.1;.25;1;1.2;1.2" '
            'keyTimes="%s" dur="%ss" begin="%ss" repeatCount="indefinite"/></g></g>'
            % (kt, dur, begin, x, y + 90, x, y + 10, col, x, y, kt, dur, begin, col, col, rays, sparks, kt, dur, begin))


TEAL, PINK = "#2fe0c0", "#ff6f8c"
SKY = ('<g class="ps-sky-life">' +
       # three lanes far apart, faint and small (owner: "reduce a couple of planes and make it subtle", then "a little
       # smaller, and 1-2 less in number"); negative begins put a plane in the sky from the first second
       _plane(-200, TEAL, 78, -20) + _plane(-140, PINK, 92, -50, rev=True) + _plane(-84, TEAL, 105, -80) +
       # the headline covers the left of the sky and the postcards its right, so the fireworks open at the edges
       _burst(1020, -205, "#ffd98f", 8, .5) + _burst(-30, -190, "#f7a8c0", 10, 3) + _burst(1050, -120, "#9fe6d6", 11, 5.5) +
       _burst(-50, -105, "#c7b6ff", 12, 8) + _burst(985, -160, "#ffb37a", 13, 10.5, r=20) + '</g>')
