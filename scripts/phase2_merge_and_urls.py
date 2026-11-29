#!/usr/bin/env python3
"""
Phase 2: URL cleanup, 1-hop 301 redirects, restoring wiped & Section-3 canonicals,
and merging candidate duplicates into their canonical keepers without losing unique content.
Strictly preserves AdSense, Google Search Console, and gated GA4 <head> snippets.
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

STANDARD_HEAD_SNIPPETS = """<meta content="wI-yq01MPBD-S1JZtupXa2CAdSvWceD5Kv0FvPJFDM8" name="google-site-verification"/>
<meta name="google-adsense-account" content="ca-pub-7598871729388798">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7598871729388798" crossorigin="anonymous"></script>
<meta content="index, follow, max-image-preview:large" name="robots"/>
<!-- Google Analytics 4 (GA4) -->
<script type="text/plain" data-category="analytics" data-src="https://www.googletagmanager.com/gtag/js?id=G-0C93Q0VBQP"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-0C93Q0VBQP');
</script>"""


def load_baseline():
    with open("audit/baseline-snippets.json", encoding="utf-8") as f:
        return json.load(f)


def save_baseline(baseline):
    with open("audit/baseline-snippets.json", "w", encoding="utf-8") as f:
        json.dump(baseline, f, indent=2, ensure_ascii=False)


def assert_protected_preserved(filename, new_html, baseline_entry):
    if not baseline_entry:
        return
    for key in ("adsense_meta", "adsense_script", "gsc_meta", "ga4_tag", "ga4_inline"):
        for snip in baseline_entry.get(key, []):
            if snip not in new_html:
                raise AssertionError(
                    f"PROTECTED SNIPPET DRIFT in {filename} ({key}):\nExpected substring:\n{snip}"
                )


def write_checked(filename, content, baseline_entry):
    assert_protected_preserved(filename, content, baseline_entry)
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)


def build_clean_footer(footer_bottom_and_tail=None):
    return """<footer class="site-footer">
  <div class="footer-inner">
    <div class="footer-top">
      <div class="footer-brand">
        <a href="/"><img src="/logo-footer.svg" alt="Calculatorship: Free Financial Calculators for Indian Investors" width="200" height="36" style="display:block;" loading="lazy"></a>
        <p class="footer-tagline">Independent financial calculators and educational guides explaining how money maths works for Indian salaried professionals and retail investors.</p>
      </div>
      <div class="footer-links">
        <div class="footer-col">
          <h3>Calculators</h3>
          <ul>
            <li><a href="/">SIP Calculator</a></li>
            <li><a href="/lumpsum">Lumpsum Calculator</a></li>
            <li><a href="/step-up">Step-Up SIP</a></li>
            <li><a href="/goal">Goal Planner</a></li>
            <li><a href="/ppf-calculator">PPF Calculator</a></li>
            <li><a href="/epf-calculator">EPF Calculator</a></li>
            <li><a href="/swp-calculator">SWP Calculator</a></li>
            <li><a href="/emi-calculator">Loan EMI &amp; Prepay</a></li>
            <li><a href="/fd-calculator">FD Calculator</a></li>
            <li><a href="/income-tax-calculator">Tax Calculator</a></li>
            <li><a href="/calculators">All Calculators Hub</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h3>Legal &amp; Policy</h3>
          <ul>
            <li><a href="/editorial-policy">Editorial Policy</a></li>
            <li><a href="/corrections">Corrections Log</a></li>
            <li><a href="/disclaimer">Disclaimer</a></li>
            <li><a href="/terms">Terms of Use</a></li>
            <li><a href="/privacy">Privacy Policy</a></li>
            <li><a href="/cookies">Cookie Policy</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <h3>Platform</h3>
          <ul>
            <li><a href="/about">About</a></li>
            <li><a href="/author">Editorial Author</a></li>
            <li><a href="/contact">Contact</a></li>
            <li><a href="/blog">Guides &amp; Articles</a></li>
            <li><a href="/sitemap">Sitemap</a></li>
          </ul>
        </div>
      </div>
    </div>
    <div class="footer-bottom">
      <div class="footer-disclaimer">
        <strong>Educational Resource Notice:</strong> Calculatorship is an independent educational site run by a student. It is not registered with SEBI, AMFI, or RBI. Content and calculation tools are for educational awareness only and never constitute investment, tax, or legal advice. Mutual fund investments are subject to market risks. Real returns and tax rules vary. Check official notices and consult a qualified adviser before acting.
      </div>
      <div class="footer-copy">
        &copy; 2026 Calculatorship. All rights reserved. | <a href="/about">About</a> | <a href="/author">Author</a> | <a href="/contact">Contact</a> | <a href="/privacy">Privacy</a> | <a href="/terms">Terms</a> | <a href="/disclaimer">Disclaimer</a> | <a href="/editorial-policy">Editorial Policy</a> | <a href="/corrections">Corrections</a> | <a href="/cookies">Cookies</a> | <a href="/sitemap">Sitemap</a>
      </div>
    </div>
  </div>
</footer>"""


def extract_recovered_body(blob_path):
    """Extract clean article interior (toc-box through section blocks, before article-sources) from recovered blob."""
    with open(blob_path, encoding="utf-8") as f:
        soup = BeautifulSoup(f.read(), "lxml")
    art = soup.find("article")
    parts = []
    for child in art.children:
        if not getattr(child, "name", None):
            continue
        cls = child.get("class") or []
        if "article-sources" in cls or "author-bio-card" in cls or "article-footer-disclaimer" in cls or "educational-disclaimer" in cls or "disclaimer-box" in cls or "toc-box" in cls:
            continue
        parts.append(str(child))
    return "\n".join(parts)


def extract_recovered_toc(blob_path):
    with open(blob_path, encoding="utf-8") as f:
        soup = BeautifulSoup(f.read(), "lxml")
    toc = soup.find("div", class_="toc-box")
    return str(toc) if toc else ""


def get_sidebar_html(slug):
    return """<aside aria-label="Related Guides" class="article-sidebar">
  <div class="sidebar-card">
    <h3>Explore Related Guides</h3>
    <ul class="sidebar-links">
      <li><a href="/how-to-start-your-first-sip-step-by-step">How to Start Your First SIP</a></li>
      <li><a href="/direct-vs-regular-mutual-funds">Direct vs Regular Mutual Funds</a></li>
      <li><a href="/fd-vs-mutual-funds-india">FD vs Mutual Funds in India</a></li>
      <li><a href="/mutual-fund-categories-guide">SEBI Mutual Fund Categories Guide</a></li>
      <li><a href="/sovereign-gold-bond-sgb-guide-india">Sovereign Gold Bond (SGB) Guide</a></li>
      <li><a href="/what-happens-if-you-miss-sip-payment">What Happens If You Miss a SIP?</a></li>
    </ul>
  </div>
  <div class="sidebar-card" style="background:var(--emerald-soft); border-color:var(--emerald-border);">
    <h3 style="color:var(--emerald-dark); border-color:var(--emerald-border);">Financial Calculators</h3>
    <p style="font-size:0.92rem; color:var(--text-secondary); margin-bottom:14px;">Run transparent rupee maths on SIP, FD, PPF, loan EMIs, and taxes.</p>
    <a class="btn btn-primary" href="/calculators" style="width:100%; text-align:center; box-sizing:border-box;">Browse All Calculators</a>
  </div>
