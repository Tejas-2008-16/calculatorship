import sys, glob, re
from bs4 import BeautifulSoup

sys.stdout.reconfigure(encoding='utf-8')

targets = {
    'form-26as-vs-ais-vs-tis': ['form-26as-vs-ais-vs-tis.html', '/form-26as-vs-ais-vs-tis.html', '/form-26as-vs-ais-vs-tis'],
    'mutual-fund-taxation-india': ['mutual-fund-taxation-india.html', '/mutual-fund-taxation-india.html', '/mutual-fund-taxation-india'],
    'how-to-file-itr-1-sahaj-online': ['how-to-file-itr-1-sahaj-online.html', '/how-to-file-itr-1-sahaj-online.html'],
    'home-loan-emi-explained-india': ['home-loan-emi-explained-india', 'home-loan-emi-explained-india.html']
}

for label, patterns in targets.items():
    print(f"\nTarget: {label}")
    for fn in glob.glob('*.html'):
        with open(fn, 'r', encoding='utf-8', errors='ignore') as f:
            soup = BeautifulSoup(f.read(), 'html.parser')
        for a in soup.find_all('a', href=True):
            href = a['href']
            for p in patterns:
                if href == p or href.endswith(p):
                    print(f"  In {fn}: linked <a href='{href}'>{a.text.strip()[:30]}</a>")
