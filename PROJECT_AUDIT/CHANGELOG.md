# CHANGELOG — Calculatorship Quality, SEO & AdSense Readiness Project

---

## [Phase 12] — 2026-11-29 — Priority Article Quality & Broken AMFI Link Cleanup
- Reconciled all 67 `KEEP AND IMPROVE` pages and audited the 7 unedited Grade C pages.
- Fixed 18 occurrences of 3 additional broken AMFI `404` URLs (`what-is-sip.html`, `research-information/mf-data`, `tracking-error-data`) across 8 HTML pages (`how-to-start-your-first-sip-step-by-step.html`, `mutual-fund-categories-guide.html`, `nifty-50-index-fund-guide-india.html`, `gold-vs-mutual-funds.html`, `index.html`, `portfolio-rebalancing-guide-india.html`, `sip-mistakes-to-avoid.html`, `sip-vs-lumpsum.html`).
- Rebuilt `MANUAL_UPLOAD_READY/` (182 files), re-ran all regression tests (`54/54` calculator tests, `293` redirects, `0` broken links), and created `PHASE_12_*.md/.csv` reports.

## [Phase 10.8] — 2026-11-29 — AMFI Source Specificity Correction
- Updated `direct-vs-regular-mutual-funds.html` (L301) to verified `https://www.amfiindia.com/investor/knowledge-center-info?zoneName=expenseRatio` (`HTTP 200`).
- Updated `elss-tax-saving.html` (L286) to verified `https://www.amfiindia.com/investor/knowledge-center-info?zoneName=CategorizationOfMutualFundSchemes` (`HTTP 200`).
- Aligned anchor text to `"AMFI Mutual Fund & SIP Overview"` across `budget-planner.html`, `goal.html`, `index.html`, `lumpsum.html`, `step-up.html`, and `swp-calculator.html`.
- Created `PROJECT_AUDIT/PHASE_10_8_AMFI_SOURCE_CORRECTION_REPORT.md`, `PROJECT_AUDIT/PHASE_10_8_SOURCE_VERIFICATION.csv`, `PROJECT_AUDIT/PHASE_10_8_REGRESSION_TEST_REPORT.md`, and `PROJECT_AUDIT/PHASE_10_8_CHANGED_FILES.md`.

## [Phase 10.6] — 2026-11-29 — AMFI Source Link Correction & Final Verification
- Replaced `https://www.amfiindia.com/investor-corner/knowledge-center/what-are-mutual-funds.html` (`404`) with verified `https://www.amfiindia.com/mutual-fund` (`200 OK`) across all 8 affected HTML files (`budget-planner.html`, `direct-vs-regular-mutual-funds.html`, `elss-tax-saving.html`, `goal.html`, `index.html`, `lumpsum.html`, `step-up.html`, `swp-calculator.html`).
- Verified 0 remaining HTML occurrences, 54/54 calculator tests passing, and 0 broken internal links.
- Created `PROJECT_AUDIT/PHASE_10_6_AMFI_LINK_FIX_REPORT.md`, `PROJECT_AUDIT/PHASE_10_6_SOURCE_VERIFICATION.csv`, and `PROJECT_AUDIT/PHASE_10_6_REGRESSION_TEST_REPORT.md`.

## [Post-Phase 10 Remediation] — 2026-11-29 — High-Risk Nifty Claims & Source Specificity Fixes
- Qualified and replaced unverified Nifty 50 / BSE Sensex historical return & statistical claims in `cagr-calculator.html`, `gold-vs-mutual-funds.html`, `lumpsum.html`, and `best-date-for-sip-in-india.html`.
- Upgraded generic root-domain citations to verified specific official sub-pages on `index.html`, `80c-deductions-guide.html`, `advance-tax-india-guide.html`, `elss-tax-saving.html`, and `direct-vs-regular-mutual-funds.html`.

## [Phase 9] — 2026-11-29 — Final Independent Audit & Human Review Gate
- Executed final post-edit verification (`node tests/calculators.test.js`: 54/54 pass; `python tests/test_redirects.py`: pass; `check_links_imgs.py`: 0 broken links/images).
- Created `PROJECT_AUDIT/FINAL_ADSENSE_READINESS_REPORT.md`, `PROJECT_AUDIT/FINAL_TECHNICAL_AUDIT.md`, `PROJECT_AUDIT/FINAL_CONTENT_AUDIT.md`, `PROJECT_AUDIT/FINAL_REGRESSION_REPORT.md`, `PROJECT_AUDIT/REMAINING_ISSUES.md`, and `PROJECT_AUDIT/PRE_APPLICATION_CHECKLIST.md`.
- Updated `PROJECT_AUDIT/MASTER_AUDIT.md`. Stopped at Final Human Approval Gate (no AdSense submission).

