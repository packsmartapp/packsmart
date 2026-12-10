#!/usr/bin/env python3
"""
w172: a fresher look for the country guides, piloted on Portugal (9 Dec 2026, owner: "with Japan mostly done ... amp up
the look, currently it looks a little old", B141, D82).

The country guides open on a dark stock-photo hero and run as one long column of headings and bullet lists. Without
changing a word of the guide's facts, this adds, per country in COUNTRIES:

  * a drawn hero scene from tools/hero_scene.py instead of the stock photo (Portugal: Lisbon with the tram, kind
    "lisbon-tram"), in the country's own colours (Portugal: azulejo blue);
  * a country band right under the hero: a strip of the country's pattern (Portugal: blue-and-white tiles), a breadcrumb
    back to the blog, the country's name and the places the guide covers, and four quick-fact chips that jump to their
    section. Each chip's words are taken from the guide's own text (QUICK), and the script stops if the guide no longer
    says it (FACT), so a chip never states something the page does not;
  * section headings with a small tile mark instead of the plain bar, coloured bullets, the four season cards in season
    colours, and the city tips as one card per city (the cards wrap the guide's own h3 sections, nothing is rewritten);
  * on wide screens (1024px and up, so iPads in landscape get it too), the country's pattern behind a white "paper" panel for the text, like the Japan
    guides (w77). Phones stay plain white.

Partner blocks, the FAQ and everything after the article are left as they are.

Idempotent: the scene, band and city cards sit between <!-- ps-country:... --> markers, the CSS is one
<style id="ps-country-css"> block, and a re-run replaces them. Stops without writing if a page, its hero, an anchor or
a quick fact is missing.

Run after the page generators and w171, before w97/w72/w137:  python3 tools/w172_country_look.py
"""
import os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hero_scene
import tile_icons
import country_backdrops
import wide_boxes

ROOT = os.getcwd()
BLOG = os.path.join(ROOT, "public", "blog")

# A blue-and-white tile, drawn here (not a copy of any real tile): a cobalt quatrefoil with corner quarter-flowers.
AZULEJO = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
           "<rect width='44' height='44' fill='%23f8f6ef'/>"
           "<rect x='.5' y='.5' width='43' height='43' fill='none' stroke='%23d5deef'/>"
           "<path d='M22 6 Q28 16 38 22 Q28 28 22 38 Q16 28 6 22 Q16 16 22 6Z' fill='%23C1C}'/>"
           "<circle cx='22' cy='22' r='5' fill='%23f8f6ef'/><circle cx='22' cy='22' r='2.4' fill='%23C1C}'/>"
           "<path d='M0 8 Q8 8 8 0 M44 8 Q36 8 36 0 M0 36 Q8 36 8 44 M44 36 Q36 36 36 44' fill='none' stroke='%23C1C}' stroke-width='2.2'/>"
           "</svg>")

# Spain: a red-and-saffron eight-pointed star tile; Italy: a terracotta lozenge with olive sprigs; France: a navy
# wrought-iron lattice. All drawn here, not copies of real tiles. C1C} / C2C} are the country's colours.
SPAIN_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
              "<rect width='44' height='44' fill='%23fbf4e6'/>"
              "<path d='M22 4 L27 14 L38 10 L32 20 L40 22 L32 24 L38 34 L27 30 L22 40 L17 30 L6 34 L12 24 L4 22 L12 20 L6 10 L17 14Z' fill='%23C1C}'/>"
              "<circle cx='22' cy='22' r='6' fill='%23C2C}'/><circle cx='22' cy='22' r='2.2' fill='%23fbf4e6'/>"
              "<path d='M0 0 L6 0 L0 6Z M44 0 L38 0 L44 6Z M0 44 L6 44 L0 38Z M44 44 L38 44 L44 38Z' fill='%23C2C}'/>"
              "</svg>")
ITALY_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
              "<rect width='44' height='44' fill='%23faf3e6'/>"
              "<path d='M22 5 L39 22 L22 39 L5 22Z' fill='none' stroke='%23C1C}' stroke-width='2.4'/>"
              "<path d='M22 12 L32 22 L22 32 L12 22Z' fill='%23C1C}'/>"
              "<path d='M3 3 q5 1 6 6 M41 3 q-5 1 -6 6 M3 41 q5 -1 6 -6 M41 41 q-5 -1 -6 -6' fill='none' stroke='%23C2C}' stroke-width='2.2' stroke-linecap='round'/>"
              "<circle cx='22' cy='22' r='2.4' fill='%23faf3e6'/>"
              "</svg>")
FRANCE_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
               "<rect width='44' height='44' fill='%23f7f5f0'/>"
               "<path d='M0 0 L44 44 M44 0 L0 44' stroke='%23C1C}' stroke-width='1.6'/>"
               "<path d='M22 10 Q27 16 22 22 Q17 16 22 10Z M22 34 Q27 28 22 22 Q17 28 22 34Z M10 22 Q16 17 22 22 Q16 27 10 22Z M34 22 Q28 17 22 22 Q28 27 34 22Z' fill='none' stroke='%23C1C}' stroke-width='1.6'/>"
               "<circle cx='22' cy='22' r='2.6' fill='%23C2C}'/><circle cx='0' cy='0' r='3' fill='%23C2C}'/><circle cx='44' cy='0' r='3' fill='%23C2C}'/><circle cx='0' cy='44' r='3' fill='%23C2C}'/><circle cx='44' cy='44' r='3' fill='%23C2C}'/>"
               "</svg>")

GERMANY_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
                "<rect width='44' height='44' fill='%23f6eedd'/>"
                "<path d='M2 2 H42 V42 H2Z M22 2 V42 M2 22 H42' fill='none' stroke='%23C1C}' stroke-width='2.6'/>"
                "<path d='M2 22 L22 2 M42 22 L22 2 M2 22 L22 42 M42 22 L22 42' fill='none' stroke='%23C1C}' stroke-width='1.6'/>"
                "<circle cx='22' cy='22' r='3.2' fill='%23C2C}'/>"
                "</svg>")

UK_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
           "<rect width='44' height='44' fill='%23f5f1e8'/>"
           "<path d='M22 4 C30 4 30 14 22 14 C14 14 14 4 22 4Z M22 30 C30 30 30 40 22 40 C14 40 14 30 22 30Z M4 22 C4 14 14 14 14 22 C14 30 4 30 4 22Z M30 22 C30 14 40 14 40 22 C40 30 30 30 30 22Z' fill='%23C1C}'/>"
           "<rect x='17' y='17' width='10' height='10' transform='rotate(45 22 22)' fill='%23C2C}'/>"
           "<path d='M0 0 H44 V44 H0Z' fill='none' stroke='%23C1C}' stroke-width='1.4'/>"
           "</svg>")

GREECE_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
               "<rect width='44' height='44' fill='%23f8f6f0'/>"
               "<path d='M0 34 H8 V10 H30 V28 H16 V18 H22 M44 34 H36' fill='none' stroke='%23C1C}' stroke-width='3' stroke-linecap='square'/>"
               "<path d='M0 40 H44' stroke='%23C1C}' stroke-width='2'/>"
               "<circle cx='38' cy='8' r='3' fill='%23C2C}'/>"
               "</svg>")

SWISS_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
              "<rect width='44' height='44' fill='%23fbf6f2'/>"
              "<g fill='%23ffffff' stroke='%23C1C}' stroke-width='1.4'>"
              "<path d='M22 8 Q25 16 22 20 Q19 16 22 8Z M22 36 Q25 28 22 24 Q19 28 22 36Z M8 22 Q16 19 20 22 Q16 25 8 22Z M36 22 Q28 19 24 22 Q28 25 36 22Z'/>"
              "<path d='M12 12 Q19 16 20 20 Q16 19 12 12Z M32 12 Q25 16 24 20 Q28 19 32 12Z M12 32 Q19 28 20 24 Q16 25 12 32Z M32 32 Q25 28 24 24 Q28 25 32 32Z'/></g>"
              "<circle cx='22' cy='22' r='3.4' fill='%23C2C}'/>"
              "</svg>")

VIET_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
             "<rect width='44' height='44' fill='%23fbf1d8'/>"
             "<path d='M22 4 V9' stroke='%23C2C}' stroke-width='1.4'/>"
             "<ellipse cx='22' cy='20' rx='9' ry='11' fill='%23C1C}'/>"
             "<path d='M22 9 C17 13 17 27 22 31 M22 9 C27 13 27 27 22 31' fill='none' stroke='%23C2C}' stroke-width='1' opacity='.8'/>"
             "<rect x='18' y='7.5' width='8' height='2.4' fill='%23C2C}'/><rect x='18' y='30' width='8' height='2.4' fill='%23C2C}'/>"
             "<path d='M22 32.5 V40 M20 33 L19 39 M24 33 L25 39' stroke='%23C1C}' stroke-width='1.1'/></svg>")

BALI_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
             "<rect width='44' height='44' fill='%23f6efe0'/>"
             "<path d='M6 40 V34 H8 V28 H10 V22 H12 V16 H14 V10 H16 V6 H19 V40Z' fill='%23C1C}'/>"
             "<path d='M38 40 V34 H36 V28 H34 V22 H32 V16 H30 V10 H28 V6 H25 V40Z' fill='%23C1C}'/>"
             "<path d='M19 6 V40 M25 6 V40' stroke='%23C2C}' stroke-width='1.2'/>"
             "<rect x='4' y='40' width='36' height='2' fill='%23C2C}'/></svg>")

MEX_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
            "<rect width='44' height='44' fill='%23fbf6ec'/>"
            "<path d='M0 0 Q11 7 0 14 M44 0 Q33 7 44 14 M0 30 Q11 37 0 44 M44 30 Q33 37 44 44' fill='none' stroke='%23C2C}' stroke-width='2'/>"
            "<g fill='%23C1C}'><circle cx='22' cy='22' r='4'/>"
            "<path d='M22 6 C26 12 26 16 22 18 C18 16 18 12 22 6Z M22 38 C26 32 26 28 22 26 C18 28 18 32 22 38Z "
            "M6 22 C12 18 16 18 18 22 C16 26 12 26 6 22Z M38 22 C32 18 28 18 26 22 C28 26 32 26 38 22Z'/></g></svg>")

EU_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
           "<rect width='44' height='44' fill='%23f4efe4'/>"
           "<g fill='none' stroke='%23C1C}' stroke-width='1.6'>"
           "<path d='M0 44 A22 22 0 0 1 44 44 M8 44 A14 14 0 0 1 36 44 M16 44 A6 6 0 0 1 28 44'/>"
           "<path d='M-22 22 A22 22 0 0 1 22 22 M22 22 A22 22 0 0 1 66 22' opacity='.55'/></g>"
           "<g fill='%23C2C}'><circle cx='22' cy='37' r='1.8'/><circle cx='0' cy='15' r='1.8'/><circle cx='44' cy='15' r='1.8'/></g></svg>")

