# Redesign Quality & Responsive Report

## Responsive Overflow Checks (`tools/responsive_check.mjs`)
- **Viewports tested:** 320, 360, 390, 414, 768, 834, 1024, 1280, 1440, 1920 px
- **Routes tested:** `/index.html`, `/calculators.html`, `/sip.html`, `/blog.html`, `/80c-deductions-guide.html`, `/about.html`
- **Result:** **60 / 60 passed** (`scrollWidth <= innerWidth` on all routes and widths).
- **Fix applied:** Added `overflow-x: clip` on `html, body` and `max-width: 100%; overflow-x: auto` on `table` in `assets/css/base.css` to prevent wide tables from overflowing mobile viewports.

## Calculator Regression (`tools/calc_regression.mjs`)
- **SIP:** Invested `₹12,00,000`, Growth `₹11,23,391`, Total `₹23,23,391` — **PASS**
- **Lumpsum:** Invested `₹1,00,000`, Returns `₹2,10,585`, Total `₹3,10,585` — **PASS**
- **EMI:** Monthly `₹43,391`, Interest `₹54,13,879`, Total `₹90,24,629` — **PASS**
- **FD:** Invested `₹5,00,000`, Returns `₹2,07,389`, Total `₹7,07,389` — **PASS**
- **PPF:** Invested `₹22,50,000`, Returns `₹18,18,209`, Total `₹40,68,209` — **PASS**
- **Income Tax:** New `₹97,500`, Old `₹1,40,400`, Diff `New Regime saves ₹42,900` — **PASS**
