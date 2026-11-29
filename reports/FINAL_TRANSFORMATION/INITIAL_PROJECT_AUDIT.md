# Initial Project Audit

**Date:** 29 November 2026  
**Scope:** Complete pre-transformation and local-state baseline across `c:\Users\ravin\OneDrive\Desktop\50 websites\calculatorship`.

---

## 1. Repository & Page Inventory
- **Total HTML Files:** `155` (`109` Article/Guide, `28` Calculator, `9` Trust/Policy, `8` Hub/Index, `1` Utility `404.html`).
- **Core Assets:** `style.css`, `theme.js`, `calculator.js`, `/fonts/inter.woff2`, `logo-light.svg`, `favicon.svg`, `favicon.ico`, `og-image.webp`, `6` SVG diagrams in `diagrams/`.
- **Routing & Config:** `vercel.json` (`"cleanUrls": true`, `294` `301` redirects), `sitemap.xml` (`154` URLs), `robots.txt`, `ads.txt`.

## 2. Historical Issues Identified & Resolved Across Phases 11–12.1
1. **Live Production Drift:** Live `calculatorship.in` still serves an older `v=6.0` build (where `/fonts/inter.woff2` and `/guides/*` return `404`), causing `169` of `306` GSC page rows to appear as `.html` or legacy consolidated variants.
2. **Dividend TDS Threshold (`dividend-income-tax-india-guide.html`):** Outdated `₹5,000` threshold and `FY 2024-25` label resolved to `₹10,000` (Finance Act, 2025 w.e.f. 1 April 2025) and `FY 2026-27`, including `twitter:description` (Line 145).
3. **Duplicate `Article` JSON-LD Blocks (6 Guides):** Copy-pasted `/80c-deductions-guide` schemas and duplicate `@graph` blocks consolidated into one valid `@graph` per page.
4. **Package Hygiene (`MANUAL_UPLOAD_READY/`):** Excluded `4` backup/audit/source-only files (`advertising-backup/original-adsense/manifest.json`, `audit/baseline-snippets.json`, `style.src.css`, `theme.src.js`).

## 3. Remaining Risks
- Live production remains on the older build until the owner manually uploads `MANUAL_UPLOAD_READY/`.
- Editorial/CA/author items in `REVIEW.md` and `OWNER_TODO.md` require owner review.
