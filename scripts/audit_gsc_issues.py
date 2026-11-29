import sys, os, glob, re
from bs4 import BeautifulSoup

sys.stdout.reconfigure(encoding='utf-8')

user_discovered = [
    '8th-pay-commission-salary-calculator-fitment-factor.html',
    'advance-tax-india-guide.html',
    'arbitrage-funds-india-complete-guide.html',
    'atal-pension-yojana-apy-guide.html',
    'capital-gains-tax-india.html',
    'child-education-planning.html',
    'debt-free-strategy-india.html',
    'elss-tax-saving.html',
    'epf-vs-ppf-vs-vpf.html',
    'fd-laddering-strategy.html',
    'fd-vs-debt-mutual-funds.html',
    'fire-movement-india.html',
    'form-16-tds-on-salary-guide-india.html',
    'gold-vs-mutual-funds.html',
    'gratuity-calculation-tax-exemption-india.html',
    'how-to-start-sip.html',
    'hra-exemption-calculation-india.html',
    'hra-exemption-rent-paid-to-parents-india.html',
    'income-tax-slabs-india-2026.html',
    'index-funds-vs-active-funds.html',
    'itr-u-updated-return-section-139-8a-guide.html',
    'joint-home-loan-tax-benefits-india-guide.html',
    'leave-encashment-tax-exemption-guide.html',
    'life-insurance-tax-deduction-india-guide.html',
    'mahila-samman-savings-certificate-mssc-guide.html',
    'national-savings-certificate-nsc-guide.html',
    'nps-guide.html',
    'nps-vatsalya-scheme-complete-guide.html',
    'nri-investment-rules-india.html',
    'old-vs-new-tax-regime.html',
    'pmjjby-pmsby-jan-suraksha-scheme-guide.html',
    'portfolio-rebalancing-guide-india.html',
    'post-office-time-deposit-potd-guide.html',
    'ppf-calculator.html',
    'ppf-rules-benefits-wealth-guide.html',
    'rbi-floating-rate-savings-bonds-guide.html',
    'rbi-retail-direct-scheme-guide.html',
    'retirement-planning-india.html',
    'rupee-cost-averaging.html',
    'section-54f-capital-gains-tax-exemption-guide.html',
    'section-80ccd2-corporate-nps-guide.html',
    'section-80dd-disability-dependent-tax-deduction-guide.html',
    'section-80ddb-medical-treatment-tax-deduction-guide.html',
    'section-80e-education-loan-tax-deduction-guide.html',
    'section-80g-donations-tax-deduction-guide.html',
    'section-80gg-rent-deduction-without-hra-guide.html',
    'section-89-relief-form-10e-arrears-tax-guide.html',
    'senior-citizen-fd-rates.html',
    'sovereign-gold-bond-guide-india.html',
    'step-up-sip-guide.html',
    'swp-for-retirement-income-guide.html',
    'tcs-on-lrs-overseas-remittance-guide.html',
    'term-insurance-guide-india.html',
    'treasury-bills-india-guide.html',
    'wedding-budget-planning.html'
]

user_404s = [
    'how-to-read-your-salary-slip-in-india-every-component-explained-2026.html',
    'home-loan-emi-explained-india',
    'how-to-invest-your-first-1000-in-india-beginners-complete-guide.html',
    'form-26as-vs-ais-vs-tis.html',
    'sip-vs-rd-which-is-better-for-salaried-indians-2026-math-tax-comparison.html',
    'ctc-vs-in-hand-salary-explained.html',
    'how-to-file-itr-1-sahaj-online.html',
    'mutual-fund-taxation-india.html',
    'freelancer-tax-guide-india.html'
]

user_alternates = [
    'how-to-start-your-first-sip-step-by-step',
    'what-is-cagr-mutual-fund-returns',
    'sip-during-market-crash',
    'mutual-fund-types-beginner-guide',
    'how-to-use-sip-calculator-guide',
    'rupee-cost-averaging-explained'
]

user_crawled = [
    'what-is-nps-national-pension-system-guide.html'
]

print("=== 1. DISCOVERED URLS AUDIT ===")
found_cnt = 0
canon_issues = 0
word_counts = []
low_word_pages = []

for fn in user_discovered:
    if not os.path.exists(fn):
        print(f"MISSING FILE: {fn}")
        continue
    found_cnt += 1
    with open(fn, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    
    canon = soup.find('link', rel='canonical')
    c_href = canon['href'] if canon else ''
    expected_canon = f"https://www.calculatorship.in/{os.path.splitext(fn)[0]}"
    if c_href != expected_canon:
        canon_issues += 1
        print(f"CANONICAL MISMATCH: {fn} -> has '{c_href}', expected '{expected_canon}'")
    
    text = soup.get_text()
    wc = len(re.findall(r'\b\w+\b', text))
    word_counts.append(wc)
    if wc < 1000:
        low_word_pages.append((fn, wc))

print(f"Total Discovered Checked: {len(user_discovered)}")
print(f"Files existing: {found_cnt}")
print(f"Canonical mismatches: {canon_issues}")
if word_counts:
    print(f"Word count stats: Min={min(word_counts)}, Max={max(word_counts)}, Avg={sum(word_counts)/len(word_counts):.1f}")
print(f"Pages with <1000 words: {len(low_word_pages)} -> {low_word_pages}")

print("\n=== 2. 404 URLS AUDIT ===")
for u in user_404s:
    clean = u.replace('.html', '')
    fn_html = f"{clean}.html"
    exists = os.path.exists(fn_html) or os.path.exists(u)
    print(f"404 URL: {u} | Exists locally: {exists}")

print("\n=== 3. ALTERNATE PAGES WITH PROPER CANONICAL AUDIT ===")
for u in user_alternates:
    clean = u.replace('.html', '')
    fn_html = f"{clean}.html"
    if os.path.exists(fn_html):
        with open(fn_html, 'r', encoding='utf-8') as f:
            soup = BeautifulSoup(f.read(), 'html.parser')
        canon = soup.find('link', rel='canonical')
        c_href = canon['href'] if canon else 'None'
        print(f"Alternate target: {u} -> local file {fn_html} has canonical: {c_href}")
    else:
        print(f"Alternate target: {u} -> local file NOT found: {fn_html}")

print("\n=== 4. CRAWLED CURRENTLY NOT INDEXED AUDIT ===")
for u in user_crawled:
    fn_html = u if u.endswith('.html') else f"{u}.html"
    if os.path.exists(fn_html):
        with open(fn_html, 'r', encoding='utf-8') as f:
            soup = BeautifulSoup(f.read(), 'html.parser')
        canon = soup.find('link', rel='canonical')
        c_href = canon['href'] if canon else 'None'
        print(f"Crawled target: {u} -> canonical: {c_href}")
    else:
        print(f"Crawled target: {u} -> NOT found")
