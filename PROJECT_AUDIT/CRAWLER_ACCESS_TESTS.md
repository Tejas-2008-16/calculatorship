# CRAWLER ACCESS TESTS — Phase 8

**Date:** 2026-11-29  

---

- **`Googlebot`:** `HTTP 200` on `https://www.calculatorship.in/`; explicitly `Allow: /` in both repo and live `robots.txt`.
- **`Mediapartners-Google`:** `HTTP 200` on `https://www.calculatorship.in/`; explicitly `Allow: /` in `robots.txt` (not blocked by Cloudflare Managed `robots.txt` block).
- **`AdsBot-Google`:** `HTTP 200` on `https://www.calculatorship.in/`; explicitly `Allow: /` in `robots.txt`.
- **Initial HTML Availability:** All 155 pages deliver full semantic content in initial HTML without requiring JS execution.
- **Note:** Search Console live URL inspection and AdSense crawler logs require owner verification in Google Search Console / AdSense dashboard.
