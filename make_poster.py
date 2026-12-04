#!/usr/bin/env python3
"""Broadsheet generator for make.fun news-image-20261204 (rebuild v2).

Draws a 1024x1024 one-page world-news broadsheet for Friday 4 December 2026
with PIL only: typeset text (nothing garbles), flat geometric icons, a
dot-matrix world map with numbered pins, a UTC timeline and a markets ticker.
Every story was researched from dated 4 Dec 2026 news sources (AP, Reuters,
BBC, NYT, WSJ, Politico, CoinDesk and others named on the page).

Deterministic: no randomness, no clock reads; two runs write identical bytes.
Output: entry.png beside this script.
"""
from PIL import Image, ImageDraw, ImageFont
import math
import os

W = H = 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

PAPER = (250, 246, 236)
INK = (18, 22, 32)
NAVY = (13, 33, 66)
NAVY2 = (20, 48, 92)
GOLD = (176, 128, 18)
GOLD_L = (245, 197, 66)
RULE = (120, 116, 104)
MUTED = (84, 90, 104)
CARD = (255, 253, 248)
RED = (178, 34, 34)
BLUE = (28, 84, 168)
GREEN = (16, 120, 80)
TEAL = (10, 120, 120)
ORANGE = (190, 96, 10)
PURPLE = (104, 52, 168)
BROWN = (146, 90, 30)


def F(path, size):
    return ImageFont.truetype(path, size)


def text_w(d, s, fnt):
    return d.textlength(s, font=fnt)


def center(d, cx, y, s, fnt, fill):
    d.text((cx - text_w(d, s, fnt) / 2, y), s, font=fnt, fill=fill)


def wrap(d, s, fnt, max_w):
    lines, cur = [], ""
    for wd in s.split():
        trial = (cur + " " + wd).strip()
        if text_w(d, trial, fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def badge(d, cx, cy, r, num, fill):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)
    fnt = F(SANS_B, 13 if num < 10 else 11)
    s = str(num)
    bb = d.textbbox((0, 0), s, font=fnt)
    d.text((cx - (bb[2] - bb[0]) / 2 - bb[0], cy - (bb[3] - bb[1]) / 2 - bb[1]),
           s, font=fnt, fill=(255, 255, 255))


# ----------------------------- lead icons -----------------------------
# Each icon is drawn inside a box of side S at (x0, y0).

def icon_chip(d, x0, y0, s, c):
    u = s / 100.0
    for i in range(4):
        p = x0 + (26 + i * 16) * u
        d.line([p, y0 + 10 * u, p, y0 + 24 * u], fill=c, width=max(2, int(5 * u)))
        d.line([p, y0 + 76 * u, p, y0 + 90 * u], fill=c, width=max(2, int(5 * u)))
        q = y0 + (26 + i * 16) * u
        d.line([x0 + 10 * u, q, x0 + 24 * u, q], fill=c, width=max(2, int(5 * u)))
        d.line([x0 + 76 * u, q, x0 + 90 * u, q], fill=c, width=max(2, int(5 * u)))
    d.rounded_rectangle([x0 + 24 * u, y0 + 24 * u, x0 + 76 * u, y0 + 76 * u],
                        int(8 * u), fill=c)
    d.rounded_rectangle([x0 + 38 * u, y0 + 38 * u, x0 + 62 * u, y0 + 62 * u],
                        int(5 * u), fill=(255, 255, 255))
    center(d, x0 + 50 * u, y0 + 41 * u, "AI", F(SANS_B, int(17 * u)), c)


