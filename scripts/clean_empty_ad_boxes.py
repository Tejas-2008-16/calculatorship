import glob, re

# Matches the exact empty sidebar advertisement placeholder card
EMPTY_AD_BOX_RE = re.compile(
    r'\s*<div class="sidebar-card"[^>]*>\s*<span[^>]*>\s*Advertisement\s*</span>\s*<script>\s*</script>\s*</div>',
    re.IGNORECASE | re.DOTALL,
)

cleaned = []
for path in sorted(glob.glob("*.html")):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        orig = f.read()
    new_html, count = EMPTY_AD_BOX_RE.subn("", orig)
    if count > 0:
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(new_html)
        cleaned.append((path, count))

print(f"Removed empty Advertisement placeholder boxes from {len(cleaned)} files:")
for fn, c in cleaned:
    print(f"  - {fn} ({c} removed)")
