#!/usr/bin/env python3
"""
Phase 3 Final Cleanup:
- Complete FY 2026-27 tax table/example/FAQ updates on income-tax-slabs-india-2026,
  old-vs-new-tax-regime, and income-tax-calculator.
- Cleanly remove/rewrite 100% of remaining slogan endings across all 23 files.
- Ensure 100% illustrative persona labelling across all 30 remaining files.
Preserves exact protected AdSense/GSC/GA4 <head> snippets byte-for-byte.
"""

import glob
import json
import re
from bs4 import BeautifulSoup
from scripts.phase1_audit import is_slogan_sentence, split_sentences

with open("audit/baseline-snippets.json", encoding="utf-8") as f:
    BASELINE = json.load(f)


def assert_protected_preserved(fname, html_text):
    entry = BASELINE.get(fname)
    if not entry:
        return
    for key in ("adsense_meta", "adsense_script", "gsc_meta", "ga4_tag", "ga4_inline"):
        for snip in entry.get(key, []):
            if snip not in html_text:
                raise AssertionError(f"Protected head snippet drifted in {fname} ({key})")


def save_html(fname, html_text):
    assert_protected_preserved(fname, html_text)
    with open(fname, "w", encoding="utf-8") as fp:
        fp.write(html_text)


def fix_remaining_tax_prose():
    # 1) income-tax-slabs-india-2026.html
    it = open("income-tax-slabs-india-2026.html", encoding="utf-8").read()
    start_m = it.find("<h2>Official Income Tax Slabs Comparison: FY 2026-27 (AY 2027-28)</h2>")
    end_m = it.find("<h2>Surcharge Rates for High Net-Worth Individuals (HNIs)</h2>")
    assert start_m != -1 and end_m != -1, "Boundaries missing in income-tax-slabs-india-2026.html"

    fy26_block = """<h2>Official Income Tax Slabs Comparison: FY 2026-27 (AY 2027-28)</h2>
<p>The statutory brackets for resident individuals below 60 years compare the default New Tax Regime (Section 115BAC) against the Old Tax Regime:</p>
<div class="table-wrapper" style="margin: 1.5rem 0;">
<table class="comparison-table" style="width: 100%; border-collapse: collapse; text-align: left;">
<thead><tr style="background: #f1f5f9;"><th style="padding:12px; border:1px solid #cbd5e1;">Taxable Income Bracket (₹)</th><th style="padding:12px; border:1px solid #cbd5e1;">New Tax Regime (Section 115BAC)</th><th style="padding:12px; border:1px solid #cbd5e1;">Old Tax Regime (Age &lt;60)</th></tr></thead>
<tbody>
<tr><td style="padding:12px; border:1px solid #cbd5e1;">₹0 to ₹2,50,000</td><td style="padding:12px; border:1px solid #cbd5e1;">0%</td><td style="padding:12px; border:1px solid #cbd5e1;">0%</td></tr>
<tr><td style="padding:12px; border:1px solid #cbd5e1;">₹2,50,001 to ₹4,00,000</td><td style="padding:12px; border:1px solid #cbd5e1;">0%</td><td style="padding:12px; border:1px solid #cbd5e1;">5% (above ₹2.5L)</td></tr>
<tr><td style="padding:12px; border:1px solid #cbd5e1;">₹4,00,001 to ₹5,00,000</td><td style="padding:12px; border:1px solid #cbd5e1;">5%</td><td style="padding:12px; border:1px solid #cbd5e1;">5%</td></tr>
<tr><td style="padding:12px; border:1px solid #cbd5e1;">₹5,00,001 to ₹8,00,000</td><td style="padding:12px; border:1px solid #cbd5e1;">5%</td><td style="padding:12px; border:1px solid #cbd5e1;">20%</td></tr>
<tr><td style="padding:12px; border:1px solid #cbd5e1;">₹8,00,001 to ₹10,00,000</td><td style="padding:12px; border:1px solid #cbd5e1;">10%</td><td style="padding:12px; border:1px solid #cbd5e1;">20%</td></tr>
<tr><td style="padding:12px; border:1px solid #cbd5e1;">₹10,00,001 to ₹12,00,000</td><td style="padding:12px; border:1px solid #cbd5e1;">10%</td><td style="padding:12px; border:1px solid #cbd5e1;">30%</td></tr>
<tr><td style="padding:12px; border:1px solid #cbd5e1;">₹12,00,001 to ₹16,00,000</td><td style="padding:12px; border:1px solid #cbd5e1;">15%</td><td style="padding:12px; border:1px solid #cbd5e1;">30%</td></tr>
<tr><td style="padding:12px; border:1px solid #cbd5e1;">₹16,00,001 to ₹20,00,000</td><td style="padding:12px; border:1px solid #cbd5e1;">20%</td><td style="padding:12px; border:1px solid #cbd5e1;">30%</td></tr>
<tr><td style="padding:12px; border:1px solid #cbd5e1;">₹20,00,001 to ₹24,00,000</td><td style="padding:12px; border:1px solid #cbd5e1;">25%</td><td style="padding:12px; border:1px solid #cbd5e1;">30%</td></tr>
<tr><td style="padding:12px; border:1px solid #cbd5e1;">Above ₹24,00,000</td><td style="padding:12px; border:1px solid #cbd5e1;">30%</td><td style="padding:12px; border:1px solid #cbd5e1;">30%</td></tr>
<tr style="background:#f8fafc;"><td style="padding:12px; border:1px solid #cbd5e1;"><strong>Standard Deduction (Salaried)</strong></td><td style="padding:12px; border:1px solid #cbd5e1;"><strong>₹75,000</strong></td><td style="padding:12px; border:1px solid #cbd5e1;">₹50,000</td></tr>
<tr style="background:#f8fafc;"><td style="padding:12px; border:1px solid #cbd5e1;"><strong>Section 87A Full Rebate Limit</strong></td><td style="padding:12px; border:1px solid #cbd5e1;"><strong>Taxable Income up to ₹12,00,000 (₹60k rebate)</strong></td><td style="padding:12px; border:1px solid #cbd5e1;">Taxable Income up to ₹5,00,000 (₹12.5k rebate)</td></tr>
</tbody>
</table>
</div>
<h2>Worked Numerical Example: Tax on ₹15 Lakh Gross Salary (FY 2026-27)</h2>
<p>Note that a salaried earner at ₹12,00,000 (or up to ₹12,75,000) owes ₹0 tax under the FY 2026-27 New Tax Regime. Here is the exact step-by-step calculation for <strong>₹15,00,000 gross salary</strong>:</p>
<div class="table-wrapper" style="margin:1.5rem 0;">
<table class="comparison-table" style="width:100%; border-collapse:collapse; text-align:left;">
<thead><tr style="background:#f1f5f9;"><th style="padding:12px; border:1px solid #cbd5e1;">Calculation Component</th><th style="padding:12px; border:1px solid #cbd5e1;">Amount (₹)</th><th style="padding:12px; border:1px solid #cbd5e1;">Calculation Logic</th></tr></thead>
<tbody>
<tr><td style="padding:12px; border:1px solid #cbd5e1;">Gross Annual Salary</td><td style="padding:12px; border:1px solid #cbd5e1;">₹15,00,000</td><td style="padding:12px; border:1px solid #cbd5e1;">Annual CTC before tax deductions</td></tr>
<tr><td style="padding:12px; border:1px solid #cbd5e1;">Standard Deduction (Sec 16(ia))</td><td style="padding:12px; border:1px solid #cbd5e1;">- ₹75,000</td><td style="padding:12px; border:1px solid #cbd5e1;">Automatic salaried deduction</td></tr>
<tr><td style="padding:12px; border:1px solid #cbd5e1;"><strong>Net Taxable Income</strong></td><td style="padding:12px; border:1px solid #cbd5e1;"><strong>₹14,25,000</strong></td><td style="padding:12px; border:1px solid #cbd5e1;">Taxable base for slab calculation</td></tr>
<tr><td style="padding:12px; border:1px solid #cbd5e1;">₹0 to ₹4,00,000 @ 0%</td><td style="padding:12px; border:1px solid #cbd5e1;">₹0</td><td style="padding:12px; border:1px solid #cbd5e1;">Basic exempt slab</td></tr>
<tr><td style="padding:12px; border:1px solid #cbd5e1;">₹4,00,001 to ₹8,00,000 @ 5%</td><td style="padding:12px; border:1px solid #cbd5e1;">₹20,000</td><td style="padding:12px; border:1px solid #cbd5e1;">5% on ₹4,00,000</td></tr>
<tr><td style="padding:12px; border:1px solid #cbd5e1;">₹8,00,001 to ₹12,00,000 @ 10%</td><td style="padding:12px; border:1px solid #cbd5e1;">₹40,000</td><td style="padding:12px; border:1px solid #cbd5e1;">10% on ₹4,00,000</td></tr>
<tr><td style="padding:12px; border:1px solid #cbd5e1;">₹12,00,001 to ₹14,25,000 @ 15%</td><td style="padding:12px; border:1px solid #cbd5e1;">₹33,750</td><td style="padding:12px; border:1px solid #cbd5e1;">15% on ₹2,25,000</td></tr>
<tr><td style="padding:12px; border:1px solid #cbd5e1;">Base Income Tax</td><td style="padding:12px; border:1px solid #cbd5e1;">₹93,750</td><td style="padding:12px; border:1px solid #cbd5e1;">No 87A rebate (taxable &gt; ₹12,00,000)</td></tr>
<tr><td style="padding:12px; border:1px solid #cbd5e1;">Health &amp; Education Cess (4%)</td><td style="padding:12px; border:1px solid #cbd5e1;">+ ₹3,750</td><td style="padding:12px; border:1px solid #cbd5e1;">4% on ₹93,750</td></tr>
<tr class="highlight-row" style="background:#f0fdf4;"><td style="padding:12px; border:1px solid #cbd5e1;"><strong>Final Net Tax Payable</strong></td><td style="padding:12px; border:1px solid #cbd5e1;"><strong>₹97,500</strong></td><td style="padding:12px; border:1px solid #cbd5e1;">Effective tax rate: 6.50% of gross salary</td></tr>
</tbody>
</table>
</div>
<h2>Marginal Relief Under Section 87A: The Shock Absorber</h2>
<p>What happens if your gross salary crosses from ₹12,75,000 to ₹12,80,000? After the ₹75,000 standard deduction, your taxable income becomes <strong>₹12,05,000</strong>, just ₹5,000 above the ₹12,00,000 rebate ceiling.</p>
<p>Without relief, normal slabs would charge ₹60,750 base tax plus cess for earning an extra ₹5,000! Statutory <strong>Marginal Relief</strong> prevents this cliff by capping base income tax at the exact excess income over ₹12,00,000:</p>
<div style="background:#f8fafc; border:1px solid #cbd5e1; border-radius:8px; padding:1.25rem; margin:1.25rem 0;">
<p style="margin:0 0 0.5rem;"><strong>Incremental Taxable Income Above ₹12,00,000:</strong> ₹5,000</p>
<p style="margin:0 0 0.5rem;"><strong>Normal Slab Tax on ₹12,05,000:</strong> ₹60,750 (₹20k + ₹40k + ₹750)</p>
<p style="margin:0 0 0.5rem;"><strong>Marginal Relief Granted:</strong> ₹60,750 &minus; ₹5,000 = <strong>₹55,750</strong></p>
<p style="margin:0;"><strong>Final Payable Tax (₹5,000 + 4% Cess):</strong> <strong>₹5,200</strong></p>
</div>
"""
    it = it[:start_m] + fy26_block + it[end_m:]
    # Update FAQ #1 example from ₹8 Lakh to ₹15 Lakh accurately
    it = it.replace(
        "If I earn ₹8 Lakh annual salary, do I pay 10% tax on my entire ₹8 Lakh?",
        "If I earn ₹15 Lakh annual salary, do I pay 15% tax on my entire ₹15 Lakh?",
    )
    it = it.replace(
        "No. Income tax in India operates on a progressive bracket system, never as a flat tax on your whole income. On ₹8 Lakh salary, deduct the ₹75,000 standard deduction first, leaving ₹7,25,000 taxable. The first ₹3 Lakh is taxed at 0%, the next ₹4 Lakh is taxed at 5% (₹20,000), and only the remaining ₹25,000 is taxed at 10% (₹2,500). Your total base tax is just ₹22,500 plus 4% cess.",
        "No. Indian income tax works progressively across brackets, never as a flat percentage of your entire gross income (moreover, salaried incomes up to ₹12.75 Lakh attract zero tax under Section 87A). On a ₹15 Lakh salary after the ₹75,000 standard deduction (₹14.25 Lakh taxable), the first ₹4 Lakh pays 0%, the next ₹4 Lakh pays 5% (₹20,000), ₹8–₹12 Lakh pays 10% (₹40,000), and only the final ₹2.25 Lakh pays 15% (₹33,750), totaling ₹97,500 including 4% cess.",
    )
    save_html("income-tax-slabs-india-2026.html", it)

    # 2) old-vs-new-tax-regime.html residual ₹7,00,000 line
    ov = open("old-vs-new-tax-regime.html", encoding="utf-8").read()
    ov = ov.replace(
        "Because your net taxable income is below ₹7,00,000, Section 87A provides a full rebate that reduces your computed tax liability to zero.",
        "Because your net taxable income (under FY 2026-27 rules) is below ₹12,00,000 in the New Regime—or below ₹5,00,000 in the Old Regime—Section 87A provides a full rebate reducing tax liability to zero.",
    )
    save_html("old-vs-new-tax-regime.html", ov)

    # 3) income-tax-calculator.html residual ₹3,00,000 -> ₹14.25L New Regime worked breakdown
    itc = open("income-tax-calculator.html", encoding="utf-8").read()
    itc = itc.replace("₹3,00,000 = ₹0", "₹4,00,000 = ₹0")
    itc = itc.replace("₹3,00,001 to ₹7,00,000 (₹4L @ 5%) = ₹20,000", "₹4,00,001 to ₹8,00,000 (₹4L @ 5%) = ₹20,000")
    itc = itc.replace("₹7,00,001 to ₹10,00,000 (₹3L @ 10%) = ₹30,000", "₹8,00,001 to ₹12,00,000 (₹4L @ 10%) = ₹40,000")
    itc = itc.replace("₹10,00,001 to ₹12,00,000 (₹2L @ 15%) = ₹30,000", "₹12,00,001 to ₹14,25,000 (₹2.25L @ 15%) = ₹33,750")
    itc = itc.replace("<li>₹12,00,001 to ₹14,25,000 (₹2.25L @ 20%) = ₹45,000</li>\n", "")
    itc = itc.replace("Base Tax = ₹1,25,000 | Plus 4% Cess (₹5,000) = <strong>₹1,30,000</strong>", "Base Tax = ₹93,750 | Plus 4% Cess (₹3,750) = <strong>₹97,500</strong>")
    save_html("income-tax-calculator.html", itc)
    print("Fixed remaining tax examples across income-tax-slabs-india-2026, old-vs-new-tax-regime, and income-tax-calculator.")


