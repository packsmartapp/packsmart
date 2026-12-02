#!/usr/bin/env python3
"""
w116: "What to eat in Osaka" and "What to eat in Kyoto" (2 Dec 2026). Rewrites the short "What to eat" section that
w38 (Osaka travel guide) and w41 (Kyoto travel guide) generated into a fuller one: six or seven dishes and places, a
sentence or two each in our words, the market manners in the markets' own words, a link to our etiquette guide for
eating while walking and the otoshi cover charge, and one plain-text source line (D59: named, not linked) with
"checked 2 December 2026". No prices, no restaurant or shop names, no partner names (D47).

Facts: ONLY from docs/research/osaka-kyoto-food-sources.md (Osaka Convention & Tourism Bureau, the Dotonbori shopping
street association, JNTO, the Kyoto City Tourism Association, the Nishiki Market shop association, Uji City and MAFF's
"Our Regional Cuisines", read 2 Dec 2026). The Kuromon Market site could not be read, so no Kuromon hours or rules are
given.

Why a post-processor and not an edit to w38 and w41: those generators are not in the rebuild chain (the two pages are
only post-processed since 20 Nov 2026), and re-running them would wipe the later post-processors' blocks. This script
owns the section text from the heading down to the first partner block (the Osaka page's food tour box from w38, or
the photo box w105 adds); the boxes themselves stay where they are, so the photo box still follows the section.
Also: the TOC entry "What to eat" becomes "What to eat in Osaka/Kyoto", and on the Kyoto page Nishiki Market's length
becomes "about 390 metres" (the association's own page) where w41 printed "400-metre".

Run right after the page generators (after w115, before w53), so w69's read times and w105's box see the new section:
    python3 tools/w116_food_sections.py
Idempotent (marker <!-- ps-food-vN --> in the section; an older version is replaced) and asserting: aborts without writing if a heading, the TOC entry
or the end of the section is not found exactly once.
"""
import os
import re
import sys

ROOT = os.getcwd()
BLOG = os.path.join(ROOT, "public", "blog")
MARK = "<!-- ps-food-v4 -->"
OLD_MARK = re.compile(r"<!-- ps-food-v\d+ -->")   # any version of this section
ETQ = '<a href="/blog/japan-etiquette#eating">Japanese etiquette guide</a>'

OSAKA = MARK + """
<h2 id="food">What to eat in Osaka</h2>
<p>Osaka is best known for its food, as JNTO puts it. The old saying is <em>kuidaore</em>, which JNTO translates as &ldquo;eat until you drop&rdquo;, and the local tourism bureau gives the longer version: Kyoto people ruin themselves on clothes, Osaka people on food and drink. Start with these:</p>
<ul>
<li><strong>Takoyaki:</strong> balls of batter made with dashi, with a piece of octopus inside, turned in a round-holed griddle until crisp outside and soft in the middle. They come hot on a little boat-shaped tray with toothpicks, topped with sauce, seaweed flakes and bonito flakes. The tourism bureau dates the first shops to the 1950s.</li>
<li><strong>Okonomiyaki:</strong> a savoury pancake of flour, dashi and plenty of cabbage, often with pork; the name means you add what you like. Osaka&rsquo;s version has grated mountain yam in the batter to make it fluffy. In some places the staff cook it for you, in others you cook it yourself at the table.</li>
<li><strong>Kushikatsu:</strong> skewers of meat, vegetables or seafood, battered, breaded and deep-fried, and dipped in a shared pot of sauce. The rule is simple: dip once, never twice. The dish is linked with Shinsekai, around Tsutenkaku Tower.</li>
<li><strong>Kitsune udon:</strong> soft udon in a light kelp and bonito broth, topped with sweet simmered fried tofu. The tourism bureau says the topping was born in Osaka&rsquo;s Senba district in the Meiji period.</li>
<li><strong>Osaka sushi:</strong> the local style is pressed box sushi rather than Tokyo&rsquo;s nigiri. <em>Battera</em> is mackerel pressed with a thin sheet of kelp, and you eat it without soy sauce.</li>
<li><strong>Dotonbori:</strong> the canal-side street of giant signs, lined with restaurants and takoyaki stalls. When the crowds get too much, JNTO suggests the quieter lantern-lit lane of Hozenji Yokocho next to it.</li>
<li><strong>Kuromon Market:</strong> about 150 shops under a 580-metre arcade near Nipponbashi, known as &ldquo;Osaka&rsquo;s kitchen&rdquo;. It is mostly fresh fish, and you can eat sushi, seafood bowls and skewers in the eat-in corner. We could not confirm its opening hours, so check them before you go early or late.</li>
</ul>
<p>Some markets and streets in Japan ask you not to eat while walking, and izakaya often add a small starter (<em>otoshi</em>) to the bill as a cover charge. Both are explained in our """ + ETQ + """.</p>
<p>A guided food tour is an easy way to try several of these in one evening: the tours below are partner links.</p>
<p class="ps-note">Sources, checked 2 December 2026: Osaka Convention &amp; Tourism Bureau (Osaka Info), JNTO, the Dotonbori shopping street association and the Ministry of Agriculture, Forestry and Fisheries (Our Regional Cuisines).</p>
"""

