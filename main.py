#!/usr/bin/env python3
"""Deterministic make.fun entry: one image summing up 3 December 2026 world news."""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.environ.get("OUTPUT_PATH") or (sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png")

BG = (10, 14, 24)
PAPER = (244, 238, 226)
INK = (18, 20, 28)
RED = (214, 48, 49)
ORANGE = (245, 124, 0)
GOLD = (255, 193, 7)
BLUE = (30, 96, 180)
TEAL = (0, 150, 136)
PURPLE = (94, 53, 177)
GREY = (92, 99, 112)


def font(size, bold=False):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, width, leading=6, align="left"):
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        tx = x
        if align == "center":
            tx = x + (width - draw.textlength(line, font=fnt)) / 2
        draw.text((tx, y), line, font=fnt, fill=fill)
        bbox = draw.textbbox((tx, y), line, font=fnt)
        y += (bbox[3] - bbox[1]) + leading
    return y


def panel(draw, box, color, kicker, headline, body):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=24, fill=PAPER)
    draw.rounded_rectangle((x0, y0, x1, y0 + 54), radius=24, fill=color)
    draw.rectangle((x0, y0 + 30, x1, y0 + 54), fill=color)
    draw.text((x0 + 24, y0 + 13), kicker, font=font(25, True), fill=(255, 255, 255))
    y = text_block(draw, (x0 + 24, y0 + 72), headline, font(39, True), INK, x1 - x0 - 48, 4)
    text_block(draw, (x0 + 24, y + 8), body, font(25), GREY, x1 - x0 - 48, 5)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Globe arcs and orbit lines.
    for r, col in [(470, (24, 42, 74)), (390, (20, 58, 92)), (300, (18, 74, 104))]:
        d.ellipse((512 - r, 500 - r, 512 + r, 500 + r), outline=col, width=3)
    for i in range(-3, 4):
        d.arc((90, 120 + i * 18, 934, 880 - i * 18), start=200, end=340, fill=(35, 72, 112), width=2)
        d.arc((90, 120 + i * 18, 934, 880 - i * 18), start=20, end=160, fill=(35, 72, 112), width=2)

    d.text((48, 34), "THURSDAY 3 DECEMBER 2026", font=font(31, True), fill=GOLD)
    d.text((48, 76), "THE WORLD", font=font(92, True), fill=(255, 255, 255))
    d.text((48, 166), "IN ONE IMAGE", font=font(92, True), fill=(255, 255, 255))
    d.rectangle((52, 272, 972, 282), fill=RED)
    d.text((52, 296), "War, chips, climate and shifting alliances collide.", font=font(34, True), fill=(220, 228, 240))

    panel(d, (48, 356, 500, 610), RED, "EUROPE", "Russian strikes hit Ukraine", "Kyiv and Kharkiv attacks leave dozens dead, German embassy damaged.")
    panel(d, (524, 356, 976, 610), ORANGE, "MIDDLE EAST", "Drone probe shakes Gulf bases", "US review asks how an Iranian drone evaded radar in Kuwait strike.")
    panel(d, (48, 634, 500, 888), BLUE, "TECHNOLOGY", "Nvidia faces Senate heat", "Jensen Huang questioned over China chip sales and board scrutiny.")
    panel(d, (524, 634, 976, 888), TEAL, "PLANET + POWER", "El Nino record, alliances shift", "Strongest El Nino on record as China and North Korea draw closer.")

    d.rounded_rectangle((48, 912, 976, 976), radius=18, fill=(255, 255, 255))
    d.text((72, 932), "ALSO: UAE exits Sudan group  |  Ford recalls 704k vehicles", font=font(27, True), fill=INK)

    out_dir = os.path.dirname(os.path.abspath(OUT))
    os.makedirs(out_dir, exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
