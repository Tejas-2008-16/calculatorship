# PHASE 10 — UNRESOLVED ISSUES

**Audit Date:** 2026-11-29  

---

1. **513 Uncommitted Working-Tree Changes (Critical):** All `v=8.0` CSS/JS, `guides/*.html`, `fonts/*.woff2`, `ads.txt`, 49 consolidated deletions, and Phases 3–8 fixes are uncommitted on top of `research-rewrite` (`edd91906`).
2. **Production Deployment Drift (Critical):** Live `https://www.calculatorship.in/` serves an untracked `v=6.0` build where `/guides/*` and `/fonts/*.woff2` return `404`.
3. **Generic Root-Domain Source Citations (High — 87 / 141 pages):** 87 content pages link only to official homepage roots (`rbi.org.in/`, `sebi.gov.in/`, `incometax.gov.in/`) rather than specific circulars, rules, or sections (`PHASE_10_SOURCE_VERIFICATION.csv`).
4. **Unqualified Nifty / Historical Return Claims (High):** `cagr-calculator.html`, `gold-vs-mutual-funds.html`, `lumpsum.html`, and `best-date-for-sip-in-india.html` cite `"12% to 14% CAGR"` or P/E / SIP-date statistical claims without specific index series (TRI vs Price), date windows, or dataset citations.
5. **Persona & Template Boilerplate (Medium — 30 pages):** 30 pages still contain *"Names such as Rahul, Priya, Arun..."* persona boilerplate.
6. **Cloudflare Managed `robots.txt` & 2-Hop HTTP Redirect (Medium):** Live `robots.txt` prepends Cloudflare Managed AI-bot blocks; `http://calculatorship.in/` takes 2 `308` hops to reach `https://www.calculatorship.in/`.
7. **Legacy Unused Files & Legal Review:** `calculator.js` (28,829 B, 0 refs), `advertising/` + `advertising-backup/`, 139 `[ADMAVEN-DISABLED]` comments, 138 empty `<noscript></noscript>` tags, and pending legal/CA review items (`LEGAL_REVIEW_REQUIRED.md`).
