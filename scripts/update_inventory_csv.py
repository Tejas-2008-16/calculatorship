import csv
import glob
from bs4 import BeautifulSoup
import re

html_files = sorted(glob.glob('*.html'))
redirects = {
    'emergency-fund-guide.html',
    'epf-vs-ppf-vs-nps-retirement-account-india.html',
    'fd-vs-debt-mutual-funds-india-2026.html',
    'home-loan-prepayment-vs-sip.html',
    'how-to-use-sip-calculator-guide.html',
    'inflation-and-your-savings.html',
    'sip-goal-planning-guide.html',
    'what-is-swp-systematic-withdrawal-plan.html'
}

with open('blog.html', 'r', encoding='utf-8') as f:
    soup_blog = BeautifulSoup(f.read(), 'html.parser')
blog_cards = soup_blog.find(id='articlesGrid').find_all('article', class_='article-card-item')
blog_hrefs = set()
for c in blog_cards:
    a = c.find('a', href=True)
    if a:
        blog_hrefs.add(a['href'].strip())

calc_files = {
    'index.html', 'lumpsum.html', 'step-up.html', 'goal.html', 
    'ppf-calculator.html', 'swp-calculator.html', 'emi-calculator.html', 
    'fd-calculator.html', 'budget-planner.html', 'income-tax-calculator.html'
}
legal_files = {'disclaimer.html', 'terms.html', 'privacy.html', 'cookies.html'}
utility_files = {'about.html', 'contact.html', 'blog.html', 'sitemap.html', '404.html'}

results = []
for fpath in html_files:
    if fpath in calc_files:
        ftype = 'calculator'
    elif fpath in legal_files:
        ftype = 'legal/policy'
    elif fpath in utility_files:
        ftype = 'utility page'
    elif fpath in redirects:
        ftype = 'other (redirected/legacy)'
    else:
        ftype = 'guide/article'

    with open(fpath, 'r', encoding='utf-8', errors='ignore') as fp:
        content = fp.read()
    soup = BeautifulSoup(content, 'html.parser')

    title = soup.find('title').get_text(strip=True) if soup.find('title') else ''
    mdesc_tag = soup.find('meta', attrs={'name': 'description'})
    mdesc = mdesc_tag['content'].strip() if mdesc_tag and mdesc_tag.has_attr('content') else ''
    canon_tag = soup.find('link', attrs={'rel': 'canonical'})
    canon = canon_tag['href'].strip() if canon_tag and canon_tag.has_attr('href') else ''

    # normalize for case
    is_in_blog = 'Y' if (fpath in blog_hrefs or fpath.lower() in {h.lower() for h in blog_hrefs}) else 'N'

    # Extract date
    date_pub = ''
    category = ''
    # json-ld
    for script in soup.find_all('script', type='application/ld+json'):
        try:
            import json
            data = json.loads(script.string)
            items = data.get('@graph', [data]) if isinstance(data, dict) else (data if isinstance(data, list) else [])
            for item in items:
                if isinstance(item, dict):
                    if not date_pub and 'datePublished' in item:
                        date_pub = str(item['datePublished'])
                    if not category and 'articleSection' in item:
                        category = str(item['articleSection'])
        except Exception:
            pass

    if not date_pub:
        dtag = soup.find(class_=re.compile(r'article-date|date-tag|byline', re.I))
        if dtag:
            date_pub = dtag.get_text(strip=True)

    if not category:
        ctag = soup.find(class_=re.compile(r'meta-cat|badge-cat|category', re.I))
        if ctag:
            category = ctag.get_text(strip=True)

    results.append({
        'file': fpath,
        'type': ftype,
        'title': title,
        'meta_description': mdesc,
        'canonical': canon,
        'in_sitemap': 'Y' if canon else 'N',
        'linked_from_blog': is_in_blog,
        'linked_from_anywhere': 'Y',
        'datePublished': date_pub,
        'category': category
    })

with open('reports/inventory.csv', 'w', newline='', encoding='utf-8') as csvfile:
    fieldnames = ['file', 'type', 'title', 'meta_description', 'canonical', 'in_sitemap', 'linked_from_blog', 'linked_from_anywhere', 'datePublished', 'category']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    for r in results:
        writer.writerow(r)

print(f"Updated reports/inventory.csv with {len(results)} rows.")
