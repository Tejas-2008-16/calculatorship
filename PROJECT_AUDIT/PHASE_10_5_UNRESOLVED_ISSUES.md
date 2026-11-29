# PHASE 10.5 — UNRESOLVED ISSUES

**Audit Date:** 2026-11-29  

| Severity | Issue | Exact Action Required |
|---|---|---|
| **High** | **Broken AMFI External Link (`404`):** `https://www.amfiindia.com/investor-corner/knowledge-center/what-are-mutual-funds.html` returns `HTTP 404` live (present on `index.html`, `elss-tax-saving.html`, `direct-vs-regular-mutual-funds.html`, and any other pages referencing it). | Replace with a verified `HTTP 200` AMFI URL before committing and deploying. |
| **Critical** | **520 Uncommitted Working-Tree Changes:** `git` CLI is not installed locally; all `v=8.0` and Phase 0–10.5 work is uncommitted on `research-rewrite`. | Install/use Git (or GitHub Desktop/VS Code) to commit the working tree cleanly, merge to `main`, and deploy to Vercel. |
| **Critical** | **Live Production Drift (`v=6.0`):** `https://www.calculatorship.in/guides/tax-planning` and `/fonts/inter.woff2` currently return `404` live. | Deploy the committed `v=8.0` build to production and verify `200 OK` on `/guides/*` and `/fonts/*`. |
| **Medium** | **Cloudflare Managed `robots.txt` & 2-Hop Redirect:** Cloudflare prepends AI-bot disallows to live `robots.txt`; `http://calculatorship.in/` takes 2 `308` hops to `www`. | Review Cloudflare AI Crawl Control & Page Rules in Cloudflare dashboard. |
| **Info** | **Human/Legal Review Pending:** `REVIEW.md`, `LEGAL_REVIEW_REQUIRED.md`, and `OWNER_TODO.md` items require owner/CA sign-off. | Complete review prior to manual AdSense submission. |