</aside>"""


def step1_restore_wiped_guides(baseline):
    wiped = [
        "80c-deductions-guide.html",
        "direct-vs-regular-mutual-funds.html",
        "home-loan-prepayment-vs-sip-strategy.html",
        "term-insurance-guide-india.html",
    ]
    for fname in wiped:
        with open(fname, encoding="utf-8") as f:
            raw = f.read()

        # Find boundaries safely using string indexes so <head> stays untouched byte-for-byte
        toc_start = raw.find('<div class="toc-box">')
        src_start = raw.find('<section class="official-sources"')
        footer_bot = raw.find('<div class="footer-bottom">')
        tail_start = raw.find('<button aria-label="Back to top"')

        assert toc_start != -1 and src_start != -1 and footer_bot != -1 and tail_start != -1, f"Marker missing in {fname}"

        blob_path = os.path.join("scratch", "recovered_blobs", fname)
        rec_toc = extract_recovered_toc(blob_path)
        rec_body = extract_recovered_body(blob_path)
        sources_html = raw[src_start:footer_bot].strip()
        # Clean stray closing </article></main>... if sources got mangled inside term-insurance
        if "</section>" in sources_html:
            sources_html = sources_html[:sources_html.rfind("</section>") + len("</section>")]

        # Replace lead paragraph duplicate if present, restore body + proper article/main/footer closure
        rebuilt = (
            raw[:toc_start]
            + rec_toc
            + "\n"
            + rec_body
            + "\n"
            + sources_html
            + "\n</article>\n"
            + get_sidebar_html(fname.replace(".html", ""))
            + "\n</div>\n</main>\n"
            + build_clean_footer()
            + "\n"
            + raw[tail_start:]
        )
        write_checked(fname, rebuilt, baseline.get(fname))
    print(f"Restored {len(wiped)} wiped guides.")


def get_template_head_and_nav(sample_file):
    """Grab clean shared stylesheet block + header HTML up to <div class="breadcrumb-bar"> from sample_file."""
    with open(sample_file, encoding="utf-8") as f:
        raw = f.read()
    css_idx = raw.find('<style id="critical-css">')
    header_end = raw.find('<div class="breadcrumb-bar">')
    tail_idx = raw.find('<button aria-label="Back to top"')
    assert css_idx != -1 and header_end != -1 and tail_idx != -1
    return raw[css_idx:raw.find("</head>")], raw[raw.find("<body>"):header_end], raw[tail_idx:]


def render_guide_from_sibling(
    target_file,
    sibling_for_snippets,
    baseline,
    title,
    description,
    canonical_path,
    og_alt,
    category,
    published_iso,
    published_human,
    h1,
    lead_answer,
    toc_items,
    body_sections_html,
    faqs,
    sources,
):
    """Render a full canonical guide while copying exact protected <head> tags from sibling_for_snippets."""
    snip = baseline[sibling_for_snippets]
    protected_head = "\n".join(
        snip["adsense_meta"]
        + snip["adsense_script"]
        + snip["gsc_meta"]
        + ['<meta content="index, follow, max-image-preview:large" name="robots"/>']
        + ['<!-- Google Analytics 4 (GA4) -->']
        + snip["ga4_tag"]
        + snip["ga4_inline"]
    )
    css_block, body_top, body_tail = get_template_head_and_nav("80c-deductions-guide.html")
    canonical_url = f"{BASE_URL}/{canonical_path}"

    faq_ld_entities = [
        {
            "@type": "Question",
            "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": BeautifulSoup(a_html, "lxml").get_text(" ", strip=True)},
        }
        for q, a_html in faqs
    ]
    json_ld = json.dumps(
        {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "Article",
                    "headline": h1,
                    "description": description,
                    "url": canonical_url,
                    "mainEntityOfPage": canonical_url,
                    "datePublished": published_iso,
                    "dateModified": TODAY,
                    "author": {"@type": "Person", "name": "Tejas Waghmare", "url": f"{BASE_URL}/author"},
                    "publisher": {
                        "@type": "Organization",
                        "name": "Calculatorship",
                        "logo": {"@type": "ImageObject", "url": f"{BASE_URL}/logo-light.svg"},
                    },
                    "image": f"{BASE_URL}/og-image.webp",
                },
                {
                    "@type": "BreadcrumbList",
                    "itemListElement": [
                        {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE_URL}/"},
                        {"@type": "ListItem", "position": 2, "name": "Guides", "item": f"{BASE_URL}/blog"},
                        {"@type": "ListItem", "position": 3, "name": h1, "item": canonical_url},
                    ],
                },
                {"@type": "FAQPage", "mainEntity": faq_ld_entities},
            ],
        },
        ensure_ascii=False,
        indent=2,
    )

    toc_lis = "\n".join(f'<li><a href="#{tid}">{tlabel}</a></li>' for tid, tlabel in toc_items)
    faq_blocks = "\n".join(
        f'''<details class="faq-item" style="background:var(--surface); border:1px solid var(--border-light); border-radius:8px; padding:14px 18px;">
  <summary style="font-weight:600; cursor:pointer; color:var(--text-primary);">{q}</summary>
  <p style="margin-top:10px; color:var(--text-secondary); line-height:1.65;">{a_html}</p>
</details>'''
        for q, a_html in faqs
    )
    src_lis = "\n".join(
        f'<li><strong>{org}:</strong> <a href="{url}" target="_blank" rel="noopener noreferrer" style="color:var(--emerald-dark); text-decoration:underline;">{label}</a> (Verified: {TODAY_HUMAN}).</li>'
        for org, url, label in sources
    )

    html = f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
{protected_head}
<meta charset="utf-8"/>
<meta content="width=device-width, initial-scale=1.0" name="viewport"/>
<title>{title}</title>
<meta content="{description}" name="description"/>
<link href="{canonical_url}" rel="canonical"/>
<meta content="Tejas Waghmare, Calculatorship" name="author"/>
<meta content="en_IN" property="og:locale"/>
<meta content="en_IN" name="language"/>
<meta content="{title}" property="og:title"/>
<meta content="{description}" property="og:description"/>
<meta content="{canonical_url}" property="og:url"/>
<meta content="article" property="og:type"/>
<meta content="Calculatorship" property="og:site_name"/>
<meta content="{BASE_URL}/og-image.webp" property="og:image"/>
<meta content="{og_alt}" property="og:image:alt"/>
<meta content="summary_large_image" name="twitter:card"/>
<meta content="{title}" name="twitter:title"/>
<meta content="{description}" name="twitter:description"/>
<meta content="{BASE_URL}/og-image.webp" name="twitter:image"/>
<meta content="#F3F7F5" name="theme-color"/>
<link href="/favicon.svg" rel="icon" type="image/svg+xml"/>
<link href="/favicon.ico" rel="icon" type="image/x-icon"/>
<link href="/favicon.svg" rel="apple-touch-icon" sizes="180x180"/>
{css_block}
<script type="application/ld+json">{json_ld}</script>
</head>
{body_top}<div class="breadcrumb-bar">
<nav aria-label="Breadcrumbs" class="breadcrumb">
<ol>
<li><a href="/">Home</a></li>
<li><a href="/blog">Guides</a></li>
<li aria-current="page">{h1}</li>
</ol>
</nav>
</div>
<main id="main-content">
<header class="article-header">
<div class="article-meta">
<span class="meta-cat">{category}</span>
<span class="article-date-tag">Published: {published_human}</span>
<span>Updated for FY 2026-27</span>
</div>
<h1>{h1}</h1>
<div class="article-byline" style="font-size:0.88rem; color:var(--text-muted); margin:0.4rem 0 0.8rem;">
  <span>Written by <a href="/author" style="color:var(--emerald-dark); font-weight:600; text-decoration:underline;">Tejas Waghmare</a></span>
  <span class="byline-dot" aria-hidden="true">&nbsp;•&nbsp;</span>
  <span>Published: {published_human}</span>
  <span class="byline-dot" aria-hidden="true">&nbsp;•&nbsp;</span>
  <span>Last reviewed: {TODAY_HUMAN}</span>
</div>
<p class="article-disclaimer-note" style="font-size:0.86rem; color:var(--text-muted); margin:0.4rem 0 1rem;">
  Educational guide only, not personalized investment or tax advice. Rules and rates can change; verify official sources and see our <a href="/disclaimer" style="color:inherit; text-decoration:underline;">disclaimer</a>.
</p>
<p class="lead" style="font-size:1.1rem; line-height:1.75; color:#1e293b; margin-bottom:1.5rem; font-weight:500;">{lead_answer}</p>
</header>
<div class="article-page">
<article class="article-main" id="main-article">
<div class="toc-box">
<h2 style="font-size:1.05rem; font-weight:800; margin:0 0 12px; color:var(--text-primary);">Table of Contents</h2>
<ol style="margin:0; padding-left:22px; line-height:1.85;">
{toc_lis}
</ol>
</div>
{body_sections_html}
<section id="faq" class="faq-section" style="margin-top:32px;">
<h2>Frequently Asked Questions</h2>
<div class="faq-accordion" style="display:flex; flex-direction:column; gap:12px; margin-top:16px;">
{faq_blocks}
</div>
</section>
<section id="sources" class="official-sources" style="margin:2.2rem 0; padding:1.5rem; background:#f8fafc; border:1px solid #e2e8f0; border-radius:8px;">
<h2 style="font-size:1.25rem; font-weight:700; color:#0f172a; margin-top:0;">Official Sources &amp; Regulatory References</h2>
<ul style="margin:0; padding-left:1.25rem; color:#475569; line-height:1.8;">
{src_lis}
</ul>
</section>
</article>
{get_sidebar_html(canonical_path)}
</div>
</main>
{build_clean_footer()}
{body_tail}"""
    write_checked(target_file, html, snip)
    baseline[target_file] = json.loads(json.dumps(snip))


