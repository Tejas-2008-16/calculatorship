# PHASE 10.5 — DEPLOYMENT READINESS

**Audit Date:** 2026-11-29  

---

## 1. Deployment Configuration & Branch State
- **GitHub/Vercel Config:** No `.github/` workflows exist in the repository; deployment is managed via Vercel (`vercel.json`: `cleanUrls: true`, `trailingSlash: false`, 294 redirects, 6 header rules).
- **Intended Production Branch:** `main` (`04bd5740`, currently outdated `v=2.2` assets).
- **Live Production (`https://www.calculatorship.in/`):** Currently serves an untracked `v=6.0` build (`200` on `/` and `/ads.txt`, **`404` on `/guides/tax-planning` and `/fonts/inter.woff2`**).
- **Audited Build (Working Tree):** Contains `v=8.0` assets, `guides/*.html` (6 hubs), `fonts/inter*.woff2` (3 fonts), `ads.txt`, `sitemap.xml` (154 URLs), `ca-pub-7598871729388798` AdSense script + meta tag on 155/155 pages, and 0 missing redirects for all 50 consolidated HTML files.

## 2. Local Verification vs Live Production
- **Local:** `54/54` calculator tests pass; `293` redirects pass 1-hop check; `0` broken internal links; `0` missing `vercel.json` redirects for deleted `main` HTML files.
- **Live Production:** Still outdated (`v=6.0`, `/guides/*` and `/fonts/*` return `404`) until owner commits and deploys the audited working tree.
