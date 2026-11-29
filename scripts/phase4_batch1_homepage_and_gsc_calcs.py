#!/usr/bin/env python3
"""
Phase 4 Batch 1: Homepage + 4 GSC Priority Calculators Redesign & Math Fixes
Targets: index.html, step-up.html, budget-planner.html, fd-calculator.html, lumpsum.html
"""

import json
import re
from bs4 import BeautifulSoup

with open("audit/baseline-snippets.json", encoding="utf-8") as f:
    BASELINE = json.load(f)

COMPACT_COOKIE_DESC = (
    'Analytics load only with consent. Read our '
    '<a href="/cookies">Cookie Policy</a> &amp; <a href="/privacy">Privacy Policy</a>.'
)

SWITCHER_TABS = [
    ("/", "SIP Calculator"),
    ("/step-up", "Step-Up SIP"),
    ("/lumpsum", "Lumpsum"),
    ("/goal", "Goal Planner"),
    ("/sgb-calculator", "SGB Calculator"),
    ("/cumulative-fd-calculator", "Cumulative FD"),
    ("/fd-calculator", "FD Calculator"),
    ("/ppf-calculator", "PPF"),
    ("/epf-calculator", "EPF"),
    ("/income-tax-calculator", "Tax FY 26-27"),
    ("/emi-calculator", "Loan EMI"),
    ("/budget-planner", "50/30/20 Budget"),
]


def build_switcher_html(active_href):
    tabs = []
    for href, label in SWITCHER_TABS:
        cls = "calc-tab active" if href == active_href else "calc-tab"
        tabs.append(f'<a class="{cls}" href="{href}">{label}</a>')
    return (
        '<div class="calc-switcher-wrapper">\n'
        '<div class="calc-switcher-shell">\n'
        '<nav aria-label="Switch calculator" class="calc-tab-scroll">\n'
        + "\n".join(tabs)
        + '\n</nav>\n'
        '<a class="calc-tab all-tools" href="/calculators">All 31 Tools</a>\n'
        '</div>\n</div>'
    )


def build_actions_row_html():
    return (
        '<div class="calc-actions-row">\n'
        '<button class="cs-share-btn" type="button">Copy result summary</button>\n'
        '<button class="cs-print-btn" type="button">Print / Save PDF</button>\n'
        '<span aria-live="polite" class="cs-copy-status" role="status"></span>\n'
        '</div>'
    )


def check_and_save(fname, content):
    entry = BASELINE.get(fname)
    if entry:
        for k in ("adsense_meta", "adsense_script", "gsc_meta", "ga4_tag", "ga4_inline"):
            for snip in entry.get(k, []):
                if snip not in content:
                    raise AssertionError(f"PROTECTED SNIPPET DRIFT in {fname} ({k})")
    with open(fname, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)


def move_sources_inside_main(html):
    m = re.search(
        r'</main>\s*(<div class="official-sources">.*?</div>)\s*(?=<footer class="site-footer">)',
        html,
        flags=re.DOTALL,
    )
    if m:
        src_block = m.group(1)
        html = html[:m.start(1)] + html[m.end(1):]
        # Only insert before </main> if main doesn't already have official-sources
        main_end = html.find("</main>")
        if 'class="official-sources"' not in html[:main_end] and "Official Statutory Sources" not in html[:main_end]:
            html = html[:main_end] + src_block + "\n" + html[main_end:]
    return html


def update_cookie_copy(html):
    return re.sub(
        r'<p class="cs-cookie-desc">.*?</p>',
        f'<p class="cs-cookie-desc">{COMPACT_COOKIE_DESC}</p>',
        html,
        count=1,
        flags=re.DOTALL,
    )


def fmt_inr(n):
    s = str(int(round(n)))
    if len(s) <= 3:
        return "₹" + s
    last3 = s[-3:]
    rest = s[:-3]
    parts = []
    while len(rest) > 2:
        parts.insert(0, rest[-2:])
        rest = rest[:-2]
    if rest:
        parts.insert(0, rest)
    return "₹" + ",".join(parts) + "," + last3


