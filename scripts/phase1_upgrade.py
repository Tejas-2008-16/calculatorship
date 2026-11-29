"""
Phase 1 Deep SEO, AEO/GEO, Humanizer & Visual Brand Upgrade (Pages 1–10):
  1. index.html
  2. 8th-pay-commission-salary-calculator-fitment-factor.html
  3. budget-planner.html
  4. cagr-calculator.html
  5. compound-interest-calculator.html
  6. emi-calculator.html
  7. epf-calculator.html
  8. fd-calculator.html
  9. goal.html
 10. gratuity-calculator.html
"""

import json
import re

PHASE1_META = {
    "index.html": {
        "title": "SIP Calculator India: Mutual Fund Returns & Growth Table",
        "desc": "Free SIP calculator India to estimate monthly mutual fund returns, total investment, and wealth gain with worked rupee formulas, annual tables, and LTCG rules.",
    },
    "8th-pay-commission-salary-calculator-fitment-factor.html": {
        "title": "8th Pay Commission Salary Calculator & Fitment Factor (2026)",
        "desc": "Use our 8th Pay Commission salary calculator to test fitment factor scenarios (1.92 to 2.86), revised basic pay, HRA tiers, DA reset, and pay matrix tables.",
    },
    "budget-planner.html": {
        "title": "50-30-20 Budget Planner India: Monthly Salary Split Tool",
        "desc": "Use our free 50/30/20 budget planner India to split monthly take-home salary into essential needs, lifestyle wants, and SIP savings with worked rupee examples.",
    },
    "cagr-calculator.html": {
        "title": "CAGR Calculator India: Compound Annual Growth Rate Tool",
        "desc": "Free CAGR calculator India to compute Compound Annual Growth Rate and reverse future value for stocks and mutual funds with clear formulas and rupee examples.",
    },
    "compound-interest-calculator.html": {
        "title": "Compound Interest Calculator India: Formula & Rupee Tables",
        "desc": "Free compound interest calculator India with annual, quarterly, and monthly compounding modes, exact formulas, Rule of 72 checks, and worked INR tables.",
    },
    "emi-calculator.html": {
        "title": "Loan EMI Calculator India: Home, Car & Prepayment Math",
        "desc": "Free loan EMI calculator India for home, car, and personal loans. Check monthly EMI, full amortization schedules, and part-prepayment interest savings in INR.",
    },
    "epf-calculator.html": {
        "title": "EPF Calculator India (8.25%): PF Corpus & EPS Split Tool",
        "desc": "Free EPF calculator India at 8.25% interest. Compute Employee Provident Fund maturity corpus, monthly EPS pension split, and Section 10(12) tax limits.",
    },
    "fd-calculator.html": {
        "title": "FD Calculator India: Bank Fixed Deposit Interest & Maturity",
        "desc": "Free FD calculator India to compute Fixed Deposit maturity value and quarterly-compounded interest for general and senior citizens, with TDS rules and tables.",
    },
    "goal.html": {
        "title": "Goal Planner Calculator India: Monthly SIP for Target Corpus",
        "desc": "Free goal planner calculator India to find the exact monthly SIP needed for retirement, child education, or a home, with inflation-adjusted rupee formulas.",
    },
    "gratuity-calculator.html": {
        "title": "Gratuity Calculator India: 15/26 Formula & Tax Exemption",
        "desc": "Free gratuity calculator India using the Payment of Gratuity Act 15/26 formula, 5-year service rounding rules, and Section 10(10) Rs 20 Lakh tax exemption.",
    },
}

