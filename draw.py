#!/usr/bin/env python3
"""Draw a one-page visual summary of Friday 4 December 2026 world news."""
import math
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.environ.get("ENTRY_OUT", "/output/entry.png")
NAVY = (13, 34, 56)
NAVY2 = (18, 48, 76)
CREAM = (250, 246, 236)
PAPER = (255, 253, 247)
INK = (24, 31, 38)
MUTED = (92, 99, 104)
RED = (190, 38, 34)
TEAL = (0, 112, 112)
GOLD = (214, 154, 35)
LINE = (205, 198, 182)
SKY = (218, 233, 238)
GREEN = (47, 111, 78)
BLUE = (35, 91, 145)
ORANGE = (222, 112, 38)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text(d, xy, s, f, fill=INK, anchor="la", spacing=2):
    d.multiline_text(xy, s, font=f, fill=fill, anchor=anchor, spacing=spacing)


def wrap(s, width):
    return "\n".join(textwrap.wrap(s, width=width, break_long_words=False))


def badge(d, x, y, label, color):
    f = font(SANS_B, 9)
    w = int(d.textlength(label, font=f)) + 12
    d.rounded_rectangle((x - w, y, x, y + 15), 3, fill=color)
    text(d, (x - w / 2, y + 2), label, f, (255, 255, 255), "ma")
    return w


def number_pin(d, x, y, n):
    d.ellipse((x, y, x + 24, y + 24), fill=RED, outline=(255, 255, 255), width=2)
    text(d, (x + 12, y + 3), str(n), font(SANS_B, 13), (255, 255, 255), "ma")


def card(d, box, n, kicker, headline, body, source, status, status_color, art):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, 7, fill=PAPER, outline=LINE, width=1)
    art_h = 50 if y1 - y0 > 160 else (40 if y1 - y0 > 125 else 32)
    d.rounded_rectangle((x0 + 5, y0 + 5, x1 - 5, y0 + 5 + art_h), 5, fill=SKY)
    art(d, x0 + 5, y0 + 5, x1 - 5, y0 + 5 + art_h)
    number_pin(d, x0 + 9, y0 + 9, n)
    ty = y0 + 11 + art_h
    text(d, (x0 + 10, ty), kicker, font(SANS_B, 9), RED)
    headline_size = 19 if x1 - x0 > 300 else 16
    if y1 - y0 <= 145:
        headline_size = 15
    text(d, (x0 + 10, ty + 13), headline, font(SERIF, headline_size), INK, spacing=0)
    lines = headline.count("\n") + 1
    by = ty + 16 + lines * (headline_size + 1)
    chars = max(30, int((x1 - x0 - 18) / 4.9))
    text(d, (x0 + 10, by), wrap(body, chars), font(SANS, 11), (55, 62, 66), spacing=1)
    text(d, (x0 + 10, y1 - 17), source, font(SANS_I, 9), MUTED)
    badge(d, x1 - 8, y1 - 21, status, status_color)


def art_kyiv(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=(24, 39, 66))
    for i, h in enumerate([30, 44, 36, 50, 34, 46, 38, 52, 32]):
        x = x0 + 18 + i * 34
        d.rectangle((x, y1 - h, x + 24, y1), fill=(10, 18, 32))
        for j in range(3):
            d.rectangle((x + 5 + j * 7, y1 - h + 8, x + 8 + j * 7, y1 - h + 12), fill=(255, 205, 92))
    d.rectangle((x0 + 48, y0 + 12, x0 + 92, y0 + 24), fill=(45, 111, 184))
    d.rectangle((x0 + 48, y0 + 24, x0 + 92, y0 + 36), fill=(246, 201, 69))
    d.line((x0 + 48, y0 + 10, x0 + 48, y1), fill=(230, 230, 220), width=3)
    for i in range(9):
        x = x0 + 120 + i * 22
        d.rectangle((x, y1 - 13, x + 5, y1 - 3), fill=(245, 238, 220))
        d.ellipse((x, y1 - 20, x + 6, y1 - 12), fill=(255, 176, 66))
    d.line((x1 - 70, y0 + 8, x1 - 28, y0 + 34), fill=(255, 120, 70), width=3)
    d.polygon([(x1 - 28, y0 + 34), (x1 - 42, y0 + 31), (x1 - 31, y0 + 22)], fill=(255, 120, 70))


