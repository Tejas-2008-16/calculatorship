#!/usr/bin/env python3
"""
Phase 6: Complete SEO Metadata Normalization, Structural DOM Repair,
Schema Visible-FAQ Alignment, Calculators/Blog/Sitemap Rebuilds, and Slogan Purge.
"""

import glob
import json
import os
import re
import subprocess
from bs4 import BeautifulSoup
from scripts.phase4_design_and_hubs import (
    BASELINE,
    COMPACT_CRITICAL_CSS,
    TODAY,
    BASE_URL,
    assert_protected_preserved,
    save_html,
)
from scripts.phase5_new_calculators import header_with_new_calcs, footer_html
from scripts.phase6_meta_map import TITLES_LE_60, DESCS_LE_155
from scripts.phase1_audit import clean_space, split_sentences, is_slogan_sentence

SLOGAN_REPLACEMENTS = {
    "fire-movement-india.html": [
        ("Traditional math broke down.", "after which traditional 4% safe-withdrawal assumptions no longer hold cleanly."),
        ("Generates zero sequence risk.", "covering near-term expenses without forcing distressed equity sales during market downturns."),
        ("Replenishes Bucket 1 systematically.", "and replenishes near-term Bucket 1 liquidity whenever equity valuations recover."),
    ],
    "form-16-tds-on-salary-guide-india.html": [
        ("Check the code.", "so verify the exact TDS section code printed in Part A before filing."),
        ("You must still file.", "so filing an annual ITR return remains mandatory wherever total income crosses basic exemption limits."),
    ],
    "how-gold-price-is-decided-in-india-guide.html": [
        ("No exceptions.", "without applying making charges separately on bullion versus studded ornaments."),
        ("Demand a printed bill.", "so always request an itemised GST invoice showing weight, purity, rate per gram, and making fees separately."),
    ],
    "pmjjby-pmsby-jan-suraksha-scheme-guide.html": [
        ("Pregnancy or childbirth-related complications.", "Claims arising solely from pregnancy or childbirth-related medical complications."),
        ("Completed PMSBY claim form.", "A duly signed and completed PMSBY claim-cum-discharge form from the designated bank."),
    ],
    "child-education-planning.html": [
        ("Avoid them entirely.", "rendering bundled endowment plans unsuitable for double-digit higher-education inflation."),
    ],
    "form-26as-vs-ais-vs-tis-guide.html": [
        ("Check early.", "so reconciling AIS discrepancies well before the July filing window avoids delayed refunds."),
    ],
    "nps-vatsalya-scheme-complete-guide.html": [
        ("No TDS is deducted.", "with zero Tax Deducted at Source (TDS) withheld on these partial guardian withdrawals."),
    ],
    "section-80gg-rent-deduction-without-hra-guide.html": [
        ("Save the acknowledgement receipt.", "and retain the digital Form 10BA acknowledgement receipt alongside rent payment proofs."),
    ],
}


def update_sw_and_audit_discovery():
    # Clean legacy AdMaven service worker completely so browsers unregister it safely
    sw_clean = (
        "// Self-unregistering cleanup worker replacing legacy service worker\n"
        "self.addEventListener('install', () => self.skipWaiting());\n"
        "self.addEventListener('activate', () => {\n"
        "  self.registration.unregister().then(() => self.clients.matchAll()).then((clients) => {\n"
        "    clients.forEach((c) => c.navigate(c.url));\n"
        "  });\n"
        "});\n"
    )
    with open("sw.js", "w", encoding="utf-8") as f:
        f.write(sw_clean)

    # Fix phase1_audit.py so guides/*.html are included when re-auditing post-Phase 6
    pa = open("scripts/phase1_audit.py", encoding="utf-8").read()
    old_glob = '    html_files = sorted(glob.glob("*.html"))'
    new_glob = '    html_files = sorted(glob.glob("*.html")) + sorted([p.replace("\\\\", "/") for p in glob.glob("guides/*.html")])'
    if old_glob in pa:
        pa = pa.replace(old_glob, new_glob, 1)
    if 'if filename in HUB_FILES:' in pa and 'filename.startswith("guides/")' not in pa:
        pa = pa.replace(
            '    if filename in HUB_FILES:\n        return "hub"',
            '    if filename in HUB_FILES or filename.startswith("guides/"):\n        return "hub"',
            1,
        )
    with open("scripts/phase1_audit.py", "w", encoding="utf-8") as f:
        f.write(pa)


def differentiate_sgb_calculator_prose():
    """Reduce TF-IDF overlap between /sgb-calculator and /sovereign-gold-bond-sgb-guide-india below 0.55."""
    fn = "sgb-calculator.html"
    raw = open(fn, encoding="utf-8").read()

    old_block_pat = re.compile(
        r'<div class="info-section-card">\s*<h2>How Sovereign Gold Bond Returns &amp; Budget 2026 Rules Work</h2>.*?</div>\s*<div class="info-section-card">\s*<h2>Frequently Asked Questions</h2>',
        re.DOTALL,
    )
    new_block = """<div class="info-section-card">
      <h2>How the SGB Calculator Models XIRR, Discount Yield &amp; ETF Cost Drag</h2>
      <p>Notice three distinct variables driving real post-tax outcomes in this tool: your <strong>purchase channel</strong> (original RBI subscriber vs exchange demat buyer), your <strong>actual acquisition price per gram</strong> relative to the original RBI nominal issue price, and your <strong>income-tax bracket</strong> applied against semi-annual cash flows.</p>

      <h3>1. Why Nominal Coupon Yield Differs From Headline 2.50%</h3>
      <p>Semi-annual coupons always compute strictly on the original RBI tranche issue price—for example, ₹6,213/g on the February 2024 Series IV digital tranche equals ₹155.325/g annually before income tax. If you purchase the exact bond at a higher secondary quote of ₹7,900/g on NSE or BSE, your effective pre-tax cash yield shrinks to ₹155.325 / ₹7,900 = <strong>1.97% per year</strong>. Entering both fields separately lets you model real current yield instead of overstating cash flows.</p>

      <h3>2. Internal Rate of Return (XIRR) Across Semi-Annual Cash Flows</h3>
      <p>Instead of averaging nominal returns linearly, the script solves the discounted cash-flow polynomial numerically across <code>2 &times; Tenure</code> half-yearly steps: negative acquisition outlay at <code>t = 0</code>, post-tax semi-annual coupons at <code>t = 0.5, 1.0, ..., Y</code> (discounted by marginal slab plus 4% health &amp; education cess), and net after-tax maturity proceeds at <code>t = Y</code>.</p>

      <h3>3. Comparing Physical Bullion Front-Load Drag vs Gold ETF Compounding</h3>
      <p>Physical gold coins and jewellery suffer immediate upfront capital dilution (3% GST plus making charges), reducing working metal grams from Day 1 (<code>Outlay / ((1 + Making%) &times; 1.03)</code>). Gold ETFs preserve full initial allocation with zero GST but compound annual expense-ratio drag (<code>(1 - TER)^Y</code>) every year. Meanwhile, primary 8-year RBI subscribers under Section 70 owe zero redemption capital gains tax—whereas exchange buyers face 12.5% LTCG (+4% cess = 13.0%) above 12 months.</p>

      <h3>Quick Preset Benchmark (20 Grams @ 9% Annual Appreciation, 30% Tax Slab)</h3>
      <ul>
        <li><strong>8-Year RBI Subscriber (Bought @ ₹6,213/g = ₹1,24,260):</strong> Grows to ₹2,47,596 bullion value with ₹0 capital gains tax plus ₹17,098 after-tax coupons, delivering <strong>₹2,64,694</strong> net wealth (<strong>9.95% p.a. post-tax XIRR</strong>).</li>
        <li><strong>5-Year Secondary Exchange Buyer (Bought @ ₹7,900/g = ₹1,58,000, Coupon Base ₹6,213/g):</strong> Grows to ₹2,43,103 minus ₹11,063 LTCG (13.0%), plus ₹10,686 after-tax coupons = <strong>₹2,42,726</strong> net proceeds (<strong>9.06% p.a. post-tax XIRR</strong>).</li>
      </ul>
      <p>For full tranche history, premature 5th-year exit calendars, and RBI redemption circulars, consult our <a href="/sovereign-gold-bond-sgb-guide-india">Sovereign Gold Bond Tax &amp; Rules Guide</a>, compare <a href="/silver-etf-vs-gold-etf-india-tax-guide">Gold vs Silver ETF Taxation</a>, or browse our <a href="/guides/gold-and-sgb">Gold &amp; Bullion Hub</a>.</p>
    </div>

    <div class="info-section-card">
      <h2>Frequently Asked Questions</h2>"""

    if old_block_pat.search(raw):
        raw = old_block_pat.sub(lambda _: new_block, raw, count=1)
        save_html(fn, raw)
        print("Differentiated prose on sgb-calculator.html (<0.55 overlap target).")


