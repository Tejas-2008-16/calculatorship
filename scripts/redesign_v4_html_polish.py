"""
Redesign v4.0 Non-Destructive HTML Polish (Zero Text/URL/AdSense/GSC/GA4 Changes):
1. Upgrade Google Fonts link across all 145 HTML pages to load Newsreader (editorial serif) + Inter (400-800) + JetBrains Mono (500,700,800)
2. Bump stylesheet version to style.css?v=4.0
3. Wrap bare <table> elements lacking a scroll container on 5 mobile-vulnerable article pages in <div class="table-wrapper">
"""

import glob
import re

NEW_FONT_HREF = (
    "https://fonts.googleapis.com/css2?"
    "family=Inter:wght@400;500;600;700;800&amp;"
    "family=JetBrains+Mono:wght@500;700;800&amp;"
    "family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,600;0,6..72,700;1,6..72,500&amp;display=swap"
)

UNWRAPPED_TABLE_PAGES = {
    "50000-salary-how-much-save-invest-spend.html",
    "best-date-for-sip-in-india.html",
    "how-to-read-mutual-fund-statement-india.html",
    "sip-pause-vs-stop-mutual-fund.html",
    "what-is-nav-in-mutual-funds.html",
}

FONT_URL_RE = re.compile(r'https://fonts\.googleapis\.com/css2\?[^"\']+', re.IGNORECASE)
STYLE_VER_RE = re.compile(r'href=(["\'])(/?style\.css)(?:\?v=[0-9.]+)?\1', re.IGNORECASE)
TABLE_RE = re.compile(r"(<table\b[^>]*>.*?</table>)", re.IGNORECASE | re.DOTALL)


def run():
    htmls = sorted(glob.glob("*.html"))
    font_updated = 0
    tables_wrapped = 0

    for path in htmls:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            orig = f.read()

        updated = orig

        # 1. Upgrade Google Fonts URLs (keep exact link tags, media="print" onload, noscript)
        if FONT_URL_RE.search(updated):
            updated = FONT_URL_RE.sub(NEW_FONT_HREF, updated)
            font_updated += 1

        # 2. Bump style.css version to v=4.0
        updated = STYLE_VER_RE.sub(r'href=\1\2?v=4.0\1', updated)

        # 3. Wrap bare tables on the 5 pages missing scroll wrappers
        if path in UNWRAPPED_TABLE_PAGES:
            def wrap_if_bare(m):
                nonlocal tables_wrapped
                start = m.start()
                lookback = updated[max(0, start - 160) : start].lower()
                if "table-wrapper" in lookback or "overflow-x" in lookback or "table-responsive" in lookback:
                    return m.group(1)
                tables_wrapped += 1
                return f'<div class="table-wrapper">\n{m.group(1)}\n</div>'

            updated = TABLE_RE.sub(wrap_if_bare, updated)

        if updated != orig:
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(updated)

    print(f"Updated fonts & style.css?v=4.0 across {font_updated}/{len(htmls)} pages.")
    print(f"Wrapped {tables_wrapped} bare tables in <div class=\"table-wrapper\"> for mobile safety.")


if __name__ == "__main__":
    run()