def upgrade_index():
    fn = "index.html"
    s = open(fn, encoding="utf-8").read()
    s = update_cookie_copy(s)

    # Compact Hero + value proposition
    s = s.replace('<div class="calc-hero has-overlap">', '<div class="calc-hero has-overlap calc-hero--compact">', 1)
    s = s.replace(
        '<p class="article-disclaimer-note">Educational calculation tool only. Not investment, tax, or legal advice. Read our <a href="/disclaimer">full disclaimer</a>.</p>',
        '<p class="article-disclaimer-note">Educational calculation tool only. Not investment, tax, or legal advice. Read our <a href="/disclaimer">full disclaimer</a>.</p>\n'
        '<p class="lead">Free client-side SIP, Step-Up, FD, EPF, EMI, and FY 2026-27 Income Tax calculators for Indian savers.</p>',
        1,
    )

    # Upgrade switcher bar to .calc-switcher-shell
    s = re.sub(
        r'<div class="calc-switcher-wrapper">\s*<nav[^>]+class="calc-switcher-bar"[^>]*>.*?</nav>\s*</div>',
        build_switcher_html("/"),
        s,
        count=1,
        flags=re.DOTALL,
    )

    # Static preset strip under Monthly SIP Amount header
    s = s.replace(
        '<input aria-label="Monthly SIP Amount Slider" id="monthly-investment"',
        '<div class="calc-preset-strip">\n'
        '<button class="calc-preset-chip" data-value="5000" type="button">₹5,000</button>\n'
        '<button class="calc-preset-chip is-selected" data-value="10000" type="button">₹10,000</button>\n'
        '<button class="calc-preset-chip" data-value="25000" type="button">₹25,000</button>\n'
        '<button class="calc-preset-chip" data-value="50000" type="button">₹50,000</button>\n'
        '</div>\n'
        '<input aria-label="Monthly SIP Amount Slider" id="monthly-investment"',
        1,
    )

    # Static actions row + formula disclosure inside .calc-summary-card
    s = s.replace(
        '<div class="calc-result-disclaimer">',
        build_actions_row_html()
        + '\n<details class="formula-disclosure">\n'
        '<summary>Show formula &amp; assumptions</summary>\n'
        '<p>Uses monthly annuity-due compounding <code>FV = P × [((1+i)ⁿ - 1)/i] × (1+i)</code> where <code>i = r / 1200</code>. Runs locally in your browser.</p>\n'
        '</details>\n'
        '<div class="calc-result-disclaimer">',
        1,
    )

    # Fix US comma formatting in SSR schedule table rows (₹120,000 -> ₹1,20,000 etc.)
    p = 10000
    i = 0.12 / 12
    bal = 0.0
    rows_html = []
    for y in range(1, 11):
        open_bal = bal
        for _ in range(12):
            bal = (bal + p) * (1 + i)
        yr_gain = bal - open_bal - (p * 12)
        rows_html.append(
            f'<tr>\n<td>Year {y}</td>\n<td>{fmt_inr(open_bal)}</td>\n'
            f'<td>{fmt_inr(p * 12)}</td>\n'
            f'<td style="color:var(--brand-accent); font-weight:600;">+{fmt_inr(yr_gain)}</td>\n'
            f'<td style="font-weight:700; color:var(--text-primary);">{fmt_inr(bal)}</td>\n</tr>'
        )
    s = re.sub(
        r'<tbody id="schedule-tbody">.*?</tbody>',
        '<tbody id="schedule-tbody">\n' + "\n".join(rows_html) + '\n</tbody>',
        s,
        count=1,
        flags=re.DOTALL,
    )

    # Insert Popular Calculators & Categorized Tools + Trust/How it Works cleanly before Deep Editorial section
    if "Popular Calculators Across India" not in s:
        hub_sections = (
            '<div class="info-section-card">\n'
            '<h2>Popular Calculators &amp; Categories</h2>\n'
            '<p>Pick a browser-based Indian finance calculator below. Every tool computes privately on your device with no login, OTP, or brokerage funnel.</p>\n'
            '<div class="related-calc-grid">\n'
            '<div class="related-calc-card">\n'
            '<h3><a href="/step-up">Step-Up SIP Calculator</a></h3>\n'
            '<p>Model annual salary-linked top-ups and optional inflation adjustment with year-by-year rupee schedules.</p>\n'
            '<a class="feature-link" href="/step-up">Open Step-Up SIP</a>\n'
            '</div>\n'
            '<div class="related-calc-card">\n'
            '<h3><a href="/income-tax-calculator">Income Tax FY 2026-27</a></h3>\n'
            '<p>Compare New Regime (₹75,000 standard deduction &amp; Sec 87A rebate) against Old Regime deductions.</p>\n'
            '<a class="feature-link" href="/income-tax-calculator">Compare Tax Regimes</a>\n'
            '</div>\n'
            '<div class="related-calc-card">\n'
            '<h3><a href="/emi-calculator">Home Loan EMI &amp; Prepayment</a></h3>\n'
            '<p>Compute monthly EMI, reducing-balance amortization, and interest saved via extra monthly prepayments.</p>\n'
            '<a class="feature-link" href="/emi-calculator">Check EMI &amp; Savings</a>\n'
            '</div>\n'
            '<div class="related-calc-card">\n'
            '<h3><a href="/fd-calculator">Bank FD &amp; Post-Tax Yield</a></h3>\n'
            '<p>Calculate quarterly-compounded maturity, Section 194A ₹50k/₹1L TDS thresholds, and tax-slab drag.</p>\n'
            '<a class="feature-link" href="/fd-calculator">Open FD Calculator</a>\n'
            '</div>\n'
            '<div class="related-calc-card">\n'
            '<h3><a href="/epf-calculator">EPF Retirement Calculator</a></h3>\n'
            '<p>Project age-58 EPF corpus at 8.25% using monthly running-balance compounding and ₹1,250 EPS cap.</p>\n'
            '<a class="feature-link" href="/epf-calculator">Calculate EPF Corpus</a>\n'
            '</div>\n'
            '<div class="related-calc-card">\n'
            '<h3><a href="/budget-planner">50/30/20 Salary Budget Planner</a></h3>\n'
            '<p>Split monthly in-hand income across essential needs, wants, and savings with metro flexibility.</p>\n'
            '<a class="feature-link" href="/budget-planner">Plan Monthly Budget</a>\n'
            '</div>\n'
            '<div class="related-calc-card">\n'
            '<h3><a href="/ppf-calculator">PPF 15-Year Calculator</a></h3>\n'
            '<p>Estimate EEE tax-free Public Provident Fund wealth at 7.1% p.a. with April 5 deposit timing.</p>\n'
            '<a class="feature-link" href="/ppf-calculator">Open PPF Calculator</a>\n'
            '</div>\n'
            '<div class="related-calc-card">\n'
            '<h3><a href="/calculators">All 31 Financial Tools</a></h3>\n'
            '<p>Browse Investing &amp; Gold, FD &amp; Small Savings, Tax &amp; Salary, and Loans &amp; Budgeting hubs.</p>\n'
            '<a class="feature-link" href="/calculators">View Calculators Hub</a>\n'
            '</div>\n'
            '</div>\n'
            '</div>\n'
            '<div class="info-section-card">\n'
            '<h2>How CalculatorShip Works &amp; Editorial Standards</h2>\n'
            '<p>Built independently by <a href="/author">Tejas Waghmare</a> in Pune, CalculatorShip runs 100% client-side math using documented Indian statutory rules from RBI, SEBI, AMFI, EPFO, and the Income Tax Department. Read our <a href="/editorial-policy">Editorial Policy</a> and <a href="/corrections">Corrections Log</a> to see how formulas are checked.</p>\n'
            '</div>\n'
        )
        s = s.replace('<div class="info-section-card" style="margin-top: 40px;">', hub_sections + '<div class="info-section-card" style="margin-top: 40px;">', 1)

    # Fix wording on line 561 "Fixed Numbers" typo -> "fixed amounts"
    s = s.replace("Keeping Fixed Numbers Through Promotions", "Keeping flat contribution amounts through promotions")

    # Add strict JS input clamping inside index.html calculate()
    s = s.replace(
        '        const monthly = parseFloat(monthlyInput.value) || 0;\n'
        '        const rate = parseFloat(returnInput.value) || 0;\n'
        '        const years = parseFloat(periodInput.value) || 0;',
        '        const monthly = Math.min(1000000, Math.max(500, parseFloat(monthlyInput.value) || 500));\n'
        '        const rate = Math.min(30, Math.max(1, parseFloat(returnInput.value) || 1));\n'
        '        const years = Math.min(40, Math.max(1, Math.round(parseFloat(periodInput.value) || 1)));',
        1,
    )

    check_and_save(fn, s)
    print("Updated index.html")


