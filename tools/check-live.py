#!/usr/bin/env python3
"""Verify a live or local Calculatorship deployment against sitemap.xml, CSS, fonts, and placeholders."""

import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET


PLACEHOLDER_RE = re.compile(r"\[AUTHOR TO ADD|\bTODO\b|lorem ipsum", re.IGNORECASE)


def fetch(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": "Calculatorship-CheckLive/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, resp.headers.get("Content-Type", ""), resp.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Content-Type", "") if e.headers else "", b""
    except Exception as e:
        return 0, str(e), b""


def main():
    if len(sys.argv) < 2:
        print("Usage: python tools/check-live.py <base-url>")
        print("Example: python tools/check-live.py https://www.calculatorship.in")
        return 2

    base = sys.argv[1].rstrip("/")
    tree = ET.parse("sitemap.xml")
    urls = [
        el.text.strip()
        for el in tree.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc")
        if el.text
    ]

    failures = []

    # 1. Check all sitemap URLs
    for loc in urls:
        path = loc.replace("https://www.calculatorship.in", "")
        if not path.startswith("/"):
            path = "/" + path
        target = base + path
        status, ctype, body = fetch(target)
        if status != 200:
            failures.append(f"HTTP {status} on {target}")
            continue
        if "text/html" not in ctype.lower():
            failures.append(f"Bad Content-Type ({ctype}) on {target}")
        text = body.decode("utf-8", errors="replace")
        m = PLACEHOLDER_RE.search(text)
        if m:
            failures.append(f"Placeholder '{m.group(0)}' found on {target}")

    # 2. Check critical CSS & font assets
    for css_path in ("/css/tokens.css", "/css/editorial.css"):
        status, ctype, _ = fetch(base + css_path)
        if status != 200 or "text/css" not in ctype.lower():
            failures.append(f"CSS check failed for {base + css_path}: HTTP {status} ({ctype})")

    for font_path in ("/fonts/inter-regular.woff2", "/fonts/inter-semibold.woff2"):
        status, ctype, body = fetch(base + font_path)
        if status != 200 or len(body) < 1000:
            failures.append(f"Font check failed for {base + font_path}: HTTP {status} ({len(body)} bytes)")

    print(f"Checked {len(urls)} sitemap URLs, 2 CSS files, 2 WOFF2 fonts against {base}")
    if failures:
        print(f"FAILURES ({len(failures)}):")
        for f in failures[:30]:
            print("  -", f)
        return 1
    print("ALL LIVE CHECKS PASSED (0 failures)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