SCHEMAS_TO_INJECT = {
    "cagr-calculator.html": {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebApplication",
                "name": "CAGR Calculator India — Calculatorship",
                "url": "https://www.calculatorship.in/cagr-calculator",
                "applicationCategory": "FinanceApplication",
                "operatingSystem": "Web Browser",
                "description": PHASE1_META["cagr-calculator.html"]["desc"],
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
                "publisher": {"@type": "Organization", "name": "Calculatorship", "url": "https://www.calculatorship.in/"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.calculatorship.in/"},
                    {"@type": "ListItem", "position": 2, "name": "Calculators", "item": "https://www.calculatorship.in/calculators"},
                    {"@type": "ListItem", "position": 3, "name": "CAGR Calculator India", "item": "https://www.calculatorship.in/cagr-calculator"},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "What is the formula for CAGR in India?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "CAGR equals (Ending Value / Beginning Value)^(1 / Number of Years) minus 1. Multiply by 100 to express the smoothed annual growth rate as a percentage.",
                        },
                    },
                    {
                        "@type": "Question",
                        "name": "Should I use CAGR or XIRR for mutual fund SIPs?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Use CAGR for one-time lumpsum investments with a single entry and exit date. Use XIRR for monthly SIPs or staggered cash flows because each installment compounds for a different duration.",
                        },
                    },
                ],
            },
        ],
    },
    "compound-interest-calculator.html": {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebApplication",
                "name": "Compound Interest Calculator India — Calculatorship",
                "url": "https://www.calculatorship.in/compound-interest-calculator",
                "applicationCategory": "FinanceApplication",
                "operatingSystem": "Web Browser",
                "description": PHASE1_META["compound-interest-calculator.html"]["desc"],
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
                "publisher": {"@type": "Organization", "name": "Calculatorship", "url": "https://www.calculatorship.in/"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.calculatorship.in/"},
                    {"@type": "ListItem", "position": 2, "name": "Calculators", "item": "https://www.calculatorship.in/calculators"},
                    {"@type": "ListItem", "position": 3, "name": "Compound Interest Calculator India", "item": "https://www.calculatorship.in/compound-interest-calculator"},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "What is the compound interest formula?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Compound amount A = P * (1 + r/n)^(n*t), where P is principal, r is the annual interest rate in decimals, n is compounding frequency per year (4 for Indian bank FDs), and t is years.",
                        },
                    },
                    {
                        "@type": "Question",
                        "name": "How frequently do Indian banks compound fixed deposits?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Indian scheduled commercial banks compound cumulative Fixed Deposits quarterly (4 times a year), making the effective annual yield slightly higher than the nominal quoted rate.",
                        },
                    },
                ],
            },
        ],
    },
    "epf-calculator.html": {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebApplication",
                "name": "EPF Calculator India — Calculatorship",
                "url": "https://www.calculatorship.in/epf-calculator",
                "applicationCategory": "FinanceApplication",
                "operatingSystem": "Web Browser",
                "description": PHASE1_META["epf-calculator.html"]["desc"],
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
                "publisher": {"@type": "Organization", "name": "Calculatorship", "url": "https://www.calculatorship.in/"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.calculatorship.in/"},
                    {"@type": "ListItem", "position": 2, "name": "Calculators", "item": "https://www.calculatorship.in/calculators"},
                    {"@type": "ListItem", "position": 3, "name": "EPF Calculator India", "item": "https://www.calculatorship.in/epf-calculator"},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "What is the current EPF interest rate in India?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "The Employees' Provident Fund Organisation (EPFO) has declared an 8.25% annual interest rate for eligible subscriber balances, calculated monthly and credited at financial year end.",
                        },
                    },
                    {
                        "@type": "Question",
                        "name": "How is employer 12% EPF contribution split between EPF and EPS?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "8.33% of Basic plus DA (capped at a ₹15,000 wage ceiling, i.e., ₹1,250/month) goes to the Employees' Pension Scheme (EPS), and the remainder of the employer's 12% share flows into your EPF account.",
                        },
                    },
                ],
            },
        ],
    },
    "gratuity-calculator.html": {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebApplication",
                "name": "Gratuity Calculator India — Calculatorship",
                "url": "https://www.calculatorship.in/gratuity-calculator",
                "applicationCategory": "FinanceApplication",
                "operatingSystem": "Web Browser",
                "description": PHASE1_META["gratuity-calculator.html"]["desc"],
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
                "publisher": {"@type": "Organization", "name": "Calculatorship", "url": "https://www.calculatorship.in/"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.calculatorship.in/"},
                    {"@type": "ListItem", "position": 2, "name": "Calculators", "item": "https://www.calculatorship.in/calculators"},
                    {"@type": "ListItem", "position": 3, "name": "Gratuity Calculator India", "item": "https://www.calculatorship.in/gratuity-calculator"},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "What is the gratuity calculation formula in India?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "For employees covered under the Payment of Gratuity Act, 1972, gratuity equals (15 × Last Drawn Basic Salary plus DA × Completed Years of Service) divided by 26.",
                        },
                    },
                    {
                        "@type": "Question",
                        "name": "What is the tax-free gratuity limit in India under Section 10(10)?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Private-sector employees covered by the Payment of Gratuity Act get a lifetime income tax exemption of up to ₹20,00,000 (₹20 Lakh) under Section 10(10).",
                        },
                    },
                ],
            },
        ],
    },
}

