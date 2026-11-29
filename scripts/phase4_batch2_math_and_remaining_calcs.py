#!/usr/bin/env python3
"""
Phase 4 Batch 2: Fix remaining 5 major math/SSR calculators, switcher shells across remaining tools,
minor SSR diffs, and expand clamping safety across calculator scripts.
"""

import glob
import json
import re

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


def upgrade_epf():
    fn = "epf-calculator.html"
    s = open(fn, encoding="utf-8").read()
    s = update_cookie_copy(s)
    s = move_sources_inside_main(s)

    s = s.replace('<div class="calc-hero" style="margin-bottom:2rem;">', '<div class="calc-hero calc-hero--compact" style="margin-bottom:2rem;">', 1)

    # Sync SSR to exact EPFO monthly running balance compounding
    s = s.replace('id="res-epf-emp" style="font-weight:700; color:var(--text-primary);">₹38,27,000</span>', 'id="res-epf-emp" style="font-weight:700; color:var(--text-primary);">₹38,26,878</span>', 1)
    s = s.replace('id="res-epf-empr" style="font-weight:700; color:var(--text-primary);">₹11,70,000</span>', 'id="res-epf-empr" style="font-weight:700; color:var(--text-primary);">₹33,76,878</span>', 1)
    s = s.replace('id="res-epf-interest" style="font-weight:700; color:var(--accent);">₹96,45,000</span>', 'id="res-epf-interest" style="font-weight:700; color:var(--brand-secondary);">₹1,63,39,749</span>', 1)
    s = s.replace('id="res-epf-total" style="font-size:1.8rem; font-weight:800; color:var(--accent);">₹1,46,42,000</span>', 'id="res-epf-total" class="result-val highlight" style="font-weight:700;">₹2,36,93,504</span>', 1)

    # Fix inline green note for dark-mode safety
    s = s.replace(
        '<div style="background:#ECF7F2; border-radius:6px; padding:0.75rem; font-size:0.85rem; color:#005236; text-align:center;">',
        '<div class="callout-box callout-box--success" style="margin:12px 0 0; padding:0.75rem; font-size:0.85rem; text-align:center;">',
        1,
    )

    # Replace simplified half-year interest JS with exact monthly running-balance EPFO loop + input clamping
    old_epf_js = """    function calculate() {
      let basic = parseFloat(basicInput.value) || 0;
      const age = parseInt(ageInput.value) || 25;
      let currBalance = parseFloat(balInput.value) || 0;
      const hike = (parseFloat(hikeInput.value) || 0) / 100;
      const rate = (parseFloat(rateInput.value) || 0) / 100;

      const tenure = Math.max(0, 58 - age);
      if (tenure <= 0 || basic <= 0) return;

      let totalEmp = 0;
      let totalEmpr = 0;
      let html = '';

      for (let y = 1; y <= tenure; y++) {
        const empYear = basic * 0.12 * 12;
        // EPS is 8.33% of basic up to 15000 (1250/mo = 15000/yr), rest to EPF
        const epsMonth = Math.min(basic * 0.0833, 1250);
        const emprEpfMonth = (basic * 0.12) - epsMonth;
        const emprYear = emprEpfMonth * 12;

        totalEmp += empYear;
        totalEmpr += emprYear;

        const yearDeposit = empYear + emprYear;
        // EPF calculates interest monthly, approx:
        const interestEarned = (currBalance + yearDeposit / 2) * rate;
        currBalance += yearDeposit + interestEarned;"""

    new_epf_js = """    function calculate() {
      let basic = Math.min(1000000, Math.max(5000, parseFloat(basicInput.value) || 5000));
      const age = Math.min(57, Math.max(18, parseInt(ageInput.value, 10) || 18));
      const initBal = Math.min(5000000, Math.max(0, parseFloat(balInput.value) || 0));
      let currBalance = initBal;
      const hike = Math.min(20, Math.max(0, parseFloat(hikeInput.value) || 0)) / 100;
      const rate = Math.min(10, Math.max(7, parseFloat(rateInput.value) || 7)) / 100;

      const tenure = Math.max(1, 58 - age);

      let totalEmp = 0;
      let totalEmpr = 0;
      let html = '';

      for (let y = 1; y <= tenure; y++) {
        const empMonth = basic * 0.12;
        const empYear = empMonth * 12;
        // EPS is 8.33% of basic capped at Rs 1,250/mo (Rs 15,000 wage ceiling); remainder goes to EPF
        const epsMonth = Math.min(basic * 0.0833, 1250);
        const emprEpfMonth = empMonth - epsMonth;
        const emprYear = emprEpfMonth * 12;

        totalEmp += empYear;
        totalEmpr += emprYear;

        const monthlyDeposit = empMonth + emprEpfMonth;
        const yearDeposit = empYear + emprYear;
        let interestEarned = 0;
        for (let m = 1; m <= 12; m++) {
          currBalance += monthlyDeposit;
          interestEarned += currBalance * (rate / 12);
        }
        currBalance += interestEarned;"""

    assert old_epf_js in s, "EPF calculate block missing"
    s = s.replace(old_epf_js, new_epf_js, 1)
    s = s.replace('const totalInterest = currBalance - totalEmp - totalEmpr - parseFloat(balInput.value || 0);', 'const totalInterest = currBalance - totalEmp - totalEmpr - initBal;', 1)

    check_and_save(fn, s)
    print("Updated epf-calculator.html")


