"""
The guided multi-day tours card (owner, 9 Dec 2026, D80, B139), shared by w168 (Japan) and w170 (beyond Japan).

A card instead of a text line, because the line got lost in the copy (owner). A drawn icon in the planner's style (bus,
or a person for the solo guide), the route or country as a small kicker, a bold question, one sentence, a red button and
"(partner link)", then a quiet line to our own /tours page (B203). No photo yet: the partner's tour photos belong to the tour operators and often show people, and Unsplash
could not be searched from the sandbox; when the partner sends a media kit, a photo goes at the top of this card here.

Everything is inline styles (no page CSS needed); flex-wrap puts the icon above the text on a phone (text basis 340px). The card ends with a
<!--/ps-tours--> comment so the scripts can find, move or replace it; span() also finds the older one-line <p> version.
"""

ICONS = {
    "bus": '<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><rect x="10" y="12" width="44" height="36" rx="6" fill="#7ad3b8" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><path d="M10 30h44" fill="none" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><rect x="16" y="18" width="14" height="8" fill="#fff" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><rect x="34" y="18" width="14" height="8" fill="#fff" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><circle cx="20" cy="50" r="4" fill="#374151" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><circle cx="44" cy="50" r="4" fill="#374151" stroke="#1f2937" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/></svg>',
    "solo": '<svg viewBox="0 0 64 64" width="100%" height="100%" aria-hidden="true"><circle cx="32" cy="24.3" r="8.55" fill="#ffd9a8" stroke="#1f2937" stroke-width="3"/><path d="M17.6 54v-5.4a14.4 14.4 0 0 1 28.8 0v5.4z" fill="#8ec5ff" stroke="#1f2937" stroke-width="3" stroke-linejoin="round"/></svg>',
}
END = "<!--/ps-tours-->"


def card(place, url, kicker, question, sentence, button, icon="bus"):
    """url must already be HTML-escaped (&amp;)."""
    return (
        '<div class="ps-tours-line ps-tours-card" data-ps-placement="%s" style="display:flex;flex-wrap:wrap;gap:12px 16px;'
        'align-items:center;margin:28px 0;padding:18px 20px;border-radius:16px;background:linear-gradient(135deg,#f0faf7,#fff8ec);'
        'border:1.5px solid #bfeee2;text-align:left;box-sizing:border-box;">'
        '<span aria-hidden="true" style="flex:none;display:block;width:64px;height:64px;padding:9px;box-sizing:border-box;'
        'border-radius:50%%;background:#fff;border:1.5px solid #e3e8ec;">%s</span>'
        '<div style="flex:1 1 340px;min-width:0;">'
        '<div style="margin:0 0 6px;font-size:0.8rem;font-weight:700;color:#00866f;line-height:1.4;">%s</div>'
        '<p style="margin:0 0 4px;font-size:1.06rem;line-height:1.35;font-weight:700;color:#0f0f23;">%s</p>'
        '<p style="margin:0 0 12px;font-size:0.92rem;line-height:1.5;color:#444;">%s</p>'
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="display:inline-block;background:#E94560;color:#fff;'
        'font-weight:700;padding:10px 18px;border-radius:999px;text-decoration:none;font-size:0.92rem;line-height:1.3;">%s&nbsp;&rarr;</a>'
        ' <small style="display:inline-block;margin-left:6px;color:#777;font-size:0.78rem;">(partner link)</small>'
        # every place on one page of ours (owner, 12 Dec 2026, B203): /tours (w187), src card_<placement>
        '<a href="/tours?src=card_%s" style="display:block;margin:10px 0 0;font-size:0.86rem;font-weight:700;color:#00866f;'
        'text-decoration:none;">See tour packages for other places&nbsp;&rarr;</a>'
        '</div></div>%s\n' % (place, ICONS[icon], kicker, question, sentence, url, button, place, END))


def span(s, place):
    """(start, end) of this placement's card or old <p> line, including its indent and newline; None if absent."""
    for mark, close in (('<div class="ps-tours-line ps-tours-card" data-ps-placement="%s"' % place, END + "\n"),
                        ('<p class="ps-tours-line" data-ps-placement="%s"' % place, "</p>\n")):
        if mark in s:
            a = s.index(mark)
            b = s.index(close, a) + len(close)
            j = s.rindex("\n", 0, a) + 1
            return (j if s[j:a].strip() == "" else a), b
    return None
