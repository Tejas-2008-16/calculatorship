"""
Phase 6 Deep SEO, AEO/GEO, Humanizer & Visual Brand Upgrade (Pages 51–60):
 51. direct-vs-regular-mutual-funds.html
 52. dividend-income-tax-india-guide.html
 53. elss-tax-saving.html
 54. emergency-fund-guide-india.html
 55. epf-withdrawal-rules-25-percent-minimum-balance.html
 56. fd-laddering-strategy.html
 57. fd-vs-debt-mutual-funds.html
 58. fire-movement-india.html
 59. form-16-tds-on-salary-guide-india.html
 60. form-26as-vs-ais-vs-tis-guide.html
"""

import re

PHASE6_META = {
    "direct-vs-regular-mutual-funds.html": {
        "title": "Direct vs Regular Mutual Funds India: Expense Ratio Math",
        "desc": "Compare Direct vs Regular mutual funds in India: see how 0.5% to 1.5% distributor commissions reduce wealth over 10, 20, and 30 years with rupee tables.",
    },
    "dividend-income-tax-india-guide.html": {
        "title": "Dividend Income Tax India: Slab Rates, 10% TDS &amp; Form 15G",
        "desc": "Learn how dividend income from Indian stocks and mutual funds is taxed at slab rates, 10% TDS above ₹5,000, Form 15G/15H filing, and ITR reporting rules.",
    },
    "elss-tax-saving.html": {
        "title": "ELSS Tax Saving Mutual Funds India: 3-Year Lock-In &amp; 80C",
        "desc": "Compare ELSS tax-saving mutual funds vs PPF, NSC, and 5-year FDs in India. Understand the 3-year lock-in rule, Section 80C Old Regime limits, and LTCG tax.",
    },
    "emergency-fund-guide-india.html": {
        "title": "Emergency Fund Guide India: How Much to Keep &amp; Where to Park",
        "desc": "Step-by-step emergency fund guide for India: size your 6-to-12-month expense buffer and compare savings accounts, sweep FDs, and liquid funds cleanly.",
    },
    "epf-withdrawal-rules-25-percent-minimum-balance.html": {
        "title": "EPF Withdrawal Rules India: 25% Reserve &amp; Advance Categories",
        "desc": "EPF withdrawal rules in India explained: the 25% minimum balance rule, consolidated advance categories, unemployment claims, and ₹5 Lakh auto-settlement.",
    },
    "fd-laddering-strategy.html": {
        "title": "FD Laddering Strategy India: 5-Year Schedule &amp; Rate Math",
        "desc": "Learn the Fixed Deposit (FD) laddering strategy in India with a worked ₹10 Lakh 5-year schedule to balance higher yields, liquidity, and low penalties.",
    },
    "fd-vs-debt-mutual-funds.html": {
        "title": "FD vs Debt Mutual Funds India: Post-Tax Yield &amp; Safety Math",
        "desc": "Compare Fixed Deposits vs Debt Mutual Funds in India after post-2023 tax changes: slab taxation, DICGC ₹5 Lakh cover, TDS rules, and liquidity compared.",
    },
    "fire-movement-india.html": {
        "title": "FIRE Movement India: Safe Withdrawal Rates &amp; 30x Corpus Math",
        "desc": "Calculate your FIRE movement target in India: compare Lean, Fat, Barista, and Coast FIRE corpus numbers using 30x–35x rules and inflation-adjusted SWR.",
    },
    "form-16-tds-on-salary-guide-india.html": {
        "title": "Form 16 &amp; Section 192 TDS on Salary: Part A vs Part B Guide",
        "desc": "Understand Form 16 and Section 192 TDS on salary in India: Part A vs Part B line items, employer TDS calculation, and handling job switches in your ITR.",
    },
    "form-26as-vs-ais-vs-tis-guide.html": {
        "title": "Form 26AS vs AIS vs TIS India: How to Reconcile Before ITR",
        "desc": "Compare Form 26AS vs AIS vs TIS in India: why figures mismatch across salary, interest, and stock sales, how to submit AIS feedback, and avoid notices.",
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


def run_phase6():
    for fn, meta in PHASE6_META.items():
        with open(fn, "r", encoding="utf-8", errors="ignore") as f:
            html = f.read()

        html = update_meta(html, meta["title"], meta["desc"])
        html = harmonize_colors(html)

        html = html.replace(
            '<span style="font-size:1.5rem; flex-shrink:0;">⚠️</span>',
            '<span style="font-size:0.78rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; background:#FEF3C7; color:#92400E; padding:3px 8px; border-radius:4px; flex-shrink:0;">Note</span>',
        )

        if fn == "emergency-fund-guide-india.html":
            html = re.sub(r'<span class="author-verified-badge"[^>]*>✓</span>', "", html)
            html = html.replace("✕", "&times;")

        with open(fn, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print(f"Upgraded {fn}")


if __name__ == "__main__":
    run_phase6()