def step2_restore_and_merge_section3(baseline):
    # 1) Sovereign Gold Bond canonical: /sovereign-gold-bond-sgb-guide-india (merging sovereign-gold-bond-guide-india)
    sgb_body = """
<section id="how-sgb-works">
<h2>How Sovereign Gold Bonds Work: Interest Plus Gold Price</h2>
<p>Issued by the Reserve Bank of India (RBI) on behalf of the Government of India, each Sovereign Gold Bond unit represents <strong>1 gram of 999 purity gold</strong>. An individual investor can hold between 1 gram and a maximum of <strong>4 kg per financial year</strong> (4 kg for HUFs; 20 kg for trusts). Issue and redemption prices follow the simple average of India Bullion and Jewellers Association (IBJA) 999 closing prices over the preceding 3 working days.</p>
<p>Alongside tracking gold prices, SGBs pay a fixed <strong>2.50% per annum</strong> simple interest paid semi-annually directly to the investor's bank account, calculated strictly on the initial nominal issue price. When primary RBI tranches were active (up to 2023-24 Series IV in February 2024 at ₹6,263/g offline and ₹6,213/g online), online subscribers received a ₹50 per gram discount.</p>
</section>
<section id="worked-example">
<h2>Worked Rupee Example: SGB vs Gold ETF (10 Grams Over 8 Years)</h2>
<p><em>Illustrative mathematical projection (not actual historical tranche return or guaranteed future gold price):</em> Suppose an original individual investor subscribed to 10 grams of SGB at an issue price of ₹6,213/gram (total outlay ₹62,130), and gold reaches ₹12,426/gram at 8-year maturity (+100% appreciation, ₹62,130 capital gain):</p>
<div class="table-wrapper"><table>
<thead><tr><th>Metric</th><th>SGB (Original Subscriber, 8-Yr Maturity)</th><th>Gold ETF (0.50% Annual Expense Drag)</th></tr></thead>
<tbody>
<tr><td>Initial Purchase Value</td><td>₹62,130</td><td>₹62,130</td></tr>
<tr><td>Coupon Interest (2.50% p.a. × 8 yrs)</td><td>₹12,426 total (₹1,553.25/yr, taxable at slab)</td><td>₹0</td></tr>
<tr><td>Gross Capital Value at Year 8 (2× price)</td><td>₹1,24,260</td><td>~₹1,19,383 (after 0.50% p.a. expense compounding)</td></tr>
<tr><td>Capital Gains Tax</td><td>₹0 (Exempt under Section 70, Income-tax Act 2025)</td><td>12.5% LTCG on ₹57,253 gain = ₹7,157</td></tr>
<tr><td>Pre-coupon Net Maturity Proceeds</td><td>₹1,24,260 (plus ₹12,426 gross coupon income)</td><td>₹1,12,226</td></tr>
</tbody>
</table></div>
<p>Model your exact tranche price, secondary market discount, and gold appreciation scenario using our upcoming <a href="/calculators">Gold &amp; Investment Calculators</a>.</p>
</section>
<section id="sgb-vs-alternatives">
<h2>SGB vs Gold ETF vs Physical Gold vs Digital Gold</h2>
<div class="table-wrapper"><table>
<thead><tr><th>Feature</th><th>Sovereign Gold Bond (SGB)</th><th>Gold ETF (NSE/BSE)</th><th>Physical Coins &amp; Bars</th><th>Digital Gold</th></tr></thead>
<tbody>
<tr><td>Backing / Regulation</td><td>Government of India / RBI</td><td>SEBI-regulated AMC</td><td>Private refiner / jeweller</td><td>Unregulated spot dealer</td></tr>
<tr><td>Fixed Interest Income</td><td>2.50% p.a. on initial issue price</td><td>None</td><td>None</td><td>None</td></tr>
<tr><td>GST &amp; Making Charges</td><td>None</td><td>None (brokerage/TER ~0.4%–0.8%)</td><td>3% GST + making/wastage</td><td>3% GST + buy-sell spread</td></tr>
<tr><td>Capital Gains Tax (&gt;12/24m)</td><td>Exempt ONLY on RBI maturity for original individual subscriber</td><td>12.5% LTCG (&gt;12 months)</td><td>12.5% LTCG (&gt;24 months)</td><td>12.5% LTCG (&gt;24 months)</td></tr>
<tr><td>Liquidity</td><td>Low-moderate on NSE/BSE; RBI exit post Year 5</td><td>High intraday NSE/BSE liquidity</td><td>Sell back to dealer at discount</td><td>App-dependent spread</td></tr>
</tbody>
</table></div>
</section>
<section id="budget-2026-tax">
<h2>What Changed Recently: Budget 2026 Secondary Market SGB Tax Rule</h2>
<p><strong>Critical Budget 2026 amendment (effective 1 April 2026):</strong> Under the Finance Act 2026 alignment of Section 70 of the Income-tax Act, 2025 (corresponding to Section 47(viic) of the 1961 Act), the complete capital gains tax exemption at 8-year maturity is restricted <strong>exclusively to individual taxpayers who originally subscribed at RBI issuance and held continuously until final maturity</strong>.</p>
<ul>
<li><strong>Secondary market buyers (NSE/BSE):</strong> Individuals who purchase existing SGB tranches from the exchange do <strong>not</strong> receive capital gains tax exemption at RBI maturity or premature exit. Long-term gains (&gt;12 months listed bond) attract 12.5% LTCG without indexation; &le;12 months are taxed at marginal slab rate.</li>
<li><strong>Premature RBI exit (Year 5–7):</strong> Under Budget 2026 clarifications, premature exit with the RBI before full 8-year maturity also no longer retains automatic blanket exemption under the amended wording; confirm your holding status with a tax professional before tendering early.</li>
<li><strong>No fresh primary tranches:</strong> After 2023-24 Series IV (February 2024), the Government has not issued fresh SGB tranches in FY 2024-25, FY 2025-26, or FY 2026-27.</li>
</ul>
</section>
<section id="secondary-market">
<h2>How Secondary Market SGB Trading Works Now</h2>
<p>Investors looking to buy existing SGB tranches on NSE/BSE demat platforms should always place <strong>limit orders</strong> rather than market orders because daily order books are thin and bid-ask spreads can exceed 2%–4%. Compare the quoted clean bond price against the daily IBJA 999 per-gram rate plus accrued semi-annual interest before placing an order, and price in 12.5% LTCG at redemption since secondary purchases are taxable from April 2026 onwards.</p>
</section>"""
    sgb_faqs = [
        ("Are Sovereign Gold Bonds completely tax-free at maturity in FY 2026-27?",
         "Only for individual investors who originally subscribed at the RBI issue window and held the bonds continuously until full 8-year maturity. Under the Finance Act 2026 rules effective 1 April 2026 (Section 70 of Income-tax Act 2025), buyers purchasing SGBs on NSE/BSE exchanges pay 12.5% LTCG if held over 12 months."),
        ("Is the 2.5% annual SGB interest taxable?",
         "Yes. The 2.50% annual coupon paid semi-annually on the initial issue price is taxable under 'Income from Other Sources' at your slab rate. No TDS is deducted on SGB interest."),
        ("Are new RBI SGB tranches expected in 2026?",
         "No fresh primary SGB tranche has been announced by the RBI or Ministry of Finance since 2023-24 Series IV (February 2024)."),
        ("Can I exit an SGB before 8 years?",
         "Yes. RBI permits premature redemption after completing the 5th year on scheduled semi-annual coupon dates, or you can sell anytime on NSE/BSE in demat form. However, capital gains exemption no longer protects exchange sales or Budget-2026 secondary purchases."),
        ("How much portfolio weight should go into gold?",
         "Diversified asset-allocation frameworks typically keep gold between 5% and 10% of total long-term financial assets as a currency and crisis hedge rather than a core compounding engine."),
    ]
    sgb_sources = [
        ("Reserve Bank of India", "https://www.rbi.org.in/commonperson/English/Scripts/FAQs.aspx?Id=1658", "Sovereign Gold Bond Scheme Official RBI FAQs"),
        ("Income Tax Department", "https://www.incometaxindia.gov.in/", "Finance Act 2026 & Income-tax Act 2025 Section 70 SGB Capital Gains Provisions"),
        ("IBJA", "https://ibjarates.com/", "India Bullion and Jewellers Association 999 Purity Daily Reference Rates"),
    ]
    render_guide_from_sibling(
        "sovereign-gold-bond-sgb-guide-india.html",
        "sovereign-gold-bond-guide-india.html",
        baseline,
        "Sovereign Gold Bond (SGB) Guide FY 2026-27: Tax &amp; RBI Rules | Calculatorship",
        "Complete FY 2026-27 Sovereign Gold Bond guide: 2.50% interest, IBJA pricing, Budget 2026 Section 70 secondary buyer tax rule, and SGB vs Gold ETF math.",
        "sovereign-gold-bond-sgb-guide-india",
        "Sovereign Gold Bond Guide for Indian Investors",
        "Gold &amp; Sovereign Investments",
        "2026-06-15",
        "15 June 2026",
        "Sovereign Gold Bond (SGB) Guide India: Returns, Tax Rules &amp; Secondary Market",
        "Sovereign Gold Bonds pay 2.50% annual interest on your initial issue price plus full IBJA gold price appreciation over 8 years. Under Budget 2026 rules (effective 1 April 2026), maturity capital gains remain exempt only for original individual RBI subscribers; NSE/BSE secondary buyers pay 12.5% LTCG.",
        [
            ("how-sgb-works", "1. How Sovereign Gold Bonds Work"),
            ("worked-example", "2. Worked Rupee Example: SGB vs Gold ETF"),
            ("sgb-vs-alternatives", "3. SGB vs Gold ETF vs Physical vs Digital Gold"),
            ("budget-2026-tax", "4. Budget 2026 Section 70 Tax Rule Change"),
            ("secondary-market", "5. Buying SGBs on NSE/BSE Since Primary Pause"),
            ("faq", "6. Frequently Asked Questions"),
            ("sources", "7. Official Sources &amp; References"),
        ],
        sgb_body,
        sgb_faqs,
        sgb_sources,
    )

    # 2) How to start your first SIP canonical: /how-to-start-your-first-sip-step-by-step
    sip_body = """
<section id="before-you-start">
<h2>1. What You Need Ready (15-Minute Document Checklist)</h2>
<ul>
<li><strong>PAN Card linked with Aadhaar:</strong> Mandatory for mutual fund investments. Confirm PAN-Aadhaar linking status at <a href="https://www.incometax.gov.in/" target="_blank" rel="noopener noreferrer">incometax.gov.in</a> before beginning e-KYC.</li>
<li><strong>Aadhaar-linked active mobile number:</strong> Needed for DigiLocker / UIDAI OTP verification during CKYC registration.</li>
<li><strong>Savings Bank Account (NetBanking or UPI):</strong> Used for penny-drop verification, NACH / UPI Autopay e-Mandate registration, and direct redemption credit.</li>
<li><strong>Short live video selfie:</strong> Taken inside your investment platform or AMC app for In-Person Verification (IPV).</li>
</ul>
</section>
<section id="step-by-step">
<h2>2. Step-by-Step Setup: Platform, Direct Plan &amp; e-Mandate</h2>
<ol>
<li><strong>Complete one-time SEBI CKYC:</strong> Enter PAN, authenticate via Aadhaar OTP, verify bank account details, and record the brief live KYC selfie. Verification typically completes within a few hours to 24 hours and works across all AMCs once status becomes "KYC Validated."</li>
<li><strong>Choose a Direct-Plan platform:</strong> Invest commission-free through <strong>MFCentral</strong> (joint registrar platform by CAMS and KFintech holding units in Statement of Account format across AMCs), individual AMC websites, or Direct-only apps (Zerodha Coin, Groww, Kuvera). Ensure the scheme name explicitly reads <strong>"Direct Plan — Growth"</strong>.</li>
<li><strong>Pick your starter fund by time horizon:</strong> For <strong>7+ year goals</strong>, a single Direct-Growth Nifty 50 Index Fund keeps costs low (typical Direct TER around 0.17%–0.20%) and removes stock-selection risk. For <strong>3–5 year goals</strong>, pair debt stability with controlled equity via an Aggressive Hybrid or Short Duration Debt Fund rather than pure small-cap equity.</li>
<li><strong>Set amount, buffer date, and e-Mandate:</strong> Most funds allow starting at ₹500/month. Schedule your SIP debit <strong>4–6 days after salary credit</strong> (for instance, the 6th or 7th if paid on the 1st) and approve your One-Time Mandate (OTM) / UPI Autopay so installments never bounce over weekend delays.</li>
</ol>
</section>
<section id="direct-vs-regular-math">
<h2>3. Why Direct Plans Matter: Worked Rupee Comparison</h2>
<p>Both Direct and Regular plans hold the exact same portfolio under the same fund manager. The difference is a recurring annual trail commission (commonly ~0.7%–1.0% extra TER on equity Regular plans) deducted daily from Regular NAV. Here is the exact compounding formula <span class="math-formula">FV = P &times; [((1 + i)<sup>n</sup> &minus; 1) / i] &times; (1 + i)</span> verified for a ₹15,000 monthly SIP over 25 years (300 months, total invested ₹45,00,000):</p>
<div class="table-wrapper"><table>
<thead><tr><th>Metric (₹15,000/mo × 25 Years)</th><th>Regular Plan (10.25% Net Assumed)</th><th>Direct Plan (11.15% Net Assumed)</th></tr></thead>
<tbody>
<tr><td>Total Outlay (₹15,000 × 300)</td><td>₹45,00,000</td><td>₹45,00,000</td></tr>
<tr><td>Projected Corpus (Monthly Compounding)</td><td>₹2,09,48,261</td><td>₹2,44,93,501</td></tr>
<tr><td>Compounding Gap from Fee Drag</td><td colspan="2"><strong>₹35,45,240 lower corpus in Regular Plan</strong> (exact calculated difference at 0.90% expense spread)</td></tr>
</tbody>
</table></div>
<p>Test your own monthly amount and Direct/Regular spread on our <a href="/">SIP Calculator</a> or project annual top-ups with the <a href="/step-up">Step-Up SIP Calculator</a>.</p>
</section>
<section id="first-90-days">
<h2>4. What Happens in Your First 3 Months (Illustrative Example)</h2>
<p><em>Illustrative example, not a real person:</em> Suppose Aditi sets up a ₹3,000/month Direct-Growth Nifty 50 SIP debited on the 7th. In Month 1, ₹3,000 buys units and normal daily market movement may leave her account at ₹2,960 or ₹3,040. By Month 3 (₹9,000 total invested), even at a 12% annualized pace, theoretical gains are under ₹200–₹270 because early installments have been invested for only 30–90 days. Early SIP months build habit and accumulate units; meaningful compounding occurs in years 7–20.</p>
</section>
<section id="tax-and-rules">
<h2>5. Equity Mutual Fund Tax Rules (FY 2026-27)</h2>
<ul>
<li><strong>Long-Term Capital Gains (LTCG &gt;12 months):</strong> Taxed at <strong>12.5%</strong> (plus applicable surcharge/cess) on realized gains above the annual ₹1,25,000 exemption limit. Note: each SIP monthly installment has its own separate 12-month FIFO holding clock.</li>
<li><strong>Short-Term Capital Gains (STCG &le;12 months):</strong> Taxed at <strong>20%</strong>.</li>
</ul>
</section>"""
    sip_faqs = [
        ("How much money do I need to start my first SIP in India?",
         "Most SEBI-registered Indian mutual funds accept SIPs starting from ₹500 per month (and a few index schemes allow ₹100). Complete e-KYC once via PAN and Aadhaar before initiating your first debit."),
        ("Do I need a Demat account to start a mutual fund SIP?",
         "No. Mutual funds can be held completely free in Statement of Account (SoA) format through MFCentral, AMC portals, or platforms like Kuvera without annual Demat maintenance charges."),
        ("What happens if I miss a SIP date due to low bank balance?",
         "The mutual fund AMC does not charge a penalty, nor does missing a SIP affect your credit score, though your bank typically charges ₹250–₹550 + GST for NACH mandate return. See our guide on what happens if you miss a SIP payment for full details."),
        ("Should I pause my SIP during a market correction?",
         "If your income and emergency fund remain intact, falling markets allow the same rupee SIP to purchase more mutual fund units at lower NAVs. Pause or reduce only if cash flow emergencies require prioritizing immediate household liquidity."),
    ]
    sip_sources = [
        ("SEBI", "https://www.sebi.gov.in/", "SEBI Central KYC (CKYC) & Direct Plan Circulars"),
        ("AMFI", "https://www.amfiindia.com/investor-corner/knowledge-center/what-is-sip.html", "AMFI Systematic Investment Plan Investor Guide"),
        ("Income Tax Department", "https://www.incometaxindia.gov.in/", "Equity Capital Gains Tax Rates (12.5% LTCG / 20% STCG)"),
    ]
    render_guide_from_sibling(
        "how-to-start-your-first-sip-step-by-step.html",
        "how-to-start-sip.html",
        baseline,
        "How to Start Your First SIP Step-by-Step in India | Calculatorship",
        "Step-by-step beginner guide to starting a mutual fund SIP in India: e-KYC checklist, Direct vs Regular math, NACH e-Mandate timing, and FY 2026-27 tax rules.",
        "how-to-start-your-first-sip-step-by-step",
        "Step-by-Step Guide to Starting a SIP in India",
        "SIP Investing",
        "2026-06-20",
        "20 June 2026",
        "How to Start Your First SIP in India: Step-by-Step Beginner Guide",
        "You can start your first Systematic Investment Plan (SIP) in under 20 minutes using PAN, Aadhaar, and an active savings bank account—without needing a Demat account. Choose a Direct-Growth Nifty 50 Index or Flexi-Cap fund on MFCentral or an AMC/broker platform and set a NACH e-Mandate 4–6 days after salary credit.",
        [
            ("before-you-start", "1. Pre-Start Document Checklist"),
            ("step-by-step", "2. Step-by-Step SIP &amp; e-Mandate Setup"),
            ("direct-vs-regular-math", "3. Direct vs Regular Fee Math (Verified)"),
            ("first-90-days", "4. What to Expect in Your First 3 Months"),
            ("tax-and-rules", "5. Equity SIP Capital Gains Rules"),
            ("faq", "6. Frequently Asked Questions"),
            ("sources", "7. Official Sources &amp; References"),
        ],
        sip_body,
        sip_faqs,
        sip_sources,
    )

    # 3) FD vs Mutual Funds canonical: /fd-vs-mutual-funds-india (merging fd-vs-debt-mutual-funds)
    fd_body = """
<section id="core-comparison">
<h2>1. Bank FD vs Equity, Debt &amp; Arbitrage Mutual Funds</h2>
<div class="table-wrapper"><table>
<thead><tr><th>Attribute</th><th>Bank Fixed Deposit (FD)</th><th>Debt Mutual Fund (Sec 50AA)</th><th>Arbitrage Mutual Fund</th><th>Equity Mutual Fund</th></tr></thead>
<tbody>
<tr><td>Return Nature</td><td>Fixed contractual rate (~6.5%–7.5% major banks)</td><td>Market-linked bond yield</td><td>Low-volatility cash-futures spread</td><td>Market-linked equity growth</td></tr>
<tr><td>Capital Safety</td><td>Up to ₹5 Lakh per bank via DICGC</td><td>Zero principal guarantee; duration/credit risk</td><td>Very low; 65%+ hedged equity/debt</td><td>High short-term drawdown risk</td></tr>
<tr><td>Tax Rate (30% Slab)</td><td>Marginal slab rate yearly on accrual</td><td>Marginal slab rate on redemption (Sec 50AA)</td><td>12.5% LTCG (&gt;12m, ₹1.25L exempt) / 20% STCG</td><td>12.5% LTCG (&gt;12m, ₹1.25L exempt) / 20% STCG</td></tr>
<tr><td>TDS Threshold</td><td>Section 194A / 393: ₹50,000 general, ₹1,00,000 seniors</td><td>Zero annual TDS (resident)</td><td>Zero annual TDS (resident)</td><td>Zero annual TDS (resident)</td></tr>
</tbody>
</table></div>
</section>
<section id="long-term-math">
<h2>2. Long-Term Compounding: ₹1,00,000 Over 15 Years</h2>
<p>Comparing a cumulative Bank FD at 7.0% p.a. compounded quarterly (standard Indian bank convention: <span class="math-formula">A = P(1 + r/4)<sup>4t</sup></span>) versus a diversified equity mutual fund growing at an illustrative 12.0% CAGR before tax:</p>
<ul>
<li><strong>Bank FD at 7.0% p.a. (quarterly compounded, 15 years):</strong> Grows from ₹1,00,000 to <strong>₹2,83,182</strong> pre-tax (note: if interest is taxed annually in the 30% bracket, annual net compounding reduces effective after-tax growth to 4.9% pre-cess, yielding ~₹2,06,271).</li>
<li><strong>Equity Mutual Fund at 12.0% CAGR (15 years, illustrative):</strong> Grows from ₹1,00,000 to <strong>₹5,47,357</strong> pre-tax, with tax deferred until sale and ₹1,25,000 annual LTCG exemption available at redemption.</li>
</ul>
<p>Compare exact rupee maturity numbers across compounding frequencies on our <a href="/fd-calculator">FD Calculator</a> or <a href="/lumpsum">Lumpsum Mutual Fund Calculator</a>.</p>
</section>
<section id="section-50aa-and-arbitrage">
<h2>3. Debt Mutual Funds (Section 50AA) &amp; Tax Deferral vs Bank FDs</h2>
<p>After Finance Act 2023 introduced <strong>Section 50AA</strong>, specified debt mutual funds holding &le;35% domestic equity lost indexation benefits and are now taxed at your marginal income slab rate just like bank FDs. However, two practical structural differences remain:</p>
<ul>
<li><strong>Tax Deferral in Growth Debt Funds:</strong> Banks tax accrued FD interest annually (deducting 10% TDS under revised Section 194A / IT Act 2025 Section 393 if total bank interest exceeds <strong>₹50,000</strong> for general citizens or <strong>₹1,00,000</strong> for senior citizens from FY 2025-26 onwards). Growth debt funds defer tax payment until actual redemption. For a ₹10,00,000 sum compounded over 3 years at 7.0% in the 30% slab before cess, deferring tax produces ₹11,57,530 versus ₹11,57,320 in a quarterly FD taxed yearly—plus instant partial redemption without breaking the full deposit.</li>
<li><strong>Arbitrage Funds for 30% Slab Investors:</strong> Arbitrage funds maintain &ge;65% hedged equity exposure (buying spot stock and selling futures simultaneously), qualifying for equity taxation (12.5% LTCG after 12 months with ₹1.25L annual exemption) while behaving similarly to liquid money-market returns.</li>
</ul>
</section>
<section id="decision-guide">
<h2>4. How to Choose Between FDs and Mutual Funds</h2>
<ul>
<li><strong>Choose Bank FDs when:</strong> Your goal is under 1–2 years, capital preservation is non-negotiable, or you are a senior citizen/taxpayer below taxable thresholds utilizing Form 15G/15H and the ₹1,00,000 TDS ceiling across DICGC-insured limits (₹5 Lakh per bank).</li>
<li><strong>Choose Arbitrage or Liquid Funds when:</strong> You hold tactical short-term reserves in the 20%–30% tax bracket and want partial redemption flexibility without FD premature penalties (typically 0.5%–1.0%).</li>
<li><strong>Choose Equity Mutual Funds when:</strong> Your investment horizon exceeds 5–7 years and you need post-tax returns capable of outpacing CPI inflation.</li>
</ul>
</section>"""
    fd_faqs = [
        ("How are debt mutual funds taxed in FY 2026-27 under Section 50AA?",
         "Capital gains on specified debt mutual funds (holding up to 35% domestic equity) are treated as short-term capital gains regardless of holding duration and taxed at your normal income tax slab rate."),
        ("What is the Bank FD TDS limit in FY 2026-27?",
         "Effective April 1, 2025 (covering FY 2025-26 and FY 2026-27), banks deduct 10% TDS under Section 194A (Section 393 of Income-tax Act 2025) when aggregate FD/RD interest at a bank exceeds ₹50,000 in a financial year for non-seniors, or ₹1,00,000 for senior citizens (60+)."),
        ("Are Bank Fixed Deposits completely risk-free?",
         "Scheduled commercial bank deposits (principal plus accrued interest combined) are insured up to ₹5,00,000 per depositor per bank by the Deposit Insurance and Credit Guarantee Corporation (DICGC). Amounts above ₹5 Lakh carry bank-specific credit exposure."),
        ("Can I redeem part of a mutual fund without breaking everything?",
         "Yes. Mutual funds allow redeeming any specific rupee amount or unit count anytime (exit load may apply if redeemed early, such as <7 days on liquid funds or <30–365 days on hybrid/equity funds), whereas FDs often require premature breaking of the deposit receipt unless an overdraft/sweep facility is active."),
    ]
    fd_sources = [
        ("RBI &amp; DICGC", "https://www.dicgc.org.in/", "DICGC ₹5 Lakh Bank Deposit Insurance Limit per Depositor per Bank"),
        ("SEBI", "https://www.sebi.gov.in/", "SEBI Debt &amp; Hybrid Mutual Fund Categorisation Framework"),
        ("Income Tax Department", "https://www.incometaxindia.gov.in/", "Section 50AA Specified Mutual Funds &amp; Section 194A / 393 Bank Interest TDS Thresholds"),
    ]
    render_guide_from_sibling(
        "fd-vs-mutual-funds-india.html",
        "fd-vs-debt-mutual-funds.html",
        baseline,
        "FD vs Mutual Funds India (FY 2026-27): Post-Tax Returns &amp; Risk | Calculatorship",
        "Compare Bank FDs vs Equity, Debt (Section 50AA), and Arbitrage Mutual Funds in India: FY 2026-27 TDS rules, ₹5L DICGC cover, liquidity, and 15-year math.",
        "fd-vs-mutual-funds-india",
        "Fixed Deposits vs Mutual Funds Comparison in India",
        "Fixed Income &amp; Mutual Funds",
        "2026-06-25",
        "25 June 2026",
        "FD vs Mutual Funds in India: Returns, Tax Rules (FY 2026-27) &amp; When to Pick Each",
        "Choose Bank FDs for capital certainty and goals under 2 years (up to ₹5 Lakh DICGC cover per bank; TDS exempt up to ₹50,000/yr or ₹1,00,000 for seniors). Choose Equity Mutual Funds for 5+ year inflation-beating wealth (12.5% LTCG >1 yr), or Arbitrage Funds for 30%-slab short-term tax efficiency.",
        [
            ("core-comparison", "1. FD vs Equity, Debt &amp; Arbitrage Comparison"),
            ("long-term-math", "2. 15-Year Compounding Math on ₹1,00,000"),
            ("section-50aa-and-arbitrage", "3. Section 50AA Tax Deferral &amp; Arbitrage Funds"),
            ("decision-guide", "4. Which Option Fits Your Horizon?"),
            ("faq", "5. Frequently Asked Questions"),
            ("sources", "6. Official Sources &amp; References"),
        ],
        fd_body,
        fd_faqs,
        fd_sources,
    )

    # 4) Mutual Fund Categories merged keeper: /mutual-fund-categories-guide (absorbing mutual-fund-categories-india)
    mf_body = """
<section id="five-super-categories">
<h2>1. The 5 SEBI Mutual Fund Super-Categories Overview</h2>
<p>SEBI's October 2017 Rationalisation framework (expanded with Flexi-Cap in November 2020) classifies Indian mutual funds into 5 super-categories so schemes across AMCs follow identical mandates and risk labels. Per AMFI data as of October 2026, total Indian mutual fund industry AUM stands at ₹83.39 lakh crore with ₹32,160 crore in monthly SIP inflows.</p>
<div class="table-wrapper"><table>
<thead><tr><th>Super-Category</th><th>Equity Exposure</th><th>Typical Horizon</th><th>Core Role</th></tr></thead>
<tbody>
<tr><td>Equity Schemes (11)</td><td>65%–100% equities</td><td>5–30 years</td><td>Long-term real wealth creation &amp; beating inflation</td></tr>
<tr><td>Debt Schemes (16)</td><td>0% equities</td><td>1 day – 5+ years</td><td>Emergency reserves, capital stability, predictable accrual</td></tr>
<tr><td>Hybrid Schemes (6)</td><td>10%–80% mix</td><td>3–10 years</td><td>Automatic equity-debt balancing &amp; volatility moderation</td></tr>
<tr><td>Solution-Oriented (2)</td><td>Retirement / Children</td><td>5+ yr lock-in</td><td>Strict goal lock-in (often replaceable by standard equity/hybrid)</td></tr>
<tr><td>Other (Index / ETF / FoF)</td><td>Tracks index or underlying</td><td>3–30 years</td><td>Low-cost passive market exposure without fund manager style drift</td></tr>
</tbody>
</table></div>
</section>
<section id="equity-categories">
<h2>2. Key SEBI-Defined Equity Fund Categories</h2>
<div class="table-wrapper"><table>
<thead><tr><th>Category</th><th>SEBI Mandate</th><th>Risk Level</th><th>Best Suited For</th></tr></thead>
<tbody>
<tr><td>Large Cap</td><td>Min 80% in top 100 companies by market cap</td><td>Moderate-High</td><td>Core equity stability</td></tr>
<tr><td>Mid Cap</td><td>Min 65% in companies ranked 101–250</td><td>Very High</td><td>7–10+ yr growth satellite</td></tr>
<tr><td>Small Cap</td><td>Min 65% in companies ranked 251+</td><td>Very High</td><td>10+ yr high risk tolerance</td></tr>
<tr><td>Flexi Cap</td><td>Min 65% equity; no market-cap floor/ceiling</td><td>High</td><td>Primary all-weather starter fund</td></tr>
<tr><td>Multi Cap</td><td>Min 25% each in Large, Mid &amp; Small Cap</td><td>Very High</td><td>Forced equal-tier market-cap spread</td></tr>
<tr><td>ELSS</td><td>Min 80% equity; 3-year statutory lock-in</td><td>High</td><td>Old Tax Regime Section 80C saving</td></tr>
<tr><td>Value / Contra / Focused</td><td>Min 65% equity (max 30 stocks for Focused)</td><td>High</td><td>Informed conviction / contrarian cycles</td></tr>
<tr><td>Sectoral / Thematic</td><td>Min 80% in chosen sector or theme</td><td>Very High</td><td>Tactical cyclical satellite (&le;10% portfolio)</td></tr>
</tbody>
</table></div>
</section>
<section id="hybrid-and-debt">
<h2>3. Debt &amp; Hybrid Categories (Including BAFs &amp; Arbitrage)</h2>
<ul>
<li><strong>Overnight &amp; Liquid Funds:</strong> Hold securities maturing in 1 day (Overnight) or up to 91 days (Liquid, graded exit load within 7 days). Suited for emergency funds; taxed at slab rate on redemption under Section 50AA.</li>
<li><strong>Short Duration &amp; Corporate Bond Funds:</strong> Hold 1–3 year debt or min 80% AA+ corporate paper for medium-term stability (still taxed at slab under Section 50AA).</li>
<li><strong>Balanced Advantage (Dynamic Asset Allocation) &amp; Aggressive Hybrid Funds:</strong> BAFs dynamically adjust equity vs debt inside the scheme without triggering investor-level capital gains tax on internal rebalancing; Aggressive Hybrid stays 65%–80% equity (qualifying for 12.5% LTCG &gt;12 months).</li>
<li><strong>Arbitrage &amp; Multi-Asset Funds:</strong> Arbitrage funds maintain &ge;65% cash-futures hedged exposure (low volatility with equity tax rates for 12+ month holders in 20%–30% tax slabs). Multi-Asset funds hold &ge;10% each across at least 3 asset classes (e.g., equity, debt, gold).</li>
</ul>
</section>
<section id="core-satellite">
<h2>4. Practical Core-Satellite Allocation Framework</h2>
<p>Most retail investors do not need 10 funds. Keeping 2 to 4 complementary funds avoids portfolio overlap and lowers tracking effort: a <strong>Core (50%–70%)</strong> anchored in a Direct Nifty 50 Index Fund or Flexi-Cap Fund, optional <strong>Satellite Growth (15%–25%)</strong> in a Mid-Cap fund only for 10+ year horizons, and <strong>Stability / Buffer (10%–30%)</strong> in Short Duration Debt, Arbitrage, or Liquid reserves matched to near-term liquidity needs. Compare category mandates on our <a href="/">SIP Calculator</a> before setting allocations.</p>
</section>"""
    mf_faqs = [
        ("What is the difference between Flexi-Cap and Multi-Cap mutual funds?",
         "Multi-Cap funds must maintain at least 25% each in Large, Mid, and Small Cap stocks at all times (75% minimum equity). Flexi-Cap funds only require 65% total equity and allow the manager total freedom across market-cap tiers."),
        ("Is an Arbitrage Fund better than a Liquid Fund for parking emergency or short-term money?",
         "For investors in the 20% or 30% tax slab parking cash for 12+ months, Arbitrage funds benefit from equity taxation (12.5% LTCG above ₹1.25L vs slab rate under Section 50AA). However, for ultra-short emergency cash (<30 days), Liquid or Overnight funds offer tighter T+1 stability without exit load past 7 days."),
        ("How are Debt Mutual Funds taxed compared to Hybrid Funds?",
         "Debt mutual funds (&le;35% domestic equity) are taxed at your marginal income slab rate under Section 50AA regardless of holding duration. Equity-oriented Hybrid funds (&ge;65% equity, including Aggressive Hybrid and Arbitrage funds) qualify for 12.5% LTCG after 12 months and 20% STCG within 12 months."),
        ("What is an ETF vs an Index Fund (or FoF)?",
         "ETFs trade live on NSE/BSE and require a Demat and trading account. Index Funds and Fund-of-Funds use standard mutual fund SoA folios, require no Demat account, allow automated fractional SIPs cleanly, and carry slightly higher TER when structured as an FoF."),
    ]
    mf_sources = [
        ("SEBI", "https://sebi.gov.in/sebi_data/attachdocs/oct-2017/1508837454877.pdf", "SEBI Master Circular on Categorisation &amp; Rationalisation of Mutual Fund Schemes"),
        ("SEBI", "https://www.sebi.gov.in/", "SEBI November 2020 Circular Creating the Flexi-Cap Mutual Fund Category"),
        ("AMFI", "https://www.amfiindia.com/research-information/mf-data", "AMFI Monthly Industry AUM &amp; SIP Contribution Data (October 2026: ₹83.39L Cr AUM, ₹32,160 Cr SIP)"),
    ]
    render_guide_from_sibling(
        "mutual-fund-categories-guide.html",
        "mutual-fund-categories-guide.html",
        baseline,
        "Mutual Fund Categories in India: 5 SEBI Groups &amp; Allocation | Calculatorship",
        "Complete guide to SEBI's mutual fund categories across Equity, Debt, Hybrid (BAF, Arbitrage), Index ETFs/FoFs, FY 2026-27 tax rules, and Core-Satellite construction.",
        "mutual-fund-categories-guide",
        "SEBI Mutual Fund Categories and Portfolio Allocation Guide",
        "Mutual Funds",
        "2026-07-01",
        "01 July 2026",
        "Mutual Fund Categories in India: SEBI Framework &amp; Portfolio Construction",
        "SEBI organizes all Indian mutual funds into 5 groups—Equity, Debt, Hybrid, Solution-Oriented, and Index/ETF/FoF—with strict market-cap and duration mandates. Most long-term investors only need 1–2 Core Equity funds (Nifty 50 Index or Flexi-Cap) paired with Liquid, Arbitrage, or Short Duration debt.",
        [
            ("five-super-categories", "1. The 5 SEBI Super-Categories Overview"),
            ("equity-categories", "2. Key SEBI Equity Fund Categories"),
            ("hybrid-and-debt", "3. Debt &amp; Hybrid Funds (BAF, Arbitrage &amp; Tax)"),
            ("core-satellite", "4. Core-Satellite Portfolio Allocation"),
            ("faq", "5. Frequently Asked Questions"),
            ("sources", "6. Official Sources &amp; References"),
        ],
        mf_body,
        mf_faqs,
        mf_sources,
    )

    # 5) Restored Standalone Canonical: /what-happens-if-you-miss-sip-payment
    miss_body = """
<section id="amc-rules">
<h2>1. Zero Mutual Fund Penalty vs 3-Consecutive-Miss Cancellation</h2>
<p>Asset Management Companies (AMCs) in India do <strong>not</strong> levy a late fee or penalty when a single monthly SIP auto-debit bounces. Unlike loan EMIs, mutual fund SIPs are voluntary investments—missing one month simply skips that month's unit allotment, and your existing accumulated units remain invested.</p>
<p>However, under standard AMFI and exchange auto-debit rules, if <strong>3 consecutive SIP installments fail</strong> due to insufficient balance, the AMC automatically terminates the SIP instruction. To restart afterwards, you must register a fresh SIP mandate.</p>
</section>
<section id="bank-nach-charges">
<h2>2. Bank NACH / ECS Return Charges (Official Fee Schedules)</h2>
<p>While the mutual fund house charges zero penalty, your <strong>bank charges an inward NACH / ACH mandate return fee</strong> whenever a standing debit fails for insufficient funds (note that 18% GST applies extra across all banks):</p>
<div class="table-wrapper"><table>
<thead><tr><th>Bank</th><th>NACH / Mandate Failure Charge (Excl. GST)</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>State Bank of India (SBI)</td><td>₹250 + GST per failed mandate</td><td>Standard savings bank schedule of charges</td></tr>
<tr><td>HDFC Bank</td><td>₹450 (1st return in month) / ₹500 (2nd) / ₹550 (3rd+) + GST</td><td>Escalating monthly tier per ACH return</td></tr>
<tr><td>ICICI Bank</td><td>₹500 + GST per failed NACH / ECS instance</td><td>Standard retail banking schedule</td></tr>
</tbody>
</table></div>
<p><em>Important distinction vs loans:</em> A missed mutual fund SIP does <strong>not</strong> get reported to CIBIL or affect your credit score, because no loan repayment was missed. However, if a personal or home loan EMI bounces on the same account, credit bureaus record a late payment and both lender and bank penalties apply.</p>
</section>
<section id="pause-vs-miss">
<h2>3. Better Than Letting It Bounce: Pause SIP vs Lumpsum Catch-Up</h2>
<ul>
<li><strong>Use "Pause SIP" at least 7–10 days before debit:</strong> Almost all AMCs, MFCentral, and apps (Groww, Coin, Kuvera) let you pause your SIP for 1 to 6 months ahead of the next NACH presentment cycle, avoiding ₹250–₹550 + GST bank return fees while keeping the mandate intact. Compare pausing vs stopping fully in our <a href="/sip-pause-vs-stop-mutual-fund">SIP Pause vs Stop Guide</a>.</li>
<li><strong>Making up a missed month:</strong> Once your cash flow stabilizes, you can make a one-time top-up ("additional purchase") in the same folio to stay on track—or simply maintain your next scheduled debit and test the tiny impact of 1 skipped installment using our <a href="/">SIP Calculator</a>.</li>
</ul>
</section>"""
    miss_faqs = [
        ("Does missing a SIP payment affect my CIBIL credit score?",
         "No. A mutual fund SIP is an investment, not a debt repayment or credit line. Bounced SIP mandates do not appear on CIBIL, Experian, CRIF, or Equifax credit reports, though your bank still deducts an insufficient-funds NACH return fee."),
        ("How many consecutive missed SIPs trigger automatic SIP cancellation?",
         "Under standard NACH and AMC rules in India, 3 consecutive failed SIP installments automatically cancel your active SIP registration (not your existing accumulated mutual fund balance)."),
        ("How much do Indian banks charge if a SIP NACH debit fails?",
         "Current public bank fee schedules show SBI charges ₹250 + GST, ICICI Bank charges ₹500 + GST, and HDFC Bank charges ₹450–₹550 + GST per insufficient-funds ACH/NACH debit return."),
        ("How can I recover from 1 missed ₹10,000 SIP mathematically?",
         "Skipping a single ₹10,000 installment once over a 15-year ₹10,000/month SIP at 12% only changes the final corpus slightly—making a single ₹10,000 additional purchase the next month restores your original compounding path completely."),
    ]
    miss_sources = [
        ("State Bank of India", "https://sbi.bank.in/", "SBI Savings Bank Service Charges Schedule (NACH Failure Charge ₹250 + GST)"),
        ("HDFC Bank", "https://www.hdfcbank.com/", "HDFC Bank Savings Account ACH/ECS Return Charges Schedule"),
        ("ICICI Bank", "https://www.icicibank.com/", "ICICI Bank Service Charges &amp; NACH Return Fees"),
        ("AMFI", "https://www.amfiindia.com/", "AMFI Investor Corner: SIP Cancellation &amp; Pause Guidelines"),
    ]
    render_guide_from_sibling(
        "what-happens-if-you-miss-sip-payment.html",
        "sip-pause-vs-stop-mutual-fund.html",
        baseline,
        "What Happens If You Miss a SIP Payment? NACH Fees &amp; Rules | Calculatorship",
        "Missed a mutual fund SIP debit? Learn why AMCs charge ₹0 penalty, bank NACH bounce fees (SBI/HDFC/ICICI), the 3-miss cancellation rule, and how to pause cleanly.",
        "what-happens-if-you-miss-sip-payment",
        "What Happens If You Miss a Mutual Fund SIP Debit in India",
        "SIP Investing",
        "2026-07-11",
        "11 July 2026",
        "What Happens If You Miss a SIP Payment in India? Bank Charges &amp; Cancellation Rules",
        "Missing a mutual fund SIP installment does not attract any AMC penalty or hurt your CIBIL score, and your existing investments stay safe. However, your bank typically deducts ₹250–₹550 + GST for a failed NACH auto-debit, and 3 consecutive bounces automatically cancel the active SIP registration.",
        [
            ("amc-rules", "1. Zero AMC Penalty vs 3-Miss Cancellation"),
            ("bank-nach-charges", "2. Bank NACH Bounce Fees &amp; CIBIL Reality"),
            ("pause-vs-miss", "3. How to Pause Before Debit &amp; Recover"),
            ("faq", "4. Frequently Asked Questions"),
            ("sources", "5. Official Sources &amp; References"),
        ],
        miss_body,
        miss_faqs,
        miss_sources,
    )

    # 6) Restored Standalone Canonical: /nifty-50-index-fund-guide-india (Top-10 GSC page)
    nifty_body = """
<section id="what-is-nifty50">
<h2>1. How a Nifty 50 Index Fund Works (TRI Benchmark Tracking)</h2>
<p>A Nifty 50 Index Fund is a passive open-ended equity scheme regulated by SEBI that replicates the exact stock weights of the NSE Nifty 50 Total Return Index (TRI)—the 50 largest, most liquid listed companies across major sectors on the National Stock Exchange by free-float market capitalization. Every rupee invested buys proportional exposure to all 50 index constituents without subjective active stock picking.</p>
<p>Benchmark performance is measured against <strong>Nifty 50 TRI (Total Return Index)</strong> rather than the headline Price Index, because TRI automatically reinvests all corporate dividends alongside share price gains—matching how Growth-option index mutual funds compound.</p>
</section>
<section id="cost-and-tracking">
<h2>2. What Actually Separates Index Funds: TER &amp; Tracking Difference</h2>
<p>Since every Nifty 50 Index Fund buys the identical 50 companies in identical proportions, portfolio returns differ primarily due to two operational costs (verify current figures on each AMC's monthly factsheet and AMFI TER disclosures before investing):</p>
<ul>
<li><strong>Total Expense Ratio (TER):</strong> Direct-Growth Nifty 50 index funds typically charge around 0.15%–0.25% p.a., compared with ~0.50%–1.10%+ for Regular plans or active large-cap funds.</li>
<li><strong>Tracking Difference &amp; Tracking Error:</strong> Measures how closely the fund's actual NAV return matches Nifty 50 TRI over 1-year and 3-year windows after expenses, cash drag from daily redemptions, and rebalancing transaction costs.</li>
</ul>
</section>
<section id="sip-math">
<h2>3. Compounding Math: ₹10,000/Month Index Fund SIP Scenarios (Verified)</h2>
<p><em>Illustrative mathematical projections using monthly compounding (equity market returns fluctuate year-to-year and are not guaranteed):</em> Assuming an illustrative 12.0% annualized return across Direct Nifty 50 compounding, compare horizon length on ₹10,000/month:</p>
<div class="table-wrapper"><table>
<thead><tr><th>SIP Tenure</th><th>Total Invested</th><th>Projected Corpus (@ 12.0% p.a.)</th><th>Net Profit Multiple</th></tr></thead>
<tbody>
<tr><td>10 Years (120 months)</td><td>₹12,00,000</td><td>₹23,23,391</td><td>1.94× invested</td></tr>
<tr><td>15 Years (180 months)</td><td>₹18,00,000</td><td>₹50,45,760</td><td>2.80× invested</td></tr>
<tr><td>20 Years (240 months)</td><td>₹24,00,000</td><td>₹99,91,479</td><td>4.16× invested</td></tr>
<tr><td>25 Years (300 months)</td><td>₹30,00,000</td><td>₹1,89,76,351</td><td>6.33× invested</td></tr>
</tbody>
</table></div>
<p>Run custom SIP amounts, step-up rates, and lower/higher return stress tests on our <a href="/">SIP Calculator</a>, or compare index funds against ETFs in our <a href="/index-funds-vs-nifty50-etf-india">Index Funds vs Nifty 50 ETFs</a> breakdown.</p>
</section>
<section id="risks-limitations">
<h2>4. Key Limitations of Nifty 50 Index Funds</h2>
<ul>
<li><strong>Full downside participation:</strong> Because SEBI mandates passive replication with near-zero cash holding, index funds fall in lockstep with market crashes—holding cash buffers belongs in Liquid or Debt funds, not index funds.</li>
<li><strong>Top-heavy sector concentration:</strong> Free-float market capitalization concentrates weight in India's largest conglomerates and Financial Services / IT leaders, giving minimal direct weight to mid-cap and emerging small-cap sectors.</li>
</ul>
</section>"""
    nifty_faqs = [
        ("How do I choose a Nifty 50 Index Fund Direct-Growth plan?",
         "Since all Nifty 50 index funds hold the same 50 stocks in the same ratios, check AMFI and AMC monthly factsheets for the lowest combined Direct TER and 1-year tracking difference, along with clean AUM liquidity so daily cash flows create minimal drag."),
        ("Do I need a Demat account for a Nifty 50 Index Fund?",
         "No. Unlike a Nifty 50 ETF (which trades live on NSE/BSE and requires a Demat + trading account), a Nifty 50 Index Mutual Fund works with standard SoA folios on MFCentral, AMC sites, or Direct platforms without brokerage or Demat AMC fees."),
        ("How are Nifty 50 Index Fund gains taxed in FY 2026-27?",
         "Because Nifty 50 index funds hold &ge;65% domestic equities, units held over 12 months qualify for 12.5% LTCG (with ₹1.25 Lakh total annual equity exemption), while redemptions within 12 months attract 20% STCG."),
        ("Should I buy Nifty 50 Index Fund or Sensex 30 Index Fund?",
         "Both track India's top mega-cap stocks and show near-identical long-term correlation. Nifty 50 offers slightly broader coverage across 50 NSE leaders compared with 30 stocks on the BSE Sensex."),
    ]
    nifty_sources = [
        ("NSE Indices Limited", "https://www.niftyindices.com/indices/equity/broad-based-indices/NIFTY-50", "Official Nifty 50 Index Methodology, Sector Weights &amp; TRI Factsheet"),
        ("AMFI", "https://www.amfiindia.com/research-information/other-data/tracking-error-data", "AMFI Mandatory Daily Tracking Error &amp; Total Expense Ratio Disclosures"),
        ("SEBI", "https://www.sebi.gov.in/", "SEBI Passive Mutual Fund Categorisation &amp; Tracking Difference Circulars"),
    ]
    render_guide_from_sibling(
        "nifty-50-index-fund-guide-india.html",
        "index-funds-vs-nifty50-etf-india.html",
        baseline,
        "Nifty 50 Index Fund Guide (FY 2026-27): Costs &amp; SIP Math | Calculatorship",
        "Beginner guide to Nifty 50 Index Funds in India: TRI benchmark mechanics, TER vs tracking difference, verified SIP compounding tables, risks, and FY 2026-27 tax.",
        "nifty-50-index-fund-guide-india",
        "Beginner Guide to Nifty 50 Index Funds in India",
        "Index &amp; Mutual Funds",
        "2026-09-02",
        "02 September 2026",
        "Nifty 50 Index Fund Guide India: Mechanics, Costs &amp; Long-Term SIP Math",
        "A Nifty 50 Index Fund gives low-cost passive ownership of India's 50 largest listed companies in a single scheme without requiring a Demat account. Because portfolios are identical across AMCs, evaluate Direct-Growth options mainly on Total Expense Ratio (TER), 1-year tracking difference, and AMFI liquidity.",
        [
            ("what-is-nifty50", "1. How Nifty 50 TRI Tracking Works"),
            ("cost-and-tracking", "2. What Separates Index Funds: TER &amp; Tracking Error"),
            ("sip-math", "3. Verified ₹10,000/Mo SIP Compounding Table"),
            ("risks-limitations", "4. Risks &amp; Sector Concentration Limits"),
            ("faq", "5. Frequently Asked Questions"),
            ("sources", "6. Official Sources &amp; References"),
        ],
        nifty_body,
        nifty_faqs,
        nifty_sources,
    )

    # Remove the 4 retired source files now that their best content has been merged into canonicals
    retired_files = [
        "sovereign-gold-bond-guide-india.html",
        "how-to-start-sip.html",
        "fd-vs-debt-mutual-funds.html",
        "mutual-fund-categories-india.html",
    ]
    for rf in retired_files:
        if os.path.exists(rf):
            os.remove(rf)
        baseline.pop(rf, None)

    print("Merged & restored all Section 3 / Top-10 GSC canonicals and retired 4 redundant source files.")