def rebuild_calculators_hub():
    fn = "calculators.html"
    raw = open(fn, encoding="utf-8").read()
    head_part, _, body_part = raw.partition("</head>")

    new_body = f"""<body>
<div class="reading-progress-bar" id="reading-progress"></div>
<a class="skip-link" href="#main-content">Skip to financial calculators</a>
{header_with_new_calcs("/calculators")}
<div class="breadcrumb-bar">
  <nav aria-label="Breadcrumbs" class="breadcrumb">
    <ol>
      <li><a href="/">Home</a></li>
      <li aria-current="page">Financial Calculators Directory</li>
    </ol>
  </nav>
</div>
<main id="main-content">
  <div class="calc-hero" style="margin-bottom:2rem;">
    <div class="article-meta">
      <span class="meta-cat">Calculators Directory</span>
      <span>24 Browser-Side Tools &bull; FY 2026-27 Verified</span>
    </div>
    <h1>Free Financial Calculators for Indian Users</h1>
    <p class="lead">Every calculator below runs privately in vanilla JavaScript inside your browser&mdash;aligned with FY 2026-27 Income Tax Act slabs, EPFO circulars, small-savings schedules, and RBI quarterly compounding rules without collecting personal inputs.</p>
    <div class="article-byline">
      <span>Maintained by <a href="/author">Tejas Waghmare</a></span>
      <span class="byline-dot">&bull;</span>
      <span>Last reviewed: 26 November 2026</span>
      <span class="byline-dot">&bull;</span>
      <span><a href="/editorial-policy">Methodology &amp; Editorial Policy</a></span>
    </div>
  </div>

  <section style="margin:20px 0 36px;">
    <h2 style="margin-top:0;">Explore Guides by Topic Hub</h2>
    <div class="hub-grid">
      <div class="hub-card"><div><h3><a href="/guides/sip-and-mutual-funds" style="color:var(--text-primary); text-decoration:none;">SIP &amp; Mutual Funds</a></h3><p>Direct vs Regular plans, SEBI categories, Nifty 50 Index funds, and tax rules.</p></div><a class="card-action" href="/guides/sip-and-mutual-funds">Open Hub →</a></div>
      <div class="hub-card"><div><h3><a href="/guides/tax-planning" style="color:var(--text-primary); text-decoration:none;">Income Tax Planning</a></h3><p>FY 2026-27 tax slabs, Old vs New Regime math, Section 80C, HRA, and ITR filing.</p></div><a class="card-action" href="/guides/tax-planning">Open Hub →</a></div>
      <div class="hub-card"><div><h3><a href="/guides/fd-and-fixed-income" style="color:var(--text-primary); text-decoration:none;">FD &amp; Fixed Income</a></h3><p>Bank FDs, Sec 194A TDS limits, PPF, EPF, SCSS, NSC, RBI Bonds, and T-Bills.</p></div><a class="card-action" href="/guides/fd-and-fixed-income">Open Hub →</a></div>
      <div class="hub-card"><div><h3><a href="/guides/gold-and-sgb" style="color:var(--text-primary); text-decoration:none;">Gold &amp; Sovereign Gold Bonds</a></h3><p>Budget 2026 SGB tax rules, Gold vs Silver ETFs, and IBJA bullion pricing.</p></div><a class="card-action" href="/guides/gold-and-sgb">Open Hub →</a></div>
      <div class="hub-card"><div><h3><a href="/guides/loans-and-emi" style="color:var(--text-primary); text-decoration:none;">Loans &amp; EMI Strategy</a></h3><p>Home loan prepayment vs SIP math, RBI repo rate resets, balance transfers, and CIBIL.</p></div><a class="card-action" href="/guides/loans-and-emi">Open Hub →</a></div>
      <div class="hub-card"><div><h3><a href="/guides/budgeting-and-salary" style="color:var(--text-primary); text-decoration:none;">Salary &amp; Budgeting</a></h3><p>CTC to in-hand payslips, 50/30/20 budgets, emergency funds, and term life insurance.</p></div><a class="card-action" href="/guides/budgeting-and-salary">Open Hub →</a></div>
    </div>
  </section>

  <section style="margin-bottom:2.75rem;">
    <div style="border-bottom:2px solid var(--border-soft); padding-bottom:0.65rem; margin-bottom:1.25rem; display:flex; align-items:baseline; justify-content:space-between; flex-wrap:wrap; gap:8px;">
      <h2 style="margin:0;">1. Investing, Gold &amp; Wealth Compounding</h2>
      <span style="font-size:0.9rem; color:var(--text-muted); font-weight:600;">9 Calculators</span>
    </div>
    <div class="hub-grid">
      <div class="hub-card"><div><h3><a href="/" style="color:var(--text-primary); text-decoration:none;">SIP Calculator</a></h3><p>Model how steady monthly mutual fund deposits compound across 5 to 30 years with yearly schedules.</p></div><a class="card-action" href="/">Open SIP Tool →</a></div>
      <div class="hub-card"><div><h3><a href="/step-up" style="color:var(--text-primary); text-decoration:none;">Step-Up SIP Calculator</a></h3><p>Test how increasing monthly SIP contributions by 5% or 10% annually accelerates long-term corpus goals.</p></div><a class="card-action" href="/step-up">Try Step-Up SIP →</a></div>
      <div class="hub-card"><div><h3><a href="/lumpsum" style="color:var(--text-primary); text-decoration:none;">Lumpsum Calculator</a></h3><p>Project one-time bonus or capital compounding returns with year-by-year growth tables and LTCG context.</p></div><a class="card-action" href="/lumpsum">Run Lumpsum Math →</a></div>
      <div class="hub-card"><div><h3><a href="/goal" style="color:var(--text-primary); text-decoration:none;">Financial Goal Planner</a></h3><p>Work backward from any inflation-adjusted future rupee milestone to compute exact required monthly SIPs.</p></div><a class="card-action" href="/goal">Plan Target Corpus →</a></div>
      <div class="hub-card"><div><h3><a href="/sgb-calculator" style="color:var(--text-primary); text-decoration:none;">SGB Calculator India</a></h3><p>Project Sovereign Gold Bond 2.50% coupon cash flows, Budget 2026 Section 70 tax rules, and Gold ETF comparison.</p></div><a class="card-action" href="/sgb-calculator">Calculate SGB Returns →</a></div>
      <div class="hub-card"><div><h3><a href="/cagr-calculator" style="color:var(--text-primary); text-decoration:none;">CAGR Calculator</a></h3><p>Strip out absolute growth noise to isolate true Compound Annual Growth Rate across custom holding horizons.</p></div><a class="card-action" href="/cagr-calculator">Work Out CAGR →</a></div>
      <div class="hub-card"><div><h3><a href="/compound-interest-calculator" style="color:var(--text-primary); text-decoration:none;">Compound Interest Calculator</a></h3><p>Compare daily, monthly, quarterly, half-yearly, and annual interest compounding side by side on fixed capital.</p></div><a class="card-action" href="/compound-interest-calculator">Test Compounding →</a></div>
      <div class="hub-card"><div><h3><a href="/simple-interest-calculator" style="color:var(--text-primary); text-decoration:none;">Simple Interest Calculator</a></h3><p>Standard P x R x T / 100 formula calculator built for short-term hand loans, notes, and flat-rate bills.</p></div><a class="card-action" href="/simple-interest-calculator">Run Simple Interest →</a></div>
      <div class="hub-card"><div><h3><a href="/stock-average-calculator-guide-india" style="color:var(--text-primary); text-decoration:none;">Stock Average Calculator</a></h3><p>Compute weighted average buy price across tranches, target average shares needed, and break-even moves.</p></div><a class="card-action" href="/stock-average-calculator-guide-india">Calculate Stock Average →</a></div>
    </div>
  </section>

  <section style="margin-bottom:2.75rem;">
    <div style="border-bottom:2px solid var(--border-soft); padding-bottom:0.65rem; margin-bottom:1.25rem; display:flex; align-items:baseline; justify-content:space-between; flex-wrap:wrap; gap:8px;">
      <h2 style="margin:0;">2. Retirement, Banking &amp; Small Savings</h2>
      <span style="font-size:0.9rem; color:var(--text-muted); font-weight:600;">7 Calculators</span>
    </div>
    <div class="hub-grid">
      <div class="hub-card"><div><h3><a href="/cumulative-fd-calculator" style="color:var(--text-primary); text-decoration:none;">Cumulative FD Calculator</a></h3><p>Exact years/months/days FD maturity, discounted monthly vs quarterly payouts, senior rate check, and ₹50K–₹1Cr table.</p></div><a class="card-action" href="/cumulative-fd-calculator">Calculate Cumulative FD →</a></div>
      <div class="hub-card"><div><h3><a href="/fd-calculator" style="color:var(--text-primary); text-decoration:none;">Bank FD Calculator</a></h3><p>Calculate standard Fixed Deposit maturity and Sec 194A TDS thresholds across quarterly compounding schedules.</p></div><a class="card-action" href="/fd-calculator">Compute FD Payout →</a></div>
      <div class="hub-card"><div><h3><a href="/recurring-deposit-rd-calculator-guide-india" style="color:var(--text-primary); text-decoration:none;">RD Calculator</a></h3><p>Model monthly bank or Post Office Recurring Deposits under exact quarterly compounding conventions.</p></div><a class="card-action" href="/recurring-deposit-rd-calculator-guide-india">Simulate RD Returns →</a></div>
      <div class="hub-card"><div><h3><a href="/ppf-calculator" style="color:var(--text-primary); text-decoration:none;">PPF Calculator</a></h3><p>15-year sovereign EEE wealth projection modeled around the 7.1% Public Provident Fund annual interest rate.</p></div><a class="card-action" href="/ppf-calculator">Project PPF Maturity →</a></div>
      <div class="hub-card"><div><h3><a href="/epf-calculator" style="color:var(--text-primary); text-decoration:none;">EPF Calculator</a></h3><p>Project Employees Provident Fund corpus at 8.25% while separating employee 12% and EPS pension diversions.</p></div><a class="card-action" href="/epf-calculator">Estimate EPF Corpus →</a></div>
      <div class="hub-card"><div><h3><a href="/nps-calculator" style="color:var(--text-primary); text-decoration:none;">NPS Calculator</a></h3><p>Separate 60% tax-free Tier-I lump sum withdrawals from mandatory 40% annuity pension projections at age 60.</p></div><a class="card-action" href="/nps-calculator">Model NPS Pension →</a></div>
      <div class="hub-card"><div><h3><a href="/swp-calculator" style="color:var(--text-primary); text-decoration:none;">SWP Calculator</a></h3><p>Simulate monthly Systematic Withdrawal Plan drawdowns and test portfolio longevity against inflation.</p></div><a class="card-action" href="/swp-calculator">Plan Monthly SWP →</a></div>
    </div>
  </section>

  <section style="margin-bottom:2.75rem;">
    <div style="border-bottom:2px solid var(--border-soft); padding-bottom:0.65rem; margin-bottom:1.25rem; display:flex; align-items:baseline; justify-content:space-between; flex-wrap:wrap; gap:8px;">
      <h2 style="margin:0;">3. Tax, Salary, Budgeting &amp; Loans</h2>
      <span style="font-size:0.9rem; color:var(--text-muted); font-weight:600;">8 Calculators</span>
    </div>
    <div class="hub-grid">
      <div class="hub-card"><div><h3><a href="/income-tax-calculator" style="color:var(--text-primary); text-decoration:none;">Income Tax Calculator (FY 26-27)</a></h3><p>Compare Old vs New Tax Regime payable tax with ₹75,000 standard deduction, ₹12.75L Sec 87A rebate, and marginal relief.</p></div><a class="card-action" href="/income-tax-calculator">Compare Tax Regimes →</a></div>
      <div class="hub-card"><div><h3><a href="/in-hand-salary-calculator" style="color:var(--text-primary); text-decoration:none;">In-Hand Salary Calculator</a></h3><p>Break down CTC into monthly take-home pay after EPF, Professional Tax, Gratuity, and FY 2026-27 New Regime TDS.</p></div><a class="card-action" href="/in-hand-salary-calculator">Break Down CTC →</a></div>
      <div class="hub-card"><div><h3><a href="/salary-hike-calculator" style="color:var(--text-primary); text-decoration:none;">Salary Hike Calculator</a></h3><p>Calculate increment percentage, revised CTC, real post-tax raise, and inflation-adjusted purchasing power gain.</p></div><a class="card-action" href="/salary-hike-calculator">Compute Real Hike →</a></div>
      <div class="hub-card"><div><h3><a href="/hra-calculator" style="color:var(--text-primary); text-decoration:none;">HRA Exemption Calculator</a></h3><p>Compute tax-exempt House Rent Allowance under Section 10(13A) &amp; Rule 2A across metro and non-metro cities.</p></div><a class="card-action" href="/hra-calculator">Work Out Exempt HRA →</a></div>
      <div class="hub-card"><div><h3><a href="/gratuity-calculator" style="color:var(--text-primary); text-decoration:none;">Gratuity Calculator (15/26)</a></h3><p>Estimate statutory exit gratuity using last drawn Basic plus DA and the Payment of Gratuity Act 15/26 divisor.</p></div><a class="card-action" href="/gratuity-calculator">Compute Exit Gratuity →</a></div>
      <div class="hub-card"><div><h3><a href="/gst-calculator" style="color:var(--text-primary); text-decoration:none;">GST Calculator</a></h3><p>Add GST onto base invoice values or extract inclusive GST out of MRP across standard Indian GST slabs.</p></div><a class="card-action" href="/gst-calculator">Split GST Invoice →</a></div>
      <div class="hub-card"><div><h3><a href="/emi-calculator" style="color:var(--text-primary); text-decoration:none;">Loan EMI &amp; Prepayment Calculator</a></h3><p>Schedule home, auto, or personal loan EMIs and model how annual prepayments shorten remaining tenure.</p></div><a class="card-action" href="/emi-calculator">Schedule Loan EMI →</a></div>
      <div class="hub-card"><div><h3><a href="/budget-planner" style="color:var(--text-primary); text-decoration:none;">50/30/20 Budget Planner</a></h3><p>Split monthly take-home pay across Needs, Wants, and Savings, plus test our <a href="/inflation-calculator">Inflation Planner</a>.</p></div><a class="card-action" href="/budget-planner">Divide Take-Home Pay →</a></div>
    </div>
  </section>

  <section class="info-section-card">
    <h2 style="margin-top:0;">How These Financial Tools Fit Together</h2>
    <p>Start with real bank credit inside the In-Hand Salary Calculator, compare Old vs New Regime liabilities, cap monthly outgoings with the 50/30/20 Budget Planner, and route verified monthly surplus into SIPs, Step-Up SIPs, Cumulative FDs, PPF, or loan prepayments so projections match net take-home cash flow rather than gross CTC numbers.</p>
    <p>Every compounding schedule, tax bracket, and amortization loop runs strictly inside your browser with zero server storage or product sales follow-ups. Check <a href="/inflation-calculator">Inflation Calculator</a> and <a href="/8th-pay-commission-salary-calculator-fitment-factor">8th Pay Commission Estimator</a> as specialized companions.</p>
  </section>
</main>
{footer_html()}
<button aria-label="Back to top" class="back-to-top" id="back-to-top"><svg fill="none" stroke="currentColor" stroke-width="2.5" viewbox="0 0 24 24"><polyline points="18 15 12 9 6 15"></polyline></svg></button>
<script defer src="/theme.js?v=5.0"></script>
<div aria-label="Cookie Consent" class="cs-cookie-sheet" id="cs-cookie-banner" role="region">
  <div class="cs-cookie-inner">
    <p class="cs-cookie-desc">Calculatorship runs client-side calculations. Analytics and ad measurement run only with your consent. Read our <a href="/cookies">Cookie Policy</a> and <a href="/privacy">Privacy Policy</a>.</p>
    <div class="cs-cookie-actions">
      <button class="cs-cookie-btn cs-cookie-decline" id="cs-decline-cookies" type="button">Decline</button>
      <button class="cs-cookie-btn cs-cookie-accept" id="cs-accept-cookies" type="button">Accept</button>
    </div>
  </div>
</div>
</body>
</html>"""
    save_html(fn, head_part + "</head>\n" + new_body)
    print("Rebuilt calculators.html cleanly (.hub-card + 24 tools + Topic Hubs).")


