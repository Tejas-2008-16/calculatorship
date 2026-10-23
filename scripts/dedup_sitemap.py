with open('sitemap.xml', 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_lines = []
skip_count = 0
for idx, line in enumerate(lines):
    # Check if this line begins the duplicate root URL at line 261-266
    if '<loc>https://www.calculatorship.in/</loc>' in line and idx > 15:
        # find the preceding <url>
        pass
    new_lines.append(line)

# Let's cleanly deduplicate by parsing XML
import xml.etree.ElementTree as ET

tree = ET.parse('sitemap.xml')
root = tree.getroot()
ns = {'ns': 'http://www.sitemaps.org/schemas/sitemap/0.9'}

seen_locs = set()
to_remove = []

for url in root.findall('ns:url', ns):
    loc = url.find('ns:loc', ns)
    if loc is not None and loc.text:
        text = loc.text.strip()
        if text in seen_locs:
            to_remove.append(url)
        else:
            seen_locs.add(text)

print(f"Removing {len(to_remove)} duplicate XML url elements.")
for u in to_remove:
    root.remove(u)

# Register namespace before write to prevent ns0 prefixes
ET.register_namespace('', 'http://www.sitemaps.org/schemas/sitemap/0.9')
tree.write('sitemap.xml', encoding='utf-8', xml_declaration=True)
print("sitemap.xml deduplicated successfully.")
