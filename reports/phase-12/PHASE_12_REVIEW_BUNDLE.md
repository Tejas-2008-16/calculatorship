# Phase 12 — Independent Review Bundle

**Generated:** 29 November 2026  
**Scope:** Strictly read-only independent audit of Phase 12 deliverables, source edits, regression tests, and `MANUAL_UPLOAD_READY/` for `https://www.calculatorship.in/`.  
**Verification Legend:**
- **Independently verified:** Directly inspected in source files, CSVs, ZIP archives, or command outputs during this audit.
- **Reported but not independently verified:** Recorded in Phase 12 reports/logs prior to this audit (e.g., Chrome DevTools visual screenshots/checks run in the earlier subagent session).
- **Unverified:** Not yet tested (e.g., live production HTTP responses post-upload).
- **Requires owner approval:** Release, deployment, legal/editorial sign-off (`REVIEW.md`, `OWNER_TODO.md`).

---

## 1. Executive Summary

Phase 12 analyzed a Google Search Console export, corrected an outdated dividend TDS threshold (`₹5,000` → `₹10,000`) in `dividend-income-tax-india-guide.html`, repaired 6 copy-pasted `Article` JSON-LD blocks, updated metadata/internal links on the Nifty 50 and SGB guides, ran calculator/redirect/link checks, and rebuilt `MANUAL_UPLOAD_READY/` (`193` files).

**Independent Audit Verdict:** **APPROVE AFTER CORRECTIONS**

While core math (`55/55` tests), redirects (`293` `301` rules tested), and body tax/schema fixes are sound, independent inspection uncovered **three concrete defects** that should be corrected before the owner uploads `MANUAL_UPLOAD_READY/`:
1. `dividend-income-tax-india-guide.html` **Line 145** (`twitter:description`) still says `10% TDS above ₹5,000`.
2. Each of the 6 JSON-LD-repaired guides contains **two** `Article` JSON-LD blocks (the first updated to `2026-11-29T02:45:00+05:30`, the second still carrying `2026-11-26` and `&amp;` entities).
3. `MANUAL_UPLOAD_READY/` (`193` files) swept in `12` extra files compared to Phase 11's `182`-file manifest—including backup/audit/source files (`advertising-backup/original-adsense/manifest.json`, `audit/baseline-snippets.json`, `style.src.css`, `theme.src.js`)—and omitted `_redirects`.

---

## 2. GSC Data Reconciliation

**Independently verified** from both ZIP archives in `C:\Users\ravin\Downloads\` and extracted CSVs in `scratch/gsc_export/`:

| Metric | Phase 12 Export (Used in Reports) | Nov 29 Export (Also in Downloads) |
|---|---|---|
| **Exact ZIP Filename** | `https___www.calculatorship.in_-Performance-on-Search-2026-11-26.zip` (18,618 bytes) | `https___www.calculatorship.in_-Performance-on-Search-2026-11-29.zip` (18,444 bytes) |
| **Reporting Date Range (`Chart.csv`)** | `2026-07-31` to `2026-11-24` (**112 days**) | `2026-08-27` to `2026-11-26` (**87 days**) |
| **Total Clicks** | `102` | `67` |
| **Total Impressions** | `17,896` | `18,215` |
| **Average CTR** | `0.57%` | `0.37%` |
| **Weighted Average Position** | `43.75` | `42.89` |
| **Page Rows (`Pages.csv`)** | `306` | `306` |
| **Query Rows (`Queries.csv`)** | `1,000` | `1,000` |

**Discrepancy Explanation:** Both ZIPs were downloaded separately (`26-11-2026 11:28` vs `29-11-2026 02:39`). Phase 12 extracted and analyzed the **Nov 26** ZIP (`112` days, `102` clicks, `17,896` impressions) in `scratch/gsc_export/`. The **Nov 29** ZIP covers a shorter, more recent `87`-day window (`2026-08-27` to `2026-11-26`) with higher impressions (`18,215`) but fewer clicks (`67`). Neither figure was merged into the other in Phase 12 reports (`PHASE_12_PREFLIGHT_AND_BASELINE_REPORT.md`, `PHASE_12_MASTER_REPORT.md`).

---

## 3. Page Priority Assessment

**Independently verified** against `reports/phase-12/PHASE_12_PAGE_PRIORITY_MATRIX.csv` (`306` rows, columns: `gsc_url, path, local_file, redirect_target, clicks, impressions, ctr, avg_position, priority, quality_grade, page_type`):
- **Priority Tiers (`priority` column):** `P0`: `40`, `P1`: `7`, `P2`: `20`, `P3`: `239` (matches `PHASE_12_PAGE_PRIORITY_REPORT.md`).
- **Page Types (`page_type` column):** `Article/Guide`: `225`, `Calculator`: `58`, `Variant/Other`: `23`.
- **URL Variant Note:** `169` of `306` rows in `Pages.csv` represent `.html` or legacy consolidated URLs (reported in `PHASE_12_PAGE_PRIORITY_REPORT.md`) because live production has not yet received the `v=8.0` / `vercel.json` update.

---

## 4. Tax Correction Verification (`dividend-income-tax-india-guide.html`)

- **Previous Wording (reported in `PHASE_12_CONTENT_QUALITY_AUDIT.md`):** `10% TDS above ₹5,000` under Sections 194 and 194K; byline `FY 2024-25 Slab Rates`.
- **Updated Wording (Independently verified in `dividend-income-tax-india-guide.html`):**
  - **L21 (`meta description`) & L27 (`og:description`):** `...10% TDS above ₹10,000 (FY 2025-26+), Form 15G/15H, and ITR rules.`
  - **L91 (FAQ JSON-LD) & L447 (visible FAQ):** `Under Finance Act, 2025 (effective 1 April 2025 / FY 2025-26 onwards), companies and mutual fund AMCs must deduct TDS at 10% under Section 194 (for shares) and Section 194K (for mutual funds) if total dividend paid or credited to an individual resident investor exceeds ₹10,000 in a financial year (up from ₹5,000 earlier).`
  - **L245–L246 (byline):** `Last reviewed: 29 November 2026` | `Sections 194, 194K (₹10,000 TDS Cap), 57(i) &amp; FY 2026-27 Slab Rates`
  - **L252 (lead), L262 (TOC), L276 (Key Takeaways), L311/L317/L329 (table), L338–L342 (Section 3), L425 (Growth vs IDCW table):** All consistently updated to `₹10,000` (with historical note `(₹5,000 prior to Apr 2025)` where applicable; `L368` retains `₹5,000` as an unrelated interest-expense example).
- **Missed Occurrence Found (Independently verified defect):**
  - **L145 (`twitter:description`):** `<meta name="twitter:description" content="Learn how dividend income from Indian stocks and mutual funds is taxed at slab rates, 10% TDS above ₹5,000, Form 15G/15H filing, and ITR reporting rules.">` — **still states `₹5,000`**.
- **Official Source Citations in File (L465–L467):**
  - `https://www.incometax.gov.in`, `https://www.incometaxindia.gov.in`, `https://www.indiabudget.gov.in` (homepage-level citations; Finance Act, 2025 Sections 194 & 194K `₹5,000 → ₹10,000` amendment w.e.f. 1 April 2025 was verified via `search_web` against `incometaxindia.gov.in`, though the article's citation list itself uses root domain URLs rather than deep section links).

