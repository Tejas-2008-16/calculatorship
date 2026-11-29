#!/usr/bin/env python3
"""
Phase 4: Editorial Reference Design System Rollout & 6 Topic Hub Pages.
- Compiles minified style.css from style.src.css and theme.js from theme.src.js.
- Creates 6 Topic Hub pages under guides/ with canonical URLs /guides/<slug>.
- Normalizes grouped top navigation, compact critical CSS + /style.css?v=5.0,
  /theme.js?v=5.0, unified 3-column legal footer, 404.html redesign, and removes
  purple/blue neon CTA gradients & duplicate cookie banners across all HTML pages.
- Updates vercel.json, _redirects, sitemap.xml, search-index.json cleanly.
"""

import glob
import json
import os
import re
import subprocess
from bs4 import BeautifulSoup

BASE_URL = "https://www.calculatorship.in"
TODAY = "2026-11-26"
TODAY_HUMAN = "26 November 2026"

with open("audit/baseline-snippets.json", encoding="utf-8") as f:
    BASELINE = json.load(f)


def assert_protected_preserved(fname, html_text):
    entry = BASELINE.get(fname)
    if not entry:
        return
    for key in ("adsense_meta", "adsense_script", "gsc_meta", "ga4_tag", "ga4_inline"):
        for snip in entry.get(key, []):
            if snip not in html_text:
                raise AssertionError(f"Protected head snippet drifted in {fname} ({key})")


def save_html(fname, html_text):
    assert_protected_preserved(fname, html_text)
    os.makedirs(os.path.dirname(fname) or ".", exist_ok=True)
    with open(fname, "w", encoding="utf-8") as fp:
        fp.write(html_text)


