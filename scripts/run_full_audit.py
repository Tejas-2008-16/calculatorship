import sys
import glob
import os
import re
from bs4 import BeautifulSoup
import xml.etree.ElementTree as ET

# Set utf-8 stdout
sys.stdout.reconfigure(encoding='utf-8')

html_files = sorted(glob.glob('*.html'))
print(f"Total HTML files: {len(html_files)}")

# Read sitemap
sitemap_urls = set()
if os.path.exists('sitemap.xml'):
    tree = ET.parse('sitemap.xml')
    root = tree.getroot()
    for elem in root.findall('{http://www.sitemaps.org/schemas/sitemap/0.9}url'):
        loc = elem.find('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')
        if loc is not None and loc.text:
            sitemap_urls.add(loc.text.strip())

# Read header / footer / blog / index links
with open('index.html', 'r', encoding='utf-8') as f:
    index_soup = BeautifulSoup(f.read(), 'html.parser')
index_links = {a['href'].split('#')[0] for a in index_soup.find_all('a', href=True)}

with open('blog.html', 'r', encoding='utf-8') as f:
    blog_soup = BeautifulSoup(f.read(), 'html.parser')
blog_links = {a['href'].split('#')[0] for a in blog_soup.find_all('a', href=True)}

titles = {}
descs = {}
canonicals = {}
h1s = {}
word_counts = {}
broken_links = []
index_html_links = []
dot_html_links = []
images_no_alt = []

# Collect file data
inventory_data = []

for f in html_files:
    with open(f, 'r', encoding='utf-8') as fp:
        content = fp.read()
        soup = BeautifulSoup(content, 'html.parser')

    # title
    t = soup.title.string.strip() if soup.title and soup.title.string else ''
    titles.setdefault(t, []).append(f)

    # desc
    meta_d = soup.find('meta', attrs={'name': 'description'})
    d = meta_d['content'].strip() if meta_d and meta_d.get('content') else ''
    descs.setdefault(d, []).append(f)

    # canonical
    link_c = soup.find('link', attrs={'rel': 'canonical'})
    c = link_c['href'].strip() if link_c and link_c.get('href') else ''
    canonicals.setdefault(c, []).append(f)

    # H1
    h1_list = [h.get_text().strip() for h in soup.find_all('h1')]
    h1s[f] = h1_list

    # word count (main text or body)
    text = soup.body.get_text() if soup.body else soup.get_text()
    words = len(re.findall(r'\b\w+\b', text))
    word_counts[f] = words

    # internal links and images
    for a in soup.find_all('a', href=True):
        href = a['href']
        if href.startswith('index.html') or '/index.html' in href:
            index_html_links.append((f, href))
        clean_target = href.split('#')[0].split('?')[0]
        if clean_target.endswith('.html') and not clean_target.startswith('http'):
            dot_html_links.append((f, href))
            if clean_target not in html_files:
                broken_links.append((f, href))

    for img in soup.find_all('img'):
        if not img.get('alt') or not img['alt'].strip():
            images_no_alt.append((f, img.get('src', '')))

    # Check linkage
    in_index = f in index_links or f.replace('.html', '') in index_links
    in_blog = f in blog_links or f.replace('.html', '') in blog_links
    
    # check in sitemap
    clean_name = f.replace('.html', '')
    url_html = f"https://www.calculatorship.in/{f}"
    url_clean = f"https://www.calculatorship.in/{clean_name}"
    url_root = "https://www.calculatorship.in/" if f == "index.html" else url_clean
    in_sitemap = (url_html in sitemap_urls) or (url_clean in sitemap_urls) or (url_root in sitemap_urls)

    inventory_data.append({
        'file': f,
        'title': t,
        'description': d,
        'canonical': c,
        'h1': " | ".join(h1_list),
        'word_count': words,
        'linked_from_index': in_index,
        'linked_from_blog': in_blog,
        'in_sitemap': in_sitemap
    })

print(f"Duplicate titles: {sum(1 for k, v in titles.items() if len(v) > 1 and k)}")
for k, v in titles.items():
    if len(v) > 1 and k:
        print(f"  Title '{k}': {v}")

print(f"Duplicate descriptions: {sum(1 for k, v in descs.items() if len(v) > 1 and k)}")
for k, v in descs.items():
    if len(v) > 1 and k:
        print(f"  Desc '{k[:40]}...': {v}")

print(f"Broken internal links: {len(broken_links)}")
for bl in broken_links[:10]:
    print(f"  Broken link in {bl[0]}: {bl[1]}")
print(f"Links pointing to index.html: {len(index_html_links)}")
print(f"Links pointing to .html: {len(dot_html_links)}")
print(f"Images without alt: {len(images_no_alt)}")
print(f"Pages with multiple or missing H1: {sum(1 for f, h in h1s.items() if len(h) != 1)}")
for f, h in h1s.items():
    if len(h) != 1:
        print(f"  {f}: {len(h)} H1s -> {h}")

