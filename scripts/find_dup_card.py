from bs4 import BeautifulSoup
from collections import Counter

with open('blog.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

cards = soup.find(id='articlesGrid').find_all('article', class_='article-card-item')
print(f"Total article cards: {len(cards)}")
hrefs = []
for c in cards:
    a = c.find('a', href=True)
    if a:
        hrefs.append(a['href'].strip())

counts = Counter(hrefs)
for h, count in counts.items():
    if count > 1:
        print(f"Duplicate card in blog.html: {h} (appears {count} times)")