MY_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
           "<rect width='44' height='44' fill='%23fbf3e6'/>"
           "<path d='M22 4 L40 22 L22 40 L4 22Z' fill='none' stroke='%23C1C}' stroke-width='2.4'/>"
           "<path d='M22 12 L32 22 L22 32 L12 22Z' fill='%23C2C}'/>"
           "<path d='M22 17 L27 22 L22 27 L17 22Z' fill='%23fbf3e6'/>"
           "<circle cx='4' cy='4' r='2' fill='%23C1C}'/><circle cx='40' cy='4' r='2' fill='%23C1C}'/><circle cx='4' cy='40' r='2' fill='%23C1C}'/><circle cx='40' cy='40' r='2' fill='%23C1C}'/>"
           "</svg>")

MV_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
           "<rect width='44' height='44' fill='%23f6f1e4'/>"
           "<path d='M0 16 Q11 6 22 16 T44 16' fill='none' stroke='%23C1C}' stroke-width='2.4'/>"
           "<path d='M0 28 Q11 18 22 28 T44 28' fill='none' stroke='%23C1C}' stroke-width='2.4' opacity='.7'/>"
           "<path d='M0 40 Q11 30 22 40 T44 40' fill='none' stroke='%23C1C}' stroke-width='2.4' opacity='.45'/>"
           "<circle cx='34' cy='7' r='3.4' fill='%23C2C}'/>"
           "</svg>")

SG_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
           "<rect width='44' height='44' fill='%23fbf1ec'/>"
           "<ellipse cx='13' cy='20' rx='9' ry='6' fill='%23C1C}' opacity='.55' transform='rotate(-20 13 20)'/>"
           "<ellipse cx='31' cy='20' rx='9' ry='6' fill='%23C1C}' opacity='.55' transform='rotate(20 31 20)'/>"
           "<ellipse cx='22' cy='12' rx='5' ry='8' fill='%23C1C}' opacity='.55'/>"
           "<path d='M15 24 Q22 38 29 24 Q22 28 15 24Z' fill='%23C1C}'/><circle cx='22' cy='24' r='2.6' fill='%23C2C}'/>"
           "</svg>")

AE_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
           "<rect width='44' height='44' fill='%23f6efe2'/>"
           "<rect x='12' y='12' width='20' height='20' fill='%23C1C}' opacity='.55'/>"
           "<rect x='12' y='12' width='20' height='20' fill='%23C1C}' opacity='.55' transform='rotate(45 22 22)'/>"
           "<circle cx='22' cy='22' r='5' fill='%23f6efe2'/><circle cx='22' cy='22' r='2.6' fill='%23C2C}'/>"
           "</svg>")

LK_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
           "<rect width='44' height='44' fill='%23f7eedd'/>"
           "<path d='M22 8 Q30 18 22 30 Q14 18 22 8Z' fill='%23C1C}' opacity='.6'/>"
           "<path d='M22 30 Q10 26 8 16 Q18 18 22 30Z' fill='%23C1C}' opacity='.45'/>"
           "<path d='M22 30 Q34 26 36 16 Q26 18 22 30Z' fill='%23C1C}' opacity='.45'/>"
           "<path d='M10 34 H34' stroke='%23C2C}' stroke-width='2.4' stroke-linecap='round'/>"
           "</svg>")

AZ_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
           "<rect width='44' height='44' fill='%23f4e8d2'/>"
           "<path d='M22 36 C10 36 8 22 16 14 C22 8 32 10 30 18 C28 24 22 22 23 17' fill='none' stroke='%23C1C}' stroke-width='3' stroke-linecap='round'/>"
           "<circle cx='19' cy='26' r='3' fill='%23C2C}'/>"
           "</svg>")

NP_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
           "<rect width='44' height='44' fill='%23f3e6d6'/>"
           "<path d='M8 30 Q22 12 36 30Z' fill='%23C1C}' opacity='.55'/>"
           "<rect x='18' y='10' width='8' height='8' fill='%23C2C}'/>"
           "<path d='M22 4 V10' stroke='%23C2C}' stroke-width='2'/>"
           "<path d='M6 34 H38' stroke='%23C1C}' stroke-width='2.4' stroke-linecap='round'/>"
           "</svg>")

KR_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
           "<rect width='44' height='44' fill='%23f6f0e2'/>"
           "<rect x='7' y='7' width='30' height='30' fill='none' stroke='%23C1C}' stroke-width='2.4'/>"
           "<path d='M7 22 H37 M22 7 V37 M14 7 V14 H7 M30 37 V30 H37 M30 7 V14 H37 M14 37 V30 H7' fill='none' stroke='%23C1C}' stroke-width='1.6'/>"
           "<circle cx='22' cy='22' r='4' fill='%23C2C}'/>"
           "</svg>")

AU_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
           "<rect width='44' height='44' fill='%23f5e8d2'/>"
           "<path d='M8 36 C16 26 24 18 36 8' stroke='%23C2C}' stroke-width='2.2' fill='none'/>"
           "<circle cx='16' cy='24' r='5' fill='%23C1C}'/><circle cx='26' cy='16' r='5' fill='%23C1C}'/><circle cx='22' cy='30' r='4' fill='%23C1C}'/>"
           "<circle cx='33' cy='11' r='3.4' fill='%23C1C}'/>"
           "</svg>")

NZ_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
           "<rect width='44' height='44' fill='%23eef3ea'/>"
           "<path d='M10 38 C10 22 16 10 28 10 C36 10 38 20 32 24 C27 27 22 22 25 18 C27 16 30 17 30 19' stroke='%23C1C}' stroke-width='3' fill='none' stroke-linecap='round'/>"
           "<circle cx='36' cy='36' r='2.2' fill='%23C2C}'/><circle cx='8' cy='8' r='2.2' fill='%23C2C}'/>"
           "</svg>")

US_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
           "<rect width='44' height='44' fill='%23f6f3ec'/>"
           "<path d='M22 5 L26 18 L39 22 L26 26 L22 39 L18 26 L5 22 L18 18Z' fill='%23C1C}'/>"
           "<path d='M22 5 L26 18 L22 22Z M39 22 L26 26 L22 22Z M22 39 L18 26 L22 22Z M5 22 L18 18 L22 22Z' fill='%23C2C}'/>"
           "</svg>")

CA_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
           "<rect width='44' height='44' fill='%23f7f2ea'/>"
           "<path transform='translate(22 21)' d='M0 -18 L3 -11 L7 -13 L6 -5 L12 -9 L11 -6 L16 -6 L13 -1 L15 1 L8 5 L9 8 L1 7 L1 15 L-1 15 L-1 7 L-9 8 L-8 5 L-15 1 L-13 -1 L-16 -6 L-11 -6 L-12 -9 L-6 -5 L-7 -13 L-3 -11Z' fill='%23C1C}'/>"
           "</svg>")

CN_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
           "<rect width='44' height='44' fill='%23f8f3ea'/>"
           "<circle cx='22.0' cy='13.0' r='7' fill='%23C1C}'/><circle cx='30.6' cy='19.2' r='7' fill='%23C1C}'/><circle cx='27.3' cy='29.3' r='7' fill='%23C1C}'/><circle cx='16.7' cy='29.3' r='7' fill='%23C1C}'/><circle cx='13.4' cy='19.2' r='7' fill='%23C1C}'/>"
           "<circle cx='22' cy='22' r='4.5' fill='%23C2C}'/>"
           "</svg>")

CR_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
           "<rect width='44' height='44' fill='%23f4f1e6'/>"
           "<circle cx='22' cy='22' r='17' fill='none' stroke='%23C1C}' stroke-width='2.4'/>"
           "<path d='M22 8 L25 19 L36 22 L25 25 L22 36 L19 25 L8 22 L19 19Z' fill='%23C1C}'/>"
           "<path d='M22 13 L24 20 L31 22 L24 24 L22 31 L20 24 L13 22 L20 20Z' fill='%23C2C}'/>"
           "<circle cx='22' cy='22' r='3' fill='%232f6aa8'/>"
           "</svg>")

THAI_TILE = ("<svg xmlns='http://www.w3.org/2000/svg' width='44' height='44' viewBox='0 0 44 44'>"
             "<rect width='44' height='44' fill='%23fbf3e6'/>"
             "<path d='M22 6 C28 14 28 20 22 26 C16 20 16 14 22 6Z' fill='%23C1C}'/>"
             "<path d='M22 26 C14 24 9 18 8 12 C14 14 19 18 22 26Z M22 26 C30 24 35 18 36 12 C30 14 25 18 22 26Z' fill='%23C1C}' opacity='.75'/>"
             "<path d='M8 32 H36 M12 36 H32' stroke='%23C2C}' stroke-width='2.2' stroke-linecap='round'/>"
             "<circle cx='4' cy='4' r='2' fill='%23C2C}'/><circle cx='40' cy='4' r='2' fill='%23C2C}'/><circle cx='4' cy='40' r='2' fill='%23C2C}'/><circle cx='40' cy='40' r='2' fill='%23C2C}'/>"
             "</svg>")

