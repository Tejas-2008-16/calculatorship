# Original Google AdSense Restoration Guide (Mode B)

This guide explains how to restore Calculatorship's original Google AdSense implementation (`ca-pub-7598871729388798`) without manually reconstructing any code and without deleting the client advertising source files (`sw.js`, `advertising/*`).

## Backup Contents (`advertising-backup/original-adsense/`)

| File | Purpose |
| :--- | :--- |
| `manifest.json` | Machine-readable record of all 144 HTML files, pre-edit SHA-256 hashes, exact line numbers, `<meta name="google-adsense-account">` tags, and `<script ... pagead2.googlesyndication.com ...>` tags. |
| `adsense-snippets.md` | Human-readable summary of all 4 formatting variants and the full 144-file location table. |
| `ads.txt.bak` | Exact verbatim backup of `/ads.txt` (`google.com, pub-7598871729388798, DIRECT, f08c47fec0942fa0`). |
| `style-ad-slots.css.bak` | Exact verbatim backup of lines 461–503 of `style.css` (`.ad-slot` CSS helpers). |
| `vercel.json.bak` | Exact verbatim backup of `vercel.json` prior to adding cache-control overrides for `/advertising/` and `/sw.js`. |

---

## Option 1 — Automated Restoration Script (Recommended)

Run a single command from the repository root:

```powershell
python advertising/manage-modes.py --mode adsense
```

This script:
1. Updates `advertising/config.js` to:
   ```javascript
   admavenMetaEnabled: false,
   clientServiceWorkerEnabled: false,
   originalAdsenseEnabled: true
   ```
   (So returning browsers automatically unregister `/sw.js` only, without touching any unrelated service workers or deleting `sw.js` / `advertising/*`.)
2. Comments out `<meta name='admaven-placement' content='Bpja9qjn5'>` in all 144 HTML `<head>` sections (`<!-- [ADMAVEN-DISABLED] ... -->`).
3. Uncomments and restores the exact original AdSense `<script>` tag across all 144 HTML files, validating each snippet verbatim against `advertising-backup/original-adsense/manifest.json`.

---

## Option 2 — Manual Restoration Steps

1. In `advertising/config.js`, set:
   ```javascript
   admavenMetaEnabled: false,
   clientServiceWorkerEnabled: false,
   originalAdsenseEnabled: true,
   ```
2. In `<head>` of each `.html` file:
   - Comment out or remove `<meta name='admaven-placement' content='Bpja9qjn5'>`.
   - Locate `<!-- [ADSENSE-DISABLED-MODE-B] ` and remove the `<!-- [ADSENSE-DISABLED-MODE-B] ` prefix and ` -->` suffix around `<script ... pagead2.googlesyndication.com ...></script>`.
3. (Optional — full removal of integration markup):
   - Remove the 3-line loader before `</body>` (`advertising/config.js` and `advertising/register.js`), delete `/sw.js`, and restore `vercel.json` from `advertising-backup/original-adsense/vercel.json.bak`.
   - Verify every HTML file's SHA-256 matches `original_file_sha256` in `advertising-backup/original-adsense/manifest.json`.

---

## Verification After Restoring Mode B

1. Confirm `ads.txt` matches `advertising-backup/original-adsense/ads.txt.bak`:
   `google.com, pub-7598871729388798, DIRECT, f08c47fec0942fa0`
2. Open a page in browser DevTools:
   - Network tab loads `https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7598871729388798`.
   - Application -> Service Workers shows `/sw.js` unregistered (and any unrelated service workers preserved).
   - No active `<meta name="admaven-placement">` or requests to `3nbf4.com`.
