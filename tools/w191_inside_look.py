"""w191: the home page's look on /blog and /travel-essentials (13 Dec 2026, B260, owner: "inside pages ... look has to
match... background... etc").

The same look as the home page and the newer pages (/tours, /activities, w187 and w189):
- the dark menu bar (w187's menu CSS, white links, solid navy phone menu);
- the page header becomes a dark starry band across the full width (w187's hero gradient and twinkling stars) with a
  small kicker, the title in DM Sans bold and three drawn postcards from /images/tours (the same drawings as /tours);
- below it the warm paper ground with the home page's faint travel drawings (w187's tiles);
- DM Sans everywhere instead of Plus Jakarta Sans and Instrument Serif, section titles bold like the home page;
- the home page's two little planes flying across the paper (w187's plane layer, fixed behind the content), and a third, white
  one with a soft navy outline on its own slower path (white_plane());
- the guide cards and the Pocket Guides box as see-through glass like the /tours cards (owner, 13 Dec 2026: "more transparent, glass like, translucent"): mostly clear white, a bright top edge, a teal-to-red rim; chips and search box lighter.
No words, links, prices or partner blocks change: the header keeps its own title and lines, only moved into the band.

The markup move runs once (marker class="ps-ih"); the CSS block <style id="ps-inside-css"> is rewritten on every run.
Run after the scripts that patch these two pages (w59, w73, w85, w117, w69) and after w187 (it reads its CSS and stars).
Idempotent.
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w187_tours_page as T  # noqa: E402  the menu CSS, the paper tiles and the stars

PUB = T.PUB
PAGES = {
    "blog.html": ("Every country we cover", ("italy", "japan", "mexico")),
    "travel-essentials.html": ("Before you fly", ("switzerland", "fuji", "singapore")),
}
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet" '
         'id="ps-inside-font">')


def die(msg):
    sys.exit("w191: " + msg)


def css_rule(prefix):
    """the lines of w187's CSS that start with prefix"""
    lines = [l for l in T.CSS.splitlines() if l.startswith(prefix)]
    if not lines:
        die("w187 CSS: no line starts with " + prefix)
    return "\n".join(lines)


def white_plane():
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
    return (".ps-fly>i{position:fixed;left:-%dpx;top:0;width:calc(100vw + %dpx);height:calc(100vh + %dpx);pointer-events:none;"
            "will-change:transform;background:url(\"%s\") 0 120px/%dpx %dpx;"
            "animation:psFlyW 85s linear infinite}\n@keyframes psFlyW{to{transform:translate(%dpx,-%dpx)}}\n"
            "@media (prefers-reduced-motion:reduce){.ps-fly>i{animation:none}}"
            % (W, W, H, url, W, H, W, H))


