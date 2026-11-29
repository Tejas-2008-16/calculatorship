#!/usr/bin/env python3
"""
Phase 7: Exhaustive Automated Integrity, Protected-Snippet Diff & Compliance Suite.
"""

import glob
import json
import os
import re
from bs4 import BeautifulSoup

REQUIRED_FOOTER = ["/privacy", "/terms", "/disclaimer", "/about", "/contact", "/editorial-policy", "/corrections", "/cookies", "/author"]

def main():
    baseline = json.load(open("audit/baseline-snippets.json", encoding="utf-8"))
    all_pages = sorted(set(glob.glob("*.html")) | {p.replace("\\", "/") for p in glob.glob("guides/*.html")})

    failures = []

    # 1) Protected head snippets byte-for-byte verification
    checked_baseline = 0
    for fn in all_pages:
        raw = open(fn, encoding="utf-8").read()
        entry = baseline.get(fn)
        if not entry:
            failures.append(f"MISSING BASELINE ENTRY: {fn}")
            continue
        checked_baseline += 1
        for k in ("adsense_meta", "adsense_script", "gsc_meta", "ga4_tag", "ga4_inline"):
            for snip in entry.get(k, []):
                if snip not in raw:
                    failures.append(f"DRIFT in {fn} [{k}]: expected verbatim `{snip[:80]}`")

    # 2) Sitewide hard rules, AdSense safety, author & contact email checks
    for fn in all_pages:
        raw = open(fn, encoding="utf-8").read()
        lower = raw.lower()
        if "contact@calculatorship.in" in lower:
            failures.append(f"OLD EMAIL in {fn}: contact@calculatorship.in")
        if "3nbf4.com" in lower:
            failures.append(f"ADMAVEN REF in {fn}")
        if "adsbygoogle" in raw.split("</head>")[-1].lower():
            # Allow collapsed empty .ad-container slots ONLY when zero inline display/min-height overrides exist (hidden by style.css)
            body_sec = raw.split("</head>")[-1]
            if re.search(r'<ins[^>]+class=["\'][^"\']*adsbygoogle[^>]+style=["\'][^"\']*(?:display:\s*block|height:\s*\d+)', body_sec, re.I):
                failures.append(f"VISIBLE BODY AD SLOT FOUND in {fn}")
        if "min-height:280px" in raw or "min-height: 280px" in raw:
            failures.append(f"AD RESERVATION min-height:280px in {fn}")

        soup = BeautifulSoup(raw, "lxml")
        if not soup.find("main"):
            failures.append(f"MISSING <main> in {fn}")
        ftr = soup.find("footer", class_="site-footer")
        if not ftr:
            failures.append(f"MISSING <footer> in {fn}")
        elif ftr.find_parent("main"):
            failures.append(f"FOOTER INSIDE <main> in {fn}")
        else:
            f_hrefs = {a["href"] for a in ftr.find_all("a", href=True)}
            for req in REQUIRED_FOOTER:
                if req not in f_hrefs:
                    failures.append(f"MISSING FOOTER LINK {req} in {fn}")

        # Verify Tejas Waghmare never swapped or stripped on guides/calcs
        if fn not in ("404.html",):
            if "Tejas Waghmare" not in raw:
                failures.append(f"MISSING AUTHOR NAME 'Tejas Waghmare' in {fn}")

        # Unlabelled persona check (outside editorial illustrative disclosures / author)
        if fn not in ("author.html", "about.html"):
            body_txt = soup.body.get_text(" ") if soup.body else ""
            for pname in ("Rahul", "Priya", "Arun"):
                if re.search(rf"\b{pname}\b", body_txt) and "illustrative example, not a real person" not in body_txt.lower():
                    failures.append(f"UNLABELLED PERSONA {pname} in {fn}")

    # 3) Check sw.js, style.css, ads.txt, robots.txt, sitemap.xml, search-index.json
    sw = open("sw.js", encoding="utf-8").read()
    if "3nbf4.com" in sw or "importScripts" in sw:
        failures.append("LEGACY ADMAVEN WORKER STILL IN sw.js")

    style_css = open("style.css", encoding="utf-8").read()
    if "min-height:280px" in style_css.replace(" ", ""):
        failures.append("AD RESERVATION STILL IN style.css")

    ads = open("ads.txt", encoding="utf-8").read().strip()
    if ads != "google.com, pub-7598871729388798, DIRECT, f08c47fec0942fa0":
        failures.append(f"INVALID ads.txt: {ads}")

    idx_docs = json.load(open("search-index.json", encoding="utf-8"))
    for doc in idx_docs:
        if doc["url"].endswith(".html"):
            failures.append(f".html IN search-index.json: {doc['url']}")

    # 4) Verify Phase 3 statutory rate guards (FY 2026-27 New Tax Regime & Sec 194A)
    tax_calc = open("income-tax-calculator.html", encoding="utf-8").read()
    if "1200000" not in tax_calc or "2400000" not in tax_calc or "75000" not in tax_calc:
        failures.append("FY 2026-27 slabs check failed in income-tax-calculator.html")

    print(f"=== PHASE 7 VERIFICATION SUMMARY ({len(all_pages)} pages, {checked_baseline} baseline diff-checked) ===")
    if failures:
        print(f"FAILURES ({len(failures)}):")
        for f in failures[:30]:
            print(" -", f)
        raise SystemExit(1)
    else:
        print("PASS: 0 protected snippet diffs, 0 stale emails, 0 AdMaven refs, 0 broken footers/mains, 0 unlabelled personas, 0 ad space reservation.")


if __name__ == "__main__":
    main()
