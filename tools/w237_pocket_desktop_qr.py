#!/usr/bin/env python3
"""
w237: a "Take it to your phone" QR card beside every Pocket Guide on a computer (B398, 19 Dec 2026, from the outside
site review: on a laptop a guide is a narrow column with empty margins, and it is made for a phone). Only on wide
screens with a mouse (min-width 1100px, hover and a fine pointer) and never when opened from the Home Screen; phones
and iPads see nothing new. The QR (drawn at build time with segno, inline SVG, so it works offline) opens the same
guide with ?src=qr_desk. One block before </body> between ps-pgqr markers; idempotent (replaces its own block).
Re-run after any Pocket Guide generator, w93 or w143.  Run:  python3 -I tools/w237_pocket_desktop_qr.py
"""
import glob
import io
import os
import re

import segno

START, END = "<!--ps-pgqr:start-->", "<!--ps-pgqr:end-->"
THAI = {"bkk", "dmk", "hkt", "cnx"}  # 760px column; the Japan guides are 532px


def css(half, minw):
    return ("#pgqr{display:none}"
            "@media (min-width:" + str(minw) + "px) and (hover:hover) and (pointer:fine){"
            "#pgqr{display:block;position:fixed;z-index:30;top:50%;left:max(16px,calc(50% - " + str(half + 258) + "px));"
            "transform:translateY(-50%);"
            "width:220px;background:#fff;border:2px solid #1e2433;border-radius:18px;box-shadow:0 4px 0 #1e2433;"
            "padding:16px 16px 14px;font-family:\"Nunito\",sans-serif;color:#1e2433;text-align:center}"
            "#pgqr b{display:block;font-family:\"Fredoka\",sans-serif;font-size:1.08rem;line-height:1.2;margin:0 0 4px}"
            "#pgqr p{margin:0;font-size:.85rem;line-height:1.4;color:#4b5563}"
            "#pgqr svg{display:block;width:168px;height:168px;margin:10px auto}"
            "#pgqr button{font:inherit;font-size:.78rem;background:none;border:0;color:#6b7280;text-decoration:underline;"
            "cursor:pointer;margin-top:8px;padding:2px}}"
            "@media (display-mode:standalone){#pgqr{display:none!important}}"
            "html.pgqr-off #pgqr{display:none!important}")


def qr_svg(url):
    buf = io.BytesIO()
    segno.make(url, error="m").save(buf, kind="svg", xmldecl=False, svgns=True, nl=False, border=2, scale=4,
                                     dark="#1e2433", light="#ffffff", title=None)
    s = buf.getvalue().decode("utf-8")
    w = re.search(r'\swidth="(\d+)"', s).group(1)
    h = re.search(r'\sheight="(\d+)"', s).group(1)
    s = re.sub(r'\s(width|height)="\d+"', "", s, count=2)
    s = s.replace("<svg ", '<svg viewBox="0 0 %s %s" ' % (w, h), 1)
    return s.replace("<svg ", '<svg role="img" aria-label="QR code that opens this Pocket Guide on your phone" ', 1)


def block(key):
    half, minw = (380, 1300) if key in THAI else (266, 1100)
    url = "https://www.packsmartapp.com/%s-pocket?src=qr_desk" % key
    return (START + "<style>" + css(half, minw) + "</style>"
            '<aside id="pgqr" aria-label="Take this guide to your phone">'
            "<b>Take it to your phone</b>"
            "<p>Scan with your phone camera, then add it to your Home Screen. No app, works offline.</p>"
            + qr_svg(url) +
            '<p>Made for your phone at the airport or station.</p>'
            '<button type="button" id="pgqrX">Hide this</button></aside>'
            "<script>(function(){try{if(localStorage.getItem('pgqrOff')==='1')document.documentElement.classList.add('pgqr-off');}catch(e){}"
            "var x=document.getElementById('pgqrX');if(x)x.addEventListener('click',function(){document.documentElement.classList.add('pgqr-off');"
            "try{localStorage.setItem('pgqrOff','1');}catch(e){}if(window.pgTrack)pgTrack('pg_qr_hide',{});});"
            "if(window.matchMedia&&matchMedia('(min-width:%dpx) and (hover:hover) and (pointer:fine)').matches&&window.pgTrack)" % minw +
            
            "setTimeout(function(){if(!document.documentElement.classList.contains('pgqr-off'))pgTrack('pg_qr_view',{});},1500);})();</script>"
            + END)


def main():
    n = 0
    for p in sorted(glob.glob("public/*-pocket.html")):
        key = os.path.basename(p)[:-len("-pocket.html")]
        t = open(p, encoding="utf-8").read()
        new = block(key)
        if START in t:
            t2 = re.sub(re.escape(START) + ".*?" + re.escape(END), lambda m: new, t, flags=re.S)
        else:
            assert t.count("</body>") == 1, p
            t2 = t.replace("</body>", new + "\n</body>")
        if t2 != t:
            open(p, "w", encoding="utf-8").write(t2)
            n += 1
    print("w237: %d guide(s) changed" % n)


if __name__ == "__main__":
    main()
