import os
import glob
import re
from bs4 import BeautifulSoup
import xml.etree.ElementTree as ET

# Canonical header template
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

DISCLAIMER_CALLOUT = '''<div class="disclaimer-callout" role="note" aria-label="Educational Disclaimer" style="background:#fff8e1; border-left:4px solid #f59e0b; padding:1rem 1.25rem; margin:1.5rem 0; border-radius:0 8px 8px 0; font-size:0.9rem; color:#78350f; line-height:1.6;">
  <strong>Educational content only.</strong> This page explains how a financial concept works. It is not investment, tax, legal or insurance advice, and it is not a recommendation to buy or sell anything. I am a student, not a SEBI-registered adviser or a Chartered Accountant. Tax rules, interest rates and limits change, so check the official source linked below before you act, and speak to a qualified professional about your own situation. Mutual fund investments are subject to market risks, and past performance does not guarantee future returns.
</div>'''

# 50000 salary H1 cleanup: change sub-h1s to h2
def fix_50000_salary_h1s():
    fpath = '50000-salary-how-much-save-invest-spend.html'
    if not os.path.exists(fpath): return
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Keep only the first H1, convert rest to H2
    parts = re.split(r'(</?h1[^>]*>)', content, flags=re.I)
    h1_count = 0
    new_parts = []
    for p in parts:
        lower_p = p.lower()
        if lower_p.startswith('<h1'):
            h1_count += 1
            if h1_count > 1:
                new_parts.append('<h2' + p[3:])
            else:
                new_parts.append(p)
        elif lower_p.startswith('</h1'):
            if h1_count > 1:
                new_parts.append('</h2>')
            else:
                new_parts.append(p)
        else:
            new_parts.append(p)
    new_content = ''.join(new_parts)
    with open(fpath, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("Fixed multiple H1s in 50000-salary-how-much-save-invest-spend.html")

fix_50000_salary_h1s()
