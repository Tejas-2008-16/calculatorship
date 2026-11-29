"""
Phase 5 Deep SEO, AEO/GEO, Humanizer & Visual Brand Upgrade (Pages 41–50):
 41. arbitrage-funds-india-complete-guide.html
 42. atal-pension-yojana-apy-guide.html
 43. best-date-for-sip-in-india.html
 44. cagr-vs-xirr-vs-absolute-return-guide-india.html
 45. capital-gains-tax-india.html
 46. child-education-planning.html
 47. credit-score-guide-india.html
 48. crypto-vda-tax-india.html
 49. ctc-vs-in-hand-salary-explained.html
 50. debt-free-strategy-india.html
"""

import re

PHASE5_META = {
    "arbitrage-funds-india-complete-guide.html": {
        "title": "Arbitrage Funds India: Cash-Futures Math &amp; Equity Tax Rules",
        "desc": "Learn how arbitrage funds work in India for FY 2026-27: cash-futures spread math, 65% equity rule, 20% STCG vs 12.5% LTCG, and arbitrage vs liquid funds.",
    },
    "atal-pension-yojana-apy-guide.html": {
        "title": "Atal Pension Yojana (APY) India: Charts, Rules &amp; ₹5,000 Slab",
        "desc": "Atal Pension Yojana (APY) guide for India: eligibility rules, age-wise monthly contribution chart, ₹1,000 to ₹5,000 fixed pension slabs, and exit norms.",
    },
    "best-date-for-sip-in-india.html": {
        "title": "Best Date for SIP in India: Does Your SIP Date Matter?",
        "desc": "Find the best date for SIP in India using Nifty 50 historical data. Compare 1st, 5th, 15th, and 25th debit dates and why salary-day discipline beats timing.",
    },
    "cagr-vs-xirr-vs-absolute-return-guide-india.html": {
        "title": "CAGR vs XIRR vs Absolute Return India: Formulas &amp; Examples",
        "desc": "Compare CAGR vs XIRR vs Absolute Return for Indian stocks and mutual funds. See why CAGR breaks on monthly SIPs, how XIRR works, and Excel formula steps.",
    },
    "capital-gains-tax-india.html": {
        "title": "Capital Gains Tax India FY 2026-27: Equity, Debt &amp; Gold Rules",
        "desc": "Complete capital gains tax guide in India for FY 2026-27: 12.5% equity LTCG above ₹1.25 Lakh, 20% STCG, debt fund slab taxation, and property indexation.",
    },
    "child-education-planning.html": {
        "title": "Child Education Planning India: 10% Inflation &amp; SIP Tables",
        "desc": "Plan your child education fund in India with 10% education inflation tables for engineering, medical, and MBA degrees, asset mix by age, and SIP targets.",
    },
    "credit-score-guide-india.html": {
        "title": "Credit Score India (CIBIL): How to Build &amp; Fix Your Score",
        "desc": "Learn how CIBIL credit score works in India: the 5 scoring factors, under-30% utilization rule, error disputes, and a 12-month plan to move from 580 to 750+.",
    },
    "crypto-vda-tax-india.html": {
        "title": "Crypto &amp; VDA Tax India: Section 115BBH 30% &amp; 1% TDS Rules",
        "desc": "Crypto VDA tax rules in India explained: flat 30% tax under Section 115BBH with zero loss set-off, 1% TDS under Section 194S, and Schedule VDA ITR filing.",
    },
    "ctc-vs-in-hand-salary-explained.html": {
        "title": "CTC vs In-Hand Salary India: Decode Your Offer Letter Math",
        "desc": "Understand CTC vs in-hand salary in India and why a ₹12 LPA package is not ₹1 Lakh per month. Full breakdown of Basic, HRA, EPF, gratuity, and TDS rules.",
    },
    "debt-free-strategy-india.html": {
        "title": "Debt-Free Strategy India: Avalanche vs Snowball Math",
        "desc": "Practical debt-free strategy for India: compare Debt Avalanche vs Debt Snowball with rupee examples, escape 42% credit card traps, and build a 1-month buffer.",
    },
}

CRYPTO_TABLE_HTML = """
<div style="overflow-x:auto; margin:1.25rem 0 1.75rem;">
  <table>
    <thead>
      <tr>
        <th>Tax Provision</th>
        <th>Applicable Rule in India (FY 2026-27)</th>
        <th>Practical Impact on Crypto / VDA Holders</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Section 115BBH Tax Rate</strong></td>
        <td>Flat 30% + 4% Health &amp; Education Cess (31.2% effective)</td>
        <td>Applies regardless of your income tax slab or Section 87A rebate eligibility</td>
      </tr>
      <tr>
        <td><strong>Allowed Deductions</strong></td>
        <td>Cost of acquisition only</td>
        <td>Exchange fees, gas fees, internet, or hardware costs cannot be deducted</td>
      </tr>
      <tr>
        <td><strong>Loss Set-Off &amp; Carry Forward</strong></td>
        <td>Strictly Prohibited</td>
        <td>Loss on one coin cannot offset gain on another coin in the same financial year</td>
      </tr>
      <tr>
        <td><strong>Section 194S TDS</strong></td>
        <td>1% TDS on transfer value above ₹10,000 / ₹50,000 threshold</td>
        <td>Deducted automatically by FIU-registered exchanges and reflected in AIS/Form 26AS</td>
      </tr>
      <tr>
        <td><strong>ITR Disclosure Form</strong></td>
        <td>Schedule VDA in ITR-2 or ITR-3</td>
        <td>Every buy date, sell date, cost, and sale value must be reported line by line</td>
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


def run_phase5():
    for fn, meta in PHASE5_META.items():
        with open(fn, "r", encoding="utf-8", errors="ignore") as f:
            html = f.read()

        html = update_meta(html, meta["title"], meta["desc"])
        html = harmonize_colors(html)

        # Clean warning & UI emojis cleanly
        html = html.replace(
            '<span style="font-size:1.5rem; flex-shrink:0;">⚠️</span>',
            '<span style="font-size:0.78rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; background:#FEF3C7; color:#92400E; padding:3px 8px; border-radius:4px; flex-shrink:0;">Note</span>',
        )

        if fn == "arbitrage-funds-india-complete-guide.html":
            html = html.replace(
                "Maintaining this 65% threshold forms the cornerstone of the entire product.",
                "Holding at least 65% in domestic equity and hedged futures is what qualifies the fund for equity taxation.",
            )

        if fn == "best-date-for-sip-in-india.html":
            html = html.replace("🧮 Try It Yourself", "Try It Yourself")
            html = re.sub(r'<span class="author-verified-badge"[^>]*>✓</span>', "", html)
            html = html.replace("✕", "&times;")

        if fn == "crypto-vda-tax-india.html" and "<table" not in html.lower():
            html = html.replace(
                "<h2>Statutory Rules Under Section 115BBH (FY 2026-27)</h2>",
                "<h2>Statutory Rules Under Section 115BBH (FY 2026-27)</h2>\n" + CRYPTO_TABLE_HTML,
                1,
            )

        with open(fn, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print(f"Upgraded {fn}")


if __name__ == "__main__":
    run_phase5()
