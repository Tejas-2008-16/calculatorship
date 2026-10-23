import csv
import glob
from bs4 import BeautifulSoup
import re
import os

with open('reports/inventory.csv', 'r', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))

# Find the 44 missing guides (excluding redirected and utility/calc/legal)
missing_guides = [r for r in rows if r['type'] == 'guide/article' and r['linked_from_blog'] == 'N']
print(f"Total missing guides to process: {len(missing_guides)}")

category_mapping = {
    'sip': 'SIP & Mutual Funds',
    'fund': 'SIP & Mutual Funds',
    'nav': 'SIP & Mutual Funds',
    'cagr': 'SIP & Mutual Funds',
    'etf': 'SIP & Mutual Funds',
    'ratio': 'SIP & Mutual Funds',
    'compounding': 'SIP & Mutual Funds',
    'averaging': 'SIP & Mutual Funds',
    'tax': 'Tax & Financial Planning',
    'itr': 'Tax & Financial Planning',
    'regime': 'Tax & Financial Planning',
    'deduction': 'Tax & Financial Planning',
    'elss': 'Tax & Financial Planning',
    'pension': 'Retirement & Pension',
    'nps': 'Retirement & Pension',
    'epf': 'Retirement & Pension',
    'retirement': 'Retirement & Pension',
    'gratuity': 'Retirement & Pension',
    'fd': 'Fixed Income & FDs',
    'fixed deposit': 'Fixed Income & FDs',
    'post office': 'Fixed Income & FDs',
    'rd': 'Fixed Income & FDs',
    'savings': 'Fixed Income & FDs',
    'gold': 'Goal Planning & Wealth',
    'sgb': 'Goal Planning & Wealth',
    'wealth': 'Goal Planning & Wealth',
    'crore': 'Goal Planning & Wealth',
    'salary': 'Personal Finance & Budgeting',
    'budget': 'Personal Finance & Budgeting',
    'emergency': 'Personal Finance & Budgeting',
    'brain': 'Personal Finance & Budgeting',
    'rule': 'Personal Finance & Budgeting',
    'score': 'Loans & Real Estate',
    'cibil': 'Loans & Real Estate',
    'loan': 'Loans & Real Estate',
    'emi': 'Loans & Real Estate'
}

missing_details = []
for m in missing_guides:
    fpath = m['file']
    with open(fpath, 'r', encoding='utf-8', errors='ignore') as fp:
        content = fp.read()
    soup = BeautifulSoup(content, 'html.parser')

    # H1
    h1_tag = soup.find('h1')
    h1 = h1_tag.get_text(strip=True) if h1_tag else m['title'].split('|')[0].strip()

    # Excerpt from meta description
    mdesc = m['meta_description']
    # trim to ~25-35 words
    words = mdesc.split()
    if len(words) > 32:
        excerpt = ' '.join(words[:32]) + '...'
    else:
        excerpt = mdesc

    # Category
    cat = m['category']
    if not cat or cat not in ['SIP & Mutual Funds', 'Tax & Financial Planning', 'Retirement & Pension', 'Fixed Income & FDs', 'Personal Finance & Budgeting', 'Goal Planning & Wealth', 'Loans & Real Estate']:
        # determine category
        f_lower = fpath.lower()
        matched_cat = None
        for k, v in category_mapping.items():
            if k in f_lower:
                matched_cat = v
                break
        cat = matched_cat or 'Personal Finance & Budgeting'

    # Published date
    date_pub = m['datePublished']
    if not date_pub or len(date_pub) < 6:
        # Check git log for file creation date
        import subprocess
        try:
            cmd = f'git log --diff-filter=A --format="%ad" --date=short -- {fpath}'
            res = subprocess.check_output(cmd, shell=True).decode().strip()
            if res:
                # format to "DD Mon YYYY"
                parts = res.split('-')
                months = ['', 'Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
                date_pub = f"{int(parts[2]):02d} {months[int(parts[1])]} {parts[0]}"
            else:
                date_pub = "15 Sep 2026 (Est.)"
        except Exception:
            date_pub = "15 Sep 2026 (Est.)"

    # Read time
    word_count = len(content.split())
    read_time = max(5, round(word_count / 220))

    missing_details.append({
        'file': fpath,
        'title': h1,
        'excerpt': excerpt,
        'category': cat,
        'date': date_pub,
        'read_time': read_time
    })

print("Sample missing details:")
for d in missing_details[:10]:
    print(d)
