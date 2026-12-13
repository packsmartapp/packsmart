"""w193: the home page's look on /blog and /travel-essentials (13 Dec 2026, B260, owner: "inside pages ... look has to
match... background... etc").

The same look as the home page and the newer pages (/tours, /activities, w187 and w189):
- the dark menu bar (w187's menu CSS, white links, solid navy phone menu);
- the page header becomes a dark starry band across the full width (w187's hero gradient and twinkling stars) with a
  small kicker, the title in DM Sans bold and three drawn postcards from /images/tours (the same drawings as /tours);
- below it the warm paper ground with the home page's faint travel drawings (w187's tiles);
- DM Sans everywhere instead of Plus Jakarta Sans and Instrument Serif, section titles bold like the home page;
- the home page's two little planes flying across the paper (w187's plane layer, fixed behind the content), and a third, white
  one with a soft navy outline on its own slower path (tools/white_planes.py);
- the guide cards and the Pocket Guides box as see-through glass like the /tours cards (owner, 13 Dec 2026: "more transparent, glass like, translucent"): mostly clear white, a bright top edge, a teal-to-red rim; chips and search box lighter.
No words, links, prices or partner blocks change: the header keeps its own title and lines, only moved into the band.

Since 13 Dec 2026 (B265, owner: "yes do the other inside pages too") also About, Contact, Pocket Guides, Terms, Privacy
policy and Affiliate disclosure (HERO_PAGES): their header section becomes the same band, its small label the kicker,
postcards on About, Contact and Pocket Guides, a shorter text-only band on the three legal pages; their cards (About's
features, Contact's cards and form, the Pocket Guide tiles) as glass. On these pages the CSS sits in the body just before the
band, not in the head, because w129, w178 and w187 copy About's head (everything before "<!-- HERO -->"). w129 rebuilds
/pocket-guides, so run w193 after w129.

The markup move runs once (marker class="ps-ih"); the CSS block <style id="ps-inside-css"> is rewritten on every run.
Run after the scripts that patch these two pages (w59, w73, w85, w117, w69) and after w187 (it reads its CSS and stars).
Idempotent.
"""
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tile_icons as TI  # noqa: E402  the drawn card icons
import w187_tours_page as T  # noqa: E402  the menu CSS, the paper tiles and the stars
import white_planes  # noqa: E402

PUB = T.PUB
PAGES = {
    "blog.html": ("Every country we cover", ("italy", "japan", "mexico")),
    "travel-essentials.html": ("Before you fly", ("switzerland", "fuji", "singapore")),
}
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet" '
         'id="ps-inside-font">')


def die(msg):
    sys.exit("w193: " + msg)


def css_rule(prefix):
    """the lines of w187's CSS that start with prefix"""
    lines = [l for l in T.CSS.splitlines() if l.startswith(prefix)]
    if not lines:
        die("w187 CSS: no line starts with " + prefix)
    return "\n".join(lines)


