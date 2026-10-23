import glob
import re
from bs4 import BeautifulSoup
from collections import defaultdict
import os

html_files = sorted(glob.glob('*.html'))
internal_links = defaultdict(set)
broken_links = []

for f in html_files:
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        content = fp.read()
    soup = BeautifulSoup(content, 'html.parser')
    for a in soup.find_all('a', href=True):
        href = a['href'].strip()
        if href.startswith('http://') or href.startswith('https://'):
            if 'calculatorship.in' in href:
                # check internal absolute
                path = href.replace('https://www.calculatorship.in/', '').replace('http://www.calculatorship.in/', '').replace('https://calculatorship.in/', '').replace('http://calculatorship.in/', '').split('#')[0].split('?')[0]
                if not path:
                    target = 'index.html'
                else:
                    target = path
                if not os.path.exists(target):
                    broken_links.append((f, href, target))
                else:
                    internal_links[target].add(f)
        elif href.startswith('mailto:') or href.startswith('tel:') or href.startswith('#') or href.startswith('javascript:'):
            continue
        else:
            path = href.lstrip('/').split('#')[0].split('?')[0]
            if not path:
                target = 'index.html'
            else:
                target = path
            if not os.path.exists(target):
                broken_links.append((f, href, target))
            else:
                internal_links[target].add(f)

print(f"Total broken internal links found: {len(broken_links)}")
for src, href, tgt in broken_links[:20]:
    print(f"  {src} links to broken: {href} (resolved to {tgt})")
if len(broken_links) > 20:
    print(f"  ... and {len(broken_links)-20} more")

# Check pages with < 3 incoming links
low_incoming = []
for f in html_files:
    if f in ['404.html', '_redirects']: continue
    count = len(internal_links.get(f, set()) - {f})
    if count < 3:
        low_incoming.append((f, count))

print(f"\nPages with fewer than 3 internal links: {len(low_incoming)}")
for f, count in low_incoming[:25]:
    print(f"  {f}: {count} links")
if len(low_incoming) > 25:
    print(f"  ... and {len(low_incoming)-25} more")
