# Performance and Responsive QA Report

## 1. Asset & Performance Hygiene
- Self-hosted `/fonts/inter.woff2` preloaded in `<head>` (zero external Google Fonts requests).
- Critical above-the-fold CSS inlined (`<style id="critical-css">`) paired with `style.css?v=8.0` and `theme.js?v=8.0`.
- All 6 original SVG diagrams in `diagrams/` verified locally (`0` broken local images across `155` pages).
- Note: Lighthouse CLI is not installed in the local environment; responsive rendering, console errors, and asset status codes were verified directly in Chrome DevTools against `http://127.0.0.1:8765/`.

## 2. Chrome DevTools Responsive QA (`127.0.0.1:8765`)
| Page Tested | Viewports | HTTP & Local Assets | Console Errors | Layout Result |
|---|---|---|---|---|
| `/` (Homepage SIP Calculator) | `1440x900`, `768x1024`, `390x844`, `360x800` | `200 OK`, all local assets `200` | `0` | Clean two-column desktop & stacked mobile layout; no overflow |
| `/emi-calculator.html` | `1440x900`, `390x844` | `200 OK`, SVG diagram `200` | `0` | Clean calculator inputs, results, and responsive stack |
| `/dividend-income-tax-india-guide.html` | `1440x900`, `768x1024`, `390x844`, `360x800` | `200 OK`, all local assets `200` | `0` | `₹10,000` TDS threshold rendered cleanly; no clipping |
| `/nifty-50-index-fund-guide-india.html` | `1440x900`, `390x844` | `200 OK`, all local assets `200` | `0` | Updated title & `/lumpsum` link rendered cleanly |
| `/sovereign-gold-bond-sgb-guide-india.html` | `1440x900`, `390x844` | `200 OK`, all local assets `200` | `0` | `/sgb-calculator` sidebar links rendered cleanly |
