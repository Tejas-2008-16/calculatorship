import glob
import re
import os
import json
from bs4 import BeautifulSoup
from datetime import datetime

CATEGORIES = [
    "All",
    "SIP & Mutual Funds",
    "Tax & Financial Planning",
    "Retirement & Pension",
    "Fixed Income & FDs",
    "Personal Finance & Budgeting",
    "Goal Planning & Wealth",
    "Loans & Real Estate"
]

CALC_FILES = {
    'index.html', 'lumpsum.html', 'step-up.html', 'goal.html',
    'ppf-calculator.html', 'swp-calculator.html', 'emi-calculator.html',
    'fd-calculator.html', 'budget-planner.html', 'income-tax-calculator.html',
    'gratuity-calculator.html', 'gst-calculator.html', 'compound-interest-calculator.html',
    'rd-calculator.html', 'nps-calculator.html', 'epf-calculator.html',
    'hra-calculator.html', 'in-hand-salary-calculator.html', 'cagr-calculator.html',
    'simple-interest-calculator.html', 'inflation-calculator.html', 'calculators.html'
}

SPECIAL_PAGES = {
    'about.html', 'contact.html', 'privacy.html', 'cookies.html',
    'terms.html', 'disclaimer.html', '404.html', 'sitemap.html', 'blog.html',
    'editorial-policy.html', 'corrections.html'
}

all_html = sorted(glob.glob('*.html'))
guide_files = [f for f in all_html if f not in CALC_FILES and f not in SPECIAL_PAGES]
print(f"Total guide files for blog index: {len(guide_files)}")

cat_rules = {
    'SIP & Mutual Funds': ['sip', 'mutual-fund', 'nav', 'cagr', 'etf', 'ratio', 'compounding', 'averaging', 'factor', 'index-fund', 'small-cap', 'flexi-cap', 'arbitrage'],
    'Tax & Financial Planning': ['tax', 'itr', '80c', '80d', '80e', '80g', '80t', '89', 'regime', 'capital-gain', 'tds', 'tcs', 'gift-tax', 'dividend', 'freelancer', 'presumptive', 'hra', 'leave-encashment'],
    'Retirement & Pension': ['pension', 'nps', 'epf', 'vpf', 'retirement', 'gratuity', 'swp', 'apy', 'ups'],
    'Fixed Income & FDs': ['fd', 'fixed-deposit', 'rd', 'recurring-deposit', 'kvp', 'nsc', 'mssc', 'pomis', 'potd', 'bonds', 'treasury-bills', 'post-office', 'savings'],
    'Personal Finance & Budgeting': ['salary', 'budget', 'emergency', 'brain', 'rule', 'inflation', '50-30-20'],
    'Goal Planning & Wealth': ['gold', 'sgb', 'wealth', 'crore', 'child-education', 'wedding', 'muhurat', 'ipo', 'us-stocks', 'reits', 'crypto', 'silver'],
    'Loans & Real Estate': ['loan', 'emi', 'cibil', 'credit-score', 'repo-rate', 'home-loan', 'car-loan']
}

def determine_category(fpath, soup):
    mcat = soup.find(class_='meta-cat')
    if mcat and mcat.get_text().strip() in CATEGORIES:
        return mcat.get_text().strip()
    
    fname = fpath.lower()
    for cat, kws in cat_rules.items():
        for kw in kws:
            if kw in fname:
                return cat
    return 'Personal Finance & Budgeting'

MONTH_MAP = {
    'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6,
    'jul': 7, 'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12
}

def parse_date_to_timestamp(date_iso, date_str):
    if date_iso:
        clean_iso = date_iso.split('T')[0]
        try:
            parts = [int(p) for p in clean_iso.split('-')]
            if len(parts) == 3:
                return datetime(parts[0], parts[1], parts[2]).timestamp()
        except Exception:
            pass

    if date_str:
        m_day_month_yr = re.search(r'(\d{1,2})\s+([a-zA-Z]+)\s+(\d{4})', date_str)
        if m_day_month_yr:
            day = int(m_day_month_yr.group(1))
            month_s = m_day_month_yr.group(2)[:3].lower()
            month = MONTH_MAP.get(month_s, 10)
            year = int(m_day_month_yr.group(3))
            return datetime(year, month, day).timestamp()

        m_month_yr = re.search(r'([a-zA-Z]+)\s+(\d{4})', date_str)
        if m_month_yr:
            month_s = m_month_yr.group(1)[:3].lower()
            month = MONTH_MAP.get(month_s, 10)
            year = int(m_month_yr.group(2))
            return datetime(year, month, 1).timestamp()

    return datetime(2026, 1, 1).timestamp()

