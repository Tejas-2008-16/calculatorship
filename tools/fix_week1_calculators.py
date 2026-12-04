#!/usr/bin/env python3
"""Audit and fix the 20 standalone calculator pages, vercel.json, sitemap.xml, and internal links."""

import argparse
import json
import re
from pathlib import Path

SLUGS = [
    "sip",
    "lumpsum",
    "step-up",
    "goal",
    "fd-calculator",
    "emi-calculator",
    "ppf-calculator",
    "swp-calculator",
    "epf-calculator",
    "income-tax-calculator",
    "hra-calculator",
    "gratuity-calculator",
    "gst-calculator",
    "nps-calculator",
    "ssy-calculator",
    "scss-calculator",
    "inflation-calculator",
    "cagr-calculator",
    "simple-interest-calculator",
    "compound-interest-calculator",
]

# Map from /?calc=<key> to standalone slug (if different or same)
CALC_QUERY_TO_SLUG = {
    "sip": "sip",
    "lumpsum": "lumpsum",
    "step-up": "step-up",
    "stepup": "step-up",
    "goal": "goal",
    "fd": "fd-calculator",
    "fd-calculator": "fd-calculator",
    "emi": "emi-calculator",
    "emi-calculator": "emi-calculator",
    "ppf": "ppf-calculator",
    "ppf-calculator": "ppf-calculator",
    "swp": "swp-calculator",
    "swp-calculator": "swp-calculator",
    "epf": "epf-calculator",
    "epf-calculator": "epf-calculator",
    "tax": "income-tax-calculator",
    "income-tax": "income-tax-calculator",
    "income-tax-calculator": "income-tax-calculator",
    "hra": "hra-calculator",
    "hra-calculator": "hra-calculator",
    "gratuity": "gratuity-calculator",
    "gratuity-calculator": "gratuity-calculator",
    "gst": "gst-calculator",
    "gst-calculator": "gst-calculator",
    "nps": "nps-calculator",
    "nps-calculator": "nps-calculator",
    "ssy": "ssy-calculator",
    "ssy-calculator": "ssy-calculator",
    "scss": "scss-calculator",
    "scss-calculator": "scss-calculator",
    "inflation": "inflation-calculator",
    "inflation-calculator": "inflation-calculator",
    "cagr": "cagr-calculator",
    "cagr-calculator": "cagr-calculator",
    "simple-interest": "simple-interest-calculator",
    "simple-interest-calculator": "simple-interest-calculator",
    "compound-interest": "compound-interest-calculator",
    "compound-interest-calculator": "compound-interest-calculator",
}


def strip_tags_for_words(html: str) -> int:
    # Remove header and footer
    text = re.sub(r"<header\b[^>]*>.*?</header>", " ", html, flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r"<footer\b[^>]*>.*?</footer>", " ", text, flags=re.DOTALL | re.IGNORECASE)
    # Remove script, style, noscript, svg
    text = re.sub(r"<(script|style|noscript|svg)\b[^>]*>.*?</\1>", " ", text, flags=re.DOTALL | re.IGNORECASE)
    # Remove HTML comments
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.DOTALL)
    # Remove tags
    text = re.sub(r"<[^>]+>", " ", text)
    # Decode common entities
    text = re.sub(r"&[a-zA-Z0-9#]+;", " ", text)
    words = re.findall(r"\b\w+\b", text)
    return len(words)


