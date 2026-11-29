#!/usr/bin/env python3
"""Generate responsive 480w, 768w, 1200w WebP hero images from 1600x900 editorial masters."""

import glob
import os
from PIL import Image, ImageDraw

os.makedirs("images", exist_ok=True)

# Editorial palette strictly from css/tokens.css
PAPER = (251, 248, 243)      # #FBF8F3
BAND = (244, 239, 230)       # #F4EFE6
SUBTLE = (226, 218, 203)     # #E2DACB
ACCENT = (15, 107, 79)       # #0F6B4F
ACCENT_SOFT = (232, 243, 238)# #E8F3EE
SECONDARY = (180, 105, 30)   # #B4691E
SEC_SOFT = (253, 244, 231)   # #FDF4E7
INK = (27, 27, 31)           # #1B1B1F

def draw_master(theme):
    """Draw a 1600x900 flat editorial illustration (no text, no people, no logos)."""
    img = Image.new("RGB", (1600, 900), BAND)
    d = ImageDraw.Draw(img)

    # Subtle notebook grid lines
    for y in range(120, 840, 90):
        d.line([(80, y), (1520, y)], fill=SUBTLE, width=2)

    if theme == "sip":
        # Rising geometric steps + soft botanical arc
        d.ellipse([980, 140, 1460, 620], fill=ACCENT_SOFT)
        bars = [(300, 560, 420, 740), (480, 470, 600, 740), (660, 360, 780, 740), (840, 230, 960, 740)]
        for x1, y1, x2, y2 in bars:
            d.rounded_rectangle([x1, y1, x2, y2], radius=14, fill=ACCENT)
        d.ellipse([1040, 260, 1340, 560], fill=SECONDARY)
        d.ellipse([1120, 340, 1420, 640], fill=PAPER)
    elif theme == "tax":
        # Abstract shield + ledger columns
        d.rounded_rectangle([240, 160, 940, 740], radius=24, fill=PAPER, outline=SUBTLE, width=4)
        for ry in (260, 360, 460, 560):
            d.rounded_rectangle([320, ry, 760, ry + 32], radius=8, fill=SUBTLE)
        d.polygon([(1120, 180), (1380, 260), (1340, 560), (1120, 720), (900, 560), (860, 260)], fill=ACCENT)
        d.ellipse([1040, 340, 1200, 500], fill=SECONDARY)
    elif theme == "gold":
        # Stacked bullion trapezoids + balance arc
        d.ellipse([520, 120, 1080, 680], fill=SEC_SOFT)
        d.polygon([(380, 680), (760, 680), (700, 540), (440, 540)], fill=SECONDARY)
        d.polygon([(820, 680), (1200, 680), (1140, 540), (880, 540)], fill=SECONDARY)
        d.polygon([(600, 500), (980, 500), (920, 360), (660, 360)], fill=ACCENT)
    elif theme == "loans":
        # Architectural arch + amortisation steps
        d.rounded_rectangle([260, 200, 780, 740], radius=240, fill=ACCENT_SOFT)
        d.rounded_rectangle([340, 280, 700, 740], radius=180, fill=ACCENT)
        for i in range(4):
            x = 880 + i * 110
            y = 320 + i * 95
            d.rounded_rectangle([x, y, x + 85, 740], radius=10, fill=SECONDARY if i % 2 else INK)
    else:
        # Horizon / compounding rings (fixed income & retirement)
        d.ellipse([480, 130, 1120, 770], fill=ACCENT_SOFT)
        d.ellipse([580, 230, 1020, 670], fill=ACCENT)
        d.ellipse([680, 330, 920, 570], fill=SECONDARY)
        d.rounded_rectangle([240, 620, 1360, 740], radius=16, fill=PAPER, outline=SUBTLE, width=3)

    return img

def classify_theme(slug):
    s = slug.lower()
    if any(k in s for k in ("tax", "80c", "80d", "elss", "itr", "hra", "crypto", "54f", "gift", "freelancer")):
        return "tax"
    if any(k in s for k in ("gold", "silver")):
        return "gold"
    if any(k in s for k in ("loan", "credit", "emi")):
        return "loans"
    if any(k in s for k in ("sip", "mutual", "nifty", "ipo", "portfolio", "direct")):
        return "sip"
    return "savings"

def main():
    LEGAL_OR_UTILITY = {
        "about.html", "author.html", "contact.html", "cookies.html",
        "corrections.html", "disclaimer.html", "editorial-policy.html",
        "privacy.html", "terms.html", "blog.html", "calculators.html", "sitemap.html", "404.html"
    }
    guides = [
        f for f in sorted(glob.glob("*.html"))
        if f not in LEGAL_OR_UTILITY and f != "index.html" and "calculator" not in f
        and f not in ("goal.html", "lumpsum.html", "step-up.html", "budget-planner.html")
    ]
    count = 0
    for f in guides:
        slug = f[:-5]
        theme = classify_theme(slug)
        master = draw_master(theme)
        for w in (480, 768, 1200):
            h = round(w * 900 / 1600)
            resized = master.resize((w, h), Image.Resampling.LANCZOS)
            out_p = os.path.join("images", f"{slug}-hero-{w}.webp")
            resized.save(out_p, "WEBP", quality=82, method=6)
        count += 1
    print(f"Generated responsive 480/768/1200 WebP hero images for {count} guides in /images/")

if __name__ == "__main__":
    main()
