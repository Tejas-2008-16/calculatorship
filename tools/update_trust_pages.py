#!/usr/bin/env python3
"""Create author.html, expand about.html and contact.html, update vercel.json and sitemap.xml."""

import argparse
import json
import re
from pathlib import Path

TODAY = "2026-12-04"

AUTHOR_MAIN = """<main class="container page-shell">
  <article class="prose-page">
    <p class="eyebrow">Author</p>
    <h1>Tejas Waghmare — Founder &amp; Author, Calculatorship</h1>
    <p class="lead">I am Tejas Waghmare, a dropout student based in Pune, India, learning about personal finance and web development, and building Calculatorship (<a href="https://www.calculatorship.in">calculatorship.in</a>).</p>

    <h2>Background &amp; Why I Built This Site</h2>
    <p>I am currently learning personal finance, Indian taxation, and web development from the ground up. While studying how instruments like SIPs, PPF, EPF, and income tax slabs work in practice, I noticed that many finance websites either hide simple calculators behind sign-up walls or publish outdated numbers without stating which Financial Year they apply to.</p>
    <p>I built Calculatorship to put fast, free, no-login calculators and plain-English guides in one place for salaried employees, students, and first-time investors across India. I write and maintain the site's pages and tools myself.</p>

    <h2>How Articles and Calculators Are Researched and Checked</h2>
    <p>Personal finance and tax rules in India change with every Union Budget, RBI policy update, and EPFO or India Post circular. Because real people use these pages to understand their salary, taxes, and savings, accuracy matters more than speed.</p>
    <ul>
      <li><strong>Primary official sources only:</strong> Every statutory rate, tax slab, deduction limit, and deadline is checked against official portals—including the Income Tax Department, CBDT notifications, SEBI, AMFI, RBI, EPFO, India Post, and NPS Trust. Secondary blogs or news summaries are never used as the sole source for a rule.</li>
      <li><strong>Code-verified math:</strong> Every numerical example, comparison table, and calculator formula is verified by running Python or JavaScript code rather than doing mental arithmetic.</li>
      <li><strong>Clear dates:</strong> Each page states the applicable Financial Year (FY) or Assessment Year (AY) and a "Last reviewed" date so readers know when the numbers were last checked.</li>
    </ul>

    <h2>How AI Tools Are Used</h2>
    <p>I write articles using AI tools to help with drafting, structuring explanations, and generating calculator code. However, AI-generated text is never published unchecked. All tax rules, interest rates, formulas, and citations are manually verified against primary official sources, and any figure that cannot be verified is left out.</p>

    <h2>Educational Purpose — Not Financial Advice</h2>
    <p>I am a student, not a SEBI-registered investment advisor, Chartered Accountant, or tax professional. Everything on Calculatorship is for general educational and informational purposes only and should not be taken as personalized financial, investment, or tax advice. Before making major financial or tax decisions, please verify your situation with a qualified professional or refer directly to the relevant government portal.</p>
    <p>If you spot an error or outdated rate anywhere on the site, please see our <a href="/corrections">Corrections Policy</a> or <a href="/contact">contact me</a>.</p>
  </article>
</main>"""

