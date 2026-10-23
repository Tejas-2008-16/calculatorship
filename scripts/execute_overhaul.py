import os
import glob
import re
import json
from bs4 import BeautifulSoup

def clean_text_from_phrases(text):
    if not text: return ""
    for pat, rep in CLEANUP_PHRASES:
        text = re.sub(pat, rep, text, flags=re.I)
    return text

# Load all 171 HTML files
html_files = sorted(glob.glob('*.html'))
print(f"Total HTML files to process: {len(html_files)}")

# 1. Standard Header & Footer
HEADER_HTML = '''  <header class="site-header">
    <div class="header-inner">
      <a href="/" class="brand" aria-label="Calculatorship Homepage">
        <img src="/logo-light.svg" alt="Calculatorship — Free Financial Calculators for Indian Investors" width="220" height="38" loading="lazy">
      </a>
      <nav class="main-nav" aria-label="Primary Navigation">
        <div class="nav-dropdown">
          <a href="/" class="nav-dropdown-toggle">Calculators</a>
          <ul class="nav-dropdown-menu" role="menu">
            <li><a href="/">SIP Calculator</a></li>
            <li><a href="/lumpsum">Lumpsum Calculator</a></li>
            <li><a href="/step-up">Step-Up SIP</a></li>
            <li><a href="/goal">Goal Planner</a></li>
            <li><a href="/ppf-calculator">PPF Calculator</a></li>
            <li><a href="/swp-calculator">SWP Calculator</a></li>
            <li><a href="/emi-calculator">Loan EMI &amp; Prepay</a></li>
            <li class="nav-dropdown-divider" role="separator"></li>
            <li><a href="/fd-calculator">FD Calculator</a></li>
            <li><a href="/budget-planner">Budget Planner</a></li>
            <li><a href="/income-tax-calculator">Tax Calculator</a></li>
          </ul>
        </div>
        <a href="/blog">Blog &amp; Guides</a>
        <a href="/about">About</a>
        <a href="/contact">Contact</a>
      </nav>
      <div class="header-actions">
        <button class="nav-toggle" id="nav-toggle" type="button" aria-label="Toggle menu" aria-expanded="false">
          <span></span><span></span><span></span>
        </button>
      </div>
    </div>
  </header>'''

FOOTER_HTML = '''  <footer class="site-footer">
    <div class="footer-inner">
      <div class="footer-top">
        <div class="footer-brand">
          <a href="/"><img src="/logo-footer.svg" alt="Calculatorship — Free Financial Calculators for Indian Investors" width="200" height="36" style="display:block;" loading="lazy"></a>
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
              <li><a href="/swp-calculator">SWP Calculator</a></li>
              <li><a href="/emi-calculator">Loan EMI &amp; Prepay</a></li>
              <li><a href="/fd-calculator">FD Calculator</a></li>
              <li><a href="/budget-planner">Budget Planner</a></li>
              <li><a href="/income-tax-calculator">Tax Calculator</a></li>
            </ul>
          </div>
          <div class="footer-col">
            <h3>Legal &amp; Policy</h3>
            <ul>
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
              <li><a href="/contact">Contact</a></li>
              <li><a href="/blog">Blog &amp; Guides</a></li>
            </ul>
          </div>
        </div>
      </div>
      <div class="footer-bottom">
        <div class="footer-disclaimer">
          <strong>Educational Resource Notice:</strong> Calculatorship is an independent educational site run by a student. It is not registered with SEBI, AMFI, or RBI. Content and calculation tools are for educational awareness only and never constitute investment, tax, or legal advice. Mutual fund investments are subject to market risks. Real returns and tax rules vary. Check official notices and consult a qualified adviser before acting.
        </div>
        <div class="footer-copy">
          &copy; 2026 Calculatorship. All rights reserved. | <a href="/disclaimer">Disclaimer</a> | <a href="/terms">Terms</a> | <a href="/privacy">Privacy</a>
        </div>
      </div>
    </div>
  </footer>

  <button class="back-to-top" id="back-to-top" aria-label="Back to top">
    <svg viewBox="0 0 24 24" stroke-width="2.5" fill="none" stroke="currentColor"><polyline points="18 15 12 9 6 15"/></svg>
  </button>'''

