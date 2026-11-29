import os
import re
import json

NON_ARTICLE_PAGES = {
    'index.html', 'about.html', 'contact.html', 'privacy.html', 'terms.html',
    'cookies.html', 'disclaimer.html', 'sitemap.html', 'blog.html', '404.html',
    'lumpsum.html', 'step-up.html', 'goal.html', 'ppf-calculator.html',
    'swp-calculator.html', 'emi-calculator.html', 'fd-calculator.html',
    'budget-planner.html', 'income-tax-calculator.html'
}

html_files = sorted([f for f in os.listdir('.') if f.endswith('.html')])
article_files = [f for f in html_files if f not in NON_ARTICLE_PAGES]

# Risk regexes
RISK_PATTERNS = {
    'A_DIRECTIVE': [
        r'\byou should (?:invest|buy|sell|switch|exit|stop|start|choose|pick|opt)\b',
        r'\byou must (?:invest|buy|sell|switch|exit|stop|start|choose|pick|opt)\b',
        r'\byou need to (?:invest|buy|sell|switch|exit|stop|start|choose|pick|opt)\b',
        r'\balways (?:choose|select|pick|invest|opt)\b',
        r'\bnever (?:stop|sell|exit|pause)\b',
        r'\bwe recommend\b',
        r'\bi recommend\b',
        r'\brecommended fund\b',
        r'\bbest (?:fund|sip|plan|scheme|option|way|picks)\b',
        r'\bsmartest (?:way|option|choice)\b',
        r'\bideal (?:portfolio|allocation|fund)\b',
        r'\bno-brainer\b',
        r'\bdo both\b',
        r'\bonly prepay if\b',
        r'\bstart your sip now\b',
        r'\bpick a fund\b',
        r'\bselect a direct-growth\b'
    ],
    'B_ALLOCATION': [
        r'₹\d+[\d,]*\s*(?:into|in)\s*(?:mid-cap|large-cap|small-cap|elss|equity|debt)',
        r'recommended fund type',
        r'how much sip you should invest',
        r'exactly how to invest your',
        r'salary-based sip',
        r'age-wise portfolio',
        r'life-stage portfolio'
    ],
    'C_PRODUCTS': [
        r'\bkuvera\b',
        r'\bmfcentral\b',
        r'\bgroww\b',
        r'\bzerodha\b',
        r'\bcoin\b',
        r'\betmoney\b',
        r'\bindmoney\b',
        r'\bpaytm money\b',
        r'\bcompare top funds\b'
    ],
    'D_RETURN_CLAIMS': [
        r'\bguaranteed return\b',
        r'\bassured return\b',
        r'\brisk-free return\b',
        r'\bwill grow\b',
        r'\bwill double\b',
        r'\bbeat the market\b',
        r'\boutperform\b',
        r'\bsupercharge\b',
        r'\bmassive wealth\b',
        r'\bbecome a crorepati\b',
        r'\bprofit from market volatility\b',
        r'returns generally range 11[–-]13%',
        r'realistic planning assumption',
        r'historical average 12[–-]14%',
        r'increase corpus by 15[–-]25%',
        r'more than double your wealth'
    ],
    'E_TIMING': [
        r'\bwhen to exit\b',
        r'\bbuy the dip\b',
        r'market dips are the precise periods',
        r'\bbest date to invest\b',
        r'\bmuhurat trading tips\b',
        r'park your cash in arbitrage',
        r'safely deploy lumpsum',
        r'\brebalance now\b'
    ],
    'F_INSURANCE': [
        r'\bavoid ulip traps\b',
        r'\bbuy term and invest the rest\b',
        r'how much cover you need'
    ],
    'G_TAX_ADVICE': [
        r'\bsave maximum tax by\b',
        r'\blegally cut your tax bill\b',
        r'\byou should choose the (?:old|new) regime\b'
    ],
    'H_CREDIBILITY': [
        r'financial planners recommend',
        r'\bexperts say\b',
        r'founder & creator',
        r'last reviewed by',
        r'strategic decision'
    ],
    'I_PREDICTIONS': [
        r'october 2026 repo rate hike',
        r'8th pay commission',
        r'budget 2026'
    ]
}

results = []