def check_file(root: Path, slug: str) -> dict:
    path = root / f"{slug}.html"
    if not path.exists():
        return {
            "slug": slug,
            "file": f"{slug}.html",
            "works": False,
            "canonical_ok": False,
            "words": 0,
            "reasons": ["file missing"],
        }

    html = path.read_text(encoding="utf-8", errors="replace")
    reasons = []

    # (a) Standalone calculator check: has inputs/selects and inline/local JS logic
    has_inputs = bool(re.search(r"<(input|select)\b", html, re.IGNORECASE))
    # Check for calculation JS (function or addEventListener or oninput/onclick)
    scripts = re.findall(r"<script\b[^>]*>(.*?)</script>", html, flags=re.DOTALL | re.IGNORECASE)
    script_body = "\n".join(scripts)
    has_js = bool(
        re.search(r"(function\s+\w+|addEventListener|getElementById|querySelector|oninput|onclick)", script_body)
        or re.search(r"\bon(input|change|click)\s*=", html, re.IGNORECASE)
    )
    works = has_inputs and has_js
    if not has_inputs:
        reasons.append("no <input>/<select> elements")
    if not has_js:
        reasons.append("no calculator JS logic")

    # (b) Canonical URL points to itself
    canon_match = re.search(r'<link\s+rel=["\']canonical["\']\s+href=["\']([^"\']+)["\']', html, re.IGNORECASE)
    if not canon_match:
        canon_match = re.search(r'<link\s+href=["\']([^"\']+)["\']\s+rel=["\']canonical["\']', html, re.IGNORECASE)
    expected_canon = f"https://www.calculatorship.in/{slug}"
    actual_canon = canon_match.group(1).strip() if canon_match else ""
    canonical_ok = actual_canon == expected_canon or actual_canon == f"{expected_canon}.html"
    if not canonical_ok:
        reasons.append(f"canonical is '{actual_canon}' (expected '{expected_canon}')")

    # (c) Word count >= 800 excluding header and footer
    words = strip_tags_for_words(html)
    if words < 800:
        reasons.append(f"only {words} words (< 800)")

    return {
        "slug": slug,
        "file": f"{slug}.html",
        "works": works,
        "canonical_ok": canonical_ok,
        "words": words,
        "reasons": reasons,
        "passed": works and canonical_ok and words >= 800,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true", help="Do not modify files")
    args = parser.parse_args()

    root = Path(".")
    results = [check_file(root, slug) for slug in SLUGS]

    print("file | works | canonical ok | words")
    print("--- | --- | --- | ---")
    for r in results:
        print(f"{r['file']} | {'YES' if r['works'] else 'NO'} | {'YES' if r['canonical_ok'] else 'NO'} | {r['words']}")

    passed_slugs = {r["slug"] for r in results if r["passed"]}
    failed_results = [r for r in results if not r["passed"]]

    if failed_results:
        print("\nFailed checks:")
        for r in failed_results:
            print(f"- {r['file']}: {', '.join(r['reasons'])}")

    # 1. vercel.json
    vercel_path = root / "vercel.json"
    vercel_data = json.loads(vercel_path.read_text(encoding="utf-8"))
    orig_redirects = vercel_data.get("redirects", [])
    new_redirects = []
    removed_redirects = 0
    for redir in orig_redirects:
        src = redir.get("source", "").lstrip("/")
        if src in passed_slugs:
            removed_redirects += 1
        else:
            new_redirects.append(redir)
    vercel_data["redirects"] = new_redirects

    # 2. sitemap.xml
    sitemap_path = root / "sitemap.xml"
    sitemap_text = sitemap_path.read_text(encoding="utf-8")
    failed_slugs = {r["slug"] for r in failed_results}
    removed_sitemap = 0
    for slug in failed_slugs:
        pattern = rf"\s*<url>\s*<loc>https://www\.calculatorship\.in/{re.escape(slug)}</loc>.*?</url>"
        sitemap_text, count = re.subn(pattern, "", sitemap_text, flags=re.DOTALL)
        removed_sitemap += count

    # 3. Internal links (/?calc=...) -> /<slug> for passed slugs
    # Check all html files and llms.txt
    link_files = list(root.glob("*.html")) + ([root / "llms.txt"] if (root / "llms.txt").exists() else [])
    files_updated = 0
    links_updated = 0

    def replace_calc_link(match):
        nonlocal links_updated
        prefix = match.group(1)  # e.g. https://www.calculatorship.in or empty
        calc_val = match.group(2)
        target_slug = CALC_QUERY_TO_SLUG.get(calc_val)
        if target_slug and target_slug in passed_slugs:
            links_updated += 1
            return f"{prefix}/{target_slug}"
        return match.group(0)

    calc_pattern = re.compile(r"(https://www\.calculatorship\.in)?/\?calc=([a-zA-Z0-9_-]+)")
    for lf in link_files:
        content = lf.read_text(encoding="utf-8", errors="replace")
        new_content, count = calc_pattern.subn(replace_calc_link, content)
        if new_content != content:
            files_updated += 1
            if not args.dry_run:
                lf.write_text(new_content, encoding="utf-8")

    if not args.dry_run:
        vercel_path.write_text(json.dumps(vercel_data, indent=2) + "\n", encoding="utf-8")
        # Validate vercel.json
        json.loads(vercel_path.read_text(encoding="utf-8"))
        sitemap_path.write_text(sitemap_text, encoding="utf-8")

    print(f"\nSummary ({'DRY RUN' if args.dry_run else 'APPLIED'}):")
    print(f"Passed: {len(passed_slugs)} / {len(SLUGS)}")
    print(f"Redirects removed from vercel.json: {removed_redirects}")
    print(f"URLs removed from sitemap.xml: {removed_sitemap}")
    print(f"Internal links updated: {links_updated} across {files_updated} files")


if __name__ == "__main__":
    main()