DISCLAIMER_CALLOUT = '''<div class="educational-disclaimer" role="note" aria-label="Educational Disclaimer" style="background:#fffbeb; border-left:4px solid #f59e0b; padding:1rem 1.25rem; margin:1.5rem 0; border-radius:0 8px 8px 0; font-size:0.9rem; color:#78350f; line-height:1.65;">
  <strong>Educational content only.</strong> This page explains how a financial concept works. It is not investment, tax, legal or insurance advice, and it is not a recommendation to buy or sell anything. I am a student, not a SEBI-registered adviser or a Chartered Accountant. Tax rules, interest rates and limits change, so check the official source linked below before you act, and speak to a qualified professional about your own situation. Mutual fund investments are subject to market risks, and past performance does not guarantee future returns.
</div>'''
DISCLAIMER_TOP = DISCLAIMER_CALLOUT
DISCLAIMER_BOTTOM = DISCLAIMER_CALLOUT

CALC_ESTIMATE_NOTE = '<p class="calc-estimate-note" style="margin-top:0.75rem; font-size:0.85rem; color:var(--text-secondary); text-align:center;">Estimates only. Based on the inputs you entered and assumed returns. Real results will differ.</p>'

CALC_FILES = {
    'index.html', 'lumpsum.html', 'step-up.html', 'goal.html',
    'ppf-calculator.html', 'swp-calculator.html', 'emi-calculator.html',
    'fd-calculator.html', 'budget-planner.html', 'income-tax-calculator.html'
}

SPECIAL_PAGES = {'about.html', 'contact.html', 'privacy.html', 'cookies.html', 'terms.html', 'disclaimer.html', '404.html', 'sitemap.html'}

# Banned/hype word cleanups
CLEANUP_PHRASES = [
    (r'\bdemocratize\b', 'open access to'),
    (r'\bdemocratizing\b', 'opening access to'),
    (r'\bdemocratizes\b', 'opens access to'),
    (r'\bunlock\b', 'calculate'),
    (r'\bunlocking\b', 'calculating'),
    (r'\bunlocks\b', 'calculates'),
    (r'\bcomprehensive\b', 'detailed'),
    (r'\bmasterclass\b', 'guide'),
    (r'\bblueprint\b', 'guide'),
    (r'\bsupercharge\b', 'grow'),
    (r'\bgame-changer\b', 'useful difference'),
    (r'\bin today\'s fast-paced world\b', 'currently'),
    (r'\bnavigate the landscape\b', 'understand the options'),
    (r'\bnavigating the landscape\b', 'understanding the options'),
    (r'\bdelve\b', 'look into'),
    (r'\bdelving\b', 'looking into'),
    (r'\brobust\b', 'clear'),
    (r'\bseamless\b', 'direct'),
    (r'\bseamlessly\b', 'directly'),
    (r'\bleverage\b', 'use'),
    (r'\bleveraging\b', 'using'),
    (r'\bLet us consider\b', 'For example,'),
    (r'\bIt is important to note that\b', 'Note that'),
    (r'\bIt is important to note\b', 'Note that'),
    (r'\b100% free\b', 'free'),
    (r'\bzero risk\b', 'low risk'),
    (r'\bdestroys\b', 'reduces'),
    (r'\bdestroying\b', 'reducing'),
    (r'\bsilently halves\b', 'can reduce'),
    (r'\bmassive\b', 'substantial'),
    (r'\bGuaranteed\b', 'Fixed'),
    (r'\bguaranteed returns?\b', 'fixed returns'),
    (r'\bBeat the market\b', 'Track equity returns'),
    (r'\bbeating the market\b', 'tracking equity returns')
]

