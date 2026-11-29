"""
Phase 11 Deep SEO, AEO/GEO, Humanizer & Visual Brand Upgrade (Pages 101–110):
101. portfolio-rebalancing-guide-india.html
102. post-office-monthly-income-scheme-pomis-guide.html
103. post-office-time-deposit-potd-guide.html
104. ppf-rules-benefits-wealth-guide.html
105. ppf-vs-elss-vs-nps-india-2026.html
106. rbi-floating-rate-savings-bonds-guide.html
107. rbi-retail-direct-scheme-guide.html
108. reits-and-invits-in-india-guide.html
109. repo-rate-hike-home-loan-emi-impact-india.html
110. retirement-planning-india.html
"""

import re

PHASE11_META = {
    "portfolio-rebalancing-guide-india.html": {
        "title": "Portfolio Rebalancing India: 5/25 Rule &amp; Tax-Smart Methods",
        "desc": "Learn portfolio rebalancing in India using the 5/25 threshold rule, annual vs drift checks, and tax-efficient SIP redirection to protect your asset mix.",
    },
    "post-office-monthly-income-scheme-pomis-guide.html": {
        "title": "Post Office Monthly Income Scheme (POMIS): 7.4% Rate &amp; Cap",
        "desc": "Post Office Monthly Income Scheme (POMIS) guide for India: 7.4% annual rate paid monthly, ₹9 Lakh single and ₹15 Lakh joint limits, and 5-year rules.",
    },
    "post-office-time-deposit-potd-guide.html": {
        "title": "Post Office Time Deposit (POTD): 6.9%–7.5% Rates &amp; 80C Tax",
        "desc": "Post Office Time Deposit (POTD) guide for India: 6.9% to 7.5% interest rates across 1, 2, 3, and 5-year tenures, quarterly compounding, and 80C tax benefit.",
    },
    "ppf-rules-benefits-wealth-guide.html": {
        "title": "PPF Rules &amp; Benefits India: 7.1% Interest &amp; 5th-Day Rule",
        "desc": "Complete PPF rules and benefits guide in India: 7.1% tax-free compounding, the 5th-of-the-month deposit rule, 15-to-30-year tables, and Form H extensions.",
    },
    "ppf-vs-elss-vs-nps-india-2026.html": {
        "title": "PPF vs ELSS vs NPS India: Lock-In, Returns &amp; Tax Compared",
        "desc": "Compare PPF vs ELSS vs NPS in India across lock-in periods, historical return ranges, EEE vs EET tax rules, and Old vs New Tax Regime suitability.",
    },
    "rbi-floating-rate-savings-bonds-guide.html": {
        "title": "RBI Floating Rate Savings Bonds (FRSB): 8.05% Rate &amp; Rules",
        "desc": "Guide to RBI Floating Rate Savings Bonds (FRSB) 2020 (Taxable): semi-annual reset at NSC rate plus 35 bps (8.05%), 7-year lock-in, and senior exit rules.",
    },
    "rbi-retail-direct-scheme-guide.html": {
        "title": "RBI Retail Direct Scheme India: Buy G-Secs &amp; T-Bills Direct",
        "desc": "Guide to the RBI Retail Direct Scheme: how Indian retail investors open a free gilt account to buy Government of India G-Secs, T-Bills, and SDLs directly.",
    },
    "reits-and-invits-in-india-guide.html": {
        "title": "REITs and InvITs in India: Yield, Lot Size &amp; Distribution Tax",
        "desc": "REITs and InvITs in India explained for FY 2026-27: SEBI trading lot rules, 3-tier distribution taxation, ₹1 Lakh yield breakdown, and risks vs real estate.",
    },
    "repo-rate-hike-home-loan-emi-impact-india.html": {
        "title": "RBI Repo Rate Hike Impact on Home Loan EMI &amp; Tenure India",
        "desc": "Calculate how an RBI repo rate hike changes your home loan EMI and total interest under EBLR rules, with ₹30L, ₹50L, and ₹1 Crore worked rupee tables.",
    },
    "retirement-planning-india.html": {
        "title": "Retirement Planning India: 30x Corpus &amp; Inflation Math",
        "desc": "Build a practical retirement plan in India using the 30x annual expense rule, 6% general and 12% medical inflation math, EPF, NPS, and equity SIP models.",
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


def run_phase11():
    for fn, meta in PHASE11_META.items():
        with open(fn, "r", encoding="utf-8", errors="ignore") as f:
            html = f.read()

        html = update_meta(html, meta["title"], meta["desc"])
        html = harmonize_colors(html)

        html = html.replace(
            '<span style="font-size:1.5rem; flex-shrink:0;">⚠️</span>',
            '<span style="font-size:0.78rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; background:#FEF3C7; color:#92400E; padding:3px 8px; border-radius:4px; flex-shrink:0;">Note</span>',
        )
        html = re.sub(r'<span class="author-verified-badge"[^>]*>✓</span>', "", html)
        html = html.replace("✕", "&times;")

        if fn == "rbi-floating-rate-savings-bonds-guide.html":
            html = html.replace('<div class="takeaways-icon">⚡</div>', '<div class="takeaways-icon" style="font-size:0.75rem; font-weight:800; text-transform:uppercase; letter-spacing:0.05em;">KEY</div>')
            html = html.replace("<h3>✅ Who CAN Invest</h3>", "<h3>Who Can Invest</h3>")
            html = html.replace("<h3>❌ Who CANNOT Invest</h3>", "<h3>Who Cannot Invest</h3>")
            body_idx = html.lower().find("<body")
            if body_idx != -1:
                head_part = html[:body_idx]
                body_part = html[body_idx:]
                body_part = (
                    body_part.replace("\u2018", "'")
                    .replace("\u2019", "'")
                    .replace("\u201c", '"')
                    .replace("\u201d", '"')
                )
                html = head_part + body_part

        with open(fn, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print(f"Upgraded {fn}")


if __name__ == "__main__":
    run_phase11()
