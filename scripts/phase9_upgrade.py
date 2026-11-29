"""
Phase 9 Deep SEO, AEO/GEO, Humanizer & Visual Brand Upgrade (Pages 81–90):
 81. index-funds-vs-active-funds.html
 82. index-funds-vs-nifty50-etf-india.html
 83. inflation-impact-on-savings-india.html
 84. itr-u-updated-return-section-139-8a-guide.html
 85. joint-home-loan-tax-benefits-india-guide.html
 86. kisan-vikas-patra-kvp-guide.html
 87. leave-encashment-tax-exemption-guide.html
 88. life-insurance-tax-deduction-india-guide.html
 89. mahila-samman-savings-certificate-mssc-guide.html
 90. muhurat-trading-2026-diwali-guide-india.html
"""

import re

PHASE9_META = {
    "index-funds-vs-active-funds.html": {
        "title": "Index Funds vs Active Mutual Funds India: SPIVA &amp; TER Math",
        "desc": "Compare Index Funds vs Active Mutual Funds in India using SPIVA India Scorecard data, Total Expense Ratio (TER) drag, tracking error, and 20-year math.",
    },
    "index-funds-vs-nifty50-etf-india.html": {
        "title": "Index Funds vs Nifty 50 ETFs India: Costs &amp; Liquidity Guide",
        "desc": "Compare Index Funds vs Nifty 50 ETFs in India: tracking error, NAV vs market price spreads, expense ratios, demat DP charges, and SIP convenience rules.",
    },
    "inflation-impact-on-savings-india.html": {
        "title": "How Inflation Impacts Your Savings in India: Rupee Tables",
        "desc": "See how 6% inflation cuts rupee purchasing power in half every 12 years in India, with 30-year ₹1 Crore erosion tables, CPI math, and real return rules.",
    },
    "itr-u-updated-return-section-139-8a-guide.html": {
        "title": "ITR-U Updated Return India: Section 139(8A) Tax &amp; Rules",
        "desc": "Guide to filing an Updated Return (ITR-U) under Section 139(8A) in India: 24-month window, 25% and 50% additional tax calculation, and eligibility rules.",
    },
    "joint-home-loan-tax-benefits-india-guide.html": {
        "title": "Joint Home Loan Tax Benefits India: Section 24(b) &amp; 80C",
        "desc": "Learn how joint home loan tax benefits work in India: how co-owners claim up to ₹2 Lakh interest under Section 24(b) and ₹1.5 Lakh principal each cleanly.",
    },
    "kisan-vikas-patra-kvp-guide.html": {
        "title": "Kisan Vikas Patra (KVP) India: 7.5% Rate &amp; 115-Month Rule",
        "desc": "Kisan Vikas Patra (KVP) Post Office guide for India: 7.5% compounded annual rate, 115-month doubling period, 2.5-year lock-in, and interest taxability.",
    },
    "leave-encashment-tax-exemption-guide.html": {
        "title": "Leave Encashment Tax Exemption India: Section 10(10AA) Cap",
        "desc": "Guide to leave encashment tax exemption under Section 10(10AA) in India: ₹25 Lakh private-sector lifetime cap, 4-part formula, and Old vs New Regime rules.",
    },
    "life-insurance-tax-deduction-india-guide.html": {
        "title": "Life Insurance Tax Deduction India: Section 80C &amp; 10(10D)",
        "desc": "Understand life insurance tax deductions in India: Section 80C premium limits, Section 10(10D) maturity rules, ₹5 Lakh non-ULIP cap, and ₹2.5 Lakh ULIP rule.",
    },
    "mahila-samman-savings-certificate-mssc-guide.html": {
        "title": "Mahila Samman Savings Certificate (MSSC): 7.5% Rate &amp; Rules",
        "desc": "Mahila Samman Savings Certificate (MSSC) guide for India: 7.5% quarterly compounded interest, 2-year maturity, ₹2 Lakh deposit cap, and partial withdrawal.",
    },
    "muhurat-trading-2026-diwali-guide-india.html": {
        "title": "Diwali Muhurat Trading 2026 India: NSE/BSE Timings &amp; Rules",
        "desc": "Diwali Muhurat Trading 2026 schedule and rules on NSE and BSE in India: pre-open session, 1-hour trading window, settlement timelines, and tax reminders.",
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


def run_phase9():
    for fn, meta in PHASE9_META.items():
        with open(fn, "r", encoding="utf-8", errors="ignore") as f:
            html = f.read()

        html = update_meta(html, meta["title"], meta["desc"])

        html = html.replace(
            '<span style="font-size:1.5rem; flex-shrink:0;">⚠️</span>',
            '<span style="font-size:0.78rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; background:#FEF3C7; color:#92400E; padding:3px 8px; border-radius:4px; flex-shrink:0;">Note</span>',
        )
        html = re.sub(r'<span class="author-verified-badge"[^>]*>✓</span>', "", html)
        html = html.replace("✕", "&times;")

        # Normalize curly smart quotes in body prose on leave-encashment guide (preserve JSON-LD cleanly)
        if fn == "leave-encashment-tax-exemption-guide.html":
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
    run_phase9()