---

## 5. Structured Data Verification (All 6 Modified Guides)

**Independently verified** by parsing every `<script type="application/ld+json">` block with Python `json.loads()`:

1. **Valid JSON & Canonical Match:** All 6 files parse with valid JSON syntax, have **0** remaining `80c-deductions-guide` copied `mainEntityOfPage` or `headline` values, and match their own `<link rel="canonical">`:
   - `nifty-50-index-fund-guide-india.html` → `https://www.calculatorship.in/nifty-50-index-fund-guide-india`
   - `sovereign-gold-bond-sgb-guide-india.html` → `https://www.calculatorship.in/sovereign-gold-bond-sgb-guide-india`
   - `what-happens-if-you-miss-sip-payment.html` → `https://www.calculatorship.in/what-happens-if-you-miss-sip-payment`
   - `mutual-fund-categories-guide.html` → `https://www.calculatorship.in/mutual-fund-categories-guide`
   - `fd-vs-mutual-funds-india.html` → `https://www.calculatorship.in/fd-vs-mutual-funds-india`
   - `how-to-start-your-first-sip-step-by-step.html` → `https://www.calculatorship.in/how-to-start-your-first-sip-step-by-step`
2. **Duplicate `Article` Schema Finding (Independently verified):** Each of the 6 files contains **two** `Article` JSON-LD blocks:
   - Block 1 (`@graph`): updated (`dateModified: "2026-11-29T02:45:00+05:30"`, plain `&` in `headline`).
   - Block 2 (standalone): earlier block still present with `dateModified: "2026-11-26"` and HTML entity `&amp;` in `headline`. While valid JSON, consolidating to a single `Article` block per page is cleaner.

---

## 6. Metadata and Internal-Link Verification (Nifty 50 & SGB Guides)

- **`nifty-50-index-fund-guide-india.html` (Independently verified):**
  - **Before (`PHASE_12_METADATA_CHANGELOG.md`):** `<title>Nifty 50 Index Fund Guide (FY 2026-27): Costs & Math</title>`
  - **After (L25, L31, L39):** `Nifty 50 Index Fund India: What It Is, TER &amp; SIP Returns` (aligned to `"nifty 50 index fund"` / `"what is nifty 50 index fund"` informational queries).
  - **Internal Link (L435–L436):** Added `<a href="/lumpsum">Lumpsum</a>` alongside `<a href="/">SIP</a>` in the sidebar CTA card to connect the 907-impression Nifty 50 cluster to the Lumpsum calculator.
- **`sovereign-gold-bond-sgb-guide-india.html` (Independently verified):**
  - **Internal Link (L461–L463):** Added `<a href="/sgb-calculator">SGB returns &amp; 2.5% coupon</a>` and `Open SGB Calculator` button (`href="/sgb-calculator"`) in the sidebar CTA card (replacing generic `/calculators` link).