AUTHOR_BIO_HTML = """
  <div class="author-bio-card">
    <div class="author-bio-header">
      <div class="author-avatar" style="width:52px; height:52px; border-radius:50%; background:linear-gradient(135deg, #006B47, #009B72); color:#ffffff; font-size:1.35rem; font-weight:800; display:flex; align-items:center; justify-content:center; flex-shrink:0;">T</div>
      <div>
        <h3 class="author-name">Tejas Waghmare</h3>
        <p class="author-title">Founder &amp; Creator, Calculatorship</p>
      </div>
    </div>
    <p class="author-desc">Tejas Waghmare is an independent student and web developer in India who builds free personal finance calculators and educational guides. He is not a SEBI-registered investment adviser or Chartered Accountant. Every formula is checked against official Indian statutory notifications.</p>
    <p class="author-disclaimer"><em>General educational information only. Verify current limits with official portals and consult a qualified professional before acting.</em></p>
  </div>
"""

GRATUITY_EXTRA_SECTION = """
  <h2 style="font-size:1.4rem; font-weight:700; color:#0f172a; margin-top:2rem; margin-bottom:1rem;">Covered vs. Non-Covered Employees: Exact Formula Differences</h2>
  <p>Most Indian private companies with <strong>10 or more employees</strong> on any day in the preceding 12 months fall under the <strong>Payment of Gratuity Act, 1972</strong>. If you work at a very small firm not covered by the Act, the denominator changes from 26 working days to 30 calendar days, and partial years are not rounded up.</p>
  <div style="overflow-x:auto; margin:1.25rem 0 2rem;">
    <table>
      <thead>
        <tr>
          <th>Rule Parameter</th>
          <th>Covered Under Gratuity Act (10+ Staff)</th>
          <th>Not Covered Under Gratuity Act</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Statutory Formula</strong></td>
          <td>(15 &times; Last Drawn Basic + DA &times; Years) / 26</td>
          <td>(15 &times; 10-Month Avg Basic + DA &times; Years) / 30</td>
        </tr>
        <tr>
          <td><strong>Salary Base Used</strong></td>
          <td>Last drawn monthly Basic + Dearness Allowance</td>
          <td>Average Basic + DA of the last 10 months</td>
        </tr>
        <tr>
          <td><strong>Tenure Rounding Rule</strong></td>
          <td>More than 6 months rounds up (e.g., 7 yrs 7 mos = 8 yrs)</td>
          <td>Fraction ignored; only completed full years count</td>
        </tr>
        <tr>
          <td><strong>Tax-Free Cap (Private)</strong></td>
          <td>Up to ₹20,00,000 lifetime under Section 10(10)</td>
          <td>Up to ₹20,00,000 lifetime under Section 10(10)</td>
        </tr>
      </tbody>
    </table>
  </div>
  <div style="background:#f8faf9; border:1px solid #e1e7e4; border-left:4px solid #006B47; border-radius:8px; padding:1.25rem 1.5rem; margin-bottom:2rem;">
    <h3 style="font-size:1.1rem; font-weight:700; color:#0f172a; margin-top:0;">Worked Example: Leaving a Job After 6 Years and 8 Months</h3>
    <p style="margin-bottom:0.5rem;">Suppose your final Basic + DA is <strong>₹60,000 per month</strong> at an IT firm covered by the Act, and you resign after <strong>6 years and 8 months</strong>:</p>
    <ul style="margin:0; padding-left:1.25rem;">
      <li>Because 8 months exceeds 6 months, completed service rounds up to <strong>7 years</strong>.</li>
      <li>Using our <strong>gratuity calculator</strong> formula: (15 &times; ₹60,000 &times; 7) / 26 = <strong>₹2,42,308</strong>.</li>
      <li>Since ₹2,42,308 is well below the ₹20 Lakh Section 10(10) cap, your entire payout is tax-free under both Old and New tax regimes.</li>
    </ul>
  </div>
"""

