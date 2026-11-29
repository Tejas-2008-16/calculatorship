# Phase 12 Preflight and Baseline Report

**Date:** 29 November 2026  
**Project:** Calculatorship (`https://www.calculatorship.in/`)  
**Workspace:** `c:\Users\ravin\OneDrive\Desktop\50 websites\calculatorship`

---

## 1. Environment & Toolchain Preflight

| Check | Status | Notes |
|---|---|---|
| Local HTML pages | 155 `.html` files | Preserved `v=8.0` "Ledger & Treasury Daylight" design system |
| `git`, `gh`, `vercel`, `lighthouse` CLIs | Not installed on `PATH` | All git/deploy actions strictly prohibited in Phase 12 |
| `node` & `python` | Available | `node tests/calculators.test.js`, `python tests/test_redirects.py` verified |
| Production deployment status | Live site still on older build (`v=6.0`) | Verified in `PROJECT_AUDIT/PRODUCTION_DEPLOYMENT_VERIFICATION.md` (`/guides/*` & `/fonts/inter.woff2` return `404` on live until manual upload) |

---

## 2. Google Search Console Export Baseline

- **Export File:** `C:\Users\ravin\Downloads\https___www.calculatorship.in_-Performance-on-Search-2026-11-26.zip`
- **Filters:** `Search type: Web (text-based)` | `Date: Last 12 months`
- **Observed Active Date Window (`Chart.csv`):** `2026-07-31` to `2026-11-24` (**112 days**)
- **Totals (`Chart.csv`):**
  - **Total Clicks:** `102`
  - **Total Impressions:** `17,896`
  - **Average CTR:** `0.57%`
  - **Weighted Average Position:** `43.75`

### Device Breakdown (`Devices.csv`)
| Device | Clicks | Impressions | CTR | Avg Position |
|---|---:|---:|---:|---:|
| Desktop | 51 | 11,863 | 0.43% | 50.72 |
| Mobile | 51 | 5,964 | 0.86% | 29.99 |
| Tablet | 0 | 69 | 0.00% | 34.70 |

### Top 5 Countries (`Countries.csv`)
| Country | Clicks | Impressions | CTR | Avg Position |
|---|---:|---:|---:|---:|
| India | 100 | 15,570 | 0.64% | 45.23 |
| United States | 2 | 781 | 0.26% | 16.00 |
| Brazil | 0 | 281 | 0.00% | 52.91 |
| United Kingdom | 0 | 97 | 0.00% | 44.27 |
| United Arab Emirates | 0 | 85 | 0.00% | 32.93 |

### Search Appearance (`Search appearance.csv`)
- `Translated results`: `0` clicks, `26` impressions, `0%` CTR, position `9.27`.

---

## 3. Baseline Code & Link Checks (Pre-Phase 12C)

- `node tests/calculators.test.js`: 54/54 (later 55/55) mathematical reference checks passing.
- `python tests/test_redirects.py`: 293 `301` redirect rules + 154 `sitemap.xml` canonical URLs passing.
- `check_links_imgs.py`: `0` broken internal links, `0` broken local images.
- **Key Baseline Discovery:** Live production serves `.html` URLs and legacy slugs, explaining why `169` of `306` rows in GSC `Pages.csv` are `.html` or legacy consolidated variants already mapped in `vercel.json`.
