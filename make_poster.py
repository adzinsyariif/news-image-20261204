#!/usr/bin/env python3
"""Poster generator for make.fun news-image-20261204.

Draws a 1024x1024 world-news poster for Friday 4 December 2026 with PIL only:
crisp vector-style icons + typeset text (no AI-image text, so nothing garbles).
Output: entry.png beside this script.
"""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NAVY = (11, 31, 58)
NAVY2 = (16, 45, 82)
GOLD = (245, 197, 66)
WHITE = (255, 255, 255)
INK = (17, 24, 39)
MUTED = (71, 85, 105)
PANEL_BG = (255, 255, 255)
PAGE_BG = (226, 232, 240)


def font(path, size):
    return ImageFont.truetype(path, size)


def centered(draw, cx, y, text, fnt, fill):
    bb = draw.textbbox((0, 0), text, font=fnt)
    w = bb[2] - bb[0]
    draw.text((cx - w / 2 - bb[0], y), text, font=fnt, fill=fill)
    return bb[3] - bb[1]


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


# ---------------- icons (drawn in a 150x150 box at x0,y0) ----------------

def icon_chip(d, x0, y0, c):
    # chip body
    d.rounded_rectangle([x0 + 38, y0 + 38, x0 + 112, y0 + 112], 10, fill=c)
    d.rounded_rectangle([x0 + 58, y0 + 58, x0 + 92, y0 + 92], 6, fill=WHITE)
    d.text((x0 + 75, y0 + 66), "AI", font=font(BOLD, 20), fill=c, anchor="ma")
    # pins
    for i in range(4):
        px = x0 + 48 + i * 18
        d.line([px, y0 + 22, px, y0 + 38], fill=c, width=6)
        d.line([px, y0 + 112, px, y0 + 128], fill=c, width=6)
        py = y0 + 48 + i * 18
        d.line([x0 + 22, py, x0 + 38, py], fill=c, width=6)
        d.line([x0 + 112, py, x0 + 128, py], fill=c, width=6)


def icon_kyiv(d, x0, y0, c):
    # buildings skyline
    d.rectangle([x0 + 25, y0 + 70, x0 + 55, y0 + 130], fill=(100, 116, 139))
    d.rectangle([x0 + 60, y0 + 45, x0 + 95, y0 + 130], fill=(71, 85, 105))
    d.rectangle([x0 + 100, y0 + 80, x0 + 128, y0 + 130], fill=(100, 116, 139))
    for bx, by in [(33, 82), (33, 98), (44, 82), (70, 60), (70, 78), (70, 96), (82, 60), (82, 78), (108, 92), (118, 92)]:
        d.rectangle([x0 + bx, y0 + by, x0 + bx + 7, y0 + by + 9], fill=GOLD)
    # drone top-left (quadcopter: body, arms, rotors)
    dcx, dcy = x0 + 26, y0 + 24
    for rx, ry in [(-16, -12), (16, -12), (-16, 12), (16, 12)]:
        d.line([dcx, dcy, dcx + rx, dcy + ry], fill=INK, width=5)
        d.ellipse([dcx + rx - 9, dcy + ry - 4, dcx + rx + 9, dcy + ry + 4], fill=c)
    d.rounded_rectangle([dcx - 10, dcy - 7, dcx + 10, dcy + 7], 4, fill=INK)
    d.ellipse([dcx - 4, dcy - 4, dcx + 4, dcy + 4], fill=GOLD)
    # explosion burst on middle building roof
    cx, cy = x0 + 78, y0 + 40
    for dx, dy in [(-22, -10), (22, -10), (0, -24), (-16, 10), (16, 10), (-24, 2), (24, 2)]:
        d.line([cx, cy, cx + dx, cy + dy], fill=(249, 115, 22), width=6)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(220, 38, 38))
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=GOLD)


