# PHASE 10.9 — RELEASE BLOCKERS & CONTROLLED RELEASE ACTIONS

**Audit Date:** 2026-11-29  
**Verdict:** **`READY FOR CONTROLLED RELEASE`**  

---

## 1. Required Release Steps (Owner Actions)
| Severity | Item | Explanation & Required Action |
|---|---|---|
| **Critical** | **Uncommitted Working Tree (539 changes)** | `git` CLI is unavailable locally. Stage and commit all 539 changes on `research-rewrite` via GitHub Desktop / VS Code / Git, merge into `main`, and deploy to Vercel. |
| **Critical** | **Post-Deploy Live Smoke Check** | Immediately after deploy, verify `HTTP 200` on `/guides/tax-planning`, `/guides/sip-and-mutual-funds`, `/fonts/inter.woff2`, `/ads.txt`, `/sitemap.xml`, and `/` (`style.css?v=8.0`). |

## 2. Non-Blocking Post-Release Hygiene & Ongoing Items
| Severity | Item | Recommended Action |
|---|---|---|
| **Medium** | **Remaining Generic Root Citations & Persona Boilerplate** | Ongoing editorial cleanup of `~82` generic root-only citations (`PHASE_10_SOURCE_VERIFICATION.csv`) and `30` pages with `Rahul/Priya/...` persona boilerplate. |
| **Low** | **Unused / Legacy Files** | `calculator.js` (28,829 B, 0 refs), `advertising/` + `advertising-backup/`, 3 `.bak` files, `scratch_audit.py`, and 138 empty `<noscript></noscript>` tags can be removed in a separate cleanup commit. |
| **Info** | **Human / Legal Review & Cloudflare** | Complete `REVIEW.md` / `LEGAL_REVIEW_REQUIRED.md` sign-off and review Cloudflare Managed `robots.txt` & 2-hop HTTP redirect before manual AdSense submission. |