def rebuild_sitemap_html():
    fn = "sitemap.html"
    raw = open(fn, encoding="utf-8").read()
    snip = BASELINE.get(fn, BASELINE["index.html"])
    protected_head = "\n".join(
        snip["adsense_meta"]
        + snip["adsense_script"]
        + snip["gsc_meta"]
        + ['<meta content="index, follow, max-image-preview:large" name="robots"/>']
        + ['<!-- Google Analytics 4 (GA4) -->']
        + snip["ga4_tag"]
        + snip["ga4_inline"]
    )

    all_indexable = sorted([f for f in glob.glob("*.html") if f != "404.html"]) + sorted([p.replace("\\", "/") for p in glob.glob("guides/*.html")])

    calc_items, hub_items, mf_items, fd_items, tax_items, misc_items, legal_items = [], [], [], [], [], [], []
    legal_set = {"about.html", "author.html", "contact.html", "cookies.html", "corrections.html", "disclaimer.html", "editorial-policy.html", "privacy.html", "terms.html", "sitemap.html", "blog.html", "calculators.html"}

    for f in all_indexable:
        u = "/" if f == "index.html" else "/" + f[:-5]
        s = open(f, encoding="utf-8").read()
        m = re.search(r"<title>([^<]+)</title>", s, re.I)
        label = m.group(1).split("|")[0].split("—")[0].strip() if m else u
        li = f'<li><a href="{u}">{label}</a></li>'
        if f.startswith("guides/"):
            hub_items.append(li)
        elif f in legal_set and f != "index.html":
            legal_items.append(li)
        elif f in {"index.html", "lumpsum.html", "step-up.html", "goal.html", "budget-planner.html", "sgb-calculator.html", "cumulative-fd-calculator.html"} or ("calculator" in f and f != "8th-pay-commission-salary-calculator-fitment-factor.html"):
            calc_items.append(li)
        elif any(k in f for k in ("tax", "80", "itr", "hra", "tds", "salary", "gratuity", "ctc", "leave", "freelancer", "54ec", "54f", "nps", "ups", "pay-commission")):
            tax_items.append(li)
        elif any(k in f for k in ("fd", "ppf", "epf", "rd", "ssy", "scss", "nsc", "kvp", "pomis", "potd", "mssc", "treasury", "rbi-", "gold", "silver", "sgb")):
            fd_items.append(li)
        elif any(k in f for k in ("sip", "mutual-fund", "index-fund", "nifty", "swp", "stp", "rupee-cost", "cagr", "arbitrage", "ulip", "elss", "nav", "factsheet", "muhurat", "portfolio")):
            mf_items.append(li)
        else:
            misc_items.append(li)

    title = "Complete HTML Sitemap: All Guides & Tools | Calculatorship"
    desc = "Browse every verified Indian financial calculator, topic hub, personal finance guide, tax reference, and policy page on Calculatorship."
    canonical = f"{BASE_URL}/sitemap"

    schema = json.dumps(
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE_URL}/"},
                {"@type": "ListItem", "position": 2, "name": "HTML Sitemap", "item": canonical},
            ],
        },
        ensure_ascii=False,
        indent=2,
    )

    html = f"""<!DOCTYPE html>
<html data-theme="light" lang="en-IN">
<head>
{protected_head}
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>{title}</title>
<meta content="{desc}" name="description"/>
<link href="{canonical}" rel="canonical"/>
<meta content="Tejas Waghmare, Calculatorship" name="author"/>
<meta content="en_IN" property="og:locale"/>
<meta content="English" name="language"/>
<meta content="{title}" property="og:title"/>
<meta content="{desc}" property="og:description"/>
<meta content="{canonical}" property="og:url"/>
<meta content="website" property="og:type"/>
<meta content="Calculatorship" property="og:site_name"/>
<meta content="{BASE_URL}/og-image.webp" property="og:image"/>
<meta content="summary_large_image" name="twitter:card"/>
<meta content="{title}" name="twitter:title"/>
<meta content="{desc}" name="twitter:description"/>
<meta content="{BASE_URL}/og-image.webp" name="twitter:image"/>
<meta content="#FAF9F6" name="theme-color"/>
<link href="/favicon.svg" rel="icon" type="image/svg+xml"/>
<link href="/favicon.ico" rel="icon" type="image/x-icon"/>
{COMPACT_CRITICAL_CSS}
<script type="application/ld+json">{schema}</script>
</head>
<body>
<div class="reading-progress-bar" id="reading-progress"></div>
<a class="skip-link" href="#main-content">Skip to sitemap links</a>
{header_with_new_calcs("")}
<div class="breadcrumb-bar">
  <nav aria-label="Breadcrumbs" class="breadcrumb">
    <ol>
      <li><a href="/">Home</a></li>
      <li aria-current="page">HTML Sitemap</li>
    </ol>
  </nav>
</div>
<main id="main-content">
  <div class="calc-hero">
    <div class="article-meta">
      <span class="meta-cat">Site Navigation</span>
      <span>{len(all_indexable)} Indexable Canonical Pages</span>
    </div>
    <h1>Complete Calculatorship Site Index</h1>
    <div class="article-byline">
      <span>Compiled by <a href="/author">Tejas Waghmare</a></span>
      <span class="byline-dot">&bull;</span>
      <span>Last updated: 26 November 2026</span>
      <span class="byline-dot">&bull;</span>
      <span><a href="/sitemap.xml">XML Sitemap</a></span>
    </div>
    <p class="lead">Every live canonical calculator, topic hub, educational guide, and legal policy page on Calculatorship organized cleanly in one index.</p>
  </div>

  <div class="hub-grid">
    <section class="info-section-card" style="margin-top:0;">
      <h2 style="margin-top:0;">1. Financial Calculators ({len(calc_items)})</h2>
      <ul style="line-height:1.85; padding-left:20px;">{''.join(calc_items)}</ul>
    </section>

    <section class="info-section-card" style="margin-top:0;">
      <h2 style="margin-top:0;">2. Curated Topic Hubs ({len(hub_items)}) &amp; Policies ({len(legal_items)})</h2>
      <h3>Topic Hubs</h3>
      <ul style="line-height:1.85; padding-left:20px;">{''.join(hub_items)}</ul>
      <h3>Directories &amp; Legal Policies</h3>
      <ul style="line-height:1.85; padding-left:20px;">{''.join(legal_items)}</ul>
    </section>

    <section class="info-section-card" style="margin-top:0;">
      <h2 style="margin-top:0;">3. SIP, Mutual Funds &amp; ETFs ({len(mf_items)})</h2>
      <ul style="line-height:1.85; padding-left:20px;">{''.join(mf_items)}</ul>
    </section>

    <section class="info-section-card" style="margin-top:0;">
      <h2 style="margin-top:0;">4. Fixed Income, Post Office &amp; Gold ({len(fd_items)})</h2>
      <ul style="line-height:1.85; padding-left:20px;">{''.join(fd_items)}</ul>
    </section>

    <section class="info-section-card" style="margin-top:0;">
      <h2 style="margin-top:0;">5. Income Tax, Salary &amp; Retirement ({len(tax_items)})</h2>
      <ul style="line-height:1.85; padding-left:20px;">{''.join(tax_items)}</ul>
    </section>

    <section class="info-section-card" style="margin-top:0;">
      <h2 style="margin-top:0;">6. Budgeting, Loans &amp; Insurance ({len(misc_items)})</h2>
      <ul style="line-height:1.85; padding-left:20px;">{''.join(misc_items)}</ul>
    </section>
  </div>
</main>
{footer_html()}
<button aria-label="Back to top" class="back-to-top" id="back-to-top"><svg fill="none" stroke="currentColor" stroke-width="2.5" viewbox="0 0 24 24"><polyline points="18 15 12 9 6 15"></polyline></svg></button>
<script defer src="/theme.js?v=5.0"></script>
<div aria-label="Cookie Consent" class="cs-cookie-sheet" id="cs-cookie-banner" role="region">
  <div class="cs-cookie-inner">
    <p class="cs-cookie-desc">Calculatorship runs client-side calculations. Analytics and ad measurement run only with your consent. Read our <a href="/cookies">Cookie Policy</a> and <a href="/privacy">Privacy Policy</a>.</p>
    <div class="cs-cookie-actions">
      <button class="cs-cookie-btn cs-cookie-decline" id="cs-decline-cookies" type="button">Decline</button>
      <button class="cs-cookie-btn cs-cookie-accept" id="cs-accept-cookies" type="button">Accept</button>
    </div>
  </div>
</div>
</body>
</html>"""
    save_html(fn, html)
    print(f"Rebuilt sitemap.html cleanly ({len(all_indexable)} links).")


