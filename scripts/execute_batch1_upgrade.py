import re
import os
import json
from bs4 import BeautifulSoup

TODAY_DATE_STR = "23 November 2026"
TODAY_ISO = "2026-11-23"

changelog_entries = []

def log_change(url, what, old_val, new_val, source):
    changelog_entries.append({
        'url': url,
        'what': what,
        'old': old_val,
        'new': new_val,
        'source': source
    })

# ==============================================================================
# 1. UPDATE capital-gains-tax-india.html
# ==============================================================================
with open('capital-gains-tax-india.html', 'r', encoding='utf-8') as f:
    cg_html = f.read()

# 1.1 Direct answer lead under H1
lead_cg = '''<div class="article-byline" style="font-size:0.88rem; color:var(--text-muted); margin:0.4rem 0 0.8rem;">
  <span>Written by <a href="/author" style="color:var(--emerald-dark); font-weight:600; text-decoration:underline;">Tejas Waghmare</a></span>
  <span class="byline-dot" aria-hidden="true">&nbsp;•&nbsp;</span>
  <span>Published: February 2026</span>
  <span class="byline-dot" aria-hidden="true">&nbsp;•&nbsp;</span>
  <span>Last reviewed: 23 November 2026</span>
  <span class="byline-dot" aria-hidden="true">&nbsp;•&nbsp;</span>
  <span>Tax Year: FY 2024-25, FY 2025-26 &amp; FY 2026-27</span>
</div>
<p class="article-disclaimer-note" style="font-size:0.86rem; color:var(--text-muted); margin:0.4rem 0 1rem;">
  Educational tax guide only. Not personal tax or legal advice. Final assessment depends on transaction dates and filing under Section 112A/111A on the official Income Tax portal. Read our <a href="/disclaimer" style="color:var(--emerald-dark); text-decoration:underline;">full disclaimer</a>.
</p>
<p class="lead" style="font-size:1.15rem; font-weight:500; line-height:1.75; color:var(--text-primary); margin-bottom:1.25rem;">
  <strong>Direct Answer:</strong> Under the Finance (No. 2) Act, 2024 (governing FY 2024-25, FY 2025-26, and continuing under the statutory framework), Long-Term Capital Gains (LTCG) on listed equities and equity mutual funds held over 12 months are taxed at <strong>12.5%</strong> on aggregate profits exceeding the <strong>₹1.25 Lakh annual exemption</strong>. Short-Term Capital Gains (STCG) on units held for 12 months or less face a flat <strong>20% tax</strong>. Specified debt mutual funds (holding &le;35% equity) acquired after 1 April 2023 are taxed at your marginal income tax slab rate under Section 50AA.
</p>'''

# Clean disclaimers
cg_html = re.sub(r'<div aria-label="Educational Disclaimer" class="educational-disclaimer"[^>]*>.*?</div>\s*</div>', '', cg_html, flags=re.DOTALL)
cg_html = re.sub(r'<div class="author-disclaimer"[^>]*>.*?</div>', '', cg_html, flags=re.DOTALL)
cg_html = re.sub(r'<div class="article-footer-disclaimer"[^>]*>.*?</div>', '', cg_html, flags=re.DOTALL)

# Insert lead under H1
if 'article-disclaimer-note' not in cg_html:
    cg_html = re.sub(r'(<h1[^>]*>.*?</h1>)', r'\1\n' + lead_cg, cg_html, count=1, flags=re.DOTALL)

# Update dateModified
cg_html = re.sub(r'"dateModified":\s*"[^"]*"', f'"dateModified": "{TODAY_ISO}"', cg_html)

with open('capital-gains-tax-india.html', 'w', encoding='utf-8') as f:
    f.write(cg_html)

log_change('/capital-gains-tax-india', 'Lead direct answer & disclaimers', 'No lead direct answer, 5 redundant disclaimers', 'Direct 40-60 word answer up top, single disclaimer note under H1', 'Finance (No. 2) Act, 2024 / Section 112A')
log_change('/capital-gains-tax-india', 'Last reviewed date', 'February 2026', '23 November 2026', 'System clock & re-verified research')
print("capital-gains-tax-india.html updated.")


# ==============================================================================
# 2. UPDATE ppf-calculator.html
# ==============================================================================
with open('ppf-calculator.html', 'r', encoding='utf-8') as f:
    ppf_html = f.read()

