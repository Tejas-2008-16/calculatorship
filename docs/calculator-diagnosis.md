# Calculator Diagnosis & Homepage Widget Audit

**Branch:** `fix/consolidate`  
**Note:** Legacy calculator files were removed in `ee6f12d`. Live Vercel preview could not be opened from the offline environment; local Playwright checks were run at `360px`, `768px`, and `1280px`.

---

## 1. Calculators Present on Homepage Widget (`/?calc=...`)
- `sip` (SIP + Step-Up)
- `lumpsum`
- `emi`
- `fd`
- `tax` (Income Tax)

## 2. Calculators Missing from Homepage Widget ("To Build Later")
Do **not** restore legacy pages for these; keep them out of `sitemap.xml` and navigation until built on the current template:
- `rd` (`/rd-calculator`)
- `swp` (`/swp-calculator`)
- `ppf` (`/ppf-calculator`)
- `goal` (`/goal`)
- `budget-planner` (`/budget-planner`)
- `salary-hike` (`/salary-hike-calculator`)
- `cumulative-fd` (`/cumulative-fd-calculator`)
- `sgb` (`/sgb-calculator`)

## 3. Pilot Page (`/emi-calculator`)
- Built from `cagr-calculator.html` (same `<head>`, shared CSS, header, nav, footer, single cookie banner via `site.js`, single AdSense include).
- Playwright local check (`360px`, `768px`, `1280px`): HTTP `200`, CSS loaded, `0` console errors, `0` horizontal overflow, `₹10,00,000 / 9% / 10 yrs` = `₹12,668/mo`.
- Screenshots: `docs/screenshots/emi-calculator-360.png`, `emi-calculator-768.png`, `emi-calculator-1280.png` next to `cagr-calculator-*.png`.
