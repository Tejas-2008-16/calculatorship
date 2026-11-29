"""
Phase 10 Deep SEO, AEO/GEO, Humanizer & Visual Brand Upgrade (Pages 91–100):
 91. mutual-fund-categories-guide.html
 92. mutual-fund-categories-india.html
 93. mutual-fund-nomination-guide-india.html
 94. mutual-fund-taxation-india-complete-guide.html
 95. national-savings-certificate-nsc-guide.html
 96. nps-vatsalya-scheme-complete-guide.html
 97. nps-vs-mutual-funds.html
 98. nri-investment-rules-india.html
 99. old-vs-new-tax-regime.html
100. pmjjby-pmsby-jan-suraksha-scheme-guide.html
"""

import re

PHASE10_META = {
    "mutual-fund-categories-guide.html": {
        "title": "SEBI 36 Mutual Fund Categories India: Equity, Debt &amp; Hybrid",
        "desc": "Understand all 36 SEBI mutual fund categories in India across equity, debt, hybrid, and solution schemes, with market-cap rules and risk profiles.",
    },
    "mutual-fund-categories-india.html": {
        "title": "Mutual Fund Categories &amp; Portfolio Construction Guide India",
        "desc": "Build a clean mutual fund portfolio across Indian mutual fund categories using a core-satellite framework, goal-horizon matrix, and rebalancing rules.",
    },
    "mutual-fund-nomination-guide-india.html": {
        "title": "Mutual Fund Nomination vs Legal Heir India: SEBI Rules Guide",
        "desc": "Understand mutual fund nomination vs legal heir rights in India: why a nominee is only a trustee, SEBI up-to-10-nominees rules, and smooth transmission.",
    },
    "mutual-fund-taxation-india-complete-guide.html": {
        "title": "Mutual Fund Taxation India FY 2026-27: LTCG, STCG &amp; Debt Rules",
        "desc": "Complete mutual fund taxation guide in India for FY 2026-27: 12.5% equity LTCG above ₹1.25 Lakh, 20% STCG, post-2023 debt slab tax, and FIFO math.",
    },
    "national-savings-certificate-nsc-guide.html": {
        "title": "National Savings Certificate (NSC) India: 7.7% Rate &amp; 80C",
        "desc": "National Savings Certificate (NSC VIII Issue) guide for India: 7.7% annual compounding over 5 years, deemed Section 80C reinvestment, and final-year tax.",
    },
    "nps-vatsalya-scheme-complete-guide.html": {
        "title": "NPS Vatsalya Scheme India: Eligibility, ₹1,000 Rule &amp; Exit",
        "desc": "NPS Vatsalya scheme guide for minors in India: PFRDA eligibility rules, ₹1,000 minimum annual deposit, 25% partial withdrawal rules, and conversion at 18.",
    },
    "nps-vs-mutual-funds.html": {
        "title": "NPS vs Mutual Funds India: Tax Breaks, Lock-In &amp; Returns",
        "desc": "Compare NPS vs Mutual Funds in India across equity caps, Section 80CCD(2) tax benefits, age-60 lock-in, 40% annuity rules, and 25-year post-tax wealth.",
    },
    "nri-investment-rules-india.html": {
        "title": "NRI Investment Rules India 2026: NRE, NRO, FEMA &amp; TDS Guide",
        "desc": "Complete guide to NRI investment rules in India under FEMA: NRE vs NRO accounts, mutual fund FATCA/CRS KYC, TDS rates, PIS rules, and repatriation.",
    },
    "old-vs-new-tax-regime.html": {
        "title": "Old vs New Tax Regime India FY 2026-27: Break-Even Tables",
        "desc": "Compare Old vs New Tax Regime in India for FY 2026-27 (AY 2027-28): slab rates, ₹75,000 Standard Deduction, Section 87A rebate, and exact break-even math.",
    },
    "pmjjby-pmsby-jan-suraksha-scheme-guide.html": {
        "title": "PMJJBY &amp; PMSBY Jan Suraksha Schemes: ₹436 &amp; ₹20 Cover Guide",
        "desc": "Guide to PMJJBY (₹436/year life cover) and PMSBY (₹20/year accidental cover) Jan Suraksha schemes in India: eligibility, auto-debit dates, and claims.",
    },
}

NOMINATION_TABLE_HTML = """
<div style="overflow-x:auto; margin:1.25rem 0 1.75rem;">
  <table>
    <thead>
      <tr>
        <th>Role</th>
        <th>Legal Ownership After Death</th>
        <th>Primary Role in Transmission</th>
        <th>Recommended Usage</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Nominee</strong></td>
        <td>Custodian / Trustee only (not final owner)</td>
        <td>Allows the AMC/RTA to release units quickly without court probate</td>
        <td>Mandatory operational step on every folio (up to 10 nominees allowed)</td>
      </tr>
      <tr>
        <td><strong>Legal Heir (Will / Succession)</strong></td>
        <td>Final beneficial legal owner</td>
        <td>Receives ultimate ownership per registered Will or personal succession law</td>
        <td>Document clearly in a signed Will alongside matching nomination</td>
      </tr>
      <tr>
        <td><strong>Joint Holder (Either or Survivor)</strong></td>
        <td>Surviving holder receives direct unit control</td>
        <td>Overrides nomination until all joint holders pass away</td>
        <td>Useful for spouses managing a shared long-term family portfolio</td>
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


def run_phase10():
    for fn, meta in PHASE10_META.items():
        with open(fn, "r", encoding="utf-8", errors="ignore") as f:
            html = f.read()

        html = update_meta(html, meta["title"], meta["desc"])
        html = harmonize_colors(html)

        html = html.replace(
            '<span style="font-size:1.5rem; flex-shrink:0;">⚠️</span>',
            '<span style="font-size:0.78rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; background:#FEF3C7; color:#92400E; padding:3px 8px; border-radius:4px; flex-shrink:0;">Note</span>',
        )
        html = html.replace("💡 <em>Direct equity note:</em>", "<strong>Direct equity note:</strong>")
        html = html.replace("✓ Yes:", "Yes:")
        html = html.replace("✕", "&times;")

        if fn == "mutual-fund-nomination-guide-india.html" and "<table" not in html.lower():
            html = html.replace(
                '<h2 id="what-nominee-actually-means">Legal Status of Nominees in Indian Law</h2>',
                '<h2 id="what-nominee-actually-means">Legal Status of Nominees in Indian Law</h2>\n' + NOMINATION_TABLE_HTML,
                1,
            )

        with open(fn, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print(f"Upgraded {fn}")


if __name__ == "__main__":
    run_phase10()