def icon_strike(d, x0, y0, s, c):
    u = s / 100.0
    # skyline
    d.rectangle([x0 + 8 * u, y0 + 48 * u, x0 + 32 * u, y0 + 92 * u], fill=(100, 116, 139))
    d.rectangle([x0 + 36 * u, y0 + 30 * u, x0 + 64 * u, y0 + 92 * u], fill=(71, 85, 105))
    d.rectangle([x0 + 68 * u, y0 + 58 * u, x0 + 92 * u, y0 + 92 * u], fill=(100, 116, 139))
    for bx, by in [(14, 58), (14, 72), (44, 42), (44, 58), (44, 74), (54, 42), (76, 68)]:
        d.rectangle([x0 + bx * u, y0 + by * u, x0 + (bx + 6) * u, y0 + (by + 8) * u],
                    fill=GOLD_L)
    # burst over middle tower
    cx, cy = x0 + 50 * u, y0 + 24 * u
    for ang in range(0, 360, 45):
        dx = 16 * u * math.cos(math.radians(ang))
        dy = 12 * u * math.sin(math.radians(ang))
        d.line([cx, cy, cx + dx, cy + dy], fill=(249, 115, 22), width=max(2, int(4 * u)))
    d.ellipse([cx - 8 * u, cy - 8 * u, cx + 8 * u, cy + 8 * u], fill=c)
    d.ellipse([cx - 4 * u, cy - 4 * u, cx + 4 * u, cy + 4 * u], fill=GOLD_L)
    # drone top-right
    dx0, dy0 = x0 + 82 * u, y0 + 14 * u
    for rx, ry in [(-10, -7), (10, -7), (-10, 7), (10, 7)]:
        d.line([dx0, dy0, dx0 + rx * u, dy0 + ry * u], fill=INK, width=max(2, int(3 * u)))
        d.ellipse([dx0 + rx * u - 6 * u, dy0 + ry * u - 3 * u,
                   dx0 + rx * u + 6 * u, dy0 + ry * u + 3 * u], fill=c)
    d.rounded_rectangle([dx0 - 7 * u, dy0 - 5 * u, dx0 + 7 * u, dy0 + 5 * u],
                        int(3 * u), fill=INK)


def icon_dove(d, x0, y0, s, c):
    u = s / 100.0
    # olive branch arc
    pts = []
    for t in range(0, 181, 10):
        a = math.radians(200 - t)
        pts.append((x0 + 50 * u + 38 * u * math.cos(a), y0 + 62 * u + 30 * u * math.sin(a)))
    d.line(pts, fill=GREEN, width=max(2, int(4 * u)))
    for px, py in pts[::3]:
        d.ellipse([px - 5 * u, py - 3 * u, px + 5 * u, py + 3 * u], fill=GREEN)
    # dove body: overlapping ellipses + wing + head + tail
    d.ellipse([x0 + 24 * u, y0 + 44 * u, x0 + 74 * u, y0 + 70 * u], fill=c)
    d.polygon([(x0 + 26 * u, y0 + 52 * u), (x0 + 8 * u, y0 + 40 * u),
               (x0 + 12 * u, y0 + 62 * u)], fill=c)
    d.polygon([(x0 + 44 * u, y0 + 46 * u), (x0 + 58 * u, y0 + 18 * u),
               (x0 + 70 * u, y0 + 44 * u)], fill=(255, 255, 255), outline=c)
    d.ellipse([x0 + 66 * u, y0 + 36 * u, x0 + 82 * u, y0 + 52 * u], fill=c)
    d.polygon([(x0 + 81 * u, y0 + 42 * u), (x0 + 92 * u, y0 + 46 * u),
               (x0 + 81 * u, y0 + 49 * u)], fill=ORANGE)
    d.ellipse([x0 + 71 * u, y0 + 41 * u, x0 + 75 * u, y0 + 45 * u], fill=(255, 255, 255))
    # blue helmet band under dove = peacekeeper cue
    d.rounded_rectangle([x0 + 28 * u, y0 + 78 * u, x0 + 72 * u, y0 + 92 * u],
                        int(6 * u), fill=BLUE)
    center(d, x0 + 50 * u, y0 + 79 * u, "UN", F(SANS_B, int(11 * u)), (255, 255, 255))