def build_css():
    tiles = re.search(r'\.tp\{position:relative;isolation:isolate;(background-color:var\(--paper\);background-image:.*?);?\}\n', T.CSS, re.S)
    if not tiles:
        die("w187 CSS: the paper tiles rule was not found")
    paper = tiles.group(1).replace("var(--paper)", "#f7f2ea")
    nav = "\n".join(l for l in T.CSS.splitlines() if l.startswith((".nav,", ".nav .nav-brand", ".nav-links>a", "@media (max-width:1024px){.nav-links.open", ".mobile-menu-btn")))
    if nav.count("\n") < 4:
        die("w187 CSS: the dark menu lines were not all found")
    fly = "\n".join(l for l in T.CSS.splitlines() if l.startswith((".tp>.tp-fly::", "@keyframes tpFly", "@media (prefers-reduced-motion:reduce){.tp>.tp-fly"))
                     and ".tp-fly>i" not in l)  # w187's white planes come from white_planes here too
    if fly.count("\n") != 5:
        die("w187 CSS: the flying plane lines were not all found")
    fly = fly.replace(".tp>.tp-fly", ".ps-fly")
    # the red plane and its trail orange here (owner, 13 Dec 2026: "change the pink planes to orangish")
    fly = fly.replace("%23E94560", "%23F2902F")  # orange in w187 itself since B264; kept in case it changes back
    if fly.count("%23F2902F") != 2:
        die("w187 CSS: the orange plane colour was not found twice")
    fly = ".ps-fly{position:fixed;inset:0;z-index:-1;overflow:hidden;pointer-events:none}\n" + fly
    fly += "\n" + white_planes.css(".ps-fly>i")
    return """<style id="ps-inside-css">
/* w193 (B260): the home page's look on the inside pages */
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
.blog-card,.pocket-hub,.feature-card,.contact-card,.pga-card,.contact-form,.highlight-box{position:relative;isolation:isolate;background:radial-gradient(70%% 40%% at 15%% 0%%,rgba(255,255,255,.5),transparent 70%%),linear-gradient(160deg,rgba(255,255,255,.46),rgba(255,255,255,.12) 50%%,rgba(255,255,255,.28));border:1px solid rgba(255,255,255,.95);box-shadow:inset 0 2px 1px rgba(255,255,255,.95),inset 0 -1px 0 rgba(255,255,255,.7),inset 0 -18px 34px rgba(255,255,255,.35),0 26px 46px -26px rgba(15,15,35,.42),0 8px 18px -12px rgba(15,15,35,.18)}
.blog-card::before,.pocket-hub::before,.feature-card::before,.contact-card::before,.pga-card::before,.contact-form::before{content:"";position:absolute;inset:-1px;border-radius:inherit;padding:1px;pointer-events:none;z-index:2;background:linear-gradient(135deg,rgba(0,201,167,.75),rgba(255,255,255,.6) 30%%,rgba(255,255,255,.2) 70%%,rgba(233,69,96,.6));-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude}
.blog-card:hover{box-shadow:inset 0 2px 1px rgba(255,255,255,.95),inset 0 -18px 34px rgba(255,255,255,.35),0 30px 50px -24px rgba(15,15,35,.46),0 10px 20px -12px rgba(15,15,35,.2)}
.footer{background:#efe8dc;border-top-color:rgba(15,15,35,.06)}
.blog-card-img{height:auto!important;aspect-ratio:2/1}
.blog-card .tag{background:rgba(232,248,243,.55);border:1px solid rgba(160,225,206,.8)}
@media (min-width:761px){.blog-card,.pocket-hub,.feature-card,.contact-card,.pga-card,.contact-form,.highlight-box{-webkit-backdrop-filter:blur(3px) saturate(1.5);backdrop-filter:blur(3px) saturate(1.5)}}
.ps-ih h1 em{font-style:normal;color:#5ee6cc}
.ps-ih-text{padding-bottom:44px}.ps-ih-text .ps-ih-wrap{grid-template-columns:minmax(0,1fr)}
.pga{padding-top:2.4rem}
.contact-grid{margin-top:2.4rem;max-width:920px}
.section,.content,.pga{max-width:1180px;padding-left:max(4vw,16px);padding-right:max(4vw,16px)}
.section>h2,.section>p,.content>h2,.content>h3,.content>p,.content>ul,.content>ol,.content>.highlight-box,.pga>p{max-width:860px}
@media (min-width:900px){.features-grid{grid-template-columns:repeat(3,minmax(0,1fr))}}
.ps-ic{width:52px;height:52px;font-size:0!important;line-height:0}.contact-card .ps-ic{margin-left:auto;margin-right:auto}
.section h2,.content h2,.pga h2,.form-section h2,.faq-section h2{font-family:'DM Sans',sans-serif;font-weight:700;letter-spacing:-.02em}
.section h2 em,.content h2 em,.form-section h2 em,.faq-section h2 em,h2 em{font-style:normal;color:#00a68a}
@media (max-width:760px){.ps-ih{padding:96px 0 36px}.ps-ih-wrap{grid-template-columns:1fr;gap:20px}.ps-ih .tp-fan{height:150px;max-width:340px;width:100%%}.ps-ih .tp-pc{width:150px;border-width:5px;border-bottom-width:14px}.ps-ih .tp-pc:nth-child(3){left:auto;right:70px;top:70px}.page-wrapper{padding-top:2rem}.ps-ih-sky{-webkit-mask-image:none;mask-image:none;opacity:.55}}
</style>
""" % (paper, nav, css_rule(".tp-pc"), fly)


def pic(key):
    f = os.path.join(PUB, "images", "tours", key + ".svg")
    if not os.path.exists(f):
        die("missing drawing " + f)
    v = hashlib.sha1(open(f, encoding="utf-8").read().encode("utf-8")).hexdigest()[:8]
    return '<img class="tp-pc" src="/images/tours/%s.svg?v=%s" alt="" width="560" height="240" decoding="async">' % (key, v)


# the pages with their own header section (13 Dec 2026, B265, owner: "yes do the other inside pages too"): the section
# becomes the dark band, its small label the kicker; the legal pages get no postcards (a shorter band, text only).
# About's head and footer are copied by w129, w178 and w187 (everything before "<!-- HERO -->"), so on these pages the
# CSS goes in the body, just before the band, where those scripts do not copy it.
HERO_PAGES = {
    "about.html": ("about-hero", ("greece", "fuji", "bali")),
    "contact.html": ("contact-hero", ("portugal", "japan", "nz")),
    "pocket-guides.html": ("pga-hero", ("fuji", "kansai", "hokkaido")),
    "terms.html": ("page-hero", ()),
    "privacy-policy.html": ("page-hero", ()),
    "affiliate-disclosure.html": ("page-hero", ()),
    "how-we-check.html": ("page-hero", ()),  # w194, 13 Dec 2026 (B273)
}


