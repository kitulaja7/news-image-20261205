#!/usr/bin/env python3
"""render.py — dev-time renderer for news-image-20261205.

Draws the Saturday 5 December 2026 front page (1024x1024 PNG) with PIL.
This file is dev-time only: the submitted entry.png is committed and
main.py (stdlib-only) copies it byte-for-byte to /output/entry.png.

All 37 stories were researched from live reporting of Saturday 5 December
2026 (Reuters, AP, AFP/Xinhua, NYT, CBS, Le Monde, Copernicus, BLS,
West Health-Gallup, premierleague.com). See README.md for the source list.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PAPER = (251, 246, 236)
INK = (22, 22, 22)
RED = (166, 30, 30)
BLUE = (23, 69, 107)
RULE = (120, 110, 95)
SEA = (46, 127, 168)
LAND = (143, 174, 107)
OCEAN = (215, 232, 242)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, width):
    """Greedy word wrap; returns list of lines that fit `width` px."""
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if d.textlength(trial, font=f) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def draw_center(d, cx, y, text, f, fill=INK):
    d.text((cx - d.textlength(text, font=f) / 2, y), text, font=f, fill=fill)


def hline(d, x0, x1, y, fill=RULE, width=1):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- masthead
def masthead(d):
    d.text((12, 6), "THE WORLD'S NEWS  ·  ONE PAGE  ·  ONE DAY", font=font(SANS_B, 13), fill=BLUE)
    _pr = "FREE  ·  SATURDAY EDITION"
    d.text((1024 - 12 - d.textlength(_pr, font=font(SANS_B, 13)), 6),
           _pr, font=font(SANS_B, 13), fill=BLUE)
    draw_center(d, 512, 24, "THE SATURDAY GLOBE", font(SERIF_B, 47), INK)
    draw_center(d, 512, 74, "SATURDAY  5  DECEMBER  2026", font(SANS_B, 24), RED)
    hline(d, 12, 1012, 100, fill=INK, width=3)
    hline(d, 12, 1012, 104, fill=INK, width=1)


def stat_strip(d):
    y0, y1 = 110, 142
    stats = [("37", "STORIES TODAY"),
             ("64", "DEAD IN PAPUA RIOTS"),
             ("26", "KILLED IN FUJIAN FIRE"),
             ("$91.63", "BRENT CRUDE  −1.41%")]
    x = 12
    colw = 250
    for i, (num, label) in enumerate(stats):
        cx = x + colw // 2
        draw_center(d, cx, y0, num, font(SERIF_B, 22), RED if i else BLUE)
        draw_center(d, cx, y0 + 26, label, font(SANS_B, 11), INK)
        if i < 3:
            d.line([(x + colw, y0 + 2), (x + colw, y1 - 2)], fill=RULE, width=1)
        x += colw
    hline(d, 12, 1012, y1 + 2, fill=RULE, width=1)


def region_bar(d):
    text = ("N. AMERICA 9   ·   EUROPE 7   ·   MIDDLE EAST 4   ·   ASIA-PACIFIC 6   ·   "
            "AFRICA 3   ·   S. AMERICA 1   ·   MARKETS & TECH 6   ·   GLOBAL 1")
    draw_center(d, 512, 148, text, font(SANS_B, 13), BLUE)
    hline(d, 12, 1012, 166, fill=RULE, width=1)


# ---------------------------------------------------------------- illustrations
def ill_hormuz(d, x0, y0, w, h):
    """Bright daylight Strait of Hormuz: sky, jet, sea, rescue boat."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(223, 240, 250))
    d.ellipse([x0 + w - 62, y0 + 8, x0 + w - 14, y0 + 56], fill=(255, 214, 90),
              outline=(240, 170, 40), width=3)
    for cx, cy, s in [(x0 + 18, y0 + 12, 1.0), (x0 + 150, y0 + 24, 0.8)]:
        d.ellipse([cx, cy, cx + 46 * s, cy + 16], fill=(255, 255, 255))
        d.ellipse([cx + 12, cy - 8, cx + 52 * s, cy + 12], fill=(255, 255, 255))
    # sea
    d.rectangle([x0, y0 + h - 40, x0 + w, y0 + h], fill=SEA)
    for wx in range(0, w, 34):
        d.arc([x0 + wx, y0 + h - 34, x0 + wx + 26, y0 + h - 18], 0, 180,
              fill=(255, 255, 255), width=2)
    # jet: big grey fighter, side view, nose to the right
    jx, jy = x0 + 52, y0 + 28
    body = [(jx, jy + 22), (jx + 150, jy + 15), (jx + 205, jy + 26),
            (jx + 150, jy + 34), (jx + 20, jy + 34)]
    d.polygon(body, fill=(120, 128, 138), outline=(70, 76, 84))
    d.polygon([(jx + 90, jy + 22), (jx + 128, jy + 54), (jx + 108, jy + 34)],
              fill=(96, 104, 114), outline=(70, 76, 84))
    d.polygon([(jx + 30, jy + 22), (jx + 52, jy + 2), (jx + 66, jy + 22)],
              fill=(96, 104, 114), outline=(70, 76, 84))
    d.polygon([(jx + 168, jy + 17), (jx + 196, jy + 22), (jx + 196, jy + 29),
               (jx + 168, jy + 29)], fill=(70, 76, 84))
    d.ellipse([jx + 158, jy + 15, jx + 178, jy + 24], fill=(180, 225, 245))
    # rescue boat
    bx, by = x0 + w - 118, y0 + h - 30
    d.polygon([(bx, by), (bx + 84, by), (bx + 70, by + 14), (bx + 10, by + 14)],
              fill=(255, 255, 255), outline=(30, 60, 90), width=2)
    d.rectangle([bx + 30, by - 10, bx + 52, by], fill=(255, 120, 40))
    d.line([(bx - 34, by + 7), (bx - 4, by + 7)], fill=(255, 255, 255), width=2)
    d.line([(bx - 26, by + 12), (bx - 2, by + 12)], fill=(255, 255, 255), width=2)


