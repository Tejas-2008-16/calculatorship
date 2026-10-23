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
for f in html_files:
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        c = fp.read()
    for p in patterns:
        m = re.findall(p, c, re.I)
        if m:
            print(f"{f} -> matched pattern '{p}': {len(m)}")
