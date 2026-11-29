# PRIVACY & CONSENT AUDIT — Phase 8

**Date:** 2026-11-29  

---

- **Cookie Banner (`#cs-cookie-banner`):** Present on **155 / 155** HTML pages, wired to `theme.js` (`localStorage.getItem("cookieConsent")`).
- **Analytics Gating:** GA4 (`G-0C93Q0VBQP`) uses `type="text/plain" data-category="analytics" data-src="..."` and is only injected when `cookieConsent === "accepted"`.
- **Privacy & Cookies Disclosures:** `privacy.html` and `cookies.html` accurately disclose local browser-only calculator execution, GA4 analytics, Google AdSense advertising cookies, opt-out links (`adssettings.google.com`, `aboutads.info`), and contact email (`tejascopywrites@gmail.com`).
- **EEA/UK Note:** If significant EEA/UK traffic is monetized with personalized ads, an AdSense-certified CMP (Consent Management Platform) may be required by Google; flagged for owner/legal review.