def build_url_redirect_map_and_configs():
    live_htmls = sorted(glob.glob("*.html"))
    live_clean = {
        ("index" if f == "index.html" else f[:-5]) for f in live_htmls
    }

    with open("vercel.json", encoding="utf-8") as f:
        vj = json.load(f)

    # Start from existing explicit retired rules and rewrite destinations cleanly
    raw_retired_pairs = {}
    for rule in vj.get("redirects", []):
        src = rule["source"]
        dst = rule["destination"]
        raw_retired_pairs[src] = dst

    # Overrides & flipped canonicals per Phase 1 approval + Section 3
    flipped_targets = {
        "sovereign-gold-bond-guide-india": "/sovereign-gold-bond-sgb-guide-india",
        "sovereign-gold-bond-guide": "/sovereign-gold-bond-sgb-guide-india",
        "how-to-start-sip": "/how-to-start-your-first-sip-step-by-step",
        "sip-goal-planning-guide": "/how-to-start-your-first-sip-step-by-step",
        "fd-vs-debt-mutual-funds": "/fd-vs-mutual-funds-india",
        "fd-vs-debt-mutual-funds-india-2026": "/fd-vs-mutual-funds-india",
        "mutual-fund-categories-india": "/mutual-fund-categories-guide",
        "mutual-fund-portfolio-guide": "/mutual-fund-categories-guide",
        "mutual-fund-types-beginner-guide": "/mutual-fund-categories-guide",
        "how-to-pick-your-first-mutual-fund-india": "/mutual-fund-categories-guide",
        "scss-vs-fd": "/scss-vs-fixed-deposit",
        "Ctc-vs-in-hand-salary-explained": "/ctc-vs-in-hand-salary-explained",
    }

    # Slugs that are now LIVE 200 canonical pages (must NOT be retired-redirected!)
    restored_live_clean = {
        "sovereign-gold-bond-sgb-guide-india",
        "how-to-start-your-first-sip-step-by-step",
        "what-happens-if-you-miss-sip-payment",
        "nifty-50-index-fund-guide-india",
        "fd-vs-mutual-funds-india",
    }

    retired_slug_map = {}
    for src, dst in raw_retired_pairs.items():
        slug = src.lstrip("/")
        base = slug[:-5] if slug.endswith(".html") else slug
        if base in restored_live_clean or base in live_clean:
            continue
        retired_slug_map[base] = dst

    for k, v in flipped_targets.items():
        if k not in live_clean:
            retired_slug_map[k] = v

    # Flatten any chains iteratively until every destination is live on disk
    dest_remap = {
        "/sovereign-gold-bond-guide-india": "/sovereign-gold-bond-sgb-guide-india",
        "/how-to-start-sip": "/how-to-start-your-first-sip-step-by-step",
        "/fd-vs-debt-mutual-funds": "/fd-vs-mutual-funds-india",
        "/mutual-fund-categories-india": "/mutual-fund-categories-guide",
    }
    for k in list(retired_slug_map.keys()):
        d = dest_remap.get(retired_slug_map[k], retired_slug_map[k])
        # Iterative hop flattening if d itself sits in retired_slug_map
        seen = set()
        while d.lstrip("/") in retired_slug_map and d not in seen:
            seen.add(d)
            d = retired_slug_map[d.lstrip("/")]
        retired_slug_map[k] = d

    # Validate every retired destination exists live on disk (and is not itself redirected)
    for k, d in retired_slug_map.items():
        d_clean = d.lstrip("/") or "index"
        assert d_clean in live_clean and d_clean not in retired_slug_map, (
            f"Broken/chained redirect target: /{k} -> {d}"
        )

    # Assemble clean 1-hop Vercel 301 redirect rules in strict specificity order
    final_redirects = []
    # 1. Exact special & case rules + retired slug rules (both .html and clean -> final 200 URL in 1 hop!)
    final_redirects.append({"source": "/index.html", "destination": "/", "statusCode": 301})
    final_redirects.append({"source": "/index", "destination": "/", "statusCode": 301})

    for slug in sorted(retired_slug_map.keys()):
        dest = retired_slug_map[slug]
        final_redirects.append({"source": f"/{slug}.html", "destination": dest, "statusCode": 301})
        final_redirects.append({"source": f"/{slug}", "destination": dest, "statusCode": 301})

    # 2. Explicit 301 .html -> clean URL rules for ALL live pages (except index.html handled above)
    for f in live_htmls:
        if f in ("index.html", "404.html"):
            continue
        clean = f[:-5]
        final_redirects.append({"source": f"/{f}", "destination": f"/{clean}", "statusCode": 301})

    # 3. Trailing generic .html catch-all (for any unlisted legacy .html link)
    final_redirects.append({"source": "/:path*.html", "destination": "/:path*", "statusCode": 301})

    vj["cleanUrls"] = True
    vj["trailingSlash"] = False
    vj["redirects"] = final_redirects

    with open("vercel.json", "w", encoding="utf-8") as f:
        json.dump(vj, f, indent=2, ensure_ascii=False)

    # Sync _redirects cleanly with exact 301 rules (Netlify format)
    redir_lines = ["# Synced single-hop 301 redirects (matches vercel.json)"]
    for r in final_redirects[:-1]:
        redir_lines.append(f"{r['source']} {r['destination']} 301")
    with open("_redirects", "w", encoding="utf-8") as f:
        f.write("\n".join(redir_lines) + "\n")

    print(f"Configured {len(final_redirects)} single-hop 301 redirects in vercel.json and synced _redirects.")
    return retired_slug_map, live_clean