def compile_assets():
    # Simple reliable comment/whitespace compaction for production style.css & theme.js
    css_src = open("style.src.css", encoding="utf-8").read()
    css_min = re.sub(r"/\*.*?\*/", "", css_src, flags=re.DOTALL)
    css_min = re.sub(r"\s+", " ", css_min)
    css_min = re.sub(r"\s*([{:;,}])\s*", r"\1", css_min).strip()
    with open("style.css", "w", encoding="utf-8") as f:
        f.write(css_min + "\n")

    js_src = open("theme.src.js", encoding="utf-8").read()
    # Keep readable valid JS without risking regex damage to string literals
    lines = []
    in_block = False
    for ln in js_src.splitlines():
        st = ln.strip()
        if st.startswith("/*"):
            if "*/" not in st:
                in_block = True
            continue
        if in_block:
            if "*/" in st:
                in_block = False
            continue
        if st.startswith("//"):
            continue
        if st:
            lines.append(st)
    with open("theme.js", "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"Compiled style.css ({len(css_min)} bytes) & theme.js ({sum(len(x) for x in lines)} bytes).")


COMPACT_CRITICAL_CSS = """<style id="critical-css">@font-face{font-family:'Inter';font-style:normal;font-weight:400;font-display:swap;src:url('/fonts/inter-regular.woff2') format('woff2'),url('/fonts/inter.woff2') format('woff2')}@font-face{font-family:'Inter';font-style:normal;font-weight:600 800;font-display:swap;src:url('/fonts/inter-semibold.woff2') format('woff2'),url('/fonts/inter.woff2') format('woff2')}:root{--bg-page:#FAF9F6;--bg-surface:#FFFFFF;--bg-card:#FFFFFF;--bg-subtle:#F2F4F0;--text-primary:#111827;--text-secondary:#374151;--text-muted:#525E6C;--accent:#0B5D3B;--accent-hover:#08472D;--accent-soft:#ECF5F0;--emerald-dark:#08472D;--emerald-soft:#ECF5F0;--border-soft:#E2E5E0;--border-medium:#C6CCC3;--font-sans:'Inter',-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif}*,*::before,*::after{box-sizing:border-box}body{margin:0;padding:0;background:var(--bg-page);color:var(--text-primary);font-family:var(--font-sans);font-size:clamp(1.0625rem,1rem + .15vw,1.125rem);line-height:1.7;overflow-x:hidden}.site-header{position:sticky;top:0;z-index:1000;min-height:62px;background:var(--bg-surface);border-bottom:1px solid var(--border-soft)}.header-inner{max-width:1240px;margin:0 auto;padding:0 clamp(16px,2.5vw,28px);min-height:62px;display:flex;align-items:center;justify-content:space-between;gap:20px}.brand img{height:34px;width:auto;display:block}.main-nav{display:flex;align-items:center;gap:22px}.nav-dropdown-menu{display:none}.nav-toggle{display:none}.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0)}@media(max-width:960px){.main-nav{display:none}.nav-toggle{display:inline-flex}}</style>
<link href="/style.css?v=5.0" media="print" onload="this.media='all'" rel="stylesheet"/>
<noscript><link href="/style.css?v=5.0" rel="stylesheet"/></noscript>"""


def build_header_html(active_path="/"):
    def act(p):
        return ' class="active"' if active_path == p else ""
    return f"""<header class="site-header">
  <div class="header-inner">
    <a aria-label="Calculatorship Homepage" class="brand" href="/">
      <img alt="Calculatorship: Free Indian Financial Calculators" height="34" loading="eager" src="/logo-light.svg" width="196"/>
    </a>
    <nav aria-label="Primary Navigation" class="main-nav" id="site-menu">
      <div class="nav-dropdown">
        <button aria-expanded="false" aria-haspopup="true" class="nav-dropdown-toggle" type="button">Calculators</button>
        <div class="nav-dropdown-menu nav-mega">
          <div class="nav-dropdown-grid">
            <div>
              <p class="nav-dropdown-group-title">Investing &amp; Wealth</p>
              <ul class="nav-dropdown-group-list">
                <li><a href="/">SIP Calculator</a></li>
                <li><a href="/step-up">Step-Up SIP</a></li>
                <li><a href="/lumpsum">Lumpsum Calculator</a></li>
                <li><a href="/goal">Goal Planner</a></li>
                <li><a href="/cagr-calculator">CAGR Calculator</a></li>
                <li><a href="/compound-interest-calculator">Compound Interest</a></li>
                <li><a href="/stock-average-calculator-guide-india">Stock Average</a></li>
              </ul>
            </div>
            <div>
              <p class="nav-dropdown-group-title">FD, Gold &amp; Savings</p>
              <ul class="nav-dropdown-group-list">
                <li><a href="/fd-calculator">Bank FD Calculator</a></li>
                <li><a href="/recurring-deposit-rd-calculator-guide-india">RD Calculator</a></li>
                <li><a href="/ppf-calculator">PPF Calculator</a></li>
                <li><a href="/epf-calculator">EPF Calculator</a></li>
                <li><a href="/nps-calculator">NPS Calculator</a></li>
                <li><a href="/swp-calculator">SWP Calculator</a></li>
                <li><a href="/simple-interest-calculator">Simple Interest</a></li>
              </ul>
            </div>
            <div>
              <p class="nav-dropdown-group-title">Tax, Salary &amp; Loans</p>
              <ul class="nav-dropdown-group-list">
                <li><a href="/income-tax-calculator">Income Tax FY 26-27</a></li>
                <li><a href="/in-hand-salary-calculator">In-Hand Salary</a></li>
                <li><a href="/salary-hike-calculator">Salary Hike</a></li>
                <li><a href="/hra-calculator">HRA Exemption</a></li>
                <li><a href="/gratuity-calculator">Gratuity (15/26)</a></li>
                <li><a href="/emi-calculator">Home Loan EMI</a></li>
                <li><a href="/budget-planner">50/30/20 Budget</a></li>
              </ul>
            </div>
          </div>
          <div class="nav-dropdown-footer">
            <span>All calculations run privately in your browser</span>
            <a href="/calculators">Browse All Calculators →</a>
          </div>
        </div>
      </div>
      <div class="nav-dropdown">
        <button aria-expanded="false" aria-haspopup="true" class="nav-dropdown-toggle" type="button">Topic Hubs</button>
        <ul class="nav-dropdown-menu" role="menu">
          <li><a href="/guides/sip-and-mutual-funds">SIP &amp; Mutual Funds</a></li>
          <li><a href="/guides/tax-planning">Income Tax Planning</a></li>
          <li><a href="/guides/fd-and-fixed-income">FD &amp; Fixed Income</a></li>
          <li><a href="/guides/gold-and-sgb">Gold &amp; Sovereign Gold Bonds</a></li>
          <li><a href="/guides/loans-and-emi">Home Loans, EMI &amp; CIBIL</a></li>
          <li><a href="/guides/budgeting-and-salary">Salary, CTC &amp; Budgeting</a></li>
        </ul>
      </div>
      <a{act('/blog')} href="/blog">Guides</a>
      <a{act('/calculators')} href="/calculators">Calculators Hub</a>
      <a{act('/about')} href="/about">About</a>
      <a{act('/contact')} href="/contact">Contact</a>
    </nav>
    <div class="header-actions">
      <button aria-pressed="false" class="theme-toggle-btn" id="cs-theme-toggle" title="Toggle reading theme" type="button">Dark</button>
      <button aria-controls="site-menu" aria-expanded="false" aria-label="Open navigation menu" class="nav-toggle" id="nav-toggle" type="button"><span class="sr-only">Menu</span><span class="hamburger-bar" aria-hidden="true"></span><span class="hamburger-bar" aria-hidden="true"></span><span class="hamburger-bar" aria-hidden="true"></span></button>
    </div>
  </div>
</header>"""


def build_footer_html():
    return """<footer class="site-footer">
  <div class="footer-inner">
    <div class="footer-top">
      <div class="footer-brand">
        <a href="/"><img alt="Calculatorship: Free Indian Financial Calculators" height="34" loading="lazy" src="/logo-footer.svg" width="196"/></a>
        <p class="footer-tagline">Independent financial calculators and plain-English reference guides explaining compounding, taxes, and household money maths in India.</p>
      </div>
      <div class="footer-links">
        <div class="footer-col">
          <h3>Calculators &amp; Hubs</h3>
          <ul>
            <li><a href="/">SIP Calculator</a></li>
            <li><a href="/fd-calculator">Fixed Deposit Calculator</a></li>
            <li><a href="/income-tax-calculator">Income Tax FY 26-27</a></li>
            <li><a href="/emi-calculator">Home Loan EMI</a></li>
            <li><a href="/ppf-calculator">PPF Calculator</a></li>
            <li><a href="/calculators">All Calculators Hub</a></li>
            <li><a href="/guides/sip-and-mutual-funds">SIP &amp; Mutual Funds Hub</a></li>
            <li><a href="/guides/tax-planning">Tax Planning Hub</a></li>
            <li><a href="/guides/fd-and-fixed-income">FD &amp; Fixed Income Hub</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h3>More Guides</h3>
          <ul>
            <li><a href="/guides/gold-and-sgb">Gold &amp; SGB Hub</a></li>
            <li><a href="/guides/loans-and-emi">Loans &amp; EMI Hub</a></li>
            <li><a href="/guides/budgeting-and-salary">Salary &amp; Budgeting Hub</a></li>
            <li><a href="/blog">Complete Guides Archive</a></li>
            <li><a href="/sitemap">HTML Sitemap</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h3>Policies &amp; Transparency</h3>
          <ul>
            <li><a href="/about">About Calculatorship</a></li>
            <li><a href="/author">Author (Tejas Waghmare)</a></li>
            <li><a href="/contact">Contact</a></li>
            <li><a href="/editorial-policy">Editorial Policy</a></li>
            <li><a href="/corrections">Corrections Policy</a></li>
            <li><a href="/disclaimer">Disclaimer</a></li>
            <li><a href="/privacy">Privacy Policy</a></li>
            <li><a href="/terms">Terms of Use</a></li>
            <li><a href="/cookies">Cookie Policy</a></li>
          </ul>
        </div>
      </div>
    </div>
    <div class="footer-bottom">
      <div class="footer-disclaimer">
        <strong>Educational Resource Notice:</strong> Calculatorship is published independently by Tejas Waghmare, a student, and is not registered with SEBI, AMFI, or RBI. Content and client-side tools are for educational illustration only and not personalized investment, tax, or legal advice. Always verify rates from primary official notices and consult a qualified professional before deciding.
      </div>
      <div class="footer-copy">
        &copy; 2026 Calculatorship. All rights reserved. | <a href="/privacy">Privacy</a> | <a href="/terms">Terms</a> | <a href="/disclaimer">Disclaimer</a> | <a href="/editorial-policy">Editorial Policy</a> | <a href="/corrections">Corrections</a> | <a href="/cookies">Cookies</a> | <a href="/about">About</a> | <a href="/contact">Contact</a> | <a href="/sitemap">Sitemap</a>
      </div>
    </div>
  </div>
</footer>"""


def create_six_topic_hubs():
    index_snip = BASELINE["index.html"]
    protected_head = "\n".join(
        index_snip["adsense_meta"]
        + index_snip["adsense_script"]
        + index_snip["gsc_meta"]
        + ['<meta content="index, follow, max-image-preview:large" name="robots"/>']
        + ['<!-- Google Analytics 4 (GA4) -->']
        + index_snip["ga4_tag"]
        + index_snip["ga4_inline"]
    )

    hubs = [
        (
            "guides/sip-and-mutual-funds.html",
            "SIP & Mutual Funds Hub India (FY 2026-27) | Calculatorship",
            "Explore every verified SIP calculator and SEBI mutual fund guide in one place: Direct vs Regular costs, Nifty 50 index funds, SWP, taxation, and category rules.",
            "SIP & Mutual Funds Guides & Calculators",
            "Verified mutual fund calculators and plain-English reference guides covering SIP compounding, SEBI scheme categories, Direct vs Regular plans, tracking difference, SWP cash flows, and equity/debt capital gains taxes in FY 2026-27.",
            [
                ("/", "SIP Calculator", "Model monthly SIP corpus growth across 1–40 years with interactive rupee schedules."),
                ("/step-up", "Step-Up SIP Calculator", "Simulate annual contribution increases synced with salary appraisals."),
                ("/lumpsum", "Lumpsum Calculator", "Project one-time mutual fund deployment across multi-decade horizons."),
                ("/goal", "Reverse Goal Planner", "Find the exact monthly SIP needed for future inflation-adjusted targets."),
                ("/swp-calculator", "SWP Withdrawal Calculator", "Test systematic monthly pension withdrawals and sustainability."),
                ("/cagr-calculator", "CAGR Calculator", "Isolate annualized growth across irregular start and end values."),
            ],
            [
                ("/how-to-start-your-first-sip-step-by-step", "How to Start Your First SIP Step-by-Step", "Document checklist, Direct-Growth selection, NACH mandate timing, and first 90-day math."),
                ("/direct-vs-regular-mutual-funds", "Direct vs Regular Mutual Funds", "SEBI Regulation 52 TER rules and verified ₹15,000/month 25-year fee impact."),
                ("/mutual-fund-categories-guide", "SEBI Mutual Fund Categories Guide", "All 5 SEBI super-categories, equity/debt/hybrid mandates, and core-satellite splits."),
                ("/nifty-50-index-fund-guide-india", "Nifty 50 Index Fund Guide India", "TRI benchmark tracking, TER vs tracking error, concentration risk, and SIP compounding tables."),
                ("/index-funds-vs-active-funds", "Index Funds vs Active Mutual Funds", "SPIVA India Mid-Year 2026 scorecard evidence and cost differential math."),
                ("/index-funds-vs-nifty50-etf-india", "Index Funds vs Nifty 50 ETFs", "Demat fees, bid-ask spreads, iNAV pricing, and SoA vs Demat execution."),
                ("/what-happens-if-you-miss-sip-payment", "What Happens If You Miss a SIP Payment?", "Zero AMC penalty vs bank NACH return fees (SBI/HDFC/ICICI) and 3-miss cancellation rules."),
                ("/sip-pause-vs-stop-mutual-fund", "SIP Pause vs Stop Guide", "How temporary pause instructions protect mandates during short-term cash crunches."),
                ("/best-date-for-sip-in-india", "Best Date for SIP in India", "Cash-flow buffer timing 4–6 days after salary credit vs negligible calendar-date return differences."),
                ("/mutual-fund-taxation-india-complete-guide", "Mutual Fund Taxation Guide India", "Equity 12.5% LTCG / 20% STCG and Section 50AA debt taxation rules."),
                ("/what-is-nav-in-mutual-funds", "What Is NAV in Mutual Funds?", "Why lower ₹10 NFO NAVs do not equal cheaper underlying stocks."),
                ("/rupee-cost-averaging", "Rupee Cost Averaging Explained", "How fixed monthly SIP amounts purchase more units during market dips."),
            ],
        ),
        (
            "guides/tax-planning.html",
            "Income Tax Planning Hub India (FY 2026-27) | Calculatorship",
            "FY 2026-27 Indian tax calculators and guides: Old vs New Tax Regime breakevens, Section 87A ₹12.75L rebate, Section 80C, HRA, capital gains, and ITR filing.",
            "Income Tax Slabs, Regimes & Planning Hub (FY 2026-27)",
            "All FY 2026-27 (AY 2027-28) calculators and statutory tax guides in one directory, incorporating the ₹12,00,000 Section 87A rebate, marginal relief, Old vs New Regime math, and Income-tax Act 2025 section transitions.",
            [
                ("/income-tax-calculator", "Income Tax Calculator (FY 2026-27)", "Side-by-side Old vs New Regime calculation including ₹75,000 standard deduction and marginal relief."),
                ("/hra-calculator", "HRA Exemption Calculator", "Calculate exempt House Rent Allowance under Section 10(13A) and Rule 2A."),
                ("/in-hand-salary-calculator", "CTC to In-Hand Salary Calculator", "Estimate monthly take-home after EPF, gratuity accrual, PT, and FY 2026-27 TDS."),
                ("/gratuity-calculator", "Gratuity Calculator (15/26)", "Statutory exit gratuity calculation and tax-exemption rules."),
            ],
            [
                ("/income-tax-slabs-india-2026", "Income Tax Slabs FY 2026-27 (Complete Guide)", "0–4L to >24L brackets, ₹12.75 Lakh salaried zero-tax threshold, and ₹12.05L marginal relief example."),
                ("/old-vs-new-tax-regime", "Old vs New Tax Regime Comparison", "Verified FY 2026-27 breakeven deduction table from ₹10 Lakh to ₹25 Lakh+ CTC."),
                ("/income-tax-act-2025-old-vs-new-section-mapping-guide", "Income-Tax Act 2025 Section Mapping", "How 1961 Act sections (80C, 87A, 115BAC, 47, 194A) map to the 2025 Act."),
                ("/80c-deductions-guide", "Section 80C Deductions Guide", "Why salaried EPF fills 80C early, eligible instruments comparison, and endowment vs term math."),
                ("/capital-gains-tax-india", "Capital Gains Tax Rules India", "Equity, debt, real estate, and gold LTCG/STCG holding periods and tax rates."),
                ("/hra-exemption-rent-paid-to-parents-india", "HRA on Rent Paid to Parents", "Legal agreement, bank transfer trail, and parent ITR reporting rules."),
                ("/tax-loss-harvesting-india", "Tax-Loss Harvesting Strategy", "Offsetting STCG/LTCG losses against realized equity gains cleanly."),
                ("/how-to-file-itr-1-online-salaried-guide", "How to File ITR-1 Online", "Salaried filing checklist reconciling Form 16, Form 26AS, AIS, and TIS."),
                ("/form-26as-vs-ais-vs-tis-guide", "Form 26AS vs AIS vs TIS", "How Income Tax Department pre-filled statements track interest, dividends, and securities trades."),
                ("/us-stocks-india-tax-schedule-fa-guide", "US Stocks Tax & Schedule FA", "Foreign asset reporting rules, SBI TT Buying Rate conversion, and Black Money Act penalties."),
                ("/tcs-on-lrs-overseas-remittance-guide", "TCS on Overseas LRS Remittances", "Education, medical, tour, and foreign remittance TCS thresholds and ITR claims."),
                ("/crypto-vda-tax-india", "Crypto & VDA Tax (Section 115BBH)", "Flat 30% tax, 1% TDS under Section 194S, and non-set-off loss restrictions."),
            ],
        ),
        (
            "guides/fd-and-fixed-income.html",
            "FD & Fixed Income Hub India (Q3 FY 2026-27) | Calculatorship",
            "Indian Fixed Deposit, PPF, EPF, RD, SCSS, NSC, POMIS, RBI Bonds, and T-Bills calculators and guides with verified FY 2026-27 rates and Sec 194A TDS rules.",
            "Fixed Deposits, Small Savings & Fixed Income Hub",
            "Explore bank fixed deposit compounding math, Section 194A TDS limits (₹50,000 general / ₹1,00,000 seniors), Government small-savings schemes (Q3 FY 2026-27 rates), and sovereign bond alternatives.",
            [
                ("/fd-calculator", "Bank Fixed Deposit (FD) Calculator", "Standard quarterly compounded cumulative FD maturity and interest breakdown."),
                ("/recurring-deposit-rd-calculator-guide-india", "Recurring Deposit (RD) Calculator", "Monthly RD deposit schedules under quarterly bank compounding conventions."),
                ("/ppf-calculator", "PPF Calculator (7.1% p.a.)", "15-year to 30-year sovereign EEE Public Provident Fund maturity curves."),
                ("/epf-calculator", "EPF Calculator (8.25% p.a.)", "Employee 12%, employer EPS split, and retirement provident accumulation."),
                ("/nps-calculator", "NPS Retirement Calculator", "60% lump sum vs 40% annuity pension projections under PFRDA rules."),
            ],
            [
                ("/fd-vs-mutual-funds-india", "FD vs Mutual Funds in India", "Fixed Deposits vs Debt (Section 50AA), Arbitrage, and Equity funds plus DICGC ₹5 Lakh cover."),
                ("/fd-laddering-strategy", "FD Laddering Strategy", "Staggering deposit maturities for liquidity and Section 194A TDS management."),
                ("/scss-vs-fixed-deposit", "SCSS vs Senior Citizen Fixed Deposit", "Comparing 8.2% Senior Citizen Savings Scheme vs bank deposits up to ₹30 Lakh."),
                ("/80tta-vs-80ttb-interest-exemption-guide", "Section 80TTA vs 80TTB & FD TDS", "Old Regime interest deductions and FY 2026-27 Section 194A/393 TDS limits."),
                ("/ppf-rules-benefits-wealth-guide", "PPF Rules, 5th-of-Month Rule & Loans", "Why depositing before the 5th of each month boosts PPF interest and partial exit rules."),
                ("/epf-withdrawal-rules-25-percent-minimum-balance", "EPF Withdrawal & Minimum Balance Rules", "2026 EPFO advance rules, unemployment clauses, and why job transfers beat withdrawals."),
                ("/post-office-time-deposit-potd-guide", "Post Office Time Deposit (POTD) Guide", "1-year to 5-year sovereign post office deposit rates (6.9%–7.5% Q3 FY 26-27)."),
                ("/post-office-monthly-income-scheme-pomis-guide", "Post Office Monthly Income Scheme (POMIS)", "7.4% monthly payout ceiling and single vs joint account limits."),
                ("/national-savings-certificate-nsc-guide", "National Savings Certificate (NSC) Guide", "7.7% 5-year annual compounding certificate and Year 1–4 reinvestment tax math."),
                ("/rbi-floating-rate-savings-bonds-guide", "RBI Floating Rate Savings Bonds (FRSB)", "Semi-annual reset linked to NSC + 0.35% spread and Section 193 ₹10k TDS rules."),
                ("/rbi-retail-direct-scheme-guide", "RBI Retail Direct Scheme Guide", "Buying G-Secs, SDLs, and T-Bills directly at zero account fee."),
                ("/treasury-bills-india-guide", "Treasury Bills (T-Bills) India Guide", "91-day, 182-day, and 364-day sovereign discount yields auctioned weekly."),
            ],
        ),
        (
            "guides/gold-and-sgb.html",
            "Gold & Sovereign Gold Bond (SGB) Hub India | Calculatorship",
            "Verified Indian gold guides covering Budget 2026 Section 70 SGB maturity tax rules, Gold vs Silver ETF taxation, IBJA 999 pricing, and making charge math.",
            "Gold, Sovereign Gold Bonds (SGB) & Bullion Hub",
            "Understand how Sovereign Gold Bonds, Gold ETFs, Silver ETFs, and physical jewellery are priced and taxed in FY 2026-27, including the April 1, 2026 Finance Act restriction on secondary-market SGB buyers.",
            [
                ("/lumpsum", "Lumpsum Growth Calculator", "Model single-tranche multi-year gold or asset compounding outcomes."),
                ("/inflation-calculator", "Inflation Purchasing Power Calculator", "Compare long-term real wealth retention against domestic CPI inflation."),
            ],
            [
                ("/sovereign-gold-bond-sgb-guide-india", "Sovereign Gold Bond (SGB) Complete Guide", "2.50% interest, IBJA 3-day average pricing, Budget 2026 Section 70 secondary buyer rule, and NSE/BSE limit order cautions."),
                ("/silver-etf-vs-gold-etf-india-tax-guide", "Silver ETF vs Gold ETF Taxation & Volatility", "12.5% LTCG >12 months on listed ETFs, FoF tax differences, and industrial silver cyclicality."),
                ("/gold-vs-mutual-funds", "Gold vs Equity Mutual Funds", "Why gold acts as a 5%–10% crisis diversifier rather than a productive compounding asset."),
                ("/how-gold-price-is-decided-in-india-guide", "How Gold Price Is Decided in India", "IBJA 999 benchmark, BIS HUID hallmarking, 3% GST, and how making charges are billed."),
            ],
        ),
        (
            "guides/loans-and-emi.html",
            "Home Loans, EMI Prepayment & CIBIL Hub India | Calculatorship",
            "Reducing-balance Loan EMI calculator and guides on prepayment vs SIP hybrid math, Oct 2026 RBI 5.50% repo rate impact, balance transfers, and CIBIL scores.",
            "Loans, Home EMI Prepayment & Credit Score Hub",
            "Transparent reducing-balance amortization calculators and regulatory guides explaining RBI floating-rate prepayment waivers, repo-linked EBLR resets (5.50% repo rate as of Oct 2026), refinancing breakevens, and CIBIL health.",
            [
                ("/emi-calculator", "Loan EMI & Prepayment Calculator", "Compute reducing-balance home, car, or personal loan EMIs and extra annual payment impact."),
                ("/simple-interest-calculator", "Simple Interest Calculator", "Verify flat P×R×T/100 interest charges on short-term notes vs reducing-balance loans."),
                ("/compound-interest-calculator", "Compound Interest Calculator", "Compare daily, monthly, quarterly, and annual compounding frequencies."),
            ],
            [
                ("/home-loan-prepayment-vs-sip-strategy", "Home Loan Prepayment vs SIP Strategy", "Verified ₹50L @ 8.75% case study comparing full prepayment vs parallel SIP vs 1-extra-EMI hybrid."),
                ("/repo-rate-hike-home-loan-emi-impact-india", "RBI Repo Rate & Home Loan EMI Impact", "How RBI MPC resets affect EBLR vs MCLR tenures without changing fixed EMI debits."),
                ("/home-loan-balance-transfer-guide-india", "Home Loan Balance Transfer Guide", "24-month cost recovery math, MODT/legal charges, and CIBIL inquiry impact."),
                ("/joint-home-loan-tax-benefits-india-guide", "Joint Home Loan Tax Rules", "Ownership-share rules for Section 24(b) and 80C claims under the Old Regime."),
                ("/section-80e-education-loan-tax-deduction-guide", "Section 80E Education Loan Deduction", "8-year unlimited interest deduction rules for higher education under the Old Regime."),
                ("/credit-score-guide-india", "Credit Score & CIBIL Improvement Guide", "Payment history, 30% credit utilization ratio, and error dispute steps."),
                ("/debt-free-strategy-india", "High-Interest Debt Repayment Strategy", "Avalanche vs snowball paydown math when eliminating 18%–36% credit card debt."),
            ],
        ),
        (
            "guides/budgeting-and-salary.html",
            "Salary Breakdown, CTC & Budgeting Hub India | Calculatorship",
            "Indian salary calculators and guides: CTC to in-hand pay, salary hike real gain, 50/30/20 budgeting, 8th Pay Commission estimator, ₹50k salary budget, and emergency funds.",
            "Salary Structure, Budgeting & Financial Basics Hub",
            "Decode monthly payslips, variable pay gaps, 50/30/20 allocation adjustments for metro rents, emergency reserves, and insurance fundamentals using browser-side calculators and verified statutory tables.",
            [
                ("/in-hand-salary-calculator", "CTC to In-Hand Salary Calculator", "Break annual CTC into monthly bank take-home net of EPF, PT, gratuity, and TDS."),
                ("/salary-hike-calculator", "Salary Hike Calculator", "Check net take-home raise and inflation-adjusted real hike after appraisal."),
                ("/budget-planner", "50/30/20 Budget Planner", "Map monthly net salary across essential needs, discretionary wants, and savings."),
                ("/8th-pay-commission-salary-calculator-fitment-factor", "8th Pay Commission Estimator", "Model hypothetical fitment multipliers across central pay matrix levels."),
                ("/gratuity-calculator", "Gratuity Calculator", "Payment of Gratuity Act (15/26 × Basic+DA × years) estimator."),
            ],
            [
                ("/ctc-vs-in-hand-salary-explained", "CTC vs In-Hand Salary Explained", "Why employer PF, gratuity, and target variable bonus widen the CTC-to-payslip gap."),
                ("/50-30-20-rule-india", "The 50/30/20 Budgeting Rule in India", "Adapting housing/needs proportions cleanly for Tier-1 metros vs Tier-2 cities."),
                ("/50000-salary-how-much-save-invest-spend", "₹50,000 Salary Budget Breakdown", "Practical rupee allocation across rent, living expenses, emergency reserves, and SIPs."),
                ("/got-first-salary-investing-guide-india", "First Salary Financial Checklist", "3-month emergency buffer, standalone health cover, and starter Direct SIP setup."),
                ("/emergency-fund-guide-india", "Emergency Fund Guide India", "Sizing 3–6 months of core household cash in sweep FDs or Liquid mutual funds."),
                ("/term-insurance-guide-india", "Term Insurance Complete Guide India", "Cover sizing (10x–15x), IRDAI 2024–25 Claim Settlement metrics (97.82% / 96.29%), riders, and Sec 45."),
                ("/health-insurance-80d-tax-deduction-guide", "Section 80D Health Insurance Tax Rules", "Preventive check-ups and Old-Regime ₹25k / ₹50k senior citizen deduction slabs."),
                ("/leave-encashment-tax-exemption-guide", "Leave Encashment Tax Rules", "Section 10(10AA) ₹25 Lakh non-government retirement exemption limit."),
            ],
        ),
    ]

    os.makedirs("guides", exist_ok=True)
    header_html = build_header_html("/guides")
    footer_html = build_footer_html()

    for path, title, desc, h1, intro, calc_links, guide_links in hubs:
        clean_url = f"{BASE_URL}/{path[:-5]}"
        schema = json.dumps(
            {
                "@context": "https://schema.org",
                "@graph": [
                    {
                        "@type": "CollectionPage",
                        "name": h1,
                        "description": desc,
                        "url": clean_url,
                        "dateModified": TODAY,
                        "publisher": {"@type": "Organization", "name": "Calculatorship", "url": BASE_URL},
                    },
                    {
                        "@type": "BreadcrumbList",
                        "itemListElement": [
                            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE_URL}/"},
                            {"@type": "ListItem", "position": 2, "name": "Topic Hubs", "item": f"{BASE_URL}/blog"},
                            {"@type": "ListItem", "position": 3, "name": h1, "item": clean_url},
                        ],
                    },
                ],
            },
            ensure_ascii=False,
            indent=2,
        )
        calc_cards = "\n".join(
            f'''<article class="hub-card">
  <div>
    <h3><a href="{u}" style="text-decoration:none; color:var(--text-primary);">{name}</a></h3>
    <p style="font-size:0.94rem; color:var(--text-secondary); margin:0 0 14px;">{summary}</p>
  </div>
  <a class="card-action" href="{u}">Open Calculator →</a>
</article>'''
            for u, name, summary in calc_links
        )
        guide_cards = "\n".join(
            f'''<article class="hub-card">
  <div>
    <h3><a href="{u}" style="text-decoration:none; color:var(--text-primary);">{name}</a></h3>
    <p style="font-size:0.94rem; color:var(--text-secondary); margin:0 0 14px;">{summary}</p>
  </div>
  <a class="card-action" href="{u}">Read Guide →</a>
</article>'''
            for u, name, summary in guide_links
        )

        html = f"""<!DOCTYPE html>
<html data-theme="light" lang="en-IN">
<head>
{protected_head}
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>{title}</title>
<meta content="{desc}" name="description"/>
<link href="{clean_url}" rel="canonical"/>
<meta content="Tejas Waghmare, Calculatorship" name="author"/>
<meta content="en_IN" property="og:locale"/>
<meta content="{title}" property="og:title"/>
<meta content="{desc}" property="og:description"/>
<meta content="{clean_url}" property="og:url"/>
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
<a class="skip-link" href="#main-content">Skip to hub content</a>
{header_html}
<div class="breadcrumb-bar">
  <nav aria-label="Breadcrumbs" class="breadcrumb">
    <ol>
      <li><a href="/">Home</a></li>
      <li><a href="/blog">Guides &amp; Topics</a></li>
      <li aria-current="page">{h1}</li>
    </ol>
  </nav>
</div>
<main id="main-content">
  <header class="article-header">
    <div class="article-meta">
      <span class="meta-cat">Topic Reference Hub</span>
      <span>Last reviewed: {TODAY_HUMAN}</span>
    </div>
    <h1>{h1}</h1>
    <div class="article-byline">
      <span>Curated by <a href="/author">Tejas Waghmare</a></span>
      <span>&bull;</span>
      <span>Verified for FY 2026-27</span>
    </div>
    <p class="article-disclaimer-note">Educational financial calculators and statutory explainers only. Read our <a href="/disclaimer">full disclaimer</a> before acting.</p>
    <p class="lead">{intro}</p>
  </header>

  <section>
    <h2>Interactive Calculators in This Topic</h2>
    <div class="hub-grid">
      {calc_cards}
    </div>
  </section>

  <section>
    <h2>Reference Guides &amp; Regulatory Explainers</h2>
    <div class="hub-grid">
      {guide_cards}
    </div>
  </section>
</main>
{footer_html}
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
        save_html(path, html)
        BASELINE[path] = json.loads(json.dumps(index_snip))
    print("Created all 6 Topic Hub pages cleanly under guides/.")


def upgrade_all_site_layouts():
    # Collect root HTML + guide hubs
    all_files = sorted(glob.glob("*.html"))
    header_default = build_header_html("")
    footer_html = build_footer_html()

    updated = 0
    for fname in all_files:
        raw = open(fname, encoding="utf-8").read()
        orig = raw

        # 1) Normalize theme-color to #FAF9F6 warm paper
        raw = re.sub(r'(<meta[^>]*name=["\']theme-color["\'][^>]*content=["\'])[^"\']+(["\'])', r'\1#FAF9F6\2', raw, flags=re.IGNORECASE)
        raw = re.sub(r'(<meta[^>]*content=["\'])[^"\']+(["\'][^>]*name=["\']theme-color["\'])', r'\1#FAF9F6\2', raw, flags=re.IGNORECASE)

        # 2) Swap heavy inline <style id="critical-css">... plus stale style.css?v=4.4 links -> clean compact critical CSS + /style.css?v=5.0
        # ONLY operate outside AdSense/GSC/GA4 tags!
        if '<style id="critical-css">' in raw:
            raw = re.sub(
                r'<style id="critical-css">.*?</style>(?:\s*<link[^>]*href=["\'][^"\']*style\.css[^"\']*["\'][^>]*>(?:\s*<noscript>\s*<link[^>]*style\.css[^>]*>\s*</noscript>)?)?',
                COMPACT_CRITICAL_CSS,
                raw,
                count=1,
                flags=re.DOTALL,
            )
        else:
            # Handle 404.html or pages with inline <style> or <link href="style.css">
            raw = re.sub(
                r'<link[^>]*href=["\']/?style\.css[^"\']*["\'][^>]*>(?:\s*<noscript>.*?</noscript>)?',
                COMPACT_CRITICAL_CSS,
                raw,
                count=1,
                flags=re.DOTALL,
            )
            if "404.html" == fname:
                # Strip inline purple #7c3aed style block inside 404.html <head>
                raw = re.sub(r'<style>.*?7c3aed.*?</style>', COMPACT_CRITICAL_CSS if 'id="critical-css"' not in raw else "", raw, flags=re.DOTALL)

        # Ensure /style.css?v=5.0 link exists cleanly if critical-css wasn't matched
        if '/style.css?v=5.0' not in raw and '</head>' in raw:
            raw = raw.replace('</head>', COMPACT_CRITICAL_CSS + '\n</head>', 1)

        # 3) Normalize theme.js version to /theme.js?v=5.0
        raw = re.sub(r'<script defer src=["\']/?theme\.js(?:\?v=[^"\']*)?["\']></script>', '<script defer src="/theme.js?v=5.0"></script>', raw)

        # 4) Replace <header class="site-header">...</header> across all pages cleanly with grouped Editorial Header
        active_nav = "/" + fname[:-5] if fname in ("blog.html", "calculators.html", "about.html", "contact.html") else ""
        hdr = build_header_html(active_nav) if active_nav else header_default
        raw = re.sub(r'<header class="site-header">.*?</header>', lambda _: hdr, raw, count=1, flags=re.DOTALL)

        # 5) Replace <footer>...</footer> cleanly with unified 3-column editorial footer across ALL pages
        if '<footer' in raw and '</footer>' in raw:
            raw = re.sub(r'<footer[^>]*>.*?</footer>', lambda _: footer_html, raw, count=1, flags=re.DOTALL)
        elif '<div class="footer-bottom">' in raw:
            fb_idx = raw.find('<div class="footer-bottom">')
            bt_idx = raw.find('<button aria-label="Back to top"', fb_idx)
            if bt_idx == -1:
                bt_idx = raw.find('<script defer src="/theme.js', fb_idx)
            if fb_idx != -1 and bt_idx != -1:
                raw = raw[:fb_idx] + footer_html + "\n" + raw[bt_idx:]

        # 6) Remove duplicate legacy #cookie-bar / #cookie-panel nodes cleanly via DOM (preserving all <script> GA4 tags!)
        if 'id="cookie-bar"' in raw or 'id="cookie-panel"' in raw:
            h_end = raw.find("</head>")
            if h_end != -1:
                hp = raw[:h_end]
                tp = raw[h_end + len("</head>"):]
                bm = re.search(r"<body[^>]*>", tp, re.IGNORECASE)
                be = tp.rfind("</body>")
                if bm and be != -1:
                    soup_ck = BeautifulSoup(f"<div id='__b'>{tp[bm.end():be]}</div>", "lxml")
                    root_ck = soup_ck.find(id="__b")
                    for sel in ("#cookie-bar", ".cookie-bar", "#cookie-panel", ".cookie-panel"):
                        for el in root_ck.select(sel):
                            el.decompose()
                    new_b_in = "".join(str(c) for c in root_ck.contents)
                    raw = f"{hp}</head>{tp[:bm.end()]}{new_b_in}{tp[be:]}"

        # 7) Calm down loud AI blue/purple inline gradient CTA boxes and neon mint donut colors in body
        raw = raw.replace("stroke=\"#00D09C\"", "stroke=\"#0B5D3B\"")
        raw = raw.replace("background:#00D09C;", "background:#0B5D3B;")
        raw = re.sub(
            r'background:\s*linear-gradient\([^)]*(?:eff6ff|dbeafe|7c3aed|667eea|4f46e5)[^)]*\)\s*;?',
            "background:var(--bg-subtle); border:1px solid var(--border-soft); border-left:4px solid var(--accent);",
            raw,
            flags=re.IGNORECASE,
        )

        # 8) Clean 404.html body links & calm tone
        if fname == "404.html":
            raw = re.sub(
                r'<main[^>]*>.*?</main>',
                """<main id="main-content">
  <div class="info-section-card" style="max-width:720px; margin:32px auto; text-align:left;">
    <p class="meta-cat">Error 404</p>
    <h1>Page Not Found</h1>
    <p>The page or legacy link you requested could not be found. Many older articles have been consolidated into updated FY 2026-27 reference guides.</p>
    <h2>Where to Go Next</h2>
    <ul style="line-height:1.9;">
      <li><a href="/">SIP Calculator (Homepage)</a> &mdash; calculate monthly mutual fund growth and step-up projections</li>
      <li><a href="/calculators">All Financial Calculators Hub</a> &mdash; 20+ browser-side Indian finance tools</li>
      <li><a href="/guides/sip-and-mutual-funds">Topic Hubs Directory</a> &mdash; browse guides by Mutual Funds, Tax, FD, Gold, Loans, or Salary</li>
      <li><a href="/sitemap">Complete HTML Sitemap</a> &mdash; full alphabetical site index</li>
    </ul>
  </div>
