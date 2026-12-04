#!/usr/bin/env python3
"""Remove static #consent-banner blocks and add Cookie settings link to footer."""

import re
from pathlib import Path

BANNER_RE = re.compile(
    r"<!-- COOKIE BANNER -->.*?<!-- /COOKIE BANNER -->|"
    r'<div[^>]*id=["\']consent-banner["\'][^>]*>.*?</div>\s*</div>',
    re.S | re.I,
)


def main():
    files = sorted(Path(".").glob("*.html"))
    updated = 0
    for p in files:
        t = p.read_text("utf-8", errors="replace")
        nt = BANNER_RE.sub("", t)
        if "data-cookie-settings" not in nt and "</footer>" in nt:
            nt = nt.replace(
                "</footer>",
                '  <p class="footer-cookie"><a href="#" data-cookie-settings>Cookie settings</a></p>\n</footer>',
                1,
            )
        if nt != t:
            p.write_text(nt, "utf-8")
            updated += 1
    print(f"HTML files updated: {updated}")


if __name__ == "__main__":
    main()