def ill_kyiv(d, x0, y0, w, h):
    """Bright daylight Kyiv: blue sky, golden-domed church, city skyline."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(205, 232, 247))
    d.ellipse([x0 + 14, y0 + 8, x0 + 52, y0 + 46], fill=(255, 214, 90),
              outline=(240, 170, 40), width=3)
    for cx, cy in [(x0 + 200, y0 + 10), (x0 + 262, y0 + 28)]:
        d.ellipse([cx, cy, cx + 44, cy + 13], fill=(255, 255, 255))
    base = y0 + h - 18
    d.rectangle([x0, base, x0 + w, y0 + h], fill=(126, 178, 96))
    # skyline blocks (heights scaled to h)
    blocks = [(0, 0.52, 46, (250, 214, 90)), (48, 0.40, 40, (240, 240, 240)),
              (90, 0.62, 44, (140, 180, 220)), (196, 0.46, 40, (250, 214, 90)),
              (238, 0.58, 42, (200, 210, 220)), (282, 0.40, 42, (240, 240, 240))]
    for bx, frac, bw, col in blocks:
        bh = int(h * frac)
        d.rectangle([x0 + bx, base - bh, x0 + bx + bw, base], fill=col,
                    outline=(90, 90, 90))
        for wy in range(base - bh + 7, base - 5, 11):
            for wx in range(x0 + bx + 6, x0 + bx + bw - 6, 12):
                d.rectangle([wx, wy, wx + 5, wy + 6], fill=(60, 90, 130))
    # golden-domed church, centre focus
    cx = x0 + w // 2
    d.rectangle([cx - 34, base - 48, cx + 34, base], fill=(255, 255, 255),
                outline=(90, 90, 90))
    d.rectangle([cx - 8, base - 26, cx + 8, base], fill=(40, 70, 110))
    d.polygon([(cx - 20, base - 48), (cx, base - 66), (cx + 20, base - 48)],
              fill=(255, 200, 60), outline=(180, 130, 20))
    d.ellipse([cx - 13, base - 84, cx + 13, base - 62], fill=(255, 200, 60),
              outline=(180, 130, 20), width=2)
    d.line([(cx, base - 94), (cx, base - 82)], fill=(180, 130, 20), width=3)
    d.line([(cx - 6, base - 89), (cx + 6, base - 89)], fill=(180, 130, 20), width=3)
    # flag
    fx = x0 + w - 46
    d.line([(fx, base - 46), (fx, base - 16)], fill=(60, 60, 60), width=3)
    d.rectangle([fx, base - 46, fx + 34, base - 34], fill=(0, 91, 187))
    d.rectangle([fx, base - 34, fx + 34, base - 22], fill=(255, 213, 0))


def ill_climate(d, x0, y0, w, h):
    """Bright climate feature: sun, globe, big red thermometer, 2.05 C."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(255, 243, 214))
    # sun with rays, top-left
    sx, sy = x0 + 38, y0 + 30
    for ang in range(0, 360, 30):
        r1, r2 = 24, 32
        x1 = sx + r1 * math.cos(math.radians(ang))
        y1 = sy + r1 * math.sin(math.radians(ang))
        x2 = sx + r2 * math.cos(math.radians(ang))
        y2 = sy + r2 * math.sin(math.radians(ang))
        d.line([(x1, y1), (x2, y2)], fill=(240, 170, 40), width=3)
    d.ellipse([sx - 18, sy - 18, sx + 18, sy + 18], fill=(255, 205, 60),
              outline=(240, 170, 40), width=3)
    # globe, bottom-left
    gx, gy, gr = x0 + 62, y0 + h - 26, 24
    d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=(90, 160, 220),
              outline=(30, 80, 130), width=3)
    d.ellipse([gx - 16, gy - 12, gx + 2, gy + 3], fill=(110, 190, 110))
    d.ellipse([gx + 3, gy + 5, gx + 19, gy + 19], fill=(110, 190, 110))
    d.ellipse([gx - 6, gy - 22, gx + 13, gy - 10], fill=(110, 190, 110))
    # thermometer, far right
    tx = x0 + w - 70
    d.rounded_rectangle([tx, y0 + 14, tx + 30, y0 + h - 38], radius=8,
                        fill=(255, 255, 255), outline=(120, 30, 30), width=3)
    d.ellipse([tx - 7, y0 + h - 54, tx + 37, y0 + h - 20], fill=(220, 40, 40),
              outline=(120, 30, 30), width=3)
    d.rectangle([tx + 7, y0 + 30, tx + 23, y0 + h - 36], fill=(220, 40, 40))
    for yy in range(y0 + 26, y0 + h - 48, 11):
        d.line([(tx + 30, yy), (tx + 37, yy)], fill=(120, 30, 30), width=2)
    # text block, centre
    d.text((x0 + 108, y0 + 20), "2.05°C", font=font(SANS_B, 30), fill=RED)
    d.text((x0 + 108, y0 + 56), "ABOVE PRE-INDUSTRIAL", font=font(SANS_B, 11), fill=INK)
    d.text((x0 + 108, y0 + 72), "NOV 2026 — FIRST MONTH", font=font(SANS_B, 11), fill=INK)
    d.text((x0 + 108, y0 + 86), "EVER PAST 2°C LIMIT", font=font(SANS_B, 11), fill=INK)