def upgrade_swp():
    fn = "swp-calculator.html"
    s = open(fn, encoding="utf-8").read()
    s = update_cookie_copy(s)

    s = s.replace('<div class="calc-hero has-overlap">', '<div class="calc-hero has-overlap calc-hero--compact">', 1)
    s = re.sub(
        r'<div class="calc-switcher-wrapper">\s*<nav[^>]+class="calc-switcher-bar"[^>]*>.*?</nav>\s*</div>',
        build_switcher_html("/swp-calculator"),
        s,
        count=1,
        flags=re.DOTALL,
    )

    s = s.replace(
        '<input aria-label="Total Investment Corpus Slider" id="swp-corpus"',
        '<div class="calc-preset-strip">\n'
        '<button class="calc-preset-chip" data-value="2500000" type="button">₹25L</button>\n'
        '<button class="calc-preset-chip" data-value="5000000" type="button">₹50L</button>\n'
        '<button class="calc-preset-chip is-selected" data-value="10000000" type="button">₹1Cr</button>\n'
        '<button class="calc-preset-chip" data-value="20000000" type="button">₹2Cr</button>\n'
        '</div>\n'
        '<input aria-label="Total Investment Corpus Slider" id="swp-corpus"',
        1,
    )
    s = s.replace('<div class="calc-result-disclaimer">', build_actions_row_html() + '\n<div class="calc-result-disclaimer">', 1)

    # Fix SSR & worked prose contradictions
    s = s.replace("₹1,82,35,841", "₹2,00,18,303")
    s = s.replace('stroke-dasharray="44 56"', 'stroke-dasharray="42 58"', 1)
    s = s.replace("Withdrawn: 44%", "Withdrawn: 42%", 1)
    s = s.replace("Corpus: 56%", "Corpus: 58%", 1)
    s = s.replace("Total Growth Generated = ₹9,15,595 | Year-End Balance = <strong>₹1,01,95,595</strong>", "Total Growth Generated = ₹9,07,614 | Year-End Balance = <strong>₹1,01,87,614</strong>", 1)
    s = s.replace("Year 10 Ending Balance = <strong>₹1,27,98,421</strong>", "Year 10 Ending Balance = <strong>₹1,29,02,714</strong>", 1)
    s = s.replace("grew to <strong>₹1.82 Crore</strong>", "grew to <strong>₹2.00 Crore</strong>", 1)
    s = s.replace("₹45,00,000</strong> total over 15 years (₹45,000/month)", "₹81,00,000</strong> total over 15 years (₹45,000/month)", 1)

    check_and_save(fn, s)
    print("Updated swp-calculator.html")