ABOUT_MAIN = """<main class="container page-shell">
  <article class="prose-page">
    <p class="eyebrow">About</p>
    <h1>About Calculatorship</h1>
    <p class="lead">Calculatorship (<a href="https://www.calculatorship.in">calculatorship.in</a>) is an independent Indian personal finance website offering free calculators and plain-English guides.</p>

    <h2>Who Runs Calculatorship</h2>
    <p>Calculatorship is built and maintained by <a href="/author">Tejas Waghmare</a>, a dropout student based in Pune, India, who is learning about personal finance and web development.</p>

    <h2>Why This Site Exists</h2>
    <p>Many personal finance websites in India hide basic calculators behind sign-up walls, clutter pages with popups, or publish outdated tax slabs without stating which Financial Year they apply to. Calculatorship exists to provide fast, free, no-login calculators and clear educational guides for salaried employees, students, and first-time investors across India.</p>

    <h2>How Numbers Are Verified</h2>
    <p>Every calculator formula, tax slab, interest rate, and withdrawal rule on this site is checked against official primary sources before publication:</p>
    <ul>
      <li><strong>Income Tax &amp; Deductions:</strong> Income Tax Department of India (incometax.gov.in), CBDT circulars, and Finance Act texts.</li>
      <li><strong>Mutual Funds &amp; Markets:</strong> SEBI and AMFI.</li>
      <li><strong>Banking, Repo Rates &amp; Bonds:</strong> Reserve Bank of India (RBI).</li>
      <li><strong>Provident Fund &amp; Small Savings:</strong> EPFO, India Post, and NPS Trust.</li>
    </ul>
    <p>All worked examples and comparison tables are computed using Python or JavaScript scripts to prevent arithmetic errors, and each guide states the Financial Year it covers.</p>

    <h2>AI-Use Disclosure</h2>
    <p>We use AI tools to assist with drafting articles, structuring explanations, and coding calculators. Every factual claim, statutory rate, and calculation is checked against primary official sources before publication. We do not publish unverified AI-generated numbers.</p>

    <h2>Corrections Process</h2>
    <p>If a statutory rate changes, a link breaks, or a reader spots an error in any formula or article, we review and fix it promptly. Major updates and corrections are logged with dates. You can read our full <a href="/editorial-policy">Editorial Policy</a>, view our <a href="/corrections">Corrections Policy</a>, or learn more about the <a href="/author">Author</a>.</p>
  </article>
</main>"""

CONTACT_MAIN = """<main class="container page-shell">
  <article class="prose-page">
    <p class="eyebrow">Contact</p>
    <h1>Contact Calculatorship</h1>
    <p class="lead">Have a correction, question, or feedback about a calculator or guide? Here is how to reach us.</p>

    <h2>Email</h2>
    <p>You can email us directly at: <strong><a href="mailto:tejascopywrites@gmail.com">tejascopywrites@gmail.com</a></strong></p>

    <h2>Expected Reply Time</h2>
    <p>We aim to reply to all emails within <strong>2 to 3 business days</strong>. During exam periods or major Union Budget updates, replies may take slightly longer.</p>

    <h2>What to Contact Us About</h2>
    <ul>
      <li><strong>Corrections &amp; Bug Reports:</strong> If you notice an outdated tax slab, a broken calculator, or an arithmetic error, please email us with the page URL and details. You can also review our <a href="/corrections">Corrections Policy</a>.</li>
      <li><strong>Privacy &amp; Data Requests:</strong> Questions about cookies, analytics, or our privacy practices.</li>
      <li><strong>Business &amp; Partnerships:</strong> Sponsorships, feedback, or general inquiries.</li>
    </ul>
    <p><em>Note: Please do not send sensitive personal financial documents (such as PAN, Aadhaar, bank statements, or ITRs) by email. Calculatorship is an educational resource and cannot provide personalized tax or investment advice.</em></p>
  </article>
</main>"""

AUTHOR_SCHEMA = json.dumps({
    "@context": "https://schema.org",
    "@type": "Person",
    "name": "Tejas Waghmare",
    "url": "https://www.calculatorship.in/author",
    "description": "Student based in Pune, India, learning about personal finance and web development, and founder of Calculatorship.",
    "homeLocation": {
        "@type": "Place",
        "name": "Pune, India",
    },
}, ensure_ascii=False, indent=2)


