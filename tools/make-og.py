#!/usr/bin/env python3
"""Render 1200x630 OG JPG images (<300KB) for every page into /og/<slug>.jpg and /og-image.jpg."""

import glob
import os
import textwrap
from bs4 import BeautifulSoup
from PIL import Image, ImageDraw, ImageFont

os.makedirs("og", exist_ok=True)

PAPER = (251, 248, 243)   # #FBF8F3
BAND = (244, 239, 230)    # #F4EFE6
SUBTLE = (226, 218, 203)  # #E2DACB
ACCENT = (15, 107, 79)    # #0F6B4F
SEC = (180, 105, 30)      # #B4691E
INK = (27, 27, 31)        # #1B1B1F
MUTED = (100, 100, 110)   # #64646E

def load_font(size, serif=False):
    candidates = (
        ["C:/Windows/Fonts/georgia.ttf", "C:/Windows/Fonts/times.ttf"]
        if serif
        else ["C:/Windows/Fonts/segoeui.ttf", "C:/Windows/Fonts/arial.ttf"]
    )
    for p in candidates:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()

FONT_TITLE = load_font(54, serif=True)
FONT_CAT = load_font(22, serif=False)
FONT_BRAND = load_font(28, serif=True)
FONT_URL = load_font(22, serif=False)

def render_og(title, category, out_path):
    img = Image.new("RGB", (1200, 630), PAPER)
    d = ImageDraw.Draw(img)

    # Top accent bar & notebook rule
    d.rectangle([0, 0, 1200, 14], fill=ACCENT)
    d.rectangle([72, 64, 1128, 566], fill=BAND, outline=SUBTLE, width=2)

    # Logo mark
    d.rounded_rectangle([112, 104, 160, 152], radius=10, fill=ACCENT)
    for bx, ty in [(124, 126), (133, 118), (142, 122), (150, 112)]:
        d.line([(bx, 140), (bx, ty)], fill=PAPER, width=4)
    d.text((176, 112), "Calculatorship", fill=INK, font=FONT_BRAND)

    # Category pill
    d.text((112, 196), category.upper(), fill=SEC, font=FONT_CAT)

    # Wrapped title inside safe margins
    lines = textwrap.wrap(title, width=32)[:3]
    y = 248
    for ln in lines:
        d.text((112, y), ln, fill=INK, font=FONT_TITLE)
        y += 72

    # Footer URL
    d.line([(112, 496), (1088, 496)], fill=SUBTLE, width=2)
    d.text((112, 514), "www.calculatorship.in  ·  Indian Personal Finance & Calculators", fill=MUTED, font=FONT_URL)

    img.save(out_path, "JPEG", quality=86, optimize=True)

def main():
    files = sorted(glob.glob("*.html") + glob.glob("guides/*.html"))
    count = 0
    for f in files:
        fn = f.replace("\\", "/")
        if fn == "404.html":
            continue
        soup = BeautifulSoup(open(fn, "r", encoding="utf-8").read(), "html.parser")
        title = soup.title.get_text(" ", strip=True) if soup.title else "Calculatorship"
        if fn == "index.html":
            cat = "SIP Calculator & Tools"
            out_p = "og-image.jpg"
        elif fn.startswith("guides/"):
            cat = "Topic Hub"
            slug = fn.replace("/", "-")[:-5]
            out_p = os.path.join("og", f"{slug}.jpg")
        elif "calculator" in fn or fn in ("goal.html", "lumpsum.html", "step-up.html", "budget-planner.html"):
            cat = "Interactive Calculator"
            out_p = os.path.join("og", f"{fn[:-5]}.jpg")
        else:
            cat = "Reference Guide"
            out_p = os.path.join("og", f"{fn[:-5]}.jpg")
        render_og(title, cat, out_p)
        count += 1
    for old in ("og-image.webp", "og-image.png"):
        if os.path.exists(old):
            os.remove(old)
            print("Deleted old OG:", old)
    print(f"Generated {count} 1200x630 OG JPG images")

if __name__ == "__main__":
    main()
