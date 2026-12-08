"""
The Hiroshima food and sake tours row (owner, 30 Nov 2026): a direct partner the owner joined (Arigato Travel, tracked
by Refersion with the owner's tracking code; an owner-approved exception to D46's Travelpayouts-only rule). Used by
w95 (Hiroshima Station), w96 (Osaka to Hiroshima) and w102 (Peace Memorial Park), under each page's tours row,
and by w105 (food and drink tours on the Tokyo, Ueno, Shinjuku, Kyoto and Osaka pages).

Our own words only (D47): what the tours are, "(partner link)", no partner name and none of the partner's marketing
claims; rel="nofollow noopener sponsored". The partner is on /affiliate-disclosure through w67 (disclosure first).
"""
import html
import re

RFSN = "9424402.1c37c6"
TOURS = [("Hiroshima food tour (evening)", "https://tours.arigatojapan.co.jp/tour/best-of-hiroshima-tour"),
         ("Saijo sake brewery tour", "https://tours.arigatojapan.co.jp/tour/hiroshima-sake-town-day")]


BASE = "https://tours.arigatojapan.co.jp/tour/"   # the address the owner's portal produced for a tour page (30 Nov 2026)


def sub_of(pid):
    """The Refersion Sub ID for a placement: the page it sits on (owner, 1 Dec 2026; format from Refersion's help page
    "What Are SubIDs?": &subid=, letters, digits, hyphens or underscores, after the rfsn code)."""
    return re.sub(r"[^a-z0-9_-]", "", re.sub(r"^arigato-", "", pid.lower()))[:60]


def url(slug, sub=None):
    return "%s%s?rfsn=%s%s" % (BASE, slug, RFSN, ("&subid=" + sub) if sub else "")


def row(pid, title="Taste Hiroshima", tours=None):
    """One row of tour links. tours: [(label, url or slug)]; a bare slug is a tour page under BASE."""
    tours = tours or TOURS
    links = " &middot; ".join(
        '<a href="%s" target="_blank" rel="nofollow noopener sponsored" style="color:#0a8f78;font-weight:700;">%s</a>' % (
            html.escape("%s?rfsn=%s&subid=%s" % (u if u.startswith("https://") else BASE + u, RFSN, sub_of(pid))), lab) for lab, u in tours)
    return ('<p class="ps-gyg-s ps-gyg-picks" data-ps-placement="%s" style="margin:4px 0 24px;font-family:\'DM Sans\',sans-serif;">'
            '<strong style="color:#0f0f23;">%s</strong> (partner link): %s</p>') % (pid, title, links)


# The Hiroshima tours box (owner, 1 Dec 2026: on the Hiroshima pages it replaces the tours and tickets box and its
# "Popular" row). Two cards, one per tour the partner runs in Hiroshima (its tour sheet lists exactly these two), each
# with a food-only photo from the partner's promo kit (no faces), credited "Photos: Arigato Travel" (the partner asked for this
# wording, 1 Dec 2026; a D47 exception, like a photo licence credit). Our own words, "(partner links)" (D47).
CARDS = [("best-of-hiroshima-tour", "/images/hiroshima-okonomiyaki-800.webp",
          "Hiroshima-style okonomiyaki: noodles, cabbage and egg on a hotplate, topped with sauce and green aonori",
          "Hiroshima food tour", "Evening, with a local guide: Hiroshima-style okonomiyaki and more"),
         ("hiroshima-sake-town-day", "/images/saijo-sake-barrels-800.webp",
          "Sake barrels stacked outside a brewery in Saijo, Hiroshima",
          "Saijo sake town tour", "Daytime, with a local guide: the brewery town of Saijo")]


# Osaka, for the Osaka end of a trip to Hiroshima (owner, 1 Dec 2026): photos from the partner's kit, food only, no faces.
OSAKA_CARDS = [("osaka-dontonbori-day-tour", "/images/osaka-dotonbori-takoyaki-800.webp",
                "Takoyaki in a paper boat, held up beside the Dotonbori canal in Osaka",
                "Dotonbori food tour", "Daytime, with a local guide: Osaka street food by the canal"),
               ("osaka-shinsekai-evening", "/images/osaka-shinsekai-kushikatsu-800.webp",
                "A plate of kushikatsu, fried skewers of prawn, meat and vegetables",
                "Shinsekai street food tour", "Evening, with a local guide: kushikatsu and more in Shinsekai")]

