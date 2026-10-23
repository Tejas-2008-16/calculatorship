import glob
from bs4 import BeautifulSoup

html_files = sorted(glob.glob('*.html'))
issues = []
for f in html_files:
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        content = fp.read()
    soup = BeautifulSoup(content, 'html.parser')
    
    # Check title
    title_tag = soup.find('title')
    title = title_tag.get_text(strip=True) if title_tag else ''
    
    # Check meta desc
    mdesc_tag = soup.find('meta', attrs={'name': 'description'})
    mdesc = mdesc_tag['content'].strip() if mdesc_tag and mdesc_tag.has_attr('content') else ''
    
    # Check canonical
    canon_tag = soup.find('link', attrs={'rel': 'canonical'})
    canon = canon_tag['href'].strip() if canon_tag and canon_tag.has_attr('href') else ''
    
    # Check H1s
    h1s = soup.find_all('h1')
    
    # Check viewport
    vp = soup.find('meta', attrs={'name': 'viewport'})
    
    # Check meta robots
    robots = soup.find('meta', attrs={'name': 'robots'})
    robots_content = robots['content'].strip() if robots and robots.has_attr('content') else ''
    
    if not title:
        issues.append((f, 'Missing title'))
        
    if not mdesc:
        issues.append((f, 'Missing meta description'))
        
    if not canon and f != '404.html':
        issues.append((f, 'Missing canonical'))
    elif canon and not canon.startswith('https://www.calculatorship.in/'):
        issues.append((f, f'Non-standard canonical: {canon}'))
        
    if len(h1s) != 1 and f != '404.html':
        issues.append((f, f'H1 count: {len(h1s)}'))
        
    if not vp:
        issues.append((f, 'Missing viewport'))
        
    if 'noindex' in robots_content.lower() and f != '404.html':
        issues.append((f, f'Noindex found: {robots_content}'))

print(f"Total files evaluated: {len(html_files)}")
print(f"Total structural issues found (excluding length): {len(issues)}")
for f, iss in issues:
    print(f"  {f}: {iss}")
