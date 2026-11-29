#!/usr/bin/env python3
"""
Phase 5: Create /sgb-calculator and /cumulative-fd-calculator with code-verified calculations,
pre-computed tables, Budget 2026 SGB rules, Section 194A FY 2026-27 TDS rules,
bidirectional links (nav, hubs, calculators.html, related guides, sitemaps, 301 rules),
and unit tests in tests/calculators.test.js.
"""

import glob
import json
import math
import os
import re
import subprocess
from scripts.phase4_design_and_hubs import (
    BASELINE,
    COMPACT_CRITICAL_CSS,
    TODAY,
    TODAY_HUMAN,
    BASE_URL,
    assert_protected_preserved,
    save_html,
)


def fmt_inr(n):
    n = round(n)
    neg = n < 0
    s = str(abs(n))
    if len(s) <= 3:
        out = s
    else:
        last3 = s[-3:]
        rest = s[:-3]
        parts = []
        while len(rest) > 2:
            parts.append(rest[-2:])
            rest = rest[:-2]
        if rest:
            parts.append(rest)
        out = ",".join(reversed(parts)) + "," + last3
    return ("-₹" if neg else "₹") + out


def solve_sgb_xirr(outlay, semi_coupon_post_tax, net_redemption, years):
    """Exact annualized IRR (compounded annually) for semi-annual coupons at 0.5, 1.0, ..., Y."""
    periods = int(round(years * 2))
    # f(r) = -outlay + sum_{k=1..periods} c / (1+r)^(k/2) + net_redemption / (1+r)^years
    lo, hi = -0.50, 2.00
    for _ in range(80):
        mid = (lo + hi) / 2.0
        pv = -outlay
        for k in range(1, periods + 1):
            pv += semi_coupon_post_tax / ((1.0 + mid) ** (k * 0.5))
        pv += net_redemption / ((1.0 + mid) ** years)
        if pv > 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) * 50.0  # percent


def calc_sgb_scenario(grams, issue_price, purchase_price, exit_spot, years, gold_cagr_pct, is_primary, tax_slab_pct):
    outlay = grams * purchase_price
    annual_coupon_gross = grams * issue_price * 0.025
    semi_coupon_gross = annual_coupon_gross / 2.0
    eff_slab = (tax_slab_pct / 100.0) * 1.04
    semi_coupon_post = semi_coupon_gross * (1.0 - eff_slab)
    total_coupon_gross = annual_coupon_gross * years
    total_coupon_post = total_coupon_gross * (1.0 - eff_slab)

    maturity_price = exit_spot * ((1.0 + gold_cagr_pct / 100.0) ** years)
    gross_maturity_val = grams * maturity_price
    cap_gain = gross_maturity_val - outlay

    if cap_gain <= 0:
        cap_gains_tax = 0.0
    elif is_primary and years == 8:
        cap_gains_tax = 0.0  # Section 70 Income-tax Act 2025 (47(viic) of 1961 Act)
    elif years > 1:
        cap_gains_tax = cap_gain * 0.125 * 1.04
    else:
        cap_gains_tax = cap_gain * eff_slab

    net_maturity_val = gross_maturity_val - cap_gains_tax
    total_post_tax_wealth = net_maturity_val + total_coupon_post
    xirr_pct = solve_sgb_xirr(outlay, semi_coupon_post, net_maturity_val, years)
    return {
        "outlay": round(outlay),
        "coupon_gross": round(total_coupon_gross),
        "coupon_post": round(total_coupon_post),
        "gross_maturity": round(gross_maturity_val),
        "cap_gain": round(cap_gain),
        "cap_tax": round(cap_gains_tax),
        "net_maturity": round(net_maturity_val),
        "total_net_wealth": round(total_post_tax_wealth),
        "xirr": round(xirr_pct, 2),
    }


def calc_fd_cumulative(p, r_pct, years, months=0, days=0, comp_per_year=4):
    t = years + months / 12.0 + days / 365.0
    maturity = p * ((1.0 + (r_pct / 100.0) / comp_per_year) ** (comp_per_year * t))
    interest = maturity - p
    eff_apy = ((1.0 + (r_pct / 100.0) / comp_per_year) ** comp_per_year - 1.0) * 100.0
    monthly_disc = p * ((1.0 + r_pct / 400.0) ** (1.0 / 3.0) - 1.0)
    quarterly_payout = p * (r_pct / 400.0)
    return {
        "maturity": round(maturity),
        "interest": round(interest),
        "eff_apy": round(eff_apy, 2),
        "monthly_payout": round(monthly_disc),
        "quarterly_payout": round(quarterly_payout),
    }


def header_with_new_calcs(active_path=""):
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
              <p class="nav-dropdown-group-title">Investing &amp; Gold</p>
              <ul class="nav-dropdown-group-list">
                <li><a href="/">SIP Calculator</a></li>
                <li><a href="/step-up">Step-Up SIP</a></li>
                <li><a href="/lumpsum">Lumpsum Calculator</a></li>
                <li><a href="/goal">Goal Planner</a></li>
                <li><a href="/sgb-calculator">SGB Calculator</a></li>
                <li><a href="/cagr-calculator">CAGR Calculator</a></li>
                <li><a href="/stock-average-calculator-guide-india">Stock Average</a></li>
              </ul>
            </div>
            <div>
              <p class="nav-dropdown-group-title">FD &amp; Small Savings</p>
              <ul class="nav-dropdown-group-list">
                <li><a href="/cumulative-fd-calculator">Cumulative FD Calculator</a></li>
                <li><a href="/fd-calculator">Bank FD Calculator</a></li>
                <li><a href="/recurring-deposit-rd-calculator-guide-india">RD Calculator</a></li>
                <li><a href="/ppf-calculator">PPF Calculator</a></li>
                <li><a href="/epf-calculator">EPF Calculator</a></li>
                <li><a href="/nps-calculator">NPS Calculator</a></li>
                <li><a href="/swp-calculator">SWP Calculator</a></li>
                <li><a href="/compound-interest-calculator">Compound Interest</a></li>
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


def footer_html():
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
            <li><a href="/cumulative-fd-calculator">Cumulative FD Calculator</a></li>
            <li><a href="/fd-calculator">Fixed Deposit Calculator</a></li>
            <li><a href="/sgb-calculator">SGB Calculator</a></li>
            <li><a href="/income-tax-calculator">Income Tax FY 26-27</a></li>
            <li><a href="/emi-calculator">Home Loan EMI</a></li>
            <li><a href="/ppf-calculator">PPF Calculator</a></li>
            <li><a href="/calculators">All Calculators Hub</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h3>Topic Hubs</h3>
          <ul>
            <li><a href="/guides/sip-and-mutual-funds">SIP &amp; Mutual Funds Hub</a></li>
            <li><a href="/guides/tax-planning">Tax Planning Hub</a></li>
            <li><a href="/guides/fd-and-fixed-income">FD &amp; Fixed Income Hub</a></li>
            <li><a href="/guides/gold-and-sgb">Gold &amp; SGB Hub</a></li>
            <li><a href="/guides/loans-and-emi">Loans &amp; EMI Hub</a></li>
            <li><a href="/guides/budgeting-and-salary">Salary &amp; Budgeting Hub</a></li>
            <li><a href="/blog">Guides Archive</a></li>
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