# Umeda, for the Osaka Station guide (owner, 1 Dec 2026): the beer flight from the partner's kit, no faces, no brand.
UMEDA_CARDS = [("umeda-craft-beer-tour", "/images/osaka-umeda-beer-flight-800.webp",
                "A flight of three craft beers with nuts and a small plate, city lights behind",
                "Umeda craft beer tour", "Evening, with a local guide: craft beer and bars around Umeda"),
               OSAKA_CARDS[0]]

# Kyoto (owner, 1 Dec 2026): photos from the partner's kit, food only, no faces.
KYOTO_CARDS = [("kyoto-gion-night-tour", "/images/kyoto-gion-sashimi-800.webp",
                "Sashimi on a bamboo mat with a shiso leaf and a small yellow chrysanthemum",
                "Gion and kaiseki tour", "Evening, with a local guide: Gion and a kaiseki-style dinner"),
               ("kyoto-pontocho-tour", "/images/kyoto-pontocho-yakitori-800.webp",
                "A plate of yakitori skewers on a wooden table",
                "Pontocho food tour", "Evening, with a local guide: casual food along Pontocho")]

# Tokyo (owner, 1 Dec 2026): photos from the partner's kit, no faces in close-up.
UENO_CARDS = [("yanaka-food-tour", "/images/tokyo-yanaka-ginza-800.webp",
               "The gate and old shopping street of Yanaka Ginza in Tokyo",
               "Old Town Tokyo food tour", "Daytime, with a local guide: snacks along Yanaka's old shopping street, next to Ueno"),
              ("asakusa-twilight", "/images/tokyo-asakusa-pagoda-800.webp",
               "Senso-ji's five-storey pagoda lit up at night, with Tokyo Skytree behind",
               "Asakusa twilight food tour", "Evening, with a local guide: Asakusa and Senso-ji after dark, a short subway ride from Ueno")]

SHINJUKU_CARDS = [("shinjuku-golden-gai-tour", "/images/tokyo-omoide-yokocho-800.webp",
                   "A red paper lantern in a narrow lane of Omoide Yokocho, Shinjuku, at night",
                   "Shinjuku and Golden Gai food tour", "Evening, with a local guide: Omoide Yokocho, Kabukicho and Golden Gai"),
                  ("shibuya-street-food", "/images/tokyo-shibuya-okonomiyaki-800.webp",
                   "Okonomiyaki with noodles, cut open on a hotplate",
                   "Best of Shibuya food tour", "Evening, with a local guide: Shibuya's food, a few minutes from Shinjuku on the Yamanote line")]
TOKYO_ST_CARDS = [("tsukiji-breakfast-tour", "/images/tokyo-tsukiji-kaisendon-800.webp",
                   "A bowl of tuna sashimi and salmon roe on rice from Tsukiji",
                   "Tsukiji breakfast tour", "Morning, with a local guide: breakfast at Tsukiji's outer market"),
                  ("shinbashi-tour", "/images/tokyo-shinbashi-yakitori-800.webp",
                   "Yakitori skewers over a charcoal grill",
                   "Hidden gem food tour, Shinbashi", "Evening, with a local guide: Shinbashi's izakaya, one stop from Tokyo Station")]


