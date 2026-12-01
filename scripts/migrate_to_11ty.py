import glob
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
INC = os.path.join(SRC, "_includes")
LAYOUTS = os.path.join(INC, "layouts")
PAGES = os.path.join(SRC, "pages")

for d in (INC, LAYOUTS, PAGES):
    os.makedirs(d, exist_ok=True)


def extract_meta(head_html: str, filename: str):
    def m(pattern, default=""):
        res = re.search(pattern, head_html, re.S | re.I)
        return res.group(1).strip() if res else default

    title = m(r"<title>(.*?)</title>", "Calculatorship")
    desc = m(r'<meta\s+name=["\']description["\']\s+content=["\'](.*?)["\']', "")
    canonical = m(r'<link\s+rel=["\']canonical["\']\s+href=["\'](.*?)["\']', f"https://www.calculatorship.in/{filename.replace('.html', '')}")
    og_type = m(r'<meta\s+property=["\']og:type["\']\s+content=["\'](.*?)["\']', "website")
    og_image = m(r'<meta\s+property=["\']og:image["\']\s+content=["\'](.*?)["\']', "https://www.calculatorship.in/images/og-default.jpg")
    robots = m(r'<meta\s+name=["\']robots["\']\s+content=["\'](.*?)["\']', "index, follow")

    json_lds = re.findall(r'<script\s+type=["\']application/ld\+json["\'].*?</script>', head_html, re.S | re.I)
    inline_styles = re.findall(r"<style\b.*?</style>", head_html, re.S | re.I)

    return {
        "title": title,
        "description": desc,
        "canonical": canonical,
        "ogType": og_type,
        "ogImage": og_image,
        "robots": robots,
        "jsonLd": "\n".join(json_lds),
        "extraHead": "\n".join(inline_styles),
    }


def write_shared_components():
    index_html = open(os.path.join(ROOT, "index.html"), "r", encoding="utf-8").read()

    header_m = re.search(r"<header\b.*?</header>", index_html, re.S)
    footer_m = re.search(r"<footer\b.*?</footer>", index_html, re.S)

    with open(os.path.join(INC, "Header.njk"), "w", encoding="utf-8") as f:
        f.write(header_m.group(0) if header_m else "")

    with open(os.path.join(INC, "Footer.njk"), "w", encoding="utf-8") as f:
        f.write(footer_m.group(0) if footer_m else "")

    # Consent banner is injected/managed by site.js or inline; keep a dedicated include slot
    with open(os.path.join(INC, "ConsentBanner.njk"), "w", encoding="utf-8") as f:
        f.write("<!-- ConsentBanner managed via site.js & Google Consent Mode v2 -->\n")

    base_head = """<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{{ title | safe }}</title>
<meta name="description" content="{{ description | safe }}">
<link rel="canonical" href="{{ canonical }}">
<meta name="robots" content="{{ robots | default('index, follow') }}">
<meta name="google-site-verification" content="calculatorship-gsc">
<meta name="google-adsense-account" content="ca-pub-7598871729388798">

<meta property="og:type" content="{{ ogType | default('website') }}">
<meta property="og:title" content="{{ title | safe }}">
<meta property="og:description" content="{{ description | safe }}">
<meta property="og:url" content="{{ canonical }}">
<meta property="og:image" content="{{ ogImage | default('https://www.calculatorship.in/images/og-default.jpg') }}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{{ title | safe }}">
<meta name="twitter:description" content="{{ description | safe }}">
<meta name="twitter:image" content="{{ ogImage | default('https://www.calculatorship.in/images/og-default.jpg') }}">

<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="stylesheet" href="/style.css">

<!-- Google Consent Mode v2 + GA4 + AdSense -->
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('consent', 'default', {
    'ad_storage': 'denied',
    'ad_user_data': 'denied',
    'ad_personalization': 'denied',
    'analytics_storage': 'denied'
  });
</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-0C93Q0VBQP"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-0C93Q0VBQP');
</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-7598871729388798" crossorigin="anonymous"></script>

{% if jsonLd %}{{ jsonLd | safe }}{% endif %}
{% if extraHead %}{{ extraHead | safe }}{% endif %}
"""
    with open(os.path.join(INC, "BaseHead.njk"), "w", encoding="utf-8") as f:
        f.write(base_head)

    base_layout = """<!DOCTYPE html>
<html lang="en-IN">
<head>
  {% include "BaseHead.njk" %}
</head>
<body>
  {% include "Header.njk" %}
  {{ content | safe }}
  {% include "Footer.njk" %}
  {% include "ConsentBanner.njk" %}
  <script src="/site.js" defer></script>
  {% if extraScripts %}{{ extraScripts | safe }}{% endif %}
</body>
</html>
"""
    with open(os.path.join(LAYOUTS, "base.njk"), "w", encoding="utf-8") as f:
        f.write(base_layout)

    with open(os.path.join(LAYOUTS, "article.njk"), "w", encoding="utf-8") as f:
        f.write('{% extends "layouts/base.njk" %}\n')

    with open(os.path.join(LAYOUTS, "calculator.njk"), "w", encoding="utf-8") as f:
        f.write('{% extends "layouts/base.njk" %}\n')


def migrate_pages():
    html_files = sorted(glob.glob(os.path.join(ROOT, "*.html")))
    for path in html_files:
        filename = os.path.basename(path)
        slug = filename.replace(".html", "")
        raw = open(path, "r", encoding="utf-8", errors="ignore").read()

        head_m = re.search(r"<head\b[^>]*>(.*?)</head>", raw, re.S | re.I)
        head_html = head_m.group(1) if head_m else ""
        meta = extract_meta(head_html, filename)

        body_m = re.search(r"<body\b[^>]*>(.*?)</body>", raw, re.S | re.I)
        body_html = body_m.group(1) if body_m else raw

        # Strip shared header, footer, and site.js script from body
        body_clean = re.sub(r"<header\b.*?</header>", "", body_html, count=1, flags=re.S | re.I)
        body_clean = re.sub(r"<footer\b.*?</footer>", "", body_clean, count=1, flags=re.S | re.I)
        body_clean = re.sub(r'<script\b[^>]*src=["\']/?site\.js["\'][^>]*>\s*</script>', "", body_clean, flags=re.I)

        is_calc = ("-calculator" in filename) or (filename in ("sip.html", "index.html"))
        is_article = not is_calc and filename not in (
            "about.html", "contact.html", "privacy.html", "terms.html",
            "disclaimer.html", "cookies.html", "editorial-policy.html",
            "404.html", "blog.html", "calculators.html", "sitemap.html",
            "author.html"
        )
        layout = "layouts/calculator.njk" if is_calc else ("layouts/article.njk" if is_article else "layouts/base.njk")

        fm = {
            "layout": layout,
            "permalink": f"/{filename}",
            "slug": slug,
            "title": meta["title"],
            "description": meta["description"],
            "canonical": meta["canonical"],
            "ogType": meta["ogType"],
            "ogImage": meta["ogImage"],
            "robots": meta["robots"],
            "jsonLd": meta["jsonLd"],
            "extraHead": meta["extraHead"],
        }

        out_path = os.path.join(PAGES, f"{slug}.njk")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write("---json\n")
            f.write(json.dumps(fm, indent=2, ensure_ascii=False))
            f.write("\n---\n")
            f.write("{% raw %}\n")
            f.write(body_clean.strip())
            f.write("\n{% endraw %}\n")

    print(f"Migrated {len(html_files)} pages into {PAGES}")


if __name__ == "__main__":
    write_shared_components()
    migrate_pages()
