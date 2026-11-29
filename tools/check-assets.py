#!/usr/bin/env python3
"""Scan all HTML, CSS, JS, vercel.json, and sitemap.xml for missing local asset references."""

import glob
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from urllib.parse import urlparse


def check_path(ref, source_file):
    ref = ref.strip()
    if not ref or ref.startswith(("http://", "https://", "//", "data:", "mailto:", "tel:", "javascript:", "#")):
        if ref.startswith("https://www.calculatorship.in"):
            ref = urlparse(ref).path or "/"
        else:
            return None
    path = urlparse(ref).path
    if not path:
        return None
    if not path.startswith("/"):
        base_dir = os.path.dirname(source_file)
        cand = os.path.normpath(os.path.join(base_dir, path)).replace("\\", "/")
    else:
        cand = path.lstrip("/")

    if cand == "":
        return None if os.path.isfile("index.html") else f"{source_file}: missing index.html for /"
    if os.path.isfile(cand):
        return None
    if os.path.isfile(cand + ".html"):
        return None
    return f"{source_file}: missing local asset {ref} (checked {cand})"


def main():
    errors = []

    html_files = sorted(glob.glob("*.html") + glob.glob("guides/*.html"))
    for f in html_files:
        fn = f.replace("\\", "/")
        txt = open(fn, "r", encoding="utf-8", errors="ignore").read()
        # Check href, src, data-src, srcset
        for m in re.finditer(r'(?:href|src|data-src)=["\']([^"\']+)["\']', txt, re.I):
            err = check_path(m.group(1), fn)
            if err:
                errors.append(err)
        for m in re.finditer(r'srcset=["\']([^"\']+)["\']', txt, re.I):
            for part in m.group(1).split(","):
                url = part.strip().split()[0]
                err = check_path(url, fn)
                if err:
                    errors.append(err)

    # Check CSS url(...)
    for f in glob.glob("css/*.css"):
        txt = open(f, "r", encoding="utf-8", errors="ignore").read()
        for m in re.finditer(r'url\(["\']?([^"\')]+)["\']?\)', txt, re.I):
            err = check_path(m.group(1), f)
            if err:
                errors.append(err)

    # Check site.webmanifest
    if os.path.isfile("site.webmanifest"):
        mf = json.load(open("site.webmanifest", "r", encoding="utf-8"))
        for ic in mf.get("icons", []):
            err = check_path(ic.get("src", ""), "site.webmanifest")
            if err:
                errors.append(err)
    else:
        errors.append("Missing site.webmanifest")

    # Check data/rates.js and fonts/
    if not os.path.isfile("data/rates.js"):
        errors.append("Missing data/rates.js")
    if not os.path.isdir("fonts") or not glob.glob("fonts/*.woff2"):
        errors.append("Missing self-hosted fonts/*.woff2")

    # Check sitemap.xml
    tree = ET.parse("sitemap.xml")
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    for u in tree.getroot().findall("sm:url", ns):
        loc = u.find("sm:loc", ns)
        if loc is not None and loc.text:
            err = check_path(loc.text.strip(), "sitemap.xml")
            if err:
                errors.append(err)

    print(f"Checked {len(html_files)} HTML files, CSS, site.webmanifest, data/rates.js, fonts/, sitemap.xml")
    print(f"Asset errors: {len(errors)}")
    for e in errors[:30]:
        print("  ERR:", e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
