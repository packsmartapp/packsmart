"""
Drawn Japan hero scene for articles without a photo (owner, 30 Nov 2026: the plain navy title-card heroes looked bare
next to the photo heroes). Used by w95 (Hiroshima Station: a tram), w96 (Osaka to Hiroshima: a Shinkansen) and w94 (Miyajima: the Great Torii
in the bay with a ferry; its photo moved into the article's torii section).

scene(kind) returns a <style> and the scene: a band at the bottom of the hero, under the title and the "Save to your
phone" card (the hero gets extra bottom padding so nothing overlaps). Two layers: the landscape (hills, bay, track)
stretches to any width; the sun and the train keep their shape and stay centred. Pure markup, nothing fetched or animated.
"""

CSS = ('<style id="ps-scene-css">'
       '.hero-blog.has-scene{overflow:hidden;background:linear-gradient(180deg,#0f0f23 0%,#1a1a3e 60%,#33285a 100%)!important;padding-bottom:210px!important}'
       '.hero-blog.has-scene>*:not(.ps-scene){position:relative;z-index:1}'
       '.ps-scene{position:absolute;left:0;right:0;bottom:0;height:190px;pointer-events:none;z-index:0}'
       '.ps-scene svg{position:absolute;inset:0;width:100%;height:100%}'
       '@media (max-width:600px){.hero-blog.has-scene{padding-bottom:150px!important}.ps-scene{height:135px}}'
       '</style>')

LAND = ('<svg viewBox="0 0 1200 200" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
        '<path d="M0 95 Q150 40 300 80 T600 70 T900 62 T1200 85 V200 H0Z" fill="#2c2f5e"/>'
        '<path d="M0 120 Q200 82 400 112 T800 104 T1200 112 V200 H0Z" fill="#23264f"/>'
        '<path d="M0 150 H1200 V200 H0Z" fill="#1a1d42"/>'
        '<g stroke="#5e6ab0" stroke-width="2" opacity=".5" stroke-linecap="round" vector-effect="non-scaling-stroke">'
        '<path d="M40 172h70M200 184h50M380 176h90M620 186h60M820 174h100M1040 184h60"/></g></svg>')

SUN = '<circle cx="760" cy="62" r="30" fill="#E94560" opacity=".92"/><circle cx="760" cy="62" r="46" fill="#E94560" opacity=".12"/>'

def _shinkansen():
    piers = "".join('<rect x="%d" y="146" width="10" height="34" fill="#14163a"/>' % x for x in range(-560, 1800, 110))
    return (SUN + '<rect x="-600" y="136" width="2400" height="11" fill="#14163a"/>' + piers +
            '<path d="M250 132 H600 Q656 132 694 120 Q666 104 600 102 H250 Q238 102 238 114 V124 Q238 132 250 132Z" fill="#f4f5fb"/>'
            '<path d="M238 122 H660 Q672 122 684 117" fill="none" stroke="#2f6fd6" stroke-width="4"/>'
            '<g fill="#2b3970">' + "".join('<rect x="%d" y="108" width="15" height="7" rx="2"/>' % x for x in range(262, 590, 25)) + '</g>'
            '<path d="M602 106 Q640 108 668 116" fill="none" stroke="#2b3970" stroke-width="5" stroke-linecap="round"/>')

def _tram():
    return (SUN + '<path d="M-600 84 H1800" stroke="#5e6ab0" stroke-width="2" opacity=".7"/>'
            '<path d="M430 84 l26 18 h18 l26 -18" fill="none" stroke="#9aa3d8" stroke-width="3" stroke-linejoin="round"/>'
            '<rect x="-600" y="174" width="2400" height="5" fill="#14163a"/>'
            '<rect x="330" y="102" width="340" height="62" rx="12" fill="#e9f7f1"/>'
            '<rect x="330" y="148" width="340" height="16" fill="#00A88C"/>'
            '<path d="M670 114 q20 6 20 26 v24 h-20z" fill="#e9f7f1"/>'
            '<g fill="#2b3970">' + "".join('<rect x="%d" y="112" width="30" height="22" rx="4"/>' % x for x in range(346, 650, 44)) + '</g>'
            '<rect x="498" y="102" width="4" height="62" fill="#c9d3e8"/>'
            '<g fill="#14163a"><circle cx="375" cy="168" r="8"/><circle cx="430" cy="168" r="8"/><circle cx="570" cy="168" r="8"/><circle cx="625" cy="168" r="8"/></g>')

def _torii():
    # the Great Torii standing in the bay, its reflection, and a ferry crossing behind it
    return (SUN + '<path d="M-600 150 H1800 V200 H-600Z" fill="#1d2150"/>'
            '<path d="M640 128 h110 l6 6 h-122z" fill="#f4f5fb"/><rect x="652" y="118" width="70" height="10" rx="2" fill="#f4f5fb"/>'
            '<g fill="#2b3970"><rect x="660" y="121" width="9" height="5"/><rect x="674" y="121" width="9" height="5"/><rect x="688" y="121" width="9" height="5"/><rect x="702" y="121" width="9" height="5"/></g>'
            '<path d="M630 136 h132" stroke="#5e6ab0" stroke-width="2"/>'
            '<g fill="#E94560">'
            '<path d="M372 58 Q450 48 528 58 L534 50 Q450 38 366 50Z"/>'
            '<rect x="378" y="58" width="144" height="9" rx="2"/>'
            '<rect x="384" y="78" width="132" height="8" rx="2"/>'
            '<rect x="398" y="62" width="12" height="96"/><rect x="490" y="62" width="12" height="96"/>'
            '<rect x="380" y="96" width="8" height="62"/><rect x="512" y="96" width="8" height="62"/>'
            '<rect x="444" y="67" width="12" height="11" fill="#14163a"/></g>'
            '<path d="M366 50 Q450 38 534 50" fill="none" stroke="#14163a" stroke-width="3"/>'
            '<g fill="#E94560" opacity=".28"><rect x="398" y="158" width="12" height="30"/><rect x="490" y="158" width="12" height="30"/>'
            '<rect x="380" y="158" width="8" height="20"/><rect x="512" y="158" width="8" height="20"/></g>'
            '<g stroke="#9aa3d8" stroke-width="2" opacity=".5" stroke-linecap="round"><path d="M360 162h40M500 168h50M300 176h30M560 180h40"/></g>')

def scene(kind):
    fg = {"shinkansen": _shinkansen, "tram": _tram, "torii": _torii}[kind]()
    return (CSS + '<div class="ps-scene" aria-hidden="true">' + LAND +
            '<svg viewBox="0 0 1000 200" preserveAspectRatio="xMidYMax meet" aria-hidden="true" focusable="false" overflow="visible">'
            + fg + '</svg></div>')
