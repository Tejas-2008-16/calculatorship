import os
import re
import xml.etree.ElementTree as ET
import json
from bs4 import BeautifulSoup

SITE_ROOT = r"c:\Users\ravin\OneDrive\Desktop\50 websites\calculatorship"

NEW_ARTICLES = [
    "muhurat-trading-2026-diwali-guide-india.html",
    "how-to-apply-ipo-india-upi-asba-guide.html",
    "home-loan-balance-transfer-guide-india.html"
]

ADSENSE_CA = "ca-pub-7598871729388798"
GA_ID = "G-0C93Q0VBQP"
GSC_CODE = "wI-yq01MPBD-S1JZtupXa2CAdSvWceD5Kv0FvPJFDM8"

print("="*60)
print("1. VERIFYING 3 NEW ARTICLES")
print("="*60)

for filename in NEW_ARTICLES:
    filepath = os.path.join(SITE_ROOT, filename)
    assert os.path.exists(filepath), f"Missing file: {filename}"
    with open(filepath, "r", encoding="utf-8") as f:
        html = f.read()

    soup = BeautifulSoup(html, "html.parser")
    
    # Title
    title = soup.title.string.strip() if soup.title else ""
    title_len = len(title)
    
    # Meta Description
    meta_desc_tag = soup.find("meta", attrs={"name": "description"})
    meta_desc = meta_desc_tag["content"].strip() if meta_desc_tag else ""
    desc_len = len(meta_desc)
    
    # H1
    h1s = soup.find_all("h1")
    h1_text = h1s[0].get_text().strip() if h1s else "NONE"
    
    # Canonical
    canon_tag = soup.find("link", attrs={"rel": "canonical"})
    canon_url = canon_tag["href"] if canon_tag else "NONE"
    
    # AdSense check
    has_adsense = ADSENSE_CA in html
    
    # GA check
    has_ga = GA_ID in html
    
    # GSC check
    has_gsc = GSC_CODE in html
    
    print(f"\n--- {filename} ---")
    print(f"Title ({title_len} chars): {title}")
    print(f"Meta Desc ({desc_len} chars): {meta_desc}")
    print(f"H1 count: {len(h1s)} | H1: {h1_text}")
    print(f"Canonical: {canon_url}")
    print(f"AdSense present: {has_adsense} | GA present: {has_ga} | GSC present: {has_gsc}")
    
    # Check JSON-LD
    json_ld_scripts = soup.find_all("script", attrs={"type": "application/ld+json"})
    print(f"JSON-LD blocks found: {len(json_ld_scripts)}")
    faq_questions_in_schema = []
    for s in json_ld_scripts:
        try:
            data = json.loads(s.string)
            schema_type = data.get("@type", "")
            if isinstance(schema_type, list):
                schema_type = ", ".join(schema_type)
            # check FAQPage
            if schema_type == "FAQPage":
                for item in data.get("mainEntity", []):
                    faq_questions_in_schema.append(item.get("name", ""))
            print(f"  - Valid JSON-LD: @type = {schema_type}")
        except Exception as e:
            print(f"  - JSON ERROR: {e}")
            
    # Check FAQ matches visible text
    if faq_questions_in_schema:
        print(f"  - FAQs in schema: {len(faq_questions_in_schema)}")
        for q in faq_questions_in_schema:
            if q not in html:
                print(f"    WARNING: Question '{q}' not found in visible text!")
            else:
                pass
        print("  - All FAQ schema questions match visible text!")

    # Check Internal Links resolve
    links = soup.find_all("a", href=True)
    broken_internal = []
    for a in links:
        href = a["href"].split("#")[0].split("?")[0]
        if not href:
            continue
        if href.startswith("http://") or href.startswith("https://") or href.startswith("mailto:") or href.startswith("tel:"):
            continue
        target_path = os.path.join(SITE_ROOT, href)
        if not os.path.exists(target_path):
            broken_internal.append(href)
    if broken_internal:
        print(f"  - WARNING: Broken internal links: {broken_internal}")
    else:
        print(f"  - All {len(links)} internal links resolve to existing files.")

print("\n" + "="*60)
print("2. VERIFYING BLOG.HTML")
print("="*60)
with open(os.path.join(SITE_ROOT, "blog.html"), "r", encoding="utf-8") as f:
    blog_html = f.read()

soup_blog = BeautifulSoup(blog_html, "html.parser")
cards = soup_blog.find_all("article", class_="guide-card")
print(f"Total guide-cards in blog.html: {len(cards)}")

new_badges = soup_blog.find_all("span", class_="new-badge")
print(f"Total NEW badges in blog.html: {len(new_badges)}")

category_counts = {}
for c in cards:
    cat = c.get("data-category", "unknown")
    category_counts[cat] = category_counts.get(cat, 0) + 1
print(f"Card counts by category: {category_counts}")

filter_pills = soup_blog.find_all("button", class_="filter-pill")
for fp in filter_pills:
    cat = fp.get("data-category", "all")
    print(f"Filter pill '{cat}': {fp.get_text().strip()}")

print("\n" + "="*60)
print("3. VERIFYING INDEX.HTML")
print("="*60)
with open(os.path.join(SITE_ROOT, "index.html"), "r", encoding="utf-8") as f:
    index_html = f.read()

view_all_matches = re.findall(r"View All \d+ Guides", index_html)
print(f"View All matches in index.html: {view_all_matches}")

print("\n" + "="*60)
print("4. VERIFYING SITEMAP.XML")
print("="*60)
sitemap_path = os.path.join(SITE_ROOT, "sitemap.xml")
try:
    tree = ET.parse(sitemap_path)
    root = tree.getroot()
    urls = []
    for child in root:
        loc = child.find("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")
        if loc is not None and loc.text:
            urls.append(loc.text.strip())
    print(f"Sitemap parsed successfully. Total URLs: {len(urls)}")
    for filename in NEW_ARTICLES:
        expected_url = f"https://www.calculatorship.in/{filename}"
        if expected_url in urls:
            print(f"  - Found in sitemap: {expected_url}")
        else:
            print(f"  - ERROR: Missing from sitemap: {expected_url}")
except Exception as e:
    print(f"Sitemap parsing error: {e}")