def hero(kick, inner, keys):
    sky = ('<svg class="ps-ih-sky" viewBox="-100 -250 1200 210" preserveAspectRatio="xMidYMid slice" aria-hidden="true" '
           'focusable="false">%s</svg>' % T.STARS)
    if not keys:
        return ('<section class="ps-ih ps-ih-text">%s<div class="ps-ih-wrap"><div><p class="ps-ih-kick">%s</p>%s</div></div></section>\n'
                % (sky, kick, inner))
    return ('<section class="ps-ih">%s<div class="ps-ih-wrap"><div><p class="ps-ih-kick">%s</p>%s</div>'
            '<div class="tp-fan" aria-hidden="true">%s</div></div></section>\n'
            % (sky, kick, inner, "".join(pic(k) for k in keys)))


# the emoji on About's and Contact's cards become drawings (owner, 13 Dec 2026: "icons are dated"), by the card's title
CARD_ICONS = {
    "Smart Itinerary": "list", "Visa & Documents": "passport", "Safety Alerts": "shield", "Budget Breakdown": "money",
    "Local Tips": "map", "5 Travel Modes": "plane", "Flights": "plane", "Hotels": "house", "Tours & Activities": "ticket",
    "eSIM & Connectivity": "wifi", "Car Rentals": "car", "Travel Insurance": "shield",
    "Email Us": "mail", "Report a Bug": "bug", "Feature Request": "bulb",
}


def card_icons(name, s):
    def rep(m):
        title = m.group(3)
        if title not in CARD_ICONS:
            die(name + ": no drawing for the card " + title)
        return '<div class="icon ps-ic">%s</div>%s<h3>%s</h3>' % (TI.DRAW[CARD_ICONS[title]], m.group(2), title)
    return re.sub(r'<div class="icon(?: ps-ic)?">(.*?)</div>(\s*)<h3>(.*?)</h3>', rep, s, flags=re.S)


def hero_page(name, cls, keys, css):
    path = os.path.join(PUB, name)
    s = open(path, encoding="utf-8").read()
    old = s
    if 'class="ps-ih' not in s:
        m = re.search(r'<section class="%s">(.*?)</section>\n?' % cls, s, re.S)
        if not m:
            die(name + ": the header section ." + cls + " was not found")
        inner = m.group(1).strip()
        k = re.match(r'<span class="(?:tag|pga-pill)">(.*?)</span>\s*', inner, re.S)
        if not k:
            die(name + ": the header's small label was not found")
        kick, inner = k.group(1), inner[k.end():]
        if inner.count("<h1>") != 1:
            die(name + ": the title was not found")
        band = hero(kick, inner, keys) + '<div class="ps-fly" aria-hidden="true"><i></i></div>\n'
        if cls == "pga-hero":  # inside the page's main column: the band goes before it, across the full width
            s = s[:m.start()] + s[m.end():]
            if s.count('<main class="pga">') != 1:
                die(name + ": <main class=\"pga\"> not found once")
            s = s.replace('<main class="pga">', band + '<main class="pga">', 1)
        else:
            s = s[:m.start()] + band + s[m.end():]
    elif keys:  # keep the postcards current
        s, n = re.subn(r'<div class="tp-fan" aria-hidden="true">.*?</div></div></section>',
                       lambda _: '<div class="tp-fan" aria-hidden="true">%s</div></div></section>' % "".join(pic(k) for k in keys), s, count=1, flags=re.S)
        if n != 1:
            die(name + ": the postcards were not found")
    s = card_icons(name, s)
    s = re.sub(r'<style id="ps-inside-css">.*?</style>\n', "", s, flags=re.S)
    s = s.replace(FONTS + "\n", "")
    if s.count('<section class="ps-ih') != 1:
        die(name + ": the band was not found once")
    s = s.replace('<section class="ps-ih', FONTS + "\n" + css + '<section class="ps-ih', 1)
    if s != old:
        open(path, "w", encoding="utf-8").write(s)
        print("w193: updated public/" + name)
    else:
        print("w193: public/%s already up to date" % name)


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
            print("w193: updated public/" + name)
        else:
            print("w193: public/%s already up to date" % name)


    for name, (cls, keys) in HERO_PAGES.items():
        hero_page(name, cls, keys, css)


if __name__ == "__main__":
    main()
