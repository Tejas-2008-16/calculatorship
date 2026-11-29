# Image and Visual Asset Report

**Date:** 29 November 2026  
**Source Artwork:** `logo-light.svg`, `favicon.svg`, `og-image.webp`, and `6` original SVG diagrams in `MANUAL_UPLOAD_READY/diagrams/`.

---

## 1. Visual Asset Inventory (`MANUAL_UPLOAD_READY/`)

| Asset Path | Mapped Page(s) | Purpose & Verified Alt Text |
|---|---|---|
| `/diagrams/sip-compounding-flow.svg` | `/how-to-use-sip-calculator-complete-guide` | Illustrative SIP compounding flow showing ₹10,000 monthly for 10 years at 12% p.a. growing ₹12,00,000 invested to ₹23,23,391 |
| `/diagrams/direct-vs-regular-ter.svg` | `/direct-vs-regular-mutual-funds` | Illustrative 20-year TER impact showing ₹10,000 monthly SIP growing to ₹99,91,479 at 12% Direct vs ₹87,35,731 at 11% Regular |
| `/diagrams/elss-lockin-timeline.svg` | `/elss-tax-saving` | ELSS 3-year rolling SIP tranche lock-in timeline showing Jan, Feb, and Mar 2026 installments unlocking in Jan, Feb, and Mar 2029 |
| `/diagrams/emi-amortization-split.svg` | `/emi-calculator` | Reducing-balance EMI amortization split for ₹50L at 8.5% over 20 years comparing Year 1, Year 10, and Year 20 principal vs interest |
| `/diagrams/income-tax-fy26-27-flow.svg` | `/income-tax-calculator` | FY 2026-27 New Tax Regime zero-tax flow showing ₹12,75,000 gross salary minus ₹75,000 standard deduction equals ₹12,00,000 taxable with ₹0 tax via Section 87A rebate |
| `/diagrams/budget-50-30-20.svg` | `/50-30-20-rule-india` | 50-30-20 monthly budget rule illustration on ₹75,000 take-home pay: ₹37,500 Needs, ₹22,500 Wants, and ₹15,000 Savings |
| `/logo-light.svg` | All `155` pages (header & footer) | Calculatorship brand wordmark (`#0F172A`, `#00875A`, `#00D09C`) |
| `/og-image.webp` | Social / JSON-LD metadata | Open Graph preview image (`1200x630` standard) |

## 2. Image Quality & Technical Verification
- **Broken local images (`check_links_imgs.py`):** `0` across all `155` HTML pages.
- **Missing `alt` attributes (`final_transformation_audit.py`):** `0` across all `155` HTML pages.
- **Stock Photo Policy:** Zero random decorative stock photos used; all educational diagrams are original brand-matched SVGs.
