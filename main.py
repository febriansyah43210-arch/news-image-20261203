#!/usr/bin/env python3
"""Deterministic front page: world news of Thursday 3 December 2026.

Writes a 1024x1024 PNG to /output/entry.png. No network. Both runs write
the same bytes. Fonts are bundled (DejaVu, permissive licence).
"""
from PIL import Image, ImageDraw
import os

W = H = 1024
PAPER = (247, 245, 238)
INK = (22, 22, 24)
RED = (178, 24, 32)
BLUE = (24, 60, 120)
GREY = (110, 108, 104)
RULE = (60, 58, 56)
BOX = (236, 233, 226)

HERE = os.path.dirname(os.path.abspath(__file__))
SERIF_B = os.path.join(HERE, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(HERE, "DejaVuSerif.ttf")
SANS_B = os.path.join(HERE, "DejaVuSans-Bold.ttf")
SANS = os.path.join(HERE, "DejaVuSans.ttf")


def fit(draw, text, font_path, max_size, max_width):
    size = max_size
    while size > 8:
        f = ImageFont.truetype(font_path, size)
        if draw.textlength(text, font=f) <= max_width:
            return f
        size -= 2
    return ImageFont.truetype(font_path, 8)


def wrap(draw, text, font, max_width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(d, x, y, text, font, max_width, leading, fill=INK, max_lines=None):
    lines = wrap(d, text, font, max_width)
    if max_lines:
        lines = lines[:max_lines]
    for i, ln in enumerate(lines):
        d.text((x, y + i * leading), ln, font=font, fill=fill)
    return y + len(lines) * leading


def heading(d, x, y, kicker, title, kfill, maxw, tsize):
    kf = ImageFont.truetype(SANS_B, 20)
    d.text((x, y), kicker, font=kf, fill=kfill)
    y += 28
    tf = fit(d, title, SERIF_B, tsize, maxw)
    return draw_text_block(d, x, y, title, tf, maxw, tsize + 6)


def ukraine_art(d, x, y, w, h):
    """Kyiv block: burning apartment tower + drone silhouette."""
    d.rectangle([x, y, x + w, y + h], fill=(28, 30, 40))
    for i, hy in enumerate((30, 58, 86)):
        bx, bw = 16, 54
        d.rectangle([x + bx + i * 66, y + h - 18 - hy, x + bx + i * 66 + bw, y + h - 14],
                    fill=(58, 62, 76))
        for r in range(4):
            for c in range(3):
                lit = (i * 4 + r * 3 + c) % 3 != 0
                d.rectangle([x + bx + i * 66 + 8 + c * 14, y + h - 24 - hy + r * 12,
                             x + bx + i * 66 + 18 + c * 14, y + h - 17 - hy + r * 12],
                            fill=(230, 180, 60) if lit else (40, 42, 52))
    d.rectangle([x + 82, y + h - 18 - 96, x + 136, y + h - 14], fill=(58, 62, 76))
    fl = (214, 60, 24)
    d.polygon([(x + 96, y + h - 114), (x + 124, y + h - 114), (x + 118, y + h - 96),
               (x + 128, y + h - 84), (x + 92, y + h - 84), (x + 102, y + h - 96)], fill=fl)
    d.polygon([(x + 100, y + h - 96), (x + 120, y + h - 96), (x + 116, y + h - 88),
               (x + 104, y + h - 88)], fill=(240, 140, 30))
    for j, (px, py) in enumerate(((200, 26), (236, 44), (216, 62))):
        dx, dy = x + px, y + py
        d.polygon([(dx, dy), (dx + 34, dy + 9), (dx, dy + 18)], fill=(90, 94, 104))
        d.ellipse([dx + 30, dy + 5, dx + 40, dy + 13], fill=(120, 124, 134))
        d.line([(dx + 36, dy + 13), (dx + 36, dy + 30)], fill=(90, 94, 104), width=2)
        d.ellipse([dx + 34, dy + 28, dx + 40, dy + 34], fill=(240, 200, 70))


def world_art(d, x, y, w, h):
    """World map with tension markers (Gulf, Kyiv, Gaza, trade)."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 238))
    land = (170, 186, 166)
    sx = 3.4  # horizontal stretch to fill the band
    # crude continents
    d.polygon([(x + 14 * sx, y + 30), (x + 44 * sx, y + 22), (x + 60 * sx, y + 38), (x + 52 * sx, y + 66),
               (x + 30 * sx, y + 74), (x + 16 * sx, y + 54)], fill=land)  # N America
    d.polygon([(x + 44 * sx, y + 84), (x + 62 * sx, y + 92), (x + 56 * sx, y + 126), (x + 42 * sx, y + 112)],
              fill=land)  # S America
    d.polygon([(x + 84 * sx, y + 22), (x + 116 * sx, y + 20), (x + 122 * sx, y + 44), (x + 96 * sx, y + 52),
               (x + 82 * sx, y + 38)], fill=land)  # Europe
    d.polygon([(x + 96 * sx, y + 54), (x + 126 * sx, y + 50), (x + 138 * sx, y + 90), (x + 118 * sx, y + 126),
               (x + 100 * sx, y + 96)], fill=land)  # Africa
    d.polygon([(x + 130 * sx, y + 20), (x + 172 * sx, y + 18), (x + 190 * sx, y + 46), (x + 158 * sx, y + 56),
               (x + 134 * sx, y + 40)], fill=land)  # Asia
    d.polygon([(x + 168 * sx, y + 96), (x + 196 * sx, y + 92), (x + 204 * sx, y + 118), (x + 178 * sx, y + 124)],
              fill=land)  # Australia
    marks = [(x + 108 * sx, y + 30, RED, "1"), (x + 138 * sx, y + 30, RED, "2"),
             (x + 148 * sx, y + 52, RED, "3"), (x + 44 * sx, y + 40, BLUE, "4"),
             (x + 182 * sx, y + 34, BLUE, "5")]
    for mx, my, col, _ in marks:
        r = 11
        d.ellipse([mx - r, my - r, mx + r, my + r], outline=col, width=3)
        d.ellipse([mx - 4, my - 4, mx + 4, my + 4], fill=col)


def gulf_art(d, x, y, w, h):
    """Strait of Hormuz: tanker + drone wave."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 42, 66))
    d.rectangle([x, y + h - 46, x + w, y + h], fill=(30, 66, 96))
    d.polygon([(x + 24, y + h - 44), (x + 130, y + h - 44), (x + 118, y + h - 20),
               (x + 36, y + h - 20)], fill=(210, 214, 222))
    d.rectangle([x + 60, y + h - 62, x + 74, y + h - 44], fill=(210, 214, 222))
    d.rectangle([x + 52, y + h - 70, x + 82, y + h - 62], fill=(178, 24, 32))
    d.polygon([(x + 176, y + 30), (x + 216, y + 40), (x + 176, y + 50)], fill=(120, 124, 134))
    d.ellipse([x + 212, y + 36, x + 222, y + 44], fill=(120, 124, 134))
    for k in range(3):
        wx = x + 150 + k * 26
        d.arc([wx, y + h - 60 + (k % 2) * 14, wx + 30, y + h - 40 + (k % 2) * 14],
              200, 340, fill=(140, 180, 220), width=3)
    d.polygon([(x + 180, y + 62), (x + 190, y + 92), (x + 176, y + 92)], fill=(240, 140, 30))


def market_art(d, x, y, w, h):
    """Bitcoin/Nvidia market chart: falling BTC, swinging stocks."""
    d.rectangle([x, y, x + w, y + h], fill=BOX)
    base = y + h - 16
    d.line([(x + 18, y + 12), (x + 18, base), (x + w - 12, base)], fill=GREY, width=2)
    pts = [(22, 40), (52, 34), (82, 52), (112, 60), (142, 78), (172, 94), (202, 86),
           (232, 102), (262, 90), (284, 106)]
    path = [(x + px, base - py * 1.05) for px, py in pts]
    d.line(path, fill=RED, width=4, joint="curve")
    sx = x + 250
    d.ellipse([sx - 24, base - 132, sx + 24, base - 86], outline=(247, 147, 26), width=6)
    bf = ImageFont.truetype(SANS_B, 22)
    d.text((sx - 8, base - 120), "B", font=bf, fill=(247, 147, 26))
    d.line([(x + 208, base - 52), (x + 216, base - 82), (x + 224, base - 40),
            (x + 232, base - 76), (x + 240, base - 46), (x + 248, base - 70)],
           fill=BLUE, width=3, joint="curve")


def gaza_art(d, x, y, w, h):
    """Gaza: helmeted soldier silhouette + UN-style olive-branch circle."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 208, 196))
    d.rectangle([x, y + h - 40, x + w, y + h], fill=(200, 192, 176))
    d.ellipse([x + 26, y + 16, x + 118, y + 108], outline=(46, 92, 60), width=5)
    d.arc([x + 48, y + 34, x + 104, y + 86], 90, 270, fill=(46, 92, 60), width=4)
    d.ellipse([x + 148, y + 34, x + 176, y + 62], fill=(150, 146, 136))
    d.polygon([(x + 162, y + 60), (x + 176, y + 96), (x + 148, y + 96)], fill=(74, 72, 70))
    d.rectangle([x + 150, y + 92, x + 174, y + 118], fill=(74, 72, 70))
    for j in range(2):
        hx = x + 230 + j * 46
        d.rectangle([hx, y + 56, hx + 30, y + 106], fill=(186, 178, 162))
        for r in range(3):
            if r != 1 or j != 1:
                d.rectangle([hx + 6, y + 62 + r * 14, hx + 24, y + 72 + r * 14],
                            fill=(120, 116, 108))
    d.ellipse([x + 320, y + 20, x + 356, y + 56], fill=(240, 238, 232))
    d.line([(x + 338, y + 34), (x + 338, y + 48)], fill=(46, 92, 60), width=3)


def china_art(d, x, y, w, h):
    """Robot export control: robot in a crate with a stop seal."""
    d.rectangle([x, y, x + w, y + h], fill=BOX)
    d.rectangle([x + 30, y + 30, x + 170, y + h - 14], fill=(198, 168, 100))
    d.rectangle([x + 22, y + 16, x + 178, y + 30], fill=(178, 146, 82))
    d.line([(x + 100, y + 30), (x + 100, y + h - 14)], fill=(178, 146, 82), width=3)
    rx, ry = x + 52, y + 52
    d.rounded_rectangle([rx, ry, rx + 96, ry + 84], 10, fill=(150, 158, 170))
    d.rectangle([rx + 24, ry - 18, rx + 72, ry + 4], fill=(150, 158, 170))
    d.ellipse([rx + 40, ry - 26, rx + 56, ry - 10], fill=(214, 60, 24))
    d.ellipse([rx + 14, ry + 16, rx + 44, ry + 40], fill=(240, 244, 250))
    d.ellipse([rx + 52, ry + 16, rx + 82, ry + 40], fill=(240, 244, 250))
    d.ellipse([rx + 24, ry + 24, rx + 34, ry + 32], fill=(30, 34, 44))
    d.ellipse([rx + 62, ry + 24, rx + 72, ry + 32], fill=(30, 34, 44))
    d.rectangle([rx + 22, ry + 50, rx + 74, ry + 66], fill=(90, 98, 112))
    d.ellipse([x + 200, y + 40, x + 296, y + 136], fill=RED)
    sf = ImageFont.truetype(SANS_B, 64)
    d.text((x + 232, y + 54), "=", font=sf, fill=(255, 255, 255))
    d.line([(x + 206, y + 88), (x + 290, y + 88)], fill=(255, 255, 255), width=8)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    mf = fit(d, "THE WORLD IN ONE PAGE", SERIF_B, 84, 840)
    d.text(((W - d.textlength("THE WORLD IN ONE PAGE", font=mf)) / 2, 22),
           "THE WORLD IN ONE PAGE", font=mf, fill=INK)
    df = ImageFont.truetype(SANS_B, 24)
    dateline = "THURSDAY, 3 DECEMBER 2026  ·  WORLD EDITION"
    d.text(((W - d.textlength(dateline, font=df)) / 2, 112), dateline, font=df, fill=RED)
    d.line([(28, 150), (W - 28, 150)], fill=INK, width=4)
    d.line([(28, 156), (W - 28, 156)], fill=INK, width=1)

    # lead: Ukraine
    x, y, w = 28, 172, 964
    y2 = heading(d, x, y, "EUROPE — WAR IN UKRAINE",
                 "Russian drones hit Kyiv; Germany summons ambassador over strike near its embassy",
                 RED, 964, 44)
    art_y = y2 + 2
    ukraine_art(d, 28, art_y, 500, 96)
    bf = ImageFont.truetype(SANS_B, 15)
    d.text((32, art_y + 100), "Drone strikes hit a shopping mall and apartment blocks in Kyiv.",
           font=bf, fill=GREY)
    bx = 560
    body = ("Kyiv: drones struck a shopping centre and apartment blocks, killing four and "
            "injuring 23. One drone blew out the facade of Germany's embassy; Berlin summoned "
            "Moscow's ambassador. Zelenskyy pressed Washington and Europe for interceptors as "
            "attacks intensify.")
    draw_text_block(d, bx, art_y + 2, body, ImageFont.truetype(SERIF, 18), 408, 22,
                    max_lines=5)
    d.line([(28, art_y + 156), (W - 28, art_y + 156)], fill=RULE, width=2)

    # second lead: Gulf
    y3 = art_y + 126
    y4 = heading(d, 28, y3, "MIDDLE EAST", "Iran strikes ships and U.S. drones in the Strait of Hormuz; Houthi debris hits Riyadh tower",
                 RED, 964, 40)
    gulf_art(d, 28, y4 + 2, 500, 90)
    body2 = ("Iranian fire hit tankers and U.S. drones in the Gulf's most sensitive chokepoint "
             "as Trump weighs retaliation; in Riyadh, debris from an intercepted Houthi missile "
             "felled part of a tower, hurting four.")
    draw_text_block(d, 560, y4 + 6, body2, ImageFont.truetype(SERIF, 19), 408, 25, max_lines=6)
    d.text((32, y4 + 94), "The Strait of Hormuz carries a fifth of the world's oil.",
           font=bf, fill=GREY)
    d.line([(28, y4 + 156), (W - 28, y4 + 156)], fill=RULE, width=2)

    # world map band
    y5 = y4 + 126
    wm = ImageFont.truetype(SANS_B, 20)
    d.text((28, y5), "WHERE IT HAPPENED", font=wm, fill=INK)
    world_art(d, 28, y5 + 24, 964, 96)
    lf = ImageFont.truetype(SANS, 16)
    legend = ["Kyiv strikes", "Hormuz attacked", "Riyadh debris", "Gaza plan", "Robot curb"]
    lx = 40
    for i, t in enumerate(legend):
        col = RED if i < 3 else BLUE
        d.ellipse([lx, y5 + 130, lx + 9, y5 + 139], fill=col)
        d.text((lx + 14, y5 + 126), t, font=lf, fill=INK)
        lx += 26 + d.textlength(t, font=lf) + 26
    d.line([(28, y5 + 164), (W - 28, y5 + 164)], fill=RULE, width=2)

    # bottom: three columns
    y6 = y5 + 170
    cw = 304
    cols = [
        ("MONEY & MARKETS", "Bitcoin slides as Nvidia moves swing Wall Street",
         "A sharp bitcoin drop and whipsawing stocks followed Nvidia's swing; "
         "Trump hailed the economy after Fed talk.", market_art, BLUE),
        ("WASHINGTON", "Trump signs permitting bill, floats $1.5T in energy build-out",
         "Faster permits promise a $1.5T energy build-out; tariff threats "
         "on French goods drew a warning from Paris.", gaza_art, BLUE),
        ("ASIA & GAZA", "China curbs robot exports; U.S. floats Gaza troop plan",
         "Beijing curbed advanced-robot exports on security grounds; 500 "
         "U.S. troops could deploy to Gaza within 60 days.", china_art, BLUE),
    ]
    def art_clip(fn, ax, ay, aw, ah):
        tmp = Image.new("RGB", (aw, 108), BOX)
        td = ImageDraw.Draw(tmp)
        fn(td, 0, 0, aw, 108)
        img.paste(tmp.resize((aw, ah)), (ax, ay))

    for i, (kicker, title, body, art, kcol) in enumerate(cols):
        cx = 28 + i * (cw + 26)
        y = heading(d, cx, y6, kicker, title, kcol, cw, 26)
        art_clip(art, cx, y + 2, cw, 72)
        draw_text_block(d, cx, y + 78, body, ImageFont.truetype(SERIF, 15), cw, 19, max_lines=3)
        if i:
            d.line([(cx - 13, y6), (cx - 13, y6 + 150)], fill=RULE, width=1)

    # footer
    ff = ImageFont.truetype(SANS, 16)
    d.text((28, H - 30),
           "Headlines: Kyiv under drone attack · Hormuz under fire · Gaza plan · Bitcoin slides · China robot curb", font=ff, fill=GREY)
    d.text((W - 172, H - 34), "Page 1 · Dec 3, 2026", font=ff, fill=GREY)
    d.line([(28, H - 56), (W - 28, H - 56)], fill=INK, width=4)

    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.png")
    img.save(path, "PNG", optimize=True)
    print(path, os.path.getsize(path))


from PIL import ImageFont
main()
