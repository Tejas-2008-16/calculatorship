import glob
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES_DIR = os.path.join(ROOT, "src", "pages")
COVERS_DIR = os.path.join(ROOT, "assets", "covers")
OG_DIR = os.path.join(ROOT, "assets", "og")

os.makedirs(COVERS_DIR, exist_ok=True)
os.makedirs(OG_DIR, exist_ok=True)


def infer_category(slug: str, title: str) -> str:
    s = (slug + " " + title).lower()
    if any(k in s for k in ("tax", "80c", "80d", "80g", "80gg", "80ccd", "hra", "salary", "ctc", "itr", "ais", "tis", "26as", "tcs", "tds", "gratuity", "leave-encashment", "pay-commission", "freelancer", "dividend", "54ec", "54f", "gift-tax")):
        return "TAX & SALARY"
    if any(k in s for k in ("loan", "emi", "fd", "rd", "ppf", "epf", "scss", "ssy", "kvp", "nsc", "pomis", "potd", "rbi-", "treasury", "emergency-fund", "credit-score", "simple-interest", "compound-interest", "inflation")):
        return "LOANS & SAVINGS"
    return "INVESTING & WEALTH"


def wrap_title(title: str, max_len: int = 38):
    words = title.split()
    lines, cur = [], []
    for w in words:
        if sum(len(x) + 1 for x in cur) + len(w) > max_len and cur:
            lines.append(" ".join(cur))
            cur = [w]
        else:
            cur.append(w)
    if cur:
        lines.append(" ".join(cur))
    return lines[:3]


def make_svg(slug: str, title: str, cat: str, width: int, height: int) -> str:
    clean_title = title.replace(" — Calculatorship", "").replace(" | Calculatorship", "").strip()
    lines = wrap_title(clean_title, 34 if width == 1200 else 30)
    y0 = 260 if len(lines) == 1 else (230 if len(lines) == 2 else 200)
    tspans = "\n    ".join(
        f'<text x="80" y="{y0 + i * 64}" fill="#FFFFFF" font-family="Georgia, serif" font-size="48" font-weight="700">{html.escape(line)}</text>'
        for i, line in enumerate(lines)
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(clean_title)}">
  <rect width="{width}" height="{height}" fill="#0B2545"/>
  <rect x="0" y="0" width="{width}" height="8" fill="#047857"/>
  <text x="80" y="130" fill="#34D399" font-family="system-ui, sans-serif" font-size="22" font-weight="700" letter-spacing="3">{html.escape(cat)}</text>
  {tspans}
  <line x1="80" y1="{height - 110}" x2="{width - 80}" y2="{height - 110}" stroke="#1E3A5F" stroke-width="2"/>
  <text x="80" y="{height - 62}" fill="#CBD8E6" font-family="system-ui, sans-serif" font-size="22" font-weight="600">Calculatorship.in — Indian Personal Finance</text>
</svg>
'''


def main():
    njk_files = sorted(glob.glob(os.path.join(PAGES_DIR, "*.njk")))
    updated = 0
    for path in njk_files:
        raw = open(path, "r", encoding="utf-8").read()
        if not raw.startswith("---json"):
            continue
        parts = raw.split("\n---\n", 1)
        fm = json.loads(parts[0].replace("---json", "", 1).strip())
        body = parts[1]
        slug = fm.get("slug", os.path.basename(path).replace(".njk", ""))
        title = fm.get("title", "Calculatorship")
        cat = infer_category(slug, title)

        # Generate SVG cover & OG
        with open(os.path.join(COVERS_DIR, f"{slug}.svg"), "w", encoding="utf-8") as f:
            f.write(make_svg(slug, title, cat, 1200, 675))
        with open(os.path.join(OG_DIR, f"{slug}.svg"), "w", encoding="utf-8") as f:
            f.write(make_svg(slug, title, cat, 1200, 630))

        # Update frontmatter ogImage and jsonLd image references
        fm["ogImage"] = f"https://www.calculatorship.in/assets/og/{slug}.svg"
        if fm.get("jsonLd"):
            fm["jsonLd"] = re.sub(
                r"https://www\.calculatorship\.in/images/[^\"'\\]+",
                f"https://www.calculatorship.in/assets/covers/{slug}.svg",
                fm["jsonLd"],
            )

        # Replace any <picture>...</picture> or <img src="/images/..."> in body
        new_body = re.sub(
            r'<picture\b[^>]*>.*?</picture>',
            f'<img class="article-cover-svg" src="/assets/covers/{slug}.svg" alt="{html.escape(title)}" width="1200" height="675" loading="lazy">',
            body,
            flags=re.S | re.I,
        )
        new_body = re.sub(
            r'(/images/[^"\')\s]+\.(?:webp|png|jpg|jpeg))',
            f'/assets/covers/{slug}.svg',
            new_body,
            flags=re.I,
        )

        with open(path, "w", encoding="utf-8") as f:
            f.write("---json\n")
            f.write(json.dumps(fm, indent=2, ensure_ascii=False))
            f.write("\n---\n")
            f.write(new_body)
        updated += 1

    print(f"Generated SVG covers & OG images and updated {updated} pages.")


if __name__ == "__main__":
    main()
