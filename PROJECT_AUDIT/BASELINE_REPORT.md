# PHASE 0 BASELINE REPORT — Calculatorship

**Date:** 2026-11-29  
**Repository:** `https://github.com/Tejas-2008-16/calculatorship.git`  
**Live URL:** `https://www.calculatorship.in/`  
**Active Branch:** `research-rewrite`  
**Commit Hash:** `edd919066a0a93a568ef886e64a4e60eaf586ebc`  

---

## 1. Safety & Backup Verification

- **Files Modified in Phase 0:** None (0 files edited or deleted).
- **Production Deployment:** Untouched.
- **Full Backup Archive:** `C:\Users\ravin\.gemini\antigravity\brain\7160004a-d8e9-4484-970c-85d259418c48\scratch\calculatorship_backup_edd9190.zip` (12,374,126 bytes, 887 files).
- **Git Note:** `git` CLI is not available on PATH in this environment. Branch and commit state were verified directly from `.git/HEAD`, `.git/refs/heads/research-rewrite`, and `.git/logs/HEAD`. Existing local branches in `.git/refs/heads/`: `main`, `research-rewrite`, `seo-inventory-overhaul-backup`, `seo-trust-overhaul`, `work-seo-audit`.

---

## 2. Baseline Functional & Technical Measurements

### 2.1 Calculator Unit Tests (`node tests/calculators.test.js`)
- **Result:** **54 / 54 PASSED** (0 failures, 0 tolerance violations).
- Covers SIP, Step-Up SIP, Lumpsum, Goal SIP, PPF, EPF, NPS, SWP, Cumulative/Non-Cumulative FD, RD, SGB (Primary & Secondary), EMI & Prepayment, In-Hand Salary, Salary Hike, HRA, Gratuity, GST, Stock Average, Compound/Simple Interest, CAGR, 50-30-20 Budget, 8th CPC, and FY 2026-27 New Tax Regime + Marginal Relief.

### 2.2 Site Audit Suite (`python tests/site_audit_suite.py`)
- **Total audited pages:** 149 (excluding utility/policy subset)
- **Average score:** 98.21
- **Thin pages flagged:** 11
- **AI-pattern flags:** 17 flags across 10 pages
- **Duplicate titles / descriptions:** 0 / 0
- **Missing AdSense script / GSC / GA4:** 0 / 0 / 0

### 2.3 HTML, Metadata, Schema & Link Integrity (All 155 HTML Files)
- **Missing `<link rel="canonical">`:** 0
- **Missing `<meta name="description">`:** 0
- **Noindex pages:** `404.html` (`noindex, follow`)
- **Pages with < 300 visible words:** 0
- **Empty ID containers:** Mostly `#reading-progress` / `#readProgress` and calculator SVG `<circle>` elements; `blog.html` and `calculators.html` contain static HTML cards (not dependent on `search-index.json` for initial render).
- **Broken internal links:** 1 (`salary-hike-calculator.html` -> `/apple-touch-icon.png`)
- **Broken local images:** 0
- **Structured data (`application/ld+json`):** 154 `BreadcrumbList`, 139 `Article`, 125 `FAQPage`, 23 `WebApplication`, 8 `CollectionPage`, 6 `WebPage`, 1 `AboutPage`, 1 `Person`, 1 `ContactPage`, 1 `WebSite`.

### 2.4 Sitemap, Robots & Redirects
- `sitemap.xml`: 154 URLs (matches all 154 indexable HTML files; excludes `404.html`). All 154 entries have `lastmod: 2026-11-26`.
- `vercel.json`: `cleanUrls: true`, `trailingSlash: false`, 6 header rules, 294 redirects.
- `_redirects`: 293 active rules.

---

## 3. Live Website Comparison (`https://www.calculatorship.in/`)

| Endpoint | Live HTTP Status | Observations vs Repository |
|---|---|---|
| `https://www.calculatorship.in/` | `200 OK` | Served via `cloudflare` + `x-vercel-cache: HIT`; `strict-transport-security` and `content-security-policy-report-only` headers present. |
| `http://calculatorship.in/` | `308 Permanent Redirect` | Redirects to `https://calculatorship.in/`, which then `308` redirects to `https://www.calculatorship.in/` (2-hop chain). |
| `https://www.calculatorship.in/robots.txt` | `200 OK` (2,676 B) | **Differs from repo (1,116 B):** Cloudflare prepends a Managed Content block disallowing AI training crawlers (`GPTBot`, `ClaudeBot`, `Google-Extended`, `CCBot`, etc.). `Googlebot`, `Mediapartners-Google`, `AdsBot-Google`, and `Bingbot` are allowed. |
| `https://www.calculatorship.in/ads.txt` | `200 OK` (60 B) | Matches repo: `google.com, pub-7598871729388798, DIRECT, f08c47fec0942fa0`. |
| `https://www.calculatorship.in/sitemap.xml` | `200 OK` | `application/xml`, matches repo. |

---

## 4. Phase 0 Completion Gate

Phase 0 inspection is complete. No repository files have been altered and production has not been modified.  
**Awaiting owner review of this Baseline Report before proceeding to Phase 1.**