</main>""",
                raw,
                flags=re.DOTALL,
            )

        # 9) Add prominent Topic Hubs strip inside blog.html and calculators.html
        if fname == "calculators.html" and "/guides/sip-and-mutual-funds" not in raw:
            hub_strip = """<section style="margin:24px 0 32px;">
  <h2 style="margin-top:0;">Explore Guides by Topic Hub</h2>
  <div class="hub-grid">
    <div class="hub-card"><h3><a href="/guides/sip-and-mutual-funds">SIP &amp; Mutual Funds</a></h3><p>Direct vs Regular plans, SEBI categories, Nifty 50 Index funds, and tax rules.</p></div>
    <div class="hub-card"><h3><a href="/guides/tax-planning">Income Tax Planning</a></h3><p>FY 2026-27 tax slabs, Old vs New Regime math, Section 80C, HRA, and ITR filing.</p></div>
    <div class="hub-card"><h3><a href="/guides/fd-and-fixed-income">FD &amp; Fixed Income</a></h3><p>Bank FDs, Sec 194A TDS limits, PPF, EPF, SCSS, NSC, RBI Bonds, and T-Bills.</p></div>
    <div class="hub-card"><h3><a href="/guides/gold-and-sgb">Gold &amp; Sovereign Gold Bonds</a></h3><p>Budget 2026 SGB tax rules, Gold vs Silver ETFs, and IBJA bullion pricing.</p></div>
    <div class="hub-card"><h3><a href="/guides/loans-and-emi">Loans &amp; EMI Strategy</a></h3><p>Home loan prepayment vs SIP math, RBI repo rate resets, balance transfers, and CIBIL.</p></div>
    <div class="hub-card"><h3><a href="/guides/budgeting-and-salary">Salary &amp; Budgeting</a></h3><p>CTC to in-hand payslips, 50/30/20 budgets, emergency funds, and term life insurance.</p></div>
  </div>