def upgrade_emi():
    fn = "emi-calculator.html"
    s = open(fn, encoding="utf-8").read()
    s = update_cookie_copy(s)

    s = s.replace('<div class="calc-hero has-overlap">', '<div class="calc-hero has-overlap calc-hero--compact">', 1)
    s = re.sub(
        r'<div class="calc-switcher-wrapper">\s*<nav[^>]+class="calc-switcher-bar"[^>]*>.*?</nav>\s*</div>',
        build_switcher_html("/emi-calculator"),
        s,
        count=1,
        flags=re.DOTALL,
    )
    s = s.replace(
        '<input aria-label="Loan Amount Slider" id="emi-principal"',
        '<div class="calc-preset-strip">\n'
        '<button class="calc-preset-chip" data-value="2500000" type="button">₹25L</button>\n'
        '<button class="calc-preset-chip is-selected" data-value="5000000" type="button">₹50L</button>\n'
        '<button class="calc-preset-chip" data-value="7500000" type="button">₹75L</button>\n'
        '<button class="calc-preset-chip" data-value="10000000" type="button">₹1Cr</button>\n'
        '</div>\n'
        '<input aria-label="Loan Amount Slider" id="emi-principal"',
        1,
    )
    s = s.replace('<div class="calc-result-disclaimer">', build_actions_row_html() + '\n<div class="calc-result-disclaimer">', 1)

    # Fix SSR & worked example math + typos + Step/Phase/Stage labels
    s = s.replace('id="res-interest-saved" style="color:var(--accent); font-weight:800;">₹12,48,220</span>', 'id="res-interest-saved" style="color:var(--brand-accent); font-weight:700;">₹13,89,250</span>', 1)
    s = s.replace('id="res-total-payable">₹91,65,659</span>', 'id="res-total-payable">₹90,24,629</span>', 1)
    s = s.replace(
        "paid off in <strong>15.4 years</strong> (saving 4.6 years of debt) and your total interest drops to ₹41,65,659 - saving an extraordinary <strong>₹12,48,220 in cold cash!</strong>",
        "paid off in <strong>187 months (15.58 years</strong>, saving 4.42 years of tenure) and your total interest drops to ₹40,24,629 — saving <strong>₹13,89,250</strong>.",
        1,
    )
    s = s.replace("highest Fixed return", "highest guaranteed return")
    s = s.replace("<p>manage the regulatory market environment", "<p>Understand the regulatory rules")
    for bad in ("Step 1: ", "Phase 2: ", "Stage 3: ", "Phase 4: ", "Stage 5: "):
        s = s.replace(bad, "")

    check_and_save(fn, s)
    print("Updated emi-calculator.html")


def upgrade_income_tax():
    fn = "income-tax-calculator.html"
    s = open(fn, encoding="utf-8").read()
    s = update_cookie_copy(s)

    s = s.replace('<div class="calc-hero has-overlap">', '<div class="calc-hero has-overlap calc-hero--compact">', 1)
    s = re.sub(
        r'<div class="calc-switcher-wrapper">\s*<nav[^>]+class="calc-switcher-bar"[^>]*>.*?</nav>\s*</div>',
        build_switcher_html("/income-tax-calculator"),
        s,
        count=1,
        flags=re.DOTALL,
    )
    s = s.replace(
        '<input aria-label="Gross Annual Income Slider" id="annual-salary"',
        '<div class="calc-preset-strip">\n'
        '<button class="calc-preset-chip" data-value="1000000" type="button">₹10L</button>\n'
        '<button class="calc-preset-chip" data-value="1275000" type="button">₹12.75L</button>\n'
        '<button class="calc-preset-chip is-selected" data-value="1500000" type="button">₹15L</button>\n'
        '<button class="calc-preset-chip" data-value="2400000" type="button">₹24L</button>\n'
        '</div>\n'
        '<input aria-label="Gross Annual Income Slider" id="annual-salary"',
        1,
    )
    s = s.replace('<div class="calc-result-disclaimer">', build_actions_row_html() + '\n<div class="calc-result-disclaimer">', 1)

    # Fix SSR FY24-25 stale numbers -> FY 2026-27 verified numbers (97,500 vs 1,40,400, saves 42,900)
    s = s.replace('id="res-new-tax" style="color:var(--accent);">₹1,32,600</span>', 'id="res-new-tax" style="color:var(--brand-accent);">₹97,500</span>', 1)
    s = s.replace('id="res-old-tax" style="color:var(--accent);">₹1,37,800</span>', 'id="res-old-tax" style="color:var(--brand-secondary);">₹1,40,400</span>', 1)
    s = s.replace('id="res-diff" style="color:var(--accent); font-size:1.15rem;">New Regime saves ₹5,200</span>', 'id="res-diff" style="color:var(--brand-accent); font-size:1.1rem;">New Regime saves ₹42,900</span>', 1)
    s = s.replace('stroke-dasharray="49 51"', 'stroke-dasharray="41 59"', 1)
    s = s.replace('New: 49%', 'New: 41%', 1)
    s = s.replace('Old: 51%', 'Old: 59%', 1)

    # Clarify Sec 80CCD(2) 14% New Regime vs 10% Old Regime private sector
    s = s.replace(
        "Employer contributions to NPS (up to 14% of Basic + DA) can be claimed as a deduction under <strong>both the Old and New Tax Regimes</strong>.",
        "Employer contributions to NPS under Section 80CCD(2) are deductible up to <strong>14% of Basic + DA under the New Tax Regime</strong> (for both government and private-sector employees following Finance (No. 2) Act, 2024) and up to <strong>10% for private-sector employees (14% for government) under the Old Tax Regime</strong>.",
        1,
    )
    s = s.replace(
        "(up to 14% of Basic Salary + DA for government employees and up to 14% for corporate employees) remain fully deductible under both the New and Old Tax Regimes.",
        "(up to 14% of Basic + DA under the New Regime for all eligible employees, and 10% for private-sector / 14% for government employees under the Old Regime) remain deductible under both tax systems.",
        1,
    )
    for bad in ("Step 1: ", "Phase 2: ", "Stage 3: ", "Phase 4: ", "Stage 5: "):
        s = s.replace(bad, "")

    check_and_save(fn, s)
    print("Updated income-tax-calculator.html")


