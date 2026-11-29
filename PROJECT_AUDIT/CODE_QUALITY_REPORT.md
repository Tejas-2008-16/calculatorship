# CODE QUALITY REPORT — Phase 7

**Audit Date:** 2026-11-29  

---

## 1. CSS & JavaScript Architecture
- **Shared Assets:** `style.src.css` (50,163 B) → `style.css` (39,933 B); `theme.src.js` (26,305 B) → `theme.js` (22,076 B). Both are cleanly maintained with unminified `*.src.*` sources preserved alongside production bundles.
- **Image Attributes:** **0** `<img>` tags across all 155 HTML pages are missing `width` or `height` attributes.
- **Unused / Legacy Files Identified (Preserved for Owner Cleanup Decision):**
  - `calculator.js` (28,829 B): **0** references across all HTML, JS, Python, and JSON files (`0/155` pages load it; calculators use inline `<script>` blocks).
  - `advertising/` (5 files) and `advertising-backup/` (1 file), plus `<!-- [ADMAVEN-DISABLED] ... -->` comments in 139/155 HTML files.
  - 3 `.bak` files and `scratch_audit.py` / `scripts/` generator scripts.
  - 138 empty `<noscript></noscript>` tags in HTML `<head>` sections.