</section>"""
            raw = raw.replace("<!-- 1. Investing & Wealth Compounding -->", hub_strip + "\n<!-- 1. Investing & Wealth Compounding -->")

        if fname == "blog.html" and "/guides/sip-and-mutual-funds" not in raw:
            blog_hub_bar = """<div class="key-takeaways" style="margin-bottom:24px;">
  <strong>Browse Curated Topic Hubs:</strong>
  <a href="/guides/sip-and-mutual-funds">SIP &amp; Mutual Funds</a> &bull;
  <a href="/guides/tax-planning">Tax Planning</a> &bull;
  <a href="/guides/fd-and-fixed-income">FD &amp; Fixed Income</a> &bull;
  <a href="/guides/gold-and-sgb">Gold &amp; SGB</a> &bull;
  <a href="/guides/loans-and-emi">Loans &amp; EMI</a> &bull;
  <a href="/guides/budgeting-and-salary">Salary &amp; Budgeting</a>
</div>"""
            raw = raw.replace('<div style="margin:24px 0 36px;">', blog_hub_bar + '\n<div style="margin:20px 0 28px;">')

        if raw != orig:
            save_html(fname, raw)
            updated += 1
    print(f"Rolled out Phase 4 editorial design system across {updated} HTML files (0 protected snippet drift).")


def sync_redirects_and_sitemaps_phase4():
    with open("vercel.json", encoding="utf-8") as f:
        vj = json.load(f)
    existing_sources = {r["source"] for r in vj["redirects"]}

    # Add explicit .html -> clean 301s for the 6 new topic hubs right before trailing catch-all
    catch_all = vj["redirects"][-1] if vj["redirects"][-1]["source"] == "/:path*.html" else None
    rules = vj["redirects"][:-1] if catch_all else list(vj["redirects"])
    for gf in sorted(glob.glob("guides/*.html")):
        src = "/" + gf.replace("\\", "/")
        dst = src[:-5]
        if src not in existing_sources:
            rules.append({"source": src, "destination": dst, "statusCode": 301})
    if catch_all:
        rules.append(catch_all)
    vj["redirects"] = rules
    with open("vercel.json", "w", encoding="utf-8") as f:
        json.dump(vj, f, indent=2, ensure_ascii=False)

    redir_lines = ["# Synced single-hop 301 redirects (matches vercel.json)"]
    for r in rules[:-1]:
        redir_lines.append(f"{r['source']} {r['destination']} 301")
    with open("_redirects", "w", encoding="utf-8") as f:
        f.write("\n".join(redir_lines) + "\n")

    # Rebuild sitemap.xml including the 6 live guides/* topic hubs
    all_indexable = [f for f in sorted(glob.glob("*.html")) if f != "404.html"] + sorted([f.replace("\\", "/") for f in glob.glob("guides/*.html")])
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for f in all_indexable:
        loc = f"{BASE_URL}/" if f == "index.html" else f"{BASE_URL}/{f[:-5]}"
        prio = "1.0" if f == "index.html" else ("0.85" if f.startswith("guides/") else "0.8")
        xml.extend(["  <url>", f"    <loc>{loc}</loc>", f"    <lastmod>{TODAY}</lastmod>", "    <changefreq>monthly</changefreq>", f"    <priority>{prio}</priority>", "  </url>"])
    xml.append("</urlset>")
    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write("\n".join(xml) + "\n")

    # Update build-search-index.mjs to include guides/*.html too
    bsi = open("scripts/build-search-index.mjs", encoding="utf-8").read()
    if "guides" not in bsi:
        bsi = bsi.replace(
            "const files = fs.readdirSync(workspaceRoot).filter(f => f.endsWith('.html')).sort();",
            "const rootFiles = fs.readdirSync(workspaceRoot).filter(f => f.endsWith('.html'));\nconst guideFiles = fs.existsSync(path.join(workspaceRoot, 'guides')) ? fs.readdirSync(path.join(workspaceRoot, 'guides')).filter(f => f.endsWith('.html')).map(f => 'guides/' + f) : [];\nconst files = [...rootFiles, ...guideFiles].sort();",
        )
        open("scripts/build-search-index.mjs", "w", encoding="utf-8").write(bsi)
    subprocess.run(["node", "scripts/build-search-index.mjs"], check=True)

    # Save updated baseline including guides/*.html
    with open("audit/baseline-snippets.json", "w", encoding="utf-8") as f:
        json.dump(BASELINE, f, indent=2, ensure_ascii=False)
    print(f"Updated redirects & sitemap.xml ({len(all_indexable)} canonical indexable URLs).")


def main():
    compile_assets()
    create_six_topic_hubs()
    upgrade_all_site_layouts()
    sync_redirects_and_sitemaps_phase4()
    print("Phase 4 Editorial Design System & Topic Hubs rollout complete.")


if __name__ == "__main__":
    main()