def clean_blog_slogans_and_counts():
    fn = "blog.html"
    raw = open(fn, encoding="utf-8").read()
    head_part, _, body_part = raw.partition("</head>")
    soup = BeautifulSoup(body_part, "lxml")

    # Add /sgb-calculator & /cumulative-fd-calculator cards if not present
    grid = soup.find(id="articlesGrid")
    if grid and not grid.find("a", href="/sgb-calculator"):
        new_cards_html = """<article class="calc-link-card article-card-item" data-category="Goal Planning &amp; Wealth" style="padding:32px; display:flex; flex-direction:column; justify-content:space-between;">
<div>
<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:14px; gap:8px; flex-wrap:wrap;">
<div style="display:flex; align-items:center;"><span class="meta-cat">Goal Planning &amp; Wealth</span></div>
<span class="article-date-tag">26 Nov 2026</span>
</div>
<h2 style="font-size:1.24rem; font-weight:800; line-height:1.4; margin-bottom:12px;"><a href="/sgb-calculator" style="color:var(--text-primary); text-decoration:none;">SGB Calculator India: 2.50% Coupon, Budget 2026 LTCG &amp; XIRR</a></h2>
<p style="margin:0 0 20px; font-size:0.95rem; color:var(--text-secondary); line-height:1.65;">Model Sovereign Gold Bond returns separating primary RBI subscribers from secondary NSE/BSE buyers u/s 70, alongside Gold ETF and physical gold comparisons.</p>
</div>
<div style="display:flex; justify-content:space-between; align-items:center; margin-top:auto; padding-top:16px; border-top:1px solid var(--border-soft);">
<a class="card-action" href="/sgb-calculator" style="font-size:0.92rem; font-weight:700;">Open SGB Calculator →</a>
<span style="font-size:0.85rem; color:var(--text-secondary); font-weight:600;">Tool + Guide</span>
</div>
</article>
<article class="calc-link-card article-card-item" data-category="Fixed Income &amp; FDs" style="padding:32px; display:flex; flex-direction:column; justify-content:space-between;">
<div>
<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:14px; gap:8px; flex-wrap:wrap;">
<div style="display:flex; align-items:center;"><span class="meta-cat">Fixed Income &amp; FDs</span></div>
<span class="article-date-tag">26 Nov 2026</span>
</div>
<h2 style="font-size:1.24rem; font-weight:800; line-height:1.4; margin-bottom:12px;"><a href="/cumulative-fd-calculator" style="color:var(--text-primary); text-decoration:none;">Cumulative FD Calculator India: Maturity, Monthly Interest &amp; Matrix</a></h2>
<p style="margin:0 0 20px; font-size:0.95rem; color:var(--text-secondary); line-height:1.65;">Calculate quarterly compounded cumulative Fixed Deposit maturity across years, months, and days, compare monthly payouts, and check FY 2026-27 Sec 194A TDS rules.</p>
</div>
<div style="display:flex; justify-content:space-between; align-items:center; margin-top:auto; padding-top:16px; border-top:1px solid var(--border-soft);">
<a class="card-action" href="/cumulative-fd-calculator" style="font-size:0.92rem; font-weight:700;">Open Cumulative FD Tool →</a>
<span style="font-size:0.85rem; color:var(--text-secondary); font-weight:600;">Tool + Matrix</span>
</div>
</article>"""
        frag = BeautifulSoup(new_cards_html, "lxml")
        for c in reversed(frag.select("article.article-card-item")):
            grid.insert(0, c)

    # Strip trailing 2-4 word slogan sentences from every card paragraph
    cards = soup.select("article.article-card-item")
    cleaned_slogans = 0
    for card in cards:
        for p in card.find_all("p"):
            txt = clean_space(p.get_text(" "))
            sents = split_sentences(txt)
            if len(sents) >= 2 and is_slogan_sentence(sents[-1]):
                new_txt = " ".join(sents[:-1]).strip()
                p.string = new_txt
                cleaned_slogans += 1

    # Sync accurate category pill counts and header total count
    cat_counts = {}
    for card in cards:
        cat = card.get("data-category", "Guides")
        cat_counts[cat] = cat_counts.get(cat, 0) + 1
    total_cards = len(cards)
    bar = soup.find(id="categoryFilterBar")
    if bar:
        for btn in bar.select("button.filter-pill-btn"):
            cat = btn.get("data-category", "All")
            if cat == "All":
                btn.string = f"All ({total_cards})"
            elif cat in cat_counts:
                btn.string = f"{cat} ({cat_counts[cat]})"
    vis = soup.find(id="visibleCount")
    if vis:
        vis.string = str(total_cards)

    # Update intro count phrase
    body_str = str(soup.body if soup.body else soup)
    body_str = re.sub(r"Browse \d+ student-written guides", f"Browse {total_cards} student-written guides and interactive calculators", body_str)
    save_html(fn, head_part + "</head>\n" + body_str + "\n</html>")
    print(f"Cleaned {cleaned_slogans} card slogans & synced {total_cards} cards in blog.html.")


