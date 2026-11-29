"""
Phase 0 Global Technical Sync:
1. Verify/write exact ads.txt
2. Rebuild sitemap.xml with all 144 canonical pages + 68 clean redirect URLs from vercel.json
3. Normalize exact AdSense meta tag & script on ALL 145 HTML pages
4. Keep GSC & GA4 snippets untouched; add GA4 to the 15 pages missing it
5. Update stylesheet version parameter to style.css?v=3.0
"""

import glob
import json
import os
import re

EXACT_ADS_TXT = "google.com, pub-7598871729388798, DIRECT, f08c47fec0942fa0\n"

EXACT_ADSENSE_META = '<meta name="google-adsense-account" content="ca-pub-7598871729388798">'
EXACT_ADSENSE_SCRIPT = (
    '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7598871729388798"\n'
    '     crossorigin="anonymous"></script>'
)

GA4_SNIPPET = (
    '<!-- Google Analytics 4 (GA4) -->\n'
    '<script async src="https://www.googletagmanager.com/gtag/js?id=G-0C93Q0VBQP"></script>\n'
    '<script>\n'
    '  window.dataLayer = window.dataLayer || [];\n'
    '  function gtag(){dataLayer.push(arguments);}\n'
    "  gtag('js', new Date());\n"
    "  gtag('config', 'G-0C93Q0VBQP');\n"
    '</script>'
)

CALCULATOR_SLUGS = {
    "", "lumpsum", "step-up", "goal", "ppf-calculator", "epf-calculator",
    "swp-calculator", "emi-calculator", "fd-calculator", "income-tax-calculator",
    "gratuity-calculator", "gst-calculator", "compound-interest-calculator",
    "nps-calculator", "hra-calculator", "in-hand-salary-calculator",
    "cagr-calculator", "simple-interest-calculator", "inflation-calculator",
    "budget-planner", "8th-pay-commission-salary-calculator-fitment-factor",
    "recurring-deposit-rd-calculator-guide-india", "stock-average-calculator-guide-india",
}

HUB_SLUGS = {"blog", "calculators", "about", "author", "contact", "sitemap"}
POLICY_SLUGS = {"privacy", "terms", "disclaimer", "editorial-policy", "corrections", "cookies"}


def sync_ads_txt():
    with open("ads.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(EXACT_ADS_TXT)
    print("Updated ads.txt")


def rebuild_sitemap():
    htmls = sorted(glob.glob("*.html"))
    canonical_entries = []
    seen = set()

    for h in htmls:
        if h == "404.html":
            continue
        slug = "" if h == "index.html" else h[:-5]
        url = f"https://www.calculatorship.in/{slug}"
        if url in seen:
            continue
        seen.add(url)
        if slug == "":
            prio, freq = "1.0", "weekly"
        elif slug in HUB_SLUGS:
            prio, freq = "0.9", "weekly"
        elif slug in CALCULATOR_SLUGS:
            prio, freq = "0.85", "weekly"
        elif slug in POLICY_SLUGS:
            prio, freq = "0.5", "monthly"
        else:
            prio, freq = "0.75", "monthly"
        canonical_entries.append((url, "2026-11-18", freq, prio))

    # Include unique clean redirect source URLs from vercel.json as requested
    redirect_entries = []
    if os.path.exists("vercel.json"):
        with open("vercel.json", "r", encoding="utf-8") as f:
            vj = json.load(f)
        for r in vj.get("redirects", []):
            src = r.get("source", "")
            if src.endswith(".html"):
                continue
            slug = src.lstrip("/")
            url = f"https://www.calculatorship.in/{slug}"
            if url not in seen:
                seen.add(url)
                redirect_entries.append((url, "2026-11-18", "yearly", "0.3"))

    redirect_entries.sort(key=lambda x: x[0])

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for url, lastmod, freq, prio in canonical_entries + redirect_entries:
        lines.append("  <url>")
        lines.append(f"    <loc>{url}</loc>")
        lines.append(f"    <lastmod>{lastmod}</lastmod>")
        lines.append(f"    <changefreq>{freq}</changefreq>")
        lines.append(f"    <priority>{prio}</priority>")
        lines.append("  </url>")
    lines.append("</urlset>\n")

    with open("sitemap.xml", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))

    print(
        f"Rebuilt sitemap.xml: {len(canonical_entries)} canonical pages + "
        f"{len(redirect_entries)} redirect pages = {len(canonical_entries) + len(redirect_entries)} total unique URLs"
    )


def sync_all_html_heads():
    htmls = sorted(glob.glob("*.html"))
    updated = 0
    ga4_added = 0

    meta_adsense_re = re.compile(
        r'<meta\b[^>]*name=["\']google-adsense-account["\'][^>]*/?>', re.IGNORECASE
    )
    script_adsense_re = re.compile(
        r'<script\b[^>]*pagead2\.googlesyndication\.com/pagead/js/adsbygoogle\.js[^>]*>\s*</script>',
        re.IGNORECASE | re.DOTALL,
    )
    style_ver_re = re.compile(r'href=(["\'])(/?style\.css)(?:\?v=[0-9.]+)?\1', re.IGNORECASE)

    for path in htmls:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            orig = f.read()

        head_end = orig.lower().find("</head>")
        if head_end == -1:
            continue

        head = orig[:head_end]
        rest = orig[head_end:]

        # 1. Normalize AdSense meta tag
        if meta_adsense_re.search(head):
            head = meta_adsense_re.sub(EXACT_ADSENSE_META, head, count=1)
        else:
            head = re.sub(r"(<head[^>]*>)", r"\1\n  " + EXACT_ADSENSE_META, head, count=1, flags=re.IGNORECASE)

        # 2. Normalize AdSense script tag
        if script_adsense_re.search(head):
            head = script_adsense_re.sub(EXACT_ADSENSE_SCRIPT, head, count=1)
        else:
            head = head.replace(EXACT_ADSENSE_META, EXACT_ADSENSE_META + "\n  " + EXACT_ADSENSE_SCRIPT, 1)

        # 3. Add GA4 ONLY if missing (never modify existing GA4 or GSC!)
        if "G-0C93Q0VBQP" not in head:
            head = head.rstrip() + "\n" + GA4_SNIPPET + "\n"
            ga4_added += 1

        # 4. Bump style.css cache version to v=3.0
        head = style_ver_re.sub(r'href=\1\2?v=3.0\1', head)

        new_content = head + rest
        if new_content != orig:
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(new_content)
            updated += 1

    print(f"Synced {updated}/{len(htmls)} HTML files (GA4 added to {ga4_added} pages that were missing it)")


if __name__ == "__main__":
    sync_ads_txt()
    rebuild_sitemap()
    sync_all_html_heads()
