import glob
import re
from bs4 import BeautifulSoup
import datetime
import subprocess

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
calc_files = {
    'index.html', 'lumpsum.html', 'step-up.html', 'goal.html', 
    'ppf-calculator.html', 'swp-calculator.html', 'emi-calculator.html', 
    'fd-calculator.html', 'budget-planner.html', 'income-tax-calculator.html'
}
legal_files = {'disclaimer.html', 'terms.html', 'privacy.html', 'cookies.html'}
utility_files = {'about.html', 'contact.html', 'blog.html', 'sitemap.html', '404.html'}

# Missing guides list:
missing_files = []
for f in html_files:
    if f in redirects or f in calc_files or f in legal_files or f in utility_files:
        continue
    missing_files.append(f)

# Read current blog.html
with open('blog.html', 'r', encoding='utf-8') as fp:
    blog_content = fp.read()

soup_blog = BeautifulSoup(blog_content, 'html.parser')
existing_cards = soup_blog.find(id='articlesGrid').find_all('article', class_='article-card-item')
linked_in_blog = set()
for c in existing_cards:
    a = c.find('a', href=True)
    if a:
        linked_in_blog.add(a['href'].strip().lower())

missing_to_add = [f for f in missing_files if f.lower() not in linked_in_blog]
print(f"Missing guides count to generate cards for: {len(missing_to_add)}")

category_mapping = [
    (['cibil', 'credit-score', 'loan', 'emi'], 'Loans & Real Estate'),
    (['sip', 'fund', 'nav', 'cagr', 'etf', 'ratio', 'compounding', 'averaging', 'lumpsum'], 'SIP & Mutual Funds'),
    (['fd', 'fixed-deposit', 'post-office', 'rd', 'savings-certificate', 'bonds', 'potd', 'pomis', 'kvp', 'nsc', 'mssc', 'treasury-bills'], 'Fixed Income & FDs'),
    (['pension', 'nps', 'epf', 'retirement', 'gratuity', 'swp', 'vpf', 'ups'], 'Retirement & Pension'),
    (['tax', 'itr', 'regime', 'deduction', 'elss', '80c', '80d', '80g', '80e', '89', '54f', '54ec', '44ada', 'presumptive', 'vda', 'crypto', 'advance-tax', 'dividend', 'tcs', 'lrs', 'us-stocks', 'salary-hike'], 'Tax & Financial Planning'),
    (['gold', 'sgb', 'silver', 'education', 'wedding', 'reits', 'crore'], 'Goal Planning & Wealth'),
    (['salary', 'budget', 'emergency', '50-30-20', 'brain', 'rule-of-72'], 'Personal Finance & Budgeting')
]

month_map = {'01':'Jan','02':'Feb','03':'Mar','04':'Apr','05':'May','06':'Jun','07':'Jul','08':'Aug','09':'Sep','10':'Oct','11':'Nov','12':'Dec'}

card_objects = []
for fpath in missing_to_add:
    with open(fpath, 'r', encoding='utf-8', errors='ignore') as fp:
        raw = fp.read()
    s = BeautifulSoup(raw, 'html.parser')

    # H1
    h1_tag = s.find('h1')
    h1 = h1_tag.get_text(strip=True) if h1_tag else ''
    if not h1:
        t_tag = s.find('title')
        h1 = t_tag.get_text(strip=True).split('|')[0].strip() if t_tag else fpath

    # Meta desc
    mdesc_tag = s.find('meta', attrs={'name': 'description'})
    mdesc = mdesc_tag['content'].strip() if mdesc_tag and mdesc_tag.has_attr('content') else ''
    words = mdesc.split()
    if len(words) > 30:
        excerpt = ' '.join(words[:30]) + '...'
    else:
        excerpt = mdesc or 'Comprehensive financial guide explaining rules, mathematical calculations, and strategies for Indian investors.'

    # Category
    f_low = fpath.lower()
    matched_cat = None
    for kw_list, cat_val in category_mapping:
        if any(kw in f_low for kw in kw_list):
            matched_cat = cat_val
            break
    cat = matched_cat or 'Personal Finance & Budgeting'

    # Date
    date_str = ''
    # check json-ld
    for sc in s.find_all('script', type='application/ld+json'):
        if 'datePublished' in sc.text:
            m = re.search(r'"datePublished"\s*:\s*"([^"]+)"', sc.text)
            if m:
                d_val = m.group(1).split('T')[0]
                dp = d_val.split('-')
                if len(dp) == 3:
                    date_str = f"{int(dp[2]):02d} {month_map.get(dp[1], 'Sep')} {dp[0]}"
                break
    if not date_str:
        # try git log
        try:
            cmd = f'git log --diff-filter=A --format="%ad" --date=short -- {fpath}'
            res = subprocess.check_output(cmd, shell=True).decode().strip()
            if res:
                dp = res.split('-')
                date_str = f"{int(dp[2]):02d} {month_map.get(dp[1], 'Sep')} {dp[0]}"
        except Exception:
            pass

    if not date_str:
        date_str = "15 Sep 2026 (Est.)"

    # read time
    wc = len(raw.split())
    read_mins = max(6, round(wc / 220))

    # search data attributes
    search_title = re.sub(r'[^a-zA-Z0-9\s]', ' ', h1).lower()
    search_desc = re.sub(r'[^a-zA-Z0-9\s]', ' ', mdesc).lower()

    card_objects.append({
        'file': fpath,
        'title': h1,
        'excerpt': excerpt,
        'category': cat,
        'date': date_str,
        'read_time': read_mins,
        'search_title': ' '.join(search_title.split()[:15]),
        'search_desc': ' '.join(search_desc.split()[:25])
    })

print(f"Generated data for {len(card_objects)} missing cards.")
for co in card_objects[:5]:
    print(co['file'], '-->', co['category'], '-->', co['date'])
