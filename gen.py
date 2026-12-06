#!/usr/bin/env python3
"""Render the 5 December 2026 world front page as entry.png (1024x1024)."""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FD = "/usr/share/fonts/truetype/dejavu/"
CREAM = (239, 230, 207)
PAPER = (250, 246, 234)
INK = (24, 28, 34)
NAVY = (15, 36, 50)
TEAL = (18, 74, 82)
RED = (179, 35, 27)
GOLD = (201, 154, 52)
MUTED = (96, 92, 82)
GREEN = (27, 122, 62)
AMBER = (176, 106, 12)
PURPLE = (112, 44, 128)
STATUS = {"CONFIRMED": GREEN, "REPORTED": AMBER, "CLAIM": PURPLE}


def font(name, size):
    return ImageFont.truetype(FD + name, size)


SANS = "DejaVuSans.ttf"
BOLD = "DejaVuSans-Bold.ttf"
SERIF = "DejaVuSerif-Bold.ttf"


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, width, leading, max_lines=3):
    x, y = xy
    for line in wrap(draw, text, fnt, width)[:max_lines]:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def pill(draw, x, y, label):
    fnt = font(BOLD, 9)
    w = int(draw.textlength(label, font=fnt)) + 12
    draw.rounded_rectangle([x, y, x + w, y + 15], 7, fill=STATUS[label])
    draw.text((x + 6, y + 2), label, font=fnt, fill=(255, 255, 255))
    return x + w