title_fixes = {
    'best-sip-amount-calculator-guide.html': 'How SIP Amounts Are Worked Out: Monthly Investing Math | Calculatorship',
    'elss-funds-tax-saving-guide.html': 'ELSS Funds Explained: How They Work Under Section 80C | Calculatorship',
    '5-common-sip-mistakes-to-avoid.html': '5 Common SIP Mistakes and How Rupee Cost Averaging Works | Calculatorship',
    'direct-vs-regular-mutual-funds.html': 'Direct vs Regular Mutual Funds: How Expense Ratios Differ | Calculatorship',
    'gold-vs-mutual-funds.html': 'Gold vs Mutual Funds: Comparing Historical Math & Taxation | Calculatorship',
    'term-insurance-guide-india.html': 'Term Insurance in India: Cover Math & Key Exclusions | Calculatorship',
    'term-insurance-vs-endowment-plans.html': 'Term Insurance vs Endowment Plans: Cost & Return Math | Calculatorship',
    'sovereign-gold-bond-guide-india.html': 'Sovereign Gold Bonds (SGB): Interest & Tax Rules | Calculatorship',
    'sovereign-gold-bond-sgb-guide-india.html': 'SGB Investment Rules: Sovereign Gold Bond Series Explained | Calculatorship',
    'fd-vs-debt-mutual-funds.html': 'Fixed Deposits vs Debt Mutual Funds: Post-Tax Yield Math | Calculatorship',
    'fd-vs-mutual-funds-india.html': 'Fixed Deposits vs Equity Mutual Funds: Risk & Return Math | Calculatorship',
    'nps-guide.html': 'National Pension System (NPS): Tier 1 & 2 Rules Explained | Calculatorship',
    'what-is-nps-national-pension-system-guide.html': 'NPS Architecture & Asset Classes Explained | Calculatorship',
    'nps-vs-mutual-funds.html': 'NPS vs Mutual Funds: Tax Breaks, Lock-Ins & Equity Caps | Calculatorship',
    'home-loan-prepayment-vs-sip-strategy.html': 'Home Loan Prepayment vs SIP: Comparing the Mathematics | Calculatorship',
    'arbitrage-funds-india-complete-guide.html': 'Arbitrage Funds Explained: Cash-Futures Math & Equity Tax | Calculatorship',
    'salary-hike-investment-strategy-india.html': 'Salary Hike Allocation: Step-Up Math for Salaried Indians | Calculatorship',
    'fire-movement-india.html': 'FIRE in India: Safe Withdrawal Rates & Retirement Maths | Calculatorship',
    'fire-retire-at-50-sip-calculation-india.html': 'Retiring at 50 in India: Target Corpus & Monthly SIP Math | Calculatorship',
    'retirement-planning-india.html': 'Retirement Planning in India: Inflation & Corpus Math | Calculatorship',
    'retirement-planning-guide.html': 'Retirement Corpus Calculations: Milestone & Pension Guide | Calculatorship',
    'reits-and-invits-in-india-guide.html': 'REITs and InvITs in India: Distribution Math & Tax Rules | Calculatorship',
    'crypto-vda-tax-india.html': 'Crypto & VDA Taxation in India: Section 115BBH & TDS Rules | Calculatorship',
    'us-stocks-india-tax-schedule-fa-guide.html': 'US Stock Taxation for Indian Residents: Schedule FA & LRS | Calculatorship',
    'systematic-transfer-plan-stp-guide.html': 'Systematic Transfer Plan (STP): Mechanics & Tax Impact | Calculatorship',
    'portfolio-rebalancing-guide-india.html': 'Portfolio Rebalancing: Asset Allocation Thresholds Explained | Calculatorship',
    'mutual-fund-exit-strategy-india.html': 'Mutual Fund Exit Strategy: When & How to Redeem Units | Calculatorship'
}

needs_verification_entries = []

