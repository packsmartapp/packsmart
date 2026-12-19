#!/usr/bin/env python3
"""
w238: Travel Essentials as compact rows (B399, 19 Dec 2026, from the outside site review: "a long, repetitive list
of identical cards reads as a content dump"). CSS only, in one <style id="ps-te-compact"> before </head>: inside the
page's sections (.te-section) each article card becomes a row, a small picture on the left and the tag, title, a
two-line summary, date and the "Pocket Guide Inside" strip on the right; one column on phones, two from 900px. The
SafetyWing card (.sw-te) and the hubs, pocket-guide box and filters keep their look. No words, links or partner blocks
change. Idempotent (replaces its own block). Re-run after w37, w59, w117 or w193.
Run:  python3 -I tools/w238_essentials_compact.py
"""
import re

P = "public/travel-essentials.html"
C = ".te-section .blog-card:not(.sw-te)"
TITLE_CARDS = ("new-chitose-airport", "hiroshima-station", "hakata-station", "kanazawa-station", "takayama-station",
               "nagoya-station", "shibuya-station")
CSS = ("<style id=\"ps-te-compact\">"
       ".te-section .blog-grid{display:grid;grid-template-columns:1fr;gap:12px}"
       "@media (min-width:900px){.te-section .blog-grid{grid-template-columns:1fr 1fr;gap:14px}}"
       + C + "{display:grid;grid-template-columns:132px minmax(0,1fr);align-items:stretch;border-radius:14px}"
       + C + ":hover{transform:translateY(-2px)}"
       + C + ">.blog-card-img," + C + ">.pg-ph{width:132px;height:100%!important;min-height:132px;aspect-ratio:auto;"
       "object-fit:cover;border-radius:0}"
       + C + ">.pg-ph{padding:8px}" + C + ">.pg-ph b{font-size:1.25rem;letter-spacing:.06em}" + C + ">.pg-ph i{font-size:.72rem}"
       + C + " .blog-card-body{padding:12px 16px 13px;display:flex;flex-direction:column;min-width:0}"
       + C + " .tag{margin:0 0 6px;font-size:.64rem;padding:.15rem .55rem}"
       + C + " h2{font-size:1.04rem;line-height:1.3;margin:0 0 4px}"
       + C + " p{font-size:.87rem;line-height:1.45;margin:0 0 6px;display:-webkit-box;-webkit-line-clamp:2;"
       "-webkit-box-orient:vertical;overflow:hidden}"
       + C + " br{display:none}"
       + C + " .meta{font-size:.76rem}" + C + " .read-more{font-size:.84rem;margin-left:auto}"
       + C + " .blog-card-body>.meta{margin-right:10px}"
       + C + " .pg-strip{display:block;align-self:flex-start;margin-top:8px;padding:5px 12px;font-size:.8rem;"
       "border-radius:12px;text-align:left;line-height:1.3}"
       + C + " .pg-strip b{display:inline}" + C + " .pg-strip i{display:inline;font-size:.72rem;margin-left:6px}"
       # the drawn title cards: show the drawing on their right, not the cut-off title
       + ",".join(C + ' img[src*="%s-card"]' % k for k in TITLE_CARDS) + "{object-position:right center}"
       "@media (max-width:520px){" + C + "{grid-template-columns:96px minmax(0,1fr)}"
       + C + ">.blog-card-img," + C + ">.pg-ph{width:96px;min-height:110px}"
       + C + " .blog-card-body{padding:10px 12px 11px}" + C + " h2{font-size:.98rem}"
       + C + " p{-webkit-line-clamp:2;font-size:.84rem}" + C + " .pg-meta .read-more{display:none}"
       + C + " .pg-strip i{display:none}}"
       "</style>")


def main():
    t = open(P, encoding="utf-8").read()
    if 'id="ps-te-compact"' in t:
        t2 = re.sub(r'<style id="ps-te-compact">.*?</style>', lambda m: CSS, t, flags=re.S)
    else:
        assert t.count("</head>") == 1
        t2 = t.replace("</head>", CSS + "\n</head>")
    if t2 != t:
        open(P, "w", encoding="utf-8").write(t2)
    print("w238: %s" % ("changed" if t2 != t else "no change"))


if __name__ == "__main__":
    main()
