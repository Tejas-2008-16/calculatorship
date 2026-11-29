# FINAL REGRESSION TEST REPORT

**Test Date:** 2026-11-29 (Executed after final Phase F SVG diagram edits)  

| Suite / Check | Result | Scope |
|---|---|---|
| `node tests/calculators.test.js` | **PASS (54 / 54)** | All reference math & FY 2026-27 tax assertions (0 tolerance violations) |
| `python tests/test_redirects.py` | **PASS** | 293 `301` redirect rules + 154 `sitemap.xml` URLs |
| `scratch/check_links_imgs.py` | **PASS (0 / 0)** | 0 broken internal links, 0 broken local images (including all 6 `/diagrams/*.svg` embeds) |
| Chrome Local `v=8.0` QA (`127.0.0.1:8765`) | **PASS** | Tested `1440x900`, `768x1024`, `390x844`, `360x800`: 0 console errors, `/fonts/inter.woff2` & `/diagrams/*.svg` HTTP 200 |
| Lighthouse / PageSpeed Insights | **NOT VERIFIED** | `lighthouse` CLI not installed locally; run live PSI after Vercel deploy |
