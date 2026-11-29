import sys, os, glob, re
from bs4 import BeautifulSoup

sys.stdout.reconfigure(encoding='utf-8')

all_html = sorted(glob.glob('*.html'))
print(f"Total HTML files in repository: {len(all_html)}")

files_with_html_links = {}
bad_hrefs = set()

for fn in all_html:
    with open(fn, 'r', encoding='utf-8') as f:
        content = f.read()
    soup = BeautifulSoup(content, 'html.parser')
    bad = []
    for a in soup.find_all('a', href=True):
        href = a['href']
        # check if it links to an internal .html page
        if '.html' in href:
            if not href.startswith('http') or 'calculatorship.in' in href:
                bad.append(href)
                bad_hrefs.add(href)
    if bad:
        files_with_html_links[fn] = len(bad)

print(f"HTML files containing .html hrefs: {len(files_with_html_links)} / {len(all_html)}")
print(f"Total occurrences of .html hrefs: {sum(files_with_html_links.values())}")
print(f"Unique .html href targets: {len(bad_hrefs)}")
print("\nSample unique .html href targets (first 20):")
for h in sorted(list(bad_hrefs))[:20]:
    print(f"  {h}")

print("\nTop 10 files containing the most .html hrefs:")
for fn, cnt in sorted(files_with_html_links.items(), key=lambda x: x[1], reverse=True)[:10]:
    print(f"  {fn}: {cnt}")
