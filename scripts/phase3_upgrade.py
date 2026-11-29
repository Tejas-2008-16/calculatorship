"""
Phase 3 Deep SEO, AEO/GEO, Humanizer, AdSense Compliance & Visual Upgrade (Pages 21–30):
 21. step-up.html
 22. stock-average-calculator-guide-india.html
 23. swp-calculator.html
 24. about.html
 25. author.html
 26. blog.html
 27. calculators.html
 28. contact.html
 29. cookies.html
 30. corrections.html
"""

import json
import re

PHASE3_META = {
    "step-up.html": {
        "title": "Step-Up SIP Calculator India: Annual Top-Up Mutual Fund Math",
        "desc": "Free Step-Up SIP calculator India to estimate mutual fund wealth growth when you raise your monthly SIP by 5% to 20% every year alongside salary hikes.",
    },
    "stock-average-calculator-guide-india.html": {
        "title": "Stock Average Calculator India: Formula &amp; Examples (2026)",
        "desc": "Calculate your stock average buy price with our free stock average calculator India. See weighted average formulas, target average math, and break-even moves.",
    },
    "swp-calculator.html": {
        "title": "SWP Calculator India: Monthly Withdrawal & Corpus Longevity",
        "desc": "Free SWP calculator India to simulate monthly mutual fund withdrawals, total cash flow received, remaining portfolio balance, and FIFO capital gains tax.",
    },
    "about.html": {
        "title": "About Calculatorship: Free Indian Personal Finance Tools",
        "desc": "Learn about Calculatorship, an independent Indian personal finance project built by Tejas Waghmare offering free browser-based calculators and guides.",
    },
    "author.html": {
        "title": "Tejas Waghmare: Author Profile &amp; Creator of Calculatorship",
        "desc": "Read the author bio of Tejas Waghmare, an independent Indian student developer who builds free financial calculators and transparent math guides on Calculatorship.",
    },
    "blog.html": {
        "title": "Personal Finance Blog &amp; Guides India | Calculatorship",
        "desc": "Explore the Calculatorship blog for 110+ plain-English Indian personal finance guides covering SIP math, mutual funds, income tax slabs, PPF, EPF, and loans.",
    },
    "calculators.html": {
        "title": "Financial Calculators India: 22 Free Online Money Tools",
        "desc": "Browse all 22 free financial calculators India for investors, taxpayers, and salaried earners: SIP, PPF, EPF, NPS, Loan EMI, Gratuity, GST, and Income Tax.",
    },
    "contact.html": {
        "title": "Contact Calculatorship: Report Formula Bugs or Feedback",
        "desc": "Contact Calculatorship to report calculation errors, flag updated Indian tax slabs, or suggest new financial calculators and guides. No personal advice given.",
    },
    "cookies.html": {
        "title": "Cookie Policy: Analytics, Google AdSense &amp; Browser Storage",
        "desc": "Read the Calculatorship cookies policy explaining how browser storage, Google Analytics 4, and Google AdSense cookies work and how to opt out anytime.",
    },
    "corrections.html": {
        "title": "Corrections Policy &amp; Public Errata Log | Calculatorship",
        "desc": "Review the corrections and errata policy of Calculatorship explaining how formula bugs, regulatory rate updates, and reader feedback are logged transparently.",
    },
}