## [Phase 8] — 2026-11-29 — AdSense Implementation & Policy Readiness
- Verified single `adsbygoogle.js?client=ca-pub-7598871729388798` script and meta tag on all 155 HTML pages, live `ads.txt` (`200 OK`, exact 60-byte match), and `#cs-cookie-banner` presence on all 155 pages.
- Removed 3 invalid placeholder `<ins class="adsbygoogle" data-ad-slot="default">` containers from `salary-hike-calculator.html`.
- Created `PROJECT_AUDIT/ADSENSE_IMPLEMENTATION_AUDIT.md`, `PROJECT_AUDIT/ADS_TXT_VALIDATION.md`, `PROJECT_AUDIT/CRAWLER_ACCESS_TESTS.md`, `PROJECT_AUDIT/PRIVACY_CONSENT_AUDIT.md`, `PROJECT_AUDIT/ADSENSE_POLICY_AUDIT.md`, and `PROJECT_AUDIT/ADSENSE_READINESS.md`.

## [Phase 7] — 2026-11-29 — Performance, Code Quality & Regression Testing
- Verified 0 `<img>` tags missing `width`/`height`, 0 `target="_blank"` links missing `rel="noopener"`, and confirmed `calculator.js` (28,829 B) has 0 references.
- Updated `Content-Security-Policy-Report-Only` in `vercel.json` to allow `static.cloudflareinsights.com`, `cloudflareinsights.com`, `ep1/ep2.adtrafficquality.google`, and `www.google.com` (`ISS-012`), and validated JSON.
- Ran full regression suite (`node tests/calculators.test.js`: 54/54 pass; `python tests/test_redirects.py`: pass).
- Created `PROJECT_AUDIT/CODE_QUALITY_REPORT.md`, `PROJECT_AUDIT/PERFORMANCE_REPORT.md`, `PROJECT_AUDIT/SECURITY_AUDIT.md`, `PROJECT_AUDIT/REGRESSION_TEST_REPORT.md`, and `PROJECT_AUDIT/TEST_RESULTS.md`.

## [Phase 6] — 2026-11-29 — Complete Design System & Trustworthy User Experience
- Reviewed `.agents/skills/calculatorship-design-system/SKILL.md`, `style.src.css`, and all 155 HTML templates.
- Verified 0 decorative emojis, 155/155 footer trust-link coverage, `:focus-visible` keyboard outlines, and confirmed `ISS-013` (desktop mobile-nav header) is already resolved on `research-rewrite` (pending production deployment).
- Created `PROJECT_AUDIT/DESIGN_SYSTEM.md`, `PROJECT_AUDIT/DESIGN_AUDIT.md`, and `PROJECT_AUDIT/UX_IMPROVEMENT_REPORT.md`.

## [Phase 5] — 2026-11-29 — Technical SEO, Indexing & Information Architecture
- Verified 0 canonical mismatches, 0 `og:url` mismatches, 0 `.html` internal links, 0 orphan pages, 0 `vercel.json` redirect chains, and 0 JSON-LD syntax errors across all 155 HTML pages.
- Fixed `salary-hike-calculator.html` broken `/apple-touch-icon.png` link → `/favicon.svg` (`ISS-003`).
- Updated `sitemap.xml` with truthful per-page `lastmod` dates (`2026-11-23`, `2026-11-24`, `2026-11-26`, and `2026-11-29` for edited pages) and validated XML (`ISS-004`).
- Created `PROJECT_AUDIT/SEO_TECHNICAL_AUDIT.md`, `PROJECT_AUDIT/SEO_IMPLEMENTATION_LOG.md`, `PROJECT_AUDIT/SITEMAP_VALIDATION_REPORT.md`, `PROJECT_AUDIT/CANONICAL_REDIRECT_MAP.csv`, and `PROJECT_AUDIT/STRUCTURED_DATA_AUDIT.md`.

## [Phase 4] — 2026-11-29 — Financial Accuracy, Legal Risk & Responsible Publishing
- Audited all 155 HTML pages for prohibited claims, fake credentials, personalized advice, and FY 2026-27 accuracy.
- Audited all 29 inline calculator scripts for negative/zero/`NaN`/`Infinity` safety; added `Number.isFinite` and `Math.max(0, ...)` guards in `8th-pay-commission-salary-calculator-fitment-factor.html`.
- Fixed remaining table/text risk claims in `home-loan-prepayment-vs-sip-strategy.html` and `fd-laddering-strategy.html` (DICGC ₹5L limit).
- Audited all 9 trust/policy pages for consistent contact email (`tejascopywrites@gmail.com`) and accurate GA4/AdSense/cookie disclosures.
- Created `PROJECT_AUDIT/FINANCIAL_SAFETY_AUDIT.md`, `PROJECT_AUDIT/FINANCIAL_CLAIMS_REGISTER.csv`, `PROJECT_AUDIT/LEGAL_REVIEW_REQUIRED.md`, and `PROJECT_AUDIT/CALCULATOR_VALIDATION_REPORT.md`.