EPF_EXTRA_SECTION = """
  <h2 style="font-size:1.4rem; font-weight:700; color:#0f172a; margin-top:2rem; margin-bottom:1rem;">How Monthly EPF Interest Accrues Across a Financial Year</h2>
  <p>Many salaried employees wonder why their <strong>EPF passbook</strong> stays flat through the year and then jumps suddenly after March. Even though EPFO credits interest once a year, it computes interest every single month using the monthly running balance at <strong>8.25% / 12 = 0.6875% per month</strong>.</p>
  <div style="overflow-x:auto; margin:1.25rem 0 2rem;">
    <table>
      <thead>
        <tr>
          <th>Monthly Basic + DA</th>
          <th>Employee EPF (12%)</th>
          <th>Employer to EPS (8.33%, Capped)</th>
          <th>Employer to EPF (Balance)</th>
          <th>Total Monthly EPF Deposit</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>₹15,000</td>
          <td>₹1,800</td>
          <td>₹1,250</td>
          <td>₹550</td>
          <td><strong>₹2,350</strong></td>
        </tr>
        <tr>
          <td>₹35,000</td>
          <td>₹4,200</td>
          <td>₹1,250</td>
          <td>₹2,950</td>
          <td><strong>₹7,150</strong></td>
        </tr>
        <tr>
          <td>₹50,000</td>
          <td>₹6,000</td>
          <td>₹1,250</td>
          <td>₹4,750</td>
          <td><strong>₹10,750</strong></td>
        </tr>
        <tr>
          <td>₹1,00,000</td>
          <td>₹12,000</td>
          <td>₹1,250</td>
          <td>₹10,750</td>
          <td><strong>₹22,750</strong></td>
        </tr>
      </tbody>
    </table>
  </div>
  <p>Notice a key payroll rule: if your annual employee contribution crosses <strong>₹2.50 Lakh</strong> (which starts around a monthly Basic of ₹1,73,612 at 12%, or earlier if you add VPF), EPFO splits your account into a taxable bucket and a non-taxable bucket so only interest earned on contributions above ₹2.50 Lakh is taxed at your slab rate.</p>
"""

# Choppy AI-cadence phrases noticed during humanizer review
HUMANIZER_REPLACEMENTS = [
    ("Compounding works silently. Numbers add up.", "Because interest accrues on each month's closing balance, earlier contributions earn more across the financial year."),
    ("Never skip transfers. Keep records clean.", "Always submit Form 13 online on the EPFO Unified Member Portal so your prior service period carries forward cleanly."),
    ("Units build quietly.", "Over multi-year horizons, steady monthly investing keeps you disciplined through market cycles."),
    ("Forecast modestly always.", "Using a modest return estimate protects your financial plan from short-term market disappointment."),
    ("Keep allotment records.", "Keep your Consolidated Account Statement (CAS) handy when filing capital gains schedules."),
    ("Volatility works twice.", "Steady monthly investing turns temporary market dips into lower average unit costs."),
    ("Control remains yours.", "You stay in full control of your cash flow without facing lock-in penalties on standard open-ended funds."),
    ("Commissions erode wealth.", "Even a 1% annual fee gap compounds into a meaningful difference in final corpus over two decades."),
]


