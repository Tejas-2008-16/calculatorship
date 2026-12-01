"""Verify single OG image across all HTML files and on disk."""

import os
import re
import sys

from seo_snapshot import collect_html_files

OG_URL = "https://www.calculatorship.in/images/og-default.jpg"
OG_PATH = "images/og-default.jpg"


def main() -> int:
    if not os.path.exists(OG_PATH):
        print(f"FAIL: {OG_PATH} does not exist.")
        return 1
    size = os.path.getsize(OG_PATH)
    if size >= 200_000:
        print(f"FAIL: {OG_PATH} is {size} bytes (>= 200 KB).")
        return 1

    other_ogs = [f for f in os.listdir("images") if f.lower().startswith("og-") and f != "og-default.jpg"]
    if other_ogs:
        print(f"FAIL: Other OG images remain: {other_ogs}")
        return 1

    files = collect_html_files(".")
    errors = []
    for rel in files:
        with open(rel, "r", encoding="utf-8", errors="replace") as fp:
            html = fp.read()
        matches = re.findall(r'<meta\b[^>]*property=["\']og:image["\'][^>]*content=["\']([^"\']*)["\']', html, re.I)
        if matches != [OG_URL]:
            errors.append(f"{rel}: og:image={matches}")

    if errors:
        print("FAIL:", errors[:10])
        return 1

    print(f"CHECK_OG PASSED: {len(files)} files use {OG_URL} ({size} bytes).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
