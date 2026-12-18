#!/usr/bin/env python3
"""Night-shift operator mission patch.

Retro-futuristic emblem, readable at sleeve size:
a crescent moon cradling a robot head, one eye a
sleeping arc and one a watchful dot -- half the
operator rests, half never blinks. Orbit ring,
three stars for the three shifts, chevrons below
for the hours nobody else wanted. High contrast:
deep navy, cream, signal orange, teal. No words;
a patch should read across a dark room.
"""

import math
import os

# Revision pass: wording tightened, output unchanged.
from PIL import Image, ImageDraw

W = H = 1024
NAVY, CREAM, ORANGE, TEAL = "#10182e", "#f4ead5", "#ff7b33", "#2ec4b6"


def star(d, x, y, s, fill):
    d.polygon([(x, y - s), (x + s // 4, y - s // 4), (x + s, y),
               (x + s // 4, y + s // 4), (x, y + s), (x - s // 4, y + s // 4),
               (x - s, y), (x - s // 4, y - s // 4)], fill=fill)


def draw():
    img = Image.new("RGB", (W, H), "#0a0f1e")
    d = ImageDraw.Draw(img)
    cx, cy = 512, 500
    # patch body: layered rings like stitched borders
    d.ellipse([62, 52, 962, 952], fill=ORANGE)
    d.ellipse([92, 82, 932, 922], fill=CREAM)
    d.ellipse([122, 112, 902, 892], fill=NAVY)
    # stitch dashes on the cream ring
    for ang in range(0, 360, 9):
        x = cx + 388 * math.cos(math.radians(ang))
        y = cy + 388 * math.sin(math.radians(ang))
        d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=NAVY)
    # starfield inside
    for x, y, s in [(240, 260, 20), (790, 240, 24), (720, 700, 18),
                    (270, 720, 16), (512, 190, 15), (180, 480, 13), (850, 480, 13)]:
        star(d, x, y, s, CREAM)
    # orbit ring behind the head
    d.arc([212, 300, 812, 700], 0, 360, fill=TEAL, width=16)
    d.ellipse([782, 452, 828, 498], fill=ORANGE)         # orbiting satellite dot
    # crescent moon cradling from the left
    d.ellipse([252, 252, 772, 772], fill=CREAM)
    d.ellipse([372, 212, 852, 732], fill=NAVY)
    # robot head, front and centre
    d.rounded_rectangle([382, 352, 642, 652], 70, fill=TEAL, outline=NAVY, width=10)
    d.line([(512, 352), (512, 262)], fill=CREAM, width=14)
    d.ellipse([486, 222, 538, 274], fill=ORANGE, outline=NAVY, width=7)
    d.rounded_rectangle([332, 452, 392, 552], 24, fill=ORANGE, outline=NAVY, width=8)
    d.rounded_rectangle([632, 452, 692, 552], 24, fill=ORANGE, outline=NAVY, width=8)
    # face plate
    d.rounded_rectangle([422, 412, 602, 592], 48, fill=NAVY)
    d.arc([452, 462, 502, 512], 15, 165, fill=CREAM, width=11)   # sleeping eye
    d.ellipse([542, 472, 578, 508], fill=ORANGE)                 # watchful eye
    d.ellipse([552, 482, 568, 498], fill=CREAM)
    for i in range(4):                                           # mouth grille
        x = 472 + i * 24
        d.line([(x, 548), (x, 572)], fill=TEAL, width=9)
    # chest chevrons: the unwanted hours, worn proudly
    for i, col in enumerate([ORANGE, CREAM, TEAL]):
        y = 712 + i * 44
        d.polygon([(392, y), (512, y + 52), (632, y), (632, y + 30),
                   (512, y + 82), (392, y + 30)], fill=col)
    # three shift stars along the bottom arc
    for ang in (125, 90, 55):
        x = cx + 330 * math.cos(math.radians(ang))
        y = cy + 330 * math.sin(math.radians(ang))
        star(d, x, y, 26, ORANGE)
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    draw().save(os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
