"""
The Hiroshima food and sake tours row (owner, 30 Nov 2026): a direct partner the owner joined (Arigato Travel, tracked
by Refersion with the owner's tracking code; an owner-approved exception to D46's Travelpayouts-only rule). Used by
w95 (Hiroshima Station), w96 (Osaka to Hiroshima) and w102 (Peace Memorial Park), under each page's tours row.

Our own words only (D47): what the tours are, "(partner link)", no partner name and none of the partner's marketing
claims; rel="nofollow noopener sponsored". The partner is on /affiliate-disclosure through w67 (disclosure first).
"""
import html

RFSN = "9424402.1c37c6"
TOURS = [("Hiroshima food tour (evening)", "https://tours.arigatojapan.co.jp/tour/best-of-hiroshima-tour"),
         ("Saijo sake brewery tour", "https://tours.arigatojapan.co.jp/tour/hiroshima-sake-town-day")]


def row(pid):
    links = " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("%s?rfsn=%s" % (url, RFSN)), lab) for lab, url in TOURS)
    return ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
            '<strong style="color:#0f0f23;">Taste Hiroshima</strong> (partner link): %s</p>') % (pid, links)