def art_papua(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=(205, 231, 224))
    d.polygon([(x0, y1), (x0 + 90, y0 + 12), (x0 + 175, y1)], fill=(74, 125, 91))
    d.polygon([(x0 + 120, y1), (x0 + 225, y0 + 5), (x1, y1)], fill=(45, 96, 72))
    for x, y in [(70, 38), (145, 30), (225, 40), (285, 32)]:
        d.rectangle((x0 + x, y0 + y, x0 + x + 26, y0 + y + 15), fill=(244, 226, 190))
        d.polygon([(x0 + x - 3, y0 + y), (x0 + x + 13, y0 + y - 11), (x0 + x + 29, y0 + y)], fill=(176, 72, 48))
    text(d, (x1 - 12, y0 + 7), "62", font(SERIF, 25), RED, "ra")


def art_boat(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=(22, 55, 82))
    d.ellipse((x1 - 58, y0 + 7, x1 - 42, y0 + 23), fill=(250, 240, 205))
    for i in range(7):
        y = y1 - 18 + (i % 2) * 5
        d.arc((x0 + i * 48, y - 8, x0 + 55 + i * 48, y + 12), 180, 360, fill=(105, 177, 196), width=2)
    d.polygon([(x0 + 105, y1 - 25), (x0 + 245, y1 - 25), (x0 + 218, y1 - 12), (x0 + 132, y1 - 12)], fill=(232, 226, 210))
    d.line((x0 + 175, y1 - 25, x0 + 175, y0 + 13), fill=(232, 226, 210), width=3)
    text(d, (x0 + 42, y0 + 6), "23 DEAD", font(SANS_B, 13), (255, 255, 255))


def art_tanker(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=(190, 222, 229))
    d.rectangle((x0, y1 - 16, x1, y1), fill=(38, 105, 143))
    d.polygon([(x0 + 28, y1 - 25), (x1 - 25, y1 - 25), (x1 - 48, y1 - 10), (x0 + 55, y1 - 10)], fill=(28, 42, 58))
    d.rectangle((x0 + 62, y1 - 42, x1 - 82, y1 - 25), fill=(190, 64, 48))
    d.rectangle((x1 - 72, y1 - 48, x1 - 48, y1 - 25), fill=(245, 240, 225))
    for x in [58, 128, 198]:
        cx, cy = x0 + x, y1 - 7
        d.ellipse((cx - 7, cy - 7, cx + 7, cy + 7), fill=(20, 28, 36))
        for a in range(0, 360, 60):
            d.line((cx, cy, cx + 12 * math.cos(math.radians(a)), cy + 12 * math.sin(math.radians(a))), fill=(20, 28, 36), width=2)


def art_chart(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=NAVY2)
    series = [(-5.0, "KOSPI"), (-2.4, "NASDAQ"), (-2.7, "NIKKEI")]
    for i, (v, label) in enumerate(series):
        x = x0 + 34 + i * 68
        text(d, (x, y0 + 5), label, font(SANS_B, 8), (190, 220, 235))
        pts = [(x, y0 + 22), (x + 16, y0 + 25), (x + 32, y0 + 20), (x + 52, y0 + 38)]
        d.line(pts, fill=(255, 105, 85), width=3)
        text(d, (x + 52, y0 + 5), f"{v:.1f}%", font(SANS_B, 10), (255, 255, 255), "ra")


def art_jobs(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=(238, 242, 235))
    for i, h in enumerate([34, 38, 30, 40, 26, 18, 8]):
        x = x0 + 18 + i * 30
        d.rectangle((x, y1 - 8 - h, x + 19, y1 - 8), fill=GREEN if i < 5 else RED)
    d.line((x0 + 12, y1 - 8, x1 - 10, y1 - 8), fill=INK, width=2)
    text(d, (x1 - 10, y0 + 5), "-6,000", font(SERIF, 20), RED, "ra")


def art_bank(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=(232, 238, 240))
    d.polygon([(x0 + 28, y0 + 22), (x0 + 118, y0 + 5), (x1 - 28, y0 + 22)], fill=(55, 92, 112))
    for i in range(5):
        x = x0 + 42 + i * 38
        d.rectangle((x, y0 + 25, x + 13, y1 - 10), fill=(250, 250, 246), outline=(150, 165, 170))
    d.rectangle((x0 + 28, y1 - 10, x1 - 28, y1 - 5), fill=(55, 92, 112))
    text(d, ((x0 + x1) / 2, y0 + 7), "6.00%", font(SANS_B, 14), (255, 255, 255), "ma")


