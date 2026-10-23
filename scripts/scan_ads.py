import glob
import re

patterns = [
    r'adsbygoogle',
    r'googlesyndication',
    r'ca-pub-',
    r'google-adsense-account',
    r'class=[\"\'][^\"\']*ad-(?:container|slot|banner|wrapper|box)',
    r'id=[\"\'][^\"\']*ad-(?:container|slot|banner|wrapper)',
    r'<ins\s+class=[\"\']adsbygoogle'
]

html_files = sorted(glob.glob('*.html'))
total_matches = 0
for f in html_files:
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        c = fp.read()
    found = []
    for p in patterns:
        m = re.findall(p, c, re.I)
        if m:
            found.append(f"{p}: {len(m)}")
    if found:
        total_matches += 1

print(f"Total HTML files with ad code: {total_matches} / {len(html_files)}")