def replace_head_meta(html: str, title: str, desc: str, canonical: str, extra_head: str = "") -> str:
    html = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", html, count=1, flags=re.DOTALL)
    html = re.sub(r'<meta\s+name="description"\s+content="[^"]*"', f'<meta name="description" content="{desc}"', html, count=1)
    html = re.sub(r'<link\s+rel="canonical"\s+href="[^"]*"', f'<link rel="canonical" href="{canonical}"', html, count=1)
    html = re.sub(r'<meta\s+property="og:title"\s+content="[^"]*"', f'<meta property="og:title" content="{title}"', html, count=1)
    html = re.sub(r'<meta\s+property="og:description"\s+content="[^"]*"', f'<meta property="og:description" content="{desc}"', html, count=1)
    html = re.sub(r'<meta\s+property="og:url"\s+content="[^"]*"', f'<meta property="og:url" content="{canonical}"', html, count=1)
    html = re.sub(r'<meta\s+name="twitter:title"\s+content="[^"]*"', f'<meta name="twitter:title" content="{title}"', html, count=1)
    html = re.sub(r'<meta\s+name="twitter:description"\s+content="[^"]*"', f'<meta name="twitter:description" content="{desc}"', html, count=1)
    if extra_head:
        html = re.sub(r"</head>", f"{extra_head}\n</head>", html, count=1, flags=re.IGNORECASE)
    return html


def replace_main(html: str, new_main: str) -> str:
    return re.sub(r"<main\b[^>]*>.*?</main>", new_main, html, count=1, flags=re.DOTALL | re.IGNORECASE)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    root = Path(".")
    about_tpl = (root / "about.html").read_text(encoding="utf-8", errors="replace")

    # 1. author.html
    author_html = replace_head_meta(
        about_tpl,
        "Tejas Waghmare — Founder &amp; Author | Calculatorship",
        "Meet Tejas Waghmare, the student behind Calculatorship. Learn how articles and calculators are researched, verified, and built.",
        "https://www.calculatorship.in/author",
        extra_head=f'<script type="application/ld+json">\n{AUTHOR_SCHEMA}\n</script>',
    )
    author_html = replace_main(author_html, AUTHOR_MAIN)

    # 2. about.html
    about_html = replace_main(about_tpl, ABOUT_MAIN)

    # 3. contact.html
    contact_tpl = (root / "contact.html").read_text(encoding="utf-8", errors="replace")
    contact_html = replace_main(contact_tpl, CONTACT_MAIN)

    # 4. vercel.json: remove /author -> /about
    vercel_path = root / "vercel.json"
    vercel_data = json.loads(vercel_path.read_text(encoding="utf-8"))
    orig_len = len(vercel_data.get("redirects", []))
    vercel_data["redirects"] = [
        r for r in vercel_data.get("redirects", [])
        if r.get("source") != "/author"
    ]
    removed_redir = orig_len - len(vercel_data["redirects"])

    # 5. sitemap.xml: add /author if not present
    sitemap_path = root / "sitemap.xml"
    sitemap_text = sitemap_path.read_text(encoding="utf-8")
    added_sitemap = 0
    if "https://www.calculatorship.in/author" not in sitemap_text:
        entry = f"  <url>\n    <loc>https://www.calculatorship.in/author</loc>\n    <lastmod>{TODAY}</lastmod>\n  </url>\n"
        sitemap_text = sitemap_text.replace("</urlset>", f"{entry}</urlset>")
        added_sitemap = 1

    if not args.dry_run:
        (root / "author.html").write_text(author_html, encoding="utf-8")
        (root / "about.html").write_text(about_html, encoding="utf-8")
        (root / "contact.html").write_text(contact_html, encoding="utf-8")
        vercel_path.write_text(json.dumps(vercel_data, indent=2) + "\n", encoding="utf-8")
        json.loads(vercel_path.read_text(encoding="utf-8"))
        sitemap_path.write_text(sitemap_text, encoding="utf-8")

    mode = "DRY RUN" if args.dry_run else "APPLIED"
    print(f"[{mode}] author.html created, about.html & contact.html updated")
    print(f"[{mode}] vercel.json /author redirect removed: {removed_redir}")
    print(f"[{mode}] sitemap.xml /author added: {added_sitemap}")


if __name__ == "__main__":
    main()
