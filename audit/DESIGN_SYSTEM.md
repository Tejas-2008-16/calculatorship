# CalculatorShip Design System Specification (Phase 1)

**Governed by Skill:** [.agents/skills/calculatorship-design-system/SKILL.md](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/.agents/skills/calculatorship-design-system/SKILL.md)  
**Canonical Tokens CSS:** [tokens.css](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/.agents/skills/calculatorship-design-system/references/tokens.css)  
**System Identity:** *Ledger & Treasury Daylight* (`Calculatorship`)  
**Status:** Design specification complete & self-tested via reference specimen (no production website redesign applied yet).

---

## 1. Brand Guidelines & Visual Direction

Calculatorship builds client-side Indian personal finance calculators and educational guides authored by **Tejas Waghmare** (`/author`, `tejascopywrites@gmail.com`). Its design language extends the existing SVG identity in [logo-light.svg](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/logo-light.svg) and [favicon.svg](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/favicon.svg):

- **Brand Pillars:**
  - **Sovereign Navy (`#0B2545`)**: Anchors masthead headers, headings (`#0D1B2A`), and primary actions (drawn directly from the navy wordmark `"Calculator"`).
  - **Rupee Emerald (`#047857`)**: Signals growth, maturity projections, and positive financial deltas (`>= 5.48:1` accessible sibling of the logo's `#00875A` rising-bar glyph and `#00D09C` `"ship"` highlight).
  - **Daylight Paper (`#FFFFFF`) & Cool Mist (`#F4F7FA`)**: High-legibility daylight paper surface for extended numerical tables and long tax/investing guides.
- **Tone & Anti-AI Restraint:** Zero generic SaaS gradients, zero warm-cream (`#F4F1EA`) defaults, zero ALL-CAPS eyebrow clutter, zero trailing `->` / `→` arrows, zero stacked metadata strips, zero fake user counters or brokerage CTAs.

---

## 2. Color Tokens (Daylight Default & Obsidian Dark)

All tokens below are defined in `:root` and `[data-theme="dark"]` inside [tokens.css](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/.agents/skills/calculatorship-design-system/references/tokens.css) and verified for WCAG 2.1 AA (`>= 4.5:1` body text, `>= 3:1` UI borders/large elements):

- **Core Brand & Controls:**
  - `--brand-primary: #0B2545` | `--brand-secondary: #0E4D7B` (`8.87:1` on white) | `--brand-accent: #047857` (`5.48:1` on white)
  - `--btn-primary-bg: #0B2545`, `--btn-primary-fg: #FFFFFF` (Light `15.39:1`) / `#38BDF8`, `#050C14` (Dark `10.17:1`)
- **Surfaces:**
  - Light: `--bg-page: #FFFFFF`, `--bg-band: #F4F7FA`, `--bg-surface: #FFFFFF`, `--bg-subtle: #EAEFF5`, `--hero-bg: #0B2545`
  - Dark: `--bg-page: #09111A`, `--bg-band: #0E1924`, `--bg-surface: #121F2D`, `--bg-subtle: #182839`, `--hero-bg: #050C14`
- **Typography Inks:**
  - Light: `--text-primary: #0D1B2A` (`17.39:1`), `--text-secondary: #334155` (`10.35:1`), `--text-muted: #526273` (`6.26:1`), `--hero-text: #FFFFFF` (`15.39:1`), `--hero-muted: #CBD8E6` (`10.63:1`), `--hero-link: #93C5FD` (`8.53:1`)
  - Dark: `--text-primary: #F1F5F9` (`17.32:1`), `--text-secondary: #CBD5E1` (`11.23:1`), `--text-muted: #94A3B8` (`6.50:1`), `--accent: #38BDF8` (`7.78:1`), `--gain: #34D399` (`8.67:1`)
- **Semantic Status & Multi-Series Charts:**
  - Success (`#065F46` on `#ECFDF5`), Warning (`#92400E` on `#FFFBEB`), Error (`#B91C1C` on `#FEF2F2`), Info (`#0E4D7B` on `#EBF3FA`).
  - Charts: `--chart-1: #0E4D7B` (Principal / Needs), `--chart-2: #047857` (Returns / Savings), `--chart-3: #D97706` (Tax / Wants), `--chart-track: #CBD5E1`.
- **Dark-Hero `.math-formula` Fix:** Inline formula badges inside `.calc-hero` or `.article-header` explicitly override `--bg-band` / `--text-primary` collision using `background: rgba(255, 255, 255, 0.14); border: 1px solid rgba(255, 255, 255, 0.28); color: #FFFFFF;`.

---

## 3. Typography, Spacing, Radii & Layout System

- **Fonts:** Self-hosted `Inter` (`400`, `500`, `600`, `700` via `/fonts/inter*.woff2` — avoiding synthetic `800` faux bold) + system `ui-monospace` strictly for formulas and `<kbd>` hints.
- **Numerical Integrity:** `font-variant-numeric: tabular-nums;` mandatory across result outputs, tables, inputs, and formula strips; Indian grouping (`en-IN`, e.g., `₹12,34,567`) enforced in JS formatters.
- **Type Scale:**
  - `H1`: `clamp(1.65rem, 1.32rem + 1.15vw, 2.2rem)`, `700`, `lh 1.2`
  - `H2`: `clamp(1.25rem, 1.12rem + 0.48vw, 1.55rem)`, `700`, `lh 1.25`
  - `H3`: `1.08rem`, `600`, `lh 1.35`
  - Body: `clamp(1rem, 0.96rem + 0.16vw, 1.0625rem)`, `400`, `lh 1.65`, `--measure: 68ch`
  - UI Labels: `0.92rem`, `600` (sentence case) | Meta/Tables/Footnotes: `0.82rem`–`0.90rem` (strict `>= 12.8px` floor).
- **4px Grid & Radii Hierarchy:** `--sp-1 (4px)` through `--sp-16 (64px)`. Inputs/buttons/tables use `--radius-sm: 4px`; structural cards/calculators use `--radius-md: 6px`; popovers/search dialog use `--radius-lg: 8px`; chips/thumbs use `--radius-full: 9999px`. Elevation shadows reserved exclusively for floating menus/modals (`--shadow-none` on static surfaces).

---

## 4. Component Specifications & Phase 0 Repairs Mapped

1. **Header & Navigation:** Sticky `64px` single-row desktop bar (`/logo-light.svg` <-> `/logo-dark.svg` at `34px` height), grouped 3-column mega dropdown (`Investing & Gold`, `FD & Small Savings`, `Tax, Salary & Loans`), `Topic Hubs`, `Guides`, `Calculators Hub`, `About`, `Contact`, `/` quick search modal, `Dark/Light` toggle, and full-screen accessible mobile drawer (`<= 960px`).
2. **Homepage (`10` Sections) & Calculator Heroes:** Compact `.calc-hero` (`<= 210px` desktop height: `H1`, 1 single `.article-byline`, 1 concise disclaimer, 1 summary sentence <= 30 words) keeps `.calc-switcher-shell` (with scroll fade + pinned `"All 26 Tools"` link pill) and the `.calc-grid` workbench cleanly above the `1440x900` fold. Long prose sits below the interactive tool.
3. **Interactive Calculator Workbench:**
   - Split 2-column `.calc-grid` (`1.15fr` inputs / `0.95fr` outputs) stacking smoothly below `768px`.
   - Paired numeric inputs (`>= 44px` height, `inputmode="numeric/decimal"`), dynamic `--range-pct` sliders, quick INR preset pills, optional inflation-adjustment toggle (`/step-up`), and inline validation feedback (`role="status"`).
   - Multi-segment SVG Donut/Bar visuals matching `--chart-1..3` legends 1-for-1 (fixing `/budget-planner` single-color dot issue), `aria-live="polite"` output region, `"Copy result summary"` + `"Print / Save PDF"`, `<details class="formula-disclosure">`, and scrollable `.table-wrapper` schedule.
4. **Articles, Topic Hubs & FAQs:** Single `.article-byline` (removing duplicate bottom pipe bylines across `9` legacy guides), semantic `.callout-box` panels (replacing `#22c55e` green inline styles), clean native `<ol>` TOC, `.related-calc-grid` hairline cards, native `<details class="faq-item">` accordions matching JSON-LD verbatim, `.official-sources`, and `.author-bio-card`.
5. **Legal, Contact, About & Cookie Sheet:** Centered `820px` editorial cards with `68ch` measure; About/Author/Policy pages carry neutral scope notices rather than `"Mutual fund investments are subject to market risks"`; zero fake newsletter forms; floating bottom-left corner `#cs-cookie-banner` on desktop (`max-width: 440px; left: 20px; bottom: 20px;`) and compact bar (`<= 76px`) on mobile so calculator CTAs are never overlapped.
6. **AdSense UI Safety:** Zero unapproved `.ad-container`/`ins.adsbygoogle` reserving blank space (fixing `salary-hike-calculator.html`), strict visual separation between controls and any future post-approval slots, `ca-pub-7598871729388798`, GSC verification, and consent-gated `G-0C93Q0VBQP` preserved untouched.

---

## 5. Responsive Breakpoints & Accessibility Checklist

- **5 Device Tiers:** Small Mobile (`<= 480px`, `360px`/`375px`), Large Mobile (`481px–767px`), Tablet (`768px–960px`), Laptop (`961px–1279px`), Large Desktop (`>= 1280px`, `1440x900`).
- **Accessibility Gate:** Keyboard-operable drawers/tabs/modals (`Escape` + focus management), visible `2px solid var(--brand-secondary)` `:focus-visible` rings, programmatic `<label>` + `aria-describedby` + `aria-live`, single `<h1>` hierarchy, zero horizontal scroll, `@media (prefers-reduced-motion: reduce)` honored, and full non-JS article readability.
