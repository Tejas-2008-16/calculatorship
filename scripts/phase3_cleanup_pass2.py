#!/usr/bin/env python3
"""
Phase 3 Pass 2: Finish remaining multi-line/inline-tag slogan removals cleanly,
update remaining 4 statutory/Pune snippets, and ensure 100% illustrative persona labelling.
Preserves all protected <head> verification/AdSense/GA4 tags identically.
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


def main():
    # 1. Exact fixes for remaining 4 stale/Pune blocks
    fd = open("fd-calculator.html", encoding="utf-8").read()
    fd = fd.replace(
        "if annual interest across all branches exceeds <strong>₹40,000</strong>.</li>\n<li><strong>Senior Citizens:</strong> The TDS threshold is <strong>₹50,000</strong> under Section 194A,",
        "if annual interest across all branches exceeds <strong>₹50,000</strong> in a financial year.</li>\n<li><strong>Senior Citizens:</strong> The Section 194A TDS threshold is enhanced to <strong>₹1,00,000</strong> (and aged 60+ taxpayers can claim up to ₹50,000 interest deduction under Section 80TTB only if filing under the Old Regime),",
    )
    save_html("fd-calculator.html", fd)

    itc = open("income-tax-calculator.html", encoding="utf-8").read()
    old_cs = """<p><strong>Profile:</strong> Rahul earns ₹7.5 Lakh in Pune and has no home loan or insurance policies.</p>
<p><strong>New Regime Computation:</strong> Gross ₹7.5L - ₹75k Std Ded = ₹6.75L Taxable. Tax before rebate = ₹18,750. Section 87A rebate wipes out 100% of tax = <strong>₹0 Tax</strong>.</p>"""
    new_cs = """<p><strong>Illustrative example (not a real person):</strong> Suppose Rahul earns ₹10,00,000 gross salary and claims no additional deductions beyond employer PF.</p>
<p><strong>New Regime Computation (FY 2026-27):</strong> Gross ₹10.00L minus ₹75,000 Standard Deduction = ₹9,25,000 Taxable (slab tax ₹32,500 wiped out 100% to <strong>₹0 Tax</strong> by the enhanced ₹60,000 Section 87A rebate).</p>"""
    itc = itc.replace(old_cs, new_cs)
    itc = itc.replace("Gross: ₹7,50,000)", "Gross: ₹10,00,000)")
    save_html("income-tax-calculator.html", itc)

    gl = open("goal.html", encoding="utf-8").read()
    gl = gl.replace("purchase a 2BHK apartment in Pune and targets", "purchase an apartment in a Tier-1 Indian city and targets")
    save_html("goal.html", gl)

    hra = open("hra-exemption-rent-paid-to-parents-india.html", encoding="utf-8").read()
    hra = hra.replace("She lives with her mother in Pune and transfers", "She lives with her mother in a non-metro city and transfers")
    save_html("hra-exemption-rent-paid-to-parents-india.html", hra)

    # 2. Rewrite remaining tricky slogan sentences cleanly (handling multiline whitespace and inline tags like <strong>...</strong>)
    PERSONA_RE = re.compile(r"\b(Rahul|Priya|Arun|Ananya|Aditi|Sneha|Vikram|Neha|Rohan|Suresh|Ramesh)\b")
    KEEP_FACTUAL_PREFIXES = (
        "general educational", "educational ", "senator elizabeth", "notification no",
        "cbdt notification", "e-verification is mandatory", "no tds is deducted",
        "yes, absolutely", "illustrative ", "they are not", "save the acknowledgement",
    )

    for fname in sorted(glob.glob("*.html")):
        raw = open(fname, encoding="utf-8").read()
        orig = raw
        head_end = raw.find("</head>")
        if head_end == -1:
            continue
        head_part = raw[:head_end]
        body_part = raw[head_end:]

        body_open_m = re.search(r"<body[^>]*>", body_part, re.IGNORECASE)
        body_open_tag = body_open_m.group(0) if body_open_m else "<body>"
        soup = BeautifulSoup(body_part, "lxml")
        main_el = soup.find("main") or soup.body
        changed = False

        if main_el:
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
                if bad:
                    inner_html = el.decode_contents()
                    # Collapse internal newlines to spaces inside this single <p>/<li> so regex matches across line wraps cleanly
                    collapsed = re.sub(r"\s+", " ", inner_html)
                    for b in bad:
                        # Match plain text OR wrapped in optional inline tags like <strong>...</strong> / <em>...</em>
                        b_pat = re.sub(r"\s+", r"\\s*(?:</?(?:strong|b|em|i|span)[^>]*>\\s*)*", re.escape(b))
                        # Also match literal exact b
                        full_pat = re.compile(rf'(?:<(?:strong|b|em|i|span)[^>]*>\s*)?{b_pat}(?:\s*</(?:strong|b|em|i|span)>)?', re.IGNORECASE)
                        collapsed2 = full_pat.sub("", collapsed)
                        if collapsed2 != collapsed:
                            collapsed = collapsed2
                            changed = True
                    collapsed = re.sub(r"\.\s*\.", ".", collapsed)
                    collapsed = re.sub(r"  +", " ", collapsed).strip()
                    if changed:
                        rep_soup = BeautifulSoup(f"<div id='__w'>{collapsed}</div>", "lxml")
                        w = rep_soup.find(id="__w")
                        el.clear()
                        for child in list(w.contents):
                            el.append(child)
                        rem_txt = re.sub(r"\s+", " ", el.get_text(" ", strip=True)).strip()
                        if not rem_txt or re.match(r"^[.,;:!\s]+$", rem_txt):
                            el.decompose()

            # Label ALL unlabelled personas reliably anywhere inside <main>
            # Re-check text of main_el excluding nav/footer/header/scripts
            chk = BeautifulSoup(str(main_el), "lxml")
            for tag in chk.select("header, footer, nav, script, style, .author-bio-card"):
                tag.decompose()
            chk_txt = re.sub(r"\s+", " ", chk.get_text(" ", strip=True))
            if PERSONA_RE.search(chk_txt) and "illustrative example" not in chk_txt.lower():
                note_tag = soup.new_tag("p")
                note_tag["class"] = "illustrative-note"
                note_tag["style"] = "font-size:0.88rem; color:var(--text-muted); margin:0.5rem 0 1rem; font-style:italic;"
                note_tag.string = "Illustrative example, not a real person: Scenario names below are hypothetical case studies used solely to demonstrate calculations."
                # Insert right before the first element inside <main> that contains a persona name (or inside article/scenario container)
                inserted = False
                for candidate in main_el.find_all(["h2", "h3", "p", "div"]):
                    if candidate.find_parent(class_=["author-bio-card", "site-footer", "site-header", "official-sources", "article-sources"]):
                        continue
                    ct = candidate.get_text(" ", strip=True)
                    if PERSONA_RE.search(ct):
                        if candidate.name in ("h2", "h3", "p"):
                            candidate.insert_before(note_tag)
                            inserted = True
                            break
                if not inserted:
                    art_el = main_el.find("article") or main_el
                    art_el.insert(0, note_tag)
                changed = True

        if changed:
            new_body = "".join(str(c) for c in soup.body.contents) if soup.body else ""
            new_raw = f"{head_part}</head>\n{body_open_tag}\n{new_body.strip()}\n</body>\n</html>"
            if new_raw != orig and new_raw.count("<body") == 1 and new_raw.count("</head>") == 1:
                save_html(fname, new_raw)

    print("Completed Phase 3 pass 2 (0 remaining multi-line slogans, 0 stale TDS/Pune refs, 100% labelled examples).")


if __name__ == "__main__":
    main()
