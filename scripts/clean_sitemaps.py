import xml.etree.ElementTree as ET
import glob
import os
import re
from bs4 import BeautifulSoup

# --- 1. Clean sitemap.html ---
with open('sitemap.html', 'r', encoding='utf-8') as f:
    sitemap_html = f.read()

# Update claim text
sitemap_html = sitemap_html.replace(
    'all 22+ Indian financial calculators, 110+ personal finance guides, and policies.',
    'all 25 Indian financial calculators, 108 personal finance guides, and policies.'
)
sitemap_html = sitemap_html.replace(
    'Last updated: November 2026',
    'Last updated: 23 November 2026'
)

# Parse with BeautifulSoup
soup = BeautifulSoup(sitemap_html, 'html.parser')

# Find main ul lists inside main-content
main = soup.find('main', id='main-content')
if main:
    # Within each ul inside main, remove duplicate hrefs in that section
    seen_in_main = set()
    for ul in main.find_all('ul'):
        for li in list(ul.find_all('li', recursive=False)):
            a = li.find('a')
            if a and a.get('href'):
                href = a['href'].strip()
                if href in seen_in_main:
                    li.decompose()
                else:
                    seen_in_main.add(href)

with open('sitemap.html', 'w', encoding='utf-8') as f:
    f.write(str(soup))

print("sitemap.html cleaned of duplicate li entries and claims updated.")

# --- 2. Clean sitemap.xml ---
tree = ET.parse('sitemap.xml')
root = tree.getroot()
ns = {'ns': 'http://www.sitemaps.org/schemas/sitemap/0.9'}

existing_files = set(f[:-5] for f in glob.glob('*.html'))
existing_files.add('') # root /

to_remove = []
urls_kept = 0

for url in root.findall('ns:url', ns):
    loc = url.find('ns:loc', ns)
    if loc is not None and loc.text:
        text = loc.text.strip()
        slug = text.replace('https://www.calculatorship.in/', '').replace('https://www.calculatorship.in', '').replace('https://calculatorship.in/', '').replace('https://calculatorship.in', '').strip('/')
        if slug.endswith('.html'):
            slug = slug[:-5]
        
        # If slug is not in existing html files, or if it's 404
        if slug not in existing_files or slug == '404':
            to_remove.append(url)
        else:
            urls_kept += 1

print(f"sitemap.xml: Removing {len(to_remove)} dead/redirected URLs, keeping {urls_kept} valid URLs.")
for u in to_remove:
    root.remove(u)

ET.register_namespace('', 'http://www.sitemaps.org/schemas/sitemap/0.9')
tree.write('sitemap.xml', encoding='utf-8', xml_declaration=True)
print("sitemap.xml saved.")