def upgrade_step_up():
    fn = "step-up.html"
    s = open(fn, encoding="utf-8").read()
    s = update_cookie_copy(s)
    s = move_sources_inside_main(s)

    # Title & Meta CTR refresh (matching Step-Up + Inflation query intent)
    new_title = "Step-Up SIP Calculator India (With Inflation &amp; Annual Table)"
    new_desc = "Calculate Step-Up (Top-Up) SIP mutual fund returns in India with annual income growth, optional inflation-adjusted purchasing power, and year-by-year schedules."
    s = re.sub(r"<title>.*?</title>", f"<title>{new_title}</title>", s, count=1, flags=re.DOTALL)
    s = re.sub(r'<meta content="[^"]*" name="description"/>', f'<meta content="{new_desc}" name="description"/>', s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{new_desc}">', s, count=1)
    s = re.sub(r'<meta content="[^"]*" property="og:title"/>', f'<meta content="{new_title}" property="og:title"/>', s, count=1)
    s = re.sub(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{new_title}">', s, count=1)

    s = s.replace('<div class="calc-hero has-overlap">', '<div class="calc-hero has-overlap calc-hero--compact">', 1)
    s = re.sub(
        r'<div class="calc-switcher-wrapper">\s*<nav[^>]+class="calc-switcher-bar"[^>]*>.*?</nav>\s*</div>',
        build_switcher_html("/step-up"),
        s,
        count=1,
        flags=re.DOTALL,
    )

    # Static presets on monthly-investment-num + inflation toggle & rate inside .calc-card
    s = s.replace(
        '<input aria-label="Initial Monthly SIP Amount Slider" id="monthly-investment"',
        '<div class="calc-preset-strip">\n'
        '<button class="calc-preset-chip" data-value="5000" type="button">₹5,000</button>\n'
        '<button class="calc-preset-chip is-selected" data-value="10000" type="button">₹10,000</button>\n'
        '<button class="calc-preset-chip" data-value="25000" type="button">₹25,000</button>\n'
        '<button class="calc-preset-chip" data-value="50000" type="button">₹50,000</button>\n'
        '</div>\n'
        '<input aria-label="Initial Monthly SIP Amount Slider" id="monthly-investment"',
        1,
    )

    inf_controls = (
        '<div class="calc-toggle-row">\n'
        '<label for="stepup-inf-toggle">Adjust final corpus for expected inflation</label>\n'
        '<input id="stepup-inf-toggle" type="checkbox" checked/>\n'
        '</div>\n'
        '<div class="calc-field-group" id="stepup-inf-group" style="margin-top:12px;">\n'
        '<div class="calc-field-header">\n'
        '<label for="stepup-inf-num">Assumed Annual Inflation (% p.a.)</label>\n'
        '<div class="calc-input-box">\n'
        '<input aria-label="Assumed Annual Inflation Input" id="stepup-inf-num" inputmode="decimal" max="15" min="0" step="0.5" type="number" value="6"/>\n'
        '<span class="calc-input-suffix">%</span>\n'
        '</div>\n'
        '</div>\n'
        '<input aria-label="Assumed Annual Inflation Slider" id="stepup-inf" max="15" min="0" step="0.5" type="range" value="6"/>\n'
        '</div>\n'
        '</div>\n'
        '<!-- Right: Summary Results & Visuals -->'
    )
    s = s.replace('</div>\n<!-- Right: Summary Results & Visuals -->', inf_controls, 1)

    # Fix SSR summary values (19,12,491 / 14,61,835 / 33,74,326 + Real 18,84,206 + Growth 43% / Capital 57% + static actions)
    s = s.replace('id="res-returns" style="color:var(--accent);">₹14,72,397</span>', 'id="res-returns" style="color:var(--brand-secondary);">₹14,61,835</span>', 1)
    s = s.replace(
        '<div class="result-row" style="padding-top:18px;">\n'
        '<span class="result-label" style="font-weight:800; color:var(--text-primary);">Total Projected Value</span>\n'
        '<span class="result-val highlight" id="res-total">₹33,84,888</span>\n'
        '</div>',
        '<div class="result-row" id="row-real-total">\n'
        '<span class="result-label">Inflation-Adjusted Value (Real)</span>\n'
        '<span class="result-val" id="res-real-total">₹18,84,206</span>\n'
        '</div>\n'
        '<div class="result-row" style="padding-top:18px;">\n'
        '<span class="result-label" style="font-weight:700; color:var(--text-primary);">Total Projected Value</span>\n'
        '<span class="result-val highlight" id="res-total">₹33,74,326</span>\n'
        '</div>',
        1,
    )
    s = s.replace('stroke-dasharray="44 56"', 'stroke-dasharray="43 57"', 1)
    s = s.replace('Growth: 44%', 'Growth: 43%', 1)
    s = s.replace('Capital: 56%', 'Capital: 57%', 1)
    s = s.replace('<div class="calc-result-disclaimer">', build_actions_row_html() + '\n<div class="calc-result-disclaimer">', 1)

    # Fix math prose discrepancies, typo, undefined --border, and prompt scaffolding
    s = s.replace("₹14,72,397", "₹14,61,835").replace("₹33,84,888", "₹33,74,326")
    s = s.replace("₹2.03 Crore", "₹1.99 Crore (₹1,98,88,715)")
    s = s.replace("crorepatit", "crorepati")
    s = s.replace("var(--border)", "var(--border-soft)")
    for bad in ("Step 1: ", "Input 2: ", "Field 3: ", "Step 4: ", "Step 5: "):
        s = s.replace(bad, "")

    # Add Nominal vs Real purchasing power section cleanly
    if "Adjusting Step-Up SIP Returns for Inflation" not in s:
        s = s.replace(
            '<div class="info-section-card">\n<h2>Real-World Indian',
            '<div class="info-section-card">\n'
            '<h2>Adjusting Step-Up SIP Returns for Inflation</h2>\n'
            '<p>Nominal rupee totals ignore rising living costs. Dividing your final corpus by <code>(1 + inflation)ⁿ</code> converts projected future rupees into today\'s purchasing power. On a 10-year ₹10,000 monthly SIP with a 10% annual step-up at 12% nominal CAGR, the projected value is <strong>₹33,74,326</strong>, which equals <strong>₹18,84,206</strong> in today\'s money assuming 6% annual inflation.</p>\n'
            '</div>\n<div class="info-section-card">\n<h2>Real-World Indian',
            1,
        )

    # Upgrade JS calculate() cleanly to compute inflation-adjusted real value + strict clamping
    old_js_block = """        const initialMonthly = parseFloat(monthlyInput.value) || 0;

        const stepPct = (parseFloat(stepInput.value) || 0) / 100;

        const annualRate = (parseFloat(returnInput.value) || 0) / 100;

        const years = parseFloat(periodInput.value) || 0;"""
    new_js_block = """        const initialMonthly = Math.min(1000000, Math.max(500, parseFloat(monthlyInput.value) || 500));
        const stepPct = Math.min(50, Math.max(0, parseFloat(stepInput.value) || 0)) / 100;
        const annualRate = Math.min(30, Math.max(1, parseFloat(returnInput.value) || 1)) / 100;
        const years = Math.min(40, Math.max(1, Math.round(parseFloat(periodInput.value) || 1)));
        const infToggle = document.getElementById("stepup-inf-toggle");
        const infInput = document.getElementById("stepup-inf-num");
        const infSlider = document.getElementById("stepup-inf");
        const infGroup = document.getElementById("stepup-inf-group");
        const infRow = document.getElementById("row-real-total");
        const infOn = !infToggle || infToggle.checked;
        if (infGroup) infGroup.style.display = infOn ? "" : "none";
        if (infRow) infRow.style.display = infOn ? "" : "none";
        const infPct = infInput ? Math.min(15, Math.max(0, parseFloat(infInput.value) || 0)) / 100 : 0.06;"""
    assert old_js_block in s, "step-up JS block not found"
    s = s.replace(old_js_block, new_js_block, 1)

    s = s.replace(
        '        document.getElementById("res-total").textContent = inrFormat(totalValue);',
        '        document.getElementById("res-total").textContent = inrFormat(totalValue);\n'
        '        const realValue = infOn ? totalValue / Math.pow(1 + infPct, years) : totalValue;\n'
        '        const realEl = document.getElementById("res-real-total");\n'
        '        if (realEl) realEl.textContent = inrFormat(realValue);',
        1,
    )
    s = s.replace(
        '      syncPair(periodInput, periodSlider, calculate);',
        '      syncPair(periodInput, periodSlider, calculate);\n'
        '      const infToggleEl = document.getElementById("stepup-inf-toggle");\n'
        '      const infNumEl = document.getElementById("stepup-inf-num");\n'
        '      const infRngEl = document.getElementById("stepup-inf");\n'
        '      if (infToggleEl) infToggleEl.addEventListener("change", calculate);\n'
        '      if (infNumEl && infRngEl) syncPair(infNumEl, infRngEl, calculate);',
        1,
    )

    check_and_save(fn, s)
    print("Updated step-up.html")


def upgrade_budget_planner():
    fn = "budget-planner.html"
    s = open(fn, encoding="utf-8").read()
    s = update_cookie_copy(s)
    s = move_sources_inside_main(s)

    new_title = "50-30-20 Budget Planner India: Monthly Salary Calculator"
    s = re.sub(r"<title>.*?</title>", f"<title>{new_title}</title>", s, count=1, flags=re.DOTALL)
    s = re.sub(r'<meta content="[^"]*" property="og:title"/>', f'<meta content="{new_title}" property="og:title"/>', s, count=1)
    s = re.sub(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{new_title}">', s, count=1)

    # Compact hero + remove duplicate 2nd summary paragraph
    s = s.replace('<div class="calc-hero has-overlap">', '<div class="calc-hero has-overlap calc-hero--compact">', 1)
    s = s.replace('<p>Structure your take-home salary into Essential Needs (50%), Lifestyle Wants (30%), and Future Wealth Investments (20%).</p>\n', '', 1)

    s = re.sub(
        r'<div class="calc-switcher-wrapper">\s*<nav[^>]+class="calc-switcher-bar"[^>]*>.*?</nav>\s*</div>',
        build_switcher_html("/budget-planner"),
        s,
        count=1,
        flags=re.DOTALL,
    )

    # Static presets for monthly-income-num
    s = s.replace(
        '<input aria-label="Monthly Take-Home Salary Slider" id="monthly-income"',
        '<div class="calc-preset-strip">\n'
        '<button class="calc-preset-chip" data-value="35000" type="button">₹35,000</button>\n'
        '<button class="calc-preset-chip" data-value="50000" type="button">₹50,000</button>\n'
        '<button class="calc-preset-chip is-selected" data-value="75000" type="button">₹75,000</button>\n'
        '<button class="calc-preset-chip" data-value="150000" type="button">₹1.5L</button>\n'
        '</div>\n'
        '<input aria-label="Monthly Take-Home Salary Slider" id="monthly-income"',
        1,
    )

    # Replace single-arc SVG + identical legend dots with true 3-arc SVG donut + distinct colors (--chart-1, --chart-3, --chart-2)
    old_donut = """<!-- SVG Visual Donut Ratio -->
<div style="margin:28px 0 12px; display:flex; align-items:center; justify-content:center; gap:28px;">
<svg aria-label="Budget Ratio" class="donut" height="130" viewbox="0 0 42 42" width="130">
<circle class="donut-ring" cx="21" cy="21" fill="transparent" r="15.91549430918954" stroke-width="5.5"></circle>
<circle cx="21" cy="21" fill="transparent" id="donut-segment" r="15.91549430918954" stroke-dasharray="20 80" stroke-dashoffset="25" stroke-width="5.5"></circle>
</svg>
<div style="font-size:0.85rem; line-height:1.8;">
<div style="display:flex; align-items:center; gap:8px;"><span style="display:inline-block; width:10px; height:10px; border-radius:50%; background:var(--accent);"></span> <span id="donut-leg-needs">Needs: 50%</span></div>
<div style="display:flex; align-items:center; gap:8px;"><span style="display:inline-block; width:10px; height:10px; border-radius:50%; background:var(--accent);"></span> <span id="donut-leg-wants">Wants: 30%</span></div>
<div style="display:flex; align-items:center; gap:8px;"><span style="display:inline-block; width:10px; height:10px; border-radius:50%; background:var(--accent);"></span> <span id="donut-leg-savings">Savings: 20%</span></div>
</div>
</div>"""
    new_donut = """<!-- 3-Bucket SVG Visual Donut Ratio -->
<div style="margin:24px 0 12px; display:flex; align-items:center; justify-content:center; gap:24px;">
<svg aria-label="Budget Ratio" class="donut" height="130" viewbox="0 0 42 42" width="130">
<circle class="donut-ring" cx="21" cy="21" fill="transparent" r="15.91549430918954" stroke-width="5.5"></circle>
<circle class="donut-slice-1" cx="21" cy="21" fill="transparent" id="donut-needs" r="15.91549430918954" stroke-dasharray="50 50" stroke-dashoffset="25" stroke-width="5.5"></circle>
<circle class="donut-slice-3" cx="21" cy="21" fill="transparent" id="donut-wants" r="15.91549430918954" stroke-dasharray="30 70" stroke-dashoffset="75" stroke-width="5.5"></circle>
<circle class="donut-slice-2" cx="21" cy="21" fill="transparent" id="donut-savings" r="15.91549430918954" stroke-dasharray="20 80" stroke-dashoffset="45" stroke-width="5.5"></circle>
</svg>
<div class="chart-legend">
<div class="legend-item"><span class="legend-swatch-1" style="display:inline-block; width:10px; height:10px; border-radius:50%;"></span> <span id="donut-leg-needs">Needs: 50%</span></div>
<div class="legend-item"><span class="legend-swatch-3" style="display:inline-block; width:10px; height:10px; border-radius:50%;"></span> <span id="donut-leg-wants">Wants: 30%</span></div>
<div class="legend-item"><span class="legend-swatch-2" style="display:inline-block; width:10px; height:10px; border-radius:50%;"></span> <span id="donut-leg-savings">Savings: 20%</span></div>
</div>
</div>"""
    assert old_donut in s, "budget-planner donut block missing"
    s = s.replace(old_donut, new_donut, 1)
    s = s.replace('<div class="calc-result-disclaimer">', build_actions_row_html() + '\n<div class="calc-result-disclaimer">', 1)

    # Update JS for 3-slice donut + strict clamping + dynamic Needs/Wants <= 100
    old_bp_js = """        const income = parseFloat(incomeInput.value) || 0;

        const needsPct = parseFloat(needsInput.value) || 50;

        const wantsPct = parseFloat(wantsInput.value) || 30;

        const savingsPct = Math.max(0, 100 - needsPct - wantsPct);"""
    new_bp_js = """        const income = Math.min(2000000, Math.max(10000, parseFloat(incomeInput.value) || 10000));
        const needsPct = Math.min(80, Math.max(20, parseFloat(needsInput.value) || 20));
        let wantsPct = Math.min(60, Math.max(10, parseFloat(wantsInput.value) || 10));
        if (needsPct + wantsPct > 100) wantsPct = 100 - needsPct;
        const savingsPct = Math.max(0, 100 - needsPct - wantsPct);"""
    assert old_bp_js in s, "budget-planner JS inputs missing"
    s = s.replace(old_bp_js, new_bp_js, 1)

    old_bp_donut = """        const seg = document.getElementById("donut-segment");

        if (seg) {

          seg.setAttribute("stroke-dasharray", `${savingsPct} ${100 - savingsPct}`);

        }"""
    new_bp_donut = """        const dNeeds = document.getElementById("donut-needs");
        const dWants = document.getElementById("donut-wants");
        const dSav = document.getElementById("donut-savings");
        if (dNeeds) { dNeeds.setAttribute("stroke-dasharray", `${needsPct} ${100 - needsPct}`); dNeeds.setAttribute("stroke-dashoffset", "25"); }
        if (dWants) { dWants.setAttribute("stroke-dasharray", `${wantsPct} ${100 - wantsPct}`); dWants.setAttribute("stroke-dashoffset", String((125 - needsPct) % 100)); }
        if (dSav) { dSav.setAttribute("stroke-dasharray", `${savingsPct} ${100 - savingsPct}`); dSav.setAttribute("stroke-dashoffset", String((125 - needsPct - wantsPct) % 100)); }"""
    assert old_bp_donut in s, "budget-planner donut JS missing"
    s = s.replace(old_bp_donut, new_bp_donut, 1)

    check_and_save(fn, s)
    print("Updated budget-planner.html")


def upgrade_fd_calculator():
    fn = "fd-calculator.html"
    s = open(fn, encoding="utf-8").read()
    s = update_cookie_copy(s)

    new_title = "FD Calculator India: Fixed Deposit Interest, Post-Tax &amp; TDS"
    s = re.sub(r"<title>.*?</title>", f"<title>{new_title}</title>", s, count=1, flags=re.DOTALL)
    s = re.sub(r'<meta content="[^"]*" property="og:title"/>', f'<meta content="{new_title}" property="og:title"/>', s, count=1)
    s = re.sub(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{new_title}">', s, count=1)

    s = s.replace('<div class="calc-hero has-overlap">', '<div class="calc-hero has-overlap calc-hero--compact">', 1)
    s = s.replace("under Section 194A deducted at 10% if annual interest exceeds ₹50,000 (₹1,00,000 for senior citizens under Section 194A)", "deducted under Section 194A at 10% if annual bank interest exceeds ₹50,000 (₹1,00,000 for senior citizens)", 1)
    s = s.replace("at a Fixed, predetermined", "at a fixed, predetermined")

    s = re.sub(
        r'<div class="calc-switcher-wrapper">\s*<nav[^>]+class="calc-switcher-bar"[^>]*>.*?</nav>\s*</div>',
        build_switcher_html("/fd-calculator"),
        s,
        count=1,
        flags=re.DOTALL,
    )
    s = s.replace(
        '<input aria-label="Fixed Deposit Amount Slider" id="fd-principal"',
        '<div class="calc-preset-strip">\n'
        '<button class="calc-preset-chip" data-value="100000" type="button">₹1L</button>\n'
        '<button class="calc-preset-chip is-selected" data-value="500000" type="button">₹5L</button>\n'
        '<button class="calc-preset-chip" data-value="1000000" type="button">₹10L</button>\n'
        '<button class="calc-preset-chip" data-value="2500000" type="button">₹25L</button>\n'
        '</div>\n'
        '<input aria-label="Fixed Deposit Amount Slider" id="fd-principal"',
        1,
    )
    s = s.replace('<div class="calc-result-disclaimer">', build_actions_row_html() + '\n<div class="calc-result-disclaimer">', 1)

    # Add Pre-Tax vs Post-Tax FD Yield by Slab table + Cumulative FD link cleanly before FAQ
    if "Post-Tax FD Yield by Slab" not in s:
        slab_sec = (
            '<div class="info-section-card">\n'
            '<h2>Pre-Tax vs Post-Tax FD Yield by Slab (7.0% Nominal, 4% Cess)</h2>\n'
            '<p>Need non-cumulative monthly/quarterly interest payouts or odd day-count tenures? Use our <a href="/cumulative-fd-calculator">Cumulative &amp; Payout FD Calculator</a>. Below is what a 7.00% p.a. bank FD earns after marginal income tax:</p>\n'
            '<div class="table-wrapper">\n<table class="comparison-table">\n'
            '<thead><tr><th>Tax Slab</th><th>Effective Tax (incl. 4% Cess)</th><th>Net Post-Tax Yield</th><th>Net 5-Yr Gain on ₹5,00,000</th></tr></thead>\n'
            '<tbody>\n'
            '<tr><td>0% (Within Sec 87A Rebate)</td><td>0.00%</td><td>7.00%</td><td>₹2,07,389</td></tr>\n'
            '<tr><td>10% Marginal Bracket</td><td>10.40%</td><td>6.27%</td><td>₹1,85,821</td></tr>\n'
            '<tr><td>20% Marginal Bracket</td><td>20.80%</td><td>5.54%</td><td>₹1,64,252</td></tr>\n'
            '<tr><td>30% Marginal Bracket</td><td>31.20%</td><td>4.82%</td><td>₹1,42,684</td></tr>\n'
            '</tbody></table></div></div>\n'
        )
        s = s.replace('<div class="info-section-card">\n<h2>Frequently Asked Questions</h2>', slab_sec + '<div class="info-section-card">\n<h2>Frequently Asked Questions</h2>', 1)

    # Ensure clamping inside fd-calculator calculate()
    s = s.replace(
        'const P = parseFloat(principalInput.value) || 0;\n        const r = parseFloat(rateInput.value) || 0;\n        const t = parseFloat(periodInput.value) || 0;',
        'const P = Math.min(10000000, Math.max(5000, parseFloat(principalInput.value) || 5000));\n'
        '        const r = Math.min(12, Math.max(3, parseFloat(rateInput.value) || 3));\n'
        '        const t = Math.min(10, Math.max(1, Math.round(parseFloat(periodInput.value) || 1)));',
    )

    check_and_save(fn, s)
    print("Updated fd-calculator.html")


def upgrade_lumpsum():
    fn = "lumpsum.html"
    s = open(fn, encoding="utf-8").read()
    s = update_cookie_copy(s)
    s = move_sources_inside_main(s)

    new_title = "Lumpsum Calculator India: Mutual Fund Returns &amp; Tax Schedule"
    s = re.sub(r"<title>.*?</title>", f"<title>{new_title}</title>", s, count=1, flags=re.DOTALL)
    s = re.sub(r'<meta content="[^"]*" property="og:title"/>', f'<meta content="{new_title}" property="og:title"/>', s, count=1)
    s = re.sub(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{new_title}">', s, count=1)

    s = s.replace('<div class="calc-hero has-overlap">', '<div class="calc-hero has-overlap calc-hero--compact">', 1)
    s = re.sub(
        r'<div class="calc-switcher-wrapper">\s*<nav[^>]+class="calc-switcher-bar"[^>]*>.*?</nav>\s*</div>',
        build_switcher_html("/lumpsum"),
        s,
        count=1,
        flags=re.DOTALL,
    )
    s = s.replace(
        '<input aria-label="Total Lumpsum Investment Slider" id="lumpsum-amount"',
        '<div class="calc-preset-strip">\n'
        '<button class="calc-preset-chip is-selected" data-value="100000" type="button">₹1L</button>\n'
        '<button class="calc-preset-chip" data-value="500000" type="button">₹5L</button>\n'
        '<button class="calc-preset-chip" data-value="1000000" type="button">₹10L</button>\n'
        '<button class="calc-preset-chip" data-value="2500000" type="button">₹25L</button>\n'
        '</div>\n'
        '<input aria-label="Total Lumpsum Investment Slider" id="lumpsum-amount"',
        1,
    )
    s = s.replace('<div class="calc-result-disclaimer">', build_actions_row_html() + '\n<div class="calc-result-disclaimer">', 1)

    # Fix spam 68-word h2 & Stage 2/3 scaffolding
    s = re.sub(
        r'<h2>Taxes impact net returns\. Patience creates substantial wealth\..*?Formula Explained</h2>',
        '<h2>Mathematical Mechanics: Lumpsum CAGR Formula</h2>',
        s,
        count=1,
        flags=re.DOTALL,
    )
    for bad in ("Step 1: ", "Stage 2: ", "Stage 3: ", "Step 4: ", "Step 5: "):
        s = s.replace(bad, "")

    check_and_save(fn, s)
    print("Updated lumpsum.html")


def main():
    upgrade_index()
    upgrade_step_up()
    upgrade_budget_planner()
    upgrade_fd_calculator()
    upgrade_lumpsum()


if __name__ == "__main__":
    main()
