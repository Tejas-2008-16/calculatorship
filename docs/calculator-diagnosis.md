# Calculator Diagnosis

Diagnosed from `index.html`, `cagr-calculator.html`, `site.js`, `calculators.js`, and headless Chromium (Playwright) against `https://www.calculatorship.in/` and `https://www.calculatorship.in/cagr-calculator` at `360px` and `1280px`.

## 1. Calculators in the Homepage Widget (`#home-calc-widget`)

The homepage widget in `index.html` (`#home-calc-widget`) has **5 calculators** (tabs):

1. `sip` — SIP Calculator
2. `lumpsum` — Lumpsum Calculator
3. `emi` — EMI Calculator
4. `fd` — FD Calculator
5. `tax` — Income Tax Calculator

### To Build Later (Not in Homepage Widget)

The following calculators do not exist in `#home-calc-widget` and stay out of `sitemap.xml` and navigation until built:
- `step-up` (Step-Up SIP)
- `goal` (Goal Planner)
- `cumulative-fd-calculator`
- `rd-calculator`
- `swp-calculator`
- `ppf-calculator`
- `budget-planner`
- `salary-hike-calculator`
- `sgb-calculator`

## 2. Where Widget JS and CSS Live

- **Widget HTML:** `index.html` lines 120–163 (`<section class="v3-calc-section" id="calc-platform">` containing `#home-calc-widget`, `.calc-tabs`, `#hc-inputs`, `.calc-result-box`).
- **Widget JS:** `site.js` (initializes `#home-calc-widget`, handles `?calc=...` query param, tab switching, slider/input sync, and calculation formulas) and `calculators.js` (also references `#home-calc-widget`).
- **Widget CSS:** Shared stylesheets `/assets/css/calculator.css`, `/assets/css/components.css`, `/style.css`, and `/assets/css/v3-editorial.css`.

## 3. How `/cagr-calculator` Includes Shared Assets & Layout

- **Head / Consent / AdSense:**
  - Google Consent Mode v2 default-denied inline script.
  - AdSense script: `https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7598871729388798` (`async`, `crossorigin="anonymous"`).
- **Shared CSS (in order):**
  1. `/assets/css/tokens.css`
  2. `/assets/css/base.css`
  3. `/assets/css/components.css`
  4. `/assets/css/calculator.css`
  5. `/style.css`
  6. `/assets/css/v3-editorial.css`
- **Header & Footer:** Standard site header (`<header class="site-header">`) and footer (`<footer class="site-footer">`).
- **Cookie Banner:** Single `#cs-cookie-banner` (`aside.cs-cookie-sheet`).
- **Scripts:** `<script defer src="/site.js"></script>` and `<script type="module" src="/assets/js/site.js" defer></script>`.

## 4. Playwright Browser Verification (360px & 1280px)

| Page | Viewport | `scrollWidth <= innerWidth` | Cookie Banners | Body Font | Header Bg | Footer Bg | Screenshot |
|---|---|---|---|---|---|---|---|
| `/` | 360px | `360 <= 360` | 0 | `Inter, system-ui, ...` | `rgb(255, 255, 255)` | `rgb(0, 0, 0)` | `docs/screenshots/home-360.png` |
| `/` | 1280px | `1280 <= 1280` | 0 | `Inter, system-ui, ...` | `rgb(255, 255, 255)` | `rgb(0, 0, 0)` | `docs/screenshots/home-1280.png` |
| `/cagr-calculator` | 360px | `360 <= 360` | 1 | `Inter, system-ui, ...` | `rgb(255, 255, 255)` | `rgb(0, 0, 0)` | `docs/screenshots/cagr-360.png` |
| `/cagr-calculator` | 1280px | `1280 <= 1280` | 1 | `Inter, system-ui, ...` | `rgb(255, 255, 255)` | `rgb(0, 0, 0)` | `docs/screenshots/cagr-1280.png` |
