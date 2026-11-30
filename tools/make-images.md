# Hero Illustration Workflow (`tools/make-images.md`)

## Visual Style & Palette
Every hero illustration follows one calm editorial "finance notebook" aesthetic matching `css/style.css`:
- **Background:** Warm paper `#FBF8F3`
- **Primary Accent:** Forest green `#0F6B4F`
- **Secondary Accent:** Saffron-amber `#E0984B` / `#B4691E`
- **Ink / Linework:** Charcoal `#1B1B1F`

## Strict Content Rules
- **NO** text, numbers, percentages, or currency symbols baked into the image.
- **NO** people, faces, hands, or portraits.
- **NO** company logos, brand marks, RBI/government seals, or emblems.
- **NO** realistic rupee currency notes or fake portal screenshots.
- **NEVER** scrape, download, or copy images from other websites.

## Generation & Export Pipeline
1. Generate a **1600px wide** (16:9, e.g. `1600x900`) master illustration using the image-generation tool (`image-generator` subagent or local editorial vector/raster pipeline) in calm flat/risograph editorial style.
2. Export responsive WebP variants into `images/<slug>-480.webp`, `images/<slug>-768.webp`, and `images/<slug>-1200.webp` (quality `82–85`).
3. Keep total image payload **under 250 KB per page**.
4. In HTML:
   - Use descriptive filenames (`images/<slug>-1200.webp`).
   - Set explicit `width="1200" height="675"`, `srcset` (`480w`, `768w`, `1200w`), `sizes="(max-width: 768px) 100vw, 800px"`, and a meaningful `alt` attribute.
   - Hero image is **not** lazy (`fetchpriority="high"` or eager default); any secondary images use `loading="lazy"`.
5. Log every image (prompt used, output files, `alt` text, license/origin) in `docs/IMAGE-CREDITS.md`.
