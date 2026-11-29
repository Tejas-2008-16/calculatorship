---
name: calculatorship-design-system
description: Dedicated visual design system, component architecture, Indian personal-finance UX rules, accessibility standards, and AdSense UI safety guidelines for Calculatorship (https://www.calculatorship.in). Activate whenever creating, modifying, reviewing, or auditing UI templates, CSS, calculators, articles, navigation, or trust pages on Calculatorship.
---

# Calculatorship Design System Skill

This skill governs all visual, layout, responsive, accessibility, and component decisions for **Calculatorship** ([https://www.calculatorship.in](https://www.calculatorship.in)). Follow every rule here across the entire website — never override palette, type, spacing, or component conventions on individual pages.

---

## 1. Brand Identity & Aesthetic Direction

- **Domain Subject:** Independent Indian personal-finance calculators and statutory educational guides covering SIPs, mutual funds, income tax (FY 2026-27), loans/EMIs, Fixed Deposits, PPF, EPF, SGBs, and budgeting.
- **Visual Character ("Ledger & Treasury Daylight"):**
  - Derived directly from CalculatorShip's existing SVG identity ([logo-light.svg](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/logo-light.svg) & [favicon.svg](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/favicon.svg)): Deep Sovereign Navy (`#0B2545`, `"Calculator"`) paired with Rupee Emerald (`#047857`, rising-bar icon & `"ship"` growth suffix) on Crisp Daylight Paper (`#FFFFFF`).
  - Feels like an Indian statutory financial reference workbench: calm, high-contrast, trustworthy, fast, structured around numbers and readable explanations, and welcoming to first-time earners without talking down.
  - **Anti-SaaS Mandate:** Calculatorship is a utility publication, not a fintech startup pitch deck or brokerage funnel. Never resemble a generic AI-generated landing page or affiliate lead-gen template.
- **Author & Honesty Identity:**
  - Site author: **Tejas Waghmare** (`/author`, contact `tejascopywrites@gmail.com`), independent student builder — never add fake regulatory registrations (SEBI/RBI/CA), fake awards, synthetic user counts, star ratings, or stock lifestyle photography.

---

## 2. Visual Design System & Token Specification

All styling MUST consume semantic CSS variables from `:root` and `[data-theme="dark"]` (reference implementation: `references/tokens.css`). Hardcoded hex values inside HTML `style="..."` attributes or page-specific `<style>` tags are prohibited.

### 2.1 Color System (WCAG AA Verified)

#### Light Theme (`:root` Default)
| Token | Value | Measured Contrast | Usage Rule |
|---|---|---|---|
| `--brand-primary` | `#0B2545` | `15.39:1` on white | Sovereign Navy — dark heroes, primary solid buttons, footer top borders |
| `--brand-secondary` | `#0E4D7B` | `8.87:1` on white | Treasury Steel — interactive links, active range fills, focus outlines, primary chart arc |
| `--brand-accent` | `#047857` | `5.48:1` on white | Rupee Emerald — net maturity totals, CAGR gains, positive trend badges |
| `--bg-page` | `#FFFFFF` | — | Main document canvas |
| `--bg-band` | `#F4F7FA` | — | Alternating bands, header breadcrumbs, table headers, sidebar panels, footer background |
| `--bg-surface` | `#FFFFFF` | — | Calculator workbench cards, dropdown menus, dialogs |
| `--bg-subtle` | `#EAEFF5` | — | Preset hover fills, subtle inactive chips, light inline code/formula pills |
| `--bg-header` | `rgba(255, 255, 255, 0.96)` | — | Sticky top navigation backdrop |
| `--hero-bg` | `#0B2545` | — | Compact architectural hero masthead |
| `--text-primary` | `#0D1B2A` | `17.39:1` on `#FFFFFF` | Headings, primary copy labels, input values, numeric figures |
| `--text-secondary` | `#334155` | `10.35:1` on `#FFFFFF` | Article paragraphs, list copy, breakdown labels |
| `--text-muted` | `#526273` | `6.26:1` on `#FFFFFF`, `5.82:1` on `#F4F7FA` | Dates, reading time, chart sub-labels, disclaimers, captions |
| `--hero-text` | `#FFFFFF` | `15.39:1` on `#0B2545` | Hero `<h1>`, hero links |
| `--hero-muted` | `#CBD8E6` | `10.63:1` on `#0B2545` | Hero lead sentences and hero byline metadata |
| `--hero-link` | `#93C5FD` | `8.53:1` on `#0B2545` | Interactive inline links inside dark heroes |
| `--btn-primary-bg` / `-fg` | `#0B2545` / `#FFFFFF` | `15.39:1` (`#38BDF8` / `#050C14` dark: `10.17:1`) | Solid primary action buttons (always paired via explicit inverse token) |
| `--border-soft` | `#DCE3EB` | — | Hairline structural grid lines, table borders, panel borders |
| `--border-medium` | `#BCC7D4` | — | Interactive input boxes, checkboxes, buttons, secondary borders |
| `--border-strong` | `#0D1B2A` | — | Top rules on schedule tables and site footer |
| `--status-success-fg` / `-bg` / `-border` | `#065F46` / `#ECFDF5` / `#A7F3D0` | `7.29:1` | Confirmed states, copy-success feedback, positive math summaries |
| `--status-warning-fg` / `-bg` / `-border` | `#92400E` / `#FFFBEB` / `#FCD34D` | `6.84:1` | Quarterly rate / FY transition advisories, statutory review notes |
| `--status-error-fg` / `-bg` / `-border` | `#B91C1C` / `#FEF2F2` / `#FECACA` | `6.47:1` | Out-of-range input validation errors, broken state alerts |
| `--status-info-fg` / `-bg` / `-border` | `#0E4D7B` / `#EBF3FA` / `#BFDBFE` | `8.25:1` | Neutral statutory definitions, worked formula explanations |
| `--chart-1` / `--chart-2` / `--chart-3` | `#0E4D7B` / `#047857` / `#D97706` | Distinct hues | Slice 1 (Principal/Needs), Slice 2 (Gain/Savings), Slice 3 (Tax/Wants) |
| `--chart-track` | `#CBD5E1` | — | Unfilled background track on SVG donuts |

#### Dark Theme (`[data-theme="dark"]`)
| Token | Value | Contrast / Role |
|---|---|---|
| `--bg-page` / `--bg-band` / `--bg-surface` / `--bg-subtle` | `#09111A` / `#0E1924` / `#121F2D` / `#182839` | Obsidian ledger surfaces (`#050C14` hero) |
| `--text-primary` / `--text-secondary` / `--text-muted` | `#F1F5F9` (`17.32:1`) / `#CBD5E1` (`11.23:1`) / `#94A3B8` (`6.50:1`) | High-legibility inverse typography |
| `--brand-secondary` (`--accent`) / `--brand-accent` (`--gain`) | `#38BDF8` (`7.78:1`) / `#34D399` (`8.67:1`) | Interactive blue accents & emerald positive totals |
| `--border-soft` / `--border-medium` | `#1E3246` / `#2E4760` | Crisp subtle separation without glowing borders |

**Dark-Hero Token Scoping Rule (CRITICAL):** Inside `.calc-hero` or `.article-header` (navy background), NEVER allow global light-theme `--text-primary` override (`#FFFFFF`) to combine with light surface `--bg-band` (`#F4F7FA`). Explicitly style `.calc-hero .math-formula` and `.article-header code` with `background: rgba(255, 255, 255, 0.14); border-color: rgba(255, 255, 255, 0.28); color: #FFFFFF;`.

### 2.2 Typography System

- **Font Stack:**
  - `--font-sans: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;` (self-hosted WOFF2 preloaded from `/fonts/inter.woff2`, `/fonts/inter-regular.woff2`, `/fonts/inter-semibold.woff2`; zero external Google Fonts network requests).
  - `--font-mono: ui-monospace, 'SFMono-Regular', Menlo, Consolas, monospace;` (strictly for algebraic formulas `.math-formula` / `.math-formula-block` and keyboard shortcuts `<kbd>` — NEVER for cosmetic eyebrows or category badges).
- **Numerals:** Every financial metric, currency input, schedule table cell, chart legend, and percentage MUST set `font-variant-numeric: tabular-nums;`. Format rupee outputs via `Intl.NumberFormat('en-IN')` (`₹12,34,567`).
- **Type Scale & Weights (Restrict weights to `400`, `500`, `600`, `700` to prevent synthetic bold distortion):**
  - `h1`: `clamp(1.65rem, 1.32rem + 1.15vw, 2.2rem)`, weight `700`, line-height `1.2`, tracking `-0.02em`
  - `h2`: `clamp(1.25rem, 1.12rem + 0.48vw, 1.55rem)`, weight `700`, line-height `1.25`, tracking `-0.015em`
  - `h3`: `1.08rem`, weight `600`, line-height `1.35`
  - `.lead` / Hero summary: `clamp(0.98rem, 0.94rem + 0.16vw, 1.08rem)`, weight `400`, line-height `1.6`
  - Body text: `clamp(1rem, 0.96rem + 0.16vw, 1.0625rem)` (`16px`–`17px`), weight `400`, line-height `1.65`, **max line length `68ch`** (`--measure`)
  - UI Labels & Form Headings: `0.92rem`, weight `600` (sentence case)
  - Tables / Captions / Disclaimers / Meta: `0.82rem`–`0.90rem` (never `< 12.8px` / `0.80rem`)

### 2.3 Spacing, Radii, Elevation & Layout Geometry

- **4px Spacing Scale:** `--sp-1: 4px`, `--sp-2: 8px`, `--sp-3: 12px`, `--sp-4: 16px`, `--sp-5: 20px`, `--sp-6: 24px`, `--sp-8: 32px`, `--sp-10: 40px`, `--sp-12: 48px`, `--sp-16: 64px`.
- **Border Radii (Hierarchical — no uniform rounded boxes):**
  - Inputs, buttons, tags, tables, math pills: `--radius-sm: 4px`
  - Calculator workbench, structural panels, callouts, article cards: `--radius-md: 6px`
  - Dropdown panels & search dialogs: `--radius-lg: 8px`
  - Slider thumbs, avatars & preset filter pills: `--radius-full: 9999px`
- **Elevation & Borders:** Structural panels use `1px solid var(--border-soft)` with `--shadow-none: none`. Box shadows are reserved ONLY for overlays (`--shadow-popover`, `--shadow-modal`).
- **Containers & Grid Widths:**
  - `--container-max: 1200px`
  - `--measure: 68ch` (editorial body copy, lists, prose blocks)
  - Desktop Calculator Split (`>= 768px`): `grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.95fr)` inside `.calc-grid`
  - Article Split (`>= 961px`): `grid-template-columns: minmax(0, 1fr) 290px`, `gap: 40px`

---

## 3. Component Design Guidelines

### 3.1 Header & Navigation (Desktop & Mobile)
- **Sticky Masthead (`64px` min-height):** Crisp single row inside `max-width: 1200px`: Brand mark on left -> grouped nav center (`Calculators` mega-dropdown grouped into Investing & Gold / FD & Small Savings / Tax, Salary & Loans, `Topic Hubs` dropdown, `Guides`, `Calculators Hub`, `About`, `Contact`) -> Utility cluster right (`Search /`, `Dark/Light` toggle, mobile hamburger `<= 960px`).
- **Logo Integrity:** Display `/logo-light.svg` (`height: 34px` desktop, `28px–31px` compact mobile, explicit `width` & `height` attributes to eliminate CLS) in light mode and swap to `/logo-dark.svg` in dark mode. Ensure `"SMART FINANCIAL TOOLS"` sub-label remains crisp and uncluttered.
- **Mobile Navigation (`<= 960px`):** Full-height slide-down panel anchored right under `.site-header` (`top: 64px`), keyboard-closable via `Escape`, displaying grouped calculator categories clearly without sub-menu clipping or overlapping controls.
- **Active States:** Current nav item shows `2px solid var(--brand-secondary)` bottom bar and `--brand-secondary` ink.

### 3.2 Homepage Architecture & Calculator Heroes
- **Above-the-Fold Calculator Imperative:** On calculator pages (especially `/` and `/step-up`), visitors MUST see H1, trust metadata, concise 1–2 line summary, the calculator switcher bar, and the interactive `.calc-grid` inputs + outputs immediately inside a standard `1440x900` desktop viewport.
- **Homepage 10-Section Flow (`index.html`):** Preserve useful existing content while organizing above-the-fold clarity cleanly in order: (1) Sticky Header -> (2) Compact Value-Proposition Hero -> (3) Primary Featured Interactive SIP Calculator + Switcher -> (4) Popular Calculators Strip (`Step-Up SIP`, `Income Tax FY 26-27`, `EMI`, `FD`, `PPF`, `50/30/20 Budget`) -> (5) Categorized Calculators Grid (`Investing`, `FD & Savings`, `Tax & Salary`, `Loans & Budgeting`) -> (6) How CalculatorShip Works (`Client-side math, statutory formulas, no login/OTP`) -> (7) Financial Education & Key Guides -> (8) Trust, Methodology & Editorial Transparency (`Tejas Waghmare`, official citations, `/editorial-policy`) -> (9) Relevant FAQs (`<details class="faq-item">` matching JSON-LD) -> (10) Unified 3-Column Footer.
- **Hard Vertical Cap on `.calc-hero`:** Keep `.calc-hero` concise (`H1` + single `.article-byline` + 1-sentence `.article-disclaimer-note` + 1 concise `<p class="lead">` of `<= 30` words; max rendered hero height `<= 210px` desktop / `<= 240px` mobile; no stacked duplicate paragraphs like seen on legacy `/budget-planner`). Move extended intro explanations cleanly below `.calc-grid`.
- **Calculator Switcher Bar (`.calc-switcher-bar`):** Wrap inside `.calc-switcher-shell` with a subtle right-edge `mask-image` scroll fade on the horizontally scrollable pill strip AND a pinned, flex-shrink-protected `"All 26 Tools"` link pill -> `/calculators` at the right edge so desktop and mobile (`375px`) users always see complete tool-hub access rather than a clipped tab edge.

### 3.3 Calculator Interface Components
- **Calculator Card Structure:** Unified split workbench (`.calc-grid`) with left input column (`.calc-card`) and right result breakdown (`.calc-summary-card`) separated by hairline `1px solid var(--border-soft)`.
- **Input Groups & Sliders:**
  - `.calc-field-header` pairs programmatic `<label for="...">` with `.calc-input-box` (`₹` prefix or `%` / `Yrs` suffix, `min-height: 44px`, `tabular-nums`, explicit `min`, `max`, `step`, and `inputmode="decimal"` / `"numeric"`).
  - Range slider uses `--range-pct` dynamic two-tone track fill (`height: 6px`), `20px` thumb (`>= 44px` hit target wrapper via vertical padding), and smooth keyboard arrow control.
  - Optional quick-preset chip buttons (`.calc-preset-chip`) placed cleanly directly under primary amount sliders (`₹5,000`, `₹10,000`, `₹25,000`, `₹50,000`), styled in sentence case without decorative icons.
  - Inline validation hint slot (`.calc-field-error`, `role="status"` / `aria-live="polite"`) turns `.calc-input-box` border `--status-error-fg` and explains valid min/max range in plain language if a user types invalid or out-of-bounds values.
- **Result Cards & Actions:**
  - Hierarchy: supporting breakdown metrics (`Invested Capital`, `Estimated Growth`, `Real Inflation-Adjusted Value` where supported) in `--text-primary` / `--brand-secondary` above a clearly emphasized hero figure (`.result-val.highlight` in `--brand-accent` emerald `#047857`, `clamp(1.45rem, 2.2vw, 1.8rem)`, weight `700`). Wrap summary results in `aria-live="polite"`.
  - `.calc-actions-row`: `"Copy result summary"` + `"Print / Save PDF"` buttons cleanly styled as secondary outline actions (`min-height: 44px`) with live confirmation feedback (`"Copied summary"`). Wrap primary actions in `@media print` `display: none`.
  - `<details class="formula-disclosure">`: `"Show formula, assumptions & methodology"` collapsible panel right below summary note.
- **Charts:**
  - SVG Donut / Allocation charts MUST assign distinct hues (`--chart-1`, `--chart-2`, `--chart-3`) matching their legend dots 1-for-1 (multi-segment rendering for 3-bucket tools like 50-30-20 Budget Planner, never 3 identical color dots). Include accessible `aria-label` or visually readable summary breakdown alongside SVG.
- **Calculation Schedules & Data Tables:**
  - Wrap every `<table>` in `.table-wrapper` (`overflow-x: auto; -webkit-overflow-scrolling: touch;`).
  - Top border `2px solid var(--border-strong)`, header band `--bg-band`, `tabular-nums` right-aligned numeric columns (`.num`), alternating subtle zebra shading (`--bg-band` at 40% opacity or clean hover state), `padding: 10px 14px`.

### 3.4 Article, Guide, Hub & FAQ Components
- **Single Metadata Strip Rule:** Display strictly **one** clean `.article-byline` inside `.article-header` (`Author: Tejas Waghmare` linked to `/author`, genuine `Published`, genuine `Last reviewed`, primary FY context or reading duration). Never stack a second eyebrow bar above `<h1>` AND a duplicate legacy bottom byline (`By Tejas, Calculatorship | ...`) below `<p class="lead">`.
- **Reading Measure & Structure:** `.article-main` keeps body paragraphs and lists capped at `max-width: 68ch` beside a `290px` sticky `.article-sidebar` (`Explore Related Guides` + `Financial Calculators` tool launcher).
- **Table of Contents (`.toc-box`):** Required on guides `>= 1,200` words; single clean numbered or bulleted `<ol>` / `<ul>` with native marker styling (`no double 1. 1.` numbering counters).
- **Callout Alerts, Badges & Educational Sections:** Replace legacy bright green (`#22c55e`) border cards with semantic `.callout-box` variants (`--info`, `--warning`, `--success`, `--example`) bounded by `1px` soft border + `3px` left accent bar. Status badges (`.meta-cat`, `.badge-fy`) MUST use sentence case (`font-size: 0.78rem`, `font-weight: 600`), subtle `4px` radius, and zero uppercase letter-spaced pill decoration.
- **Related Calculator Cards (`.related-calc-grid`):** Hairline `1px solid var(--border-soft)` ruled horizontal cells pairing crisp title, 1-sentence Indian formula scope, and direct link (`/step-up`, `/fd-calculator`, `/income-tax-calculator`), grouped cleanly inside guides without SaaS shadows or decorative trailing `→` arrows.
- **FAQs (`.faq-accordion`):** Native semantic `<details class="faq-item"><summary>Question</summary><div class="faq-answer">...</div></details>` using crisp `+`/`−` CSS toggles; question/answer text MUST match page `FAQPage` JSON-LD verbatim.
- **Official Sources Block (`.official-sources`) & Author Box (`.author-bio-card`):** Bottom-of-article card citing primary official URLs (`incometaxindia.gov.in`, `rbi.org.in`, `sebi.gov.in`, `amfiindia.com`, `epfindia.gov.in`, `indiapost.gov.in`) + concise grounded author attribution box.

### 3.5 Breadcrumbs, Legal/Trust Pages, Contact & Forms
- **Breadcrumbs:** Placed directly beneath `.site-header` in `--bg-band` strip (`Home / Section / Current Page`), wrapped cleanly on mobile with `aria-current="page"`.
- **Footer:** `.site-footer` in `--bg-band` with `2px solid var(--border-strong)` top rule, `logo-light/dark.svg`, 1-sentence factual mission tagline, **3 structured link columns** (`Calculators & Hubs`, `Topic Hubs`, `Policies & Transparency` covering all 9 trust pages + `/sitemap`), and bottom non-negotiable educational disclaimer + copyright line.
- **Trust & Legal Pages (`/about`, `/author`, `/contact`, `/privacy`, `/terms`, `/disclaimer`, `/editorial-policy`, `/corrections`, `/cookies`):**
  - Use centered single-column editorial reading layout (`max-width: 820px`, prose `68ch`) with clean headings and updated dates.
  - **Page-Appropriate Framing Rule:** NEVER display article/market-risk boxes (`"Mutual fund investments are subject to market risks..."`) on institutional About, Author, Privacy, Cookies, Terms, Editorial Policy, or Contact pages; use concise institutional identity/scope notes instead.
  - `/contact` features verified email `tejascopywrites@gmail.com` plus an honest client-side `mailto:` inquiry builder (explicitly labeled as opening the user's email app unless a real server endpoint is configured).
- **Newsletter Forms Rule:** Calculatorship has no backend subscription server. Do **not** include non-functional email newsletter forms or fake `"Subscribe for updates"` boxes anywhere.

### 3.6 Cookie Consent Banner (`#cs-cookie-banner`)
- Must NEVER obscure interactive primary buttons (`Copy result summary`, primary calculator inputs) on desktop load or dominate mobile screens (`<= 76px` single compact bar on `<= 767px`, plus `padding-bottom: 96px` on mobile main wrapper), using a sleek bottom-left floating corner card on desktop (`max-width: 440px; left: 20px; bottom: 20px;`) paired with compact `.calc-hero` (`<= 210px`) so right-column totals and primary CTAs (`Copy result summary`, `Print / Save PDF`) remain 100% unobstructed.

---

## 4. Responsive Breakpoints & Device Rules

Design and test every template across **all 5 viewport tiers**:

1. **Small Mobile (`<= 480px`, tested at `360px` & `375px`):** Single-column layout, stacked field header + full-width numeric input (`44px` min height), compact hero (`<= 240px`), single-column footer links, `0px` horizontal document overflow (`scrollWidth <= innerWidth`).
2. **Large Mobile (`481px–767px`):** Calculator workbench remains single column; footer shifts to `2` columns; search button displays icon-only cleanly.
3. **Tablet (`768px–960px`):** Hamburger drawer activates (`<= 960px`), calculator maintains split 2-column grid (if space allows `>= 768px`) with comfortable padding, guide sidebar drops cleanly below `.article-main` at full width.
4. **Laptop (`961px–1279px`):** Full horizontal top navigation & mega-dropdowns appear, sidebar (`290px`) sticks cleanly (`top: 82px`), fluid edge padding `clamp(16px, 2.5vw, 28px)`.
5. **Large Desktop (`>= 1280px`, tested at `1440x900`):** Content centered at `max-width: 1200px` with full calculator inputs + primary output + donut chart visible above the fold without scrolling.

---

## 5. Accessibility Requirements (WCAG 2.1 AA Floor)

1. **Keyboard Navigation:** All nav toggles, dropdown items, calculator preset chips, range sliders, FAQ `<details>`, search modal (`/` shortcut + `Escape` close + focus trap), and cookie buttons MUST be operable strictly by keyboard (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`, Arrow keys).
2. **Visible Focus States:** Global `:focus-visible { outline: 2px solid var(--brand-secondary); outline-offset: 2px; }` — NEVER remove outlines with `outline: none` without a higher-visibility replacement box-shadow/outline.
3. **Programmatic Labels & Live Regions:** Every `<input>` and `<select>` pairs an explicit `<label for>` + descriptive `aria-label`; live result summaries use `aria-live="polite"`; invalid numeric inputs announce range constraints in `role="status"`.
4. **Contrast Integrity:** Minimum `4.5:1` normal text, `3:1` large display / UI border controls (`input` borders >= `3:1` or distinct filled container boundaries) across BOTH light and dark themes.
5. **Semantic HTML:** Exactly one `<h1>` per page; ordered heading levels (`H1 -> H2 -> H3`, zero skipped levels); native `<header>`, `<nav>`, `<main>`, `<article>`, `<aside>`, `<footer>`, `<button type="button">` vs `<a href>`.
6. **Reduced Motion:** Honor `@media (prefers-reduced-motion: reduce)` by disabling smooth scroll animations and transitions (`transition-duration: 0.01ms !important`).

---

## 6. Explicit Quality Prohibitions (Zero-Tolerance List)

Any redesign page is automatically rejected if it contains:
- Inconsistent per-page brand colors or leftover inline hex overrides (`#22c55e`, `#d97757`, gradient purple blobs).
- Random mixed display fonts, web-font bloat, or synthetic `font-weight: 800/900`.
- Unnecessary background gradients, glassmorphism blur cards over colored orbs, or drop-shadow walls (`rgba(0,0,0,0.1)` under every section).
- Oversized dark heroes that push core calculators below a `1440x900` desktop fold.
- Cluttered multiple metadata strips (`Published` + `Last reviewed` + `By Tejas | ...` repeated on the same hero).
- Tiny text (`< 12.8px` / `0.80rem`) on legible UI copy, disclaimers, or labels.
- Excessive uniform `12px–16px` rounded SaaS cards chopping continuous prose.
- Generic AI chrome: warm `#F4F1EA` cream backgrounds, tracked-out ALL-CAPS eyebrows above every heading, middots (`•` or `·`) chaining meta strings, spaced em-dash titles (`TOOL — explanation`), or `→` arrows appended to button/link copy.
- Horizontal overflow on any viewport (`360px` to `1440px+`).
- Ads or ad placeholders styled to resemble calculator controls, blocking outputs, or reserving empty height (`min-height: 280px`) prior to AdSense approval.
- Fabricated testimonials, awards, user counters, ratings schema, or unverified return promises.

---

## 7. Pre-Signoff Page Design Review Checklist

Before marking ANY redesigned or updated CalculatorShip page complete, verify all 14 checks:

- [ ] **1. Single Token Source:** Uses CSS variables from `calculatorship-design-system`; zero page-local random colors or inline color overrides.
- [ ] **2. Logo & Theme Parity:** Renders crisp header/footer logos switching cleanly between `light` and `dark` themes (`>= 4.5:1` text contrast everywhere, including formulas inside dark heroes).
- [ ] **3. Clean Navigation & Footer:** Preserves working grouped header nav, mobile drawer, valid breadcrumbs, and uniform 3-column + disclosure footer.
- [ ] **4. Above-the-Fold Utility:** Calculator tool (on tool pages) or direct answer + TOC (on guides) starts cleanly in the first screen on `1440x900` and `375x812`.
- [ ] **5. Tabular INR Precision:** Outputs format with `en-IN` commas, `tabular-nums`, verified math, preset chips, and inline min/max error guidance.
- [ ] **6. Chart & Table Integrity:** Multi-segment charts use distinct tokens (`--chart-1..3`); all tables wrap horizontally inside `.table-wrapper`.
- [ ] **7. Zero Duplicate Meta Strips:** Strictly one `.article-byline` with accurate `Written by Tejas Waghmare`, real published/reviewed dates, and verified primary links.
- [ ] **8. Responsive Fit (`360px`–`1440px`):** Verified zero horizontal overflow (`scrollWidth <= innerWidth`) and `>= 44px` touch targets on controls.
- [ ] **9. Cookie Banner Non-Overlap:** Floating/compact `#cs-cookie-banner` never slices through primary calculator CTAs or mobile headings.
- [ ] **10. Accessibility Verified:** Keyboard tab order, `:focus-visible` outline, `aria-live` result regions, single `<h1>`, no skipped heading levels, reduced motion honored.
- [ ] **11. AdSense Policy Safety:** Zero unapproved `<ins>` containers reserving whitespace; zero ad slots beside interactive buttons or inputs; `ca-pub-7598871729388798`, GSC meta, and GA4 consent logic untouched.
- [ ] **12. Anti-AI Aesthetic Pass:** Zero cream `#F4F1EA`, zero ALL-CAPS decorative eyebrows, zero `•`/`→` chrome, zero fake testimonials/badges.
- [ ] **13. No-JS Content Access:** Full guide prose, methodology, FAQs, and primary worked tables render without requiring JavaScript execution.
- [ ] **14. Visual Screenshot Verified:** Live desktop (`1440px`) and mobile (`375px`) screenshots inspected for contrast, alignment, and hierarchy.
