# Site Rebuild Plan (`fix/site-rebuild-v3`)

Branch: `fix/site-rebuild-v3` (from `origin/main`)

## Phases
1. **Phase 1 — Root Cause:** Inspect `vercel.json` redirects and document working page structure vs legacy calculators in `docs/diagnosis.md`.
2. **Phase 2 — Shared Calculator System (Pilot: `/emi-calculator`):** Extract pure calculator math into `/assets/calculators.js` with tests, build `/emi-calculator` from `/cagr-calculator` template, remove `/emi-calculator` redirects, and verify on Vercel preview.
3. **Phase 3 — Remaining Calculators (3 batches):** `sip`, `lumpsum`, `fd`, `income-tax`, `step-up`, `goal`, `cumulative-fd`, `rd`, `swp`, `ppf`, `budget-planner`, `salary-hike`, `sgb`, plus full internal link and sitemap updates.
4. **Phase 4 — SEO / AEO / GEO:** Complete metadata, structured sections, JSON-LD, primary-source verification in `docs/research/calculators.md`, and clean `sitemap.xml`.
5. **Phase 5 — Legal-Safe Wording:** Manual copy review and `docs/legal-copy-changes.md`.
6. **Final Check:** Preview crawl, Lighthouse scores, and `docs/final-report.md`.
