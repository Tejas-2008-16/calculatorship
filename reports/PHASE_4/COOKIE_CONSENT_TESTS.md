# Cookie Consent Tests

- **UI:** Centered `#FFFFFF` dialog (`max-width: 600px`) with **Customize**, **Reject optional**, and **Accept all**.
- **Persistence:** `site.js` `localStorage.getItem('calc_consent')` and `gtag('consent', 'update', ...)` preserved.
