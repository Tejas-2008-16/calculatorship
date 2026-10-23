# Metadata Optimization Plan and Audit

## Strategy and Rules
1. Every page has one distinct primary keyword matching real Indian search intent.
2. `<title>`: Max 60 characters, primary keyword near front, format: `[Keyword & Benefit] | Calculatorship`.
3. Meta description: 140-155 characters, includes primary keyword and secondary keyword, states concrete takeaway/number, zero clickbait.
4. Keep `og:title`, `og:description`, `twitter:title`, `twitter:description` strictly in sync.
5. Keep `og:url` and `canonical` identical to `https://www.calculatorship.in/[file]`.
6. Retain all existing titles and descriptions that already meet the length, uniqueness, and keyword quality criteria.

## Process
We run our batch processor across batches of 20 pages, documenting old vs new values in `reports/meta-changes.csv`.
