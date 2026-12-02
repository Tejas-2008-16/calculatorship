"""Idempotent codemod to include assets/js/site.js as a deferred ES module in all HTML files."""

import re

from seo_snapshot import collect_html_files

SITE_JS_TAG = '<script type="module" src="/assets/js/site.js" defer></script>'


def process_html(content: str) -> str:
    content = re.sub(r'[ \t]*' + re.escape(SITE_JS_TAG) + r'\s*\n?', "", content)
    m = re.search(r'</body>', content, re.IGNORECASE)
    if m:
        idx = m.start()
        return content[:idx] + f"  {SITE_JS_TAG}\n" + content[idx:]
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
    print(f"apply_site_js: updated {changed}/{len(files)} files.")


if __name__ == "__main__":
    main()
