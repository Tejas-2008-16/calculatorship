"""Idempotent codemod to link assets/css/components.css after base.css in all HTML files."""

import re

from seo_snapshot import collect_html_files

BASE_TAG = '<link rel="stylesheet" href="/assets/css/base.css">'
COMPONENTS_TAG = '<link rel="stylesheet" href="/assets/css/components.css">'


def process_html(content: str) -> str:
    content = re.sub(r'[ \t]*' + re.escape(COMPONENTS_TAG) + r'\s*\n?', "", content)
    if BASE_TAG in content:
        return content.replace(BASE_TAG, f"{BASE_TAG}\n  {COMPONENTS_TAG}", 1)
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
    print(f"apply_shell complete: updated {changed}/{len(files)} HTML files.")


if __name__ == "__main__":
    main()
