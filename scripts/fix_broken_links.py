import glob
import re

# Mapping of old/typo paths to clean canonical paths
link_corrections = {
    '/capital-gains-tax-india-guide.html': '/capital-gains-tax-india',
    '/emergency-fund-guide.html': '/emergency-fund-guide-india',
    '/mutual-fund-taxation-india.html': '/mutual-fund-taxation-india-complete-guide',
    '/form-26as-vs-ais-vs-tis.html': '/form-26as-vs-ais-vs-tis-guide',
    '/how-to-file-itr-1-sahaj-online.html': '/how-to-file-itr-1-online-salaried-guide',
    '/home-loan-emi-explained-india.html': '/emi-calculator',
    '/term-insurance-vs-endowment.html': '/term-insurance-vs-endowment-plans',
    '/elss-tax-saving-mutual-funds.html': '/elss-tax-saving',
    '/section-80d-health-insurance-deduction-guide.html': '/health-insurance-80d-tax-deduction-guide',
    '/term-insurance-india-guide.html': '/term-insurance-guide-india',
    '/old-vs-new-tax-regime-comparison.html': '/old-vs-new-tax-regime',
    '/rd-calculator.html': '/recurring-deposit-rd-calculator-guide-india',
    '/what-is-nsc-guide.html': '/national-savings-certificate-nsc-guide',
    '/sovereign-gold-bond-guide.html': '/sovereign-gold-bond-guide-india',
    '/senior-citizen-savings-scheme-scss-guide.html': '/scss-vs-fixed-deposit',
    '/income-tax-slabs-fy-2026-27.html': '/income-tax-slabs-india-2026',
    '/sip-calculator.html': '/',
    'https://www.calculatorship.in/index.html': 'https://www.calculatorship.in/'
}

html_files = sorted(glob.glob('*.html'))
fixed_count = 0

for fpath in html_files:
    with open(fpath, 'r', encoding='utf-8', errors='ignore') as fp:
        c = fp.read()
    
    modified = False
    for bad_link, good_link in link_corrections.items():
        if bad_link in c:
            c = c.replace(bad_link, good_link)
            modified = True

    # Also clean any leftover .html in href="/page.html"
    c = re.sub(r'href=["\']/([a-zA-Z0-9-]+)\.html(["\']|\#[^"\']*["\'])', r'href="/\1\2', c)

    if modified:
        with open(fpath, 'w', encoding='utf-8') as fp_out:
            fp_out.write(c)
        fixed_count += 1

print(f"Fixed broken internal links across {fixed_count} files successfully.")
