# Phase 12 Regression and Visual QA Report

## 1. Automated Regression Suite
| Check | Command | Result |
|---|---|---|
| Calculator Math & Formulas | `node tests/calculators.test.js` | **PASS** (55/55 reference test cases, 0 tolerance violations) |
| Redirects & Sitemap | `python tests/test_redirects.py` | **PASS** (293 `301` redirects + 154 `sitemap.xml` URLs) |
| JSON-LD Canonical Match | `check_jsonld_mismatches.py` | **PASS** (0 `MEOP_MISMATCH` across 155 HTML pages) |
| Internal Links & Images | `check_links_imgs.py` | **PASS** (`Broken internal links: 0`, `Broken local images: 0`) |

## 2. Responsive Chrome DevTools QA (Local `127.0.0.1:8765`)
Inspected via Chrome DevTools across desktop (`1440x900`), tablet (`768x1024`), and mobile (`390x844`, `360x800`):

- **`/dividend-income-tax-india-guide.html`:** `200 OK`, `style.css?v=8.0` & `theme.js?v=8.0` & `/fonts/inter.woff2` & `/logo-light.svg` loaded `200`, `0` console errors. Confirmed `₹10,000` TDS threshold (Sections 194 & 194K, FY 2026-27) rendered cleanly across all 4 viewports with no clipping or overlapping nav.
- **`/nifty-50-index-fund-guide-india.html`:** `200 OK`, `0` console errors, updated title `"Nifty 50 Index Fund India: What It Is, TER & SIP Returns"` and sidebar `/lumpsum` link verified at `1440x900` and `390x844`.
- **`/sovereign-gold-bond-sgb-guide-india.html`:** `200 OK`, `0` console errors, sidebar `/sgb-calculator` links verified at `1440x900` and `390x844`.