KYOTO = MARK + """
<h2 id="food">What to eat in Kyoto</h2>
<p>Kyoto was the capital for more than a thousand years, and its food grew up around the court, the temples and the tea ceremony. The Kyoto City Tourism Association credits Kyoto&rsquo;s chefs with getting <em>washoku</em>, Japanese food, recognised by UNESCO in 2013. These are the things to look for:</p>
<ul>
<li><strong>Kyo-kaiseki:</strong> a seasonal meal of many small courses, each lightly seasoned and served in fine dishes, often with a leaf or flower from the season. It began as vegetarian food; today it may include fish and meat. In summer, some restaurants serve it on wooden platforms over the Kamo River and in Kibune (JNTO).</li>
<li><strong>Yudofu, yuba and fu:</strong> yudofu is tofu simmered in a pot at the table and dipped in sauce, one of Kyoto&rsquo;s signature winter dishes. Yuba is the skin that forms on simmering soy milk, eaten fresh or in hot pots and kaiseki, and fu is wheat gluten, soft (nama-fu) or baked (yaki-fu).</li>
<li><strong>Shojin ryori:</strong> the vegetarian cooking of Buddhist temples. Book ahead, and if you want to avoid fish, ask in advance: some places use a fish-based broth.</li>
<li><strong>Obanzai:</strong> Kyoto&rsquo;s everyday home cooking, made with seasonal vegetables and seasoned with dashi, with little left to waste. Look for kamo eggplant dengaku (grilled eggplant with miso) and Kyoto pickles such as suguki and senmaizuke.</li>
<li><strong>Saba-zushi and nishin soba:</strong> mackerel sushi is the style Kyoto is known for, and soba topped with sweet simmered herring started in Kyoto.</li>
<li><strong>Matcha and wagashi:</strong> Kyoto&rsquo;s sweets, made mainly from azuki beans, sugar, flour, chestnuts, yams and rice, were refined for the tea ceremony and festivals. Much of the tea comes from Uji, in Kyoto Prefecture, which mainly grows tencha (the leaf matcha is ground from) and gyokuro, shaded under covers in spring and often picked by hand.</li>
<li><strong>Nishiki Market:</strong> &ldquo;Kyoto&rsquo;s kitchen&rdquo;, a covered street of about 390 metres selling Kyoto vegetables, Lake Biwa fish, hamo (pike conger), yuba and fu. The shop association asks: &ldquo;Please refrain from walking in the market while eating.&rdquo; &ldquo;Please eat the food in front of or inside the shop where you bought it.&rdquo;</li>
</ul>
<p>Since 2013 Kyoto City has had a local rule that encourages raising toasts with sake. Eating while walking and the <em>otoshi</em> cover charge at izakaya are explained in our """ + ETQ + """.</p>
<p>A guided food tour is an easy way to taste several of these in one evening: the tours below are partner links.</p>
<p class="ps-note">Sources, checked 2 December 2026: the Kyoto City Tourism Association, JNTO, the Nishiki Market shop association, Uji City and the Ministry of Agriculture, Forestry and Fisheries.</p>
"""

