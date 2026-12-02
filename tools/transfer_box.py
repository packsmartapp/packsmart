"""
The private airport transfer box for airports the first transfer partner does not serve (owner, 2 Dec 2026: its own
city list has no Hiroshima or Fukuoka). The same frame, heading, photo and closing line as the w53 pickups box, so the
Japan pages look alike; the form is the second transfer partner's "Short and Tidy Shuttles Search Form" widget
(Travelpayouts, the owner's code with the page's Sub ID in shmarker), and the three ticks are that partner's own claims
from its programme page (fixed prices, professional licensed drivers, round-the-clock support). Our own words never
name the partner (D47); no price in the text. Used by w95 (Hiroshima Station guide) and, once its code is in, w98.
"""

TICKS = [("Fixed prices", "Set when you book"), ("Professional drivers", "Experienced and licensed"),
         ("Help at any hour", "24/7 customer support")]


def transfer_box(pid, heading, widget_src):
    # compact (owner, 2 Dec 2026): the three ticks on one short line under the heading, then the photo and the form side
    # by side on wide screens (a short photo strip above the form on phones), then one closing line
    ticks = " ".join('<span style="white-space:nowrap;margin:0 8px;"><span style="color:#00C9A7;margin-right:3px;">&#10003;</span>%s</span>' % t
                     for t, _ in TICKS)
    return (
        '<div data-ps-placement="%s" class="ps-transfer" style="max-width:800px;margin:24px auto;padding:18px 22px;background:#f0faf7;'
        'border:1px solid #cdeee5;border-left:4px solid #00C9A7;border-radius:12px;text-align:center;">\n'
        '<style>'
        # the widget draws a 335 px iframe with about 54 px of empty space above its form and 45 px below; crop it to the form
        '.ps-transfer .ps-tr-widget{background:transparent;height:250px;overflow:hidden;text-align:left}'
        '.ps-transfer .ps-tr-widget > *{margin-top:-46px!important}.ps-transfer .ps-tr-widget *{max-width:100%%;box-sizing:border-box}'
        '.ps-transfer .ps-tr-img img{display:block;width:100%%;height:150px;object-fit:cover;object-position:center 35%%;border-radius:10px;margin:0 0 8px}'
        '@media(min-width:760px){.ps-transfer .ps-tr-grid{display:grid;grid-template-columns:42%% 1fr;gap:18px;align-items:center}'
        '.ps-transfer .ps-tr-img img{height:auto;margin:0}}</style>\n'
        '<h3 style="margin:0 0 6px 0;color:#0f0f23;font-size:1.25rem;line-height:1.3;">%s</h3>\n'
        '<p style="margin:0 0 12px;font-size:0.88rem;font-weight:700;color:#0f0f23;line-height:1.7;">%s</p>\n'
        '<div class="ps-tr-grid"><div class="ps-tr-img"><picture><source type="image/webp" srcset="/images/airport-transfer-arrival-3-680.webp 680w, /images/airport-transfer-arrival-3.webp 1360w" '
        'sizes="(max-width: 800px) 90vw, 330px"><img src="/images/airport-transfer-arrival-3.jpg" width="1360" height="855" loading="lazy" '
        'decoding="async" alt="A driver in a vest and tie opens the rear door of a black sedan outside an airport terminal as a family with a '
        'suitcase walks up to it. Text on the image: Step into comfort, airport to hotel transfers." ></picture></div>\n'
        '<div class="ps-tr-widget"><script async src="%s" charset="utf-8"></script></div></div>\n'
        '<p style="max-width:720px;margin:4px auto 0;font-size:0.85rem;color:#0f0f23;line-height:1.5;font-weight:600;text-align:center;">'
        'Best for late arrivals, families or lots of luggage; it costs far more than the train or bus. The search form is a partner link.</p>\n'
        '</div>') % (pid, heading, ticks, widget_src)
