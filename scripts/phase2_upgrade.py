"""
Phase 2 Deep SEO, AEO/GEO, Humanizer & Visual Brand Upgrade (Pages 11–20):
 11. gst-calculator.html
 12. hra-calculator.html
 13. in-hand-salary-calculator.html
 14. income-tax-calculator.html
 15. inflation-calculator.html
 16. lumpsum.html
 17. nps-calculator.html
 18. ppf-calculator.html
 19. recurring-deposit-rd-calculator-guide-india.html
 20. simple-interest-calculator.html
"""

import json
import re

PHASE2_META = {
    "gst-calculator.html": {
        "title": "GST Calculator India: Inclusive & Exclusive Tax Slabs Tool",
        "desc": "Free GST calculator India for 0%, 5%, 12%, 18%, and 28% tax slabs. Compute GST-inclusive and GST-exclusive invoice totals with CGST, SGST, and IGST splits.",
    },
    "hra-calculator.html": {
        "title": "HRA Calculator India: Section 10(13A) Tax Exemption Tool",
        "desc": "Free HRA calculator India under Section 10(13A) and Rule 2A. Check tax-exempt House Rent Allowance across metro (50%) and non-metro (40%) cities with examples.",
    },
    "in-hand-salary-calculator.html": {
        "title": "In-Hand Salary Calculator India: CTC to Monthly Take-Home",
        "desc": "Free in-hand salary calculator India to convert annual CTC to monthly take-home pay. Compare EPF, Professional Tax, and TDS under FY 2026-27 tax regimes.",
    },
    "income-tax-calculator.html": {
        "title": "Income Tax Calculator India FY 2026-27: Old vs New Regime",
        "desc": "Free income tax calculator India for FY 2026-27 (AY 2027-28). Compare Old vs New Tax Regimes with ₹75,000 Standard Deduction, Section 87A rebate, and 80C/80D.",
    },
    "inflation-calculator.html": {
        "title": "Inflation Calculator India: Future Cost & Purchasing Power",
        "desc": "Free inflation calculator India to measure how CPI inflation reduces rupee purchasing power and estimate future education, healthcare, and retirement expenses.",
    },
    "lumpsum.html": {
        "title": "Lumpsum Calculator India: Mutual Fund One-Time Returns",
        "desc": "Free lumpsum calculator India to project one-time mutual fund compounding returns, total wealth gain, year-by-year growth tables, and equity LTCG tax impact.",
    },
    "nps-calculator.html": {
        "title": "NPS Calculator India: Tier-1 Corpus, Pension & Tax Benefits",
        "desc": "Free NPS calculator India to project National Pension System Tier-1 corpus, 60% tax-free lump sum, 40% annuity pension, and Section 80CCD(1B) / 80CCD(2) rules.",
    },
    "ppf-calculator.html": {
        "title": "PPF Calculator India (7.1%): 15-Year Maturity & Tax Schedule",
        "desc": "Free PPF calculator India at 7.1% interest. Compute Public Provident Fund maturity value, 5th-of-the-month interest rules, and 15-to-30-year EEE schedules.",
    },
    "recurring-deposit-rd-calculator-guide-india.html": {
        "title": "Recurring Deposit (RD) Calculator India: Maturity & Rates",
        "desc": "Free recurring deposit (RD) calculator India using quarterly bank compounding formulas, SBI/HDFC/Post Office rate comparisons, Section 194A TDS, and RD vs SIP.",
    },
    "simple-interest-calculator.html": {
        "title": "Simple Interest Calculator India: SI Formula & Loan Math",
        "desc": "Free simple interest calculator India using the standard P x R x T / 100 formula to compute interest and maturity value for short-term loans, bonds, and notes.",
    },
}

