import os
import glob
from bs4 import BeautifulSoup
import csv
import re

html_files = sorted(glob.glob('*.html'))
print(f"Total HTML files to process for metadata: {len(html_files)}")

# Seed keywords by category
calculator_meta = {
    'index.html': {
        'keyword': 'SIP calculator',
        'title': 'SIP Calculator India: Mutual Fund Returns | Calculatorship',
        'desc': 'Free SIP calculator to compute compounding mutual fund returns in India. View accurate year-wise growth schedules, wealth gain, and inflation-adjusted corpus.'
    },
    'lumpsum.html': {
        'keyword': 'lumpsum calculator',
        'title': 'Lumpsum Calculator India: Mutual Fund Return | Calculatorship',
        'desc': 'Calculate lumpsum mutual fund returns in India with our free investment calculator. Project compounding wealth growth across 1 to 30 year horizons accurately.'
    },
    'step-up.html': {
        'keyword': 'step-up SIP calculator',
        'title': 'Step-Up SIP Calculator: Top-Up Returns | Calculatorship',
        'desc': 'Calculate the compounding power of increasing your monthly SIP annually. See how a 5% to 15% step-up substantially multiplies your long-term wealth corpus.'
    },
    'goal.html': {
        'keyword': 'SIP goal planner',
        'title': 'SIP Goal Planner: Target Wealth Calculator | Calculatorship',
        'desc': 'Determine exact monthly SIP required to reach your target wealth goal in India. Factors in investment tenure, expected rate of return, and inflation targets.'
    },
    'ppf-calculator.html': {
        'keyword': 'PPF calculator',
        'title': 'PPF Calculator India: 15-Year Maturity | Calculatorship',
        'desc': 'Free PPF calculator to compute interest and maturity amount under current 7.1% rates. See annual deposit compounding schedules and 5-year block extensions.'
    },
    'swp-calculator.html': {
        'keyword': 'SWP calculator',
        'title': 'SWP Calculator India: Monthly Pension Plan | Calculatorship',
        'desc': 'Project monthly retirement cash flow from mutual fund Systematic Withdrawal Plans. Calculate remaining capital balance, total withdrawals, and tax impacts.'
    },
    'emi-calculator.html': {
        'keyword': 'home loan EMI calculator',
        'title': 'Loan EMI Calculator India: Prepayment Math | Calculatorship',
        'desc': 'Calculate monthly loan EMI and total interest outgo in India. Simulate principal prepayments to see exact tenure reduction and lakh-rupee interest savings.'
    },
    'fd-calculator.html': {
        'keyword': 'FD calculator',
        'title': 'FD Calculator India: Fixed Deposit Return | Calculatorship',
        'desc': 'Calculate fixed deposit interest and maturity value across cumulative and quarterly payout options. Compare bank FD returns against inflation and post-tax rates.'
    },
    'budget-planner.html': {
        'keyword': 'budget planner India',
        'title': 'Budget Planner India: 50/30/20 Rule Tool | Calculatorship',
        'desc': 'Plan your monthly salary allocation using our interactive 50/30/20 budget planner. Balance essential needs, discretionary lifestyle, and long-term savings.'
    },
    'income-tax-calculator.html': {
        'keyword': 'income tax calculator FY 2026-27',
        'title': 'Income Tax Calculator FY 2026-27 (AY 2027-28) | Calculatorship',
        'desc': 'Compare Old vs New Tax Regime tax liability under FY 2026-27 slabs. Compute exact take-home salary, HRA exemption, 80C deductions, and Section 87A rebate.'
    },
    'blog.html': {
        'keyword': 'personal finance guides India',
        'title': 'Financial Guides for Indian Investors | Calculatorship',
        'desc': 'Browse 147 comprehensive, independent personal finance guides on SIPs, mutual funds, income tax, retirement planning, and loans for Indian investors.'
    },
    'about.html': {
        'keyword': 'about Calculatorship',
        'title': 'About Calculatorship: Mission & Standards | Calculatorship',
        'desc': 'Meet Calculatorship: an independent Indian financial education and projection platform delivering transparent formulas, zero biased advice, and open math.'
    },
    'contact.html': {
        'keyword': 'contact Calculatorship',
        'title': 'Contact Calculatorship: Queries & Support | Calculatorship',
        'desc': 'Have a question about our financial calculators or editorial guides? Reach out to the Calculatorship editorial desk for support, feedback, and corrections.'
    },
    'disclaimer.html': {
        'keyword': 'disclaimer Calculatorship',
        'title': 'Financial Disclaimer & Terms Notice | Calculatorship',
        'desc': 'Read the regulatory disclaimer of Calculatorship. Our financial calculation tools and guides are educational and do not constitute SEBI investment advice.'
    },
    'privacy.html': {
        'keyword': 'privacy policy Calculatorship',
        'title': 'Privacy Policy: Data Protection Standards | Calculatorship',
        'desc': 'Learn how Calculatorship protects user privacy. We do not store personal financial data on servers, complying with global standards and India DPDP norms.'
    },
    'terms.html': {
        'keyword': 'terms of service Calculatorship',
        'title': 'Terms of Use & Platform Agreement | Calculatorship',
        'desc': 'Review the terms of service governing the use of Calculatorship financial calculators, mathematical models, and published personal finance guides.'
    },
    'cookies.html': {
        'keyword': 'cookie policy Calculatorship',
        'title': 'Cookie Policy: AdSense & Consent Info | Calculatorship',
        'desc': 'Details on how Calculatorship utilizes browser cookies for performance analytics and non-intrusive Google AdSense advertising compliance.'
    },
    'sitemap.html': {
        'keyword': 'sitemap Calculatorship',
        'title': 'Site Archive: All Guides & Tools | Calculatorship',
        'desc': 'Complete HTML directory of all calculators, tax explainers, and investment guides available on Calculatorship. Explore our full library of resources.'
    }
}

