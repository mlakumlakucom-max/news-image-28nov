#!/usr/bin/env python3
"""Compose entry.png: a one-page newspaper-style infographic summing up
the world news of Saturday 28 November 2026.

Layout (1024x1024): a dated masthead, one lead story (the record night of
drones over Russia and Ukraine) with an AI-drawn illustration
(assets/hero.png), and six further stories in a 3x2 grid, each with a flat
vector icon drawn here in Pillow. All text is rendered by Pillow so every
headline stays crisp and legible; nothing is copied from a news photograph.
Facts below are from AP / Reuters wire reports of 28 November 2026.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
NAVY = (15, 32, 58)
NAVY2 = (24, 48, 84)
AMBER = (232, 163, 61)
RED = (178, 34, 34)
INK = (22, 26, 34)
GREY = (88, 94, 104)
LIGHT = (246, 244, 238)
PAPER = (255, 255, 255)
BORDER = (203, 206, 211)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


# ---- flat vector icons, drawn in a 72x72 box ---------------------------
def icon_burst(d, x, y, c):
    cx, cy = x + 36, y + 36
    pts = []
    import math
    for i in range(16):
        ang = i * math.pi / 8
        r = 34 if i % 2 == 0 else 16
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    d.polygon(pts, fill=c)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 255, 255))


def icon_ballot(d, x, y, c):
    d.rounded_rectangle([x + 8, y + 14, x + 64, y + 58], 6, fill=c)
    d.rectangle([x + 24, y + 4, x + 48, y + 18], fill=(255, 255, 255),
                outline=c, width=3)
    d.line([(x + 20, y + 38), (x + 32, y + 50), (x + 54, y + 26)],
           fill=(255, 255, 255), width=5)


def icon_rocket(d, x, y, c):
    d.polygon([(x + 36, y + 4), (x + 52, y + 34), (x + 44, y + 56),
               (x + 28, y + 56), (x + 20, y + 34)], fill=c)
    d.ellipse([x + 29, y + 30, x + 43, y + 44], fill=(255, 255, 255))
    d.polygon([(x + 28, y + 56), (x + 20, y + 68), (x + 32, y + 60)], fill=c)
    d.polygon([(x + 44, y + 56), (x + 52, y + 68), (x + 40, y + 60)], fill=c)
    d.polygon([(x + 33, y + 60), (x + 39, y + 60), (x + 36, y + 70)],
              fill=AMBER)


def icon_cross(d, x, y, c):
    d.ellipse([x + 4, y + 4, x + 68, y + 68], fill=c)
    d.rectangle([x + 31, y + 16, x + 41, y + 56], fill=(255, 255, 255))
    d.rectangle([x + 16, y + 31, x + 56, y + 41], fill=(255, 255, 255))


def icon_chart(d, x, y, c):
    d.rectangle([x + 10, y + 44, x + 22, y + 62], fill=c)
    d.rectangle([x + 28, y + 32, x + 40, y + 62], fill=c)
    d.rectangle([x + 46, y + 18, x + 58, y + 62], fill=c)
    d.line([(x + 8, y + 14), (x + 28, y + 26), (x + 46, y + 12),
            (x + 64, y + 6)], fill=RED, width=5)


def icon_gavel(d, x, y, c):
    d.rounded_rectangle([x + 8, y + 12, x + 52, y + 28], 5, fill=c)
    d.rectangle([x + 40, y + 24, x + 48, y + 52], fill=c)
    d.rounded_rectangle([x + 18, y + 56, x + 64, y + 66], 4, fill=c)


ICONS = {
    "burst": icon_burst,
    "ballot": icon_ballot,
    "rocket": icon_rocket,
    "cross": icon_cross,
    "chart": icon_chart,
    "gavel": icon_gavel,
}

STORIES = [
    ("burst", "AFGHANISTAN", "Blast beside a school kills 7 pupils",
     "An explosives depot blew up beside a middle school in Kunar; "
     "up to 99 people were hurt."),
    ("ballot", "TAIWAN", "Taiwan votes as China circles the island",
     "Local elections and a nuclear-power vote, as 33 Chinese "
     "warplanes and 8 warships circled the island."),
    ("rocket", "SAUDI ARABIA", "Houthi missile aimed at Riyadh shot down",
     "Saudi air defences intercepted the cruise missile \u2014 the third "
     "weapon fired at the kingdom in 72 hours."),
    ("cross", "GAZA", "Strike kills two MSF aid workers",
     "Killed outside a clinic in Gaza City; 17 of the medical charity\u2019s "
     "staff have now died in Gaza."),
    ("chart", "AUSTRALIA", "Victoria turns conservative in a landslide",
     "The state election ends 12 years of Labor government in Victoria."),
    ("gavel", "KENYA", "Cult leader guilty over 123 deaths",
     "Paul Mackenzie convicted of the manslaughter of followers he "
     "told to fast to death."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 112], fill=NAVY)
    d.rectangle([0, 112, W, 118], fill=AMBER)
    d.text((24, 16), "THE WORLD IN ONE DAY",
           font=font(FB, 22), fill=AMBER)
    d.text((24, 46), "SATURDAY, 28 NOVEMBER 2026",
           font=font(FB, 40), fill=(255, 255, 255))
    d.text((W - 24, 20), "SEVEN STORIES",
           font=font(FB, 20), fill=(255, 255, 255), anchor="ra")
    d.text((W - 24, 48), "FROM EVERY REGION",
           font=font(FR, 18), fill=(180, 195, 215), anchor="ra")

    # ---- lead story ----------------------------------------------------
    hero = Image.open(os.path.join(HERE, "assets", "hero.png")).convert("RGB")
    hw, hh = 600, 330
    hero = hero.resize((hw, hh), Image.LANCZOS)
    img.paste(hero, (24, 138))
    d.rectangle([24, 138, 24 + hw, 138 + hh], outline=BORDER, width=2)
    d.rectangle([24, 138, 24 + 210, 168], fill=RED)
    d.text((36, 143), "LEAD STORY", font=font(FB, 20), fill=(255, 255, 255))

    lx = 652
    d.text((lx, 138), "UKRAINE \u00b7 RUSSIA", font=font(FB, 20), fill=RED)
    y = draw_lines(d, wrap(d, "A record night of drones",
                           font(FB, 36), W - lx - 24),
                   lx, 168, font(FB, 36), INK, 42)
    y += 6
    lead = ("Russia says it shot down 1,246 Ukrainian drones overnight "
            "\u2014 more than 400 of them bound for Moscow \u2014 a record "
            "claim that could not be verified. Kyiv says it downed 141 of "
            "162 Russian drones and offered a Black Sea ceasefire to keep "
            "grain moving; Moscow has yet to reply.")
    y = draw_lines(d, wrap(d, lead, font(FR, 19), W - lx - 24),
                   lx, y, font(FR, 19), INK, 26)

    # ---- grid of six stories -------------------------------------------
    top, gx0, gy = 484, 24, 0
    cw, ch = 320, 216
    gapx, gapy = 16, 12
    for i, (icon, kicker, head, body) in enumerate(STORIES):
        col, row = i % 3, i // 3
        x = gx0 + col * (cw + gapx)
        y0 = top + row * (ch + gapy)
        d.rectangle([x, y0, x + cw, y0 + ch], outline=BORDER, width=2)
        d.rectangle([x, y0, x + cw, y0 + 6], fill=NAVY)
        ICONS[icon](d, x + 12, y0 + 16, NAVY2 if i % 2 == 0 else RED)
        d.text((x + 96, y0 + 24), kicker, font=font(FB, 18), fill=RED)
        d.text((x + 96, y0 + 50), "28 NOV 2026", font=font(FR, 15), fill=GREY)
        hy = draw_lines(d, wrap(d, head, font(FB, 20), cw - 24),
                        x + 12, y0 + 96, font(FB, 20), INK, 25)
        draw_lines(d, wrap(d, body, font(FR, 16), cw - 24),
                   x + 12, hy + 6, font(FR, 16), INK, 20)

    # ---- footer strip ----------------------------------------------------
    fy = top + 2 * ch + gapy + 12
    d.rectangle([0, fy, W, fy + 52], fill=NAVY)
    d.text((24, fy + 14),
           "ALSO: Germany passes a record \u20ac556bn budget  \u00b7  "
           "US Black Friday online sales: a record $13.1bn",
           font=font(FB, 18), fill=(255, 255, 255))
    d.text((24, H - 26),
           "Headlines summarise wire reports of 28 November 2026 (AP, Reuters). "
           "Illustration drawn for this page.",
           font=font(FR, 14), fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
