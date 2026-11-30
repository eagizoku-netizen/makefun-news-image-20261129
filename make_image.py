#!/usr/bin/env python3
"""Draw the world news of Sunday 29 November 2026 as one 1024x1024 image.

Layout (top to bottom):
  * navy header panel: title, date, subtitle
  * hero band: Spain election lead story with a seat-count bar diagram
  * two wide cards, then three narrower cards: the other five stories
  * footer strip with the sources
All drawing is PIL geometry and text; no generated imagery.
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "news.png")

W, H = 1024, 1024

NAVY = (10, 30, 60)
NAVY_DARK = (7, 22, 46)
CARD = (255, 255, 255)
INK = (16, 24, 40)
MUTED = (84, 96, 116)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
GOLD_LIGHT = (232, 196, 90)
BLUE_PP = (31, 78, 150)
RED_PSOE = (178, 34, 34)
GREEN_VOX = (39, 110, 71)
GREY_OTHER = (150, 158, 170)
LIGHT_BLUE = (214, 230, 245)
LIGHT_GREEN = (216, 238, 226)
LIGHT_TEAL = (210, 235, 240)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 54)
F_DATE = font("DejaVuSans-Bold.ttf", 27)
F_SUB = font("DejaVuSans.ttf", 20)
F_TAG = font("DejaVuSans-Bold.ttf", 17)
F_HERO_HEAD = font("DejaVuSans-Bold.ttf", 34)
F_HERO_BODY = font("DejaVuSans.ttf", 21)
F_HEAD2 = font("DejaVuSans-Bold.ttf", 26)
F_HEAD3 = font("DejaVuSans-Bold.ttf", 22)
F_BODY2 = font("DejaVuSans.ttf", 18)
F_BODY3 = font("DejaVuSans.ttf", 17)
F_CALLOUT = font("DejaVuSans-Bold.ttf", 24)
F_CALLOUT_SM = font("DejaVuSans-Bold.ttf", 20)
F_FOOT = font("DejaVuSans.ttf", 15)
F_BAR_LBL = font("DejaVuSans-Bold.ttf", 16)
F_BAR_NOTE = font("DejaVuSans-Bold.ttf", 18)
F_LEGEND = font("DejaVuSans-Bold.ttf", 16)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def tag(draw, x, y, label, bg):
    w = int(draw.textlength(label, font=F_TAG)) + 22
    draw.rounded_rectangle([x, y, x + w, y + 30], radius=6, fill=bg)
    draw.text((x + 11, y + 5), label, font=F_TAG, fill=(255, 255, 255))
    return w


def card_top(draw, x, y, w, accent):
    draw.rounded_rectangle([x, y, x + w, y + 272], radius=12, fill=CARD)
    draw.rounded_rectangle([x, y, x + w, y + 10], radius=5, fill=accent)
    draw.rectangle([x + 6, y, x + w - 6, y + 10], fill=accent)


# ---------------------------------------------------------------- header
img = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, W, 118], fill=NAVY_DARK)
d.text((28, 14), "THE WORLD IN ONE DAY", font=F_TITLE, fill=(255, 255, 255))
d.text((28, 74), "SUNDAY  29  NOVEMBER  2026", font=F_DATE, fill=GOLD_LIGHT)
d.text((700, 78), "Six stories that defined the day", font=F_SUB, fill=(190, 205, 225))
d.rectangle([0, 118, W, 124], fill=GOLD)

# ---------------------------------------------------------------- hero: Spain
hx, hy, hw, hh = 16, 136, 992, 208
d.rounded_rectangle([hx, hy, hx + hw, hy + hh], radius=12, fill=CARD)
d.rounded_rectangle([hx, hy, hx + hw, hy + 10], radius=5, fill=RED)
d.rectangle([hx + 6, hy, hx + hw - 6, hy + 10], fill=RED)
tag(d, hx + 20, hy + 22, "SPAIN  ·  ELECTION", RED)
d.text((hx + 20, hy + 62), "SÁNCHEZ CONCEDES AS", font=F_HERO_HEAD, fill=INK)
d.text((hx + 20, hy + 100), "THE RIGHT WINS SPAIN", font=F_HERO_HEAD, fill=INK)
hero_body = wrap(d, "Snap election hands the People's Party the most "
                  "seats. PP and Vox hold a majority.",
                 F_HERO_BODY, 500)
draw_lines(d, hx + 20, hy + 148, hero_body, F_HERO_BODY, MUTED, 26)

# Seat bar diagram (right side of the hero).
bx, by = hx + 540, hy + 28
d.text((bx, by), "SEATS  ·  ~92% COUNTED  ·  350 TOTAL",
       font=F_BAR_LBL, fill=MUTED)
bar_x, bar_y, bar_w, bar_h = bx, by + 28, 420, 40
seats = [("PP", 134, BLUE_PP), ("PSOE", 115, RED_PSOE),
         ("VOX", 53, GREEN_VOX), ("OTHERS", 48, GREY_OTHER)]
cx = bar_x
for _label, n, color in seats:
    seg = int(round(bar_w * n / 350))
    d.rectangle([cx, bar_y, cx + seg, bar_y + bar_h], fill=color)
    cx += seg
d.rectangle([bar_x, bar_y, bar_x + bar_w, bar_y + bar_h], outline=INK, width=2)
# Majority threshold tick at 176 of 350.
mx = bar_x + int(round(bar_w * 176 / 350))
d.line([mx, bar_y - 4, mx, bar_y + bar_h + 4], fill=(255, 255, 255), width=3)
# Legend line.
lx, ly = bx, bar_y + bar_h + 12
for label, n, color in seats[:3]:
    d.rectangle([lx, ly + 2, lx + 14, ly + 16], fill=color)
    txt = f"{label} {n}"
    d.text((lx + 20, ly), txt, font=F_LEGEND, fill=INK)
    lx += int(d.textlength(txt, font=F_LEGEND)) + 44
d.text((bx, bar_y + bar_h + 44),
       "PP + VOX = 187  —  ABSOLUTE MAJORITY",
       font=F_BAR_NOTE, fill=RED)
d.text((bx, bar_y + bar_h + 68),
       "(176 SEATS NEEDED)",
       font=F_BAR_NOTE, fill=RED)

# ---------------------------------------------------------------- wide cards
def art_ship(ax, ay, aw, ah):
    d.rectangle([ax, ay + ah - 34, ax + aw, ay + ah - 22], fill=LIGHT_BLUE)
    d.polygon([(ax + 8, ay + ah - 34), (ax + aw - 8, ay + ah - 34),
               (ax + aw - 26, ay + ah - 8), (ax + 26, ay + ah - 8)],
              fill=NAVY)
    d.rectangle([ax + aw // 2 - 14, ay + 26, ax + aw // 2 + 14, ay + ah - 34],
                fill=RED)
    d.rectangle([ax + aw // 2 - 3, ay + 4, ax + aw // 2 + 3, ay + 26], fill=INK)
    cx, cy = ax + aw - 22, ay + 30
    for ang in range(0, 360, 30):
        r1, r2 = 26, 10
        x1 = cx + r1 * math.cos(math.radians(ang))
        y1 = cy + r1 * math.sin(math.radians(ang))
        x2 = cx + r2 * math.cos(math.radians(ang + 15))
        y2 = cy + r2 * math.sin(math.radians(ang + 15))
        d.polygon([(cx, cy), (x1, y1), (x2, y2)], fill=GOLD)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=RED)


def art_rain(ax, ay, aw, ah):
    d.rectangle([ax, ay, ax + aw, ay + ah], fill=LIGHT_BLUE)
    d.ellipse([ax + 14, ay + 8, ax + 66, ay + 34], fill=(120, 140, 165))
    d.ellipse([ax + 52, ay + 2, ax + 104, ay + 28], fill=(140, 158, 180))
    for i in range(5):
        x0 = ax + 12 + i * 20
        d.line([x0, ay + 44, x0 - 8, ay + 62], fill=BLUE_PP, width=4)
    d.rectangle([ax, ay + ah - 16, ax + aw, ay + ah], fill=BLUE_PP)
    d.polygon([(ax + 8, ay + ah - 16), (ax + 40, ay + ah - 16),
               (ax + 24, ay + ah - 2), (ax + 8, ay + ah - 2)], fill=NAVY)


def wide_card(x, y, w, tag_label, accent, headline_lines, body,
              callout, draw_art):
    h = 272
    card_top(d, x, y, w, accent)
    tag(d, x + 18, y + 22, tag_label, accent)
    draw_lines(d, x + 18, y + 62, headline_lines, F_HEAD2, INK, 32)
    lines = wrap(d, body, F_BODY2, w - 190)
    draw_lines(d, x + 18, y + 134, lines, F_BODY2, MUTED, 23)
    d.text((x + 18, y + h - 40), callout, font=F_CALLOUT, fill=accent)
    draw_art(x + w - 160, y + 92, 140, 130)


wide_card(16, 356, 488, "RED SEA  ·  SAUDI ARABIA", RED,
          ["HOUTHIS SAY THEY", "STRUCK JEDDAH PORT"],
          "Houthis say they hit Jeddah port, Saudi gas and "
          "military targets. Pakistan will send troops to back Riyadh.",
          "JEDDAH PORT", art_ship)
wide_card(520, 356, 488, "ECUADOR  &  PERU", BLUE_PP,
          ["EL NIÑO RAINS", "FLOOD CITIES"],
          "Floods swamp Ecuador's coast after El Niño rains; "
          "34 deaths reported. Northern Peru is hit too.",
          "34 DEAD", art_rain)

# ---------------------------------------------------------------- narrow cards
def icon_satellite(ax, ay):
    d.rectangle([ax + 2, ay + 18, ax + 15, ay + 30], fill=BLUE_PP)
    d.rectangle([ax + 33, ay + 18, ax + 46, ay + 30], fill=BLUE_PP)
    d.rectangle([ax + 17, ay + 13, ax + 31, ay + 35], fill=GOLD)
    d.ellipse([ax + 21, ay + 19, ax + 27, ay + 25], fill=RED)


def icon_vial(ax, ay):
    d.rectangle([ax + 8, ay + 8, ax + 24, ay + 40], fill=LIGHT_GREEN,
                outline=GREEN_VOX, width=2)
    d.rectangle([ax + 8, ay + 26, ax + 24, ay + 40], fill=GREEN_VOX)
    d.rectangle([ax + 12, ay + 2, ax + 20, ay + 8], fill=INK)
    d.polygon([(ax + 40, ay + 10), (ax + 46, ay + 16), (ax + 34, ay + 28),
               (ax + 28, ay + 22)], fill=RED)
    d.line([ax + 28, ay + 22, ax + 22, ay + 28], fill=INK, width=3)


def icon_capsule(ax, ay):
    d.ellipse([ax + 2, ay + 4, ax + 46, ay + 44], outline=GOLD, width=3)
    d.ellipse([ax + 14, ay + 12, ax + 34, ay + 28], fill=LIGHT_TEAL,
              outline=NAVY, width=2)
    d.polygon([(ax + 18, ay + 26), (ax + 30, ay + 26), (ax + 26, ay + 40),
               (ax + 22, ay + 40)], fill=RED)


def narrow_card(x, y, w, tag_label, accent, headline, body,
                callout, draw_icon):
    h = 272
    card_top(d, x, y, w, accent)
    tag(d, x + 16, y + 20, tag_label, accent)
    hlines = wrap(d, headline, F_HEAD3, w - 32)
    y2 = draw_lines(d, x + 16, y + 58, hlines, F_HEAD3, INK, 27)
    blines = wrap(d, body, F_BODY3, w - 32)
    draw_lines(d, x + 16, y2 + 6, blines, F_BODY3, MUTED, 22)
    draw_icon(x + 16, y + h - 58)
    d.text((x + 72, y + h - 46), callout, font=F_CALLOUT_SM, fill=accent)


narrow_card(16, 640, 320, "IRAN  /  US", RED,
            "IRAN 'USED STARLINK' AGAINST US FORCES",
            "Washington Post reports Iran used Starlink in attacks "
            "on US forces. The US says it repelled a drone attack "
            "on a UK base.",
            "STARLINK", icon_satellite)
narrow_card(352, 640, 320, "UGANDA", GREEN_VOX,
            "FIRST mRNA EBOLA VACCINE TRIAL",
            "First trial of an mRNA vaccine against the Bundibugyo "
            "Ebola strain starts in Uganda. Ebola deaths in DR Congo "
            "pass 6,000.",
            "6,000+ DEAD IN DRC", icon_vial)
narrow_card(688, 640, 320, "CHINA", GOLD,
            "SHENZHOU-23 BRINGS 3 ASTRONAUTS HOME",
            "Shenzhou-23 undocks and begins its journey back to "
            "Earth, carrying three astronauts — including a "
            "Pakistani national.",
            "3 ASTRONAUTS", icon_capsule)

# ---------------------------------------------------------------- footer
d.rectangle([0, 928, W, H], fill=NAVY_DARK)
d.text((28, 946),
       "Sources: Reuters  ·  SCMP  ·  Al Jazeera  ·  AFP  ·  AP  ·  "
       "Washington Post  ·  Xinhua",
       font=F_FOOT, fill=(190, 205, 225))
d.text((28, 972),
       "make.fun  ·  news-image-20261129  ·  All facts as reported on 29 November 2026",
       font=F_FOOT, fill=(150, 165, 190))

img.save(OUT, "PNG", optimize=True)
size = os.path.getsize(OUT)
print(f"news.png: {img.size[0]}x{img.size[1]}  {size} bytes")
assert img.size == (1024, 1024)
assert size <= 1048576, "over 1 MiB"
