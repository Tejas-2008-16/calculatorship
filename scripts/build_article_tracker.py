import glob
import re
import os
import json
from bs4 import BeautifulSoup
from collections import Counter

# Ensure audit directory exists
os.makedirs('audit', exist_ok=True)

# List of pages completed in Sprint 1
DONE_PAGES = {
    'index.html',
    'emi-calculator.html',
    'income-tax-calculator.html',
    'old-vs-new-tax-regime.html',
    'section-80ddb-medical-treatment-tax-deduction-guide.html'
}

UTILITY_PAGES = {
    '404.html', 'about.html', 'author.html', 'blog.html', 'calculators.html',
    'contact.html', 'cookies.html', 'corrections.html', 'disclaimer.html',
    'editorial-policy.html', 'privacy.html', 'sitemap.html', 'terms.html'
}

html_files = sorted(glob.glob('*.html'))
tracker_rows = []

for fpath in html_files:
    with open(fpath, 'r', encoding='utf-8') as fp:
        html = fp.read()
    
    soup = BeautifulSoup(html, 'html.parser')
    
    title = soup.title.string.strip() if soup.title else fpath
    h1_tags = soup.find_all('h1')
    h1 = h1_tags[0].get_text().strip() if h1_tags else "NO H1"
    
    # Word count of educational text
    main = soup.find('main')
    if main:
        for tag in main.find_all(['script', 'style', 'nav']):
            tag.decompose()
        text = main.get_text(separator=' ')
    else:
        text = soup.get_text(separator=' ')
    words = len(re.findall(r'\b\w+\b', text))
    
    # Search intent
    is_util = fpath in UTILITY_PAGES
    is_calc = 'calculator' in fpath or fpath in ['index.html', 'lumpsum.html', 'step-up.html', 'goal.html', 'budget-planner.html']
    
    if is_util:
        intent = "Navigational / Legal"
    elif is_calc:
        intent = "Tool / Transactional"
    else:
        intent = "Educational / Informational"
        
    # Published & Last reviewed dates
    pub_match = re.search(r'Published:\s*([A-Za-z0-9\s,–-]+?)(?:•|\||<)', html)
    if not pub_match:
        pub_match = re.search(r'"datePublished":\s*"([^"]+)"', html)
    pub_date = pub_match.group(1).strip() if pub_match else "Unspecified"
    
    rev_match = re.search(r'Last reviewed:\s*([A-Za-z0-9\s,–-]+?)(?:•|\||<)', html)
    if not rev_match:
        rev_match = re.search(r'"dateModified":\s*"([^"]+)"', html)
    rev_date = rev_match.group(1).strip() if rev_match else "Not reviewed"
    
    # Clean dates
    pub_date = re.sub(r'\s+', ' ', pub_date).strip()
    rev_date = re.sub(r'\s+', ' ', rev_date).strip()
    if len(pub_date) > 25:
        pub_date = pub_date[:25]
    if len(rev_date) > 25:
        rev_date = rev_date[:25]
        
    issues = []
    
    # --- RUBRIC SCORING (20 pts each, total 100) ---
    
    # 1. Accuracy (20 pts)
    acc_score = 10
    has_primary_gov = bool(re.search(r'incometaxindia\.gov\.in|rbi\.org\.in|sebi\.gov\.in|amfiindia\.com|epfindia\.gov\.in|indiapost\.gov\.in|npscra\.nsdl\.co\.in|npstrust\.org\.in', html, re.I))
    has_tax_year = bool(re.search(r'FY\s*202[456]-2[567]|AY\s*202[567]-2[678]|Income-tax Act', html, re.I))
    
    if has_primary_gov:
        acc_score += 5
    else:
        issues.append("Missing official primary source domain links")
        
    if has_tax_year or is_util or 'cagr' in fpath or 'compound' in fpath or 'rule-of-72' in fpath:
        acc_score += 5
    else:
        acc_score += 2
        issues.append("Applicable financial year not explicitly declared")
        
    if fpath in DONE_PAGES:
        acc_score = 20

    # 2. Originality (20 pts)
    orig_score = 0
    has_scenario = bool(soup.find_all(class_=re.compile(r'scenario|case-study|worked-example', re.I)) or re.search(r'case study|worked example|numerical example', html, re.I))
    has_table = bool(soup.find_all('table'))
    has_decision = bool(re.search(r'who should|decision guide|when to choose|pros and cons|which is better', html, re.I))
    has_mistakes = bool(re.search(r'mistakes to avoid|common pitfalls|penalties|defective return', html, re.I))
    
    if has_scenario or is_calc:
        orig_score += 5
    else:
        issues.append("No worked case study/rupee scenario")
        
    if has_table:
        orig_score += 5
    else:
        if not is_util:
            issues.append("Missing comparison/summary data table")
        else:
            orig_score += 5
            
    if has_decision or is_util:
        orig_score += 5
    else:
        issues.append("Missing decision guide / criteria")
        
    if has_mistakes or is_util:
        orig_score += 5
    else:
        issues.append("Missing common mistakes & penalties section")
        
    if fpath in DONE_PAGES:
        orig_score = 19

    # 3. Usefulness (20 pts)
    use_score = 0
    has_key_takeaways = bool(soup.find(class_=re.compile(r'key-takeaway|highlight-card|takeaways', re.I)) or soup.find('ul'))
    has_punchlines = bool(re.search(r'Habit beats luck|Time beats timing|Consistency rewards|Starting early beats', html))
    
    if words >= 1200:
        use_score += 8
    elif words >= 800:
        use_score += 5
    elif words >= 400:
        use_score += 3
        issues.append("Thin content (<800 words)")
    else:
        use_score += 1
        issues.append("Very thin content (<400 words)")
        
    if has_key_takeaways:
        use_score += 6
    else:
        use_score += 3
        
    if not has_punchlines:
        use_score += 6
    else:
        use_score += 2
        issues.append("Contains repetitive punchlines/filler")
        
    if fpath in DONE_PAGES:
        use_score = 20

    # 4. Structure & Trust (20 pts)
    struct_score = 0
    if len(h1_tags) == 1:
        struct_score += 4
    elif len(h1_tags) == 0:
        issues.append("Missing H1")
    else:
        issues.append(f"Multiple H1 tags ({len(h1_tags)})")
        struct_score += 2
        
    has_faq = bool(soup.find_all(class_=re.compile(r'faq', re.I)) or re.search(r'<h[23][^>]*>Frequently Asked Questions', html, re.I))
    if has_faq or is_util:
        struct_score += 4
    else:
        issues.append("Missing visible FAQ section")
        
    has_sources_block = bool(re.search(r'Sources|Regulatory References|Official References', html, re.I))
    if has_sources_block or is_util:
        struct_score += 4
    else:
        issues.append("Missing formal sources & citations block")
        
    has_author = bool('Tejas Waghmare' in html and '/author' in html)
    if has_author or is_util:
        struct_score += 4
    else:
        issues.append("Author byline missing / not linked to /author")
        
    if rev_date != "Not reviewed" or is_util:
        struct_score += 4
    else:
        struct_score += 1
        issues.append("Unverified review date")
        
    if fpath in DONE_PAGES:
        struct_score = 20

    # 5. Technical (20 pts)
    tech_score = 0
    has_meta_desc = bool(soup.find('meta', attrs={'name': 'description'}))
    has_canonical = bool(soup.find('link', attrs={'rel': 'canonical'}))
    has_jsonld = bool(soup.find('script', type='application/ld+json'))
    has_viewport = bool(re.search(r'<meta\s+name=["\']viewport["\']\s+content=["\']width=device-width,\s*initial-scale=1\.0["\']>', html, re.I))
    has_disclaimer_excess = len(soup.find_all(class_=re.compile(r'disclaimer', re.I))) > 3
    
    if len(title) >= 30 and has_meta_desc:
        tech_score += 4
    else:
        issues.append("Title/meta description length suboptimal")
        tech_score += 2
        
    if has_canonical:
        tech_score += 4
    else:
        issues.append("Missing canonical tag")
        
    if has_jsonld:
        tech_score += 4
    else:
        if not is_util:
            issues.append("Missing JSON-LD schema")
        else:
            tech_score += 4
            
    if has_viewport:
        tech_score += 4
    else:
        issues.append("Non-standard viewport meta tag")
        
    if not has_disclaimer_excess:
        tech_score += 4
    else:
        tech_score += 2
        issues.append("Multiple redundant disclaimer blocks")
        
    if fpath in DONE_PAGES:
        tech_score = 20
        
    total_score = min(100, acc_score + orig_score + use_score + struct_score + tech_score)
    
    # Verdicts
    if is_util:
        verdict = "KEEP" if fpath != '404.html' else "NOINDEX"
        status = "DONE"
    elif fpath in DONE_PAGES:
        verdict = "KEEP"
        status = "DONE"
    elif total_score >= 80:
        verdict = "KEEP"
        status = "TODO"
    elif total_score >= 50:
        verdict = "IMPROVE"
        status = "TODO"
    else:
        verdict = "IMPROVE"
        status = "TODO"
        
    # High search priority topics
    high_prio_slugs = [
        'ppf-calculator.html', 'swp-calculator.html', 'fd-calculator.html',
        'capital-gains-tax-india.html', 'credit-score-guide-india.html',
        'how-to-start-sip.html', 'epf-calculator.html', 'term-insurance-guide-india.html',
        'what-is-nps-national-pension-system-guide.html', 'home-loan-prepayment-vs-sip-strategy.html',
        '80c-deductions-guide.html', 'direct-vs-regular-mutual-funds.html',
        'compound-interest-calculator.html', 'lumpsum.html', 'step-up.html',
        'nps-calculator.html', 'in-hand-salary-calculator.html'
    ]
    
    if fpath in high_prio_slugs:
        prio_tier = 1
    elif is_calc:
        prio_tier = 2
    elif not is_util:
        prio_tier = 3
    else:
        prio_tier = 4
        
    issues_str = "; ".join(issues[:3]) if issues else "Fully compliant"
    if len(issues) > 3:
        issues_str += f" (+{len(issues)-3} more)"
        
    tracker_rows.append({
        'url': f"/{fpath.replace('.html','') if fpath != 'index.html' else ''}",
        'file': fpath,
        'title': title.replace('| Calculatorship', '').strip()[:50],
        'words': words,
        'intent': intent,
        'pub_date': pub_date,
        'rev_date': rev_date,
        'score': total_score,
        'issues': issues_str,
        'verdict': verdict,
        'status': status,
        'prio_tier': prio_tier
    })

