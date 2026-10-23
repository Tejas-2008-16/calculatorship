import glob
import re

files = glob.glob('*.html')

topics = {
    "CTC vs in-hand salary": ["ctc-vs-in-hand-salary-explained.html", "Ctc-vs-in-hand-salary-explained.html"],
    "EPF withdrawal rules": ["epf-withdrawal-rules-25-percent-minimum-balance.html"],
    "home loan tax benefits": ["joint-home-loan-tax-benefits-india-guide.html"],
    "ESOP/RSU taxation": [],
    "capital gains on sale of property": ["section-54f-capital-gains-tax-exemption-guide.html", "section-54ec-capital-gains-bonds-guide.html", "capital-gains-tax-india.html"],
    "SIP vs RD vs PPF": ["recurring-deposit-rd-calculator-guide-india.html", "ppf-rules-benefits-wealth-guide.html", "sip-vs-lumpsum.html"],
    "TDS on FD interest and Form 15G/15H": ["form-16-tds-on-salary-guide-india.html", "80tta-vs-80ttb-interest-exemption-guide.html"],
    "advance tax due dates": ["advance-tax-india-guide.html"],
    "how to invest in IPOs and open a demat account": [],
    "international funds taxation": ["us-stocks-india-tax-schedule-fa-guide.html"],
    "arbitrage and hybrid fund taxation": ["arbitrage-funds-india-complete-guide.html"],
    "Atal Pension Yojana": ["atal-pension-yojana-apy-guide.html"]
}

for t, related in topics.items():
    existing_found = [f for f in related if f in files]
    print(f"Topic: {t}")
    if existing_found:
        print(f"  EXISTS / PARTIALLY COVERED: {', '.join(existing_found)}")
    else:
        print(f"  DOES NOT EXIST (Ready for backlog)")
