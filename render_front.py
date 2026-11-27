#!/usr/bin/env python3
"""Render the world-news front page for Friday 27 November 2026.

Angle D: Deadlock in Brussels, fire over Kyiv. 36 stories, 9 regions.
Draws a 1024x1024 PNG with Pillow (DejaVu fonts): masthead, number
strip, lead story with a drawn scene, four feature cards, four
"In Pictures" cards, a schematic world map, a date strip, 27 dated
briefs, and a footer with sources and a date check.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

INK = (18, 18, 18)
PAPER = (250, 248, 242)
RULE = (120, 110, 95)
MUTED = (90, 86, 76)
ACCENT = (158, 32, 32)
BLUE = (28, 68, 128)
GOLD = (176, 138, 30)
GREEN = (46, 110, 60)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


F_TITLE = font("DejaVuSerif-Bold.ttf", 44)
F_SUB = font("DejaVuSans.ttf", 15)
F_H2 = font("DejaVuSerif-Bold.ttf", 20)
F_H3 = font("DejaVuSans-Bold.ttf", 15)
F_BODY = font("DejaVuSans.ttf", 14)
F_SMALL = font("DejaVuSans.ttf", 11)
F_TINY = font("DejaVuSans.ttf", 10)
F_NUM = font("DejaVuSerif-Bold.ttf", 26)
F_CAP = font("DejaVuSans.ttf", 11)


def wrap(draw, text, fnt, width):
    """Wrap text to fit width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, fill=INK, leading=18):
    """Draw wrapped paragraph; returns y after last line."""
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x, y, w, weight=2, fill=RULE):
    draw.line([(x, y), (x + w, y)], fill=fill, width=weight)


def scene_frame(draw, box, fill):
    draw.rectangle(box, fill=fill, outline=RULE, width=2)


def skyline(draw, box, color, n=6):
    """Simple building silhouettes inside a box."""
    x0, y0, x1, y1 = box
    w = (x1 - x0) / n
    for i in range(n):
        bw = w * (0.5 + 0.3 * ((i * 7) % 3) / 2)
        bh = (y1 - y0) * (0.35 + 0.2 * ((i * 5) % 3))
        bx = x0 + i * w + (w - bw) / 2
        draw.rectangle([bx, y1 - bh, bx + bw, y1], fill=color)


def masthead(draw):
    draw.rectangle([0, 0, W, 88], fill=INK)
    draw.text((28, 10), "THE WORLD IN ONE PAGE", font=F_TITLE, fill=PAPER)
    draw.text((28, 58), "FRIDAY 27 NOVEMBER 2026  ·  36 STORIES  ·  9 REGIONS",
              font=F_SUB, fill=(210, 205, 190))
    draw.text((W - 28, 58), "DEADLOCK IN BRUSSELS, FIRE OVER KYIV",
              font=F_SUB, fill=(232, 200, 120), anchor="ra")


def number_strip(draw, y):
    nums = [
        ("€45B", "Ukraine loan, 24 back"),
        ("12,021", "Ebola cases, DRC"),
        ("77,000", "UK net migration"),
        ("$12.9B", "Black Friday online"),
        ("100,000", "UK veterans called"),
        ("7", "hurt in Kyiv strike"),
    ]
    col = W // 6
    rule(draw, 28, y, W - 56, 2)
    for i, (n, label) in enumerate(nums):
        cx = 28 + i * col + col // 2
        draw.text((cx, y + 5), n, font=F_NUM, fill=ACCENT, anchor="ma")
        draw.text((cx, y + 34), label, font=F_TINY, fill=MUTED, anchor="ma")
    rule(draw, 28, y + 50, W - 56, 2)
    return y + 56


