# DESIGN SYSTEM — Calculatorship ("Ledger & Treasury Daylight")

**Reference Skill:** [.agents/skills/calculatorship-design-system/SKILL.md](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/.agents/skills/calculatorship-design-system/SKILL.md)  
**Active Stylesheet:** [style.src.css](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/style.src.css) / [style.css](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/style.css) (`v8.0`)  

---

## 1. Core Tokens & WCAG AA Contrast
- **Brand Primary (Sovereign Navy):** `#0B2545` (`15.39:1` on `#FFFFFF`)
- **Brand Secondary (Treasury Steel):** `#0E4D7B` (`8.87:1` on `#FFFFFF`)
- **Brand Accent (Rupee Emerald):** `#047857` (`5.48:1` on `#FFFFFF`)
- **Surfaces:** `#FFFFFF` (`--bg-page`, `--bg-surface`), `#F4F7FA` (`--bg-band`), `#EAEFF5` (`--bg-subtle`)
- **Typography:** Self-hosted `Inter` (`400`–`700`, `/fonts/inter*.woff2`), `tabular-nums` on all rupee/percentage outputs, `68ch` max reading measure (`--measure`).
- **Dark Mode (`[data-theme="dark"]`):** `#09111A` page, `#121F2D` surface, `#F1F5F9` primary text (`17.32:1`), `#38BDF8` secondary (`7.78:1`), `#34D399` accent (`8.67:1`).

## 2. Layout & Component Standards
- **Sticky Masthead:** `64px` height, grouped `Calculators` mega-dropdown, `Topic Hubs` dropdown, `Guides`, `Calculators Hub`, `About`, `Contact`, plus Search (`/`), Dark/Light toggle, and mobile drawer (`<= 960px`).
- **Calculator Workbench:** 2-column `.calc-grid` (`1.15fr` inputs / `0.95fr` summary on `>= 768px`), `44px` minimum touch targets, `aria-live="polite"` result summary, Copy & Print actions, and collapsible `<details class="formula-disclosure">`.
- **Trust & Footer:** 3-column `.site-footer` linking all 9 trust/policy pages + `/sitemap` on every page (`155/155`).