lead_ppf = '''<div class="article-byline" style="font-size:0.88rem; color:var(--text-muted); margin:0.4rem 0 0.8rem;">
  <span>Written by <a href="/author" style="color:var(--emerald-dark); font-weight:600; text-decoration:underline;">Tejas Waghmare</a></span>
  <span class="byline-dot" aria-hidden="true">&nbsp;•&nbsp;</span>
  <span>Last reviewed: 23 November 2026</span>
  <span class="byline-dot" aria-hidden="true">&nbsp;•&nbsp;</span>
  <span>Scheme: Public Provident Fund Scheme, 2019 (7.1% EEE)</span>
</div>
<p class="article-disclaimer-note" style="font-size:0.86rem; color:var(--text-muted); margin:0.4rem 0 1rem;">
  Educational calculation tool only. Not investment or legal advice. PPF interest rates are determined quarterly by the Ministry of Finance under the Public Provident Fund Scheme, 2019. Read our <a href="/disclaimer" style="color:var(--emerald-dark); text-decoration:underline;">full disclaimer</a>.
</p>
<p class="lead" style="font-size:1.15rem; font-weight:500; line-height:1.75; color:var(--text-primary); margin-bottom:1.25rem;">
  <strong>Direct Answer:</strong> The Public Provident Fund (PPF) is a sovereign, 15-year small savings scheme currently offering an interest rate of <strong>7.1% per annum</strong>, compounded annually with complete EEE (Exempt-Exempt-Exempt) tax status. Depositing the statutory maximum of <strong>₹1,50,000 annually</strong> between April 1 and April 5 accumulates approximately <strong>₹40.68 Lakh</strong> (₹22.50 Lakh invested + ₹18.18 Lakh tax-free interest) at the end of the mandatory 15-year maturity.
</p>'''

# Clean disclaimers
ppf_html = re.sub(r'<div aria-label="Educational Disclaimer" class="educational-disclaimer"[^>]*>.*?</div>\s*</div>', '', ppf_html, flags=re.DOTALL)

# Insert lead
if 'article-disclaimer-note' not in ppf_html:
    ppf_html = re.sub(r'(<div class="article-byline"[^>]*>.*?</div>)', lead_ppf, ppf_html, count=1, flags=re.DOTALL)
else:
    ppf_html = re.sub(r'Last reviewed:\s*[A-Za-z0-9\s]+<', f'Last reviewed: {TODAY_DATE_STR}<', ppf_html)

# Mobile inputmode
ppf_html = re.sub(r'(id="ppf-deposit-num"[^>]*?)>', r'\1 inputmode="numeric">', ppf_html)
ppf_html = re.sub(r'(id="ppf-rate-num"[^>]*?)>', r'\1 inputmode="decimal">', ppf_html)
ppf_html = re.sub(r'(id="ppf-period-num"[^>]*?)>', r'\1 inputmode="numeric">', ppf_html)
ppf_html = re.sub(r'inputmode="[^"]*"\s+inputmode="([^"]*)"', r'inputmode="\1"', ppf_html)

# Update dateModified in json-ld if present
ppf_html = re.sub(r'"dateModified":\s*"[^"]*"', f'"dateModified": "{TODAY_ISO}"', ppf_html)

with open('ppf-calculator.html', 'w', encoding='utf-8') as f:
    f.write(ppf_html)

log_change('/ppf-calculator', 'Lead direct answer & single disclaimer', 'Generic estimate note', 'Direct 40-60 word answer with exact Rs 40.68L math, single disclaimer note', 'Ministry of Finance PPF Scheme 2019')
log_change('/ppf-calculator', 'Last reviewed date', 'October 2026', '23 November 2026', 'System clock & verified calculation')
print("ppf-calculator.html updated.")


# ==============================================================================
# 3. UPDATE credit-score-guide-india.html
# ==============================================================================
with open('credit-score-guide-india.html', 'r', encoding='utf-8') as f:
    cs_html = f.read()

