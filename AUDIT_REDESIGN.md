# Calculatorship Redesign Audit (`redesign/v3`)

**Date:** 2026-12-01  
**Base Branch:** `design-v2` (verified 100% match with live `https://www.calculatorship.in/`)  
**Target Branch:** `redesign/v3`

---

## 1. Page Inventory
- **Total HTML files in repo root:** 117
- **Calculator pages:** 28 (27 dedicated calculator/guide-calculator pages + `index.html`)
- **Article / Guide pages:** 65+ educational personal finance & tax guides
- **Core / Trust / Utility pages:** `index.html`, `calculators.html`, `blog.html`, `about.html`, `contact.html`, `privacy.html`, `terms.html`, `disclaimer.html`, `cookies.html`, `editorial-policy.html`, `404.html`

## 2. Duplicated Markup
All 117 static HTML files duplicate:
- `<head>` boilerplate (Google Consent Mode v2, GA4 `G-0C93Q0VBQP`, AdSense `ca-pub-7598871729388798`, `google-site-verification`, self-hosted Inter & Source Serif 4 font preloads/links, `style.css`)
- Site `<header>` and primary `<nav>`
- Site `<footer>` and cookie consent banner
- `site.js` script tag

## 3. Calculator Logic Location
- **External `calculators.js`:** Used by 2 pages (`index.html` and `sip.html` / shared helpers).
- **Inline `<script>` blocks:** 21 calculator pages embed their calculation logic and DOM event listeners directly in inline `<script>` tags.
- **Baseline:** Recorded in `tests/baseline.json` via `tests/calc-regression.js` (5 deterministic input sets per calculator). Run `npm run test:calc` to verify zero formula/output drift.

## 4. Image Inventory (AI-Generated Assets)
In the current working copy, `images/` is empty (`D` in `git status`), while `HEAD` (`design-v2`) contains **527** tracked files in `images/`:
- **AI-generated card thumbnails (`images/*-card.webp`):** 65 files
- **AI-generated hero images (`images/<slug>.webp`):** 70 files (plus responsive `-480.webp`, `-640.webp`, `-768.webp`, `-1200.webp` variants)
- **OG images (`images/*-og.jpg` + `og-default.jpg`):** 65 files
- **Rule:** Do not delete yet in Phase 0. Will be replaced with code-made SVG/CSS visuals in later phases.

## 5. Responsive Failures & Horizontal Overflow
Captured via `tests/screenshots.js` across `320, 360, 390, 768, 1024, 1440px` in `tests/screenshots-before/`.
See `tests/screenshots-before/overflow-report.json` for the exact list of overflowing `(file, width)` pairs.

## 6. AdSense & SEO Audit Findings
From `_workspace/ADSENSE_READINESS.md` and codebase scan:
- **FAIL — External domains:** 51 external domains detected across the site (needs audit/cleanup).
- **FAIL — Privacy Policy:** `privacy.html` is missing the required Google partner sites link.
- **Placeholder `google-site-verification`:** All **117/117** HTML pages contain the placeholder value `"calculatorship-gsc"`.

## 7. Thin Pages by Word Count (< 500 words)
Measured from `tests/text-baseline/` (visible text only):
- `404.html`: 163 words
- `contact.html`: 188 words
- `calculators.html`: 280 words
- `about.html`: 306 words
- `sip.html`: 352 words
- `terms.html`: 480 words