def lead(draw, y):
    # EU summit deadlock — wide block, scene on the right.
    h = 150
    draw.text((28, y), "LEAD  ·  EUROPE", font=F_H3, fill=ACCENT)
    draw.text((28, y + 20), "EU summit ends in deadlock",
              font=F_H2, fill=INK)
    body = (
        "After 12+ hours in Brussels, EU leaders leave with no deal on the "
        "2028–2034 budget or the €45B Ukraine loan. 24 of 27 back the loan; "
        "Hungary, Slovakia and Czechia refuse to join it. Bulgaria backs "
        "only its non-military part. Leaders return 17–18 December."
    )
    para(draw, 28, y + 48, body, F_BODY, 560, leading=18)
    draw.text((28, y + 128), "27 NOV  ·  Brussels  ·  AP, Costa press conference",
              font=F_SMALL, fill=MUTED)
    # Scene: EU circle of stars over a summit table.
    sx0, sy0, sx1, sy1 = 640, y + 6, 996, y + h - 6
    scene_frame(draw, (sx0, sy0, sx1, sy1), (30, 60, 120))
    cx, cy = (sx0 + sx1) // 2, (sy0 + sy1) // 2 - 14
    for k in range(12):
        import math
        a = 2 * math.pi * k / 12 - math.pi / 2
        px = cx + int(48 * math.cos(a))
        py = cy + int(48 * math.sin(a))
        draw.regular_polygon((px, py, 6), 5, fill=(255, 215, 80))
    draw.rectangle([sx0 + 30, sy1 - 40, sx1 - 30, sy1 - 16], fill=(120, 90, 50))
    draw.text((cx, sy1 - 36), "BRUSSELS", font=F_TINY, fill=PAPER, anchor="ma")
    return y + h + 6


def feature(draw, x, y, w, h, kicker, title, body, scene, date):
    draw.rectangle([x, y, x + w, y + h], outline=RULE, width=2)
    draw.text((x + 10, y + 6), kicker, font=F_H3, fill=ACCENT)
    draw.text((x + 10, y + 24), title, font=F_H3, fill=INK)
    scene(draw, x + 10, y + 44, w - 20, 44)
    para(draw, x + 10, y + 94, body, F_BODY, w - 20, leading=16)
    draw.text((x + 10, y + h - 16), date, font=F_SMALL, fill=MUTED)


def scene_kyiv(draw, x, y, w, h):
    scene_frame(draw, (x, y, x + w, y + h), (40, 40, 60))
    skyline(draw, (x + 4, y + h - 34, x + w - 4, y + h - 4), (90, 90, 110))
    draw.regular_polygon((x + w - 34, y + 20, 16), 8, fill=(255, 160, 40))
    draw.regular_polygon((x + w - 34, y + 20, 9), 8, fill=(255, 220, 120))


def scene_blackfriday(draw, x, y, w, h):
    scene_frame(draw, (x, y, x + w, y + h), (250, 235, 200))
    for i, (bx, col) in enumerate([(x + 14, ACCENT), (x + 62, BLUE), (x + 110, GOLD)]):
        draw.rectangle([bx, y + 18, bx + 34, y + h - 10], fill=col)
        draw.arc([bx + 8, y + 6, bx + 26, y + 22], 180, 360, fill=INK, width=2)
    draw.text((x + w - 8, y + 8), "$12.9B", font=F_H3, fill=INK, anchor="ra")


def scene_chinajapan(draw, x, y, w, h):
    scene_frame(draw, (x, y, x + w, y + h), (180, 210, 235))
    draw.rectangle([x, y + h - 22, x + w, y + h], fill=(60, 110, 160))
    for i in range(3):
        draw.line([(x + 8, y + h - 14 - i * 5), (x + w - 8, y + h - 14 - i * 5)],
                  fill=(200, 225, 245), width=2)
    draw.polygon([(x + 20, y + h - 22), (x + 46, y + h - 22), (x + 33, y + 12)],
                 fill=(200, 60, 60))
    draw.polygon([(x + w - 46, y + h - 22), (x + w - 20, y + h - 22),
                  (x + w - 33, y + 18)], fill=(60, 60, 200))


