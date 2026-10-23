import os
import glob
import re
import csv
import json
from bs4 import BeautifulSoup
import xml.etree.ElementTree as ET

def analyze_site():
    html_files = sorted(glob.glob('*.html'))
    print(f"Found {len(html_files)} HTML files.")

    # 1. Read sitemap.xml
    sitemap_urls = set()
    sitemap_lastmod = {}
    if os.path.exists('sitemap.xml'):
        tree = ET.parse('sitemap.xml')
        root = tree.getroot()
        # namespace handling
        ns = {'ns': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
        for url in root.findall('ns:url', ns):
            loc = url.find('ns:loc', ns)
            lastmod = url.find('ns:lastmod', ns)
            if loc is not None and loc.text:
                clean_loc = loc.text.strip()
                sitemap_urls.add(clean_loc)
                if lastmod is not None and lastmod.text:
                    sitemap_lastmod[clean_loc] = lastmod.text.strip()
    print(f"URLs in sitemap.xml: {len(sitemap_urls)}")

    # 2. Read _redirects
    redirects_from = set()
    if os.path.exists('_redirects'):
        with open('_redirects', 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    parts = line.split()
                    if parts:
                        redirects_from.add(parts[0].lstrip('/'))

    # 3. Read blog.html cards
    blog_cards = []
    blog_linked_files = set()
    if os.path.exists('blog.html'):
        with open('blog.html', 'r', encoding='utf-8') as f:
            blog_html = f.read()
        
        soup_blog = BeautifulSoup(blog_html, 'html.parser')
        articles_grid = soup_blog.find(id='articlesGrid')
        if articles_grid:
            cards = articles_grid.find_all('article', class_='article-card-item')
            for c in cards:
                a_tag = c.find('a', href=True)
                if a_tag:
                    href = a_tag['href'].strip().split('#')[0]
                    blog_linked_files.add(href)
                    blog_cards.append({
                        'href': href,
                        'card_html': str(c)
                    })
    print(f"Total cards in blog.html: {len(blog_cards)}, Unique files linked in blog: {len(blog_linked_files)}")

    # 4. Check links across all HTML files
    all_links = {}
    for fpath in html_files:
        with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        # Find all hrefs
        found = re.findall(r'href=[\'"]([^\'"]+)[\'"]', content)
        for h in found:
            h_clean = h.strip().split('#')[0].split('?')[0]
            if h_clean.endswith('.html') or h_clean in html_files:
                fname = os.path.basename(h_clean)
                all_links.setdefault(fname, set()).add(fpath)

    # Classifications
    # Calculators known:
    calc_files = {
        'index.html', 'lumpsum.html', 'step-up.html', 'goal.html', 
        'ppf-calculator.html', 'swp-calculator.html', 'emi-calculator.html', 
        'fd-calculator.html', 'budget-planner.html', 'income-tax-calculator.html'
    }
    legal_files = {'disclaimer.html', 'terms.html', 'privacy.html', 'cookies.html'}
    utility_files = {'about.html', 'contact.html', 'blog.html', 'sitemap.html', '404.html'}

    results = []
    type_counts = {}

    for fpath in html_files:
        with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        soup = BeautifulSoup(content, 'html.parser')

        # Type determination
        if fpath in calc_files:
            ftype = 'calculator'
        elif fpath in legal_files:
            ftype = 'legal/policy'
        elif fpath in utility_files:
            ftype = 'utility page'
        elif fpath in redirects_from:
            ftype = 'other (redirected/legacy)'
        else:
            ftype = 'guide/article'

        type_counts[ftype] = type_counts.get(ftype, 0) + 1

        # Extract Title
        title_tag = soup.find('title')
        title = title_tag.get_text(strip=True) if title_tag else ''

        # Extract Meta Description
        meta_desc_tag = soup.find('meta', attrs={'name': 'description'})
        meta_desc = meta_desc_tag['content'].strip() if meta_desc_tag and meta_desc_tag.has_attr('content') else ''

        # Extract Canonical
        canonical_tag = soup.find('link', attrs={'rel': 'canonical'})
        canonical = canonical_tag['href'].strip() if canonical_tag and canonical_tag.has_attr('href') else ''

        # Check in sitemap
        # Note canonical or www url
        expected_url = f"https://www.calculatorship.in/{fpath}"
        in_sitemap = 'Y' if expected_url in sitemap_urls or canonical in sitemap_urls else 'N'

        # Linked from blog
        linked_from_blog = 'Y' if fpath in blog_linked_files else 'N'

        # Linked from anywhere
        incoming = all_links.get(fpath, set())
        # ignore self links
        incoming_other = incoming - {fpath}
        linked_from_anywhere = 'Y' if len(incoming_other) > 0 else 'N'

        # Extract DatePublished and Category from JSON-LD or meta/markup
        date_published = ''
        category = ''

        # Search JSON-LD
        for script in soup.find_all('script', type='application/ld+json'):
            try:
                data = json.loads(script.string)
                # Could be @graph or single dict
                items = data.get('@graph', [data]) if isinstance(data, dict) else (data if isinstance(data, list) else [])
                for item in items:
                    if isinstance(item, dict):
                        if not date_published and 'datePublished' in item:
                            date_published = item['datePublished']
                        if not category and 'articleSection' in item:
                            category = item['articleSection']
            except Exception:
                pass

        # If not in JSON-LD, look for visible date
        if not date_published:
            date_tag = soup.find(class_=re.compile(r'article-date|date-tag|byline', re.I))
            if date_tag:
                date_published = date_tag.get_text(strip=True)

        # If not category, look in breadcrumb or meta-cat
        if not category:
            cat_tag = soup.find(class_=re.compile(r'meta-cat|badge-cat|category', re.I))
            if cat_tag:
                category = cat_tag.get_text(strip=True)

        results.append({
            'file': fpath,
            'type': ftype,
            'title': title,
            'meta_description': meta_desc,
            'canonical': canonical,
            'in_sitemap': in_sitemap,
            'linked_from_blog': linked_from_blog,
            'linked_from_anywhere': linked_from_anywhere,
            'datePublished': date_published,
            'category': category,
            'incoming_links_count': len(incoming_other)
        })

    # Save to CSV
    os.makedirs('reports', exist_ok=True)
    with open('reports/inventory.csv', 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = [
            'file', 'type', 'title', 'meta_description', 'canonical', 
            'in_sitemap', 'linked_from_blog', 'linked_from_anywhere', 
            'datePublished', 'category'
        ]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames, extrasaction='ignore')
        writer.writeheader()
        for r in results:
            writer.writerow(r)

    print("\n--- Site Inventory Summary ---")
    for t, c in sorted(type_counts.items()):
        print(f"  {t}: {c}")
    print(f"Total HTML files: {len(results)}")

    guides = [r for r in results if r['type'] == 'guide/article']
    guides_in_blog = [g for g in guides if g['linked_from_blog'] == 'Y']
    guides_missing_blog = [g for g in guides if g['linked_from_blog'] == 'N']
    print(f"\nTotal guide/article files: {len(guides)}")
    print(f"Guides currently linked from blog.html: {len(guides_in_blog)}")
    print(f"Guides MISSING from blog.html: {len(guides_missing_blog)}")
    for g in guides_missing_blog:
        print(f"  Missing: {g['file']}")

    # Check redirects
    redirected_files = [r for r in results if r['file'] in redirects_from]
    print(f"\nFiles present on disk that are in _redirects: {len(redirected_files)}")
    for rf in redirected_files:
        print(f"  Redirected file: {rf['file']}")

if __name__ == '__main__':
    analyze_site()