PAGES = [("osaka-travel-guide", "Osaka", OSAKA, []),
         ("kyoto-travel-guide", "Kyoto", KYOTO,
          # Nishiki Market's length, from the association's own page (the generator printed 400 m)
          [("Nishiki Market is a 400-metre covered street between Teramachi and Takakura.",
            "Nishiki Market is a covered street of about 390 metres between Teramachi and Takakura."),
           ("Nishiki Market is a 400-metre street between Teramachi and Takakura,",
            "Nishiki Market is a street of about 390 metres between Teramachi and Takakura,")])]

# where the old section ends: the first partner block after the heading, or the next h2
END = re.compile(r'<div class="ps-exp"|<div class="ar-box"|<p class="ps-gyg-s|<h2\b')


DROP = {"osaka-travel-guide": ["klook-osaka-food-dotonbori"]}


def die(msg):
    print("ABORT: " + msg)
    sys.exit(1)


out, changed = {}, []
for slug, city, block, fixes in PAGES:
    path = os.path.join(BLOG, slug + ".html")
    if not os.path.isfile(path):
        die("page missing: " + path)
    s = open(path, encoding="utf-8").read()
    orig = s
    for old, new in fixes:
        if new in s:
            continue
        if s.count(old) != 1:
            die("%s: text to correct found %d times: %r" % (slug, s.count(old), old[:50]))
        s = s.replace(old, new)
    if block not in s:
        om = OLD_MARK.search(s)
        if om:   # an older version of this section: remove it up to the end of the section
            i = om.start()
        else:
            hs = [m.start() for m in re.finditer(r'<h2 id="food">What to eat</h2>', s)]
            if len(hs) != 1:
                die("%s: the food heading found %d times" % (slug, len(hs)))
            i = hs[0]
        m = END.search(s, s.index("</h2>", i) + 5)
        if not m:
            die("%s: end of the food section not found" % slug)
        s = s[:i] + block + "\n" + s[m.start():]
    toc_old = '<a href="#food" data-psn="list-food">What to eat</a>'
    toc_new = '<a href="#food" data-psn="list-food">What to eat in %s</a>' % city
    if toc_new not in s:
        if s.count(toc_old) != 1:
            die("%s: TOC entry found %d times" % (slug, s.count(toc_old)))
        s = s.replace(toc_old, toc_new)
    # the older ticket-seller food tour card right after the Osaka section (owner, 2 Dec 2026: "drop the Klook box"; the
    # partner's own Dotonbori photo box follows the section instead). Idempotent: nothing to do once it is gone.
    for pid in DROP.get(slug, []):
        tag = '<div class="ps-exp" data-ps-placement="%s">' % pid
        if s.count(tag) > 1:
            die("%s: %s found more than once" % (slug, pid))
        if tag in s:
            i = s.index(tag)
            depth, j = 0, i
            for m in re.finditer(r'<div\b|</div>', s[i:]):
                depth += 1 if m.group(0) != '</div>' else -1
                if depth == 0:
                    j = i + m.end()
                    break
            if depth != 0:
                die("%s: %s is not balanced" % (slug, pid))
            s = s[:i] + s[j:].lstrip("\n")
    if s.count('<h2 id="food">') != 1 or s.count(MARK) != 1 or len(OLD_MARK.findall(s)) != 1:
        die("%s: the food section is not on the page exactly once" % slug)
    if s != orig:
        out[path] = s
        changed.append(slug)

for p, s in out.items():
    open(p, "w", encoding="utf-8").write(s)
print("w116 done. %s" % ("changed: " + ", ".join(changed) if changed else "nothing to do (already applied)"))
