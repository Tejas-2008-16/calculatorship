# Responsive & Accessibility Report

## Fixes Applied (`styles/components.css`)
- **iOS Safari `100vh` fix:** Updated `.cs-drawer__panel` to `height: 100dvh`.
- **iOS Input Auto-Zoom fix:** Enforced `input, select, textarea { font-size: max(1rem, 16px); }`.
- **Long Indian Number Wrapping:** Added `overflow-wrap: anywhere; word-break: break-word; font-variant-numeric: tabular-nums;` to `.cs-result-card__value`.
- **Media & Table Overflow:** Added `svg, canvas { max-width: 100%; height: auto; }` and `.cs-table-wrap { width: 100%; overflow-x: auto; }`.
- **Touch & Keyboard:** All interactive controls enforce `min-height: 44px; min-width: 44px`, `:focus-visible` outlines, and keyboard focus trapping in the mobile drawer.

## Automated Verification
- **Playwright Suite:** [tests/responsive.spec.js](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/tests/responsive.spec.js) tests 8 representative routes across 10 viewports (`320`, `360`, `390`, `414`, `768`, `834`, `1024`, `1280`, `1440`, `1920`) asserting `document.documentElement.scrollWidth <= window.innerWidth`.
- **CI Workflow:** [.github/workflows/responsive.yml](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/.github/workflows/responsive.yml) runs both `tests/calculators.smoke.test.js` and `tests/responsive.spec.js` on PRs to `main`.
