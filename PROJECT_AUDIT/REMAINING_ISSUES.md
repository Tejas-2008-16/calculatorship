# REMAINING ISSUES — Phase 9

**Last Updated:** 2026-11-29  

1. **Production Deployment Lag (`ISS-011` — High, Requires Owner Deployment):** Live `https://www.calculatorship.in/` returns `404` for `/guides/*` and `/fonts/inter*.woff2` because production is serving an older `main` commit rather than `research-rewrite`.
2. **Cloudflare Managed `robots.txt` (`ISS-001` — Deployment Setting):** Cloudflare prepends a Managed Content block disallowing AI training crawlers (`GPTBot`, `ClaudeBot`, `Google-Extended`, etc.). Google search & AdSense crawlers remain allowed.
3. **2-Hop Non-www HTTP Redirect (`ISS-002` — Medium, Hosting Config):** `http://calculatorship.in/` → `308` → `https://calculatorship.in/` → `308` → `https://www.calculatorship.in/`.
4. **Legal & Human Editorial Review (`ISS-010`, `LEGAL_REVIEW_REQUIRED.md`):** Owner review of `REVIEW.md` & `OWNER_TODO.md`, plus qualified CA/legal review of SEBI IA scope, Income-tax Act 2025 transitions, and DPDP/EEA consent.
5. **Optional Code & Content Hygiene (`ISS-005`, `ISS-006`, `ISS-007`, `ISS-008`):** Unreferenced `calculator.js` (28,829 B), `advertising/` + `advertising-backup/` folders, 139 commented `[ADMAVEN-DISABLED]` tags, 138 empty `<noscript></noscript>` tags, 9 Grade C articles, and persona boilerplate cleanup.
6. **Live Lighthouse / PageSpeed Insights (`NOT VERIFIED`):** Run PageSpeed Insights on key URLs after deploying `research-rewrite`.
