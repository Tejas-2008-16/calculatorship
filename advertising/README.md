# Calculatorship Advertising Integration & Mode Switching Guide

This directory contains the **isolated, reversible** advertising controller for `https://www.calculatorship.in/`.

## Current Active Configuration (`MODE B — Google AdSense Active`)

| Setting (`advertising/config.js`) | Current Value | Effect |
| :--- | :---: | :--- |
| `originalAdsenseEnabled` | `true` | Google AdSense `adsbygoogle.js` `<script>` tags active across all 144 HTML pages |
| `admavenMetaEnabled` | `false` | `<meta name='admaven-placement' content='Bpja9qjn5'>` commented out (`<!-- [ADMAVEN-DISABLED] ... -->`) |
| `clientServiceWorkerEnabled` | `false` | Advertising loader scripts commented out; root `/sw.js` disabled and not registered |

## Key Files

- [`/sw.js`](../sw.js) — Root-deployed verbatim copy of the client-provided `sw (1).js` (`domain: "3nbf4.com"`, `zoneId: 12236416`, `importScripts('https://3nbf4.com/act/files/service-worker.min.js?r=sw')`).
- [`advertising/client-service-worker.js`](./client-service-worker.js) — Preserved verbatim reference copy inside `advertising/`.
- [`advertising/config.js`](./config.js) — Single centralized configuration object (`ADVERTISING_CONFIG`).
- [`advertising/register.js`](./register.js) — Idempotent controller loaded across all 144 pages:
  - Registers `/sw.js` only if not already registered on the origin.
  - Preserves any unrelated service workers without overwriting or unregistering them.
  - When `clientServiceWorkerEnabled: false`, unregisters **only** `/sw.js` and never touches unrelated workers or deletes source files.
- [`advertising/manage-modes.py`](./manage-modes.py) — Single-command reversible mode switcher (`--mode client`, `--mode adsense`, `--mode off`).
- [`advertising-backup/`](../advertising-backup/restoration-guide.md) — Verbatim pre-edit backup of all original Google AdSense snippets and SHA-256 manifest.

---

## Security & Architecture Notes

1. **External Code Execution (`importScripts`):**
   `/sw.js` executes `importScripts('https://3nbf4.com/act/files/service-worker.min.js?r=sw')`, which fetches executable JavaScript from `3nbf4.com` at Service Worker runtime.
2. **Same-Origin Scope:**
   `/sw.js` is served from the website root (`https://www.calculatorship.in/sw.js`) with scope `/` and `Cache-Control: no-cache, no-store, must-revalidate` configured in `vercel.json`.
3. **Unrelated Service Worker Protection:**
   If a PWA/offline service worker is later introduced at an overlapping scope, `register.js` detects it via `navigator.serviceWorker.getRegistrations()` and avoids overwriting it; disabling `clientServiceWorkerEnabled` unregisters only `/sw.js`.

---

## Switching Modes (Reversible)

### Switch to Mode B (Restore Original Google AdSense)
```powershell
python advertising/manage-modes.py --mode adsense
```
This automatically:
- Sets `admavenMetaEnabled: false`, `clientServiceWorkerEnabled: false`, `originalAdsenseEnabled: true` in `advertising/config.js`.
- Comments out `<meta name='admaven-placement' content='Bpja9qjn5'>` in HTML without deleting client source files (`sw.js`, `advertising/*` stay intact).
- Restores the exact original `<script ... pagead2.googlesyndication.com ...></script>` tags across all 144 HTML files using `advertising-backup/original-adsense/manifest.json`.
- On visitor reload, `advertising/register.js` unregisters only `/sw.js` (leaving any unrelated service workers untouched).

### Switch Back to Mode A (Client Advertising)
```powershell
python advertising/manage-modes.py --mode client
```

### Turn Off All Advertising Temporarily
```powershell
python advertising/manage-modes.py --mode off
```
