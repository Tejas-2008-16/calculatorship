# CRAWLER ACCESS AUDIT — Phase 1

**Audit Date:** 2026-11-29  
**Live Domain:** `https://www.calculatorship.in/`  
**Repository Branch:** `research-rewrite` (`edd919066a0a93a568ef886e64a4e60eaf586ebc`)  

---

## 1. Live HTTP & Redirect Checks

| URL Tested | HTTP Status | Redirect / Headers | Notes |
|---|---|---|---|
| `https://www.calculatorship.in/` | `200 OK` | `Server: cloudflare`, `x-vercel-cache: HIT`, `strict-transport-security`, `content-security-policy-report-only` | Canonical homepage accessible |
| `http://calculatorship.in/` | `308 Permanent Redirect` | `Location: https://calculatorship.in/` → `308` → `https://www.calculatorship.in/` | 2-hop redirect chain from non-www HTTP |
| `https://calculatorship.in/` | `308 Permanent Redirect` | `Location: https://www.calculatorship.in/` | Redirects to preferred `www` host |
| `https://www.calculatorship.in/calculators` | `200 OK` | — | Clean URL active |
| `https://www.calculatorship.in/blog` | `200 OK` | — | Clean URL active |
| `https://www.calculatorship.in/income-tax-calculator` | `200 OK` | — | Clean URL active |
| `https://www.calculatorship.in/80c-deductions-guide` | `200 OK` | — | Clean URL active |
| `https://www.calculatorship.in/about` | `200 OK` | — | Clean URL active |
| `https://www.calculatorship.in/guides/tax-planning` | `404` | — | **Deployment gap:** File exists on `research-rewrite`, but live production returns `404` |
| `https://www.calculatorship.in/guides/tax-planning.html` | `308` | `Location: https://www.calculatorship.in/guides/tax-planning` (which then `404`s) | `vercel.json` cleanUrls/redirect active on live, target file missing on live branch |
| `https://www.calculatorship.in/guides/sip-and-mutual-funds` | `404` | — | Same deployment gap as above |
| `https://www.calculatorship.in/nonexistent-page-404-test` | `404` | — | Proper 404 status for missing URLs |
| `https://www.calculatorship.in/ads.txt` | `200 OK` | `text/plain`, 60 bytes | Matches repo `ads.txt` |
| `https://www.calculatorship.in/sitemap.xml` | `200 OK` | `application/xml` | Accessible |

---

## 2. Crawler User-Agent Access Tests (Live)

| User-Agent | Target URL | HTTP Status | Result |
|---|---|---|---|
| `Googlebot` | `https://www.calculatorship.in/` | `200` | Allowed, no firewall block |
| `Mediapartners-Google` | `https://www.calculatorship.in/` | `200` | Allowed, no firewall block |
| `AdsBot-Google` | `https://www.calculatorship.in/` | `200` | Allowed, no firewall block |

---

## 3. Tag Archives, Search Pages & Category Hubs

- **Tag / Search / Internal Archive HTML pages:** None (`0` `/tag/`, `/tags/`, or `search.html` pages exist in the repository).
- **Category Hubs (`guides/*.html`, 6 pages):** All 6 category hubs in the repository contain substantial static HTML content (527 to 1,460 visible words each) and are not thin tag archives. However, they currently `404` on the live domain until the `research-rewrite` branch is deployed.

---

## 4. Deployment-Level Restrictions Identified

1. **Cloudflare Managed `robots.txt` Override:** Cloudflare prepends `# BEGIN Cloudflare Managed content` to `https://www.calculatorship.in/robots.txt`, disallowing AI training crawlers (`GPTBot`, `ClaudeBot`, `Google-Extended`, `CCBot`, etc.) despite repo `robots.txt` allowing them. Cannot be changed from the repository; requires Cloudflare dashboard configuration if undesired.
2. **Production Branch Lag:** Live `https://www.calculatorship.in/` returns `404` for `/guides/*` and `/fonts/inter*.woff2` (which exist in `research-rewrite`). Requires deploying/merging `research-rewrite` to production (`main`).
