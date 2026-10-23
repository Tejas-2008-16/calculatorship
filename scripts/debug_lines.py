with open('50000-salary-how-much-save-invest-spend.html', 'r', encoding='utf-8') as f:
    for i, line in enumerate(f, 1):
        if 'ca-pub' in line or 'adsense' in line:
            print(f"50000 L{i}: {line.strip()}")

with open('best-sip-amount-calculator-guide.html', 'r', encoding='utf-8') as f:
    for i, line in enumerate(f, 1):
        if 'googlesyndication' in line or 'adsbygoogle' in line:
            print(f"best-sip L{i}: {line.strip()}")

with open('cookies.html', 'r', encoding='utf-8') as f:
    for i, line in enumerate(f, 1):
        if 'ca-pub' in line or 'adsense' in line:
            print(f"cookies L{i}: {line.strip()}")

with open('mutual-fund-taxation-india-complete-guide.html', 'r', encoding='utf-8') as f:
    for i, line in enumerate(f, 1):
        if 'googlesyndication' in line or 'adsbygoogle' in line:
            print(f"mutual-fund-tax L{i}: {line.strip()}")

with open('nifty-50-index-fund-guide-india.html', 'r', encoding='utf-8') as f:
    for i, line in enumerate(f, 1):
        if 'googlesyndication' in line or 'adsbygoogle' in line:
            print(f"nifty L{i}: {line.strip()}")