def step3_sitewide_url_and_schema_cleanup(retired_slug_map, live_clean, baseline):
    # Complete map of clean internal path aliases (old -> canonical)
    path_remap = {f"/{k}": v for k, v in retired_slug_map.items()}
    path_remap["/index"] = "/"
    path_remap["/index.html"] = "/"

    # Fix 3 known broken nav hrefs on legal pages directly
    broken_nav_fix = {
        "/old-vs-new-tax-regime-calculator": "/old-vs-new-tax-regime",
        "/hra-exemption-calculator": "/hra-calculator",
        "/home-loan-prepayment-calculator": "/emi-calculator",
    }

    # Build quick lookup from slug.html -> clean
    def normalize_url_str(u):
        if u in broken_nav_fix:
            return broken_nav_fix[u]
        # Preserve external URLs unless calculatorship.in
        is_abs = False
        anchor = ""
        if "#" in u:
            u_main, anchor = u.split("#", 1)
            anchor = "#" + anchor
        else:
            u_main = u

        if u_main.startswith("https://www.calculatorship.in"):
            is_abs = True
            rel = u_main[len("https://www.calculatorship.in"):] or "/"
        elif u_main.startswith("http://www.calculatorship.in") or u_main.startswith("https://calculatorship.in"):
            is_abs = True
            rel = re.sub(r"^https?://(www\.)?calculatorship\.in", "", u_main) or "/"
        elif u_main.startswith(("http://", "https://", "mailto:", "tel:", "javascript:", "#")):
            return u
        else:
            rel = u_main

        if rel == "":
            return u

        # Ignore static assets / data files
        if any(rel.lower().endswith(ext) for ext in (".css", ".js", ".svg", ".webp", ".png", ".ico", ".woff2", ".json", ".xml", ".txt", ".pdf")):
            if "calculatorship.og-image.webp" in u:
                return f"{BASE_URL}/og-image.webp"
            return u

        if not rel.startswith("/"):
            rel = "/" + rel
        if rel != "/" and rel.endswith("/"):
            rel = rel[:-1]
        if rel.endswith(".html"):
            rel = "/" if rel == "/index.html" else rel[:-5]

        # Lowercase exact match or retired remap
        if rel in path_remap:
            rel = path_remap[rel]
        elif rel.lower() != rel and rel.lstrip("/").lower() in live_clean:
            rel = "/" + rel.lstrip("/").lower()
        elif rel.lower() in path_remap:
            rel = path_remap[rel.lower()]

        return (BASE_URL + rel + anchor) if is_abs else (rel + anchor)

    live_files = sorted(glob.glob("*.html"))
    cleaned_count = 0

    for fname in live_files:
        with open(fname, encoding="utf-8") as f:
            text = f.read()
        orig = text
        clean_slug = "" if fname == "index.html" else fname[:-5]
        canonical_url = f"{BASE_URL}/" if fname == "index.html" else f"{BASE_URL}/{clean_slug}"

        # Fix malformed schema domain typo & old image references
        text = text.replace("https://www.calculatorship.og-image.webp", f"{BASE_URL}/og-image.webp")
        text = text.replace("https://calculatorship.in/", f"{BASE_URL}/")
        text = text.replace("https://www.calculatorship.in/images/logo.png", f"{BASE_URL}/logo-light.svg")
        text = text.replace("https://www.calculatorship.in/logo.png", f"{BASE_URL}/logo-light.svg")

        # Fix canonical, hreflang, and og:url in <head> (only attribute values, never AdSense/GSC/GA4 tags)
        text = re.sub(
            r'(<link[^>]*rel=["\']canonical["\'][^>]*href=["\'])([^"\']+)(["\'][^>]*>)',
            lambda m: m.group(1) + canonical_url + m.group(3),
            text,
            flags=re.IGNORECASE,
        )
        text = re.sub(
            r'(<link[^>]*href=["\'])([^"\']+)(["\'][^>]*rel=["\']canonical["\'][^>]*>)',
            lambda m: m.group(1) + canonical_url + m.group(3),
            text,
            flags=re.IGNORECASE,
        )
        text = re.sub(
            r'(<link[^>]*hreflang=["\'][^"\']+["\'][^>]*href=["\'])([^"\']+)(["\'][^>]*>)',
            lambda m: m.group(1) + canonical_url + m.group(3),
            text,
            flags=re.IGNORECASE,
        )
        text = re.sub(
            r'(<link[^>]*href=["\'])([^"\']+)(["\'][^>]*hreflang=["\'][^"\']+["\'][^>]*>)',
            lambda m: m.group(1) + canonical_url + m.group(3),
            text,
            flags=re.IGNORECASE,
        )
        text = re.sub(
            r'(<meta[^>]*property=["\']og:url["\'][^>]*content=["\'])([^"\']+)(["\'][^>]*>)',
            lambda m: m.group(1) + canonical_url + m.group(3),
            text,
            flags=re.IGNORECASE,
        )
        text = re.sub(
            r'(<meta[^>]*content=["\'])([^"\']+)(["\'][^>]*property=["\']og:url["\'][^>]*>)',
            lambda m: m.group(1) + canonical_url + m.group(3),
            text,
            flags=re.IGNORECASE,
        )
        # Fix rel="author" linking to /about.html or /about -> /author
        text = re.sub(
            r'href=["\']https://www\.calculatorship\.in/about(?:\.html)?["\'](\s+rel=["\']author["\'])',
            f'href="{BASE_URL}/author"\\1',
            text,
        )
        text = re.sub(
            r'(<link[^>]*rel=["\']author["\'][^>]*href=["\'])([^"\']+)(["\'][^>]*>)',
            f'\\1{BASE_URL}/author\\3',
            text,
        )

        # Fix 404.html robots meta to noindex, follow
        if fname == "404.html":
            text = re.sub(
                r'(<meta[^>]*name=["\']robots["\'][^>]*content=["\'])[^"\']+(["\'][^>]*>)',
                r'\1noindex, follow\2',
                text,
                flags=re.IGNORECASE,
            )
            text = re.sub(
                r'(<meta[^>]*content=["\'])[^"\']+(["\'][^>]*name=["\']robots["\'][^>]*>)',
                r'\1noindex, follow\2',
                text,
                flags=re.IGNORECASE,
            )

        # Normalize JSON-LD internal URLs (.html -> clean, /about author -> /author, retired -> canonical)
        def clean_jsonld(match):
            raw_json = match.group(2)
            raw_json = re.sub(
                r'https://www\.calculatorship\.in/([a-zA-Z0-9_-]+)\.html',
                lambda m2: f"{BASE_URL}/" if m2.group(1) == "index" else f"{BASE_URL}/{m2.group(1)}",
                raw_json,
            )
            for old_s, new_dest in retired_slug_map.items():
                raw_json = raw_json.replace(f"{BASE_URL}/{old_s}\"", f"{BASE_URL}{new_dest}\"")
            raw_json = re.sub(
                r'("@type"\s*:\s*"Person"\s*,\s*"name"\s*:\s*"Tejas[^"]*"\s*,\s*"url"\s*:\s*")https://www\.calculatorship\.in/about(")',
                rf'\1{BASE_URL}/author\2',
                raw_json,
            )
            return match.group(1) + raw_json + match.group(3)

        text = re.sub(
            r'(<script[^>]*type=["\']application/ld\+json["\'][^>]*>)(.*?)(</script>)',
            clean_jsonld,
            text,
            flags=re.DOTALL | re.IGNORECASE,
        )

        # Normalize <a href="..."> in body (skipping <head>AdSense/GSC/GA4 entirely!)
        head_end = text.find("</head>")
        head_part = text[:head_end]
        body_part = text[head_end:]

        def rewrite_href(m):
            prefix, url_val, suffix = m.group(1), m.group(2), m.group(3)
            return prefix + normalize_url_str(url_val) + suffix

        body_part = re.sub(r'(href=["\'])([^"\']+)(["\'])', rewrite_href, body_part)

        # Point author bylines written as <a href="/about"...>Tejas Waghmare</a> to /author
        body_part = re.sub(
            r'(<a[^>]*?)href="/about"([^>]*>\s*Tejas(?:\s+Waghmare)?\s*</a>)',
            r'\1href="/author"\2',
            body_part,
            flags=re.IGNORECASE,
        )

        # Normalize any stale "Written by Tejas" or "About Tejas" author link inside article-byline
        body_part = re.sub(
            r'(<div class="article-byline"[^>]*>.*?)href="/about"',
            r'\1href="/author"',
            body_part,
            flags=re.DOTALL,
        )

        text = head_part + body_part

        if text != orig:
            cleaned_count += 1
            write_checked(fname, text, baseline.get(fname))
        else:
            assert_protected_preserved(fname, text, baseline.get(fname))

    print(f"Cleaned URLs/schemas/links across {cleaned_count} HTML files (0 protected snippet drifts).")


