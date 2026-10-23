import glob
from bs4 import BeautifulSoup

html_files = sorted(glob.glob('*.html'))
for f in html_files:
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        soup = BeautifulSoup(fp.read(), 'html.parser')
    for a in soup.find_all('a', href=True):
        href = a['href'].strip()
        if 'index.html' in href:
            print(f"Index.html link in {f}: {href}")
        if href.startswith('/') and not href.startswith('//'):
            clean_target = href.lstrip('/').split('#')[0].split('?')[0]
            if clean_target and clean_target not in [x.replace('.html', '') for x in html_files] and clean_target not in html_files:
                print(f"Broken internal link in {f}: {href}")