def build_css():
    tiles = re.search(r'\.tp\{position:relative;isolation:isolate;(background-color:var\(--paper\);background-image:.*?);?\}\n', T.CSS, re.S)
    if not tiles:
        die("w187 CSS: the paper tiles rule was not found")
    paper = tiles.group(1).replace("var(--paper)", "#f7f2ea")
    nav = "\n".join(l for l in T.CSS.splitlines() if l.startswith((".nav,", ".nav .nav-brand", ".nav-links>a", "@media (max-width:1024px){.nav-links.open", ".mobile-menu-btn")))
    if nav.count("\n") < 4:
        die("w187 CSS: the dark menu lines were not all found")
    fly = "\n".join(l for l in T.CSS.splitlines() if l.startswith((".tp>.tp-fly::", "@keyframes tpFly", "@media (prefers-reduced-motion:reduce){.tp>.tp-fly")))
    if fly.count("\n") != 5:
        die("w187 CSS: the flying plane lines were not all found")
    fly = fly.replace(".tp>.tp-fly", ".ps-fly")
    # the red plane and its trail orange here (owner, 13 Dec 2026: "change the pink planes to orangish")
    assert fly.count("%23E94560") == 2, "w187 CSS: the red plane colour was not found twice"
    fly = fly.replace("%23E94560", "%23F2902F")
    fly = ".ps-fly{position:fixed;inset:0;z-index:-1;overflow:hidden;pointer-events:none}\n" + fly
    fly += "\n" + white_plane()
    return """<style id="ps-inside-css">
/* w191 (B260): the home page's look on the inside pages */
:root{--font-body:'DM Sans',sans-serif;--font-display:'DM Sans',sans-serif;--bg:#f7f2ea;--text:#0f0f23}
body{font-family:'DM Sans',sans-serif;%s}
%s
.nav{background:rgba(15,15,35,.94)}
.nav-links a::after{background:#5ee6cc}
.ps-ih{position:relative;overflow:hidden;color:#fff;padding:112px 0 56px;background:radial-gradient(45%% 60%% at 92%% 0%%,rgba(0,201,167,.22),transparent 70%%),radial-gradient(40%% 55%% at 0%% 100%%,rgba(233,69,96,.2),transparent 70%%),radial-gradient(120%% 90%% at 70%% 10%%,#24275a 0%%,#13142e 55%%,#0b0b1d 100%%)}
.ps-ih-sky{position:absolute;inset:0;width:100%%;height:100%%;pointer-events:none;-webkit-mask-image:linear-gradient(90deg,rgba(0,0,0,.3) 8%%,rgba(0,0,0,.3) 52%%,#000 70%%);mask-image:linear-gradient(90deg,rgba(0,0,0,.3) 8%%,rgba(0,0,0,.3) 52%%,#000 70%%)}
.ps-ih-wrap{position:relative;z-index:1;max-width:1180px;margin:0 auto;padding-left:max(4vw,16px);padding-right:max(4vw,16px);display:grid;grid-template-columns:minmax(0,1fr) 400px;gap:32px;align-items:center}
.ps-ih .ps-ih-kick{color:#5ee6cc;font-size:.92rem!important;font-weight:700;font-size:.92rem;margin:0 0 10px}
.ps-ih h1{font-family:'DM Sans',sans-serif;font-weight:700;font-size:clamp(2.1rem,4.6vw,3.3rem);line-height:1.05;letter-spacing:-.025em;margin:0 0 14px;color:#fff}
.ps-ih p{color:#d9dcef;font-size:1.1rem;line-height:1.55;max-width:640px;margin:0}
.ps-ih p+p{margin-top:.6rem;font-size:.98rem!important}
.ps-ih a{color:#5ee6cc!important}
.ps-ih .tp-fan{position:relative;height:270px}
%s
%s\n.page-wrapper{max-width:1180px;padding-top:2.8rem;padding-left:max(4vw,16px);padding-right:max(4vw,16px)}
@media (min-width:1100px){.blog-grid{grid-template-columns:repeat(3,minmax(0,1fr))}.blog-card h2{font-size:1.3rem;line-height:1.25}.blog-card-body{padding:1.3rem 1.5rem 1.6rem}}
.te-section h2.te-h,.pocket-hub h2{font-family:'DM Sans',sans-serif;font-weight:700;letter-spacing:-.02em;color:#0f0f23}
.te-section h2.te-h{font-size:clamp(1.6rem,3vw,2.1rem)}
.pocket-hub h2 em{font-family:'DM Sans',sans-serif;font-style:normal}
.filter-label{color:#0f0f23}
.filter-btn,.cty-btn,.te-jump a{background:rgba(255,255,255,.6);border-color:rgba(15,15,35,.12)}
.filter-btn.active,.cty-btn.active{background:#00C9A7;border-color:#00C9A7;color:#fff}
.blog-card,.pocket-hub{position:relative;isolation:isolate;background:radial-gradient(70%% 40%% at 15%% 0%%,rgba(255,255,255,.5),transparent 70%%),linear-gradient(160deg,rgba(255,255,255,.46),rgba(255,255,255,.12) 50%%,rgba(255,255,255,.28));border:1px solid rgba(255,255,255,.95);box-shadow:inset 0 2px 1px rgba(255,255,255,.95),inset 0 -1px 0 rgba(255,255,255,.7),inset 0 -18px 34px rgba(255,255,255,.35),0 26px 46px -26px rgba(15,15,35,.42),0 8px 18px -12px rgba(15,15,35,.18)}
.blog-card::before,.pocket-hub::before{content:"";position:absolute;inset:-1px;border-radius:inherit;padding:1px;pointer-events:none;z-index:2;background:linear-gradient(135deg,rgba(0,201,167,.75),rgba(255,255,255,.6) 30%%,rgba(255,255,255,.2) 70%%,rgba(233,69,96,.6));-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude}
.blog-card:hover{box-shadow:inset 0 2px 1px rgba(255,255,255,.95),inset 0 -18px 34px rgba(255,255,255,.35),0 30px 50px -24px rgba(15,15,35,.46),0 10px 20px -12px rgba(15,15,35,.2)}
.footer{background:#efe8dc;border-top-color:rgba(15,15,35,.06)}
.blog-card-img{height:auto!important;aspect-ratio:2/1}
.blog-card .tag{background:rgba(232,248,243,.55);border:1px solid rgba(160,225,206,.8)}
@media (min-width:761px){.blog-card,.pocket-hub{-webkit-backdrop-filter:blur(3px) saturate(1.5);backdrop-filter:blur(3px) saturate(1.5)}}
@media (max-width:760px){.ps-ih{padding:96px 0 36px}.ps-ih-wrap{grid-template-columns:1fr;gap:20px}.ps-ih .tp-fan{height:150px;max-width:340px;width:100%%}.ps-ih .tp-pc{width:150px;border-width:5px;border-bottom-width:14px}.ps-ih .tp-pc:nth-child(3){left:auto;right:70px;top:70px}.page-wrapper{padding-top:2rem}.ps-ih-sky{-webkit-mask-image:none;mask-image:none;opacity:.55}}
</style>
""" % (paper, nav, css_rule(".tp-pc"), fly)