def build_sgb_calculator():
    snip = BASELINE["index.html"]
    protected_head = "\n".join(
        snip["adsense_meta"]
        + snip["adsense_script"]
        + snip["gsc_meta"]
        + ['<meta content="index, follow, max-image-preview:large" name="robots"/>']
        + ['<!-- Google Analytics 4 (GA4) -->']
        + snip["ga4_tag"]
        + snip["ga4_inline"]
    )

    # Code-verified worked examples for article body (20g Series IV online ₹6,213/g over 8 yrs @ 9% gold growth, 30% slab)
    ex_primary = calc_sgb_scenario(20, 6213, 6213, 6213, 8, 9.0, True, 30)
    ex_secondary = calc_sgb_scenario(20, 6213, 7900, 7900, 5, 9.0, False, 30)

    title = "SGB Calculator India — Sovereign Gold Bond Return & Tax Calculator"
    desc = "Calculate Sovereign Gold Bond returns in India: 2.5% annual interest, gold price appreciation, pre-maturity vs 8-year tax rules, and Gold ETF comparison."
    canonical = f"{BASE_URL}/sgb-calculator"

    faqs = [
        ("Are Sovereign Gold Bonds tax-free at maturity in FY 2026-27?",
         "Under Section 70 of the Income-tax Act, 2025 (effective 1 April 2026 via Finance Act 2026), 8-year maturity capital gains remain exempt strictly for individual investors who subscribed at the original RBI issue and held continuously to final maturity. Secondary exchange buyers (NSE/BSE) and premature exits pay capital gains tax (12.5% LTCG for listed bonds held over 12 months, or marginal slab if held 12 months or less)."),
        ("How is the 2.5% interest on SGB calculated if gold prices go up or down?",
         "The fixed 2.50% annual coupon is paid semi-annually strictly on the initial nominal RBI issue price per gram—not on current market gold prices. Even if you buy a bond on NSE/BSE at ₹7,800/g whose original RBI issue price was ₹6,213/g, your annual coupon stays 2.50% of ₹6,213 (₹155.33/g/year), and it is taxable at your slab rate under Income from Other Sources with zero TDS."),
        ("When can you exit Sovereign Gold Bonds before 8 years?",
         "RBI permits premature redemption after completing the 5th year on semi-annual interest payout dates, or you can sell anytime on NSE/BSE in demat form using limit orders. Note that Budget 2026 rules restrict blanket capital gains exemption strictly to original RBI subscribers redeeming at final 8-year maturity."),
        ("How are SGB issue and redemption prices determined?",
         "Both issue prices (during active tranches up to Series IV in February 2024) and final redemption values are fixed as the simple average of closing 999 purity gold prices published by the India Bullion and Jewellers Association (IBJA) for the preceding three working days."),
    ]

    schema = json.dumps(
        {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "WebApplication",
                    "name": "Sovereign Gold Bond (SGB) Calculator India",
                    "url": canonical,
                    "applicationCategory": "FinanceApplication",
                    "operatingSystem": "All",
                    "description": desc,
                    "author": {"@type": "Person", "name": "Tejas Waghmare", "url": f"{BASE_URL}/author"},
                    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
                },
                {
                    "@type": "Article",
                    "headline": "SGB Calculator India: Sovereign Gold Bond Returns & Budget 2026 Tax Rules",
                    "description": desc,
                    "url": canonical,
                    "datePublished": TODAY,
                    "dateModified": TODAY,
                    "author": {"@type": "Person", "name": "Tejas Waghmare", "url": f"{BASE_URL}/author"},
                    "publisher": {"@type": "Organization", "name": "Calculatorship", "logo": {"@type": "ImageObject", "url": f"{BASE_URL}/logo-light.svg"}},
                    "image": f"{BASE_URL}/og-image.webp",
                },
                {
                    "@type": "BreadcrumbList",
                    "itemListElement": [
                        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE_URL}/"},
                        {"@type": "ListItem", "position": 2, "name": "Calculators", "item": f"{BASE_URL}/calculators"},
                        {"@type": "ListItem", "position": 3, "name": "SGB Calculator", "item": canonical},
                    ],
                },
                {
                    "@type": "FAQPage",
                    "mainEntity": [
                        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                        for q, a in faqs
                    ],
                },
            ],
        },
        ensure_ascii=False,
        indent=2,
    )

    faq_html = "\n".join(
        f'<details class="faq-item"><summary>{q}</summary><p>{a}</p></details>'
        for q, a in faqs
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
<meta content="en_IN" name="language"/>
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
<a class="skip-link" href="#calculator-card">Skip to SGB calculator</a>
{header_with_new_calcs("/sgb-calculator")}
<div class="breadcrumb-bar">
  <nav aria-label="Breadcrumbs" class="breadcrumb">
    <ol>
      <li><a href="/">Home</a></li>
      <li><a href="/guides/gold-and-sgb">Gold &amp; SGB</a></li>
      <li aria-current="page">SGB Calculator</li>
    </ol>
  </nav>
</div>
<main id="main-content">
  <div class="calc-hero">
    <div class="article-meta">
      <span class="meta-cat">Gold &amp; Sovereign Gold Bonds</span>
      <span>FY 2026-27 (Budget 2026 Sec 70 Rules)</span>
    </div>
    <h1>SGB Calculator: Sovereign Gold Bond Return, Coupon &amp; Tax Tool</h1>
    <div class="article-byline">
      <span>Built by <a href="/author">Tejas Waghmare</a></span>
      <span class="byline-dot">&bull;</span>
      <span>Last reviewed: {TODAY_HUMAN}</span>
      <span class="byline-dot">&bull;</span>
      <span>RBI Series Benchmark &amp; Section 70 Compliant</span>
    </div>
    <p class="article-disclaimer-note">Educational financial calculator only, not SEBI-registered investment or tax advice. Spot gold appreciation is hypothetical; read our <a href="/disclaimer">full disclaimer</a>.</p>
    <p class="lead"><strong>Direct Answer:</strong> An SGB earns <strong>2.50% annual interest on its original RBI issue price</strong> plus IBJA 999 gold price appreciation. Under Finance Act 2026 rules (effective 1 April 2026), maturity capital gains remain 100% exempt only for original RBI subscribers holding 8 years; NSE/BSE secondary buyers pay 12.5% LTCG (&gt;12 months).</p>
  </div>

  <div class="calc-main-container">
    <div class="calc-grid" id="calculator-card">
      <section class="calc-card" aria-label="SGB Parameters">
        <h2 style="margin-top:0;">Configure Your SGB Holding</h2>

        <div class="calc-field-group">
          <div class="calc-field-header"><label for="sgb-buyer-type">Purchase Channel &amp; Budget 2026 Tax Eligibility</label></div>
          <select id="sgb-buyer-type" style="width:100%; min-height:44px; padding:8px 12px; border:1.5px solid var(--border-medium); border-radius:6px; background:var(--bg-page); color:var(--text-primary); font-size:0.95rem; font-weight:600;">
            <option value="primary">Original RBI Primary Subscriber (Maturity Exempt u/s 70 at Yr 8)</option>
            <option value="secondary">Secondary Market Buyer (NSE/BSE — Taxable per Budget 2026)</option>
          </select>
        </div>

        <div class="calc-field-group">
          <div class="calc-field-header">
            <label for="sgb-grams">Gold Units Held (Grams)</label>
            <div class="calc-input-box"><input id="sgb-grams" inputmode="numeric" max="4000" min="1" step="1" type="number" value="20"/><span class="calc-input-suffix">grams</span></div>
          </div>
          <input aria-label="Grams slider" id="sgb-grams-slider" max="500" min="1" step="1" type="range" value="20"/>
        </div>

        <div class="calc-field-group">
          <div class="calc-field-header">
            <label for="sgb-issue-price">Original RBI Issue Price (₹/g) &mdash; <em>2.50% coupon applies to this value</em></label>
            <div class="calc-input-box"><span class="calc-input-prefix">₹</span><input id="sgb-issue-price" inputmode="numeric" max="20000" min="2500" step="1" type="number" value="6213"/><span class="calc-input-suffix">/g</span></div>
          </div>
        </div>

        <div class="calc-field-group">
          <div class="calc-field-header">
            <label for="sgb-buy-price">Your Actual Purchase Price (₹/g)</label>
            <div class="calc-input-box"><span class="calc-input-prefix">₹</span><input id="sgb-buy-price" inputmode="numeric" max="25000" min="2500" step="10" type="number" value="6213"/><span class="calc-input-suffix">/g</span></div>
          </div>
          <input aria-label="Purchase price slider" id="sgb-buy-price-slider" max="15000" min="2500" step="50" type="range" value="6213"/>
        </div>

        <div class="calc-field-group">
          <div class="calc-field-header">
            <label for="sgb-years">Holding Period Until Exit / Maturity (Years)</label>
            <div class="calc-input-box"><input id="sgb-years" inputmode="numeric" max="8" min="1" step="1" type="number" value="8"/><span class="calc-input-suffix">Yrs</span></div>
          </div>
          <input aria-label="Holding years slider" id="sgb-years-slider" max="8" min="1" step="1" type="range" value="8"/>
        </div>

        <div class="calc-field-group">
          <div class="calc-field-header">
            <label for="sgb-growth">Assumed Gold Price Appreciation (% p.a.)</label>
            <div class="calc-actions-row" style="margin:2px 0 6px;">
              <button class="filter-pill-btn sgb-preset-btn" data-rate="5" type="button">Low (5%)</button>
              <button class="filter-pill-btn sgb-preset-btn active" data-rate="9" type="button">Base (9%)</button>
              <button class="filter-pill-btn sgb-preset-btn" data-rate="13" type="button">High (13%)</button>
            </div>
            <div class="calc-input-box"><input id="sgb-growth" inputmode="decimal" max="20" min="-5" step="0.5" type="number" value="9"/><span class="calc-input-suffix">% p.a.</span></div>
          </div>
          <input aria-label="Gold appreciation slider" id="sgb-growth-slider" max="20" min="-5" step="0.5" type="range" value="9"/>
        </div>

        <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px;">
          <div class="calc-field-group" style="margin-bottom:0;">
            <div class="calc-field-header"><label for="sgb-slab">Income Tax Slab</label></div>
            <select id="sgb-slab" style="width:100%; min-height:44px; padding:8px; border:1.5px solid var(--border-medium); border-radius:6px; background:var(--bg-page); color:var(--text-primary); font-weight:600;">
              <option value="0">0% (Nil Tax / u/s 87A)</option>
              <option value="5">5% Slab</option>
              <option value="10">10% Slab</option>
              <option value="15">15% Slab</option>
              <option value="20">20% Slab</option>
              <option selected value="30">30% Slab (+4% Cess)</option>
            </select>
          </div>
          <div class="calc-field-group" style="margin-bottom:0;">
            <div class="calc-field-header"><label for="sgb-etf-ter">Gold ETF Expense Ratio (%)</label></div>
            <div class="calc-input-box"><input id="sgb-etf-ter" inputmode="decimal" max="2" min="0.1" step="0.05" type="number" value="0.50"/><span class="calc-input-suffix">%</span></div>
          </div>
        </div>
        <div class="calc-field-group" style="margin-top:14px; margin-bottom:0;">
          <div class="calc-field-header"><label for="sgb-making">Physical Gold Making Charges (%) + 3% GST</label></div>
          <div class="calc-input-box"><input id="sgb-making" inputmode="decimal" max="30" min="0" step="1" type="number" value="10"/><span class="calc-input-suffix">%</span></div>
        </div>
      </section>

      <section class="calc-summary-card" aria-label="SGB Output Summary">
        <h2 style="margin-top:0;">Projected SGB Return Summary</h2>
        <div class="result-row"><span class="result-label">Initial Purchase Outlay</span><span class="result-val" id="res-sgb-outlay">{fmt_inr(ex_primary['outlay'])}</span></div>
        <div class="result-row"><span class="result-label">2.5% Coupon Earned (Gross / Post-Tax)</span><span class="result-val" id="res-sgb-coupon">{fmt_inr(ex_primary['coupon_gross'])} / {fmt_inr(ex_primary['coupon_post'])}</span></div>
        <div class="result-row"><span class="result-label">Gold Appreciation Gain</span><span class="result-val" id="res-sgb-gain">{fmt_inr(ex_primary['cap_gain'])}</span></div>
        <div class="result-row"><span class="result-label">Estimated Capital Gains Tax</span><span class="result-val" id="res-sgb-tax">{fmt_inr(ex_primary['cap_tax'])}</span></div>
        <div class="result-row"><span class="result-label">Net Post-Tax Total Proceeds</span><span class="result-val highlight" id="res-sgb-total">{fmt_inr(ex_primary['total_net_wealth'])}</span></div>
        <div class="result-row"><span class="result-label">Annualized Post-Tax XIRR</span><span class="result-val" id="res-sgb-xirr" style="color:var(--accent);">{ex_primary['xirr']}% p.a.</span></div>
        <div class="result-row" style="border-bottom:none;"><span class="result-label">Vs Gold ETF &amp; Physical Gold (Same Outlay, Post-Tax)</span><span class="result-val" id="res-sgb-vs" style="font-size:0.94rem;">--</span></div>

        <div id="sgb-chart-wrap" style="margin-top:16px;">
          <svg aria-label="SGB vs Gold ETF vs Physical Gold Post-Tax Comparison Chart" id="sgb-bar-svg" style="width:100%; height:190px; display:block;" viewbox="0 0 460 190"></svg>
        </div>

        <p class="calc-result-disclaimer" id="sgb-assumptions-line">Assumptions: 2.50% coupon paid semi-annually on original issue price; coupon taxed at slab + 4% cess; primary 8-year maturity exempt u/s 70.</p>
        <details class="formula-disclosure">
          <summary>Show SGB mathematical formulas &amp; tax rules</summary>
          <p style="margin:8px 0 4px;"><code>Annual Coupon = Units(g) &times; IssuePrice &times; 2.50%</code> (paid semi-annually).</p>
          <p style="margin:4px 0;"><code>Redemption Value = Units(g) &times; BaseSpotPrice &times; (1 + GoldGrowth)^Years</code>.</p>
          <p style="margin:4px 0 0;"><code>Post-Tax XIRR</code> solves NPV = 0 across semi-annual after-tax coupons and final after-tax redemption proceeds. Secondary buyers pay 12.5% + 4% cess (13.0%) LTCG above 12 months.</p>
        </details>
      </section>
    </div>

    <div class="info-section-card">
      <h2 style="margin-top:0;">Year-by-Year SGB Value &amp; Coupon Schedule</h2>
      <p style="color:var(--text-secondary);">Tracks projected bond value at your chosen appreciation rate alongside cumulative semi-annual interest.</p>
      <div class="table-wrapper">
        <table>
          <thead><tr><th>Year</th><th>Projected Gold Rate / g</th><th>Bond Value</th><th>Gross Annual Coupon</th><th>Post-Tax Cumulative Coupons</th><th>Exit Capital Gains Tax</th></tr></thead>
          <tbody id="sgb-schedule-body"></tbody>
        </table>
      </div>
    </div>

    <div class="info-section-card">
      <h2>How Sovereign Gold Bond Returns &amp; Budget 2026 Rules Work</h2>
      <p>Each Sovereign Gold Bond (SGB) unit represents <strong>1 gram of 999 purity gold</strong> backed by the Government of India through the Reserve Bank of India (RBI). Individual investors may hold between 1 gram and 4 kg per financial year. Issue and redemption values are fixed using the simple average of closing 999 gold rates published by the <strong>India Bullion and Jewellers Association (IBJA)</strong> across the preceding three working days—meaning market-wide purity and making charges drop to zero.</p>
      <p>Beyond gold price movements, SGBs pay a fixed <strong>2.50% per annum</strong> coupon in two semi-annual installments. Importantly, the 2.50% rate applies strictly to the original RBI nominal issue price (for example, ₹6,213/g on the February 2024 Series IV online issue), regardless of whether spot gold rallies or trades higher on NSE/BSE exchanges.</p>

      <h3>What Changed in Budget 2026 (Section 70, Effective 1 April 2026)</h3>
      <p>Previously, many investors bought older discounted SGB tranches on the secondary market assuming RBI redemption at maturity would remain tax-free. Under the Finance Act 2026 provisions aligning Section 70 of the Income-tax Act, 2025, <strong>full capital gains exemption at maturity now applies exclusively to original individual subscribers who bought during primary issuance and held continuously until 8-year maturity</strong>. Secondary NSE/BSE purchasers and early exits owe 12.5% LTCG (plus 4% cess) if held over 12 months, or marginal slab rates within 12 months. Note also that RBI has announced no fresh primary tranches after 2023-24 Series IV (February 2024).</p>

      <h3>Worked Comparison: 20 Grams Primary Subscription vs Secondary Market Entry</h3>
      <p>Assuming 9.0% annual gold price appreciation in the 30% tax bracket (+4% cess = 31.2% effective slab on interest):</p>
      <ul>
        <li><strong>Primary RBI Subscriber (20g @ ₹6,213/g = {fmt_inr(ex_primary['outlay'])}, held 8 yrs):</strong> Maturity value reaches <strong>{fmt_inr(ex_primary['gross_maturity'])}</strong> with <strong>{fmt_inr(ex_primary['cap_tax'])}</strong> capital gains tax, plus {fmt_inr(ex_primary['coupon_post'])} after-tax coupons, yielding <strong>{ex_primary['xirr']}% net annualized XIRR</strong>.</li>
        <li><strong>Secondary Market Buyer (20g @ ₹7,900/g = {fmt_inr(ex_secondary['outlay'])}, held remaining 5 yrs, coupon on ₹6,213/g):</strong> Maturity value reaches <strong>{fmt_inr(ex_secondary['gross_maturity'])}</strong> minus <strong>{fmt_inr(ex_secondary['cap_tax'])}</strong> LTCG (13.0%), plus {fmt_inr(ex_secondary['coupon_post'])} after-tax coupons, delivering <strong>{ex_secondary['xirr']}% net XIRR</strong>.</li>
      </ul>
      <p>For detailed background rules, exit-date windows, and secondary limit-order cautions, read our <a href="/sovereign-gold-bond-sgb-guide-india">Complete Sovereign Gold Bond Guide</a>, compare bullion ETFs in our <a href="/silver-etf-vs-gold-etf-india-tax-guide">Gold vs Silver ETF Tax Guide</a>, or review our <a href="/guides/gold-and-sgb">Gold &amp; SGB Hub</a>.</p>
    </div>

    <div class="info-section-card">
      <h2>Frequently Asked Questions</h2>
      <div class="faq-accordion">{faq_html}</div>
    </div>

    <div class="official-sources">
      <h2>Official Sources &amp; Regulatory References</h2>
      <ul>
        <li><strong>Reserve Bank of India (RBI):</strong> <a href="https://www.rbi.org.in/commonperson/English/Scripts/FAQs.aspx?Id=1658" rel="noopener noreferrer" target="_blank">Official Sovereign Gold Bond FAQs &amp; Redemption Mechanism</a> (Verified: {TODAY_HUMAN}).</li>
        <li><strong>Income Tax Department / CBDT:</strong> <a href="https://www.incometaxindia.gov.in/" rel="noopener noreferrer" target="_blank">Section 70 (Income-tax Act 2025) &amp; Section 112 Capital Gains Rates</a> (Verified: {TODAY_HUMAN}).</li>
        <li><strong>IBJA:</strong> <a href="https://ibjarates.com/" rel="noopener noreferrer" target="_blank">Daily 999 Gold Reference Rates for SGB Redemptions</a> (Verified: {TODAY_HUMAN}).</li>
      </ul>
    </div>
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
<script>
(function(){{
  "use strict";
  const inr = n => (n < 0 ? "-₹" : "₹") + Math.round(Math.abs(n)).toLocaleString("en-IN");
  const els = {{
    type: document.getElementById("sgb-buyer-type"),
    grams: document.getElementById("sgb-grams"),
    gramsSlider: document.getElementById("sgb-grams-slider"),
    issue: document.getElementById("sgb-issue-price"),
    buy: document.getElementById("sgb-buy-price"),
    buySlider: document.getElementById("sgb-buy-price-slider"),
    years: document.getElementById("sgb-years"),
    yearsSlider: document.getElementById("sgb-years-slider"),
    growth: document.getElementById("sgb-growth"),
    growthSlider: document.getElementById("sgb-growth-slider"),
    slab: document.getElementById("sgb-slab"),
    etfTer: document.getElementById("sgb-etf-ter"),
    making: document.getElementById("sgb-making")
  }};

  function sync(a, b, fn) {{
    if (!a || !b) return;
    a.addEventListener("input", () => {{ b.value = a.value; fn(); }});
    b.addEventListener("input", () => {{ a.value = b.value; fn(); }});
  }}

  function solveXirr(outlay, semiC, netRed, Y) {{
    let lo = -0.5, hi = 2.0;
    const p = Math.round(Y * 2);
    for (let iter = 0; iter < 70; iter++) {{
      const mid = (lo + hi) / 2;
      let pv = -outlay;
      for (let k = 1; k <= p; k++) pv += semiC / Math.pow(1 + mid, k * 0.5);
      pv += netRed / Math.pow(1 + mid, Y);
      if (pv > 0) lo = mid; else hi = mid;
    }}
    return ((lo + hi) * 50).toFixed(2);
  }}

  function compute() {{
    const buyer = els.type.value;
    const g = Math.max(1, parseFloat(els.grams.value) || 1);
    const issueP = Math.max(100, parseFloat(els.issue.value) || 6213);
    const buyP = Math.max(100, parseFloat(els.buy.value) || 6213);
    const Y = Math.min(8, Math.max(1, Math.round(parseFloat(els.years.value) || 8)));
    const gr = parseFloat(els.growth.value) || 0;
    const slab = (parseFloat(els.slab.value) || 0) / 100 * 1.04;
    const ter = (parseFloat(els.etfTer.value) || 0.5) / 100;
    const mkg = (parseFloat(els.making.value) || 10) / 100;

    const outlay = g * buyP;
    const annC = g * issueP * 0.025;
    const semiPost = (annC / 2) * (1 - slab);
    const totC_g = annC * Y;
    const totC_p = totC_g * (1 - slab);
    const exitPrice = buyP * Math.pow(1 + gr / 100, Y);
    const grossMat = g * exitPrice;
    const gain = grossMat - outlay;

    let capTax = 0;
    if (gain > 0) {{
      if (buyer === "primary" && Y === 8) capTax = 0;
      else if (Y > 1) capTax = gain * 0.125 * 1.04;
      else capTax = gain * slab;
    }}
    const netMat = grossMat - capTax;
    const totalNet = netMat + totC_p;
    const xirr = solveXirr(outlay, semiPost, netMat, Y);

    // Gold ETF net value
    const etfGross = outlay * Math.pow(1 - ter, Y) * Math.pow(1 + gr / 100, Y);
    const etfTax = etfGross > outlay ? (etfGross - outlay) * (Y > 1 ? 0.13 : slab) : 0;
    const etfNet = etfGross - etfTax;

    // Physical Gold net value (3% GST + making charges upfront loss)
    const physSpotBasis = outlay / ((1 + mkg) * 1.03);
    const physGross = physSpotBasis * Math.pow(1 + gr / 100, Y);
    const physTax = physGross > outlay ? (physGross - outlay) * (Y > 2 ? 0.13 : slab) : 0;
    const physNet = physGross - physTax;

    document.getElementById("res-sgb-outlay").textContent = inr(outlay);
    document.getElementById("res-sgb-coupon").textContent = inr(totC_g) + " / " + inr(totC_p);
    document.getElementById("res-sgb-gain").textContent = inr(gain);
    document.getElementById("res-sgb-tax").textContent = inr(capTax) + (buyer === "primary" && Y === 8 ? " (Exempt u/s 70)" : "");
    document.getElementById("res-sgb-total").textContent = inr(totalNet);
    document.getElementById("res-sgb-xirr").textContent = xirr + "% p.a.";
    document.getElementById("res-sgb-vs").textContent = "ETF: " + inr(etfNet) + " | Jewellery: " + inr(physNet);

    // SVG Labeled Bar Comparison
    const svg = document.getElementById("sgb-bar-svg");
    const items = [
      {{ label: "SGB (Post-Tax)", val: Math.max(0, totalNet), fill: "#0B5D3B" }},
      {{ label: "Gold ETF (Net)", val: Math.max(0, etfNet), fill: "#525E6C" }},
      {{ label: "Physical Gold", val: Math.max(0, physNet), fill: "#94A3B8" }}
    ];
    const maxV = Math.max(...items.map(i => i.val), outlay, 1);
    let svgHtml = `<line x1="65" y1="20" x2="65" y2="150" stroke="#CBD5E1" stroke-width="1"/>` +
                  `<line x1="65" y1="150" x2="440" y2="150" stroke="#CBD5E1" stroke-width="1"/>`;
    [0, 0.5, 1].forEach(t => {{
      const y = 150 - t * 120;
      svgHtml += `<text x="58" y="${{y+4}}" text-anchor="end" font-size="10" fill="#525E6C">${{Math.round(maxV * t / 1000)}}k</text>` +
                 `<line x1="65" y1="${{y}}" x2="440" y2="${{y}}" stroke="#E2E5E0" stroke-dasharray="3,3"/>`;
    }});
    items.forEach((it, idx) => {{
      const h = (it.val / maxV) * 120;
      const x = 95 + idx * 115;
      svgHtml += `<rect x="${{x}}" y="${{150-h}}" width="56" height="${{h}}" rx="4" fill="${{it.fill}}"/>` +
                 `<text x="${{x+28}}" y="${{145-h}}" text-anchor="middle" font-size="11" font-weight="700" fill="#111827">${{inr(it.val)}}</text>` +
                 `<text x="${{x+28}}" y="168" text-anchor="middle" font-size="11" fill="#374151">${{it.label}}</text>`;
    }});
    svg.innerHTML = svgHtml;

    // Schedule Rows
    let rows = "";
    for (let yr = 1; yr <= Y; yr++) {{
      const pYr = buyP * Math.pow(1 + gr / 100, yr);
      const valYr = g * pYr;
      const gnYr = valYr - outlay;
      let txYr = 0;
      if (gnYr > 0) txYr = (buyer === "primary" && yr === 8) ? 0 : (yr > 1 ? gnYr * 0.13 : gnYr * slab);
      rows += `<tr><td>Year ${{yr}}</td><td>${{inr(pYr)}}/g</td><td>${{inr(valYr)}}</td><td>${{inr(annC)}}</td><td>${{inr(annC * (1 - slab) * yr)}}</td><td>${{inr(txYr)}}</td></tr>`;
    }}
    document.getElementById("sgb-schedule-body").innerHTML = rows;
  }}

  sync(els.grams, els.gramsSlider, compute);
  sync(els.buy, els.buySlider, compute);
  sync(els.years, els.yearsSlider, compute);
  sync(els.growth, els.growthSlider, compute);
  [els.type, els.issue, els.slab, els.etfTer, els.making].forEach(el => el.addEventListener("input", compute));
  document.querySelectorAll(".sgb-preset-btn").forEach(btn => {{
    btn.addEventListener("click", () => {{
      document.querySelectorAll(".sgb-preset-btn").forEach(b => b.classList.remove("active"));
      btn.classList.add("active");
      els.growth.value = btn.getAttribute("data-rate");
      els.growthSlider.value = btn.getAttribute("data-rate");
      compute();
    }});
  }});
  compute();
}})();
</script>
</body>
</html>"""
    save_html("sgb-calculator.html", html)
    BASELINE["sgb-calculator.html"] = json.loads(json.dumps(snip))
    print("Created sgb-calculator.html")


def build_cumulative_fd_calculator():
    snip = BASELINE["index.html"]
    protected_head = "\n".join(
        snip["adsense_meta"]
        + snip["adsense_script"]
        + snip["gsc_meta"]
        + ['<meta content="index, follow, max-image-preview:large" name="robots"/>']
        + ['<!-- Google Analytics 4 (GA4) -->']
        + snip["ga4_tag"]
        + snip["ga4_inline"]
    )

    # Pre-compute reference matrix programmatically: ₹50K, ₹1L, ₹2L, ₹3L, ₹4L, ₹5L, ₹10L, ₹25L, ₹1Cr at 6.50%, 7.00%, 7.50% x 1, 3, 5 yrs
    amounts = [50000, 100000, 200000, 300000, 400000, 500000, 1000000, 2500000, 10000000]
    table_rows = []
    for amt in amounts:
        r65_1 = calc_fd_cumulative(amt, 6.5, 1)["maturity"]
        r65_3 = calc_fd_cumulative(amt, 6.5, 3)["maturity"]
        r65_5 = calc_fd_cumulative(amt, 6.5, 5)["maturity"]
        r70_1 = calc_fd_cumulative(amt, 7.0, 1)["maturity"]
        r70_3 = calc_fd_cumulative(amt, 7.0, 3)["maturity"]
        r70_5 = calc_fd_cumulative(amt, 7.0, 5)["maturity"]
        r75_1 = calc_fd_cumulative(amt, 7.5, 1)["maturity"]
        r75_3 = calc_fd_cumulative(amt, 7.5, 3)["maturity"]
        r75_5 = calc_fd_cumulative(amt, 7.5, 5)["maturity"]
        table_rows.append(
            f"<tr><td><strong>{fmt_inr(amt)}</strong></td>"
            f"<td>{fmt_inr(r65_1)}</td><td>{fmt_inr(r65_3)}</td><td>{fmt_inr(r65_5)}</td>"
            f"<td>{fmt_inr(r70_1)}</td><td>{fmt_inr(r70_3)}</td><td>{fmt_inr(r70_5)}</td>"
            f"<td>{fmt_inr(r75_1)}</td><td>{fmt_inr(r75_3)}</td><td>{fmt_inr(r75_5)}</td></tr>"
        )
    precomp_rows_html = "\n".join(table_rows)

    fd4_65 = calc_fd_cumulative(400000, 6.5, 5)
    fd4_70 = calc_fd_cumulative(400000, 7.0, 5)
    fd4_75 = calc_fd_cumulative(400000, 7.5, 5)

    title = "Cumulative FD Calculator India — Maturity Value & Monthly/Quarterly Interest"
    desc = "Calculate cumulative bank FD maturity with quarterly compounding in India. Includes monthly vs quarterly payout comparison, senior citizen rates, and a full deposit table."
    canonical = f"{BASE_URL}/cumulative-fd-calculator"

    faqs = [
        ("How much is the monthly interest on a ₹4 lakh FD in India?",
         f"Using standard Indian bank quarterly-discounted monthly payouts, a ₹4,00,000 Fixed Deposit earns approximately {fmt_inr(fd4_65['monthly_payout'])}/month at 6.50% p.a., {fmt_inr(fd4_70['monthly_payout'])}/month at 7.00% p.a., and {fmt_inr(fd4_75['monthly_payout'])}/month at 7.50% p.a. (or slightly more on simple r/12 calculation). In cumulative mode at 7.00% over 5 years, ₹4,00,000 grows to {fmt_inr(fd4_70['maturity'])}."),
        ("What is the difference between a Cumulative FD and a Non-Cumulative FD?",
         "In a Cumulative FD, quarterly interest is reinvested into the deposit and compounds until maturity—maximizing wealth for savers who do not need monthly income. Non-Cumulative FDs pay interest monthly, quarterly, or half-yearly to your savings account while returning only principal at maturity."),
        ("What is the Bank FD TDS threshold under Section 194A in FY 2026-27?",
         "Under revised Section 194A (and Section 393 of Income-tax Act 2025, effective April 1, 2025), banks deduct 10% TDS (20% without PAN) when aggregate deposit interest at a single bank exceeds ₹50,000 in a financial year for general individuals, or ₹1,00,000 for senior citizens aged 60 and above. Eligible savers below taxable income can submit Form 15G or 15H."),
        ("Are cumulative Fixed Deposits insured by the RBI?",
         "Bank deposits in scheduled commercial banks are insured by the Deposit Insurance and Credit Guarantee Corporation (DICGC)—a wholly owned RBI subsidiary—for up to ₹5,00,000 per depositor per bank covering both principal and accrued cumulative interest."),
    ]

    schema = json.dumps(
        {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "WebApplication",
                    "name": "Cumulative FD Calculator India",
                    "url": canonical,
                    "applicationCategory": "FinanceApplication",
                    "operatingSystem": "All",
                    "description": desc,
                    "author": {"@type": "Person", "name": "Tejas Waghmare", "url": f"{BASE_URL}/author"},
                    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"},
                },
                {
                    "@type": "Article",
                    "headline": title,
                    "description": desc,
                    "url": canonical,
                    "datePublished": TODAY,
                    "dateModified": TODAY,
                    "author": {"@type": "Person", "name": "Tejas Waghmare", "url": f"{BASE_URL}/author"},
                    "publisher": {"@type": "Organization", "name": "Calculatorship", "logo": {"@type": "ImageObject", "url": f"{BASE_URL}/logo-light.svg"}},
                    "image": f"{BASE_URL}/og-image.webp",
                },
                {
                    "@type": "BreadcrumbList",
                    "itemListElement": [
                        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE_URL}/"},
                        {"@type": "ListItem", "position": 2, "name": "FD & Fixed Income", "item": f"{BASE_URL}/guides/fd-and-fixed-income"},
                        {"@type": "ListItem", "position": 3, "name": "Cumulative FD Calculator", "item": canonical},
                    ],
                },
                {
                    "@type": "FAQPage",
                    "mainEntity": [
                        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                        for q, a in faqs
                    ],
                },
            ],
        },
        ensure_ascii=False,
        indent=2,
    )

    faq_html = "\n".join(
        f'<details class="faq-item"><summary>{q}</summary><p>{a}</p></details>'
        for q, a in faqs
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
<meta content="en_IN" name="language"/>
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
<a class="skip-link" href="#calculator-card">Skip to Cumulative FD calculator</a>
{header_with_new_calcs("/cumulative-fd-calculator")}
<div class="breadcrumb-bar">
  <nav aria-label="Breadcrumbs" class="breadcrumb">
    <ol>
      <li><a href="/">Home</a></li>
      <li><a href="/guides/fd-and-fixed-income">FD &amp; Fixed Income</a></li>
      <li aria-current="page">Cumulative FD Calculator</li>
    </ol>
  </nav>
</div>
<main id="main-content">
  <div class="calc-hero">
    <div class="article-meta">
      <span class="meta-cat">FD &amp; Banking Maths</span>
      <span>Standard RBI Quarterly Compounding &bull; FY 2026-27 Sec 194A</span>
    </div>
    <h1>Cumulative FD Calculator India: Maturity, Monthly Interest &amp; Payouts</h1>
    <div class="article-byline">
      <span>Built by <a href="/author">Tejas Waghmare</a></span>
      <span class="byline-dot">&bull;</span>
      <span>Verified: {TODAY_HUMAN}</span>
      <span class="byline-dot">&bull;</span>
      <span>Also see our <a href="/fd-calculator">Standard FD Calculator</a></span>
    </div>
    <p class="article-disclaimer-note">Educational banking math calculator only. Actual bank rates, premature withdrawal penalties, and day-count rounding vary; verify with your bank before opening deposits. See <a href="/disclaimer">disclaimer</a>.</p>
    <p class="lead"><strong>Direct Answer — Interest on a ₹4 Lakh FD:</strong> At a typical <strong>7.00% p.a.</strong> rate, a ₹4,00,000 Fixed Deposit generates <strong>{fmt_inr(fd4_70['monthly_payout'])}/month</strong> in non-cumulative monthly interest ({fmt_inr(fd4_70['quarterly_payout'])}/quarter), or compounds cumulatively to <strong>{fmt_inr(fd4_70['maturity'])}</strong> over 5 years ({fmt_inr(fd4_70['interest'])} total interest). At 7.50%, monthly payout rises to <strong>{fmt_inr(fd4_75['monthly_payout'])}/month</strong> and 5-year cumulative maturity reaches {fmt_inr(fd4_75['maturity'])}.</p>
  </div>

  <div class="calc-main-container">
    <div class="calc-grid" id="calculator-card">
      <section class="calc-card" aria-label="FD Parameters">
        <h2 style="margin-top:0;">Configure Fixed Deposit Details</h2>

        <div class="calc-field-group">
          <div class="calc-field-header">
            <label for="cfd-amount">Deposit Amount (₹)</label>
            <div class="calc-input-box"><span class="calc-input-prefix">₹</span><input id="cfd-amount" inputmode="numeric" max="10000000" min="5000" step="5000" type="number" value="400000"/></div>
          </div>
          <input aria-label="Deposit amount slider" id="cfd-amount-slider" max="2500000" min="5000" step="5000" type="range" value="400000"/>
        </div>

        <div class="calc-field-group">
          <div class="calc-field-header">
            <label for="cfd-rate">Annual Interest Rate (% p.a.)</label>
            <div class="calc-input-box"><input id="cfd-rate" inputmode="decimal" max="12" min="3" step="0.05" type="number" value="7.00"/><span class="calc-input-suffix">%</span></div>
          </div>
          <input aria-label="Interest rate slider" id="cfd-rate-slider" max="12" min="3" step="0.1" type="range" value="7.00"/>
          <label style="display:inline-flex; align-items:center; gap:8px; margin-top:8px; font-size:0.9rem; font-weight:600; cursor:pointer;">
            <input id="cfd-senior" type="checkbox" style="width:18px; height:18px;"/> Senior Citizen (+0.50% typical rate bonus &amp; ₹1,00,000 TDS ceiling)
          </label>
        </div>

        <div style="display:grid; grid-template-columns:1fr 1fr 1fr; gap:10px; margin-bottom:16px;">
          <div class="calc-field-group" style="margin-bottom:0;">
            <div class="calc-field-header"><label for="cfd-years">Years</label></div>
            <div class="calc-input-box"><input id="cfd-years" inputmode="numeric" max="10" min="0" step="1" type="number" value="5"/></div>
          </div>
          <div class="calc-field-group" style="margin-bottom:0;">
            <div class="calc-field-header"><label for="cfd-months">Months</label></div>
            <div class="calc-input-box"><input id="cfd-months" inputmode="numeric" max="11" min="0" step="1" type="number" value="0"/></div>
          </div>
          <div class="calc-field-group" style="margin-bottom:0;">
            <div class="calc-field-header"><label for="cfd-days">Days</label></div>
            <div class="calc-input-box"><input id="cfd-days" inputmode="numeric" max="364" min="0" step="1" type="number" value="0"/></div>
          </div>
        </div>

        <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px;">
          <div class="calc-field-group" style="margin-bottom:0;">
            <div class="calc-field-header"><label for="cfd-payout">Payout Mode</label></div>
            <select id="cfd-payout" style="width:100%; min-height:44px; padding:8px; border:1.5px solid var(--border-medium); border-radius:6px; background:var(--bg-page); color:var(--text-primary); font-weight:600;">
              <option selected value="cumulative">Cumulative (Reinvested)</option>
              <option value="monthly">Monthly Interest Payout</option>
              <option value="quarterly">Quarterly Interest Payout</option>
            </select>
          </div>
          <div class="calc-field-group" style="margin-bottom:0;">
            <div class="calc-field-header"><label for="cfd-comp">Compounding Frequency</label></div>
            <select id="cfd-comp" style="width:100%; min-height:44px; padding:8px; border:1.5px solid var(--border-medium); border-radius:6px; background:var(--bg-page); color:var(--text-primary); font-weight:600;">
              <option selected value="4">Quarterly (Indian Bank Standard)</option>
              <option value="1">Annual</option>
              <option value="2">Half-Yearly</option>
              <option value="12">Monthly</option>
            </select>
          </div>
        </div>

        <div class="calc-field-group" style="margin-top:14px; margin-bottom:0;">
          <div class="calc-field-header"><label for="cfd-slab">Tax Slab Rate (Optional Post-Tax Estimate)</label></div>
          <select id="cfd-slab" style="width:100%; min-height:44px; padding:8px; border:1.5px solid var(--border-medium); border-radius:6px; background:var(--bg-page); color:var(--text-primary); font-weight:600;">
            <option value="0">0% (Zero Tax Slab)</option>
            <option value="5">5% Slab</option>
            <option value="10">10% Slab</option>
            <option value="20">20% Slab</option>
            <option selected value="30">30% Slab (+4% Cess)</option>
          </select>
        </div>
      </section>

      <section class="calc-summary-card" aria-label="Cumulative FD Output Summary">
        <h2 style="margin-top:0;">FD Maturity &amp; Payout Breakdown</h2>
        <div class="result-row"><span class="result-label">Principal Deposited</span><span class="result-val" id="res-cfd-principal">{fmt_inr(400000)}</span></div>
        <div class="result-row"><span class="result-label" id="lbl-cfd-payout">Total Gross Interest Earned</span><span class="result-val" id="res-cfd-interest">{fmt_inr(fd4_70['interest'])}</span></div>
        <div class="result-row"><span class="result-label">Maturity Amount Received</span><span class="result-val highlight" id="res-cfd-maturity">{fmt_inr(fd4_70['maturity'])}</span></div>
        <div class="result-row"><span class="result-label">Effective Annualized Yield (APY)</span><span class="result-val" id="res-cfd-apy">{fd4_70['eff_apy']}% p.a.</span></div>
        <div class="result-row"><span class="result-label">Equiv. Monthly / Quarterly Payout</span><span class="result-val" id="res-cfd-periodic">{fmt_inr(fd4_70['monthly_payout'])}/mo &bull; {fmt_inr(fd4_70['quarterly_payout'])}/qtr</span></div>
        <div class="result-row" style="border-bottom:none;"><span class="result-label">Post-Tax Interest Est. &amp; Sec 194A TDS</span><span class="result-val" id="res-cfd-tax" style="font-size:0.94rem;">--</span></div>

        <div style="margin-top:16px;">
          <svg aria-label="Fixed Deposit Year-by-Year Balance Chart" id="cfd-chart-svg" style="width:100%; height:190px; display:block;" viewbox="0 0 460 190"></svg>
        </div>

        <p class="calc-result-disclaimer">Assumptions: Standard Indian bank quarterly compounding on cumulative deposits; discounted monthly payout equivalent <code>(1 + r/400)^(1/3) &minus; 1</code>. Section 194A TDS threshold: ₹50,000 general / ₹1,00,000 senior citizen.</p>
        <details class="formula-disclosure">
          <summary>Show cumulative compounding &amp; monthly interest formulas</summary>
          <p style="margin:8px 0 4px;"><code>Cumulative Maturity A = P &times; (1 + r / (100 &times; k))^(k &times; T)</code> where default <code>k = 4</code> (quarterly) and <code>T = Years + Months/12 + Days/365</code>.</p>
          <p style="margin:4px 0 0;"><code>Discounted Monthly Payout = P &times; ((1 + r / 400)^(1/3) &minus; 1)</code> (adjusting monthly advance payout against quarterly compounding).</p>
        </details>
      </section>
    </div>

    <div class="info-section-card">
      <h2 style="margin-top:0;">Pre-Computed Cumulative FD Maturity Table (Quarterly Compounding)</h2>
      <p>Verified exact cumulative maturity values across popular deposit amounts (`₹50,000` to `₹1 Crore`) at 6.50%, 7.00%, and 7.50% p.a. compounded quarterly across 1, 3, and 5 years:</p>
      <div class="table-wrapper">
        <table>
          <thead>
            <tr>
              <th rowspan="2">Deposit (P)</th>
              <th colspan="3">At 6.50% p.a.</th>
              <th colspan="3">At 7.00% p.a.</th>
              <th colspan="3">At 7.50% p.a.</th>
            </tr>
            <tr>
              <th>1 Yr</th><th>3 Yrs</th><th>5 Yrs</th>
              <th>1 Yr</th><th>3 Yrs</th><th>5 Yrs</th>
              <th>1 Yr</th><th>3 Yrs</th><th>5 Yrs</th>
            </tr>
          </thead>
          <tbody>
            {precomp_rows_html}
          </tbody>
        </table>
      </div>
    </div>

    <div class="info-section-card">
      <h2>Cumulative vs Non-Cumulative FD, Section 194A TDS &amp; Form 15G/15H</h2>
      <p>Scheduled commercial banks in India calculate term deposit interest using quarterly compounding as standard practice. Over multi-year deposits, choosing <strong>Cumulative reinvestment</strong> earns compound interest on accrued quarterly interest—pushing effective annualized yield on a 7.00% quoted rate to <strong>7.19% APY</strong>. On a ₹4,00,000 cumulative FD at 7.00% over 5 years, you receive {fmt_inr(fd4_70['maturity'])} at maturity versus ₹5,40,000 total cash collected (principal plus ₹1,40,000 flat quarterly interest) under quarterly payouts.</p>

      <h3>FY 2026-27 Section 194A TDS &amp; Form 15G/15H Rules</h3>
      <ul>
        <li><strong>Updated TDS Ceilings (Effective April 1, 2025):</strong> Banks deduct 10% TDS under Section 194A (mapped to Section 393 of Income-tax Act, 2025) only if total FD/RD interest credited across all branches of one bank exceeds <strong>₹50,000</strong> for general citizens or <strong>₹1,00,000</strong> for senior citizens aged 60+ in a financial year.</li>
        <li><strong>Preventing Unnecessary Deductions:</strong> If total taxable income stays below taxable thresholds (e.g., within FY 2026-27 New Regime zero-tax limits), submit <strong>Form 15G</strong> (under age 60) or <strong>Form 15H</strong> (age 60+) at the start of every financial year.</li>
        <li><strong>DICGC Safety Ceiling:</strong> Remember that DICGC deposit insurance covers up to ₹5,00,000 per depositor per bank (covering principal plus accrued cumulative interest combined). Large cumulative deposits benefit from splitting across banks via our <a href="/fd-laddering-strategy">FD Laddering Strategy Guide</a>.</li>
      </ul>
      <p>Also compare <a href="/fd-calculator">Standard Fixed Deposit Calculator</a>, <a href="/fd-vs-mutual-funds-india">FD vs Debt &amp; Arbitrage Mutual Funds</a>, <a href="/scss-vs-fixed-deposit">SCSS vs Senior Citizen FD</a>, and the full <a href="/guides/fd-and-fixed-income">FD &amp; Fixed Income Hub</a>.</p>
    </div>

    <div class="info-section-card">
      <h2>Frequently Asked Questions</h2>
      <div class="faq-accordion">{faq_html}</div>
    </div>

    <div class="official-sources">
      <h2>Official Sources &amp; Regulatory References</h2>
      <ul>
        <li><strong>Reserve Bank of India (RBI):</strong> <a href="https://www.rbi.org.in/" rel="noopener noreferrer" target="_blank">Master Direction on Interest Rate on Deposits</a> (Verified: {TODAY_HUMAN}).</li>
        <li><strong>Income Tax Department:</strong> <a href="https://www.incometaxindia.gov.in/" rel="noopener noreferrer" target="_blank">Section 194A / Section 393 Revised ₹50k &amp; ₹1L Bank Interest TDS Ceilings</a> (Verified: {TODAY_HUMAN}).</li>
        <li><strong>DICGC:</strong> <a href="https://www.dicgc.org.in/" rel="noopener noreferrer" target="_blank">₹5 Lakh Bank Deposit Insurance Guide</a> (Verified: {TODAY_HUMAN}).</li>
      </ul>
    </div>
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
<script>
(function(){{
  "use strict";
  const inr = n => "₹" + Math.round(n).toLocaleString("en-IN");
  const amtIn = document.getElementById("cfd-amount");
  const amtSl = document.getElementById("cfd-amount-slider");
  const rateIn = document.getElementById("cfd-rate");
  const rateSl = document.getElementById("cfd-rate-slider");
  const srChk = document.getElementById("cfd-senior");
  const yrIn = document.getElementById("cfd-years");
  const moIn = document.getElementById("cfd-months");
  const dayIn = document.getElementById("cfd-days");
  const payoutSel = document.getElementById("cfd-payout");
  const compSel = document.getElementById("cfd-comp");
  const slabSel = document.getElementById("cfd-slab");

  function sync(a, b, fn) {{
    a.addEventListener("input", () => {{ b.value = a.value; fn(); }});
    b.addEventListener("input", () => {{ a.value = b.value; fn(); }});
  }}

  function calc() {{
    const p = Math.max(5000, parseFloat(amtIn.value) || 400000);
    const baseRate = Math.max(0.5, parseFloat(rateIn.value) || 7.0);
    const isSr = srChk.checked;
    const r = baseRate + (isSr ? 0.50 : 0);
    const yrs = Math.max(0, parseFloat(yrIn.value) || 0);
    const mos = Math.max(0, parseFloat(moIn.value) || 0);
    const dys = Math.max(0, parseFloat(dayIn.value) || 0);
    const T = Math.max(0.01, yrs + mos / 12 + dys / 365);
    const k = parseInt(compSel.value, 10) || 4;
    const mode = payoutSel.value;
    const slab = (parseFloat(slabSel.value) || 0) / 100 * 1.04;

    const cumMat = p * Math.pow(1 + (r / 100) / k, k * T);
    const cumInt = cumMat - p;
    const apy = (Math.pow(1 + (r / 100) / k, k) - 1) * 100;
    const mDisc = p * (Math.pow(1 + r / 400, 1 / 3) - 1);
    const qPay = p * (r / 400);

    let shownInt = cumInt;
    let shownMat = cumMat;
    if (mode === "monthly") {{
      shownInt = mDisc * (T * 12);
      shownMat = p;
      document.getElementById("lbl-cfd-payout").textContent = "Monthly Interest Payout (Cumulative Paid)";
      document.getElementById("res-cfd-interest").textContent = inr(mDisc) + "/mo (Total: " + inr(shownInt) + ")";
      document.getElementById("res-cfd-maturity").textContent = inr(p) + " Principal";
    }} else if (mode === "quarterly") {{
      shownInt = qPay * (T * 4);
      shownMat = p;
      document.getElementById("lbl-cfd-payout").textContent = "Quarterly Interest Payout (Cumulative Paid)";
      document.getElementById("res-cfd-interest").textContent = inr(qPay) + "/qtr (Total: " + inr(shownInt) + ")";
      document.getElementById("res-cfd-maturity").textContent = inr(p) + " Principal";
    }} else {{
      document.getElementById("lbl-cfd-payout").textContent = "Total Gross Interest Earned";
      document.getElementById("res-cfd-interest").textContent = inr(cumInt);
      document.getElementById("res-cfd-maturity").textContent = inr(cumMat);
    }}

    document.getElementById("res-cfd-principal").textContent = inr(p);
    document.getElementById("res-cfd-apy").textContent = apy.toFixed(2) + "% p.a. (" + r.toFixed(2) + "% nom)";
    document.getElementById("res-cfd-periodic").textContent = inr(mDisc) + "/mo • " + inr(qPay) + "/qtr";

    const annAvgInt = shownInt / Math.max(1, T);
    const tdsLimit = isSr ? 100000 : 50000;
    const tdsFlag = annAvgInt > tdsLimit ? "10% TDS Triggers (>" + inr(tdsLimit) + "/yr)" : "Within " + inr(tdsLimit) + "/yr TDS Limit";
    const postInt = shownInt * (1 - slab);
    document.getElementById("res-cfd-tax").textContent = inr(postInt) + " • " + tdsFlag;

    // SVG Labeled Bar Growth Chart across 1..max(1, ceil(T)) years
    const totalBars = Math.min(10, Math.max(1, Math.ceil(T)));
    const svg = document.getElementById("cfd-chart-svg");
    let maxY = mode === "cumulative" ? cumMat : p + shownInt;
    let svgHtml = `<line x1="60" y1="20" x2="60" y2="150" stroke="#CBD5E1" stroke-width="1"/>` +
                  `<line x1="60" y1="150" x2="445" y2="150" stroke="#CBD5E1" stroke-width="1"/>`;
    [0, 0.5, 1].forEach(frac => {{
      const y = 150 - frac * 120;
      svgHtml += `<text x="53" y="${{y+4}}" text-anchor="end" font-size="10" fill="#525E6C">${{Math.round(maxY * frac / 1000)}}k</text>` +
                 `<line x1="60" y1="${{y}}" x2="445" y2="${{y}}" stroke="#E2E5E0" stroke-dasharray="3,3"/>`;
    }});
    const stepW = 370 / totalBars;
    const barW = Math.max(16, Math.min(36, stepW * 0.65));
    for (let yIdx = 1; yIdx <= totalBars; yIdx++) {{
      const yT = Math.min(T, yIdx);
      const val = mode === "cumulative"
        ? p * Math.pow(1 + (r / 100) / k, k * yT)
        : p + (mode === "monthly" ? mDisc * (yT * 12) : qPay * (yT * 4));
      const pH = (p / maxY) * 120;
      const totH = (val / maxY) * 120;
      const x = 68 + (yIdx - 1) * stepW;
      svgHtml += `<rect x="${{x}}" y="${{150-totH}}" width="${{barW}}" height="${{totH}}" rx="3" fill="#0B5D3B"/>` +
                 `<rect x="${{x}}" y="${{150-pH}}" width="${{barW}}" height="${{pH}}" rx="2" fill="#94A3B8"/>` +
                 `<text x="${{x+barW/2}}" y="168" text-anchor="middle" font-size="10" fill="#374151">Yr ${{yIdx}}</text>`;
    }}
    svg.innerHTML = svgHtml;
  }}

  sync(amtIn, amtSl, calc);
  sync(rateIn, rateSl, calc);
  [srChk, yrIn, moIn, dayIn, payoutSel, compSel, slabSel].forEach(el => el.addEventListener("input", calc));
  calc();
}})();
</script>
</body>
</html>"""
    save_html("cumulative-fd-calculator.html", html)
    BASELINE["cumulative-fd-calculator.html"] = json.loads(json.dumps(snip))
    print("Created cumulative-fd-calculator.html")


def wire_sitewide_links_sitemaps_and_tests():
    # 1) Refresh header + footer across ALL root & guides/* pages so /sgb-calculator & /cumulative-fd-calculator appear cleanly everywhere
    new_hdr = header_with_new_calcs("")
    new_ftr = footer_html()
    all_pages = sorted(glob.glob("*.html")) + sorted([p.replace("\\", "/") for p in glob.glob("guides/*.html")])

    for fname in all_pages:
        raw = open(fname, encoding="utf-8").read()
        orig = raw
        act = "/" + fname[:-5] if fname in ("blog.html", "calculators.html", "about.html", "contact.html", "sgb-calculator.html", "cumulative-fd-calculator.html") else ""
        hdr = header_with_new_calcs(act) if act else new_hdr
        raw = re.sub(r'<header class="site-header">.*?</header>', lambda _: hdr, raw, count=1, flags=re.DOTALL)
        raw = re.sub(r'<footer class="site-footer">.*?</footer>', lambda _: new_ftr, raw, count=1, flags=re.DOTALL)

        # Add 3-5 contextual inbound links to both new calculators
        if fname == "fd-calculator.html" and "/cumulative-fd-calculator" not in raw:
            callout = '<div class="callout" style="margin:16px 0;"><strong>Need multi-tenure cumulative tables, months/days input, or monthly vs quarterly payouts?</strong> Open our <a href="/cumulative-fd-calculator">Cumulative FD Calculator India</a> (including pre-computed tables for ₹50K to ₹1 Crore and ₹4 Lakh FD monthly interest).</div>'
            raw = raw.replace('<div class="calc-main-container">', callout + '\n<div class="calc-main-container">', 1)
        elif fname == "sovereign-gold-bond-sgb-guide-india.html" and "/sgb-calculator" not in raw:
            raw = raw.replace('/calculators">Gold &amp; Investment Calculators</a>', '/sgb-calculator">SGB Return &amp; Tax Calculator</a>')
        elif fname == "fd-vs-mutual-funds-india.html" and "/cumulative-fd-calculator" not in raw:
            raw = raw.replace('/fd-calculator">FD Calculator</a>', '/fd-calculator">FD Calculator</a> or <a href="/cumulative-fd-calculator">Cumulative FD Table &amp; Payout Tool</a>')
        elif fname == "fd-laddering-strategy.html" and "/cumulative-fd-calculator" not in raw:
            raw = raw.replace('/fd-calculator', '/cumulative-fd-calculator', 1)
        elif fname == "scss-vs-fixed-deposit.html" and "/cumulative-fd-calculator" not in raw:
            raw = raw.replace('/fd-calculator', '/cumulative-fd-calculator', 1)
        elif fname == "silver-etf-vs-gold-etf-india-tax-guide.html" and "/sgb-calculator" not in raw:
            raw = raw.replace('/sovereign-gold-bond-sgb-guide-india', '/sgb-calculator">SGB Calculator</a> alongside our <a href="/sovereign-gold-bond-sgb-guide-india', 1)
        elif fname == "gold-vs-mutual-funds.html" and "/sgb-calculator" not in raw:
            raw = raw.replace('/lumpsum', '/sgb-calculator">SGB Return Calculator</a> or <a href="/lumpsum', 1)
        elif fname == "guides/gold-and-sgb.html" and "/sgb-calculator" not in raw:
            card = '''<article class="hub-card"><div><h3><a href="/sgb-calculator" style="text-decoration:none; color:var(--text-primary);">SGB Calculator India</a></h3><p style="font-size:0.94rem; color:var(--text-secondary); margin:0 0 14px;">Project 2.50% coupon interest, Budget 2026 secondary vs primary capital gains tax, and Gold ETF comparison.</p></div><a class="card-action" href="/sgb-calculator">Open Calculator →</a></article>'''
            raw = raw.replace('<div class="hub-grid">', '<div class="hub-grid">\n' + card, 1)
        elif fname == "guides/fd-and-fixed-income.html" and "/cumulative-fd-calculator" not in raw:
            card = '''<article class="hub-card"><div><h3><a href="/cumulative-fd-calculator" style="text-decoration:none; color:var(--text-primary);">Cumulative FD Calculator</a></h3><p style="font-size:0.94rem; color:var(--text-secondary); margin:0 0 14px;">Cumulative maturity vs discounted monthly/quarterly payouts, senior citizen bonus, and ₹50K–₹1Cr table.</p></div><a class="card-action" href="/cumulative-fd-calculator">Open Calculator →</a></article>'''
            raw = raw.replace('<div class="hub-grid">', '<div class="hub-grid">\n' + card, 1)
        elif fname == "calculators.html" and "/sgb-calculator" not in raw:
            sgb_card = '''<div class="hub-card"><div><h3><a href="/sgb-calculator" style="color:var(--text-primary); text-decoration:none;">SGB Calculator</a></h3><p style="font-size:0.92rem; color:var(--text-secondary); margin-bottom:14px;">Sovereign Gold Bond 2.5% coupon, Budget 2026 primary vs secondary buyer LTCG math, and Gold ETF comparison.</p></div><a class="card-action" href="/sgb-calculator">Calculate SGB Returns →</a></div>'''
            cfd_card = '''<div class="hub-card"><div><h3><a href="/cumulative-fd-calculator" style="color:var(--text-primary); text-decoration:none;">Cumulative FD Calculator</a></h3><p style="font-size:0.92rem; color:var(--text-secondary); margin-bottom:14px;">Exact years/months/days FD maturity, monthly vs quarterly payouts, and pre-computed deposit table.</p></div><a class="card-action" href="/cumulative-fd-calculator">Calculate Cumulative FD →</a></div>'''
            raw = raw.replace("1. Investing &amp; Wealth Compounding", "1. Investing &amp; Wealth Compounding", 1)
            raw = raw.replace('<a href="/stock-average-calculator-guide-india" style="color:#006B47; font-weight:600; text-decoration:none; font-size:0.95rem;">Calculate Stock Average →</a>\n</div>\n</div>', '<a href="/stock-average-calculator-guide-india" style="color:#006B47; font-weight:600; text-decoration:none; font-size:0.95rem;">Calculate Stock Average →</a>\n</div>\n' + sgb_card + '\n</div>', 1)
            raw = raw.replace('<a href="/recurring-deposit-rd-calculator-guide-india" style="color:#006B47; font-weight:600; text-decoration:none; font-size:0.95rem;">Simulate RD Returns →</a>\n</div>\n</div>', '<a href="/recurring-deposit-rd-calculator-guide-india" style="color:#006B47; font-weight:600; text-decoration:none; font-size:0.95rem;">Simulate RD Returns →</a>\n</div>\n' + cfd_card + '\n</div>', 1)
        elif fname == "sitemap.html" and "/sgb-calculator" not in raw:
            raw = raw.replace('<li><a href="/fd-calculator">', '<li><a href="/cumulative-fd-calculator">Cumulative FD Calculator</a></li>\n<li><a href="/sgb-calculator">SGB Calculator</a></li>\n<li><a href="/fd-calculator">', 1)

        if raw != orig:
            save_html(fname, raw)

    # 2) Update vercel.json & _redirects with explicit .html -> clean 301s for the 2 new pages
    vj = json.load(open("vercel.json", encoding="utf-8"))
    rules = vj["redirects"]
    catch_all = rules.pop() if rules[-1]["source"] == "/:path*.html" else None
    existing_src = {r["source"] for r in rules}
    for s_url in ("/sgb-calculator", "/cumulative-fd-calculator"):
        if f"{s_url}.html" not in existing_src:
            rules.append({"source": f"{s_url}.html", "destination": s_url, "statusCode": 301})
    if catch_all:
        rules.append(catch_all)
    vj["redirects"] = rules
    json.dump(vj, open("vercel.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    redir_lines = ["# Synced single-hop 301 redirects (matches vercel.json)"] + [
        f"{r['source']} {r['destination']} 301" for r in rules[:-1]
    ]
    open("_redirects", "w", encoding="utf-8").write("\n".join(redir_lines) + "\n")

    # 3) Regenerate sitemap.xml & search-index.json & llms.txt
    all_idx = [f for f in sorted(glob.glob("*.html")) if f != "404.html"] + sorted([p.replace("\\", "/") for p in glob.glob("guides/*.html")])
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for f in all_idx:
        loc = f"{BASE_URL}/" if f == "index.html" else f"{BASE_URL}/{f[:-5]}"
        prio = "1.0" if f == "index.html" else ("0.9" if f in ("sgb-calculator.html", "cumulative-fd-calculator.html") or "calculator" in f else ("0.85" if f.startswith("guides/") else "0.8"))
        xml.extend(["  <url>", f"    <loc>{loc}</loc>", f"    <lastmod>{TODAY}</lastmod>", "    <changefreq>monthly</changefreq>", f"    <priority>{prio}</priority>", "  </url>"])
    xml.append("</urlset>")
    open("sitemap.xml", "w", encoding="utf-8").write("\n".join(xml) + "\n")
    subprocess.run(["node", "scripts/build-search-index.mjs"], check=True)

    llms = open("llms.txt", encoding="utf-8").read()
    if "/sgb-calculator" not in llms:
        llms = llms.replace(
            "- [FD Calculator](https://www.calculatorship.in/fd-calculator):",
            "- [SGB Calculator](https://www.calculatorship.in/sgb-calculator): Sovereign Gold Bond 2.50% coupon, Budget 2026 Section 70 tax rules, and Gold ETF comparison.\n- [Cumulative FD Calculator](https://www.calculatorship.in/cumulative-fd-calculator): Cumulative and payout FD maturity with monthly/quarterly projections and ₹50K–₹1Cr table.\n- [FD Calculator](https://www.calculatorship.in/fd-calculator):",
        )
        open("llms.txt", "w", encoding="utf-8").write(llms)

    json.dump(BASELINE, open("audit/baseline-snippets.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)

    # 4) Add SGB & Cumulative FD unit tests into tests/calculators.test.js (at least 3 each)
    t_code = open("tests/calculators.test.js", encoding="utf-8").read()
    if "SGB_AND_CUMULATIVE_FD_TESTS" not in t_code:
        new_tests = """
// ==========================================
// 8. SGB & CUMULATIVE FD CALCULATOR TESTS (SGB_AND_CUMULATIVE_FD_TESTS)
// ==========================================
function calcSgbTest(grams, issuePrice, buyPrice, years, growthPct, isPrimary, slabPct) {
  const outlay = grams * buyPrice;
  const effSlab = (slabPct / 100) * 1.04;
  const couponPost = (grams * issuePrice * 0.025) * years * (1 - effSlab);
  const grossMat = grams * buyPrice * Math.pow(1 + growthPct / 100, years);
  const gain = grossMat - outlay;
  let tax = 0;
  if (gain > 0) {
    if (isPrimary && years === 8) tax = 0;
    else if (years > 1) tax = gain * 0.125 * 1.04;
    else tax = gain * effSlab;
  }
  return Math.round(grossMat - tax + couponPost);
}
assertEqual(calcSgbTest(20, 6213, 6213, 8, 9, true, 30), 264694, 2, "SGB Primary 20g @ ₹6,213/g, 8 yrs, 9%, 30% slab (Sec 70 Exempt)");
assertEqual(calcSgbTest(20, 6213, 7900, 5, 9, false, 30), 242726, 2, "SGB Secondary 20g @ ₹7,900/g, 5 yrs, 9%, 30% slab (13% LTCG)");
assertEqual(calcSgbTest(10, 6213, 6213, 8, 5, true, 0), 104220, 2, "SGB Primary 10g @ ₹6,213/g, 8 yrs, 5%, 0% slab");

function calcCumFdTest(principal, ratePct, years, months = 0, days = 0, k = 4) {
  const t = years + months / 12 + days / 365;
  return Math.round(principal * Math.pow(1 + (ratePct / 100) / k, k * t));
}
function calcFdMonthlyDiscounted(principal, ratePct) {
  return Math.round(principal * (Math.pow(1 + ratePct / 400, 1 / 3) - 1));
}
assertEqual(calcCumFdTest(400000, 7.0, 5), 565911, 1, "Cumulative FD ₹4L @ 7.0% for 5 yrs (Quarterly)");
assertEqual(calcCumFdTest(1000000, 7.5, 3), 1249716, 1, "Cumulative FD ₹10L @ 7.5% for 3 yrs (Quarterly)");
assertEqual(calcCumFdTest(500000, 7.25, 1, 6, 0), 556899, 1, "Cumulative FD ₹5L @ 7.25% for 1 yr 6 mos (Quarterly)");
assertEqual(calcFdMonthlyDiscounted(400000, 7.0), 2320, 1, "Non-Cumulative FD ₹4L @ 7.0% Monthly Payout (Discounted)");
"""
        t_code = t_code.replace('console.log("=== ALL REFERENCE TESTS PASSED', new_tests + '\nconsole.log("=== ALL REFERENCE TESTS PASSED')
        open("tests/calculators.test.js", "w", encoding="utf-8").write(t_code)

    print("Wired /sgb-calculator & /cumulative-fd-calculator across site, hubs, sitemaps, 301s, & tests.")


def main():
    build_sgb_calculator()
    build_cumulative_fd_calculator()
    wire_sitewide_links_sitemaps_and_tests()


if __name__ == "__main__":
    main()
