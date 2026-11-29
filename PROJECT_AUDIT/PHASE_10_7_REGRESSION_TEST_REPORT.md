# PHASE 10.7 — REGRESSION TEST REPORT

**Test Date:** 2026-11-29 (Read-Only Execution)  

| Test Command | Result | Exact Scope & Output |
|---|---|---|
| `node tests/calculators.test.js` | **PASS (54 / 54)** | All 54 reference math & FY 2026-27 tax assertions passed with 0 tolerance violations |
| `python tests/test_redirects.py` | **PASS** | 293 `301` redirect rules resolve in 1 hop to `200` with self-canonicals; 154 `sitemap.xml` URLs verified; 0 broken internal links |
| `scratch/check_links_imgs.py` | **PASS (0 / 0)** | 0 broken internal links and 0 broken local images across all 155 HTML pages |
| `scratch/phase10_7_audit.py` | **PASS** | 0 duplicate titles, 0 duplicate descriptions, 0 H1 count != 1, 0 canonical mismatches, 0 JSON-LD parse errors, 155/155 AdSense script present, valid `sitemap.xml` |