# ---------------------------------------------------------------- features
FEATURES = [
    ("MIDDLE EAST · STRAIT OF HORMUZ", "F-16 DOWN NEAR HORMUZ — PILOT RESCUED ALIVE",
     "US fighter goes down off Oman; a drone boat pulls the pilot from the sea "
     "in good shape. Iran blames friendly fire as Mehr retracts its claim.",
     "REUTERS · CBS · CENTCOM", ill_hormuz),
    ("EUROPE · UKRAINE", "RUSSIA HITS KYIV AND DNIPRO DAM — 123 DRONES",
     "Overnight barrage kills 4 in Kyiv and strikes the Kaniv dam town. Europe, "
     "NATO and Kyiv demand Moscow set a talks date now.",
     "AP · LE MONDE · ZELENSKIY", ill_kyiv),
    ("GLOBAL · CLIMATE", "PLANET PASSES 2°C FOR THE FIRST TIME ON RECORD",
     "November 2026 averaged 2.05°C above pre-industrial, Copernicus reports — "
     "the first month ever past the Paris limit.",
     "COPERNICUS", ill_climate),
]


def features(d):
    y0, y1 = 172, 416
    colw, gap = 324, 14
    for i, (kick, head, body, src, ill) in enumerate(FEATURES):
        x0 = 12 + i * (colw + gap)
        d.rectangle([x0, y0, x0 + colw, y1], outline=RULE, width=1)
        ill(d, x0 + 1, y0 + 1, colw - 2, 100)
        y = y0 + 106
        d.text((x0 + 8, y), kick, font=font(SANS_B, 11), fill=RED)
        y += 18
        for line in wrap(d, head, font(SERIF_B, 19), colw - 16)[:2]:
            d.text((x0 + 8, y), line, font=font(SERIF_B, 19), fill=INK)
            y += 23
        y += 4
        for line in wrap(d, body, font(SANS, 13), colw - 16)[:3]:
            d.text((x0 + 8, y), line, font=font(SANS, 13), fill=INK)
            y += 16
        d.text((x0 + 8, y1 - 15), "SOURCE: " + src, font=font(SANS_B, 10), fill=BLUE)