---

## 7. Regression Test Evidence

| Check | Verification Status | Observed Result |
|---|---|---|
| `node tests/calculators.test.js` | **Independently verified** (post-edit) | `55/55` tests PASSED, 0 tolerance violations |
| `python tests/test_redirects.py` | **Independently verified** (post-edit) | `PASS`: `293` `301` redirect rules + `154` `sitemap.xml` URLs |
| `check_jsonld_mismatches.py` | **Independently verified** (post-edit) | `0` `MEOP_MISMATCH` across 155 HTML pages |
| `check_links_imgs.py` | **Independently verified** (post-edit) | `Broken internal links: 0`, `Broken local images: 0` |
| Chrome DevTools (`127.0.0.1:8765`, `1440x900`, `768x1024`, `390x844`, `360x800`) | **Reported** (`PHASE_12_REGRESSION_AND_VISUAL_QA_REPORT.md` & subagent log; not re-run in this read-only audit) | `0` console errors, `0` failed local asset requests on 3 inspected pages |
| Live Production (`https://www.calculatorship.in/`) | **Unverified** | Not deployed; live site still serves older build (`v=6.0`) |

---

## 8. Manual Upload Package Audit (`MANUAL_UPLOAD_READY/`)

**Independently verified** by walking `MANUAL_UPLOAD_READY/` and comparing against `reports/phase-12/PHASE_12_MANUAL_UPLOAD_MANIFEST.csv` (`193` rows) and `PROJECT_AUDIT/MANUAL_UPLOAD_MANIFEST.csv` (Phase 11 manifest, `182` rows):
- **Actual Disk Count:** `193` files (`0` missing vs Phase 12 manifest, `0` extra vs Phase 12 manifest).
- **Type Breakdown (`PHASE_12_MANUAL_UPLOAD_MANIFEST.csv`):** `html_page`: `155`, `config_or_sitemap`: `12`, `static_asset`: `12` (includes `fonts/inter.woff2`, `style.css`, `theme.js`, `calculator.js`, etc.), `image_or_icon`: `14` (includes `diagrams/*.svg`, `favicon.*`, `logo-light.svg`, `og-image.webp`).
- **Config & Redirects:** `vercel.json` is included (`"cleanUrls": true`, `294` entries in `redirects` array—note that `PHASE_12_TECHNICAL_SEO_REPORT.md` cited `293` from `test_redirects.py`). `sitemap.xml`, `robots.txt`, and `ads.txt` are included.
- **12 Files Present in Phase 12 Package but NOT in Phase 11 Manifest:**
  `advertising-backup/original-adsense/manifest.json`, `advertising/client-service-worker.js`, `advertising/config.js`, `advertising/register.js`, `audit/baseline-snippets.json`, `calculator.js`, `data/rates.json`, `data/site-graph.json`, `llms-full.txt`, `llms.txt`, `style.src.css`, `theme.src.js`.
  - **Risk:** `advertising-backup/original-adsense/manifest.json`, `audit/baseline-snippets.json`, `style.src.css`, and `theme.src.js` are backup/audit/source artifacts and should be excluded from a clean production upload.
- **1 File Present in Phase 11 Manifest but Missing in Phase 12 Package:** `_redirects` (extensionless file skipped by extension-based packager; only needed if hosting on Cloudflare Pages/Netlify instead of Vercel).
- **Files Requiring Owner Review (`Requires owner approval`):** `REVIEW.md` and `OWNER_TODO.md` exist in the repository root and require owner sign-off prior to release.

---

## 9. Remaining Risks and Blockers

1. **Stale `twitter:description` (`₹5,000`)** at `dividend-income-tax-india-guide.html` Line 145.
2. **Duplicate `Article` JSON-LD blocks** on the 6 repaired guide pages (secondary `2026-11-26` block remains).
3. **Unintended backup/source files in `MANUAL_UPLOAD_READY/`** (`advertising-backup/...`, `audit/baseline-snippets.json`, `style.src.css`, `theme.src.js`) + missing `_redirects`.
4. **Production Deployment Gap:** Live `https://www.calculatorship.in/` has not been updated yet; all Phase 11–12 fixes remain local until the owner uploads the cleaned package.

---

## 10. Final Recommendation

**APPROVE AFTER CORRECTIONS**

Before uploading `MANUAL_UPLOAD_READY/` to production:
1. Update `twitter:description` on `dividend-income-tax-india-guide.html` Line 145 from `₹5,000` to `₹10,000 (FY 2025-26+)`.
2. Remove the redundant second `Article` JSON-LD block (or sync its `dateModified` and `&`) on the 6 repaired guides.
3. Exclude `advertising-backup/`, `audit/`, `style.src.css`, and `theme.src.js` from `MANUAL_UPLOAD_READY/` (and restore `_redirects` if non-Vercel hosting is used), then re-verify `PHASE_12_MANUAL_UPLOAD_MANIFEST.csv`.
4. Complete owner review items in `REVIEW.md` and `OWNER_TODO.md` before deploying and requesting GSC re-indexing.
