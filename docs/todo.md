# Calculatorship — Pending Items & Author Phase

## AUTHOR PHASE

The following locations will need author/operator information when provided:

- **`public/about.html`**
  - **Location:** After the opening overview / before "What the Calculators Cover" (or in a dedicated "Who Runs Calculatorship" section).
  - **What is needed:** Author name, background/bio, and reason for building Calculatorship (in plain, verifiable terms).
- **`public/editorial-policy.html`**
  - **Location:** Under "Formulas and Statutory Sources" / a new "Review & Maintenance" section.
  - **What is needed:** Who reviews calculator formulas and statutory rates, and their qualifications/role.
- **`src/partials/footer.html` & `public/index.html`**
  - **Location:** Footer note / attribution line.
  - **What is needed:** Author attribution if desired, and link to `/author` once `public/author.html` is created.
- **`public/author.html`**
  - **Location:** New page at `/author`.
  - **What is needed:** Full author profile, `Person` JSON-LD, `sameAs` links, and links from `header.html` / `footer.html` / calculator pages if desired.

## OTHER PENDING ITEMS

- **`public/editorial-policy.html`**: Decide and document a review cadence (e.g., quarterly or post-Union Budget).
- **`public/cookies.html`**: Configure Google consent message in AdSense Privacy &amp; messaging.
- **`public/terms.html`**: Add governing law and jurisdiction clause.
- **`vercel.json`**: Review and clean up legacy blog/guide redirects (`/advance-tax-india-guide`, `/sukanya-samriddhi-yojana-ssy-guide`).
