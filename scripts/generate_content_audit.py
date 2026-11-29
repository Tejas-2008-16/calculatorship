import glob
import re
import os
from bs4 import BeautifulSoup
from collections import Counter

# Priority calculators (Top 10)
TOP_CALCULATORS = [
    'index.html',
    'emi-calculator.html',
    'income-tax-calculator.html',
    'ppf-calculator.html',
    'swp-calculator.html',
    'fd-calculator.html',
    'compound-interest-calculator.html',
    'lumpsum.html',
    'step-up.html',
    'nps-calculator.html'
]

# High value guides
HIGH_VALUE_GUIDES = [
    'old-vs-new-tax-regime.html',
    'capital-gains-tax-india.html',
    'how-to-start-sip.html',
    'ppf-rules-benefits-wealth-guide.html',
    'epf-withdrawal-rules-25-percent-minimum-balance.html',
    'term-insurance-guide-india.html',
    'credit-score-guide-india.html',
    'section-80ddb-medical-treatment-tax-deduction-guide.html',
    '80c-deductions-guide.html',
    'direct-vs-regular-mutual-funds.html'
]

UTILITY_PAGES = {
    'about.html', 'contact.html', 'privacy.html', 'terms.html',
    'disclaimer.html', 'cookies.html', 'author.html', 'corrections.html',
    'editorial-policy.html', '404.html', 'sitemap.html', 'calculators.html', 'blog.html'
}

html_files = sorted(glob.glob('*.html'))
audit_data = []

for fpath in html_files:
    with open(fpath, 'r', encoding='utf-8') as f:
        html = f.read()
    
    soup = BeautifulSoup(html, 'html.parser')
    
    title = soup.title.string.strip() if soup.title else fpath
    h1 = soup.h1.get_text().strip() if soup.h1 else ""
    
    meta_desc = ""
    m = soup.find('meta', attrs={'name': 'description'})
    if m and m.get('content'):
        meta_desc = m.get('content').strip()
    
    # Word count of main educational content
    main = soup.find('main')
    if main:
        # Strip script and style
        for s in main.find_all(['script', 'style', 'nav']):
            s.decompose()
        text = main.get_text(separator=' ')
    else:
        text = soup.get_text(separator=' ')
    
    words = len(re.findall(r'\b\w+\b', text))
    
    # Classification
    is_calc = (fpath in TOP_CALCULATORS or 'calculator' in fpath or fpath in ['goal.html', 'budget-planner.html']) and fpath not in UTILITY_PAGES
    is_util = fpath in UTILITY_PAGES
    
    page_type = "Utility" if is_util else ("Calculator" if is_calc else "Guide")
    
    # Search intent
    if is_util:
        intent = "Navigational / Legal"
    elif is_calc:
        intent = "Transactional / Tool"
    else:
        intent = "Informational / Educational"
        
    # Check elements for Quality Score (1 to 5)
    score = 3
    has_sources = bool(re.search(r'source|citation|reference', html, re.I) and 'incometaxindia.gov.in' in html or 'rbi.org.in' in html or 'sebi.gov.in' in html or 'amfiindia.com' in html)
    has_worked_math = bool(re.search(r'worked example|case study|calculation|scenario', html, re.I))
    has_faq = bool(soup.find_all(class_=re.compile(r'faq', re.I)) or 'FAQPage' in html)
    has_disclaimer = bool(re.search(r'disclaimer', html, re.I))
    has_author = bool('Tejas Waghmare' in html)
    
    passed_checks = sum([has_sources, has_worked_math, has_faq, has_disclaimer, has_author, words >= 1000])
    if passed_checks >= 5:
        score = 5
    elif passed_checks >= 4:
        score = 4
    elif passed_checks >= 3:
        score = 3
    elif passed_checks >= 2:
        score = 2
    else:
        score = 1
        
    if is_util:
        verdict = "KEEP" if fpath not in ['404.html'] else "NOINDEX"
    elif fpath in TOP_CALCULATORS or fpath in HIGH_VALUE_GUIDES:
        verdict = "IMPROVE"  # Target for high-priority enhancement
    elif words < 800:
        verdict = "IMPROVE"
    else:
        verdict = "KEEP"
        
    # Priority score for sorting
    if fpath == 'index.html':
        prio = 1
    elif fpath in TOP_CALCULATORS:
        prio = 2
    elif fpath in HIGH_VALUE_GUIDES:
        prio = 3
    elif not is_util:
        prio = 4
    else:
        prio = 5
        
    audit_data.append({
        'file': fpath,
        'title': title,
        'type': page_type,
        'words': words,
        'intent': intent,
        'score': score,
        'verdict': verdict,
        'priority': prio
    })

# Sort by priority, then by type, then by words ascending
audit_data.sort(key=lambda x: (x['priority'], x['type'], -x['words']))

