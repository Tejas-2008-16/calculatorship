# Phase 12.1 JSON-LD Validation Report

**Date:** 29 November 2026  
**Scope:** Investigation and consolidation of duplicate `Article` JSON-LD blocks on 6 high-impression guides + site-wide validation.

---

## 1. Root Cause Investigation
Each of the 6 files previously contained **3** `<script type="application/ld+json">` blocks:
- **Block 1 (`Article`, `FAQPage`):** Originally injected from `80c-deductions-guide.html` (`datePublished: 2026-07-07T08:00:00+05:30`), which duplicated `Article` and `FAQPage`.
- **Block 2 (`BreadcrumbList`):** Duplicated `BreadcrumbList`.
- **Block 3 (`@graph`: `Article`, `BreadcrumbList`, `FAQPage`):** Each article's authentic, self-contained schema matching its visible `Published:` byline date.

## 2. Consolidation Applied
Removed the redundant Block 1 and Block 2 from all 6 files, retained Block 3 (`@graph`), unescaped `&amp;` → `&` in `headline`, and set `dateModified` to `"2026-11-29"` while preserving each article's real `datePublished`:

| File | Original `datePublished` Preserved | `dateModified` | `mainEntityOfPage` & Canonical |
|---|---|---|---|
| `nifty-50-index-fund-guide-india.html` | `2026-09-02` | `2026-11-29` | `https://www.calculatorship.in/nifty-50-index-fund-guide-india` |
| `sovereign-gold-bond-sgb-guide-india.html` | `2026-06-15` | `2026-11-29` | `https://www.calculatorship.in/sovereign-gold-bond-sgb-guide-india` |
| `what-happens-if-you-miss-sip-payment.html` | `2026-07-11` | `2026-11-29` | `https://www.calculatorship.in/what-happens-if-you-miss-sip-payment` |
| `mutual-fund-categories-guide.html` | `2026-07-01` | `2026-11-29` | `https://www.calculatorship.in/mutual-fund-categories-guide` |
| `fd-vs-mutual-funds-india.html` | `2026-06-25` | `2026-11-29` | `https://www.calculatorship.in/fd-vs-mutual-funds-india` |
| `how-to-start-your-first-sip-step-by-step.html` | `2026-06-20` | `2026-11-29` | `https://www.calculatorship.in/how-to-start-your-first-sip-step-by-step` |

## 3. Site-Wide Post-Fix Validation
- **Duplicate `Article` Blocks Across All 155 HTML Pages:** `0` (`Remaining files with >1 Article JSON-LD: []`).
- **JSON Syntax & Canonical Match (`check_jsonld_mismatches.py`):** `0` `INVALID_JSON_LD`, `0` `MEOP_MISMATCH`.