## [Phase 3] — 2026-11-29 — Original, Human-Useful Editorial Content Rebuild (Batches 1–3)
- Fixed all 4 Grade D pages (`sip-pause-vs-stop-mutual-fund.html`, `emi-calculator.html`, `home-loan-prepayment-vs-sip-strategy.html`, `debt-free-strategy-india.html`) to remove `"100% safe"` / `"guaranteed risk-free return"` claims.
- Expanded 2 thin category hubs (`guides/gold-and-sgb.html`, `guides/loans-and-emi.html`) with comparison/rule tables and official primary links.
- Fixed 3 broken placeholder source URLs in `section-89-relief-form-10e-arrears-tax-guide.html` and added clickable SEBI/AMFI/Income Tax links in `small-cap-mid-cap-large-cap-funds-india.html`.
- Tightened loose `"risk-free"` phrasing on 6 fixed-income/sovereign guides (`lumpsum.html`, `ppf-rules-benefits-wealth-guide.html`, `ppf-vs-elss-vs-nps-india-2026.html`, `rbi-retail-direct-scheme-guide.html`, `sukanya-samriddhi-yojana-ssy-guide.html`, `treasury-bills-india-guide.html`).
- Created `PROJECT_AUDIT/EDITORIAL_STANDARDS.md`, `PROJECT_AUDIT/CONTENT_SOURCE_REGISTER.csv`, `PROJECT_AUDIT/EDITORIAL_REVIEW_LOG.csv`, and `PROJECT_AUDIT/CONTENT_REWRITE_CHANGELOG.md`.

## [Phase 2] — 2026-11-29 — Complete Content Inventory, Originality & Duplication Audit
- Audited all 141 content pages (31 calculators + 110 articles/guides) for word count, primary official sources, `research/*.md` coverage, FY references, AI-pattern clichés, persona boilerplate, and topic overlap.
- Classified pages: Grade A (74), Grade B (52), Grade C (11), Grade D (4), Grade E (0).
- Created `PROJECT_AUDIT/CONTENT_AUDIT.md`, `PROJECT_AUDIT/DUPLICATE_CONTENT_MAP.md`, `PROJECT_AUDIT/ARTICLE_QUALITY_MATRIX.csv`, and `PROJECT_AUDIT/ARTICLE_REMEDIATION_PLAN.md`.

## [Phase 1] — 2026-11-29 — Crawler Accessibility & HTML Rendering Architecture
- Audited all 155 HTML pages for semantic tags (`header`, `nav`, `main`, `footer`), `<h1>` uniqueness, `<noscript>` CSS fallbacks, `<style id="critical-css">`, and JS-dependent DOM writes (`innerHTML` limited to 21 calculator/contact widgets).
- Verified live HTTP status codes, redirects, `robots.txt`, `ads.txt`, `sitemap.xml`, and crawler User-Agents (`Googlebot`, `Mediapartners-Google`, `AdsBot-Google`).
- Tested 4 representative live pages in Chrome (`/`, `/income-tax-calculator`, `/80c-deductions-guide`, `/blog`): 0 JS runtime errors, valid calculator outputs; identified live 404s on `/fonts/*.woff2` and `/guides/*` due to production branch lag, plus Cloudflare Managed `robots.txt` override.
- Created `PROJECT_AUDIT/CRAWLER_ACCESS_AUDIT.md`, `PROJECT_AUDIT/HTML_RENDERING_AUDIT.md`, `PROJECT_AUDIT/CRAWLER_CONFIGURATION.md`, `PROJECT_AUDIT/RENDERING_FIX_LOG.md`.

## [Phase 0] — 2026-11-29 — Complete Repository Inspection & Safety Baseline
- Recorded Git baseline (`research-rewrite` @ `edd919066a0a93a568ef886e64a4e60eaf586ebc`) and created full archive backup (`calculatorship_backup_edd9190.zip`).
- Ran baseline unit tests (`tests/calculators.test.js`: 54/54 pass) and site audit (`tests/site_audit_suite.py`: 149 pages, avg score 98.21).
- Created `PROJECT_AUDIT/MASTER_AUDIT.md`, `PROJECT_AUDIT/FILE_INVENTORY.md`, `PROJECT_AUDIT/ISSUE_TRACKER.md`, `PROJECT_AUDIT/BASELINE_REPORT.md`.
