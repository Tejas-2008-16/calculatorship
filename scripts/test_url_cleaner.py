import glob, re, os
from bs4 import BeautifulSoup

def clean_slug_url(url):
    if not url:
        return url
    # index.html -> /
    url = re.sub(r'https?://(?:www\.)?calculatorship\.in/index\.html', 'https://www.calculatorship.in/', url)
    url = re.sub(r'^/index\.html', '/', url)
    url = re.sub(r'^index\.html', '/', url)
    
    # replace domain/foo.html -> domain/foo
    url = re.sub(r'(https?://(?:www\.)?calculatorship\.in/[a-zA-Z0-9_-]+)\.html', r'\1', url)
    # replace /foo.html -> /foo
    url = re.sub(r'^/([a-zA-Z0-9_-]+)\.html', r'/\1', url)
    # replace foo.html -> /foo
    url = re.sub(r'^([a-zA-Z0-9_-]+)\.html', r'/\1', url)
    return url

print("Testing clean_slug_url:")
tests = [
    ("https://www.calculatorship.in/8th-pay-commission.html", "https://www.calculatorship.in/8th-pay-commission"),
    ("https://www.calculatorship.in/index.html", "https://www.calculatorship.in/"),
    ("/about.html", "/about"),
    ("/blog.html#tax", "/blog.html#tax"), # let's check with hash
    ("index.html", "/"),
    ("epf-calculator.html", "/epf-calculator")
]
for t, expected in tests:
    res = clean_slug_url(t)
    print(f"  {t} -> {res}")