def scene(base_draw, box, kind):
    bx0, by0, bx1, by1 = box
    w, h = bx1 - bx0, by1 - by0
    layer = Image.new("RGB", (w, h), (200, 200, 200))
    draw = ImageDraw.Draw(layer)
    x0, y0, x1, y1 = 0, 0, w, h
    skies = {"ballot": (246, 199, 110), "barrage": (52, 64, 92),
             "columns": (196, 214, 224), "tunnel": (70, 52, 48),
             "missile": (240, 178, 120), "mine": (214, 186, 140),
             "jet": (150, 196, 220), "podium": (178, 198, 220),
             "power": (90, 96, 130), "lab": (200, 210, 196),
             "coin": (52, 58, 84), "forum": (222, 206, 170),
             "tanker": (140, 190, 205)}
    draw.rectangle(box, fill=skies.get(kind, (200, 200, 200)))
    ground = y1 - max(8, h // 5)
    draw.rectangle([x0, ground, x1, y1], fill=(70, 66, 58))
    cx = (x0 + x1) // 2
    if kind == "ballot":
        draw.rectangle([cx - 40, ground - 38, cx + 40, ground], fill=(120, 72, 30))
        draw.rectangle([cx - 45, ground - 45, cx + 45, ground - 36], fill=(84, 48, 20))
        draw.rectangle([cx - 40, ground - 24, cx + 40, ground - 18], fill=(160, 104, 48))
        for i, dx in enumerate((-44, -18, 8, 34)):
            draw.ellipse([cx + dx, y0 + 8 + (i % 2) * 9, cx + dx + 13, y0 + 21 + (i % 2) * 9],
                         fill=[RED, TEAL, GOLD, GREEN][i])
    elif kind == "barrage":
        for i in range(6):
            bx = x0 + 12 + i * (w - 24) // 6
            bh = 18 + (i * 13) % 26
            draw.rectangle([bx, ground - bh, bx + 20, ground], fill=(30, 34, 48))
            for wy in range(ground - bh + 5, ground - 4, 8):
                draw.rectangle([bx + 4, wy, bx + 8, wy + 4], fill=(250, 214, 110))
        for i in range(4):
            sx, sy = x0 + 20 + i * w // 4, y0 + 6
            draw.line([sx, sy, sx + 34, sy + 26], fill=(255, 170, 80), width=3)
            draw.ellipse([sx + 32, sy + 24, sx + 40, sy + 32], fill=(255, 120, 50))
    elif kind == "columns":
        draw.polygon([(cx - 62, y0 + 16), (cx, y0 + 4), (cx + 62, y0 + 16)], fill=(240, 238, 228))
        for i in range(5):
            bx = cx - 52 + i * 24
            draw.rectangle([bx, y0 + 18, bx + 11, ground - 6], fill=(244, 242, 234))
        draw.rectangle([cx - 64, ground - 6, cx + 64, ground], fill=(220, 216, 204))
        draw.line([cx + 70, y0 + 6, cx + 70, ground], fill=INK, width=2)
        draw.rectangle([cx + 70, y0 + 6, cx + 94, y0 + 16], fill=RED)
    elif kind == "tunnel":
        draw.pieslice([cx - 70, y0 + 2, cx + 70, ground + 46], 180, 360, fill=(96, 88, 82))
        draw.pieslice([cx - 48, y0 + 14, cx + 48, ground + 40], 180, 360, fill=(28, 24, 24))
        for i, dx in enumerate((-30, -8, 14, 32)):
            draw.polygon([(cx + dx, ground), (cx + dx + 9, ground - 26 - i * 4),
                          (cx + dx + 18, ground)], fill=(240, 110, 30))
            draw.polygon([(cx + dx + 5, ground), (cx + dx + 10, ground - 15),
                          (cx + dx + 15, ground)], fill=(250, 196, 60))
    elif kind == "missile":
        for i in range(3):
            bx = x0 + 16 + i * (w // 3)
            draw.rectangle([bx, ground - 30 - i * 8, bx + 30, ground], fill=(150, 118, 92))
        draw.arc([x0 + 18, y0 - 26, x1 - 18, ground + 30], 200, 330, fill=RED, width=3)
        draw.polygon([(cx + 30, y0 + 12), (cx + 52, y0 + 22), (cx + 28, y0 + 26)], fill=INK)
        draw.ellipse([cx - 8, y0 + 16, cx + 14, y0 + 38], fill=(250, 170, 60))
    elif kind == "mine":
        draw.polygon([(x0 + 8, ground), (cx - 30, y0 + 10), (cx + 26, ground)], fill=(146, 112, 78))
        draw.polygon([(cx - 6, ground), (cx + 52, y0 + 18), (x1 - 8, ground)], fill=(120, 92, 64))
        draw.rectangle([cx - 16, ground - 26, cx + 16, ground], fill=(40, 34, 30))
        draw.line([cx - 58, ground, cx - 58, y0 + 14], fill=INK, width=3)
        draw.line([cx - 58, y0 + 14, cx - 20, y0 + 14], fill=INK, width=3)
    elif kind == "jet":
        draw.rectangle([x0, ground - 4, x1, y1], fill=(44, 104, 140))
        draw.polygon([(cx - 58, y0 + 30), (cx + 40, y0 + 18), (cx + 62, y0 + 26),
                      (cx + 6, y0 + 34), (cx - 30, y0 + 44)], fill=(238, 240, 242))
        draw.polygon([(cx - 6, y0 + 30), (cx - 34, y0 + 48), (cx - 14, y0 + 48)], fill=(200, 206, 212))
        draw.line([cx - 58, y0 + 30, x0 + 10, y0 + 12], fill=(255, 255, 255), width=3)
        draw.ellipse([cx + 34, ground - 12, cx + 58, ground + 2], fill=(240, 140, 40))
    elif kind == "podium":
        draw.rectangle([cx - 34, ground - 30, cx + 34, ground], fill=(96, 64, 40))
        draw.rectangle([cx - 42, ground - 38, cx + 42, ground - 28], fill=(70, 46, 28))
        draw.ellipse([cx - 11, y0 + 2, cx + 11, y0 + 24], fill=(232, 190, 150))
        draw.rectangle([cx - 16, y0 + 22, cx + 16, max(y0 + 24, ground - 30)],
                       fill=(36, 44, 72))
        draw.line([cx + 20, ground - 36, cx + 34, y0 + 22], fill=INK, width=3)
        draw.ellipse([cx + 30, y0 + 16, cx + 40, y0 + 26], fill=INK)
    elif kind == "power":
        for dx in (-52, 0, 52):
            px = cx + dx
            draw.line([px, ground, px, y0 + 12], fill=(34, 36, 48), width=4)
            draw.line([px - 20, y0 + 18, px + 20, y0 + 18], fill=(34, 36, 48), width=3)
            draw.line([px - 14, y0 + 30, px + 14, y0 + 30], fill=(34, 36, 48), width=3)
        draw.arc([x0 + 6, y0 + 2, x1 - 6, y0 + 44], 15, 165, fill=(250, 214, 110), width=2)
        draw.polygon([(cx + 66, y0 + 8), (cx + 54, y0 + 30), (cx + 64, y0 + 30),
                      (cx + 52, y0 + 48)], fill=(250, 200, 40))
    elif kind == "lab":
        draw.rectangle([cx - 56, ground - 42, cx + 56, ground], fill=(226, 228, 220))
        for i in range(4):
            for j in range(2):
                draw.rectangle([cx - 46 + i * 26, ground - 34 + j * 18,
                                cx - 32 + i * 26, ground - 22 + j * 18], fill=(120, 150, 160))
        draw.ellipse([cx + 30, y0 + 2, cx + 66, y0 + 30], fill=(150, 148, 142))
        draw.ellipse([cx + 44, y0 - 4, cx + 84, y0 + 22], fill=(172, 170, 164))
    elif kind == "coin":
        pts = [(x0 + 14, y0 + 16), (cx - 40, y0 + 26), (cx - 6, y0 + 20),
               (cx + 26, ground - 12), (x1 - 16, ground - 4)]
        draw.line(pts, fill=(250, 120, 90), width=4)
        draw.ellipse([cx - 19, y0 + 3, cx + 19, y0 + 41], fill=(247, 178, 40),
                     outline=(196, 128, 20), width=3)
        draw.text((cx, y0 + 22), "B", font=font(BOLD, 26), fill=(120, 76, 8),
                  anchor="mm")
    elif kind == "forum":
        draw.pieslice([cx - 52, y0 + 4, cx + 52, ground + 30], 180, 360, fill=(240, 234, 214))
        draw.rectangle([cx - 66, ground - 26, cx + 66, ground], fill=(228, 218, 190))
        for i in range(5):
            bx = cx - 54 + i * 24
            draw.rectangle([bx, ground - 24, bx + 9, ground], fill=(250, 246, 230))
        draw.line([cx, y0 + 2, cx, y0 - 8], fill=INK, width=2)
    elif kind == "tanker":
        draw.rectangle([x0, ground - 6, x1, y1], fill=(44, 104, 140))
        draw.polygon([(cx - 72, ground - 8), (cx + 72, ground - 8),
                      (cx + 56, ground + 6), (cx - 54, ground + 6)], fill=(52, 58, 66))
        draw.rectangle([cx - 60, ground - 24, cx + 30, ground - 8], fill=(178, 60, 44))
        draw.rectangle([cx + 38, ground - 40, cx + 60, ground - 8], fill=(236, 238, 240))
        draw.polygon([(cx - 20, ground - 24), (cx - 8, ground - 52),
                      (cx + 4, ground - 24)], fill=(240, 110, 30))
    base_draw._image.paste(layer, (bx0, by0))


# num, kicker, headline, deck, status, source, scene, why
HEROES = [
    (1, "AMERICAS · JUSTICE", "Fort Hood execution set for 1pm CST",
     "Hasan firing squad scheduled; first US military execution since 1961. He killed 13 in 2009.",
     "CONFIRMED", "US Army", "columns", "WHY: a 65-year first, scheduled, not yet carried out."),
    (2, "AFRICA · ELECTION", "Gambia votes as Barrow seeks third term",
     "1.15M voters, 7 candidates, marbles dropped into drums; results due Sunday.",
     "CONFIRMED", "IEC", "ballot", "WHY: no term limit tests post-Jammeh democracy."),
    (3, "EUROPE · WAR", "Russian barrage hits Kyiv and Kaniv",
     "123 drones and 25 cruise missiles overnight; 4 killed in Kyiv and Kaniv.",
     "CONFIRMED", "Ukrainian officials", "barrage", "WHY: grid strikes widen into all-day power cuts."),
]
CARDS = [
    (4, "ASIA · DISASTER", "Fujian tunnel truck fire kills 26",
     "Blaze inside a road tunnel leaves 26 dead, officials confirm.",
     "CONFIRMED", "Officials", "tunnel"),
    (5, "MIDDLE EAST · MISSILES", "Missile downed over Riyadh, third night",
     "Houthi missile intercepted over the capital for a third night.",
     "REPORTED", "Saudi reports", "missile"),
    (6, "ASIA · ATTACK", "Reko Diq mine attack: 5 dead",
     "About 24-30 hostages incl. foreigners; 950+ people secured.",
     "REPORTED", "Mine reports", "mine"),
    (7, "MIDDLE EAST · HORMUZ", "US F-16 down near Hormuz",
     "Pilot ejected off Oman, rescued by drone boat; cause disputed.",
     "CLAIM", "Iran / US claims", "jet"),
    (8, "AMERICAS · WHITE HOUSE", "Waltz named press secretary",
     "Waltz reported as the new White House press secretary.",
     "REPORTED", "US reports", "podium"),
    (9, "EUROPE · ENERGY", "Ukraine faces all-day power cuts",
     "Grid strikes force all-day outages across Ukraine.",
     "CONFIRMED", "Grid operator", "power"),
    (10, "EUROPE · RUSSIA", "Sarov explosion kills five",
     "Blast at Sarov reported; radiation levels said to be normal.",
     "REPORTED", "Russian reports", "lab"),
    (11, "MARKETS · CRYPTO", "Bitcoin slips below $50k",
     "Intraday range about $41-45k amid quantum and AI encryption fears.",
     "REPORTED", "Market data", "coin"),
    (12, "MIDDLE EAST · DIPLOMACY", "Doha Forum opens on Iran stalemate",
     "Araghchi attends as the Iran-US deadlock dominates talks.",
     "REPORTED", "Forum reports", "forum"),
    (13, "MIDDLE EAST · SHIPPING", "Tankers hit off Fujairah",
     "Tankers reported hit and on fire off the UAE near Hormuz.",
     "REPORTED", "Shipping reports", "tanker"),
]
ALSO = [
    (14, "Farasan pier hit, limited damage", "REPORTED", "Wire reports"),
    (15, "Kaniv dam hit claim; traffic closed", "CLAIM", "Local reports"),
    (16, "F-16 pilot rescued by drone boat", "CLAIM", "Iran / US claims"),
    (17, "Cause disputed: friendly fire vs SAM", "CLAIM", "Iran / US"),
    (18, "Hezbollah Qassem protest campaign", "REPORTED", "Lebanon reports"),
    (19, "Artex hack claim; China denies", "CLAIM", "Artex / Beijing"),
    (20, "Gambia: marbles, drums, 7 candidates", "CONFIRMED", "Election commission"),
    (21, "Barrow bid tests no-term-limit rule", "CONFIRMED", "Reuters"),
    (22, "1.15M registered voters in Gambia", "CONFIRMED", "Election commission"),
    (23, "123 drones + 25 cruise missiles", "CONFIRMED", "Kyiv officials"),
    (24, "Four killed in Kyiv and Kaniv", "CONFIRMED", "Officials"),
    (25, "Reko hostages include foreigners", "REPORTED", "Mine reports"),
    (26, "950+ secured after Reko Diq attack", "REPORTED", "Mine reports"),
    (27, "Sarov radiation reported normal", "REPORTED", "Russian reports"),
    (28, "Araghchi at Doha amid US deadlock", "REPORTED", "Forum reports"),
    (29, "Quantum fears weigh on Bitcoin", "REPORTED", "Market data"),
    (30, "First US execution since 1961 set", "CONFIRMED", "US Army"),
    (31, "Hasan killed 13 at Fort Hood in 2009", "CONFIRMED", "Court record"),
]
KPIS = [("26", "FUJIAN TUNNEL DEAD"), ("1.15M", "GAMBIA VOTERS"),
        ("3rd", "NIGHT OVER RIYADH"), ("123", "DRONES ON UKRAINE"),
        ("1961", "LAST US EXECUTION"), ("4", "KILLED KYIV/KANIV"),
        ("5+~30", "REKO DEAD/HOSTAGES")]


def card_frame(draw, box, fill=PAPER):
    draw.rectangle(box, fill=fill, outline=(176, 164, 138), width=1)


def hero(draw, box, item):
    num, kicker, head, deck, status, source, kind, why = item
    x0, y0, x1, y1 = box
    card_frame(draw, box)
    scene(draw, (x0 + 1, y0 + 1, x1 - 1, y0 + 66), kind)
    draw.ellipse([x0 + 8, y0 + 8, x0 + 34, y0 + 34], fill=RED)
    draw.text((x0 + 21, y0 + 21), str(num), font=font(BOLD, 15),
              fill=(255, 255, 255), anchor="mm")
    y = y0 + 72
    draw.text((x0 + 10, y), kicker, font=font(BOLD, 10), fill=TEAL)
    pill(draw, x1 - 92, y - 2, status)
    y = text_block(draw, (x0 + 10, y + 16), head, font(BOLD, 20), INK,
                   x1 - x0 - 20, 23, 2)
    y = text_block(draw, (x0 + 10, y + 2), deck, font(SANS, 12), (52, 54, 58),
                   x1 - x0 - 20, 15, 2)
    draw.text((x0 + 10, y1 - 18), why, font=font(BOLD, 10.5), fill=RED)
    kw = draw.textlength(kicker, font=font(BOLD, 10))
    draw.text((x0 + 16 + kw, y0 + 72), "· " + source, font=font(SANS, 9.5),
              fill=MUTED)


def small_card(draw, box, item):
    num, kicker, head, deck, status, source, kind = item
    x0, y0, x1, y1 = box
    card_frame(draw, box)
    scene(draw, (x0 + 1, y0 + 1, x1 - 1, y0 + 44), kind)
    draw.ellipse([x0 + 6, y0 + 6, x0 + 26, y0 + 26], fill=NAVY)
    draw.text((x0 + 16, y0 + 16), str(num), font=font(BOLD, 11),
              fill=(255, 255, 255), anchor="mm")
    y = y0 + 48
    draw.text((x0 + 8, y), kicker, font=font(BOLD, 8.5), fill=TEAL)
    y = text_block(draw, (x0 + 8, y + 12), head, font(BOLD, 14), INK,
                   x1 - x0 - 16, 16, 2)
    y = text_block(draw, (x0 + 8, y + 1), deck, font(SANS, 10.5),
                   (52, 54, 58), x1 - x0 - 16, 13, 3)
    px = pill(draw, x0 + 8, y1 - 20, status)
    draw.text((px + 5, y1 - 17), source, font=font(SANS, 8.5), fill=MUTED)


LAND = [
    [(0.03, 0.32), (0.09, 0.17), (0.20, 0.09), (0.30, 0.14), (0.29, 0.27),
     (0.24, 0.36), (0.20, 0.45), (0.15, 0.41), (0.09, 0.43), (0.04, 0.38)],
    [(0.20, 0.53), (0.27, 0.51), (0.30, 0.61), (0.27, 0.79), (0.23, 0.91),
     (0.20, 0.75), (0.18, 0.61)],
    [(0.43, 0.40), (0.48, 0.35), (0.56, 0.36), (0.61, 0.44), (0.59, 0.58),
     (0.55, 0.74), (0.51, 0.83), (0.47, 0.72), (0.44, 0.57), (0.42, 0.47)],
    [(0.45, 0.31), (0.48, 0.20), (0.53, 0.14), (0.58, 0.15), (0.60, 0.27),
     (0.55, 0.35), (0.47, 0.37)],
    [(0.60, 0.18), (0.72, 0.09), (0.88, 0.11), (0.96, 0.24), (0.90, 0.36),
     (0.85, 0.44), (0.79, 0.55), (0.75, 0.46), (0.70, 0.56), (0.67, 0.44),
     (0.63, 0.50), (0.60, 0.40), (0.58, 0.30)],
    [(0.82, 0.67), (0.92, 0.65), (0.94, 0.77), (0.86, 0.83), (0.80, 0.77)],
]
PINS = [(1, 0.165, 0.37), (2, 0.425, 0.48), (3, 0.558, 0.245), (4, 0.848, 0.40),
        (5, 0.602, 0.455), (6, 0.692, 0.395), (7, 0.662, 0.475), (8, 0.238, 0.32),
        (9, 0.585, 0.30), (10, 0.632, 0.21), (12, 0.632, 0.52),
        (13, 0.688, 0.44), (14, 0.578, 0.545), (15, 0.54, 0.30),
        (18, 0.572, 0.375), (19, 0.805, 0.34)]


def world_map(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(206, 222, 226), outline=(150, 160, 150), width=1)
    draw.text((x0 + 10, y0 + 7), "WHERE IT HAPPENED · PINS = STORY NUMBERS",
              font=font(BOLD, 10), fill=NAVY)
    mx0, my0, mx1, my1 = x0 + 8, y0 + 26, x1 - 8, y1 - 8
    for poly in LAND:
        pts = [(mx0 + fx * (mx1 - mx0), my0 + fy * (my1 - my0)) for fx, fy in poly]
        draw.polygon(pts, fill=(150, 172, 128), outline=(104, 128, 92))
    for fx, fy in [(0.78, 0.58), (0.83, 0.60), (0.88, 0.58)]:
        cx, cy = mx0 + fx * (mx1 - mx0), my0 + fy * (my1 - my0)
        draw.ellipse([cx - 12, cy - 5, cx + 12, cy + 5], fill=(150, 172, 128))
    for num, fx, fy in PINS:
        cx, cy = mx0 + fx * (mx1 - mx0), my0 + fy * (my1 - my0)
        draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED,
                     outline=(255, 255, 255), width=1)
        draw.text((cx, cy), str(num), font=font(BOLD, 9 if num < 10 else 8),
                  fill=(255, 255, 255), anchor="mm")


def also_panel(draw, box):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=NAVY)
    draw.text((x0 + 12, y0 + 7), "ALSO ON 5 DECEMBER", font=font(BOLD, 13),
              fill=(255, 255, 255))
    draw.text((x1 - 12, y0 + 9), "14-31 · SOURCE AT RIGHT",
              font=font(BOLD, 9), fill=GOLD, anchor="ra")
    col_w = (x1 - x0 - 24) // 2
    for i, (num, head, status, source) in enumerate(ALSO):
        col, row = divmod(i, 9)
        x = x0 + 12 + col * col_w
        y = y0 + 30 + row * 24
        draw.rectangle([x, y, x + 24, y + 15], fill=RED)
        draw.text((x + 12, y + 7), str(num), font=font(BOLD, 9),
                  fill=(255, 255, 255), anchor="mm")
        draw.ellipse([x + 29, y + 4, x + 37, y + 12], fill=STATUS[status])
        lines = wrap(draw, head, font(BOLD, 10.5), col_w - 48)
        draw.text((x + 41, y), lines[0], font=font(BOLD, 10.5),
                  fill=(246, 242, 230))
        draw.text((x + 41, y + 13), source + " · " + status,
                  font=font(SANS, 8.5), fill=(196, 204, 214))