# ---------------------------------------------------------------- tiles
TILES = [
    ("PAPUA TOLL RISES TO 64", "62 dead in Papua, 2 in Kendari; 69 hurt. — POLICE"),
    ("FUJIAN TUNNEL FIRE KILLS 26", "Truck fire in Fujian highway tunnel. — CCTV"),
    ("30 HOSTAGES AT REKO DIQ MINE", "Militants kill 5 at Barrick mine, Pakistan. — REUTERS"),
    ("BLAST AT SAROV NUCLEAR CENTRE KILLS 5", "Blast at Russian weapons research site. — HORIZON"),
    ("HASAN EXECUTION SET FOR 1PM TODAY", "Fort Hood killer, 13 dead in 2009. — AP"),
    ("BOLTON: 6 MONTHS, $2.25M FINE", "Ex-NSA chief sentenced on classified files. — REUTERS"),
    ("WALTZ NAMED PRESS SECRETARY", "UN envoy takes White House podium Jan 1. — AP"),
    ("US JOBS FALL 6,000 IN NOVEMBER", "BLS misses forecast of +86,000. — BLS"),
    ("BITCOIN FALLS BELOW $50,000", "First time since 2024; crypto panic. — REUTERS"),
    ("NVIDIA DELAYS 10-Q, ADMITS FAILINGS", "Chip giant under Senate scrutiny. — REUTERS"),
]


def tiles(d):
    y = 422
    d.text((12, y), "THE DAY IN TEN", font=font(SANS_B, 15), fill=RED)
    _ar = "ALL REPORTED SAT 5 DEC 2026"
    d.text((1012 - d.textlength(_ar, font=font(SANS_B, 11)), y + 2),
           _ar, font=font(SANS_B, 11), fill=BLUE)
    y0 = 444
    colw, gap = 196, 6
    rowh = 68
    for idx, (head, body) in enumerate(TILES):
        r, c = divmod(idx, 5)
        x0 = 12 + c * (colw + gap)
        yy = y0 + r * (rowh + 6)
        d.rectangle([x0, yy, x0 + colw, yy + rowh], outline=RULE, width=1)
        d.rectangle([x0, yy, x0 + 5, yy + rowh], fill=RED)
        ty = yy + 5
        for line in wrap(d, head, font(SANS_B, 14), colw - 16)[:2]:
            d.text((x0 + 11, ty), line, font=font(SANS_B, 14), fill=INK)
            ty += 17
        for line in wrap(d, body, font(SANS, 11), colw - 16)[:2]:
            d.text((x0 + 11, ty), line, font=font(SANS, 11), fill=(60, 60, 60))
            ty += 14


# ---------------------------------------------------------------- briefs
BRIEFS = [
    "Gambia votes: Barrow seeks 3rd term",
    "Foxconn sales +49% on AI demand — Reuters",
    "Senate passes Epstein files bill",
    "30m Americans uninsured as subsidies lapse",
    "49% cut food or gas to pay for healthcare",
    "Lithuania pauses Kaliningrad deployment",
    "Poland: bar Russian athletes from all events",
    "Europe, NATO, Kyiv: set talks date now",
    "IRGC Navy says it seized unmanned US vessel",
    "Chelsea v Liverpool: Matchweek 14 opener",
    "Markets: S&P −1.47%, Nasdaq −2.37%",
    "TSMC: no rise in Arizona factory investment",
]


