#!/usr/bin/env python3
"""Build the 1200x630 share image for /mpc2000xl-enclosure/ from the CAD drawing.

Usage (from the repo root, macOS):  python3 tools/make_og_mpc2000xl.py
Needs Pillow and the macOS system fonts (Helvetica Neue, Georgia); output: og-mpc2000xl-enclosure.jpg
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1200, 630
INK = (20, 17, 15)          # --ink
LINE = (236, 230, 220)      # drawing lines on dark
MUTE = (170, 162, 156)
ACCENT = (235, 100, 18)     # --accent

def font(path, size, index=0):
    return ImageFont.truetype(path, size, index=index)

bold = font("/System/Library/Fonts/HelveticaNeue.ttc", 92, index=1)
italic = font("/System/Library/Fonts/Supplemental/Georgia Italic.ttf", 50)
small = font("/System/Library/Fonts/HelveticaNeue.ttc", 22, index=0)

img = Image.new("RGB", (W, H), INK)

# Drawing: top view only, lines turned light on the dark background.
d = Image.open(os.path.join(ROOT, "mpc2000xl-drawing-dimensions.png")).convert("L")
top = d.crop((40, 0, 1165, 905))
top = ImageOps.invert(top)                       # white lines on black
scale = 560 / top.height
top = top.resize((round(top.width * scale), 560), Image.LANCZOS)
tint = Image.new("RGB", top.size, LINE)
mask = top.point(lambda v: min(255, int(v * 1.15)))
x0 = W - top.width - 10
img.paste(tint, (x0, 35), mask)

# Fade the drawing out towards the text column so the type stays readable.
fade = Image.new("L", (W, H), 0)
fd = ImageDraw.Draw(fade)
for x in range(W):
    a = 255 if x < x0 + 40 else max(0, 255 - int((x - x0 - 40) * 255 / 260))
    fd.line([(x, 0), (x, H)], fill=a)
img = Image.composite(Image.new("RGB", (W, H), INK), img, fade.point(lambda v: int(v * 0.9)))

dr = ImageDraw.Draw(img)
dr.text((64, 70), "— IN PROGRESS", font=small, fill=ACCENT)
dr.text((60, 210), "MPC2000XL", font=bold, fill=(250, 250, 247))
dr.text((64, 318), "replacement", font=italic, fill=ACCENT)
dr.text((64, 378), "enclosure.", font=italic, fill=ACCENT)
dr.text((64, 470), "Sheet-metal top panel with folded sides", font=small, fill=MUTE)

logo = Image.open(os.path.join(ROOT, "logo-light.png")).convert("RGBA")
lw = 230
logo = logo.resize((lw, round(logo.height * lw / logo.width)), Image.LANCZOS)
img.paste(logo, (64, H - 60 - logo.height), logo)

out = os.path.join(ROOT, "og-mpc2000xl-enclosure.jpg")
img.save(out, "JPEG", quality=85, optimize=True, progressive=True)
print("wrote", out, img.size, os.path.getsize(out), "bytes")