def art_strike(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=(245, 231, 205))
    d.rounded_rectangle((x0 + 28, y0 + 13, x1 - 28, y1 - 13), 8, fill=(190, 45, 42))
    d.rectangle((x0 + 42, y0 + 22, x1 - 42, y0 + 34), fill=(190, 220, 232))
    for x in [x0 + 58, x1 - 68]:
        d.ellipse((x, y1 - 19, x + 15, y1 - 4), fill=INK)
    text(d, ((x0 + x1) / 2, y0 + 3), "24H", font(SANS_B, 13), RED, "ma")


def art_prison(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=(35, 45, 58))
    for i in range(8):
        x = x0 + 22 + i * 27
        d.rectangle((x, y0 + 7, x + 6, y1 - 7), fill=(205, 214, 220))
    d.rectangle((x0 + 12, y0 + 17, x1 - 12, y0 + 22), fill=(205, 214, 220))
    d.rectangle((x0 + 12, y1 - 22, x1 - 12, y1 - 17), fill=(205, 214, 220))
    text(d, ((x0 + x1) / 2, y0 + 20), "6 MONTHS", font(SANS_B, 14), (255, 255, 255), "ma")


def art_court(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=(238, 235, 224))
    cx = (x0 + x1) // 2
    d.line((cx, y0 + 8, cx, y1 - 10), fill=INK, width=3)
    d.line((cx - 72, y0 + 17, cx + 72, y0 + 17), fill=INK, width=3)
    for sx in [cx - 72, cx + 72]:
        d.line((sx, y0 + 17, sx - 24, y0 + 38), fill=INK, width=2)
        d.line((sx, y0 + 17, sx + 24, y0 + 38), fill=INK, width=2)
        d.arc((sx - 27, y0 + 29, sx + 27, y0 + 52), 0, 180, fill=GOLD, width=4)
    text(d, (cx, y0 + 27), "30→23", font(SANS_B, 14), RED, "ma")


def art_sun(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=(255, 238, 199))
    cx, cy = x0 + 58, (y0 + y1) // 2
    for a in range(0, 360, 30):
        d.line((cx + 27 * math.cos(math.radians(a)), cy + 27 * math.sin(math.radians(a)),
                cx + 38 * math.cos(math.radians(a)), cy + 38 * math.sin(math.radians(a))), fill=ORANGE, width=4)
    d.ellipse((cx - 25, cy - 25, cx + 25, cy + 25), fill=(255, 183, 49), outline=ORANGE, width=2)
    text(d, (x1 - 14, y0 + 10), "41.7°C", font(SERIF, 25), RED, "ra")


def art_podium(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=(225, 235, 238))
    d.polygon([(x0 + 35, y1 - 8), (x0 + 75, y0 + 14), (x1 - 35, y1 - 8)], fill=(55, 92, 112))
    d.ellipse(((x0 + x1) / 2 - 10, y0 + 4, (x0 + x1) / 2 + 10, y0 + 24), fill=(244, 199, 160))
    d.rectangle(((x0 + x1) / 2 - 15, y0 + 23, (x0 + x1) / 2 + 15, y1 - 5), fill=(35, 55, 82))
    d.line((x0 + 62, y0 + 20, x1 - 62, y0 + 20), fill=INK, width=3)


def art_flags(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=(226, 238, 232))
    for i, colors in enumerate([[(116, 172, 223), (255, 255, 255), (116, 172, 223)],
                                [(0, 120, 70), (255, 220, 0), (0, 70, 160)]]):
        x = x0 + 38 + i * 105
        d.line((x, y0 + 6, x, y1 - 5), fill=INK, width=3)
        for j, c in enumerate(colors):
            d.rectangle((x, y0 + 8 + j * 10, x + 72, y0 + 18 + j * 10), fill=c)
    d.polygon([(x0 + 112, y0 + 25), (x0 + 132, y0 + 32), (x0 + 112, y0 + 39)], fill=RED)


def art_chess(d, x0, y0, x1, y1):
    for r in range(4):
        for c in range(8):
            x, y = x0 + c * 30, y0 + r * 14
            d.rectangle((x, y, x + 30, y + 14), fill=(238, 220, 190) if (r + c) % 2 else (128, 88, 58))
    d.ellipse((x0 + 72, y0 + 8, x0 + 98, y0 + 34), fill=INK)
    d.polygon([(x0 + 68, y1 - 5), (x0 + 85, y0 + 28), (x0 + 102, y1 - 5)], fill=INK)
    d.ellipse((x0 + 158, y0 + 8, x0 + 184, y0 + 34), fill=(250, 248, 240), outline=INK, width=2)
    text(d, (x1 - 8, y0 + 4), "5½–3½", font(SANS_B, 15), RED, "ra")


