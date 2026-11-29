"""
Phase 13 Deep SEO, AEO/GEO, Humanizer & Visual Brand Upgrade (Pages 121–130):
121. section-80gg-rent-deduction-without-hra-guide.html
122. section-89-relief-form-10e-arrears-tax-guide.html
123. silver-etf-vs-gold-etf-india-tax-guide.html
124. sip-mistakes-to-avoid.html
125. sip-pause-vs-stop-mutual-fund.html
126. sip-vs-lumpsum.html
127. small-cap-mid-cap-large-cap-funds-india.html
128. sovereign-gold-bond-guide-india.html
129. step-up-sip-guide.html
130. sukanya-samriddhi-yojana-ssy-guide.html
"""

import re

PHASE13_META = {
    "section-80gg-rent-deduction-without-hra-guide.html": {
        "title": "Section 80GG Rent Deduction Without HRA: ₹60,000 Rule India",
        "desc": "Guide to Section 80GG rent deduction in India: how freelancers and employees without HRA claim up to ₹60,000/year using Form 10BA under Old Tax Regime.",
    },
    "section-89-relief-form-10e-arrears-tax-guide.html": {
        "title": "Section 89(1) Relief &amp; Form 10E: Salary Arrears Tax Guide",
        "desc": "Step-by-step Section 89(1) tax relief and Form 10E guide for India FY 2026-27: compute relief on salary and DA arrears and file Form 10E before ITR.",
    },
    "silver-etf-vs-gold-etf-india-tax-guide.html": {
        "title": "Silver ETF vs Gold ETF India: 12-Month LTCG Tax &amp; Costs",
        "desc": "Compare Silver ETF vs Gold ETF in India: 12-month LTCG at 12.5%, expense ratios, volatility differences, liquidity spreads, and post-tax return math.",
    },
    "sip-mistakes-to-avoid.html": {
        "title": "7 SIP Mistakes Indian Investors Must Avoid (With Cost Math)",
        "desc": "Avoid the 7 costliest mutual fund SIP mistakes in India: stopping during crashes, paying Regular plan commissions, over-diversifying, and skipping step-ups.",
    },
    "sip-pause-vs-stop-mutual-fund.html": {
        "title": "SIP Pause vs SIP Stop India: Mandate, Units &amp; Penalty Guide",
        "desc": "Compare SIP Pause vs SIP Stop in India: learn what happens to accumulated mutual fund units, bank NACH mandates, compounding, and bounce fee prevention.",
    },
    "sip-vs-lumpsum.html": {
        "title": "SIP vs Lumpsum India: Historical Returns, STP &amp; Risk Math",
        "desc": "Compare SIP vs Lumpsum vs STP mutual fund investing in India: examine rupee cost averaging, sequence risk, and how to deploy a bonus or windfall safely.",
    },
    "small-cap-mid-cap-large-cap-funds-india.html": {
        "title": "Small-Cap vs Mid-Cap vs Large-Cap Funds India: Return Data",
        "desc": "Compare Large-Cap, Mid-Cap, and Small-Cap mutual funds in India using SEBI market-cap definitions, 10-year rolling returns, drawdowns, and portfolio mix.",
    },
    "sovereign-gold-bond-guide-india.html": {
        "title": "Sovereign Gold Bond (SGB) India: 2.5% Interest &amp; Tax Rules",
        "desc": "Sovereign Gold Bond (SGB) guide for India: 2.5% annual interest, tax-free 8-year maturity for original subscribers, secondary market buying, and exit rules.",
    },
    "step-up-sip-guide.html": {
        "title": "Step-Up SIP Guide India: Annual Top-Up Wealth Multiplier",
        "desc": "Understand the Step-Up SIP wealth multiplier in India: compare flat SIP vs 10% annual top-up projections over 15 and 20 years with worked rupee tables.",
    },
    "sukanya-samriddhi-yojana-ssy-guide.html": {
        "title": "Sukanya Samriddhi Yojana (SSY) India: 8.2% Rate &amp; 21-Yr Math",
        "desc": "Sukanya Samriddhi Yojana (SSY) guide for India: 8.2% tax-free EEE interest, 15-year deposit and 21-year maturity rules, ₹1.5L cap, and SSY vs SIP math.",
    },
}

SIP_MISTAKES_TABLE = """
<div style="overflow-x:auto; margin:1.25rem 0 1.75rem;">
  <table>
    <thead>
      <tr>
        <th>Common SIP Mistake</th>
        <th>Why It Hurts Long-Term Returns</th>
        <th>Practical Correction</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Pausing/Stopping in Market Drops</strong></td>
        <td>Skips buying units at cheaper NAVs, breaking Rupee Cost Averaging</td>
        <td>Keep an emergency fund separate so market dips never interrupt SIPs</td>
      </tr>
      <tr>
        <td><strong>Choosing Regular Over Direct Plans</strong></td>
        <td>0.8%–1.2% annual commission drag costs lakhs over 20 years</td>
        <td>Verify the word "Direct" in the scheme name on your CAS statement</td>
      </tr>
      <tr>
        <td><strong>Holding 10+ Overlapping Funds</strong></td>
        <td>Creates an expensive closet index with duplicated top holdings</td>
        <td>Consolidate into 2 to 4 clear core categories matching your horizon</td>
      </tr>
      <tr>
        <td><strong>Keeping Monthly SIP Flat Forever</strong></td>
        <td>Inflation erodes real contribution value as your salary grows</td>
        <td>Increase monthly SIP by 5% to 10% after every annual appraisal</td>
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
        ("color:var(--brand, #2563eb)", "color:var(--emerald-dark)"),
        ("background:var(--brand, #2563eb)", "background:linear-gradient(135deg, #006B47, #009B72)"),
        ("background:#eff6ff", "background:#ECF7F2"),
        ("color:#1e40af", "color:#005236"),
    ]:
        html = html.replace(old, new)
    return html


def run_phase13():
    for fn, meta in PHASE13_META.items():
        with open(fn, "r", encoding="utf-8", errors="ignore") as f:
            html = f.read()

        html = update_meta(html, meta["title"], meta["desc"])
        html = harmonize_colors(html)

        html = html.replace(
            '<span style="font-size:1.5rem; flex-shrink:0;">⚠️</span>',
            '<span style="font-size:0.78rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; background:#FEF3C7; color:#92400E; padding:3px 8px; border-radius:4px; flex-shrink:0;">Note</span>',
        )
        html = html.replace("🧮 Try It Yourself", "Try It Yourself")
        html = re.sub(r'<span class="author-verified-badge"[^>]*>✓</span>', "", html)
        html = html.replace("✕", "&times;")

        if fn == "section-80gg-rent-deduction-without-hra-guide.html":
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

        if fn == "sip-mistakes-to-avoid.html" and "<table" not in html.lower():
            html = html.replace(
                '<h2 style="font-size: 1.5rem; font-weight: 700; color: var(--text-primary); margin-top: 2rem; margin-bottom: 1rem;">Erro',
                SIP_MISTAKES_TABLE + '\n<h2 style="font-size: 1.5rem; font-weight: 700; color: var(--text-primary); margin-top: 2rem; margin-bottom: 1rem;">Erro',
                1,
            )

        with open(fn, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print(f"Upgraded {fn}")


if __name__ == "__main__":
    run_phase13()
