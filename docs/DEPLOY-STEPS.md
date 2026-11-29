# Pre-Launch & Deployment Steps (`docs/DEPLOY-STEPS.md`)

Follow these steps in order when you are ready to ship `adsense-fix` to production.

## 1. Fill in Remaining `[AUTHOR TO ADD: ...]` Placeholders
Check `docs/AUTHOR-TODO.md` and replace the 9 remaining `[AUTHOR TO ADD: ...]` placeholders (author bio/links on `/about` & `/author`, contact form endpoint on `/contact`, homepage photo, and optional portal screenshots on 5 guides) before submitting to Google AdSense.

## 2. Merge `adsense-fix` into `main`
```powershell
git checkout main
git pull origin main
git merge --no-ff adsense-fix -m "Merge adsense-fix: clean URLs, consolidated content, Editorial design, SSY/SCSS/Advance Tax"
git push origin main
```

## 3. Confirm Vercel Deployment
1. Open your **Vercel Dashboard** → `calculatorship` project → **Deployments**.
2. Wait until the latest commit on `main` shows **Ready** (Production).
3. Spot-check the live site:
   - `https://www.calculatorship.in/` (SIP calculator loads above the fold)
   - `https://calculatorship.in/` (301 redirects to `https://www.calculatorship.in/`)
   - `https://www.calculatorship.in/ssy-calculator`
   - `https://www.calculatorship.in/advance-tax-calculator`
   - `https://www.calculatorship.in/scss-calculator`

## 4. Confirm Deleted/Internal Files Return `404`
Open these URLs in an incognito browser or check with `curl -I`:
- `https://www.calculatorship.in/sw.js` → must return **404**
- `https://www.calculatorship.in/FINAL-REPORT.md` → must return **404**
- `https://www.calculatorship.in/docs/CHANGELOG-FIX.md` → must return **404**
- `https://www.calculatorship.in/_internal/style-tile.html` → must return **404**
- `https://www.calculatorship.in/robots.txt` → must return **200** (allowing `*` and `Mediapartners-Google`)
- `https://www.calculatorship.in/ads.txt` → must return **200** (`google.com, pub-7598871729388798, DIRECT, f08c47fec0942fa0`)

## 5. Submit in Google Search Console
1. Open **Google Search Console** → `https://www.calculatorship.in/`.
2. Go to **Sitemaps** and submit:
   - `https://www.calculatorship.in/sitemap.xml`
3. Use **URL Inspection → Request Indexing** for:
   - `https://www.calculatorship.in/`
   - `https://www.calculatorship.in/ssy-calculator`
   - `https://www.calculatorship.in/advance-tax-calculator`
   - `https://www.calculatorship.in/scss-calculator`
   - `https://www.calculatorship.in/lumpsum`
   - `https://www.calculatorship.in/goal`
   - `https://www.calculatorship.in/step-up`
   - `https://www.calculatorship.in/nifty-50-index-fund-guide-india`
   - `https://www.calculatorship.in/how-gold-price-is-decided-in-india-guide`
4. In **Google AdSense**, once `[AUTHOR TO ADD: ...]` placeholders are filled and the live site is verified, request a new review.