def pic(key):
    f = os.path.join(PUB, "images", "tours", key + ".svg")
    if not os.path.exists(f):
        die("missing drawing " + f)
    v = hashlib.sha1(open(f, encoding="utf-8").read().encode("utf-8")).hexdigest()[:8]
    return '<img class="tp-pc" src="/images/tours/%s.svg?v=%s" alt="" width="560" height="240" decoding="async">' % (key, v)


def hero(kick, inner, keys):
    sky = ('<svg class="ps-ih-sky" viewBox="-100 -250 1200 210" preserveAspectRatio="xMidYMid slice" aria-hidden="true" '
           'focusable="false">%s</svg>' % T.STARS)
    return ('<section class="ps-ih">%s<div class="ps-ih-wrap"><div><p class="ps-ih-kick">%s</p>%s</div>'
            '<div class="tp-fan" aria-hidden="true">%s</div></div></section>\n'
            % (sky, kick, inner, "".join(pic(k) for k in keys)))


def main():
    css = build_css()
    for name, (kick, keys) in PAGES.items():
        path = os.path.join(PUB, name)
        s = open(path, encoding="utf-8").read()
        old = s
        if 'class="ps-ih"' not in s:
            m = re.search(r'(<div class="page-wrapper">\s*)<div class="page-header">\s*(.*?)\s*</div>\n', s, re.S)
            if not m:
                die(name + ": the page header inside the page wrapper was not found")
            inner = m.group(2)
            inner, n = re.subn(r'<h1>(\w+) <em style="font-family:var\(--font-display\);font-style:italic;">(\w+)</em></h1>',
                               r'<h1>\1 \2</h1>', inner)
            if n != 1:
                die(name + ": the title was not found")
            s = s[:m.start()] + hero(kick, inner, keys) + m.group(1) + s[m.end():]
        else:  # keep the postcards current
            s, n = re.subn(r'<div class="tp-fan" aria-hidden="true">.*?</div></div></section>',
                           lambda _: '<div class="tp-fan" aria-hidden="true">%s</div></div></section>' % "".join(pic(k) for k in keys), s, count=1, flags=re.S)
            if n != 1:
                die(name + ": the postcards were not found")
        s, n = re.subn(r'<p class="ps-ih-kick">[^<]*</p>', '<p class="ps-ih-kick">%s</p>' % kick, s, count=1)
        if n != 1:
            die(name + ": the kicker was not found")
        if '<div class="ps-fly" aria-hidden="true"></div>' in s:
            s = s.replace('<div class="ps-fly" aria-hidden="true"></div>', '<div class="ps-fly" aria-hidden="true"><i></i></div>', 1)
        if 'class="ps-fly"' not in s:
            s, n = re.subn(r'(</section>\n)(<div class="page-wrapper">)', r'\1<div class="ps-fly" aria-hidden="true"><i></i></div>\n\2', s, count=1)
            if n != 1:
                die(name + ": the place for the planes was not found")
        s = re.sub(r'<style id="ps-inside-css">.*?</style>\n', "", s, flags=re.S)
        if 'id="ps-inside-font"' not in s:
            s = s.replace("</head>", FONTS + "\n</head>", 1)
        if s.count("</head>") != 1:
            die(name + ": </head> not found once")
        s = s.replace("</head>", css + "</head>", 1)
        if s != old:
            open(path, "w", encoding="utf-8").write(s)
            print("w191: updated public/" + name)
        else:
            print("w191: public/%s already up to date" % name)


if __name__ == "__main__":
    main()
