# Calculator Pages Verification (Batch 1: 3 Rebuilt Pages)

**Template used:** `cagr-calculator.html`  
**Viewports tested in Playwright:** `360px`, `768px`, `1280px`

| URL | HTTP status | title | canonical | cookie banners count | CSS loaded | console errors | overflow at 360px | test input | output | screenshot link |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `/cagr-calculator` (template) | 200 | CAGR Calculator India: Compound Annual Growth Rate Tool | `https://www.calculatorship.in/cagr-calculator` | 1 (banner) | Yes | 6 (external) | No | N/A | N/A | [cagr-calculator-360.png](docs/screenshots/cagr-calculator-360.png) |
| `/lumpsum` | 200 | Lumpsum Calculator India: One-Time Mutual Fund Return | `https://www.calculatorship.in/lumpsum` | 1 (via site.js) | Yes | 0 | No | ₹1,00,000 / 12% / 10 yrs | ₹3,10,585 | [lumpsum-360.png](docs/screenshots/lumpsum-360.png) |
| `/step-up` | 200 | Step-Up SIP Calculator India: Annual Top-Up Return | `https://www.calculatorship.in/step-up` | 1 (via site.js) | Yes | 0 | No | ₹10,000/mo / 10% step-up / 12% / 10 yrs | ₹34,54,845 | [step-up-360.png](docs/screenshots/step-up-360.png) |
| `/emi-calculator` | 200 | EMI Calculator India: Home, Car & Personal Loan EMI | `https://www.calculatorship.in/emi-calculator` | 1 (via site.js) | Yes | 0 | No | ₹10,00,000 / 9% / 10 yrs | ₹12,668/mo | [emi-calculator-360.png](docs/screenshots/emi-calculator-360.png) |