COUNTRIES = {
    "portugal-travel-packing-guide": {
        "code": "pt",
        "name": "Portugal",
        "region": "Europe",
        "places": "Lisbon · Porto · Sintra · the Algarve · Madeira",
        "scene": "lisbon-tram",
        "c1": "1f4e9c",     # azulejo cobalt
        "c1dark": "16326b",
        "c2": "f2b705",     # tram yellow
        "c3": "c8553d",     # terracotta
        "tint": "eef3fb",
        # (icon, label, text, anchor, FACT that must be in the page, case-insensitive)
        "quick": [
            ("&#128706;", "Visa-free stay", "Up to 90 days in any 180 for US, UK, Canadian and Australian passports",
             "visa-requirements", "Up to 90 days within a 180-day period"),
            ("&#128176;", "Money", "Euro. Tipping is not expected; rounding up is appreciated",
             "budget", "Rounding up to nearest euro or 5-10% for good service is appreciated, not expected"),
            ("&#128172;", "Say", "Olá, Obrigado, Desculpe", "cultural-etiquette", "Olá, Obrigado, Desculpe"),
            ("&#128646;", "Lisbon to Porto", "About 2.5 hours by express train", "transportation",
             "Lisbon to Porto takes 2.5 hours express"),
        ],
        # the h2 whose h3 sections become city cards
        "cities": "city-guides",
        "packing": "seasonal-packing",
    },
    "spain-travel-packing-guide": {
        "code": "es", "name": "Spain", "region": "Europe",
        "places": "Barcelona · Madrid · Seville · San Sebastián · Mallorca",
        "scene": "seville-sunset", "tile": SPAIN_TILE,
        "c1": "b3262e", "c1dark": "7a1a22", "c2": "f2a900", "c3": "1f6f8b", "tint": "fbf0e6",
        "hero": ("3b1530", "8e2b3a", "8e2b3a"),
        "quick": [
            ("&#128706;", "Visa-free stay", "90 days in any 180 for US, UK, Canadian and Australian passports",
             "visa", "allowed 90 days within any 180-day period"),
            ("&#128176;", "Money", "Euro. Tipping is not expected; 5-10% for exceptional service is appreciated",
             "culture", "Leaving 5-10% for exceptional service is appreciated but not expected"),
            ("&#128172;", "Say", "Hola, Gracias, Por favor", "culture", "Gracias"),
            ("&#128646;", "Madrid to Barcelona", "About 2.5 hours by high-speed AVE train", "transport",
             "Madrid-Barcelona takes 2.5 hours"),
        ],
        "cities": "cities",
        "packing": "seasonal",
    },
    # the Spain 10-day itinerary in Spain's look (owner, 9 Dec 2026: "of course give it the Spain look"); no city cards
    "spain-10-day-itinerary-mid-range": {
        "code": "es", "name": "Spain in 10 days", "region": "Europe",
        "places": "Barcelona · Madrid · Seville · Granada",
        "scene": "seville-sunset", "tile": SPAIN_TILE,
        "c1": "b3262e", "c1dark": "7a1a22", "c2": "f2a900", "c3": "1f6f8b", "tint": "fbf0e6",
        "hero": ("3b1530", "8e2b3a", "8e2b3a"),
        "quick": [
            ("&#128506;", "The route", "Barcelona 3 days, Madrid 3, Seville 2, Granada 2",
             "the-route-barcelona-madrid", "Barcelona (3 days) &rarr; Madrid (3 days) &rarr; Seville (2 days) &rarr; Granada (2 days)"),
            ("&#128646;", "Barcelona to Madrid", "About 2.5 hours by high-speed AVE train",
             "the-route-barcelona-madrid", "Barcelona &rarr; Madrid: 2.5 hours"),
            ("&#127984;", "The Alhambra", "It sells out weeks ahead: book your ticket first",
             "day-9-granada-the", "the Alhambra sells out weeks ahead"),
            ("&#128179;", "Paying by card", "Choose \"charge in euros\" at the card machine",
             "quick-budget-overview-10", "Always select &ldquo;charge in euros&rdquo;"),
        ],
        "cities": None,
        "hero_pad": 200,
    },
    "italy-travel-packing-guide": {
        "code": "it", "name": "Italy", "region": "Europe",
        "places": "Rome · Venice · Florence · Milan · the Amalfi Coast",
        "scene": "florence-dusk", "tile": ITALY_TILE,
        "c1": "b4533a", "c1dark": "7d3624", "c2": "5f7f3f", "c3": "d9a05b", "tint": "faf0e6",
        "hero": ("1d2340", "4b3a6b", "9b5f7f"),
        "quick": [
            ("&#128706;", "Visa-free stay", "Up to 90 days in any 180 for US, UK, Canadian and Australian passports",
             "visa-requirements", "up to 90 days within a 180-day period"),
            ("&#128176;", "Money", "Euro. Tipping is not mandatory; rounding up is appreciated",
             "cultural-etiquette", "Tipping: Not mandatory. Rounding up or 5-10% for excellent service is appreciated, not expected"),
            ("&#128172;", "Say", "Buongiorno, Grazie", "cultural-etiquette", "Grazie"),
            ("&#127837;", "Meal times", "Lunch 1-3 PM, dinner 8-10 PM; few full meals between 3 and 7",
             "cultural-etiquette", "Lunch is 1-3 PM (main meal). Dinner is 8-10 PM"),
        ],
        "cities": "city-guides",
        "packing": "seasonal-packing",
    },
    # the Italy 7-day itinerary in Italy's look (owner, 9 Dec 2026: "check for this also"), like the Spain one
    "italy-7-day-itinerary-mid-range": {
        "code": "it", "name": "Italy in 7 days", "region": "Europe",
        "places": "Rome · Florence · Venice",
        "scene": "florence-dusk", "tile": ITALY_TILE,
        "c1": "b4533a", "c1dark": "7d3624", "c2": "5f7f3f", "c3": "d9a05b", "tint": "faf0e6",
        "hero": ("1d2340", "4b3a6b", "9b5f7f"),
        "quick": [
            ("&#128506;", "The route", "Rome, Florence, Venice by high-speed train; no car needed",
             "the-route-rome-florence", "connects Rome, Florence, and Venice by high-speed train &mdash; no car rental needed"),
            ("&#128646;", "By fast train", "Rome to Florence 1.5 hours, Florence to Venice 2 hours",
             "the-route-rome-florence", "Rome &rarr; Florence is 1.5 hours"),
            ("&#127963;", "The Pantheon", "Free, but you need a reservation",
             "day-1-rome-ancient", "The Pantheon (free, but reservation required)"),
            ("&#127800;", "Best months", "Late April to mid-May, mid-September to October",
             "best-time-to-visit", "Late April to mid-May and mid-September to October"),
        ],
        "cities": None,
    },
    "france-travel-packing-guide": {
        "code": "fr", "name": "France", "region": "Europe",
        "places": "Paris · Nice · Provence · Lyon · Marseille · Alsace · the Loire",
        "scene": "paris-evening", "tile": FRANCE_TILE,
        "c1": "23395d", "c1dark": "16243e", "c2": "c0392b", "c3": "b98a3e", "tint": "eef1f7",
        "hero": ("141b3a", "283a6e", "6f6fa8"),
        "quick": [
            ("&#128706;", "Visa-free stay", "Up to 90 days in any 180 for US, UK, Canadian and Australian passports",
             "visa-requirements", "up to 90 days within a 180-day period"),
            ("&#128176;", "Money", "Euro. Service is included in the bill; rounding up is appreciated",
             "food-drink", "Service charge included in bill"),
            ("&#128172;", "Say", "Bonjour first, then S'il vous plaît, Merci", "cultural-etiquette",
             "Greeting people with \"Bonjour\" before any interaction is important"),
            ("&#128646;", "Paris by train", "Lyon about 2 hours, Nice about 5.5 hours", "transportation",
             "Paris-Nice: 5.5 hours; Paris-Lyon: 2 hours"),
        ],
        "cities": "city-guides",
        "packing": "seasonal-packing",
    },
    # Germany (9 Dec 2026, owner: "do Germany"): a Christmas market at dusk, the half-timbered frame as its pattern
    "germany-travel-packing-guide": {
        "code": "de", "name": "Germany", "region": "Europe",
        "places": "Berlin · Munich · Hamburg · Cologne · Bavaria · the Black Forest",
        "scene": "xmas-market", "tile": GERMANY_TILE,
        "c1": "2f5d3a", "c1dark": "1f3f27", "c2": "a8322a", "c3": "c99a2e", "tint": "eef4ee",
        "hero": ("141b3a", "1d2550", "3b3f78"),
        "quick": [
            ("&#128706;", "Visa-free stay", "Up to 90 days in any 180 for US, UK, Canadian and Australian passports",
             "visa-requirements", "up to 90 days within a 180-day period"),
            ("&#128176;", "Money", "Euro. Carry cash: many small places and markets take nothing else",
             "cultural-etiquette", "many small establishments and markets cash-only"),
            ("&#128722;", "Sundays", "Most shops close on Sundays and public holidays", "cultural-etiquette",
             "most shops closed sundays and public holidays"),
            ("&#128646;", "Berlin to Munich", "About 4 hours by ICE train", "transportation",
             "Berlin-Munich: 4 hours ICE"),
        ],
        "cities": "city-guides",
        "packing": "seasonal-packing",
    },
    # the United Kingdom (9 Dec 2026, owner: "do UK"): London at dusk, a Victorian quatrefoil tile
    "uk-travel-packing-guide": {
        "code": "uk", "name": "United Kingdom", "region": "Europe",
        "places": "London · Edinburgh · Manchester · Liverpool · Oxford · Cambridge · the Cotswolds",
        "scene": "london-dusk", "tile": UK_TILE,
        "c1": "1f3a6e", "c1dark": "142650", "c2": "c8102e", "c3": "c99a2e", "tint": "eef1f8",
        "hero": ("141b3a", "22305e", "53588f"),
        "quick": [
            ("&#128706;", "Before you fly", "Visa-free visitors (US, Canada, Australia, EU and more) need an ETA first",
             "visa-requirements", "they must hold an Electronic Travel Authorisation (ETA) before they travel"),
            ("&#128176;", "Money", "Pound sterling. Tipping is optional; 10-15% for good service",
             "cultural-etiquette", "Tipping is optional (not mandatory like in the US). 10-15% tip for good service is appreciated"),
            ("&#128652;", "London buses", "Oyster card or contactless only; no cash", "transportation",
             "Oyster card or contactless only (cash not accepted anymore)"),
            ("&#128268;", "Plugs", "Type G, three rectangular pins, 230V: bring an adapter", "checklist",
             "UK uses Type G: 3 rectangular pins, 230V/50Hz"),
        ],
        "cities": "city-guides",
        "packing": "seasonal-packing",
    },
    # Greece (9 Dec 2026, owner: "do Greece"): a Cycladic village at sunset, the Greek key as its tile
    "greece-travel-packing-guide": {
        "code": "gr", "name": "Greece", "region": "Europe",
        "places": "Athens · Santorini · Mykonos · Crete · Rhodes · Corfu",
        "scene": "santorini-sunset", "tile": GREECE_TILE,
        "c1": "1d5fa8", "c1dark": "123f73", "c2": "c2185b", "c3": "6f8f4a", "tint": "eaf2fb",
        "hero": ("141b3a", "3a3570", "8a5a86"),
        "quick": [
            ("&#128706;", "Visa-free stay", "Up to 90 days in any 180 for US, UK, Canadian and Australian passports",
             "visa-entry", "up to 90 days within a 180-day period"),
            ("&#9972;", "Ferries", "Be at the port 30-45 minutes before departure", "ferry-logistics",
             "Arrive at port 30-45 minutes before departure"),
            ("&#9962;", "Churches", "Cover shoulders and knees", "cultural", "cover shoulders and knees"),
            ("&#128336;", "Afternoons", "Many small shops close from 2 to 5 pm", "cultural",
             "Siesta time (2-5pm): Many small shops close"),
        ],
        "cities": "island-guides",
        "packing": "what-to-pack",
    },
    # Switzerland (9 Dec 2026, owner: "do Switzerland"): an Alpine village at dusk, an edelweiss tile
    "switzerland-travel-packing-guide": {
        "code": "ch", "name": "Switzerland", "region": "Europe",
        "places": "Zurich · Lucerne · Interlaken · Zermatt · Geneva · Bern",
        "scene": "alpine-village", "tile": SWISS_TILE,
        "c1": "b5172e", "c1dark": "7a0f1f", "c2": "c99a2e", "c3": "2f5d3a", "tint": "fbefef",
        "hero": ("141b3a", "24305e", "5d6a9e"),
        "quick": [
            ("&#128706;", "Visa-free stay", "Up to 90 days in any 180 for US, UK, Canadian and Australian passports",
             "visa-requirements", "up to 90 days within a 180-day period"),
            ("&#128176;", "Tipping", "Service is included in prices; a tip is not expected", "cultural-etiquette",
             "Service included in prices. 5-10% for exceptional service appreciated but not expected"),
            ("&#128268;", "Plugs", "Type J, three round pins: an EU plug may not fit", "checklist",
             "Type J Swiss outlet - 3 round pins in triangle, NOT EU"),
            ("&#128167;", "Water", "Tap water is drinkable everywhere: bring a bottle", "food-drink",
             "Tap water is drinkable everywhere and excellent"),
        ],
        "cities": "city-guides",
        "packing": "seasonal-packing",
    },
    # the Thailand 7-day itinerary (9 Dec 2026, owner: "do the Thailand itinerary"): a temple, a river and karst islands
    "thailand-7-day-itinerary-mid-range": {
        "code": "th", "name": "Thailand in 7 days", "region": "Asia",
        "places": "Bangkok · Chiang Mai · Krabi and the islands",
        "scene": "thai-temple", "tile": THAI_TILE,
        "c1": "a3242c", "c1dark": "6e1820", "c2": "d4a017", "c3": "1f7a6a", "tint": "fbf0ec",
        "hero": ("1d1838", "3a2a5e", "8a4a7a"),
        "quick": [
            ("&#128506;", "The route", "Bangkok 2 days, Chiang Mai 2, the islands 3", "itinerary",
             "the chaotic, food-obsessed capital (2 days), the cultural heartland of the north (2 days), and the tropical island coast (3 days)"),
            ("&#9992;&#65039;", "Between cities", "Book domestic flights a few weeks ahead", "itinerary",
             "Book domestic flights a few weeks ahead; fares change with the date"),
            ("&#127983;", "The Grand Palace", "Start at 8:30 am, before the heat and the crowds", "day-1",
             "Start early (8:30 AM) at the Grand Palace"),
            ("&#9728;&#65039;", "Best months", "November to February: the cool, dry season", "best-time",
             "Cool Season (Nov&ndash;Feb)"),
        ],
        "cities": None,
        "hero_pad": 200,
    },
    # the Thailand guide (9 Dec 2026, owner: "check this too"), in the itinerary's Thailand look; made global 10 Dec 2026 (D83)
    "thailand-travel-packing-guide": {
        "code": "th", "name": "Thailand", "region": "Asia",
        "places": "Bangkok · Phuket · Krabi · Chiang Mai · Koh Samui",
        "scene": "thai-temple", "tile": THAI_TILE,
        "c1": "a3242c", "c1dark": "6e1820", "c2": "d4a017", "c3": "1f7a6a", "tint": "fbf0ec",
        "hero": ("1d1838", "3a2a5e", "8a4a7a"),
        "quick": [
            ("&#128706;", "Visa-free", "Many passports, including the UK and India: up to 30 days for tourism", "visa",
             "enter thailand without a visa for up to 30 days"),
            ("&#128241;", "Arrival card", "File the free Digital Arrival Card online within 3 days before you land", "visa",
             "Submit it online within 3 days before you land"),
            ("&#128095;", "Temples", "Shoes off before temples and homes; slip-ons help", "etiquette",
             "Always take off shoes before entering temples, homes"),
            ("&#128176;", "Markets", "Haggling is normal: start at 50-60% of the asking price", "etiquette",
             "Start at 50&ndash;60% of the asking price"),
        ],
        "cities": None,
        "packing": "packing-list",
        "h2_plain": True,
    },
    # the Vietnam 10-day itinerary (9 Dec 2026, owner: "do the Vietnam itinerary"): Hoi An's silk lanterns and Ha Long Bay
    "vietnam-10-day-itinerary-mid-range": {
        "code": "vn", "name": "Vietnam in 10 days", "region": "Asia",
        "places": "Hanoi · Ha Long Bay · Hoi An · Ho Chi Minh City",
        "scene": "hoian-halong", "tile": VIET_TILE,
        "c1": "c62a24", "c1dark": "861a16", "c2": "e0a21b", "c3": "2f7a5a", "tint": "fdf3e2",
        "hero": ("1c1a3e", "2e2a5a", "6a3f6e"),
        "quick": [
            ("&#128506;", "The route", "North to south: Hanoi 2 days, Ha Long Bay 2, Hoi An 3, Saigon 3", "itinerary",
             "North to south: 2 days in Hanoi, 2 on Ha Long Bay, 3 in Hoi An, 3 in Saigon"),
            ("&#9973;", "Ha Long Bay", "Nearly 2,000 limestone karsts and islands", "day-3-4",
             "Nearly 2,000 limestone karsts and islands"),
            ("&#129525;", "Hoi An tailors", "Suits, dresses and shoes made in 24-48 hours", "day-5",
             "custom suits, dresses, coats, and shoes made in 24&ndash;48 hours"),
            ("&#9728;&#65039;", "Best months", "March-April and October-November; avoid Tet week", "best-time",
             "March&ndash;April and October&ndash;November offer the best overlap"),
        ],
        "cities": None,
        "hero_pad": 200,
    },
    # the Bali 10-day itinerary (9 Dec 2026, owner: "do Bali"): rice terraces and a split temple gate
    "bali-10-day-itinerary-mid-range": {
        "code": "ba", "name": "Bali in 10 days", "region": "Asia",
        "places": "Ubud · Seminyak and Canggu · Uluwatu · Nusa Penida",
        "scene": "bali-terraces", "tile": BALI_TILE,
        "c1": "a8482a", "c1dark": "6e2e1a", "c2": "d9a52a", "c3": "3f8a3a", "tint": "f8efe2",
        "hero": ("1e1a3e", "33285a", "7a4a76"),
        "quick": [
            ("&#128506;", "The route", "From the interior to the coast and out to the islands", "itinerary",
             "flows from the cultural interior to the coast and out to the islands"),
            ("&#127806;", "Tegallalang", "Arrive by 7:30 am, before the crowds", "day-2",
             "Arrive early (7:30 AM) at Tegallalang"),
            ("&#128725;", "Temples", "Bring a sarong, or rent one at the entrance", "day-3",
             "Bring a sarong (or rent one at the entrance)"),
            ("&#9728;&#65039;", "Best months", "May-June and September: dry, with thinner crowds", "best-time",
             "May&ndash;June and September offer the sweet spot"),
        ],
        "cities": None,
        "hero_pad": 200,
    },
    # the Vietnam and Bali guides for travellers from India (9 Dec 2026, owner: "please check"), in their itineraries' looks
    # made global 10 Dec 2026 (D83)
    "vietnam-travel-packing-guide": {
        "code": "vn", "name": "Vietnam", "region": "Asia",
        "places": "Hanoi · Ha Long Bay · Hoi An · Ho Chi Minh City · Sapa",
        "scene": "hoian-halong", "tile": VIET_TILE,
        "c1": "c62a24", "c1dark": "861a16", "c2": "e0a21b", "c3": "2f7a5a", "tint": "fdf3e2",
        "hero": ("1c1a3e", "2e2a5a", "6a3f6e"),
        "quick": [
            ("&#128706;", "E-visa", "Open to every nationality, up to 90 days; 3-5 working days to process", "visa",
             "citizens of all countries and territories can apply for an e-visa online"),
            ("&#9203;", "Visa-free", "25 countries, including the UK and much of Europe: up to 45 days", "visa",
             "visa-free entry for up to 45 days"),
            ("&#127777;&#65039;", "Weather", "1,650 km north to south: layers for the north, light clothes for the south", "weather",
             "Vietnam stretches 1,650 km north to south"),
            ("&#129525;", "Hoi An", "Get a suit made in 24 hours", "experiences",
             "get a suit made in 24 hours"),
        ],
        "cities": None,
        "packing": "packing-list",
        "h2_plain": True,
    },
    # made global 10 Dec 2026 (D83)
    "bali-travel-packing-guide": {
        "code": "ba", "name": "Bali", "region": "Asia",
        "places": "Ubud · Seminyak · Uluwatu · Nusa Penida",
        "scene": "bali-terraces", "tile": BALI_TILE,
        "c1": "a8482a", "c1dark": "6e2e1a", "c2": "d9a52a", "c3": "3f8a3a", "tint": "f8efe2",
        "hero": ("1e1a3e", "33285a", "7a4a76"),
        "quick": [
            ("&#128706;", "Visa on arrival", "Most visitors, at Denpasar airport or online ahead as an e-VOA", "visa",
             "or apply for the same visa online beforehand as an"),
            ("&#128197;", "How long", "30 days, extendable for another 30", "visa",
             "The VOA is valid for 30 days and can be extended for another 30 days"),
            ("&#9748;", "Seasons", "Dry April to October, wet November to March", "weather",
             "dry (April&ndash;October) and wet (November&ndash;March)"),
            ("&#129367;", "Food", "Vegetarian food is easy, above all in Ubud", "tips",
             "Bali is probably the most vegetarian-friendly place in Southeast Asia"),
        ],
        "cities": None,
        "packing": "packing-list",
        "h2_plain": True,
    },
    # the Mexico 7-day itinerary (9 Dec 2026, owner: "do Mexico"): papel picado, a pyramid and Talavera blue
    "mexico-7-day-itinerary-mid-range": {
        "code": "mx", "name": "Mexico in a week", "region": "North America",
        "places": "Mexico City · Oaxaca · Tulum",
        "scene": "mexico-pyramid", "tile": MEX_TILE,
        "c1": "1f5fa0", "c1dark": "143f6e", "c2": "e4337a", "c3": "f2a516", "tint": "fbf3e6",
        "hero": ("1e1838", "3a2350", "8a3a5a"),
        "quick": [
            ("&#128506;", "The route", "Mexico City 3 days, Oaxaca 2, Tulum 2", "the-route-mexico-city",
             "The Route: Mexico City &rarr; Oaxaca &rarr; Tulum"),
            ("&#127963;&#65039;", "Teotihuac&aacute;n", "Leave by 7 am, before the heat and the crowds", "day-1-mexico-city",
             "Leave early (7 AM) for Teotihuac&aacute;n"),
            ("&#127754;", "Tulum", "Maya ruins on a cliff above the Caribbean; go early, before the heat", "day-6-tulum-ruins",
             "Maya ruins on a cliff above the Caribbean Sea"),
            ("&#9728;&#65039;", "Best months", "February to April: great weather, thinner crowds", "best-time-to-visit",
             "February&ndash;April is the sweet spot"),
        ],
        "cities": None,
        "hero_pad": 200,
    },
    # the Mexico guide (9 Dec 2026, owner: "do the Mexico guide"), in the itinerary's Mexico look
    "mexico-travel-packing-guide": {
        "code": "mx", "name": "Mexico", "region": "North America",
        "places": "Mexico City · Oaxaca · Canc&uacute;n and the Riviera Maya · Puerto Vallarta · San Miguel de Allende",
        "scene": "mexico-pyramid", "tile": MEX_TILE,
        "c1": "1f5fa0", "c1dark": "143f6e", "c2": "e4337a", "c3": "f2a516", "tint": "fbf3e6",
        "hero": ("1e1838", "3a2350", "8a3a5a"),
        "quick": [
            ("&#128167;", "Water", "Stick to bottled water (agua purificada)", "food-drink",
             "Stick to bottled water (agua purificada)"),
            ("&#127869;&#65039;", "Meal times", "Lunch (comida), 1-3 pm, is the main meal", "cultural-etiquette",
             "Lunch (comida) is 1-3 PM, the main meal"),
            ("&#128717;&#65039;", "Bargaining", "Expected in markets (tianguis), not in shops or restaurants", "cultural-etiquette",
             "Expected in markets (tianguis) but not in shops or restaurants"),
            ("&#128652;", "Between cities", "First-class buses; book 1-2 days ahead at peak times", "transportation",
             "first-class bus companies are the backbone of Mexican transport"),
        ],
        "cities": "city-guides",
        "packing": "seasonal-packing",
    },
    "europe-travel-packing-list": {
        "code": "eu", "name": "Europe", "region": "Packing lists",
        "places": "Paris · Rome · Barcelona · London · Amsterdam",
        "scene": "europe-rail", "tile": EU_TILE,
        "c1": "2a5a8a", "c1dark": "1c3e62", "c2": "b8483a", "c3": "e9b13a", "tint": "f6f1e6",
        "hero": ("1a2244", "24305e", "5a4a7a"),
        "quick": [
            ("&#128095;", "Shoes", "Broken-in walking shoes: 8&ndash;15 km a day", "footwear-the-1-priority",
             "You'll cover 8–15km per day"),
            ("&#128268;", "Plugs", "Type C, F (Germany, Austria), G (UK)", "electronics-adapters",
             "Type C (standard EU), Type F (Germany/Austria), Type G (UK)"),
            ("&#129523;", "Carry-on", "55 x 40 x 20 cm on most airlines; check yours", "carry-on-only-packing",
             "55x40x20cm (22x16x8in) for most European airlines"),
            ("&#9962;", "Churches", "Cover shoulders and knees; pack a scarf", "city-specific-packing-tips",
             "Shoulders and knees must be covered"),
        ],
        "cities": "city-specific-packing-tips",
        "old_hero": True,
        "h2_plain": True,
    },
    # the Malaysia guide (10 Dec 2026, owner: "start with Malaysia"; the guide from India rewritten as a global guide with a
    # "Travelling from India" section): Kuala Lumpur's towers over a Penang shophouse row; a songket diamond tile
    "malaysia-travel-packing-guide": {
        "code": "my", "name": "Malaysia", "region": "Asia",
        "places": "Kuala Lumpur · Penang · Langkawi · Melaka · Borneo",
        "scene": "kl-skyline", "tile": MY_TILE,
        "c1": "0f6e64", "c1dark": "0a4a44", "c2": "c8282e", "c3": "e9b13a", "tint": "f8efe0",
        "hero": ("1a2148", "1f2a5a", "5a3a6e"),
        "quick": [
            ("&#128706;", "Visa", "Most passports need none for a holiday; check the list", "visa",
             "Most visitors can enter Malaysia for a short holiday without a visa"),
            ("&#128241;", "Arrival card", "File the free MDAC online within 3 days before you land", "visa",
             "within 3 days before you arrive"),
            ("&#128268;", "Plugs", "Type G, the UK-style three-pin plug", "packing-list",
             "Type G plugs"),
            ("&#128332;", "Mosques", "Cover shoulders and knees; shoes off at the door", "laws",
             "Covered shoulders and knees required for temples and mosques"),
        ],
        "cities": None,
        "packing": "packing-list",
        "h2_plain": True,
    },
    # the Maldives guide (10 Dec 2026, D83, owner: "do the Maldives"; the guide from India rewritten as a global guide with
    # a "Travelling from India" section): overwater villas on a lagoon at dusk; a wave tile
    "maldives-travel-packing-guide": {
        "code": "mv", "name": "Maldives", "region": "Asia",
        "places": "Malé · North and South Malé Atolls · Baa Atoll · Local islands",
        "scene": "maldives-lagoon", "tile": MV_TILE,
        "c1": "0e7f86", "c1dark": "0a575c", "c2": "e2725b", "c3": "f2c14e", "tint": "eef8f5",
        "hero": ("15304f", "1d3f6e", "3a5f8e"),
        "quick": [
            ("&#128706;", "Visa", "Given on arrival to tourists; no pre-approval", "visa",
             "do not need pre-approval or an application before they travel"),
            ("&#128241;", "Declaration", "Free IMUGA form within 96 hours before you land", "visa",
             "within 96 hours before arrival"),
            ("&#128216;", "Passport", "At least 1 month valid, machine-readable", "visa",
             "valid for at least 1 month"),
            ("&#128087;", "Local islands", "Cover shoulders and knees; bikinis on bikini beaches", "packing-list",
             "bikinis are only allowed at designated"),
        ],
        "cities": None,
        "packing": "packing-list",
        "h2_plain": True,
    },
    # the Singapore guide (10 Dec 2026, D83, owner: "do Singapore"; the guide from India rewritten as a global guide with
    # a "Travelling from India" section): Marina Bay at dusk; an orchid tile
    "singapore-travel-packing-guide": {
        "code": "sg", "name": "Singapore", "region": "Asia",
        "places": "Marina Bay · Chinatown · Little India · Kampong Glam · Sentosa",
        "scene": "sg-marina", "tile": SG_TILE,
        "c1": "8a3a9a", "c1dark": "5e2468", "c2": "d8352a", "c3": "3f8a6a", "tint": "f8eff6",
        "hero": ("141a3e", "1b2452", "3a3474"),
        "quick": [
            ("&#128706;", "Visa", "Most passports need none; 34 countries on ICA's list do", "visa",
             "most visitors need no visa for a short trip"),
            ("&#128241;", "Arrival card", "Free SG Arrival Card within 3 days before you land", "visa",
             "within 3 days before you arrive"),
            ("&#128683;", "Banned", "No chewing gum, vapes or e-cigarettes in your bag", "laws",
             "chewing gum is on ica"),
            ("&#128268;", "Plugs", "Type G, the UK-style three-pin plug", "packing-list",
             "type g plugs"),
        ],
        "cities": None,
        "packing": "packing-list",
        "h2_plain": True,
    },
    "dubai-travel-packing-guide": {
        "code": "ae", "name": "Dubai", "region": "Middle East",
        "places": "Downtown · Deira · Al Fahidi · Dubai Marina · the desert",
        "scene": "dubai-creek", "tile": AE_TILE,
        "c1": "1f6f78", "c1dark": "134a52", "c2": "c9963a", "c3": "b0743a", "tint": "f6efe2",
        "hero": ("1f2a5a", "2a2f66", "5a3a6e"),
        "quick": [
            ("&#128706;", "Visa", "About 90 passports need no visa in advance; others arrange one first", "visa",
             "about 90 countries"),
            ("&#128216;", "Passport", "Valid for at least 6 months from the day you enter", "visa",
             "valid for at least 6 months"),
            ("&#128138;", "Medicines", "Controlled medicines need approval; carry prescriptions", "packing-list",
             "controlled medicines (class a and b) cannot be freely brought in"),
            ("&#128268;", "Plugs", "Type G, the UK-style three-pin plug", "packing-list",
             "type g plugs"),
        ],
        "cities": None,
        "packing": "packing-list",
        "h2_plain": True,
        "hero_pad": 200,
    },
    "sri-lanka-travel-packing-guide": {
        "code": "lk", "name": "Sri Lanka", "region": "Asia",
        "places": "Colombo · Kandy · Sigiriya · Ella · Galle · the south coast",
        "scene": "lk-sigiriya", "tile": LK_TILE,
        "c1": "8d2a3a", "c1dark": "5e1a28", "c2": "e08a1e", "c3": "2f6a4a", "tint": "f7eedd",
        "hero": ("1d3a5a", "3a4a7a", "c8705a"),
        "quick": [
            ("&#128706;", "ETA", "Every visitor needs one before arriving; free for 40 countries", "visa",
             "nationals of 40 countries get a 30-day tourist eta free of charge"),
            ("&#128216;", "Passport", "Valid for at least 6 months from the date of arrival", "visa",
             "valid for not less than 6 months from the date of arrival"),
            ("&#128725;", "Temples", "Cover shoulders and knees; shoes and hats off", "packing-list",
             "shoulders covered"),
            ("&#9728;&#65039;", "Best time", "Dec to Mar for the west and south; May to Sep for the east", "weather",
             "december to march is best for the west and south coasts"),
        ],
        "cities": None,
        "packing": "packing-list",
        "h2_plain": True,
        "hero_pad": 200,
    },
    "baku-travel-packing-guide": {
        "code": "az", "name": "Azerbaijan", "region": "Caucasus",
        "places": "Old City · Flame Towers · the Boulevard · Gobustan · Shahdag",
        "scene": "baku-flames", "tile": AZ_TILE,
        "c1": "9a2430", "c1dark": "641820", "c2": "d8822a", "c3": "1f3a6a", "tint": "f4e8d2",
        "hero": ("22284f", "3a3560", "c8705a"),
        "quick": [
            ("&#128706;", "e-Visa", "Most visitors apply online; one stay of up to 30 days", "visa",
             "allows a stay of up to 30 days"),
            ("&#128216;", "Passport", "Valid 3 months beyond the e-visa's expiry", "visa",
             "valid for at least three months beyond the expiry date of the e-visa"),
            ("&#128204;", "Register", "Staying over 15 days? Register your place of stay", "visa",
             "must register their place of stay"),
            ("&#128268;", "Plugs", "Type C and Type F sockets, 220 V", "what-to-pack",
             "azerbaijan uses type c and type f sockets"),
        ],
        "cities": None,
        "packing": "what-to-pack",
        "h2_plain": True,
        "hero_pad": 200,
    },
    # the South Korea guide (10 Dec 2026, B141, owner: "do South Korea"; already a global guide): Seoul at dusk, a palace
    # gate between palace walls; a window-lattice tile
    "south-korea-travel-packing-guide": {
        "code": "kr", "name": "South Korea", "region": "Asia",
        "places": "Seoul · Busan · Jeju · Gyeongju · the DMZ",
        "scene": "kr-palace", "tile": KR_TILE,
        "c1": "2a4ea0", "c1dark": "1c3670", "c2": "c8302c", "c3": "2f7a5e", "tint": "f6f0e2",
        "hero": ("1c2650", "23305e", "4a4a86"),
        "quick": [
            ("&#128706;", "Entry", "K-ETA before you fly, or the free e-Arrival Card", "visa-entry-requirements-by",
             "exempt from the k-eta until 31 december 2027"),
            ("&#9728;&#65039;", "Best time", "Spring and autumn; cherry blossoms in early April", "best-time-to-visit",
             "are the best seasons"),
            ("&#128179;", "Money", "Cards almost everywhere; some won for markets", "money",
             "cards are accepted almost everywhere"),
            ("&#128268;", "Plugs", "220 V, two round pins (the European plug)", "the-complete-south-korea",
             "sockets take plugs with two round pins"),
        ],
        "cities": "city-specific-tips",
        "packing": "the-complete-south-korea",
        "h2_plain": True,
        "hero_pad": 200,
    },
    "australia-travel-packing-guide": {
        "code": "au", "name": "Australia", "region": "Oceania",
        "places": "Sydney · Melbourne · the Great Barrier Reef · Uluru · Perth · Tasmania",
        "scene": "au-harbour", "tile": AU_TILE,
        "c1": "b9542c", "c1dark": "7a3418", "c2": "1f6fa8", "c3": "4f7d55", "tint": "f5e8d2",
        "hero": ("1b2448", "2c3560", "c0704a"),
        "quick": [
            ("&#128706;", "Entry", "ETA, eVisitor or visa before you fly", "visa-entry-requirements",
             "everyone except new zealanders needs permission to travel"),
            ("&#9728;&#65039;", "Best time", "Spring and autumn; the seasons are reversed", "best-time-to-visit",
             "seasons are reversed"),
            ("&#128179;", "Money", "Contactless almost everywhere; tipping not expected", "money",
             "contactless card and phone payments are accepted almost everywhere"),
            ("&#128268;", "Plugs", "Type I: two flat pins in a V", "the-complete-australia-packing",
             "two flat pins set in a v"),
        ],
        "cities": "city-specific-tips",
        "packing": "the-complete-australia-packing",
        "h2_plain": True,
        "hero_pad": 200,
    },
    "new-zealand-travel-packing-guide": {
        "code": "nz", "name": "New Zealand", "region": "Oceania",
        "places": "Auckland · Rotorua · Wellington · Queenstown · Milford Sound",
        "scene": "nz-fiord", "tile": NZ_TILE,
        "c1": "2f6a4e", "c1dark": "1e4a36", "c2": "2f7a9a", "c3": "b8402e", "tint": "eef3ea",
        "hero": ("1e2a52", "2c3660", "c0786a"),
        "quick": [
            ("&#128706;", "Entry", "NZeTA or visa before you fly, then the free NZTD", "visa-entry-requirements",
             "everyone arriving must complete the new zealand traveller declaration"),
            ("&#9728;&#65039;", "Best time", "October to April; the seasons are reversed", "best-time-to-visit",
             "seasons are opposite to the northern hemisphere"),
            ("&#128179;", "Money", "Contactless almost everywhere; a little cash for the country", "money",
             "contactless card and phone payments are accepted almost everywhere"),
            ("&#128268;", "Plugs", "Type I, the same as Australia", "what-to-pack-by",
             "same as australia"),
        ],
        "cities": "must-visit-cities-regions",
        "packing": "what-to-pack-by",
        "hero_pad": 200,
    },
    "usa-travel-packing-guide": {
        "code": "us", "name": "USA", "region": "North America",
        "places": "New York · Washington DC · Miami · Las Vegas · Grand Canyon · Los Angeles · San Francisco",
        "scene": "us-nyc", "tile": US_TILE,
        "c1": "2c4a86", "c1dark": "1c3060", "c2": "c0392f", "c3": "c8743a", "tint": "f6f3ec",
        "hero": ("2a2350", "3a2e5e", "c0705a"),
        "quick": [
            ("&#128706;", "Entry", "ESTA or a visitor visa before you fly", "visa-entry-requirements",
             "an approved esta or a visitor visa before you fly"),
            ("&#9728;&#65039;", "Best time", "Spring and autumn for most regions", "best-time-to-visit",
             "the usa spans multiple climate zones"),
            ("&#128179;", "Money", "Cards almost everywhere; tax and tips on top", "money",
             "cards are accepted almost everywhere"),
            ("&#128268;", "Plugs", "Type A and B, 120V", "complete-packing-essentials",
             "type a (two flat prongs)"),
        ],
        "cities": "popular-destinations-city-regional",
        "packing": "what-to-pack-by",
        "hero_pad": 200,
    },
    "canada-travel-packing-guide": {
        "code": "ca", "name": "Canada", "region": "North America",
        "places": "Toronto · Niagara Falls · Montreal · Quebec City · Vancouver · Banff · Lake Louise",
        "scene": "ca-lake", "tile": CA_TILE,
        "c1": "b8282a", "c1dark": "7e1a1c", "c2": "2f7a8a", "c3": "2a5a44", "tint": "f7f2ea",
        "hero": ("1f2a50", "2c3460", "c07a6a"),
        "quick": [
            ("&#128706;", "Entry", "eTA or a visitor visa before you fly", "visa-entry-requirements-by",
             "an eta or a visitor visa before you fly"),
            ("&#10052;&#65039;", "Winter", "Deep cold Dec to Mar; mild on the Pacific coast", "canada-weather-season-by",
             "mild and wet in winter"),
            ("&#128179;", "Money", "Cards almost everywhere; tax and tips on top", "money",
             "cards are accepted almost everywhere"),
            ("&#128268;", "Plugs", "Type A and B, the same as the USA", "complete-canada-packing-list",
             "same as usa"),
        ],
        "cities": "top-canadian-cities-experiences",
        "packing": "complete-canada-packing-list",
        "h2_plain": True,
        "hero_pad": 200,
    },
    "china-travel-packing-guide": {
        "code": "cn", "name": "China", "region": "Asia",
        "places": "Beijing · Shanghai · Xi'an · Chengdu · Guilin · Hong Kong",
        "scene": "cn-wall", "tile": CN_TILE,
        "c1": "c8282a", "c1dark": "8a1a1c", "c2": "d8a83a", "c3": "2a4a8a", "tint": "f8f3ea",
        "hero": ("2a2648", "3a3058", "c07a6a"),
        "quick": [
            ("&#128706;", "Entry", "Visa-free 30 days for 50 passports; check yours", "visa-requirements",
             "ordinary passport holders of 50 countries"),
            ("&#10052;&#65039;", "Seasons", "Hard winters in the north, humid summers", "best-time",
             "beijing have hard, dry winters"),
            ("&#128241;", "Money", "Phones pay: set up Alipay or WeChat Pay", "money",
             "most people pay by scanning a qr code"),
            ("&#128644;", "Trains", "Book on 12306 with your passport", "transportation",
             "sell tickets in english with a foreign passport"),
        ],
        "cities": "city-guides",
        "packing": "seasonal-packing",
        "hero_pad": 200,
    },
    "costa-rica-packing-list": {
        "code": "cr", "name": "Costa Rica", "region": "Central America",
        "places": "San José · Arenal · Monteverde · Manuel Antonio · Guanacaste · Caribbean coast",
        "scene": "cr-arenal", "tile": CR_TILE,
        "c1": "c8302c", "c1dark": "8a1e1a", "c2": "f2c43a", "c3": "2f7a44", "tint": "f4f1e6",
        "hero": ("20304e", "2c3e56", "b07a5a"),
        "quick": [
            ("&#128706;", "Entry", "Four passport groups: up to 180 days visa-free for group 1", "entry-requirements-for-us",
             "up to 180 days; the officer at the border sets your days"),
            ("&#127782;&#65039;", "Seasons", "Dry December to April, green May to November", "best-time-to-visit",
             "dry season (december to april) and a green season (may to november)"),
            ("&#127915;", "Parks", "Book timed park tickets online, no refunds", "entry-requirements-for-us",
             "sell timed tickets online through the national parks service"),
            ("&#128181;", "Money", "US dollars and major cards widely accepted", "costa-rica-budget-breakdown",
             "us dollars and major cards are widely accepted"),
        ],
        "cities": "regional-packing-guide",
        "packing": "essential-costa-rica-clothing",
        "hero_pad": 200,
    },
    "nepal-travel-packing-guide": {
        "code": "np", "name": "Nepal", "region": "Asia",
        "places": "Kathmandu · Pokhara · Chitwan · Lumbini · Everest · Annapurna",
        "scene": "np-stupa", "tile": NP_TILE,
        "c1": "b02a32", "c1dark": "741a20", "c2": "2f6fd0", "c3": "2f6a3a", "tint": "f3e6d6",
        "hero": ("1f2a52", "2a3a6a", "c8805a"),
        "quick": [
            ("&#128706;", "Visa", "On arrival for most; 15, 30 or 90 days, multiple entry", "visa",
             "15, 30 or 90 days, all multiple entry"),
            ("&#127470;&#127475;", "From India", "No visa; carry a passport or voter card", "from-india",
             "indian nationals do not need a visa"),
            ("&#127956;&#65039;", "Trekking", "A licensed guide and TIMS card on most routes", "trekking",
             "must be accompanied by a licensed trekking guide"),
            ("&#9728;&#65039;", "Best time", "Spring and autumn; clearest skies in Oct and Nov", "weather",
             "spring and autumn are the best seasons for trekking"),
        ],
        "cities": None,
        "packing": "packing-list",
        "h2_plain": True,
        "hero_pad": 200,
    },
}


