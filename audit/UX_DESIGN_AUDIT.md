# CalculatorShip — UX, Visual Design & Accessibility Audit (`UX_DESIGN_AUDIT.md`)

**Audit Date:** 27 November 2026  
**Benchmark Spec:** [.agents/skills/calculatorship-design-system/SKILL.md](../.agents/skills/calculatorship-design-system/SKILL.md) & [audit/DESIGN_SYSTEM.md](./DESIGN_SYSTEM.md)  
**Baseline Evidence:** Live Chrome measurements across Desktop (`1440x900`), Tablet (`768x1024`), and Mobile (`375x812`) captured in Phase 0 (`phase0_live_report.json` + 30 screenshots).

---

## 1. Visual Identity & Design Token Alignment Gaps

While `v7.0` (`style.src.css`) moved the stylesheet away from warm cream `#F4F1EA` toward cool mist bands (`#F3F6FA`) and deep navy (`#0B2545`), it remains **incomplete and inconsistent** against the formal `calculatorship-design-system` skill:

1. **Brand Token Divergence (`style.src.css` vs `tokens.css`):**
   - `style.src.css:41` sets `--accent: #0E4D7B` and `--bg-band: #F3F6FA`, whereas the standardized design system separates `--brand-primary: #0B2545`, `--brand-secondary: #0E4D7B`, `--brand-accent: #047857` (Rupee Emerald matching `/logo-light.svg`), and `--bg-band: #F4F7FA`.
   - `style.src.css:50–51` aliases `--emerald-dark` to `#0E4D7B` instead of deep emerald `#065F46`, creating semantic confusion across `85+` inner pages.
2. **Dark-Hero `.math-formula` White-on-Gray Contrast Failure (`fd-calculator.html:282`):**
   - `.calc-hero` (`style.src.css:536`) overrides `--text-primary: #FFFFFF`.
   - Inside `fd-calculator.html:282`, `<span class="math-formula">A = P × (1 + r / 400)<sup>4t</sup></span>` inherits `background: var(--bg-band)` (`#F3F6FA`) + `color: var(--text-primary)` (`#FFFFFF` from `.calc-hero`!). Result: **white formula text on a pale gray box (~1.08:1 contrast — completely illegible)**.
3. **10 Dark-Hero `<h1>` Inline Overrides & Synthetic Bold (`font-weight: 800`):**
   - `cagr-calculator`, `compound-interest-calculator`, `epf-calculator`, `gratuity-calculator`, `gst-calculator`, `hra-calculator`, `in-hand-salary-calculator`, `inflation-calculator`, `nps-calculator`, and `simple-interest-calculator` carry hardcoded `style="font-size:2.2rem; font-weight:800; color:var(--text-primary); margin-bottom:0.5rem;"` on `<h1>` inside `.calc-hero`. Because self-hosted `/fonts/inter.woff2` only defines `400` and `600 700` weights (`style.src.css:7–23`), `weight: 800` triggers synthetic faux bold distortion.
4. **`13` Undefined CSS Custom Properties & Hardcoded Dark-Mode-Breaking Hex Colors:**
   - **13** token names referenced in HTML pages are missing from `:root` in `style.src.css` (`--border` in `14` files including `step-up.html`, `--slate-soft` `11`, `--link-color` `10`, `--emerald-bright` `9`, `--brand` `3`, `--gold` `3`, `--surface-hover` `3`, `--surface-subtle` `3`, `--card-bg` `2`, `--primary` `2`, `--gold-bright` `1`, `--steel` `1`, `--surface-raised` `1`).
   - **85** files inline light backgrounds (`#f0fdf4`, `#ECF7F2`, `#FAFBF9`, `#f1f5f9`) and **111** files inline dark text hexes (`#78350f` dark amber inside `.educational-disclaimer` on `about.html:143`, `contact.html:143`, `author.html:161`; `#166534` on `how-gold-price-is-decided-in-india-guide.html:286`; `#dc2626` on `in-hand-salary-calculator.html:293`). In `[data-theme="dark"]` (`#09111A` / `#121F2D`), `#78350f` and `#166534` fail contrast (`~2.0:1`).
   - **6** guides retain loud `#22c55e` border boxes (`how-gold-price-is-decided-in-india-guide.html:284`, `stock-average`, `home-loan-balance-transfer`, `how-to-apply-ipo`, `income-tax-act-2025`, `muhurat-trading`) clashing with Sovereign Navy / Rupee Emerald.

