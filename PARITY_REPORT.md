# Phase 1 Parity Report (`redesign/v3`)

**Date:** 2026-12-01  
**Static Site Generator:** Eleventy (`@11ty/eleventy` v3.1.8)  
**Output Directory:** `_site/`

## Verification Results (`npm run check`)

| Check | Result | Details |
|---|---|---|
| Eleventy Build (`npm run build`) | **PASS** | 117 HTML files written + 12 static assets/dirs copied in 0.84s |
| Calculator Regression (`npm run test:calc`) | **PASS** | 27/27 calculator pages match `tests/baseline.json` (5 input sets each) |
| URL Parity (`tests/check-parity.js`) | **PASS** | 117/117 HTML filenames in `_site/` match repo root 1:1 |
| Visible Text Parity (`tests/check-parity.js`) | **PASS** | 0 text diffs across all 117 pages vs `tests/text-baseline/` |
| Vercel & SEO Config | **PASS** | `vercel.json` has `buildCommand`, `outputDirectory: "_site"`, `cleanUrls: true`, `trailingSlash: false`, 311 redirects; `sitemap.xml`, `robots.txt`, `ads.txt` present in `_site/` |

## Architecture Summary
- **Shared Includes (`src/_includes/`):** `BaseHead.njk`, `Header.njk`, `Footer.njk`, `ConsentBanner.njk`
- **Layouts (`src/_includes/layouts/`):** `base.njk`, `article.njk`, `calculator.njk`
- **Migrated Pages (`src/pages/`):** 117 `.njk` files with JSON frontmatter (`layout`, `permalink`, `slug`, `title`, `description`, `canonical`, `ogType`, `ogImage`, `robots`, `jsonLd`, `extraHead`).