def css(c):
    tile = "url(\"data:image/svg+xml;utf8,%s\")" % c.get("tile", AZULEJO).replace("C1C}", c["c1"]).replace("C2C}", c["c2"])
    hero = c.get("hero", (c["c1dark"], c["c1"], "3f6fb8"))
    k = ".ps-c-" + c["code"]
    return ('<style id="ps-country-css">'
            # hero in the country's colours, the drawn scene a little larger on phones
            + k + ' .hero-blog.has-scene{position:relative;overflow:hidden;background:linear-gradient(180deg,#%s 0%%,#%s 55%%,#%s 100%%)!important}' % hero
            + '@media (max-width:600px){' + k + ' .ps-scene>svg:last-child{left:50%;width:190%;transform:translateX(-50%)}}'
            # a long title (four lines on a phone) needs more room above the drawing ("hero_pad", phones only)
            + ('@media (max-width:600px){body%s .hero-blog.has-scene{padding-bottom:%dpx!important}}' % (k, c["hero_pad"]) if c.get("hero_pad") else '')
            # a page whose headings open with an emoji and carry an underline ("h2_plain"): the tile mark stands in for the
            # emoji (kept in the markup, hidden) and the heading drops its old underline
            + ('body%s .content>h2{border-bottom:0!important;display:block!important;padding-bottom:0!important}.ps-h2e{display:none}' % k if c.get("h2_plain") else '')
            # an older page template ("old_hero"): a later rule turns the top menu's links dark over the dark hero, and its
            # tag pill stretches across a phone; white links until the menu turns light on scroll, the pill its own width
            + ('@media (min-width:769px){body%s .nav:not(.scrolled) .nav-links a:not(.nav-cta-btn){color:rgba(255,255,255,.85)}}'
               'body%s .blog-meta .blog-tag{align-self:center}' % (k, k) if c.get("old_hero") else '')
            # the text column as wide as the Japan guides (900px, 2rem sides)
            + '@media (min-width:901px){' + k + ' .content{max-width:900px!important;padding-left:2rem!important;padding-right:2rem!important}}'
            # on wide screens the white panel lines up with the /japan hub's cards (852px, 1272px from 1500px)
            # the partner boxes span the panel, photo beside text (wide_boxes, shared with the Japan pages; owner, 9 Dec 2026)
            + '@media (min-width:1024px){:root{--gw:852px}' + k + ' .content{max-width:852px!important}.ps-cband .ps-cband-in{max-width:852px}'
            + k + ' .content [data-ps-placement],' + k + ' .content .ps-kd{max-width:none!important}'
            # a car box or related guides after the panel (the itineraries) as wide as the panel
            + k + '>#rent-a-car,' + k + '>.related-posts{max-width:852px!important;box-sizing:border-box}'
            # the Travel Essentials strip after the panel (an inline-styled div) centred at the panel width, not edge to edge
            + k + '>div[style*="#E8FFF9"]{max-width:var(--gw);box-sizing:border-box;margin-left:auto!important;margin-right:auto!important}'
            # the tours widget stays compact (760px, centred) as on the Japan pages (w169; owner, 9 Dec 2026: "more compact")
            + k + ' .content .ps-gyg[data-ps-placement],' + k + ' .content .ps-gyg-picks[data-ps-placement]{max-width:760px!important;margin-left:auto!important;margin-right:auto!important}'
            # the footer on its own solid paper, so the backdrop's skirting and flowers do not show through it (owner, 9 Dec 2026)
            + k + ' footer.footer{position:relative;background:#faf8f4!important}}'
            + '@media (min-width:1500px){:root{--gw:1272px}' + k + '>#rent-a-car,' + k + '>.related-posts{max-width:1272px!important}' + k + ' .content{max-width:1272px!important}.ps-cband .ps-cband-in{max-width:1272px}'
            # long lines are hard to read: text stays at a reading width, boxes and cards use the panel
            + k + ' .content>p,' + k + ' .content>ul,' + k + ' .content>ol,' + k + ' .content>h3,' + k + ' .content>h4,.ps-city>p,.ps-city>ul{max-width:860px}}'
            # the band
            + '.ps-cband{background:#fff;border-bottom:1px solid #e6ebf3}'
            '.ps-cband-strip{height:22px;background-image:' + tile + ';background-size:22px 22px}'
            '.ps-cband-in{max-width:900px;margin:0 auto;padding:18px 2rem 20px}'
            '.ps-cband-bc{font-size:.8rem;color:#6b7280;margin:0 0 6px}.ps-cband-bc a{color:#6b7280;text-decoration:none}'
            '.ps-cband-bc a:hover{text-decoration:underline}.ps-cband-bc span{margin:0 6px;color:#b0b6c3}'
            '.ps-cband-name{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin:0 0 14px}'
            '.ps-cband-name b{font-size:1.9rem;line-height:1.1;letter-spacing:-.02em;color:#%s}' % c["c1"]
            + '.ps-cband-name em{font-style:normal;font-size:.95rem;color:#4b5563}'
            '.ps-cfacts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}'
            '.ps-cfact{display:block;min-width:0;background:#%s;border-radius:12px;padding:10px 12px 11px;text-decoration:none;color:#1f2937;border:1px solid transparent;transition:border-color .15s}' % c["tint"]
            + '.ps-cfact:hover,.ps-cfact:focus-visible{border-color:#%s}' % c["c1"]
            + '.ps-cfact i{font-style:normal;font-size:1.05rem;display:block;margin-bottom:2px}'
            '.ps-cfact small{display:block;font-size:.7rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:#%s}' % c["c1"]
            + '.ps-cfact span{display:block;font-size:.86rem;line-height:1.35;margin-top:2px}'
            '@media (max-width:760px){.ps-cfacts{grid-template-columns:repeat(2,minmax(0,1fr))}.ps-cband-in{padding:16px 1rem 18px}.ps-cband-name b{font-size:1.6rem}}'
            # headings, bullets
            + k + ' .content>h2{border-left:0!important;padding-left:44px!important;position:relative;color:#0f0f23}'
            + k + ' .content>h2::before{content:"";position:absolute;left:0;top:50%;width:32px;height:32px;margin-top:-16px;border-radius:6px;background-image:' + tile + ';background-size:32px 32px;box-shadow:0 0 0 1px #d5deef}'
            + k + ' .content>ul>li::marker,' + k + ' .ps-city ul>li::marker{color:#%s}' % c["c1"]
            # phones (owner, 9 Dec 2026: two-line headings "looking odd"): tighter lines, balanced breaks (no lone last
            # word), the tile mark beside the first line instead of between the two
            + '@media (max-width:600px){' + k + ' .content>h2{font-size:1.4rem!important;line-height:1.22!important;letter-spacing:-.01em;text-wrap:balance;padding-left:40px!important}'
            + k + ' .content>h2::before{top:.05em;margin-top:0;width:28px;height:28px;background-size:28px 28px}}'
            + k + ' .content>h3{color:#%s}' % c["c1dark"]
            # season cards
            + k + ' .weather-card{background:#fff!important;border:1px solid #e6ebf3!important;border-top:5px solid #5aa469!important;border-radius:14px!important;box-shadow:0 2px 10px rgba(15,15,35,.05)}'
            + k + ' .weather-card h4{color:#3f8a50!important}'
            + k + ' .weather-card:nth-child(2){border-top-color:#%s!important}' % c["c2"] + k + ' .weather-card:nth-child(2) h4{color:#9a7400!important}'
            + k + ' .weather-card:nth-child(3){border-top-color:#%s!important}' % c["c3"] + k + ' .weather-card:nth-child(3) h4{color:#a9442f!important}'
            + k + ' .weather-card:nth-child(4){border-top-color:#%s!important}' % c["c1"] + k + ' .weather-card:nth-child(4) h4{color:#%s!important}' % c["c1"]
            # city cards
            + '.ps-city{background:#fff;border:1px solid #e6ebf3;border-top:5px solid #%s;border-radius:14px;padding:6px 20px 8px;margin:18px 0;box-shadow:0 2px 10px rgba(15,15,35,.05)}' % c["c1"]
            + '.ps-city>h3{display:flex;align-items:center;gap:8px;color:#%s!important}' % c["c1dark"]
            + '.ps-city>h3::before{content:"";width:12px;height:12px;border-radius:50%%;background:#%s;box-shadow:0 0 0 3px #%s}' % (c["c3"], c["tint"])
            + '.ps-city:nth-of-type(2n){border-top-color:#%s}.ps-city:nth-of-type(3n){border-top-color:#%s}' % (c["c3"], c["c2"])
            + '@media (max-width:600px){.ps-city{padding:4px 14px 6px}}'
            # the city and seasonal-packing cards are <details>: open everywhere, the heading as their summary; on
            # phones all but the first start closed (ACC_JS) and the heading row gets a + / - to tap
            + '.ps-acc>details>summary{list-style:none;display:block}.ps-acc>details>summary::-webkit-details-marker{display:none}'
            '.ps-acc>details>summary>h3{margin:.9rem 0 .6rem}'
            '.ps-pack{background:#fff;border:1px solid #e6ebf3;border-top:5px solid #5aa469;border-radius:14px;padding:6px 20px 8px;margin:0;box-shadow:0 2px 10px rgba(15,15,35,.05)}'
            '.ps-pack>summary>h3{color:#3f8a50!important}'
            '.ps-pack:nth-of-type(2){border-top-color:#%s}.ps-pack:nth-of-type(2)>summary>h3{color:#9a7400!important}' % c["c2"]
            + '.ps-pack:nth-of-type(3){border-top-color:#%s}.ps-pack:nth-of-type(3)>summary>h3{color:#a9442f!important}' % c["c3"]
            + '.ps-pack:nth-of-type(4){border-top-color:#%s}.ps-pack:nth-of-type(4)>summary>h3{color:#%s!important}' % (c["c1"], c["c1"])
            + '.ps-acc-pack{display:grid;gap:14px;margin:18px 0}'
            '@media (min-width:761px){.ps-acc-pack{grid-template-columns:repeat(2,minmax(0,1fr));align-items:start}}'
            '@media (min-width:601px){.ps-acc>details>summary{pointer-events:none}}'
            '.ps-swipe{display:none}'
            '@media (max-width:600px){'
            '.ps-acc>details>summary{position:relative;padding-right:40px;cursor:pointer;-webkit-tap-highlight-color:transparent}'
            '.ps-acc>details>summary::after{content:"+";position:absolute;right:0;top:50%%;width:30px;height:30px;margin-top:-15px;border-radius:50%%;background:#%s;color:#%s;font:700 20px/30px DM Sans,sans-serif;text-align:center}' % (c["tint"], c["c1"])
            + '.ps-acc>details[open]>summary::after{content:"\\2212"}'
            '.ps-acc>details:not([open]){padding-bottom:2px}'
            '.ps-acc-city>.ps-city{margin:12px 0}.ps-pack{padding:4px 14px 6px}'
            # the season cards: a sideways row with the next card peeking, instead of four full-height cards
            + k + ' .weather-grid{display:flex!important;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px!important;margin:.5rem -1rem 1.5rem!important;padding:4px 1rem 14px;scrollbar-width:none;-webkit-overflow-scrolling:touch}'
            + k + ' .weather-grid::-webkit-scrollbar{display:none}'
            + k + ' .weather-card{flex:0 0 84%%;scroll-snap-align:center;min-width:0}'
            '.ps-swipe{display:block;margin:12px 0 0;font-size:.82rem;font-weight:700;color:#%s;text-align:right}}' % c["c1"]
            # wide screens: the pattern behind a white paper panel
            + '@media (min-width:1024px){' + k + '{background-color:#%s;background-image:linear-gradient(rgba(255,255,255,.95),rgba(255,255,255,.95)),' % c["tint"] + tile + ';background-size:auto,72px 72px;background-attachment:fixed}'
            + k + ' .content{background:#fff;border-radius:18px;box-shadow:0 4px 28px rgba(15,15,35,.08);margin-top:28px!important;margin-bottom:28px!important;padding:3rem 2rem!important}'
            + k + ' .ps-cband{background:#fff}}'
            + wide_boxes.CSS.replace('\n', '')
            + '</style>\n')