# Spring 2027 cherry blossom tours (owner, 8 Dec 2026): one photo per tour from the partner's kit folder
# "Hanami-Cherry Blossom Tours" (Hanami Tokyo daytime and evening, Hanami Kyoto, Hanami Osaka), each looked at: no faces,
# no legible names. Card lines from the partner's "2026 Sakura Season: At A Glance" sheet (version 2025-12-12, given to
# the owner; the 2027 dates are not in it, so no dates here) and the tour pages read on 2 Dec 2026. The Kyoto tour is
# "evening" in its web address and "Daytime" in the sheet, so its card names neither. Used by w120 on the cherry blossom article (a 2 x 2 box instead of the text row there).
HANAMI_CARDS = [("yanaka-hanami", "/images/tokyo-yanaka-hanami-800.webp",
                 "A stone lantern under a cherry tree in full bloom, Tokyo",
                 "Yanaka daytime hanami, Tokyo", "Daytime, with a local guide: old Yanaka, a sake tasting and a hanami bento lunch"),
                ("nakameguro-evening-hanami", "/images/tokyo-nakameguro-hanami-800.webp",
                 "Cherry blossoms over the Meguro River at night, lit pink",
                 "Nakameguro evening hanami, Tokyo", "Evening, with a local guide: the lantern-lit cherry trees along the Meguro River, then an izakaya dinner"),
                ("kyoto-evening-hanami", "/images/kyoto-hanami-dusk-800.webp",
                 "Weeping cherry trees in bloom at dusk in Kyoto",
                 "Hanami in Demachiyanagi, Kyoto", "With a local guide: a market tasting, sake under the blossoms, then dinner"),
                ("osaka-cherry-blossom-daytime", "/images/osaka-hanami-picnic-800.webp",
                 "A hanami picnic on a pink sheet: mochi, dango, strawberries and tea",
                 "Daytime hanami, Osaka", "Daytime, with a local guide: Karahori's old backstreets and a picnic under the blossoms")]


def box(pid, heading="Food and sake tours in Hiroshima", cards=None, credit="Photos: Arigato Travel."):
    n3 = len(cards or CARDS) == 3   # three cards: three across on wide screens (2 Dec 2026, the etiquette article)
    # credit: the line under the cards; a box with one partner photo and one of our own drawings names each (2 Dec 2026)
    cards = "".join(
        '<a class="ar-c" href="%s" target="_blank" rel="nofollow noopener sponsored">'
        '<img src="%s" alt="%s" width="800" height="450" loading="lazy">'
        '<span class="ar-t">%s</span><span class="ar-d">%s</span><span class="ar-go">See the tour &rarr;</span></a>' % (
            html.escape(url(slug, sub_of(pid))), src, html.escape(alt), html.escape(t), html.escape(d))
        for slug, src, alt, t, d in (cards or CARDS))
    return ('<div class="ar-box" data-ps-placement="%s">\n'
            '<style>.ar-box{margin:28px 0;font-family:"DM Sans",sans-serif}'
            '.ar-box h3{text-align:center;margin:0 0 4px;font-size:1.15rem;color:#0f0f23}'
            '.ar-box .ar-s{text-align:center;font-size:.85rem;color:#3f7f70;margin:0 0 14px}'
            '.ar-g{display:grid;grid-template-columns:1fr 1fr;gap:16px;max-width:760px;margin:0 auto}'
            '.ar-c{display:flex;flex-direction:column;background:#fff;border:1px solid #e6ece9;border-radius:12px;overflow:hidden;text-decoration:none;color:#333;box-shadow:0 2px 10px rgba(15,15,35,.05)}'
            '.ar-c img{width:100%%;height:auto;aspect-ratio:16/9;object-fit:cover;display:block}'
            '.ar-t{font-weight:700;color:#0a8f78;text-decoration:underline;margin:10px 12px 2px;font-size:1rem}'
            '.ar-d{font-size:.88rem;margin:0 12px 8px;line-height:1.45}'
            '.ar-go{margin:auto 12px 12px;font-weight:700;font-size:.88rem;color:#0f0f23}'
            '.ar-box .ar-cr{text-align:center;font-size:.78rem;color:#999;font-style:italic;margin:10px 0 0}'
            '.ar-g.ar-3{grid-template-columns:repeat(3,1fr);max-width:900px}'
            '@media(max-width:600px){.ar-g,.ar-g.ar-3{grid-template-columns:1fr}}</style>\n'
            '<h3>%s</h3>\n<p class="ar-s">(partner links) Check what is included, and the meeting point, before you book.</p>\n'
            '<div class="ar-g%s">%s</div>\n<p class="ar-cr">%s</p>\n</div>') % (pid, heading, " ar-3" if n3 else "", cards, html.escape(credit))
