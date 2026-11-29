"""
Phase 12 Deep SEO, AEO/GEO, Humanizer, AdSense Compliance & Visual Upgrade (Pages 111–120):
111. rule-of-72-114-144.html
112. rupee-cost-averaging.html
113. scss-vs-fixed-deposit.html
114. section-54ec-capital-gains-bonds-guide.html
115. section-54f-capital-gains-tax-exemption-guide.html
116. section-80ccd2-corporate-nps-guide.html
117. section-80dd-disability-dependent-tax-deduction-guide.html
118. section-80ddb-medical-treatment-tax-deduction-guide.html
119. section-80e-education-loan-tax-deduction-guide.html
120. section-80g-donations-tax-deduction-guide.html
"""

import re

PHASE12_META = {
    "rule-of-72-114-144.html": {
        "title": "Rule of 72, 114 and 144: Mental Math for Indian Investors",
        "desc": "Use the Rule of 72, 114, and 144 shortcuts to estimate how fast your money doubles, triples, or quadruples across Indian FDs, mutual funds, and SIPs.",
    },
    "rupee-cost-averaging.html": {
        "title": "Rupee Cost Averaging India: How Monthly SIPs Beat Timing",
        "desc": "Understand Rupee Cost Averaging in Indian mutual fund SIPs with a 6-month NAV table comparing fixed monthly units vs lumpsum average purchase prices.",
    },
    "scss-vs-fixed-deposit.html": {
        "title": "SCSS vs Senior Citizen Fixed Deposit India: 8.2% Rate Math",
        "desc": "Compare Senior Citizen Savings Scheme (SCSS) vs Senior Citizen Bank FDs in India: 8.2% sovereign rate, ₹30 Lakh cap, Section 80C, and quarterly payouts.",
    },
    "section-54ec-capital-gains-bonds-guide.html": {
        "title": "Section 54EC Capital Gains Bonds India: ₹50L Cap &amp; Rules",
        "desc": "Guide to Section 54EC Capital Gains Bonds in India: 6-month deposit deadline, ₹50 Lakh cap, 5-year lock-in, REC/PFC/IRFC issuers, and 5.25% taxable yield.",
    },
    "section-54f-capital-gains-tax-exemption-guide.html": {
        "title": "Section 54F Capital Gains Tax Exemption India: Full Formula",
        "desc": "Guide to Section 54F capital gains exemption in India: save LTCG tax on stocks, mutual funds, or gold by reinvesting net sale proceeds into one home.",
    },
    "section-80ccd2-corporate-nps-guide.html": {
        "title": "Section 80CCD(2) Corporate NPS India: 14% New Regime Rule",
        "desc": "Guide to Section 80CCD(2) Corporate NPS in India: 14% employer contribution limit under New Tax Regime, salary restructuring math, and Old vs New rules.",
    },
    "section-80dd-disability-dependent-tax-deduction-guide.html": {
        "title": "Section 80DD Disability Dependent Deduction: ₹75k &amp; ₹1.25L",
        "desc": "Guide to Section 80DD disability dependent tax deductions in India: flat ₹75,000 and ₹1,25,000 limits, Form 10-IA medical certificate, and Old Regime rules.",
    },
    "section-80ddb-medical-treatment-tax-deduction-guide.html": {
        "title": "Section 80DDB Medical Treatment Deduction: ₹40k &amp; ₹1 Lakh",
        "desc": "Guide to Section 80DDB medical treatment deductions in India: ₹40,000 and ₹1,00,000 senior limits for specified diseases, Rule 11DD, and insurance offset.",
    },
    "section-80e-education-loan-tax-deduction-guide.html": {
        "title": "Section 80E Education Loan Tax Deduction: 8-Year Interest Rule",
        "desc": "Guide to Section 80E education loan tax deduction in India: claim 100% of interest paid with no upper rupee cap for up to 8 years under Old Tax Regime.",
    },
    "section-80g-donations-tax-deduction-guide.html": {
        "title": "Section 80G Donations Tax Deduction India: 50% vs 100% Rules",
        "desc": "Guide to Section 80G donations tax deduction in India: compare the 4 deduction slabs (100% vs 50%, with/without 10% limit), Form 10BE, and ₹2,000 cash cap.",
    },
}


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


def run_phase12():
    for fn, meta in PHASE12_META.items():
        with open(fn, "r", encoding="utf-8", errors="ignore") as f:
            html = f.read()

        html = update_meta(html, meta["title"], meta["desc"])

        html = html.replace(
            '<span style="font-size:1.5rem; flex-shrink:0;">⚠️</span>',
            '<span style="font-size:0.78rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; background:#FEF3C7; color:#92400E; padding:3px 8px; border-radius:4px; flex-shrink:0;">Note</span>',
        )
        html = html.replace("✕", "&times;")

        if fn == "rule-of-72-114-144.html":
            old_auth = re.search(
                r'<div class="author-bio-header"[^>]*>.*?</p>\s*(?=<nav)',
                html,
                re.DOTALL,
            )
            if old_auth:
                new_auth = """<div class="author-bio-card">
  <div class="author-bio-header">
    <div class="author-avatar" style="width:52px; height:52px; border-radius:50%; background:linear-gradient(135deg, #006B47, #009B72); color:#ffffff; font-size:1.35rem; font-weight:800; display:flex; align-items:center; justify-content:center; flex-shrink:0;">T</div>
    <div>
      <h3 class="author-name">Tejas Waghmare</h3>
      <p class="author-title">Founder &amp; Creator, Calculatorship</p>
    </div>
  </div>
  <p class="author-desc">Tejas Waghmare is an independent student and web developer based in Pune who builds fast, browser-based financial calculators and clear math explainers for Indian readers. He is not a SEBI-registered adviser or Chartered Accountant. <a href="/author" style="color:var(--emerald-dark); font-weight:600; text-decoration:underline;">Read author bio &rarr;</a></p>
  <p class="author-disclaimer"><em>General educational information only. Not SEBI-registered investment or tax advice.</em></p>
</div>
"""
                html = html[:old_auth.start()] + new_auth + html[old_auth.end():]

        if fn == "scss-vs-fixed-deposit.html":
            html = html.replace(
                "SCSS is the cornerstone of conservative retirement planning.",
                "SCSS is a primary anchor for conservative Indian retirement income.",
            )

        if fn == "section-80dd-disability-dependent-tax-deduction-guide.html":
            html = html.replace(
                "A legally compliant medical certificate is the cornerstone of any Section 80DD deduction claim:",
                "A valid medical certificate from a prescribed government authority is mandatory for every Section 80DD claim:",
            )

        with open(fn, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print(f"Upgraded {fn}")


if __name__ == "__main__":
    run_phase12()
