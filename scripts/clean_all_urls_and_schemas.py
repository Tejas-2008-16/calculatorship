import glob, re

all_files = sorted(glob.glob('*.html'))
print(f"Total HTML files to process: {len(all_files)}")

def clean_html_content(content):
    # 1. Canonical tag: convert any .html to clean URL
    def fix_canon(m):
        url = m.group(1)
        if url.endswith('/index.html'):
            url = url[:-10]
        elif url.endswith('.html'):
            url = url[:-5]
        return f'<link rel="canonical" href="{url}"'
    content = re.sub(r'<link\s+rel=["\']canonical["\']\s+href=["\']([^"\']+)["\']', fix_canon, content)
    content = re.sub(r'<link\s+href=["\']([^"\']+)["\']\s+rel=["\']canonical["\']', fix_canon, content)

    # 2. JSON-LD schema URLs: clean domain URLs ending with .html
    content = re.sub(r'("https?://(?:www\.)?calculatorship\.in)/index\.html', r'\1/', content)
    content = re.sub(r'("https?://(?:www\.)?calculatorship\.in/[a-zA-Z0-9_-]+)\.html', r'\1', content)

    # 3. Internal hrefs with full domain
    content = re.sub(r'href=["\']https?://(?:www\.)?calculatorship\.in/index\.html(["\'#])', r'href="/\1', content)
    content = re.sub(r'href=["\']https?://(?:www\.)?calculatorship\.in/([a-zA-Z0-9_-]+)\.html(["\'#])', r'href="/\1\2', content)

    # 4. Internal hrefs with root slash
    content = re.sub(r'href=["\']/index\.html(["\'#])', r'href="/\1', content)
    content = re.sub(r'href=["\']/([a-zA-Z0-9_-]+)\.html(["\'#])', r'href="/\1\2', content)

    # 5. Internal hrefs relative
    content = re.sub(r'href=["\']index\.html(["\'#])', r'href="/\1', content)
    content = re.sub(r'href=["\']([a-zA-Z0-9_-]+)\.html(["\'#])', r'href="/\1\2', content)

    return content

modified_count = 0
for fpath in all_files:
    with open(fpath, 'r', encoding='utf-8') as f:
        orig = f.read()
    
    cleaned = clean_html_content(orig)
    if cleaned != orig:
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(cleaned)
        modified_count += 1

print(f"Successfully cleaned URLs, canonicals, and schemas across {modified_count} HTML files!")
