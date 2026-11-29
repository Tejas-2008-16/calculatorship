"""
Phase 4 Deep SEO, AEO/GEO, Humanizer, AdSense Policy & Visual Upgrade (Pages 31–40):
 31. disclaimer.html
 32. editorial-policy.html
 33. privacy.html
 34. sitemap.html
 35. terms.html
 36. 50-30-20-rule-india.html
 37. 50000-salary-how-much-save-invest-spend.html
 38. 80c-deductions-guide.html
 39. 80tta-vs-80ttb-interest-exemption-guide.html
 40. advance-tax-india-guide.html
"""

import json
import re

PHASE4_META = {
    "disclaimer.html": {
        "title": "Legal &amp; Financial Disclaimer | Calculatorship",
        "desc": "Read the legal and financial disclaimer for Calculatorship. Educational calculators and Indian personal finance guides authored by Tejas Waghmare.",
    },
    "editorial-policy.html": {
        "title": "Editorial Policy &amp; Calculation Standards | Calculatorship",
        "desc": "Read the Calculatorship editorial policy detailing how Indian tax slabs, RBI/SEBI rules, and financial calculator formulas are verified and updated.",
    },
    "privacy.html": {
        "title": "Privacy Policy: Client-Side Math, GA4 &amp; AdSense | Calculatorship",
        "desc": "Read the Calculatorship privacy policy covering local browser calculations, Google Analytics 4 metrics, Google AdSense cookies, and ad opt-out options.",
    },
    "sitemap.html": {
        "title": "Complete HTML Sitemap: Calculators &amp; Guides | Calculatorship",
        "desc": "Browse the complete HTML sitemap for Calculatorship.in with direct links to all 22+ Indian financial calculators, 110+ personal finance guides, and policies.",
    },
    "terms.html": {
        "title": "Terms of Use &amp; Educational Notice | Calculatorship",
        "desc": "Review the Terms of Use for Calculatorship financial calculators and personal finance articles. All calculators and worked examples are for education only.",
    },
    "50-30-20-rule-india.html": {
        "title": "50/30/20 Budgeting Rule India: Salary Allocation Tables",
        "desc": "Learn how the 50/30/20 budgeting rule works for Indian salaries and living costs, with monthly rupee allocation tables from ₹30,000 to ₹2 Lakh in metros.",
    },
    "50000-salary-how-much-save-invest-spend.html": {
        "title": "₹50,000 Salary Plan India: How Much to Save, Invest &amp; Spend",
        "desc": "Earn ₹50,000 per month in India? See practical rupee budgets showing how to divide your salary across living costs, emergency savings, and monthly SIPs.",
    },
    "80c-deductions-guide.html": {
        "title": "Section 80C Deductions India: Eligible Options &amp; ₹1.5L Cap",
        "desc": "Complete guide to Section 80C deductions in India up to ₹1.5 Lakh. Compare ELSS, EPF, PPF, VPF, home loan principal, SSY, NSC, and 5-year tax-saving FDs.",
    },
    "80tta-vs-80ttb-interest-exemption-guide.html": {
        "title": "Section 80TTA vs 80TTB: Savings &amp; FD Interest Tax Rules",
        "desc": "Compare Section 80TTA (₹10,000 savings interest exemption) vs Section 80TTB (₹50,000 for senior citizens including FDs) with Old vs New Regime examples.",
    },
    "advance-tax-india-guide.html": {
        "title": "Advance Tax India FY 2026-27: Due Dates, Rules &amp; Penalties",
        "desc": "Advance tax guide for India FY 2026-27: quarterly due dates (15 June, 15 Sept, 15 Dec, 15 March), ₹10,000 threshold, and Section 234B &amp; 234C interest math.",
    },
}

SCHEMAS_TO_INJECT = {
    "privacy.html": {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "name": "Privacy Policy — Calculatorship",
                "url": "https://www.calculatorship.in/privacy",
                "description": PHASE4_META["privacy.html"]["desc"],
                "publisher": {"@type": "Organization", "name": "Calculatorship", "url": "https://www.calculatorship.in/"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.calculatorship.in/"},
                    {"@type": "ListItem", "position": 2, "name": "Privacy Policy", "item": "https://www.calculatorship.in/privacy"},
                ],
            },
        ],
    },
    "terms.html": {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "name": "Terms of Use — Calculatorship",
                "url": "https://www.calculatorship.in/terms",
                "description": PHASE4_META["terms.html"]["desc"],
                "publisher": {"@type": "Organization", "name": "Calculatorship", "url": "https://www.calculatorship.in/"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.calculatorship.in/"},
                    {"@type": "ListItem", "position": 2, "name": "Terms of Use", "item": "https://www.calculatorship.in/terms"},
                ],
            },
        ],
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