---

## 2. Layout, Navigation & Component UX Defects (Verified in Screenshots)

1. **Above-the-Fold Push & Duplicate Hero Copy (`/budget-planner`):**
   - `budget-planner.html:282–286` stacks **two redundant summary paragraphs** (a 75-word `<p class="lead">` plus a second `<p>Structure your take-home salary...</p>`) beneath a 4-span byline and disclaimer inside `.calc-hero`, pushing the `.calc-grid` workbench downward on `1440x900` desktop and `375x812` mobile.
2. **Broken 3-Slice Donut & Identical Legend Swatches (`budget-planner.html:356–365, 720–726`):**
   - The `50-30-20` SVG renders only `#donut-segment` (`Savings: 20%`) over a single background `.donut-ring`, visually collapsing Needs (`50%`) and Wants (`30%`) into one track, while **all 3 legend dots** (`:362–364`) share `background: var(--accent)` (blue) — making the legend unusable for color-coded reading.
3. **Calculator Switcher Clipping & Missing Hub Link (`.calc-switcher-bar`):**
   - `budget-planner.html:288–301`, `step-up.html:287–300`, `fd-calculator.html:285–298`: Displays 12 fixed links in an `overflow-x: auto; scrollbar-width: none` container with no scroll-fade affordance and no pinned `"All Tools"` link. On `768px` tablet and `375px` mobile, `"Loan EMI"` and `"50/30/20 Budget"` clip abruptly at the right viewport edge.
4. **Desktop & Mobile `#cs-cookie-banner` Overlap (`phase0_live_report.json`):**
   - Full-width `.cs-cookie-sheet` (`style.src.css:1375–1385`) takes `57px` on desktop (`1440x900`) — sitting directly over bottom action rows (`Copy result summary`) on compact views — and expands to **`123px` (`15.1%` of `812px` mobile viewport)** on `375x812` mobile (`phase0_live_report.json:34`).
   - `.back-to-top` (`bottom: 72px`, `style.src.css:1359`) collides vertically with the `123px` mobile cookie bar whenever visible.
5. **Inconsistent Calculator Shell Templates Across 31 Tools:**
   - Primary tools (`index.html`, `step-up`, `fd-calculator`, `lumpsum`, `budget-planner`, `emi-calculator`, `income-tax-calculator`) use `.calc-hero.has-overlap` + `.calc-switcher-wrapper` + `.calc-grid` + `.cs-share-btn` (`Copy result summary`), whereas secondary dedicated tools (`epf-calculator.html:281`, `in-hand-salary-calculator.html:272`, etc.) use `.calc-results`, different field widths, no `Copy result summary` injection (because `initShareResult()` targets `.calc-summary-card`, `theme.src.js:311`), and `14` tools omit `clamp` validation.
6. **Remaining Generic-Template Chrome & Misplaced Institutional Copy:**
   - **6 Topic Hubs (`guides/*.html`):** Still output literal middot `<span>•</span>` separators (`guides/gold-and-sgb.html:177`) hidden via CSS only on `.article-byline`, plus raw `•` or `|`.
   - **`about.html:143–144`, `contact.html:143–144`, `author.html`:** Embed `"Mutual fund investments are subject to market risks"` inside site-about/contact disclaimers instead of neutral organizational scope notices.
   - **Duplicate Bylines (`9` guides) & Premature Grid Closure (`5` guides):** E.g., `how-gold-price-is-decided-in-india-guide.html:260–279` renders **3 date lines** (`22 Oct 2026`, `23 November 2026`, and `"By Tejas, Calculatorship | Published: 22 Oct 2026 | Last updated: 22 Oct 2026 | 12 min read"`).
   - **Nav Backdrop Blur:** `.site-header` (`style.src.css:232–233`) and `.cs-search-modal` (`:442`) apply `backdrop-filter: blur(...)` unnecessarily; `.nav-toggle` hamburger height (`18px` visual bar inside `44px` button) and search button (`min-height: 36px` desktop vs `44px` target recommendation) need standardization.

