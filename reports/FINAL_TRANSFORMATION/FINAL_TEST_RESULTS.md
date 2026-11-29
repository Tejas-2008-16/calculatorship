# Final Test Results

| Test / Check | Scope | Result |
|---|---|---|
| `node tests/calculators.test.js` | 55 mathematical reference cases across all calculators | **PASS** (`55/55`, `0` tolerance violations) |
| `python tests/test_redirects.py` | `vercel.json` redirects & `sitemap.xml` | **PASS** (`293` `301` rules + `154` sitemap URLs) |
| `final_transformation_audit.py` | All `155` HTML pages (`v=8.0`, AdSense, H1, alt, disclaimer, word count, FY, JSON-LD) | **PASS** (`0` defects across all 13 checks) |
| `final_release_checks.py` | `153` content pages (unique titles/descriptions, `noindex`, placeholders, trust pages) | **PASS** (`0` defects) |
| `check_jsonld_mismatches.py` | All `155` HTML pages | **PASS** (`0` `MEOP_MISMATCH`, `0` duplicate `Article` blocks) |
| `check_links_imgs.py` | All `155` HTML pages | **PASS** (`0` broken internal links, `0` broken local images) |
| `phase12_1_verify_manifest.py` | `MANUAL_UPLOAD_READY/` (`189` files) | **PASS** (`0` missing files, `0` missing canonicals) |
| Chrome DevTools Visual QA | `/`, `/emi-calculator.html`, `/dividend-income-tax-india-guide.html`, `/nifty-50-index-fund-guide-india.html`, `/sovereign-gold-bond-sgb-guide-india.html` | **PASS** (`0` console errors, `0` failed local assets) |