def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.text((20, 14), "THE WORLD IN ONE PAGE · DAILY FRONT PAGE",
           font=font(BOLD, 12), fill=GOLD)
    d.text((18, 34), "Saturday 5 December 2026", font=font(SERIF, 52),
           fill=(250, 246, 234))
    d.text((W - 20, 20), "31 STORIES", font=font(BOLD, 17), fill=(255, 255, 255),
           anchor="ra")
    d.text((W - 20, 44), "13 SCENES · 6 REGIONS", font=font(BOLD, 12),
           fill=GOLD, anchor="ra")
    d.text((W - 20, 66), "status on every story", font=font(SANS, 11),
           fill=(200, 210, 220), anchor="ra")
    d.rectangle([0, 116, W, 140], fill=RED)
    d.text((W // 2, 128), "KYIV BARRAGE · GAMBIA VOTES · FORT HOOD SET · "
           "HORMUZ F-16 DOWN · FUJIAN FIRE KILLS 26",
           font=font(BOLD, 14), fill=(255, 255, 255), anchor="mm")
    x = 14
    for value, label in KPIS:
        d.rectangle([x, 144, x + 137, 192], fill=PAPER,
                    outline=(176, 164, 138), width=1)
        d.text((x + 68, 158), value, font=font(BOLD, 21), fill=NAVY, anchor="mm")
        d.text((x + 68, 178), label, font=font(BOLD, 8.5), fill=MUTED,
               anchor="mm")
        x += 143
    widths = [348, 318, 318]
    x = 14
    for item, wdt in zip(HEROES, widths):
        hero(d, (x, 196, x + wdt, 388), item)
        x += wdt + 6
    for row in range(2):
        for col in range(5):
            x = 14 + col * 200
            y = 392 + row * 142
            small_card(d, (x, y, x + 194, y + 136), CARDS[row * 5 + col])
    world_map(d, (14, 674, 444, 926))
    also_panel(d, (450, 674, 1010, 926))
    d.rectangle([14, 930, 1010, 976], fill=(255, 250, 230),
                outline=GOLD, width=2)
    d.text((26, 945), "DATE CHECK", font=font(BOLD, 14), fill=RED)
    d.text((148, 936), "Bolton 6-month sentence, US jobs -6,000 (Nov) and Tunisia "
           "migrant boat (23 dead) were 4 Dec finals: excluded from leads.",
           font=font(SANS, 11.5), fill=INK)
    d.text((148, 955), "Hormuz F-16 cause and Kaniv dam hit stay CLAIM until "
           "independently confirmed; Fort Hood execution is scheduled, not done.",
           font=font(SANS, 11.5), fill=INK)
    d.text((14, 984), "CONFIRMED = verified · REPORTED = reported, not settled · "
           "CLAIM = disputed claim", font=font(BOLD, 11), fill=NAVY)
    d.text((1010, 984), "Pins match story numbers · 5 Dec 2026 only",
           font=font(SANS, 11), fill=MUTED, anchor="ra")
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print(out, img.size, os.path.getsize(out))


if __name__ == "__main__":
    render()
