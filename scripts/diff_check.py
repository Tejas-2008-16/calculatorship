import csv
from bs4 import BeautifulSoup

with open('blog.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

cards = soup.find(id='articlesGrid').find_all('article', class_='article-card-item')
card_hrefs = {c.find('a', href=True)['href'].strip() for c in cards}

with open('reports/inventory.csv', 'r', encoding='utf-8') as f:
    rows = list(csv.DictReader(f))

inv_files = {r['file'] for r in rows}
diff = card_hrefs - inv_files
print("Cards in blog not in inventory:", diff)
