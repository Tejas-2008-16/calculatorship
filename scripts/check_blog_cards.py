import csv

with open('reports/inventory.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    rows = list(reader)

in_blog = [r for r in rows if r['linked_from_blog'] == 'Y']
print(f"Total rows in inventory with linked_from_blog == Y: {len(in_blog)}")
for r in in_blog:
    if r['type'] != 'guide/article':
        print(f"Non-guide in blog: {r['file']} (type: {r['type']})")
