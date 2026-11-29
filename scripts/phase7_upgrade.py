"""
Phase 7 Deep SEO, AEO/GEO, Humanizer & Visual Brand Upgrade (Pages 61–70):
 61. freelancer-tax-guide-india.html
 62. gift-tax-rules-india-section-56-guide.html
 63. gold-vs-mutual-funds.html
 64. got-first-salary-investing-guide-india.html
 65. gratuity-calculation-tax-exemption-india.html
 66. health-insurance-80d-tax-deduction-guide.html
 67. home-loan-balance-transfer-guide-india.html
 68. home-loan-prepayment-vs-sip-strategy.html
 69. how-gold-price-is-decided-in-india-guide.html
 70. how-to-apply-ipo-india-upi-asba-guide.html
"""

import re

PHASE7_META = {
    "freelancer-tax-guide-india.html": {
        "title": "Freelancer Tax Guide India: Section 44ADA, ITR-4 &amp; GST LUT",
        "desc": "Practical tax guide for Indian freelancers and consultants: Section 44ADA presumptive taxation (₹75 Lakh limit), advance tax, GST LUT, and ITR-4 filing.",
    },
    "gift-tax-rules-india-section-56-guide.html": {
        "title": "Gift Tax Rules India: Section 56(2)(x) Exemptions &amp; ₹50k Rule",
        "desc": "Statutory guide to Gift Tax rules under Section 56(2)(x) in India: ₹50,000 non-relative cap, exempt relatives list, wedding gifts, and clubbing rules.",
    },
    "gold-vs-mutual-funds.html": {
        "title": "Gold vs Mutual Funds India: Returns, Tax &amp; Inflation Math",
        "desc": "Compare Gold vs Mutual Funds in India across Sovereign Gold Bonds (SGB), Gold ETFs, physical gold, and equity funds using historical returns and LTCG tax.",
    },
    "got-first-salary-investing-guide-india.html": {
        "title": "First Salary Investing Guide India: Budget, Safety &amp; First SIP",
        "desc": "Got your first salary in India? Follow this 5-step investing guide covering a 50/30/20 rupee budget, 3-month emergency fund, health cover, and first SIP.",
    },
    "gratuity-calculation-tax-exemption-india.html": {
        "title": "Gratuity Calculation &amp; Tax Exemption India: 15/26 Rule Guide",
        "desc": "Learn gratuity calculation and tax exemption rules in India: Payment of Gratuity Act 15/26 formula, 5-year service eligibility, and ₹20 Lakh Section 10(10).",
    },
    "health-insurance-80d-tax-deduction-guide.html": {
        "title": "Section 80D Health Insurance Tax Deduction India (FY 2026-27)",
        "desc": "Complete Section 80D health insurance tax deduction guide for India FY 2026-27: ₹25,000 self limit, ₹50,000 senior parents cap, and preventive check-ups.",
    },
    "home-loan-balance-transfer-guide-india.html": {
        "title": "Home Loan Balance Transfer India: Break-Even &amp; MODT Math",
        "desc": "Check whether a home loan balance transfer saves money in India with a ₹50 Lakh worked example, processing and MODT fees, break-even months, and RBI rules.",
    },
    "home-loan-prepayment-vs-sip-strategy.html": {
        "title": "Home Loan Prepayment vs SIP India: 20-Year Comparison Math",
        "desc": "Compare home loan prepayment vs mutual fund SIP in India over 20 years, including the 1-extra-EMI-per-year rule and a 5% annual step-up hybrid strategy.",
    },
    "how-gold-price-is-decided-in-india-guide.html": {
        "title": "How Gold Price Is Decided in India: 22K vs 24K, GST &amp; HUID",
        "desc": "Learn how daily gold prices are decided in India from global spot rates and customs duty to retail bills, 22K vs 24K purity, 3% GST, and making charges.",
    },
    "how-to-apply-ipo-india-upi-asba-guide.html": {
        "title": "How to Apply for an IPO in India via UPI &amp; ASBA (T+3 Guide)",
        "desc": "Step-by-step guide on how to apply for an IPO in India using UPI and bank ASBA: lot size math, ₹5 Lakh UPI limit, mandate approval, and T+3 listing rules.",
    },
}

