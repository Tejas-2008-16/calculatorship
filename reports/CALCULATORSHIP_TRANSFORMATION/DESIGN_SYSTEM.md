# Calculatorship Design System

## 1. Brand Identity
- **Header Logo:** `logo.svg` (`Calculator` in `#0F172A`, `ship` in `#00D09C`, `SMART FINANCIAL TOOLS` tagline in `#64748B`, green gradient bar-chart icon).
- **Footer Logo:** `logo-white.svg` (`Calculator` in `#F8FAFC`, `ship` in `#00D09C`, tagline in `#94A3B8`).
- **Favicon:** `favicon.svg` (64×64 SVG with `#A7F3D0` → `#00875A` gradient and three white bar-chart columns).

## 2. Colour Palette (`assets/css/tokens.css`)
- **Surfaces:** `--bg-page: #F6F8F6`, `--bg-card: #FFFFFF`, `--bg-elevated: #F8FAF9`, `--bg-hover: #EFF4F1`
- **Typography:** `--text-primary: #0F172A`, `--text-secondary: #2B3A4E`, `--text-muted: #526275`
- **Brand Emerald:** `--brand-primary: #00875A`, `--brand-secondary: #00D09C`, `--brand-dark: #006B47`, `--brand-soft: #ECF6F1`
- **Borders:** `--border-soft: #DFE6E2`, `--border-medium: #C4D0C9`

## 3. Layout, Radii & Shadows
- **Containers (`assets/css/base.css`):** `.container` `max-width: 1380px`, `.article-main` / `.prose-col` `max-width: 860px`.
- **Radii:** `6px` (`--radius-sm`), `10px` (`--radius-md`), `12px` (`--radius-lg`).
- **Shadows:** Restrained `--shadow-sm` and `--shadow-md`; no glassmorphism, no excessive gradients, no oversized rounded cards.
