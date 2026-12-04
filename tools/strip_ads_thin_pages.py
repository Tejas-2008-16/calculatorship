#!/usr/bin/env python3
"""Remove AdSense script and .ad-slot-reserved blocks from thin/utility pages."""

import argparse
import re
from pathlib import Path

TARGET_FILES = [
    "404.html",
    "contact.html",
    "about.html",
    "privacy.html",
    "terms.html",
    "cookies.html",
    "disclaimer.html",
    "editorial-policy.html",
    "corrections.html",
    "calculators.html",
    "sitemap.html",
    "styleguide.html",
    "blog.html",
]

ADSENSE_SCRIPT_RE = re.compile(
    r'\s*<script\b[^>]*pagead2\.googlesyndication\.com[^>]*ca-pub-7598871729388798[^>]*>\s*</script>',
    re.IGNORECASE | re.DOTALL,
)

# Matches <div ... class="...ad-slot-reserved..." ...>...</div> (non-nested)
AD_SLOT_DIV_RE = re.compile(
    r'\s*<div\b[^>]*class=["\'][^"\']*\bad-slot-reserved\b[^"\']*["\'][^>]*>.*?</div>',
    re.IGNORECASE | re.DOTALL,
)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true", help="Do not modify files")
    args = parser.parse_args()

    root = Path(".")
    modified_files = []
    total_scripts_removed = 0
    total_slots_removed = 0

    for fname in TARGET_FILES:
        path = root / fname
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        new_text, scripts_removed = ADSENSE_SCRIPT_RE.subn("", text)
        new_text, slots_removed = AD_SLOT_DIV_RE.subn("", new_text)

        if scripts_removed > 0 or slots_removed > 0:
            modified_files.append((fname, scripts_removed, slots_removed))
            total_scripts_removed += scripts_removed
            total_slots_removed += slots_removed
            if not args.dry_run:
                path.write_text(new_text, encoding="utf-8")

    mode = "DRY RUN" if args.dry_run else "APPLIED"
    print(f"[{mode}] Files to modify ({len(modified_files)}):")
    for fname, sc, sl in modified_files:
        print(f"  {fname}: scripts={sc}, ad_slots={sl}")
    print(f"Total: {len(modified_files)} files, {total_scripts_removed} scripts removed, {total_slots_removed} ad-slot blocks removed")


if __name__ == "__main__":
    main()
