import csv
import re

with open('reports/inventory.csv', 'r', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))

file_set = {r['file']: r for r in rows}

pairs = [
    ('credit-score-guide-india.html', 'cibil-credit-score-improvement-guide.html'),
    ('mutual-fund-categories-guide.html', 'mutual-fund-categories-india.html'),
    ('how-to-read-a-mutual-fund-factsheet.html', 'how-to-read-mutual-fund-factsheet.html'),
    ('how-to-start-sip.html', 'how-to-start-your-first-sip-step-by-step.html'),
    ('how-to-use-sip-calculator-guide.html', 'how-to-use-sip-calculator-complete-guide.html'),
    ('emergency-fund-guide.html', 'emergency-fund-guide-india.html'),
    ('sovereign-gold-bond-guide-india.html', 'sovereign-gold-bond-sgb-guide-india.html'),
    ('sip-mistakes-to-avoid.html', '5-common-sip-mistakes-to-avoid.html'),
    ('sip-pause-vs-stop-mutual-fund.html', 'sip-pause-vs-stop-vs-continue.html'),
    ('rupee-cost-averaging.html', 'rupee-cost-averaging-explained.html'),
    ('inflation-and-your-savings.html', 'inflation-impact-on-savings-india.html'),
    ('what-is-inflation-and-how-it-affects-you.html', 'inflation-impact-on-savings-india.html'),
    ('epf-vs-ppf-vs-vpf.html', 'epf-vs-ppf-vs-nps-retirement-account-india.html'),
    ('fd-vs-debt-mutual-funds.html', 'fd-vs-debt-mutual-funds-india-2026.html'),
    ('fd-vs-debt-mutual-funds.html', 'fd-vs-mutual-funds-india.html'),
    ('home-loan-prepayment-vs-sip.html', 'home-loan-prepayment-vs-sip-strategy.html'),
    ('swp-systematic-withdrawal-plan-guide.html', 'what-is-swp-systematic-withdrawal-plan.html'),
    ('what-is-swp-systematic-withdrawal-plan.html', 'swp-for-retirement-income-guide.html'),
    ('elss-funds-tax-saving-guide.html', 'elss-tax-saving.html'),
    ('retirement-planning-guide.html', 'retirement-planning-india.html'),
    ('hra-exemption-calculation-india.html', 'hra-exemption-rent-paid-to-parents-india.html'),
    ('index-funds-vs-active-funds.html', 'active-vs-passive-mutual-funds.html')
]

for p1, p2 in pairs:
    e1 = p1 in file_set
    e2 = p2 in file_set
    t1 = file_set[p1]['type'] if e1 else 'MISSING'
    t2 = file_set[p2]['type'] if e2 else 'MISSING'
    b1 = file_set[p1]['linked_from_blog'] if e1 else 'N'
    b2 = file_set[p2]['linked_from_blog'] if e2 else 'N'
    print(f"{p1} ({t1}, blog:{b1}) vs {p2} ({t2}, blog:{b2})")
