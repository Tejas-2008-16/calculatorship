"""Idempotent codemod to link tokens.css, base.css, preload Inter, and remove external fonts."""

import os
import re

from seo_snapshot import collect_html_files

PRELOAD_TAG = '<link rel="preload" href="/assets/fonts/inter-latin-var.woff2" as="font" type="font/woff2" crossorigin>'
TOKENS_TAG = '<link rel="stylesheet" href="/assets/css/tokens.css">'
BASE_TAG = '<link rel="stylesheet" href="/assets/css/base.css">'

EXTERNAL_FONT_RE = re.compile(
    r'[ \t]*<link[^>]+(?:fonts\.googleapis\.com|fonts\.gstatic\.com)[^>]*>\s*\n?',
    re.IGNORECASE,
)


def process_html(content: str) -> str:
    content = EXTERNAL_FONT_RE.sub("", content)

    # Remove existing tokens/base/preload tags so insertion is idempotent
    for tag in (PRELOAD_TAG, TOKENS_TAG, BASE_TAG):
        content = re.sub(r'[ \t]*' + re.escape(tag) + r'\s*\n?', "", content)

    insert_block = f"  {PRELOAD_TAG}\n  {TOKENS_TAG}\n  {BASE_TAG}\n"

    m = re.search(r'([ \t]*)<link\b[^>]*rel=["\']stylesheet["\']', content, re.IGNORECASE)
    if m:
        idx = m.start()
        return content[:idx] + insert_block + content[idx:]

    m_head = re.search(r'</head>', content, re.IGNORECASE)
    if m_head:
        idx = m_head.start()
        return content[:idx] + insert_block + content[idx:]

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
    print(f"Codemod complete: updated {changed}/{len(files)} HTML files.")


if __name__ == "__main__":
    main()
