import glob
import os
import json
import subprocess
from datetime import datetime

html_files = sorted(glob.glob('*.html'))
print(f"Total HTML files to process for sitemap: {len(html_files)}")

# Exclude 404.html
indexable_files = [f for f in html_files if f != '404.html']

# Load redirects from vercel.json so we never submit redirected URLs in sitemap
with open('vercel.json', 'r', encoding='utf-8') as f:
    v = json.load(f)
redirect_sources = {r['source'].strip('/').replace('.html', '') for r in v.get('redirects', [])}

indexable_files = [f for f in indexable_files if os.path.splitext(f)[0] not in redirect_sources]
print(f"Total valid non-redirecting indexable pages: {len(indexable_files)}")

def get_file_lastmod(fpath):
    try:
        mtime = os.path.getmtime(fpath)
        return datetime.fromtimestamp(mtime).strftime('%Y-%m-%d')
    except Exception:
        return "2026-10-27"

url_entries = []

for fpath in indexable_files:
    if fpath == 'index.html':
        loc = "https://www.calculatorship.in/"
        priority = "1.0"
        freq = "weekly"
    elif fpath in ['blog.html', 'about.html', 'contact.html', 'disclaimer.html', 'privacy.html', 'terms.html', 'cookies.html', 'sitemap.html']:
        clean_slug = fpath.replace('.html', '')
        loc = f"https://www.calculatorship.in/{clean_slug}"
        priority = "0.7" if fpath in ['disclaimer.html', 'privacy.html', 'terms.html', 'cookies.html'] else "0.9"
        freq = "monthly"
    elif fpath.endswith('-calculator.html') or fpath in ['lumpsum.html', 'step-up.html', 'goal.html', 'budget-planner.html']:
        clean_slug = fpath.replace('.html', '')
        loc = f"https://www.calculatorship.in/{clean_slug}"
        priority = "0.9"
        freq = "weekly"
    else:
        # Guide/article
        clean_slug = fpath.replace('.html', '')
        loc = f"https://www.calculatorship.in/{clean_slug}"
        priority = "0.8"
        freq = "monthly"

    lastmod = get_file_lastmod(fpath)
    url_entries.append({
        'loc': loc,
        'lastmod': lastmod,
        'changefreq': freq,
        'priority': priority
    })

xml_content = '<?xml version="1.0" encoding="UTF-8"?>\n'
xml_content += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in url_entries:
    xml_content += f'''  <url>
    <loc>{u['loc']}</loc>
    <lastmod>{u['lastmod']}</lastmod>
    <changefreq>{u['changefreq']}</changefreq>
    <priority>{u['priority']}</priority>
  </url>\n'''
xml_content += '</urlset>\n'

with open('sitemap.xml', 'w', encoding='utf-8') as f_out:
    f_out.write(xml_content)

print(f"Generated clean sitemap.xml with {len(url_entries)} clean canonical URLs (0 redirected URLs).")