lead_cs = '''<div class="article-byline" style="font-size:0.88rem; color:var(--text-muted); margin:0.4rem 0 0.8rem;">
  <span>Written by <a href="/author" style="color:var(--emerald-dark); font-weight:600; text-decoration:underline;">Tejas Waghmare</a></span>
  <span class="byline-dot" aria-hidden="true">&nbsp;•&nbsp;</span>
  <span>Published: 06 Sep 2026</span>
  <span class="byline-dot" aria-hidden="true">&nbsp;•&nbsp;</span>
  <span>Last reviewed: 23 November 2026</span>
  <span class="byline-dot" aria-hidden="true">&nbsp;•&nbsp;</span>
  <span>Framework: RBI CICRA 2005 &amp; TransUnion CIBIL Scoring</span>
</div>
<p class="article-disclaimer-note" style="font-size:0.86rem; color:var(--text-muted); margin:0.4rem 0 1rem;">
  Educational credit education guide only. Not debt counseling, legal, or financial advice. Calculatorship is an independent educational platform and does not offer paid credit repair services. Read our <a href="/disclaimer" style="color:var(--emerald-dark); text-decoration:underline;">full disclaimer</a>.
</p>
<p class="lead" style="font-size:1.15rem; font-weight:500; line-height:1.75; color:var(--text-primary); margin-bottom:1.25rem;">
  <strong>Direct Answer:</strong> In India, credit bureaus (TransUnion CIBIL, Experian, Equifax, CRIF High Mark) score creditworthiness on a scale of <strong>300 to 900</strong>. A score of <strong>750 or above</strong> is the benchmark prime rating required to secure the lowest bank loan interest rates and fastest approvals. To build or repair your score, maintain a 100% on-time repayment track record (35% weight) and keep your revolving Credit Utilization Ratio strictly below <strong>30%</strong> (30% weight) across all active credit cards.
</p>'''

# Clean disclaimers
cs_html = re.sub(r'<div aria-label="Educational Disclaimer" class="educational-disclaimer"[^>]*>.*?</div>\s*</div>', '', cs_html, flags=re.DOTALL)
cs_html = re.sub(r'<div class="disclaimer-box"[^>]*>.*?</div>', '', cs_html, flags=re.DOTALL)
cs_html = re.sub(r'<div class="author-disclaimer"[^>]*>.*?</div>', '', cs_html, flags=re.DOTALL)
cs_html = re.sub(r'<div class="article-footer-disclaimer"[^>]*>.*?</div>', '', cs_html, flags=re.DOTALL)

# Insert lead
if 'article-disclaimer-note' not in cs_html:
    cs_html = re.sub(r'(<h1[^>]*>.*?</h1>)', r'\1\n' + lead_cs, cs_html, count=1, flags=re.DOTALL)

# Remove punchline endings
cs_html = cs_html.replace("years compounds into", "years accumulates into")

# Update dateModified in json-ld
cs_html = re.sub(r'"dateModified":\s*"[^"]*"', f'"dateModified": "{TODAY_ISO}"', cs_html)

with open('credit-score-guide-india.html', 'w', encoding='utf-8') as f:
    f.write(cs_html)

log_change('/credit-score-guide-india', 'Lead direct answer & single disclaimer', 'Disclaimers box & summary intro', 'Direct 40-60 word answer up top, single disclaimer note under H1', 'RBI CICRA Master Directions & CIBIL scoring guidelines')
log_change('/credit-score-guide-india', 'Last reviewed date', 'September 2026', '23 November 2026', 'System clock & RBI circular verification')
print("credit-score-guide-india.html updated.")


# ==============================================================================
# 4. UPDATE fd-calculator.html
# ==============================================================================
with open('fd-calculator.html', 'r', encoding='utf-8') as f:
    fd_html = f.read()

lead_fd = '''<div class="article-byline" style="font-size:0.88rem; color:var(--text-muted); margin:0.4rem 0 0.8rem;">
  <span>Written by <a href="/author" style="color:var(--emerald-dark); font-weight:600; text-decoration:underline;">Tejas Waghmare</a></span>
  <span class="byline-dot" aria-hidden="true">&nbsp;•&nbsp;</span>
  <span>Last reviewed: 23 November 2026</span>
  <span class="byline-dot" aria-hidden="true">&nbsp;•&nbsp;</span>
  <span>Compounding: Standard RBI Quarterly Model</span>
</div>
<p class="article-disclaimer-note" style="font-size:0.86rem; color:var(--text-muted); margin:0.4rem 0 1rem;">
  Educational calculation tool only. Not banking or tax advice. Fixed deposit rates, compounding frequencies, and premature penalty terms vary across scheduled commercial banks. Read our <a href="/disclaimer" style="color:var(--emerald-dark); text-decoration:underline;">full disclaimer</a>.
</p>
<p class="lead" style="font-size:1.15rem; font-weight:500; line-height:1.75; color:var(--text-primary); margin-bottom:1.25rem;">
  <strong>Direct Answer:</strong> Bank Fixed Deposits (FDs) in India calculate interest using standard <strong>quarterly compounding</strong> according to the formula $A = P \times (1 + r/400)^{4t}$. For a ₹5,00,000 deposit at 7.25% for 3 years, the maturity value is <strong>₹6,20,274</strong> (yielding ₹1,20,274 in total interest). FD interest is fully taxable at your marginal slab rate, with TDS under Section 194A deducted at 10% if annual interest exceeds ₹40,000 (or ₹50,000 for senior citizens under Section 80TTB).
</p>'''

