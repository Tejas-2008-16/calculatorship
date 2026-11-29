import sys
from bs4 import BeautifulSoup

sys.stdout.reconfigure(encoding='utf-8')

sample_files = [
    '8th-pay-commission-salary-calculator-fitment-factor.html',
    'advance-tax-india-guide.html',
    'arbitrage-funds-india-complete-guide.html',
    'fire-movement-india.html',
    'what-is-nps-national-pension-system-guide.html'
]

for fn in sample_files:
    with open(fn, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    
    css = [link['href'] for link in soup.find_all('link', rel='stylesheet')]
    h1 = soup.find('h1')
    h1_text = h1.text.strip() if h1 else 'None'
    
    article = soup.find('article') or soup.find('main') or soup
    paras = [p.text.strip() for p in article.find_all('p') if len(p.text.strip()) > 40]
    
    faqs = soup.find_all(['details', 'div'], class_=lambda c: c and 'faq' in str(c).lower())
    schemas = [s.get('type') for s in soup.find_all('script') if s.get('type') == 'application/ld+json']
    
    print('========================================')
    print(f"FILE: {fn}")
    print(f"Stylesheets: {css}")
    print(f"H1: {h1_text}")
    print(f"Schemas count: {len(schemas)}")
    print(f"FAQ elements count: {len(faqs)}")
    print(f"Intro Para 1: {paras[0] if paras else 'None'}")
    print(f"Intro Para 2: {paras[1] if len(paras) > 1 else 'None'}")