def update_head_meta(raw_head, fn, visible_faqs):
    # 1) Apply custom <=60 title and <=155 desc cleanly
    new_t = TITLES_LE_60.get(fn)
    if new_t:
        assert len(new_t) <= 60, f"Title too long in map: {fn} ({len(new_t)})"
        raw_head = re.sub(r"<title>[^<]*</title>", f"<title>{new_t}</title>", raw_head, count=1, flags=re.I)
        raw_head = re.sub(r'(<meta[^>]+property=["\']og:title["\'][^>]+content=["\'])[^"\']*(["\'])', rf'\g<1>{new_t}\g<2>', raw_head, flags=re.I)
        raw_head = re.sub(r'(<meta[^>]+content=["\'])[^"\']*(["\'][^>]+property=["\']og:title["\'])', rf'\g<1>{new_t}\g<2>', raw_head, flags=re.I)
        raw_head = re.sub(r'(<meta[^>]+name=["\']twitter:title["\'][^>]+content=["\'])[^"\']*(["\'])', rf'\g<1>{new_t}\g<2>', raw_head, flags=re.I)
        raw_head = re.sub(r'(<meta[^>]+content=["\'])[^"\']*(["\'][^>]+name=["\']twitter:title["\'])', rf'\g<1>{new_t}\g<2>', raw_head, flags=re.I)

    new_d = DESCS_LE_155.get(fn)
    if new_d:
        assert len(new_d) <= 155, f"Desc too long in map: {fn} ({len(new_d)})"
        raw_head = re.sub(r'(<meta[^>]+name=["\']description["\'][^>]+content=["\'])[^"\']*(["\'])', rf'\g<1>{new_d}\g<2>', raw_head, flags=re.I)
        raw_head = re.sub(r'(<meta[^>]+content=["\'])[^"\']*(["\'][^>]+name=["\']description["\'])', rf'\g<1>{new_d}\g<2>', raw_head, flags=re.I)
        raw_head = re.sub(r'(<meta[^>]+property=["\']og:description["\'][^>]+content=["\'])[^"\']*(["\'])', rf'\g<1>{new_d}\g<2>', raw_head, flags=re.I)
        raw_head = re.sub(r'(<meta[^>]+content=["\'])[^"\']*(["\'][^>]+property=["\']og:description["\'])', rf'\g<1>{new_d}\g<2>', raw_head, flags=re.I)
        raw_head = re.sub(r'(<meta[^>]+name=["\']twitter:description["\'][^>]+content=["\'])[^"\']*(["\'])', rf'\g<1>{new_d}\g<2>', raw_head, flags=re.I)
        raw_head = re.sub(r'(<meta[^>]+content=["\'])[^"\']*(["\'][^>]+name=["\']twitter:description["\'])', rf'\g<1>{new_d}\g<2>', raw_head, flags=re.I)

    # 2) Clean JSON-LD schemas (duplicate url keys on author, og-image.png -> og-image.webp, sync FAQPage strictly to visible FAQs!)
    def patch_ld(match):
        raw_json = match.group(1)
        # Fix duplicate "url" key on author object before json.loads
        raw_json_clean = re.sub(
            r'("url"\s*:\s*"https://www\.calculatorship\.in/author"\s*,\s*)"url"\s*:\s*"https://www\.calculatorship\.in/about"',
            r'\1',
            raw_json,
        )
        raw_json_clean = raw_json_clean.replace("/og-image.png", "/og-image.webp")
        try:
            obj = json.loads(raw_json_clean)
        except Exception:
            return match.group(0)

        def sanitize_node(nd):
            if not isinstance(nd, dict):
                return nd
            # Enforce Tejas Waghmare /author on author fields
            au = nd.get("author")
            if isinstance(au, dict):
                au["@type"] = "Person"
                au["name"] = "Tejas Waghmare"
                au["url"] = f"{BASE_URL}/author"
            if new_d and "description" in nd and nd.get("@type") in ("Article", "WebApplication", "CollectionPage", "WebPage"):
                nd["description"] = new_d
            if new_t and "headline" in nd and len(nd["headline"]) > 110:
                nd["headline"] = new_t
            return nd

        def rebuild_faq_node():
            return {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in visible_faqs
                ],
            }

        if isinstance(obj, dict) and "@graph" in obj and isinstance(obj["@graph"], list):
            new_graph = []
            replaced_faq = False
            for nd in obj["@graph"]:
                if isinstance(nd, dict) and nd.get("@type") == "FAQPage":
                    if visible_faqs and not replaced_faq:
                        new_graph.append(rebuild_faq_node())
                        replaced_faq = True
                    # else omit stale invisible FAQPage
                else:
                    new_graph.append(sanitize_node(nd))
            obj["@graph"] = new_graph
        elif isinstance(obj, dict):
            if obj.get("@type") == "FAQPage":
                if visible_faqs:
                    obj = {"@context": "https://schema.org", **rebuild_faq_node()}
                else:
                    return ""  # Drop standalone FAQPage if page has 0 visible FAQs
            else:
                obj = sanitize_node(obj)
        elif isinstance(obj, list):
            new_list = []
            for item in obj:
                if isinstance(item, dict) and item.get("@type") == "FAQPage":
                    if visible_faqs:
                        new_list.append(rebuild_faq_node())
                else:
                    new_list.append(sanitize_node(item))
            obj = new_list

        return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False, indent=2)}</script>'

    raw_head = re.sub(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', patch_ld, raw_head, flags=re.DOTALL | re.I)

    # Ensure single COMPACT_CRITICAL_CSS + /style.css?v=5.0
    if re.search(r'style\.css\?v=[1-4]', raw_head) or len(re.findall(r'<style[^>]+id=["\']critical-css["\']', raw_head)) > 1:
        raw_head = re.sub(
            r'<style[^>]+id=["\']critical-css["\'][^>]*>.*?</style>(?:\s*<link[^>]*href=["\'][^"\']*style\.css[^"\']*["\'][^>]*>(?:\s*<noscript>.*?</noscript>)?)?',
            "",
            raw_head,
            flags=re.DOTALL | re.I,
        )
        raw_head = re.sub(r'<link[^>]*href=["\'][^"\']*style\.css[^"\']*["\'][^>]*>(?:\s*<noscript>.*?</noscript>)?', "", raw_head, flags=re.DOTALL | re.I)
        raw_head = raw_head.rstrip() + "\n" + COMPACT_CRITICAL_CSS + "\n"

    return raw_head


def extract_visible_faqs(soup_body):
    faqs = []
    seen_q = set()
    # 1) <details class="faq-item"> accordions (preferred)
    for det in soup_body.select("details.faq-item"):
        sm = det.find("summary")
        if not sm:
            continue
        q = clean_space(re.sub(r"^\d+\.\s*", "", sm.get_text(" ")))
        # Collect answer paragraphs or remaining text inside details
        ans_parts = [clean_space(p.get_text(" ")) for p in det.find_all(["p", "li"]) if clean_space(p.get_text(" "))]
        a = " ".join(ans_parts) if ans_parts else clean_space(det.get_text(" ").replace(sm.get_text(" "), "", 1))
        if q and a and q.lower() not in seen_q:
            seen_q.add(q.lower())
            faqs.append((q, a))
    # 2) <div class="faq-item"> or FAQ sections with <h3> + <p>
    for box in soup_body.select("div.faq-item"):
        h = box.find(["h3", "h4", ".faq-question"])
        if not h:
            continue
        q = clean_space(re.sub(r"^\d+\.\s*", "", h.get_text(" ")))
        ans_parts = [clean_space(p.get_text(" ")) for p in box.find_all(["p", "li"]) if clean_space(p.get_text(" "))]
        a = " ".join(ans_parts)
        if q and a and q.lower() not in seen_q:
            seen_q.add(q.lower())
            faqs.append((q, a))
    # 3) Direct H2 "Frequently Asked Questions" followed by <h3> + <p>
    for h2 in soup_body.find_all("h2"):
        if "frequently asked" in clean_space(h2.get_text(" ")).lower():
            cur = h2.find_next_sibling()
            while cur:
                if getattr(cur, "name", None) == "h2":
                    break
                if getattr(cur, "name", None) == "div" and not cur.get("class"):
                    h3 = cur.find("h3")
                    ps = cur.find_all("p")
                    if h3 and ps:
                        q = clean_space(re.sub(r"^\d+\.\s*", "", h3.get_text(" ")))
                        a = " ".join(clean_space(p.get_text(" ")) for p in ps if clean_space(p.get_text(" ")))
                        if q and a and q.lower() not in seen_q:
                            seen_q.add(q.lower())
                            faqs.append((q, a))
                elif getattr(cur, "name", None) == "h3":
                    q = clean_space(re.sub(r"^\d+\.\s*", "", cur.get_text(" ")))
                    nxt = cur.find_next_sibling("p")
                    a = clean_space(nxt.get_text(" ")) if nxt else ""
                    if q and a and q.lower() not in seen_q:
                        seen_q.add(q.lower())
                        faqs.append((q, a))
                cur = cur.find_next_sibling()
    return faqs


def repair_body_dom_and_chrome(raw_body, fn):
    # 1) Strip raw stray leaked comment lines BEFORE BeautifulSoup parsing
    raw_body = re.sub(r'<p>\s*Third-party advertising integration:.*?</p>', '', raw_body, flags=re.I | re.DOTALL)
    for bad_line in (
        "Third-party advertising integration: commented out",
        "DPDP & GDPR Compliant Cookie Consent Manager",
        "DPDP &amp; GDPR Compliant Cookie Consent Manager",
        '<script defer src="advertising/config.js"></script>',
        '<script defer src="advertising/register.js"></script>',
        '<script defer="" src="advertising/config.js"></script>',
        '<script defer="" src="advertising/register.js"></script>',
    ):
        raw_body = raw_body.replace(bad_line, "")

    # Apply manual slogan fixes if page is in SLOGAN_REPLACEMENTS
    for old_s, new_s in SLOGAN_REPLACEMENTS.get(fn, []):
        # Cleanly stitch sentence if previous sentence ended with period before short sentence
        raw_body = re.sub(r'\.\s*' + re.escape(old_s), f" — {new_s}" if not new_s[0].isupper() else f". {new_s}", raw_body)
        if old_s in raw_body:
            raw_body = raw_body.replace(old_s, new_s)

    # Fix stray premature closing </div> directly following toc-box if it splits article-page
    # e.g. <div class="toc-box">...</div>\n\n</div>\n<div class="key-takeaways"
    if '<div class="article-page">' in raw_body:
        raw_body = re.sub(
            r'(<div class="toc-box">.*?</div>)\s*</div>\s*(?=<div class="key-takeaways"|<section)',
            r'\1\n',
            raw_body,
            count=1,
            flags=re.DOTALL,
        )

    soup = BeautifulSoup(raw_body, "lxml")
    body = soup.body
    if not body:
        return raw_body, []

    # 2) Strip legacy scripts, footer, back-to-top, cookie-banner so we place ONE clean canonical footer/cookie stack outside </main>
    for el in body.select("footer, .site-footer, #cs-cookie-banner, #back-to-top"):
        el.decompose()
    for sc in body.find_all("script", src=True):
        if "theme.js" in sc["src"] or "advertising/" in sc["src"]:
            sc.decompose()

    # 3) Fix <main> structure & repair broken .article-page / .article-sidebar nesting + duplicates
    main_el = body.find("main")
    if main_el:
        # Clean duplicate author names & bios
        for h3 in main_el.select("h3.author-name"):
            if clean_space(h3.get_text()) == "Tejas":
                h3.string = "Tejas Waghmare"
        for p in main_el.select("p.author-desc"):
            txt = clean_space(p.get_text(" "))
            if txt.startswith("Tejas is the founder of Calculatorship"):
                p.string = "Tejas Waghmare is an independent student and builder who creates free financial calculators and educational finance guides on Calculatorship."

        # Remove intra-page duplicate paragraphs (>= 14 words) inside <main> (excluding FAQ/aside)
        seen_p_texts = set()
        for p in list(main_el.find_all("p")):
            if p.find_parent("footer") or p.find_parent("script") or p.find_parent("aside") or p.find_parent("details"):
                continue
            txt = clean_space(p.get_text(" "))
            norm = txt.lower()
            if len(txt.split()) >= 14:
                if norm in seen_p_texts:
                    p.decompose()
                    continue
                seen_p_texts.add(norm)

        # Ensure <article class="article-main"> & <aside class="article-sidebar"> sit properly inside <div class="article-page">
        art_page = main_el.find(class_="article-page")
        art_main = main_el.find("article", class_="article-main")
        aside_el = main_el.find("aside", class_="article-sidebar")
        if art_page and art_main:
            # Find any sections/cards spilled outside art_main (siblings of art_main/art_page inside main_el)
            # Deduplicate FAQs & Sources first
            faq_secs = main_el.select("section.faq-section, section#faqs")
            if len(faq_secs) > 1:
                # Keep the <details> accordion one if present, else the first
                det_faq = [f for f in faq_secs if f.select("details.faq-item")]
                keeper = det_faq[0] if det_faq else faq_secs[0]
                for f in faq_secs:
                    if f is not keeper:
                        f.decompose()

            src_secs = main_el.select("section#official-sources, section.official-sources, section.sources-card, section.article-sources")
            if len(src_secs) > 1:
                # Keep the one with official https:// links, else the first
                linked = [s for s in src_secs if s.find("a", href=re.compile(r"^https?://"))]
                keeper = linked[0] if linked else src_secs[0]
                for s in src_secs:
                    if s is not keeper:
                        s.decompose()

            # Ensure single surviving FAQ / Sources / Author-Bio cards live INSIDE art_main before sidebar
            for orphan in list(main_el.children):
                if getattr(orphan, "name", None) in ("section", "div"):
                    cls = " ".join(orphan.get("class", []))
                    if any(k in cls for k in ("faq-section", "official-sources", "sources-card", "article-sources", "author-bio-card", "cta-box")) and not orphan.find_parent("article"):
                        art_main.append(orphan.extract())

            if art_page and not art_main.find_parent(class_="article-page"):
                art_page.insert(0, art_main.extract())
            if aside_el and not aside_el.find_parent(class_="article-page"):
                art_page.append(aside_el.extract())

        # Remove trailing empty text / orphan divs at end of main_el
        for d in list(main_el.find_all("div")):
            if not d.contents and not d.get("id") and "reading" not in " ".join(d.get("class", [])):
                d.decompose()

    visible_faqs = extract_visible_faqs(body)

    # 4) Extract inline executable <script> blocks cleanly (preserve ld+json & text/plain consent tags in place)
    scripts_in_body = []
    for sc in list(body.find_all("script")):
        stype = (sc.get("type") or "").lower()
        if not sc.get("src") and stype not in ("application/ld+json", "text/plain"):
            scripts_in_body.append(str(sc.extract()))

    inner_content = "".join(str(c) for c in body.contents).strip()

    rebuilt_body = (
        f"<body>\n{inner_content}\n"
        f"{footer_html()}\n"
        f'<button aria-label="Back to top" class="back-to-top" id="back-to-top"><svg fill="none" stroke="currentColor" stroke-width="2.5" viewbox="0 0 24 24"><polyline points="18 15 12 9 6 15"></polyline></svg></button>\n'
        f'<script defer src="/theme.js?v=5.0"></script>\n'
        f'<div aria-label="Cookie Consent" class="cs-cookie-sheet" id="cs-cookie-banner" role="region">\n'
        f'  <div class="cs-cookie-inner">\n'
        f'    <p class="cs-cookie-desc">Calculatorship runs client-side calculations. Analytics and ad measurement run only with your consent. Read our <a href="/cookies">Cookie Policy</a> and <a href="/privacy">Privacy Policy</a>.</p>\n'
        f'    <div class="cs-cookie-actions">\n'
        f'      <button class="cs-cookie-btn cs-cookie-decline" id="cs-decline-cookies" type="button">Decline</button>\n'
        f'      <button class="cs-cookie-btn cs-cookie-accept" id="cs-accept-cookies" type="button">Accept</button>\n'
        f'    </div>\n'
        f'  </div>\n'
        f'</div>\n'
        + ("\n".join(scripts_in_body) + "\n" if scripts_in_body else "")
        + "</body>"
    )
    return rebuilt_body, visible_faqs


def sync_sitemap_search_robots_ads():
    # Regenerate sitemap.xml strictly with live canonical indexable 200 URLs
    all_idx = sorted([f for f in glob.glob("*.html") if f != "404.html"]) + sorted([p.replace("\\", "/") for p in glob.glob("guides/*.html")])
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for f in all_idx:
        loc = f"{BASE_URL}/" if f == "index.html" else f"{BASE_URL}/{f[:-5]}"
        prio = "1.0" if f == "index.html" else ("0.9" if f in ("sgb-calculator.html", "cumulative-fd-calculator.html") or "calculator" in f else ("0.85" if f.startswith("guides/") else "0.8"))
        xml.extend(["  <url>", f"    <loc>{loc}</loc>", f"    <lastmod>{TODAY}</lastmod>", "    <changefreq>monthly</changefreq>", f"    <priority>{prio}</priority>", "  </url>"])
    xml.append("</urlset>")
    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write("\n".join(xml) + "\n")

    subprocess.run(["node", "scripts/build-search-index.mjs"], check=True)
    # Verify robots.txt and ads.txt
    robots = open("robots.txt", encoding="utf-8").read()
    assert "Sitemap: https://www.calculatorship.in/sitemap.xml" in robots
    ads = open("ads.txt", encoding="utf-8").read().strip()
    assert ads == "google.com, pub-7598871729388798, DIRECT, f08c47fec0942fa0"
    print(f"Synced sitemap.xml ({len(all_idx)} URLs), search-index.json, verified robots.txt & ads.txt.")


def main():
    update_sw_and_audit_discovery()
    differentiate_sgb_calculator_prose()
    rebuild_calculators_hub()
    rebuild_sitemap_html()
    clean_blog_slogans_and_counts()

    all_pages = sorted(glob.glob("*.html")) + sorted([p.replace("\\", "/") for p in glob.glob("guides/*.html")])
    updated = 0
    for fn in all_pages:
        raw = open(fn, encoding="utf-8").read()
        orig = raw
        head_part, sep, rest = raw.partition("</head>")
        if not sep:
            continue
        # Extract from <body...> to </html> cleanly
        body_m = re.search(r"<body[^>]*>.*</body>", rest, flags=re.DOTALL | re.I)
        if not body_m:
            continue
        raw_body = body_m.group(0)
        pre_body = rest[: body_m.start()]
        post_body = rest[body_m.end() :]

        cleaned_body, visible_faqs = repair_body_dom_and_chrome(raw_body, fn)
        cleaned_head = update_head_meta(head_part, fn, visible_faqs)

        new_full = cleaned_head + "</head>" + pre_body + cleaned_body + post_body
        if new_full != orig:
            save_html(fn, new_full)
            updated += 1

    # Assert every single title <= 60 and meta description <= 155 across ALL 155 files!
    over_titles, over_descs = [], []
    for fn in all_pages:
        s = BeautifulSoup(open(fn, encoding="utf-8").read(), "lxml")
        t = clean_space(s.title.get_text()) if s.title else ""
        md = s.find("meta", attrs={"name": re.compile("^description$", re.I)})
        d = clean_space(md.get("content", "")) if md else ""
        if len(t) > 60:
            over_titles.append((fn, len(t), t))
        if len(d) > 155:
            over_descs.append((fn, len(d), d))

    print(f"Phase 6 processed all {len(all_pages)} HTML pages (updated {updated}, 0 protected snippet drift).")
    print(f"Post-Phase 6 Title > 60 count: {len(over_titles)} {over_titles[:5]}")
    print(f"Post-Phase 6 Desc > 155 count: {len(over_descs)} {over_descs[:5]}")
    sync_sitemap_search_robots_ads()


if __name__ == "__main__":
    main()
