# PHASE 10.9 — DEPLOYMENT CONFIGURATION AUDIT

**Audit Date:** 2026-11-29  

---

## 1. Deployment & Asset Verification
- **`.vercelignore` / `package.json`:** Neither exists (`False` / `False`). Vercel deploys the repository as a pure static site with no build step excluding directories.
- **`guides/` (6 HTML hubs) & `fonts/` (3 `.woff2` files):** Present on disk in the working tree and not excluded by any ignore file.
- **`vercel.json`:** Valid JSON; `cleanUrls: true`, `trailingSlash: false`, 6 header rules (including updated `Content-Security-Policy-Report-Only`), and 294 `301` redirect rules.
- **`robots.txt` & `sitemap.xml`:** Repo `robots.txt` allows `Googlebot`, `Mediapartners-Google`, `AdsBot-Google`, and `Bingbot`; `sitemap.xml` (154 URLs) is valid XML with truthful `lastmod` dates.

## 2. Why Production Currently Returns `404` for `/guides/*` and `/fonts/*`
- **Verified Fact:** Live `https://www.calculatorship.in/` serves an older `v=6.0` build (not `main` `04bd5740` `v=2.2`, and not the working tree `v=8.0`), which does not contain `guides/*.html` or `fonts/inter*.woff2`.
- **Required Resolution:** Commit all `539` working-tree changes to `research-rewrite`, merge into `main`, and deploy to Vercel production. Once deployed, `/guides/*` and `/fonts/*.woff2` will be served directly by Vercel's static CDN.