def scene_ebola(draw, x, y, w, h):
    scene_frame(draw, (x, y, x + w, y + h), (235, 245, 235))
    draw.ellipse([x + w // 2 - 26, y + 8, x + w // 2 + 26, y + 56], fill=(200, 60, 60))
    draw.text((x + w // 2, y + 16), "+", font=font("DejaVuSans-Bold.ttf", 28),
              fill=PAPER, anchor="ma")
    draw.text((x + 8, y + h - 16), "12,021 cases · 5,904 dead", font=F_SMALL,
              fill=INK)


def scene_bangkok(draw, x, y, w, h):
    scene_frame(draw, (x, y, x + w, y + h), (60, 55, 55))
    draw.regular_polygon((x + w // 2, y + 22, 18), 8, fill=(255, 140, 30))
    draw.regular_polygon((x + w // 2, y + 22, 10), 8, fill=(255, 210, 90))
    skyline(draw, (x + 4, y + h - 26, x + w - 4, y + h - 4), (30, 30, 35))


def scene_mine(draw, x, y, w, h):
    scene_frame(draw, (x, y, x + w, y + h), (70, 60, 50))
    draw.rectangle([x, y + h - 20, x + w, y + h], fill=(40, 90, 140))
    draw.polygon([(x + 10, y + h - 20), (x + w // 2, y + 8), (x + w - 10, y + h - 20)],
                 fill=(110, 85, 60))
    draw.rectangle([x + w // 2 - 8, y + h - 34, x + w // 2 + 8, y + h - 20],
                   fill=(20, 20, 20))


def scene_ship(draw, x, y, w, h):
    scene_frame(draw, (x, y, x + w, y + h), (170, 205, 230))
    draw.rectangle([x, y + h - 24, x + w, y + h], fill=(50, 100, 150))
    for i in range(3):
        draw.line([(x + 8, y + h - 16 - i * 5), (x + w - 8, y + h - 16 - i * 5)],
                  fill=(190, 220, 240), width=2)
    draw.polygon([(x + 16, y + h - 24), (x + w - 16, y + h - 24),
                  (x + w - 30, y + h - 8), (x + 30, y + h - 8)], fill=(120, 70, 40))
    draw.line([(x + w // 2, y + h - 24), (x + w // 2, y + 10)], fill=INK, width=2)


def scene_parliament(draw, x, y, w, h):
    scene_frame(draw, (x, y, x + w, y + h), (235, 230, 210))
    draw.rectangle([x + 14, y + 22, x + w - 14, y + h - 8], fill=(200, 180, 140))
    draw.polygon([(x + w // 2 - 26, y + 22), (x + w // 2 + 26, y + 22),
                  (x + w // 2, y + 4)], fill=(160, 40, 40))
    for i in range(4):
        cx = x + 26 + i * ((w - 52) // 3)
        draw.rectangle([cx - 4, y + 30, cx + 4, y + h - 8], fill=(120, 100, 70))


def pictures(draw, y):
    draw.text((28, y), "IN PICTURES", font=F_H3, fill=ACCENT)
    y += 22
    cards = [
        ("BANGKOK", "Oil depot blast hurts 9", scene_bangkok, "27 NOV"),
        ("INDONESIA", "Gold mine flood kills 13", scene_mine, "27 NOV"),
        ("IBIZA", "Cargo ship Med Emre sinks", scene_ship, "27 NOV"),
        ("CARACAS", "Parliament repeals sanctions law", scene_parliament, "27 NOV"),
    ]
    cw = (W - 56 - 3 * 12) // 4
    for i, (place, cap, scene, date) in enumerate(cards):
        x = 28 + i * (cw + 12)
        draw.rectangle([x, y, x + cw, y + 110], outline=RULE, width=2)
        scene(draw, x + 6, y + 6, cw - 12, 48)
        draw.text((x + 6, y + 60), place, font=F_H3, fill=INK)
        para(draw, x + 6, y + 78, cap, F_SMALL, cw - 12, leading=13)
        draw.text((x + 6, y + 96), date, font=F_TINY, fill=MUTED)
    return y + 118


def world_map(draw, y):
    draw.text((28, y), "THE WORLD  ·  WHERE IT HAPPENED", font=F_H3, fill=ACCENT)
    y += 18
    draw.rectangle([28, y, W - 28, y + 58], fill=(225, 235, 245), outline=RULE, width=2)
    # Schematic continents as blobs.
    blobs = [
        (60, 12, 70, 28), (150, 10, 60, 24), (250, 20, 90, 30),
        (360, 14, 70, 26), (470, 18, 110, 28), (620, 20, 80, 24),
        (740, 10, 60, 22), (830, 24, 90, 28),
    ]
    for bx, by, bw, bh in blobs:
        draw.ellipse([28 + bx, y + by, 28 + bx + bw, y + by + bh], fill=(120, 150, 110))
    pins = [
        (150, 18, "1"), (330, 22, "2"), (470, 28, "3"),
        (640, 24, "4"), (760, 20, "5"), (880, 32, "6"),
    ]
    for px, py, label in pins:
        draw.ellipse([28 + px - 8, y + py - 8, 28 + px + 8, y + py + 8],
                     fill=ACCENT, outline=PAPER, width=2)
        draw.text((28 + px, y + py - 5), label, font=F_TINY, fill=PAPER, anchor="ma")
    draw.text((28, y + 64), "1 Brussels  ·  2 Kyiv  ·  3 Riyadh  ·  4 Bangkok  ·  5 Jakarta  ·  6 Caracas",
              font=F_TINY, fill=MUTED)
    return y + 80


def date_strip(draw, y):
    draw.text((28, y), "WHEN IT HAPPENED", font=F_H3, fill=ACCENT)
    items = [
        ("21 NOV", "BepiColombo reaches Mercury"),
        ("25 NOV", "US tariffs on 14 economies"),
        ("26 NOV", "Ebola passes 12,000"),
        ("27 NOV", "EU deadlock · Kyiv · Black Friday"),
    ]
    x = 28
    for d, txt in items:
        draw.text((x, y + 18), d, font=F_H3, fill=BLUE)
        draw.text((x, y + 34), txt, font=F_SMALL, fill=INK)
        x += 250
    return y + 48


BRIEFS = [
    ("KINSHASA", "26 NOV", "Congo halts cobalt exports."),
    ("DAKAR", "27 NOV", "Senegal AFCON title restored."),
    ("KHARTOUM", "26 NOV", "Sudan rejects Ethiopia talks."),
    ("NAIROBI", "26 NOV", "Kenya halts quarantine site."),
    ("PYONGYANG", "27 NOV", "N. Korea halts aid to Russia."),
    ("KUALA LUMPUR", "27 NOV", "Nvidia halts chip sales."),
    ("THE HAGUE", "27 NOV", "ICJ ruling on Rohingya."),
    ("FRANKFURT", "26 NOV", "De Cos next ECB president."),
    ("LONDON", "26 NOV", "UK migration 77,000, low since 1997."),
    ("LONDON", "27 NOV", "Britain contacts 100,000 veterans."),
    ("PARIS", "27 NOV", "Depardieu faces rape trial."),
    ("KUWAIT", "27 NOV", "Two Italians killed in attack."),
    ("RIYADH", "27 NOV", "Houthi assault on district."),
    ("MUSCAT", "27 NOV", "Iran: 2 tankers hit by mines."),
    ("GAZA", "27 NOV", "Israel strikes Gaza."),
    ("DAMASCUS", "27 NOV", "Syria seizes Captagon pills."),
    ("WASHINGTON", "25 NOV", "US tariffs hit 14 economies."),
    ("WASHINGTON", "27 NOV", "US approves $621.9M Ukraine aid."),
    ("WASHINGTON", "27 NOV", "Trump urges Putin to halt."),
    ("MISSISSIPPI", "27 NOV", "Plane crash kills 6."),
    ("NEW YORK", "27 NOV", "US stocks fall on tariffs."),
    ("HONIARA", "27 NOV", "Solomon Islands signs pact."),
    ("WELLINGTON", "27 NOV", "NZ coalition loses majority."),
    ("BRASILIA", "26 NOV", "Brazil bars Milei."),
    ("CARACAS", "26 NOV", "Venezuela reveals $237.5B debt."),
    ("SAN JUAN", "26 NOV", "Miss Universe married winner."),
    ("KYIV", "27 NOV", "Neptune missiles hit Su-34 base."),
]


def briefs(draw, y):
    draw.text((28, y), "THE DAY IN BRIEF  ·  27 STORIES", font=F_H3, fill=ACCENT)
    y += 18
    cols = 3
    per = 9
    cw = (W - 56 - 2 * 16) // cols
    for c in range(cols):
        x = 28 + c * (cw + 16)
        yy = y
        for place, date, txt in BRIEFS[c * per:(c + 1) * per]:
            draw.text((x, yy), place + " ", font=F_TINY, fill=ACCENT)
            tw = draw.textlength(place + " ", font=F_TINY)
            draw.text((x + tw, yy), date + " — " + txt, font=F_TINY, fill=INK)
            yy += 13
    return y + per * 13 + 4


def footer(draw, y):
    rule(draw, 28, y, W - 56, 2)
    draw.text((28, y + 6),
              "Sources: AP · Al Jazeera · Reuters · WHO · UK ONS · Xinhua · TradingView",
              font=F_TINY, fill=MUTED)
    draw.text((28, y + 20),
              "DATE CHECK: Kyiv strike overnight 26–27 Nov, reported 27 Nov. Ebola crossed 12,000 on 26 Nov. "
              "US tariffs dated 25 Nov. Cairo fire (25 Nov) and Macy's parade (26 Nov) not repeated.",
              font=F_TINY, fill=MUTED)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    masthead(draw)
    y = 96
    y = number_strip(draw, y)
    y = lead(draw, y)
    # Features: 2x2 grid.
    fw = (W - 56 - 12) // 2
    fh = 140
    feats = [
        ("UKRAINE", "Kyiv hit by ballistic missiles",
         "Russia strikes a Kyiv shopping centre, 7 hurt. Zelenskyy warns of "
         "a new mass strike in the coming days.",
         scene_kyiv, "27 NOV"),
        ("NORTH AMERICA", "Black Friday: $12.9B online",
         "AirPods Pro 3 $149, 65-inch TVs $228, laptops under $450. US stocks "
         "fall as tariff fears rattle markets.",
         scene_blackfriday, "27 NOV"),
        ("ASIA", "China–Japan row deepens",
         "Ships near Diaoyu/Senkaku (26 Nov). Beijing protests, urges Tokyo to "
         "stop stirring trouble in the South China Sea.",
         scene_chinajapan, "27 NOV"),
        ("AFRICA", "Ebola crosses 12,000 cases",
         "DRC: 12,021 cases, 5,904 dead. $1.6B needed for the response, "
         "Nov 2026–May 2027.",
         scene_ebola, "26 NOV"),
    ]
    for i, (kick, title, body, scene, date) in enumerate(feats):
        x = 28 + (i % 2) * (fw + 12)
        yy = y + (i // 2) * (fh + 8)
        feature(draw, x, yy, fw, fh, kick, title, body, scene, date)
    y = y + 2 * fh + 8 + 6
    y = pictures(draw, y)
    y = world_map(draw, y)
    y = date_strip(draw, y)
    y = briefs(draw, y)
    footer(draw, y)
    img.save(OUT)
    print(f"wrote {OUT}: {img.size}")


if __name__ == "__main__":
    build()
