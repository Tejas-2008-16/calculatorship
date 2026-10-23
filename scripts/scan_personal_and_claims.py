import glob
import re

patterns = [
    r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+',
    r'mailto:',
    r'tel:',
    r'cdn-cgi/l/email-protection',
    r'twitter\.com',
    r'x\.com',
    r'linkedin\.com',
    r'facebook\.com',
    r'instagram\.com',
    r'Regional Desk',
    r'4\+?\s*years\s*(?:of)?\s*(?:studying|researching|analyzing)',
    r'editorial\s+desk',
    r'editorial\s+team'
]

html_files = sorted(glob.glob('*.html'))
found_summary = {}

for f in html_files:
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        c = fp.read()
    for p in patterns:
        matches = re.findall(p, c, re.I)
        if matches:
            found_summary.setdefault(p, []).append((f, len(matches)))

print("Pattern scan results:")
for p, f_list in found_summary.items():
    print(f"Pattern '{p}': found in {len(f_list)} files. Total matches: {sum(cnt for _, cnt in f_list)}")
    for f, cnt in f_list[:5]:
        print(f"  {f}: {cnt} matches")
