# Phase 12.1 Redirect Reconciliation Report

**Date:** 29 November 2026

---

## 1. `_redirects` vs `vercel.json`
- **Hosting Target:** Calculatorship is configured for **Vercel** (`vercel.json` with `"cleanUrls": true` and `294` `301` redirect rules).
- **Rule Parity Check:** `_redirects` contains `293` non-comment redirect rules. Direct comparison confirmed **0** rules in `_redirects` are missing from `vercel.json`.
- **Conclusion:** `_redirects` is a Netlify/Cloudflare Pages format artifact and is **not required** for Vercel deployment (though preserved in the project root). It was intentionally omitted from `MANUAL_UPLOAD_READY/` for Vercel deployment.

## 2. Explanation of `293` vs `294` Redirect Count
- **Phase 11 / `test_redirects.py` Count (`293`):** `_redirects` has `293` concrete path-to-path rules, and `tests/test_redirects.py` tests those `293` concrete `301` redirect rules (skipping parameterized wildcard syntax).
- **`vercel.json` Count (`294`):** Contains all `293` concrete rules **plus 1 trailing wildcard catch-all rule** (`#294`):
  - **Source:** `/:path*.html`
  - **Destination:** `/:path*`
  - **Status Code:** `301` (`permanent`)
  - **Purpose:** Strips `.html` globally for any remaining `.html` path on Vercel without needing per-page enumeration.
  - **Conflict/Loop Check:** Verified `0` duplicate `source` keys and `0` self-loops (`source == destination`) across all `294` entries.
- **`python tests/test_redirects.py` Result:** **PASS** (`Tested 293 301 redirect rules (1-hop -> 200 -> self-canonical)` and `Tested 154 sitemap.xml canonical URLs`).