def band(slug, c, page):
    plain = " ".join(re.sub(r"<[^>]+>", "", page).split()).lower()
    for icon, label, text, anchor, fact in c["quick"]:
        if fact.lower() not in plain:
            sys.exit("w172: %s no longer says %r (quick fact %s); nothing written" % (slug, fact, label))
        if 'id="%s"' % anchor not in page:
            sys.exit("w172: %s has no #%s; nothing written" % (slug, anchor))
    chips = "".join('<a class="ps-cfact" href="#%s"><i aria-hidden="true">%s</i><small>%s</small><span>%s</span></a>'
                    % (anchor, icon, label, text) for icon, label, text, anchor, fact in c["quick"])
    return ('<!-- ps-country:band -->'
            '<div class="ps-cband"><div class="ps-cband-strip" aria-hidden="true"></div><div class="ps-cband-in">'
            '<p class="ps-cband-bc"><a href="/blog">Blog</a><span>&rsaquo;</span>%s<span>&rsaquo;</span>%s</p>'
            '<p class="ps-cband-name"><b>%s</b><em>%s</em></p>'
            '<nav class="ps-cfacts" aria-label="%s at a glance">%s</nav>'
            '</div></div><!-- /ps-country:band -->\n' % (c["region"], c["name"], c["name"], c["places"], c["name"], chips))


