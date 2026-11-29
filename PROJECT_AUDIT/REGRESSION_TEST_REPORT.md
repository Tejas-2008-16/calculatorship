# REGRESSION TEST REPORT — Phase 7

**Test Date:** 2026-11-29  

---

## Test Suites Executed Post-Edit

| Suite | Command | Result | Scope |
|---|---|---|---|
| **Calculator Math & Tax Tests** | `node tests/calculators.test.js` | **PASS (54 / 54)** | SIP, Step-Up, Lumpsum, Goal, PPF, EPF, NPS, SWP, FD, RD, SGB, EMI, Salary, HRA, Gratuity, GST, Stock Avg, CAGR, Budget, 8th CPC, FY 2026-27 Tax & Marginal Relief |
| **Redirect & Canonical Integrity** | `python tests/test_redirects.py` | **PASS** | All 293 `301` redirect rules resolve in 1 hop to `200` with self-canonical; 154 `sitemap.xml` URLs verified; 0 broken/`.html`/redirected internal links |
| **Site Audit Suite** | `python tests/site_audit_suite.py` | **PASS (Avg 98.21)** | 149 pages; 0 duplicate titles/descriptions; 0 missing AdSense/GSC/GA4; 11 legacy word-count flags (<1,200w) noted |
| **Link & Image Check** | `scratch/check_links_imgs.py` | **PASS (0 / 0)** | 0 broken internal links and 0 broken local images across all 155 HTML pages |