def update_meta(html, title, desc):
    # Title
    html = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", html, count=1, flags=re.IGNORECASE | re.DOTALL)
    # Meta description (either attribute order)
    html = re.sub(
        r'<meta\b[^>]*name=["\']description["\'][^>]*/?>',
        f'<meta name="description" content="{desc}">',
        html,
        count=1,
        flags=re.IGNORECASE,
    )
    # OG & Twitter sync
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


def harmonize_brand_colors(html):
    # Replace rogue blue inline styles on calculator widgets & source links with brand forest emerald
    html = html.replace("accent-color:#2563eb", "accent-color:#006B47")
    html = html.replace("accent-color: #2563eb", "accent-color:#006B47")
    html = html.replace("color:#2563eb", "color:#006B47")
    html = html.replace("color: #2563eb", "color:#006B47")
    html = html.replace("background:#eff6ff", "background:#ECF7F2")
    html = html.replace("background: #eff6ff", "background:#ECF7F2")
    html = html.replace("color:#1e40af", "color:#005236")
    html = html.replace("color: #1e40af", "color:#005236")
    html = html.replace("border-left:4px solid #2563eb", "border-left:4px solid #006B47")
    html = html.replace("border:1px solid #bfdbfe", "border:1px solid #B7E4D1")
    return html


def run_phase1():
    for fn, meta in PHASE1_META.items():
        with open(fn, "r", encoding="utf-8", errors="ignore") as f:
            html = f.read()

        # 1. Clean complete titles & descriptions with target keywords (zero '...')
        html = update_meta(html, meta["title"], meta["desc"])

        # 2. Harmonize rogue blue accents to Calculatorship Forest Emerald
        html = harmonize_brand_colors(html)

        # 3. Humanizer polish on choppy AI cadences
        for old_s, new_s in HUMANIZER_REPLACEMENTS:
            html = html.replace(old_s, new_s)

        # 4. Inject JSON-LD schemas where missing
        if fn in SCHEMAS_TO_INJECT and 'application/ld+json' not in html:
            schema_tag = (
                '\n<script type="application/ld+json">\n'
                + json.dumps(SCHEMAS_TO_INJECT[fn], indent=2, ensure_ascii=False)
                + "\n</script>\n</head>"
            )
            html = html.replace("</head>", schema_tag, 1)

        # 5. Enrich Gratuity & EPF calculator pages with editorial rupee tables + Author Bio Card
        if fn == "gratuity-calculator.html" and "Covered vs. Non-Covered Employees" not in html:
            html = html.replace(
                '<h2 style="font-size:1.4rem; font-weight:700; color:#0f172a; margin-top:2rem; margin-bottom:1rem;">3 Common Mistakes in Gratuity Calculations</h2>',
                GRATUITY_EXTRA_SECTION + '\n  <h2 style="font-size:1.4rem; font-weight:700; color:#0f172a; margin-top:2rem; margin-bottom:1rem;">3 Common Mistakes in Gratuity Calculations</h2>',
                1,
            )
        if fn == "epf-calculator.html" and "How Monthly EPF Interest Accrues" not in html:
            html = html.replace(
                '<h2 style="font-size:1.4rem; font-weight:700; color:#0f172a; margin-top:2rem; margin-bottom:1rem;">3 Common Mistakes When Planning EPF Returns</h2>',
                EPF_EXTRA_SECTION + '\n  <h2 style="font-size:1.4rem; font-weight:700; color:#0f172a; margin-top:2rem; margin-bottom:1rem;">3 Common Mistakes When Planning EPF Returns</h2>',
                1,
            )

        # Add canonical Author Bio Card before </article> on calculator pages missing it
        if fn in ("cagr-calculator.html", "compound-interest-calculator.html", "epf-calculator.html", "gratuity-calculator.html"):
            if "author-bio-card" not in html and "</article>" in html:
                html = html.replace("</article>", AUTHOR_BIO_HTML + "\n</article>", 1)

        with open(fn, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print(f"Upgraded {fn}")


if __name__ == "__main__":
    run_phase1()
