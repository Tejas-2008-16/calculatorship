# Changelog — AdSense & Quality Fix (`adsense-fix`)

- Initialized `docs/CHANGELOG-FIX.md` on `2026-11-30` to log all changes for the AdSense fix effort.
- Installed `Git.MinGit` (v2.56.1) and created/switched to git branch `adsense-fix` from `research-rewrite`.
- Phase 1A: Deleted `sw.js`, `advertising/client-service-worker.js`, `advertising/config.js`, `advertising/register.js`, and `MANUAL_UPLOAD_READY/advertising/{client-service-worker.js,config.js,register.js}`.
- Phase 1A: Removed `<!-- [ADMAVEN-DISABLED] ... -->` HTML comments from 139 root HTML pages.
- Phase 1A: Moved `FINAL-REPORT.md`, `OWNER_TODO.md`, `TEMPLATE_SPEC.md`, `CHANGELOG.md`, `README.md` into `_internal/` and `enrich_articles_content.py`, `update_asset_versions.py`, `update_favicons.py`, `update_sitemap_date.py`, `validate_schemas.py` into `_internal/scripts/`.
- Phase 1B: Created `.vercelignore` excluding `_internal/`, `*.py`, `*.md`, `docs/`, `.git`, and non-production/backup/audit folders.
- Phase 1C: Added legacy service worker unregistration snippet to `index.html`.
- Phase 1E: Simplified `robots.txt` to allow `*` and `Mediapartners-Google`, removed `Disallow: /*.json$` (because `theme.js` fetches `/search-index.json`), and kept `Sitemap: https://www.calculatorship.in/sitemap.xml`.
- Phase 2.4: Deleted `_redirects` (all 293 rules were already present in `vercel.json`); removed stale `/sw.js` and `/advertising` header blocks from `vercel.json`.
- Phase 2.8: Added `calculatorship.in` -> `https://www.calculatorship.in/$1` 301 host redirect to `vercel.json`.
- Phase 2.5: Removed `<changefreq>` and `<priority>` from all 154 URLs in `sitemap.xml`, keeping clean canonical URLs and real `lastmod` dates.
- Phase 2.7: Fixed broken `.error-code` CSS in `404.html` and added an inline search box powered by `/search-index.json` plus top calculator and guide hub links.
- Phase 2: Created `tools/check-links.py` (added `tools/` to `.vercelignore`) and verified 0 broken links, 0 redirected links, 0 missing sitemap pages, and 0 orphan sitemap URLs.
- Phase 3: Created `docs/content-audit.csv` auditing all 154 live pages with real GSC Performance export data (84 KEEP, 8 IMPROVE, 60 MERGE INTO, 2 DELETE; 92 pages after consolidation [74 core calculators/guides + 12 utility/hubs + 6 legal], 62 redirects to add).
- Phase 3 Execution: Merged unique content from 60 pages into 36 winning pages, deleted 62 consolidated/obsolete HTML files, added 62 single-hop 301 redirects in `vercel.json` (flattened existing chains so 0 chains remain), updated 502 internal links across 73 HTML files, rebuilt `sitemap.xml` (92 live canonical URLs), and filtered `search-index.json` (91 entries).
- Phase 4: Rewrote `/about`, `/author`, and `/contact` in plain honest tone with AI/verification disclosures and `[AUTHOR TO ADD: ...]` placeholders; created `docs/AUTHOR-TODO.md`; upgraded all remaining pages in 9 batches of 10 (shortened top/removed repeated footer disclaimers, removed all 24 pages' fictional character names and 27 "Illustrative example, not a real person" notes, added `Key numbers & verification` + `Last verified: 2026-11-30`, `How to Read Your Result` on calculators, and `Updates and corrections` on guides/calculators).
- Phase 5: Standardized `<main id="main-article">` and `<article>` landmarks across all 92 pages, reduced `<div>` count by 33.2% (`5,408` -> `3,613`) using semantic `<section>`, `<aside>`, `<figure>`, `<nav>`, `<fieldset>`, and `<p>` elements, fixed 13 skipped heading levels, added `<noscript>` and `aria-live="polite"` to calculators, added `scope="col"` to `<th>` headers, standardized JSON-LD `author` to `Tejas Waghmare` + `/author` and added missing `BreadcrumbList` on `nps-vs-mutual-funds.html`, and built `tools/verify-crawl.py` (92/92 PASS).
- Phase 6 Step 1: Proposed "Editorial Finance Notebook" design tokens in `css/tokens.css` and created internal preview `_internal/style-tile.html` (awaiting approval before applying to site pages).
- Phase 6 Step 2: Created `css/editorial.css` and applied the Editorial Finance Notebook design to the 3 pilot pages (`index.html`, `ppf-calculator.html`, `how-to-start-your-first-sip-step-by-step.html`), added `[AUTHOR TO ADD: photo]` on homepage (logged in `docs/AUTHOR-TODO.md`), and captured 390px/768px/1280px screenshots for approval.
- Phase 6 Step 3: Refined mobile grid/padding in `css/editorial.css` and rolled out the Editorial Finance Notebook design (`/css/tokens.css`, `/css/editorial.css`, 5-link header, clean footer, `page-wrap`, and invisible `.ad-slot-reserved`) across all 90 remaining HTML pages (including `404.html`).
- Phase 7: Rewrote striking-distance `<title>` (<=56 chars) and `<meta description>` (138–142 chars) on `step-up.html`, `how-gold-price-is-decided-in-india-guide.html`, `lumpsum.html`, `goal.html`, and `nifty-50-index-fund-guide-india.html`; added visible breadcrumbs and JSON-LD `BreadcrumbList` to the 7 remaining pages; added 6 topic-hub 301 aliases in `vercel.json`; created `docs/seo-weekly-checklist.md`.
- Phase 7B (New Calculators & Income-tax Act 2025 Audit): Verified Income-tax Act, 2025 mappings (`80C->123`, `194A->393(1)`, `234B->424`, `234C->425`) and updated 44 HTML files to Tax Year 2026-27 + dual section references (logged unconfirmed `80CCD`, `80D`, `112A`, `10(10D)` in `docs/AUTHOR-TODO.md` to verify); created `data/rates.js` (valid until `31 Dec 2026`) and wired it to 8 existing rate pages; built `ssy-calculator.html`, `advance-tax-calculator.html`, and `scss-calculator.html`; updated `sitemap.xml` (95 URLs), `search-index.json`, related guide links, and `tests/calculators.test.js` (59 tests).
- Phase 8 (Pre-Launch Audit): Styled `.cs-cookie-sheet` in `css/editorial.css` and added cookie consent banner to the 3 new calculators; gated AdSense (`data-category="ads"`) alongside GA4 (`data-category="analytics"`) in `theme.js` and all 96 HTML files; made `editorial.css` non-blocking; cleaned manual-read flags; verified Lighthouse mobile scores (Perf 92/93/98, A11y 98/96/96, BP 100/100/100, SEO 100/100/100); created `docs/DEPLOY-STEPS.md`.
- Phase 7C (Images, Logo & OG): Created new `logo.svg`, `logo-dark.svg`, `logo-mark.svg`, `favicon.svg` (prefers-color-scheme), `favicon.ico` (16/32/48), `apple-touch-icon.png` (180), `icon-192.png`, `icon-512.png`, and `site.webmanifest` (no SW); deleted `logo-light.svg`, `logo-footer.svg`, `og-image.webp`, `og-image.png`; added formula-computed pre-rendered inline SVG `<figure>` charts to 77 guides/calculators; built `tools/optimise-images.py` generating responsive 480/768/1200 WebP hero images for 47 guides; built `tools/make-og.py` generating 95 1200x630 OG JPGs (`/og-image.jpg` + `/og/<slug>.jpg`); updated all 96 HTML files + JSON-LD + `docs/IMAGE-CREDITS.md`.