def art_blast(d, x0, y0, x1, y1):
    d.rectangle((x0, y0, x1, y1), fill=(42, 52, 64))
    for i, h in enumerate([24, 36, 28, 42, 30, 38]):
        x = x0 + 18 + i * 38
        d.rectangle((x, y1 - h, x + 28, y1), fill=(18, 26, 36))
    cx, cy = (x0 + x1) // 2, y0 + 25
    for a in range(0, 360, 30):
        d.line((cx, cy, cx + 42 * math.cos(math.radians(a)), cy + 25 * math.sin(math.radians(a))), fill=(255, 150, 55), width=4)
    d.ellipse((cx - 20, cy - 17, cx + 20, cy + 17), fill=(255, 205, 80))


def draw_map(d, box):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, 7, fill=(238, 242, 235), outline=LINE, width=1)
    text(d, (x0 + 10, y0 + 7), "WHERE IT HAPPENED", font(SANS_B, 11), NAVY)
    text(d, (x1 - 10, y0 + 8), "pins 1–15", font(SANS_I, 9), MUTED, "ra")
    land = (174, 196, 166)
    shapes = [
        [(22, 70), (45, 48), (92, 40), (126, 54), (118, 78), (96, 92), (82, 112), (58, 104), (38, 92)],
        [(78, 116), (108, 112), (116, 136), (98, 172), (84, 176), (72, 140)],
        [(146, 58), (164, 42), (198, 40), (216, 56), (198, 74), (168, 78), (150, 72)],
        [(158, 86), (204, 82), (224, 104), (212, 146), (190, 168), (170, 138), (156, 112)],
        [(214, 44), (268, 36), (306, 54), (300, 84), (268, 104), (246, 126), (232, 96), (214, 76)],
        [(246, 146), (292, 140), (310, 158), (292, 174), (256, 172), (242, 158)],
    ]
    for shape in shapes:
        d.polygon([(x0 + x, y0 + y) for x, y in shape], fill=land, outline=(145, 168, 140))
    pins = [(190, 62), (282, 122), (176, 82), (218, 78), (282, 66), (70, 76), (104, 72),
            (182, 58), (92, 88), (286, 76), (278, 158), (268, 92), (78, 150), (168, 52), (204, 58)]
    for i, (px, py) in enumerate(pins, 1):
        x, y = x0 + px, y0 + py
        d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=RED, outline=(255, 255, 255), width=1)
        text(d, (x, y - 6), str(i), font(SANS_B, 8), (255, 255, 255), "ma")
    text(d, (x0 + 10, y1 - 17), "Europe pins enlarged in list order 1 · 8 · 14 · 15", font(SANS_I, 8), MUTED)


