from bs4 import BeautifulSoup
import os

with open('blog.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

cards = soup.find(id='articlesGrid').find_all('article', class_='article-card-item')
print(f"Total article cards: {len(cards)}")
for i, c in enumerate(cards):
    a = c.find('a', href=True)
    if not a:
        print(f"Card {i} has NO link!")
    else:
        href = a['href'].strip()
        if not os.path.exists(href):
            print(f"Card {i} links to non-existent file or external: {href}")
