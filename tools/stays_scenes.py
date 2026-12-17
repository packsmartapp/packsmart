"""The drawn scenes for the where-to-stay pages (w222) and their banners (w223): the Tokyo skyline at dusk and the
Northern Alps over Hakuba. Our own drawings, no photos."""


def skyline(gid="tsg", cls="ts-sky"):
    towers = [(0, 120, 70), (60, 80, 55), (110, 40, 60), (165, 95, 45), (205, 20, 70), (270, 70, 50), (315, 55, 40),
              (350, 0, 64), (410, 60, 48), (452, 30, 58), (505, 85, 42), (542, 50, 66), (604, 100, 40), (640, 35, 54),
              (690, 75, 60), (745, 15, 50), (790, 90, 44), (830, 45, 62), (888, 110, 40), (924, 60, 56), (976, 95, 48),
              (1020, 40, 60), (1076, 105, 52), (1124, 70, 46), (1166, 120, 34)]
    out = ['<svg class="%s" viewBox="0 0 1200 200" preserveAspectRatio="xMidYMax slice" aria-hidden="true">' % cls,
           '<defs><linearGradient id="%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f0f23"/>'
           '<stop offset="1" stop-color="#2a2552"/></linearGradient></defs><rect width="1200" height="200" fill="url(#%s)"/>' % (gid, gid),
           '<circle cx="980" cy="70" r="26" fill="#E94560" opacity=".85"/>']
    for i, (x, y, w) in enumerate(towers):
        top = 40 + y
        out.append('<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (x, top, w, 200 - top, "#1b1a3a" if i % 2 else "#24224a"))
        for wy in range(top + 10, 196, 14):
            for wx in range(x + 6, x + w - 6, 10):
                if (wx * 7 + wy * 3 + i) % 5 == 0:
                    out.append('<rect x="%d" y="%d" width="4" height="5" fill="#f5d27a" opacity=".8"/>' % (wx, wy))
    out.append('</svg>')
    return "".join(out)


# Hakuba: the Northern Alps at dusk over the valley, snow on the peaks, lit chalet windows (our own drawing)
def mountains(gid="tsg", cls="ts-sky"):
    out = ['<svg class="%s" viewBox="0 0 1200 200" preserveAspectRatio="xMidYMax slice" aria-hidden="true">' % cls,
           '<defs><linearGradient id="%s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f0f23"/>'
           '<stop offset="1" stop-color="#2a2552"/></linearGradient></defs><rect width="1200" height="200" fill="url(#%s)"/>' % (gid, gid),
           '<circle cx="980" cy="56" r="22" fill="#E94560" opacity=".85"/>']
    # far range: the peaks with snow caps
    peaks = [(-40, 150), (90, 62), (210, 120), (330, 40), (470, 110), (590, 52), (720, 104), (850, 30), (990, 96), (1110, 58), (1260, 150)]
    pts = " ".join("%d,%d" % p for p in peaks)
    out.append('<polygon points="%s 1260,200 -40,200" fill="#2f2c5c"/>' % pts)
    for (x0, y0), (x1, y1), (x2, y2) in zip(peaks, peaks[1:], peaks[2:]):
        if y1 < y0 and y1 < y2:   # a summit: a snow cap a third of the way down each side
            out.append('<polygon points="%d,%d %d,%d %d,%d %d,%d %d,%d" fill="#eef1fb" opacity=".92"/>' % (
                x1 + (x0 - x1) * .3, y1 + (y0 - y1) * .3, x1, y1, x1 + (x2 - x1) * .3, y1 + (y2 - y1) * .3,
                x1 + (x2 - x1) * .14, y1 + (y2 - y1) * .22, x1 + (x0 - x1) * .12, y1 + (y0 - y1) * .24))
    # near ridge and the snowy valley floor
    out.append('<path d="M0 160 Q150 128 300 150 T600 146 T900 152 T1200 140 V200 H0Z" fill="#1b1a3a"/>')
    out.append('<path d="M0 184 Q300 172 600 182 T1200 178 V200 H0Z" fill="#dfe4f2"/>')
    # small firs and chalets with lit windows
    for x in range(30, 1200, 74):
        h = 18 + (x * 7) % 14
        out.append('<polygon points="%d,%d %d,%d %d,%d" fill="#14132c"/>' % (x, 176 - h, x - 8, 178, x + 8, 178))
    for x in (160, 420, 640, 880, 1080):
        out.append('<rect x="%d" y="160" width="34" height="20" fill="#24224a"/><polygon points="%d,162 %d,146 %d,162" fill="#eef1fb"/>'
                   '<rect x="%d" y="166" width="7" height="7" fill="#f5d27a"/><rect x="%d" y="166" width="7" height="7" fill="#f5d27a" opacity=".7"/>'
                   % (x, x - 5, x + 17, x + 39, x + 6, x + 21))
    out.append('</svg>')
    return "".join(out)
