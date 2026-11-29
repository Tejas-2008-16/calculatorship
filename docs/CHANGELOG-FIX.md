# Changelog — AdSense & Quality Fix (`adsense-fix`)

- Initialized `docs/CHANGELOG-FIX.md` on `2026-11-30` to log all changes for the AdSense fix effort.
- Installed `Git.MinGit` (v2.56.1) and created/switched to git branch `adsense-fix` from `research-rewrite`.
- Phase 1A: Deleted `sw.js`, `advertising/client-service-worker.js`, `advertising/config.js`, `advertising/register.js`, and `MANUAL_UPLOAD_READY/advertising/{client-service-worker.js,config.js,register.js}`.
- Phase 1A: Removed `<!-- [ADMAVEN-DISABLED] ... -->` HTML comments from 139 root HTML pages.
- Phase 1A: Moved `FINAL-REPORT.md`, `OWNER_TODO.md`, `TEMPLATE_SPEC.md`, `CHANGELOG.md`, `README.md` into `_internal/` and `enrich_articles_content.py`, `update_asset_versions.py`, `update_favicons.py`, `update_sitemap_date.py`, `validate_schemas.py` into `_internal/scripts/`.
- Phase 1B: Created `.vercelignore` excluding `_internal/`, `*.py`, `*.md`, `docs/`, `.git`, and non-production/backup/audit folders.
- Phase 1C: Added legacy service worker unregistration snippet to `index.html`.
- Phase 1E: Simplified `robots.txt` to allow `*` and `Mediapartners-Google`, removed `Disallow: /*.json$` (because `theme.js` fetches `/search-index.json`), and kept `Sitemap: https://www.calculatorship.in/sitemap.xml`.


