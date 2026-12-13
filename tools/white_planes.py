"""White planes flying behind the paper pages (13 Dec 2026, B262, B263; owner: "can you add a white plane also? in the
background, floating around like the pink and green one?", then "the white planes should come in home, package tours,
flights, hotels, and activities too").

css(sel) returns the CSS for one element (sel, an empty <i>) that is a fixed layer of white planes: the teal plane's
shape, size, trail and angle (w187), white with the same shape in grey a hair below it, three a 600 x 500 tile, moved
one tile along their heading so the loop has no seam; still for prefers-reduced-motion. The element sits behind the
content (the caller gives it z-index or puts it inside a layer that is behind).

Used by w193 (/blog, /travel-essentials), w187 (/tours, and through it /activities, /flights, /hotels) and w180 (home).
"""


def css(sel):
    """a third plane, white with a faint grey edge so it shows on the paper (owner, 13 Dec 2026: "can you add a white
    plane also? in the background, floating around like the pink and green one?"); its own path, slower than the others"""
    import math
    from urllib.parse import quote
    W, H = 600, 500  # the teal plane's tile, so as many white planes as teal ones, at its angle (-39.8 degrees)
    ang = math.degrees(math.atan2(-H, W))
    dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    spots = ((90, 420), (450, 300), (240, 170))  # three a tile, spread out (owner: "some more white please..")
    plane = ("<path d='M-9 0 L6 -1.6 L9 0 L6 1.6 Z'/><path d='M-1 0 L-5 -7 L-2 -7 L4 0 L-2 7 L-5 7 Z'/>"
             "<path d='M-8 0 L-10 -3.5 L-8.5 -3.5 L-6 0 L-8.5 3.5 L-10 3.5 Z'/>")
    # the same plane and trail as the teal and red ones (w187): 1.15 scale, seven fading dots; white, with the same
    # shape again in grey a hair below it as a shadow, no outline, so the shape stays crisp and shows on the paper
    # (owner: "similar shape of green and pink")
    body = ""
    for x0, y0 in spots:
        body += "<g fill='#a9a294'>%s</g>" % "".join(
            "<circle cx='%.1f' cy='%.1f' r='1.3' fill-opacity='%.2f'/>" % (x0 - dx * (13 + 9 * k), y0 - dy * (13 + 9 * k), .7 - k * .08)
            for k in range(7))
        body += ("<g transform='translate(%d %d) rotate(%.1f) scale(1.15)'><g fill='#0f0f23' fill-opacity='.28' "
                 "transform='translate(.35 .55)'>%s</g><g fill='#fff'>%s</g></g>" % (x0, y0, ang, plane, plane))
    svg = ("<svg xmlns='http://www.w3.org/2000/svg' width='%d' height='%d' viewBox='0 0 %d %d'>%s</svg>" % (W, H, W, H, body))
    url = "data:image/svg+xml," + quote(svg, safe="/:=' ,.-()")
    return (sel + "{position:fixed;left:-%dpx;top:0;width:calc(100vw + %dpx);height:calc(100vh + %dpx);pointer-events:none;"
            "will-change:transform;background:url(\"%s\") 0 120px/%dpx %dpx;animation:psFlyW 85s linear infinite}\n"
            "@keyframes psFlyW{to{transform:translate(%dpx,-%dpx)}}\n" % (W, W, H, url, W, H, W, H)
            + "@media (prefers-reduced-motion:reduce){" + sel + "{animation:none}}")
