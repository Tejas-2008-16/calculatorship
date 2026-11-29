# PHASE 10.7 — OWNER RELEASE CHECKLIST

**Verdict:** **`READY AFTER SPECIFIC CORRECTIONS`**

- [ ] **1. Tighten AMFI Source Specificity / Anchor Text (Recommended Before Release):**
  - On `direct-vs-regular-mutual-funds.html` (L301) and `elss-tax-saving.html` (L286), replace the general `amfiindia.com/mutual-fund` link or qualify the surrounding text so it does not imply `/mutual-fund` establishes SEBI TER caps or ELSS 3-year lock-in rules.
  - On `budget-planner.html`, `goal.html`, `index.html`, `lumpsum.html`, `step-up.html`, and `swp-calculator.html`, update `"AMFI Knowledge Centre ... (verified ...)"` anchor text to `"AMFI Mutual Fund & SIP Overview"`.
- [ ] **2. Commit All Working-Tree Changes (`528+` files):** Using Git / GitHub Desktop / VS Code, stage and commit all audited files on `research-rewrite` (do NOT discard or reset).
- [ ] **3. Merge to `main` & Deploy to Vercel:** Push `main` to `origin` / deploy to Vercel production.
- [ ] **4. Verify Live Production Routes:** Confirm `HTTP 200` on `https://www.calculatorship.in/guides/tax-planning`, `/guides/sip-and-mutual-funds`, and `/fonts/inter.woff2` (which currently return `404` live).
- [ ] **5. Run Live PageSpeed Insights & Human/Legal Review:** Check Core Web Vitals on the deployed `v=8.0` build and review `REVIEW.md` / `LEGAL_REVIEW_REQUIRED.md` before manual AdSense submission.