---

## 3. Responsive Breakpoint Matrix (5 Device Tiers)

| Tier | Viewport Checked | Observed Behaviour & Gaps |
|---|---|---|
| **Small Mobile** (`<= 480px`) | `375x812` (Phase 0 live Chrome) | `0px` document overflow (`sw=375, iw=375`). `.cs-cookie-sheet` wraps into `123px` tall bottom blocker; `.calc-switcher-bar` clips right tabs invisibly; footer stretches to `1,402px`; search button drops to `40px` (`< 44px` touch target). Range slider `height: 26px` is below `44px` recommended touch target. |
| **Large Mobile** (`481–767px`) | CSS inspection (`style.src.css:1448–1457`) | `.calc-grid` switches to 1 column cleanly; `.calc-input-box` stays `max-width: 182px` instead of widening cleanly for finger tap if labels wrap. |
| **Tablet** (`768–960px`) | `768x1024` (Phase 0 live Chrome) | `0px` horizontal overflow (`sw=761, iw=768`). `.calc-grid` holds 2 columns side-by-side (`1.06fr : 1fr`) cleanly, though switcher tabs overflow right without indicator; mobile hamburger drawer opens fixed `top: 62px`, `bottom: 0`. |
| **Laptop** (`961–1279px`) | CSS inspection (`style.src.css:238–315`) | Full horizontal nav renders, `.nav-dropdown-menu.nav-mega` offsets `left: -60px` (`width: 640px; max-width: 92vw`), sticky sidebar (`290px`) sticks at `top: 82px`. Need Playwright runtime check at `1024px` in Phase 7 to verify dropdown bounds. |
| **Large Desktop** (`>= 1280px`) | `1440x900` (Phase 0 live Chrome) | `0px` overflow (`sw=1433, iw=1440`). Header (`63px`), `.calc-hero` + switcher fit above fold on main tools, `.cs-cookie-sheet` (`57px`) still overlays bottom bar edge on initial load. |

---

## 4. WCAG 2.1 AA Accessibility Audit

| Requirement | Current State | Remediation Required |
|---|---|---|
| Contrast (`>= 4.5:1` body, `>= 3:1` UI) | **FAIL** on `fd-calculator.html:282` (`#FFF` on `#F3F6FA`), `#78350f` & `#166534` in dark mode (`85/111` files), `#CBD8E6` fine overall in `.calc-hero` | Fix dark-hero `.math-formula` rule, remove inline hex colors (`#78350f`, `#166534`), switch secondary `.calc-results` to design tokens |
| Keyboard & Focus Trap | `.main-nav` mobile drawer (`theme.src.js:85–101`) & `#cs-open-search` modal (`:259–275`) support `Escape`, **but Search modal lacks focus loop/trap & focus restoration on close** | Trap `Tab` inside `.cs-search-dialog` and restore focus to trigger on `Escape`/close |
| Programmatic Labels & Errors | Core inputs use `<label for>`, but **`9`+ calculators** lack range-clamping error announcement (`role="status"` / `aria-invalid`); `155` files have decorative `<svg>` elements lacking `aria-hidden="true"` (`404.html`, footer back-to-top, source icons) | Add `aria-hidden="true"` to all decorative SVGs; implement accessible inline min/max hint status slots |
| Semantic Landmarks & Headings | **5** pages miss `#main-content`; **40** elements sit outside `<main>`; **29** pages skip heading levels (`h1->h3`, `h2->h4`); **26** visible naked comment strings pollute AT DOM trees | Move all sections inside `<main id="main-content">`, repair headings, strip naked comments |
| Reduced Motion | **Missing** `@media (prefers-reduced-motion: reduce)` across `style.src.css` & `theme.src.js` (`scrollTo({ behavior: 'smooth' })`) | Add CSS reduced-motion override & respect `matchMedia('(prefers-reduced-motion: reduce)')` in JS |
