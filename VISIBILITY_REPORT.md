# Visibility Report (Step 0A)

**Site:** [Calculatorship.in](https://www.calculatorship.in)  
**Editor & Auditor:** Senior Editor & Front-End Developer  
**Date:** October 26, 2026

---

## 1. Inventory & Visibility Summary

An audit of the repository files, the blog index (`blog.html`), and the XML sitemap (`sitemap.xml`) was conducted.

| Metric | Project Files | Blog Index (`blog.html`) | Sitemap (`sitemap.xml`) | Status |
| :--- | :---: | :---: | :---: | :---: |
| **Total HTML Files** | 171 | — | — | Baseline |
| **System / Core Pages** (home, about, contact, privacy, terms, cookies, disclaimer, sitemap, 404, etc.) | 10 | — | 8 | Excluded from articles |
| **Interactive Calculator Pages** (lumpsum, step-up, goal, ppf, swp, emi, fd, budget-planner, income-tax) | 9 | — | 9 | Excluded from articles |
| **Financial Educational Articles** | **152** | **152** | **152** | **100% Accounted For** |
| **Missing from Blog Index** | 0 | 0 | — | All 152 are present in `blog.html` |
| **Missing from Sitemap.xml** | 0 | — | 0 | All 152 are present in `sitemap.xml` |
| **Broken Sitemap URLs** | 0 | — | 0 | Zero orphan URLs in sitemap |

> **Note on Initial Prompt Premise:** The prompt noted that the live blog index previously stated "109 guides" while 152 existed. In the current workspace, `blog.html` has already been updated to render all **152 cards** and dynamically reflects `All (152)` across the category pills. Every single one of the 152 article files exists on disk, has a card in `blog.html`, and has a matching clean-URL `<loc>` entry in `sitemap.xml`.

---

## 2. URL Format & Consistency

- **Canonical Format:** Clean URLs (`https://www.calculatorship.in/{slug}` without `.html`).
- **Sitemap URLs:** All 152 articles and calculators use clean URLs with `https://www.calculatorship.in/`.
- **Internal Links:** All internal links in the blog index and header use clean root-relative paths (`/slug`).
- **Redirects:** Netlify/Vercel rules (`vercel.json` and `_redirects`) map legacy `.html` requests to clean URLs.

---

## 3. Duplicate / Overlapping Articles Analysis

A review of the inventory reveals **17 suspected duplicate/overlapping topic pairs** that double the regulatory risk surface and cause internal SEO keyword cannibalization:

| # | Pair A (Proposed Primary / Keep) | Pair B (Proposed Canonical / Redirect) | Topic & Rationale |
|---|----------------------------------|---------------------------------------|-------------------|
| 1 | `how-to-read-mutual-fund-factsheet.html` | `how-to-read-a-mutual-fund-factsheet.html` | Duplicate factsheet explainer. Keep the newer, more detailed one. |
| 2 | `rupee-cost-averaging.html` | `rupee-cost-averaging-explained.html` | Duplicate RCA math guides. Consolidate into `rupee-cost-averaging`. |
| 3 | `sovereign-gold-bond-guide-india.html` | `sovereign-gold-bond-sgb-guide-india.html` | Duplicate SGB guides. Consolidate into primary guide. |
| 4 | `sip-pause-vs-stop-vs-continue.html` | `sip-pause-vs-stop-mutual-fund.html` | Duplicate SIP pause/stop guides. Consolidate into `sip-pause-vs-stop-vs-continue`. |
| 5 | `mutual-fund-categories-guide.html` | `mutual-fund-categories-india.html`, `mutual-fund-types-beginner-guide.html` | Triplicate category explainers. Consolidate into SEBI-mandated categorization guide. |
| 6 | `retirement-planning-india.html` | `retirement-planning-guide.html` | Duplicate retirement planning pages. Keep comprehensive India guide. |
| 7 | `swp-systematic-withdrawal-plan-guide.html` | `swp-for-retirement-income-guide.html` | Duplicate SWP pages. Merge retirement SWP cashflow math into systematic guide. |
| 8 | `elss-tax-saving.html` | `elss-funds-tax-saving-guide.html` | Duplicate ELSS 80C guides. Consolidate into `elss-tax-saving`. |
| 9 | `credit-score-guide-india.html` | `cibil-credit-score-improvement-guide.html` | Duplicate credit score guides. Consolidate into `credit-score-guide-india`. |
| 10 | `how-to-start-your-first-sip-step-by-step.html` | `how-to-start-sip.html` | Duplicate step-by-step guides. Merge KYC and mechanics into primary guide. |
| 11 | `what-is-nav-in-mutual-funds.html` | `mutual-fund-nav-explained-india.html` | Duplicate NAV calculation guides. Keep `what-is-nav-in-mutual-funds`. |
| 12 | `what-is-a-step-up-sip.html` | `step-up-sip-guide.html` | Duplicate Step-Up SIP guides. Keep `step-up-sip-guide` with calculator linkage. |
| 13 | `mutual-fund-taxation-india-complete-guide.html` | `taxation-on-mutual-funds.html` | Duplicate taxation guides. Keep `mutual-fund-taxation-india-complete-guide` (Finance Act 2024 updated). |
| 14 | `sip-mistakes-to-avoid.html` | `5-common-sip-mistakes-to-avoid.html` | Duplicate SIP mistake guides. Consolidate into `sip-mistakes-to-avoid`. |
| 15 | `index-funds-vs-active-funds.html` | `active-vs-passive-mutual-funds.html` | Duplicate active vs passive guides. Consolidate into `index-funds-vs-active-funds`. |
| 16 | `what-is-nps-national-pension-system-guide.html` | `nps-guide.html` | Duplicate NPS guides. Keep comprehensive guide. |
| 17 | `fire-movement-india.html` | `fire-retire-at-50-sip-calculation-india.html` | Overlapping FIRE guides. Keep `fire-movement-india` and link to retirement calculators. |

*Per instructions, none of these pages have been deleted or redirected yet. They are submitted for confirmation in the Risk Report.*

---

## 4. Crawlability & Discoverability Verification

- **Robots.txt:** Verified. Points to `https://www.calculatorship.in/sitemap.xml` and permits crawling across all educational directories without blocking articles.
- **Internal Link Depth:** Every article is directly linked from `blog.html` (1 click from homepage), and linked contextually to 3–8 related articles across the site. Zero orphan articles detected.
- **Sitemap XML:** Validated with 169 URLs (152 articles + 9 calculators + 8 informational pages).
