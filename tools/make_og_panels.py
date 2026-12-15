#!/usr/bin/env python3
"""Build the 1200x630 share images for the RE-201 and RE-301 product pages from the panel photos.

Usage (from the repo root, macOS):  python3 tools/make_og_panels.py
Needs Pillow and the macOS system fonts (Helvetica Neue, Georgia).
Output: og-space-echo-re-201-panel.jpg, og-chorus-echo-re-301-panel.jpg
Same layout as tools/make_og_mpc2000xl.py: text on the left, the product on the right.
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H = 1200, 630
INK = (20, 17, 15)          # --ink
WHITE = (250, 250, 247)
MUTE = (170, 162, 156)
ACCENT = (235, 100, 18)     # --accent

PANELS = [
    # photo, output, small label, big model line, italic lines, sub line
    ("replacement-re201.jpg", "og-space-echo-re-201-panel.jpg",
     "— ROLAND SPACE ECHO", "RE-201", ("replacement", "faceplate."),
     "New metal front panel, original layout"),
    ("replacement-re301.jpg", "og-chorus-echo-re-301-panel.jpg",
     "— ROLAND CHORUS ECHO", "RE-301", ("replacement", "faceplate."),
     "New metal front panel, original layout"),
]

def font(path, size, index=0):
    return ImageFont.truetype(path, size, index=index)

bold = font("/System/Library/Fonts/HelveticaNeue.ttc", 120, index=1)
italic = font("/System/Library/Fonts/Supplemental/Georgia Italic.ttf", 50)
small = font("/System/Library/Fonts/HelveticaNeue.ttc", 22, index=0)

logo = Image.open(os.path.join(ROOT, "logo-light.png")).convert("RGBA")
LW = 230
logo = logo.resize((LW, round(logo.height * LW / logo.width)), Image.LANCZOS)

for src, out, label, model, (it1, it2), sub in PANELS:
    img = Image.new("RGB", (W, H), INK)

    # Photo: square crop scaled to the full height, placed on the right.
    photo = Image.open(os.path.join(ROOT, src)).convert("RGB")
    photo = ImageOps.fit(photo, (H, H), Image.LANCZOS, centering=(0.5, 0.5))
    x0 = W - H
    img.paste(photo, (x0, 0))

    # Fade the photo out towards the text column so the type stays readable.
    fade = Image.new("L", (W, H), 0)
    fd = ImageDraw.Draw(fade)
    for x in range(W):
        a = 255 if x < x0 else max(0, 255 - int((x - x0) * 255 / 300))
        fd.line([(x, 0), (x, H)], fill=a)
    img = Image.composite(Image.new("RGB", (W, H), INK), img, fade)

    dr = ImageDraw.Draw(img)
    dr.text((64, 70), label, font=small, fill=ACCENT)
    dr.text((58, 190), model, font=bold, fill=WHITE)
    dr.text((64, 328), it1, font=italic, fill=ACCENT)
    dr.text((64, 388), it2, font=italic, fill=ACCENT)
    dr.text((64, 470), sub, font=small, fill=MUTE)
    img.paste(logo, (64, H - 60 - logo.height), logo)

    path = os.path.join(ROOT, out)
    img.save(path, "JPEG", quality=85, optimize=True, progressive=True)
    print("wrote", path, img.size, os.path.getsize(path), "bytes")
