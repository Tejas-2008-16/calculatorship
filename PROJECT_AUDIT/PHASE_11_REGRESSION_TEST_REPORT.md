# PHASE 11 — REGRESSION TEST REPORT

**Date:** 2026-11-29  

| Check | Status | Scope & Notes |
|---|---|---|
| `node tests/calculators.test.js` | **COMPLETED LOCALLY — PASS (54 / 54)** | All formula & FY 2026-27 tax assertions pass |
| `python tests/test_redirects.py` | **COMPLETED LOCALLY — PASS** | 293 `301` redirects + 154 `sitemap.xml` URLs |
| `scratch/check_links_imgs.py` | **COMPLETED LOCALLY — PASS (0 / 0)** | 0 broken internal links, 0 broken local images |
| Chrome Local `v=8.0` Responsive QA | **COMPLETED LOCALLY — PASS** | `1440x900`, `768x1024`, `390x844`, `360x800`: 0 console errors |
| Live Production `v=8.0` / PageSpeed / GSC | **NOT VERIFIED** | Deployment prohibited in Phase 11; awaits owner manual upload |
