# Image Mapping & Replacement Log

- **AI-Generated Images Removed:** All 527 files under `/images/` (`*-card.webp`, `*-og.jpg`, `*-hero-*.webp`, and illustrations) have been deleted from the working tree, and all `<img>`, `<picture>`, `og:image`, `twitter:image`, and JSON-LD references to `/images/...` have been removed across all 117 HTML files.
- **Provided Assets (`{{IMAGES_PATH}}`):** No local `{{IMAGES_PATH}}` directory was provided in this run.
- **Open Graph Default:** Replaced all per-page AI OG image URLs with the newly generated typographic `1200×630` [og-image.jpg](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/og-image.jpg) (48,063 bytes, no photos).
- **Blog / Article Cards:** Use the typographic `.cs-article-card` component in [styles/components.css](file:///c:/Users/ravin/OneDrive/Desktop/50%20websites/calculatorship/styles/components.css) (category-colored band, inline SVG icon, title, and read time).

| Source File | New Filename | Page | Alt Text | Dimensions |
|---|---|---|---|---|
| Generated typographic template | `og-image.jpg` | All pages (`og:image`, `twitter:image`, JSON-LD fallback) | Calculatorship — Indian Personal Finance Calculators & Guides | `1200×630` |
