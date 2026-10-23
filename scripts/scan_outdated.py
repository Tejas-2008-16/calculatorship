import glob
from bs4 import BeautifulSoup
import re
import csv

html_files = sorted(glob.glob('*.html'))
outdated_candidates = []

patterns = [
    (r'FY\s*2024-25', 'Reference to FY 2024-25 figures'),
    (r'AY\s*2025-26', 'Reference to AY 2025-26 assessment year'),
    (r'7\.1%\s*interest\s*on\s*EPF', 'Old EPF interest rate (current notified rate is 8.25%)'),
    (r'Section\s*10\(13A\)', 'Legacy Income-tax Act 1961 HRA section (replaced by Section 11 / Schedule III under Act 2025)'),
    (r'Section\s*10\(10\)', 'Legacy Income-tax Act 1961 Gratuity section (replaced by Section 19 under Act 2025)'),
    (r'Form\s*12BB', 'Legacy investment declaration form (replaced by Form 124 under Act 2025 Rules)')
]

for f in html_files:
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        lines = fp.readlines()
    for idx, line in enumerate(lines):
        clean_line = BeautifulSoup(line, 'html.parser').get_text().strip()
        if not clean_line or len(clean_line) < 15:
            continue
        for pat, reason in patterns:
            if re.search(pat, line, re.I):
                outdated_candidates.append({
                    'file': f,
                    'line_num': idx + 1,
                    'reason': reason,
                    'exact_sentence': clean_line[:140].replace('"', "'")
                })

print(f"Total outdated facts flagged: {len(outdated_candidates)}")
with open('reports/outdated-facts.csv', 'w', newline='', encoding='utf-8') as cf:
    writer = csv.DictWriter(cf, fieldnames=['file', 'line_num', 'reason', 'exact_sentence'])
    writer.writeheader()
    for row in outdated_candidates:
        writer.writerow(row)
print("Successfully generated reports/outdated-facts.csv")
