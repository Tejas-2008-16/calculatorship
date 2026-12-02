# Cookie Consent Verification

- **UI Redesign:** `.consent-banner` updated to `#FFFFFF` surface, `#0F172A` text, `#DFE6E2` border, `#006B47` top accent, and balanced `#consent-decline` / `#consent-accept` buttons.
- **Persistence:** `site.js` `localStorage.getItem('calc_consent')` and `gtag('consent', 'update', ...)` preserved untouched.
- **Note:** `blog.html` contains two `#consent-banner` elements in the DOM (one `hidden`); `.first()` is visible on load.
