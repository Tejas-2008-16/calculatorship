import re
from bs4 import BeautifulSoup

TODAY_DATE_STR = "23 November 2026"
TODAY_ISO = "2026-11-23"

# ==============================================================================
# 1. UPDATE index.html
# ==============================================================================
with open('index.html', 'r', encoding='utf-8') as f:
    index_html = f.read()

# 1.1 Fix Priya calculation
priya_old = 'She puts in ₹45.00 Lakh total and lands near <strong>₹1.35 Crore</strong> (₹89.97 Lakh pure growth) right when college admissions open. Consistency rewards savers.'
priya_new = 'She puts in ₹45.00 Lakh total and reaches approximately <strong>₹1.39 Crore</strong> (₹1,38,92,032, representing ₹93.92 Lakh in wealth gain) when university admissions open.'
if priya_old in index_html:
    index_html = index_html.replace(priya_old, priya_new)
    print("Fixed Priya calculation in index.html.")
else:
    print("Warning: Priya old text not found in index.html, checking regex...")
    index_html = re.sub(
        r'She puts in ₹45\.00 Lakh total and lands near <strong>₹1\.35 Crore</strong>.*?Consistency rewards savers\.',
        priya_new,
        index_html,
        flags=re.DOTALL
    )

# 1.2 Remove formulaic punchlines in index.html
index_html = index_html.replace("Starting early beats larger cheques.", "")
index_html = index_html.replace("Consistency rewards savers.", "")
index_html = index_html.replace("Late starts cost dear.", "")
index_html = index_html.replace("Dates govern taxes.", "")

# 1.3 Add mobile inputmodes in index.html
index_html = re.sub(r'(id="monthly-investment-num"[^>]*?)>', r'\1 inputmode="numeric">', index_html)
index_html = re.sub(r'(id="expected-return-num"[^>]*?)>', r'\1 inputmode="decimal">', index_html)
index_html = re.sub(r'(id="time-period-num"[^>]*?)>', r'\1 inputmode="numeric">', index_html)
# If inputmode duplicated
index_html = re.sub(r'inputmode="[^"]*"\s+inputmode="([^"]*)"', r'inputmode="\1"', index_html)

# 1.4 Consolidate disclaimers on index.html
# Replace educational-disclaimer blocks
disc_note_index = '<p class="article-disclaimer-note" style="font-size:0.86rem; color:var(--text-muted); margin:0.4rem 0 1rem;">Educational calculation tool only. Not investment, tax, or legal advice. Read our <a href="/disclaimer" style="color:var(--emerald-dark); text-decoration:underline;">full disclaimer</a>.</p>'

# Remove the two big educational-disclaimer divs from index.html
index_html = re.sub(r'<div aria-label="Educational Disclaimer" class="educational-disclaimer"[^>]*>.*?</div>\s*</div>', '', index_html, flags=re.DOTALL)
# Insert single disclaimer note under byline / H1 if not present
if 'article-disclaimer-note' not in index_html:
    index_html = re.sub(r'(<div class="article-byline"[^>]*>.*?</div>)', r'\1\n' + disc_note_index, index_html, count=1, flags=re.DOTALL)

# 1.5 Update byline review date in index.html
index_html = re.sub(r'Last reviewed:\s*October 2026', f'Last reviewed: {TODAY_DATE_STR}', index_html)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(index_html)
print("index.html updated successfully.")


# ==============================================================================
# 2. UPDATE emi-calculator.html
# ==============================================================================
with open('emi-calculator.html', 'r', encoding='utf-8') as f:
    emi_html = f.read()

# 2.1 Update Case Study 1 & 2 verified math
emi_html = emi_html.replace(
    'Principal: ₹60 Lakh at 8.75% for 20 years (EMI: ₹53,034). He decides to pay an extra ₹6,000 every month.',
    'Principal: ₹60 Lakh at 8.75% for 20 years (EMI: ₹53,023). He decides to pay an extra ₹6,000 every month.'
)
emi_html = emi_html.replace(
    'Rahul slashes his loan tenure from 20 years down to <strong>15.2 years</strong>, saving over <strong>₹16.80 Lakh</strong> in interest payments.',
    'Rahul slashes his loan tenure from 20 years down to <strong>15.6 years</strong> (187 months), saving over <strong>₹17.43 Lakh</strong> (₹17,42,913) in interest payments.'
)
emi_html = emi_html.replace(
    'Opting for the 3-year tenure saves Priya <strong>₹1,00,696</strong> in interest',
    'Opting for the 3-year tenure saves Priya <strong>₹1,00,711</strong> in interest'
)