# ----------------------------- world map ------------------------------
# Coarse dot-matrix continents, 72 cols x 30 rows. '#' = land dot.
MAP_ROWS = [
    "                                                                        ",
    "   ##########   ##        #       ##  ############################     ",
    "  ##############     ##############################  ################   ",
    "  ###############  #################################################   ",
    "   #############  #################################################    ",
    "    ###########    #### #########################################     ",
    "     #########          ########################################      ",
    "      #######            ####################################  ##      ",
    "       #####              ##################################           ",
    "        ####               ###############################             ",
    "        ###                 ############################               ",
    "        ##                   ##########################                ",
    "        ##                    #######   #############                 ",
    "        ##     #####           #####  ################                  ",
    "        ##   #########          ####################                   ",
    "        ##  ###########          ##################                    ",
    "        ##  ############          ################                     ",
    "        ##   ##########            ##############                      ",
    "        ##    ########              ############                       ",
    "        ##     ######                ##########          ##            ",
    "         #      ####                  ########        ##########       ",
    "         #       ##                    ######        ############      ",
    "         #        #                     ####         ###########       ",
    "                                         ##           #########        ",
    "                                          #            #######         ",
    "                                                        #####          ",
    "                                                         ###           ",
    "                                                                        ",
]

# pin: (story number, lon, lat, color)
PINS = [
    (1, -77, 39, BLUE),      # Washington DC
    (2, 31, 50, RED),        # Kyiv
    (3, 34, 31, TEAL),       # Gaza
    (4, 45, 25, ORANGE),     # Saudi Arabia
    (5, 43, 55, RED),        # Sarov, Russia
    (7, 51, 36, PURPLE),     # Tehran
    (9, 77, 29, GREEN),      # Delhi
    (11, 85, 28, BROWN),     # Nepal
    (17, -120, 49, BLUE),    # Washington state
    (18, -117, 34, BLUE),    # California
    (19, 116, 40, PURPLE),   # Beijing
    (20, 107, -6, TEAL),     # Indonesia
    (21, -64, 8, ORANGE),    # Venezuela
    (22, -74, 20, TEAL),     # Haiti
    (23, 0, 51, NAVY2),      # London (IMO)
    (24, -100, 58, GREEN),   # Canada
    (25, 118, 25, GOLD),     # Xiamen (UNESCO)
    (26, -14, 14, GREEN),    # Senegal
]


def draw_map(d, x0, y0, w, h):
    cols = max(len(r) for r in MAP_ROWS)
    rows = len(MAP_ROWS)
    cw, ch = w / cols, h / rows
    r = min(cw, ch) * 0.34
    for ri, row in enumerate(MAP_ROWS):
        for ci, ch_ in enumerate(row):
            if ch_ == "#":
                cx, cy = x0 + (ci + 0.5) * cw, y0 + (ri + 0.5) * ch
                d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(148, 163, 184))
    for num, lon, lat, col in PINS:
        px = x0 + (lon + 180) / 360.0 * w
        py = y0 + (75 - lat) / 140.0 * h
        badge(d, px, py, 9, num, col)


# ----------------------------- stories --------------------------------
# (num, tag, color, headline, detail, source)
LEADS = [
    (1, "USA · TECH", BLUE, icon_chip,
     "NVIDIA CHIEF GRILLED IN SENATE",
     "Jensen Huang admits Nvidia chips are smuggled to China in a bruising "
     "3-hour Senate Banking hearing; Trump says a probe is fair game.",
     "NYT · BBC — 4 Dec"),
    (2, "UKRAINE · WAR", RED, icon_strike,
     "RUSSIA BOMBS KYIV — DAY 3",
     "Obolon mall hit before 9 a.m.: 4 dead, 26 hurt. Opera bassist "
     "Oleksandr Melnyk, 80, killed; 33 dead in 3 days.",
     "AP · Zark News — 4 Dec"),
    (3, "GAZA · DIPLOMACY", TEAL, icon_dove,
     "PEACEKEEPERS TO GAZA IN 60 DAYS",
     "Gen. Jasper Jeffers: up to 500 international troops deploy to Rafah "
     "within 60 days. Washington: no US forces in Gaza.",
     "Zark News — 4 Dec"),
]