def upgrade_in_hand_salary():
    fn = "in-hand-salary-calculator.html"
    s = open(fn, encoding="utf-8").read()
    s = update_cookie_copy(s)
    s = move_sources_inside_main(s)

    s = s.replace('<div class="calc-hero" style="margin-bottom:2rem;">', '<div class="calc-hero calc-hero--compact" style="margin-bottom:2rem;">', 1)
    s = s.replace('id="res-sal-monthly" style="font-size:1.9rem; font-weight:800; color:var(--accent);">₹76,450</span>', 'id="res-sal-monthly" class="result-val highlight" style="font-weight:700;">₹80,904</span>', 1)
    s = s.replace('id="res-sal-gross" style="font-weight:700; color:var(--text-primary);">₹10,48,000</span>', 'id="res-sal-gross" style="font-weight:700; color:var(--text-primary);">₹10,26,046</span>', 1)
    s = s.replace('id="res-sal-epf" style="font-weight:700; color:var(--text-primary);">₹1,15,200</span>', 'id="res-sal-epf" style="font-weight:700; color:var(--text-primary);">₹1,05,600</span>', 1)
    s = s.replace('id="res-sal-tax" style="font-weight:700; color:#dc2626;">₹55,000</span>', 'id="res-sal-tax" style="font-weight:700; color:var(--status-error-fg);">₹0</span>', 1)
    s = s.replace(
        '<div style="background:#ECF7F2; border-radius:6px; padding:0.75rem; font-size:0.85rem; color:#005236; text-align:center;">',
        '<div class="callout-box callout-box--success" style="margin:12px 0 0; padding:0.75rem; font-size:0.85rem; text-align:center;">',
        1,
    )

    # Clarify EPF uncapped 12% Basic vs Rs 1,800 statutory cap table note
    s = s.replace(
        "Assuming Basic Salary at 40% of CTC, standard EPF capped at ₹1,800/month each side (or 12% of Basic)",
        "Assuming Basic Salary at 40% of CTC, the illustrative comparison table below shows statutory-cap EPF (₹1,800/month each side), whereas the interactive calculator above models full 12% of Basic EPF contributions",
        1,
    )

    # Add input clamping inside calculate()
    s = s.replace(
        "const ctc = parseFloat(ctcInput.value) || 0;\n      const bonus = parseFloat(bonusInput.value) || 0;",
        "const ctc = Math.min(20000000, Math.max(100000, parseFloat(ctcInput.value) || 100000));\n      const bonus = Math.min(ctc * 0.5, Math.max(0, parseFloat(bonusInput.value) || 0));",
        1,
    )

    check_and_save(fn, s)
    print("Updated in-hand-salary-calculator.html")


