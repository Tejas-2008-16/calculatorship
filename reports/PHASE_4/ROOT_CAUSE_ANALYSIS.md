# Root Cause Analysis — Category Buttons & Cookie Consent

1. **Category Button Styling:** `.v3-cat-btn` needed explicit `!important` rules in `assets/css/v3-editorial.css` to override `style.css` button resets, plus `display: inline-flex` and `#006B47` active state.
2. **Cookie Consent:** `style.css` styled `.consent-banner` as a full-width dark bar (`#0B1120`). `assets/css/v3-editorial.css` and `site.js` now render a compact, centered `#FFFFFF` dialog (`max-width: 600px`) with **Customize**, **Reject optional**, and **Accept all**.