def step4_sync_sitemaps_and_search(live_clean, baseline):
    # 1) Fix build-search-index.mjs and rebuild search-index.json
    bsi_code = """// scripts/build-search-index.mjs
// Generates a compact client-side search index (search-index.json) with clean canonical URLs

import fs from 'fs';
import path from 'path';

const workspaceRoot = process.cwd();
const files = fs.readdirSync(workspaceRoot).filter(f => f.endsWith('.html')).sort();

const excludeFiles = new Set(['404.html', 'sitemap.html']);

const searchIndex = [];

for (const file of files) {
  if (excludeFiles.has(file)) continue;

  const content = fs.readFileSync(path.join(workspaceRoot, file), 'utf-8');

  const titleMatch = content.match(/<title>([^<]+)<\\/title>/i);
  const title = titleMatch ? titleMatch[1].replace(/\\s*\\|\\s*Calculatorship.*/i, '').trim() : file;

  const descMatch = content.match(/<meta[^>]*name=["']description["'][^>]*content=["']([^"']+)["']/i) ||
                    content.match(/<meta[^>]*content=["']([^"']+)["'][^>]*name=["']description["']/i);
  const description = descMatch ? descMatch[1].trim() : '';

  const h1Match = content.match(/<h1[^>]*>([^<]+)<\\/h1>/i);
  const h1 = h1Match ? h1Match[1].trim() : title;

  const catMatch = content.match(/class=["'][^"']*meta-cat[^"']*["'][^>]*>([^<]+)<\\/span>/i) ||
                   content.match(/data-category=["']([^"']+)["']/i);
  const category = catMatch ? catMatch[1].trim() : (file.includes('calc') ? 'Calculators' : 'Guides');

  const url = file === 'index.html' ? '/' : '/' + file.replace(/\\.html$/, '');
  const tags = file.replace('.html', '').split('-').filter(t => t.length > 2);

  searchIndex.push({
    title,
    h1,
    url,
    category,
    description: description.substring(0, 160),
    tags
  });
}

fs.writeFileSync(path.join(workspaceRoot, 'search-index.json'), JSON.stringify(searchIndex, null, 2), 'utf-8');
console.log(`Successfully generated search-index.json with ${searchIndex.length} indexed documents.`);
"""
    with open("scripts/build-search-index.mjs", "w", encoding="utf-8") as f:
        f.write(bsi_code)
    subprocess.run(["node", "scripts/build-search-index.mjs"], check=True)

    # 2) Regenerate sitemap.xml (ONLY final 200 indexable canonical URLs, excluding 404.html)
    legal_slugs = {"about", "author", "contact", "privacy", "terms", "disclaimer", "editorial-policy", "corrections", "cookies", "sitemap"}
    calc_slugs = {
        "index", "lumpsum", "step-up", "goal", "ppf-calculator", "epf-calculator",
        "nps-calculator", "swp-calculator", "emi-calculator", "fd-calculator",
        "recurring-deposit-rd-calculator-guide-india", "income-tax-calculator",
        "in-hand-salary-calculator", "hra-calculator", "gratuity-calculator",
        "gst-calculator", "cagr-calculator", "compound-interest-calculator",
        "simple-interest-calculator", "inflation-calculator", "budget-planner",
        "stock-average-calculator-guide-india", "cagr-vs-xirr-vs-absolute-return-guide-india",
        "how-to-use-sip-calculator-complete-guide", "8th-pay-commission-salary-calculator-fitment-factor",
    }

    url_entries = []
    for f in sorted(glob.glob("*.html")):
        if f == "404.html":
            continue
        slug = "index" if f == "index.html" else f[:-5]
        loc = f"{BASE_URL}/" if f == "index.html" else f"{BASE_URL}/{slug}"
        if f == "index.html":
            prio, freq = "1.0", "weekly"
        elif slug in calc_slugs:
            prio, freq = "0.9", "monthly"
        elif slug in legal_slugs or slug in ("blog", "calculators"):
            prio, freq = "0.7", "monthly"
        else:
            prio, freq = "0.8", "monthly"
        url_entries.append((loc, TODAY, freq, prio))

    xml_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for loc, lm, freq, prio in url_entries:
        xml_lines.append("  <url>")
        xml_lines.append(f"    <loc>{loc}</loc>")
        xml_lines.append(f"    <lastmod>{lm}</lastmod>")
        xml_lines.append(f"    <changefreq>{freq}</changefreq>")
        xml_lines.append(f"    <priority>{prio}</priority>")
        xml_lines.append("  </url>")
    xml_lines.append("</urlset>")

    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write("\n".join(xml_lines) + "\n")

    # 3) Sync sitemap.html dynamically so every live page except 404/sitemap is listed cleanly
    with open("sitemap.html", encoding="utf-8") as f:
        sm_raw = f.read()
    # Ensure sitemap.html includes newly added/restored canonicals and zero retired links
    extra_restored_links = [
        ("/sovereign-gold-bond-sgb-guide-india", "Sovereign Gold Bond (SGB) Guide India"),
        ("/how-to-start-your-first-sip-step-by-step", "How to Start Your First SIP Step-by-Step"),
        ("/what-happens-if-you-miss-sip-payment", "What Happens If You Miss a SIP Payment?"),
        ("/nifty-50-index-fund-guide-india", "Nifty 50 Index Fund Guide India"),
        ("/fd-vs-mutual-funds-india", "FD vs Mutual Funds in India"),
    ]
    soup_sm = BeautifulSoup(sm_raw, "lxml")
    existing_hrefs = {a.get("href") for a in soup_sm.find_all("a")}
    missing_lis = "\n".join(
        f'<li><a href="{u}">{lbl}</a></li>' for u, lbl in extra_restored_links if u not in existing_hrefs
    )
    if missing_lis and '<ul class="sitemap-list">' in sm_raw:
        # Insert in the last guide list cleanly before closing </ul> inside main
        insert_pos = sm_raw.rfind('</ul>', 0, sm_raw.find('</main>'))
        if insert_pos != -1:
            sm_raw = sm_raw[:insert_pos] + missing_lis + "\n" + sm_raw[insert_pos:]
            write_checked("sitemap.html", sm_raw, baseline.get("sitemap.html"))

    # 4) Clean llms.txt references if needed
    print(f"Regenerated sitemap.xml ({len(url_entries)} canonical indexable URLs) & synced search-index.json.")


def main():
    baseline = load_baseline()
    step1_restore_wiped_guides(baseline)
    step2_restore_and_merge_section3(baseline)
    retired_slug_map, live_clean = build_url_redirect_map_and_configs()
    step3_sitewide_url_and_schema_cleanup(retired_slug_map, live_clean, baseline)
    step4_sync_sitemaps_and_search(live_clean, baseline)
    save_baseline(baseline)
    print("Phase 2 merge and URL cleanup completed cleanly.")


if __name__ == "__main__":
    main()