# 2.2 Add mobile inputmode on emi-calculator.html
emi_html = re.sub(r'(id="emi-principal-num"[^>]*?)>', r'\1 inputmode="numeric">', emi_html)
emi_html = re.sub(r'(id="emi-rate-num"[^>]*?)>', r'\1 inputmode="decimal">', emi_html)
emi_html = re.sub(r'(id="emi-tenure-num"[^>]*?)>', r'\1 inputmode="numeric">', emi_html)
emi_html = re.sub(r'(id="emi-prepay-num"[^>]*?)>', r'\1 inputmode="numeric">', emi_html)
emi_html = re.sub(r'inputmode="[^"]*"\s+inputmode="([^"]*)"', r'inputmode="\1"', emi_html)

# 2.3 Consolidate disclaimers on emi-calculator.html
disc_note_emi = '<p class="article-disclaimer-note" style="font-size:0.86rem; color:var(--text-muted); margin:0.4rem 0 1rem;">Educational calculation tool only. Not mortgage or debt counseling advice. Loan terms, interest rates, and foreclosure guidelines are governed by your lender and RBI circulars. Read our <a href="/disclaimer" style="color:var(--emerald-dark); text-decoration:underline;">full disclaimer</a>.</p>'

emi_html = re.sub(r'<div aria-label="Educational Disclaimer" class="educational-disclaimer"[^>]*>.*?</div>\s*</div>', '', emi_html, flags=re.DOTALL)
if 'article-disclaimer-note' not in emi_html:
    emi_html = re.sub(r'(<div class="article-byline"[^>]*>.*?</div>)', r'\1\n' + disc_note_emi, emi_html, count=1, flags=re.DOTALL)

# 2.4 Update review date on emi-calculator.html
emi_html = re.sub(r'Last reviewed:\s*October 2026', f'Last reviewed: {TODAY_DATE_STR}', emi_html)

# 2.5 Fix link to credit score guide
emi_html = emi_html.replace('href="/cibil-credit-score-improvement-guide"', 'href="/credit-score-guide-india"')

with open('emi-calculator.html', 'w', encoding='utf-8') as f:
    f.write(emi_html)
print("emi-calculator.html updated successfully.")


# ==============================================================================
# 3. UPDATE income-tax-calculator.html
# ==============================================================================
with open('income-tax-calculator.html', 'r', encoding='utf-8') as f:
    tax_html = f.read()

# 3.1 Mobile inputmodes
tax_html = re.sub(r'(id="annual-salary-num"[^>]*?)>', r'\1 inputmode="numeric">', tax_html)
tax_html = re.sub(r'(id="ded-80c-num"[^>]*?)>', r'\1 inputmode="numeric">', tax_html)
tax_html = re.sub(r'(id="ded-80d-num"[^>]*?)>', r'\1 inputmode="numeric">', tax_html)
tax_html = re.sub(r'(id="ded-other-num"[^>]*?)>', r'\1 inputmode="numeric">', tax_html)
tax_html = re.sub(r'inputmode="[^"]*"\s+inputmode="([^"]*)"', r'inputmode="\1"', tax_html)

# 3.2 Consolidate disclaimers
disc_note_tax = '<p class="article-disclaimer-note" style="font-size:0.86rem; color:var(--text-muted); margin:0.4rem 0 1rem;">Educational calculation tool only. Not tax or legal advice. Final assessment and return filing must be completed on the official Income Tax Department e-Filing portal according to applicable Finance Acts and CBDT circulars. Read our <a href="/disclaimer" style="color:var(--emerald-dark); text-decoration:underline;">full disclaimer</a>.</p>'

tax_html = re.sub(r'<div aria-label="Educational Disclaimer" class="educational-disclaimer"[^>]*>.*?</div>\s*</div>', '', tax_html, flags=re.DOTALL)
if 'article-disclaimer-note' not in tax_html:
    tax_html = re.sub(r'(<div class="article-byline"[^>]*>.*?</div>)', r'\1\n' + disc_note_tax, tax_html, count=1, flags=re.DOTALL)

# 3.3 Update review date
tax_html = re.sub(r'Last reviewed:\s*October 2026', f'Last reviewed: {TODAY_DATE_STR}', tax_html)

with open('income-tax-calculator.html', 'w', encoding='utf-8') as f:
    f.write(tax_html)
print("income-tax-calculator.html updated successfully.")


# ==============================================================================
# 4. UPDATE old-vs-new-tax-regime.html
# ==============================================================================
with open('old-vs-new-tax-regime.html', 'r', encoding='utf-8') as f:
    regime_html = f.read()

# 4.1 Consolidate disclaimers
disc_note_regime = '<p class="article-disclaimer-note" style="font-size:0.86rem; color:var(--text-muted); margin:0.4rem 0 1rem;">Educational tax comparison guide only. For individualized tax planning or ITR selection, consult a qualified Chartered Accountant. Read our <a href="/disclaimer" style="color:var(--emerald-dark); text-decoration:underline;">full disclaimer</a>.</p>'