def icon_train(d, x0, y0, c):
    # train front
    d.rounded_rectangle([x0 + 35, y0 + 30, x0 + 115, y0 + 118], 14, fill=c)
    d.rounded_rectangle([x0 + 47, y0 + 44, x0 + 103, y0 + 76], 6, fill=(191, 219, 254))
    d.ellipse([x0 + 52, y0 + 88, x0 + 68, y0 + 104], fill=GOLD)
    d.ellipse([x0 + 82, y0 + 88, x0 + 98, y0 + 104], fill=GOLD)
    # rails
    d.line([x0 + 30, y0 + 132, x0 + 120, y0 + 132], fill=(71, 85, 105), width=6)
    d.line([x0 + 55, y0 + 118, x0 + 45, y0 + 140], fill=(71, 85, 105), width=5)
    d.line([x0 + 95, y0 + 118, x0 + 105, y0 + 140], fill=(71, 85, 105), width=5)
    # two flags on top
    d.line([x0 + 60, y0 + 30, x0 + 60, y0 + 8], fill=INK, width=4)
    d.polygon([(x0 + 60, y0 + 8), (x0 + 82, y0 + 14), (x0 + 60, y0 + 21)], fill=(220, 38, 38))
    d.line([x0 + 92, y0 + 30, x0 + 92, y0 + 8], fill=INK, width=4)
    d.polygon([(x0 + 92, y0 + 8), (x0 + 114, y0 + 14), (x0 + 92, y0 + 21)], fill=(37, 99, 235))


def icon_parliament(d, x0, y0, c):
    # dome
    d.pieslice([x0 + 45, y0 + 18, x0 + 105, y0 + 66], 180, 360, fill=c)
    d.rectangle([x0 + 72, y0 + 6, x0 + 78, y0 + 20], fill=c)
    d.ellipse([x0 + 71, y0 + 2, x0 + 79, y0 + 10], fill=GOLD)
    # columns building
    d.rectangle([x0 + 28, y0 + 62, x0 + 122, y0 + 74], fill=c)
    for i in range(5):
        cx = x0 + 36 + i * 18
        d.rectangle([cx, y0 + 78, cx + 9, y0 + 118], fill=(100, 116, 139))
    d.rectangle([x0 + 28, y0 + 118, x0 + 122, y0 + 130], fill=c)
    # Venus symbol badge
    d.ellipse([x0 + 98, y0 + 92, x0 + 140, y0 + 134], fill=(219, 39, 119), outline=WHITE, width=3)
    d.ellipse([x0 + 110, y0 + 100, x0 + 128, y0 + 118], outline=WHITE, width=4)
    d.line([x0 + 119, y0 + 118, x0 + 119, y0 + 129], fill=WHITE, width=4)
    d.line([x0 + 113, y0 + 124, x0 + 125, y0 + 124], fill=WHITE, width=4)


def icon_quake(d, x0, y0, c):
    # cracked ground
    d.rectangle([x0 + 10, y0 + 108, x0 + 140, y0 + 138], fill=(146, 64, 14))
    crack = [(x0 + 20, y0 + 108), (x0 + 48, y0 + 120), (x0 + 62, y0 + 112), (x0 + 86, y0 + 124), (x0 + 100, y0 + 114), (x0 + 128, y0 + 122)]
    d.line(crack, fill=WHITE, width=5)
    # seismic zigzag
    pts = [(x0 + 12, y0 + 62), (x0 + 42, y0 + 62), (x0 + 54, y0 + 30), (x0 + 70, y0 + 92), (x0 + 82, y0 + 44), (x0 + 94, y0 + 62), (x0 + 138, y0 + 62)]
    d.line(pts, fill=c, width=7, joint="curve")
    # wave on top
    for i, wy in enumerate([18, 30]):
        arc = []
        for t in range(0, 101, 5):
            import math
            arc.append((x0 + 15 + t * 1.2, y0 + wy + 6 * math.sin(t / 9.0 + i)))
        d.line(arc, fill=(37, 99, 235), width=5)


def icon_bowl(d, x0, y0, c):
    # wheat stalks rising from the bowl rim (stems + grain heads)
    for sx in [52, 75, 98]:
        d.line([x0 + sx, y0 + 58, x0 + sx, y0 + 22], fill=(180, 83, 9), width=5)
        d.ellipse([x0 + sx - 8, y0 + 8, x0 + sx + 8, y0 + 26], fill=(245, 197, 66), outline=(180, 83, 9), width=2)
        d.line([x0 + sx, y0 + 12, x0 + sx, y0 + 22], fill=(180, 83, 9), width=2)
    # bowl (lower half-disc) + rim + foot
    d.pieslice([x0 + 22, y0 + 52, x0 + 128, y0 + 132], 0, 180, fill=c)
    d.rectangle([x0 + 18, y0 + 50, x0 + 132, y0 + 62], fill=c)
    d.rectangle([x0 + 58, y0 + 124, x0 + 92, y0 + 132], fill=(71, 85, 105))
    # heart badge
    d.ellipse([x0 + 100, y0 + 86, x0 + 142, y0 + 128], fill=(220, 38, 38), outline=WHITE, width=3)
    d.polygon([(x0 + 121, y0 + 120), (x0 + 108, y0 + 104), (x0 + 134, y0 + 104)], fill=WHITE)
    d.ellipse([x0 + 108, y0 + 96, x0 + 121, y0 + 109], fill=WHITE)
    d.ellipse([x0 + 121, y0 + 96, x0 + 134, y0 + 109], fill=WHITE)