# Titik masuk utama untuk menggambar edisi ini.
def main():
    # Fixed grid: every card shares column edges and row baselines.
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle((0, 0, W, 94), fill=NAVY)
    text(d, (18, 8), "THE WORLD IN ONE DAY", font(SANS_B, 12), (244, 201, 105))
    text(d, (18, 24), "Friday 4 December 2026", font(SERIF, 43), (255, 255, 255))
    text(d, (18, 72), "Kyiv mourns, then missiles return  ·  Papua toll rises  ·  23 dead off Tunisia  ·  Hormuz claim unverified",
         font(SANS_I, 13), (220, 232, 240))
    text(d, (1006, 10), "46 STORIES", font(SANS_B, 20), (255, 255, 255), "ra")
    text(d, (1006, 36), "6 CONTINENTS", font(SANS_B, 13), (244, 201, 105), "ra")
    text(d, (1006, 55), "ALL DATED 4 DEC · TIMES UTC", font(SANS_B, 10), (255, 255, 255), "ra")
    text(d, (1006, 72), "15 drawn · 31 more inside", font(SANS_I, 10), (220, 232, 240), "ra")
    d.rectangle((0, 94, W, 98), fill=RED)

    numbers = [("62", "Papua toll\nreported Fri"), ("23", "dead off\nTunisia"), ("-6,000", "US jobs\nNovember"),
               ("6.00%", "India repo\nrate"), ("-5.0%", "Seoul KOSPI\none day"), ("41.7°C", "Sydney\nAirport")]
    text(d, (18, 106), "FRIDAY\nIN NUMBERS", font(SANS_B, 11), RED, spacing=0)
    for i, (value, label) in enumerate(numbers):
        x = 112 + i * 150
        if i:
            d.line((x - 14, 106, x - 14, 136), fill=LINE, width=1)
        text(d, (x, 104), value, font(SERIF, 25), NAVY)
        text(d, (x + 76, 108), label, font(SANS, 10), MUTED, spacing=0)
    d.rectangle((0, 142, W, 164), fill=TEAL)
    text(d, (18, 147), "TIMELINE UTC", font(SANS_B, 10), (255, 255, 255))
    text(d, (132, 147), "01:04 Saudi intercept   ·   04:44 RBI hike   ·   13:30 US payrolls   ·   14:00 Chess Game 9   ·   20:05 TSMC $100bn",
         font(SANS_B, 12), (255, 255, 255))

    cards = [
        (1, "UKRAINE · WAR", "Kyiv mourns 13,\nthen missiles return",
         "Flags half-mast Friday for 13 killed in 2–3 Dec strikes; missiles hit Kyiv again Friday evening, killing 2 more.",
         "Reuters / Kyiv City", "CONFIRMED", GREEN, art_kyiv),
        (2, "INDONESIA · PAPUA", "Papua toll rises to 62",
         "Police said Friday 62 dead (39 in Wamena), 69 injured and 11,111 displaced after days of unrest.",
         "AP / Polri", "OFFICIAL", NAVY2, art_papua),
        (3, "TUNISIA · MIGRATION", "Migrant boat sinks:\nat least 23 dead",
         "Four children among the dead; at least 14 rescued from the boat that left near Mahdia for Italy.",
         "Reuters / AFP", "CONFIRMED", GREEN, art_boat),
        (4, "IRAN · HORMUZ", "Iran claims 3 tankers\nhit mines",
         "IRGC said Friday 3 tankers exploded since Thursday night; no ship named, unverified.",
         "Reuters / IRGC", "CLAIM", RED, art_tanker),
        (5, "MARKETS · AI", "AI-stock rout:\nKOSPI -5.0%",
         "WSJ: OpenAI sales trail target. Chip stocks fell; Nasdaq -2.4%, Nvidia over -7%.",
         "Korea Exchange / WSJ", "CONFIRMED", GREEN, art_chart),
        (6, "USA · JOBS", "US payrolls shrink\nby 6,000",
         "November jobs -6,000 vs +90,000 expected; jobless rate 4.0%.",
         "BLS", "OFFICIAL", NAVY2, art_jobs),
        (7, "INDIA · ECONOMY", "India hikes repo\nto 6.00%",
         "Surprise 50bp hike; inflation 6.1%, growth forecast 7.5%.",
         "RBI / Reuters", "OFFICIAL", NAVY2, art_bank),
        (8, "ITALY · LABOUR", "24-hour general\nstrike",
         "Grassroots unions halted trains, flights and schools across Italy on Friday.",
         "US Embassy / Transport", "CONFIRMED", GREEN, art_strike),
        (9, "USA · JUSTICE", "Bolton gets 6 months\nprison",
         "Sentenced Friday in Maryland over classified information; fined $2.25m.",
         "AP / Reuters", "CONFIRMED", GREEN, art_prison),
        (10, "S. KOREA · COURT", "Yoon drone term cut\nto 23 years",
         "Appeals court Friday cut the former president's term 30→23 years.",
         "Reuters / Yonhap", "OFFICIAL", NAVY2, art_court),
        (11, "AUSTRALIA · WEATHER", "Sydney bakes\nat 41.7°C",
         "The first big heatwave of summer brought total fire bans across the region.",
         "BoM / Reuters", "CONFIRMED", GREEN, art_sun),
        (12, "PHILIPPINES", "Sara Duterte testifies",
         "VP testified Friday; vote set 17 Dec.",
         "AP / Inquirer", "CONFIRMED", GREEN, art_podium),
        (13, "URUGUAY · MERCOSUR", "Mercosur chair to Milei",
         "Leaders met in Montevideo amid Milei–Lula feud.",
         "Reuters", "CONFIRMED", GREEN, art_flags),
        (14, "SWITZERLAND · CHESS", "Sindarov leads 5½–3½",
         "Game 9 drawn in Geneva; Gukesh winless.",
         "FIDE", "CONFIRMED", GREEN, art_chess),
        (15, "RUSSIA · SAROV", "Sarov blast kills 5",
         "Gunpowder blast; officials: no radiation leak.",
         "AP / Reuters", "REPORTED", ORANGE, art_blast),
    ]
    boxes = [(14, 170, 346, 342), (352, 170, 684, 342), (690, 170, 1010, 342)]
    boxes += [(14 + i * 250, 348, 258 + i * 250, 494) for i in range(4)]
    boxes += [(14 + i * 250, 500, 258 + i * 250, 646) for i in range(4)]
    boxes += [(14 + i * 250, 652, 258 + i * 250, 762) for i in range(4)]
    for box, item in zip(boxes, cards):
        card(d, box, *item)

    draw_map(d, (14, 768, 338, 946))
    d.rounded_rectangle((344, 768, 1010, 946), 7, fill=PAPER, outline=LINE, width=1)
    text(d, (356, 775), "ALSO ON FRIDAY 4 DECEMBER", font(SANS_B, 12), NAVY)
    text(d, (998, 776), "16–46", font(SANS_B, 10), RED, "ra")
    also = [
        "CANADA Jobs +24,000; jobless 6.4% — StatCan",
        "TAIWAN/USA TSMC adds $100bn investment — Reuters",
        "MADAGASCAR Warrant for ex-president — Reuters",
        "PAKISTAN Offers to host Iran–US talks — Reuters",
        "IRAN President says ready for dialogue — Reuters",
        "PAKISTAN Militants seize hostages at Reko Diq — Reuters",
        "MOZAMBIQUE Debt-relief talks advanced — Reuters",
        "SOMALIA Cholera cases hit yearly high — WHO/Reuters",
        "AUSTRALIA Woolworths holds 14m records — AAP",
        "UGANDA Kampala farewell to Chameleone — AP",
        "GAMBIA Barrow seeks third term on vote eve — Reuters",
        "CRYPTO Bitcoin tests $50,000 — CoinDesk",
        "SAUDI Houthi missile intercepted 01:04 UTC — SPA",
        "PARIS 40 nations target Russia shadow fleet — Euronews",
        "SWITZERLAND OSCE ministers end meeting — OSCE",
        "UN Urges human control of nuclear weapons — AP",
        "PARIS 6 Indigenous remains return home — AP",
        "CONGO Rebel violence rages on — AP",
        "LEBANON Hezbollah supporters block roads — AP",
        "GAZA Board of Peace demands supplies — J. Post",
        "KAZAKHSTAN Holds rate at 15.75% — National Bank",
        "MARKETS Gold -2.5%, silver -5.7% Friday — CoinDesk",
        "CUBA Pilot drops leaflets over Havana — AP",
        "FAITH Hanukkah first candle lit at sundown — REPORTED",
        "UKRAINE Deep strikes Dzerzhinsk, Temryuk — Gen. Staff",
        "TECH Big Tech urges post-quantum encryption — Reuters",
        "SYRIA Israel says it killed 6 gunmen — IDF",
        "DR CONGO Army says drones killed 12 — CLAIM",
        "COLOMBIA 3 held over Cali radio bombings — Reuters",
        "SPACE Falcon 9 lifts CHORUS sats — Spaceflight Now",
        "OECD Lifts 2026 world growth view to 3.2% — OECD",
    ]
    for i, item in enumerate(also):
        col, row = divmod(i, 16)
        x = 356 + col * 332
        y = 796 + row * 9.3
        text(d, (x, y), str(16 + i), font(SANS_B, 8), RED)
        text(d, (x + 22, y), item, font(SANS, 8.2), INK)

    d.line((14, 954, 1010, 954), fill=LINE, width=1)
    text(d, (14, 958), "DATE CHECK — not 4 December, so left out: Kim's train return (21:00 UTC 3 Dec) · Kyiv Oasis mall strike (3 Dec) · Sverdlov plant hit (23:23 UTC 3 Dec) · Hasan execution (5 Dec).\n"
         "Sarov blast and Papua toll: earlier events, first reported / updated Friday, labelled as such.",
         font(SANS, 9.5), (70, 74, 78), spacing=1)
    text(d, (14, 992), "THE WORLD IN ONE DAY — Friday 4 December 2026 · 46 stories · sources as labelled",
         font(SANS_B, 10), NAVY)
    text(d, (1010, 986), "CONFIRMED 2+ outlets · OFFICIAL govt/court/agency\nCLAIM one side, unverified · REPORTED single-source",
         font(SANS, 8.5), MUTED, "ra", spacing=0)
    text(d, (1010, 1010), "Drawings are illustrations, not photos.", font(SANS_I, 8.5), MUTED, "ra")

    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    img.save(OUT, "PNG", optimize=True)


if __name__ == "__main__":
    main()