ACC_JS = ('<script>(function(){var g=document.currentScript.previousElementSibling;'
          'if(!window.matchMedia||!matchMedia("(max-width:600px)").matches)return;'
          'var d=g.querySelectorAll("details");for(var i=1;i<d.length;i++)d[i].open=false})()</script>')


def unwrap(s):
    """Remove the cards, groups and swipe hints an earlier run added."""
    s = re.sub(r'<!-- ps-country:acc -->.*?<!-- /ps-country:acc-open -->\n?', "", s, flags=re.S)
    s = re.sub(r'<!-- ps-country:acc-close -->.*?<!-- /ps-country:acc -->\n?', "", s, flags=re.S)
    s = re.sub(r'<!-- ps-country:swipe -->.*?<!-- /ps-country:swipe -->', "", s, flags=re.S)
    s = re.sub(r'<!-- ps-country:(?:city|pack) -->(?:<div class="ps-city">|<details class="ps-(?:city|pack)" open><summary>)?', "", s)
    s = s.replace('</summary><!-- ps-country:sum -->', "")
    return re.sub(r'(?:</div>|</details>)?<!-- /ps-country:(?:city|pack) -->', "", s)


def cards(s, sec_id, kind):
    """Wrap each h3 section under the h2 #sec_id (up to the next h2 or the first partner block) in a card: a <details>
    that is open everywhere; on phones a script right after the group closes all but the first (so the page is not
    40 screens long), and without the script every card stays open."""
    m = re.search(r'<h2 id="%s">.*?</h2>' % sec_id, s)
    if not m:
        sys.exit("w172: no #%s heading; nothing written" % sec_id)
    start = m.end()
    # walk the section: the cards are the top-level h3s (an h3 inside a partner box stays in its box); they end at
    # the first top-level partner block (<div class="ps-...">) or the next h2
    depth, cuts, end = 0, [], None
    for t in re.finditer(r'<div\b[^>]*>|</div>|<h3>|<h2[ >]', s[start:]):
        g = t.group(0)
        if g.startswith("<div"):
            if depth == 0 and 'class="ps-' in g:
                end = start + t.start()
                break
            depth += 1
        elif g == "</div>":
            depth -= 1
        elif g == "<h3>":
            if depth == 0:
                cuts.append(t.start())
        else:
            end = start + t.start()
            break
    if end is None:
        sys.exit("w172: no end to #%s; nothing written" % sec_id)
    part = s[start:end]
    head = part[:cuts[0]] if cuts else part
    secs = [part[a:b].rstrip() for a, b in zip(cuts, cuts[1:] + [len(part)])]
    if len(secs) < 2:
        sys.exit("w172: fewer than two sections under #%s; nothing written" % sec_id)
    out = []
    for x in secs:
        h = x.index("</h3>") + len("</h3>")
        out.append('<!-- ps-country:%s --><details class="ps-%s" open><summary>%s</summary><!-- ps-country:sum -->%s'
                   '</details><!-- /ps-country:%s -->\n' % (kind, kind, x[:h], x[h:], kind))
    grp = ('<!-- ps-country:acc --><div class="ps-acc ps-acc-%s"><!-- /ps-country:acc-open -->\n' % kind
           + "".join(out)
           + '<!-- ps-country:acc-close --></div>' + ACC_JS + '<!-- /ps-country:acc -->\n')
    return s[:start] + head + grp + "\n" + s[end:], len(secs)