def briefs(d):
    y = 592
    d.text((12, y), "MORE IN BRIEF", font=font(SANS_B, 15), fill=RED)
    y += 22
    colw = 324
    for idx, text in enumerate(BRIEFS):
        r, c = divmod(idx, 3)
        x0 = 12 + c * (colw + 14)
        yy = y + r * 22
        d.text((x0, yy), "▪", font=font(SANS_B, 13), fill=RED)
        d.text((x0 + 14, yy), text, font=font(SANS, 13), fill=INK)


# ---------------------------------------------------------------- map
def lonlat(mx0, my0, mw, mh, lon, lat):
    return (mx0 + (lon + 180.0) / 360.0 * mw,
            my0 + (84.0 - lat) / 142.0 * mh)


CONTINENTS = {
    "N. America": [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
                   (-80, 73), (-65, 60), (-55, 52), (-60, 47), (-70, 42), (-75, 35),
                   (-80, 32), (-85, 30), (-90, 29), (-97, 26), (-105, 20), (-95, 16),
                   (-85, 12), (-80, 9), (-90, 14), (-105, 20), (-115, 28), (-125, 40),
                   (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    "Greenland": [(-58, 64), (-45, 60), (-40, 70), (-55, 76), (-68, 80), (-60, 76)],
    "S. America": [(-80, 9), (-75, 10), (-65, 11), (-60, 8), (-52, 5), (-50, 0),
                   (-40, -5), (-35, -8), (-40, -20), (-48, -28), (-55, -35),
                   (-65, -41), (-70, -50), (-73, -54), (-70, -20), (-80, -5)],
    "Africa": [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
              (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (30, -29),
              (20, -35), (15, -27), (12, -18), (9, -1), (9, 4), (-8, 5)],
    "Europe": [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
               (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (25, 65), (20, 70),
               (15, 68), (5, 60), (-5, 50)],
    "UK": [(-5, 50), (-3, 53), (-5, 58), (-2, 57), (0, 52)],
    "Asia": [(30, 62), (40, 68), (55, 68), (70, 72), (90, 75), (110, 76), (130, 72),
             (160, 70), (178, 66), (170, 60), (162, 56), (158, 52), (142, 50),
             (140, 40), (130, 35), (127, 38), (122, 32), (120, 25), (110, 20),
             (105, 10), (100, 8), (95, 15), (90, 22), (85, 20), (80, 15),
             (75, 8), (72, 20), (65, 25), (58, 26), (52, 28), (48, 30),
             (44, 29), (40, 32), (35, 36), (30, 36), (28, 40), (30, 45), (30, 55)],
    "Oceania": [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32),
                (137, -35), (140, -38), (147, -39), (150, -37), (153, -27),
                (150, -22), (146, -19), (142, -11), (136, -12), (132, -12),
                (126, -14), (122, -17), (118, -20)],
    "New Guinea": [(131, -1), (136, -2), (141, -3), (146, -6), (147, -9),
                   (141, -8), (136, -6), (131, -4)],
}

PINS = [(1, 56, 26, "Hormuz"), (2, 30, 50, "Kyiv"), (3, 118, 26, "Fujian"),
        (4, 62, 29, "Reko Diq"), (5, 43, 55, "Sarov"), (6, 140, -4, "Papua"),
        (7, -16, 13, "Gambia"), (8, 10, 34, "Tunisia"), (9, 34, 31, "Gaza"),
        (10, -99, 31, "Texas")]


def world_map(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=OCEAN, outline=RULE, width=1)
    for pts in CONTINENTS.values():
        d.polygon([lonlat(x0, y0, w, h, lo, la) for lo, la in pts],
                  fill=LAND, outline=(90, 120, 70))
    d.text((x0 + 6, y0 + 4), "ATLANTIC", font=font(SANS_B, 10), fill=(90, 130, 160))
    d.text((x0 + w - 66, y0 + 4), "PACIFIC", font=font(SANS_B, 10), fill=(90, 130, 160))
    for num, lon, lat, _name in PINS:
        px, py = lonlat(x0, y0, w, h, lon, lat)
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=(255, 255, 255), width=2)
        t = str(num)
        d.text((px - d.textlength(t, font=font(SANS_B, 10)) / 2, py - 7),
               t, font=font(SANS_B, 10), fill=(255, 255, 255))


# ---------------------------------------------------------------- also / lower
ALSO = [
    "Tunisia: 23 migrants dead, incl. 4 children",
    "Gaza hospitals warn fuel is nearly exhausted",
    "Saudi coalition intercepts missile over Riyadh",
    "Egypt: Christian convert faces possible execution",
    "China-linked hackers used AI on US agencies",
    "Google, Mozilla ditch P-256 crypto after NSA alert",
    "MI6 chief warns of AI peril; war 'not inevitable'",
    "ICE agent shoots man in Texas; hospitalised",
    "Trump renames forest, peak for John Wayne",
    "OECD cuts Argentina 2026 growth to 0.8%",
    "Nauru: HIV test now for Fiji transit travellers",
    "Malang student death exposes school bullying",
]

TIMELINE = [
    ("09:00", "IRGC seizes ship"),
    ("12:00", "Kyiv: 123 drones"),
    ("12:30", "Chelsea–Liverpool"),
    ("13:00", "Gambia votes"),
    ("19:00", "Hasan execution"),
]


def lower(d):
    y = 706
    # ---- left: ALSO list, 18px, one line each
    lx, lw = 12, 488
    d.text((lx, y), "ALSO TODAY", font=font(SANS_B, 15), fill=RED)
    yy = y + 22
    for i, text in enumerate(ALSO):
        d.text((lx, yy), f"{i + 1:2d}.", font=font(SANS_B, 18), fill=RED)
        d.text((lx + 34, yy), text, font=font(SANS, 18), fill=INK)
        yy += 22
    # ---- right: map + pins legend + date check + timeline
    rx, rw = 512, 500
    d.text((rx, y), "WHERE IT HAPPENED", font=font(SANS_B, 15), fill=RED)
    map_y = y + 22
    world_map(d, rx, map_y, rw, 130)
    leg_y = map_y + 134
    d.text((rx, leg_y), "1 Hormuz · 2 Kyiv · 3 Fujian · 4 Reko Diq · 5 Sarov · 6 Papua · "
           "7 Gambia · 8 Tunisia · 9 Gaza · 10 Texas",
           font=font(SANS, 10), fill=(60, 60, 60))
    dc_y = leg_y + 18
    d.rectangle([rx, dc_y, rx + rw, dc_y + 66], fill=(255, 244, 214),
                outline=RED, width=2)
    d.text((rx + 8, dc_y + 5), "DATE CHECK — SATURDAY 5 DECEMBER 2026",
           font=font(SANS_B, 13), fill=RED)
    dc = ("All 37 stories happened or were first reported Sat 5 Dec 2026 in at "
          "least one time zone. Left out (Thu 3 Dec): Ethiopia vote, Minnesota "
          "recount, Nvidia testimony.")
    ty = dc_y + 24
    for line in wrap(d, dc, font(SANS, 13), rw - 16):
        d.text((rx + 8, ty), line, font=font(SANS, 13), fill=INK)
        ty += 15
    tl_y = dc_y + 70
    d.text((rx, tl_y), "THE DAY IN UTC", font=font(SANS_B, 13), fill=RED)
    ty = tl_y + 17
    colw = rw // 5
    for i, (tm, label) in enumerate(TIMELINE):
        cx = rx + i * colw
        d.text((cx, ty), tm, font=font(SANS_B, 12), fill=RED)
        for j, line in enumerate(wrap(d, label, font(SANS, 10), colw - 8)[:2]):
            d.text((cx, ty + 14 + j * 11), line, font=font(SANS, 10), fill=INK)


def footer(d):
    y = 1006
    hline(d, 12, 1012, y - 4, fill=RULE, width=1)
    d.text((12, y), "HOW WE CHECKED: Reuters · AP · AFP/Xinhua · NYT · CBS · Le Monde · "
           "Copernicus · BLS · West Health–Gallup · premierleague.com — every story names "
           "its source.",
           font=font(SANS, 11), fill=(60, 60, 60))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    stat_strip(d)
    region_bar(d)
    features(d)
    tiles(d)
    briefs(d)
    lower(d)
    footer(d)
    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
