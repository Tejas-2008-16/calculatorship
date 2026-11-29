# SECURITY AUDIT — Phase 7

**Audit Date:** 2026-11-29  

---

## 1. Security Checks (All 155 HTML Pages + JS + `vercel.json`)
- **External Scripts:** Only `https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7598871729388798` and consent-gated GA4 `https://www.googletagmanager.com/gtag/js?id=G-0C93Q0VBQP`.
- **`target="_blank"` Protection:** **0** external links missing `rel="noopener"`.
- **XSS / `innerHTML` Review:** `theme.src.js` escapes search results and uses static strings; calculator `.innerHTML` writes only numeric/formatted rupee table rows and SVG markup from `parseFloat`-validated inputs.
- **Security Headers (`vercel.json`):** `Strict-Transport-Security: max-age=31536000; includeSubDomains`, `Cross-Origin-Opener-Policy: same-origin-allow-popups`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`.
- **CSP Fix Applied (`ISS-012`):** Updated `Content-Security-Policy-Report-Only` in `vercel.json` to include `static.cloudflareinsights.com`, `cloudflareinsights.com`, `ep1/ep2.adtrafficquality.google`, and `www.google.com` (for AdSense/reCAPTCHA frames).
