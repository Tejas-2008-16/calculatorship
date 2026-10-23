import glob
import re
import os
import json
from bs4 import BeautifulSoup
import xml.etree.ElementTree as ET

html_files = sorted(glob.glob('*.html'))
print(f"Running comprehensive QA audit across {len(html_files)} HTML files...")

errors = {
    'duplicate_titles': [],
    'duplicate_descriptions': [],
    'invalid_title_length': [],
    'invalid_description_length': [],
    'multiple_h1': [],
    'missing_h1': [],
    'broken_internal_links': [],
    'index_html_links': [],
    'adsense_matches': [],
    'email_matches': [],
    'tel_matches': [],
    'banned_phrases': [],
    'invalid_json_ld': [],
    'sitemap_mismatch': []
}

# 1. Sitemap check
tree = ET.parse('sitemap.xml')
sitemap_locs = {elem.find('{http://www.sitemaps.org/schemas/sitemap/0.9}loc').text.strip() for elem in tree.getroot().findall('{http://www.sitemaps.org/schemas/sitemap/0.9}url')}
print(f"Sitemap URL count: {len(sitemap_locs)}")

titles = {}
descriptions = {}

BANNED_WORDS = [
    r'\bdemocratize\b', r'\bdemocratizing\b', r'\bunlock\b', r'\bmasterclass\b',
    r'\bblueprint\b', r'\bsupercharge\b', r'\bgame-changer\b',
    r'\bdelve\b', r'\bseamless\b', r'\b100% free\b', r'\bzero risk\b',
    r'\bdestroys\b', r'\bguaranteed returns?\b'
]

EMAIL_PATTERN = re.compile(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+')

for f in html_files:
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        raw = fp.read()
    soup = BeautifulSoup(raw, 'html.parser')

    # Title check
    t = soup.title.string.strip() if soup.title and soup.title.string else ''
    if not t:
        errors['invalid_title_length'].append((f, "Missing title"))
    else:
        titles.setdefault(t, []).append(f)
        if len(t) > 65:
            errors['invalid_title_length'].append((f, f"Title length {len(t)}: {t}"))

    # Meta description
    md = soup.find('meta', attrs={'name': 'description'})
    desc = md['content'].strip() if md and md.get('content') else ''
    if not desc:
        errors['invalid_description_length'].append((f, "Missing description"))
    else:
        descriptions.setdefault(desc, []).append(f)
        if len(desc) > 165 or len(desc) < 120:
            errors['invalid_description_length'].append((f, f"Desc length {len(desc)}: {desc[:40]}..."))

    # H1 check
    h1s = soup.find_all('h1')
    if len(h1s) == 0:
        errors['missing_h1'].append(f)
    elif len(h1s) > 1:
        errors['multiple_h1'].append((f, len(h1s)))

    # Canonical match with sitemap
    if f != '404.html':
        canon = soup.find('link', attrs={'rel': 'canonical'})
        c_url = canon['href'].strip() if canon and canon.get('href') else ''
        if c_url not in sitemap_locs:
            errors['sitemap_mismatch'].append((f, c_url))

    # Link checks
    for a in soup.find_all('a', href=True):
        href = a['href'].strip()
        if 'index.html' in href:
            errors['index_html_links'].append((f, href))
        if href.startswith('/') and not href.startswith('//'):
            clean_target = href.lstrip('/').split('#')[0].split('?')[0]
            if clean_target and clean_target not in [f.replace('.html', '') for f in html_files] and clean_target not in html_files and clean_target != '':
                errors['broken_internal_links'].append((f, href))

    # Ad & Personal data scan
    if re.search(r'adsbygoogle|googlesyndication|ca-pub-|google-adsense-account', raw, re.I):
        errors['adsense_matches'].append(f)

    if re.search(r'mailto:|tejascopywrites@gmail\.com|contact@calculatorship\.in', raw, re.I):
        errors['email_matches'].append(f)

    if re.search(r'tel:[+0-9-]+', raw, re.I):
        errors['tel_matches'].append(f)

    for bw in BANNED_WORDS:
        m = re.findall(bw, raw, re.I)
        if m:
            errors['banned_phrases'].append((f, bw, len(m)))

    # JSON-LD validity
    for s in soup.find_all('script', attrs={'type': 'application/ld+json'}):
        if s.string:
            try:
                json.loads(s.string)
            except Exception as e:
                errors['invalid_json_ld'].append((f, str(e)))

print("\n--- QA Verification Results ---")
for t_val, f_list in titles.items():
    if len(f_list) > 1 and t_val:
        errors['duplicate_titles'].append((t_val, f_list))

for d_val, f_list in descriptions.items():
    if len(f_list) > 1 and d_val:
        errors['duplicate_descriptions'].append((d_val, f_list))

print(f"Duplicate titles: {len(errors['duplicate_titles'])}")
print(f"Duplicate descriptions: {len(errors['duplicate_descriptions'])}")
print(f"Missing H1: {len(errors['missing_h1'])}")
print(f"Multiple H1: {len(errors['multiple_h1'])}")
print(f"Broken internal links: {len(errors['broken_internal_links'])}")
print(f"Links to index.html: {len(errors['index_html_links'])}")
print(f"AdSense or ad slot matches: {len(errors['adsense_matches'])}")
print(f"Email matches: {len(errors['email_matches'])}")
print(f"Telephone matches: {len(errors['tel_matches'])}")
print(f"Banned word occurrences: {len(errors['banned_phrases'])}")
print(f"Invalid JSON-LD blocks: {len(errors['invalid_json_ld'])}")
print(f"Sitemap mismatch: {len(errors['sitemap_mismatch'])}")