for fpath in html_files:
    with open(fpath, 'r', encoding='utf-8', errors='ignore') as fp:
        raw_html = fp.read()

    # Determine canonical clean URL
    clean_slug = fpath.replace('.html', '')
    if fpath == 'index.html':
        canonical_url = 'https://www.calculatorship.in/'
    else:
        canonical_url = f'https://www.calculatorship.in/{clean_slug}'

    # 1. Strip AdSense, adsbygoogle, email protection, mailto, tel, old ads
    cleaned_html = raw_html
    cleaned_html = re.sub(r'<meta\s+name=["\']google-adsense-account["\'][^>]*>', '', cleaned_html, flags=re.I)
    cleaned_html = re.sub(r'<meta\s+name=["\']keywords["\'][^>]*>', '', cleaned_html, flags=re.I)
    cleaned_html = re.sub(r'<meta\s+name=["\']geo\.[^"\']+["\'][^>]*>', '', cleaned_html, flags=re.I)
    cleaned_html = re.sub(r'<meta\s+property=["\']geo\.[^"\']+["\'][^>]*>', '', cleaned_html, flags=re.I)
    cleaned_html = re.sub(r'<script\s+async\s+src=["\']https://pagead2\.googlesyndication\.com/[^"\']*["\'][^>]*></script>', '', cleaned_html, flags=re.I)
    cleaned_html = re.sub(r'<script\s+data-cfasync=["\']false["\']\s+src=["\']/cdn-cgi/scripts/[^"\']*email-decode\.min\.js["\']></script>', '', cleaned_html, flags=re.I)
    cleaned_html = re.sub(r'<script\s+type=["\']module["\']\s+src=["\']https://static\.cloudflareinsights\.com/[^"\']*["\'][^>]*></script>', '', cleaned_html, flags=re.I)
    cleaned_html = re.sub(r'<a\s+href=["\']mailto:[^"\']*["\'][^>]*>.*?</a>', '', cleaned_html, flags=re.I|re.DOTALL)
    cleaned_html = re.sub(r'mailto:[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+', '#', cleaned_html, flags=re.I)
    cleaned_html = re.sub(r'tel:[+0-9-]+', '#', cleaned_html, flags=re.I)
    cleaned_html = re.sub(r'tejascopywrites@gmail\.com', '', cleaned_html, flags=re.I)
    cleaned_html = re.sub(r'contact@calculatorship\.in', '', cleaned_html, flags=re.I)

    # Remove inline ad containers and cookie consent banner from bottom
    cleaned_html = re.sub(r'<div\s+id=["\']cookie-banner["\'][^>]*>.*?</div>\s*<script>.*?</script>', '', cleaned_html, flags=re.I|re.DOTALL)
    cleaned_html = re.sub(r'<div\s+id=["\']cookie-bar["\'][^>]*>.*?</div>\s*<div\s+id=["\']cookie-panel["\'][^>]*>.*?</div>\s*<script>.*?</script>', '', cleaned_html, flags=re.I|re.DOTALL)
    cleaned_html = re.sub(r'<ins\s+class=["\']adsbygoogle["\'][^>]*>.*?</ins>', '', cleaned_html, flags=re.I|re.DOTALL)
    cleaned_html = re.sub(r'\(adsbygoogle\s*=\s*window\.adsbygoogle\s*\|\|\s*\[\]\)\.push\({}\);?', '', cleaned_html, flags=re.I)

    # 2. Fix internal links: index.html -> /, and file.html -> /file
    # Replace href="index.html" with href="/"
    cleaned_html = re.sub(r'href=["\']index\.html(["\']|\#[^"\']*["\'])', r'href="/\1', cleaned_html)
    cleaned_html = re.sub(r'href=["\']/index\.html(["\']|\#[^"\']*["\'])', r'href="/\1', cleaned_html)
    # Replace internal .html links with clean URLs
    def replace_clean_link(match):
        prefix = match.group(1)
        target = match.group(2)
        suffix = match.group(3)
        # Don't touch external URLs or anchors
        if target.startswith('http') or target.startswith('//'):
            return match.group(0)
        clean = '/' + target.lstrip('/')
        return f'{prefix}{clean}{suffix}'

    cleaned_html = re.sub(r'(href=["\'])([^"\']+\.html)(["\']|\#[^"\']*["\'])', replace_clean_link, cleaned_html)

    # 3. Clean banned phrases in text content
    for pat, rep in CLEANUP_PHRASES:
        cleaned_html = re.sub(pat, rep, cleaned_html, flags=re.I)

    # 4. Standardize Header and Footer
    # Replace existing <header class="site-header">...</header>
    cleaned_html = re.sub(r'<header\s+class=["\']site-header["\'][^>]*>.*?</header>', HEADER_HTML, cleaned_html, flags=re.I|re.DOTALL)
    # Replace existing <footer class="site-footer">...</footer>
    cleaned_html = re.sub(r'<footer\s+class=["\']site-footer["\'][^>]*>.*?</footer>(?:\s*<button[^>]*back-to-top[^>]*>.*?</button>)?', FOOTER_HTML, cleaned_html, flags=re.I|re.DOTALL)

    # 5. Parse with BeautifulSoup for precise metadata, JSON-LD, disclaimers
    soup = BeautifulSoup(cleaned_html, 'html.parser')

    # Ensure <html lang="en-IN">
    if soup.html:
        soup.html['lang'] = 'en-IN'

    # Set robots meta tag
    robots = soup.find('meta', attrs={'name': 'robots'})
    if not robots:
        robots = soup.new_tag('meta', attrs={'name': 'robots'})
        if soup.head: soup.head.append(robots)
    robots['content'] = 'index, follow, max-image-preview:large'

    # Remove googlebot redundant tag if present
    for gbot in soup.find_all('meta', attrs={'name': 'googlebot'}):
        gbot.decompose()

    # Canonical
    canon = soup.find('link', attrs={'rel': 'canonical'})
    if not canon:
        canon = soup.new_tag('link', attrs={'rel': 'canonical'})
        if soup.head: soup.head.append(canon)
    canon['href'] = canonical_url

    # Specific Title overrides
    if fpath in title_fixes:
        if soup.title:
            soup.title.string = title_fixes[fpath]
        else:
            t_tag = soup.new_tag('title')
            t_tag.string = title_fixes[fpath]
            if soup.head: soup.head.append(t_tag)
    else:
        # Ensure title ends with | Calculatorship and length <= 60
        curr_title = soup.title.string.strip() if soup.title and soup.title.string else 'Calculatorship Financial Tool'
        curr_title = clean_text_from_phrases(curr_title)
        if not curr_title.endswith('| Calculatorship'):
            curr_title = curr_title.split('|')[0].strip() + ' | Calculatorship'
        if len(curr_title) > 60:
            base = curr_title.replace(' | Calculatorship', '').strip()
            max_base = 60 - len(' | Calculatorship')
            if len(base) > max_base:
                base = base[:max_base-3].strip() + '...'
            curr_title = base + ' | Calculatorship'
        if soup.title:
            soup.title.string = curr_title

    # Meta Description ensure 140-160 chars
    mdesc = soup.find('meta', attrs={'name': 'description'})
    if not mdesc:
        mdesc = soup.new_tag('meta', attrs={'name': 'description'})
        if soup.head: soup.head.append(mdesc)
    d_text = mdesc.get('content', '').strip()
    d_text = clean_text_from_phrases(d_text)
    if len(d_text) > 160:
        cut = d_text[:157]
        last_sp = cut.rfind(' ')
        d_text = cut[:last_sp] + '...'
    elif len(d_text) < 140:
        if not d_text.endswith('.'): d_text += '.'
        d_text += ' Explore the worked math, official rules, and illustrative tables.'
        if len(d_text) > 160:
            cut = d_text[:157]
            last_sp = cut.rfind(' ')
            d_text = cut[:last_sp] + '...'
    mdesc['content'] = d_text

    # OG and Twitter sync
    og_title = soup.find('meta', attrs={'property': 'og:title'})
    if not og_title:
        og_title = soup.new_tag('meta', attrs={'property': 'og:title'})
        if soup.head: soup.head.append(og_title)
    og_title['content'] = soup.title.string if soup.title else 'Calculatorship'

    og_desc = soup.find('meta', attrs={'property': 'og:description'})
    if not og_desc:
        og_desc = soup.new_tag('meta', attrs={'property': 'og:description'})
        if soup.head: soup.head.append(og_desc)
    og_desc['content'] = d_text

    og_url = soup.find('meta', attrs={'property': 'og:url'})
    if not og_url:
        og_url = soup.new_tag('meta', attrs={'property': 'og:url'})
        if soup.head: soup.head.append(og_url)
    og_url['content'] = canonical_url

    og_type = soup.find('meta', attrs={'property': 'og:type'})
    if not og_type:
        og_type = soup.new_tag('meta', attrs={'property': 'og:type'})
        if soup.head: soup.head.append(og_type)
    og_type['content'] = 'website' if fpath in CALC_FILES or fpath in SPECIAL_PAGES else 'article'

    # Twitter
    tw_title = soup.find('meta', attrs={'name': 'twitter:title'})
    if not tw_title:
        tw_title = soup.new_tag('meta', attrs={'name': 'twitter:title'})
        if soup.head: soup.head.append(tw_title)
    tw_title['content'] = soup.title.string if soup.title else 'Calculatorship'

    tw_desc = soup.find('meta', attrs={'name': 'twitter:description'})
    if not tw_desc:
        tw_desc = soup.new_tag('meta', attrs={'name': 'twitter:description'})
        if soup.head: soup.head.append(tw_desc)
    tw_desc['content'] = d_text

    # Images: ensure alt text and lazy loading
    for img in soup.find_all('img'):
        if not img.get('alt') or not img['alt'].strip():
            img['alt'] = 'Calculatorship illustration'
        if not img.get('loading') and 'logo' not in img.get('src', ''):
            img['loading'] = 'lazy'

    # Check H1 tags
    h1s = soup.find_all('h1')
    if len(h1s) > 1:
        # Convert subsequent H1s to H2
        for h1_extra in h1s[1:]:
            h1_extra.name = 'h2'

    # Clean JSON-LD of any emails, personal data, and ensure Tejas as Person
    for s in soup.find_all('script', attrs={'type': 'application/ld+json'}):
        try:
            if not s.string: continue
            data = json.loads(s.string)
            def clean_ld(obj):
                if isinstance(obj, dict):
                    obj.pop('email', None)
                    obj.pop('telephone', None)
                    obj.pop('contactPoint', None)
                    if obj.get('@type') == 'Person':
                        obj.pop('sameAs', None)
                        obj['name'] = 'Tejas'
                    if obj.get('@type') == 'Organization':
                        obj.pop('sameAs', None)
                        obj.pop('founder', None)
                        obj.pop('foundingDate', None)
                    for k, v in list(obj.items()):
                        clean_ld(v)
                elif isinstance(obj, list):
                    for item in obj:
                        clean_ld(item)
            clean_ld(data)
            s.string = json.dumps(data, indent=2)
        except Exception:
            pass

    # Insert Disclaimers
    # Check if educational disclaimer already present
    existing_disc = soup.find_all(class_='educational-disclaimer')
    for ed in existing_disc:
        ed.decompose()
    # Remove old financial-disclaimer
    for fd in soup.find_all(class_='financial-disclaimer'):
        fd.decompose()

    # Place top disclaimer under H1
    main_h1 = soup.find('h1')
    if main_h1 and fpath not in ['404.html']:
        top_disc_soup = BeautifulSoup(DISCLAIMER_TOP, 'html.parser')
        main_h1.insert_after(top_disc_soup)

    # Place bottom disclaimer before footer or end of article
    main_article = soup.find('article') or soup.find('main')
    if main_article and fpath not in ['404.html']:
        bot_disc_soup = BeautifulSoup(DISCLAIMER_BOTTOM, 'html.parser')
        main_article.append(bot_disc_soup)

    # Add calculator estimate note under calculator summary card
    if fpath in CALC_FILES:
        res_box = soup.find(class_=re.compile(r'calc-summary-card|calc-result-box|results-container', re.I))
        if res_box and not res_box.find(class_='calc-estimate-note'):
            note_soup = BeautifulSoup(CALC_ESTIMATE_NOTE, 'html.parser')
            res_box.append(note_soup)

    # Save modified file
    with open(fpath, 'w', encoding='utf-8') as fp_out:
        fp_out.write(str(soup))

print("Completed batch overhaul across all HTML files.")
