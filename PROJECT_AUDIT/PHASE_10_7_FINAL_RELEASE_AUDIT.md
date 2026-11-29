# PHASE 10.7 — FINAL PRE-DEPLOYMENT & RELEASE AUDIT

**Audit Date:** 2026-11-29  
**Mode:** Strict Read-Only Audit (0 source files modified)  

---

## Final Release Verdict: **`READY AFTER SPECIFIC CORRECTIONS`**

### 1. Verified Facts (Direct Inspection & Tool Execution)
- **Git & Working Tree:** `git`, `gh`, and `vercel` CLIs are not installed on `PATH`. Direct `.git/` object/pack inspection confirms `HEAD` is on `research-rewrite` (`edd91906`), `main` is at `04bd5740`, and the working tree holds **528 uncommitted changes** (`308` added, `179` modified, `41` deleted) relative to `edd91906`.
- **Phase 10.6 AMFI Fix:** `0` remaining HTML occurrences of `what-are-mutual-funds.html`; all 8 HTML files (9 occurrences) now link to `https://www.amfiindia.com/mutual-fund` (`HTTP 200`).
- **Technical & SEO State:** 155/155 HTML pages have unique titles, unique descriptions, single `<h1>`, exact self-referencing canonicals, 0 JSON-LD syntax errors, 0 broken internal links, 0 broken local images, and 155/155 AdSense tags (`ca-pub-7598871729388798`). `sitemap.xml` (154 URLs) is valid XML.
- **Regression Suite:** `calculators.test.js` (`54/54` PASS), `test_redirects.py` (PASS, 293 redirects + 154 sitemap URLs).
- **Live Production Check:** `https://www.calculatorship.in/` returns `200` on `/` and `/ads.txt`, but **`404` on `/guides/tax-planning`, `/guides/sip-and-mutual-funds`, and `/fonts/inter.woff2`**.

### 2. Specific Corrections / Blockers Before Release
1. **AMFI Context / Specificity Mismatch (Medium — Source-Code Inspection):** `direct-vs-regular-mutual-funds.html` (L301) and `elss-tax-saving.html` (L286) cite `amfiindia.com/mutual-fund` for TER/commission disclosures and ELSS lock-in data, which `/mutual-fund` does not establish; 6 other files retain `"AMFI Knowledge Centre ... (verified ...)"` anchor text.
2. **Uncommitted & Undeployed State (Critical):** All `528+` working-tree changes must be committed, merged to `main`, and deployed to Vercel so live `/guides/*` and `/fonts/*` stop returning `404`.

### 3. Claims Not Independently Verified / Unresolved Questions
- Live Lighthouse / PageSpeed Insights Core Web Vitals on the `v=8.0` build (`NOT VERIFIED` locally; `lighthouse` CLI not installed).
- Google Search Console indexing status and AdSense review outcome (neither indexed status nor AdSense approval is claimed or guaranteed).
- Qualified Indian CA / legal review of `REVIEW.md` and `LEGAL_REVIEW_REQUIRED.md` remains pending.
