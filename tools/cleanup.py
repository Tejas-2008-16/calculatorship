#!/usr/bin/env python3
"""Cleanup repeated boilerplate sentences from page bodies and audit 2026-11-30 dates."""

import argparse
import csv
import re
from pathlib import Path

REPEATED_PATTERNS = [
    re.compile(r"Tejas Waghmare\s*[—–-]\s*student and personal-finance writer at Calculatorship\.?", re.IGNORECASE),
    re.compile(r"You can cross-check all figures using the official primary sources listed at the bottom[^<.]*\.?", re.IGNORECASE),
    re.compile(r"All tax slabs, limits, and interest rates in this guide are checked against[^<.]*\.?", re.IGNORECASE),
    re.compile(r"Report it on our contact page\s*\(logged under our corrections policy\)\.?", re.IGNORECASE),
    re.compile(r"This interactive calculator requires JavaScript[^<.]*\.?\s*(?:Default worked results and formulas are shown below\.?)?", re.IGNORECASE),
    re.compile(r"Adjust the rate and tenure inputs conservatively[^<.]*\.?", re.IGNORECASE),
]

FOOTER_NOTE = '<p class="footer-note">Educational content by Tejas Waghmare, verified against official Indian primary sources. <a href="/corrections">Corrections</a>.</p>'


def extract_dates_for_csv(html: str) -> tuple[str, str]:
    pub = ""
    rev = ""
    m_pub = re.search(r"Published\s*:?\s*([0-9]{4}-[0-9]{2}-[0-9]{2}|[0-9]{1,2}\s+[A-Za-z]+\s+[0-9]{4}|[A-Za-z]+\s+[0-9]{1,2},?\s+[0-9]{4})", html, re.I)
    if m_pub:
        pub = m_pub.group(1).strip()
    m_rev = re.search(r"(?:Last reviewed|Updated)\s*:?\s*([0-9]{4}-[0-9]{2}-[0-9]{2}|[0-9]{1,2}\s+[A-Za-z]+\s+[0-9]{4}|[A-Za-z]+\s+[0-9]{1,2},?\s+[0-9]{4})", html, re.I)
    if m_rev:
        rev = m_rev.group(1).strip()
    return pub, rev


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    root = Path(".")
    html_files = sorted(root.glob("*.html"))

    files_cleaned = 0
    removals_by_pattern = [0] * len(REPEATED_PATTERNS)
    footer_added = 0
    date_audit_rows = []

    for p in html_files:
        text = p.read_text(encoding="utf-8", errors="replace")

        # B) Date audit (do not modify dates)
        if "2026-11-30" in text:
            pub, rev = extract_dates_for_csv(text)
            date_audit_rows.append((p.name, pub, rev))

        # A) Remove repeated patterns outside <footer>
        footer_match = re.search(r"<footer\b[^>]*>.*?</footer>", text, flags=re.DOTALL | re.IGNORECASE)
        if footer_match:
            body_part = text[:footer_match.start()]
            footer_part = footer_match.group(0)
            tail_part = text[footer_match.end():]
        else:
            body_part = text
            footer_part = ""
            tail_part = ""

        file_changed = False
        for idx, pat in enumerate(REPEATED_PATTERNS):
            body_part, count = pat.subn("", body_part)
            if count > 0:
                removals_by_pattern[idx] += count
                file_changed = True

        # Clean up empty <p> tags left behind
        if file_changed:
            body_part = re.sub(r"<p>\s*</p>", "", body_part, flags=re.IGNORECASE)
            files_cleaned += 1

        # Add short footer note once if footer exists and note not already there
        if footer_part and "footer-note" not in footer_part:
            footer_part = re.sub(r"</footer>", f"  {FOOTER_NOTE}\n</footer>", footer_part, count=1, flags=re.IGNORECASE)
            footer_added += 1

        new_text = body_part + footer_part + tail_part
        if not args.dry_run and new_text != text:
            p.write_text(new_text, encoding="utf-8")

    # Write date_audit.csv (always write or only on apply? Let's write on apply, or both)
    if not args.dry_run:
        csv_path = root / "tools" / "date_audit.csv"
        with csv_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["file", "published", "last_reviewed"])
            writer.writerows(date_audit_rows)

    mode = "DRY RUN" if args.dry_run else "APPLIED"
    print(f"[{mode}] Files with repeated text removed: {files_cleaned}")
    print(f"[{mode}] Total pattern removals: {sum(removals_by_pattern)} (breakdown: {removals_by_pattern})")
    print(f"[{mode}] Footers updated with short note: {footer_added}")
    print(f"[{mode}] Pages with 2026-11-30 for date_audit.csv: {len(date_audit_rows)}")


if __name__ == "__main__":
    main()