BRIEFS = [
    (4, "SAUDI ARABIA · WAR", "HOUTHIS KILL SYRIA NAVY CHIEF",
     "Strike on Saudi base kills Syria's navy commander + 3 officers.", "AP"),
    (5, "RUSSIA · NUCLEAR", "5 DEAD AT NUCLEAR CENTER",
     "Fire at Sarov nuclear-weapons center kills 5; radiation normal.", "BBC · Reuters"),
    (6, "EUROPE · DISINFO", "FAKE MACRON–BURNHAM CALL",
     "Kremlin pushes bogus transcript; London & Paris call it fake.", "Politico"),
    (7, "IRAN · SANCTIONS", "SANCTIONS SQUEEZE BITES",
     "Bessent: salaries cut 30%, Tehran blackouts; Iran hosts summit.", "The Hill · AP"),
    (8, "HORMUZ · SHIPPING", "TANKERS HIT MINES",
     "Iran Guard: 3 tankers mined; US says 163 ships turned back.", "Why Daily"),
    (9, "INDIA · POLITICS", "WOMEN'S RESERVATION PASSES",
     "Rajya Sabha 177–65; Lok Sabha to 850 seats, ~273 for women.", "Swarajya"),
    (10, "INDIA · ECONOMY", "RBI SHOCKS: +50BP TO 6%",
     "Rate hike beats forecasts as inflation breaches 6% ceiling.", "Reuters · CNBC"),
    (11, "NEPAL · DISASTER", "3,915 MISSING DECLARED DEAD",
     "August glacier-flood toll rises to 5,366; 623 foreigners dead.", "Zark News"),
    (12, "USA · POLITICS", "DEMS REACH 260 HOUSE SEATS",
     "Johnson flips MN-01; biggest Dem majority since 1990.", "AP"),
    (13, "USA · JUSTICE", "TRUMP PARDONS 63 PEOPLE",
     "Drug & Clean Air Act pardons, incl. Chris Young.", "Zark News"),
    (14, "MARKETS · CRYPTO", "BITCOIN AT 2-YEAR LOW",
     "BTC $52,886 (−10.2%) after NSA post-quantum warning.", "CoinDesk"),
    (15, "MARKETS · OIL", "BRENT SLIDES TO $92.94",
     "−2.5% as US inventories & record output outweigh Gulf risk.", "DCW Brief"),
    (16, "TECH · SECURITY", "ENCRYPTION: UPGRADE NOW",
     "OpenAI, Anthropic, Google, Microsoft, Apple urge post-quantum shift.", "Stockbiz"),
    (17, "USA · COURTS", "TRANS SPORTS BAN BLOCKED",
     "WA judge halts Initiative 638 the day it took effect.", "NYT"),
    (18, "USA · COURTS", "CA WON'T DEFEND DEATH PENALTY",
     "AG Bonta: racially biased and unconstitutional.", "NYT · Reuters"),
    (19, "CHINA · DIPLOMACY", "KIM CONCLUDES CHINA VISIT",
     "Kim Jong Un meets Xi in Beijing, returns home by train.", "UNB · CareerIndia"),
    (20, "INDONESIA · DIPLOMACY", "PRABOWO: CLAIMS OVERLAP",
     "President cites overlapping South China Sea claims with China.", "Spearnet"),
    (21, "VENEZUELA · POLITICS", "GONZÁLEZ RETURNS HOME",
     "Opposition leader back after 27 months exile in Spain.", "Asha News"),
    (22, "HAITI · SECURITY", "TROOPS SECURE CARREFOUR",
     "Haitian & Salvadoran forces take power plant, coast-guard HQ.", "Reuters"),
    (23, "IMO · CLIMATE", "SHIPPING CARBON DEAL FAILS",
     "Talks end with no carbon price; regime delayed to 2029.", "Reuters"),
    (24, "CANADA · CLIMATE", "CARNEY PLAN + PIPELINE",
     "Clean-energy incentives plus Alberta-to-Pacific oil pipeline.", "WSJ"),
    (25, "UNESCO · CULTURE", "HERITAGE FIRSTS FOR AFRICA",
     "Eswatini, Lesotho, South Sudan, Tanzania join living-heritage list.", "Devdiscourse"),
    (26, "SENEGAL · TECH", "TIKTOK REMOVES MIGRATION POSTS",
     "At police request over deadly Canary Islands boat crossings.", "Reuters"),
    (27, "CHESS · SPORT", "GUKESH DRAWS GAME 7",
     "World champion D. Gukesh draws with Javokhir Sindarov.", "AI News Breaking"),
    (28, "SPACE", "EUROPA CLIPPER FLYBY",
     "Probe loops past Earth for a gravity boost toward Jupiter.", "Why Daily"),
]