cards_data = []

for fpath in guide_files:
    with open(fpath, 'r', encoding='utf-8', errors='ignore') as fp:
        raw_html = fp.read()
        soup = BeautifulSoup(raw_html, 'html.parser')

    # Title
    t_tag = soup.find('h1')
    title = t_tag.get_text().strip() if t_tag else fpath.replace('-', ' ').replace('.html', '').title()
    title = re.sub(r'\|\s*Calculatorship', '', title).strip()

    # Excerpt
    mdesc = soup.find('meta', attrs={'name': 'description'})
    desc = mdesc['content'].strip() if mdesc and mdesc.get('content') else 'Read the complete breakdown with worked Indian numerical examples.'
    
    # Category
    cat = determine_category(fpath, soup)

    # Date from JSON-LD
    date_iso = ''
    for sc in soup.find_all('script', type='application/ld+json'):
        if sc.string and 'datePublished' in sc.string:
            m = re.search(r'"datePublished"\s*:\s*"([^"]+)"', sc.string)
            if m:
                date_iso = m.group(1)
                break

    # Date string from visible tag
    d_tag = soup.find(class_=re.compile(r'article-date|date-tag|byline', re.I))
    date_str = d_tag.get_text().strip() if d_tag else ''
    date_str = re.sub(r'^(Published:\s*|Last updated:\s*)', '', date_str).strip()
    
    if not date_str and date_iso:
        iso_clean = date_iso.split('T')[0]
        p = iso_clean.split('-')
        if len(p) == 3:
            inv_map = {1:'Jan',2:'Feb',3:'Mar',4:'Apr',5:'May',6:'Jun',7:'Jul',8:'Aug',9:'Sep',10:'Oct',11:'Nov',12:'Dec'}
            date_str = f"{int(p[2]):02d} {inv_map.get(int(p[1]), 'Oct')} {p[0]}"
    
    if not date_str:
        date_str = 'October 2026'

    timestamp = parse_date_to_timestamp(date_iso, date_str)

    # Read time
    text = soup.get_text()
    words = len(re.findall(r'\b\w+\b', text))
    read_time = max(5, round(words / 220))

    clean_link = '/' + fpath.replace('.html', '')

    cards_data.append({
        'file': fpath,
        'link': clean_link,
        'title': title,
        'description': desc,
        'category': cat,
        'date': date_str,
        'date_iso': date_iso,
        'timestamp': timestamp,
        'read_time': read_time
    })

# Strict chronological sort: newest articles first (top), oldest articles last (bottom)
cards_data.sort(key=lambda x: -x['timestamp'])

print(f"Top 5 articles after sorting:")
for idx, c in enumerate(cards_data[:5]):
    print(f" {idx+1}. [{c['date']}] {c['title'][:60]} -> {c['link']}")

cat_counts = {c: 0 for c in CATEGORIES}
for item in cards_data:
    cat_counts[item['category']] = cat_counts.get(item['category'], 0) + 1
    cat_counts['All'] += 1

# Generate pills
pills_html = '<div class="blog-filter-pills" id="categoryFilterBar">\n'
for cat in CATEGORIES:
    active_cls = ' active' if cat == 'All' else ''
    pills_html += f'  <button class="filter-pill-btn{active_cls}" data-category="{cat}">{cat} ({cat_counts[cat]})</button>\n'
pills_html += '</div>'

