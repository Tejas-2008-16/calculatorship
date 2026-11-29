# STRUCTURED DATA AUDIT — Phase 5

**Audit Date:** 2026-11-29  
**Scope:** All 155 HTML pages (`application/ld+json` blocks)  

---

## 1. JSON-LD Syntax & Schema Inventory
- **JSON Parse Errors:** **0 / 155** pages.
- **Fake Ratings / Reviews (`AggregateRating` / `Review`):** **0** found.
- **Schema Type Distribution:**
  - `BreadcrumbList`: 154
  - `Article`: 139
  - `FAQPage`: 125 (matching visible FAQ sections)
  - `WebApplication`: 23
  - `CollectionPage`: 8
  - `WebPage`: 6
  - `AboutPage`: 1, `Person`: 1 (`author.html`), `ContactPage`: 1, `WebSite`: 1 (`index.html`).

## 2. Authenticity & Consistency
- **Author Attribution:** Consistently attributed to `Tejas Waghmare` (`https://www.calculatorship.in/author`) with no fabricated reviewer credentials.
- **FAQ Alignment:** Phase 3–4 edits to `emi-calculator.html` and `debt-free-strategy-india.html` updated both visible FAQ HTML and `FAQPage` JSON-LD so structured data matches visible content.
