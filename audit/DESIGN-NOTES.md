# Design Research & Reference Editorial System Notes

Prepared prior to writing the Phase 4 stylesheet and shared layout templates for `https://www.calculatorship.in/`.

## 1. Reference Sites Studied & UX Patterns Selected

1. **GOV.UK Design System / MoneyHelper UK**
   - **Borrow:** Left-aligned reading flow capped at ~65–72ch (`68ch`), single clear primary answer upfront, calm off-white surface contrast (`#FAF9F6` / `#FFFFFF`), clear table borders and generous row padding, strict WCAG AA contrast (`>= 4.5:1`), visible last-reviewed dates and statutory basis before long prose, and structured multi-column footer containing every policy/legal page.
   - **Avoid:** Heavy top-banner alerts or multi-layer breadcrumbs cluttering mobile viewports.

2. **Zerodha Varsity (Modules & Chapters)**
   - **Borrow:** Clean editorial-book reading column (`68ch` max-width on body text), numbered section hierarchy, quiet gray borders around worked mathematical formulas and illustrative tables, predictable sticky/collapsible chapter outline (`TOC`), zero aggressive CTA popups blocking reading, and plain-spoken disclaimers integrated without screaming yellow-orange warning boxes.
   - **Avoid:** Overlong paragraphs exceeding 4–5 lines without a list, formula card, or comparison table.

3. **Groww & ClearTax Financial Calculators**
   - **Borrow:** Two-column desktop layout (`~54%` left inputs card + `~46%` right summary/chart panel) collapsing cleanly into stacked cards below `768px`; paired number input + range slider controls with `inputmode="decimal"` / `numeric` and `>= 44px` touch height; prominent INR formatted total output (`tabular-nums`); concise assumptions caption right below results; collapsible `"Show formula & methodology"` disclosure (`<details>`); and clean "Share / copy result" summary action.
   - **Avoid:** "Invest Now" brokerage funnels, promotional banners, multi-hue neon gradients, purple hero panels, sticky bottom bars stealing mobile reading area, and fake/placeholder ad containers reserving empty vertical space (`min-height: 280px` removed).

4. **Wise / Stripe Docs**
   - **Borrow:** Crisp hairline borders (`1px solid #E2E5E0`), restrained single accent color (`#0B5D3B` deep forest green for links, buttons, active slider tracks, and chart highlights), subtle tonal fills (`#F3F5F2` / `#ECF6F1`) without heavy multi-layered box shadows or glassmorphism, and predictable grouped navigation dropdowns (`Investing`, `FD & Debt`, `Tax & Salary`, `Loans`, `Budgeting`) instead of a single flat 20-link dump.

---

## 2. Design Tokens & Typography Rules (`style.src.css` -> `style.css`)

- **Palette (Light Mode Primary — Calm Editorial Reference):**
  - `--bg-page`: `#FAF9F6` (warm paper off-white)
  - `--bg-surface`: `#FFFFFF` (cards, calculators, tables)
  - `--bg-subtle`: `#F2F4F0` (alternating table rows, key summary panels, TOC box)
  - `--ink-primary`: `#111827` (high-contrast charcoal, ~16:1 on white)
  - `--ink-secondary`: `#374151` (body copy ~9.7:1)
  - `--ink-muted`: `#525E6C` (metadata, axis ticks ~6.3:1)
  - `--accent`: `#0B5D3B` (restrained deep forest green, ~8.2:1 on `#FFFFFF`)
  - `--accent-hover`: `#08472D`
  - `--accent-soft`: `#ECF5F0` (soft tint for active tabs & highlight rows)
  - `--border-hairline`: `#E2E5E0`
  - `--border-control`: `#C6CCC3`
- **Dark Mode Support (`[data-theme="dark"]` & subtle toggle):** Clean neutral slate (`#0F1412` background, `#171E1B` surface, `#E5E7EB` ink, `#34D399` readable accent).
- **Typography:**
  - `--font-sans`: Self-hosted `'Inter'` (`fonts/inter.woff2`, `inter-regular.woff2`, `inter-semibold.woff2` — zero external blocking network requests), fallback system stack.
  - `--font-serif`: `Georgia, 'Times New Roman', serif` restrained ONLY for key article `<h1>` display & editorial callout numerals if appropriate, or crisp high-contrast `Inter` hierarchy (`-0.02em` tight display tracking on `h1/h2`, `font-weight: 700`).
  - Body text: `clamp(1.0625rem, 1rem + 0.15vw, 1.125rem)` (~17px–18px), `line-height: 1.7`, paragraphs capped cleanly at `max-width: 68ch` on editorial pages.
  - All financial numbers, table columns, and live calculator readouts enforce `font-variant-numeric: tabular-nums;`.

---

## 3. Non-Negotiable Visual Discipline & Layout Architecture

- Zero purple gradients, zero glassmorphism blobs, zero AI sparkles/emojis inside badges or headings, zero reserved ad boxes (`min-height: 280px` stripped cleanly until AdSense approval).
- **Grouped Top Navigation:**
  - Brand mark (`Calculatorship`)
  - Grouped **Calculators** menu organized under clear functional columns (`Investing & SIP`, `FD & Small Savings`, `Tax & Salary`, `Loans & Budgeting` linking to `/calculators` + all key tools including `/sgb-calculator` & `/cumulative-fd-calculator`)
  - **Topic Hubs** (`/guides/sip-and-mutual-funds`, `/guides/tax-planning`, `/guides/fd-and-fixed-income`, `/guides/gold-and-sgb`, `/guides/loans-and-emi`, `/guides/budgeting-and-salary`)
  - **Guides Index** (`/blog`)
  - **About** (`/about`), **Contact** (`/contact`), plus accessible mobile menu drawer (no broken links!).
- **Uniform 3-Column + Bottom Disclosure Footer on Every Single Page (100% coverage):**
  - Core Calculators | Topic Hubs & Guides | Legal, Policy & Transparency (`/privacy`, `/terms`, `/disclaimer`, `/about`, `/author`, `/contact`, `/editorial-policy`, `/corrections`, `/cookies`, `/sitemap`)
  - Concise non-duplicative educational disclaimer + direct author attribution to **Tejas Waghmare** (`tejascopywrites@gmail.com`).
