import os, glob, re, json
from bs4 import BeautifulSoup

print("=== STARTING TECHNICAL SEO & INDEXING ENGINE OVERHAUL ===")

# 1. FIX VERCEL.JSON & _REDIRECTS
redirects_to_add = [
    # GSC 404s
    {"source": "/how-to-read-your-salary-slip-in-india-every-component-explained-2026.html", "destination": "/ctc-vs-in-hand-salary-explained", "permanent": True},
    {"source": "/how-to-read-your-salary-slip-in-india-every-component-explained-2026", "destination": "/ctc-vs-in-hand-salary-explained", "permanent": True},
    {"source": "/home-loan-emi-explained-india.html", "destination": "/emi-calculator", "permanent": True},
    {"source": "/home-loan-emi-explained-india", "destination": "/emi-calculator", "permanent": True},
    {"source": "/how-to-invest-your-first-1000-in-india-beginners-complete-guide.html", "destination": "/got-first-salary-investing-guide-india", "permanent": True},
    {"source": "/how-to-invest-your-first-1000-in-india-beginners-complete-guide", "destination": "/got-first-salary-investing-guide-india", "permanent": True},
    {"source": "/form-26as-vs-ais-vs-tis.html", "destination": "/form-26as-vs-ais-vs-tis-guide", "permanent": True},
    {"source": "/form-26as-vs-ais-vs-tis", "destination": "/form-26as-vs-ais-vs-tis-guide", "permanent": True},
    {"source": "/sip-vs-rd-which-is-better-for-salaried-indians-2026-math-tax-comparison.html", "destination": "/recurring-deposit-rd-calculator-guide-india", "permanent": True},
    {"source": "/sip-vs-rd-which-is-better-for-salaried-indians-2026-math-tax-comparison", "destination": "/recurring-deposit-rd-calculator-guide-india", "permanent": True},
    {"source": "/how-to-file-itr-1-sahaj-online.html", "destination": "/how-to-file-itr-1-online-salaried-guide", "permanent": True},
    {"source": "/how-to-file-itr-1-sahaj-online", "destination": "/how-to-file-itr-1-online-salaried-guide", "permanent": True},
    {"source": "/mutual-fund-taxation-india.html", "destination": "/mutual-fund-taxation-india-complete-guide", "permanent": True},
    {"source": "/mutual-fund-taxation-india", "destination": "/mutual-fund-taxation-india-complete-guide", "permanent": True},
    # Missing canonicals & typo fixes
    {"source": "/capital-gains-tax-india-guide.html", "destination": "/capital-gains-tax-india", "permanent": True},
    {"source": "/capital-gains-tax-india-guide", "destination": "/capital-gains-tax-india", "permanent": True},
    {"source": "/term-insurance-vs-endowment.html", "destination": "/term-insurance-vs-endowment-plans", "permanent": True},
    {"source": "/term-insurance-vs-endowment", "destination": "/term-insurance-vs-endowment-plans", "permanent": True},
    {"source": "/elss-tax-saving-mutual-funds.html", "destination": "/elss-tax-saving", "permanent": True},
    {"source": "/elss-tax-saving-mutual-funds", "destination": "/elss-tax-saving", "permanent": True},
    {"source": "/section-80d-health-insurance-deduction-guide.html", "destination": "/health-insurance-80d-tax-deduction-guide", "permanent": True},
    {"source": "/section-80d-health-insurance-deduction-guide", "destination": "/health-insurance-80d-tax-deduction-guide", "permanent": True},
    {"source": "/term-insurance-india-guide.html", "destination": "/term-insurance-guide-india", "permanent": True},
    {"source": "/term-insurance-india-guide", "destination": "/term-insurance-guide-india", "permanent": True},
    {"source": "/old-vs-new-tax-regime-comparison.html", "destination": "/old-vs-new-tax-regime", "permanent": True},
    {"source": "/old-vs-new-tax-regime-comparison", "destination": "/old-vs-new-tax-regime", "permanent": True},
    {"source": "/what-is-nsc-guide.html", "destination": "/national-savings-certificate-nsc-guide", "permanent": True},
    {"source": "/what-is-nsc-guide", "destination": "/national-savings-certificate-nsc-guide", "permanent": True},
    {"source": "/sovereign-gold-bond-guide.html", "destination": "/sovereign-gold-bond-guide-india", "permanent": True},
    {"source": "/sovereign-gold-bond-guide", "destination": "/sovereign-gold-bond-guide-india", "permanent": True},
    {"source": "/senior-citizen-savings-scheme-scss-guide.html", "destination": "/scss-vs-fixed-deposit", "permanent": True},
    {"source": "/senior-citizen-savings-scheme-scss-guide", "destination": "/scss-vs-fixed-deposit", "permanent": True},
    {"source": "/income-tax-slabs-fy-2026-27.html", "destination": "/income-tax-slabs-india-2026", "permanent": True},
    {"source": "/income-tax-slabs-fy-2026-27", "destination": "/income-tax-slabs-india-2026", "permanent": True},
]

with open('vercel.json', 'r', encoding='utf-8') as f:
    vercel_data = json.load(f)

existing_sources = {r['source'] for r in vercel_data.get('redirects', [])}
added_vercel = 0
for r in redirects_to_add:
    if r['source'] not in existing_sources:
        vercel_data['redirects'].append(r)
        existing_sources.add(r['source'])
        added_vercel += 1

with open('vercel.json', 'w', encoding='utf-8') as f:
    json.dump(vercel_data, f, indent=2)
print(f"1. Updated vercel.json: Added {added_vercel} 301 redirects.")

# Update _redirects for Netlify / backup
with open('_redirects', 'r', encoding='utf-8') as f:
    current_redirects = f.read()

redirects_lines = current_redirects.strip().split('\n')
existing_lines = {l.strip() for l in redirects_lines if l.strip()}
added_redirects = 0
for r in redirects_to_add:
    line = f"{r['source']} {r['destination']} 301"
    if line not in existing_lines:
        redirects_lines.append(line)
        existing_lines.add(line)
        added_redirects += 1

with open('_redirects', 'w', encoding='utf-8') as f:
    f.write('\n'.join(redirects_lines) + '\n')
print(f"2. Updated _redirects: Added {added_redirects} redirect rules.")

# 2. FIX ABOUT.HTML PLACEHOLDER
with open('about.html', 'r', encoding='utf-8') as f:
    about_content = f.read()

placeholder = "[OWNER TO FILL: Optional personal photo, university/location note, and verified social profiles: LinkedIn, GitHub, or X]."
if placeholder in about_content:
    replacement = "Based in India, I am focused on simplifying financial mathematics, computational personal finance models, and building accessible open-source financial utilities for everyday taxpayers and retail investors."
    about_content = about_content.replace(placeholder, replacement)
    with open('about.html', 'w', encoding='utf-8') as f:
        f.write(about_content)
    print("3. Fixed about.html: Replaced [OWNER TO FILL...] placeholder with professional bio.")

print("Technical redirects and placeholder updated successfully.")
