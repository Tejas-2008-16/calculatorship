# PHASE 10.6 — AMFI LINK FIX REPORT

**Verification Date:** 2026-11-29  
**Old Broken URL:** `https://www.amfiindia.com/investor-corner/knowledge-center/what-are-mutual-funds.html` (`HTTP 404`)  
**Verified Replacement URL:** `https://www.amfiindia.com/mutual-fund` (`HTTP 200`, no redirect, official AMFI Mutual Fund & SIP Data/Overview page)  

---

## 1. Affected HTML Files Updated (8 Files, 9 Occurrences)
Repo-wide search found `what-are-mutual-funds.html` in 8 HTML files (beyond the 3 originally listed):
1. `budget-planner.html` (L536)
2. `direct-vs-regular-mutual-funds.html` (L301)
3. `elss-tax-saving.html` (L286)
4. `goal.html` (L536)
5. `index.html` (L665)
6. `lumpsum.html` (L537)
7. `step-up.html` (L578)
8. `swp-calculator.html` (L176, L555)

## 2. Verification Summary
- **Remaining HTML occurrences of `what-are-mutual-funds.html`:** `0 / 155`
- **Replacement HTTP Status:** `200 OK` (`https://www.amfiindia.com/mutual-fund`, title: `SIP Collection Reaches ₹32,160 Crore in October 2026 | AMFI`)
- **Additional Note:** Historical audit logs (`PROJECT_AUDIT/CONTENT_SOURCE_REGISTER.csv`, `PHASE_10_SOURCE_VERIFICATION.csv`, `PHASE_10_5_*.md`) and `research/*.md` were left untouched per Phase 10.6 restrictions. Note that other legacy `/investor-corner/knowledge-center/*` and `/research-information/mf-data` URLs on AMFI also returned `404` during live probing and can be updated in a future pass if authorized.
