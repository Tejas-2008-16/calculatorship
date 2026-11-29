# MANUAL UPLOAD INSTRUCTIONS — Calculatorship

**Upload Package Location:** `c:\Users\ravin\OneDrive\Desktop\50 websites\calculatorship\MANUAL_UPLOAD_READY\`  
**Total Packaged Files:** **182** (`155` HTML pages + `18` root assets/configs + `3` WOFF2 fonts + `6` SVG diagrams)  
**Manifest:** [MANUAL_UPLOAD_MANIFEST.csv](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/PROJECT_AUDIT/MANUAL_UPLOAD_MANIFEST.csv)

---

## Step-by-Step Owner Upload Procedure

1. **Do NOT upload dev/audit folders:** Everything inside `MANUAL_UPLOAD_READY/` is already filtered (excludes `scripts/`, `tests/`, `research/`, `audit/`, `reports/`, `PROJECT_AUDIT/`, `advertising/`, `advertising-backup/`, `.agents/`, `*.py`, `*.md`, `*.bak`).
2. **Preserve Relative Paths:** Upload the contents of `MANUAL_UPLOAD_READY/` to your repository's `main` branch (or Vercel deployment root), keeping `guides/`, `fonts/`, and `diagrams/` intact.
3. **Ensure Deleted Legacy Files Are Removed:** Confirm the `41`/`50` legacy consolidated HTML files (`PHASE_10_9_DELETED_HTML_REDIRECT_AUDIT.csv`) are not left behind on `main` so `vercel.json` `301` redirects execute cleanly.
4. **Verify Live Production Routes After Upload:**
   - `https://www.calculatorship.in/` (`200 OK`, `style.css?v=8.0`)
   - `https://www.calculatorship.in/guides/tax-planning` (`200 OK`)
   - `https://www.calculatorship.in/guides/sip-and-mutual-funds` (`200 OK`)
   - `https://www.calculatorship.in/fonts/inter.woff2` (`200 OK`)
   - `https://www.calculatorship.in/diagrams/sip-compounding-flow.svg` (`200 OK`)
   - `https://www.calculatorship.in/ads.txt` (`200 OK`)
5. **Post-Upload Search Console & AdSense:** Submit `https://www.calculatorship.in/sitemap.xml` in Search Console, run PageSpeed Insights, and complete `OWNER_ACTIONS_BEFORE_ADSENSE_SUBMISSION.md` before manually submitting to AdSense.