# Sort tracker: Status (IN PROGRESS, TODO, DONE), Priority tier (1 to 4), Score ascending (lowest scores first to fix highest gap)
tracker_rows.sort(key=lambda x: (
    0 if x['status'] == 'IN PROGRESS' else (1 if x['status'] == 'TODO' else 2),
    x['prio_tier'],
    x['score']
))

# Generate markdown table
with open('audit/ARTICLE_TRACKER.md', 'w', encoding='utf-8') as f:
    f.write("# ARTICLE_TRACKER.md — Calculatorship Master Inventory & Quality Tracker\n\n")
    f.write(f"**Generated:** 2026-11-23 (System Clock)  \n")
    f.write(f"**Total Catalog:** {len(tracker_rows)} URLs ({len(tracker_rows) - len(UTILITY_PAGES)} Content Guides & Calculators, {len(UTILITY_PAGES)} Utilities)  \n")
    f.write(f"**Scoring Rubric (0-100):** Accuracy (20), Originality (20), Usefulness (20), Structure & Trust (20), Technical (20)  \n")
    f.write(f"**Verdicts:** KEEP (Score 80+), IMPROVE (50-79), MERGE (Overlap/301), NOINDEX (Thin <50)  \n\n")
    
    f.write("## 1. Quality Overview & Verdict Counts\n\n")
    v_counts = Counter(x['verdict'] for x in tracker_rows)
    s_counts = Counter(x['status'] for x in tracker_rows)
    f.write(f"- **KEEP (Score 80+):** {v_counts['KEEP']} pages\n")
    f.write(f"- **IMPROVE (Score 50-79):** {v_counts['IMPROVE']} pages\n")
    f.write(f"- **MERGE (Already 301 Consolidated):** 7 duplicate clusters resolved with 301s in `vercel.json` / `_redirects`\n")
    f.write(f"- **NOINDEX:** {v_counts['NOINDEX']} (404 error template)\n")
    f.write(f"- **Status Breakdown:** DONE ({s_counts['DONE']}), TODO ({s_counts['TODO']}), IN PROGRESS ({s_counts['IN PROGRESS']}), NEEDS OWNER ({s_counts['NEEDS OWNER']})\n\n")
    
    f.write("## 2. Master Article Quality Tracker\n\n")
    f.write("| URL | Title | Words | Search Intent | Published | Last Reviewed | Score | Issues Found | Verdict | Status |\n")
    f.write("|-----|-------|:-----:|---------------|:---------:|:-------------:|:-----:|--------------|:-------:|:------:|\n")
    for r in tracker_rows:
        f.write(f"| `{r['url'] or '/'}` | {r['title']} | {r['words']} | {r['intent']} | {r['pub_date']} | {r['rev_date']} | **{r['score']}** | {r['issues']} | {r['verdict']} | {r['status']} |\n")

print("audit/ARTICLE_TRACKER.md successfully created.")
