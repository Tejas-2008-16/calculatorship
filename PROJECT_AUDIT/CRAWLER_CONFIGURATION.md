# CRAWLER CONFIGURATION — Phase 1

**Audit Date:** 2026-11-29  

---

## 1. Repository `robots.txt` vs Live `robots.txt`

### Repository (`robots.txt`, 1,116 bytes)
- Allows `/` for `*`, `Googlebot`, `Mediapartners-Google`, `AdsBot-Google`, `Bingbot`, and AI answer/search bots (`Google-Extended`, `GPTBot`, `OAI-SearchBot`, `ChatGPT-User`, `ClaudeBot`, `PerplexityBot`, `Applebot`, `CCBot`, etc.).
- Disallows `/admin/`, `/admin-cp/`, `/private/`, `/cgi-bin/`, `/*.json$`, `/*?s=`, `/*?q=`.
- Declares `Sitemap: https://www.calculatorship.in/sitemap.xml`.
- **Important:** `*.css` and `*.js` are NOT disallowed.

### Live Server (`https://www.calculatorship.in/robots.txt`, 2,676 bytes)
- Cloudflare prepends `# BEGIN Cloudflare Managed content` with:
  - `Content-Signal: search=yes,ai-train=no,use=reference`
  - `Disallow: /` for AI training crawlers (`GPTBot`, `ClaudeBot`, `Google-Extended`, `Applebot-Extended`, `CCBot`, `anthropic-ai`, `Amazonbot`, `Bytespider`, `meta-externalagent`, etc.).
- **AdSense & Google Search Impact:** `Googlebot`, `Mediapartners-Google`, and `AdsBot-Google` are **NOT disallowed** and return HTTP `200 OK`.

---

## 2. Meta Robots & HTTP Headers

- **Indexable Pages (154):** `<meta content="index, follow, max-image-preview:large" name="robots"/>`
- **404 Page (`404.html`):** `<meta content="noindex, follow" name="robots"/>`
- **HTTP `X-Robots-Tag` (`vercel.json`):** Configured only on `/admin-cp/(.*)` (`noindex, nofollow`).
- **Tag / Search Archives:** None exist in the repository.

---

## 3. Recommended Actions (For Deployment / Phase 5)
1. **Cloudflare Dashboard:** If the owner wants AI search/training bots allowed per repo `robots.txt`, disable Cloudflare's Managed `robots.txt` / AI Crawl Control override in the Cloudflare dashboard.
2. **Non-www HTTP Redirect:** Consolidate `http://calculatorship.in/` → `https://www.calculatorship.in/` to a single 301/308 hop if supported by DNS/Cloudflare Page Rules.
