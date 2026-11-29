# PHASE 10.5 — OWNER DEPLOYMENT CHECKLIST

**Final Verdict:** **`2. READY AFTER SPECIFIC CORRECTIONS.`**

Do **not** commit or deploy until Step 1 below is completed:

- [ ] **1. Fix Broken `404` AMFI Link:** Replace `https://www.amfiindia.com/investor-corner/knowledge-center/what-are-mutual-funds.html` (verified `HTTP 404`) across `index.html`, `elss-tax-saving.html`, `direct-vs-regular-mutual-funds.html` (and any other HTML files containing it) with a verified `HTTP 200` AMFI URL.
- [ ] **2. Re-Run Local Verification:** Run `node tests/calculators.test.js` and `python tests/test_redirects.py`.
- [ ] **3. Commit All Working-Tree Changes:** Using Git / GitHub Desktop / VS Code, stage and commit all 520+ audited files on `research-rewrite` (do NOT discard or `git clean`).
- [ ] **4. Merge to `main` & Deploy:** Merge `research-rewrite` into `main` and push to `origin/main` (or trigger Vercel production deploy).
- [ ] **5. Verify Live Production Endpoints:** Confirm `HTTP 200` on `https://www.calculatorship.in/`, `/guides/tax-planning`, `/fonts/inter.woff2`, `/ads.txt`, and `/sitemap.xml`.
- [ ] **6. AdSense Gate:** Complete `PROJECT_AUDIT/PRE_APPLICATION_CHECKLIST.md` before manually submitting in AdSense.
