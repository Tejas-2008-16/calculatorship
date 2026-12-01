import glob, os, re, sys

html_files = set(glob.glob("*.html"))
required = ["about.html", "contact.html", "privacy.html", "terms.html", "disclaimer.html", "editorial-policy.html", "cookies.html"]
missing = [r for r in required if r not in html_files]
if missing:
    print("Missing required trust/legal pages:", missing)
    sys.exit(1)

broken = []
for f in sorted(html_files):
    txt = open(f, encoding="utf-8", errors="ignore").read()
    for href in re.findall(r'href=["\'](/[^"\'#?]+)["\']', txt):
        p = href.lstrip("/")
        if p and not os.path.exists(p) and not os.path.exists(p + ".html"):
            broken.append((f, href))

print(f"Checked {len(html_files)} HTML files. Broken internal links: {len(broken)}")
if broken:
    for b in broken[:20]:
        print(" ", b)
    sys.exit(1)
