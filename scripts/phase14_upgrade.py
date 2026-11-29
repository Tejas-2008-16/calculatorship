"""
Phase 14 Deep SEO, AEO/GEO, Humanizer, AdSense Compliance & Visual Upgrade (Pages 131–140):
131. swp-systematic-withdrawal-plan-guide.html
132. systematic-transfer-plan-stp-guide.html
133. tax-loss-harvesting-india.html
134. tcs-on-lrs-overseas-remittance-guide.html
135. term-insurance-guide-india.html
136. term-insurance-vs-endowment-plans.html
137. treasury-bills-india-guide.html
138. ulips-vs-mutual-funds-india.html
139. unified-pension-scheme-ups-guide.html
140. us-stocks-india-tax-schedule-fa-guide.html
"""

import re

PHASE14_META = {
    "swp-systematic-withdrawal-plan-guide.html": {
        "title": "SWP Systematic Withdrawal Plan India: Monthly Income &amp; Tax",
        "desc": "Learn how a Systematic Withdrawal Plan (SWP) works in Indian mutual funds: safe 6% withdrawal rates, FIFO capital gains tax vs bank FD interest, and longevity.",
    },
    "systematic-transfer-plan-stp-guide.html": {
        "title": "Systematic Transfer Plan (STP) India: Mechanics &amp; Tax Impact",
        "desc": "Complete Systematic Transfer Plan (STP) guide for Indian mutual funds: deploy a lumpsum from liquid funds into equity gradually while tracking FIFO tax.",
    },
    "tax-loss-harvesting-india.html": {
        "title": "Tax Loss Harvesting India: Section 70, 74 &amp; ₹1.25L LTCG Math",
        "desc": "Learn tax loss harvesting in India under Sections 70 and 74: STCL vs LTCL set-off rules, 8-year carry-forward, and using the ₹1.25 Lakh LTCG exemption.",
    },
    "tcs-on-lrs-overseas-remittance-guide.html": {
        "title": "TCS on LRS India: Section 206C(1G) Rates, Thresholds &amp; Credit",
        "desc": "Guide to TCS on LRS overseas remittances under Section 206C(1G) in India: ₹10 Lakh threshold, 20% general vs 5% education/medical rates, and ITR refund.",
    },
    "term-insurance-guide-india.html": {
        "title": "Term Insurance Guide India: Cover Math, Riders &amp; Exclusions",
        "desc": "Complete term insurance guide for India: calculate 15x–20x annual income cover, compare claim settlement ratios, avoid return-of-premium traps, and exclusions.",
    },
    "term-insurance-vs-endowment-plans.html": {
        "title": "Term Insurance vs Endowment Plans India: IRR &amp; BTID Math",
        "desc": "Compare term insurance vs endowment plans in India using ₹1 Crore cover math, real 4%–5.5% endowment IRR formulas, and the Buy Term Invest the Difference math.",
    },
    "treasury-bills-india-guide.html": {
        "title": "Treasury Bills (T-Bills) India: 91, 182 &amp; 364-Day Yield Guide",
        "desc": "Guide to Government of India Treasury Bills (T-Bills): 91-day, 182-day, and 364-day tenures, zero-coupon discount pricing, yield formula, and RBI Direct.",
    },
    "ulips-vs-mutual-funds-india.html": {
        "title": "ULIPs vs Mutual Funds India: Charges, ₹2.5L Tax &amp; Returns",
        "desc": "Compare ULIPs vs Mutual Funds in India: hidden mortality and allocation charges, 5-year lock-in, ₹2.5 Lakh Section 10(10D) tax rule, and 15-year wealth math.",
    },
    "unified-pension-scheme-ups-guide.html": {
        "title": "Unified Pension Scheme (UPS) India: 50% Assured Pension Rules",
        "desc": "Guide to the Unified Pension Scheme (UPS) for Central Government employees: 50% assured pension after 25 years, Dearness Relief, ₹10,000 floor, and NPS vs UPS.",
    },
    "us-stocks-india-tax-schedule-fa-guide.html": {
        "title": "US Stocks Tax in India: Schedule FA, 24-Month LTCG &amp; Form 67",
        "desc": "Tax guide on US stocks for Indian residents (FY 2026-27): 24-month LTCG at 12.5%, mandatory Schedule FA disclosure, 25% dividend withholding, and Form 67.",
    },
}

