#!/usr/bin/env python3
"""Render entry.png: Friday 4 December 2026 world news in one picture.

Deterministic flat-vector poster drawn with Pillow only. No network,
no randomness: the same script always produces the same bytes.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "entry.png"

W = H = 1024
PAPER = (247, 243, 232)
INK = (26, 30, 40)
MUTED = (96, 102, 116)
NAVY = (20, 33, 61)
WHITE = (255, 255, 255)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, xy, text, fnt, fill, max_width, line_gap=4, max_lines=4):
    x, y = xy
    lines = wrap(draw, text, fnt, max_width)[:max_lines]
    bbox = draw.textbbox((0, 0), "Ag", font=fnt)
    step = (bbox[3] - bbox[1]) + line_gap
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


# ---------- tiny flat icons (drawn inside a 56x56 box at x,y) ----------

def icon_chip(d, x, y, c):
    d.rounded_rectangle([x + 14, y + 14, x + 42, y + 42], 5, fill=c)
    d.rounded_rectangle([x + 21, y + 21, x + 35, y + 35], 3, fill=WHITE)
    for i in range(4):
        p = x + 17 + i * 7
        d.line([p, y + 6, p, y + 14], fill=c, width=3)
        d.line([p, y + 42, p, y + 50], fill=c, width=3)
        q = y + 17 + i * 7
        d.line([x + 6, q, x + 14, q], fill=c, width=3)
        d.line([x + 42, q, x + 50, q], fill=c, width=3)


def icon_shield(d, x, y, c):
    d.polygon([(x + 28, y + 6), (x + 46, y + 12), (x + 46, y + 28),
               (x + 28, y + 50), (x + 10, y + 28), (x + 10, y + 12)], fill=c)
    d.line([x + 19, y + 27, x + 26, y + 34], fill=WHITE, width=4)
    d.line([x + 26, y + 34, x + 38, y + 19], fill=WHITE, width=4)


def icon_crash(d, x, y, c):
    d.line([x + 8, y + 12, x + 22, y + 26], fill=c, width=5)
    d.line([x + 22, y + 26, x + 32, y + 20], fill=c, width=5)
    d.line([x + 32, y + 20, x + 46, y + 40], fill=c, width=5)
    d.polygon([(x + 46, y + 40), (x + 36, y + 40), (x + 44, y + 30)], fill=c)
    d.ellipse([x + 20, y + 36, x + 36, y + 52], outline=c, width=3)
    d.text((x + 24, y + 39), "B", font=font(BOLD, 12), fill=c)


def icon_crowd(d, x, y, c):
    for cx in (14, 28, 42):
        d.ellipse([x + cx - 6, y + 14, x + cx + 6, y + 26], fill=c)
        d.rounded_rectangle([x + cx - 8, y + 29, x + cx + 8, y + 48], 5, fill=c)
    d.line([x + 28, y + 14, x + 28, y + 4], fill=c, width=3)
    d.polygon([(x + 28, y + 4), (x + 42, y + 8), (x + 28, y + 13)], fill=c)


def icon_dove(d, x, y, c):
    d.ellipse([x + 8, y + 28, x + 40, y + 46], fill=c)
    d.ellipse([x + 34, y + 18, x + 47, y + 31], fill=c)
    d.polygon([(x + 24, y + 30), (x + 14, y + 10), (x + 24, y + 12),
               (x + 34, y + 24)], fill=c)
    d.polygon([(x + 10, y + 34), (x + 1, y + 28), (x + 3, y + 42)], fill=c)
    d.polygon([(x + 47, y + 23), (x + 54, y + 26), (x + 47, y + 29)], fill=c)
    d.ellipse([x + 41, y + 21, x + 44, y + 24], fill=WHITE)
    d.line([x + 16, y + 48, x + 16, y + 52], fill=c, width=2)
    d.line([x + 24, y + 48, x + 24, y + 52], fill=c, width=2)


def icon_train(d, x, y, c):
    d.rounded_rectangle([x + 8, y + 14, x + 48, y + 40], 6, fill=c)
    d.rectangle([x + 14, y + 20, x + 42, y + 28], fill=WHITE)
    d.ellipse([x + 14, y + 40, x + 22, y + 48], fill=c)
    d.ellipse([x + 34, y + 40, x + 42, y + 48], fill=c)
    d.line([x + 4, y + 50, x + 52, y + 50], fill=c, width=3)


LEADS = [
    dict(tag="USA · TECH", color=(178, 34, 52), icon=icon_chip,
         head="Nvidia CEO admits smuggled chips",
         sub="Huang's first Senate hearing; shares fell over 4% as panel votes on subpoena power."),
    dict(tag="UKRAINE · WAR", color=(37, 99, 168), icon=icon_shield,
         head="Kyiv strikes widen; Berlin pledges air defence",
         sub="Mall hit, German embassy damaged; more IRIS-T missiles promised to Ukraine."),
    dict(tag="CRYPTO · SECURITY", color=(217, 119, 6), icon=icon_crash,
         head="Bitcoin dives ~10% on quantum warning",
         sub="US agencies urge post-quantum shift; $2.43bn liquidated, security stocks soar."),
    dict(tag="VENEZUELA · POLITICS", color=(21, 128, 61), icon=icon_crowd,
         head="González returns to cries of 'elections now'",
         sub="Opposition leader home after 2 years in exile; political prisoners to be freed by year-end."),
    dict(tag="GAZA · MIDDLE EAST", color=(13, 148, 136), icon=icon_dove,
         head="US unveils 500-strong Gaza stabilisation plan",
         sub="International force to deploy within about 60 days, general tells briefing."),
    dict(tag="CHINA · DIPLOMACY", color=(124, 58, 237), icon=icon_train,
         head="Kim Jong Un heads to Beijing on state visit",
         sub="North Korean leader departs Pyongyang at Xi Jinping's invitation."),
]

AROUND = [
    ("INDIA · ECONOMY", "RBI hikes rates 50bp to 6%", "Double the forecast"),
    ("EU · MIGRATION", "EU agrees asylum 'solidarity pool'", "30,000 relocations or €600m"),
    ("SERBIA · ELECTION", "Vučić party boycotts Dec 27 vote", "Path opens for student nominee"),
    ("RUSSIA · NUCLEAR", "Fire at Sarov centre kills 5", "Officials: radiation normal"),
    ("SCIENCE · SPACE", "Gaia maps Milky Way in record detail", "Thousands of exoplanet candidates"),
    ("CULTURE · AFRICA", "UNESCO lists 60 heritage entries", "4 African nations first-timers"),
    ("SPORT · GOLF", "Tiger Woods back in action", "Returns at Hero World Challenge"),
    ("CLIMATE · EUROPE", "Extreme summer cost EU €112bn", "Double last year, study finds"),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 128], fill=NAVY)
    d.rectangle([0, 128, W, 134], fill=(217, 164, 65))
    f_title = font(BOLD, 44)
    title = "WORLD NEWS IN ONE PICTURE"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 16), title, font=f_title, fill=WHITE)
    f_date = font(BOLD, 24)
    date = "Friday 4 December 2026  ·  14 stories, one day"
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 76), date, font=f_date, fill=(217, 164, 65))

    # lead panels: 3 cols x 2 rows
    margin, gap = 20, 14
    top = 150
    pw = (W - 2 * margin - 2 * gap) // 3
    ph = 254
    f_tag = font(BOLD, 13)
    f_head = font(BOLD, 23)
    f_sub = font(REG, 16)
    for i, story in enumerate(LEADS):
        col, row = i % 3, i // 3
        x = margin + col * (pw + gap)
        y = top + row * (ph + gap)
        d.rounded_rectangle([x, y, x + pw, y + ph], 10, fill=WHITE,
                            outline=(214, 208, 192), width=1)
        d.rounded_rectangle([x, y, x + pw, y + 30], 10, fill=story["color"])
        d.rectangle([x, y + 20, x + pw, y + 30], fill=story["color"])
        d.text((x + 12, y + 7), story["tag"], font=f_tag, fill=WHITE)
        tint = tuple(int(255 - (255 - v) * 0.12) for v in story["color"])
        d.ellipse([x + 8, y + 40, x + 68, y + 100], fill=tint)
        story["icon"](d, x + 10, y + 42, story["color"])
        hy = draw_text_block(d, (x + 12, y + 110), story["head"], f_head, INK,
                             pw - 24, line_gap=3, max_lines=3)
        sy2 = draw_text_block(d, (x + 12, hy + 6), story["sub"], f_sub, MUTED,
                              pw - 24, line_gap=3, max_lines=3)
        if sy2 < y + ph - 24:
            d.line([x + 12, y + ph - 14, x + 60, y + ph - 14],
                   fill=story["color"], width=4)

    # around-the-world strip: 4 cols x 2 rows
    ay = top + 2 * ph + gap + 22
    f_strip_title = font(BOLD, 20)
    d.text((margin, ay), "AROUND THE WORLD", font=f_strip_title, fill=NAVY)
    d.line([margin, ay + 30, W - margin, ay + 30], fill=(217, 164, 65), width=3)
    sy = ay + 42
    sw = (W - 2 * margin - 3 * gap) // 4
    sh = 118
    f_atag = font(BOLD, 11)
    f_ahead = font(BOLD, 16)
    f_asub = font(REG, 13)
    for i, (tag, head, sub) in enumerate(AROUND):
        col, row = i % 4, i // 4
        x = margin + col * (sw + gap)
        y = sy + row * (sh + gap)
        d.rounded_rectangle([x, y, x + sw, y + sh], 8, fill=WHITE,
                            outline=(214, 208, 192), width=1)
        d.rectangle([x, y, x + 5, y + sh], fill=NAVY)
        d.text((x + 12, y + 8), tag, font=f_atag, fill=(178, 34, 52))
        hy = draw_text_block(d, (x + 12, y + 26), head, f_ahead, INK,
                             sw - 22, line_gap=2, max_lines=3)
        draw_text_block(d, (x + 12, hy + 4), sub, f_asub, MUTED,
                        sw - 22, line_gap=2, max_lines=2)

    # footer
    fy = sy + 2 * sh + gap + 14
    f_foot = font(REG, 12)
    foot = "One day of world news — Friday 4 December 2026"
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, fy), foot, font=f_foot, fill=MUTED)

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes, {img.size[0]}x{img.size[1]})")


if __name__ == "__main__":
    main()
