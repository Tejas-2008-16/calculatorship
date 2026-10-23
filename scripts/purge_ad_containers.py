import glob
import re
from bs4 import BeautifulSoup

html_files = sorted(glob.glob('*.html'))
print(f"Purging all remaining ad slots across {len(html_files)} files...")

purged_count = 0
for fpath in html_files:
    with open(fpath, 'r', encoding='utf-8', errors='ignore') as fp:
        content = fp.read()

    soup = BeautifulSoup(content, 'html.parser')
    modified = False

    # Find and decompose all ad classes and containers
    for el in soup.find_all(class_=re.compile(r'\bad-(?:slot|container|wrapper|banner|box)\b', re.I)):
        el.decompose()
        modified = True

    for el in soup.find_all(id=re.compile(r'\bad-(?:slot|container|wrapper|banner|box)\b', re.I)):
        el.decompose()
        modified = True

    for el in soup.find_all(class_=re.compile(r'\bad-label\b', re.I)):
        el.decompose()
        modified = True

    # Check for any remaining <ins class="adsbygoogle">
    for el in soup.find_all('ins', class_='adsbygoogle'):
        el.decompose()
        modified = True

    # Also clean raw comments like <!-- Top In-Article AdSense -->
    html_str = str(soup)
    html_str = re.sub(r'<!--\s*(?:Top\s+In-Article\s+AdSense|In-Article\s+AdSense|Mid-Article\s+AdSense|Sidebar\s+AdSense|AdSense|Advertisement).*?-->', '', html_str, flags=re.I)
    
    # Save back
    with open(fpath, 'w', encoding='utf-8') as fp_out:
        fp_out.write(html_str)
    
    if modified:
        purged_count += 1

print(f"Purged ad containers from {purged_count} files successfully.")