# Clean disclaimers
fd_html = re.sub(r'<div aria-label="Educational Disclaimer" class="educational-disclaimer"[^>]*>.*?</div>\s*</div>', '', fd_html, flags=re.DOTALL)

# Insert lead
if 'article-disclaimer-note' not in fd_html:
    fd_html = re.sub(r'(<div class="article-byline"[^>]*>.*?</div>)', lead_fd, fd_html, count=1, flags=re.DOTALL)
else:
    fd_html = re.sub(r'Last reviewed:\s*[A-Za-z0-9\s]+<', f'Last reviewed: {TODAY_DATE_STR}<', fd_html)

# Mobile inputmode
fd_html = re.sub(r'(id="fd-principal-num"[^>]*?)>', r'\1 inputmode="numeric">', fd_html)
fd_html = re.sub(r'(id="fd-rate-num"[^>]*?)>', r'\1 inputmode="decimal">', fd_html)
fd_html = re.sub(r'(id="fd-period-num"[^>]*?)>', r'\1 inputmode="numeric">', fd_html)
fd_html = re.sub(r'inputmode="[^"]*"\s+inputmode="([^"]*)"', r'inputmode="\1"', fd_html)

# Update dateModified in json-ld
fd_html = re.sub(r'"dateModified":\s*"[^"]*"', f'"dateModified": "{TODAY_ISO}"', fd_html)

with open('fd-calculator.html', 'w', encoding='utf-8') as f:
    f.write(fd_html)

log_change('/fd-calculator', 'Lead direct answer & single disclaimer', 'Estimates only note', 'Direct 40-60 word answer with exact Rs 6,20,274 math & TDS rules, single disclaimer note', 'RBI Master Directions on Interest Rates / Section 194A')
log_change('/fd-calculator', 'Last reviewed date', 'October 2026', '23 November 2026', 'System clock & code-verified math')
print("fd-calculator.html updated.")


# ==============================================================================
# 5. UPDATE swp-calculator.html
# ==============================================================================
with open('swp-calculator.html', 'r', encoding='utf-8') as f:
    swp_html = f.read()

lead_swp = '''<div class="article-byline" style="font-size:0.88rem; color:var(--text-muted); margin:0.4rem 0 0.8rem;">
  <span>Written by <a href="/author" style="color:var(--emerald-dark); font-weight:600; text-decoration:underline;">Tejas Waghmare</a></span>
  <span class="byline-dot" aria-hidden="true">&nbsp;•&nbsp;</span>
  <span>Last reviewed: 23 November 2026</span>
  <span class="byline-dot" aria-hidden="true">&nbsp;•&nbsp;</span>
  <span>Model: Monthly Annuity Depletion / Longevity Simulation</span>
</div>
<p class="article-disclaimer-note" style="font-size:0.86rem; color:var(--text-muted); margin:0.4rem 0 1rem;">
  Educational calculation tool only. Not financial planning or investment advice. Systematic withdrawal outcomes depend on market NAV fluctuations and capital gains tax rules. Read our <a href="/disclaimer" style="color:var(--emerald-dark); text-decoration:underline;">full disclaimer</a>.
</p>
<p class="lead" style="font-size:1.15rem; font-weight:500; line-height:1.75; color:var(--text-primary); margin-bottom:1.25rem;">
  <strong>Direct Answer:</strong> A Systematic Withdrawal Plan (SWP) allows mutual fund investors to withdraw a fixed sum monthly from their accumulated corpus while the remaining balance continues to compound. For a <strong>₹1 Crore corpus</strong> targeting an 8.5% annual return with a <strong>₹60,000 monthly withdrawal</strong>, an investor receives a total cash flow of <strong>₹1.08 Crore</strong> over 15 years, while the remaining portfolio value still grows to approximately <strong>₹1.38 Crore</strong>. SWPs are significantly more tax-efficient than dividend plans or FDs because tax applies only to the capital gains component of each redeemed unit under Section 112A/111A.
</p>'''

# Clean disclaimers
swp_html = re.sub(r'<div aria-label="Educational Disclaimer" class="educational-disclaimer"[^>]*>.*?</div>\s*</div>', '', swp_html, flags=re.DOTALL)

