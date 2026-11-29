import os
import re
import glob

# 1. Non-article pages to exclude
NON_ARTICLE_PAGES = {
    'index.html', 'about.html', 'contact.html', 'privacy.html', 'terms.html',
    'cookies.html', 'disclaimer.html', 'sitemap.html', 'blog.html', '404.html',
    # Calculators
    'lumpsum.html', 'step-up.html', 'goal.html', 'ppf-calculator.html',
    'swp-calculator.html', 'emi-calculator.html', 'fd-calculator.html',
    'budget-planner.html', 'income-tax-calculator.html'
}

html_files = sorted([f for f in os.listdir('.') if f.endswith('.html')])
article_files = [f for f in html_files if f not in NON_ARTICLE_PAGES]

print(f"Total HTML files: {len(html_files)}")
print(f"Total non-article/calculator HTML files: {len(NON_ARTICLE_PAGES)}")
print(f"Total Article HTML files: {len(article_files)}")

# Check sitemap
with open('sitemap.xml', 'r', encoding='utf-8') as f:
    sitemap_text = f.read()

sitemap_urls = re.findall(r'<loc>https://www\.calculatorship\.in/([^<]+)</loc>', sitemap_text)
sitemap_set = set(sitemap_urls)
print(f"Total URLs in sitemap.xml: {len(sitemap_urls)}")

# Check blog.html cards
with open('blog.html', 'r', encoding='utf-8') as f:
    blog_text = f.read()

# Let's find how articles are linked in blog.html
# typically href="article-slug.html" or href="/article-slug"
blog_card_hrefs = re.findall(r'<a\s+[^>]*href=["\']([^"\']+)["\']', blog_text)
blog_slugs = set()
for h in blog_card_hrefs:
    slug = h.split('?')[0].split('#')[0].strip('/')
    if slug.endswith('.html'):
        slug = slug[:-5]
    if slug:
        blog_slugs.add(slug)

print(f"Slugs found in blog.html: {len(blog_slugs)}")

# Let's test matches
missing_from_blog = []
missing_from_sitemap = []

for af in article_files:
    slug = af[:-5]
    if slug not in blog_slugs:
        missing_from_blog.append(slug)
    if slug not in sitemap_set:
        missing_from_sitemap.append(slug)

print(f"Article files missing from blog: {len(missing_from_blog)}")
print(f"Article files missing from sitemap: {len(missing_from_sitemap)}")

sitemap_missing_files = []
for su in sitemap_urls:
    if su not in ['about', 'contact', 'cookies', 'disclaimer', 'privacy', 'terms', 'sitemap', 'blog', 'budget-planner', 'emi-calculator', 'fd-calculator', 'goal', 'income-tax-calculator', 'lumpsum', 'ppf-calculator', 'step-up', 'swp-calculator']:
        if f"{su}.html" not in html_files:
            sitemap_missing_files.append(su)

print(f"Sitemap URLs missing matching file: {len(sitemap_missing_files)}")
