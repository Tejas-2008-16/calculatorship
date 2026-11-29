import re

PAGES = [
    "about.html",
    "contact.html",
    "cookies.html",
    "corrections.html",
    "disclaimer.html",
    "editorial-policy.html",
    "privacy.html",
    "terms.html",
]

FONT_BLOCK = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&amp;family=JetBrains+Mono:wght@500;700;800&amp;family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,600;0,6..72,700;1,6..72,500&amp;display=swap" media="print" onload="this.media=\'all\'">\n'
    '<noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&amp;family=JetBrains+Mono:wght@500;700;800&amp;family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,600;0,6..72,700;1,6..72,500&amp;display=swap"></noscript>\n'
)

for p in PAGES:
    with open(p, "r", encoding="utf-8") as f:
        html = f.read()
    if "fonts.googleapis.com" in html:
        continue
    html = re.sub(
        r'(<link\b[^>]*style\.css[^>]*>)',
        FONT_BLOCK + r'\1',
        html,
        count=1,
        flags=re.IGNORECASE,
    )
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print(f"Added editorial fonts to {p}")
