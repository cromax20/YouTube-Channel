#!/usr/bin/env python3
"""Generate channel branding: avatar, banner, watermark.

    python engine/branding.py   ->  assets/branding/*.png
"""
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from draw import *  # noqa: E402,F401,F403

OUT = os.path.join(HERE, "..", "assets", "branding")


def save(cv, name, size=None):
    im = cv.final()
    if size:
        im = im.resize(size, Image.LANCZOS)
    im.save(os.path.join(OUT, name))
    print("wrote", name, im.size)


def avatar():
    cv = Canvas(bg="yellow", w=800, h=800)
    cv.circle((400, 400), 360, fill=(255, 226, 120), outline=None)
    # Max's big head + shoulders
    cv.stroke([(400, 640), (400, 900)], 26)
    cv.stroke([(400, 700), (220, 860)], 26)
    cv.stroke([(400, 700), (580, 860)], 26)
    cv.circle((400, 380), 230, fill="white", outline=INK, w=24)
    draw_face(cv, (400, 380), 230, "excited", 0.4)
    sparkle(cv, (680, 150), 55)
    sparkle(cv, (130, 220), 35)
    save(cv, "avatar.png")


def banner():
    # 2560x1440 total; safe area for all devices = central 1546x423
    W2, H2 = 2560, 1440
    cv = Canvas(bg="yellow", w=W2, h=H2)
    cx, cy = W2 / 2, H2 / 2
    # soft band behind the safe area
    cv.rect((0, cy - 300, W2, cy + 300), fill=(255, 226, 120), outline=None)
    # decorations outside the safe area (visible on TV / desktop only)
    brain(cv, (330, 420), 0.9)
    bulb(cv, (2230, 380), 1.1)
    monster(cv, (2250, 1080), 1.0)
    heart(cv, (360, 1060), 140, "red")
    clock(cv, (720, 1180), 90, 11, 0)
    phone_big(cv, (1880, 1180), 0.45, notif=3)
    effects(cv, "questions", (720, 260), 1.3)
    sparkle(cv, (1900, 250), 50)
    # safe area content
    figure(cv, cx - 590, cy + 190, s=1.05, pose="wave", face="excited", shadow=False)
    cv.text((cx + 70, cy - 60), "MIND DOODLES", 170, "bold", c="white", stroke=12, stroke_c=INK)
    cv.text((cx + 70, cy + 80), "Psychology explained with stick figures", 66, "hand")
    label(cv, (cx + 70, cy + 165), "New video every week", size=44, fill="white")
    save(cv, "banner.png")


def watermark():
    cv = Canvas(bg=(255, 0, 255), w=300, h=300)
    cv.circle((150, 150), 140, fill="red", outline="white", w=12)
    cv.circle((150, 118), 56, fill="white", outline=INK, w=8)
    draw_face(cv, (150, 118), 56, "happy", 0)
    cv.text((150, 226), "SUBSCRIBE", 38, "bold", c="white")
    im = cv.final().convert("RGBA")
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if r > 200 and b > 200 and g < 90:
                px[x, y] = (0, 0, 0, 0)
    im.resize((150, 150), Image.LANCZOS).save(os.path.join(OUT, "watermark.png"))
    print("wrote watermark.png (150, 150)")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    avatar()
    banner()
    watermark()