def upgrade_remaining_switchers_and_minor_calcs():
    # 1. Upgrade remaining 4 .calc-switcher-bar pages to .calc-switcher-shell
    remaining_switchers = {
        "goal.html": "/goal",
        "sgb-calculator.html": "/sgb-calculator",
        "cumulative-fd-calculator.html": "/cumulative-fd-calculator",
        "ppf-calculator.html": "/ppf-calculator",
    }
    for fn, href in remaining_switchers.items():
        s = open(fn, encoding="utf-8").read()
        s = update_cookie_copy(s)
        s = move_sources_inside_main(s)
        s = s.replace('<div class="calc-hero has-overlap">', '<div class="calc-hero has-overlap calc-hero--compact">', 1)
        s = re.sub(
            r'<div class="calc-switcher-wrapper">\s*<nav[^>]+class="calc-switcher-bar"[^>]*>.*?</nav>\s*</div>',
            build_switcher_html(href),
            s,
            count=1,
            flags=re.DOTALL,
        )
        if fn == "goal.html":
            s = s.replace('id="res-monthly-sip" style="color:var(--accent);">₹19,820</span>', 'id="res-monthly-sip" style="color:var(--brand-accent);">₹19,819</span>', 1)
            s = s.replace('id="res-invested">₹35,67,600</span>', 'id="res-invested">₹35,67,385</span>', 1)
            s = s.replace('id="res-returns" style="color:var(--accent);">₹64,32,400</span>', 'id="res-returns" style="color:var(--brand-secondary);">₹64,32,615</span>', 1)
        if fn == "sgb-calculator.html":
            s = s.replace('id="res-sgb-xirr" style="color:var(--accent);">10.34% p.a.</span>', 'id="res-sgb-xirr" style="color:var(--brand-secondary);">9.95% p.a.</span>', 1)
            s = s.replace('id="res-sgb-vs" style="font-size:0.94rem;">--</span>', 'id="res-sgb-vs" style="font-size:0.94rem;">SGB leads ETF by ₹54,672 | Physical by ₹70,019</span>', 1)
        check_and_save(fn, s)
        print(f"Updated switcher & polish: {fn}")

    # 2. Compact cookie copy & fix dark-mode callout boxes + minor SSR on secondary dedicated calculators
    sec_calcs = [
        "8th-pay-commission-salary-calculator-fitment-factor.html",
        "cagr-calculator.html",
        "compound-interest-calculator.html",
        "gratuity-calculator.html",
        "gst-calculator.html",
        "hra-calculator.html",
        "inflation-calculator.html",
        "nps-calculator.html",
        "recurring-deposit-rd-calculator-guide-india.html",
        "salary-hike-calculator.html",
        "simple-interest-calculator.html",
        "stock-average-calculator-guide-india.html",
    ]
    for fn in sec_calcs:
        s = open(fn, encoding="utf-8").read()
        s = update_cookie_copy(s)
        s = move_sources_inside_main(s)
        s = s.replace('<div class="calc-hero" style="margin-bottom:2rem;">', '<div class="calc-hero calc-hero--compact" style="margin-bottom:2rem;">', 1)
        s = s.replace('<div class="calc-hero">', '<div class="calc-hero calc-hero--compact">', 1)
        s = s.replace(
            '<div style="background:#ECF7F2; border-radius:6px; padding:0.75rem; font-size:0.85rem; color:#005236; text-align:center;">',
            '<div class="callout-box callout-box--success" style="margin:12px 0 0; padding:0.75rem; font-size:0.85rem; text-align:center;">',
        )
        if fn == "nps-calculator.html":
            # Fix ₹1,13,96,000 vs ₹1,13,96,627 minor rounding diff + ₹68,38,000 vs ₹68,37,976 + ₹22,793
            s = s.replace("₹1,13,96,000", "₹1,13,96,627").replace("₹68,38,000", "₹68,37,976")
        if fn == "recurring-deposit-rd-calculator-guide-india.html":
            s = s.replace("₹3,56,830", "₹3,56,829")
        if fn == "salary-hike-calculator.html":
            s = s.replace("₹98,570/month", "₹98,571/month")
        check_and_save(fn, s)
        print(f"Updated secondary calculator: {fn}")


def main():
    upgrade_epf()
    upgrade_swp()
    upgrade_emi()
    upgrade_income_tax()
    upgrade_in_hand_salary()
    upgrade_remaining_switchers_and_minor_calcs()


if __name__ == "__main__":
    main()