regime_html = re.sub(r'<div aria-label="Educational Disclaimer" class="educational-disclaimer"[^>]*>.*?</div>\s*</div>', '', regime_html, flags=re.DOTALL)
regime_html = re.sub(r'<div class="author-disclaimer"[^>]*>.*?</div>', '', regime_html, flags=re.DOTALL)
regime_html = re.sub(r'<div class="article-footer-disclaimer"[^>]*>.*?</div>', '', regime_html, flags=re.DOTALL)

# Insert single disclaimer note under byline
if 'article-disclaimer-note' not in regime_html:
    regime_html = re.sub(r'(<div class="article-byline"[^>]*>.*?</div>)', r'\1\n' + disc_note_regime, regime_html, count=1, flags=re.DOTALL)

# 4.2 Update review date in byline & JSON-LD
regime_html = re.sub(r'Last reviewed:\s*[A-Za-z0-9\s]+<', f'Last reviewed: {TODAY_DATE_STR}<', regime_html)
if 'Last reviewed' not in regime_html:
    regime_html = regime_html.replace('Published: February 2026', f'Published: February 2026 • Last reviewed: {TODAY_DATE_STR}')

regime_html = re.sub(r'"dateModified":\s*"[^"]*"', f'"dateModified": "{TODAY_ISO}"', regime_html)

with open('old-vs-new-tax-regime.html', 'w', encoding='utf-8') as f:
    f.write(regime_html)
print("old-vs-new-tax-regime.html updated successfully.")


# ==============================================================================
# 5. UPDATE section-80ddb-medical-treatment-tax-deduction-guide.html
# ==============================================================================
with open('section-80ddb-medical-treatment-tax-deduction-guide.html', 'r', encoding='utf-8') as f:
    ddb_html = f.read()

# 5.1 Fix Rule 11DD neurological threshold: 50% -> 40%
ddb_html = ddb_html.replace(
    '<li><strong>Neurological Diseases (with certified disability level of 50% or more):</strong>',
    '<li><strong>Neurological Diseases (with certified disability level of 40% or more):</strong>'
)
ddb_html = ddb_html.replace(
    'neurological diseases with at least 50% certified disability',
    'neurological diseases with at least 40% certified disability under Rule 11DD(1)(i)'
)

# 5.2 Fix typos
ddb_html = ddb_html.replace(
    '7. detailed Mathematical Case Studies',
    '7. Detailed Mathematical Case Studies'
)
ddb_html = ddb_html.replace(
    'statutory statutory',
    'statutory'
)

# 5.3 Consolidate disclaimers
disc_note_ddb = '<p class="article-disclaimer-note" style="font-size:0.86rem; color:var(--text-muted); margin:0.4rem 0 1rem;">Educational guide only. Not medical or tax advice. Medical prescriptions and disability certificates must comply strictly with Rule 11DD of the Income Tax Rules, 1962. Read our <a href="/disclaimer" style="color:var(--emerald-dark); text-decoration:underline;">full disclaimer</a>.</p>'

ddb_html = re.sub(r'<div aria-label="Educational Disclaimer" class="educational-disclaimer"[^>]*>.*?</div>\s*</div>', '', ddb_html, flags=re.DOTALL)
ddb_html = re.sub(r'<div class="disclaimer-box"[^>]*>.*?</div>', '', ddb_html, flags=re.DOTALL)
ddb_html = re.sub(r'<div class="author-disclaimer"[^>]*>.*?</div>', '', ddb_html, flags=re.DOTALL)
ddb_html = re.sub(r'<div class="article-footer-disclaimer"[^>]*>.*?</div>', '', ddb_html, flags=re.DOTALL)

if 'article-disclaimer-note' not in ddb_html:
    ddb_html = re.sub(r'(<div class="article-byline"[^>]*>.*?</div>)', r'\1\n' + disc_note_ddb, ddb_html, count=1, flags=re.DOTALL)

# 5.4 Update review date & dateModified
if 'Last reviewed' not in ddb_html:
    ddb_html = ddb_html.replace('Published: 27 Sep 2026', f'Published: 27 Sep 2026 • Last reviewed: {TODAY_DATE_STR}')
else:
    ddb_html = re.sub(r'Last reviewed:\s*[A-Za-z0-9\s]+<', f'Last reviewed: {TODAY_DATE_STR}<', ddb_html)

ddb_html = re.sub(r'"dateModified":\s*"[^"]*"', f'"dateModified": "{TODAY_ISO}"', ddb_html)

with open('section-80ddb-medical-treatment-tax-deduction-guide.html', 'w', encoding='utf-8') as f:
    f.write(ddb_html)
print("section-80ddb-medical-treatment-tax-deduction-guide.html updated successfully.")
