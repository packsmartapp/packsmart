"""Selfie postcards and hero-sky life for the /tours look (12 Dec 2026, owner: "in these 3 photos, maybe you can have
some selfie kind of photos of people/characters - in front of pisa, or china wall, or london bridge", and "please have
the subtle planes going through, some more firecrackers").

card(key) returns a 560 x 240 SVG (the 7:3 postcard size of the /tours hero fan): our own drawings, faceless figures
like the walking group (no faces, no real people), a landmark behind them at dusk. Keys: "selfie-pisa",
"selfie-wall", "selfie-london".

SKY is extra SVG for the tall hero picture (w187 TALL_VB, sky y -246..-50): two or three small planes crossing slowly
with a blinking light and a faint contrail, and a few fireworks that open now and then, kept to the top and right so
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


def figure(x, y, s, skin, shirt, pants, hair, left="hip", hairdo="short", flash=0.0, right="phone"):
    """A faceless figure facing us, feet at (x, y), about 92*s tall. The right arm (our right) holds a phone up for a
    selfie. left: "push" (palm up and out to our left, holding up the tower), "peace", "wave", "hip", "hug".
    right: "phone" (the selfie), "hip", or "shoulder" (an arm round the friend on our right)."""
    def P(v): return v * s
    hip, sh, hc = y - P(40), y - P(66), y - P(78)
    g = '<g>'
    # legs and shoes
    for dx in (-5.5, 5.5):
        g += ('<path d="M%.1f %.1f l%.1f 0 l%.1f %.1f l%.1f 0 z" fill="%s"/>' % (x + P(dx) - P(4), hip, P(8), -P(.5) if dx < 0 else P(.5),
              P(38), -P(7), pants))
        g += '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="#2b2733"/>' % (x + P(dx), y - P(1), P(5.5), P(2.4))
    # torso
    g += ('<path d="M%.1f %.1f Q%.1f %.1f %.1f %.1f L%.1f %.1f L%.1f %.1f Z" fill="%s"/>'
          % (x - P(11), sh + P(2), x, sh - P(3), x + P(11), sh + P(2), x + P(9), hip + P(2), x - P(9), hip + P(2), shirt))
    if right == "hip":
        g += ('<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f" stroke="%s" stroke-width="%.1f" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
              % (x + P(9), sh + P(3), x + P(17), sh + P(16), x + P(9), hip, shirt, P(5.5)))
    elif right == "shoulder":
        g += ('<path d="M%.1f %.1f Q%.1f %.1f %.1f %.1f" stroke="%s" stroke-width="%.1f" fill="none" stroke-linecap="round"/>'
              % (x + P(9), sh + P(3), x + P(24), sh - P(6), x + P(42), sh + P(1), shirt, P(5.5)))
    # right arm up to the phone
    ax, ay = x + P(30), sh - P(42)
    if right == "phone":
      g += ('<path d="M%.1f %.1f Q%.1f %.1f %.1f %.1f" stroke="%s" stroke-width="%.1f" fill="none" stroke-linecap="round"/>'
          % (x + P(9), sh + P(3), x + P(28), sh - P(6), ax, ay + P(4), shirt, P(5.5)))
      g += '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (ax, ay + P(3), P(3), skin)
      g += ('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="#1d1d2e" transform="rotate(-12 %.1f %.1f)"/>'
          '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#7c8fb8"/>'
          % (ax - P(5), ay - P(9), P(10), P(16), P(2), ax, ay, ax - P(1.6), ay - P(5), P(1.3)))
    if flash and right == "phone":
        g += ('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#fff" opacity="0"><animate attributeName="opacity" '
              'values="0;0;.95;0;0" keyTimes="0;.9;.92;.96;1" dur="%ss" repeatCount="indefinite"/></circle>'
              % (ax + P(1.5), ay - P(5), P(7), flash))
    # left arm
    sx, sy = x - P(9), sh + P(3)
    if left == "push":
        ex, ey = x - P(34), sh - P(30)
        g += ('<path d="M%.1f %.1f Q%.1f %.1f %.1f %.1f" stroke="%s" stroke-width="%.1f" fill="none" stroke-linecap="round"/>'
              '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>'
              % (sx, sy, x - P(30), sh - P(2), ex, ey, shirt, P(5.5), ex - P(1), ey - P(2), P(3.6), P(2.4), skin))
    elif left == "peace":
        ex, ey = x - P(20), sh - P(26)
        g += ('<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f" stroke="%s" stroke-width="%.1f" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
              '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>'
              '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>'
              '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>'
              % (sx, sy, x - P(22), sh + P(10), ex, ey + P(3), shirt, P(5.5), ex, ey + P(2), P(3), skin,
                 ex - P(1), ey, ex - P(4), ey - P(8), skin, P(1.8), ex + P(1), ey, ex + P(2.5), ey - P(8.5), skin, P(1.8)))
    elif left == "wave":
        ex, ey = x - P(24), sh - P(34)
        g += ('<path d="M%.1f %.1f Q%.1f %.1f %.1f %.1f" stroke="%s" stroke-width="%.1f" fill="none" stroke-linecap="round"/>'
              '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>'
              % (sx, sy, x - P(26), sh + P(2), ex, ey, shirt, P(5.5), ex, ey - P(1), P(3.2), skin))
    elif left == "hug":  # an arm round the friend on our left
        g += ('<path d="M%.1f %.1f Q%.1f %.1f %.1f %.1f" stroke="%s" stroke-width="%.1f" fill="none" stroke-linecap="round"/>'
              % (sx, sy, x - P(18), sh - P(4), x - P(32), sh + P(2), shirt, P(5.5)))
    else:
        g += ('<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f" stroke="%s" stroke-width="%.1f" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
              % (sx, sy, x - P(17), sh + P(16), x - P(9), hip, shirt, P(5.5)))
    # neck, head and hair (no face)
    g += '<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s"/>' % (x - P(2.2), hc + P(6), P(4.4), P(6), skin)
    if hairdo == "long":
        g += ('<path d="M%.1f %.1f q0 %.1f %.1f %.1f h%.1f q%.1f -%.1f %.1f -%.1f z" fill="%s"/>'
              % (x - P(9), hc - P(2), P(16), P(2), P(18), P(14), P(2), P(2), P(2), P(18), hair))
    g += '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>' % (x, hc, P(8.6), skin)
    if hairdo == "cap":
        g += ('<path d="M%.1f %.1f a%.1f %.1f 0 0 1 %.1f 0 z" fill="%s"/><rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" rx="%.1f" fill="%s"/>'
              % (x - P(8.8), hc - P(1.5), P(8.8), P(8.8), P(17.6), hair, x - P(4), hc - P(2.6), P(15), P(2.4), P(1.2), hair))
    elif hairdo == "bun":
        g += ('<path d="M%.1f %.1f a%.1f %.1f 0 0 1 %.1f 0 q-%.1f -%.1f -%.1f 0 z" fill="%s"/><circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>'
              % (x - P(8.8), hc - P(.5), P(8.8), P(8.8), P(17.6), P(8.8), P(4), P(17.6), hair, x, hc - P(10), P(4.2), hair))
    else:
        g += ('<path d="M%.1f %.1f a%.1f %.1f 0 0 1 %.1f 0 q-%.1f -%.1f -%.1f 0 z" fill="%s"/>'
              % (x - P(8.8), hc - P(.5), P(8.8), P(8.8), P(17.6), P(8.8), P(4.5), P(17.6), hair))
    return g + '</g>'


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
    # holding the tower up, and taking the photo of it
    s += figure(318, 232, 1.15, "#e0b48f", "#e94560", "#2f3e66", "#3a2a22", left="push", hairdo="bun", right="hip")
    s += figure(420, 236, 1.25, "#8d5a3b", "#00C9A7", "#3b3b4f", "#1d1a20", left="peace", hairdo="cap", flash=7)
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
    # a walker taking a selfie on the wall
    s += ('<path d="M360 240 Q430 196 560 202 V240z" fill="#c9b38a"/><path d="M360 240 Q430 196 560 202" stroke="#a88f66" '
          'stroke-width="4" fill="none"/>')
    s += figure(444, 236, 1.3, "#f0c9a5", "#f2c94c", "#4a5a7a", "#2a1d17", left="wave", hairdo="long", flash=8)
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
    s += b
    # the embankment wall and two friends taking a selfie
    s += '<rect x="290" y="206" width="270" height="34" fill="#6d6a7e"/><rect x="290" y="204" width="270" height="5" fill="#8b88a0"/>'
    s += figure(400, 240, 1.2, "#c68d65", "#3fa7d6", "#2f3e66", "#2a1d17", left="hip", hairdo="short", right="shoulder")
    s += figure(472, 240, 1.25, "#f0c9a5", "#e94560", "#3b3b4f", "#8a4a2a", left="peace", hairdo="long", flash=6)
    return s


def card(key):
    body = {"selfie-pisa": pisa, "selfie-wall": wall, "selfie-london": london}[key]()
    if key == "selfie-pisa":  # the back-left card of the fan: its right side sits under the next card, so the people go left
        body = '<g transform="translate(%d 0) scale(-1 1)">%s</g>' % (W, body)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid slice">%s</svg>\n'
            % (W, H, body))


KEYS = ("selfie-pisa", "selfie-wall", "selfie-london")


# ---- the hero sky: planes and fireworks (tall picture units: x -100..1100, sky y -246..-50) ----
def _plane(y, dur, begin, rev=False, scale=1.0):
    """A small airliner crossing the sky, nav light blinking, a faint contrail behind it."""
    p = ('<g transform="scale(%s)"><path d="M-30 0 L-24 -2 L14 -2 Q22 -2 24 0 Q22 2 14 2 L-24 2 Z" fill="#e8e6f5"/>'
         '<path d="M-4 0 L-14 11 L-8 11 L6 1 Z M-4 0 L-14 -11 L-8 -11 L6 -1 Z" fill="#cfcce4"/>'
         '<path d="M-24 0 L-30 -7 L-26 -7 L-20 -1 Z" fill="#cfcce4"/>'
         '<circle cx="-14" cy="11" r="1.4" fill="#ff6b6b"><animate attributeName="opacity" values="1;0;1" dur="1.2s" repeatCount="indefinite"/></circle>'
         '<line x1="-34" y1="0" x2="-150" y2="0" stroke="#e8e6f5" stroke-opacity=".22" stroke-width="2" stroke-dasharray="6 5"/></g>' % scale)
    a, b = (1200, -200) if rev else (-200, 1200)
    flip = ' transform="scale(-1 1)"' if rev else ""
    return ('<g opacity=".7"><g><animateTransform attributeName="transform" type="translate" values="%s %s;%s %s" '
            'dur="%ss" begin="%ss" repeatCount="indefinite"/><g%s>%s</g></g></g>' % (a, y, b, y - 30, dur, begin, flip, p))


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


SKY = ('<g class="ps-sky-life">' +
       _plane(-212, 46, 0) + _plane(-150, 58, 21, rev=True, scale=.8) + _plane(-232, 70, 38, scale=.65) +
       # the headline covers the left of the sky and the postcards its right, so the fireworks open at the edges
       _burst(1020, -205, "#ffd98f", 8, .5) + _burst(-30, -190, "#f7a8c0", 10, 3) + _burst(1050, -120, "#9fe6d6", 11, 5.5) +
       _burst(-50, -105, "#c7b6ff", 12, 8) + _burst(985, -160, "#ffb37a", 13, 10.5, r=20) + '</g>')
