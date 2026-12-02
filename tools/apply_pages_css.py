"""Idempotent codemod to link assets/css/pages.css on all non-calculator HTML pages."""

import re

from apply_calculator_css import CALC_PAGES
from seo_snapshot import collect_html_files

COMPONENTS_TAG = '<link rel="stylesheet" href="/assets/css/components.css">'
PAGES_TAG = '<link rel="stylesheet" href="/assets/css/pages.css">'


def process_html(content: str) -> str:
    content = re.sub(r'[ \t]*' + re.escape(PAGES_TAG) + r'\s*\n?', "", content)
    if COMPONENTS_TAG in content:
        return content.replace(COMPONENTS_TAG, f"{COMPONENTS_TAG}\n  {PAGES_TAG}", 1)
    return content


def main() -> None:
    files = [f for f in collect_html_files(".") if f not in CALC_PAGES]
    changed = 0
    for rel in files:
        with open(rel, "r", encoding="utf-8", errors="replace") as fp:
            orig = fp.read()
        updated = process_html(orig)
        if updated != orig:
            with open(rel, "w", encoding="utf-8") as fp:
                fp.write(updated)
            changed += 1
    print(f"apply_pages_css: updated {changed}/{len(files)} files.")


if __name__ == "__main__":
    main()
