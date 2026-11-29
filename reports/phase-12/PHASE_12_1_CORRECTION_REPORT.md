# Phase 12.1 Correction Report

**Date:** 29 November 2026  
**Scope:** Controlled resolution of the 3 defects identified in `PHASE_12_REVIEW_BUNDLE.md`.

---

## 1. Dividend Article Twitter Description Fix (`dividend-income-tax-india-guide.html`)

- **Defect Found:** Line 145 (`<meta name="twitter:description">`) still stated `10% TDS above ₹5,000` while `meta description`, `og:description`, JSON-LD FAQ, and body text had been updated to `₹10,000`.
- **Correction Applied (Line 145):**
  - **Before:** `Learn how dividend income from Indian stocks and mutual funds is taxed at slab rates, 10% TDS above ₹5,000, Form 15G/15H filing, and ITR reporting rules.`
  - **After:** `Learn how dividend income from Indian stocks and mutual funds is taxed at slab rates, 10% TDS above ₹10,000 (FY 2025-26+), Form 15G/15H, and ITR rules.`
- **Full-Article Threshold Audit:**
  - `meta description` (L21), `og:description` (L27), `twitter:description` (L145), FAQPage JSON-LD (L91), lead (L252), TOC (L262), Key Takeaways (L276), tables (L311, L317, L329, L425), Section 3 (L338–L342), and visible FAQ (L447) are now 100% consistent on `₹10,000` (w.e.f. 1 April 2025 / FY 2025-26 onwards under Finance Act, 2025).
  - Historical references to `₹5,000` (L91, L252, L276, L311, L317, L339, L341, L342, L447) explicitly state `(prior to Apr 2025)` / `(up from ₹5,000 earlier)`. L368 retains `₹5,000` as an unrelated margin-loan interest expense example.

---

## 2. Duplicate Article JSON-LD Consolidation (6 Guides)

- Consolidated duplicate JSON-LD blocks into a single clean `@graph` (`Article`, `BreadcrumbList`, `FAQPage`) per page across all 6 affected guides (preserving each article's real `datePublished` and setting `dateModified: "2026-11-29"`). See `PHASE_12_1_JSONLD_VALIDATION_REPORT.md` for details.

---

## 3. Manual Upload Package Cleanup (`MANUAL_UPLOAD_READY/`)

- Excluded 4 verified dev/backup/audit-only files (`advertising-backup/original-adsense/manifest.json`, `audit/baseline-snippets.json`, `style.src.css`, `theme.src.js`) after confirming **0** production references to them. Source files in the project root remain untouched.