SCHEMAS_TO_INJECT = {
    "blog.html": {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage",
                "name": "Calculatorship Personal Finance Blog & Guides India",
                "url": "https://www.calculatorship.in/blog",
                "description": PHASE3_META["blog.html"]["desc"],
                "publisher": {"@type": "Organization", "name": "Calculatorship", "url": "https://www.calculatorship.in/"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.calculatorship.in/"},
                    {"@type": "ListItem", "position": 2, "name": "Blog & Guides", "item": "https://www.calculatorship.in/blog"},
                ],
            },
        ],
    },
    "calculators.html": {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "CollectionPage",
                "name": "Calculatorship Free Financial Calculators Directory India",
                "url": "https://www.calculatorship.in/calculators",
                "description": PHASE3_META["calculators.html"]["desc"],
                "publisher": {"@type": "Organization", "name": "Calculatorship", "url": "https://www.calculatorship.in/"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.calculatorship.in/"},
                    {"@type": "ListItem", "position": 2, "name": "Calculators", "item": "https://www.calculatorship.in/calculators"},
                ],
            },
        ],
    },
    "cookies.html": {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "name": "Cookie Policy — Calculatorship",
                "url": "https://www.calculatorship.in/cookies",
                "description": PHASE3_META["cookies.html"]["desc"],
                "publisher": {"@type": "Organization", "name": "Calculatorship", "url": "https://www.calculatorship.in/"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.calculatorship.in/"},
                    {"@type": "ListItem", "position": 2, "name": "Cookie Policy", "item": "https://www.calculatorship.in/cookies"},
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
        ("color:var(--brand, #2563eb)", "color:var(--emerald-dark)"),
        ("background:var(--brand, #2563eb)", "background:linear-gradient(135deg, #006B47, #009B72)"),
        ("background:#eff6ff", "background:#ECF7F2"),
        ("color:#1e40af", "color:#005236"),
    ]:
        html = html.replace(old, new)
    return html


def run_phase3():
    for fn, meta in PHASE3_META.items():
        with open(fn, "r", encoding="utf-8", errors="ignore") as f:
            html = f.read()

        html = update_meta(html, meta["title"], meta["desc"])
        html = harmonize_colors(html)

        # Inject missing JSON-LD schemas
        if fn in SCHEMAS_TO_INJECT and "application/ld+json" not in html:
            schema_tag = (
                '\n<script type="application/ld+json">\n'
                + json.dumps(SCHEMAS_TO_INJECT[fn], indent=2, ensure_ascii=False)
                + "\n</script>\n</head>"
            )
            html = html.replace("</head>", schema_tag, 1)

        # Specific page cleanups
        if fn in ("step-up.html", "swp-calculator.html"):
            html = re.sub(
                r'<span class="author-verified-badge"[^>]*>✓</span>',
                "",
                html,
            )

        if fn == "stock-average-calculator-guide-india.html":
            html = html.replace("✕", "&times;")

        if fn == "about.html":
            html = html.replace(
                '<h2 style="font-size:1.35rem; font-weight:700; margin-bottom:0.75rem;">Plain Stack, Zero Tracking</h2>',
                '<h2 style="font-size:1.35rem; font-weight:700; margin-bottom:0.75rem;">Client-Side Calculations &amp; Privacy</h2>',
            )
            html = html.replace(
                "Static HTML, clean CSS, and vanilla JavaScript run the whole site. Zero backend APIs track inputs. Nothing hits a remote database when you slide a Step-Up SIP rate across twenty years or type your exact monthly home loan EMI inside the browser window. Privacy stays yours completely.",
                "Static HTML, clean CSS, and vanilla JavaScript run every calculator locally inside your browser tab. None of the salary, loan, or SIP figures you type ever touch a remote database. Standard aggregate analytics (Google Analytics 4) and clearly separated display advertising (Google AdSense) help pay for domain and hosting costs, as detailed in our <a href=\"/privacy\">Privacy Policy</a> and <a href=\"/cookies\">Cookie Policy</a>.",
            )

        if fn == "author.html":
            html = html.replace("<span>📍 India</span>", "<span><strong>Location:</strong> Pune, India</span>")
            html = html.replace("<span>🎓 Student &amp; Self-Taught Developer</span>", "<span><strong>Role:</strong> Independent Student &amp; Web Developer</span>")
            html = html.replace("<span>✉️ <a", "<span><strong>Email:</strong> <a")

        if fn == "cookies.html":
            old_cookie_body = re.search(r"<section style=\"margin-bottom:2rem;\">.*?</section>\s*</div>", html, re.DOTALL)
            if old_cookie_body:
                new_cookie_body = """<section style="margin-bottom:2rem;">
          <h2 style="font-size:1.35rem; font-weight:700; margin-bottom:0.75rem;">1. What Cookies Are</h2>
          <p>Cookies are small text files saved by your web browser when you visit a website. They help websites remember basic interface settings, measure aggregate page performance, and serve relevant display ads without storing your personal calculator inputs on our servers.</p>
        </section>

        <section style="margin-bottom:2rem;">
          <h2 style="font-size:1.35rem; font-weight:700; margin-bottom:0.75rem;">2. Types of Cookies Used on Calculatorship</h2>
          <p>Calculatorship uses three straightforward categories of browser storage and cookies:</p>
          <ul style="line-height:1.75; padding-left:1.2rem;">
            <li><strong>Essential Interface State:</strong> Lightweight browser storage remembers navigation drawer states and basic page preferences as you move between calculators and guides. No account login is required.</li>
            <li><strong>Google Analytics 4 (Aggregate Measurement):</strong> We use Google Analytics 4 to understand which calculators and guides readers visit, device screen sizes, and page speed issues. None of the rupee amounts you type into a calculator are ever sent to analytics.</li>
            <li><strong>Google AdSense (Advertising Cookies):</strong> Third-party vendors, including Google, use cookies to serve ads based on a user's prior visits to Calculatorship or other websites. Google's use of advertising cookies enables it and its partners to serve ads to users based on their visit to this site and other sites on the internet.</li>
          </ul>
        </section>

        <section style="margin-bottom:2rem;">
          <h2 style="font-size:1.35rem; font-weight:700; margin-bottom:0.75rem;">3. Opting Out of Personalized Advertising</h2>
          <p>You can opt out of personalized advertising at any time by visiting <a href="https://adssettings.google.com" target="_blank" rel="noopener noreferrer">Google Ads Settings</a>. You can also learn how Google uses data from partner sites at <a href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener noreferrer">Google Advertising Privacy &amp; Terms</a>, or opt out of third-party vendor cookies via <a href="https://www.aboutads.info/choices/" target="_blank" rel="noopener noreferrer">aboutads.info</a>.</p>
        </section>

        <section style="margin-bottom:2rem;">
          <h2 style="font-size:1.35rem; font-weight:700; margin-bottom:0.75rem;">4. Managing or Blocking Cookies in Your Browser</h2>
          <p>You can clear or block cookies anytime inside Chrome, Safari, Firefox, or Edge settings. Every calculator on Calculatorship runs in client-side JavaScript inside your browser memory, so SIP, EMI, PPF, and Income Tax calculations continue working even if all cookies are blocked.</p>
        </section>
      </div>"""
                html = html[:old_cookie_body.start()] + new_cookie_body + html[old_cookie_body.end():]
                html = html.replace("Last updated: October 2026", "Last updated: November 2026")

        with open(fn, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print(f"Upgraded {fn}")


if __name__ == "__main__":
    run_phase3()