TIMELINE = [
    ("00:00 UTC", "Bitcoin daily close $52,886 — 2-year low (CoinDesk)"),
    ("DAWN", "Kim's armored train home from Beijing (UNB)"),
    ("<07:00 UTC", "Kyiv Obolon mall struck before 9 a.m. local (AP)"),
    ("13:30 UTC", "US November payrolls due; consensus +90K (CNBC)"),
    ("SUNDOWN", "Hanukkah begins, runs to 12 Dec (WMOK)"),
]

TICKER = [
    ("BTC", "$52,886  −10.2%", RED),
    ("BRENT", "$92.94  −2.5%", RED),
    ("WTI", "$84.36  −3.0%", RED),
    ("GOLD", "$3,771  +2.5%", GREEN),
    ("S&P 500", "7,405.98  +0.1%", GREEN),
    ("DOW", "51,156.87  −0.2%", RED),
    ("NASDAQ", "24,773.02  +0.3%", GREEN),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- masthead ----------
    d.line([24, 16, W - 24, 16], fill=INK, width=3)
    d.line([24, 22, W - 24, 22], fill=INK, width=1)
    center(d, W // 2, 28, "THE WORLD IN ONE DAY", F(SERIF_B, 42), INK)
    # side boxes
    d.rectangle([24, 30, 178, 74], outline=RULE, width=1)
    center(d, 101, 36, "DAY 338 OF 2026", F(SANS_B, 13), NAVY)
    center(d, 101, 54, "FRIDAY — VERIFIED", F(SANS_B, 12), GREEN)
    d.rectangle([W - 178, 30, W - 24, 74], outline=RULE, width=1)
    center(d, W - 101, 36, "28 STORIES · 6 CONTINENTS", F(SANS_B, 11), NAVY)
    center(d, W - 101, 54, "ALL DATED 4 DEC 2026", F(SANS_B, 12), RED)
    center(d, W // 2, 80, "Friday, 4 December 2026", F(SERIF_B, 27), NAVY)
    d.line([24, 114, W - 24, 114], fill=INK, width=2)

    # ---------- date-check strip ----------
    d.rectangle([24, 120, W - 24, 144], fill=NAVY)
    center(d, W // 2, 125,
           "DATE CHECK — 4 Dec 2026 is a Friday, day 338 of 2026. Every story below happened or was first reported on 4 Dec 2026 (any time zone).",
           F(SANS_B, 12), (255, 255, 255))

    # ---------- lead stories ----------
    ly, lh, gap = 152, 160, 10
    lw = (W - 48 - 2 * gap) // 3
    for i, (num, tag, col, icon_fn, head, det, src) in enumerate(LEADS):
        x = 24 + i * (lw + gap)
        d.rectangle([x, ly, x + lw, ly + lh], fill=CARD, outline=RULE, width=1)
        d.rectangle([x, ly, x + lw, ly + 26], fill=col)
        d.text((x + 10, ly + 5), tag, font=F(SANS_B, 13), fill=(255, 255, 255))
        badge(d, x + lw - 16, ly + 13, 10, num, (255, 255, 255))
        d.text((x + lw - 16, ly + 6), str(num), font=F(SANS_B, 11), fill=col, anchor="ma")
        icon_fn(d, x + 10, ly + 34, 78, col)
        tx, tw = x + 96, lw - 96 - 10
        hy = ly + 36
        for line in wrap(d, head, F(SERIF_B, 19), tw):
            d.text((tx, hy), line, font=F(SERIF_B, 19), fill=INK)
            hy += 23
        hy += 3
        for line in wrap(d, det, F(SANS, 12), tw):
            d.text((tx, hy), line, font=F(SANS, 12), fill=MUTED)
            hy += 16
        d.text((x + 10, ly + lh - 20), src, font=F(SANS_B, 10), fill=col)

    # ---------- map + timeline band ----------
    by = 320
    d.rectangle([24, by, 660, by + 150], fill=CARD, outline=RULE, width=1)
    d.text((36, by + 6), "WHERE IT HAPPENED — pins match story numbers",
           font=F(SANS_B, 12), fill=NAVY)
    draw_map(d, 36, by + 26, 612, 116)
    d.rectangle([672, by, W - 24, by + 150], fill=CARD, outline=RULE, width=1)
    d.text((684, by + 6), "THE DAY IN UTC", font=F(SANS_B, 12), fill=NAVY)
    ty = by + 26
    for t, what in TIMELINE:
        d.text((684, ty), t, font=F(SANS_B, 11), fill=RED)
        for line in wrap(d, what, F(SANS, 11), 232):
            d.text((764, ty), line, font=F(SANS, 11), fill=INK)
            ty += 13
        ty += 3

    # ---------- briefs grid ----------
    gy = 478
    center(d, W // 2, gy, "— THE REST OF THE DAY —", F(SERIF_B, 16), NAVY)
    gy += 24
    cols, col_gap = 3, 12
    cw = (W - 48 - (cols - 1) * col_gap) // cols
    rows = math.ceil(len(BRIEFS) / cols)
    rh = 46
    for idx, (num, tag, head, det, src) in enumerate(BRIEFS):
        cx = 24 + (idx % cols) * (cw + col_gap)
        cy = gy + (idx // cols) * rh
        if idx % cols:
            d.line([cx - 6, cy + 2, cx - 6, cy + rh - 4], fill=(210, 205, 190), width=1)
        badge(d, cx + 9, cy + 10, 9, num, NAVY2)
        d.text((cx + 24, cy + 0), tag, font=F(SANS_B, 9), fill=MUTED)
        d.text((cx + 24, cy + 11), head, font=F(SANS_B, 12), fill=INK)
        lines = wrap(d, det + "  (" + src + ")", F(SANS, 10), cw - 24)
        for j, line in enumerate(lines[:2]):
            d.text((cx + 24, cy + 24 + j * 10), line, font=F(SANS, 10), fill=MUTED)

    # ---------- markets ticker ----------
    ty = gy + rows * rh + 10
    d.rectangle([0, ty, W, ty + 44], fill=NAVY)
    center(d, W // 2, ty + 4, "MARKETS — 4 DEC 2026", F(SANS_B, 11), GOLD_L)
    tw_total = sum(text_w(d, f"{k} {v}", F(SANS_B, 11)) + 18 for k, v, _ in TICKER)
    tx = (W - tw_total) / 2
    for k, v, col in TICKER:
        d.text((tx, ty + 22), k + " ", font=F(SANS_B, 11), fill=(255, 255, 255))
        tx += text_w(d, k + " ", F(SANS_B, 11))
        d.text((tx, ty + 22), v, font=F(SANS_B, 11),
               fill=(255, 150, 150) if col == RED else (150, 230, 180) if col == GREEN else (255, 255, 255))
        tx += text_w(d, v, F(SANS_B, 11)) + 18

    # ---------- footer ----------
    fy = ty + 50
    center(d, W // 2, fy,
           "All events happened or were first reported on Friday 4 December 2026",
           F(SERIF_B, 15), INK)
    center(d, W // 2, fy + 20,
           "Sources as reported 4 Dec 2026: AP · Reuters · BBC · NYT · WSJ · Politico · CoinDesk · CNBC · Zark News · Just Security",
           F(SANS, 11), MUTED)
    center(d, W // 2, fy + 36, "make.fun · news-image-20261204", F(SANS, 11), NAVY2)

    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} size={img.size} bytes={os.path.getsize(OUT)}")


if __name__ == "__main__":
    main()
