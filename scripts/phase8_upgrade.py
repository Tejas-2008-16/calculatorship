"""
Phase 8 Deep SEO, AEO/GEO, Humanizer & Visual Brand Upgrade (Pages 71–80):
 71. how-to-file-itr-1-online-salaried-guide.html
 72. how-to-read-mutual-fund-factsheet.html
 73. how-to-read-mutual-fund-statement-india.html
 74. how-to-redeem-mutual-funds-india.html
 75. how-to-start-sip.html
 76. how-to-use-sip-calculator-complete-guide.html
 77. hra-exemption-calculation-india.html
 78. hra-exemption-rent-paid-to-parents-india.html
 79. income-tax-act-2025-old-vs-new-section-mapping-guide.html
 80. income-tax-slabs-india-2026.html
"""

import re

PHASE8_META = {
    "how-to-file-itr-1-online-salaried-guide.html": {
        "title": "How to File ITR-1 Online in India: Salaried Sahaj Guide",
        "desc": "Step-by-step guide to file ITR-1 (Sahaj) online for salaried taxpayers in India FY 2026-27: reconcile Form 16, AIS, and 26AS and avoid mismatch notices.",
    },
    "how-to-read-mutual-fund-factsheet.html": {
        "title": "How to Read a Mutual Fund Factsheet: 5 Key Metrics Guide",
        "desc": "Step-by-step guide to reading an Indian mutual fund factsheet: check AUM, Direct TER expense ratio, portfolio turnover, rolling returns vs TRI, and risk.",
    },
    "how-to-read-mutual-fund-statement-india.html": {
        "title": "How to Read a Mutual Fund Statement (CAS) in India",
        "desc": "Learn how to read your mutual fund statement (CAMS/KFintech CAS) in India: decode folio numbers, NAV, unit balances, ISIN codes, stamp duty, and XIRR.",
    },
    "how-to-redeem-mutual-funds-india.html": {
        "title": "How to Redeem Mutual Funds India: Exit Load, Cut-Off &amp; Tax",
        "desc": "Learn how to redeem mutual funds in India without surprise fees: 3 PM NAV cut-off timings, exit loads, T+1/T+2 bank credit timelines, and FIFO tax rules.",
    },
    "how-to-start-sip.html": {
        "title": "How to Start a SIP in India: Beginner Step-by-Step Guide",
        "desc": "Learn how to start a Systematic Investment Plan (SIP) in India: e-KYC setup, choosing Direct vs Regular mutual fund plans, OTM bank mandates, and checks.",
    },
    "how-to-use-sip-calculator-complete-guide.html": {
        "title": "How to Use a SIP Calculator India: Examples &amp; Return Math",
        "desc": "Learn how to use a SIP calculator in India with worked rupee examples. Compare CAGR vs absolute returns, model 3 life goals, and avoid return mistakes.",
    },
    "hra-exemption-calculation-india.html": {
        "title": "HRA Exemption Calculation India: Section 10(13A) Formula",
        "desc": "Understand HRA exemption calculation in India under Section 10(13A): the least-of-three formula, metro vs non-metro rupee examples, and landlord PAN rules.",
    },
    "hra-exemption-rent-paid-to-parents-india.html": {
        "title": "HRA Exemption on Rent Paid to Parents India: Rules &amp; Proof",
        "desc": "Can you claim HRA exemption on rent paid to parents in India? See the statutory rules, bank transfer trail, rental agreement checklist, and parent ITR math.",
    },
    "income-tax-act-2025-old-vs-new-section-mapping-guide.html": {
        "title": "Income-tax Act 2025: Old vs New Section Mapping Guide India",
        "desc": "Guide to the Income-tax Act, 2025 in India: official old vs new section mapping (80C, 87A, 115BAC), Tax Year vs AY changes, and what stays unchanged.",
    },
    "income-tax-slabs-india-2026.html": {
        "title": "Income Tax Slabs India FY 2026-27: New vs Old Regime Rates",
        "desc": "Official income tax slabs in India for FY 2026-27 (AY 2027-28): compare New Regime slabs, ₹75,000 Standard Deduction, Section 87A rebate, and surcharges.",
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


def run_phase8():
    for fn, meta in PHASE8_META.items():
        with open(fn, "r", encoding="utf-8", errors="ignore") as f:
            html = f.read()

        html = update_meta(html, meta["title"], meta["desc"])
        html = harmonize_colors(html)

        html = html.replace(
            '<span style="font-size:1.5rem; flex-shrink:0;">⚠️</span>',
            '<span style="font-size:0.78rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; background:#FEF3C7; color:#92400E; padding:3px 8px; border-radius:4px; flex-shrink:0;">Note</span>',
        )

        # Clean emojis in statement, redeem, and sip-calculator guides
        html = html.replace("🧮 Try It Yourself", "Try It Yourself")
        html = html.replace("🧮 Planning a Goal Redemption?", "Planning a Goal Redemption?")
        html = html.replace("💡 Expected Bank Credit Timelines in India:", "Expected Bank Credit Timelines in India:")
        html = html.replace("⚠️ Pro Tip: Utilize Tax Harvesting Every Year!", "Practical Note: Track Annual Tax Harvesting Rules")
        html = re.sub(r'<span class="author-verified-badge"[^>]*>✓</span>', "", html)
        html = html.replace("✕", "&times;")

        with open(fn, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print(f"Upgraded {fn}")


if __name__ == "__main__":
    run_phase8()