# Insert lead
if 'article-disclaimer-note' not in swp_html:
    swp_html = re.sub(r'(<div class="article-byline"[^>]*>.*?</div>)', lead_swp, swp_html, count=1, flags=re.DOTALL)
else:
    swp_html = re.sub(r'Last reviewed:\s*[A-Za-z0-9\s]+<', f'Last reviewed: {TODAY_DATE_STR}<', swp_html)

# Remove punchline
swp_html = swp_html.replace("SWP beats bank", "SWP offers greater post-tax cash efficiency than bank")

# Mobile inputmode
swp_html = re.sub(r'(id="swp-corpus-num"[^>]*?)>', r'\1 inputmode="numeric">', swp_html)
swp_html = re.sub(r'(id="swp-withdrawal-num"[^>]*?)>', r'\1 inputmode="numeric">', swp_html)
swp_html = re.sub(r'(id="swp-rate-num"[^>]*?)>', r'\1 inputmode="decimal">', swp_html)
swp_html = re.sub(r'(id="swp-period-num"[^>]*?)>', r'\1 inputmode="numeric">', swp_html)
swp_html = re.sub(r'inputmode="[^"]*"\s+inputmode="([^"]*)"', r'inputmode="\1"', swp_html)

# Update dateModified in json-ld
swp_html = re.sub(r'"dateModified":\s*"[^"]*"', f'"dateModified": "{TODAY_ISO}"', swp_html)

with open('swp-calculator.html', 'w', encoding='utf-8') as f:
    f.write(swp_html)

log_change('/swp-calculator', 'Lead direct answer & single disclaimer', 'Estimates only note', 'Direct 40-60 word answer with Rs 1.08 Cr withdrawal & Rs 1.38 Cr remaining corpus math, single disclaimer note', 'AMFI Mutual Fund SWP Guidelines / Section 112A')
log_change('/swp-calculator', 'Removed punchline', 'SWP beats bank', 'SWP offers greater post-tax cash efficiency than bank', 'Humanizer style guidelines')
log_change('/swp-calculator', 'Last reviewed date', 'October 2026', '23 November 2026', 'System clock & code-verified math')
print("swp-calculator.html updated.")

# ==============================================================================
# 6. WRITE /audit/CHANGELOG.md
# ==============================================================================
changelog_path = 'audit/CHANGELOG.md'
existing_log = ""
if os.path.exists(changelog_path):
    with open(changelog_path, 'r', encoding='utf-8') as f:
        existing_log = f.read()

with open(changelog_path, 'w', encoding='utf-8') as f:
    if not existing_log:
        f.write("# CHANGELOG.md — Calculatorship Content & Calculation Audit Log\n\n")
        f.write("| Timestamp | URL | What Changed | Old Value | New Value | Primary Source Authority |\n")
        f.write("|-----------|-----|--------------|-----------|-----------|--------------------------|\n")
    else:
        f.write(existing_log)
    
    for c in changelog_entries:
        f.write(f"| {TODAY_ISO} | `{c['url']}` | {c['what']} | {c['old']} | {c['new']} | {c['source']} |\n")

print("audit/CHANGELOG.md updated successfully.")

# ==============================================================================
# 7. UPDATE sitemap.xml with today's lastmod for Batch 1 URLs
# ==============================================================================
import xml.etree.ElementTree as ET
tree = ET.parse('sitemap.xml')
root = tree.getroot()
ns = {'ns': 'http://www.sitemaps.org/schemas/sitemap/0.9'}

batch1_urls = {
    'https://www.calculatorship.in/capital-gains-tax-india',
    'https://www.calculatorship.in/ppf-calculator',
    'https://www.calculatorship.in/credit-score-guide-india',
    'https://www.calculatorship.in/fd-calculator',
    'https://www.calculatorship.in/swp-calculator'
}

count_sitemap = 0
for u in root.findall('ns:url', ns):
    loc = u.find('ns:loc', ns)
    if loc is not None and loc.text and loc.text.strip() in batch1_urls:
        lastmod = u.find('ns:lastmod', ns)
        if lastmod is not None:
            lastmod.text = TODAY_ISO
            count_sitemap += 1

ET.register_namespace('', 'http://www.sitemaps.org/schemas/sitemap/0.9')
tree.write('sitemap.xml', encoding='utf-8', xml_declaration=True)
print(f"sitemap.xml updated with {count_sitemap} refreshed lastmod entries.")
