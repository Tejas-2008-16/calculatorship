import os
import re
from datetime import datetime

NON_ARTICLE_PAGES = {
    'index.html', 'about.html', 'contact.html', 'privacy.html', 'terms.html',
    'cookies.html', 'disclaimer.html', 'sitemap.html', 'blog.html', '404.html',
    'lumpsum.html', 'step-up.html', 'goal.html', 'ppf-calculator.html',
    'swp-calculator.html', 'emi-calculator.html', 'fd-calculator.html',
    'budget-planner.html', 'income-tax-calculator.html'
}

html_files = sorted([f for f in os.listdir('.') if f.endswith('.html')])
article_files = [f for f in html_files if f not in NON_ARTICLE_PAGES]

with open('sitemap.xml', 'r', encoding='utf-8') as f:
    sitemap_text = f.read()
sitemap_urls = set(re.findall(r'<loc>https://www\.calculatorship\.in/([^<]+)</loc>', sitemap_text))

with open('blog.html', 'r', encoding='utf-8') as f:
    blog_text = f.read()

# Parse cards in blog.html to check exactly which cards exist
# Each card has an href
cards = re.findall(r'<article class="[^"]*article-card-item[^"]*"[^>]*>(.*?)</article>', blog_text, re.DOTALL)
blog_cards_by_slug = {}
for c in cards:
    m_href = re.search(r'href=["\'](?:https://www\.calculatorship\.in)?/([^"\'#?]+)(?:\.html)?["\']', c)
    if m_href:
        slug = m_href.group(1).strip('/')
        blog_cards_by_slug[slug] = c

# Count incoming internal links to each article across all html files
internal_link_counts = {f[:-5]: 0 for f in article_files}
for hf in html_files:
    with open(hf, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    # find all links
    links = re.findall(r'href=["\'](?:https://www\.calculatorship\.in)?/([^"\'#?:]+)(?:\.html)?["\']', content)
    for l in links:
        clean = l.strip('/')
        if clean in internal_link_counts:
            internal_link_counts[clean] += 1

inventory_rows = []
for af in article_files:
    slug = af[:-5]
    file_path = af
    live_url = f"https://www.calculatorship.in/{slug}"
    
    with open(af, 'r', encoding='utf-8', errors='ignore') as f:
        c = f.read()
    
    # Title
    t_match = re.search(r'<title>(.*?)</title>', c, re.IGNORECASE | re.DOTALL)
    title = t_match.group(1).strip() if t_match else slug
    # strip site name
    title = re.sub(r'\s*\|\s*Calculatorship.*$', '', title)
    title = title.replace('|', '-').strip()
    
    # Published date
    # Look for meta article:published_time or datePublished in json-ld or span
    d_match = re.search(r'"datePublished":\s*"([^"]+)"', c)
    if not d_match:
        d_match = re.search(r'property="article:published_time"\s+content="([^"]+)"', c)
    if not d_match:
        d_match = re.search(r'class="article-date-tag">([^<]+)<', c)
    pub_date = d_match.group(1).strip() if d_match else "Unknown"
    # Format if ISO
    if 'T' in pub_date:
        pub_date = pub_date.split('T')[0]

    # Category
    cat_match = re.search(r'class="meta-cat">([^<]+)<', c)
    if not cat_match:
        cat_match = re.search(r'"articleSection":\s*"([^"]+)"', c)
    category = cat_match.group(1).strip() if cat_match else "General"

    in_blog = "Y" if slug in blog_cards_by_slug else "N"
    in_sitemap = "Y" if slug in sitemap_urls else "N"
    link_count = internal_link_counts.get(slug, 0)
    
    inventory_rows.append({
        'file_path': file_path,
        'live_url': live_url,
        'title': title,
        'category': category,
        'published_date': pub_date,
        'in_blog': in_blog,
        'in_sitemap': in_sitemap,
        'link_count': link_count,
        'slug': slug
    })

print(f"Generated inventory for {len(inventory_rows)} articles.")

# Write ARTICLE_INVENTORY.md
with open('ARTICLE_INVENTORY.md', 'w', encoding='utf-8') as f:
    f.write("# Master Article Inventory\n\n")
    f.write(f"Total Article Files: **{len(inventory_rows)}** | Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
    f.write("| # | File Path | Live URL | Title | Category | Published Date | In Blog? | In Sitemap? | Internal Links |\n")
    f.write("|---|-----------|----------|-------|----------|----------------|----------|-------------|----------------|\n")
    for idx, row in enumerate(inventory_rows, 1):
        f.write(f"| {idx} | `{row['file_path']}` | [{row['slug']}]({row['live_url']}) | {row['title']} | {row['category']} | {row['published_date']} | {row['in_blog']} | {row['in_sitemap']} | {row['link_count']} |\n")

print("ARTICLE_INVENTORY.md written successfully.")