# Generate cards (Clean editorial style, zero AI slop badges)
cards_html = '<div id="articlesGrid" style="display:grid; grid-template-columns:repeat(auto-fill, minmax(360px, 1fr)); gap:28px;">\n'
for item in cards_data:
    cards_html += f'''  <article class="calc-link-card article-card-item" data-category="{item['category']}" style="padding:32px; display:flex; flex-direction:column; justify-content:space-between;">
    <div>
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:14px; gap:8px; flex-wrap:wrap;">
        <span class="meta-cat">{item['category']}</span>
        <span class="article-date-tag">{item['date']}</span>
      </div>
      <h2 style="font-size:1.24rem; font-weight:800; line-height:1.4; margin-bottom:12px;">
        <a href="{item['link']}" style="color:var(--text-primary); text-decoration:none;">{item['title']}</a>
      </h2>
      <p style="margin:0 0 20px; font-size:0.95rem; color:var(--text-secondary); line-height:1.65;">
        {item['description']}
      </p>
    </div>
    <div style="display:flex; justify-content:space-between; align-items:center; margin-top:auto; padding-top:16px; border-top:1px solid var(--border-soft);">
      <a class="card-action" href="{item['link']}" style="font-size:0.92rem; font-weight:700;">Read Guide &rarr;</a>
      <span style="font-size:0.85rem; color:var(--text-secondary); font-weight:600;">{item['read_time']} min read</span>
    </div>
  </article>\n'''
cards_html += '</div>'

HEADER_DROPDOWN_HTML = '''  <header class="site-header">
    <div class="header-inner">
      <a href="/" class="brand" aria-label="Calculatorship Homepage">
        <img src="/logo-light.svg" alt="Calculatorship — Free Financial Calculators for Indian Investors" width="220" height="38" loading="lazy">
      </a>
      <nav class="main-nav" aria-label="Primary Navigation">
        <div class="nav-dropdown">
          <a href="/calculators.html" class="nav-dropdown-toggle">Calculators</a>
          <div class="nav-dropdown-menu" role="menu">
            <div class="nav-dropdown-grid">
              <div class="nav-dropdown-group">
                <div class="nav-dropdown-group-title">Investing</div>
                <ul class="nav-dropdown-group-list">
                  <li><a href="/">SIP Calculator</a></li>
                  <li><a href="/lumpsum.html">Lumpsum</a></li>
                  <li><a href="/step-up.html">Step-Up SIP</a></li>
                  <li><a href="/cagr-calculator.html">CAGR Calculator</a></li>
                  <li><a href="/compound-interest-calculator.html">Compound Interest</a></li>
                  <li><a href="/simple-interest-calculator.html">Simple Interest</a></li>
                </ul>
              </div>
              <div class="nav-dropdown-group">
                <div class="nav-dropdown-group-title">Retirement &amp; Banking</div>
                <ul class="nav-dropdown-group-list">
                  <li><a href="/ppf-calculator.html">PPF Calculator</a></li>
                  <li><a href="/epf-calculator.html">EPF Calculator</a></li>
                  <li><a href="/nps-calculator.html">NPS Calculator</a></li>
                  <li><a href="/swp-calculator.html">SWP Calculator</a></li>
                  <li><a href="/fd-calculator.html">FD Calculator</a></li>
                  <li><a href="/rd-calculator.html">RD Calculator</a></li>
                </ul>
              </div>
              <div class="nav-dropdown-group">
                <div class="nav-dropdown-group-title">Tax, Salary &amp; Loans</div>
                <ul class="nav-dropdown-group-list">
                  <li><a href="/income-tax-calculator.html">Income Tax (FY 26-27)</a></li>
                  <li><a href="/in-hand-salary-calculator.html">In-Hand Salary</a></li>
                  <li><a href="/hra-calculator.html">HRA Exemption</a></li>
                  <li><a href="/gratuity-calculator.html">Gratuity (15/26)</a></li>
                  <li><a href="/gst-calculator.html">GST Calculator</a></li>
                  <li><a href="/emi-calculator.html">Loan EMI &amp; Prepay</a></li>
                  <li><a href="/budget-planner.html">50/30/20 Budget</a></li>
                  <li><a href="/inflation-calculator.html">Inflation Planner</a></li>
                </ul>
              </div>
            </div>
            <div class="nav-dropdown-footer">
              <a href="/calculators.html">Browse All 21 Calculators Directory &rarr;</a>
            </div>
          </div>
        </div>
        <a href="/blog.html" class="active">Blog &amp; Guides</a>
        <a href="/about.html">About</a>
        <a href="/contact.html">Contact</a>
      </nav>
      <div class="header-actions">
        <button class="nav-toggle" id="nav-toggle" type="button" aria-label="Toggle menu" aria-expanded="false">
          <span></span><span></span><span></span>
        </button>
      </div>
    </div>
  </header>'''

