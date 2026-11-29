# Phase 12 Page Priority Report

**Full Matrix:** [PHASE_12_PAGE_PRIORITY_MATRIX.csv](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/reports/phase-12/PHASE_12_PAGE_PRIORITY_MATRIX.csv)

---

## 1. Tier Distribution (`306` Rows from `Pages.csv`)

| Priority Tier | Row Count | Definition / Action |
|---|---:|---|
| `P0` | 40 | Highest impression/click pages & core calculators requiring immediate audit/optimization |
| `P1` | 7 | High-potential secondary pages with clear query demand |
| `P2` | 20 | Supporting guides and calculators |
| `P3` | 239 | Low-impression tail pages and `169` `.html` / legacy consolidated URL variants |

---

## 2. URL Variant Consolidation Findings

- **`169` of `306` GSC URLs** are `.html` extensions (`/lumpsum.html`, `/goal.html`, `/fd-calculator.html`, `/step-up.html`, `/budget-planner.html`) or legacy slugs (`/how-to-build-1-crore-corpus-30000-salary-india`, `/what-is-flexi-cap-fund-india-beginners`, etc.).
- **Resolution Status:** Already handled locally via `vercel.json` (`"cleanUrls": true` + `293` `301` redirect rules) and self-referencing canonical `<link rel="canonical">` tags without `.html`. They still appear in GSC because live production has not yet received the `v=8.0` / Phase 11–12 package.