def run_phase4():
    for fn, meta in PHASE4_META.items():
        with open(fn, "r", encoding="utf-8", errors="ignore") as f:
            html = f.read()

        html = update_meta(html, meta["title"], meta["desc"])
        html = harmonize_colors(html)

        # Replace warning emojis with crisp editorial Note badges
        html = html.replace(
            '<span style="font-size:1.5rem; flex-shrink:0;">⚠️</span>',
            '<span style="font-size:0.78rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; background:#FEF3C7; color:#92400E; padding:3px 8px; border-radius:4px; flex-shrink:0;">Note</span>',
        )
        if fn == "sitemap.html":
            html = html.replace("✕", "&times;")

        # Inject missing JSON-LD
        if fn in SCHEMAS_TO_INJECT and "application/ld+json" not in html:
            schema_tag = (
                '\n<script type="application/ld+json">\n'
                + json.dumps(SCHEMAS_TO_INJECT[fn], indent=2, ensure_ascii=False)
                + "\n</script>\n</head>"
            )
            html = html.replace("</head>", schema_tag, 1)

        # Upgrade privacy.html with full Google AdSense & GA4 transparent disclosure
        if fn == "privacy.html":
            old_priv = re.search(r"<section style=\"margin-bottom:2rem;\">.*?</section>\s*</div>", html, re.DOTALL)
            if old_priv:
                new_priv = """<section style="margin-bottom:2rem;">
          <h2 style="font-size:1.35rem; font-weight:700; margin-bottom:0.75rem;">1. Calculators Run Locally in Your Browser</h2>
          <p>Every financial calculator on Calculatorship executes locally inside your browser tab using client-side JavaScript. Salary figures, SIP contributions, loan amounts, and tax deductions you enter are processed in your device memory and are never transmitted to or stored in a Calculatorship backend database.</p>
        </section>

        <section style="margin-bottom:2rem;">
          <h2 style="font-size:1.35rem; font-weight:700; margin-bottom:0.75rem;">2. Analytics &amp; Performance Measurement</h2>
          <p>We use <strong>Google Analytics 4 (GA4)</strong> to review aggregate traffic metrics such as page views, screen sizes, and page loading speed so we can fix mobile layout bugs and prioritize new calculators. Your individual calculator inputs are never captured by analytics. You can opt out using browser cookie controls or the <a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="noopener noreferrer">Google Analytics Opt-out Browser Add-on</a>.</p>
        </section>

        <section style="margin-bottom:2rem;">
          <h2 style="font-size:1.35rem; font-weight:700; margin-bottom:0.75rem;">3. Advertising &amp; Google AdSense Disclosure</h2>
          <p>Calculatorship displays advertising through <strong>Google AdSense</strong> to help cover hosting and domain costs. Third-party vendors, including Google, use cookies to serve ads based on a visitor's prior visits to this site or other websites on the internet. Users may opt out of personalized advertising at <a href="https://adssettings.google.com" target="_blank" rel="noopener noreferrer">Google Ads Settings</a> or via <a href="https://www.aboutads.info/choices/" target="_blank" rel="noopener noreferrer">aboutads.info</a>. Learn more in <a href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener noreferrer">Google's Advertising Privacy Policy</a>. Calculatorship never sells, rents, or shares phone numbers or financial details with loan brokers or telemarketers.</p>
        </section>

        <section style="margin-bottom:2rem;">
          <h2 style="font-size:1.35rem; font-weight:700; margin-bottom:0.75rem;">4. Contact Messages &amp; Feedback</h2>
          <p>If you contact us via our <a href="/contact">Contact page</a> or email <a href="mailto:contact@calculatorship.in">contact@calculatorship.in</a> to report a rounding issue or outdated tax limit, your message is used solely to review and reply to your inquiry and is never added to third-party marketing lists.</p>
        </section>

        <section style="margin-bottom:2rem;">
          <h2 style="font-size:1.35rem; font-weight:700; margin-bottom:0.75rem;">5. Children's Privacy &amp; Policy Updates</h2>
          <p>Calculatorship publishes general financial literacy guides and does not knowingly collect personal information from children under 18. Any material changes to this Privacy Policy will be posted directly on this page with an updated revision date.</p>
        </section>
      </div>"""
                html = html[:old_priv.start()] + new_priv + html[old_priv.end():]
                html = html.replace("Last updated: October 2026", "Last updated: November 2026")

        with open(fn, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print(f"Upgraded {fn}")


if __name__ == "__main__":
    run_phase4()