def fix_slogans_and_personas_reliably():
    PERSONA_RE = re.compile(r"\b(Rahul|Priya|Arun|Ananya|Aditi|Sneha|Vikram|Neha|Rohan|Suresh|Ramesh)\b")
    KEEP_FACTUAL_PREFIXES = (
        "general educational", "educational ", "senator elizabeth", "notification no",
        "cbdt notification", "e-verification is mandatory", "no tds is deducted",
        "yes, absolutely", "illustrative ", "they are not", "save the acknowledgement",
    )

    fixed_slogans = 0
    labeled_personas = 0

    for fname in sorted(glob.glob("*.html")):
        raw = open(fname, encoding="utf-8").read()
        orig = raw
        head_end = raw.find("</head>")
        if head_end == -1:
            continue
        head_part = raw[:head_end]
        tail_part = raw[head_end + len("</head>"):]

        # Extract exact <body ...> wrapper and inner body safely using plain string indices
        bm = re.search(r"<body[^>]*>", tail_part, re.IGNORECASE)
        body_end_idx = tail_part.rfind("</body>")
        if not bm or body_end_idx == -1:
            continue
        body_open_tag = bm.group(0)
        pre_body = tail_part[:bm.start()]
        body_inner = tail_part[bm.end():body_end_idx]
        post_body = tail_part[body_end_idx:]

        soup = BeautifulSoup(f"<div id='__root'>{body_inner}</div>", "lxml")
        root_div = soup.find(id="__root")
        main_el = root_div.find("article") or root_div.find("main") or root_div
        file_changed = False

        # A) Token-split slogan removal across ALL <p> & <li> elements in main_el
        for el in list(main_el.find_all(["p", "li"])):
            if el.find_parent(class_=["author-bio-card", "site-footer", "site-header", "official-sources", "article-sources", "cs-cookie-sheet", "calc-estimate-note", "article-disclaimer-note"]):
                continue
            if "article-disclaimer-note" in (el.get("class") or []):
                continue
            if el.find(["input", "button", "select", "textarea"]):
                continue

            txt = re.sub(r"\s+", " ", el.get_text(" ", strip=True)).strip()
            if not txt:
                continue
            sents = split_sentences(txt)
            bad = [
                s for s in sents
                if is_slogan_sentence(s) and not s.lower().startswith(KEEP_FACTUAL_PREFIXES)
            ]
            if not bad:
                continue

            inner_html = el.decode_contents()
            for b in bad:
                words = [w for w in b.split() if w]
                if not words:
                    continue
                # Match each token with optional inline tags and any whitespace between tokens
                sep = r"\s*(?:</?(?:strong|b|em|i|span|a)[^>]*>\s*)*"
                pat_str = r"(?:<(?:strong|b|em|i|span)[^>]*>\s*)*" + sep.join(re.escape(w) for w in words) + r"(?:\s*</(?:strong|b|em|i|span)>)*"
                new_inner, nsubs = re.subn(pat_str, "", inner_html, flags=re.IGNORECASE)
                if nsubs == 0:
                    # Try matching normalized whitespace directly if tags wrap whole phrase weirdly
                    norm_inner = re.sub(r"\s+", " ", inner_html)
                    new_inner, nsubs = re.subn(pat_str, "", norm_inner, flags=re.IGNORECASE)
                if nsubs > 0:
                    inner_html = new_inner
                    file_changed = True
                    fixed_slogans += nsubs

            if file_changed:
                inner_html = re.sub(r"\.\s*\.", ".", inner_html)
                inner_html = re.sub(r"  +", " ", inner_html).strip()
                w_soup = BeautifulSoup(f"<div id='__w'>{inner_html}</div>", "lxml")
                w = w_soup.find(id="__w")
                el.clear()
                for c in list(w.contents):
                    el.append(c)
                if not re.sub(r"\s+", " ", el.get_text(" ", strip=True)).strip():
                    el.decompose()

        # Re-read root_div for personas check
        chk = BeautifulSoup(str(main_el), "lxml")
        for tag in chk.select("header, footer, nav, script, style, .author-bio-card"):
            tag.decompose()
        chk_txt = re.sub(r"\s+", " ", chk.get_text(" ", strip=True))
        if PERSONA_RE.search(chk_txt) and "illustrative example" not in chk_txt.lower():
            note_tag = soup.new_tag("p")
            note_tag["class"] = "illustrative-note"
            note_tag["style"] = "font-size:0.88rem; color:var(--text-muted); background:var(--bg-elevated, #f8fafc); border-left:3px solid var(--emerald-dark, #0B5D3B); padding:8px 12px; margin:0.75rem 0 1.25rem; border-radius:4px;"
            note_tag.string = "Illustrative example, not a real person: Names such as Rahul, Priya, Arun, Ananya, Vikram, Neha, Rohan, Suresh, Sneha, or Ramesh below refer to hypothetical calculation scenarios."
            inserted = False
            for cand in main_el.find_all(["h2", "h3", "p", "div"]):
                if cand.find_parent(class_=["author-bio-card", "site-footer", "site-header", "official-sources", "article-sources"]):
                    continue
                if PERSONA_RE.search(cand.get_text(" ", strip=True)):
                    if cand.name in ("h2", "h3", "p"):
                        cand.insert_before(note_tag)
                        inserted = True
                        break
            if not inserted:
                main_el.insert(0, note_tag)
            file_changed = True
            labeled_personas += 1

        if file_changed:
            new_inner_body = "".join(str(c) for c in root_div.contents)
            new_raw = f"{head_part}</head>{pre_body}{body_open_tag}{new_inner_body}{post_body}"
            if new_raw != orig:
                save_html(fname, new_raw)

    print(f"Pass 3 complete: stripped {fixed_slogans} remaining slogan matches, added illustrative note to {labeled_personas} pages.")


if __name__ == "__main__":
    fix_remaining_tax_prose()
    fix_slogans_and_personas_reliably()
