"""
Phase 15 Deep SEO, AEO/GEO, Humanizer & Site-Wide AdSense Contradiction Cleanup:
141. wedding-budget-planning.html
142. what-is-nav-in-mutual-funds.html
143. what-is-nps-national-pension-system-guide.html
144. why-your-brain-is-your-biggest-investment-enemy.html
145. 404.html
+ Site-wide cleanup of all remaining legacy author blocks containing "without ads" / "use modern AI tools".
"""

import glob
import re

PHASE15_META = {
    "wedding-budget-planning.html": {
        "title": "Wedding Budget Planning India: Expense Split &amp; Sinking Fund",
        "desc": "Plan an Indian wedding without debt using expense allocation buckets (venue, catering, jewellery), a 3-to-5-year sinking fund schedule, and SIP math.",
    },
    "what-is-nav-in-mutual-funds.html": {
        "title": "What Is NAV in Mutual Funds India? Why Low NAV Is a Myth",
        "desc": "Learn what NAV means in Indian mutual funds, how daily Net Asset Value is calculated after expenses, and why a ₹10 NFO is not cheaper than a ₹100 NAV.",
    },
    "what-is-nps-national-pension-system-guide.html": {
        "title": "What Is NPS (National Pension System) India? Tier 1 vs Tier 2",
        "desc": "Complete guide to the National Pension System (NPS) in India: Tier 1 vs Tier 2 accounts, Equity/Debt asset classes, 80CCD(1B) &amp; 80CCD(2), and exit rules.",
    },
    "why-your-brain-is-your-biggest-investment-enemy.html": {
        "title": "Why Your Brain Is Your Biggest Investment Enemy (Biases Guide)",
        "desc": "Discover why behavioral biases like loss aversion, recency bias, and panic-stopping SIPs hurt Indian investors more than market volatility, with fixes.",
    },
    "404.html": {
        "title": "Page Not Found (404) | Calculatorship",
        "desc": "The page you requested could not be found on Calculatorship.in. Browse our free Indian financial calculators, SIP tools, and personal finance guides.",
    },
}

CANONICAL_AUTHOR_CARD = """<div class="author-bio-card">
  <div class="author-bio-header">
    <div class="author-avatar" style="width:52px; height:52px; border-radius:50%; background:linear-gradient(135deg, #006B47, #009B72); color:#ffffff; font-size:1.35rem; font-weight:800; display:flex; align-items:center; justify-content:center; flex-shrink:0;">T</div>
    <div>
      <h3 class="author-name">Tejas Waghmare</h3>
      <p class="author-title">Founder &amp; Creator, Calculatorship</p>
    </div>
  </div>
  <p class="author-desc">Tejas Waghmare is an independent student and web developer based in Pune who builds free financial calculators and plain-English Indian personal finance guides checked against official statutory circulars. He is not a SEBI-registered investment adviser or Chartered Accountant. <a href="/author" style="color:var(--emerald-dark); font-weight:600; text-decoration:underline;">Read author bio &rarr;</a></p>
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


def run_phase15():
    # 1. Upgrade the 5 Phase 15 pages
    for fn, meta in PHASE15_META.items():
        with open(fn, "r", encoding="utf-8", errors="ignore") as f:
            html = f.read()

        html = update_meta(html, meta["title"], meta["desc"])
        html = html.replace(
            '<span style="font-size:1.5rem; flex-shrink:0;">⚠️</span>',
            '<span style="font-size:0.78rem; font-weight:800; text-transform:uppercase; letter-spacing:0.04em; background:#FEF3C7; color:#92400E; padding:3px 8px; border-radius:4px; flex-shrink:0;">Note</span>',
        )
        html = re.sub(r'<span class="author-verified-badge"[^>]*>✓</span>', "", html)
        html = html.replace("✕", "&times;")

        if fn == "404.html":
            for old, new in [
                ("📈 SIP Calculator", "SIP Calculator"),
                ("💰 Lumpsum Calculator", "Lumpsum Calculator"),
                ("🏠 Loan EMI Calculator", "Loan EMI Calculator"),
                ("📄 PPF Calculator", "PPF Calculator"),
                ("📊 Tax Calculator", "Tax Calculator"),
                ("🏦 FD Calculator", "FD Calculator"),
                ("⚖️ Old vs New Tax Regime", "Old vs New Tax Regime"),
                ("📑 Mutual Fund Guide", "Mutual Fund Guide"),
                ("💳 80C Deductions", "80C Deductions"),
                ("#2563eb", "#006B47"),
            ]:
                html = html.replace(old, new)

        if fn in ("what-is-nav-in-mutual-funds.html", "why-your-brain-is-your-biggest-investment-enemy.html"):
            dup_auth = re.search(r"<!-- AUTHOR BIO BOX -->.*?</p>\s*(?=<nav)", html, re.DOTALL)
            if dup_auth:
                html = html[:dup_auth.start()] + CANONICAL_AUTHOR_CARD + "\n" + html[dup_auth.end():]

        with open(fn, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print(f"Upgraded {fn}")

    # 2. Site-wide cleanup of all remaining AdSense-contradicting legacy author copy
    cleaned_files = []
    for path in sorted(glob.glob("*.html")):
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            orig = f.read()
        updated = orig

        # Replace "use modern AI tools..." boilerplate in old author-box
        updated = updated.replace(
            "I research finance concepts, SEBI guidelines, and AMC reports, and use modern AI tools to help organize and write easy-to-understand articles.",
            "Every calculator and guide is cross-checked against official SEBI, RBI, AMFI, and Income Tax Department circulars so readers can verify the underlying rupee math themselves.",
        )

        # Replace any "without ads" / "without ads or tracking" / "without tracking" claims in legacy author paragraphs
        updated = re.sub(
            r"without ads or tracking",
            "locally inside your browser with clear methodology",
            updated,
            flags=re.IGNORECASE,
        )
        updated = re.sub(
            r"without ads",
            "directly inside your browser",
            updated,
            flags=re.IGNORECASE,
        )
        updated = re.sub(
            r"without tracking or bloat",
            "locally inside your browser",
            updated,
            flags=re.IGNORECASE,
        )
        updated = re.sub(
            r"zero ads",
            "clear client-side math",
            updated,
            flags=re.IGNORECASE,
        )
        # Harmonize stray blue in legacy author blocks
        updated = updated.replace("color:var(--brand, #2563eb)", "color:var(--emerald-dark)")
        updated = updated.replace("background:var(--brand, #2563eb)", "background:linear-gradient(135deg, #006B47, #009B72)")

        if updated != orig:
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(updated)
            cleaned_files.append(path)

    print(f"Site-wide AdSense author-copy cleanup updated {len(cleaned_files)} files:", cleaned_files)


if __name__ == "__main__":
    run_phase15()