print(f"Pages with < 400 words: {sum(1 for f, w in word_counts.items() if w < 400)}")
for f, w in word_counts.items():
    if w < 400:
        print(f"  {f}: {w} words")

# Write AUDIT.md
with open('AUDIT.md', 'w', encoding='utf-8') as f_out:
    f_out.write("# Phase 1: Repository Inventory & SEO Audit\n\n")
    f_out.write("Audit executed on the entire repository codebase of https://www.calculatorship.in.\n\n")
    f_out.write("## 1. Executive Summary\n")
    f_out.write(f"- **Total HTML Files in Repository:** {len(html_files)}\n")
    f_out.write(f"- **Total URLs in sitemap.xml:** {len(sitemap_urls)}\n")
    f_out.write(f"- **Broken Internal Links Identified:** {len(broken_links)}\n")
    f_out.write(f"- **Internal Links pointing to index.html (instead of /):** {len(index_html_links)}\n")
    f_out.write(f"- **Internal Links pointing to .html (instead of clean URLs):** {len(dot_html_links)}\n")
    f_out.write(f"- **Images Missing alt Attributes:** {len(images_no_alt)}\n")
    f_out.write(f"- **Duplicate Page Titles:** {sum(1 for k, v in titles.items() if len(v) > 1 and k)}\n")
    f_out.write(f"- **Duplicate Meta Descriptions:** {sum(1 for k, v in descs.items() if len(v) > 1 and k)}\n")
    f_out.write(f"- **Pages with Missing/Multiple H1 Tags:** {sum(1 for f, h in h1s.items() if len(h) != 1)}\n")
    f_out.write(f"- **Pages Under 400 Words:** {sum(1 for f, w in word_counts.items() if w < 400)}\n\n")

    f_out.write("## 2. Orphan Pages & Unlinked Content\n")
    f_out.write("Pages that exist in the repo but are not linked from `blog.html` or `index.html` nav/footer, or missing in sitemap:\n\n")
    f_out.write("| File Name | Word Count | In Sitemap? | Linked Blog? | Linked Index? | Status / Recommendation |\n")
    f_out.write("|---|---|---|---|---|---|\n")
    
    orphans = []
    for item in inventory_data:
        if not item['linked_from_blog'] and not item['linked_from_index'] and item['file'] not in ['index.html', 'blog.html', 'about.html', 'contact.html', 'privacy.html', 'cookies.html', 'terms.html', 'disclaimer.html', '404.html', 'sitemap.html']:
            orphans.append(item)
            f_out.write(f"| `{item['file']}` | {item['word_count']} | {'Yes' if item['in_sitemap'] else '**No**'} | {'Yes' if item['linked_from_blog'] else '**No**'} | {'Yes' if item['linked_from_index'] else '**No**'} | Needs restyle & connection or redirect |\n")
    
    f_out.write(f"\nTotal orphan candidates identified: {len(orphans)}\n\n")

    f_out.write("## 3. Detailed File Inventory\n\n")
    f_out.write("| File Name | Title | Meta Description | Canonical | H1 | Words | Linked? | In Sitemap? |\n")
    f_out.write("|---|---|---|---|---|---|---|---|\n")
    for item in inventory_data:
        clean_title = item['title'].replace('|', '-').replace('\n', ' ')
        clean_desc = item['description'].replace('|', '-').replace('\n', ' ')
        clean_h1 = item['h1'].replace('|', '-').replace('\n', ' ')
        linked = "Yes" if (item['linked_from_blog'] or item['linked_from_index']) else "No"
        in_sm = "Yes" if item['in_sitemap'] else "No"
        f_out.write(f"| `{item['file']}` | {clean_title[:45]} | {clean_desc[:45]} | `{item['canonical']}` | {clean_h1[:40]} | {item['word_count']} | {linked} | {in_sm} |\n")

    f_out.write("\n## 4. Specific Issues Found\n\n")
    f_out.write("### Duplicate Titles\n")
    for k, v in titles.items():
        if len(v) > 1 and k:
            f_out.write(f"- `{k}` shared by: {', '.join(v)}\n")

    f_out.write("\n### Duplicate Descriptions\n")
    for k, v in descs.items():
        if len(v) > 1 and k:
            f_out.write(f"- `{k}` shared by: {', '.join(v)}\n")

    f_out.write("\n### Multiple / Missing H1s\n")
    for f, h in h1s.items():
        if len(h) != 1:
            f_out.write(f"- `{f}`: {len(h)} H1s -> {h}\n")

    f_out.write("\n### Broken Links Sample\n")
    for bl in broken_links[:20]:
        f_out.write(f"- Source `{bl[0]}` -> Missing `{bl[1]}`\n")

    f_out.write("\n### Content Under 400 Words\n")
    for f, w in word_counts.items():
        if w < 400:
            f_out.write(f"- `{f}`: {w} words\n")

print("Generated AUDIT.md successfully.")
