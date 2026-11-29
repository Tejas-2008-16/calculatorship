# Phase 12.1 Package Verification Report

**Date:** 29 November 2026  
**Package Directory:** `MANUAL_UPLOAD_READY/`  
**Manifest:** [PHASE_12_1_MANUAL_UPLOAD_MANIFEST.csv](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/reports/phase-12/PHASE_12_1_MANUAL_UPLOAD_MANIFEST.csv)

---

## 1. Package Counts & Integrity
- **Total Packaged Files:** `189` (`0` missing vs manifest, `0` extra vs manifest).
- **Type Breakdown:**
  - `html_page`: `155`
  - `config_or_sitemap`: `10` (`vercel.json`, `sitemap.xml`, `robots.txt`, `ads.txt`, `data/rates.json`, `data/site-graph.json`, `llms.txt`, `llms-full.txt`, etc.)
  - `static_asset`: `10` (`style.css`, `theme.js`, `calculator.js`, `fonts/inter.woff2`, `advertising/config.js`, `advertising/register.js`, `advertising/client-service-worker.js`, etc.)
  - `image_or_icon`: `14` (`diagrams/*.svg`, `favicon.svg`, `favicon.ico`, `logo-light.svg`, `og-image.webp`)

## 2. Diff vs Previous Phase 12 Package (`193` → `189` files)
- **Added (`0`):** None.
- **Removed (`4` dev/backup/audit-only files, verified 0 production references):**
  1. `advertising-backup/original-adsense/manifest.json`
  2. `audit/baseline-snippets.json`
  3. `style.src.css`
  4. `theme.src.js`
- **Modified (`7` HTML pages):**
  - `dividend-income-tax-india-guide.html` (Line 145 `twitter:description` fix)
  - `nifty-50-index-fund-guide-india.html`, `sovereign-gold-bond-sgb-guide-india.html`, `what-happens-if-you-miss-sip-payment.html`, `mutual-fund-categories-guide.html`, `fd-vs-mutual-funds-india.html`, `how-to-start-your-first-sip-step-by-step.html` (JSON-LD consolidation)
- **Unchanged (`182`):** All other HTML pages, CSS, JS, fonts, diagrams, icons, `vercel.json`, `sitemap.xml`, `robots.txt`, `ads.txt`.