SCHEMAS_TO_INJECT = {
    "gst-calculator.html": {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebApplication",
                "name": "GST Calculator India — Calculatorship",
                "url": "https://www.calculatorship.in/gst-calculator",
                "applicationCategory": "FinanceApplication",
                "operatingSystem": "Web Browser",
                "description": PHASE2_META["gst-calculator.html"]["desc"],
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
                "publisher": {"@type": "Organization", "name": "Calculatorship", "url": "https://www.calculatorship.in/"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.calculatorship.in/"},
                    {"@type": "ListItem", "position": 2, "name": "Calculators", "item": "https://www.calculatorship.in/calculators"},
                    {"@type": "ListItem", "position": 3, "name": "GST Calculator India", "item": "https://www.calculatorship.in/gst-calculator"},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "How do I reverse-calculate GST from a GST-inclusive price?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Divide the GST-inclusive total by (1 + GST Rate / 100) to find the base taxable value. For 18% GST on ₹11,800, ₹11,800 / 1.18 equals ₹10,000 base price and ₹1,800 GST.",
                        },
                    },
                    {
                        "@type": "Question",
                        "name": "When does CGST + SGST apply instead of IGST?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Intra-state supplies (buyer and seller in the same Indian state) split the GST rate equally into CGST and SGST. Inter-state supplies charge the full rate as IGST.",
                        },
                    },
                ],
            },
        ],
    },
    "hra-calculator.html": {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebApplication",
                "name": "HRA Calculator India — Calculatorship",
                "url": "https://www.calculatorship.in/hra-calculator",
                "applicationCategory": "FinanceApplication",
                "operatingSystem": "Web Browser",
                "description": PHASE2_META["hra-calculator.html"]["desc"],
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
                "publisher": {"@type": "Organization", "name": "Calculatorship", "url": "https://www.calculatorship.in/"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.calculatorship.in/"},
                    {"@type": "ListItem", "position": 2, "name": "Calculators", "item": "https://www.calculatorship.in/calculators"},
                    {"@type": "ListItem", "position": 3, "name": "HRA Calculator India", "item": "https://www.calculatorship.in/hra-calculator"},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "Which cities count as Metro (50%) for HRA exemption under Rule 2A?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Under Income Tax Rule 2A, only Mumbai, Delhi, Kolkata, and Chennai qualify for the 50% metro HRA cap. Cities like Bengaluru, Hyderabad, Pune, and Gurugram are classified as 40% non-metro.",
                        },
                    },
                    {
                        "@type": "Question",
                        "name": "Can I claim HRA exemption under the New Tax Regime?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "No. Section 10(13A) HRA exemption is only available when you opt for the Old Tax Regime.",
                        },
                    },
                ],
            },
        ],
    },
    "in-hand-salary-calculator.html": {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebApplication",
                "name": "In-Hand Salary Calculator India — Calculatorship",
                "url": "https://www.calculatorship.in/in-hand-salary-calculator",
                "applicationCategory": "FinanceApplication",
                "operatingSystem": "Web Browser",
                "description": PHASE2_META["in-hand-salary-calculator.html"]["desc"],
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
                "publisher": {"@type": "Organization", "name": "Calculatorship", "url": "https://www.calculatorship.in/"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.calculatorship.in/"},
                    {"@type": "ListItem", "position": 2, "name": "Calculators", "item": "https://www.calculatorship.in/calculators"},
                    {"@type": "ListItem", "position": 3, "name": "In-Hand Salary Calculator India", "item": "https://www.calculatorship.in/in-hand-salary-calculator"},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "Why is my monthly in-hand salary lower than annual CTC divided by 12?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Annual CTC includes employer-side retirement costs such as employer EPF contribution, gratuity provisioning, and variable performance bonuses, plus employee EPF, Professional Tax, and Income Tax TDS are deducted before net credit.",
                        },
                    },
                    {
                        "@type": "Question",
                        "name": "How much income tax applies on ₹12 Lakh salary under the FY 2026-27 New Regime?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "After the ₹75,000 Standard Deduction, salaried earners with taxable income up to ₹12 Lakh receive full Section 87A tax rebate under the New Tax Regime, making regular income tax zero.",
                        },
                    },
                ],
            },
        ],
    },
    "inflation-calculator.html": {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebApplication",
                "name": "Inflation Calculator India — Calculatorship",
                "url": "https://www.calculatorship.in/inflation-calculator",
                "applicationCategory": "FinanceApplication",
                "operatingSystem": "Web Browser",
                "description": PHASE2_META["inflation-calculator.html"]["desc"],
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
                "publisher": {"@type": "Organization", "name": "Calculatorship", "url": "https://www.calculatorship.in/"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.calculatorship.in/"},
                    {"@type": "ListItem", "position": 2, "name": "Calculators", "item": "https://www.calculatorship.in/calculators"},
                    {"@type": "ListItem", "position": 3, "name": "Inflation Calculator India", "item": "https://www.calculatorship.in/inflation-calculator"},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "How do you calculate future cost adjusted for Indian inflation?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Future Cost equals Present Cost multiplied by (1 + Annual Inflation Rate)^Years. At 6% inflation, a ₹50,000 monthly household expense grows to about ₹1,60,357 per month after 20 years.",
                        },
                    },
                ],
            },
        ],
    },
    "nps-calculator.html": {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebApplication",
                "name": "NPS Calculator India — Calculatorship",
                "url": "https://www.calculatorship.in/nps-calculator",
                "applicationCategory": "FinanceApplication",
                "operatingSystem": "Web Browser",
                "description": PHASE2_META["nps-calculator.html"]["desc"],
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
                "publisher": {"@type": "Organization", "name": "Calculatorship", "url": "https://www.calculatorship.in/"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.calculatorship.in/"},
                    {"@type": "ListItem", "position": 2, "name": "Calculators", "item": "https://www.calculatorship.in/calculators"},
                    {"@type": "ListItem", "position": 3, "name": "NPS Calculator India", "item": "https://www.calculatorship.in/nps-calculator"},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "How is NPS Tier-1 corpus split at age 60?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "At normal exit at age 60, up to 60% of the accumulated NPS Tier-1 corpus can be withdrawn completely tax-free as a lump sum, while at least 40% must be used to buy an annuity plan for monthly pension.",
                        },
                    },
                    {
                        "@type": "Question",
                        "name": "Does Corporate NPS qualify for tax deduction under the New Tax Regime?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Yes. Under Section 80CCD(2), employer contributions to NPS up to 14% of Basic plus DA are deductible under the New Tax Regime.",
                        },
                    },
                ],
            },
        ],
    },
    "simple-interest-calculator.html": {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebApplication",
                "name": "Simple Interest Calculator India — Calculatorship",
                "url": "https://www.calculatorship.in/simple-interest-calculator",
                "applicationCategory": "FinanceApplication",
                "operatingSystem": "Web Browser",
                "description": PHASE2_META["simple-interest-calculator.html"]["desc"],
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
                "publisher": {"@type": "Organization", "name": "Calculatorship", "url": "https://www.calculatorship.in/"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.calculatorship.in/"},
                    {"@type": "ListItem", "position": 2, "name": "Calculators", "item": "https://www.calculatorship.in/calculators"},
                    {"@type": "ListItem", "position": 3, "name": "Simple Interest Calculator India", "item": "https://www.calculatorship.in/simple-interest-calculator"},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": "What is the simple interest formula?",
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": "Simple Interest (SI) equals (Principal × Annual Rate × Time in Years) divided by 100. Total Maturity Amount equals Principal plus Simple Interest.",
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

GST_EXTRA = """
  <h2 style="font-size:1.4rem; font-weight:700; color:#0f172a; margin-top:2rem; margin-bottom:1rem;">CGST + SGST vs. IGST: How Indian GST Invoices Split Tax</h2>
  <p>When using a <strong>GST calculator India</strong> for billing or accounting, the total tax rate stays identical, but the invoice line items depend on whether the buyer and seller are in the same state or different states:</p>
  <div style="overflow-x:auto; margin:1.25rem 0 2rem;">
    <table>
      <thead>
        <tr>
          <th>Transaction Type</th>
          <th>Tax Components Shown on Invoice</th>
          <th>Example on ₹10,000 Base @ 18% GST</th>
          <th>Total Payable</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Intra-State (Same State)</strong></td>
          <td>50% CGST + 50% SGST (9% + 9%)</td>
          <td>₹900 CGST + ₹900 SGST</td>
          <td><strong>₹11,800</strong></td>
        </tr>
        <tr>
          <td><strong>Inter-State (Different States)</strong></td>
          <td>100% IGST (18%)</td>
          <td>₹1,800 IGST</td>
          <td><strong>₹11,800</strong></td>
        </tr>
        <tr>
          <td><strong>Union Territory (No Legislature)</strong></td>
          <td>50% CGST + 50% UTGST (9% + 9%)</td>
          <td>₹900 CGST + ₹900 UTGST</td>
          <td><strong>₹11,800</strong></td>
        </tr>
      </tbody>
    </table>
  </div>
  <p>Registered businesses claiming <strong>Input Tax Credit (ITC)</strong> always record the pre-tax base value separately from GST so they can offset GST paid on purchases against GST collected on sales when filing GSTR-3B.</p>
"""

HRA_EXTRA = """
  <h2 style="font-size:1.4rem; font-weight:700; color:#0f172a; margin-top:2rem; margin-bottom:1rem;">Metro vs. Non-Metro Classification &amp; Rent Proof Rules</h2>
  <p>One of the most frequent payroll surprises in India is city classification under <strong>Rule 2A of the Income Tax Rules</strong>. Even though tech hubs like Bengaluru, Hyderabad, Pune, and Gurugram have metro-level rents, the statutory tax rule still caps them at <strong>40% of Basic + DA</strong>.</p>
  <div style="overflow-x:auto; margin:1.25rem 0 2rem;">
    <table>
      <thead>
        <tr>
          <th>Rule / Requirement</th>
          <th>Statutory Threshold</th>
          <th>Practical Impact for Salaried Employees</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>50% Metro Cap Cities</strong></td>
          <td>Mumbai, Delhi, Kolkata, Chennai</td>
          <td>Higher ceiling on HRA exemption (50% of Basic + DA)</td>
        </tr>
        <tr>
          <td><strong>40% Non-Metro Cities</strong></td>
          <td>All other cities (Bengaluru, Pune, Hyderabad, etc.)</td>
          <td>Exemption capped at 40% of Basic + DA</td>
        </tr>
        <tr>
          <td><strong>Landlord PAN Requirement</strong></td>
          <td>Annual rent exceeds ₹1,00,000 (₹8,333/month)</td>
          <td>Mandatory to submit landlord's PAN to HR to avoid higher TDS</td>
        </tr>
        <tr>
          <td><strong>TDS on High Rent (Sec 194-IB)</strong></td>
          <td>Monthly rent exceeds ₹50,000</td>
          <td>Tenant must deduct 2% TDS via Form 26QC at year-end or tenancy exit</td>
        </tr>
      </tbody>
    </table>
  </div>
  <p>Remember that <strong>HRA tax exemption</strong> applies strictly under the <strong>Old Tax Regime</strong>. Always compare your net tax under Old vs. New Regime before locking in rent proofs.</p>
"""

INHAND_EXTRA = """
  <h2 style="font-size:1.4rem; font-weight:700; color:#0f172a; margin-top:2rem; margin-bottom:1rem;">Illustrative CTC to Monthly In-Hand Salary Comparison (FY 2026-27 New Regime)</h2>
  <p>Assuming Basic Salary at 40% of CTC, standard EPF capped at ₹1,800/month each side (or 12% of Basic), ₹200/month Professional Tax, and the ₹75,000 Standard Deduction under the <strong>New Tax Regime</strong>, here is how typical Indian salary packages translate into monthly bank credit:</p>
  <div style="overflow-x:auto; margin:1.25rem 0 2rem;">
    <table>
      <thead>
        <tr>
          <th>Annual Fixed CTC</th>
          <th>Taxable Income (Post ₹75k Std Ded)</th>
          <th>Annual Income Tax (New Regime)</th>
          <th>Approx. Monthly In-Hand</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>₹8,00,000</strong></td>
          <td>₹7,03,400</td>
          <td>₹0 (Sec 87A Rebate)</td>
          <td><strong>~₹62,800</strong></td>
        </tr>
        <tr>
          <td><strong>₹12,00,000</strong></td>
          <td>₹11,03,400</td>
          <td>₹0 (Sec 87A Rebate)</td>
          <td><strong>~₹96,200</strong></td>
        </tr>
        <tr>
          <td><strong>₹18,00,000</strong></td>
          <td>₹17,03,400</td>
          <td>~₹1,46,300 (incl. 4% Cess)</td>
          <td><strong>~₹1,33,900</strong></td>
        </tr>
      </tbody>
    </table>
  </div>
  <p><em>Illustrative figures only.</em> Actual take-home pay shifts if your employer deducts 12% of full Basic toward EPF, includes a performance variable bonus, or offers Corporate NPS under Section 80CCD(2).</p>
"""

NPS_EXTRA = """
  <h2 style="font-size:1.4rem; font-weight:700; color:#0f172a; margin-top:2rem; margin-bottom:1rem;">NPS Tax Deduction Rules: Old Regime vs. New Regime</h2>
  <p>Understanding which <strong>NPS tax deductions</strong> survive under the New Tax Regime helps salaried investors avoid claiming an ineligible rebate when filing ITR:</p>
  <div style="overflow-x:auto; margin:1.25rem 0 2rem;">
    <table>
      <thead>
        <tr>
          <th>Income Tax Section</th>
          <th>Deduction Limit</th>
          <th>Old Tax Regime</th>
          <th>New Tax Regime (FY 2026-27)</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Section 80CCD(1)</strong></td>
          <td>Up to 10% of salary (within ₹1.5L 80C cap)</td>
          <td>Allowed</td>
          <td>Not Allowed</td>
        </tr>
        <tr>
          <td><strong>Section 80CCD(1B)</strong></td>
          <td>Additional ₹50,000 above 80C</td>
          <td>Allowed</td>
          <td>Not Allowed</td>
        </tr>
        <tr>
          <td><strong>Section 80CCD(2) (Employer)</strong></td>
          <td>Up to 14% of Basic + DA (New) / 10% (Old, private)</td>
          <td>Allowed</td>
          <td><strong>Allowed (Up to 14%)</strong></td>
        </tr>
      </tbody>
    </table>
  </div>
  <p>At maturity (age 60), <strong>60% of the Tier-1 corpus is completely tax-free</strong> under Section 10(12A). The remaining 40% buys a life annuity whose monthly pension payouts are taxed at your slab rate in retirement.</p>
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


def harmonize_brand_colors(html):
    replacements = [
        ("accent-color:#2563eb", "accent-color:#006B47"),
        ("accent-color: #2563eb", "accent-color:#006B47"),
        ("color:#2563eb", "color:#006B47"),
        ("color: #2563eb", "color:#006B47"),
        ("background:#2563eb", "background:#006B47"),
        ("background: #2563eb", "background:#006B47"),
        ("background:var(--brand, #2563eb)", "background:linear-gradient(135deg, #006B47, #009B72)"),
        ("background:#eff6ff", "background:#ECF7F2"),
        ("background: #eff6ff", "background:#ECF7F2"),
        ("color:#1e40af", "color:#005236"),
        ("color: #1e40af", "color:#005236"),
        ("border-left:4px solid #2563eb", "border-left:4px solid #006B47"),
        ("border:1px solid #bfdbfe", "border:1px solid #B7E4D1"),
    ]
    for old, new in replacements:
        html = html.replace(old, new)
    return html


def run_phase2():
    for fn, meta in PHASE2_META.items():
        with open(fn, "r", encoding="utf-8", errors="ignore") as f:
            html = f.read()

        # 1. Clean complete titles & descriptions with target keywords
        html = update_meta(html, meta["title"], meta["desc"])

        # 2. Harmonize rogue blue inline accents to Calculatorship Forest Emerald
        html = harmonize_brand_colors(html)

        # 3. Strip flagged emojis cleanly
        if fn == "recurring-deposit-rd-calculator-guide-india.html":
            html = html.replace(
                '<span style="font-size:1.5rem; flex-shrink:0;">⚠️</span>',
                '<span style="font-size:0.78rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; background:#FEF3C7; color:#92400E; padding:3px 8px; border-radius:4px; flex-shrink:0;">Note</span>',
            )
        if fn == "simple-interest-calculator.html":
            html = html.replace('<span class="author-verified-badge" title="Verified Author">✓</span>', "")

        # 4. Inject JSON-LD schemas where missing
        if fn in SCHEMAS_TO_INJECT and 'application/ld+json' not in html:
            schema_tag = (
                '\n<script type="application/ld+json">\n'
                + json.dumps(SCHEMAS_TO_INJECT[fn], indent=2, ensure_ascii=False)
                + "\n</script>\n</head>"
            )
            html = html.replace("</head>", schema_tag, 1)

        # 5. Enrich thinner calculator pages with clear Indian rupee reference tables
        if fn == "gst-calculator.html" and "CGST + SGST vs. IGST" not in html:
            html = html.replace(
                '<h2 style="font-size:1.4rem; font-weight:700; color:#0f172a; margin-top:2rem; margin-bottom:1rem;">3 Common Mistakes When',
                GST_EXTRA + '\n  <h2 style="font-size:1.4rem; font-weight:700; color:#0f172a; margin-top:2rem; margin-bottom:1rem;">3 Common Mistakes When',
                1,
            )
        if fn == "hra-calculator.html" and "Metro vs. Non-Metro Classification" not in html:
            html = html.replace(
                '<h2 style="font-size:1.4rem; font-weight:700; color:#0f172a; margin-top:2rem; margin-bottom:1rem;">3 Common Mistakes When',
                HRA_EXTRA + '\n  <h2 style="font-size:1.4rem; font-weight:700; color:#0f172a; margin-top:2rem; margin-bottom:1rem;">3 Common Mistakes When',
                1,
            )
        if fn == "in-hand-salary-calculator.html" and "Illustrative CTC to Monthly In-Hand" not in html:
            html = html.replace(
                '<h2 style="font-size:1.4rem; font-weight:700; color:#0f172a; margin-top:2rem; margin-bottom:1rem;">3 Common Mistakes When',
                INHAND_EXTRA + '\n  <h2 style="font-size:1.4rem; font-weight:700; color:#0f172a; margin-top:2rem; margin-bottom:1rem;">3 Common Mistakes When',
                1,
            )
        if fn == "nps-calculator.html" and "NPS Tax Deduction Rules: Old Regime vs. New Regime" not in html:
            html = html.replace(
                '<h2 style="font-size:1.4rem; font-weight:700; color:#0f172a; margin-top:2rem; margin-bottom:1rem;">3 Common Mistakes When',
                NPS_EXTRA + '\n  <h2 style="font-size:1.4rem; font-weight:700; color:#0f172a; margin-top:2rem; margin-bottom:1rem;">3 Common Mistakes When',
                1,
            )

        # 6. Add canonical Author Bio Card to calculators missing it
        if fn in ("gst-calculator.html", "hra-calculator.html", "in-hand-salary-calculator.html", "inflation-calculator.html", "nps-calculator.html"):
            if "author-bio-card" not in html and "</article>" in html:
                html = html.replace("</article>", AUTHOR_BIO_HTML + "\n</article>", 1)

        with open(fn, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print(f"Upgraded {fn}")


if __name__ == "__main__":
    run_phase2()
