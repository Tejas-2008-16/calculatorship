#!/usr/bin/env python3
"""Run final 6-point Week 1 check and write tools/week1_report.md."""

import json
import re
from pathlib import Path

THIN_PAGES = [
    "404.html", "contact.html", "about.html", "privacy.html", "terms.html",
    "cookies.html", "disclaimer.html", "editorial-policy.html", "corrections.html",
    "calculators.html", "sitemap.html", "styleguide.html", "blog.html",
]

SKIP_SCHEMA = set(THIN_PAGES) | {"index.html", "author.html"}


def main():
    root = Path(".")
    vercel_data = json.loads((root / "vercel.json").read_text(encoding="utf-8"))
    redirect_sources = {r.get("source", "") for r in vercel_data.get("redirects", [])}

    # 1. Sitemap check
    sitemap_text = (root / "sitemap.xml").read_text(encoding="utf-8")
    locs = re.findall(r"<loc>(https://www\.calculatorship\.in[^<]*)</loc>", sitemap_text)
    sitemap_issues = []
    for loc in locs:
        path_part = loc.replace("https://www.calculatorship.in", "") or "/"
        if path_part in redirect_sources:
            sitemap_issues.append(f"{loc} (matches vercel.json redirect)")
        elif path_part == "/":
            if not (root / "index.html").exists():
                sitemap_issues.append(f"{loc} (missing index.html)")
        else:
            slug = path_part.lstrip("/")
            if not (root / f"{slug}.html").exists() and not (root / slug).exists():
                sitemap_issues.append(f"{loc} (no matching file)")

    # 2. Internal links pointing to redirected URL or /?calc=
    html_files = sorted(root.glob("*.html"))
    calc_links = []
    redir_links = []
    for p in html_files:
        txt = p.read_text(encoding="utf-8", errors="replace")
        if "/?calc=" in txt:
            calc_links.append(p.name)
        for href in re.findall(r'href=["\'](/[^"\'#?]*)["\']', txt):
            if href in redirect_sources:
                redir_links.append(f"{p.name} -> {href}")

    # 3. JSON-LD counts
    article_count = 0
    breadcrumb_count = 0
    faq_count = 0
    missing_article = []
    missing_breadcrumb = []
    missing_faq = []
    for p in html_files:
        if p.name in SKIP_SCHEMA:
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        has_art = '"@type": "Article"' in txt
        has_bc = '"@type": "BreadcrumbList"' in txt
        has_faq = '"@type": "FAQPage"' in txt
        if has_art:
            article_count += 1
        else:
            missing_article.append(p.name)
        if has_bc:
            breadcrumb_count += 1
        else:
            missing_breadcrumb.append(p.name)
        if has_faq:
            faq_count += 1
        else:
            missing_faq.append(p.name)

    # 4. Thin pages with AdSense script
    thin_with_ads = []
    for fname in THIN_PAGES:
        p = root / fname
        if p.exists() and "ca-pub-7598871729388798" in p.read_text(encoding="utf-8", errors="replace") and "pagead2.googlesyndication.com" in p.read_text(encoding="utf-8", errors="replace"):
            thin_with_ads.append(fname)

    # 5. Canonical check
    bad_canonicals = []
    for p in html_files:
        if p.name == "404.html":
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        m = re.search(r'<link\s+rel=["\']canonical["\']\s+href=["\']([^"\']+)["\']', txt, re.I)
        expected = "https://www.calculatorship.in/" if p.name == "index.html" else f"https://www.calculatorship.in/{p.stem}"
        actual = m.group(1).strip() if m else "MISSING"
        if actual != expected:
            bad_canonicals.append(f"{p.name}: {actual} (expected {expected})")

    # 6. All JSON files parse
    json_errors = []
    for jp in sorted(root.glob("*.json")):
        try:
            json.loads(jp.read_text(encoding="utf-8"))
        except Exception as e:
            json_errors.append(f"{jp.name}: {e}")

    report = [
        "# Week 1 Verification Report",
        "",
        f"1. **Sitemap URLs returning redirect or missing file:** {len(sitemap_issues)}",
        *[f"   - {x}" for x in sitemap_issues[:20]],
        f"2. **Internal links to `/?calc=`:** {len(calc_links)} files; **to redirected URLs:** {len(redir_links)}",
        *[f"   - `/?calc=` in {x}" for x in calc_links[:10]],
        *[f"   - redirect link: {x}" for x in redir_links[:10]],
        f"3. **JSON-LD counts (out of {len(html_files) - len(SKIP_SCHEMA)} article/calculator pages):**",
        f"   - Article: {article_count} (missing: {len(missing_article)})",
        f"   - BreadcrumbList: {breadcrumb_count} (missing: {len(missing_breadcrumb)})",
        f"   - FAQPage: {faq_count} (missing: {len(missing_faq)} — pages without visible FAQ)",
        f"4. **Thin pages still containing AdSense script:** {len(thin_with_ads)}",
        *[f"   - {x}" for x in thin_with_ads],
        f"5. **Canonicals not matching own URL:** {len(bad_canonicals)}",
        *[f"   - {x}" for x in bad_canonicals[:20]],
        f"6. **JSON parse errors:** {len(json_errors)}",
        *[f"   - {x}" for x in json_errors],
    ]
    (root / "tools" / "week1_report.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print("\n".join(report))


if __name__ == "__main__":
    main()