PANELS = [
    ("1", "USA  •  TECH", (37, 99, 235), icon_chip,
     "NVIDIA CEO GRILLED IN SENATE",
     "Huang questioned over AI chips smuggled to China."),
    ("2", "UKRAINE  •  WAR", (220, 38, 38), icon_kyiv,
     "RUSSIA HITS KYIV AGAIN",
     "Day 3 of strikes: 19 killed, embassy damaged."),
    ("3", "CHINA  •  DIPLOMACY", (124, 58, 237), icon_train,
     "KIM JONG UN IN BEIJING",
     "Armored train arrives for summit with Xi Jinping."),
    ("4", "INDIA  •  POLITICS", (5, 150, 105), icon_parliament,
     "WOMEN'S RESERVATION PASSES",
     "Delimitation bills clear, 177 votes to 65."),
    ("5", "ALASKA  •  DISASTER", (217, 119, 6), icon_quake,
     "7.5 QUAKE, TSUNAMI WARNING",
     "Strong quake near Aleutian Islands; warning issued."),
    ("6", "AFRICA  •  HUMANITARIAN", (13, 148, 136), icon_bowl,
     "UN: $2.8B TO STOP FAMINE",
     "Horn of Africa appeal; UAE quits Sudan talks."),
]


def main():
    img = Image.new("RGB", (W, H), PAGE_BG)
    d = ImageDraw.Draw(img)

    # header with subtle vertical gradient
    for y in range(0, 158):
        t = y / 158
        col = tuple(int(NAVY[i] + (NAVY2[i] - NAVY[i]) * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=col)
    centered(d, W // 2, 14, "W O R L D   N E W S   I N   O N E   P I C T U R E", font(BOLD, 19), GOLD)
    centered(d, W // 2, 40, "Friday 4 December 2026", font(BOLD, 56), WHITE)
    centered(d, W // 2, 112, "The day's biggest stories — as reported on 4 December", font(REG, 21), (191, 219, 254))

    # panels 2 cols x 3 rows
    pw, ph, gap, mx = 496, 258, 12, 8
    ys = [166, 436, 706]
    xs = [mx, mx + pw + gap]
    for idx, (num, tag, accent, icon_fn, headline, detail) in enumerate(PANELS):
        px, py = xs[idx % 2], ys[idx // 2]
        # shadow + card
        d.rounded_rectangle([px + 4, py + 5, px + pw + 4, py + ph + 5], 14, fill=(148, 163, 184))
        d.rounded_rectangle([px, py, px + pw, py + ph], 14, fill=PANEL_BG)
        # top bar
        d.rounded_rectangle([px, py, px + pw, py + 40], 14, fill=accent)
        d.rectangle([px, py + 26, px + pw, py + 40], fill=accent)
        d.text((px + 16, py + 9), tag, font=font(BOLD, 18), fill=WHITE)
        # number badge
        d.ellipse([px + pw - 44, py + 6, px + pw - 16, py + 34], fill=WHITE)
        d.text((px + pw - 30, py + 10), num, font=font(BOLD, 18), fill=accent, anchor="ma")
        # icon
        icon_fn(d, px + 14, py + 60, accent)
        # text block
        tx = px + 172
        max_w = pw - 172 - 16
        hy = py + 58
        for line in wrap(d, headline, font(BOLD, 30), max_w):
            d.text((tx, hy), line, font=font(BOLD, 30), fill=INK)
            hy += 37
        hy += 5
        for line in wrap(d, detail, font(REG, 20), max_w):
            d.text((tx, hy), line, font=font(REG, 20), fill=MUTED)
            hy += 27

    # footer
    d.rectangle([0, 968, W, H], fill=NAVY)
    centered(d, W // 2, 976, "All events happened or were first reported on Friday 4 December 2026", font(BOLD, 18), WHITE)
    centered(d, W // 2, 1000, "make.fun  •  news-image-20261204", font(REG, 15), (148, 197, 255))

    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} size={img.size} bytes={os.path.getsize(OUT)}")


if __name__ == "__main__":
    main()
