import os
import glob
import re
from bs4 import BeautifulSoup

def generate_default_rows(monthly=10000, rate=12, years=10):
    i = rate / 1200
    rows = ""
    curBal = 0
    annualDep = monthly * 12
    for y in range(1, years + 1):
        openBal = curBal
        for m in range(12):
            curBal = (curBal + monthly) * (1 + i)
        yrGain = curBal - openBal - annualDep
        rows += f'''  <tr>
    <td>Year {y}</td>
    <td>₹{round(openBal):,}</td>
    <td>₹{round(annualDep):,}</td>
    <td style="color:#059669; font-weight:600;">+₹{round(yrGain):,}</td>
    <td style="font-weight:700; color:var(--text-primary);">₹{round(curBal):,}</td>
  </tr>\n'''
    return rows

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

default_table_rows = generate_default_rows(10000, 12, 10)
# Replace empty tbody or comment inside schedule-tbody
content = re.sub(
    r'<tbody\s+id=["\']schedule-tbody["\'][^>]*>.*?</tbody>',
    f'<tbody id="schedule-tbody">\n{default_table_rows}</tbody>',
    content,
    flags=re.DOTALL
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Pre-rendered initial HTML table rows into index.html successfully.")