blog_template = f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
  <meta charset="utf-8"/>
  <meta content="wI-yq01MPBD-S1JZtupXa2CAdSvWceD5Kv0FvPJFDM8" name="google-site-verification"/>
  <meta content="width=device-width, initial-scale=1.0" name="viewport"/>
  <title>Financial Guides for Indian Investors | Calculatorship</title>
  <meta content="Browse {len(cards_data)} independent financial guides explaining personal finance, SIP math, mutual funds, income tax, and loan rules for Indian earners." name="description"/>
  <link href="https://www.calculatorship.in/blog" rel="canonical"/>
  <meta content="Financial Guides for Indian Investors | Calculatorship" property="og:title"/>
  <meta content="Browse {len(cards_data)} independent financial guides explaining personal finance, SIP math, mutual funds, income tax, and loan rules for Indian earners." property="og:description"/>
  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="icon" type="image/x-icon" href="/favicon.ico">
  <link rel="apple-touch-icon" sizes="180x180" href="/favicon.svg">
  <link rel="stylesheet" href="style.css?v=2.2">
  <meta content="https://www.calculatorship.in/blog" property="og:url"/>
  <meta content="website" property="og:type"/>
  <meta content="Calculatorship" property="og:site_name"/>
  <meta content="https://www.calculatorship.in/og-image.webp" property="og:image"/>
  <meta content="summary_large_image" name="twitter:card"/>
  <meta content="Financial Guides for Indian Investors | Calculatorship" name="twitter:title"/>
  <meta content="Browse {len(cards_data)} independent financial guides explaining personal finance, SIP math, mutual funds, income tax, and loan rules for Indian earners." name="twitter:description"/>
  <meta content="index, follow, max-image-preview:large" name="robots"/>
  <meta content="#F3F7F5" name="theme-color"/>
  <!-- Google Analytics 4 (GA4) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-0C93Q0VBQP"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', 'G-0C93Q0VBQP');
  </script>
</head>
<body>
{HEADER_DROPDOWN_HTML}

  <div class="breadcrumb-bar">
    <nav class="breadcrumb" aria-label="Breadcrumbs">
      <ol>
        <li><a href="/">Home</a></li>
        <li aria-current="page">Blog &amp; Knowledge Hub</li>
      </ol>
    </nav>
  </div>

  <main id="main-content" style="max-width:1540px; margin:0 auto; padding:0 24px 60px;">
    <div class="calc-hero" style="text-align:center; padding:40px 16px 28px;">
      <h1 style="font-size:2.2rem; font-weight:800; margin-bottom:12px;">Financial Planning &amp; Wealth Guides</h1>
      <p style="font-size:1.05rem; color:var(--text-secondary); max-width:760px; margin:0 auto;">
        Browse <strong style="color:var(--emerald-dark); font-weight:800;">{len(cards_data)}</strong> student-written, independent guides explaining financial maths, tax provisions, and compounding rules for Indian salaried professionals and savers.
      </p>
    </div>

    <div style="margin:24px 0 36px;">
      {pills_html}
    </div>

    <div style="margin-bottom:24px; font-size:0.95rem; color:var(--text-secondary);">
      Showing <strong id="visibleCount">{len(cards_data)}</strong> guides
    </div>

    {cards_html}

    <script>
      (function() {{
        var pills = document.querySelectorAll('.filter-pill-btn');
        var cards = document.querySelectorAll('.article-card-item');
        var countEl = document.getElementById('visibleCount');

        pills.forEach(function(btn) {{
          btn.addEventListener('click', function() {{
            pills.forEach(function(p) {{ p.classList.remove('active'); }});
            btn.classList.add('active');
            var cat = btn.getAttribute('data-category');
            var visible = 0;

            cards.forEach(function(card) {{
              if (cat === 'All' || card.getAttribute('data-category') === cat) {{
                card.style.display = 'flex';
                visible++;
              }} else {{
                card.style.display = 'none';
              }}
            }});
            if (countEl) countEl.textContent = visible;
          }});
        }});
      }})();
    </script>
  </main>

  <footer class="site-footer">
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
  </button>
  <script src="theme.js?v=2.2"></script>
</body>
</html>
'''

with open('blog.html', 'w', encoding='utf-8') as f_out:
    f_out.write(blog_template)

print("Successfully rebuilt blog.html with chronologically sorted cards (22 Oct at top with NEW badges).")