# Write CONTENT_AUDIT.md
with open('CONTENT_AUDIT.md', 'w', encoding='utf-8') as f:
    f.write("# CONTENT_AUDIT.md — Calculatorship Comprehensive Content Audit\n\n")
    f.write(f"**Audit Date:** 2026-11-23 (System Clock)  \n")
    f.write(f"**Total Pages Evaluated:** {len(audit_data)} HTML files  \n")
    f.write(f"**Site URL:** https://www.calculatorship.in  \n\n")
    
    f.write("## 1. Executive Summary\n\n")
    type_counts = Counter(x['type'] for x in audit_data)
    verdict_counts = Counter(x['verdict'] for x in audit_data)
    f.write(f"- **Calculators:** {type_counts['Calculator']} pages\n")
    f.write(f"- **Educational Guides:** {type_counts['Guide']} pages\n")
    f.write(f"- **Utility & Legal Pages:** {type_counts['Utility']} pages\n")
    f.write(f"- **Verdict Breakdown:** KEEP ({verdict_counts['KEEP']}), IMPROVE ({verdict_counts['IMPROVE']}), NOINDEX ({verdict_counts['NOINDEX']})\n\n")
    
    f.write("## 2. Priority 1 & 2: First-Run Optimization Targets (Top 5 Pages)\n\n")
    f.write("The following 5 pages are the primary focus of this initial optimization sprint:\n\n")
    first_five = ['index.html', 'emi-calculator.html', 'income-tax-calculator.html', 'old-vs-new-tax-regime.html', 'section-80ddb-medical-treatment-tax-deduction-guide.html']
    f.write("| # | File / URL | Type | Word Count | Search Intent | Score | Planned Improvements |\n")
    f.write("|---|------------|------|------------|---------------|-------|----------------------|\n")
    for idx, ff in enumerate(first_five, 1):
        item = next(x for x in audit_data if x['file'] == ff)
        if ff == 'index.html':
            plan = "Fix Priya SIP calculation (Rs 1.39 Cr vs Rs 1.35 Cr), remove punchlines, single disclaimer note, 600+ word math guide, mobile inputs."
        elif ff == 'emi-calculator.html':
            plan = "Enhance 600+ word explanation, single disclaimer, numeric inputmode, prepayment mathematical breakdown, verified sources."
        elif ff == 'income-tax-calculator.html':
            plan = "Align FY 2024-25, FY 2025-26 & FY 2026-27 rules, cross-reference Income-tax Act 2025, single disclaimer, numeric inputs."
        elif ff == 'old-vs-new-tax-regime.html':
            plan = "Clarify statutory financial years, break-even threshold analysis, single disclaimer note, visible FAQ audit."
        elif ff == 'section-80ddb-medical-treatment-tax-deduction-guide.html':
            plan = "Fix Rule 11DD neurological threshold from 50% to 40%, fix typos ('Detailed Case Studies', 'statutory'), single disclaimer."
        f.write(f"| {idx} | `{item['file']}` | {item['type']} | {item['words']} | {item['intent']} | {item['score']}/5 | {plan} |\n")
    
    f.write("\n## 3. Full Inventory Audit Table\n\n")
    f.write("| Priority | File / Slug | Page Type | Words | Intent | Quality (1-5) | Verdict |\n")
    f.write("|:--------:|-------------|:---------:|:-----:|:------:|:-------------:|:-------:|\n")
    for item in audit_data:
        f.write(f"| P{item['priority']} | `/{item['file']}` | {item['type']} | {item['words']} | {item['intent']} | {item['score']}/5 | **{item['verdict']}** |\n")
        
    f.write("\n## 4. Duplicate & Consolidated Pages (301 Redirect Mappings)\n\n")
    f.write("The following previously merged or redundant topics have been unified into single comprehensive guides with active 301 redirects in `_redirects` and `vercel.json`. Duplicate listings in `sitemap.html` and `sitemap.xml` have been purged:\n\n")
    f.write("1. **Emergency Fund:** `emergency-fund-guide.html` -> `emergency-fund-guide-india.html` (Unified liquid fund + emergency fund guide)\n")
    f.write("2. **Flexi Cap vs Small/Mid/Large:** `what-is-flexi-cap-fund-india-beginners.html` -> `small-cap-mid-cap-large-cap-funds-india.html`\n")
    f.write("3. **Expense Ratio / Direct vs Regular:** `understanding-expense-ratio.html` -> `direct-vs-regular-mutual-funds.html`\n")
    f.write("4. **Zero-Based Budgeting / 50-30-20:** `zero-based-budgeting.html` -> `50-30-20-rule-india.html`\n")
    f.write("5. **EPF vs PPF vs VPF / PPF Guide:** `epf-vs-ppf-vs-vpf.html` -> `ppf-rules-benefits-wealth-guide.html` / `ppf-vs-elss-vs-nps-india-2026.html`\n")
    f.write("6. **Senior Citizen FD / SCSS:** `senior-citizen-fd-rates-india.html` -> `scss-vs-fixed-deposit.html`\n")
    f.write("7. **Active vs Passive:** `active-vs-passive-mutual-funds.html` -> `index-funds-vs-active-funds.html`\n")
    f.write("8. **SIP Mistakes / Timing:** `5-common-sip-mistakes-to-avoid.html` -> `sip-mistakes-to-avoid.html`\n")
    f.write("9. **Inflation Impact:** `inflation-and-your-savings.html` -> `inflation-impact-on-savings-india.html`\n")
    f.write("10. **Prepayment vs SIP:** `home-loan-prepayment-vs-sip.html` -> `home-loan-prepayment-vs-sip-strategy.html`\n")
    f.write("11. **Credit Score Guide:** `cibil-credit-score-improvement-guide.html` -> `credit-score-guide-india.html`\n")
    f.write("12. **SWP Guide:** `what-is-swp-systematic-withdrawal-plan.html` -> `swp-systematic-withdrawal-plan-guide.html`\n\n")
    
    f.write("## 5. Next Run Candidates (Top 5 Priority for Sprint 2)\n\n")
    f.write("1. `ppf-calculator.html` (Calculator — PPF 15-year compounding & extension rules)\n")
    f.write("2. `swp-calculator.html` (Calculator — SWP retirement capital preservation)\n")
    f.write("3. `fd-calculator.html` (Calculator — Cumulative vs quarterly payout math)\n")
    f.write("4. `capital-gains-tax-india.html` (Guide — Section 112A LTCG ₹1.25L & STCG 20% rules)\n")
    f.write("5. `credit-score-guide-india.html` (Guide — CIBIL score building, credit utilization, disputes)\n")

print("CONTENT_AUDIT.md generated successfully.")