for af in article_files:
    slug = af[:-5]
    live_url = f"https://www.calculatorship.in/{slug}"
    
    with open(af, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()
        
    findings = []
    
    for line_idx, line in enumerate(lines, 1):
        clean_line = line.strip()
        # skip comments or scripts if desirable, but scan text, titles, meta, jsonld
        for category, patterns in RISK_PATTERNS.items():
            for pat in patterns:
                m = re.search(pat, clean_line, re.IGNORECASE)
                if m:
                    # capture snippet
                    start = max(0, m.start() - 20)
                    end = min(len(clean_line), m.end() + 20)
                    matched_snippet = clean_line[start:end].replace('|', '/')
                    findings.append({
                        'category': category,
                        'line': line_idx,
                        'matched': m.group(0),
                        'snippet': matched_snippet
                    })
                    
    # Determine risk level
    # If High risk patterns found: directive advice (A), personal allocation (B), product promotion (C), guaranteed/unqualified return claims (D), timing calls (E), insurance advice (F), tax advice (G) -> HIGH
    high_cats = {'A_DIRECTIVE', 'B_ALLOCATION', 'C_PRODUCTS', 'D_RETURN_CLAIMS', 'E_TIMING', 'F_INSURANCE', 'G_TAX_ADVICE'}
    has_high = any(f['category'] in high_cats for f in findings)
    
    if has_high:
        risk_level = "HIGH"
    elif len(findings) > 0:
        risk_level = "MEDIUM"
    else:
        risk_level = "LOW"
        
    results.append({
        'slug': slug,
        'file': af,
        'url': live_url,
        'risk_level': risk_level,
        'findings': findings
    })

high_count = sum(1 for r in results if r['risk_level'] == 'HIGH')
med_count = sum(1 for r in results if r['risk_level'] == 'MEDIUM')
low_count = sum(1 for r in results if r['risk_level'] == 'LOW')

print(f"Risk Audit Completed across {len(results)} articles:")
print(f"HIGH Risk: {high_count}")
print(f"MEDIUM Risk: {med_count}")
print(f"LOW Risk: {low_count}")

# Save detailed report
with open('RISK_REPORT.md', 'w', encoding='utf-8') as f:
    f.write("# RISK REPORT (Step 0 Audit)\n\n")
    f.write(f"**Total Articles Audited:** {len(results)}  \n")
    f.write(f"- **HIGH Risk:** {high_count} (Must rewrite first)\n")
    f.write(f"- **MEDIUM Risk:** {med_count}\n")
    f.write(f"- **LOW Risk:** {low_count}\n\n")
    
    f.write("## Proposed Handling for Overlapping / Duplicate Pairs\n\n")
    f.write("| Topic | Primary Page (Keep) | Duplicate Page | Proposed Action |\n")
    f.write("|-------|----------------------|----------------|-----------------|\n")
    f.write("| Factsheet Reading | `how-to-read-mutual-fund-factsheet.html` | `how-to-read-a-mutual-fund-factsheet.html` | 301 Redirect / Rel=Canonical to Primary |\n")
    f.write("| Rupee Cost Averaging | `rupee-cost-averaging.html` | `rupee-cost-averaging-explained.html` | 301 Redirect / Rel=Canonical to Primary |\n")
    f.write("| Sovereign Gold Bonds | `sovereign-gold-bond-guide-india.html` | `sovereign-gold-bond-sgb-guide-india.html` | 301 Redirect / Rel=Canonical to Primary |\n")
    f.write("| SIP Pause vs Stop | `sip-pause-vs-stop-vs-continue.html` | `sip-pause-vs-stop-mutual-fund.html` | 301 Redirect / Rel=Canonical to Primary |\n")
    f.write("| Mutual Fund Categories | `mutual-fund-categories-guide.html` | `mutual-fund-categories-india.html`, `mutual-fund-types-beginner-guide.html` | 301 Redirect to Primary |\n")
    f.write("| Retirement Planning | `retirement-planning-india.html` | `retirement-planning-guide.html` | 301 Redirect to Primary |\n")
    f.write("| SWP Strategy | `swp-systematic-withdrawal-plan-guide.html` | `swp-for-retirement-income-guide.html` | 301 Redirect to Primary |\n")
    f.write("| ELSS Tax Saving | `elss-tax-saving.html` | `elss-funds-tax-saving-guide.html` | 301 Redirect to Primary |\n")
    f.write("| Credit Score Improvement | `credit-score-guide-india.html` | `cibil-credit-score-improvement-guide.html` | 301 Redirect to Primary |\n")
    f.write("| Starting SIP First Time | `how-to-start-your-first-sip-step-by-step.html` | `how-to-start-sip.html` | 301 Redirect to Primary |\n")
    f.write("| NAV Explained | `what-is-nav-in-mutual-funds.html` | `mutual-fund-nav-explained-india.html` | 301 Redirect to Primary |\n")
    f.write("| Step-Up SIP | `step-up-sip-guide.html` | `what-is-a-step-up-sip.html` | 301 Redirect to Primary |\n")
    f.write("| Mutual Fund Taxation | `mutual-fund-taxation-india-complete-guide.html` | `taxation-on-mutual-funds.html` | 301 Redirect to Primary |\n")
    f.write("| SIP Mistakes | `sip-mistakes-to-avoid.html` | `5-common-sip-mistakes-to-avoid.html` | 301 Redirect to Primary |\n")
    f.write("| Active vs Passive | `index-funds-vs-active-funds.html` | `active-vs-passive-mutual-funds.html` | 301 Redirect to Primary |\n")
    f.write("| NPS Guide | `what-is-nps-national-pension-system-guide.html` | `nps-guide.html` | 301 Redirect to Primary |\n")
    f.write("| FIRE Movement | `fire-movement-india.html` | `fire-retire-at-50-sip-calculation-india.html` | 301 Redirect to Primary |\n\n")

    f.write("## Article Risk Register\n\n")
    f.write("| # | Article URL / File | Risk Level | Offending Issues Detected |\n")
    f.write("|---|--------------------|:----------:|---------------------------|\n")
    
    # Sort by HIGH, then MEDIUM, then LOW
    sort_order = {'HIGH': 0, 'MEDIUM': 1, 'LOW': 2}
    sorted_results = sorted(results, key=lambda x: (sort_order[x['risk_level']], x['file']))
    
    for idx, r in enumerate(sorted_results, 1):
        if r['findings']:
            sample_issues = []
            for item in r['findings'][:4]: # top 4 issues
                snippet_safe = item['snippet'].replace('<', '&lt;').replace('>', '&gt;')
                sample_issues.append(f"**L{item['line']} [{item['category']}]**: `{item['matched']}` in *\"{snippet_safe}\"*")
            issue_str = "<br>".join(sample_issues)
            if len(r['findings']) > 4:
                issue_str += f"<br>*(+{len(r['findings'])-4} more instances)*"
        else:
            issue_str = "None detected by pattern match. Standard voice & disclaimer update required."
        f.write(f"| {idx} | [{r['slug']}]({r['url']})<br>`{r['file']}` | **{r['risk_level']}** | {issue_str} |\n")

print("RISK_REPORT.md written successfully.")
