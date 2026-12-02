"""Idempotent codemod to standardize OG image, favicons, and remove old OG image files."""

import os
import re

from seo_snapshot import collect_html_files

OG_URL = "https://www.calculatorship.in/images/og-default.jpg"
OG_ALT = "Calculatorship — Free Indian Personal Finance Calculators & Guides"


def process_html(content: str) -> str:
    content = re.sub(
        r'(<meta\b[^>]*property=["\']og:image["\'][^>]*content=["\'])[^"\']*(["\'])',
        rf"\g<1>{OG_URL}\2",
        content,
        flags=re.IGNORECASE,
    )
    content = re.sub(
        r'(<meta\b[^>]*name=["\']twitter:image["\'][^>]*content=["\'])[^"\']*(["\'])',
        rf"\g<1>{OG_URL}\2",
        content,
        flags=re.IGNORECASE,
    )
    if 'property="og:image"' not in content and "property='og:image'" not in content:
        og_block = (
            f'  <meta property="og:image" content="{OG_URL}">\n'
            f'  <meta property="og:image:width" content="1200">\n'
            f'  <meta property="og:image:height" content="630">\n'
            f'  <meta property="og:image:alt" content="{OG_ALT}">\n'
            f'  <meta name="twitter:image" content="{OG_URL}">\n'
        )
        content = re.sub(r"</head>", og_block + "</head>", content, count=1, flags=re.IGNORECASE)
    return content


def main() -> None:
    files = collect_html_files(".")
    changed = 0
    for rel in files:
        with open(rel, "r", encoding="utf-8", errors="replace") as fp:
            orig = fp.read()
        updated = process_html(orig)
        if updated != orig:
            with open(rel, "w", encoding="utf-8") as fp:
                fp.write(updated)
            changed += 1

    # Remove any other og-* images in images/
    removed = 0
    if os.path.isdir("images"):
        for f in os.listdir("images"):
            if f.lower().startswith("og-") and f != "og-default.jpg":
                os.remove(os.path.join("images", f))
                removed += 1

    print(f"apply_brand: updated {changed}/{len(files)} HTML files, removed {removed} old OG images.")


if __name__ == "__main__":
    main()