changes = []

def optimize_desc(desc, primary_kw):
    desc = desc.strip()
    # clean multiple spaces
    desc = re.sub(r'\s+', ' ', desc)
    if len(desc) > 155:
        # trim to last complete sentence or clean cut
        cut = desc[:152]
        last_space = cut.rfind(' ')
        desc = cut[:last_space] + '...'
    elif len(desc) < 135:
        # Pad with value add if needed
        if not desc.endswith('.'): desc += '.'
        desc += " Read the complete breakdown with worked Indian numerical examples."
        if len(desc) > 155:
            cut = desc[:152]
            last_space = cut.rfind(' ')
            desc = cut[:last_space] + '...'
    return desc

def optimize_title(title, primary_kw):
    title = title.strip()
    title = re.sub(r'\s+', ' ', title)
    if len(title) > 60:
        # If contains | Calculatorship, try removing or shortening
        if '| Calculatorship' in title:
            base = title.replace('| Calculatorship', '').strip()
            if len(base) <= 60:
                title = base
            else:
                # trim base
                title = base[:57] + '...'
        else:
            title = title[:57] + '...'
    return title

for fpath in html_files:
    if fpath == '404.html':
        continue
    with open(fpath, 'r', encoding='utf-8', errors='ignore') as fp:
        content = fp.read()
    soup = BeautifulSoup(content, 'html.parser')

    title_tag = soup.find('title')
    old_title = title_tag.get_text(strip=True) if title_tag else ''

    desc_tag = soup.find('meta', attrs={'name': 'description'})
    old_desc = desc_tag['content'].strip() if desc_tag and desc_tag.has_attr('content') else ''

    primary_kw = ''
    reason = ''

    if fpath in calculator_meta:
        item = calculator_meta[fpath]
        new_title = item['title']
        new_desc = item['desc']
        primary_kw = item['keyword']
        reason = 'Standardized core tool/utility metadata for search intent & CTR'
    else:
        # Guide/article
        kw_tag = soup.find('meta', attrs={'name': 'keywords'})
        kws = kw_tag['content'].split(',') if kw_tag and kw_tag.has_attr('content') else []
        primary_kw = kws[0].strip() if kws else fpath.replace('-', ' ').replace('.html', '')

        # Check title length & quality
        if len(old_title) > 60 or len(old_title) < 25:
            new_title = optimize_title(old_title, primary_kw)
            reason += 'Adjusted title length to <= 60 chars. '
        else:
            new_title = old_title

        # Check description length & quality
        if len(old_desc) > 155 or len(old_desc) < 135:
            new_desc = optimize_desc(old_desc, primary_kw)
            reason += 'Adjusted description length to 140-155 chars. '
        else:
            new_desc = old_desc

    if new_title != old_title or new_desc != old_desc:
        changes.append({
            'file': fpath,
            'old_title': old_title,
            'new_title': new_title,
            'old_description': old_desc,
            'new_description': new_desc,
            'primary_keyword': primary_kw,
            'reason': reason.strip() or 'Improved keyword proximity and length compliance'
        })

print(f"Total pages identified for metadata updates: {len(changes)}")
with open('reports/meta-changes.csv', 'w', newline='', encoding='utf-8') as cf:
    writer = csv.DictWriter(cf, fieldnames=['file', 'old_title', 'new_title', 'old_description', 'new_description', 'primary_keyword', 'reason'])
    writer.writeheader()
    for row in changes:
        writer.writerow(row)
print("Saved reports/meta-changes.csv")