FIRST_SALARY_TABLE = """
<div style="overflow-x:auto; margin:1.25rem 0 1.75rem;">
  <table>
    <thead>
      <tr>
        <th>Monthly Take-Home Salary</th>
        <th>50% Essential Needs</th>
        <th>30% Lifestyle &amp; Personal</th>
        <th>20% Emergency Fund &amp; SIP</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>₹30,000</strong></td>
        <td>₹15,000</td>
        <td>₹9,000</td>
        <td><strong>₹6,000</strong></td>
      </tr>
      <tr>
        <td><strong>₹50,000</strong></td>
        <td>₹25,000</td>
        <td>₹15,000</td>
        <td><strong>₹10,000</strong></td>
      </tr>
      <tr>
        <td><strong>₹80,000</strong></td>
        <td>₹40,000</td>
        <td>₹24,000</td>
        <td><strong>₹16,000</strong></td>
      </tr>
    </tbody>
  </table>
</div>
"""


def update_meta(html, title, desc):
    html = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", html, count=1, flags=re.IGNORECASE | re.DOTALL)
    html = re.sub(
        r'<meta\b[^>]*name=["\']description["\'][^>]*/?>',
        f'<meta name="description" content="{desc}">',
        html,
        count=1,
        flags=re.IGNORECASE,
    )
    html = re.sub(
        r'<meta\b[^>]*property=["\']og:title["\'][^>]*/?>',
        f'<meta property="og:title" content="{title}">',
        html,
        count=1,
        flags=re.IGNORECASE,
    )
    html = re.sub(
        r'<meta\b[^>]*property=["\']og:description["\'][^>]*/?>',
        f'<meta property="og:description" content="{desc}">',
        html,
        count=1,
        flags=re.IGNORECASE,
    )
    html = re.sub(
        r'<meta\b[^>]*name=["\']twitter:title["\'][^>]*/?>',
        f'<meta name="twitter:title" content="{title}">',
        html,
        count=1,
        flags=re.IGNORECASE,
    )
    html = re.sub(
        r'<meta\b[^>]*name=["\']twitter:description["\'][^>]*/?>',
        f'<meta name="twitter:description" content="{desc}">',
        html,
        count=1,
        flags=re.IGNORECASE,
    )
    return html


def harmonize_colors(html):
    for old, new in [
        ("accent-color:#2563eb", "accent-color:#006B47"),
        ("color:#2563eb", "color:#006B47"),
        ("color: #2563eb", "color:#006B47"),
        ("background:#eff6ff", "background:#ECF7F2"),
        ("color:#1e40af", "color:#005236"),
    ]:
        html = html.replace(old, new)
    return html


def run_phase7():
    for fn, meta in PHASE7_META.items():
        with open(fn, "r", encoding="utf-8", errors="ignore") as f:
            html = f.read()

        html = update_meta(html, meta["title"], meta["desc"])
        html = harmonize_colors(html)

        html = html.replace(
            '<span style="font-size:1.5rem; flex-shrink:0;">⚠️</span>',
            '<span style="font-size:0.78rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; background:#FEF3C7; color:#92400E; padding:3px 8px; border-radius:4px; flex-shrink:0;">Note</span>',
        )

        if fn == "gift-tax-rules-india-section-56-guide.html":
            html = html.replace("succession, or legal testament", "succession, or a valid legal will")

        if fn == "got-first-salary-investing-guide-india.html":
            html = re.sub(r'<span class="author-verified-badge"[^>]*>✓</span>', "", html)
            html = html.replace("✕", "&times;")
            if "<table" not in html.lower():
                html = html.replace(
                    '<h2 id="budgeting-rule">1. The 50/30/20 Rule (Adapted for Indian Professionals)</h2>',
                    '<h2 id="budgeting-rule">1. The 50/30/20 Rule (Adapted for Indian Professionals)</h2>\n' + FIRST_SALARY_TABLE,
                    1,
                )

        with open(fn, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print(f"Upgraded {fn}")


if __name__ == "__main__":
    run_phase7()
