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
    ticks = "".join(
        '<div style="padding:2px 6px;text-align:center;%s"><span style="display:block;font-size:0.88rem;font-weight:700;color:#0f0f23;'
        'line-height:1.25;"><span style="color:#00C9A7;margin-right:4px;">&#10003;</span>%s</span><span style="display:block;'
        'font-size:0.76rem;color:#777;line-height:1.3;margin-top:5px;">%s</span></div>' % ("" if n == 0 else "border-left:1px solid #cdeee5;", t, s)
        for n, (t, s) in enumerate(TICKS))
    return (
        '<div data-ps-placement="%s" class="ps-transfer" style="max-width:800px;margin:24px auto;padding:22px 24px;background:#f0faf7;'
        'border:1px solid #cdeee5;border-left:4px solid #00C9A7;border-radius:12px;text-align:center;">\n'
        '<style>'
        # the widget draws a 335 px iframe with about 54 px of empty space above its form and 45 px below; crop it to the form
        '.ps-transfer .ps-tr-widget{background:#fff;border:1px solid #cdeee5;border-radius:12px;height:258px;overflow:hidden;text-align:left}'
        '.ps-transfer .ps-tr-widget > *{margin-top:-46px!important}.ps-transfer .ps-tr-widget *{max-width:100%%;box-sizing:border-box}'
        '.ps-transfer .ps-tr-img img{display:block;width:100%%;height:180px;object-fit:cover;object-position:center 35%%;border-radius:10px;margin:0 0 14px}'
        '@media(min-width:760px){.ps-transfer .ps-tr-grid{display:grid;grid-template-columns:44%% 1fr;gap:20px;align-items:center;text-align:center}'
        '.ps-transfer .ps-tr-img img{height:auto;margin:0}}</style>\n'
        '<h3 style="margin:0 0 16px 0;color:#0f0f23;font-size:1.3rem;line-height:1.3;">%s</h3>\n'
        '<div class="ps-tr-grid"><div class="ps-tr-img"><picture><source type="image/webp" srcset="/images/airport-transfer-arrival-3-680.webp 680w, /images/airport-transfer-arrival-3.webp 1360w" '
        'sizes="(max-width: 800px) 90vw, 690px"><img src="/images/airport-transfer-arrival-3.jpg" width="1360" height="855" loading="lazy" '
        'decoding="async" alt="A driver in a vest and tie opens the rear door of a black sedan outside an airport terminal as a family with a '
        'suitcase walks up to it. Text on the image: Step into comfort, airport to hotel transfers." ></picture></div><div>\n'
        '<strong style="display:block;font-size:1.05rem;color:#0f0f23;margin-bottom:4px;">A calm start after a long flight</strong>\n'
        '<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;max-width:520px;margin:10px auto 14px;">%s</div>\n'
        '<div class="ps-tr-widget"><script async src="%s" charset="utf-8"></script></div></div></div>\n'
        '<p style="max-width:520px;margin:14px auto 0;font-size:0.88rem;color:#0f0f23;line-height:1.5;font-weight:600;text-align:center;">'
        'Best when you arrive late, travel with family, or have a lot of luggage; it costs far more than the train or bus. The search form is our transfer partner&rsquo;s (partner link).</p>\n'
        '</div>') % (pid, heading, ticks, widget_src)
