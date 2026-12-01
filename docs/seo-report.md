# Technical SEO & Performance Report

## 1. Canonical Host & Redirects (`vercel.json`)
- **Canonical Host:** `https://www.calculatorship.in` across all 116 indexable pages, `sitemap.xml`, `robots.txt`, `rss.xml`, Open Graph, and JSON-LD.
- **301 Redirect Fix:** Updated non-www `calculatorship.in` redirect in [vercel.json](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/vercel.json) from `/` to `https://www.calculatorship.in/$1` so deep links preserve their path.
- **Caching:** Updated static asset `Cache-Control` to `public, max-age=31536000, immutable`.

## 2. On-Page & Structured Data
- **`lang="en-IN"`:** Applied to `<html>` across all 118 HTML files.
- **Structured Data (JSON-LD):**
  - `WebSite` with `SearchAction` on `index.html`.
  - `BreadcrumbList` on all inner pages.
  - `WebApplication` on all calculator pages.
  - `Article` (with `author`, `datePublished`, `dateModified`) on all guide/article pages.
- **Indexability:** `styleguide.html` is `noindex, nofollow`; `404.html` is `noindex, follow`; all other 116 pages are indexable.

## 3. Sitemap, Robots, Ads & RSS
- [sitemap.xml](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/sitemap.xml): Regenerated with **116** canonical URLs and `lastmod` `2026-12-02`.
- [rss.xml](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/rss.xml): Generated RSS 2.0 feed with the latest 30 guides.
- [robots.txt](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/robots.txt): References `https://www.calculatorship.in/sitemap.xml`.
- [ads.txt](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/ads.txt): Verified `google.com, pub-7598871729388798, DIRECT, f08c47fec0942fa0`.

## 4. Lighthouse CI
- Added [.github/workflows/lighthouse.yml](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/.github/workflows/lighthouse.yml) to run `@lhci/cli` against `/`, `/sip`, and `/80c-deductions-guide` on PRs to `main`.