SWP_TABLE_HTML = """
<div style="overflow-x:auto; margin:1.25rem 0 1.75rem;">
  <table>
    <thead>
      <tr>
        <th>Parameter (₹1 Crore Corpus)</th>
        <th>Bank Fixed Deposit (Monthly Payout)</th>
        <th>Mutual Fund SWP (Equity/Hybrid, &gt;1 Yr)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Taxable Base</strong></td>
        <td>100% of interest earned is taxable every year</td>
        <td>Only the capital-gain portion of redeemed units is taxed (FIFO)</td>
      </tr>
      <tr>
        <td><strong>Tax Rate (30% Slab Earner)</strong></td>
        <td>Slab rate (30% + 4% cess) with 10% TDS</td>
        <td>12.5% LTCG above ₹1.25 Lakh annual exemption (equity-oriented)</td>
      </tr>
      <tr>
        <td><strong>Capital Growth Potential</strong></td>
        <td>Principal stays fixed in nominal rupee terms</td>
        <td>Remaining units stay invested and can grow if returns exceed withdrawal rate</td>
      </tr>
      <tr>
        <td><strong>Risk Profile</strong></td>
        <td>Fixed rate (DICGC insured up to ₹5 Lakh per bank)</td>
        <td>Market-linked; sequence-of-returns risk if withdrawals exceed 6%–7% p.a.</td>
      </tr>
    </tbody>
  </table>
</div>
"""

CANONICAL_AUTHOR_CARD = """<div class="author-bio-card">
  <div class="author-bio-header">
    <div class="author-avatar" style="width:52px; height:52px; border-radius:50%; background:linear-gradient(135deg, #006B47, #009B72); color:#ffffff; font-size:1.35rem; font-weight:800; display:flex; align-items:center; justify-content:center; flex-shrink:0;">T</div>
    <div>
      <h3 class="author-name">Tejas Waghmare</h3>
      <p class="author-title">Founder &amp; Creator, Calculatorship</p>
    </div>
  </div>
  <p class="author-desc">Tejas Waghmare is an independent student and web developer based in Pune who builds free financial calculators and plain-English Indian personal finance guides. He is not a SEBI-registered investment adviser or Chartered Accountant. <a href="/author" style="color:var(--emerald-dark); font-weight:600; text-decoration:underline;">Read author bio &rarr;</a></p>
  <p class="author-disclaimer"><em>General educational information only. Verify current rules with official portals and consult a qualified professional before acting.</em></p>
</div>"""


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
        ("color:var(--brand, #2563eb)", "color:var(--emerald-dark)"),
        ("background:var(--brand, #2563eb)", "background:linear-gradient(135deg, #006B47, #009B72)"),
        ("background:#eff6ff", "background:#ECF7F2"),
        ("color:#1e40af", "color:#005236"),
    ]:
        html = html.replace(old, new)
    return html


def run_phase14():
    for fn, meta in PHASE14_META.items():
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

        if fn == "swp-systematic-withdrawal-plan-guide.html":
            html = html.replace("<strong>💡 Key Insight:</strong>", "<strong>Key Insight:</strong>")
            html = html.replace("<strong>⚠️ Watch Out:</strong>", "<strong>Watch Out:</strong>")
            html = html.replace("<strong>✓ Pro Tip:</strong>", "<strong>Practical Tip:</strong>")
            if "<table" not in html.lower():
                html = html.replace(
                    '<h2 id="swp-vs-fd">Comparative Analysis: Why SWPs Often Beat Bank FDs?</h2>',
                    '<h2 id="swp-vs-fd">Comparative Analysis: Why SWPs Often Beat Bank FDs?</h2>\n' + SWP_TABLE_HTML,
                    1,
                )
            old_auth = re.search(r'<div class="author-bio-header"[^>]*>.*?</p>\s*(?=<nav)', html, re.DOTALL)
            if old_auth:
                html = html[:old_auth.start()] + CANONICAL_AUTHOR_CARD + "\n" + html[old_auth.end():]

        if fn == "treasury-bills-india-guide.html":
            html = html.replace(
                '<div class="takeaways-icon">⚡</div>',
                '<div class="takeaways-icon" style="font-size:0.75rem; font-weight:800; text-transform:uppercase; letter-spacing:0.05em;">KEY</div>',
            )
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

        if fn == "ulips-vs-mutual-funds-india.html":
            html = html.replace("<strong>⚠️ The Hidden Cost Structure of ULIPs Exposed:</strong>", "<strong>How ULIP Charges Compound Over Time:</strong>")
            html = html.replace("<strong>💡 Key Tax Rule Updates for ULIPs and Mutual Funds:</strong>", "<strong>Key Tax Rule Updates for ULIPs and Mutual Funds:</strong>")
            html = html.replace("🧮 Model Your Wealth Building investing here:", "Model Your Long-Term SIP vs ULIP Math")
            # Collapse duplicate stacked author boxes into one clean canonical card
            dup_auth = re.search(
                r'<!-- AUTHOR BIO BOX -->.*?</p>\s*(?=<nav)',
                html,
                re.DOTALL,
            )
            if dup_auth:
                html = html[:dup_auth.start()] + CANONICAL_AUTHOR_CARD + "\n" + html[dup_auth.end():]

        with open(fn, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print(f"Upgraded {fn}")


if __name__ == "__main__":
    run_phase14()
