# PHASE 10 — PRODUCTION DEPLOYMENT REPORT

**Audit Date:** 2026-11-29  
**Live Domain:** `https://www.calculatorship.in/`  

---

## 1. Actual Production Deployment State (Evidence-Based)

| Artifact / Endpoint | `main` (`04bd5740`) | Live Production (`calculatorship.in`) | Working Tree (Current) |
|---|---|---|---|
| **CSS / JS Asset Version** | `style.css?v=2.2` / `theme.js?v=2.2` | `style.css?v=6.0` / `theme.js?v=6.0` | `style.css?v=8.0` / `theme.js?v=8.0` |
| **`/guides/tax-planning`** | Missing (`0` guides) | `404` | Exists (`guides/tax-planning.html`) |
| **`/fonts/inter.woff2`** | Missing (`0` fonts) | `404` | Exists (`fonts/inter.woff2`) |
| **`/ads.txt`** | Missing in `main` | `200 OK` (`pub-7598871729388798`) | Exists (`pub-7598871729388798`) |
| **Deployment Headers** | — | `Server: cloudflare`, `x-vercel-cache: HIT` | — |

### Conclusions
1. **No `.github/` Auto-Deploy Workflows:** `.github` does not exist in the repository.
2. **Live Site Does NOT Match `main` (`04bd5740`) or Working Tree (`v=8.0`):** Live production is serving an **intermediate `v=6.0` Vercel deployment** (likely pushed via Vercel CLI or an earlier untracked state) that has `ads.txt` and `v=6.0` assets, but lacks `guides/*.html`, `fonts/*.woff2`, and `v=8.0` design/content fixes.
3. **Action Required (Owner Only — Not Executed):** Commit the working tree cleanly to `research-rewrite` (or a release branch), merge to `main`, and deploy to Vercel so production matches the audited codebase.
