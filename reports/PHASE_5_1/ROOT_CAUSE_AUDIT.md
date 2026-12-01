# Phase 5.1 Root Cause Audit

1. **Breadcrumbs:** Default `<ol>` numbering appeared where `.breadcrumb ol` lacked `list-style: none` and `/` separators.
2. **FAQs:** `.faq-item` / `details.faq-item` lacked unified card borders, padding, and spacing.
3. **Duplicate Cookie Popups:** Legacy `#cookie-banner` coexisted with `#consent-banner` on older calculator pages (`step-up.html`, etc.). `site.js` now removes `#cookie-banner` and any duplicate `#consent-banner` elements so **only one** unified floating consent dialog exists site-wide.