def swipe_hint(s):
    """A 'swipe' line over the season cards, shown on phones only (they become a sideways row there)."""
    i = s.find('<div class="weather-grid">')
    if i < 0:
        return s
    return s[:i] + '<!-- ps-country:swipe --><p class="ps-swipe" aria-hidden="true">Swipe for all four seasons &rarr;</p><!-- /ps-country:swipe -->' + s[i:]


def close_of(s, i):
    """Index of the </div> that closes the <div> opening at i."""
    depth, j = 0, i
    for m in re.finditer(r'<div\b|</div>', s[i:]):
        depth += 1 if m.group(0) == "<div" else -1
        if depth == 0:
            return i + m.start()
    sys.exit("w172: unbalanced hero; nothing written")


changed = {}
for slug, c in COUNTRIES.items():
    path = os.path.join(BLOG, slug + ".html")
    if not os.path.exists(path):
        sys.exit("w172: %s missing; nothing written" % path)
    s = orig = open(path, encoding="utf-8").read()
    # remove what an earlier run added
    s = re.sub(r'<!-- ps-country:scene -->.*?<!-- /ps-country:scene -->', "", s, flags=re.S)
    s = re.sub(r'<!-- ps-country:band -->.*?<!-- /ps-country:band -->\n?', "", s, flags=re.S)
    # keep the old block's place (a placeholder) so a re-run does not move it past later scripts' head styles (w174)
    s = re.sub(r'<style id="ps-country-css">.*?</style>\n?', "\x00PS-COUNTRY-CSS\x00", s, count=1, flags=re.S)
    s = re.sub(r'<style id="ps-country-css">.*?</style>\n?', "", s, flags=re.S)
    s = re.sub(r'<!-- ps-country:bg -->.*?<!-- /ps-country:bg -->\n?', "", s, flags=re.S)
    # hero: drop the stock photo, add the drawn scene
    m = re.search(r'<div class="hero-blog[^"]*"[^>]*>', s)
    if not m:
        sys.exit("w172: no hero in %s; nothing written" % slug)
    s = s[:m.start()] + '<div class="hero-blog has-scene">' + s[m.end():]
    h_end = close_of(s, s.index('<div class="hero-blog has-scene">'))
    sc = '<!-- ps-country:scene -->' + hero_scene.scene(c["scene"]) + '<!-- /ps-country:scene -->'
    s = s[:h_end] + sc + s[h_end:]
    hero_close = h_end + len(sc) + len("</div>")
    bnd = band(slug, c, s)
    ph = country_backdrops.phone(c["code"])
    if ph:
        # below 1024px the backdrop's drawings move into the page: a garland or branch in the band, dividers in CSS
        strip = '<div class="ps-cband-strip" aria-hidden="true"></div>'
        bnd = bnd.replace(strip, strip + ph[1].replace("<svg ", '<svg aria-hidden="true" ', 1), 1)
    s = s[:hero_close] + "\n" + bnd + s[hero_close:].lstrip("\n")
    # body class
    body = re.search(r'<body([^>]*)>', s)
    cls = "ps-country ps-c-" + c["code"]
    if cls not in body.group(0):
        if 'class="' in body.group(1):
            new = body.group(0).replace('class="', 'class="%s ' % cls, 1)
        else:
            new = '<body class="%s"%s>' % (cls, body.group(1))
        s = s[:body.start()] + new + s[body.end():]
    bd = country_backdrops.backdrop(c["code"])
    if bd:
        body = re.search(r'<body[^>]*>', s)
        s = s[:body.end()] + '\n<!-- ps-country:bg -->' + bd[1] + '<!-- /ps-country:bg -->' + s[body.end():]
    s = unwrap(s)
    s, n = cards(s, c["cities"], "city") if c["cities"] else (s, 0)
    if c.get("packing"):
        s, _ = cards(s, c["packing"], "pack")
    s = swipe_hint(s)
    if c.get("h2_plain"):
        s = re.sub(r'(<h2 id="[^"]+"[^>]*>)((?:&#x[0-9A-Fa-f]+;)+)\s*', r'\1<span class="ps-h2e" aria-hidden="true">\2</span>', s)
    s, _ = tile_icons.swap(s)
    assert s.count("</head>") == 1
    block = css(c).replace("</style>", (bd[0] if bd else "") + (ph[0] if ph else "") + "</style>")
    if "\x00PS-COUNTRY-CSS\x00" in s:
        s = s.replace("\x00PS-COUNTRY-CSS\x00", block, 1)
    else:
        s = s.replace("</head>", block + "</head>")
    if s != orig:
        changed[path] = (s, n)

for path, (s, n) in changed.items():
    open(path, "w", encoding="utf-8").write(s)
print("w172: %d page(s) changed%s" % (len(changed), "".join(" (%s: %d city cards)" % (os.path.basename(p), v[1]) for p, v in changed.items())))
